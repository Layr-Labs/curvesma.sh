"""verify_bfs_highlam.py — Live pure-stdlib verifiers for W5a-Easy, Campaign 1 (Multi-Scale A/B/C), and Campaign 2 (Head B 252):
1. verify_w5a_easy_algebra_and_512_live: exact F_{p^12}^* Easy-quotient bijection Easy(t + X) == h
   on C_N \\ {1}, coprimality gcd(E, N) == 1 & gcd(c_hard, r) == 1, L(z) = E*L(A) - s*L(gamma) mod r,
   and 4 raw 381-bit Easy-quotient 48D BKZ-30 witnesses (exact Easy([N_u, X_u, 0]) == h, h^r != 1,
   exact deg-72 norm bit-length <= 2334b) + 512-target stats from s4_certs.b85["w5a_easy_bkz30_512"].
2. verify_v34_multiscale_abc_live: Campaign 1 (3 valid W5a-Easy b_0-only scales u = 34, 70, -185,
   real Stage-1/2 2-core F_* holes on f & g, 300 Exp-A orbits, 150 Exp-B genuine W5a-Easy roots,
   Exp-C held-out logit transfer u=34,70 -> u=-185, 3 node witnesses + 1 genuine u=-185 W5a-Easy
   root witness with complete rem == 1 smoothness and exact miss_f/miss_g hole checks).
3. verify_v34_headb_252_live: Campaign 2 (252 actual-U_BLS 381-bit ideals across [70, 207]b at exact
   Head B K=1 R in [31..73] <= 90, exact G8_T2_S32 5-stage Bareiss LLL, 6 raw 381-bit witnesses up
   to 206.60b, live cohort recomputation; explicitly geometric/predictor support, NOT operational counts).
"""
from __future__ import annotations

import base64
from collections import Counter
import hashlib
import json
import lzma
import math
import struct
import time
from pathlib import Path

from audit_algebra import H39, P_BLS, R_BLS, U_BLS, W1, mul_h39_z, norm_h39_z
from certify_bounds import load_s4_cohort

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
    assert len(w4) == 4 and [int(w["idx"]) for w in w4] == [0, 1, 2, 3]
    seen_wit, seen_h, w_bits = set(), set(), []
    for w in w4:
        w_idx = int(w["idx"])
        s_i = int(w["s_hex"], 16)
        R_el = [[int(x, 16) for x in blk] for blk in w["R_hex"]]
        t_el = [int(x, 16) for x in w["t_hex"]]
        h_el = [[int(x, 16) for x in blk] for blk in w["h_hex"]]
        b0_v = [int(x) for x in w["b0_vec48"]]
        assert len(b0_v) == 48 and 0 <= s_i < R_BLS
        assert len(t_el) == 4 and all(0 <= c < P for c in t_el)
        assert len(R_el) == 3 and all(len(blk) == 4 and all(0 <= c < P for c in blk) for blk in R_el)
        assert len(h_el) == 3 and all(len(blk) == 4 and all(0 <= c < P for c in blk) for blk in h_el)
        assert any(c != 0 for blk in R_el for c in blk), "R_el must be nonzero in F_{p^12}^*"
        wit_key = (s_i, tuple(tuple(blk) for blk in R_el), tuple(b0_v))
        h_key = tuple(tuple(blk) for blk in h_el)
        assert wit_key not in seen_wit and h_key not in seen_h
        seen_wit.add(wit_key)
        seen_h.add(h_key)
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
    assert len(seen_wit) == 4 and len(seen_h) == 4 and w_bits == [2279, 2315, 2302, 2323]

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


def _norm_deg72_fg_u(v16, u_val: int):
    a, b = v16[:8], v16[8:]
    a3 = mul_h39_z(mul_h39_z(a, a), a)
    b3 = mul_h39_z(mul_h39_z(b, b), b)
    wb3 = mul_h39_z(W1, b3)
    ng = abs(norm_h39_z([a3[i] - u_val * wb3[i] for i in range(8)]))
    a6, a9 = mul_h39_z(a3, a3), mul_h39_z(mul_h39_z(a3, a3), a3)
    b6, b9 = mul_h39_z(b3, b3), mul_h39_z(mul_h39_z(b3, b3), b3)
    a6b3, a3b6 = mul_h39_z(a6, b3), mul_h39_z(a3, b6)
    win = mul_h39_z(W1, [a6b3[i] - a3b6[i] + b9[i] for i in range(8)])
    nf = abs(norm_h39_z([a9[i] - win[i] for i in range(8)]))
    return nf, ng


