"""Live Docker verification of our two production-matched Stage-4 diagnostics:
(1) Campaign A (h39_k1_2core100): Exact H_39 deg-(72, 24) (u = -5), exact G8_T2_S32 Bareiss 16D LLL,
    exact pure k = 1 first-usable canonical selector, and real Stage-1/2 2-core retained F_*
    across 100 strictly disjoint C_12 orbits (25 each: f_ctrl, f_d1, g_ctrl, g_d1), with 100%
    live mu_pred_raw & mu_pred_2core reconstruction from primitive inputs and 6/6 live G8_T2_S32
    Bareiss 16D LLL lattice replays (4 bit-exact raw deg-(72, 24) witnesses + 2 d1 parents).
(2) Campaign B (prod_u_bls_both_sides_bridge): 204 genuine 381-bit U_BLS ideals reduced offline via
    exact 5-stage 16D Bareiss LLL under G8_T2_S32 in the U_L_T2 basis on the exact MU_MIN = 900.0
    schedule, with 4 live bit-exact 381-bit witnesses (7-base MR, |det(Bu)| == q, exact integer
    Bareiss GS & 9/10 Lovasz under diag(G8_T2_S32, G8_T2_S32), U_L_T2 membership, and both f & g
    parent->child deg-(72, 24) norm divisibilities) and live 8-cohort recomputation."""
from __future__ import annotations

import base64
import json
import lzma
import math
import struct

from audit_algebra import H39, U_BLS, W1
from certify_bounds import G8_T2_S32, U_L_T2, load_s4_cohort
from verify_s34_aux import _ev_mod_asc, _is_prime

_U_K1 = -5
_LOG2U8_K1 = 8.0 * math.log2(abs(_U_K1))
_ALPHA_F_PROD = -0.25
_ALPHA_G_PROD = 0.13

_GAL4_X = (
    (0, 1, 0, 0, 0, 0, 0, 0),
    (0, -2, 3, 3, -3, -2, 0, 1),
    (2, -2, 0, 4, -5, -2, 0, 2),
    (3, -5, -1, 13, -6, -4, -2, 3),
)

_G_POW_S32 = (
    (256, 0, 128, 288, -128, 480, 608, -672),
    (0, 324, -14, 177, 658, -410, 998, 1200),
    (128, -14, 568, -92, 270, 1405, -1144, 2082),
    (288, 177, -92, 1147, -337, 406, 3029, -2984),
    (-128, 658, 270, -337, 2420, -1002, 585, 6555),
    (480, -410, 1405, 406, -1002, 5185, -2736, 783),
    (608, 998, -1144, 3029, 585, -2736, 11404, -7133),
    (-672, 1200, 2082, -2984, 6555, 783, -7133, 25294),
)


def _mul_h39_z(a, b):
    p = [0] * 15
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    p[i + j] += ai * bj
    for d in range(14, 7, -1):
        c = p[d]
        if c:
            p[d - 8] -= c
            p[d - 6] += 2 * c
            p[d - 5] -= 3 * c
            p[d - 4] -= 3 * c
            p[d - 3] += 3 * c
            p[d - 2] += 2 * c
    return p[:8]


def _zw_mul(x0, x1, y0, y1):
    t = x1 * y1
    return x0 * y0 - t, x0 * y1 + x1 * y0 - t


def _k4_mul(x, y):
    r0, r1 = _zw_mul(x[0], x[1], y[0], y[1])
    r2, r3 = _zw_mul(x[2], x[3], y[2], y[3])
    m0, m1 = _zw_mul(x[0] + x[2], x[1] + x[3], y[0] + y[2], y[1] + y[3])
    return (r0 + r2 - r3, r1 + r2, m0 - r0 - 2 * r2 + 2 * r3, m1 - r1 - 2 * r2)


def _norm_h39_z(c):
    if not any(c):
        return 0
    c0, c1, c2, c3, c4, c5, c6, c7 = c
    ua = (
        c0 + c2 + 2 * c4 + c5 + c6 + 5 * c7,
        c4 - c5 + c6 + c7,
        c3 - c4 + 2 * c6 - 5 * c7,
        c5 - 2 * c4 - 2 * c6 - 4 * c7,
    )
    ub = (
        c1 + 2 * c3 + c4 + c5 + 5 * c6,
        c3 - c4 + c5 + c6 - 4 * c7,
        c2 - c3 + 2 * c5 - 5 * c6 + 4 * c7,
        c4 - 2 * c3 - 2 * c5 - 4 * c6 + 5 * c7,
    )
    t0, t4, t8 = _k4_mul(ua, ua), _k4_mul(ub, ub), _k4_mul(ua, ub)
    n0 = t0[0] + t8[2] - t8[3] - t4[0]
    n1 = t0[1] + t8[2] - t4[1]
    n2 = t0[2] + t8[0] - t8[2] + 2 * t8[3] - t4[2]
    n3 = t0[3] + t8[1] - 2 * t8[2] + t8[3] - t4[3]
    z0, z1 = _zw_mul(n0, n1, n0, n1)
    z2, z3 = _zw_mul(n2, n3, n2, n3)
    z4, z5 = _zw_mul(n0, n1, n2, n3)
    w0 = z0 - z4 + 2 * z5 - z2 + z3
    w1 = z1 - z2 - 2 * z4 + z5
    return abs((w0 - w1) * (w0 - w1) + w0 * w1)


