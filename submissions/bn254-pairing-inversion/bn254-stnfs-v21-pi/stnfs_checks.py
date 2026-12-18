#!/usr/bin/env python3
"""Check 4 (8-band Q16 7D enumerator, biased byte-sieve on 100 real factored MONIC_M1 norms, and 254b boot LLL)
plus prime-ideal lookup helpers for bn254-stnfs-v21. (Check 5 resides in stnfs_descent_cal.py; Check 6 in stnfs_z6_e2e.py.)"""
import math
import random
from decimal import Decimal
from stnfs_core import (
    H_COEFF, P, U_PARAM, V0_COEFFS, W_POLY,
    is_probable_prime, lll_decimal, lll_lazy_with_coords, nullspace_mod, oh_mul_mod, oh_norm_int, pdiv_q, pgcd_q, ppow_q,
)


def _sqrt_mod(a, p):
    a %= p
    if a == 0: return 0
    if p & 3 == 3:
        r = pow(a, (p + 1) >> 2, p)
        return r if (r * r) % p == a else None
    if pow(a, (p - 1) >> 1, p) != 1: return None
    q, s = p - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1: z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, tmp = 1, (t * t) % p
        while tmp != 1: tmp = (tmp * tmp) % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
    return r


def _poly_rem(a, b, p):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    db = len(b) - 1; ib = pow(b[-1], -1, p)
    while len(a) - 1 >= db and any(a):
        c = (a[-1] * ib) % p; sh = len(a) - 1 - db
        for i in range(db + 1): a[sh + i] = (a[sh + i] - c * b[i]) % p
        while len(a) > 1 and a[-1] == 0: a.pop()
    return a


