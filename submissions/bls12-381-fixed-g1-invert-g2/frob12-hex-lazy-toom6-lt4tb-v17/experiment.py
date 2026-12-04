#!/usr/bin/env python3
"""
Standalone stdlib-only verification experiment for:
  BLS12-381 Fixed-G1 Pairing Inversion (G2 Recovery) in < 4 TB RAM via
  Frobenius-12 Eisenstein-Hexagonal Lazy Toom-6 DP Pollard Rho (v17).
Scope: static CFG bounds for 7 ARMv8.0-A kernels, NZCV emulation, BLS12-381 walks,
ideal-orbit key law, Q*/L=2/M_good/timeout ledger, real BLS12-381 DP diagnostics,
4-scale real F_{q^12}^* walk censuses and the per-scale H1(b) c_rho audit.
"""
import importlib.util
import json
import math
import random
import shutil
import subprocess
import sys
sys.dont_write_bytecode = True
import tempfile
import time
from decimal import Decimal, getcontext
from pathlib import Path

base = Path("/snapshot/files")
if not (base / "kernels.py").is_file():
    base = Path(__file__).resolve().parent
if str(base) not in sys.path:
    sys.path.insert(0, str(base))

def _load_mod(name, path):
    sp = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(sp)
    sys.modules[name] = mod
    sp.loader.exec_module(mod)
    return mod

K = _load_mod("kernels", base / "kernels.py")
BM = _load_mod("bls12_math", base / "bls12_math.py")
FQ = _load_mod("fq12_census", base / "fq12_census.py")

TIER_BITS = (4, 6, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35)
fast_bls12_min_key = BM.make_fast_bls12_min_key(K)
wl, store_gt, load_gt, pack_hex_luts_to_mem = BM.make_mem_helpers(K)

