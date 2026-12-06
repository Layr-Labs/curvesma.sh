"""audit_cm.py — Self-contained pure-Python-stdlib hosted Docker audit for BLS12-381 CM-STNFS over Q(zeta_15)
(K=2 F_Vor(a) x L_{3/4}(b), M=15 slabs, per-column odd-norm adaptive T_g(b,c), split p_rot=55.5 4-rot W_B=1,
single-tier [73.2] 2D-56b NTT3 f-batch/g-batch & deterministic T_48 binary-split band_split,
E_16 cap C_30 cap F_Vor(a,b) Gram-ellipsoid descent, and superadditive Kronecker-NTT3 + BLS Stage-2 ECM)."""
import base64
import json
import lzma
import math
import sys
import time
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as F
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE / "files" if (HERE / "files").is_dir() else HERE
if str(ROOT) not in sys.path:
 sys.path.insert(0, str(ROOT))
if str(HERE) not in sys.path:
 sys.path.insert(0, str(HERE))
from audit_algebra import (
 EXPS_1W, M_1W, M_1W_INV, P_BLS, PHI15, R_BLS, U_BLS,
 add_phi15_z, build_G1w, build_WS_1w, check_algebra_bls12, check_toy_e2e_dlp,
 check_voronoi_exact, int_det, inv_int_mat, mat_T, mat_mul, mul_phi15_z,
 norm_q15_z, pgcd_mod, pmul_mod, pmul_z, pow_phi15_z, ppow_mod, prem_mod,
 ptrim, red_phi15_z, scale_phi15_z, sub_phi15_z, trace_z15, y_pow_z,
)
from cm_models import (
 GAMMA, LN2, MONT5, NTT3_PRIMES, NTT3_PROD, NTT4_PRIMES, NTT4_PROD,
 QuantizedRetention, Retention, ecm_instr, ecm_mean_var, fft_F, gbatch_ntt3,
 lll_16d_int, log2_li, missing_recon_z12, mr_instr, ntt3_F, pbits_split,
 primes_upto, rho_db, rho_exact, srt_toy_check, verify_kernels_symbolic,
)
from filtsim_z12 import verify_h3_ladder_and_fit, verify_geometric_gate_laws_z12
from hx_z12 import run_hx_on_filtered_z12, unplanted_two_sided_bw_check
from w8_verifiers import check_sigmaB_exactness_live, verify_genuine_q15_filter_hx_live
from canary1_verifiers import (
 ntt3_2d_56b_F, ntt3_2d_56b_mtot, gbatch_ntt3_2d, band_split_2d_ntt3_cost,
 eval_cold_np_2d_collection, check_doc_code_sync,
)
UNIT = 20000.0
_RCTX = []
def check_sigmaB_exactness():
 return check_sigmaB_exactness_live(build_G1w, build_WS_1w, mat_mul, M_1W, norm_q15_z, U_BLS)
def check_anchor_norms(anchors):
 import unitdomain as _UD
 return _UD.check_anchor_norms(
  anchors, M_1W, U_BLS, y_pow_z, add_phi15_z, sub_phi15_z,
  mul_phi15_z, pow_phi15_z, scale_phi15_z, norm_q15_z,
 )
def verify_pool_2adic_live(pool, op, run_ht_mc=True, ht_only=False, ret_ctx=None):
 import unitdomain as _UD
 return _UD.verify_pool_2adic_live(
  pool, op, build_G1w, build_WS_1w, mat_mul, M_1W, PHI15, U_BLS,
  y_pow_z, add_phi15_z, sub_phi15_z, mul_phi15_z, pow_phi15_z,
  scale_phi15_z, norm_q15_z, pgcd_mod, rho_db,
  run_ht_mc=run_ht_mc, ht_only=ht_only, ret_ctx=ret_ctx,
 )
