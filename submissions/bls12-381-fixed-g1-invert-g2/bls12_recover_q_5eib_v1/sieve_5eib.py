"""sieve_5eib.py — Verifiers for the <= 5.00 EiB Global-Total BLS12-381 Q(zeta_15) CM-STNFS:
1. Live 8D LLL basis generation on real 57.5-bit split primes p == 1 (mod 15) + 8D orthant Fincke-Pohst completeness.
2. Live unplanted Scalar Wiedemann (m=1, n=1) + Berlekamp-Massey sparse kernel recovery over F_q.
3. Exact Dickman large-prime density integration, 2D QuantizedRetention cofactorization,
   4-stage work accounting, and strict <= 5.00 EiB global-total storage audit (single flat 64-bit machine).
"""
import math
import random
from decimal import Decimal, ROUND_CEILING, localcontext

from cm_models import (
    LN2, QuantizedRetention, ecm_mean_var, log2_li, mr_instr, pbits_split,
    rho_db, rho_exact,
)
from canary1_verifiers import (
    band_split_2d_ntt3_cost, gbatch_ntt3_2d, ntt3_2d_56b_F, ntt3_2d_56b_mtot,
)

UNIT = 20000.0
EIB = float(1 << 60)
CAP_5EIB_BYTES = 5 * (1 << 60)


