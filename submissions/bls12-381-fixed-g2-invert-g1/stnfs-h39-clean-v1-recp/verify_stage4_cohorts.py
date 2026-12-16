"""verify_stage4_cohorts.py — Pure-stdlib Stage-4 lattice certificates, knapsack/H5-PZ evaluators,
and live raw-row discrete moment & pathwise stopped-visit telescoping reconstruction:
1. Zero-BKZ 48D L_24 7-stage Bareiss LLL boot (VL-022 U24 Sylvester PD, 48,627,882,330,707 Ir, 2,048/2,048 in [2269,2369]b),
2. Certified 16D Bareiss LLL (G8_T2_S32, det U_L = +1, 11,581,029,192 Ir) + Unified D_Vor (m_u = 1, 120/120 5x5 Bareiss PD),
3. PT-3D Band-1/Band-2 complete-ball cell cost & 50-digit Decimal RAM verifier (< 2^63 B),
4. Exact 5-gate + S_det=80 deterministic knapsack & exact-Fraction 6-line stopped-visit q^80 + H5-PZ renewal,
5. Live raw-row reconstruction of q^(80-s)-weighted and unweighted discrete moments across Cohort A (204 BFS trees / 485 visits),
   Cohort B (hm400, 400 orbits), Cohort C (hm95, 40 orbits), and 381-bit U_BLS 1st-moment geometry (geom_381b_dvor_exp4).
"""
from __future__ import annotations

import base64
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as Fr
import functools
import json
import lzma
import math
from math import ceil, floor, log, log1p, log2

import struct

from verify_algebra_and_kernels import H39, LN2, NTT3_PRIMES, P_BLS, U_BLS, W1, bareiss_det

_NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
_PHI_HALF = {30: 4, 210: 24, 2310: 240, 30030: 2880, 510510: 46080}


def _ntt3_F(M_prod: float, c_ntt: float = 42.75) -> float:
    m = ceil(max(M_prod, 1.0))
    if m <= 1: return 12.0
    sb = (2.0 * m * m + 4.0 * m) if m <= 256 else 1e30
    if m > (1 << 48): return 3.0 * _ntt3_F(ceil(m / 2.0), c_ntt) + 20.0 * m
    k = max(2, (m - 1).bit_length()); n2 = float(1 << k)
    c2 = c_ntt * n2 * k + (26.0 * n2 if (k & 1) else 0.0) + 100.0 * n2 + (512.0 * n2 if n2 > (1 << 26) else 0.0)
    n3 = 3.0 * float(1 << (k - 2))
    if n3 >= m and k >= 3:
        c2 = min(c2, c_ntt * n3 * (k - 2) + (26.0 * n3 if ((k - 2) & 1) else 0.0) + 244.0 * n3 + (512.0 * n3 if n3 > (1 << 26) else 0.0))
    return min(sb, c2)


@functools.lru_cache(None)
def _tree_branch_caps_tab(S_lim: int = 2600):
    s_min = 31; dp_l2, dp_g = [0] * (S_lim + 1), [0.0] * (S_lim + 1)
    for S in range(S_lim + 1):
        bf = S + 1; Lf = max(2, (bf + 63) >> 6); bl2, bg = Lf * Lf, 2.0 * bf * (12 * Lf + 16)
        if S >= 2 * s_min:
            s_hi = S - s_min
            for s in [s_min] + [s for k in range(1, (bf >> 6) + 2) for s in ((k << 6) - 1, k << 6) if s_min < s <= s_hi]:
                bi = s + 1; Ls = max(2, (bi + 63) >> 6)
                bl2 = max(bl2, Ls * Ls + dp_l2[S - s]); bg = max(bg, 2.0 * bi * (12 * Ls + 16) + dp_g[S - s])
        dp_l2[S], dp_g[S] = bl2, bg
    return dp_l2, dp_g


@functools.lru_cache(None)
def _pmul_single_L(na: int, nb: int, L: int, mont5: float, c_ntt: float = 42.75) -> float:
    mul = mont5 * ((L * L) / 25.0); c_sb = float(na * nb) * mul; out_deg = na + nb - 1
    S = ceil((128 * L + max(1, ceil(log2(max(na, nb) + 2)))) / 64.0); out_limbs = out_deg * S + S
    n_ntt = 1 << max(2, ceil(log2(out_limbs)))
    if n_ntt * ((1 << 64) - 1) ** 2 >= _NTT3_PROD or n_ntt > (1 << 48): return c_sb
    return min(c_sb, _ntt3_F(out_limbs, c_ntt) + 20.0 * out_limbs + out_deg * (2.0 * mul + 20.0 * L))