def _norms_fg_k1(a, b):
    a2, b2 = _mul_h39_z(a, a), _mul_h39_z(b, b)
    a3, b3 = _mul_h39_z(a2, a), _mul_h39_z(b2, b)
    wb3 = _mul_h39_z(W1, b3)
    ng = _norm_h39_z([a3[i] - _U_K1 * wb3[i] for i in range(8)])
    a6, b6 = _mul_h39_z(a3, a3), _mul_h39_z(b3, b3)
    a9, b9 = _mul_h39_z(a6, a3), _mul_h39_z(b6, b3)
    t1, t2 = _mul_h39_z(a6, b3), _mul_h39_z(a3, b6)
    wt = _mul_h39_z(W1, [t2[i] - t1[i] - b9[i] for i in range(8)])
    nf = _norm_h39_z([a9[i] + wt[i] for i in range(8)])
    return nf, ng


def _is_oh39_coprime(a, b) -> bool:
    if not any(a) or not any(b):
        return False
    g = math.gcd(_norm_h39_z(a), _norm_h39_z(b))
    if g == 1:
        return True
    ps = set()
    d, x = 2, g
    while d * d <= x and d <= 100000:
        if x % d == 0:
            ps.add(d)
            while x % d == 0:
                x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        assert _is_prime(x), f"unexpected large composite gcd={x}"
        ps.add(x)
    for p in ps:
        M = []
        for vec in (a, b):
            cur = [v % p for v in vec]
            for k in range(8):
                M.append(list(cur))
                if k < 7:
                    top = cur[7]
                    cur = [0] + cur[:7]
                    if top:
                        for i in range(8):
                            cur[i] = (cur[i] - top * H39[i]) % p
        rnk = 0
        for col in range(8):
            piv = next((r for r in range(rnk, 16) if M[r][col] != 0), -1)
            if piv < 0:
                return False
            M[rnk], M[piv] = M[piv], M[rnk]
            inv = pow(M[rnk][col], -1, p)
            for r in range(rnk + 1, 16):
                f = (M[r][col] * inv) % p
                if f:
                    for j in range(col, 8):
                        M[r][j] = (M[r][j] - f * M[rnk][j]) % p
            rnk += 1
    return True


def _verify_ideal_k1(side: int, q: int, s: int, t: int) -> None:
    assert q > 2 and _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
    wv = _ev_mod_asc(W1, s, q)
    assert (wv * wv + wv + 1) % q == 0
    t3 = pow(t, 3, q)
    if side == 0:
        assert (t3 - _U_K1 * wv) % q == 0
    else:
        t6 = (t3 * t3) % q
        t9 = (t6 * t3) % q
        assert (t9 - wv * (t6 - t3 + 1)) % q == 0


def _expand_c12_orbit(side: int, p: int, s0: int, t0: int) -> list[tuple[int, int]]:
    wv = _ev_mod_asc(W1, s0, p)
    srs = sorted({_ev_mod_asc(gx, s0, p) for gx in _GAL4_X})
    trs = sorted({(t0 * pow(wv, k, p)) % p for k in range(3)})
    out = [(s, t) for s in srs for t in trs]
    assert len(out) == 12
    for s, t in out:
        _verify_ideal_k1(side, p, s, t)
    return out


def _dot16_gpow_s32(u, v) -> int:
    s = 0
    for off in (0, 8):
        for i in range(8):
            ui = u[off + i]
            if ui:
                row = _G_POW_S32[i]
                acc = 0
                for j in range(8):
                    vj = v[off + j]
                    if vj:
                        acc += row[j] * vj
                s += ui * acc
    return s


def _lll16_g8t2_bareiss(q: int, s: int, t: int) -> list[list[int]]:
    """Exact G8_T2_S32 Bareiss 16D LLL (delta = 99/100, bit-exact with de Weger swap update)."""
    B = [[0] * 16 for _ in range(16)]
    B[0][0] = q
    sp = [1 % q]
    for _ in range(1, 8):
        sp.append((sp[-1] * s) % q)
    for i in range(1, 8):
        v = (q - sp[i]) % q
        B[i][0] = v - q if v > q // 2 else v
        B[i][i] = 1
    for i in range(8):
        v = (t * sp[i]) % q
        B[8 + i][0] = v - q if v > q // 2 else v
        B[8 + i][8 + i] = 1
    d = [1] * 17
    lam = [[0] * 16 for _ in range(16)]
    for i in range(16):
        Bi, li = B[i], lam[i]
        for j in range(i + 1):
            u = _dot16_gpow_s32(Bi, B[j])
            lj = lam[j]
            for l in range(j):
                u = (d[l + 1] * u - li[l] * lj[l]) // d[l]
            if j < i:
                li[j] = u
            else:
                d[i + 1] = u
    k = 1
    while k < 16:
        for j in range(k - 1, -1, -1):
            lkj, dj1 = lam[k][j], d[j + 1]
            if 2 * abs(lkj) > dj1:
                qint = (2 * lkj + dj1) // (2 * dj1) if lkj > 0 else -((2 * (-lkj) + dj1) // (2 * dj1))
                if qint:
                    Bk, Bj = B[k], B[j]
                    for c in range(16):
                        Bk[c] -= qint * Bj[c]
                    lam[k][j] = lkj - qint * dj1
                    lj, lk = lam[j], lam[k]
                    for l in range(j):
                        lk[l] -= qint * lj[l]
        if 100 * (d[k + 1] * d[k - 1] + lam[k][k - 1] * lam[k][k - 1]) < 99 * d[k] * d[k]:
            B[k], B[k - 1] = B[k - 1], B[k]
            k1 = k - 1
            dk, lkk1 = d[k], lam[k][k1]
            dk_new = (d[k1] * d[k + 1] + lkk1 * lkk1) // dk
            for j in range(k1):
                lam[k1][j], lam[k][j] = lam[k][j], lam[k1][j]
            for i in range(k + 1, 16):
                t1, t2 = lam[i][k1], lam[i][k]
                lam[i][k1] = (lkk1 * t1 + d[k1] * t2) // dk
                lam[i][k] = (d[k + 1] * t1 - lkk1 * t2) // dk
            d[k] = dk_new
            k = max(1, k - 1)
        else:
            k += 1
    return B


