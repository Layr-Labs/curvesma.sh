#!/usr/bin/env python3
"""Production 254-bit BN254 Stage-4 special-q descent calibration (Check 5a + 5b + 5c live multi-piece ECM) for bn254-stnfs-v21."""
import math
import random

from stnfs_core import U_PARAM, is_probable_prime, lll_lazy_with_coords, oh_mul_mod, oh_norm_int, pdiv_q, pgcd_q, ppow_q
from stnfs_checks import (
    STAGE4_COMPLETE_2SIDE_SPECS, _clopper_pearson_upper, _exact_ball12_count, _exact_ball12_dp,
    _find_deg1_ideal, _mat_inv_float, _run_live_montgomery_ecm_check, _sqrt_mod, complete_two_sided_ecm_budget,
)


def _lll_multipass_exact_12d(B_in, C_in, delta_f=0.80):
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
            if sh:
                v0=float(Bi[0]>>sh); v1=float(Bi[1]>>sh); v2=float(Bi[2]>>sh); v3=float(Bi[3]>>sh)
                v4=float(Bi[4]>>sh); v5=float(Bi[5]>>sh); v6=float(Bi[6]>>sh); v7=float(Bi[7]>>sh)
                v8=float(Bi[8]>>sh); v9=float(Bi[9]>>sh); v10=float(Bi[10]>>sh); v11=float(Bi[11]>>sh)
            else:
                v0=float(Bi[0]); v1=float(Bi[1]); v2=float(Bi[2]); v3=float(Bi[3])
                v4=float(Bi[4]); v5=float(Bi[5]); v6=float(Bi[6]); v7=float(Bi[7])
                v8=float(Bi[8]); v9=float(Bi[9]); v10=float(Bi[10]); v11=float(Bi[11])
            mui = mu[i]
            for j in range(i):
                bnj = bn[j]
                if bnj == 0.0: mui[j] = 0.0; continue
                b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11 = bs[j]
                mij = (v0*b0+v1*b1+v2*b2+v3*b3+v4*b4+v5*b5+v6*b6+v7*b7+v8*b8+v9*b9+v10*b10+v11*b11) / bnj
                mui[j] = mij
                v0-=mij*b0; v1-=mij*b1; v2-=mij*b2; v3-=mij*b3; v4-=mij*b4; v5-=mij*b5
                v6-=mij*b6; v7-=mij*b7; v8-=mij*b8; v9-=mij*b9; v10-=mij*b10; v11-=mij*b11
            bs[i] = (v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11)
            bn[i] = v0*v0+v1*v1+v2*v2+v3*v3+v4*v4+v5*v5+v6*v6+v7*v7+v8*v8+v9*v9+v10*v10+v11*v11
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


