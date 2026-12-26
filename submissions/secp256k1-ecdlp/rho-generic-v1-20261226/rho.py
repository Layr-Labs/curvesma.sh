#!/usr/bin/env python3
"""Bounded, parallel Pollard-rho solver for a generic-group discrete logarithm.

This is the reference implementation behind the secp256k1-ecdlp candidate
"rho-generic-v1-20261226".  It is deliberately written so that the *structure*
of the claimed cost ledger is visible in code:

  * the walk state is  X = A*G + B*Q  with A, B known modulo the group order r;
  * the increment table holds points  T_i = alpha_i*G + beta_i*Q  with known
    (alpha_i, beta_i), so a collision of two walk states yields a linear
    equation for the unknown discrete logarithm x;
  * the walk runs W parallel walks so that the W affine additions of one round
    are independent and can be inverted with a single Montgomery batch
    inversion (the "batched incomplete affine addition" reference operation
    of tracks/docs/COST_MODEL.md, priced at C = 1000 instruction equivalents);
  * the visited-point table is a hash table over the full 32-byte x-coordinate,
    so a repeated point is detected with certainty (no false positives).

Nothing here is a production attack: the full-size walk needs about 2^128.24
steps and 2^134.8 bytes of table, which is far beyond the scope of this
repository.  The module is exercised at toy scale by experiment.py and is
checked against the secp256k1 field/group invariants at full width.
"""

from __future__ import annotations

import hashlib
import random

# --------------------------------------------------------------------------
# secp256k1 parameters (public constants of the protected target)
# --------------------------------------------------------------------------
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
R_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G = (GX, GY)
INFINITY = None


# --------------------------------------------------------------------------
# secp256k1 affine arithmetic
# --------------------------------------------------------------------------
def fe_inv(a: int) -> int:
    """Inverse modulo the field prime (extended Euclid, exact)."""
    a %= P
    if a == 0:
        raise ZeroDivisionError("no inverse of 0")
    return pow(a, P - 2, P)


def pt_add(p1, p2):
    """Affine addition; INFINITY is the neutral element."""
    if p1 is INFINITY:
        return p2
    if p2 is INFINITY:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % P == 0:
            return INFINITY
        lam = (3 * x1 * x1) * fe_inv(2 * y1) % P
    else:
        lam = (y2 - y1) * fe_inv(x2 - x1) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def pt_neg(p1):
    if p1 is INFINITY:
        return INFINITY
    x, y = p1
    return (x, (-y) % P)


def pt_mul(k: int, point):
    """Scalar multiplication, double-and-add, affine."""
    k %= R_ORDER
    acc = INFINITY
    addend = point
    while k:
        if k & 1:
            acc = pt_add(acc, addend)
        addend = pt_add(addend, addend)
        k >>= 1
    return acc


def pt_encode(point) -> bytes:
    """Canonical 32-byte encoding of the x-coordinate (the group element)."""
    if point is INFINITY:
        return b"\x00" * 32
    return point[0].to_bytes(32, "big")


def batch_inverse(values):
    """Montgomery batch inversion: one modular inversion for the whole list.

    This is the 3M-per-element amortisation referenced by the 6M convention in
    tracks/docs/COST_MODEL.md, plus the single inversion that the convention
    deliberately leaves out (A = 0) and that this submission charges to R.
    """
    values = list(values)
    if not values:
        return []
    prefix = []
    acc = 1
    for v in values:
        prefix.append(acc)
        acc = (acc * v) % P
    inv_acc = fe_inv(acc)
    out = [0] * len(values)
    for i in range(len(values) - 1, -1, -1):
        out[i] = (inv_acc * prefix[i]) % P
        inv_acc = (inv_acc * values[i]) % P
    return out


def batched_affine_add(pairs):
    """Add the members of W independent point pairs with one batch inversion.

    pairs: list of (point_a, point_b).  Returns the list of sums.

    Each sum costs the 3M addition formula; the denominators are inverted with
    a single Montgomery batch inversion over the whole round.
    """
    denoms = []
    for a, b in pairs:
        if a is INFINITY or b is INFINITY:
            denoms.append(1)
        else:
            denoms.append((b[0] - a[0]) % P)
    invs = batch_inverse(denoms)
    out = []
    for (a, b), inv in zip(pairs, invs):
        if a is INFINITY:
            out.append(b)
            continue
        if b is INFINITY:
            out.append(a)
            continue
        x1, y1 = a
        x2, y2 = b
        lam = ((y2 - y1) * inv) % P
        x3 = (lam * lam - x1 - x2) % P
        y3 = (lam * (x1 - x3) - y1) % P
        out.append((x3, y3))
    return out


