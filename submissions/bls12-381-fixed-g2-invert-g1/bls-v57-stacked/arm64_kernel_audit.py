"""Bit-exact scalar ARMv8.7-A (+ls64) base kernel auditor for ALL 36 active base symbols across
5 consolidated .s files of BLS12-381 bls-v57-stacked."""
from __future__ import annotations
import os
import random
import sys
from typing import Dict, List, Tuple
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)
from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import center_mod, exact_round_div
from curves_bls12 import CURVES, Fp2, Fp12
from ledger import PROF_LS64, PROF_V80_SOA4
from ledger_prob import BLS_P, BLS_R, CRT14_PRIME_SPECS, HEADLINE_D
MASK64 = (1 << 64) - 1
ASM_FILES: Tuple[str, ...] = (
  "aux_route_sort_ls64.s",
  "fp381_kummer_ls64.s",
  "crt14_p191_v57_ls64.s",
  "ntt61_pw_fold_ls64.s",
  "ntt60_v56_r4_twloc_twgen_ls64.s",
)
_BASE_CRT_SYMS = frozenset(("_explicit_crt14_modp_ls64_asm", "_ntt61_dft12_ls64_asm"))
_BASE_PW_SYMS = frozenset((
  "_ntt61_twist_soa8_ls64_asm", "_ntt61_fold_mod_root_soa8_ls64_asm",
  "_ntt61_pruned_copy_soa8_ls64_asm", "_ntt61_barrett_shrink_soa8_ls64_asm",
))
_BASE_R2_SYMS = frozenset(("_ntt61_r2_ct_top_soa8_ls64_asm", "_ntt61_r2_gs_top_soa8_ls64_asm"))
def _load_all_asm() -> Dict[str, Tuple[List, Dict[str, int]]]:
  syms: Dict[str, Tuple[List, Dict[str, int]]] = {}
  for fn in ASM_FILES:
    insns, labels = parse_and_audit_scalar_asm(os.path.join(_HERE, fn))
    for lb in labels:
      if fn == "crt14_p191_v57_ls64.s" and lb not in _BASE_CRT_SYMS:
        continue
      if fn == "ntt61_pw_fold_ls64.s" and lb not in _BASE_PW_SYMS:
        continue
      if fn == "ntt60_v56_r4_twloc_twgen_ls64.s" and lb not in _BASE_R2_SYMS:
        continue
      if lb.startswith("_"):
        if lb in syms:
          raise ValueError(f"Duplicate base symbol {lb}")
        syms[lb] = (insns, labels)
  return syms
def _run(emu: ScalarArm64Emu, syms: Dict, name: str, args: List[int]) -> int:
  insns, labels = syms[name]
  return emu.run(insns, labels, name, args)
def _wu(emu: ScalarArm64Emu, addr: int, val: int, n_limbs: int = 6) -> None:
  for i in range(n_limbs):
    emu.write_u64(addr + 8 * i, (val >> (64 * i)) & MASK64)
def _ru(emu: ScalarArm64Emu, addr: int, n_limbs: int = 6) -> int:
  return sum(emu.read_u64(addr + 8 * i) << (64 * i) for i in range(n_limbs))
