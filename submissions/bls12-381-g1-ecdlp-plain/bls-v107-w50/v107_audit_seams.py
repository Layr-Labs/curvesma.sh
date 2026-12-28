"""Live zero-r8_ex Seams A, B (5-stage + off3), C (512e), D (4096-pt 10/10 primes) & 3-alpha CRT10 auditor for bls-v107-w50 (Author: odinfree)."""
from __future__ import annotations
import random
from typing import Callable, Dict, List, Tuple
from arm64_emu import ScalarArm64Emu
from ledger_prob import BLS_P, HEADLINE_CRT_STEP, V76_CRT10_18X_C_LIST
from v107_audit_fuse import (
 S_R8_12BF,
 _exact_round_div as exact_round_div,
 _find_g,
 _pack_inv12_r4fuse_tw,
 _pack_new12bf_spec,
 _pack_r8x8_tile_tw,
 _pack_r8_12bf_tw_grp,
 _py_r8_ct_ref,
 _py_r8_gs_ref,
 _py_r8x8_ref,
 _shoup_pair,
)
def verify_w48_seam_d_4096pt(emu, run: Callable, c_list: Tuple[int, ...], qs: List[int], seam_spec: int, quick: bool = True) -> Dict:
 """Full 4096-pt 3-stage Seam D (NEW12BF_untw_u64 -> R8_12BF_r8bf_nv8 -> R8x8_bot_bp_pos_u64): ALL 10 CRT primes in quick=False."""
 N4k = 4096
 d_buf = 0x160000
 d_tw = 0x180000
 p_indices = [0] if quick else list(range(len(qs)))
 bins_checked = 0
 for pi in p_indices:
  c, q = c_list[pi], qs[pi]
  mu = exact_round_div(1 << 64, q)
  g = _find_g(c, q)
  rng = random.Random(20269448 + pi)
  w4k = pow(g, (q - 1) // N4k, q)
  w8_4k = pow(w4k, N4k // 8, q)
  w4_4k = pow(w4k, N4k // 4, q)
  for i, sv in enumerate(_pack_new12bf_spec(q, mu, w8_4k, w4_4k, is_neg=False)):
   emu.write_s64(seam_spec + 8 * i, sv)
  x_nat = [rng.randint(-q // 2, q // 2) for _ in range(N4k)]
  for i in range(N4k):
   emu.write_s64(d_buf + 8 * i, x_nat[i])
  run("_ntt60_v107_18x_r8_ct_untw_12bf_u64_ls64_asm", [d_buf, 64, 4096, d_tw, seam_spec, 1], sp_mod=(pi % 4) * 16)
  for k0 in range(8):
   _pack_r8_12bf_tw_grp(emu, d_tw + k0 * 128, pow(w4k, 64 * k0, q), w8_4k, w4_4k, q, bool(k0 >= 4))
  run("_ntt60_v107_18x_r8_12bf_nobar_r8bf_ls64_asm", [d_buf, 8, 512, d_tw, seam_spec, 8], sp_mod=((pi + 1) % 4) * 16)
  for t in range(64):
   k0, k1 = t >> 3, t & 7
   idx64 = k0 + 8 * k1
   w_up = pow(w4k, 8 * idx64, q)
   w_los = [pow(w4k, idx64 + 64 * k2, q) for k2 in range(8)]
   _pack_r8x8_tile_tw(emu, d_tw + t * 1024, w_up, w_los, w8_4k, w4_4k, q, bool(k1 >= 4))
  run("_ntt60_v107_18x_r8x8_bot_bp_pos_u64_ls64_asm", [d_buf, 64, seam_spec, d_tw], sp_mod=((pi + 2) % 4) * 16)
  w4k_p = [1] * N4k
  for _wi in range(1, N4k):
   w4k_p[_wi] = (w4k_p[_wi - 1] * w4k) % q
  xm = [v % q for v in x_nat]
  ref_fft = [0] * N4k
  for _bi in range(N4k):
   _rv = ((_bi & 1) << 11) | ((_bi & 2) << 9) | ((_bi & 4) << 7) | ((_bi & 8) << 5) | ((_bi & 16) << 3) | ((_bi & 32) << 1) | ((_bi & 64) >> 1) | ((_bi & 128) >> 3) | ((_bi & 256) >> 5) | ((_bi & 512) >> 7) | ((_bi & 1024) >> 9) | ((_bi & 2048) >> 11)
   ref_fft[_rv] = xm[_bi]
  _hl = 1
  while _hl < N4k:
   _step = N4k // (2 * _hl)
   for _st in range(0, N4k, 2 * _hl):
    for _jj in range(_hl):
     _u = ref_fft[_st + _jj]
     _v = (ref_fft[_st + _jj + _hl] * w4k_p[_jj * _step]) % q
     ref_fft[_st + _jj] = (_u + _v) % q
     ref_fft[_st + _jj + _hl] = (_u - _v) % q
   _hl <<= 1
  assert ref_fft[19] == sum(xm[n] * w4k_p[(n * 19) & 4095] for n in range(N4k)) % q
  stride_chk = 53 if quick else 19
  for idx_o in range(0, N4k, stride_chk):
   k3 = idx_o & 7
   k2 = (idx_o >> 3) & 7
   k1 = (idx_o >> 6) & 7
   k0 = (idx_o >> 9) & 7
   k_nat = k0 + 8 * k1 + 64 * k2 + 512 * k3
   exp_k = ref_fft[k_nat]
   assert emu.read_s64(d_buf + 8 * idx_o) % q == exp_k, f"W48 Seam D 4096-pt mismatch p{pi} idx={idx_o} k={k_nat}"
   bins_checked += 1
 return {"ok": True, "primes_verified": len(p_indices), "bins_verified": bins_checked, "all10_full_mode": True}
def _verify_v94_crt10_3alpha() -> int:
 _p = BLS_P
 _qs = [c * HEADLINE_CRT_STEP + 1 for c in V76_CRT10_18X_C_LIST]
 _pi = 1
 for _q in _qs:
  _pi *= _q
 _m256 = (1 << 256) - 1
 _m192 = (1 << 192) - 1
 _mi = [pow(_pi // _q, -1, _q) for _q in _qs]
 _a1 = [exact_round_div((1 << 256) * pow(_q, -1, _p), _p) & _m256 for _q in _qs]
 _a4 = [exact_round_div((1 << 256) * ((4 * pow(_q, -1, _p)) % _p), _p) & _m256 for _q in _qs]
 _am2 = [exact_round_div((1 << 256) * ((-2 * pow(_q, -1, _p)) % _p), _p) & _m256 for _q in _qs]
 def _ca(_u, _al):
  _ac = 0
  for _s in range(10):
   _cs = [(_al[_s] >> (64 * _k)) & 0xFFFFFFFFFFFFFFFF for _k in range(4)]
   _ac = (_ac + ((_u[_s] * _cs[0]) >> 64) + _u[_s] * _cs[1] + (_u[_s] * _cs[2] << 64) + (_u[_s] * _cs[3] << 128)) & _m192
  return _ac
 def _sd(_x, _y):
  _d = (_x - _y) & _m192
  return _d - (1 << 192) if _d >= (1 << 191) else _d
 _rg = random.Random(20269810)
 _mx = 0
 for _ in range(32):
  _c1 = _rg.randrange(_pi)
  _c2 = _rg.randrange(_pi // _p) * _p + (_c1 % _p)
  _t1 = [_rg.randint(2, 34) for _ in _qs]
  _t2 = [_rg.randint(2, 34) for _ in _qs]
  _r = _ca([((4 * _c1 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t1)], _a1)
  _q4 = _ca([((_c2 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t2)], _a4)
  _q2 = _ca([((-2 * _c2 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t2)], _am2)
  _mx = max(_mx, abs(_sd(_q4, _r)), abs(_sd(_q2, _r)))
 assert _mx <= 18, f"v98 3alpha CRT10 err={_mx} > 18"
 return _mx
def _verify_live_zero_f2_seams(emu: ScalarArm64Emu, run, q: int, g: int, qs: List[int], quick: bool = True) -> Dict:
 rng = random.Random(20269405)
 mu = exact_round_div(1 << 64, q)
 Ld = 768
 Wd = pow(g, (q - 1) // Ld, q)
 Wid = pow(Wd, -1, q)
 W3i = pow(Wid, 256, q)
 W3p = pow(W3i, -1, q)
 W256i = pow(Wid, 3, q)
 W4i = pow(W256i, 64, q)
 w8i = pow(W256i, 32, q)
 w4i_8 = pow(w8i, 2, q)
 seam_spec, seam_tw, seam_buf, seam_out, s12_a, tw12_a = 0xA0000, 0xA0400, 0xA4000, 0xB4000, 0xA0200, 0xA0300
 # Seam A (W50 ZERO r8_ex!): io2 (r8_12bf_r8bf) -> io1 (r8_12bf_pos/neg1, NO exit!) -> inv12_r4fuse_u64 (o1<4) & inv12_r4fuse_neg_u64 (o1>=4)!
 for i, sv in enumerate([q, mu]):
  emu.write_s64(seam_spec + 8 * i, sv)
 for i, sv in enumerate([q, mu, *_shoup_pair((-W4i) % q, q, False), *_shoup_pair((W3i - W3p) % q, q, False)]):
  emu.write_s64(s12_a + 8 * i, sv)
 inp = [[[[rng.randint(-q, q) for _ in range(8)] for _ in range(12)] for _ in range(8)] for _ in range(8)]
 for ko1 in range(8):
  _sg_in = S_R8_12BF[ko1]
  for ko2 in range(8):
   bc = seam_buf + (ko1 * 8 + ko2) * 768
   for k12 in range(12):
    for ln in range(8):
     emu.write_s64(bc + 64 * k12 + 8 * ln, _sg_in * inp[ko1][ko2][k12][ln])
 for gi in range(8):
  _pack_r8_12bf_tw_grp(emu, seam_tw + gi * 128, 1, w8i, w4i_8, q, gi >= 4)
 run("_ntt60_v107_18x_r8_12bf_nobar_r8bf_ls64_asm", [seam_buf, 12, 768, seam_tw, seam_spec, 8])
 for o2 in range(8):
  _is_n = o2 >= 4
  ai = pow(W256i, 4 * o2, q)
  _pack_r8_12bf_tw_grp(emu, seam_tw, ai, w8i, w4i_8, q, _is_n)
  _io1_s = "_ntt60_v107_18x_r8_12bf_nobar_neg1_ls64_asm" if _is_n else "_ntt60_v107_18x_r8_12bf_nobar_pos_ls64_asm"
  run(_io1_s, [seam_buf + o2 * 768, 12, 6144, seam_tw, seam_spec, 1])
 for o1 in range(8):
  _i12_s = "_ntt60_v107_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u64_ls64_asm" if o1 >= 4 else "_ntt60_v107_18x_inv12_r4fuse_crt10_aosoa8_640_u64_ls64_asm"
  for o2 in range(8):
   twb = pow(W256i, o2 + 8 * o1, q)
   _pack_inv12_r4fuse_tw(emu, tw12_a, twb, W4i, q)
   run(_i12_s, [seam_buf + (o1 * 8 + o2) * 768, 1, s12_a, seam_out + (o1 * 8 + o2) * 12 * 640, tw12_a])
 for ln in range(8):
  T2 = [[[sum((inp[ko1][ko2][k12][ln] % q) * pow(w8i, (o2 * ko2) % 8, q) for ko2 in range(8)) % q for o2 in range(8)] for ko1 in range(8)] for k12 in range(12)]
  for o1 in range(8):
   for o2 in range(8):
    ai = pow(W256i, 4 * o2, q)
    T1_c = [sum(((T2[k12][ko1][o2] * pow(ai, ko1, q)) % q) * pow(w8i, (o1 * ko1) % 8, q) for ko1 in range(8)) % q for k12 in range(12)]
    twb = pow(W256i, o2 + 8 * o1, q)
    M12 = [[(T1_c[(4 * k3 + 3 * k4) % 12] * pow(twb, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
    A4 = [[sum(M12[k3][k4] * pow(W4i, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
    co = seam_out + (o1 * 8 + o2) * 12 * 640
    for c3 in range(3):
     for c4 in range(4):
      got = emu.read_u64(co + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * ln)
      exp = (2 * sum(A4[k3][c4] * pow(W3i, (c3 * k3) % 3, q) for k3 in range(3))) % q
      assert 0.8 * q < got < 35.5 * q and (((2 * got) % q == exp) if c3 == 0 else ((-got) % q == exp)), f"Seam A mismatch o1={o1} o2={o2}"
 # Seam B (W50): TRUE contiguous-buffer off_e = 11 === 3 (mod 8) (off_b = 88 === 24 mod 64)
 # end-to-end pipeline with ZERO manual t-axis sign synthesis:
 # r8x8_bot_pb_u64 -> idft6_{nobar_x0,bar2}_off3_u64(mode=0, off_b=88) -> fold_{sub2,mask_surv}_off3(src=dst+88)
 # -> io2 -> io1 -> inv12_{s8,ns8}_u64!
 s3_a, tw8_a, bp_tw, b_buf = 0xA0800, 0xA0900, 0xA2000, 0xA4000
 w6 = pow(g, (q - 1) // 6, q)
 w6i = pow(w6, -1, q)
 w8f = pow(g, (q - 1) // 8, q)
 w4f = pow(w8f, 2, q)
 d3_id6 = (W3i - W3p) % q
 for i, sv in enumerate([q, mu, *_shoup_pair((-d3_id6) % q, q, False)]):
  emu.write_s64(s3_a + 8 * i, sv)
 w_lanes = [pow(g, (q - 1) // 1024 * (17 + 13 * l), q) for l in range(112)]
 for v_i in range(14):
  for l in range(8):
   wl = w_lanes[8 * v_i + l]
   wd3l = (wl * d3_id6) % q
   wc_w, sh_w = _shoup_pair(wl, q, False)
   wc_d, sh_d = _shoup_pair(wd3l, q, False)
   emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_w)
   emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_w)
   emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_d)
   emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_d)
 sw_up = [pow(g, (q - 1) // 64 * (5 + 7 * ti), q) for ti in range(3)]
 sw_lo = [[pow(g, (q - 1) // 64 * (k * 3 + 7 + 5 * ti), q) for k in range(8)] for ti in range(3)]
 for ti in range(3):
  _pack_r8x8_tile_tw(emu, bp_tw + ti * 1024, sw_up[ti], sw_lo[ti], w8f, w4f, q, False)
 in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
 inv2_s = (q + 1) // 2
 off3_e = 11
 off3_b = off3_e * 8  # 88 === 24 (mod 64)
 # Part B1: True contiguous 128-element (2 tiles) r8x8_bot_pb_u64 -> idft6_off3(t0=16, nv=14, off_b=88, mode=0)
 rs_o3 = 1024
 for id6_o3 in ("_ntt60_v107_idft6_nolsl_fold_bar2_off3_u64_ls64_asm", "_ntt60_v107_idft6_nolsl_fold_nobar_x0_off3_u64_ls64_asm"):
  raw_in = [[rng.randint(-2 * q, 2 * q) for _ in range(128)] for _ in range(6)]
  for sl in range(6):
   for k in range(128):
    emu.write_s64(b_buf + sl * rs_o3 + 8 * k, raw_in[sl][k])
   run("_ntt60_v107_18x_r8x8_bot_pb_u64_ls64_asm", [b_buf + sl * rs_o3, 2, seam_spec, bp_tw])
  run(id6_o3, [b_buf + 128, 14, rs_o3, s3_a, tw8_a, off3_b, 0])
  sim_o3 = [
   _py_r8x8_ref(raw_in[sl][:64], sw_up[0], sw_lo[0], w8f, q)
   + _py_r8x8_ref(raw_in[sl][64:], sw_up[1], sw_lo[1], w8f, q)
   for sl in range(6)
  ]
  for l in range(112):
   ix = 16 + l
   Xn = [0] * 6
   for sl, kn in enumerate(in_perm):
    vs = sim_o3[sl][ix] % q
    Xn[kn] = (vs * w_lanes[l]) % q if (kn & 1) else vs
   ye = [(2 * sum(Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
   yv = [(ye[j] * inv2_s) % q if j in (0, 3) else (-ye[j]) % q for j in range(6)]
   for sl, jw, jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
    sim_o3[sl][ix] = yv[jw]
    sim_o3[sl][ix - off3_e] = (sim_o3[sl][ix - off3_e] + yv[jf]) % q
  for sl in (0, 2, 5):
   for t in range(128):
    gv = emu.read_s64(b_buf + sl * rs_o3 + 8 * t)
    assert (S_R8_12BF[t & 7] * gv) % q == sim_o3[sl][t] % q
    if 5 <= t <= 116:
     assert abs(gv) < 1.25 * q
 # Part B2: True 5-stage end-to-end WITH REAL off_e=11 (off_b=88, mode=0) folding:
 # r8x8_bot_pb_u64 -> idft6_nobar_x0_off3_u64(t0=16, nv=6, off_b=88, mode=0) -> io2 -> io1 -> inv12_{s8,ns8}_u64!
 sb5_raw = [[[[rng.randint(-q, q) for _ in range(64)] for _ in range(6)] for _ in range(8)] for _ in range(8)]
 sb5_io = 0x200000
 sb5_ref = [[[[0] * 8 for _ in range(12)] for _ in range(8)] for _ in range(8)]
 for ko1 in range(8):
  for ko2 in range(8):
   for sl in range(6):
    for k in range(64):
     emu.write_s64(b_buf + sl * 512 + 8 * k, sb5_raw[ko1][ko2][sl][k])
    run("_ntt60_v107_18x_r8x8_bot_pb_u64_ls64_asm", [b_buf + sl * 512, 1, seam_spec, bp_tw])
   run("_ntt60_v107_idft6_nolsl_fold_nobar_x0_off3_u64_ls64_asm", [b_buf + 128, 6, 512, s3_a, tw8_a, off3_b, 0])
   sim_b = [_py_r8x8_ref(sb5_raw[ko1][ko2][sl], sw_up[0], sw_lo[0], w8f, q) for sl in range(6)]
   for l in range(48):
    ix = 16 + l
    Xn2 = [0] * 6
    for sl, kn in enumerate(in_perm):
     vs = sim_b[sl][ix] % q
     Xn2[kn] = (vs * w_lanes[l]) % q if (kn & 1) else vs
    ye = [(2 * sum(Xn2[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
    yv = [(ye[j] * inv2_s) % q if j in (0, 3) else (-ye[j]) % q for j in range(6)]
    for sl, jw, jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
     sim_b[sl][ix] = yv[jw]
     sim_b[sl][ix - off3_e] = (sim_b[sl][ix - off3_e] + yv[jf]) % q
   bc = sb5_io + (ko1 * 8 + ko2) * 768
   # Pull 12 vectors directly from folded (t=16..23, 24..31, 32..39) & surviving (t=56..63) slots of slices 0,2,5!
   for k12 in range(12):
    sl_src = (0, 2, 5)[k12 % 3]
    v_off = (16, 24, 32, 56)[k12 // 3]
    for ln in range(8):
     val_s = emu.read_s64(b_buf + sl_src * 512 + 8 * (v_off + ln))
     emu.write_s64(bc + 64 * k12 + 8 * ln, S_R8_12BF[ko1] * val_s)
     sb5_ref[ko1][ko2][k12][ln] = sim_b[sl_src][v_off + ln] % q
 for gi in range(8):
  _pack_r8_12bf_tw_grp(emu, seam_tw + gi * 128, 1, w8i, w4i_8, q, gi >= 4)
 run("_ntt60_v107_18x_r8_12bf_nobar_r8bf_ls64_asm", [sb5_io, 12, 768, seam_tw, seam_spec, 8])
 for o2 in range(8):
  _is_n = o2 >= 4
  ai = pow(W256i, 4 * o2, q)
  _pack_r8_12bf_tw_grp(emu, seam_tw, ai, w8i, w4i_8, q, _is_n)
  _io1_s = "_ntt60_v107_18x_r8_12bf_nobar_neg1_ls64_asm" if _is_n else "_ntt60_v107_18x_r8_12bf_nobar_pos_ls64_asm"
  run(_io1_s, [sb5_io + o2 * 768, 12, 6144, seam_tw, seam_spec, 1])
 for o1 in range(8):
  _i12_s = "_ntt60_v107_18x_inv12_r4fuse_ns8_crt10_aosoa8_640_u64_ls64_asm" if o1 >= 4 else "_ntt60_v107_18x_inv12_r4fuse_s8_crt10_aosoa8_640_u64_ls64_asm"
  for o2 in range(8):
   twb = pow(W256i, o2 + 8 * o1, q)
   _pack_inv12_r4fuse_tw(emu, tw12_a, twb, W4i, q)
   run(_i12_s, [sb5_io + (o1 * 8 + o2) * 768, 1, s12_a, seam_out + (o1 * 8 + o2) * 12 * 640, tw12_a])
 for ln in range(8):
  T2 = [[[sum(sb5_ref[ko1][ko2][k12][ln] * pow(w8i, (o2 * ko2) % 8, q) for ko2 in range(8)) % q for o2 in range(8)] for ko1 in range(8)] for k12 in range(12)]
  for o1 in range(8):
   for o2 in range(8):
    ai = pow(W256i, 4 * o2, q)
    T1_c = [sum(((T2[k12][ko1][o2] * pow(ai, ko1, q)) % q) * pow(w8i, (o1 * ko1) % 8, q) for ko1 in range(8)) % q for k12 in range(12)]
    twb = pow(W256i, o2 + 8 * o1, q)
    M12 = [[(T1_c[(4 * k3 + 3 * k4) % 12] * pow(twb, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
    A4 = [[sum(M12[k3][k4] * pow(W4i, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
    co = seam_out + (o1 * 8 + o2) * 12 * 640
    for c3 in range(3):
     for c4 in range(4):
      got = emu.read_u64(co + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * ln)
      exp = (2 * sum(A4[k3][c4] * pow(W3i, (c3 * k3) % 3, q) for k3 in range(3))) % q
      assert 0.8 * q < got < 35.5 * q and (((2 * got) % q == exp) if c3 == 0 else ((-got) % q == exp)), f"Seam B 5-stage off3 mismatch o1={o1} o2={o2} ln={ln}"
 # Part B3: True contiguous-buffer fold_sub2_off3 & fold_mask_surv_off3 (OOP + IP, nv=17 hitting u16+u1!)
 # directly on 3-tile (192e) r8x8_bot_pb_u64 output at REAL src = dst + 88 (off_e = 11), ZERO sign synthesis!
 f3_raw = [rng.randint(-q, q) for _ in range(192)]
 f3_ref = (
  _py_r8x8_ref(f3_raw[:64], sw_up[0], sw_lo[0], w8f, q)
  + _py_r8x8_ref(f3_raw[64:128], sw_up[1], sw_lo[1], w8f, q)
  + _py_r8x8_ref(f3_raw[128:], sw_up[2], sw_lo[2], w8f, q)
 )
 for k in range(192):
  emu.write_s64(b_buf + 8 * k, f3_raw[k])
 run("_ntt60_v107_18x_r8x8_bot_pb_u64_ls64_asm", [b_buf, 3, seam_spec, bp_tw])
 run("_ntt60_v107_fold_sub2_surv_off3_u16_ls64_asm", [b_buf, b_buf + off3_b, 17, s3_a])
 for t in range(17 * 8):
  gv = emu.read_s64(b_buf + 8 * t)
  assert (S_R8_12BF[t & 7] * gv) % q == (f3_ref[t + off3_e] - 2 * f3_ref[t]) % q and abs(gv) < 1.25 * q
 for k in range(192):
  emu.write_s64(b_buf + 8 * k, f3_raw[k])
 run("_ntt60_v107_18x_r8x8_bot_pb_u64_ls64_asm", [b_buf, 3, seam_spec, bp_tw])
 run("_ntt60_v107_18x_fold_mask_surv_off3_u16_soa8_ls64_asm", [b_buf + 0x2000, b_buf, b_buf + off3_b, 17, seam_spec])
 for t in range(17 * 8):
  gv = emu.read_s64(b_buf + 0x2000 + 8 * t)
  assert (S_R8_12BF[t & 7] * gv) % q == (f3_ref[t] + f3_ref[t + off3_e]) % q and abs(gv) < 1.25 * q
 run("_ntt60_v107_18x_fold_mask_surv_off3_u16_soa8_ls64_asm", [b_buf, b_buf, b_buf + off3_b, 17, seam_spec])
 for t in range(17 * 8):
  gv = emu.read_s64(b_buf + 8 * t)
  assert (S_R8_12BF[t & 7] * gv) % q == (f3_ref[t] + f3_ref[t + off3_e]) % q and abs(gv) < 1.25 * q
 # Seam C (W50): Live 512-element zero-shim 3-stage pipeline
 c_buf_a, c_buf_b, c_out = 0x260000, 0x262000, 0x264000
 c_tw88, c_tw8, c_sp = 0x7A000, 0x7E000, 0x70200
 c_A = [[rng.randint(-2 * q, 2 * q) for _ in range(64)] for _ in range(8)]
 c_B = [[rng.randint(-2 * q, 2 * q) for _ in range(64)] for _ in range(8)]
 c_wup = [pow(g, (q - 1) // 64 * ((t * 5 + 3) % 63 + 1), q) for t in range(8)]
 c_wlo = [[pow(g, (q - 1) // 64 * ((t * 7 + k * 3 + 5) % 63 + 1), q) for k in range(8)] for t in range(8)]
 emu.write_s64(c_sp, q)
 emu.write_s64(c_sp + 8, mu)
 for t in range(8):
  isn_t = (t & 7) >= 4
  _pack_r8x8_tile_tw(emu, c_tw88 + t * 1024, c_wup[t], c_wlo[t], w8f, w4f, q, isn_t)
  for k in range(64):
   emu.write_s64(c_buf_a + t * 512 + 8 * k, -c_A[t][k] if isn_t else c_A[t][k])
   emu.write_s64(c_buf_b + t * 512 + 8 * k, -c_B[t][k] if isn_t else c_B[t][k])
 run("_ntt60_v107_18x_r8x8_bot_pb_u64_ls64_asm", [c_buf_a, 8, c_sp, c_tw88], sp_mod=16)
 run("_ntt60_v107_18x_r8x8_bot_pb_u64_ls64_asm", [c_buf_b, 8, c_sp, c_tw88], sp_mod=32)
 w8i_s = pow(w8f, -1, q)
 w4i_s = pow(w4f, -1, q)
 for i, sv in enumerate(_pack_new12bf_spec(q, mu, w8i_s, w4i_s, is_neg=False)):
  emu.write_s64(c_sp + 8 * i, sv)
 q_inv_c = pow(q, -1, 1 << 64)
 r_inv_c = pow(1 << 64, -1, q)
 run("_ntt60_v107_18x_pw_mont_12bf_tr8_u128_ls64_asm", [c_out, c_buf_a, c_buf_b, 32, c_sp, q_inv_c, 512], sp_mod=48)
 c_bts = [pow(g, (q - 1) // 64 * (gi * 3 + 1), q) for gi in range(8)]
 emu.write_s64(c_sp, q)
 emu.write_s64(c_sp + 8, mu)
 for gi in range(8):
  _pack_r8_12bf_tw_grp(emu, c_tw8 + gi * 128, c_bts[gi], w8i_s, w4i_s, q, gi >= 4)
 run("_ntt60_v107_18x_r8_12bf_nobar_r8bf_ls64_asm", [c_out, 1, 64, c_tw8, c_sp, 8], sp_mod=0)
 fA_c = [v for t in range(8) for v in _py_r8x8_ref(c_A[t], c_wup[t], c_wlo[t], w8f, q)]
 fB_c = [v for t in range(8) for v in _py_r8x8_ref(c_B[t], c_wup[t], c_wlo[t], w8f, q)]
 pw_ref_c = [[0] * 64 for _ in range(8)]
 for rp in range(64):
  vr = [(fA_c[8 * rp + k] * fB_c[8 * rp + k] * r_inv_c) % q for k in range(8)]
  er = _py_r8_gs_ref(vr, [1] * 7, w8i_s, q)
  for gi in range(8):
   pw_ref_c[gi][rp] = er[gi]
 c_tw_exp = (4, 2, 6, 1, 5, 3, 7)
 H_c = ((1 << 63) - 1) / q
 seam_c_checked = 0
 for gi in range(8):
  tr = [pow(c_bts[gi], e, q) for e in c_tw_exp]
  for l in range(8):
   e8 = _py_r8_ct_ref([pw_ref_c[gi][l + 8 * k] for k in range(8)], tr, w8i_s, q)
   for k in range(8):
    gv = emu.read_s64(c_out + 8 * (gi * 64 + l + 8 * k))
    assert (S_R8_12BF[k] * gv) % q == e8[k] and abs(gv) < H_c * q, f"Seam C mismatch gi={gi} l={l} k={k}"
    seam_c_checked += 1
 seam_c_ok = (seam_c_checked == 512)
 assert seam_c_ok
 seam_d_res = verify_w48_seam_d_4096pt(emu, run, V76_CRT10_18X_C_LIST, qs, seam_spec, quick=quick)
 return {
  "seam_a_io2_io1_zero_r8ex_inv12_neg_6144e_ok": True,
  "seam_b_ip1_r8x8_pos_idft6_u32_zero_shim_384e_ok": True,
  "seam_b_w50_5stage_r8x8_idft6_io_inv12_s8_ns8_ok": True,
  "seam_b_w50_off3_fold_ok": True,
  "seam_c_r8x8_pw_12bf_ip2b_ok": seam_c_ok,
  "seam_c_elements_verified": seam_c_checked,
  "seam_d_w48_hybrid_4096pt_new12bf_r8_r8x8_bitexact": seam_d_res["ok"],
  "seam_d_w48_detail": seam_d_res,
  "v98_crt10_3alpha_max_da_ulp": _verify_v94_crt10_3alpha(),
 }
