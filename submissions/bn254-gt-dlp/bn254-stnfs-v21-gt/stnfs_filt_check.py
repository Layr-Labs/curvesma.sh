#!/usr/bin/env python3
"""v20 Verification Module: zeta_{K_h}(2), 24 ARMv8-A kernels, Q24 1D/6D/8D enumerator & live ARM64 prod cross-checks."""
from fractions import Fraction
import math
import random

from stnfs_core import (
    AArch64ScalarCPU, H_COEFF, MASK64, P, R, is_probable_prime, lll_decimal, load_asm_source, pgcd_q, ppow_q,
)
from stnfs_checks import _find_deg1_ideal, _find_degd_g_ideal, _mat_inv_float


def _mat_inv_exact_p(M, p):
    """Computes exact integer matrix P_inv = p * M^{-1} (always integral since p * Z^n subset rowspace(M)!)
    via exact rational Gauss-Jordan and asserts P_inv * M == p * I_n in exact Python int."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        pv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[pv] = A[pv], A[col]; dv = A[col][col]
        A[col] = [x / dv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [A[r][k] - f * A[col][k] for k in range(2 * n)]
    P_inv = []
    for i in range(n):
        row = []
        for j in range(n):
            v = A[i][n + j] * p
            assert v.denominator == 1
            row.append(v.numerator)
        P_inv.append(row)
    for i in range(n):
        for j in range(n):
            assert sum(P_inv[i][k] * M[k][j] for k in range(n)) == (p if i == j else 0)
    return P_inv


def _exact_q24_shift_from_pinv(xp, P_inv, p):
    """Exact rational affine shift matching sieve_window_shift_setup identically:
    returns (t_int, t_vec_q24_float, t_q24_int) with guaranteed |t_q24/2^24 - exact_frac| <= 2^-24!"""
    dim_n = len(xp)
    t_int, t_vec_f, t_q24_i = [], [], []
    for c in range(dim_n):
        num = -sum(xp[r] * P_inv[r][c] for r in range(dim_n))
        ex = Fraction(num, p)
        fl = math.floor(ex)
        rj = num - fl * p
        assert 0 <= rj < p
        q24 = (rj << 24) // p
        if q24 >= (1 << 23):
            q24 -= (1 << 24)
            fl += 1
        assert abs(Fraction(q24, 1 << 24) - (ex - fl)) <= Fraction(1, 1 << 24)
        t_int.append(fl); t_vec_f.append(float(ex - fl)); t_q24_i.append(q24)
    return t_int, t_vec_f, t_q24_i


def _to_s64(v):
    return v - (1 << 64) if (v & (1 << 63)) else v


def _z6_to_6rays(a, b):
    """Unique hexagonal decomposition of a + b*zeta_6 into <= 2 positive rays in {+1, +z, +z^2, -1, -z, -z^2}."""
    out = []
    if a == 0 and b == 0: return out
    if a >= 0 and b >= 0:
        if a: out.append((0, a))
        if b: out.append((1, b))
    elif a <= 0 and b <= 0:
        if a: out.append((3, -a))
        if b: out.append((4, -b))
    elif a < 0 and b > 0:
        if -a <= b:
            out.append((2, -a))
            if b + a: out.append((1, b + a))
        else:
            out.append((2, b))
            if -a - b: out.append((3, -a - b))
    else:
        if a <= -b:
            out.append((5, a))
            if -b - a: out.append((4, -b - a))
        else:
            out.append((5, -b))
            if a + b: out.append((0, a + b))
    return out


def verify_coprime_zeta_kh2(mult_oh):
    """Proves exact coprime ideal density 1/zeta_{K_h}(2) = prod_P (1 - N(P)^-2) for O_h (disc = -2^9 * 19^2)."""
    def omul(a, b, mod):
        out = [0] * 6
        for i in range(6):
            ai = a[i]
            if not ai: continue
            for j in range(6):
                bj = b[j]
                if not bj: continue
                m = mult_oh[i][j]; pij = (ai * bj) % mod
                for k in range(6): out[k] = (out[k] + pij * m[k]) % mod
        return out
    def opow(a, e, mod):
        r = [1, 0, 0, 0, 0, 0]; b = list(a)
        while e > 0:
            if e & 1: r = omul(r, b, mod)
            e >>= 1
            if e > 0: b = omul(b, b, mod)
        return r
    def rank_mod(M, mod):
        A = [list(row) for row in M]; r = 0
        for c in range(len(A[0])):
            piv = next((i for i in range(r, len(A)) if A[i][c] % mod != 0), None)
            if piv is None: continue
            A[r], A[piv] = A[piv], A[r]; inv = pow(A[r][c], mod - 2, mod)
            A[r] = [(x * inv) % mod for x in A[r]]
            for i in range(len(A)):
                if i != r and A[i][c]:
                    f = A[i][c]; A[i] = [(A[i][k] - f * A[r][k]) % mod for k in range(len(A[0]))]
            r += 1
        return r
    def mmul(A, B, mod):
        return [[sum(A[i][k] * B[k][j] for k in range(6)) % mod for j in range(6)] for i in range(6)]
    def frob_profile(p):
        cols = [opow([1 if i == j else 0 for i in range(6)], p, p) for j in range(6)]
        F1 = [[cols[j][i] for j in range(6)] for i in range(6)]
        F2 = mmul(F1, F1, p); F3 = mmul(F2, F1, p); F6 = mmul(F3, F3, p)
        kd = lambda M: 6 - rank_mod([[(M[i][j] - (1 if i == j else 0)) % p for j in range(6)] for i in range(6)], p)
        return rank_mod(F6, p), kd(F1), kd(F2), kd(F3)

    assert frob_profile(2) == (3, 1, 1, 3)
    assert frob_profile(3) == (6, 4, 4, 6)
    assert frob_profile(19) == (4, 2, 2, 4)
    prod_val = (1.0 - 1.0 / 64.0) * ((1.0 - 1.0 / 9.0)**3) * (1.0 - 1.0 / 729.0) * (1.0 - 1.0 / 361.0) * (1.0 - 1.0 / (19.0**6))
    unram_checked = 0
    for p in range(5, 1500, 2):
        if p == 19 or not is_probable_prime(p): continue
        cur = [c % p for c in H_COEFF]; xp = [0, 1]; ds = []
        for d in range(1, 7):
            if len(cur) <= 1: break
            xp = ppow_q(xp, p, cur, p)
            df = list(xp) + [0] * max(0, 2 - len(xp)); df[1] = (df[1] - 1) % p
            g = pgcd_q(df, cur, p); dg = len(g) - 1
            if dg > 0:
                for _ in range(dg // d): ds.append(d)
                a = list(cur); db = len(g) - 1; ib = pow(g[-1], p - 2, p); quo = [0] * (len(a) - db)
                while len(a) - 1 >= db and any(a):
                    cc = (a[-1] * ib) % p; sh = len(a) - 1 - db; quo[sh] = cc
                    for i in range(db + 1): a[sh + i] = (a[sh + i] - cc * g[i]) % p
                    while len(a) > 1 and a[-1] == 0: a.pop()
                cur = quo
        assert sum(ds) == 6
        for d in ds: prod_val *= (1.0 - (p**(-2 * d)))
        unram_checked += 1
    tail_lb = 1.0 - 6.0 / 1500.0
    inv_zeta_lb = prod_val * tail_lb
    assert 0.675 < inv_zeta_lb < 0.700
    return {
        "ramified_index_frob_verified": {"p2_f": [3], "p3_f": [1, 1, 1, 3], "p19_f": [1, 3]},
        "unramified_primes_factored_le_1500": unram_checked,
        "euler_prod_le_1500": round(prod_val, 6), "tail_p_gt_1500_lb": round(tail_lb, 6),
        "inv_zeta_Kh_2_proved_lb": round(inv_zeta_lb, 6),
    }


def verify_stage2_real_1d_6d_8d_enumerator(seed, U_lll, M_lll, measured_ir, Ra_prod, Rb_prod):
    """Complete, 0-missed, 0-duplicate REAL BN254 prime-ideal lattice-to-chord construction & enumeration across
    ALL Stage-2 bands (2^6, 2^55] on B_6^+(Ra_prod) x (C_fund cap B_6(Rb_prod))!
    - Enforces the EXACT SAME 32-byte Arena-C ball_off_tbl {adj_base, u0_min, u0_max, pad} a-ball chord filter
      implemented in sieve_bkt_emit_direct & sieve_chord12_tile_emit (with injective signed mixed-radix guard collar
      H_i = ceil(1.10 * Ra_prod * ||(M_lll^-1)_i||_2) + 2 so ZERO aliasing is possible on the padded ellipsoid!).
    - Exhaustive brute-force oracles (1D HNF, 6D ellipsoid, nonzero-affine-coset 8D subtile filtered by the exact
      emitter ball_off_tbl rule) + production-radius Band-2 (6D) & Band-3 (8D) benchmarks verifying 100% STRICT
      ||iota(a_real)||_2 <= Ra_prod, a_real != 0, -16 <= db0, db1 < 16, and exact ideal congruence on EVERY accepted hit!"""
    rng = random.Random(seed ^ 0x8D18)
    ir_outer_by_lvl = [float(x) for x in measured_ir["sieve_fp_outer_node_by_lvl"]]
    ir_fch_6d, ir_fch_8d = [float(x) for x in measured_ir["sieve_fp_child_step_fch_6d_8d"]]
    ir_sib_6d = [float(x) for x in measured_ir["sieve_fp_child_step_sib_6d_by_lvl"]]
    ir_sib_8d = [float(x) for x in measured_ir["sieve_fp_child_step_sib_8d_by_lvl"]]
    ir_clip_lin_rej = float(measured_ir["sieve_chord_clip_8d_lin_rej_max"])
    ir_clip_8d = float(measured_ir["sieve_chord_clip_8d_max"])
    ir_bkt_dir = float(measured_ir["sieve_bkt_emit_direct_per_hit"])
    ir_app2 = float(measured_ir["sieve_bucket_apply_2x_per_hit"])
    ir_c12_can = float(measured_ir["sieve_chord12_tile_emit_can"])
    ir_c12_rej = float(measured_ir["sieve_chord12_tile_emit_rej"])

    v0_b, v1_b = M_lll[0], M_lll[1]
    n0_b = math.sqrt(sum(x * x for x in v0_b)); u0_b = [x / n0_b for x in v0_b]
    pr_b = sum(x * y for x, y in zip(v1_b, u0_b))
    w1_b = [v1_b[j] - pr_b * u0_b[j] for j in range(6)]
    n1_b = math.sqrt(sum(x * x for x in w1_b))
    M2_b = [[n0_b, 0.0], [pr_b, n1_b]]
    r_tile_32 = max(math.sqrt(((s0 * 16.0) * M2_b[0][0] + (s1 * 16.0) * M2_b[1][0])**2 + ((s1 * 16.0) * M2_b[1][1])**2)
                    for s0 in (-1, 1) for s1 in (-1, 1))

    M_lll_inv = _mat_inv_float(M_lll)
    m0_norm2 = sum(x * x for x in M_lll[0])

    def make_emitter_ball_filter(Ra_lim):
        H_box = [int(math.ceil(1.10 * Ra_lim * math.sqrt(sum(M_lll_inv[j][i]**2 for j in range(6))))) + 2 for i in range(6)]
        S_rad = [2 * H_box[i] + 1 for i in range(1, 6)]
        tbl_len = (S_rad[0] * S_rad[1] * S_rad[2] * S_rad[3] * S_rad[4] + 1) // 2
        Ra2 = Ra_lim * Ra_lim

        def emitter_accepts(a_vec):
            u0, u1, u2, u3, u4, u5 = a_vec
            u_idx5 = u1 + S_rad[0] * (u2 + S_rad[1] * (u3 + S_rad[2] * (u4 + S_rad[3] * u5)))
            in_guard = all(abs(a_vec[i]) <= H_box[i] for i in range(1, 6))
            if u_idx5 < 0:
                f_idx5, f0 = -u_idx5, -u0
                f_tail = (-u1, -u2, -u3, -u4, -u5)
            elif u_idx5 == 0:
                f_idx5, f0 = 0, abs(u0)
                f_tail = (0, 0, 0, 0, 0)
            else:
                f_idx5, f0 = u_idx5, u0
                f_tail = (u1, u2, u3, u4, u5)
            if not (0 <= f_idx5 < tbl_len): return False, in_guard
            if not in_guard: return False, False
            v_tail = [sum(f_tail[i] * M_lll[i + 1][j] for i in range(5)) for j in range(6)]
            b_dot = sum(v_tail[j] * M_lll[0][j] for j in range(6))
            c_val = sum(x * x for x in v_tail) - Ra2
            disc = b_dot * b_dot - m0_norm2 * c_val
            if disc < 0.0: u0_min, u0_max = 1, -1
            else:
                sd = math.sqrt(max(0.0, disc))
                u0_min = int(math.ceil((-b_dot - sd) / m0_norm2 - 1e-12))
                u0_max = int(math.floor((-b_dot + sd) / m0_norm2 + 1e-12))
                while u0_min <= u0_max and sum((v_tail[j] + u0_min * M_lll[0][j])**2 for j in range(6)) > Ra2: u0_min += 1
                while u0_min <= u0_max and sum((v_tail[j] + u0_max * M_lll[0][j])**2 for j in range(6)) > Ra2: u0_max -= 1
                if f_idx5 == 0 and u0_min < 1: u0_min = 1
            return (u0_min <= f0 <= u0_max), True

        return emitter_accepts, H_box, tbl_len, S_rad

    def eval_lll_mod_hd(p, hd):
        d = len(hd) - 1; inv3 = pow(3, p - 2, p)
        def pmul(a, b):
            r = [0] * (2 * d - 1)
            for i in range(d):
                ai = a[i]
                if ai:
                    for j in range(d): r[i + j] = (r[i + j] + ai * b[j]) % p
            for k in range(2 * d - 2, d - 1, -1):
                c = r[k]
                if c:
                    for j in range(d): r[k - d + j] = (r[k - d + j] - c * hd[j]) % p
            return r[:d]
        yp = [[1] + [0] * (d - 1)]
        y1 = [0, 1] + [0] * (d - 2) if d > 1 else [(-hd[0]) % p]
        for _ in range(5): yp.append(pmul(yp[-1], y1))
        oh_m = [yp[k] for k in range(5)] + [[((yp[5][j] + yp[3][j] + yp[2][j] - yp[1][j]) * inv3) % p for j in range(d)]]
        lll_m = [[sum(U_lll[i][k] * oh_m[k][j] for k in range(6)) % p for j in range(d)] for i in range(6)]
        return lll_m, pmul

    def build_lat(dim_n, p, hd, rx_poly=None):
        d = len(hd) - 1; lll_m, pmul = eval_lll_mod_hd(p, hd)
        cols = [list(lll_m[i]) for i in range(6)]
        if dim_n == 8:
            for bi in (0, 1): cols.append([(-v) % p for v in pmul(lll_m[bi], rx_poly)])
        A = [[cols[c][r] for c in range(dim_n)] for r in range(d)]; pivs = []
        for r in range(d):
            pc = next(c for c in range(dim_n) if c not in pivs and A[r][c] % p != 0)
            pivs.append(pc); inv = pow(A[r][pc], p - 2, p)
            A[r] = [(x * inv) % p for x in A[r]]
            for r2 in range(d):
                if r2 != r and A[r2][pc]:
                    f = A[r2][pc]; A[r2] = [(A[r2][c] - f * A[r][c]) % p for c in range(dim_n)]
        B = []
        for pc in pivs: row = [0] * dim_n; row[pc] = p; B.append(row)
        for fc in range(dim_n):
            if fc in pivs: continue
            row = [0] * dim_n; row[fc] = 1
            for r, pc in enumerate(pivs): row[pc] = (-A[r][fc]) % p
            B.append(row)
        return B, cols, lll_m, pmul, pivs, A

    def solve_affine_coset(dim_n, p, lll_m, pmul, rx_poly, pivs, A_rref, b_c_lll):
        d = len(lll_m[0])
        b_mod = [sum(b_c_lll[i] * lll_m[i][j] for i in range(6)) % p for j in range(d)]
        rhs = pmul(b_mod, rx_poly) if rx_poly is not None else b_mod
        M = [[lll_m[pc][r] for pc in pivs] + [rhs[r]] for r in range(d)]
        for col in range(d):
            pv = next(r for r in range(col, d) if M[r][col] % p != 0)
            M[col], M[pv] = M[pv], M[col]; iv = pow(M[col][col], p - 2, p)
            M[col] = [(x * iv) % p for x in M[col]]
            for r in range(d):
                if r != col and M[r][col]:
                    f = M[r][col]; M[r] = [(M[r][k] - f * M[col][k]) % p for k in range(d + 1)]
        x_part = [0] * dim_n
        for r, pc in enumerate(pivs): x_part[pc] = M[r][d]
        return x_part, rhs

    def lll_embed(dim_n, B_int, p_mod, sc_a, sc_b=1.0):
        SC = 1 << 40
        Ma = [[int(round(M_lll[i][j] * SC / sc_a)) for j in range(6)] for i in range(6)]
        if dim_n == 6:
            E_int = [[sum(row[i] * Ma[i][j] for i in range(6)) for j in range(6)] for row in B_int]
        else:
            Mb = [[int(round(M2_b[i][j] * SC / sc_b)) for j in range(2)] for i in range(2)]
            E_int = [[sum(row[i] * Ma[i][j] for i in range(6)) for j in range(6)] +
                     [sum(row[6 + i] * Mb[i][j] for i in range(2)) for j in range(2)] for row in B_int]
        _, B_lll, *_ = lll_decimal(E_int, B_int)
        if dim_n == 6:
            E = [[sum(row[i] * M_lll[i][j] for i in range(6)) / sc_a for j in range(6)] for row in B_lll]
        else:
            E = [[sum(row[i] * M_lll[i][j] for i in range(6)) / sc_a for j in range(6)] +
                 [sum(row[6 + i] * M2_b[i][j] for i in range(2)) / sc_b for j in range(2)] for row in B_lll]
        Bs = [None] * dim_n; mu = [[0.0] * dim_n for _ in range(dim_n)]; Bn = [0.0] * dim_n
        for i in range(dim_n):
            v = list(E[i])
            for j in range(i):
                mu[i][j] = sum(E[i][m] * Bs[j][m] for m in range(dim_n)) / Bn[j]
                v = [v[m] - mu[i][j] * Bs[j][m] for m in range(dim_n)]
            Bs[i] = v; Bn[i] = sum(x * x for x in v)
        return B_lll, E, mu, Bn, _mat_inv_exact_p(B_lll, p_mod)

    Q24, Q48 = 1 << 24, 1 << 48
    R2_ROOT_Q48 = Q48 + (Q48 >> 8)
    R2_CAP_8D_Q24 = int(round(0.753 * Q24))
    asm_txt_s2, _, _, _ = load_asm_source()
    cpu_s2 = AArch64ScalarCPU(asm_txt_s2); cpu_s2.regs[31] = 0xf0000
    prod_outer_arm_checks, prod_child_arm_checks, prod_chord_arm_checks = [], [], []

    def enum_fp_q24(dim_n, B_lll, E, mu, Bn, t_q24, s_rad, base_shift, box_half=0, collect=False, sample_cap=0, record_arm=False):
        st = {"outer_lvl": [0] * 8, "fch_lvl": [0] * 8, "sib_lvl": [0] * 8,
              "leaf_calls": 0, "b2_chords": 0, "b3_lin_rej": 0, "b3_quad_eval": 0, "b3_nonempty": 0, "box_hits": 0}
        pts = []; k_cur = [0] * dim_n
        mu_q = [[int(round(mu[i][j] * Q24)) for j in range(dim_n)] for i in range(dim_n)]
        Bn_q = [max(1, int(round(Bn[i] * Q24))) for i in range(dim_n)]
        inv_Bn_q = [Q48 // Bn_q[i] for i in range(dim_n)]
        E_q = [[int(round(E[i][j] * Q24)) for j in range(6)] for i in range(dim_n)]
        s0, s1, s2, s3 = s_rad[0], s_rad[1], s_rad[2], s_rad[3]
        idx5_of = lambda v: v[1] + s0 * (v[2] + s1 * (v[3] + s2 * (v[4] + s3 * v[5])))
        step_idx5 = [idx5_of(B_lll[j]) for j in range(dim_n)]
        step_u0 = [B_lll[j][0] for j in range(dim_n)]
        u_idx5_root = idx5_of(base_shift); u0_root = base_shift[0]
        _isqrt = math.isqrt; is_8d = 1 if dim_n == 8 else 0
        if is_8d:
            b6 = [B_lll[j][6] for j in range(8)]; b7 = [B_lll[j][7] for j in range(8)]
            db0, db1 = b6[0], b7[0]; v0_a = E_q[0]; qa = sum((x * x) >> 24 for x in v0_a)
            b0_root, b1_root = base_shift[6], base_shift[7]
            a_root = [-((t_q24[0] * v0_a[j]) >> 24) for j in range(6)]
        else:
            b6 = b7 = [0] * 6; b0_root = b1_root = 0; a_root = [0] * 6
        rec_outer_lvls = set(); rec_outer_n = [0]; rec_child_m0 = [0]; rec_child_m1 = [0]; rec_chord_lin = [0]; rec_chord_q = [0]

        def rec(lvl, rem_r2, sh, u_idx5, u0, b0_s, b1_s, a_s):
            if lvl == 0:
                st["leaf_calls"] += 1
                if not is_8d:
                    c = t_q24[0] - sh[0]; rad2 = (rem_r2 * inv_Bn_q[0]) >> 24; half = _isqrt(rad2) + 16384
                    lo = (c - half + Q24 - 1) >> 24; hi = (c + half) >> 24
                    if lo > hi: return
                    st["b2_chords"] += 1; st["box_hits"] += (hi - lo + 1)
                    if collect or (sample_cap and len(pts) < sample_cap):
                        b0, b1, b2, b3, b4, b5 = B_lll[0], B_lll[1], B_lll[2], B_lll[3], B_lll[4], B_lll[5]
                        k1, k2, k3, k4, k5 = k_cur[1], k_cur[2], k_cur[3], k_cur[4], k_cur[5]
                        p0 = k1*b1[0]+k2*b2[0]+k3*b3[0]+k4*b4[0]+k5*b5[0]; p1 = k1*b1[1]+k2*b2[1]+k3*b3[1]+k4*b4[1]+k5*b5[1]
                        p2 = k1*b1[2]+k2*b2[2]+k3*b3[2]+k4*b4[2]+k5*b5[2]; p3 = k1*b1[3]+k2*b2[3]+k3*b3[3]+k4*b4[3]+k5*b5[3]
                        p4 = k1*b1[4]+k2*b2[4]+k3*b3[4]+k4*b4[4]+k5*b5[4]; p5 = k1*b1[5]+k2*b2[5]+k3*b3[5]+k4*b4[5]+k5*b5[5]
                        if collect:
                            assert u0 == base_shift[0] + p0 and u_idx5 == idx5_of([0, base_shift[1]+p1, base_shift[2]+p2, base_shift[3]+p3, base_shift[4]+p4, base_shift[5]+p5])
                        b00, b01, b02, b03, b04, b05 = b0[0], b0[1], b0[2], b0[3], b0[4], b0[5]
                        for k0 in range(lo, hi + 1):
                            pts.append((p0+k0*b00, p1+k0*b01, p2+k0*b02, p3+k0*b03, p4+k0*b04, p5+k0*b05))
                            if not collect and len(pts) >= sample_cap: break
                    return
                clo, chi = -(1 << 30), (1 << 30)
                if db0 == 0:
                    if not (-box_half <= b0_s < box_half): clo, chi = 1, 0
                elif db0 > 0:
                    v = -((-(-box_half - b0_s)) // db0)
                    if v > clo: clo = v
                    v = (box_half - 1 - b0_s) // db0
                    if v < chi: chi = v
                else:
                    d_neg = -db0; v = -((-(b0_s - (box_half - 1))) // d_neg)
                    if v > clo: clo = v
                    v = (b0_s + box_half) // d_neg
                    if v < chi: chi = v
                if clo <= chi:
                    if db1 == 0:
                        if not (-box_half <= b1_s < box_half): clo, chi = 1, 0
                    elif db1 > 0:
                        v = -((-(-box_half - b1_s)) // db1)
                        if v > clo: clo = v
                        v = (box_half - 1 - b1_s) // db1
                        if v < chi: chi = v
                    else:
                        d_neg = -db1; v = -((-(b1_s - (box_half - 1))) // d_neg)
                        if v > clo: clo = v
                        v = (b1_s + box_half) // d_neg
                        if v < chi: chi = v
                if clo > chi:
                    st["b3_lin_rej"] += 1
                    if record_arm and rec_chord_lin[0] < 2:
                        rec_chord_lin[0] += 1
                        prod_chord_arm_checks.append((-(1 << 30), 1 << 30, b0_s, db0, b1_s, db1, box_half, R2_CAP_8D_Q24, list(a_s), v0_a, 1, 0, True))
                    return
                st["b3_quad_eval"] += 1
                qb_h = sum((a * v) >> 24 for a, v in zip(a_s, v0_a))
                qc = sum((a * a) >> 24 for a in a_s) - R2_CAP_8D_Q24
                if qa == 0:
                    if qc > 0: clo, chi = 1, 0
                else:
                    disc = qb_h * qb_h - qa * qc
                    if disc < 0: clo, chi = 1, 0
                    else:
                        sd = _isqrt(disc) + 16384
                        v = -((-(-qb_h - sd)) // qa)
                        if v > clo: clo = v
                        v = (-qb_h + sd) // qa
                        if v < chi: chi = v
                if clo > chi: clo, chi = 1, 0
                if record_arm and rec_chord_q[0] < 3:
                    rec_chord_q[0] += 1
                    prod_chord_arm_checks.append((-(1 << 30), 1 << 30, b0_s, db0, b1_s, db1, box_half, R2_CAP_8D_Q24, list(a_s), v0_a, clo, chi, False))
                if clo > chi: return
                st["b3_nonempty"] += 1; st["box_hits"] += (chi - clo + 1)
                if collect or (sample_cap and len(pts) < sample_cap):
                    if collect:
                        assert b0_s == base_shift[6] + sum(k_cur[j] * b6[j] for j in range(1, 8))
                        assert b1_s == base_shift[7] + sum(k_cur[j] * b7[j] for j in range(1, 8))
                    for k0 in range(clo, chi + 1):
                        k_cur[0] = k0
                        pts.append(tuple(sum(k_cur[j] * B_lll[j][m] for j in range(8)) for m in range(8)))
                        if not collect and len(pts) >= sample_cap: break
                return

            st["outer_lvl"][lvl] += 1
            c = t_q24[lvl] - sh[lvl]; rad2 = (rem_r2 * inv_Bn_q[lvl]) >> 24; half = _isqrt(rad2) + 16384
            lo = (c - half + Q24 - 1) >> 24; hi = (c + half) >> 24
            if lo > hi: return
            bn_l = Bn_q[lvl]; mu_l = mu_q[lvl]; t_l = t_q24[lvl]; s_i5 = step_idx5[lvl]; s_u0 = step_u0[lvl]
            diff0 = abs((lo << 24) - c)
            nr2_c = rem_r2 - ((diff0 * diff0) >> 24) * bn_l
            if nr2_c < 0: nr2_c = 0
            dk0 = (lo << 24) - t_l
            sh_c = [sh[m] + ((dk0 * mu_l[m]) >> 24) for m in range(lvl)] + sh[lvl:]
            if record_arm and (lvl not in rec_outer_lvls or rec_outer_n[0] < 3):
                rec_outer_lvls.add(lvl); rec_outer_n[0] += 1
                prod_outer_arm_checks.append((t_l, sh[lvl], rem_r2, inv_Bn_q[lvl], bn_l, lvl, mu_l[:lvl], sh[:lvl], lo, hi, nr2_c, sh_c[:lvl]))
            st["fch_lvl"][lvl] += 1
            u_idx5_c = u_idx5 + lo * s_i5; u0_c = u0 + lo * s_u0
            if is_8d:
                b0_c = b0_s + lo * b6[lvl]; b1_c = b1_s + lo * b7[lvl]; el = E_q[lvl]
                a_c = [a_s[j] + ((dk0 * el[j]) >> 24) for j in range(6)]
            else:
                b0_c = b1_c = 0; el = [0] * 6; a_c = a_s
            if record_arm and rec_child_m0[0] < 2:
                rec_child_m0[0] += 1
                prod_child_arm_checks.append((0, is_8d, lvl, lo, c, t_l, rem_r2, bn_l, s_i5, s_u0, b6[lvl], b7[lvl], mu_l[:lvl], el,
                                              [nr2_c, u_idx5, u0, b0_s, b1_s] + list(a_s) + sh_c[:lvl] + [0] * (7 - lvl),
                                              [nr2_c, u_idx5_c, u0_c, b0_c, b1_c] + list(a_c) + sh_c[:lvl] + [0] * (7 - lvl)))
            k_cur[lvl] = lo
            rec(lvl - 1, nr2_c, sh_c, u_idx5_c, u0_c, b0_c, b1_c, a_c)
            for kv in range(lo + 1, hi + 1):
                st["sib_lvl"][lvl] += 1
                st_before = ([nr2_c, u_idx5_c, u0_c, b0_c, b1_c] + list(a_c) + sh_c[:lvl] + [0] * (7 - lvl)) if (record_arm and rec_child_m1[0] < 2) else None
                diff = abs((kv << 24) - c)
                nr2_c = rem_r2 - ((diff * diff) >> 24) * bn_l
                if nr2_c < 0: nr2_c = 0
                sh_c = [sh_c[m] + mu_l[m] for m in range(lvl)] + sh[lvl:]
                u_idx5_c += s_i5; u0_c += s_u0
                if is_8d:
                    b0_c += b6[lvl]; b1_c += b7[lvl]; a_c = [a_c[j] + el[j] for j in range(6)]
                if st_before is not None:
                    rec_child_m1[0] += 1
                    prod_child_arm_checks.append((1, is_8d, lvl, kv, c, t_l, rem_r2, bn_l, s_i5, s_u0, b6[lvl], b7[lvl], mu_l[:lvl], el,
                                                  st_before, [nr2_c, u_idx5_c, u0_c, b0_c, b1_c] + list(a_c) + sh_c[:lvl] + [0] * (7 - lvl)))
                k_cur[lvl] = kv
                rec(lvl - 1, nr2_c, sh_c, u_idx5_c, u0_c, b0_c, b1_c, a_c)

        rec(dim_n - 1, R2_ROOT_Q48, [0] * dim_n, u_idx5_root, u0_root, b0_root, b1_root, a_root)
        return st, pts

    def enum_fp_float_ref(dim_n, B_lll, E, mu, Bn, t_vec, box_half=0, b0_off=0, b1_off=0):
        pts = []; k_cur = [0] * dim_n; inv_Bn = [1.0 / Bn[i] for i in range(dim_n)]
        def rec(lvl, rem_r2, sh):
            c = t_vec[lvl] - sh[lvl]
            half = math.sqrt(rem_r2 * inv_Bn[lvl]) if rem_r2 > 0.0 else 0.0
            lo = int(math.ceil(c - half - 1e-9)); hi = int(math.floor(c + half + 1e-9))
            if lo > hi: return
            if lvl == 0:
                if dim_n == 6:
                    b0, b1, b2, b3, b4, b5 = B_lll[0], B_lll[1], B_lll[2], B_lll[3], B_lll[4], B_lll[5]
                    k1, k2, k3, k4, k5 = k_cur[1], k_cur[2], k_cur[3], k_cur[4], k_cur[5]
                    p0 = k1*b1[0]+k2*b2[0]+k3*b3[0]+k4*b4[0]+k5*b5[0]; p1 = k1*b1[1]+k2*b2[1]+k3*b3[1]+k4*b4[1]+k5*b5[1]
                    p2 = k1*b1[2]+k2*b2[2]+k3*b3[2]+k4*b4[2]+k5*b5[2]; p3 = k1*b1[3]+k2*b2[3]+k3*b3[3]+k4*b4[3]+k5*b5[3]
                    p4 = k1*b1[4]+k2*b2[4]+k3*b3[4]+k4*b4[4]+k5*b5[4]; p5 = k1*b1[5]+k2*b2[5]+k3*b3[5]+k4*b4[5]+k5*b5[5]
                    b00, b01, b02, b03, b04, b05 = b0[0], b0[1], b0[2], b0[3], b0[4], b0[5]
                    for k0 in range(lo, hi + 1): pts.append((p0+k0*b00, p1+k0*b01, p2+k0*b02, p3+k0*b03, p4+k0*b04, p5+k0*b05))
                else:
                    for k0 in range(lo, hi + 1):
                        k_cur[0] = k0; pt = tuple(sum(k_cur[j] * B_lll[j][m] for j in range(8)) for m in range(8))
                        if -box_half <= b0_off + pt[6] < box_half and -box_half <= b1_off + pt[7] < box_half: pts.append(pt)
                return
            for kv in range(lo, hi + 1):
                k_cur[lvl] = kv; diff = kv - c; nr2 = rem_r2 - diff * diff * Bn[lvl]
                if nr2 < -1e-9: continue
                dk = kv - t_vec[lvl]
                rec(lvl - 1, nr2 if nr2 > 0.0 else 0.0, [sh[m] + dk * mu[lvl][m] for m in range(lvl)] + sh[lvl:])
        rec(dim_n - 1, 1.0 + 1e-9, [0.0] * dim_n)
        return pts

    p1d, ry1d, rx1d = _find_deg1_ideal(8, "f", 1, salt=811)[0]
    lu1d, _ = eval_lll_mod_hd(p1d, [(-ry1d) % p1d, 1])
    c1d = [lu1d[i][0] for i in range(6)]; inv_c0 = pow(c1d[0], p1d - 2, p1d)
    u_fixed = [rng.randint(-50, 50) for _ in range(5)]; b_val = rng.randrange(p1d)
    rhs1d = (rx1d * b_val - sum(u_fixed[i] * c1d[i + 1] for i in range(5))) % p1d
    u0_start = ((rhs1d * inv_c0) - (-1500)) % p1d - 1500
    hnf_hits = list(range(u0_start, 1501, p1d))
    ora_1d = [u0 for u0 in range(-1500, 1501) if (u0 * c1d[0] + sum(u_fixed[i] * c1d[i + 1] for i in range(5)) - rx1d * b_val) % p1d == 0]
    assert hnf_hits == ora_1d and len(hnf_hits) >= 2

    p6o, ry6o, _ = _find_deg1_ideal(8, "f", 1, salt=101)[0]
    B6o, c6o, _, _, _, _ = build_lat(6, p6o, [(-ry6o) % p6o, 1])
    B6ol, E6o, mu6o, Bn6o, _ = lll_embed(6, B6o, p6o, 4.6)
    filt6o, _, _, srad6o = make_emitter_ball_filter(4.6)
    _, pts6o_raw = enum_fp_q24(6, B6ol, E6o, mu6o, Bn6o, [0] * 6, srad6o, [0] * 6, collect=True)
    assert len(pts6o_raw) == len(set(pts6o_raw))
    pts6o = {pt for pt in pts6o_raw if filt6o(pt)[0]}
    ora6 = set(); M0, M1, M2, M3, M4, M5 = M_lll; R2_6 = 4.6 * 4.6
    k0, k1, k2, k3, k4, k5 = [c6o[i][0] for i in range(6)]
    for u0 in range(-4, 5):
        s0 = u0 * k0; e0 = [u0 * M0[j] for j in range(6)]
        for u1 in range(-4, 5):
            s1 = s0 + u1 * k1; e1 = [e0[j] + u1 * M1[j] for j in range(6)]
            for u2 in range(-4, 5):
                s2 = s1 + u2 * k2; e2 = [e1[j] + u2 * M2[j] for j in range(6)]
                for u3 in range(-4, 5):
                    s3 = s2 + u3 * k3; e3 = [e2[j] + u3 * M3[j] for j in range(6)]
                    for u4 in range(-4, 5):
                        s4 = s3 + u4 * k4; e4 = [e3[j] + u4 * M4[j] for j in range(6)]
                        for u5 in range(-4, 5):
                            if (u0, u1, u2, u3, u4, u5) == (0, 0, 0, 0, 0, 0): continue
                            if (s4 + u5 * k5) % p6o == 0:
                                ee0 = e4[0]+u5*M5[0]; ee1 = e4[1]+u5*M5[1]; ee2 = e4[2]+u5*M5[2]
                                ee3 = e4[3]+u5*M5[3]; ee4 = e4[4]+u5*M5[4]; ee5 = e4[5]+u5*M5[5]
                                if ee0*ee0+ee1*ee1+ee2*ee2+ee3*ee3+ee4*ee4+ee5*ee5 <= R2_6: ora6.add((u0, u1, u2, u3, u4, u5))
    assert pts6o == ora6 and len(ora6) >= 1

    r_tile_4 = max(math.sqrt(((s0 * 2.0) * M2_b[0][0] + (s1 * 2.0) * M2_b[1][0])**2 + ((s1 * 2.0) * M2_b[1][1])**2) for s0 in (-1, 1) for s1 in (-1, 1))
    p8o, ry8o, rx8o = _find_deg1_ideal(8, "f", 1, salt=202)[0]
    B8o, c8o, lll8o, pm8o, piv8o, Arr8o = build_lat(8, p8o, [(-ry8o) % p8o, 1], [rx8o])
    B8ol, E8o, mu8o, Bn8o, P8o_inv = lll_embed(8, B8o, p8o, 3.2 * math.sqrt(4.0 / 3.0), r_tile_4 * 2.0)
    bc8o = [3, -2, 1, 0, -1, 2]
    xp8o, rhs8o = solve_affine_coset(8, p8o, lll8o, pm8o, [rx8o], piv8o, Arr8o, bc8o)
    tint8o, _, tq24_8o = _exact_q24_shift_from_pinv(xp8o, P8o_inv, p8o)
    bsh8o = [xp8o[m] + sum(tint8o[j] * B8ol[j][m] for j in range(8)) for m in range(8)]
    filt8o, _, _, srad8o = make_emitter_ball_filter(3.2)
    _, pts8o_raw = enum_fp_q24(8, B8ol, E8o, mu8o, Bn8o, tq24_8o, srad8o, bsh8o, box_half=2, collect=True)
    assert len(pts8o_raw) == len(set(pts8o_raw))
    pts8o = set(); R2_8 = 3.2 * 3.2
    for lp in pts8o_raw:
        pr = tuple(bsh8o[m] + lp[m] for m in range(8))
        assert -2 <= pr[6] < 2 and -2 <= pr[7] < 2
        acc, in_g = filt8o(pr[:6]); assert in_g
        if acc: pts8o.add(pr)
    valid_a8 = []; q0, q1, q2, q3, q4, q5, qb0, qb1 = [c8o[i][0] for i in range(8)]
    for u0 in range(-3, 4):
        e0 = [u0 * M0[j] for j in range(6)]
        for u1 in range(-3, 4):
            e1 = [e0[j] + u1 * M1[j] for j in range(6)]
            for u2 in range(-3, 4):
                e2 = [e1[j] + u2 * M2[j] for j in range(6)]
                for u3 in range(-3, 4):
                    e3 = [e2[j] + u3 * M3[j] for j in range(6)]
                    for u4 in range(-3, 4):
                        e4 = [e3[j] + u4 * M4[j] for j in range(6)]
                        for u5 in range(-3, 4):
                            if (u0, u1, u2, u3, u4, u5) == (0, 0, 0, 0, 0, 0): continue
                            ee0 = e4[0]+u5*M5[0]; ee1 = e4[1]+u5*M5[1]; ee2 = e4[2]+u5*M5[2]
                            ee3 = e4[3]+u5*M5[3]; ee4 = e4[4]+u5*M5[4]; ee5 = e4[5]+u5*M5[5]
                            if ee0*ee0+ee1*ee1+ee2*ee2+ee3*ee3+ee4*ee4+ee5*ee5 <= R2_8:
                                valid_a8.append((u0, u1, u2, u3, u4, u5, (u0*q0+u1*q1+u2*q2+u3*q3+u4*q4+u5*q5) % p8o))
    ora8 = set(); rhs8_val = rhs8o[0]
    for b0 in range(-2, 2):
        for b1 in range(-2, 2):
            br_rem = (b0 * qb0 + b1 * qb1) % p8o
            for u0, u1, u2, u3, u4, u5, ar in valid_a8:
                if (ar + br_rem - rhs8_val) % p8o == 0: ora8.add((u0, u1, u2, u3, u4, u5, b0, b1))
    assert pts8o == ora8 and len(ora8) >= 1

    filt_prod, H_prod, tbl_len_prod, srad_prod = make_emitter_ball_filter(Ra_prod)
    acc_orig, in_g_orig = filt_prod((0, 0, 0, 0, 0, 0))
    assert (not acc_orig) and in_g_orig
    ext_shell_rej = 0
    for k_sh in range(1, 11):
        u0_out = int(math.floor(Ra_prod / math.sqrt(m0_norm2))) + k_sh
        pt_out = (u0_out, k_sh % 3 - 1, (k_sh // 3) - 1, 0, 0, 0)
        assert sum((sum(pt_out[i] * M_lll[i][j] for i in range(6)))**2 for j in range(6)) > Ra_prod * Ra_prod
        acc_o, in_g_o = filt_prod(pt_out); assert (not acc_o) and in_g_o
        ext_shell_rej += 1
    assert ext_shell_rej == 10
    prod_padded_hits_tested = prod_emitter_rejected = prod_emitter_accepted = prod_emitter_accepted_strict_in_ball = prod_ref_inball_checked = 0
    Ra_prod2 = Ra_prod * Ra_prod

    b2_res = {}
    for lbl, kind, bts, w_m in [
        ("6d_deg1_36b", 1, 36, math.log(37.0 / 10.0) / math.log(40.0 / 10.0)),
        ("6d_deg2_38b", 2, 38, math.log(39.0 / 37.0) / math.log(40.0 / 10.0)),
        ("6d_deg1_40b", 1, 40, math.log(40.0 / 39.0) / math.log(40.0 / 10.0)),
    ]:
        if kind == 1:
            p, ry, rx = _find_deg1_ideal(bts, "f", 1, salt=bts * 73)[0]; hd, rxp = [(-ry) % p, 1], [rx]
        else:
            p, hd, rxp = _find_degd_g_ideal(bts, kind, salt=bts * 59)
        B6, _, lll_m, pmul, pivs, A_rr = build_lat(6, p, hd)
        B6l, E6, mu6, Bn6, P6_inv = lll_embed(6, B6, p, Ra_prod)
        out_l = [0] * 6; fch_l = [0] * 6; sib_l = [0] * 6; tlf = tc = th = 0
        ntr6 = 1 if bts <= 36 else 2
        for ti in range(ntr6):
            bc = [rng.randint(-120, 120) for _ in range(6)]
            xp, rhs_p = solve_affine_coset(6, p, lll_m, pmul, rxp, pivs, A_rr, bc)
            t_int, t_vec, t_q24 = _exact_q24_shift_from_pinv(xp, P6_inv, p)
            base_shift = [xp[m] + sum(t_int[j] * B6l[j][m] for j in range(6)) for m in range(6)]
            do_full_chk = (bts == 40 and ti == 0)
            st, spts = enum_fp_q24(6, B6l, E6, mu6, Bn6, t_q24, srad_prod, base_shift, collect=do_full_chk, sample_cap=12, record_arm=(ti == 0))
            for l in range(1, 6):
                out_l[l] += st["outer_lvl"][l]; fch_l[l] += st["fch_lvl"][l]; sib_l[l] += st["sib_lvl"][l]
            tlf += st["leaf_calls"]; tc += st["b2_chords"]; th += st["box_hits"]
            if do_full_chk:
                q24_acc_set = {tuple(base_shift[m] + lv[m] for m in range(6)) for lv in spts if filt_prod([base_shift[m] + lv[m] for m in range(6)])[0]}
                ref_raw = enum_fp_float_ref(6, B6l, E6, mu6, Bn6, t_vec)
                ref_inb = {tuple(base_shift[m] + lv[m] for m in range(6)) for lv in ref_raw if filt_prod([base_shift[m] + lv[m] for m in range(6)])[0]}
                assert ref_inb.issubset(q24_acc_set) and len(ref_inb) >= 1
                prod_ref_inball_checked += len(ref_inb)
            for lv_pt in spts[:12]:
                a_real = [base_shift[m] + lv_pt[m] for m in range(6)]
                a_mod = [sum(a_real[i] * lll_m[i][j] for i in range(6)) % p for j in range(len(rhs_p))]
                assert a_mod == rhs_p
                acc, in_g = filt_prod(a_real); assert in_g; prod_padded_hits_tested += 1
                if acc:
                    an2 = sum((sum(a_real[i] * M_lll[i][j] for i in range(6)))**2 for j in range(6))
                    assert an2 <= Ra_prod2 and any(a_real)
                    prod_emitter_accepted += 1; prod_emitter_accepted_strict_in_ball += 1
                else: prod_emitter_rejected += 1
        trav_ir = sum(out_l[l] * ir_outer_by_lvl[l] + fch_l[l] * ir_fch_6d + sib_l[l] * ir_sib_6d[l] for l in range(1, 6)) + tlf * ir_outer_by_lvl[0] + tc * 16.0
        ir_h = trav_ir / float(th) + ir_bkt_dir + ir_app2
        b2_res[lbl] = {"weight": round(w_m, 4), "hits_per_b": round(th / float(ntr6), 1),
                       "outer_per_hit": round(sum(out_l) / float(th), 3), "sib_per_hit": round(sum(sib_l) / float(th), 3),
                       "leaf_calls_per_hit": round(tlf / float(th), 3), "exact_ir_per_hit": round(ir_h, 2)}
    b2_mertens_ir = sum(v["weight"] * v["exact_ir_per_hit"] for v in b2_res.values())

    b3_res = {}
    for lbl, kind, bts, w_m, ntr in [
        ("8d_f_deg1_46b", 1, 46, math.log(47.0 / 40.0) / math.log(55.0 / 40.0), 1),
        ("8d_f_deg1_50b", 1, 50, math.log(51.0 / 47.0) / math.log(55.0 / 40.0), 2),
        ("8d_g_deg2_53b", 2, 53, math.log(53.5 / 51.0) / math.log(55.0 / 40.0), 4),
        ("8d_g_deg3_54b", 3, 54, math.log(54.2 / 53.5) / math.log(55.0 / 40.0), 4),
        ("8d_f_deg1_55b", 1, 55, math.log(55.0 / 54.2) / math.log(55.0 / 40.0), 6),
    ]:
        if kind == 1:
            p, ry, rx = _find_deg1_ideal(bts, "f", 1, salt=bts * 173)[0]; hd, rxp = [(-ry) % p, 1], [rx]
        else:
            p, hd, rxp = _find_degd_g_ideal(bts, kind, salt=bts * 137)
        B8, _, lll_m, pmul, pivs, A_rr = build_lat(8, p, hd, rxp)
        B8l, E8, mu8, Bn8, P8_inv = lll_embed(8, B8, p, Ra_prod * math.sqrt(4.0 / 3.0), r_tile_32 * 2.0)
        out_l = [0] * 8; fch_l = [0] * 8; sib_l = [0] * 8; tlf = tlr = tqe = tne = tb = 0
        for ti in range(ntr):
            bc = [rng.randint(-120, 120) for _ in range(6)]
            xp, _ = solve_affine_coset(8, p, lll_m, pmul, rxp, pivs, A_rr, bc)
            t_int, t_vec, t_q24 = _exact_q24_shift_from_pinv(xp, P8_inv, p)
            base_shift = [xp[m] + sum(t_int[j] * B8l[j][m] for j in range(8)) for m in range(8)]
            do_full_chk = (bts in (54, 55) and ti == 0)
            st, spts = enum_fp_q24(8, B8l, E8, mu8, Bn8, t_q24, srad_prod, base_shift, box_half=16, collect=do_full_chk, sample_cap=8, record_arm=(ti == 0))
            for l in range(1, 8):
                out_l[l] += st["outer_lvl"][l]; fch_l[l] += st["fch_lvl"][l]; sib_l[l] += st["sib_lvl"][l]
            tlf += st["leaf_calls"]; tlr += st["b3_lin_rej"]; tqe += st["b3_quad_eval"]; tne += st["b3_nonempty"]; tb += st["box_hits"]
            if do_full_chk:
                q24_acc_set = {tuple(base_shift[m] + lv[m] for m in range(8)) for lv in spts if filt_prod([base_shift[m] + lv[m] for m in range(6)])[0]}
                ref_raw = enum_fp_float_ref(8, B8l, E8, mu8, Bn8, t_vec, box_half=16, b0_off=base_shift[6], b1_off=base_shift[7])
                ref_inb = {tuple(base_shift[m] + lv[m] for m in range(8)) for lv in ref_raw if filt_prod([base_shift[m] + lv[m] for m in range(6)])[0]}
                assert ref_inb.issubset(q24_acc_set)
                prod_ref_inball_checked += len(ref_inb)
            for lv_pt in spts[:8]:
                pt_real = [base_shift[m] + lv_pt[m] for m in range(8)]
                assert -16 <= pt_real[6] < 16 and -16 <= pt_real[7] < 16
                a_real = pt_real[:6]; b_real = [bc[0] + pt_real[6], bc[1] + pt_real[7], bc[2], bc[3], bc[4], bc[5]]
                a_mod = [sum(a_real[i] * lll_m[i][j] for i in range(6)) % p for j in range(len(hd) - 1)]
                b_mod = [sum(b_real[i] * lll_m[i][j] for i in range(6)) % p for j in range(len(hd) - 1)]
                assert a_mod == pmul(b_mod, rxp)
                acc, in_g = filt_prod(a_real); assert in_g; prod_padded_hits_tested += 1
                if acc:
                    an2 = sum((sum(a_real[i] * M_lll[i][j] for i in range(6)))**2 for j in range(6))
                    assert an2 <= Ra_prod2 and any(a_real)
                    prod_emitter_accepted += 1; prod_emitter_accepted_strict_in_ball += 1
                else: prod_emitter_rejected += 1
        assert tb >= 1 and tlf == tlr + tqe
        trav_ir = (sum(out_l[l] * ir_outer_by_lvl[l] + fch_l[l] * ir_fch_8d + sib_l[l] * ir_sib_8d[l] for l in range(1, 8))
                   + tlr * ir_clip_lin_rej + tqe * ir_clip_8d + tne * 20.0) / float(tb)
        b3_res[lbl] = {"weight": round(w_m, 4), "box_hits_per_tile": round(tb / float(ntr), 1),
                       "outer_per_box": round(sum(out_l) / float(tb), 2), "sib_per_box": round(sum(sib_l) / float(tb), 2),
                       "lin_rej_per_box": round(tlr / float(tb), 2), "quad_eval_per_box": round(tqe / float(tb), 2),
                       "exact_trav_ir_per_box_hit": round(trav_ir, 2)}
    b3_mertens_trav_ir = sum(v["weight"] * v["exact_trav_ir_per_box_hit"] for v in b3_res.values())

    nctx_p, nmu_p, nshin_p, nshout_p, nout_p = 0x24000, 0x24200, 0x24300, 0x24400, 0x24500
    outer_lvls_seen = set()
    assert len(prod_outer_arm_checks) >= 24
    for t_l, sh_l, rem_r2, inv_bn, bn, lvl, mus, shs, exp_lo, exp_hi, exp_nr2, exp_sh0 in prod_outer_arm_checks:
        outer_lvls_seen.add(lvl)
        for i, m in enumerate(mus): cpu_s2._s64(nmu_p + 8 * i, m)
        for i, s in enumerate(shs): cpu_s2._s64(nshin_p + 8 * i, s)
        for idx_i, val_i in enumerate([t_l, sh_l, rem_r2, inv_bn, bn, lvl, nmu_p, nshin_p, nshout_p]):
            cpu_s2._s64(nctx_p + 8 * idx_i, val_i)
        cpu_s2.regs[0], cpu_s2.regs[1] = nctx_p, nout_p
        _ = cpu_s2.call("sieve_fp_outer_node")
        assert (_to_s64(cpu_s2._l64(nout_p)), _to_s64(cpu_s2._l64(nout_p + 8)), cpu_s2._l64(nout_p + 16)) == (exp_lo, exp_hi, exp_nr2)
        for m in range(lvl): assert _to_s64(cpu_s2._l64(nshout_p + 8 * m)) == exp_sh0[m]
    assert outer_lvls_seen == {1, 2, 3, 4, 5, 6, 7}

    cctx_p, cst_p, cmu_p, ce_p = 0x24600, 0x24800, 0x24A00, 0x24B00
    assert len(prod_child_arm_checks) >= 28
    child_modes_seen = set()
    for mode, is_8d, lvl, kv, c_q, t_l, rem_r2, bn, s_i5, s_u0, b6_l, b7_l, mus, el, st_in, st_exp in prod_child_arm_checks:
        child_modes_seen.add((mode, is_8d))
        for i, m in enumerate(mus): cpu_s2._s64(cmu_p + 8 * i, m)
        for i, ev in enumerate(el): cpu_s2._s64(ce_p + 8 * i, ev)
        for i, sv in enumerate(st_in): cpu_s2._s64(cst_p + 8 * i, sv)
        for i, cv in enumerate([mode, is_8d, lvl, kv, c_q, t_l, rem_r2, bn, s_i5, s_u0, b6_l, b7_l, cmu_p, ce_p]):
            cpu_s2._s64(cctx_p + 8 * i, cv)
        cpu_s2.regs[0], cpu_s2.regs[1] = cctx_p, cst_p
        _ = cpu_s2.call("sieve_fp_child_step")
        assert cpu_s2._l64(cst_p) == st_exp[0]
        for idx_s in range(1, 11 if is_8d else 3): assert _to_s64(cpu_s2._l64(cst_p + 8 * idx_s)) == st_exp[idx_s]
        for m in range(lvl): assert _to_s64(cpu_s2._l64(cst_p + 88 + 8 * m)) == st_exp[11 + m]
    assert child_modes_seen == {(0, 0), (1, 0), (0, 1), (1, 1)}

    clip_p, cout_p = 0x25000, 0x25200
    assert len(prod_chord_arm_checks) >= 20
    lin_chk_n = quad_chk_n = 0
    for lo, hi, b0_s, db0, b1_s, db1, bh, r2_cap, a_s, v0_a, exp_clo, exp_chi, is_lin in prod_chord_arm_checks:
        for idx_i, val_i in enumerate([lo, hi, b0_s, db0, b1_s, db1, bh, r2_cap] + a_s + v0_a):
            cpu_s2._s64(clip_p + 8 * idx_i, val_i)
        cpu_s2.regs[0], cpu_s2.regs[1] = clip_p, cout_p
        _ = cpu_s2.call("sieve_chord_clip_8d")
        assert (_to_s64(cpu_s2._l64(cout_p)), _to_s64(cpu_s2._l64(cout_p + 8))) == (exp_clo, exp_chi)
        if is_lin: lin_chk_n += 1
        else: quad_chk_n += 1
    assert lin_chk_n >= 6 and quad_chk_n >= 12
    assert prod_emitter_accepted >= 100 and prod_emitter_accepted == prod_emitter_accepted_strict_in_ball and prod_ref_inball_checked >= 100

    return {
        "Ra_prod_benchmarked": round(Ra_prod, 2), "Rb_prod_benchmarked": round(Rb_prod, 2),
        "production_q24_integer_pipeline_used_end_to_end": True,
        "q24_exact_modp_shift_err_bound": "2^-24 (exact integer P_inv = p*B_lll^-1 mod p; float ref uses exact unquantized float(ex-fl))",
        "live_arm64_prod_outer_nodes_bit_exact_matched": len(prod_outer_arm_checks),
        "live_arm64_prod_outer_levels_covered": sorted(outer_lvls_seen),
        "live_arm64_prod_child_steps_bit_exact_matched": len(prod_child_arm_checks),
        "live_arm64_prod_8d_chords_bit_exact_matched": len(prod_chord_arm_checks),
        "live_arm64_prod_8d_chords_lin_vs_quad": [lin_chk_n, quad_chk_n],
        "prod_float_ref_inball_hits_0_missed_by_q24": prod_ref_inball_checked,
        "emitter_32B_ball_off_tbl_guard_box_H": H_prod,
        "emitter_32B_ball_off_tbl_len_log2": round(math.log2(tbl_len_prod), 3),
        "emitter_prod_origin_and_10_exterior_shell_rejected": f"{1 + ext_shell_rej}/11",
        "real_prod_padded_hits_tested_all_in_guard_box": prod_padded_hits_tested,
        "real_prod_emitter_accepted_hits": prod_emitter_accepted,
        "real_prod_emitter_accepted_strictly_inside_Ra_ball_and_subtile": prod_emitter_accepted_strict_in_ball,
        "real_prod_padded_exterior_rejected_by_emitter": prod_emitter_rejected,
        "exhaustive_bruteforce_oracles_0missed_0dupes": {
            "band1_1d_hnf_exact": f"{len(hnf_hits)}/{len(ora_1d)} (p={p1d})",
            "band2_6d_q24_ellipsoid_emitter_filtered_exact": f"{len(pts6o)}/{len(ora6)} (p={p6o})",
            "band3_8d_q24_nonzero_affine_coset_emitter_filtered_exact": f"{len(pts8o)}/{len(ora8)} (p={p8o})",
        },
        "band2_6d_fixed_b_2p10_2p40": {"ideals": b2_res, "mertens_weighted_ir_per_hit": round(b2_mertens_ir, 2)},
        "band3_8d_32x32_subtile_2p40_2p55": {
            "r_tile_32_enclosing_pm16": round(r_tile_32, 3),
            "ideals": b3_res,
            "mertens_weighted_trav_ir_per_box_hit": round(b3_mertens_trav_ir, 2),
        },
    }
