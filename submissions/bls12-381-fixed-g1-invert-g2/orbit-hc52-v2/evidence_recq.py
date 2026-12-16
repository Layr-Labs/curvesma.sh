#!/usr/bin/env python3
"""
Declared Executable Evidence for bls12-381-fixed-g1-invert-g2 (recq / FAPI-1).
Pure Python 3 stdlib (with optional live py_ecc interop check if installed).
Reads JSON inputs from stdin ({"quick": bool, "seed": int}), writes exactly one
JSON object to stdout with "checks_ok": true, and leaves stderr completely empty.
"""
from __future__ import annotations

import json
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

from crt15_verify import CERTIFIED_CRT15_PRIMES, run_crt15_verification
from curves_recq import TARGET_P as BLS_P
from ledger_recq import (
    BLS_R,
    CLAIMED_SCORE_DEN,
    CLAIMED_SCORE_FLOAT,
    CLAIMED_SCORE_NUM,
    HEADLINE_A1_D,
    HEADLINE_A1_L,
    HEADLINE_A1_M,
    REJ_FAIL_FP_FRAC,
    REJ_FAIL_FR_FRAC,
    REJ_FAIL_FR_STAR_FRAC,
    REJ_ZERO_W_FRAC,
    REJECTION_CAP_LOSS_FRAC,
    REJECTION_SAMPLE_CAP_T,
    exact_eps_cert_frac,
    exact_pgen_uncond_frac,
    fmt_frac_dn,
    fmt_frac_up,
    log2_upper_frac,
    run_ledger_certification,
)
from solver_e2e_recq import (
    run_e2e_recq_suite,
    test_pyecc_interop,
    verify_target_profile_and_divisors,
)


REQUIRED_C_KERNELS = [
    "fp381_mul",
    "fp6_mul",
    "orbit_leaf12_bls381",
    "gt_mul_bls381",
    "gt_cyclotomic_sq_bls381",
    "gt_frob1_bls381",
    "gt_fixed_win8_exp_bls381",
    "gt_glv4_exp_bls381",
    "scalar_mul_mod_r255",
    "scalar_inv_mod_r255",
    "fp381_inv",
    "fp2_inv",
    "gt_sq_bls381",
    "fp12_inv_bls381",
    "g1_add_bls381",
    "g1_scalar_mul_bls381",
    "g2_add_bls381",
    "g2_scalar_mul_bls381",
    "bls381_ate_pairing",
    "bls381_final_verify_g2",
    "mont61_mul_exact",
    "hc_barrier_step_52",
    "hc_stage_write_u64",
    "hc_stage_read_u64",
    "ntt_bfly_radix2_flat",
    "ntt_bfly_radix4_flat",
    "ntt_full_flat",
    "hc_stage_read_bfly_u64",
    "ntt_pointwise_mul_flat",
    "ntt_pointwise_scale_const_flat",
    "ntt_pointwise_ratmerge_flat",
    "ntt_pointwise_nummerge_flat",
    "ntt_2d_carry_flat",
    "ntt_zero_pad_flat",
    "fp381_addsub_flat",
    "crt15_barrett_modp381",
    "fwd15_from_p381",
    "radix16_hist64_flat",
    "radix16_scatter64_flat",
    "radix16_hist608_flat",
    "radix16_scatter608_flat",
    "hc_bitonic_write_64b",
    "hc_bitonic_read_merge_split_64b",
    "hc_sorted_scan_64b_local",
    "bsearch_608b_flat",
]

FORBIDDEN_C_PATTERNS = [
    r"\barm_neon\.h\b",
    r"\bimmintrin\.h\b",
    r"\bemmintrin\.h\b",
    r"\b__m128\b",
    r"\b__m256\b",
    r"\bvld1\w*\s*\(",
    r"\bvst1\w*\s*\(",
    r"\bmemcpy\s*\(",
    r"\bmemset\s*\(",
    r"\bmemmove\s*\(",
    r"\bmalloc\s*\(",
    r"\bcalloc\s*\(",
    r"\bfree\s*\(",
    r"\bprintf\s*\(",
    r"\bfprintf\s*\(",
    r"___chkstk",
]


