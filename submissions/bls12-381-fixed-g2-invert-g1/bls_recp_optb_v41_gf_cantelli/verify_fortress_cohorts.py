"""verify_fortress_cohorts.py — Live Fortress Wave-1 H_39 cohort replay, 48D boot/Gram provenance,
native PFA F_r-NTT, unselected mod-R_BLS rank, Bareiss/psurv helpers, and M1 semiring multiset audit.
"""
from __future__ import annotations

import cmath
from decimal import Decimal as D, localcontext
import functools
from fractions import Fraction as F
import hashlib
import itertools
import json
import lzma
import math
from math import ceil, exp, factorial, floor, log, log1p, log2
import operator as _OP
from pathlib import Path
import random
import struct
import base64

from audit_algebra import (
    H39,
    P_BLS,
    R_BLS,
    U_BLS,
    W1,
    add_h39_z,
    bls12_boot_ctx,
    exact_norm_l24_48d,
    int_det,
    mul_h39_z,
    norm_h39_z,
    pow_h39_z,
    scale_h39_z,
    sub_h39_z,
)
from verify_kernels import _ironclad_abel_bareiss, _is_pd_int_sylvester, _leading_minors_int
from certify_bounds import (
    G8_CM,
    KMAX,
    LN2,
    RSTEP,
    R_BLS_M1_FACS,
    _build_and_certify_rho_th_pair,
    _conv,
    _is_prime_td,
    _kappa_rho_hi,
    _kappa_rho_lo,
    _log2li_upper,
    _pk_k,
    _pm_k,
    _psurv,
    _psurv_iv_tab,
    _rho_hi,
    _rho_lo,
    _rho_series,
    _rho_tables,
    _smooth_part_upper,
    _ss_upper2_ord,
    _surv_upper,
    _window_rows,
    verify_m1_semiring_exact_fraction_audit,
    verify_native_pfa_fr_ntt_live,
)

_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: math.fsum(map(_m, a, b)))


@functools.lru_cache(maxsize=1)
def _load_deg72_ml_b85() -> dict:
    p = ((Path(__file__).resolve().parent / "files") if (Path(__file__).resolve().parent / "files").is_dir() else Path(__file__).resolve().parent) / "h39_exact_deg72_multilevel_r41clean.b85"
    return json.loads(lzma.decompress(base64.b85decode(p.read_bytes().strip())).decode("utf-8"))


@functools.lru_cache(maxsize=1)
def _load_deg72_a400_b85() -> dict:
    p = ((Path(__file__).resolve().parent / "files") if (Path(__file__).resolve().parent / "files").is_dir() else Path(__file__).resolve().parent) / "h39_exact_deg72_highmu_400_r41clean.b85"
    return json.loads(lzma.decompress(base64.b85decode(p.read_bytes().strip())).decode("utf-8"))


@functools.lru_cache(maxsize=1)
def _load_deg72_himu95_b85() -> dict | None:
    p = ((Path(__file__).resolve().parent / "files") if (Path(__file__).resolve().parent / "files").is_dir() else Path(__file__).resolve().parent) / "h39_exact_deg72_himu95_r41clean.b85"
    if not p.is_file():
        return None
    return json.loads(lzma.decompress(base64.b85decode(p.read_bytes().strip())).decode("utf-8"))


@functools.lru_cache(maxsize=1)
def _load_deg72_extremetail_b85() -> dict | None:
    p = ((Path(__file__).resolve().parent / "files") if (Path(__file__).resolve().parent / "files").is_dir() else Path(__file__).resolve().parent) / "h39_exact_deg72_extremetail_r41clean.b85"
    if not p.is_file():
        return None
    return json.loads(lzma.decompress(base64.b85decode(p.read_bytes().strip())).decode("utf-8"))


@functools.lru_cache(None)
def _bareiss_node_costs_live() -> tuple[float, float]:
    assert _is_pd_int_sylvester(G8_CM, 404, 100, +1) and _is_pd_int_sylvester(G8_CM, 10000, 100, -1)
    p72 = (1 << 72) - 1
    ps_bareiss = float(
        _ironclad_abel_bareiss(
            16, [p72 * p72] * 16, log2(p72 * p72 + 1), 1.0, [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)], ex_ir=500000, use_emul=True
        )["ir"]
    )
    T8 = _leading_minors_int(G8_CM)
    BD16 = T8 + [T8[7] * T8[k - 9] for k in range(9, 17)]
    qm = (1 << 256) - 1
    ln = float(
        _ironclad_abel_bareiss(
            16, [qm * qm * BD16[k - 1] for k in range(1, 17)], log2(100.0 * (qm * qm + 1)), 4.04, [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)], use_emul=True
        )["ir"]
    )
    return ps_bareiss + 8_000_000.0, ln


def _isp_mr(n: int) -> bool:
    if n < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == d:
            return True
        if n % d == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _ev_p(poly, x: int, p: int) -> int:
    acc = 0
    for c in reversed(poly):
        acc = (acc * x + c) % p
    return acc


def _ev_t3(ab):
    a, b = ab[:8], ab[8:]
    ng = abs(norm_h39_z(sub_h39_z(a, scale_h39_z(4, mul_h39_z(W1, b)))))
    a2, b2 = mul_h39_z(a, a), mul_h39_z(b, b)
    a3, b3 = mul_h39_z(a2, a), mul_h39_z(b2, b)
    t1 = sub_h39_z(sub_h39_z(mul_h39_z(a, b2), mul_h39_z(a2, b)), b3)
    return abs(norm_h39_z(add_h39_z(a3, mul_h39_z(W1, t1)))), ng


def _ev_deg72(a, b, u_val: int):
    a3, b3 = pow_h39_z(a, 3), pow_h39_z(b, 3)
    a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
    ng = abs(norm_h39_z(sub_h39_z(a3, scale_h39_z(u_val, mul_h39_z(W1, b3)))))
    nf = abs(
        norm_h39_z(
            add_h39_z(
                mul_h39_z(a6, a3),
                mul_h39_z(W1, sub_h39_z(sub_h39_z(mul_h39_z(a3, b6), mul_h39_z(a6, b3)), mul_h39_z(b6, b3))),
            )
        )
    )
    return nf, ng


def _mat_inv_p(M: list[list[int]], q: int) -> list[list[int]]:
    n = len(M)
    A = [[M[i][j] % q for j in range(n)] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c])
        A[c], A[p] = A[p], A[c]
        inv = pow(A[c][c], -1, q)
        A[c] = [(v * inv) % q for v in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[c][j]) % q for j in range(2 * n)]
    return [r[n:] for r in A]


def _verify_vl022_gram_prov(U24: list[list[int]], MN32: list[list[int]], MD32: list[list[int]]) -> dict:
    H_desc, W_desc = list(reversed(H39)), list(reversed(W1))

    def _pe(c, z):
        v = 0j
        for a in c:
            v = v * z + a
        return v

    def _dk(c):
        n = len(c) - 1
        r = [0.9 * cmath.exp(2j * cmath.pi * (k + 0.13) / n) for k in range(n)]
        for _ in range(80):
            for i in range(n):
                den = 1 + 0j
                for j in range(n):
                    if i != j:
                        den *= r[i] - r[j]
                r[i] -= _pe(c, r[i]) / (c[0] * den)
        return r

    cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    ca = lambda a, b: (a[0] + b[0], a[1] + b[1])
    cs = lambda a, b: (a[0] - b[0], a[1] - b[1])

    def _cd(a, b):
        d = b[0] * b[0] + b[1] * b[1]
        return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)

    def _dpe(coeff, z):
        v = (D(0), D(0))
        for a in coeff:
            v = ca(cm(v, z), a)
        return v

    _cabs = lambda z: (z[0] * z[0] + z[1] * z[1]).sqrt()
    with localcontext() as ctx:
        ctx.prec = 50
        r0, r1, rnd = D("1e-35"), D("1e-25"), D("1e-42")
        Hd = [(D(a), D(0)) for a in H_desc]
        Hdp = [(D(a * (8 - i)), D(0)) for i, a in enumerate(H_desc[:-1])]
        Wd = [(D(a), D(0)) for a in W_desc]
        y_roots = []
        for z in [z for z in _dk(H_desc) if z.imag > 1e-4]:
            zd = (D(str(z.real)), D(str(z.imag)))
            for _ in range(8):
                zd = cs(zd, _cd(_dpe(Hd, zd), _dpe(Hdp, zd)))
            yhi = _cabs(zd) + r0
            m2_h = sum(D(k * (k - 1) * abs(H_desc[8 - k])) * (yhi ** (k - 2)) for k in range(2, 9))
            assert zd[1] > D("0.01") and _cabs(_dpe(Hd, zd)) + rnd + D("0.5") * m2_h * r0 * r0 < (_cabs(_dpe(Hdp, zd)) - rnd) * r0
            y_roots.append(zd)
        assert len(y_roots) == 4
        Ef, dw2s, max_eps_E, max_eps_dw = [], [], D(0), D(0)
        for yv in y_roots:
            yhi = _cabs(yv) + r0
            eps_w = sum(D(k * abs(W_desc[7 - k])) * (yhi ** (k - 1)) for k in range(1, 8)) * r0 + rnd
            wv = _dpe(Wd, yv)
            aw = _cabs(wv)
            wv2 = cm(wv, wv)
            wf = complex(float(wv[0]), float(wv[1]))
            Cd = [(D(1), D(0)), (D(-1), D(0)), wv2, (-wv[0], -wv[1])]
            Cdp = [(D(3), D(0)), (D(-2), D(0)), wv2]
            z_loc = []
            for zc in _dk([1 + 0j, -1 + 0j, wf * wf, -wf]):
                zd = (D(str(zc.real)), D(str(zc.imag)))
                for _ in range(8):
                    zd = cs(zd, _cd(_dpe(Cd, zd), _dpe(Cdp, zd)))
                zhi = _cabs(zd) + r1
                d_C = (D(2) * aw + eps_w) * eps_w * zhi + eps_w + rnd
                m2_C = D(6) * zhi + D(2)
                assert _cabs(_dpe(Cd, zd)) + d_C + D("0.5") * m2_C * r1 * r1 < (_cabs(_dpe(Cdp, zd)) - rnd) * r1
                z_loc.append(zd)
            yp = [(D(1), D(0))]
            for _ in range(7):
                yp.append(cm(yp[-1], yv))
            for zd in z_loc:
                zhi = _cabs(zd) + r1
                ez = cm(wv, zd)
                aez = _cabs(ez)
                n2 = ez[0] * ez[0] + ez[1] * ez[1]
                eps_ez = aw * r1 + zhi * eps_w + rnd
                t_lo = aez - eps_ez
                assert t_lo > D("0.01")
                dw2 = D(str(float(n2) ** (1.0 / 3.0)))
                for _ in range(8):
                    dw2 = (D(2) * dw2 + n2 / (dw2 * dw2)) / D(3)
                dw_res = abs(dw2 ** 3 - n2)
                assert dw_res < D("1e-40")
                eps_dw = (D(2) / D(3)) * max(D(1), D(1) / t_lo.sqrt()) * eps_ez + dw_res / (D(3) * (dw2 - D("1e-10")) ** 2) + rnd
                if eps_dw > max_eps_dw:
                    max_eps_dw = eps_dw
                dw2s.append(dw2)
                zp = [(D(1), D(0)), zd, cm(zd, zd)]
                Ef.append([cm(zp[k], yp[j]) for k in range(3) for j in range(8)])
                for k in range(3):
                    for j in range(8):
                        ekj = (
                            (D(k) * (zhi ** (k - 1)) * r1 if k else D(0)) * (yhi ** j)
                            + (zhi ** k) * (D(j) * (yhi ** (j - 1)) * r0 if j else D(0))
                            + rnd
                        )
                        if ekj > max_eps_E:
                            max_eps_E = ekj
        U_L1 = max(sum(abs(U24[k][c]) for k in range(24)) for c in range(24))
        EU = [
            [
                (
                    sum(er[k][0] * U24[k][c] for k in range(24) if U24[k][c]),
                    sum(er[k][1] * U24[k][c] for k in range(24) if U24[k][c]),
                )
                for c in range(24)
            ]
            for er in Ef
        ]
        EU_max = max(_cabs(EU[rr][c]) for rr in range(12) for c in range(24))
        eps_EU = D(U_L1) * max_eps_E + D("1e-40")
        eps_v = (D(2) * EU_max + eps_EU) * eps_EU + D("1e-40")
        eps_GN = D(384) * eps_v + D("1e-38")
        eps_GD = D(384) * (max(dw2s) * eps_v + (EU_max * EU_max + eps_v) * max_eps_dw) + D("1e-38")
        max_eN = max_eD = max_rN = max_rD = D(0)
        for i in range(24):
            rN = rD = D(0)
            for j in range(24):
                assert MN32[i][j] == MN32[j][i] and MD32[i][j] == MD32[j][i]
                vs = [EU[rr][i][0] * EU[rr][j][0] + EU[rr][i][1] * EU[rr][j][1] for rr in range(12)]
                eN = abs(D(MN32[i][j]) - D(32) * sum(vs))
                eD = abs(D(MD32[i][j]) - D(32) * sum(dw2s[rr] * vs[rr] for rr in range(12)))
                max_eN, max_eD, rN, rD = max(max_eN, eN), max(max_eD, eD), rN + eN, rD + eD
            max_rN, max_rD = max(max_rN, rN), max(max_rD, rD)
        eN_ub, eD_ub = max_eN + eps_GN, max_eD + eps_GD
        assert eN_ub < D("0.5") and eD_ub < D("0.5") and max_rN + D(24) * eps_GN < D("12") and max_rD + D(24) * eps_GD < D("12")
        return {"ok": True, "n_places": 12, "err_ub": (round(float(eN_ub), 6), round(float(eD_ub), 6))}


