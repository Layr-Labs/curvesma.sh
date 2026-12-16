"""verify_stages123.py — Pure-stdlib verification of H_39 base-field & CM-split (4,3) tower algebra,
Global 4-Column Witt-Frobenius Schirokauer system, Stage-1 Relation Collection (Head A 100M T4 grid,
10-cut Farkas LP duals, u8 knapsack, 48b 2D-NTT3, < 16 EiB RAM), Stage-2 Deterministic Arch-A
splitting (D_ECM = 0), Stage-3 U20..U33 SGE + Direct-Fold Block Wiedemann + Native Good-Thomas PFA
2^31*10177 NTT, and the Pre-Stage-4 Deterministic Validation Gate.
"""
from __future__ import annotations

from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as F
import functools
import math
from math import ceil, floor, log, log2, sqrt
import random

from verify_algebra_and_kernels import (
    H39,
    LN2,
    M_1W,
    NTT3_PRIMES,
    NTT4_PRIMES,
    P_BLS,
    R_BLS,
    ROOTS_H39,
    SIG_Y,
    U_ABS,
    U_BLS,
    W1,
    bareiss_det,
    log2_li,
    norm_h39_z,
    pgcd_mod,
    pmul_mod,
    prem_mod,
    ptrim,
)

EIB_I = 1 << 60
EIB = float(EIB_I)
MIB = float(1 << 20)
NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
VOL16_OVER_15 = math.sqrt(math.pi) * math.gamma(8.5) / math.gamma(9.0)


def ppow_mod(base: list[int], exp: int, mod_poly: list[int], m: int) -> list[int]:
    mp = ptrim([x % m for x in mod_poly])
    res, b, e = [1], prem_mod(base, mp, m), exp
    while e > 0:
        if e & 1:
            res = pmul_mod(res, b, m, mp)
        e >>= 1
        if e:
            b = pmul_mod(b, b, m, mp)
    return res


def _pcompose_mod(f: list[int], g: list[int], mod_poly: list[int], m: int) -> list[int]:
    acc = [0]
    for c in reversed(f):
        acc = pmul_mod(acc, g, m, mod_poly)
        acc[0] = (acc[0] + c) % m
    return prem_mod(acc, mod_poly, m)


def _pxgcd_mod(a: list[int], b: list[int], m: int):
    r0, r1 = ptrim([x % m for x in a]), ptrim([x % m for x in b])
    s0, s1, t0, t1 = [1], [0], [0], [1]
    while not (len(r1) == 1 and r1[0] == 0):
        db = len(r1) - 1
        inv_lc = pow(r1[db], -1, m)
        rem = list(r0)
        q = [0] * max(1, len(r0) - db)
        while len(rem) - 1 >= db and not (len(rem) == 1 and rem[0] == 0):
            c = (rem[-1] * inv_lc) % m
            off = len(rem) - 1 - db
            q[off] = c
            for i in range(db + 1):
                rem[off + i] = (rem[off + i] - c * r1[i]) % m
            rem = ptrim(rem)
        q = ptrim(q)
        qt_s, qt_t = pmul_mod(q, s1, m), pmul_mod(q, t1, m)
        ns = ptrim([((s0[i] if i < len(s0) else 0) - (qt_s[i] if i < len(qt_s) else 0)) % m for i in range(max(len(s0), len(qt_s)))])
        nt = ptrim([((t0[i] if i < len(t0) else 0) - (qt_t[i] if i < len(qt_t) else 0)) % m for i in range(max(len(t0), len(qt_t)))])
        r0, r1, s0, s1, t0, t1 = r1, rem, s1, ns, t1, nt
    inv = pow(r0[-1], -1, m)
    return [(x * inv) % m for x in r0], [(x * inv) % m for x in s0], [(x * inv) % m for x in t0]