def verify_prod_4level_specialq_calibration(seed, mult_oh, w_pairs, U_lll, M_lll):
    """Check 5 (bn254-stnfs-v21):
      (a) Per-ideal-normalized top-down special-q calibration across L0..L3 with:
          - Numerical per-vector Stage-4 Burnside (conservative Rc+1e-4 tol) orbit multiplicity M_U^q(c_j) inside B_Z(Rc) over Lambda_shell,
          - Proved ECM curve-count union-bound retention (8x curves L0/L1 >= 0.977, 6x curves L2/L3 >= 0.970),
          - PER-IDEAL EQUAL-WEIGHT normalized empirical parent norm distributions (each parent ideal normalized to
            weight 1 BEFORE averaging 1/N_STAT across ideals — ZERO yield-weighting bias across parent ideals,
            matching fixed <= 12 alternatives/encountered ideal!) PLUS worst-quartile parent stress matrix!
          - EXPLICIT deterministic execution budgets:
            * L0: deterministic per-cell norm cap (640b; skipped above cap);
            * L1/L2/L3: explicit hard per-node ECM survivor counter cap S_cap(L) (stopping ECM after S_cap surviving
              cells per node -> deterministic per-node ECM ceiling under analytical ecm_ir; modeled survivor-cap
              utilization E[S_q]/S_cap verified <= 0.55 across all 96 calibrated lattices under smoothness heuristics!).
          - Exact uniform discrete ball B_Z(Rc), Maurer-Pontil EB99 LCB (N_STAT=96, N_VEC=64, U_CAP=110.0),
            Bonferroni-95% FWER Clopper-Pearson (alpha_CP=0.0125/level), and deterministic Pois(25)<12 = 0.001416.
      (b) Genuine COLLECTED-AND-FACTORED MONIC_M1 f-side special-q branching calibration (3 real f-side ideals).
      (c) LIVE executed XZ projective Montgomery-curve Stage-1 ECM on 12 real composite MONIC_M1 algebraic norms.
    """
    S = 1 << 12
    M6_int = [[int(round(x * S)) for x in row] for row in M_lll]
    M_emb = [[complex(M_lll[j][2 * k], M_lll[j][2 * k + 1]) for k in range(3)] for j in range(6)]
    det_Oh = math.sqrt(184832.0) / 8.0
    GH12_C = (720.0 / (math.pi**6))**(1.0 / 12.0)
    ln2 = math.log(2.0)

    # Precompute provably exhaustive finite unit shell Lambda_shell for Numerical per-vector Stage-4 Burnside (conservative Rc+1e-4 tol) M_U^q(c_j)!
    # Exact complex embeddings of proved fundamental units e1 = 1 - y, e2 = e1 * sigma(e1) (unit_index1):
    U_inv = _mat_inv_float(U_lll)
    raw_emb = [[sum(U_inv[i][j] * M_emb[j][k] for j in range(6)) for k in range(3)] for i in range(6)]
    assert all(abs(raw_emb[0][k] - 1.0) < 1e-4 for k in range(3))
    e1_oh = [1, -1, 0, 0, 0, 0]; e2_oh = [0, 1, 0, -1, 0, 1]
    e1_emb = [sum(e1_oh[i] * raw_emb[i][k] for i in range(6)) for k in range(3)]
    e2_emb = [sum(e2_oh[i] * raw_emb[i][k] for i in range(6)) for k in range(3)]
    # Exhaustive shell for max_k ln|eps^(k)| <= SHELL_RAD = 9.0 (sum_k ln|eps^(k)| = 0 => min_k >= -18.0).
    # Verify NO boundary point with max(|k1|, |k2|) == 24 has max_pos_log <= 9.0 (proves box [-24, 24]^2 exhaustive!).
    SHELL_RAD = 9.0
    UNIT_SHELL = []
    for k1 in range(-24, 25):
        for k2 in range(-24, 25):
            if k1 == 0 and k2 == 0: continue  # identity eps=1 always inside B_Z(Rc), counted via mu_q = 1!
            zs = [(e1_emb[k]**k1) * (e2_emb[k]**k2) for k in range(3)]
            m2s = [abs(z)**2 for z in zs]
            mpos = max(0.5 * math.log(m) for m in m2s)
            if mpos <= SHELL_RAD:
                assert abs(k1) < 24 and abs(k2) < 24, "Unit shell box not exhaustive!"
                UNIT_SHELL.append((mpos, m2s[0], m2s[1], m2s[2], (zs[0].real, zs[0].imag, zs[1].real, zs[1].imag, zs[2].real, zs[2].imag)))
    UNIT_SHELL.sort(key=lambda x: x[0])
    UNIT_SHELL = tuple(UNIT_SHELL)

    # Exact Dickman rho table (100% identical spu=200 implicit trapezoid to experiment.py!)
    _spu = 200; _step = 1.0 / _spu; _rk = [0.0] * (30 * _spu + 1)
    for _i in range(len(_rk)):
        _u = _i * _step
        if _u <= 1.0: _rk[_i] = 1.0
        elif _u <= 2.0: _rk[_i] = 1.0 - math.log(_u)
        else: _rk[_i] = max(1e-300, (0.5 * _rk[_i - _spu] + sum(_rk[_i - _spu + 1 : _i])) * _step / (_u - 0.5 * _step))
    def rho(u):
        if u <= 1.0: return 1.0
        if u >= 29.99: return 1e-300
        f = u * _spu; i = int(f); d = f - i
        return _rk[i] * (1.0 - d) + _rk[i + 1] * d

    def exp_band(N_b, lo_b, hi_b, B_sm, steps=100):
        if N_b <= lo_b or hi_b > B_sm + 1e-9: return 0.0
        dn = rho(N_b / B_sm)
        if dn <= 1e-290: return 0.0
        dt = (hi_b - lo_b) / steps
        return sum((1.0 / (lo_b + (i + 0.5) * dt)) * (rho(max(0.0, N_b - (lo_b + (i + 0.5) * dt)) / B_sm) / dn) * dt for i in range(steps))

    # (Complete two-sided multi-piece ECM schedules imported directly from stnfs_checks.py!)

    def build_ret_and_surv_side(L_max, b_s, q_nx, cofs, k_min, n_min, delta_s4=30):
        """Exact retention and survivor tables enforcing deterministic sieve-hit floor K_min and min-norm guard N_min,
        including the t = Ni completely-smooth point mass rho(Ni/b_s) in survivor probability!"""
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
        p_max_pointwise = rb[n_min] + sum(rho(t / float(b_s)) * eg for t in range(k_min, 950))
        out = {c: ([0.0] * (L_max + 1), [0.0] * (L_max + 1)) for c in cofs}
        for Ni in range(n_min, L_max + 1):
            p_conv = [0.0] * (Ni + 1); acc = 0.0
            for t in range(1, Ni):
                acc += rb[t] * ft_l[Ni - t]; p_conv[t] = acc
            pa = rb[Ni] + acc + ft[Ni]
            for c in cofs:
                ks_surv = max(k_min, Ni - c)
                ks_ret = ks_surv + delta_s4
                if ks_ret >= Ni:
                    pk = rb[Ni]
                else:
                    s_hi = acc - (p_conv[ks_ret - 1] if ks_ret > 1 else 0.0)
                    pk = rb[Ni] + s_hi + (ft[Ni] if ks_ret == 0 else 0.0)
                out[c][0][Ni] = pk / pa if pa > 1e-300 else 0.0
                ps_val = rb[Ni] + (max(0.0, pref_s[Ni] - pref_s[ks_surv]) if ks_surv < Ni else 0.0)
                assert ps_val <= p_max_pointwise + 1e-12
                out[c][1][Ni] = min(1.0, ps_val)
        return out, p_max_pointwise

    # Deterministic CADO-NFS-style descent_hint cof_cap(q) schedules + deterministic per-brick sieve-hit floors K_min
    # & min-norm guards (N_min_f=360, N_min_g=300) at B_s = 2^51 (Delta_s4 = 30b slack!):
    L1_COFS = (420, 450, 480, 510); L2_COFS = (250, 275, 295, 315); L3_COFS = (200, 215)
    KMIN_L1 = (175, 140); KMIN_L2 = (275, 215); KMIN_L3 = (350, 290); NMIN_FG = (360, 300)
    l1_cof_hint = lambda lq: 420 if lq <= 96.0 else (450 if lq <= 106.0 else (480 if lq <= 115.0 else 510))
    l2_cof_hint = lambda lq: 250 if lq <= 69.0 else (275 if lq <= 76.0 else (295 if lq <= 82.0 else 315))
    l3_cof_hint = lambda lq: 200 if lq <= 58.0 else 215
    l1_f_tab, pmax_l1_f = build_ret_and_surv_side(700, 51, 88, L1_COFS, KMIN_L1[0], NMIN_FG[0], 30)
    l1_g_tab, pmax_l1_g = build_ret_and_surv_side(700, 51, 88, L1_COFS, KMIN_L1[1], NMIN_FG[1], 30)
    l2_f_tab, pmax_l2_f = build_ret_and_surv_side(700, 51, 63, L2_COFS, KMIN_L2[0], NMIN_FG[0], 30)
    l2_g_tab, pmax_l2_g = build_ret_and_surv_side(700, 51, 63, L2_COFS, KMIN_L2[1], NMIN_FG[1], 30)
    l3_f_tab, pmax_l3_f = build_ret_and_surv_side(700, 51, 52, L3_COFS, KMIN_L3[0], NMIN_FG[0], 30)
    l3_g_tab, pmax_l3_g = build_ret_and_surv_side(700, 51, 52, L3_COFS, KMIN_L3[1], NMIN_FG[1], 30)
    COMPLETE_2S = {k: complete_two_sided_ecm_budget(rho, *spec) for k, spec in STAGE4_COMPLETE_2SIDE_SPECS.items()}
    SURV_CAP_RATE = {"L1_124b_to_88b": 2.0 * pmax_l1_f * pmax_l1_g, "L2_88b_to_63b": 2.0 * pmax_l2_f * pmax_l2_g, "L3_63b_to_52b": 0.25 * pmax_l3_f * pmax_l3_g}
    PER_SURV_ECM_MAX = {k: COMPLETE_2S[k]["total_two_sided_ir"] for k in ("L1_124b_to_88b", "L2_88b_to_63b", "L3_63b_to_52b")}
    AMORT_ECM_CAP = {
        "L0_175b_to_124b": COMPLETE_2S["L0_175b_to_124b"]["total_two_sided_ir"],
        "L1_124b_to_88b": SURV_CAP_RATE["L1_124b_to_88b"] * PER_SURV_ECM_MAX["L1_124b_to_88b"],
        "L2_88b_to_63b": SURV_CAP_RATE["L2_88b_to_63b"] * PER_SURV_ECM_MAX["L2_88b_to_63b"],
        "L3_63b_to_52b": SURV_CAP_RATE["L3_63b_to_52b"] * PER_SURV_ECM_MAX["L3_63b_to_52b"],
    }
    sieve_tabs = {
        "L1_124b_to_88b": (l1_cof_hint, l1_f_tab, l1_g_tab, {c: complete_two_sided_ecm_budget(rho, c, c, [(32, 16, 52), (58, 32, 30), (88, 58, 20)], [(32, 16, 52), (58, 32, 30), (88, 58, 20)], True)["total_two_sided_ir"] for c in L1_COFS}),
        "L2_88b_to_63b": (l2_cof_hint, l2_f_tab, l2_g_tab, {c: complete_two_sided_ecm_budget(rho, c, c, [(32, 16, 36), (51, 32, 22), (63, 51, 15)], [(32, 16, 36), (51, 32, 22), (63, 51, 15)], True)["total_two_sided_ir"] for c in L2_COFS}),
        "L3_63b_to_52b": (l3_cof_hint, l3_f_tab, l3_g_tab, {c: complete_two_sided_ecm_budget(rho, c, c, [(32, 16, 30), (51, 32, 18), (52, 51, 12)], [(32, 16, 30), (51, 32, 18), (52, 51, 12)], True)["total_two_sided_ir"] for c in L3_COFS}),
    }
    ecm_norm_caps = {"L0_175b_to_124b": (960.0, 640.0)}

    rng = random.Random(seed ^ 0x5808)
    _sv = [True] * 1000
    for _i in range(2, 32):
        if _sv[_i]:
            for _j in range(_i * _i, 1000, _i): _sv[_j] = False
    _ps = [p for p in range(53, 1000) if _sv[p]]
    _sp_list = []; _acc = 1
    for _p in _ps:
        if _acc * _p > (1 << 250): _sp_list.append(_acc); _acc = _p
        else: _acc *= _p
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
            if dc == 1: roots.append((-cur[0] * pow(cur[1], -1, q)) % q); continue
            if dc == 2:
                inv = pow(cur[2], -1, q)
                roots.extend(_quad_roots([(cur[0] * inv) % q, (cur[1] * inv) % q, 1], q)); continue
            while True:
                a = rng.randrange(q)
                if dc == 3:
                    inv = pow(cur[3], -1, q) if cur[3] != 1 else 1
                    pw = _ppow_deg3([a, 1, 0], (q - 1) >> 1, (cur[0]*inv)%q, (cur[1]*inv)%q, (cur[2]*inv)%q, q)
                elif dc == 4:
                    inv = pow(cur[4], -1, q) if cur[4] != 1 else 1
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
            assert xp == _ppow_deg3([0, 1, 0], q, m0, m1, m2, q); pow_xchk[0] = True
        xp[1] = (xp[1] - 1) % q
        while len(xp) > 1 and xp[-1] == 0: xp.pop()
        return [m0, m1, m2, 1] if xp == [0] else pgcd_q(xp, [m0, m1, m2, 1], q)

    def _fq_gcd_sq_roots(wv, q):
        m3 = (8 + 5 * wv) % q; m2 = (30 + 6 * wv) % q; m1 = (-4 - 7 * wv) % q; m0 = (-5 - 2 * wv) % q
        tp = _tpow_fq((q - 1) >> 1, m0, m1, m2, m3, q)
        if not pow_xchk[1]:
            assert tp == _ppow_deg4([0, 1, 0, 0], (q - 1) >> 1, m0, m1, m2, m3, q); pow_xchk[1] = True
        tp[0] = (tp[0] - 1) % q
        while len(tp) > 1 and tp[-1] == 0: tp.pop()
        Q = [m0, m1, m2, m3, 1]
        return Q if tp == [0] else pgcd_q(tp, Q, q)

    def _sample_child_ideals_weighted(lo_b, hi_b, mixture, n_ideals):
        cdf = []; acc = 0.0
        for p, side, Np, Qp in mixture:
            acc += p
            r_max = max(rho(max(0.0, Np - lo_b) / float(Qp)), rho(max(0.0, Np - hi_b) / float(Qp)))
            cdf.append((acc, side, Np, Qp, r_max))
        out = []
        for _ in range(n_ideals):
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
                if _gcd(cand, 3234846615) != 1 or _gcd(cand, 95041567) != 1: continue
                _div = False
                for _sp in SMALL_PS:
                    if _gcd(cand, _sp) != 1: _div = True; break
                if _div: continue
                if pow(2, cand - 1, cand) != 1: continue
                r2 = pow(cand - 2, (cand + 1) >> 2, cand) if (cand & 3) == 3 else _sqrt_mod(cand - 2, cand)
                if r2 is None or (r2 * r2) % cand != cand - 2: continue
                wv = (-2 + (r2 if rng.getrandbits(1) else -r2)) % cand
                if side == "g":
                    cg = ((U_PARAM + 1) * wv + 2) % cand
                    if cg == 0 or pow((-cg) % cand, (cand - 1) >> 1, cand) != 1: continue
                    gy = _hw_gcd_roots(wv, cand); dy = len(gy) - 1
                    if dy == 0 or rng.randrange(3) >= dy: continue
                    if not is_probable_prime(cand): continue
                    ry = rng.choice(_split_all_roots(gy, cand))
                    rx0 = _sqrt_mod((-pow(cg, -1, cand)) % cand, cand)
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

    # Precompute exact integer multiplication matrix of e1 in LLL basis for live round-trip assert on Stage-4 Burnside!
    M_e1_raw = [[oh_mul_mod(e1_oh, [1 if k == j else 0 for k in range(6)], mult_oh, 0)[m] for m in range(6)] for j in range(6)]
    U_inv_int = [[int(round(x)) for x in row] for row in U_inv]
    assert all(sum(U_lll[i][k] * U_inv_int[k][j] for k in range(6)) == (1 if i == j else 0) for i in range(6) for j in range(6))
    # In LLL basis: row_lll -> row_raw = row_lll * U_lll -> mul by e1 -> * U_inv_int
    M_e1_lll = [[sum(U_lll[i][p] * M_e1_raw[p][q_] * U_inv_int[q_][j] for p in range(6) for q_ in range(6)) for j in range(6)] for i in range(6)]
    burnside_rt_checked = [0]

    def _eval_ideal_eb(lname, side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_vec=160, U_cap=120.0, alpha_vec=0.01, dp_ball=None, dp_cdf=None, dp_bl=None):
        i3q = pow(3, -1, q)
        em_raw = [pow(ry, k, q) for k in range(5)] + [((pow(ry, 5, q) + pow(ry, 3, q) + pow(ry, 2, q) - ry) * i3q) % q]
        em = [sum(U_lll[i][k] * em_raw[k] for k in range(6)) % q for i in range(6)]
        cv = em + [(-rx * e) % q for e in em]; ic0 = pow(cv[0], -1, q)
        qh = q >> 1
        L12c = [[q] + [0] * 11]
        for i in range(1, 12):
            c0_m = (-cv[i] * ic0) % q
            if c0_m > qh: c0_m -= q
            L12c.append([c0_m] + [1 if j == i else 0 for j in range(1, 12)])
        m0 = M6_int[0]
        L12e = [[q * m0[c] for c in range(6)] + [0] * 6]
        for i in range(1, 12):
            c0 = L12c[i][0]
            if i < 6: mi = M6_int[i]; L12e.append([c0 * m0[c] + mi[c] for c in range(6)] + [0] * 6)
            else: mi = M6_int[i - 6]; L12e.append([c0 * m0[c] for c in range(6)] + list(mi))
        B12e, B12c, bn = _lll_multipass_exact_12d(L12e, L12c, delta_f=(0.74 if s_info is None else 0.88))
        assert all(sum(row[m] * cv[m] for m in range(12)) % q == 0 for row in B12c)
        det12 = (q * det_Oh * det_Oh)**(1.0 / 12.0); gh12 = GH12_C * det12
        norms_b = [_sqrt(sum(x * x for x in r)) / S for r in B12e]
        gs_n = [_sqrt(max(v, 1e-30)) / S for v in bn]
        geom_r = math.exp(sum(math.log(max(v, 1e-30)) for v in norms_b) / 12.0) / gh12
        maxgs_r = max(gs_n) / gh12

        # Exact float Minkowski embedding basis B12_f (12x12), its inverse A_inv, and Gershgorin spectral-norm^2 UB!
        B12_f = []
        Ba_r = [[0.0]*12 for _ in range(3)]; Ba_i = [[0.0]*12 for _ in range(3)]
        Bb_r = [[0.0]*12 for _ in range(3)]; Bb_i = [[0.0]*12 for _ in range(3)]
        for i in range(12):
            row = B12c[i]
            er = [sum(row[j] * M_lll[j][m] for j in range(6)) for m in range(6)] + [sum(row[6 + j] * M_lll[j][m] for j in range(6)) for m in range(6)]
            B12_f.append(er)
            Ba_r[0][i], Ba_i[0][i], Ba_r[1][i], Ba_i[1][i], Ba_r[2][i], Ba_i[2][i] = er[0], er[1], er[2], er[3], er[4], er[5]
            Bb_r[0][i], Bb_i[0][i], Bb_r[1][i], Bb_i[1][i], Bb_r[2][i], Bb_i[2][i] = er[6], er[7], er[8], er[9], er[10], er[11]
        A_inv = _mat_inv_float(B12_f)
        A_t = tuple(tuple(A_inv[m][j] for m in range(12)) for j in range(12))
        # Verify B12_f * A_inv == I_12 (max err < 1e-9) and compute numerical spectral-norm^2 UB on ||B12_f||_2^2!
        inv_err = 0.0
        for i in range(12):
            bi = B12_f[i]
            for j in range(12):
                aj = A_t[j]
                d_ij = abs(bi[0]*aj[0]+bi[1]*aj[1]+bi[2]*aj[2]+bi[3]*aj[3]+bi[4]*aj[4]+bi[5]*aj[5]+bi[6]*aj[6]+bi[7]*aj[7]+bi[8]*aj[8]+bi[9]*aj[9]+bi[10]*aj[10]+bi[11]*aj[11] - (1.0 if i == j else 0.0))
                if d_ij > inv_err: inv_err = d_ij
        assert inv_err < 1e-9
        # Unconditional UB on ||B12_f||_2^2 = lambda_max(G) via min(||G||_inf, ||G^2||_inf^(1/2), ||G^4||_inf^(1/4), ||B||_F^2)!
        G12 = [[0.0] * 12 for _ in range(12)]
        gersh_ub = 0.0
        for i in range(12):
            bi = B12_f[i]; rs = 0.0
            for j in range(12):
                bj = B12_f[j]
                gij = (bi[0]*bj[0]+bi[1]*bj[1]+bi[2]*bj[2]+bi[3]*bj[3]+bi[4]*bj[4]+bi[5]*bj[5]
                       +bi[6]*bj[6]+bi[7]*bj[7]+bi[8]*bj[8]+bi[9]*bj[9]+bi[10]*bj[10]+bi[11]*bj[11])
                G12[i][j] = gij; rs += abs(gij)
            if rs > gersh_ub: gersh_ub = rs
        G2 = [[0.0] * 12 for _ in range(12)]
        gersh2_ub = 0.0
        for i in range(12):
            gi = G12[i]; rs2 = 0.0
            for j in range(12):
                gj = G12[j]
                g2ij = (gi[0]*gj[0]+gi[1]*gj[1]+gi[2]*gj[2]+gi[3]*gj[3]+gi[4]*gj[4]+gi[5]*gj[5]
                        +gi[6]*gj[6]+gi[7]*gj[7]+gi[8]*gj[8]+gi[9]*gj[9]+gi[10]*gj[10]+gi[11]*gj[11])
                G2[i][j] = g2ij; rs2 += abs(g2ij)
            if rs2 > gersh2_ub: gersh2_ub = rs2
        gersh4_ub = 0.0
        for i in range(12):
            g2i = G2[i]; rs4 = 0.0
            for j in range(12):
                g2j = G2[j]
                rs4 += abs(g2i[0]*g2j[0]+g2i[1]*g2j[1]+g2i[2]*g2j[2]+g2i[3]*g2j[3]+g2i[4]*g2j[4]+g2i[5]*g2j[5]
                           +g2i[6]*g2j[6]+g2i[7]*g2j[7]+g2i[8]*g2j[8]+g2i[9]*g2j[9]+g2i[10]*g2j[10]+g2i[11]*g2j[11])
            if rs4 > gersh4_ub: gersh4_ub = rs4
        frob2 = sum(G12[i][i] for i in range(12))
        spec2_ub = min(gersh_ub, _sqrt(gersh2_ub), _sqrt(_sqrt(gersh4_ub)), frob2)

        lq = _log2(q); inv_qnx = 1.0 / float(q_next)
        if s_info is not None:
            cof_fn, f_tabs, g_tabs, ecm_map = s_info
            cof_q = cof_fn(lq)
            rf_tab, sf_tab = f_tabs[cof_q]; rg_tab, sg_tab = g_tabs[cof_q]
            ecm_per_surv = ecm_map[cof_q]
            byte_ret = 0.90; rt_len = len(rf_tab) - 1; norm_cap = None
        else:
            rf_tab = sf_tab = rg_tab = sg_tab = None; ecm_per_surv = 0.0; byte_ret = 1.0; rt_len = 0
            norm_cap = ecm_norm_caps[lname]

        R_plus = Rc + _sqrt(3.0); Rc2 = Rc * Rc; Rc2_tol = (Rc + 1e-4)**2
        E_max2 = spec2_ub * Rc2
        cell_cap_l01 = AMORT_ECM_CAP[lname] if rf_tab is None else 0.0
        # Per-vector base multiplier BEFORE exact per-vector Stage-4 Burnside 1/M_U^q(c_j):
        #   0.50 (half-space c <-> -c) * 0.65 (< 0.6808 <= 1/zeta_{K_h}(2)) * 0.95 (< two_sided_retention_lb >= 0.97 from complete_two_sided_ecm_budget) * byte_ret
        M_base = B_cnt * 0.50 * 0.65 * 0.95 * byte_ret

        ys_cap = []; sum_y = sum_raw_p = sum_ret_p = sum_ecm_cell = sum_surv_rate = sum_inv_mu = sum_mu = 0.0
        n_v = n_deg = n_valid_mu = 0
        # Accumulate exact acceptance-weighted norm bins (4-bit resolution!) for next-level child distribution!
        acc_f_bins = {}; acc_g_bins = {}; sum_w_acc = sum_lf_w = sum_lg_w = sum_lf_u = sum_lg_u = 0.0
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
                    prev_dp = dp_ball[dim - 1]; v0 = prev_dp[rem_s]
                    if u_d >= v0:
                        u_d -= v0; x = 1
                        while True:
                            vx = prev_dp[rem_s - x * x] << 1
                            if u_d < vx:
                                cv_l[dim - 1] = x if _gb(1) else -x; rem_s -= x * x; break
                            u_d -= vx; x += 1
                c0, c1, c2v, c3, c4v, c5, c6v, c7, c8, c9, c10, c11 = cv_l
            else:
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
            if n_v < 2:
                ci = (c0, c1, c2v, c3, c4v, c5, c6v, c7, c8, c9, c10, c11)
                v_c = [sum(ci[i] * B12c[i][m] for i in range(12)) for m in range(12)]
                av_q = sum(v_c[m] * em[m] for m in range(6)) % q
                bv_q = sum(v_c[6 + m] * em[m] for m in range(6)) % q
                assert (av_q - bv_q * rx) % q == 0
                if burnside_rt_checked[0] < 4:
                    # Live exact integer round-trip verifying c' = round(iota(e1*a, e1*b) * A_inv) satisfies c' * B12c == (e1*a, e1*b)!
                    e1a = [sum(v_c[p] * M_e1_lll[p][j] for p in range(6)) for j in range(6)]
                    e1b = [sum(v_c[6 + p] * M_e1_lll[p][j] for p in range(6)) for j in range(6)]
                    vf_e1 = [sum(e1a[j] * M_lll[j][m] for j in range(6)) for m in range(6)] + [sum(e1b[j] * M_lll[j][m] for j in range(6)) for m in range(6)]
                    c_p = [int(round(sum(vf_e1[m] * A_inv[m][j] for m in range(12)))) for j in range(12)]
                    vc_p = [sum(c_p[i] * B12c[i][m] for i in range(12)) for m in range(12)]
                    assert vc_p == e1a + e1b
                    burnside_rt_checked[0] += 1

            # Exact Minkowski embedding vf = (a0r,a0i,a1r,a1i,a2r,a2i, b0r,b0i,b1r,b1i,b2r,b2i)
            v0 = c0*Ba_r0[0]+c1*Ba_r0[1]+c2v*Ba_r0[2]+c3*Ba_r0[3]+c4v*Ba_r0[4]+c5*Ba_r0[5]+c6v*Ba_r0[6]+c7*Ba_r0[7]+c8*Ba_r0[8]+c9*Ba_r0[9]+c10*Ba_r0[10]+c11*Ba_r0[11]
            v1 = c0*Ba_i0[0]+c1*Ba_i0[1]+c2v*Ba_i0[2]+c3*Ba_i0[3]+c4v*Ba_i0[4]+c5*Ba_i0[5]+c6v*Ba_i0[6]+c7*Ba_i0[7]+c8*Ba_i0[8]+c9*Ba_i0[9]+c10*Ba_i0[10]+c11*Ba_i0[11]
            v6 = c0*Bb_r0[0]+c1*Bb_r0[1]+c2v*Bb_r0[2]+c3*Bb_r0[3]+c4v*Bb_r0[4]+c5*Bb_r0[5]+c6v*Bb_r0[6]+c7*Bb_r0[7]+c8*Bb_r0[8]+c9*Bb_r0[9]+c10*Bb_r0[10]+c11*Bb_r0[11]
            v7 = c0*Bb_i0[0]+c1*Bb_i0[1]+c2v*Bb_i0[2]+c3*Bb_i0[3]+c4v*Bb_i0[4]+c5*Bb_i0[5]+c6v*Bb_i0[6]+c7*Bb_i0[7]+c8*Bb_i0[8]+c9*Bb_i0[9]+c10*Bb_i0[10]+c11*Bb_i0[11]
            ak = complex(v0, v1); bk = complex(v6, v7); a2 = ak*ak; b2 = bk*bk; a4 = a2*a2; b4 = b2*b2
            af0 = abs(a4*a4 + c6_k[0]*a4*a2*b2 + c4_k[0]*a4*b4 + c2_k[0]*a2*b4*b2 + c0_k[0]*b4*b4); ag0 = abs(cg_k[0]*a2 + b2)
            if af0 < 1e-12 or ag0 < 1e-12: ys_cap.append(0.0); n_deg += 1; n_v += 1; continue

            v2 = c0*Ba_r1[0]+c1*Ba_r1[1]+c2v*Ba_r1[2]+c3*Ba_r1[3]+c4v*Ba_r1[4]+c5*Ba_r1[5]+c6v*Ba_r1[6]+c7*Ba_r1[7]+c8*Ba_r1[8]+c9*Ba_r1[9]+c10*Ba_r1[10]+c11*Ba_r1[11]
            v3 = c0*Ba_i1[0]+c1*Ba_i1[1]+c2v*Ba_i1[2]+c3*Ba_i1[3]+c4v*Ba_i1[4]+c5*Ba_i1[5]+c6v*Ba_i1[6]+c7*Ba_i1[7]+c8*Ba_i1[8]+c9*Ba_i1[9]+c10*Ba_i1[10]+c11*Ba_i1[11]
            v8 = c0*Bb_r1[0]+c1*Bb_r1[1]+c2v*Bb_r1[2]+c3*Bb_r1[3]+c4v*Bb_r1[4]+c5*Bb_r1[5]+c6v*Bb_r1[6]+c7*Bb_r1[7]+c8*Bb_r1[8]+c9*Bb_r1[9]+c10*Bb_r1[10]+c11*Bb_r1[11]
            v9 = c0*Bb_i1[0]+c1*Bb_i1[1]+c2v*Bb_i1[2]+c3*Bb_i1[3]+c4v*Bb_i1[4]+c5*Bb_i1[5]+c6v*Bb_i1[6]+c7*Bb_i1[7]+c8*Bb_i1[8]+c9*Bb_i1[9]+c10*Bb_i1[10]+c11*Bb_i1[11]
            ak = complex(v2, v3); bk = complex(v8, v9); a2 = ak*ak; b2 = bk*bk; a4 = a2*a2; b4 = b2*b2
            af1 = abs(a4*a4 + c6_k[1]*a4*a2*b2 + c4_k[1]*a4*b4 + c2_k[1]*a2*b4*b2 + c0_k[1]*b4*b4); ag1 = abs(cg_k[1]*a2 + b2)
            if af1 < 1e-12 or ag1 < 1e-12: ys_cap.append(0.0); n_deg += 1; n_v += 1; continue

            v4 = c0*Ba_r2[0]+c1*Ba_r2[1]+c2v*Ba_r2[2]+c3*Ba_r2[3]+c4v*Ba_r2[4]+c5*Ba_r2[5]+c6v*Ba_r2[6]+c7*Ba_r2[7]+c8*Ba_r2[8]+c9*Ba_r2[9]+c10*Ba_r2[10]+c11*Ba_r2[11]
            v5 = c0*Ba_i2[0]+c1*Ba_i2[1]+c2v*Ba_i2[2]+c3*Ba_i2[3]+c4v*Ba_i2[4]+c5*Ba_i2[5]+c6v*Ba_i2[6]+c7*Ba_i2[7]+c8*Ba_i2[8]+c9*Ba_i2[9]+c10*Ba_i2[10]+c11*Ba_i2[11]
            v10 = c0*Bb_r2[0]+c1*Bb_r2[1]+c2v*Bb_r2[2]+c3*Bb_r2[3]+c4v*Bb_r2[4]+c5*Bb_r2[5]+c6v*Bb_r2[6]+c7*Bb_r2[7]+c8*Bb_r2[8]+c9*Bb_r2[9]+c10*Bb_r2[10]+c11*Bb_r2[11]
            v11 = c0*Bb_i2[0]+c1*Bb_i2[1]+c2v*Bb_i2[2]+c3*Bb_i2[3]+c4v*Bb_i2[4]+c5*Bb_i2[5]+c6v*Bb_i2[6]+c7*Bb_i2[7]+c8*Bb_i2[8]+c9*Bb_i2[9]+c10*Bb_i2[10]+c11*Bb_i2[11]
            ak = complex(v4, v5); bk = complex(v10, v11); a2 = ak*ak; b2 = bk*bk; a4 = a2*a2; b4 = b2*b2
            af2 = abs(a4*a4 + c6_k[2]*a4*a2*b2 + c4_k[2]*a4*b4 + c2_k[2]*a2*b4*b2 + c0_k[2]*b4*b4); ag2 = abs(cg_k[2]*a2 + b2)
            if af2 < 1e-12 or ag2 < 1e-12: ys_cap.append(0.0); n_deg += 1; n_v += 1; continue

            # Numerical per-vector Stage-4 Burnside (conservative Rc+1e-4 tol) orbit multiplicity M_U^q(c_j) inside THIS special-q ball B_Z(Rc)!
            E0 = v0*v0 + v1*v1 + v6*v6 + v7*v7
            E1 = v2*v2 + v3*v3 + v8*v8 + v9*v9
            E2 = v4*v4 + v5*v5 + v10*v10 + v11*v11
            mnE = E0 if E0 < E1 else E1
            if E2 < mnE: mnE = E2
            if mnE <= 1e-18: ys_cap.append(0.0); n_deg += 1; n_v += 1; continue
            rad_need = 0.5 * _log(E_max2 / mnE)
            if rad_need > SHELL_RAD:
                # Hyper-skewed outlier exceeding exhaustive shell radius -> conservatively score Y_j = 0.0!
                ys_cap.append(0.0); n_deg += 1; n_v += 1; continue
            mu_q = 1  # identity unit eps=1 always maps c -> c in B_Z(Rc)
            for mpos, m20, m21, m22, u_rot in UNIT_SHELL:
                if mpos > rad_need: break
                if m20*E0 + m21*E1 + m22*E2 > E_max2: continue
                r0u, i0u, r1u, i1u, r2u, i2u = u_rot
                w0u = r0u*v0 - i0u*v1; w1u = r0u*v1 + i0u*v0
                w2u = r1u*v2 - i1u*v3; w3u = r1u*v3 + i1u*v2
                w4u = r2u*v4 - i2u*v5; w5u = r2u*v5 + i2u*v4
                w6u = r0u*v6 - i0u*v7; w7u = r0u*v7 + i0u*v6
                w8u = r1u*v8 - i1u*v9; w9u = r1u*v9 + i1u*v8
                w10u = r2u*v10 - i2u*v11; w11u = r2u*v11 + i2u*v10
                cn2 = 0.0
                for aj in A_t:
                    cj = w0u*aj[0]+w1u*aj[1]+w2u*aj[2]+w3u*aj[3]+w4u*aj[4]+w5u*aj[5]+w6u*aj[6]+w7u*aj[7]+w8u*aj[8]+w9u*aj[9]+w10u*aj[10]+w11u*aj[11]
                    cn2 += cj * cj
                    if cn2 > Rc2_tol: break
                if cn2 <= Rc2_tol: mu_q += 1
            assert mu_q >= 1
            inv_mu = 1.0 / float(mu_q)
            sum_inv_mu += inv_mu; sum_mu += mu_q; n_valid_mu += 1

            nf_b = 2.0 * (_log2(af0) + _log2(af1) + _log2(af2))
            ng_b = 2.0 * (_log2(ag0) + _log2(ag1) + _log2(ag2))
            lf = max(1.0, nf_b - (lq if side == "f" else 0.0))
            lg = max(1.0, ng_b - (lq if side == "g" else 0.0))
            sum_lf_u += lf; sum_lg_u += lg
            p_raw = rho(lf * inv_qnx) * rho(lg * inv_qnx)
            if rf_tab is not None:
                ilf = min(rt_len, int(round(lf))); ilg = min(rt_len, int(round(lg)))
                p_ret = p_raw * rf_tab[ilf] * rg_tab[ilg]  # automatically 0 if lf < 360 or lg < 300!
                sr_v = sf_tab[ilf] * sg_tab[ilg]
                sum_surv_rate += sr_v
                sum_ecm_cell += sr_v * ecm_per_surv
            else:
                cap_f, cap_g = norm_cap
                if lf > cap_f or lg > cap_g:
                    p_ret = 0.0; ec_v = 0.0  # TWO-SIDED deterministic norm cap enforced -> skipped cell!
                else:
                    p_ret = p_raw
                    ec_v = cell_cap_l01  # full complete two-sided multi-piece ECM schedule ceiling charged!
                sum_ecm_cell += ec_v
            sum_raw_p += p_raw; sum_ret_p += p_ret
            w_acc = p_ret * inv_mu
            if w_acc > 0.0:
                sum_w_acc += w_acc; sum_lf_w += w_acc * lf; sum_lg_w += w_acc * lg
                bf = int(lf // 8.0) * 8 + 4; bg = int(lg // 8.0) * 8 + 4
                acc_f_bins[bf] = acc_f_bins.get(bf, 0.0) + w_acc
                acc_g_bins[bg] = acc_g_bins.get(bg, 0.0) + w_acc
            yv = M_base * w_acc
            sum_y += yv; ys_cap.append(U_cap if yv > U_cap else yv); n_v += 1

        mean_raw = sum_y / float(N_vec)
        mean_cap = sum(ys_cap) / float(N_vec)
        var_cap = sum((y - mean_cap)**2 for y in ys_cap) / float(N_vec - 1)
        log_term = math.log(2.0 / alpha_vec)
        eb_rad = _sqrt(2.0 * var_cap * log_term / float(N_vec)) + (7.0 * U_cap * log_term) / (3.0 * float(N_vec - 1))
        lam_lo_eb = max(0.0, mean_cap - eb_rad)
        n_nz = max(1, N_vec - n_deg)
        mean_inv_mu = sum_inv_mu / max(1, n_valid_mu)
        lf_w_mean = sum_lf_w / sum_w_acc if sum_w_acc > 0.0 else sum_lf_u / n_nz
        lg_w_mean = sum_lg_w / sum_w_acc if sum_w_acc > 0.0 else sum_lg_u / n_nz
        return (geom_r, maxgs_r, mean_raw, lam_lo_eb, sum_ret_p / max(sum_raw_p, 1e-300),
                sum_ecm_cell / float(N_vec), sum_surv_rate / float(N_vec), mean_inv_mu, acc_f_bins, acc_g_bins,
                lf_w_mean, lg_w_mean, sum_lf_u / n_nz, sum_lg_u / n_nz)

    # Top-down PER-IDEAL EQUAL-WEIGHT normalized calibration across L0..L3 (Bonferroni 95% FWER: alpha_CP = 0.0125/level!):
    N_STAT, N_VEC, K_ALT, U_CAP, ALPHA_VEC, ALPHA_CP, LAM0 = 96, 64, 12, 110.0, 0.01, 0.0125, 25.0
    P_POIS_DET_LAM0 = _pois_lt(LAM0, K_ALT)  # exact deterministic upper bound for ALL lam >= 25.0 (= 0.001416)
    bands = [(175, 124), (124, 88), (88, 63), (63, 52)]
    c_boot_mix = [exp_band(1715.0, lo, hi, 175.0) for hi, lo in bands]
    lvl_nodes_mix = list(c_boot_mix)
    # Per-ideal normalized empirical parent norm distributions (each ideal normalized to 1.0 BEFORE averaging 1/N_STAT!):
    parent_eq_hists = {}  # src -> (dict_f_bins, dict_g_bins), each ideal weighted equally 1/N_STAT!
    parent_wq_hists = {}  # src -> worst-quartile (top 25% largest conditional-norm parent ideals) diagnostic!
    level_cfgs = [
        ("L0_175b_to_124b", 124, 175, 124, 32.5),
        ("L1_124b_to_88b",   88, 124,  88, 48.2),
        ("L2_88b_to_63b",    63,  88,  63, 65.1),
        ("L3_63b_to_52b",    52,  63,  52, 76.70),
    ]
    out_levels = {}
    eq_c_mat = [[0.0] * 4 for _ in range(4)]
    wq_c_mat = [[0.0] * 4 for _ in range(4)]
    for idx, (lname, lo_b, hi_b, q_next, log2_Mq) in enumerate(level_cfgs):
        if idx == 0:
            mixture = [(1.0, "g", 1715.0, 175.0)]
        else:
            comps = [(c_boot_mix[idx], "g", 1715.0, 175.0)]
            for src in range(idx):
                _, q_src = bands[src]
                hf_b, hg_b = parent_eq_hists[src]
                hf_q, hg_q = parent_wq_hists[src]
                # Integrate exp_band DIRECTLY over per-ideal-normalized equal-weight parent distributions!
                cf_tot = sum(w_b * exp_band(float(L_b), lo_b, hi_b, q_src) for L_b, w_b in hf_b.items())
                cg_tot = sum(w_b * exp_band(float(L_b), lo_b, hi_b, q_src) for L_b, w_b in hg_b.items())
                eq_c_mat[src][idx] = cf_tot + cg_tot
                wq_c_mat[src][idx] = (
                    sum(w_b * exp_band(float(L_b), lo_b, hi_b, q_src) for L_b, w_b in hf_q.items())
                    + sum(w_b * exp_band(float(L_b), lo_b, hi_b, q_src) for L_b, w_b in hg_q.items())
                )
                lvl_nodes_mix[idx] += lvl_nodes_mix[src] * (cf_tot + cg_tot)
                for L_b, w_b in hf_b.items():
                    cw = lvl_nodes_mix[src] * w_b * exp_band(float(L_b), lo_b, hi_b, q_src)
                    if cw > 0.0: comps.append((cw, "f", float(L_b), q_src))
                for L_b, w_b in hg_b.items():
                    cw = lvl_nodes_mix[src] * w_b * exp_band(float(L_b), lo_b, hi_b, q_src)
                    if cw > 0.0: comps.append((cw, "g", float(L_b), q_src))
            tot_w = sum(x[0] for x in comps)
            mixture = [(w / tot_w, s, np_, qp_) for w, s, np_, qp_ in comps if w > 0.0]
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

        # 2. Primary statistical i.i.d. child-ideal sample (N_STAT = 96, ZERO forced top-of-band injection!):
        stat_ideals = _sample_child_ideals_weighted(lo_b, hi_b, mixture, N_STAT)
        geoms, maxgs_l, raws, los_eb, jrets, ecm_cells, surv_rates, inv_mus = [], [], [], [], [], [], [], []
        side_los = {"f": [], "g": []}
        lvl_hf = {}; lvl_hg = {}; ideal_f_dists = []; ideal_g_dists = []
        w_lf_list = []; w_lg_list = []; u_lf_list = []; u_lg_list = []
        for side, q, ry, rx in stat_ideals:
            (gr, mgr, mr, lo_eb, jr, ec_c, sr_c, imu, afb, agb, mlf_w, mlg_w, mlf_u, mlg_u) = _eval_ideal_eb(
                lname, side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_VEC, U_CAP, ALPHA_VEC, dp_ball, dp_cdf, dp_bl
            )
            geoms.append(gr); maxgs_l.append(mgr); raws.append(mr); los_eb.append(lo_eb)
            jrets.append(jr); ecm_cells.append(ec_c); surv_rates.append(sr_c); inv_mus.append(imu); side_los[side].append(lo_eb)
            w_lf_list.append(mlf_w); w_lg_list.append(mlg_w); u_lf_list.append(mlf_u); u_lg_list.append(mlg_u)
            # PER-IDEAL NORMALIZATION FIRST (exact equal weight 1/N_STAT per encountered parent ideal — ZERO yield-weighting!):
            sf_i = sum(afb.values()); sg_i = sum(agb.values())
            assert sf_i > 0.0 and sg_i > 0.0
            f_di = {b_: w_ / sf_i for b_, w_ in afb.items()}
            g_di = {b_: w_ / sg_i for b_, w_ in agb.items()}
            assert abs(sum(f_di.values()) - 1.0) < 1e-9 and abs(sum(g_di.values()) - 1.0) < 1e-9
            ideal_f_dists.append((mlf_w, f_di)); ideal_g_dists.append((mlg_w, g_di))
            for b_, p_ in f_di.items(): lvl_hf[b_] = lvl_hf.get(b_, 0.0) + p_ / float(N_STAT)
            for b_, p_ in g_di.items(): lvl_hg[b_] = lvl_hg.get(b_, 0.0) + p_ / float(N_STAT)
        assert abs(len(side_los["f"]) / float(N_STAT) - wf_mix) < 0.22
        assert abs(sum(lvl_hf.values()) - 1.0) < 1e-8 and abs(sum(lvl_hg.values()) - 1.0) < 1e-8
        parent_eq_hists[idx] = (lvl_hf, lvl_hg)
        # Worst-quartile (top 25% largest-norm parent ideals) adaptive-selection envelope diagnostic:
        q25 = max(1, N_STAT // 4)
        wq_f = {}; wq_g = {}
        for _, f_di in sorted(ideal_f_dists, key=lambda x: x[0])[-q25:]:
            for b_, p_ in f_di.items(): wq_f[b_] = wq_f.get(b_, 0.0) + p_ / float(q25)
        for _, g_di in sorted(ideal_g_dists, key=lambda x: x[0])[-q25:]:
            for b_, p_ in g_di.items(): wq_g[b_] = wq_g.get(b_, 0.0) + p_ / float(q25)
        parent_wq_hists[idx] = (wq_f, wq_g)

        k_fail = sum(1 for x in los_eb if x < LAM0)
        p_cp_bonf = _clopper_pearson_upper(k_fail, N_STAT, ALPHA_CP)
        p_bad_ub = min(1.0, p_cp_bonf / (1.0 - ALPHA_VEC))
        p_node_shortfall_ub = p_bad_ub + (1.0 - p_bad_ub) * P_POIS_DET_LAM0
        assert k_fail <= 2 and p_bad_ub < 0.13 and max(geoms) < 1.75

        # 3. SEPARATE non-overlapping worst-case top-of-band diagnostic [hi_b-1, hi_b] (EXCLUDED from Clopper-Pearson!):
        top_norms_w = {"f": [], "g": []}; top_los = {"f": [], "g": []}
        if idx == 0:
            top_g = _sample_child_ideals_weighted(hi_b - 1, hi_b, [(1.0, "g", 1715.0, 175.0)], 4)
            for side, q, ry, rx in top_g:
                res_t = _eval_ideal_eb(lname, side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_VEC, U_CAP, ALPHA_VEC, dp_ball, dp_cdf, dp_bl)
                top_norms_w["g"].append((res_t[12], res_t[13])); top_los["g"].append(res_t[3])
            mf_g = sum(x[0] for x in top_norms_w["g"]) / len(top_norms_w["g"])
            mg_g = sum(x[1] for x in top_norms_w["g"]) / len(top_norms_w["g"])
            top_norms_out = {"g_sq": [round(mf_g, 2), round(mg_g, 2)]}
            top_diag = {"g_n": len(top_los["g"]), "g_min_eb99": round(min(top_los["g"]), 1), "g_below_lam0": sum(x < LAM0 for x in top_los["g"])}
        else:
            hf_prev, hg_prev = parent_eq_hists[idx - 1]
            nf_p_w = sum(b_ * w_ for b_, w_ in hf_prev.items())
            ng_p_w = sum(b_ * w_ for b_, w_ in hg_prev.items())
            top_f = _sample_child_ideals_weighted(hi_b - 1, hi_b, [(1.0, "f", nf_p_w, hi_b)], 4)
            top_g = _sample_child_ideals_weighted(hi_b - 1, hi_b, [(1.0, "g", ng_p_w, hi_b)], 4)
            for side, q, ry, rx in top_f + top_g:
                res_t = _eval_ideal_eb(lname, side, q, ry, rx, q_next, Rc, B_cnt, s_info, N_VEC, U_CAP, ALPHA_VEC, dp_ball, dp_cdf, dp_bl)
                top_norms_w[side].append((res_t[12], res_t[13])); top_los[side].append(res_t[3])
            mf_f = sum(x[0] for x in top_norms_w["f"]) / len(top_norms_w["f"])
            mg_f = sum(x[1] for x in top_norms_w["f"]) / len(top_norms_w["f"])
            mf_g = sum(x[0] for x in top_norms_w["g"]) / len(top_norms_w["g"])
            mg_g = sum(x[1] for x in top_norms_w["g"]) / len(top_norms_w["g"])
            top_norms_out = {"f_sq": [round(mf_f, 2), round(mg_f, 2)], "g_sq": [round(mf_g, 2), round(mg_g, 2)]}
            top_diag = {
                "f_n": len(top_los["f"]), "f_min_eb99": round(min(top_los["f"]), 1), "f_below_lam0": sum(x < LAM0 for x in top_los["f"]),
                "g_n": len(top_los["g"]), "g_min_eb99": round(min(top_los["g"]), 1), "g_below_lam0": sum(x < LAM0 for x in top_los["g"]),
            }

        Mq_work_lvl = max(2.0**log2_Mq, float(B_cnt))
        if s_info is not None:
            cap_rate_l = SURV_CAP_RATE[lname]
            s_cap_int = int(math.floor(cap_rate_l * Mq_work_lvl))
            surv_utils = sorted(sr / cap_rate_l for sr in surv_rates)
            assert surv_utils[-1] < 0.55, f"Modeled survivor utilization {surv_utils[-1]} too close to S_cap on {lname}"
            ecm_budget_diag = {
                "budget_mechanism": "hard_per_node_ecm_survivor_cap_S_cap_complete_two_sided_schedule",
                "hard_node_survivor_cap_S_cap": s_cap_int,
                "per_survivor_complete_two_sided_ecm_ir": round(PER_SURV_ECM_MAX[lname], 1),
                "two_sided_complete_retention_lb": COMPLETE_2S[lname]["two_sided_retention_lb"],
                "amortized_node_ecm_cap_ir_per_cell": round(AMORT_ECM_CAP[lname], 2),
                "amortized_node_ecm_cap_float": AMORT_ECM_CAP[lname],
                "modeled_E_S_q_over_S_cap_mean_p95_max": [
                    round(sum(surv_utils) / float(N_STAT), 4),
                    round(surv_utils[int(0.95 * N_STAT)], 4),
                    round(surv_utils[-1], 4),
                ],
                "modeled_expected_ecm_ir_per_cell_mean_max_diag": [round(sum(ecm_cells) / float(N_STAT), 2), round(max(ecm_cells), 2)],
            }
        else:
            cf_b, cg_b = ecm_norm_caps[lname]
            ecm_budget_diag = {
                "budget_mechanism": "deterministic_two_sided_per_cell_norm_cap_complete_schedule",
                "two_sided_norm_cap_f_g_bits": [int(cf_b), int(cg_b)],
                "per_cell_complete_two_sided_ecm_ir": round(AMORT_ECM_CAP[lname], 2),
                "two_sided_complete_retention_lb": COMPLETE_2S[lname]["two_sided_retention_lb"],
                "amortized_node_ecm_cap_float": AMORT_ECM_CAP[lname],
                "sampled_cell_ecm_ir_mean_max_diag": [round(sum(ecm_cells) / float(N_STAT), 2), round(max(ecm_cells), 2)],
            }

        raws_s = sorted(raws); los_s = sorted(los_eb); geoms_s = sorted(geoms); mgs_s = sorted(maxgs_l)
        inv_mu_s = sorted(inv_mus)
        out_levels[lname] = {
            "per_ideal_equal_weight_mixture_side_weights": {"f": round(wf_mix, 4), "g": round(wg_mix, 4)},
            "stat_iid_child_ideals": N_STAT,
            "observed_side_counts": {"f": len(side_los["f"]), "g": len(side_los["g"])},
            "exact_discrete_ball_card": B_cnt,
            "discrete_ball_over_cont_vol": round(B_cnt / (2.0**log2_Mq), 6),
            "exact_uniform_discrete_ball_vecs_per_lattice": N_VEC,
            "exact_unimodular_and_divisibility_verified": True,
            "stage4_numerical_burnside_inv_MU_min_p05_med_mean": [
                round(inv_mu_s[0], 4), round(inv_mu_s[int(0.05 * N_STAT)], 4),
                round(inv_mu_s[N_STAT // 2], 4), round(sum(inv_mus) / N_STAT, 4),
            ],
            "per_ideal_equal_weight_vs_unweighted_mean_norms": {
                "per_ideal_eq_weighted_f_g": [round(sum(w_lf_list) / N_STAT, 2), round(sum(w_lg_list) / N_STAT, 2)],
                "unweighted_f_g": [round(sum(u_lf_list) / N_STAT, 2), round(sum(u_lg_list) / N_STAT, 2)],
            },
            "lll_geom_over_gh12_p50_p95_max": [round(geoms_s[N_STAT // 2], 4), round(geoms_s[int(0.95 * N_STAT)], 4), round(geoms_s[-1], 4)],
            "lll_maxgs_over_gh12_p50_p95_max": [round(mgs_s[N_STAT // 2], 4), round(mgs_s[int(0.95 * N_STAT)], 4), round(mgs_s[-1], 4)],
            "mean_rs_sieve_joint_retention": round(sum(jrets) / len(jrets), 4),
            "node_ecm_budget_and_survivor_cap_diag": ecm_budget_diag,
            "raw_lambda_min_p05_p25_med_mean_max": [
                round(raws_s[0], 1), round(raws_s[int(0.05 * N_STAT)], 1), round(raws_s[N_STAT // 4], 1),
                round(raws_s[N_STAT // 2], 1), round(sum(raws) / N_STAT, 1), round(raws_s[-1], 1),
            ],
            "eb99_lcb_min_p05_med": [round(los_s[0], 1), round(los_s[int(0.05 * N_STAT)], 1), round(los_s[N_STAT // 2], 1)],
            "eb99_params": {"U_cap": U_CAP, "alpha_vec": ALPHA_VEC, "alpha_cp_bonf95": ALPHA_CP, "lam0": LAM0, "K_alt": K_ALT, "two_sided_complete_retention_lb": COMPLETE_2S[lname]["two_sided_retention_lb"], "per_vector_burnside_numerical": True},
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
    assert burnside_rt_checked[0] >= 4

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
                while g_v == 1 and st < 1200:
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

    # (c) Live executed XZ projective Montgomery-curve Stage-1 ECM on 12 real composite MONIC_M1 norms:
    live_ecm_res = _run_live_montgomery_ecm_check(seed, mult_oh)

    return {
        "prod_254b_integer_lattice_levels": out_levels,
        "complete_two_sided_ecm_schedules": {k: {kk: vv for kk, vv in v.items() if kk not in ("f_tiers", "g_tiers")} for k, v in COMPLETE_2S.items()},
        "per_ideal_equal_weight_c_mat": [[round(x, 4) for x in r] for r in eq_c_mat],
        "worst_quartile_parent_c_mat": [[round(x, 4) for x in r] for r in wq_c_mat],
        "amortized_node_ecm_caps_ir_per_cell": {k: round(v, 2) for k, v in AMORT_ECM_CAP.items()},
        "unit_shell_exhaustive_count": len(UNIT_SHELL) + 1,
        "burnside_integer_roundtrip_checks": burnside_rt_checked[0],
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
        "live_montgomery_stage1_ecm_check": live_ecm_res,
    }