def verify_vl022_single_basis_s32(vl: dict, b48_cal: dict | None = None) -> dict:
    """Verify Zero-BKZ 48D L_24 VL-022 S=32 boot: U24 det=+-1, 50d Gram provenance, Sylvester Weyl kappa<37.1774,
    7-stage Knuth-D LLL cost (48.628T Ir), live 381b lifting + 4 B[0] Easy/norm checks, 2,048/2,048 unseen holdout.
    """
    assert vl["candidate_id"] == "vl022_h39_u24_s32" and vl["scale_S"] == 32
    U24, MN32, MD32, syl = vl["U24"], vl["MN32"], vl["MD32"], vl["sylvester_100"]
    assert len(U24) == 24 and all(len(r) == 24 for r in U24) and abs(int_det(U24)) == 1
    gp_res = _verify_vl022_gram_prov(U24, MN32, MD32)
    mn_lo, mn_hi, md_lo, md_hi = int(syl["mn_lo"]), int(syl["mn_hi"]), int(syl["md_lo"]), int(syl["md_hi"])
    assert _is_pd_int_sylvester(MN32, mn_lo, 100, +1) and _is_pd_int_sylvester(MN32, mn_hi, 100, -1)
    assert _is_pd_int_sylvester(MD32, md_lo, 100, +1) and _is_pd_int_sylvester(MD32, md_hi, 100, -1)
    lmax_ub, lmin_lb = F(max(mn_hi, md_hi), 100) + F(12), F(min(mn_lo, md_lo), 100) - F(12)
    assert lmin_lb > 0 and float(lmax_ub / lmin_lb) < 37.1774
    stages7 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10), (19, 20), (99, 100)]
    T_N, T_D = _leading_minors_int(MN32), _leading_minors_int(MD32)
    BD48 = T_N + [T_N[-1] * x for x in T_D]
    d_init = [P_BLS ** (2 * k) * BD48[k - 1] for k in range(1, 5)] + [P_BLS ** 8 * BD48[k - 1] for k in range(5, 49)]
    lmax_100, lmin_100 = max(mn_hi, md_hi) / 100.0, min(mn_lo, md_lo) / 100.0
    ab48_em = _ironclad_abel_bareiss(48, d_init, math.log2(lmax_100 * (P_BLS * P_BLS + 1)), lmin_100, stages7, use_emul=True)
    assert int(ab48_em["ir"]) == 48627882330707 and abs(math.log2(ab48_em["ir"]) - 45.4668) < 1e-4
    r8 = vl["r8_max_obs"]
    for key, ab_k in (("sw", "s_max_abel"), ("d", "d_ub"), ("lam", "lam_ub"), ("q", "q_ub"), ("B", "B_ub"), ("init", "init_ub")):
        assert int(r8[key]) <= int(ab48_em[ab_k])
    ctx = bls12_boot_ctx()
    f4a, f4c, f4m, ev_pow = ctx["f4a"], ctx["f4c"], ctx["f4m"], ctx["ev_pow"]
    ev_pre = []
    for c in range(24):
        acc = [0, 0, 0, 0]
        for rr in range(24):
            if U24[rr][c]:
                acc = f4a(acc, f4c(ev_pow[rr], U24[rr][c]))
        ev_pre.append(acc)
    M4inv = _mat_inv_p([[ev_pre[c][rr] for c in range(4)] for rr in range(4)], P_BLS)
    b0_wits, vals_d = vl["b0_witnesses"], vl["lll_B0_bitlens"]
    assert len(b0_wits) == 4 and len(vals_d) == 2048
    assert sum(1 for v in vals_d if 2269.0 <= v <= 2389.0) == 2048
    for wi, wit in enumerate(b0_wits):
        idx_t = int(wit["idx"])
        e_t = (int.from_bytes(hashlib.sha512(f"{vl['domain_tag']}:{idx_t}".encode()).digest(), "big") % (R_BLS - 2)) + 1
        h_t = ctx["p12"](ctx["g0"], e_t)
        zel = ctx["inv_easy"](h_t)
        assert ctx["easy"]([zel, [1, 0, 0, 0], [0, 0, 0, 0]]) == h_t
        if wi == 0:
            B48 = [[0] * 48 for _ in range(48)]
            for c in range(4):
                B48[c][c] = P_BLS
            for orig in range(4, 24):
                v = ev_pre[orig]
                w = [(-sum(M4inv[rr][j] * v[j] for j in range(4))) % P_BLS for rr in range(4)]
                for rr in range(4):
                    B48[orig][rr] = w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr]
                B48[orig][orig] = 1
            for od in range(24):
                el = f4m(zel, ev_pre[od])
                w = [(sum(M4inv[rr][j] * el[j] for j in range(4))) % P_BLS for rr in range(4)]
                for rr in range(4):
                    B48[24 + od][rr] = w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr]
                B48[24 + od][24 + od] = 1
            G6 = [[sum(B48[i][a] * MN32[a][b] * B48[j][b] for a in range(6) for b in range(6)) for j in range(6)] for i in range(6)]
            assert _leading_minors_int(G6) == d_init[:6]
        v48 = wit["v48"]
        Nbas = [sum(U24[r][c] * v48[c] for c in range(24)) for r in range(24)]
        Xbas = [sum(U24[r][c] * v48[24 + c] for c in range(24)) for r in range(24)]
        Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
        for c in range(24):
            if Nbas[c]:
                Nu = f4a(Nu, f4c(ev_pow[c], Nbas[c]))
            if Xbas[c]:
                Xu = f4a(Xu, f4c(ev_pow[c], Xbas[c]))
        assert ctx["easy"]([Nu, Xu, [0, 0, 0, 0]]) == h_t
        nQ = exact_norm_l24_48d(Nbas, Xbas)
        assert nQ > 0 and math.gcd(nQ, P_BLS) == 1 and nQ.bit_length() == int(wit["bitlen"]) == int(vals_d[idx_t])
    heb1_ok = False
    if b48_cal is not None:
        p1c = b48_cal["pillar1_prod381"]
        p2c = b48_cal["pillar2_toy_matched_gate_post_selection"]
        assert int(p1c["n_alg_norms"]) == 260 and float(p1c["by_cutoff"]["B16_65536"]["alpha_boot48_emp"]) < -1.0
        assert sum(int(v["n_b0"]) for v in p2c.values()) >= 14500
        heb1_ok = True
    return {
        "ok": True,
        "candidate_id": vl["candidate_id"],
        "scale_S": 32,
        "gram_provenance": gp_res,
        "kappa_weyl_S32_ub": round(float(lmax_ub / lmin_lb), 6),
        "lll_boot48_emul_knuthD_ir": int(ab48_em["ir"]),
        "lll_boot48_log2": round(math.log2(ab48_em["ir"]), 4),
        "n_disjoint_unseen": 2048,
        "k_in_2269_2389": 2048,
        "mean_l2": round(sum(vals_d) / 2048.0, 2),
        "b0_wits_verified": 4,
        "heb1_matched_gate_cal_ok": heb1_ok,
        "bkz_used": False,
    }