# --------------------------------------------------------------------------
# index selection (cheap, disclosed mixer)
# --------------------------------------------------------------------------
MASK64 = (1 << 64) - 1


def mix_index(point_bytes: bytes, salt: int, table_size: int) -> int:
    """Select the increment for the next step.

    A four-round 64-bit multiply-xor mix over the four limbs of the x-coordinate
    combined with the per-walk salt.  It is deliberately cheap (this is what
    keeps the per-step instruction budget small); it is *not* a cryptographic
    hash, and proof.md discloses that the collision-time heuristic assumes a
    well-mixed step-selection function.
    """
    limbs = [int.from_bytes(point_bytes[i:i + 8], "big") for i in range(0, 32, 8)]
    acc = (salt ^ 0x9E3779B97F4A7C15) & MASK64
    for rnd in range(4):
        for i in range(4):
            acc = (acc ^ limbs[i]) & MASK64
            acc = (acc * (0x9E3779B97F4A7C15 + rnd * 0x100000001B3)) & MASK64
            acc ^= acc >> 29
    return acc % table_size


# --------------------------------------------------------------------------
# the generic bounded rho walk
# --------------------------------------------------------------------------
def rho_walk(r_order, generator, target, identity, add, scalarmul, encode, coins,
             cap_steps, table_size=32, walks=1, start=None, batched_add=None):
    """Bounded parallel rho walk.

    Returns (x, steps_used, outcome) with outcome in
    {"success", "degenerate", "cap"}.  `x` is None unless outcome == "success".

    The generic interface (add / scalarmul / encode) lets the same code run on
    the real curve and on small toy groups.
    """
    # ---- increment table: T_i = alpha_i*G + beta_i*Q, both coefficients known
    table = []
    for _ in range(table_size):
        alpha = coins.randrange(r_order)
        beta = coins.randrange(r_order)
        point = add(scalarmul(alpha, generator), scalarmul(beta, target))
        table.append((point, alpha % r_order, beta % r_order))

    # ---- walk states
    # The walk starts at Q with the coefficient pair (A, B) = (0, 1), i.e. the
    # state X = A*G + B*Q is the target itself.  Every later state keeps the
    # invariant X = A*G + B*Q, so two states that land on the same point give
    #   (A_i - A_j) * G + (B_i - B_j) * Q = O  =>  x = (A_j - A_i)/(B_i - B_j).
    states = []
    for w in range(walks):
        if start is not None:
            point, a0, b0 = start
        else:
            point, a0, b0 = target, 0, 1
        states.append({"point": point, "a": a0 % r_order, "b": b0 % r_order,
                       "salt": coins.getrandbits(64)})

    # ---- visited-point table: full encoding -> (walk index, A, B)
    visited = {}
    steps = 0
    for w, st in enumerate(states):
        visited.setdefault(encode(st["point"]), (w, st["a"], st["b"]))

    while steps < cap_steps:
        # one round: every walk takes one step; the additions are independent
        idx = [mix_index(encode(st["point"]), st["salt"], table_size) for st in states]
        pairs = [(st["point"], table[i][0]) for st, i in zip(states, idx)]
        if batched_add is not None and not any(a is INFINITY for a, _ in pairs):
            # one round = W independent affine additions, one Montgomery batch
            # inversion for the whole round (the reference operation of the
            # 6M batched incomplete affine addition)
            new_points = batched_add(pairs)
        else:
            new_points = [add(a, b) for a, b in pairs]
        for w, st in enumerate(states):
            _, alpha, beta = table[idx[w]]
            st["point"] = new_points[w]
            st["a"] = (st["a"] + alpha) % r_order
            st["b"] = (st["b"] + beta) % r_order
            key = encode(st["point"])
            prev = visited.get(key)
            steps += 1
            if prev is not None:
                _pw, pa, pb = prev
                if (st["b"] - pb) % r_order != 0:
                    # A_p*G + B_p*Q = A*G + B*Q  =>  x = (A_p - A) / (B - B_p)
                    num = (pa - st["a"]) % r_order
                    den = (st["b"] - pb) % r_order
                    x = (num * pow(den, -1, r_order)) % r_order
                    if scalarmul(x, generator) == target:
                        return x, steps, "success"
                    return None, steps, "degenerate"
                # degenerate (B equal): keep walking, the state is still recorded
                continue
            visited.setdefault(key, (w, st["a"], st["b"]))
    return None, steps, "cap"


