#!/usr/bin/env python3
"""
Declared Executable Evidence for bls12-381-fixed-g1-invert-g2 (recq / FAPI-1, M6 / v12).
Pure Python 3 stdlib (with optional live py_ecc interop check if installed).
Reads JSON inputs from stdin ({"quick": bool, "seed": int}), writes exactly one
JSON object to stdout with "checks_ok": true, and leaves stderr completely empty.
"""
from __future__ import annotations

import json
import math
import os
import random
import re
import sys
import time
from fractions import Fraction

sys.dont_write_bytecode = True

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

from crt7_proth122 import (
    CERTIFIED_PROTH122_PRIMES,
    is_prime_det64,
    mont122_proth_mul_sim,
    run_crt7_verification,
    verify_crt7_primes,
)
from curves_recq import (
    CURVES,
    Fp2,
    Fp12,
    PYECC_V8_GOLDEN_E_P0_Q0,
    PyEccFQ12,
    TARGET_P as BLS_P,
    pairing_fixed,
    pyecc_fq12_to_tower,
)
from ledger_recq import (
    BLS_HC52_R2_V7,
    BLS_HC52_R4_V7,
    BLS_R,
    C_GP_HEURISTIC,
    CLAIMED_SCORE_DEN,
    CLAIMED_SCORE_FLOAT,
    CLAIMED_SCORE_NUM,
    HASH_ROUTE_C12_MOMENT,
    HASH_ROUTE_DEGREE,
    HASH_ROUTE_SLACK_DEN,
    HASH_ROUTE_SLACK_NUM,
    HC_BARRIER_IR_PER_PHASE,
    HC_DIM,
    HC_LOCKSTEP_CHUNK_WORDS,
    HC_P,
    HEADLINE_A1_D,
    HEADLINE_A1_L,
    HEADLINE_A1_M,
    IR_TWIDDLE_BUILD_PER_ENTRY,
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
from arm64_vm_recq import (
    exec_local_scan48_vm,
    parse_kernels_md_schedules,
    verify_and_execute_all_kernels_md,
)
from solver_e2e_recq import (
    run_e2e_recq_suite,
    run_weighted_e2e_solver,
    test_pyecc_interop,
    verify_target_profile_and_divisors,
)


def verify_kernels_md_schedules_and_budgets(seed: int = 1) -> dict:
    """
    Parse AND dynamically execute ALL 16 integrated scalar ARMv8.0-A schedules
    directly from KERNELS.md using the scalar ARMv8.0-A VM in `arm64_vm_recq.py`.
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


def _bpc_half_array_swap_node_local_bits(nodes: list, node_dims: tuple, loc_bits: tuple) -> list:
    """
    Exact half-array BPC swap exchanging node bits `node_dims` with local bits
    `loc_bits` (1-to-1) on P = 16 nodes (16 local slots/node). For each pair
    (d_node, d_loc), exchanges the half-array where ((loc >> d_loc) & 1) != ((u >> d_node) & 1)
    across 1-hop hypercube edge u <-> u ^ (1 << d_node).
    """
    assert len(node_dims) == len(loc_bits)
    cur = [arr[:] for arr in nodes]
    for d_node, d_loc in zip(node_dims, loc_bits):
        n_bit = 1 << d_node
        l_bit = 1 << d_loc
        nxt = [arr[:] for arr in cur]
        for u in range(16):
            peer = u ^ n_bit
            u_bit = (u >> d_node) & 1
            for loc in range(16):
                if ((loc >> d_loc) & 1) != u_bit:
                    nxt[u][loc] = cur[peer][loc ^ l_bit]
        cur = nxt
    return cur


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
    Each record is a self-contained 6-word (48B) tuple:
      (w0, w1, w2, w3=orig_idx_lo64, w4=orig_idx_hi63|(list_id<<63), w5=dst_node).
    ZERO separate tag array: routing inspects rec[5] directly and preserves all 6 words!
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

    # --- 1. 4-D P=16-node Direct-1D u_hi-First 2-Swap, 3-Pass BPC Hypercube NTT (N = 256, 2+2 dims) ---
    # Exact toy mirror of KERNELS.md Section 1: N=256, P=16, N_loc=16, |u_hi|=|u_lo|=|h|=|m|=2:
    #   Pass 1: loc -> k_lo=(h,m) + twiddle w_256^(4*u_hi*k_lo)
    #   Swap 1: dims (2,3) swap node u_hi with local m -> node=(m,u_lo), local=(h,u_hi)
    #   Pass 2: u_hi -> k_2 + twiddle w_256^(u_lo*(k_lo + 16*k_2)) -> node=(m,u_lo), local=(h,k_2)
    #   Swap 2: dims (0,1) swap node u_lo with local k_2 -> node=(m,k_2), local=(h,u_lo)
    #   Pass 3: u_lo -> k_3 -> node=(m,k_2), local=(h,k_3), holding X[64*k_3 + 16*k_2 + 4*h + m]!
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

    def to_cyclic_16x16(poly):
        padded = poly + [0] * (N_bpc - len(poly))
        return [[padded[16 * loc + u] for loc in range(16)] for u in range(16)]

    def bpc_2swap_3pass_fwd(nodes):
        p1 = []
        for u in range(16):
            u_hi = u >> 2
            loc_ntt = _ntt_local_mod_q(nodes[u], q0, g0, inv=False)
            p1.append([(loc_ntt[k_lo] * pow(w256, 4 * u_hi * k_lo, q0)) % q0 for k_lo in range(16)])
        # Swap 1 (u_hi-first, dims 2..3): node bits (2,3)=u_hi <-> local bits (0,1)=m
        s1 = _bpc_half_array_swap_node_local_bits(p1, (2, 3), (0, 1))
        p2 = [[0] * 16 for _ in range(16)]
        for node in range(16):
            m, u_lo = node >> 2, node & 3
            for h in range(4):
                k_lo = (h << 2) | m
                sl = [s1[node][(h << 2) | u_hi] for u_hi in range(4)]
                tr = _ntt_local_mod_q(sl, q0, g0, inv=False)
                for k2 in range(4):
                    p2[node][(h << 2) | k2] = (tr[k2] * pow(w256, u_lo * (k_lo + 16 * k2), q0)) % q0
        # Swap 2 (dims 0..1): node bits (0,1)=u_lo <-> local bits (0,1)=k_2
        s2 = _bpc_half_array_swap_node_local_bits(p2, (0, 1), (0, 1))
        p3 = [[0] * 16 for _ in range(16)]
        for node in range(16):
            for h in range(4):
                sl = [s2[node][(h << 2) | u_lo] for u_lo in range(4)]
                tr = _ntt_local_mod_q(sl, q0, g0, inv=False)
                for k3 in range(4):
                    p3[node][(h << 2) | k3] = tr[k3]
        return p3

    def bpc_2swap_3pass_inv(nodes):
        p3i = [[0] * 16 for _ in range(16)]
        for node in range(16):
            for h in range(4):
                sl = [nodes[node][(h << 2) | k3] for k3 in range(4)]
                tr = _ntt_local_mod_q(sl, q0, g0, inv=True)
                for u_lo in range(4):
                    p3i[node][(h << 2) | u_lo] = tr[u_lo]
        s2i = _bpc_half_array_swap_node_local_bits(p3i, (0, 1), (0, 1))
        p2i = [[0] * 16 for _ in range(16)]
        for node in range(16):
            m, u_lo = node >> 2, node & 3
            for h in range(4):
                k_lo = (h << 2) | m
                sl = [(s2i[node][(h << 2) | k2] * pow(w256_inv, u_lo * (k_lo + 16 * k2), q0)) % q0 for k2 in range(4)]
                tr = _ntt_local_mod_q(sl, q0, g0, inv=True)
                for u_hi in range(4):
                    p2i[node][(h << 2) | u_hi] = tr[u_hi]
        s1i = _bpc_half_array_swap_node_local_bits(p2i, (2, 3), (0, 1))
        p1i = []
        for u in range(16):
            u_hi = u >> 2
            untw = [(s1i[u][k_lo] * pow(w256_inv, 4 * u_hi * k_lo, q0)) % q0 for k_lo in range(16)]
            p1i.append(_ntt_local_mod_q(untw, q0, g0, inv=True))
        return p1i

    fa_hc = bpc_2swap_3pass_fwd(to_cyclic_16x16(poly_a))
    fb_hc = bpc_2swap_3pass_fwd(to_cyclic_16x16(poly_b))
    ref_fa = _ntt_local_mod_q(poly_a + [0] * 128, q0, g0, inv=False)
    for m in range(4):
        for k2 in range(4):
            for h in range(4):
                for k3 in range(4):
                    assert fa_hc[(m << 2) | k2][(h << 2) | k3] == ref_fa[64 * k3 + 16 * k2 + 4 * h + m]
    fc_hc = [[(fa_hc[node][slot] * fb_hc[node][slot]) % q0 for slot in range(16)] for node in range(16)]
    out_hc = bpc_2swap_3pass_inv(fc_hc)
    got_prod = [out_hc[idx & 15][idx >> 4] for idx in range(N_bpc)]
    assert got_prod == ref_prod

    # --- 2. 4-D P=16-Node 12-Wise Poly Hash H_12 + 4-Stage Lockstep Radix-Bucket Routing (Self-Contained 48B = 6 x u64 Records) ---
    dim = 4
    p_nodes = 1 << dim
    n_loc = 16
    mask64 = (1 << 64) - 1
    mask63 = (1 << 63) - 1
    mask192 = (1 << TRUNC_KEY_BITS) - 1
    h12_coeffs = [sample_fp_bounded(rng)[0] for _ in range(HASH_ROUTE_DEGREE + 1)]
    cw_s, _ = sample_fp_star_bounded(rng)
    cw_t, _ = sample_fp_bounded(rng)

    def make_rec(y_fp: int, orig_idx: int, list_id: int):
        dst_node = _horner_poly_mod_p(y_fp, h12_coeffs, BLS_P) & (p_nodes - 1)
        cw_key = ((cw_s * y_fp + cw_t) % BLS_P) & mask192
        w0 = cw_key & mask64
        w1 = (cw_key >> 64) & mask64
        w2 = (cw_key >> 128) & mask64
        w3 = orig_idx & mask64
        w4 = ((orig_idx >> 64) & mask63) | ((list_id & 1) << 63)
        w5 = dst_node
        return (w0, w1, w2, w3, w4, w5)

    nodes_recs = []
    for u in range(p_nodes):
        arr = [make_rec(rng.randrange(BLS_P), u * n_loc + k, (u + k) & 1) for k in range(n_loc)]
        nodes_recs.append(arr)
    # Plant distant cross-list collision on nodes 3 and 14 with full >96-bit (127-bit range) indices!
    planted_y = rng.randrange(BLS_P)
    planted_idx_a = (0x123456789ABCDEF << 64) | 9001
    planted_idx_b = (0x76543210FEDCBA9 << 64) | 9002
    planted_rec_a = make_rec(planted_y, planted_idx_a, 0)
    planted_rec_b = make_rec(planted_y, planted_idx_b, 1)
    assert planted_rec_a[:3] == planted_rec_b[:3] and planted_rec_a[5] == planted_rec_b[5]
    nodes_recs[3][5] = planted_rec_a
    nodes_recs[14][11] = planted_rec_b

    # Snapshot multiset of all 6-word records before routing to verify exact 6-word preservation!
    orig_rec_multiset = sorted(rec for arr in nodes_recs for rec in arr)

    # Route with generous toy cap (3x mu for N=256 small-N variance); also test forced overflow abort below!
    routed, ovf_aborted, max_bucket = _radix_bucket_route_16(nodes_recs, cap_per_node=48)
    assert (not ovf_aborted) and routed is not None
    assert sum(len(a) for a in routed) == p_nodes * n_loc
    assert sorted(rec for arr in routed for rec in arr) == orig_rec_multiset
    for u in range(p_nodes):
        assert all(len(rec) == 6 and rec[5] == u for rec in routed[u])

    # Local sort + LIVE ARMv8.0-A VM execution of KERNELS.md `local_scan48` (full 127-bit emit, ZERO boundary shift!)
    scan48_insns = parse_kernels_md_schedules(os.path.join(_DIR, "KERNELS.md"))["local_scan48"]
    found_pairs = []
    for u in range(p_nodes):
        routed[u].sort(key=lambda r: (r[2], r[1], r[0]))
        emitted, _ = exec_local_scan48_vm(scan48_insns, routed[u], verify_cap=VERIFY_CAP_M3)
        for a_lo, a_hi, b_lo, b_hi in emitted:
            found_pairs.append(((a_hi << 64) | a_lo, (b_hi << 64) | b_lo))
    assert (planted_idx_a, planted_idx_b) in found_pairs

    # Edge-case stress test via LIVE ARMv8.0-A VM on KERNELS.md `local_scan48`: key (0,0,0) on record 0,
    # duplicate-key run [A1,A2,B1,B2], and >16 distinct colliding keys verifying strict cap=16 saturation!
    edge_recs = []
    edge_recs.append((0, 0, 0, 11, 0x111 | (0 << 63), 0))
    edge_recs.append((0, 0, 0, 22, 0x222 | (0 << 63), 0))
    edge_recs.append((0, 0, 0, 33, 0x333 | (1 << 63), 0))
    edge_recs.append((0, 0, 0, 44, 0x444 | (1 << 63), 0))
    for kk in range(1, 20):
        edge_recs.append((kk, 0, 0, 100 + kk, (kk << 40) | (0 << 63), 0))
        edge_recs.append((kk, 0, 0, 200 + kk, (kk << 41) | (1 << 63), 0))
    edge_emitted, _ = exec_local_scan48_vm(scan48_insns, edge_recs, verify_cap=VERIFY_CAP_M3)
    assert len(edge_emitted) == VERIFY_CAP_M3
    assert edge_emitted[0] == (22, 0x222, 33, 0x333)
    assert edge_emitted[15] == (115, 15 << 40, 215, 15 << 41)

    # Forced bucket-overflow abort test: route all 256 6-word records to node 0 with cap=32 -> MUST abort cleanly!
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

    # Exact Carter-Wegman 2-universal collision check on 10,000 random distinct pairs mod BLS_P
    assert UNIV_HASH_COLL_FRAC <= Fraction((BLS_P - 1) >> 192, BLS_P - 1) < Fraction(1, 1 << 192)
    mask12 = (1 << 12) - 1
    cw12_coll = 0
    cw192_coll = 0
    n_cw_pairs = 10000
    for idx_u in range(n_cw_pairs):
        s_u = rng.randrange(1, BLS_P)
        t_u = rng.randrange(BLS_P)
        x_u = rng.randrange(BLS_P)
        y_u = (x_u + rng.randrange(1, BLS_P)) % BLS_P
        hx = (s_u * x_u + t_u) % BLS_P
        hy = (s_u * y_u + t_u) % BLS_P
        if (hx & mask12) == (hy & mask12):
            cw12_coll += 1
        if idx_u < 1000 and (hx & mask192) == (hy & mask192):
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
        "hc16_bpc_2swap_3pass_direct_1d_proth122_ntt_exact_ok": True,
        "hc16_bpc_layout": "16 nodes x 16 local (cyclic placement n=16*loc+u, 2-Swap 3-Pass BPC = 2+2 dims per fwd/inv 1D NTT, ZERO 2D doubling, ZERO 2d_carry)",
        "hc16_bpc_grid": "256-pt Direct-1D mod Proth-2^85 q_0 (deg-127 exact poly mul)",
        "hc16_hash_routing_4stages_exact_ok": True,
        "hc16_hash_routing_6word_48b_preserved_ok": True,
        "hc16_hash_routing_records": p_nodes * n_loc,
        "hc16_hash_routing_max_bucket_seen": max_bucket,
        "hc16_local_collision_scan_zero_boundary_shift_ok": True,
        "hc16_local_scan48_arm64_sim_127bit_and_cap16_ok": True,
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


def _fp6_mul_mod_p(a: list, b: list, xi: int, p: int) -> list:
    c = [0, 0, 0, 0, 0, 0]
    for i in range(6):
        ai = a[i]
        if ai:
            for j in range(6):
                idx = i + j
                if idx < 6:
                    c[idx] += ai * b[j]
                else:
                    c[idx - 6] += ai * b[j] * xi
    return [v % p for v in c]


def _fp6_pow_mod_p(a: list, e: int, xi: int, p: int) -> list:
    res = [1, 0, 0, 0, 0, 0]
    base = a[:]
    while e:
        if e & 1:
            res = _fp6_mul_mod_p(res, base, xi, p)
        base = _fp6_mul_mod_p(base, base, xi, p)
        e >>= 1
    return res


def _chi2_16_bins(vals: list, p: int) -> float:
    bins = [0] * 16
    for v in vals:
        bins[(v * 16) // p] += 1
    exp = len(vals) / 16.0
    return sum((c - exp) * (c - exp) / exp for c in bins)


def _frobenius_orbit_reps(d: int, r: int, p: int, prim: int) -> list:
    """Return exact d/12 Frobenius-orbit representatives of H_d <= F_r^* (asserting 12|d, d|(r-1), p mod r in H_d)."""
    assert d % 12 == 0 and (r - 1) % d == 0
    step = pow(prim, (r - 1) // d, r)
    H = [pow(step, j, r) for j in range(d)]
    p_mod_r = p % r
    assert p_mod_r in H
    seen = set()
    reps = []
    for h in H:
        if h not in seen:
            reps.append(h)
            cur = h
            for _ in range(12):
                seen.add(cur)
                cur = (cur * p_mod_r) % r
    assert len(seen) == d and len(reps) == d // 12
    return reps


def run_gaussian_period_census_and_l1_e2e(seed: int = 1) -> dict:
    """
    3-Tier Multi-Regime Empirical Calibration for Averaged Cross-List Heuristic H-GP
    (single-period L=1, executed live inside Docker):
      - Tier 1 (Birthday-Regime Collision-Positive Calibration): 12 exhaustive k=6
        cyclotomic subgroups in F_{p^6}^* (r | p^2 - p + 1, p in [3529, 4177],
        6 | d | (r-1), n=(r-1)/d in [81, 241], sum C(n,2)/p = 31.356), directly
        testing observed collisions vs 1/p random-map expectation.
      - Tier 2 (Sparse-Regime BLS12 Scaling Ladder 10b -> 13b -> 34b p):
        Exhaustive all-cosets censuses on BLS12_u4 (10b p=727) & BLS12_u-5 (13b p=7,207)
        plus 34-bit BLS12_u-56 (u=-56, p=10,647,363,907, r=9,831,361, d in {12, 60, 240},
        100 distinct cosets/divisor along alpha+i*beta -> 300 periods, 0 collisions, chi2_16).
      - Tier 3 (Actual Production BLS12-381 381-bit p, 255-bit r):
        Direct evaluation of T(alpha + i*beta) = sum_{h in H_d} Tr(g^{a*h}) mod BLS_P
        on 3 real admissible divisors d in {12, 24, 48} (ALL dividing BLS_R-1 with 12|d!)
        across 48 distinct cosets/divisor (144 production periods), checking 0 collisions,
        chi2_16 uniformity, and normalized mean T(a)/p ~ 0.5.
      - Plus L=1, indep4, verify_cap=16 FAPI-1 E2E recovery on BLS12_u4 & BLS12_u-5.
    """
    # --- Tier 1: Birthday-Regime Collision-Positive Calibration (12 k=6 cyclotomic subgroups) ---
    tier1_specs = [
        (3529, 1801, 12), (3613, 613, 6), (3631, 601, 6), (3637, 1447, 6),
        (3697, 859, 6), (3709, 691, 6), (3853, 499, 6), (3931, 2473, 12),
        (3967, 619, 6), (4027, 709, 6), (4129, 487, 6), (4177, 1861, 12),
    ]
    t1_rows = []
    t1_pairs = t1_obs = 0
    t1_exp = 0.0
    for p1, r1, d1 in tier1_specs:
        assert is_prime_det64(p1) and is_prime_det64(r1)
        assert (p1 * p1 - p1 + 1) % r1 == 0 and d1 % 6 == 0 and (r1 - 1) % d1 == 0
        xi1 = 2
        while pow(xi1, (p1 - 1) // 2, p1) == 1 or pow(xi1, (p1 - 1) // 3, p1) == 1:
            xi1 += 1
        cof1 = (p1 ** 6 - 1) // r1
        g1 = None
        for s_try in range(1, 50):
            cand = _fp6_pow_mod_p([s_try, 1, 0, 0, 0, 0], cof1, xi1, p1)
            if cand != [1, 0, 0, 0, 0, 0]:
                assert _fp6_pow_mod_p(cand, r1, xi1, p1) == [1, 0, 0, 0, 0, 0]
                g1 = cand
                break
        assert g1 is not None
        tr1 = [6 % p1] + [0] * (r1 - 1)
        cur1 = g1
        for k1 in range(1, r1):
            tr1[k1] = (6 * cur1[0]) % p1
            cur1 = _fp6_mul_mod_p(cur1, g1, xi1, p1)
        assert tr1[p1 % r1] == tr1[1]
        facs1 = []
        tmp1, f1 = r1 - 1, 2
        while f1 * f1 <= tmp1:
            if tmp1 % f1 == 0:
                facs1.append(f1)
                while tmp1 % f1 == 0:
                    tmp1 //= f1
            f1 += 1
        if tmp1 > 1:
            facs1.append(tmp1)
        prim1 = 2
        while any(pow(prim1, (r1 - 1) // qf, r1) == 1 for qf in facs1):
            prim1 += 1
        n_c1 = (r1 - 1) // d1
        step1 = pow(prim1, n_c1, r1)
        H1 = [pow(step1, j, r1) for j in range(d1)]
        assert (p1 % r1) in H1
        cnt1 = {}
        for ci in range(n_c1):
            rep1 = pow(prim1, ci, r1)
            tv1 = sum(tr1[(rep1 * h) % r1] for h in H1) % p1
            cnt1[tv1] = cnt1.get(tv1, 0) + 1
        obs1 = sum(c * (c - 1) // 2 for c in cnt1.values())
        pr1 = n_c1 * (n_c1 - 1) // 2
        ex1 = pr1 / p1
        t1_pairs += pr1; t1_obs += obs1; t1_exp += ex1
        t1_rows.append({"p": p1, "r": r1, "d": d1, "n_cosets": n_c1, "obs": obs1, "exp": round(ex1, 3), "max_mult": max(cnt1.values())})
    t1_z = (t1_obs - t1_exp) / (t1_exp ** 0.5)
    t1_ratio = t1_obs / t1_exp
    assert abs(t1_z) < 3.0 and t1_obs >= 10

    # --- Tier 2a: Exhaustive all-cosets censuses on BLS12_u4 (10b p) & BLS12_u-5 (13b p) ---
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
        facs = []
        tmp = r_m1
        f = 2
        while f * f <= tmp:
            if tmp % f == 0:
                facs.append(f)
                while tmp % f == 0:
                    tmp //= f
            f += 1
        if tmp > 1:
            facs.append(tmp)
        prim = 2
        while any(pow(prim, r_m1 // qf, C.r) == 1 for qf in facs):
            prim += 1

        divs = [d for d in range(12, r_m1, 12) if r_m1 % d == 0]
        for d in divs:
            n_cosets = r_m1 // d
            if n_cosets < 2:
                continue
            step = pow(prim, n_cosets, C.r)
            H = [pow(step, j, C.r) for j in range(d)]
            vals = []
            for c_idx in range(n_cosets):
                rep = pow(prim, c_idx, C.r)
                t_val = sum(traces[(rep * h) % C.r] for h in H) % C.p
                vals.append(t_val)
            counts = {}
            for v in vals:
                counts[v] = counts.get(v, 0) + 1
            obs_coll = sum(c * (c - 1) // 2 for c in counts.values())
            n_pairs = n_cosets * (n_cosets - 1) // 2
            exp_coll = n_pairs / C.p
            tot_pairs += n_pairs
            tot_obs_coll += obs_coll
            tot_exp_coll += exp_coll
            census_rows.append({
                "curve": cname,
                "p": C.p,
                "r": C.r,
                "d": d,
                "n_cosets": n_cosets,
                "distinct_coset_pairs": n_pairs,
                "observed_collisions": obs_coll,
                "expected_uniform_1_over_p": round(exp_coll, 4),
                "max_multiplicity": max(counts.values()),
            })

    # --- Tier 2b: 34-bit BLS12_u-56 (u=-56, p=10,647,363,907, r=9,831,361, d in {12, 60, 240}) ---
    rng_cal = random.Random(seed + 77000)
    u56 = -56
    r56 = u56 ** 4 - u56 ** 2 + 1
    p56 = ((u56 - 1) ** 2 * r56) // 3 + u56
    assert is_prime_det64(p56) and is_prime_det64(r56) and p56.bit_length() == 34 and r56.bit_length() == 24
    xi56 = Fp2(1, 1, p56, -1)
    # Build order-r56 element g56 in G_T subset F_{p56^12}^* via easy + hard cyclotomic cofactor
    cof_hard56 = (p56 ** 4 - p56 ** 2 + 1) // r56
    g56 = None
    for s_try in range(2, 40):
        el = Fp12([Fp2(s_try, 1, p56, -1), Fp2(1, s_try, p56, -1)] + [Fp2(0, 0, p56, -1)] * 4, xi56)
        # Easy part: el^{(p^6 - 1)(p^2 + 1)}
        el_c = Fp12([el.c[i] if i % 2 == 0 else -el.c[i] for i in range(6)], xi56)
        t_easy = (el_c * el.inv())
        t_easy = (t_easy ** (p56 * p56)) * t_easy
        cand = t_easy ** cof_hard56
        if cand != Fp12.one(xi56):
            assert cand ** r56 == Fp12.one(xi56)
            g56 = cand
            break
    assert g56 is not None
    # Verify Frobenius trace invariance Tr(g56^{p mod r}) == Tr(g56)
    assert (12 * (g56 ** (p56 % r56)).c[0].c0) % p56 == (12 * g56.c[0].c0) % p56
    facs56 = []
    tmp56, f56 = r56 - 1, 2
    while f56 * f56 <= tmp56:
        if tmp56 % f56 == 0:
            facs56.append(f56)
            while tmp56 % f56 == 0:
                tmp56 //= f56
        f56 += 1
    if tmp56 > 1:
        facs56.append(tmp56)
    prim56 = 2
    while any(pow(prim56, (r56 - 1) // qf, r56) == 1 for qf in facs56):
        prim56 += 1

    t2_u56_rows = []
    for d56 in (12, 60, 240):
        reps56 = _frobenius_orbit_reps(d56, r56, p56, prim56)
        alpha56 = rng_cal.randrange(1, r56)
        beta56 = rng_cal.randrange(1, r56)
        cur_orbs = [g56 ** ((alpha56 * h) % r56) for h in reps56]
        step_orbs = [g56 ** ((beta56 * h) % r56) for h in reps56]
        vals56 = []
        coset_ids = set()
        n_samp56 = 100
        for i_s in range(n_samp56):
            a_i = (alpha56 + i_s * beta56) % r56
            if a_i != 0:
                coset_ids.add(pow(a_i, d56, r56))
            tv = (12 * sum(el.c[0].c0 for el in cur_orbs)) % p56
            vals56.append(tv)
            cur_orbs = [cur_orbs[m] * step_orbs[m] for m in range(len(reps56))]
        assert len(coset_ids) == n_samp56
        obs56 = len(vals56) - len(set(vals56))
        chi56 = _chi2_16_bins(vals56, p56)
        assert obs56 == 0 and chi56 < 45.0
        t2_u56_rows.append({
            "d": d56, "n_samples": n_samp56, "distinct_cosets": len(coset_ids),
            "observed_collisions": obs56, "chi2_16": round(chi56, 3),
            "mean_norm": round(sum(vals56) / (n_samp56 * p56), 4),
        })

    # --- Tier 3: Actual Production BLS12-381 (381-bit p, 255-bit r) on REAL divisors d in {12, 24, 48} ---
    C_prod = CURVES["BLS12_381"]
    g_prod = pyecc_fq12_to_tower(PyEccFQ12(list(PYECC_V8_GOLDEN_E_P0_Q0), C_prod.p), C_prod.xi)
    t3_rows = []
    for d_pr in (12, 24, 48):
        assert d_pr % 12 == 0 and (BLS_R - 1) % d_pr == 0
        reps_pr = _frobenius_orbit_reps(d_pr, BLS_R, BLS_P, 7)
        alpha_pr = rng_cal.randrange(1, BLS_R)
        beta_pr = rng_cal.randrange(1, BLS_R)
        cur_orbs = [g_prod ** ((alpha_pr * h) % BLS_R) for h in reps_pr]
        step_orbs = [g_prod ** ((beta_pr * h) % BLS_R) for h in reps_pr]
        vals_pr = []
        coset_ids_pr = set()
        n_samp_pr = 48
        for i_s in range(n_samp_pr):
            a_i = (alpha_pr + i_s * beta_pr) % BLS_R
            if a_i != 0:
                coset_ids_pr.add(pow(a_i, d_pr, BLS_R))
            tv = (12 * sum(el.c[0].c0 for el in cur_orbs)) % BLS_P
            vals_pr.append(tv)
            cur_orbs = [cur_orbs[m] * step_orbs[m] for m in range(len(reps_pr))]
        assert len(coset_ids_pr) == n_samp_pr
        obs_pr = len(vals_pr) - len(set(vals_pr))
        chi_pr = _chi2_16_bins(vals_pr, BLS_P)
        mean_pr = sum(vals_pr) / (n_samp_pr * BLS_P)
        assert obs_pr == 0 and chi_pr < 45.0 and 0.25 < mean_pr < 0.75
        t3_rows.append({
            "d": d_pr, "divides_r_minus_1": True, "n_samples": n_samp_pr,
            "distinct_cosets": len(coset_ids_pr), "observed_collisions": obs_pr,
            "chi2_16": round(chi_pr, 3), "mean_norm": round(mean_pr, 4),
        })

    rng = random.Random(seed + 9001)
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
        "calibration_scope_note": "3-tier multi-regime calibration testing the 1/p random-map baseline across birthday-regime collision-positive k=6 subgroups (Tier 1) and sparse 10b->13b->34b->381b BLS12 scaling (Tiers 2 & 3); production cap 10^30/p is 30 orders of magnitude weaker than 1/p, and empirical calibration does not prove H-GP at production scale",
        "tier1_birthday_k6_calibration": {
            "n_subgroups": len(t1_rows),
            "total_distinct_coset_pairs": t1_pairs,
            "total_observed_collisions": t1_obs,
            "total_expected_uniform_1_over_p": round(t1_exp, 3),
            "empirical_ratio_obs_over_exp": round(t1_ratio, 4),
            "z_score_vs_uniform": round(t1_z, 4),
            "rows": t1_rows,
        },
        "tier2_sparse_bls12_u4_u5": {
            "total_distinct_coset_pairs": tot_pairs,
            "total_observed_collisions": tot_obs_coll,
            "total_expected_uniform_1_over_p": round(tot_exp_coll, 4),
            "z_score_vs_uniform": round(z_score, 4),
            "per_divisor_census": census_rows,
        },
        "tier2_sparse_bls12_u56_34b": {
            "u": u56, "p": str(p56), "p_bits": p56.bit_length(),
            "r": str(r56), "r_bits": r56.bit_length(),
            "rows": t2_u56_rows,
        },
        "tier3_production_bls12_381_381b": {
            "p_bits": BLS_P.bit_length(), "r_bits": BLS_R.bit_length(),
            "admissible_divisors": [12, 24, 48],
            "rows": t3_rows,
        },
        "heuristic_H_GP_supported": bool(abs(t1_z) < 3.0 and tot_obs_coll <= max(5, int(5 * tot_exp_coll + 10))),
        "l1_e2e_recovery_ok": l1_e2e_ok,
        "l1_e2e_runs": l1_e2e_runs,
    }


def certify_headline_probability() -> dict:
    d, M, L = HEADLINE_A1_D, HEADLINE_A1_M, HEADLINE_A1_L
    lam = Fraction(d * M * M, BLS_R)
    p_gen = exact_pgen_uncond_frac(lam)
    fp_rate = Fraction(C_GP_HEURISTIC, BLS_P) + UNIV_HASH_COLL_FRAC
    exp_fp = Fraction(M * M) * fp_rate
    zero_loss = Fraction(2 * M + 2, BLS_R)
    mu_int = max(1, (2 * M) // HC_P)
    # Exact 2-associated Stirling numbers S_2(12, 1..6) by DP proving C_12 < 10,396 < 11,000 for ALL 48 stages!
    S2 = [[0] * 7 for _ in range(13)]
    S2[0][0] = 1
    for n_s in range(2, 13):
        for k_s in range(1, 7):
            S2[n_s][k_s] = k_s * S2[n_s - 1][k_s] + (n_s - 1) * S2[n_s - 2][k_s - 1]
    s2_12 = [S2[12][r_s] for r_s in range(1, 7)]
    assert s2_12 == [1, 2035, 74316, 302995, 190575, 10395]
    c12_exact_frac = sum(Fraction(S2[12][r_s], mu_int ** (6 - r_s)) for r_s in range(1, 7))
    assert c12_exact_frac < Fraction(10396, 1) < Fraction(HASH_ROUTE_C12_MOMENT, 1)
    half_delta = Fraction(HASH_ROUTE_SLACK_NUM, 2 * HASH_ROUTE_SLACK_DEN)
    ovf_dup = (4 * lam + 4 * exp_fp) / (half_delta * mu_int)
    ovf_12m = Fraction(HC_DIM * HC_P * HASH_ROUTE_C12_MOMENT, mu_int ** 6) / (half_delta ** 12)
    ovf_abort = ovf_dup + ovf_12m
    p_succ = p_gen - exp_fp - zero_loss - ovf_abort - REJECTION_CAP_LOSS_FRAC
    rej_log2_up = log2_upper_frac(REJECTION_CAP_LOSS_FRAC.numerator, REJECTION_CAP_LOSS_FRAC.denominator, prec_bits=24)
    ovf_log2_up = log2_upper_frac(ovf_abort.numerator, ovf_abort.denominator, prec_bits=24)
    assert REJECTION_CAP_LOSS_FRAC < REJECTION_CAP_LOSS_UB_FRAC
    assert UNIV_HASH_COLL_FRAC < Fraction(1, 1 << TRUNC_KEY_BITS)
    assert ovf_abort < Fraction(1, 1 << 34)
    assert p_succ >= Fraction(391, 1000)
    assert p_succ > Fraction(39, 100)
    return {
        "mode": "exploratory-v1 (L=1, indep4, Averaged Cross-List Heuristic H-GP + Exact Unconditional Carter-Wegman 2-Universal 192-bit Hash h_{s,t} + Exact 12th-Moment S_2(12,r) Hash-Routing Overflow Bound)",
        "d": str(d),
        "M": str(M),
        "L": L,
        "verify_cap": VERIFY_CAP_M3,
        "heuristic_C_gp": str(C_GP_HEURISTIC),
        "carter_wegman_hash_bits": TRUNC_KEY_BITS,
        "carter_wegman_exact_bound_lt_2_neg192": True,
        "stirling_S2_12_1to6": s2_12,
        "c12_exact_coeff_lt_10396_lt_11000": True,
        "ovf_abort_upper_bound": fmt_frac_up(ovf_abort, 12),
        "ovf_abort_log2_ub": fmt_frac_up(ovf_log2_up, 4),
        "ovf_abort_lt_2_neg34": True,
        "rejection_cap_T": REJECTION_SAMPLE_CAP_T,
        "rejection_sampler_formula": "13*(1-p/2^381)^64 + (1-(p-1)/2^381)^64 + 2*(1-(r-1)/2^255)^64 + 2*(1-r/2^255)^64",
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
    t1 = time.perf_counter(); kernel_audit = verify_kernels_md_schedules_and_budgets(seed=seed); t_s["kernel_audit"] = round(time.perf_counter() - t1, 3)

    checks = {
        "target_profile_and_divisors": bool(target_info["P0_on_curve_and_order_r"] and target_info["Q0_on_curve_and_order_r"]),
        "probability_cert_ge_0_391": bool(
            prob_cert["exceeds_0_39_threshold"]
            and prob_cert["c12_exact_coeff_lt_10396_lt_11000"]
            and prob_cert["rejection_cap_loss_lt_2_neg150"]
            and prob_cert["carter_wegman_exact_bound_lt_2_neg192"]
            and prob_cert["ovf_abort_lt_2_neg34"]
        ),
        "gaussian_period_census_and_l1_e2e": bool(gp_census["heuristic_H_GP_supported"] and gp_census["l1_e2e_recovery_ok"]),
        "crt7_proth122_arm64_sim_garner_and_conv": bool(
            crt7_info["n_primes"] == 7
            and crt7_info["proth_theorem_unconditional_primality_ok"]
            and crt7_info["all_q_lo64_eq_1"]
            and crt7_info["zero_256bit_overflow_certified"]
            and crt7_info["mont122_cios_all_ok"]
            and crt7_info["mod122_add_sub_arm64_sim_all_ok"]
            and crt7_info["barrett_506_single_shot_zero_mod_ok"]
            and crt7_info["garner_crt7_exact_full_domain_ok"]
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
            and hc_val["hc16_bpc_2swap_3pass_direct_1d_proth122_ntt_exact_ok"]
            and hc_val["hc16_hash_routing_4stages_exact_ok"]
            and hc_val["hc16_hash_routing_6word_48b_preserved_ok"]
            and hc_val["hc16_local_collision_scan_zero_boundary_shift_ok"]
            and hc_val["hc16_local_scan48_arm64_sim_127bit_and_cap16_ok"]
            and hc_val["hc16_forced_overflow_abort_ok"]
            and hc_val["hc16_spanning_tree_bcast_bsearch_reduce_ok"]
            and hc_val["carter_wegman_2univ_exact_bound_lt_2_neg192"]
            and hc_val["concrete_sampler_T64_ok"]
            and hc_val["sampler_exact_union_bound_lt_2_neg150"]
        ),
        "kernels_md_vm_executed_schedule_audit": bool(
            kernel_audit["all_kernel_budgets_consistent"]
            and kernel_audit["parsed_and_executed_schedule_count"] == 16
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
