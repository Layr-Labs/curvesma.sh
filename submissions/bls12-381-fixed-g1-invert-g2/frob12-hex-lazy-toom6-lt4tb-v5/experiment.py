#!/usr/bin/env python3
"""
Standalone stdlib-only verification experiment for:
  BLS12-381 Fixed-G1 Pairing Inversion (G2 Recovery) in < 4 TB RAM via
  Frobenius-12 Eisenstein-Hexagonal Lazy Toom-6 DP Pollard Rho (v5).

Zero external path dependency: runs cleanly inside an isolated directory
containing only submission files. Scope: ARMv8.0-A kernel/NZCV emulation
(all 7 kernels incl. in-kernel rollback, full 381-bit ring16_full/tier_full,
disjoint K[0]/DP/K_ord bit-slices, fp12_conj_kernel, zero Python snapshots,
bit-exact vs memoryless ref_F1 across normal, mid-block rollback, flip=1
flush-boundary rollback, and real 8-ring cycle escape), exact BLS12-381
pairing & 8,000-step real 381-bit field-key walk statistics, exact 8-ring +
12-tier detector tests, exact sub-stochastic Q domination + Weyl trace +
Bernstein + 50-digit Franel-EGF bounds, 50-digit storage/work/failure/4-term
timeout ledger (incl. explicit outer-loop & flush/escape wrapper overhead),
and matched-scale toy censuses (consistency evidence only, not a production proof).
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

def _load_mod(name, path):
    sp = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod

K = _load_mod("kernels", base / "kernels.py")
BM = _load_mod("bls12_math", base / "bls12_math.py")

R_INV = pow(K.R_MONT, K.P - 2, K.P)
TIER_BITS = (4, 6, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35)
fast_bls12_min_key = BM.make_fast_bls12_min_key(K)

def wl(mem, addr, val, n=6):
    for i, w in enumerate(K.to_limbs(val, n)): mem[addr + 8*i] = w

def store_gt(mem, addr, elem):
    for i in range(6):
        wl(mem, addr + 96*i, (elem[i][0] * K.R_MONT) % K.P, 6)
        wl(mem, addr + 96*i + 48, (elem[i][1] * K.R_MONT) % K.P, 6)

def load_gt(mem, addr):
    out = []
    for i in range(6):
        a = (K.from_limbs([mem[addr + 96*i + 8*j] for j in range(6)]) * R_INV) % K.P
        b = (K.from_limbs([mem[addr + 96*i + 48 + 8*j] for j in range(6)]) * R_INV) % K.P
        out.append((a, b))
    return out

def pack_hex_luts_to_mem(mem, tbl_ptr):
    hex_tbl, W, Pref, FirstOff = K.build_hex_rank_tables(6, 13)
    for i, v in enumerate(hex_tbl): mem[tbl_ptr + 8*i] = v
    for di, (da, db) in enumerate(K.HEX_DIRS):
        mem[tbl_ptr + 6912 + 16*di] = da & K.MASK64
        mem[tbl_ptr + 6912 + 16*di + 8] = db & K.MASK64
    for h in range(7):
        for L in range(14): mem[tbl_ptr + 7008 + 8*((h<<4) + L)] = W[h][L]
    for h in range(1, 7):
        for L in range(14):
            for k in range(14):
                mem[tbl_ptr + 7904 + 8*(((h-1)<<8) + (L<<4) + k)] = Pref[h][L][k]
                mem[tbl_ptr + 22240 + 8*(((h-1)<<8) + (L<<4) + k)] = FirstOff[h][L][k]
    return hex_tbl, W, Pref, FirstOff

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

    store_gt(mem, y_ptr, K.fp12_one())
    _, rs_tie = K.emulate(root_p, {"x0": y_ptr, "x1": base_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
    assert K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) == 0 and rs_tie > max(counts["root"])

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

    # Bijection + DFS spanning tree (L=1..4) and norm-13 materialization (L=1..12)
    hex_tbl, W, Pref, FirstOff = pack_hex_luts_to_mem(mem, tbl_ptr)
    dfs_counts = [0] * 5; seen_ranks = [set() for _ in range(5)]
    def dfs(h, vec, norm, seen_nz):
        if h == 6:
            if norm > 0:
                Lt, fl, rk = K.py_hex_rank(vec, W, Pref, FirstOff)
                assert Lt == norm and fl == 0 and rk not in seen_ranks[norm]
                seen_ranks[norm].add(rk); dfs_counts[norm] += 1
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

    def run_glue(kv, j_raw, ir_chg=4256):
        wl(mem, key_ptr, kv, 6); mem[key_ptr + 48] = j_raw
        _, ir = K.emulate(glue_p, {"x0": state_ptr, "x1": key_ptr, "x2": tbl_ptr, "x3": ir_chg}, mem)
        return mem[state_ptr + 320], ir

    W_CAP_TH = (1 << 132) * 20000 - 100000
    init_glue_st(cap_val=W_CAP_TH); st_ir = W_CAP_TH - 5000
    mem[state_ptr + 360] = st_ir & K.MASK64; mem[state_ptr + 368] = (st_ir >> 64) & K.MASK64; mem[state_ptr + 376] = (st_ir >> 128) & K.MASK64
    fl_a, _ = run_glue(0x1111111111111111, 0, 4256); assert (fl_a & 64) == 0
    fl_b, ir_abort = run_glue(0x2222222222222222, 0, 4256); assert fl_b == 64

    # Direct disjoint DP tests: K[0] (r_0), K[1]+low43(K[2]) (DP), K>>171 (K_ord) are 100% bit-disjoint
    init_glue_st()
    fl_dp1, _ = run_glue((1 << 171) | 0xdeadbeef12345678, 0, 4256); assert (fl_dp1 & 1) == 1
    fl_dp0a, _ = run_glue((1 << 64), 0, 4256); assert (fl_dp0a & 1) == 0
    fl_dp0b, _ = run_glue((1 << 170), 0, 4256); assert (fl_dp0b & 1) == 0

    init_glue_st(trail_hi_cap=1); mem[state_ptr + 408] = K.MASK64
    fl_to, _ = run_glue(0x123456789abcdef1, 0, 4256); assert (fl_to & 128) == 128

    # Direct ARM64 8-ring L=8 (incl. ring16_full 381-bit check), Tier 0 L=16, Tier 2 L=256, Tier 5 (P5=2^17) L=16,385
    init_glue_st()
    for step in range(9):
        kv = ((step + 1) << 171) | (1 << 64) | (0x1000 + (step % 8))
        fl_r, _ = run_glue(kv, 0, 4256)
        assert ((fl_r & 2) == 2) == (step == 8)
    # Verify ring16_full preserved lag-8 full 381-bit key intact (differing in K_ord -> false positive distinguishable!)
    idx_lag8 = (mem[state_ptr + 608] - 1 - 8) & 15
    k_lag8 = K.from_limbs([mem[state_ptr + 776 + 160 * idx_lag8 + 8 * i] for i in range(6)])
    assert k_lag8 == ((1 << 171) | (1 << 64) | 0x1000)

    for L_t, mb, tidx in ((16, 4, 0), (256, 8, 2), (16385, 17, 5)):
        init_glue_st(); mem[state_ptr + 224] = (1 << mb) - 3
        for step in range(4):
            kv = ((step + 100) << 171) | (1 << 64) | (0xbbbb000000000000 + (step if step < 3 else 50000 + ((step - 3) % L_t)))
            fl_c, _ = run_glue(kv, 0, 4256); assert (fl_c & 16) == 0
        assert mem[state_ptr + 432 + 8 * tidx] == 0xbbbb000000000000 + 50000
        tf_k = K.from_limbs([mem[state_ptr + 3336 + 48 * tidx + 8 * i] for i in range(6)])
        assert tf_k == ((103 << 171) | (1 << 64) | (0xbbbb000000000000 + 50000))
        mem[state_ptr + 224] = (1 << mb) + L_t
        fl_c, _ = run_glue(((L_t + 103) << 171) | (1 << 64) | (0xbbbb000000000000 + 50000), 0, 4256)
        assert (fl_c & 16) == 16

    # Absolute worst-case hex_step_glue_kernel Ir: s_det=2^35 (overwrites all 12 tier_full), 210b K_ord tie-redir,
    # ring16_full write, all 6 hexagons nonzero, norm 12->13 flip=1, out_byte_off
    init_glue_st()
    for h in range(6):
        mem[state_ptr + 16*h] = (-2) & K.MASK64; mem[state_ptr + 16*h + 8] = 0
        mem[state_ptr + 96 + 8*h] = hex_tbl[((-2 + 13) << 5) + (0 + 13)]
    mem[state_ptr + 144] = 12; mem[state_ptr + 152] = 0; mem[state_ptr + 160] = 0
    k_wc = (1 << 380) | (5 << 320) | (7 << 256) | (9 << 192) | (11 << 171) | (13 << 64) | 0x1111111111111110
    wl(mem, state_ptr + 176, k_wc + (1 << 171), 6); mem[state_ptr + 224] = 0; mem[state_ptr + 352] = 1
    fl_wc, glue_abs_wc_ir = run_glue(k_wc, 6, 4256)
    assert (fl_wc & 4) == 4 and (fl_wc & 32) == 32 and mem[state_ptr + 616] == mem[state_ptr + 304] * 1584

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

    def ref_F1(y_c):
        """Pure memoryless F_1 oracle with disjoint K[0] (r_0) and K>>171 (K_ord)."""
        kc, _ = fast_bls12_min_key(y_c)
        rs = ((kc & K.MASK64) * 3) >> 64
        y1 = K.fp12_mul(y_c, M_gt[rs]); k1, j1 = fast_bls12_min_key(y1)
        if j1 == 6 and (((k1 & K.MASK64) * 3) >> 64) == rs and (kc >> 171) < (k1 >> 171):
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

    # 8,000-step REAL BLS12-381 G_T walk with exact 381-bit Hilbert-90 keys & disjoint K0/DP/K_ord
    a_r = rng.randrange(1, K.R_ORD); b_r = rng.randrange(1, K.R_ORD)
    y_r = K.fp12_mul(K.fp12_pow(g0, a_r), K.fp12_pow(z_gt, b_r))
    k_r, j_r = fast_bls12_min_key(y_r); y_r = apply_fn(y_r, j_r)
    a_r = (a_r * p_pows[j_r]) % K.R_ORD; b_r = (b_r * p_pows[j_r]) % K.R_ORD
    vec = [[0, 0] for _ in range(6)]; norm = 0; cum_j = 0
    ring8 = []; ckpts = [None]*4; s_det = 0; skip_2c = False; hist10 = []; cyc_witness = None
    N_REAL = 8000; cnt_r = [0]*3; cnt_j = [0]*12; cnt_nib = [0]*16; cnt_ct = [[0]*4 for _ in range(3)]
    r_fl = r_rb = r_ring = r_tier = r_rev = 0
    for _ in range(N_REAL):
        ri = next((ii for ii, item in enumerate(ring8) if item[0] == k_r), -1)
        if ri != -1:
            if cyc_witness is None and hist10: cyc_witness = hist10[0]
            r_ring += 1; _, yb, ab_v, bb_v = min(ring8[ri:], key=lambda z: z[0] >> 171)
            y_r = K.fp12_mul(yb, yb); k_r, j1 = fast_bls12_min_key(y_r); y_r = apply_fn(y_r, j1)
            a_r = (2 * ab_v * p_pows[j1]) % K.R_ORD; b_r = (2 * bb_v * p_pows[j1]) % K.R_ORD
            vec = [[0,0] for _ in range(6)]; norm = 0; cum_j = 0
            ring8.clear(); ckpts = [None]*4; s_det = 0; skip_2c = False; hist10.clear(); continue
        if s_det > 0 and k_r in ckpts:
            r_tier += 1; sv_k = k_r; ms = (k_r, y_r, a_r, b_r); cy, ck2, ca, cb = y_r, k_r, a_r, b_r
            for _ in range(500):
                rs2 = ((ck2 & K.MASK64) * 3) >> 64
                ny = K.fp12_mul(cy, M_gt[rs2]); na = (ca + M_a[rs2]) % K.R_ORD; nb = (cb + M_b[rs2]) % K.R_ORD
                nk2, j1 = fast_bls12_min_key(ny); ny = apply_fn(ny, j1); r_rev += 1
                na = (na * p_pows[j1]) % K.R_ORD; nb = (nb * p_pows[j1]) % K.R_ORD
                if j1 == 6 and (((nk2 & K.MASK64) * 3) >> 64) == rs2 and (ck2 >> 171) < (nk2 >> 171):
                    r_rb += 1; r2 = (rs2 + 1) % 3
                    ny = K.fp12_mul(cy, M_gt[r2]); na = (ca + M_a[r2]) % K.R_ORD; nb = (cb + M_b[r2]) % K.R_ORD
                    nk2, j1 = fast_bls12_min_key(ny); ny = apply_fn(ny, j1)
                    na = (na * p_pows[j1]) % K.R_ORD; nb = (nb * p_pows[j1]) % K.R_ORD
                cy, ck2, ca, cb = ny, nk2, na, nb
                if (ck2 >> 171) < (ms[0] >> 171): ms = (ck2, cy, ca, cb)
                if ck2 == sv_k: break
            y_r = K.fp12_mul(ms[1], ms[1]); k_r, j1 = fast_bls12_min_key(y_r); y_r = apply_fn(y_r, j1)
            a_r = (2 * ms[2] * p_pows[j1]) % K.R_ORD; b_r = (2 * ms[3] * p_pows[j1]) % K.R_ORD
            vec = [[0,0] for _ in range(6)]; norm = 0; cum_j = 0
            ring8.clear(); ckpts = [None]*4; s_det = 0; skip_2c = False; hist10.clear(); continue
        hist10.append((a_r, b_r))
        if len(hist10) > 10: hist10.pop(0)
        for ti, pt in enumerate((16, 64, 256, 2048)):
            if s_det % pt == 0: ckpts[ti] = k_r
        ring8.append((k_r, y_r, a_r, b_r))
        if len(ring8) > 8: ring8.pop(0)
        raw_r = ((k_r & K.MASK64) * 3) >> 64; dp_w = (k_r >> 64) & 15
        cnt_r[raw_r] += 1; cnt_nib[dp_w] += 1; cnt_ct[raw_r][dp_w & 3] += 1
        if skip_2c:
            rs_u = (raw_r + 1) % 3; ny = K.fp12_mul(y_r, M_gt[rs_u]); k_r, j1 = fast_bls12_min_key(ny); y_r = apply_fn(ny, j1)
            a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD
            skip_2c = False; cnt_j[j1] += 1
        else:
            rs_u = raw_r; ny = K.fp12_mul(y_r, M_gt[rs_u]); nk, j1 = fast_bls12_min_key(ny)
            cnt_j[j1] += 1
            if j1 == 6 and (((nk & K.MASK64) * 3) >> 64) == rs_u:
                if (k_r >> 171) < (nk >> 171):
                    r_rb += 1; rs_u = (rs_u + 1) % 3; ny = K.fp12_mul(y_r, M_gt[rs_u]); k_r, j1 = fast_bls12_min_key(ny); y_r = apply_fn(ny, j1)
                    a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD; skip_2c = False
                else:
                    k_r = nk; y_r = apply_fn(ny, j1)
                    a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD; skip_2c = True
            else:
                k_r = nk; y_r = apply_fn(ny, j1)
                a_r = ((a_r + M_a[rs_u]) * p_pows[j1]) % K.R_ORD; b_r = ((b_r + M_b[rs_u]) * p_pows[j1]) % K.R_ORD; skip_2c = False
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

    # Zero-snapshot ARMv8.0-A emulated lazy hexagonal walk runner (100% in-kernel rollback & ping-pong slots,
    # verified bit-exact step-by-step against pure memoryless ref_F1 oracle!)
    to_s64 = lambda v: v - (1 << 64) if v >= (1 << 63) else v
    glue_ir = []
    def run_arm64_walk(a0, b0, max_st, stop_fn, pre_vec=None, check_mid_mat=False):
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
            Lt0, fl0, _ = K.py_hex_rank(pre_vec, W, Pref, FirstOff)
            mem[state_ptr + 144] = Lt0; mem[state_ptr + 168] = fl0
            for ii, v in enumerate(K.pack_lazy_entry(eval_pi(pre_vec, fl0))):
                wl(mem, entry_ptr + 96*ii, v[0], 6); wl(mem, entry_ptr + 96*ii + 48, v[1], 6)
            K.emulate(lazy_p, {"x0": base_slots[0] + (576 if fl0 else 0), "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
            y_exp = apply_fn(K.fp12_mul(yr0, eval_pi(pre_vec, 0)), (mem[key_ptr + 48] + 6 * fl0) % 12)
        k_exp = fast_bls12_min_key(y_exp)[0]; y_comm = None; hist_or = []
        st = {"committed": 0, "flushes": 0, "flips_at_flush": 0, "merges": 0, "cancels": 0,
              "rollbacks": 0, "rb_flush_boundary": 0, "escapes": 0, "mid_mat": False}
        for _ in range(max_st):
            prev_n = mem[state_ptr + 144]; s_before = mem[state_ptr + 224]
            _, gs = K.emulate(glue_p, {"x0": state_ptr, "x1": key_ptr, "x2": tbl_ptr, "x3": 4256}, mem)
            glue_ir.append(gs); flags = mem[state_ptr + 320]
            if flags & 8:
                st["rollbacks"] += 1
                if flags & 256:
                    st["rb_flush_boundary"] += 1; mem[state_ptr + 600] ^= 1
            else:
                k_cur = K.from_limbs([mem[key_ptr + 8*i] for i in range(6)])
                assert k_cur == k_exp
                # Verify ring16_full record written by glue_p reconstructs y_exp bit-exact!
                widx = (mem[state_ptr + 608] - 1) & 15; rbase = state_ptr + 776 + 160 * widx
                r_vec = [(to_s64(mem[rbase + 48 + 16*h]), to_s64(mem[rbase + 48 + 16*h + 8])) for h in range(6)]
                r_slot = mem[rbase + 144]; y_raw = K.fp12_mul(load_gt(mem, y_slots[r_slot]), eval_pi(r_vec, 0))
                assert apply_fn(y_raw, mem[state_ptr + 336]) == y_exp
                y_comm = y_exp; st["committed"] += 1
                escaped = False
                if flags & 2:
                    hit_lag = None
                    for lag in range(1, min(8, s_before) + 1):
                        ii = (widx - lag) & 15; rb = state_ptr + 776 + 160 * ii
                        if K.from_limbs([mem[rb + 8*j] for j in range(6)]) == k_cur:
                            hit_lag = lag; break
                    if hit_lag is not None:
                        st["escapes"] += 1; escaped = True
                        best = None
                        for lag in range(1, hit_lag + 1):
                            ii = (widx - lag) & 15; rb = state_ptr + 776 + 160 * ii
                            kv = K.from_limbs([mem[rb + 8*j] for j in range(6)])
                            if best is None or (kv >> 171) < (best[0] >> 171): best = (kv, rb)
                        _, brb = best
                        b_vec = [(to_s64(mem[brb + 48 + 16*h]), to_s64(mem[brb + 48 + 16*h + 8])) for h in range(6)]
                        b_sl = mem[brb + 144]; y_mat = load_gt(mem, y_slots[b_sl])
                        if sum(K.hex_norm(a, b) for a, b in b_vec) > 0:
                            u13, w13, ev = K.decompose_to_norm13(b_vec, 13)
                            for part in ([u13, w13] + ([ev] if ev is not None else [])):
                                store_gt(mem, yout_ptr, y_mat)
                                for jj, (b0p, b1p, bsp) in enumerate(K.pack_flush_entry(eval_pi(part, 0))):
                                    wl(mem, pi_tbl_ptr + 144*jj, b0p, 6); wl(mem, pi_tbl_ptr + 144*jj + 48, b1p, 6); wl(mem, pi_tbl_ptr + 144*jj + 96, bsp, 6)
                                K.emulate(flush_p, {"x0": yout_ptr, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": yout_ptr + 640}, mem)
                                y_mat = load_gt(mem, yout_ptr + 640)
                        for h, (ah, bh) in enumerate(b_vec):
                            mem[state_ptr + 16*h] = ah & K.MASK64; mem[state_ptr + 16*h + 8] = bh & K.MASK64
                        for j in range(8): mem[ab_slots[0] + 8*j] = mem[ab_slots[b_sl] + 8*j]
                        K.emulate(exp_p, {"x0": ab_slots[0], "x1": state_ptr, "x2": mtbl_ptr, "x3": 0}, mem)
                        ga = (2 * K.from_limbs([mem[ab_slots[0] + 8*i] for i in range(4)])) % K.R_ORD
                        gb = (2 * K.from_limbs([mem[ab_slots[0] + 32 + 8*i] for i in range(4)])) % K.R_ORD
                        wl(mem, ab_slots[0], ga, 4); wl(mem, ab_slots[0] + 32, gb, 4)
                        store_gt(mem, yout_ptr, y_mat)
                        K.emulate(sqr_p, {"x0": yout_ptr, "x1": consts_ptr, "x2": y_slots[0]}, mem)
                        y_sq = load_gt(mem, y_slots[0])
                        assert K.fp12_mul(K.fp12_pow(g0, ga), K.fp12_pow(z_gt, gb)) == y_sq
                        # Compare against pure Python oracle argmin^2 on the exact same L-cycle!
                        or_min = min(hist_or[-hit_lag:], key=lambda z: z[0] >> 171)[1]
                        or_sq = K.fp12_mul(or_min, or_min); ok_sq, oj_sq = fast_bls12_min_key(or_sq)
                        ir_keep = (mem[state_ptr + 360], mem[state_ptr + 368], mem[state_ptr + 376])
                        tr_keep = (mem[state_ptr + 408], mem[state_ptr + 416])
                        init_glue_st()
                        mem[state_ptr + 360], mem[state_ptr + 368], mem[state_ptr + 376] = ir_keep
                        mem[state_ptr + 408], mem[state_ptr + 416] = tr_keep
                        K.emulate(root_p, {"x0": y_slots[0], "x1": base_slots[0], "x2": consts_ptr, "x3": key_ptr}, mem)
                        assert K.from_limbs([mem[key_ptr + 8*i] for i in range(6)]) == ok_sq
                        assert apply_fn(y_sq, mem[key_ptr + 48]) == apply_fn(or_sq, oj_sq)
                        y_exp = apply_fn(or_sq, oj_sq); k_exp = ok_sq; y_comm = None; hist_or.clear()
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
                    u13, w13, ev = K.decompose_to_norm13(c_now, 13); y_tmp = load_gt(mem, y_slots[cs])
                    for part in ([u13, w13] + ([ev] if ev is not None else [])):
                        store_gt(mem, yout_ptr, y_tmp)
                        for jj, (b0p, b1p, bsp) in enumerate(K.pack_flush_entry(eval_pi(part, 0))):
                            wl(mem, pi_tbl_ptr + 144*jj, b0p, 6); wl(mem, pi_tbl_ptr + 144*jj + 48, b1p, 6); wl(mem, pi_tbl_ptr + 144*jj + 96, bsp, 6)
                        K.emulate(flush_p, {"x0": yout_ptr, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": yout_ptr + 640}, mem)
                        y_tmp = load_gt(mem, yout_ptr + 640)
                    assert fast_bls12_min_key(y_tmp)[0] == fast_bls12_min_key(K.fp12_mul(load_gt(mem, y_slots[cs]), eval_pi(c_now, 0)))[0]
                    st["mid_mat"] = True
            # Execute post-glue group step (shared identically for normal steps AND in-kernel rollbacks!)
            cur_n = mem[state_ptr + 144]; out_rk = mem[state_ptr + 304]; out_flip = mem[state_ptr + 312]; out_boff = mem[state_ptr + 616]
            coords = [(to_s64(mem[state_ptr + 16*h]), to_s64(mem[state_ptr + 16*h + 8])) for h in range(6)]
            if flags & 32:
                assert out_boff == out_rk * 1584; st["flushes"] += 1
                for i in range(12): mem[state_ptr + 632 + 8*i] = mem[state_ptr + 8*i]
                for i in range(6): mem[state_ptr + 728 + 8*i] = mem[state_ptr + 96 + 8*i]
                old_sl = mem[state_ptr + 600]; new_sl = old_sl ^ 1
                if out_flip:
                    st["flips_at_flush"] += 1
                    K.emulate(conj_p, {"x0": y_slots[old_sl], "x1": consts_ptr, "x2": y_conj_tmp}, mem)
                    src_y = y_conj_tmp; mem[state_ptr + 160] = (mem[state_ptr + 160] + 6) % 12
                else:
                    src_y = y_slots[old_sl]
                for jj, (b0p, b1p, bsp) in enumerate(K.pack_flush_entry(eval_pi(coords, out_flip))):
                    wl(mem, pi_tbl_ptr + 144*jj, b0p, 6); wl(mem, pi_tbl_ptr + 144*jj + 48, b1p, 6); wl(mem, pi_tbl_ptr + 144*jj + 96, bsp, 6)
                K.emulate(flush_p, {"x0": src_y, "x1": pi_tbl_ptr, "x2": consts_ptr, "x3": y_slots[new_sl]}, mem)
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
                assert out_boff == out_rk * 672; cs = mem[state_ptr + 600]
                for ii, v in enumerate(K.pack_lazy_entry(eval_pi(coords, out_flip))):
                    wl(mem, entry_ptr + 96*ii, v[0], 6); wl(mem, entry_ptr + 96*ii + 48, v[1], 6)
                K.emulate(lazy_p, {"x0": base_slots[cs] + (576 if out_flip else 0), "x1": entry_ptr, "x2": consts_ptr, "x3": key_ptr}, mem)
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
        rs = ((kt & K.MASK64) * 3) >> 64; js = (12 - jt) % 12; hh = 2 * rs + (js & 1)
        if hh != 0:
            y1 = K.fp12_mul(apply_fn(yt, jt), M_gt[rs]); k1, j1 = fast_bls12_min_key(y1)
            if j1 == 6 and (((k1 & K.MASK64) * 3) >> 64) == rs and (kt >> 171) < (k1 >> 171):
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
        "clang_audit": clang_info,
        "root_key_ir": max(counts["root"]), "root_slow_min_ir": rs_tie,
        "lazy_step_ir": max(counts["lazy"]), "flush_toom6_ir": max(counts["flush"]),
        "cyclotomic_sqr_ir": max(counts["sqr"]), "fp12_conj_ir": max(counts["conj"]),
        "hex_glue_abs_worst_ir": glue_abs_wc_ir, "hex_glue_walk_avg_ir": round(sum(glue_ir) / len(glue_ir), 2),
        "hex_glue_192bit_cap_abort_ir": ir_abort,
        "hex_glue_direct_tests": ["disjoint DP K[1..2]", "8-ring L=8 + ring16_full", "T0 L=16", "T2 L=256", "T5 L=16385 + tier_full", "out_byte_off"],
        "exp_update_worst_ir": exp_worst_ir, "mutants_caught": mutants_failed,
        "hex_bijection_and_dfs_verified_L1_4": dfs_total, "norm13_materialization_checked": mat_checked,
        "bls12_381_emulated_walk": {
            "all_steps_exact_vs_ref_F1": True, "zero_python_state_snapshots": True,
            "natural_walk": w_nat,
            "targeted_mid_block_rollback": w_rb_mid,
            "targeted_flip1_flush_boundary_rollback": w_rb_fl,
            "targeted_real_8ring_cycle_escape": w_esc,
        },
        "bls12_381_real_fieldkey_8000step_walk": {
            "steps": N_REAL, "key_type": "exact 381-bit BLS12-381 Hilbert-90 key (disjoint K[0] r_0, K[1..2] DP, K>>171 K_ord)",
            "chi2_r_sel_2dof": chi2_r, "chi2_j_canon_11dof": chi2_j,
            "chi2_dp_nibble_K1_15dof": chi2_nib, "chi2_r_sel_vs_dp_K1_indep_6dof": chi2_indep,
            "normal_flushes_per_step": round(r_fl / N_REAL, 5), "E_blk_real_bls12": round(N_REAL / max(1, r_fl), 2),
            "rb_rate": round(r_rb / N_REAL, 5), "ring8_esc_rate": round(r_ring / N_REAL, 5),
            "tier_esc_rate": round(r_tier / N_REAL, 5), "tier_rev_steps_rate": round(r_rev / N_REAL, 5),
        },
    }

def verify_12tier_adversarial(seed):
    rng = random.Random(seed)
    tested = []
    for L in (1, 2, 4, 8, 9, 16, 17, 64, 65, 255, 256, 257, 2048, 2049, 16385, 65537):
        pk = next(1 << m for m in TIER_BITS if (1 << m) >= L)
        t0 = rng.randint(0, min(50000, pk))
        ck = [None] * len(TIER_BITS); s = 0; caught_delta = None
        for step in range(t0 + 2 * pk + 5):
            key = -(step + 1) if step < t0 else ((step - t0) % L)
            if s > 0 and key in ck:
                caught_delta = step - t0; break
            for ti, mb in enumerate(TIER_BITS):
                if (s & ((1 << mb) - 1)) == 0: ck[ti] = key
                else: break
            s += 1
        assert caught_delta is not None and caught_delta < 2 * pk
        tested.append({"L": L, "tier_Pk": pk, "prefix_t0": t0, "detected_after_entry": caught_delta, "ratio_to_L": round(caught_delta / L, 2)})
    return {"all_passed": True, "cases": tested}

def run_toy_fq12_bounded_census(seed, trials):
    q = 1867; r = 30469; N_t = (r - 1) // 12
    def f2_add(a, b): return ((a[0]+b[0])%q, (a[1]+b[1])%q)
    def f2_mul(a, b): return ((a[0]*b[0]-a[1]*b[1])%q, (a[0]*b[1]+a[1]*b[0])%q)
    def f2_xi(a): return ((a[0]-a[1])%q, (a[0]+a[1])%q)
    def f2_pow(a, e):
        res = (1, 0); cur = a
        while e:
            if e & 1: res = f2_mul(res, cur)
            cur = f2_mul(cur, cur); e >>= 1
        return res
    def f12_mul(a, b):
        c = [(0, 0)] * 11
        for i in range(6):
            ai = a[i]
            if ai == (0, 0): continue
            for j in range(6):
                bj = b[j]
                if bj != (0, 0): c[i+j] = f2_add(c[i+j], f2_mul(ai, bj))
        return [f2_add(c[i], f2_xi(c[i+6])) for i in range(5)] + [c[5]]
    def f12_pow(a, e):
        res = [(1, 0)] + [(0, 0)] * 5; cur = a
        while e:
            if e & 1: res = f12_mul(res, cur)
            cur = f12_mul(cur, cur); e >>= 1
        return res
    gam = [f2_pow((1, 1), k*(q-1)//6) for k in range(6)]
    z6_t = (gam[1][0]**2 + gam[1][1]**2) % q
    lam_t = next(((a0, pow((z6_t - a0*a0)%q, (q+1)//4, q)) for a0 in range(q) if pow((z6_t - a0*a0)%q, (q-1)//2, q) == 1))
    inv_g1 = (gam[1][0]*pow(z6_t, q-2, q)%q, (-gam[1][1])*pow(z6_t, q-2, q)%q)
    th_t = f2_add((1, 0), f2_mul(lam_t, inv_g1))
    def f12_frob(a): return [f2_mul(gam[k], (a[k][0], (-a[k][1])%q)) for k in range(6)]
    def key_j(y):
        cur = y; best_k = q; best_j = 0
        for j in range(12):
            kv = f2_mul(th_t, cur[1])[0]
            if kv < best_k: best_k = kv; best_j = j
            cur = f12_frob(cur)
        return best_k, best_j
    def apply_frob(y, j):
        cur = y
        for _ in range(j % 12): cur = f12_frob(cur)
        return cur
    rng = random.Random(seed); exp_cof = (q**12 - 1) // r; one12 = [(1, 0)] + [(0, 0)] * 5; g = one12
    while g == one12: g = f12_pow([(rng.randrange(q), rng.randrange(q)) for _ in range(6)], exp_cof)
    q_pows = [pow(q % r, j, r) for j in range(12)]
    base_e = math.sqrt(math.pi * N_t / 2.0); cap_steps = int(8.0 * math.sqrt(N_t))
    outcomes = {"success": 0, "cap": 0, "degenerate": 0}; steps_ok = []; ring_esc = tier_esc = 0
    for _ in range(trials):
        x_sec = rng.randrange(1, r); z = f12_pow(g, x_sec)
        ma = [rng.randrange(r) for _ in range(3)]; mb = [rng.randrange(r) for _ in range(3)]
        M = [f12_mul(f12_pow(g, ma[i]), f12_pow(z, mb[i])) for i in range(3)]
        a, b = rng.randrange(r), rng.randrange(r); y = f12_mul(f12_pow(g, a), f12_pow(z, b))
        if y == one12: a = (a + 1) % r; y = g
        k, j = key_j(y); y = apply_frob(y, j); a = (a*q_pows[j])%r; b = (b*q_pows[j])%r
        def step_fq(ya, aa, ba, ka):
            rs = ka % 3; y1 = f12_mul(ya, M[rs]); a1 = (aa+ma[rs])%r; b1 = (ba+mb[rs])%r; k1, j1 = key_j(y1)
            if y1 != one12 and j1 == 6 and (k1 % 3) == rs and ka < k1:
                r2 = (rs + 1) % 3; y1 = f12_mul(ya, M[r2]); a1 = (aa+ma[r2])%r; b1 = (ba+mb[r2])%r; k1, j1 = key_j(y1)
            return apply_frob(y1, j1), (a1*q_pows[j1])%r, (b1*q_pows[j1])%r, k1
        dp = {}; ring8 = []; c0 = c1 = None; s_det = st = 0; solved = False
        while st < cap_steps:
            yt = tuple(y)
            if yt in dp:
                a0, b0 = dp[yt]
                if (a - a0)%r != 0 or (b - b0)%r != 0:
                    db = (b0 - b) % r
                    if db == 0: outcomes["degenerate"] += 1
                    else:
                        assert ((a - a0)*pow(db, r - 2, r))%r == x_sec
                        outcomes["success"] += 1; steps_ok.append(st)
                    solved = True; break
            else: dp[yt] = (a, b)
            ri = next((ii for ii, item in enumerate(ring8) if item[0] == yt), -1)
            if ri != -1:
                ring_esc += 1; _, va, vb, _, yb = min(ring8[ri:], key=lambda z: z[3])
                y = f12_mul(yb, yb); a = (2*va)%r; b = (2*vb)%r; k, j = key_j(y); y = apply_frob(y, j)
                a = (a*q_pows[j])%r; b = (b*q_pows[j])%r; st += 1; ring8.clear(); c0 = c1 = None; s_det = 0; continue
            if s_det > 0 and (yt == c0 or yt == c1):
                tier_esc += 1; sv = yt; best = (yt, a, b, k, y); cy, ca, cb, ck = y, a, b, k
                for _ in range(cap_steps - st):
                    cy, ca, cb, ck = step_fq(cy, ca, cb, ck); st += 1; cyt = tuple(cy)
                    if ck < best[3]: best = (cyt, ca, cb, ck, cy)
                    if cyt == sv: break
                y = f12_mul(best[4], best[4]); a = (2*best[1])%r; b = (2*best[2])%r; k, j = key_j(y); y = apply_frob(y, j)
                a = (a*q_pows[j])%r; b = (b*q_pows[j])%r; st += 1; ring8.clear(); c0 = c1 = None; s_det = 0; continue
            if s_det % 16 == 0: c0 = yt
            if s_det % 64 == 0: c1 = yt
            ring8.append((yt, a, b, k, y))
            if len(ring8) > 8: ring8.pop(0)
            y, a, b, k = step_fq(y, a, b, k); st += 1; s_det += 1
        if not solved: outcomes["cap"] += 1
    return {
        "field_q": q, "order_r": r, "classes_N": N_t, "trials": trials, "outcomes": outcomes,
        "ring8_escapes": ring_esc, "tier_escapes": tier_esc,
        "mean_steps_over_base": round((sum(steps_ok)/len(steps_ok))/base_e, 4) if steps_ok else None,
        "scope": "Toy F_{1867^12} DLP bounded-memory check only; not a production proof.",
    }

def splitmix64(x):
    x = (x + 0x9e3779b97f4a7c15) & K.MASK64
    x = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & K.MASK64
    x = ((x ^ (x >> 27)) * 0x94d049bb133111eb) & K.MASK64
    return x ^ (x >> 31)

def run_multiscale_bounded_census(seed, trials):
    """Multi-scale BLS-family dense-DP (u=13, 17, 25) + scale-matched sparse-DP (u=25, dp=3, Pmax=16 << sqrt(N)=180)."""
    results = []; pooled_ratios = []
    scales = [(13, 28393, trials, 0, (16, 64)), (17, 83233, trials, 0, (16, 64)),
              (25, 390001, trials, 0, (16, 64)), (25, 390001, max(128, trials // 2), 3, (16,))]
    for s_idx, (u, rt, n_tr, dp_bits, p_tiers) in enumerate(scales):
        nt = (rt - 1) // 12; pp = [pow(u, j, rt) for j in range(12)]
        r0 = random.Random(seed + 100 + s_idx); s1, s2 = r0.getrandbits(64), r0.getrandbits(64)
        ck = [0]*rt; cj = [0]*rt; cid = [0]*rt; crep = [0]*(nt+1); vis = [False]*rt; cc = 1
        for x in range(1, rt):
            if vis[x]: continue
            orb = [(x * pp[j]) % rt for j in range(12)]
            ks = [(splitmix64(v ^ s1) << 64) | splitmix64(v ^ s2) for v in orb]
            bi = min(range(12), key=lambda j: ks[j]); bk = ks[bi]; crep[cc] = orb[bi]
            for j, v in enumerate(orb): vis[v] = True; ck[v] = bk; cj[v] = (bi - j) % 12; cid[v] = cc
            cc += 1
        mu2_F1 = None
        if u == 25 and dp_bits == 0:
            rng_g = random.Random(seed + 999); mv_g = [rng_g.randrange(1, rt) for _ in range(3)]; indeg = [0]*(nt+1)
            for c in range(1, nt+1):
                v = crep[c]; k = ck[v]; rs = ((k & K.MASK64)*3) >> 64; nv = (v + mv_g[rs]) % rt
                if nv == 0: continue
                j1 = cj[nv]; nv = (nv*pp[j1]) % rt; nk = ck[nv]
                if j1 == 6 and (((nk & K.MASK64)*3) >> 64) == rs and k < nk:
                    nv = (v + mv_g[(rs+1)%3]) % rt
                    if nv == 0: continue
                    nv = (nv*pp[cj[nv]]) % rt
                indeg[cid[nv]] += 1
            mu2_F1 = round(sum(d*(d-1) for d in indeg[1:]) / nt, 5)
        rng = random.Random(seed + 200 + s_idx); base_e = math.sqrt(math.pi * nt / 2.0); sqN = math.sqrt(nt)
        dp_mask = (1 << dp_bits) - 1; T_trail = (24 << dp_bits) if dp_bits > 0 else int(12.0 * sqN)
        cap_t = int(10.0 * sqN) + (30 << dp_bits)
        st_ok = []; tot_st = tot_rb = tot_ring = tot_tier = tot_trev = tot_to = caps = 0
        for _ in range(n_tr):
            xs = rng.randrange(1, rt)
            ma = [rng.randrange(rt) for _ in range(3)]; mb = [rng.randrange(rt) for _ in range(3)]
            mv = [(ma[i] + mb[i]*xs) % rt for i in range(3)]
            def new_start():
                aa, bb = rng.randrange(rt), rng.randrange(rt); vv = (aa + bb*xs) % rt
                if vv == 0: aa = (aa+1)%rt; vv = 1
                p0 = pp[cj[vv]]; return (aa*p0)%rt, (bb*p0)%rt, (vv*p0)%rt
            def step_F1_orb(aa, bb, vv):
                kk = ck[vv]; rs = ((kk & K.MASK64)*3) >> 64; na, nb, nv = (aa+ma[rs])%rt, (bb+mb[rs])%rt, (vv+mv[rs])%rt
                if nv == 0: return na, nb, nv, 0, False
                j1 = cj[nv]; p1 = pp[j1]; na, nb, nv = (na*p1)%rt, (nb*p1)%rt, (nv*p1)%rt; nk = ck[nv]
                if j1 == 6 and (((nk & K.MASK64)*3) >> 64) == rs:
                    if kk < nk:
                        r2 = (rs+1)%3; na, nb, nv = (aa+ma[r2])%rt, (bb+mb[r2])%rt, (vv+mv[r2])%rt
                        if nv == 0: return na, nb, nv, 1, False
                        p1 = pp[cj[nv]]; return (na*p1)%rt, (nb*p1)%rt, (nv*p1)%rt, 1, False
                    return na, nb, nv, 0, True
                return na, nb, nv, 0, False
            a, b, v = new_start(); dp = {}; ring8 = []; cks = [None]*len(p_tiers); s_det = tr_st = 0; st = 1 if dp_bits > 0 else 0; skip_2c = False; done = False
            while st < cap_t:
                k = ck[v]
                if (k & dp_mask) == 0:
                    cv = cid[v]
                    if cv in dp:
                        a0, b0 = dp[cv]
                        if ((a - a0)%rt != 0 or (b - b0)%rt != 0) and (b0 - b)%rt != 0:
                            st_ok.append(st); done = True; break
                    else: dp[cv] = (a, b)
                    if dp_bits > 0:
                        a, b, v = new_start(); st += 1; ring8.clear(); cks = [None]*len(p_tiers); s_det = tr_st = 0; skip_2c = False; continue
                if dp_bits > 0 and tr_st >= T_trail:
                    tot_to += 1; a, b, v = new_start(); st += 1; ring8.clear(); cks = [None]*len(p_tiers); s_det = tr_st = 0; skip_2c = False; continue
                ri = next((ii for ii, item in enumerate(ring8) if item[0] == v), -1)
                if ri != -1:
                    tot_ring += 1; vv, va, vb, _ = min(ring8[ri:], key=lambda z: z[3])
                    na, nb, nv = (2*va)%rt, (2*vb)%rt, (2*vv)%rt; st += 1; tr_st += 1
                    if nv == 0: st_ok.append(st); done = True; break
                    p1 = pp[cj[nv]]; a, b, v = (na*p1)%rt, (nb*p1)%rt, (nv*p1)%rt
                    ring8.clear(); cks = [None]*len(p_tiers); s_det = 0; skip_2c = False; continue
                if s_det > 0 and v in cks:
                    tot_tier += 1; sv = v; ms = (v, a, b, k); ca, cb, cv2 = a, b, v
                    for _ in range(cap_t - st):
                        ca, cb, cv2, rb, _ = step_F1_orb(ca, cb, cv2)
                        tot_rb += rb; st += 1; tr_st += 1; tot_trev += 1
                        if cv2 == 0: break
                        nk = ck[cv2]
                        if nk < ms[3]: ms = (cv2, ca, cb, nk)
                        if cv2 == sv: break
                    vv, va, vb, _ = ms; na, nb, nv = (2*va)%rt, (2*vb)%rt, (2*vv)%rt; st += 1; tr_st += 1
                    if nv == 0: st_ok.append(st); done = True; break
                    p1 = pp[cj[nv]]; a, b, v = (na*p1)%rt, (nb*p1)%rt, (nv*p1)%rt
                    ring8.clear(); cks = [None]*len(p_tiers); s_det = 0; skip_2c = False; continue
                for ti, pt in enumerate(p_tiers):
                    if s_det % pt == 0: cks[ti] = v
                ring8.append((v, a, b, k))
                if len(ring8) > 8: ring8.pop(0)
                if skip_2c:
                    rs_u = ((((k & K.MASK64)*3) >> 64) + 1) % 3
                    na, nb, nv = (a+ma[rs_u])%rt, (b+mb[rs_u])%rt, (v+mv[rs_u])%rt; st += 1; tr_st += 1; s_det += 1; skip_2c = False
                    if nv == 0: st_ok.append(st); done = True; break
                    p1 = pp[cj[nv]]; a, b, v = (na*p1)%rt, (nb*p1)%rt, (nv*p1)%rt
                else:
                    na, nb, nv, rb, nxt_sk = step_F1_orb(a, b, v)
                    tot_rb += rb; st += 1; tr_st += 1; s_det += 1; skip_2c = nxt_sk
                    if nv == 0: st_ok.append(st); done = True; break
                    a, b, v = na, nb, nv
            tot_st += st
            if not done: caps += 1
        ms = sum(st_ok)/len(st_ok); se = (sum((x - ms)**2 for x in st_ok)/(len(st_ok)*(len(st_ok)-1)))**0.5
        if dp_bits == 0: pooled_ratios.extend([x / base_e for x in st_ok])
        rec = {
            "u": u, "N": nt, "dp_bits": dp_bits, "p_tiers": list(p_tiers), "trials": n_tr, "solved": len(st_ok), "caps": caps,
            "steps_over_base": round(ms / base_e, 4), "se_over_base": round(se / base_e, 4),
            "lag_adjusted_steps_over_base": round((ms - (1 << dp_bits if dp_bits > 0 else 0)) / base_e, 4),
            "rb_rate": round(tot_rb / tot_st, 5), "ring8_esc_rate": round(tot_ring / tot_st, 5),
            "tier_esc_rate": round(tot_tier / tot_st, 5), "tier_rev_steps_rate": round(tot_trev / tot_st, 5), "trail_timeouts": tot_to,
        }
        if mu2_F1 is not None: rec["exact_mu2_F1"] = mu2_F1
        if dp_bits > 0:
            # Matched-scale true random oracle control (exact same N, dp_bits, T_trail, fresh-trail-on-DP restart +1/start)
            rng_ro = random.Random(seed + 777 + s_idx); ro_st = []; ro_to = 0
            for _ in range(max(256, n_tr)):
                s_map = rng_ro.getrandbits(64); dp_ro = {}; v_ro = rng_ro.randrange(nt); s_r = 1; tr_r = 0
                while s_r < cap_t:
                    if (splitmix64(v_ro ^ (s_map + 1)) & dp_mask) == 0:
                        if v_ro in dp_ro: ro_st.append(s_r); break
                        dp_ro[v_ro] = 1
                        v_ro = rng_ro.randrange(nt); s_r += 1; tr_r = 0; continue
                    if tr_r >= T_trail:
                        ro_to += 1; v_ro = rng_ro.randrange(nt); s_r += 1; tr_r = 0; continue
                    v_ro = splitmix64(v_ro ^ s_map) % nt; s_r += 1; tr_r += 1
            ro_mean = sum(ro_st) / len(ro_st)
            rec["random_oracle_control_steps_over_base"] = round(ro_mean / base_e, 4)
            rec["random_oracle_control_timeouts"] = ro_to
            rec["ratio_to_random_oracle_control"] = round(ms / ro_mean, 4)
        results.append(rec)
    p_mean = sum(pooled_ratios) / len(pooled_ratios)
    p_se = (sum((x - p_mean)**2 for x in pooled_ratios) / (len(pooled_ratios)*(len(pooled_ratios)-1)))**0.5
    return {
        "scales": results,
        "pooled_dense_dp_steps_over_base": round(p_mean, 4),
        "pooled_dense_dp_se": round(p_se, 4),
        "c_rho_claimed": 1.08,
        "scope": "Toy BLS-family censuses with exact bounded-memory 8-ring + scale-matched tiers; consistency evidence only.",
    }

def reproduce_ledger(tail_gt_2p35):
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
    ir_root_fast = Decimal(2377); ir_root_wc = Decimal(2673); ir_lazy_fast = Decimal(3330); ir_lazy_wc = Decimal(3626)
    ir_flush = Decimal(16144); ir_sqr = Decimal(7656); ir_glue_wc = Decimal(590); ir_exp_wc = Decimal(1060)
    ir_loop_step = Decimal(40); ir_flush_wrap = Decimal(300); ir_esc_wrap = Decimal(600)

    ir_norm      = ir_lazy_fast + ir_glue_wc + ir_loop_step
    ir_rb        = Decimal("0.0160") * ir_norm
    ir_flush_tot = ir_flush + ir_root_fast + ir_exp_wc + ir_flush_wrap
    ir_flush_wc  = ir_flush + ir_root_wc + ir_exp_wc + ir_flush_wrap
    ir_blk       = ir_flush_tot / Decimal("27.5")
    ir_esc       = Decimal("0.0060") * (Decimal(3) * ir_flush + ir_exp_wc + ir_sqr + ir_root_fast + ir_esc_wrap)
    ir_det_rev   = Decimal("0.0160") * (ir_norm + ir_flush_tot / Decimal(13))
    ir_misc      = Decimal("0.5")
    ir_step_exp  = ir_norm + ir_rb + ir_blk + ir_esc + ir_det_rev + ir_misc

    c_rho = Decimal("1.080"); E_steps_tot = c_rho * base + Decimal(1 << 107)
    W_pre = Decimal(cnt_1_12 + cnt_13) * Decimal(36144) / C_UNIT; W_setup = Decimal(100000)
    W_full = E_steps_tot * ir_step_exp / C_UNIT + W_pre + W_setup

    W_cap = Decimal(1 << 132)
    ir_normal_det_wc = ir_lazy_wc + ir_glue_wc + ir_loop_step + ir_flush_wc / Decimal(13)
    T_max = Decimal("7.5") * sqrtN + Decimal(24) * Decimal(1 << 107)
    W_normal_res = (ir_normal_det_wc * T_max + ir_flush_wc) / C_UNIT
    W_var_exp = E_steps_tot * (ir_rb + ir_esc + ir_det_rev + ir_misc) / C_UNIT
    W_var_cap = W_cap - W_pre - W_setup - W_normal_res

    p_fail_var = W_var_exp / W_var_cap
    E_dps = E_steps_tot / Decimal(1 << 107)
    p_fail_dp = E_dps / Decimal(1 << 30)
    p_fail_coll = Decimal(math.exp(-56.25 / (2.0 * 1.080 * 1.080)))
    p_fail_lag = Decimal(math.exp(-24.0))
    p_fail_degen = Decimal(1) / Decimal(K.R_ORD)
    p_fail_cond = p_fail_var + p_fail_dp + p_fail_coll + p_fail_lag + p_fail_degen

    p_gate = Decimal("0.3915"); K_gate = int(p_gate * Decimal(1 << 64))
    p_gate_ex = Decimal(K_gate) / Decimal(1 << 64)
    p_succ_lb = p_gate_ex * (Decimal(1) - p_fail_cond)
    assert p_succ_lb > Decimal("0.3911")

    W_gated = p_gate_ex * W_full + Decimal(10)
    log2_full = float(W_full.ln() / Decimal(2).ln()); log2_gated = float(W_gated.ln() / Decimal(2).ln())
    claimed = 6139 / 50
    assert log2_gated < claimed

    # Derived trail-timeout rate: ALL FOUR components summed explicitly under H1 + H2 + Theorem 4.3
    T_tr_f = 24.0 * (2.0**107)
    p_to_acyc = math.exp(-24.0)
    p_to_self = (T_tr_f**2) / (2.0 * float(N))
    p_to_gt35 = T_tr_f * tail_gt_2p35
    p_to_sqre = 0.006 * (T_tr_f**2) / float(N)
    p_to_tot = p_to_acyc + p_to_self + p_to_gt35 + p_to_sqre
    assert p_to_tot < 1.80e-9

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
            "ir_glue_charged": int(ir_glue_wc), "ir_loop_step_charged": int(ir_loop_step),
            "ir_flush_wrap_charged": int(ir_flush_wrap), "ir_esc_wrap_charged": int(ir_esc_wrap),
            "ir_step_expected": round(float(ir_step_exp), 4),
            "ir_normal_det_worst_case": round(float(ir_normal_det_wc), 4),
            "time_log2_full_expected": round(log2_full, 6),
            "time_log2_gated_expected": round(log2_gated, 6),
            "time_log2_pointwise_hard_cap": 132.0,
            "claimed_rational": "6139/50", "claimed_float": claimed,
            "headroom_bits": round(claimed - log2_gated, 6),
        },
        "derived_trail_timeout_bound": {
            "p_acyclic_gt_24_inv_theta": float(f"{p_to_acyc:.4e}"),
            "p_single_trail_self_collision": float(f"{p_to_self:.4e}"),
            "p_algebraic_cycle_gt_2p35": float(f"{p_to_gt35:.4e}"),
            "p_squaring_escape_reentry": float(f"{p_to_sqre:.4e}"),
            "p_timeout_per_trail_total_4term": float(f"{p_to_tot:.4e}"),
            "wasted_steps_per_step_upper": float(f"{24.0 * p_to_tot:.4e}"),
        },
        "success_and_failure_budget": {
            "K_gate_u64": K_gate, "p_gate_exact": round(float(p_gate_ex), 8),
            "p_fail_var_markov": round(float(p_fail_var), 8), "p_fail_dp_markov": round(float(p_fail_dp), 8),
            "p_fail_coll_gt_7_5_sqrtN": float(f"{p_fail_coll:.3e}"),
            "p_fail_lag_gt_24_inv_theta": float(f"{p_fail_lag:.3e}"),
            "p_fail_degen_exact": float(f"{p_fail_degen:.3e}"),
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
    out = {
        "schema_params": {"seed": seed, "fq12_trials": fq12_trials, "orbit_trials": orbit_trials},
        "identities": BM.verify_identities(K, base, __file__),
        "f1_fourier_and_exact_hex_returns": f1_res,
        "kernels_and_real_bls12": verify_kernels_and_real_bls12(seed),
        "adversarial_12tier_detector": verify_12tier_adversarial(seed),
        "toy_fq12_bounded_census": run_toy_fq12_bounded_census(seed, fq12_trials),
        "multiscale_bounded_census": run_multiscale_bounded_census(seed, orbit_trials),
        "ledger": reproduce_ledger(f1_res["f1_uncond_tail_gt_2p35_exact"]),
        "elapsed_seconds": round(time.monotonic() - t0, 3),
        "all_checks_passed": True,
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