@functools.lru_cache(None)
def _pmul_tree_ms_mr(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> tuple[float, float]:
    ms, mr = _pmul_tree_ms_mr(na, nb, L_full - 1, mont5, c_ntt) if L_full > 2 else (0.0, 0.0)
    s_lo = max(32, 1 if L_full == 2 else 64 * (L_full - 1) + 1) - 1
    v = _pmul_single_L(na, nb, L_full, mont5, c_ntt)
    return max(v, ms), max(v / float(s_lo), mr)


def _pmul_tree_cap(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    ms, mr = _pmul_tree_ms_mr(na, nb, L_full, mont5, c_ntt)
    return max(ms, (64 * L_full - 1) * mr)


@functools.lru_cache(None)
def _ptree_build(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    if d <= 1: return 0.0
    h = d // 2
    return _ptree_build(h, L_full, mont5, c_ntt) + _ptree_build(d - h, L_full, mont5, c_ntt) + _pmul_tree_cap(h + 1, d - h + 1, L_full, mont5, c_ntt)


@functools.lru_cache(None)
def _ptree_mid(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    if d <= 1: return 0.0
    h = d // 2; r = d - h
    return _pmul_tree_cap(d, r + 1, L_full, mont5, c_ntt) + _pmul_tree_cap(d, h + 1, L_full, mont5, c_ntt) + _ptree_mid(h, L_full, mont5, c_ntt) + _ptree_mid(r, L_full, mont5, c_ntt)


def _stage2_ntt3_ir(b1: int, b2: int, wheel: int, L_full: int, omega_max: int, l2_max: int, g_max: float, mont5: float, c_ntt: float = 42.75) -> float:
    mul = mont5 * (l2_max / 25.0); J, G = _PHI_HALF[wheel], ceil(b2 / wheel) + 1
    gen_ir = (6.0 * (wheel // 2 + G) + 3.0 * (J + G)) * mul + (2.0 + 2.0 * ceil(log2(max(2, J + G))) * omega_max) * g_max
    d = min(J, G); n_blk = ceil(max(J, G) / float(d))
    pb = _ptree_build(d, L_full, mont5, c_ntt)
    blk_ir = pb + _ptree_mid(d, L_full, mont5, c_ntt) + 4.0 * _pmul_tree_cap(d + 1, d + 1, L_full, mont5, c_ntt)
    eval_ir = 1.15 * (pb + n_blk * (blk_ir + d * (2.0 * mul + 4.0 * L_full)))
    gcd_ir = (n_blk + 2 * ceil(log2(max(2, d))) * omega_max) * g_max
    m_hi = G * wheel + wheel // 2
    s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
    return gen_ir + eval_ir + gcd_ir + 2.0 * J * mul + 2.0 * ceil(log2(max(2, J))) * omega_max * g_max + max(1, omega_max // 2) * s23

_VB_C16 = math.pi ** 8.0 / math.gamma(9.0)
_VB_RATIO = tuple((math.pi ** ((16 - k) / 2.0) / math.gamma((16 - k) / 2.0 + 1.0)) / _VB_C16 for k in range(16))

U_L_T2 = (
    (1, 0, 0, 0, 0, 0, 0, 0), (-3, 4, -1, -10, 7, 4, 1, -3), (-3, 3, 2, -7, 4, 2, 1, -2), (1, 0, 0, 2, -3, -1, 0, 1),
    (-2, 2, -1, -7, 5, 3, 1, -2), (0, 0, 1, 3, 0, -1, -1, 0), (0, -1, 0, 0, 0, 0, 0, 0), (-3, 3, 2, -8, 1, 2, 2, -1),
)
G8_T2_S32 = (
    (256, -128, -128, 64, 96, -96, 0, -96), (-128, 256, 64, -128, 0, 96, 96, 0),
    (-128, 64, 295, -147, 10, 106, -115, 106), (64, -128, -147, 295, -115, 10, 10, -115),
    (96, 0, 10, -115, 324, -162, -81, 10), (-96, 96, 106, 10, -162, 324, 71, -81),
    (0, 96, -115, 10, -81, 71, 324, -162), (-96, 0, 106, -115, 10, -81, -162, 324),
)


def _leading_minors_int(M) -> list[int]:
    n, A, prev, out = len(M), [list(row) for row in M], 1, []
    for k in range(n):
        pk = A[k][k]; out.append(pk)
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n): A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
        prev = pk
    return out


def _is_pd_int_sylvester(M, shift_num: int, shift_den: int, sign: int = 1) -> bool:
    n = len(M)
    A = [[sign * (shift_den * M[i][j] - (shift_num if i == j else 0)) for j in range(n)] for i in range(n)]
    prev = 1
    for k in range(n):
        pk = A[k][k]
        if pk <= 0: return False
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n): A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
        prev = pk
    return True


def _dec_log2_bounds(num: int, den: int) -> tuple[float, float]:
    with localcontext() as ctx:
        ctx.prec = 50
        fv = float((Decimal(num) / Decimal(den)).ln() / Decimal(2).ln())
        return math.nextafter(fv, -math.inf), math.nextafter(fv, math.inf)


def _ironclad_abel_bareiss(dim: int, d_init: list[int], b2_max_bits: float, lam_min: float, stages: list[tuple[int, int]], ex_ir: int = 0, use_emul: bool = True) -> dict:
    Z = math.nextafter(log2(d_init[-1]), math.inf)
    I_sum = sum(x.bit_length() for x in d_init[:-1])
    x_min = sum(max(0.0, k * math.nextafter(log2(lam_min), -math.inf)) for k in range(1, dim))
    up, ws, fx = [float(I_sum)], [], 0.0
    mx_d = mx_l = mx_q = mx_B = 0
    _dv = lambda u, dd: max((17 * (u - d + 1) * d + 68 * (u - d + 1) + 8 * u + 8 * d + 760) if d >= 2 else (27 * u + 760) for d in range(1, max(1, min(u, dd)) + 1))
    for ix, (nu, de) in enumerate(stages):
        al, _ = _dec_log2_bounds(de, nu)
        _, W_now = _dec_log2_bounds(4 * de, 4 * nu - de)
        if ix == 0: a = [0] + [x.bit_length() for x in d_init]
        else:
            pn, pd = stages[ix - 1]; _, W_prev = _dec_log2_bounds(4 * pd, 4 * pn - pd)
            a = [0] + [min(d_init[k - 1].bit_length(), floor(k * (dim - k) / 2.0 * W_prev + (k / float(dim)) * Z) + 2) for k in range(1, dim + 1)]
        bk_bits = 0.5 * (b2_max_bits + log2((dim + 3) / 4.0))
        mu_mid_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 0.5 * (dim - 2) * W_now + (dim - 2) * log2(1.5) + 2.0)
        bl_coord_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 1.0)
        D_ = [0] + [(a[k] + 63) // 64 for k in range(1, dim + 1)]
        lam_bits = [0] + [ceil(max(a[k] + mu_mid_bits, 0.5 * (a[k] + a[k - 1]) + bk_bits + 2.0)) for k in range(1, dim + 1)]
        U_ = [0] + [(lam_bits[k] + 63) // 64 for k in range(1, dim + 1)]
        X, cb = (ceil(mu_mid_bits) + 63) // 64, (ceil(bl_coord_bits) + 63) // 64
        B_stage = ceil(bl_coord_bits + mu_mid_bits + log2(dim) + 2.0)
        W_b = max(X + cb, (B_stage + 63) // 64)
        vc = 145 if (use_emul and dim == 16 and X <= 2 and cb <= 2 and B_stage <= 127) else dim * (8 * X * cb + 8 * W_b + 16)
        f_sr = sum(_dv(U_[l], D_[l]) + vc + sum(8 * X * D_[j] + 8 * (X + D_[j]) + 8 for j in range(1, l + 1)) for l in range(1, dim))
        D_max, U_max = max(D_[1:]), max(U_[1:])
        lv = 3 * (8 * D_max * D_max + 16 * D_max) + 64
        g_sw = max(
            2 * (8 * dj * dj + 16 * dj) + _dv(2 * dj, D_[j]) + 64 + (dim - j) * 2 * (2 * (8 * uj * dj + 8 * (uj + dj)) + _dv(uj + dj, D_[j]) + 64) + 4 * dim
            for j in range(1, dim)
            for dj, uj in ((max(D_[j - 1] if j > 1 else 1, D_[j], D_[j + 1]), max(U_[j], U_[j + 1])),)
        )
        cs = 2 * f_sr + 2 * lv + g_sw
        gram_init = dim ** 3 * (8 * cb * cb + 16) + (dim ** 3 // 3 + dim * dim) * (8 * U_max * D_max + 8 * U_max * U_max + _dv(2 * U_max, D_max) + 64)
        fx += (dim - 1) * (f_sr + lv) + gram_init
        ws.append((cs, al, cs / al))
        mx_d, mx_l, mx_q, mx_B = max(mx_d, max(a[1:])), max(mx_l, max(lam_bits[1:])), max(mx_q, ceil(mu_mid_bits)), max(mx_B, B_stage)
        up.append(max(x_min, sum(min(d_init[k - 1].bit_length(), (k / float(dim)) * Z + k * (dim - k) / 2.0 * W_now) for k in range(1, dim))) if ix < len(stages) - 1 else x_min)
    wm, cr = [], 0.0
    for cs, al, w_ in ws:
        cr = max(cr, w_); wm.append(cr)
    q_ir = int(ceil(fx + sum(wm[r] * max(0.0, up[r] - up[r + 1]) + ws[r][0] for r in range(len(stages)))) + ex_ir)
    s_max = sum(ceil(max(0.0, up[r] - up[r + 1]) / ws[r][1]) for r in range(len(stages)))
    return {"ir": q_ir, "s_max_abel": s_max, "d_ub": mx_d, "lam_ub": mx_l, "q_ub": mx_q, "B_ub": mx_B}


def _cp95_full_is_valid_lb(n: int, g_num: int, g_den: int) -> bool:
    """True iff g_num / g_den <= (1/20)^(1/n), the exact Clopper-Pearson 95% lower bound for n/n."""
    return 20 * (g_num ** n) <= (g_den ** n)


def verify_vl022_zero_bkz_boot48_live(tbl: dict) -> dict:
    """Verify Zero-BKZ 48D L_24 7-stage Bareiss LLL boot (U24 det=+-1, Sylvester PD, 48,627,882,330,707 Ir, 2,048/2,048 in [2269,2369]b)."""
    vl = tbl["vl022_boot48_s32"]
    U24, MN32, MD32, syl = vl["U24"], vl["MN32"], vl["MD32"], vl["sylvester_100"]
    assert len(U24) == 24 and abs(bareiss_det(U24)) == 1 and int(vl["scale_S"]) == 32
    mn_lo, mn_hi, md_lo, md_hi = int(syl["mn_lo"]), int(syl["mn_hi"]), int(syl["md_lo"]), int(syl["md_hi"])
    assert _is_pd_int_sylvester(MN32, mn_lo, 100, +1) and _is_pd_int_sylvester(MN32, mn_hi, 100, -1)
    assert _is_pd_int_sylvester(MD32, md_lo, 100, +1) and _is_pd_int_sylvester(MD32, md_hi, 100, -1)
    lmax_ub, lmin_lb = Fr(max(mn_hi, md_hi), 100) + Fr(12), Fr(min(mn_lo, md_lo), 100) - Fr(12)
    assert lmin_lb > 0 and float(lmax_ub / lmin_lb) < 37.18
    T_N, T_D = _leading_minors_int(MN32), _leading_minors_int(MD32)
    BD48 = T_N + [T_N[-1] * x for x in T_D]
    d_init = [P_BLS ** (2 * k) * BD48[k - 1] for k in range(1, 5)] + [P_BLS ** 8 * BD48[k - 1] for k in range(5, 49)]
    stages7 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10), (19, 20), (99, 100)]
    ab48 = _ironclad_abel_bareiss(48, d_init, log2((max(mn_hi, md_hi) / 100.0) * (P_BLS * P_BLS + 1)), min(mn_lo, md_lo) / 100.0, stages7, use_emul=True)
    lll_ir = int(ab48["ir"])
    assert lll_ir == 48627882330707
    r8 = vl["r8_max_obs"]
    for k, ak in (("sw", "s_max_abel"), ("d", "d_ub"), ("lam", "lam_ub"), ("q", "q_ub"), ("B", "B_ub")):
        assert int(r8[k]) <= int(ab48[ak])
    vals_2048 = [int(x) for x in vl["lll_B0_bitlens"]]
    assert len(vals_2048) == 2048 and all(2269 <= v <= 2369 for v in vals_2048)
    bspec = tbl["stage4_schedule"]["boot_spec"]
    g_num, g_den = int(bspec["p_gate_lb_num"]), int(bspec["p_gate_lb_den"])
    assert _cp95_full_is_valid_lb(2048, g_num, g_den) and not _cp95_full_is_valid_lb(2048, g_num + 1, g_den)
    assert _cp95_full_is_valid_lb(512, 994166, 1000000) and not _cp95_full_is_valid_lb(512, 994167, 1000000)
    assert (g_num / float(g_den)) >= 0.90
    return {"ok": True, "uses_bkz": False, "lll_boot48_ir": lll_ir, "kappa_weyl_ub": round(float(lmax_ub / lmin_lb), 6), "gt_2048_in_2269_2369": 2048}


def _bareiss_node_costs_live() -> tuple[float, float]:
    """Verify G8_T2_S32 = round(32*G_L), det(U_L_T2) == +1, Sylvester PD + Weyl margin, and 16D Bareiss LLL node bounds."""
    assert bareiss_det([list(r) for r in U_L_T2]) == 1
    _seeds = (("-1.0092295402544699", "1.1326205587195908"), ("-0.7532873497759375", "0.03890345352576812"), ("0.43853355338142497", "0.4921498018408376"), ("1.3239833366489824", "0.0683769934826807"))
    with localcontext() as ctx:
        ctx.prec = 55
        D = Decimal
        _cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
        _cd = lambda a, b: ((a[0] * b[0] + a[1] * b[1]) / (b[0] * b[0] + b[1] * b[1]), (a[1] * b[0] - a[0] * b[1]) / (b[0] * b[0] + b[1] * b[1]))
        zs = []
        for sr, si in _seeds:
            z = (D(sr), D(si))
            for _ in range(5):
                fv, dfv, zp = (D(0), D(0)), (D(0), D(0)), (D(1), D(0))
                for kc, cc in enumerate(H39):
                    if cc: fv = (fv[0] + cc * zp[0], fv[1] + cc * zp[1])
                    if kc < 8 and H39[kc + 1]: dfv = (dfv[0] + (kc + 1) * H39[kc + 1] * zp[0], dfv[1] + (kc + 1) * H39[kc + 1] * zp[1])
                    zp = _cm(zp, z)
                st = _cd(fv, dfv); z = (z[0] - st[0], z[1] - st[1])
            zs.append(z)
        zpows = []
        for z in zs:
            rp = [(D(1), D(0))]
            for _ in range(7): rp.append(_cm(rp[-1], z))
            zpows.append(rp)
        evd = [[(sum(u[j] * zpows[k][j][0] for j in range(8)), sum(u[j] * zpows[k][j][1] for j in range(8))) for k in range(4)] for u in U_L_T2]
        g32 = [[D(64) * sum(evd[i][k][0] * evd[j][k][0] + evd[i][k][1] * evd[j][k][1] for k in range(4)) for j in range(8)] for i in range(8)]
        assert max(abs(D(G8_T2_S32[i][j]) - g32[i][j]) for i in range(8) for j in range(8)) < D("0.5")
        assert max(sum(abs(D(G8_T2_S32[i][j]) - g32[i][j]) for j in range(8)) for i in range(8)) <= D("4.0")
    assert _is_pd_int_sylvester(G8_T2_S32, 4675, 100, +1) and _is_pd_int_sylvester(G8_T2_S32, 725, 1, -1)
    p72 = (1 << 72) - 1
    stages5 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)]
    ps_ir = float(_ironclad_abel_bareiss(16, [p72 * p72] * 16, log2(p72 * p72 + 1), 1.0, stages5, ex_ir=500000, use_emul=True)["ir"]) + 8_000_000.0
    T8 = _leading_minors_int(G8_T2_S32)
    BD16 = T8 + [T8[7] * T8[k - 9] for k in range(9, 17)]
    qm = (1 << 256) - 1
    ln_ir = float(_ironclad_abel_bareiss(16, [qm * qm * BD16[k - 1] for k in range(1, 17)], log2(729.0 * (qm * qm + 1)), 42.75, stages5, use_emul=True)["ir"])
    assert int(ps_ir) == 1256869788 and int(ln_ir) == 11581029192
    return ps_ir, ln_ir


def verify_d_vor_unified_cert_live(tbl: dict) -> dict:
    """Verify Unified D_Vor = V_Vor^lex cap W60^+ (m_u = 1 adaptive-precision 6-pair + 120/120 5x5 Bareiss PD)."""
    cv = tbl["consvor_unified_cert"]
    ud, pc, bj, sp, cal, tl = cv["unified_domain"], cv["polyhedral_completeness_70d"], cv["bijection_audit_55d"], cv["spectral_dyadic_bareiss_55d_12wit"], cv["calibration_d_vor_dropin"], cv["tiling_0fn_audit"]
    assert int(ud["m_u_exact"]) == 1 and int(pc["n_extreme_rays"]) == 32 and int(pc["violations_K_eq_Vglob"]) == 0
    assert int(bj["orbits_checked"]) == 175 and int(bj["total_tie_orbits_resolved_uniquely"]) == 10 and int(bj["m_u_exact"]) == 1
    w24_dv = [floor(float(x) * 1e6) / 1e6 for x in cal["w24_vor_cert"]]
    assert len(w24_dv) == 24 and all(x > 0.0 for x in w24_dv) and sum(w24_dv) >= 0.0582
    p2048, d12 = tl["prod2048"], tl["dedicated_12lat_1p2M"]
    assert int(p2048["n_vectors_total"]) + int(d12["n_vectors_total"]) == 5_394_304
    assert all(int(x) == 0 for x in p2048["vor10_fn"]) and all(int(x) == 0 for x in d12["vor10_fn"]) and float(p2048["vor10_max"][2]) < 0.240

    Z6 = [3, -4, 1, 10, -7, -4, -1, 3]
    V18 = tbl["voronoi_units_18"]
    def _mh(a, b):
        r = [0] * 15
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b): r[i + j] += ai * bj
        for d in range(14, 7, -1):
            c = r[d]
            if c:
                for k in range(9): r[d - 8 + k] -= c * H39[k]
        return r[:8]

    with localcontext() as ctx:
        ctx.prec = 70
        rts = [(Decimal(r[0]), Decimal(r[1])) for r in ud["roots_55d"]]
        _cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
        _cd = lambda a, b: ((a[0] * b[0] + a[1] * b[1]) / (b[0] * b[0] + b[1] * b[1]), (a[1] * b[0] - a[0] * b[1]) / (b[0] * b[0] + b[1] * b[1]))
        def _ev(poly, z):
            acc = (Decimal(0), Decimal(0))
            for c in reversed(poly): acc = (acc[0] * z[0] - acc[1] * z[1] + Decimal(c), acc[0] * z[1] + acc[1] * z[0])
            return acc
        def _dev(poly, z):
            acc = (Decimal(0), Decimal(0))
            for i in range(len(poly) - 1, 0, -1): acc = (acc[0] * z[0] - acc[1] * z[1] + Decimal(i * poly[i]), acc[0] * z[1] + acc[1] * z[0])
            return acc
        for _ in range(4):
            rts = [(z[0] - s[0], z[1] - s[1]) for z in rts for s in (_cd(_ev(H39, z), _dev(H39, z)),)]
        pos3 = [int(i) for i in pc["pos3_unit_indices"]]
        assert pos3 == [9, 11, 15]
        Mr = [[(_ev(V18[i], rts[k])[0] ** 2 + _ev(V18[i], rts[k])[1] ** 2).ln() for k in range(3)] for i in pos3]
        reg_pos3 = abs(Mr[0][0] * (Mr[1][1] * Mr[2][2] - Mr[1][2] * Mr[2][1]) - Mr[0][1] * (Mr[1][0] * Mr[2][2] - Mr[1][2] * Mr[2][0]) + Mr[0][2] * (Mr[1][0] * Mr[2][1] - Mr[1][1] * Mr[2][0]))
        assert Decimal("1.100958") < reg_pos3 < Decimal("1.100959")

        def _in_w60(a, b):
            poly = a if any(a) else b
            if all(c == 0 for c in poly[1:]): return poly[0] > 0
            if poly[7] != 0 and poly[7] % Z6[7] == 0 and all(poly[i] == (poly[7] // Z6[7]) * Z6[i] for i in range(8)): return False
            max_c, r0_s = sum(abs(c) for c in poly) + 1, ud["roots_55d"][0]
            for prc in (80, 160, 320, 640):
                with localcontext() as c2:
                    c2.prec = prc
                    z0 = (Decimal(r0_s[0]), Decimal(r0_s[1]))
                    for _ in range(7):
                        st = _cd(_ev(H39, z0), _dev(H39, z0)); z0 = (z0[0] - st[0], z0[1] - st[1])
                    re0, im0 = _ev(poly, z0)
                    d2 = Decimal(3).sqrt() * re0 - im0
                    err = Decimal(max_c) * (Decimal(10) ** (-(prc - 20)))
                    if abs(im0) > err and abs(d2) > err: return (im0 > 0) and (d2 > 0)
            raise AssertionError("Unresolved W60^+ boundary")

        mu6, cur = [], [1] + [0] * 7
        for _ in range(6): mu6.append(cur); cur = _mh(cur, Z6)
        for a_ce, b_ce in (([13 * (10 ** 39), -1, 0, 0, 0, 0, 0, 0], [0] * 8), ([13 * (10 ** 67), 1, 0, 0, 0, 0, 0, 0], [1] + [0] * 7), ([13 * (10 ** 67), -1, 0, 0, 0, 0, 0, 0], [1] + [0] * 7), ([1] + [0] * 7, [0] * 8), ([0] * 8, [1] + [0] * 7), (Z6, [0] * 8)):
            assert sum(1 for t in mu6 if _in_w60(_mh(t, a_ce), _mh(t, b_ce))) == 1

        E8_d = []
        for z in rts:
            pw = [(Decimal(1), Decimal(0))]
            for _ in range(7): pw.append(_cm(pw[-1], z))
            E8_d.append([[pw[i][0] * pw[j][0] + pw[i][1] * pw[j][1] for j in range(8)] for i in range(8)])
        F8_d = []
        for ui in ud["vor10_indices_in_v2_tables"]:
            m2 = [(_ev(V18[int(ui)], z)[0] ** 2 + _ev(V18[int(ui)], z)[1] ** 2) for z in rts]
            mx = max(m - Decimal(1) for m in m2)
            wv = [(Decimal(1) - m) / mx for m in m2]
            F8_d.append([[sum(wv[k] * E8_d[k][i][j] for k in range(4)) for j in range(8)] for i in range(8)])

        wits12, sp_wits, weyl_g = cv["wits12_B16"], sp["witnesses"], int(sp["weyl_integer_guard"])
        assert len(wits12) == len(sp_wits) == 12 and weyl_g == 6
        pd_ok = 0
        for B_raw, rec in zip(wits12, sp_wits):
            perm = [int(i) for i in rec["row_perm"]]
            assert sorted(perm) == list(range(16))
            B_in = [B_raw[r] for r in perm[11:]]
            max_b = max(abs(x) for r in B_in for x in r)
            for cut in rec["vor10_dyadic_bareiss"]:
                l_i, sh, k_lo = int(cut["cut"]), int(cut["exp_shift"]), int(cut["k_lo"])
                f8 = F8_d[l_i]
                S_fr = Fr(1 << sh, 1) if sh >= 0 else Fr(1, 1 << (-sh))
                assert Fr(max_b * max_b) * S_fr < Fr(10 ** 38, 1)
                Fa = [[sum(f8[a][b] * Decimal(B_in[j][b]) for b in range(8)) for a in range(8)] for j in range(5)]
                Fb = [[sum(f8[a][b] * Decimal(B_in[j][8 + b]) for b in range(8)) for a in range(8)] for j in range(5)]
                M_int = [[0] * 5 for _ in range(5)]
                for i in range(5):
                    for j in range(i, 5):
                        val_d = sum(Decimal(B_in[i][a]) * Fa[j][a] + Decimal(B_in[i][8 + a]) * Fb[j][a] for a in range(8))
                        v_fr = Fr(val_d) * S_fr
                        q_int = (2 * v_fr.numerator + v_fr.denominator) // (2 * v_fr.denominator)
                        if i == j: q_int -= (k_lo + weyl_g)
                        M_int[i][j] = M_int[j][i] = q_int
                A5, prev = [row[:] for row in M_int], 1
                for k in range(5):
                    pk = A5[k][k]; assert pk > 0
                    for i in range(k + 1, 5):
                        for j in range(k + 1, 5):
                            q5, rem5 = divmod(A5[i][j] * pk - A5[i][k] * A5[k][j], prev)
                            assert rem5 == 0; A5[i][j] = q5
                    prev = pk
                pd_ok += 1
        assert pd_ok == 120
    return {"ok": True, "m_u_exact": 1, "bareiss_5x5_pd_certs_live": pd_ok, "phi_vor": 0.240, "tile_test": 0.15, "w24_vor_cert": w24_dv}


def _poly_mul_kron_i(a: list[int], b: list[int], lim: int) -> list[int]:
    na, nb_l = len(a), len(b)
    no = min(lim + 1, na + nb_l - 1)
    mx = max(max(a), 1) * max(max(b), 1) * min(na, nb_l)
    nbytes = (mx.bit_length() + 8) // 8
    pa = int.from_bytes(b"".join(int(x).to_bytes(nbytes, "little") for x in a[:no]), "little")
    pb = int.from_bytes(b"".join(int(x).to_bytes(nbytes, "little") for x in b[:no]), "little")
    raw = ((pa * pb) & ((1 << (8 * nbytes * no)) - 1)).to_bytes(nbytes * no, "little")
    return [int.from_bytes(raw[i : i + nbytes], "little") for i in range(0, nbytes * no, nbytes)]


@functools.lru_cache(None)
def _sq_tabs_11_5(rmax: int = 108):
    mm = rmax * rmax; t1 = [0] * (mm + 1); t1[0] = 1; sq = [(0, 1)]
    for k in range(1, rmax + 1): t1[k * k] = 2; sq.append((k * k, 2))
    t2 = [0] * (mm + 1)
    for i2, wi in sq:
        for j2, wj in sq:
            if i2 + j2 > mm: break
            t2[i2 + j2] += wi * wj
    t4 = _poly_mul_kron_i(t2, t2, mm); t5 = _poly_mul_kron_i(t4, t1, mm); t8 = _poly_mul_kron_i(t4, t4, mm)
    t11 = _poly_mul_kron_i(_poly_mul_kron_i(t8, t2, mm), t1, mm)
    def _pref(c):
        o, acc = [0] * len(c), 0
        for i, v in enumerate(c): acc += v; o[i] = acc
        return o
    return _pref(t11), _pref(t5)


def _b2_pt3d_ir_per_hit_env(b_prime: float, R: int, leaf_ir: float = 6.35) -> float:
    g = (1.26 * ((2.0 ** b_prime) ** (1.0 / 16.0))) / float(R)
    g2 = g * g; g3 = g2 * g; vr = _VB_RATIO
    o4_hit, pk = 0.0, g3
    for k in range(4, 16): pk *= g; o4_hit += vr[k] * pk
    return 1.25 * (leaf_ir + 6.0 * vr[1] * g + 26.0 * vr[2] * g2 + 75.0 * vr[3] * g3 + 209.0 * o4_hit)


@functools.lru_cache(None)
def desc_sieve_cell_ir_bytes_dvor(R: int, LX: float, c_r: int, leaf_ir: float = 6.35, scan_ir: float = 0.18164, phi_vor: float = 0.240, tile_test: float = 0.15) -> tuple[float, int, float, int]:
    t11, t5 = _sq_tabs_11_5(108 if R <= 108 else 128)
    r2, K, best_eta = R * R, 64, 1e9
    for al in (0.75, 0.9, 1.0, 1.15):
        cs = sorted({max(1, min(r2, int(round(r2 * ((j / K) ** al))))) for j in range(1, K + 1)} | {r2}); vol = 0
        for idx, cj in enumerate(cs):
            lo, hi = r2 - cj, r2 if idx == 0 else r2 - cs[idx - 1] - 1
            if lo <= hi: vol += (t11[hi] - (t11[lo - 1] if lo else 0)) * t5[cj]
        best_eta = min(best_eta, (vol / 2.0) / float(c_r))
    tA_r2, tB_r2, best, cap = float(t11[r2]) / 2.0, float(t5[r2]), (1e18, 8, 0.0, 1 << 63), 1 << 63
    with localcontext() as ctx:
        ctx.prec = 50
        ln2_d, tB_d = Decimal(2).ln(), Decimal(int(t5[r2]))
        for p1 in range(10, min(33, int(floor(LX)))):
            x_d, lx_d = Decimal(1 << p1), Decimal(p1) * ln2_d
            npb_d = Decimal(2) * ((x_d / lx_d) * (Decimal(1) + Decimal("1.2762") / lx_d) - Decimal(54))
            sump_d = Decimal(2) * ((x_d * x_d / (Decimal(2) * lx_d)) * (Decimal(1) + Decimal("2.5524") / lx_d) + Decimal(145))
            sb_ceil = int((Decimal(8) * npb_d * tB_d + Decimal(72) * sump_d + Decimal(16 * K + 32) * npb_d + tB_d).to_integral_value(rounding=ROUND_CEILING))
            if sb_ceil + 768 >= cap: continue
            x, lx = float(1 << p1), float(p1) * LN2
            npb = 2.0 * ((x / lx) * (1.0 + 1.2762 / lx) - 54.0)
            sump = 2.0 * ((x * x / (2.0 * lx)) * (1.0 + 2.5524 / lx) + 145.0)
            b1_hits, b1_row = best_eta * 2.0 * log(p1 / 8.0) * 4.5, (npb * tA_r2 * 12.0) / float(c_r)
            b1_list = (npb * tB_r2 * 5.0 + 16.0 * sump) / float(c_r)
            db = (LX - p1) / 24.0
            b2 = sum(2.0 * log((p1 + (i + 1) * db) / (p1 + i * db)) * _b2_pt3d_ir_per_hit_env(p1 + (i + 1) * db, R, leaf_ir) for i in range(24))
            tot = phi_vor * (b1_hits + b1_row + 8.0 + scan_ir + 0.05) + b1_list + b2 + tile_test
            if tot < best[0]: best = (tot, p1, log2(max(float(sb_ceil), 1.0)), sb_ceil)
    return best


def verify_pt3d_descbk_calib_live(cal: dict, cells: dict[int, int]) -> dict:
    assert int(cal["n_lattices"]) == 64 and int(cal["discrete_3d_zero_fn_audit"]["total_fn"]) == 0 and int(cal["discrete_3d_zero_fn_audit"]["total_bf_hits"]) == 4072
    sR, pc654, max_rat = cal["summary_by_R"], cal["per_cell_pt3d_vs_fp2d"]["65.4"], 0.0
    for rk in ("40", "52", "64", "77", "90"):
        assert sR[rk]["all_strictly_below_env_747"] is True and float(sR[rk]["max_pt747_over_env"]) < 0.85
        max_rat = max(max_rat, float(sR[rk]["max_pt747_over_env"]))
        tot_live, _, _, _ = desc_sieve_cell_ir_bytes_dvor(int(rk), 65.4, cells[int(rk)], 7.47, 0.25, 1.0, 0.0)
        assert abs(tot_live - float(pc654[rk]["pt3d_rx747_ir"])) < 0.02
    return {"ok": True, "n_lattices": 64, "total_fn": 0, "max_pt747_over_env": round(max_rat, 4)}


def _det_5g_scap_max_w(LX: float, n1: float, iA_b: int, kA: int, mb: int, g_idx_tau: list[tuple[int, float]], w_m: list[float], s_m: list[float], s_cap: int) -> float:
    h = (n1 - LX) / float(mb); gs = sorted(g_idx_tau, key=lambda t: t[0])
    ks = [g[0] for g in gs] + [iA_b, mb]; taus = [g[1] for g in gs] + [gs[-1][1]]; G = len(gs)
    band_items = []
    for g in range(G + 1):
        grp: dict[int, list] = {}
        for k in range(ks[g], ks[g + 1]):
            sv = int(round(s_m[k]))
            if sv not in grp: grp[sv] = [k, w_m[k]]
            else: grp[sv][0] = min(grp[sv][0], k); grp[sv][1] = max(grp[sv][1], w_m[k])
        band_items.append(sorted([(sv, v[0], v[1]) for sv, v in grp.items()], key=lambda x: -x[0]))
    def _prune(pts):
        if len(pts) <= 1: return pts
        pts.sort(key=lambda x: (x[0], -x[1])); out, bw = [], -1.0
        for b, w in pts:
            if w > bw + 1e-18: out.append((b, w)); bw = w
        return out
    st: dict[tuple[int, int], list[tuple[float, float]]] = {(0, 0): [(0.0, 0.0)]}
    for sv, k_min, wk in band_items[G]:
        lo_b = LX + k_min * h
        if sv <= s_cap and lo_b <= taus[G - 1] + 1e-9: st.setdefault((0, sv), []).append((lo_b, wk))
    st = {k: _prune(v) for k, v in st.items()}
    for g in range(G - 1, -1, -1):
        tau_g = taus[g]
        for sv, k_min, wk in band_items[g]:
            lo_b = LX + k_min * h; nxt: dict[tuple[int, int], list[tuple[float, float]]] = {}
            for (cA, su), pts in st.items():
                for b_ab, w_ab in pts:
                    rem_b = tau_g - b_ab
                    if rem_b < -1e-9: continue
                    mc = min(kA - cA, (s_cap - su) // max(1, sv), int(floor((rem_b + 1e-9) / lo_b)))
                    for c in range(mc + 1): nxt.setdefault((cA + c, su + c * sv), []).append((b_ab + c * lo_b, w_ab + c * wk))
            st = {k: _prune(v) for k, v in nxt.items()}
        st = {k: v for k, pts in st.items() if (v := [(b, w) for b, w in pts if b <= tau_g + 1e-9])}
    return max((w for pts in st.values() for _, w in pts), default=0.0)


def eval_h5_pz_from_roots(
    boot_1_u: float, d_root_1_u: float, lam_min_24: float, max_em: float,
    s_cap: int, m_0: float, c_tilde: float, h_shot: float,
    p_floor_s: str, K_retry_ovr: int | None = None,
) -> dict:
    """Exact-Fraction 6-line stopped-visit q^{S_det} telescoping + H5-PZ second-moment renewal."""
    m0_f, ct_f, hs_f = Fr(f"{m_0:.6f}"), Fr(f"{c_tilde:.6f}"), Fr(f"{h_shot:.6f}")
    lam_f = Fr(int(round(lam_min_24 * 100)), 100)
    cu9 = lambda fr: Fr((fr.numerator * 10 ** 9 + fr.denominator - 1) // fr.denominator, 10 ** 9)
    fl6 = lambda fr: Fr((fr.numerator * 10 ** 6) // fr.denominator, 10 ** 6)
    shot_ub = cu9(hs_f / (m0_f * lam_f))
    kap_ub = shot_ub + ct_f
    p_pz_ub = cu9(kap_ub / (Fr(1) + kap_ub))
    em_ub = max(Fr(16, 10 ** 7), cu9(Fr(f"{max_em:.12f}")))
    p_slot_ub = p_pz_ub + em_ub
    q_f = Fr(1) - p_slot_ub
    if q_f <= 0: return {"feasible": False}
    a_min_f = fl6(q_f ** s_cap)
    if a_min_f <= 0: return {"feasible": False}
    p_floor_f = Fr(p_floor_s)
    req_sk2 = min(Fr(999999, 10 ** 6), p_floor_f + Fr(2, 10 ** 4))
    req_sk = (Fr(1) + req_sk2) / Fr(2)
    if K_retry_ovr is None:
        kr = max(1, int(ceil(log(float(Fr(1) - req_sk)) / log1p(-float(a_min_f)))))
        while (Fr(1) - a_min_f) ** kr > (Fr(1) - req_sk): kr += 1
    else:
        kr = int(K_retry_ovr)
    sk_f = Fr(1) - (Fr(1) - a_min_f) ** kr
    sk2_f = Fr(2) * sk_f - Fr(1)
    if sk2_f - Fr(1, 10 ** 6) < p_floor_f: return {"feasible": False}
    er_ub = float(cu9(sk_f / a_min_f))
    two_u_exact = log2(2.0 * er_ub * (boot_1_u + d_root_1_u))
    boot_u_exact = log2(2.0 * er_ub * boot_1_u)
    sub_u_exact = log2(2.0 * er_ub * d_root_1_u)
    return {
        "feasible": True, "m_0": m_0, "c_tilde": c_tilde, "H_shot": h_shot,
        "shot_ub": float(shot_ub), "kappa_ub": float(kap_ub), "p_pz_ub": float(p_pz_ub),
        "em_ub": float(em_ub), "p_slot_ub": float(p_slot_ub), "q_lb": float(q_f),
        "S_det": s_cap, "a_min": float(a_min_f), "K_retry": kr,
        "s_K_lb": floor(float(sk_f) * 1e8) / 1e8, "s_K2_lb": floor(float(sk2_f) * 1e8) / 1e8,
        "e_runs_ub": ceil(er_ub * 1e6) / 1e6,
        "boot_1_u_log2": round(log2(boot_1_u), 6), "D_root_1_u_log2": round(log2(d_root_1_u), 6),
        "boot_u_ub": ceil(boot_u_exact * 1e6) / 1e6, "sub_u_ub": ceil(sub_u_exact * 1e6) / 1e6,
        "two_u_ub": ceil(two_u_exact * 1e6) / 1e6, "two_u_chg": ceil((two_u_exact + 0.0005) * 1e4) / 1e4,
    }


def _is_prime(n: int) -> bool:
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p: return True
        if n % p == 0: return False
    d, s = n - 1, 0
    while (d & 1) == 0: d >>= 1; s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if not a: continue
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1: break
        else: return False
    return True


def _ev_mod(coeffs, s: int, q: int) -> int:
    acc, sp = 0, 1
    for c in coeffs: acc = (acc + c * sp) % q; sp = (sp * s) % q
    return acc


def _mul_h39_mod(a, b, q: int) -> list[int]:
    res = [0] * 15
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b): res[i + j] += ai * bj
    for d in range(14, 7, -1):
        c = res[d]
        if c:
            sh = d - 8
            res[sh] -= c; res[sh + 2] += 2 * c; res[sh + 3] -= 3 * c; res[sh + 4] -= 3 * c; res[sh + 5] += 3 * c; res[sh + 6] += 2 * c
    return [x % q for x in res[:8]]


def _norm_h39_mod(c, q: int) -> int:
    cur, M = [x % q for x in c], [[0] * 8 for _ in range(8)]
    for col in range(8):
        for row in range(8): M[row][col] = cur[row]
        if col < 7:
            hi = cur[7]; cur = [0] + cur[:7]
            if hi:
                cur[0] = (cur[0] - hi) % q; cur[2] = (cur[2] + 2 * hi) % q; cur[3] = (cur[3] - 3 * hi) % q
                cur[4] = (cur[4] - 3 * hi) % q; cur[5] = (cur[5] + 3 * hi) % q; cur[6] = (cur[6] + 2 * hi) % q
    det = 1
    for k in range(8):
        piv = next((i for i in range(k, 8) if M[i][k] % q != 0), -1)
        if piv < 0: return 0
        if piv != k: M[k], M[piv] = M[piv], M[k]; det = (-det) % q
        pv = M[k][k]; det = (det * pv) % q; inv = pow(pv, q - 2, q)
        for i in range(k + 1, 8):
            f = (M[i][k] * inv) % q
            if f:
                for j in range(k + 1, 8): M[i][j] = (M[i][j] - f * M[k][j]) % q
    return det


def _ev_deg72_mod(ab, side: str, q: int, u_val: int) -> int:
    a, b, w1 = [x % q for x in ab[:8]], [x % q for x in ab[8:]], [x % q for x in W1]
    a2, b2 = _mul_h39_mod(a, a, q), _mul_h39_mod(b, b, q)
    a3, b3 = _mul_h39_mod(a2, a, q), _mul_h39_mod(b2, b, q)
    if side == "f":
        a6, b6 = _mul_h39_mod(a3, a3, q), _mul_h39_mod(b3, b3, q)
        a9, b9 = _mul_h39_mod(a6, a3, q), _mul_h39_mod(b6, b3, q)
        a6b3, a3b6 = _mul_h39_mod(a6, b3, q), _mul_h39_mod(a3, b6, q)
        wt1 = _mul_h39_mod(w1, [(a3b6[i] - a6b3[i] - b9[i]) % q for i in range(8)], q)
        return _norm_h39_mod([(a9[i] + wt1[i]) % q for i in range(8)], q)
    wb3 = _mul_h39_mod(w1, b3, q)
    return _norm_h39_mod([(a3[i] - (u_val % q) * wb3[i]) % q for i in range(8)], q)


def verify_raw_cohorts_and_geom_live(tbl: dict, q_lb: float, s_cap: int, m0_billed: float, c_tilde_billed: float, h_shot: float) -> dict:
    """Recompute all q^(S-s)-weighted and unweighted discrete moments from raw per-visit/per-orbit
    integer rows (zero stored summary floats), verify exact Fraction pathwise stopped-visit telescoping across all
    204 BFS trees, and verify 381-bit U_BLS 1st-moment geometry witnesses (strictly scoped to 1st-moment geometry)."""
    ca = tbl["cohort_a_bfs204"]
    taus, Gs, L100 = ca["tau"], ca["G"], ca["Lam_an_x100"]
    assert int(ca["n_trees"]) == len(taus) == 204 and sum(taus) == len(Gs) == len(L100) == 485
    q_fr = Fr(f"{q_lb:.9f}")
    qn, qd = q_fr.numerator, q_fr.denominator
    Np, Dp = [1] * (s_cap + 1), [1] * (s_cap + 1)
    for k in range(1, s_cap + 1):
        Np[k] = Np[k - 1] * qn; Dp[k] = Dp[k - 1] * qd
    off, n_succ_trees = 0, 0
    sw = sw2 = sz = sz2 = sshot = 0.0
    for tau in taus:
        g_tree = [int(Gs[off + k]) for k in range(tau)]
        l_tree = [int(L100[off + k]) / 100.0 for k in range(tau)]
        off += tau
        T_stop = next((idx + 1 for idx, gv in enumerate(g_tree) if gv == 0), tau)
        tree_ok = all(gv > 0 for gv in g_tree)
        if tree_ok: n_succ_trees += 1
        lhs_i = Np[s_cap]
        for s_i in range(1, T_stop + 1):
            a_i = 1 if g_tree[s_i - 1] == 0 else 0
            lhs_i += Np[s_cap - s_i] * Dp[s_i - 1] * ((qd - qn) - qd * a_i)
        rhs_i = (Np[s_cap - T_stop] * Dp[T_stop]) if tree_ok else 0
        assert lhs_i == rhs_i and lhs_i <= (Dp[s_cap] if tree_ok else 0)
        for s_i, (gv, lv) in enumerate(zip(g_tree, l_tree), 1):
            w = q_lb ** (s_cap - s_i)
            z = gv / lv
            sw += w; sw2 += w * w; sz += w * z; sz2 += w * z * z; sshot += w * (gv / (lv * lv))
    ez_a = sz / sw
    vx_a = max(0.0, (sz2 / sw - ez_a * ez_a) * ((sw * sw) / (sw * sw - sw2)))
    ct_a = (vx_a - h_shot * (sshot / sw)) / (ez_a * ez_a)
    assert ez_a > m0_billed and ct_a < c_tilde_billed

    u_toy = int(ca["u"])
    assert len(ca["wits4"]) == 4
    for w in ca["wits4"]:
        q, s, t, sd, v = int(w["q"]), int(w["s"]), int(w["t"]), w["sd"], w["v"]
        assert _is_prime(q) and _ev_mod(H39, s, q) == 0
        wv = _ev_mod(W1, s, q)
        if sd == "f": assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
        else: assert (pow(t, 3, q) - u_toy * wv) % q == 0
        assert (_ev_mod(v[:8], s, q) - t * _ev_mod(v[8:], s, q)) % q == 0
        assert _ev_deg72_mod(v, sd, q, u_toy) == 0
        for p_ch in w["lpf"]:
            assert _is_prime(int(p_ch)) and int(p_ch) < q and _ev_deg72_mod(v, "f", int(p_ch), u_toy) == 0
        for p_ch in w["lpg"]:
            assert _is_prime(int(p_ch)) and int(p_ch) < q and _ev_deg72_mod(v, "g", int(p_ch), u_toy) == 0

    def _iid_moments(ms: list[int], ls_x100: list[int]) -> tuple[float, float]:
        n = len(ms)
        zs = [m / (lx / 100.0) for m, lx in zip(ms, ls_x100)]
        shs = [m / ((lx / 100.0) ** 2) for m, lx in zip(ms, ls_x100)]
        ez = sum(zs) / n
        vx = sum((z - ez) ** 2 for z in zs) / (n - 1)
        ct = (vx - h_shot * (sum(shs) / n)) / (ez * ez)
        assert ez > m0_billed and ct < c_tilde_billed
        return round(ez, 4), round(ct, 5)

    cb = tbl["cohort_b_hm400"]["cols_by_arm"]
    b_res = {}
    for fk in ("m_f1", "m_f2", "m_f3", "m_f4"):
        b_res[f"pooled_{fk}"] = _iid_moments([m for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1") for m in cb[a][fk]], [x for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1") for x in cb[a]["mu_f1_x100"]])
        b_res[f"d1_{fk}"] = _iid_moments([m for a in ("f_d1", "g_d1") for m in cb[a][fk]], [x for a in ("f_d1", "g_d1") for x in cb[a]["mu_f1_x100"]])
    for arm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
        b_res[f"arm_{arm}_m_f4"] = _iid_moments(cb[arm]["m_f4"], cb[arm]["mu_f1_x100"])

    cc = tbl["cohort_c_hm95"]["cols_by_arm"]
    c_res = {}
    for fk in ("F1", "F2", "F3", "F4"):
        c_res[f"pooled_{fk}"] = _iid_moments([m for a in cc for m in cc[a][f"m_{fk}"]], [x for a in cc for x in cc[a][f"mu_{fk}_x100"]])
        c_res[f"f_d1_{fk}"] = _iid_moments(cc["f_d1"][f"m_{fk}"], cc["f_d1"][f"mu_{fk}_x100"])

    gm = tbl["geom_381b_dvor_exp4"]
    assert gm["estimand_scope"] == "1st_moment_between_lattice_geometry_only"
    blob = lzma.decompress(base64.b85decode(gm["blob_b85"].encode("ascii")))
    mlen = struct.unpack_from("<I", blob, 0)[0]
    gd = json.loads(blob[4 : 4 + mlen].decode("utf-8"))
    assert int(gd["u"]) == U_BLS and int(gd["max_R"]) <= 90 and int(gd["n_rows"]) == 204
    off = 4 + mlen
    _dot16 = lambda u, v: sum(u[i] * sum(G8_T2_S32[i][k] * v[k] for k in range(8)) + u[8 + i] * sum(G8_T2_S32[i][k] * v[8 + k] for k in range(8)) for i in range(8))
    d1_sides = set()
    for w in gd["w4"]:
        lo, hi = blob[off : off + 256], blob[off + 256 : off + 512]; off += 512
        Bflat = [((z >> 1) ^ -(z & 1)) for z in (lo[k] | (hi[k] << 8) for k in range(256))]
        Bu = [Bflat[16 * i : 16 * (i + 1)] for i in range(16)]
        q, s, t, side = int(w["q"], 16), int(w["s"], 16), int(w["t"], 16), w["sd"]
        assert _is_prime(q) and _ev_mod(H39, s, q) == 0 and abs(bareiss_det(Bu)) == q
        dg, lam = [1] * 17, [[0] * 16 for _ in range(16)]
        for i in range(16):
            for j in range(i + 1):
                u = _dot16(Bu[i], Bu[j])
                for l in range(j): u = (dg[l + 1] * u - lam[i][l] * lam[j][l]) // dg[l]
                if j < i: lam[i][j] = u
                else: dg[i + 1] = u
            assert dg[i + 1] > 0 and all(abs(2 * lam[i][j]) <= dg[j + 1] for j in range(i))
            if i > 0: assert 10 * (dg[i + 1] * dg[i - 1] + lam[i][i - 1] ** 2) >= 9 * (dg[i] ** 2)
        for row in Bu:
            ap = [sum(row[k] * U_L_T2[k][j] for k in range(8)) for j in range(8)]
            bp = [sum(row[8 + k] * U_L_T2[k][j] for k in range(8)) for j in range(8)]
            assert (_ev_mod(ap, s, q) - t * _ev_mod(bp, s, q)) % q == 0
        if "p" in w:
            d1_sides.add(side); pr = w["p"]
            qp, sp, tp, psd, ab = int(pr["qp"], 16), int(pr["sp"], 16), int(pr["tp"], 16), pr["sd"], pr["ab"]
            assert _is_prime(qp) and q <= (4 * qp) // 5 < qp
            assert _ev_deg72_mod(ab, psd, qp, U_BLS) == 0 and _ev_deg72_mod(ab, side, q, U_BLS) == 0
    assert d1_sides == {"f", "g"}
    nr = 204
    c0 = blob[off : off + nr]; c2_lo = blob[off + 2 * nr : off + 3 * nr]; c2_hi = blob[off + 3 * nr : off + 4 * nr]
    assert off + 8 * nr == len(blob)
    f_r = [(c2_lo[i] | (c2_hi[i] << 8)) / 100.0 for i in range(nr) if c0[i] == 0]
    f_g = [(c2_lo[i] | (c2_hi[i] << 8)) / 100.0 for i in range(nr) if c0[i] == 1]
    g_r = [(c2_lo[i] | (c2_hi[i] << 8)) / 100.0 for i in range(nr) if c0[i] == 2]
    g_g = [(c2_lo[i] | (c2_hi[i] << 8)) / 100.0 for i in range(nr) if c0[i] == 3]

    return {
        "ok": True,
        "cohort_a_bfs204": {"n_trees": 204, "n_visits": 485, "n_succ_trees": n_succ_trees, "exact_pathwise_telescoping_residual_zero_all_204": True, "ez_w": round(ez_a, 4), "c_tilde_w_h12": round(ct_a, 5), "wits4_replayed": 4},
        "cohort_b_hm400": {"n_orbits": 400, "pooled_m_f4": b_res["pooled_m_f4"], "reached_d1_m_f4": b_res["d1_m_f4"]},
        "cohort_c_hm95": {"n_orbits": 40, "pooled_F4": c_res["pooled_F4"], "reached_f_d1_F4": c_res["f_d1_F4"]},
        "geom_381b_dvor_exp4": {"estimand_scope": "1st_moment_between_lattice_geometry_only", "n_ideals": 204, "witnesses_4_det_eq_q": True, "f_reach_over_gen_mean": round((sum(f_r) / len(f_r)) / (sum(f_g) / len(f_g)), 5), "g_reach_over_gen_mean": round((sum(g_r) / len(g_r)) / (sum(g_g) / len(g_g)), 5)},
    }
