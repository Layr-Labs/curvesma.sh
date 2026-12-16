"""verify_bfs_highlam.py — Live pure-stdlib verifiers for W5a-Easy & W5b Experiments 1, 2, and 4:
1. verify_w5a_easy_algebra_and_512_live: exact F_{p^12}^* Easy-quotient bijection Easy(t + X) == h
   on C_N \\ {1}, coprimality gcd(E, N) == 1 & gcd(c_hard, r) == 1, L(z) = E*L(A) - s*L(gamma) mod r,
   and 4 raw 381-bit Easy-quotient 48D BKZ-30 witnesses (exact Easy([N_u, X_u, 0]) == h, h^r != 1,
   exact deg-72 norm bit-length <= 2334b) + 512-target stats from s4_certs.b85["w5a_easy_bkz30_512"].
2. verify_w5b_exp12_live: H_39 exact deg-(72, 24) u = -5, real Stage-1/2 2-core F_* (120 expanded
   missing ideals), 60 Layer-1 + 60 Layer-2 disjoint C_12 orbits, Exp 1 bottom-up recursive goodness,
   Exp 2 whole-root kappa_root(K=4, 8), and 4 raw deg-(72, 24) witnesses from s4_certs.b85["w5b_exp12"].
3. verify_w5b_prod_exp4_live: 204 actual-U_BLS 381-bit ideals at W5b small balls (R <= 76 <= 90,
   exact G8_T2_S32 5-stage Bareiss LLL), 4 raw 381-bit witnesses (exact Bareiss |det(B_u)| == q,
   9/10 Lovasz & |2*mu| <= d under diag(G8_T2_S32, G8_T2_S32), U_L_T2 membership, depth-1 f & g
   parent->child deg-(72, 24) norm divisibility), and live CV^2_deb_eq / Reach/Gen / theta_CS
   recomputation from s4_certs.b85["w5b_prod_exp4"].
"""
from __future__ import annotations

import base64
import hashlib
import json
import lzma
import math
import struct
import time
from pathlib import Path

from audit_algebra import H39, P_BLS, R_BLS, U_BLS, W1, mul_h39_z, norm_h39_z
from certify_bounds import load_s4_cohort

U_VAL_TOY = -5
GAL4_X = (
    (0, 1, 0, 0, 0, 0, 0, 0),
    (0, -2, 3, 3, -3, -2, 0, 1),
    (2, -2, 0, 4, -5, -2, 0, 2),
    (3, -5, -1, 13, -6, -4, -2, 3),
)
U_L_T2 = (
    (1, 0, 0, 0, 0, 0, 0, 0),
    (-3, 4, -1, -10, 7, 4, 1, -3),
    (-3, 3, 2, -7, 4, 2, 1, -2),
    (1, 0, 0, 2, -3, -1, 0, 1),
    (-2, 2, -1, -7, 5, 3, 1, -2),
    (0, 0, 1, 3, 0, -1, -1, 0),
    (0, -1, 0, 0, 0, 0, 0, 0),
    (-3, 3, 2, -8, 1, 2, 2, -1),
)
G8_T2_S32 = (
    (256, -128, -128, 64, 96, -96, 0, -96),
    (-128, 256, 64, -128, 0, 96, 96, 0),
    (-128, 64, 295, -147, 10, 106, -115, 106),
    (64, -128, -147, 295, -115, 10, 10, -115),
    (96, 0, 10, -115, 324, -162, -81, 10),
    (-96, 96, 106, 10, -162, 324, 71, -81),
    (0, 96, -115, 10, -81, 71, 324, -162),
    (-96, 0, 106, -115, 10, -81, -162, 324),
)


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if not a:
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


def _ev_mod(coeffs, s: int, q: int) -> int:
    acc, sp = 0, 1
    for c in coeffs:
        acc = (acc + c * sp) % q
        sp = (sp * s) % q
    return acc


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


def _ev_deg72_mod(ab, side: str, q: int) -> int:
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


def _bareiss_det(M) -> int:
    n = len(M)
    A = [list(r) for r in M]
    sign, prev = 1, 1
    for k in range(n):
        piv = next((i for i in range(k, n) if A[i][k] != 0), -1)
        if piv < 0:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        pk = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pk - A[i][k] * A[k][j]) // prev
        prev = pk
    return sign * A[n - 1][n - 1]


def _dot_g16_s32(u, v) -> int:
    s = 0
    for i in range(8):
        r = G8_T2_S32[i]
        s += u[i] * sum(r[k] * v[k] for k in range(8))
        s += u[8 + i] * sum(r[k] * v[8 + k] for k in range(8))
    return s


def _mul_l24_h39(A, B):
    w1_2 = mul_h39_z(W1, W1)
    t = [[0] * 8 for _ in range(5)]
    for i in range(3):
        for j in range(3):
            p = mul_h39_z(A[i], B[j])
            for k in range(8):
                t[i + j][k] += p[k]
    for deg in (4, 3):
        v = t[deg]
        if any(v):
            t[deg] = [0] * 8
            vw2, vw1 = mul_h39_z(v, w1_2), mul_h39_z(v, W1)
            for k in range(8):
                t[deg - 1][k] += v[k]
                t[deg - 2][k] -= vw2[k]
                t[deg - 3][k] += vw1[k]
    return t[:3]


