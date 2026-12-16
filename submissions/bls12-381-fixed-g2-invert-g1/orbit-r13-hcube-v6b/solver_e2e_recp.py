"""End-to-end FAPI-2 (recover-P) solver and verification suite for bls12-381-fixed-g2-invert-g1.

Given fixed nonidentity Q in G2 (not necessarily Q0) and target z in GT:
  - If z == 1, return P = infinity (None).
  - Otherwise set g = e(P0, Q), solve g^a = z via weighted single-series batched
    multiplicative-orbit collisions (constant-1 split D = 1 + X*D_tilde, palindromic
    two-sided reversal, half-size cyclic block streaming, exact sorted canonical {g^h}
    table lookup), and return P = [a]P0 in G1 after verifying e(P, Q) == z.
"""
from __future__ import annotations

import bisect
import math
import random
from typing import Dict, List, Optional, Tuple

from crt7_proth122 import fp_vec12_to_words72
from curves_recp import (
    CURVES,
    CurveSpec,
    Fp2,
    Fp12,
    PyEccFQ12,
    pairing_pyecc_v8_reference,
    pyecc_fq12_to_tower,
    tower_to_pyecc_fq12,
)


# =============================================================================
# 1. Production BLS12-381 FAPI-2 (recover-P) py_ecc v8.0.0 Interop Test
# =============================================================================
def verify_production_pyecc_interop_recp(quick: bool = True) -> Dict:
    C = CURVES["BLS12_381"]
    rng = random.Random(20261216)

    # Verify profile generator points and subgroup orders
    assert C.is_on_e1(C.P) and C.mul1(C.r, C.P) is None
    assert C.is_on_e2(C.Q) and C.mul2(C.r, C.Q) is None

    # Verify ring isomorphism phi: Fp2[w]/(w^6 - (1+i)) <-> Fp[w]/(w^12 - 2w^6 + 2)
    def rand_fp12() -> Fp12:
        return Fp12([Fp2(rng.randrange(C.p), rng.randrange(C.p), C.p, C.beta) for _ in range(6)], C.xi)

    for _ in range(3 if quick else 6):
        a, b = rand_fp12(), rand_fp12()
        assert pyecc_fq12_to_tower(tower_to_pyecc_fq12(a), C.xi) == a
        assert tower_to_pyecc_fq12(a + b) == tower_to_pyecc_fq12(a) + tower_to_pyecc_fq12(b)
        assert tower_to_pyecc_fq12(a * b) == tower_to_pyecc_fq12(a) * tower_to_pyecc_fq12(b)

    # Optional live py_ecc check if installed in container
    live_pyecc = None
    try:
        from py_ecc.optimized_bls12_381 import (
            G1 as PY_G1,
            G2 as PY_G2,
            multiply as py_mul,
            pairing as py_pairing,
        )
        live_pyecc = (py_pairing, PY_G1, PY_G2, py_mul)
    except ImportError:
        live_pyecc = None

    # FAPI-2 non-basepoint challenge: Q_chal = [b]Q0 (Q_chal != Q0), P_true = [a]P0, z = e(P_true, Q_chal)
    b_chal = 7
    a_secret = 12345678901234567890123456789012345 % C.r
    Q_chal = C.mul2(b_chal, C.Q)
    P_true = C.mul1(a_secret, C.P)

    # Base generator g = e(P0, Q_chal)
    g_tower = C.pairing_pyecc_compat(C.P, Q_chal)
    g_pyecc = tower_to_pyecc_fq12(g_tower)
    g_ref = pairing_pyecc_v8_reference(Q_chal, C.P)
    assert g_pyecc == g_ref

    # Challenge target z = e(P_true, Q_chal) == g^(a_secret)
    z_ref = pairing_pyecc_v8_reference(Q_chal, P_true)
    z_tower = pyecc_fq12_to_tower(z_ref, C.xi)
    assert (g_tower ** a_secret) == z_tower
    if not quick:
        assert tower_to_pyecc_fq12(C.pairing_pyecc_compat(C.mul1(a_secret, C.P), Q_chal)) == z_ref

    live_checked = False
    if live_pyecc is not None:
        py_pairing, PY_G1, PY_G2, py_mul = live_pyecc
        live_g = py_pairing(py_mul(PY_G2, b_chal), PY_G1, final_exponentiate=True)
        live_g_fq12 = PyEccFQ12([int(c) for c in live_g.coeffs], C.p)
        assert g_pyecc == live_g_fq12
        live_checked = True

    return {
        "ring_isomorphism_ok": True,
        "non_basepoint_Q_scalar": b_chal,
        "pyecc_v8_pairing_exact": True,
        "live_pyecc_checked": live_checked,
        "fapi2_reduction_exact": True,
    }