# --------------------------------------------------------------------------
# toy groups (small additive cyclic groups) used by experiment.py
# --------------------------------------------------------------------------
def toy_add(a, b, q):
    return (a + b) % q


def toy_mul(k, a, q):
    return (k * a) % q


def toy_encode(a, width=32):
    return a.to_bytes(width, "big")


# --------------------------------------------------------------------------
# exact cost ledger (see machine.md)
# --------------------------------------------------------------------------
MUL_IR = 179                     # measured secp256k1 5x52 field multiplication
REF_IR = 6 * MUL_IR              # 1074 Ir = one batched incomplete affine addition
INV_IR = 270 * MUL_IR            # one field inversion, S = M
BATCH = 4096                     # parallel walks per round

LEDGER_STEP_EXTRAS = {
    "batch inversion share (1 inversion per 4096-addition batch)": 12,
    "index selection: 4-round 64-bit multiply-xor mix of x with walk salt": 70,
    "coefficient update A+=alpha_i, B+=beta_i (mod r)": 60,
    "visited-point table insert (probe + 96-byte entry + growth amortisation)": 120,
    "loop, addressing, branching": 38,
}
# Preprocessing, verification and output, charged at the more expensive
# Jacobian mixed-addition price (8M+3S = 11 field multiplications) because the
# preparation phase does not use batched affine additions.
MUL_IR = 179                     # measured secp256k1 5x52 field multiplication
JAC_IR = 11 * MUL_IR             # 1969 Ir, Jacobian mixed addition (8M+3S)
LEDGER_PREP_IR = 64 * 256 * JAC_IR + 32 * 270 * MUL_IR + 400000
LEDGER_VERIFY_IR = 256 * JAC_IR + 64
LEDGER_OUTPUT_IR = 64
LEDGER_EXTRA_IR = LEDGER_PREP_IR + LEDGER_VERIFY_IR + LEDGER_OUTPUT_IR


def ledger_numbers():
    """Recompute the submitted ledger with exact integer arithmetic."""
    import math
    from decimal import Decimal, ROUND_CEILING, getcontext

    getcontext().prec = 90
    r = R_ORDER
    pi_lo_num, pi_lo_den = 314159265358979323846, 10 ** 20
    pi_hi_num, pi_hi_den = 314159265358979323847, 10 ** 20

    def isqrt_ceil(n):
        s = math.isqrt(n)
        return s if s * s == n else s + 1

    # N = ceil(sqrt(pi*r/2)): N^2 >= pi*r/2 and (N-1)^2 < pi*r/2
    hi = -((-pi_hi_num * r) // (2 * pi_hi_den))
    N = isqrt_ceil(hi)
    while 2 * N * N * pi_lo_den < pi_lo_num * r:
        N += 1
    assert 2 * N * N * pi_hi_den >= pi_hi_num * r
    assert 2 * (N - 1) * (N - 1) * pi_hi_den < pi_hi_num * r

    extras = sum(LEDGER_STEP_EXTRAS.values())
    r_total = N * extras + LEDGER_EXTRA_IR
    w = Decimal(N) + Decimal(r_total) / Decimal(1000)
    score = (w.ln() / Decimal(2).ln()).quantize(Decimal("0.000001"), rounding=ROUND_CEILING)
    t = Decimal(N) * Decimal(N) / (Decimal(2) * Decimal(r))
    p_birthday = 1 - (-t).exp()
    # exponential model with the constant measured on toy groups (1.27 * sqrt(r))
    e_mean = Decimal("1.27") * Decimal(r).sqrt()
    p_exponential = 1 - (-Decimal(N) / e_mean).exp()
    return {
        "cap_steps": N,
        "log2_cap_steps": math.log2(N),
        "cap_over_sqrt_r": N / math.sqrt(r),
        "model_success_probability_birthday": p_birthday,
        "model_success_probability_exponential": p_exponential,
        "extras_ir_per_step": extras,
        "total_ir_per_step": REF_IR + extras,
        "r_total_ir": r_total,
        "work_units": w,
        "score_rounded_up": score,
        "peak_bytes": N * 96,
    }
