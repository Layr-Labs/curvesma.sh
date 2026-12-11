"""verify_stage4_boot.py — Fortress Wave-1 v16 Unconditional Window-Max 144-Node Interior DP &
Deterministic 5-Gate Hard Root Cap (KNAP-5G: exact integer knapsack DP over all prime multisets
passing the 5-gate ECM -> pointwise slot cap S_sub <= S_det = 182 and root-pattern-uniform upper
bound W_det on conditional expected subtree work E[W_sub | accepted root] under H1/H-EA/H-ECM;
ZERO root-conditioning ratio, ZERO r_hi for subtree work/slots) over Zero-BKZ 48D L_24
(VL-022 S=32, BA=4.0, full 2048/2048 [2269, 2369] unseen holdout, dm=0.0625).
"""
from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction as Fr
import functools
import itertools
import math
from math import ceil, floor, log, log1p, log2, sqrt
import operator as _OP

from audit_algebra import NTT3_PRIMES
from verify_fortress_cohorts import (
    RSTEP,
    _bareiss_node_costs_live,
    _build_and_certify_rho_th_pair,
    _log2li_upper,
    _pk_k,
    _pm_k,
    _rho_hi,
    _rho_lo,
    _rho_tables,
    _smooth_part_upper,
    _ss_upper2_ord,
    _surv_upper,
    _window_rows,
    verify_fortress_h5_cohorts_live,
    verify_m1_semiring_exact_fraction_audit,
    verify_vl022_single_basis_s32,
)
from verify_kernels import desc_sieve_cell_ir, verify_pt3d_descbk_calib_live

UNIT = 20000.0
MESH_N = 96
DM_VOLT = 0.0625
PT3D_TABLE_BUILD_IR = 8_000_000.0
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: sum(map(_m, a, b)))
_NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
_LOG2_12 = log2(12.0)
_B1_FINE = tuple(sorted({int(round(2.0 ** (k / 2.0))) for k in range(12, 74)}))
_WHEELS = (30, 210, 2310, 30030, 510510)
_PHI_HALF = {30: 4, 210: 24, 2310: 240, 30030: 2880, 510510: 46080}
_NTT3_RATIOS = (100, 30, 200, 500, 1000, 1500, 1)


def _ntt3_F(M_prod: float, c_ntt: float = 42.75) -> float:
    m = ceil(max(M_prod, 1.0))
    if m <= 1:
        return 12.0
    sb = (2.0 * m * m + 4.0 * m) if m <= 256 else 1e30
    if m > (1 << 48):
        return 3.0 * _ntt3_F(ceil(m / 2.0), c_ntt) + 20.0 * m
    k = max(2, (m - 1).bit_length())
    n2 = float(1 << k)
    c2 = c_ntt * n2 * k + (26.0 * n2 if (k & 1) else 0.0) + 100.0 * n2 + (512.0 * n2 if n2 > (1 << 26) else 0.0)
    n3 = 3.0 * float(1 << (k - 2))
    if n3 >= m and k >= 3:
        c2 = min(c2, c_ntt * n3 * (k - 2) + (26.0 * n3 if ((k - 2) & 1) else 0.0) + 244.0 * n3 + (512.0 * n3 if n3 > (1 << 26) else 0.0))
    return min(sb, c2)


@functools.lru_cache(None)
def _ss_grid_ecm(b1: int, b2: int):
    steps, base, top = 256, log2(b1), log2(b2)
    if top <= base:
        return base, (), (), (), ()
    span = top - base
    inv_br = (1.0 / RSTEP) / base
    los = tuple(base + span * i / steps for i in range(steps))
    los_br = tuple(x * inv_br for x in los)
    wts = tuple(log((base + span * (i + 1) / steps) / (base + span * i / steps)) for i in range(steps))
    suf, acc = [0.0] * (steps + 1), 0.0
    for i in range(steps - 1, -1, -1):
        acc += wts[i]
        suf[i] = acc
    return base, los, los_br, wts, tuple(suf)


@functools.lru_cache(None)
def _semismooth_lo_ecm(fbits: float, b1: int, b2: int) -> float:
    m = fbits - _LOG2_12
    base, los, los_br, wts, suf = _ss_grid_ecm(b1, b2)
    u0 = m / base
    if u0 <= 1.0:
        return 1.0 - 1e-15
    tl = _rho_tables()[1]
    ntab, inv_r = len(tl), 1.0 / RSTEP
    i0 = ceil(u0 * inv_r)
    acc = tl[i0] if i0 < ntab else 0.0
    if los:
        inv_br, cut = inv_r / base, bisect_left(los, m - base)
        if cut < 256:
            acc += suf[cut]
        if cut > 0:
            lo_i = bisect_left(los, m - (ntab - 1) / inv_br, 0, cut)
            if lo_i < cut:
                ms = m * inv_br
                while lo_i < cut and ceil(ms - los_br[lo_i]) >= ntab:
                    lo_i += 1
                while cut > lo_i and (m - los[cut - 1]) <= base:
                    cut -= 1
                    acc += wts[cut]
                if lo_i < cut:
                    acc += _SUMPROD(map(tl.__getitem__, map(ceil, map(_OP.sub, itertools.repeat(ms), los_br[lo_i:cut]))), wts[lo_i:cut])
    return min(acc, 1.0 - 1e-15)


@functools.lru_cache(None)
def _tree_branch_caps_tab(S_lim: int = 2600):
    s_min = 31
    dp_l2, dp_g = [0] * (S_lim + 1), [0.0] * (S_lim + 1)
    for S in range(S_lim + 1):
        bf = S + 1
        Lf = max(2, (bf + 63) >> 6)
        bl2, bg = Lf * Lf, 2.0 * bf * (12 * Lf + 16)
        if S >= 2 * s_min:
            s_hi = S - s_min
            for s in [s_min] + [s for k in range(1, (bf >> 6) + 2) for s in ((k << 6) - 1, k << 6) if s_min < s <= s_hi]:
                bi = s + 1
                Ls = max(2, (bi + 63) >> 6)
                v2, vg = Ls * Ls + dp_l2[S - s], 2.0 * bi * (12 * Ls + 16) + dp_g[S - s]
                if v2 > bl2:
                    bl2 = v2
                if vg > bg:
                    bg = vg
        dp_l2[S], dp_g[S] = bl2, bg
    return dp_l2, dp_g


def _tree_branch_caps(nb: int):
    S_max = nb - 1
    dp_l2, dp_g = _tree_branch_caps_tab(max(2600, S_max))
    return dp_l2[S_max], dp_g[S_max]


@functools.lru_cache(None)
def _pmul_single_L(na: int, nb: int, L: int, mont5: float, c_ntt: float = 42.75) -> float:
    mul = mont5 * ((L * L) / 25.0)
    c_sb = float(na * nb) * mul
    out_deg = na + nb - 1
    S = ceil((128 * L + max(1, ceil(log2(max(na, nb) + 2)))) / 64.0)
    out_limbs = out_deg * S + S
    n_ntt = 1 << max(2, ceil(log2(out_limbs)))
    if n_ntt * ((1 << 64) - 1) ** 2 >= _NTT3_PROD or n_ntt > (1 << 48):
        return c_sb
    return min(c_sb, _ntt3_F(out_limbs, c_ntt) + 20.0 * out_limbs + out_deg * (2.0 * mul + 20.0 * L))