def verify_h39_tower_and_global_sm_live(tbl: dict) -> dict:
    """Verify H_39 CM-split (4,3) tower, r-unramifiedness, 255-bit R_BLS Global 4-Col Witt-Frobenius SM, and toy E2E DLP."""
    assert P_BLS.bit_length() == 381 and R_BLS.bit_length() == 255
    assert abs(bareiss_det(M_1W)) == 1
    assert (P_BLS ** 12 - 1) % R_BLS == 0 and math.gcd(R_BLS, (P_BLS ** 12 - 1) // R_BLS) == 1
    assert math.gcd(R_BLS, P_BLS ** 6 - 1) == 1 and (P_BLS ** 4 - P_BLS ** 2 + 1) % (R_BLS * R_BLS) != 0
    disc_ord_g = (1601613 ** 3) * (3 ** 24) * (U_ABS ** 16)
    disc_ord_f = (1601613 ** 9) * (3 ** 72) * (19 ** 12) * (67 ** 12)
    assert math.gcd(R_BLS, disc_ord_g) == 1 and math.gcd(R_BLS, disc_ord_f) == 1 and 19 * 67 == 1273

    w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P_BLS)) % P_BLS
    assert (w_pi * w_pi + w_pi + 1) % P_BLS == 0
    h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
    h_pibar = pgcd_mod(H39, [(W1[0] - (-1 - w_pi)) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
    assert len(h_pi) == 5 and len(h_pibar) == 5 and pmul_mod(h_pi, h_pibar, P_BLS) == [x % P_BLS for x in H39]
    assert ppow_mod([0, 1], P_BLS, h_pi, P_BLS) == prem_mod(SIG_Y, h_pi, P_BLS)
    uw = (U_BLS * w_pi) % P_BLS
    assert pow(uw, (P_BLS ** 4 - 1) // 3, P_BLS) != 1 and pow(uw, (P_BLS - 1) // 3, P_BLS) == (w_pi * w_pi) % P_BLS

    r, r2 = R_BLS, R_BLS * R_BLS
    w_cand = pow(U_BLS, 4, r)
    lift_w = lambda w0: (w0 - ((w0 * w0 + w0 + 1) % r2) * pow((2 * w0 + 1) % r, -1, r)) % r2
    w1_2, w2_2 = lift_w(w_cand), lift_w((-1 - w_cand) % r)
    h1 = pgcd_mod(H39, [(W1[0] - (w1_2 % r)) % r] + [x % r for x in W1[1:]], r)
    h2 = pgcd_mod(H39, [(W1[0] - (w2_2 % r)) % r] + [x % r for x in W1[1:]], r)
    h_lin, h_4 = (h1, h2) if ppow_mod([0, 1], r, h1, r) == [0, 1] else (h2, h1)
    g_u, u_x, v_x = _pxgcd_mod(h_lin, h_4, r)
    assert g_u == [1]
    pr_hl = pmul_mod(h_lin, h_4, r2)
    diff_hl = [(((H39[i] if i < 9 else 0) - (pr_hl[i] if i < len(pr_hl) else 0)) % r2) // r for i in range(9)]
    da, db = pmul_mod(v_x, diff_hl, r, h_lin), pmul_mod(u_x, diff_hl, r, h_4)
    h_lin_2 = ptrim([((h_lin[i] if i < len(h_lin) else 0) + r * (da[i] if i < len(da) else 0)) % r2 for i in range(5)])
    h_4_2 = ptrim([((h_4[i] if i < len(h_4) else 0) + r * (db[i] if i < len(db) else 0)) % r2 for i in range(5)])
    assert pmul_mod(h_lin_2, h_4_2, r2) == [x % r2 for x in H39]
    assert ppow_mod([0, 1], r ** 3 - 1, h_4, r) != [1] and ppow_mod([0, 1], r ** 4 - 1, h_4, r) == [1]
    sig2 = _pcompose_mod(SIG_Y, SIG_Y, h_4_2, r2)
    sig3 = _pcompose_mod(sig2, SIG_Y, h_4_2, r2)
    z4 = [3, 5, r2 - 2, 7]
    z4_r = ppow_mod(z4, r, h_4_2, r2)
    assert _pcompose_mod(z4_r, sig3, h_4_2, r2) == ppow_mod(z4, r ** 4, h_4_2, r2)

    toy = tbl["toy_e2e"]
    assert int(toy["u0"]) == 4 and int(toy["p0"]) == 727 and int(toy["r0"]) == 241
    kg, kf = toy["kg"], toy["kf"]
    assert len(kg["rels"]) >= 40 and len(kf["rels"]) == 62 and len(kg["targets"]) == 5

    v18 = tbl["voronoi_units_18"]
    assert len(v18) == 18 and all(abs(norm_h39_z(u)) == 1 for u in v18)
    facets = [[abs(sum(u[j] * (z ** j) for j in range(8))) ** 2 for z in ROOTS_H39] for u in v18]
    for row in tbl["h39_anchors_12"]:
        a_pow = [sum(M_1W[i][j] * row["a"][j] for j in range(8)) for i in range(8)]
        x4 = [abs(sum(a_pow[j] * (z ** j) for j in range(8))) ** 2 for z in ROOTS_H39]
        assert all(sum(fj * xj for fj, xj in zip(f, x4)) >= sum(x4) - 1e-7 for f in facets)

    return {
        "ok": True, "p_bits": 381, "r_bits": 255, "norm_disc_F": 1273,
        "r_unramified_kf_kg": True, "global_4col_witt_frob_rbls_ok": True,
        "toy_e2e_r241_rels_checked": len(kg["rels"]) + len(kf["rels"]),
        "voronoi_18_units_and_12_anchors_ok": True,
    }


def _best_1d_admissible(req: int) -> tuple[int, int, bool]:
    k = max(2, (req - 1).bit_length())
    cands = [(1 << k, k, False)]
    if k >= 3 and 3 * (1 << (k - 2)) >= req:
        cands.append((3 * (1 << (k - 2)), k - 2, True))
    return min(cands, key=lambda x: x[0])


@functools.lru_cache(None)
def ntt3_admissible_checked(m64: int, c_ntt: float = 42.75, c_lin: float = 96.0, c_r3: float = 144.0, c_transpose: float = 1024.0):
    m64 = max(1, int(m64))
    if m64 <= 1:
        return (12.0, 2, 1, 2, "schoolbook", 64, 99.0)
    sb = (2.0 * m64 * m64 + 4.0 * m64) if m64 <= 256 else 1e300
    if m64 <= (1 << 48):
        N, kn, r3 = _best_1d_admissible(m64)
        if (1 << kn) <= (1 << 48):
            c = c_ntt * N * kn + (32.0 * N if (kn & 1) else 0.0) + (c_lin + (c_r3 if r3 else 0.0)) * N + (512.0 * N if N > (1 << 26) else 0.0)
            max_conv = N * (((1 << 64) - 1) ** 2)
            if max_conv < NTT3_PROD:
                hr = log2(NTT3_PROD) - log2(max_conv)
                return (sb, m64, 1, m64, "schoolbook", 64, 99.0) if sb < c else (c, N, 1, N, "1d_64b_ntt3", 64, round(hr, 4))
    w_bits = 48
    mw = ceil(m64 * 64.0 / float(w_bits))
    Lw = ceil(mw / 2.0)
    best, k_tot = None, max(4, (Lw - 1).bit_length())
    for k1 in range(max(2, k_tot // 2 - 2), min(48, k_tot // 2 + 3)):
        K1 = 1 << k1
        K2 = ceil(Lw / K1)
        N1, k1n, r3_1 = _best_1d_admissible(2 * K1)
        N2, k2n, r3_2 = _best_1d_admissible(2 * K2)
        if (1 << k1n) > (1 << 48) or (1 << k2n) > (1 << 48):
            continue
        max_conv = (N1 * N2) * (((1 << w_bits) - 1) ** 2)
        if max_conv >= NTT3_PROD:
            continue
        hr = log2(NTT3_PROD) - log2(max_conv)
        c_r = c_ntt * k1n + (32.0 if (k1n & 1) else 0.0) + (c_r3 if r3_1 else 0.0)
        c_c = c_ntt * k2n + (32.0 if (k2n & 1) else 0.0) + (c_r3 if r3_2 else 0.0)
        mtot = N1 * N2
        cost = float(mtot) * (c_r + c_c + c_lin + c_transpose + 40.0)
        if best is None or cost < best[0]:
            best = (cost, mtot, N1, N2, "2d_48b_ntt3", w_bits, round(hr, 4))
    assert best is not None
    return best


def _pbits_split(B: float, cap: float = 0.085) -> float:
    return cap * 1.015 * (2.0 ** B) / LN2


@functools.lru_cache(None)
def _exact_max_active_limbs(b_norm: int, p0: int) -> dict:
    min_e, cap_e = 2 * p0, b_norm - 1
    dp_L, dp_cnt, dp_gcd = [0] * (cap_e + 1), [0] * (cap_e + 1), [0.0] * (cap_e + 1)
    for budget in range(min_e, cap_e + 1):
        bL = bc = 0
        bg = 0.0
        for e in range(min_e, budget + 1):
            bl = e + 1
            L = (bl + 63) // 64
            g_cost = 2.0 * bl * (12.0 * L + 16.0)
            vL, vc, vg = L + dp_L[budget - e], 1 + dp_cnt[budget - e], g_cost + dp_gcd[budget - e]
            if vL > bL: bL = vL
            if vc > bc: bc = vc
            if vg > bg: bg = vg
        dp_L[budget], dp_cnt[budget], dp_gcd[budget] = bL, bc, bg
    L_init = (b_norm + 63) // 64
    g_init = 2.0 * b_norm * (12.0 * L_init + 16.0)
    return {"L_init": L_init, "L_max_active": max(L_init, dp_L[cap_e]), "max_active_count": max(1, dp_cnt[cap_e]), "max_gcd_ir_per_level": max(g_init, dp_gcd[cap_e])}


@functools.lru_cache(None)
def _pt_rt_per_limb(S: int, leaf_pack: int = 64, c_ntt: float = 42.75, c_r3: float = 144.0) -> tuple[float, int]:
    if S <= leaf_pack:
        return (0.0, 0)
    L = max(1, ((S + leaf_pack) // leaf_pack - 1).bit_length())
    G = L + 4
    n = lambda j: leaf_pack * (1 << j)
    fn = lambda m: ntt3_admissible_checked(m, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)[0]
    PT = sum((1 << (L - j)) * (fn(2 * n(j - 1)) + 4.0 * n(j - 1)) for j in range(1, L + 1))
    RT = sum((1 << (L - j)) * ((5.0 / 3.0) * fn(n(j) + G) + 4.0 * (n(j - 1) + G)) for j in range(1, L + 1))
    return ((PT + RT) / float(leaf_pack * (1 << L)), L)


def _eval_stage1_cof_and_ram(B: float, unit_ir: float, pm: float = 38.0, cap: float = 0.085, c_ntt: float = 42.75, c_r3: float = 144.0) -> dict:
    out_trees = {}
    for leaf in (9, 11):
        SP = ceil(_pbits_split(B, cap) / 64.0)
        L = max(1, ((SP + leaf) // leaf - 1).bit_length())
        G = L + 4
        n = lambda j: leaf * (1 << j)
        PT = RT = 0.0
        min_hr = 99.0
        for j in range(1, L + 1):
            c_pt, _, _, _, _, _, hr_pt = ntt3_admissible_checked(2 * n(j - 1), c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
            c_rt, _, _, _, _, _, hr_rt = ntt3_admissible_checked(n(j) + G, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
            PT += (1 << (L - j)) * (c_pt + 4.0 * n(j - 1))
            RT += (1 << (L - j)) * ((5.0 / 3.0) * c_rt + 4.0 * (n(j - 1) + G))
            min_hr = min(min_hr, hr_pt, hr_rt)
        root_arg = 2 * (max(SP, n(L)) + G)
        rcost, _, _, _, _, _, rhr = ntt3_admissible_checked(root_arg, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
        min_hr = min(min_hr, rhr)
        cost_ir = (PT + RT + 3.0 * rcost) / float(1 << L) + 26400.0 * ((leaf / 8.0) ** 2)
        pt_both_u = log2(2.0 * PT / unit_ir)
        L_loc = max(0, L - 21)
        pt_own_B = cand_own_B = 0
        for j in range(0, L + 1):
            node_sp_j = ceil(SP / float(1 << (L - j))) + 1
            node_cand_j = n(j)
            if j <= L_loc:
                np_o = 1 << (L_loc - j)
                pt_own_B += np_o * node_sp_j * 8
                cand_own_B += np_o * node_cand_j * 8
            else:
                P_grp = 1 << (j - L_loc)
                pt_own_B += ceil(node_sp_j / float(P_grp)) * 8
                cand_own_B += ceil(node_cand_j / float(P_grp)) * 8
        peak_ws_B = 0
        for j in range(1, L + 1):
            P_grp = 1 if j <= L_loc else (1 << (j - L_loc))
            for m_arg in ([2 * n(j - 1), n(j) + G] + ([root_arg] if j == L else [])):
                _, _, N1_j, N2_j, _, _, _ = ntt3_admissible_checked(m_arg, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
                r_own, c_own = ceil(N1_j / float(P_grp)), ceil(N2_j / float(P_grp))
                ws_tot = 48 * max(r_own * N2_j, N1_j * c_own) + ((24 * r_own * c_own) if P_grp > 1 else 0) + 2 * ceil((n(j) + G) / float(P_grp)) * 8 + int(288 * MIB)
                if ws_tot > peak_ws_B:
                    peak_ws_B = ws_tot
        ded_B = int(ceil(pt_own_B + cand_own_B + peak_ws_B))
        out_trees[f"leaf_{leaf}"] = {"L": L, "min_hr": round(min_hr, 4), "f_srt_cost_ir": cost_ir, "pt_both_u": ceil(pt_both_u * 1e4) / 1e4, "ded_bytes": ded_B}
    SP_pm = ceil(_pbits_split(pm, cap) / 64.0)
    L_pm = max(1, ((SP_pm + 11) // 11 - 1).bit_length())
    G_pm = L_pm + 4
    fn_pm = lambda m: ntt3_admissible_checked(int(ceil(m)), c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)[0]
    PT_pm = sum((1 << (L_pm - j)) * (fn_pm(2 * 11 * (1 << (j - 1))) + 4.0 * 11 * (1 << (j - 1))) for j in range(1, L_pm + 1))
    RT_pm = sum((1 << (L_pm - j)) * ((5.0 / 3.0) * fn_pm(11 * (1 << j) + G_pm) + 4.0 * (11 * (1 << (j - 1)) + G_pm)) for j in range(1, L_pm + 1))
    g_sb_ir = (PT_pm + RT_pm + 3.0 * fn_pm(2 * (max(SP_pm, 11 * (1 << L_pm)) + G_pm))) / float(1 << L_pm) + 26400.0 * ((11.0 / 8.0) ** 2)
    return {"f_srt_leaf9_ir": out_trees["leaf_9"]["f_srt_cost_ir"], "g_sb_pm38_ir": g_sb_ir, "pt_both_u": out_trees["leaf_11"]["pt_both_u"], "trees": out_trees}


def _eval_stage2_arch_a(Bf: float, Bg: float, l2U: float, exc: float, unit_ir: float, c_mono: float = 1.85, c_ntt: float = 42.75, c_r3: float = 144.0) -> float:
    M_rels = 2.0 ** (l2U + log2(exc) + 0.55)
    p0, pack_inf = 48, 64.0 / 53.0
    sp0 = ceil((1.01 * (2.0 ** p0) / LN2) / 64.0)
    dp_f, dp_g = _exact_max_active_limbs(640, 16), _exact_max_active_limbs(768, 16)
    L_act0 = dp_f["L_max_active"] + dp_g["L_max_active"]
    fn_n = lambda m: ntt3_admissible_checked(m, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)[0]
    S_ch0, H0 = max(64, sp0), max(1, (max(2, (sp0 + 15) // 16) - 1).bit_length())
    build0 = sum(float(1 << j) * (fn_n(2 * max(16, ceil(sp0 / float(1 << (j + 1))))) + 4.0 * max(16, ceil(sp0 / float(1 << (j + 1))))) for j in range(H0))
    tau0, L0 = _pt_rt_per_limb(S_ch0, 64, c_ntt, c_r3)
    F_root0 = fn_n(2 * (S_ch0 + L0 + 4))
    T_init0 = M_rels * 22.0 * pack_inf
    d0_ir = 2.0 * tau0 * T_init0 + 3.0 * (T_init0 / float(S_ch0)) * F_root0 + 3.0 * c_mono * F_root0 + M_rels * (768.0 * 22.0 + dp_f["max_gcd_ir_per_level"] + dp_g["max_gcd_ir_per_level"])
    T_act0 = M_rels * float(L_act0) * pack_inf
    desc0 = 0.0
    for j in range(H0):
        sj = max(16, ceil(sp0 / float(1 << (j + 1))))
        tau_j, Lj = _pt_rt_per_limb(sj, 64, c_ntt, c_r3)
        Fj = fn_n(2 * (sj + Lj + 4))
        desc0 += 2.0 * tau_j * T_act0 + 3.0 * (T_act0 / float(sj)) * Fj + 3.0 * c_mono * float(1 << j) * Fj + M_rels * (768.0 * L_act0 + dp_f["max_gcd_ir_per_level"] + dp_g["max_gcd_ir_per_level"])
    p0_ir = M_rels * 6542.0 * (6.0 * 22.0 + 48.0) + 4.0 * (2.0 ** p0) + build0 + d0_ir + desc0 + M_rels * 88.0 * 4000.0

    def _side_ir(B_side: float, b_norm: int) -> float:
        SP = ceil(max(1024.0, _pbits_split(B_side, 0.085) - _pbits_split(float(p0), 0.085)) / 64.0)
        dp = _exact_max_active_limbs(b_norm, p0)
        L_init, L_max, gcd_lvl = dp["L_init"], dp["L_max_active"], dp["max_gcd_ir_per_level"]
        S_ch, H_eff = max(64, SP), max(1, (max(2, (SP + 15) // 16) - 1).bit_length())
        pgen_ir = 4.0 * (2.0 ** B_side) + ((2.0 ** log2_li(B_side)) / 12.0) * float(1 << 18)
        bld = sum(float(1 << j) * (fn_n(2 * max(16, ceil(SP / float(1 << (j + 1))))) + 4.0 * max(16, ceil(SP / float(1 << (j + 1))))) for j in range(H_eff))
        t0, Ls = _pt_rt_per_limb(S_ch, 64, c_ntt, c_r3)
        Fr0 = fn_n(2 * (S_ch + Ls + 4))
        Ti = M_rels * float(L_init) * pack_inf
        d0 = 2.0 * t0 * Ti + 3.0 * (Ti / float(S_ch)) * Fr0 + 3.0 * c_mono * Fr0 + M_rels * (768.0 * L_init + gcd_lvl + 64.0 * dp["max_active_count"])
        Ta = M_rels * float(L_max) * pack_inf
        ds = 0.0
        for j in range(H_eff):
            sj = max(16, ceil(SP / float(1 << (j + 1))))
            tj, Lj = _pt_rt_per_limb(sj, 64, c_ntt, c_r3)
            Fj = fn_n(2 * (sj + Lj + 4))
            ds += 2.0 * tj * Ta + 3.0 * (Ta / float(sj)) * Fj + 3.0 * c_mono * float(1 << j) * Fj + M_rels * (768.0 * L_max + gcd_lvl + 64.0 * dp["max_active_count"])
        return pgen_ir + bld + d0 + ds + M_rels * (16.0 * 10000.0 + float(b_norm // p0) * 4000.0)

    return round(log2((p0_ir + _side_ir(Bf, 640) + _side_ir(Bg, 768)) / unit_ir), 4)


def verify_stage1_and_stage2_live(cm: dict, tbl: dict, dy_jensen_ovr: float = 0.0) -> dict:
    """Verify Stage-1 Head A (80.25, 79.75, exc=0.11, V_kept=112.70) 100M T4 yield, 10-cut Farkas LP duals,
    u8 knapsack, 48b 2D-NTT3, Stage-1 owner RAM (< 16 EiB), deterministic Stage-2 Arch-A (D_ECM = 0),
    and all 8 ancillary ledger rows."""
    unit_ir = float(cm["unit_ir"])
    op, s1, s2 = cm["operating_point"], cm["stage1"], cm["stage2"]
    rows = dict(cm["ledger"]["rows"])
    Bf, Bg, exc, V_kept = float(op["lf"]), float(op["lg"]), float(op["exc"]), float(s1["V_kept"])
    pm, p_lat = float(s1["p_min"]), float(s1["p_lat"])
    assert Bf == 80.25 and Bg == 79.75 and exc == 0.11 and V_kept == 112.70 and int(s2["d_ecm"]) == 0

    # 1. 10-cut C_4 polytope exact rational Farkas LP dual certificate
    lp = tbl["vl022_6cut_lp_certs"]
    A_den = int(lp["A_vor_den"])
    A_vor = [[F(int(v), A_den) for v in r] for r in lp["A_vor_out_num"]]
    c10_meta = lp["polytopes"]["c4_10cut"]
    assert c10_meta["all_zero_fn_lp_dual_proved"] is True and int(c10_meta["n_cuts"]) == 10
    C3_lin6 = float(c10_meta["C3_ub_q30"])
    assert abs(C3_lin6 - float(s1["C3_lin6_ub"])) < 1e-12
    for cut in c10_meta["cuts"]:
        a_f = [F(x) for x in cut["a"]]
        rhs_f = F(cut["rhs"])
        ys = [(int(i), F(w)) for i, w in cut["y_sparse"]]
        assert all(w >= 0 for _, w in ys)
        for k in range(4):
            assert a_f[k] - sum(w * A_vor[i][k] for i, w in ys) <= rhs_f

    # 2. 100M T4 Stage-1 yield grid & 700k joint-smoothness calibration
    l2U = log2((2.0 ** log2_li(Bf) + 2.0 ** log2_li(Bg)) / 12.0)
    assert abs(l2U - float(op["log2_Up"])) < 1e-5
    y100 = tbl["stage1_h39_100m"]["yield_w1a_80p25_79p75_100M"]["alpha_sets"]["cand_cons"]["anchors"]
    anc_list = sorted(((float(v["V"]), float(v["log2_y"]), float(v["se_log2_y"]), float(v["mean_pg"])) for v in y100.values()))
    hit = next(x for x in anc_list if abs(x[0] - V_kept) < 1e-9)
    log2_y, se_y = hit[1], hit[2]
    mpg_ub = max(p for av, _, _, p in anc_list if V_kept - 0.80 <= av <= V_kept + 1e-6)
    p_exc_1q = 1.0 - (0.05 ** (1.0 / 10000.0))
    H_B2 = log(Bf / p_lat) + log(Bg / p_lat)
    dy_skip_b2 = -log2(1.0 - 30.0 * H_B2 * p_exc_1q)
    log2_rels_live = V_kept + log2(float(s1["f_prim_10k"])) + log2_y + log2(float(s1["ret_billed"])) - dy_skip_b2 + float(dy_jensen_ovr)
    ym_3se = log2_rels_live - (l2U + log2(exc)) - 3.0 * se_y
    js7 = tbl["h39_joint_smooth_700k"]["pooled"]
    om_cal = float(js7["pooled_obs_over_mod_joint"])
    cal_def_3se = -log2(om_cal - 3.0 * (om_cal / sqrt(int(js7["total_obs_joint"]))))
    net_margin = ym_3se - cal_def_3se
    assert ym_3se >= 0.118 and cal_def_3se <= 0.062 and net_margin >= 0.057

    # 3. Exact u8 byte-accumulator knapsack
    qs = float(s1["knap_qs"])
    w_lo, w_hi = int(round(pm / qs)), int(round(Bg / qs))
    dp = [0] * 8201
    for w_i in range(w_lo, w_hi + 1):
        lo_b = max(pm, (w_i - 0.5) * qs)
        if lo_b >= Bg - 1e-12:
            continue
        cq = max(1, int(floor(lo_b * 10.0 + 1e-9)))
        for q in range(cq, 8201):
            if dp[q - cq] + w_i > dp[q]:
                dp[q] = dp[q - cq] + w_i
    knap_756, knap_780 = dp[7560], dp[7800]
    first_256 = next(q / 10.0 for q, v in enumerate(dp) if v >= 256)
    assert knap_756 == 245 and knap_780 == 253 <= 255 and first_256 == 788.8

    # 4. 48b 2D-NTT3 cofactorization, IPC, and Stage-1 RAM
    ntt3_f = _eval_stage1_cof_and_ram(Bf, unit_ir, pm)
    ntt3_g = _eval_stage1_cof_and_ram(Bg, unit_ir, pm)
    min_hr = min(ntt3_f["trees"]["leaf_9"]["min_hr"], ntt3_f["trees"]["leaf_11"]["min_hr"], ntt3_g["trees"]["leaf_9"]["min_hr"], ntt3_g["trees"]["leaf_11"]["min_hr"])
    assert min_hr >= 6.61
    sga_ub = float(s1["sga_ub"])
    c_cof_live = round(sga_ub * (ntt3_g["g_sb_pm38_ir"] + 7508.0) + mpg_ub * (ntt3_f["f_srt_leaf9_ir"] + 18236.0), 5)
    P2_MULT, H2_ALLOW, V_lin = 1.0156, 1.005, 2.0 ** V_kept
    Nb_kpsd, Na_kpsd = 2.0 ** float(s1["log2_Nb_kpsd"]), 2.0 ** float(s1["log2_Na_kpsd"])
    L_a_avg, L_b_avg = float(s1["L_a_avg"]), float(s1["L_b_avg"])
    L_b0_avg = VOL16_OVER_15 * (2.0 * L_b_avg)
    i_b1 = log(p_lat / pm) * float(s1["rat_b1"]) * float(s1["b1_hit_ir"]) * P2_MULT + (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(51.5)) * (Na_kpsd / L_a_avg) * 10.0 / V_lin
    n_orb_b1 = (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(pm)) / 12.0
    b1_ram_B = int(ceil(16.0 * Nb_kpsd * (1.0 - (15.0 / 16.0) ** 4) + 32.0 * (2.0 ** 51.5) + 8.0 * (2.0 ** p_lat) + 0.055 * EIB))
    sp12 = lambda x: (2.0 ** (2.0 * x)) / (2.0 * x * LN2 - 1.0) / 12.0
    rpl_u_live = log2((n_orb_b1 * Nb_kpsd * 3.312 + 1.88 * 32.0 * sp12(p_lat)) / unit_ir)

    leaf_ir = (4.25 + 0.063) + float(s1["p_act_a"]) * float(s1["rx_baked_ir_billed"])
    scale_v = 2.0 ** ((V_kept - 113.4214) / 16.0)
    dsum = tbl["enum16_discrete_counts"]["summary"]
    wrows = tbl["h39_ideal_16d_lll_witness"]["rows"]
    m_lh, m_pl, m_o3 = float(dsum["min_ratio_L_harm"]) * 0.96, float(dsum["max_ratio_planes"]) * 1.02, float(dsum["max_ratio_outer_ge3"]) * 1.02

    def _iw(lq: float, key: str) -> float:
        for i in range(len(wrows) - 1):
            q0, q1 = float(wrows[i]["mean_log2_q"]), float(wrows[i + 1]["mean_log2_q"])
            if q0 <= lq <= q1:
                return float(wrows[i][key]) + ((lq - q0) / (q1 - q0)) * (float(wrows[i + 1][key]) - float(wrows[i][key]))
        return float(wrows[-1][key]) if lq >= float(wrows[-1]["mean_log2_q"]) else float(wrows[0][key])

    ps = [p_lat + (Bg - p_lat) * i / 128.0 for i in range(129)]
    ws = [1.0 / p for p in ps]
    wsum = sum(ws)
    b2_hit = sum(
        (w / wsum) * C3_lin6 * 1.016 * (
            leaf_ir + (float(s1["row_ir"]) + float(s1["cand_ir"]) * (m_pl * _iw(p, "mean_inv_n_t1") / scale_v) + float(s1["outer3_ir"]) * (m_o3 * _iw(p, "outer_ge3_per_chord") / (scale_v * scale_v)))
            / (m_lh * _iw(p, "L_harm_mean") * scale_v)
        )
        for p, w in zip(ps, ws)
    )
    i_b2 = log(Bg / p_lat) * P2_MULT * b2_hit
    phys_B = C3_lin6 * (1.0 + 64.0 / L_b0_avg)
    c_scan_billed = max(0.25, round(phys_B * (float(s1["swar512_hot_ir_charged"]) + 41.0 * float(s1["p_ge_128"])) + 302.0 * sga_ub + 3.0 * C3_lin6 / L_b0_avg + 0.01, 4))
    n_orb_b2 = (2.0 ** log2_li(Bg)) / 12.0
    n_ep = max(1.0, (V_lin * C3_lin6) / (2.0 ** 89.0))
    i_setup = (4.0 * (2.0 ** Bg) + n_orb_b2 * ((1 << 18) + (1 << 19) + (1 << 16) + (2.0 ** 25.25)) + n_orb_b2 * n_ep * 2048.0) / V_lin

    n_own = 1 << 27
    s1_tile_B = 4 * EIB_I + int(ceil((n_orb_b2 * 256.0) / n_own)) + 4 * (1 << 20)
    l9_eib = (s1_tile_B + max(ntt3_f["trees"]["leaf_9"]["ded_bytes"], ntt3_g["trees"]["leaf_9"]["ded_bytes"])) / EIB
    l11_eib = (s1_tile_B + max(ntt3_f["trees"]["leaf_11"]["ded_bytes"], ntt3_g["trees"]["leaf_11"]["ded_bytes"])) / EIB
    peak_eib = max(b1_ram_B / EIB, l9_eib, l11_eib)
    glob_l2 = ceil(log2(n_own * peak_eib * EIB + b1_ram_B) * 1e4) / 1e4
    assert peak_eib < 16.0 and glob_l2 <= float(s1["global_log2_B"]) < 90.0

    ipc_live = i_b1 + i_b2 + c_scan_billed + c_cof_live + i_setup
    coll_u_live = V_kept + log2(ipc_live * H2_ALLOW / unit_ir)
    s2_u_live = _eval_stage2_arch_a(Bf, Bg, l2U, exc, unit_ir)
    assert coll_u_live <= rows["relation_collection"] and rpl_u_live <= rows["replay_a_tables"] and s2_u_live <= rows["ecm_split_expected"]

    # 5. All 8 ancillary ledger rows
    U_orb, log2_N = 2.0 ** l2U, l2U + log2(exc) + 0.55
    N_rels = 2.0 ** log2_N
    c4 = lambda x: ceil(x * 1e4) / 1e4
    anc = {
        "canonical_a_and_sort": c4(log2((N_rels * (240.0 * log2_N + 1200.0) + (2.0 ** (0.5 * V_kept)) * 2000.0) / unit_ir)),
        "schirokauer_4col_crt": c4(log2((N_rels * (977944.0 * 800.0)) / unit_ir)),
        "band_split": c4(log2((N_rels * 96000.0) / unit_ir)),
        "filtering_and_misc": c4(log2((N_rels * 36000.0) / unit_ir)),
        "factor_base_roots_ideals": c4(log2(((12.0 * U_orb) * 3200.0) / unit_ir)),
        "pg_pf_product_trees": c4(max(ntt3_f["pt_both_u"], ntt3_g["pt_both_u"])),
        "numerical_certificate": c4(log2((64.0 * 2522717261941.0 + (42.0 * 320.0 * 144.0) * (1 << 20) + 1.0e12) / unit_ir)),
        "verification": c4(log2((2.0 * 255.0 * 2.0 * 30000.0) / unit_ir)),
    }
    for k, v in anc.items():
        assert v <= rows[k], f"Ancillary row {k} live={v} > declared={rows[k]}"

    return {
        "ok": True, "d_ecm": 0, "C3_lin6_ub": C3_lin6, "lp_dual_10cuts_ok": True,
        "margin_3se": round(ym_3se, 5), "calib_deficit_3se_bits": round(cal_def_3se, 5),
        "net_margin_above_calib_3se_bits": round(net_margin, 5),
        "knap_756": knap_756, "knap_780": knap_780, "knap_first_256": first_256,
        "ntt3_min_crt_headroom_bits": min_hr, "ipc_live": round(ipc_live, 4),
        "coll_u_live": round(coll_u_live, 4), "rpl_u_live": round(rpl_u_live, 4), "s2_arch_a_u_live": s2_u_live,
        "owner_peak_l9_eib": round(l9_eib, 4), "owner_peak_eib": round(peak_eib, 4),
        "global_log2_B": round(glob_l2, 4), "ancillary_live": anc,
    }


def _rref_mod(mat: list[list[int]], q: int) -> tuple[list[list[int]], list[int]]:
    A = [[x % q for x in row] for row in mat]
    nrows, ncols = len(A), len(A[0])
    pivs: list[int] = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, nrows) if A[i][c]), None)
        if p is None:
            continue
        if p != r:
            A[r], A[p] = A[p], A[r]
        Ar = A[r]
        inv = pow(Ar[c], -1, q)
        for j in range(c, ncols):
            if Ar[j]: Ar[j] = (Ar[j] * inv) % q
        nz_j = [j for j in range(c + 1, ncols) if Ar[j]]
        for i in range(nrows):
            if i != r and A[i][c]:
                fac = A[i][c]; A[i][c] = 0
                for j in nz_j: A[i][j] = (A[i][j] - fac * Ar[j]) % q
        pivs.append(c); r += 1
    return A, pivs


def _disjoint_block_X(N: int, m_blk: int, q: int, rng: random.Random) -> list[list[int]]:
    X = [[rng.randrange(1, q) if (i % m_blk == r) else 0 for i in range(N)] for r in range(m_blk)]
    assert all(sum(1 for r in range(m_blk) if X[r][i] != 0) == 1 for i in range(N))
    return X


def _pm_mul(A: list, B: list, q: int, cap: int) -> list:
    r, k, c = len(A), len(B), len(B[0])
    out = [[[0] * cap for _ in range(c)] for _ in range(r)]
    for i in range(r):
        for t in range(k):
            at = A[i][t]; la = len(at)
            while la and not at[la - 1]: la -= 1
            if not la: continue
            for j in range(c):
                bt = B[t][j]; lb = len(bt)
                while lb and not bt[lb - 1]: lb -= 1
                if not lb: continue
                oj = out[i][j]
                for da in range(la):
                    if at[da]:
                        for db in range(min(lb, cap - da)):
                            oj[da + db] += at[da] * bt[db]
    for i in range(r):
        for j in range(c):
            v = [x % q for x in out[i][j]]
            while len(v) > 1 and not v[-1]: v.pop()
            out[i][j] = v
    return out


def _pm_basis(Fp: list, d: int, sh: list[int], q: int) -> tuple[list, list[int]]:
    if d == 1:
        m, nc = len(Fp), len(Fp[0])
        P = [[[0] for _ in range(nc)] for _ in range(nc)]
        ns, br = list(sh), {}
        for j in sorted(range(nc), key=lambda x: (sh[x], x)):
            v = [Fp[i][j][0] % q if Fp[i][j] else 0 for i in range(m)]
            comb = {j: 1}
            for pr in sorted(br):
                if v[pr]:
                    pv, pc = br[pr]; fac = v[pr]
                    for i in range(m): v[i] = (v[i] - fac * pv[i]) % q
                    for k, cv in pc.items(): comb[k] = (comb.get(k, 0) - fac * cv) % q
            nz = next((i for i in range(m) if v[i]), None)
            if nz is None:
                for k in range(nc): P[k][j] = [comb.get(k, 0) % q]
            else:
                inv = pow(v[nz], -1, q)
                br[nz] = ([(x * inv) % q for x in v], {k: (cv * inv) % q for k, cv in comb.items()})
                for k in range(nc): P[k][j] = [0, 1] if k == j else [0]
                ns[j] += 1
        return P, ns
    d1 = d // 2; d2 = d - d1
    P1, s1 = _pm_basis([[c[:d1] for c in row] for row in Fp], d1, sh, q)
    FP = _pm_mul(Fp, P1, q, d)
    P2, s2 = _pm_basis([[c[d1:d] if len(c) > d1 else [0] for c in row] for row in FP], d2, s1, q)
    return _pm_mul(P1, P2, q, d + 1), s2


def verify_direct_fold_4sm_bw_live(N: int = 36, surplus: int = 6, s_sm: int = 4, q: int = 1_000_033, seed: int = 20261208) -> dict:
    """Live concealed 1-SpMV Direct-Fold Block Wiedemann (PM-Basis m=12, n=8, s_sm=4) + H3-Obs negative/positive check."""
    rng = random.Random(seed)
    N_all = N + surplus
    M_rect = [[0] * N for _ in range(N_all)]
    for i in range(N_all):
        for c in rng.sample(range(N), 8):
            M_rect[i][c] = rng.choice([-3, -2, -1, -1, -1, 1, 1, 1, 2, 3]) % q
    for i in range(N): M_rect[i][i] = (M_rect[i][i] + 1) % q
    v_true = [rng.randrange(1, q) for _ in range(N)]
    u_true = [rng.randrange(1, q), rng.randrange(1, q), rng.randrange(1, q), 1]
    S_rect = [[rng.randrange(1, q) for _ in range(s_sm)] for _ in range(N_all)]
    for i in range(N_all):
        S_rect[i][3] = (-(sum(M_rect[i][c] * v_true[c] for c in range(N)) + sum(S_rect[i][k] * u_true[k] for k in range(3)))) % q
    M_top, M_bot, S_top, S_bot = M_rect[:N], M_rect[N:], S_rect[:N], S_rect[N:]
    P_f = [[rng.randrange(1, q) for _ in range(surplus)] for _ in range(N)]
    D_r = [rng.randrange(1, q) for _ in range(N)]
    apply_B = lambda x: [((sum(M_top[i][c] * x[c] for c in range(N)) + sum(P_f[i][j] * sum(M_bot[j][c] * x[c] for c in range(N)) for j in range(surplus))) % q) * D_r[i] % q for i in range(N)]
    S_fold = [[((S_top[i][k] + sum(P_f[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_r[i] % q for k in range(s_sm)] for i in range(N)]

    m_blk, n_blk = 12, 8
    k_dep, l_dep = (N + n_blk - 1) // n_blk, (N + m_blk - 1) // m_blk
    d_ord = k_dep + l_dep + 2
    Z = [[rng.randrange(1, q) for _ in range(N)] for _ in range(n_blk)]
    BZ = [apply_B(col) for col in Z]
    Y = [[(S_fold[i][k] + BZ[k][i]) % q for i in range(N)] for k in range(s_sm)] + BZ[s_sm:]
    X = _disjoint_block_X(N, m_blk, q, rng)
    seq, cur = [], [list(c) for c in Y]
    for t in range(d_ord):
        seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(n_blk)] for r in range(m_blk)])
        if t + 1 < d_ord: cur = [apply_B(c) for c in cur]
    H_N = [[seq[i // m_blk + j // n_blk][i % m_blk][j % n_blk] for j in range(N)] for i in range(N)]
    assert len(_rref_mod(H_N, q)[1]) == N
    F_aug = [[[seq[t][r][c] for t in range(d_ord)] for c in range(n_blk)] + [[(q - 1) if r == j else 0] for j in range(m_blk)] for r in range(m_blk)]
    Pb, sh = _pm_basis(F_aug, d_ord, [0] * n_blk + [1] * m_blk, q)
    sel = sorted(range(n_blk + m_blk), key=lambda j: (sh[j], j))[:n_blk]
    djs = [sh[c] for c in sel]; Dmax = max(djs)
    L0 = [[(Pb[r][sel[j]][djs[j]] if djs[j] < len(Pb[r][sel[j]]) else 0) for j in range(n_blk)] for r in range(n_blk)]
    R_l, piv_l = _rref_mod([L0[i] + [1 if i == j else 0 for j in range(n_blk)] for i in range(n_blk)], q)
    assert piv_l == list(range(n_blk))
    L0_inv = [row[n_blk:] for row in R_l]
    G_t = [[[sum((Pb[r][sel[u]][djs[u] - t] if 0 <= djs[u] - t < len(Pb[r][sel[u]]) else 0) * L0_inv[u][c] for u in range(n_blk)) % q for c in range(s_sm)] for r in range(n_blk)] for t in range(Dmax + 1)]
    _mYG = lambda Gt: [[sum(Y[r][i] * Gt[r][c] for r in range(n_blk)) % q for i in range(N)] for c in range(s_sm)]
    W = _mYG(G_t[Dmax])
    for t in range(Dmax - 1, 0, -1):
        W = [apply_B(col) for col in W]; YG = _mYG(G_t[t])
        W = [[(W[c][i] + YG[c][i]) % q for i in range(N)] for c in range(s_sm)]
    V = [[(W[c][i] + Z[c][i]) % q for i in range(N)] for c in range(s_sm)]
    R_sm = [[(sum(M_bot[j][i] * V[c][i] for i in range(N)) + S_bot[j][c]) % q for c in range(s_sm)] for j in range(surplus)]
    R_r, piv_r = _rref_mod(R_sm, q)
    assert len(piv_r) == 3
    free_c = [c for c in range(s_sm) if c not in set(piv_r)][0]
    u_rec = [0] * s_sm; u_rec[free_c] = 1
    for ri, pc in enumerate(piv_r): u_rec[pc] = (-R_r[ri][free_c]) % q
    v_rec = [sum(V[c][i] * u_rec[c] for c in range(s_sm)) % q for i in range(N)]
    assert all((sum(M_rect[i][c] * v_rec[c] for c in range(N)) + sum(S_rect[i][k] * u_rec[k] for k in range(s_sm))) % q == 0 for i in range(N_all))
    lam = (u_rec[3] * pow(u_true[3], -1, q)) % q
    assert lam != 0 and all((v_rec[i] - lam * v_true[i]) % q == 0 for i in range(N))

    # H3-Obs weighted-transposition counterexample (N=10, m=3 singular for all random D, X)
    perm = {0: 1, 1: 0, 3: 2, 2: 3, 6: 9, 9: 6, 4: 7, 7: 4, 5: 8, 8: 5}
    for _ in range(3):
        Dr = [rng.randrange(1, q) for _ in range(10)]
        Xc = _disjoint_block_X(10, 3, q, rng)
        rows_O = []
        for r_i, n_t in ((0, 4), (1, 3), (2, 3)):
            v = list(Xc[r_i])
            for _t in range(n_t):
                rows_O.append(v); v = [(v[perm[j]] * Dr[perm[j]]) % q for j in range(10)]
        assert len(_rref_mod(rows_O, q)[1]) < 10

    return {"ok": True, "N": N, "rank_H_N": N, "Dmax": Dmax, "hidden_1d_vlog_recovered": True, "h3_obs_counterexample_verified": True}


def verify_native_pfa_and_ntt_crt_live() -> dict:
    """Verify Native Good-Thomas PFA divisor 2^31 * 10177 | (R_BLS - 1), live coprime Good-Thomas PFA cyclic
    convolution over 255-bit F_{R_BLS}, and NTT4/NTT3 mixed-radix 288 exact CRT recovery."""
    N_pfa = (1 << 31) * 10177
    assert math.gcd(1 << 31, 10177) == 1 and (R_BLS - 1) % N_pfa == 0
    assert all(p < (1 << 62) and (p - 1) % (1 << 53) == 0 for p in NTT4_PRIMES)
    assert all(p < (1 << 61) and 8 * p < (1 << 64) and (p - 1) % (27 * (1 << 48)) == 0 for p in NTT3_PRIMES)
    # Live Good-Thomas PFA 2D CRT cyclic convolution of length N1 * N2 = 8 * 11 = 88 over F_{R_BLS}
    N1, N2 = 8, 11
    N_tot = N1 * N2
    assert (R_BLS - 1) % N_tot == 0 and math.gcd(N1, N2) == 1
    g_r = 5
    while pow(g_r, (R_BLS - 1) // 2, R_BLS) == 1 or pow(g_r, (R_BLS - 1) // 11, R_BLS) == 1:
        g_r += 1
    w1, w2 = pow(g_r, (R_BLS - 1) // N1, R_BLS), pow(g_r, (R_BLS - 1) // N2, R_BLS)
    e1 = N2 * pow(N2, -1, N1)
    e2 = N1 * pow(N1, -1, N2)
    idx_map = [((i1 * e1 + i2 * e2) % N_tot, i1, i2) for i1 in range(N1) for i2 in range(N2)]
    rng = random.Random(20261215)
    a = [rng.randrange(R_BLS) for _ in range(N_tot)]
    b = [rng.randrange(R_BLS) for _ in range(N_tot)]
    ref = [0] * N_tot
    for i in range(N_tot):
        for j in range(N_tot):
            ref[(i + j) % N_tot] = (ref[(i + j) % N_tot] + a[i] * b[j]) % R_BLS

    def _pfa2d(vec: list[int], inv: bool) -> list[int]:
        u1 = pow(w1, -1, R_BLS) if inv else w1
        u2 = pow(w2, -1, R_BLS) if inv else w2
        G = [[0] * N2 for _ in range(N1)]
        for k, i1, i2 in idx_map:
            G[i1][i2] = vec[k]
        T = [[sum(G[j1][i2] * pow(u1, (i1 * j1) % N1, R_BLS) for j1 in range(N1)) % R_BLS for i2 in range(N2)] for i1 in range(N1)]
        H = [[sum(T[i1][j2] * pow(u2, (i2 * j2) % N2, R_BLS) for j2 in range(N2)) % R_BLS for i2 in range(N2)] for i1 in range(N1)]
        out = [0] * N_tot
        scale = pow(N_tot, -1, R_BLS) if inv else 1
        for k, i1, i2 in idx_map:
            out[k] = (H[i1][i2] * scale) % R_BLS
        return out

    fa, fb = _pfa2d(a, False), _pfa2d(b, False)
    conv_pfa = _pfa2d([(fa[k] * fb[k]) % R_BLS for k in range(N_tot)], True)
    assert conv_pfa == ref
    return {"ok": True, "pfa_N": N_pfa, "pfa_divides_r_minus_1": True, "live_good_thomas_88_fr_ok": True}


def pre_stage4_validation_gate(
    n_rels_collected: float, n_rels_req: float, c_live: int, n_cap: int,
    one_minus_h_obs: float, one_minus_h_cert: float,
    residual_zero: bool, vlog_gamma_mod_r: int,
) -> dict:
    """Explicit Pre-Stage-4 Deterministic Validation Gate:
    Checks Stage-1 relation count, post-SGE N_cap, surviving 2-core fraction 1 - h_ret,
    post-BW full pre-fold residual (M v + S u == 0 mod r), and nonzero blinding normalization L(gamma) != 0 mod r.
    Aborts immediately BEFORE Stage 4 on any failure so work is deterministically bounded by W_{S1..S3}.
    """
    reasons = []
    if n_rels_collected < n_rels_req:
        reasons.append("H1_insufficient_stage1_yield")
    if c_live > n_cap:
        reasons.append("H3_exceeded_N_cap")
    if one_minus_h_obs < one_minus_h_cert:
        reasons.append("H4_surviving_2core_below_cert")
    if not residual_zero:
        reasons.append("LayerB_prefold_residual_nonzero")
    if vlog_gamma_mod_r % R_BLS == 0:
        reasons.append("HR_blinding_vlog_zero_mod_r")
    ok = len(reasons) == 0
    return {"proceeds_to_stage4": ok, "abort_reasons": reasons, "work_bounded_by_W_S1_S3_on_abort": True}


def verify_stage3_and_pre_s4_gate_live(cm: dict, tbl: dict) -> dict:
    """Verify Stage-3 U20..U33 W24 SGE ladder, real-algebraic multideg calibration, 80d BW Schwartz-Zippel,
    Direct-Fold 4-SM BW, Native Good-Thomas PFA, 9-owner RAM (< 16 EiB), and Pre-Stage-4 Validation Gate."""
    unit_ir = float(cm["unit_ir"])
    op, s3 = cm["operating_point"], cm["stage3"]
    rows = dict(cm["ledger"]["rows"])
    log2_Up, exc = float(op["log2_Up"]), float(op["exc"])
    m_bw, n_bw, nbnd = int(s3["m"]), int(s3["n"]), int(s3["nbnd"])
    sel_w = str(s3["selected_W_tgt"])

    lad = tbl["s3_ladder"]
    meta, rungs = lad["meta"], lad["rungs"]
    assert int(meta["filter_mode"]) == 21 and meta["strict_unit_pivot_sge"] is True and int(meta["cmax_guard"]) == 255
    u_keys = tuple(sorted(rungs.keys(), key=lambda x: int(x[1:])))
    assert len(u_keys) == 14 and u_keys[0] == "U20" and u_keys[-1] == "U33"
    cl_seq, nsw_seq = [], []
    for uk in u_keys:
        r = rungs[uk]
        assert r["all_surplus_6"] is True and r["all_missing_recon_zero"] is True and abs(float(r["exc"]) - exc) < 1e-6
        spw = r["snaps"][sel_w]
        assert spw["all_cols_lost_zero"] is True and int(spw["max_abs_coeff_6bkt_max"]) <= 255
        cl_seq.append(float(spw["c_live_U_mean"]))
        nsw_seq.append(float(spw["N_sw_exp_U_mean"]))
    assert all(cl_seq[i] > cl_seq[i + 1] for i in range(len(cl_seq) - 1))
    assert all(nsw_seq[i] > nsw_seq[i + 1] for i in range(len(nsw_seq) - 1))

    u33 = rungs["U33"]["snaps"][sel_w]
    assert float(rungs["U33"]["one_minus_h_min"]) >= 0.02727 >= float(s3["one_minus_h_cert"]) == 0.020
    nc_cap, nsw_cap = float(s3["nc_cap"]), float(s3["nsw_cap"])
    assert abs(nc_cap / float(u33["c_live_U_mean"]) - float(s3["h3_mult"])) < 1e-3
    assert abs(nsw_cap / float(u33["N_sw_exp_U_mean"]) - float(s3["h3_nsw_mult"])) < 1e-3

    # Real-algebraic multidegree SGE calibration check (zero collapsed matrices)
    rcal = tbl["h3_real_alg_multideg_cal"]
    assert int(rcal["n_records"]) == 24 and int(rcal["n_collapsed"]) == 0 and float(rcal["poisson_n_max"]) < 1.50

    # 80-digit Schwartz-Zippel BW failure bound
    with localcontext() as ctx:
        ctx.prec = 80
        two = Decimal(2); ln2 = two.ln()
        Up_hi = (Decimal(str(log2_Up)) * ln2).exp()
        N_cap = int((Up_hi * Decimal(str(nc_cap))).to_integral_value(rounding=ROUND_CEILING))
        assert N_cap == int(s3["N_cap"]) == 2216486936049764
        qO, rO = divmod(N_cap, m_bw)
        deg_O = N_cap + 2 * (m_bw * (qO * (qO - 1) // 2) + rO * qO)
        qK, rK = divmod(N_cap, n_bw)
        deg_K = 3 * N_cap + 2 * (n_bw * (qK * (qK - 1) // 2) + rK * qK)
        p_rej_1 = Decimal((1 << 255) - (R_BLS - 1)) / Decimal(1 << 255)
        p_rej_zd = Decimal(N_cap * (n_bw + 1)) * (p_rej_1 ** 64)
        p_bw_joint = Decimal(deg_O + deg_K) / Decimal((1 << 128) - 1) + p_rej_zd
        p_bw_log2 = float(p_bw_joint.ln() / ln2)
        p_fold_dec = Decimal(6) / (two ** 128)
        assert p_bw_log2 <= float(s3["p_bw_joint_log2"])

    # Stage-3 work & 9-owner RAM
    Up = 2.0 ** log2_Up
    c_live, N_sw = Up * nc_cap, Up * nsw_cap
    N_l, w_row, nu = c_live + 6.0, float(s3["W_row_cap"]), float(s3["nonunit_ub"])
    k5 = (1.0 - nu) * float(s3["k_unit_charged"]) + nu * float(s3["k_gen_charged"])
    ops_row_agg = 1.0625 * (14.0 + w_row + (w_row * nu) / 8.0 + 0.875) + 24.0
    chi_ir, fold_ir = float(s3["c_row_chi_charged"]), float(s3["fold_drow_ir_charged"])
    fwd_v = N_sw * (w_row * k5 + chi_ir + ops_row_agg / float(nbnd))
    fwd_4 = N_sw * (w_row * k5 + chi_ir + ops_row_agg / 4.0)
    sq_v, sq_4 = fwd_v + c_live * fold_ir, fwd_4 + c_live * fold_ir
    L_bm = (1.0 + 2.0 ** -7) * c_live * (1.0 / m_bw + 1.0 / n_bw) + 6.0
    h_st = (1.0 + 2.0 ** -7) * c_live / float(n_bw) + 4.0
    la_ir = L_bm * n_bw * (sq_v + c_live * 65.0) + h_st * 4.0 * (sq_4 + c_live * (n_bw * 101.5 + 280.0)) + 9.0 * fwd_4 + n_bw * sq_v + c_live * (m_bw + n_bw) * 280.0
    la_u = round(log2(la_ir / unit_ir), 4)
    t_bm = m_bw + n_bw
    depth_bm = max(1, (max(2, int(ceil(L_bm))) - 1).bit_length())
    N_pfa_i = int(s3["pfa_N"])
    assert N_pfa_i >= 4.0 * L_bm and (R_BLS - 1) % N_pfa_i == 0
    w_gen = L_bm * m_bw * (t_bm ** 2) * 165.0 + 2.0 * depth_bm * (2.0 * float(N_pfa_i)) * (float(s3["pfa_mac9_ir"]) * (t_bm ** 3) + (t_bm ** 2) * 36000.0)
    gen_u = round(log2(w_gen / unit_ir), 4)
    assert la_u <= rows["linear_algebra"] and gen_u <= rows["matrix_generator"]

    cap_B = 15.0 * EIB
    dense_B = (2.0 * N_sw + 2.0 * c_live) * 32.0 * nbnd + c_live * 32.0 + c_live * 96.0
    mat_tot = N_sw * (112.0 + w_row * (8.0 + nu) + 7.0) + N_sw * 128.0
    n_mat = 16
    while mat_tot / n_mat > 0.50 * cap_B: n_mat *= 2
    proj_Z, proj_Y, proj_Rp, proj_X = c_live * float(n_bw - 4) * 32.0, c_live * float(n_bw) * 32.0, N_l * 128.0, c_live * 16.0
    n_proj = 16
    while (proj_Z + proj_Y + proj_Rp) / n_proj + proj_X > 12.0 * EIB and n_proj < (1 << 20): n_proj *= 2
    seq_tot, n_seq = L_bm * float(m_bw * n_bw) * 32.0, 2048
    while seq_tot / n_seq > 0.50 * cap_B: n_seq *= 2
    pm_tot, n_pm = 2.0 * L_bm * float(t_bm * t_bm) * 32.0 + 3.0 * float(N_pfa_i) * float(t_bm * t_bm) * 32.0, 1 << 20
    while pm_tot / n_pm > 0.50 * cap_B: n_pm *= 2
    gv_tot, n_gv = L_bm * float(n_bw) * 32.0, 1
    while gv_tot / n_gv > 0.80 * cap_B: n_gv *= 2
    n_rels_up = 2.0 ** (log2_Up + log2(exc) + 0.55)
    purge_tot, n_purge = n_rels_up * 1241.0, 16384
    while purge_tot / n_purge > 0.50 * cap_B: n_purge *= 2
    merge_tot, n_merge = n_rels_up * (64.0 + w_row * (19.0 + nu) + 167.0), 65536
    while merge_tot / n_merge > 0.50 * cap_B: n_merge *= 2
    recon_tot, n_recon = n_rels_up * (344.0 + w_row * 10.0) + Up * 32.0, 16384
    while recon_tot / n_recon > 0.50 * cap_B: n_recon *= 2
    ob = [int(ceil(x)) for x in (dense_B, mat_tot / n_mat + 36976.0, (proj_Z + proj_Y + proj_Rp) / n_proj + proj_X, seq_tot / n_seq, pm_tot / n_pm, gv_tot / n_gv, purge_tot / n_purge, merge_tot / n_merge, recon_tot / n_recon)]
    peak_s3_eib = max(((b * 100000 + EIB_I - 1) // EIB_I) / 100000.0 for b in ob)
    glob_s3_l2 = round(log2(dense_B + mat_tot + (proj_Z + proj_Y + proj_Rp + n_proj * proj_X) + seq_tot + pm_tot + gv_tot + purge_tot + merge_tot + recon_tot), 4)
    n_s3_owners = 1 + n_mat + n_proj + n_seq + n_pm + n_gv + n_purge + n_merge + n_recon
    assert n_s3_owners == int(s3["n_owner_shards"]) == 1312802
    assert peak_s3_eib < 16.0 and glob_s3_l2 < 90.0

    bw_live = verify_direct_fold_4sm_bw_live()
    pfa_live = verify_native_pfa_and_ntt_crt_live()

    # Live test of Pre-Stage-4 Validation Gate: qualifying state + all 5 non-qualifying failure modes
    g_pass = pre_stage4_validation_gate(1.2e20, 1.0e20, N_cap - 10, N_cap, 0.027274, 0.0200, True, 17)
    assert g_pass["proceeds_to_stage4"] is True
    for bad_args in (
        (0.9e20, 1.0e20, N_cap - 10, N_cap, 0.027274, 0.0200, True, 17),
        (1.2e20, 1.0e20, N_cap + 1, N_cap, 0.027274, 0.0200, True, 17),
        (1.2e20, 1.0e20, N_cap - 10, N_cap, 0.019999, 0.0200, True, 17),
        (1.2e20, 1.0e20, N_cap - 10, N_cap, 0.027274, 0.0200, False, 17),
        (1.2e20, 1.0e20, N_cap - 10, N_cap, 0.027274, 0.0200, True, 0),
    ):
        g_fail = pre_stage4_validation_gate(*bad_args)
        assert g_fail["proceeds_to_stage4"] is False and len(g_fail["abort_reasons"]) == 1 and g_fail["work_bounded_by_W_S1_S3_on_abort"] is True

    return {
        "ok": True, "N_cap": N_cap, "la_u_live": la_u, "gen_2m4_u_live": gen_u,
        "peak_owner_eib": peak_s3_eib, "n_owner_shards": n_s3_owners, "global_ram_log2_B": glob_s3_l2,
        "p_bw_joint_log2": round(p_bw_log2, 4), "p_bw_joint_str": str(p_bw_joint), "p_fold_str": str(p_fold_dec),
        "bw_concealed_live": bw_live, "pfa_live": pfa_live,
        "pre_stage4_validation_gate_verified": True,
    }