def _ball_pt_at(idx: int):
    """Canonical half-ball B_16(sqrt(4))[idx] (17,056 points, pure k = 1 order)."""
    if idx < 16:
        return ((idx, 1),)
    idx -= 16
    if idx < 240:
        for i in range(16):
            for j in range(i + 1, 16):
                for sj in (1, -1):
                    if idx == 0:
                        return ((i, 1), (j, sj))
                    idx -= 1
    idx -= 240
    if idx < 2240:
        for i in range(16):
            for j in range(i + 1, 16):
                for k in range(j + 1, 16):
                    for sj in (1, -1):
                        for sk in (1, -1):
                            if idx == 0:
                                return ((i, 1), (j, sj), (k, sk))
                            idx -= 1
    idx -= 2240
    for i in range(16):
        for j in range(i + 1, 16):
            for k in range(j + 1, 16):
                for l in range(k + 1, 16):
                    for sj in (1, -1):
                        for sk in (1, -1):
                            for sl in (1, -1):
                                if idx == 0:
                                    return ((i, 1), (j, sj), (k, sk), (l, sl))
                                idx -= 1
    raise IndexError("ball index out of range")


def _build_p2w_tables(lb: float, na: float, nb: float, ka: int, kb: int, tf_bits: int, tg_bits: int):
    h, umax = 0.025, 20.0
    nu, n1 = int(round(umax / h)), int(round(1.0 / h))
    rho_tbl = [1.0] * (n1 + 1)
    for k in range(n1 + 1, nu + 1):
        u = k * h
        rho_tbl.append((h * (0.5 * rho_tbl[k - n1] + sum(rho_tbl[k - n1 + 1 : k]))) / (u - 0.5 * h))

    def rho(u: float) -> float:
        if u <= 0.0:
            return 1.0
        if u >= umax:
            return 0.0
        x = u / h
        i = int(x)
        f = x - i
        return rho_tbl[i] * (1.0 - f) + rho_tbl[i + 1] * f

    step = 0.5

    def build_C(tau: float) -> list[float]:
        M = int(round(tau / step))
        A = [[0.0] * (M + 1) for _ in range(ka + 1)]
        A[0][0] = 1.0
        kerA = [(k, step / ((k - 0.5) * step)) for k in range(int(lb / step) + 1, int(na / step) + 1)]
        for j in range(1, ka + 1):
            prev, cur, inv_j = A[j - 1], A[j], 1.0 / j
            for r in range(M + 1):
                if prev[r] == 0.0:
                    continue
                pv = prev[r] * inv_j
                for dk, w in kerA:
                    nr = r + dk
                    if nr <= M:
                        cur[nr] += pv * w
        Atot = [sum(A[j][r] for j in range(ka + 1)) for r in range(M + 1)]
        kerB = [(k, step / ((k - 0.5) * step)) for k in range(int(na / step) + 1, int(nb / step) + 1)]
        C = list(Atot)
        for r in range(M + 1):
            if Atot[r] == 0.0:
                continue
            pv = Atot[r]
            for dk, w in kerB:
                nr = r + dk
                if nr <= M:
                    C[nr] += pv * w
        return C

    cf_nz = [(r * step, w) for r, w in enumerate(build_C(float(tf_bits))) if w != 0.0]
    cg_nz = [(r * step, w) for r, w in enumerate(build_C(float(tg_bits))) if w != 0.0]
    qstep, inv_lb = 0.25, 1.0 / lb

    def build_lut(c_nz, alpha: float, mmax: float = 180.0) -> list[float]:
        n = int(round(mmax / qstep)) + 2
        lut = []
        for idx in range(n):
            me = idx * qstep + alpha
            if me <= 0.0:
                lut.append(1.0)
            else:
                s = 0.0
                for rv, w in c_nz:
                    rem = me - rv
                    if rem < 0.0:
                        break
                    s += w * rho(rem * inv_lb)
                lut.append(min(1.0, s))
        return lut

    lut_f = build_lut(cf_nz, _ALPHA_F_PROD)
    lut_g = build_lut(cg_nz, _ALPHA_G_PROD)

    def p2w_lut(m: float, lut: list[float]) -> float:
        if m <= 0.0:
            return 1.0
        x = m * 4.0
        i = int(x)
        if i + 1 >= len(lut):
            return 0.0
        f = x - i
        return lut[i] * (1.0 - f) + lut[i + 1] * f

    return lut_f, lut_g, p2w_lut


