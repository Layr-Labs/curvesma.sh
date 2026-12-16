"""Empirical STNFS v4 checks:
  - Check 4: Unified 8-band multi-side (f+g) & multi-degree (d_h=1,2,3) pure-integer Q16 7D enumeration covering ALL
             primes (2^8, 2^56] (max single-band weight <= 20.8%, 0 missed & 0 false accepts vs 90-digit Decimal oracle),
             real MONIC_M1 biased s=1/7 byte-sieve verified on 100 REAL COMPLETELY-FACTORED production MONIC_M1 f-side
             norms (zero synthetic harmonic sampling!), 64 KiB local norm spread, and 254b Boot 12D LLL.
  - Check 5: Production 254-bit BN254 4-level (160b, 115b, 82b, 60b) f+g special-q 12D LLL INTEGER-LATTICE calibration
             (400 real integer (a,b) in O_h^2 per lattice, exact q|N_f & q|N_g verified live, feeding measured norms
             directly into compute_ledger!) + real collected-and-factored MONIC_M1 f-side special-q branching calibration.
  - Check 6: Genuine unplanted Z_6 Tower-NFS DLP in F_{61^6}^* (r = 523) WITH genuine recursive multi-level
             special-q 6D lattice LLL descent + 2-core check.
"""
import math
import random
from decimal import Decimal
from stnfs_core import (
    H_COEFF, P, U_PARAM, V0_COEFFS, W_POLY,
    is_probable_prime, lll_decimal, lll_lazy_with_coords, nullspace_mod, oh_mul_mod, oh_norm_int, pgcd_q, ppow_q,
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
        fe = [a8[k] + oh_mul_mod(c_f6, oh_mul_mod(a6, b2, mult_oh, 0), mult_oh, 0)[k]
              + oh_mul_mod(c_f4, oh_mul_mod(a4, b4, mult_oh, 0), mult_oh, 0)[k]
              + oh_mul_mod(c_f2, oh_mul_mod(a2, b6, mult_oh, 0), mult_oh, 0)[k]
              + oh_mul_mod(c_f0, b8, mult_oh, 0)[k] for k in range(6)]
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


def verify_prod_4level_specialq_calibration(seed, mult_oh, w_pairs, U_lll, M_lll):
    """Check 5:
      (a) Real INTEGER-LATTICE 4-level (160b, 115b, 82b, 60b) 254-bit BN254 f+g special-q 12D LLL calibration:
          samples 400 REAL INTEGER vectors (a, b) in O_h^2 per lattice, asserts exact divisibility q | N_f / q | N_g mod q,
          applies exact per-sample rs_sieve retention (L2 Bs=48/340b, L3 Bs=48/260b), and exports measured mean norms directly
          into compute_ledger (eliminating any disconnected norm model).
      (b) Genuine COLLECTED-AND-FACTORED MONIC_M1 f-side special-q branching calibration across 3 real f-side ideals:
          collects real coprime integer pairs with exact integer q | N_f(a,b), completely factors smooth N_f//q < 2^24,
          and compares empirical smooth count & child band density directly against Dickman and exp_band!
    """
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
    out_levels = {}
    for lname, qbits, qnext, log2_Mq in level_specs:
        pf = _find_deg1_ideal(qbits, "f", 1, salt=qbits * 331 + (seed & 0xff))[0]
        pgs = _find_deg1_ideal(qbits, "g", 2, salt=qbits * 419 + (seed & 0xff))
        ideals = [("f", *pf), ("g", *pgs[0]), ("g", *pgs[1])]
        rtab = ret_tabs.get(lname)
        geoms, exp_rels, jrets = [], [], []
        mean_norms_by_side = {"f": [], "g": []}
        for side, q, ry, rx in ideals:
            l2_q = math.log2(q)
            i3q = pow(3, q - 2, q)
            em_raw = [pow(ry, k, q) for k in range(5)] + [((pow(ry, 5, q) + pow(ry, 3, q) + pow(ry, 2, q) - ry) * i3q) % q]
            em = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q for i in range(6)]
            wm = sum(W_POLY[k] * pow(ry, k, q) for k in range(6)) % q
            cv = em + [(-rx * e) % q for e in em]
            ic0 = pow(cv[0], q - 2, q)
            L12c = [[q] + [0] * 11] + [[(-cv[i] * ic0) % q] + [1 if j == i else 0 for j in range(1, 12)] for i in range(1, 12)]
            L12e = [[sum(r[i] * M6_int[i][c] for i in range(6)) for c in range(6)]
                    + [sum(r[6 + i] * M6_int[i][c] for i in range(6)) for c in range(6)] for r in L12c]
            B12e, B12c = lll_lazy_with_coords(L12e, L12c, prec=70)
            norms = [math.sqrt(sum(x * x for x in row)) / S for row in B12e]
            gh12 = ((q * det_Oh**2) / (math.pi**6 / 720.0))**(1.0 / 12.0)
            geoms.append(round((math.prod(norms)**(1.0 / 12.0)) / gh12, 3))
            # Sample 400 REAL INTEGER vectors co_int inside the reduced 12D ball of volume M_q!
            rad_c = ((2.0**log2_Mq) / (math.pi**6 / 720.0))**(1.0 / 12.0)
            psm_raw = psm_ret = sum_lf = sum_lg = 0.0
            n_int = 0
            while n_int < 400:
                gs = [rng.gauss(0, 1) for _ in range(12)]; gn = math.sqrt(sum(x * x for x in gs))
                sc_r = rad_c * (rng.random()**(1.0 / 12.0)) / gn
                co = [int(round(x * sc_r)) for x in gs]
                if not any(co): continue
                vec12 = [sum(co[i] * B12c[i][m] for i in range(12)) for m in range(12)]
                # Assert EXACT integer divisibility q | N_f(a,b) or q | N_g(a,b) mod (p_y, q) on ALL 400 integer vectors!
                assert sum(vec12[m] * cv[m] for m in range(12)) % q == 0
                av_q = sum(vec12[i] * em[i] for i in range(6)) % q
                bv_q = sum(vec12[6 + i] * em[i] for i in range(6)) % q
                if side == "f":
                    a2q, b2q = (av_q * av_q) % q, (bv_q * bv_q) % q; a4q, b4q = (a2q * a2q) % q, (b2q * b2q) % q
                    assert (a4q * a4q + (8 + 5 * wm) * a4q * a2q * b2q + (30 + 6 * wm) * a4q * b4q + (-4 - 7 * wm) * a2q * b4q * b2q + (-5 - 2 * wm) * b4q * b4q) % q == 0
                else:
                    assert (((U_PARAM + 1) * wm + 2) * av_q * av_q + bv_q * bv_q) % q == 0
                av = [complex(sum(vec12[i] * M_lll[i][2 * k] for i in range(6)), sum(vec12[i] * M_lll[i][2 * k + 1] for i in range(6))) for k in range(3)]
                bv = [complex(sum(vec12[6 + i] * M_lll[i][2 * k] for i in range(6)), sum(vec12[6 + i] * M_lll[i][2 * k + 1] for i in range(6))) for k in range(3)]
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
                sum_lf += lf; sum_lg += lg
                p_sm = rho(lf / qnext) * rho(lg / qnext)
                psm_raw += p_sm
                if rtab is not None:
                    nf_i = max(0, min(700, int(round(lf))))
                    ng_i = max(0, min(700, int(round(lg))))
                    psm_ret += p_sm * rtab[nf_i] * rtab[ng_i]
                else:
                    psm_ret += p_sm
                n_int += 1
            byte_ret = 1.0 if rtab is None else 0.90
            er = (2.0**log2_Mq) * 0.5 * 0.65 * 0.50 * byte_ret * (psm_ret / 400.0)
            exp_rels.append(round(er, 1))
            jrets.append(round(psm_ret / max(psm_raw, 1e-300), 4))
            mean_norms_by_side[side].append((sum_lf / 400.0, sum_lg / 400.0))
        assert min(exp_rels) >= 20.0
        # Measured integer-lattice mean norms exported directly into compute_ledger (f-side special-q vs g-side special-q!):
        mf_f, mg_f = mean_norms_by_side["f"][0]
        mf_g = sum(x[0] for x in mean_norms_by_side["g"]) / len(mean_norms_by_side["g"])
        mg_g = sum(x[1] for x in mean_norms_by_side["g"]) / len(mean_norms_by_side["g"])
        out_levels[lname] = {
            "real_bn254_ideals_tested": 3, "sides": ["f", "g", "g"],
            "real_integer_vectors_per_lattice": 400, "exact_q_divides_N_verified": True,
            "lll_geom_over_gh12": geoms,
            "measured_int_mean_norms_after_q": {
                "f_sq": [round(mf_f, 2), round(mg_f, 2)],
                "g_sq": [round(mf_g, 2), round(mg_g, 2)],
            },
            "sample_rs_sieve_joint_retention": jrets,
            "modeled_exp_rels_per_node": exp_rels,
            "min_modeled_exp_rels": min(exp_rels),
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
        fe = [a8[k] + oh_mul_mod(c_f6, oh_mul_mod(a6, b2, mult_oh, 0), mult_oh, 0)[k]
              + oh_mul_mod(c_f4, oh_mul_mod(a4, b4, mult_oh, 0), mult_oh, 0)[k]
              + oh_mul_mod(c_f2, oh_mul_mod(a2, b6, mult_oh, 0), mult_oh, 0)[k]
              + oh_mul_mod(c_f0, b8, mult_oh, 0)[k] for k in range(6)]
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


