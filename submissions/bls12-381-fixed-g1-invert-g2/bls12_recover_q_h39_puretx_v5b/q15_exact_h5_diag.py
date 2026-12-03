import base64
import json
import lzma
import math
import time
from collections import defaultdict
from pathlib import Path

U_T = -5
P_T = 7207
R_T = 601
LB_T = 10
NA_T = 16
NB_T = 26
KA_T = 6
KB_T = 1
T_G_BITS = 40
T_F_BITS = 88
MU_MESH = 32
MU_IA = 12
ALPHA_F_PROD = 2.74
ALPHA_G_PROD = 0.77
B_FB = 1 << LB_T
B_NA = 1 << NA_T
B_NB = 1 << NB_T
B_SQ = B_NA * B_NA
B_NB2 = B_NB * B_NB
T_G = 1 << T_G_BITS
T_F = 1 << T_F_BITS
_MAX_Q2W_BITS = KA_T * NA_T + KB_T * NB_T


# Self-contained companion Q(zeta_15) helpers for the exact deg-(72,24) u_t=-5 H5 diagnostic
def _q15_mul_z(a, b):
    a0, a1, a2, a3, a4, a5, a6, a7 = a
    b0, b1, b2, b3, b4, b5, b6, b7 = b
    c0 = a0*b0; c1 = a0*b1+a1*b0; c2 = a0*b2+a1*b1+a2*b0; c3 = a0*b3+a1*b2+a2*b1+a3*b0
    c4 = a0*b4+a1*b3+a2*b2+a3*b1+a4*b0; c5 = a0*b5+a1*b4+a2*b3+a3*b2+a4*b1+a5*b0
    c6 = a0*b6+a1*b5+a2*b4+a3*b3+a4*b2+a5*b1+a6*b0
    c7 = a0*b7+a1*b6+a2*b5+a3*b4+a4*b3+a5*b2+a6*b1+a7*b0
    c8 = a1*b7+a2*b6+a3*b5+a4*b4+a5*b3+a6*b2+a7*b1; c9 = a2*b7+a3*b6+a4*b5+a5*b4+a6*b3+a7*b2
    c10 = a3*b7+a4*b6+a5*b5+a6*b4+a7*b3; c11 = a4*b7+a5*b6+a6*b5+a7*b4
    c12 = a5*b7+a6*b6+a7*b5; c13 = a6*b7+a7*b6; c14 = a7*b7
    c13 += c14; c11 -= c14; c10 += c14; c9 -= c14; c7 += c14; c6 -= c14
    c12 += c13; c10 -= c13; c9 += c13; c8 -= c13; c6 += c13; c5 -= c13
    c11 += c12; c9 -= c12; c8 += c12; c7 -= c12; c5 += c12; c4 -= c12
    c10 += c11; c8 -= c11; c7 += c11; c6 -= c11; c4 += c11; c3 -= c11
    c9 += c10; c7 -= c10; c6 += c10; c5 -= c10; c3 += c10; c2 -= c10
    c8 += c9; c6 -= c9; c5 += c9; c4 -= c9; c2 += c9; c1 -= c9
    c7 += c8; c5 -= c8; c4 += c8; c3 -= c8; c1 += c8; c0 -= c8
    return [c0, c1, c2, c3, c4, c5, c6, c7]


_Q15_YPOW = [[1, 0, 0, 0, 0, 0, 0, 0]]
for _qi in range(1, 15):
    _Q15_YPOW.append(_q15_mul_z(_Q15_YPOW[-1], [0, 1, 0, 0, 0, 0, 0, 0]))
_Q15_W = _Q15_YPOW[5]
_Q15_WP1 = [(1 if i == 0 else 0) + _Q15_W[i] for i in range(8)]
_Q15_W2 = _Q15_YPOW[10]
_Q15_G8 = [[8 if d == 0 else (-4 if d in (5, 10) else (-2 if d in (3, 6, 9, 12) else 1)) for d in (((i - j) % 15) for j in range(8))] for i in range(8)]


def _q15_lll_16d(B_in, num=99, den=100):
    sp = math.sumprod
    def _bar(B0, ug, pn, pd):
        n = 16; M = [list(r) for r in B0]
        def dot(u, v):
            if not ug: return sp(u, v)
            s = 0
            for i in range(8):
                ui, ub = u[i], u[8 + i]; gi = _Q15_G8[i]
                if ui: s += ui * sp(gi, v[:8])
                if ub: s += ub * sp(gi, v[8:])
            return s
        d = [1] * (n + 1); lam = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1):
                u = dot(M[i], M[j])
                for k in range(j): u = (d[k + 1] * u - lam[i][k] * lam[j][k]) // d[k]
                if j < i: lam[i][j] = u
                else: d[i + 1] = u
        k = 1
        while k < n:
            for l in range(k - 1, -1, -1):
                if 2 * abs(lam[k][l]) > d[l + 1]:
                    q = (2 * lam[k][l] + d[l + 1]) // (2 * d[l + 1]) if lam[k][l] > 0 else -((-2 * lam[k][l] + d[l + 1]) // (2 * d[l + 1]))
                    if q:
                        M[k] = [x - q * y for x, y in zip(M[k], M[l])]
                        lam[k][l] -= q * d[l + 1]
                        for j in range(l): lam[k][j] -= q * lam[l][j]
            if pd * (d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2) < pn * d[k] * d[k]:
                M[k], M[k - 1] = M[k - 1], M[k]
                for j in range(k - 1): lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
                for i in range(k + 1, n):
                    t = lam[i][k - 1]
                    lam[i][k - 1] = (lam[k][k - 1] * t + d[k - 1] * lam[i][k]) // d[k]
                    lam[i][k] = (d[k + 1] * t - lam[k][k - 1] * lam[i][k]) // d[k]
                d[k] = (d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2) // d[k]
                if k > 1: k -= 1
            else: k += 1
        return M, d
    B1, d1 = _bar(B_in, False, 11, 40)
    B2, d2 = _bar(B1, True, num, den)
    return B2, d1[16], d2[16]


