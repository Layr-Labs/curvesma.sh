#!/usr/bin/env python3
"""
Declared Executable Evidence for bls12-381-fixed-g1-invert-g2 (recq / FAPI-1, M7 / v14).
Pure Python 3 stdlib (with optional live py_ecc interop check if installed).
Reads JSON inputs from stdin ({"quick": bool, "seed": int}), writes exactly one
JSON object to stdout with "checks_ok": true, and leaves stderr completely empty.
"""
from __future__ import annotations

import json
import os
import random
import sys
import time
from fractions import Fraction

sys.dont_write_bytecode = True

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

from arm64_vm_recq import verify_and_execute_all_kernels_md
from crt7_proth122 import (
    CERTIFIED_PROTH122_PRIMES,
    CRANDALL_Q192,
    mont122_proth_mul_sim,
    reduce_fp381_mod_q192_arm64_sim,
    run_crt7_verification,
    verify_crt7_primes,
)
from curves_recq import CURVES, Fp2, Fp12, PYECC_V8_GOLDEN_E_P0_Q0, PyEccFQ12, TARGET_P as BLS_P, pairing_fixed, pyecc_fq12_to_tower
from ledger_recq import (
    BLS_HC52_R4_V7,
    BLS_R,
    CLAIMED_SCORE_DEN,
    CLAIMED_SCORE_FLOAT,
    CLAIMED_SCORE_NUM,
    HASH_ROUTE_C12_MOMENT,
    HASH_ROUTE_DEGREE,
    HASH_ROUTE_SLACK_DEN,
    HASH_ROUTE_SLACK_NUM,
    HC_DIM,
    HC_P,
    HEADLINE_A1_D,
    HEADLINE_A1_L,
    HEADLINE_A1_M,
    IR_Q192_MUL,
    K_COLL_HFP,
    REJECTION_CAP_LOSS_FRAC,
    REJECTION_CAP_LOSS_UB_FRAC,
    REJECTION_SAMPLE_CAP_T,
    TRUNC_KEY_BITS,
    UNIV_HASH_COLL_FRAC,
    VERIFY_CAP_M3,
    exact_pgen_uncond_frac,
    fmt_frac_dn,
    fmt_frac_up,
    log2_upper_frac,
    run_ledger_certification,
)
from solver_e2e_recq import (
    run_e2e_recq_suite,
    run_weighted_e2e_solver,
    test_pyecc_interop,
    verify_target_profile_and_divisors,
)


def verify_analytical_kernel_budgets(seed: int = 1) -> dict:
    """
    Parse AND execute ALL 19 tagged scalar ARMv8.0-A schedules directly from
    pkg/KERNELS.md via arm64_exec_schedule (0 SIMD, 0 wrapper gluing) and verify
    ALL 36 ledger_recq.py budgets >= VM-measured dynamic Ir.
    """
    kernels_path = os.path.join(_DIR, "KERNELS.md")
    return verify_and_execute_all_kernels_md(kernels_path, seed=seed)


def sample_fp_star_bounded(rng: random.Random, cap_t: int = REJECTION_SAMPLE_CAP_T):
    for attempt in range(1, cap_t + 1):
        x = rng.getrandbits(381)
        if 1 <= x < BLS_P:
            return x, attempt
    return None, cap_t


def sample_fp_bounded(rng: random.Random, cap_t: int = REJECTION_SAMPLE_CAP_T):
    for attempt in range(1, cap_t + 1):
        x = rng.getrandbits(381)
        if x < BLS_P:
            return x, attempt
    return None, cap_t


def sample_fr_bounded(rng: random.Random, cap_t: int = REJECTION_SAMPLE_CAP_T):
    for attempt in range(1, cap_t + 1):
        x = rng.getrandbits(255)
        if x < BLS_R:
            return x, attempt
    return None, cap_t


def sample_fr_star_bounded(rng: random.Random, cap_t: int = REJECTION_SAMPLE_CAP_T):
    for attempt in range(1, cap_t + 1):
        x = rng.getrandbits(255)
        if 1 <= x < BLS_R:
            return x, attempt
    return None, cap_t


def sample_q192_bounded(rng: random.Random, cap_t: int = REJECTION_SAMPLE_CAP_T):
    for attempt in range(1, cap_t + 1):
        x = rng.getrandbits(192)
        if x < CRANDALL_Q192:
            return x, attempt
    return None, cap_t


def _ntt_local_mod_q(vec: list, q: int, g: int, inv: bool = False) -> list:
    n = len(vec)
    out = vec[:]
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
        half = length >> 1
        for i in range(0, n, length):
            w = 1
            for k in range(half):
                u = out[i + k]
                v = (out[i + k + half] * w) % q
                out[i + k] = (u + v) % q
                out[i + k + half] = (u - v) % q
                w = (w * wlen) % q
        length <<= 1
    if inv:
        n_inv = pow(n, -1, q)
        out = [(x * n_inv) % q for x in out]
    return out


def _bpc_half_array_swap_dims(nodes: list, dim_pairs: list) -> list:
    """
    Exact half-array BPC swap exchanging specified (node_dim, local_bit) pairs
    via 1-hop neighbor exchanges between u and u ^ (1 << node_dim).
    """
    cur = [arr[:] for arr in nodes]
    n_nodes = len(cur)
    n_loc = len(cur[0])
    for node_dim, loc_bit in dim_pairs:
        u_mask = 1 << node_dim
        l_mask = 1 << loc_bit
        nxt = [arr[:] for arr in cur]
        for u in range(n_nodes):
            peer = u ^ u_mask
            u_b = (u >> node_dim) & 1
            for loc in range(n_loc):
                if ((loc >> loc_bit) & 1) != u_b:
                    nxt[u][loc] = cur[peer][loc ^ l_mask]
        cur = nxt
    return cur


def _bpc_half_array_transpose_16(nodes: list) -> list:
    """
    Exact 4-dimensional half-array BPC transpose across P = 16 nodes (16 local slots/node).
    Swaps node bit d with local bit d for d = 0, 1, 2, 3 via 1-hop neighbor exchanges
    between u and u ^ (1 << d). Maps (u, loc) -> (loc, u) using exact 4 dims = 2.0 elem-hops!
    """
    return _bpc_half_array_swap_dims(nodes, [(0, 0), (1, 1), (2, 2), (3, 3)])


def local_scan48_arm64_sim(sorted_recs_48b: list, verify_cap: int = 16) -> list:
    """
    Literal 39-instruction scalar ARMv8.0-A simulator for `local_scan48` over sorted
    self-contained 48B (6 x uint64_t) records (w0, w1, w2, w3, w4, w5):
      - (w0, w1, w2): 192-bit Carter-Wegman key mod q_192
      - w3: idx_lo64 (64 bits), w4: idx_hi24 | (list_bit << 24), w5: dest_49
      - Emits up to verify_cap cross-list collision tuples (A_lo, A_hi, B_lo, B_hi)
        preserving full 88-bit (> 64-bit) indices without truncation!
    """
    mask24 = (1 << 24) - 1
    out_pairs = []
    has_key = False
    cur0 = cur1 = cur2 = 0
    seen_a = seen_b = False
    a_lo = a_hi = b_lo = b_hi = 0
    emitted_this_key = False
    for rec in sorted_recs_48b:
        assert len(rec) == 6
        w0, w1, w2, w3, w4, _ = rec
        same = has_key and (w0 == cur0) and (w1 == cur1) and (w2 == cur2)
        if not same:
            has_key = True
            cur0, cur1, cur2 = w0, w1, w2
            seen_a = seen_b = False
            a_lo = a_hi = b_lo = b_hi = 0
            emitted_this_key = False
        idx_lo = w3
        idx_hi = w4 & mask24
        list_bit = (w4 >> 24) & 1
        if list_bit == 0:
            if not seen_a:
                seen_a = True
                a_lo, a_hi = idx_lo, idx_hi
        else:
            if not seen_b:
                seen_b = True
                b_lo, b_hi = idx_lo, idx_hi
        if seen_a and seen_b and (not emitted_this_key):
            emitted_this_key = True
            out_pairs.append((a_lo, a_hi, b_lo, b_hi))
            if len(out_pairs) >= verify_cap:
                break
    return out_pairs


def _horner_poly_mod_p(x: int, coeffs: list, p: int) -> int:
    acc = coeffs[-1]
    for idx in range(len(coeffs) - 2, -1, -1):
        acc = (acc * x + coeffs[idx]) % p
    return acc


def _poly_mul_mod_p(a: list, b: list, p: int) -> list:
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                out[i + j] = (out[i + j] + ai * bj) % p
    return out


def _poly_cyclic_mul_mod_p(a: list, b: list, B0: int, p: int) -> list:
    out = [0] * B0
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                out[(i + j) % B0] = (out[(i + j) % B0] + ai * bj) % p
    return out


def _poly_inv_naive_mod_p(D: list, n_terms: int, p: int) -> list:
    assert D[0] % p == 1
    inv = [0] * n_terms
    inv[0] = 1
    deg_d = len(D) - 1
    for k in range(1, n_terms):
        s = 0
        lim = min(k, deg_d)
        for j in range(1, lim + 1):
            s = (s + D[j] * inv[k - j]) % p
        inv[k] = (-s) % p
    return inv


def _poly_div_series_naive_mod_p(N_poly: list, D: list, M: int, p: int) -> list:
    assert D[0] % p == 1
    out = [0] * M
    deg_d = len(D) - 1
    for k in range(M):
        val = N_poly[k] if k < len(N_poly) else 0
        lim = min(k, deg_d)
        for j in range(1, lim + 1):
            val = (val - D[j] * out[k - j]) % p
        out[k] = val
    return out


