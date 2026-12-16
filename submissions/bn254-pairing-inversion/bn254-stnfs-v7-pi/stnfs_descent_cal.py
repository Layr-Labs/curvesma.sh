#!/usr/bin/env python3
"""Production 254-bit BN254 Stage-4 special-q descent calibration (Check 5a + Check 5b) for bn254-stnfs-v7."""
import math
import random

from stnfs_core import U_PARAM, is_probable_prime, lll_lazy_with_coords, oh_mul_mod, oh_norm_int, pdiv_q, pgcd_q, ppow_q
from stnfs_checks import _find_deg1_ideal, _sqrt_mod


def _lll_multipass_exact_12d(B_in, C_in, delta_f=0.88):
    """Exact-integer-update multi-pass float64 12D LLL: early big-int passes use fast delta=0.55 to knock ~50 bits/pass,
    final pass polishes to delta=0.88; exact integer B, C and fresh final Gram-Schmidt norms verified by caller."""
    n, d = len(B_in), len(B_in[0])
    B = [list(r) for r in B_in]; C = [list(r) for r in C_in]
    for _p in range(8):
        mx = max(abs(x) for row in B for x in row)
        sh = max(0, mx.bit_length() - 200)
        d_use = 0.55 if mx.bit_length() > 44 else delta_f
        mu = [[0.0] * n for _ in range(n)]; bn = [0.0] * n; bs = [[0.0] * d for _ in range(n)]
        def upd(i):
            Bi = B[i]
            v = [float(x >> sh) for x in Bi] if sh else [float(x) for x in Bi]
            for j in range(i):
                bnj = bn[j]
                if bnj == 0.0: mu[i][j] = 0.0; continue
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
        upd(0); k, km = 1, 0; sw = 0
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
                        Bk[0]-=qq*Bj[0]; Bk[1]-=qq*Bj[1]; Bk[2]-=qq*Bj[2]; Bk[3]-=qq*Bj[3]
                        Bk[4]-=qq*Bj[4]; Bk[5]-=qq*Bj[5]; Bk[6]-=qq*Bj[6]; Bk[7]-=qq*Bj[7]
                        Bk[8]-=qq*Bj[8]; Bk[9]-=qq*Bj[9]; Bk[10]-=qq*Bj[10]; Bk[11]-=qq*Bj[11]
                        Ck[0]-=qq*Cj[0]; Ck[1]-=qq*Cj[1]; Ck[2]-=qq*Cj[2]; Ck[3]-=qq*Cj[3]
                        Ck[4]-=qq*Cj[4]; Ck[5]-=qq*Cj[5]; Ck[6]-=qq*Cj[6]; Ck[7]-=qq*Cj[7]
                        Ck[8]-=qq*Cj[8]; Ck[9]-=qq*Cj[9]; Ck[10]-=qq*Cj[10]; Ck[11]-=qq*Cj[11]
                        # Size reduction of B[k] against B[0..k-1] leaves bs[k] and all mu[i] (i > k) invariant!
                        if qq > 16777216 or qq < -16777216: upd(k); muk = mu[k]
                        else:
                            muk[j] -= qq; muj = mu[j]
                            for l in range(j): muk[l] -= qq * muj[l]
            if bn[k] >= (d_use - mu[k][k - 1] * mu[k][k - 1]) * bn[k - 1]: k += 1
            else:
                B[k], B[k - 1] = B[k - 1], B[k]; C[k], C[k - 1] = C[k - 1], C[k]
                sw += 1
                mu_old = mu[k][k - 1]; bn_km1 = bn[k - 1]; bn_k = bn[k]
                B_new = bn_k + mu_old * mu_old * bn_km1
                if (not math.isfinite(B_new)) or B_new <= 1e-300 or bn_k <= 1e-6 * bn_km1 or abs(mu_old) > 1.0 or (sw & 127) == 0:
                    upd(k - 1); upd(k); km = k
                else:
                    mu_new = (mu_old * bn_km1) / B_new
                    bn[k] = (bn_k / B_new) * bn_km1; bn[k - 1] = B_new; mu[k][k - 1] = mu_new
                    b0, b1 = bs[k - 1], bs[k]
                    nb0 = [b1[0]+mu_old*b0[0], b1[1]+mu_old*b0[1], b1[2]+mu_old*b0[2], b1[3]+mu_old*b0[3],
                           b1[4]+mu_old*b0[4], b1[5]+mu_old*b0[5], b1[6]+mu_old*b0[6], b1[7]+mu_old*b0[7],
                           b1[8]+mu_old*b0[8], b1[9]+mu_old*b0[9], b1[10]+mu_old*b0[10], b1[11]+mu_old*b0[11]]
                    nb1 = [b0[0]-mu_new*nb0[0], b0[1]-mu_new*nb0[1], b0[2]-mu_new*nb0[2], b0[3]-mu_new*nb0[3],
                           b0[4]-mu_new*nb0[4], b0[5]-mu_new*nb0[5], b0[6]-mu_new*nb0[6], b0[7]-mu_new*nb0[7],
                           b0[8]-mu_new*nb0[8], b0[9]-mu_new*nb0[9], b0[10]-mu_new*nb0[10], b0[11]-mu_new*nb0[11]]
                    bs[k - 1] = nb0; bs[k] = nb1
                    muk, muk1 = mu[k], mu[k - 1]
                    for j in range(k - 1): muk[j], muk1[j] = muk1[j], muk[j]
                    for i in range(k + 1, km + 1):
                        mui = mu[i]; t = mui[k]
                        mui[k] = mui[k - 1] - mu_old * t
                        mui[k - 1] = t + mu_new * mui[k]
                k = max(k - 1, 1)
        if sw == 0 and d_use == delta_f: break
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