def _verify_complete_smooth_u(n: int, pf_list, b_bound: int):
    """Complete rem == 1 trial-division smoothness verification (zero shortcuts!)."""
    assert n >= 1
    rem = n
    for p in pf_list:
        p = int(p)
        assert 2 <= p <= b_bound and _is_prime(p) and rem % p == 0
        rem //= p
    assert rem == 1, f"incomplete smoothness factorization: rem={rem} != 1"


def _check_side_ideal_eq(side: int, u_val: int, q: int, s: int, t: int):
    assert isinstance(q, int) and isinstance(s, int) and isinstance(t, int)
    assert q > 2 and _is_prime(q) and 0 <= s < q and 0 <= t < q and _ev_mod(H39, s, q) == 0
    w = _ev_mod(W1, s, q)
    assert (w * w + w + 1) % q == 0
    t3 = pow(t, 3, q)
    if side == 1:
        assert (pow(t3, 3, q) - w * (pow(t3, 2, q) - t3 + 1)) % q == 0
    else:
        assert side == 0 and (t3 - (u_val % q) * w) % q == 0


def _verify_boot_u3_witness(wb: dict, miss_f_u3: list, u3_scale: list, u3_expB_rows: list, un24, ud24):
    """Bit-exact verification of qualifying u_3 = -185 W5a-Easy b_0 lattice-vector root witness (bound to Exp B)."""
    assert un24 is not None and ud24 is not None and len(un24) == 24 and len(ud24) == 24
    U, P, R = int(wb["u"]), int(wb["p"]), int(wb["r"])
    B0_exp, B1_exp, B2_exp, Broot_exp = int(u3_scale[3]), int(u3_scale[4]), int(u3_scale[5]), int(u3_scale[6])
    v48 = wb["v48"]
    assert len(v48) == 48 and all(isinstance(x, int) for x in v48)
    assert (U, P, R) == (-185, 13507620736147, 1171316401)
    assert int(wb["B0"]) == B0_exp == (1 << 52) and int(wb["Broot"]) == Broot_exp == 6917529027641081856
    assert int(wb["root_id"]) == 14 and int(wb["idx"]) == 98284
    assert int(wb["succ_k1_low"]) == 0 and int(wb["succ_k1_high"]) == 1
    e_t = int(wb["e_t"])
    assert 1 <= e_t < R
    Nbas = [sum(un24[r][c] * v48[c] for c in range(24)) for r in range(24)]
    Xbas = [sum(ud24[r][c] * v48[24 + c] for c in range(24)) for r in range(24)]
    assert any(Nbas) and any(Xbas)
    nQ = _exact_norm_l24_48d(Nbas, Xbas)
    assert nQ > 0 and nQ.bit_length() == int(wb["nq_bits"]) == 302 and math.gcd(nQ, P) == 1
    _verify_complete_smooth_u(nQ, wb["pf_nq"], Broot_exp)
    w_pi = ((U**3 - U**2 - U) * pow(U + 1, -1, P)) % P
    h_pi = _pgcd_mod(list(H39), [(W1[0] - w_pi) % P] + [x % P for x in W1[1:]], P)
    assert len(h_pi) == 5 and h_pi[4] == 1
    h0, h1, h2, h3 = h_pi[0], h_pi[1], h_pi[2], h_pi[3]
    gp = (U * w_pi) % P
    omt = pow(gp, (P * P - 1) // 3, P)
    omt2 = (omt * omt) % P
    f4a = lambda a, b: [(a[i] + b[i]) % P for i in range(4)]
    f4s = lambda a, b: [(a[i] - b[i]) % P for i in range(4)]
    f4c = lambda a, s: [(a[i] * (s % P)) % P for i in range(4)]

    def f4m(a, b):
        c = [0] * 7
        for i in range(4):
            for j in range(4):
                c[i + j] += a[i] * b[j]
        for d in (6, 5, 4):
            v = c[d] % P
            if v:
                c[d - 1] -= v * h3
                c[d - 2] -= v * h2
                c[d - 3] -= v * h1
                c[d - 4] -= v * h0
        return [c[i] % P for i in range(4)]

    def f4i(a):
        r0, r1, t0, t1 = list(h_pi), _ptrim([x % P for x in a]), [0], [1]
        while r1 != [0]:
            if len(r0) < len(r1):
                r0, r1, t0, t1 = r1, r0, t1, t0
                continue
            rem, q, ib = list(r0), [0] * (len(r0) - len(r1) + 1), pow(r1[-1], -1, P)
            while len(rem) >= len(r1) and rem != [0]:
                d = len(rem) - len(r1)
                cc = (rem[-1] * ib) % P
                q[d] = cc
                for j, bj in enumerate(r1):
                    rem[d + j] = (rem[d + j] - cc * bj) % P
                rem = _ptrim(rem)
            r0, r1 = r1, rem
            qt = _pmul_mod(q, t1, P)
            t0, t1 = t1, _ptrim([((t0[i] if i < len(t0) else 0) - (qt[i] if i < len(qt) else 0)) % P for i in range(max(len(t0), len(qt)))])
        ic = pow(r0[0], -1, P)
        return ([(x * ic) % P for x in t0] + [0, 0, 0, 0])[:4]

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
        t0 = f4s(f4s(f4m(f4a(a1, a2), f4a(b1, b2)), v1), v2)
        t1 = f4s(f4s(f4m(f4a(a0, a1), f4a(b0, b1)), v0), v1)
        t2 = f4s(f4s(f4m(f4a(a0, a2), f4a(b0, b2)), v0), v2)
        return [f4a(v0, f4c(t0, gp)), f4a(t1, f4c(v2, gp)), f4a(t2, v1)]

    def i12(A):
        b0 = f4s(f4m(A[0], A[0]), f4c(f4m(A[1], A[2]), gp))
        b1 = f4s(f4c(f4m(A[2], A[2]), gp), f4m(A[0], A[1]))
        b2 = f4s(f4m(A[1], A[1]), f4m(A[0], A[2]))
        inm = f4i(f4a(f4m(A[0], b0), f4c(f4a(f4m(A[1], b2), f4m(A[2], b1)), gp)))
        return [f4m(b0, inm), f4m(b1, inm), f4m(b2, inm)]

    ONE12 = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

    def p12(A, e):
        assert isinstance(e, int) and e >= 0
        res, b = [list(blk) for blk in ONE12], A
        while e:
            if e & 1:
                res = m12(res, b)
            b = m12(b, b)
            e >>= 1
        return res

    def easy(A):
        B = m12([fr2(A[0]), fr2(A[1]), fr2(A[2])], i12(A))
        return m12(B, [fr2(B[0]), f4c(fr2(B[1]), omt), f4c(fr2(B[2]), omt2)])

    ypows = [[1, 0, 0, 0]]
    for _ in range(7):
        ypows.append(f4m(ypows[-1], [0, 1, 0, 0]))
    ev_pow = [f4c(ypows[ky], pow(U % P, kz, P)) for kz in range(3) for ky in range(8)]
    g0 = p12(easy([[7, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]), (P**4 - P**2 + 1) // R)
    assert g0 != ONE12 and p12(g0, R) == ONE12
    h_t = p12(g0, e_t)
    assert h_t != ONE12
    Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
    for c in range(24):
        if Nbas[c]:
            Nu = f4a(Nu, f4c(ev_pow[c], Nbas[c]))
        if Xbas[c]:
            Xu = f4a(Xu, f4c(ev_pow[c], Xbas[c]))
    assert Xu != [0, 0, 0, 0] and easy([Nu, Xu, [0, 0, 0, 0]]) == h_t
    facs = wb["factors"]
    assert isinstance(facs, list) and len(facs) == 4
    pf_cnt = Counter(int(p) for p in wb["pf_nq"])
    fac_qs = []
    for sd, q, s, t in facs:
        assert sd == 1
        _check_side_ideal_eq(1, U, q, s, t)
        w = _ev_mod(W1, s, q)
        t3 = pow(t, 3, q)
        z = (w * w * t3) % q
        Nv = sum((Nbas[8 * kz + ky] * pow(s, ky, q) * pow(z, kz, q)) % q for kz in range(3) for ky in range(8)) % q
        Dv = sum((Xbas[8 * kz + ky] * pow(s, ky, q) * pow(z, kz, q)) % q for kz in range(3) for ky in range(8)) % q
        assert (Nv + t * Dv) % q == 0
        fac_qs.append(q)
    fac_cnt = Counter(fac_qs)
    assert fac_cnt == Counter(int(p) for p in wb["pf_nq"] if int(p) > (1 << 44))
    assert all(fac_cnt[q] == pf_cnt[q] for q in fac_cnt)
    gt_b0_pf = Counter(p for p in wb["pf_nq"] if p > B0_exp)
    gt_b0_fac = Counter(q for q in fac_qs if q > B0_exp)
    assert gt_b0_fac == gt_b0_pf and sum(gt_b0_fac.values()) == 3
    n_l1 = sum(1 for q in fac_qs if B0_exp < q <= B1_exp)
    n_l2 = sum(1 for q in fac_qs if B1_exp < q <= B2_exp)
    n_l3 = sum(1 for q in fac_qs if B2_exp < q <= Broot_exp)
    assert (n_l1, n_l2, n_l3) == (0, 3, 0)
    # Bind root witness directly to first s_hi == 1 record in u = -185 Exp B (pick_pos = 11)
    first_hi = next(r for r in u3_expB_rows if r[6] == 1)
    assert first_hi[1] == 3 and first_hi[2:5] == [n_l1, n_l2, n_l3]
    assert first_hi[5] == int(wb["succ_k1_low"]) == 0 and first_hi[6] == int(wb["succ_k1_high"]) == 1
    for mp, ms, mt in miss_f_u3:
        if nQ % mp == 0:
            mw = _ev_mod(W1, ms, mp)
            mz = (mw * mw * pow(mt, 3, mp)) % mp
            Nv = sum((Nbas[8 * kz + ky] * pow(ms, ky, mp) * pow(mz, kz, mp)) % mp for kz in range(3) for ky in range(8)) % mp
            Dv = sum((Xbas[8 * kz + ky] * pow(ms, ky, mp) * pow(mz, kz, mp)) % mp for kz in range(3) for ky in range(8)) % mp
            assert (Nv + mt * Dv) % mp != 0


def _cp_lb_1sided_95(x: int, n: int, alpha: float = 0.05) -> float:
    if x <= 0 or n <= 0:
        return 0.0

    def tail(p: float) -> float:
        if p <= 0.0:
            return 0.0
        if p >= 1.0:
            return 1.0
        lp, lq, lg_n = math.log(p), math.log(1.0 - p), math.lgamma(n + 1)
        return sum(math.exp(lg_n - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * lp + (n - k) * lq) for k in range(x, n + 1))

    lo, hi = 0.0, 1.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if tail(mid) > alpha:
            hi = mid
        else:
            lo = mid
    return lo


def _mcnemar_1sided(b01: int, b10: int) -> float:
    m = b01 + b10
    if m == 0:
        return 1.0
    lg_m, lh = math.lgamma(m + 1), -m * math.log(2.0)
    return min(1.0, sum(math.exp(lg_m - math.lgamma(k + 1) - math.lgamma(m - k + 1) + lh) for k in range(b01, m + 1)))


def verify_v34_multiscale_abc_live(root: Path, tbl: dict) -> dict:
    """Live verification of Campaign 1 (3 valid W5a-Easy b_0-only scales u = 34, 70, -185, real Stage-1/2
    2-core F_* holes on f & g, 300 Exp-A disjoint C_12 orbits, 150 Exp-B genuine W5a-Easy roots,
    Exp-C held-out transfer u=34,70 -> u=-185, 3 deg-(72,24) node witnesses + 1 genuine u=-185 W5a-Easy
    root witness with complete rem == 1 smoothness and exact miss_f/miss_g hole checks)."""
    t0 = time.perf_counter()
    raw_b85 = load_s4_cohort("v34_multiscale_abc", root)
    assert isinstance(raw_b85, str) and len(raw_b85) <= 4600
    d = json.loads(lzma.decompress(base64.b85decode(raw_b85.encode("ascii"))))
    assert d["v"] == "v34_multiscale_abc_v1"
    scales = d["scales"]
    exp_scales = [
        [34, 484670737, 1335181, 1 << 45, 1 << 48, 1 << 51, 1 << 56],
        [70, 38096095357, 24005101, 1 << 49, 1 << 52, 1 << 55, 1 << 60],
        [-185, 13507620736147, 1171316401, 1 << 52, 1 << 55, 1 << 59, 6917529027641081856],
    ]
    assert scales == exp_scales
    u_to_si = {sc[0]: i for i, sc in enumerate(scales)}

    # Validate EVERY stored 2-core missing-ideal triple across all 3 scales & both sides
    exp_miss_counts = [(60, 108), (84, 96), (108, 156)]
    assert len(d["miss"]) == 3
    miss_triples = []
    for si, (exp_f, exp_g) in enumerate(exp_miss_counts):
        u_sc = scales[si][0]
        ms_map = {}
        for skey, s_int, exp_cnt in (("f", 1, exp_f), ("g", 0, exp_g)):
            seen_t = set()
            for mp, slist, tlist in d["miss"][si][skey]:
                assert isinstance(mp, int) and 2 < mp <= 1024 and _is_prime(mp)
                for ms in slist:
                    for mt in tlist:
                        _check_side_ideal_eq(s_int, u_sc, mp, ms, mt)
                        trip = (mp, ms, mt)
                        assert trip not in seen_t
                        seen_t.add(trip)
            assert len(seen_t) == exp_cnt
            ms_map[skey] = seen_t
        miss_triples.append(ms_map)

    expA_raw = d["expA"]
    assert len(expA_raw) == 300
    for r in expA_raw:
        assert isinstance(r, list) and len(r) == 6 and all(isinstance(x, int) for x in r)
        assert 0 <= r[0] <= 2 and 0 <= r[1] <= 3 and r[2] in (1, 2, 3) and r[3] > 0 and r[4] >= 0 and r[5] > 0
    expA_live = {}
    for si, sc in enumerate(scales):
        rows_s = [r for r in expA_raw if r[0] == si]
        assert len(rows_s) == 100
        arm_stats = {}
        for aid, aname in enumerate(("f_gen", "f_reach", "g_gen", "g_reach")):
            sub = [r for r in rows_s if r[1] == aid]
            assert len(sub) == 25
            mean_op = sum(r[4] for r in sub) / 25.0
            mean_pr = sum(r[5] / 100.0 for r in sub) / 25.0
            nz = sum(1 for r in sub if r[4] == 0)
            arm_stats[aname] = {
                "mean_op": round(mean_op, 4),
                "mean_pred": round(mean_pr, 4),
                "obs_over_pred": round(mean_op / mean_pr, 4) if mean_pr > 0 else 0.0,
                "n_zero": nz,
            }
        arm_stats["f_reach_over_gen"] = round(arm_stats["f_reach"]["mean_op"] / arm_stats["f_gen"]["mean_op"], 4)
        arm_stats["g_reach_over_gen"] = round(arm_stats["g_reach"]["mean_op"] / arm_stats["g_gen"]["mean_op"], 4)
        expA_live[str(sc[0])] = arm_stats

    expB_raw = d["expB"]
    assert len(expB_raw) == 150
    for r in expB_raw:
        assert isinstance(r, list) and len(r) == 16 and all(isinstance(x, int) for x in r)
        assert 0 <= r[0] <= 2 and r[1] >= 2 and r[2] >= 0 and r[3] >= 0 and r[4] >= 0 and r[1] == r[2] + r[3] + r[4]
        assert r[5] in (0, 1) and r[6] in (0, 1) and r[7] in (0, 1) and r[5] <= r[6]
    exp_b_agg = {34: (5, 13, 8, 8, 0), 70: (6, 12, 8, 6, 0), -185: (1, 6, 1, 5, 0)}
    expB_live = {}
    tot_b01, tot_b10 = 0, 0
    u3_expB_rows = []
    for si, sc in enumerate(scales):
        rows_s = [r for r in expB_raw if r[0] == si]
        if si == 2:
            u3_expB_rows = rows_s
        n = len(rows_s)
        assert n == 50
        s_lo = sum(r[5] for r in rows_s)
        s_hi = sum(r[6] for r in rows_s)
        s_k2 = sum(r[7] for r in rows_s)
        b01 = sum(1 for r in rows_s if r[5] == 0 and r[6] == 1)
        b10 = sum(1 for r in rows_s if r[5] == 1 and r[6] == 0)
        assert (s_lo, s_hi, s_k2, b01, b10) == exp_b_agg[sc[0]]
        tot_b01 += b01
        tot_b10 += b10
        expB_live[str(sc[0])] = {
            "n": n, "s_lo": s_lo, "s_hi": s_hi, "s_k2": s_k2,
            "cp95_1sided_lo": round(_cp_lb_1sided_95(s_lo, n), 5),
            "cp95_1sided_hi": round(_cp_lb_1sided_95(s_hi, n), 5),
            "b01": b01, "b10": b10, "p_mcnemar_1sided": _mcnemar_1sided(b01, b10),
        }
    assert (tot_b01, tot_b10) == (19, 0)

    s1, s2, s3 = 8.0 * math.log2(34.0), 8.0 * math.log2(70.0), 8.0 * math.log2(185.0)
    slope_ex = (s3 - s2) / (s2 - s1)
    logit = lambda p: math.log(p / (1.0 - p))
    sig = lambda z: 1.0 / (1.0 + math.exp(-z))
    expC_live = {}
    for reg, key in (("k1_low", "s_lo"), ("k1_high", "s_hi")):
        x1, n1 = expB_live["34"][key], expB_live["34"]["n"]
        x2, n2 = expB_live["70"][key], expB_live["70"]["n"]
        x3, n3 = expB_live["-185"][key], expB_live["-185"]["n"]
        z1, z2, z3 = logit((x1 + 0.5) / (n1 + 1)), logit((x2 + 0.5) / (n2 + 1)), logit((x3 + 0.5) / (n3 + 1))
        zh3 = z2 + slope_ex * (z2 - z1)
        expC_live[reg] = {
            "delta_z": round(max(0.0, zh3 - z3), 6),
            "delta_p": round(max(0.0, sig(zh3) - sig(z3)), 6),
            "z_hat_3": round(zh3, 6), "z_obs_3": round(z3, 6),
        }
    cp_hi_u3 = expB_live["-185"]["cp95_1sided_hi"]
    dz_hi = expC_live["k1_high"]["delta_z"]
    stress_1dz = sig(logit(cp_hi_u3) - dz_hi)
    stress_2dz = sig(logit(cp_hi_u3) - 2.0 * dz_hi)
    assert abs(cp_hi_u3 - 0.05357) < 1e-4 and abs(dz_hi - 0.6598) < 5e-4 and stress_1dz > 0.02

    w_nodes = d["w_node"]
    exp_wn = [(34, 1, "f_gen"), (70, 0, "g_gen"), (-185, 1, "f_gen")]
    assert len(w_nodes) == 3 and [(int(w["u"]), int(w["side"]), str(w["arm"])) for w in w_nodes] == exp_wn
    for w in w_nodes:
        u, side, q, s, t, b_cut = int(w["u"]), int(w["side"]), int(w["q"]), int(w["s"]), int(w["t"]), int(w["b_cut"])
        v16 = w["v16"]
        assert isinstance(v16, list) and len(v16) == 16 and all(isinstance(x, int) for x in v16)
        b_cut_exp = int(0.9 * q)
        assert b_cut == b_cut_exp < q
        _check_side_ideal_eq(side, u, q, s, t)
        a, b = v16[:8], v16[8:]
        assert any(a) and any(b) and (_ev_mod(a, s, q) - t * _ev_mod(b, s, q)) % q == 0
        nf, ng = _norm_deg72_fg_u(v16, u)
        if side == 1:
            assert nf % q == 0 and (nf // q) % q != 0 and ng % q != 0
            rem_f, rem_g = nf // q, ng
        else:
            assert ng % q == 0 and (ng // q) % q != 0 and nf % q != 0
            rem_f, rem_g = nf, ng // q
        _verify_complete_smooth_u(rem_f, w["pf_f"], b_cut_exp)
        _verify_complete_smooth_u(rem_g, w["pf_g"], b_cut_exp)
        si = u_to_si[u]
        for mp, ms, mt in miss_triples[si]["f"]:
            assert (_ev_mod(a, ms, mp) - mt * _ev_mod(b, ms, mp)) % mp != 0
        for mp, ms, mt in miss_triples[si]["g"]:
            assert (_ev_mod(a, ms, mp) - mt * _ev_mod(b, ms, mp)) % mp != 0

    sb = tbl["sep_best_bkz30_s32"]
    _verify_boot_u3_witness(d["w_boot"], sorted(miss_triples[2]["f"]), scales[2], u3_expB_rows, sb["UN24"], sb["UD24"])

    return {
        "ok": True,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "dropin_bytes": len(raw_b85),
        "scales_u": [34, 70, -185],
        "expA_n": 300,
        "expB_n": 150,
        "expA_live": expA_live,
        "expB_live": expB_live,
        "pooled_mcnemar_1sided": {"b01": tot_b01, "b10": tot_b10, "p_1sided": _mcnemar_1sided(tot_b01, tot_b10)},
        "expC_live": expC_live,
        "logit_stress_u3_1dz": round(stress_1dz, 5),
        "logit_stress_u3_2dz": round(stress_2dz, 5),
        "witnesses_verified": 4,
    }


def _unzigzag16(z: int) -> int:
    return (z >> 1) ^ -(z & 1)


def verify_v34_headb_252_live(root: Path) -> dict:
    """Live verification of Campaign 2 (252 actual-U_BLS 381-bit ideals across [70, 207]b at exact Head B K=1
    schedule R in [31..73] <= 90, exact G8_T2_S32 5-stage Bareiss LLL, 6 raw 381-bit witnesses up to 206.60b).
    Provides geometric & arithmetic-predictor support (NOT operational 2^80-smoothness counts)."""
    t0 = time.perf_counter()
    raw_b85 = load_s4_cohort("v34_headb_252", root)
    assert isinstance(raw_b85, str) and len(raw_b85) <= 4301
    blob = lzma.decompress(base64.b85decode(raw_b85.encode("ascii")))
    mlen = struct.unpack_from("<I", blob, 0)[0]
    d = json.loads(blob[4 : 4 + mlen].decode("utf-8"))
    assert d["s"] == "h39_v34_headb_252_fullrange_g8s32_v1" and int(d["u"]) == U_BLS
    assert d["hb"]["Bf"] == 80.0 and d["hb"]["Bg"] == 81.0 and abs(d["hb"]["omh"] - 0.0175) < 1e-12
    assert int(d["hb"]["max_R"]) == 73 and abs(float(d["hb"]["lam_min"]) - 40.08) < 1e-9 and int(d["hb"]["K"]) == 1
    assert int(d["nv"]) == 256
    expected_counts = [27, 27, 27, 27, 24, 24, 24, 24, 24, 24]
    cohort_names = [
        "f_reach", "f_gen_matched", "g_reach", "g_gen_matched",
        "f_gen_qb96", "g_gen_qb96", "f_gen_qb128", "g_gen_qb128",
        "f_hi", "g_hi",
    ]
    assert d["counts"] == expected_counts and int(d["n_rows"]) == 252
    off = 4 + mlen
    w6 = d["w6"]
    exp_w6 = [
        ("f_gen_matched", "f", 70.0, 72.0),
        ("f_reach", "f", 80.0, 110.0),
        ("g_gen_matched", "g", 70.0, 72.0),
        ("g_reach", "g", 80.0, 110.0),
        ("f_hi200", "f", 198.0, 208.0),
        ("g_hi200", "g", 198.0, 208.0),
    ]
    assert len(w6) == 6 and [(w["a"], w["sd"]) for w in w6] == [(a, sd) for a, sd, _, _ in exp_w6]
    d1_sides, hi200_sides, w_bits, seen_ideals = set(), set(), {}, set()
    for w, (exp_a, exp_sd, qb_lo, qb_hi) in zip(w6, exp_w6):
        qb_len, bw = int(w["qb"]), int(w["bw"])
        q = int.from_bytes(blob[off : off + qb_len], "little"); off += qb_len
        s = int.from_bytes(blob[off : off + qb_len], "little"); off += qb_len
        t = int.from_bytes(blob[off : off + qb_len], "little"); off += qb_len
        nbytes = (256 * bw + 7) // 8
        acc = int.from_bytes(blob[off : off + nbytes], "little"); off += nbytes
        mask = (1 << bw) - 1
        Bflat = [_unzigzag16((acc >> (k * bw)) & mask) for k in range(256)]
        Bu = [Bflat[16 * i : 16 * (i + 1)] for i in range(16)]
        side, qb = w["sd"], math.log2(q)
        assert side == exp_sd and qb_lo <= qb <= qb_hi and 0 <= s < q and 0 <= t < q
        id_key = (side, q, s, t)
        assert id_key not in seen_ideals
        seen_ideals.add(id_key)
        w_bits[exp_a] = round(qb, 2)
        if exp_a.endswith("hi200"):
            hi200_sides.add(side)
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
            qpb = int(pr["qpb"])
            qp = int.from_bytes(blob[off : off + qpb], "little"); off += qpb
            sp = int.from_bytes(blob[off : off + qpb], "little"); off += qpb
            tp = int.from_bytes(blob[off : off + qpb], "little"); off += qpb
            pside, ab = pr["sd"], pr["ab"]
            assert pside in ("f", "g") and 0 <= sp < qp and 0 <= tp < qp
            assert isinstance(ab, list) and len(ab) == 16 and all(isinstance(x, int) for x in ab)
            assert any(ab[:8]) and any(ab[8:])
            assert _is_prime(qp) and q <= (4 * qp) // 5 < qp and _ev_mod(H39, sp, qp) == 0
            wp = _ev_mod(W1, sp, qp)
            if pside == "f":
                assert (pow(tp, 9, qp) - wp * pow(tp, 6, qp) + wp * pow(tp, 3, qp) - wp) % qp == 0
            else:
                assert (pow(tp, 3, qp) - U_BLS * wp) % qp == 0
            assert (_ev_mod(ab[:8], sp, qp) - tp * _ev_mod(ab[8:], sp, qp)) % qp == 0
            assert (_ev_mod(ab[:8], s, q) - t * _ev_mod(ab[8:], s, q)) % q == 0
            assert _ev_deg72_mod(ab, pside, qp) == 0 and _ev_deg72_mod(ab, side, q) == 0
    assert len(seen_ideals) == 6 and d1_sides == {"f", "g"} and hi200_sides == {"f", "g"}

    nr = int(d["n_rows"])
    assert nr == 252
    c0 = blob[off : off + nr]; off += nr
    c2 = blob[off : off + nr]; off += nr
    c3 = blob[off : off + nr]; off += nr
    c6 = blob[off : off + nr]; off += nr
    assert off == len(blob)

    nv = int(d["nv"])
    all_ma = [c2[i] / 20.0 for i in range(nr)]
    all_se = [c3[i] / 50.0 for i in range(nr)]
    counts_10, cohort_live = [], {}
    for code, cname in enumerate(cohort_names):
        idxs = [i for i in range(nr) if c0[i] == code]
        n = len(idxs)
        counts_10.append(n)
        ma = [all_ma[i] for i in idxs]
        se = [all_se[i] for i in idxs]
        h10 = [float(c6[i]) for i in idxs]
        mu = sum(ma) / n
        vr = sum((x - mu) ** 2 for x in ma) / (n - 1)
        vmc = sum(s * s for s in se) / n
        cv2 = (vr - vmc) / (mu * mu)
        mh = sum(h10) / n
        vh = sum((x - mh) ** 2 for x in h10) / (n - 1)
        cohort_live[cname] = {"n": n, "mean": round(mu, 4), "min": round(min(ma), 2), "cv2": round(cv2, 5), "hshot": round(vh / mh + mh / nv, 4)}
    assert counts_10 == expected_counts
    gmin_live = min(all_ma)
    assert gmin_live >= 2.05 and abs(gmin_live - d["gmin_eq"]) < 0.03
    assert cohort_live["f_hi"]["min"] >= 4.50 and cohort_live["g_hi"]["min"] >= 4.50
    assert cohort_live["f_hi"]["cv2"] <= 0.0344 and cohort_live["g_hi"]["cv2"] <= 0.0344
    assert abs(cohort_live["f_reach"]["mean"] / cohort_live["f_gen_matched"]["mean"] - d["sf"]["rat"]) < 2e-3
    assert abs(cohort_live["g_reach"]["mean"] / cohort_live["g_gen_matched"]["mean"] - d["sg"]["rat"]) < 2e-3
    assert abs(cohort_live["f_reach"]["cv2"] - d["sf"]["cv2r"]) < 2e-3
    assert abs(cohort_live["g_reach"]["cv2"] - d["sg"]["cv2r"]) < 2e-3
    assert abs(cohort_live["f_hi"]["cv2"] - d["shi"]["f_cv2"]) < 2e-3
    assert abs(cohort_live["g_hi"]["cv2"] - d["shi"]["g_cv2"]) < 2e-3
    assert abs(cohort_live["f_hi"]["min"] - d["shi"]["f_min"]) < 0.03
    assert abs(cohort_live["g_hi"]["min"] - d["shi"]["g_min"]) < 0.03

    return {
        "ok": True,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "scope": "geometric_and_arithmetic_predictor_support_not_operational_counts",
        "primality_check": "7-base Miller-Rabin strong probable-prime (>64b q)",
        "witnesses_6_det_eq_q_and_lovasz_9_10": True,
        "witness_q_bits": w_bits,
        "d1_sides": sorted(d1_sides),
        "hi200_sides": sorted(hi200_sides),
        "n_rows": nr,
        "cohort_counts_10": counts_10,
        "global_min_eq_all252_quantized": round(gmin_live, 2),
        "global_min_eq_all252_offline_exact": float(d["gmin_eq"]),
        "f_ratio": round(cohort_live["f_reach"]["mean"] / cohort_live["f_gen_matched"]["mean"], 5),
        "g_ratio": round(cohort_live["g_reach"]["mean"] / cohort_live["g_gen_matched"]["mean"], 5),
        "f_hi_cv2": cohort_live["f_hi"]["cv2"],
        "g_hi_cv2": cohort_live["g_hi"]["cv2"],
        "f_hi_min_eq_quantized": cohort_live["f_hi"]["min"],
        "g_hi_min_eq_quantized": cohort_live["g_hi"]["min"],
        "f_hi_min_eq_offline_exact": float(d["shi"]["f_min"]),
        "g_hi_min_eq_offline_exact": float(d["shi"]["g_min"]),
        "max_cv2_all_10_cohorts": max(v["cv2"] for v in cohort_live.values()),
    }