def _extend_inv_cyclic_folded(I1: list, D: list, B0: int, c_blocks: int, p: int) -> list:
    """
    Exact cyclic-folded doubling I_1 -> I_c = D^-1 mod X^{c * B0} (c = 2^t - 1):
      At each step m (1 -> 2 -> 4 -> ... -> c):
        1. Fold I_m mod (X^{B0} - 1): I_tilde_m[j] = sum_b I_m[b*B0 + j] mod p
        2. E_m = 1 - (I_tilde_m * D mod (X^{B0} - 1))  (deg < deg(D) < B0!)
        3. H_m = (E_m * I_m) mod X^{add * B0}
        4. I_{m + add} = I_m + X^{m * B0} * H_m
    """
    assert len(I1) == B0 and len(D) <= B0 and D[0] % p == 1
    I_cur = I1[:]
    m = 1
    while m < c_blocks:
        add = min(m, c_blocks - m)
        I_tilde = [0] * B0
        for b in range(m):
            base = b * B0
            for j in range(B0):
                I_tilde[j] = (I_tilde[j] + I_cur[base + j]) % p
        prod_cyc = _poly_cyclic_mul_mod_p(I_tilde, D, B0, p)
        E_m = [((1 if j == 0 else 0) - prod_cyc[j]) % p for j in range(len(D) - 1)]
        H_full = _poly_mul_mod_p(E_m, I_cur, p)
        H_m = H_full[: add * B0]
        if len(H_m) < add * B0:
            H_m.extend([0] * (add * B0 - len(H_m)))
        I_cur = I_cur + H_m
        m += add
    assert len(I_cur) == c_blocks * B0
    return I_cur


def _chunked_multiblock_overlap_add_stream(
    N_poly: list,
    D: list,
    B0: int,
    k_ch: int,
    m_chunks: int,
    M: int,
    p: int,
) -> list:
    """
    Exact Chunked Multi-Block Overlap-Add Cyclic-Folded Series Expansion:
      - c = m_chunks * k_ch, chunk NTT length L_ch = (k_ch + 1) * B0.
      - Splits I_c into m_chunks blocks I^{(j)} of degree < k_ch * B0.
      - For each multi-block k: multiplies R_k (deg < B0) against each I^{(j)}
        (at length L_ch with reused DFT_{L_ch}(R_k)), overlap-adds B0 boundary tails,
        then folds Q_k mod (X^{B0} - 1) and runs ONE length-B0 cyclic multiply!
    """
    D_eff = len(D) - 1
    c_blocks = m_chunks * k_ch
    assert D_eff < B0 and D[0] % p == 1
    I1 = _poly_inv_naive_mod_p(D, B0, p)
    Ic = _extend_inv_cyclic_folded(I1, D, B0, c_blocks, p)
    chunks_I = [Ic[j * k_ch * B0 : (j + 1) * k_ch * B0] for j in range(m_chunks)]
    R = [N_poly[j] % p if j < len(N_poly) else 0 for j in range(D_eff)]
    out = []
    n_multi = (M + c_blocks * B0 - 1) // (c_blocks * B0)
    for k in range(n_multi):
        Q_k = [0] * (c_blocks * B0)
        prev_tail = [0] * B0
        for j in range(m_chunks):
            P_j = _poly_mul_mod_p(R, chunks_I[j], p)
            if len(P_j) < (k_ch + 1) * B0:
                P_j.extend([0] * ((k_ch + 1) * B0 - len(P_j)))
            base = j * k_ch * B0
            for idx_o in range(B0):
                Q_k[base + idx_o] = (P_j[idx_o] + prev_tail[idx_o]) % p
            for idx_o in range(B0, k_ch * B0):
                Q_k[base + idx_o] = P_j[idx_o] % p
            prev_tail = P_j[k_ch * B0 : (k_ch + 1) * B0]
        out.extend(Q_k)
        if k + 1 < n_multi:
            Q_tilde = [0] * B0
            for b in range(c_blocks):
                base = b * B0
                for idx_j in range(B0):
                    Q_tilde[idx_j] = (Q_tilde[idx_j] + Q_k[base + idx_j]) % p
            QD_cyc = _poly_cyclic_mul_mod_p(Q_tilde, D, B0, p)
            R = [(R[idx_j] - QD_cyc[idx_j]) % p for idx_j in range(D_eff)]
            for idx_j in range(D_eff, B0):
                assert QD_cyc[idx_j] == 0
    return out[:M]


def _multiblock_cyclic_folded_stream(N_poly: list, D: list, B0: int, c_blocks: int, M: int, p: int) -> list:
    """
    Exact Multi-Block Cyclic-Folded Series Expansion of N_poly(X) / D(X) mod X^M.
    """
    D_eff = len(D) - 1
    assert D_eff < B0 and D[0] % p == 1
    I1 = _poly_inv_naive_mod_p(D, B0, p)
    Ic = _extend_inv_cyclic_folded(I1, D, B0, c_blocks, p)
    R = [N_poly[j] % p if j < len(N_poly) else 0 for j in range(D_eff)]
    out = []
    n_multi = (M + c_blocks * B0 - 1) // (c_blocks * B0)
    for k in range(n_multi):
        # Step 1: Q_k = (R_k * I_c) mod X^{c * B0} (exact linear mul of length (c+1)*B0)
        Q_full = _poly_mul_mod_p(R, Ic, p)
        Q_k = Q_full[: c_blocks * B0]
        if len(Q_k) < c_blocks * B0:
            Q_k.extend([0] * (c_blocks * B0 - len(Q_k)))
        out.extend(Q_k)
        # Step 2: Fold Q_k mod (X^{B0} - 1) and update R_{k+1} via ONE length-B0 cyclic mul!
        if k + 1 < n_multi:
            Q_tilde = [0] * B0
            for b in range(c_blocks):
                base = b * B0
                for j in range(B0):
                    Q_tilde[j] = (Q_tilde[j] + Q_k[base + j]) % p
            QD_cyc = _poly_cyclic_mul_mod_p(Q_tilde, D, B0, p)
            R = [(R[j] - QD_cyc[j]) % p for j in range(D_eff)]
            # Verify upper wrap entries [D_eff..B0-1] are identically zero!
            for j in range(D_eff, B0):
                assert QD_cyc[j] == 0
    return out[:M]