def verify_sge_unselected_mod_rbls_live(tbl: dict) -> dict:
    """Live exact Gaussian elimination over 255-bit F_{R_BLS} on 3 unselected U27 W32 Z[zeta_12] SGE matrices + 40-seed audit."""
    cert = tbl["s3_unselected_rank_rbls"]
    a25, a27, ab = cert["audit_20seed_u25"], cert["audit_20seed_u27"], cert["s1014_ablation"]
    assert int(cert["prime_bits"]) == R_BLS.bit_length() == 255
    for ad in (a25, a27):
        assert int(ad["n_seeds"]) == 20 and int(ad["prefold_full_rank_pass"]) == 20
        assert int(ad["postfold_full_rank_pass"]) == 20 and int(ad["all_4sm_and_fold_pass"]) == 20
    assert int(ab["before_hall_purge"]["nullity_prefold"]) == 3 and int(ab["after_hall_purge"]["nullity_prefold"]) == 0
    assert int(ab["reserve_pool_surplus"]) >= 64 and int(ab["after_reserve_swap_6"]["nullity_prefold"]) == 0
    chi = U_BLS % R_BLS
    c2 = (chi * chi) % R_BLS
    c3 = (c2 * chi) % R_BLS
    u_vals = (
        1,
        R_BLS - 1,
        chi,
        (R_BLS - chi) % R_BLS,
        c2,
        (R_BLS - c2) % R_BLS,
        c3,
        (R_BLS - c3) % R_BLS,
        (c2 - 1) % R_BLS,
        (1 - c2) % R_BLS,
        (c3 - chi) % R_BLS,
        (chi - c3) % R_BLS,
    )

    def _dec_row(rc):
        out, i, col, n = [], 0, 0, len(rc)
        while i < n:
            col += rc[i]
            cd = rc[i + 1]
            if cd < 12:
                out.append((col, u_vals[cd]))
                i += 2
            else:
                out.append((col, (rc[i + 2] + rc[i + 3] * chi + rc[i + 4] * c2 + rc[i + 5] * c3) % R_BLS))
                i += 6
        return out

    def _rk(M):
        A = [list(r) for r in M]
        nr, nc = len(A), len(A[0])
        rk = 0
        for c in range(nc):
            p = next((i for i in range(rk, nr) if A[i][c]), None)
            if p is None:
                continue
            if p != rk:
                A[rk], A[p] = A[p], A[rk]
            inv = pow(A[rk][c], -1, R_BLS)
            pr = A[rk]
            for j in range(c, nc):
                if pr[j]:
                    pr[j] = (pr[j] * inv) % R_BLS
            for i in range(rk + 1, nr):
                f = A[i][c]
                if f:
                    ri = A[i]
                    for j in range(c, nc):
                        if pr[j]:
                            ri[j] = (ri[j] - f * pr[j]) % R_BLS
            rk += 1
        return rk

    mats_res = []
    for mat in cert["docker_live_3mat_u27_w32"]:
        npiv, cl, srows = int(mat["n_piv"]), int(mat["c_live"]), mat["rows"]
        assert int(mat["surplus"]) == 6 and len(srows) == npiv + cl + 6
        sol = []
        for i in range(npiv):
            dv, acc = 0, [0] * cl
            for col, v in _dec_row(srows[i]):
                if not v:
                    continue
                if col == i:
                    dv = v
                elif col >= npiv:
                    acc[col - npiv] = (acc[col - npiv] + v) % R_BLS
                else:
                    assert col < i
                    sj = sol[col]
                    for k in range(cl):
                        if sj[k]:
                            acc[k] = (acc[k] + v * sj[k]) % R_BLS
            assert dv != 0
            ni = (-pow(dv, -1, R_BLS)) % R_BLS
            sol.append([(x * ni) % R_BLS for x in acc])
        M = []
        for r in srows[npiv:]:
            rv = [0] * cl
            for col, v in _dec_row(r):
                if not v:
                    continue
                if col >= npiv:
                    rv[col - npiv] = (rv[col - npiv] + v) % R_BLS
                else:
                    sj = sol[col]
                    for k in range(cl):
                        if sj[k]:
                            rv[k] = (rv[k] + v * sj[k]) % R_BLS
            M.append(rv)
        rk_pre = _rk(M)
        assert rk_pre == cl
        rng = random.Random(int(mat["seed"]) * 10007 + cl)
        Mt, Mb = M[:cl], M[cl:]
        P = [[rng.randrange(1, R_BLS) for _ in range(6)] for _ in range(cl)]
        D_diag = [rng.randrange(1, R_BLS) for _ in range(cl)]
        Af = [[((Mt[i][c] + sum(P[i][j] * Mb[j][c] for j in range(6))) % R_BLS) * D_diag[i] % R_BLS for c in range(cl)] for i in range(cl)]
        rk_post = _rk(Af)
        assert rk_post == cl
        mats_res.append({"seed": int(mat["seed"]), "c_live": cl, "rows": cl + 6, "rank_prefold": rk_pre, "rank_postfold": rk_post})
    assert len(mats_res) == 3
    return {
        "ok": True,
        "check_scope": "structural_prefold_M_rank_over_F_R_BLS_not_real_SM",
        "prime_bits": 255,
        "colab_40seed_u25_u27_hall_purge": {
            "total_seeds": 40,
            "total_prefold_full_rank_pass": 40,
            "total_all_4sm_and_fold_pass": 40,
            "u25": {"n_seeds": 20, "pass": 20},
            "u27": {"n_seeds": 20, "pass": 20},
            "s1014_ablation": {
                "before_hall_nullity": 3,
                "after_hall_nullity": 0,
                "reserve_pool_surplus": ab["reserve_pool_surplus"],
                "after_reserve_swap_6_nullity": 0,
            },
        },
        "docker_live_3mat_u27_w32_mod_R_BLS": mats_res,
    }


