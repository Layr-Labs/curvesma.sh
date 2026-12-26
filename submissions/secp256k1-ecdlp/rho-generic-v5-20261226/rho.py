#!/usr/bin/env python3
"""Bounded, parallel Pollard-rho solver for a generic-group discrete logarithm.

This is the reference implementation behind the secp256k1-ecdlp candidate
"rho-generic-v5-20261226".  It is deliberately written so that the *structure*
of the claimed cost ledger is visible in code:

  * the walk state is  X = A*G + B*Q  with A, B known modulo the group order r;
  * the increment table holds points  T_i = alpha_i*G + beta_i*Q  with known
    (alpha_i, beta_i), so a collision of two walk states yields a linear
    equation for the unknown discrete logarithm x;
  * the walk runs W parallel walks so that the W affine additions of one round
    are independent and can be inverted with a single Montgomery batch
    inversion (the "batched incomplete affine addition" reference operation
    of tracks/docs/COST_MODEL.md, priced at C = 1000 instruction equivalents);
  * the visited-point table is keyed by the 32-byte x-coordinate of the state.
    On a curve of prime order this key is *two-to-one*: a point X = (x, y) and
    its inverse -X = (x, p-y) share the same x-coordinate.  A detected
    collision therefore admits two relations, the difference relation
    x = (A_p-A)/(B-B_p) for equal points and the sum relation
    x = -(A+A_p)/(B+B_p) for inverse points, and the walk forms both, verifies
    each against the target and continues when neither verifies.  See
    collision_candidates() and rho_walk() below.

Nothing here is a production attack: the full-size walk needs about 2^127.50
steps and 2^135.09 bytes of table, which is far beyond the scope of this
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


def _jac_double(pt):
    """Jacobian doubling for a = 0 curves (secp256k1: y^2 = x^3 + 7)."""
    X1, Y1, Z1 = pt
    if Z1 == 0 or Y1 == 0:
        return (0, 0, 0)
    A = (X1 * X1) % P
    B = (Y1 * Y1) % P
    C = (B * B) % P
    D = (2 * ((X1 + B) * (X1 + B) - A - C)) % P
    E = (3 * A) % P
    F = (E * E) % P
    X3 = (F - 2 * D) % P
    Y3 = (E * (D - X3) - 8 * C) % P
    Z3 = (2 * Y1 * Z1) % P
    return (X3, Y3, Z3)


def _jac_add_affine(pt, q):
    """Jacobian + affine mixed addition (a = 0)."""
    X1, Y1, Z1 = pt
    if Z1 == 0:
        return (q[0], q[1], 1)
    x2, y2 = q
    Z1Z1 = (Z1 * Z1) % P
    U2 = (x2 * Z1Z1) % P
    S2 = (y2 * Z1 * Z1Z1) % P
    H = (U2 - X1) % P
    r = (2 * (S2 - Y1)) % P
    if H == 0:
        if r == 0:
            return _jac_double(pt)
        return (0, 0, 0)
    HH = (H * H) % P
    I = (4 * HH) % P
    J = (H * I) % P
    r2 = (r * r) % P
    V = (X1 * I) % P
    X3 = (r2 - J - 2 * V) % P
    Y3 = (r * (V - X3) - 2 * Y1 * J) % P
    Z3 = ((Z1 + H) * (Z1 + H) - Z1Z1 - HH) % P
    return (X3, Y3, Z3)


def pt_mul(k: int, point):
    """Scalar multiplication, double-and-add in Jacobian coordinates.

    The Jacobian form is what a production implementation uses (one inversion
    per scalar multiplication instead of one per group addition); the cost
    model in machine.md charges the preparation phase at exactly this price
    (8M+3S per addition, one inversion per scalar multiplication).
    """
    k %= R_ORDER
    if k == 0 or point is INFINITY:
        return INFINITY
    acc = (0, 0, 0)
    for bit in bin(k)[2:]:
        acc = _jac_double(acc)
        if bit == "1":
            acc = _jac_add_affine(acc, point)
    if acc[2] == 0:
        return INFINITY
    zinv = fe_inv(acc[2])
    zinv2 = (zinv * zinv) % P
    return ((acc[0] * zinv2) % P, (acc[1] * zinv2 * zinv) % P)


def pt_encode(point) -> bytes:
    """Canonical 32-byte encoding of the x-coordinate (the group element).

    On a curve of prime order this key is two-to-one: X = (x, y) and
    -X = (x, p-y) map to the same 32 bytes.  A collision on this key
    therefore covers both equal points and inverse points, and both
    relations are recovered (see collision_candidates()).
    """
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
def collision_candidates(a1, b1, a2, b2, r_order):
    """Candidate scalars implied by an x-coordinate collision of two states.

    On a curve of prime order a point X = (x, y) and its inverse -X = (x, p-y)
    share their x-coordinate, so an x-keyed collision admits two relations:

      (a) X1 ==  X2 : (a1 - a2)G + (b1 - b2)Q = O  =>  x = (a2 - a1)/(b1 - b2)
      (b) X1 == -X2 : (a1 + a2)G + (b1 + b2)Q = O  =>  x = -(a1 + a2)/(b1 + b2)

    Both are returned (as (numerator, denominator) pairs) and must be checked
    against the target, because an x-collision alone does not tell which of
    the two relations holds.
    """
    out = []
    den1 = (b1 - b2) % r_order
    if den1:
        out.append(((a2 - a1) % r_order, den1))
    den2 = (b1 + b2) % r_order
    if den2:
        out.append(((-(a1 + a2)) % r_order, den2))
    return out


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
                # An x-coordinate collision admits two relations, because on a
                # curve with prime order a point X = (x, y) and its inverse
                # -X = (x, p-y) share the same x-coordinate:
                #   (a) X == X_p  : (A - A_p)G + (B - B_p)Q = O
                #                   => x = (A_p - A) / (B - B_p)
                #   (b) X == -X_p : (A + A_p)G + (B + B_p)Q = O
                #                   => x = -(A + A_p) / (B + B_p)
                # Both are tried; a candidate that does not verify is discarded
                # and the walk continues, so a spurious collision never costs
                # the trial.
                for num, den in collision_candidates(st["a"], st["b"], pa, pb, r_order):
                    x = (num * pow(den, -1, r_order)) % r_order
                    if scalarmul(x, generator) == target:
                        return x, steps, "success"
                # neither relation verified: keep walking, the state is recorded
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
    "visited-point table insert (multi-word addressing, <=3 probes at load factor 0.5, 96-byte entry)": 200,
    "loop, addressing, branching": 38,
}
# Visited-point table geometry (static, pre-allocated, no growth phase):
#   slots  = 2 * N              (load factor 0.5, so O(1) probes are possible)
#   slot   = 96 bytes           (32-byte x-coordinate || A || B)
#   peak   = 192 * N bytes      -> 2^135.089
# The slot index needs 128 bits, so addressing is multi-word and is charged
# inside the 200-instruction table item above.
LEDGER_SLOTS_PER_ENTRY = 2
LEDGER_ENTRY_BYTES = 96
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

    def isqrt_ceil(n):
        s = math.isqrt(n)
        return s if s * s == n else s + 1

    # ------------------------------------------------------------------
    # N = ceil(sqrt(r * B)), with B a *certified rational upper bound* on
    # -ln(1 - 0.395) = -ln(0.605).
    #
    # The implemented algorithm stores the visited table under the 32-byte
    # x-coordinate of the state.  On a curve of prime order the x-coordinate
    # takes exactly r/2 distinct values (X and -X share it) and the walk
    # recovers *both* relations implied by an x-collision, so the birthday
    # collision probability over the x-keyed table is
    #
    #       P = 1 - exp(-N^2 / r),
    #
    # not the point-collision rate 1 - exp(-N^2 / (2r)).  The requirement
    # P >= 0.395 is therefore N^2 / r >= -ln(0.605).
    #
    # The bound on -ln(0.605) is certified in exact rational arithmetic:
    #   -ln(1-x) = sum_{k>=1} x^k / k, and for k >= K+1 we have 1/k <= 1/(K+1),
    # so  sum_{k=1..K} x^k/k + x^(K+1) / ((K+1)(1-x))  is a rational upper
    # bound on -ln(1-x).  With x = 395/1000 and K = 60 that bound is below
    # the rational constant used below, which is therefore an upper bound as
    # well.  Everything here is integer / Fraction arithmetic; no float ever
    # decides the walk budget.
    # ------------------------------------------------------------------
    from fractions import Fraction

    x_frac = Fraction(395, 1000)
    K = 60
    series = sum(x_frac ** k / k for k in range(1, K + 1))
    tail = x_frac ** (K + 1) / (K + 1) / (1 - x_frac)
    ln_upper = series + tail                 # rational upper bound on -ln(0.605)
    B_NUM, B_DEN = 502526820951295639, 10 ** 18
    assert ln_upper < Fraction(B_NUM, B_DEN), "certified bound too small"

    target = r * B_NUM
    N = isqrt_ceil((target + B_DEN - 1) // B_DEN)
    while N * N * B_DEN < target:
        N += 1
    while (N - 1) * (N - 1) * B_DEN >= target:
        N -= 1
    assert N * N * B_DEN >= target
    assert (N - 1) * (N - 1) * B_DEN < target

    extras = sum(LEDGER_STEP_EXTRAS.values())
    r_total = N * extras + LEDGER_EXTRA_IR
    w = Decimal(N) + Decimal(r_total) / Decimal(1000)
    score = (w.ln() / Decimal(2).ln()).quantize(Decimal("0.000001"), rounding=ROUND_CEILING)
    t = Decimal(N) * Decimal(N) / (Decimal(2) * Decimal(r))
    p_birthday = 1 - (-t).exp()
    # x-coordinate collisions: on a curve of prime order X and -X share their
    # x-coordinate, so the x-keyed table collides twice as often as the point
    # itself.  Both relations are recovered, so this is the rate that governs
    # the implemented algorithm, and it is the model this candidate claims
    # (0.395, certified by the rational bound above).  The point-collision
    # model above is reported as a cross-check only: it is the rate of the
    # subset of collisions for which the difference relation holds.
    tx = Decimal(N) * Decimal(N) / Decimal(r)
    p_xcollision = 1 - (-tx).exp()
    # exponential model with the constant measured on toy groups (1.27 * sqrt(r))
    e_mean = Decimal("1.27") * Decimal(r).sqrt()
    p_exponential = 1 - (-Decimal(N) / e_mean).exp()
    # exponential model for the x-coordinate table: the measured detection
    # constant is 1.27*sqrt(q/2) = 0.898*sqrt(q)
    e_mean_x = Decimal("1.27") * Decimal(r).sqrt() / Decimal(2).sqrt()
    p_exponential_x = 1 - (-Decimal(N) / e_mean_x).exp()
    return {
        "cap_steps": N,
        "log2_cap_steps": math.log2(N),
        "cap_over_sqrt_r": N / math.sqrt(r),
        "claimed_success_probability": Decimal("0.395"),
        "claimed_probability_model": "1 - exp(-N^2/r), x-keyed table, both relations recovered",
        "certified_ln_upper_bound_on_minus_ln_1_minus_p": f"{ln_upper.numerator}/{ln_upper.denominator}",
        "certified_rational_constant": f"{B_NUM}/{B_DEN}",
        "model_success_probability_birthday": p_birthday,
        "model_success_probability_x_collision": p_xcollision,
        "model_success_probability_exponential": p_exponential,
        "model_success_probability_exponential_x_collision": p_exponential_x,
        "extras_ir_per_step": extras,
        "total_ir_per_step": REF_IR + extras,
        "r_total_ir": r_total,
        "work_units": w,
        "score_rounded_up": score,
        "peak_bytes": N * LEDGER_SLOTS_PER_ENTRY * LEDGER_ENTRY_BYTES,
        "peak_bytes_log2": math.log2(N * LEDGER_SLOTS_PER_ENTRY * LEDGER_ENTRY_BYTES),
    }
