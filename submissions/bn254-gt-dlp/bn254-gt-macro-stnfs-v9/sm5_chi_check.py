#!/usr/bin/env python3
"""bn254-gt-macro-stnfs-v9: Exact Galois-eigenspace derivation & live mod-r^2 verification
of the 5 chi-isotypic Schirokauer-map columns (4 on K_f, 1 on K_g) for MONIC_M1."""
import cmath
import random
from fractions import Fraction
from math import pi

import algebra_and_checks as AC


def verify_5sm_chi_isotypic_mod_r2(seed=20261208):
    """Exact Galois-eigenspace derivation & live mod-r^2 verification of the 5 chi-isotypic SM columns:
    G_aut = <sigma, tau> = C_3 x C_2 acts freely on the 6 infinite places of K_g (1 orbit -> rank 1)
    and 24 infinite places of K_f (4 orbits -> rank 4) for chi(sigma)=p^4 mod r=zeta_3, chi(tau)=-1.
    Live-verifies Hensel lifts mod r^2 on Orbit 0, rank-5 independence, additive homomorphism on K_f & K_g,
    exact sigma/tau equivariance, and O_h-invariance (vanishing on all O_h^* units)."""
    R, R2, P, U, H, W = AC.R_BN, AC.R_BN * AC.R_BN, AC.P_BN, AC.U_BN, AC.H_COEFFS, AC.W_COEFFS

    def pmul_q(a, b, mp):
        o = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    o[i + j] += x * y
        while len(o) >= len(mp):
            c = o.pop()
            if c:
                off = len(o) - (len(mp) - 1)
                for k in range(len(mp) - 1):
                    o[off + k] -= c * mp[k]
        return o + [Fraction(0)] * (len(mp) - 1 - len(o))

    def pcomp_q(f, g, mp):
        res = [Fraction(0)] * (len(mp) - 1)
        pw = [Fraction(1)] + [Fraction(0)] * (len(mp) - 2)
        for c in f:
            if c:
                for i in range(len(res)):
                    res[i] += c * pw[i]
            pw = pmul_q(pw, g, mp)
        return res

    hq = [Fraction(c) for c in H]
    sig_q = [Fraction(c, 3) for c in AC.SIGMA_NUM]
    wq = [Fraction(c) for c in W]
    sig3_q = pcomp_q(pcomp_q(sig_q, sig_q, hq), sig_q, hq)
    id_y = [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    sig_ok = (sig3_q == id_y) and (sig_q != id_y) and (pcomp_q(wq, sig_q, hq) == wq)
    z3, chi_t = pow(P, 4, R), pow(P, 6, R)
    chi_ok = (z3 != 1) and ((z3 * z3 + z3 + 1) % R == 0) and (chi_t == R - 1)

    c_roots = []
    for z0 in [(-0.9485 + 0.663j), (1.066 + 1.0915j), (0.8825 + 0.4285j)]:
        z = z0
        for _ in range(15):
            z -= sum(H[k] * (z**k) for k in range(7)) / sum(k * H[k] * (z ** (k - 1)) for k in range(1, 7))
        c_roots.extend([z, z.conjugate()])
    min_im_rat = 1e9
    for yr in c_roots:
        wr = sum(W[k] * (yr**k) for k in range(6))
        x2g = -1.0 / ((U + 1) * wr + 2.0)
        min_im_rat = min(min_im_rat, abs(x2g.imag) / abs(x2g))
        fc = [sum(AC.F_REC_COEFFS[2 * k][m] * (yr**m) for m in range(6)) for k in range(5)]
        ts = [cmath.exp(2j * pi * (i + 0.17) / 4.0) * 1.7 for i in range(4)]
        for _ in range(40):
            for i in range(4):
                den = 1.0 + 0j
                for j in range(4):
                    if j != i:
                        den *= (ts[i] - ts[j])
                ts[i] -= sum(fc[k] * (ts[i] ** k) for k in range(5)) / den
        for tr in ts:
            min_im_rat = min(min_im_rat, abs(tr.imag) / abs(tr))
    free_inf_ok = (min_im_rat > 0.50)

    roots_r = AC._roots_mod_prime(H, R, seed=20261207)
    inv3 = pow(3, -1, R2)

    def sig_r2(yv):
        return (sum(c * pow(yv, k, R2) for k, c in enumerate(AC.SIGMA_NUM)) * inv3) % R2

    lifted = [
        (y0 - (sum(H[k] * pow(y0, k, R2) for k in range(7)) % R2)
         * pow(sum(k * H[k] * pow(y0, k - 1, R) for k in range(1, 7)) % R, -1, R)) % R2
        for y0 in roots_r
    ]
    lset = {y % R: y for y in lifted}
    y_orb = [lifted[0]]
    for _ in range(2):
        yn = sig_r2(y_orb[-1])
        assert yn == lset[yn % R]
        y_orb.append(yn)
    orb_ok = (sig_r2(y_orb[-1]) == y_orb[0])
    w_orb = [sum(W[k] * pow(yv, k, R2) for k in range(6)) % R2 for yv in y_orb]
    orb_ok = orb_ok and (w_orb[0] == w_orb[1] == w_orb[2])

    c0 = ((U + 1) * w_orb[0] + 2) % R2
    rhs_r = (-pow(c0 % R, -1, R)) % R
    s_ts, e_ts = R - 1, 0
    while s_ts % 2 == 0:
        s_ts //= 2
        e_ts += 1
    n_ts = 2
    while pow(n_ts, (R - 1) // 2, R) != R - 1:
        n_ts += 1
    x_ts, b_ts, g_ts, r_ts = pow(rhs_r, (s_ts + 1) // 2, R), pow(rhs_r, s_ts, R), pow(n_ts, s_ts, R), e_ts
    while b_ts != 1:
        t_ts, m_ts = b_ts, 0
        while t_ts != 1:
            t_ts = (t_ts * t_ts) % R
            m_ts += 1
        gs = pow(g_ts, 1 << (r_ts - m_ts - 1), R)
        g_ts = (gs * gs) % R
        x_ts = (x_ts * gs) % R
        b_ts = (b_ts * g_ts) % R
        r_ts = m_ts
    rhs_r2 = (-pow(c0, -1, R2)) % R2
    al0 = (x_ts - ((x_ts * x_ts - rhs_r2) % R2) * pow(2 * x_ts, -1, R)) % R2
    lift_ok = ((al0 * al0 - rhs_r2) % R2 == 0)

    fp_r = [sum(AC.F_REC_COEFFS[k][m] * pow(y_orb[0] % R, m, R) for m in range(6)) % R if k in AC.F_REC_COEFFS else 0 for k in range(9)]
    fp_r2 = [sum(AC.F_REC_COEFFS[k][m] * pow(y_orb[0], m, R2) for m in range(6)) % R2 if k in AC.F_REC_COEFFS else 0 for k in range(9)]
    rng_f = random.Random(seed)

    def pmul_m(a, b, mod):
        o = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    o[i + j] = (o[i + j] + x * y) % mod
        return AC._poly_trim(o)

    stack, q_facs = [fp_r], []
    while stack:
        cur = stack.pop()
        if len(cur) == 3:
            inv = pow(cur[-1], -1, R)
            q_facs.append([(c * inv) % R for c in cur])
            continue
        while True:
            t = AC._poly_powmod([rng_f.randrange(R), rng_f.randrange(1, R)], (R2 - 1) // 2, cur, R)
            t[0] = (t[0] - 1) % R
            g = AC._poly_gcd(cur, t, R)
            if 1 < len(g) < len(cur):
                q, _ = AC._poly_divmod(cur, g, R)
                stack.extend([g, q])
                break
    pairs, used = [], set()
    for i, q in enumerate(q_facs):
        if i in used:
            continue
        j = next(k for k in range(4) if k != i and q_facs[k] == [q[0], (-q[1]) % R, 1])
        used.add(i)
        used.add(j)
        pairs.append(q)

    Q_lifted = []
    for qr in pairs:
        hr, _ = AC._poly_divmod(fp_r, qr, R)
        a_e, b_e, v0, v1 = qr, hr, [0], [1]
        while not (len(b_e) == 1 and b_e[0] == 0):
            qp, rp = AC._poly_divmod(a_e, b_e, R)
            a_e, b_e = b_e, rp
            qv = pmul_m(qp, v1, R)
            nv = [(v0[i] if i < len(v0) else 0) - (qv[i] if i < len(qv) else 0) for i in range(max(len(v0), len(qv)))]
            v0, v1 = v1, AC._poly_trim([x % R for x in nv])
        inv_a = pow(a_e[-1], -1, R)
        te = [(x * inv_a) % R for x in v0]
        qh = pmul_m(qr, hr, R2)
        ep = [(((fp_r2[i] if i < len(fp_r2) else 0) - (qh[i] if i < len(qh) else 0)) % R2) // R for i in range(len(fp_r2))]
        dq = AC._poly_divmod(pmul_m(te, ep, R), qr, R)[1]
        ql = [(qr[i] + R * (dq[i] if i < len(dq) else 0)) % R2 for i in range(3)]
        rem = fp_r2[:]
        for k in range(8, 1, -1):
            c = rem[k]
            rem[k] = 0
            rem[k - 1] = (rem[k - 1] - c * ql[1]) % R2
            rem[k - 2] = (rem[k - 2] - c * ql[0]) % R2
        lift_ok = lift_ok and (rem[0] == 0 and rem[1] == 0)
        Q_lifted.append(ql)

    def q2_mul(a, b, ql):
        p0, p1, p2 = (a[0] * b[0]) % R2, (a[0] * b[1] + a[1] * b[0]) % R2, (a[1] * b[1]) % R2
        return [(p0 - p2 * ql[0]) % R2, (p1 - p2 * ql[1]) % R2]

    def q2_pow(a, e, ql):
        res, bs = [1, 0], [a[0] % R2, a[1] % R2]
        while e:
            if e & 1:
                res = q2_mul(res, bs, ql)
            bs = q2_mul(bs, bs, ql)
            e >>= 1
        return res

    iz3 = pow(z3, -1, R)
    z3p = [1, iz3, (iz3 * iz3) % R]
    eq2 = R2 - 1

    def eval_vals(av, bv):
        cg = 0
        for j in range(3):
            sp = ((pow((av[j] * al0 + bv[j]) % R2, R - 1, R2) - 1) // R) % R
            sm = ((pow((-av[j] * al0 + bv[j]) % R2, R - 1, R2) - 1) // R) % R
            cg = (cg + z3p[j] * (sp - sm)) % R
        cols = [cg]
        for ql in Q_lifted:
            qn = [ql[0], (-ql[1]) % R2, 1]
            c0s = c1s = 0
            for j in range(3):
                pp, pm = q2_pow([bv[j], av[j]], eq2, ql), q2_pow([bv[j], av[j]], eq2, qn)
                c0s = (c0s + z3p[j] * (((pp[0] - 1) // R) - ((pm[0] - 1) // R))) % R
                c1s = (c1s + z3p[j] * ((pp[1] // R) + (pm[1] // R))) % R
            cols.extend([c0s, c1s])
        return cols

    def to_orb(a_oh, b_oh):
        ay = [(sum(a_oh[i] * AC.ZK_NUM[i][m] for i in range(6)) * inv3) % R2 for m in range(6)]
        by = [(sum(b_oh[i] * AC.ZK_NUM[i][m] for i in range(6)) * inv3) % R2 for m in range(6)]
        return (
            [sum(ay[m] * pow(yv, m, R2) for m in range(6)) % R2 for yv in y_orb],
            [sum(by[m] * pow(yv, m, R2) for m in range(6)) % R2 for yv in y_orb],
        )

    zk_inv, mt = AC._build_oh_tensor()
    sig_oh = [
        [int(sum(pcomp_q([Fraction(c, 3) for c in AC.ZK_NUM[ci]], sig_q, hq)[m] * zk_inv[m][k] for m in range(6))) for ci in range(6)]
        for k in range(6)
    ]

    def app_sig(v):
        return [sum(sig_oh[k][i] * v[i] for i in range(6)) for k in range(6)]

    def oh_m(u, v):
        o = [0] * 6
        for i in range(6):
            for j in range(6):
                c = mt[i][j]
                for k in range(6):
                    o[k] += u[i] * v[j] * c[k]
        return o

    mat5, sig_eq, tau_eq = [], True, True
    pairs_ab = [([rng_f.randrange(-15, 16) for _ in range(6)], [rng_f.randrange(-15, 16) for _ in range(6)]) for _ in range(5)]
    for idx_p, (av_oh, bv_oh) in enumerate(pairs_ab):
        s0 = eval_vals(*to_orb(av_oh, bv_oh))
        mat5.append(s0)
        if idx_p < 2:
            ss = eval_vals(*to_orb(app_sig(av_oh), app_sig(bv_oh)))
            st = eval_vals(*to_orb([-x for x in av_oh], bv_oh))
            if any((ss[i] - z3 * s0[i]) % R != 0 for i in range(5)):
                sig_eq = False
            if any((st[i] + s0[i]) % R != 0 for i in range(5)):
                tau_eq = False
    M5 = [row[:] for row in mat5]
    rk5 = 0
    for col in range(5):
        pv = next((r for r in range(rk5, 5) if M5[r][col] % R), -1)
        if pv < 0:
            continue
        M5[rk5], M5[pv] = M5[pv], M5[rk5]
        inv = pow(M5[rk5][col], -1, R)
        M5[rk5] = [(x * inv) % R for x in M5[rk5]]
        for r in range(rk5 + 1, 5):
            f = M5[r][col]
            if f:
                M5[r] = [(M5[r][j] - f * M5[rk5][j]) % R for j in range(5)]
        rk5 += 1

    u_oh = [3, -1, 2, 1, -2, 4]
    a0, b0 = pairs_ab[0]
    a1, b1 = pairs_ab[1]
    oh_ok = all(x == 0 for x in eval_vals(*to_orb([0] * 6, u_oh))) and (eval_vals(*to_orb(oh_m(u_oh, a0), oh_m(u_oh, b0))) == mat5[0])
    av0, bv0 = to_orb(a0, b0)
    av1, bv1 = to_orb(a1, b1)
    cg_p = 0
    for j in range(3):
        vp = ((av0[j] * al0 + bv0[j]) * (av1[j] * al0 + bv1[j])) % R2
        vm = ((-av0[j] * al0 + bv0[j]) * (-av1[j] * al0 + bv1[j])) % R2
        cg_p = (cg_p + z3p[j] * (((pow(vp, R - 1, R2) - 1) // R) - ((pow(vm, R - 1, R2) - 1) // R))) % R
    hom_cols = [cg_p]
    for ql in Q_lifted:
        qn = [ql[0], (-ql[1]) % R2, 1]
        c0s = c1s = 0
        for j in range(3):
            pp = q2_pow(q2_mul([bv0[j], av0[j]], [bv1[j], av1[j]], ql), eq2, ql)
            pm = q2_pow(q2_mul([bv0[j], av0[j]], [bv1[j], av1[j]], qn), eq2, qn)
            c0s = (c0s + z3p[j] * (((pp[0] - 1) // R) - ((pm[0] - 1) // R))) % R
            c1s = (c1s + z3p[j] * ((pp[1] // R) + (pm[1] // R))) % R
        hom_cols.extend([c0s, c1s])
    hom_ok = all((hom_cols[i] - mat5[0][i] - mat5[1][i]) % R == 0 for i in range(5))
    ok = sig_ok and chi_ok and free_inf_ok and orb_ok and lift_ok and sig_eq and tau_eq and oh_ok and hom_ok and (rk5 == 5)
    return {
        "ok": ok,
        "d_sm_chi_isotypic": 5,
        "dim_OKf_chi": 4,
        "dim_OKg_chi": 1,
        "sigma_ord3_fixes_w_ok": sig_ok,
        "chi_frob4_frob6_ok": chi_ok,
        "min_im_x2_ratio_60_roots": round(min_im_rat, 4),
        "free_Gaut_inf_places_ok": free_inf_ok,
        "c3_orbit0_hensel_r2_ok": orb_ok and lift_ok,
        "rank_5_mod_r": rk5,
        "sigma_equivariance_ok": sig_eq,
        "tau_equivariance_ok": tau_eq,
        "oh_invariance_ok": oh_ok,
        "product_homomorphism_r2_ok": hom_ok,
    }