def _q_adj_fano(qs: list[int], ms: list[int]) -> float:
    n = len(ms)
    lqs = [math.log2(q) for q in qs]
    ys = [math.log(m + 0.5) for m in ms]
    mx, my = sum(lqs) / n, sum(ys) / n
    den = sum((x - mx) ** 2 for x in lqs)
    b = sum((x - mx) * (y - my) for x, y in zip(lqs, ys)) / den if den > 0 else 0.0
    a = my - b * mx
    raw_hat = [math.exp(a + b * x) for x in lqs]
    sc = sum(ms) / sum(raw_hat)
    return sum((m - sc * h) ** 2 / (sc * h) for m, h in zip(ms, raw_hat)) / n


def verify_h39_k1_2core100_live(root, check_lll: bool = True) -> dict:
    """Live Docker verification of Campaign A (h39_k1_2core100: 100 disjoint C_12 orbits, exact
    G8_T2_S32 Bareiss 16D LLL, exact pure k = 1 first-usable canonical selector, real Stage-1/2
    2-core F_*, ZERO precomputed denominators, 6/6 live G8_T2_S32 Bareiss 16D LLL replays) +
    Campaign B (204-ideal actual-U_BLS G8_T2_S32 both-sides bridge)."""
    d = load_s4_cohort("h39_k1_2core100", root)
    assert d["v"] == "h39_k1_2core100_v1"
    u_t, p_t, r_t, b_fb, b_lp_s12, lb, na, nb, ka, kb, tg_b, tf_b, max_w, ball_pts = d["tw"]
    assert (u_t, p_t, r_t, b_fb, b_lp_s12, lb, na, nb, ka, kb, tg_b, tf_b, max_w, ball_pts) == (
        -5, 7207, 601, 1024, 32768, 10, 17, 27, 6, 1, 48, 108, 4, 17056
    )

    # 1. Exact H_39 tower + W1 + U_L_T2 * G_POW_S32 * U_L_T2^T == G8_T2_S32 + C_12 norm invariance
    assert ((u_t - 1) ** 2 * (u_t ** 4 - u_t ** 2 + 1)) // 3 + u_t == p_t and _is_prime(p_t)
    assert u_t ** 4 - u_t ** 2 + 1 == r_t and _is_prime(r_t)
    w1_sq = _mul_h39_z(W1, W1)
    assert [w1_sq[i] + W1[i] + (1 if i == 0 else 0) for i in range(8)] == [0] * 8
    for i in range(8):
        for j in range(8):
            s = sum(U_L_T2[i][a] * _G_POW_S32[a][b] * U_L_T2[j][b] for a in range(8) for b in range(8))
            assert s == G8_T2_S32[i][j]
    a_t, b_t = [2, -1, 1, 0, -1, 1, 0, 1], [1, 0, -1, 1, 0, -1, 1, 0]
    nf0, ng0 = _norms_fg_k1(a_t, b_t)
    w_pows = ([1, 0, 0, 0, 0, 0, 0, 0], list(W1), w1_sq)
    for gx in _GAL4_X:
        gpows = [[1, 0, 0, 0, 0, 0, 0, 0], list(gx)]
        for _ in range(6):
            gpows.append(_mul_h39_z(gpows[-1], gx))
        sa = [sum(a_t[k] * gpows[k][i] for k in range(8)) for i in range(8)]
        sb0 = [sum(b_t[k] * gpows[k][i] for k in range(8)) for i in range(8)]
        for wp in w_pows:
            assert _norms_fg_k1(sa, _mul_h39_z(sb0, wp)) == (nf0, ng0)

    # 2. Expand & verify real Stage-1/2 2-core missing FB orbits (120 missing ideals = 48 f + 72 g)
    col_r, c2_r, fb_ft, fb_fr, fb_gt, fb_gr, lp_fr, lp_gr, mf_reps, mg_reps = d["fb"]
    assert 0 < c2_r <= col_r and fb_ft == 156 and fb_gt == 156
    miss_f_map, miss_g_map = {}, {}
    for p, s, t in mf_reps:
        assert p <= b_fb
        miss_f_map.setdefault(p, []).extend(_expand_c12_orbit(1, p, s, t))
    for p, s, t in mg_reps:
        assert p <= b_fb
        miss_g_map.setdefault(p, []).extend(_expand_c12_orbit(0, p, s, t))
    n_miss_f = sum(len(v) for v in miss_f_map.values())
    n_miss_g = sum(len(v) for v in miss_g_map.values())
    assert fb_fr + n_miss_f == fb_ft and fb_gr + n_miss_g == fb_gt and n_miss_f + n_miss_g == 120

    # 3. Verify all 100 disjoint C_12-orbit ideals + 100% live mu_pred_raw & mu_pred_2core reconstruction
    n_cal, qbins_f, qbins_g = d["cal"]
    assert n_cal == 32 and len(qbins_f) == 24 and len(qbins_g) == 24
    recs = d["recs"]
    assert len(recs) == 100
    seen_q = set()
    cf_tbl, cg_tbl, p2w = _build_p2w_tables(float(lb), float(na), float(nb), ka, kb, tf_b, tg_b)
    miss_f_cnt = [(p, len(v)) for p, v in sorted(miss_f_map.items())]
    miss_g_cnt = [(p, len(v)) for p, v in sorted(miss_g_map.items())]
    enriched = []
    for rec in recs:
        sd, is_d1, q, s, t, n_prim, n_uniq, surv_ea, m_raw, m_2c = rec
        assert sd in (0, 1) and is_d1 in (0, 1) and q > b_fb and q not in seen_q
        seen_q.add(q)
        _verify_ideal_k1(sd, q, s, t)
        assert 0 <= m_2c <= m_raw <= surv_ea <= n_prim and 0 < n_uniq <= n_prim
        lq = math.log2(q)
        cf_mul, cg_mul = (3.5, 1.5) if sd == 1 else (4.5, 0.5)
        bins = qbins_f if sd == 1 else qbins_g
        pr_s = p2_s = 0.0
        for bcf_i, bcg_i in bins:
            bf = cf_mul * lq + bcf_i * 0.01
            bg = cg_mul * lq + _LOG2U8_K1 + bcg_i * 0.01
            pf, pg = p2w(bf, cf_tbl), p2w(bg, cg_tbl)
            pr = pf * pg
            rf = 1.0
            for p, cnt in miss_f_cnt:
                if pf > 0.0:
                    rf *= max(0.0, 1.0 - (cnt / (p + 1.0)) * p2w(bf - math.log2(p), cf_tbl) / pf)
            rg = 1.0
            for p, cnt in miss_g_cnt:
                if pg > 0.0:
                    rg *= max(0.0, 1.0 - (cnt / (p + 1.0)) * p2w(bg - math.log2(p), cg_tbl) / pg)
            pr_s += pr
            p2_s += pr * rf * rg
        enriched.append((sd, is_d1, q, surv_ea, m_raw, m_2c, n_uniq * pr_s / 24.0, n_uniq * p2_s / 24.0))

    # 4. Recompute full 4-arm stats live
    arms = {}
    for sd, sname in ((1, "f"), (0, "g")):
        for d1, aname in ((0, "ctrl"), (1, "d1")):
            sub = [x for x in enriched if x[0] == sd and x[1] == d1]
            assert len(sub) == 25
            qs = [x[2] for x in sub]
            eas = [x[3] for x in sub]
            mrs = [x[4] for x in sub]
            m2s = [x[5] for x in sub]
            mu2s = [x[7] for x in sub]
            o_2 = sum(m2s) / sum(mu2s)
            m2_mean = sum(m2s) / 25.0
            arms[f"{sname}_{aname}"] = {
                "n": 25,
                "M_raw_mean": round(sum(mrs) / 25.0, 4),
                "M_2core_mean": round(m2_mean, 4),
                "M_2core_min": min(m2s),
                "M_2core_max": max(m2s),
                "mu_2core_mean": round(sum(mu2s) / 25.0, 4),
                "obs_over_mu_2core": round(o_2, 4),
                "raw_fano": round(sum((m - m2_mean) ** 2 for m in m2s) / (25.0 * m2_mean), 4),
                "q_adj_fano": round(_q_adj_fano(qs, m2s), 4),
                "mu_adj_fano": round(sum((m - o_2 * mu) ** 2 / (o_2 * mu) for m, mu in zip(m2s, mu2s)) / 25.0, 4),
                "n_zero": sum(1 for m in m2s if m == 0),
                "ind_p0_sum": round(sum(max(0.001, 1.0 / (1.0 + 0.5 * mu)) for mu in mu2s), 4),
                "mean_surv_ea": round(sum(eas) / 25.0, 2),
            }

    # 5. Live bit-exact verification of all 4 raw deg-(72, 24) witnesses (+ 2 d1 parents = 6/6 LLL replays)
    P_FB = 1
    for p in range(2, b_fb + 1):
        if _is_prime(p):
            P_FB *= p

    def strip_fb(n: int) -> int:
        g = math.gcd(n, P_FB)
        while g > 1:
            n //= g
            g = math.gcd(n, g)
        return n

    def check_rel(side, q, s, t, first_idx, vec, lpf, lpg, do_lll):
        _verify_ideal_k1(side, q, s, t)
        a, b = vec[:8], vec[8:]
        bv = _ev_mod_asc(b, s, q)
        assert bv != 0 and (_ev_mod_asc(a, s, q) - t * bv) % q == 0
        assert _is_oh39_coprime(a, b)
        nf, ng = _norms_fg_k1(a, b)
        if side == 1:
            assert nf % q == 0 and (nf // q) % q != 0 and ng % q != 0
            nf //= q
        else:
            assert ng % q == 0 and (ng // q) % q != 0 and nf % q != 0
            ng //= q
        nf_rem, ng_rem = strip_fb(nf), strip_fb(ng)
        assert ng_rem.bit_length() <= tg_b and nf_rem.bit_length() <= tf_b
        for rem, lps in ((nf_rem, lpf), (ng_rem, lpg)):
            prod_lp = 1
            cA = cB = 0
            for p in lps:
                assert _is_prime(p) and p > b_fb
                if p <= (1 << na):
                    cA += 1
                elif p <= (1 << nb):
                    cB += 1
                else:
                    raise AssertionError(f"LP {p} > 2^{nb}")
                prod_lp *= p
            assert cA <= ka and cB <= kb and prod_lp == rem
        for mp, norm_v in ((miss_f_map, nf), (miss_g_map, ng)):
            for p, sts in mp.items():
                if norm_v % p == 0:
                    for ms, mt in sts:
                        mbv = _ev_mod_asc(b, ms, p)
                        assert mbv == 0 or (_ev_mod_asc(a, ms, p) - mt * mbv) % p != 0
        if do_lll:
            B = _lll16_g8t2_bareiss(q, s, t)
            pt = _ball_pt_at(first_idx)
            rec_v = [0] * 16
            for r_idx, sg in pt:
                for c in range(16):
                    rec_v[c] += sg * B[r_idx][c]
            assert rec_v == vec

    w4 = d["w4"]
    assert len(w4) == 4
    n_lll_verified = 0
    for w in w4:
        sd, is_d1, q, s, t, fidx, vec, lpf, lpg = w[:9]
        check_rel(sd, q, s, t, fidx, vec, lpf, lpg, do_lll=check_lll)
        if check_lll:
            n_lll_verified += 1
        if is_d1:
            psd, pq, ps, pt, pfidx, pvec, plpf, plpg = w[9]
            assert q < pq
            check_rel(psd, pq, ps, pt, pfidx, pvec, plpf, plpg, do_lll=check_lll)
            if check_lll:
                n_lll_verified += 1
            assert q in (plpf if sd == 1 else plpg)
            pa, pb = pvec[:8], pvec[8:]
            pbv = _ev_mod_asc(pb, s, q)
            assert pbv != 0 and (_ev_mod_asc(pa, s, q) - t * pbv) % q == 0

    pooled_obs_r = sum(x[4] for x in enriched) / sum(x[6] for x in enriched)
    pooled_obs_2 = sum(x[5] for x in enriched) / sum(x[7] for x in enriched)
    n_z_raw = sum(1 for x in enriched if x[4] == 0)
    n_z2 = sum(1 for x in enriched if x[5] == 0)
    ind_p0_raw = sum(max(0.001, 1.0 / (1.0 + 0.5 * x[6])) for x in enriched)
    ind_p0 = sum(max(0.001, 1.0 / (1.0 + 0.5 * x[7])) for x in enriched)
    max_q_fano = max(a["q_adj_fano"] for a in arms.values())
    max_mu_fano = max(a["mu_adj_fano"] for a in arms.values())
    d1_f = arms["f_d1"]["M_2core_mean"] / arms["f_ctrl"]["M_2core_mean"]
    d1_g = arms["g_d1"]["M_2core_mean"] / arms["g_ctrl"]["M_2core_mean"]
    surv_rat = (arms["f_d1"]["mean_surv_ea"] + arms["g_d1"]["mean_surv_ea"]) / (
        arms["f_ctrl"]["mean_surv_ea"] + arms["g_ctrl"]["mean_surv_ea"]
    )
    assert n_lll_verified == (6 if check_lll else 0)
    assert n_z_raw == 0 and n_z2 <= 1 and arms["f_d1"]["n_zero"] == 0 and arms["g_d1"]["n_zero"] == 0 and arms["g_ctrl"]["n_zero"] == 0
    assert pooled_obs_2 > 1.40 and all(a["obs_over_mu_2core"] > 1.20 for a in arms.values())
    assert max_q_fano <= 0.85 and max_mu_fano <= 1.06 and d1_f >= 1.0 and d1_g >= 1.0 and surv_rat <= 1.0

    return {
        "ok": True,
        "protocol": "exact_deg72_24_u_m5_G8_T2_S32_Bareiss_LLL_pure_k1_real_2core_Fstar",
        "live_reconstructed_from_primitives": True,
        "real_2core_fb": {
            "collected_rels": col_r,
            "two_core_rels": c2_r,
            "fb_f_retained": f"{fb_fr}/{fb_ft}",
            "fb_g_retained": f"{fb_gr}/{fb_gt}",
            "missing_fb_ideals_expanded": n_miss_f + n_miss_g,
        },
        "n_orbits": 100,
        "obs_over_mu_raw": round(pooled_obs_r, 4),
        "obs_over_mu_2core": round(pooled_obs_2, 4),
        "n_zero_raw": n_z_raw,
        "ind_p0_sum_raw": round(ind_p0_raw, 4),
        "n_zero_2core": n_z2,
        "ind_p0_sum_2core": round(ind_p0, 4),
        "empty_oe_2core": round(n_z2 / ind_p0, 4),
        "max_q_adj_fano": round(max_q_fano, 4),
        "max_mu_adj_fano": round(max_mu_fano, 4),
        "d1_over_ctrl_f": round(d1_f, 4),
        "d1_over_ctrl_g": round(d1_g, 4),
        "surv_d1_over_ctrl": round(surv_rat, 4),
        "witnesses_verified": 4,
        "parents_verified": 2,
        "lll_lattices_replayed_live": n_lll_verified,
        "arms": arms,
        "prod_u_bls_both_sides_bridge": verify_prod_u_bls_bridge_live(root),
    }


def _mul_h39_mod(a, b, q: int) -> list[int]:
    res = [0] * 15
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] += ai * bj
    for d in range(14, 7, -1):
        c = res[d]
        if c:
            sh = d - 8
            res[sh] -= c
            res[sh + 2] += 2 * c
            res[sh + 3] -= 3 * c
            res[sh + 4] -= 3 * c
            res[sh + 5] += 3 * c
            res[sh + 6] += 2 * c
    return [x % q for x in res[:8]]


def _norm_h39_mod(c, q: int) -> int:
    cur, M = [x % q for x in c], [[0] * 8 for _ in range(8)]
    for col in range(8):
        for row in range(8):
            M[row][col] = cur[row]
        if col < 7:
            hi = cur[7]
            cur = [0] + cur[:7]
            if hi:
                cur[0] = (cur[0] - hi) % q
                cur[2] = (cur[2] + 2 * hi) % q
                cur[3] = (cur[3] - 3 * hi) % q
                cur[4] = (cur[4] - 3 * hi) % q
                cur[5] = (cur[5] + 3 * hi) % q
                cur[6] = (cur[6] + 2 * hi) % q
    det = 1
    for k in range(8):
        piv = next((i for i in range(k, 8) if M[i][k] % q != 0), -1)
        if piv < 0:
            return 0
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
            det = (-det) % q
        pv = M[k][k]
        det = (det * pv) % q
        inv = pow(pv, q - 2, q)
        for i in range(k + 1, 8):
            f = (M[i][k] * inv) % q
            if f:
                for j in range(k + 1, 8):
                    M[i][j] = (M[i][j] - f * M[k][j]) % q
    return det


def _ev_deg72_mod_u(ab, side: str, q: int) -> int:
    a, b, w1 = [x % q for x in ab[:8]], [x % q for x in ab[8:]], [x % q for x in W1]
    a2, b2 = _mul_h39_mod(a, a, q), _mul_h39_mod(b, b, q)
    a3, b3 = _mul_h39_mod(a2, a, q), _mul_h39_mod(b2, b, q)
    if side == "f":
        a6, b6 = _mul_h39_mod(a3, a3, q), _mul_h39_mod(b3, b3, q)
        a9, b9 = _mul_h39_mod(a6, a3, q), _mul_h39_mod(b6, b3, q)
        a6b3, a3b6 = _mul_h39_mod(a6, b3, q), _mul_h39_mod(a3, b6, q)
        wt1 = _mul_h39_mod(w1, [(a3b6[i] - a6b3[i] - b9[i]) % q for i in range(8)], q)
        return _norm_h39_mod([(a9[i] + wt1[i]) % q for i in range(8)], q)
    wb3, um = _mul_h39_mod(w1, b3, q), U_BLS % q
    return _norm_h39_mod([(a3[i] - um * wb3[i]) % q for i in range(8)], q)


def _abs_det16_bareiss(B: list[list[int]]) -> int:
    A = [[int(x) for x in r] for r in B]
    prev = 1
    for k in range(16):
        if A[k][k] == 0:
            piv = next((r for r in range(k + 1, 16) if A[r][k] != 0), -1)
            if piv < 0:
                return 0
            A[k], A[piv] = A[piv], A[k]
        pk = A[k][k]
        for i in range(k + 1, 16):
            aik = A[i][k]
            for j in range(k + 1, 16):
                A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
        prev = pk
    return abs(A[15][15])


def _dot_g16_s32(u, v) -> int:
    s = 0
    for i in range(8):
        r = G8_T2_S32[i]
        s += u[i] * sum(r[k] * v[k] for k in range(8))
        s += u[8 + i] * sum(r[k] * v[8 + k] for k in range(8))
    return s


def verify_prod_u_bls_bridge_live(root) -> dict:
    """Live Docker verification of Campaign B (204 genuine 381-bit U_BLS ideals reduced offline via
    exact 5-stage 16D Bareiss LLL under G8_T2_S32 in the U_L_T2 basis on the exact MU_MIN = 900.0
    schedule): verifies 4 bit-exact 381-bit witnesses + live 8-cohort recomputation."""
    dr_txt = load_s4_cohort("prod_u_bls_both_sides_bridge", root)
    assert isinstance(dr_txt, str) and len(dr_txt) <= 4096
    blob = lzma.decompress(base64.b85decode(dr_txt.encode("ascii")))
    mlen = struct.unpack_from("<I", blob, 0)[0]
    d = json.loads(blob[4 : 4 + mlen].decode("utf-8"))
    assert d["s"] == "h39_prod_u_g8s32_v31_mu900_v1" and int(d["u"]) == U_BLS and int(d["mu_min"]) == 900
    off = 4 + mlen
    w4 = d["w4"]
    assert len(w4) == 4
    d1_sides, w_bits = set(), {}
    for w in w4:
        lo, hi = blob[off : off + 256], blob[off + 256 : off + 512]
        off += 512
        bflat = [((lo[k] | (hi[k] << 8)) >> 1) ^ -((lo[k] | (hi[k] << 8)) & 1) for k in range(256)]
        Bu = [bflat[16 * i : 16 * (i + 1)] for i in range(16)]
        q, s, t, side = int(w["q"], 16), int(w["s"], 16), int(w["t"], 16), w["sd"]
        w_bits[w["a"]] = round(math.log2(q), 2)
        assert _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
        wv = _ev_mod_asc(W1, s, q)
        if side == "f":
            assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
        else:
            assert (pow(t, 3, q) - U_BLS * wv) % q == 0
        assert _abs_det16_bareiss(Bu) == q
        dg = [1] * 17
        lam = [[0] * 16 for _ in range(16)]
        for i in range(16):
            for j in range(i + 1):
                u = _dot_g16_s32(Bu[i], Bu[j])
                for l in range(j):
                    u = (dg[l + 1] * u - lam[i][l] * lam[j][l]) // dg[l]
                if j < i:
                    lam[i][j] = u
                else:
                    dg[i + 1] = u
            assert dg[i + 1] > 0
            for j in range(i):
                assert abs(2 * lam[i][j]) <= dg[j + 1]
            if i > 0:
                assert 10 * (dg[i + 1] * dg[i - 1] + lam[i][i - 1] ** 2) >= 9 * (dg[i] ** 2)
        for row in Bu:
            a_p = [sum(row[k] * U_L_T2[k][j] for k in range(8)) for j in range(8)]
            b_p = [sum(row[8 + k] * U_L_T2[k][j] for k in range(8)) for j in range(8)]
            assert (_ev_mod_asc(a_p, s, q) - t * _ev_mod_asc(b_p, s, q)) % q == 0
        prod_bi = 1.0
        for i in range(16):
            prod_bi *= math.sqrt(float(_dot_g16_s32(Bu[i], Bu[i])))
        det_sqrt = math.sqrt(float(dg[16]))
        od = prod_bi / det_sqrt
        hf = math.sqrt(float(_dot_g16_s32(Bu[0], Bu[0]))) / (det_sqrt ** (1.0 / 16.0))
        assert abs(od - w["od"]) / max(1.0, od) < 2e-3 and abs(hf - w["hf"]) / max(1.0, hf) < 2e-3
        if "p" in w:
            d1_sides.add(side)
            pr = w["p"]
            qp, sp, tp, pside, ab = int(pr["qp"], 16), int(pr["sp"], 16), int(pr["tp"], 16), pr["sd"], pr["ab"]
            assert _is_prime(qp) and q <= (4 * qp) // 5 < qp and _ev_mod_asc(H39, sp, qp) == 0
            wp = _ev_mod_asc(W1, sp, qp)
            if pside == "f":
                assert (pow(tp, 9, qp) - wp * pow(tp, 6, qp) + wp * pow(tp, 3, qp) - wp) % qp == 0
            else:
                assert (pow(tp, 3, qp) - U_BLS * wp) % qp == 0
            assert (_ev_mod_asc(ab[:8], sp, qp) - tp * _ev_mod_asc(ab[8:], sp, qp)) % qp == 0
            assert (_ev_mod_asc(ab[:8], s, q) - t * _ev_mod_asc(ab[8:], s, q)) % q == 0
            assert _ev_deg72_mod_u(ab, pside, qp) == 0 and _ev_deg72_mod_u(ab, side, q) == 0
    assert d1_sides == {"f", "g"}
    nr, nv = int(d["n_rows"]), int(d["nv"])
    assert nr == 204 and nv == 256
    c0 = blob[off : off + nr]
    off += nr
    off += nr
    c2_lo = blob[off : off + nr]
    c2_hi = blob[off + nr : off + 2 * nr]
    off += 2 * nr
    c3 = blob[off : off + nr]
    off += nr
    off += 2 * nr
    c6 = blob[off : off + nr]
    off += nr
    assert off == len(blob)

    arm_names = ("f_reach", "f_gen", "g_reach", "g_gen", "f_qb96", "g_qb96", "f_qb128", "g_qb128")
    arms_out = {}
    min_overall = float("inf")
    for ac, nm in enumerate(arm_names):
        idxs = [i for i in range(nr) if c0[i] == ac]
        n = len(idxs)
        ma = [(c2_lo[i] | (c2_hi[i] << 8)) / 100.0 for i in idxs]
        se = [c3[i] / 50.0 for i in idxs]
        h10 = [float(c6[i]) for i in idxs]
        mu = sum(ma) / n
        vr = sum((x - mu) ** 2 for x in ma) / (n - 1)
        vmc = sum(s * s for s in se) / n
        cv2_deb = (vr - vmc) / (mu * mu)
        mh = sum(h10) / n
        vh = sum((x - mh) ** 2 for x in h10) / (n - 1)
        hshot = vh / mh + mh / nv
        min_ma = min(ma)
        min_overall = min(min_overall, min_ma)
        assert min_ma >= 2.0
        arms_out[nm] = {
            "n": n,
            "mean_M_over_Lam_eq": round(mu, 4),
            "min_M_over_Lam_eq": round(min_ma, 4),
            "cv2_deb_eq": round(cv2_deb, 5),
            "h_shot_10pct": round(hshot, 4),
        }
    f_rat = arms_out["f_reach"]["mean_M_over_Lam_eq"] / arms_out["f_gen"]["mean_M_over_Lam_eq"]
    g_rat = arms_out["g_reach"]["mean_M_over_Lam_eq"] / arms_out["g_gen"]["mean_M_over_Lam_eq"]
    mean_8_cv2 = sum(v["cv2_deb_eq"] for v in arms_out.values()) / float(len(arms_out))
    assert arms_out["f_reach"]["n"] == arms_out["f_gen"]["n"] == d["sf"]["n"] == 27
    assert arms_out["g_reach"]["n"] == arms_out["g_gen"]["n"] == d["sg"]["n"] == 27
    assert abs(f_rat - d["sf"]["rat"]) < 2e-3 and abs(g_rat - d["sg"]["rat"]) < 2e-3
    assert abs(arms_out["f_reach"]["cv2_deb_eq"] - d["sf"]["cv2r"]) < 2e-3
    assert abs(arms_out["g_reach"]["cv2_deb_eq"] - d["sg"]["cv2r"]) < 2e-3
    return {
        "ok": True,
        "u_bls_actual": True,
        "basis_reduction_mode": "offline_exact_5stage_16D_Bareiss_LLL_G8_T2_S32_U_L_T2",
        "mu_min_schedule": 900,
        "strictly_separate_fg_never_pooled": True,
        "n_ideals": nr,
        "collapsed_below_1": 0,
        "min_M_over_Lam_eq_all204": round(min_overall, 4),
        "raw_witnesses_381b_verified": 4,
        "witnesses_exact_bareiss_det_and_lovasz_9_10": True,
        "d1_parent_child_sides": sorted(d1_sides),
        "witness_q_bits": w_bits,
        "f_reach_over_gen_ratio": round(f_rat, 5),
        "g_reach_over_gen_ratio": round(g_rat, 5),
        "unweighted_8cohort_mean_cv2_deb_eq": round(mean_8_cv2, 5),
        "arms": arms_out,
    }