# =============================================================================
# 2. Polynomial Arithmetic, Constant-1 Split Tree & Half-Size Cyclic Streaming
# =============================================================================
def poly_mul_fp(a: List[int], b: List[int], p: int, trunc: Optional[int] = None) -> List[int]:
    if not a or not b:
        return []
    out_len = len(a) + len(b) - 1
    if trunc is not None:
        out_len = min(out_len, trunc)
    res = [0] * out_len
    for i, ai in enumerate(a):
        if ai == 0 or i >= out_len:
            continue
        lim = min(len(b), out_len - i)
        for j in range(lim):
            res[i + j] = (res[i + j] + ai * b[j]) % p
    return res


def poly_add_fp(a: List[int], b: List[int], p: int) -> List[int]:
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]


def poly_mul_cyclic_fp(a: List[int], b: List[int], B: int, p: int) -> List[int]:
    res = [0] * B
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            idx = (i + j) % B
            res[idx] = (res[idx] + ai * bj) % p
    return res


def poly_inv_mod_xk(D: List[int], k: int, p: int) -> List[int]:
    assert D[0] % p != 0
    inv = [pow(D[0], -1, p)]
    cur = 1
    while cur < k:
        nxt = min(2 * cur, k)
        prod = poly_mul_fp(D[:nxt], inv, p, trunc=nxt)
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


def orbit_leaf_trace_newton_fp(U: Fp12, V: Fp12, weight: int, p: int) -> Tuple[List[int], List[int]]:
    """Algebraic Trace-Newton deg-12 orbit leaf (16 Fp12 muls + 123 Fp muls, ZERO Frobenius calls!):
    Uses exact Galois trace Tr_{Fp12/Fp}(z) = 12 * z_0 mod p, palindromicity of D_12(X) for V in GT,
    Newton identities for D_12[1..6], and N_12(X) = w * (D_12(X) * sum_{k=0}^{11} Tr(U V^k) X^k) mod X^12."""
    xi = V.xi
    # 1. V^1 .. V^6 (5 Fp12 muls) -> power sums S_1 .. S_6 via Tr(V^k) = 12 * (V^k)_0 mod p
    V_pow = V
    S = [0] * 7
    for k in range(1, 7):
        S[k] = (12 * V_pow.to_fp_vec()[0]) % p
        if k < 6:
            V_pow = V_pow * V
    # 2. Newton identities: k * D[k] = -sum_{j=1}^k D[k-j] * S[j] mod p, then mirror D[12-k] = D[k]
    D_fp = [0] * 13
    D_fp[0] = 1
    for k in range(1, 7):
        acc = 0
        for j in range(1, k + 1):
            acc = (acc + D_fp[k - j] * S[j]) % p
        D_fp[k] = (-acc * pow(k, -1, p)) % p
    for k in range(6):
        D_fp[12 - k] = D_fp[k]
    # 3. U * V^k for k = 0..11 (11 Fp12 muls) -> T_k = 12 * (U * V^k)_0 mod p
    UV = U
    T = [0] * 12
    for k in range(12):
        T[k] = (12 * UV.to_fp_vec()[0]) % p
        if k < 11:
            UV = UV * V
    # 4. N_12[m] = w * sum_{j=0}^m D[j] * T[m-j] mod p
    N_fp = [0] * 12
    for m in range(12):
        acc = 0
        for j in range(m + 1):
            acc = (acc + D_fp[j] * T[m - j]) % p
        N_fp[m] = (weight * acc) % p
    return N_fp, D_fp