def _exact_norm_l24_48d(Npow, Dpow) -> int:
    N = [Npow[8 * k : 8 * (k + 1)] for k in range(3)]
    D = [Dpow[8 * k : 8 * (k + 1)] for k in range(3)]
    N3 = _mul_l24_h39(_mul_l24_h39(N, N), N)
    D3 = _mul_l24_h39(_mul_l24_h39(D, D), D)
    wZD3 = _mul_l24_h39([[0] * 8, list(W1), [0] * 8], D3)
    c0 = [[N3[k][j] + wZD3[k][j] for j in range(8)] for k in range(3)]
    Z_el = [[0] * 8, [1] + [0] * 7, [0] * 8]
    c1 = _mul_l24_h39(Z_el, c0)
    c2 = _mul_l24_h39(Z_el, c1)
    sub = lambda a, b: [a[i] - b[i] for i in range(8)]
    add = lambda a, b: [a[i] + b[i] for i in range(8)]
    m0 = mul_h39_z(c0[0], sub(mul_h39_z(c1[1], c2[2]), mul_h39_z(c1[2], c2[1])))
    m1 = mul_h39_z(c1[0], sub(mul_h39_z(c0[1], c2[2]), mul_h39_z(c0[2], c2[1])))
    m2 = mul_h39_z(c2[0], sub(mul_h39_z(c0[1], c1[2]), mul_h39_z(c0[2], c1[1])))
    return abs(norm_h39_z(add(sub(m0, m1), m2)))


def _ptrim(p: list[int]) -> list[int]:
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def _pmul_mod(a, b, mod: int) -> list[int]:
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i + j] = (r[i + j] + ai * bj) % mod
    return _ptrim(r)


def _prem_mod(a, b, mod: int) -> list[int]:
    a = _ptrim([x % mod for x in a])
    b = _ptrim([x % mod for x in b])
    ib = pow(b[-1], -1, mod)
    while len(a) >= len(b) and a != [0]:
        d = len(a) - len(b)
        c = (a[-1] * ib) % mod
        for i, bi in enumerate(b):
            a[d + i] = (a[d + i] - c * bi) % mod
        a = _ptrim(a)
    return a


def _pgcd_mod(a, b, mod: int) -> list[int]:
    a, b = _ptrim([x % mod for x in a]), _ptrim([x % mod for x in b])
    while b != [0]:
        a, b = b, _prem_mod(a, b, mod)
    inv = pow(a[-1], -1, mod)
    return [(x * inv) % mod for x in a]


def _ppow_mod(base, e: int, m, mod: int) -> list[int]:
    res, b = [1], _prem_mod(base, m, mod)
    while e > 0:
        if e & 1:
            res = _prem_mod(_pmul_mod(res, b, mod), m, mod)
        b = _prem_mod(_pmul_mod(b, b, mod), m, mod)
        e >>= 1
    return res