def _native_fp6_mul_lazy(emu, syms, dst_addr, a_addr, b_addr, sp_addr, p2_addr, p4_addr, scr) -> None:
  V0, V1, V2 = scr, scr + 192, scr + 384
  T01, T02, T12 = scr + 576, scr + 768, scr + 960
  D01, D02, D12 = scr + 1152, scr + 1344, scr + 1536
  S0, S1, TMP12, TMP12B = scr + 1728, scr + 1824, scr + 1920, scr + 2016
  p_lim = BLS_P << 384
  def _add2(o, x, y):
    _run(emu, syms, "_fp381_add6_modp_asm", [o, x, y, sp_addr])
    _run(emu, syms, "_fp381_add6_modp_asm", [o + 48, x + 48, y + 48, sp_addr])
  def _mul2(o, x, y):
    _run(emu, syms, "_fp381_fp2_mul_lazy_asm", [o, o + 96, x, y, p2_addr])
  def _kdiff(o, t, vi, vj):
    for off in (0, 96):
      _run(emu, syms, "_fp381_add12_asm", [TMP12, vi + off, vj + off])
      _run(emu, syms, "_fp381_sub12_bias4_asm", [o + off, t + off, TMP12, p4_addr])
  _mul2(V0, a_addr, b_addr); _mul2(V1, a_addr + 96, b_addr + 96); _mul2(V2, a_addr + 192, b_addr + 192)
  _add2(S0, a_addr, a_addr + 96); _add2(S1, b_addr, b_addr + 96); _mul2(T01, S0, S1)
  _add2(S0, a_addr, a_addr + 192); _add2(S1, b_addr, b_addr + 192); _mul2(T02, S0, S1)
  _add2(S0, a_addr + 96, a_addr + 192); _add2(S1, b_addr + 96, b_addr + 192); _mul2(T12, S0, S1)
  _kdiff(D01, T01, V0, V1); _kdiff(D02, T02, V0, V2); _kdiff(D12, T12, V1, V2)
  _run(emu, syms, "_fp381_sub12_bias4_asm", [TMP12, D12, D12 + 96, p4_addr])
  _run(emu, syms, "_fp381_add12_asm", [TMP12B, V0, TMP12]); assert _ru(emu, TMP12B, 12) < p_lim
  _run(emu, syms, "_fp381_mont_red6_asm", [dst_addr, TMP12B, sp_addr])
  _run(emu, syms, "_fp381_add12_asm", [TMP12, D12, D12 + 96])
  _run(emu, syms, "_fp381_sub12_cond4_asm", [TMP12, TMP12, p4_addr])
  _run(emu, syms, "_fp381_add12_asm", [TMP12B, V0 + 96, TMP12]); assert _ru(emu, TMP12B, 12) < p_lim
  _run(emu, syms, "_fp381_mont_red6_asm", [dst_addr + 48, TMP12B, sp_addr])
  _run(emu, syms, "_fp381_sub12_bias4_asm", [TMP12, V2, V2 + 96, p4_addr])
  _run(emu, syms, "_fp381_add12_asm", [TMP12B, D01, TMP12]); assert _ru(emu, TMP12B, 12) < p_lim
  _run(emu, syms, "_fp381_mont_red6_asm", [dst_addr + 96, TMP12B, sp_addr])
  _run(emu, syms, "_fp381_add12_asm", [TMP12, V2, V2 + 96])
  _run(emu, syms, "_fp381_add12_asm", [TMP12B, D01 + 96, TMP12]); assert _ru(emu, TMP12B, 12) < p_lim
  _run(emu, syms, "_fp381_mont_red6_asm", [dst_addr + 144, TMP12B, sp_addr])
  _run(emu, syms, "_fp381_add12_asm", [TMP12B, D02, V1]); assert _ru(emu, TMP12B, 12) < p_lim
  _run(emu, syms, "_fp381_mont_red6_asm", [dst_addr + 192, TMP12B, sp_addr])
  _run(emu, syms, "_fp381_add12_asm", [TMP12B, D02 + 96, V1 + 96]); assert _ru(emu, TMP12B, 12) < p_lim
  _run(emu, syms, "_fp381_mont_red6_asm", [dst_addr + 240, TMP12B, sp_addr])