def verify_fortress_h5_cohorts_live(tbl: dict) -> dict:
    """Verify ALL Fortress H_39 diagnostic cohorts live in Docker (ZERO R41 violations, ZERO CP95-vs-p_0 pooling):
    1) 30,400-ideal 38-bin prod BLS12-381 deg-(72,24) survey + 448 reached children + 384 high-bit CRT pairs + 8 live witnesses;
    2) 100-orbit exact deg-(72,24) 4-arm high-mu real-2-core cohort (<=0.80*q) + 2 full-ball witnesses + 2 depth-2 chains;
    2b) 1,000-orbit (4 x 250 q-matched disjoint-q arms) R41-clean (1024 < nA < nB <= floor(0.80*q) < q) mean_M >= 250 H_39 cohort
        (0/1,000 observed empty orbits, 48 min-orbit raw relations + 8 depth-1 parent witnesses);
    3) 700,000-pair exact deg-(72,24) joint-smoothness calibration across 4 u_toy values;
    4) 20,000-orbit strict H_39 t=x^3 cohort (40 min-orbit witnesses + 12 depth-2 links);
    5) 12,400-root real-2-core multilevel campaign + full bit-exact 11-node recursive depth-2 tree replay.
    """
    # 1. Production BLS12-381 30,400-ideal 38-bin survey + 448 children + 384 high-bit CRT pairs + 8 live witnesses
    ps30 = tbl["h39_prod_survey_30400"]
    pa, pb, pc = ps30["part_a"], ps30["part_b"], ps30["part_c"]
    assert len(pa["per_bin"]) == 38 and sum(int(b["n_ideals"]) for b in pa["per_bin"]) == 30400
    assert sum(int(b["n_vq_fail"]) for b in pa["per_bin"]) == 0 and sum(int(b["n_discarded_or_below_1x"]) for b in pa["per_bin"]) == 0
    assert int(pb["n_children"]) == 448 and int(pb["n_discarded_or_below_1x"]) == 0 and int(pb["n_vq_fail"]) == 0
    assert int(pc["n_pairs"]) == 384 and int(pc["n_below_1x"]) == 0 and int(pc["n_vq_fail"]) == 0
    prod_wits_ok = 0
    for w in pb["live_witnesses_8"]:
        qp, sp, tp, qc, sc, tc = int(w["q_p"]), int(w["s_p"]), int(w["t_p"]), int(w["q_c"]), int(w["s_c"]), int(w["t_c"])
        assert _isp_mr(qp) and _isp_mr(qc) and qc < qp
        for sd_s, q, s, t in ((w["p_side"], qp, sp, tp), (w["c_side"], qc, sc, tc)):
            assert _ev_p(H39, s, q) == 0
            ww = _ev_p(W1, s, q)
            if sd_s == "g":
                assert (pow(t, 3, q) - (U_BLS % q) * ww) % q == 0
            else:
                t3 = pow(t, 3, q)
                assert (pow(t3, 3, q) - ww * t3 * t3 + ww * t3 - ww) % q == 0
        a, b_ = w["a_vec"], w["b_vec"]
        assert len(a) == 8 and len(b_) == 8 and math.gcd(*(a + b_)) == 1
        assert (_ev_p(a, sp, qp) - tp * _ev_p(b_, sp, qp)) % qp == 0
        assert (_ev_p(a, sc, qc) - tc * _ev_p(b_, sc, qc)) % qc == 0
        nf, ng = _ev_deg72(a, b_, U_BLS)
        np_v = ng if w["p_side"] == "g" else nf
        nc_v = ng if w["c_side"] == "g" else nf
        assert np_v % qp == 0 and (np_v // qp) % qp != 0 and nc_v % qc == 0 and (nc_v // qc) % qc != 0
        prod_wits_ok += 1
    assert prod_wits_ok == 8

    # 2. Exact deg-(72, 24) 4-arm high-mu real-2-core cohort (u_toy = -5, R41-clean max_lp <= floor(0.80*q) < q)
    d1 = tbl["h39_exact_deg72_24_4arm_highmu"]
    assert d1["schema"] == "h39_exact_deg72_24_highmu_4arm_v1"
    assert d1["params"]["strict_decreasing_r41_clean"] is True and d1["params"]["zero_r41_violations"] is True
    orbs_d1 = d1["orbits"]
    assert len(orbs_d1) == 100
    for a_nm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
        assert sum(1 for r in orbs_d1 if r[0] == a_nm) == 25
    fb_p1024 = [p for p in range(2, 1025) if _isp_mr(p)]

    def _chk_deg72_u(sd: int, q: int, s: int, t: int, ut: int):
        assert _isp_mr(q) and _ev_p(H39, s, q) == 0
        ww = _ev_p(W1, s, q)
        if sd == 0:
            assert (pow(t, 3, q) - (ut % q) * ww) % q == 0
        else:
            t3 = pow(t, 3, q)
            assert (pow(t3, 3, q) - ww * t3 * t3 + ww * t3 - ww) % q == 0

    _sg_obs = {"cAf_max": 0, "cBf_max": 0, "cAg_max": 0, "cBg_max": 0, "n_rels_checked": 0, "kA_cap": 12, "kB_cap": 1, "nA_pct_of_q": 60, "nA_over_nB": 0.75}

    def _chk_d1_rel(ab, sd: int, q: int, s: int, t: int, nB: int, lpf, lpg, ut: int = -5, cap_num: int = 80):
        assert len(ab) == 16 and math.gcd(*[abs(int(v)) for v in ab]) == 1 and nB == (cap_num * q) // 100 < q
        assert (_ev_p(ab[:8], s, q) - t * _ev_p(ab[8:], s, q)) % q == 0
        nf, ng = _ev_deg72(ab[:8], ab[8:], ut)
        assert (nf if sd == 1 else ng) % q == 0
        rf = nf // q if sd == 1 else nf
        rg = ng // q if sd == 0 else ng
        for p in fb_p1024:
            while rf % p == 0:
                rf //= p
            while rg % p == 0:
                rg //= p
        nA = (60 * q) // 100
        cAf = cBf = cAg = cBg = 0
        for lp in lpf:
            lp_i = int(lp)
            assert 1024 < lp_i <= nB < q and _isp_mr(lp_i) and rf % lp_i == 0
            rf //= lp_i
            if lp_i <= nA:
                cAf += 1
            else:
                cBf += 1
        for lp in lpg:
            lp_i = int(lp)
            assert 1024 < lp_i <= nB < q and _isp_mr(lp_i) and rg % lp_i == 0
            rg //= lp_i
            if lp_i <= nA:
                cAg += 1
            else:
                cBg += 1
        assert rf == 1 and rg == 1
        assert cAf <= _sg_obs["kA_cap"] and cBf <= _sg_obs["kB_cap"] and cAg <= _sg_obs["kA_cap"] and cBg <= _sg_obs["kB_cap"]
        _sg_obs["cAf_max"] = max(_sg_obs["cAf_max"], cAf)
        _sg_obs["cBf_max"] = max(_sg_obs["cBf_max"], cBf)
        _sg_obs["cAg_max"] = max(_sg_obs["cAg_max"], cAg)
        _sg_obs["cBg_max"] = max(_sg_obs["cBg_max"], cBg)
        _sg_obs["n_rels_checked"] += 1

    d1_fb_rels_ok = 0
    for w in d1["full_ball_witnesses_2"]:
        sd, q, s, t, nB = int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"]), int(w["nB"])
        _chk_deg72_u(sd, q, s, t, -5)
        assert len(w["all_m_raw_relations"]) >= 1
        for rel in w["all_m_raw_relations"]:
            _chk_d1_rel(rel["ab"], sd, q, s, t, nB, rel["lpf"], rel["lpg"], -5)
            d1_fb_rels_ok += 1
    d1_chain_hops_ok = 0
    for ch in d1["depth2_chains_2"]:
        h0, h1, h2 = ch["hop0_q0"], ch["hop1_q1"], ch["hop2_q2"]
        assert int(h2["q"]) < int(h1["q"]) < int(h0["q"])
        for hop in (h0, h1, h2):
            sd, q, s, t, nB = int(hop["sd"]), int(hop["q"]), int(hop["s"]), int(hop["t"]), int(hop["nB"])
            _chk_deg72_u(sd, q, s, t, -5)
            _chk_d1_rel(hop["ab"], sd, q, s, t, nB, hop["lpf_gt1024"], hop["lpg_gt1024"], -5)
            d1_chain_hops_ok += 1
    assert len(d1["full_ball_witnesses_2"]) == 2 and d1_chain_hops_ok == 6

    # 2a_ml72. Exact deg-(72, 24) (_ev_deg72, u_toy=-5) 240-root real-2-core multi-level recursive k=1 campaign + 3 live depth-2 trees (19 nodes)
    ml72 = _load_deg72_ml_b85()
    assert ml72["schema"] == "h39_exact_deg72_multilevel_r41clean_v1"
    assert ml72["tower"]["deg_Q"] == [72, 24] and ml72["tower"]["zero_degree_reduction"] is True and ml72["tower"]["evaluator"] == "_ev_deg72"
    assert ml72["params"]["strict_decreasing_r41_clean"] is True and ml72["params"]["zero_r41_violations"] is True
    assert int(ml72["params"]["roots"]) == 240 and int(ml72["params"]["lp_ratio_cap_num"]) == 80 and int(ml72["params"]["lp_ratio_cap_den"]) == 100
    fb72 = ml72["real_2core_fb"]
    for p_m, s_m, t_m in fb72["miss_f_ideals"]:
        assert int(p_m) <= 1024; _chk_deg72_u(1, int(p_m), int(s_m), int(t_m), -5)
    for p_m, s_m, t_m in fb72["miss_g_ideals"]:
        assert int(p_m) <= 1024; _chk_deg72_u(0, int(p_m), int(s_m), int(t_m), -5)
    b_rec_d1, b_rec_d2 = int(ml72["params"]["b_rec_d1"]), int(ml72["params"]["b_rec_d2"])

    def _replay_deg72_tree(nd: dict, exp_depth: int) -> int:
        sd, depth, q, s, t, nB = int(nd["side"]), int(nd["depth"]), int(nd["q"]), int(nd["s"]), int(nd["t"]), int(nd["nB"])
        assert depth == exp_depth and nB == (80 * q) // 100 < q
        _chk_deg72_u(sd, q, s, t, -5)
        a8, b8 = nd["a"], nd["b"]
        lpf_flat = [int(p) for p, e in nd["lp_factors_f"] for _ in range(int(e))]
        lpg_flat = [int(p) for p, e in nd["lp_factors_g"] for _ in range(int(e))]
        _chk_d1_rel(a8 + b8, sd, q, s, t, nB, lpf_flat, lpg_flat, -5, 80)
        nf, ng = _ev_deg72(a8, b8, -5)
        assert nf == int(nd["nf_exact"]) and ng == int(nd["ng_exact"])
        rf, rg = (nf // q if sd == 1 else nf), (ng // q if sd == 0 else ng)
        for p_m, s_m, t_m in fb72["miss_f_ideals"]:
            if rf % int(p_m) == 0:
                bv = _ev_p(b8, int(s_m), int(p_m))
                assert bv == 0 or (_ev_p(a8, int(s_m), int(p_m)) - int(t_m) * bv) % int(p_m) != 0
        for p_m, s_m, t_m in fb72["miss_g_ideals"]:
            if rg % int(p_m) == 0:
                bv = _ev_p(b8, int(s_m), int(p_m))
                assert bv == 0 or (_ev_p(a8, int(s_m), int(p_m)) - int(t_m) * bv) % int(p_m) != 0
        ch = nd["children"]
        if depth == 0:
            exp_ch = {(1, int(p)) for p, _ in nd["lp_factors_f"] if int(p) > b_rec_d1} | {(0, int(p)) for p, _ in nd["lp_factors_g"] if int(p) > b_rec_d1}
            assert {(int(c["side"]), int(c["q"])) for c in ch} == exp_ch
        elif depth == 1:
            exp_ch = {(1, int(p)) for p, _ in nd["lp_factors_f"] if int(p) > b_rec_d2} | {(0, int(p)) for p, _ in nd["lp_factors_g"] if int(p) > b_rec_d2}
            assert {(int(c["side"]), int(c["q"])) for c in ch} == exp_ch
        cnt = 1
        for c in ch:
            assert int(c["q"]) <= nB < q
            cnt += _replay_deg72_tree(c, depth + 1)
        return cnt

    ml72_nodes = sum(_replay_deg72_tree(tr, 0) for tr in ml72["live_trees_3"])
    assert len(ml72["live_trees_3"]) == 3 and ml72_nodes == int(ml72["verification"]["total_nodes"]) == 19
    assert int(ml72["pooled"]["total_fail"]) == 2 and int(ml72["pooled"]["fail_d2"]) == 0

    # 2a_a400. Exact deg-(72, 24) (_ev_deg72, u_toy=-5) 400-orbit 4-arm x 4-filter-state (F1..F4) + LLL/q quartile cohort
    a400 = _load_deg72_a400_b85()
    assert a400["schema"] == "h39_exact_deg72_highmu_400_r41clean_v1"
    assert a400["tower"]["deg_Q"] == [72, 24] and a400["tower"]["zero_degree_reduction"] is True and a400["tower"]["evaluator"] == "_ev_deg72"
    assert a400["params"]["strict_decreasing_r41_clean"] is True and a400["params"]["zero_r41_violations"] is True
    assert int(a400["params"]["n_orbits"]) == 400 and int(a400["params"]["n_per_arm"]) == 100
    a4_states = a400["real_2core_fb_states"]
    assert len(a4_states) == 4
    a4_sigs = set()
    for st4 in a4_states:
        for p_m, s_m, t_m in st4["miss_f_ideals"]:
            assert int(p_m) <= 1024; _chk_deg72_u(1, int(p_m), int(s_m), int(t_m), -5)
        for p_m, s_m, t_m in st4["miss_g_ideals"]:
            assert int(p_m) <= 1024; _chk_deg72_u(0, int(p_m), int(s_m), int(t_m), -5)
        a4_sigs.add((tuple(tuple(x) for x in st4["miss_f_ideals"]), tuple(tuple(x) for x in st4["miss_g_ideals"])))
    assert len(a4_sigs) == 4
    a4_qs, a4_m = [], {k: [] for k in ("m_f1", "m_f2", "m_f3", "m_f4")}
    for arm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
        col = a400["cols_by_arm"][arm]
        assert len(col["dq"]) == 100
        cur_q = 0
        for dq in col["dq"]:
            assert int(dq) > 0
            cur_q += int(dq)
            assert _isp_mr(cur_q) and 1024 < (35 * cur_q) // 100 < (80 * cur_q) // 100 < cur_q
            a4_qs.append(cur_q)
        for mk in ("m_f1", "m_f2", "m_f3", "m_f4"):
            assert len(col[mk]) == 100 and all(int(v) >= 0 for v in col[mk])
            a4_m[mk].extend(col[mk])
        arm_s = a400["arms_2core_F1"][arm]
        assert abs(sum(col["m_f1"]) / 100.0 - float(arm_s["mean_M"])) < 1e-2
        assert sum(1 for v in col["m_f1"] if int(v) == 0) == int(arm_s["n_empty"])
    assert len(set(a4_qs)) == 400
    for sid, mk in zip(("F1", "F2", "F3", "F4"), ("m_f1", "m_f2", "m_f3", "m_f4")):
        pfs = a400["post_filter_states_F1_F4"][sid]["pooled_400"]
        emp = sum(1 for v in a4_m[mk] if int(v) == 0)
        assert emp == int(pfs["n_empty"]) and emp <= 1
        assert abs(sum(a4_m[mk]) / 400.0 - float(pfs["mean_M"])) < 1e-2
    for k_st in ("pooled_400_by_orth_defect", "f_200_by_orth_defect", "g_200_by_orth_defect", "f_200_by_q", "g_200_by_q"):
        ist_k = a400["ideal_stratum_concentration"][k_st]
        assert sum(int(ist_k[qk]["n"]) for qk in ("Q1", "Q2", "Q3", "Q4")) in (200, 400)

    def _chk_a4_mask(ab16, sd, q, lpf, lpg, mask_exp):
        nB = (80 * q) // 100
        nf, ng = _ev_deg72(ab16[:8], ab16[8:], -5)
        rf0, rg0 = (nf // q if sd == 1 else nf), (ng // q if sd == 0 else ng)
        calc = 0
        for si, st4 in enumerate(a4_states):
            hit = False
            for p_m, s_m, t_m in st4["miss_f_ideals"]:
                if rf0 % int(p_m) == 0:
                    bv = _ev_p(ab16[8:], int(s_m), int(p_m))
                    if bv != 0 and (_ev_p(ab16[:8], int(s_m), int(p_m)) - int(t_m) * bv) % int(p_m) == 0:
                        hit = True; break
            if not hit:
                for p_m, s_m, t_m in st4["miss_g_ideals"]:
                    if rg0 % int(p_m) == 0:
                        bv = _ev_p(ab16[8:], int(s_m), int(p_m))
                        if bv != 0 and (_ev_p(ab16[:8], int(s_m), int(p_m)) - int(t_m) * bv) % int(p_m) == 0:
                            hit = True; break
            if not hit:
                calc |= (1 << si)
        assert calc == mask_exp

    a4_w16_ok = 0
    for w in a400["live_witnesses_16"]:
        sd, q, s, t = int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"])
        nB = (80 * q) // 100
        _chk_deg72_u(sd, q, s, t, -5)
        _chk_d1_rel(w["ab"], sd, q, s, t, nB, w["lpf"], w["lpg"], -5, 80)
        _chk_a4_mask(w["ab"], sd, q, w["lpf"], w["lpg"], int(w["state_mask"]))
        if w["arm"].endswith("_d1"):
            p = w["parent_k1"]
            assert p is not None and q <= (80 * int(p["q"])) // 100 < int(p["q"]) and q in (p["lpf"] if sd == 1 else p["lpg"])
            _chk_deg72_u(int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), -5)
            _chk_d1_rel(p["ab"], int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), (80 * int(p["q"])) // 100, p["lpf"], p["lpg"], -5, 80)
        a4_w16_ok += 1
    assert a4_w16_ok == 16
    a4_fb_rels_ok = 0
    for fw in a400["full_ball_witnesses_2"]:
        sd, q, s, t = int(fw["sd"]), int(fw["q"]), int(fw["s"]), int(fw["t"])
        nB = (80 * q) // 100
        p = fw["parent_k1"]
        assert q <= (80 * int(p["q"])) // 100 < int(p["q"])
        _chk_deg72_u(int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), -5)
        _chk_d1_rel(p["ab"], int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), (80 * int(p["q"])) // 100, p["lpf"], p["lpg"], -5, 80)
        assert len(fw["all_m_raw_relations"]) == int(fw["m_raw"])
        for rel in fw["all_m_raw_relations"]:
            _chk_d1_rel(rel["ab"], sd, q, s, t, nB, rel["lpf"], rel["lpg"], -5, 80)
            _chk_a4_mask(rel["ab"], sd, q, rel["lpf"], rel["lpg"], int(rel["state_mask"]))
            a4_fb_rels_ok += 1
    assert a4_fb_rels_ok == 30

    # 2b. 1,000-orbit (4 x 250 q-matched disjoint-q arms) H_39 t=x^3 sub-tower deg-(24, 8) (_ev_t3, u_toy=4) R41-clean mean_M >= 250 witness
    def _chk_t3(sd: int, q: int, s: int, t: int):
        assert _isp_mr(q) and _ev_p(H39, s, q) == 0
        w = _ev_p(W1, s, q)
        if sd == 0:
            assert (t - 4 * w) % q == 0
        else:
            assert (pow(t, 3, q) - w * t * t + w * t - w) % q == 0

    hm = tbl["h39_himu250_r41clean_1000"]
    hmp = hm["params"]
    assert hm["schema"] == "h39_himu250_r41clean_1000_v1" and "deg-(24, 8)" in str(hm.get("tower_model", ""))
    assert hmp["strict_decreasing_r41_clean"] is True and hmp["zero_r41_violations"] is True
    assert int(hmp["n_orbits"]) == 1000 and int(hmp["n_per_arm"]) == 250
    assert int(hmp["fb_cut"]) == 1024 and int(hmp["nA_num"]) == 35 and int(hmp["nB_num"]) == 80 and int(hmp["n_den"]) == 100
    hm_cols = hm["cols_by_arm"]
    assert set(hm_cols) == {"f_ctrl", "f_d1", "g_ctrl", "g_d1"}
    hm_qs_by_arm: dict[str, list[int]] = {}
    hm_m_all: list[int] = []
    hm_mu_all: list[int] = []
    for a_nm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
        col = hm_cols[a_nm]
        dqs, ms, mux = col["dq"], col["m_2core"], col["mu_2core_x10"]
        assert len(dqs) == len(ms) == len(mux) == 250
        qs: list[int] = []
        cur = 0
        for dq in dqs:
            cur += int(dq)
            qs.append(cur)
        assert all(_isp_mr(q) and 1024 < (35 * q) // 100 < (80 * q) // 100 < q for q in qs)
        assert len(set(qs)) == 250
        hm_qs_by_arm[a_nm] = qs
        assert sum(1 for m in ms if int(m) == 0) == 0 and sum(ms) / 250.0 >= 250.0
        arm_st = hm["arms_2core"][a_nm]
        assert int(arm_st["n"]) == 250 and int(arm_st["n_empty"]) == 0
        assert abs(sum(ms) / 250.0 - float(arm_st["mean_M"])) < 1e-2
        assert abs(sum(mux) / 2500.0 - float(arm_st["mu_pred_mean"])) < 0.08
        hm_m_all.extend(ms)
        hm_mu_all.extend(mux)
    assert set(hm_qs_by_arm["f_ctrl"]).isdisjoint(hm_qs_by_arm["f_d1"])
    assert set(hm_qs_by_arm["g_ctrl"]).isdisjoint(hm_qs_by_arm["g_d1"])
    assert len(hm_m_all) == 1000 and int(hm["pooled_2core"]["n_empty"]) == 0
    assert abs(sum(hm_m_all) / 1000.0 - float(hm["pooled_2core"]["mean_M"])) < 1e-2
    assert 0.90 <= float(hm["d1_over_ctrl"]["f_oe_ratio"]) <= 1.10
    assert 0.90 <= float(hm["d1_over_ctrl"]["g_oe_ratio"]) <= 1.10

    hm_min_rels_ok = 0
    for a_nm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
        mw = hm["min_orbit_witnesses"][a_nm]
        sd, q, s, t, nA, nB = int(mw["sd"]), int(mw["q"]), int(mw["s"]), int(mw["t"]), int(mw["nA"]), int(mw["nB"])
        _chk_t3(sd, q, s, t)
        assert nA == (35 * q) // 100 and nB == (80 * q) // 100 < q
        assert int(mw["m_2core"]) == min(hm_cols[a_nm]["m_2core"]) and len(mw["witness_rels"]) == 12
        seen_pair = set()
        for rel in mw["witness_rels"]:
            ab = [int(v) for v in rel["ab"]]
            assert len(ab) == 16 and math.gcd(*[abs(v) for v in ab]) == 1
            assert (_ev_p(ab[:8], s, q) - t * _ev_p(ab[8:], s, q)) % q == 0
            nf, ng = _ev_t3(ab)
            assert (nf if sd == 1 else ng) % q == 0
            rf = nf // q if sd == 1 else nf
            rg = ng // q if sd == 0 else ng
            assert rf > 0 and rg > 0 and (rf, rg) not in seen_pair
            seen_pair.add((rf, rg))
            for p in fb_p1024:
                while rf % p == 0:
                    rf //= p
                while rg % p == 0:
                    rg //= p
            lpf = [int(x) for x in rel["lpf"]]
            lpg = [int(x) for x in rel["lpg"]]
            for lp in lpf:
                assert 1024 < lp <= nB < q and _isp_mr(lp) and rf % lp == 0
                rf //= lp
            for lp in lpg:
                assert 1024 < lp <= nB < q and _isp_mr(lp) and rg % lp == 0
                rg //= lp
            assert rf == 1 and rg == 1
            assert sum(1 for lp in lpf if lp <= nA) <= 4 and sum(1 for lp in lpf if lp > nA) <= 1
            assert sum(1 for lp in lpg if lp <= nA) <= 4 and sum(1 for lp in lpg if lp > nA) <= 1
            hm_min_rels_ok += 1
    assert hm_min_rels_ok == 48

    hm_d1_wits_ok = 0
    for a_nm, wmp in hm["d1_parent_witness_samples"].items():
        ch_sd = 1 if a_nm.startswith("f_") else 0
        for key, w in wmp.items():
            cq, cs, ct = map(int, key.split(":"))
            pside, pq, ps, pt = map(int, w["par"])
            ab = [int(v) for v in w["ab"]]
            _chk_t3(ch_sd, cq, cs, ct)
            _chk_t3(pside, pq, ps, pt)
            assert 1024 < cq <= (80 * pq) // 100 < pq
            assert len(ab) == 16 and math.gcd(*[abs(v) for v in ab]) == 1
            assert (_ev_p(ab[:8], ps, pq) - pt * _ev_p(ab[8:], ps, pq)) % pq == 0
            assert (_ev_p(ab[:8], cs, cq) - ct * _ev_p(ab[8:], cs, cq)) % cq == 0
            nf, ng = _ev_t3(ab)
            assert (nf if pside == 1 else ng) % pq == 0
            assert (nf if ch_sd == 1 else ng) % cq == 0
            hm_d1_wits_ok += 1
    assert hm_d1_wits_ok == 8

    # 3. 700,000-pair exact deg-(72,24) joint-smoothness calibration across 4 u_toy values
    js700 = tbl["h39_joint_smooth_700k"]
    jpl = js700["pooled"]
    assert js700["schema"] == "h39_joint_smooth_700k_v1" and len(js700["configs"]) == 5
    assert sum(int(c["n_pairs"]) for c in js700["configs"]) == int(jpl["total_pairs"]) == 700000
    assert sum(int(c["obs_joint"]) for c in js700["configs"]) == int(jpl["total_obs_joint"]) == 34865
    assert 0.90 <= float(jpl["pooled_obs_over_mod_joint"]) <= 1.10 and float(jpl["max_cond_joint_over_prod"]) < 1.25

    # 4. 20,000-orbit strict H_39 t=x^3 cohort + 40 min-orbit witnesses + 12 depth-2 links
    cert20k = tbl["s4_cohort_20000_strict"]
    cp = cert20k["cohort_params"]
    fb_cut, kA_m, kB_m = int(cp["fb_cut"]), int(cp["kA"]), int(cp["kB"])
    nA_num, nB_num, n_den = int(cp["nA_num"]), int(cp["nB_num"]), int(cp["n_den"])
    assert 0 < nA_num < nB_num < n_den and nB_num * 100 <= 80 * n_den
    ps_fb = [p for p in range(2, fb_cut + 1) if _isp_mr(p)]

    def _fac_lps(n):
        for p in ps_fb:
            while n % p == 0:
                n //= p
        lps = []
        if n == 1:
            return lps
        stk = [n]
        while stk:
            x = stk.pop()
            if x == 1:
                continue
            if _isp_mr(x):
                lps.append(x)
                continue
            fac = None
            for c in (1, 2, 3, 5, 7, 11, 13):
                y, z, g = 2, 2, 1
                while g == 1:
                    y = (y * y + c) % x
                    z = (z * z + c) % x
                    z = (z * z + c) % x
                    g = math.gcd(abs(y - z), x)
                if 1 < g < x:
                    fac = g
                    break
            assert fac is not None
            stk.extend((fac, x // fac))
        return sorted(lps)

    mf = [tuple(x) for x in cert20k["miss_f"]]
    mg = [tuple(x) for x in cert20k["miss_g"]]
    assert len(mf) == 40 and len(mg) == 32
    for p, s, t in mf:
        _chk_t3(1, p, s, t)
    for p, s, t in mg:
        _chk_t3(0, p, s, t)

    def _hm(ab, nf, ng):
        a, b = ab[:8], ab[8:]
        return any(nf % p == 0 and (_ev_p(a, s, p) - t * _ev_p(b, s, p)) % p == 0 for p, s, t in mf) or any(
            ng % p == 0 and (_ev_p(a, s, p) - t * _ev_p(b, s, p)) % p == 0 for p, s, t in mg
        )

    arm_names = ("f_ctrl", "f_d1", "g_ctrl", "g_d1")
    arm_stats, max_kh = {}, 0.0
    for nm in arm_names:
        hist = cert20k["counts_hist_by_arm"][nm]
        assert sum(int(fr) for _, fr in hist) == 5000 and all(int(c) >= 35 and int(fr) > 0 for c, fr in hist)
        mean = sum(int(c) * int(fr) for c, fr in hist) / 5000.0
        var = sum(int(fr) * ((int(c) - mean) ** 2) for c, fr in hist) / 4999.0
        kh = max(0.0, (var - mean) / (mean * mean))
        assert kh < 0.05
        max_kh = max(max_kh, kh)
        arm_stats[nm] = {"n": 5000, "min": min(int(c) for c, _ in hist), "mean": round(mean, 2), "k_hat": round(kh, 5)}
    min_wits_ok = links_ok = 0
    for nm in arm_names:
        mw = cert20k["min_orbit_witnesses"][nm]
        sd, q, s, t, nA, nB = int(mw["sd"]), int(mw["q"]), int(mw["s"]), int(mw["t"]), int(mw["nA"]), int(mw["nB"])
        _chk_t3(sd, q, s, t)
        assert nA == (nA_num * q) // n_den and nB == (nB_num * q) // n_den < q
        assert int(mw["cnt_uniq"]) == arm_stats[nm]["min"] and len(mw["witness_rels"]) >= 10
        seen_n = set()
        for rel in mw["witness_rels"]:
            ab = rel["ab"]
            assert len(ab) == 16 and math.gcd(*ab) == 1 and (_ev_p(ab[:8], s, q) - t * _ev_p(ab[8:], s, q)) % q == 0
            nf, ng = _ev_t3(ab)
            if sd == 0:
                assert ng % q == 0
                ng //= q
            else:
                assert nf % q == 0
                nf //= q
            assert nf > 0 and ng > 0 and not _hm(ab, nf, ng) and (nf, ng) not in seen_n
            seen_n.add((nf, ng))
            lpf, lpg = _fac_lps(nf), _fac_lps(ng)
            assert all(p <= nB < q for p in lpf) and all(p <= nB < q for p in lpg)
            assert sum(1 for p in lpf if p <= nA) <= kA_m and sum(1 for p in lpf if p > nA) <= kB_m
            assert sum(1 for p in lpg if p <= nA) <= kA_m and sum(1 for p in lpg if p > nA) <= kB_m
            min_wits_ok += 1
    for ch in cert20k["d2_chains_strict"]:
        par, ch1, ch2 = ch["par"], ch["ch1"], ch["ch2"]
        assert fb_cut < ch2[1] < ch1[1] < par[1]
        for ide in (par, ch1, ch2):
            _chk_t3(*ide)
        for ab, pid, cid in ((ch["ab0"], par, ch1), (ch["ab1"], ch1, ch2), (ch["ab2"], ch2, None)):
            assert len(ab) == 16 and math.gcd(*ab) == 1
            assert (_ev_p(ab[:8], pid[2], pid[1]) - pid[3] * _ev_p(ab[8:], pid[2], pid[1])) % pid[1] == 0
            nf, ng = _ev_t3(ab)
            if pid[0] == 0:
                assert ng % pid[1] == 0
                ng //= pid[1]
            else:
                assert nf % pid[1] == 0
                nf //= pid[1]
            assert nf > 0 and ng > 0 and not _hm(ab, nf, ng)
            lpf, lpg = _fac_lps(nf), _fac_lps(ng)
            assert all(p < pid[1] for p in lpf) and all(p < pid[1] for p in lpg)
            if cid is not None:
                assert (_ev_p(ab[:8], cid[2], cid[1]) - cid[3] * _ev_p(ab[8:], cid[2], cid[1])) % cid[1] == 0
                assert cid[1] in (lpf if cid[0] == 1 else lpg)
            else:
                assert not lpf and not lpg
            links_ok += 1
    assert min_wits_ok == 40 and links_ok == 12

    # 5. 12,400-root real-2-core multilevel campaign + full bit-exact 11-node recursive depth-2 tree replay
    ml_camp = tbl["h39_multilevel_2core_campaign"]
    ps_ml, pl_ml = ml_camp["per_setting"], ml_camp["pooled"]
    assert ml_camp["schema"] == "h39_multilevel_2core_campaign_v1"
    assert pl_ml["roots"] == sum(int(v["roots"]) for v in ps_ml.values()) == 12400 and float(pl_ml["oe_fail"]) < 1.0
    mf_ml = {int(x[0]) for x in ml_camp["real_2core_fb_missing"]["f_miss_orbs"]}
    mg_ml = {int(x[0]) for x in ml_camp["real_2core_fb_missing"]["g_miss_orbs"]}

    def _replay_ml(nd: dict) -> int:
        q, s, t = int(nd["q"]), int(nd["s"]), int(nd["t"])
        sd = int(nd["side"] if "side" in nd else nd["sd"])
        nB = int(nd["nB"])
        assert _isp_mr(q) and nB == (95 * q) // 100 < q and _ev_p(H39, s, q) == 0
        a, b = nd["a"], nd["b"]
        assert len(a) == 8 and len(b) == 8 and math.gcd(*[abs(int(v)) for v in a + b]) == 1
        assert (_ev_p(a, s, q) - t * _ev_p(b, s, q)) % q == 0
        nf, ng = _ev_t3(a + b)
        assert nf == int(nd["nf_exact"]) and ng == int(nd["ng_exact"]) and (nf if sd == 0 else ng) % q == 0
        rf = nf // q if sd == 0 else nf
        rg = ng // q if sd == 1 else ng
        assert math.prod(int(p) ** int(e) for p, e in nd["fb_factors_f"]) * math.prod(int(p) ** int(e) for p, e in nd["lp_factors_f"]) == rf
        assert math.prod(int(p) ** int(e) for p, e in nd["fb_factors_g"]) * math.prod(int(p) ** int(e) for p, e in nd["lp_factors_g"]) == rg
        for p, _ in nd["fb_factors_f"]:
            assert 2 <= int(p) <= 16384 and _isp_mr(int(p)) and int(p) not in mf_ml
        for p, _ in nd["fb_factors_g"]:
            assert 2 <= int(p) <= 16384 and _isp_mr(int(p)) and int(p) not in mg_ml
        for p, _ in nd["lp_factors_f"] + nd["lp_factors_g"]:
            assert 16384 < int(p) <= nB < q and _isp_mr(int(p))
        cnt = 1
        if "children" in nd:
            exp_ch = {(0, int(p)) for p, _ in nd["lp_factors_f"]} | {(1, int(p)) for p, _ in nd["lp_factors_g"]}
            assert {(int(ch["side"]), int(ch["q"])) for ch in nd["children"]} == exp_ch
            for ch in nd["children"]:
                assert int(ch["q"]) < q and int(ch["depth"]) == int(nd["depth"]) + 1
                cnt += _replay_ml(ch)
        return cnt

    ml_nodes = sum(_replay_ml(mw) for mw in ml_camp["live_witnesses"])
    assert len(ml_camp["live_witnesses"]) == 3 and ml_nodes == 11
    # 6. Dataset C: 40-orbit exact deg-(72,24) high-mu (mean_M=67.90, 0/40 empty on F1..F4) + K=4 split-ball + 3-tier 11x ladder
    c95 = _load_deg72_himu95_b85()
    assert c95 is not None and c95["schema"] == "h39_exact_deg72_himu95_r41clean_v1"
    assert c95["tower"]["deg_Q"] == [72, 24] and c95["tower"]["zero_degree_reduction"] is True and c95["tower"]["evaluator"] == "_ev_deg72"
    assert c95["params"]["strict_decreasing_r41_clean"] is True and c95["params"]["zero_r41_violations"] is True
    assert int(c95["params"]["n_orbits_total"]) == 40 and int(c95["params"]["n_per_arm"]) == 20 and int(c95["params"]["n_filter_states"]) == 4
    c95_states = c95["filter_states_4"]
    assert len(c95_states) == 4
    c95_rows, c95_qs = [], []
    for anm in ("f_ctrl", "f_d1"):
        col = c95["cols_by_arm"][anm]
        assert len(col["dq"]) == 20
        cur_q = 0
        for i in range(20):
            assert int(col["dq"][i]) > 0
            cur_q += int(col["dq"][i])
            assert _isp_mr(cur_q) and 1024 < (35 * cur_q) // 100 < (80 * cur_q) // 100 < cur_q
            assert sum(col["q4_geom"][i]) == int(col["m_F1"][i])
            assert int(col["m_F4"][i]) <= int(col["m_F2"][i]) <= int(col["m_F1"][i]) <= int(col["m_raw"][i])
            assert int(col["m_F4"][i]) <= int(col["m_F3"][i]) <= int(col["m_F1"][i])
            c95_qs.append(cur_q)
            c95_rows.append((
                [int(col["m_F1"][i]), int(col["m_F2"][i]), int(col["m_F3"][i]), int(col["m_F4"][i])],
                [col["mu_F1_x100"][i] / 100.0, col["mu_F2_x100"][i] / 100.0, col["mu_F3_x100"][i] / 100.0, col["mu_F4_x100"][i] / 100.0],
                col["q4_geom"][i],
            ))
    assert len(set(c95_qs)) == 40 and set(c95_qs).isdisjoint(a4_qs)
    c95_fano_states = []
    for si in range(4):
        xs_c = [r[0][si] for r in c95_rows]
        mus_c = [r[1][si] for r in c95_rows]
        mn_c, sc_c = sum(xs_c) / 40.0, sum(xs_c) / sum(mus_c)
        rv_c = sum((x - sc_c * u) ** 2 for x, u in zip(xs_c, mus_c)) / 39.0
        assert sum(1 for x in xs_c if x == 0) == 0
        st_rec = c95["states_F1_to_F4_summary"][f"F{si+1}"]["pooled_40"]
        assert int(st_rec["n_empty"]) == 0 and int(st_rec["min_M"]) == min(xs_c) and int(st_rec["max_M"]) == max(xs_c)
        assert abs(float(st_rec["mean_M"]) - mn_c) < 1e-3 and abs(float(st_rec["fano_mu_adj"]) - rv_c / mn_c) < 2e-3
        c95_fano_states.append(round(rv_c / mn_c, 4))
    sb_c = c95["split_ball_k4_within_vs_between"]["geom_quadrants"]
    tot_k = [sum(r[2][k] for r in c95_rows) for k in range(4)]
    ps_k = [tk / float(sum(tot_k)) for tk in tot_k]
    chi2_s = sum(((r[2][k] - r[0][0] * ps_k[k]) ** 2) / (r[0][0] * ps_k[k]) for r in c95_rows for k in range(4))
    assert abs(float(sb_c["D_within_per_df"]) - chi2_s / 120.0) < 2e-3
    lad_c = c95["identical_tower_fano_ladder"]["wls_slope_fit"]
    c95_w8_ok = c95_par4_ok = 0
    for w in c95["live_witnesses_8"]:
        sd, q, s, t = int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"])
        _chk_deg72_u(sd, q, s, t, -5)
        _chk_d1_rel(w["ab"], sd, q, s, t, (80 * q) // 100, w["lpf"], w["lpg"], -5, 80)
        _chk_a4_mask(w["ab"], sd, q, w["lpf"], w["lpg"], int(w["state_mask"]))
        if w["arm"] == "f_d1":
            p = w["parent_k1"]
            assert p is not None and q <= (80 * int(p["q"])) // 100 < int(p["q"]) and q in p["lpf"]
            _chk_deg72_u(int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), -5)
            _chk_d1_rel(p["ab"], int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), (80 * int(p["q"])) // 100, p["lpf"], p["lpg"], -5, 80)
            c95_par4_ok += 1
        c95_w8_ok += 1
    assert c95_w8_ok == 8 and c95_par4_ok == 4
    c95_out = {
        "present": True,
        "n_orbits": 40,
        "disjoint_from_dataset_a": True,
        "pooled_empty_F1_F4": [0, 0, 0, 0],
        "mean_M_F1": float(c95["pooled_F1"]["mean_M"]),
        "fano_mu_adj_F1_F4": c95_fano_states,
        "d1_over_ctrl_F1": float(c95["d1_over_ctrl_F1"]["f_mean_M_ratio"]),
        "quadrant_balance_ps": [round(x, 4) for x in ps_k],
        "quadrant_uniformity_D_per_df": round(chi2_s / 120.0, 4),
        "ladder_3tier_c_hat_F0eq1": float(lad_c["constrained_F0_eq_1"]["c_hat"]),
        "live_witnesses_8_ok": c95_w8_ok,
        "parent_k1_links_4_ok": c95_par4_ok,
    }
    # 7. Dataset D: Top-1% worst-LLL extreme-tail exact deg-(72,24) (20 orbits, 0/20 empty F1..F4) + 98%-deleted tail stress (60x100=6000 pairs/band)
    dt = _load_deg72_extremetail_b85()
    assert dt is not None and dt["schema"] == "h39_exact_deg72_extremetail_r41clean_v1"
    assert dt["tower"]["deg_Q"] == [72, 24] and dt["tower"]["zero_degree_reduction"] is True and dt["tower"]["evaluator"] == "_ev_deg72"
    assert dt["params"]["strict_decreasing_r41_clean"] is True and dt["params"]["zero_r41_violations"] is True
    assert int(dt["params"]["n_extreme_orbits"]) == 20 and int(dt["params"]["n_per_arm"]) == 10 and len(dt["filter_states_4"]) == 4
    dt_rows, dt_qs = [], []
    for anm in ("f_ctrl_ext", "f_d1_ext"):
        col = dt["cols_by_arm"][anm]
        assert len(col["dq"]) == 10
        cur_q = 0
        for i in range(10):
            assert int(col["dq"][i]) > 0
            cur_q += int(col["dq"][i])
            assert _isp_mr(cur_q) and 1024 < (35 * cur_q) // 100 < (80 * cur_q) // 100 < cur_q
            assert int(col["m_F4"][i]) <= int(col["m_F2"][i]) <= int(col["m_F1"][i]) <= int(col["m_raw"][i])
            assert int(col["m_F4"][i]) <= int(col["m_F3"][i]) <= int(col["m_F1"][i])
            if anm == "f_ctrl_ext":
                assert int(col["pct1000_x100"][i]) >= 9900
            dt_qs.append(cur_q)
            dt_rows.append([int(col["m_F1"][i]), int(col["m_F2"][i]), int(col["m_F3"][i]), int(col["m_F4"][i])])
    assert len(set(dt_qs)) == 20 and set(dt_qs).isdisjoint(a4_qs) and set(dt_qs).isdisjoint(c95_qs)
    for si in range(4):
        xs_d = [r[si] for r in dt_rows]
        st_d = dt["part1_states_F1_to_F4"][f"F{si+1}"]
        assert sum(1 for x in xs_d if x == 0) == 0 == int(st_d["n_empty"])
        assert min(xs_d) == int(st_d["min_M"]) and max(xs_d) == int(st_d["max_M"])
        assert abs(sum(xs_d) / 20.0 - float(st_d["mean_M"])) < 1e-3
    p2_d = dt["part2_tail98_adversarial_filter_stress"]
    assert int(p2_d["n_orbits_total"]) == 60 and int(p2_d["n_adversarial_states"]) == 100 and int(p2_d["pairs_per_band"]) == 6000
    for bk in ("t_tail_98", "t_tail_95", "t_tail_90", "t_tail_85"):
        b_d = p2_d["bands"][bk]
        assert float(b_d["tail_delete_prob"]) == 0.98 and float(b_d["tail_retain_prob"]) == 0.02
        p60 = b_d["pooled_60"]
        assert int(p60["n_pairs"]) == 6000 and abs(float(p60["empty_rate"]) - int(p60["n_empty_pairs"]) / 6000.0) < 1e-6
    assert all(int(p2_d["bands"][bk]["pooled_60"]["n_empty_pairs"]) == 0 for bk in ("t_tail_98", "t_tail_95", "t_tail_90"))
    dt_w6_ok = dt_par3_ok = 0
    for w in dt["live_witnesses_6"]:
        sd, q, s, t = int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"])
        _chk_deg72_u(sd, q, s, t, -5)
        _chk_d1_rel(w["ab"], sd, q, s, t, (80 * q) // 100, w["lpf"], w["lpg"], -5, 80)
        _chk_a4_mask(w["ab"], sd, q, w["lpf"], w["lpg"], int(w["state_mask"]))
        if w["arm"] == "f_d1_ext":
            p = w["parent_k1"]
            assert p is not None and q <= (80 * int(p["q"])) // 100 < int(p["q"]) and q in p["lpf"]
            _chk_deg72_u(int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), -5)
            _chk_d1_rel(p["ab"], int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), (80 * int(p["q"])) // 100, p["lpf"], p["lpg"], -5, 80)
            dt_par3_ok += 1
        dt_w6_ok += 1
    assert dt_w6_ok == 6 and dt_par3_ok == 3
    dt_out = {
        "present": True,
        "n_extreme_orbits": 20,
        "disjoint_from_datasets_a_and_c": True,
        "pooled_empty_F1_F4": [0, 0, 0, 0],
        "mean_M_F1": float(dt["part1_pooled_20_F1"]["mean_M"]),
        "min_M_F1": int(dt["part1_pooled_20_F1"]["min_M"]),
        "obs_over_mu_F1": float(dt["part1_pooled_20_F1"]["obs_over_mu_pred"]),
        "fano_mu_adj_F1": float(dt["part1_pooled_20_F1"]["fano_mu_adj"]),
        "oe_ext_over_typ_dataset_c": float(dt["part1_extreme_vs_typical_dataset_C"]["obs_over_mu_ratio_ext_over_typ"]),
        "tail98_empty_pairs_t98_t95_t90_t85": [int(p2_d["bands"][bk]["pooled_60"]["n_empty_pairs"]) for bk in ("t_tail_98", "t_tail_95", "t_tail_90", "t_tail_85")],
        "tail98_t90_min_M": int(p2_d["bands"]["t_tail_90"]["pooled_60"]["worst_min_M_across_all_pairs"]),
        "live_witnesses_6_ok": dt_w6_ok,
        "parent_k1_links_3_ok": dt_par3_ok,
    }
    # 8. Dataset E: 12-orbit exact deg-(72,24) 4th rung high-mu (mean_M=87.75 [73..112], 0/12 empty F1..F4, 4 live wits + 2 parent_k1)
    _h = Path(__file__).resolve().parent
    de_p = ((_h / "files") if (_h / "files").is_dir() else _h) / "h39_exact_deg72_himu110_r41clean.b85"
    de = json.loads(lzma.decompress(base64.b85decode(de_p.read_bytes().strip())).decode("utf-8"))
    assert de["schema"] == "h39_exact_deg72_himu110_r41clean_v1" and de["tower"]["zero_degree_reduction"] is True
    assert de["params"]["strict_r41_clean"] is True and len(de["orbits_12"]) == 12
    f1s_e = [o["m_F1_F4"][0] for o in de["orbits_12"]]
    assert abs(sum(f1s_e) / 12.0 - float(de["pooled_F1"]["mean_M"])) < 0.01 and min(f1s_e) == int(de["pooled_F1"]["min_M"])
    assert all(min(o["m_F1_F4"]) > 0 for o in de["orbits_12"])
    de_w4_ok = de_par2_ok = 0
    for w in de["live_witnesses_4"]:
        sd, q, s, t = int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"])
        _chk_deg72_u(sd, q, s, t, -5)
        _chk_d1_rel(w["ab"], sd, q, s, t, (80 * q) // 100, w["lpf"], w["lpg"], -5, 80)
        if w.get("parent_k1"):
            p = w["parent_k1"]
            assert q <= (80 * int(p["q"])) // 100 < int(p["q"]) and q in p["lpf"]
            _chk_deg72_u(int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), -5)
            _chk_d1_rel(p["ab"], int(p["sd"]), int(p["q"]), int(p["s"]), int(p["t"]), (80 * int(p["q"])) // 100, p["lpf"], p["lpg"], -5, 80)
            de_par2_ok += 1
        de_w4_ok += 1
    assert de_w4_ok == 4 and de_par2_ok == 2
    def _raw_fano_cv2(xs):
        n = len(xs)
        m = sum(xs) / float(n)
        v = sum((x - m) ** 2 for x in xs) / float(max(1, n - 1))
        return round(v / m, 4), round(v / (m * m), 5)
    raw_400_f1_f4 = {
        arm: {
            fn: _raw_fano_cv2(a400["cols_by_arm"][arm][f"m_{fn.lower()}"])
            for fn in ("F1", "F2", "F3", "F4")
        }
        for arm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1")
    }
    raw_c95_f1_f4 = {
        fn: _raw_fano_cv2(c95["cols_by_arm"]["f_ctrl"][f"m_{fn}"] + c95["cols_by_arm"]["f_d1"][f"m_{fn}"])
        for fn in ("F1", "F2", "F3", "F4")
    }
    raw_de_f1_f4 = {
        fn: _raw_fano_cv2([o["m_F1_F4"][i] for o in de["orbits_12"]])
        for i, fn in enumerate(("F1", "F2", "F3", "F4"))
    }
    de_out = {
        "present": True, "n_orbits": 12, "empty_F1_F4": [0, 0, 0, 0],
        "mean_M_F1": float(de["pooled_F1"]["mean_M"]), "min_M_F1": int(de["pooled_F1"]["min_M"]),
        "fano_mu_adj_F1": float(de["pooled_F1"]["fano_mu_adj"]),
        "raw_marginal_fano_cv2_F1_F4": raw_de_f1_f4,
        "live_witnesses_4_ok": de_w4_ok, "parent_k1_links_2_ok": de_par2_ok,
    }
    c95_out["raw_marginal_fano_cv2_F1_F4"] = raw_c95_f1_f4
    return {
        "ok": True,
        "exact_deg72_raw_marginal_fano_cv2_400_F1_F4": raw_400_f1_f4,
        "prod_survey_ideals": 30400,
        "prod_survey_discarded": 0,
        "prod_reached_children": 448,
        "prod_highbit_pairs": 384,
        "prod_live_witnesses_ok": prod_wits_ok,
        "exact_deg72_4arm_orbits": 100,
        "exact_deg72_4arm_empty": int(d1["pooled_2core"]["n_empty"]),
        "exact_deg72_4arm_mean_M": d1["pooled_2core"]["mean_M"],
        "exact_deg72_4arm_arms": {
            an: {k: d1["arms_2core"][an][k] for k in ("mu_pred_mean", "obs_over_mu_pred", "fano_mu_adj", "mean_M")}
            for an in ("f_ctrl", "f_d1", "g_ctrl", "g_d1")
        },
        "exact_deg72_4arm_fb_rels_ok": d1_fb_rels_ok,
        "exact_deg72_4arm_chain_hops_ok": d1_chain_hops_ok,
        "exact_deg72_highmu_400": {
            "n_orbits": 400,
            "n_states_F1_F4": 4,
            "pooled_empty_F1_F4": [int(a400["post_filter_states_F1_F4"][s]["pooled_400"]["n_empty"]) for s in ("F1", "F2", "F3", "F4")],
            "d1_empty_F1": 0,
            "f_empty_F1": 0,
            "mean_M_F1": float(a400["post_filter_states_F1_F4"]["F1"]["pooled_400"]["mean_M"]),
            "fano_mu_adj_F1": float(a400["post_filter_states_F1_F4"]["F1"]["pooled_400"]["fano_mu_adj"]),
            "q4_orth_defect_empty": int(a400["ideal_stratum_concentration"]["pooled_400_by_orth_defect"]["Q4"]["n_empty"]),
            "live_witnesses_16_ok": a4_w16_ok,
            "full_ball_rels_ok": a4_fb_rels_ok,
        },
        "exact_deg72_himu95_40": c95_out,
        "exact_deg72_extremetail_20": dt_out,
        "exact_deg72_multilevel_240": {
            "n_roots": int(ml72["pooled"]["roots"]),
            "d1_att": int(ml72["pooled"]["1st_att"]),
            "fail_d1": int(ml72["pooled"]["fail_d1"]),
            "d2_att": int(ml72["pooled"]["d2_att"]),
            "fail_d2": int(ml72["pooled"]["fail_d2"]),
            "oe_work": float(ml72["pooled"]["oe_work"]),
            "max_c_bday": float(ml72["pooled"]["max_c_bday"]),
            "live_depth2_trees": 3,
            "live_nodes_replayed": ml72_nodes,
        },
        "himu250_r41clean_1000": {
            "tower_model": "H_39_t3_subtower_deg24_8_ev_t3",
            "deg_Q": [24, 8],
            "n_orbits": 1000,
            "n_empty": 0,
            "mean_M": hm["pooled_2core"]["mean_M"],
            "d1_over_ctrl": hm["d1_over_ctrl"],
            "min_rels_ok": hm_min_rels_ok,
            "d1_parent_wits_ok": hm_d1_wits_ok,
        },
        "joint_smooth_700k_pairs": 700000,
        "joint_smooth_700k_hits": 34865,
        "joint_smooth_700k_obs_over_mod": jpl["pooled_obs_over_mod_joint"],
        "joint_smooth_700k_se": jpl["pooled_se"],
        "cohort_20k_min": min(arm_stats[nm]["min"] for nm in arm_names),
        "cohort_20k_max_kh": round(max_kh, 5),
        "cohort_20k_q_adj_fano_range": [
            min(float(v["q_adj_fano"]) for v in cert20k["arm_summaries"].values()),
            max(float(v["q_adj_fano"]) for v in cert20k["arm_summaries"].values()),
        ],
        "cohort_20k_wits_ok": min_wits_ok,
        "cohort_20k_links_ok": links_ok,
        "multilevel_roots": 12400,
        "multilevel_rels_2core": int(ml_camp["real_2core_fb"]["rels_2core"]),
        "multilevel_oe_fail": pl_ml["oe_fail"],
        "multilevel_nodes_replayed": ml_nodes,
        "split_factor_count_gates_verified": True,
        "deg72_witness_split_gate_max_obs": _sg_obs,
        "exact_deg72_himu110_12": de_out,
    }