def verify_w5a_easy_algebra_and_512_live(root: Path, tbl: dict) -> dict:
    """Live verification of W5a-Easy exact F_{p^12}^* Easy-quotient bijection, coprimality
    identities, log-recovery identity, 4 raw 381-bit Easy-quotient 48D BKZ-30 witnesses,
    and 512-target bit-length statistics from s4_certs.b85["w5a_easy_bkz30_512"]."""
    t0 = time.perf_counter()
    P = P_BLS
    N_cyc = P**4 - P**2 + 1
    E_easy = (P**6 - 1) * (P**2 + 1)
    assert N_cyc * E_easy == P**12 - 1
    assert N_cyc % R_BLS == 0
    c_hard = N_cyc // R_BLS
    assert math.gcd(c_hard, R_BLS) == 1 and math.gcd(E_easy, N_cyc) == 1

    # Build exact F_{p^4} / F_{p^12} Easy context matching BLS12-381 H_39 tower
    w_pi = ((U_BLS**3 - U_BLS**2 - U_BLS) * pow(U_BLS + 1, -1, P)) % P
    h_pi = _pgcd_mod(list(H39), [(W1[0] - w_pi) % P] + [x % P for x in W1[1:]], P)
    gp = (U_BLS * w_pi) % P
    omt = pow(gp, (P * P - 1) // 3, P)
    omt2 = (omt * omt) % P
    h0, h1, h2, h3 = h_pi[0], h_pi[1], h_pi[2], h_pi[3]
    assert len(h_pi) == 5 and h_pi[4] == 1

    f4a = lambda a, b: [(a[i] + b[i]) % P for i in range(4)]
    f4s = lambda a, b: [(a[i] - b[i]) % P for i in range(4)]
    f4c = lambda a, s: [(a[i] * (s % P)) % P for i in range(4)]

    def f4m(a, b):
        a0, a1, a2, a3 = a
        b0, b1, b2, b3 = b
        c0 = a0 * b0
        c1 = a0 * b1 + a1 * b0
        c2 = a0 * b2 + a1 * b1 + a2 * b0
        c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
        c4 = a1 * b3 + a2 * b2 + a3 * b1
        c5 = a2 * b3 + a3 * b2
        c6 = a3 * b3
        v = c6 % P
        if v:
            c5 -= v * h3; c4 -= v * h2; c3 -= v * h1; c2 -= v * h0
        v = c5 % P
        if v:
            c4 -= v * h3; c3 -= v * h2; c2 -= v * h1; c1 -= v * h0
        v = c4 % P
        if v:
            c3 -= v * h3; c2 -= v * h2; c1 -= v * h1; c0 -= v * h0
        return [c0 % P, c1 % P, c2 % P, c3 % P]

    def f4i(a):
        r0, r1, t0_p, t1_p = list(h_pi), _ptrim([x % P for x in a]), [0], [1]
        while r1 != [0]:
            if len(r0) < len(r1):
                r0, r1, t0_p, t1_p = r1, r0, t1_p, t0_p
                continue
            rem, q_p, ib = list(r0), [0] * (len(r0) - len(r1) + 1), pow(r1[-1], -1, P)
            while len(rem) >= len(r1) and rem != [0]:
                d = len(rem) - len(r1)
                c = (rem[-1] * ib) % P
                q_p[d] = c
                for j, bj in enumerate(r1):
                    rem[d + j] = (rem[d + j] - c * bj) % P
                rem = _ptrim(rem)
            r0, r1 = r1, rem
            qt = _pmul_mod(q_p, t1_p, P)
            t0_p, t1_p = t1_p, _ptrim([((t0_p[i] if i < len(t0_p) else 0) - (qt[i] if i < len(qt) else 0)) % P for i in range(max(len(t0_p), len(qt)))])
        ic = pow(r0[0], -1, P)
        return ([(x * ic) % P for x in t0_p] + [0, 0, 0, 0])[:4]

    zp2 = (_ppow_mod([0, 1], P * P, h_pi, P) + [0, 0, 0, 0])[:4]
    Mfr2, cur = [[0] * 4 for _ in range(4)], [1, 0, 0, 0]
    for j in range(4):
        for i in range(4):
            Mfr2[i][j] = cur[i]
        cur = f4m(cur, zp2)
    fr2 = lambda el: [sum(Mfr2[i][j] * el[j] for j in range(4)) % P for i in range(4)]

    def m12(A, B):
        a0, a1, a2 = A
        b0, b1, b2 = B
        v0, v1, v2 = f4m(a0, b0), f4m(a1, b1), f4m(a2, b2)
        t0_m = f4s(f4s(f4m(f4a(a1, a2), f4a(b1, b2)), v1), v2)
        t1_m = f4s(f4s(f4m(f4a(a0, a1), f4a(b0, b1)), v0), v1)
        t2_m = f4s(f4s(f4m(f4a(a0, a2), f4a(b0, b2)), v0), v2)
        return [f4a(v0, f4c(t0_m, gp)), f4a(t1_m, f4c(v2, gp)), f4a(t2_m, v1)]

    def i12(A):
        b0 = f4s(f4m(A[0], A[0]), f4c(f4m(A[1], A[2]), gp))
        b1 = f4s(f4c(f4m(A[2], A[2]), gp), f4m(A[0], A[1]))
        b2 = f4s(f4m(A[1], A[1]), f4m(A[0], A[2]))
        inm = f4i(f4a(f4m(A[0], b0), f4c(f4a(f4m(A[1], b2), f4m(A[2], b1)), gp)))
        return [f4m(b0, inm), f4m(b1, inm), f4m(b2, inm)]

    def p12(A, e):
        one = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
        if e == 0:
            return one
        tab = [one, A]
        for _ in range(14):
            tab.append(m12(tab[-1], A))
        bl = e.bit_length()
        sh = ((bl - 1) // 4) * 4
        R = tab[(e >> sh) & 15]
        while sh > 0:
            sh -= 4
            R = m12(R, R); R = m12(R, R); R = m12(R, R); R = m12(R, R)
            w = (e >> sh) & 15
            if w:
                R = m12(R, tab[w])
        return R

    def easy(A):
        B = m12([fr2(A[0]), fr2(A[1]), fr2(A[2])], i12(A))
        return m12(B, [fr2(B[0]), f4c(fr2(B[1]), omt), f4c(fr2(B[2]), omt2)])

    def inv_easy(h):
        h0_e = f4s(h[0], [1, 0, 0, 0])
        dt = f4s(f4m(h0_e, h[1]), f4c(f4m(h[2], h[2]), gp))
        assert any(dt), "inv_easy denominator vanished on C_N \\ {1}"
        num = f4s(f4m(h0_e, f4c(h0_e, (-omt) % P)), f4m(h[2], f4c(h[1], (-omt * gp) % P)))
        y1 = f4m(num, f4i(dt))
        return f4c(f4s(f4c(y1, omt), fr2(y1)), pow((omt2 - 1) % P, -1, P))

    ypows = [[1, 0, 0, 0]]
    for _ in range(7):
        ypows.append(f4m(ypows[-1], [0, 1, 0, 0]))
    ev_pow = [f4c(ypows[ky], pow(U_BLS % P, kz, P)) for kz in range(3) for ky in range(8)]
    ONE12 = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    g0 = p12(easy([[7, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]), c_hard)
    assert g0 != ONE12 and p12(g0, R_BLS) == ONE12

    e_z = (int.from_bytes(hashlib.sha512(b"w5a_easy_target_z:20261215").digest(), "big") % (R_BLS - 2)) + 1
    z_tgt = p12(g0, e_z)
    vl = tbl["sep_best_bkz30_s32"]
    UN24, UD24 = vl["UN24"], vl["UD24"]

    w5a = load_s4_cohort("w5a_easy_bkz30_512", root)
    assert w5a["schema"] == "w5a_easy_quotient_sep_best_s32_bkz30_v1" and int(w5a["U_BLS"]) == U_BLS
    bp = w5a["bkz_params"]
    assert list(bp["betas"]) == [20, 26, 30] and list(bp["loops"]) == [2, 2, 4]
    assert 0 < int(bp["max_bkz30_nodes"]) < (1 << 22) and 0 < int(bp["max_bkz30_swaps"]) <= 6016
    bl = w5a["b0_bitlens"]
    assert len(bl) == 512 == int(w5a["n_targets"])
    k_le_2334 = sum(1 for x in bl if x <= 2334)
    k_in_win = sum(1 for x in bl if 2280 <= x <= 2334)
    assert k_le_2334 == 512 and k_in_win == 511 and min(bl) == 2279 and max(bl) == 2329
    cp95_lb = 0.05 ** (1.0 / 512.0)
    assert cp95_lb >= 0.99416

    # Live bit-exact verification of all 4 distinct raw 381-bit Easy-quotient 48D BKZ-30 witnesses
    w4 = w5a["witnesses_4"]
    assert len(w4) == 4 and len({int(w["idx"]) for w in w4}) == 4
    w_bits = []
    for w in w4:
        w_idx = int(w["idx"])
        s_i = int(w["s_hex"], 16)
        R_el = [[int(x, 16) for x in blk] for blk in w["R_hex"]]
        t_el = [int(x, 16) for x in w["t_hex"]]
        h_el = [[int(x, 16) for x in blk] for blk in w["h_hex"]]
        b0_v = [int(x) for x in w["b0_vec48"]]
        assert len(b0_v) == 48 and 0 <= s_i < R_BLS
        # 1. Recompute h_i == z_tgt * g0^s_i * Easy(R_i)^r & verify outside G_T (h_i^r != 1)
        h_chk = m12(m12(z_tgt, p12(g0, s_i)), p12(easy(R_el), R_BLS))
        assert h_chk == h_el and h_el != ONE12 and p12(h_el, R_BLS) != ONE12
        # 2. Exact bijection inv_easy(h_i) == t_i, Easy(t_i + X) == h_i, t_i not in F_{p^2}
        assert inv_easy(h_el) == t_el and easy([t_el, [1, 0, 0, 0], [0, 0, 0, 0]]) == h_el and fr2(t_el) != t_el
        # 3. Exact SEP_BEST_S32 48D BKZ-30 vector: explicit X_u != 0, N_u == t_i * X_u in F_{p^4}, Easy([N_u, X_u, 0]) == h_i
        Nbas = [sum(UN24[r][c] * b0_v[c] for c in range(24)) for r in range(24)]
        Xbas = [sum(UD24[r][c] * b0_v[24 + c] for c in range(24)) for r in range(24)]
        Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
        for c in range(24):
            if Nbas[c]:
                Nu = f4a(Nu, f4c(ev_pow[c], Nbas[c]))
            if Xbas[c]:
                Xu = f4a(Xu, f4c(ev_pow[c], Xbas[c]))
        assert any(Xu), "Rejected degenerate lattice vector with X_u == 0"
        assert Nu == f4m(t_el, Xu), "Lattice vector must satisfy N_u == t_i * X_u in F_{p^4}"
        A_el = [Nu, Xu, [0, 0, 0, 0]]
        assert easy(A_el) == h_el
        # 4. Verify algebraic recovery identity (A^E)^c_hard == (z * g0^s)^c_hard on ALL 4 witnesses
        assert p12(h_el, c_hard) == p12(m12(z_tgt, p12(g0, s_i)), c_hard)
        nQ = _exact_norm_l24_48d(Nbas, Xbas)
        assert nQ > 0 and math.gcd(nQ, P) == 1 and nQ.bit_length() == int(w["b0_norm_bits"]) == bl[w_idx] <= 2334
        w_bits.append(nQ.bit_length())

    return {
        "ok": True,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "coprime_E_N_and_chard_r": True,
        "n_targets": 512,
        "k_le_2334": k_le_2334,
        "k_in_2280_2334": k_in_win,
        "cp95_lb_le_2334": round(cp95_lb, 6),
        "min_b0": min(bl),
        "max_b0": max(bl),
        "mean_b0": round(sum(bl) / len(bl), 3),
        "ks_2samp_pvalue": float(w5a["distribution_parity_tests"]["ks_2samp_pvalue"]),
        "witnesses_4_exact_easy_and_deg72_norm_verified": True,
        "witness_norm_bits": w_bits,
    }


def _verify_ideal_toy(side: int, q: int, s: int, t: int):
    assert q > 2 and _is_prime(q) and _ev_mod(H39, s, q) == 0
    wv = _ev_mod(W1, s, q)
    assert (wv * wv + wv + 1) % q == 0
    t3 = pow(t, 3, q)
    if side == 0:
        assert (t3 - U_VAL_TOY * wv) % q == 0
    else:
        t6 = (t3 * t3) % q
        t9 = (t6 * t3) % q
        assert (t9 - wv * (t6 - t3 + 1)) % q == 0


def _expand_c12_orbit_toy(side: int, p: int, s0: int, t0: int):
    wv = _ev_mod(W1, s0, p)
    srs = sorted({_ev_mod(gx, s0, p) for gx in GAL4_X})
    trs = sorted({(t0 * pow(wv, k, p)) % p for k in range(3)})
    out = [(s, t) for s in srs for t in trs]
    assert len(out) == 12
    for s, t in out:
        _verify_ideal_toy(side, p, s, t)
    return out


def _norms_fg_toy(a, b):
    a2, b2 = mul_h39_z(a, a), mul_h39_z(b, b)
    a3, b3 = mul_h39_z(a2, a), mul_h39_z(b2, b)
    wb3 = mul_h39_z(W1, b3)
    ng = abs(norm_h39_z([a3[i] - U_VAL_TOY * wb3[i] for i in range(8)]))
    a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
    a9, b9 = mul_h39_z(a6, a3), mul_h39_z(b6, b3)
    t1, t2 = mul_h39_z(a6, b3), mul_h39_z(a3, b6)
    wt = mul_h39_z(W1, [t2[i] - t1[i] - b9[i] for i in range(8)])
    nf = abs(norm_h39_z([a9[i] + wt[i] for i in range(8)]))
    return nf, ng


def _cv2_cs(xs):
    n = len(xs)
    m = sum(xs) / n
    m2 = sum(x * x for x in xs) / n
    if m <= 0.0:
        return 0.0, 0.0, 0.0, 0.0
    cv2 = max(0.0, m2 - m * m) / (m * m)
    cs = (m * m) / m2
    th = sum(1 for x in xs if x > 0) / n
    assert th >= cs - 1e-12
    return m, cv2, th, cs


def _pred_norm_cv2(qs, xs):
    n = len(xs)
    if n < 2 or sum(xs) == 0:
        return 0.0
    lqs = [math.log2(q) for q in qs]
    ys = [math.log(x + 0.5) for x in xs]
    mx, my = sum(lqs) / n, sum(ys) / n
    den = sum((u - mx) ** 2 for u in lqs)
    b = sum((u - mx) * (v - my) for u, v in zip(lqs, ys)) / den if den > 0 else 0.0
    a = my - b * mx
    raw = [math.exp(a + b * u) for u in lqs]
    sc = sum(xs) / sum(raw)
    ratios = [x / (sc * h) for x, h in zip(xs, raw)]
    mr = sum(ratios) / n
    vr = sum((r - mr) ** 2 for r in ratios) / n
    return vr / (mr * mr) if mr > 0 else 0.0


def verify_w5b_exp12_live(root: Path) -> dict:
    """Live verification of W5b Experiments 1 & 2 (real Stage-1/2 2-core F_*, 60 L1 + 60 L2
    disjoint C_12 orbits, 200 whole-root kappa_root(K=4,8), 4 bit-exact deg-(72,24) witnesses)."""
    t0 = time.perf_counter()
    d = load_s4_cohort("w5b_exp12", root)
    assert d["v"] == "h39_w5b_exp12_v1"
    u_t, p_t, r_t, b_fb, b_f, lb0, lb1, lb2, *_ = d["p"]
    assert (u_t, p_t, r_t, b_fb) == (-5, 7207, 601, 1024)
    B0, B1, B2 = 1 << lb0, 1 << lb1, 1 << lb2

    col_r, c2_r, fb_ft, fb_fr, fb_gt, fb_gr, mf_reps, mg_reps = d["fb"]
    assert 0 < c2_r <= col_r and fb_ft == 156 and fb_gt == 156
    miss_f_map, miss_g_map = {}, {}
    for p, s, t in mf_reps:
        assert p <= b_fb
        miss_f_map.setdefault(p, []).extend(_expand_c12_orbit_toy(1, p, s, t))
    for p, s, t in mg_reps:
        assert p <= b_fb
        miss_g_map.setdefault(p, []).extend(_expand_c12_orbit_toy(0, p, s, t))
    assert fb_fr + sum(len(v) for v in miss_f_map.values()) == fb_ft
    assert fb_gr + sum(len(v) for v in miss_g_map.values()) == fb_gt

    l1, l2, rt = d["l1"], d["l2"], d["rt"]
    assert len(l1) == 60 and len(l2) == 60 and len(rt) == 200
    seen_q = set()
    for sd, q, n_cand, n4, hit2c, d1 in l1:
        assert sd in (0, 1) and B0 < q <= B1 and q not in seen_q and _is_prime(q) and 0 <= d1 <= n4 and hit2c >= 0
        seen_q.add(q)
    for sd, q, n_cand, n4, hit2c, d2_loc, d2_good, k1, k2, k4, k8, rw1, ct8, cu8, f4, f8 in l2:
        assert sd in (0, 1) and B1 < q <= B2 and q not in seen_q and _is_prime(q)
        assert 0 <= k1 <= k2 <= k4 <= k8 <= d2_good <= d2_loc <= n4 and 0 <= cu8 <= ct8 and 0 <= f4 <= f8
        seen_q.add(q)

    l1_out = {}
    for lbl, sub in (("f", [r for r in l1 if r[0] == 1]), ("g", [r for r in l1 if r[0] == 0]), ("pooled", l1)):
        xs, qs = [r[5] for r in sub], [r[1] for r in sub]
        m, cv2, th, cs = _cv2_cs(xs)
        l1_out[lbl] = {"n": len(sub), "d1_mean": round(m, 4), "n_zero": sum(1 for x in xs if x == 0), "cv2_raw": round(cv2, 4), "cv2_pred_norm": round(_pred_norm_cv2(qs, xs), 4), "theta_1": round(th, 4), "cs_lb_1": round(cs, 4)}

    l2_out = {}
    for lbl, sub in (("f", [r for r in l2 if r[0] == 1]), ("g", [r for r in l2 if r[0] == 0]), ("pooled", l2)):
        n = len(sub)
        ml, _, _, _ = _cv2_cs([r[5] for r in sub])
        mg, _, thg, csg = _cv2_cs([r[6] for r in sub])
        ct8, cu8 = sum(r[12] for r in sub), sum(r[13] for r in sub)
        tr = {}
        for idx, K in ((7, 1), (8, 2), (9, 4), (10, 8)):
            ks = [r[idx] for r in sub]
            mk, _, thk, csk = _cv2_cs(ks)
            tr[f"K{K}"] = {"mean": round(mk, 4), "n_zero": sum(1 for x in ks if x == 0), "theta": round(thk, 4), "cs_lb": round(csk, 4)}
        l2_out[lbl] = {"n": n, "d2_loc_mean": round(ml, 4), "d2_good_mean": round(mg, 4), "theta_2_full": round(thg, 4), "cs_lb_2_full": round(csg, 4), "backup_overlap_k8": round((1.0 - cu8 / ct8) if ct8 > 0 else 0.0, 4), "avg_fail_k4": round(sum(r[14] for r in sub) / n, 4), "avg_fail_k8": round(sum(r[15] for r in sub) / n, 4), "truncated": tr}
    assert l2_out["pooled"]["backup_overlap_k8"] == 0.0

    exp2_out = {"n_roots": len(rt)}
    for K, s_idx, f_idx in ((4, 4, 6), (8, 5, 7)):
        th1_f, th1_g, th1_p = l1_out["f"]["theta_1"], l1_out["g"]["theta_1"], l1_out["pooled"]["theta_1"]
        th2_f = l2_out["f"]["truncated"][f"K{K}"]["theta"]
        th2_g = l2_out["g"]["truncated"][f"K{K}"]["theta"]
        th2_p = l2_out["pooled"]["truncated"][f"K{K}"]["theta"]
        cs1_f, cs1_g = l1_out["f"]["cs_lb_1"], l1_out["g"]["cs_lb_1"]
        cs2_f, cs2_g = l2_out["f"]["truncated"][f"K{K}"]["cs_lb"], l2_out["g"]["truncated"][f"K{K}"]["cs_lb"]
        emp = sum(r[s_idx] for r in rt) / len(rt)
        ep_s = sum((th1_f**r[0]) * (th1_g**r[1]) * (th2_f**r[2]) * (th2_g**r[3]) for r in rt) / len(rt)
        ep_p = sum((th1_p ** (r[0] + r[1])) * (th2_p ** (r[2] + r[3])) for r in rt) / len(rt)
        ep_cs = sum((cs1_f**r[0]) * (cs1_g**r[1]) * (cs2_f**r[2]) * (cs2_g**r[3]) for r in rt) / len(rt)
        exp2_out[f"K{K}"] = {"n_solved": sum(r[s_idx] for r in rt), "emp_root_succ": round(emp, 4), "e_prod_theta_side": round(ep_s, 4), "kappa_root_side": round(emp / ep_s, 4), "kappa_root_pooled": round(emp / ep_p, 4), "ratio_vs_cs_lb": round(emp / ep_cs, 4), "avg_fail": round(sum(r[f_idx] for r in rt) / len(rt), 4)}
    assert exp2_out["K4"]["kappa_root_side"] >= 1.0 and exp2_out["K8"]["kappa_root_side"] >= 1.0

    w4 = d["w4"]
    assert len(w4) == 4
    for layer, sd, q, s, t, vec, lpf, lpg, l1ch in w4:
        bcut = B0 if layer == 1 else B1
        assert (B0 < q <= B1) if layer == 1 else (B1 < q <= B2)
        _verify_ideal_toy(sd, q, s, t)
        a, b = vec[:8], vec[8:]
        bv = _ev_mod(b, s, q)
        assert bv != 0 and (_ev_mod(a, s, q) - t * bv) % q == 0
        nf, ng = _norms_fg_toy(a, b)
        if sd == 1:
            assert nf % q == 0 and (nf // q) % q != 0 and ng % q != 0
            nf //= q
        else:
            assert ng % q == 0 and (ng // q) % q != 0 and nf % q != 0
            ng //= q
        for mp, nv in ((miss_f_map, nf), (miss_g_map, ng)):
            for p, sts in mp.items():
                if nv % p == 0:
                    for ms, mt in sts:
                        mbv = _ev_mod(b, ms, p)
                        assert (_ev_mod(a, ms, p) - mt * mbv) % p != 0
        for nv, lps in ((nf, lpf), (ng, lpg)):
            rem = nv
            for p in lps:
                assert b_f < p <= bcut and p < q and _is_prime(p) and rem % p == 0
                rem //= p
            # Complete <= b_f smoothness factorization check (zero composite-remainder bypass)
            for p_sm in (2, 3):
                while rem % p_sm == 0:
                    rem //= p_sm
            d_f = 5
            while d_f * d_f <= rem and d_f <= b_f:
                while rem % d_f == 0:
                    rem //= d_f
                d_2 = d_f + 2
                if d_2 <= b_f:
                    while rem % d_2 == 0:
                        rem //= d_2
                d_f += 6
            if rem > 1:
                assert rem <= b_f and _is_prime(rem), f"Unsmooth residual factor {rem} > b_f={b_f}"
                rem = 1
            assert rem == 1
        for cs, cq, c_s, c_t, cd1 in l1ch:
            assert B0 < cq <= B1 and cd1 > 0
            _verify_ideal_toy(cs, cq, c_s, c_t)
            cbv = _ev_mod(b, c_s, cq)
            assert cbv != 0 and (_ev_mod(a, c_s, cq) - c_t * cbv) % cq == 0

    return {
        "ok": True,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "layers_bits": [lb0, lb1, lb2],
        "exp1_layer1": l1_out,
        "exp1_layer2": l2_out,
        "exp2_whole_root": exp2_out,
        "witnesses_verified": len(w4),
    }


def _unzigzag16(z: int) -> int:
    return (z >> 1) ^ -(z & 1)


def verify_w5b_prod_exp4_live(root: Path) -> dict:
    """Live verification of W5b Exp 4 (204 actual-U_BLS 381-bit ideals at W5b small balls R <= 76 <= 90,
    exact G8_T2_S32 5-stage Bareiss LLL, 4 raw 381-bit witnesses incl. f & g depth-1 divisibility)."""
    t0 = time.perf_counter()
    raw_b85 = load_s4_cohort("w5b_prod_exp4", root)
    assert isinstance(raw_b85, str) and len(raw_b85) <= 3584
    blob = lzma.decompress(base64.b85decode(raw_b85.encode("ascii")))
    mlen = struct.unpack_from("<I", blob, 0)[0]
    d = json.loads(blob[4 : 4 + mlen].decode("utf-8"))
    assert d["s"] == "h39_w5b_smallball_g8s32_exp4_v1" and int(d["u"]) == U_BLS and int(d["max_R"]) <= 90
    off = 4 + mlen
    w4 = d["w4"]
    assert len(w4) == 4
    d1_sides = set()
    w_bits = {}
    for w in w4:
        lo, hi = blob[off : off + 256], blob[off + 256 : off + 512]
        off += 512
        Bflat = [_unzigzag16(lo[k] | (hi[k] << 8)) for k in range(256)]
        Bu = [Bflat[16 * i : 16 * (i + 1)] for i in range(16)]
        q, s, t, side = int(w["q"], 16), int(w["s"], 16), int(w["t"], 16), w["sd"]
        w_bits[w["a"]] = round(math.log2(q), 2)
        assert _is_prime(q) and _ev_mod(H39, s, q) == 0
        wv = _ev_mod(W1, s, q)
        if side == "f":
            assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
        else:
            assert (pow(t, 3, q) - U_BLS * wv) % q == 0
        assert abs(_bareiss_det(Bu)) == q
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
            assert (_ev_mod(a_p, s, q) - t * _ev_mod(b_p, s, q)) % q == 0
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
            assert _is_prime(qp) and q <= (4 * qp) // 5 < qp and _ev_mod(H39, sp, qp) == 0
            wp = _ev_mod(W1, sp, qp)
            if pside == "f":
                assert (pow(tp, 9, qp) - wp * pow(tp, 6, qp) + wp * pow(tp, 3, qp) - wp) % qp == 0
            else:
                assert (pow(tp, 3, qp) - U_BLS * wp) % qp == 0
            assert (_ev_mod(ab[:8], sp, qp) - tp * _ev_mod(ab[8:], sp, qp)) % qp == 0
            assert (_ev_mod(ab[:8], s, q) - t * _ev_mod(ab[8:], s, q)) % q == 0
            assert _ev_deg72_mod(ab, pside, qp) == 0 and _ev_deg72_mod(ab, side, q) == 0
    assert d1_sides == {"f", "g"}

    nr = int(d["n_rows"])
    c0 = blob[off : off + nr]; off += nr
    _c1 = blob[off : off + nr]; off += nr
    c2_lo = blob[off : off + nr]; c2_hi = blob[off + nr : off + 2 * nr]; off += 2 * nr
    c3 = blob[off : off + nr]; off += nr
    _c4 = struct.unpack_from(f"<{nr}b", blob, off); off += nr
    _c5 = struct.unpack_from(f"<{nr}b", blob, off); off += nr
    c6 = blob[off : off + nr]; off += nr
    assert off == len(blob)

    nv = int(d["nv"])

    def _recomp(arm_code: int):
        idxs = [i for i in range(nr) if c0[i] == arm_code]
        n = len(idxs)
        ma = [(c2_lo[i] | (c2_hi[i] << 8)) / 100.0 for i in idxs]
        se = [c3[i] / 50.0 for i in idxs]
        h10 = [float(c6[i]) for i in idxs]
        mu = sum(ma) / n
        vr = sum((x - mu) ** 2 for x in ma) / (n - 1)
        vmc = sum(s * s for s in se) / n
        mh = sum(h10) / n
        vh = sum((x - mh) ** 2 for x in h10) / (n - 1)
        cv2 = (vr - vmc) / (mu * mu)
        return n, mu, min(ma), cv2, 1.0 / (1.0 + max(0.0, cv2)), vh / mh + mh / nv

    nf_r, mf_r, minf_r, cvf_r, thf_r, hsf_r = _recomp(0)
    nf_g, mf_g, minf_g, cvf_g, _, hsf_g = _recomp(1)
    ng_r, mg_r, ming_r, cvg_r, thg_r, hsg_r = _recomp(2)
    ng_g, mg_g, ming_g, cvg_g, _, hsg_g = _recomp(3)
    assert nf_r == nf_g == d["sf"]["n"] and ng_r == ng_g == d["sg"]["n"]
    assert abs(mf_r / mf_g - d["sf"]["rat"]) < 2e-3 and abs(mg_r / mg_g - d["sg"]["rat"]) < 2e-3
    assert abs(cvf_r - d["sf"]["cv2r"]) < 2e-3 and abs(cvg_r - d["sg"]["cv2r"]) < 2e-3
    assert abs(thf_r - d["sf"]["th_r"]) < 2e-3 and abs(thg_r - d["sg"]["th_r"]) < 2e-3
    assert minf_r >= 2.50 and ming_r >= 2.50 and max(cvf_r, cvf_g, cvg_r, cvg_g) <= 0.070

    # Verify exact row counts, cohort sizes (27,27,27,27,24,24,24,24), and global min/max across ALL 8 cohorts
    assert nr == 204
    all_cv2, all_n, all_min = [], [], []
    for ac in range(8):
        n_a, _, min_a, cv_a, _, _ = _recomp(ac)
        all_n.append(n_a)
        all_min.append(round(min_a, 2))
        all_cv2.append(round(cv_a, 5))
    assert all_n == [27, 27, 27, 27, 24, 24, 24, 24]
    assert min(all_min) >= 2.50 and max(all_cv2) <= 0.070

    return {
        "ok": True,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "witnesses_4_det_eq_q_and_lovasz_9_10": True,
        "witness_q_bits": w_bits,
        "d1_sides": sorted(d1_sides),
        "n_rows": nr,
        "cohort_sizes_all_8": all_n,
        "min_eq_all_8_cohorts": min(all_min),
        "max_R": int(d["max_R"]),
        "f_ratio": round(mf_r / mf_g, 5),
        "g_ratio": round(mg_r / mg_g, 5),
        "f_cv2_deb_eq": round(cvf_r, 5),
        "g_cv2_deb_eq": round(cvg_r, 5),
        "max_cv2_all_8_cohorts": max(all_cv2),
        "mean_cv2_all_8_cohorts": round(sum(all_cv2) / len(all_cv2), 5),
        "f_theta_CS": round(thf_r, 5),
        "g_theta_CS": round(thg_r, 5),
        "f_min_eq": round(minf_r, 2),
        "g_min_eq": round(ming_r, 2),
        "h_shot_10_matched": {"f_reach": round(hsf_r, 4), "f_gen": round(hsf_g, 4), "g_reach": round(hsg_r, 4), "g_gen": round(hsg_g, 4)},
    }