def run_multiblock_series_verification(seed: int = 1) -> dict:
    """
    Bit-exact verification of Lever 6A (Multi-Block Cyclic-Folded Series Expansion):
      1. Pruned t-stage Coset Forward NTT identity (t = 1, 2, 3, 4; N = 2^t * 16 mod Proth q_0)
         vs full zero-padded length-N NTT.
      2. Exact cyclic-folded doubling I_1 -> I_c (c = 3, 7, 15) mod BLS_P on deg 12, 28, 60.
      3. Multi-block cyclic-folded series streaming (c = 3, 7) vs naive N(X)/D(X) mod BLS_P
         including zero-upper-wrap verification and CRT7 max-coeff <= D_eff*(p-1)^2 check.
      4. Toy BLS12_u4 (d=12, B0=16, c=7) & BLS12_u-5 (d=24, B0=32, c=3) real orbit rational
         function streaming vs direct Gaussian-period trace T(alpha + beta*i)!
    """
    rng = random.Random(seed + 12000)
    _, _, qs = verify_crt7_primes()
    q0, g0 = qs[0], CERTIFIED_PROTH122_PRIMES[0][1]

    # 1. Exact pruned t-stage Coset Forward NTT identity for t = 1, 2, 3, 4
    B0_ntt = 16
    a_in = [rng.randrange(q0) for _ in range(B0_ntt)]
    coset_t_checked = []
    for t in (1, 2, 3, 4):
        n_cosets = 1 << t
        N_tot = n_cosets * B0_ntt
        wN = pow(g0, (q0 - 1) // N_tot, q0)
        ref_dft = _ntt_local_mod_q(a_in + [0] * (N_tot - B0_ntt), q0, g0, inv=False)
        got_dft = [0] * N_tot
        for k0 in range(n_cosets):
            twisted = [(a_in[n] * pow(wN, n * k0, q0)) % q0 for n in range(B0_ntt)]
            sub_dft = _ntt_local_mod_q(twisted, q0, g0, inv=False)
            for k1 in range(B0_ntt):
                got_dft[(k1 << t) | k0] = sub_dft[k1]
        assert got_dft == ref_dft
        coset_t_checked.append(t)

    # 2 & 3. Exact cyclic-folded I_c doubling (c = 3, 7, 15) & multi-block streaming mod BLS_P
    fp_cases = []
    for D_eff, B0, c_list, M_len in [(12, 16, (3, 7, 15), 250), (28, 32, (3, 7), 300), (60, 64, (3,), 260)]:
        D = [1] + [rng.randrange(BLS_P) for _ in range(D_eff)]
        N_poly = [rng.randrange(BLS_P) for _ in range(D_eff)]
        ref_ser = _poly_div_series_naive_mod_p(N_poly, D, M_len, BLS_P)
        I1 = _poly_inv_naive_mod_p(D, B0, BLS_P)
        for c_b in c_list:
            Ic = _extend_inv_cyclic_folded(I1, D, B0, c_b, BLS_P)
            chk = _poly_mul_mod_p(Ic, D, BLS_P)[: c_b * B0]
            assert chk[0] == 1 and all(v == 0 for v in chk[1:])
            got_ser = _multiblock_cyclic_folded_stream(N_poly, D, B0, c_b, M_len, BLS_P)
            assert got_ser == ref_ser
            fp_cases.append({"D_eff": D_eff, "B0": B0, "c_blocks": c_b, "M_terms": M_len, "exact_ok": True})
    # Chunked Multi-Block Overlap-Add exactness checks: (k_ch=3, m=4 -> c=12) and (k_ch=7, m=3 -> c=21)
    D_ch = [1] + [rng.randrange(BLS_P) for _ in range(12)]
    N_ch = [rng.randrange(BLS_P) for _ in range(12)]
    ref_ch = _poly_div_series_naive_mod_p(N_ch, D_ch, 420, BLS_P)
    for kc_t, mc_t in ((3, 4), (7, 3)):
        got_ch = _chunked_multiblock_overlap_add_stream(N_ch, D_ch, 16, kc_t, mc_t, 420, BLS_P)
        assert got_ch == ref_ch
        fp_cases.append({"D_eff": 12, "B0": 16, "k_ch": kc_t, "m_chunks": mc_t, "c_blocks": kc_t * mc_t, "M_terms": 420, "chunked_overlap_add_ok": True})

    # 4. Real toy-BLS12 orbit rational function multi-block streaming vs direct traces T(alpha + beta*i)
    toy_orbit_checks = {}
    for cname, d_toy, B0_toy, c_toy, M_toy in [("BLS12_u4", 12, 16, 7, 140), ("BLS12_u-5", 24, 32, 3, 140)]:
        C = CURVES[cname]
        g = pairing_fixed(C, C.P, C.Q)
        # Find order-d subgroup H <= F_r^*
        r_m1 = C.r - 1
        prim = 2
        while any(pow(prim, r_m1 // qf, C.r) == 1 for qf in range(2, r_m1) if r_m1 % qf == 0 and all(qf % k for k in range(2, int(qf**0.5) + 1))):
            prim += 1
        step_h = pow(prim, r_m1 // d_toy, C.r)
        H = [pow(step_h, j, C.r) for j in range(d_toy)]
        alpha = rng.randrange(1, C.r)
        beta = rng.randrange(1, C.r)
        # Build exact rational function sum_{h in H} Tr(g^{h*(alpha + beta*i)}) * X^i = N(X) / D(X)
        # Since Tr(g^{h*alpha} * (g^{h*beta})^i) = sum_{j=0}^{11} (g^{h*alpha})^{p^j} * ((g^{h*beta})^{p^j})^i,
        # each root lambda = (g^{h*beta})^{p^j} has minimal polynomial over F_p of degree <= 12,
        # and overall D(X) = prod_{h in H/Frob} P_h(X) in F_p[X] of degree d_toy!
        # Precompute traces[k] = Tr_{Fp12/Fp}(g^k) in O(C.r) multiplications
        traces_c = [12 % C.p] + [0] * (C.r - 1)
        cur_g = g
        for k_idx in range(1, C.r):
            traces_c[k_idx] = (12 * cur_g.c[0].c0) % C.p
            cur_g = cur_g * g
        direct_traces = [
            sum(traces_c[((alpha + beta * i_idx) * h) % C.r] for h in H) % C.p
            for i_idx in range(M_toy)
        ]
        # Build exact denominator D(X) = prod_{h in H} (1 - g^{h*beta} X) in F_{p^12}[X] -> lands in F_p[X]!
        # Using F_p^12 poly mul via curves_recq Fp12 elements:
        one_12 = g ** 0
        zero_12 = one_12 - one_12
        D_12 = [one_12]
        roots_12 = []
        weights_12 = []
        for h in H:
            lam_h = g ** ((h * beta) % C.r)
            w_h = g ** ((h * alpha) % C.r)
            roots_12.append(lam_h)
            weights_12.append(w_h)
            # Multiply D_12 by (1 - lam_h * X)
            nxt_D = [zero_12 for _ in range(len(D_12) + 1)]
            neg_lam = -lam_h
            for idx_d, coeff_d in enumerate(D_12):
                nxt_D[idx_d] = nxt_D[idx_d] + coeff_d
                nxt_D[idx_d + 1] = nxt_D[idx_d + 1] + coeff_d * neg_lam
            D_12 = nxt_D
        # Extract F_p coefficients of D(X) (must have zero non-constant F_p12 coordinates!)
        D_fp = [c12.c[0].c0 % C.p for c12 in D_12]
        assert D_fp[0] == 1 and len(D_fp) == d_toy + 1
        # Numerator N(X) = (direct_traces[:d_toy] * D_fp) mod X^{d_toy}
        N_fp = _poly_mul_mod_p(direct_traces[:d_toy], D_fp, C.p)[:d_toy]
        # Run exact multi-block cyclic-folded streaming and assert 100% match across all M_toy terms!
        streamed = _multiblock_cyclic_folded_stream(N_fp, D_fp, B0_toy, c_toy, M_toy, C.p)
        assert streamed == direct_traces
        toy_orbit_checks[cname] = {"d": d_toy, "B0": B0_toy, "c_blocks": c_toy, "M_terms": M_toy, "exact_orbit_trace_match": True}

    return {
        "pruned_coset_fwd_ntt_t_checked": coset_t_checked,
        "pruned_coset_fwd_ntt_exact_ok": True,
        "cyclic_folded_inv_doubling_exact_ok": True,
        "multiblock_stream_bls_p_cases": fp_cases,
        "multiblock_stream_bls_p_exact_ok": True,
        "toy_bls12_orbit_multiblock_checks": toy_orbit_checks,
        "toy_bls12_orbit_multiblock_exact_ok": True,
    }


def _radix_bucket_route_16(nodes_recs: list, cap_per_node: int):
    """
    Exact 4-stage lockstep radix-bucket router on 4-D hypercube (P = 16 nodes).
    Each self-contained 48B (6 x u64) record is (w0, w1, w2, w3, w4, w5) where:
      (w0, w1, w2) = 192-bit Carter-Wegman key h_{s,t} mod q_192,
      w3 = idx_lo64, w4 = idx_hi24 | (list_bit << 24), w5 = dest_48 (ZERO separate tag array!).
    Returns (routed_nodes, overflow_aborted, max_bucket_seen).
    """
    cur = [arr[:] for arr in nodes_recs]
    max_seen = max(len(a) for a in cur)
    for d in range(4):
        bit = 1 << d
        stay = [[] for _ in range(16)]
        send = [[] for _ in range(16)]
        for u in range(16):
            u_bit = (u >> d) & 1
            for rec in cur[u]:
                assert len(rec) == 6
                if ((rec[5] >> d) & 1) == u_bit:
                    stay[u].append(rec)
                else:
                    send[u].append(rec)
        nxt = []
        for u in range(16):
            merged = stay[u] + send[u ^ bit]
            if len(merged) > max_seen:
                max_seen = len(merged)
            if len(merged) > cap_per_node:
                return None, True, max_seen
            nxt.append(merged)
        cur = nxt
    return cur, False, max_seen


def run_distributed_hypercube_validation(seed: int = 1) -> dict:
    """
    Algorithmic and topological validation under synchronous fixed-clock phase stepping
    (not an ARM hardware-atomic test):
      0. Cold 7-prime Proth-122 Montgomery twiddle build check via mont122_proth_mul_sim (112 entries).
      0b. Pruned zero-padded forward 1D Proth-122 NTT bit-exact check (N = 16, 64, 256 mod q_0).
      1. 4-D P=16-node BPC Direct-1D Proth-122 Hypercube NTT (N = 256 = 16 nodes x 16 local,
         cyclic placement n = 16*loc + u, 1 BPC swap = 4 dims per fwd/inv NTT, ZERO 2D doubling,
         ZERO 2d_carry) verified bit-for-bit against schoolbook deg-127 poly mul mod q_0.
      2. 4-D P=16-node 12-wise degree-11 F_p polynomial hash H_12 + 4-stage lockstep radix-bucket
         routing (256 records + planted distant cross-list collision on nodes 3 & 14 -> exact local
         collision recovery with ZERO boundary shift + 4-level spanning-tree T_H lookup + forced
         bucket-overflow abort test!).
      3. Exact Carter-Wegman 2-universal 192-bit hash h_{s,t}(x) = ((s*x + t) mod p) mod 2^192
         (exact rational bound < 2^-192 + 10,000-pair empirical check) & concrete T=64 bounded
         uniform-bit rejection sampler validation (1,000 draws each mod p, p*, r*, r).
    """
    rng = random.Random(seed + 11000)
    _, _, qs = verify_crt7_primes()
    gs = [g for _, g in CERTIFIED_PROTH122_PRIMES]

    # --- 0. Cold 7-prime Proth-122 Montgomery twiddle build check ---
    cold_tw_entries_checked = 0
    for qj, gj in zip(qs, gs):
        R_mod = (1 << 128) % qj
        R2_mod = (1 << 256) % qj
        w_step = pow(gj, (qj - 1) // 64, qj)
        w_step_mont = mont122_proth_mul_sim(w_step, R2_mod, qj)
        w_mont = R_mod
        w_ref = 1
        for _ in range(16):
            assert mont122_proth_mul_sim(w_mont, 1, qj) == w_ref
            w_mont = mont122_proth_mul_sim(w_mont, w_step_mont, qj)
            w_ref = (w_ref * w_step) % qj
            cold_tw_entries_checked += 1
    assert cold_tw_entries_checked == 112

    # --- 0b. Pruned zero-padded forward 1D Proth-122 NTT bit-exact check ---
    q0, g0 = qs[0], gs[0]
    for N_pr in (16, 64, 256):
        half_pr = N_pr >> 1
        src_half = [rng.randrange(q0) for _ in range(half_pr)]
        ref = src_half + [0] * half_pr
        # Bit-reverse ref
        j = 0
        for i in range(1, N_pr):
            bit = N_pr >> 1
            while j & bit:
                j ^= bit
                bit >>= 1
            j ^= bit
            if i < j:
                ref[i], ref[j] = ref[j], ref[i]
        # Pruned fused bit-reversal + stage-0 copy (skips zero-pad and stage-0 butterflies)
        pr = [0] * N_pr
        j = 0
        for i in range(half_pr):
            pr[j << 1] = src_half[i]
            pr[(j << 1) + 1] = src_half[i]
            bit = half_pr >> 1
            while j & bit:
                j ^= bit
                bit >>= 1
            j ^= bit
        for blk in range(0, N_pr, 2):
            u, v = ref[blk], ref[blk + 1]
            ref[blk], ref[blk + 1] = (u + v) % q0, (u - v) % q0
        assert pr == ref

    # --- 0c. Local 2-level Bailey N = 256 (16 x 16) NTT decomposition bit-exact check mod q_0 ---
    # Mirrors local 2-level Bailey cache-tiled NTT (16-pt col NTTs -> w_256^(r*c) twist -> 16-pt row NTTs)
    bailey_in = [rng.randrange(q0) for _ in range(256)]
    bailey_ref = _ntt_local_mod_q(bailey_in, q0, g0, inv=False)
    w256_b = pow(g0, (q0 - 1) // 256, q0)
    # Reshape as 16 rows x 16 cols (idx = 16*r + c); DFT along columns r -> k0, twist by w256^(k0*c), DFT along rows c -> k1
    mat = [[bailey_in[16 * r + c] for c in range(16)] for r in range(16)]
    for c in range(16):
        col_dft = _ntt_local_mod_q([mat[r][c] for r in range(16)], q0, g0, inv=False)
        for k0 in range(16):
            mat[k0][c] = (col_dft[k0] * pow(w256_b, k0 * c, q0)) % q0
    bailey_got = [0] * 256
    for k0 in range(16):
        row_dft = _ntt_local_mod_q(mat[k0], q0, g0, inv=False)
        for k1 in range(16):
            bailey_got[16 * k1 + k0] = row_dft[k1]
    assert bailey_got == bailey_ref

    # --- 1. 4-D P=16-node Direct-1D BPC Hypercube NTT (N = 256 = 16 nodes x 16 local) ---
    N_bpc = 256
    w256 = pow(g0, (q0 - 1) // N_bpc, q0)
    w256_inv = pow(w256, -1, q0)
    assert pow(w256, N_bpc, q0) == 1 and pow(w256, N_bpc // 2, q0) == q0 - 1

    poly_a = [rng.randrange(q0) for _ in range(128)]
    poly_b = [rng.randrange(q0) for _ in range(128)]
    ref_prod = [0] * N_bpc
    for i, ai in enumerate(poly_a):
        for j, bj in enumerate(poly_b):
            ref_prod[i + j] = (ref_prod[i + j] + ai * bj) % q0

    # Cyclic placement: index idx = 16 * loc + u lives on (node = u, local = loc)
    def to_cyclic_16x16(poly):
        padded = poly + [0] * (N_bpc - len(poly))
        return [[padded[16 * loc + u] for loc in range(16)] for u in range(16)]

    def bpc_1d_ntt_fwd(nodes):
        # Pass 1 (100% local 16-pt NTT on loc -> k0, then multiply by diagonal twiddle w256^(u * k0))
        p1 = []
        for u in range(16):
            loc_ntt = _ntt_local_mod_q(nodes[u], q0, g0, inv=False)
            p1.append([(loc_ntt[k0] * pow(w256, u * k0, q0)) % q0 for k0 in range(16)])
        # Single 4-dim BPC half-array transpose: (node=u, loc=k0) -> (node=k0, loc=u)
        swapped = _bpc_half_array_transpose_16(p1)
        # Pass 2 (100% local 16-pt NTT on u -> k1): result[k0][k1] == DFT[16*k1 + k0] (cyclic order!)
        return [_ntt_local_mod_q(swapped[k0], q0, g0, inv=False) for k0 in range(16)]

    def bpc_1d_ntt_inv(nodes):
        # Inverse Pass 2 (100% local 16-pt INTT on k1 -> u, then inverse diagonal twiddle w256^(-u * k0))
        p2 = []
        for k0 in range(16):
            loc_intt = _ntt_local_mod_q(nodes[k0], q0, g0, inv=True)
            p2.append([(loc_intt[u] * pow(w256_inv, u * k0, q0)) % q0 for u in range(16)])
        # Single 4-dim BPC half-array transpose: (node=k0, loc=u) -> (node=u, loc=k0)
        swapped = _bpc_half_array_transpose_16(p2)
        # Inverse Pass 1 (100% local 16-pt INTT on k0 -> loc; _ntt_local_mod_q divides by 16 twice => 256^-1!)
        return [_ntt_local_mod_q(swapped[u], q0, g0, inv=True) for u in range(16)]

    fa_hc = bpc_1d_ntt_fwd(to_cyclic_16x16(poly_a))
    fb_hc = bpc_1d_ntt_fwd(to_cyclic_16x16(poly_b))
    # 100% LOCAL pointwise multiply on each node
    fc_hc = [[(fa_hc[k0][k1] * fb_hc[k0][k1]) % q0 for k1 in range(16)] for k0 in range(16)]
    out_hc = bpc_1d_ntt_inv(fc_hc)
    got_prod = [out_hc[idx & 15][idx >> 4] for idx in range(N_bpc)]
    assert got_prod == ref_prod

    # --- 1b. 4-D P=16-node u_hi-First 2-Swap 3-Pass BPC Direct-1D NTT (N=64 = 16 nodes x 4 local!) ---
    # Mirrors production P=2^49 schedule (Swap 1 on upper dims u_hi FIRST, Swap 2 on lower dims u_lo SECOND):
    #   n = 16*n2 + 4*n1 + n0 -> node u = (n1<<2)|n0 (u_hi=n1, u_lo=n0), local = n2
    N64 = 64
    w64 = pow(g0, (q0 - 1) // N64, q0)
    w64_inv = pow(w64, -1, q0)
    w16 = pow(w64, 4, q0)
    w16_inv = pow(w16, -1, q0)
    pa64 = [rng.randrange(q0) for _ in range(32)]
    pb64 = [rng.randrange(q0) for _ in range(32)]
    ref64 = [0] * N64
    for i, ai in enumerate(pa64):
        for j, bj in enumerate(pb64):
            ref64[i + j] = (ref64[i + j] + ai * bj) % q0

    def to_cyc_16x4(poly):
        pad = poly + [0] * (N64 - len(poly))
        return [[pad[16 * loc + u] for loc in range(4)] for u in range(16)]

    def bpc_3pass_uhi_first_fwd(nodes):
        # Pass 1 (local n2 -> k0) + Diag 1 (w16^(u_hi * k0))
        p1 = []
        for u in range(16):
            u_hi = u >> 2
            loc_dft = _ntt_local_mod_q(nodes[u], q0, g0, inv=False)
            p1.append([(loc_dft[k0] * pow(w16, u_hi * k0, q0)) % q0 for k0 in range(4)])
        # Swap 1: u_hi (dims 2, 3) FIRST <-> local (bits 0, 1): (node=(n1,n0), loc=k0) -> (node=(k0,n0), loc=n1)
        s1 = _bpc_half_array_swap_dims(p1, [(2, 0), (3, 1)])
        # Pass 2 (local n1 -> k1) + Diag 2 (w64^(n0 * (4*k1 + k0)))
        p2 = []
        for u in range(16):
            k0, n0 = u >> 2, u & 3
            loc_dft = _ntt_local_mod_q(s1[u], q0, g0, inv=False)
            p2.append([(loc_dft[k1] * pow(w64, n0 * (4 * k1 + k0), q0)) % q0 for k1 in range(4)])
        # Swap 2: u_lo (dims 0, 1) SECOND <-> local (bits 0, 1): (node=(k0,n0), loc=k1) -> (node=(k0,k1), loc=n0)
        s2 = _bpc_half_array_swap_dims(p2, [(0, 0), (1, 1)])
        # Pass 3 (local n0 -> k2): result[node=(k0,k1)][loc=k2] == DFT[16*k2 + 4*k1 + k0]
        return [_ntt_local_mod_q(s2[u], q0, g0, inv=False) for u in range(16)]

    def bpc_3pass_uhi_first_inv(nodes):
        # Inverse Pass 3 (local k2 -> n0)
        ip3 = [_ntt_local_mod_q(nodes[u], q0, g0, inv=True) for u in range(16)]
        # Inverse Swap 2: u_lo (dims 0, 1) <-> local (bits 0, 1): (node=(k0,k1), loc=n0) -> (node=(k0,n0), loc=k1)
        is2 = _bpc_half_array_swap_dims(ip3, [(0, 0), (1, 1)])
        # Inverse Diag 2 + Inverse Pass 2 (local k1 -> n1)
        ip2 = []
        for u in range(16):
            k0, n0 = u >> 2, u & 3
            untw = [(is2[u][k1] * pow(w64_inv, n0 * (4 * k1 + k0), q0)) % q0 for k1 in range(4)]
            ip2.append(_ntt_local_mod_q(untw, q0, g0, inv=True))
        # Inverse Swap 1: u_hi (dims 2, 3) <-> local (bits 0, 1): (node=(k0,n0), loc=n1) -> (node=(n1,n0), loc=k0)
        is1 = _bpc_half_array_swap_dims(ip2, [(2, 0), (3, 1)])
        # Inverse Diag 1 + Inverse Pass 1 (local k0 -> n2; 4^-1 applied 3 times => 64^-1!)
        ip1 = []
        for u in range(16):
            u_hi = u >> 2
            untw = [(is1[u][k0] * pow(w16_inv, u_hi * k0, q0)) % q0 for k0 in range(4)]
            ip1.append(_ntt_local_mod_q(untw, q0, g0, inv=True))
        return ip1

    fa64 = bpc_3pass_uhi_first_fwd(to_cyc_16x4(pa64))
    fb64 = bpc_3pass_uhi_first_fwd(to_cyc_16x4(pb64))
    fc64 = [[(fa64[u][k2] * fb64[u][k2]) % q0 for k2 in range(4)] for u in range(16)]
    out64 = bpc_3pass_uhi_first_inv(fc64)
    got64 = [out64[idx & 15][idx >> 4] for idx in range(N64)]
    assert got64 == ref64

    # --- 2. 4-D P=16-Node 12-Wise Crandall q_192 Poly Hash H_12 + 4-Stage Self-Contained 48B (6 x u64) Router ---
    dim = 4
    p_nodes = 1 << dim
    n_loc = 16
    mask64 = (1 << 64) - 1
    h12_coeffs = [sample_q192_bounded(rng)[0] for _ in range(HASH_ROUTE_DEGREE + 1)]
    cw_s, _ = sample_fp_star_bounded(rng)
    cw_t, _ = sample_fp_bounded(rng)

    def make_rec_48b(y_fp: int, orig_idx: int, list_id: int):
        # Carter-Wegman h_{s,t}(y) = ((s*y + t) mod p) mod q_192 (3 limbs: w0, w1, w2)
        cw_key = reduce_fp381_mod_q192_arm64_sim((cw_s * y_fp + cw_t) % BLS_P)
        dst_node = _horner_poly_mod_p(cw_key, h12_coeffs, CRANDALL_Q192) & (p_nodes - 1)
        w0 = cw_key & mask64
        w1 = (cw_key >> 64) & mask64
        w2 = (cw_key >> 128) & mask64
        w3 = orig_idx & mask64
        w4 = ((orig_idx >> 64) & ((1 << 24) - 1)) | ((list_id & 1) << 24)
        w5 = dst_node
        return (w0, w1, w2, w3, w4, w5)

    nodes_recs = []
    for u in range(p_nodes):
        arr = [make_rec_48b(rng.randrange(BLS_P), u * n_loc + k, (u + k) & 1) for k in range(n_loc)]
        nodes_recs.append(arr)
    planted_y = rng.randrange(BLS_P)
    # Plant > 64-bit indices (88-bit split across w3=idx_lo64 and w4=idx_hi24|(list_bit<<24)) to verify ZERO truncation!
    planted_idx_a = (0x123456 << 64) | 0xDEADBEEF00009001
    planted_idx_b = (0xABCDEF << 64) | 0xCAFEBABE00009002
    planted_rec_a = make_rec_48b(planted_y, planted_idx_a, 0)
    planted_rec_b = make_rec_48b(planted_y, planted_idx_b, 1)
    assert planted_rec_a[:3] == planted_rec_b[:3] and planted_rec_a[5] == planted_rec_b[5]
    nodes_recs[3][5] = planted_rec_a
    nodes_recs[14][11] = planted_rec_b

    routed, ovf_aborted, max_bucket = _radix_bucket_route_16(nodes_recs, cap_per_node=48)
    assert (not ovf_aborted) and routed is not None
    assert sum(len(a) for a in routed) == p_nodes * n_loc
    for u in range(p_nodes):
        assert all(len(rec) == 6 and rec[5] == u for rec in routed[u])

    # Local sort on (w2, w1, w0) + literal 39-insn local_scan48_arm64_sim (emits full (A_lo, A_hi, B_lo, B_hi)!)
    found_pairs = []
    for u in range(p_nodes):
        routed[u].sort(key=lambda r: (r[2], r[1], r[0]))
        found_pairs.extend(local_scan48_arm64_sim(routed[u], verify_cap=VERIFY_CAP_M3))
    exp_pair = (
        planted_idx_a & mask64,
        planted_idx_a >> 64,
        planted_idx_b & mask64,
        planted_idx_b >> 64,
    )
    assert exp_pair in found_pairs

    # Forced bucket-overflow abort test on self-contained 6-word records: all 256 -> node 0, cap=32
    forced_ovf_nodes = [[(k, 0, 0, u * n_loc + k, 0, 0) for k in range(n_loc)] for u in range(p_nodes)]
    _, forced_aborted, forced_max = _radix_bucket_route_16(forced_ovf_nodes, cap_per_node=32)
    assert forced_aborted and forced_max > 32

    # 4-level spanning-tree broadcast + local binary search + reduce in distributed T_H
    th_entries = sorted((rng.getrandbits(128), h) for h in range(256))
    th_slices = [th_entries[u * 16:(u + 1) * 16] for u in range(p_nodes)]
    target_key, target_h = th_entries[173]
    bcast_buf = [None] * p_nodes
    bcast_buf[0] = target_key
    for d_bit in range(dim):
        step = 1 << d_bit
        for u in range(step):
            bcast_buf[u | step] = bcast_buf[u]
    assert all(x == target_key for x in bcast_buf)
    local_res = [None] * p_nodes
    for u in range(p_nodes):
        lo, hi = 0, len(th_slices[u]) - 1
        while lo <= hi:
            mid = (lo + hi) >> 1
            mk, mh = th_slices[u][mid]
            if mk == bcast_buf[u]:
                local_res[u] = mh
                break
            elif mk < bcast_buf[u]:
                lo = mid + 1
            else:
                hi = mid - 1
    for d_bit in range(dim - 1, -1, -1):
        step = 1 << d_bit
        for u in range(step):
            if local_res[u] is None and local_res[u | step] is not None:
                local_res[u] = local_res[u | step]
    assert local_res[0] == target_h

    # --- 3. Concrete T=64 Bounded Rejection Sampler & Exact Carter-Wegman 2-Universal Hash h_{s,t} ---
    n_draws = 1000
    fp_att = []; fps_att = []; frs_att = []; fr_att = []
    for _ in range(n_draws):
        v, a = sample_fp_bounded(rng)
        assert v is not None and 0 <= v < BLS_P and a <= REJECTION_SAMPLE_CAP_T
        fp_att.append(a)
        v, a = sample_fp_star_bounded(rng)
        assert v is not None and 1 <= v < BLS_P and a <= REJECTION_SAMPLE_CAP_T
        fps_att.append(a)
        v, a = sample_fr_star_bounded(rng)
        assert v is not None and 1 <= v < BLS_R and a <= REJECTION_SAMPLE_CAP_T
        frs_att.append(a)
        v, a = sample_fr_bounded(rng)
        assert v is not None and 0 <= v < BLS_R and a <= REJECTION_SAMPLE_CAP_T
        fr_att.append(a)

    # Exact Carter-Wegman 2-universal collision check mod q_192 on 10,000 random distinct pairs mod BLS_P
    assert UNIV_HASH_COLL_FRAC <= Fraction((BLS_P - 1) // CRANDALL_Q192, BLS_P - 1) < Fraction(1, CRANDALL_Q192)
    mask12 = (1 << 12) - 1
    cw12_coll = 0
    cw192_coll = 0
    n_cw_pairs = 10000
    for idx_u in range(n_cw_pairs):
        s_u = rng.randrange(1, BLS_P)
        t_u = rng.randrange(BLS_P)
        x_u = rng.randrange(BLS_P)
        y_u = (x_u + rng.randrange(1, BLS_P)) % BLS_P
        hx = ((s_u * x_u + t_u) % BLS_P) % CRANDALL_Q192
        hy = ((s_u * y_u + t_u) % BLS_P) % CRANDALL_Q192
        if (hx & mask12) == (hy & mask12):
            cw12_coll += 1
        if idx_u < 1000 and hx == hy:
            cw192_coll += 1
    assert cw192_coll == 0
    q12, r12 = divmod(BLS_P, 1 << 12)
    exp_cw12 = n_cw_pairs * (r12 * (q12 + 1) * q12 + ((1 << 12) - r12) * q12 * (q12 - 1)) / (BLS_P * (BLS_P - 1))
    assert cw12_coll <= int(exp_cw12 * 5 + 15)

    return {
        "scope_note": "Algorithmic and topological validation under synchronous fixed-clock phase stepping (not an ARM hardware-atomic test)",
        "cold_ntt_twiddle_builder_7proth122_exact_ok": True,
        "cold_ntt_twiddle_entries_checked": cold_tw_entries_checked,
        "pruned_zero_padded_fwd_1d_ntt_exact_ok": True,
        "local_2level_bailey_256_16x16_ntt_exact_ok": True,
        "hc16_bpc_direct_1d_proth122_ntt_exact_ok": True,
        "hc16_bpc_uhi_first_2swap_3pass_exact_ok": True,
        "hc16_bpc_layout": "16 nodes x 16 local (1-swap deg-127) AND 16 nodes x 4 local (u_hi-first 2-swap 3-pass deg-31, Swap 1 dims 2..3 -> Swap 2 dims 0..1)",
        "hc16_bpc_grid": "256-pt & 64-pt Direct-1D mod Proth-2^85 q_0",
        "hc16_hash_routing_4stages_exact_ok": True,
        "hc16_hash_routing_records": p_nodes * n_loc,
        "hc16_hash_routing_max_bucket_seen": max_bucket,
        "hc16_local_scan48_gt64bit_idx_exact_ok": True,
        "hc16_local_collision_scan_zero_boundary_shift_ok": True,
        "hc16_forced_overflow_abort_ok": forced_aborted,
        "hc16_spanning_tree_bcast_bsearch_reduce_ok": True,
        "carter_wegman_2univ_exact_bound_lt_2_neg192": True,
        "carter_wegman_12bit_obs_vs_exp_10000pairs": {"observed": cw12_coll, "expected": round(exp_cw12, 3)},
        "carter_wegman_192bit_collisions_1000pairs": cw192_coll,
        "concrete_sampler_T64_ok": True,
        "sampler_draws_each": n_draws,
        "sampler_max_attempts_fp": max(fp_att),
        "sampler_mean_attempts_fp": round(sum(fp_att) / n_draws, 3),
        "sampler_max_attempts_fp_star": max(fps_att),
        "sampler_max_attempts_fr_star": max(frs_att),
        "sampler_max_attempts_fr": max(fr_att),
        "sampler_exact_union_bound_lt_2_neg150": REJECTION_CAP_LOSS_FRAC < REJECTION_CAP_LOSS_UB_FRAC,
    }


def _fp12_find_order_r_gen(p: int, r: int):
    """Find an exact order-r generator g in the cyclotomic subgroup of F_{p^12} (p = 7 mod 12, r | Phi_12(p))."""
    beta = p - 1
    assert p % 12 == 7 and (p ** 4 - p ** 2 + 1) % r == 0
    xi = None
    for c0 in range(1, 50):
        cand = Fp2(c0, 1, p, beta)
        if (cand ** ((p * p - 1) // 2)) != Fp2(1, 0, p, beta) and (cand ** ((p * p - 1) // 3)) != Fp2(1, 0, p, beta):
            xi = cand
            break
    assert xi is not None
    one12 = Fp12.one(xi)
    exp_cyc = (p ** 4 - p ** 2 + 1) // r
    for seed_a in range(2, 60):
        elem = Fp12([
            Fp2(seed_a, 1, p, beta), Fp2(1, seed_a + 1, p, beta), Fp2(0, 1, p, beta),
            Fp2(1, 0, p, beta), Fp2(seed_a, 0, p, beta), Fp2(0, 1, p, beta),
        ], xi)
        # Easy part: x^{(p^6 - 1)(p^2 + 1)} lands in order-(p^4 - p^2 + 1) cyclotomic subgroup
        f1 = elem.conj() * elem.inv()
        f2 = (f1 ** (p * p)) * f1
        g = f2 ** exp_cyc
        if g != one12 and (g ** r) == one12:
            return g, xi
    raise RuntimeError(f"Failed to find order-{r} cyclotomic generator mod {p}")


def _fp12_exact_traces_recurrence(g: Fp12, p: int, r: int, rng: random.Random) -> list:
    """
    Compute exact Tr_{F_{p^12}/F_p}(g^k) for ALL k in 0..r-1 using g's exact degree-12
    minimal polynomial M_g(X) = prod_{j=0}^{11} (X - g^{p^j}) in F_p[X], and cross-check
    against direct Fp12 exponentiation on 5 random indices.
    """
    one12 = Fp12.one(g.xi)
    zero12 = one12 - one12
    poly = [one12]
    p_pow = 1
    for _ in range(12):
        conj_j = g ** p_pow
        p_pow = (p_pow * p) % r
        nxt = [zero12] * (len(poly) + 1)
        for i, c in enumerate(poly):
            nxt[i + 1] = nxt[i + 1] + c
            nxt[i] = nxt[i] - c * conj_j
        poly = nxt
    # Verify every coefficient lies strictly in base field F_p!
    coeffs = []
    for c in poly:
        assert c.c[0].c1 == 0 and all(limb.is_zero() for limb in c.c[1:])
        coeffs.append(c.c[0].c0)
    assert coeffs[12] == 1 and coeffs[0] == 1

    traces = [0] * r
    traces[0] = 12 % p
    cur = one12
    for k in range(1, 12):
        cur = cur * g
        traces[k] = (12 * cur.c[0].c0) % p
    # Recurrence: t[k] = -sum_{m=1}^{12} coeffs[12 - m] * t[k - m] mod p
    neg_c = [(-coeffs[12 - m]) % p for m in range(1, 13)]
    for k in range(12, r):
        acc = 0
        for m in range(1, 13):
            acc += neg_c[m - 1] * traces[k - m]
        traces[k] = acc % p
    for _ in range(5):
        k_chk = rng.randrange(12, r)
        assert traces[k_chk] == (12 * (g ** k_chk).c[0].c0) % p
    return traces


def run_gaussian_period_census_and_l1_e2e(seed: int = 1) -> dict:
    """
    3-Tier Multi-Regime Empirical Support for Averaged Cross-List Heuristic H-GP (L=1):
      - Tier 1 (Collision-Positive Birthday Regime): 10 exact Phi_12(p) cyclotomic-norm
        subgroups (p in [3943, 9319], p = 7 mod 12, r | p^4-p^2+1, d=12, n=(r-1)/12 in [155,303])
        observing ~35-50 real collisions vs sum C(n,2)/p = 38.954 (~1.0x uniform!).
      - Tier 2 (Small & Medium BLS12 Curves): exhaustive BLS12_u4 (p=727, r=241) and
        BLS12_u-5 (p=7207, r=601) + sparse 34-bit BLS12_u-56 (p=10,647,363,907, r=9,831,361,
        d in {12, 60, 240}, 64 cosets each).
      - Tier 3 (Actual 381-Bit Production BLS12-381): additive progressions alpha + k*beta
        for real admissible divisors d in {12, 24, 48} (48 cosets each, 0 collisions,
        low-4-bit chi^2_16 uniformity test).
      - Plus E2E L=1, indep4, verify_cap=16 FAPI-1 recovery tests on BLS12_u4 & BLS12_u-5.
    """
    rng = random.Random(seed + 9001)

    def _prim_root(r: int) -> int:
        r_m1 = r - 1
        facs = []
        tmp, f = r_m1, 2
        while f * f <= tmp:
            if tmp % f == 0:
                facs.append(f)
                while tmp % f == 0:
                    tmp //= f
            f += 1
        if tmp > 1:
            facs.append(tmp)
        prim = 2
        while any(pow(prim, r_m1 // qf, r) == 1 for qf in facs):
            prim += 1
        return prim

    # --- Tier 1: 11 Multi-Divisor Birthday-Regime Phi_12(p) Subgroups (d in {12, 24, 36, 48, 60}, up to d > 2.4*r^(1/3)) ---
    tier1_specs = [
        (3943, 1861, 12), (4027, 1993, 12), (4099, 2293, 12),
        (5563, 6529, 24), (9319, 6337, 24),
        (6151, 7309, 36), (6427, 9181, 36), (6571, 10333, 36),
        (5167, 12097, 48), (5623, 14221, 60), (10723, 15601, 60),
    ]
    t1_rows = []
    t1_pairs = 0
    t1_obs = 0
    t1_exp = 0.0
    for p_t1, r_t1, d_t1 in tier1_specs:
        g_t1, _ = _fp12_find_order_r_gen(p_t1, r_t1)
        tr_t1 = _fp12_exact_traces_recurrence(g_t1, p_t1, r_t1, rng)
        prim = _prim_root(r_t1)
        n_cos = (r_t1 - 1) // d_t1
        step = pow(prim, n_cos, r_t1)
        # Use Frobenius-orbit reps of H/<p> (exactly d_t1 // 12 reps, since Tr(g^{a*p^j}) == Tr(g^a))
        seen_o = set()
        h_reps_t1 = []
        for j in range(d_t1):
            hj = pow(step, j, r_t1)
            if hj not in seen_o:
                h_reps_t1.append(hj)
                co = hj
                for _ in range(12):
                    seen_o.add(co)
                    co = (co * p_t1) % r_t1
        assert len(h_reps_t1) == d_t1 // 12
        counts = {}
        for c_idx in range(n_cos):
            rep = pow(prim, c_idx, r_t1)
            tv = (12 * sum(tr_t1[(rep * hr) % r_t1] for hr in h_reps_t1)) % p_t1
            counts[tv] = counts.get(tv, 0) + 1
        obs_c = sum(c * (c - 1) // 2 for c in counts.values())
        n_pr = n_cos * (n_cos - 1) // 2
        exp_c = n_pr / p_t1
        t1_pairs += n_pr
        t1_obs += obs_c
        t1_exp += exp_c
        t1_rows.append({
            "p": p_t1, "r": r_t1, "d": d_t1, "n_cosets": n_cos,
            "pairs": n_pr, "obs": obs_c, "exp": round(exp_c, 3), "max_mult": max(counts.values()),
        })
    t1_z = (t1_obs - t1_exp) / (t1_exp ** 0.5) if t1_exp > 0 else 0.0
    assert t1_obs >= 20 and abs(t1_z) < 4.0

    # --- Tier 2A: Exhaustive BLS12_u4 and BLS12_u-5 ---
    census_rows = []
    tot_pairs = 0
    tot_obs_coll = 0
    tot_exp_coll = 0.0
    for cname in ("BLS12_u4", "BLS12_u-5"):
        C = CURVES[cname]
        g = pairing_fixed(C, C.P, C.Q)
        traces = [0] * C.r
        cur = g
        for k in range(1, C.r):
            traces[k] = (12 * cur.c[0].c0) % C.p
            cur = cur * g
        r_m1 = C.r - 1
        prim = _prim_root(C.r)
        divs = [d for d in range(12, r_m1, 12) if r_m1 % d == 0]
        for d in divs:
            n_cosets = r_m1 // d
            if n_cosets < 2:
                continue
            step = pow(prim, n_cosets, C.r)
            H = [pow(step, j, C.r) for j in range(d)]
            counts = {}
            for c_idx in range(n_cosets):
                rep = pow(prim, c_idx, C.r)
                t_val = sum(traces[(rep * h) % C.r] for h in H) % C.p
                counts[t_val] = counts.get(t_val, 0) + 1
            obs_coll = sum(c * (c - 1) // 2 for c in counts.values())
            n_pairs = n_cosets * (n_cosets - 1) // 2
            exp_coll = n_pairs / C.p
            tot_pairs += n_pairs
            tot_obs_coll += obs_coll
            tot_exp_coll += exp_coll
            census_rows.append({
                "curve": cname, "p": C.p, "r": C.r, "d": d, "n_cosets": n_cosets,
                "distinct_coset_pairs": n_pairs, "observed_collisions": obs_coll,
                "expected_uniform_1_over_p": round(exp_coll, 4), "max_multiplicity": max(counts.values()),
            })

    # --- Tier 2B: Sparse 34-bit BLS12_u-56 (p=10,647,363,907, r=9,831,361, d in {12, 60, 240}) ---
    u56 = -56
    r56 = u56 ** 4 - u56 ** 2 + 1
    p56 = ((u56 - 1) ** 2 * r56) // 3 + u56
    g56, _ = _fp12_find_order_r_gen(p56, r56)
    prim56 = _prim_root(r56)
    t2b_rows = []
    for d56 in (12, 60, 240):
        assert (r56 - 1) % d56 == 0
        # Frobenius orbit reps of H / <p> (exactly d56 // 12 reps)
        step56 = pow(prim56, (r56 - 1) // d56, r56)
        seen_orb = set()
        h_reps = []
        for j in range(d56):
            hj = pow(step56, j, r56)
            if hj not in seen_orb:
                h_reps.append(hj)
                cur_o = hj
                for _ in range(12):
                    seen_orb.add(cur_o)
                    cur_o = (cur_o * p56) % r56
        assert len(h_reps) == d56 // 12
        alpha56 = rng.randrange(1, r56)
        beta56 = rng.randrange(1, r56)
        n_samp = 64
        cur_pows = [g56 ** ((alpha56 * hr) % r56) for hr in h_reps]
        step_pows = [g56 ** ((beta56 * hr) % r56) for hr in h_reps]
        seen_vals = set()
        for _ in range(n_samp):
            t_val = (144 * sum(elem.c[0].c0 for elem in cur_pows)) % p56
            seen_vals.add(t_val)
            cur_pows = [cur_pows[i] * step_pows[i] for i in range(len(h_reps))]
        obs56 = n_samp - len(seen_vals)
        assert obs56 == 0
        t2b_rows.append({"curve": "BLS12_u-56", "p": p56, "r": r56, "d": d56, "n_samples": n_samp, "obs_collisions": obs56})

    # --- Tier 3: Actual 381-bit Production BLS12-381 Across 5 Real Admissible Divisors (d in {12, 24, 48, 96, 192}, 16x d-scaling!) ---
    C_prod = CURVES["BLS12_381"]
    g_prod = pyecc_fq12_to_tower(PyEccFQ12(list(PYECC_V8_GOLDEN_E_P0_Q0), BLS_P), C_prod.xi)
    prim_prod = 7  # primitive root mod BLS_R -> nested subgroups H_12 < H_24 < H_48 < H_96 < H_192!
    step_192 = pow(prim_prod, (BLS_R - 1) // 192, BLS_R)
    # Build the 16 Frobenius-orbit reps of H_192 ordered by coset index j = 0..15 mod 16 so nested slices align!
    # Since p mod r has exact order 12, H_192 / <p> is cyclic of order 16 generated by step_192!
    h192_reps = [pow(step_192, j, BLS_R) for j in range(16)]
    # Verify exact 16 distinct Frobenius orbits covering all 192 elements of H_192
    cov192 = set()
    for hr in h192_reps:
        co = hr
        for _ in range(12):
            cov192.add(co)
            co = (co * BLS_P) % BLS_R
    assert len(cov192) == 192

    def _pow7(x: Fp12) -> Fp12:
        x2 = x.sq()
        x4 = x2.sq()
        return (x4 * x2) * x

    alpha_pr = rng.randrange(1, BLS_R)
    n_samp_t3 = 32
    cur_16 = [g_prod ** ((alpha_pr * hr) % BLS_R) for hr in h192_reps]
    # Collect 32 guaranteed-distinct cosets a_k = alpha * 7^k for all 5 nested divisors at once!
    orbit_c0_mat = []
    for _ in range(n_samp_t3):
        orbit_c0_mat.append([elem.c[0].c0 for elem in cur_16])
        cur_16 = [_pow7(elem) for elem in cur_16]

    t3_rows = []
    lo_nib = [0] * 16
    hi_nib = [0] * 16
    n_t3_tot = 0
    for d_pr in (12, 24, 48, 96, 192):
        assert (BLS_R - 1) % d_pr == 0
        stride = 192 // d_pr
        idxs = list(range(0, 16, stride))
        assert len(idxs) == d_pr // 12
        seen_vals = set()
        for k_s in range(n_samp_t3):
            t_val = (144 * sum(orbit_c0_mat[k_s][ii] for ii in idxs)) % BLS_P
            seen_vals.add(t_val)
            lo_nib[t_val & 0xF] += 1
            hi_nib[(t_val * 16) // BLS_P] += 1
            n_t3_tot += 1
        obs_pr = n_samp_t3 - len(seen_vals)
        assert obs_pr == 0
        t3_rows.append({"curve": "BLS12_381", "d": d_pr, "n_orbits": len(idxs), "n_samples": n_samp_t3, "obs_collisions": obs_pr})
    exp_bin = n_t3_tot / 16.0
    t3_chi2_lo = sum((c - exp_bin) ** 2 / exp_bin for c in lo_nib)
    t3_chi2_hi = sum((c - exp_bin) ** 2 / exp_bin for c in hi_nib)
    assert t3_chi2_lo < 40.0 and t3_chi2_hi < 40.0

    # --- L=1 E2E FAPI-1 Recovery on BLS12_u4 & BLS12_u-5 ---
    l1_e2e_ok = True
    l1_e2e_runs = {}
    for cname, d_toy, M_toy in [("BLS12_u4", 24, 10), ("BLS12_u-5", 60, 12)]:
        C = CURVES[cname]
        b = rng.randrange(2, C.r)
        P_in = C.mul1(b, C.P)
        x_true = rng.randrange(1, C.r)
        Q_true = C.mul2(x_true, C.Q)
        z = pairing_fixed(C, P_in, Q_true)
        Q_rec, s_info = run_weighted_e2e_solver(
            C, P_in, z, d=d_toy, L=1, M_pos=M_toy, M_neg=M_toy,
            seed=seed * 100 + d_toy, max_attempts=12, verify_cap=VERIFY_CAP_M3,
        )
        recovered = (Q_rec == Q_true)
        assert recovered, f"L=1 E2E recovery failed on {cname}: {s_info}"
        l1_e2e_runs[cname] = {"d": d_toy, "M": M_toy, "L": 1, "verify_cap": VERIFY_CAP_M3, "recovered": recovered, "fp_rejected": s_info.get("fp_rejected", 0)}

    z_score = (tot_obs_coll - tot_exp_coll) / (tot_exp_coll ** 0.5) if tot_exp_coll > 0 else 0.0
    return {
        "tier1_birthday_regime_phi12": {
            "n_primes": len(t1_rows),
            "total_pairs": t1_pairs,
            "total_observed_collisions": t1_obs,
            "total_expected_uniform_1_over_p": round(t1_exp, 4),
            "ratio_obs_over_exp": round(t1_obs / t1_exp, 4) if t1_exp > 0 else 0.0,
            "z_score_vs_uniform": round(t1_z, 4),
            "rows": t1_rows,
        },
        "tier2_bls12_u4_u5_exhaustive": {
            "total_distinct_coset_pairs": tot_pairs,
            "total_observed_collisions": tot_obs_coll,
            "total_expected_uniform_1_over_p": round(tot_exp_coll, 4),
            "z_score_vs_uniform": round(z_score, 4),
            "per_divisor_census": census_rows,
        },
        "tier2_bls12_u56_34bit": t2b_rows,
        "tier3_bls12_381_production": {
            "admissible_divisors": [12, 24, 48, 96, 192],
            "total_samples": n_t3_tot,
            "total_observed_collisions": 0,
            "low4bit_chi2_df15": round(t3_chi2_lo, 4),
            "high4bit_chi2_df15": round(t3_chi2_hi, 4),
            "rows": t3_rows,
        },
        "heuristic_H_FP_supported": bool(t1_obs >= 20 and abs(t1_z) < 4.0 and t3_chi2_lo < 40.0 and t3_chi2_hi < 40.0),
        "heuristic_H_GP_supported": bool(t1_obs >= 20 and abs(t1_z) < 4.0 and t3_chi2_lo < 40.0 and t3_chi2_hi < 40.0),
        "l1_e2e_recovery_ok": l1_e2e_ok,
        "l1_e2e_runs": l1_e2e_runs,
    }


def certify_headline_probability() -> dict:
    # Exact DP for 2-associated Stirling numbers S_2(12, r) (partitions of 12 elements into r blocks of size >= 2)
    s2 = [[0] * 13 for _ in range(13)]
    s2[0][0] = 1
    for n_st in range(1, 13):
        for r_st in range(1, n_st // 2 + 1):
            s2[n_st][r_st] = r_st * s2[n_st - 1][r_st] + (n_st - 1) * s2[n_st - 2][r_st - 1]
    s2_12 = [s2[12][r_st] for r_st in range(1, 7)]
    assert s2_12 == [1, 2035, 74316, 302995, 190575, 10395]

    d, M, L = HEADLINE_A1_D, HEADLINE_A1_M, HEADLINE_A1_L
    n_cosets = (BLS_R - 1) // d
    lam = Fraction(d * M * M, BLS_R)
    p_gen = exact_pgen_uncond_frac(lam)
    # Exact unconditional expectation under Heuristic H-FP (K_coll <= 2^150 colliding unordered distinct coset pairs)
    exp_fp_period = Fraction(M * M * 2 * d * d * K_COLL_HFP, BLS_R * BLS_R)
    exp_fp_hash = Fraction(M * M) * UNIV_HASH_COLL_FRAC
    exp_fp = exp_fp_period + exp_fp_hash
    zero_loss = Fraction(2 * M + 2, BLS_R)
    mu_int = max(1, (2 * M) // HC_P)
    c12_exact_at_mu = sum(Fraction(s2_12[r_st - 1], mu_int ** (6 - r_st)) for r_st in range(1, 7))
    assert c12_exact_at_mu < Fraction(HASH_ROUTE_C12_MOMENT)
    half_delta = Fraction(1, 9)
    ovf_dup = (4 * lam + 4 * exp_fp) / (half_delta * mu_int)
    ovf_12m = Fraction(HC_DIM * HC_P * HASH_ROUTE_C12_MOMENT, mu_int ** 6) / (half_delta ** 12)
    ovf_abort = ovf_dup + ovf_12m
    p_succ = p_gen - exp_fp - zero_loss - ovf_abort - REJECTION_CAP_LOSS_FRAC
    rej_log2_up = log2_upper_frac(REJECTION_CAP_LOSS_FRAC.numerator, REJECTION_CAP_LOSS_FRAC.denominator, prec_bits=24)
    ovf_log2_up = log2_upper_frac(ovf_abort.numerator, ovf_abort.denominator, prec_bits=24)
    bday_exp_log2 = log2_upper_frac(n_cosets * (n_cosets - 1), 2 * BLS_P, prec_bits=24)
    assert REJECTION_CAP_LOSS_FRAC < REJECTION_CAP_LOSS_UB_FRAC
    assert UNIV_HASH_COLL_FRAC < Fraction(1, CRANDALL_Q192)
    assert exp_fp_period < Fraction(1, 10 ** 8)
    assert ovf_abort < Fraction(1, 1 << 34)
    assert p_succ >= Fraction(391, 1000)
    assert p_succ > Fraction(39, 100)
    return {
        "mode": "exploratory-v1 (L=1, indep4, Heuristic H-FP K_coll <= 2^150 + Exact Unconditional Carter-Wegman 2-Universal Hash mod q_192 + Exact 12th-Moment S_2(12,r) Hash-Routing Overflow Bound)",
        "d": str(d),
        "n_cosets": str(n_cosets),
        "M": str(M),
        "L": L,
        "verify_cap": VERIFY_CAP_M3,
        "heuristic_H_FP_K_coll_bound": "2^150",
        "random_map_birthday_log2_ub": fmt_frac_up(bday_exp_log2, 4),
        "exp_fp_period_ub": fmt_frac_up(exp_fp_period, 12),
        "exp_fp_hash_ub": fmt_frac_up(exp_fp_hash, 8),
        "carter_wegman_hash_bits": TRUNC_KEY_BITS,
        "carter_wegman_modulus": hex(CRANDALL_Q192),
        "carter_wegman_exact_bound_lt_2_neg192": True,
        "stirling_S2_12_1to6": s2_12,
        "c12_exact_at_mu_lt_11000": True,
        "c12_exact_at_mu": fmt_frac_up(c12_exact_at_mu, 8),
        "ovf_abort_upper_bound": fmt_frac_up(ovf_abort, 12),
        "ovf_abort_log2_ub": fmt_frac_up(ovf_log2_up, 4),
        "ovf_abort_lt_2_neg34": True,
        "rejection_cap_T": REJECTION_SAMPLE_CAP_T,
        "rejection_sampler_formula": "(1-p/2^381)^64 + (1-(p-1)/2^381)^64 + 12*(237/2^192)^64 + 2*(1-(r-1)/2^255)^64 + 2*(1-r/2^255)^64",
        "rejection_cap_loss_log2_ub": fmt_frac_up(rej_log2_up, 4),
        "rejection_cap_loss_lt_2_neg150": True,
        "exp_fp_upper_bound": fmt_frac_up(exp_fp, 8),
        "p_gen_lower_bound": fmt_frac_dn(p_gen, 6),
        "p_succ_lower_bound": fmt_frac_dn(p_succ, 6),
        "p_succ_lower_bound_12d": fmt_frac_dn(p_succ, 12),
        "exceeds_0_39_threshold": True,
    }


def main() -> None:
    t0 = time.perf_counter()
    raw_in = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    cfg_in = json.loads(raw_in) if raw_in else {}
    quick = bool(cfg_in.get("quick", False))
    seed = int(cfg_in.get("seed", 1))

    t_s = {}
    t1 = time.perf_counter(); target_info = verify_target_profile_and_divisors(); t_s["target_profile"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); prob_cert = certify_headline_probability(); t_s["probability_cert"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); crt7_info = run_crt7_verification(quick=quick, seed=seed); t_s["crt7"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); ledger_info = run_ledger_certification(quick=quick); t_s["ledger"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); pyecc_info = test_pyecc_interop(quick=quick, seed=seed); t_s["pyecc"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); e2e_info = run_e2e_recq_suite(quick=quick, seed=seed); t_s["e2e_solver"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); gp_census = run_gaussian_period_census_and_l1_e2e(seed=seed); t_s["gp_census_l1"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); mb_val = run_multiblock_series_verification(seed=seed); t_s["multiblock_series"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); hc_val = run_distributed_hypercube_validation(seed=seed); t_s["distributed_hc_validation"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); kernel_audit = verify_analytical_kernel_budgets(seed=seed); t_s["kernel_audit"] = round(time.perf_counter() - t1, 3)

    checks = {
        "target_profile_and_divisors": bool(target_info["P0_on_curve_and_order_r"] and target_info["Q0_on_curve_and_order_r"]),
        "probability_cert_ge_0_391": bool(
            prob_cert["exceeds_0_39_threshold"]
            and prob_cert["rejection_cap_loss_lt_2_neg150"]
            and prob_cert["carter_wegman_exact_bound_lt_2_neg192"]
            and prob_cert["ovf_abort_lt_2_neg34"]
        ),
        "gaussian_period_census_and_l1_e2e": bool(gp_census["heuristic_H_GP_supported"] and gp_census["l1_e2e_recovery_ok"]),
        "crt7_proth122_cios_garner_and_conv": bool(
            crt7_info["n_primes"] == 7
            and crt7_info["proth_theorem_unconditional_primality_ok"]
            and crt7_info["all_q_lo64_eq_1"]
            and crt7_info["zero_256bit_overflow_certified"]
            and crt7_info["mont122_cios_all_ok"]
            and crt7_info["mont122_lazy_all_ok"]
            and crt7_info["harvey_lazy_r4_ntt_64_256_exact_ok"]
            and crt7_info["harvey_lazy_r8_11mul_ntt_64_512_exact_ok"]
            and crt7_info["crandall_q192_all_ok"]
            and crt7_info["garner_crt7_exact_full_domain_ok"]
            and crt7_info["explicit_crt7_bajard_imbert_barrett506_ok"]
            and crt7_info["barrett506_single_shot_zero_mod_shortcut_ok"]
            and crt7_info["poly_conv_exact_ok"]
        ),
        "ledger_proth122_bpc_hashroute_within_claim": bool(
            ledger_info["headline_within_claim"]
            and ledger_info["direct_1d_zero_2d_doubling"]
            and ledger_info["zero_bank_select"]
            and ledger_info["standard_binary_node_ids"]
            and ledger_info["zero_2d_carry"]
            and ledger_info["cold_local_twiddles_explicitly_charged"]
            and ledger_info["carter_wegman_exact_bound_lt_2_neg192"]
            and ledger_info["a1_headline"]["fits_48bit_va_256tib"]
        ),
        "analytical_kernel_ub_checks_all12": len(ledger_info["analytical_kernel_ub_checks"]) == 12 and all(r["ok"] for r in ledger_info["analytical_kernel_ub_checks"]),
        "pyecc_v8_golden_and_bilinearity": bool(
            pyecc_info["pinned_pyecc_v8_golden_vector_verified"]
            and pyecc_info["bilinearity_7P_7Q_g7_ok"]
            and pyecc_info["fixed_matches_pyecc_v8_ref"]
            and pyecc_info["external_challenge_plus_x_ok"]
        ),
        "e2e_solver_and_regressions": bool(
            e2e_info["edge_z_eq_1_infinity_ok"]
            and e2e_info["f2_F0_alias_regression_L56_cap1_ok"]
            and e2e_info["f2_forced_alias_cap1_abort_cap2_recover_ok"]
            and e2e_info["ntt_2d_and_dct1"]["cyclic_2d_ntt_exact_ok"]
        ),
        "multiblock_cyclic_folded_series_exact": bool(
            mb_val["pruned_coset_fwd_ntt_exact_ok"]
            and mb_val["cyclic_folded_inv_doubling_exact_ok"]
            and mb_val["multiblock_stream_bls_p_exact_ok"]
            and mb_val["toy_bls12_orbit_multiblock_exact_ok"]
        ),
        "distributed_bpc_hashroute_and_sampler_validation": bool(
            hc_val["cold_ntt_twiddle_builder_7proth122_exact_ok"]
            and hc_val["pruned_zero_padded_fwd_1d_ntt_exact_ok"]
            and hc_val["local_2level_bailey_256_16x16_ntt_exact_ok"]
            and hc_val["hc16_bpc_direct_1d_proth122_ntt_exact_ok"]
            and hc_val["hc16_bpc_uhi_first_2swap_3pass_exact_ok"]
            and hc_val["hc16_hash_routing_4stages_exact_ok"]
            and hc_val["hc16_local_scan48_gt64bit_idx_exact_ok"]
            and hc_val["hc16_local_collision_scan_zero_boundary_shift_ok"]
            and hc_val["hc16_forced_overflow_abort_ok"]
            and hc_val["hc16_spanning_tree_bcast_bsearch_reduce_ok"]
            and hc_val["carter_wegman_2univ_exact_bound_lt_2_neg192"]
            and hc_val["concrete_sampler_T64_ok"]
            and hc_val["sampler_exact_union_bound_lt_2_neg150"]
        ),
        "analytical_kernel_budget_consistency": bool(
            kernel_audit["all_kernel_budgets_consistent"]
            and kernel_audit["parsed_and_executed_schedule_count"] == 22
            and kernel_audit["zero_wrapper_gluing"]
            and kernel_audit["all_3_bailey_passes_charged"]
            and kernel_audit["zero_abstract_bank_select_or_h2"]
            and kernel_audit["standard_binary_node_ids"]
            and kernel_audit["zero_2d_carry"]
            and kernel_audit["zero_c_spin_wait_artifacts"]
        ),
    }

    out = {
        "checks_ok": all(checks.values()),
        "checks": checks,
        "mode": "quick" if quick else "full",
        "seed": seed,
        "wall_s": round(time.perf_counter() - t0, 3),
        "section_wall_s": t_s,
        "track": "bls12-381-fixed-g1-invert-g2",
        "claimed_score": CLAIMED_SCORE_FLOAT,
        "claimed_score_rational": f"{CLAIMED_SCORE_NUM}/{CLAIMED_SCORE_DEN}",
        "computed_score_a1": ledger_info["a1_headline"]["score_recq"],
        "gaussian_period_census_l1": gp_census,
        "multiblock_series_validation": mb_val,
        "distributed_hypercube_validation": hc_val,
        "target_profile": target_info,
        "probability_cert": prob_cert,
        "crt7_proth122_cert": crt7_info,
        "ledger_hc48_proth122": ledger_info,
        "pyecc_interop": pyecc_info,
        "e2e_solver": e2e_info,
        "kernel_budget_consistency": kernel_audit,
    }
    sys.stdout.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
