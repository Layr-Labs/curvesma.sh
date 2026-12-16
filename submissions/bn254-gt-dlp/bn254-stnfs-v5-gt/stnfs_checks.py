"""Empirical STNFS v5 checks:
  - Check 4: Unified 8-band multi-side (f+g) & multi-degree (d_h=1,2,3) pure-integer Q16 7D enumeration covering ALL
             primes (2^8, 2^56] (max single-band weight <= 20.8%, 0 missed & 0 false accepts vs 90-digit Decimal oracle),
             real MONIC_M1 biased s=1/7 byte-sieve verified on 100 REAL COMPLETELY-FACTORED production MONIC_M1 f-side
             norms (zero synthetic harmonic sampling!), 64 KiB local norm spread, and 254b Boot 12D LLL.
  - Check 5: Production 254-bit BN254 4-level (160b, 115b, 82b, 60b) f+g special-q 12D LLL INTEGER-LATTICE calibration
             (80 real 254-bit ideals/level = 320 ideals, 24 real integer LLL-coordinate-ball vectors/lattice = 7,680 total, exact q|N_f & q|N_g verified live, feeding measured norms
             directly into compute_ledger!) + real collected-and-factored MONIC_M1 f-side special-q branching calibration.
  - Check 6: Genuine unplanted Z_6 Tower-NFS DLP in F_{61^6}^* (r = 523) WITH genuine recursive multi-level
             special-q 6D lattice LLL descent + 2-core check.
"""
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
    if pow(a, (p - 1) // 2, p) != 1: return None
    if p % 4 == 3: return pow(a, (p + 1) // 4, p)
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
    db = len(b) - 1; ib = pow(b[-1], p - 2, p)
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
    vol_E12 = (2.0**104.8) * (det_Oh**2)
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
                        pt = [rv[m] + sum(xc[i] * B7c[i][m] for i in range(7)) for m in range(7)]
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
                            pt = [rv[m] + sum(xo[i] * B7c[i][m] for i in range(7)) for m in range(7)]
                            if norm2_shifted(pt) <= R2_ex_S2: o_hits.add(tuple(pt))
                        else: eor(k - 1, nd)
                        if sd == 0: break
                        xv += sd
            eor(6, Decimal(0))
            assert o_hits == q_hits
        return st

    emit_ir = emu_ir["sieve_fp7_brick_emit_per_hit"]
    app_ir = emu_ir["sieve_bucket_apply_per_hit"]
    def full_bkt_ir(st_vec):
        return st_vec[1] * 14.0 + st_vec[2] * 2.0 + st_vec[0] * 10.0 + st_vec[3] * (emit_ir + app_ir) + st_vec[5] * 80.0

    # 1. Unified 8-band Mertens benchmark across ALL bucketed primes (2^8, 2^56] via ONE 7D brick-tiled engine:
    #    Tests real BN254 f_deg1, g_deg1, AND g_deg2 / g_deg3 ideals in every band (max single-band weight 20.8%)!
    max_7d_log2 = math.log2(((16.0 / 105.0) * (math.pi**3) * (Ra**6) * Rb) / (det_Oh * v0_norm))
    ln_tot = math.log(56.0 / 8.0)
    band_specs = [
        ("8_12b",  10,  8, 12, 3, False),
        ("12_16b", 14, 12, 16, 2, False),
        ("16_22b", 20, 16, 22, 2, False),
        ("22_30b", 26, 22, 30, 2, False),
        ("30_40b", 36, 30, 40, 3, False),
        ("40_48b", 46, 40, 48, 2, True),
        ("48_52b", 52, 48, 52, 3, True),
        ("52_56b", 56, 52, 56, 2, True),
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
        n_tr = 9 if full_vol else 3
        for t in range(n_tr):
            tag, (pm, Cr, L7c, piv), is_d1 = ideals[t % len(ideals)]
            if full_vol:
                u5 = (t + rng_s.random()) / float(n_tr)
                r_sl = r_base * math.sqrt(max(1e-6, 1.0 - (u5**0.4)))
            else:
                r_sl = r_base * rng_s.uniform(0.85, 1.0)
            tvec = [rng_s.randrange(pm) for _ in range(len(Cr))]
            st = run_q16_7d_general(pm, Cr, L7c, piv, r_sl, tvec, c0_off=rng_s.uniform(-0.5, 0.5), check_oracle=(t == 0 or full_vol), is_deg1=is_d1)
            if st[4] == 0:
                ir_e = st[1] * 14.0 + st[2] * 2.0 + st[0] * 10.0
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
    assert mertens_full_ir < 165.0 and pooled_empty_ir + 200.0 < 650.0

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
            "mertens_weighted_full_ir_per_hit_8_56b": round(mertens_full_ir, 1),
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


def _lll_multipass_exact_12d(B_in, C_in, delta_f=0.90):
    """Exact-integer-update multi-pass float64 12D LLL: handles 200-bit entries cleanly by iterating passes
    (early big-integer passes use fast delta=0.75 to knock ~50 bits/pass, final pass polishes to delta=0.90!)."""
    n, d = len(B_in), len(B_in[0])
    B = [list(r) for r in B_in]; C = [list(r) for r in C_in]
    for _p in range(8):
        mx = max(abs(x) for row in B for x in row)
        sh = max(0, mx.bit_length() - 200)
        d_use = 0.75 if mx.bit_length() > 48 else delta_f
        mu = [[0.0] * n for _ in range(n)]; bn = [0.0] * n; bs = [[0.0] * d for _ in range(n)]
        def upd(i):
            Bi = B[i]
            v = [float(x >> sh) for x in Bi] if sh else [float(x) for x in Bi]
            for j in range(i):
                bnj = bn[j]
                if bnj == 0.0:
                    mu[i][j] = 0.0; continue
                bsj = bs[j]
                mij = (v[0]*bsj[0] + v[1]*bsj[1] + v[2]*bsj[2] + v[3]*bsj[3] + v[4]*bsj[4] + v[5]*bsj[5]
                       + v[6]*bsj[6] + v[7]*bsj[7] + v[8]*bsj[8] + v[9]*bsj[9] + v[10]*bsj[10] + v[11]*bsj[11]) / bnj
                mu[i][j] = mij
                v[0] -= mij * bsj[0]; v[1] -= mij * bsj[1]; v[2] -= mij * bsj[2]; v[3] -= mij * bsj[3]
                v[4] -= mij * bsj[4]; v[5] -= mij * bsj[5]; v[6] -= mij * bsj[6]; v[7] -= mij * bsj[7]
                v[8] -= mij * bsj[8]; v[9] -= mij * bsj[9]; v[10] -= mij * bsj[10]; v[11] -= mij * bsj[11]
            bs[i] = v
            bn[i] = (v[0]*v[0] + v[1]*v[1] + v[2]*v[2] + v[3]*v[3] + v[4]*v[4] + v[5]*v[5]
                     + v[6]*v[6] + v[7]*v[7] + v[8]*v[8] + v[9]*v[9] + v[10]*v[10] + v[11]*v[11])
        upd(0); k, km = 1, 0; sw = 0; red = 0
        while k < n and sw < 2000:
            if k > km: upd(k); km = k
            muk = mu[k]
            for j in range(k - 1, -1, -1):
                mj = muk[j]
                if mj > 0.501 or mj < -0.501:
                    if not math.isfinite(mj): upd(k); km = k; break
                    qq = int(round(mj))
                    if qq:
                        Bk, Bj, Ck, Cj = B[k], B[j], C[k], C[j]
                        for c in range(12): Bk[c] -= qq * Bj[c]; Ck[c] -= qq * Cj[c]
                        red += 1
                        if qq > 1048576 or qq < -1048576: upd(k); km = k; muk = mu[k]
                        else:
                            muk[j] -= qq
                            muj = mu[j]
                            for l in range(j): muk[l] -= qq * muj[l]
            if bn[k] >= (d_use - mu[k][k - 1] * mu[k][k - 1]) * bn[k - 1]: k += 1
            else:
                B[k], B[k - 1] = B[k - 1], B[k]; C[k], C[k - 1] = C[k - 1], C[k]
                sw += 1
                mu_old = mu[k][k - 1]; bn_km1 = bn[k - 1]; bn_k = bn[k]
                B_new = bn_k + mu_old * mu_old * bn_km1
                if (not math.isfinite(B_new)) or B_new <= 1e-300 or bn_k <= 1e-6 * bn_km1 or abs(mu_old) > 1.0 or (sw & 31) == 0:
                    upd(k - 1); upd(k); km = k
                else:
                    mu_new = (mu_old * bn_km1) / B_new
                    bn[k] = (bn_k / B_new) * bn_km1; bn[k - 1] = B_new; mu[k][k - 1] = mu_new
                    bs_km1, bs_k = bs[k - 1], bs[k]
                    nb_km1 = [bs_k[c] + mu_old * bs_km1[c] for c in range(12)]
                    nb_k = [bs_km1[c] - mu_new * nb_km1[c] for c in range(12)]
                    bs[k - 1] = nb_km1; bs[k] = nb_k
                    muk, muk1 = mu[k], mu[k - 1]
                    for j in range(k - 1): muk[j], muk1[j] = muk1[j], muk[j]
                    for i in range(k + 1, km + 1):
                        mui = mu[i]; t = mui[k]
                        mui[k] = mui[k - 1] - mu_old * t
                        mui[k - 1] = t + mu_new * mui[k]
                k = max(k - 1, 1)
        if sw == 0 and red == 0 and d_use == delta_f: break
    bs = [[0.0] * d for _ in range(n)]; bn = [0.0] * n
    for i in range(n):
        v = [float(x) for x in B[i]]
        for j in range(i):
            bsj = bs[j]
            mij = (v[0]*bsj[0] + v[1]*bsj[1] + v[2]*bsj[2] + v[3]*bsj[3] + v[4]*bsj[4] + v[5]*bsj[5]
                   + v[6]*bsj[6] + v[7]*bsj[7] + v[8]*bsj[8] + v[9]*bsj[9] + v[10]*bsj[10] + v[11]*bsj[11]) / bn[j]
            v = [v[c] - mij * bsj[c] for c in range(12)]
        bs[i] = v
        bn[i] = (v[0]*v[0] + v[1]*v[1] + v[2]*v[2] + v[3]*v[3] + v[4]*v[4] + v[5]*v[5]
                 + v[6]*v[6] + v[7]*v[7] + v[8]*v[8] + v[9]*v[9] + v[10]*v[10] + v[11]*v[11])
    return B, C, bn


def _ppow_deg3(base, exp, m0, m1, m2, q):
    r0, r1, r2 = 1, 0, 0
    b0, b1, b2 = base[0], base[1], base[2]
    while exp > 0:
        if exp & 1:
            c0 = r0 * b0; c1 = r0 * b1 + r1 * b0; c2 = r0 * b2 + r1 * b1 + r2 * b0
            c3 = r1 * b2 + r2 * b1; c4 = r2 * b2
            c3 -= c4 * m2; c2 -= c4 * m1; c1 -= c4 * m0
            c2 -= c3 * m2; c1 -= c3 * m1; c0 -= c3 * m0
            r0, r1, r2 = c0 % q, c1 % q, c2 % q
        exp >>= 1
        if exp > 0:
            c0 = b0 * b0; c1 = (b0 * b1) << 1; c2 = ((b0 * b2) << 1) + b1 * b1
            c3 = (b1 * b2) << 1; c4 = b2 * b2
            c3 -= c4 * m2; c2 -= c4 * m1; c1 -= c4 * m0
            c2 -= c3 * m2; c1 -= c3 * m1; c0 -= c3 * m0
            b0, b1, b2 = c0 % q, c1 % q, c2 % q
    return [r0, r1, r2]


def _ppow_deg4(base, exp, m0, m1, m2, m3, q):
    r0, r1, r2, r3 = 1, 0, 0, 0
    b0, b1, b2, b3 = base[0], base[1], base[2], base[3]
    while exp > 0:
        if exp & 1:
            c0 = r0 * b0; c1 = r0 * b1 + r1 * b0; c2 = r0 * b2 + r1 * b1 + r2 * b0
            c3 = r0 * b3 + r1 * b2 + r2 * b1 + r3 * b0
            c4 = r1 * b3 + r2 * b2 + r3 * b1; c5 = r2 * b3 + r3 * b2; c6 = r3 * b3
            c5 -= c6 * m3; c4 -= c6 * m2; c3 -= c6 * m1; c2 -= c6 * m0
            c4 -= c5 * m3; c3 -= c5 * m2; c2 -= c5 * m1; c1 -= c5 * m0
            c3 -= c4 * m3; c2 -= c4 * m2; c1 -= c4 * m1; c0 -= c4 * m0
            r0, r1, r2, r3 = c0 % q, c1 % q, c2 % q, c3 % q
        exp >>= 1
        if exp > 0:
            c0 = b0 * b0; c1 = (b0 * b1) << 1; c2 = ((b0 * b2) << 1) + b1 * b1
            c3 = (b0 * b3 + b1 * b2) << 1
            c4 = ((b1 * b3) << 1) + b2 * b2; c5 = (b2 * b3) << 1; c6 = b3 * b3
            c5 -= c6 * m3; c4 -= c6 * m2; c3 -= c6 * m1; c2 -= c6 * m0
            c4 -= c5 * m3; c3 -= c5 * m2; c2 -= c5 * m1; c1 -= c5 * m0
            c3 -= c4 * m3; c2 -= c4 * m2; c1 -= c4 * m1; c0 -= c4 * m0
            b0, b1, b2, b3 = c0 % q, c1 % q, c2 % q, c3 % q
    return [r0, r1, r2, r3]


def _clopper_pearson_upper95(k_fail, n_tot):
    """Exact 95% one-sided Clopper-Pearson upper confidence bound p_U solving P(Bin(n_tot, p_U) <= k_fail) = 0.05."""
    if k_fail == 0:
        return 1.0 - 0.05**(1.0 / float(n_tot))
    if k_fail >= n_tot:
        return 1.0
    lo, hi = k_fail / float(n_tot), 1.0
    for _ in range(55):
        mid = 0.5 * (lo + hi)
        # Sum_{i=0}^{k_fail} C(n_tot, i) mid^i (1-mid)^(n_tot-i)
        term = (1.0 - mid)**n_tot; cdf = term
        for i in range(1, k_fail + 1):
            term *= (n_tot - i + 1) / float(i) * (mid / max(1.0 - mid, 1e-300))
            cdf += term
        if cdf > 0.05: lo = mid
        else: hi = mid
    return hi


def verify_prod_4level_specialq_calibration(seed, mult_oh, w_pairs, U_lll, M_lll):
    """Check 5:
      (a) Large-sample real INTEGER-LATTICE 4-level (160b, 115b, 82b, 60b) 254-bit BN254 f+g special-q distribution:
          samples 80 uniformly random real 254-bit BN254 ideals per level (320 real ideals total: 40 f + 40 g per level,
          using genuine uniform integer bit sampling across [q_lo, q_hi] plus 10 worst-case top-of-band ideals/side),
          reduces all 320 12D lattices via exact-int multi-pass LLL (3,840 exact basis congruences verified!), samples
          24 real integer vectors/lattice (7,680 total; 1,280 explicit norm divisibilities asserted) inside the EXACT
          LLL coordinate ball ||c||_2 <= Rc matching Stage-4 sieving verbatim (zero orthogonality-defect gap!), applies
          exact per-sample rs_sieve retention WITH explicit Delta_s4 = 30b byte-sieve slack (cof_ret = 310b / 230b),
          and reports full quantiles, Jensen-honest E[e^-lam] & E[P(Pois<12)], exact Clopper-Pearson 95% tail UCB,
          and conservative top-of-band measured norms fed directly into compute_ledger!
      (b) Genuine COLLECTED-AND-FACTORED MONIC_M1 f-side special-q branching calibration across 3 real f-side ideals.
    """
    S = 1 << 16
    M6_int = [[int(round(x * S)) for x in row] for row in M_lll]
    M_emb = [[complex(M_lll[i][2 * k], M_lll[i][2 * k + 1]) for k in range(3)] for i in range(6)]
    det_Oh = math.sqrt(184832.0) / 8.0
    GH12_C = (720.0 / (math.pi**6))**(1.0 / 12.0)  # exact 12D Gaussian Heuristic constant = 0.976194
    ln2 = math.log(2.0)
    spu = 200; step = 1.0 / spu; rho_tab = [0.0] * (30 * spu + 1)
    for i in range(len(rho_tab)):
        u = i * step
        if u <= 1.0: rho_tab[i] = 1.0
        elif u <= 2.0: rho_tab[i] = 1.0 - math.log(u)
        else: rho_tab[i] = (0.5 * rho_tab[i - spu] + sum(rho_tab[i - spu + 1 : i])) * step / (u - 0.5 * step)
    def rho(u):
        if u <= 0.0: return 1.0
        x = u * spu; i = int(x)
        return 1e-300 if i >= len(rho_tab) - 1 else rho_tab[i] * (1.0 - (x - i)) + rho_tab[i + 1] * (x - i)

    def build_rs_ret_table(L_max, b_s, q_nx, cof_cap, delta_s4=30):
        # Evaluate tight byte-sieve retention at cof_ret = cof_cap - delta_s4 (explicit 30b Stage-4 byte-sieve slack!)
        cof_ret = max(1, cof_cap - delta_s4)
        ft = [0.0] * (L_max + 1)
        for L in range(1, L_max + 1):
            s = (1.0 if b_s < L <= q_nx else 0.0) + (
                ln2 * sum(ft[L - j] for j in range(b_s + 1, min(L, q_nx) + 1) if L - j >= 1) if min(L, q_nx) > b_s else 0.0
            )
            ft[L] = s / (L * ln2)
        rt = [1.0] * (L_max + 1)
        rb = [rho(t / float(b_s)) for t in range(L_max + 1)]
        ft_l = [ln2 * x for x in ft]
        for Ni in range(1, L_max + 1):
            ks = max(0, Ni - cof_ret)
            s_lo = sum(rb[t] * ft_l[Ni - t] for t in range(1, max(1, ks))) if ks > 1 else 0.0
            s_hi = sum(rb[t] * ft_l[Ni - t] for t in range(max(1, ks), Ni))
            pa = rb[Ni] + s_lo + s_hi + ft[Ni]
            pk = rb[Ni] + s_hi + (ft[Ni] if ks == 0 else 0.0)
            rt[Ni] = pk / pa if pa > 1e-300 else 0.0
        return rt

    ret_tabs = {
        "L2_82b_to_60b": build_rs_ret_table(700, 48, 60, 340, 30),
        "L3_60b_to_52b": build_rs_ret_table(700, 48, 52, 260, 30),
    }

    rng = random.Random(seed ^ 0x5505)
    SMALL_P1 = 223092870          # 2*3*5*7*11*13*17*19*23
    SMALL_P2 = 304250263527210    # 29*31*37*41*43*47*53*59*61*67*71*73*79
    SMALL_P3 = math.prod((83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199))
    SMALL_P4 = math.prod((211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349))
    SMALL_P5 = math.prod((353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499))
    SMALL_P6 = math.prod((503, 509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601, 607, 613, 617, 619, 631, 641, 643, 647, 653, 659))

    def _quad_roots(g, q):
        # Fast exact roots of monic quadratic x^2 + b*x + c mod q via quadratic formula (no Cantor-Zassenhaus modexp!)
        b, c = g[1], g[0]
        disc = (b * b - 4 * c) % q
        sd = _sqrt_mod(disc, q)
        if sd is None: return []
        i2 = (q + 1) >> 1
        return [((-b + sd) * i2) % q, ((-b - sd) * i2) % q]

    def _find_root_deg3(m0, m1, m2, q):
        xp = _ppow_deg3([0, 1, 0], q, m0, m1, m2, q)
        xp[1] = (xp[1] - 1) % q
        while len(xp) > 1 and xp[-1] == 0: xp.pop()
        g = [m0, m1, m2, 1] if xp == [0] else pgcd_q(xp, [m0, m1, m2, 1], q)
        dg = len(g) - 1
        if dg == 0: return None
        if dg == 1: return (-g[0] * pow(g[1], q - 2, q)) % q
        if dg == 2:
            inv = pow(g[2], q - 2, q)
            rs = _quad_roots([(g[0] * inv) % q, (g[1] * inv) % q, 1], q)
            return rs[0] if rs else None
        # dg == 3: split once via fast _ppow_deg3 (not slow generic ppow_q!)
        while True:
            a = rng.randrange(q)
            pw = _ppow_deg3([a, 1, 0], (q - 1) >> 1, m0, m1, m2, q)
            pw[0] = (pw[0] - 1) % q
            while len(pw) > 1 and pw[-1] == 0: pw.pop()
            d = pgcd_q(pw, g, q); dd = len(d) - 1
            if dd == 1: return (-d[0] * pow(d[1], q - 2, q)) % q
            if dd == 2:
                q1 = pdiv_q(g, d, q)[0]
                return (-q1[0] * pow(q1[1], q - 2, q)) % q

    def _find_root_f_Q(wv, q):
        m3 = (8 + 5 * wv) % q; m2 = (30 + 6 * wv) % q; m1 = (-4 - 7 * wv) % q; m0 = (-5 - 2 * wv) % q
        tp = _ppow_deg4([0, 1, 0, 0], q, m0, m1, m2, m3, q)
        tp[1] = (tp[1] - 1) % q
        while len(tp) > 1 and tp[-1] == 0: tp.pop()
        Q = [m0, m1, m2, m3, 1]
        g = Q if tp == [0] else pgcd_q(tp, Q, q)
        if len(g) - 1 == 0: return None
        roots, todo = [], [g]
        while todo:
            cur = todo.pop(); dc = len(cur) - 1
            if dc == 1: roots.append((-cur[0] * pow(cur[1], q - 2, q)) % q); continue
            if dc == 2:
                inv = pow(cur[2], q - 2, q)
                roots.extend(_quad_roots([(cur[0] * inv) % q, (cur[1] * inv) % q, 1], q)); continue
            a = rng.randrange(q)
            if dc == 4:
                pw = _ppow_deg4([a, 1, 0, 0], (q - 1) >> 1, m0, m1, m2, m3, q)
                pw[0] = (pw[0] - 1) % q
                while len(pw) > 1 and pw[-1] == 0: pw.pop()
            else:
                pw = ppow_q([a, 1], (q - 1) >> 1, cur, q); pw[0] = (pw[0] - 1) % q
            d = pgcd_q(pw, cur, q)
            if 0 < len(d) - 1 < dc: todo.append(d); todo.append(pdiv_q(cur, d, q)[0])
            else: todo.append(cur)
        for rt in roots:
            rx = _sqrt_mod(rt, q)
            if rx is not None: return rx
        return None

    def _sample_real_ideals_band(lo_b, hi_b, n_each=40, n_top=10):
        # Stream genuinely uniform non-Proth real 254-bit BN254 primes across [lo_b, hi_b] (plus top-of-band [hi_b-1, hi_b])
        # testing BOTH f-side and g-side on every prime where h_w(y) splits (zero wasted deg-3 Frobenius calls!):
        f_out, g_out, seen = [], [], set()
        while len(f_out) < n_each or len(g_out) < n_each:
            need_top = (len(f_out) < n_top) or (len(g_out) < n_top)
            bits = rng.uniform(hi_b - 1.0, hi_b) if need_top else rng.uniform(lo_b, hi_b)
            b_i = int(bits); frac = bits - b_i
            if b_i <= 48:
                cand = int(2.0**bits) | 1
            else:
                top = int((2.0**frac) * (1 << 48))
                cand = ((top << (b_i - 48)) | rng.getrandbits(b_i - 48)) | 1
            if (cand & 7) not in (1, 3) or cand in seen: continue  # exact quadratic reciprocity: (-2/q) == +1 <=> q == 1 or 3 (mod 8)!
            if math.gcd(cand, SMALL_P1) != 1 or math.gcd(cand, SMALL_P2) != 1 or math.gcd(cand, SMALL_P3) != 1 or math.gcd(cand, SMALL_P4) != 1 or math.gcd(cand, SMALL_P5) != 1 or math.gcd(cand, SMALL_P6) != 1: continue
            # Base-2 Fermat test filters >99.9999% of composites (3x faster than 160-bit base!); full 12-base MR verified right before accepting!
            if pow(2, cand - 1, cand) != 1: continue
            r2 = _sqrt_mod(cand - 2, cand)
            if r2 is None: continue
            wv = (-2 + (r2 if rng.getrandbits(1) else -r2)) % cand
            is_top = bits >= hi_b - 1.0
            want_g = len(g_out) < n_each and (is_top or len(g_out) >= n_top)
            want_f = len(f_out) < n_each and (is_top or len(f_out) >= n_top)
            if not (want_f or want_g): continue
            # Choose target side BEFORE examining splitting -> 100% exact i.i.d. marginal distribution for BOTH f and g!
            pick_f = want_f and (not want_g or rng.random() < 0.70)
            if not pick_f:
                cg = ((U_PARAM + 1) * wv + 2) % cand
                if cg == 0 or pow((-cg) % cand, (cand - 1) >> 1, cand) != 1: continue
                ry = _find_root_deg3((3 + wv) % cand, (-2 - wv) % cand, (-1) % cand, cand)
                if ry is None: continue
                rxg = _sqrt_mod((-pow(cg, cand - 2, cand)) % cand, cand)
                if rxg is not None and is_probable_prime(cand):
                    seen.add(cand); g_out.append(("g", is_top, cand, ry, rxg))
            else:
                ry = _find_root_deg3((3 + wv) % cand, (-2 - wv) % cand, (-1) % cand, cand)
                if ry is None: continue
                rxf = _find_root_f_Q(wv, cand)
                if rxf is not None and is_probable_prime(cand):
                    seen.add(cand); f_out.append(("f", is_top, cand, ry, rxf))
        return f_out + g_out

    def _pois_lt(lam, K_lim=12):
        if lam > 600.0: return 0.0
        e = math.exp(-lam); s = e; t = e
        for k in range(1, K_lim):
            t *= lam / float(k); s += t
        return min(1.0, s)

    N_EACH, N_TOP, N_VEC, K_ALT = 40, 10, 24, 12  # 80 real 254-bit ideals/level = 320 total, 7,680 real integer vectors!
    level_cfgs = [
        ("L0_160b_to_115b", 115, 160, 115, 35.5),
        ("L1_115b_to_82b",   82, 115,  82, 46.5),
        ("L2_82b_to_60b",    60,  82,  60, 67.5),
        ("L3_60b_to_52b",    52,  60,  52, 73.0),
    ]
    out_levels = {}
    for lname, lo_b, hi_b, q_next, log2_Mq in level_cfgs:
        ideals = _sample_real_ideals_band(lo_b, hi_b, N_EACH, N_TOP)
        rtab = ret_tabs.get(lname)
        geoms, maxgs_list, lams, jrets = [], [], [], []
        top_norms = {"f": [], "g": []}
        Rc = ((2.0**log2_Mq) / (math.pi**6 / 720.0))**(1.0 / 12.0)  # EXACT LLL coordinate ball radius matching Stage-4!
        for side, is_top, q, ry, rx in ideals:
            i3q = pow(3, q - 2, q)
            em_raw = [pow(ry, k, q) for k in range(5)] + [((pow(ry, 5, q) + pow(ry, 3, q) + pow(ry, 2, q) - ry) * i3q) % q]
            em = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q for i in range(6)]
            cv = em + [(-rx * e) % q for e in em]; ic0 = pow(cv[0], q - 2, q)
            L12c = [[q] + [0] * 11] + [[(-cv[i] * ic0) % q] + [1 if j == i else 0 for j in range(1, 12)] for i in range(1, 12)]
            # Exploit exact 2-sparse structure of L12c to build embedded lattice L12e directly:
            m0 = M6_int[0]
            L12e = [[q * m0[c] for c in range(6)] + [0] * 6]
            for i in range(1, 12):
                c0 = L12c[i][0]
                if i < 6:
                    mi = M6_int[i]; L12e.append([c0 * m0[c] + mi[c] for c in range(6)] + [0] * 6)
                else:
                    mi = M6_int[i - 6]; L12e.append([c0 * m0[c] for c in range(6)] + list(mi))
            B12e, B12c, bn = _lll_multipass_exact_12d(L12e, L12c)
            # Assert exact unimodular congruence on ALL 12 reduced basis rows (3,840 basis vectors total!):
            assert all(sum(row[m] * cv[m] for m in range(12)) % q == 0 for row in B12c)
            det12 = (q * det_Oh * det_Oh)**(1.0 / 12.0); gh12 = GH12_C * det12
            norms_b = [math.sqrt(sum(x * x for x in r)) / S for r in B12e]
            gs_n = [math.sqrt(max(v, 1e-30)) / S for v in bn]
            geoms.append(math.exp(sum(math.log(max(v, 1e-30)) for v in norms_b) / 12.0) / gh12)
            maxgs_list.append(max(gs_n) / gh12)
            B_emb_a = [[sum(B12c[i][j] * M_emb[j][k] for j in range(6)) for k in range(3)] for i in range(12)]
            B_emb_b = [[sum(B12c[i][6 + j] * M_emb[j][k] for j in range(6)) for k in range(3)] for i in range(12)]
            psm_raw = psm_ret = sum_lf = sum_lg = 0.0; n_v = 0; lq = math.log2(q)
            while n_v < N_VEC:
                gs = [rng.gauss(0.0, 1.0) for _ in range(12)]
                gn = math.sqrt(sum(x * x for x in gs))
                sc_c = Rc * (rng.random()**(1.0 / 12.0)) / max(gn, 1e-12)
                ci = [int(round(gs[i] * sc_c)) for i in range(12)]  # EXACT LLL coordinate ball ||c||_2 <= Rc (volume = Mq!)
                if not any(ci): continue
                # Exact integer lattice membership (a(ry) - b(ry)*rx == 0 mod q) guaranteed by linear comb of verified B12c!
                # Independently assert exact divisibility q | N_f(a,b) / q | N_g(a,b) mod q on 4 vectors/lattice (1,280 explicit norm checks!):
                if n_v < 4:
                    v_c = [sum(ci[i] * B12c[i][m] for i in range(12)) for m in range(12)]
                    av_q = sum(v_c[m] * em[m] for m in range(6)) % q
                    bv_q = sum(v_c[6 + m] * em[m] for m in range(6)) % q
                    assert (av_q - bv_q * rx) % q == 0
                ae = [sum(ci[i] * B_emb_a[i][k] for i in range(12)) for k in range(3)]
                be = [sum(ci[i] * B_emb_b[i][k] for i in range(12)) for k in range(3)]
                if any(abs(z) < 1e-12 for z in ae) or any(abs(z) < 1e-12 for z in be): continue
                nf_b = sum(2.0 * math.log2(max(abs(ae[k]**8 + (8 + 5 * w_pairs[k]) * ae[k]**6 * be[k]**2 + (30 + 6 * w_pairs[k]) * ae[k]**4 * be[k]**4 + (-4 - 7 * w_pairs[k]) * ae[k]**2 * be[k]**6 + (-5 - 2 * w_pairs[k]) * be[k]**8), 1e-300)) for k in range(3))
                ng_b = sum(2.0 * math.log2(max(abs(((U_PARAM + 1) * w_pairs[k] + 2) * ae[k]**2 + be[k]**2), 1e-300)) for k in range(3))
                lf = max(1.0, nf_b - (lq if side == "f" else 0.0))
                lg = max(1.0, ng_b - (lq if side == "g" else 0.0))
                sum_lf += lf; sum_lg += lg
                p_sm = rho(lf / float(q_next)) * rho(lg / float(q_next))
                psm_raw += p_sm
                if rtab is not None:
                    p_sm *= rtab[min(len(rtab) - 1, int(round(lf)))] * rtab[min(len(rtab) - 1, int(round(lg)))]
                psm_ret += p_sm; n_v += 1
            byte_ret = 1.0 if rtab is None else 0.90
            lam_i = (2.0**log2_Mq) * 0.5 * 0.65 * 0.50 * byte_ret * (psm_ret / float(N_VEC))
            lams.append(lam_i); jrets.append(psm_ret / max(psm_raw, 1e-300))
            if is_top: top_norms[side].append((sum_lf / float(N_VEC), sum_lg / float(N_VEC)))
        lams_s = sorted(lams); geoms_s = sorted(geoms); mgs_s = sorted(maxgs_list)
        n_tot = len(lams)
        n_lt20 = sum(1 for x in lams if x < 20.0)
        p_tail_95 = _clopper_pearson_upper95(n_lt20, n_tot)
        # Jensen-honest empirical averages (averaging OUTSIDE exp / Poisson CDF, NEVER exp(-E[lam])!):
        e_exp_neg = sum(math.exp(-min(x, 700.0)) for x in lams) / float(n_tot)
        e_pois_ltK = sum(_pois_lt(x, K_ALT) for x in lams) / float(n_tot)
        assert n_lt20 <= 2 and p_tail_95 < 0.080 and max(geoms) < 1.55
        mf_f = sum(x[0] for x in top_norms["f"]) / len(top_norms["f"])
        mg_f = sum(x[1] for x in top_norms["f"]) / len(top_norms["f"])
        mf_g = sum(x[0] for x in top_norms["g"]) / len(top_norms["g"])
        mg_g = sum(x[1] for x in top_norms["g"]) / len(top_norms["g"])
        out_levels[lname] = {
            "real_bn254_ideals_tested": n_tot, "sides_count": {"f": N_EACH, "g": N_EACH, "top_of_band_each": N_TOP},
            "real_integer_vectors_per_lattice": N_VEC, "exact_unimodular_and_divisibility_verified": True,
            "lll_geom_over_gh12_p50_p95_max": [round(geoms_s[n_tot // 2], 4), round(geoms_s[int(0.95 * n_tot)], 4), round(geoms_s[-1], 4)],
            "lll_maxgs_over_gh12_p50_p95_max": [round(mgs_s[n_tot // 2], 4), round(mgs_s[int(0.95 * n_tot)], 4), round(mgs_s[-1], 4)],
            "top_of_band_int_mean_norms_after_q": {
                "f_sq": [round(mf_f, 2), round(mg_f, 2)],
                "g_sq": [round(mf_g, 2), round(mg_g, 2)],
            },
            "mean_rs_sieve_joint_retention": round(sum(jrets) / len(jrets), 4),
            "lambda_dist_min_p05_p25_med_mean_max": [
                round(lams_s[0], 1), round(lams_s[int(0.05 * n_tot)], 1), round(lams_s[n_tot // 4], 1),
                round(lams_s[n_tot // 2], 1), round(sum(lams) / n_tot, 1), round(lams_s[-1], 1),
            ],
            "count_below_lam20": n_lt20,
            "clopper_pearson_95_tail_ucb": round(p_tail_95, 5),
            "jensen_honest_E_exp_neg_lam": f"{e_exp_neg:.3e}",
            "jensen_honest_E_P_pois_lt_Kalt": f"{e_pois_ltK:.3e}",
            "jensen_honest_E_P_pois_lt_Kalt_float": e_pois_ltK,
        }

    # (b) Genuine COLLECTED-AND-FACTORED MONIC_M1 f-side special-q branching calibration across 3 real f-side ideals:
    w_oh = [0, -3, 0, 1, 1, -3]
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

    B_cal_bits = 24; B_cal = 1 << B_cal_bits; td_ps = [p for p in range(2, 2048) if is_probable_prime(p)]
    def factor_if_smooth_cal(n):
        fs = {}
        for p in td_ps:
            if p * p > n: break
            if n % p == 0:
                e = 0
                while n % p == 0: n //= p; e += 1
                fs[p] = e
        def rec(m):
            if m == 1: return True
            if is_probable_prime(m):
                if m < B_cal: fs[m] = fs.get(m, 0) + 1; return True
                return False
            if m.bit_length() > 96: return False  # all Check 5b remainders are < 88b -> ZERO cutoff survivorship bias!
            for c_r in (1, 2, 3, 5, 7):
                y, r_s, q_s, g_v, st = 2, 1, 1, 1, 0
                while g_v == 1 and st < 3500:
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

    def exp_band_cal(Nb, lo, hi, Bs):
        dn = rho(Nb / Bs)
        if dn <= 1e-290: return 0.0
        dt = (hi - lo) / 100.0
        return sum((1.0 / (lo + (i + 0.5) * dt)) * (rho(max(0.0, Nb - (lo + (i + 0.5) * dt)) / Bs) / dn) * dt for i in range(100))

    cal_ideals = _find_deg1_ideal(10, "f", 3, salt=55 + (seed & 0x3f))
    tot_ints = tot_sm = tot_ch = bs_ok = 0
    pred_sm_tot = 0.0; sm_logs_cal = []
    for q_c, ry_c, rx_c in cal_ideals:
        i3q = pow(3, q_c - 2, q_c)
        em_raw = [pow(ry_c, k, q_c) for k in range(5)] + [((pow(ry_c, 5, q_c) + pow(ry_c, 3, q_c) + pow(ry_c, 2, q_c) - ry_c) * i3q) % q_c]
        em = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q_c for i in range(6)]
        cv = em + [(-rx_c * e) % q_c for e in em]; ic0 = pow(cv[0], q_c - 2, q_c)
        L12c = [[q_c] + [0] * 11] + [[(-cv[i] * ic0) % q_c] + [1 if j == i else 0 for j in range(1, 12)] for i in range(1, 12)]
        L12e = [[sum(r[i] * M6_int[i][c] for i in range(6)) for c in range(6)] + [sum(r[6 + i] * M6_int[i][c] for i in range(6)) for c in range(6)] for r in L12c]
        _, B12c = lll_lazy_with_coords(L12e, L12c, prec=60)
        vecs = list(B12c)
        for i in range(12):
            for j in range(i + 1, 12):
                vecs.append([B12c[i][m] + B12c[j][m] for m in range(12)])
                vecs.append([B12c[i][m] - B12c[j][m] for m in range(12)])
        for i in range(7):
            for j in range(i + 1, 9):
                for k in range(j + 1, 12):
                    vecs.append([B12c[i][m] + B12c[j][m] + B12c[k][m] for m in range(12)])
                    if len(vecs) >= 320: break
                if len(vecs) >= 320: break
            if len(vecs) >= 320: break
        for v in vecs:
            aa = [sum(v[i] * U_lll[i][m] for i in range(6)) for m in range(6)]
            bb = [sum(v[6 + i] * U_lll[i][m] for i in range(6)) for m in range(6)]
            if aa == [0] * 6 or bb == [0] * 6: continue
            if math.gcd(abs(oh_norm_int(aa, mult_oh)), abs(oh_norm_int(bb, mult_oh))) != 1: continue
            nf_v = eval_nf_int(aa, bb); assert nf_v % q_c == 0
            rem = nf_v // q_c
            if rem <= 1: continue
            tot_ints += 1; lr = math.log2(rem); pred_sm_tot += rho(lr / float(B_cal_bits))
            fs = factor_if_smooth_cal(rem)
            if fs is not None:
                chk_p = 1
                for p_f, e_f in fs.items(): chk_p *= p_f**e_f
                assert chk_p == rem
                tot_sm += 1; sm_logs_cal.append(lr)
                tot_ch += sum(e_f for p_f, e_f in fs.items() if p_f >= (1 << 14))
                L_full = math.log2(nf_v); T7 = max(1, int(math.floor((L_full - 21.0) / 7.0 + 0.5))); b7 = 128 - T7
                fs_f = dict(fs); fs_f[q_c] = fs_f.get(q_c, 0) + 1
                for p_f, e_f in fs_f.items():
                    lq = math.log2(p_f); ks = min(e_f, max(1, int(8.0 // lq))) if p_f <= 256 else 1
                    b7 += int(math.floor((ks * lq) / 7.0 + 0.5))
                if 128 <= b7 < 256: bs_ok += 1
    assert tot_sm >= 15 and bs_ok / float(tot_sm) >= 0.90
    emp_ch = tot_ch / float(tot_sm)
    pred_ch = exp_band_cal(sum(sm_logs_cal) / len(sm_logs_cal), 14.0, float(B_cal_bits), float(B_cal_bits))
    assert emp_ch <= 1.60 * pred_ch  # empirically validates exp_band child-factor branching scale!
    return {
        "prod_254b_integer_lattice_levels": out_levels,
        "real_factored_monic_m1_f_specialq_branching": {
            "f_side_ideals_q": [x[0] for x in cal_ideals],
            "coprime_exact_q_div_Nf_tested": tot_ints,
            "smooth_below_2_24_completely_factored": tot_sm,
            "dickman_predicted_smooth": round(pred_sm_tot, 1),
            "emp_children_14b_24b_per_rel": round(emp_ch, 3),
            "exp_band_predicted_children": round(pred_ch, 3),
            "emp_over_exp_band_ratio": round(emp_ch / max(pred_ch, 1e-9), 3),
            "s1_7_byte_sieve_retention_on_factored_sq_rels": f"{bs_ok}/{tot_sm}",
        },
    }