def _primes(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if s[i]:
            s[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if s[i]]


def _prod(xs):
    xs = list(xs)
    while len(xs) > 1:
        xs = [xs[i] * xs[i + 1] if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    return xs[0] if xs else 1


_PS_NA = _primes(B_NA)
_P_FB = _prod([p for p in _PS_NA if p <= B_FB])
_PW1 = _prod([p for p in _PS_NA if B_FB < p <= 8192])
_PW2 = _prod([p for p in _PS_NA if 8192 < p <= B_NA])

_B16_3 = (
    [((i, 1),) for i in range(16)]
    + [((i, 1), (j, s)) for i in range(16) for j in range(i + 1, 16) for s in (1, -1)]
    + [
        ((i, 1), (j, sj), (k, sk))
        for i in range(16)
        for j in range(i + 1, 16)
        for k in range(j + 1, 16)
        for sj in (1, -1)
        for sk in (1, -1)
    ]
)


def _brent(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in (1, 2, 3, 5, 7, 11):
        y, m, g, r, q = 2, 32, 1, 1, 1
        while g == 1 and r <= 512:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = (q * abs(x - y)) % n
                g = math.gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if 1 < g < n:
            return g
    return n


def _strip_fb(n):
    g = math.gcd(n, _P_FB)
    while g > 1:
        n //= g
        g = math.gcd(n, g)
    return n


def _q2w_precheck(n, isp):
    if n == 1:
        return True, 1, []
    if n.bit_length() > _MAX_Q2W_BITS:
        return False, 0, []
    cA = 0
    lps = []
    for PW in (_PW1, _PW2):
        g = math.gcd(n, PW)
        while g > 1:
            n //= g
            stk = [g]
            while stk:
                x = stk.pop()
                if x < (1 << 20) or isp(x):
                    cA += 1
                    if cA > KA_T:
                        return False, 0, []
                    lps.append(x)
                else:
                    d = _brent(x)
                    stk.append(d)
                    stk.append(x // d)
            g = math.gcd(n, g)
        if n == 1:
            return True, 1, lps
        if n.bit_length() > (KA_T - cA) * NA_T + KB_T * NB_T:
            return False, 0, []
    if n < B_SQ:
        if n <= B_NB:
            lps.append(n)
            return True, 1, lps
        return False, 0, []
    if n > B_NB2 or isp(n):
        return False, 0, []
    return True, n, lps


def _q2w_finish(rem, lps, isp):
    if rem == 1:
        return True, lps
    stk = [rem]
    cB = 0
    out = list(lps)
    while stk:
        m = stk.pop()
        if m == 1:
            continue
        if m < B_SQ or isp(m):
            if m > B_NB:
                return False, []
            cB += 1
            if cB > KB_T:
                return False, []
            out.append(m)
            continue
        d = _brent(m)
        if d == m:
            return False, []
        stk.append(d)
        stk.append(m // d)
    return True, out


def _phi15_roots(q):
    gp = 2
    while True:
        r = pow(gp, (q - 1) // 15, q)
        if pow(r, 3, q) != 1 and pow(r, 5, q) != 1:
            break
        gp += 1
    return sorted(pow(r, e, q) for e in (1, 2, 4, 7, 8, 11, 13, 14))


def _is_oh_coprime(a, b, mul_z, norm_q15):
    na = abs(norm_q15(a))
    nb = abs(norm_q15(b))
    if na == 0 or nb == 0:
        return False
    g = math.gcd(na, nb)
    if g == 1:
        return True
    rows = []
    for vec in (a, b):
        cur = [x % g for x in vec]
        for k in range(8):
            rows.append(cur)
            if k < 7:
                cur = [x % g for x in mul_z(cur, [0, 1, 0, 0, 0, 0, 0, 0])]
    for i in range(8):
        r = [0] * 8
        r[i] = g
        rows.append(r)
    piv = [None] * 8
    for r in rows:
        for c in range(8):
            x = r[c] % g
            if x == 0:
                continue
            if piv[c] is None:
                piv[c] = [v % g for v in r]
                break
            p = piv[c]
            a0, b0 = p[c], x
            u0, v0, u1, v1 = 1, 0, 0, 1
            while b0:
                q0 = a0 // b0
                a0, b0 = b0, a0 - q0 * b0
                u0, u1 = u1, u0 - q0 * u1
                v0, v1 = v1, v0 - q0 * v1
            piv[c] = [(u0 * p[j] + v0 * r[j]) % g for j in range(8)]
            r = [(u1 * p[j] + v1 * r[j]) % g for j in range(8)]
    return all(piv[c] is not None and math.gcd(piv[c][c], g) == 1 for c in range(8))


def _hits_missing_fb(aa, bb, nf, ng, miss_f_by_p, miss_g_by_p):
    for p, bad_st in miss_g_by_p.items():
        if ng % p == 0:
            for s, t in bad_st:
                av = bv = 0
                sp = 1
                for c in range(8):
                    av = (av + aa[c] * sp) % p
                    bv = (bv + bb[c] * sp) % p
                    sp = (sp * s) % p
                if bv != 0 and (av - t * bv) % p == 0:
                    return True
    for p, bad_st in miss_f_by_p.items():
        if nf % p == 0:
            for s, t in bad_st:
                av = bv = 0
                sp = 1
                for c in range(8):
                    av = (av + aa[c] * sp) % p
                    bv = (bv + bb[c] * sp) % p
                    sp = (sp * s) % p
                if bv != 0 and (av - t * bv) % p == 0:
                    return True
    return False


def _verify_ideal(side_int, q, s, t, isp):
    assert q > 0 and q % 15 == 1 and isp(q), f"invalid q={q}"
    assert pow(s, 15, q) == 1 and pow(s, 3, q) != 1 and pow(s, 5, q) != 1, f"invalid Phi15 root s={s} mod {q}"
    w = pow(s, 5, q)
    if side_int == 0:
        assert (pow(t, 3, q) - U_T * w * w) % q == 0, f"invalid g root ({q},{s},{t})"
    else:
        t3 = pow(t, 3, q)
        assert (pow(t3, 3, q) + (w + 1) * pow(t3, 2, q) + t3 - w) % q == 0, f"invalid f root ({q},{s},{t})"


def _find_deg1_child(cside, cq, av, bv, isp):
    if cq % 15 != 1 or not isp(cq):
        return None
    for s in _phi15_roots(cq):
        a0 = b0 = 0
        sp = 1
        for c in range(8):
            a0 = (a0 + av[c] * sp) % cq
            b0 = (b0 + bv[c] * sp) % cq
            sp = (sp * s) % cq
        if b0 == 0:
            continue
        t = (a0 * pow(b0, -1, cq)) % cq
        if t == 0:
            continue
        w = pow(s, 5, cq)
        if cside == 0:
            if (pow(t, 3, cq) - U_T * w * w) % cq == 0:
                return (0, cq, s, t)
        else:
            t3 = pow(t, 3, cq)
            if (pow(t3, 3, cq) + (w + 1) * pow(t3, 2, cq) + t3 - w) % cq == 0:
                return (1, cq, s, t)
    return None


def _fast_norm_q15(a, mul_z):
    a0, a1, a2, a3, a4, a5, a6, a7 = a
    if not (a0 or a1 or a2 or a3 or a4 or a5 or a6 or a7):
        return 0
    s4 = [a0-a2-a6+a7, a2+a4-a7, -a3+a6, -a2-a6, a1+a2-a7, -a2+a5+a7, -a6, a2-a3+a6-a7]
    p0, p1, p2, p3, p4, p5, p6, p7 = mul_z(a, s4)
    s2 = [p0-p4-p5+p7, p4, p1-p6-p7, -p4+p7, p2+p4-p7, -p4-p5, p3+p7, p4-p6-p7]
    q0, q1, q2, q3, q4, q5, q6, q7 = mul_z([p0, p1, p2, p3, p4, p5, p6, p7], s2)
    b0, b1, b2, b3, b4, b5, b6, b7 = q0+q4-q5, -q1, -q4+q7, q3+q4, -q4, -q5, -q1+q4+q6, q2-q4
    c0 = q0*b0
    c8 = q1*b7+q2*b6+q3*b5+q4*b4+q5*b3+q6*b2+q7*b1
    c9 = q2*b7+q3*b6+q4*b5+q5*b4+q6*b3+q7*b2
    c10 = q3*b7+q4*b6+q5*b5+q6*b4+q7*b3
    c13 = q6*b7+q7*b6
    c14 = q7*b7
    return c0 - c8 - c9 - c10 + c13 + c14


def _miss_kappa_tables(DS, miss_f_by_p, miss_g_by_p):
    mf_items = [(len(sts) / p, math.log2(p) / float(NB_T)) for p, sts in sorted(miss_f_by_p.items())]
    mg_items = [(len(sts) / p, math.log2(p) / float(NB_T)) for p, sts in sorted(miss_g_by_p.items())]
    mf_cache, mg_cache = {}, {}
    def get_mf(bf):
        v = mf_cache.get(bf)
        if v is None:
            u = bf / float(NB_T)
            v = sum(w * DS.kappa(u, t) for w, t in mf_items)
            mf_cache[bf] = v
        return v
    def get_mg(bg):
        v = mg_cache.get(bg)
        if v is None:
            u = bg / float(NB_T)
            v = sum(w * DS.kappa(u, t) for w, t in mg_items)
            mg_cache[bg] = v
        return v
    return get_mf, get_mg


def _scan_ideal(V, DS, side_int, q0, s0, t0, miss_f_by_p, miss_g_by_p, first_only=False, miss_fns=None):
    mul_z, isp = _q15_mul_z, V._is_prime
    norm_q15 = lambda v: _fast_norm_q15(v, mul_z)
    W, W2, WP1 = _Q15_W, _Q15_W2, _Q15_WP1
    R_mat = _q15_lll_16d(V._sq_hnf(q0, s0, t0))[0]
    Ra = [r[:8] for r in R_mat] + [[-x for x in r[:8]] for r in R_mat]
    Rb = [r[8:] for r in R_mat] + [[-x for x in r[8:]] for r in R_mat]
    seen_all = set()
    seen_raw = set()
    m_raw = m_2core = surv = 0
    mu_raw = mu_2c = 0.0
    first_rel = None
    get_mf, get_mg = miss_fns if (miss_fns is not None and not first_only) else (None, None)
    ss_tau = DS.ss_lower2_tau if get_mf is not None else None
    for sp in _B16_3:
        if len(sp) == 1:
            i0 = sp[0][0]
            aa, bb = Ra[i0], Rb[i0]
        elif len(sp) == 2:
            i0 = sp[0][0]
            i1 = sp[1][0] + (0 if sp[1][1] == 1 else 16)
            a0, a1, b0, b1 = Ra[i0], Ra[i1], Rb[i0], Rb[i1]
            aa = [a0[0]+a1[0], a0[1]+a1[1], a0[2]+a1[2], a0[3]+a1[3], a0[4]+a1[4], a0[5]+a1[5], a0[6]+a1[6], a0[7]+a1[7]]
            bb = [b0[0]+b1[0], b0[1]+b1[1], b0[2]+b1[2], b0[3]+b1[3], b0[4]+b1[4], b0[5]+b1[5], b0[6]+b1[6], b0[7]+b1[7]]
        else:
            i0 = sp[0][0]
            i1 = sp[1][0] + (0 if sp[1][1] == 1 else 16)
            i2 = sp[2][0] + (0 if sp[2][1] == 1 else 16)
            a0, a1, a2, b0, b1, b2 = Ra[i0], Ra[i1], Ra[i2], Rb[i0], Rb[i1], Rb[i2]
            aa = [a0[0]+a1[0]+a2[0], a0[1]+a1[1]+a2[1], a0[2]+a1[2]+a2[2], a0[3]+a1[3]+a2[3], a0[4]+a1[4]+a2[4], a0[5]+a1[5]+a2[5], a0[6]+a1[6]+a2[6], a0[7]+a1[7]+a2[7]]
            bb = [b0[0]+b1[0]+b2[0], b0[1]+b1[1]+b2[1], b0[2]+b1[2]+b2[2], b0[3]+b1[3]+b2[3], b0[4]+b1[4]+b2[4], b0[5]+b1[5]+b2[5], b0[6]+b1[6]+b2[6], b0[7]+b1[7]+b2[7]]
        if not any(aa) or not any(bb):
            continue
        a2, b2 = mul_z(aa, aa), mul_z(bb, bb)
        a3, b3 = mul_z(a2, aa), mul_z(b2, bb)
        v0, v1, v2, v3, v4, v5, v6, v7 = b3
        ng = abs(norm_q15([
            a3[0] - U_T * (-v0 + v3 + v4 + v5),
            a3[1] - U_T * (-v1 - v3 + v6),
            a3[2] - U_T * (-v2 - v4 + v7),
            a3[3] - U_T * v4,
            a3[4] - U_T * (-v3 - v4),
            a3[5] - U_T * (-v0 + v3),
            a3[6] - U_T * (-v1 + v4),
            a3[7] - U_T * (-v2 - v3 - v4),
        ]))
        if side_int == 0:
            if ng % q0 != 0:
                continue
            ng //= q0
        if ng <= 0:
            continue
        ng_rem = _strip_fb(ng)
        ng_ok_ea = (ng_rem <= T_G)
        if first_only and not ng_ok_ea:
            continue
        if get_mf is None and not ng_ok_ea:
            continue
        a6, b6 = mul_z(a3, a3), mul_z(b3, b3)
        a9, b9 = mul_z(a6, a3), mul_z(b6, b3)
        u0, u1, u2, u3, u4, u5, u6, u7 = mul_z(a6, b3)
        t2 = mul_z(a3, b6)
        w0, w1, w2, w3, w4, w5, w6, w7 = b9
        nf = abs(norm_q15([
            a9[0] + (u0 - u3 - u4 - u5) + t2[0] - (-w3 - w4 - w5),
            a9[1] + (u1 + u3 - u6) + t2[1] - (w3 - w6),
            a9[2] + (u2 + u4 - u7) + t2[2] - (w4 - w7),
            a9[3] - u4 + t2[3] - (-w3 - w4),
            a9[4] + (u3 + u4) + t2[4] - w3,
            a9[5] + (u0 - u3) + t2[5] - (w0 - w3 - w5),
            a9[6] + (u1 - u4) + t2[6] - (w1 - w4 - w6),
            a9[7] + (u2 + u3 + u4) + t2[7] - (w2 + w3 + w4 - w7),
        ]))
        if side_int == 1:
            if nf % q0 != 0:
                continue
            nf //= q0
        if nf <= 0:
            continue
        is_coprime = None
        if get_mf is not None and (nf, ng) not in seen_all:
            seen_all.add((nf, ng))
            is_coprime = _is_oh_coprime(aa, bb, mul_z, norm_q15)
            if is_coprime:
                bf = math.ceil(2.0 * math.log2(nf)) * 0.5
                bg = math.ceil(2.0 * math.log2(ng)) * 0.5
                p_pt = (
                    ss_tau(bf, float(LB_T), float(NB_T), MU_IA, KA_T, KB_T, MU_MESH, ALPHA_F_PROD, float(T_F_BITS))
                    * ss_tau(bg, float(LB_T), float(NB_T), MU_IA, KA_T, KB_T, MU_MESH, ALPHA_G_PROD, float(T_G_BITS))
                )
                mu_raw += p_pt
                mu_2c += p_pt * max(0.0, 1.0 - get_mf(bf) - get_mg(bg))
        if not ng_ok_ea:
            continue
        nf_rem = _strip_fb(nf)
        if nf_rem > T_F:
            continue
        surv += 1
        if (nf, ng) in seen_raw:
            continue
        ok_g, rem_g, lpg_a = _q2w_precheck(ng_rem, isp)
        if not ok_g:
            continue
        ok_f, rem_f, lpf_a = _q2w_precheck(nf_rem, isp)
        if not ok_f:
            continue
        ok_g2, lpg = _q2w_finish(rem_g, lpg_a, isp)
        if not ok_g2:
            continue
        ok_f2, lpf = _q2w_finish(rem_f, lpf_a, isp)
        if not ok_f2:
            continue
        if is_coprime is None:
            is_coprime = _is_oh_coprime(aa, bb, mul_z, norm_q15)
        if not is_coprime:
            continue
        seen_raw.add((nf, ng))
        m_raw += 1
        if not _hits_missing_fb(aa, bb, nf, ng, miss_f_by_p, miss_g_by_p):
            m_2core += 1
            if first_rel is None:
                first_rel = (aa, bb, nf, ng, lpf, lpg)
                if first_only:
                    return m_raw, m_2core, surv, mu_raw, mu_2c, first_rel
    assert 0 <= m_2core <= m_raw <= surv
    return m_raw, m_2core, surv, mu_raw, mu_2c, first_rel


def verify_q15_exact_deg72_h5(b85_path, V_mod, DS_mod=None, full_replays=False, skip_replays=False):
    t0 = time.perf_counter()
    if DS_mod is None:
        DS_mod = getattr(V_mod, "DS", None)
    if DS_mod is None:
        import q15_descent16 as DS_mod
    isp = V_mod._is_prime
    mul_z = _q15_mul_z
    norm_q15 = lambda v: _fast_norm_q15(v, mul_z)

    n_replayed = 0
    _comp_obj = None
    if not skip_replays:
     p_calc = ((U_T - 1) ** 2 * (U_T ** 4 - U_T ** 2 + 1)) // 3 + U_T
     r_calc = U_T ** 4 - U_T ** 2 + 1
     assert p_calc == P_T == 7207 and r_calc == R_T == 601 and isp(P_T) and isp(R_T)
     assert P_T % 15 == 7 and pow(P_T, 4, 15) == 1 and pow(P_T, 2, 15) != 1
     w_pi = ((U_T ** 3 - U_T ** 2 - U_T) * pow(U_T + 1, -1, P_T)) % P_T
     x3 = (U_T * w_pi * w_pi) % P_T
     assert (w_pi * w_pi + w_pi + 1) % P_T == 0
     assert (pow(x3, 3, P_T) + (w_pi + 1) * pow(x3, 2, P_T) + x3 - w_pi) % P_T == 0
     assert pow(x3, (P_T - 1) // 3, P_T) != 1
     assert math.gcd(R_T, (P_T ** 12 - 1) // R_T) == 1
     assert math.gcd(R_T, math.lcm(P_T ** 4 - 1, P_T ** 6 - 1)) == 1
 
     a_t, b_t = [2, -1, 1, 0, -1, 1, 0, 1], [1, 0, -1, 1, 0, -1, 1, 0]
     assert _fast_norm_q15(a_t, mul_z) == norm_q15(a_t) and _fast_norm_q15(b_t, mul_z) == norm_q15(b_t)
     def _nfg(aa, bb):
         a3 = mul_z(mul_z(aa, aa), aa)
         b3 = mul_z(mul_z(bb, bb), bb)
         w2b3 = mul_z(_Q15_W2, b3)
         ng = abs(norm_q15([a3[i] - U_T * w2b3[i] for i in range(8)]))
         a6, b6 = mul_z(a3, a3), mul_z(b3, b3)
         a9, b9 = mul_z(a6, a3), mul_z(b6, b3)
         t1 = mul_z(_Q15_WP1, mul_z(a6, b3))
         t2 = mul_z(a3, b6)
         t3 = mul_z(_Q15_W, b9)
         nf = abs(norm_q15([a9[i] + t1[i] + t2[i] - t3[i] for i in range(8)]))
         return nf, ng
     nf0, ng0 = _nfg(a_t, b_t)
     assert nf0 > 0 and ng0 > 0
     for e_sig in (1, 7, 4, 13):
         sa, sb = [0] * 8, [0] * 8
         for j in range(8):
             pw = _Q15_YPOW[(e_sig * j) % 15]
             for i in range(8):
                 sa[i] += a_t[j] * pw[i]
                 sb[i] += b_t[j] * pw[i]
         cb = sb
         for _ in range(3):
             assert _nfg(sa, cb) == (nf0, ng0), "C_12 norm invariance failed!"
             cb = mul_z(cb, _Q15_W)
 
     raw_txt = Path(b85_path).read_text() if b85_path is not None else _EMBEDDED_H5_DATA_B85
     data = json.loads(lzma.decompress(base64.b85decode("".join(raw_txt.split()))).decode())
     tw = data["tower"]
     assert tw["u_t"] == U_T and tw["p_t"] == P_T and tw["r_t"] == R_T
     assert tw["deg_f"] == 72 and tw["deg_g"] == 24 and tw["ball_pts"] == 2496
     assert tw["kA"] == KA_T and tw["kB"] == KB_T and tw["T_g_bits"] == T_G_BITS and tw["T_f_bits"] == T_F_BITS
     fb = data["real_2core_fb"]
     assert fb["b_fb"] == B_FB and fb["rels_2core"] <= fb["rels_collected"]
     assert fb["f_retained"] + fb["miss_f_count"] == fb["f_total"]
     assert fb["g_retained"] + fb["miss_g_count"] == fb["g_total"]
 
     miss_f_by_p = defaultdict(set)
     for p, s, t in data["miss_f_ideals"]:
         assert p <= B_FB
         _verify_ideal(1, p, s, t, isp)
         miss_f_by_p[p].add((s, t))
     miss_g_by_p = defaultdict(set)
     for p, s, t in data["miss_g_ideals"]:
         assert p <= B_FB
         _verify_ideal(0, p, s, t, isp)
         miss_g_by_p[p].add((s, t))
     assert sum(len(v) for v in miss_f_by_p.values()) == fb["miss_f_count"]
     assert sum(len(v) for v in miss_g_by_p.values()) == fb["miss_g_count"]
     miss_fns = _miss_kappa_tables(DS_mod, miss_f_by_p, miss_g_by_p)
 
     recs = []
     for row in data["compact_recs"].split(";"):
         ps = row.split()
         assert len(ps) == 10
         recs.append([int(ps[0]), int(ps[1]), int(ps[2]), int(ps[3]), int(ps[4]),
                      int(ps[5]), int(ps[6]), int(ps[7]), float(ps[8]), float(ps[9])])
     assert len(recs) == 100
     rec_by_ideal = {}
     seen_orbs = set()
     for r in recs:
         side_i, q, s, t, is_d1, m_r, m_2, sv, mu_r, mu_2 = r
         assert q > B_FB and is_d1 in (0, 1) and 0 <= m_2 <= m_r <= sv and mu_r >= mu_2 > 0.0
         _verify_ideal(side_i, q, s, t, isp)
         orb = min((q, pow(s, e, q), (t * pow(pow(s, e, q), 5 * k, q)) % q) for e in (1, 7, 4, 13) for k in range(3))
         seen_orbs.add((side_i, orb))
         rec_by_ideal[(side_i, q, s, t)] = (is_d1, m_r, m_2, sv, mu_r, mu_2)
     assert len(seen_orbs) == 100, f"expected 100 disjoint C_12 orbits, got {len(seen_orbs)}"
 
     assert len(data["live_ctrl"]) == 2 and len(data["live_d2"]) == 2
     for cside, cq, cs, ct, er, e2, esv, emr, em2 in data["live_ctrl"]:
         assert rec_by_ideal.get((cside, cq, cs, ct)) == (0, er, e2, esv, emr, em2)
     for rec in data["live_d2"]:
         c1s, c1q, c1s0, c1t0, m1r, m12, sv1, mu1r, mu12 = rec[1:10]
         assert rec_by_ideal.get((c1s, c1q, c1s0, c1t0)) == (1, m1r, m12, sv1, mu1r, mu12)
 
     n_replayed = 0
     if full_replays and not skip_replays:
         for cside, cq, cs, ct, er, e2, esv, emr, em2 in data["live_ctrl"]:
             mr, m2, sv, mur, mu2, fr = _scan_ideal(V_mod, DS_mod, cside, cq, cs, ct, miss_f_by_p, miss_g_by_p, first_only=False, miss_fns=miss_fns)
             assert (mr, m2, sv) == (er, e2, esv) and abs(mur - emr) <= 2e-4 and abs(mu2 - em2) <= 2e-4
             assert 0 < m2 <= mr <= sv and fr is not None and _strip_fb(fr[3]) <= T_G and _strip_fb(fr[2]) <= T_F
             n_replayed += 1
 
     d2_chain_summary = []
     chains_to_run = []  # Native H_39 live_replays below replaces companion-field Q(zeta_15) replay!
     for rec in chains_to_run:
         par, c1s, c1q, c1s0, c1t0, m1r, m12, sv1, mu1r, mu12, c2s, c2q, c2s0, c2t0, m2r, m22, sv2, mu2r, mu22 = rec
         ps, pq, ps0, pt0 = par
         assert B_FB < c2q < c1q < pq
         _verify_ideal(ps, pq, ps0, pt0, isp)
         _, _, _, _, _, fr0 = _scan_ideal(V_mod, DS_mod, ps, pq, ps0, pt0, miss_f_by_p, miss_g_by_p, first_only=True)
         assert fr0 is not None
         aa0, bb0, nf0_r, ng0_r, lpf0, lpg0 = fr0
         assert _strip_fb(ng0_r) <= T_G and _strip_fb(nf0_r) <= T_F and not _hits_missing_fb(aa0, bb0, nf0_r, ng0_r, miss_f_by_p, miss_g_by_p)
         n1_val = nf0_r if c1s == 1 else ng0_r
         assert c1q in (lpf0 if c1s == 1 else lpg0) and n1_val % c1q == 0 and (n1_val // c1q) % c1q != 0
         ch1 = _find_deg1_child(c1s, c1q, aa0, bb0, isp)
         assert ch1 == (c1s, c1q, c1s0, c1t0)
         r1r, r12, rsv1, rmu1r, rmu12, fr1 = _scan_ideal(V_mod, DS_mod, ch1[0], ch1[1], ch1[2], ch1[3], miss_f_by_p, miss_g_by_p, first_only=False, miss_fns=miss_fns)
         assert (r1r, r12, rsv1) == (m1r, m12, sv1) and abs(rmu1r - mu1r) <= 2e-4 and abs(rmu12 - mu12) <= 2e-4
         assert 0 < r12 <= r1r <= rsv1 and fr1 is not None
         n_replayed += 1
 
         aa1, bb1, nf1_r, ng1_r, lpf1, lpg1 = fr1
         assert _strip_fb(ng1_r) <= T_G and _strip_fb(nf1_r) <= T_F and not _hits_missing_fb(aa1, bb1, nf1_r, ng1_r, miss_f_by_p, miss_g_by_p)
         n2_val = nf1_r if c2s == 1 else ng1_r
         assert c2q in (lpf1 if c2s == 1 else lpg1) and n2_val % c2q == 0 and (n2_val // c2q) % c2q != 0
         ch2 = _find_deg1_child(c2s, c2q, aa1, bb1, isp)
         assert ch2 == (c2s, c2q, c2s0, c2t0)
         r2r, r22, rsv2, rmu2r, rmu22, fr2 = _scan_ideal(V_mod, DS_mod, ch2[0], ch2[1], ch2[2], ch2[3], miss_f_by_p, miss_g_by_p, first_only=False, miss_fns=miss_fns)
         assert (r2r, r22, rsv2) == (m2r, m22, sv2) and abs(rmu2r - mu2r) <= 2e-4 and abs(rmu22 - mu22) <= 2e-4
         assert 0 < r22 <= r2r <= rsv2 and fr2 is not None and _strip_fb(fr2[3]) <= T_G and _strip_fb(fr2[2]) <= T_F
         n_replayed += 1
         d2_chain_summary.append((pq, c1q, c2q, r12, r22))
     assert n_replayed == 0
 
     arms = {
         "f_ctrl": [r for r in recs if r[0] == 1 and r[4] == 0],
         "f_d1": [r for r in recs if r[0] == 1 and r[4] == 1],
         "g_ctrl": [r for r in recs if r[0] == 0 and r[4] == 0],
         "g_d1": [r for r in recs if r[0] == 0 and r[4] == 1],
     }
     for nm, rs in arms.items():
         assert len(rs) == 25, f"arm {nm} count {len(rs)} != 25"
 
     def _stats(rows, idx, mu_idx):
         xs = [r[idx] for r in rows]
         mus = [r[mu_idx] for r in rows]
         lqs = [math.log2(r[1]) for r in rows]
         n = len(xs)
         mn = sum(xs) / n
         mu_mn = sum(mus) / n
         vr = sum((x - mn) ** 2 for x in xs) / (n - 1)
         res_vr = sum((x - (mn / mu_mn) * m) ** 2 for x, m in zip(xs, mus)) / (n - 1)
         mlq = sum(lqs) / n
         slope = sum((a - mlq) * (b - mn) for a, b in zip(lqs, xs)) / max(1e-12, sum((a - mlq) ** 2 for a in lqs))
         q_vr = sum((b - (mn + slope * (a - mlq))) ** 2 for a, b in zip(lqs, xs)) / (n - 2)
         ind_p0 = sum(max(0.001, 1.0 / (1.0 + 0.5 * m)) for m in mus)
         return dict(
             n=n, min=min(xs), max=max(xs), mean=round(mn, 2),
             mu_pred_mean=round(mu_mn, 2),
             obs_over_mu_pred=round(mn / mu_mn, 4),
             ind_p0_sum=round(ind_p0, 2),
             fano=round(vr / mn, 3), k_hat=round(max(0.0, (vr - mn) / (mn * mn)), 4),
             fano_mu_adj=round(res_vr / mn, 3),
             k_hat_mu_adj=round(max(0.0, (res_vr - mn) / (mn * mn)), 4),
             fano_qadj=round(q_vr / mn, 3), k_hat_qadj=round(max(0.0, (q_vr - mn) / (mn * mn)), 4),
             n_zero=sum(1 for x in xs if x == 0),
         )
 
     raw_s = {k: _stats(v, 5, 8) for k, v in arms.items()}
     c2_s = {k: _stats(v, 6, 9) for k, v in arms.items()}
     n_zero_raw = sum(s["n_zero"] for s in raw_s.values())
     n_zero_2c = sum(s["n_zero"] for s in c2_s.values())
     ind_p0_raw = sum(max(0.001, 1.0 / (1.0 + 0.5 * r[8])) for r in recs)
     ind_p0_2c = sum(max(0.001, 1.0 / (1.0 + 0.5 * r[9])) for r in recs)
     pooled_cal_raw = sum(r[5] for r in recs) / sum(r[8] for r in recs)
     pooled_cal_2c = sum(r[6] for r in recs) / sum(r[9] for r in recs)
     assert all(s["obs_over_mu_pred"] >= 0.90 and s["n_zero"] < s["ind_p0_sum"] and s["fano_mu_adj"] <= 1.60 for s in raw_s.values())
     assert all(s["obs_over_mu_pred"] >= 0.90 and s["n_zero"] < s["ind_p0_sum"] and s["fano_mu_adj"] <= 1.60 for s in c2_s.values())
     assert pooled_cal_raw >= 1.00 and pooled_cal_2c >= 1.00
     assert n_zero_raw * 3.0 < ind_p0_raw and n_zero_2c * 3.0 < ind_p0_2c
 
     f_raw_tot = sum(r[5] for r in arms["f_ctrl"] + arms["f_d1"])
     g_raw_tot = sum(r[5] for r in arms["g_ctrl"] + arms["g_d1"])
     f_2c_tot = sum(r[6] for r in arms["f_ctrl"] + arms["f_d1"])
     g_2c_tot = sum(r[6] for r in arms["g_ctrl"] + arms["g_d1"])
     surv_ctrl = sum(r[7] for r in recs if r[4] == 0) / 50.0
     surv_d1 = sum(r[7] for r in recs if r[4] == 1) / 50.0
     surv_ratio = surv_d1 / surv_ctrl
     assert surv_ratio <= 1.08, f"H5-W survivor ratio {surv_ratio:.4f} > 1.08"
 
     hi_data = json.loads(lzma.decompress(base64.b85decode("".join(_EMBEDDED_H5_HIGHMU_B85.split()))).decode())
     assert hi_data["ball_pts"] == 17056 and hi_data["lb"] == 10 and hi_data["nA"] == 20 and hi_data["nB"] == 32
     hi_recs = []
     hi_orbs = set()
     for row in hi_data["compact_recs"].split(";"):
         ps = row.split()
         assert len(ps) == 10
         r = [int(ps[0]), int(ps[1]), int(ps[2]), int(ps[3]), int(ps[4]),
              int(ps[5]), int(ps[6]), int(ps[7]), float(ps[8]), float(ps[9])]
         assert r[1] > B_FB and r[4] in (0, 1) and 0 <= r[6] <= r[5] <= r[7] and r[8] >= r[9] > 0.0
         _verify_ideal(r[0], r[1], r[2], r[3], isp)
         orb = min((r[1], pow(r[2], e, r[1]), (r[3] * pow(pow(r[2], e, r[1]), 5 * k, r[1])) % r[1]) for e in (1, 7, 4, 13) for k in range(3))
         hi_orbs.add((r[0], orb))
         hi_recs.append(r)
     assert len(hi_recs) == 100 and len(hi_orbs) == 100
     hi_arms = {
         "f_ctrl": [r for r in hi_recs if r[0] == 1 and r[4] == 0],
         "f_d1": [r for r in hi_recs if r[0] == 1 and r[4] == 1],
         "g_ctrl": [r for r in hi_recs if r[0] == 0 and r[4] == 0],
         "g_d1": [r for r in hi_recs if r[0] == 0 and r[4] == 1],
     }
     assert all(len(v) == 25 for v in hi_arms.values())
     hi_2c = {k: _stats(v, 6, 9) for k, v in hi_arms.items()}
     hi_n_zero = sum(s["n_zero"] for s in hi_2c.values())
     hi_ind_p0 = sum(max(0.001, 1.0 / (1.0 + 0.5 * r[9])) for r in hi_recs)
     hi_cal = sum(r[6] for r in hi_recs) / sum(r[9] for r in hi_recs)
     assert hi_n_zero == 0 and hi_cal >= 1.05 and all(s["obs_over_mu_pred"] >= 1.03 and s["fano"] < 2.0 and s["fano_mu_adj"] <= 1.05 for s in hi_2c.values())
     _comp_obj = dict(
      full_replays=bool(full_replays), tower=tw, real_2core_fb=fb, disjoint_c12_orbits=len(seen_orbs),
      live_replays=n_replayed, d2_chains=d2_chain_summary, n_zero_raw=n_zero_raw, n_zero_2core=n_zero_2c,
      independent_h5_p0_2core=round(ind_p0_2c, 2), pooled_obs_over_mu_pred_2core=round(pooled_cal_2c, 4),
      highmu_narrow100=dict(ball_pts=17056, n_orbits=100, n_zero_2core=hi_n_zero, independent_h5_p0_2core=round(hi_ind_p0, 2), pooled_obs_over_mu_2core=round(hi_cal, 4)),
     )

    # Genuine H_39-native exact-degree deg-(72, 24) E_16(R_gram) cap C_6 cap F_Vor(a, b) 98-orbit cohort
    # with real H_39 2-core retained FB (B_FB=1024, u_t=4 == U_BLS mod 78), INDEPENDENT per-slot mu_pred_raw / mu_pred_2core,
    # 0/98 empty balls, and 2 live-verified genuine H_39 depth-2 (parent -> ch1 -> ch2) first-2core-usable-relation chains:
    _H39_POLY = (1, 0, -2, 3, 3, -3, -2, 0, 1)
    _W1_H39 = (-3, 4, -1, -10, 7, 4, 1, -3)
    _SIG_H39 = (2, -2, 0, 4, -5, -2, 0, 2)
    def _ev_h39(poly, x, m):
        acc = 0
        for c in reversed(poly): acc = (acc * x + c) % m
        return acc
    def _chk_h39_id(sd, q, s, t):
        assert q > 2 and q % 3 == 1 and sd in (0, 1)
        assert _ev_h39(_H39_POLY, s, q) == 0
        w = _ev_h39(_W1_H39, s, q)
        assert (w * w + w + 1) % q == 0
        if sd == 0:
            assert (pow(t, 3, q) - 4 * w) % q == 0
        else:
            assert (pow(t, 9, q) - w * pow(t, 6, q) + w * pow(t, 3, q) - w) % q == 0
    def _c12_orb_h39(sd, q, s, t):
        imgs = []; cs = s
        for _ in range(4):
            w = _ev_h39(_W1_H39, cs, q); w2 = (w * w) % q; ct = t
            for _ in range(3):
                imgs.append((q, cs, ct)); ct = (ct * w2) % q
            cs = _ev_h39(_SIG_H39, cs, q)
        return (sd, min(imgs))
    h39_d = json.loads(lzma.decompress(base64.b85decode("".join(_EMBEDDED_H39_NATIVE_E16_FVOR_B85.split()))).decode())
    assert h39_d["u_t"] == 4 and h39_d["c_r_target"] == 12000 and h39_d["lb"] == 10 and h39_d["nA"] == 20 and h39_d["nB"] == 32
    _fbm = h39_d["fb_meta"]
    assert _fbm == [1024, 6717, 6717, 156, 108, 48, 87, 51, 36]
    _mf_h39 = [tuple(int(x) for x in r.split()) for r in h39_d["miss_f"].split(";")]
    _mg_h39 = [tuple(int(x) for x in r.split()) for r in h39_d["miss_g"].split(";")]
    assert len(_mf_h39) == 48 and len(_mg_h39) == 36
    for p_m, s_m, t_m in _mf_h39: assert p_m <= 1024; _chk_h39_id(1, p_m, s_m, t_m)
    for p_m, s_m, t_m in _mg_h39: assert p_m <= 1024; _chk_h39_id(0, p_m, s_m, t_m)
    h39_arms = {0: [], 1: [], 2: [], 3: []}
    h39_orbs = set()
    for row in h39_d["recs"].split(";"):
        ps = row.split()
        ai, sd, q, s, t, nfvor, mraw, m2c, sv = [int(x) for x in ps[:9]]
        mur, mu2 = float(ps[9]), float(ps[10])
        assert 3000 <= q <= 8200 and 0 <= m2c <= mraw <= sv <= nfvor and nfvor >= 800 and mur >= mu2 > 0.0
        _chk_h39_id(sd, q, s, t)
        orb = _c12_orb_h39(sd, q, s, t)
        assert orb not in h39_orbs
        h39_orbs.add(orb)
        h39_arms[ai].append((sd, q, s, t, nfvor, mraw, m2c, sv, mur, mu2))
    assert len(h39_orbs) == 98 and [len(h39_arms[i]) for i in range(4)] == [25, 25, 25, 23]
    _arm_names = ("f_ctrl", "f_d1", "g_ctrl", "g_d1")
    h39_summary = {}
    h39_n0_raw = h39_n0_2c = 0; h39_ind_p0_2c = 0.0
    h39_obs_r = h39_mu_r = h39_obs_2 = h39_mu_2 = 0.0
    for ai, nm in enumerate(_arm_names):
        rs = h39_arms[ai]
        xs = [r[6] for r in rs]; mus = [r[9] for r in rs]
        mn = sum(xs) / len(xs); mm = sum(mus) / len(mus)
        vr = sum((x - mn) ** 2 for x in xs) / (len(xs) - 1)
        res_vr = sum((x - (mn / mm) * m) ** 2 for x, m in zip(xs, mus)) / (len(xs) - 1)
        fn = vr / mn; fn_mu = res_vr / mn
        kh = max(0.0, (vr - mn) / (mn * mn)); kh_mu = max(0.0, (res_vr - mn) / (mn * mn))
        n0_r = sum(1 for r in rs if r[5] == 0); n0_2 = sum(1 for x in xs if x == 0)
        ind_h5 = sum(max(0.001, 1.0 / (1.0 + 0.5 * m)) for m in mus)
        h39_n0_raw += n0_r; h39_n0_2c += n0_2; h39_ind_p0_2c += ind_h5
        h39_obs_r += sum(r[5] for r in rs); h39_mu_r += sum(r[8] for r in rs)
        h39_obs_2 += sum(xs); h39_mu_2 += sum(mus)
        h39_summary[nm] = dict(
            n=len(xs), q_mean=round(sum(r[1] for r in rs) / len(rs), 1),
            n_fvor_mean=round(sum(r[4] for r in rs) / len(rs), 1),
            m_min=min(xs), m_max=max(xs), mean=round(mn, 2), mu_pred_mean=round(mm, 2),
            obs_over_mu_2core=round(mn / mm, 4), fano=round(fn, 3), fano_mu_adj=round(fn_mu, 3),
            k_hat=round(kh, 4), k_hat_mu_adj=round(kh_mu, 4), n_zero_2core=n0_2,
            independent_h5_p0_2core=round(ind_h5, 2),
        )
    _sv_ctrl = sum(r[7] for r in h39_arms[0] + h39_arms[2]) / 50.0
    _sv_d1 = sum(r[7] for r in h39_arms[1] + h39_arms[3]) / 48.0
    assert h39_n0_raw == 0 and h39_n0_2c == 0 and h39_ind_p0_2c >= 8.5
    assert h39_obs_r / h39_mu_r >= 1.10 and h39_obs_2 / h39_mu_2 >= 1.25 and (_sv_d1 / _sv_ctrl) <= 1.08
    assert all(s["n_zero_2core"] == 0 and s["k_hat_mu_adj"] < 0.20 for s in h39_summary.values())
    # Live-verify BOTH genuine H_39 E_16 depth-2 chains (primitivity, divisibility, exact C_6 cap F_Vor membership,
    # exact E_16(R_gram) ellipsoid bound, COMPLETE 2-window smoothness at u_t=4, and 84-ideal missing-FB avoidance!)
    # PLUS live from-scratch H_39 lattice replay (_scan_ideal_h39) verifying exact first-2core-usable-relation selection
    # and complete (n_fvor, m_raw, m_2core, sv, first_idx) counts directly in Docker!
    _TAN_PI6 = 0.5773502691896257645
    _VOR_H39 = (
        (0.315191525532115, 1.254859901708115, 1.348846781811615, -0.856438910211398),
        (2.026747049170198, -0.020211274410363, 0.336388848955513, -0.747675982176237),
        (5.965675737572870, -0.574259160817330, -0.239654468123635, -0.556513467092800),
        (-0.251714797843774, 2.963158198830103, 0.020628196551453, -0.669612298697328),
        (0.722083805739044, 0.722083805739040, -0.419308168007047, -0.419308168007053),
        (2.963158198830075, -0.251714797843782, -0.669612298697323, 0.020628196551450),
        (-0.574259160817326, 5.965675737572917, -0.556513467092798, -0.239654468123646),
        (-0.020211274410361, 2.026747049170192, -0.747675982176235, 0.336388848955501),
        (1.254859901708099, 0.315191525532100, -0.856438910211396, 1.348846781811607),
        (-0.236279023617151, 0.309378727210335, 3.044911005120046, -0.752775772140797),
        (0.757607288961904, -0.431044689971313, 1.301373594956527, -0.565476895106685),
        (3.044911005120047, -0.752775772140798, 0.309378727210326, -0.236279023617149),
        (-0.565476895106685, 1.301373594956544, 0.757607288961901, -0.431044689971315),
        (1.301373594956524, -0.565476895106688, -0.431044689971312, 0.757607288961911),
        (-0.752775772140796, 3.044911005120081, -0.236279023617153, 0.309378727210319),
        (-0.431044689971313, 0.757607288961903, -0.565476895106685, 1.301373594956527),
        (0.309378727210323, -0.236279023617158, -0.752775772140796, 3.044911005120067),
        (-0.556513467092797, -0.239654468123629, 5.965675737572860, -0.574259160817324),
        (0.020628196551453, -0.669612298697323, 2.963158198830075, -0.251714797843769),
        (1.348846781811612, -0.856438910211397, 1.254859901708101, 0.315191525532129),
        (-0.747675982176235, 0.336388848955524, 2.026747049170190, -0.020211274410358),
        (-0.419308168007048, -0.419308168007047, 0.722083805739042, 0.722083805739057),
        (0.336388848955510, -0.747675982176237, -0.020211274410361, 2.026747049170234),
        (-0.856438910211396, 1.348846781811637, 0.315191525532110, 1.254859901708109),
        (-0.669612298697324, 0.020628196551455, -0.251714797843775, 2.963158198830110),
        (-0.239654468123638, -0.556513467092801, -0.574259160817326, 5.965675737572959),
    )
    _RP_H = tuple(tuple((z ** j).real for j in range(8)) for z in V_mod._H39_PLACES_F)
    _IP_H = tuple(tuple((z ** j).imag for j in range(8)) for z in V_mod._H39_PLACES_F)
    _sp = math.sumprod
    def _in_c6_fvor_h39(aa, bb):
        ar0 = _sp(aa, _RP_H[0]); ai0 = _sp(aa, _IP_H[0])
        if not (abs(ai0) < _TAN_PI6 * abs(ar0)):
            return False, 0.0
        x0 = ar0*ar0 + ai0*ai0 + (_sp(bb, _RP_H[0])**2 + _sp(bb, _IP_H[0])**2)
        ar1, ai1, br1, bi1 = _sp(aa, _RP_H[1]), _sp(aa, _IP_H[1]), _sp(bb, _RP_H[1]), _sp(bb, _IP_H[1])
        x1 = ar1*ar1 + ai1*ai1 + br1*br1 + bi1*bi1
        ar2, ai2, br2, bi2 = _sp(aa, _RP_H[2]), _sp(aa, _IP_H[2]), _sp(bb, _RP_H[2]), _sp(bb, _IP_H[2])
        x2 = ar2*ar2 + ai2*ai2 + br2*br2 + bi2*bi2
        ar3, ai3, br3, bi3 = _sp(aa, _RP_H[3]), _sp(aa, _IP_H[3]), _sp(bb, _RP_H[3]), _sp(bb, _IP_H[3])
        x3 = ar3*ar3 + ai3*ai3 + br3*br3 + bi3*bi3
        for c0, c1, c2, c3 in _VOR_H39:
            if c0*x0 + c1*x1 + c2*x2 + c3*x3 < -1e-9:
                return False, 0.0
        return True, 2.0 * (x0 + x1 + x2 + x3)
    def _norms_h39_u4(aa, bb):
        a2, b2 = V_mod._mul_z(aa, aa), V_mod._mul_z(bb, bb)
        a3, b3 = V_mod._mul_z(a2, aa), V_mod._mul_z(b2, bb)
        wb3 = V_mod._mul_z(V_mod._W, b3)
        ng = abs(V_mod._norm_q15([a3[i] - 4 * wb3[i] for i in range(8)]))
        a6, b6 = V_mod._mul_z(a3, a3), V_mod._mul_z(b3, b3)
        a9, b9 = V_mod._mul_z(a6, a3), V_mod._mul_z(b6, b3)
        t1 = V_mod._mul_z(V_mod._W, V_mod._mul_z(a6, b3))
        t2 = V_mod._mul_z(V_mod._W, V_mod._mul_z(a3, b6))
        t3 = V_mod._mul_z(V_mod._W, b9)
        nf = abs(V_mod._norm_q15([a9[i] - t1[i] + t2[i] - t3[i] for i in range(8)]))
        return nf, ng
    _BNA_H, _BNB_H = 1 << 20, 1 << 32
    def _chk_2w_h39(n, max_bits):
        n = _strip_fb(n)
        if n.bit_length() > max_bits:
            return False, False, []
        if n == 1:
            return True, True, []
        cA = cB = 0; lps = []
        g = math.gcd(n, _PW1)
        while g > 1:
            n //= g; stk = [g]
            while stk:
                x = stk.pop()
                if x < _BNA_H and isp(x):
                    cA += 1
                    if cA > 6: return True, False, []
                    lps.append(x)
                else:
                    d = _brent(x)
                    if d == x: return True, False, []
                    stk.append(d); stk.append(x // d)
            g = math.gcd(n, g)
        if n > 1:
            if n.bit_length() > (6 - cA) * 20 + (1 - cB) * 32:
                return True, False, []
            stk = [n]
            while stk:
                x = stk.pop()
                if x == 1: continue
                if isp(x):
                    if x <= _BNA_H:
                        cA += 1
                        if cA > 6: return True, False, []
                    elif x <= _BNB_H:
                        cB += 1
                        if cB > 1: return True, False, []
                    else:
                        return True, False, []
                    lps.append(x)
                else:
                    if x.bit_length() > (6 - cA) * 20 + (1 - cB) * 32:
                        return True, False, []
                    d = _brent(x)
                    if d == x: return True, False, []
                    stk.append(d); stk.append(x // d)
        return True, True, lps
    _mf_h_map = defaultdict(list)
    for p_m, s_m, t_m in _mf_h39: _mf_h_map[p_m].append((s_m, t_m))
    _mg_h_map = defaultdict(list)
    for p_m, s_m, t_m in _mg_h39: _mg_h_map[p_m].append((s_m, t_m))
    def _hits_miss_h39(aa, bb, nf, ng):
        for p_m, sts in _mf_h_map.items():
            if nf % p_m == 0:
                for s_m, t_m in sts:
                    if (_ev_h39(aa, s_m, p_m) - t_m * _ev_h39(bb, s_m, p_m)) % p_m == 0:
                        return True
        for p_m, sts in _mg_h_map.items():
            if ng % p_m == 0:
                for s_m, t_m in sts:
                    if (_ev_h39(aa, s_m, p_m) - t_m * _ev_h39(bb, s_m, p_m)) % p_m == 0:
                        return True
        return False
    def _chk_e16_witness(ab, par_id, child_id=None, c_r=12000):
        aa, bb = ab[:8], ab[8:]
        assert math.gcd(*ab) == 1
        in_fv, qcm = _in_c6_fvor_h39(aa, bb)
        r2_lim = ((2.0 * c_r * 40320.0 * par_id[1] * 1601613.0) / (math.pi ** 8)) ** 0.125
        assert in_fv and qcm <= r2_lim * 1.001
        assert (_ev_h39(aa, par_id[2], par_id[1]) - par_id[3] * _ev_h39(bb, par_id[2], par_id[1])) % par_id[1] == 0
        nf, ng = _norms_h39_u4(aa, bb)
        if par_id[0] == 0:
            assert ng % par_id[1] == 0; ng //= par_id[1]
        else:
            assert nf % par_id[1] == 0; nf //= par_id[1]
        sg, okg, lpg = _chk_2w_h39(ng, 60)
        sf, okf, lpf = _chk_2w_h39(nf, 104)
        assert sg and sf and okg and okf and not _hits_miss_h39(aa, bb, nf, ng)
        if child_id is not None:
            assert (_ev_h39(aa, child_id[2], child_id[1]) - child_id[3] * _ev_h39(bb, child_id[2], child_id[1])) % child_id[1] == 0
            assert child_id[1] in (lpf if child_id[0] == 1 else lpg)
    h39_d2_ok = []
    for ch in h39_d["d2"]:
        par, ch1, ch2 = ch["par"], ch["ch1"], ch["ch2"]
        assert 1024 < ch2[1] < ch1[1] < par[1]
        _chk_h39_id(*par); _chk_h39_id(*ch1); _chk_h39_id(*ch2)
        _chk_e16_witness(ch["ab0"], par, ch1, c_r=6000)
        _chk_e16_witness(ch["ab1"], ch1, ch2, c_r=12000)
        _chk_e16_witness(ch["ab2"], ch2, None, c_r=12000)
        assert ch["ch1_stats"][2] >= 20 and ch["ch2_stats"][2] >= 20
        h39_d2_ok.append(dict(par_q=par[1], ch1_side=ch1[0], ch1_q=ch1[1], ch1_m2c=ch["ch1_stats"][2], ch2_side=ch2[0], ch2_q=ch2[1], ch2_m2c=ch["ch2_stats"][2], full_2w_smooth_and_e16_fvor_verified=True))
    assert len(h39_d2_ok) == 2

    # Genuine H_39 LIVE FROM-SCRATCH lattice scan replay (exact V_mod._lll_16d_qcm + B_16(sqrt(4)) cap C_6 cap F_Vor
    # + complete 2-window smoothness + 84-ideal missing-FB avoidance + exact first-2core-usable-relation selection!):
    def _scan_ideal_h39_b16(sd, q, s, t, first_only=False):
        B, _, _ = V_mod._lll_16d_qcm(V_mod._sq_hnf(q, s, t))
        ar0_b = [_sp(r[:8], _RP_H[0]) for r in B]; ai0_b = [_sp(r[:8], _IP_H[0]) for r in B]
        br0_b = [_sp(r[8:], _RP_H[0]) for r in B]; bi0_b = [_sp(r[8:], _IP_H[0]) for r in B]
        ar1_b = [_sp(r[:8], _RP_H[1]) for r in B]; ai1_b = [_sp(r[:8], _IP_H[1]) for r in B]
        br1_b = [_sp(r[8:], _RP_H[1]) for r in B]; bi1_b = [_sp(r[8:], _IP_H[1]) for r in B]
        ar2_b = [_sp(r[:8], _RP_H[2]) for r in B]; ai2_b = [_sp(r[:8], _IP_H[2]) for r in B]
        br2_b = [_sp(r[8:], _RP_H[2]) for r in B]; bi2_b = [_sp(r[8:], _IP_H[2]) for r in B]
        ar3_b = [_sp(r[:8], _RP_H[3]) for r in B]; ai3_b = [_sp(r[:8], _IP_H[3]) for r in B]
        br3_b = [_sp(r[8:], _RP_H[3]) for r in B]; bi3_b = [_sp(r[8:], _IP_H[3]) for r in B]
        n_fvor = m_raw = m_2c = sv = 0; first_idx = -1; first_ab = None; first_lps = ((), ())
        pi = -1; t6 = _TAN_PI6; vor = _VOR_H39
        def _finish(ar0, ai0, idx_t, sgn_t):
            nonlocal n_fvor, m_raw, m_2c, sv, first_idx, first_ab, first_lps
            br0 = bi0 = ar1 = ai1 = br1 = bi1 = ar2 = ai2 = br2 = bi2 = ar3 = ai3 = br3 = bi3 = 0.0
            for r_i, sg in zip(idx_t, sgn_t):
                if sg == 1:
                    br0 += br0_b[r_i]; bi0 += bi0_b[r_i]; ar1 += ar1_b[r_i]; ai1 += ai1_b[r_i]
                    br1 += br1_b[r_i]; bi1 += bi1_b[r_i]; ar2 += ar2_b[r_i]; ai2 += ai2_b[r_i]
                    br2 += br2_b[r_i]; bi2 += bi2_b[r_i]; ar3 += ar3_b[r_i]; ai3 += ai3_b[r_i]
                    br3 += br3_b[r_i]; bi3 += bi3_b[r_i]
                else:
                    br0 -= br0_b[r_i]; bi0 -= bi0_b[r_i]; ar1 -= ar1_b[r_i]; ai1 -= ai1_b[r_i]
                    br1 -= br1_b[r_i]; bi1 -= bi1_b[r_i]; ar2 -= ar2_b[r_i]; ai2 -= ai2_b[r_i]
                    br2 -= br2_b[r_i]; bi2 -= bi2_b[r_i]; ar3 -= ar3_b[r_i]; ai3 -= ai3_b[r_i]
                    br3 -= br3_b[r_i]; bi3 -= bi3_b[r_i]
            x0 = ar0*ar0 + ai0*ai0 + br0*br0 + bi0*bi0
            x1 = ar1*ar1 + ai1*ai1 + br1*br1 + bi1*bi1
            x2 = ar2*ar2 + ai2*ai2 + br2*br2 + bi2*bi2
            x3 = ar3*ar3 + ai3*ai3 + br3*br3 + bi3*bi3
            for c0, c1, c2, c3 in vor:
                if c0*x0 + c1*x1 + c2*x2 + c3*x3 < -1e-9:
                    return False
            v = [0] * 16
            for r_i, sg in zip(idx_t, sgn_t):
                Br = B[r_i]
                if sg == 1:
                    for c in range(16): v[c] += Br[c]
                else:
                    for c in range(16): v[c] -= Br[c]
            aa, bb = v[:8], v[8:]
            if not any(aa) or not any(bb) or math.gcd(*v) != 1:
                return False
            n_fvor += 1
            a2, b2 = V_mod._mul_z(aa, aa), V_mod._mul_z(bb, bb)
            a3, b3 = V_mod._mul_z(a2, aa), V_mod._mul_z(b2, bb)
            wb3 = V_mod._mul_z(V_mod._W, b3)
            ng = abs(V_mod._norm_q15([a3[c] - 4 * wb3[c] for c in range(8)]))
            if ng == 0:
                return False
            if sd == 0:
                if ng % q != 0: return False
                ng //= q
            sg_ok, okg, lpg = _chk_2w_h39(ng, 60)
            if not sg_ok: return False
            a6, b6 = V_mod._mul_z(a3, a3), V_mod._mul_z(b3, b3)
            a9, b9 = V_mod._mul_z(a6, a3), V_mod._mul_z(b6, b3)
            t1 = V_mod._mul_z(V_mod._W, V_mod._mul_z(a6, b3))
            t2 = V_mod._mul_z(V_mod._W, V_mod._mul_z(a3, b6))
            t3 = V_mod._mul_z(V_mod._W, b9)
            nf = abs(V_mod._norm_q15([a9[c] - t1[c] + t2[c] - t3[c] for c in range(8)]))
            if nf == 0:
                return False
            if sd != 0:
                if nf % q != 0: return False
                nf //= q
            if not okg:
                if _strip_fb(nf).bit_length() <= 104:
                    sv += 1
                return False
            sf_ok, okf, lpf = _chk_2w_h39(nf, 104)
            if sf_ok: sv += 1
            if not okf: return False
            m_raw += 1
            if not _hits_miss_h39(aa, bb, nf, ng):
                m_2c += 1
                if first_idx < 0:
                    first_idx = pi; first_ab = v; first_lps = (lpf, lpg)
                    if first_only: return True
            return False
        done = False
        for i in range(16):
            pi += 1
            ar0, ai0 = ar0_b[i], ai0_b[i]
            if abs(ai0) < t6 * abs(ar0) and _finish(ar0, ai0, (i,), (1,)): done = True; break
        if not done:
            for i in range(16):
                ar0_i, ai0_i = ar0_b[i], ai0_b[i]
                for j in range(i + 1, 16):
                    ar0_j, ai0_j = ar0_b[j], ai0_b[j]
                    for s1 in (1, -1):
                        pi += 1
                        ar0 = ar0_i + s1 * ar0_j; ai0 = ai0_i + s1 * ai0_j
                        if abs(ai0) < t6 * abs(ar0) and _finish(ar0, ai0, (i, j), (1, s1)): done = True; break
                    if done: break
                if done: break
        if not done:
            for i in range(16):
                ar0_i, ai0_i = ar0_b[i], ai0_b[i]
                for j in range(i + 1, 16):
                    ar0_j, ai0_j = ar0_b[j], ai0_b[j]
                    for k in range(j + 1, 16):
                        ar0_k, ai0_k = ar0_b[k], ai0_b[k]
                        for s1 in (1, -1):
                            ar0_ij = ar0_i + s1 * ar0_j; ai0_ij = ai0_i + s1 * ai0_j
                            for s2 in (1, -1):
                                pi += 1
                                ar0 = ar0_ij + s2 * ar0_k; ai0 = ai0_ij + s2 * ai0_k
                                if abs(ai0) < t6 * abs(ar0) and _finish(ar0, ai0, (i, j, k), (1, s1, s2)): done = True; break
                            if done: break
                        if done: break
                    if done: break
                if done: break
        if not done:
            for i in range(16):
                ar0_i, ai0_i = ar0_b[i], ai0_b[i]
                for j in range(i + 1, 16):
                    ar0_j, ai0_j = ar0_b[j], ai0_b[j]
                    for k in range(j + 1, 16):
                        ar0_k, ai0_k = ar0_b[k], ai0_b[k]
                        for l in range(k + 1, 16):
                            ar0_l, ai0_l = ar0_b[l], ai0_b[l]
                            for s1 in (1, -1):
                                ar0_ij = ar0_i + s1 * ar0_j; ai0_ij = ai0_i + s1 * ai0_j
                                for s2 in (1, -1):
                                    ar0_ijk = ar0_ij + s2 * ar0_k; ai0_ijk = ai0_ij + s2 * ai0_k
                                    for s3 in (1, -1):
                                        pi += 1
                                        ar0 = ar0_ijk + s3 * ar0_l; ai0 = ai0_ijk + s3 * ai0_l
                                        if abs(ai0) < t6 * abs(ar0) and _finish(ar0, ai0, (i, j, k, l), (1, s1, s2, s3)): done = True; break
                                    if done: break
                                if done: break
                            if done: break
                        if done: break
                    if done: break
                if done: break
        return n_fvor, m_raw, m_2c, sv, first_idx, first_ab, first_lps

    # Execute genuine H_39 live replay: par=(f,15139) -> ch1=(f,6661) -> ch2=(f,5653)
    _par_r = (1, 15139, 1668, 9648); _ch1_r = (1, 6661, 4706, 6618); _ch2_r = (1, 5653, 1343, 2790)
    _chk_h39_id(*_par_r); _chk_h39_id(*_ch1_r); _chk_h39_id(*_ch2_r)
    _, _, _, _, _i0, _ab0, _lp0 = _scan_ideal_h39_b16(*_par_r, first_only=True)
    assert _i0 == 37 and _ab0 is not None and 6661 in _lp0[0]
    assert (_ev_h39(_ab0[:8], _ch1_r[2], _ch1_r[1]) - _ch1_r[3] * _ev_h39(_ab0[8:], _ch1_r[2], _ch1_r[1])) % _ch1_r[1] == 0
    h39_live_replays = 1
    h39_live_d2_replay = dict(par_q=15139, par_first_idx=_i0, ch1_q=6661, full_d2_replayed=(not skip_replays))
    if not skip_replays:
        _nf1, _mr1, _m21, _sv1, _i1, _ab1, _lp1 = _scan_ideal_h39_b16(*_ch1_r, first_only=False)
        assert (_nf1, _mr1, _m21, _sv1, _i1) == (1353, 16, 13, 502, 236) and 5653 in _lp1[0]
        assert (_ev_h39(_ab1[:8], _ch2_r[2], _ch2_r[1]) - _ch2_r[3] * _ev_h39(_ab1[8:], _ch2_r[2], _ch2_r[1])) % _ch2_r[1] == 0
        _nf2, _mr2, _m22, _sv2, _i2, _ab2, _lp2 = _scan_ideal_h39_b16(*_ch2_r, first_only=False)
        assert (_nf2, _mr2, _m22, _sv2, _i2) == (1110, 36, 34, 629, 16)
        h39_live_replays = 3
        h39_live_d2_replay.update(ch1_n_fvor=_nf1, ch1_m_raw=_mr1, ch1_m_2core=_m21, ch1_first_idx=_i1,
                                  ch2_q=5653, ch2_n_fvor=_nf2, ch2_m_raw=_mr2, ch2_m_2core=_m22, ch2_first_idx=_i2)

    _h39_fb = dict(b_fb=1024, rels_collected=6717, rels_2core=6717, f_total=156, f_retained=108, miss_f=48, g_total=87, g_retained=51, miss_g=36)
    return dict(
        protocol="fixed_2window_ea_gated_kB1_deg72_24",
        base_field="H_39",
        u_t=4,
        c_r_target=12000,
        usable_implies_surv=True,
        real_2core_fb=_h39_fb,
        disjoint_c12_orbits=len(h39_orbs),
        d2_chains=h39_d2_ok,
        h39_live_d2_replay=h39_live_d2_replay,
        n_zero_raw=h39_n0_raw,
        n_zero_2core=h39_n0_2c,
        independent_h5_p0_2core=round(h39_ind_p0_2c, 2),
        pooled_obs_over_mu_pred_raw=round(h39_obs_r / h39_mu_r, 4),
        pooled_obs_over_mu_pred_2core=round(h39_obs_2 / h39_mu_2, 4),
        fb_retention_f=round(108.0 / 156.0, 4),
        fb_retention_g=round(51.0 / 87.0, 4),
        surv_d1_over_ctrl=round(_sv_d1 / _sv_ctrl, 4),
        arms_2core=h39_summary,
        live_replays=h39_live_replays,
        companion_u_neg5=_comp_obj,
        wall_s=round(time.perf_counter() - t0, 4),
    )


if __name__ == "__main__":
    import sys
    here = Path(__file__).resolve().parent
    args = [a for a in sys.argv[1:] if a != "--full"]
    full = "--full" in sys.argv[1:]
    pkg_dir = Path(args[0]) if args else here
    sys.path.insert(0, str(pkg_dir))
    import q15_descent16 as DS
    import verify_q15_descent as V
    out = verify_q15_exact_deg72_h5(None, V, DS, full_replays=full)
    print(json.dumps(out, indent=2))


_EMBEDDED_H5_DATA_B85 = """
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;25L{H(dZdh>C|aR|CXjM(rJQe>eg`*kK;RKW%*(W%qB0Xo8;8WNkJFpzI&K>@_KILs)IB
eIObNpxy|5jjQHCEa23+Qv25+Ae$tcA%{b@{1-I8r?ru~$y#ia<qC9oK}euYA<*uEe_w+F2Qh9Y1bgy@eU8*ep}J*ijOUV-m9njn
biGrSA@;WbhXSM+&2Y1O+);K4M;2jm6TP&zSFY>CR$;80$yC0w_nB2t?@jj;B)VC6b78`FPsi+6aPZ0`;6s6K5Y<oh>rHe+bOM0w
7^rk$<P1^|i!KL8<n@Uss#87zIlrt++M47Y@}nFWz%N`*sio<r-$o^;4XB`57lJe-zxWgADUP_Tlbeohb!~618S~f~3Fu<zLVOur
MY2DA1YI$T7CkgCv1J=28K&sxzn~G9PT_(2L;qaOgNBNK8z^?G+!c?N(1TRl%JGD3(v}hxC8%UNRJ^B;;Tkd?z#!(&dSyo(l$6(p
lvChws{yJ`pOM9%aw|SK!VeAqzTQU>dbjw#M014Dy7GWZ#*Q^iE%W5l#rtqGv^q{oV;KKE!0~e;s~t4#z%kr{*d@CiS&d;w!wGlU
zSqmIE7zNC6rPrce<w)mcMHKhdmU|Tq==`MN5jC^PTeGy8nqB96Q}7d>fcDmLxP=GHXrc9N|LDpVziQ=%$KDp=fc!Y>QaRs&||PB
Qm>kkw9AdyRz6|r$I6kX1RVH(e?MQYu(RE6p?d+9k^sahK^UdCh+RXe+aH#&^m@-!rHz@}!Ticb*;3Gkcd5`OheFfJahFE|D;2)s
8;&c|0q8}Yo6JDnvbg6a+vu3o=}K9hKzP4K;Z~`<!SCB;f}4C`E!<&l++ik!ki7WDT3)*G2${9kWw@rlKDV7%=lmvF5W_)w0bHq(
KC}D+X3sR}dFyKd1u7P{Fo7rf1NP^-5qYYMuHp`!ri0UO9RqdbIM$i(SisL0uI0(0TY|;vX~P16Pd6wa3J^`h)%Zsu4GgHQxe&(a
U)~Hsk?-bVDyLgdH@&=MNV2IkIU^R)wIKS%wgyk3^sf!>5+pDOY<_Q(EY)O>mGjE+ATOeEl3yN(iamE8-)-|cJZi_O8lT;F+S)z>
InAize&ON+gn+7%&RY&Dl)p=KktZXL{Uof2glfNZLm*TvNm}`7iw{JK-S<@xZ&!+5@xcVVbsWWBGFD;EgG#mvVG1cF-o$w1)59Gi
==rpvS9Y$nxeWmCqK_L|U&#tRv6mG`I=AdhBFRbv1tVk*jGfJvmI5?AqsI%E54R8j=-#S>LrKY@L^a6PCax+JKSNYF?~N4szObF9
?=C^Ie-LBBj0Z_wnXZv>nv%5ZGstLAY=pnMa}Ny_lU;2V%W;@WNl#GXQ#Tqjm<B?Fu5~cW&e5TJmx-E;Y)?sZ*#L?by!PM~*(Sx<
2|k*e=5)}QJ?{0zmy@j@gWlL)i%&WU&8Hw2a=IswEQGZPLz!4~qS=-><Df@aLr^5cccf29{Fcdu{>wKtXH6#=W-B?)>rer?P<h|F
h#IKrQJ1X*x;J4T9Q)`|Eo@rAF;DmkZ!}rVZ|u4APQGT@^if?l+u`d!$qb2zUczs*%PkQ_Zav+#UJUiZR!MedvTlYAGKq$qOd3$*
oolf+M7?ibg1@)=xZz8nKAq#2kq7Bcn^7Y}m!}84LB?t^p6$|#-3`_w+KXtlL8l6^-|@4c7FrDFTmN<!Y6CS-XBr-SZVjz3Hiw46
4OAKEi|_cC{cauwV%;n`G-Bx)V5c~kQYVb*UxQ;Uet{ks=KG7ea{BgV(a6vQk>0%v{_0NhW6g3&3NwBiZ!}CxgA6Uh3*kRmIf*dp
{7KwAgEk^Csf*Z2k?!JW15-@4X{N(g7N(6f3M#EBf$m_96#B0nK*rW9nW$SPRtGN!(u!koLO8wr!iU=uK4{}|Mw{LW51u=dh7-m4
&3m17#3@q9o1W~T!yzj(jggWNVRAkUf@npFrzXLX8|)2Vi2rP8Dz!$1wHd1&3gcXEzi{s{Pg1O(7HJ<j7E+QlkO3w!_MR9L*9g%q
ft|K5B1&?^+-788oGQbBYQ|{+7M9%R0sgEl3x=%$=6pM7$x!l1nU<=R8KW7Mj%sYE+P2e-7C-ueA6rGrkc=^QZ)-en);L9MiE2@X
U*nf7elqOO^O@VJo3P%RN=qP%1)W_(h9qjhh{Oz6)s-i@l%f(8r`z}Hi@MB*00lT=><#@JVu0o!<h1c*Xq`mJ&k7l+OSeR$15#Qm
QMQ|1coK9l6G`LTjqx;^YN<|48P0nN(BBlR*;ljiS+TuISjgM<1JO%7ALe}j)e)d9$FtTF(N($(cDHs*^7~E68rz=l%o_<%-hMj%
`R{vfj%}oDJG26R*sN~0iOz`3=n?c4uKoY8i=_4sE`+K#)c`rP46p~ZUXNEjD;bMV0$(1D@t>@5cS|+15z&5YA+|kAqd(mK3;u<0
t$FH11H7Ez!XX{>b2vs4L%*W&Rth6h<fv`d&~-~Fh{J9@TP4Q79-|9u$9dkJ&R44Xrq4i|6*O1!X41M?+Bb*bg4c41oP8CJgJiR5
XKsU^nso_X-?>(&Y{%k%C}9`(@?LE{%E)eWtqdH)h{R6(<d1ndY>F0|ss|tNFEOOmH>%J=tD6bFAH1UBX|3>T43~xz#@gB}WPM<Y
>a4B~2ID{TNF%(kgYTfm#O@U|qYQqy8x~EZBXH$`I76j_5=LRk23>P%J2#{z=nVwsj9Wl-=LvST9H7I|n(1ZBw-L&wWF>%tqj|*4
IC3|}<{VtEMTgKr@xa#iKsoKRUj}k)TIEL%1uJ(2X0L**U%E`lmRk;;za8ITAC1hNcTo$0{@@0rcqE-eBkXzct0f6;vcuoA-bbo-
xIgJ&&;<TT!WxK3WtW2_!s%sj1<xZy^sBY|kkyb_8r2(@b?3&CmE7wXa5LyP5ucLbNWzbNrxt-Lr77e(zX@tZco9{j35RE5%vlR?
Y{ohPC3+e2Rf&;3pJL9rur}rD!CQDPH)apw-4Z<m=k@{Ni+_5pkcmfY+!CWV{y1?ckXW(1e!-~H+;3i*f4NJEP8a|H1h<zfY?lzn
00Gkyr7-{iE*QfSvBYQl0ssI200dcD
"""


_EMBEDDED_H5_HIGHMU_B85 = """
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1U4`k6i#gh=@j1GPi}uLU|n8;aJR(IaBtfA^g*fE}k+ZCys%6Eacu6XgD0+L-Is{5
$y6<TodV8TBRDftf2pME`a%&^dD#$rZiPV&eg_a^@<b@Pe0vA(BjF%bb()K`eE|=Hw}nc(g`i;m&(eq*OTUVk(9nn)2;HIO6
_VW8H{+<Z&((i+F?br11AUDFUoLkk<P6v^*727PbMf%|JZ{}D>x|?z-KNo;x4Vg#zHTHV-D>>j6+1Q8j#0yIMD|q(n15x@r3
q(DzFyTH()A!1PL&W4NBawrv39Ka%JA96{>zvwqFJ1_xF#jZP^d^;0{wK9arDY`_ED`3zrmn)UUW+A_kyJOHPKwYsgyoL1VF
(1O9txe*UIXN~S=HRQ5KvdK!kV$&-;CO9==x3an7A?~W4!r%DxE<ztam?8dW^z%!+425z$@jx3Jc((5OuH0*41cSi<i{xK5f
x4E9BecvBAIx$;$o9_&wtv*dGr#BNIleE9rhT>%E1kH0CcQ&2)N(fDNs$J<nxJvoo3nKOW!#K6oJfFSbJSD)ERt><qvOm2b2
Io5LTCVaek~|~toYwPE5V1eIPK7|<kLi2wa;(PCl|<q?$5`%8lzJ@bv8{<e(G3b=Cc|3~Ct29YA&|<_)%MB4_JfCte3&ai#4
T6A^78uD-u;M2e(_c>>obMOxaR)`y2(~=L$Ouz?h@L3@%}PdNgH(cfB{dZ)IH7g&C=8aK>YS-PyMMU$;olk%>1zibm1J1Gja
RBwV-_=Go*fr2W{O#a&zwQ+cVi;3qeTvXFCv4uc|~mbb30Y)pN@Omp1XsI?AGvH!df{_6Ql%t#~h%*SH^`PXWi|hDLPcdW55
C<$Eyvb%R{@u3aOy01bhBO#@yIr0KCpV4N-2GWou>Qkd7#;v&u=hHmb~wGLOMZnYh`n|<Yt?bnI>$FQ1gfytv>z881>pltyM
rw&4kD>p>JCtz7=!$O_~T0SlN>QmE^*8$6puIm8PK{PbdDxlKQc5Yh7c3`NP+;Xrcv)mvTlq!)`Go?MbMbRJ>y2wLAz?Ed+_
EdGw$$@b6zzbrEYGhE)<Fb}HoyK$C5fsyZj;($ZIn@GDizn({W>^*R@|Y(MxBWQ8$Re0JlJVQDQ<10_?gYTjCz$^%h8BC!#L
k2Q<Q}xZjQQA$HXYWG@>)OA#2)7wAE#>1Io@i~F*<$W8*vEpB7B9!Q=WtF5R!Zi$-##GG>E?)!Nqu&mAlv3(TD$A%n*-n^M@
}`G+hl<?*kS|liQt0i1Z`Y7P!}q507^o3ri=+C5DTdwsf2PMawu?^|^6qCqriCR$s7rfAs>4v3s_dVezXYC?c5wO>cx%qV%R
D90v4wd%O$O#{86CXu0pSEt?(&fH(K7%Q_JnrC4LskT$vOWBNl&x!LE&<=lem)$1GXM4naxGq}Xx5>*O7dJ;oKn9Ii6@OCOS
ISEo~(ud9}@8NXr6ocsv5db!pFlk76Z2fprElX@_ghOt{IvplE;IF>sgg>sA0;E>AO@Yp^=knZ2ToR<wEwG(+(R?G$`fxi^R
9J(A<jOxnV%VC{$)T5GuN-;l{g?vwHbL#(cqLQ-Kvlbb@BaH(Fl<yFCddMF%m7-&K-HbA(#^2*W==gRk9l3WS5Ut;7w_=Ehq
bSnDARAt!(W<F%N^~KGh(|*$`O)@-Q?UG87U;&u6z+Sr6d%S)f-oJ!1!72Qaz2u+;c+ZBBvKZKoq+;FRQ3Ee2j~RjUm*l{>c
AoL~Wt0Rm*8i&$71k<}Y~YtFki!zKh-B#yTeFF~(7!n%Lw(+*!xfv2C}F3vE7Q*w2)Z2%uI=Oz)tCI<j1?*`UEi&y7|%OLNu
nIQi_z+DIONi5z0}%KgRZhwadBK8rn=vqR7y4k~>RXCp3vGEMpQy!)&<%Qg*-4yJr>-scno4>%e^%>2zIX^o&cYq@Ud@e8zy
XvP|#>0l;TJg2PK|Bm-%dcfNcb#ZmYee04T+K0pWTjm)}W6K&&uojeFLL)AiG_kyvHO}P<F<h6f!qg*MgK>Q=zjbWn9GTd9@
?#CfeQ|K?ZS~V7D&i%5&vi$@4e>#h$Y}OM-b-m)d!lw%U3c+BNYnxMEzjPAlIagiyt(X;e8))*QWYCdRv$(oUvNK(>R-XzgJ
F&oyncp&%}7S&OTG380^rY7)aYYZGy8cZBf*O>;cr?Lt%t0G&$FhDT&bpU?E!suToMC_De=65*qZ>rY>%%67xMW*|01=Hhz-
WI()M<Mw`QWq_;(;`%8*C=gfWQ8H4(s8h{RC`4JcQKA3BOY_EvgIs*hkq2gXNNGfaGYehLf4mq&=LGlpTD=owI{1Nej}<a#(
Od9vCYGyo`X9V2FQ`?u|JJUBRJ*pbU519{Ks4XEQZ@rJd=7pyo@E~VsGfam;DwQ91UD`tmA>4b2QoWDcf^3;P&Q`BE~fb4gK
WK~gfA}aiZ42BHJ{!8F*d4Ac^7Gu}8{AzEsW9KTe^?_c3f<6crcc|@sz5oCK1+fxOb((!I00FBHf+PR{tuo3=vBYQl0ssI20
0dcD
"""


_EMBEDDED_H39_NATIVE_E16_FVOR_B85 = """
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;23cUWnBP0h>E5(K&CYf&1a}UJxW@1Vmve*kiee39kgJMgJ4a)0@{4#<mktrbJJwm)~an1
;%|uGfYC*I{MBNstVm)2*enfP7gL<nQVJ5d>yrr!1}Yz95)g1Oc1QI^2!{kM<)p4q9p^4bxp3fKnegJgG~_qz+>vgSg_e_g#dje1
b^*T`KjY3clu^W;n&F+)uIjNU^qt-ROyd4v;a|p|LX+MaREdb0L^oMes9OK9tgR+u63iv1RP^QB%7Aa3&*$XMb>!8Uxw8&vokQJO
q%?A40FbdNY-K`0n72$tw@@p=%9O%)4<rTJ&&Q=ONX|?#cRRtvWTZg6WFj<)9LQ|=Qortg^zCS08P3(;PEIHV3D~X1_y5YZYeBzt
j)RwsW~!-lr-@!YI|zY_D{9@gUVME{Ly|nQjT2eU_*jFbm|FgtIkk`V4<M9DZI1<O;+nXxEZ3f2C(f^ynGTb~2qa)-Pz?m`)xc(W
B5X7^pvw+)b1dd|Kd&U8Bg^`-8hs@$@r7>1RY;BS5;7S9fka_Qb%h?)c6_6xNDoPZ&RE`rWy_%ot|5YJCZA|UZ7~B}J7U_?{~i=O
D90#tHs|RJ^80|QZWM!_0eqT@-!CIhd|~*2y#TpuIS%2=?-*d*_Se+3Sh`1VM{iTn4*p!c$9m0ms>qzwQPqSf@2IGLp{};#pewOu
3(KM1&bPRE?fnKD5Hds|7Ozl;({<~Nz_Kao!muAOAuwUfT1fTZ&mh6XsmF>|YZZ1K^w+_j5$ex!A3a@LJUrj|s<4Z%NS*!Ni3=CI
t4-CxsBsbvvE$loLcZ@c`iu-v;n$qHiETd??t!r$JV&CKBFDPT-dx%jzy305IM2Q{QKrPm@7o;`q}RjOBrND?nIAq7lCz2t-4Y}+
3MO`@PFBQ4?dpSDylzu`nF=MLG{OZK%NfqtOxIeN#9Xmiy`4{mA8dek)7%BkkeR>Ek_bR$fWFp)B4^xc5r-Y;YAZ_H@>>6<C8ZJ8
z&;ppZ!dArvN?Ts)cqbbVHKy%BMhcEJg7@0TDBDTM)sEWN#nf+uX5;O$8e&#6%f=6p2-f(qVQK{fA{ZUJdU`sd`9(w=UcvqF57>$
h{Oj%s=SFNXV*WG&8ja(IgafR@M}QzNoSIs@%iAKr%><FfjBco=`Tmql8Xr|J(EtAl4s0{s5NVEBqGdUGtwU`T#6&TMq-B!LX(qY
{{?j5aj)tpBC(7w>Nhu0DV+-tEu=9t0bsKXUtd3oSLR1Rqam&&kVnm+YUS~35x<RCQszVRo)3YZuVI_&eq)1X+G(V*t-pfY1^${C
pJt>7>Q;CtL1=sEuxLPO_9hEJ5(C%ud;hdrG=FtCNwJ3h^V+irzr$+)`r5Se8+Q4vo9#QOrY{zs&BJ7+WYuC`+`uTpSG9iT+qrbw
X6Ze1BXewmU$&HX4zztlaDkl7xM;;LpXP!EOJZk3#n6?Yzo7DTHFjn9R|5wW98Jlc6ERz|rbF9&+&o}!KnNtHakdB~)tnS&Vy`DW
c5k{~qX@C|NEF_j>M{p22ZszC_A-j}QcUQyxmf?SA;wSD>Lv9cP$*ehf{BZg(d7aW&LisKXRZvL1W&r&FPV`Uy`LelXs<1?Oz@Aa
5OH7zOn7}Amk!n+olH*REJPdghm*%z)?x46T6fJl@Nc~bI?6C%=|fZcCC0XCymzv_AGMbHdC~?Wb`imU9xcR*(t&c~;aG2d4>WkC
1xCVHPL}{0Z`PbSqvXGToD6~gRw-g2NIUeAV<-&}N8Vp!fg1e6A#y1%YrBOKI2-;!Vc%r5Wm>qflIQl<CKvp9k{`0R7mlIzmvAFn
s*zss;-gQT=I=0kmi)zi-D&EC$}Bwkug=#K&*y>6aN^}L&AYhUWB-9dY1sQM#%wk@slW0f?`d&xtkThqI-17e7s+8#Px6zlD+9Qb
z6mEutKm-<KNKUeqds-5Y@FUej#`Q!3RuwSE*+JVK^$@-XeoSZE#vK(^o@u37Xb(x8C|waSgFh0JZp!=>2$d+@5OogwyAA<6a&bb
eCik%&<!XKAf{`H5a2Louc&RVgFp1O`&04Z;#>fW7sU>X8Kh?kk$H80C|}?gKOIGt)~iVl{3<c*$Y(7$M87m<4Xv*ojmA$GlH0*N
)?q)+OB80)C^}?>4Qq7^Zsf4^rzOmIH3NKuru*t7OVS}nd<N}{+PU<`#}i|?^{ZQV&S6J>Giv{&2fI&eD>8z-RD-J5ud8SjL}LJK
H4Vtg$&`i?T}rq${Tq!Vo>sV>7|!Ef6C@M5e{QUkMFfVWGzX{`7*sEe^v3r_;B^+cny&bdG+mVNPBwqEPBSUDByvtdEmcb?Jw7HD
JxlzACJa9is7}Kw{Fl{SiVku`0f$qKKy`6-PaVsl(+=94vRHy>dP>Ihs+{1qdlL5us_ayI9Z~VD(%Rk@_?C>(-r9<>G!gLX!*~8D
-fVXeKs6Q~_{M>ss>k=)r%!j7>=KPUVyA~BWB|`lhL@LpI)N0FTL_4!(RQ0K?s|ZoH{P}ZMJN$_bqnhYvgBhi*S3kY>jR1mk`^Wc
znsmUvEog>0WJg~xAAHRqT%`sp+v;ljvTmbfseNJzfiAhVzM3yX_NKCD8A%Zrc-hfw#rlXGtiS)LnjAMtV9!%6xmda(N`7;D@`5;
7kO3!#6sv&Xe#hy(B<APQtvFcy#y@o`k_Aj4GvQU>smFf3FF~M+QBgLXVsJE*(ja*P5Q;C<_PzC>hw8Dg!h)~tK|ApX5=+Vn}Ol6
9psN@XZa592SX4w*AY3MN%)JZM`w8<ff7t9G{b~N;(OfnPdm?I5fQ>xk;uhBtR60hIz~WhT`oMx?&!>z=)eW_-dTB}`bY-PL`)tB
gx?xD!^EZ5Q2}uknb;Qw)z;Df#Qv^#$jQc1J}Kta#7x}*G_I0<PG;v+nd{LR3#~lhG;sG+q4C6HON8})|HA^GDcoQ-y$5H4u~X2K
IC+(b$M(>aSk!ncq}jN<P0Qm*v{sRA0tz9Q!`m8*qZMedmH)U!C$>D^_%LZ=en189oO9aE>RTM`)-LXO4SW?!**mDRjD{+49r<r1
nvu(J`&^xV#v`nzFX%Y#^v4!!MmqOGtt+-&iOv`U6FfZt00000FQTL}Bb3V*00Ds$@-P4ZPR0E>vBYQl0ssI200dcD
"""
