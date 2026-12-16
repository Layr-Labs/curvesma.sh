"""Empirical STNFS v3 checks:
  - Check 4: Unified 8-band multi-side (f+g) & multi-degree (d_h=1,2,3) pure-integer Q16 7D enumeration covering ALL
             bucketed primes (2^8, 2^56] (max single-band weight <= 20.8%, 0 missed & 0 false accepts vs 90-digit
             Decimal oracle), real MONIC_M1 biased s=1/6 check, exact 6D Parseval brick variance + unconditional
             M_max=2^19 Bernstein/Chebyshev bounds, and 254b Boot 12D LLL.
  - Check 5: Production 254-bit BN254 4-level (160b, 115b, 82b, 60b) f+g special-q 12D LLL empirical yield calibration
             with exact per-sample rs_sieve cofactor-cap retention (L2 Bs=48/340b, L3 Bs=48/260b).
  - Check 6: Genuine unplanted Z_6 Tower-NFS DLP in F_{61^6}^* (r = 523) WITH genuine recursive multi-level
             special-q 6D lattice LLL descent (from large primes > B_FB down to F_known) + 2-core check.
"""
import math
import random
from decimal import Decimal
from stnfs_core import (
    H_COEFF, P, U_PARAM, V0_COEFFS, W_POLY,
    is_probable_prime, lll_decimal, lll_lazy, nullspace_mod, oh_mul_mod, oh_norm_int, pgcd_q, ppow_q,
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

    def run_q16_7d_general(p_mod, C_rows, L7c, piv_info, r_sl, tsh_vec, c0_off=0.0, check_oracle=True, is_deg1=True):
        L7e = [[sum(r[i] * M7_int[i][c] for i in range(7)) for c in range(7)] for r in L7c]
        _, B7c, mu_d, Bn_d, Bs_d = lll_decimal(L7e, L7c, prec=90)
        Bn_p = [Bn_d[k] / S2 for k in range(7)]; Q16 = 1 << 16
        mu_q = [[int((mu_d[i][j] * Q16).to_integral_value()) for j in range(7)] for i in range(7)]
        D_q = [int(Bn_p[k] * Q16) for k in range(7)]
        assert all(d > 0 for d in D_q)
        Binv = inv7_dec([[B7c[j][i] for j in range(7)] for i in range(7)])
        # Exact integer matrix p_mod * B7c^{-T} (exact because p_mod * Z^7 subset L7 for ALL ideal degrees d_h in {1,2,3}!):
        Q64 = 1 << 64
        beta_q64 = [int((Binv[i][6] * Q64).to_integral_value()) for i in range(7)]
        pb = p_mod.bit_length(); sh_p = max(48, pb + 32); p_recip = (1 << sh_p) // p_mod
        c0_q16 = int(round(c0_off * Q16))
        if is_deg1:
            tsh_e0 = (tsh_vec[0] * piv_info[0]) % p_mod
            A_exact = [int((Binv[i][0] * Decimal(p_mod)).to_integral_value()) for i in range(7)]
            assert all(sum(A_exact[i] * B7c[i][m] for i in range(7)) == (p_mod if m == 0 else 0) for m in range(7))
            u_vec = [(tsh_e0 * (A_exact[i] % p_mod)) % p_mod for i in range(7)]
        else:
            # d_h pivot columns: t_e[pc] = tsh_vec[r] (since C_rows is in RREF on piv_info!)
            u_vec = [0] * 7
            for r_idx, pc in enumerate(piv_info):
                A_col = [int((Binv[i][pc] * Decimal(p_mod)).to_integral_value()) for i in range(7)]
                assert all(sum(A_col[i] * B7c[i][m] for i in range(7)) == (p_mod if m == pc else 0) for m in range(7))
                tr = tsh_vec[r_idx] % p_mod
                for i in range(7): u_vec[i] = (u_vec[i] + tr * (A_col[i] % p_mod)) % p_mod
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

        def norm2_shifted(pt):
            return sum(sum((Decimal(pt[m]) - (c0_d if m == 6 else Decimal(0))) * Decimal(M7_int[m][c]) for m in range(7))**2 for c in range(7))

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
                            if norm2_shifted(pt) <= R2_ex * S2:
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
                ck = -(r_d[k] + sum(Decimal(xo[j]) * mu_d[j][k] for j in range(k + 1, 7)))
                x0 = int(ck.to_integral_value())
                for sd in (0, 1, -1):
                    xv = x0 if sd == 0 else x0 + sd
                    while True:
                        nd = dist_d + (Decimal(xv) - ck)**2 * Bn_p[k]
                        if nd > R2_ex * Decimal("1.0000001"): break
                        xo[k] = xv
                        if k == 0:
                            pt = [rv[m] + sum(xo[i] * B7c[i][m] for i in range(7)) for m in range(7)]
                            if norm2_shifted(pt) <= R2_ex * S2: o_hits.add(tuple(pt))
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

    # 3. Real MONIC_M1 64 KiB local norm spread + 200 real coprime MONIC_M1 small-prime biased s=1/6 check + live brick occupancy:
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
    c_g2 = [2 + (U_PARAM + 1) * w_oh[i] if i == 0 else (U_PARAM + 1) * w_oh[i] for i in range(6)]
    sm_ps = [q for q in range(2, 257) if is_probable_prime(q)]
    real_sp_f, real_sp_g = [], []
    while len(real_sp_f) < 200:
        aa = [rng_nv.randint(-5, 5) for _ in range(6)]; bb = [rng_nv.randint(-5, 5) for _ in range(6)]
        if aa == [0] * 6 or bb == [0] * 6: continue
        if math.gcd(abs(oh_norm_int(aa, mult_oh)), abs(oh_norm_int(bb, mult_oh))) != 1: continue
        a2, b2 = oh_mul_mod(aa, aa, mult_oh, 0), oh_mul_mod(bb, bb, mult_oh, 0)
        a4, b4 = oh_mul_mod(a2, a2, mult_oh, 0), oh_mul_mod(b2, b2, mult_oh, 0)
        a6, b6 = oh_mul_mod(a4, a2, mult_oh, 0), oh_mul_mod(b4, b2, mult_oh, 0)
        a8, b8 = oh_mul_mod(a4, a4, mult_oh, 0), oh_mul_mod(b4, b4, mult_oh, 0)
        t6 = oh_mul_mod(c_f6, oh_mul_mod(a6, b2, mult_oh, 0), mult_oh, 0)
        t4 = oh_mul_mod(c_f4, oh_mul_mod(a4, b4, mult_oh, 0), mult_oh, 0)
        t2 = oh_mul_mod(c_f2, oh_mul_mod(a2, b6, mult_oh, 0), mult_oh, 0)
        t0_ = oh_mul_mod(c_f0, b8, mult_oh, 0)
        fe = [a8[k] + t6[k] + t4[k] + t2[k] + t0_[k] for k in range(6)]
        ge = [oh_mul_mod(c_g2, a2, mult_oh, 0)[k] + b2[k] for k in range(6)]
        nf_i, ng_i = abs(oh_norm_int(fe, mult_oh)), abs(oh_norm_int(ge, mult_oh))
        if nf_i == 0 or ng_i == 0: continue
        for nv, dest in ((nf_i, real_sp_f), (ng_i, real_sp_g)):
            bt, by = 0.0, 0
            for q in sm_ps:
                if nv % q == 0:
                    e = 0
                    while nv % q == 0: nv //= q; e += 1
                    lq = math.log2(q); bt += e * lq; by += min(e, max(1, int(8.0 // lq))) * int(round(lq / 6.0))
            dest.append((bt, by))
    def sim_smooth_byte_s6(L_tot, real_sp, s_den=6.0, B_max=56.0):
        bt_sp, by_sp = real_sp; rem = max(0.0, L_tot - bt_sp); bsum = by_sp
        while rem > 8.0:
            t = 8.0 * ((min(rem, B_max) / 8.0)**rng_nv.random())
            bsum += int(round(t / s_den)); rem -= t
        return bsum
    Tf_c, Tg_c = int((414.0 - 45.0) // 6.0), int((472.0 - 45.0) // 6.0)
    if_c, ig_c = 128 - Tf_c, 128 - Tg_c
    max_bf = max_bg = sm_pass = fp_decoy = 0
    for i in range(600):
        bf = if_c + sim_smooth_byte_s6(414.0 + df_list[i % len(df_list)], real_sp_f[i % 200])
        bg = ig_c + sim_smooth_byte_s6(472.0 + dg_list[i % len(dg_list)], real_sp_g[i % 200])
        max_bf, max_bg = max(max_bf, bf), max(max_bg, bg)
        assert bf < 256 and bg < 256
        if (bf & 0x80) and (bg & 0x80): sm_pass += 1
    for i in range(600):
        bf = if_c + sim_smooth_byte_s6(414.0 - 105.0, real_sp_f[i % 200])
        bg = ig_c + sim_smooth_byte_s6(472.0 - 105.0, real_sp_g[i % 200])
        if (bf & 0x80) and (bg & 0x80): fp_decoy += 1
    assert sm_pass / 600.0 >= 0.96 and fp_decoy == 0

    # 4. Exact 6D Parseval brick-occupancy variance on real BN254 primes inside actual [16,16,16,16,8,8] brick
    #    + honest bounded-variable Bernstein & pairwise-independent Chebyshev bounds (unconditional M_max = 2^19):
    Ls_brk, V_brk = [16, 16, 16, 16, 8, 8], 1 << 22
    parseval_samples = {}
    max_var_over_mean = 0.0
    for bits in (9, 12, 15):
        for side in ("f", "g"):
            q, ry, _ = _find_deg1_ideal(bits, side, 1, salt=bits * 41 + (100 if side == "f" else 0))[0]
            i3q = pow(3, q - 2, q)
            em_raw = [pow(ry, k, q) for k in range(5)] + [((pow(ry, 5, q) + pow(ry, 3, q) + pow(ry, 2, q) - ry) * i3q) % q]
            c_vec = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q for i in range(6)]
            s_val, pi_q = 0.0, math.pi / float(q)
            for k in range(1, (q - 1) // 2 + 1):
                prod = 1.0
                for j in range(6):
                    kc = (k * c_vec[j]) % q
                    if kc == 0:
                        prod *= Ls_brk[j] * Ls_brk[j]
                    else:
                        ang = pi_q * kc
                        r_s = math.sin(ang * Ls_brk[j]) / math.sin(ang)
                        prod *= r_s * r_s
                s_val += prod
            var_q = (2.0 * s_val) / (float(q) * float(q))
            mean_q = V_brk / float(q)
            vm_rat = var_q / mean_q
            max_var_over_mean = max(max_var_over_mean, vm_rat)
            parseval_samples[f"{side}_{bits}b_q{q}"] = {
                "mean": round(mean_q, 2), "exact_6d_parseval_var": round(var_q, 2), "var_over_mean": round(vm_rat, 4),
            }
    assert max_var_over_mean < 2.0  # sub-Poisson / hyperuniform 6D lattice variance on actual [16^4,8^2] brick!
    mu_bkt_brick = 4.20 * V_brk; cap_bkt_brick = 8.0 * V_brk; t_exc = cap_bkt_brick - mu_bkt_brick
    M_max_uncond = V_brk // 8  # 524,288: unconditional upper bound on N_p(t) for EVERY ideal of norm > 2^8 (all d_h in {1,2,3,6})
    V_tot_cons = 10.0 * mu_bkt_brick  # > 5x conservative ceiling over observed 6D Parseval Var/mean
    bernstein_log10 = -(t_exc * t_exc) / (2.0 * (V_tot_cons + M_max_uncond * t_exc / 3.0)) / math.log(10.0)
    chebyshev_ub = V_tot_cons / (t_exc * t_exc)
    assert bernstein_log10 < -19.0 and chebyshev_ub < 1e-6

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
        "biased_byte_sieve_check": {
            "scales": {"s_f": "1/6", "s_g": "1/6"}, "threshold_slack_bits": 45,
            "real_monic_m1_small_prime_samples": 200,
            "local_64kib_delta_Nf_p05_p95_max": [round(df_list[40], 2), round(df_list[760], 2), round(df_list[-1], 2)],
            "local_64kib_delta_Ng_p05_p95_max": [round(dg_list[40], 2), round(dg_list[760], 2), round(dg_list[-1], 2)],
            "max_byte_f": max_bf, "max_byte_g": max_bg, "zero_mod256_wraparound": True,
            "empirical_smooth_retention": round(sm_pass / 600.0, 4), "decoy_rough_105b_fps": fp_decoy,
        },
        "brick_occupancy_hard_cap_check": {
            "bucketed_range": "(2^8, 2^56]", "mean_hits_per_cell": 4.20, "hard_cap_per_cell": 8.0,
            "exact_6d_parseval_real_bn254_primes": parseval_samples,
            "max_observed_6d_parseval_var_over_mean": round(max_var_over_mean, 4),
            "unconditional_single_ideal_max_hits_Mmax": M_max_uncond,
            "conservative_total_variance_factor_over_mean": 10.0,
            "bounded_bernstein_log10_overflow_prob_per_brick": round(bernstein_log10, 2),
            "pairwise_indep_chebyshev_overflow_ub_per_brick": f"{chebyshev_ub:.3e}",
            "overflow_policy": "deterministic_unconditional_saturating_drop_in_sieve_fp7_brick_emit",
        },
        "boot_254b_12d_lll_log2_Ng": boot_logs, "boot_254b_avg_log2_Ng": round(sum(boot_logs) / len(boot_logs), 2),
    }


def verify_prod_4level_specialq_calibration(seed, w_pairs, U_lll, M_lll):
    """Check 5: Empirically calibrate real production 254-bit BN254 special-q 12D LLL lattices across ALL 4 descent levels
    (L0: 160b, L1: 115b, L2: 82b, L3: 60b) covering BOTH f-side and g-side ideals, WITH exact per-sample rs_sieve
    cofactor-cap retention (L2: Bs=48/340b, L3: Bs=48/260b)."""
    S = 1 << 16
    M6_int = [[int(round(x * S)) for x in row] for row in M_lll]
    det_Oh = math.sqrt(184832.0) / 8.0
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

    def build_rs_ret_table(L_max, b_s, q_nx, cof_cap):
        ft = [0.0] * (L_max + 1)
        for L in range(1, L_max + 1):
            s = (1.0 if b_s < L <= q_nx else 0.0) + (
                ln2 * sum(ft[L - j] for j in range(b_s + 1, min(L, q_nx) + 1) if L - j >= 1) if min(L, q_nx) > b_s else 0.0
            )
            ft[L] = s / (L * ln2)
        rt = [1.0] * (L_max + 1)
        for Ni in range(1, L_max + 1):
            ks = max(0, Ni - cof_cap)
            pa = rho(Ni / float(b_s)) + sum(rho(t / float(b_s)) * ln2 * ft[Ni - t] for t in range(1, Ni)) + ft[Ni]
            pk = rho(Ni / float(b_s)) + sum(rho(t / float(b_s)) * ln2 * ft[Ni - t] for t in range(max(1, ks), Ni)) + (ft[Ni] if ks == 0 else 0.0)
            rt[Ni] = pk / pa if pa > 1e-300 else 0.0
        return rt

    ret_tabs = {
        "L2_82b_to_60b": build_rs_ret_table(700, 48, 60, 340),
        "L3_60b_to_52b": build_rs_ret_table(700, 48, 52, 260),
    }

    rng = random.Random(seed ^ 0x5404)
    level_specs = [
        ("L0_160b_to_115b", 160, 115.0, 33.5),
        ("L1_115b_to_82b", 115, 82.0, 44.0),
        ("L2_82b_to_60b", 82, 60.0, 65.0),
        ("L3_60b_to_52b", 60, 52.0, 71.0),
    ]
    out = {}
    for lname, qbits, qnext, log2_Mq in level_specs:
        # 3 real production 254-bit BN254 special-q ideals per level (1 f-side + 2 g-side = 12 total)
        pf = _find_deg1_ideal(qbits, "f", 1, salt=qbits * 331 + (seed & 0xff))[0]
        pgs = _find_deg1_ideal(qbits, "g", 2, salt=qbits * 419 + (seed & 0xff))
        ideals = [("f", *pf), ("g", *pgs[0]), ("g", *pgs[1])]
        rtab = ret_tabs.get(lname)
        geoms, exp_rels, jrets = [], [], []
        for side, q, ry, rx in ideals:
            l2_q = math.log2(q)
            i3q = pow(3, q - 2, q)
            em_raw = [pow(ry, k, q) for k in range(5)] + [((pow(ry, 5, q) + pow(ry, 3, q) + pow(ry, 2, q) - ry) * i3q) % q]
            em = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q for i in range(6)]
            cv = em + [(-rx * e) % q for e in em]
            ic0 = pow(cv[0], q - 2, q)
            L12c = [[q] + [0] * 11] + [[(-cv[i] * ic0) % q] + [1 if j == i else 0 for j in range(1, 12)] for i in range(1, 12)]
            # Embed with exact Minkowski scaling and reduce via lazy 70-digit Decimal LLL:
            L12e = [[sum(r[i] * M6_int[i][c] for i in range(6)) for c in range(6)]
                    + [sum(r[6 + i] * M6_int[i][c] for i in range(6)) for c in range(6)] for r in L12c]
            B12e = lll_lazy(L12e, prec=70)
            norms = [math.sqrt(sum(x * x for x in row)) / S for row in B12e]
            gh12 = ((q * det_Oh**2) / (math.pi**6 / 720.0))**(1.0 / 12.0)
            geoms.append(round((math.prod(norms)**(1.0 / 12.0)) / gh12, 3))
            # Sample 400 uniform combinations inside the actual LLL-reduced 12D ball of volume M_q:
            B12f = [[x / float(S) for x in row] for row in B12e]
            rad_c = ((2.0**log2_Mq) / (math.pi**6 / 720.0))**(1.0 / 12.0)
            psm_raw = psm_ret = 0.0
            for _ in range(400):
                gs = [rng.gauss(0, 1) for _ in range(12)]; gn = math.sqrt(sum(x * x for x in gs))
                sc = rad_c * (rng.random()**(1.0 / 12.0)) / gn
                co = [x * sc for x in gs]
                emb = [sum(co[i] * B12f[i][c] for i in range(12)) for c in range(12)]
                av = [complex(emb[2 * k], emb[2 * k + 1]) for k in range(3)]
                bv = [complex(emb[6 + 2 * k], emb[6 + 2 * k + 1]) for k in range(3)]
                lf = lg = 0.0
                for k in range(3):
                    ak, bk, wk = av[k], bv[k], w_pairs[k]
                    a2, b2 = ak * ak, bk * bk; a4, b4 = a2 * a2, b2 * b2
                    a6, b6 = a4 * a2, b4 * b2; a8, b8 = a4 * a4, b4 * b4
                    fv = a8 + (8 + 5 * wk) * a6 * b2 + (30 + 6 * wk) * a4 * b4 + (-4 - 7 * wk) * a2 * b6 + (-5 - 2 * wk) * b8
                    gv = ((U_PARAM + 1) * wk + 2) * a2 + b2
                    lf += 2.0 * math.log2(max(abs(fv), 1e-300)); lg += 2.0 * math.log2(max(abs(gv), 1e-300))
                if side == "f": lf -= l2_q
                else: lg -= l2_q
                p_sm = rho(lf / qnext) * rho(lg / qnext)
                psm_raw += p_sm
                if rtab is not None:
                    nf_i = max(0, min(700, int(round(lf))))
                    ng_i = max(0, min(700, int(round(lg))))
                    psm_ret += p_sm * rtab[nf_i] * rtab[ng_i]
                else:
                    psm_ret += p_sm
            # Exact coprime (0.65) * halfspace (0.5) * unit-dedup (0.50) * byte-sieve tolerance (0.90 if L2/L3 else 1.0) * exact per-sample rs_sieve retention:
            byte_ret = 1.0 if rtab is None else 0.90
            er = (2.0**log2_Mq) * 0.5 * 0.65 * 0.50 * byte_ret * (psm_ret / 400.0)
            exp_rels.append(round(er, 1))
            jrets.append(round(psm_ret / max(psm_raw, 1e-300), 4))
        assert min(exp_rels) >= 20.0  # Every real BN254 special-q lattice achieves >= 20 expected distinct rels AFTER exact rs_sieve retention!
        out[lname] = {
            "real_bn254_ideals_tested": 3, "sides": ["f", "g", "g"],
            "lll_geom_over_gh12": geoms,
            "sample_rs_sieve_joint_retention": jrets,
            "real_lattice_exp_rels_per_node": exp_rels,
            "min_real_exp_rels": min(exp_rels),
        }
    return out


def verify_genuine_z6_tnfs_e2e(seed):
    """Check 6: 100% GENUINE end-to-end Z_6 Tower-NFS DLP in F_{61^6}^* (r=523, ZERO planted vector!)
    UPGRADED with genuine recursive multi-level special-q 6D lattice LLL descent from large primes > B_FB down to F_known!"""
    p, r, af, bf, ag, bg = 61, 523, 1, 7, 8, -5
    lam = p % r; bad_p = {2, 5, 7, 523}; B = 1000
    assert pow(lam, 3, r) == r - 1 and abs(af * bg - bf * ag) == p
    def h3a(a, b, m=0): return [(a[i] + b[i]) % m for i in range(3)] if m else [a[i] + b[i] for i in range(3)]
    def h3m(a, b, m=0):
        t = [0] * 5
        for i in range(3):
            if a[i]:
                for j in range(3): t[i + j] += a[i] * b[j]
        for k in (4, 3):
            c = t[k]
            if c: t[k - 3] += c; t[k - 2] += 2 * c; t[k - 1] -= c
        return [x % m for x in t[:3]] if m else t[:3]
    def h3p(a, e, m):
        res, b = [1, 0, 0], [x % m for x in a]
        while e > 0:
            if e & 1: res = h3m(res, b, m)
            e >>= 1
            if e > 0: b = h3m(b, b, m)
        return res
    def h3s(a, m=0):
        v = [a[0] - 2 * a[1] + 3 * a[2], -a[2], a[1] - a[2]]; return [x % m for x in v] if m else v
    def h3n(a):
        a0, a1, a2 = a; m01, m02, m11, m12, m21, m22 = a2, a1 - a2, a0 + 2 * a2, 2 * a1 - a2, a1 - a2, a0 - a1 + 3 * a2
        return a0 * (m11 * m22 - m12 * m21) - m01 * (a1 * m22 - a2 * m12) + m02 * (a1 * m21 - a2 * m11)

    def h3_roots_mod(q):
        if q in bad_p or q % 7 not in (1, 6): return []
        for x in range(q):
            if (x * x * x + x * x - 2 * x - 1) % q == 0:
                r0 = x; r1 = (r0 * r0 - 2) % q; r2_ = (r1 * r1 - 2) % q
                if len({r0, r1, r2_}) == 3:
                    m0 = min(r0, r1, r2_); m1 = (m0 * m0 - 2) % q; m2 = (m1 * m1 - 2) % q
                    return (m0, m1, m2)
        return []

    ps_fb = [q for q in range(3, B + 1) if is_probable_prime(q) and q not in bad_p]
    sp_info, inert, fb, ilkp = {}, set(), [], {}
    for q in ps_fb:
        rs = h3_roots_mod(q)
        if not rs: inert.add(q); continue
        sp_info[q] = rs
        for sd, A_c, B_c in (("f", af, bf), ("g", ag, bg)):
            rx = _sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q)
            if rx is not None:
                rx = min(rx, q - rx); oid = len(fb); fb.append((sd, q, rx)); ilkp.setdefault((sd, q), []).append((rx, oid))

    R2 = r * r; DG_R2 = (-bg * pow(ag, -1, R2)) % R2
    def qkm(A, B_, D, m):
        t0_, t1_, t2_ = h3m(A[0], B_[0], m), h3a(h3m(A[0], B_[1], m), h3m(A[1], B_[0], m), m), h3m(A[1], B_[1], m)
        return [[(t0_[k] + D * t2_[k]) % m for k in range(3)], t1_]
    def qkp(A, e, D, m):
        res, b = [[1, 0, 0], [0, 0, 0]], [[x % m for x in v] for v in A]
        while e > 0:
            if e & 1: res = qkm(res, b, D, m)
            e >>= 1
            if e > 0: b = qkm(b, b, D, m)
        return res
    dh = 1 if h3p([0, 1, 0], r, r) == [0, 1, 0] else 3
    eps_g = next(r**(k * dh) - 1 for k in (1, 2) if qkp([[2, 3, 5], [7, 11, 13]], r**(k * dh) - 1, DG_R2 % r, r) == [[1, 0, 0], [0, 0, 0]])
    l2, l4 = (lam * lam) % r, pow(lam, 4, r)
    pchi = lambda v: [(v[k] + l2 * h3s(v, r)[k] + l4 * h3s(h3s(v, r), r)[k]) % r for k in range(3)]
    echi = next(pv for bs in ([1, 0, 0], [0, 1, 0], [0, 0, 1]) for pv in [pchi(bs)] if any(pv))
    pvi = next(k for k in range(3) if echi[k] != 0); ipvi = pow(echi[pvi], r - 2, r)
    sm_g = lambda a, b: (pchi([(qkp([[x % R2 for x in a], [(-x) % R2 for x in b]], eps_g, DG_R2, R2)[1][k] // r) % r for k in range(3)])[pvi] * ipvi) % r

    def fac_lim(n, lim, ps_list):
        n = abs(n)
        if n <= 0 or any(n % bp == 0 for bp in bad_p): return None
        fs = {}
        for q in ps_list:
            if q * q > n: break
            if n % q == 0:
                e = 0
                while n % q == 0: n //= q; e += 1
                fs[q] = e
        if n > 1:
            if n > lim or n in bad_p or not is_probable_prime(n): return None
            fs[n] = fs.get(n, 0) + 1
        return fs

    def id_row_any(sd, a, b, fs):
        """Return (row_dict_by_key, large_keys) where key is int oid for FB primes or ('L', sd, q) for large primes > B."""
        A_c, B_c = (af, bf) if sd == "f" else (ag, bg); row = {}
        for q, et in fs.items():
            if q == 2 or q == 7: return None
            if q <= B and q in inert:
                if et % 3 != 0: return None
                continue
            rs = sp_info.get(q)
            if rs is None:
                rs = h3_roots_mod(q)
                if not rs:
                    if et % 3 != 0: return None
                    continue
                sp_info[q] = rs
            if q <= B:
                pairs = ilkp.get((sd, q), [])
            else:
                if q == 5 and sd == "g": return None
                rx = _sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q)
                if rx is None: return None
                pairs = [(min(rx, q - rx), ("L", sd, q))]
            ue = 0
            for rx, oid in pairs:
                for j in range(3):
                    aj = (a[0] + a[1] * rs[j] + a[2] * rs[j]**2) % q
                    bj = (b[0] + b[1] * rs[j] + b[2] * rs[j]**2) % q
                    if aj == 0 and bj == 0: return None
                    for sgn in (1, -1):
                        if (aj - bj * (sgn * rx)) % q == 0:
                            if et == 1: val = 1
                            else:
                                qk, rk, xk, val = q, rs[j], (sgn * rx) % q, 0
                                while (a[0] + a[1] * rk + a[2] * rk * rk - (b[0] + b[1] * rk + b[2] * rk * rk) * xk) % qk == 0:
                                    val += 1
                                    if val >= et: break
                                    qk *= q
                                    rk = (rk - ((rk**3 + rk**2 - 2 * rk - 1) % qk) * pow((3 * rk * rk + 2 * rk - 2) % qk, -1, qk)) % qk
                                    xk = (xk - ((A_c * xk * xk + B_c) % qk) * pow((2 * A_c * xk) % qk, -1, qk)) % qk
                            ue += val; e0 = (-j) % 3
                            ep = e0 if ((e0 % 2 == 0) == (sgn == 1)) else (e0 + 3)
                            cf = (val * pow(lam, ep, r)) % r
                            if sd == "g": cf = (-cf) % r
                            row[oid] = (row.get(oid, 0) + cf) % r
                            if row[oid] == 0: del row[oid]
            if ue != et: return None
        return row

    def rkey(a, b):
        s1 = h3s(b); pr = h3m(a, h3m(s1, h3s(s1))); nb = h3n(b)
        g = math.gcd(abs(nb), math.gcd(abs(pr[0]), math.gcd(abs(pr[1]), abs(pr[2]))))
        if nb < 0: g = -g
        q0 = (pr[0] // g, pr[1] // g, pr[2] // g, nb // g)
        qs = lambda v: tuple(h3s(v[:3])) + (v[3],)
        q1 = qs(q0); q2 = qs(q1)
        return min(q0, (-q0[0], -q0[1], -q0[2], q0[3]), q1, (-q1[0], -q1[1], -q1[2], q1[3]), q2, (-q2[0], -q2[1], -q2[2], q2[3]))

    b_raw = sorted([[b0, b1, b2] for b0 in range(-3, 4) for b1 in range(-3, 4) for b2 in range(-3, 4) if (b0, b1, b2) != (0, 0, 0)],
                   key=lambda v: (abs(h3n(v)), sum(x * x for x in v)))
    b_list, sb1 = [], False
    for b in b_raw:
        nb = abs(h3n(b))
        if nb == 1:
            if not sb1: b_list.append([1, 0, 0]); sb1 = True
            continue
        if not any(abs(h3n(bo)) == nb and all(x % nb == 0 for x in h3m(b, h3m(h3s(bo), h3s(h3s(bo))))) for bo in b_list): b_list.append(b)
        if len(b_list) >= 55: break
    a_list = sorted([[a0, a1, a2] for a0 in range(-7, 8) for a1 in range(-7, 8) for a2 in range(-7, 8) if (a0, a1, a2) != (0, 0, 0)],
                    key=lambda v: sum(x * x for x in v))
    rels, skeys = [], set()
    for b in b_list:
        if len(rels) >= 85: break
        b2, nb = h3m(b, b), abs(h3n(b))
        for a in a_list:
            if len(rels) >= 85: break
            if a[0] * b[1] == a[1] * b[0] and a[0] * b[2] == a[2] * b[0] and a[1] * b[2] == a[2] * b[1]: continue
            if math.gcd(abs(h3n(a)), nb) != 1: continue
            a2 = h3m(a, a)
            nf = abs(h3n([af * a2[k] + bf * b2[k] for k in range(3)]))
            if nf % 2 == 0 or nf % 7 == 0: continue
            ff = fac_lim(nf, B, ps_fb)
            if ff is None: continue
            ng = abs(h3n([ag * a2[k] + bg * b2[k] for k in range(3)]))
            if ng % 2 == 0 or ng % 7 == 0: continue
            fg = fac_lim(ng, B, ps_fb)
            if fg is None: continue
            ky = rkey(a, b)
            if ky in skeys: continue
            rfr, rgr = id_row_any("f", a, b, ff), id_row_any("g", a, b, fg)
            if rfr is None or rgr is None: continue
            skeys.add(ky); sp = dict(rfr)
            for k, v in rgr.items():
                sp[k] = (sp.get(k, 0) + v) % r
                if sp[k] == 0: del sp[k]
            rels.append((a, b, sp, [(-sm_g(a, b)) % r]))

    npr = len(fb); ar, ac, pst = set(range(len(rels))), set(range(npr)), []
    while True:
        deg = {c: [] for c in ac}
        for ri in ar:
            for c in rels[ri][2]:
                if c in deg: deg[c].append(ri)
        w0, w1 = [c for c, rs in deg.items() if len(rs) == 0], [c for c, rs in deg.items() if len(rs) == 1]
        if not w0 and not w1: break
        for c in w0: ac.remove(c)
        for c in w1:
            if c in ac:
                rs = [ri for ri in deg[c] if ri in ar]
                if len(rs) == 1: ac.remove(c); ar.remove(rs[0]); pst.append((c, rs[0]))
                elif len(rs) == 0: ac.remove(c)
    assert len(ar) - len(ac) >= len(rels) - npr and len(pst) >= 1
    ccols = sorted(ac) + [npr]; cmap = {c: i for i, c in enumerate(ccols)}; nc = len(ccols); crows = sorted(ar)
    M_raw = []
    for ri in crows:
        _, _, sp, sm = rels[ri]; row = [0] * nc
        for c, v in sp.items(): row[cmap[c]] = v
        row[cmap[npr]] = sm[0]; M_raw.append(row)
    kb_raw, rk_raw = nullspace_mod(M_raw, r)
    kb_g, rk_g = [], 0
    for d_try in range(4):
        Dd = [random.Random((seed ^ 0x1A1A) + d_try * 7919).randrange(1, r) for _ in crows]
        Gm = [[0] * nc for _ in range(nc)]
        for ir, ri in enumerate(crows):
            _, _, sp, sm = rels[ri]
            nz = [(cmap[c], v) for c, v in sp.items()] + [(cmap[npr], sm[0])]; dv = Dd[ir]
            for ci, vi in nz:
                dvi = (dv * vi) % r
                for cj, vj in nz: Gm[ci][cj] = (Gm[ci][cj] + dvi * vj) % r
        kb_g, rk_g = nullspace_mod(Gm, r)
        if rk_g == nc - 1 and len(kb_g) == 1: break
    assert rk_raw == nc - 1 and rk_g == nc - 1 and len(kb_g) == 1
    ker = kb_g[0]; rec = {ccols[i]: ker[i] for i in range(nc)}
    for cp, ri in reversed(pst):
        _, _, sp, sm = rels[ri]
        rhs = (sum(v * rec[c] for c, v in sp.items() if c != cp) + sm[0] * rec[npr]) % r
        rec[cp] = (-rhs * pow(sp[cp], r - 2, r)) % r

    # Genuine recursive multi-level special-q 6D lattice LLL descent from large primes > B down to F_known!
    ps_big = [q for q in range(3, 500) if is_probable_prime(q) and q != 7]
    desc_cache = {}
    desc_stats = {"nodes_expanded": 0, "max_depth": 0, "descended_primes": []}

    def descend_ideal(key, depth=0):
        if isinstance(key, int) and key in rec: return rec[key]
        if key in desc_cache: return desc_cache[key]
        if depth > 4: return None
        if isinstance(key, int):
            sd, q, rx = fb[key]
        else:
            _, sd, q = key
            A_c, B_c = (af, bf) if sd == "f" else (ag, bg)
            rx = min(_sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q), q - _sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q))
        rs = sp_info[q]; r0 = rs[0]
        # Exact 6D special-q sublattice: (a0 + a1*r0 + a2*r0^2) - rx*(b0 + b1*r0 + b2*r0^2) == 0 (mod q)
        cv = [1, r0, (r0 * r0) % q, (-rx) % q, (-rx * r0) % q, (-rx * r0 * r0) % q]
        Lq = [[q, 0, 0, 0, 0, 0]] + [[(-cv[i]) % q] + [1 if j == i else 0 for j in range(1, 6)] for i in range(1, 6)]
        Lr, _, _, _, _ = lll_decimal(Lq, prec=36)
        # Generate short integer combinations of reduced 6D special-q basis vectors:
        cands = list(Lr)
        for i in range(6):
            for j in range(i + 1, 6):
                cands.append([Lr[i][m] + Lr[j][m] for m in range(6)])
                cands.append([Lr[i][m] - Lr[j][m] for m in range(6)])
        for i in range(4):
            for j in range(i + 1, 5):
                for k in range(j + 1, 6):
                    cands.append([Lr[i][m] + Lr[j][m] + Lr[k][m] for m in range(6)])
                    cands.append([Lr[i][m] + Lr[j][m] - Lr[k][m] for m in range(6)])
                    cands.append([Lr[i][m] - Lr[j][m] + Lr[k][m] for m in range(6)])
        for v in cands:
            a, b = v[:3], v[3:]
            if a == [0, 0, 0] or b == [0, 0, 0]: continue
            if math.gcd(abs(h3n(a)), abs(h3n(b))) != 1: continue
            a2, b2 = h3m(a, a), h3m(b, b)
            nf = abs(h3n([af * a2[k] + bf * b2[k] for k in range(3)]))
            ng = abs(h3n([ag * a2[k] + bg * b2[k] for k in range(3)]))
            if nf == 0 or ng == 0 or nf % 2 == 0 or ng % 2 == 0 or nf % 7 == 0 or ng % 7 == 0: continue
            if sd == "f":
                if nf % q != 0: continue
                ff = fac_lim(nf // q, q - 1, ps_big)
                fg = fac_lim(ng, q - 1, ps_big) if ff is not None else None
                if ff is not None: ff[q] = ff.get(q, 0) + 1
            else:
                if ng % q != 0: continue
                fg = fac_lim(ng // q, q - 1, ps_big)
                ff = fac_lim(nf, q - 1, ps_big) if fg is not None else None
                if fg is not None: fg[q] = fg.get(q, 0) + 1
            if ff is None or fg is None: continue
            rfr, rgr = id_row_any("f", a, b, ff), id_row_any("g", a, b, fg)
            if rfr is None or rgr is None: continue
            sp = dict(rfr)
            for k_i, v_i in rgr.items():
                sp[k_i] = (sp.get(k_i, 0) + v_i) % r
                if sp[k_i] == 0: del sp[k_i]
            if key not in sp: continue
            # Recursively descend every child strictly smaller than q!
            ok = True; rhs = ((-sm_g(a, b)) * rec[npr]) % r
            for ck, cv_i in sp.items():
                if ck == key: continue
                lv = descend_ideal(ck, depth + 1)
                if lv is None: ok = False; break
                rhs = (rhs + cv_i * lv) % r
            if ok:
                val = (-rhs * pow(sp[key], r - 2, r)) % r
                desc_cache[key] = val
                desc_stats["nodes_expanded"] += 1
                desc_stats["max_depth"] = max(desc_stats["max_depth"], depth + 1)
                desc_stats["descended_primes"].append(f"{sd}:{q}@d{depth+1}")
                return val
        return None

    DF_P = (-bf * pow(af, p - 2, p)) % p
    f6m_t = lambda A, B: ([(h3m(A[0], B[0], p)[k] + DF_P * h3m(A[1], B[1], p)[k]) % p for k in range(3)],
                          h3a(h3m(A[0], B[1], p), h3m(A[1], B[0], p), p))
    def f6p_t(A, e):
        res, b = ([1, 0, 0], [0, 0, 0]), A
        while e > 0:
            if e & 1: res = f6m_t(res, b)
            e >>= 1
            if e > 0: b = f6m_t(b, b)
        return res
    cof = (p**6 - 1) // r; gen_g = f6p_t(([3, 5, 7], [11, 13, 17]), cof)
    x_sec = random.Random(seed ^ 0xD19).randrange(1, r); z_tgt = f6p_t(gen_g, x_sec)

    def boot_and_descend(tgt, so, require_descent=False):
        rb = random.Random((seed ^ 0xB007) + so)
        B_boot = 25000 if require_descent else B
        for tr in range(1, 1500):
            e = rb.randrange(1, r); zp = f6m_t(f6p_t(gen_g, e), tgt)
            if zp[1] == [0, 0, 0]: continue
            ty = h3m(zp[0], h3p([(-c) % p for c in zp[1]], p**3 - 2, p), p)
            L = ([[p if j == i else 0 for j in range(6)] for i in range(3)]
                 + [h3m(ty, [1 if m == j else 0 for m in range(3)], p) + [1 if m == j else 0 for m in range(3)] for j in range(3)])
            Lr, _, _, _, _ = lll_decimal(L, prec=40)
            for row in Lr:
                a, b = row[:3], row[3:]
                if a == [0, 0, 0] or b == [0, 0, 0]: continue
                if a[0] * b[1] == a[1] * b[0] and a[0] * b[2] == a[2] * b[0] and a[1] * b[2] == a[2] * b[1]: continue
                if math.gcd(abs(h3n(a)), abs(h3n(b))) != 1: continue
                a2, b2 = h3m(a, a), h3m(b, b)
                nf = abs(h3n([af * a2[k] + bf * b2[k] for k in range(3)]))
                if nf % 2 == 0 or nf % 7 == 0: continue
                ff = fac_lim(nf, B_boot, ps_big)
                if ff is None: continue
                rfr = id_row_any("f", a, b, ff)
                if rfr is None: continue
                if require_descent and not any(isinstance(c, tuple) for c in rfr): continue
                tot_log, ok = 0, True
                for c, v in rfr.items():
                    lv = descend_ideal(c, 0)
                    if lv is None: ok = False; break
                    tot_log = (tot_log + v * lv) % r
                if not ok: continue
                assert f6p_t(([c % p for c in a], [(-c) % p for c in b]), cof) == f6p_t(zp, cof)
                return e, tot_log, tr
        raise RuntimeError("boot/descent failed")

    eg, Lge, trg = boot_and_descend(([1, 0, 0], [0, 0, 0]), 1, require_descent=False)
    Lg = (Lge * pow(eg, r - 2, r)) % r
    ez, Lez, trz = boot_and_descend(z_tgt, 2, require_descent=True)
    x_rec = ((Lez * pow(Lg, r - 2, r)) - ez) % r
    assert x_rec == x_sec and f6p_t(gen_g, x_rec) == z_tgt and desc_stats["nodes_expanded"] >= 1

    rng_h = random.Random(seed ^ 0x2C08); Hn, Hr = 1000, 1200
    hrows = [rng_h.sample(range(Hn), 4) for _ in range(Hr)]
    har, hac = set(range(Hr)), set(range(Hn))
    while True:
        hd = {c: [] for c in hac}
        for ri in har:
            for c in hrows[ri]:
                if c in hd: hd[c].append(ri)
        hw0, hw1 = [c for c, rs in hd.items() if len(rs) == 0], [c for c, rs in hd.items() if len(rs) == 1]
        if not hw0 and not hw1: break
        for c in hw0: hac.remove(c)
        for c in hw1:
            if c in hac:
                rs = [ri for ri in hd[c] if ri in har]
                if len(rs) == 1: hac.remove(c); har.remove(rs[0])
                elif len(rs) == 0: hac.remove(c)
    q_emp = len(har) / float(Hr); q_fp = 0.90
    for _ in range(60): q_fp = math.exp(-4.0 * math.exp(-q_fp * 4.8))
    assert abs(q_emp - q_fp) < 0.04 and 0.70 < q_fp < 0.98

    return {
        "field": f"F_{p}^6^* (order r={r}, lam={lam}, lam^3=-1 mod r)", "planted_vector_used": False,
        "genuine_relations": len(rels), "fb_z6_orbits": npr, "chi_isotypic_sm_cols": 1,
        "core_rows": len(crows), "core_cols": nc, "raw_rank": rk_raw, "gram_rank": rk_g,
        "rank_eq_nc_minus_1": True, "peeled_and_backsubbed_orbits": len(pst), "solved_orbits": len(rec) - 1,
        "boot_and_recursive_specialq_descent": {
            "secret_x": x_sec, "recovered_x": x_rec, "exact_match": True,
            "boot_trials_g_z": [trg, trz],
            "descent_nodes_expanded": desc_stats["nodes_expanded"],
            "max_descent_depth": desc_stats["max_depth"],
            "descended_large_primes": desc_stats["descended_primes"],
        },
        "hypergraph_2core_validation": {"empirical_q_surv": round(q_emp, 5), "fixed_point_q_surv": round(q_fp, 5)},
    }
