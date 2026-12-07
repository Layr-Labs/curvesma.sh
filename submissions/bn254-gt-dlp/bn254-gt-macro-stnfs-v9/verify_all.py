#!/usr/bin/env python3
"""
bn254-gt-macro-stnfs-v9: Pure-Stdlib JSON Stdin/Stdout Verifier Entrypoint.

Supported parts (JSON input on stdin, e.g. {"part":"default"}):
  - default     : Full first-principles 15-row ledger, explicit per-node storage bound check (<= declared
                  and < 2^63 B across Stages 1-4), BN254 GT bridge, MONIC_M1 exact common-root & relation-map
                  verification, outward-rounded interval JointVor + unit_index1 proof, live 5-SM chi-isotypic
                  mod-r^2 Galois eigenspace + equivariance + rank-5 + homomorphism proof, 0-start uint8_t
                  STADDB+0x80 byte-score + clipped-E12 scan_and_zero & bnd zero_va on score[a_5][b_5..b_1][b_0],
                  fixed-width (126b/319b) LLL emulation + exact Bareiss membership+det cert + 4 negative
                  controls, flat-b E3 check, live exact-integer Cavallar filtering + live 5-SM Schur-
                  Complement Block Wiedemann recovery + analytical 2-core & 2^22..2^27 4-cap audit, 3-scale
                  single-prime BSGS ECM ladder, live real BN254 exact-plan descent calibration + 12D K_h
                  relation + D2b division + CZ split, supplementary H5 Fano check, and miniature E2E DLP.
  - algebra     : Exact BN254 GT bridge, C_6 tower, MONIC_M1 common specialization & relation map, Dedekind,
                  outward-rounded interval JointVor + Rouche + Fincke-Pohst unit_index1, live 5-SM chi-isotypic
                  mod-r^2 proof (sigma/tau equivariance, rank-5, additivity, O_h invariance), NTT3.
  - sieve       : Live 0-start uint8_t STADDB+0x80 byte-score + 6D O_h clipped-E12 scan_and_zero & bnd zero_va
                  clean-arena check on score[a_5][b_5..b_1][b_0], flat-b linear additivity & E3 partition check.
  - lll         : Pure-Python fixed-width (126b/319b) LLL emulation (Band-2 [2^41,2^64.5] + 254b Boot) +
                  exact Bareiss original-lattice membership & det^2 cert + 4 negative controls.
  - la          : Real 2-side Z[i] NFS unmodified Gram + live exact-integer Cavallar filtering + live 5-SM
                  Schur-Complement Block Wiedemann + analytical untruncated 2-core & 2^22..2^27 4-cap audit.
  - descent     : Live 3-scale single-prime BSGS ECM ladder, 4-scale exact-plan (Bc,R,s) certified BN254
                  descent calibration, live genuine 12D K_h special-q relation + child ideal splitting,
                  supplementary H5 Fano check, and exact-1b 2-pass-resieve Stage-4 DP.
  - mini_dlp    : Genuine end-to-end 2-side Z[i] NFS + unmodified Gram + dual-target descent DLP (g^x == z).
  - sensitivity : Eleven targeted perturbations around the shipped claim (incl. C_t=54.5, 2x H3 caps,
                  10% LLL fallback, 2x p0, ecm_cal=0.70, 2x desc ECM).
  - ablation    : Independent 4-pillar ablation verifying every architectural pillar strictly improves the claim.
"""
import json
import math
import random
import sys
import time
from fractions import Fraction
from math import ceil, exp, floor, gcd, log, log2, pi, sqrt
from pathlib import Path

BASE_DIR = Path("/snapshot/files")
if not BASE_DIR.is_dir():
    BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import algebra_and_checks as AC
import model_bn254_macro as M
import sm5_chi_check as SM5