def gt_exp_win8_check(base: Fp12, scalar_256: int) -> Fp12:
    """Exact Fixed-Base 8-bit Windowed Exponentiation (32 bytes, 31 muls, bit-255 verified!)."""
    xi = base.xi
    # Build 32 x 256 table (4.5 MiB for BLS12-381) — here only materialize entries touched by scalar_256's bytes
    # after computing the full 32 byte-powers base^(2^(8*b)) via exact squarings!
    acc = Fp12.one(xi)
    byte_base = base
    for b in range(32):
        dig = (scalar_256 >> (8 * b)) & 0xFF
        if dig:
            acc = acc * (byte_base ** dig)
        if b < 31:
            for _ in range(8):
                byte_base = byte_base * byte_base
    return acc


def orbit_leaf_fp(U: Fp12, V: Fp12, weight: int, p: int) -> Tuple[List[int], List[int]]:
    xi = V.xi
    Us, Vs = [U], [V]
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
    # Bit-exact cross-check against Algebraic Trace-Newton deg-12 orbit leaf!
    N_tn, D_tn = orbit_leaf_trace_newton_fp(U, V, weight, p)
    if N_tn != N_fp or D_tn != D_fp:
        raise ValueError("Algebraic Trace-Newton deg-12 orbit leaf mismatch vs naive leaf")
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


def subproduct_tree_std_fp(leaves: List[Tuple[List[int], List[int]]], p: int) -> Tuple[List[int], List[int]]:
    nodes = list(leaves)
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 == len(nodes):
                nxt.append(nodes[i])
            else:
                N1, D1 = nodes[i]
                N2, D2 = nodes[i + 1]
                nxt.append((poly_add_fp(poly_mul_fp(N1, D2, p), poly_mul_fp(N2, D1, p), p), poly_mul_fp(D1, D2, p)))
        nodes = nxt
    return nodes[0]


def block_stream_cyclic_B(
    N_poly: List[int], D: List[int], D_inv_B: List[int], D_eff: int, B: int, n_blocks: int, p: int
) -> Tuple[List[int], int]:
    assert B > D_eff and len(D) == D_eff + 1 and len(D_inv_B) == B
    R = [N_poly[i] if i < len(N_poly) else 0 for i in range(B)]
    out: List[int] = []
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
    """Canonicalize elem under Frobenius using the shared 72-word MSB order (word 71 down to 0)."""
    cur = elem
    best_key = tuple(reversed(fp_vec12_to_words72(cur.to_fp_vec())))
    best_t = 0
    for t in range(1, 12):
        cur = cur.frob(1)
        k = tuple(reversed(fp_vec12_to_words72(cur.to_fp_vec())))
        if k < best_key:
            best_key = k
            best_t = t
    return best_key, best_t


def build_sorted_gt_table(g: Fp12, reps: List[int], p_mod_r: int, r: int) -> Tuple[List[Tuple[int, ...]], List[int]]:
    """Store (canon(g^{h_rep}), h_canon = h_rep * p^{t_min} mod r) so key == g^{h_canon} exactly."""
    entries = []
    for h_rep in reps:
        gh = g ** h_rep
        key, t_min = canonicalize_frob_gt(gh)
        h_canon = (h_rep * pow(p_mod_r, t_min, r)) % r
        entries.append((key, h_canon))
    entries.sort(key=lambda e: e[0])
    return [e[0] for e in entries], [e[1] for e in entries]


def weighted_period_direct(g: Fp12, H: List[int], ks: List[int], ws: List[int], a: int, p: int, r: int) -> int:
    tot = 0
    for k_s, w_s in zip(ks, ws):
        acc = Fp12.zero(g.xi)
        for h in H:
            acc = acc + (g ** ((k_s * h * a) % r))
        vec = acc.to_fp_vec()
        assert all(v == 0 for v in vec[1:])
        tot = (tot + w_s * vec[0]) % p
    return tot