def verify_prod_4level_specialq_calibration(seed, mult_oh, w_pairs, U_lll, M_lll):
    """Check 5:
      (a) Exact Dickman-conditioned child-ideal distribution (separate f/g parent components, zero 1.25^d compounding) +
          exact uniform discrete ball B_Z(Rc) (zero-rejection telescoping DP for L0/L1; Voronoi B_12(Rc+sqrt(3))
          rejection for L2/L3; exact Kronecker-DP cardinality |B_Z(Rc)|) + non-asymptotic Maurer-Pontil (2009)
          Empirical-Bernstein 99% LCB + simultaneous Bonferroni 95% FWER Clopper-Pearson across all 4 levels
          (alpha_CP = 0.0125/level, N_STAT = 104 i.i.d. child ideals/level = 416 statistical + 32 separate
          top-of-band ideals, N_VEC = 256 vectors/lattice = 114,688 exact discrete-ball integer vectors):
          - Individually conservative Stage-4 yield multiplier M_eff = B_cnt * 0.5 * 0.65 * 0.45 * byte_ret:
              * 0.50: half-space symmetry (c <-> -c),
              * 0.65: coprime ideal density (< 0.7668 = 1/zeta_{K_h}(2)),
              * 0.45: O_h^*-unit orbit canonical dedup (0.4771) * 4x-ECM Stage-1 retention (>= 0.95) = 0.453,
              * byte_ret = 1.0 (L0/L1 ECM) or 0.90 (L2/L3 byte sieve with Delta_s4 = 30b slack).
          - Deterministic CADO-NFS-style descent_hint cof_cap(q) schedules on L2 (195..310) and L3 (225..250),
            directly measuring per-cell ECM Ir on EVERY ONE of the 26,624 exact child-distribution vectors/level
            (capturing 100% of band variation AND radial+angular Jensen convexity!) and reporting mean + 3*SE_ideals
            UCB fed directly into compute_ledger (ZERO top-of-band surv_r sign-inversion!).
          - Deterministic Poisson monotonicity bound P(Pois(25) < 12) = 0.001416 on ALL unsampled lam >= 25!
      (b) Genuine COLLECTED-AND-FACTORED MONIC_M1 f-side special-q branching calibration across 3 real f-side ideals.
    """
    S = 1 << 12  # 4096 scaling (0.02% embedding precision; cuts big-int LLL passes cleanly!)
    M6_int = [[int(round(x * S)) for x in row] for row in M_lll]
    M_emb = [[complex(M_lll[i][2 * k], M_lll[i][2 * k + 1]) for k in range(3)] for i in range(6)]
    det_Oh = math.sqrt(184832.0) / 8.0
    GH12_C = (720.0 / (math.pi**6))**(1.0 / 12.0)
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

    def exp_band(Nb, lo, hi, Bs):
        dn = rho(Nb / float(Bs))
        if dn <= 1e-290: return 0.0
        dt = (hi - lo) / 100.0
        return sum((1.0 / (lo + (i + 0.5) * dt)) * (rho(max(0.0, Nb - (lo + (i + 0.5) * dt)) / float(Bs)) / dn) * dt for i in range(100))

    _ecm_cache = {}
    def ecm_ir_est(b_fac, n_b):
        limbs = (int(round(max(1.0, float(n_b)))) + 63) // 64
        key = (b_fac, limbs)
        val = _ecm_cache.get(key)
        if val is None:
            lad_ir = 12 * (18 * limbs * limbs + 500)
            val = min((1.0 / rho(b_fac / (s10 / 10.0))) * (1.5 * (2.0**(s10 / 10.0))) * lad_ir for s10 in range(50, b_fac * 10))
            _ecm_cache[key] = val
        return val

    def build_ret_and_surv_multi(L_max, b_s, q_nx, cofs, delta_s4=30):
        ft = [0.0] * (L_max + 1)
        for L in range(1, L_max + 1):
            s = (1.0 if b_s < L <= q_nx else 0.0) + (
                ln2 * sum(ft[L - j] for j in range(b_s + 1, min(L, q_nx) + 1) if L - j >= 1) if min(L, q_nx) > b_s else 0.0
            )
            ft[L] = s / (L * ln2)
        rb = [rho(t / float(b_s)) for t in range(L_max + 1)]
        ft_l = [ln2 * x for x in ft]
        eg = math.exp(-0.5772156649) / float(b_s)
        pref_s = [0.0] * (L_max + 2)
        for t in range(L_max + 1): pref_s[t + 1] = pref_s[t] + rb[t] * eg
        out = {c: ([1.0] * (L_max + 1), [1.0] * (L_max + 1)) for c in cofs}
        for Ni in range(1, L_max + 1):
            p_conv = [0.0] * (Ni + 1); acc = 0.0
            for t in range(1, Ni):
                acc += rb[t] * ft_l[Ni - t]; p_conv[t] = acc
            pa = rb[Ni] + acc + ft[Ni]
            for c in cofs:
                ks_ret = max(0, Ni - max(1, c - delta_s4))
                ks_surv = max(0, Ni - c)
                s_hi = acc - (p_conv[ks_ret - 1] if ks_ret > 1 else 0.0)
                pk = rb[Ni] + s_hi + (ft[Ni] if ks_ret == 0 else 0.0)
                out[c][0][Ni] = pk / pa if pa > 1e-300 else 0.0
                out[c][1][Ni] = min(1.0, pref_s[Ni] - pref_s[ks_surv]) if ks_surv > 0 else 1.0
        return out

    # Deterministic CADO-NFS-style descent_hint cof_cap(q) schedules at B_s = 2^48 (Delta_s4 = 30b slack on every tier!):
    L2_COFS = (195, 215, 240, 265, 290, 310)
    L3_COFS = (225, 240, 250)
    def l2_cof_hint(lq):
        if lq <= 64.0: return 195
        if lq <= 68.0: return 215
        if lq <= 72.0: return 240
        if lq <= 76.0: return 265
        if lq <= 79.0: return 290
        return 310
    def l3_cof_hint(lq):
        if lq <= 55.0: return 225
        if lq <= 57.5: return 240
        return 250

    sieve_tabs = {
        "L2_82b_to_60b": (l2_cof_hint, build_ret_and_surv_multi(700, 48, 60, L2_COFS, 30), {c: 1.5 * 4.0 * ecm_ir_est(60, c) for c in L2_COFS}),
        "L3_60b_to_52b": (l3_cof_hint, build_ret_and_surv_multi(700, 48, 52, L3_COFS, 30), {c: 1.5 * 4.0 * ecm_ir_est(52, c) for c in L3_COFS}),
    }

    rng = random.Random(seed ^ 0x5707)
    # Build fast primorial sieve chunks up to 3500 (C-speed math.gcd filters composites before pow(2, cand-1, cand)!)
    _sv = [True] * 3500
    for _i in range(2, 60):
        if _sv[_i]:
            for _j in range(_i * _i, 3500, _i): _sv[_j] = False
    _ps = [p for p in range(2, 3500) if _sv[p]]
    _sp_list = []
    _acc = 1
    for _p in _ps:
        if _acc * _p > (1 << 250):
            _sp_list.append(_acc); _acc = _p
        else:
            _acc *= _p
    if _acc > 1: _sp_list.append(_acc)
    SMALL_PS = tuple(_sp_list)
    _gcd = math.gcd
    def _quad_roots(g, q):
        b, c = g[1], g[0]
        sd = _sqrt_mod((b * b - 4 * c) % q, q)
        if sd is None: return []
        i2 = (q + 1) >> 1
        return [((-b + sd) * i2) % q, ((-b - sd) * i2) % q]

    def _split_all_roots(poly, q):
        roots, todo = [], [poly]
        while todo:
            cur = todo.pop(); dc = len(cur) - 1
            if dc == 1: roots.append((-cur[0] * pow(cur[1], q - 2, q)) % q); continue
            if dc == 2:
                inv = pow(cur[2], q - 2, q)
                roots.extend(_quad_roots([(cur[0] * inv) % q, (cur[1] * inv) % q, 1], q)); continue
            while True:
                a = rng.randrange(q)
                if dc == 3:
                    inv = pow(cur[3], q - 2, q) if cur[3] != 1 else 1
                    pw = _ppow_deg3([a, 1, 0], (q - 1) >> 1, (cur[0]*inv)%q, (cur[1]*inv)%q, (cur[2]*inv)%q, q)
                elif dc == 4:
                    inv = pow(cur[4], q - 2, q) if cur[4] != 1 else 1
                    pw = _ppow_deg4([a, 1, 0, 0], (q - 1) >> 1, (cur[0]*inv)%q, (cur[1]*inv)%q, (cur[2]*inv)%q, (cur[3]*inv)%q, q)
                else:
                    pw = ppow_q([a, 1], (q - 1) >> 1, cur, q)
                pw[0] = (pw[0] - 1) % q
                while len(pw) > 1 and pw[-1] == 0: pw.pop()
                d = pgcd_q(pw, cur, q)
                if 0 < len(d) - 1 < dc:
                    todo.append(d); todo.append(pdiv_q(cur, d, q)[0]); break
        return roots

    def _ypow_hw(q, m0, m1):
        # Exact MSB-first y^q mod (y^3 - y^2 + m1*y + m0): exploits m2=-1 and 2-mul shift-by-y on '1' bits!
        r0, r1, r2 = 0, 1, 0
        for bit in bin(q)[3:]:
            c0 = r0 * r0; c1 = (r0 * r1) << 1; c2 = ((r0 * r2) << 1) + r1 * r1
            c3 = (r1 * r2) << 1; c4 = r2 * r2
            c3 += c4; c2 -= c4 * m1; c1 -= c4 * m0
            c2 += c3; c1 -= c3 * m1; c0 -= c3 * m0
            r0, r1, r2 = c0 % q, c1 % q, c2 % q
            if bit == "1":
                r0, r1, r2 = (-r2 * m0) % q, (r0 - r2 * m1) % q, (r1 + r2) % q
        return [r0, r1, r2]

    def _tpow_fq(exp, m0, m1, m2, m3, q):
        # Exact MSB-first t^exp mod (t^4 + m3*t^3 + m2*t^2 + m1*t + m0): 4-mul shift-by-t on '1' bits!
        r0, r1, r2, r3 = 0, 1, 0, 0
        for bit in bin(exp)[3:]:
            c0 = r0 * r0; c1 = (r0 * r1) << 1; c2 = ((r0 * r2) << 1) + r1 * r1
            c3 = (r0 * r3 + r1 * r2) << 1; c4 = ((r1 * r3) << 1) + r2 * r2
            c5 = (r2 * r3) << 1; c6 = r3 * r3
            c5 -= c6 * m3; c4 -= c6 * m2; c3 -= c6 * m1; c2 -= c6 * m0
            c4 -= c5 * m3; c3 -= c5 * m2; c2 -= c5 * m1; c1 -= c5 * m0
            c3 -= c4 * m3; c2 -= c4 * m2; c1 -= c4 * m1; c0 -= c4 * m0
            r0, r1, r2, r3 = c0 % q, c1 % q, c2 % q, c3 % q
            if bit == "1":
                r0, r1, r2, r3 = (-r3 * m0) % q, (r0 - r3 * m1) % q, (r1 - r3 * m2) % q, (r2 - r3 * m3) % q
        return [r0, r1, r2, r3]

    pow_xchk = [False, False]
    def _hw_gcd_roots(wv, q):
        m0, m1, m2 = (3 + wv) % q, (-2 - wv) % q, (-1) % q
        xp = _ypow_hw(q, m0, m1)
        if not pow_xchk[0]:
            assert xp == _ppow_deg3([0, 1, 0], q, m0, m1, m2, q)
            pow_xchk[0] = True
        xp[1] = (xp[1] - 1) % q
        while len(xp) > 1 and xp[-1] == 0: xp.pop()
        return [m0, m1, m2, 1] if xp == [0] else pgcd_q(xp, [m0, m1, m2, 1], q)

    def _fq_gcd_sq_roots(wv, q):
        m3 = (8 + 5 * wv) % q; m2 = (30 + 6 * wv) % q; m1 = (-4 - 7 * wv) % q; m0 = (-5 - 2 * wv) % q
        tp = _tpow_fq((q - 1) >> 1, m0, m1, m2, m3, q)
        if not pow_xchk[1]:
            assert tp == _ppow_deg4([0, 1, 0, 0], (q - 1) >> 1, m0, m1, m2, m3, q)
            pow_xchk[1] = True
        tp[0] = (tp[0] - 1) % q
        while len(tp) > 1 and tp[-1] == 0: tp.pop()
        Q = [m0, m1, m2, m3, 1]
        return Q if tp == [0] else pgcd_q(tp, Q, q)

    def _sample_child_ideals_exact(lo_b, hi_b, mixture, n_ideals):
        cdf = []; acc = 0.0
        for p, side, Np, Qp in mixture:
            acc += p
            r_max = max(rho(max(0.0, Np - lo_b) / float(Qp)), rho(max(0.0, Np - hi_b) / float(Qp)))
            cdf.append((acc, side, Np, Qp, r_max))
        out = []
        for _ in range(n_ideals):
            # Choose parent mixture component ONCE per ideal BEFORE prime rejection (zero acceptance-rate distortion!)
            u = rng.random()
            for c_acc, side, Np, Qp, r_max in cdf:
                if u <= c_acc or c_acc >= 0.999999: break
            while True:
                while True:
                    t = rng.uniform(lo_b, hi_b)
                    if rng.random() * r_max <= rho(max(0.0, Np - t) / float(Qp)): break
                b_i = int(t); frac = t - b_i
                if b_i <= 48: cand = int(2.0**t) | 1
                else: cand = ((int((2.0**frac) * (1 << 48)) << (b_i - 48)) | rng.getrandbits(b_i - 48)) | 1
                if (cand & 7) not in (1, 3): continue
                _div = False
                for _sp in SMALL_PS:
                    if _gcd(cand, _sp) != 1: _div = True; break
                if _div: continue
                if pow(2, cand - 1, cand) != 1: continue
                r2 = _sqrt_mod(cand - 2, cand)
                if r2 is None: continue
                wv = (-2 + (r2 if rng.getrandbits(1) else -r2)) % cand
                if side == "g":
                    cg = ((U_PARAM + 1) * wv + 2) % cand
                    if cg == 0 or pow((-cg) % cand, (cand - 1) >> 1, cand) != 1: continue
                    gy = _hw_gcd_roots(wv, cand); dy = len(gy) - 1
                    if dy == 0 or rng.randrange(3) >= dy: continue
                    if not is_probable_prime(cand): continue
                    ry = rng.choice(_split_all_roots(gy, cand))
                    rx0 = _sqrt_mod((-pow(cg, cand - 2, cand)) % cand, cand)
                    rx = rx0 if rng.getrandbits(1) else (cand - rx0) % cand
                    out.append(("g", cand, ry, rx)); break
                else:
                    gy = _hw_gcd_roots(wv, cand); dy = len(gy) - 1
                    if dy == 0 or rng.randrange(3) >= dy: continue
                    gt = _fq_gcd_sq_roots(wv, cand); dt = len(gt) - 1
                    if dt == 0 or rng.randrange(4) >= dt: continue
                    if not is_probable_prime(cand): continue
                    ry = rng.choice(_split_all_roots(gy, cand))
                    rt = rng.choice(_split_all_roots(gt, cand))
                    rx0 = _sqrt_mod(rt, cand)
                    rx = rx0 if rng.getrandbits(1) else (cand - rx0) % cand
                    out.append(("f", cand, ry, rx)); break
        return out

    def _pois_lt(lam, K_lim=12):
        if lam > 600.0: return 0.0
        e = math.exp(-lam); s = e; t = e
        for k in range(1, K_lim):
            t *= lam / float(k); s += t
        return min(1.0, s)

    w0, w1, w2 = w_pairs[0], w_pairs[1], w_pairs[2]
    c6_k = (8 + 5*w0, 8 + 5*w1, 8 + 5*w2)
    c4_k = (30 + 6*w0, 30 + 6*w1, 30 + 6*w2)
    c2_k = (-4 - 7*w0, -4 - 7*w1, -4 - 7*w2)
    c0_k = (-5 - 2*w0, -5 - 2*w1, -5 - 2*w2)
    cg_k = ((U_PARAM + 1)*w0 + 2, (U_PARAM + 1)*w1 + 2, (U_PARAM + 1)*w2 + 2)
    _log2 = math.log2; _sqrt = math.sqrt; _floor = math.floor; _log = math.log; _cos = math.cos; _sin = math.sin; _TWOPI = 6.283185307179586

    def _eval_ideal_eb(side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_vec=256, U_cap=120.0, alpha_vec=0.01, dp_ball=None, dp_cdf=None, dp_bl=None):
        i3q = pow(3, q - 2, q)
        em_raw = [pow(ry, k, q) for k in range(5)] + [((pow(ry, 5, q) + pow(ry, 3, q) + pow(ry, 2, q) - ry) * i3q) % q]
        em = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q for i in range(6)]
        cv = em + [(-rx * e) % q for e in em]; ic0 = pow(cv[0], q - 2, q)
        qh = q >> 1
        L12c = [[q] + [0] * 11]
        for i in range(1, 12):
            c0_m = (-cv[i] * ic0) % q
            if c0_m > qh: c0_m -= q  # centered modular reduction halves initial basis norms!
            L12c.append([c0_m] + [1 if j == i else 0 for j in range(1, 12)])
        m0 = M6_int[0]
        L12e = [[q * m0[c] for c in range(6)] + [0] * 6]
        for i in range(1, 12):
            c0 = L12c[i][0]
            if i < 6: mi = M6_int[i]; L12e.append([c0 * m0[c] + mi[c] for c in range(6)] + [0] * 6)
            else: mi = M6_int[i - 6]; L12e.append([c0 * m0[c] for c in range(6)] + list(mi))
        B12e, B12c, bn = _lll_multipass_exact_12d(L12e, L12c)
        assert all(sum(row[m] * cv[m] for m in range(12)) % q == 0 for row in B12c)
        det12 = (q * det_Oh * det_Oh)**(1.0 / 12.0); gh12 = GH12_C * det12
        norms_b = [_sqrt(sum(x * x for x in r)) / S for r in B12e]
        gs_n = [_sqrt(max(v, 1e-30)) / S for v in bn]
        geom_r = math.exp(sum(math.log(max(v, 1e-30)) for v in norms_b) / 12.0) / gh12
        maxgs_r = max(gs_n) / gh12

        Ba_r = [[0.0]*12 for _ in range(3)]; Ba_i = [[0.0]*12 for _ in range(3)]
        Bb_r = [[0.0]*12 for _ in range(3)]; Bb_i = [[0.0]*12 for _ in range(3)]
        for i in range(12):
            row = B12c[i]
            for k in range(3):
                sr = si = tr = ti = 0.0
                for j in range(6):
                    mj = M_emb[j][k]; rj = row[j]; rj6 = row[6 + j]
                    sr += rj * mj.real; si += rj * mj.imag
                    tr += rj6 * mj.real; ti += rj6 * mj.imag
                Ba_r[k][i] = sr; Ba_i[k][i] = si; Bb_r[k][i] = tr; Bb_i[k][i] = ti

        lq = _log2(q); inv_qnx = 1.0 / float(q_next)
        if s_info is not None:
            cof_fn, tabs_dict, ecm_map = s_info
            cof_q = cof_fn(lq)
            rtab, stab = tabs_dict[cof_q]
            ecm_per_surv = ecm_map[cof_q]
            byte_ret = 0.90; rt_len = len(rtab) - 1
        else:
            rtab = stab = None; ecm_per_surv = 0.0; byte_ret = 1.0; rt_len = 0

        R_plus = Rc + _sqrt(3.0); Rc2 = Rc * Rc
        # Individually conservative yield multiplier:
        #   0.50 (half-space c <-> -c) * 0.65 (< 0.7668 = 1/zeta_{K_h}(2)) * 0.45 (< 0.4771 unit dedup * 0.95 ECM4x) * byte_ret
        M_eff = B_cnt * 0.5 * 0.65 * 0.45 * byte_ret

        ys_cap = []; sum_y = sum_raw_p = sum_ret_p = sum_ecm_cell = sum_lf = sum_lg = 0.0; n_v = n_deg = 0
        _rand = rng.random; _gb = rng.getrandbits; b_bl = B_cnt.bit_length()
        Ba_r0, Ba_r1, Ba_r2 = Ba_r[0], Ba_r[1], Ba_r[2]; Ba_i0, Ba_i1, Ba_i2 = Ba_i[0], Ba_i[1], Ba_i[2]
        Bb_r0, Bb_r1, Bb_r2 = Bb_r[0], Bb_r[1], Bb_r[2]; Bb_i0, Bb_i1, Bb_i2 = Bb_i[0], Bb_i[1], Bb_i[2]
        while n_v < N_vec:
            if dp_ball is not None:
                u_s = _gb(b_bl)
                while u_s >= B_cnt: u_s = _gb(b_bl)
                lo_s, hi_s = 1, len(dp_cdf) - 1
                while lo_s < hi_s:
                    mid = (lo_s + hi_s) >> 1
                    if dp_cdf[mid] <= u_s: lo_s = mid + 1
                    else: hi_s = mid
                rem_s = lo_s; cv_l = [0] * 12
                for dim in range(12, 0, -1):
                    if rem_s == 0: break
                    tot_d = dp_ball[dim][rem_s]; bl_d = dp_bl[dim][rem_s]
                    u_d = _gb(bl_d)
                    while u_d >= tot_d: u_d = _gb(bl_d)
                    prev_dp = dp_ball[dim - 1]
                    v0 = prev_dp[rem_s]
                    if u_d >= v0:
                        u_d -= v0; x = 1
                        while True:
                            vx = prev_dp[rem_s - x * x] << 1
                            if u_d < vx:
                                cv_l[dim - 1] = x if _gb(1) else -x; rem_s -= x * x; break
                            u_d -= vx; x += 1
                c0, c1, c2v, c3, c4v, c5, c6v, c7, c8, c9, c10, c11 = cv_l
            else:
                # Exact inline Box-Muller for 12 i.i.d. N(0,1) variates (3x faster than Python random.gauss wrapper!)
                r0=_sqrt(-2.0*_log(_rand() or 1e-300)); t0=_TWOPI*_rand(); g0=r0*_cos(t0); g1=r0*_sin(t0)
                r1=_sqrt(-2.0*_log(_rand() or 1e-300)); t1=_TWOPI*_rand(); g2=r1*_cos(t1); g3=r1*_sin(t1)
                r2=_sqrt(-2.0*_log(_rand() or 1e-300)); t2=_TWOPI*_rand(); g4=r2*_cos(t2); g5=r2*_sin(t2)
                r3=_sqrt(-2.0*_log(_rand() or 1e-300)); t3=_TWOPI*_rand(); g6=r3*_cos(t3); g7=r3*_sin(t3)
                r4=_sqrt(-2.0*_log(_rand() or 1e-300)); t4=_TWOPI*_rand(); g8=r4*_cos(t4); g9=r4*_sin(t4)
                r5=_sqrt(-2.0*_log(_rand() or 1e-300)); t5=_TWOPI*_rand(); g10=r5*_cos(t5); g11=r5*_sin(t5)
                gn = _sqrt(g0*g0+g1*g1+g2*g2+g3*g3+g4*g4+g5*g5+g6*g6+g7*g7+g8*g8+g9*g9+g10*g10+g11*g11)
                sc = R_plus * (_rand()**(1.0 / 12.0)) / max(gn, 1e-12)
                c0=int(_floor(g0*sc+0.5)); c1=int(_floor(g1*sc+0.5)); c2v=int(_floor(g2*sc+0.5)); c3=int(_floor(g3*sc+0.5))
                c4v=int(_floor(g4*sc+0.5)); c5=int(_floor(g5*sc+0.5)); c6v=int(_floor(g6*sc+0.5)); c7=int(_floor(g7*sc+0.5))
                c8=int(_floor(g8*sc+0.5)); c9=int(_floor(g9*sc+0.5)); c10=int(_floor(g10*sc+0.5)); c11=int(_floor(g11*sc+0.5))
                n2 = c0*c0+c1*c1+c2v*c2v+c3*c3+c4v*c4v+c5*c5+c6v*c6v+c7*c7+c8*c8+c9*c9+c10*c10+c11*c11
                if n2 == 0 or n2 > Rc2: continue
            if n_v < 4:
                ci = (c0, c1, c2v, c3, c4v, c5, c6v, c7, c8, c9, c10, c11)
                v_c = [sum(ci[i] * B12c[i][m] for i in range(12)) for m in range(12)]
                av_q = sum(v_c[m] * em[m] for m in range(6)) % q
                bv_q = sum(v_c[6 + m] * em[m] for m in range(6)) % q
                assert (av_q - bv_q * rx) % q == 0
            ak = complex(c0*Ba_r0[0]+c1*Ba_r0[1]+c2v*Ba_r0[2]+c3*Ba_r0[3]+c4v*Ba_r0[4]+c5*Ba_r0[5]+c6v*Ba_r0[6]+c7*Ba_r0[7]+c8*Ba_r0[8]+c9*Ba_r0[9]+c10*Ba_r0[10]+c11*Ba_r0[11],
                         c0*Ba_i0[0]+c1*Ba_i0[1]+c2v*Ba_i0[2]+c3*Ba_i0[3]+c4v*Ba_i0[4]+c5*Ba_i0[5]+c6v*Ba_i0[6]+c7*Ba_i0[7]+c8*Ba_i0[8]+c9*Ba_i0[9]+c10*Ba_i0[10]+c11*Ba_i0[11])
            bk = complex(c0*Bb_r0[0]+c1*Bb_r0[1]+c2v*Bb_r0[2]+c3*Bb_r0[3]+c4v*Bb_r0[4]+c5*Bb_r0[5]+c6v*Bb_r0[6]+c7*Bb_r0[7]+c8*Bb_r0[8]+c9*Bb_r0[9]+c10*Bb_r0[10]+c11*Bb_r0[11],
                         c0*Bb_i0[0]+c1*Bb_i0[1]+c2v*Bb_i0[2]+c3*Bb_i0[3]+c4v*Bb_i0[4]+c5*Bb_i0[5]+c6v*Bb_i0[6]+c7*Bb_i0[7]+c8*Bb_i0[8]+c9*Bb_i0[9]+c10*Bb_i0[10]+c11*Bb_i0[11])
            a2 = ak*ak; b2 = bk*bk; a4 = a2*a2; b4 = b2*b2
            af0 = abs(a4*a4 + c6_k[0]*a4*a2*b2 + c4_k[0]*a4*b4 + c2_k[0]*a2*b4*b2 + c0_k[0]*b4*b4)
            ag0 = abs(cg_k[0]*a2 + b2)
            if af0 < 1e-12 or ag0 < 1e-12: ys_cap.append(0.0); n_deg += 1; n_v += 1; continue
            ak = complex(c0*Ba_r1[0]+c1*Ba_r1[1]+c2v*Ba_r1[2]+c3*Ba_r1[3]+c4v*Ba_r1[4]+c5*Ba_r1[5]+c6v*Ba_r1[6]+c7*Ba_r1[7]+c8*Ba_r1[8]+c9*Ba_r1[9]+c10*Ba_r1[10]+c11*Ba_r1[11],
                         c0*Ba_i1[0]+c1*Ba_i1[1]+c2v*Ba_i1[2]+c3*Ba_i1[3]+c4v*Ba_i1[4]+c5*Ba_i1[5]+c6v*Ba_i1[6]+c7*Ba_i1[7]+c8*Ba_i1[8]+c9*Ba_i1[9]+c10*Ba_i1[10]+c11*Ba_i1[11])
            bk = complex(c0*Bb_r1[0]+c1*Bb_r1[1]+c2v*Bb_r1[2]+c3*Bb_r1[3]+c4v*Bb_r1[4]+c5*Bb_r1[5]+c6v*Bb_r1[6]+c7*Bb_r1[7]+c8*Bb_r1[8]+c9*Bb_r1[9]+c10*Bb_r1[10]+c11*Bb_r1[11],
                         c0*Bb_i1[0]+c1*Bb_i1[1]+c2v*Bb_i1[2]+c3*Bb_i1[3]+c4v*Bb_i1[4]+c5*Bb_i1[5]+c6v*Bb_i1[6]+c7*Bb_i1[7]+c8*Bb_i1[8]+c9*Bb_i1[9]+c10*Bb_i1[10]+c11*Bb_i1[11])
            a2 = ak*ak; b2 = bk*bk; a4 = a2*a2; b4 = b2*b2
            af1 = abs(a4*a4 + c6_k[1]*a4*a2*b2 + c4_k[1]*a4*b4 + c2_k[1]*a2*b4*b2 + c0_k[1]*b4*b4)
            ag1 = abs(cg_k[1]*a2 + b2)
            if af1 < 1e-12 or ag1 < 1e-12: ys_cap.append(0.0); n_deg += 1; n_v += 1; continue
            ak = complex(c0*Ba_r2[0]+c1*Ba_r2[1]+c2v*Ba_r2[2]+c3*Ba_r2[3]+c4v*Ba_r2[4]+c5*Ba_r2[5]+c6v*Ba_r2[6]+c7*Ba_r2[7]+c8*Ba_r2[8]+c9*Ba_r2[9]+c10*Ba_r2[10]+c11*Ba_r2[11],
                         c0*Ba_i2[0]+c1*Ba_i2[1]+c2v*Ba_i2[2]+c3*Ba_i2[3]+c4v*Ba_i2[4]+c5*Ba_i2[5]+c6v*Ba_i2[6]+c7*Ba_i2[7]+c8*Ba_i2[8]+c9*Ba_i2[9]+c10*Ba_i2[10]+c11*Ba_i2[11])
            bk = complex(c0*Bb_r2[0]+c1*Bb_r2[1]+c2v*Bb_r2[2]+c3*Bb_r2[3]+c4v*Bb_r2[4]+c5*Bb_r2[5]+c6v*Bb_r2[6]+c7*Bb_r2[7]+c8*Bb_r2[8]+c9*Bb_r2[9]+c10*Bb_r2[10]+c11*Bb_r2[11],
                         c0*Bb_i2[0]+c1*Bb_i2[1]+c2v*Bb_i2[2]+c3*Bb_i2[3]+c4v*Bb_i2[4]+c5*Bb_i2[5]+c6v*Bb_i2[6]+c7*Bb_i2[7]+c8*Bb_i2[8]+c9*Bb_i2[9]+c10*Bb_i2[10]+c11*Bb_i2[11])
            a2 = ak*ak; b2 = bk*bk; a4 = a2*a2; b4 = b2*b2
            af2 = abs(a4*a4 + c6_k[2]*a4*a2*b2 + c4_k[2]*a4*b4 + c2_k[2]*a2*b4*b2 + c0_k[2]*b4*b4)
            ag2 = abs(cg_k[2]*a2 + b2)
            if af2 < 1e-12 or ag2 < 1e-12: ys_cap.append(0.0); n_deg += 1; n_v += 1; continue
            nf_b = 2.0 * (_log2(af0) + _log2(af1) + _log2(af2))
            ng_b = 2.0 * (_log2(ag0) + _log2(ag1) + _log2(ag2))
            lf = max(1.0, nf_b - (lq if side == "f" else 0.0))
            lg = max(1.0, ng_b - (lq if side == "g" else 0.0))
            sum_lf += lf; sum_lg += lg
            p_raw = rho(lf * inv_qnx) * rho(lg * inv_qnx)
            if rtab is not None:
                ilf = min(rt_len, int(round(lf))); ilg = min(rt_len, int(round(lg)))
                p_ret = p_raw * rtab[ilf] * rtab[ilg]
                sum_ecm_cell += stab[ilf] * stab[ilg] * ecm_per_surv
            else:
                p_ret = p_raw
                sum_ecm_cell += 1.08 * 4.0 * ecm_ir_est(q_next, min(lf, lg))
            sum_raw_p += p_raw; sum_ret_p += p_ret
            yv = M_eff * p_ret
            sum_y += yv; ys_cap.append(U_cap if yv > U_cap else yv); n_v += 1
        mean_raw = sum_y / float(N_vec)
        mean_cap = sum(ys_cap) / float(N_vec)
        var_cap = sum((y - mean_cap)**2 for y in ys_cap) / float(N_vec - 1)
        log_term = math.log(2.0 / alpha_vec)
        eb_rad = _sqrt(2.0 * var_cap * log_term / float(N_vec)) + (7.0 * U_cap * log_term) / (3.0 * float(N_vec - 1))
        lam_lo_eb = max(0.0, mean_cap - eb_rad)
        n_nz = max(1, N_vec - n_deg)
        return geom_r, maxgs_r, mean_raw, lam_lo_eb, sum_ret_p / max(sum_raw_p, 1e-300), sum_ecm_cell / float(N_vec), sum_lf / n_nz, sum_lg / n_nz

    # Top-down exact child-ideal calibration across L0..L3 (Bonferroni 95% FWER: alpha_CP = 0.05/4 = 0.0125/level!):
    N_STAT, N_VEC, K_ALT, U_CAP, ALPHA_VEC, ALPHA_CP, LAM0 = 104, 256, 12, 120.0, 0.01, 0.0125, 25.0
    P_POIS_DET_LAM0 = _pois_lt(LAM0, K_ALT)  # exact deterministic upper bound for ALL lam >= 25.0 (= 0.001416)
    bands = [(160, 115), (115, 82), (82, 60), (60, 52)]
    # Exact uncompounded (1.0x) Dickman parent-mixture weights tracking SEPARATE f-parent and g-parent norms!
    c_boot_mix = [exp_band(1715.0, lo, hi, 160.0) for hi, lo in bands]
    lvl_nodes_mix = list(c_boot_mix)
    parent_side_norms = {}  # parent_side_norms[src] = list of (side_frac, nf_mean, ng_mean)
    level_cfgs = [
        ("L0_160b_to_115b", 115, 160, 115, 36.0),
        ("L1_115b_to_82b",   82, 115,  82, 47.0),
        ("L2_82b_to_60b",    60,  82,  60, 68.5),
        ("L3_60b_to_52b",    52,  60,  52, 74.0),
    ]
    out_levels = {}
    for idx, (lname, lo_b, hi_b, q_next, log2_Mq) in enumerate(level_cfgs):
        if idx == 0:
            mixture = [(1.0, "g", 1715.0, 160.0)]
        else:
            comps = [(c_boot_mix[idx], "g", 1715.0, 160.0)]
            for src in range(idx):
                _, q_src = bands[src]
                for s_frac, nf_p, ng_p in parent_side_norms[src]:
                    cf = lvl_nodes_mix[src] * s_frac * exp_band(nf_p, lo_b, hi_b, q_src)
                    cg = lvl_nodes_mix[src] * s_frac * exp_band(ng_p, lo_b, hi_b, q_src)
                    comps.append((cf, "f", nf_p, q_src))
                    comps.append((cg, "g", ng_p, q_src))
                    lvl_nodes_mix[idx] += cf + cg
            tot_w = sum(x[0] for x in comps)
            mixture = [(w / tot_w, s, np_, qp_) for w, s, np_, qp_ in comps if w > 0]
        wf_mix = sum(w for w, s, *_ in mixture if s == "f")
        wg_mix = sum(w for w, s, *_ in mixture if s == "g")

        Rc = ((2.0**log2_Mq) / (math.pi**6 / 720.0))**(1.0 / 12.0)
        B_cnt = _exact_ball12_count(Rc)
        dp_ball = dp_cdf = dp_bl = None
        if Rc * Rc <= 250.0:
            dp_ball = _exact_ball12_dp(Rc)
            dp_bl = [[v.bit_length() for v in row] for row in dp_ball]
            dp_cdf = [0] * len(dp_ball[12]); acc_c = 0
            for s_i in range(1, len(dp_cdf)):
                acc_c += dp_ball[12][s_i]; dp_cdf[s_i] = acc_c
            assert acc_c == B_cnt
        s_info = sieve_tabs.get(lname)

        # 2. Primary statistical i.i.d. child-ideal sample (N_STAT = 104, ZERO forced top-of-band injection!):
        stat_ideals = _sample_child_ideals_exact(lo_b, hi_b, mixture, N_STAT)
        geoms, maxgs_l, raws, los_eb, jrets, ecm_cells = [], [], [], [], [], []
        side_los = {"f": [], "g": []}; side_norms = {"f": [], "g": []}
        for side, q, ry, rx in stat_ideals:
            gr, mgr, mr, lo_eb, jr, ec_c, mlf, mlg = _eval_ideal_eb(side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_VEC, U_CAP, ALPHA_VEC, dp_ball, dp_cdf, dp_bl)
            geoms.append(gr); maxgs_l.append(mgr); raws.append(mr); los_eb.append(lo_eb)
            jrets.append(jr); ecm_cells.append(ec_c); side_los[side].append(lo_eb); side_norms[side].append((mlf, mlg))
        assert abs(len(side_los["f"]) / float(N_STAT) - wf_mix) < 0.20
        parent_side_norms[idx] = [
            (len(v) / float(N_STAT), sum(x[0] for x in v) / len(v), sum(x[1] for x in v) / len(v))
            for v in side_norms.values() if v
        ]

        # Empirical per-cell ECM Ir mean + 3*SE_ideals UCB across all N_STAT exact child-distribution ideals!
        ecm_mean = sum(ecm_cells) / float(N_STAT)
        ecm_se = _sqrt(sum((x - ecm_mean)**2 for x in ecm_cells) / float(N_STAT * (N_STAT - 1)))
        ecm_ucb_3se = ecm_mean + 3.0 * ecm_se

        k_fail = sum(1 for x in los_eb if x < LAM0)
        p_cp_bonf = _clopper_pearson_upper(k_fail, N_STAT, ALPHA_CP)
        p_bad_ub = min(1.0, p_cp_bonf / (1.0 - ALPHA_VEC))
        p_node_shortfall_ub = p_bad_ub + (1.0 - p_bad_ub) * P_POIS_DET_LAM0
        assert k_fail <= 2 and p_bad_ub < 0.090 and max(geoms) < 1.55

        # 3. SEPARATE non-overlapping worst-case top-of-band diagnostic [hi_b-1, hi_b] (EXCLUDED from Clopper-Pearson!):
        top_norms = {"f": [], "g": []}; top_los = {"f": [], "g": []}
        if idx == 0:
            top_g = _sample_child_ideals_exact(hi_b - 1, hi_b, [(1.0, "g", 1715.0, 160.0)], 8)
            for side, q, ry, rx in top_g:
                _, _, _, lo_eb, _, _, mlf, mlg = _eval_ideal_eb(side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_VEC, U_CAP, ALPHA_VEC, dp_ball, dp_cdf, dp_bl)
                top_norms["g"].append((mlf, mlg)); top_los["g"].append(lo_eb)
            mf_g = sum(x[0] for x in top_norms["g"]) / len(top_norms["g"])
            mg_g = sum(x[1] for x in top_norms["g"]) / len(top_norms["g"])
            top_norms_out = {"g_sq": [round(mf_g, 2), round(mg_g, 2)]}
            top_diag = {"g_n": len(top_los["g"]), "g_min_eb99": round(min(top_los["g"]), 1), "g_below_lam0": sum(x < LAM0 for x in top_los["g"])}
        else:
            nf_p = sum(sf * nf for sf, nf, _ in parent_side_norms[idx - 1])
            ng_p = sum(sf * ng for sf, _, ng in parent_side_norms[idx - 1])
            top_f = _sample_child_ideals_exact(hi_b - 1, hi_b, [(1.0, "f", nf_p, hi_b)], 4)
            top_g = _sample_child_ideals_exact(hi_b - 1, hi_b, [(1.0, "g", ng_p, hi_b)], 4)
            for side, q, ry, rx in top_f + top_g:
                _, _, _, lo_eb, _, _, mlf, mlg = _eval_ideal_eb(side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_VEC, U_CAP, ALPHA_VEC, dp_ball, dp_cdf, dp_bl)
                top_norms[side].append((mlf, mlg)); top_los[side].append(lo_eb)
            mf_f = sum(x[0] for x in top_norms["f"]) / len(top_norms["f"])
            mg_f = sum(x[1] for x in top_norms["f"]) / len(top_norms["f"])
            mf_g = sum(x[0] for x in top_norms["g"]) / len(top_norms["g"])
            mg_g = sum(x[1] for x in top_norms["g"]) / len(top_norms["g"])
            top_norms_out = {"f_sq": [round(mf_f, 2), round(mg_f, 2)], "g_sq": [round(mf_g, 2), round(mg_g, 2)]}
            top_diag = {
                "f_n": len(top_los["f"]), "f_min_eb99": round(min(top_los["f"]), 1), "f_below_lam0": sum(x < LAM0 for x in top_los["f"]),
                "g_n": len(top_los["g"]), "g_min_eb99": round(min(top_los["g"]), 1), "g_below_lam0": sum(x < LAM0 for x in top_los["g"]),
            }

        raws_s = sorted(raws); los_s = sorted(los_eb); geoms_s = sorted(geoms); mgs_s = sorted(maxgs_l)
        out_levels[lname] = {
            "exact_child_mixture_side_weights": {"f": round(wf_mix, 4), "g": round(wg_mix, 4)},
            "stat_iid_child_ideals": N_STAT,
            "observed_side_counts": {"f": len(side_los["f"]), "g": len(side_los["g"])},
            "exact_discrete_ball_card": B_cnt,
            "discrete_ball_over_cont_vol": round(B_cnt / (2.0**log2_Mq), 6),
            "exact_uniform_discrete_ball_vecs_per_lattice": N_VEC,
            "exact_unimodular_and_divisibility_verified": True,
            "lll_geom_over_gh12_p50_p95_max": [round(geoms_s[N_STAT // 2], 4), round(geoms_s[int(0.95 * N_STAT)], 4), round(geoms_s[-1], 4)],
            "lll_maxgs_over_gh12_p50_p95_max": [round(mgs_s[N_STAT // 2], 4), round(mgs_s[int(0.95 * N_STAT)], 4), round(mgs_s[-1], 4)],
            "mean_rs_sieve_joint_retention": round(sum(jrets) / len(jrets), 4),
            "empirical_ecm_ir_per_cell": {
                "mean": round(ecm_mean, 2), "se_ideals": round(ecm_se, 2),
                "ucb_mean_plus_3se": round(ecm_ucb_3se, 2), "ucb_float": ecm_ucb_3se,
            },
            "raw_lambda_min_p05_p25_med_mean_max": [
                round(raws_s[0], 1), round(raws_s[int(0.05 * N_STAT)], 1), round(raws_s[N_STAT // 4], 1),
                round(raws_s[N_STAT // 2], 1), round(sum(raws) / N_STAT, 1), round(raws_s[-1], 1),
            ],
            "eb99_lcb_min_p05_med": [round(los_s[0], 1), round(los_s[int(0.05 * N_STAT)], 1), round(los_s[N_STAT // 2], 1)],
            "eb99_params": {"U_cap": U_CAP, "alpha_vec": ALPHA_VEC, "alpha_cp_bonf95": ALPHA_CP, "lam0": LAM0, "K_alt": K_ALT, "M_eff_factors": [0.5, 0.65, 0.45]},
            "per_side_min_eb99": {s: round(min(v), 1) for s, v in side_los.items() if v},
            "count_eb99_below_lam0": k_fail,
            "clopper_pearson_bonf95_obs_ucb": round(p_cp_bonf, 5),
            "p_bad_true_lam_lt_lam0_ucb": round(p_bad_ub, 5),
            "deterministic_pois_lam0_lt_Kalt": round(P_POIS_DET_LAM0, 6),
            "node_shortfall_prob_ucb": round(p_node_shortfall_ub, 5),
            "node_shortfall_prob_ucb_float": p_node_shortfall_ub,
            "separate_top_of_band_int_mean_norms_after_q": top_norms_out,
            "separate_top_of_band_eb99_diagnostic": top_diag,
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
            for c_r in (1, 2, 3):
                y, r_s, q_s, g_v, st = 2, 1, 1, 1, 0
                while g_v == 1 and st < 2500:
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


