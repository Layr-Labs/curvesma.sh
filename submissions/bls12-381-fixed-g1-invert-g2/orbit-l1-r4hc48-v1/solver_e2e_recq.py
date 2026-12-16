#!/usr/bin/env python3
"""
End-to-End Verification Suite for bls12-381-fixed-g1-invert-g2 (FAPI-1).
Pure Python 3 standard library (with optional live py_ecc auto-hook if installed).
All functions return structured dicts (zero stdout/stderr side effects).
"""
from __future__ import annotations

import bisect
import math
import random
from typing import Dict, List, Optional, Tuple

from curves_recq import (
    CURVES,
    CurveSpec,
    Fp2,
    Fp12,
    PYECC_V8_GOLDEN_E_P0_Q0,
    PyEccFQ12,
    TARGET_COFACTOR_G1,
    TARGET_P,
    TARGET_P0,
    TARGET_Q0,
    TARGET_R,
    TARGET_U,
    pairing_fixed,
    pairing_pyecc_v8_reference,
    pyecc_fq12_to_tower,
    tower_to_pyecc_fq12,
)
from ledger_recq import HEADLINE_A1_D, HEADLINE_B1_D, HEADLINE_B2_D


# =============================================================================
# 1. Target Profile Constants & Production Subgroup Divisors / Generators
# =============================================================================
def verify_target_profile_and_divisors() -> Dict:
    C = CURVES["BLS12_381"]
    assert C.p == TARGET_P and C.r == TARGET_R and C.u == TARGET_U
    assert C.h1 == TARGET_COFACTOR_G1
    assert C.P == TARGET_P0
    assert (C.Q[0].c0, C.Q[0].c1) == TARGET_Q0[0]
    assert (C.Q[1].c0, C.Q[1].c1) == TARGET_Q0[1]

    # Verify on-curve and exact prime-order r subgroup membership for P0 and Q0
    assert C.is_on_e1(C.P) and C.mul1(C.r, C.P) is None
    assert C.is_on_e2(C.Q) and C.mul2(C.r, C.Q) is None

    # Verify exact headline divisors d | (r-1), 12 | d, exact order of omega_d, p mod r in H
    primes_r_minus_1 = [2, 3, 11, 19, 10177, 125527, 859267, 906349, 2508409, 2529403, 52437899, 254760293]
    r = C.r
    div_results = {}
    for label, d in [
        ("a1_a3_L56", HEADLINE_A1_D),
        ("b1_L33_045", HEADLINE_B1_D),
        ("b2_L33_0391", HEADLINE_B2_D),
    ]:
        assert (r - 1) % d == 0 and d % 12 == 0
        tmp = d
        facs = []
        for q in primes_r_minus_1:
            e = 0
            while tmp % q == 0:
                tmp //= q
                e += 1
            if e > 0:
                facs.append(f"{q}^{e}" if e > 1 else f"{q}")
        assert tmp == 1
        omega = pow(7, (r - 1) // d, r)
        assert pow(omega, d, r) == 1
        for q in primes_r_minus_1:
            if d % q == 0:
                assert pow(omega, d // q, r) != 1
        assert pow(C.p % r, d, r) == 1
        div_results[label] = {
            "d": str(d),
            "factors": " * ".join(facs),
            "omega_d_hex": f"0x{omega:064x}",
            "exact_order_d_ok": True,
            "p_mod_r_in_H_ok": True,
        }

    return {
        "p_bits": C.p.bit_length(),
        "r_bits": C.r.bit_length(),
        "u_abs_bits": abs(C.u).bit_length(),
        "P0_on_curve_and_order_r": True,
        "Q0_on_curve_and_order_r": True,
        "headline_divisors": div_results,
    }


# =============================================================================
# 2. Exact py_ecc v8.0.0 Pairing Sign & FQ12 Basis Isomorphism Check
# =============================================================================
def test_pyecc_interop(quick: bool = True, seed: int = 1) -> Dict:
    C = CURVES["BLS12_381"]
    rng = random.Random(2026 + seed)

    def rand_fp12() -> Fp12:
        return Fp12([Fp2(rng.randrange(C.p), rng.randrange(C.p), C.p, C.beta) for _ in range(6)], C.xi)

    # Ring isomorphism phi: Fp2[w]/(w^6-(1+u)) <-> Fp[w]/(w^12-2w^6+2)
    for _ in range(3 if quick else 5):
        a, b = rand_fp12(), rand_fp12()
        assert pyecc_fq12_to_tower(tower_to_pyecc_fq12(a), C.xi) == a
        assert tower_to_pyecc_fq12(a + b) == tower_to_pyecc_fq12(a) + tower_to_pyecc_fq12(b)
        assert tower_to_pyecc_fq12(a * b) == tower_to_pyecc_fq12(a) * tower_to_pyecc_fq12(b)

    live_pyecc = None
    live_pyecc_checked = False
    try:
        from py_ecc.optimized_bls12_381 import pairing as pyecc_live_pairing, G1 as PY_G1, G2 as PY_G2, multiply as py_mul
        live_pyecc = (pyecc_live_pairing, PY_G1, PY_G2, py_mul)
    except ImportError:
        live_pyecc = None

    golden_fq12 = PyEccFQ12(list(PYECC_V8_GOLDEN_E_P0_Q0), C.p)
    ks = [1, 7] if quick else [1, 7, 42]
    g0_tower = pairing_fixed(C, C.P, C.Q)
    g0_fq12 = tower_to_pyecc_fq12(g0_tower)
    assert g0_fq12 == golden_fq12, "e(P0, Q0) mismatch against pinned py_ecc v8.0.0 golden vector!"

    # Verify bilinearity on both arguments: e([7]P0, Q0) == e(P0, [7]Q0) == e(P0, Q0)^7
    g_7p = pairing_fixed(C, C.mul1(7, C.P), C.Q)
    g_7q = pairing_fixed(C, C.P, C.mul2(7, C.Q))
    assert g_7p == g_7q == (g0_tower ** 7)

    # In full mode, independently verify direct t ** C.hard_exp (unshared with fast HHT chain!)
    direct_hard_exp_verified = False
    if not quick:
        m = abs(C.loop_param)
        T = C.Q
        f_raw = Fp12.one(C.xi)
        for bit in bin(m)[3:]:
            T, lval = C._line_e2_at_p(T, T, C.P)
            f_raw = f_raw.sq() * lval
            if bit == "1":
                T, lval = C._line_e2_at_p(T, C.Q, C.P)
                f_raw = f_raw * lval
        g0_direct = C.easy_fe(f_raw) ** C.hard_exp
        assert tower_to_pyecc_fq12(g0_direct) == golden_fq12
        direct_hard_exp_verified = True

    for k in ks:
        Pk = C.mul1(k, C.P)
        fix_val = tower_to_pyecc_fq12(pairing_fixed(C, Pk, C.Q))
        ref_val = pairing_pyecc_v8_reference(C.Q, Pk)
        assert fix_val == ref_val
        if k == 1:
            assert fix_val == golden_fq12
            inv_val = tower_to_pyecc_fq12(C.pairing_inverted_sign(Pk, C.Q))
            assert inv_val != ref_val and (inv_val * ref_val) == PyEccFQ12.one(C.p)
        if live_pyecc is not None:
            pyecc_live_pairing, PY_G1, PY_G2, py_mul = live_pyecc
            live_res = pyecc_live_pairing(PY_G2, py_mul(PY_G1, k))
            live_fq12 = PyEccFQ12([int(c) for c in live_res.coeffs], C.p)
            assert fix_val == live_fq12
            live_pyecc_checked = True

    # External challenge +x recovery check
    x_secret = 7 if quick else (12345678901234567890123456789012345 % C.r)
    P_chal = C.mul1(7, C.P)
    Q_secret = C.mul2(x_secret, C.Q)
    z_ext = pairing_pyecc_v8_reference(Q_secret, P_chal)
    z_tower = pyecc_fq12_to_tower(z_ext, C.xi)
    g_fix = pairing_fixed(C, P_chal, C.Q)
    assert g_fix != Fp12.one(C.xi) and (g_fix ** C.r) == Fp12.one(C.xi)
    assert (g_fix ** x_secret) == z_tower

    return {
        "ring_isomorphism_phi_ok": True,
        "pinned_pyecc_v8_golden_vector_verified": True,
        "bilinearity_7P_7Q_g7_ok": True,
        "direct_hard_exp_verified": direct_hard_exp_verified,
        "tested_P_multiples": ks,
        "fixed_matches_pyecc_v8_ref": True,
        "sign_inversion_regression_checked": True,
        "external_challenge_plus_x_ok": True,
        "live_pyecc_installed": live_pyecc is not None,
        "live_pyecc_verified": live_pyecc_checked,
    }


# =============================================================================
# 3. Weighted Single-Series + Constant-1 Split + Half-Size Cyclic Streaming
# =============================================================================
def poly_mul_fp(a: List[int], b: List[int], p: int, trunc: Optional[int] = None) -> List[int]:
    if not a or not b:
        return []
    na, nb = len(a), len(b)
    out_len = na + nb - 1
    if trunc is not None:
        out_len = min(out_len, trunc)
        na = min(na, out_len)
        nb = min(nb, out_len)
    if na <= 16 or nb <= 16:
        res = [0] * out_len
        for i in range(na):
            ai = a[i]
            if ai == 0:
                continue
            lim = min(nb, out_len - i)
            for j in range(lim):
                res[i + j] = (res[i + j] + ai * b[j]) % p
        return res
    # Exact Kronecker substitution over Z using CPython's C-level Karatsuba/Toom big-int mul
    max_coeff = min(na, nb) * (p - 1) * (p - 1)
    bits = max_coeff.bit_length() + 1
    mask = (1 << bits) - 1
    A_int = 0
    for i in range(na - 1, -1, -1):
        A_int = (A_int << bits) | (a[i] % p)
    B_int = 0
    for j in range(nb - 1, -1, -1):
        B_int = (B_int << bits) | (b[j] % p)
    C_int = A_int * B_int
    res = [0] * out_len
    for k in range(out_len):
        res[k] = (C_int & mask) % p
        C_int >>= bits
    return res


def poly_add_fp(a: List[int], b: List[int], p: int) -> List[int]:
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(n):
        ai = a[i] if i < len(a) else 0
        bi = b[i] if i < len(b) else 0
        res[i] = (ai + bi) % p
    return res


def poly_mul_cyclic_fp(a: List[int], b: List[int], B: int, p: int) -> List[int]:
    prod = poly_mul_fp(a, b, p)
    res = [0] * B
    for idx, val in enumerate(prod):
        if val:
            j = idx % B
            res[j] = (res[j] + val) % p
    return res


def poly_inv_mod_xk(D: List[int], k: int, p: int) -> List[int]:
    assert D[0] % p != 0
    inv = [pow(D[0], -1, p)]
    cur = 1
    while cur < k:
        nxt = min(2 * cur, k)
        d_tr = D[:nxt]
        prod = poly_mul_fp(d_tr, inv, p, trunc=nxt)
        two_minus = [(-x) % p for x in prod]
        two_minus[0] = (two_minus[0] + 2) % p
        inv = poly_mul_fp(inv, two_minus, p, trunc=nxt)
        cur = nxt
    return inv


def find_subgroup_cosets(r: int, p: int, d: int) -> Tuple[List[int], List[int]]:
    assert (r - 1) % d == 0 and d % 12 == 0
    g_r = 2
    while True:
        w = pow(g_r, (r - 1) // d, r)
        ok = pow(w, d, r) == 1
        if ok:
            for q in range(2, d + 1):
                if d % q == 0 and pow(w, d // q, r) == 1:
                    ok = False
                    break
        if ok:
            break
        g_r += 1
    H = sorted(pow(w, k, r) for k in range(d))
    p_mod_r = p % r
    seen = set()
    reps = []
    for h in H:
        if h in seen:
            continue
        reps.append(h)
        cur = h
        for _ in range(12):
            seen.add(cur)
            cur = (cur * p_mod_r) % r
    assert len(reps) == d // 12
    return H, reps


def orbit_leaf_fp_naive(U: Fp12, V: Fp12, weight: int, p: int) -> Tuple[List[int], List[int]]:
    """Reference degree-12 Frobenius-orbit leaf computed directly in Fp12[X]."""
    xi = V.xi
    Us = [U]
    Vs = [V]
    for _ in range(11):
        Us.append(Us[-1].frob(1))
        Vs.append(Vs[-1].frob(1))
    D12 = [Fp12.one(xi)]
    for vt in Vs:
        nxt = [Fp12.zero(xi)] * (len(D12) + 1)
        for i, c in enumerate(D12):
            nxt[i] = nxt[i] + c
            nxt[i + 1] = nxt[i + 1] - c * vt
        D12 = nxt
    N12 = [Fp12.zero(xi)] * 12
    for ut, vt in zip(Us, Vs):
        q = [Fp12.zero(xi)] * 12
        q[0] = D12[0]
        for i in range(1, 12):
            q[i] = D12[i] + q[i - 1] * vt
        for i in range(12):
            N12[i] = N12[i] + ut * q[i]
    D_fp = []
    for c in D12:
        vec = c.to_fp_vec()
        assert all(v == 0 for v in vec[1:])
        D_fp.append(vec[0] % p)
    N_fp = []
    for c in N12:
        vec = c.to_fp_vec()
        assert all(v == 0 for v in vec[1:])
        N_fp.append((weight * vec[0]) % p)
    for i in range(6):
        assert D_fp[i] == D_fp[12 - i]
    return N_fp, D_fp


def _fp6_mul(a: Tuple[Fp2, Fp2, Fp2], b: Tuple[Fp2, Fp2, Fp2], xi: Fp2) -> Tuple[Fp2, Fp2, Fp2]:
    a0, a1, a2 = a
    b0, b1, b2 = b
    c0 = a0 * b0 + (a1 * b2 + a2 * b1) * xi
    c1 = a0 * b1 + a1 * b0 + (a2 * b2) * xi
    c2 = a0 * b2 + a1 * b1 + a2 * b0
    return (c0, c1, c2)


def _fp6_trace_prod_fp(a: Tuple[Fp2, Fp2, Fp2], b: Tuple[Fp2, Fp2, Fp2], xi: Fp2, p: int) -> int:
    # Tr_{Fp6/Fp}(a * b) = 6 * (a0*b0 + xi*(a1*b2 + a2*b1)).c0
    c0 = a[0] * b[0] + (a[1] * b[2] + a[2] * b[1]) * xi
    return (6 * c0.c0) % p


def orbit_leaf_fp(U: Fp12, V: Fp12, weight: int, p: int) -> Tuple[List[int], List[int]]:
    """
    Exact palindromic Fp6 descent leaf matching C kernel orbit_leaf12_bls381.
    Uses V^(p^6) = conj(V) = V^-1 to compute (w*N_O, D_O) directly in Fp6/Fp.
    """
    xi = V.xi
    beta = V.beta
    # Extract even (c0) and odd (c1) Fp6 parts
    v0 = (V.c[0], V.c[2], V.c[4])
    v1 = (V.c[1], V.c[3], V.c[5])
    u0_raw = (U.c[0], U.c[2], U.c[4])
    u1_raw = (U.c[1], U.c[3], U.c[5])

    s0 = (v0[0] * 2, v0[1] * 2, v0[2] * 2)
    u0 = (u0_raw[0] * 2, u0_raw[1] * 2, u0_raw[2] * 2)
    pe = _fp6_mul(u0_raw, v0, xi)
    po = _fp6_mul(u1_raw, v1, xi)
    # po * v = (po[2]*xi, po[0], po[1])
    w0 = (
        (pe[0] - po[2] * xi) * 2,
        (pe[1] - po[0]) * 2,
        (pe[2] - po[1]) * 2,
    )

    # Characteristic polynomial P2(Y) = Y^3 + t1*Y^2 + t2*Y + t3 of s0 over Fp2
    a0, a1, a2 = s0
    a0_sq, a1_sq, a2_sq = a0.sq(), a1.sq(), a2.sq()
    a1a2 = a1 * a2
    t1 = -(a0 * 3)
    t2 = (a0_sq - a1a2 * xi) * 3
    t3 = -(a0_sq * a0 + (a1_sq * a1) * xi + (a2_sq * a2) * xi.sq() - (a0 * a1a2) * xi * 3)

    # M_s(Y) = P2(Y) * conj(P2)(Y) = Y^6 + e1*Y^5 + ... + e6 in Fp[Y]
    def fp2_dot(x: Fp2, y: Fp2) -> int:
        return (x.c0 * y.c0 - beta * x.c1 * y.c1) % p

    n1, n2, n3 = t1.norm(), t2.norm(), t3.norm()
    d12, d13, d23 = fp2_dot(t1, t2), fp2_dot(t1, t3), fp2_dot(t2, t3)
    e = [
        1,
        (2 * t1.c0) % p,
        (n1 + 2 * t2.c0) % p,
        (2 * (d12 + t3.c0)) % p,
        (n2 + 2 * d13) % p,
        (2 * d23) % p,
        n3 % p,
    ]

    # Expand palindromic D_O(X) = X^6 * M_s(X + X^-1)
    c = [
        e[0],
        e[1],
        (6 * e[0] + e[2]) % p,
        (5 * e[1] + e[3]) % p,
        (15 * e[0] + 4 * e[2] + e[4]) % p,
        (10 * e[1] + 3 * e[3] + e[5]) % p,
        (20 * e[0] + 6 * e[2] + 2 * e[4] + e[6]) % p,
    ]
    D_fp = [c[i] if i <= 6 else c[12 - i] for i in range(13)]

    # Powers s0^2..s0^5 in Fp6 and Fp-traces
    s2 = _fp6_mul(s0, s0, xi)
    s3 = _fp6_mul(s2, s0, xi)
    s4 = _fp6_mul(s2, s2, xi)
    s5 = _fp6_mul(s4, s0, xi)
    sp = (s0, s2, s3, s4, s5)
    tau_u = [(6 * u0[0].c0) % p] + [_fp6_trace_prod_fp(u0, sj, xi, p) for sj in sp]
    tau_w = [(6 * w0[0].c0) % p] + [_fp6_trace_prod_fp(w0, sj, xi, p) for sj in sp]

    pu = [sum(e[k] * tau_u[5 - m - k] for k in range(6 - m)) % p for m in range(6)]
    pw = [sum(e[k] * tau_w[5 - m - k] for k in range(6 - m)) % p for m in range(6)]

    def expand_pal10(q_vec: List[int]) -> List[int]:
        q0, q1, q2, q3, q4, q5 = q_vec
        half = [
            q5,
            q4,
            (5 * q5 + q3) % p,
            (4 * q4 + q2) % p,
            (10 * q5 + 3 * q3 + q1) % p,
            (6 * q4 + 2 * q2 + q0) % p,
        ]
        return [half[i] if i <= 5 else half[10 - i] for i in range(11)]

    Qu = expand_pal10(pu)
    Qw = expand_pal10(pw)
    N_raw = [Qu[0]] + [(Qu[i] - Qw[i - 1]) % p for i in range(1, 11)] + [(-Qw[10]) % p]
    N_fp = [(weight * v) % p for v in N_raw]
    return N_fp, D_fp


def subproduct_tree_monic_split_fp(leaves: List[Tuple[List[int], List[int]]], p: int) -> Tuple[List[int], List[int]]:
    nodes = []
    for N_leaf, D_leaf in leaves:
        assert D_leaf[0] == 1
        Dt_leaf = D_leaf[1:]
        assert len(N_leaf) == len(Dt_leaf)
        nodes.append((N_leaf, Dt_leaf))
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 == len(nodes):
                nxt.append(nodes[i])
            else:
                N1, Dt1 = nodes[i]
                N2, Dt2 = nodes[i + 1]
                m = max(len(Dt1), len(Dt2))
                ntt_len = 2 * (1 << (m - 1).bit_length())
                p_dt = poly_mul_fp(Dt1, Dt2, p)
                p_n1 = poly_mul_fp(N1, Dt2, p)
                p_n2 = poly_mul_fp(N2, Dt1, p)
                assert len(p_dt) < ntt_len and len(p_n1) < ntt_len and len(p_n2) < ntt_len
                Dt_out = poly_add_fp(poly_add_fp(Dt1, Dt2, p), [0] + p_dt, p)
                N_out = poly_add_fp(poly_add_fp(N1, N2, p), [0] + poly_add_fp(p_n1, p_n2, p), p)
                nxt.append((N_out, Dt_out))
        nodes = nxt
    N_root, Dt_root = nodes[0]
    return N_root, [1] + Dt_root


def subproduct_tree_fp(leaves: List[Tuple[List[int], List[int]]], p: int) -> Tuple[List[int], List[int]]:
    nodes = list(leaves)
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 == len(nodes):
                nxt.append(nodes[i])
            else:
                N1, D1 = nodes[i]
                N2, D2 = nodes[i + 1]
                N_out = poly_add_fp(poly_mul_fp(N1, D2, p), poly_mul_fp(N2, D1, p), p)
                D_out = poly_mul_fp(D1, D2, p)
                nxt.append((N_out, D_out))
        nodes = nxt
    return nodes[0]


def block_stream_cyclic_B(
    N_poly: List[int],
    D: List[int],
    D_inv_B: List[int],
    D_eff: int,
    B: int,
    n_blocks: int,
    p: int,
) -> Tuple[List[int], int]:
    assert B > D_eff and len(D) == D_eff + 1 and len(D_inv_B) == B
    R = [N_poly[i] if i < len(N_poly) else 0 for i in range(B)]
    out = []
    cyclic_updates = 0
    for blk in range(n_blocks):
        F_t = poly_mul_fp(R, D_inv_B, p, trunc=B)
        out.extend(F_t)
        if blk + 1 < n_blocks:
            C_t = poly_mul_cyclic_fp(F_t, D, B, p)
            R = [(R[i] - C_t[i]) % p for i in range(B)]
            cyclic_updates += 1
            for i in range(D_eff, B):
                assert R[i] == 0
    return out, cyclic_updates


def canonicalize_frob_gt(elem: Fp12) -> Tuple[Tuple[int, ...], int]:
    cur = elem
    best_key = tuple(cur.to_fp_vec())
    best_t = 0
    for t in range(1, 12):
        cur = cur.frob(1)
        k = tuple(cur.to_fp_vec())
        if k < best_key:
            best_key = k
            best_t = t
    return best_key, best_t


def build_sorted_gt_table(g: Fp12, reps: List[int]) -> Tuple[List[Tuple[int, ...]], List[Tuple[int, int]]]:
    entries = []
    for h in reps:
        gh = g ** h
        key, t_shift = canonicalize_frob_gt(gh)
        entries.append((key, h, t_shift))
    entries.sort(key=lambda e: e[0])
    return [e[0] for e in entries], [(e[1], e[2]) for e in entries]


def _build_pow_table(base: Fp12, r: int) -> List[Fp12]:
    """Precompute [base^0, base^1, ..., base^(r-1)] for small toy curves (r <= 4096)."""
    tbl = [Fp12.one(base.xi)]
    cur = base
    for _ in range(1, r):
        tbl.append(cur)
        cur = cur * base
    return tbl


def weighted_period_direct(
    g: Fp12, H: List[int], ks: List[int], ws: List[int], a: int, p: int, r: int,
    g_pows: Optional[List[Fp12]] = None,
) -> int:
    tot = 0
    for k_s, w_s in zip(ks, ws):
        acc_c0 = 0
        ka = (k_s * a) % r
        for h in H:
            e = (ka * h) % r
            elem = g_pows[e] if g_pows is not None else (g ** e)
            acc_c0 += elem.c[0].c0
        tot = (tot + w_s * (acc_c0 % p)) % p
    return tot


def run_weighted_e2e_solver(
    C: CurveSpec,
    P,
    z: Fp12,
    d: int,
    L: int,
    M_pos: int,
    M_neg: int,
    seed: int = 2026,
    force_edge: Optional[str] = None,
    max_attempts: int = 1,
    verify_cap: int = 1,
    check_monic_split_vs_std: bool = False,
    forced_params: Optional[Tuple[int, int, int, int, List[int], List[int]]] = None,
):
    """Complete FAPI-1 (recq) solver: given nonidentity P in G1 and z in GT, recover Q in G2 with e(P, Q) = z."""
    r, p = C.r, C.p
    if z == Fp12.one(C.xi):
        return None, {"edge": "z=1", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}

    g = pairing_fixed(C, P, C.Q)
    H, reps = find_subgroup_cosets(r, p, d)
    keys_tbl, meta_tbl = build_sorted_gt_table(g, reps)
    p_mod_r = p % r

    rng = random.Random(seed)
    if forced_params is not None:
        _, _, _, _, ks, ws = forced_params
    else:
        ks = [rng.randrange(1, r) for _ in range(L)]
        while True:
            ws = [rng.randrange(0, p) for _ in range(L)]
            if any(w != 0 for w in ws):
                break

    for attempt in range(max_attempts):
        if forced_params is not None:
            alpha, beta, gamma, delta, _, _ = forced_params
        else:
            alpha = rng.randrange(0, r)
            beta = 0 if (force_edge == "beta=0" and attempt == 0) else rng.randrange(0, r)
            gamma = rng.randrange(0, r)
            delta = 0 if (force_edge == "delta=0" and attempt == 0) else rng.randrange(0, r)
        if beta == 0 or delta == 0:
            if max_attempts == 1:
                return None, {"edge": "zero_step_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
            continue
        if force_edge == "zero_denom":
            gamma = (-delta) % r

        U_A = z * (g ** alpha)
        V_A = g ** beta
        U_B = g ** gamma
        V_B = g ** delta

        ua_pows = _build_pow_table(U_A, r) if r <= 2048 else None
        va_pows = _build_pow_table(V_A, r) if r <= 2048 else None
        ub_pows = _build_pow_table(U_B, r) if r <= 2048 else None
        vb_pows = _build_pow_table(V_B, r) if r <= 2048 else None
        g_pows = _build_pow_table(g, r) if r <= 2048 else None

        leaves_A, leaves_B = [], []
        for k_s, w_s in zip(ks, ws):
            for h in reps:
                kh = (k_s * h) % r
                u_a_kh = ua_pows[kh] if ua_pows is not None else (U_A ** kh)
                v_a_kh = va_pows[kh] if va_pows is not None else (V_A ** kh)
                u_b_kh = ub_pows[kh] if ub_pows is not None else (U_B ** kh)
                v_b_kh = vb_pows[kh] if vb_pows is not None else (V_B ** kh)
                leaves_A.append(orbit_leaf_fp(u_a_kh, v_a_kh, w_s, p))
                leaves_B.append(orbit_leaf_fp(u_b_kh, v_b_kh, w_s, p))

        N_A, D_A = subproduct_tree_monic_split_fp(leaves_A, p)
        N_B, D_B = subproduct_tree_monic_split_fp(leaves_B, p)
        if check_monic_split_vs_std:
            N_A_std, D_A_std = subproduct_tree_fp(leaves_A, p)
            N_B_std, D_B_std = subproduct_tree_fp(leaves_B, p)
            assert N_A == N_A_std and D_A == D_A_std
            assert N_B == N_B_std and D_B == D_B_std

        D_eff = L * d
        assert len(D_A) == D_eff + 1 and len(D_B) == D_eff + 1
        for k in range(D_eff // 2):
            assert D_A[k] == D_A[D_eff - k] and D_B[k] == D_B[D_eff - k]

        B = 1 << D_eff.bit_length()
        D_A_inv = poly_inv_mod_xk(D_A, B, p)
        D_B_inv = poly_inv_mod_xk(D_B, B, p)

        n_blk_pos = max(1, math.ceil(M_pos / B))
        n_blk_neg = max(0, math.ceil(M_neg / B))

        rev_neg_NA = [(-N_A[D_eff - 1 - k]) % p for k in range(D_eff)]
        rev_neg_NB = [(-N_B[D_eff - 1 - k]) % p for k in range(D_eff)]

        A_pos_raw, cu1 = block_stream_cyclic_B(N_A, D_A, D_A_inv, D_eff, B, n_blk_pos, p)
        A_neg_raw, cu2 = block_stream_cyclic_B(rev_neg_NA, D_A, D_A_inv, D_eff, B, n_blk_neg, p) if n_blk_neg > 0 else ([], 0)
        B_pos_raw, cu3 = block_stream_cyclic_B(N_B, D_B, D_B_inv, D_eff, B, n_blk_pos, p)
        B_neg_raw, cu4 = block_stream_cyclic_B(rev_neg_NB, D_B, D_B_inv, D_eff, B, n_blk_neg, p) if n_blk_neg > 0 else ([], 0)
        total_cyclic_updates = cu1 + cu2 + cu3 + cu4

        list_A = [(A_pos_raw[i], i) for i in range(M_pos)] + [(A_neg_raw[k], -(k + 1)) for k in range(M_neg)]
        list_B = [(B_pos_raw[j], j) for j in range(M_pos)] + [(B_neg_raw[k], -(k + 1)) for k in range(M_neg)]

        # Direct spot-check of multi-block streaming outputs
        sample_indices = set([0, M_pos - 1] + [b * B + 3 for b in range(n_blk_pos) if b * B + 3 < M_pos])
        for val_b, j in list_B:
            if j in sample_indices or (j < 0 and (-j - 1) in sample_indices):
                assert val_b == weighted_period_direct(g, H, ks, ws, (gamma + j * delta) % r, p, r, g_pows=g_pows)

        verified_cands = 0
        fp_rejected = 0
        skipped_zero_denom = 0

        list_A.sort()
        list_B.sort()
        ia = ib = 0
        while ia < len(list_A) and ib < len(list_B):
            va, vb = list_A[ia][0], list_B[ib][0]
            if va < vb:
                ia += 1
            elif vb < va:
                ib += 1
            else:
                ia2 = ia
                while ia2 < len(list_A) and list_A[ia2][0] == va:
                    ia2 += 1
                ib2 = ib
                while ib2 < len(list_B) and list_B[ib2][0] == vb:
                    ib2 += 1
                for p_a in range(ia, ia2):
                    idx_i = list_A[p_a][1]
                    for p_b in range(ib, ib2):
                        idx_j = list_B[p_b][1]
                        b_val = (gamma + idx_j * delta) % r
                        if b_val == 0:
                            skipped_zero_denom += 1
                            continue
                        if verified_cands >= verify_cap:
                            return None, {
                                "edge": "cap_exhausted",
                                "verified_cands": verified_cands,
                                "fp_rejected": fp_rejected,
                                "cyclic_updates": total_cyclic_updates,
                            }
                        verified_cands += 1
                        b_inv = pow(b_val, -1, r)
                        W = (z * (g ** ((alpha + idx_i * beta) % r))) ** b_inv
                        key_W, t_W = canonicalize_frob_gt(W)
                        pos = bisect.bisect_left(keys_tbl, key_W)
                        if pos < len(keys_tbl) and keys_tbl[pos] == key_W:
                            h_rep, t_rep = meta_tbl[pos]
                            shift = (t_rep - t_W) % 12
                            h_exact = (h_rep * pow(p_mod_r, shift, r)) % r
                            x_rec = (h_exact * b_val - alpha - idx_i * beta) % r
                            Q_rec = C.mul2(x_rec, C.Q)
                            if pairing_fixed(C, P, Q_rec) == z:
                                return Q_rec, {
                                    "attempt": attempt + 1,
                                    "verified_cands": verified_cands,
                                    "fp_rejected": fp_rejected,
                                    "skipped_zero_denom": skipped_zero_denom,
                                    "cyclic_updates": total_cyclic_updates,
                                    "n_blk_pos": n_blk_pos,
                                    "n_blk_neg": n_blk_neg,
                                    "D_eff": D_eff,
                                    "B": B,
                                }
                        fp_rejected += 1
                        if verified_cands >= verify_cap:
                            return None, {
                                "edge": "cap_exhausted",
                                "verified_cands": verified_cands,
                                "fp_rejected": fp_rejected,
                                "cyclic_updates": total_cyclic_updates,
                            }
                ia, ib = ia2, ib2
    return None, {"edge": "no_collision_in_budget"}


def test_2d_cyclic_and_palindromic_ntt(seed: int = 1) -> Dict:
    q, g = 12289, 11

    def ntt(a: List[int], inv: bool = False) -> List[int]:
        n = len(a)
        out = list(a)
        j = 0
        for i in range(1, n):
            bit = n >> 1
            while j & bit:
                j ^= bit
                bit >>= 1
            j ^= bit
            if i < j:
                out[i], out[j] = out[j], out[i]
        length = 2
        while length <= n:
            wlen = pow(g, (q - 1) // length, q)
            if inv:
                wlen = pow(wlen, -1, q)
            for i in range(0, n, length):
                w = 1
                for k in range(length // 2):
                    u = out[i + k]
                    v = (out[i + k + length // 2] * w) % q
                    out[i + k] = (u + v) % q
                    out[i + k + length // 2] = (u - v) % q
                    w = (w * wlen) % q
            length <<= 1
        if inv:
            n_inv = pow(n, -1, q)
            out = [(x * n_inv) % q for x in out]
        return out

    def mul_2d_cyclic(A: List[int], D: List[int], N1: int, N2: int) -> List[int]:
        B = N1 * N2
        def fwd_2d(vec: List[int]) -> List[List[int]]:
            rows = [ntt(vec[r * N1 : (r + 1) * N1] + [0] * N1, inv=False) for r in range(N2)]
            return [ntt([rows[r][c] for r in range(N2)], inv=False) for c in range(2 * N1)]
        FA, FD = fwd_2d(A), fwd_2d(D)
        FP = [[(FA[c][r] * FD[c][r]) % q for r in range(N2)] for c in range(2 * N1)]
        cols = [ntt(col, inv=True) for col in FP]
        rows = [ntt([cols[c][r] for c in range(2 * N1)], inv=True) for r in range(N2)]
        out = [0] * B
        for r in range(N2):
            rp = (r - 1) % N2
            for x in range(N1):
                out[r * N1 + x] = (rows[r][x] + rows[rp][N1 + x]) % q
        return out

    rng = random.Random(2026 + seed)
    for N1, N2 in [(8, 4), (16, 8)]:
        B = N1 * N2
        A = [rng.randrange(q) for _ in range(B)]
        D = [rng.randrange(q) for _ in range(B)]
        ref = [0] * B
        for i in range(B):
            for j in range(B):
                ref[(i + j) % B] = (ref[(i + j) % B] + A[i] * D[j]) % q
        assert mul_2d_cyclic(A, D, N1, N2) == ref

    for twoM, deg in [(64, 24), (256, 120)]:
        m = deg // 2
        half = [rng.randrange(q) for _ in range(m)]
        D = half + [rng.randrange(q)] + list(reversed(half))
        M = twoM // 2
        s = [0] * twoM
        s[0] = D[m]
        for j in range(1, m + 1):
            s[j] = s[twoM - j] = D[m - j]
        E = [s[2 * j] for j in range(M)]
        O = [s[2 * j + 1] for j in range(M)]
        w = pow(g, (q - 1) // twoM, q)
        I = pow(w, M // 2, q)
        Zh = ntt([(E[j] + I * O[j]) % q for j in range(M)], inv=False)
        S_hat = [0] * twoM
        e0, o0 = sum(E) % q, sum(O) % q
        S_hat[0], S_hat[M] = (e0 + o0) % q, (e0 - o0) % q
        w2, wk, w2k = (w * w) % q, w, (w * w) % q
        for k in range(1, M):
            Oh = ((Zh[M - k] - Zh[k]) * pow((I * (w2k - 1)) % q, -1, q)) % q
            Eh = (Zh[k] - I * Oh) % q
            t = (wk * Oh) % q
            S_hat[k], S_hat[k + M] = (Eh + t) % q, (Eh - t) % q
            wk = (wk * w) % q
            w2k = (w2k * w2) % q
        wm, wmk = pow(w, m, q), 1
        D_hat = [0] * twoM
        for k in range(twoM):
            D_hat[k] = (wmk * S_hat[k]) % q
            wmk = (wmk * wm) % q
        assert D_hat == ntt(D + [0] * (twoM - len(D)), inv=False)

    return {"cyclic_2d_ntt_exact_ok": True, "palindromic_dct1_half_ntt_ok": True}


def run_e2e_recq_suite(quick: bool = True, seed: int = 1) -> Dict:
    rng = random.Random(777 + seed)

    # 1. Multi-block cyclic streaming + constant-1 split (1+X*D_tilde) exact cross-check
    mb_cases = [("BLS12_u4", 12, 2, 128, 96)]
    if not quick:
        mb_cases.append(("BLS12_u-5", 24, 2, 256, 256))
    mb_results = []
    for cname, d, L, M_pos, M_neg in mb_cases:
        C = CURVES[cname]
        assert M_pos + M_neg < C.r
        b_chal = rng.randrange(2, C.r)  # Non-generator P = [b]P0
        P_chal = C.mul1(b_chal, C.P)
        x_true = rng.randrange(1, C.r)
        Q_true = C.mul2(x_true, C.Q)
        z = pairing_fixed(C, P_chal, Q_true)
        Q_rec, info = run_weighted_e2e_solver(
            C, P_chal, z, d, L, M_pos, M_neg,
            seed=200 + d, max_attempts=1, verify_cap=10, check_monic_split_vs_std=True,
        )
        assert Q_rec == Q_true and pairing_fixed(C, P_chal, Q_rec) == z
        assert info["n_blk_pos"] == 4 and info["n_blk_neg"] >= 3 and info["cyclic_updates"] >= 10
        mb_results.append({
            "curve": cname, "d": d, "L": L,
            "blocks": f"{info['n_blk_pos']}+{info['n_blk_neg']}",
            "cyclic_updates": info["cyclic_updates"],
            "monic_split_exact": True,
            "recovered_exact_Q": True,
        })

    # 2. Full L=56, verify_cap=1, max_attempts=1 E2E on BLS12_u4 and BLS12_u-5 with P = [b]P0
    l56_cases = [("BLS12_u4", 12, 56, 8, 6)]
    if not quick:
        l56_cases.append(("BLS12_u-5", 24, 56, 8, 6))
    l56_results = []
    for cname, d, L, M_pos, M_neg in l56_cases:
        C = CURVES[cname]
        b_chal = rng.randrange(2, C.r)
        P_chal = C.mul1(b_chal, C.P)
        x_true = rng.randrange(1, C.r)
        Q_true = C.mul2(x_true, C.Q)
        z = pairing_fixed(C, P_chal, Q_true)
        Q_rec, info = run_weighted_e2e_solver(
            C, P_chal, z, d, L, M_pos, M_neg,
            seed=100 + L, max_attempts=1, verify_cap=1,
        )
        assert Q_rec == Q_true and pairing_fixed(C, P_chal, Q_rec) == z
        assert info["verified_cands"] == 1 and info["fp_rejected"] == 0
        l56_results.append({
            "curve": cname, "d": d, "L": L, "D_eff": info["D_eff"], "B": info["B"],
            "verified_cands": info["verified_cands"], "fp_rejected": info["fp_rejected"],
            "recovered_exact_Q": True,
        })

    # 3. Negative control: BLS12_u4 d=12 alias T(23) == T(27) == 406 mod 727
    C4 = CURVES["BLS12_u4"]
    H4, reps4 = find_subgroup_cosets(C4.r, C4.p, 12)
    g4 = pairing_fixed(C4, C4.P, C4.Q)
    g4_pows = _build_pow_table(g4, C4.r)
    # Cross-check fast palindromic Fp6 orbit_leaf_fp against direct Fp12 orbit_leaf_fp_naive
    assert orbit_leaf_fp(g4_pows[19], g4_pows[7], 123, C4.p) == orbit_leaf_fp_naive(g4_pows[19], g4_pows[7], 123, C4.p)
    t23 = weighted_period_direct(g4, H4, [1], [1], 23, C4.p, C4.r, g_pows=g4_pows)
    t27 = weighted_period_direct(g4, H4, [1], [1], 27, C4.p, C4.r, g_pows=g4_pows)
    assert ((23 * pow(27, -1, C4.r)) % C4.r) not in H4
    assert t23 == t27 == 406
    rng_nc = random.Random(999)
    ks56 = [rng_nc.randrange(1, C4.r) for _ in range(56)]
    ws56 = [rng_nc.randrange(1, C4.p) for _ in range(56)]
    assert weighted_period_direct(g4, H4, ks56, ws56, 23, C4.p, C4.r, g_pows=g4_pows) != weighted_period_direct(g4, H4, ks56, ws56, 27, C4.p, C4.r, g_pows=g4_pows)

    # 4. Edge cases: z = 1 -> Q = infinity, beta = 0, delta = 0, zero_denom
    Q_id, info_id = run_weighted_e2e_solver(C4, C4.P, Fp12.one(C4.xi), 12, 4, 6, 4)
    assert Q_id is None and info_id["edge"] == "z=1" and pairing_fixed(C4, C4.P, Q_id) == Fp12.one(C4.xi)

    Q_true = C4.mul2(17, C4.Q)
    z17 = pairing_fixed(C4, C4.P, Q_true)
    for edge in ("beta=0", "delta=0"):
        Q_ab, info_ab = run_weighted_e2e_solver(C4, C4.P, z17, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=1)
        assert Q_ab is None and info_ab["edge"] == "zero_step_aborted"
        Q_rec, _ = run_weighted_e2e_solver(C4, C4.P, z17, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=5)
        assert Q_rec == Q_true and pairing_fixed(C4, C4.P, Q_rec) == z17
    Q_zd, _ = run_weighted_e2e_solver(C4, C4.P, z17, 12, 4, 8, 6, seed=314, force_edge="zero_denom", max_attempts=5)
    assert Q_zd == Q_true and pairing_fixed(C4, C4.P, Q_zd) == z17

    # 5. F2 F(0)-alias regression test (L=56, verify_cap=1): F(A_0) == F(0) ignored, exact Q on #1
    rng_f0 = random.Random(202603)
    ks_f0 = [rng_f0.randrange(1, C4.r) for _ in range(56)]
    a0_nz = 5
    deltas_f0 = [(weighted_period_direct(g4, H4, [k_s], [1], a0_nz, C4.p, C4.r, g_pows=g4_pows) - 12) % C4.p for k_s in ks_f0]
    pivot = next(idx for idx in range(55, -1, -1) if deltas_f0[idx] != 0)
    ws_f0 = [rng_f0.randrange(1, C4.p) for _ in range(56)]
    partial = sum(ws_f0[s] * deltas_f0[s] for s in range(56) if s != pivot) % C4.p
    ws_f0[pivot] = ((-partial) * pow(deltas_f0[pivot], -1, C4.p)) % C4.p
    f0_val = (12 * sum(ws_f0)) % C4.p
    assert weighted_period_direct(g4, H4, ks_f0, ws_f0, a0_nz, C4.p, C4.r, g_pows=g4_pows) == f0_val
    b0_gen = 9
    assert weighted_period_direct(g4, H4, ks_f0, ws_f0, b0_gen, C4.p, C4.r, g_pows=g4_pows) != f0_val
    forced_f0 = ((a0_nz - 17) % C4.r, (b0_gen - a0_nz) % C4.r, b0_gen, 4, ks_f0, ws_f0)
    Q_f0, info_f0 = run_weighted_e2e_solver(
        C4, C4.P, z17, 12, 56, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_f0
    )
    assert Q_f0 == Q_true and info_f0["verified_cands"] == 1 and info_f0["fp_rejected"] == 0

    # 6. Exact {g^h} table rejects alias (23, 27), plus forced-alias cap=1 vs cap=2 test
    keys4, _ = build_sorted_gt_table(g4, reps4)
    W_alias = (z17 * (g4 ** ((23 - 17) % C4.r))) ** pow(27, -1, C4.r)
    key_al, _ = canonicalize_frob_gt(W_alias)
    pos_al = bisect.bisect_left(keys4, key_al)
    assert not (pos_al < len(keys4) and keys4[pos_al] == key_al)

    e_gen = next(e for e in range(1, C4.r) if weighted_period_direct(g4, H4, [1], [1], e, C4.p, C4.r, g_pows=g4_pows) > t23)
    forced_cap = ((23 - 17) % C4.r, (e_gen - 23) % C4.r, 27, (e_gen - 27) % C4.r, [1], [1])
    Q_cap1, info_cap1 = run_weighted_e2e_solver(
        C4, C4.P, z17, 12, 1, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_cap
    )
    assert Q_cap1 is None and info_cap1["edge"] == "cap_exhausted"
    assert info_cap1["verified_cands"] == 1 and info_cap1["fp_rejected"] == 1

    Q_cap2, info_cap2 = run_weighted_e2e_solver(
        C4, C4.P, z17, 12, 1, 2, 0, max_attempts=1, verify_cap=2, forced_params=forced_cap
    )
    assert Q_cap2 == Q_true and info_cap2["verified_cands"] == 2 and info_cap2["fp_rejected"] == 1

    ntt_checks = test_2d_cyclic_and_palindromic_ntt(seed=seed)

    return {
        "multiblock_cyclic_streaming": mb_results,
        "l56_verify_cap_1": l56_results,
        "edge_z_eq_1_infinity_ok": True,
        "edge_zero_step_and_zero_denom_ok": True,
        "negative_control_T23_eq_T27_406_separated_ok": True,
        "f2_F0_alias_regression_L56_cap1_ok": True,
        "f2_forced_alias_cap1_abort_cap2_recover_ok": True,
        "ntt_2d_and_dct1": ntt_checks,
    }