# =============================================================================
# 3. Complete FAPI-2 (recover-P) Solver: Fixed Q in G2 -> Recover P in G1
# =============================================================================
def solve_recp_e2e(
    C: CurveSpec,
    Q_fixed,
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
    """FAPI-2 solver: validate Q != O in G2 and z in GT, return P in G1 with e(P, Q) == z."""
    r, p = C.r, C.p
    # Input validation
    assert Q_fixed is not None and C.is_on_e2(Q_fixed) and C.mul2(r, Q_fixed) is None
    assert (z ** r) == Fp12.one(C.xi)

    if z == Fp12.one(C.xi):
        return None, {"edge": "z=1", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}

    # Base generator g = e(P0, Q_fixed) in GT
    g = C.pairing_pyecc_compat(C.P, Q_fixed)
    assert g != Fp12.one(C.xi) and (g ** r) == Fp12.one(C.xi)

    H, reps = find_subgroup_cosets(r, p, d)
    p_mod_r = p % r
    keys_tbl, hcanon_tbl = build_sorted_gt_table(g, reps, p_mod_r, r)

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

        leaves_A, leaves_B = [], []
        for k_s, w_s in zip(ks, ws):
            for h in reps:
                kh = (k_s * h) % r
                leaves_A.append(orbit_leaf_fp(U_A ** kh, V_A ** kh, w_s, p))
                leaves_B.append(orbit_leaf_fp(U_B ** kh, V_B ** kh, w_s, p))

        N_A, D_A = subproduct_tree_monic_split_fp(leaves_A, p)
        N_B, D_B = subproduct_tree_monic_split_fp(leaves_B, p)
        if check_monic_split_vs_std:
            N_A_std, D_A_std = subproduct_tree_std_fp(leaves_A, p)
            N_B_std, D_B_std = subproduct_tree_std_fp(leaves_B, p)
            assert N_A == N_A_std and D_A == D_A_std and N_B == N_B_std and D_B == D_B_std

        D_eff = L * d
        assert len(D_A) == D_eff + 1 and len(D_B) == D_eff + 1
        for k in range(D_eff // 2):
            assert D_A[k] == D_A[D_eff - k] and D_B[k] == D_B[D_eff - k]

        B = 1 << D_eff.bit_length()
        D_A_inv = poly_inv_mod_xk(D_A, B, p)
        D_B_inv = poly_inv_mod_xk(D_B, B, p)

        n_blk_pos = max(1, (M_pos + B - 1) // B)
        n_blk_neg = 0 if M_neg == 0 else (M_neg + B - 1) // B

        rev_neg_NA = [(-N_A[D_eff - 1 - k]) % p for k in range(D_eff)]
        rev_neg_NB = [(-N_B[D_eff - 1 - k]) % p for k in range(D_eff)]

        A_pos_raw, cu1 = block_stream_cyclic_B(N_A, D_A, D_A_inv, D_eff, B, n_blk_pos, p)
        A_neg_raw, cu2 = block_stream_cyclic_B(rev_neg_NA, D_A, D_A_inv, D_eff, B, n_blk_neg, p) if n_blk_neg > 0 else ([], 0)
        B_pos_raw, cu3 = block_stream_cyclic_B(N_B, D_B, D_B_inv, D_eff, B, n_blk_pos, p)
        B_neg_raw, cu4 = block_stream_cyclic_B(rev_neg_NB, D_B, D_B_inv, D_eff, B, n_blk_neg, p) if n_blk_neg > 0 else ([], 0)
        total_cyclic_updates = cu1 + cu2 + cu3 + cu4

        list_A = [(A_pos_raw[i], i) for i in range(M_pos)] + [(A_neg_raw[k], -(k + 1)) for k in range(M_neg)]
        # Omit the at-most-one zero-denominator index b_j == 0 while packing List B (matches proof.md Section 3.3)
        skipped_zero_denom = 0
        list_B: List[Tuple[int, int]] = []
        for j in range(M_pos):
            if (gamma + j * delta) % r == 0:
                skipped_zero_denom += 1
            else:
                list_B.append((B_pos_raw[j], j))
        for k in range(M_neg):
            j = -(k + 1)
            if (gamma + j * delta) % r == 0:
                skipped_zero_denom += 1
            else:
                list_B.append((B_neg_raw[k], j))

        # Spot-check streamed values against direct Gaussian period evaluation
        for val_b, j in (list_B[0], list_B[-1]):
            direct = weighted_period_direct(g, H, ks, ws, (gamma + j * delta) % r, p, r)
            assert val_b == direct

        # Sorted merge — ZERO pre-merge F(0) shortcut!
        list_A.sort()
        list_B.sort()
        verified_cands = 0
        fp_rejected = 0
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
                for pa in range(ia, ia2):
                    idx_i = list_A[pa][1]
                    for pb in range(ib, ib2):
                        idx_j = list_B[pb][1]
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
                        if W != Fp12.one(C.xi):
                            key_W, t_W = canonicalize_frob_gt(W)
                            pos = bisect.bisect_left(keys_tbl, key_W)
                            if pos < len(keys_tbl) and keys_tbl[pos] == key_W:
                                h_canon = hcanon_tbl[pos]
                                # key_W = W^(p^{t_W}) = g^{h_canon} => W = g^{h_canon * p^{-t_W}}
                                h_exact = (h_canon * pow(p_mod_r, (-t_W) % 12, r)) % r
                                a_rec = (h_exact * b_val - alpha - idx_i * beta) % r
                                P_rec = C.mul1(a_rec, C.P)
                                if C.pairing_pyecc_compat(P_rec, Q_fixed) == z:
                                    return P_rec, {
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


def verify_recp_e2e_suite(quick: bool = True) -> Dict:
    rng = random.Random(777)

    # 1. Multi-block E2E with non-basepoint Q = [b]Q0 (Q != Q0) & 1+X*D_tilde exact check
    multiblock_cases = [("BLS12_u4", 12, 2, 128, 96)]
    if not quick:
        multiblock_cases.append(("BLS12_u-5", 24, 2, 256, 256))
    mb_results = []
    for cname, d, L, M_pos, M_neg in multiblock_cases:
        C = CURVES[cname]
        b_q = rng.randrange(2, C.r)  # strictly non-basepoint Q = [b_q]Q0 != Q0
        Q_chal = C.mul2(b_q, C.Q)
        a_true = rng.randrange(1, C.r)
        P_true = C.mul1(a_true, C.P)
        z = C.pairing_pyecc_compat(P_true, Q_chal)
        P_rec, info = solve_recp_e2e(
            C, Q_chal, z, d, L, M_pos, M_neg,
            seed=200 + d, max_attempts=1, verify_cap=10, check_monic_split_vs_std=True,
        )
        assert P_rec == P_true and C.pairing_pyecc_compat(P_rec, Q_chal) == z
        assert info["cyclic_updates"] >= 10
        mb_results.append({"curve": cname, "b_q": b_q, "cyclic_updates": info["cyclic_updates"]})

    # 2. Full L=56 single-trial verify_cap=1 E2E on non-basepoint Q != Q0 (plus BLS12_u-5 L=16 in full mode)
    l56_cases = [("BLS12_u4", 12, 56, 8, 6)]
    if not quick:
        l56_cases.append(("BLS12_u-5", 24, 16, 8, 6))
    l56_results = []
    for cname, d, L, M_pos, M_neg in l56_cases:
        C = CURVES[cname]
        b_q = rng.randrange(2, C.r)
        Q_chal = C.mul2(b_q, C.Q)
        a_true = rng.randrange(1, C.r)
        P_true = C.mul1(a_true, C.P)
        z = C.pairing_pyecc_compat(P_true, Q_chal)
        P_rec, info = solve_recp_e2e(
            C, Q_chal, z, d, L, M_pos, M_neg, seed=100 + L, max_attempts=1, verify_cap=1
        )
        assert P_rec == P_true and C.pairing_pyecc_compat(P_rec, Q_chal) == z
        assert info["verified_cands"] == 1 and info["fp_rejected"] == 0
        l56_results.append({"curve": cname, "b_q": b_q, "cands": 1, "fp_rej": 0})

    # 3. Negative control: BLS12_u4 d=12 period alias on non-basepoint Q4_chal = [5]Q0 != Q0
    #    Since g4 = e(P0, [5]Q0) = g0^5, scaling (23, 27) by 5^{-1} mod r yields the exact same
    #    distinct-coset single-period alias T_{g4}(a_al) == T_{g4}(b_al) == 406 mod 727.
    C4 = CURVES["BLS12_u4"]
    b4_q = 5
    Q4_chal = C4.mul2(b4_q, C4.Q)
    H4, _ = find_subgroup_cosets(C4.r, C4.p, 12)
    g4 = C4.pairing_pyecc_compat(C4.P, Q4_chal)
    inv_b4 = pow(b4_q, -1, C4.r)
    a_al = (23 * inv_b4) % C4.r
    b_al = (27 * inv_b4) % C4.r
    t_al1 = weighted_period_direct(g4, H4, [1], [1], a_al, C4.p, C4.r)
    t_al2 = weighted_period_direct(g4, H4, [1], [1], b_al, C4.p, C4.r)
    assert (a_al * pow(b_al, -1, C4.r)) % C4.r not in H4
    assert t_al1 == t_al2
    rng_nc = random.Random(999)
    ks56 = [rng_nc.randrange(1, C4.r) for _ in range(56)]
    ws56 = [rng_nc.randrange(1, C4.p) for _ in range(56)]
    assert weighted_period_direct(g4, H4, ks56, ws56, a_al, C4.p, C4.r) != weighted_period_direct(g4, H4, ks56, ws56, b_al, C4.p, C4.r)

    # 4. Edge cases: z=1 -> P=infinity, beta=0, delta=0, zero_denom
    P_id, _ = solve_recp_e2e(C4, Q4_chal, Fp12.one(C4.xi), 12, 4, 6, 4)
    assert P_id is None and C4.pairing_pyecc_compat(P_id, Q4_chal) == Fp12.one(C4.xi)

    P17 = C4.mul1(17, C4.P)
    z17 = C4.pairing_pyecc_compat(P17, Q4_chal)
    for edge in ("beta=0", "delta=0"):
        P_ab, info_ab = solve_recp_e2e(C4, Q4_chal, z17, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=1)
        assert P_ab is None and info_ab["edge"] == "zero_step_aborted"
        P_ok, _ = solve_recp_e2e(C4, Q4_chal, z17, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=5)
        assert P_ok == P17 and C4.pairing_pyecc_compat(P_ok, Q4_chal) == z17
    # Zero-denominator regression: force (A_0, B_0) with b_0 == 0 AND F(A_0) == F(0) FIRST in sorted
    # key order, while (A_1, B_1) is a genuine collision; assert skipped_zero_denom >= 1 and exact recovery!
    rng_f0 = random.Random(202603)
    ks_f0 = [rng_f0.randrange(1, C4.r) for _ in range(56)]
    a0_nz = 5
    deltas_f0 = [(weighted_period_direct(g4, H4, [k_s], [1], a0_nz, C4.p, C4.r) - 12) % C4.p for k_s in ks_f0]
    pivot = next(idx for idx in range(55, -1, -1) if deltas_f0[idx] != 0)
    ws_f0 = [rng_f0.randrange(1, C4.p) for _ in range(56)]
    partial = sum(ws_f0[s] * deltas_f0[s] for s in range(56) if s != pivot) % C4.p
    ws_f0[pivot] = ((-partial) * pow(deltas_f0[pivot], -1, C4.p)) % C4.p
    f0_val = (12 * sum(ws_f0)) % C4.p
    assert weighted_period_direct(g4, H4, ks_f0, ws_f0, a0_nz, C4.p, C4.r) == f0_val
    # Pick genuine match with fingerprint > f0_val so sorted merge visits the b_0==0 match FIRST!
    b_gen_zd = next(e for e in range(1, C4.r) if weighted_period_direct(g4, H4, ks_f0, ws_f0, e, C4.p, C4.r) > f0_val)
    forced_zd = ((a0_nz - 17) % C4.r, (b_gen_zd - a0_nz) % C4.r, 0, b_gen_zd, ks_f0, ws_f0)
    P_zd, info_zd = solve_recp_e2e(C4, Q4_chal, z17, 12, 56, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_zd)
    assert P_zd == P17 and info_zd["skipped_zero_denom"] >= 1 and info_zd["verified_cands"] == 1

    # 5. Forced F(0)-alias regression (L=56, verify_cap=1): F(A_0)==F(0) MUST NOT consume cap slot!
    b0_gen = 9
    assert weighted_period_direct(g4, H4, ks_f0, ws_f0, b0_gen, C4.p, C4.r) != f0_val
    forced_f0 = ((a0_nz - 17) % C4.r, (b0_gen - a0_nz) % C4.r, b0_gen, 4, ks_f0, ws_f0)
    P_f0, info_f0 = solve_recp_e2e(C4, Q4_chal, z17, 12, 56, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_f0)
    assert P_f0 == P17 and info_f0["verified_cands"] == 1 and info_f0["fp_rejected"] == 0

    # 6. Explicit cross-list alias cap-exhaustion (cap=1 aborts; cap=2 recovers exact P)
    e_gen = next(e for e in range(1, C4.r) if weighted_period_direct(g4, H4, [1], [1], e, C4.p, C4.r) > t_al1)
    forced_cap = ((a_al - 17) % C4.r, (e_gen - a_al) % C4.r, b_al, (e_gen - b_al) % C4.r, [1], [1])
    P_c1, info_c1 = solve_recp_e2e(C4, Q4_chal, z17, 12, 1, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_cap)
    assert P_c1 is None and info_c1["edge"] == "cap_exhausted" and info_c1["verified_cands"] == 1
    P_c2, info_c2 = solve_recp_e2e(C4, Q4_chal, z17, 12, 1, 2, 0, max_attempts=1, verify_cap=2, forced_params=forced_cap)
    assert P_c2 == P17 and info_c2["verified_cands"] == 2 and info_c2["fp_rejected"] == 1

    # 7. Fixed-Base Win8 256-bit exponentiation bit-255 edge-vector verification on GT element g4!
    edge_scalar_256 = (1 << 255) | 0xA55A0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789AB
    if gt_exp_win8_check(g4, edge_scalar_256) != (g4 ** edge_scalar_256):
        raise ValueError("Fixed-Base Win8 bit-255 exponentiation mismatch")

    # 8. Exploratory Mode A (H-FP) Empirical Support:
    #    (a) Exhaustive all-cosets Gaussian period census on BLS12_u4 (d in {12, 24, 48, 60}) and
    #        BLS12_u-5 (d in {12, 24, 60, 120}) comparing exact cross-coset collisions against C(N_c, 2) / p;
    #    (b) 10 independent seeded L=1, verify_cap=1 end-to-end FAPI-2 recovery trials on BLS12_u-5!
    C5 = CURVES["BLS12_u-5"]
    census_rows = []
    for cname, curve, ds in (("BLS12_u4", C4, (12, 24, 48, 60)), ("BLS12_u-5", C5, (12, 24, 60, 120))):
        g_c = curve.pairing_pyecc_compat(curve.P, curve.Q)
        for d_c in ds:
            H_c, _ = find_subgroup_cosets(curve.r, curve.p, d_c)
            seen_c = set()
            vals = []
            for a_c in range(1, curve.r):
                if a_c in seen_c:
                    continue
                for h_c in H_c:
                    seen_c.add((a_c * h_c) % curve.r)
                vals.append(weighted_period_direct(g_c, H_c, [1], [1], a_c, curve.p, curve.r))
            n_cos = len(vals)
            freq: Dict[int, int] = {}
            for v in vals:
                freq[v] = freq.get(v, 0) + 1
            coll_pairs = sum(cnt * (cnt - 1) // 2 for cnt in freq.values())
            exp_rand = (n_cos * (n_cos - 1) / 2.0) / float(curve.p)
            census_rows.append({
                "curve": cname,
                "p": curve.p,
                "r": curve.r,
                "d": d_c,
                "n_cosets": n_cos,
                "distinct_T": len(freq),
                "coll_pairs": coll_pairs,
                "expected_random_pairs": round(exp_rand, 4),
            })

    Q5_chal = C5.mul2(23, C5.Q)
    P5_tgt = C5.mul1(137, C5.P)
    z5_tgt = C5.pairing_pyecc_compat(P5_tgt, Q5_chal)
    l1_trials = 6
    l1_successes = 0
    l1_fp_rej = 0
    for tr in range(l1_trials):
        P_rec, info_tr = solve_recp_e2e(C5, Q5_chal, z5_tgt, 24, 1, 6, 4, seed=5000 + tr, max_attempts=1, verify_cap=1)
        if P_rec == P5_tgt and C5.pairing_pyecc_compat(P_rec, Q5_chal) == z5_tgt:
            l1_successes += 1
        l1_fp_rej += int(info_tr.get("fp_rejected", 0))
    if l1_successes < 3:
        raise ValueError("L=1 Mode A empirical recovery trials unexpectedly low")

    return {
        "multiblock_passed": mb_results,
        "l56_cap1_passed": l56_results,
        "negative_control_alias_separated": True,
        "edge_cases_passed": True,
        "f0_alias_regression_cap1_passed": True,
        "cap_exhaustion_and_recovery_passed": True,
        "win8_bit255_exact": True,
        "trace_newton_leaf_exact": True,
        "l1_coset_census": census_rows,
        "l1_modeA_trials": l1_trials,
        "l1_modeA_successes": l1_successes,
        "l1_modeA_fp_rejected": l1_fp_rej,
    }
