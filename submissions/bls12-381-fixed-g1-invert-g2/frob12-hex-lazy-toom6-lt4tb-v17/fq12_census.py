#!/usr/bin/env python3
"""
100%-faithful real F_{q^12} = F_{q^2}[v]/(v^6 - (1+i)) cyclotomic Phi_12(q)-subgroup
exact-walk censuses (including exact small BLS12 curve u = -56, N = 819,280, q^2/r ~ 2^44).
Zero synthetic hash-minima, exact r_0 = K % 3, truncated K_ord, REDIR_2C, universal
4-observable symmetric escape E_sym(C), exact abort-on-first-TRAIL_TIMEOUT, exact DLP
recovery x_rec == x_secret, empirical upper collision-tail survival vs Rayleigh c_rho=1.12 (C_RHO),
and identical-rule abort-on-first-timeout random-oracle controls.
"""
import math
import random

from bls12_math import esym_select_indices

C_RHO = 1.12  # H1(b) collision-scale constant claimed in proof.md section 6 (v17)

def splitmix64(x, mask64=(1 << 64) - 1):
    x = (x + 0x9e3779b97f4a7c15) & mask64
    x = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & mask64
    x = ((x ^ (x >> 27)) * 0x94d049bb133111eb) & mask64
    return x ^ (x >> 31)