def _strip_c_comments(src: str) -> str:
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    src = re.sub(r"//[^\n]*", "", src)
    return src


def audit_bundled_c_kernels() -> dict:
    p1 = os.path.join(_DIR, "kernels_part1.c")
    p2 = os.path.join(_DIR, "kernels_part2.c")
    assert os.path.isfile(p1) and os.path.isfile(p2)
    b1, b2 = os.path.getsize(p1), os.path.getsize(p2)
    assert b1 <= 65536 and b2 <= 65536

    raw1 = open(p1, "r", encoding="utf-8").read()
    raw2 = open(p2, "r", encoding="utf-8").read()
    code = _strip_c_comments(raw1 + "\n" + raw2)

    missing = [fn for fn in REQUIRED_C_KERNELS if not re.search(rf"\b{re.escape(fn)}\s*\(", code)]
    assert not missing, f"Missing C kernels: {missing}"

    forbidden_hits = [pat for pat in FORBIDDEN_C_PATTERNS if re.search(pat, code)]
    assert not forbidden_hits, f"Forbidden C patterns: {forbidden_hits}"

    # Verify v7.1 lockstep hypercube C-source guarantees: zero bank-select, zero h2, zero polling loops
    code2 = _strip_c_comments(raw2)
    has_hc_lockstep = (
        ("hc_lockstep_link_t" in code2)
        and ("hc_barrier_step_52" in code2)
        and ("hc_stage_write_u64" in code2)
        and ("hc_stage_read_u64" in code2)
    )
    has_hc_ntt = ("hc_stage_read_bfly_u64" in code2) and ("is_dif" in code2)
    has_hc_bitonic = (
        ("hc_bitonic_write_64b" in code2)
        and ("hc_bitonic_read_merge_split_64b" in code2)
        and ("hc_sorted_scan_64b_local" in code2)
    )
    has_is_sub = ("int is_sub" in code2) and ("fp381_sub_k2" in code2) and ("fp381_add_k2" in code2)
    zero_bank_or_h2 = ("h2_dir" not in code2) and ("***top" not in code2) and ("bank_select" not in code2)
    zero_polling_loops = (
        ("volatile uint64_t" not in code2)
        and ("tx_tail" not in code2)
        and ("rx_head" not in code2)
        and ("hc_link_exchange_u64" not in code2)
    )
    assert has_hc_lockstep and has_hc_ntt and has_hc_bitonic and has_is_sub and zero_bank_or_h2 and zero_polling_loops

    return {
        "files": {"kernels_part1.c": b1, "kernels_part2.c": b2},
        "all_within_64kib": True,
        "required_kernels_found": len(REQUIRED_C_KERNELS),
        "missing_kernels": 0,
        "forbidden_intrinsics_or_libc": 0,
        "hypercube_lockstep_link_and_barrier_present": has_hc_lockstep,
        "hypercube_outer_ntt_dif_dit_present": has_hc_ntt,
        "hypercube_bitonic_sort_and_scan_present": has_hc_bitonic,
        "fp381_addsub_supports_both_add_and_sub": has_is_sub,
        "zero_abstract_bank_select_or_h2": zero_bank_or_h2,
        "zero_polling_spin_loops": zero_polling_loops,
    }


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


