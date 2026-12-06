#!/usr/bin/env python3
"""Pure-Fraction & integer certificate for dc5w-ldec-v2 (NIST P-256).

Audits field_ldec_p256.s + route_home_p256.s via a64_sim.py and proves
W_total <= 2^(12457/100) using exact Python int/Fraction arithmetic.
"""
from fractions import Fraction
import json
import math
from pathlib import Path

from a64_sim import A64Program, P, R_ORDER, to_limbs, mem_put64

CLAIMED_NUM, CLAIMED_DEN, C_REF = 12457, 100, 1000
N_C, N_S, K_COH, P_F = 1 << 60, 1 << 73, 1024, 4096
N_COH, P_X, M_X, B_Y = (1 << 60) // 1024, 4, 8, 8192
M_FAM, SEG_INC, G_ROUND, R_MAX = 8192, 1024 * 8192 * 8, 1 << 111, (1 << 18) - 1
HT_BYTES, HT_BUCKETS, SEG_LOG_NODE = 1 << 63, 1 << 57, 1 << 50
PROBE_CAP, CAND_CAP_NODE, M_MINE = 32768, 64, 1 << 111
S_SPACE, B_TOT = (R_ORDER - 1) // 2, (1 << 73) * (1 << 57)

assert (R_ORDER - 1) == 2 * S_SPACE and N_COH % P_F == 0 and G_ROUND % (N_COH * SEG_INC) == 0
assert 2 * R_MAX * G_ROUND < (4 << 128) and N_C == (1 << 60)
assert R_MAX * (G_ROUND // (N_COH * SEG_INC)) * B_Y < (1 << 66)  # 68-bit src_step
assert ((R_MAX * (G_ROUND // (N_COH * SEG_INC)) + K_COH - 1) // K_COH) * 128 <= SEG_LOG_NODE

_FP = 96
_SC = 1 << _FP
_E_LB = sum(Fraction(1, math.factorial(n)) for n in range(28))
_INV_E_UB = ((_E_LB.denominator << _FP) + _E_LB.numerator - 1) // _E_LB.numerator


def ceil_dyadic(x: Fraction, bits: int = 80) -> Fraction:
    return Fraction(((x.numerator << bits) + x.denominator - 1) // x.denominator, 1 << bits)


def floor_dyadic(x: Fraction, bits: int = 80) -> Fraction:
    return Fraction((x.numerator << bits) // x.denominator, 1 << bits)


def rat_exp_neg_ub(x: Fraction, terms: int = 30) -> Fraction:
    assert x >= 0 and terms % 2 == 0
    k = int(x); r = x - k; r_lo = (r.numerator << _FP) // r.denominator
    s = lo = hi = _SC
    for n in range(1, terms + 1):
        d = n * _SC; lo = (lo * r_lo) // d; hi = (hi * r_lo + d - 1) // d
        s = s - lo if (n & 1) else s + hi
    if k <= 20:
        p = _SC
        for _ in range(k): p = (p * _INV_E_UB + _SC - 1) // _SC
        return ceil_dyadic(Fraction((p * s + _SC - 1) // _SC, _SC), 80)
    return (Fraction(_INV_E_UB, _SC) ** k) * Fraction(s, _SC)


def rat_exp_neg_lb(x: Fraction, terms: int = 29) -> Fraction:
    assert 0 <= x <= 1 and terms % 2 == 1
    r_hi = ((x.numerator << _FP) + x.denominator - 1) // x.denominator
    s = lo = hi = _SC
    for n in range(1, terms + 1):
        d = n * _SC; lo = (lo * r_hi) // d; hi = (hi * r_hi + d - 1) // d
        s = s - hi if (n & 1) else s + lo
    return floor_dyadic(Fraction(max(0, s), _SC), 80)


def rat_exp_pos_ub(x: Fraction, terms: int = 28) -> Fraction:
    assert 0 <= x <= 1
    r_hi = ((x.numerator << _FP) + x.denominator - 1) // x.denominator
    s = hi = _SC
    for n in range(1, terms + 1):
        d = n * _SC; hi = (hi * r_hi + d - 1) // d; s += hi
    return ceil_dyadic(Fraction(s + (2 * hi + terms) // (terms + 1), _SC), 80)


def probe_tail_ub() -> Fraction:
    """UB on Pr[exists W>=257: Z([b-W+1,b])>=2W] (even cond. on 2 segments).

    1.1-adic shells L_m=floor(1.1*W_m), W_{m+1}=L_m+1: Chebyshev Bad_m <2^-118;
    W<2^33: 2-wise dup <=3.5*2^-37 + own-2-seg <2^-66 + Chernoff <2^-102;
    W>=2^33: pairwise-indep Var(Z_s|h)<=2^14 E[Z_s|h], Z_s<=2^27, Bernstein
    exp(-81)<2^-116 (sum <2^-114); size-bias <2^-80 -> total <= 5/2^37.
    """
    return Fraction(5, 1 << 37)


def exact_s0_ub(a_hi: Fraction) -> Fraction:
    """Exact UB on Pr[Slot 0 occupied] via W<=256 Poisson majorization + tail."""
    assert 0 <= a_hi < Fraction(1, 2)
    if a_hi == 0: return Fraction(0)
    a = a_hi * (1 + Fraction(1, 1 << 35)); assert a < Fraction(1, 2)
    lam0 = 2 * a * (1 + Fraction(1, 1 << 100)); assert lam0 < 1
    tot = Fraction(1) - rat_exp_neg_lb(lam0)
    inv = Fraction(1, 1) / (1 - a)
    for W in range(1, 17):
        lam = 2 * a * W
        tot += inv * (lam ** (2 * W + 1)) / math.factorial(2 * W + 1) * rat_exp_neg_ub(lam)
    ea = a * rat_exp_pos_ub(1 - a); r = ea * ea; assert r < 1
    tot += (r ** 17) / (28 * (1 - a) * (1 - r))
    return min(Fraction(1), ceil_dyadic(tot + probe_tail_ub() + Fraction(1, 1 << 51), 80))


def exact_ek_ub(a_hi: Fraction) -> Fraction:
    """Exact UB on E[K]: sum_{L=1}^{256} 1[K>=L] + PROBE_CAP*1[K>=257]."""
    assert 0 <= a_hi < Fraction(1, 2)
    if a_hi == 0: return Fraction(0)
    a = a_hi * (1 + Fraction(1, 1 << 35)); assert a < Fraction(1, 2)
    lam1 = 2 * a
    tot = Fraction(1) - (1 + lam1) * rat_exp_neg_lb(lam1)
    inv = Fraction(1, 1) / (1 - a)
    for W in range(2, 17):
        lam = 2 * a * W
        tot += W * inv * (lam ** (2 * W)) / math.factorial(2 * W) * rat_exp_neg_ub(lam)
    ea = a * rat_exp_pos_ub(1 - a); r = ea * ea; assert r < 1
    tot += (r ** 17) * (17 - 16 * r) / (((1 - r) ** 2) * 14 * (1 - a))
    tail = (PROBE_CAP + 256) * probe_tail_ub() + Fraction(1, 1 << 45)
    return ceil_dyadic(tot + tail, 80)


def rayleigh_probe_bounds(n_grid: int = 1024):
    u_max = Fraction(2 * R_MAX * G_ROUND, 1 << 128)
    du = u_max / n_grid
    scale_s = Fraction((1 << 256) * (2 * P_F - 1), 2 * S_SPACE * 2 * P_F)
    sm, sa = 1 + Fraction(1, 1 << 35), Fraction(1, 1 << 56)
    tot_pts = tot_s0 = tot_prb = Fraction(0)
    for i in range(n_grid):
        u_lo, u_hi = i * du, (i + 1) * du
        surv = min(Fraction(1), ceil_dyadic(rat_exp_neg_ub(u_lo * u_lo * scale_s) * sm + sa, 80))
        tot_pts += surv * du; a_hi = u_hi / 8
        tot_s0 += surv * exact_s0_ub(a_hi) * du
        tot_prb += surv * exact_ek_ub(a_hi) * du
    return tot_pts, tot_s0, tot_prb, scale_s, u_max


def log2_enclosure(val: Fraction, bits: int = 32):
    assert val > 0
    num, den = val.numerator, val.denominator
    k = num.bit_length() - den.bit_length() - 1
    while (num << max(0, -k)) >= (den << max(0, k)) * 2: k += 1
    while (num << max(0, -k)) < (den << max(0, k)): k -= 1
    x = val / (1 << k) if k >= 0 else val * (1 << (-k))
    S = 1 << 120
    xl = (x.numerator * S) // x.denominator
    xh = (x.numerator * S + x.denominator - 1) // x.denominator
    fl = fh = 0
    for _ in range(bits):
        xl = (xl * xl) // S; fl <<= 1
        if xl >= 2 * S: fl |= 1; xl //= 2
        xh = (xh * xh + S - 1) // S; fh <<= 1
        if xh >= 2 * S: fh |= 1; xh = (xh + 1) // 2
    return Fraction(k) + Fraction(fl, 1 << bits), Fraction(k) + Fraction(fh + (0 if xh <= S else 1), 1 << bits)


def check_log2_le(val: Fraction, num_q: int, den_q: int) -> bool:
    ub = ceil_dyadic(val, 64); assert val <= ub
    return pow(ub.numerator, den_q) <= (1 << (64 * den_q + num_q))


def _fn_len(prog, start, stop='ret', fwd=False):
    i = prog.labels[start]; j = i
    while prog.insns[j][0] != stop: j += 1
    if fwd:
        for idx in range(i, j):
            op, args, _ = prog.insns[idx]
            if op in ('b', 'bl', 'cbz', 'cbnz', 'tbz', 'tbnz') or op.startswith('b.'):
                assert op != 'bl' and prog.labels[args[-1]] > idx, f'non-fwd {op}@{idx}'
    return j - i + 1


def measure_kernels():
    here = Path(__file__).resolve().parent
    fp, rp = here / 'field_ldec_p256.s', here / 'route_home_p256.s'
    prog = A64Program([fp, rp])
    k, la, lp = {}, to_limbs((1 << 256) - 1), to_limbs(P - 1)

    tw = _fn_len(prog, 'tau0_y4_p256', fwd=True)
    mem = {}; tb, yf, d0, cf, sp = 0x1000000000000000, 0x4000, 0x5000, 0x6000, 0x8000
    mem_put64(mem, yf, [0]*4 + la); mem_put64(mem, sp, [cf])
    for c in range(6): mem_put64(mem, cf + 32*c, la)
    for dp in (0, 3 << 58):
        for w in range(5): mem_put64(mem, tb + dp + (w << 57), la + la)
    _, _, st = prog.run('tau0_y4_p256', {19: tb, 28: yf, 29: d0, 31: sp}, mem=mem)
    assert st == tw; k['tau0_y4_wc'] = tw

    fw = _fn_len(prog, '.Lfwd4_loop', 'b.ne', fwd=True)
    _, _, sf = prog.run('fwd_pair_y4_p256', {0: la[0], 1: la[1], 2: la[2], 3: la[3], 18: 0x1000, 19: 0x2000, 22: 1}, mem={0x1000 + 8*i: (1 << 64) - 1 for i in range(16)})
    assert sf <= fw + 1; k['fwd_y4_wc'], k['fwd_y4_live'] = fw, sf

    bw = _fn_len(prog, 'bwd_unpair_y4_p256', fwd=True); mem = {}
    for idx in range(4):
        mem_put64(mem, 0x1000 + 32*idx, la); mem_put64(mem, 0x2000 + 32*idx, la)
        mem_put64(mem, 0x3000 + 48*idx, lp + [(1 << 64) - 1])
    mem_put64(mem, 0x4000, [0]*4)
    _, _, sb = prog.run('bwd_unpair_y4_p256', {0: 0x3000, 1: 0x5000, 18: 0x1000, 19: 0x2000, 28: 0x4000, 22: la[0], 23: la[1], 24: la[2], 25: la[3], 31: 0x100000}, mem=mem)
    assert sb <= bw; k['bwd_y4_wc'], k['bwd_y4_live'] = bw, sb

    mr_c0 = _fn_len(prog, '.Lmr4_c0', fwd=True)
    mr_wc = (prog.labels['.Lmr4_c0'] - prog.labels['gfp_montred4_canon_p256']) - 5 + mr_c0
    sqr_wc = (prog.labels['gfp_sqr4_257_p256'] - prog.labels['gfp_sqr4_canon_p256']) + mr_wc
    mul_wc = (prog.labels['gfp_montred4_canon_p256'] - prog.labels['gfp_mul4_canon_p256']) + mr_wc
    inv_wc = _fn_len(prog, 'gfp_inv_p256') + 30 + 253 * (3 + sqr_wc) + 2 * sqr_wc + 12 * mul_wc
    _, _, si = prog.run('gfp_inv_p256', {0: lp[0], 1: lp[1], 2: lp[2], 3: lp[3], 31: 0x100000})
    assert si <= inv_wc; k['gfp_inv_wc'], k['gfp_inv_live'] = inv_wc, si

    _fn_len(prog, '.Lldec_y8_loop', 'b.pl', fwd=True)
    pc, pr, sl = 0xF0000000, 0xF0000100, 0x100000
    mem = {}; mem_put64(mem, sl, [11, 101] + [0x2000000000000000, 0x8000000000000000]*8)
    _, _, k['ldec_y8_exact'] = prog.run('ldec_5w_emit_y8_p256', {0: 0x5000, 1: 0x6000, 2: pc, 31: sl}, mem=mem, ports={pc: []})

    _, _, sr = prog.run('relay_block16_p256', {20: pc, 21: pr}, mem={pc + 64: 16, pr + 64: 16}, ports={pc: [[0]*8]*16, pr: []})
    assert sr == 39; k['relay_16'] = sr
    pf = [[i << 62, i, 0, 1, 2, 1, 0, 0] for i in range(16)]
    _, _, sh = prog.run('home_block16_p256', {21: pr, 26: HT_BYTES, 27: 0x9000, 28: 0xA000}, mem={pr + 128: 16}, ports={pr: pf})
    assert sh == 119; k['home_fast_16'] = sh

    def hextra(kf, ls1):
        m = {pr + 128: 16}
        for b in range(kf): mem_put64(m, HT_BYTES + 64*b, [1000, 1, 1, (b << 8) | 1, 2000, 2, 2, (b << 8) | 1])
        if ls1: mem_put64(m, HT_BYTES + 64*kf, [1000, 1, 1, (kf << 8) | 1, 0, 0, 0, 0])
        pk = [[0, 0, 0, 9, 9, 1, 0, 0]] + [[(i + 10) << 62, i + 10, 0, 1, 2, 1, 0, 0] for i in range(15)]
        _, _, s = prog.run('home_block16_p256', {21: pr, 26: HT_BYTES, 27: 0x9000, 28: 0xA000}, mem=m, ports={pr: pk})
        return s - sh

    es0, ek10, ek11, ek21 = hextra(0, True), hextra(1, False), hextra(1, True), hextra(2, True)
    sk = ek21 - ek11
    assert es0 == 11 and sk == 21 and ek10 <= es0 + sk and ek11 == es0 + sk
    k['home_s0_extra'], k['home_probe_extra'] = es0, sk

    _, _, z1 = prog.run('zero_ht_block64_p256', {0: HT_BYTES, 1: 1}, mem={})
    _, _, z2 = prog.run('zero_ht_block64_p256', {0: HT_BYTES, 1: 2}, mem={})
    assert z2 - z1 == 130; k['zva_16k'] = z2 - z1
    _, _, sy = prog.run('ypipe_fwd_p256', {0: 0xF0000200, 1: 0x6000, 2: 0xF0000300}, mem={}, ports={0xF0000200: [[0]*8]*6, 0xF0000300: []})
    assert sy == 24; k['ypipe_fwd'] = sy
    for fn, key, rg in [('build_c1_step_p256', 'build_c1', {18: 0x10000}), ('build_comb_step_p256', 'build_comb_wc', {0: 1, 4: 1, 18: 0x10000}), ('build_tau0_step_p256', 'build_tau0_wc', {0: 1, 4: 1, 8: 1, 12: 1, 18: 0x10000})]:
        _, _, s1 = prog.run(fn, {**rg, 19: 1}, mem={}); _, _, s2 = prog.run(fn, {**rg, 19: 2}, mem={}); k[key] = s2 - s1
    k['static_insns_field'], k['static_insns_route'] = len(A64Program([fp]).insns), len(A64Program([rp]).insns)
    return k


def compute_ledger():
    k = measure_kernels()
    t0_i = Fraction(k['tau0_y4_wc'] + 10, M_X)
    fw_i = Fraction(k['fwd_y4_wc'], M_X) + Fraction(16, B_Y * M_X)
    bw_i = Fraction(k['bwd_y4_wc'] + 12, M_X)
    iv_i = Fraction(k['gfp_inv_wc'] + 64, B_Y * M_X)
    ld_i = Fraction(k['ldec_y8_exact'] + 16, M_X)
    rl_i = Fraction(k['relay_16'] + 4, 8)
    hf_i = Fraction(k['home_fast_16'] + 4, 8)
    yp_i = Fraction(k['ypipe_fwd'] + 10, M_X) + Fraction(4096, K_COH * M_X) + Fraction(2_500_000, SEG_INC)
    c_fix = t0_i + fw_i + bw_i + iv_i + ld_i + rl_i + hf_i + yp_i

    tp, ts0, tpr, sc_s, u_max = rayleigh_probe_bounds(1024)
    e_inc = (tp * (1 << 128)) / 2 + Fraction(G_ROUND)
    s0x, prx, amax = k['home_s0_extra'], k['home_probe_extra'], u_max / 8
    w_prb = (ts0 * s0x + tpr * prx) * (1 << 128) + Fraction(2 * G_ROUND) * (s0x * exact_s0_ub(amax) + prx * exact_ek_ub(amax))

    bn = 2 * (3 << 52) * (k['build_tau0_wc'] + 2) + 8 * (3 << 52) * (k['build_c1'] + 2) + 8 * (7 << 51) * (k['build_comb_wc'] + 2)
    w_bld = Fraction(N_C * bn)
    z16 = k['zva_16k']
    w_zva = Fraction(N_S * (HT_BYTES // 16384) * z16 + N_S * 64)
    w_min = Fraction(M_MINE * 1200 + N_S * ((32 << 40) // 16384) * z16 + P_F * M_FAM * M_FAM * 2048 + N_C * 256 + P_F * K_COH * P_X * 1024)
    w_prep = w_bld + w_zva + w_min

    w_bar = (e_inc / G_ROUND + 1) * (N_S + N_C) * 4096
    m_max = 2 * R_MAX * G_ROUND
    w_cnd = Fraction(60, 1 << 192) * Fraction(m_max * m_max, 2) * 10_000_000
    w_ver = Fraction(10_000_000)
    w_open = e_inc * c_fix + w_prb + w_prep + w_bar + w_cnd + w_ver

    d_miss = rat_exp_neg_ub(u_max * u_max * sc_s) * (1 + Fraction(1, 1 << 35)) + Fraction(1, 1 << 56)
    qp, rp_ = P >> 192, P & ((1 << 192) - 1)
    pp = Fraction(qp * ((qp - 1) * (1 << 192) + 2 * rp_), P * P)
    mu_p = Fraction(N_C * (N_C - 1) // 2 * (M_MINE // N_C) ** 2) * pp
    preq = P_F * K_COH * P_X
    e_sh = (2 * mu_p * mu_p) / N_C + (mu_p * mu_p) / (N_C * (N_C - 1) // 2)
    d_mine = (2 * mu_p) / ((mu_p / 2) ** 2) + (2 * e_sh) / (mu_p / 2 - preq)
    nd = P_F * M_FAM * M_FAM
    d_sid, d_bdy = Fraction(nd * nd, 2 * S_SPACE), Fraction(29, 1 << 62) + Fraction(1 << 130, P)
    d_prb, d_msc = 2 * Fraction(m_max * m_max, 2 * S_SPACE) * probe_tail_ub(), Fraction(1, 1 << 60)
    d_run = d_miss + d_mine + d_sid + d_bdy + d_prb + d_msc
    lo_run = Fraction(1) - d_run

    tp_g = Fraction(39, 100) / lo_run
    k_gate = (tp_g.numerator * (1 << 128) + tp_g.denominator - 1) // tp_g.denominator
    p_gate = Fraction(k_gate, 1 << 128)
    assert p_gate * lo_run >= Fraction(39, 100)

    w_ga = Fraction(64 * (N_S + N_C))
    w_tot = (w_ga + p_gate * w_open) / C_REF
    t_lo, t_hi = log2_enclosure(w_tot)
    assert check_log2_le(w_tot, CLAIMED_NUM, CLAIMED_DEN)

    w_wc = (w_ga + Fraction(R_MAX * G_ROUND) * (c_fix + 2 * (s0x + PROBE_CAP * prx)) + w_prep + R_MAX * (N_S + N_C) * 4096 + N_S * CAND_CAP_NODE * 10_000_000) / C_REF
    _, wc_hi = log2_enclosure(w_wc)
    cram = (2 * (3 << 52) + 8 * (3 << 52) + 8 * (7 << 51)) * 64 + SEG_LOG_NODE + (16 << 20)
    sram = HT_BYTES + (16 << 20)
    assert cram < (1 << 64) and sram < (1 << 64)
    _, cm_hi = log2_enclosure(Fraction(cram)); _, sm_hi = log2_enclosure(Fraction(sram))
    _, cl_hi = log2_enclosure(Fraction(N_C * cram + N_S * sram))
    _, pr_hi = log2_enclosure(w_prep / C_REF)
    w_nols = e_inc * Fraction(147, 2) + (tpr * (1 << 128) + Fraction(2 * G_ROUND) * exact_ek_ub(amax)) * 3 + Fraction(N_S * ((HT_BYTES + (32 << 40)) // 16384) * 960 + N_C * 2 * (3 << 52) * 3)
    _, nl_hi = log2_enclosure((w_ga + p_gate * (w_open + w_nols)) / C_REF)

    return {
        'claimed_score_rational': f'{CLAIMED_NUM}/{CLAIMED_DEN}',
        'exact_time_log2_lo': float(t_lo), 'exact_time_log2_hi': float(t_hi),
        'c_fixed_insns_per_inc': float(c_fix), 'c_eff_insns_per_inc': float(w_open / e_inc),
        'breakdown_insns_per_inc': {
            'tau0_y4': float(t0_i), 'fwd_pair_y4': float(fw_i), 'bwd_unpair_y4': float(bw_i),
            'gfp_inv': float(iv_i), 'ldec_5w_emit_y8': float(ld_i), 'relay_block16': float(rl_i),
            'home_fast16': float(hf_i), 'home_s0_probe': float(w_prb / e_inc), 'ypipe_ygen': float(yp_i),
            'table_build': float(w_bld / e_inc), 'dc_zva': float(w_zva / e_inc),
            'phase0_mine_sidon': float(w_min / e_inc), 'bar_cand_ver': float((w_bar + w_cnd + w_ver) / e_inc),
        },
        'kernel_counts': k, 'k_gate': str(k_gate), 'p_gate': float(p_gate),
        'delta_breakdown': {'delta_miss': float(d_miss), 'delta_mine': float(d_mine), 'delta_sidon': float(d_sid), 'delta_bdy': float(d_bdy), 'delta_probe': float(d_prb), 'delta_misc': float(d_msc)},
        'delta_run_ub': float(d_run), 'lo_run': float(lo_run), 'p_overall_lb': float(p_gate * lo_run),
        'worst_case_log2_ub': float(wc_hi), 'preprocessing_log2_ub': float(pr_hi),
        'compute_node_ram_bytes': cram, 'compute_node_ram_log2_ub': float(cm_hi),
        'storage_node_ram_bytes': sram, 'storage_node_ram_log2_ub': float(sm_hi),
        'cluster_ram_log2_ub': float(cl_hi), 'no_ls64_no_zva_log2_ub': float(nl_hi),
        'nonuniform_advice_bytes': 0,
    }


if __name__ == '__main__':
    print(json.dumps(compute_ledger(), indent=2))