@functools.lru_cache(None)
def _pmul_tree_ms_mr(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> tuple[float, float]:
    ms, mr = _pmul_tree_ms_mr(na, nb, L_full - 1, mont5, c_ntt) if L_full > 2 else (0.0, 0.0)
    s_lo = max(32, 1 if L_full == 2 else 64 * (L_full - 1) + 1) - 1
    v = _pmul_single_L(na, nb, L_full, mont5, c_ntt)
    return (v if v > ms else ms), (v / float(s_lo) if v / float(s_lo) > mr else mr)


def _pmul_tree_cap(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    ms, mr = _pmul_tree_ms_mr(na, nb, L_full, mont5, c_ntt)
    v = (64 * L_full - 1) * mr
    return v if v > ms else ms


@functools.lru_cache(None)
def _ptree_build(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    if d <= 1:
        return 0.0
    h = d // 2
    return _ptree_build(h, L_full, mont5, c_ntt) + _ptree_build(d - h, L_full, mont5, c_ntt) + _pmul_tree_cap(h + 1, d - h + 1, L_full, mont5, c_ntt)


@functools.lru_cache(None)
def _ptree_mid(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    if d <= 1:
        return 0.0
    h = d // 2
    r = d - h
    return _pmul_tree_cap(d, r + 1, L_full, mont5, c_ntt) + _pmul_tree_cap(d, h + 1, L_full, mont5, c_ntt) + _ptree_mid(h, L_full, mont5, c_ntt) + _ptree_mid(r, L_full, mont5, c_ntt)


@functools.lru_cache(None)
def _ntt3_block_terms(d: int, L_full: int, mont5: float, c_ntt: float = 42.75):
    pb = _ptree_build(d, L_full, mont5, c_ntt)
    return pb, pb + _ptree_mid(d, L_full, mont5, c_ntt) + 4.0 * _pmul_tree_cap(d + 1, d + 1, L_full, mont5, c_ntt)


def _stage2_ntt3_ir(b1: int, b2: int, wheel: int, L_full: int, omega_max: int, l2_max: int, g_max: float, mont5: float, c_ntt: float = 42.75) -> float:
    mul = mont5 * (l2_max / 25.0)
    J, G = _PHI_HALF[wheel], ceil(b2 / wheel) + 1
    gen_ir = (6.0 * (wheel // 2 + G) + 3.0 * (J + G)) * mul + (2.0 + 2.0 * ceil(log2(max(2, J + G))) * omega_max) * g_max
    d = min(J, G)
    n_blk = ceil(max(J, G) / float(d))
    pb, blk_ir = _ntt3_block_terms(d, L_full, mont5, c_ntt)
    eval_ir = 1.15 * (pb + n_blk * (blk_ir + d * (2.0 * mul + 4.0 * L_full)))
    gcd_ir = (n_blk + 2 * ceil(log2(max(2, d))) * omega_max) * g_max
    m_hi = G * wheel + wheel // 2
    s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
    return gen_ir + eval_ir + gcd_ir + 2.0 * J * mul + 2.0 * ceil(log2(max(2, J))) * omega_max * g_max + max(1, omega_max // 2) * s23


@functools.lru_cache(None)
def _pre_rung_26_48_min_p_base() -> float:
    b1, b2 = 8192, 819200
    proj_ok, cfac, lb1, min_p = 1.0 - 1.0 / b1, 2.0 / (sqrt(b1) * log(sqrt(b1))), log2(b1), float("inf")
    for i in range(440):
        a = 26.0 + i * 0.05
        b = min(48.0, a + 0.05)
        b2e = min(b2, int(2.0 ** (a - _LOG2_12)))
        s2 = max(0.0, _semismooth_lo_ecm(b, b1, b2e) - _semismooth_lo_ecm(b, b1, b1)) if b2e > b1 else 0.0
        tilt = _rho_hi(max((a - _LOG2_12) / lb1 - 2.0, 1.0)) / max(_rho_lo((b - _LOG2_12) / lb1), 1e-300)
        min_p = min(min_p, s2 * max(0.0, 1.0 - tilt * cfac) * proj_ok)
    return min_p


@functools.lru_cache(None)
def _pre_rung_26_48(nb: int, mont5: float, success: float = 0.999, c_ntt: float = 42.75) -> float:
    b1, b2, wheel = 8192, 819200, 2310
    l2_max, g_max = _tree_branch_caps(nb)
    L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
    mul = mont5 * (l2_max / 25.0)
    G_est = ceil(b2 / wheel) + 1
    m_hi = G_est * wheel + wheel // 2
    p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + 4.0 / (2.0 ** 13.0)))
    min_p = _pre_rung_26_48_min_p_base() * (1.0 - p_coinc)
    curves = ceil(log1p(-success) / log1p(-min_p))
    pi_b1 = 1.26 * b1 / log(b1) + 2.0 * sqrt(b1)
    s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
    s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
    J = _PHI_HALF[wheel]
    s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J * G_est)
    per_std = (s2_ops + 64.0 + 1.1 * J * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * ceil(log2(max(2, J))) * omega_max) * g_max + max(1, omega_max // 2) * s23
    return curves * min(per_std, s1_c + _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt))


@functools.lru_cache(None)
def _ecm_instr_core(fbits_tune: float, nb: int, mont5: float = 262.0, success: float = 0.999, c_ntt: float = 42.75) -> float:
    l2_max, g_max = _tree_branch_caps(nb)
    L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
    mul_nb, mul = mont5 * ((L_full * L_full) / 25.0), mont5 * (l2_max / 25.0)
    pp_budget = 2 * omega_max * (2.0 ** 26) + (2.0 * 110 * (nb + omega_max) + (8.0 / 3.0) * omega_max * nb) * mul_nb
    k_ch = ceil(9.7e7 / max(1, nb))
    pre_ir = (2.0 * k_ch + 46.0 * omega_max) * mul + (ceil(k_ch / 64.0) + 46.0 * omega_max) * g_max
    if fbits_tune <= 26.0:
        return pre_ir + pp_budget
    if fbits_tune > 48.0:
        pre_ir += _pre_rung_26_48(nb, mont5, success, c_ntt)
        r_lo = 48.0
    else:
        r_lo = 26.0
    n_comp, b2_cap, hasse, l1ms = max(1, omega_max // 2), int(2.0 ** (r_lo - _LOG2_12)), 4.0 / (2.0 ** (0.5 * r_lo)), log1p(-success)
    best_cost, b1_tgt = float("inf"), 2.0 ** (0.155 * fbits_tune + 5.5)
    for b1 in sorted(_B1_FINE, key=lambda b: abs(log2(b / b1_tgt)))[:10]:
        p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + hasse))
        if p_coinc >= 1.0:
            continue
        proj_ok, pi_b1 = 1.0 - 1.0 / b1, (1.26 * b1 / log(b1) if b1 >= 17 else 7.0) + 2.0 * sqrt(b1)
        s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
        if s1_c >= best_cost:
            continue
        u_b = (fbits_tune - _LOG2_12) / log2(b1)
        tilt = _rho_hi(max(u_b - 2.0, 1.0)) / max(_rho_lo(u_b), 1e-300)
        pc = max(0.0, 1.0 - tilt * 2.0 / (sqrt(b1) * log(sqrt(b1))))
        if pc <= 0.0:
            continue
        s1_lo, b2_mx = _semismooth_lo_ecm(fbits_tune, b1, b1), min(b1 * 3000, b2_cap)
        if b2_mx <= b1:
            continue
        p1_hi = max(0.0, _semismooth_lo_ecm(fbits_tune, b1, b2_mx) - s1_lo) * pc * proj_ok * (1.0 - p_coinc)
        if p1_hi <= 1e-12 or ceil(l1ms / log1p(-p1_hi)) * s1_c >= best_cost:
            continue
        for ratio in _NTT3_RATIOS:
            if ratio <= 1:
                continue
            b2 = b1 * ratio
            if b2 > b2_cap:
                continue
            p1 = max(0.0, (_semismooth_lo_ecm(fbits_tune, b1, b2) - s1_lo) * pc) * proj_ok * (1.0 - p_coinc)
            if p1 <= 1e-12:
                continue
            curves = ceil(l1ms / log1p(-p1))
            if curves * s1_c >= best_cost:
                continue
            for wheel in reversed(_WHEELS):
                if wheel > b1:
                    continue
                G_est = ceil(b2 / wheel) + 1
                m_hi = G_est * wheel + wheel // 2
                if m_hi >= b1 * b1:
                    continue
                J_w = _PHI_HALF[wheel]
                fb_min = n_comp * ((11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi))
                if curves * (s1_c + 6.0 * (wheel // 2 + G_est) * mul + fb_min) >= best_cost:
                    continue
                if curves * (s1_c + 1.1 * J_w * G_est * mul + fb_min) < best_cost:
                    s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J_w * G_est)
                    per_std = (s2_ops + 64.0 + 1.1 * J_w * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * ceil(log2(max(2, J_w))) * omega_max) * g_max + fb_min
                    if curves * per_std < best_cost:
                        best_cost = curves * per_std
                if G_est >= 4:
                    d_w = min(J_w, G_est)
                    nb_w = ceil(max(J_w, G_est) / float(d_w))
                    lb_ntt = s1_c + (6.0 * (wheel // 2 + G_est) + 3.0 * (J_w + G_est) + 2.3 * nb_w * d_w) * mul + (nb_w + 2.0) * g_max + fb_min
                    if curves * lb_ntt < best_cost:
                        s2_ntt = _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt)
                        if curves * (s1_c + s2_ntt) < best_cost:
                            best_cost = curves * (s1_c + s2_ntt)
    return best_cost + pp_budget + pre_ir


def _ecm_instr(fbits: float, nbits: float, mont5: float = 262.0, c_ntt: float = 42.75) -> float:
    return _ecm_instr_core(round(ceil(fbits / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nbits)) + 63) // 64) * 64, mont5, 0.999, c_ntt)


def _omit_tail_weights(omitted_law: dict, side: str, m_s_hi: int, slack: float):
    """Precompute (xg, v/b0) omitted-tail weights once per (side, m_s_hi)."""
    s = int(floor((slack - 1.0 - m_s_hi / 128.0) * 4))
    assert 300 <= s <= 640 and m_s_hi < 2560
    b0, fine, blk, _ = omitted_law[side]
    fg: dict[int, float] = {}
    for idx in range(s - 300, len(fine)):
        v = fine[idx]
        if v:
            xg = 64 * (-(-(301 + idx) // 256))
            fg[xg] = fg.get(xg, 0.0) + v
    for b_idx, v in enumerate(blk, 2):
        if v:
            xg = 64 * b_idx
            fg[xg] = fg.get(xg, 0.0) + v
    inv_b0 = 1.0 / b0
    return tuple((xg, v * inv_b0) for xg, v in fg.items())


@functools.lru_cache(None)
def _omit_ub_from_wts(wts, m_prob_lo: int, n: float, iA: int, kA: int, kB: int, alpha: float, lx: float) -> float:
    iA24 = min(24, int(ceil(iA * 24.0 / MESH_N))) if iA > 0 else 0
    return sum(w * (_ss_upper2_ord(((m_prob_lo - xg) // 8) * 8, lx, n, iA24, kA, kB, 24, alpha) if m_prob_lo - xg >= 8 else 1.0) for xg, w in wts)


def _ss_thinned_lb(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float, r_th: tuple[float, ...], dm: float, cache: dict) -> float:
    """Inward lower bound on interior node split smoothness probability."""
    key = (m_i, n, iA, kA, kB, alpha)
    if (v := cache.get(key)) is not None:
        return v
    ntab, inv_dm = len(r_th), 1.0 / dm
    if n <= base or (kA + kB == 0):
        rem = m_i + alpha
        kk = 0 if rem <= 0.0 else ceil(rem * inv_dm)
        cache[key] = ans = r_th[kk] if kk < ntab else 0.0
        return ans
    rows, h = _window_rows(n, base, iA, mesh, kA)
    tot, h_dm = 0.0, h * inv_dm
    for jA in range(kA + 1):
        for jB in ((0, 1) if kB else (0,)):
            row = rows[(jA, jB)]
            if not row:
                continue
            j = jA + jB
            ifeas = min(len(row) - 1, int(floor((m_i - j * h - j * base) / h))) if h > 0 else len(row) - 1
            if ifeas < 0:
                continue
            r0 = (m_i - j * base + alpha) * inv_dm
            if r0 - ifeas * h_dm >= ntab:
                continue
            if r0 < ntab and r0 - ifeas * h_dm > 0.0:
                tot += _SUMPROD(row[: ifeas + 1], map(r_th.__getitem__, map(ceil, itertools.islice(itertools.count(r0, -h_dm), ifeas + 1))))
            else:
                arr = [r_th[0] if (rem := r0 - idx * h_dm) <= 0.0 else (r_th[kk] if (kk := ceil(rem)) < ntab else 0.0) for idx in range(ifeas + 1)]
                tot += _SUMPROD(row[: ifeas + 1], arr)
    cache[key] = tot
    return tot


def _gmax_outward(b_starts: list[float], pa: list[float], lim: float) -> float:
    """Deterministic worst-case prefix maximum over all child prime bins [b0, b1] overlapping [LX, lim] (b0 < lim)."""
    for idx in range(len(pa) - 1, -1, -1):
        if b_starts[idx] < lim - 1e-9:
            return pa[idx]
    return 0.0


def _mesh_outward_ws(LX: float, n1: float, mb: int, bins: list[tuple[float, float]], wn: list[float], sn: list[float]):
    h = (n1 - LX) / float(mb)
    w_out, s_out = [], []
    for i in range(mb):
        lo, hi = LX + i * h, LX + (i + 1) * h
        ov = [j for j, (b0, b1) in enumerate(bins) if b1 > lo + 1e-9 and b0 < hi - 1e-9]
        if not ov:
            ov = [len(bins) - 1]
        w_out.append(max(wn[j] for j in ov))
        s_out.append(max(sn[j] for j in ov))
    return w_out, s_out


def _build_root_semiring_polys(
    base: float,
    nB: float,
    iA: int,
    kA: int,
    mesh: int,
    gates_idx_tau: list[tuple[int, float]],
    w_bin_arr: list[float],
    s_bin_arr: list[float],
):
    """Build inward denominator fin_lo and outward numerator fin_hi root polynomials
    over the independent root-split product measure (zero sibling-subtree independence premise;
    interior subtrees bounded by deterministic unconditional interval maxima).
    """
    na = math.nextafter
    base_fr, nB_fr = Fr(str(base)), Fr(str(nB))
    h_fr = (nB_fr - base_fr) / Fr(mesh)
    h = float(h_fr)
    M_lo = [na(log1p(h / (base + i * h)), 0.0) for i in range(mesh)]
    M_hi = [na(log1p(h / (base + i * h)), math.inf) for i in range(mesh)]
    gs = sorted(gates_idx_tau, key=lambda t: t[0])
    G = len(gs)
    ks = [g[0] for g in gs] + [iA]
    taus_fr = [Fr(str(g[1])) for g in gs]
    assert ks[0] == 0
    _lim_lo = lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr - c) + 1)
    _lim_hi = lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr) + 1)

    def _add_p(d, k, vec, off: int = 0):
        if not vec:
            return
        lv = len(vec)
        end = off + lv
        cur = d.get(k)
        if cur is None:
            d[k] = ([0.0] * off + list(vec)) if off else list(vec)
        else:
            if len(cur) < end:
                cur.extend([0.0] * (end - len(cur)))
            cur[off:end] = map(_OP.add, cur[off:end], vec)

    def _add_s(d, k, tup):
        p, w, s = tup
        if not p:
            return
        cur = d.get(k)
        if cur is None:
            d[k] = [list(p), list(w), list(s)]
        else:
            for j, arr in enumerate((p, w, s)):
                la = len(arr)
                if la:
                    ca = cur[j]
                    if len(ca) < la:
                        ca.extend([0.0] * (la - len(ca)))
                    ca[:la] = map(_OP.add, ca[:la], arr)

    def _add_s_off(d, k, op: int, p, ow: int, w, os_: int, s):
        if not p:
            return
        cur = d.get(k)
        if cur is None:
            d[k] = [
                ([0.0] * op + list(p)) if op else list(p),
                (([0.0] * ow + list(w)) if ow else list(w)) if w else [],
                (([0.0] * os_ + list(s)) if os_ else list(s)) if s else [],
            ]
        else:
            for j, (oo, arr) in enumerate(((op, p), (ow, w), (os_, s))):
                la = len(arr)
                if la:
                    end = oo + la
                    ca = cur[j]
                    if len(ca) < end:
                        ca.extend([0.0] * (end - len(ca)))
                    ca[oo:end] = map(_OP.add, ca[oo:end], arr)

    def _pows_pk(seg, max_d: int, up: bool, lim_max: int):
        pseg = _pk_k(seg, up)
        out = [None, pseg]
        if pseg is None:
            return [None] * (max_d + 1)
        prev_pk = pseg
        for d in range(2, max_d + 1):
            nxt_p = _pm_k(prev_pk, pseg, 0, lim_max, False, up)
            if not nxt_p:
                break
            prev_pk = _pk_k(list(map(_OP.mul, nxt_p, itertools.repeat(1.0 / float(d)))), up)
            out.append(prev_pk)
            if prev_pk is None:
                break
        if len(out) < max_d + 1:
            out.extend([None] * (max_d + 1 - len(out)))
        return out

    lim_Bl = _lim_lo(taus_fr[-1], 1)
    st_lo = {(0, 0): [1.0]}
    wBl = [M_lo[i] if i >= iA else 0.0 for i in range(min(mesh, lim_Bl))]
    if any(wBl):
        st_lo[(1, 1)] = wBl
    for g in range(G, 1, -1):
        lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
        lim_g = _lim_lo(tfr, 1)
        ppk = _pows_pk(M_lo[lo_i:hi_i], min(kA + 1, max(1, int(tfr // base_fr))), False, max(1, lim_g))
        nxt = {}
        for (c_hi, jB), poly_hi in st_lo.items():
            lim0 = _lim_lo(tfr, c_hi)
            if lim0 > 0 and any(poly_hi[:lim0]):
                _add_p(nxt, (c_hi, jB), poly_hi[:lim0])
            lim1 = _lim_lo(tfr, c_hi + 1)
            if lim1 <= lo_i:
                continue
            pp0 = _pk_k(poly_hi[: lim1 - lo_i], False)
            if pp0 is None:
                continue
            i0_p = pp0[3]
            for c_add in range(1, kA + jB - c_hi + 1):
                lim = _lim_lo(tfr, c_hi + c_add)
                off = c_add * lo_i
                if i0_p + off >= lim or c_add >= len(ppk) or ppk[c_add] is None:
                    break
                lo_c, cur = _pm_k(pp0, ppk[c_add], off, lim, False, False, True)
                if cur:
                    _add_p(nxt, (c_hi + c_add, jB), cur, lo_c)
        st_lo = nxt
    lo_all, lo_j1 = {}, {}
    for (c, jB), vec in st_lo.items():
        if c <= kA:
            _add_p(lo_all, c, vec)
        if jB == 1:
            _add_p(lo_j1, c, vec)
    assert all(c <= kA for c in lo_all)
    lo_i, hi_i, tfr1 = ks[0], ks[1], taus_fr[0]
    lim_g1 = _lim_lo(tfr1, 1)
    ppk_l = _pows_pk(M_lo[lo_i:hi_i], kA, False, max(1, lim_g1))
    fin_lo = {}
    for c_hi, poly_hi in lo_all.items():
        lim0 = _lim_lo(tfr1, c_hi)
        if lim0 > 0 and any(poly_hi[:lim0]):
            _add_p(fin_lo, c_hi, poly_hi[:lim0])
        lim1 = _lim_lo(tfr1, c_hi + 1)
        if lim1 <= 0:
            continue
        pp0 = _pk_k(poly_hi[:lim1], False)
        if pp0 is None:
            continue
        i0_p = pp0[3]
        for c_add in range(1, kA - c_hi + 1):
            lim = _lim_lo(tfr1, c_hi + c_add)
            if i0_p >= lim or c_add >= len(ppk_l) or ppk_l[c_add] is None:
                break
            lo_c, cur = _pm_k(pp0, ppk_l[c_add], 0, lim, False, False, True)
            if cur:
                _add_p(fin_lo, c_hi + c_add, cur, lo_c)
    lim_tl = _lim_lo(tfr1, kA + 1)
    if lim_tl > 0:
        for c_hi, poly_hi in lo_j1.items():
            nd = kA + 1 - c_hi
            if nd == 0:
                _add_p(fin_lo, kA + 1, poly_hi[:lim_tl])
            elif 0 < nd < len(ppk_l) and ppk_l[nd] is not None:
                _add_p(fin_lo, kA + 1, _pm_k(_pk_k(poly_hi[:lim_tl], False), ppk_l[nd], 0, lim_tl, False, False))

    lim_Bh = _lim_hi(taus_fr[-1], 1)
    st_hi = {(0, 0): [[1.0], [0.0], [0.0]]}
    b_end = min(mesh, lim_Bh)
    if b_end > iA:
        pBh = [M_hi[i] if i >= iA else 0.0 for i in range(b_end)]
        if any(pBh):
            st_hi[(1, 1)] = [pBh, [pBh[i] * w_bin_arr[i] for i in range(b_end)], [pBh[i] * s_bin_arr[i] for i in range(b_end)]]
    for g in range(G, 1, -1):
        lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
        bp = M_hi[lo_i:hi_i]
        lim_g = _lim_hi(tfr, 1)
        ppk = _pows_pk(bp, min(kA + 1, max(1, int(tfr // base_fr))), True, max(1, lim_g))
        pbw = _pk_k([bp[k] * w_bin_arr[lo_i + k] for k in range(len(bp))], True)
        pbs = _pk_k([bp[k] * s_bin_arr[lo_i + k] for k in range(len(bp))], True)
        nxt = {}
        for (c_hi, jB), (p0, w0, s0) in st_hi.items():
            lim0 = _lim_hi(tfr, c_hi)
            if lim0 > 0 and any(p0[:lim0]):
                _add_s(nxt, (c_hi, jB), (p0[:lim0], w0[:lim0], s0[:lim0]))
            lim1 = _lim_hi(tfr, c_hi + 1)
            if lim1 <= lo_i:
                continue
            sl1 = lim1 - lo_i
            pp0 = _pk_k(p0[:sl1], True)
            if pp0 is None:
                continue
            pw0, ps0, i0_p = _pk_k(w0[:sl1], True), _pk_k(s0[:sl1], True), pp0[3]
            for c_add in range(1, kA + jB - c_hi + 1):
                lim = _lim_hi(tfr, c_hi + c_add)
                off = c_add * lo_i
                if i0_p + off >= lim or c_add >= len(ppk) or ppk[c_add] is None:
                    break
                pkd = ppk[c_add]
                op_, cp = _pm_k(pp0, pkd, off, lim, False, True, True)
                if not cp:
                    break
                ow_, cw = _pm_k(pw0, pkd, off, lim, False, True, True) if pw0 is not None else (0, [])
                os_, cs = _pm_k(ps0, pkd, off, lim, False, True, True) if ps0 is not None else (0, [])
                _add_s_off(nxt, (c_hi + c_add, jB), op_, cp, ow_, cw, os_, cs)
        for (c_out, jB), cur_t in list(nxt.items()):
            prev_t = nxt.get((c_out - 1, jB))
            if prev_t is not None:
                lim_c = _lim_hi(tfr, c_out)
                if lim_c <= lo_i:
                    continue
                pp = _pk_k(prev_t[0][: lim_c - lo_i], True)
                odw, dw = _pm_k(pp, pbw, lo_i, lim_c, False, True, True)
                ods, ds = _pm_k(pp, pbs, lo_i, lim_c, False, True, True)
                if dw:
                    end = odw + len(dw)
                    if len(cur_t[1]) < end:
                        cur_t[1].extend([0.0] * (end - len(cur_t[1])))
                    cur_t[1][odw:end] = map(_OP.add, cur_t[1][odw:end], dw)
                if ds:
                    end = ods + len(ds)
                    if len(cur_t[2]) < end:
                        cur_t[2].extend([0.0] * (end - len(cur_t[2])))
                    cur_t[2][ods:end] = map(_OP.add, cur_t[2][ods:end], ds)
        st_hi = nxt

    hi_all, hi_j1 = {}, {}
    for (c, jB), tup in st_hi.items():
        if c <= kA:
            _add_s(hi_all, c, tup)
        if jB == 1:
            _add_s(hi_j1, c, tup)
    assert all(c <= kA for c in hi_all)
    lo_i, hi_i = ks[0], ks[1]
    bp = M_hi[lo_i:hi_i]
    lim_g1 = _lim_hi(tfr1, 1)
    ppk_h = _pows_pk(bp, kA, True, max(1, lim_g1))
    pbw = _pk_k([bp[k] * w_bin_arr[lo_i + k] for k in range(len(bp))], True)
    pbs = _pk_k([bp[k] * s_bin_arr[lo_i + k] for k in range(len(bp))], True)
    fin_hi = {}
    for c_hi, (p0, w0, s0) in hi_all.items():
        lim0 = _lim_hi(tfr1, c_hi)
        if lim0 > 0 and any(p0[:lim0]):
            _add_s(fin_hi, c_hi, (p0[:lim0], w0[:lim0], s0[:lim0]))
        lim1 = _lim_hi(tfr1, c_hi + 1)
        if lim1 <= 0:
            continue
        pp0 = _pk_k(p0[:lim1], True)
        if pp0 is None:
            continue
        pw0, ps0, i0_p = _pk_k(w0[:lim1], True), _pk_k(s0[:lim1], True), pp0[3]
        for c_add in range(1, kA - c_hi + 1):
            lim = _lim_hi(tfr1, c_hi + c_add)
            if i0_p >= lim or c_add >= len(ppk_h) or ppk_h[c_add] is None:
                break
            pkd = ppk_h[c_add]
            op_, cp = _pm_k(pp0, pkd, 0, lim, False, True, True)
            if not cp:
                break
            ow_, cw = _pm_k(pw0, pkd, 0, lim, False, True, True) if pw0 is not None else (0, [])
            os_, cs = _pm_k(ps0, pkd, 0, lim, False, True, True) if ps0 is not None else (0, [])
            _add_s_off(fin_hi, c_hi + c_add, op_, cp, ow_, cw, os_, cs)
    for c_out in range(1, kA + 1):
        cur_t, prev_t = fin_hi.get(c_out), fin_hi.get(c_out - 1)
        if cur_t is not None and prev_t is not None:
            lim_c = _lim_hi(tfr1, c_out)
            if lim_c <= lo_i:
                continue
            pp = _pk_k(prev_t[0][: lim_c - lo_i], True)
            dw = _pm_k(pp, pbw, lo_i, lim_c, False, True)
            ds = _pm_k(pp, pbs, lo_i, lim_c, False, True)
            if dw:
                ld = len(dw)
                if len(cur_t[1]) < ld:
                    cur_t[1].extend([0.0] * (ld - len(cur_t[1])))
                cur_t[1][:ld] = map(_OP.add, cur_t[1][:ld], dw)
            if ds:
                ld = len(ds)
                if len(cur_t[2]) < ld:
                    cur_t[2].extend([0.0] * (ld - len(cur_t[2])))
                cur_t[2][:ld] = map(_OP.add, cur_t[2][:ld], ds)
    lim_th = _lim_hi(tfr1, kA + 1)
    if lim_th > 0:
        j1_kA_p = [0.0] * lim_th
        for c_hi, (p0, w0, s0) in hi_j1.items():
            nd = kA + 1 - c_hi
            if nd == 0:
                _add_s(fin_hi, kA + 1, (p0[:lim_th], w0[:lim_th], s0[:lim_th]))
            elif 0 < nd < len(ppk_h) and ppk_h[nd] is not None:
                pkn = ppk_h[nd]
                cp = _pm_k(_pk_k(p0[:lim_th], True), pkn, 0, lim_th, False, True)
                cw = _pm_k(_pk_k(w0[:lim_th], True), pkn, 0, lim_th, False, True) if any(w0) else []
                cs = _pm_k(_pk_k(s0[:lim_th], True), pkn, 0, lim_th, False, True) if any(s0) else []
                _add_s(fin_hi, kA + 1, (cp, cw, cs))
            ndp = kA - c_hi
            if ndp == 0:
                for i, x in enumerate(p0[:lim_th]):
                    j1_kA_p[i] += x
            elif 0 < ndp < len(ppk_h) and ppk_h[ndp] is not None:
                for i, x in enumerate(_pm_k(_pk_k(p0[:lim_th], True), ppk_h[ndp], 0, lim_th, False, True)):
                    j1_kA_p[i] += x
        if (kA + 1) in fin_hi and any(j1_kA_p):
            cur_t = fin_hi[kA + 1]
            pp = _pk_k(j1_kA_p, True)
            dw = _pm_k(pp, pbw, lo_i, lim_th, False, True)
            ds = _pm_k(pp, pbs, lo_i, lim_th, False, True)
            if dw:
                ld = len(dw)
                if len(cur_t[1]) < ld:
                    cur_t[1].extend([0.0] * (ld - len(cur_t[1])))
                cur_t[1][:ld] = map(_OP.add, cur_t[1][:ld], dw)
            if ds:
                ld = len(ds)
                if len(cur_t[2]) < ld:
                    cur_t[2].extend([0.0] * (ld - len(cur_t[2])))
                cur_t[2][:ld] = map(_OP.add, cur_t[2][:ld], ds)
    return fin_lo, fin_hi, h


def _eval_root_semiring_omh_cover(
    base: float,
    nB: float,
    iA: int,
    kA: int,
    mesh: int,
    gates_idx_tau: list[tuple[int, float]],
    w_bin_arr: list[float],
    s_bin_arr: list[float],
    r_pairs_omh: list[tuple[tuple[float, ...], tuple[float, ...]]],
    dm: float,
    alpha: float,
    bl_window: list[int],
) -> dict:
    """Evaluate 100% DETERMINISTIC POINTWISE WORST-CASE Outward-Certified Root-Only Expectation-Semiring
    across a contiguous retention cover [one_minus_h, ..., 1.0] and EVERY integer bitlength bl in the
    deterministic norm window [m_min, m_max]. ZERO empirical mean-3SE, ZERO distribution assumption on bl:
      P(acc | E_norm) >= min_{bl} P_lo(bl),
      E[W_sub | acc, E_norm] <= max_{bl} W_hi(bl) / P_lo(bl),
      E[S_sub | acc, E_norm] <= max_{bl} S_hi(bl) / P_lo(bl).
    """
    assert dm == 0.0625 and len(r_pairs_omh) >= 1 and len(bl_window) >= 1
    sp = _SUMPROD
    fin_lo, fin_hi, h = _build_root_semiring_polys(base, nB, iA, kA, mesh, gates_idx_tau, w_bin_arr, s_bin_arr)
    inv_dm = 16.0
    h_dm = h * inv_dm

    bl_sorted = sorted(set(int(bl) for bl in bl_window))
    m0_i, m1_i = bl_sorted[0], bl_sorted[-1]
    assert all(tg <= float(m0_i) for _, tg in gates_idx_tau)

    ntab = len(r_pairs_omh[0][0])
    PAD = 2048
    max_shift = 16 * (m1_i - m0_i)
    w_len = PAD + ntab - max_shift
    assert w_len > PAD

    W_lo = [0.0] * w_len
    lo_min, lo_max = w_len, 0
    for j, vec in fin_lo.items():
        r0_b = (m0_i - j * base + alpha) * inv_dm + 1e-12
        for i, val in enumerate(vec):
            if val:
                kk = PAD + ceil(r0_b - i * h_dm)
                assert 0 <= kk < w_len
                W_lo[kk] += val
                if kk < lo_min:
                    lo_min = kk
                if kk > lo_max:
                    lo_max = kk

    W_hp = [0.0] * w_len
    W_hw = [0.0] * w_len
    W_hs = [0.0] * w_len
    hi_min, hi_max = w_len, 0
    for j, (vp, vw, vs) in fin_hi.items():
        r0_b = (m0_i - j * (base + h) + alpha) * inv_dm - 1e-12
        lw, ls = len(vw), len(vs)
        for i, vp_i in enumerate(vp):
            vw_i = vw[i] if i < lw else 0.0
            vs_i = vs[i] if i < ls else 0.0
            if vp_i or vw_i or vs_i:
                kk = PAD + floor(r0_b - i * h_dm)
                assert 0 <= kk < w_len
                W_hp[kk] += vp_i
                W_hw[kk] += vw_i
                W_hs[kk] += vs_i
                if kk < hi_min:
                    hi_min = kk
                if kk > hi_max:
                    hi_max = kk

    assert lo_min <= lo_max and hi_min <= hi_max
    fin_lo.clear()
    fin_hi.clear()
    sl_lo = W_lo[lo_min : lo_max + 1]
    n_sl_lo = len(sl_lo)
    sl_hp = W_hp[hi_min : hi_max + 1]
    sl_hw = W_hw[hi_min : hi_max + 1]
    sl_hs = W_hs[hi_min : hi_max + 1]
    n_sl_hi = len(sl_hp)
    del W_lo, W_hp, W_hw, W_hs
    pad_ones = (1.0,) * PAD

    p_lo_min_0 = float("inf")
    p_hi_min_bl_max = p_hi_up_max = pr_sup = 0.0
    ew_raw_sup = -1.0
    es_raw_sup = -1.0
    w_src_e_lo = w_src_W_hi = s_src_e_lo = s_src_S_hi = 0.0
    w_argmax_bl = s_argmax_bl = m0_i

    for ri, (r_lo, r_hi) in enumerate(r_pairs_omh):
        assert len(r_lo) == ntab and len(r_hi) == ntab
        r_lo_p = pad_ones + r_lo
        r_hi_p = pad_ones + r_hi
        pl_min_ri = float("inf")
        for bl in bl_sorted:
            sh16 = 16 * (bl - m0_i)
            pl = sp(sl_lo, r_lo_p[lo_min + sh16 : lo_min + sh16 + n_sl_lo]) * (1.0 - 1e-11)
            r_h_sl = r_hi_p[hi_min + sh16 : hi_min + sh16 + n_sl_hi]
            ph = sp(sl_hp, r_h_sl) * (1.0 + 1e-11)
            wh = sp(sl_hw, r_h_sl) * (1.0 + 1e-11)
            sh_v = sp(sl_hs, r_h_sl) * (1.0 + 1e-11)
            assert 0.0 < pl <= ph
            if pl < pl_min_ri:
                pl_min_ri = pl
            if bl == m0_i and ph > p_hi_min_bl_max:
                p_hi_min_bl_max = ph
            if ph > p_hi_up_max:
                p_hi_up_max = ph
            pr_b = ph / pl
            if pr_b > pr_sup:
                pr_sup = pr_b
            ew_b = wh / pl
            if ew_b > ew_raw_sup:
                ew_raw_sup = ew_b
                w_src_e_lo = pl
                w_src_W_hi = wh
                w_argmax_bl = bl
            es_b = sh_v / pl
            if es_b > es_raw_sup:
                es_raw_sup = es_b
                s_src_e_lo = pl
                s_src_S_hi = sh_v
                s_argmax_bl = bl
        if ri == 0:
            p_lo_min_0 = pl_min_ri
        else:
            assert pl_min_ri >= p_lo_min_0 * (1.0 - 1e-12)

    return {
        "e_lo_0": p_lo_min_0,
        "e_lo_mean_0": p_lo_min_0,
        "p_hi_up_max": p_hi_up_max,
        "p_hi_min_bl_max": p_hi_min_bl_max,
        "pr_sup": pr_sup,
        "ew_raw_sup": ew_raw_sup,
        "es_raw_sup": es_raw_sup,
        "w_src_e_lo": w_src_e_lo,
        "w_src_W_hi": w_src_W_hi,
        "s_src_e_lo": s_src_e_lo,
        "s_src_S_hi": s_src_S_hi,
        "w_argmax_bl": w_argmax_bl,
        "s_argmax_bl": s_argmax_bl,
    }


def _audit_prod_semiring_disjoint() -> dict:
    """Direct R80 regression audit on a reachable (c_hi=kA+1, jB=1) instance vs exact multiset sum."""
    base, nB, mesh, iA, kA = 2.0, 6.0, 4, 3, 2
    h = 1.0
    W, S = [3.0, 5.0, 7.0, 11.0], [1.0, 2.0, 4.0, 8.0]
    M = [log1p(h / (base + i * h)) for i in range(mesh)]
    r_one = tuple([1.0] * 1600)
    sr = _eval_root_semiring_omh_cover(base, nB, iA, kA, mesh, [(0, 48.0), (2, 48.0)], W, S, [(r_one, r_one)], DM_VOLT, 0.0, [60])
    pe = we = se = bnd_pe = 0.0
    for c0 in range(kA + 1):
        for c1 in range(kA + 1 - c0):
            for c2 in range(kA + 1 - c0 - c1):
                for c3 in (0, 1):
                    t = (M[0] ** c0) * (M[1] ** c1) * (M[2] ** c2) * (M[3] ** c3) / float(math.factorial(c0) * math.factorial(c1) * math.factorial(c2))
                    pe += t
                    we += t * (c0 * W[0] + c1 * W[1] + c2 * W[2] + c3 * W[3])
                    se += t * (c0 * S[0] + c1 * S[1] + c2 * S[2] + c3 * S[3])
                    if c3 == 1 and (c0 + c1 + c2 + c3) == kA + 1:
                        bnd_pe += t
    bnd_sh = bnd_pe / pe
    elo_v, ph_v, wh_v, sh_v = sr["e_lo_0"], sr["p_hi_up_max"], sr["w_src_W_hi"], sr["s_src_S_hi"]
    assert bnd_sh > 0.01 and elo_v <= pe <= ph_v and we <= wh_v and se <= sh_v
    assert abs(ph_v - pe) / pe < 1e-6 and abs(elo_v - pe) / pe < 1e-6
    assert abs(wh_v - we) / we < 1e-6 and abs(sh_v - se) / se < 1e-6
    return {
        "ok": True,
        "prod_3gate_disjoint_audit_ok": True,
        "r80_c_hi_eq_kA_plus_1_no_double_count": True,
        "boundary_c_kA1_jB1_mass_share": round(bnd_sh, 6),
        "rel_err_p": round(abs(ph_v - pe) / pe, 10),
    }


def _det_boole_max_ws_for_gates(
    LX: float,
    n1: float,
    iA_b: int,
    kA: int,
    mb: int,
    g_idx_tau: list[tuple[int, float]],
    w_m: list[float],
    s_m: list[float],
) -> tuple[float, float, list[float], list[float], list[float]]:
    """Exact deterministic worst-case (max sum E[W_node], max sum S_node) over ANY prime multiset
    passing the 5-gate root ECM with <= kA primes in [LX, nA) and <= 1 prime in [nA, n1].
    Gives pointwise slot cap S_sub <= S_det (prob 1.0 for every accepted root) and root-pattern-uniform
    upper bound W_det on conditional expected subtree work E[W_sub | accepted root] under H1/H-EA/H-ECM:
    ZERO root-conditioning ratio, ZERO r_hi upper-tail smoothness premise for subtree work or slots."""
    h = (n1 - LX) / float(mb)
    gs = sorted(g_idx_tau, key=lambda t: t[0])
    ks = [g[0] for g in gs] + [iA_b, mb]
    taus = [g[1] for g in gs] + [gs[-1][1]]
    G = len(gs)
    band_lo_bits = [LX + ks[g] * h for g in range(G + 1)]
    band_max_w = [max(w_m[ks[g] : ks[g + 1]]) for g in range(G + 1)]
    band_max_s = [max(s_m[ks[g] : ks[g + 1]]) for g in range(G + 1)]
    best = [0.0, 0.0]

    def dfs(g_idx: int, c_rem_A: int, bits_above: float, cur_w: float, cur_s: float) -> None:
        if g_idx < 0:
            if cur_w > best[0]:
                best[0] = cur_w
            if cur_s > best[1]:
                best[1] = cur_s
            return
        if g_idx == G:
            dfs(g_idx - 1, c_rem_A, 0.0, 0.0, 0.0)
            if band_lo_bits[G] <= taus[G - 1] + 1e-9:
                dfs(g_idx - 1, c_rem_A, band_lo_bits[G], band_max_w[G], band_max_s[G])
            return
        rem_b = taus[g_idx] - bits_above
        if rem_b < -1e-9:
            return
        max_c = min(c_rem_A, int(floor((rem_b + 1e-9) / band_lo_bits[g_idx])))
        for c in range(max_c + 1):
            dfs(
                g_idx - 1,
                c_rem_A - c,
                bits_above + c * band_lo_bits[g_idx],
                cur_w + c * band_max_w[g_idx],
                cur_s + c * band_max_s[g_idx],
            )

    dfs(G, kA, 0.0, 0.0, 0.0)
    return best[0], best[1], band_lo_bits, band_max_w, band_max_s


def evaluate_stage4_point_live(
    sc: dict,
    st: dict,
    vals_2048: list[int],
    lll_ir: int,
    p_node_fail: float = 0.0015,
    ba_val: float = 4.0,
    boot_alpha_ovr: float | None = None,
    p1_empty_ovr: float | None = None,
) -> dict:
    """Live 144-node Unconditional Window-Max Two-Tier Descent DP (Try-1 raw L_q + K=14 i.i.d.
    same-side composite L_{q*p_rand} fallback with p in [2^17, 2^18], unconditional 1 - 1e-8 ECM,
    and 100% Deterministic Pointwise Hard Root Cap KNAP-5G) over Zero-BKZ 48D L_24 VL-022 S=32.
    """
    LX, Bf, Bg = float(sc["LX"]), float(sc["Bf"]), float(sc["Bg"])
    Nf_eff, Ng_eff = float(sc["Nf_eff"]), float(sc["Ng_eff"])
    one_minus_h, l2_rels = float(sc["one_minus_h"]), float(sc["l2_rels"])
    leaf_ir = float(sc.get("leaf_ir", 6.35))
    swar_ir = float(sc.get("swar_ir", 0.18164))
    MONT5 = float(sc.get("mont5", 262.0))
    C_NTT = float(sc.get("c_ntt", 42.75))
    sched, bspec = sc["sched"], sc["boot_spec"]

    cells = {int(k): int(v) for k, v in st["cells_16d"].items()}
    tw = st["tower"]
    LOG2U8, AF, AG = float(tw["log2_U8"]), float(tw["alpha_f"]), float(tw["alpha_g"])
    QBINS = [tuple(x) for x in st["ball_norm_pool"]["QBINS"]]
    QBINS_LO = [tuple(x) for x in st["ball_norm_pool"]["QBINS_LO"]]
    QBINS_SUB = [tuple(x) for x in st["ball_norm_pool"]["QBINS_SUB"]]
    omitted_law = st["omitted_law"]
    CF = float(omitted_law["counted_fraction"])
    UDUP_NODE = float(st["unit_orbit_udup"]["udup_node_charged"])
    E_LO, E_HI = float(st["unit_orbit_udup"]["e16_count_lo"]), float(st["unit_orbit_udup"]["e16_count_hi"])
    cfmax, cgmax = max(b[1] for b in QBINS), max(b[2] for b in QBINS)
    cflo, cglo = min(x[0] for x in QBINS_LO), min(x[1] for x in QBINS_LO)
    PAIR_SETUP, LLL_NODE = _bareiss_node_costs_live()
    SLACK = 96.0
    NORMS, TDIV, PRIME, IDEAL = float(1 << 20), float(1 << 20), float(1 << 23), float(1 << 27)

    # Contiguous 1D retention cover omh_grid over [one_minus_h, ..., 1.0] (dm = 0.0625 <= 0.10, zero upper-bound premise on 1 - h)
    raw_omh_grid = bspec.get("omh_grid")
    if raw_omh_grid is not None:
        omh_grid = tuple(float(x) for x in raw_omh_grid)
    else:
        pts_om = [one_minus_h]
        cur_om = one_minus_h
        while cur_om * 1.62 < 0.35:
            cur_om = round(cur_om * 1.62, 6)
            pts_om.append(cur_om)
        if pts_om[-1] < 0.35:
            pts_om.append(0.35)
        pts_om.append(1.0)
        omh_grid = tuple(pts_om)
    assert len(omh_grid) >= 2 and abs(omh_grid[0] - one_minus_h) < 1e-12 and omh_grid[-1] == 1.0
    assert all(omh_grid[i] < omh_grid[i + 1] for i in range(len(omh_grid) - 1))

    omh_tabs = [
        _build_and_certify_rho_th_pair(
            Bf,
            LX,
            Nf_eff / Bf,
            l2_rels,
            om,
            dm=DM_VOLT,
            max_m=2480.0,
            need_hi=(i > 0),
            one_minus_h_hi=om,
            need_lo=(i + 1 < len(omh_grid)),
        )
        for i, om in enumerate(omh_grid)
    ]
    r_pairs_omh = [(omh_tabs[i][0], omh_tabs[i + 1][1]) for i in range(len(omh_grid) - 1)]
    rth_f_lo, dm, th_f_lx = omh_tabs[0][0], omh_tabs[0][2], omh_tabs[0][3]
    rth_g_lo, _, dm_g, th_g_lx, _ = _build_and_certify_rho_th_pair(
        Bg, LX, Ng_eff / Bg, l2_rels, one_minus_h, dm=DM_VOLT, max_m=1500.0, need_hi=False, one_minus_h_hi=1.0
    )
    assert dm == DM_VOLT <= 0.10 and dm_g == DM_VOLT <= 0.10

    # Verify 100% 2-core retention of the randomizer prime band [2^(bp-1), 2^bp] even at 1-h = 0.02
    bp_bits = int(sc.get("bp_bits", 18))
    assert bp_bits == 18
    _, _, _, th_f_bp, _ = _build_and_certify_rho_th_pair(Bf, float(bp_bits), Nf_eff / Bf, l2_rels, one_minus_h, dm=DM_VOLT, max_m=120.0, need_hi=False, one_minus_h_hi=1.0)
    _, _, _, th_g_bp, _ = _build_and_certify_rho_th_pair(Bg, float(bp_bits), Ng_eff / Bg, l2_rels, one_minus_h, dm=DM_VOLT, max_m=120.0, need_hi=False, one_minus_h_hi=1.0)
    assert th_f_bp >= 1.0 - 1e-12 and th_g_bp >= 1.0 - 1e-12

    ecm_succ = float(sc.get("ecm_succ", 1.0 - 1e-8))
    eps_ecm = 1.0 - ecm_succ
    assert 0.0 < eps_ecm <= 1e-8 + 1e-15
    p1_empty = float(sc.get("p1_empty", 0.10)) if p1_empty_ovr is None else float(p1_empty_ovr)
    q_cap = float(sc.get("q_cap", 0.50))
    K_fb = int(sc.get("K_fb", 14))
    surv_cap_mult = float(sc.get("surv_cap_mult", 4.0))
    p_bad = float(p_node_fail)
    CRT_SAMPLE_IR = float(sc.get("crt_sample_ir", 1 << 20))
    assert K_fb >= 12 and abs(q_cap - 0.50) < 1e-12 and 0.0 < p1_empty < 0.50 and surv_cap_mult >= 4.0

    _ecm_int = lambda fb, nb: _ecm_instr_core(round(ceil(fb / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nb)) + 63) // 64) * 64, MONT5, ecm_succ, C_NTT)

    bins, x = [], LX
    while x < 245.0 - 1e-9:
        nxt = min(245.0, round(x + 2.5, 4))
        bins.append((x, nxt))
        x = nxt
    assert len(sched) == 2 * len(bins) == 144

    b_starts = [b[0] for b in bins]
    wn_f, sn_f = [], []
    wp_f, wp_g, sp_f, sp_g = [], [], [], []
    pairs_m = 2.0 * (2.0 ** _log2li_upper(LX))
    n1_chk = float(bspec["n1"])
    min_mu, min_mu_fb, max_R1, max_Rfb, max_ram, max_em, M_fb_max, idx = float("inf"), float("inf"), 0, 0, 0.0, 0.0, 0.0, 0
    n_sub_q = float(len(QBINS_SUB))
    cf_c: dict = {}
    cg_c: dict = {}
    _om_wc: dict[tuple[str, int], tuple] = {}

    def _eval_ball(b0: float, b1: float, side: str, nv: float, iA: int, kA_n: int, kB_n: int, R_v: int, bp_add: float):
        nA = LX + iA * (nv - LX) / MESH_N if nv > LX else LX
        T0 = kA_n * nA + kB_n * nv
        T, C_R = T0 + SLACK, cells[R_v]
        S = log2(C_R)
        bp_lo = max(0.0, bp_add - 1.0) if bp_add > 0.0 else 0.0
        c_hi, c_lo = (b1 + bp_add + S) / 16.0, (b0 + bp_lo + S) / 16.0
        sf_h = (b0 + bp_lo) if side == "f" else 0.0
        sg_h = (b0 + bp_lo) if side == "g" else 0.0
        sf_l = (b1 + bp_add) if side == "f" else 0.0
        sg_l = (b1 + bp_add) if side == "g" else 0.0
        nf_mx, ng_mx = 72.0 * c_hi + cfmax - sf_h, 24.0 * c_hi + LOG2U8 + cgmax - sg_h
        n_facs = (nf_mx + ng_mx) / 16.0 + 2.0 * (kA_n + kB_n)
        ecm_miss = n_facs * eps_ecm

        pr6 = sum(
            w
            * _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA_n, kB_n, MESH_N, AF, rth_f_lo, dm, cf_c)
            * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA_n, kB_n, MESH_N, AG, rth_g_lo, dm_g, cg_c)
            for w, cf, cg in QBINS
        )
        pri = sum(
            _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA_n, kB_n, MESH_N, AF, rth_f_lo, dm, cf_c)
            * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA_n, kB_n, MESH_N, AG, rth_g_lo, dm_g, cg_c)
            for cf, cg in QBINS_SUB
        ) / n_sub_q
        pr = min(pri, 4.0 * pr6)

        nf_fl, ng_fl = 72.0 * c_lo + cflo - sf_l, 24.0 * c_lo + LOG2U8 + cglo - sg_l
        iA24 = min(24, int(ceil(iA * 24.0 / MESH_N))) if iA > 0 else 0
        pr_hi_ub = _ss_upper2_ord(max(2, (int(floor(nf_fl)) // 8) * 8), LX, nv, iA24, kA_n, kB_n, 24, AF) * _ss_upper2_ord(
            max(2, (int(floor(ng_fl)) // 8) * 8), LX, nv, iA24, kA_n, kB_n, 24, AG
        )
        assert pr_hi_ub >= pr

        psf0, psg0 = _surv_upper(nf_fl, LX, T0), _surv_upper(ng_fl, LX, T0)
        psfT, psgT = _surv_upper(nf_fl, LX, T), _surv_upper(ng_fl, LX, T)
        sv0, sv = psf0 * psg0, psfT * psgT
        sv_norms = _smooth_part_upper(nf_fl - T, LX) * _smooth_part_upper(ng_fl - T, LX)
        ef1, eg1 = _ecm_int(LX, nf_mx), _ecm_int(LX, ng_mx)
        e_s2 = 0.0 if (kA_n + kB_n == 0) else (2.0 * _ecm_int(nA, T0) + max(2, 2 * (kA_n + kB_n)) * PRIME + max(1, 2 * (kA_n + kB_n)) * IDEAL)
        # Enforced deterministic per-ball hard caps (probability 1.0 pointwise work ceiling):
        #   N_pts   <= ceil(C_R * E_HI) = C_hi
        #   N_norms <= ceil(C_cap * C_hi * (sv_norms + pr_hi_ub))
        #   N_s1a   <= ceil(C_cap * C_hi * (sv + pr_hi_ub))
        #   N_s1b   <= ceil(C_cap * C_hi * (psf_other + pr_hi_ub))
        #   N_s2    <= ceil(C_cap * C_hi * (sv0 + pr_hi_ub))
        # Any ball reaching a cap stops evaluating remaining candidates and returns usable relations
        # found within budget (defined as M_cap(L, F_state); truncation into empty is inside H5-W/H5-B).
        C_hi = float(ceil(C_R * E_HI))
        c_s1 = (surv_cap_mult * C_hi * (sv_norms + pr_hi_ub) + 1.0) * NORMS + min(
            (surv_cap_mult * C_hi * (sv + pr_hi_ub) + 1.0) * (TDIV + eg1) + (surv_cap_mult * C_hi * (psfT * psg0 + pr_hi_ub) + 1.0) * ef1,
            (surv_cap_mult * C_hi * (sv + pr_hi_ub) + 1.0) * (TDIV + ef1) + (surv_cap_mult * C_hi * (psf0 * psgT + pr_hi_ub) + 1.0) * eg1,
        )
        c_s2 = (surv_cap_mult * C_hi * (sv0 + pr_hi_ub) + 1.0) * e_s2
        cell_ir, _, ram_l2 = desc_sieve_cell_ir(R_v, LX, C_R, leaf_ir, swar_ir)
        extra_crt = CRT_SAMPLE_IR if bp_add > 0.0 else 0.0
        own_sieve = LLL_NODE + extra_crt + C_hi * cell_ir + pairs_m * PAIR_SETUP + c_s1 + c_s2
        own_direct = LLL_NODE + extra_crt + C_hi * (8.0 + NORMS + TDIV + ef1 + eg1) + c_s2
        if own_direct < own_sieve:
            own_ir, loss_abs, ram_u = own_direct, 0.0, 0.0
        else:
            own_ir, ram_u = own_sieve, ram_l2
            nf_c, ng_c = ceil(nf_mx), ceil(ng_mx)
            wf_om = _om_wc.get(("f", nf_c))
            if wf_om is None:
                wf_om = _omit_tail_weights(omitted_law, "f", nf_c, SLACK)
                _om_wc[("f", nf_c)] = wf_om
            wg_om = _om_wc.get(("g", ng_c))
            if wg_om is None:
                wg_om = _omit_tail_weights(omitted_law, "g", ng_c, SLACK)
                _om_wc[("g", ng_c)] = wg_om
            mf_lo_l = [max(2, (int(floor(72.0 * c_lo + cf - sf_l)) // 8) * 8) for cf, _ in QBINS_SUB]
            mg_lo_l = [max(2, (int(floor(24.0 * c_lo + LOG2U8 + cg - sg_l)) // 8) * 8) for _, cg in QBINS_SUB]
            pf_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA_n, kB_n, 24, AF) for m in set(mf_lo_l)}
            pg_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA_n, kB_n, 24, AG) for m in set(mg_lo_l)}
            of_m = {m: _omit_ub_from_wts(wf_om, m, nv, iA, kA_n, kB_n, AF, LX) for m in set(mf_lo_l)}
            og_m = {m: _omit_ub_from_wts(wg_om, m, nv, iA, kA_n, kB_n, AG, LX) for m in set(mg_lo_l)}
            loss_abs = sum(of_m[mf] * pg_m[mg] + pf_m[mf] * og_m[mg] for mf, mg in zip(mf_lo_l, mg_lo_l)) / n_sub_q

        p_eff = max(0.0, pr - loss_abs)
        # Pure mathematical modeled relation mean (ZERO det mean-discounting; ECM miss bounded separately!)
        mu_math = C_R * E_LO * p_eff * UDUP_NODE * CF
        return own_ir / UNIT, mu_math, ram_u, ecm_miss

    for b0, b1 in bins:
        for si, side in enumerate(("f", "g")):
            row_s = sched[idx]
            idx += 1
            assert len(row_s) == 6, "Two-tier schedule rows must be 6-tuples [nv, iA, kA, kB, R1, Rfb]"
            nv, iA, kA_n, kB_n, R1, Rfb = float(row_s[0]), int(row_s[1]), int(row_s[2]), int(row_s[3]), int(row_s[4]), int(row_s[5])
            nA = LX + iA * (nv - LX) / MESH_N if nv > LX else LX
            if kA_n > 0:
                assert nA < b0 - 1e-4
            if kB_n > 0:
                assert nv < b0 - 1e-4

            own1, mu1, ram1, em1 = _eval_ball(b0, b1, side, nv, iA, kA_n, kB_n, R1, 0.0)
            own_fb, mu_fb, ram_fb, em_fb = _eval_ball(b0, b1, side, nv, iA, kA_n, kB_n, Rfb, float(bp_bits))
            assert mu1 >= 2000.0 and mu_fb >= 100.0 and ram1 <= 63.0 and ram_fb <= 63.0
            min_mu, min_mu_fb = min(min_mu, mu1), min(min_mu_fb, mu_fb)
            max_R1, max_Rfb = max(max_R1, R1), max(max_Rfb, Rfb)
            max_ram = max(max_ram, ram1, ram_fb)
            max_em = max(max_em, em1, em_fb)
            if b0 < n1_chk - 1e-9:
                M_fb_max = max(M_fb_max, own_fb)

            # Purely deterministic Try-1 recursion (zero correlation assumption!):
            # Fallback work is bounded globally via ONE fixed constant M_fb_max across all S_det slots!
            cw = (kA_n * (_gmax_outward(b_starts, wp_f, nA) + _gmax_outward(b_starts, wp_g, nA)) if kA_n else 0.0) + (
                kB_n * (_gmax_outward(b_starts, wp_f, nv) + _gmax_outward(b_starts, wp_g, nv)) if kB_n else 0.0
            )
            cs = (kA_n * (int(_gmax_outward(b_starts, sp_f, nA)) + int(_gmax_outward(b_starts, sp_g, nA))) if kA_n else 0) + (
                kB_n * (int(_gmax_outward(b_starts, sp_f, nv)) + int(_gmax_outward(b_starts, sp_g, nv))) if kB_n else 0
            )
            tw_u = own1 + cw
            sl_i = 1 + cs
            if si == 0:
                wn_f.append(tw_u)
                sn_f.append(float(sl_i))
                wp_f.append(max(wp_f[-1], tw_u) if wp_f else tw_u)
                sp_f.append(max(sp_f[-1], sl_i) if sp_f else sl_i)
            else:
                wp_g.append(max(wp_g[-1], tw_u) if wp_g else tw_u)
                sp_g.append(max(sp_g[-1], sl_i) if sp_g else sl_i)

    # 48D Root-Only Outward Expectation-Semiring over full 2048/2048 [2269, 2389] unseen holdout
    n1, iA_b, kA, mb = float(bspec["n1"]), int(bspec["iA_b"]), int(bspec["kA"]), int(bspec["mesh_b"])
    assert 208.0 <= n1 <= 216.0 and 16 <= kA <= 27
    h_b = (n1 - LX) / float(mb)
    nA_b = LX + iA_b * h_b
    g_idx_tau = [(int(x[0]), float(x[1])) for x in bspec["g_idx_tau"]]
    gates_x_tau = [(LX + kg * h_b, tg) for kg, tg in g_idx_tau]
    w_m, s_m = _mesh_outward_ws(LX, n1, mb, bins, wn_f, sn_f)

    m_min, m_max = 2269.0, float(bspec["boot_m_max"])
    k_pass = sum(1 for v in vals_2048 if m_min <= v <= m_max)
    assert m_max <= 2389.0 and k_pass == int(bspec["boot_k_pass"]) == 2048 and len(vals_2048) == 2048
    p_gate_lb = int(bspec["p_gate_lb_num"]) / float(bspec["p_gate_lb_den"])
    b_alpha = float(bspec.get("boot_alpha", 0.0)) if boot_alpha_ovr is None else float(boot_alpha_ovr)

    bl_det_window = list(range(int(m_min), int(m_max) + 1))
    sr = _eval_root_semiring_omh_cover(
        LX, n1, iA_b, kA, mb, g_idx_tau, w_m, s_m, r_pairs_omh, dm, b_alpha, bl_det_window
    )
    e_lo = sr["e_lo_0"]
    det_b = 1.0 - 1e-5 * (m_max / 16.0 + kA + 1.0)
    # Deterministic 5-gate root knapsack caps: pointwise slot cap S_sub <= S_det = 182 (prob 1.0)
    # and root-pattern-uniform upper bound W_det on E[W_sub | accepted root] under H1/H-EA/H-ECM
    # (ZERO root-conditioning ratio, ZERO r_hi for subtree work/slots, ZERO BA/0.95/CF cancellation!)
    w1_det, es_cert, band_lo_bits, band_max_w, band_max_s = _det_boole_max_ws_for_gates(
        LX, n1, iA_b, kA, mb, g_idx_tau, w_m, s_m
    )
    es_det_int = int(round(es_cert))
    assert abs(es_cert - float(es_det_int)) < 1e-9
    # 100% CORRELATION-SAFE ONE-LINE EXPECTED SUBTREE WORK BOUND (Theorem 3):
    # Pointwise for EVERY outcome: W_sub <= w1_det + M_fb_max * sum_{s=1}^{S_det} N_fb(s)
    # Taking E[.|A, F_state] with fixed constants w1_det, M_fb_max (ZERO correlation premise!):
    fb_mult_global = (p1_empty + max_em) / (1.0 - (q_cap + max_em)) + float(K_fb) * p_bad
    ew_cert = w1_det + M_fb_max * float(es_det_int) * fb_mult_global

    _ecm_boot = lambda fb, nb: _ecm_instr_core(round(ceil(fb / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nb)) + 63) // 64) * 64, MONT5, 0.99999, C_NTT)
    BLIND_BASIS_IR = float(1 << 24)
    W_pre = float(lll_ir) + NORMS + BLIND_BASIS_IR
    W_ecm = TDIV + _ecm_boot(LX, m_max)
    for gi, (xg, tg) in enumerate(gates_x_tau):
        xn = gates_x_tau[gi + 1][0] if gi + 1 < len(gates_x_tau) else nA_b
        W_ecm += (_surv_upper(m_min, xg, tg) + sr["p_hi_min_bl_max"]) * (
            _ecm_boot(xn, tg) + ((kA + 1) * (PRIME + IDEAL) if gi == len(gates_x_tau) - 1 else 0.0)
        )
    assert ba_val >= 4.0
    prob_lat = (e_lo / ba_val) * min(0.90, p_gate_lb) * 0.95 * CF * det_b
    boot_1_ir = (W_pre + W_ecm) / prob_lat
    boot_1_u = boot_1_ir / UNIT

    # Exact Theorems 1-3 per-slot failure bound (ZERO NB envelope, ZERO det mean-discounting!):
    #   p_slot <= p_bad + (q_cap + max_em)^K_fb
    assert n1 + float(bp_bits) <= 256.0, "Composite q*p_rand must stay within LLL_NODE 256-bit bound"
    p_amp = (q_cap + max_em) ** K_fb
    p_slot = p_bad + p_amp
    phi_tree = es_cert * p_slot
    if p_bad <= 0.0015 + 1e-12:
        assert es_det_int <= 320 and phi_tree <= 0.48 + 1e-12
    elif p_bad <= 0.0020 + 1e-12:
        assert phi_tree <= 0.65 + 1e-12
    elif p_bad <= 0.0025 + 1e-12:
        assert phi_tree <= 0.80 + 1e-12
    elif p_bad <= 0.0030 + 1e-12:
        assert phi_tree < 0.95

    feasible = 0.0 <= phi_tree < 1.0
    e_runs = (1.0 / (1.0 - phi_tree)) if feasible else float("inf")
    boot_u = log2(2.0 * e_runs * boot_1_u) if feasible else 999.0
    sub_u = log2(2.0 * e_runs * ew_cert) if feasible else 999.0
    two_u = log2(2.0 * e_runs * (boot_1_u + ew_cert)) if feasible else 999.0

    # Exact correlation-safe stress checks across adverse p_bad (0.0020, 0.0025, 0.0030)
    def _stress_pb(pb_s: float) -> dict:
        ps = pb_s + p_amp
        ph = es_cert * ps
        if ph >= 0.99:
            return {"p_bad": pb_s, "phi_tree_ub": round(ph, 5), "feasible": False}
        fb_m_s = (p1_empty + max_em) / (1.0 - (q_cap + max_em)) + float(K_fb) * pb_s
        w_s = w1_det + M_fb_max * float(es_det_int) * fb_m_s
        er_s = 1.0 / (1.0 - ph)
        return {
            "p_bad": pb_s, "p_slot": round(ps, 6), "K_fb": K_fb,
            "phi_tree_ub": round(ph, 5), "e_runs_ub": round(er_s, 5),
            "two_u_ub": round(log2(2.0 * er_s * (boot_1_u + w_s)), 4),
        }

    st20, st25, st30 = _stress_pb(0.0020), _stress_pb(0.0025), _stress_pb(0.0030)
    assert st20["phi_tree_ub"] <= 0.65 and st25["phi_tree_ub"] <= 0.80 and st30["phi_tree_ub"] < 0.95

    m1_bundle = {
        "boot_1_u": boot_1_u,
        "W_try1_det_u": w1_det,
        "M_fb_max_u": M_fb_max,
        "E_W_cert_u": ew_cert,
        "E_S_cert": float(es_det_int),
        "S_det_cap": es_det_int,
        "min_mu": floor(min_mu * 100.0) / 100.0,
        "min_mu_fb": floor(min_mu_fb * 100.0) / 100.0,
        "bp_bits": bp_bits,
        "K_fb": K_fb,
        "q_cap": q_cap,
        "p1_empty": p1_empty,
        "surv_cap_mult": surv_cap_mult,
        "max_ecm_miss": max_em,
        "p_bad": p_bad,
        "p_slot": p_slot,
        "det_knapsack_spec": {
            "LX": LX,
            "n1": n1,
            "iA_b": iA_b,
            "kA": kA,
            "mb": mb,
            "g_idx_tau": g_idx_tau,
            "band_lo_bits": band_lo_bits,
            "band_max_w": band_max_w,
            "band_max_s": [int(round(sv)) for sv in band_max_s],
        },
        "sched_144": sched,
    }
    return {
        "ok": True,
        "operating_point_feasible": feasible,
        "_m1_bundle": m1_bundle,
        "blind_basis_ir": int(BLIND_BASIS_IR),
        "max_b1_ram_bytes": int(math.ceil(2.0 ** max_ram)),
        "LX": LX,
        "one_minus_h": one_minus_h,
        "leaf_ir": leaf_ir,
        "swar_ir": swar_ir,
        "mont5": MONT5,
        "BA": ba_val,
        "dm_volterra": dm,
        "boot_alpha": b_alpha,
        "n_nodes_evaluated_live": 2 * len(bins),
        "interior_mode": "two_tier_try1_plus_iid_qprand_fallback",
        "boot_side": "f",
        "gates": [[round(xg, 2), tg] for xg, tg in gates_x_tau],
        "n1": n1,
        "nA": round(nA_b, 2),
        "kA": kA,
        "mesh_b": mb,
        "k_try_primary": 1,
        "K_fb": K_fb,
        "bp_bits": bp_bits,
        "theta_f_bp": round(th_f_bp, 8),
        "theta_g_bp": round(th_g_bp, 8),
        "ecm_succ": ecm_succ,
        "max_ecm_miss": max_em,
        "p1_empty": p1_empty,
        "q_cap": q_cap,
        "surv_cap_mult": surv_cap_mult,
        "hard_per_ball_surv_cap": True,
        "p_bad": p_bad,
        "p_node_fail": p_bad,
        "p_amp_ub": round(p_amp, 8),
        "p_slot_ub": round(p_slot, 6),
        "root_bound_mode": "deterministic_knapsack_hard_cap",
        "zero_semiring_conditioning_ratio": True,
        "zero_empirical_3se": True,
        "root_bl_window": [int(m_min), int(m_max)],
        "omh_grid_intervals": len(r_pairs_omh),
        "E_S_cert": float(es_det_int),
        "S_det_cap": es_det_int,
        "W_try1_det_u_log2": round(log2(w1_det), 4),
        "M_fb_max_u_log2": round(log2(M_fb_max), 4),
        "E_W_cert_u_log2": round(log2(ew_cert), 4),
        "correlation_safe_global_fb_cap": True,
        "phi_tree_ub": ceil(round(phi_tree * 1e5, 9)) / 1e5,
        "e_runs_ub": round(e_runs, 5) if feasible else None,
        "min_mu": floor(min_mu * 100.0) / 100.0,
        "min_mu_fb": floor(min_mu_fb * 100.0) / 100.0,
        "max_R1_used": max_R1,
        "max_Rfb_used": max_Rfb,
        "max_R_used": max(max_R1, max_Rfb),
        "max_b1_ram_log2_B": ceil(max_ram * 1e4) / 1e4,
        "theta_f_LX": round(th_f_lx, 5),
        "theta_g_LX": round(th_g_lx, 5),
        "boot_m_max": m_max,
        "boot_m_min": m_min,
        "boot_k_pass": k_pass,
        "boot_p_gate_lb": p_gate_lb,
        "boot_det_b": round(det_b, 5),
        "boot_u_ub": round(boot_u, 4),
        "sub_u_ub": round(sub_u, 4),
        "two_u_ub": round(two_u, 4),
        "pair_setup_ir": int(PAIR_SETUP),
        "pair_setup_log2_ir": round(log2(PAIR_SETUP), 4),
        "lll_node_log2_ir": round(log2(LLL_NODE), 4),
        "stress_p0020": st20,
        "stress_p0025": st25,
        "stress_p0030": st30,
    }


def verify_stage4_all(cm: dict, tbl: dict, diag_cfg: dict | None = None, p_node_fail_ovr: float | None = None) -> dict:
    """Verify Zero-BKZ 48D L_24 VL-022 S=32 full 2048/2048 [2269, 2389] boot + H-EB1 cal +
    Unconditional Window-Max 144-node Interior DP + Root-Only Outward Expectation-Semiring.
    """
    vl_res = verify_vl022_single_basis_s32(tbl["vl022_boot48_s32"], tbl.get("h39_boot48_matched_gate_cal"))
    sr_audit = verify_m1_semiring_exact_fraction_audit()
    r80_audit = _audit_prod_semiring_disjoint()
    sr_audit["r80_direct_boot_semiring_audit"] = r80_audit
    coh_res = verify_fortress_h5_cohorts_live(tbl)
    cells = {int(k): int(v) for k, v in tbl["h39_descent_stats"]["cells_16d"].items()}
    cal_res = verify_pt3d_descbk_calib_live(tbl["pt3d_descbk_calib"], cells)

    s4 = cm["stage4"]
    rows = dict(cm["ledger"]["rows"]) if diag_cfg is None else dict(diag_cfg["rows"])
    assert s4["descent_mode"] == "descbk_16d_11d5d_pt3d_modeA_p4c" and s4["uses_8d8d"] is False and s4["uses_bkz"] is False
    assert float(s4["bound_cell"]) == 8.0 and float(s4["mont5"]) == 262.0 and float(s4["leaf_ir"]) == 6.35
    assert float(s4["BA"]) == 4.0 and float(s4["max_b1_ram_log2_B"]) <= 63.0

    sc = tbl["stage4_schedules"]["primary"]
    assert int(sc["K_fb"]) == 14 and int(sc["bp_bits"]) == 18
    assert float(sc["c_ntt"]) >= float(cm["stage1"]["c_ntt_r4_live"])
    if "sge_z12_fortress_9scale" in tbl:
        lad = tbl["sge_z12_fortress_9scale"]
        omh_ref = float(lad.get("omh_u26_u27_min", lad.get("omh_u27_min", lad.get("omh_u27_u29_min", 1.0))))
        assert float(sc["one_minus_h"]) <= omh_ref
    vals_2048 = tbl["vl022_boot48_s32"]["lll_B0_bitlens"]
    lll_ir = int(vl_res["lll_boot48_emul_knuthD_ir"])
    p_use = float(s4["primary"]["p_bad"]) if p_node_fail_ovr is None else float(p_node_fail_ovr)
    assert 0.0010 <= float(sc["p_bad"]) <= p_use <= 0.0035
    live = evaluate_stage4_point_live(sc, tbl["h39_descent_stats"], vals_2048, lll_ir, p_node_fail=p_use, ba_val=float(s4["BA"]))
    assert live["max_b1_ram_log2_B"] <= float(s4["max_b1_ram_log2_B"]) < 63.0

    if p_node_fail_ovr is None:
        decl = s4["primary"]
        assert abs(live["two_u_ub"] - float(decl["two_u_ub"])) < 0.005
        assert abs(live["boot_u_ub"] - float(decl["boot_u_ub"])) < 0.005
        assert abs(live["sub_u_ub"] - float(decl["sub_u_ub"])) < 0.005
        assert abs(live["phi_tree_ub"] - float(decl["phi_tree_ub"])) < 0.002
        assert abs(live["E_S_cert"] - float(decl["E_S_cert"])) < 0.05 and live["E_S_cert"] <= 320.0
        assert abs(live["min_mu"] - float(decl["min_mu"])) < 0.05 and live["min_mu"] >= 2000.0
        assert abs(live["min_mu_fb"] - float(decl["min_mu_fb"])) < 0.05 and live["min_mu_fb"] >= 50.0
        assert live["boot_m_max"] == float(decl["boot_m_max"]) <= 2389.0
        assert live["boot_k_pass"] == int(decl["boot_k_pass"]) == 2048
        if diag_cfg is None:
            assert live["two_u_ub"] <= rows["both_individual_logs_exp"]
        else:
            assert live["stress_p0020"]["two_u_ub"] <= rows["both_individual_logs_exp"]
    return {
        "ok": True,
        "vl022_single_basis_s32": vl_res,
        "m1_semiring_exact_fraction_audit": sr_audit,
        "s4_h39_cohorts": coh_res,
        "pt3d_descbk_calib": cal_res,
        "descent_mode": s4["descent_mode"],
        "uses_8d8d": False,
        "uses_bkz": False,
        "live_dp_and_5g_boot": live,
        "max_b1_ram_log2_B": live["max_b1_ram_log2_B"],
    }