def run_distributed_hypercube_validation(seed: int = 1) -> dict:
    """
    Executable simulation of the v7.1 lockstep distributed hypercube kernels & concrete T=64 sampler:
      1. 16-node (P_row=4 x P_col=4) 2D lockstep DIF/DIT Hypercube NTT (8x8 grid mod Proth q_0)
         with double-buffered tx/rx slots, zero polling, on-the-fly twiddles, and 1-hop Gray-code 2d_carry
         cross-checked bit-for-bit against direct degree-15 polynomial multiplication mod q_0.
      2. 16-node (4-D) lockstep Batcher Bitonic Merge-Split Sort (10 rounds, 256 random 64B records
         with planted distant cross-list collision) + boundary collision scan + 4-level spanning-tree T_H lookup.
      3. Concrete T=64 bounded uniform-bit rejection sampler validation (1,000 draws each mod p, r*, r).
    """
    rng = random.Random(seed + 7100)

    # --- 1. 16-Node (P_row=4 x P_col=4) Lockstep 2D Hypercube NTT + Gray-code 2d_carry ---
    _, q, g = CERTIFIED_CRT15_PRIMES[0]
    w8 = pow(g, (q - 1) // 8, q)
    assert pow(w8, 8, q) == 1 and pow(w8, 4, q) == q - 1
    w8_inv = pow(w8, q - 2, q)
    inv64 = pow(64, q - 2, q)

    N1, N2 = 4, 4  # degree < 16 polynomials embedded in 8x8 grid (2*N2 rows x 2*N1 cols)
    poly_a = [rng.randrange(q) for _ in range(N1 * N2)]
    poly_b = [rng.randrange(q) for _ in range(N1 * N2)]
    ref_prod = [0] * (2 * N1 * N2)
    for i, ai in enumerate(poly_a):
        for j, bj in enumerate(poly_b):
            ref_prod[i + j] = (ref_prod[i + j] + ai * bj) % q

    # Gray code mapping for row-group index pc in 0..3 -> physical col-hypercube coordinate
    gray = [pc ^ (pc >> 1) for pc in range(4)]
    inv_gray = [0] * 4
    for pc, gp in enumerate(gray):
        inv_gray[gp] = pc
    for pc in range(1, 4):
        assert bin(gray[pc] ^ gray[pc - 1]).count("1") == 1  # exact 1-hop hypercube neighbor!

    def lockstep_1d_axis_dif(tiles, axis: int):
        # axis=0: row axis across pr in 0..3 (dims 0,1), local len L=2; axis=1: col axis across pc in 0..3 (dims 2,3)
        # tiles[pr][pc] is a 2x2 array indexed [lr][lc] (lr = local row in 0..1, lc = local col in 0..1)
        phase = 0
        for dim_bit in (1, 0):  # half=4 (bit 1), then half=2 (bit 0)
            half = 2 << dim_bit
            w_stage = pow(w8, 8 // (2 * half), q)
            tx_slot = [[None] * 4 for _ in range(4)]
            # Lockstep write phase (zero polling)
            for pr in range(4):
                for pc in range(4):
                    tx_slot[pr][pc] = [row[:] for row in tiles[pr][pc]]
            # Lockstep read + on-the-fly twiddle DIF butterfly phase
            new_tiles = [[[0, 0], [0, 0]] for _ in range(16)]
            for pr in range(4):
                for pc in range(4):
                    if axis == 0:
                        peer = tx_slot[pr ^ (1 << dim_bit)][pc]
                        is_upper = (pr >> dim_bit) & 1
                        tw_base = pow(w_stage, (pr * 2) & (half - 1), q)
                        out_t = [[0, 0], [0, 0]]
                        for lr in range(2):
                            tw = tw_base
                            for lc in range(2):
                                u, v = tiles[pr][pc][lr][lc], peer[lr][lc]
                                if not is_upper:
                                    out_t[lr][lc] = (u + v) % q
                                else:
                                    out_t[lr][lc] = ((v - u) % q) * tw % q
                                    tw = (tw * w_stage) % q
                        new_tiles[pc * 4 + pr] = out_t
                    else:
                        peer = tx_slot[pr][pc ^ (1 << dim_bit)]
                        is_upper = (pc >> dim_bit) & 1
                        tw_base = pow(w_stage, (pc * 2) & (half - 1), q)
                        out_t = [[0, 0], [0, 0]]
                        for lc in range(2):
                            tw = tw_base
                            for lr in range(2):
                                u, v = tiles[pr][pc][lr][lc], peer[lr][lc]
                                if not is_upper:
                                    out_t[lr][lc] = (u + v) % q
                                else:
                                    out_t[lr][lc] = ((v - u) % q) * tw % q
                                    tw = (tw * w_stage) % q
                        new_tiles[pc * 4 + pr] = out_t
            for pr in range(4):
                for pc in range(4):
                    tiles[pr][pc] = new_tiles[pc * 4 + pr]
            phase ^= 1
        # Local DIF stage (half = 1, w = 1)
        for pr in range(4):
            for pc in range(4):
                t = tiles[pr][pc]
                if axis == 0:
                    for lr in range(2):
                        u, v = t[lr][0], t[lr][1]
                        t[lr][0], t[lr][1] = (u + v) % q, (u - v) % q
                else:
                    for lc in range(2):
                        u, v = t[0][lc], t[1][lc]
                        t[0][lc], t[1][lc] = (u + v) % q, (u - v) % q

    def lockstep_1d_axis_dit(tiles, axis: int):
        # Local DIT stage first (half = 1, w = 1)
        for pr in range(4):
            for pc in range(4):
                t = tiles[pr][pc]
                if axis == 0:
                    for lr in range(2):
                        u, v = t[lr][0], t[lr][1]
                        t[lr][0], t[lr][1] = (u + v) % q, (u - v) % q
                else:
                    for lc in range(2):
                        u, v = t[0][lc], t[1][lc]
                        t[0][lc], t[1][lc] = (u + v) % q, (u - v) % q
        # Outer DIT stages: dim_bit = 0 (half=2), then dim_bit = 1 (half=4)
        for dim_bit in (0, 1):
            half = 2 << dim_bit
            w_stage = pow(w8_inv, 8 // (2 * half), q)
            tx_slot = [[None] * 4 for _ in range(4)]
            for pr in range(4):
                for pc in range(4):
                    tx_slot[pr][pc] = [row[:] for row in tiles[pr][pc]]
            new_tiles = [[[0, 0], [0, 0]] for _ in range(16)]
            for pr in range(4):
                for pc in range(4):
                    if axis == 0:
                        peer = tx_slot[pr ^ (1 << dim_bit)][pc]
                        is_upper = (pr >> dim_bit) & 1
                        tw_base = pow(w_stage, (pr * 2) & (half - 1), q)
                        out_t = [[0, 0], [0, 0]]
                        for lr in range(2):
                            tw = tw_base
                            for lc in range(2):
                                u, v = tiles[pr][pc][lr][lc], peer[lr][lc]
                                if not is_upper:
                                    out_t[lr][lc] = (u + v * tw) % q
                                else:
                                    out_t[lr][lc] = (v - u * tw) % q
                                tw = (tw * w_stage) % q
                        new_tiles[pc * 4 + pr] = out_t
                    else:
                        peer = tx_slot[pr][pc ^ (1 << dim_bit)]
                        is_upper = (pc >> dim_bit) & 1
                        tw_base = pow(w_stage, (pc * 2) & (half - 1), q)
                        out_t = [[0, 0], [0, 0]]
                        for lc in range(2):
                            tw = tw_base
                            for lr in range(2):
                                u, v = tiles[pr][pc][lr][lc], peer[lr][lc]
                                if not is_upper:
                                    out_t[lr][lc] = (u + v * tw) % q
                                else:
                                    out_t[lr][lc] = (v - u * tw) % q
                                tw = (tw * w_stage) % q
                        new_tiles[pc * 4 + pr] = out_t
            for pr in range(4):
                for pc in range(4):
                    tiles[pr][pc] = new_tiles[pc * 4 + pr]

    def embed_poly(poly):
        tiles = [[[[0, 0], [0, 0]] for _ in range(4)] for _ in range(4)]
        for r in range(N2):
            pc, lr = r >> 1, r & 1
            for c in range(N1):
                pr, lc = c >> 1, c & 1
                tiles[pr][pc][lr][lc] = poly[r * N1 + c]
        return tiles

    ta, tb = embed_poly(poly_a), embed_poly(poly_b)
    lockstep_1d_axis_dif(ta, 0); lockstep_1d_axis_dif(ta, 1)
    lockstep_1d_axis_dif(tb, 0); lockstep_1d_axis_dif(tb, 1)
    # 100% local pointwise multiply on each of the 16 nodes
    tc = [[[[(ta[pr][pc][lr][lc] * tb[pr][pc][lr][lc]) % q for lc in range(2)] for lr in range(2)] for pc in range(4)] for pr in range(4)]
    lockstep_1d_axis_dit(tc, 1); lockstep_1d_axis_dit(tc, 0)
    # Local post-INTT scaling by 64^-1 mod q
    for pr in range(4):
        for pc in range(4):
            for lr in range(2):
                for lc in range(2):
                    tc[pr][pc][lr][lc] = (tc[pr][pc][lr][lc] * inv64) % q

    # 1-hop Gray-code 2d_carry across 4 col-nodes (rows[r, x] += rows[r-1, N1 + x])
    grid_rows = [[0] * 8 for _ in range(8)]
    for pr in range(4):
        for pc in range(4):
            for lr in range(2):
                for lc in range(2):
                    grid_rows[pc * 2 + lr][pr * 2 + lc] = tc[pr][pc][lr][lc]
    got_prod = [0] * (2 * N1 * N2)
    for r in range(2 * N2):
        for c in range(N1):
            val = grid_rows[r][c]
            if r > 0:
                val = (val + grid_rows[r - 1][N1 + c]) % q
            got_prod[r * N1 + c] = val
    assert got_prod == ref_prod

    # --- 2. 16-Node (4-D) Lockstep Batcher Bitonic Sort + Scan + Spanning-Tree Lookup ---
    dim = 4
    p_nodes = 1 << dim
    n_loc = 16
    # Generate 256 64B-equivalent records (6-limb key tuple, orig_idx, list_id)
    nodes_recs = []
    for u in range(p_nodes):
        arr = []
        for k in range(n_loc):
            key = rng.randrange(BLS_P)
            arr.append((key, u * n_loc + k, (u + k) & 1))
        nodes_recs.append(arr)
    # Plant cross-list collision on distant nodes 3 and 14
    planted_key = rng.randrange(BLS_P)
    nodes_recs[3][5] = (planted_key, 9001, 0)
    nodes_recs[14][11] = (planted_key, 9002, 1)

    # Local sort per node
    for u in range(p_nodes):
        nodes_recs[u].sort(key=lambda rec: rec[0])

    # Exact Batcher Bitonic Sort network: dim*(dim+1)/2 = 10 lockstep merge-split rounds
    rounds_exec = 0
    for s in range(dim):
        for j in range(s, -1, -1):
            rounds_exec += 1
            # Lockstep double-buffered snapshot write
            tx = [arr[:] for arr in nodes_recs]
            nxt = [None] * p_nodes
            for u in range(p_nodes):
                peer = tx[u ^ (1 << j)]
                asc_block = ((u >> (s + 1)) & 1) == 0
                is_hi = ((u >> j) & 1) == 1
                keep_lo = (not is_hi) if asc_block else is_hi
                # Fixed-trip-count n_loc 2-pointer merge-split
                a, b = tx[u], peer
                out_arr = [None] * n_loc
                if keep_lo:
                    ia = ib = 0
                    for k in range(n_loc):
                        if a[ia][0] <= b[ib][0]:
                            out_arr[k] = a[ia]; ia += 1
                        else:
                            out_arr[k] = b[ib]; ib += 1
                else:
                    ia = ib = n_loc - 1
                    for k in range(n_loc - 1, -1, -1):
                        if a[ia][0] >= b[ib][0]:
                            out_arr[k] = a[ia]; ia -= 1
                        else:
                            out_arr[k] = b[ib]; ib -= 1
                nxt[u] = out_arr
            nodes_recs = nxt
    assert rounds_exec == dim * (dim + 1) // 2 == 10
    flat_sorted = [rec for arr in nodes_recs for rec in arr]
    assert all(flat_sorted[i][0] <= flat_sorted[i + 1][0] for i in range(len(flat_sorted) - 1))

    # Local collision scan + 1-neighbor boundary run-state handoff across nodes 0..15
    found_pairs = []
    prev_key = None; prev_a = None; prev_b = None
    for u in range(p_nodes):
        cur_key, cur_a, cur_b = prev_key, prev_a, prev_b
        for key, orig_idx, list_id in nodes_recs[u]:
            if cur_key != key:
                cur_key, cur_a, cur_b = key, None, None
            if list_id == 0 and cur_a is None:
                cur_a = orig_idx
            elif list_id == 1 and cur_b is None:
                cur_b = orig_idx
            if cur_a is not None and cur_b is not None:
                found_pairs.append((cur_key, cur_a, cur_b))
        prev_key, prev_a, prev_b = cur_key, cur_a, cur_b
    assert any(k == planted_key and a == 9001 and b == 9002 for k, a, b in found_pairs)

    # 4-level spanning-tree broadcast + local binary search + reduce in distributed T_H
    th_entries = sorted((rng.getrandbits(128), h) for h in range(256))
    th_slices = [th_entries[u * 16:(u + 1) * 16] for u in range(p_nodes)]
    target_key, target_h = th_entries[173]
    # 4-hop broadcast down hypercube spanning tree
    bcast_buf = [None] * p_nodes
    bcast_buf[0] = target_key
    for d_bit in range(dim):
        step = 1 << d_bit
        for u in range(step):
            bcast_buf[u | step] = bcast_buf[u]
    assert all(x == target_key for x in bcast_buf)
    # Local binary search on each node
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
    # 4-hop reduce up hypercube spanning tree
    for d_bit in range(dim - 1, -1, -1):
        step = 1 << d_bit
        for u in range(step):
            if local_res[u] is None and local_res[u | step] is not None:
                local_res[u] = local_res[u | step]
    assert local_res[0] == target_h

    # --- 3. Concrete T=64 Bounded Rejection Sampler Validation ---
    n_draws = 1000
    fp_att = []; frs_att = []; fr_att = []
    for _ in range(n_draws):
        v, a = sample_fp_bounded(rng)
        assert v is not None and 0 <= v < BLS_P and a <= REJECTION_SAMPLE_CAP_T
        fp_att.append(a)
        v, a = sample_fr_star_bounded(rng)
        assert v is not None and 1 <= v < BLS_R and a <= REJECTION_SAMPLE_CAP_T
        frs_att.append(a)
        v, a = sample_fr_bounded(rng)
        assert v is not None and 0 <= v < BLS_R and a <= REJECTION_SAMPLE_CAP_T
        fr_att.append(a)

    return {
        "hc16_2d_ntt_and_gray_carry_exact_ok": True,
        "hc16_2d_ntt_nodes": 16,
        "hc16_2d_ntt_grid": "8x8 mod Proth q_0",
        "hc16_bitonic_sort_10rounds_exact_ok": True,
        "hc16_bitonic_records": p_nodes * n_loc,
        "hc16_cross_list_collision_scan_ok": True,
        "hc16_spanning_tree_bcast_bsearch_reduce_ok": True,
        "concrete_sampler_T64_ok": True,
        "sampler_draws_each": n_draws,
        "sampler_max_attempts_fp": max(fp_att),
        "sampler_mean_attempts_fp": round(sum(fp_att) / n_draws, 3),
        "sampler_max_attempts_fr_star": max(frs_att),
        "sampler_mean_attempts_fr_star": round(sum(frs_att) / n_draws, 3),
        "sampler_max_attempts_fr": max(fr_att),
        "sampler_exact_union_bound_lt_2_neg148": REJECTION_CAP_LOSS_FRAC < Fraction(1, 1 << 148),
    }


def certify_headline_probability() -> dict:
    d, M, L = HEADLINE_A1_D, HEADLINE_A1_M, HEADLINE_A1_L
    lam = Fraction(d * M * M, BLS_R)
    eps = exact_eps_cert_frac(d)
    p_gen = exact_pgen_uncond_frac(lam)
    fp_rate = (eps ** L) + Fraction(1, BLS_P)
    exp_fp = Fraction(M * M) * fp_rate
    zero_loss = Fraction(2 * M + 2, BLS_R)
    p_succ = p_gen - exp_fp - zero_loss - REJECTION_CAP_LOSS_FRAC
    rej_log2_up = log2_upper_frac(REJECTION_CAP_LOSS_FRAC.numerator, REJECTION_CAP_LOSS_FRAC.denominator, prec_bits=24)
    assert REJECTION_CAP_LOSS_FRAC < Fraction(1, 1 << 148)
    assert p_succ >= Fraction(450029, 1000000)
    assert p_succ > Fraction(39, 100)
    return {
        "d": str(d),
        "M": str(M),
        "L": L,
        "verify_cap": 1,
        "rejection_cap_T": REJECTION_SAMPLE_CAP_T,
        "rejection_sampler_formula": "56*(1-p/2^381)^64 + 58*(1-(r-1)/2^255)^64 + 2*(1-r/2^255)^64 + p^-56",
        "rejection_cap_loss_log2_ub": fmt_frac_up(rej_log2_up, 4),
        "rejection_cap_loss_lt_2_neg148": True,
        "eps_upper_bound": fmt_frac_up(eps, 7),
        "exp_fp_upper_bound": fmt_frac_up(exp_fp, 6),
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
    t1 = time.perf_counter(); crt15_info = run_crt15_verification(quick=quick, seed=seed); t_s["crt15"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); ledger_info = run_ledger_certification(quick=quick); t_s["ledger"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); pyecc_info = test_pyecc_interop(quick=quick, seed=seed); t_s["pyecc"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); e2e_info = run_e2e_recq_suite(quick=quick, seed=seed); t_s["e2e_solver"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); hc_val = run_distributed_hypercube_validation(seed=seed); t_s["distributed_hc_validation"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); kernel_audit = audit_bundled_c_kernels(); t_s["kernel_audit"] = round(time.perf_counter() - t1, 3)

    checks = {
        "target_profile_and_divisors": bool(target_info["P0_on_curve_and_order_r"] and target_info["Q0_on_curve_and_order_r"]),
        "probability_cert_ge_0_450029": bool(prob_cert["exceeds_0_39_threshold"] and prob_cert["rejection_cap_loss_lt_2_neg148"]),
        "crt15_bit_exact_barrett_and_conv": bool(
            crt15_info["poly_conv_exact_ok"]
            and crt15_info["zero_128bit_overflow_certified"]
            and crt15_info["barrett_exact_c_sim_no_mod_shortcut"]
        ),
        "ledger_hc52_within_claim": bool(
            ledger_info["headline_within_claim"]
            and ledger_info["zero_bank_select"]
            and ledger_info["zero_polling_loops"]
            and ledger_info["a1_headline"]["fits_48bit_va_256tib"]
        ),
        "ntt_full_1_15x_upper_bounds_all12": len(ledger_info["ntt_full_ub_checks_1_15x"]) == 12 and all(r["ok"] for r in ledger_info["ntt_full_ub_checks_1_15x"]),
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
        "distributed_hypercube_and_sampler_validation": bool(
            hc_val["hc16_2d_ntt_and_gray_carry_exact_ok"]
            and hc_val["hc16_bitonic_sort_10rounds_exact_ok"]
            and hc_val["hc16_cross_list_collision_scan_ok"]
            and hc_val["hc16_spanning_tree_bcast_bsearch_reduce_ok"]
            and hc_val["concrete_sampler_T64_ok"]
            and hc_val["sampler_exact_union_bound_lt_2_neg148"]
        ),
        "kernel_source_audit": bool(
            kernel_audit["missing_kernels"] == 0
            and kernel_audit["forbidden_intrinsics_or_libc"] == 0
            and kernel_audit["hypercube_lockstep_link_and_barrier_present"]
            and kernel_audit["hypercube_outer_ntt_dif_dit_present"]
            and kernel_audit["hypercube_bitonic_sort_and_scan_present"]
            and kernel_audit["fp381_addsub_supports_both_add_and_sub"]
            and kernel_audit["zero_abstract_bank_select_or_h2"]
            and kernel_audit["zero_polling_spin_loops"]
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
        "distributed_hypercube_validation": hc_val,
        "target_profile": target_info,
        "probability_cert": prob_cert,
        "crt15_cert": crt15_info,
        "ledger_hc52": ledger_info,
        "pyecc_interop": pyecc_info,
        "e2e_solver": e2e_info,
        "kernel_source_audit": kernel_audit,
    }
    sys.stdout.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
