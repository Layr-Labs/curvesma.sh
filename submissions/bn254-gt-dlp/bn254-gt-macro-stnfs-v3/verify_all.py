#!/usr/bin/env python3
"""
bn254-gt-macro-stnfs-v3: Pure-Stdlib JSON Stdin/Stdout Verifier Entrypoint.

Supported parts (JSON input on stdin, e.g. {"part":"default"}):
  - default     : Full first-principles 15-row ledger, <2^63 B storage check, BN254 GT bridge,
                  outward-rounded interval JointVor + unit_index1 proof, live Retention,
                  bit-exact kernels.c LLL (Band-2 [2^41,2^64.5] u128 + neg-ctrl + 254b Boot)
                  + exact Bareiss cert, flat-b E3 check, genuine 2-side Z[i] NFS unmodified
                  Cauchy-Binet Gram check, live BSGS Stage-2 Montgomery ECM check, live 150-200b
                  real BN254 special-q lattice & exact within-lattice Fano check, and mini DLP.
  - algebra     : Exact BN254 GT bridge, C_6 tower, Dedekind, outward-rounded interval JointVor
                  + Rouche + Fincke-Pohst unit_index1, CRT SM mod r^2, and NTT3 Garner CRT.
  - sieve       : Live Poisson Retention, flat-b linear additivity & E3 0-missed-hit check,
                  plus first-principles Stage-1/2 collection & init_256b_const/scan_128b_fast ledger.
  - lll         : Bit-exact Band-2 ([2^41,2^64) & [2^64,2^64.5] u128 + u64-trunc neg-ctrl)
                  & Boot (254b BN254) pure-int homotopy LLL + exact integer Bareiss cert.
  - la          : Real 2-side Z[i] NFS relation collection, unmodified 2-core (0 drops) & Cauchy-Binet Gram.
  - descent     : Live BSGS Montgomery ECM, live 150-200b real BN254 MONIC_M1 special-q lattices,
                  live exact-factored within-lattice Fano factor check & pure Cantelli Stage-4 DP.
  - mini_dlp    : Genuine end-to-end 2-side Z[i] NFS + unmodified Gram + dual-target descent DLP (g^x == z).
  - sensitivity : Eight targeted perturbations around the shipped claim (incl. C_t=54.5, c_od=6.0, adapt=1.25x).
  - ablation    : Independent 4-pillar ablation verifying every architectural pillar strictly improves the claim.
"""
import json
import math
import random
import sys
import time
from fractions import Fraction
from math import gcd, log2, pi, sqrt
from pathlib import Path

BASE_DIR = Path("/snapshot/files")
if not BASE_DIR.is_dir():
    BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import algebra_and_checks as AC
import model_bn254_macro as M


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