def check_coll_la_core(data):
 op = data["operating_point"]
 pool = data["pool"]
 coll = data["collection"]
 la = data["la"]
 led = data["ledger"]
 lf, lg = op["lf"], op["lg"]
 p_g, p_f, p_lo = coll["p_g"], coll["p_f"], coll["p_lo"]
 p_g_shells = list(coll["p_g_shells"])
 assert len(p_g_shells) == 2 and abs(p_g - max(p_g_shells)) < 1e-9
 det = coll["det"]
 log2_Up = math.log2((2.0 ** log2_li(lf) + 2.0 ** log2_li(lg)) / 12.0)
 assert abs(log2_Up - op["log2_Up"]) < 1e-9
 p_min = int(coll.get("p_min", 33))
 q_g = float(det["b1_q_g"])
 q_f = float(det["b1_q_f"])
 tg_u8 = tuple(det["tg_u8"])
 tf_u8 = int(det["tf_u8"])
 _tgm = det.get("tg_mode", "static")
 _slg = float(det.get("sl_g_tgt", 376.0))
 _tlo = int(det.get("tg_u8_min", 60))
 _thi = int(det.get("tg_u8_max", 127))
 _rmg = max(round(b / q_g) / b for b in [33.0 + i / 16.0 for i in range(625)])
 sbg, sbf = float(det["sbg"]), float(det["sbf"])
 ret_f = QuantizedRetention(round(lf, 2), p_f, q_step=q_f, prime_min=2 ** p_min, explicit_bits=14, step=0.25, max_bits=660, tilt=0.05, odd=1)
 cst_f = QuantizedRetention(660, p_f, q_step=q_f, prime_min=2 ** p_min, explicit_bits=14, step=0.25, max_bits=661, tilt=0.005, odd=1)
 if abs(p_g_shells[0] - p_g_shells[1]) < 1e-12:
  _rg0 = QuantizedRetention(round(lg, 2), p_g_shells[0], q_step=q_g, prime_min=2 ** p_min, explicit_bits=14, step=0.25, max_bits=740, tilt=0.05, odd=1)
  _cg0 = QuantizedRetention(740, p_g_shells[0], q_step=q_g, prime_min=2 ** p_min, explicit_bits=14, step=0.25, max_bits=741, tilt=0.005, odd=1)
  ret_g_sh = [_rg0, _rg0]
  cst_g_sh = [_cg0, _cg0]
 else:
  ret_g_sh = [QuantizedRetention(round(lg, 2), pgk, q_step=q_g, prime_min=2 ** p_min, explicit_bits=14, step=0.25, max_bits=740, tilt=0.05, odd=1) for pgk in p_g_shells]
  cst_g_sh = [QuantizedRetention(740, pgk, q_step=q_g, prime_min=2 ** p_min, explicit_bits=14, step=0.25, max_bits=741, tilt=0.005, odd=1) for pgk in p_g_shells]
 kmf = int(sbf // p_f)
 kmg_sh = [int(sbg // pgk) for pgk in p_g_shells]
 _kh_g = float(det.get("kh_g", 0.08))
 _kh_f = float(det.get("kh_f", 0.08))
 fbatch_tiers = [float(x) for x in det.get("fbatch_tiers", [lf])]
 _use_2d56 = (det.get("fbatch_ntt_mode") == "2d_56b_ntt3")
 _gb_fn = gbatch_ntt3_2d if _use_2d56 else gbatch_ntt3
 _ntt_pt_fn = ntt3_2d_56b_F if _use_2d56 else ntt3_F
 c_gbatch = _gb_fn(pbits_split(lg, _kh_g), leaf=11)
 assert len(fbatch_tiers) == 1 and abs(fbatch_tiers[0] - lf) < 1e-9
 c_fbatch = _gb_fn(pbits_split(lf, _kh_f), leaf=9)
 fbatch_id_err = 0.0
 _ps14 = primes_upto(16384)
 _tb14 = _gb14 = _fb14 = 0.0
 for _p14 in _ps14:
  _lb14 = math.log2(_p14)
  _tb14 += _lb14
  if _p14 in (2, 3, 5):
   _gb14 += _lb14; _fb14 += _lb14; continue
  if _p14 % 15 != 1:
   continue
  _e14 = (_p14 - 1) // 15
  _s14 = next(t for g in range(2, 80) for t in (pow(g, _e14, _p14),) if pow(t, 3, _p14) != 1 and pow(t, 5, _p14) != 1)
  _w14 = pow(_s14, 5, _p14); _w24 = (_w14 * _w14) % _p14
  if pow((U_BLS * _w24) % _p14, (_p14 - 1) // 3, _p14) == 1 or pow((U_BLS * _w14) % _p14, (_p14 - 1) // 3, _p14) == 1:
   _gb14 += _lb14
  for _ww in (_w14, _w24):
   _fp = [(-_ww) % _p14, 0, 0, 1, 0, 0, (_ww + 1) % _p14, 0, 0, 1]
   _xp = ppow_mod([0, 1], _p14, _fp, _p14)
   _xm = list(_xp) + [0] * max(0, 2 - len(_xp))
   _xm[1] = (_xm[1] - 1) % _p14
   if len(pgcd_mod(_fp, _xm, _p14)) > 1:
    _fb14 += _lb14; break
 assert _gb14 / _tb14 <= _kh_g and _fb14 / _tb14 <= _kh_f
 _sb_cache = {}
 def _stage_b_sp(nbits, kh):
  _k = (float(nbits), kh)
  if _k not in _sb_cache:
   L = max(5, math.ceil(nbits / 64.0))
   _sb_cache[_k] = gbatch_ntt3(pbits_split(p_min, kh), leaf=L, c_leaf=10.0 * MONT5 * ((L / 5.0) ** 2) + (nbits / 24.0) * (64.0 * L + 544.0))
  return _sb_cache[_k]
 _n_pt_own = 16384
 _sp_lg = math.ceil(pbits_split(lg, _kh_g) / 64.0)
 _L_pt_g = math.ceil(math.log2(_sp_lg / 11.0))
 _cand_tree_g = (_L_pt_g + 1.0) * (11.0 * (1 << _L_pt_g)) * 8.0
 _ntt_root_ws = (24.0 * ntt3_2d_56b_mtot(2 * _sp_lg)) if _use_2d56 else (4.0 * _sp_lg * 8.0)
 _pt_mem_tot = (_L_pt_g + 1.0) * _sp_lg * 8.0 + _cand_tree_g + _ntt_root_ws
 _pt_cost = math.ceil(math.log2(_sp_lg)) * _ntt_pt_fn(_sp_lg) + 100.0 * _sp_lg
 _sub_l11_max = max(
  (_L_pt_g - 14.0 + 1.0) * (_sp_lg / (1 << 14)) * 8.0,
  (_L_pt_g - 14.0 + 1.0) * (11.0 * (1 << (_L_pt_g - 14))) * 8.0,
 )
 for _bf_t in fbatch_tiers:
  _sp_t = math.ceil(pbits_split(float(_bf_t), _kh_f) / 64.0)
  _L_t = math.ceil(math.log2(_sp_t / 9.0))
  _pt_mem_tot += (_L_t + 1.0) * _sp_t * 8.0
  _pt_cost += math.ceil(math.log2(_sp_t)) * _ntt_pt_fn(_sp_t) + 100.0 * _sp_t
  _sub_l11_max = max(_sub_l11_max, (_L_t - 14.0 + 1.0) * (_sp_t / (1 << 14)) * 8.0)
 _pt_mem_own = _pt_mem_tot / _n_pt_own
 assert _pt_mem_own < 2.0 ** 64 and _sub_l11_max < 2.0 ** 62
 assert math.log2(_pt_cost / UNIT) <= dict(led["rows"])["pg_pf_product_trees"]
 alpha_f, alpha_g_ge3, kap2_g = op["alpha_f"], op["alpha_g_ge3"], op["kap2_g"]
 v_shares = list(pool["v_shares"])
 hist_shells = pool["hist_shells"]
 assert len(v_shares) == 2 and len(hist_shells) == 2 and abs(sum(v_shares) - 1.0) < 1e-12
 hs = float(pool.get("hist_step", 0.25))
 hh = 0.5 * hs
 _ret_2d_cb = None
 if det.get("gate_mode") == "cold_np_2d":
  _c_g_extra = (2.0 ** 24.5) + (2.0 ** 24.0) + c_gbatch
  _c2d = eval_cold_np_2d_collection(
   pool, op, det, ret_f, cst_f, ret_g_sh, cst_g_sh, p_f, p_g_shells,
   c_fbatch, _c_g_extra, _stage_b_sp,
  )
  ysum_mid = _c2d["ysum_mid"]; ysum_rethi = _c2d["ysum_rethi"]; ysum_strict_hi = _c2d["ysum_strict_hi"]
  c_cof_live = _c2d["c_cof_live"]; sga_mean = _c2d["sga_mean"]; max_cca = _c2d["max_cca"]; f_prim_tot = _c2d["f_prim_tot"]
  var_sh_tot = _c2d["var_sh_tot"]; max_bg_seen = _c2d["max_bg_seen"]
  nf_cond_mean = _c2d["nf_cond_mean"]; ng_cond_mean = _c2d["ng_cond_mean"]
  ret_mult_f_min = _c2d["ret_mult_f_min"]; ret_mult_g_min = _c2d["ret_mult_g_min"]
  _ret_2d_cb = _c2d["ret_2d_single_draw"]
 else:
  raise ValueError("Expected gate_mode == 'cold_np_2d'")
 assert ret_mult_f_min >= 0.890 and ret_mult_g_min >= 0.794, "Conditioned ret_mult below floor!"
 assert abs(c_cof_live - det["c_cof_2d_upper"]) < 1e-4, f"c_cof_live={c_cof_live:.5f} != {det['c_cof_2d_upper']}"
 assert max_bg_seen >= 680, "2D histogram must cover high-norm tail!"
 assert abs(f_prim_tot - pool["f_prim"]) < 1e-6 and 0.94 < f_prim_tot < 0.97
 log2_rels_h = (pool["log2_base"] + pool["dV"]) + math.log2(ysum_mid)
 log2_rels_rethi = (pool["log2_base"] + pool["dV"]) + math.log2(ysum_rethi)
 log2_rels_strict_hi = (pool["log2_base"] + pool["dV"]) + math.log2(ysum_strict_hi)
 ecm_coll_succ = 0.999999
 ecm_rel_keep = 1.0 - 29.0 * (1.0 - ecm_coll_succ)
 det_cred_pen = -math.log2(float(coll.get("det_credited", 0.99)) * ecm_rel_keep)
 margin_net = (log2_rels_rethi - det_cred_pen) - (log2_Up + math.log2(op["exc"]))
 margin_strict_hi = (log2_rels_strict_hi - det_cred_pen) - (log2_Up + math.log2(op["exc"]))
 assert margin_net >= 0.025 and margin_strict_hi >= (0.06 if det.get("gate_mode") == "cold_np_2d" else 0.012) and margin_strict_hi >= 4.5 * pool["se_y_bits"]
 _se_sh_b = math.sqrt(var_sh_tot) / (ysum_strict_hi * LN2)
 log2_rels_2se_live = log2_rels_strict_hi - det_cred_pen - 2.0 * max(_se_sh_b, pool["se_y_bits"])
 assert log2_rels_2se_live >= pool["log2_rels"]
 assert coll["h2_allow"] >= 1.0 + 8.0 * max(pool["se_c_rel"], pool["se_w_rel"])
 V_lin = 2.0 ** pool["V_kept"]
 p2_mult = pool["p2_mult"]
 N_a_k = 4.0 * (2.0 ** pool["log2_Va"])
 R1_shells = list(pool["R1_shells"])
 Lb_shells = list(pool["Lb_shells"])
 L_max_shells = list(pool["L_max_shells"])
 N7_shells = [2.0 ** x for x in pool["log2_N7_shells"]]
 lb_r1 = float(pool["Lb_over_R1_charged"])
 lmax_c = float(pool.get("L_max_coeff", 0.5))
 for k in range(2):
  assert abs(L_max_shells[k] - lmax_c * R1_shells[k]) < 1e-4 and abs(Lb_shells[k] - lb_r1 * R1_shells[k]) < 1e-4 and L_max_shells[k] < coll["w_tile"]
  Vk = V_lin * v_shares[k]
  assert abs(N_a_k * N7_shells[k] * Lb_shells[k] - Vk) / Vk < 1e-6, f"Shell {k} volume mismatch!"
 w_tile, w_sb, p_m4, p_m4_s = coll["w_tile"], coll["w_sb"], coll["p_m4"], coll["p_m4_s"]
 bp = int(coll["bp"])
 n_slabs = int(coll.get("n_slabs", 15))
 wb2 = int(coll.get("w_b2_mid", 8))
 assert bp == 1 and w_sb == 64 and n_slabs == 7 and w_tile == n_slabs * 64 and max(L_max_shells) + (7.0 if max(p_g_shells) <= float(coll["p_dir"]) else 63.0) < w_tile
 p_lo_g = float(coll.get("p_lo_g", p_lo))
 p_rot = float(coll.get("p_rot", p_lo))
 c_hit_rot = float(coll.get("c_hit_hi_rot", coll["c_hit_hi_u4"]))
 p_w1 = float(coll["p_w1"])
 p_dir = float(coll["p_dir"])
 c_list_w1 = float(coll["c_list_a_w1"])
 c_list_b2 = float(coll["c_list_a_b2"])
 c_mset = float(coll["c_memset_dir"])
 c_lbkt = float(coll["c_lbkt"])
 bld_ovh_sh = [float(x) for x in pool["bld_ovh_shells"]]
 assert len(bld_ovh_sh) == 2
 def price_shell_side(p_hi, side, k):
  N7_k = N7_shells[k]; Lb_k = Lb_shells[k]; Vk = V_lin * v_shares[k]; ovh_k = bld_ovh_sh[k]
  pl = min(p_lo_g if side == "g" else p_lo, p_hi)
  pm = min(p_m4, pl); pms = min(p_m4_s, pm)
  n1al = 1.01 * (2.0 ** log2_li(pms) - 2.0 ** log2_li(float(p_min)))
  n1as = 1.01 * (2.0 ** log2_li(pm) - 2.0 ** log2_li(pms)) if pm > pms else 0.0
  n1b = 1.01 * (2.0 ** log2_li(pl) - 2.0 ** log2_li(pm)) if pl > pm else 0.0
  b1_lk = n1al * float(coll["b1a_long_lk"]) + n1as * float(coll["b1a_short_lk"]) + n1b * float(coll["b1bl_lk"])
  c1al = float(coll["c_hit_lo_m4_" + side]); c1as = float(coll["c_hit_lo_m4_s_" + side]); c1bl = float(coll["c_hit_1bl_" + side])
  ib1 = (math.log(pms / float(p_min)) * c1al + (math.log(pm / pms) * c1as if pm > pms else 0.0) + (math.log(pl / pm) * c1bl if pl > pm else 0.0)) * p2_mult
  ib1 += (b1_lk * N7_k * Lb_k + bp * (n1al + n1as + n1b) * N7_k * 24.0) / Vk
  sp1a = 4.0 * 1.01 * (2.0 ** (2.0 * pm)) / (2.0 * pm * LN2 - 1.0) / 4.0
  sp1b = (bp * 1.01 * (2.0 ** (2.0 * pl) - 2.0 ** (2.0 * pm)) / (2.0 * pl * LN2 - 1.0) / 4.0) if pl > pm else 0.0
  bld = (n1al + n1as + n1b) * (c_list_w1 + ovh_k) * N_a_k + c_lbkt * (sp1a + sp1b) + 6.0 * sp1a + (4.0 * (n1al + n1as) + bp * n1b) / 4.0
  mem = (n1al + n1as + n1b) * 8.0 * N_a_k + 8.0 * (sp1a + sp1b) + 64.0 * sp1a
  ipr = ihi = 0.0
  if p_hi > pl:
   sb32 = Lb_k / float(w_sb) + 1.5
   p1h = min(p_w1, p_hi)
   if p1h > pl:
    _n_wb = len({int(round((pl + 0.05 * i) / float(det["b1_q_" + side]))) for i in range(int(round((p_hi - pl) * 20)) + 1)})
    assert _n_wb <= 3 and _n_wb * n_slabs * 109 <= 23 * 15 * 60
    pr_hi = min(max(p_rot, pl), p1h)
    if pr_hi > pl:
     n2_r = 1.01 * (2.0 ** log2_li(pr_hi) - 2.0 ** log2_li(pl))
     ipr += bp * n2_r * N7_k * (float(coll["c_tile_hdr_w1"]) + coll["c_b2_row_k0"] + sb32 * float(coll["c_sb_hdr_u4"])) / Vk
     ihi += math.log(pr_hi / pl) * c_hit_rot * p2_mult
     sp2_r = 4.0 * bp * 1.01 * (2.0 ** (2.0 * pr_hi) - 2.0 ** (2.0 * pl)) / (2.0 * pr_hi * LN2 - 1.0) / 4.0
     bld += n2_r * (c_list_w1 + ovh_k) * N_a_k + c_lbkt * sp2_r + bp * n2_r
     mem += n2_r * 8.0 * N_a_k + 8.0 * sp2_r
    if p1h > pr_hi:
     n2_s = 1.01 * (2.0 ** log2_li(p1h) - 2.0 ** log2_li(pr_hi))
     ipr += bp * n2_s * N7_k * (float(coll["c_tile_hdr_w1"]) + coll["c_b2_row_k0"] + sb32 * float(coll["c_sb_hdr_u4"])) / Vk
     ihi += math.log(p1h / pr_hi) * float(coll["c_hit_hi_u4"]) * p2_mult
     sp2_s = bp * 1.01 * (2.0 ** (2.0 * p1h) - 2.0 ** (2.0 * pr_hi)) / (2.0 * p1h * LN2 - 1.0) / 4.0
     bld += (n2_s / 4.0) * (c_list_w1 + ovh_k) * N_a_k + c_lbkt * sp2_s + bp * (n2_s / 4.0)
     mem += (n2_s / 4.0) * 8.0 * N_a_k + 8.0 * sp2_s
    ihi += bp * (23.0 * 15.0 * 60.0) / (N_a_k * Lb_k)
   p2h = min(p_dir, p_hi)
   if p2h > p_w1:
    n2_8 = 1.01 * (2.0 ** log2_li(p2h) - 2.0 ** log2_li(p_w1))
    cand_bd = 1.0 + wb2 / Lb_k
    ipr += bp * n2_8 * N7_k * (float(coll["c_tile_hdr_w8"]) + coll["c_b2_row_k0"] + sb32 * float(coll["c_sb_hdr_u2"])) / Vk
    ihi += math.log(p2h / p_w1) * float(coll["c_hit_hi_u2"]) * cand_bd * p2_mult
    sp2_8 = bp * 1.01 * (2.0 ** (2.0 * p2h) - 2.0 ** (2.0 * p_w1)) / (2.0 * p2h * LN2 - 1.0) / 4.0
    bld += (n2_8 / 4.0) * (c_list_b2 + ovh_k) * N_a_k + c_lbkt * (sp2_8 / wb2) + bp * (n2_8 / 4.0)
    mem += (n2_8 / 4.0) * 8.0 * N_a_k + 8.0 * (sp2_8 / wb2)
   if p_hi > p_dir:
    np_pan = 64; dx = (p_hi - p_dir) / np_pan
    for pi in range(np_pan):
     x0 = p_dir + pi * dx; x1 = x0 + dx; xm = 0.5 * (x0 + x1); pm_v = 2.0 ** xm
     n_p = 1.01 * (2.0 ** log2_li(x1) - 2.0 ** log2_li(x0))
     lam = w_sb * N_a_k / pm_v; p_ne = 1.0 - math.exp(-lam); ovf_m = max(0.0, lam - p_ne)
     bld += (n_p / 4.0) * ((pm_v / w_sb) * c_mset + N_a_k * (11.25 + ovh_k + 3.0 * (ovf_m / lam)) + 1.0)
     mem += (n_p / 4.0) * (8.0 * (pm_v / w_sb) + 16.0 * N_a_k * p_ne)
     c_sb_d = 3.5 + 13.0 * p_ne + 11.0 * ovf_m + 1.54 * lam
     ipr += bp * n_p * N7_k * (coll["c_tile_hdr"] + coll["c_b2_row_k0"] + 18.0 + sb32 * c_sb_d) / Vk
  return bld, mem, ib1 + ipr + ihi
 bg_tot = bf_tot = ipc_sieve = mem_tbl_peak = 0.0
 for k in range(2):
  bgk, mgk, ipgk = price_shell_side(p_g_shells[k], "g", k)
  bfk, mfk, ipfk = price_shell_side(p_f, "f", k)
  bg_tot += bgk; bf_tot += bfk; ipc_sieve += v_shares[k] * (ipgk + ipfk)
  mem_tbl_peak = max(mem_tbl_peak, mgk + mfk)
 ipc_tot = ipc_sieve + coll["c_scan_zero"] + c_cof_live
 coll_u = pool["V_kept"] + math.log2(ipc_tot * coll["h2_allow"] / UNIT)
 build_u = math.log2((bg_tot + bf_tot) / UNIT)
 rows_d = dict(led["rows"])
 assert coll_u <= rows_d["relation_collection"] + 1e-4, f"coll_u={coll_u:.5f} > {rows_d['relation_collection']}"
 assert build_u <= rows_d["replay_a_tables"] + 1e-4, f"build_u={build_u:.5f} > {rows_d['replay_a_tables']}"
 _sc_mem = 0.055 * float(1 << 60)
 col_own_mem = (1.0 + 64.0 + 8.0) * float(1 << 57)
 gval_exp_mem = 64.0 * N_a_k * sga_mean
 gval_maxbin_mem = 64.0 * N_a_k * (max_cca if max_cca > 0.0 else sga_mean)
 m1a_bld = 16.0 * N_a_k + (64.0 + 224.0) * (2.0 ** p_m4) + w_tile * (1 << 20) + _sc_mem
 m2_rot_bld = 16.0 * N_a_k + 32.0 * (2.0 ** p_rot) + w_tile * (1 << 20) + _sc_mem
 m2_w1_bld = 16.0 * N_a_k + 8.0 * (2.0 ** p_w1) + w_tile * (1 << 20) + _sc_mem
 m2_w8_bld = 16.0 * N_a_k + 8.0 * ((2.0 ** p_dir) / wb2) + w_tile * (1 << 20) + _sc_mem
 _lam_dir = w_sb * N_a_k / (2.0 ** p_g)
 m2_dir_bld = 8.0 * ((2.0 ** p_g) / w_sb) + 16.0 * N_a_k * (1.0 - math.exp(-_lam_dir)) + w_tile * (1 << 20) + _sc_mem
 assert 2.0 ** pool["log2_Va"] < (1 << 55) * 0.95 and col_own_mem + gval_maxbin_mem < 2.0 ** 64 and col_own_mem + 4.0 * float(1 << 60) < 2.0 ** 64, "Fused u8 slab owner + G_val must fit < 2^64 B!"
 assert max(m1a_bld, m2_rot_bld, m2_w1_bld, m2_w8_bld, m2_dir_bld) < 2.0 ** 64, "All 1-owner build peaks must fit < 2^64 B!"
 assert mem_tbl_peak + n_slabs * (col_own_mem + gval_maxbin_mem) < 2.0 ** 120, "Sequential-shell peak tables + slabs must fit < 2^120 B!"
 mem_tbl_tot = mem_tbl_peak
 n_rels_upper_log2 = pool["log2_rels"] + 0.55
 assert n_rels_upper_log2 <= 65.80
 n_rels_upper = 2.0 ** n_rels_upper_log2
 if _use_2d56:
  c_rel_band, band_u_live = band_split_2d_ntt3_cost(48.0, n_rels_upper)
 else:
  np_band = 1.25506 * (2.0 ** 48) / (48.0 * LN2)
  c_rel_band = np_band * (6 * (10 + 12) + 44 + 4) + (13 + 16) * 1024 + (1 << 26)
  band_u_live = math.log2(n_rels_upper * c_rel_band / UNIT)
 assert band_u_live <= rows_d["band_split"]
 ef_e, ef_v = ecm_mean_var(lf, 640, success=ecm_coll_succ)
 eg_e, eg_v = ecm_mean_var(lg, 768, success=ecm_coll_succ)
 assert ef_v == 0.0 and eg_v == 0.0
 import q15_ecm16 as _E16
 _ct2_f = _E16.verify_collection_ladder_t2(48.0, lf, 640, success=ecm_coll_succ, step=12.0, b_min=96, l_min=2)
 _ct2_g = _E16.verify_collection_ladder_t2(48.0, lg, 768, success=ecm_coll_succ, step=12.0, b_min=96, l_min=2)
 assert _ct2_f["ok"] and _ct2_g["ok"] and min(_ct2_f["min_iv_ratio"], _ct2_g["min_iv_ratio"]) >= 1.0
 c_ecm_rel = 13.0 * ef_e + 14.0 * mr_instr(640) + 13.0 * (1 << 26) + 16.0 * eg_e + 17.0 * mr_instr(768) + 16.0 * (1 << 26)
 ew_ecm_live = (c_ecm_rel / UNIT) * n_rels_upper
 assert (2.0 ** rows_d["ecm_split_expected"]) - ew_ecm_live > 0
 assert n_rels_upper >= (2.0 ** pool["log2_rels"]) * 1.46 and ecm_rel_keep < 1.0
 _h3 = verify_h3_ladder_and_fit(la, log2_Up, run_u12=False, op=op, nf_cond=nf_cond_mean, ng_cond=ng_cond_mean, coll=coll)
 k5_live = _h3["k5_live"]
 assert led["cap_abort"] == 0.0
 assert la["tab_ratio_charged"] == 1.0 and la["n_owners"] == 1 and la["te"] == 0
 N = 2.0 ** (log2_Up + math.log2(la["nl_cap"]))
 N_sw = 2.0 ** (log2_Up + math.log2(la["sw_cap"]))
 m, n, n_sm = la["m"], la["n"], la["n_sm"]
 la_mem_full = 2.0 * N_sw * float(la.get("bytes_per_slot", 128.0))
 horner_1own_mem = 2.0 * N_sw * 32.0
 _n_proj_own = int(la.get("n_proj_owners", 16))
 la_proj_mem = (124.0 * 32.0 * N + 128.0 * 32.0 * N) / _n_proj_own + 16.0 * N
 _L_bm_mem = (1.0 + 2.0 ** -7) * (N + n_sm) * (1.0 / m + 1.0 / n) + 6.0
 _n_seq_own = 2048
 la_seq_mem = (_L_bm_mem * m * n * 32.0) / _n_seq_own
 _n_pm_own = 1 << 22
 _M_pm_sub = float(1 << math.ceil(math.log2(_L_bm_mem)))
 la_pm_mem = (2.0 * _L_bm_mem * ((m + n) ** 2) * 32.0 + 3.0 * 4.0 * _M_pm_sub * ((m + n) ** 2) * 8.0) / _n_pm_own
 la_gen_vec_mem = _L_bm_mem * n * 32.0
 _nu_ub = float(la.get("nonunit_ub", 0.25))
 _n_filt_own = 65536
 filt_mut_mem = (n_rels_upper * (64.0 + 201.0 * (9.0 + _nu_ub) + 7.0 + 201.0 * 10.0 + 160.0)) / _n_filt_own
 _n_purge_own = 16384
 purge_mut_mem = (n_rels_upper * 1241.0) / _n_purge_own
 assert filt_mut_mem <= 8.0 * (2.0 ** 60) and purge_mut_mem <= 8.0 * (2.0 ** 60)
 assert all((1.0 - x["exp_unit"]) <= _nu_ub for x in la["ladder"][4:])
 n_mat_own = int(la.get("n_mat_owners", 16))
 assert 1.0 - (la["eu_26"] - 2.0 * la["se_eu_26"]) <= _nu_ub
 _u_ir = float(la.get("unit_ir", 7.65))
 assert la["k5_charged"] >= (1.0 - _nu_ub) * _u_ir + _nu_ub * 22.0 and float(la.get("k5_horner_charged", 14.0)) >= (1.0 - _nu_ub) * 9.60 + _nu_ub * 24.0
 _k5_h_live = (1.0 - _nu_ub) * 9.60 + _nu_ub * 24.0
 _k5_h_chg = float(la.get("k5_horner_charged", 14.0))
 assert all(_k5_h_chg > float(x["k5"]) + 1.95 for x in la["ladder"])
 _w_max_row = 4096
 assert _w_max_row < 0xFFFF
 mat_shard_mem = (N_sw * (64.0 + 201.0 * (8.0 + _nu_ub) + 7.0)) / n_mat_own + (64.0 + _w_max_row * 9.0)
 _w_row_avg = 8.0 + 201.0 + (201.0 * _nu_ub) / 8.0 + 7.0 / 8.0
 _c_sm4 = float(la["c_stream_mat"]); _c_sm1 = float(la["c_stream_mat_1vec"])
 _ops_row_agg = 1.0625 * _w_row_avg + 24.0
 _nbnd = max(4, int(la.get("bytes_per_slot", 128)) // 32)
 assert _c_sm4 >= _ops_row_agg / float(_nbnd) and _c_sm1 >= _ops_row_agg
 assert max(la_mem_full, horner_1own_mem, la_proj_mem, mat_shard_mem, la_seq_mem, la_pm_mem, la_gen_vec_mem, filt_mut_mem, purge_mut_mem) < 2.0 ** 64
 _c_xproj = float(la.get("c_xproj", 70.0))
 assert _c_xproj >= 64.5
 c_prod = (la["sw_cap"] / la["nl_cap"]) * (201.0 * la["k5_charged"] * la["tab_ratio_charged"] + la["c_row_chi"] + _c_sm4)
 _c_rc1 = float(la.get("c_row_chi_1vec", la["c_row_chi"]))
 c_prod_horner = (la["sw_cap"] / la["nl_cap"]) * (201.0 * _k5_h_chg * la["tab_ratio_charged"] + _c_rc1 + _c_sm1)
 bw_sig = 2.0 ** -7
 kap = ((1.0 + bw_sig) * (N + n_sm) + 6.0 / (1.0 / m + 1.0 / n)) / N
 per_n2 = (c_prod + _c_xproj) * (n / m + 1.0) * kap + (1.0 / m + (1.0 + 1.0 / 128.0) / n) * (c_prod_horner + n * (97.0 + 4.5) + MONT5)
 la_u = math.log2((N * N * per_n2 + N * (m + n) * MONT5) / UNIT)
 L_bm = (1.0 + bw_sig) * (N + n_sm) * (1.0 / m + 1.0 / n) + 6.0
 t_bm = m + n; depth_bm = math.ceil(math.log2(L_bm)); k_bm = math.ceil(math.log2(4.0 * L_bm))
 assert (1 << k_bm) <= (1 << 53) and t_bm * L_bm * (1 << 128) < NTT4_PROD
 w_base_bm = L_bm * m * (t_bm ** 2) * MONT5
 w_rec_bm = 2.0 * depth_bm * (8.0 * L_bm) * (1536.0 * (t_bm ** 3) + (t_bm ** 2) * (1536.0 * k_bm + 6220.0))
 gen_u = math.log2((w_base_bm + w_rec_bm) / UNIT)
 assert la_u <= rows_d["linear_algebra"] and gen_u <= rows_d["matrix_generator"]
 _RCTX[:] = [(ret_f, ret_g_sh, tf_u8, sbf, sbg, log2_rels_h, _ret_2d_cb, det)]
 return dict(
  c_cof_2d_upper_live=round(c_cof_live, 5), fbatch_4band_id_err=fbatch_id_err, sga_mean=sga_mean,
  ret_mult_f_min=round(ret_mult_f_min, 5), ret_mult_g_min=round(ret_mult_g_min, 5),
  nf_cond_mean=round(nf_cond_mean, 3), ng_cond_mean=round(ng_cond_mean, 3), max_bg_bin_covered=max_bg_seen,
  log2_rels_2d_mid=round(log2_rels_h, 6), log2_rels_2d_rethi=round(log2_rels_rethi, 6),
  log2_rels_2d_strict_hi=round(log2_rels_strict_hi, 6), log2_rels_2se_live=round(log2_rels_2se_live, 6),
  margin_net_rethi_bits=round(margin_net, 5), margin_strict_hi_bits=round(margin_strict_hi, 5),
  L_max_shells=[round(x, 2) for x in L_max_shells], Lb_shells=[round(x, 2) for x in Lb_shells],
  ipc_sieve=round(ipc_sieve, 4), ipc_tot=round(ipc_tot, 4), coll_u=round(coll_u, 6), build_u=round(build_u, 4),
  pt_own_frac=round(_pt_mem_own / (2.0 ** 64), 4), pt_sub_max_log2_B=round(math.log2(_sub_l11_max), 3),
  slab_owner_eib=round(col_own_mem / (2.0 ** 60), 3),
  gval_exp_eib=round(gval_exp_mem / (2.0 ** 60), 6),
  gval_maxbin_eib=round(gval_maxbin_mem / (2.0 ** 60), 4),
  m1a_bld_eib=round(m1a_bld / (2.0 ** 60), 3), m2_rot_bld_eib=round(m2_rot_bld / (2.0 ** 60), 3),
  m2_w8_bld_eib=round(m2_w8_bld / (2.0 ** 60), 3),
  max_1own_bld_eib=round(max(m1a_bld, m2_rot_bld, m2_w1_bld, m2_w8_bld, m2_dir_bld) / (2.0 ** 60), 3),
  mem_tables_log2_B=round(math.log2(mem_tbl_tot), 3),
  band_u=round(band_u_live, 4), ecm_u=round(math.log2(ew_ecm_live), 4), ecm_var_live=0.0, ecm_rel_keep=round(ecm_rel_keep, 6),
  coll_ecm_t2_intervals=_ct2_f["intervals_checked"] + _ct2_g["intervals_checked"],
  coll_ecm_t2_min_ratio=min(_ct2_f["min_iv_ratio"], _ct2_g["min_iv_ratio"]),
  k5_live=round(k5_live, 4), k5_horner_live=round(_k5_h_live, 4), la_u=round(la_u, 6), gen_u=round(gen_u, 4),
  la_mem_full_log2=round(math.log2(la_mem_full), 3), la_proj_mem_log2=round(math.log2(la_proj_mem), 3), n_proj_owners=_n_proj_own,
  la_seq_mem_log2=round(math.log2(la_seq_mem), 3), n_seq_owners=_n_seq_own,
  la_pm_mem_log2=round(math.log2(la_pm_mem), 3), n_pm_owners=_n_pm_own,
  la_gen_vec_mem_log2=round(math.log2(la_gen_vec_mem), 3), n_filt_owners=_n_filt_own,
  filt_mut_mem_log2=round(math.log2(filt_mut_mem), 3), purge_mut_mem_log2=round(math.log2(purge_mut_mem), 3),
  mat_shard_mem_log2=round(math.log2(mat_shard_mem), 3), n_mat_owners=n_mat_own,
  c_stream_mat=float(la["c_stream_mat"]), N_la=N, N_sw=N_sw, f_prim_mc_2m=round(f_prim_tot, 6),
 )
def check_hx_filtered_live():
 seeds = (1, 2, 3, 4)
 first_res = None
 seed_summaries = []
 for sd in seeds:
  res = run_hx_on_filtered_z12(log2U=12, seed=sd, m=12, n=8, s_sm=4, lf=72.00, lg=72.36, nf=540.7, ng=662.6, excess=0.605)
  assert (
   res["checks_ok"] and res["l_rec_strict_lower_tri"] and res["prod_eq_schur"]
   and res["pm_basis_lead_sm_nonzero"] and res["pm_basis_zero_sm_ctrl_zero_vec"]
   and res["pm_basis_horner_passes"] == 1 and res["rank_M"] == res["N"]
   and res["rank_A"] == res["D"] - 1 and res["kernel_eq_zero"] and res["recovered_true_kernel"]
   and res["post_peel_cols_lost"] == 0 and res["post_merge_cols_lost"] == 0
   and res["repurge_backsub_errors"] == 0 and res["n_repurge_backsub"] == res["repurge_stack_len"]
   and res["purge_backsub_errors"] == 0 and res["n_purge_backsub"] > 0
   and res["n_reconstruct_unit"] == 0 and res["all_2core_rels_zero"]
   and res["recovered_cols_match_true"] and res["cols_unrecovered_tri"] == 0
   and res["backsub_2core_exact"] and res["final_surplus"] == 6
  )
  if first_res is None:
   first_res = dict(res)
  seed_summaries.append(dict(seed=sd, N=res["N"], D=res["D"], final_surplus=res["final_surplus"], rank_M=res["rank_M"], rank_A=res["rank_A"]))
 first_res["n_seeds_checked"] = len(seeds)
 first_res["multi_seed_full_rank"] = seed_summaries
 return first_res
def main():
 raw = sys.stdin.read().strip()
 req = json.loads(raw) if raw else {}
 allowed_keys = {"part", "descent_mesh"}
 if not set(req).issubset(allowed_keys):
  raise ValueError("audit_cm.py accepts {}, {'part':'core'|'evidence'|'diagnostics'|'all'}, or {'descent_mesh':384}")
 part = req.get("part", "core")
 if part not in ("core", "diagnostics", "evidence", "all"):
  raise ValueError("part must be 'core', 'evidence', 'diagnostics', or 'all'")
 import unitdomain as _UD
 import verify_q15_descent as _VD
 data = _UD.load_pkg_tables(ROOT)
 _dm = req.get("descent_mesh", 384)
 if _dm not in (384,):
  raise ValueError("descent_mesh must be 384")
 def _peak_mib():
  """peak RSS in MiB: ru_maxrss is KiB on Linux (the hosted container) and bytes on Darwin."""
  try:
   import resource as _rs
   _v = _rs.getrusage(_rs.RUSAGE_SELF).ru_maxrss
   return _v / 1024.0 if sys.platform != "darwin" else _v / 1048576.0
  except Exception:
   return -1.0
 out = {}
 ck = {}
 _t_part = time.perf_counter()
 toy = json.loads(lzma.decompress(base64.b85decode((ROOT / "toy_e2e.b85").read_bytes())).decode())
 def _prog(name):
  """one stderr line per diagnostics check (stdout stays a single JSON object): the
  hosted runner captures stderr separately, so completed checks stay visible as
  evidence even if a later check were killed (the r4 exit-137 lesson)."""
  rss = " rss_MiB=%.1f" % _peak_mib()
  print("[audit_cm diagnostics] %s ok t=%.2fs%s" % (name, time.perf_counter() - _t_part, rss), file=sys.stderr, flush=True)
 # r4 parts: evidence = the premise checks offered to the hosted follow-up; diagnostics = host-only
 # supporting sweep; all = core + evidence + diagnostics (host only).
 if part in ("diagnostics", "all"):
  out["murphy_alpha_exact_live"] = _UD.verify_murphy_alpha_live(data["operating_point"], U_BLS, primes_upto, pgcd_mod, y_pow_z, add_phi15_z, sub_phi15_z, mul_phi15_z, pow_phi15_z, scale_phi15_z, norm_q15_z, rho_db); ck["murphy_alpha_exact_live"] = True; _prog("murphy_alpha_exact_live")
  out["real_fb_joint_coll_live"] = _UD.verify_real_fb_joint_coll(data["pool"]["voronoi_units_10"], build_G1w, build_WS_1w, mat_mul, M_1W, PHI15, y_pow_z, add_phi15_z, sub_phi15_z, mul_phi15_z, pow_phi15_z, scale_phi15_z, norm_q15_z, pgcd_mod, primes_upto, rho_db, Retention); ck["real_fb_joint_coll_live"] = True; _prog("real_fb_joint_coll_live")
  out["toy_e2e_dlp"] = check_toy_e2e_dlp(toy); ck["toy_e2e_dlp"] = True; _prog("toy_e2e_dlp")
  out["filtsim_and_hx_live"] = check_hx_filtered_live(); ck["filtsim_and_hx_live"] = True; _prog("filtsim_and_hx_live")
  out["missing_recon_6b_live"] = missing_recon_z12(14, 0, lf=74.40, lg=74.76, nf=537.5, ng=662.4, excess=0.44, p_f=60.0, p_g=61.3, ret_f=0.890, ret_g=0.799, sbf=359.0, sbg=359.0, sl_g_tgt=428.0, delta_jw=55, q_step=4.0); ck["missing_recon_6b_live"] = True; _prog("missing_recon_6b_live")
 if part in ("evidence", "all"):
  _gl = verify_geometric_gate_laws_z12(data["collection"]["det"], data["pool"])
  assert _gl["checks_ok"] is True
  out["geometric_gate_laws"] = _gl; ck["geometric_gate_laws"] = True; _prog("geometric_gate_laws")
  import q15_exact_h5_diag as _EH5
  _dq = _EH5.verify_q15_dq_cohort(ROOT / "z15_dq_cohort.b85", data["pool"])
  assert _dq["checks_ok"] is True and _dq["live"]["n_rels"] >= 1 and _dq["n_sample_slots"] >= 32
  out["z15_dq_cohort"] = _dq; ck["z15_dq_cohort"] = True; _prog("z15_dq_cohort")
  _h3r = verify_h3_ladder_and_fit(data["la"], data["operating_point"]["log2_Up"], run_u12=True, op=data["operating_point"], nf_cond=537.487, ng_cond=662.414, coll=data["collection"])
  _u12p = _h3r.get("live_u13_seed1")
  # the genuine filtered/HX check costs ~5 s; on the single hosted follow-up (20 s / 256 MiB)
  # only the H3 ladder + the two r4 premise checks run (genuine_q15_hx is null there and is
  # re-derived by the host-only diagnostics part / part='all').
  _gen = verify_genuine_q15_filter_hx_live(toy, primes_upto, PHI15, y_pow_z, sub_phi15_z, mul_phi15_z, pow_phi15_z, scale_phi15_z, norm_q15_z, pgcd_mod, pmul_mod, prem_mod, u12_proxy=_u12p) if part == "all" else None
  out["h3_ladder_and_genuine_q15_hx"] = dict(h3=_h3r, genuine_q15_hx=_gen)
  ck["h3_ladder_and_genuine_q15_hx"] = True; _prog("h3_ladder_and_genuine_q15_hx")
  out["unplanted_two_sided_bw"] = unplanted_two_sided_bw_check()
  assert out["unplanted_two_sided_bw"]["pm_basis_lead_sm_nonzero"] and out["unplanted_two_sided_bw"]["pm_basis_zero_sm_ctrl_zero_vec"] and out["unplanted_two_sided_bw"]["pm_basis_horner_passes"] == 1
  ck["unplanted_two_sided_bw"] = True; _prog("unplanted_two_sided_bw")
 if part == "diagnostics":
  out["h3_ladder_and_genuine_q15_hx"] = dict(h3=None, genuine_q15_hx=verify_genuine_q15_filter_hx_live(toy, primes_upto, PHI15, y_pow_z, sub_phi15_z, mul_phi15_z, pow_phi15_z, scale_phi15_z, norm_q15_z, pgcd_mod, pmul_mod, prem_mod))
  ck["h3_ladder_and_genuine_q15_hx"] = True; _prog("h3_ladder_and_genuine_q15_hx")
  out["lq_g120_ht_live"] = verify_pool_2adic_live(data["pool"], data["operating_point"], run_ht_mc=True, ht_only=True); ck["lq_g120_ht_live"] = True; _prog("lq_g120_ht_live")
  dres = _VD.run_all_checks(root_dir=ROOT, seed=1, mesh=_dm, run_diagnostics=True, core_checks=False)
  assert dres["all_ok"] is True and dres["mini_adaptive_campaign"]["checks_ok"] is True and dres["mini_adaptive_campaign"]["live_witnesses_replayed"] >= 3
  assert dres["mini_adaptive_campaign"]["full16d_k1_cohort"]["combined_zero_count"] == 0 and dres["mini_adaptive_campaign"]["prod_raw_lq_survey"]["all38_below_1x"] == 0 and dres["mini_adaptive_campaign"]["prod_raw_lq_survey"]["reached_below_1x"] == 0
  assert dres["live_full16d_k1_gen"]["total_ideals"] >= 32 and dres["live_full16d_k1_gen"]["total_empty"] == 0 and dres["live_full16d_k1_gen"]["reached_children"] >= 12
  assert dres["prod_q70_cert_diag"]["radius_rescaling"] is False and dres["prod_q70_cert_diag"]["bound_cell_screened"] is True and dres["prod_q70_cert_diag"]["exact_norms_floor_checked"] is True and dres["prod_q70_cert_diag"]["cells_per_lattice"] == 32 and dres["prod_q70_cert_diag"]["n_checked"] == 4 and dres["prod_q70_cert_diag"]["n_below_1x"] == 0 and dres["prod_q70_cert_diag"]["min_ratio"] >= 2.0
  assert dres["joint_smooth_700k"]["ok"] is True and dres["highbit_prod_diag"]["ok"] is True
  _eh5 = dres["exact_deg72_h5"]
  assert _eh5["usable_implies_surv"] is True and _eh5["disjoint_c12_orbits"] == 100 and _eh5["live_replays"] == 6 and _eh5["pooled_obs_over_mu_pred_2core"] >= 1.0
  out["q15_modeA_descent_diagnostics"] = dres; ck["q15_modeA_descent_diagnostics"] = True; _prog("q15_modeA_descent_diagnostics")
 if part in ("diagnostics", "evidence"):
  res = dict(checks_ok=all(ck.values()), part=part, checks=ck, summary=out)
  print(json.dumps(res, separators=(",", ":")))
  if not res["checks_ok"]:
   raise SystemExit(1)
  return
 out["algebra_bls12"] = check_algebra_bls12(); ck["algebra_bls12"] = True
 out["sigmaB_exactness"] = check_sigmaB_exactness(); ck["sigmaB_exactness"] = True
 out["coll_la_core"] = check_coll_la_core(data); ck["coll_la_core"] = True
 out["anchor_norms"] = check_anchor_norms(data["pool"]["anchors"])
 out["pool_2adic_live"] = verify_pool_2adic_live(data["pool"], data["operating_point"], run_ht_mc=(part == "all"), ret_ctx=_RCTX[0])
 ck["anchor_norms"] = True
 out["voronoi_exact"] = check_voronoi_exact(data); ck["voronoi_exact"] = True
 out["srt_toy"] = srt_toy_check(); ck["srt_toy"] = True
 _dp_kern = data.get("descent_kernels", {"lll_node": 2.0 ** 40.0, "lll_boot": 2.0 ** 47.0, "pair_setup": 2.0 ** 35.2, "bound_cell": 4400.0})
 out["kernels_symbolic"] = verify_kernels_symbolic(
  (ROOT / "KERNELS.md").read_text() + "\n" + (ROOT / "KERNELS_LA.md").read_text(),
  data["collection"], data["la"], R_BLS,
  float(_dp_kern["lll_node"]), float(_dp_kern["lll_boot"]), _dp_kern,
  sga_mean=out["coll_la_core"]["sga_mean"], lb_live=min(data["pool"]["Lb_shells"]),
 )
 ck["kernels_symbolic"] = True
 dres = _VD.run_all_checks(root_dir=ROOT, seed=1, mesh=_dm, run_diagnostics=(part == "all"))
 out["q15_modeA_descent"] = dres; ck["q15_modeA_descent"] = True
 _cl = out["coll_la_core"]; _op = data["operating_point"]; _led = data["ledger"]
 assert dres["all_ok"] is True and dres["mode"] == "pure_k1_boole_wald_iid_boot"
 assert dres["nb_r"] == 1.0 and dres["nb_alpha"] == 0.5 and dres["p0_floor"] == 0.001
 assert dres["phi_tree"] <= 0.48 and dres["boot_phi"] == 0.0 and dres["p_descent_fail"] == 0.0
 if part == "all":
  assert dres["mini_adaptive_campaign"]["checks_ok"] is True and dres["mini_adaptive_campaign"]["live_witnesses_replayed"] >= 3
  assert dres["mini_adaptive_campaign"]["full16d_k1_cohort"]["combined_zero_count"] == 0 and dres["mini_adaptive_campaign"]["prod_raw_lq_survey"]["all38_below_1x"] == 0 and dres["mini_adaptive_campaign"]["prod_raw_lq_survey"]["reached_below_1x"] == 0
  assert dres["live_full16d_k1_gen"]["total_ideals"] >= 32 and dres["live_full16d_k1_gen"]["total_empty"] == 0 and dres["live_full16d_k1_gen"]["reached_children"] >= 12
  assert dres["prod_q70_cert_diag"]["radius_rescaling"] is False and dres["prod_q70_cert_diag"]["bound_cell_screened"] is True and dres["prod_q70_cert_diag"]["exact_norms_floor_checked"] is True and dres["prod_q70_cert_diag"]["cells_per_lattice"] == 32 and dres["prod_q70_cert_diag"]["n_checked"] == 4 and dres["prod_q70_cert_diag"]["n_below_1x"] == 0 and dres["prod_q70_cert_diag"]["min_ratio"] >= 2.0
  assert dres["joint_smooth_700k"]["ok"] is True and dres["highbit_prod_diag"]["ok"] is True
 assert dres["hea_surv_analytic"]["ok"] is True
 _eh5 = dres["exact_deg72_h5"]
 assert _eh5["usable_implies_surv"] is True and _eh5["disjoint_c12_orbits"] == 100 and _eh5["live_replays"] >= (6 if part == "all" else 2) and _eh5["pooled_obs_over_mu_pred_2core"] >= 1.0
 assert dres["pm_log2_rels"] <= _op["log2_Up"] + math.log2(_op["exc"]) and dres["pm_log2_rels"] <= _cl["log2_rels_2se_live"]
 assert dres["pm_main_lb_f"] <= _op["lf"] + 1e-9 and dres["pm_main_lb"] <= _op["lg"] + 1e-9
 assert abs(dres["pm_main_nf"] - _cl["nf_cond_mean"]) <= 3.0 and abs(dres["pm_main_ng"] - _cl["ng_cond_mean"]) <= 3.0
 assert abs(dres["pm_alpha_f"] - _op["alpha_f"]) < 1e-9 and abs(dres["pm_alpha_g"] - _op["alpha_g_total"]) < 1e-9
 assert dres["pm_pair_setup"] == float(_dp_kern["pair_setup"]) == 2.0 ** 35.2
 assert dres["pm_lll_node"] == float(_dp_kern["lll_node"]) == 2.0 ** 40.0
 assert dres["pm_lll_boot"] == float(_dp_kern["lll_boot"]) == 2.0 ** 47.0
 assert dres["pm_bound_cell"] == float(_dp_kern["bound_cell"]) == 4400.0 and dres["pm_sieve_hit"] == 1400.0
 assert dres["pm_ret_mult_f"] <= _cl["ret_mult_f_min"] and dres["pm_ret_mult_g"] <= _cl["ret_mult_g_min"]
 assert dres["ntt3_stage2_ecm"]["ok"] is True and dres["e16_fvor_live"]["unit_dup_violations"] == 0
 _t16_ecm = dres["t16_edwards_ecm"]
 assert (
  dres["eager_all_100pct"] is True and dres["linear_miss_retention"] is True
  and dres["f4_counterexample_rejected"] is True and dres["t16_edwards_ecm_ok"] is True
  and _t16_ecm["torsion"] == 12 and _t16_ecm["nl_rank_ge1"] is True and _t16_ecm["tors_z2xz8_q"] is True
  and _t16_ecm["emp_composite_mode"] is True and _t16_ecm["stage2_tree_bisect_ok"] is True
  and _t16_ecm["stage2_zero_leaf_skip_ok"] is True and _t16_ecm["stage2_raw_zero_leaf_ok"] is True
  and _t16_ecm["stage2_subfactor_zero_ok"] is True and _t16_ecm["multicurve_miss_tail_ok"] is True
  and _t16_ecm["emp_p1"] >= _t16_ecm["model_p1_lo"]
  and _t16_ecm["emp_balanced_p1"] >= _t16_ecm["model_p1_lo"]
  and _t16_ecm["emp_tri_p1"] >= _t16_ecm["model_p1_lo"]
 )
 import q15_descent16 as _DS
 for _u_chk in (1032.0 / 1024.0, 2.0, 3080.0 / 1024.0, 3306.0 / 1024.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 14.0, 14.0 + 1.0 / 1024.0, 14.5, 15.0):
  _re_u = rho_exact(_u_chk)
  assert _DS.rho_lo(_u_chk) < _re_u < _DS.rho_hi(_u_chk), f"Dickman enclosure failed at u={_u_chk}"
 _st_q15 = json.loads(lzma.decompress(base64.b85decode("".join((ROOT / "q15_stats.b85").read_text().split()))).decode())
 _Pm_c = _DS.P()
 _DS.load_stats(_st_q15, _Pm_c)
 _miss_ratios_f = []; _miss_floor_f = []
 _l2_floor = _op["log2_Up"] + math.log2(_op["exc"])
 for _mf_all in range(200, 3001, 100):
  _dm_f = _DS.miss_side(math.ceil(4 * _mf_all / _Pm_c.LX), _Pm_c.LOG2_RELS, _Pm_c.MAIN_UF, _Pm_c.LX, _Pm_c.MAIN_LB_F, _Pm_c.ORBIT, _Pm_c.P_SIEVE_F, _Pm_c.RET_MULT_F)
  _cm_f = _DS.miss_side(math.ceil(4 * _mf_all / _Pm_c.LX), _cl["log2_rels_2se_live"], _cl["nf_cond_mean"] / _op["lf"], _Pm_c.LX, _op["lf"], _Pm_c.ORBIT, data["collection"]["p_f"], _cl["ret_mult_f_min"])
  _cf_fl = _DS.miss_side(math.ceil(4 * _mf_all / _Pm_c.LX), _l2_floor, _cl["nf_cond_mean"] / _op["lf"], _Pm_c.LX, _op["lf"], _Pm_c.ORBIT, data["collection"]["p_f"], _cl["ret_mult_f_min"])
  _miss_ratios_f.append(_dm_f / _cm_f); _miss_floor_f.append(_dm_f / _cf_fl)
 _miss_ratios_g = []; _miss_floor_g = []
 for _mg_all in range(200, 3001, 100):
  _dm_g = _DS.miss_side(math.ceil(4 * _mg_all / _Pm_c.LX), _Pm_c.LOG2_RELS, _Pm_c.MAIN_UG, _Pm_c.LX, _Pm_c.MAIN_LB, _Pm_c.ORBIT, _Pm_c.P_SIEVE_G, _Pm_c.RET_MULT_G)
  _cm_g = _DS.miss_side(math.ceil(4 * _mg_all / _Pm_c.LX), _cl["log2_rels_2se_live"], _cl["ng_cond_mean"] / _op["lg"], _Pm_c.LX, _op["lg"], _Pm_c.ORBIT, min(data["collection"]["p_g_shells"]), _cl["ret_mult_g_min"])
  _cg_fl = _DS.miss_side(math.ceil(4 * _mg_all / _Pm_c.LX), _l2_floor, _cl["ng_cond_mean"] / _op["lg"], _Pm_c.LX, _op["lg"], _Pm_c.ORBIT, min(data["collection"]["p_g_shells"]), _cl["ret_mult_g_min"])
  _miss_ratios_g.append(_dm_g / _cm_g); _miss_floor_g.append(_dm_g / _cg_fl)
 _min_miss_rf = min(_miss_ratios_f); _min_miss_rg = min(_miss_ratios_g)
 _min_floor_rf = min(_miss_floor_f); _min_floor_rg = min(_miss_floor_g)
 assert _min_miss_rf >= 1.18 and _min_miss_rg >= 1.22 and _min_floor_rf >= 1.00 and _min_floor_rg >= 1.05, f"miss_side descent dominance failed: f={_min_miss_rf:.4f}/{_min_floor_rf:.4f}, g={_min_miss_rg:.4f}/{_min_floor_rg:.4f}"
 dres["descent_miss_f_min_ratio"] = round(_min_miss_rf, 4)
 dres["descent_miss_min_ratio"] = round(_min_miss_rg, 4)
 dres["descent_miss_f_floor_ratio"] = round(_min_floor_rf, 4)
 dres["descent_miss_g_floor_ratio"] = round(_min_floor_rg, 4)
 for _lm in (0.1, 1.0, 2.0, 5.0, 10.0, 18.46, 32.0, 100.0, 250.0, 600.0, 700.0, 933.0, 1000.0):
  _lp = 0.18 * _lm
  _p_thin = math.exp(-_lp) * (1.0 + _lp) if _lp < 700.0 else 1e-290
  _p_p3 = math.exp(-_lm) * (1.0 + _lm + 0.5 * _lm * _lm + (_lm ** 3) / 6.0) if _lm < 700.0 else 1e-290
  _ex_thin = math.exp(-_lp) * (1.0 + _lp) if _lp < 709.0 else 0.0
  _ex_p3 = math.exp(-_lm) * (1.0 + _lm + 0.5 * _lm * _lm + (_lm ** 3) / 6.0) if _lm < 709.0 else 0.0
  assert max(_p_p3, _p_thin) >= _ex_thin and max(_p_p3, _p_thin) >= _ex_p3
 dres["missing_exact_thin_dom_ct32"] = True
 _rows_d = dict(_led["rows"])
 assert dres["two_log_units"] <= _rows_d["both_individual_logs_exp"]
 with localcontext() as ctx:
  ctx.prec = 80
  two = Decimal(2); ln2 = two.ln()
  p2 = lambda v: (Decimal(str(v)) * ln2).exp()
  lg2 = lambda v: v.ln() / ln2
  exp_core = sum(p2(v) for _, v in _led["rows"])
  exp_core_l2 = lg2(exp_core)
  assert exp_core_l2 <= Decimal(_led["exp_run_claim"])
  t_run_l2 = Decimal(str(_led["t_run_log2"]))
  assert t_run_l2 == Decimal("124.0")
  p_meter = p2(_led["exp_run_claim"]) / p2(t_run_l2)
  p_meter_110 = Decimal("1.1") * p_meter
  assert p_meter <= Decimal(_led["p_meter_upper"])
  order_d = Decimal(str(R_BLS))
  assert data.get("track") == "bls12-381-g1-ecdlp-plain" and data.get("unit_ir") == UNIT and data.get("g1_unit_ir") == 2000.0
  _g1u = int(data["g1_unit_ir"]); assert int(UNIT) % _g1u == 0
  g1s = Decimal(int(UNIT) // _g1u); assert g1s == Decimal(10)
  _l2_req = Decimal(str(_op["log2_Up"])) + lg2(Decimal(str(_op["exc"])))
  _ecm_keep_d = Decimal(str(_cl["ecm_rel_keep"]))
  _l2_pre = Decimal(str(_cl["log2_rels_2se_live"])) - lg2(_ecm_keep_d)
  _surp_frac = Decimal(1) - p2(_l2_req - _l2_pre)
  assert _surp_frac > Decimal("0.05")
  p_ecm_markov = (Decimal(1) - _ecm_keep_d) / _surp_frac
  fail_main = two ** -66 + two ** -80 + Decimal(2) / order_d + p_ecm_markov
  fail_desc = p_meter + Decimal(4) / order_d
  fail_desc_110 = p_meter_110 + Decimal(4) / order_d
  succ_core = Decimal(1) - fail_main - fail_desc
  succ_head = Decimal(1) - fail_main - fail_desc_110 - two ** -48
  lo = F(_led["p_floor"])
  p_tgt = F(_led.get("p_cold_target", "0.391"))
  assert F(str(succ_head)) >= lo > p_tgt >= F(39, 100)
  K = int(_led["K_gate"])
  assert 0 < K < (1 << 64)
  assert K * lo >= p_tgt * (1 << 64) > (K - 1) * lo
  _wr = p2(_led["exp_run_claim"]) + p2(_led["wrapper_log2"])
  ew_p = lg2(Decimal(1) + Decimal(K) * _wr / (two ** 64))
  assert ew_p < Decimal(_led["claim_p"])
  ew_g1 = lg2(Decimal(1) + Decimal(K) * g1s * _wr / (two ** 64))
  assert ew_g1 < Decimal(_led["claim_g1"])
  _wh = p2(t_run_l2) + p2(_led["wrapper_log2"])
  w_hard_l2 = lg2(_wh)
  w_hard_g1_l2 = lg2(g1s * _wh)
  manifest_ok = False; track_claim = None
  for mp in (ROOT / "submission.json", HERE / "submission.json"):
   if mp.is_file():
    mf = json.loads(mp.read_text())
    sc = mf["claims"][0]["score"]
    declared = F(int(sc["numerator"]), int(sc["denominator"]))
    ev_files = mf["claims"][0].get("evidence", [])
    ex_files = [ex["source"] for ex in mf.get("experiments", []) if "source" in ex]
    if declared == F(_led["claim_g1"]) and ev_files and all((mp.parent / ef).is_file() for ef in ev_files + ex_files):
     track_claim = _led["claim_g1"]
     assert ("2^" + track_claim) in mf["title"]
     assert ("2^" + _led["exp_run_claim"]) in mf["claims"][0]["statement"]
     assert _led["claim_p"] in (mp.parent / "proof.md").read_text()
     manifest_ok = True
    break
  assert manifest_ok and track_claim is not None
  manifest_subbounds_ok = bool(
  manifest_ok and _cl["coll_u"] <= _rows_d["relation_collection"] and _cl["build_u"] <= _rows_d["replay_a_tables"]
  and _cl["la_u"] <= _rows_d["linear_algebra"] and _cl["gen_u"] <= _rows_d["matrix_generator"]
  and dres["two_log_units"] <= _rows_d["both_individual_logs_exp"] and _cl["band_u"] <= _rows_d["band_split"]
  and _cl["ecm_u"] <= _rows_d["ecm_split_expected"] and exp_core_l2 <= Decimal(_led["exp_run_claim"])
  and ew_p < Decimal(_led["claim_p"]) and ew_g1 < Decimal(_led["claim_g1"])
  )
  assert manifest_subbounds_ok
  _q10 = Decimal("1e-10"); _up = lambda d: str(d.quantize(_q10, rounding=ROUND_CEILING))
 out["ledger_gate_claim"] = dict(
  exp_run_log2=str(exp_core_l2)[:18], exp_run_claim=_led["exp_run_claim"],
  t_run_log2=str(t_run_l2), w_hard_log2=str(w_hard_l2)[:18], w_hard_g1_log2=str(w_hard_g1_l2)[:18],
  p_meter=_up(p_meter), p_meter_110=_up(p_meter_110), p_ecm_markov=_up(p_ecm_markov),
  p_descent_fail="0.0",
  succ_core=str(succ_core)[:10], succ_head_110_wrap=str(succ_head)[:10],
  p_floor=_led["p_floor"], p_cold_target=str(p_tgt), K_gate=K, ew_p_log2=str(ew_p)[:18],
  claim_p=_led["claim_p"], ew_g1_log2=str(ew_g1)[:18], claim_g1=track_claim,
  track_claim=track_claim, manifest_subbounds_ok=manifest_subbounds_ok,
 )
 out["doc_code_sync"] = check_doc_code_sync(ROOT, dict(_led, claim_p=track_claim), _op, _cl, dres=dres, p2_live=out["pool_2adic_live"], pool=data["pool"])
 ck["doc_code_sync"] = True
 ck["ledger_gate_claim"] = True
 res = dict(checks_ok=all(ck.values()), checks=ck, summary=out)
 print("[audit_cm] part=%s checks=%d ok=%s wall=%.2fs peak_rss_MiB=%.1f" % (part, len(ck), all(ck.values()), time.perf_counter() - _t_part, _peak_mib()), file=sys.stderr, flush=True)
 print(json.dumps(res, separators=(",", ":")))
 if not res["checks_ok"]:
  raise SystemExit(1)
if __name__ == "__main__":
 main()