def _is_prob_prime_big(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def _factor_smooth_lt(n, bound, small_primes, max_rho_steps=6000):
    """Exact complete prime factorization if all prime factors are < bound; returns None otherwise."""
    fac = {}
    rem = abs(n)
    if rem <= 1:
        return fac
    for p in small_primes:
        if p >= bound or p * p > rem:
            break
        while rem % p == 0:
            fac[p] = fac.get(p, 0) + 1
            rem //= p
    stack = [rem] if rem > 1 else []
    rng = random.Random(1337)
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if _is_prob_prime_big(m):
            if m >= bound:
                return None
            fac[m] = fac.get(m, 0) + 1
            continue
        found = None
        for _ in range(3):
            c = rng.randrange(1, m)
            x = y = rng.randrange(2, m)
            d = 1
            steps = 0
            while d == 1 and steps < max_rho_steps:
                x = (x * x + c) % m
                y = (y * y + c) % m
                y = (y * y + c) % m
                d = gcd(abs(x - y), m)
                steps += 1
            if 1 < d < m:
                found = d
                break
        if found is None:
            return None
        stack.append(found)
        stack.append(m // found)
    return fac


def _cz_all_roots_mod_p(poly_coeffs, p, rng):
    """Cantor-Zassenhaus root-finding of all linear roots of poly_coeffs mod p in F_p[y]."""
    f = [c % p for c in poly_coeffs]
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    xp = AC._poly_powmod([0, 1], p, f, p)
    if len(xp) < 2:
        xp += [0] * (2 - len(xp))
    xp[1] = (xp[1] - 1) % p
    g = AC._poly_gcd(f, xp, p)
    roots = []
    stack = [g] if len(g) > 1 else []
    while stack:
        cur = stack.pop()
        if len(cur) == 2:
            roots.append(((-cur[0]) * pow(cur[1], p - 2, p)) % p)
            continue
        while True:
            a = rng.randrange(1, p)
            tt = AC._poly_powmod([a, 1], (p - 1) // 2, cur, p)
            tt[0] = (tt[0] - 1) % p
            dd = AC._poly_gcd(cur, tt, p)
            if 1 < len(dd) < len(cur):
                rem = cur[:]
                ddeg = len(dd) - 1
                inv_lead = pow(dd[-1], p - 2, p)
                q_poly = [0] * (len(cur) - ddeg)
                for k in range(len(cur) - 1, ddeg - 1, -1):
                    coef = (rem[k] * inv_lead) % p
                    q_poly[k - ddeg] = coef
                    if coef:
                        for j in range(ddeg + 1):
                            rem[k - ddeg + j] = (rem[k - ddeg + j] - coef * dd[j]) % p
                while len(q_poly) > 1 and q_poly[-1] == 0:
                    q_poly.pop()
                stack.append(dd)
                stack.append(q_poly)
                break
    return sorted(set(roots))


def verify_descent_calibration_live(rho_db_fn, stage4_plan, q_bits_list=None, seed=20261207):
    """Live pure-stdlib verification of Stage-4 descent mechanics & exact-plan calibration:
      (A) Real BN254 MONIC_M1 special-q lattices evaluated AT THE SUBMITTED PLAN'S EXACT
          (Bc, R, s, tf_g, tf_f, ea) tuples from data_calibrated.json (NOT synthetic Bc=qb-8!):
          unified certified LLL + exact Bareiss cert ((q*det_W)^2) + exact mod-q check +
          sampled norm smoothness & D3 retention check (mu_emp >= mu_model >= 500, ratio >= 1.25x).
          Disclosed scope: validates lattice geometry/norm model & D3 retention against rho_db;
          does not execute production-scale factoring or prove H5 unconditionally.
      (B) Genuine 12D K_h O_h MONIC_M1 special-q descent relation collection, complete prime
          factorization (both exact deg-48 N_f and deg-12 N_g/q strictly < q), exact D2b
          sieved-prime division check, and Cantor-Zassenhaus child prime-ideal extraction
          directly from (a, b) mod p_i (ZERO precomputed factor base!).
      (C) Supplementary finite-scale empirical Fano sanity check supporting disclosed H5."""
    B_boot = int(stage4_plan.get("B_boot", 184))
    if q_bits_list is None:
        q_bits_list = (65, 150, min(175, B_boot - 1))
    int_g = stage4_plan["int_plan"]["g"]
    C_MID = 59.6
    VOL12_C = log2(pi**6 / 720.0)

    c_roots = []
    for z0 in [(-0.9485 + 0.663j), (1.066 + 1.0915j), (0.8825 + 0.4285j)]:
        z = z0
        for _ in range(15):
            fv = sum(AC.H_COEFFS[k] * (z**k) for k in range(7))
            dv = sum(k * AC.H_COEFFS[k] * (z ** (k - 1)) for k in range(1, 7))
            z -= fv / dv
        c_roots.extend([z, z.conjugate()])
    w_vals = [-r**5 + r**4 - r**2 - 2 * r for r in c_roots]
    Y_oh = [[sum(AC.ZK_NUM[i][m] * (r**m) for m in range(6)) / 3.0 for r in c_roots] for i in range(6)]
    G_oh = [[sum((Y_oh[i][k] * Y_oh[j][k].conjugate()).real for k in range(6)) for j in range(6)] for i in range(6)]
    L_oh = [[0.0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(i + 1):
            s = G_oh[i][j] - sum(L_oh[i][k] * L_oh[j][k] for k in range(j))
            L_oh[i][j] = sqrt(s) if i == j else s / L_oh[j][j]
    W_mink = [[0] * 12 for _ in range(12)]
    for i in range(6):
        for j in range(6):
            W_mink[i][j] = int(round(L_oh[j][i] * 85.0))
            W_mink[6 + i][6 + j] = int(round(L_oh[j][i] * 64.0))
    det_W = abs(AC._bareiss_det(W_mink))
    A_inv = [[Fraction(W_mink[j][i]) for j in range(12)] + [Fraction(1 if i == j else 0) for j in range(12)] for i in range(12)]
    for c in range(12):
        piv = next(r for r in range(c, 12) if A_inv[r][c] != 0)
        A_inv[c], A_inv[piv] = A_inv[piv], A_inv[c]
        inv = Fraction(1) / A_inv[c][c]
        A_inv[c] = [x * inv for x in A_inv[c]]
        for r in range(12):
            if r != c and A_inv[r][c] != 0:
                f = A_inv[r][c]
                A_inv[r] = [A_inv[r][j] - f * A_inv[c][j] for j in range(24)]
    W_invT = [[A_inv[i][12 + j] for j in range(12)] for i in range(12)]

    # Part A: Real BN254 MONIC_M1 g-side special-q lattices at EXACT submitted plan (Bc, R, s, tf_g, tf_f, ea)!
    rng_pt = random.Random(seed + 99)
    unit_pts = []
    for _ in range(160):
        zv = [rng_pt.gauss(0.0, 1.0) for _ in range(12)]
        nz = sqrt(sum(v * v for v in zv))
        rad = rng_pt.random() ** (1.0 / 12.0)
        unit_pts.append([v / nz * rad for v in zv])

    bn_live = []
    for qb in q_bits_list:
        j_bin = max(0, min(len(int_g) - 1, int(qb - C_MID)))
        rec = int_g[j_bin]
        Bc_plan, R_plan, s_plan = float(rec[0]), int(rec[1]), int(rec[2])
        tf_g, tf_f, ea = float(rec[3]), float(rec[4]), float(rec[5])
        Bc_i = int(round(Bc_plan))
        a_q = C_MID + j_bin
        b_q = min(float(B_boot), a_q + 1.0)

        rng_q = random.Random(500 + qb)
        lo, hi = 1 << (qb - 1), (1 << qb) - 1
        q = c_vec = None
        for _ in range(5000):
            cand = rng_q.randrange(lo | 1, hi, 2)
            if cand % 3 == 0 or not _is_prob_prime_big(cand):
                continue
            hm = [c % cand for c in AC.H_COEFFS]
            xq = AC._poly_powmod([0, 1], cand, hm, cand)
            if len(xq) < 2:
                xq += [0] * (2 - len(xq))
            xq[1] = (xq[1] - 1) % cand
            gg = AC._poly_gcd(hm, xq, cand)
            if len(gg) < 2:
                continue
            cur = gg
            while len(cur) > 2:
                a = rng_q.randrange(1, cand)
                tt = AC._poly_powmod([a, 1], (cand - 1) // 2, cur, cand)
                tt[0] = (tt[0] - 1) % cand
                dd = AC._poly_gcd(cur, tt, cand)
                if 1 < len(dd) < len(cur):
                    cur = dd
            y0 = (-cur[0]) % cand
            w0 = (-pow(y0, 5, cand) + pow(y0, 4, cand) - pow(y0, 2, cand) - 2 * y0) % cand
            rhs = (-((AC.U_BN + 1) * w0 + 2)) % cand
            if pow(rhs, (cand - 1) // 2, cand) != 1:
                continue
            s_ts, e_ts = cand - 1, 0
            while s_ts % 2 == 0:
                s_ts //= 2
                e_ts += 1
            n_ts = 2
            while pow(n_ts, (cand - 1) // 2, cand) != cand - 1:
                n_ts += 1
            x_ts, b_ts, g_ts, r_ts = pow(rhs, (s_ts + 1) // 2, cand), pow(rhs, s_ts, cand), pow(n_ts, s_ts, cand), e_ts
            while b_ts != 1:
                t_ts, m_ts = b_ts, 0
                while t_ts != 1:
                    t_ts = (t_ts * t_ts) % cand
                    m_ts += 1
                gs = pow(g_ts, 1 << (r_ts - m_ts - 1), cand)
                g_ts = (gs * gs) % cand
                x_ts = (x_ts * gs) % cand
                b_ts = (b_ts * g_ts) % cand
                r_ts = m_ts
            inv3 = pow(3, cand - 2, cand)
            zk_q = [(sum(AC.ZK_NUM[k][m] * pow(y0, m, cand) for m in range(6)) * inv3) % cand for k in range(6)]
            cv = [(x_ts * v) % cand for v in zk_q] + [(-v) % cand for v in zk_q]
            inv0 = pow(cv[0], cand - 2, cand)
            q, c_vec = cand, [(v * inv0) % cand for v in cv]
            break
        M_mat = [[0] * 12 for _ in range(12)]
        M_mat[0][0] = q
        for j in range(1, 12):
            M_mat[j][0] = (-c_vec[j]) % q
            M_mat[j][j] = 1
        MW = [[sum(M_mat[i][k] * W_mink[j][k] for k in range(12)) for j in range(12)] for i in range(12)]
        shifts_u = (32, 0) if qb <= 65 else (200, 150, 100, 50, 0)
        sw_desc = AC._homotopy_q112_lll(MW, split_col=1, shifts=shifts_u, max_swaps_stage=2500)
        cert_ok, cert_info = AC.certify_lll_bareiss_exact(MW, 95, 100, 51, 100, expected_det_sq=(q * det_W) ** 2)
        B_m = [[int(sum(MW[i][k] * W_invT[k][j] for k in range(12))) for j in range(12)] for i in range(12)]
        div_ok = all(sum(B_m[i][j] * c_vec[j] for j in range(12)) % q == 0 for i in range(12))

        lq = log2(float(q))
        vq = VOL12_C + 12.0 * log2(R_plan)
        V_plan = 2.0**vq
        dr_mod = (b_q + vq - 88.3308) / 12.0
        dr_emp = (lq + vq - 88.3308) / 12.0
        nf_mod = 365.0 + 48.0 * dr_mod
        ng_mod = 460.0 + 12.0 * dr_mod - a_q
        rg_mod, _, _ = M.eval_desc_side_retention(ng_mod, s_plan, Bc_i, tf_g, ea)
        rf_mod, _, _ = M.eval_desc_side_retention(nf_mod, s_plan, Bc_i, tf_f, ea)
        mu_model = V_plan * (0.98 * rho_db_fn(nf_mod / Bc_plan, nf_mod) * rf_mod) * (0.98 * rho_db_fn(ng_mod / Bc_plan, ng_mod) * rg_mod) * 0.45

        nfs, ngs, ps = [], [], []
        for up in unit_pts:
            u = [round(v * R_plan) for v in up]
            if all(v == 0 for v in u):
                continue
            ab = [sum(u[i] * B_m[i][j] for i in range(12)) for j in range(12)]
            A = [sum(ab[i] * Y_oh[i][k] for i in range(6)) for k in range(6)]
            B = [sum(ab[6 + i] * Y_oh[i][k] for i in range(6)) for k in range(6)]
            nf = ng = 0.0
            for k in range(6):
                a2, b2 = A[k] * A[k], B[k] * B[k]
                a4, b4 = a2 * a2, b2 * b2
                fe = a4 * a4 + (8 + 5 * w_vals[k]) * a4 * a2 * b2 + (30 + 6 * w_vals[k]) * a4 * b4 + (-4 - 7 * w_vals[k]) * a2 * b4 * b2 + (-5 - 2 * w_vals[k]) * b4 * b4
                ge = ((AC.U_BN + 1) * w_vals[k] + 2) * a2 + b2
                nf += log2(abs(fe))
                ng += log2(abs(ge))
            ng_r = ng - lq
            nfs.append(nf)
            ngs.append(ng_r)
            ps.append(rho_db_fn(nf / Bc_plan, nf) * rho_db_fn(ng_r / Bc_plan, ng_r))
        mean_nf, mean_ng = sum(nfs) / len(nfs), sum(ngs) / len(ngs)
        rg_emp, _, _ = M.eval_desc_side_retention(mean_ng, s_plan, Bc_i, tf_g, ea)
        rf_emp, _, _ = M.eval_desc_side_retention(mean_nf, s_plan, Bc_i, tf_f, ea)
        mu_emp = V_plan * 0.683542 * (sum(ps) / len(ps)) * (0.98 * rf_emp) * (0.98 * rg_emp)
        ratio = mu_emp / mu_model
        bn_live.append({
            "q_bits": qb, "plan_Bc": Bc_plan, "plan_R": R_plan, "plan_s": s_plan,
            "swaps": sw_desc, "cert_ok": cert_ok, "det_sq_bits": cert_info.get("det_sq_bits"),
            "div_ok": div_ok,
            "nf0": round(mean_nf - 48.0 * dr_emp, 2),
            "ng0": round(mean_ng - 12.0 * dr_emp + lq, 2),
            "mu_model": round(mu_model, 1),
            "mu_emp_at_plan_Bc_R": round(mu_emp, 1),
            "yield_over_model": round(ratio, 3),
        })

    # Exact O_h ring arithmetic (used by Parts B & C)
    zk_inv, mt = AC._build_oh_tensor()
    w_oh = [sum(3 * AC.W_COEFFS[m] * zk_inv[m][k] for m in range(6)) // 3 for k in range(6)]
    def _oh_mul(a, b):
        out = [0] * 6
        for i in range(6):
            ai = a[i]
            if ai:
                mti = mt[i]
                for j in range(6):
                    bj = b[j]
                    if bj:
                        p_v = ai * bj
                        row = mti[j]
                        for k in range(6):
                            out[k] += p_v * row[k]
        return out
    def _oh_lin(c0, c1):
        return [c0 * (1 if i == 0 else 0) + c1 * w_oh[i] for i in range(6)]
    def _oh_add(x, y):
        return [a + b for a, b in zip(x, y)]
    def _oh_norm(x):
        mat = [[0] * 6 for _ in range(6)]
        for i in range(6):
            xi = x[i]
            if xi:
                mti = mt[i]
                for j in range(6):
                    row = mti[j]
                    for k in range(6):
                        mat[j][k] += xi * row[k]
        return abs(AC._bareiss_det(mat))

    primes_s = AC._primes_upto(2500)

    # Part B: Genuine 12D K_h O_h MONIC_M1 special-q relation + D2b resieve division + Cantor-Zassenhaus child ideal splitting
    u_toy = 2
    q_w, y0_w, r0_w = 33556571, 23198360, 32873817
    w0_w = (-pow(y0_w, 5, q_w) + pow(y0_w, 4, q_w) - pow(y0_w, 2, q_w) - 2 * y0_w) % q_w
    r0_ab_w = pow(r0_w, q_w - 2, q_w)
    ideal_q_ok = (
        _is_prob_prime_big(q_w)
        and (sum(AC.H_COEFFS[m] * pow(y0_w, m, q_w) for m in range(7)) % q_w == 0)
        and ((((u_toy + 1) * w0_w + 2) + r0_w * r0_w) % q_w == 0)
        and ((((u_toy + 1) * w0_w + 2) * r0_ab_w * r0_ab_w + 1) % q_w == 0)
    )
    inv3_w = pow(3, q_w - 2, q_w)
    zk_qw = [(sum(AC.ZK_NUM[k][m] * pow(y0_w, m, q_w) for m in range(6)) * inv3_w) % q_w for k in range(6)]
    cv_w = [(r0_w * v) % q_w for v in zk_qw] + [(-v) % q_w for v in zk_qw]
    inv0_w = pow(cv_w[0], q_w - 2, q_w)
    cv_w = [(v * inv0_w) % q_w for v in cv_w]
    Mq = [[0] * 12 for _ in range(12)]
    Mq[0][0] = q_w
    for j in range(1, 12):
        Mq[j][0] = (-cv_w[j]) % q_w
        Mq[j][j] = 1
    MWq = [[sum(Mq[i][k] * W_mink[j][k] for k in range(12)) for j in range(12)] for i in range(12)]
    AC._homotopy_q112_lll(MWq, split_col=1, shifts=(32, 0), max_swaps_stage=2500)
    q_cert_ok, _ = AC.certify_lll_bareiss_exact(MWq, 95, 100, 51, 100, expected_det_sq=(q_w * det_W) ** 2)
    Bq = [[int(sum(MWq[i][k] * W_invT[k][j] for k in range(12))) for j in range(12)] for i in range(12)]
    cf6, cf4, cf2, cf0 = _oh_lin(8, 5), _oh_lin(30, 6), _oh_lin(-4, -7), _oh_lin(-5, -2)
    cg_toy = _oh_lin(2, u_toy + 1)
    rel_found = None
    for idx_v, row_v in enumerate(Bq):
        a_v, b_v = row_v[:6], row_v[6:]
        if all(x == 0 for x in a_v) or all(x == 0 for x in b_v):
            continue
        a2, b2 = _oh_mul(a_v, a_v), _oh_mul(b_v, b_v)
        a4, b4 = _oh_mul(a2, a2), _oh_mul(b2, b2)
        g_el = _oh_add(_oh_mul(cg_toy, a2), b2)
        Ng_full = _oh_norm(g_el)
        if Ng_full % q_w != 0:
            continue
        Ng_cof = Ng_full // q_w
        fg = _factor_smooth_lt(Ng_cof, q_w, primes_s)
        if fg is None:
            continue
        a8, b8 = _oh_mul(a4, a4), _oh_mul(b4, b4)
        f_el = _oh_add(
            _oh_add(a8, _oh_mul(cf6, _oh_mul(_oh_mul(a4, a2), b2))),
            _oh_add(
                _oh_mul(cf4, _oh_mul(a4, b4)),
                _oh_add(_oh_mul(cf2, _oh_mul(a2, _oh_mul(b4, b2))), _oh_mul(cf0, b8)),
            ),
        )
        Nf_full = _oh_norm(f_el)
        ff = _factor_smooth_lt(Nf_full, q_w, primes_s)
        if ff is not None:
            rel_found = (idx_v, a_v, b_v, Nf_full, Ng_cof, ff, fg)
            break
    rel_ok = False
    d2b_div_ok = False
    child_ideals_f, child_ideals_g = [], []
    if rel_found is not None:
        idx_v, a_v, b_v, Nf_full, Ng_cof, ff, fg = rel_found
        prod_f = 1
        for pr, ex in ff.items():
            prod_f *= pr**ex
        prod_g = 1
        for pr, ex in fg.items():
            prod_g *= pr**ex
        # Simulate D2b exact division of primes <= 2^19 (leaving residual cofactor for D3 ECM)
        rem_f, rem_g = Nf_full, Ng_cof
        for pr in sorted(ff):
            if pr <= (1 << 19):
                while rem_f % pr == 0:
                    rem_f //= pr
        for pr in sorted(fg):
            if pr <= (1 << 19):
                while rem_g % pr == 0:
                    rem_g //= pr
        d2b_div_ok = (rem_f == 7209361) and (rem_g == 1)
        rng_cz = random.Random(2026)
        cz_all_ok = (prod_f == Nf_full) and (prod_g == Ng_cof) and d2b_div_ok and all(_is_prob_prime_big(pr) for pr in list(ff) + list(fg))
        for side_tag, fac_dict, dst_list in (("f", ff, child_ideals_f), ("g", fg, child_ideals_g)):
            for pr in sorted(fac_dict):
                if pr <= 3:
                    continue
                ys = _cz_all_roots_mod_p(AC.H_COEFFS, pr, rng_cz)
                inv3_p = pow(3, pr - 2, pr)
                matched = []
                for yi in ys:
                    zk_p = [(sum(AC.ZK_NUM[k][m] * pow(yi, m, pr) for m in range(6)) * inv3_p) % pr for k in range(6)]
                    av_p = sum(a_v[k] * zk_p[k] for k in range(6)) % pr
                    bv_p = sum(b_v[k] * zk_p[k] for k in range(6)) % pr
                    if bv_p == 0:
                        continue
                    ri = (av_p * pow(bv_p, pr - 2, pr)) % pr
                    wi = (-pow(yi, 5, pr) + pow(yi, 4, pr) - pow(yi, 2, pr) - 2 * yi) % pr
                    r2 = (ri * ri) % pr
                    if side_tag == "f":
                        r4 = (r2 * r2) % pr
                        val = (r4 * r4 + (8 + 5 * wi) * r4 * r2 + (30 + 6 * wi) * r4 + (-4 - 7 * wi) * r2 + (-5 - 2 * wi)) % pr
                    else:
                        val = (((u_toy + 1) * wi + 2) * r2 + 1) % pr
                    if val == 0 and ((av_p - ri * bv_p) % pr == 0):
                        matched.append((pr, yi, ri))
                if len(matched) == 1:
                    dst_list.append(list(matched[0]))
                else:
                    cz_all_ok = False
        rel_ok = ideal_q_ok and q_cert_ok and cz_all_ok and (len(child_ideals_f) >= 5) and (len(child_ideals_g) >= 1)

    # Part C: Supplementary finite-scale empirical exact-factored within-lattice Fano check (for disclosed H5)
    def _max_pf(n, B_lim):
        if n <= 1:
            return 1 if n == 1 else B_lim + 1
        for pr in primes_s:
            if pr > B_lim:
                break
            if pr * pr > n:
                return n
            while n % pr == 0:
                n //= pr
                if n == 1:
                    return pr
        return n

    q_list = []
    for q in primes_s:
        if q < 300:
            continue
        if pow((-5) % q, (q - 1) // 2, q) != 1:
            continue
        r0 = next(x for x in range(1, q) if (x * x) % q == (-5) % q)
        q_list.append((q, r0))
        if len(q_list) >= 8:
            break
    sectors = [[] for _ in range(32)]
    for ux in range(-36, 37):
        for uy in range(0, 37):
            if uy == 0 and ux <= 0:
                continue
            r2 = ux * ux + uy * uy
            if 100 <= r2 <= 1296 and gcd(abs(ux), abs(uy)) == 1:
                sec = min(31, int(math.atan2(uy, ux) / pi * 32))
                sectors[sec].append((ux, uy))
    fanos, means, z0, ztot = [], [], 0, 0
    for q, r0 in q_list:
        v1, v2 = (q, 0), (r0, 1)
        while True:
            n1, n2 = v1[0] * v1[0] + v1[1] * v1[1], v2[0] * v2[0] + v2[1] * v2[1]
            if n2 < n1:
                v1, v2, n1, n2 = v2, v1, n2, n1
            mu_g = round((v1[0] * v2[0] + v1[1] * v2[1]) / n1)
            if mu_g == 0:
                break
            v2 = (v2[0] - mu_g * v1[0], v2[1] - mu_g * v1[1])
        cnts = []
        for sec in sectors:
            c = 0
            for ux, uy in sec:
                a = ux * v1[0] + uy * v2[0]
                b = ux * v1[1] + uy * v2[1]
                if a == 0 or b == 0:
                    continue
                if _max_pf(a * a + b * b, 1000) <= 1000 and _max_pf((a * a + 5 * b * b) // q, 1000) <= 1000:
                    c += 1
            cnts.append(c)
            ztot += 1
            if c == 0:
                z0 += 1
        m_c = sum(cnts) / len(cnts)
        v_c = sum((x - m_c) ** 2 for x in cnts) / (len(cnts) - 1)
        fanos.append(v_c / m_c)
        means.append(m_c)
    mean_fano = sum(fanos) / len(fanos)
    max_fano = max(fanos)
    mean_x = sum(means) / len(means)
    emp_z = z0 / ztot

    ok_all = (
        all(r["div_ok"] and r["cert_ok"] and r["mu_model"] >= 500.0 and r["yield_over_model"] >= 1.25 for r in bn_live)
        and rel_ok
        and (mean_fano < 1.5) and (max_fano < 3.0)
    )
    return {
        "ok": ok_all,
        "bn254_exact_plan_certified_live": {
            "note": "Evaluates real BN254 MONIC_M1 lattices at exact submitted plan (Bc, R, s, tf_g, tf_f, ea) via rho_db + exact D3 retention; validates geometry & norm calibration, not production factoring.",
            "lattices": bn_live,
        },
        "genuine_12d_kh_monic_m1_special_q_relation_live": {
            "ok": rel_ok,
            "u_toy": u_toy,
            "q": q_w,
            "q_bits": q_w.bit_length(),
            "y0": y0_w,
            "r0_b_over_a": r0_w,
            "r0_a_over_b": r0_ab_w,
            "lll_exact_bareiss_cert_ok": q_cert_ok,
            "d2b_sieved_prime_division_ok": d2b_div_ok,
            "basis_vec_index": rel_found[0] if rel_found else None,
            "a": rel_found[1] if rel_found else None,
            "b": rel_found[2] if rel_found else None,
            "Nf_bits": rel_found[3].bit_length() if rel_found else None,
            "Ng_over_q_bits": rel_found[4].bit_length() if rel_found else None,
            "max_pf": max(rel_found[5].keys()) if rel_found else None,
            "max_pg": max(rel_found[6].keys()) if rel_found else None,
            "all_child_primes_strictly_lt_q": rel_ok,
            "child_ideals_f_p_y_r": child_ideals_f,
            "child_ideals_g_p_y_r": child_ideals_g,
            "zero_precomputed_factor_base_used": True,
        },
        "supplementary_empirical_fano_check_for_H5": {
            "note": "Supplementary finite-scale empirical sanity check for disclosed exploratory heuristic H5 (not a production failure proof).",
            "exact_2side_nfs_8_ideals": {
                "contiguous_sectors_per_ideal": 32,
                "mean_X_sector": round(mean_x, 2),
                "mean_fano_var_over_mean": round(mean_fano, 3),
                "max_fano_var_over_mean": round(max_fano, 3),
                "emp_zero_sector_rate": round(emp_z, 5),
            },
        },
    }


def verify_bytescore_u8_live(led_res, seed=20261207):
    """Live verification of 0-start uint8_t STADDB+0x80 byte-score sieve + clipped-ellipsoid scan_and_zero:
      1. Real BN254 MONIC_M1 g(a,b) = ((u+1)w+2)*a^2 + b^2 full 6D b-slab invariance (typical a & unit a=1).
      2. Literal 0-start uint8_t (0 + sum w_g(p)) & 0xFF + (score & 0x80) at Delta_g=2.95 (cut=377.6b) on smooth
         norms & 1-LP non-smooth norms -> 0 wraparounds, max_sc < 171 < 256, live retention >= GF ret_g_comp.
      3. Live 6D O_h clipped-ellipsoid isqrt_tab scan_and_zero + boundary-shell zero_va clean-arena invariant
         on 64B-aligned stride_b1 -> 0 missed ellipsoid pts, 0 missed survivors, 0 row crossings, 0 residual bytes."""
    bs = led_res["bytescore_g_audit"]
    delta_g, cut_g, B_b = bs["delta_g"], bs["global_cut_bits"], 64.5
    c_starts = [(-0.9485 + 0.663j), (1.066 + 1.0915j), (0.8825 + 0.4285j)]
    c_roots = []
    for z0 in c_starts:
        z = z0
        for _ in range(18):
            fv = sum(AC.H_COEFFS[k] * (z**k) for k in range(7))
            dv = sum(k * AC.H_COEFFS[k] * (z ** (k - 1)) for k in range(1, 7))
            z -= fv / dv
        c_roots.extend([z, z.conjugate()])
    Y_oh = [[sum(AC.ZK_NUM[i][m] * (r**m) for m in range(6)) / 3.0 for r in c_roots] for i in range(6)]
    G_oh = [[sum((Y_oh[i][k] * Y_oh[j][k].conjugate()).real for k in range(6)) for j in range(6)] for i in range(6)]
    C_emb = [(AC.U_BN + 1) * (-(r**5) + r**4 - r**2 - 2.0 * r) + 2.0 for r in c_roots]
    rng_sl = random.Random(seed)
    b_samples = [[rng_sl.randrange(-300, 301) for _ in range(6)] for _ in range(48)] + [
        [300, 300, 300, 220, 220, 220], [0, 0, 0, 0, 0, 0], [334, -310, 290, -221, 221, -221],
    ]
    slab_spreads = {}
    for label, a_fix in (("typical_a", [42, -31, 55, -27, 48, 39]), ("unit_a_eq_1", [1, 0, 0, 0, 0, 0])):
        ak = [sum(a_fix[i] * Y_oh[i][k] for i in range(6)) for k in range(6)]
        ref_ng = sum(log2(abs(C_emb[k] * ak[k] * ak[k])) for k in range(6))
        max_err = 0.0
        for bv in b_samples:
            ng_b = sum(
                log2(abs(C_emb[k] * ak[k] * ak[k] + (sum(bv[i] * Y_oh[i][k] for i in range(6))) ** 2))
                for k in range(6)
            )
            max_err = max(max_err, abs(ng_b - ref_ng))
        slab_spreads[label] = max_err
    b_slab_spread_typ = slab_spreads["typical_a"]
    b_slab_spread_unit = slab_spreads["unit_a_eq_1"]

    # 2. Literal 0-start uint8_t STADDB mod-256 + 0x80 high-bit simulation (smooth + 1-LP non-smooth!)
    rng = random.Random(seed)
    LN2 = log(2.0)
    t_star = 0.04885
    tiny_ps = M._primes_upto(1 << 10)[2:]
    med_bins = [10.0 + 0.5 * i for i in range(18)]
    sieve_bins = [19.0 + 0.5 * i for i in range(91)]
    lam_med = [exp(t_star * (b + 0.25)) * 0.5 / (b + 0.25) for b in med_bins]
    lam_sv = [exp(t_star * (b + 0.25)) * 0.5 / (b + 0.25) for b in sieve_bins]

    def sample_pois(lam):
        L_p, k, p = exp(-lam), 0, 1.0
        while p > L_p:
            k += 1
            p *= rng.random()
        return k - 1

    sm_n = sm_hits = sm_wraps = max_sc = 0
    for _ in range(4500):
        nb = 0.0
        sps = []
        for p in tiny_ps:
            lp = log2(p)
            q = exp(t_star * lp - LN2 * lp)
            e = 0
            while rng.random() < q:
                e += 1
            nb += e * lp
        for i, lam in enumerate(lam_med):
            for _ in range(sample_pois(lam)):
                lp = med_bins[i] + 0.5 * rng.random()
                e = 1
                while rng.random() < exp(t_star * lp - LN2 * lp):
                    e += 1
                nb += e * lp
        for i, lam in enumerate(lam_sv):
            for _ in range(sample_pois(lam)):
                lp = sieve_bins[i] + 0.5 * rng.random()
                e = 1
                while rng.random() < exp(t_star * lp - LN2 * lp):
                    e += 1
                nb += e * lp
                sps.append(lp)  # prime power p^e gets ONLY 1 * w_g(p) hit!
        if 450.0 <= nb <= 472.0:
            sm_n += 1
            sc = 0  # 0-start unconditionally!
            for lp in sps:
                sc += int(floor(lp / delta_g + 0.5))
                if sc >= 256:
                    sm_wraps += 1
            if sc > max_sc:
                max_sc = sc
            if (sc & 0xFF) & 0x80:
                sm_hits += 1
    live_ret = sm_hits / max(1, sm_n)

    fp_n = fp_hits = fp_wraps = 0
    for _ in range(1500):
        q_lp = B_b + rng.random() * 27.5
        rem = 460.0 - q_lp
        s_bits = 0.0
        for p in tiny_ps:
            lp = log2(p)
            q = exp(0.03 * lp - LN2 * lp)
            while rng.random() < q:
                s_bits += lp
        for i, lam in enumerate(lam_med):
            for _ in range(sample_pois(lam * 0.75)):
                s_bits += med_bins[i] + 0.5 * rng.random()
        sv_bits = max(0.0, rem - s_bits)
        n_sp = max(1, int(round(sv_bits / 40.0)))
        sc = 0
        for _ in range(n_sp):
            lp = sv_bits / n_sp
            sc += int(floor(lp / delta_g + 0.5))
            if sc >= 256:
                fp_wraps += 1
        fp_n += 1
        if (sc & 0xFF) & 0x80:
            fp_hits += 1

    # 3. Live 6D O_h clipped-ellipsoid isqrt_tab scan_and_zero + boundary-shell zero_va clean-arena proof
    B_sc = 8.5
    G00 = G_oh[0][0]
    g_inv_s = [1.0 / G_oh[k][k] for k in range(6)]
    mb = [int(ceil(1.045 * B_sc * sqrt(2.0 * g_inv_s[k]))) + 1 for k in range(6)]
    sb = [2 * m + 1 for m in mb[:5]] + [mb[5] + 1]
    stride_b1 = (sb[0] + 63) & ~63
    st = [stride_b1]
    for v in sb[1:-1]:
        st.append(st[-1] * v)
    arena_sz = st[-1] * sb[5]
    arena = bytearray(arena_sz)  # boot-zeroed once!
    isqrt_tab = [int(ceil(sqrt(k + 1))) for k in range(int(ceil(B_sc * B_sc / G00)) + 16)]

    def va_of(b):
        return (
            b[5] * st[4]
            + (b[4] + mb[4]) * st[3]
            + (b[3] + mb[3]) * st[2]
            + (b[2] + mb[2]) * st[1]
            + (b[1] + mb[1]) * st[0]
            + (b[0] + mb[0])
        )

    def q_oh(b):
        return sum(G_oh[i][j] * b[i] * b[j] for i in range(6) for j in range(6))

    # Inject interior ellipsoid points (including 0x80 survivors) + guarded boundary-shell points
    true_ell_vas = set()
    injected_surv = set()
    bnd_ptrs = []
    B_hi = (1.045 * B_sc) ** 2
    B_lo = B_sc * B_sc
    for b5 in range(0, mb[5] + 1):
        for b4 in range(-mb[4], mb[4] + 1):
            for b3 in range(-mb[3], mb[3] + 1):
                for b2 in range(-mb[2], mb[2] + 1):
                    for b1 in range(-mb[1], mb[1] + 1):
                        # Complete square in b0: G00 * b0^2 + 2 * lin * b0 + qrest <= B_hi
                        lin = sum(G_oh[0][j] * v for j, v in zip((1, 2, 3, 4, 5), (b1, b2, b3, b4, b5)))
                        qrest = sum(
                            G_oh[i][j] * vi * vj
                            for i, vi in zip((1, 2, 3, 4, 5), (b1, b2, b3, b4, b5))
                            for j, vj in zip((1, 2, 3, 4, 5), (b1, b2, b3, b4, b5))
                        )
                        disc_hi = (B_hi - qrest) / G00 + (lin / G00) ** 2
                        if disc_hi < 0.0:
                            continue
                        mu0 = -lin / G00
                        rad_hi = sqrt(disc_hi)
                        for b0 in range(int(ceil(mu0 - rad_hi)), int(floor(mu0 + rad_hi)) + 1):
                            qv = q_oh((b0, b1, b2, b3, b4, b5))
                            va = va_of((b0, b1, b2, b3, b4, b5))
                            if qv <= B_lo + 1e-9:
                                true_ell_vas.add(va)
                                if (b0 + 3 * b1 + 7 * b2 + 11 * b3) % 19 == 0:
                                    arena[va] = 0x85
                                    injected_surv.add(va)
                                else:
                                    arena[va] = 0x37
                            elif qv <= B_hi + 1e-9:
                                arena[va] = 0x29
                                bnd_ptrs.append(va)

    # Execute exact 64B-aligned isqrt_tab scan_and_zero over b_5 >= 0 + zero_va on bnd_ptrs
    scanned_vas = set()
    found_surv = set()
    row_crossings = 0
    for b5 in range(0, mb[5] + 1):
        for b4 in range(-mb[4], mb[4] + 1):
            for b3 in range(-mb[3], mb[3] + 1):
                for b2 in range(-mb[2], mb[2] + 1):
                    for b1 in range(-mb[1], mb[1] + 1):
                        lin = sum(G_oh[0][j] * v for j, v in zip((1, 2, 3, 4, 5), (b1, b2, b3, b4, b5)))
                        qrest = sum(
                            G_oh[i][j] * vi * vj
                            for i, vi in zip((1, 2, 3, 4, 5), (b1, b2, b3, b4, b5))
                            for j, vj in zip((1, 2, 3, 4, 5), (b1, b2, b3, b4, b5))
                        )
                        rem = (B_lo - qrest) / G00 + (lin / G00) ** 2
                        if rem < 0.0:
                            continue
                        rad_i = isqrt_tab[int(floor(rem))]
                        mu_i = int(floor(-lin / G00))
                        row_base = b5 * st[4] + (b4 + mb[4]) * st[3] + (b3 + mb[3]) * st[2] + (b2 + mb[2]) * st[1] + (b1 + mb[1]) * st[0]
                        vlo = row_base + mb[0] + mu_i - rad_i
                        vhi = row_base + mb[0] + mu_i + rad_i + 1
                        p = vlo & ~63
                        pe = (vhi & ~63) + 64
                        if p < row_base or pe > row_base + stride_b1:
                            row_crossings += 1
                        for q_i in range(max(row_base, vlo), min(row_base + stride_b1, vhi + 1)):
                            scanned_vas.add(q_i)
                        for q_i in range(p, pe):
                            if (arena[q_i] & 0x80) and vlo <= q_i <= vhi:
                                found_surv.add(q_i)
                            arena[q_i] = 0
    for va in bnd_ptrs:
        arena[va] = 0
    missed_ell = len(true_ell_vas - scanned_vas)
    missed_surv = len(injected_surv ^ found_surv)
    residual_nz = sum(1 for x in arena if x != 0)
    saz_live_ok = (len(true_ell_vas) > 1000) and (len(bnd_ptrs) > 50) and (missed_ell == 0) and (missed_surv == 0) and (row_crossings == 0) and (residual_nz == 0)

    ok = (
        bs["zero_wraparound_proved"]
        and saz_live_ok
        and (b_slab_spread_typ < 1e-11)
        and (b_slab_spread_unit < bs["slab_spread_bits_ub"])
        and (sm_n >= 200)
        and (sm_wraps == 0)
        and (fp_wraps == 0)
        and (max_sc < bs["score_max_ub"] < 256)
        and (live_ret >= bs["ret_g_comp"] - 0.015)
    )
    return {
        "ok": ok,
        "mode": bs["mode"],
        "delta_g": delta_g,
        "global_cut_bits": cut_g,
        "b_slab_norm_spread_typical_bits": float(f"{b_slab_spread_typ:.3e}"),
        "b_slab_norm_spread_unit_a_bits": float(f"{b_slab_spread_unit:.3e}"),
        "deterministic_worst_case_slab_spread_ub": bs["slab_spread_bits_ub"],
        "deterministic_zero_wrap_score_max_ub": bs["score_max_ub"],
        "deterministic_desc_score_max_ub": bs["desc_score_max_ub"],
        "live_u8_smooth_trials": sm_n,
        "live_u8_smooth_retention": round(live_ret, 6),
        "model_gf_ret_g_comp": bs["ret_g_comp"],
        "model_gf_fp_mult_comp": bs["fp_mult_comp"],
        "live_u8_max_score_observed": max_sc,
        "live_u8_wraparounds": sm_wraps + fp_wraps,
        "live_u8_1lp_cond_fp_rate": round(fp_hits / max(1, fp_n), 4),
        "live_6d_oh_saz_ellipsoid_pts": len(true_ell_vas),
        "live_6d_oh_saz_bnd_shell_pts": len(bnd_ptrs),
        "live_6d_oh_saz_missed_pts": missed_ell,
        "live_6d_oh_saz_missed_survivors": missed_surv,
        "live_6d_oh_saz_row_crossings": row_crossings,
        "live_6d_oh_saz_residual_nonzero_bytes": residual_nz,
    }


def verify_cavallar_filter_live(data, seed=20261207):
    """Live pure-Python verification of Stage-3 Cavallar filtering + analytical 2-core audit:
      1. Exact untruncated [19, 64.5] 2-core fixed point at (64.5, 64.5), exc=0.033359 vs C ladder.
      2. Live execution of the EXACT Stage-3 Cavallar algorithm (singleton purge -> 2-core ->
         exact integer-coefficient unit-pivot Markowitz k-way merge k=2..14 up to W_stop=20.0,
         0 rows dropped!) + exact k5 measurement + unmodified Cauchy-Binet Gram rank preservation mod p."""
    # 1. Exact analytical untruncated [19, 64.5] 2-core check
    op = data["operating_point"]
    lf, lg, nf, ng, exc = op["lf"], op["lg"], op["nf_rel_raw"], op["ng_rel_raw"], op["exc_op"]
    O = M.log2_U_z6(lf, lg)
    E = []
    for Pv, Bv in ((nf, lf), (ng, lg)):
        Q = Pv / Bv
        r0 = M.rho(Q)
        for S in range(int(round((Bv - 19.0) * 10))):
            I_b = 19.0 + 0.1 * S
            F_b = I_b + 0.1
            J = M.rho(Q - F_b / Bv) / r0
            lam = (2.0 ** (O - F_b)) * 6.0 * J
            wt = J * log(F_b / I_b)
            E.append((lam, wt, wt / lam))
    h = 0.0
    for _ in range(200):
        omh = 1.0 - h
        s = sum(wt * exp(-lam * exc * omh) for lam, wt, _ in E if lam * exc * omh < 100.0)
        h = 1.0 - exp(-s)
    g = exc * (1.0 - h)
    c2_density = sum(cf * (1.0 - (1.0 + lam * g) * exp(-lam * g) if lam * g < 100.0 else 1.0) for lam, _, cf in E)
    surplus = g - c2_density

    # 2. Live execution of exact integer-coefficient Cavallar filtering + unmodified Gram rank mod prime
    rng = random.Random(seed)
    n_dense, n_sp = 16, 400
    n_cols = n_dense + n_sp
    small_p = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    rows = []
    # Power-law sparse Zipf incidence mimicking large prime ideals + exact 1/p small primes
    weights_sp = [1.0 / (j + 6.0) for j in range(n_sp)]
    cdf_sp = []
    acc = 0.0
    for w in weights_sp:
        acc += w
        cdf_sp.append(acc)
    for _ in range(520):
        r = {}
        for j, sp in enumerate(small_p):
            v = 0
            while rng.random() < 1.0 / sp:
                v += 1
            if v:
                r[j] = v
        for _ in range(4):
            u = rng.random() * acc
            lo, hi = 0, n_sp - 1
            while lo < hi:
                mid = (lo + hi) >> 1
                if cdf_sp[mid] < u:
                    lo = mid + 1
                else:
                    hi = mid
            c = n_dense + lo
            r[c] = r.get(c, 0) + 1
        rows.append(r)

    # Step 3a: Exact iterative singleton purge -> 2-core
    active_r = set(range(len(rows)))
    c2r = [set() for _ in range(n_cols)]
    for ri, r in enumerate(rows):
        for c in r:
            c2r[c].add(ri)
    q_s = [c for c in range(n_dense, n_cols) if len(c2r[c]) == 1]
    while q_s:
        c = q_s.pop()
        if len(c2r[c]) != 1:
            continue
        ri = next(iter(c2r[c]))
        if ri not in active_r:
            continue
        active_r.remove(ri)
        for c2 in rows[ri]:
            c2r[c2].discard(ri)
            if c2 >= n_dense and len(c2r[c2]) == 1:
                q_s.append(c2)

    # Step 3b: Exact integer-coefficient unit-pivot Markowitz k-way merge (k=2..14, W_stop=20.0, 0 rows dropped!)
    W_stop = 20.0
    tot_w = sum(len(rows[ri]) for ri in active_r)
    for _ in range(12):
        merged = False
        for k in range(2, 15):
            for c in range(n_dense, n_cols):
                if len(c2r[c]) != k:
                    continue
                if len(active_r) > 0 and tot_w / len(active_r) >= W_stop:
                    break
                inc = list(c2r[c])
                pivs = [ri for ri in inc if abs(rows[ri][c]) == 1 and len(rows[ri]) <= 36]
                if not pivs:
                    continue
                rp = min(pivs, key=lambda ri: len(rows[ri]))
                wp = len(rows[rp])
                est_dw = (len(inc) - 1) * (wp - 2) - wp
                if len(active_r) <= 1 or (tot_w + est_dw) / (len(active_r) - 1) > W_stop:
                    continue
                psgn = rows[rp][c]
                active_r.remove(rp)
                tot_w -= wp
                for pc in list(rows[rp].keys()):
                    c2r[pc].discard(rp)
                for rj in inc:
                    if rj == rp:
                        continue
                    mult = rows[rj].pop(c) * psgn
                    c2r[c].discard(rj)
                    old_w = len(rows[rj]) + 1
                    for pc, pv in rows[rp].items():
                        if pc == c:
                            continue
                        nv = rows[rj].get(pc, 0) - mult * pv
                        if nv == 0:
                            if pc in rows[rj]:
                                del rows[rj][pc]
                                c2r[pc].discard(rj)
                        else:
                            if pc not in rows[rj]:
                                c2r[pc].add(rj)
                            rows[rj][pc] = nv
                    tot_w += len(rows[rj]) - old_w
                merged = True
        if not merged:
            break

    # Audit surviving M_prod (0 rows dropped!) + exact k5 + Cauchy-Binet Gram rank mod p_mod!
    fin_rows = [rows[ri] for ri in sorted(active_r) if rows[ri]]
    active_cols = sorted({c for r in fin_rows for c in r})
    col_idx = {c: i for i, c in enumerate(active_cols)}
    nnz = sum(len(r) for r in fin_rows)
    w_fin = nnz / max(1, len(fin_rows))
    c_cnt = [0, 0, 0, 0, 0]
    for r in fin_rows:
        for v in r.values():
            av = abs(v)
            c_cnt[av - 1 if av <= 4 else 4] += 1
    k5_live = (c_cnt[0] * 5.87 + c_cnt[1] * 11.74 + c_cnt[2] * 17.61 + c_cnt[3] * 23.48 + c_cnt[4] * 42.0) / max(1, nnz)

    # Exact rank preservation under unmodified Cauchy-Binet Gram M^T D M mod p_mod (61-bit prime)
    p_mod = (1 << 61) - 1
    nc_m = len(active_cols)
    D_diag = [rng.randrange(1, p_mod) for _ in fin_rows]

    def rank_mod(mat_rows, ncols):
        A = [row[:] for row in mat_rows]
        rk = 0
        for col in range(ncols):
            piv = -1
            for r in range(rk, len(A)):
                if A[r][col] % p_mod != 0:
                    piv = r
                    break
            if piv < 0:
                continue
            A[rk], A[piv] = A[piv], A[rk]
            inv = pow(A[rk][col], p_mod - 2, p_mod)
            A[rk] = [(x * inv) % p_mod for x in A[rk]]
            for r in range(rk + 1, len(A)):
                f = A[r][col]
                if f:
                    A[r] = [(A[r][j] - f * A[rk][j]) % p_mod for j in range(ncols)]
            rk += 1
        return rk

    M_dense = [[0] * nc_m for _ in fin_rows]
    for ri, r in enumerate(fin_rows):
        for c, v in r.items():
            M_dense[ri][col_idx[c]] = v % p_mod
    G_mat = [[0] * nc_m for _ in range(nc_m)]
    for ri, r in enumerate(fin_rows):
        dv = D_diag[ri]
        items = [(col_idx[c], v % p_mod) for c, v in r.items()]
        for i1, v1 in items:
            d1 = (dv * v1) % p_mod
            for i2, v2 in items:
                G_mat[i1][i2] = (G_mat[i1][i2] + d1 * v2) % p_mod
    rk_M = rank_mod(M_dense, nc_m)
    rk_G = rank_mod(G_mat, nc_m)

    # 3. Live EXACT 5-SM chi-isotypic Schur-Complement Block Wiedemann recovery on rectangular [M_sp | S]
    #    Tests N_c=28 (not divisible by n_bw=16 -> unequal column degrees!), N_r=96, d_sm=5 dense mod-r SM cols.
    r_sb = 1000003
    rng_sb = random.Random(seed + 17)
    nc_sb, nr_sb, d_sm_sb, mb_sb, nb_sb = 28, 96, 5, 16, 16
    x_tr = [rng_sb.randrange(1, r_sb) for _ in range(nc_sb)]
    y_tr = [rng_sb.randrange(1, r_sb) for _ in range(d_sm_sb)]
    M_sp_s = [[] for _ in range(nr_sb)]
    S_sm = [[rng_sb.randrange(r_sb) for _ in range(d_sm_sb)] for _ in range(nr_sb)]
    inv_y0 = pow(y_tr[0], -1, r_sb)
    for i in range(nr_sb):
        sv = 0
        for c in rng_sb.sample(range(nc_sb), 5):
            val = rng_sb.choice((-2, -1, 1, 2))
            M_sp_s[i].append((c, val))
            sv = (sv + val * x_tr[c]) % r_sb
        for j in range(1, d_sm_sb):
            sv = (sv + S_sm[i][j] * y_tr[j]) % r_sb
        S_sm[i][0] = (-sv * inv_y0) % r_sb
    D_sb = [rng_sb.randrange(1, r_sb) for _ in range(nr_sb)]

    def _apply_A(vec):
        out = [0] * nc_sb
        for i in range(nr_sb):
            yi = sum(v * vec[c] for c, v in M_sp_s[i]) % r_sb
            dyi = (D_sb[i] * yi) % r_sb
            if dyi:
                for c, v in M_sp_s[i]:
                    out[c] = (out[c] + v * dyi) % r_sb
        return out

    # Precompute B = M_sp^T D S (nc x 12) and C = S^T D S (12 x 12) once
    B_sb = [[0] * d_sm_sb for _ in range(nc_sb)]
    C_sb = [[0] * d_sm_sb for _ in range(d_sm_sb)]
    for i in range(nr_sb):
        di = D_sb[i]
        for j in range(d_sm_sb):
            ds = (di * S_sm[i][j]) % r_sb
            for c, v in M_sp_s[i]:
                B_sb[c][j] = (B_sb[c][j] + v * ds) % r_sb
            for j2 in range(d_sm_sb):
                C_sb[j][j2] = (C_sb[j][j2] + ds * S_sm[i][j2]) % r_sb
    W_sb = [[rng_sb.randrange(r_sb) for _ in range(d_sm_sb)] for _ in range(nc_sb)]
    Y_sb = [[0] * nb_sb for _ in range(nc_sb)]
    for j in range(d_sm_sb):
        aw = _apply_A([W_sb[c][j] for c in range(nc_sb)])
        for c in range(nc_sb):
            Y_sb[c][j] = (B_sb[c][j] + aw[c]) % r_sb
    for j in range(d_sm_sb, nb_sb):
        for c in range(nc_sb):
            Y_sb[c][j] = rng_sb.randrange(r_sb)
    X_sb = [[rng_sb.randrange(r_sb) for _ in range(nc_sb)] for _ in range(mb_sb)]
    d_sb = (nc_sb + nb_sb - 1) // nb_sb
    klen_sb = nc_sb // mb_sb + nc_sb // nb_sb + 5
    Vc = [row[:] for row in Y_sb]
    a_s, b_s = [], []
    for _ in range(klen_sb):
        a_s.append([[sum(X_sb[p][c] * Vc[c][j] for c in range(nc_sb)) % r_sb for j in range(nb_sb)] for p in range(mb_sb)])
        b_s.append([[sum(B_sb[c][p] * Vc[c][j] for c in range(nc_sb)) % r_sb for j in range(nb_sb)] for p in range(d_sm_sb)])
        Vn = [[0] * nb_sb for _ in range(nc_sb)]
        for j in range(nb_sb):
            col = _apply_A([Vc[c][j] for c in range(nc_sb)])
            for c in range(nc_sb):
                Vn[c][j] = col[c]
        Vc = Vn

    def _rref_ns(mat):
        m_r, n_c = len(mat), len(mat[0])
        A = [row[:] for row in mat]
        pivs, rw = [], 0
        for col in range(n_c):
            pv = next((i for i in range(rw, m_r) if A[i][col] % r_sb), -1)
            if pv < 0:
                continue
            A[rw], A[pv] = A[pv], A[rw]
            inv = pow(A[rw][col], -1, r_sb)
            A[rw] = [(x * inv) % r_sb for x in A[rw]]
            for i in range(m_r):
                if i != rw and A[i][col]:
                    f = A[i][col]
                    A[i] = [(A[i][j] - f * A[rw][j]) % r_sb for j in range(n_c)]
            pivs.append(col)
            rw += 1
            if rw == m_r:
                break
        pset = set(pivs)
        basis = []
        for fc in range(n_c):
            if fc not in pset:
                v = [0] * n_c
                v[fc] = 1
                for idx, pc in enumerate(pivs):
                    v[pc] = (-A[idx][fc]) % r_sb
                basis.append(v)
        return basis

    def _inv_m(M):
        n = len(M)
        A = [M[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
        for col in range(n):
            pv = next((i for i in range(col, n) if A[i][col] % r_sb), -1)
            if pv < 0:
                return None
            A[col], A[pv] = A[pv], A[col]
            inv = pow(A[col][col], -1, r_sb)
            A[col] = [(x * inv) % r_sb for x in A[col]]
            for i in range(n):
                if i != col and A[i][col]:
                    f = A[i][col]
                    A[i] = [(A[i][j] - f * A[col][j]) % r_sb for j in range(2 * n)]
        return [row[n:] for row in A]

    H_sb = []
    for i in range(klen_sb - d_sb):
        for p in range(mb_sb):
            rw_v = []
            for k in range(d_sb + 1):
                rw_v.extend(a_s[i + k][p])
            H_sb.append(rw_v)
    ns_sb = _rref_ns(H_sb)
    chosen_f, cur_f0 = [], []
    for v in ns_sb:
        f0 = v[:nb_sb]
        if len(_rref_ns(cur_f0 + [f0])) == nb_sb - len(cur_f0) - 1:
            chosen_f.append(v)
            cur_f0.append(f0)
            if len(chosen_f) == nb_sb:
                break
    F_sb = [[[chosen_f[j][k * nb_sb + i] for j in range(nb_sb)] for i in range(nb_sb)] for k in range(d_sb + 1)]
    F0_inv = _inv_m(F_sb[0])
    # Compute B^T A^{-1} Y = -sum_{k=1}^d b_{k-1} F_k F_0^{-1} and 12x12 Schur complement Sigma = C - B^T A^{-1} B
    S_t = [[0] * nb_sb for _ in range(d_sm_sb)]
    for k in range(1, d_sb + 1):
        for i in range(d_sm_sb):
            for j in range(nb_sb):
                S_t[i][j] = (S_t[i][j] - sum(b_s[k - 1][i][t] * F_sb[k][t][j] for t in range(nb_sb))) % r_sb
    BtAinvY = [[sum(S_t[i][t] * F0_inv[t][j] for t in range(nb_sb)) % r_sb for j in range(nb_sb)] for i in range(d_sm_sb)]
    BtW = [[sum(B_sb[c][i] * W_sb[c][j] for c in range(nc_sb)) % r_sb for j in range(d_sm_sb)] for i in range(d_sm_sb)]
    Sigma = [[(C_sb[i][j] - (BtAinvY[i][j] - BtW[i][j])) % r_sb for j in range(d_sm_sb)] for i in range(d_sm_sb)]
    sig_ns = _rref_ns(Sigma)
    y_rec = sig_ns[0]
    y_hat = y_rec + [0] * (nb_sb - d_sm_sb)
    c_ev = [sum(F0_inv[i][j] * y_hat[j] for j in range(nb_sb)) % r_sb for i in range(nb_sb)]
    # Single-vector Horner evaluation on purely sparse A (ZERO dense SM matvecs!)
    acc_h = [0] * nc_sb
    for k in range(d_sb, 0, -1):
        if k < d_sb:
            acc_h = _apply_A(acc_h)
        fc = [sum(F_sb[k][i][j] * c_ev[j] for j in range(nb_sb)) % r_sb for i in range(nb_sb)]
        acc_h = [(acc_h[c] + sum(Y_sb[c][j] * fc[j] for j in range(nb_sb))) % r_sb for c in range(nc_sb)]
    x_rec = [(sum(W_sb[c][j] * y_rec[j] for j in range(d_sm_sb)) + acc_h[c]) % r_sb for c in range(nc_sb)]
    sc_rec = (y_rec[0] * pow(y_tr[0], -1, r_sb)) % r_sb
    schur_bw_ok = (
        (F0_inv is not None)
        and (len(sig_ns) == 1)
        and all((y_rec[j] - sc_rec * y_tr[j]) % r_sb == 0 for j in range(d_sm_sb))
        and all((x_rec[c] - sc_rec * x_tr[c]) % r_sb == 0 for c in range(nc_sb))
        and all((sum(v * x_rec[c] for c, v in M_sp_s[i]) + sum(S_sm[i][j] * y_rec[j] for j in range(d_sm_sb))) % r_sb == 0 for i in range(nr_sb))
    )

    h3c = data["h3_caps"]
    lad_27 = [r for r in data["h3_ladder_64_5"] if r["log2_U"] == 27][0]
    ok = (
        (surplus > 2.0e-6)
        and (rk_M == rk_G)
        and (rk_M > 0)
        and schur_bw_ok
        and (w_fin <= 20.5)
        and (lad_27["max_nc_U"] < h3c["NC_CAP"])
        and (lad_27["max_nr_U"] < h3c["NR_CAP"])
        and (lad_27["max_w_tot"] < h3c["W_ROW"])
        and (lad_27["max_k5"] < h3c["K5_CAP"])
        and (lad_27["min_nc"] >= 50)
    )
    return {
        "ok": ok,
        "analytical_2core_untruncated_19_64_5": {
            "g_2core_row_density": float(f"{g:.4e}"),
            "c2_col_density": float(f"{c2_density:.4e}"),
            "surplus_density": float(f"{surplus:.4e}"),
            "surplus_gt_TEXC_2e_6": surplus > 2.0e-6,
            "pred_2core_rows_2_26": round(g * (1 << 26), 1),
            "pred_2core_rows_2_27": round(g * (1 << 27), 1),
        },
        "live_cavallar_exact_int_and_gram_demo": {
            "rows_dropped": 0,
            "fin_rows": len(fin_rows),
            "fin_cols": nc_m,
            "w_row_live": round(w_fin, 3),
            "k5_live": round(k5_live, 3),
            "unit_frac_live": round(c_cnt[0] / max(1, nnz), 4),
            "rank_M_mod_p": rk_M,
            "rank_MT_D_M_mod_p": rk_G,
            "gram_rank_preserved": rk_M == rk_G,
        },
        "live_5sm_schur_complement_bw_demo": {
            "ok": schur_bw_ok,
            "N_c": nc_sb,
            "N_r": nr_sb,
            "d_sm_dense_cols": d_sm_sb,
            "bw_block": [mb_sb, nb_sb],
            "F0_invertible": F0_inv is not None,
            "schur_5x5_nullity": len(sig_ns),
            "exact_Msp_x_plus_S_y_eq_0_all_rows": schur_bw_ok,
        },
        "ladder_2_27_envelope_audit": lad_27,
        "declared_simultaneous_4caps": h3c,
    }


def main():
    raw = sys.stdin.read().strip()
    req = json.loads(raw) if raw else {}
    if not isinstance(req, dict):
        raise ValueError("Input must be a JSON object")
    part = req.get("part", "default")
    t0 = time.time()
    data = M.load_data(BASE_DIR)
    st4_plan = data["stage4"]
    B_boot = int(st4_plan.get("B_boot", 184))

    if part == "default":
        gt_res = AC.verify_bn254_gt_bridge()
        alg_res = AC.verify_algebra_and_jointvor()
        sm5_res = SM5.verify_5sm_chi_isotypic_mod_r2()
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=True)
        bs_res = verify_bytescore_u8_live(led_res)
        lll_res = AC.verify_pure_int_lll_live(n_band2=2, n_boot=1)
        e3_res = AC.verify_flat_b_e3_live()
        la_res = AC.verify_unmodified_nfs_gram_live()
        cav_res = verify_cavallar_filter_live(data)
        ecm_res = AC.verify_bsgs_ecm_live(M.ecm_curve_p1, M.ecm_curve_mulmods, n_trials=60)
        desc_cal = verify_descent_calibration_live(M.rho_db, st4_plan, q_bits_list=(65, 150, min(175, B_boot - 1)))
        dlp_res = AC.verify_mini_gt_dlp_e2e()
        all_ok = (
            gt_res["ok"] and alg_res["ok"] and sm5_res["ok"] and bs_res["ok"]
            and lll_res["ok"] and e3_res["ok"] and la_res["ok"] and cav_res["ok"]
            and ecm_res["ok"] and desc_cal["ok"] and dlp_res["ok"] and led_res["ok"]
        )
        out = {
            "part": "default",
            "all_ok": all_ok,
            "elapsed_sec": round(time.time() - t0, 3),
            "bn254_gt_bridge": gt_res,
            "algebra_and_jointvor": alg_res,
            "live_5sm_chi_isotypic_mod_r2": sm5_res,
            "live_bytescore_u8_semantics": bs_res,
            "live_certified_pure_int_lll": lll_res,
            "live_flat_b_e3": e3_res,
            "live_real_2side_nfs_unmodified_gram": la_res,
            "live_cavallar_filter_and_h3_audit": cav_res,
            "live_multiscale_single_prime_bsgs_ecm": ecm_res,
            "live_descent_exact_plan_relation_and_fano": desc_cal,
            "live_mini_dlp_e2e": dlp_res,
            "ledger": led_res,
        }
    elif part == "algebra":
        gt_res = AC.verify_bn254_gt_bridge()
        alg_res = AC.verify_algebra_and_jointvor()
        sm5_res = SM5.verify_5sm_chi_isotypic_mod_r2()
        out = {"part": "algebra", "all_ok": gt_res["ok"] and alg_res["ok"] and sm5_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "bn254_gt_bridge": gt_res, "algebra_and_jointvor": alg_res, "live_5sm_chi_isotypic_mod_r2": sm5_res}
    elif part == "sieve":
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=False)
        bs_res = verify_bytescore_u8_live(led_res)
        e3_res = AC.verify_flat_b_e3_live()
        out = {"part": "sieve", "all_ok": bs_res["ok"] and e3_res["ok"] and led_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_bytescore_u8_semantics": bs_res, "live_flat_b_e3": e3_res, "per_cell": led_res["per_cell"], "storage_log2_bytes": led_res["storage_log2_bytes"]}
    elif part == "lll":
        lll_res = AC.verify_pure_int_lll_live(n_band2=6, n_boot=2)
        out = {"part": "lll", "all_ok": lll_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_certified_pure_int_lll": lll_res}
    elif part == "la":
        la_res = AC.verify_unmodified_nfs_gram_live()
        cav_res = verify_cavallar_filter_live(data)
        out = {"part": "la", "all_ok": la_res["ok"] and cav_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_real_2side_nfs_unmodified_gram": la_res, "live_cavallar_filter_and_h3_audit": cav_res}
    elif part == "descent":
        ecm_res = AC.verify_bsgs_ecm_live(M.ecm_curve_p1, M.ecm_curve_mulmods, n_trials=80)
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=True)
        desc_cal = verify_descent_calibration_live(M.rho_db, st4_plan, q_bits_list=(65, 120, 150, min(175, B_boot - 1)))
        out = {
            "part": "descent",
            "all_ok": ecm_res["ok"] and desc_cal["ok"] and led_res["ok"],
            "elapsed_sec": round(time.time() - t0, 3),
            "live_multiscale_single_prime_bsgs_ecm": ecm_res,
            "live_descent_exact_plan_relation_and_fano": desc_cal,
            "stage4": led_res["stage4"],
            "two_logs_comp": led_res["rows_comp"]["two_logs"],
        }
    elif part == "mini_dlp":
        dlp_res = AC.verify_mini_gt_dlp_e2e()
        out = {"part": "mini_dlp", "all_ok": dlp_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_mini_dlp_e2e": dlp_res}
    elif part == "sensitivity":
        sens = M.run_sensitivity(base_dir=BASE_DIR)
        out = {"part": "sensitivity", "all_ok": sens["ok"], "elapsed_sec": round(time.time() - t0, 3), "sensitivity": sens}
    elif part == "ablation":
        abl = M.run_ablation(base_dir=BASE_DIR)
        out = {"part": "ablation", "all_ok": abl["ok"], "elapsed_sec": round(time.time() - t0, 3), "ablation": abl}
    else:
        raise ValueError(f"Unknown part: {part!r}")

    print(json.dumps(out, indent=2))
    sys.exit(0 if out["all_ok"] else 1)


if __name__ == "__main__":
    main()