def _make_real_fq12_bls_group(q, r):
    """Exact F_{q^12} = F_{q^2}[v]/(v^6 - (1+i)) with F_{q^2} = F_q[i]/(i^2+1), q=19 mod 24,
    r | Phi_12(q), matching BLS12-381 tower and Hilbert-90 12-orbit canonical key K in [0, q/3]."""
    assert q % 24 == 19 and (q**4 - q**2 + 1) % r == 0 and (r - 1) % 12 == 0
    def m2(a, b): return ((a[0]*b[0] - a[1]*b[1]) % q, (a[0]*b[1] + a[1]*b[0]) % q)
    def p2(a, e):
        res = (1, 0)
        while e:
            if e & 1: res = m2(res, a)
            a = m2(a, a); e >>= 1
        return res
    assert p2((1, 1), (q*q - 1) // 2) != (1, 0) and p2((1, 1), (q*q - 1) // 3) != (1, 0)
    g1 = p2((1, 1), (q - 1) // 6)
    gammas = [(1, 0)]
    for _ in range(5): gammas.append(m2(gammas[-1], g1))
    Z6 = (g1[0]*g1[0] + g1[1]*g1[1]) % q
    assert pow(Z6, 3, q) == q - 1 and g1[1] % q != 0
    z1, z2, z3, z4, z5 = [pow(Z6, k, q) for k in range(1, 6)]
    g10, g11 = g1

    def mul(A, B):
        a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11 = A
        b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11 = B
        r0 = a0*b0 - a1*b1; i0 = a0*b1 + a1*b0
        r1 = a0*b2 - a1*b3 + a2*b0 - a3*b1; i1 = a0*b3 + a1*b2 + a2*b1 + a3*b0
        r2 = a0*b4 - a1*b5 + a2*b2 - a3*b3 + a4*b0 - a5*b1; i2 = a0*b5 + a1*b4 + a2*b3 + a3*b2 + a4*b1 + a5*b0
        r3 = a0*b6 - a1*b7 + a2*b4 - a3*b5 + a4*b2 - a5*b3 + a6*b0 - a7*b1; i3 = a0*b7 + a1*b6 + a2*b5 + a3*b4 + a4*b3 + a5*b2 + a6*b1 + a7*b0
        r4 = a0*b8 - a1*b9 + a2*b6 - a3*b7 + a4*b4 - a5*b5 + a6*b2 - a7*b3 + a8*b0 - a9*b1; i4 = a0*b9 + a1*b8 + a2*b7 + a3*b6 + a4*b5 + a5*b4 + a6*b3 + a7*b2 + a8*b1 + a9*b0
        r5 = a0*b10 - a1*b11 + a2*b8 - a3*b9 + a4*b6 - a5*b7 + a6*b4 - a7*b5 + a8*b2 - a9*b3 + a10*b0 - a11*b1; i5 = a0*b11 + a1*b10 + a2*b9 + a3*b8 + a4*b7 + a5*b6 + a6*b5 + a7*b4 + a8*b3 + a9*b2 + a10*b1 + a11*b0
        h0 = a2*b10 - a3*b11 + a4*b8 - a5*b9 + a6*b6 - a7*b7 + a8*b4 - a9*b5 + a10*b2 - a11*b3; j0 = a2*b11 + a3*b10 + a4*b9 + a5*b8 + a6*b7 + a7*b6 + a8*b5 + a9*b4 + a10*b3 + a11*b2
        h1 = a4*b10 - a5*b11 + a6*b8 - a7*b9 + a8*b6 - a9*b7 + a10*b4 - a11*b5; j1 = a4*b11 + a5*b10 + a6*b9 + a7*b8 + a8*b7 + a9*b6 + a10*b5 + a11*b4
        h2 = a6*b10 - a7*b11 + a8*b8 - a9*b9 + a10*b6 - a11*b7; j2 = a6*b11 + a7*b10 + a8*b9 + a9*b8 + a10*b7 + a11*b6
        h3 = a8*b10 - a9*b11 + a10*b8 - a11*b9; j3 = a8*b11 + a9*b10 + a10*b9 + a11*b8
        h4 = a10*b10 - a11*b11; j4 = a10*b11 + a11*b10
        return (
            (r0 + h0 - j0) % q, (i0 + h0 + j0) % q, (r1 + h1 - j1) % q, (i1 + h1 + j1) % q,
            (r2 + h2 - j2) % q, (i2 + h2 + j2) % q, (r3 + h3 - j3) % q, (i3 + h3 + j3) % q,
            (r4 + h4 - j4) % q, (i4 + h4 + j4) % q, r5 % q, i5 % q,
        )

    def frob(A):
        out = [0]*12
        for k in range(6):
            a0, a1 = A[2*k], -A[2*k+1]; g0, g1k = gammas[k]
            out[2*k] = (a0*g0 - a1*g1k) % q; out[2*k+1] = (a0*g1k + a1*g0) % q
        return tuple(out)

    frob_mats = []
    for j in range(12):
        gs = []
        for k in range(6):
            e = [0]*12; e[2*k] = 1; cur = tuple(e)
            for _ in range(j): cur = frob(cur)
            gs.append((cur[2*k], cur[2*k+1]))
        frob_mats.append((j & 1, gs))

    def apply_frob(A, j):
        j %= 12
        if j == 0: return A
        odd, gs = frob_mats[j]; out = [0]*12
        for k in range(6):
            a0, a1 = A[2*k], (-A[2*k+1] if odd else A[2*k+1]); g0, g1k = gs[k]
            out[2*k] = (a0*g0 - a1*g1k) % q; out[2*k+1] = (a0*g1k + a1*g0) % q
        return tuple(out)

    def pow12(A, e):
        res = (1,0,0,0,0,0,0,0,0,0,0,0); base = A
        while e:
            if e & 1: res = mul(res, base)
            base = mul(base, base); e >>= 1
        return res

    def min_key(y):
        e0 = y[2]; o0 = (y[2]*g10 + y[3]*g11) % q
        bk = e0; bj = 0
        if o0 < bk: bk = o0; bj = 1
        for m, zm in ((2, z1), (4, z2), (6, z3), (8, z4), (10, z5)):
            v = (zm * e0) % q
            if v < bk: bk = v; bj = m
            v = (zm * o0) % q
            if v < bk: bk = v; bj = m + 1
        return bk, bj

    cofac = (q**4 - q**2 + 1) // r; rng = random.Random(2026)
    one12 = (1,0,0,0,0,0,0,0,0,0,0,0)
    while True:
        cand = tuple(rng.randrange(q) for _ in range(12))
        g = pow12(cand, (q**6 - 1) * (q**2 + 1) * cofac)
        if g != one12: break
    lam = q % r
    assert pow12(g, r) == one12 and pow12(g, lam) == frob(g)
    k0, j0 = min_key(g); gc = apply_frob(g, j0)
    assert min_key(gc) == (k0, 0) and k0 <= q // 3
    for j in range(12):
        kj, jj = min_key(apply_frob(gc, j))
        assert kj == k0 and jj == (-j) % 12
    return mul, apply_frob, pow12, g, lam, min_key


def _ro_abort_control(N, dp_bits, T_trail, cap_t, n_tr, seed):
    rng = random.Random(seed); dp_mask = (1 << dp_bits) - 1; base_e = math.sqrt(math.pi * N / 2.0)
    st_ok = []; to_aborts = 0
    for _ in range(n_tr):
        sm = rng.getrandbits(64); dp_ro = {}; v = rng.randrange(N); sr = 1; tr = 0
        while sr < cap_t:
            if (splitmix64(v ^ (sm + 1)) & dp_mask) == 0:
                if v in dp_ro: st_ok.append(sr); break
                dp_ro[v] = 1; v = rng.randrange(N); sr += 1; tr = 0; continue
            if tr >= T_trail: to_aborts += 1; break
            v = splitmix64(v ^ sm) % N; sr += 1; tr += 1
    ms = sum(st_ok) / max(1, len(st_ok))
    return {"ro_trials": n_tr, "ro_solved": len(st_ok), "ro_timeout_aborts": to_aborts,
            "ro_steps_over_base": round(ms / base_e, 4),
            "ro_lag_adj_over_base": round((ms - (1 << dp_bits)) / base_e, 4)}


def _tail_report(st_ok, sqN, dp_bits):
    lag = (1 << dp_bits) if dp_bits > 0 else 0; n = max(1, len(st_ok))
    out = {}
    for t in (1.5, 2.0, 2.5, 3.0):
        out[f"t={t}"] = {"empirical": round(sum(1 for x in st_ok if x > t * sqN + lag) / n, 4),
                         "rayleigh_c_rho": round(math.exp(-(t*t) / (2.0 * C_RHO * C_RHO)), 4)}
    return out


def run_real_fq12_tabulated_census(seed, trials):
    """Exact full-subgroup real F_{q^12}^* Hilbert-90 key tabulation & literal submitted-walk census
    on Phi12-N2k (N=2,058) & Phi12-N8k (N=8,193), both with q^2/r ~ 2^35 (raw TV(c1, Unif(Fq^2)) >= 1 - 4.5e-11).
    Uses ZERO synthetic hash-minima: exact r_0 = K % 3, truncated K_ord, REDIR_2C, E_sym(C),
    exact abort-on-first-TRAIL_TIMEOUT, exact DLP recovery x_rec == x_secret, and RO abort control."""
    specs = [("Phi12-N2k", 27806707, 24697, 2 * trials, 0, 0), ("Phi12-N8k", 46951771, 98317, 2 * trials, 2, trials)]
    scales_out = []; pooled_dense = []; pooled_tails_norm = []
    for name, q, r, d_tr, s_dp, s_tr in specs:
        mul, af, pow12, g, lam, mk = _make_real_fq12_bls_group(q, r)
        N = (r - 1) // 12; pp = [pow(lam, j, r) for j in range(12)]; ksh = max(0, q.bit_length() - 25)
        oid = [0] * r; osh = [0] * r; ok = [0] * (N + 1); orep = [0] * (N + 1)
        cur_y = g; oc = 0
        for x in range(1, r):
            if oid[x] == 0:
                oc += 1; kk, jj = mk(cur_y)
                ok[oc] = kk; orep[oc] = (x * pp[jj]) % r
                for j in range(12):
                    v = (x * pp[j]) % r; oid[v] = oc; osh[v] = (jj - j) % 12
            cur_y = mul(cur_y, g)
        assert oc == N
        for xt in (1, 17, r // 3, r - 2):
            kt, jt = mk(pow12(g, xt))
            assert ok[oid[xt]] == kt and osh[xt] == jt
        q3 = q / 3.0; cnt_r = [0]*3; cnt_k4 = [0]*4; cnt_dp4 = [0]*2; cnt_rdp = [[0]*2 for _ in range(3)]
        for c in range(1, N + 1):
            kv = ok[c]; rv = kv % 3; dv = 1 if (kv & 15) == 0 else 0
            kb = min(3, int((1.0 - (1.0 - kv / q3)**4) * 4.0))
            cnt_r[rv] += 1; cnt_k4[kb] += 1; cnt_dp4[dv] += 1; cnt_rdp[rv][dv] += 1
        chi2_r = round(sum((c - N/3.0)**2 / (N/3.0) for c in cnt_r), 2)
        chi2_k4 = round(sum((c - N/4.0)**2 / (N/4.0) for c in cnt_k4), 2)
        chi2_rdp = round(sum((cnt_rdp[rv][dv] - cnt_r[rv]*cnt_dp4[dv]/N)**2 / max(1e-9, cnt_r[rv]*cnt_dp4[dv]/N) for rv in range(3) for dv in range(2)), 2)
        rng_m = random.Random(seed + r); mu2_vals = []
        for _ in range(5):
            while True:
                mv = [rng_m.randrange(1, r) for _ in range(3)]
                if len({(m * pp[j]) % r for m in mv for j in range(12)}) == 36: break
            indeg = [0] * (N + 1)
            for c in range(1, N + 1):
                xc = orep[c]; kv = ok[c]; rs = kv % 3; ko = kv >> ksh; x1 = (xc + mv[rs]) % r
                if x1 == 0: continue
                c1 = oid[x1]; j1 = osh[x1]; k1 = ok[c1]
                if j1 == 6 and (k1 % 3) == rs and ko < (k1 >> ksh):
                    x2 = (xc + mv[(rs + 1) % 3]) % r
                    if x2 == 0: continue
                    c1 = oid[x2]
                indeg[c1] += 1
            mu2_vals.append(sum(d*(d-1) for d in indeg[1:]) / N)

        def run_mode(dp_bits, n_tr, p_tiers, rseed):
            rng = random.Random(rseed); base_e = math.sqrt(math.pi * N / 2.0); sqN = math.sqrt(N)
            dp_mask = (1 << dp_bits) - 1; T_trail = (24 << dp_bits) if dp_bits > 0 else int(12.0 * sqN)
            cap_t = int(10.0 * sqN) + (30 << dp_bits)
            st_ok = []; to_ab = cap_ab = tot_st = tot_rb = tot_ring = tot_tier = tot_trev = 0
            for _ in range(n_tr):
                xs = rng.randrange(1, r)
                while True:
                    ma = [rng.randrange(1, r) for _ in range(3)]; mb = [rng.randrange(1, r) for _ in range(3)]
                    mv = [(ma[i] + mb[i]*xs) % r for i in range(3)]
                    if len({(m * pp[j]) % r for m in mv for j in range(12)}) == 36: break
                def new_st():
                    while True:
                        aa = rng.randrange(1, r); bb = rng.randrange(1, r); vv = (aa + bb*xs) % r
                        if vv != 0: break
                    j0 = osh[vv]; p0 = pp[j0]; return (aa*p0)%r, (bb*p0)%r, (vv*p0)%r
                def step_f1(aa, bb, vv):
                    kk = ok[oid[vv]]; rs = kk % 3; ko = kk >> ksh
                    na, nb, nv = (aa + ma[rs])%r, (bb + mb[rs])%r, (vv + mv[rs])%r
                    if nv == 0: return na, nb, nv, 0, False, 0
                    j1 = osh[nv]; p1 = pp[j1]; na, nb, nv = (na*p1)%r, (nb*p1)%r, (nv*p1)%r; nk = ok[oid[nv]]
                    if j1 == 6 and (nk % 3) == rs:
                        nko = nk >> ksh
                        if ko < nko:
                            r2 = (rs + 1) % 3; na, nb, nv = (aa + ma[r2])%r, (bb + mb[r2])%r, (vv + mv[r2])%r
                            if nv == 0: return na, nb, nv, 1, False, 0
                            j2 = osh[nv]; p2 = pp[j2]; return (na*p2)%r, (nb*p2)%r, (nv*p2)%r, 1, False, j2
                        if nko < ko: return na, nb, nv, 0, True, j1
                    return na, nb, nv, 0, False, j1
                def esc_sym(cyc):
                    Lc = len(cyc); sigs = [(cyc[i][3] >> ksh, cyc[i][3] % 3, cyc[(i + 1) % Lc][4]) for i in range(Lc)]  # outgoing F1 shift (= next vertex incoming) per spec
                    wins = esym_select_indices(sigs)
                    if len(wins) == 1:
                        vv, va, vb, _, _ = cyc[wins[0]]; return (2*va)%r, (2*vb)%r, (2*vv)%r
                    kw = len(wins); d_per = len(cyc) // kw
                    dj = sum(cyc[(wins[0] + t + 1) % len(cyc)][4] for t in range(d_per)) % 12  # outgoing shifts
                    inv_2k = (2 * pow(kw, r - 2, r)) % r; sa = sb = sv = 0
                    for mm, wi in enumerate(wins):
                        sh = (-mm * dj) % 12; psh = pp[sh]; vv, va, vb, _, _ = cyc[wi]
                        sa = (sa + va*psh)%r; sb = (sb + vb*psh)%r; sv = (sv + vv*psh)%r
                    return (sa*inv_2k)%r, (sb*inv_2k)%r, (sv*inv_2k)%r
                a, b, v = new_st(); dp = {}; ring8 = []; cks = [None]*len(p_tiers)
                s_det = tr_st = 0; st = 1 if dp_bits > 0 else 0; sk2 = False; lj = 0; ok_f = ab_f = False
                while st < cap_t:
                    k = ok[oid[v]]
                    if (k & dp_mask) == 0:
                        cv = oid[v]
                        if cv in dp:
                            a0, b0 = dp[cv]
                            if ((a - a0)%r != 0 or (b - b0)%r != 0) and (b0 - b)%r != 0:
                                assert ((a - a0) * pow((b0 - b)%r, r - 2, r)) % r == xs
                                st_ok.append(st); ok_f = True; break
                        else: dp[cv] = (a, b)
                        if dp_bits > 0:
                            a, b, v = new_st(); st += 1; ring8.clear(); cks = [None]*len(p_tiers); s_det = tr_st = 0; sk2 = False; lj = 0; continue
                    if dp_bits > 0 and tr_st >= T_trail: to_ab += 1; ab_f = True; break
                    ri = next((ii for ii, it in enumerate(ring8) if it[0] == v), -1)
                    if ri != -1:
                        tot_ring += 1; na, nb, nv = esc_sym(ring8[ri:]); st += 1; tr_st += 1
                        if nv == 0: st_ok.append(st); ok_f = True; break
                        j1 = osh[nv]; p1 = pp[j1]; a, b, v = (na*p1)%r, (nb*p1)%r, (nv*p1)%r
                        ring8.clear(); cks = [None]*len(p_tiers); s_det = 0; sk2 = False; lj = 0; continue
                    if s_det > 0 and v in cks:
                        tot_tier += 1; sv = v; cyc = []; ca, cb, cv2, clj = a, b, v, lj
                        for _ in range(cap_t - st):
                            cyc.append((cv2, ca, cb, ok[oid[cv2]], clj))
                            ca, cb, cv2, rb, _, clj = step_f1(ca, cb, cv2)
                            tot_rb += rb; st += 1; tr_st += 1; tot_trev += 1
                            if cv2 == 0 or cv2 == sv: break
                        na, nb, nv = esc_sym(cyc); st += 1; tr_st += 1
                        if nv == 0: st_ok.append(st); ok_f = True; break
                        j1 = osh[nv]; p1 = pp[j1]; a, b, v = (na*p1)%r, (nb*p1)%r, (nv*p1)%r
                        ring8.clear(); cks = [None]*len(p_tiers); s_det = 0; sk2 = False; lj = 0; continue
                    for ti, pt in enumerate(p_tiers):
                        if s_det % pt == 0: cks[ti] = v
                    ring8.append((v, a, b, k, lj))
                    if len(ring8) > 8: ring8.pop(0)
                    if sk2:
                        r2 = ((k % 3) + 1) % 3; na, nb, nv = (a + ma[r2])%r, (b + mb[r2])%r, (v + mv[r2])%r
                        st += 1; tr_st += 1; s_det += 1; sk2 = False
                        if nv == 0: st_ok.append(st); ok_f = True; break
                        j1 = osh[nv]; p1 = pp[j1]; a, b, v = (na*p1)%r, (nb*p1)%r, (nv*p1)%r; lj = j1
                    else:
                        na, nb, nv, rb, sk2, lj = step_f1(a, b, v); tot_rb += rb; st += 1; tr_st += 1; s_det += 1
                        if nv == 0: st_ok.append(st); ok_f = True; break
                        a, b, v = na, nb, nv
                tot_st += st
                if not ok_f and not ab_f: cap_ab += 1
            ms = sum(st_ok) / max(1, len(st_ok))
            se = (sum((x - ms)**2 for x in st_ok) / (len(st_ok)*(len(st_ok)-1)))**0.5 if len(st_ok) > 1 else 0.0
            if dp_bits == 0:
                pooled_dense.extend([x / base_e for x in st_ok])
                pooled_tails_norm.extend([x / sqN for x in st_ok])
            rec = {"dp_bits": dp_bits, "T_trail": T_trail, "trials": n_tr, "solved": len(st_ok),
                   "timeout_aborts": to_ab, "caps": cap_ab, "steps_over_base": round(ms / base_e, 4),
                   "se_over_base": round(se / base_e, 4),
                   "lag_adj_over_base": round((ms - (1 << dp_bits if dp_bits else 0)) / base_e, 4),
                   "rb_rate": round(tot_rb / max(1, tot_st), 5), "ring8_esc_rate": round(tot_ring / max(1, tot_st), 5),
                   "tier_esc_rate": round(tot_tier / max(1, tot_st), 5), "tier_rev_rate": round(tot_trev / max(1, tot_st), 5),
                   "empirical_upper_tail": _tail_report(st_ok, sqN, dp_bits)}
            if dp_bits > 0:
                ro = _ro_abort_control(N, dp_bits, T_trail, cap_t, n_tr, rseed + 77777)
                rec["ro_abort_control"] = ro
                rec["ratio_to_ro_control"] = round((ms / base_e) / max(1e-9, ro["ro_steps_over_base"]), 4)
            return rec

        sc_rec = {
            "group": name, "q": q, "r": r, "N": N, "q2_over_r_log2": round(math.log2(q*q / r), 2),
            "raw_c1_tv_from_unif_fq2_lb": f"1 - {r/(q*q):.3e}",
            "full_subgroup_4obs_audit": {"orbits": N, "r0_chi2_2dof": chi2_r, "kord_q4_chi2_3dof": chi2_k4,
                                         "dp4_pop_rate": round(cnt_dp4[1] / N, 4), "r0_vs_dp4_chi2_2dof": chi2_rdp},
            "exact_full_graph_mu2_F1_5setups": [round(x, 4) for x in mu2_vals],
            "exact_full_graph_mu2_mean": round(sum(mu2_vals) / len(mu2_vals), 4),
            "dense_dp": run_mode(0, d_tr, (16, 64), seed + 1000 + r),
        }
        if s_tr > 0:
            sc_rec["sparse_dp_abort_on_timeout"] = run_mode(s_dp, s_tr, (16,), seed + 2000 + r)
        scales_out.append(sc_rec)

    pm = sum(pooled_dense) / len(pooled_dense)
    pse = (sum((x - pm)**2 for x in pooled_dense) / (len(pooled_dense)*(len(pooled_dense)-1)))**0.5
    ptails = {f"t={t}": {"empirical": round(sum(1 for z in pooled_tails_norm if z > t) / len(pooled_tails_norm), 4),
                         "rayleigh_c_rho": round(math.exp(-(t*t) / (2.0 * C_RHO * C_RHO)), 4)}
              for t in (1.5, 2.0, 2.5, 3.0)}
    return {
        "scales": scales_out, "pooled_dense_trials": len(pooled_dense),
        "pooled_dense_steps_over_base": round(pm, 4), "pooled_dense_se": round(pse, 4),
        "pooled_dense_upper_tail_vs_rayleigh_c_rho": ptails, "c_rho_claimed": C_RHO,
        "scope": "Real F_{q^12}^* cyclotomic subgroups (raw TV(c1, Unif(Fq^2)) >= 1 - 4.5e-11) running exact submitted walk (K%3, truncated K_ord, E_sym(C), abort-on-first-timeout); consistency support at tested scales only.",
    }


def run_real_fq12_live_census(seed, trials):
    """Live on-the-fly real F_{q^12}^* exact-walk DLP census (zero tabulation, zero synthetic hashes) on:
      1. Phi12-N32k (q=93,891,547, r=393,241, N=32,770, q^2/r ~ 2^35): dense + sparse dp=3 abort-on-timeout;
      2. BLS12-u56-N819k (exact small BLS12 curve u=-56, r=u^4-u^2+1=9,831,361, q=((u-1)^2*r)//3+u=10,647,363,907,
         N=819,280 ~ 2^19.64, q^2/r ~ 2^44, raw TV >= 1 - 2^-43.4): sparse dp=4 abort-on-timeout + 4-obs & multi-density DP audit."""
    u56 = -56; r56 = u56**4 - u56**2 + 1; q56 = ((u56 - 1)**2 * r56) // 3 + u56
    assert r56 == 9831361 and q56 == 10647363907
    one12 = (1,0,0,0,0,0,0,0,0,0,0,0)

    def run_live_group(name, q, r, modes, collect_obs=False):
        mul, af, pow12, g, lam, mk = _make_real_fq12_bls_group(q, r)
        N = (r - 1) // 12; pp = [pow(lam, j, r) for j in range(12)]; ksh = max(0, q.bit_length() - 25)
        q3 = q / 3.0; obs_n = 0; cnt_r = [0]*3; cnt_j = [0]*12; cnt_k4 = [0]*4
        cnt_dp = {4: 0, 6: 0, 8: 0, 10: 0}; cnt_rdp4 = [[0]*2 for _ in range(3)]; cnt_k4r = [[0]*3 for _ in range(4)]
        cnt_k4dp4 = [[0]*2 for _ in range(4)]
        out_modes = {}
        for mname, dp_bits, n_tr, p_tiers, rseed in modes:
            rng = random.Random(rseed); base_e = math.sqrt(math.pi * N / 2.0); sqN = math.sqrt(N)
            dp_mask = (1 << dp_bits) - 1; T_trail = (24 << dp_bits) if dp_bits > 0 else int(12.0 * sqN)
            cap_t = int(10.0 * sqN) + (30 << dp_bits)
            st_ok = []; to_ab = cap_ab = tot_st = tot_rb = tot_ring = tot_tier = 0
            for _ in range(n_tr):
                xs = rng.randrange(1, r); z = pow12(g, xs)
                while True:
                    ma = [rng.randrange(1, r) for _ in range(3)]; mb = [rng.randrange(1, r) for _ in range(3)]
                    mv = [(ma[i] + mb[i]*xs) % r for i in range(3)]
                    if len({(m * pp[j]) % r for m in mv for j in range(12)}) == 36: break
                M_gt = [mul(pow12(g, ma[i]), pow12(z, mb[i])) for i in range(3)]
                def new_st():
                    while True:
                        aa = rng.randrange(1, r); bb = rng.randrange(1, r)
                        if (aa + bb*xs) % r != 0: break
                    yy = mul(pow12(g, aa), pow12(z, bb)); kk, jj = mk(yy)
                    return af(yy, jj), (aa*pp[jj])%r, (bb*pp[jj])%r, kk, jj
                def step_f1(yy, aa, bb, kk):
                    rs = kk % 3; ko = kk >> ksh; y1 = mul(yy, M_gt[rs]); a1 = (aa + ma[rs])%r; b1 = (bb + mb[rs])%r
                    if y1 == one12: return y1, a1, b1, 0, 0, False, 0, 0
                    k1, j1 = mk(y1); y1c = af(y1, j1); a1c = (a1*pp[j1])%r; b1c = (b1*pp[j1])%r
                    if j1 == 6 and (k1 % 3) == rs:
                        k1o = k1 >> ksh
                        if ko < k1o:
                            r2 = (rs + 1) % 3; y2 = mul(yy, M_gt[r2]); a2 = (aa + ma[r2])%r; b2 = (bb + mb[r2])%r
                            if y2 == one12: return y2, a2, b2, 0, 1, False, 0, j1
                            k2, j2 = mk(y2); return af(y2, j2), (a2*pp[j2])%r, (b2*pp[j2])%r, k2, 1, False, j2, j1
                        if k1o < ko: return y1c, a1c, b1c, k1, 0, True, j1, j1
                    return y1c, a1c, b1c, k1, 0, False, j1, j1
                def esc_sym(cyc):
                    Lc = len(cyc); sigs = [(cyc[i][3] >> ksh, cyc[i][3] % 3, cyc[(i + 1) % Lc][4]) for i in range(Lc)]  # outgoing F1 shift (= next vertex incoming) per spec
                    wins = esym_select_indices(sigs)
                    if len(wins) == 1:
                        vy, va, vb, _, _ = cyc[wins[0]]; return mul(vy, vy), (2*va)%r, (2*vb)%r
                    kw = len(wins); d_per = len(cyc) // kw
                    dj = sum(cyc[(wins[0] + t + 1) % len(cyc)][4] for t in range(d_per)) % 12  # outgoing shifts
                    inv_2k = (2 * pow(kw, r - 2, r)) % r; pe = one12; sa = sb = 0
                    for mm, wi in enumerate(wins):
                        sh = (-mm * dj) % 12; vy, va, vb, _, _ = cyc[wi]
                        pe = mul(pe, af(vy, sh)); sa = (sa + va*pp[sh])%r; sb = (sb + vb*pp[sh])%r
                    return pow12(pe, inv_2k), (sa*inv_2k)%r, (sb*inv_2k)%r
                y, a, b, k, lj = new_st(); j_raw_obs = lj; dp = {}; ring8 = []; cks = [None]*len(p_tiers)
                s_det = tr_st = 0; st = 1 if dp_bits > 0 else 0; sk2 = False; ok_f = ab_f = False; seen_tr = set()
                while st < cap_t:
                    if collect_obs and y not in seen_tr:
                        seen_tr.add(y); obs_n += 1; rv = k % 3; dv4 = 1 if (k & 15) == 0 else 0
                        kb = min(3, int((1.0 - (1.0 - k / q3)**4) * 4.0))
                        cnt_r[rv] += 1; cnt_j[j_raw_obs] += 1; cnt_k4[kb] += 1
                        cnt_rdp4[rv][dv4] += 1; cnt_k4r[kb][rv] += 1; cnt_k4dp4[kb][dv4] += 1
                        for db in (4, 6, 8, 10):
                            if (k & ((1 << db) - 1)) == 0: cnt_dp[db] += 1
                    if (k & dp_mask) == 0:
                        if y in dp:
                            a0, b0 = dp[y]
                            if ((a - a0)%r != 0 or (b - b0)%r != 0) and (b0 - b)%r != 0:
                                assert ((a - a0) * pow((b0 - b)%r, r - 2, r)) % r == xs
                                st_ok.append(st); ok_f = True; break
                        else: dp[y] = (a, b)
                        if dp_bits > 0:
                            y, a, b, k, lj = new_st(); j_raw_obs = lj; st += 1; ring8.clear(); cks = [None]*len(p_tiers); s_det = tr_st = 0; sk2 = False; continue
                    if dp_bits > 0 and tr_st >= T_trail: to_ab += 1; ab_f = True; break
                    ri = next((ii for ii, it in enumerate(ring8) if it[0] == y), -1)
                    if ri != -1:
                        tot_ring += 1; ny, na, nb = esc_sym(ring8[ri:]); st += 1; tr_st += 1
                        if ny == one12: st_ok.append(st); ok_f = True; break
                        nk, nj = mk(ny); y, a, b, k, lj = af(ny, nj), (na*pp[nj])%r, (nb*pp[nj])%r, nk, nj; j_raw_obs = nj
                        ring8.clear(); cks = [None]*len(p_tiers); s_det = 0; sk2 = False; continue
                    if s_det > 0 and y in cks:
                        tot_tier += 1; sv = y; cyc = []; cy, ca, cb, ck_, clj = y, a, b, k, lj
                        for _ in range(cap_t - st):
                            cyc.append((cy, ca, cb, ck_, clj))
                            cy, ca, cb, ck_, rb, _, clj, _ = step_f1(cy, ca, cb, ck_)
                            tot_rb += rb; st += 1; tr_st += 1
                            if cy == one12 or cy == sv: break
                        ny, na, nb = esc_sym(cyc); st += 1; tr_st += 1
                        if ny == one12: st_ok.append(st); ok_f = True; break
                        nk, nj = mk(ny); y, a, b, k, lj = af(ny, nj), (na*pp[nj])%r, (nb*pp[nj])%r, nk, nj; j_raw_obs = nj
                        ring8.clear(); cks = [None]*len(p_tiers); s_det = 0; sk2 = False; continue
                    for ti, pt in enumerate(p_tiers):
                        if s_det % pt == 0: cks[ti] = y
                    ring8.append((y, a, b, k, lj))
                    if len(ring8) > 8: ring8.pop(0)
                    if sk2:
                        r2 = ((k % 3) + 1) % 3; ny = mul(y, M_gt[r2]); na = (a + ma[r2])%r; nb = (b + mb[r2])%r
                        st += 1; tr_st += 1; s_det += 1; sk2 = False
                        if ny == one12: st_ok.append(st); ok_f = True; break
                        nk, nj = mk(ny); y, a, b, k, lj = af(ny, nj), (na*pp[nj])%r, (nb*pp[nj])%r, nk, nj; j_raw_obs = nj
                    else:
                        y, a, b, k, rb, sk2, lj, j_raw_obs = step_f1(y, a, b, k); tot_rb += rb; st += 1; tr_st += 1; s_det += 1
                        if y == one12: st_ok.append(st); ok_f = True; break
                tot_st += st
                if not ok_f and not ab_f: cap_ab += 1
            ms = sum(st_ok) / max(1, len(st_ok))
            se = (sum((x - ms)**2 for x in st_ok) / (len(st_ok)*(len(st_ok)-1)))**0.5 if len(st_ok) > 1 else 0.0
            mrec = {"dp_bits": dp_bits, "T_trail": T_trail, "T_trail_over_sqrtN": round(T_trail / sqN, 3),
                    "trials": n_tr, "solved": len(st_ok), "timeout_aborts": to_ab, "caps": cap_ab,
                    "steps_over_base": round(ms / base_e, 4), "se_over_base": round(se / base_e, 4),
                    "lag_adj_over_base": round((ms - (1 << dp_bits if dp_bits else 0)) / base_e, 4),
                    "rb_rate": round(tot_rb / max(1, tot_st), 5), "ring8_esc_rate": round(tot_ring / max(1, tot_st), 5),
                    "tier_esc_rate": round(tot_tier / max(1, tot_st), 5),
                    "empirical_upper_tail": _tail_report(st_ok, sqN, dp_bits)}
            if dp_bits > 0:
                ro = _ro_abort_control(N, dp_bits, T_trail, cap_t, max(128, n_tr), rseed + 88888)
                mrec["ro_abort_control"] = ro
                mrec["ratio_to_ro_control"] = round((ms / base_e) / max(1e-9, ro["ro_steps_over_base"]), 4)
            out_modes[mname] = mrec
        res = {"group": name, "q": q, "r": r, "N": N, "q2_over_r_log2": round(math.log2(q*q / r), 2),
               "raw_c1_tv_from_unif_fq2_lb": f"1 - {r/(q*q):.3e}", **out_modes}
        if collect_obs and obs_n > 0:
            dp_rates = {}
            for db in (4, 6, 8, 10):
                pth = 2.0**(-db); zsc = (cnt_dp[db] - obs_n*pth) / math.sqrt(obs_n*pth*(1.0 - pth))
                dp_rates[f"dp_2m{db}"] = {"hits": cnt_dp[db], "rate": round(cnt_dp[db]/obs_n, 5), "ideal": pth, "z": round(zsc, 2)}
            res["four_observable_sparse_subgroup_audit"] = {
                "distinct_orbits_observed": obs_n,
                "r0_chi2_2dof": round(sum((c - obs_n/3.0)**2 / (obs_n/3.0) for c in cnt_r), 2),
                "j_shift_chi2_11dof": round(sum((c - obs_n/12.0)**2 / (obs_n/12.0) for c in cnt_j), 2),
                "kord_q4_chi2_3dof": round(sum((c - obs_n/4.0)**2 / (obs_n/4.0) for c in cnt_k4), 2),
                "r0_vs_dp4_chi2_2dof": round(sum((cnt_rdp4[rv][dv] - cnt_r[rv]*(cnt_dp[4] if dv else obs_n-cnt_dp[4])/obs_n)**2 / max(1e-9, cnt_r[rv]*(cnt_dp[4] if dv else obs_n-cnt_dp[4])/obs_n) for rv in range(3) for dv in range(2)), 2),
                "kord_q4_vs_r0_chi2_6dof": round(sum((cnt_k4r[kb][rv] - cnt_k4[kb]*cnt_r[rv]/obs_n)**2 / max(1e-9, cnt_k4[kb]*cnt_r[rv]/obs_n) for kb in range(4) for rv in range(3)), 2),
                "kord_q4_vs_dp4_chi2_3dof": round(sum((cnt_k4dp4[kb][dv] - cnt_k4[kb]*(cnt_dp[4] if dv else obs_n-cnt_dp[4])/obs_n)**2 / max(1e-9, cnt_k4[kb]*(cnt_dp[4] if dv else obs_n-cnt_dp[4])/obs_n) for kb in range(4) for dv in range(2)), 2),
                "multi_density_dp_rates": dp_rates,
            }
        return res

    g32 = run_live_group("Phi12-N32k", 93891547, 393241, [
        ("dense_dp", 0, trials, (16, 64), seed + 3100),
        ("sparse_dp3_abort_on_timeout", 3, trials, (16,), seed + 3200),
    ], collect_obs=False)
    g56 = run_live_group("BLS12-u56-N819k", q56, r56, [
        ("sparse_dp4_abort_on_timeout", 4, trials, (16, 64), seed + 5600),
    ], collect_obs=True)
    return {
        "phi12_N32k_live": g32,
        "bls12_u56_N819k_live": g56,
        "scope": "Live on-the-fly F_{q^12}^* exact-walk DLP solves (zero tabulation, zero synthetic hashes), including exact small BLS12 curve u=-56 (N=819,280, q^2/r ~ 2^44); consistency support at tested scales only.",
    }


def summarize_c_rho_support(tab, live):
    """Per-scale H1(b) audit: every collision-time point estimate and every empirical upper-tail
    quantile against the claimed c_rho, listing exceedances explicitly (no pooling hides them)."""
    c = C_RHO
    rows, exceed = [], []
    def add(name, mode, rec):
        if not rec:
            return
        so = rec["steps_over_base"]; se = rec["se_over_base"]; la = rec["lag_adj_over_base"]
        rows.append({"scale": name, "mode": mode, "trials": rec["trials"], "solved": rec["solved"],
                     "timeout_aborts": rec["timeout_aborts"], "steps_over_base": so, "se_over_base": se,
                     "lag_adj_over_base": la, "point_estimate_below_c_rho": so < c,
                     "z_vs_c_rho": round((so - c) / se, 2) if se > 0 else None})
        for t, v in rec["empirical_upper_tail"].items():
            if v["empirical"] > v["rayleigh_c_rho"]:
                exceed.append({"scale": name, "mode": mode, "trials": rec["trials"], "t": t,
                               "empirical": v["empirical"], "rayleigh_c_rho": v["rayleigh_c_rho"],
                               "excess_trials": round((v["empirical"] - v["rayleigh_c_rho"]) * rec["trials"], 2)})
    for sc in tab["scales"]:
        add(sc["group"], "dense_dp", sc.get("dense_dp"))
        add(sc["group"], "sparse_dp_abort_on_timeout", sc.get("sparse_dp_abort_on_timeout"))
    for key, mode in (("phi12_N32k_live", "dense_dp"), ("phi12_N32k_live", "sparse_dp3_abort_on_timeout"),
                      ("bls12_u56_N819k_live", "sparse_dp4_abort_on_timeout")):
        sc = live.get(key, {})
        add(sc.get("group", key), mode, sc.get(mode))
    pooled_tail_ok = all(v["empirical"] <= v["rayleigh_c_rho"]
                         for v in tab["pooled_dense_upper_tail_vs_rayleigh_c_rho"].values())
    return {"c_rho": c, "per_scale": rows,
            "max_point_estimate": max(r["steps_over_base"] for r in rows),
            "all_point_estimates_below_c_rho": all(r["point_estimate_below_c_rho"] for r in rows),
            "pooled_dense_steps_over_base": tab["pooled_dense_steps_over_base"],
            "pooled_dense_se": tab["pooled_dense_se"],
            "pooled_dense_tail_quantiles_all_below_rayleigh_c_rho": pooled_tail_ok,
            "per_scale_tail_exceedances": exceed,
            "note": "Finite-scale consistency evidence only; per-scale tail exceedances are reported, not suppressed."}
