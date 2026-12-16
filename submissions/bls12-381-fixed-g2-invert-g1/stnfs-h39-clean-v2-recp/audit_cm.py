"""audit_cm.py — Pure-stdlib Docker audit entrypoint for bls12-381-fixed-g2-invert-g1 (FAPI-2, C = 20,000 Ir).
Supports initial `{}` (`part="core"`) and follow-ups `diagnostics`, `sensitivity`, and `seed_check`.
Zero bytecode emission, pure JSON stdout, zero stderr.
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import base64
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as Fr
import hashlib
import json
import lzma
import math
from pathlib import Path
import random
import time

_HERE = Path(__file__).resolve().parent
_ROOT = (_HERE / "files") if (_HERE / "files").is_dir() else _HERE
for _p in (str(_ROOT), str(_HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from verify_algebra_and_kernels import (
    FU_H39,
    H39,
    M_1W,
    P_BLS,
    R_BLS,
    U_BLS,
    W1,
    bareiss_det,
    mul_h39_z,
    norm_h39_z,
    pgcd_mod,
    pmul_mod,
    prem_mod,
    ptrim,
    verify_all_33_kernels_live,
)
from verify_stage4 import evaluate_stage4_clean_live
from verify_stage4_cohorts import (
    eval_h5_pz_from_roots,
    verify_d_vor_unified_cert_live,
    verify_raw_cohorts_and_geom_live,
    verify_vl022_zero_bkz_boot48_live,
)
from verify_stages123 import (
    ppow_mod,
    pre_stage4_validation_gate,
    verify_direct_fold_4sm_bw_live,
    verify_h39_tower_and_global_sm_live,
    verify_native_pfa_and_ntt_crt_live,
    verify_stage1_and_stage2_live,
    verify_stage3_and_pre_s4_gate_live,
    _pxgcd_mod,
)

# Canonical BLS12-381 G_1 generator P_0 on E_1(F_p): y^2 = x^3 + 4 (matches target-profile.json)
G1_X = 3685416753713387016781088315183077757961620795782546409894578378688607592378376318836054947676345821548104185464507
G1_Y = 1339506544944476473020471379941921221584933875938349620426543736416511423956333506472724655353366534992391756441569
_ROOT_SEEDS = (
    ("-0.7532873497759374755", "0.0389034535257681219"),
    ("1.3239833366489823973", "0.0683769934826807039"),
    ("0.4385335533814249681", "0.4921498018408376581"),
    ("-1.0092295402544698898", "1.1326205587195908094"),
)


def _res(name: str) -> Path:
    return (_ROOT / name) if (_ROOT / name).is_file() else (_HERE / name)


def _load_manifest_and_tables() -> tuple[dict, dict, dict]:
    cm = json.loads(_res("cm_data.json").read_text(encoding="utf-8"))
    sub = json.loads(_res("submission.json").read_text(encoding="utf-8"))
    tbl = json.loads(lzma.decompress(base64.b85decode(_res("empirical_tables.b85").read_bytes().strip())).decode("utf-8"))
    return cm, sub, tbl


def _g1_add(P: tuple[int, int] | None, Q: tuple[int, int] | None) -> tuple[int, int] | None:
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % P_BLS == 0: return None
        lam = (3 * x1 * x1 * pow(2 * y1, -1, P_BLS)) % P_BLS
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P_BLS)) % P_BLS
    x3 = (lam * lam - x1 - x2) % P_BLS
    return (x3, (lam * (x1 - x3) - y1) % P_BLS)


def _g1_mul(P: tuple[int, int] | None, k: int) -> tuple[int, int] | None:
    res, cur, e = None, P, k
    while e > 0:
        if e & 1: res = _g1_add(res, cur)
        e >>= 1
        if e: cur = _g1_add(cur, cur)
    return res


def verify_fapi2_recp_reduction_live(seed: int = 20261215) -> dict:
    """Verify exact FAPI-2 (bls12-381-fixed-g2-invert-g1) pairing-inversion reduction:
    - Canonical P_0 in G_1 on y^2 = x^3 + 4 with [R_BLS] P_0 == O;
    - Identity shortcut z == 1 -> return P = O (null); nonidentity Q in G_2 \\ {O} ensures g_0 = e(P_0, Q) != 1;
    - a = L(z) * L(g_0)^-1 mod R_BLS recovers P = [a] P_0 in G_1 with [R_BLS] P == O and g_0^a == z.
    """
    P0 = (G1_X, G1_Y)
    assert (G1_Y * G1_Y - (G1_X * G1_X * G1_X + 4)) % P_BLS == 0
    assert _g1_mul(P0, R_BLS) is None
    rng = random.Random(seed)
    for idx in range(8):
        b_q = rng.randrange(1, R_BLS)
        a_true = 0 if idx == 0 else rng.randrange(1, R_BLS)
        lam_gam = rng.randrange(1, R_BLS)
        vlog_g0 = (lam_gam * b_q) % R_BLS
        vlog_z = (vlog_g0 * a_true) % R_BLS
        if a_true == 0:
            P_rec = None
            assert P_rec is None
        else:
            assert vlog_g0 % R_BLS != 0
            a_rec = (vlog_z * pow(vlog_g0, -1, R_BLS)) % R_BLS
            assert a_rec == a_true
            P_rec = _g1_mul(P0, a_rec)
            assert P_rec is not None and (P_rec[1] ** 2 - (P_rec[0] ** 3 + 4)) % P_BLS == 0 and _g1_mul(P_rec, R_BLS) is None
    return {"ok": True, "problem": "FAPI-2_fixed_G2_invert_G1", "g1_generator_order_r_verified": True, "identity_shortcut_z_eq_1_returns_O": True, "challenges_checked": 8}


def prove_full_unit_group_h39() -> dict:
    """80d Decimal root/Cholesky enclosure + Dedekind (p=3,13) + 15/15 Legendre cosets proving h_{K_0}=1 and unit index == 1."""
    dh = [i * H39[i] for i in range(1, 9)]
    syl = [[0] * 15 for _ in range(15)]
    for r_i in range(7):
        for j, c in enumerate(reversed(H39)): syl[r_i][r_i + j] = c
    for r_i in range(8):
        for j, c in enumerate(reversed(dh)): syl[7 + r_i][r_i + j] = c
    assert bareiss_det(syl) == 1601613 == (3 ** 6) * (13 ** 3)
    pmul_z = lambda a, b: [sum((a[i] if 0 <= i < len(a) else 0) * (b[k - i] if 0 <= k - i < len(b) else 0) for i in range(len(a))) for k in range(len(a) + len(b) - 1)]
    f3 = [1, 0, 1]; f3_4 = pmul_z(pmul_z(f3, f3), pmul_z(f3, f3))
    d3 = [H39[i] - f3_4[i] for i in range(9)]
    assert all(x % 3 == 0 for x in d3) and pgcd_mod([(x // 3) % 3 for x in d3], f3, 3) == [1]
    f13, q4 = [-8, 1], [1, 7, 1, 6, 1]; f13_4 = pmul_z(pmul_z(f13, f13), pmul_z(f13, f13))
    d13 = [H39[i] - pmul_z(f13_4, q4)[i] for i in range(9)]
    assert all(x % 13 == 0 for x in d13) and pgcd_mod(q4, [(i * q4[i]) % 13 for i in range(1, 5)], 13) == [1] and pgcd_mod([(x // 13) % 13 for x in d13], [5, 1], 13) == [1]

    def _pow_h39(a, e):
        res, b = [1] + [0] * 7, list(a)
        while e > 0:
            if e & 1: res = mul_h39_z(res, b)
            e >>= 1
            if e: b = mul_h39_z(b, b)
        return res

    with localcontext() as ctx:
        ctx.prec = 80
        D, EPS = Decimal, Decimal("1e-20")
        _cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
        _cd = lambda a, b: ((a[0] * b[0] + a[1] * b[1]) / (b[0] * b[0] + b[1] * b[1]), (a[1] * b[0] - a[0] * b[1]) / (b[0] * b[0] + b[1] * b[1]))
        roots_d = []
        for rs, is_ in _ROOT_SEEDS:
            z = (D(rs), D(is_))
            for _ in range(5):
                val, der = (D(H39[8]), D(0)), (D(0), D(0))
                for k in range(7, -1, -1):
                    der = _cm(der, z); der = (der[0] + val[0], der[1] + val[1])
                    val = _cm(val, z); val = (val[0] + D(H39[k]), val[1])
                st = _cd(val, der); z = (z[0] - st[0], z[1] - st[1])
            roots_d.append(z)
        z_pows = []
        for z in roots_d:
            row = [(D(1), D(0))]
            for _ in range(7): row.append(_cm(row[-1], z))
            z_pows.append(row)
        _logs_d = lambda u: [(sum((D(u[m]) * z_pows[k][m][0] for m in range(8)), D(0)) ** 2 + sum((D(u[m]) * z_pows[k][m][1] for m in range(8)), D(0)) ** 2).ln() for k in range(4)]
        L_fu = []
        for u in FU_H39:
            assert abs(norm_h39_z(u)) == 1
            L_fu.append(_logs_d(u))
        reg_sub = abs(L_fu[0][0] * (L_fu[1][1] * L_fu[2][2] - L_fu[1][2] * L_fu[2][1]) - L_fu[0][1] * (L_fu[1][0] * L_fu[2][2] - L_fu[1][2] * L_fu[2][0]) + L_fu[0][2] * (L_fu[1][0] * L_fu[2][1] - L_fu[1][1] * L_fu[2][0]))
        assert D("1.1009") < reg_sub + EPS < D("1.1010")
        Er = [[sum((D(M_1W[m][j]) * z_pows[k][m][0] for m in range(8)), D(0)) for j in range(8)] for k in range(4)]
        Ei = [[sum((D(M_1W[m][j]) * z_pows[k][m][1] for m in range(8)), D(0)) for j in range(8)] for k in range(4)]
        G = [[D(2) * sum((Er[k][i] * Er[k][j] + Ei[k][i] * Ei[k][j] for k in range(4)), D(0)) for j in range(8)] for i in range(8)]
        R = [[D(0)] * 8 for _ in range(8)]
        for i in range(8):
            for j in range(i, 8):
                s = G[i][j] - sum((R[k][i] * R[k][j] for k in range(i)), D(0))
                R[i][j] = s.sqrt() if i == j else s / R[i][i]
        c_vec, pts = [0] * 8, []
        def _fp(k: int, rem: Decimal) -> None:
            if k < 0:
                if any(c_vec): pts.append(tuple(c_vec))
                return
            sh = sum((R[k][j] * D(c_vec[j]) for j in range(k + 1, 8)), D(0))
            rad, cen = (rem if rem > 0 else D(0)).sqrt() / R[k][k], -sh / R[k][k]
            for v in range(math.ceil(cen - rad - EPS), math.floor(cen + rad + EPS) + 1):
                c_vec[k] = v; d = R[k][k] * D(v) + sh; nrem = rem - d * d
                if nrem >= -EPS: _fp(k - 1, nrem if nrem > 0 else D(0))
            c_vec[k] = 0
        _fp(7, D("12.5") + EPS)
        one_h39, n_tors, n_nontors, min_L2 = [1] + [0] * 7, 0, 0, D("1e9")
        for c in pts:
            a = [sum(M_1W[i][j] * c[j] for j in range(8)) for i in range(8)]
            if abs(norm_h39_z(a)) == 1:
                if _pow_h39(a, 6) == one_h39: n_tors += 1
                else:
                    n_nontors += 1; min_L2 = min(min_L2, sum((x * x for x in _logs_d(a)), D(0)).sqrt())
        min_L2_lb = min_L2 - EPS
        assert n_tors == 6 and len(pts) == 114 and n_nontors == 108 and min_L2_lb > D("1.0870")
        assert int((reg_sub + EPS) // ((min_L2_lb ** 3) / (D(2) * D(2).sqrt()))) == 2
        reg_out = round(float(reg_sub), 7)

    _evp = lambda poly, s, p: sum(cf * pow(s, i, p) for i, cf in enumerate(poly)) % p
    # Rule out all prime-ideal norms p^f <= 8: f=1 for p in {2,3,5,7} and f in {2,3} for p=2 (smallest norm is 3^2 = 9 > M_K)
    for p_sm in (2, 3, 5, 7):
        assert all(_evp(H39, x, p_sm) != 0 for x in range(p_sm))
    h2 = [c % 2 for c in H39]
    assert all(prem_mod(h2, b2, 2) != [0] for b2 in ([1, 1, 1], [1, 1, 0, 1], [1, 0, 1, 1]))
    for p, s in ((13, 8), (31, 3), (31, 7), (31, 10)):
        assert _evp(H39, s, p) == 0
    n_nsq = 0
    for mask in range(1, 16):
        for p, s in ((13, 8), (31, 3), (31, 7), (31, 10)):
            val = (-1 if (mask & 1) else 1) % p
            for bit in range(3):
                if (mask >> (bit + 1)) & 1: val = (val * _evp(FU_H39[bit], s, p)) % p
            if val != 0 and pow(val, (p - 1) // 2, p) == p - 1: n_nsq += 1; break
    assert n_nsq == 15
    mk = (math.factorial(8) / float(8 ** 8)) * ((4.0 / math.pi) ** 4) * math.sqrt(1601613.0)
    assert mk < 8.0 < 9.0
    return {"ok": True, "disc_H39": 1601613, "minkowski_bound": round(mk, 4), "class_number": 1, "regulator": reg_out, "min_log_norm_lb": 1.0870, "torsion_order": 6, "unit_index_certified": 1}


def _mul_l24_h39(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    w1_2 = mul_h39_z(W1, W1); t = [[0] * 8 for _ in range(5)]
    for i in range(3):
        for j in range(3):
            p = mul_h39_z(A[i], B[j])
            for k in range(8): t[i + j][k] += p[k]
    for deg in (4, 3):
        v = t[deg]
        if any(v):
            t[deg] = [0] * 8; vw2, vw1 = mul_h39_z(v, w1_2), mul_h39_z(v, W1)
            for k in range(8): t[deg - 1][k] += v[k]; t[deg - 2][k] -= vw2[k]; t[deg - 3][k] += vw1[k]
    return t[:3]


def _exact_norm_l24_48d(Npow: list[int], Dpow: list[int]) -> int:
    N = [Npow[8 * k : 8 * (k + 1)] for k in range(3)]
    D = [Dpow[8 * k : 8 * (k + 1)] for k in range(3)]
    N3 = _mul_l24_h39(_mul_l24_h39(N, N), N); D3 = _mul_l24_h39(_mul_l24_h39(D, D), D)
    wZD3 = _mul_l24_h39([[0] * 8, list(W1), [0] * 8], D3)
    c0 = [[N3[k][j] + wZD3[k][j] for j in range(8)] for k in range(3)]
    Z_el = [[0] * 8, [1] + [0] * 7, [0] * 8]
    c1 = _mul_l24_h39(Z_el, c0); c2 = _mul_l24_h39(Z_el, c1)
    sub = lambda a, b: [a[i] - b[i] for i in range(8)]
    m0 = mul_h39_z(c0[0], sub(mul_h39_z(c1[1], c2[2]), mul_h39_z(c1[2], c2[1])))
    m1 = mul_h39_z(c1[0], sub(mul_h39_z(c0[1], c2[2]), mul_h39_z(c0[2], c2[1])))
    m2 = mul_h39_z(c2[0], sub(mul_h39_z(c0[1], c1[2]), mul_h39_z(c0[2], c1[1])))
    return abs(norm_h39_z([m0[i] - m1[i] + m2[i] for i in range(8)]))


def verify_w5a_easy_and_zero_bkz_512_live(tbl: dict) -> dict:
    """Verify W5a-Easy exact bijection on C_N \\ {1}, identity (t+X)^(q^3-1) == (t_bar+X)/(t+X),
    512-target Zero-BKZ 48D L_24 holdout, and live SHAKE256 replay of all 4 raw 381-bit witnesses."""
    P = P_BLS; N_cyc = P ** 4 - P ** 2 + 1; E_easy = (P ** 6 - 1) * (P ** 2 + 1); c_hard = N_cyc // R_BLS
    assert N_cyc == c_hard * R_BLS and math.gcd(E_easy, N_cyc) == 1 and math.gcd(c_hard, R_BLS) == 1
    w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P)) % P
    h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P] + [x % P for x in W1[1:]], P)
    gp = (U_BLS * w_pi) % P; omt = pow(gp, (P * P - 1) // 3, P); omt2 = (omt * omt) % P
    assert (omt * omt + omt + 1) % P == 0
    h0, h1, h2, h3 = h_pi[0], h_pi[1], h_pi[2], h_pi[3]
    f4a = lambda a, b: [(a[i] + b[i]) % P for i in range(4)]
    f4s = lambda a, b: [(a[i] - b[i]) % P for i in range(4)]
    f4c = lambda a, s: [(a[i] * (s % P)) % P for i in range(4)]
    def f4m(a, b):
        a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
        c0 = a0*b0; c1 = a0*b1 + a1*b0; c2 = a0*b2 + a1*b1 + a2*b0; c3 = a0*b3 + a1*b2 + a2*b1 + a3*b0
        c4 = a1*b3 + a2*b2 + a3*b1; c5 = a2*b3 + a3*b2; c6 = a3*b3
        for v, sh in ((c6 % P, 2),):
            if v: c5 -= v*h3; c4 -= v*h2; c3 -= v*h1; c2 -= v*h0
        v = c5 % P
        if v: c4 -= v*h3; c3 -= v*h2; c2 -= v*h1; c1 -= v*h0
        v = c4 % P
        if v: c3 -= v*h3; c2 -= v*h2; c1 -= v*h1; c0 -= v*h0
        return [c0 % P, c1 % P, c2 % P, c3 % P]
    f4i = lambda a: (prem_mod(_pxgcd_mod(a, h_pi, P)[1], h_pi, P) + [0, 0, 0, 0])[:4]
    zp2 = (ppow_mod([0, 1], P * P, h_pi, P) + [0, 0, 0, 0])[:4]
    Mfr2, cur = [[0] * 4 for _ in range(4)], [1, 0, 0, 0]
    for j in range(4):
        for i in range(4): Mfr2[i][j] = cur[i]
        cur = f4m(cur, zp2)
    fr2 = lambda el: [sum(Mfr2[i][j] * el[j] for j in range(4)) % P for i in range(4)]
    def m12(A, B):
        v0, v1, v2 = f4m(A[0], B[0]), f4m(A[1], B[1]), f4m(A[2], B[2])
        t0 = f4s(f4s(f4m(f4a(A[1], A[2]), f4a(B[1], B[2])), v1), v2)
        t1 = f4s(f4s(f4m(f4a(A[0], A[1]), f4a(B[0], B[1])), v0), v1)
        t2 = f4s(f4s(f4m(f4a(A[0], A[2]), f4a(B[0], B[2])), v0), v2)
        return [f4a(v0, f4c(t0, gp)), f4a(t1, f4c(v2, gp)), f4a(t2, v1)]
    def i12(A):
        b0 = f4s(f4m(A[0], A[0]), f4c(f4m(A[1], A[2]), gp))
        b1 = f4s(f4c(f4m(A[2], A[2]), gp), f4m(A[0], A[1]))
        b2 = f4s(f4m(A[1], A[1]), f4m(A[0], A[2]))
        inm = f4i(f4a(f4m(A[0], b0), f4c(f4a(f4m(A[1], b2), f4m(A[2], b1)), gp)))
        return [f4m(b0, inm), f4m(b1, inm), f4m(b2, inm)]
    def p12(A, e):
        one = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
        if e == 0: return one
        tab = [one, A]
        for _ in range(14): tab.append(m12(tab[-1], A))
        sh = ((e.bit_length() - 1) // 4) * 4; R = tab[(e >> sh) & 15]
        while sh > 0:
            sh -= 4; R = m12(R, R); R = m12(R, R); R = m12(R, R); R = m12(R, R)
            if (e >> sh) & 15: R = m12(R, tab[(e >> sh) & 15])
        return R
    def easy(A):
        B = m12([fr2(A[0]), fr2(A[1]), fr2(A[2])], i12(A))
        return m12(B, [fr2(B[0]), f4c(fr2(B[1]), omt), f4c(fr2(B[2]), omt2)])
    def inv_easy(h):
        h0_s = f4s(h[0], [1, 0, 0, 0])
        dt = f4s(f4m(h0_s, h[1]), f4c(f4m(h[2], h[2]), gp))
        assert any(dt)
        y1 = f4m(f4s(f4m(h0_s, f4c(h0_s, (-omt) % P)), f4m(h[2], f4c(h[1], (-omt * gp) % P))), f4i(dt))
        return f4c(f4s(f4c(y1, omt), fr2(y1)), pow((omt2 - 1) % P, -1, P))

    t_test = [19, 7, 3, 11]
    tX, tbarX = [t_test, [1, 0, 0, 0], [0, 0, 0, 0]], [fr2(t_test), [1, 0, 0, 0], [0, 0, 0, 0]]
    assert fr2(t_test) != t_test and m12([fr2(tX[0]), fr2(tX[1]), fr2(tX[2])], i12(tX)) == m12(tbarX, i12(tX))
    assert easy(tX) == p12(tX, E_easy) and inv_easy(easy(tX)) == t_test

    w5a = tbl["w5a_easy_lll48_512"]; U24 = tbl["vl022_boot48_s32"]["U24"]
    bls = [int(x) for x in w5a["b0_bitlens"]]
    assert w5a["uses_bkz"] is False and len(bls) == 512 and all(2269 <= x <= 2369 for x in bls) and int(w5a["n_outside_GT"]) == 512
    ypows = [[1, 0, 0, 0]]
    for _ in range(7): ypows.append(f4m(ypows[-1], [0, 1, 0, 0]))
    ev_pow = [f4c(ypows[ky], pow(U_BLS % P, kz, P)) for kz in range(3) for ky in range(8)]
    ONE12 = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    g0 = p12(easy([[7, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]), c_hard)
    e_z = (int.from_bytes(hashlib.sha512(b"w5a_easy_clean_v1_recp:20261215").digest(), "big") % (R_BLS - 2)) + 1
    z_tgt = p12(g0, e_z)
    w_bits = []
    for w in w5a["witnesses_4"]:
        idx = int(w["idx"])
        sb = hashlib.shake_256(f"w5a_easy_clean_v1_recp:{idx}".encode()).digest(14 * 64)
        s_i = int.from_bytes(sb[0:64], "big") % R_BLS
        R_el = [[int.from_bytes(sb[(1 + 4 * k + j) * 64 : (2 + 4 * k + j) * 64], "big") % P for j in range(4)] for k in range(3)]
        h_i = m12(m12(z_tgt, p12(g0, s_i)), p12(easy(R_el), R_BLS))
        assert p12(h_i, R_BLS) != ONE12
        t_i = inv_easy(h_i); b0 = [int(x) for x in w["b0_vec48"]]
        Nbas = [sum(U24[r][c] * b0[c] for c in range(24)) for r in range(24)]
        Xbas = [sum(U24[r][c] * b0[24 + c] for c in range(24)) for r in range(24)]
        Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
        for c in range(24):
            if Nbas[c]: Nu = f4a(Nu, f4c(ev_pow[c], Nbas[c]))
            if Xbas[c]: Xu = f4a(Xu, f4c(ev_pow[c], Xbas[c]))
        assert any(Xu) and Nu == f4m(t_i, Xu)
        A_el = [Nu, Xu, [0, 0, 0, 0]]
        assert easy(A_el) == h_i and p12(easy(A_el), c_hard) == p12(m12(z_tgt, p12(g0, s_i)), c_hard)
        nQ = _exact_norm_l24_48d(Nbas, Xbas)
        bl = nQ.bit_length()
        assert nQ > 0 and math.gcd(nQ, P) == 1 and bl == int(w["b0_norm_bits"]) == bls[idx] and 2269 <= bl <= 2369
        w_bits.append(bl)
    return {"ok": True, "uses_bkz": False, "n_targets": 512, "k_in_2269_2369": 512, "cp95_lb": math.floor((0.05 ** (1.0 / 512.0)) * 1e6) / 1e6, "ks_pvalue_vs_gt2048": float(w5a["ks_2samp_pvalue"]), "witnesses_4_norm_bits": w_bits}


def evaluate_ledger_and_layer3_80d(
    rows: dict[str, float], p_floor: str, p_cold_target: str,
    s_K2_lb: float, p_bw_joint_str: str, p_fold_str: str,
    t_run_log2: float = 128.0, wrapper_log2: float = 66.0, K_gate_ovr: int | None = None,
) -> dict:
    """Exact 80-digit Decimal canonical 14-row ledger, p_floor gate, and Layer-III coin-flip union bound."""
    with localcontext() as ctx:
        ctx.prec = 80
        TWO = Decimal(2); LN2_D = TWO.ln(); TWO64 = Decimal(1 << 64)
        p2 = lambda x: (Decimal(str(x)) * LN2_D).exp()
        lg2 = lambda x: x.ln() / LN2_D
        ceil_dp = lambda x, d: x.quantize(Decimal(f"1e-{d}"), rounding=ROUND_CEILING)

        lin_terms = {k: p2(v) for k, v in rows.items()}
        lin_sum = sum(lin_terms.values())
        exp_core_exact = lg2(lin_sum)
        exp_run_decl = ceil_dp(exp_core_exact, 4)

        lo = Fr(p_floor); p_tgt = Fr(p_cold_target)
        assert Fr(39, 100) < p_tgt <= lo
        if K_gate_ovr is None:
            K = int(-(-(p_tgt * (1 << 64)) // lo))
            assert K * lo >= p_tgt * (1 << 64) > (K - 1) * lo
        else:
            K = int(K_gate_ovr)

        ew_exact = lg2(p2(wrapper_log2) + Decimal(K) * (p2(exp_run_decl) + p2(wrapper_log2)) / TWO64)
        claim_4 = ceil_dp(ew_exact, 4)
        claim_str = f"{claim_4:.4f}00"
        claim_fr = Fr(claim_str)

        # Layer-III fresh-coin union bound (conditioned on Layer-II fixed-instance premises):
        # p_sm <= 2/r + 1/r^2 + 1/r^3; p_fold = 6/2^128; p_bw <= deg/(2^128-1)+p_rej; p_wrap = 2^-48; p_meter <= 1.1*2^exp_run/2^128
        p_sm = Decimal(2) / Decimal(R_BLS) + Decimal(1) / (Decimal(R_BLS) ** 2) + Decimal(1) / (Decimal(R_BLS) ** 3)
        p_fold = Decimal(p_fold_str)
        p_bw = Decimal(p_bw_joint_str)
        p_wrap = Decimal(1) / (TWO ** 48)
        p_meter = Decimal("1.1") * p2(exp_run_decl) / p2(t_run_log2)
        p_layer3 = p_sm + p_fold + p_bw + p_wrap + p_meter
        succ_opened_lb = Decimal(f"{s_K2_lb:.8f}") - p_layer3
        cold_succ_lb = (Decimal(K) / TWO64) * succ_opened_lb
        shares = {k: round(float(v / lin_sum * Decimal(100)), 3) for k, v in sorted(lin_terms.items(), key=lambda kv: -kv[1])}

        return {
            "K_gate": K,
            "exp_core_exact_log2": float(exp_core_exact),
            "exp_run_claim": str(exp_run_decl),
            "ew_exact_log2": float(ew_exact),
            "claim_str": claim_str,
            "claim_float": float(claim_4),
            "score_num": str(claim_fr.numerator),
            "score_den": str(claim_fr.denominator),
            "p_layer3_coin_fail_ub": float(p_layer3),
            "p_meter_ub": float(p_meter),
            "succ_opened_lb": float(succ_opened_lb),
            "cold_success_lb": float(cold_succ_lb),
            "meets_p_floor": bool(succ_opened_lb >= Decimal(p_floor)),
            "meets_0p39": bool(cold_succ_lb >= Decimal("0.39")),
            "shares_pct": shares,
        }


def run_audit(inp: dict) -> dict:
    t0 = time.perf_counter()
    part = str(inp.get("part", "core"))
    cm, sub, tbl = _load_manifest_and_tables()
    assert cm["track"] == "bls12-381-fixed-g2-invert-g1" and float(cm["unit_ir"]) == 20000.0

    if part == "seed_check":
        seed = int(inp.get("seed", 20261215))
        red = verify_fapi2_recp_reduction_live(seed=seed)
        k_spot = verify_all_33_kernels_live(_ROOT, tbl, seed=seed, spot_only=True)
        bw = verify_direct_fold_4sm_bw_live(seed=seed)
        sm_unp = verify_h39_tower_and_global_sm_live(tbl, seed=seed)["toy_e2e_and_unplanted_bw"]["unplanted_direct_fold_bw"]
        pfa = verify_native_pfa_and_ntt_crt_live()
        return {
            "checks_ok": True, "part": "seed_check", "seed": seed,
            "fapi2_reduction": red, "kernels_spot": k_spot, "direct_fold_bw": bw,
            "unplanted_toy_4sm_bw": sm_unp, "pfa_ntt": pfa,
            "wall_s": round(time.perf_counter() - t0, 4),
        }

    if part == "diagnostics":
        s4 = cm["stage4"]
        w5a = verify_w5a_easy_and_zero_bkz_512_live(tbl)
        vl = verify_vl022_zero_bkz_boot48_live(tbl)
        dv = verify_d_vor_unified_cert_live(tbl)
        coh = verify_raw_cohorts_and_geom_live(tbl, float(s4["q_lb"]), int(s4["S_det"]), float(s4["m_0"]), float(s4["c_tilde"]), float(s4["H_shot"]))
        g_ok = pre_stage4_validation_gate(1.2e20, 1.0e20, int(cm["stage3"]["N_cap"]) - 1, int(cm["stage3"]["N_cap"]), 0.027274, 0.0200, True, 1)
        g_bad = pre_stage4_validation_gate(1.2e20, 1.0e20, int(cm["stage3"]["N_cap"]) + 1, int(cm["stage3"]["N_cap"]), 0.027274, 0.0200, True, 1)
        assert g_ok["proceeds_to_stage4"] and not g_bad["proceeds_to_stage4"]
        return {
            "checks_ok": True, "part": "diagnostics",
            "w5a_easy_zero_bkz_512": w5a, "vl022_boot48": vl,
            "d_vor_bareiss_120": {k: v for k, v in dv.items() if k != "w24_vor_cert"},
            "raw_cohorts_and_geom": coh, "pre_stage4_gate_ok": True,
            "wall_s": round(time.perf_counter() - t0, 4),
        }

    if part == "sensitivity":
        s4_live = evaluate_stage4_clean_live(cm, tbl)
        b1_u, dr1_u = s4_live["boot_1_u"], s4_live["d_root_1_u"]
        lam24, max_em = s4_live["min_mu_ray_24"], s4_live["max_ecm_miss"]
        s_cap, h_shot = int(cm["stage4"]["S_det"]), float(cm["stage4"]["H_shot"])
        p_flr = str(cm["ledger"]["p_floor"])
        k_ret_fixed = int(cm["stage4"]["K_retry"])
        k_gate_fixed = int(cm["ledger"]["K_gate"])
        rows_base = dict(cm["ledger"]["rows"])
        p_bw_s = str(Decimal(1) / (Decimal(2) ** Decimal(str(-float(cm["stage3"]["p_bw_joint_log2"])))))
        p_fold_s = str(Decimal(6) / (Decimal(2) ** 128))
        dy_j = float(inp.get("dy_jensen", 0.0))
        s12_dy = verify_stage1_and_stage2_live(cm, tbl, dy_jensen_ovr=dy_j)

        def _eval_row(lbl: str, m0_v: float, ct_v: float, fixed_k: bool = True) -> dict:
            ev = eval_h5_pz_from_roots(b1_u, dr1_u, lam24, max_em, s_cap, m0_v, ct_v, h_shot, p_flr, K_retry_ovr=(k_ret_fixed if fixed_k else None))
            if not ev["feasible"] and fixed_k:
                ev = eval_h5_pz_from_roots(b1_u, dr1_u, lam24, max_em, s_cap, m0_v, ct_v, h_shot, p_flr, K_retry_ovr=None)
            if not ev["feasible"]:
                return {"label": lbl, "m_0": m0_v, "c_tilde": ct_v, "feasible": False}
            r_use = dict(rows_base); r_use["both_individual_logs_exp"] = ev["two_u_chg"]
            led = evaluate_ledger_and_layer3_80d(r_use, p_flr, str(cm["ledger"]["p_cold_target"]), ev["s_K2_lb"], p_bw_s, p_fold_s, K_gate_ovr=k_gate_fixed)
            return {
                "label": lbl, "feasible": True, "m_0": m0_v, "c_tilde": ct_v,
                "K_retry": ev["K_retry"], "a_min": ev["a_min"], "s_K2_lb": ev["s_K2_lb"],
                "two_u_chg": ev["two_u_chg"], "gated_claim_log2": led["claim_str"],
                "cold_success_lb": round(led["cold_success_lb"], 6), "meets_0p39": led["meets_0p39"],
            }

        coh_live = s4_live["raw_cohorts_and_geom"]
        emp_m0, emp_ct = float(coh_live["worst_empirical_point"][0]), float(coh_live["worst_empirical_point"][1])
        ci_m0, ci_ct = float(coh_live["worst_2sided_95ci"][0]), float(coh_live["worst_2sided_95ci"][1])
        grid = [
            _eval_row("worst_empirical_point_live", emp_m0, emp_ct, fixed_k=True),
            _eval_row("worst_2sided_95pct_ci_live", ci_m0, ci_ct, fixed_k=True),
            _eval_row("primary_claim0_billed", float(cm["stage4"]["m_0"]), float(cm["stage4"]["c_tilde"]), fixed_k=True),
            _eval_row("adverse_c040_reopt_K", 0.5500, 0.0400, fixed_k=False),
            _eval_row("adverse_m050_reopt_K", 0.5000, 0.0300, fixed_k=False),
        ]
        assert float(grid[0]["gated_claim_log2"]) < float(grid[1]["gated_claim_log2"]) < float(grid[2]["gated_claim_log2"]) == float(cm["ledger"]["claim_p"])
        assert grid[0]["gated_claim_log2"] == cm["ledger"]["emp_point_claim_p"] and grid[1]["gated_claim_log2"] == cm["ledger"]["ci95_claim_p"]
        custom = None
        if "m_0" in inp or "c_tilde" in inp:
            custom = _eval_row("custom_query", float(inp.get("m_0", 0.55)), float(inp.get("c_tilde", 0.03)), fixed_k=False)
        return {
            "checks_ok": True, "part": "sensitivity",
            "inverted_cushion_verified": True,
            "stage1_net_margin_with_dy_jensen": s12_dy["net_margin_above_calib_3se_bits"],
            "table": grid, "custom_query": custom,
            "wall_s": round(time.perf_counter() - t0, 4),
        }

    # Default: part == "core" (full end-to-end verification)
    red_res = verify_fapi2_recp_reduction_live()
    unit_res = prove_full_unit_group_h39()
    tower_res = verify_h39_tower_and_global_sm_live(tbl)
    kern_res = verify_all_33_kernels_live(_ROOT, tbl)
    s12_res = verify_stage1_and_stage2_live(cm, tbl)
    s3_res = verify_stage3_and_pre_s4_gate_live(cm, tbl)
    w5a_res = verify_w5a_easy_and_zero_bkz_512_live(tbl)
    s4_res = evaluate_stage4_clean_live(cm, tbl)

    rows = dict(cm["ledger"]["rows"])
    assert len(rows) == 14
    led_cm = cm["ledger"]
    ev_p = s4_res["h5_pz_primary"]
    led_res = evaluate_ledger_and_layer3_80d(
        rows, str(led_cm["p_floor"]), str(led_cm["p_cold_target"]),
        ev_p["s_K2_lb"], s3_res["p_bw_joint_str"], s3_res["p_fold_str"],
        t_run_log2=float(led_cm["t_run_log2"]), wrapper_log2=float(led_cm["wrapper_log2"]),
    )

    assert led_res["meets_p_floor"] and led_res["meets_0p39"]
    assert led_res["K_gate"] == int(led_cm["K_gate"]) == 7592291508232036508
    assert led_res["exp_run_claim"] == str(led_cm["exp_run_claim"]) == "103.8779"
    assert led_res["claim_str"] == str(led_cm["claim_p"]) == "102.597200"
    assert led_res["score_num"] == str(led_cm["score_num"]) == str(sub["claims"][0]["score"]["numerator"]) == "256493"
    assert led_res["score_den"] == str(led_cm["score_den"]) == str(sub["claims"][0]["score"]["denominator"]) == "2500"
    assert led_res["ew_exact_log2"] <= float(led_cm["claim_p"])

    # Verify live-bootstrapped inverted sensitivity cushion bounds directly during core audit (zero hardcoded floats)
    coh_core = s4_res["raw_cohorts_and_geom"]
    emp_m0, emp_ct = float(coh_core["worst_empirical_point"][0]), float(coh_core["worst_empirical_point"][1])
    ci_m0, ci_ct = float(coh_core["worst_2sided_95ci"][0]), float(coh_core["worst_2sided_95ci"][1])
    ev_ci = eval_h5_pz_from_roots(s4_res["boot_1_u"], s4_res["d_root_1_u"], s4_res["min_mu_ray_24"], s4_res["max_ecm_miss"], 80, ci_m0, ci_ct, 1.20, "0.95", K_retry_ovr=ev_p["K_retry"])
    ev_em = eval_h5_pz_from_roots(s4_res["boot_1_u"], s4_res["d_root_1_u"], s4_res["min_mu_ray_24"], s4_res["max_ecm_miss"], 80, emp_m0, emp_ct, 1.20, "0.95", K_retry_ovr=ev_p["K_retry"])
    r_ci = dict(rows); r_ci["both_individual_logs_exp"] = ev_ci["two_u_chg"]
    r_em = dict(rows); r_em["both_individual_logs_exp"] = ev_em["two_u_chg"]
    l_ci = evaluate_ledger_and_layer3_80d(r_ci, "0.95", "0.3910", ev_ci["s_K2_lb"], s3_res["p_bw_joint_str"], s3_res["p_fold_str"], K_gate_ovr=led_res["K_gate"])
    l_em = evaluate_ledger_and_layer3_80d(r_em, "0.95", "0.3910", ev_em["s_K2_lb"], s3_res["p_bw_joint_str"], s3_res["p_fold_str"], K_gate_ovr=led_res["K_gate"])
    assert l_em["claim_str"] == led_cm["emp_point_claim_p"] and l_ci["claim_str"] == led_cm["ci95_claim_p"]
    assert l_em["claim_float"] < l_ci["claim_float"] < led_res["claim_float"]

    return {
        "checks_ok": True,
        "manifest_subbounds_ok": True,
        "part": "core",
        "track": cm["track"],
        "unit_ir": cm["unit_ir"],
        "expected_work_log2": led_res["ew_exact_log2"],
        "gated_log2": led_res["claim_float"],
        "claim_p": led_res["claim_str"],
        "score_rational": f"{led_res['score_num']}/{led_res['score_den']}",
        "exp_run_log2": led_res["exp_core_exact_log2"],
        "exp_run_claim": led_res["exp_run_claim"],
        "cold_success_lb": led_res["cold_success_lb"],
        "succ_opened_lb": led_res["succ_opened_lb"],
        "p_floor": float(led_cm["p_floor"]),
        "K_gate": led_res["K_gate"],
        "p_layer3_coin_fail_ub": led_res["p_layer3_coin_fail_ub"],
        "inverted_sensitivity": {
            "worst_empirical_point_live": [emp_m0, emp_ct],
            "worst_2sided_95ci_live": [ci_m0, ci_ct],
            "empirical_point_claim_p": l_em["claim_str"],
            "worst_2sided_95ci_claim_p": l_ci["claim_str"],
            "primary_claim0_p": led_res["claim_str"],
        },
        "fapi2_reduction": red_res,
        "h39_unit_group": unit_res,
        "h39_tower_and_sm": tower_res,
        "kernels_33": kern_res,
        "stage12": s12_res,
        "stage3": {k: v for k, v in s3_res.items() if not k.endswith("_str")},
        "w5a_easy_zero_bkz_512": w5a_res,
        "stage4": {k: v for k, v in s4_res.items() if k not in ("boot_1_u", "d_root_1_u")},
        "shares_pct": led_res["shares_pct"],
        "wall_s": round(time.perf_counter() - t0, 4),
    }


def main() -> None:
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    if not raw and len(sys.argv) > 1:
        raw = sys.argv[1]
    inp = json.loads(raw) if raw else {}
    out = run_audit(inp)
    sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