def verify_kernels_and_real_bls12(seed):
    rng = random.Random(seed)
    g0 = None
    for idx, (P_g1, exp_hex) in enumerate(BM.PY_ECC_VECTORS):
        z_calc = BM.bls12_381_pairing(K, P_g1, BM.Q0_G2)
        assert BM.fp12_tower_to_flat_hex(K, z_calc) == exp_hex
        if idx == 0: g0 = z_calc
    k_b = rng.randrange(2, 500)
    assert BM.bls12_381_pairing(K, BM.PY_ECC_VECTORS[0][0], BM.g2_mul(K, BM.Q0_G2, k_b)) == K.fp12_pow(g0, k_b)
    # Exact Eisenstein identities & fast_bls12_min_key == K.ref_min_key on real G_T elements
    M_t = K.fp12_pow(g0, rng.randrange(1, K.R_ORD))
    assert fast_bls12_min_key(M_t) == K.ref_min_key(M_t)
    fp = [M_t]
    for _ in range(11): fp.append(K.fp12_frob(fp[-1]))
    for j in range(12):
        assert K.fp12_mul(fp[j], fp[(j + 6) % 12]) == K.fp12_one()
        assert K.fp12_mul(fp[j], fp[(j + 4) % 12]) == fp[(j + 2) % 12]

    root_p  = K.build_root_key_kernel()
    lazy_p  = K.build_lazy_step_kernel()
    flush_p = K.build_flush_toom6_kernel()
    sqr_p   = K.build_cyclotomic_sqr_kernel()
    glue_p  = K.build_hex_step_glue_kernel(R=3, d_max=13)
    exp_p   = K.build_exp_update_kernel()
    conj_p  = K.build_fp12_conj_kernel()
    all_progs = [root_p, lazy_p, flush_p, sqr_p, glue_p, exp_p, conj_p]
    for prog in all_progs:
        for op, args in prog.ops:
            for a in args:
                if isinstance(a, str) and not a.startswith("L_") and a not in ("EQ", "NE", "HS", "CS", "LO", "CC", "HI", "LS"):
                    assert a in K.LEGAL_REGS
    cfg_bounds = BM.verify_all_7_kernels_cfg_bounds(root_p, lazy_p, flush_p, sqr_p, glue_p, exp_p, conj_p)

    clang_path = shutil.which("clang")
    clang_info = {"clang_available_in_container": bool(clang_path)}
    if clang_path:
        with tempfile.TemporaryDirectory() as td:
            compiled = 0
            for prog in all_progs:
                sf = Path(td) / f"{prog.name}.s"; of = Path(td) / f"{prog.name}.o"
                sf.write_text(prog.to_gas())
                res = subprocess.run([clang_path, "-O3", "-arch", "arm64", "-mgeneral-regs-only",
                                      "-Wall", "-Wextra", "-Werror", "-c", str(sf), "-o", str(of)],
                                     capture_output=True, text=True)
                if res.returncode == 0: compiled += 1
            clang_info["clang_compiled_kernels"] = compiled

    mem = {}
    consts_ptr = 0x10000; y_slots = (0x20000, 0x20400); y_conj_tmp = 0x20800
    base_slots = (0x21000, 0x21800); entry_ptr = 0x22000; pi_tbl_ptr = 0x23000
    yout_ptr = 0x25000; key_ptr = 0x26000; state_ptr = 0x30000; tbl_ptr = 0x40000
    ab_slots = (0x50000, 0x50080); mtbl_ptr = 0x51000
    y_ptr = y_slots[0]; base_ptr = base_slots[0]; ab_ptr = ab_slots[0]
    K.init_consts_mem(mem, consts_ptr)

    counts = {"root": [], "lazy": [], "flush": [], "sqr": [], "conj": []}
    for _ in range(4):
        y = K.fp12_pow(g0, rng.randrange(1, K.R_ORD))
        Pi = K.fp12_pow(g0, rng.randrange(1, K.R_ORD))
        store_gt(mem, y_ptr, y)
        _, rs = K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
        counts["root"].append(rs)
        assert (K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]), mem[key_ptr + 48]) == K.ref_min_key(y)
        for ii, v in enumerate(K.pack_lazy_entry(Pi)):
            wl(mem, entry_ptr + 96*ii, v[0], 6); wl(mem, entry_ptr + 96*ii + 48, v[1], 6)
        _, ls = K.emulate(lazy_p, {"x0": base_ptr, "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
        counts["lazy"].append(ls)
        assert (K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]), mem[key_ptr + 48]) == K.ref_min_key(K.fp12_mul(y, Pi))
        for jj, (b0, b1, bs) in enumerate(K.pack_flush_entry(Pi)):
            wl(mem, pi_tbl_ptr + 144*jj, b0, 6); wl(mem, pi_tbl_ptr + 144*jj + 48, b1, 6); wl(mem, pi_tbl_ptr + 144*jj + 96, bs, 6)
        _, fs = K.emulate(flush_p, {"x0": y_ptr, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": yout_ptr}, mem)
        counts["flush"].append(fs); assert load_gt(mem, yout_ptr) == K.fp12_mul(y, Pi)
        _, ss = K.emulate(sqr_p, {"x0": y_ptr, "x1": consts_ptr, "x2": yout_ptr}, mem)
        counts["sqr"].append(ss); assert load_gt(mem, yout_ptr) == K.fp12_mul(y, y)
        _, cs = K.emulate(conj_p, {"x0": y_ptr, "x1": consts_ptr, "x2": yout_ptr}, mem)
        counts["conj"].append(cs); assert load_gt(mem, yout_ptr) == K.fp12_conj(y)

    # Early (first CBZ: 2,673 Ir) and late (final B.LO: 2,760 / 3,713 Ir) slow_min triggers
    store_gt(mem, y_ptr, K.fp12_one())
    _, rs_early_tie = K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    assert K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) == 0 and rs_early_tie == 2673
    def _6k(c1v):
        cur = [(1, 0), c1v, (0, 0), (0, 0), (0, 0), (0, 0)]; ks = {}
        for jj in range(12):
            ks[jj] = (4 * (K.U_BLS + 1) * K.fp2_mul(K.THETA_H90, cur[1])[0]) % K.P
            cur = K.fp12_frob(cur)
        return [ks[jj] for jj in (6, 2, 4, 7, 3, 5)]
    v0k, v1k = _6k((1, 0)), _6k((0, 1))
    detk = (v0k[0]*v1k[3] - v1k[0]*v0k[3]) % K.P; inv_dk = pow(detk, K.P - 2, K.P); tk = 10 << 320
    y_late = [(1, 0), ((tk * (v1k[3] - v1k[0]) * inv_dk) % K.P, (tk * (v0k[0] - v0k[3]) * inv_dk) % K.P),
              (0, 0), (0, 0), (0, 0), (0, 0)]
    store_gt(mem, y_ptr, y_late)
    _, rs_late_tie = K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    assert (K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]), mem[key_ptr + 48]) == K.ref_min_key(y_late)
    assert rs_late_tie == cfg_bounds["root_full_cfg_max"] == 2760
    for ii, v in enumerate(K.pack_lazy_entry(K.fp12_one())):
        wl(mem, entry_ptr + 96*ii, v[0], 6); wl(mem, entry_ptr + 96*ii + 48, v[1], 6)
    _, ls_late_tie = K.emulate(lazy_p, {"x0": base_ptr, "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    assert (K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]), mem[key_ptr + 48]) == K.ref_min_key(y_late)
    assert ls_late_tie == cfg_bounds["lazy_full_cfg_max"] == 3713

    # Four instruction-level negative-control mutants
    mutants_failed = 0
    y_m = K.fp12_pow(g0, rng.randrange(1, K.R_ORD)); Pi_m = K.fp12_pow(g0, rng.randrange(1, K.R_ORD))
    store_gt(mem, y_ptr, y_m); K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    for ii, v in enumerate(K.pack_lazy_entry(Pi_m)):
        wl(mem, entry_ptr + 96*ii, v[0], 6); wl(mem, entry_ptr + 96*ii + 48, v[1], 6)
    m1 = K.build_lazy_step_kernel(); rep = 0
    for i, (op, args) in enumerate(m1.ops):
        if op == "ADCS":
            m1.ops[i] = ("ADD", args); rep += 1
            if rep == 12: break
    K.emulate(m1, {"x0": base_ptr, "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    if K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) != K.ref_min_key(K.fp12_mul(y_m, Pi_m))[0]: mutants_failed += 1
    mem[consts_ptr + 208] ^= 1
    K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    if K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) != K.ref_min_key(y_m)[0]: mutants_failed += 1
    mem[consts_ptr + 208] ^= 1
    for jj, (b0, b1, bs) in enumerate(K.pack_flush_entry(Pi_m)):
        wl(mem, pi_tbl_ptr + 144*jj, b0, 6); wl(mem, pi_tbl_ptr + 144*jj + 48, b1, 6); wl(mem, pi_tbl_ptr + 144*jj + 96, bs, 6)
    m3 = K.build_flush_toom6_kernel(); rep = 0
    for i, (op, args) in enumerate(m3.ops):
        if op == "ADCS":
            m3.ops[i] = ("ADD", args); rep += 1
            if rep == 12: break
    K.emulate(m3, {"x0": y_ptr, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": yout_ptr}, mem)
    if load_gt(mem, yout_ptr) != K.fp12_mul(y_m, Pi_m): mutants_failed += 1
    m4 = K.build_cyclotomic_sqr_kernel(); rep = 0
    for i, (op, args) in enumerate(m4.ops):
        if op == "ADCS":
            m4.ops[i] = ("ADD", args); rep += 1
            if rep == 12: break
    K.emulate(m4, {"x0": y_ptr, "x1": consts_ptr, "x2": yout_ptr}, mem)
    if load_gt(mem, yout_ptr) != K.fp12_mul(y_m, y_m): mutants_failed += 1
    assert mutants_failed == 4

    # Global bijection across shells L=1..4 + DFS spanning tree + norm-13 materialization
    hex_tbl, W, Pref, FirstOff, shell_byte_off = pack_hex_luts_to_mem(mem, tbl_ptr)
    dfs_counts = [0] * 5; seen_global_offs = set()
    def dfs(h, vec, norm, seen_nz):
        if h == 6:
            if norm > 0:
                Lt, fl, rk = K.py_hex_rank(vec, W, Pref, FirstOff)
                goff = shell_byte_off[Lt] + rk * 672
                assert Lt == norm and fl == 0 and goff not in seen_global_offs
                seen_global_offs.add(goff); dfs_counts[norm] += 1
            return
        dfs(h + 1, vec + [(0, 0)], norm, seen_nz)
        q_st = [((0, 0), 0)]
        while q_st:
            (ca, cb), ck = q_st.pop()
            if ck > 0: dfs(h + 1, vec + [(ca, cb)], norm + ck, True)
            if norm + ck < 4:
                for (na, nb), _ in K.hex_tree_children(ca, cb, half_only=(not seen_nz and ck == 0)):
                    q_st.append(((na, nb), ck + 1))
    dfs(0, [], 0, False)
    for L in range(1, 5): assert dfs_counts[L] == W[6][L] // 2
    dfs_total = sum(dfs_counts[1:5])
    assert len(seen_global_offs) == dfs_total and max(seen_global_offs) == (dfs_total - 1) * 672

    mat_checked = 0
    for vec in ([[12,0],[0,0],[0,0],[0,0],[0,0],[0,0]], [[2,0],[0,2],[-2,2],[-2,0],[0,-2],[2,-2]], [[1,0]]*6, [[1,0]]*5+[[2,0]]):
        u13, w13, ev = K.decompose_to_norm13(vec, 13)
        assert sum(K.hex_norm(a, b) for a, b in u13) == 13 and sum(K.hex_norm(a, b) for a, b in w13) == 13
        mat_checked += 1
    for _ in range(3000):
        Lt = rng.randint(1, 12); vec = [[0, 0] for _ in range(6)]
        while sum(K.hex_norm(a, b) for a, b in vec) < Lt:
            hh = rng.randrange(6); da, db = K._hex_outward_dir(vec[hh][0], vec[hh][1])
            vec[hh][0] += da; vec[hh][1] += db
        u13, w13, ev = K.decompose_to_norm13(vec, 13)
        assert sum(K.hex_norm(a, b) for a, b in u13) == 13 and sum(K.hex_norm(a, b) for a, b in w13) == 13
        mat_checked += 1

    # Direct ARMv8.0-A disjoint DP + 8-ring + 12-tier + 192-bit-meter + out_byte_off glue verification
    def init_glue_st(cap_val=(1 << 132) * 20000 - 100000, trail_hi_cap=24 * (1 << 43)):
        for off in range(0, 3912, 8): mem[state_ptr + off] = 0
        mem[state_ptr + 152] = 99; mem[state_ptr + 232] = (1 << 43) - 1
        mem[state_ptr + 384] = cap_val & K.MASK64; mem[state_ptr + 392] = (cap_val >> 64) & K.MASK64
        mem[state_ptr + 400] = (cap_val >> 128) & K.MASK64; mem[state_ptr + 424] = trail_hi_cap

    M_STEP_CHG = 4853  # exact conservative meter debit = 3713 (lazy CFG max) + 1100 (glue det CFG >= 1074) + 40 (loop)
    def run_glue(kv, j_raw, ir_chg=M_STEP_CHG):
        wl(mem, key_ptr, kv, 6); mem[key_ptr + 48] = j_raw
        _, ir = K.emulate(glue_p, {"x0": state_ptr, "x1": key_ptr, "x2": tbl_ptr, "x3": ir_chg}, mem)
        return mem[state_ptr + 320], ir

    W_CAP_TH = (1 << 132) * 20000 - 100000
    init_glue_st(cap_val=W_CAP_TH); st_ir = W_CAP_TH - 5000
    mem[state_ptr + 360] = st_ir & K.MASK64; mem[state_ptr + 368] = (st_ir >> 64) & K.MASK64; mem[state_ptr + 376] = (st_ir >> 128) & K.MASK64
    fl_a, _ = run_glue(0x1111111111111111, 0); assert (fl_a & 64) == 0
    fl_b, ir_abort = run_glue(0x2222222222222222, 0); assert fl_b == 64

    # Direct DP (K mod 2^107 == 0) + exact 6-limb K mod 3 partition tests (incl. multi-carry edge cases!)
    init_glue_st()
    for test_k in (0, 1, 2, (1 << 107) | (1 << 356), (1 << 381) - 1, ((1 << 64) - 1) * ((1 << 320) + (1 << 256) + (1 << 192) + (1 << 128) + (1 << 64) + 1)):
        init_glue_st()
        fl_t, _ = run_glue(test_k, 0)
        assert mem[state_ptr + 328] == (test_k % 3)
        assert (fl_t & 1) == (1 if (test_k % (1 << 107) == 0) else 0)
    init_glue_st()
    fl_dp1, _ = run_glue((1 << 107) | (1 << 356), 0); assert (fl_dp1 & 1) == 1
    fl_dp0a, _ = run_glue(1, 0); assert (fl_dp0a & 1) == 0
    fl_dp0b, _ = run_glue((1 << 106), 0); assert (fl_dp0b & 1) == 0

    init_glue_st(trail_hi_cap=1); mem[state_ptr + 408] = K.MASK64
    fl_to, _ = run_glue(0x123456789abcdef1, 0); assert (fl_to & 128) == 128

    # ARM64 8-ring L=8: L_ring_verify381 rejects 64-bit K[0] FP, accepts exact 381-bit match
    init_glue_st()
    for step in range(8):
        fl_r, _ = run_glue(((step + 1) << 171) | (1 << 64) | (0x1000 + step), 0)
        assert (fl_r & 2) == 0
    fl_rfp, _ = run_glue((99 << 171) | (1 << 64) | 0x1000, 0)
    assert (fl_rfp & 2) == 0 and mem[state_ptr + 624] == 0  # 64-bit K[0] FP rejected inside assembly!
    init_glue_st()
    for step in range(8):
        fl_r, _ = run_glue(((step + 1) << 171) | (1 << 64) | (0x1000 + step), 0)
        assert (fl_r & 2) == 0
    fl_rex, _ = run_glue((1 << 171) | (1 << 64) | 0x1000, 0)
    assert (fl_rex & 2) == 2 and mem[state_ptr + 624] == 8  # exact 381-bit lag-8 match verified in-kernel!
    idx_lag8 = (mem[state_ptr + 608] - 1 - 8) & 15
    assert K.from_limbs([mem[state_ptr + 776 + 160 * idx_lag8 + 8 * i] for i in range(6)]) == ((1 << 171) | (1 << 64) | 0x1000)

    # s_det = P_0 = 16 overwrite boundary (L_tier_verify381 runs before L_tier_upd):
    k_c0 = (77 << 171) | (1 << 64) | 0xaaaa000000000001
    k_fp0 = (88 << 171) | (1 << 64) | 0xaaaa000000000001
    init_glue_st(); run_glue(k_c0, 0)
    assert K.from_limbs([mem[state_ptr + 3336 + 8 * i] for i in range(6)]) == k_c0
    mem[state_ptr + 224] = 16  # exact Tier-0 overwrite step s_det = P_0 = 16!
    fl_ov_fp, _ = run_glue(k_fp0, 0)
    assert (fl_ov_fp & 16) == 0  # 64-bit K[0] FP at s_det=16 rejected BEFORE overwrite!
    assert K.from_limbs([mem[state_ptr + 3336 + 8 * i] for i in range(6)]) == k_fp0  # L_tier_upd still updated tier 0!
    init_glue_st(); run_glue(k_c0, 0); mem[state_ptr + 224] = 16
    fl_ov_ex, _ = run_glue(k_c0, 0)
    assert (fl_ov_ex & 16) == 16  # exact 381-bit match at s_det=16 detected BEFORE overwrite!

    # Tier 0 L=16, Tier 2 L=256, Tier 5 L=16,385: 64-bit FP rejection & exact 381-bit hit
    for L_t, mb, tidx in ((16, 4, 0), (256, 8, 2), (16385, 17, 5)):
        k_t = (103 << 171) | (1 << 64) | (0xbbbb000000000000 + 50000)
        for is_fp in (True, False):
            init_glue_st(); mem[state_ptr + 224] = (1 << mb) - 3
            for step in range(4):
                kv = k_t if step == 3 else (((step + 100) << 171) | (1 << 64) | (0xbbbb000000000000 + step))
                fl_c, _ = run_glue(kv, 0); assert (fl_c & 16) == 0
            assert mem[state_ptr + 432 + 8 * tidx] == (k_t & K.MASK64)
            assert K.from_limbs([mem[state_ptr + 3336 + 48 * tidx + 8 * i] for i in range(6)]) == k_t
            mem[state_ptr + 224] = (1 << mb) + L_t
            fl_chk, _ = run_glue(k_t ^ (1 << 171) if is_fp else k_t, 0)
            assert (fl_chk & 16) == (0 if is_fp else 16)

    # (1) Hot-path worst-case hex_step_glue_kernel Ir (no K[0] match): <= static CFG hot max 595
    def setup_wc_state():
        init_glue_st()
        for h in range(6):
            mem[state_ptr + 16*h] = (-2) & K.MASK64; mem[state_ptr + 16*h + 8] = 0
            mem[state_ptr + 96 + 8*h] = hex_tbl[((-2 + 13) << 5) + (0 + 13)]
        mem[state_ptr + 144] = 12; mem[state_ptr + 152] = 0; mem[state_ptr + 160] = 0
        k_w = (1 << 378) | (5 << 320) | (7 << 256) | (9 << 192) | (11 << 128) | (13 << 64) | 0x1111111111111110
        k_w -= (k_w % 3)  # exact r_0 = k_w % 3 == 0 == prev_r
        wl(mem, state_ptr + 176, k_w + (1 << 356), 6); mem[state_ptr + 224] = 0; mem[state_ptr + 352] = 1
        return k_w

    k_wc = setup_wc_state()
    fl_wc, glue_hot_wc_ir = run_glue(k_wc, 6)
    assert (fl_wc & 4) == 4 and (fl_wc & 32) == 32 and mem[state_ptr + 616] == mem[state_ptr + 304] * 1584
    assert glue_hot_wc_ir <= cfg_bounds["glue_hot_no_k0_cfg_max"] <= 595

    # (2) Forced all-20-FP worst case: <= static CFG det max 1,074 <= 1,100
    k_wc = setup_wc_state(); k_near = k_wc ^ (1 << 320)
    for i in range(8): mem[state_ptr + 240 + 8*i] = k_wc & K.MASK64
    for i in range(16): wl(mem, state_ptr + 776 + 160*i, k_near, 6)
    for i in range(12):
        mem[state_ptr + 432 + 8*i] = k_wc & K.MASK64; wl(mem, state_ptr + 3336 + 48*i, k_near, 6)
    fl_dw, glue_det_wc_ir = run_glue(k_wc, 6)
    assert (fl_dw & 2) == 0 and (fl_dw & 16) == 0 and (fl_dw & 4) == 4 and (fl_dw & 32) == 32
    assert glue_det_wc_ir <= cfg_bounds["glue_full_det_cfg_max"] <= 1100

    # Setup real BLS12-381 instance & multipliers
    x_sec = rng.randrange(1, K.R_ORD); z_gt = K.fp12_pow(g0, x_sec)
    M_a = [rng.randrange(K.R_ORD) for _ in range(3)]; M_b = [rng.randrange(K.R_ORD) for _ in range(3)]
    M_gt = [K.fp12_mul(K.fp12_pow(g0, M_a[r]), K.fp12_pow(z_gt, M_b[r])) for r in range(3)]
    pmr = K.P % K.R_ORD; p2mr = (pmr * pmr) % K.R_ORD
    p_pows = [pow(pmr, j, K.R_ORD) for j in range(12)]
    basis_gt, basis_ab = [], []
    for r in range(3):
        me = M_gt[r]; mo = K.fp12_frob(me)
        basis_gt.append((me, K.fp12_frob(K.fp12_frob(me))))
        basis_ab.append(((M_a[r], M_b[r]), ((M_a[r]*p2mr)%K.R_ORD, (M_b[r]*p2mr)%K.R_ORD)))
        basis_gt.append((mo, K.fp12_frob(K.fp12_frob(mo))))
        ma1, mb1 = (M_a[r]*pmr)%K.R_ORD, (M_b[r]*pmr)%K.R_ORD
        basis_ab.append(((ma1, mb1), ((ma1*p2mr)%K.R_ORD, (mb1*p2mr)%K.R_ORD)))
    wl(mem, mtbl_ptr, K.R_ORD, 4); ki = 0
    for h in range(6):
        for ma, mb in basis_ab[h]:
            wl(mem, mtbl_ptr + 32 + 128*ki, ma, 4); wl(mem, mtbl_ptr + 64 + 128*ki, mb, 4)
            wl(mem, mtbl_ptr + 96 + 128*ki, (-ma)%K.R_ORD, 4); wl(mem, mtbl_ptr + 128 + 128*ki, (-mb)%K.R_ORD, 4)
            ki += 1

    def apply_fn(el, jj):
        for _ in range(jj % 12): el = K.fp12_frob(el)
        return el

    # Real BLS12-381 GT check of j_1 == (j_rel(h+d) - j_rel(h)) mod 12
    y_ref_l = K.fp12_pow(g0, rng.randrange(1, K.R_ORD))
    h_l = [[0, 0] for _ in range(6)]
    phi_h = y_ref_l; _, j_rel_h = fast_bls12_min_key(phi_h)
    for _ in range(12):
        r_l = rng.randrange(3); e_l = (-j_rel_h) % 12; hh_l = 2 * r_l + (e_l & 1); da_l, db_l = K.HEX_DIRS[e_l >> 1]
        h_l[hh_l][0] += da_l; h_l[hh_l][1] += db_l
        canon_u = apply_fn(phi_h, j_rel_h)
        step_el = K.fp12_mul(canon_u, M_gt[r_l]); _, j1_direct = fast_bls12_min_key(step_el)
        phi_next = K.fp12_mul(phi_h, apply_fn(M_gt[r_l], e_l)); _, j_rel_next = fast_bls12_min_key(phi_next)
        assert apply_fn(phi_next, j_rel_h) == step_el
        assert j1_direct == (j_rel_next - j_rel_h) % 12
        phi_h, j_rel_h = phi_next, j_rel_next

    def ref_F1(y_c):
        """Pure memoryless F_1 oracle with exact r_0 = K % 3 and 25-bit K_ord = K >> 356."""
        kc, _ = fast_bls12_min_key(y_c)
        rs = kc % 3
        y1 = K.fp12_mul(y_c, M_gt[rs]); k1, j1 = fast_bls12_min_key(y1)
        if j1 == 6 and (k1 % 3) == rs and (kc >> 356) < (k1 >> 356):
            y1 = K.fp12_mul(y_c, M_gt[(rs + 1) % 3]); k1, j1 = fast_bls12_min_key(y1)
        return apply_fn(y1, j1), k1

    pi_cache = {}
    def eval_pi(coords, flip):
        ck = tuple((int(a), int(b)) for a, b in coords)
        val0 = pi_cache.get(ck)
        if val0 is None:
            acc = K.fp12_one()
            for h, (ca, cb) in enumerate(ck):
                e0, e1 = basis_gt[h]
                if ca > 0: acc = K.fp12_mul(acc, K.fp12_pow(e0, ca))
                elif ca < 0: acc = K.fp12_mul(acc, K.fp12_pow(K.fp12_conj(e0), -ca))
                if cb > 0: acc = K.fp12_mul(acc, K.fp12_pow(e1, cb))
                elif cb < 0: acc = K.fp12_mul(acc, K.fp12_pow(K.fp12_conj(e1), -cb))
            pi_cache[ck] = val0 = acc
        return K.fp12_conj(val0) if flip else val0

    def eval_pi_ab(coords):
        aa = bb = 0
        for h, (ah, bh) in enumerate(coords):
            (a0, b0), (a1, b1) = basis_ab[h]
            aa = (aa + ah * a0 + bh * a1) % K.R_ORD
            bb = (bb + ah * b0 + bh * b1) % K.R_ORD
        return aa, bb

    # 8,000-step REAL BLS12-381 G_T walk with exact 381-bit Hilbert-90 keys (r_0=K%3, DP=2^107|K, K_ord=K>>356)
    a_r = rng.randrange(1, K.R_ORD); b_r = rng.randrange(1, K.R_ORD)
    y_r = K.fp12_mul(K.fp12_pow(g0, a_r), K.fp12_pow(z_gt, b_r))
    k_r, j_r = fast_bls12_min_key(y_r); y_r = apply_fn(y_r, j_r)
    a_r = (a_r * p_pows[j_r]) % K.R_ORD; b_r = (b_r * p_pows[j_r]) % K.R_ORD
    vec = [[0, 0] for _ in range(6)]; norm = 0; cum_j = 0
    ring8 = []; ckpts = [None]*4; s_det = 0; skip_2c = False; hist10 = []; cyc_witness = None
    N_REAL = 8000; cnt_r = [0]*3; cnt_j = [0]*12; cnt_nib = [0]*16; cnt_ct = [[0]*4 for _ in range(3)]
    cnt_kord_dec = [0]*10; cnt_kord_r = [[0]*3 for _ in range(4)]; cnt_kord_dp = [[0]*4 for _ in range(4)]
    cnt_dp_multi = {4: 0, 6: 0, 8: 0, 10: 0}
    kord_seen = set(); kfull_seen = set(); max_k_real = 0; P_THIRD = K.P // 3
    r_fl = r_rb = r_rb_bnd = r_ring = r_tier = r_rev = 0
    for _ in range(N_REAL):
        ri = next((ii for ii, item in enumerate(ring8) if item[0] == k_r), -1)
        if ri != -1:
            if cyc_witness is None and hist10: cyc_witness = hist10[0]
            r_ring += 1; cyc_sl = ring8[ri:]
            sigs = [(it[0] >> 356, it[0] % 3, it[4]) for it in cyc_sl]
            wins = BM.esym_select_indices(sigs)
            if len(wins) == 1:
                _, yb, ab_v, bb_v, _ = cyc_sl[wins[0]]
                y_r = K.fp12_mul(yb, yb); a_e = (2 * ab_v) % K.R_ORD; b_e = (2 * bb_v) % K.R_ORD
            else:
                kw = len(wins); d_per = len(cyc_sl) // kw
                dj = sum(cyc_sl[(wins[0] + t) % len(cyc_sl)][4] for t in range(d_per)) % 12
                inv_2k = (2 * pow(kw, K.R_ORD - 2, K.R_ORD)) % K.R_ORD
                pe = K.fp12_one(); aa = bb = 0
                for mm, wi in enumerate(wins):
                    sh = (-mm * dj) % 12; _, yw, aw, bw, _ = cyc_sl[wi]
                    pe = K.fp12_mul(pe, apply_fn(yw, sh))
                    aa = (aa + aw * p_pows[sh]) % K.R_ORD; bb = (bb + bw * p_pows[sh]) % K.R_ORD
                y_r = K.fp12_pow(pe, inv_2k); a_e = (aa * inv_2k) % K.R_ORD; b_e = (bb * inv_2k) % K.R_ORD
            k_r, j1 = fast_bls12_min_key(y_r); y_r = apply_fn(y_r, j1)
            a_r = (a_e * p_pows[j1]) % K.R_ORD; b_r = (b_e * p_pows[j1]) % K.R_ORD
            vec = [[0,0] for _ in range(6)]; norm = 0; cum_j = 0
            ring8.clear(); ckpts = [None]*4; s_det = 0; skip_2c = False; hist10.clear(); continue
        if s_det > 0 and k_r in ckpts:
            r_tier += 1; sv_k = k_r; cyc_t = []; cy, ck2, ca, cb = y_r, k_r, a_r, b_r
            for _ in range(500):
                rs2 = ck2 % 3
                ny = K.fp12_mul(cy, M_gt[rs2]); na = (ca + M_a[rs2]) % K.R_ORD; nb = (cb + M_b[rs2]) % K.R_ORD
                nk2, j1 = fast_bls12_min_key(ny); ny = apply_fn(ny, j1); r_rev += 1
                na = (na * p_pows[j1]) % K.R_ORD; nb = (nb * p_pows[j1]) % K.R_ORD
                if j1 == 6 and (nk2 % 3) == rs2 and (ck2 >> 356) < (nk2 >> 356):
                    r_rb += 1; r2 = (rs2 + 1) % 3
                    ny = K.fp12_mul(cy, M_gt[r2]); na = (ca + M_a[r2]) % K.R_ORD; nb = (cb + M_b[r2]) % K.R_ORD
                    nk2, j1 = fast_bls12_min_key(ny); ny = apply_fn(ny, j1)
                    na = (na * p_pows[j1]) % K.R_ORD; nb = (nb * p_pows[j1]) % K.R_ORD
                cyc_t.append((ck2, cy, ca, cb, j1)); cy, ck2, ca, cb = ny, nk2, na, nb
                if ck2 == sv_k: break
            wins = BM.esym_select_indices([(it[0] >> 356, it[0] % 3, it[4]) for it in cyc_t])
            _, yb, ab_v, bb_v, _ = cyc_t[wins[0]]
            y_r = K.fp12_mul(yb, yb); k_r, j1 = fast_bls12_min_key(y_r); y_r = apply_fn(y_r, j1)
            a_r = (2 * ab_v * p_pows[j1]) % K.R_ORD; b_r = (2 * bb_v * p_pows[j1]) % K.R_ORD
            vec = [[0,0] for _ in range(6)]; norm = 0; cum_j = 0
            ring8.clear(); ckpts = [None]*4; s_det = 0; skip_2c = False; hist10.clear(); continue
        hist10.append((a_r, b_r))
        if len(hist10) > 10: hist10.pop(0)
        for ti, pt in enumerate((16, 64, 256, 2048)):
            if s_det % pt == 0: ckpts[ti] = k_r
        sv_ring = (k_r, y_r, a_r, b_r)
        assert 0 <= k_r <= P_THIRD, f"Canonical key K exceeded p/3: {k_r}"
        if k_r > max_k_real: max_k_real = k_r
        kord_seen.add(k_r >> 356); kfull_seen.add(k_r)
        cdf_k = 1.0 - (1.0 - 3.0 * (k_r / K.P)) ** 4
        q_kord = min(3, int(cdf_k * 4.0))
        cnt_kord_dec[min(9, int(cdf_k * 10.0))] += 1
        raw_r = k_r % 3; dp_w = k_r & 15
        cnt_r[raw_r] += 1; cnt_nib[dp_w] += 1; cnt_ct[raw_r][dp_w & 3] += 1
        cnt_kord_r[q_kord][raw_r] += 1; cnt_kord_dp[q_kord][dp_w & 3] += 1
        for db in (4, 6, 8, 10):
            if (k_r & ((1 << db) - 1)) == 0: cnt_dp_multi[db] += 1
        if skip_2c:
            rs_u = (raw_r + 1) % 3; ny = K.fp12_mul(y_r, M_gt[rs_u]); k_r, j1 = fast_bls12_min_key(ny); y_r = apply_fn(ny, j1)
            a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD
            skip_2c = False; cnt_j[j1] += 1
        else:
            rs_u = raw_r; ny = K.fp12_mul(y_r, M_gt[rs_u]); nk, j1 = fast_bls12_min_key(ny)
            cnt_j[j1] += 1
            if j1 == 6 and (nk % 3) == rs_u:
                if (k_r >> 356) < (nk >> 356):
                    r_rb += 1
                    if norm == 12: r_rb_bnd += 1
                    rs_u = (rs_u + 1) % 3; ny = K.fp12_mul(y_r, M_gt[rs_u]); k_r, j1 = fast_bls12_min_key(ny); y_r = apply_fn(ny, j1)
                    a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD; skip_2c = False
                else:
                    k_r = nk; y_r = apply_fn(ny, j1)
                    a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD; skip_2c = True
            else:
                k_r = nk; y_r = apply_fn(ny, j1)
                a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD; skip_2c = False
        ring8.append(sv_ring + (j1,))
        if len(ring8) > 8: ring8.pop(0)
        s_det += 1
        ej = (-cum_j) % 12; hh = 2 * rs_u + (ej & 1); ha, hb = vec[hh]; on = K.hex_norm(ha, hb); da, db = K.HEX_DIRS[ej >> 1]
        vec[hh] = [ha + da, hb + db]; norm += K.hex_norm(ha + da, hb + db) - on; cum_j = (cum_j + j1) % 12
        if norm >= 13:
            r_fl += 1; vec = [[0,0] for _ in range(6)]; norm = 0; cum_j = 0

    tot_obs = sum(cnt_r)
    chi2_r = round(sum((c - tot_obs/3)**2 / (tot_obs/3) for c in cnt_r), 2)
    chi2_j = round(sum((c - tot_obs/12)**2 / (tot_obs/12) for c in cnt_j), 2)
    chi2_nib = round(sum((c - tot_obs/16)**2 / (tot_obs/16) for c in cnt_nib), 2)
    col_tot = [sum(cnt_ct[r][c] for r in range(3)) for c in range(4)]
    chi2_indep = round(sum((cnt_ct[r][c] - cnt_r[r]*col_tot[c]/tot_obs)**2 / (cnt_r[r]*col_tot[c]/tot_obs)
                           for r in range(3) for c in range(4)), 2)
    chi2_kord_cdf = round(sum((c - tot_obs/10)**2 / (tot_obs/10) for c in cnt_kord_dec), 2)
    row_kord = [sum(cnt_kord_r[q]) for q in range(4)]
    chi2_kord_r = round(sum((cnt_kord_r[q][r] - row_kord[q]*cnt_r[r]/tot_obs)**2 / (row_kord[q]*cnt_r[r]/tot_obs)
                            for q in range(4) for r in range(3)), 2)
    chi2_kord_dp = round(sum((cnt_kord_dp[q][c] - row_kord[q]*col_tot[c]/tot_obs)**2 / (row_kord[q]*col_tot[c]/tot_obs)
                             for q in range(4) for c in range(4)), 2)

    # Zero-snapshot ARMv8.0-A emulated lazy hexagonal walk runner using EXACT production flat-table
    # addressing (lazy_tbl_base + out_byte_off and flush_tbl_base + out_byte_off, write-once ownership!)
    lazy_tbl_base = 0x100000000000; flush_tbl_base = 0x200000000000
    lazy_owners = {}; flush_owners = {}
    def canon_tuple(coords, flip):
        s = -1 if flip else 1
        return tuple((s * int(a), s * int(b)) for a, b in coords)
    def ensure_lazy_addr(boff, coords, flip):
        assert 0 <= boff <= (1022922810 - 1) * 672 and boff % 672 == 0
        addr = lazy_tbl_base + boff; ct = canon_tuple(coords, flip)
        if addr in lazy_owners:
            assert lazy_owners[addr] == ct
        else:
            lazy_owners[addr] = ct
            for ii, v in enumerate(K.pack_lazy_entry(eval_pi(coords, flip))):
                wl(mem, addr + 96*ii, v[0], 6); wl(mem, addr + 96*ii + 48, v[1], 6)
        return addr
    def ensure_flush_addr(boff, coords, flip):
        assert 0 <= boff <= (1427275746 - 1) * 1584 and boff % 1584 == 0
        addr = flush_tbl_base + boff; ct = canon_tuple(coords, flip)
        if addr in flush_owners:
            assert flush_owners[addr] == ct
        else:
            flush_owners[addr] = ct
            for jj, (b0p, b1p, bsp) in enumerate(K.pack_flush_entry(eval_pi(coords, flip))):
                wl(mem, addr + 144*jj, b0p, 6); wl(mem, addr + 144*jj + 48, b1p, 6); wl(mem, addr + 144*jj + 96, bsp, 6)
        return addr

    # Direct cross-shell rank-0 disambiguation test inside hex_step_glue_kernel + lazy_step_kernel:
    # vec1 = [(0,0)]*5 + [(1,0)] (L=1, flip=0, rank=0) vs vec2 = [(0,0)]*5 + [(2,0)] (L=2, flip=0, rank=0)
    # Step via r_0 = 2, j_canon = 11 -> j_step = 1 -> h = 2*2 + 1 = 5, dir = (1, 0) twice from zero!
    init_glue_st()
    y_cs = K.fp12_pow(g0, rng.randrange(1, K.R_ORD))
    store_gt(mem, y_slots[0], y_cs)
    K.emulate(root_p, {"x0": y_slots[0], "x1": base_slots[0], "x2": consts_ptr, "x3": key_ptr}, mem)
    k_r2 = (1 << 356) | (1 << 64) | 0xeeeeeeeeeeeeeeee
    k_r2 += (2 - (k_r2 % 3)) % 3  # exact k_r2 % 3 == 2
    run_glue(k_r2, 11)  # vec -> [(0,0)]*5 + [(1,0)], L=1, flip=0, rank=0
    off_l1_r0 = mem[state_ptr + 616]
    assert mem[state_ptr + 144] == 1 and mem[state_ptr + 304] == 0 and mem[state_ptr + 312] == 0
    assert off_l1_r0 == shell_byte_off[1] == 0
    a_l1 = ensure_lazy_addr(off_l1_r0, [(0,0)]*5 + [(1,0)], 0)
    run_glue(k_r2 + (3 << 356), 11)  # same mod 3 == 2; vec -> [(0,0)]*5 + [(2,0)], L=2, flip=0, rank=0
    off_l2_r0 = mem[state_ptr + 616]
    assert mem[state_ptr + 144] == 2 and mem[state_ptr + 304] == 0 and mem[state_ptr + 312] == 0
    assert off_l2_r0 == shell_byte_off[2] == 18 * 672 and off_l2_r0 != off_l1_r0
    a_l2 = ensure_lazy_addr(off_l2_r0, [(0,0)]*5 + [(2,0)], 0)
    # Fetch BOTH simultaneously populated entries through production lazy_tbl_base + out_byte_off!
    K.emulate(lazy_p, {"x0": base_slots[0], "x1": a_l1, "x2": consts_ptr, "x3": key_ptr}, mem)
    assert K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) == K.ref_min_key(K.fp12_mul(y_cs, basis_gt[5][0]))[0]
    K.emulate(lazy_p, {"x0": base_slots[0], "x1": a_l2, "x2": consts_ptr, "x3": key_ptr}, mem)
    assert K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) == K.ref_min_key(K.fp12_mul(y_cs, K.fp12_mul(basis_gt[5][0], basis_gt[5][0])))[0]

    to_s64 = lambda v: v - (1 << 64) if v >= (1 << 63) else v
    best_ptr = 0x55000  # 736-byte fixed scratch buffer in mem for TIER_HIT 1-rev argmin K_ord tracker
    def mat_vec_arm64(y_in, b_vec):
        y_m = y_in
        if sum(K.hex_norm(a, b) for a, b in b_vec) > 0:
            u13, w13, ev = K.decompose_to_norm13(b_vec, 13)
            for part in ([u13, w13] + ([ev] if ev is not None else [])):
                Lt_p, fl_p, rk_p = K.py_hex_rank(part, W, Pref, FirstOff)
                assert Lt_p in (1, 13)
                store_gt(mem, yout_ptr, y_m); src_p = yout_ptr
                if Lt_p == 13:
                    if fl_p:
                        K.emulate(conj_p, {"x0": yout_ptr, "x1": consts_ptr, "x2": y_conj_tmp}, mem)
                        src_p = y_conj_tmp
                    fa_p = ensure_flush_addr(shell_byte_off[13] + rk_p * 1584, part, fl_p)
                else:
                    fl_p = 0; fa_p = pi_tbl_ptr
                    for jj, (b0p, b1p, bsp) in enumerate(K.pack_flush_entry(eval_pi(part, 0))):
                        wl(mem, fa_p + 144*jj, b0p, 6); wl(mem, fa_p + 144*jj + 48, b1p, 6); wl(mem, fa_p + 144*jj + 96, bsp, 6)
                K.emulate(flush_p, {"x0": src_p, "x1": fa_p, "x2": consts_ptr, "x3": yout_ptr + 640}, mem)
                if fl_p:
                    K.emulate(conj_p, {"x0": yout_ptr + 640, "x1": consts_ptr, "x2": yout_ptr}, mem)
                    y_m = load_gt(mem, yout_ptr)
                else:
                    y_m = load_gt(mem, yout_ptr + 640)
        return y_m

    def exec_post_glue(flags, st_d):
        cur_n = mem[state_ptr + 144]; out_rk = mem[state_ptr + 304]; out_flip = mem[state_ptr + 312]; out_boff = mem[state_ptr + 616]
        coords = [(to_s64(mem[state_ptr + 16*h]), to_s64(mem[state_ptr + 16*h + 8])) for h in range(6)]
        if flags & 32:
            assert out_boff == shell_byte_off[13] + out_rk * 1584; st_d["flushes"] += 1
            for i in range(12): mem[state_ptr + 632 + 8*i] = mem[state_ptr + 8*i]
            for i in range(6): mem[state_ptr + 728 + 8*i] = mem[state_ptr + 96 + 8*i]
            old_sl = mem[state_ptr + 600]; new_sl = old_sl ^ 1
            if out_flip:
                st_d["flips_at_flush"] += 1
                K.emulate(conj_p, {"x0": y_slots[old_sl], "x1": consts_ptr, "x2": y_conj_tmp}, mem)
                src_y = y_conj_tmp; mem[state_ptr + 160] = (mem[state_ptr + 160] + 6) % 12
            else:
                src_y = y_slots[old_sl]
            f_addr = ensure_flush_addr(out_boff, coords, out_flip)
            K.emulate(flush_p, {"x0": src_y, "x1": f_addr, "x2": consts_ptr, "x3": y_slots[new_sl]}, mem)
            for j in range(8): mem[ab_slots[new_sl] + 8*j] = mem[ab_slots[old_sl] + 8*j]
            K.emulate(exp_p, {"x0": ab_slots[new_sl], "x1": state_ptr, "x2": mtbl_ptr, "x3": out_flip}, mem)
            ga = K.from_limbs([mem[ab_slots[new_sl] + 8*i] for i in range(4)])
            gb = K.from_limbs([mem[ab_slots[new_sl] + 32 + 8*i] for i in range(4)])
            assert K.fp12_mul(K.fp12_pow(g0, ga), K.fp12_pow(z_gt, gb)) == load_gt(mem, y_slots[new_sl])
            mem[state_ptr + 600] = new_sl; mem[state_ptr + 592] = 1
            for h in range(6):
                mem[state_ptr + 16*h] = 0; mem[state_ptr + 16*h + 8] = 0; mem[state_ptr + 96 + 8*h] = 0
            mem[state_ptr + 144] = 0; mem[state_ptr + 168] = 0
            K.emulate(root_p, {"x0": y_slots[new_sl], "x1": base_slots[new_sl], "x2": consts_ptr, "x3": key_ptr}, mem)
        elif cur_n == 0:
            assert out_boff == 0; cs = mem[state_ptr + 600]
            K.emulate(root_p, {"x0": y_slots[cs], "x1": base_slots[cs], "x2": consts_ptr, "x3": key_ptr}, mem)
        else:
            assert out_boff == shell_byte_off[cur_n] + out_rk * 672; cs = mem[state_ptr + 600]
            l_addr = ensure_lazy_addr(out_boff, coords, out_flip)
            K.emulate(lazy_p, {"x0": base_slots[cs] + (576 if out_flip else 0), "x1": l_addr, "x2": consts_ptr, "x3": key_ptr}, mem)

    def finish_escape_from_mat(y_mat, ab_src_addr, or_min_el):
        ga = (2 * K.from_limbs([mem[ab_src_addr + 8*i] for i in range(4)])) % K.R_ORD
        gb = (2 * K.from_limbs([mem[ab_src_addr + 32 + 8*i] for i in range(4)])) % K.R_ORD
        wl(mem, ab_slots[0], ga, 4); wl(mem, ab_slots[0] + 32, gb, 4)
        store_gt(mem, yout_ptr, y_mat)
        K.emulate(sqr_p, {"x0": yout_ptr, "x1": consts_ptr, "x2": y_slots[0]}, mem)
        y_sq = load_gt(mem, y_slots[0])
        assert K.fp12_mul(K.fp12_pow(g0, ga), K.fp12_pow(z_gt, gb)) == y_sq
        or_sq = K.fp12_mul(or_min_el, or_min_el); ok_sq, oj_sq = fast_bls12_min_key(or_sq)
        ir_keep = (mem[state_ptr + 360], mem[state_ptr + 368], mem[state_ptr + 376])
        tr_keep = (mem[state_ptr + 408], mem[state_ptr + 416])
        init_glue_st()
        mem[state_ptr + 360], mem[state_ptr + 368], mem[state_ptr + 376] = ir_keep
        mem[state_ptr + 408], mem[state_ptr + 416] = tr_keep
        K.emulate(root_p, {"x0": y_slots[0], "x1": base_slots[0], "x2": consts_ptr, "x3": key_ptr}, mem)
        assert K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) == ok_sq
        assert apply_fn(y_sq, mem[key_ptr + 48]) == apply_fn(or_sq, oj_sq)
        return apply_fn(or_sq, oj_sq), ok_sq

    glue_ir = []
    def run_arm64_walk(a0, b0, max_st, stop_fn, pre_vec=None, check_mid_mat=False, test_tier_path=False):
        init_glue_st()
        if pre_vec is None:
            yr0 = K.fp12_mul(K.fp12_pow(g0, a0), K.fp12_pow(z_gt, b0))
            store_gt(mem, y_slots[0], yr0); wl(mem, ab_slots[0], a0, 4); wl(mem, ab_slots[0] + 32, b0, 4)
            K.emulate(root_p, {"x0": y_slots[0], "x1": base_slots[0], "x2": consts_ptr, "x3": key_ptr}, mem)
            y_exp = apply_fn(yr0, mem[key_ptr + 48])
        else:
            av, bv = eval_pi_ab(pre_vec); ar0 = (a0 - av) % K.R_ORD; br0 = (b0 - bv) % K.R_ORD
            yr0 = K.fp12_mul(K.fp12_pow(g0, ar0), K.fp12_pow(z_gt, br0))
            store_gt(mem, y_slots[0], yr0); wl(mem, ab_slots[0], ar0, 4); wl(mem, ab_slots[0] + 32, br0, 4)
            K.emulate(root_p, {"x0": y_slots[0], "x1": base_slots[0], "x2": consts_ptr, "x3": key_ptr}, mem)
            for h, (ah, bh) in enumerate(pre_vec):
                mem[state_ptr + 16*h] = ah & K.MASK64; mem[state_ptr + 16*h + 8] = bh & K.MASK64
                mem[state_ptr + 96 + 8*h] = hex_tbl[((ah + 13) << 5) + (bh + 13)]
            Lt0, fl0, rk0 = K.py_hex_rank(pre_vec, W, Pref, FirstOff)
            mem[state_ptr + 144] = Lt0; mem[state_ptr + 168] = fl0
            addr0 = ensure_lazy_addr(shell_byte_off[Lt0] + rk0 * 672, pre_vec, fl0)
            K.emulate(lazy_p, {"x0": base_slots[0] + (576 if fl0 else 0), "x1": addr0, "x2": consts_ptr, "x3": key_ptr}, mem)
            y_exp = apply_fn(K.fp12_mul(yr0, eval_pi(pre_vec, 0)), (mem[key_ptr + 48] + 6 * fl0) % 12)
        k_exp = fast_bls12_min_key(y_exp)[0]; y_comm = None; hist_or = []
        st = {"committed": 0, "flushes": 0, "flips_at_flush": 0, "merges": 0, "cancels": 0,
              "rollbacks": 0, "rb_flush_boundary": 0, "escapes": 0, "tier_escapes": 0, "tier_rev_steps": 0, "mid_mat": False}
        for _ in range(max_st):
            prev_n = mem[state_ptr + 144]
            _, gs = K.emulate(glue_p, {"x0": state_ptr, "x1": key_ptr, "x2": tbl_ptr, "x3": M_STEP_CHG}, mem)
            glue_ir.append(gs); flags = mem[state_ptr + 320]
            if flags & 8:
                st["rollbacks"] += 1
                if flags & 256:
                    st["rb_flush_boundary"] += 1; mem[state_ptr + 600] ^= 1
            else:
                k_cur = K.from_limbs([mem[key_ptr + 8*i] for i in range(6)])
                assert k_cur == k_exp
                widx = (mem[state_ptr + 608] - 1) & 15; rbase = state_ptr + 776 + 160 * widx
                r_vec = [(to_s64(mem[rbase + 48 + 16*h]), to_s64(mem[rbase + 48 + 16*h + 8])) for h in range(6)]
                r_slot = mem[rbase + 144]; y_raw = K.fp12_mul(load_gt(mem, y_slots[r_slot]), eval_pi(r_vec, 0))
                assert apply_fn(y_raw, mem[state_ptr + 336]) == y_exp
                y_comm = y_exp; st["committed"] += 1
                escaped = False
                if (flags & 2) and not test_tier_path:
                    hit_lag = mem[state_ptr + 624]
                    assert 1 <= hit_lag <= 8
                    ii_chk = (widx - hit_lag) & 15
                    assert K.from_limbs([mem[state_ptr + 776 + 160 * ii_chk + 8*j] for j in range(6)]) == k_cur
                    st["escapes"] += 1; escaped = True
                    best_ko = None; ties = []
                    for lag in range(1, hit_lag + 1):
                        ii = (widx - lag) & 15; rb = state_ptr + 776 + 160 * ii
                        ko = mem[rb + 40] >> 36
                        if best_ko is None or ko < best_ko: best_ko = ko; ties = [rb]
                        elif ko == best_ko: ties.append(rb)
                    assert len(ties) == 1  # unique K_ord winner (k>=2 E_sym verified in verify_ord2_and_esym_v15)
                    brb = ties[0]
                    b_vec = [(to_s64(mem[brb + 48 + 16*h]), to_s64(mem[brb + 48 + 16*h + 8])) for h in range(6)]
                    b_sl = mem[brb + 144]; y_mat = mat_vec_arm64(load_gt(mem, y_slots[b_sl]), b_vec)
                    for h, (ah, bh) in enumerate(b_vec):
                        mem[state_ptr + 16*h] = ah & K.MASK64; mem[state_ptr + 16*h + 8] = bh & K.MASK64
                    for j in range(8): mem[ab_slots[0] + 8*j] = mem[ab_slots[b_sl] + 8*j]
                    K.emulate(exp_p, {"x0": ab_slots[0], "x1": state_ptr, "x2": mtbl_ptr, "x3": 0}, mem)
                    or_min = min(hist_or[-hit_lag:], key=lambda z: z[0] >> 356)[1]
                    y_exp, k_exp = finish_escape_from_mat(y_mat, ab_slots[0], or_min)
                    y_comm = None; hist_or.clear()
                elif flags & 16:
                    # Single-pass lazy ARM64 TIER_HIT 1-rev scan selecting E_sym(C) via 4-observable (K_ord, r_0, j_1)
                    # (zero lower-bit K dependence, zero x_0 dependence; common k=1 case squares unique K_ord minimum!)
                    st["tier_escapes"] += 1; escaped = True
                    k_hit = k_cur; best_ko = k_hit >> 356; tie_cnt = 1
                    for j in range(12): mem[best_ptr + 8*j] = mem[rbase + 48 + 8*j]
                    for j in range(72): mem[best_ptr + 96 + 8*j] = mem[y_slots[r_slot] + 8*j]
                    for j in range(8): mem[best_ptr + 672 + 8*j] = mem[ab_slots[r_slot] + 8*j]
                    or_min = (k_hit >> 356, y_comm)
                    y_sc_exp, k_sc_exp = ref_F1(y_comm)
                    exec_post_glue(flags, st)
                    for _ in range(64):
                        _, gs_s = K.emulate(glue_p, {"x0": state_ptr, "x1": key_ptr, "x2": tbl_ptr, "x3": M_STEP_CHG}, mem)
                        glue_ir.append(gs_s); fl_s = mem[state_ptr + 320]
                        if fl_s & 8:
                            st["rollbacks"] += 1
                            if fl_s & 256: st["rb_flush_boundary"] += 1; mem[state_ptr + 600] ^= 1
                        else:
                            k_sc = K.from_limbs([mem[key_ptr + 8*i] for i in range(6)])
                            assert k_sc == k_sc_exp; st["tier_rev_steps"] += 1
                            if k_sc == k_hit: break
                            ko_s = k_sc >> 356
                            if ko_s < or_min[0]: or_min = (ko_s, y_sc_exp)
                            if ko_s < best_ko:
                                best_ko = ko_s; tie_cnt = 1
                                wi_s = (mem[state_ptr + 608] - 1) & 15; rb_s = state_ptr + 776 + 160 * wi_s; sl_s = mem[rb_s + 144]
                                for j in range(12): mem[best_ptr + 8*j] = mem[rb_s + 48 + 8*j]
                                for j in range(72): mem[best_ptr + 96 + 8*j] = mem[y_slots[sl_s] + 8*j]
                                for j in range(8): mem[best_ptr + 672 + 8*j] = mem[ab_slots[sl_s] + 8*j]
                            elif ko_s == best_ko:
                                tie_cnt += 1
                            y_sc_exp, k_sc_exp = ref_F1(y_sc_exp)
                        exec_post_glue(fl_s, st)
                    else:
                        raise AssertionError("1-revolution scan did not return to k_hit")
                    assert tie_cnt == 1  # unique K_ord minimum on witness (k>=2 E_sym verified in verify_ord2_and_esym_v15)
                    b_vec = [(to_s64(mem[best_ptr + 16*h]), to_s64(mem[best_ptr + 16*h + 8])) for h in range(6)]
                    y_mat = mat_vec_arm64(load_gt(mem, best_ptr + 96), b_vec)
                    for j in range(12): mem[state_ptr + 8*j] = mem[best_ptr + 8*j]
                    for j in range(8): mem[ab_slots[0] + 8*j] = mem[best_ptr + 672 + 8*j]
                    K.emulate(exp_p, {"x0": ab_slots[0], "x1": state_ptr, "x2": mtbl_ptr, "x3": 0}, mem)
                    y_exp, k_exp = finish_escape_from_mat(y_mat, ab_slots[0], or_min[1])
                    y_comm = None; hist_or.clear()
                if escaped:
                    if stop_fn(st): break
                    continue
                hist_or.append((k_cur, y_comm))
                if len(hist_or) > 16: hist_or.pop(0)
                y_exp, k_exp = ref_F1(y_comm)
                cur_n = mem[state_ptr + 144]
                if cur_n == prev_n: st["merges"] += 1
                elif cur_n < prev_n: st["cancels"] += 1
                if check_mid_mat and not st["mid_mat"] and 5 <= cur_n <= 11:
                    cs = mem[state_ptr + 600]
                    c_now = [(to_s64(mem[state_ptr + 16*h]), to_s64(mem[state_ptr + 16*h + 8])) for h in range(6)]
                    y_tmp = mat_vec_arm64(load_gt(mem, y_slots[cs]), c_now)
                    assert fast_bls12_min_key(y_tmp)[0] == fast_bls12_min_key(K.fp12_mul(load_gt(mem, y_slots[cs]), eval_pi(c_now, 0)))[0]
                    st["mid_mat"] = True
            exec_post_glue(flags, st)
            if stop_fn(st): break
        return st

    # 1. Natural random-start emulated BLS12-381 lazy walk (zero Python snapshots, bit-exact vs ref_F1!)
    w_nat = run_arm64_walk(rng.randrange(K.R_ORD), rng.randrange(K.R_ORD), 140,
                           lambda s: s["committed"] >= 75 and s["flushes"] >= 2 and s["mid_mat"], check_mid_mat=True)
    assert w_nat["flushes"] >= 2 and w_nat["mid_mat"]

    # 2. Targeted real BLS12-381 branch-coverage tests through exact same ARM64 emulator:
    #    (a) Mid-block raw 2-cycle rollback + (b) flip=1 norm-13 flush-boundary 2-cycle rollback!
    rb_a0 = rb_h = rb_dir = None
    ta = rng.randrange(1, K.R_ORD); yt = K.fp12_pow(g0, ta)
    for _ in range(2000):
        kt, jt = fast_bls12_min_key(yt)
        rs = kt % 3; js = (12 - jt) % 12; hh = 2 * rs + (js & 1)
        if hh != 0:
            y1 = K.fp12_mul(apply_fn(yt, jt), M_gt[rs]); k1, j1 = fast_bls12_min_key(y1)
            if j1 == 6 and (k1 % 3) == rs and (kt >> 356) < (k1 >> 356):
                rb_a0 = ta; rb_h = hh; rb_dir = K.HEX_DIRS[js >> 1]; break
        ta = (ta + 1) % K.R_ORD; yt = K.fp12_mul(yt, g0)
    assert rb_a0 is not None
    w_rb_mid = run_arm64_walk(rb_a0, 0, 8, lambda s: s["committed"] >= 5)
    assert w_rb_mid["rollbacks"] >= 1
    vec12 = [(0, 0)] * 6; vec12[0] = (-6, 0); vec12[rb_h] = (6 * rb_dir[0], 6 * rb_dir[1])
    w_rb_fl = run_arm64_walk(rb_a0, 0, 8, lambda s: s["committed"] >= 4, pre_vec=vec12)
    assert w_rb_fl["flips_at_flush"] >= 1 and w_rb_fl["rb_flush_boundary"] >= 1
    #    (c) Genuine real BLS12-381 8-ring cycle escape (using witness from the 8,000-step walk!)
    assert cyc_witness is not None
    w_esc = run_arm64_walk(cyc_witness[0], cyc_witness[1], 32, lambda s: s["escapes"] >= 1 and s["committed"] >= 4)
    assert w_esc["escapes"] >= 1
    #    (d) Genuine real BLS12-381 TIER_HIT (L_tier_verify381) + full ARM64 1-rev scan + argmin^2 escape!
    w_tier_esc = run_arm64_walk(cyc_witness[0], cyc_witness[1], 80,
                                lambda s: s["tier_escapes"] >= 1 and s["committed"] >= 4, test_tier_path=True)
    assert w_tier_esc["tier_escapes"] >= 1 and w_tier_esc["tier_rev_steps"] >= 1

    # Worst-case exp_update_kernel at max L1 = 26, flip = 1
    mem_ew = {}; wl(mem_ew, mtbl_ptr, K.R_ORD, 4)
    for ii in range(12):
        wl(mem_ew, mtbl_ptr + 32 + 128*ii, 1234567, 4); wl(mem_ew, mtbl_ptr + 64 + 128*ii, 7654321, 4)
        wl(mem_ew, mtbl_ptr + 96 + 128*ii, K.R_ORD - 1234567, 4); wl(mem_ew, mtbl_ptr + 128 + 128*ii, K.R_ORD - 7654321, 4)
    for h in range(5): mem_ew[state_ptr + 16*h] = 2; mem_ew[state_ptr + 16*h + 8] = (-2) & K.MASK64
    mem_ew[state_ptr + 80] = 3; mem_ew[state_ptr + 88] = (-3) & K.MASK64
    _, exp_worst_ir = K.emulate(exp_p, {"x0": ab_ptr, "x1": state_ptr, "x2": mtbl_ptr, "x3": 1}, mem_ew)

    return {
        "py_ecc_vectors_exact": 2, "pairing_bilinearity_exact": True, "eisenstein_identities_exact": True,
        "lifted_gauge_j1_identity_verified_steps": 12,
        "clang_audit": clang_info, "static_cfg_longest_paths": cfg_bounds,
        "root_key_ir": max(counts["root"]), "root_early_slow_min_ir": rs_early_tie, "root_late_slow_min_ir": rs_late_tie,
        "lazy_step_ir": max(counts["lazy"]), "lazy_late_slow_min_ir": ls_late_tie,
        "flush_toom6_ir": max(counts["flush"]), "cyclotomic_sqr_ir": max(counts["sqr"]), "fp12_conj_ir": max(counts["conj"]),
        "hex_glue_hot_worst_ir": glue_hot_wc_ir, "hex_glue_det_worst_ir": glue_det_wc_ir,
        "hex_glue_walk_avg_ir": round(sum(glue_ir) / len(glue_ir), 2),
        "hex_glue_192bit_cap_abort_ir": ir_abort,
        "hex_glue_direct_tests": [
            "exact 6-limb K mod 3 partition + K mod 2^107 == 0 DP",
            "8-ring L=8 FP reject + exact 381b + out_ring_lag",
            "s_det=16 Tier-0 overwrite-boundary FP reject + exact 381b pre-overwrite hit",
            "T0 L=16 / T2 L=256 / T5 L=16385 FP reject + exact 381b",
            "ShellByteOff[L] global out_byte_off", "cross-shell rank=0 disambiguation L=1 vs L=2",
        ],
        "exp_update_worst_ir": exp_worst_ir, "mutants_caught": mutants_failed,
        "hex_bijection_and_dfs_verified_L1_4": dfs_total, "norm13_materialization_checked": mat_checked,
        "bls12_381_emulated_walk": {
            "all_steps_exact_vs_ref_F1": True, "zero_python_state_snapshots": True,
            "production_table_addressing_exact": True, "cross_shell_rank0_disambiguation_exact": True,
            "unique_lazy_addrs_verified": len(lazy_owners), "unique_flush_addrs_verified": len(flush_owners),
            "natural_walk": w_nat,
            "targeted_mid_block_rollback": w_rb_mid,
            "targeted_flip1_flush_boundary_rollback": w_rb_fl,
            "targeted_real_8ring_cycle_escape": w_esc,
            "targeted_real_tier_1rev_escape": w_tier_esc,
        },
        "bls12_381_real_fieldkey_8000step_walk": {
            "steps": N_REAL, "key_type": "exact 381-bit BLS12-381 Hilbert-90 key (0 <= K <= p/3; r_0 = K mod 3, DP = (K mod 2^107 == 0), K_ord = K[5] >> 36)",
            "all_K_le_p_third": True, "max_K_over_p_third": round(max_k_real / (K.P / 3.0), 5),
            "unique_kord_25bit_values": len(kord_seen), "total_walk_obs": tot_obs,
            "distinct_full_keys_recorded": len(kfull_seen),
            "kord_collisions_among_distinct_orbits": len(kfull_seen) - len(kord_seen),
            # C(n,2)*sum_b P(b)^2, K-density 4(1-3K/p)^3 => sum_b P(b)^2 ~ (16/7)*3*2^356/p
            "kord_collisions_expected_under_2d_key_law": round(len(kfull_seen) * (len(kfull_seen) - 1) / 2.0 * (16.0 / 7.0) * 3.0 * (2.0 ** 356) / float(K.P), 2),
            "chi2_r_sel_2dof": chi2_r, "chi2_j_canon_11dof": chi2_j,
            "chi2_dp_nibble_K0_15dof": chi2_nib, "chi2_r_sel_vs_dp_K0_indep_6dof": chi2_indep,
            "chi2_kord_exact_cdf_9dof": chi2_kord_cdf, "chi2_kord_vs_r_sel_indep_6dof": chi2_kord_r,
            "chi2_kord_vs_dp_K0_indep_9dof": chi2_kord_dp,
            "multi_density_dp_rates": {
                f"dp_2m{db}": {"hits": cnt_dp_multi[db], "rate": round(cnt_dp_multi[db] / tot_obs, 5),
                               "ideal": 2.0**(-db),
                               "z": round((cnt_dp_multi[db] - tot_obs*(2.0**(-db))) / math.sqrt(tot_obs*(2.0**(-db))*(1.0 - 2.0**(-db))), 2)}
                for db in (4, 6, 8, 10)
            },
            "normal_flushes_per_step": round(r_fl / N_REAL, 5), "E_blk_real_bls12": round(N_REAL / max(1, r_fl), 2),
            "rb_rate": round(r_rb / N_REAL, 5), "rb_at_norm12_boundary_rate": round(r_rb_bnd / N_REAL, 5),
            "ring8_esc_rate": round(r_ring / N_REAL, 5),
            "tier_esc_rate": round(r_tier / N_REAL, 5), "tier_rev_steps_rate": round(r_rev / N_REAL, 5),
        },
    }

def reproduce_ledger(tail_gt_2p35, tv_1_dec, det_rev_ub, sum_3_8_ub, p2_entry_ub, esym_tie_ir_ub, p_bad_mult):
    getcontext().prec = 50
    _, W_tbl, _, _ = K.build_hex_rank_tables(6, 13)
    cnt_1_12 = sum(W_tbl[6][L] // 2 for L in range(1, 13)); cnt_13 = W_tbl[6][13] // 2
    assert cnt_1_12 == 1022922810 and cnt_13 == 1427275746
    bytes_lazy = cnt_1_12 * 672; bytes_flush = cnt_13 * 1584; bytes_dp = (1 << 31) * 80; bytes_misc = 2 * 1024 * 1024
    peak_bytes = bytes_lazy + bytes_flush + bytes_dp + bytes_misc
    assert peak_bytes < 4_000_000_000_000

    N = (K.R_ORD - 1) // 12; sqrtN = Decimal(N).sqrt()
    pi_d = Decimal("3.1415926535897932384626433832795028841971693993751")
    base = (pi_d * Decimal(N) / Decimal(2)).sqrt()
    C_UNIT = Decimal(20000)
    # Static CFG-proved fast/hot & full worst-case kernel instruction counts
    ir_root_fast = Decimal(2377); ir_root_wc = Decimal(2760)
    ir_lazy_fast = Decimal(3330); ir_lazy_wc = Decimal(3713)
    ir_flush = Decimal(16144); ir_sqr = Decimal(7656)
    ir_glue_wc = Decimal(595); ir_glue_det_wc = Decimal(1100)  # CFG hot=595, CFG det=1074<=1100
    ir_exp_wc = Decimal(1060); ir_loop_step = Decimal(40); ir_flush_wrap = Decimal(300); ir_esc_wrap = Decimal(900)

    # 1. Expected ACTUAL executed scalar work E[W_exec] (determines time_log2)
    # N_flush_tot = N_flush_comm + N_flush_rb <= floor(T_comm/13) + 1 + N_rb,
    # charging a full extra flush on every rollback probe (rb_rate 0.0165 incl. 1-rev scans).
    ir_norm      = ir_lazy_wc + ir_glue_wc + ir_loop_step  # worst-case lazy_step (incl. slow_min)
    ir_flush_tot = ir_flush + ir_root_fast + ir_exp_wc + ir_flush_wrap
    ir_rb        = Decimal("0.0165") * (ir_norm + ir_flush_tot)  # FULL 1.0 extra flush per rollback (pointwise exact!)
    ir_blk       = ir_flush_tot / Decimal("27.5")
    ir_esc       = Decimal("0.0080") * (Decimal(3) * ir_flush + ir_exp_wc + ir_sqr + ir_root_fast + ir_esc_wrap)
    ir_det_rev   = Decimal("0.0160") * (ir_norm + ir_flush_tot / Decimal(13))
    ir_misc      = Decimal("0.5")
    ir_step_exp  = ir_norm + ir_rb + ir_blk + ir_esc + ir_det_rev + ir_misc

    c_rho = Decimal(str(FQ.C_RHO)); E_steps_tot = c_rho * base + Decimal(1 << 107)  # H1(b): c_rho = 1.12
    W_pre = Decimal(cnt_1_12 + cnt_13) * Decimal(36144) / C_UNIT; W_setup = Decimal(100000)
    W_full = E_steps_tot * ir_step_exp / C_UNIT + W_pre + W_setup

    # 2. Conservative meter debits M_tot (W_exec <= M_tot <= W_cap pointwise; Markov on M_var)
    W_cap = Decimal(1 << 132)
    M_step = ir_lazy_wc + ir_glue_det_wc + ir_loop_step  # 3713 + 1100 + 40 = 4,853 Ir (exact x3 meter charge!)
    M_flush = ir_flush + ir_root_wc + ir_exp_wc + ir_flush_wrap  # 20,264 Ir
    M_esc = Decimal(3) * ir_flush + ir_exp_wc + ir_sqr + ir_root_wc + ir_esc_wrap  # 60,808 Ir
    M_det_rev_step = M_step + M_flush / Decimal(13)  # 6,411.7692 Ir/step (committed steps: >= 13 between committed flushes!)
    M_rb_wc = M_step + M_flush  # 25,117 Ir (FULL 1.0 speculative extra flush per rollback — pointwise exact!)
    M_misc = Decimal("10.0")  # >30,000x headroom over metered DP + false-tag check debits
    T_max = Decimal("7.5") * sqrtN + Decimal(24) * Decimal(1 << 107)
    M_normal_res = (M_det_rev_step * T_max + M_flush) / C_UNIT
    M_var_per_step = (Decimal("0.0165") * M_rb_wc + Decimal("0.0080") * M_esc +
                      Decimal("0.0160") * M_det_rev_step + Decimal("0.00045") * M_flush + M_misc)
    M_var_exp = E_steps_tot * M_var_per_step / C_UNIT
    M_var_cap = W_cap - W_pre - W_setup - M_normal_res

    # 3. Abort-on-first-TRAIL_TIMEOUT bound (causal blocks B=2^70;
    #    setup-only M_good + ord_r(2) formal-tape coupling, uniform over F_{k-1})
    T_tr_f = 24.0 * (2.0**107)
    B_blk = 2.0**70; K_blk = 24.0 * (2.0**37); B_max = 3.0 * (2.0**35)
    mu_wasted = det_rev_ub + sum_3_8_ub + p2_entry_ub
    lam_az = (2.0 * (2.0**107) - B_max) - K_blk * (mu_wasted * B_blk + B_max)
    azuma_exp = (2.0 * lam_az * lam_az) / (K_blk * (11.0 * B_blk) ** 2)
    assert azuma_exp > 7.5e7  # Hoeffding/Azuma Pr[sum Y_b^wc > 2*2^107 - B_max] <= exp(-7.8324e7)
    assert esym_tie_ir_ub < 0.01  # << ir_misc = 0.5 (>50x) and << M_misc = 10.0 (>1000x)

    # On M_good: N_rb <= 0.03*T_trail (Azuma) => M_q <= 1.03*T_trail + 1
    Mq_f = 1.03 * T_tr_f + 1.0
    p_to_acyc_22 = math.exp(-22.0) * (1.0 + 1e-12)  # (1 - 2^-107)^(22*2^107 - 1)
    p_to_dup_1a = (Mq_f * (Mq_f - 1.0)) / (2.0 * float(N))  # exact 12*C(Mq,2)/(r-1), e_b!=e_a or j!=0 via ord_r(2)
    p_to_dup_1b = T_tr_f * (2.0**(-180))  # same-epoch same-shift Pi(h)=1 on M_good (plus ||h||>2^63 exp(-3.66e15))
    p_to_udp_binv = (Mq_f * float((1 << 30) + 1188)) / float(N)  # |U_DP^clean| <= 2^30 (DP-capped) + |B_inv| <= 1,188
    p_to_zero = Mq_f / float(K.R_ORD - 1)  # f_m(x_0) == 0 mod r
    p_to_gt35 = T_tr_f * tail_gt_2p35
    p_to_pre = p_to_acyc_22 + p_to_dup_1a + p_to_dup_1b + p_to_udp_binv + p_to_zero + p_to_gt35
    assert p_to_pre < 2.13e-9

    E_dps = E_steps_tot / Decimal(1 << 107)
    E_tau = E_dps + Decimal(1)  # exact tower-law upper bound on E[tau_stop]
    # Merge-trail bound: c_D_pre*e^-10 (D_pre) + e^-10 (D_suf),
    # c_D_pre >= c_rho^2 + boundary term 7.5*sqrtN*(1+ln 2^30)*2^107/N
    boundary_merge = Decimal("7.5") * sqrtN * (Decimal(1) + Decimal(30) * Decimal(2).ln()) * Decimal(1 << 107) / Decimal(N)
    c_D_pre = Decimal("1.255"); assert c_D_pre >= c_rho * c_rho + boundary_merge
    p_to_merge = (c_D_pre + Decimal(1)) * Decimal(math.exp(-10.0))
    p_fail_timeout_abort = E_tau * Decimal(str(p_to_pre)) + p_to_merge

    p_fail_var = M_var_exp / M_var_cap
    p_fail_dp = E_dps / Decimal(1 << 30)
    p_fail_coll = Decimal(math.exp(-56.25 / (2.0 * FQ.C_RHO * FQ.C_RHO)))
    p_fail_lag = Decimal(math.exp(-24.0))
    p_fail_degen = Decimal(1) / Decimal(K.R_ORD)
    p_fail_381key = Decimal(240) * T_max / Decimal(N)  # conservative subgroup-entropy ring/tier checkpoint coupling (< 2^-114)
    p_fail_tv = T_max * tv_1_dec  # within-ideal-model 4-observable discretization residual (Lemma 4.1a)
    assert p_fail_tv < Decimal(2) ** Decimal(-35) and p_fail_381key < Decimal(2) ** Decimal(-114)
    p_fail_cond = (p_fail_var + p_fail_dp + p_fail_timeout_abort + p_fail_coll + p_fail_lag +
                   p_fail_degen + p_fail_tv + p_fail_381key + p_bad_mult)

    p_gate = Decimal("0.3916"); K_gate = int(p_gate * Decimal(1 << 64))
    p_gate_ex = Decimal(K_gate) / Decimal(1 << 64)
    p_succ_lb = p_gate_ex * (Decimal(1) - p_fail_cond)
    assert p_succ_lb > Decimal("0.3905")

    W_gated = p_gate_ex * W_full + Decimal(10)
    log2_full = float(W_full.ln() / Decimal(2).ln()); log2_gated = float(W_gated.ln() / Decimal(2).ln())
    claimed = 124  # 124/1 (worst-case lazy charge carries slow_min)
    assert log2_gated < claimed

    l2d = lambda v: round(float(v.ln() / Decimal(2).ln()), 4)
    return {
        "storage": {
            "lazy_entries_L1_12": cnt_1_12, "lazy_bytes": bytes_lazy,
            "flush_entries_L13": cnt_13, "flush_bytes": bytes_flush,
            "dp_bytes": bytes_dp, "misc_bytes": bytes_misc,
            "peak_total_bytes": peak_bytes, "peak_total_tb": round(peak_bytes / 1e12, 6),
            "peak_total_tib": round(peak_bytes / (1 << 40), 6),
            "memory_log2_bytes": round(math.log2(peak_bytes), 6), "strictly_under_4tb": True,
        },
        "work": {
            "ir_glue_hot_charged": int(ir_glue_wc), "ir_glue_det_worst_charged": int(ir_glue_det_wc),
            "ir_loop_step_charged": int(ir_loop_step), "ir_flush_wrap_charged": int(ir_flush_wrap),
            "ir_esc_wrap_charged": int(ir_esc_wrap), "ir_step_expected": round(float(ir_step_exp), 4),
            "meter_step_debit_ir": int(M_step), "meter_flush_debit_ir": int(M_flush), "meter_esc_debit_ir": int(M_esc),
            "meter_rb_full_flush_debit_ir": int(M_rb_wc),
            "meter_normal_det_ir_per_step": round(float(M_det_rev_step), 4),
            "meter_var_exp_ir_per_step": round(float(M_var_per_step), 4),
            "meter_normal_res_log2": l2d(M_normal_res), "meter_var_exp_log2": l2d(M_var_exp),
            "meter_var_cap_log2": l2d(M_var_cap),
            "time_log2_full_expected": round(log2_full, 6),
            "time_log2_gated_expected": round(log2_gated, 6),
            "time_log2_pointwise_hard_cap": 132.0,
            "c_rho": float(c_rho), "claimed_rational": "124/1", "claimed_float": claimed,
            "headroom_bits": round(claimed - log2_gated, 6),
        },
        "derived_abort_on_first_timeout_bound": {
            "mu_wasted_uncond_ub_L2_to_2p35": round(mu_wasted, 6),
            "causal_azuma_block_B_log2": 70,
            "causal_azuma_hoeffding_exponent_gt_2_inv_theta": float(f"{azuma_exp:.4e}"),
            "esym_tie_break_ir_per_step_ub": float(f"{esym_tie_ir_ub:.4e}"),
            "p_acyclic_D0_22_inv_theta": float(f"{p_to_acyc_22:.4e}"),
            "p_formal_tape_dup_1a_ord2": float(f"{p_to_dup_1a:.4e}"),
            "p_formal_tape_same_shift_1b_M_good": float(f"{p_to_dup_1b:.4e}"),
            "p_formal_tape_udp_clean_and_binv": float(f"{p_to_udp_binv:.4e}"),
            "p_formal_tape_zero_hit": float(f"{p_to_zero:.4e}"),
            "p_algebraic_cycle_gt_2p35": float(f"{p_to_gt35:.4e}"),
            "p_timeout_per_pre_collision_trail": float(f"{p_to_pre:.4e}"),
            "E_tau_trails_upper": round(float(E_tau), 2),
            "p_fail_pre_collision_trails_tower_law": round(float(E_tau * Decimal(str(p_to_pre))), 8),
            "c_D_pre_merge_coeff": float(c_D_pre), "boundary_merge_term": float(f"{boundary_merge:.4e}"),
            "p_fail_merge_trail_c_D_pre_plus_1_e_m10": round(float(p_to_merge), 8),
            "p_fail_timeout_abort_total": round(float(p_fail_timeout_abort), 8),
        },
        "success_and_failure_budget": {
            "K_gate_u64": K_gate, "p_gate_exact": round(float(p_gate_ex), 8),
            "p_fail_metered_cap_markov": round(float(p_fail_var), 8), "p_fail_dp_markov": round(float(p_fail_dp), 8),
            "p_fail_abort_on_first_timeout": round(float(p_fail_timeout_abort), 8),
            "p_fail_bad_multipliers_M_good": float(f"{p_bad_mult:.4e}"),
            "p_fail_coll_gt_7_5_sqrtN": float(f"{p_fail_coll:.3e}"),
            "p_fail_lag_gt_24_inv_theta": float(f"{p_fail_lag:.3e}"),
            "p_fail_degen_exact": float(f"{p_fail_degen:.3e}"),
            "p_fail_381key_subgroup_checkpoint_coupling": float(f"{p_fail_381key:.3e}"),
            "p_fail_ideal_4obs_discretization_residual": float(f"{p_fail_tv:.3e}"),
            "p_fail_cond_total": round(float(p_fail_cond), 8), "p_succ_lower_bound": round(float(p_succ_lb), 8),
        },
    }

def main():
    t0 = time.monotonic()
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {}
    seed = int(params.get("seed", 20261202))
    fq12_trials = max(4, min(64, int(params.get("fq12_trials", 32))))
    orbit_trials = max(64, min(512, int(params.get("orbit_trials", 256))))

    f1_res = BM.verify_f1_fourier_and_exact_hex_returns(K, seed)
    frob2d_res, tv_1_dec = BM.verify_2d_frobenius_key_law(K)
    v15_res, p_bad_mult = BM.verify_ord2_and_esym_v15(K, seed)
    tab_census = FQ.run_real_fq12_tabulated_census(seed, orbit_trials)
    live_census = FQ.run_real_fq12_live_census(seed, fq12_trials)
    out = {
        "schema_params": {"seed": seed, "fq12_trials": fq12_trials, "orbit_trials": orbit_trials},
        "identities": BM.verify_identities(K, base, __file__),
        "frobenius_2d_key_law": frob2d_res,
        "f1_fourier_and_exact_hex_returns": f1_res,
        "ord2_mult_good_and_esym_v15": v15_res,
        "kernels_and_real_bls12": verify_kernels_and_real_bls12(seed),
        "adversarial_12tier_detector": BM.verify_12tier_adversarial(seed),
        "real_fq12_tabulated_exact_walk_census": tab_census,
        "real_fq12_live_exact_walk_census": live_census,
        "h1b_c_rho_support": FQ.summarize_c_rho_support(tab_census, live_census),
        "ledger": reproduce_ledger(
            f1_res["f1_uncond_tail_gt_2p35_exact"], tv_1_dec,
            f1_res["f1_uncond_det_rev_ALL_L_9_to_2p35"], f1_res["f1_uncond_entry_ub_L_3_to_8"],
            f1_res["f1_uncond_entry_ub_L_2_all4cases"], f1_res["f1_esym_tie_break_ir_per_step_ub"],
            p_bad_mult,
        ),
        "elapsed_seconds": round(time.monotonic() - t0, 3),
        "all_checks_passed": True,
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