def verify_descent_calibration_live(rho_db_fn, seed=20261207):
    """Live pure-stdlib verification of Stage-4 descent premises:
      (A) Real BN254 MONIC_M1 special-q lattices all the way to 200 bits (150b, 175b, 200b):
          Minkowski-weighted qflt112_t LLL + exact mod-q check + yield/model >= 1.25x.
      (B) Direct EXACT-FACTORED within-lattice Fano factor Var(X|q)/E[X|q] across contiguous
          angular sectors on 12 real 2-side algebraic NFS special-q lattices (f=a^2+b^2, g=a^2+5*b^2),
          plus live exact-factored check on 3 real K_h O_h g_{M1} 12D special-q lattices!"""
    # Part A: Real BN254 150b, 175b, 200b MONIC_M1 g-side special-q lattices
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

    R_SAMP = 60.0
    vq = log2(pi**6 / 720.0) + 12.0 * log2(R_SAMP)
    rng_pt = random.Random(seed + 99)
    pts = []
    for _ in range(200):
        zv = [rng_pt.gauss(0.0, 1.0) for _ in range(12)]
        nz = sqrt(sum(v * v for v in zv))
        rad = R_SAMP * (rng_pt.random() ** (1.0 / 12.0))
        pts.append([round(v / nz * rad) for v in zv])

    bn_live = []
    for qb in (150, 175, 200):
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
        AC._homotopy_q112_lll(MW, split_col=1, shifts=(140, 80, 30, 0), max_swaps_stage=3000)
        B_m = [[int(sum(MW[i][k] * W_invT[k][j] for k in range(12))) for j in range(12)] for i in range(12)]
        div_ok = all(sum(B_m[i][j] * c_vec[j] for j in range(12)) % q == 0 for i in range(12))
        lq = log2(float(q))
        dr = (lq + vq - 88.3308) / 12.0
        Bc = max(55.0, qb - 8.0)
        nfs, ngs, ps = [], [], []
        for u in pts:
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
            ps.append(rho_db_fn(nf / Bc, nf) * rho_db_fn(ng_r / Bc, ng_r))
        mod_p = rho_db_fn((365.0 + 48 * dr) / Bc, 365.0 + 48 * dr) * rho_db_fn((460.0 + 12 * dr - lq) / Bc, 460.0 + 12 * dr - lq) * 0.45
        ratio = 0.683542 * (sum(ps) / len(ps)) / mod_p
        bn_live.append({
            "q_bits": qb, "div_ok": div_ok,
            "nf0": round(sum(nfs) / len(nfs) - 48.0 * dr, 2),
            "ng0": round(sum(ngs) / len(ngs) - 12.0 * dr + lq, 2),
            "yield_over_model": round(ratio, 3),
        })

    # Part B1: Direct exact-factored within-lattice Fano factor on 12 real 2-side NFS special-q lattices
    primes_s = AC._primes_upto(2500)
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
        if len(q_list) >= 12:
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
    cantelli_z = 3.0 / (mean_x + 3.0)

    # Part B2: Direct exact-factored within-lattice Fano factor on 3 real K_h O_h g_{M1} 12D lattices (u_test=5)
    zk_inv, mt = AC._build_oh_tensor()
    w_oh = [sum(3 * AC.W_COEFFS[m] * zk_inv[m][k] for m in range(6)) // 3 for k in range(6)]
    c_g0 = [2 * (1 if i == 0 else 0) + 6 * w_oh[i] for i in range(6)]
    def _oh_mul(a, b):
        out = [0] * 6
        for i in range(6):
            ai = a[i]
            if ai:
                mti = mt[i]
                for j in range(6):
                    bj = b[j]
                    if bj:
                        p = ai * bj
                        row = mti[j]
                        for k in range(6):
                            out[k] += p * row[k]
        return out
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
    kh_ideals = []
    for q in primes_s:
        if q < 100 or q > 400 or q == 3:
            continue
        yr = [y for y in range(q) if sum(AC.H_COEFFS[m] * pow(y, m, q) for m in range(7)) % q == 0]
        if not yr:
            continue
        y0 = yr[0]
        w0 = (-pow(y0, 5, q) + pow(y0, 4, q) - pow(y0, 2, q) - 2 * y0) % q
        rhs = (-(6 * w0 + 2)) % q
        if pow(rhs, (q - 1) // 2, q) != 1:
            continue
        r0 = next((x for x in range(1, q) if (x * x) % q == rhs), None)
        if r0 is None:
            continue
        inv3 = pow(3, q - 2, q)
        zk_q = [(sum(AC.ZK_NUM[k][m] * pow(y0, m, q) for m in range(6)) * inv3) % q for k in range(6)]
        cv = [(r0 * v) % q for v in zk_q] + [(-v) % q for v in zk_q]
        if cv[0] % q == 0:
            continue
        inv0 = pow(cv[0], q - 2, q)
        kh_ideals.append((q, [(v * inv0) % q for v in cv]))
        if len(kh_ideals) >= 3:
            break
    ancs = []
    for i in range(6):
        for j in range(i + 1, 6):
            for s2 in (-1, 1):
                v = [0] * 6; v[i] = 1; v[j] = s2
                ancs.append(tuple(v))
    tails = []
    for i in range(6):
        for j in range(i + 1, 6):
            for s1 in (-1, 1):
                for s2 in (-1, 1):
                    v = [0] * 6; v[i] = s1; v[j] = s2
                    tails.append(tuple(v))
    kh_fanos, kh_means, kh_z0, kh_zt = [], [], 0, 0
    for q, cv in kh_ideals:
        M_mat = [[0] * 12 for _ in range(12)]
        M_mat[0][0] = q
        for j in range(1, 12):
            M_mat[j][0] = (-cv[j]) % q; M_mat[j][j] = 1
        MW = [[sum(M_mat[i][k] * W_mink[j][k] for k in range(12)) for j in range(12)] for i in range(12)]
        AC._homotopy_q112_lll(MW, split_col=1, shifts=(0,), max_swaps_stage=1000)
        B_m = [[int(sum(MW[i][k] * W_invT[k][j] for k in range(12))) for j in range(12)] for i in range(12)]
        cnts = []
        for anc in ancs:
            c = 0
            for tl in tails:
                u = anc + tl
                if gcd(*u) != 1:
                    continue
                ab = [sum(u[i] * B_m[i][j] for i in range(12)) for j in range(12)]
                a, b = ab[:6], ab[6:]
                if all(x == 0 for x in a) or all(x == 0 for x in b):
                    continue
                ng = _oh_norm([x + y for x, y in zip(_oh_mul(c_g0, _oh_mul(a, a)), _oh_mul(b, b))])
                if ng % q == 0 and _max_pf(ng // q, 2000) <= 2000:
                    c += 1
            cnts.append(c)
            kh_zt += 1
            if c == 0:
                kh_z0 += 1
        m_c = sum(cnts) / len(cnts)
        v_c = sum((x - m_c) ** 2 for x in cnts) / (len(cnts) - 1)
        kh_fanos.append(v_c / m_c)
        kh_means.append(m_c)
    kh_mean_fano = sum(kh_fanos) / len(kh_fanos)
    kh_max_fano = max(kh_fanos)
    ok_all = (
        all(r["div_ok"] and r["yield_over_model"] >= 1.25 for r in bn_live)
        and (mean_fano < 1.5) and (max_fano < 3.0) and (emp_z <= cantelli_z)
        and (kh_mean_fano < 2.0) and (kh_max_fano < 3.0)
    )
    return {
        "ok": ok_all,
        "bn254_150_to_200b_live": bn_live,
        "exact_2side_nfs_fano_live": {
            "ideals": len(q_list),
            "contiguous_sectors_per_ideal": 32,
            "mean_X_sector": round(mean_x, 2),
            "mean_fano_var_over_mean": round(mean_fano, 3),
            "max_fano_var_over_mean": round(max_fano, 3),
            "model_c_od_cap": 3.0,
            "emp_zero_sector_rate": round(emp_z, 5),
            "cantelli_zero_bound_at_mean": round(cantelli_z, 4),
        },
        "exact_kh_gm1_12d_fano_live": {
            "ideals": len(kh_ideals),
            "contiguous_blocks_per_ideal": len(ancs),
            "mean_X_block": round(sum(kh_means) / len(kh_means), 2),
            "mean_fano_var_over_mean": round(kh_mean_fano, 3),
            "max_fano_var_over_mean": round(kh_max_fano, 3),
            "model_c_od_cap": 3.0,
            "emp_zero_blocks": f"{kh_z0}/{kh_zt}",
        },
    }


def main():
    raw = sys.stdin.read().strip()
    req = json.loads(raw) if raw else {}
    if not isinstance(req, dict):
        raise ValueError("Input must be a JSON object")
    part = req.get("part", "default")
    t0 = time.time()

    if part == "default":
        gt_res = AC.verify_bn254_gt_bridge()
        alg_res = AC.verify_algebra_and_jointvor()
        ret_g = M.verify_live_retention(B_b=64.5, nb=460.0, sl_eff=80.5)
        lll_res = AC.verify_pure_int_lll_live(n_band2=4, n_boot=2)
        e3_res = AC.verify_flat_b_e3_live()
        la_res = AC.verify_unmodified_nfs_gram_live()
        ecm_res = AC.verify_bsgs_ecm_live(M.ecm_curve_p1, M.ecm_curve_mulmods, n_trials=40)
        desc_cal = verify_descent_calibration_live(M.rho_db)
        dlp_res = AC.verify_mini_gt_dlp_e2e()
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=True)
        all_ok = (
            gt_res["ok"] and alg_res["ok"] and (ret_g >= 0.987)
            and lll_res["ok"] and e3_res["ok"] and la_res["ok"]
            and ecm_res["ok"] and desc_cal["ok"] and dlp_res["ok"] and led_res["ok"]
        )
        out = {
            "part": "default",
            "all_ok": all_ok,
            "elapsed_sec": round(time.time() - t0, 3),
            "bn254_gt_bridge": gt_res,
            "algebra_and_jointvor": alg_res,
            "live_retention_g": round(ret_g, 6),
            "live_certified_pure_int_lll": lll_res,
            "live_flat_b_e3": e3_res,
            "live_real_2side_nfs_unmodified_gram": la_res,
            "live_bsgs_montgomery_ecm": ecm_res,
            "live_descent_200b_and_fano": desc_cal,
            "live_mini_dlp_e2e": dlp_res,
            "ledger": led_res,
        }
    elif part == "algebra":
        gt_res = AC.verify_bn254_gt_bridge()
        alg_res = AC.verify_algebra_and_jointvor()
        out = {"part": "algebra", "all_ok": gt_res["ok"] and alg_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "bn254_gt_bridge": gt_res, "algebra_and_jointvor": alg_res}
    elif part == "sieve":
        ret_g = M.verify_live_retention(B_b=64.5, nb=460.0, sl_eff=80.5)
        e3_res = AC.verify_flat_b_e3_live()
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=False)
        out = {"part": "sieve", "all_ok": (ret_g >= 0.987) and e3_res["ok"] and led_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_retention_g": round(ret_g, 6), "live_flat_b_e3": e3_res, "per_cell": led_res["per_cell"], "storage_log2_bytes": led_res["storage_log2_bytes"]}
    elif part == "lll":
        lll_res = AC.verify_pure_int_lll_live(n_band2=8, n_boot=3)
        out = {"part": "lll", "all_ok": lll_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_certified_pure_int_lll": lll_res}
    elif part == "la":
        la_res = AC.verify_unmodified_nfs_gram_live()
        out = {"part": "la", "all_ok": la_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_real_2side_nfs_unmodified_gram": la_res}
    elif part == "descent":
        ecm_res = AC.verify_bsgs_ecm_live(M.ecm_curve_p1, M.ecm_curve_mulmods, n_trials=60)
        desc_cal = verify_descent_calibration_live(M.rho_db)
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=True)
        out = {
            "part": "descent",
            "all_ok": ecm_res["ok"] and desc_cal["ok"] and led_res["ok"],
            "elapsed_sec": round(time.time() - t0, 3),
            "live_bsgs_montgomery_ecm": ecm_res,
            "live_descent_200b_and_fano": desc_cal,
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