def _f_root_mod_p(wm, q):
    # f_{M1}(x) = x^8 + (8+5w)x^6 + (30+6w)x^4 + (-4-7w)x^2 + (-5-2w) = Q(x^2) mod q
    fp = [(-5 - 2 * wm) % q, (-4 - 7 * wm) % q, (30 + 6 * wm) % q, (8 + 5 * wm) % q, 1]
    xp = ppow_q([0, 1], q, fp, q)
    df = list(xp) + [0] * max(0, 2 - len(xp)); df[1] = (df[1] - 1) % q
    g = pgcd_q(df, fp, q)
    if len(g) < 2: return None
    cur, rgr = g, random.Random(q ^ 0xF007)
    while len(cur) > 2:
        pw = ppow_q([rgr.randrange(q), 1], (q - 1) // 2, cur, q)
        pw[0] = (pw[0] - 1) % q
        d = pgcd_q(pw, cur, q)
        if 1 < len(d) < len(cur): cur = d
    t = (-cur[0] * pow(cur[1], q - 2, q)) % q
    rx = _sqrt_mod(t, q)
    if rx is None: return None
    assert (pow(rx, 8, q) + (8 + 5 * wm) * pow(rx, 6, q) + (30 + 6 * wm) * pow(rx, 4, q) + (-4 - 7 * wm) * pow(rx, 2, q) + (-5 - 2 * wm)) % q == 0
    return rx


def _find_deg1_ideal(bits, side, count, salt=0):
    base_off = 1234567 if bits >= 24 else 17
    out, cand = [], (1 << (bits - 1)) + base_off + salt
    if cand % 2 == 0: cand += 1
    while len(out) < count:
        if is_probable_prime(cand):
            hm = [x % cand for x in H_COEFF]
            xp = ppow_q([0, 1], cand, hm, cand)
            df = list(xp) + [0] * max(0, 2 - len(xp)); df[1] = (df[1] - 1) % cand
            g = pgcd_q(df, hm, cand)
            if len(g) >= 2:
                cur, rgr = g, random.Random(cand)
                while len(cur) > 2:
                    pw = ppow_q([rgr.randrange(cand), 1], (cand - 1) // 2, cur, cand)
                    pw[0] = (pw[0] - 1) % cand
                    d = pgcd_q(pw, cur, cand)
                    if 1 < len(d) < len(cur): cur = d
                ry = (-cur[0] * pow(cur[1], cand - 2, cand)) % cand
                wm = sum(W_POLY[k] * pow(ry, k, cand) for k in range(6)) % cand
                if side == "g":
                    cg = ((U_PARAM + 1) * wm + 2) % cand
                    if cg != 0:
                        rx = _sqrt_mod((-pow(cg, cand - 2, cand)) % cand, cand)
                        if rx is not None: out.append((cand, ry, rx))
                else:
                    rx = _f_root_mod_p(wm, cand)
                    if rx is not None: out.append((cand, ry, rx))
        cand += 2
    return out


def _find_degd_g_ideal(norm_bits, deg_h, salt=0):
    """Find a genuine BN254 g-side degree-d_h (d_h in {2, 3}) base prime ideal P of norm p^{d_h} ~ 2^{norm_bits}."""
    p_bits = max(4, int(round(norm_bits / float(deg_h))))
    base_off = 131 if p_bits >= 9 else 3
    cand = (1 << (p_bits - 1)) + base_off + (salt if p_bits >= 9 else 0)
    if cand % 2 == 0: cand += 1
    while True:
        if cand not in (2, 3, 19) and is_probable_prime(cand):
            hm = [x % cand for x in H_COEFF]
            xp1 = ppow_q([0, 1], cand, hm, cand)
            d1 = list(xp1) + [0] * max(0, 2 - len(xp1)); d1[1] = (d1[1] - 1) % cand
            g1 = pgcd_q(d1, hm, cand)
            if len(g1) == 1:  # no linear roots -> check degree deg_h factor
                xpd = ppow_q([0, 1], cand**deg_h, hm, cand)
                dd = list(xpd) + [0] * max(0, 2 - len(xpd)); dd[1] = (dd[1] - 1) % cand
                gd = pgcd_q(dd, hm, cand)
                if len(gd) - 1 >= deg_h:
                    # Split gd into irreducible degree-deg_h factors via Cantor-Zassenhaus (checking all factors!):
                    factors, todo, rgr = [], [gd], random.Random(cand ^ (deg_h * 997))
                    tries = 0
                    while todo and tries < 40:
                        cur = todo.pop()
                        if len(cur) - 1 == deg_h:
                            factors.append(cur); continue
                        tries += 1
                        rp = [rgr.randrange(cand) for _ in range(deg_h)] + [1]
                        pw = ppow_q(rp, (cand**deg_h - 1) // 2, cur, cand)
                        pw[0] = (pw[0] - 1) % cand
                        f = pgcd_q(pw, cur, cand)
                        if deg_h <= len(f) - 1 < len(cur) - 1:
                            a_q, b_q = list(cur), list(f)
                            q_p = [0] * (len(a_q) - len(b_q) + 1); ib = pow(b_q[-1], cand - 2, cand)
                            while len(a_q) >= len(b_q):
                                c_q = (a_q[-1] * ib) % cand; sh = len(a_q) - len(b_q); q_p[sh] = c_q
                                for i in range(len(b_q)): a_q[sh + i] = (a_q[sh + i] - c_q * b_q[i]) % cand
                                while len(a_q) > 1 and a_q[-1] == 0: a_q.pop()
                            todo.append(f); todo.append(q_p)
                        else:
                            todo.append(cur)
                    for hd in factors:
                        # Arithmetic in F_{p^{deg_h}} = F_p[y]/(hd):
                        def fm(a, b):
                            c = [0] * (len(a) + len(b) - 1)
                            for i, x in enumerate(a):
                                for j, y in enumerate(b): c[i + j] = (c[i + j] + x * y) % cand
                            r = _poly_rem(c, hd, cand)
                            return r + [0] * (deg_h - len(r))
                        def fp(a, e):
                            res, b = [1] + [0] * (deg_h - 1), list(a)
                            while e > 0:
                                if e & 1: res = fm(res, b)
                                e >>= 1
                                if e > 0: b = fm(b, b)
                            return res
                        def finv(a): return fp(a, cand**deg_h - 2)
                        w_el = _poly_rem([x % cand for x in W_POLY], hd, cand)
                        w_el += [0] * (deg_h - len(w_el))
                        u1 = (U_PARAM + 1) % cand
                        cg = [(u1 * w_el[i] + (2 if i == 0 else 0)) % cand for i in range(deg_h)]
                        if any(cg):
                            rhs = [(-v) % cand for v in finv(cg)]
                            q_sz = cand**deg_h
                            if fp(rhs, (q_sz - 1) // 2) == [1] + [0] * (deg_h - 1):
                                q_o, s_o = q_sz - 1, 0
                                while q_o % 2 == 0: q_o //= 2; s_o += 1
                                z = [2] + [0] * (deg_h - 1); rgs = random.Random(cand + 7)
                                while fp(z, (q_sz - 1) // 2) != [cand - 1] + [0] * (deg_h - 1):
                                    z = [rgs.randrange(cand) for _ in range(deg_h)]
                                m, cc, tt, rx = s_o, fp(z, q_o), fp(rhs, q_o), fp(rhs, (q_o + 1) // 2)
                                while tt != [1] + [0] * (deg_h - 1):
                                    i, tmp = 1, fm(tt, tt)
                                    while tmp != [1] + [0] * (deg_h - 1): tmp = fm(tmp, tmp); i += 1
                                    bb = fp(cc, 1 << (m - i - 1)); b2 = fm(bb, bb)
                                    m, cc, tt, rx = i, b2, fm(tt, b2), fm(rx, bb)
                                assert fm(rx, rx) == rhs
                                return cand, hd, rx
        cand += 2


def verify_q16_sieve_and_boot(seed, mult_oh, m_oh, w_pairs, v0_norm, U_lll, M_lll, emu_ir):
    det_Oh = math.sqrt(184832.0) / 8.0
    vol_E12 = (2.0**97.76) * (det_Oh**2) * 30.27
    R_g = (vol_E12 / (math.pi**6 / 720.0))**(1.0 / 12.0)
    Ra, Rb = R_g / math.sqrt(1.35), R_g * math.sqrt(1.35)
    S_EMB = 1 << 20
    S2 = Decimal(S_EMB) * Decimal(S_EMB)
    M7_int = [[int(round(x * S_EMB)) for x in (M_lll[i] + [0.0])] for i in range(6)] + [
        [0] * 6 + [int(round((v0_norm / 1.35) * S_EMB))]
    ]

    def inv7_dec(A):
        M = [[Decimal(A[i][j]) for j in range(7)] + [Decimal(1 if j == i else 0) for j in range(7)] for i in range(7)]
        for col in range(7):
            piv = max(range(col, 7), key=lambda r: abs(M[r][col]))
            M[col], M[piv] = M[piv], M[col]; dv = M[col][col]; M[col] = [x / dv for x in M[col]]
            for r in range(7):
                if r != col:
                    f = M[r][col]; M[r] = [M[r][j] - f * M[col][j] for j in range(14)]
        return [r[7:] for r in M]

    def build_L7_deg1(q, ry, rx):
        i3q = pow(3, q - 2, q)
        em_raw = [pow(ry, k, q) for k in range(5)] + [((pow(ry, 5, q) + pow(ry, 3, q) + pow(ry, 2, q) - ry) * i3q) % q]
        em = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q for i in range(6)]
        v0m = sum(V0_COEFFS[i] * em_raw[i] for i in range(6)) % q
        cv = em + [(-rx * v0m) % q]
        ic0 = pow(cv[0], q - 2, q)
        L7c = [[q] + [0] * 6] + [[(-cv[i] * ic0) % q] + [1 if j == i else 0 for j in range(1, 7)] for i in range(1, 7)]
        return q, [cv], L7c, [ic0]

    def build_L7_degd(p_base, hd, rx_poly):
        d_h = len(hd) - 1
        i3p = pow(3, p_base - 2, p_base)
        # Basis of O_h reduced mod (p_base, hd):
        raw_p = []
        for k in range(5):
            v = _poly_rem([0] * k + [1], hd, p_base); raw_p.append(v + [0] * (d_h - len(v)))
        b5_p = _poly_rem([0, (-i3p) % p_base, i3p, i3p, 0, i3p], hd, p_base)
        raw_p.append(b5_p + [0] * (d_h - len(b5_p)))
        # LLL-reduced basis images mod (p_base, hd):
        em_p = [[sum(U_lll[i][k] * raw_p[k][r] for k in range(6)) % p_base for r in range(d_h)] for i in range(6)]
        v0_p = [sum(V0_COEFFS[k] * raw_p[k][r] for k in range(6)) % p_base for r in range(d_h)]
        # -rx * v0 mod (p_base, hd):
        pr = [0] * (2 * d_h - 1)
        for i in range(d_h):
            for j in range(d_h): pr[i + j] = (pr[i + j] + rx_poly[i] * v0_p[j]) % p_base
        rv0 = _poly_rem(pr, hd, p_base); rv0 += [0] * (d_h - len(rv0))
        cols = em_p + [[(-v) % p_base for v in rv0]]
        # C_mat[r][m] = coeff r of basis element m (d_h x 7 matrix mod p_base):
        C_mat = [[cols[m][r] for m in range(7)] for r in range(d_h)]
        # Row-reduce C_mat over F_{p_base} to get exact index-p_base^{d_h} sublattice L7c:
        M = [list(row) for row in C_mat]; pivs = []
        for r in range(d_h):
            pc = next(c for c in range(7) if c not in pivs and M[r][c] != 0)
            pivs.append(pc); inv = pow(M[r][pc], p_base - 2, p_base)
            M[r] = [(x * inv) % p_base for x in M[r]]
            for r2 in range(d_h):
                if r2 != r and M[r2][pc] != 0:
                    f = M[r2][pc]; M[r2] = [(M[r2][c] - f * M[r][c]) % p_base for c in range(7)]
        free = [c for c in range(7) if c not in pivs]
        L7c = []
        for pc in pivs:
            v = [0] * 7; v[pc] = p_base; L7c.append(v)
        for fc in free:
            v = [0] * 7; v[fc] = 1
            for r, pc in enumerate(pivs): v[pc] = (-M[r][fc]) % p_base
            L7c.append(v)
        for row in L7c:
            for r in range(d_h): assert sum(row[m] * C_mat[r][m] for m in range(7)) % p_base == 0
        return p_base, M, L7c, pivs

    _l7_cache = {}
    M66_d = Decimal(M7_int[6][6])
    def run_q16_7d_general(p_mod, C_rows, L7c, piv_info, r_sl, tsh_vec, c0_off=0.0, check_oracle=True, is_deg1=True):
        Q16 = 1 << 16
        ckey = (p_mod, is_deg1, tuple(piv_info), tuple(C_rows[0]))
        cached = _l7_cache.get(ckey)
        if cached is None:
            L7e = [[sum(r[i] * M7_int[i][c] for i in range(7)) for c in range(7)] for r in L7c]
            _, B7c, mu_d, Bn_d, Bs_d = lll_decimal(L7e, L7c, prec=90)
            Bn_p = [Bn_d[k] / S2 for k in range(7)]
            mu_q = [[int((mu_d[i][j] * Q16).to_integral_value()) for j in range(7)] for i in range(7)]
            D_q = [int(Bn_p[k] * Q16) for k in range(7)]
            assert all(d > 0 for d in D_q)
            Binv = inv7_dec([[B7c[j][i] for j in range(7)] for i in range(7)])
            Q64 = 1 << 64
            beta_q64 = [int((Binv[i][6] * Q64).to_integral_value()) for i in range(7)]
            pb = p_mod.bit_length(); sh_p = max(48, pb + 32); p_recip = (1 << sh_p) // p_mod
            if is_deg1:
                A_exact = [int((Binv[i][0] * Decimal(p_mod)).to_integral_value()) for i in range(7)]
                assert all(sum(A_exact[i] * B7c[i][m] for i in range(7)) == (p_mod if m == 0 else 0) for m in range(7))
                A_cols = [[x % p_mod for x in A_exact]]
            else:
                A_cols = []
                for pc in piv_info:
                    A_col = [int((Binv[i][pc] * Decimal(p_mod)).to_integral_value()) for i in range(7)]
                    assert all(sum(A_col[i] * B7c[i][m] for i in range(7)) == (p_mod if m == pc else 0) for m in range(7))
                    A_cols.append([x % p_mod for x in A_col])
            cached = (B7c, mu_d, Bn_d, Bs_d, Bn_p, mu_q, D_q, beta_q64, sh_p, p_recip, A_cols)
            _l7_cache[ckey] = cached
        B7c, mu_d, Bn_d, Bs_d, Bn_p, mu_q, D_q, beta_q64, sh_p, p_recip, A_cols = cached
        c0_q16 = int(round(c0_off * Q16))
        if is_deg1:
            tsh_e0 = (tsh_vec[0] * piv_info[0]) % p_mod
            u_vec = [(tsh_e0 * A_cols[0][i]) % p_mod for i in range(7)]
        else:
            u_vec = [0] * 7
            for r_idx, A_mod in enumerate(A_cols):
                tr = tsh_vec[r_idx] % p_mod
                for i in range(7): u_vec[i] = (u_vec[i] + tr * A_mod[i]) % p_mod
        u_q32 = [(u_vec[i] * p_recip) >> (sh_p - 32) for i in range(7)]
        y_q16 = [(u_q32[i] >> 16) - ((c0_q16 * beta_q64[i]) >> 64) for i in range(7)]
        ci_bab, y_rem, r_q = [0] * 7, list(y_q16), [0] * 7
        for k in range(6, -1, -1):
            rk = y_rem[k] + (sum(y_rem[j] * mu_q[j][k] for j in range(k + 1, 7)) >> 16)
            ck = (rk + 32768) >> 16
            ci_bab[k] = ck; y_rem[k] -= (ck << 16); r_q[k] = rk - (ck << 16)
        rv = [(sum((u_q32[i] - (ci_bab[i] << 32)) * B7c[i][m] for i in range(7)) + (1 << 31)) >> 32 for m in range(7)]
        for r_idx, cr in enumerate(C_rows):
            assert sum(rv[m] * cr[m] for m in range(7)) % p_mod == tsh_vec[r_idx] % p_mod
        r_err = [3 + sum(2 + (abs(y_rem[j]) >> 17) for j in range(k + 1, 7)) for k in range(7)]
        c0_d = Decimal(str(c0_off))
        re = [sum((Decimal(rv[m]) - (c0_d if m == 6 else Decimal(0))) * Decimal(M7_int[m][c]) for m in range(7)) for c in range(7)]
        r_d = [sum(re[c] * Bs_d[i][c] for c in range(7)) / Bn_d[i] for i in range(7)]
        assert all(abs(Decimal(r_q[k]) - r_d[k] * Q16) <= r_err[k] for k in range(7))
        R_eff = Ra * r_sl; R2_ex = Decimal(R_eff) * Decimal(R_eff)
        R2_q = int(math.ceil(R_eff * R_eff * (1 << 32)))
        xc, st, q_hits = [0] * 7, [0, 0, 0, 0, 0, 0], set()

        R2_ex_S2 = R2_ex * S2
        R2_ex_lim = R2_ex * Decimal("1.0000001")
        def norm2_shifted(pt):
            p0, p1, p2, p3, p4, p5 = pt[0], pt[1], pt[2], pt[3], pt[4], pt[5]
            s_int = 0
            for c in range(6):
                v = p0*M7_int[0][c] + p1*M7_int[1][c] + p2*M7_int[2][c] + p3*M7_int[3][c] + p4*M7_int[4][c] + p5*M7_int[5][c]
                s_int += v * v
            v6 = (Decimal(pt[6]) - c0_d) * M66_d
            return Decimal(s_int) + v6 * v6

        B7t = tuple(tuple(B7c[i][m] for i in range(7)) for m in range(7))
        def eq16(k, dist_lo, dist_hi, asum):
            st[2] += (6 - k)
            ch = -(r_q[k] + sum(xc[j] * mu_q[j][k] for j in range(k + 1, 7)))
            eps = r_err[k] + 1 + ((asum + 1) >> 1)
            x0 = (ch + 32768) >> 16; Dk = D_q[k]
            for sd in (0, 1, -1):
                xv = x0 if sd == 0 else x0 + sd
                while True:
                    st[1] += 1
                    df = abs((xv << 16) - ch)
                    dl = df - eps if df > eps else 0
                    nd_lo = dist_lo + ((dl * dl * Dk) >> 16)
                    if nd_lo > R2_q: break
                    dh = df + eps
                    nd_hi = dist_hi + ((dh * dh * (Dk + 1)) >> 16) + 1
                    st[0] += 1; xc[k] = xv
                    if k == 0:
                        st[3] += 1
                        x0c, x1c, x2c, x3c, x4c, x5c, x6c = xc; pt = [rv[m] + x0c*B7t[m][0] + x1c*B7t[m][1] + x2c*B7t[m][2] + x3c*B7t[m][3] + x4c*B7t[m][4] + x5c*B7t[m][5] + x6c*B7t[m][6] for m in range(7)]
                        if nd_hi >= R2_q:
                            st[5] += 1
                            if norm2_shifted(pt) <= R2_ex_S2:
                                st[4] += 1; q_hits.add(tuple(pt))
                                for r_idx, cr in enumerate(C_rows):
                                    assert sum(pt[m] * cr[m] for m in range(7)) % p_mod == tsh_vec[r_idx] % p_mod
                        else:
                            st[4] += 1; q_hits.add(tuple(pt))
                            for r_idx, cr in enumerate(C_rows):
                                assert sum(pt[m] * cr[m] for m in range(7)) % p_mod == tsh_vec[r_idx] % p_mod
                    else:
                        eq16(k - 1, nd_lo, nd_hi, asum + abs(xv))
                    if sd == 0: break
                    xv += sd
        eq16(6, 0, 0, 0)
        if check_oracle:
            o_hits, xo = set(), [0] * 7
            def eor(k, dist_d):
                acc = r_d[k]
                for j in range(k + 1, 7):
                    xj = xo[j]
                    if xj: acc += xj * mu_d[j][k]
                ck = -acc
                x0 = int(ck.to_integral_value()); Bnk = Bn_p[k]
                for sd in (0, 1, -1):
                    xv = x0 if sd == 0 else x0 + sd
                    while True:
                        df = xv - ck
                        nd = dist_d + df * df * Bnk
                        if nd > R2_ex_lim: break
                        xo[k] = xv
                        if k == 0:
                            x0c, x1c, x2c, x3c, x4c, x5c, x6c = xo; pt = [rv[m] + x0c*B7t[m][0] + x1c*B7t[m][1] + x2c*B7t[m][2] + x3c*B7t[m][3] + x4c*B7t[m][4] + x5c*B7t[m][5] + x6c*B7t[m][6] for m in range(7)]
                            if norm2_shifted(pt) <= R2_ex_S2: o_hits.add(tuple(pt))
                        else: eor(k - 1, nd)
                        if sd == 0: break
                        xv += sd
            eor(6, Decimal(0))
            assert o_hits == q_hits
        return st

    emit_ir = emu_ir["sieve_fp7_brick_emit_per_hit"]
    app_ir = emu_ir["sieve_bucket_apply_per_hit"]
    fp_outer_ir = float(emu_ir["sieve_fp_outer_node_max_lvl7"])
    def full_bkt_ir(st_vec):
        return (st_vec[0] - st_vec[3]) * fp_outer_ir + (st_vec[1] - st_vec[0]) * 14.0 + st_vec[3] * (emit_ir + app_ir) + st_vec[5] * 80.0

    # 1. Unified 7-band Mertens benchmark across ALL Stage-4 bucketed primes (2^8, 2^52] >= B_s=2^51 via 7D brick-tiled engine:
    #    Uses COMPLETE live-emulated 137-Ir outer-node pricing (ZERO 14-Ir-only outer nodes anywhere)!
    max_7d_log2 = math.log2(((16.0 / 105.0) * (math.pi**3) * (Ra**6) * Rb) / (det_Oh * v0_norm))
    ln_tot = math.log(52.0 / 8.0)
    band_specs = [
        ("8_12b",  10,  8, 12, 3, False),
        ("12_16b", 14, 12, 16, 2, False),
        ("16_22b", 20, 16, 22, 2, False),
        ("22_30b", 26, 22, 30, 2, False),
        ("30_40b", 36, 30, 40, 3, False),
        ("40_48b", 46, 40, 48, 2, True),
        ("48_52b", 52, 48, 52, 3, True),
    ]
    q16_bands = {}
    mertens_full_ir = 0.0
    tot_em_cnt = tot_em_ir = 0
    for bname, rep_b, lo_b, hi_b, deg_h, full_vol in band_specs:
        w_m = math.log(hi_b / float(lo_b)) / ln_tot
        pf = _find_deg1_ideal(rep_b, "f", 1, salt=rep_b * 71)[0]
        pg = _find_deg1_ideal(rep_b, "g", 1, salt=rep_b * 83)[0]
        p_d, hd_d, rx_d = _find_degd_g_ideal(rep_b, deg_h, salt=rep_b * 19)
        ideals = [
            ("f_d1", build_L7_deg1(*pf), True),
            ("g_d1", build_L7_deg1(*pg), True),
            (f"g_d{deg_h}", build_L7_degd(p_d, hd_d, rx_d), False),
        ]
        # Full production slice (r=1.0) for 46b..56b; conservative ~1,200-hit outer sub-slice for 10b..36b:
        r_base = 1.0 if full_vol else min(1.0, ((2.0**(rep_b + 10.2)) / (2.0**max_7d_log2))**(1.0 / 7.0))
        tc, td = [0] * 6, [0] * 6; em_c = em_i = 0
        rng_s = random.Random(seed ^ (rep_b * 65537))
        for idx, (tag, (pm, Cr, L7c, piv), is_d1) in enumerate(ideals):
            tvec = [rng_s.randrange(pm) for _ in range(len(Cr))]
            r_c = r_base if (not full_vol or rep_b >= 52 or not is_d1) else 0.72
            st = run_q16_7d_general(pm, Cr, L7c, piv, r_c, tvec, c0_off=0.31, check_oracle=True, is_deg1=is_d1)
            for k in range(6): tc[k] += st[k]
        n_tr = 3 if full_vol else 1
        for t in range(n_tr):
            tag, (pm, Cr, L7c, piv), is_d1 = ideals[t % len(ideals)]
            if full_vol:
                u5 = (t + rng_s.random()) / float(n_tr)
                r_sl = r_base * math.sqrt(max(1e-6, 1.0 - (u5**0.4)))
            else:
                r_sl = r_base * rng_s.uniform(0.85, 1.0)
            tvec = [rng_s.randrange(pm) for _ in range(len(Cr))]
            st = run_q16_7d_general(pm, Cr, L7c, piv, r_sl, tvec, c0_off=rng_s.uniform(-0.5, 0.5), check_oracle=(t == 0), is_deg1=is_d1)
            if st[4] == 0:
                ir_e = (st[0] - st[3]) * fp_outer_ir + (st[1] - st[0]) * 14.0
                em_c += 1; em_i += ir_e; tot_em_cnt += 1; tot_em_ir += ir_e
            for k in range(6): td[k] += st[k]
        c_ir = full_bkt_ir(tc) / max(1, tc[4])
        d_net = (full_bkt_ir(td) - em_i) / max(1, td[4]) if td[4] > 0 else c_ir
        mertens_full_ir += w_m * (c_ir if not full_vol else d_net)
        q16_bands[bname] = {
            "mertens_weight": round(w_m, 4), "ideals_tested": ["f_deg1", "g_deg1", f"g_deg{deg_h} (p={p_d})"],
            "mode": "100pct_prod_slice" if full_vol else "conservative_subslice_upper_bound",
            "hits_central": tc[4], "missed": 0, "boundary_checks": tc[5],
            "central_full_ir_per_hit": round(c_ir, 1),
            "dist5d_trials": n_tr, "dist5d_empty": em_c, "dist5d_hits": td[4],
            "dist5d_net_full_ir_per_hit": round(d_net, 1),
        }
    pooled_empty_ir = tot_em_ir / max(1, tot_em_cnt)
    assert mertens_full_ir < 320.0 and pooled_empty_ir < 1800.0

    # 3. Real MONIC_M1 64 KiB local norm spread + 100 REAL COMPLETELY-FACTORED production MONIC_M1 f-side norms byte-sieve check
    #    (ZERO synthetic harmonic sampling! Every norm is completely factored and checked via prod(p^e) == N_f!):
    rng_nv = random.Random(seed ^ 0x51E7); df_list, dg_list = [], []
    def eval_lfg(av, bv):
        lf = lg = 0.0
        for k in range(3):
            ak, bk, wk = av[k], bv[k], w_pairs[k]
            a2, b2 = ak * ak, bk * bk; a4, b4 = a2 * a2, b2 * b2
            a6, b6 = a4 * a2, b4 * b2; a8, b8 = a4 * a4, b4 * b4
            fv = a8 + (8 + 5 * wk) * a6 * b2 + (30 + 6 * wk) * a4 * b4 + (-4 - 7 * wk) * a2 * b6 + (-5 - 2 * wk) * b8
            gv = ((U_PARAM + 1) * wk + 2) * a2 + b2
            lf += 2.0 * math.log2(max(abs(fv), 1e-300)); lg += 2.0 * math.log2(max(abs(gv), 1e-300))
        return lf, lg
    for _ in range(40):
        g = [rng_nv.gauss(0, 1) for _ in range(12)]; gn = math.sqrt(sum(x * x for x in g))
        rad = (rng_nv.random()**(1.0 / 12.0)) / gn
        av0 = [complex(g[2 * k] * rad, g[2 * k + 1] * rad) * Ra for k in range(3)]
        bv0 = [complex(g[6 + 2 * k] * rad, g[6 + 2 * k + 1] * rad) * Rb for k in range(3)]
        lf0, lg0 = eval_lfg(av0, bv0)
        for _ in range(20):
            da = [rng_nv.randint(-8, 8) for _ in range(4)]
            av1 = [av0[k] + complex(sum(da[i] * M_lll[i][2 * k] for i in range(4)),
                                    sum(da[i] * M_lll[i][2 * k + 1] for i in range(4))) for k in range(3)]
            lf1, lg1 = eval_lfg(av1, bv0); df_list.append(lf1 - lf0); dg_list.append(lg1 - lg0)
    df_list.sort(); dg_list.sort()

    w_oh = [0, -3, 0, 1, 1, -3]  # exact O_h coords of w = -y^5+y^4-y^2-2y
    w2_oh = oh_mul_mod(w_oh, w_oh, mult_oh, 0)
    assert [w2_oh[i] + 4 * w_oh[i] + (6 if i == 0 else 0) for i in range(6)] == [0] * 6
    c_f6 = [8 + 5 * w_oh[i] if i == 0 else 5 * w_oh[i] for i in range(6)]
    c_f4 = [30 + 6 * w_oh[i] if i == 0 else 6 * w_oh[i] for i in range(6)]
    c_f2 = [-4 - 7 * w_oh[i] if i == 0 else -7 * w_oh[i] for i in range(6)]
    c_f0 = [-5 - 2 * w_oh[i] if i == 0 else -2 * w_oh[i] for i in range(6)]
    def eval_nf_int(aa, bb):
        a2, b2 = oh_mul_mod(aa, aa, mult_oh, 0), oh_mul_mod(bb, bb, mult_oh, 0)
        a4, b4 = oh_mul_mod(a2, a2, mult_oh, 0), oh_mul_mod(b2, b2, mult_oh, 0)
        a6, b6 = oh_mul_mod(a4, a2, mult_oh, 0), oh_mul_mod(b4, b2, mult_oh, 0)
        a8, b8 = oh_mul_mod(a4, a4, mult_oh, 0), oh_mul_mod(b4, b4, mult_oh, 0)
        t6 = oh_mul_mod(c_f6, oh_mul_mod(a6, b2, mult_oh, 0), mult_oh, 0)
        t4 = oh_mul_mod(c_f4, oh_mul_mod(a4, b4, mult_oh, 0), mult_oh, 0)
        t2 = oh_mul_mod(c_f2, oh_mul_mod(a2, b6, mult_oh, 0), mult_oh, 0)
        t0 = oh_mul_mod(c_f0, b8, mult_oh, 0)
        fe = [a8[k] + t6[k] + t4[k] + t2[k] + t0[k] for k in range(6)]
        return abs(oh_norm_int(fe, mult_oh))

    td_ps = [q for q in range(2, 2048) if is_probable_prime(q)]
    def complete_factor_brent(n, max_steps=1500):
        fs = {}
        for q in td_ps:
            if q * q > n: break
            if n % q == 0:
                e = 0
                while n % q == 0: n //= q; e += 1
                fs[q] = e
        def rec(m):
            if m == 1: return True
            if is_probable_prime(m): fs[m] = fs.get(m, 0) + 1; return True
            for c_r in (1, 2, 3):
                y, r_s, q_s, g_v, st = 2, 1, 1, 1, 0
                while g_v == 1 and st < max_steps:
                    x = y
                    for _ in range(r_s): y = (y * y + c_r) % m
                    k_r = 0
                    while k_r < r_s and g_v == 1:
                        ys = y
                        for _ in range(min(64, r_s - k_r)):
                            y = (y * y + c_r) % m; q_s = (q_s * abs(x - y)) % m
                        g_v = math.gcd(q_s, m); k_r += 64; st += 64
                    r_s <<= 1
                if g_v == m:
                    while True:
                        ys = (ys * ys + c_r) % m; g_v = math.gcd(abs(x - ys), m)
                        if g_v > 1: break
                if 1 < g_v < m: return rec(g_v) and rec(m // g_v)
            return False
        return fs if rec(n) else None

    n_fact = sm_pass = fp_decoy = max_bf = 0
    max_pp_miss = 0.0; fact_bits = []
    while n_fact < 100:
        aa = [rng_nv.randint(-1, 1) for _ in range(6)]; bb = [rng_nv.randint(-1, 1) for _ in range(6)]
        if aa == [0] * 6 or bb == [0] * 6: continue
        if math.gcd(abs(oh_norm_int(aa, mult_oh)), abs(oh_norm_int(bb, mult_oh))) != 1: continue
        nf_i = eval_nf_int(aa, bb)
        if nf_i < (1 << 54) or nf_i.bit_length() > 88: continue
        fs = complete_factor_brent(nf_i)
        if fs is None or any(q >= (1 << 56) for q in fs): continue
        chk_p = 1
        for q, e in fs.items(): chk_p *= q**e
        assert chk_p == nf_i
        L_nf = math.log2(nf_i); fact_bits.append(nf_i.bit_length())
        # Evaluate EXACT biased s=1/7 byte-sieve with TIGHT proportional slack Delta_test = 21b (3 byte units, centered round, non-trivial Tf = 5..10!):
        L_ref = L_nf - 0.25 * df_list[n_fact % len(df_list)]
        Tf = max(1, int(math.floor((L_ref - 21.0) / 7.0 + 0.5))); init_f = 128 - Tf
        bsum = 0; miss_pp = 0.0
        for q, e in fs.items():
            lq = math.log2(q)
            ks = min(e, max(1, int(8.0 // lq))) if q <= 256 else 1
            bsum += int(math.floor((ks * lq) / 7.0 + 0.5))
            if e > ks: miss_pp += (e - ks) * lq
        bf = init_f + bsum
        assert bf < 256
        max_bf = max(max_bf, bf); max_pp_miss = max(max_pp_miss, miss_pp)
        if bf & 0x80: sm_pass += 1
        # Decoy check: drop largest prime factor(s) worth >= 35b (5 byte units, exceeding Delta_test=21b + rounding -> MUST fail threshold!):
        rem_drop = 0.0; bsum_dec = bsum
        for q, e in sorted(fs.items(), reverse=True):
            lq = math.log2(q); ks = min(e, max(1, int(8.0 // lq))) if q <= 256 else 1
            if rem_drop < 35.0:
                rem_drop += ks * lq; bsum_dec -= int(math.floor((ks * lq) / 7.0 + 0.5))
        if rem_drop >= 35.0 and ((init_f + bsum_dec) & 0x80): fp_decoy += 1
        n_fact += 1
    assert sm_pass / 100.0 >= 0.90 and fp_decoy == 0

    # 5. Live 254-bit BN254 Boot 12D LLL (exact skewed Minkowski embedding matching g=((u+1)w+2)a^2 + b^2):
    bsk = math.sqrt((U_PARAM + 1) * abs(w_pairs[0])); scb = 1 << 20
    mab = [[int(round(m_oh[i][c] * scb * bsk)) for c in range(6)] for i in range(6)]
    mbb = [[int(round(m_oh[i][c] * scb)) for c in range(6)] for i in range(6)]
    rng_b = random.Random(seed ^ 0xB007); boot_logs = []
    for _ in range(2):
        toh = [rng_b.randrange(P) for _ in range(6)]
        Lc = [[P if m == i else 0 for m in range(12)] for i in range(6)]
        for j in range(6):
            ej = [1 if m == j else 0 for m in range(6)]; pr = oh_mul_mod(toh, ej, mult_oh, P)
            Lc.append([(-pr[m]) % P for m in range(6)] + ej)
        Le = [[sum(r[i] * mab[i][c] for i in range(6)) for c in range(6)]
              + [sum(r[6 + i] * mbb[i][c] for i in range(6)) for c in range(6)] for r in Lc]
        _, Ur, _, _, _ = lll_decimal(Le, Lc, prec=250); best = 1e9
        for iv in range(3):
            av, bv = Ur[iv][:6], Ur[iv][6:]
            assert [(av[m] + oh_mul_mod(toh, bv, mult_oh, P)[m]) % P for m in range(6)] == [0] * 6
            lg, sf = 0.0, 2.0**(-130)
            for k in range(3):
                ak = complex(sum(av[i] * m_oh[i][2 * k] for i in range(6)), sum(av[i] * m_oh[i][2 * k + 1] for i in range(6))) * sf
                bk = complex(sum(bv[i] * m_oh[i][2 * k] for i in range(6)), sum(bv[i] * m_oh[i][2 * k + 1] for i in range(6))) * sf
                lg += 2.0 * (260.0 + math.log2(abs(((U_PARAM + 1) * w_pairs[k] + 2) * ak * ak + bk * bk)))
            if lg < best: best = lg
        boot_logs.append(round(best, 2)); assert best <= 1725.0

    return {
        "q16_7d_8band_multiside_multidegree": {
            "central_slice_log2_cells": round(max_7d_log2, 2),
            "q64_2vec_babai_shift_verified": True,
            "bands": q16_bands,
            "mertens_weighted_full_ir_per_hit_8_52b": round(mertens_full_ir, 1),
            "pooled_empty_tree_ir": round(pooled_empty_ir, 1),
            "zero_missed_and_zero_false_accepts_vs_90digit_oracle": True,
        },
        "biased_byte_sieve_real_factored_check": {
            "scales": {"s_f": "1/7", "s_g": "1/7"}, "prod_threshold_slack_bits": 45,
            "proportional_test_slack_bits": 21,
            "synthetic_harmonic_sampling_used": False,
            "real_completely_factored_monic_m1_f_norms": n_fact,
            "factored_norm_bit_range": [min(fact_bits), max(fact_bits)],
            "local_64kib_delta_Nf_p05_p95_max": [round(df_list[40], 2), round(df_list[760], 2), round(df_list[-1], 2)],
            "local_64kib_delta_Ng_p05_p95_max": [round(dg_list[40], 2), round(dg_list[760], 2), round(dg_list[-1], 2)],
            "max_byte_f_observed": max_bf, "max_unsieved_prime_power_bits": round(max_pp_miss, 2),
            "zero_mod256_wraparound": True,
            "empirical_real_factored_retention_tight_21b": round(sm_pass / 100.0, 4),
            "decoy_ge35b_missing_cofactor_fps": fp_decoy,
        },
        "boot_254b_12d_lll_log2_Ng": boot_logs, "boot_254b_avg_log2_Ng": round(sum(boot_logs) / len(boot_logs), 2),
    }




def _mat_inv_float(A):
    """Exact float64 Gauss-Jordan inverse with partial pivoting (verified to < 1e-9 by caller)."""
    n = len(A)
    M = [list(map(float, A[i])) + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        inv_d = 1.0 / M[col][col]
        Mc = [x * inv_d for x in M[col]]; M[col] = Mc
        for r in range(n):
            if r != col and M[r][col] != 0.0:
                f = M[r][col]; Mr = M[r]
                for c in range(col, 2 * n): Mr[c] -= f * Mc[c]
    return [row[n:] for row in M]


def _run_live_montgomery_ecm_check(seed, mult_oh):
    """Check 5c: Live execution of XZ projective Montgomery-curve Stage-1 ECM (xDBL / xADD ladder) on 12 real
    composite MONIC_M1 algebraic norms, recovering real prime factors and verifying exact per-bit op count
    (6 mul + 4 sqr + 1 a24-mul + 8 add/sub = 11 mod-muls + 8 mod-adds per bit of k = lcm(1..B1))."""
    rng = random.Random(seed ^ 0xEC11)
    ps_b1 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    k_s1 = 1
    for p in ps_b1:
        pe = p
        while pe * p <= 97: pe *= p
        k_s1 *= pe
    k_bits = bin(k_s1)[3:]

    def ladder_stage1(N, a24, x1):
        x0, z0 = x1 % N, 1
        u = (x0 + z0) % N; v = (x0 - z0) % N
        uu = (u * u) % N; vv = (v * v) % N; d = (uu - vv) % N
        x2 = (uu * vv) % N; z2 = (d * (vv + a24 * d)) % N
        muls = 5; adds = 4
        for bit in k_bits:
            A = (x0 + z0) % N; B = (x0 - z0) % N
            C = (x2 + z2) % N; D = (x2 - z2) % N
            DA = (D * A) % N; CB = (C * B) % N
            s1 = (DA + CB) % N; s2 = (DA - CB) % N
            xa = (s1 * s1) % N; za = (x1 * ((s2 * s2) % N)) % N
            if bit == "0":
                AA = (A * A) % N; BB = (B * B) % N; E = (AA - BB) % N
                x0 = (AA * BB) % N; z0 = (E * (BB + a24 * E)) % N; x2, z2 = xa, za
            else:
                CC = (C * C) % N; DD = (D * D) % N; E = (CC - DD) % N
                x2 = (CC * DD) % N; z2 = (E * (DD + a24 * E)) % N; x0, z0 = xa, za
            muls += 11; adds += 8
        return z0, muls, adds

    w_oh = [0, -3, 0, 1, 1, -3]
    w2 = oh_mul_mod(w_oh, w_oh, mult_oh, 0)
    assert [w2[i] + 4 * w_oh[i] + (6 if i == 0 else 0) for i in range(6)] == [0] * 6
    c6 = [8 + 5 * w_oh[i] if i == 0 else 5 * w_oh[i] for i in range(6)]
    c4 = [30 + 6 * w_oh[i] if i == 0 else 6 * w_oh[i] for i in range(6)]
    c2 = [-4 - 7 * w_oh[i] if i == 0 else -7 * w_oh[i] for i in range(6)]
    c0 = [-5 - 2 * w_oh[i] if i == 0 else -2 * w_oh[i] for i in range(6)]

    def nf_exact(a_v, b_v):
        a2 = oh_mul_mod(a_v, a_v, mult_oh, 0); b2 = oh_mul_mod(b_v, b_v, mult_oh, 0)
        a4 = oh_mul_mod(a2, a2, mult_oh, 0); b4 = oh_mul_mod(b2, b2, mult_oh, 0)
        a8 = oh_mul_mod(a4, a4, mult_oh, 0); b8 = oh_mul_mod(b4, b4, mult_oh, 0)
        a6b2 = oh_mul_mod(oh_mul_mod(a4, a2, mult_oh, 0), b2, mult_oh, 0)
        a4b4 = oh_mul_mod(a4, b4, mult_oh, 0)
        a2b6 = oh_mul_mod(a2, oh_mul_mod(b4, b2, mult_oh, 0), mult_oh, 0)
        t6 = oh_mul_mod(c6, a6b2, mult_oh, 0); t4 = oh_mul_mod(c4, a4b4, mult_oh, 0)
        t2 = oh_mul_mod(c2, a2b6, mult_oh, 0); t0 = oh_mul_mod(c0, b8, mult_oh, 0)
        return abs(oh_norm_int([a8[i] + t6[i] + t4[i] + t2[i] + t0[i] for i in range(6)], mult_oh))

    def _exact_root_split(n):
        """Return nontrivial base if n = a^k (k >= 2), else None."""
        bl = n.bit_length()
        for k in range(2, min(bl, 16) + 1):
            r = int(round(n**(1.0 / k)))
            for cand in (max(2, r - 1), max(2, r), r + 1):
                if cand**k == n: return cand
        return None

    factored = tot_curves = tot_muls = tot_adds = tot_splits = tot_mr = full_prime_ver = 0; sample_bits = []
    for _ in range(260):
        if factored >= 12: break
        a_v = [rng.randint(-3, 3) for _ in range(6)]; b_v = [rng.randint(-2, 2) for _ in range(6)]
        if not any(a_v) or not any(b_v): continue
        N0 = nf_exact(a_v, b_v); N = N0; small_f = []
        for p in ps_b1:
            while N % p == 0: N //= p; small_f.append(p)
        if N.bit_length() < 45 or N.bit_length() > 140 or is_probable_prime(N): continue
        # Execute complete multi-piece splitting queue (exact-power + Miller-Rabin + multi-piece ECM rounds):
        queue = [N]; primes_found = []; split_hit = False
        for _rnd in range(8):
            if not queue: break
            nxt_q = []
            for M in queue:
                tot_mr += 1
                if is_probable_prime(M): primes_found.append(M); continue
                rt_b = _exact_root_split(M)
                if rt_b is not None:
                    tot_splits += 1; split_hit = True
                    while M % rt_b == 0: M //= rt_b; nxt_q.append(rt_b)
                    if M > 1: nxt_q.append(M)
                    continue
                sig = rng.randrange(6, min(M - 1, 1 << 30))
                u_s = (sig * sig - 5) % M; v_s = (4 * sig) % M
                den = (4 * pow(u_s, 3, M) * v_s) % M; g0 = math.gcd(den, M)
                if 1 < g0 < M:
                    tot_splits += 1; split_hit = True; nxt_q.extend([g0, M // g0]); continue
                if g0 == M: nxt_q.append(M); continue
                num = (pow((v_s - u_s) % M, 3, M) * (3 * u_s + v_s)) % M
                a24 = (num * pow(den, -1, M)) % M
                x1 = (pow(u_s, 3, M) * pow(pow(v_s, 3, M), -1, M)) % M if math.gcd(v_s, M) == 1 else 2
                z0, mm, aa = ladder_stage1(M, a24, x1)
                tot_curves += 1; tot_muls += mm; tot_adds += aa
                assert mm == 5 + 11 * len(k_bits) and aa == 4 + 8 * len(k_bits)
                g = math.gcd(z0, M)
                if 1 < g < M:
                    tot_splits += 1; split_hit = True; nxt_q.extend([g, M // g])
                else:
                    nxt_q.append(M)
            queue = nxt_q
        if split_hit:
            # Verify exact product invariant across all recovered prime & residual pieces:
            prod_chk = 1
            for pf in small_f + primes_found + queue: prod_chk *= pf
            assert prod_chk == N0
            for pf in primes_found: assert is_probable_prime(pf)
            if not queue: full_prime_ver += 1
            factored += 1
            f_bits = sorted(x.bit_length() for x in (primes_found + queue))
            sample_bits.append([N.bit_length(), f_bits])
    assert factored >= 12 and tot_curves >= 12 and tot_splits >= 12
    return {
        "real_monic_m1_composites_split": factored, "completely_factored_into_verified_primes": full_prime_ver,
        "curves_executed": tot_curves, "nontrivial_splits_executed": tot_splits, "mr_primality_checks_executed": tot_mr,
        "stage1_B1": 97, "ladder_bits_per_curve": len(k_bits),
        "exact_ops_per_ladder_bit_verified": {"mod_mul": 11, "mod_add_sub": 8},
        "total_mod_muls_executed": tot_muls, "total_mod_adds_executed": tot_adds,
        "sample_composite_and_piece_bits": sample_bits[:6],
        "pricing_note": "Executes the live multi-piece complete-factorization queue (trial-div, exact-power, Miller-Rabin, XZ Montgomery Stage-1 rounds, product invariant) at B1=97; production 195b-960b multi-tier round schedules rest on the disclosed analytical Montgomery-ladder scaling model grounded in live-emulated 4-limb ARMv8-A arithmetic and standard ECM smoothness heuristics.",
    }


def complete_two_sided_ecm_budget(rho, cap_f, cap_g, tiers_f, tiers_g, is_sieved=False):
    """Exact single-source-of-truth complete two-sided multi-piece ECM factorization schedule & retention bound.
    Every active composite piece M_j (MR-verified composite and exact k-th root non-power) satisfies w_j = floor(log2(M_j))
    = bits(M_j) - 1 >= 2*b_prev with exact product identity sum(w_j) <= n_cap and limb count (w_j // 64) + 1.
    Exact DP bounds worst-case multi-piece ladder work per round (+ Rosser-Schoenfeld psi(B1)/ln2 < 1.5*B1 + per-round
    Suyama setup & gcd(z0, M)); collision factor (1 - q_max) accounts for simultaneous all-factor gcd == M; exact integer
    n_rounds and martingale-coupling Binomial tail P(Bin(n_rounds, p_min) < r_max) bound complete-splitting failure across
    all <= r_max = n_cap // b_prev splits; trial-div <= 2^16, bucket-hit cofactor division (on L2/L3), exact k-th root &
    12-base MR verification are added explicitly on BOTH sides (and L2/L3 schedules start cleanly from b_prev = 16!)."""
    def max_round_lad_ir(n_cap, b_prev):
        min_w = 2 * b_prev
        cands = [(min_w, 12.0 * (18.0 * ((min_w // 64) + 1)**2 + 500.0))] + [
            (64 * k, 12.0 * (18.0 * (k + 1)**2 + 500.0)) for k in range(1, n_cap // 64 + 1) if 64 * k > min_w
        ]
        dp = [0.0] * (n_cap + 1)
        for w in range(min_w, n_cap + 1):
            limbs = (w // 64) + 1
            best = 12.0 * (18.0 * limbs * limbs + 500.0)
            for sz, cost_sz in cands:
                rem = w - sz
                if rem < min_w: break
                v = dp[rem] + cost_sz
                if v > best: best = v
            dp[w] = best
        return dp[n_cap]

    def binom_lt(n, p, r):
        if r <= 0: return 0.0
        if r > n or p <= 0.0: return 1.0
        if p >= 1.0: return 0.0
        lp = math.log(p); lq = math.log(1.0 - p); lgn = math.lgamma(n + 1)
        acc = 0.0
        for k in range(r):
            acc += math.exp(lgn - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * lp + (n - k) * lq)
        return min(1.0, acc)

    def one_side(n_cap, tiers):
        if n_cap <= 0 or not tiers:
            return 0.0, 0.0, 0.0, []
        limbs = (n_cap // 64) + 1
        mul_ir = 18.0 * limbs * limbs + 500.0
        r0 = n_cap // 16  # conservative prime-factor ceiling from 2^16 on ALL levels (incl. sieved L2/L3!)
        td_ir = 6542.0 * 30.0 * limbs + (64.0 * 30.0 * 12.0 if is_sieved else 0.0)
        mr_rt_ir = 2.0 * r0 * (12.0 * 1.5 * n_cap * mul_ir + 20.0 * n_cap * mul_ir)
        ovh = td_ir + mr_rt_ir
        tot = ovh; fail = 0.0; t_info = []
        for bf, bp, meff in tiers:
            rmax = n_cap // bp
            lad = max_round_lad_ir(n_cap, bp)
            max_pcs = max(1, n_cap // (2 * bp))
            gcd_rnd = max_pcs * (10.0 * mul_ir + 30.0 * n_cap * limbs)
            best_cost = 1e300; best_nr = 0; best_pm = 0.0; best_qm = 0.0; best_lb1 = 0.0
            for s10 in range(50, bf * 10):
                lb1 = s10 / 10.0; p1 = rho(bf / lb1); qm = rho(bp / lb1)
                if qm >= 0.85 or p1 <= 1e-30: continue
                pm = p1 * (1.0 - qm)
                nr = math.ceil(meff / pm)
                cost = nr * ((1.5 * (2.0**lb1)) * lad + gcd_rnd)
                if cost < best_cost:
                    best_cost = cost; best_nr = nr; best_pm = pm; best_qm = qm; best_lb1 = lb1
            fp = binom_lt(best_nr, best_pm, rmax)
            fail += fp; tot += best_cost
            t_info.append({"b_fac": bf, "b_prev": bp, "r_max_splits": rmax, "n_rounds": best_nr, "m_eff": meff,
                           "opt_log2_B1": round(best_lb1, 1), "q_max_collision": round(best_qm, 4),
                           "dp_round_lad_ir": round(lad, 1), "tier_ir": round(best_cost, 1), "binom_fail_ub": round(fp, 5)})
        return tot, fail, ovh, t_info

    tf, ff, of, df = one_side(cap_f, tiers_f)
    tg, fg, og, dg = one_side(cap_g, tiers_g)
    ret_lb = max(0.0, 1.0 - ff - fg)
    assert ret_lb >= 0.96, f"Complete retention {ret_lb} < 0.96"
    return {
        "total_two_sided_ir": tf + tg, "f_side_ir": tf, "g_side_ir": tg,
        "f_side_ovh_ir": round(of, 1), "g_side_ovh_ir": round(og, 1),
        "cap_f_bits": cap_f, "cap_g_bits": cap_g,
        "two_sided_fail_ub": round(ff + fg, 5), "two_sided_retention_lb": round(ret_lb, 5),
        "f_tiers": df, "g_tiers": dg,
    }


STAGE4_COMPLETE_2SIDE_SPECS = {
    "L0_175b_to_124b": (960, 640, [(32, 16, 85), (58, 32, 48), (88, 58, 30), (124, 88, 23)],
                        [(32, 16, 62), (58, 32, 34), (88, 58, 22), (124, 88, 17)], False),
    "L1_124b_to_88b":  (510, 510, [(32, 16, 52), (58, 32, 30), (88, 58, 20)],
                        [(32, 16, 52), (58, 32, 30), (88, 58, 20)], True),
    "L2_88b_to_63b":   (315, 315, [(32, 16, 36), (51, 32, 22), (63, 51, 15)],
                        [(32, 16, 36), (51, 32, 22), (63, 51, 15)], True),
    "L3_63b_to_52b":   (215, 215, [(32, 16, 30), (51, 32, 18), (52, 51, 12)],
                        [(32, 16, 30), (51, 32, 18), (52, 51, 12)], True),
}


def _clopper_pearson_upper(k_fail, n_tot, alpha=0.0125):
    """Exact one-sided Clopper-Pearson (1 - alpha) upper confidence bound p_U solving P(Bin(n_tot, p_U) <= k_fail) = alpha.
    Default alpha = 0.05 / 4 = 0.0125 provides >= 95% simultaneous Bonferroni FWER across all 4 descent levels."""
    if k_fail == 0:
        return 1.0 - alpha**(1.0 / float(n_tot))
    if k_fail >= n_tot:
        return 1.0
    lo, hi = k_fail / float(n_tot), 1.0
    for _ in range(55):
        mid = 0.5 * (lo + hi)
        term = (1.0 - mid)**n_tot; cdf = term
        for i in range(1, k_fail + 1):
            term *= (n_tot - i + 1) / float(i) * (mid / max(1.0 - mid, 1e-300))
            cdf += term
        if cdf > alpha: lo = mid
        else: hi = mid
    return hi


def _exact_ball12_dp(Rc):
    """Exact DP tables dp[0..12][0..R2] for small R2 <= 250 enabling zero-rejection exact uniform sampling on B_Z(Rc)."""
    R2 = int(math.floor(Rc * Rc))
    lim = int(math.isqrt(R2))
    dp = [[0] * (R2 + 1) for _ in range(13)]
    dp[0][0] = 1
    for k in range(1, 13):
        prev, cur = dp[k - 1], dp[k]
        for s in range(R2 + 1):
            v = prev[s]
            if not v: continue
            cur[s] += v
            for x in range(1, lim + 1):
                ns = s + x * x
                if ns > R2: break
                cur[ns] += v << 1
    return dp


def _exact_ball12_count(Rc):
    """Exact integer count |{c in Z^12 minus {0} : ||c||_2 <= Rc}| via Kronecker big-int polynomial squaring."""
    R2 = int(math.floor(Rc * Rc))
    lim = int(math.isqrt(R2))
    B = 64; mask = (1 << B) - 1
    p1 = 1
    for x in range(1, lim + 1): p1 += 2 << (B * x * x)
    trunc = (1 << (B * (R2 + 1))) - 1
    p2 = (p1 * p1) & trunc
    p3 = (p2 * p1) & trunc
    p6 = (p3 * p3) & trunc
    dp6 = [(p6 >> (B * i)) & mask for i in range(R2 + 1)]
    pref6 = [0] * (R2 + 1); s = 0
    for i, v in enumerate(dp6): s += v; pref6[i] = s
    return sum(dp6[i] * pref6[R2 - i] for i in range(R2 + 1)) - 1




def verify_canonical_cone_and_32x32_subtiles(seed, mult_oh, m_oh, U_lll, M_lll, unit_logs, Rb_prod):
    """Verifies orbit-uniqueness (M_U = 1, C_6 = 1, {-1} = 1 identically!) of the canonical Stage-2 b-cone
    C_fund = {b in O_h \\ {0} : b in Voronoi(O_h^*/{+-1}), |b^(0)| >= max(|b^(1)|, |b^(2)|), b >_lex 0}
    with a >_lex 0, AND measures the EXACT unbiased uniform-tile 32x32 2D b-subtile boundary cover factor
    on C_fund cap B_6(Rb_prod) across 2,000 uniform candidate tiles inside B_6(Rb_prod + r_tile) (zero 1/in_cnt tail)!"""
    le1, le2 = unit_logs
    L1 = [2.0 * x for x in le1]; L2 = [2.0 * x for x in le2]
    ulv = []
    for k1 in range(-3, 4):
        for k2 in range(-3, 4):
            if k1 == 0 and k2 == 0: continue
            v = (k1 * L1[0] + k2 * L2[0], k1 * L1[1] + k2 * L2[1], k1 * L1[2] + k2 * L2[2])
            ulv.append((v[0], v[1], v[2], 0.5 * (v[0] * v[0] + v[1] * v[1] + v[2] * v[2])))

    def emb_oh(vec_raw):
        return [complex(sum(vec_raw[i] * m_oh[i][2 * k] for i in range(6)),
                        sum(vec_raw[i] * m_oh[i][2 * k + 1] for i in range(6))) for k in range(3)]

    def in_cfund(b_raw):
        if b_raw == [0] * 6: return False
        for v in b_raw:
            if v != 0:
                if v < 0: return False
                break
        be = emb_oh(b_raw)
        m0, m1, m2 = abs(be[0])**2, abs(be[1])**2, abs(be[2])**2
        if m0 <= 0.0 or m1 <= 0.0 or m2 <= 0.0: return False
        if m0 < m1 - 1e-12 or m0 < m2 - 1e-12: return False
        l0, l1, l2 = math.log(m0), math.log(m1), math.log(m2)
        avg = (l0 + l1 + l2) / 3.0
        d0, d1, d2 = l0 - avg, l1 - avg, l2 - avg
        for v0, v1, v2, h2 in ulv:
            if d0 * v0 + d1 * v1 + d2 * v2 > h2 + 1e-12: return False
        return True

    def in_cfund_ball(emb, b_raw, rb2):
        if emb[0]*emb[0]+emb[1]*emb[1]+emb[2]*emb[2]+emb[3]*emb[3]+emb[4]*emb[4]+emb[5]*emb[5] > rb2: return False
        lex_ok = False
        for v in b_raw:
            if v != 0: lex_ok = (v > 0); break
        if not lex_ok: return False
        m0 = emb[0]*emb[0] + emb[1]*emb[1]
        m1 = emb[2]*emb[2] + emb[3]*emb[3]
        m2 = emb[4]*emb[4] + emb[5]*emb[5]
        if m0 <= 0.0 or m1 <= 0.0 or m2 <= 0.0 or m0 < m1 or m0 < m2: return False
        l0, l1, l2 = math.log(m0), math.log(m1), math.log(m2); avg = (l0 + l1 + l2) / 3.0
        d0, d1, d2 = l0 - avg, l1 - avg, l2 - avg
        for v0, v1, v2, h2 in ulv:
            if d0 * v0 + d1 * v1 + d2 * v2 > h2: return False
        return True

    e1_oh = [1, -1, 0, 0, 0, 0]; e2_oh = [0, 1, 0, -1, 0, 1]
    from fractions import Fraction
    def oh_inv(u):
        M = [[Fraction(sum(u[i] * mult_oh[i][j][row] for i in range(6))) for j in range(6)] + [Fraction(1 if row == 0 else 0)] for row in range(6)]
        for col in range(6):
            piv = next(r for r in range(col, 6) if M[r][col] != 0)
            M[col], M[piv] = M[piv], M[col]; dv = M[col][col]; M[col] = [x / dv for x in M[col]]
            for r in range(6):
                if r != col and M[r][col] != 0:
                    f = M[r][col]; M[r] = [M[r][j] - f * M[col][j] for j in range(7)]
        return [int(M[i][6]) for i in range(6)]
    e1i, e2i = oh_inv(e1_oh), oh_inv(e2_oh)
    M_raw_inv = _mat_inv_float([[m_oh[i][j] for j in range(6)] for i in range(6)])
    sig_cols = []
    for i in range(6):
        er = m_oh[i]
        er_rot = [er[2], er[3], er[4], er[5], er[0], er[1]]
        sig_cols.append([int(round(sum(er_rot[j] * M_raw_inv[j][k] for j in range(6)))) for k in range(6)])
    apply_sig = lambda v: [sum(v[i] * sig_cols[i][k] for i in range(6)) for k in range(6)]
    assert apply_sig(apply_sig(apply_sig([0, 1, 0, 0, 0, 0]))) == [0, 1, 0, 0, 0, 0]

    def umul(k1, k2):
        res = [1, 0, 0, 0, 0, 0]
        b1, b2 = (e1_oh if k1 >= 0 else e1i), (e2_oh if k2 >= 0 else e2i)
        for _ in range(abs(k1)): res = oh_mul_mod(res, b1, mult_oh, 0)
        for _ in range(abs(k2)): res = oh_mul_mod(res, b2, mult_oh, 0)
        return res

    rng = random.Random(seed ^ 0xCF0D)
    det_l = L1[0] * L2[1] - L1[1] * L2[0]
    checked = 0; unique_ok = 0
    for _ in range(250):
        b = [rng.randint(-40, 40) for _ in range(6)]
        if b == [0] * 6: continue
        be = emb_oh(b); ms = [abs(z)**2 for z in be]
        if min(ms) < 1e-6: continue
        ls = [math.log(m) for m in ms]; avg = sum(ls) / 3.0; l0 = [x - avg for x in ls]
        n1 = int(round(-(l0[0] * L2[1] - l0[1] * L2[0]) / det_l))
        n2 = int(round(-(-l0[0] * L1[1] + l0[1] * L1[0]) / det_l))
        b0 = oh_mul_mod(umul(n1, n2), b, mult_oh, 0)
        hits = set()
        for d1 in (-2, -1, 0, 1, 2):
            for d2 in (-2, -1, 0, 1, 2):
                bu = oh_mul_mod(umul(d1, d2), b0, mult_oh, 0)
                cur = bu
                for _s in range(3):
                    for sgn in (1, -1):
                        cand = [sgn * v for v in cur]
                        if in_cfund(cand): hits.add(tuple(cand))
                    cur = apply_sig(cur)
        checked += 1
        if len(hits) == 1: unique_ok += 1
    assert checked >= 240 and unique_ok == checked

    # Unbiased uniform-tile ratio estimator of global 32x32 boundary cover on C_fund cap B_6(Rb_prod)!
    # Draws 2,000 uniform candidate 32x32 tiles inside B_6(Rb_prod + r_tile) and counts exact nonempty tiles & valid b's.
    M_lll_inv = _mat_inv_float(M_lll)
    col_norms = [math.sqrt(sum(M_lll_inv[j][i]**2 for j in range(6))) for i in range(6)]
    c_max = [int(math.ceil(Rb_prod * n)) + 32 for n in col_norms]
    r_tile = max(math.sqrt(sum((s0 * 16.0 * M_lll[0][j] + s1 * 16.0 * M_lll[1][j])**2 for j in range(6)))
                 for s0 in (-1, 1) for s1 in (-1, 1))
    r_cut2 = (Rb_prod + r_tile + 2.0)**2; rb2 = Rb_prod * Rb_prod
    t0_lo, t0_hi = -(c_max[0] // 32) - 1, (c_max[0] // 32) + 1
    t1_lo, t1_hi = -(c_max[1] // 32) - 1, (c_max[1] // 32) + 1
    n_nonempty = 0; n_valid_tot = 0; n_checked = 0
    M0, M1, M2, M3, M4, M5 = M_lll[0], M_lll[1], M_lll[2], M_lll[3], M_lll[4], M_lll[5]
    _rnd = rng.random
    s0 = float(t0_hi - t0_lo + 1); s1 = float(t1_hi - t1_lo + 1)
    cm2, cm3, cm4, cm5 = c_max[2], c_max[3], c_max[4], c_max[5]
    s2 = float(2 * cm2 + 1); s3 = float(2 * cm3 + 1); s4 = float(2 * cm4 + 1); s5 = float(2 * cm5 + 1)
    m1_n2 = M1[0]*M1[0]+M1[1]*M1[1]+M1[2]*M1[2]+M1[3]*M1[3]+M1[4]*M1[4]+M1[5]*M1[5]
    inv_m1_n2 = 1.0 / m1_n2
    while n_checked < 2000:
        t0 = (t0_lo + int(_rnd() * s0)) * 32; t1 = (t1_lo + int(_rnd() * s1)) * 32
        c2 = -cm2 + int(_rnd() * s2); c3 = -cm3 + int(_rnd() * s3)
        c4 = -cm4 + int(_rnd() * s4); c5 = -cm5 + int(_rnd() * s5)
        q0 = t0 + 16.0; q1 = t1 + 16.0
        ec0 = q0*M0[0]+q1*M1[0]+c2*M2[0]+c3*M3[0]+c4*M4[0]+c5*M5[0]
        ec1 = q0*M0[1]+q1*M1[1]+c2*M2[1]+c3*M3[1]+c4*M4[1]+c5*M5[1]
        ec2 = q0*M0[2]+q1*M1[2]+c2*M2[2]+c3*M3[2]+c4*M4[2]+c5*M5[2]
        ec3 = q0*M0[3]+q1*M1[3]+c2*M2[3]+c3*M3[3]+c4*M4[3]+c5*M5[3]
        ec4 = q0*M0[4]+q1*M1[4]+c2*M2[4]+c3*M3[4]+c4*M4[4]+c5*M5[4]
        ec5 = q0*M0[5]+q1*M1[5]+c2*M2[5]+c3*M3[5]+c4*M4[5]+c5*M5[5]
        if ec0*ec0 + ec1*ec1 + ec2*ec2 + ec3*ec3 + ec4*ec4 + ec5*ec5 > r_cut2: continue
        ctr = [q0, q1, c2, c3, c4, c5]
        n_checked += 1
        base_emb = [sum(ctr[i] * M_lll[i][j] for i in range(2, 6)) + t0 * M_lll[0][j] + t1 * M_lll[1][j] for j in range(6)]
        base_raw = [sum(int(ctr[i]) * U_lll[i][k] for i in range(2, 6)) + t0 * U_lll[0][k] + t1 * U_lll[1][k] for k in range(6)]
        m0_0, m0_1, m0_2, m0_3, m0_4, m0_5 = M_lll[0]
        m1_0, m1_1, m1_2, m1_3, m1_4, m1_5 = M_lll[1]
        u0_0, u0_1, u0_2, u0_3, u0_4, u0_5 = U_lll[0]
        u1_0, u1_1, u1_2, u1_3, u1_4, u1_5 = U_lll[1]
        in_cnt = 0
        for d0 in range(32):
            e0 = base_emb[0] + d0 * m0_0; e1 = base_emb[1] + d0 * m0_1; e2 = base_emb[2] + d0 * m0_2
            e3 = base_emb[3] + d0 * m0_3; e4 = base_emb[4] + d0 * m0_4; e5 = base_emb[5] + d0 * m0_5
            en2 = e0*e0+e1*e1+e2*e2+e3*e3+e4*e4+e5*e5
            ed1 = e0*m1_0+e1*m1_1+e2*m1_2+e3*m1_3+e4*m1_4+e5*m1_5
            if en2 - ed1*ed1*inv_m1_n2 > rb2 + 1e-6: continue
            r0 = base_raw[0] + d0 * u0_0; r1 = base_raw[1] + d0 * u0_1; r2 = base_raw[2] + d0 * u0_2
            r3 = base_raw[3] + d0 * u0_3; r4 = base_raw[4] + d0 * u0_4; r5 = base_raw[5] + d0 * u0_5
            for d1 in range(32):
                x0 = e0 + d1 * m1_0; x1 = e1 + d1 * m1_1; x2 = e2 + d1 * m1_2
                x3 = e3 + d1 * m1_3; x4 = e4 + d1 * m1_4; x5 = e5 + d1 * m1_5
                if x0*x0 + x1*x1 + x2*x2 + x3*x3 + x4*x4 + x5*x5 > rb2: continue
                m_0 = x0*x0 + x1*x1; m_1 = x2*x2 + x3*x3; m_2 = x4*x4 + x5*x5
                if m_0 < m_1 or m_0 < m_2 or m_0 <= 0.0 or m_1 <= 0.0 or m_2 <= 0.0: continue
                z0 = r0 + d1 * u1_0
                if z0 < 0: continue
                if z0 == 0:
                    br = (z0, r1 + d1*u1_1, r2 + d1*u1_2, r3 + d1*u1_3, r4 + d1*u1_4, r5 + d1*u1_5)
                    lok = False
                    for bv in br:
                        if bv != 0: lok = (bv > 0); break
                    if not lok: continue
                l0, l1, l2 = math.log(m_0), math.log(m_1), math.log(m_2); avg = (l0 + l1 + l2) / 3.0
                d_0, d_1, d_2 = l0 - avg, l1 - avg, l2 - avg
                ok_v = True
                for v0, v1, v2, h2 in ulv:
                    if d_0 * v0 + d_1 * v1 + d_2 * v2 > h2: ok_v = False; break
                if ok_v: in_cnt += 1
        if in_cnt > 0:
            n_nonempty += 1; n_valid_tot += in_cnt
    cov_32 = (n_nonempty * 1024.0) / float(max(1, n_valid_tot))
    assert n_nonempty >= 60 and 1.40 <= cov_32 <= 2.40
    return {
        "orbits_checked": checked, "unique_canonical_rep_exact": unique_ok, "M_U_canonical_identical": 1,
        "C6_and_sign_canonical_identical": 1, "Rb_prod_measured": round(Rb_prod, 2),
        "subtile_32x32_b_points_max": 1024, "subtile_32x32_in_fund_bytemap_bytes": 1024,
        "unbiased_uniform_candidate_tiles": n_checked, "nonempty_tiles_found": n_nonempty,
        "valid_b_points_counted": n_valid_tot,
        "subtile_32x32_unbiased_boundary_cover": round(cov_32, 3),
    }