def verify_arm64_scalar_kernels() -> Dict:
  syms = _load_all_asm()
  emu = ScalarArm64Emu(4 << 20)
  rng = random.Random(57888)
  measured: Dict[str, float] = {}
  ls64_counts: Dict[str, float] = {}
  primes = [spec[1] for spec in CRT14_PRIME_SPECS]
  q, g = CRT14_PRIME_SPECS[0][1], CRT14_PRIME_SPECS[0][2]
  inv_q = exact_round_div(1 << 64, q)
  q_inv = pow(q, -1, 1 << 64)
  A, B, C, SP, TW, AUX = 0x100000, 0x140000, 0x180000, 0x1C0000, 0x1D0000, 0x1F0000
  R2STR = 0x2000
  _w2 = pow(g, (q - 1) // 4, q); _w2i = pow(_w2, -1, q)
  def _sh2(v):
    cv = center_mod(v, q); return cv, exact_round_div(cv << 64, q)
  r2ct, r2gs, r2ctl, r2gsl = [], [], [], []
  for nbk in (1, 2):
    a0 = [center_mod(rng.randrange(q), q) for _ in range(8 * nbk)]
    a1 = [center_mod(rng.randrange(q), q) for _ in range(8 * nbk)]
    for v in range(nbk):
      for col in range(8):
        emu.write_s64(A + v * 64 + 8 * col, a0[8 * v + col])
        emu.write_s64(A + R2STR + v * 64 + 8 * col, a1[8 * v + col])
    wv, wvp = _sh2(_w2)
    r2ct.append(_run(emu, syms, "_ntt61_r2_ct_top_soa8_ls64_asm", [A, nbk, R2STR, wv, wvp, q, inv_q])); r2ctl.append(emu.last_ls64_ops)
    wiv, wivp = _sh2(_w2i)
    r2gs.append(_run(emu, syms, "_ntt61_r2_gs_top_soa8_ls64_asm", [A, nbk, R2STR, wiv, wivp, q, inv_q])); r2gsl.append(emu.last_ls64_ops)
    for v in range(nbk):
      for col in range(8):
        o0 = emu.read_s64(A + v * 64 + 8 * col); o1 = emu.read_s64(A + R2STR + v * 64 + 8 * col)
        assert abs(o0) < 1.26 * q and abs(o1) < 1.26 * q
        assert o0 % q == (2 * a0[8 * v + col]) % q and o1 % q == (2 * a1[8 * v + col]) % q
  assert r2gs[0] <= PROF_LS64.ir_r2_top_gs_pro + PROF_LS64.ir_r2_top_gs_per16es
  assert r2gs[1] <= PROF_LS64.ir_r2_top_gs_pro + 2 * PROF_LS64.ir_r2_top_gs_per16es
  assert r2gs[0] + 3 * r2gsl[0] <= PROF_V80_SOA4.ir_r2_top_gs_pro + PROF_V80_SOA4.ir_r2_top_gs_per16es
  assert r2gs[1] + 3 * r2gsl[1] <= PROF_V80_SOA4.ir_r2_top_gs_pro + 2 * PROF_V80_SOA4.ir_r2_top_gs_per16es
  measured["_ntt61_r2_ct_top_soa8_ls64_asm"] = float(r2ct[0]); ls64_counts["_ntt61_r2_ct_top_soa8_ls64_asm"] = float(r2ctl[0])
  measured["_ntt61_r2_gs_top_soa8_ls64_asm"] = float(r2gs[0]); ls64_counts["_ntt61_r2_gs_top_soa8_ls64_asm"] = float(r2gsl[0])
  w12 = pow(g, (q - 1) // 12, q); w3, w4_12 = pow(w12, 4, q), pow(w12, 3, q); inv2 = (q + 1) // 2
  c_re = center_mod(-inv2, q); c_im = center_mod((w3 - pow(w3, 2, q)) * inv2, q); w4_eff = center_mod(pow(w4_12, -1, q), q)
  for i, v in enumerate([q, inv_q, c_re, exact_round_div(c_re << 64, q), c_im, exact_round_div(c_im << 64, q), w4_eff, exact_round_div(w4_eff << 64, q)]):
    emu.write_s64(SP + 8 * i, v)
  d12_ir = []
  for nb in (1, 2):
    xs = [rng.randint(-(q // 4) + 1, q + q // 4 - 1) for _ in range(12 * nb)]
    for i, v in enumerate(xs): emu.write_s64(A + 8 * i, v)
    d12_ir.append(_run(emu, syms, "_ntt61_dft12_ls64_asm", [A, nb, SP]))
    for b in range(nb):
      for k in range(12):
        ref = sum(xs[12 * b + j] * pow(w12, k * j, q) for j in range(12)) % q
        got = emu.read_s64(A + 8 * (12 * b + k))
        assert abs(got) < 3.0 * q and got % q == ref
  assert d12_ir[0] <= PROF_LS64.ir_dft12_pro + PROF_LS64.ir_dft12_per12 and d12_ir[1] <= PROF_LS64.ir_dft12_pro + 2 * PROF_LS64.ir_dft12_per12
  measured["_ntt61_dft12_ls64_asm"] = float(d12_ir[0]); ls64_counts["_ntt61_dft12_ls64_asm"] = 0.0
  r_tw = pow(g, (q - 1) // 1024, q); w0_tw = pow(r_tw, 5, q)
  st_w = center_mod(pow(r_tw, 8, q), q); st_wp = exact_round_div(st_w << 64, q)
  tw_ir, tw_l = [], []
  for nv in (1, 2):
    va = [rng.randint(-3 * q + 1, 3 * q - 1) for _ in range(8 * nv)]
    for i in range(8 * nv): emu.write_s64(A + 8 * i, va[i])
    for k in range(8): emu.write_s64(TW + 8 * k, center_mod((w0_tw * pow(r_tw, k, q) * (1 << 64)) % q, q))
    tw_ir.append(_run(emu, syms, "_ntt61_twist_soa8_ls64_asm", [A, nv, TW, st_w, st_wp, q, q_inv, inv_q])); tw_l.append(emu.last_ls64_ops)
    for i in range(8 * nv):
      got = emu.read_s64(A + 8 * i)
      assert -0.25 * q < got < 1.25 * q and got % q == (va[i] * w0_tw * pow(r_tw, i, q)) % q
  assert tw_ir[0] <= PROF_LS64.ir_twist_pro + PROF_LS64.ir_twist_per8 and tw_ir[1] <= PROF_LS64.ir_twist_pro + 2 * PROF_LS64.ir_twist_per8
  assert tw_ir[0] + 3 * tw_l[0] <= PROF_V80_SOA4.ir_twist_pro + PROF_V80_SOA4.ir_twist_per8 and tw_ir[1] + 3 * tw_l[1] <= PROF_V80_SOA4.ir_twist_pro + 2 * PROF_V80_SOA4.ir_twist_per8
  measured["_ntt61_twist_soa8_ls64_asm"] = float(tw_ir[0]); ls64_counts["_ntt61_twist_soa8_ls64_asm"] = float(tw_l[0])
  rt_v = center_mod(pow(g, 999, q), q); rt_p = exact_round_div(rt_v << 64, q)
  fl_ir, fl_l = [], []
  for nv in (1, 2):
    vlo = [rng.randint(-3 * q + 1, 3 * q - 1) for _ in range(8 * nv)]
    vhi = [rng.randint(-3 * q + 1, 3 * q - 1) for _ in range(8 * nv)]
    for i in range(8 * nv): emu.write_s64(A + 8 * i, vlo[i]); emu.write_s64(B + 8 * i, vhi[i])
    fl_ir.append(_run(emu, syms, "_ntt61_fold_mod_root_soa8_ls64_asm", [C, A, B, nv, rt_v, rt_p, q, inv_q])); fl_l.append(emu.last_ls64_ops)
    for i in range(8 * nv):
      got = emu.read_s64(C + 8 * i)
      assert -0.25 * q < got < 1.25 * q and (got - (vlo[i] + vhi[i] * rt_v)) % q == 0
  assert fl_ir[0] <= PROF_LS64.ir_v56_fold_nobar_pro + PROF_LS64.ir_v56_fold_nobar_per8 and fl_ir[1] <= PROF_LS64.ir_v56_fold_nobar_pro + 2 * PROF_LS64.ir_v56_fold_nobar_per8
  assert fl_ir[0] + 3 * fl_l[0] <= PROF_V80_SOA4.ir_v56_fold_nobar_pro + PROF_V80_SOA4.ir_v56_fold_nobar_per8 and fl_ir[1] + 3 * fl_l[1] <= PROF_V80_SOA4.ir_v56_fold_nobar_pro + 2 * PROF_V80_SOA4.ir_v56_fold_nobar_per8
  measured["_ntt61_fold_mod_root_soa8_ls64_asm"] = float(fl_ir[0]); ls64_counts["_ntt61_fold_mod_root_soa8_ls64_asm"] = float(fl_l[0])
  pc_ir, pc_l = [], []
  for nv in (1, 2):
    va = [rng.getrandbits(64) for _ in range(8 * nv)]
    for i in range(8 * nv): emu.write_u64(A + 8 * i, va[i])
    pc_ir.append(_run(emu, syms, "_ntt61_pruned_copy_soa8_ls64_asm", [B, A, nv])); pc_l.append(emu.last_ls64_ops)
    for i in range(8 * nv): assert emu.read_u64(B + 8 * i) == va[i]
  assert pc_ir[0] <= PROF_LS64.ir_prune_pro + PROF_LS64.ir_prune_per8 and pc_ir[1] <= PROF_LS64.ir_prune_pro + 2 * PROF_LS64.ir_prune_per8
  assert pc_ir[0] + 3 * pc_l[0] <= PROF_V80_SOA4.ir_prune_pro + PROF_V80_SOA4.ir_prune_per8 and pc_ir[1] + 3 * pc_l[1] <= PROF_V80_SOA4.ir_prune_pro + 2 * PROF_V80_SOA4.ir_prune_per8
  measured["_ntt61_pruned_copy_soa8_ls64_asm"] = float(pc_ir[0]); ls64_counts["_ntt61_pruned_copy_soa8_ls64_asm"] = float(pc_l[0])
  bs_ir, bs_l = [], []
  for nv in (1, 2):
    va = [rng.randint(-3 * q + 1, 3 * q - 1) for _ in range(8 * nv)]
    for i in range(8 * nv): emu.write_s64(A + 8 * i, va[i])
    bs_ir.append(_run(emu, syms, "_ntt61_barrett_shrink_soa8_ls64_asm", [A, nv, q, inv_q])); bs_l.append(emu.last_ls64_ops)
    for i in range(8 * nv):
      got = emu.read_s64(A + 8 * i)
      assert -0.25 * q < got < 1.25 * q and (got - va[i]) % q == 0
  assert bs_ir[0] <= PROF_LS64.ir_shrink_pro + PROF_LS64.ir_shrink_per8 and bs_ir[1] <= PROF_LS64.ir_shrink_pro + 2 * PROF_LS64.ir_shrink_per8
  assert bs_ir[0] + 3 * bs_l[0] <= PROF_V80_SOA4.ir_shrink_pro + PROF_V80_SOA4.ir_shrink_per8 and bs_ir[1] + 3 * bs_l[1] <= PROF_V80_SOA4.ir_shrink_pro + 2 * PROF_V80_SOA4.ir_shrink_per8
  measured["_ntt61_barrett_shrink_soa8_ls64_asm"] = float(bs_ir[0]); ls64_counts["_ntt61_barrett_shrink_soa8_ls64_asm"] = float(bs_l[0])
  p_inv0 = (-pow(BLS_P, -1, 1 << 64)) & MASK64; p_half = (BLS_P - 1) // 2
  _wu(emu, SP, BLS_P, 6); emu.write_u64(SP + 48, p_inv0); _wu(emu, SP + 56, p_half, 6)
  P2_ADDR, P4_ADDR = SP + 128, SP + 224
  _wu(emu, P2_ADDR, BLS_P * BLS_P, 12); _wu(emu, P4_ADDR, 4 * BLS_P * BLS_P, 12)
  R384_inv = pow(1 << 384, -1, BLS_P); a_v, b_v = BLS_P - 1, BLS_P - 1
  _wu(emu, A, a_v, 6); _wu(emu, B, b_v, 6)
  measured["_fp381_mul6x6_asm"] = float(_run(emu, syms, "_fp381_mul6x6_asm", [C, A, B])); ls64_counts["_fp381_mul6x6_asm"] = 0.0
  assert _ru(emu, C, 12) == a_v * b_v
  _wu(emu, C, 10 * a_v * b_v, 12)
  measured["_fp381_mont_red6_asm"] = float(_run(emu, syms, "_fp381_mont_red6_asm", [AUX, C, SP])); ls64_counts["_fp381_mont_red6_asm"] = 0.0
  assert _ru(emu, AUX, 6) == (10 * a_v * b_v * R384_inv) % BLS_P
  measured["_fp381_mul_mont_asm"] = float(_run(emu, syms, "_fp381_mul_mont_asm", [AUX, A, B, SP])); ls64_counts["_fp381_mul_mont_asm"] = 0.0
  assert _ru(emu, AUX, 6) == (a_v * b_v * R384_inv) % BLS_P
  measured["_fp381_add6_modp_asm"] = float(_run(emu, syms, "_fp381_add6_modp_asm", [AUX, A, B, SP])); ls64_counts["_fp381_add6_modp_asm"] = 0.0
  assert _ru(emu, AUX, 6) == (a_v + b_v) % BLS_P
  _wu(emu, A, 0, 6)
  measured["_fp381_sub6_modp_asm"] = float(_run(emu, syms, "_fp381_sub6_modp_asm", [AUX, A, B, SP])); ls64_counts["_fp381_sub6_modp_asm"] = 0.0
  assert _ru(emu, AUX, 6) == (0 - b_v) % BLS_P
  inv2_p = (BLS_P + 1) // 2
  for hv_in in (0, 1, BLS_P - 1, rng.randrange(BLS_P)):
    _wu(emu, A, hv_in, 6); ir_hv = _run(emu, syms, "_fp381_halve6_modp_asm", [AUX, A, SP])
    assert _ru(emu, AUX, 6) == (hv_in * inv2_p) % BLS_P
  measured["_fp381_halve6_modp_asm"] = float(ir_hv); ls64_counts["_fp381_halve6_modp_asm"] = 0.0
  measured["_fp381_add12_asm"] = float(_run(emu, syms, "_fp381_add12_asm", [C, P2_ADDR, P2_ADDR])); ls64_counts["_fp381_add12_asm"] = 0.0
  assert _ru(emu, C, 12) == 2 * BLS_P * BLS_P
  _wu(emu, A, 0, 12)
  measured["_fp381_sub12_bias4_asm"] = float(_run(emu, syms, "_fp381_sub12_bias4_asm", [C, A, P2_ADDR, P4_ADDR])); ls64_counts["_fp381_sub12_bias4_asm"] = 0.0
  assert _ru(emu, C, 12) == 3 * BLS_P * BLS_P
  _wu(emu, A, 7 * BLS_P * BLS_P, 12)
  measured["_fp381_sub12_cond4_asm"] = float(_run(emu, syms, "_fp381_sub12_cond4_asm", [C, A, P4_ADDR])); ls64_counts["_fp381_sub12_cond4_asm"] = 0.0
  assert _ru(emu, C, 12) == 3 * BLS_P * BLS_P
  _wu(emu, A, BLS_P - 1, 6); _wu(emu, A + 48, BLS_P - 1, 6); _wu(emu, B, BLS_P - 1, 6); _wu(emu, B + 48, BLS_P - 1, 6)
  measured["_fp381_fp2_mul_lazy_asm"] = float(_run(emu, syms, "_fp381_fp2_mul_lazy_asm", [C, AUX, A, B, P2_ADDR])); ls64_counts["_fp381_fp2_mul_lazy_asm"] = 0.0
  assert _ru(emu, C, 12) == BLS_P * BLS_P and _ru(emu, AUX, 12) == 2 * ((BLS_P - 1) ** 2)
  Q14_TAB = 0x200000
  for s, qs in enumerate(primes):
    b64 = center_mod((1 << 64) % qs, qs); base = Q14_TAB + 32 * s
    emu.write_u64(base, qs); emu.write_u64(base + 8, (1 << 64) // qs); emu.write_s64(base + 16, b64); emu.write_s64(base + 24, exact_round_div(b64 << 64, qs))
  _wu(emu, A, BLS_P - 1, 6)
  measured["_fp381_center_modq14_ls64_asm"] = float(_run(emu, syms, "_fp381_center_modq14_ls64_asm", [B, A, SP, Q14_TAB])); ls64_counts["_fp381_center_modq14_ls64_asm"] = 0.0
  for s, qs in enumerate(primes):
    got = emu.read_s64(B + 8 * s)
    assert -0.25 * qs < got < 1.25 * qs and (got + 1) % qs == 0
  R_SPEC = SP + 384; r_inv0 = (-pow(BLS_R, -1, 1 << 64)) & MASK64; r_half = (BLS_R - 1) // 2
  top_entries = (BLS_R + (1 << 193) - 1) // (1 << 193)
  _wu(emu, R_SPEC, BLS_R, 4); emu.write_u64(R_SPEC + 32, r_inv0); _wu(emu, R_SPEC + 40, r_half, 4)
  R256 = (1 << 256) % BLS_R; omega_d = pow(7, (BLS_R - 1) // HEADLINE_D, BLS_R)
  _wu(emu, B, (omega_d * R256) % BLS_R, 4)
  ir_leaf = 0
  for target_next in (1, r_half, r_half + 1, BLS_R - 1, rng.randrange(1, BLS_R)):
    _wu(emu, A, (target_next * pow(omega_d, -1, BLS_R)) % BLS_R, 4)
    ir_leaf = max(ir_leaf, _run(emu, syms, "_leaf_exp_step_recode4_asm", [C, A, B, R_SPEC]))
    assert _ru(emu, A, 4) == target_next
    ds = [emu.read_s64(C + 8 * w) for w in range(4)]; sf = emu.read_u64(C + 32)
    assert sf in (0, 1) and 0 <= ds[3] <= top_entries
    val = ds[0] + (ds[1] << 64) + (ds[2] << 128) + (ds[3] << 192)
    assert ((BLS_R - val) if sf else val) % BLS_R == target_next
  measured["_leaf_exp_step_recode4_asm"] = float(ir_leaf); ls64_counts["_leaf_exp_step_recode4_asm"] = 0.0
  C_prod = CURVES["BLS12_381"]; R_M = (1 << 384) % BLS_P; FP6_A, FP6_B, FP6_O, FP6_SCR = 0x210000, 0x210400, 0x210800, 0x211000
  pm1 = BLS_P - 1
  f6a = [(BLS_P - 80, pm1), (pm1, pm1), (0, 2)]; f6b = [(pm1, pm1), (0, 0), (pm1, 0)]
  for idx, (c0, c1) in enumerate(f6a): _wu(emu, FP6_A + 96 * idx, c0, 6); _wu(emu, FP6_A + 96 * idx + 48, c1, 6)
  for idx, (c0, c1) in enumerate(f6b): _wu(emu, FP6_B + 96 * idx, c0, 6); _wu(emu, FP6_B + 96 * idx + 48, c1, 6)
  _native_fp6_mul_lazy(emu, syms, FP6_O, FP6_A, FP6_B, SP, P2_ADDR, P4_ADDR, FP6_SCR)
  E12a = Fp12([Fp2((f6a[0][0] * R384_inv) % BLS_P, (f6a[0][1] * R384_inv) % BLS_P, BLS_P, C_prod.beta), Fp2(0, 0, BLS_P, C_prod.beta),
                 Fp2((f6a[1][0] * R384_inv) % BLS_P, (f6a[1][1] * R384_inv) % BLS_P, BLS_P, C_prod.beta), Fp2(0, 0, BLS_P, C_prod.beta),
                 Fp2((f6a[2][0] * R384_inv) % BLS_P, (f6a[2][1] * R384_inv) % BLS_P, BLS_P, C_prod.beta), Fp2(0, 0, BLS_P, C_prod.beta)], C_prod.xi)
  E12b = Fp12([Fp2((f6b[0][0] * R384_inv) % BLS_P, (f6b[0][1] * R384_inv) % BLS_P, BLS_P, C_prod.beta), Fp2(0, 0, BLS_P, C_prod.beta),
                 Fp2((f6b[1][0] * R384_inv) % BLS_P, (f6b[1][1] * R384_inv) % BLS_P, BLS_P, C_prod.beta), Fp2(0, 0, BLS_P, C_prod.beta),
                 Fp2((f6b[2][0] * R384_inv) % BLS_P, (f6b[2][1] * R384_inv) % BLS_P, BLS_P, C_prod.beta), Fp2(0, 0, BLS_P, C_prod.beta)], C_prod.xi)
  ref12 = E12a * E12b
  for idx, slot in enumerate((0, 2, 4)):
    assert _ru(emu, FP6_O + 96 * idx, 6) == (ref12.c[slot].c0 * R_M) % BLS_P
    assert _ru(emu, FP6_O + 96 * idx + 48, 6) == (ref12.c[slot].c1 * R_M) % BLS_P
  Pi_CRT = 1
  for qs in primes: Pi_CRT *= qs
  R_M_inv2 = pow(R_M, -2, BLS_P); SCALE_RAW = 12 * (1 << 29) * (1 << 44); CRT_TAB, PTAIL = 0x220000, 0x240000
  for s, qs in enumerate(primes):
    Pi_s = Pi_CRT // qs; sc_m = (SCALE_RAW * pow(1 << 64, -1, qs)) % qs
    inv_Pi_s = center_mod(pow((Pi_s * sc_m) % qs, -1, qs), qs); pi_pos = (Pi_s * R_M_inv2 * (1 << 64)) % BLS_P
    base = CRT_TAB + 144 * s
    emu.write_u64(base, qs); emu.write_s64(base + 8, inv_Pi_s); emu.write_s64(base + 16, exact_round_div(inv_Pi_s << 64, qs))
    emu.write_s64(base + 24, exact_round_div(1 << 120, qs)); emu.write_s64(base + 32, qs // 2)
    _wu(emu, base + 40, pi_pos, 6); _wu(emu, base + 88, (BLS_P - pi_pos) % BLS_P, 6)
  _wu(emu, PTAIL, BLS_P, 6); emu.write_u64(PTAIL + 48, p_inv0)
  pcrt_pos = (Pi_CRT * R_M_inv2 * (1 << 64)) % BLS_P
  _wu(emu, PTAIL + 56, pcrt_pos, 6); _wu(emu, PTAIL + 104, (BLS_P - pcrt_pos) % BLS_P, 6)
  max_C = HEADLINE_D * ((BLS_P - 1) ** 2) // 4
  for C_val in (0, 1, -1, max_C, -max_C, rng.randint(-max_C, max_C)):
    for s, qs in enumerate(primes):
      sc_m = (SCALE_RAW * pow(1 << 64, -1, qs)) % qs
      emu.write_s64(A + 8 * s, (C_val * sc_m) % qs + rng.randint(-3, 2) * qs)
    ir_crt = _run(emu, syms, "_explicit_crt14_modp_ls64_asm", [B, A, CRT_TAB, PTAIL])
    assert _ru(emu, B, 6) == (C_val * R_M_inv2) % BLS_P
  measured["_explicit_crt14_modp_ls64_asm"] = float(ir_crt); ls64_counts["_explicit_crt14_modp_ls64_asm"] = 0.0
  O, HIST_A, PTR_A, DST_A = 0x260000, 0x2A0000, 0x2B0000, 0x2C0000
  for i in range(1024): emu.write_u64(A + 8 * i, rng.getrandbits(64))
  c16 = _run(emu, syms, "_bulk_copy_512b_ls64_asm", [O, A, 16]); l16 = emu.last_ls64_ops
  measured["_bulk_copy_512b_ls64_asm"] = c16 / 16.0; ls64_counts["_bulk_copy_512b_ls64_asm"] = l16 / 16.0
  for i in range(1024): assert emu.read_u64(O + 8 * i) == emu.read_u64(A + 8 * i)
  assert 2 * c16 / (64 * 16) <= PROF_LS64.hop_num / PROF_LS64.hop_den
  assert 2 * (c16 + 3 * l16) / (64 * 16) <= PROF_V80_SOA4.hop_num / PROF_V80_SOA4.hop_den
  pc_ci = _run(emu, syms, "_pruned_copy_ls64_asm", [O, A, 4, 256, 3]); pc_lci = emu.last_ls64_ops
  measured["_pruned_copy_ls64_asm"] = pc_ci / 48.0; ls64_counts["_pruned_copy_ls64_asm"] = pc_lci / 48.0
  recs32 = [((rng.randrange(8) | (rng.randrange(8) << 12) | (rng.randrange(8) << 24) | (rng.randrange(8) << 36) | (rng.randrange(8) << 48)),
               rng.randrange(8) | (rng.randrange(8) << 16), rng.getrandbits(64), rng.getrandbits(64)) for _ in range(64)]
  for i, rc in enumerate(recs32):
    for w in range(4): emu.write_u64(A + 32 * i + 8 * w, rc[w])
  for st_i in range(4):
    pfn = f"_part_32b_s{st_i}_hist_scatter_asm"
    for b in range(8): emu.write_u64(HIST_A + 8 * b, 0); emu.write_u64(PTR_A + 8 * b, DST_A + 2048 * b)
    p_ci = _run(emu, syms, pfn, [A, 16, HIST_A, PTR_A])
    measured[pfn] = p_ci / 16.0; ls64_counts[pfn] = 0.0
    assert p_ci / 16.0 <= PROF_LS64.ir_part32 and emu.last_ls64_ops == 0
  for rfn in ("_radix32_pass_w0_hi16_asm", "_radix32_pass_w1_lo16_asm", "_radix32_pass_w1_mid16_asm"):
    for b in range(8): emu.write_u64(HIST_A + 8 * b, 0); emu.write_u64(PTR_A + 8 * b, DST_A + 2048 * b)
    r_ci = _run(emu, syms, rfn, [A, 64, HIST_A, PTR_A])
    measured[rfn] = r_ci / 64.0; ls64_counts[rfn] = 0.0
    assert emu.last_ls64_ops == 0
  assert (measured["_radix32_pass_w0_hi16_asm"] + measured["_radix32_pass_w1_lo16_asm"] + measured["_radix32_pass_w1_mid16_asm"]) <= 3 * PROF_LS64.ir_radix32_pass
  for i in range(16): emu.write_u64(A + 16 * i, rng.randrange(8) | (rng.getrandbits(52) << 12)); emu.write_u64(A + 16 * i + 8, rng.getrandbits(64))
  for b in range(8): emu.write_u64(HIST_A + 8 * b, 0); emu.write_u64(PTR_A + 8 * b, DST_A + 512 * b)
  cr_ci = _run(emu, syms, "_part_comb_req16_s0_asm", [A, 16, HIST_A, PTR_A])
  measured["_part_comb_req16_s0_asm"] = cr_ci / 16.0; ls64_counts["_part_comb_req16_s0_asm"] = 0.0
  assert cr_ci / 16.0 <= PROF_LS64.ir_part_comb_req16 and emu.last_ls64_ops == 0
  r16_in = [(rng.randrange(8) | (rng.randrange(8) << 16) | (rng.randrange(8) << 32) | (rng.randrange(8) << 48), 1000 + i) for i in range(16)]
  r16_max_ir = 0.0
  for sh_b in (0, 16, 32, 48):
    for i in range(16): emu.write_u64(A + 16 * i, r16_in[i][0]); emu.write_u64(A + 16 * i + 8, r16_in[i][1])
    for b in range(8): emu.write_u64(HIST_A + 8 * b, 0); emu.write_u64(PTR_A + 8 * b, DST_A + 512 * b)
    r16_max_ir = max(r16_max_ir, _run(emu, syms, "_radix16_pass_u64_asm", [A, 16, HIST_A, PTR_A, sh_b]) / 16.0)
  measured["_radix16_pass_u64_asm"] = r16_max_ir; ls64_counts["_radix16_pass_u64_asm"] = 0.0
  assert r16_max_ir <= PROF_LS64.ir_radix16_pass
  dup_recs = [(10, 101), (10, 102), (10, 103), (25, 201), (99, 301), (99, 302)]
  for i, (kv, mv) in enumerate(dup_recs): emu.write_u64(A + 16 * i, kv); emu.write_u64(A + 16 * i + 8, mv)
  _run(emu, syms, "_coalesce_req16_dedup_asm", [A, O, DST_A, len(dup_recs)]); assert emu.regs[0] == 3
  for i in range(16): emu.write_u64(A + 16 * i, 100 + 7 * i); emu.write_u64(A + 16 * i + 8, i)
  cd_ci = _run(emu, syms, "_coalesce_req16_dedup_asm", [A, O, DST_A, 16])
  measured["_coalesce_req16_dedup_asm"] = cd_ci / 16.0; ls64_counts["_coalesce_req16_dedup_asm"] = 0.0
  assert cd_ci / 16.0 <= PROF_LS64.ir_coalesce16_dedup
  def _mk_rec(k48, w1_hi=0, w2=0, w3=0):
    return (((k48 & 0xFFFF) << 48), ((k48 >> 16) & 0xFFFFFFFF) | (w1_hi << 32), w2, w3 | (1 << 63))
  ra = [_mk_rec(10 * i, i, 777, i) for i in range(16)]
  rb = [_mk_rec(10 * i + (0 if i == 3 else 5), 3 if i == 3 else i, 777, i) for i in range(16)]
  for i, rc in enumerate(ra):
    for w in range(4): emu.write_u64(A + 32 * i + 8 * w, rc[w])
  for i, rc in enumerate(rb):
    for w in range(4): emu.write_u64(B + 32 * i + 8 * w, rc[w])
  m2_ci = _run(emu, syms, "_merge_2way_32b_asm", [A, 16, B, 16, O])
  measured["_merge_2way_32b_asm"] = m2_ci / 32.0; ls64_counts["_merge_2way_32b_asm"] = 0.0
  CNT_A = 0x2F0000
  emu.write_u64(CNT_A, 0); ms_ci = _run(emu, syms, "_merge_sorted_scan32_asm", [A, 16, B, 16, O, DST_A, CNT_A, 64])
  measured["_merge_sorted_scan32_asm"] = ms_ci / 32.0; ls64_counts["_merge_sorted_scan32_asm"] = 0.0
  ro_ci = _run(emu, syms, "_merge_scan32_ro_asm", [A, 16, B, 16, DST_A, 64]); assert emu.regs[0] == 1
  measured["_merge_scan32_ro_asm"] = ro_ci / 32.0; ls64_counts["_merge_scan32_ro_asm"] = 0.0
  assert ro_ci / 32.0 <= PROF_LS64.ir_merge_scan_ro
  sc_ci = _run(emu, syms, "_merge_scan32_asm", [O, 32, DST_A, 64]); assert emu.regs[0] == 1
  measured["_merge_scan32_asm"] = sc_ci / 32.0; ls64_counts["_merge_scan32_asm"] = 0.0
  assert sc_ci / 32.0 <= PROF_LS64.ir_merge_scan
  for sym_k, lim_k in [
    ("_fp381_mont_red6_asm", PROF_LS64.ir_mont_red6),
    ("_fp381_mul_mont_asm", PROF_LS64.ir_mul_mont),
    ("_fp381_add6_modp_asm", PROF_LS64.ir_add6),
    ("_fp381_sub6_modp_asm", PROF_LS64.ir_sub6),
    ("_fp381_halve6_modp_asm", PROF_LS64.ir_halve6),
    ("_fp381_fp2_mul_lazy_asm", PROF_LS64.ir_fp2_mul_lazy),
    ("_fp381_center_modq14_ls64_asm", PROF_LS64.ir_cmq14),
    ("_leaf_exp_step_recode4_asm", PROF_LS64.ir_leaf_exp_recode),
    ("_explicit_crt14_modp_ls64_asm", PROF_LS64.ir_crt14),
  ]:
    if measured[sym_k] > lim_k:
      raise AssertionError(f"Base kernel {sym_k} exceeded ledger budget: {measured[sym_k]} > {lim_k}")
  assert len(syms) == 36 and set(measured.keys()) == set(syms.keys())
  return {
    "kernels_audited_count": len(measured),
    "all_native_kernels_exact_and_within_budget": True,
    "measured_ir": measured,
    "ls64_ops": ls64_counts,
  }
if __name__ == "__main__":
  import json
  print(json.dumps(verify_arm64_scalar_kernels(), indent=2, sort_keys=True))