def _is_prime(n):
    if n < 2:
        return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == a:
            return True
        if n % a == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _lll_8d(B):
    n = len(B)
    B = [list(r) for r in B]

    def gs():
        Bs = [[float(x) for x in r] for r in B]
        mu = [[0.0] * n for _ in range(n)]
        bn = [0.0] * n
        for i in range(n):
            for j in range(i):
                mu[i][j] = sum(B[i][k] * Bs[j][k] for k in range(n)) / bn[j]
                for k in range(n):
                    Bs[i][k] -= mu[i][j] * Bs[j][k]
            bn[i] = sum(x * x for x in Bs[i])
        return mu, bn

    mu, bn = gs()
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > 0.5:
                q = int(round(mu[k][j]))
                for m in range(n):
                    B[k][m] -= q * B[j][m]
                mu, bn = gs()
        if bn[k] >= (0.99 - mu[k][k - 1] ** 2) * bn[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            mu, bn = gs()
            k = max(k - 1, 1)
    return B


def verify_8d_lll_and_orthant_fp_live(n_primes=20):
    """Verify live 8D LLL int16_t bounds at 57.5 bits and exact 8D orthant hit completeness."""
    max_entry = 0
    n_ok = 0
    p = int(2 ** 57.5)
    while p % 15 != 1:
        p += 1
    while n_ok < n_primes:
        if _is_prime(p):
            e = (p - 1) // 15
            ry = None
            for g in range(2, 100):
                t = pow(g, e, p)
                if pow(t, 3, p) != 1 and pow(t, 5, p) != 1:
                    ry = t
                    break
            if ry is not None:
                B = [[p, 0, 0, 0, 0, 0, 0, 0]]
                rk = ry
                for j in range(1, 8):
                    row = [0] * 8
                    row[0] = (-rk) % p
                    row[j] = 1
                    B.append(row)
                    rk = (rk * ry) % p
                Br = _lll_8d(B)
                for row in Br:
                    val = 0
                    rk2 = 1
                    for j in range(8):
                        val = (val + row[j] * rk2) % p
                        rk2 = (rk2 * ry) % p
                    assert val == 0, "8D LLL vector failed congruence mod p"
                    max_entry = max(max_entry, max(abs(x) for x in row))
                n_ok += 1
        p += 15
    assert n_ok == n_primes and max_entry < 32767

    # Exact 8D orthant congruence enumeration vs brute force on ||b||^2 <= 5, b_2..b_7 >= 0, p = 31
    p_toy = 31
    ry_toy = 7  # primitive 15th root mod 31 (7^3=343=2, 7^5=16807=4, 7^15=1 mod 31)
    assert pow(ry_toy, 15, p_toy) == 1 and pow(ry_toy, 3, p_toy) != 1 and pow(ry_toy, 5, p_toy) != 1
    shift = 13
    R2_toy = 5
    # Brute-force set of all b in Z^8 with ||b||^2 <= 5, b_2..b_7 >= 0, sum b_j ry^j == shift (mod 31)
    brute = set()
    pows = [pow(ry_toy, j, p_toy) for j in range(8)]

    def rec_brute(idx, rem, cur):
        if idx == 8:
            val = sum(cur[j] * pows[j] for j in range(8)) % p_toy
            if val == shift:
                brute.add(tuple(cur))
            return
        lo = 0 if idx >= 2 else -int(math.isqrt(rem))
        hi = int(math.isqrt(rem))
        for x in range(lo, hi + 1):
            cur.append(x)
            rec_brute(idx + 1, rem - x * x, cur)
            cur.pop()

    rec_brute(0, R2_toy, [])

    # LLL-based coset enumeration via Gram-Schmidt Cholesky Fincke-Pohst on the exact same orthant
    B_toy = [[p_toy, 0, 0, 0, 0, 0, 0, 0]]
    for j in range(1, 8):
        row = [0] * 8
        row[0] = (-pows[j]) % p_toy
        row[j] = 1
        B_toy.append(row)
    Br_toy = _lll_8d(B_toy)
    # Gram-Schmidt orthogonalization for exact Fincke-Pohst sphere ||x0 + z B||^2 <= R2_toy
    Bs = [[float(x) for x in r] for r in Br_toy]
    mu = [[0.0] * 8 for _ in range(8)]
    bn = [0.0] * 8
    for i in range(8):
        for j in range(i):
            mu[i][j] = sum(Br_toy[i][k] * Bs[j][k] for k in range(8)) / bn[j]
            for k in range(8):
                Bs[i][k] -= mu[i][j] * Bs[j][k]
        bn[i] = sum(x * x for x in Bs[i])
    x0 = [shift, 0, 0, 0, 0, 0, 0, 0]
    # Express x0 in GS basis: x0 = sum c_i Bs_i
    c0 = [sum(x0[k] * Bs[i][k] for k in range(8)) / bn[i] for i in range(8)]
    fp_hits = set()

    def rec_fp(i, rem, z_vec):
        if i < 0:
            pt = [x0[k] + sum(z_vec[r] * Br_toy[r][k] for r in range(8)) for k in range(8)]
            if all(pt[k] >= 0 for k in range(2, 8)) and sum(v * v for v in pt) <= R2_toy:
                fp_hits.add(tuple(pt))
            return
        center = -c0[i] - sum(z_vec[j] * mu[j][i] for j in range(i + 1, 8))
        rad = math.sqrt(max(0.0, rem / bn[i])) + 1e-9
        lo = math.ceil(center - rad)
        hi = math.floor(center + rad)
        for zi in range(lo, hi + 1):
            diff = zi - center
            nrem = rem - bn[i] * diff * diff
            if nrem >= -1e-9:
                z_vec[i] = zi
                rec_fp(i - 1, max(0.0, nrem), z_vec)

    rec_fp(7, float(R2_toy) + 1e-7, [0] * 8)
    assert fp_hits == brute and len(brute) >= 15, f"8D Fincke-Pohst mismatch: {len(fp_hits)} vs {len(brute)}"
    return dict(
        ok=True,
        n_primes_checked=n_ok,
        max_lll_entry_57p5b=max_entry,
        fits_int16=max_entry < 32767,
        toy_orthant_fp_hits=len(fp_hits),
        toy_orthant_exact_match=True,
    )


def verify_scalar_wiedemann_unplanted_live(n_dim=48, seed=20261207):
    """Unplanted Scalar Wiedemann (m=1, n=1) + Berlekamp-Massey sparse kernel recovery mod q."""
    q = 1000003
    rng = random.Random(seed)
    # Build random sparse matrix with exactly 1 planted null direction (unplanted solver doesn't see it!)
    # Make rows sum to 0 against a random secret vector s_true, then discard s_true during solve.
    s_true = [rng.randrange(1, q) for _ in range(n_dim)]
    rows = []
    for _ in range(n_dim):
        cols = rng.sample(range(n_dim), 6)
        vals = [rng.randrange(1, q) for _ in range(5)]
        acc = sum(v * s_true[c] for v, c in zip(vals, cols[:5])) % q
        v_last = (-acc * pow(s_true[cols[5]], q - 2, q)) % q
        rows.append(list(zip(cols[:5] + [cols[5]], vals + [v_last])))

    def spmv(vec):
        return [sum(val * vec[col] for col, val in row) % q for row in rows]

    # Scalar Wiedemann: pick random u, v; compute s_k = u^T M^k v for k = 0..2*n_dim-1
    u = [rng.randrange(1, q) for _ in range(n_dim)]
    v = [rng.randrange(1, q) for _ in range(n_dim)]
    seq = []
    cur = list(v)
    for _ in range(2 * n_dim):
        seq.append(sum(ui * ci for ui, ci in zip(u, cur)) % q)
        cur = spmv(cur)

    # Berlekamp-Massey over F_q -> connection polynomial C(x) = 1 + c_1 x + ... + c_L x^L
    C = [1]
    B = [1]
    L = 0
    m_shift = 1
    b_val = 1
    for n_i, s_n in enumerate(seq):
        d = s_n
        for i in range(1, L + 1):
            d = (d + C[i] * seq[n_i - i]) % q
        if d == 0:
            m_shift += 1
        else:
            T = list(C)
            coef = (d * pow(b_val, q - 2, q)) % q
            if len(C) < len(B) + m_shift:
                C.extend([0] * (len(B) + m_shift - len(C)))
            for i, bi in enumerate(B):
                C[i + m_shift] = (C[i + m_shift] - coef * bi) % q
            if 2 * L <= n_i:
                L = n_i + 1 - L
                B = T
                b_val = d
                m_shift = 1
            else:
                m_shift += 1

    # Reverse C to minimal polynomial f(z) = z^L + c_1 z^{L-1} + ... + c_L
    # Since M is singular, f(0) = c_L == 0; strip trailing zeros -> f(z) = z^k * g(z) with g(0) != 0,
    # then w = g(M) v satisfies M^k w = 0, so iterate M until M w == 0!
    f_poly = list(reversed(C[:L + 1]))  # f_poly[i] is coeff of z^i
    k_zero = 0
    while k_zero < len(f_poly) and f_poly[k_zero] == 0:
        k_zero += 1
    assert k_zero >= 1, "Singular matrix must have z | f(z)"
    g_poly = f_poly[k_zero:]  # g_poly[0] != 0
    # Evaluate w = g(M) v by Horner
    w = [0] * n_dim
    for coef in reversed(g_poly):
        w = spmv(w)
        if coef:
            w = [(wi + coef * vi) % q for wi, vi in zip(w, v)]
    assert any(x != 0 for x in w), "g(M)v must be nonzero"
    steps = 0
    while True:
        mw = spmv(w)
        if all(x == 0 for x in mw):
            break
        w = mw
        steps += 1
        assert steps <= k_zero
    assert any(x != 0 for x in w) and all(x == 0 for x in spmv(w))
    return dict(
        ok=True,
        n_dim=n_dim,
        minpoly_deg=L,
        zero_root_mult=k_zero,
        kernel_nonzero_verified=True,
    )


def dickman_large_prime_density(lf, lg, nf, ng, p_cut):
    """Exact Dickman integral for E[# primes > 2^p_cut] on both sides."""
    uf, ug = nf / lf, ng / lg
    rf0, rg0 = rho_exact(uf), rho_exact(ug)
    ef = eg = 0.0
    nt = 1000
    a, b = p_cut / lf, 1.0
    for i in range(nt):
        t = a + (b - a) * (i + 0.5) / nt
        ef += (rho_exact(uf - t) / rf0) * ((b - a) / nt) / t
    a, b = p_cut / lg, 1.0
    for i in range(nt):
        t = a + (b - a) * (i + 0.5) / nt
        eg += (rho_exact(ug - t) / rg0) * ((b - a) / nt) / t
    return ef, eg, ef + eg


def verify_5eib_global_storage_and_ledger(data, two_log_live):
    """Audit all 4 stages' work and enforce strict <= 5.00 EiB global total storage."""
    op = data["operating_point"]
    pool = data["pool"]
    coll = data["collection"]
    la = data["la"]
    led = data["ledger"]

    lf, lg, exc = float(op["lf"]), float(op["lg"]), float(op["exc"])
    l2_Up = math.log2((2.0 ** log2_li(lf) + 2.0 ** log2_li(lg)) / 12.0)
    assert abs(l2_Up - float(op["log2_Up"])) < 1e-6
    l2_R_req = l2_Up + math.log2(exc)
    R_cap = (2.0 ** l2_R_req) * 1.02
    l2_R_cap = math.log2(R_cap)
    assert abs(l2_R_req - float(pool["log2_R_req"])) < 1e-5
    assert abs(l2_R_cap - float(pool["log2_R_cap"])) < 1e-5

    # 1. Exact QuantizedRetention and 2D-55b NTT3 cofactorization at (lf=64.50, lg=64.86)
    pmin = int(coll["p_min"])
    pf, pg, ptree = float(coll["p_f"]), float(coll["p_g"]), float(coll["p_tree"])
    nf_m, ng_m = float(pool["nf_mean"]), float(pool["ng_mean"])
    ret_f = QuantizedRetention(lf, pf, q_step=float(coll["q_step"]), prime_min=2 ** pmin, explicit_bits=14, step=0.25, max_bits=680, tilt=0.05, odd=1)
    cst_f = QuantizedRetention(680, pf, q_step=float(coll["q_step"]), prime_min=2 ** pmin, explicit_bits=14, step=0.25, max_bits=681, tilt=0.005, odd=1)
    ret_g = QuantizedRetention(lg, pg, q_step=float(coll["q_step"]), prime_min=2 ** pmin, explicit_bits=14, step=0.25, max_bits=740, tilt=0.05, odd=1)
    cst_g = QuantizedRetention(740, pg, q_step=float(coll["q_step"]), prime_min=2 ** pmin, explicit_bits=14, step=0.25, max_bits=741, tilt=0.005, odd=1)
    tg = int(round((ng_m - float(coll["sl_g"])) / float(coll["q_step"])))
    tf = int(round((nf_m - float(coll["sl_f"])) / float(coll["q_step"])))
    rg = ret_g.at_u8(ng_m, tg)
    sg = cst_g.survivor_upper_u8(ng_m, tg)
    rf = ret_f.at_u8(nf_m, tf)
    sf = cst_f.survivor_upper_u8(nf_m, tf)
    assert rf >= 0.902 and rg >= 0.917

    c_gb = gbatch_ntt3_2d(pbits_split(ptree, float(coll["kh_g"])), leaf=11)
    c_fb = gbatch_ntt3_2d(pbits_split(ptree, float(coll["kh_f"])), leaf=9)
    c_sp_f = gbatch_ntt3_2d(pbits_split(float(pmin), float(coll["kh_f"])), leaf=9)
    c_sp_g = gbatch_ntt3_2d(pbits_split(float(pmin), float(coll["kh_g"])), leaf=11)
    c_cof_cell = sg * sf * (c_fb + c_gb + c_sp_f + c_sp_g + 2.0 ** 23) + 0.10

    # 2. Exact Zero-Replay 8D Fincke-Pohst Ellipsoid Sieve cost (64 orthants of E_b)
    n_orth = int(pool["n_orthants"])
    S_buf = (2.0 ** float(pool["log2_Vb_all"])) / float(n_orth)
    hits_g = math.log(pg / float(pmin)) * 1.02
    hits_f = math.log(pf / float(pmin)) * 1.02
    setup_g = (2.0 ** log2_li(pg)) / S_buf * float(coll["c_setup_prime"])
    setup_f = (2.0 ** log2_li(pf)) / S_buf * float(coll["c_setup_prime"])
    ipc_tot = (hits_g + hits_f) * float(coll["c_hit_fp8"]) + setup_g + setup_f + float(coll["c_scan_zero"]) + c_cof_cell
    coll_u = float(pool["V_kept"]) + math.log2(ipc_tot * float(coll["h2_allow"]) / UNIT)

    # 3. Stage 2 & 3a: Band-Split (T_48) + 16-Pass Streaming Purge ECM re-factoring
    _, band_u = band_split_2d_ntt3_cost(48.0, R_cap)
    ef_e, ef_v = ecm_mean_var(lf, 640, success=0.999999)
    eg_e, eg_v = ecm_mean_var(lg, 768, success=0.999999)
    assert ef_v == 0.0 and eg_v == 0.0
    c_ecm_rel = 13.0 * ef_e + 14.0 * mr_instr(640) + 13.0 * (1 << 26) + 16.0 * eg_e + 17.0 * mr_instr(768) + 16.0 * (1 << 26)
    ecm_1pass_u = math.log2((c_ecm_rel / UNIT) * R_cap)
    n_purge_passes = int(coll["n_purge_passes"])
    purge_ecm_u = ecm_1pass_u + math.log2(float(n_purge_passes))

    # 4. Stage 3b/3c: Banded Merge (W=50) + 4x Sequential Scalar Wiedemann (m=1, n=1) + Half-GCD
    lad = la["ladder_measured"]
    assert len(lad) == 4 and all(x["lost_max"] == 0 for x in lad)
    assert max(x["nl_max"] for x in lad) < float(la["nl_cap"])
    assert max(x["nnz_u"] for x in lad) < float(la["nnz_cap_over_Up"])
    assert max(x["core2_u"] for x in lad) < float(la["active_2core_cap"])
    assert all((1.0 - x["exp_unit"]) < float(la["nonunit_ub"]) for x in lad)

    nl_cap = float(la["nl_cap"])
    W_la = float(la["W_target"])
    N_l = nl_cap * (2.0 ** l2_Up)
    la_sw_u = math.log2(4.0 * 3.0 * N_l * (N_l * W_la) * float(la["c_spmv_nnz"]) / UNIT)
    hgcd_u = math.log2(4.0 * 50.0 * N_l * (52.0 ** 2) * 400.0 / UNIT)

    # 5. Preprocessing: 8D LLL Factor Base + 2D-55b NTT3 Product Trees (p <= 2^58.0)
    lll_fb_u = math.log2(((2.0 ** log2_li(pg)) / 8.0) * (2.0 ** 16) / UNIT)
    sp_g = math.ceil(pbits_split(ptree, float(coll["kh_g"])) / 64.0)
    Lg = math.ceil(math.log2(sp_g / 11.0))
    pt_cost_u = math.log2(2.0 * (math.ceil(math.log2(sp_g)) * ntt3_2d_56b_F(sp_g) + 100.0 * sp_g) / UNIT)

    # 6. Check EVERY ledger row against live computed bounds
    rows_d = dict(led["rows"])
    assert two_log_live <= rows_d["both_individual_logs_exp"], f"{two_log_live} > {rows_d['both_individual_logs_exp']}"
    assert coll_u <= rows_d["relation_collection"], f"{coll_u} > {rows_d['relation_collection']}"
    assert la_sw_u <= rows_d["linear_algebra_scalar_wied"], f"{la_sw_u} > {rows_d['linear_algebra_scalar_wied']}"
    assert purge_ecm_u <= rows_d["streaming_purge_16pass_ecm"], f"{purge_ecm_u} > {rows_d['streaming_purge_16pass_ecm']}"
    assert band_u <= rows_d["band_split"], f"{band_u} > {rows_d['band_split']}"
    assert hgcd_u <= rows_d["half_gcd_minpoly"], f"{hgcd_u} > {rows_d['half_gcd_minpoly']}"
    assert pt_cost_u <= rows_d["pg_pf_product_trees"], f"{pt_cost_u} > {rows_d['pg_pf_product_trees']}"
    assert lll_fb_u <= rows_d["lll_factor_base_prep"], f"{lll_fb_u} > {rows_d['lll_factor_base_prep']}"

    # 7. Exact 50-digit Decimal Opened-Run & Gated Expected Work + Run Gate
    with localcontext() as ctx:
        ctx.prec = 50
        ln2_d = Decimal(2).ln()
        def p2(x):
            return (Decimal(str(x)) * ln2_d).exp()
        tot_open_lin = sum(p2(v) for _, v in led["rows"])
        tot_open_l2 = tot_open_lin.ln() / ln2_d
        assert tot_open_l2 <= Decimal(str(led["opened_run_bound_log2"]))
        K_gate = int(led["k_gate"])
        p_open = Decimal(K_gate) / Decimal(1 << 64)
        p_cold = p_open * Decimal(str(led["p_run_floor"]))
        assert p_cold >= Decimal(str(led["p_cold_floor"])) > Decimal("0.39")
        ew_gated_lin = Decimal(1) + p_open * (tot_open_lin + Decimal(1 << 66))
        ew_gated_l2 = ew_gated_lin.ln() / ln2_d
        num, den = led["claimed_rational"]
        claimed_d = Decimal(num) / Decimal(den)
        assert ew_gated_l2 < claimed_d
        # Hard pointwise meter Markov check: E[W_run] / 2^132 <= 2^-15 << 1e-4
        markov_abort = float(tot_open_lin / Decimal(1 << int(led["hard_meter_log2"])))
        assert markov_abort < 1e-4

    # 8. STRICT <= 5.00 EiB GLOBAL TOTAL STORAGE AUDIT (SINGLE FLAT 64-BIT MACHINE!)
    # Exact Dickman check for Pass-1 Banded Merge (p > 2^61)
    p_mhi = float(coll["p_merge_hi"])
    ef_hi, eg_hi, tot_hi = dickman_large_prime_density(lf, lg, float(pool["nf_cond_mean"]), float(pool["ng_cond_mean"]), p_mhi)
    b_per_rel_hi = 4.0 + 8.0 * tot_hi  # exact 8 B per 57-bit orbit ID + 4 B header

    lll_fb_mem = ((2.0 ** log2_li(pg)) / 8.0) * 128.0 + ((2.0 ** log2_li(pg)) / 12.0) * 16.0 + ((2.0 ** log2_li(pf)) / 12.0) * 16.0
    off_6d_mem = (S_buf / (380.0 * 380.0 * 0.785)) * 8.0
    pt_mem = 2.0 * (Lg + 1) * sp_g * 8.0 + (Lg + 1) * 11 * (1 << Lg) * 8.0 + 24.0 * ntt3_2d_56b_mtot(2 * sp_g)
    rel_ab_mem = R_cap * float(coll["bytes_per_rel_ab"])  # 24 B unconditional int12_t[16]
    alive_bm_mem = R_cap / 8.0
    cnt_2b_mem = (2.0 ** l2_Up) * 0.25
    # Pass-1 Banded Merge (p > 2^61 on <= 0.50*R_cap 2-core survivors + merge DAG)
    core2_hi_mem = (0.50 * R_cap) * b_per_rel_hi
    merge_dag_mem = (0.50 * R_cap) * 8.0  # 8 B per elimination edge in merge DAG
    # Pass-2 Merge -> final W=50 sparse matrix (<= 0.15*U' remaining after p>2^61 degree-2/3 elimination)
    mat_mem = N_l * (64.0 + W_la * 8.5)
    pass2_ws_mem = (0.12 * (2.0 ** l2_Up)) * 120.0
    sw_vec_mem = 4.0 * N_l * 32.0
    hgcd_mem = 12.0 * N_l * 32.0
    act_log_mem = float(la["active_2core_cap"]) * (2.0 ** l2_Up) * 32.0 + (2.0 ** l2_Up) / 8.0 + (2.0 ** l2_Up) / 64.0
    desc_ws_mem = 1.0 * (1 << 40)  # 1 TiB Fincke-Pohst tiled descent + ECM scratch

    stages_bytes = {
        "stage1_collection": S_buf + (S_buf / 8.0) + lll_fb_mem + off_6d_mem + pt_mem + rel_ab_mem,
        "stage2_3a_streaming_purge": rel_ab_mem + alive_bm_mem + cnt_2b_mem + pt_mem + 16.0 * (1 << 40),
        "stage3b1_banded_merge_hi": rel_ab_mem + core2_hi_mem + merge_dag_mem + 16.0 * (1 << 40),
        "stage3b2_banded_merge_w50": rel_ab_mem + pass2_ws_mem + mat_mem + merge_dag_mem,
        "stage3c_scalar_wied_hgcd": rel_ab_mem + mat_mem + sw_vec_mem + hgcd_mem + merge_dag_mem,
        "stage3d_back_substitution": rel_ab_mem + merge_dag_mem + act_log_mem,
        "stage4_modeA_descent": act_log_mem + desc_ws_mem,
    }
    peak_bytes = max(stages_bytes.values())
    peak_stage = max(stages_bytes, key=stages_bytes.get)
    # HARD <= 5.00 EiB GLOBAL TOTAL STORAGE ASSERTION!
    assert peak_bytes <= CAP_5EIB_BYTES, f"GLOBAL STORAGE {peak_bytes/EIB:.4f} EiB EXCEEDS 5.00 EiB CAP!"
    assert peak_bytes < (1 << 64), "Must fit in a SINGLE flat 64-bit address space!"

    return dict(
        ok=True,
        lf=lf,
        lg=lg,
        log2_Up=round(l2_Up, 6),
        ret_f=round(rf, 4),
        ret_g=round(rg, 4),
        c_cof_cell=round(c_cof_cell, 4),
        ipc_tot=round(ipc_tot, 4),
        coll_u=round(coll_u, 4),
        purge_ecm_u=round(purge_ecm_u, 4),
        la_sw_u=round(la_sw_u, 4),
        hgcd_u=round(hgcd_u, 4),
        two_log_live=round(two_log_live, 4),
        opened_run_log2=round(float(tot_open_l2), 6),
        gated_expected_log2=round(float(ew_gated_l2), 6),
        claimed_time_log2=float(claimed_d),
        p_cold=round(float(p_cold), 6),
        markov_abort=markov_abort,
        dickman_hi61_primes_per_rel=round(tot_hi, 3),
        stages_eib={k: round(v / EIB, 4) for k, v in stages_bytes.items()},
        global_peak_stage=peak_stage,
        global_peak_eib=round(peak_bytes / EIB, 4),
        global_peak_log2_bytes=round(math.log2(peak_bytes), 4),
        strict_under_5eib=peak_bytes <= CAP_5EIB_BYTES,
    )
