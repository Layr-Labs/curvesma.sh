"""Pure-Fraction transcendental helpers and exact static instruction counter
for the 10 ARMv8.7-A assembly units of p256-krasnov-bwd (p256-ecdlp).
"""
from __future__ import annotations
from fractions import Fraction
F = Fraction
import math
import os
import re
from typing import Dict, List, Tuple

ASM_UNITS = (
    "field_fwd_p256.s",
    "tbld_p256.s",
    "fwd_pos_p256.s",
    "fwd_neg_p256.s",
    "bwd_a_p256.s",
    "bwd_b_p256.s",
    "relay1_p256.s",
    "home_a_p256.s",
    "home_b_p256.s",
    "route_p256.s",
)


def floor_frac_at_scale(x: F, scale: int) -> F:
    return F((x.numerator * scale) // x.denominator, scale)


def ceil_frac_at_scale(x: F, scale: int) -> F:
    return F((x.numerator * scale + x.denominator - 1) // x.denominator, scale)


cfs = ceil_frac_at_scale


def exp_neg_lower(x: F, terms: int = 41, scale: int = 10**60) -> F:
    assert x >= 0
    if x == 0:
        return F(1)
    k = 0
    a, b = x.numerator, x.denominator
    while 2 * a > b:
        b <<= 1
        k += 1
    n_odd = terms if (terms % 2 == 1) else terms + 1
    num, den = 1, 1
    for j in range(n_odd, 0, -1):
        bj = b * j
        num = den * bj - num * a
        den = den * bj
    assert num >= 0
    q = (num * scale) // den
    d = scale
    for _ in range(k):
        q = (q * q * scale) // (d * d)
        d = scale
    return F(q, d)


def exp_neg_upper(x: F, terms: int = 40, scale: int = 10**60) -> F:
    assert x >= 0
    k = 0
    a, b = x.numerator, x.denominator
    while 2 * a > b:
        b <<= 1
        k += 1
    n_even = terms if (terms % 2 == 0) else terms + 1
    num, den = 1, 1
    for j in range(n_even, 0, -1):
        bj = b * j
        num = den * bj - num * a
        den = den * bj
    q = (num * scale + den - 1) // den
    d = scale
    for _ in range(k):
        q = (q * q * scale + d * d - 1) // (d * d)
        d = scale
    return F(q, d)


def exp_pos_upper(x: F, terms: int = 24) -> F:
    assert 0 <= x <= 1
    s = F(0)
    term = F(1)
    for k in range(terms):
        s += term
        term = term * x / (k + 1)
    return s + term * (F(terms + 1, terms))


def ln_enclosure(x: F, terms: int = 44) -> Tuple[F, F]:
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    m = x * (F(1, 1 << e) if e >= 0 else F(1 << (-e), 1))
    while m >= 2:
        m /= 2
        e += 1
    while m < 1:
        m *= 2
        e -= 1
    y = (m - 1) / (m + 1)
    y2 = y * y
    s_lo = F(0)
    yp = y
    for k in range(terms):
        s_lo += yp / (2 * k + 1)
        yp *= y2
    rem_ub = yp / ((2 * terms + 1) * (F(1) - y2))
    ln_m_lo = 2 * s_lo
    ln_m_hi = 2 * (s_lo + rem_ub)
    y2_2 = F(1, 9)
    l2_lo = F(0)
    yp2 = F(1, 3)
    for k in range(terms):
        l2_lo += yp2 / (2 * k + 1)
        yp2 *= y2_2
    l2_hi = 2 * (l2_lo + yp2 / ((2 * terms + 1) * (F(1) - y2_2)))
    l2_lo = 2 * l2_lo
    if e >= 0:
        return e * l2_lo + ln_m_lo, e * l2_hi + ln_m_hi
    return e * l2_hi + ln_m_lo, e * l2_lo + ln_m_hi


def log2_enclosure(x: F, terms: int = 40) -> Tuple[F, F]:
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    m = x * (F(1, 1 << e) if e >= 0 else F(1 << (-e), 1))
    while m >= 2:
        m /= 2
        e += 1
    while m < 1:
        m *= 2
        e -= 1
    if m == 1:
        return F(e), F(e)
    ln_m_lo, ln_m_hi = ln_enclosure(m, terms)
    ln2_lo, ln2_hi = ln_enclosure(F(2), terms)
    return F(e) + ln_m_lo / ln2_hi, F(e) + ln_m_hi / ln2_lo


def fmt_frac_floor(x: F, digits: int) -> str:
    sc = 10**digits
    v = (x.numerator * sc) // x.denominator
    ip, fp = divmod(v, sc)
    return f"{ip}.{fp:0{digits}d}"


def fmt_frac_ceil(x: F, digits: int) -> str:
    sc = 10**digits
    v = (x.numerator * sc + x.denominator - 1) // x.denominator
    ip, fp = divmod(v, sc)
    return f"{ip}.{fp:0{digits}d}"


def fmt_sci_ceil(x: F, digits: int = 4) -> str:
    if x == 0:
        return f"0.{'0' * digits}e+00"
    e = int(math.floor(math.log10(float(x))))
    while x < (F(10**e) if e >= 0 else F(1, 10**(-e))):
        e -= 1
    while x >= (F(10**(e + 1), 1) if e + 1 >= 0 else F(1, 10**(-(e + 1)))):
        e += 1
    m = x * (F(1, 10**e) if e >= 0 else F(10**(-e), 1))
    sc = 10**digits
    v = (m.numerator * sc + m.denominator - 1) // m.denominator
    if v == 10 * sc:
        v //= 10
        e += 1
    s = f"{v:0{digits + 1}d}"
    return f"{s[0]}.{s[1:]}e{e:+03d}"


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


def parse_kernel_counts(base_dir: str, b_y: int = 65_536, p0_batch: int = 2048) -> Dict[str, int]:
    by_file = {fn: _parse_blocks(open(os.path.join(base_dir, fn), encoding="utf-8").read()) for fn in ASM_UNITS}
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
    fe_red_ct_wc = n(bf, "fe_red_ct")
    fe_add_ct_wc = n(bf, "fe_add_ct")
    fe_sub_ct_wc = n(bf, "fe_sub_ct")
    assert fe_red_ct_wc == 15 and fe_add_ct_wc == 23 and fe_sub_ct_wc == 18

    yprep_frac_wc = n(bf, "yprep_frac256_p256") + 4 * n(bf, "L_yf_loop") + n(bf, "L_yf_tail") + n(bf, "L_yf_done")
    sqn_pro_epi = n(bf, "gfp_sqr_n_p256", "L_sqn_done")
    sqn_body = n(bf, "L_sqn_loop")
    gfp_inv_wc = n(bf, "gfp_inv_p256") + 12 * sqn_pro_epi + 254 * sqn_body + 1 * gfp_sqr_wc + 13 * gfp_mul_wc

    yc_pro = n(bf, "ychain_batch_p256")
    yc_fwd_head = n(bf, "L_yc_fwd", "L_yc_sub0_ok")
    yc_fwd_l0 = n(bf, "L_yc_fwd_l0")
    yc_fwd_mul = n(bf, "L_yc_mul", "L_yc_fmul_ok")
    yc_fnext = n(bf, "L_yc_fnext")
    yc_mid = n(bf, "L_yc_mid")
    yc_bwd_head = n(bf, "L_yc_bwd")
    yc_bwd_mul = n(bf, "L_yc_bwd_mul", "L_yc_bm1_ok", "L_yc_bm2_ok")
    yc_last = n(bf, "L_yc_last")
    yc_add = n(
        bf, "L_yc_add", "L_yc_sub1_ok",
        "L_yc_sub2_ok", "L_yc_sub3_ok", "L_yc_sub4_ok", "L_yc_sub5_ok",
    )
    yc_epi = n(bf, "L_yc_epi")
    ychain_per_lane_wc = (
        yc_fwd_head + yc_fwd_mul + yc_fnext + yc_bwd_head + yc_bwd_mul + yc_add
    )
    ychain_const_wc = (
        yc_pro + yc_mid + gfp_inv_wc + yc_epi
        + (yc_fwd_l0 - yc_fwd_mul) + (yc_last - yc_bwd_mul)
    )
    ychain_batch_wc = ychain_const_wc + b_y * ychain_per_lane_wc
    ychain_p0_wc = ychain_const_wc + p0_batch * ychain_per_lane_wc

    yprep_wc = (
        n(bf, "yprep_octad_p256", "L_yp_t_ok", "L_yp_l_ptrs") + 10 * n(bf, "L_yp_cf")
        + gfp_sqr_wc + 2 * gfp_mul_wc + 11 * gfp_add_c + 12 * yprep_frac_wc
    )
    ypipe_tx_pkt32_wc = (
        n(bf, "ypipe_tx_pkt32_p256") + (n(bf, "L_yptx_wait") - 2)
        + n(bf, "L_yptx_send") + 4 * n(bf, "L_yptx_loop")
    )
    ypipe_tx_pkt32_ls64 = 4 * ls64_extra(bf, "L_yptx_loop")
    ypipe_pro_epi = n(bf, "y_pipe_step_p256", "L_ypipe_done")
    ypipe_pkt32_wc = max(
        (n(bf, "L_ypipe_wait_fwd") - 2) + n(bf, "L_ypipe_xfer") + n(bf, "L_ypipe_fwd32") + n(bf, "L_ypipe_fwd32_end"),
        (n(bf, "L_ypipe_wait_nf") - 2) + n(bf, "L_ypipe_xfer_nofwd") + 32 * n(bf, "L_ypipe_nf32") + n(bf, "L_ypipe_nf32_end"),
    )
    ypipe_pkt32_ls64 = max(ls64_extra(bf, "L_ypipe_fwd32"), 32 * ls64_extra(bf, "L_ypipe_nf32"))
    seed_send_wc = n(bf, "seed_send_p256") + (n(bf, "L_ss_wait") - 2) + n(bf, "L_ss_send") + n(bf, "L_ss_wait")
    seed_send_ls64 = ls64_extra(bf, "L_ss_send")
    seed_recv_wc = (
        n(bf, "seed_recv_p256", "L_sr_done")
        + max(
            (n(bf, "L_sr_wait_fwd") - 2) + n(bf, "L_sr_xfer_fwd") + 2 * n(bf, "L_sr_wait_fwd"),
            (n(bf, "L_sr_wait_nf") - 2) + n(bf, "L_sr_xfer_nf") + n(bf, "L_sr_wait_nf"),
        )
    )
    seed_recv_ls64 = max(ls64_extra(bf, "L_sr_xfer_fwd"), ls64_extra(bf, "L_sr_xfer_nf"))
    byd_pro_epi = n(ba, "batch_y_driver_octad_p256", "L_byd_fwd_neg", "L_byd_fwd_done") + 5 * gfp_mul_wc
    fwd_pro_epi = max(
        n(ba, "fwd_octad_pos_p256", "L_fop_done", "L_fop_zero"),
        n(ba, "fwd_octad_neg_p256", "L_fon_done", "L_fon_zero"),
    ) + 3
    fwd_pos_lbls = [
        lb
        for k in range(6)
        for lb in (
            f"L_fop_i{k}", f"L_fop_v01_ok_{k}", f"L_fop_uc1_ok_{k}", f"L_fop_uc3_ok_{k}",
            f"L_fop_q01_ok_{k}", f"L_fop_q23_ok_{k}", f"L_fop_pb_ok_{k}", f"L_fop_pa_ok_{k}",
        )
    ] + ["L_fop_loop_chk"]
    fwd_neg_lbls = [
        lb
        for k in range(6)
        for lb in (
            f"L_fon_i{k}", f"L_fon_v01_ok_{k}", f"L_fon_uc1_ok_{k}", f"L_fon_uc3_ok_{k}",
            f"L_fon_q01_ok_{k}", f"L_fon_q23_ok_{k}", f"L_fon_pb_ok_{k}", f"L_fon_pa_ok_{k}",
        )
    ] + ["L_fon_loop_chk"]
    fwd_pos_6_wc = n(ba, *fwd_pos_lbls)
    fwd_neg_6_wc = n(ba, *fwd_neg_lbls)
    fwd_oct_6_wc = max(fwd_pos_6_wc, fwd_neg_6_wc)
    fwd_oct_6_hot = fwd_pos_6_wc - 6 * (7 * 4)
    assert fwd_neg_6_wc - 6 * (6 * 4 + 9) == fwd_oct_6_hot
    fwd_oct_6_ls64 = max(ls64_extra(ba, *fwd_pos_lbls), ls64_extra(ba, *fwd_neg_lbls))
    fwd_oct_1_wc = (fwd_oct_6_wc + 5) // 6 + 3

    bwd_pro_epi = n(ba, "bwd_octad_p256", "L_bo_go", "bwd_done") + 2
    bwd_pro_epi_ls64 = ls64_extra(ba, "bwd_octad_p256", "bwd_done")
    def _bwd_iter_lbls(sfx: str) -> List[str]:
        return [
            f"bwd_iter{sfx}",
            f"L_bo_a_bp_ok_{sfx}", f"L_bo_a_ip2_ok_{sfx}", f"L_bo_a_ipe_ok_{sfx}",
            f"L_bo_a_ze1_ok_{sfx}",
            f"L_bo_flp_ret_x3_{sfx}", f"L_bo_flm_ret_x3_{sfx}", f"L_bo_flp_ret_x2_{sfx}", f"L_bo_flm_ret_x2_{sfx}",
            f"L_bo_a_ze0_ok_{sfx}",
            f"L_bo_flp_ret_x1_{sfx}", f"L_bo_flm_ret_x1_{sfx}", f"L_bo_flp_ret_x0_{sfx}", f"L_bo_flm_ret_x0_{sfx}",
            f"L_bo_b_bp_ok_{sfx}", f"L_bo_b_ip2_ok_{sfx}", f"L_bo_b_ipe_ok_{sfx}",
            f"L_bo_b_ze1_ok_{sfx}",
            f"L_bo_flp_ret_x7_{sfx}", f"L_bo_flm_ret_x7_{sfx}", f"L_bo_flp_ret_x6_{sfx}", f"L_bo_flm_ret_x6_{sfx}",
            f"L_bo_b_ze0_ok_{sfx}",
            f"L_bo_flp_ret_x5_{sfx}", f"L_bo_flm_ret_x5_{sfx}", f"L_bo_flp_ret_x4_{sfx}", f"L_bo_flm_ret_x4_{sfx}",
        ]
    bwd_body_0 = _bwd_iter_lbls("0")
    bwd_body_1 = _bwd_iter_lbls("1")
    bwd_oct_2_wc = n(ba, *bwd_body_0) + n(ba, *bwd_body_1)
    bwd_oct_2_hot = bwd_oct_2_wc - 2 * (10 * 4)
    bwd_oct_2_ls64 = ls64_extra(ba, *bwd_body_0) + ls64_extra(ba, *bwd_body_1)
    bwd_oct_1_wc = max(n(ba, *bwd_body_0), n(ba, *bwd_body_1))
    bwd_flush_stub_wrap = n(ba, "L_bo_flp_x0_0", "bwd_flush_common")
    bwd_flush_stub_ls64 = ls64_extra(ba, "bwd_flush_common")

    gate_wc = n(ba, "gate_p256")
    btx_512 = n(ba, "block_tx_512_p256", "L_btx_body")
    btx_512_ls64 = ls64_extra(ba, "L_btx_body")
    r1_512_hot = (
        n(ba, "relay1_block_p256", "L_r1_done")
        + 2 * n(ba, "L_r1_body", *(f"L_r1ra_{u}" for u in range(128)), *(f"L_r1rb_{u}" for u in range(128)))
    )
    r1_512_ls64 = 2 * ls64_extra(ba, "L_r1_body", *(f"L_r1rb_{u}" for u in range(127)))
    r1_flush_stub_wrap = max(n(ba, "L_r1fa_0", "L_r1_flA_c"), n(ba, "L_r1fb_0", "L_r1_flB_c"))
    r1_flush_stub_ls64 = max(ls64_extra(ba, "L_r1_flA_c"), ls64_extra(ba, "L_r1_flB_c"))

    hb_512_hot = (
        n(ba, "home_block_p256", "L_hb_done")
        + 2 * n(
            ba, "hb_p0", "hb_p64",
            *(f"L_hbsB_{u}" for u in range(128)), *(f"L_hbnB_{u}" for u in range(128)),
            *(f"L_hbsA_{u}" for u in range(128)), *(f"L_hbnA_{u}" for u in range(128)),
        )
    )
    hb_512_ls64_hot = 2 * ls64_extra(
        ba, "hb_p0", "hb_p64",
        *(f"L_hbsB_{u}" for u in range(128)), *(f"L_hbnB_{u}" for u in range(128)),
        *(f"L_hbsA_{u}" for u in range(128)), *(f"L_hbnA_{u}" for u in range(128)),
    )
    hb_cold_enter_s1 = n(ba, "L_hboA_0", "L_hbcA_0") - 2
    hb_cold_full_init = (
        (n(ba, "L_hboA_0", "L_hbcA_0") - 1) + n(ba, "hb_full_A")
        + max(n(ba, "L_hb_ins0_A") - 5, n(ba, "L_hb_ins1_A") - 2, n(ba, "L_hb_drop_A") - 10)
        - hb_cold_enter_s1
    )
    hb_cold_step_miss = n(ba, "L_hb_adv_A", "L_hb_chk1_A")
    hb_cold_l1_s1 = max(n(ba, "L_hbpA_0") - 2, n(ba, "L_hb_v0_A"), n(ba, "L_hb_v1_A"))
    hb_cold_l1_s2 = max(2 + n(ba, "hb_v0i_s2_A", "L_hb_v0i_ret_A"), n(ba, "L_hb_v0_s2_A"), n(ba, "L_hb_v1_s2_A"))
    hb_cold_cand_wr = max(n(ba, "L_hb_v0i_wr_A"), n(ba, "L_hb_v0_wr_A", "L_hb_v0_ret_A"), n(ba, "L_hb_v1_wr_A", "L_hb_v1_ret_A"))
    hb_cold_cand_skip = 3
    hb_cold_cand_hit = hb_cold_l1_s1 + hb_cold_l1_s2 + hb_cold_cand_wr
    hb_cold_cand_hit_capfull = hb_cold_l1_s1 + hb_cold_l1_s2 + hb_cold_cand_skip
    assert hb_cold_enter_s1 == 3 and hb_cold_full_init == 4 and hb_cold_step_miss == 10
    assert hb_cold_l1_s1 == 3 and hb_cold_l1_s2 == 8 and hb_cold_cand_wr == 11 and hb_cold_cand_skip == 3
    hb_cold_step_ls64 = ls64_extra(ba, "L_hb_adv_A")

    zva_loop_2048 = n(ba, "L_zva_loop")
    assert zva_loop_2048 == 514
    tu_loop_64_fast = n(ba, "L_tu_loop", "L_tu_next")
    tu_slow64_wc = 5 + n(ba, "L_tu_slow64") + 64 * (n(ba, "L_tu_s64_iter") + n(ba, "L_tu_s64_ok") - 1) + 1 + n(ba, "L_tu_next")
    tu_slow64_extra = tu_slow64_wc - tu_loop_64_fast
    tu_pro_epi = n(ba, "tbld_u_p256", "L_tu_d64_ok", "L_tu_tail_chk", "L_tu_done")
    tu_tail_wc = n(ba, "L_tu_tail", "L_tu_tok")
    tud_loop_wc = n(ba, "L_tud_loop", "L_tud_a_ok", "L_tud_b_ok")
    tc1_loop_32 = n(ba, "L_tc1_loop")
    tcb_loop_64_fast = n(ba, "L_tcb_loop", "L_tcb_next")
    tcb_slow64_wc = 5 + n(ba, "L_tcb_slow64") + 64 * (n(ba, "L_tcb_s64_iter") + n(ba, "L_tcb_s64_ok") - 1) + 1 + n(ba, "L_tcb_next")
    tcb_slow64_extra = tcb_slow64_wc - tcb_loop_64_fast
    tcb_pro_epi = n(ba, "tbld_comb_p256", "L_tcb_d64_ok", "L_tcb_tail_chk", "L_tcb_done")
    tcb_tail_wc = n(ba, "L_tcb_tail", "L_tcb_tail_ok")
    tcm_loop_64_fast = n(ba, "L_tcm_loop", "L_tcm_next")
    tcm_slow64_wc = 5 + n(ba, "L_tcm_slow64") + 64 * (n(ba, "L_tcm_s64_iter") + n(ba, "L_tcm_s64_ok") - 1) + 1 + n(ba, "L_tcm_next")
    tcm_slow64_extra = tcm_slow64_wc - tcm_loop_64_fast
    tcm_pro_epi = n(ba, "tbld_c1_modp_p256", "L_tcm_d64_ok", "L_tcm_tail_chk", "L_tcm_done")
    tcm_tail_wc = n(ba, "L_tcm_tail", "L_tcm_tail_ok")
    tt6_loop_8_wc = n(
        ba, "L_tt6_loop",
        *(f"L_tt6_uok_u{i}" for i in range(8)),
        *(f"L_tt6_dok_u{i}" for i in range(8)),
    )
    tt6_pro_epi = n(ba, "tbld_toom6_p256", "L_tt6_tail_chk", "L_tt6_done")
    tt6_tail_wc = n(ba, "L_tt6_tail", "L_tt6_uok_t", "L_tt6_dok_t")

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

    txr_wrap = n(ba, "tx_row_sched_p256") + (n(ba, "L_txr_poll") - 2) + n(ba, "L_txr_send")
    txc_wrap = n(ba, "tx_col_sched_p256") + (n(ba, "L_txc_poll") - 2) + n(ba, "L_txc_send")
    dtxc_wrap = n(ba, "drain_tx_col_sched_p256") + (n(ba, "L_dtxc_poll") - 2) + n(ba, "L_dtxc_send")
    dtxr_wrap = n(ba, "drain_tx_row_sched_p256") + (n(ba, "L_dtxr_poll") - 2) + n(ba, "L_dtxr_send")
    wfe_iter_wc = max(
        n(ba, "L_txr_poll"), n(ba, "L_txc_poll"), n(ba, "L_dtxc_poll"), n(ba, "L_dtxr_poll"),
        n(ba, "L_yptx_wait"), n(ba, "L_ypipe_wait_fwd"), n(ba, "L_ypipe_wait_nf"),
        n(ba, "L_ss_wait"), n(ba, "L_sr_wait_fwd"), n(ba, "L_sr_wait_nf"),
        n(ba, "L_bdt_col_poll"), n(ba, "L_bdt_row_poll"),
        n(ba, "L_bs_poll"), n(ba, "L_bs_m2"), n(ba, "L_bs_m4"), n(ba, "L_bs_m8"),
        n(ba, "L_br_poll"), n(ba, "L_br_m2"), n(ba, "L_br_m4"), n(ba, "L_br_m8"),
    )
    rx_row_disp_wc = max(
        2 + n(ba, "L_txr_rx"), 2 + n(ba, "L_txc_rx_row"), 2 + n(ba, "L_dtxc_rx_row"), 2 + n(ba, "L_dtxr_rx"),
        2 + n(ba, "L_yptx_rx_row"), 2 + n(ba, "L_ypipe_rx_row"), 2 + n(ba, "L_ypipe_rx_row_nf"),
        2 + n(ba, "L_ss_rx_row"), 2 + n(ba, "L_sr_rx_row"), 2 + n(ba, "L_sr_rx_row_nf"),
        2 + n(ba, "L_bdt_c_rxrow"), 2 + max(n(ba, "L_bdt_r_rxrow"), 3 + n(ba, "L_bdt_r_rxrow_v")),
        2 + max(n(ba, "L_bs_rxrow"), 3 + n(ba, "L_bs_rxrow_v"), n(ba, "L_bs_rxrow_m2"), 3 + n(ba, "L_bs_rxrow_m2_v")),
        2 + max(n(ba, "L_br_rxrow"), 3 + n(ba, "L_br_rxrow_v"), n(ba, "L_br_rxrow_m2"), 3 + n(ba, "L_br_rxrow_m2_v")),
        2 + n(ba, "L_rtxr_rx"), 2 + n(ba, "L_rtxc_rx_row"), 2 + n(ba, "L_rbdt_c_row"), 2 + n(ba, "L_rbdt_r_row"),
        2 + n(ba, "L_rbs_c_row"), 2 + n(ba, "L_rbs_r_row"), 2 + n(ba, "L_rbr_c_row"), 2 + n(ba, "L_rbr_r_row"),
    )
    rx_col_disp_wc = max(
        4 + n(ba, "L_txc_rx_col"), 4 + n(ba, "L_dtxc_rx_col"), 4 + n(ba, "L_yptx_rx_col"),
        4 + n(ba, "L_ypipe_rx_col"), 4 + n(ba, "L_ypipe_rx_col_nf"),
        4 + n(ba, "L_ss_rx_col"), 4 + n(ba, "L_sr_rx_col"), 4 + n(ba, "L_sr_rx_col_nf"),
        4 + max(n(ba, "L_bdt_c_rxcol"), 2 + n(ba, "L_bdt_c_rxcol_v")),
        4 + max(n(ba, "L_bs_rxcol"), 2 + n(ba, "L_bs_rxcol_v")),
        4 + max(n(ba, "L_br_rxcol"), 2 + n(ba, "L_br_rxcol_v")),
        4 + n(ba, "L_rtxc_rx_col"), 4 + n(ba, "L_rbdt_c_col"), 4 + n(ba, "L_rbs_c_col"), 4 + n(ba, "L_rbr_c_col"),
    )
    bar_drain_tx_wc = n(ba, "bar_drain_tx_p256") + (n(ba, "L_bdt_col_poll") - 2) + n(ba, "L_bdt_done") + wfe_iter_wc
    bar_send_wc = n(ba, "bar_send_p256") + (n(ba, "L_bs_poll") - 2) + n(ba, "L_bs_send") + wfe_iter_wc
    bar_recv_wc = n(ba, "bar_recv_p256") + (n(ba, "L_br_poll") - 2) + n(ba, "L_br_recv") + wfe_iter_wc
    bar_send_pay_wc = n(ba, "bar_send_p256") + (n(ba, "L_bs_m8") - 2) + n(ba, "L_bs_send_pay") + wfe_iter_wc
    bar_recv_pay_wc = n(ba, "bar_recv_p256") + (n(ba, "L_br_m8") - 2) + n(ba, "L_br_recv_pay") + wfe_iter_wc
    extract_pass_wc = (
        n(ba, "bar_tree_pass_p256", "L_bt_ext", "L_bt_ext_up_done", "L_bt_ext_ret")
        + 2 * (n(ba, "L_bt_ext_up_loop", "L_bt_ext_skip") + bar_recv_pay_wc)
        + max(bar_send_pay_wc, n(ba, "L_bt_ext_root"))
    )
    extract_ls64_wc = 2 * ls64_extra(ba, "L_br_recv_pay") + ls64_extra(ba, "L_bs_send_pay")
    bar_tree_pass_wc = (
        n(ba, "bar_tree_pass_p256", "L_bt_up_done", "L_bt_bcast", "L_bt_done")
        + 2 * n(ba, "L_bt_up_loop") + 3 * bar_recv_wc + 3 * bar_send_wc
    )
    bar_quiesce_wc = (
        n(ba, "bar_quiesce_axis_p256")
        + max(n(ba, "L_bq_pass2_col"), n(ba, "L_bq_fin_row", "L_bq_pass2_row"))
        + n(ba, "L_bq_pass2") + bar_drain_tx_wc + 2 * bar_tree_pass_wc
    )
    res_rx_req_wc = n(ba, "res_rx_row_p256")
    res_rx_rep_wc = 5 + n(ba, "L_rrx_reply", "L_rrx_done")
    res_tx_row_req_wc = n(ba, "res_tx_row_sched_p256") + 3 + 7 + n(ba, "L_rtxr_done") + wfe_iter_wc
    res_tx_row_rep_wc = n(ba, "res_tx_row_sched_p256") + 3 + n(ba, "L_rtxr_send", "L_rtxr_done") + wfe_iter_wc
    res_relay_col_req_wc = n(ba, "res_relay_col_p256", "L_rrel_go")
    res_relay_col_rep_wc = 11 + n(ba, "L_rrel_rep", "L_rrel_go")
    res_tx_col_req_wc = n(ba, "res_tx_col_sched_p256") + 5 + 7 + n(ba, "L_rtxc_done") + wfe_iter_wc
    res_tx_col_rep_wc = n(ba, "res_tx_col_sched_p256") + 5 + n(ba, "L_rtxc_send", "L_rtxc_done") + wfe_iter_wc
    res_net_per_cand_wc = 2 * (
        res_tx_col_req_wc + res_relay_col_req_wc + res_tx_row_req_wc + res_rx_req_wc
        + res_tx_col_rep_wc + res_relay_col_rep_wc + res_tx_row_rep_wc + res_rx_rep_wc
        + 2 * (rx_col_disp_wc + rx_row_disp_wc) + 32 * wfe_iter_wc
    )
    res_net_per_cand_ls64 = 2 * (24 + 45)
    res_bar_drain_tx_wc = n(ba, "res_bar_drain_tx_p256") + (n(ba, "L_rbdt_col") - 2) + n(ba, "L_rbdt_done") + wfe_iter_wc
    res_bar_send_wc = n(ba, "res_bar_send_p256") + (n(ba, "L_rbs_col") - 2) + n(ba, "L_rbs_send") + wfe_iter_wc
    res_bar_recv_wc = n(ba, "res_bar_recv_p256") + (n(ba, "L_rbr_col") - 2) + n(ba, "L_rbr_recv") + wfe_iter_wc
    res_bar_tree_pass_wc = (
        n(ba, "res_bar_tree_pass_p256", "L_rbt_up_done", "L_rbt_bcast", "L_rbt_done")
        + 2 * n(ba, "L_rbt_up_loop") + 3 * res_bar_recv_wc + 3 * res_bar_send_wc
    )
    res_quiesce_wc = (
        n(ba, "res_quiesce_axis_p256")
        + max(n(ba, "L_rbq_p2_col"), n(ba, "L_rbq_fin_row", "L_rbq_p2_row"))
        + n(ba, "L_rbq_done") + res_bar_drain_tx_wc + res_bar_tree_pass_wc + max(res_bar_tree_pass_wc, bar_tree_pass_wc)
    )
    res_bar_grp_per_node = 4 * res_quiesce_wc
    res_bar_grp_ls64 = 8 * 3 * (ls64_extra(ba, "L_rbs_send") + ls64_extra(ba, "L_rbr_recv"))
    bar_mid_grp_per_node = 2 * bar_quiesce_wc + res_bar_grp_per_node + 2 * bar_tree_pass_wc
    bar_mid_grp_ls64 = 6 * 3 * (ls64_extra(ba, "L_bs_send") + ls64_extra(ba, "L_br_recv")) + res_bar_grp_ls64
    bar_grp_per_node = 4 * bar_quiesce_wc + res_bar_grp_per_node + 2 * bar_tree_pass_wc
    bar_grp_ls64 = 10 * 3 * (ls64_extra(ba, "L_bs_send") + ls64_extra(ba, "L_br_recv")) + res_bar_grp_ls64

    sw8_scan_wc = n(ba, "sw8_step_p256") + 8 * (n(ba, "L_sw8_loop") + n(ba, "L_sw8_next")) + n(ba, "L_sw8_tail") + n(ba, "L_sw8_done")
    sw8_hdr_ovh = n(ba, "L_sw8_fwd") + n(ba, "L_sw8_len_ok")
    sw8_fwd256_extra = sw8_hdr_ovh + 16 * n(ba, "L_sw8_u16") + 1
    sw8_var_per_line = n(ba, "L_sw8_var")
    sw8_pkt256_stage_wc = 3 * sw8_scan_wc + sw8_fwd256_extra
    sw8_pkt1_stage_wc = 3 * sw8_scan_wc + sw8_hdr_ovh + sw8_var_per_line
    sw8_pkt2_stage_wc = 3 * sw8_scan_wc + sw8_hdr_ovh + 2 * sw8_var_per_line
    sw8_pkt257_stage_wc = 3 * sw8_scan_wc + sw8_hdr_ovh + 257 * sw8_var_per_line
    sw8_mb_scan_wc = n(ba, "sw8_step_p256") + n(ba, "L_sw8_mbcast") + 8 * (n(ba, "L_sw8_mb_loop") + n(ba, "L_sw8_mb_next")) + n(ba, "L_sw8_mb_tail") + n(ba, "L_sw8_mb_save") + n(ba, "L_sw8_done")
    sw8_marker_wave_core_wc = 24 * sw8_scan_wc + 8 * n(ba, "L_sw8_m_in") + 16 * sw8_mb_scan_wc + 8 * n(ba, "L_sw8_mb_out")
    sw8_ep_rx_disp_extra = n(ba, "L_sw8q_col_loop") + max(n(ba, "L_sw8q_c_col_v"), n(ba, "L_sw8q_c_col_res"))
    sw8_ep_marker_wc = (
        n(ba, "sw8_quiesce_axis_p256") + n(ba, "L_sw8q_send_m") + n(ba, "L_sw8q_port_ok")
        + 2 * (n(ba, "L_sw8q_col_loop") + n(ba, "L_sw8q_c_wfe"))
        + n(ba, "L_sw8q_c_got_m") + n(ba, "L_sw8q_c_bar_res") + n(ba, "L_sw8q_done")
    )

    _L = locals()
    keys = (
        "gfp_mul_wc", "gfp_sqr_wc", "gfp_sub_wc", "fe_red_ct_wc", "fe_add_ct_wc", "fe_sub_ct_wc",
        "gfp_inv_wc", "yprep_frac_wc", "ychain_per_lane_wc", "ychain_const_wc", "ychain_batch_wc",
        "ychain_p0_wc", "yprep_wc", "ypipe_tx_pkt32_wc", "ypipe_tx_pkt32_ls64", "ypipe_pro_epi",
        "ypipe_pkt32_wc", "ypipe_pkt32_ls64", "seed_send_wc", "seed_send_ls64", "seed_recv_wc",
        "seed_recv_ls64", "byd_pro_epi", "fwd_pro_epi", "fwd_oct_6_hot", "fwd_oct_6_wc", "fwd_oct_6_ls64", "fwd_oct_1_wc",
        "bwd_pro_epi", "bwd_pro_epi_ls64", "bwd_oct_2_hot", "bwd_oct_2_wc", "bwd_oct_2_ls64", "bwd_oct_1_wc", "bwd_flush_stub_wrap",
        "bwd_flush_stub_ls64", "gate_wc", "btx_512", "btx_512_ls64", "r1_512_hot", "r1_512_ls64",
        "r1_flush_stub_wrap", "r1_flush_stub_ls64", "hb_512_hot", "hb_512_ls64_hot",
        "hb_cold_enter_s1", "hb_cold_full_init", "hb_cold_step_miss", "hb_cold_l1_s1",
        "hb_cold_l1_s2", "hb_cold_cand_wr", "hb_cold_cand_skip", "hb_cold_cand_hit",
        "hb_cold_cand_hit_capfull", "hb_cold_step_ls64", "zva_loop_2048",
        "tu_loop_64_fast", "tu_slow64_extra", "tu_pro_epi", "tu_tail_wc", "tud_loop_wc",
        "tc1_loop_32", "tcb_loop_64_fast", "tcb_slow64_extra", "tcb_pro_epi", "tcb_tail_wc",
        "tcm_loop_64_fast", "tcm_slow64_extra", "tcm_pro_epi", "tcm_tail_wc", "tt6_loop_8_wc", "tt6_pro_epi", "tt6_tail_wc",
        "dtx_var_wc", "dtx_var_ls64", "dr1_var_wc", "dr1_fl_wrap", "dr1_var_ls64",
        "dhb_var_hot_wc", "dhb_var_ls64", "txr_wrap", "txc_wrap", "dtxc_wrap", "dtxr_wrap",
        "wfe_iter_wc", "rx_row_disp_wc", "rx_col_disp_wc", "bar_drain_tx_wc", "bar_send_wc",
        "bar_recv_wc", "bar_send_pay_wc", "bar_recv_pay_wc", "extract_pass_wc", "extract_ls64_wc",
        "bar_tree_pass_wc", "bar_quiesce_wc", "res_quiesce_wc", "res_bar_grp_per_node",
        "res_bar_grp_ls64", "res_net_per_cand_wc", "res_net_per_cand_ls64", "bar_mid_grp_per_node",
        "bar_mid_grp_ls64", "bar_grp_per_node", "bar_grp_ls64", "sw8_scan_wc",
        "sw8_pkt256_stage_wc", "sw8_pkt1_stage_wc", "sw8_pkt2_stage_wc", "sw8_pkt257_stage_wc",
        "sw8_mb_scan_wc", "sw8_marker_wave_core_wc", "sw8_ep_rx_disp_extra", "sw8_ep_marker_wc",
    )
    out = {k: _L[k] for k in keys}
    out["gfp_add_wc"] = gfp_add_c
    return out
