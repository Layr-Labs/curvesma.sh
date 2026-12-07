"""Assembly parsing and per-block instruction counts for flat64-cohort-v33-lane-weighted.

Extracted verbatim from ledger.py so each file stays below the pinned verifier's
65,536-byte per-file default. The four constants mirror ledger.py; ledger.py asserts
they agree, so the two copies cannot drift silently.
"""
from __future__ import annotations
import os
import re
from typing import Dict, List
P_X = 24
B_Y = 65536
YPKT = 64
P0_BATCH = 2048

def _parse_blocks(asm_text: str) -> Dict[str, List[str]]:
  blocks: Dict[str, List[str]] = {}
  cur = "__top__"
  blocks[cur] = []
  for raw in asm_text.splitlines():
    s = raw.split("//", 1)[0].split(";", 1)[0].strip()
    if not s or s.startswith("."):
      continue
    while ":" in s:
      m = re.match(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$", s)
      if not m:
        break
      cur = m.group(1)
      blocks.setdefault(cur, [])
      s = m.group(2).strip()
    if s:
      blocks.setdefault(cur, []).append(s)
  return blocks
def parse_kernel_counts(base_dir: str) -> Dict[str, int]:
  """Parse exact static hot/cold/WC instruction & LS64 counts directly from the 15 .s files."""
  asm_files = (
    "field_fwd_p256.s", "fwd_a_p256.s", "fwd_b_p256.s",
    "bwd_pos_a_p256.s", "bwd_pos_b_p256.s", "bwd_pos_c_p256.s", "bwd_pos_d_p256.s",
    "bwd_neg_a_p256.s", "bwd_neg_b_p256.s", "bwd_neg_c_p256.s", "bwd_neg_d_p256.s",
    "relay1_p256.s", "route_p256.s", "home_a_p256.s", "home_b_p256.s",
  )
  by_file = {fn: _parse_blocks(open(os.path.join(base_dir, fn), encoding="utf-8").read()) for fn in asm_files}
  bf = by_file["field_fwd_p256.s"]
  ba: Dict[str, List[str]] = {}
  for d in by_file.values():
    for k, v in d.items():
      if k == "__top__":
        continue
      assert k not in ba, f"Duplicate label across units: {k}"
      ba[k] = v
  def n(d: Dict[str, List[str]], *lbls: str) -> int:
    return sum(len(d[l]) for l in lbls)
  def ls64_extra(d: Dict[str, List[str]], *lbls: str) -> int:
    """Conservative no-LS64 replacement cost: every ld64b/st64b -> 4x ldp/stp = +3 insns."""
    c = 0
    for l in lbls:
      for ins in d[l]:
        if ins.split()[0].lower() in ("ld64b", "st64b"):
          c += 3
    return c

  gfp_mul_wc = n(bf, "gfp_mul_p256")
  gfp_sqr_wc = n(bf, "gfp_sqr_p256")
  gfp_sub_wc = n(bf, "gfp_sub_mod_p", "L_gsub_ok")
  gfp_add_c = n(bf, "gfp_add_mod_p_canon")
  yprep_frac_wc = n(bf, "yprep_frac256_p256") + 9 * n(bf, "L_yf_loop") + n(bf, "L_yf_done")
  sqn_pro = n(bf, "gfp_sqr_n_p256")
  sqn_body = n(bf, "L_sqn_loop")
  gfp_inv_wc = (
    n(bf, "gfp_inv_p256")
    + 10 * sqn_pro
    + 254 * sqn_body
    + 255 * gfp_sqr_wc
    + 13 * gfp_mul_wc
  )
  yc_pro = n(bf, "ychain_batch_p256")
  yc_fwd_head = n(bf, "L_yc_fwd")
  yc_fwd_l0 = n(bf, "L_yc_fwd_l0")
  yc_fwd_mul = n(bf, "L_yc_mul")
  yc_fnext = n(bf, "L_yc_fnext")
  yc_mid = n(bf, "L_yc_mid")
  yc_bwd_head = n(bf, "L_yc_bwd")
  yc_bwd_mul = n(bf, "L_yc_bwd_mul")
  yc_last = n(bf, "L_yc_last")
  yc_add = n(bf, "L_yc_add")
  yc_epi = n(bf, "L_yc_epi")
  ychain_per_lane_wc = (
    yc_fwd_head + yc_fwd_mul + yc_fnext + yc_bwd_head + yc_bwd_mul + yc_add
    + 5 * gfp_mul_wc + 6 * gfp_sub_wc + 1 * gfp_sqr_wc
  )
  ychain_const_wc = (
    yc_pro + yc_mid + gfp_inv_wc + yc_epi
    + (yc_fwd_l0 - yc_fwd_mul) + (yc_last - yc_bwd_mul) - 3 * gfp_mul_wc
  )
  ychain_batch_wc = ychain_const_wc + B_Y * ychain_per_lane_wc
  ychain_p0_wc = ychain_const_wc + P0_BATCH * ychain_per_lane_wc
  assert ls64_extra(bf, "ychain_batch_p256", "L_yc_fwd", "L_yc_fwd_l0", "L_yc_mul",
                      "L_yc_fnext", "L_yc_mid", "L_yc_bwd", "L_yc_bwd_mul",
                      "L_yc_last", "L_yc_add", "L_yc_epi") == 0
  yprep_wc = (
    n(bf, "yprep_p256", "L_yp_t2_ok", "L_yp_t_ok") + 5 * n(bf, "L_yp_cf")
    + gfp_sqr_wc + 2 * gfp_sub_wc + gfp_mul_wc + 6 * gfp_add_c + 7 * yprep_frac_wc
  )
  ypipe_tx_pkt64_wc = (
    n(bf, "ypipe_tx_pkt64_p256") + (n(bf, "L_yptx_wait") - 2)
    + n(bf, "L_yptx_send") + (YPKT // 8) * n(bf, "L_yptx_64") + n(bf, "L_yptx_done")
  )
  ypipe_tx_pkt64_ls64 = (YPKT // 8) * ls64_extra(bf, "L_yptx_64")
  ypipe_pro_epi = n(bf, "y_pipe_step_p256", "L_ypipe_done")
  ypipe_pkt64_wc = max(
    (n(bf, "L_ypipe_wait_fwd") - 2) + n(bf, "L_ypipe_xfer") + (YPKT // 8) * n(bf, "L_ypipe_fwd64") + n(bf, "L_ypipe_fwd64_end"),
    (n(bf, "L_ypipe_wait_nf") - 2) + n(bf, "L_ypipe_xfer_nofwd") + (YPKT // 8) * n(bf, "L_ypipe_nf64") + n(bf, "L_ypipe_nf64_end"),
  )
  ypipe_pkt64_ls64 = (YPKT // 8) * max(ls64_extra(bf, "L_ypipe_fwd64"), ls64_extra(bf, "L_ypipe_nf64"))
  byd_per_y = 0
  byd_pro_epi = max(n(bf, "batch_y_driver_p256"), n(bf, "batch_y_driver_p256") - 2 + n(bf, "L_byd_bwd_neg")) + n(bf, "L_byd_done")
  assert ls64_extra(bf, "batch_y_driver_p256", "L_byd_bwd_neg", "L_byd_done") == 0
  assert P_X == 24
  fwd_pro_epi = n(ba, "fwd_pair_p256", "L_fp_done")
  fwd_y_ovh = n(ba, "L_fp_y_loop", "L_fp_y_next")
  fwd_y_ls64 = ls64_extra(ba, "L_fp_y_loop")
  assert ba["L_t2e_skeep"][-1] == "b L_t2e_done"
  fwd_t2e_slow_extra = (
    n(ba, "L_t2e_slow")
    + 5 * (n(ba, "L_t2e_sloop") + n(ba, "L_t2e_skeep") - 1)
    + 1
    - 30
  )
  assert fwd_t2e_slow_extra > 0
  def _fwd_dp_hot(u: int) -> int:
    tail_sub = 1 if u == 5 else 0
    return (
      (n(ba, f"L_fp_u{u}") - 4)
      + (n(ba, f"L_fp_efA_ok_{u}") - 4)
      + (n(ba, f"L_fp_efB_ok_{u}") - 4)
      + (n(ba, f"L_fp_mmA_done_{u}") - 4)
      + (n(ba, f"L_fp_mmB_done_{u}") - tail_sub)
    )
  def _fwd_dp_ls64(u: int) -> int:
    return ls64_extra(
      ba, f"L_fp_u{u}", f"L_fp_efA_ok_{u}", f"L_fp_efB_ok_{u}",
      f"L_fp_mmA_done_{u}", f"L_fp_mmB_done_{u}",
    )
  fwd_dp_hot = _fwd_dp_hot(0)
  fwd_dp_ls64 = _fwd_dp_ls64(0)
  for u in range(12):
    exp_u = fwd_dp_hot - 1 if u == 11 else fwd_dp_hot
    assert _fwd_dp_hot(u) == exp_u, f"fwd dual-pair {u} hot mismatch: {_fwd_dp_hot(u)} vs {exp_u}"
    assert _fwd_dp_ls64(u) == fwd_dp_ls64
  fwd_dp_wc = fwd_dp_hot + 16

  assert P_X % 12 == 0
  bwd_pro_epi = n(ba, "bwd_pair_p256", "L_bp_mod12_ok", "L_bp_done") + (P_X // 12 + 1) * n(ba, "L_bp_mod12")
  bwd_y_ovh = n(ba, "L_bp_y_loop", "L_bp_y_next") + (P_X // 12) * (3 + 5 - 1)
  bwd_i2_fold1 = 5
  bwd_i2_cred1 = n(ba, "L_bp_i2_cred1_0")
  bwd_i2_fold2_step = n(ba, "L_bp_i2_fold2_0")
  bwd_flush_stub_wrap = n(ba, "L_flp_x1_0", "L_bp_flush_common")
  bwd_flush_stub_ls64 = ls64_extra(ba, "L_bp_flush_common")
  assert ls64_extra(ba, "L_bpn_flush_common") == bwd_flush_stub_ls64
  def _bwd_copy_hot(pfx, fpfx, fmpfx, u):
    tail_sub = 1 if u in (2, 5, 8) else (5 if u == 11 else 0)
    return (
      (n(ba, f"{pfx}_u{u}") - 4)
      + (n(ba, f"{pfx}_bn_done_{u}") - 4)
      + (n(ba, f"{pfx}_i12_done_{u}") - 4)
      + n(ba, f"{pfx}_tmx2_ok_{u}")
      + (n(ba, f"{pfx}_i2_m1ok_{u}") - 4)
      + (n(ba, f"{pfx}_i1_done_{u}") - 5)
      + n(ba, f"{pfx}_i2_done_{u}", f"{fpfx}_ret_x2_{u}", f"{fmpfx}_ret_x2_{u}")
      + n(ba, f"{fpfx}_ret_x1_{u}", f"{fmpfx}_ret_x1_{u}") - tail_sub
    )
  def _bwd_copy_ls64(pfx, fmpfx, u):
    return ls64_extra(ba, f"{pfx}_u{u}", f"{pfx}_bn_done_{u}", f"{pfx}_i12_done_{u}", f"{pfx}_i2_done_{u}", f"{fmpfx}_ret_x2_{u}")
  bwd_pair_hot = _bwd_copy_hot("L_bp", "L_flp", "L_flm", 1)
  bwd_pair_ls64 = _bwd_copy_ls64("L_bp", "L_flm", 1)
  for u in range(12):
    exp_u = bwd_pair_hot - 1 if u == 0 else bwd_pair_hot
    assert _bwd_copy_hot("L_bp", "L_flp", "L_flm", u) == exp_u
    assert _bwd_copy_hot("L_bpn", "L_flnp", "L_flnm", u) == exp_u
    assert _bwd_copy_ls64("L_bp", "L_flm", u) == bwd_pair_ls64
    assert _bwd_copy_ls64("L_bpn", "L_flnm", u) == bwd_pair_ls64
    assert n(ba, f"L_bp_i2_cred1_{u}") == bwd_i2_cred1 and n(ba, f"L_bpn_i2_cred1_{u}") == bwd_i2_cred1
    assert n(ba, f"L_bp_i2_fold2_{u}") == bwd_i2_fold2_step and n(ba, f"L_bpn_i2_fold2_{u}") == bwd_i2_fold2_step
    assert n(ba, f"L_flp_x1_{u}", "L_bp_flush_common") == bwd_flush_stub_wrap
    assert n(ba, f"L_flnp_x1_{u}", "L_bpn_flush_common") == bwd_flush_stub_wrap
  bwd_pair_wc_arith = bwd_pair_hot + 4 * 4 + bwd_i2_cred1 + bwd_i2_fold1 + bwd_i2_fold2_step
  assert n(ba, "bwd_pair_neg_p256", "L_bpn_mod12_ok", "L_bpn_done") + (P_X // 12 + 1) * n(ba, "L_bpn_mod12") == bwd_pro_epi
  assert n(ba, "L_bpn_y_loop", "L_bpn_y_next") + (P_X // 12) * (3 + 5 - 1) == bwd_y_ovh
  gate_wc = n(ba, "gate_p256")
  gate_no_retry = gate_wc
  btx_512 = n(ba, "block_tx_512_p256", "L_btx_body")
  btx_512_ls64 = ls64_extra(ba, "L_btx_body")
  r1_512_hot = (
    n(ba, "relay1_block_p256", "L_r1_done")
    + 2 * n(ba, "L_r1_body", *(f"L_r1ra_{u}" for u in range(128)), *(f"L_r1rb_{u}" for u in range(128)))
  )
  r1_512_ls64 = 2 * ls64_extra(ba, "L_r1_body", *(f"L_r1rb_{u}" for u in range(127)))
  r1_flush_stub_wrap = max(
    n(ba, "L_r1fa_0", "L_r1_flA_c"),
    n(ba, "L_r1fb_0", "L_r1_flB_c"),
  )
  r1_flush_stub_ls64 = max(ls64_extra(ba, "L_r1_flA_c"), ls64_extra(ba, "L_r1_flB_c"))
  hb_512_hot = (
    n(ba, "home_block_p256", "L_hb_done")
    + 2 * n(
      ba, "L_hb_p0", "L_hb_p64",
      *(f"L_hbsB_{u}" for u in range(128)),
      *(f"L_hbnB_{u}" for u in range(128)),
      *(f"L_hbsA_{u}" for u in range(128)),
      *(f"L_hbnA_{u}" for u in range(128)),
    )
  )
  hb_512_ls64_hot = 2 * ls64_extra(
    ba, "L_hb_p0", "L_hb_p64",
    *(f"L_hbsB_{u}" for u in range(128)),
    *(f"L_hbnB_{u}" for u in range(128)),
    *(f"L_hbsA_{u}" for u in range(128)),
    *(f"L_hbnA_{u}" for u in range(128)),
  )
  hb_cold_enter_s1 = n(ba, "L_hboA_0", "L_hbcA_0") - 2
  hb_cold_full_init = (
    (n(ba, "L_hboA_0", "L_hbcA_0") - 1)
    + n(ba, "L_hb_full_A")
    + max(n(ba, "L_hb_ins0_A") - 5, n(ba, "L_hb_ins1_A") - 2, n(ba, "L_hb_drop_A") - 10)
    - hb_cold_enter_s1
  )
  hb_cold_step_miss = n(ba, "L_hb_adv_A", "L_hb_chk1_A")
  hb_cold_l1_s1 = max(n(ba, "L_hbpA_0") - 2, n(ba, "L_hb_v0_A"), n(ba, "L_hb_v1_A"))
  hb_cold_l1_s2 = max(2 + n(ba, "L_hb_v0i_s2_A", "L_hb_v0i_ret_A"), n(ba, "L_hb_v0_s2_A"), n(ba, "L_hb_v1_s2_A"))
  hb_cold_cand_wr = max(n(ba, "L_hb_v0i_wr_A"), n(ba, "L_hb_v0_wr_A", "L_hb_v0_ret_A"), n(ba, "L_hb_v1_wr_A", "L_hb_v1_ret_A"))
  hb_cold_cand_skip = max(3, 4 + n(ba, "L_hb_v0_ret_A"), 4 + n(ba, "L_hb_v1_ret_A"))
  hb_cold_cand_hit = hb_cold_l1_s1 + hb_cold_l1_s2 + hb_cold_cand_wr
  hb_cold_cand_hit_capfull = hb_cold_l1_s1 + hb_cold_l1_s2 + hb_cold_cand_skip
  assert hb_cold_enter_s1 == 3 and hb_cold_full_init == 4 and hb_cold_step_miss == 10
  assert hb_cold_l1_s1 == 3 and hb_cold_l1_s2 == 8 and hb_cold_cand_wr == 13 and hb_cold_cand_skip == 6
  assert hb_cold_cand_hit == 24 and hb_cold_cand_hit_capfull == 17
  assert n(ba, "L_hboB_0", "L_hbcB_0") - 2 == 3 and n(ba, "L_hb_full_B") == 3 and n(ba, "L_hb_adv_B", "L_hb_chk1_B") == 10
  assert max(n(ba, "L_hbpB_0") - 2, n(ba, "L_hb_v0_B"), n(ba, "L_hb_v1_B")) == hb_cold_l1_s1
  assert max(2 + n(ba, "L_hb_v0i_s2_B", "L_hb_v0i_ret_B"), n(ba, "L_hb_v0_s2_B"), n(ba, "L_hb_v1_s2_B")) == hb_cold_l1_s2
  hb_cold_step_ls64 = ls64_extra(ba, "L_hb_adv_A")
  zva_loop_2048 = n(ba, "L_zva_loop")
  assert zva_loop_2048 == 514
  tt_loop_64_fast = n(ba, "L_tt_loop", "L_tt_next")
  assert ba["L_tt_s64_ok"][-1] == "b L_tt_next"
  tt_slow64_wc = 5 + n(ba, "L_tt_slow64") + 64 * (n(ba, "L_tt_s64_iter") + n(ba, "L_tt_s64_ok") - 1) + 1 + n(ba, "L_tt_next")
  tt_slow64_extra = tt_slow64_wc - tt_loop_64_fast
  tt_pro_epi = n(ba, "tbld_tau0_p256", "L_tt_d64_ok", "L_tt_tail_chk", "L_tt_done")
  tt_tail_wc = n(ba, "L_tt_tail", "L_tt_tail_ok")
  tc1_loop_32 = n(ba, "L_tc1_loop")
  tcb_loop_64_fast = n(ba, "L_tcb_loop", "L_tcb_next")
  assert ba["L_tcb_s64_ok"][-1] == "b L_tcb_next"
  tcb_slow64_wc = 5 + n(ba, "L_tcb_slow64") + 64 * (n(ba, "L_tcb_s64_iter") + n(ba, "L_tcb_s64_ok") - 1) + 1 + n(ba, "L_tcb_next")
  tcb_slow64_extra = tcb_slow64_wc - tcb_loop_64_fast
  tcb_pro_epi = n(ba, "tbld_comb_p256", "L_tcb_d64_ok", "L_tcb_tail_chk", "L_tcb_done")
  tcb_tail_wc = n(ba, "L_tcb_tail", "L_tcb_tail_ok")
  assert tt_loop_64_fast == 455 and tc1_loop_32 == 194 and tcb_loop_64_fast == 647
  assert tt_slow64_extra == 450 and tcb_slow64_extra == 450
  assert ls64_extra(ba, "L_tt_loop", "L_tt_s64_iter", "L_tt_tail") == 0
  dtx_pro = n(ba, "drain_tx_var_p256")
  dtx_loop = n(ba, "L_dtx_loop")
  dtx_odd = n(ba, "L_dtx_odd")
  dtx_full2 = n(ba, "L_dtx_full2")
  dtx_done = n(ba, "L_dtx_done")
  dtx_var_wc = dtx_pro + 255 * (dtx_loop + dtx_full2) + max(dtx_loop + dtx_full2, dtx_loop + dtx_odd) + dtx_done
  dtx_var_ls64 = ls64_extra(ba, "drain_tx_var_p256") + 256 * ls64_extra(ba, "L_dtx_loop", "L_dtx_full2")
  dr1_pro = n(ba, "drain_relay1_var_p256")
  dr1_iter = n(ba, "L_dr1_loop", "L_dr1_retA", "L_dr1_retB")
  dr1_done = n(ba, "L_dr1_done")
  dr1_var_wc = dr1_pro + 256 * dr1_iter + dr1_done
  dr1_fl_wrap = max(n(ba, "L_dr1_flA"), n(ba, "L_dr1_flB"))
  dr1_var_ls64 = ls64_extra(ba, "drain_relay1_var_p256") + 256 * ls64_extra(ba, "L_dr1_loop") + max(ls64_extra(ba, "L_dr1_flA"), ls64_extra(ba, "L_dr1_flB"))
  dhb_pro = n(ba, "drain_home_var_p256")
  dhb_iter = n(ba, "L_dhb_loop", "L_dhb_next_B", "L_dhb_do_A", "L_dhb_next_A")
  dhb_done = n(ba, "L_dhb_done")
  dhb_var_hot_wc = dhb_pro + 256 * dhb_iter + dhb_done
  dhb_var_ls64 = ls64_extra(ba, "drain_home_var_p256") + 256 * ls64_extra(ba, "L_dhb_loop", "L_dhb_do_A")
  assert n(ba, "L_dhb_occ_A") == 2 and n(ba, "L_dhb_occ_B") == 2
  txr_wrap = n(ba, "tx_row_sched_p256") + (n(ba, "L_txr_poll") - 2) + n(ba, "L_txr_send")
  txc_wrap = n(ba, "tx_col_sched_p256") + (n(ba, "L_txc_poll") - 2) + n(ba, "L_txc_send")
  dtxc_wrap = n(ba, "drain_tx_col_sched_p256") + (n(ba, "L_dtxc_poll") - 2) + n(ba, "L_dtxc_send")
  dtxr_wrap = n(ba, "drain_tx_row_sched_p256") + (n(ba, "L_dtxr_poll") - 2) + n(ba, "L_dtxr_send")
  wfe_iter_wc = max(
    n(ba, "L_txr_poll"),
    n(ba, "L_txc_poll"),
    n(ba, "L_dtxc_poll"),
    n(ba, "L_dtxr_poll"),
    n(ba, "L_yptx_wait"),
    n(ba, "L_ypipe_wait_fwd"),
    n(ba, "L_ypipe_wait_nf"),
    n(ba, "L_bdt_col_poll"),
    n(ba, "L_bdt_row_poll"),
    n(ba, "L_bs_poll"),
    n(ba, "L_bs_m2"),
    n(ba, "L_bs_m4"),
    n(ba, "L_br_poll"),
    n(ba, "L_br_m2"),
    n(ba, "L_br_m4"),
  )
  rx_row_disp_wc = max(
    2 + n(ba, "L_txr_rx"),
    2 + n(ba, "L_txc_rx_row"),
    2 + n(ba, "L_dtxc_rx_row"),
    2 + n(ba, "L_dtxr_rx"),
    2 + n(ba, "L_yptx_rx_row"),
    2 + n(ba, "L_ypipe_rx_row"),
    2 + n(ba, "L_ypipe_rx_row_nf"),
    2 + n(ba, "L_bdt_c_rxrow"),
    2 + max(n(ba, "L_bdt_r_rxrow"), 3 + n(ba, "L_bdt_r_rxrow_v")),
    2 + max(n(ba, "L_bs_rxrow"), 3 + n(ba, "L_bs_rxrow_v"), n(ba, "L_bs_rxrow_m2"), 3 + n(ba, "L_bs_rxrow_m2_v")),
    2 + max(n(ba, "L_br_rxrow"), 3 + n(ba, "L_br_rxrow_v"), n(ba, "L_br_rxrow_m2"), 3 + n(ba, "L_br_rxrow_m2_v")),
  )
  rx_col_disp_wc = max(
    4 + n(ba, "L_txc_rx_col"),
    4 + n(ba, "L_dtxc_rx_col"),
    4 + n(ba, "L_yptx_rx_col"),
    4 + n(ba, "L_ypipe_rx_col"),
    4 + n(ba, "L_ypipe_rx_col_nf"),
    4 + max(n(ba, "L_bdt_c_rxcol"), 2 + n(ba, "L_bdt_c_rxcol_v")),
    4 + max(n(ba, "L_bs_rxcol"), 2 + n(ba, "L_bs_rxcol_v")),
    4 + max(n(ba, "L_br_rxcol"), 2 + n(ba, "L_br_rxcol_v")),
  )
  bar_drain_tx_wc = n(ba, "bar_drain_tx_p256") + (n(ba, "L_bdt_col_poll") - 2) + n(ba, "L_bdt_done") + wfe_iter_wc
  bar_send_wc = n(ba, "bar_send_p256") + (n(ba, "L_bs_poll") - 2) + n(ba, "L_bs_send") + wfe_iter_wc
  bar_recv_wc = n(ba, "bar_recv_p256") + (n(ba, "L_br_poll") - 2) + n(ba, "L_br_recv") + wfe_iter_wc
  bar_tree_pass_wc = (
    n(ba, "bar_tree_pass_p256", "L_bt_up_done", "L_bt_bcast", "L_bt_done")
    + 2 * n(ba, "L_bt_up_loop")
    + 3 * bar_recv_wc
    + 3 * bar_send_wc
  )
  bar_quiesce_wc = (
    n(ba, "bar_quiesce_axis_p256")
    + max(
      n(ba, "L_bq_pass2_col"),
      n(ba, "L_bq_fin_row", "L_bq_pass2_row"),
    )
    + n(ba, "L_bq_pass2")
    + bar_drain_tx_wc
    + 2 * bar_tree_pass_wc
  )
  bar_mid_grp_per_node = 2 * bar_quiesce_wc + 2 * bar_tree_pass_wc
  bar_mid_grp_ls64 = 6 * 3 * (ls64_extra(ba, "L_bs_send") + ls64_extra(ba, "L_br_recv"))
  bar_grp_per_node = 4 * bar_quiesce_wc + 2 * bar_tree_pass_wc
  bar_grp_ls64 = 10 * 3 * (ls64_extra(ba, "L_bs_send") + ls64_extra(ba, "L_br_recv"))
  return {
    "gfp_mul_wc": gfp_mul_wc,
    "gfp_sqr_wc": gfp_sqr_wc,
    "gfp_sub_wc": gfp_sub_wc,
    "gfp_inv_wc": gfp_inv_wc,
    "yprep_frac_wc": yprep_frac_wc,
    "ychain_per_lane_wc": ychain_per_lane_wc,
    "ychain_const_wc": ychain_const_wc,
    "ychain_batch_wc": ychain_batch_wc,
    "ychain_p0_wc": ychain_p0_wc,
    "yprep_wc": yprep_wc,
    "ypipe_tx_pkt64_wc": ypipe_tx_pkt64_wc,
    "ypipe_tx_pkt64_ls64": ypipe_tx_pkt64_ls64,
    "ypipe_pro_epi": ypipe_pro_epi,
    "ypipe_pkt64_wc": ypipe_pkt64_wc,
    "ypipe_pkt64_ls64": ypipe_pkt64_ls64,
    "byd_per_y": byd_per_y,
    "byd_pro_epi": byd_pro_epi,
    "fwd_pro_epi": fwd_pro_epi,
    "fwd_y_ovh": fwd_y_ovh,
    "fwd_y_ls64": fwd_y_ls64,
    "fwd_t2e_slow_extra": fwd_t2e_slow_extra,
    "fwd_dp_hot": fwd_dp_hot,
    "fwd_dp_wc": fwd_dp_wc,
    "fwd_dp_ls64": fwd_dp_ls64,
    "bwd_pro_epi": bwd_pro_epi,
    "bwd_y_ovh": bwd_y_ovh,
    "bwd_pair_hot": bwd_pair_hot,
    "bwd_pair_wc_arith": bwd_pair_wc_arith,
    "bwd_i2_cred1": bwd_i2_cred1,
    "bwd_i2_fold1": bwd_i2_fold1,
    "bwd_i2_fold2_step": bwd_i2_fold2_step,
    "bwd_pair_ls64": bwd_pair_ls64,
    "bwd_flush_stub_wrap": bwd_flush_stub_wrap,
    "bwd_flush_stub_ls64": bwd_flush_stub_ls64,
    "gate_no_retry": gate_no_retry,
    "gate_wc": gate_wc,
    "btx_512": btx_512,
    "btx_512_ls64": btx_512_ls64,
    "r1_512_hot": r1_512_hot,
    "r1_512_ls64": r1_512_ls64,
    "r1_flush_stub_wrap": r1_flush_stub_wrap,
    "r1_flush_stub_ls64": r1_flush_stub_ls64,
    "hb_512_hot": hb_512_hot,
    "hb_512_ls64_hot": hb_512_ls64_hot,
    "hb_cold_enter_s1": hb_cold_enter_s1,
    "hb_cold_full_init": hb_cold_full_init,
    "hb_cold_step_miss": hb_cold_step_miss,
    "hb_cold_l1_s1": hb_cold_l1_s1,
    "hb_cold_l1_s2": hb_cold_l1_s2,
    "hb_cold_cand_wr": hb_cold_cand_wr,
    "hb_cold_cand_skip": hb_cold_cand_skip,
    "hb_cold_cand_hit": hb_cold_cand_hit,
    "hb_cold_cand_hit_capfull": hb_cold_cand_hit_capfull,
    "hb_cold_step_ls64": hb_cold_step_ls64,
    "zva_loop_2048": zva_loop_2048,
    "tt_loop_64_fast": tt_loop_64_fast,
    "tt_slow64_extra": tt_slow64_extra,
    "tt_pro_epi": tt_pro_epi,
    "tt_tail_wc": tt_tail_wc,
    "tc1_loop_32": tc1_loop_32,
    "tcb_loop_64_fast": tcb_loop_64_fast,
    "tcb_slow64_extra": tcb_slow64_extra,
    "tcb_pro_epi": tcb_pro_epi,
    "tcb_tail_wc": tcb_tail_wc,
    "dtx_var_wc": dtx_var_wc,
    "dtx_var_ls64": dtx_var_ls64,
    "dr1_var_wc": dr1_var_wc,
    "dr1_fl_wrap": dr1_fl_wrap,
    "dr1_var_ls64": dr1_var_ls64,
    "dhb_var_hot_wc": dhb_var_hot_wc,
    "dhb_var_ls64": dhb_var_ls64,
    "txr_wrap": txr_wrap,
    "txc_wrap": txc_wrap,
    "dtxc_wrap": dtxc_wrap,
    "dtxr_wrap": dtxr_wrap,
    "wfe_iter_wc": wfe_iter_wc,
    "rx_row_disp_wc": rx_row_disp_wc,
    "rx_col_disp_wc": rx_col_disp_wc,
    "bar_drain_tx_wc": bar_drain_tx_wc,
    "bar_send_wc": bar_send_wc,
    "bar_recv_wc": bar_recv_wc,
    "bar_tree_pass_wc": bar_tree_pass_wc,
    "bar_quiesce_wc": bar_quiesce_wc,
    "bar_mid_grp_per_node": bar_mid_grp_per_node,
    "bar_mid_grp_ls64": bar_mid_grp_ls64,
    "bar_grp_per_node": bar_grp_per_node,
    "bar_grp_ls64": bar_grp_ls64,
  }
