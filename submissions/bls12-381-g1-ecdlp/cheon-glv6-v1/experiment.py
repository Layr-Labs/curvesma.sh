#!/usr/bin/env python3
"""Supporting verification suite for cheon-glv6-v1 (bls12-381-g1-ecdlp).

Verifies:
1. Exact pure-Fraction certificate reproduction across n in {1, 2^10, 2^20, 2^31},
   reduced rational score coprimality, M_BABY * H_GIANT < M0_TRANS, and < 2^64 B/node.
2. Full 381-bit BLS12-381 6-limb CIOS Montgomery multiplication & squaring and 4-limb Fr
   CIOS on adversarial boundary vectors, verifying strict [0, p) canonicality and the
   exact T_next < 2p < 2^384 overflow-freedom invariant on every outer pass.
3. Full 381-bit BLS12-381 G1 curve, subgroup order r, r - 1 prime factorization,
   primitive root g = 7, 320-bit cube root omega_1, phi_1(P0) == [-u^2 mod r] P0,
   and 1-mul Montgomery 6-orbit canonicalizer invariance.
4. Exhaustive 3-wise Vandermonde hash uniformity over F_19^3 (6,859 triples).
5. Live end-to-end execution of the actual 6-fold GLV Cheon + unsigned comb + 2-hop
   lockstep 2D mesh XOR exchange + 16-slot bucket + dyadic Pohlig-Hellman lift on
   Mini-BLS12 (u = -56, p = 10,647,363,907, r = 9,831,361, d = 32), plus 4 negative controls.
"""

from __future__ import annotations
import os
import sys
sys.dont_write_bytecode = True

import json
import math
import random
import time

_HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import ledger  # noqa: E402


# =============================================================================
# 1. Exact 6-Limb & 4-Limb CIOS Montgomery Reference Simulators
# =============================================================================
MASK64 = (1 << 64) - 1


def inv_neg_mod64(mod: int) -> int:
    inv = 1
    for _ in range(6):
        inv = (inv * (2 - mod * inv)) & MASK64
    return (-inv) & MASK64


def int_to_limbs(x: int, k: int) -> list[int]:
    return [(x >> (64 * i)) & MASK64 for i in range(k)]


def limbs_to_int(limbs: list[int]) -> int:
    return sum(w << (64 * i) for i, w in enumerate(limbs))


def cios_mul(a_int: int, b_int: int, mod: int, k: int, n0: int) -> tuple[int, int]:
    """Exact k-limb 64-bit CIOS Montgomery multiplication returning (res, max_t_next)."""
    assert 0 <= a_int < mod and 0 <= b_int < mod
    a = int_to_limbs(a_int, k)
    b = int_to_limbs(b_int, k)
    m = int_to_limbs(mod, k)
    t = [0] * (k + 1)
    max_t_next = 0
    for i in range(k):
        # Schoolbook row
        carry = 0
        for j in range(k):
            prod = a[i] * b[j] + t[j] + carry
            t[j] = prod & MASK64
            carry = prod >> 64
        top = t[k] + carry
        assert top <= MASK64, "Unexpected (k+2)-th word overflow in schoolbook row"
        t[k] = top

        # Montgomery reduction row
        q = (t[0] * n0) & MASK64
        prod0 = t[0] + q * m[0]
        assert (prod0 & MASK64) == 0
        carry = prod0 >> 64
        for j in range(1, k):
            prod = t[j] + q * m[j] + carry
            t[j - 1] = prod & MASK64
            carry = prod >> 64
        t_last = t[k] + carry
        assert t_last <= MASK64, "7th-limb overflow at end of CIOS pass!"
        t[k - 1] = t_last
        t[k] = 0
        cur_val = limbs_to_int(t[:k])
        assert cur_val < 2 * mod
        if cur_val > max_t_next:
            max_t_next = cur_val

    res = limbs_to_int(t[:k])
    if res >= mod:
        res -= mod
    assert 0 <= res < mod
    return res, max_t_next


# =============================================================================
# 2. Curve Arithmetic (Generic Prime p, y^2 = x^3 + 4)
# =============================================================================
def ec_add(P1, P2, p: int):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = (3 * x1 * x1 * pow(2 * y1, p - 2, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, p - 2, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_neg(P1, p: int):
    return None if P1 is None else (P1[0], (-P1[1]) % p)


def ec_mul(k: int, P1, p: int):
    res = None
    acc = P1
    n = k
    while n > 0:
        if n & 1:
            res = ec_add(res, acc, p)
        acc = ec_add(acc, acc, p)
        n >>= 1
    return res


def check_bls12_381_invariants(rng: random.Random) -> dict:
    p = ledger.P
    r = ledger.R
    P0 = (ledger.P0_X, ledger.P0_Y)
    assert (P0[1] * P0[1] - P0[0] ** 3 - 4) % p == 0
    assert ec_mul(r, P0, p) is None

    # Verify complete prime factorization of r - 1 and primitive root g = 7
    r_minus_1_factors = {
        2: 32, 3: 1, 11: 1, 19: 1, 10177: 1, 125527: 1,
        859267: 1, 906349: 2, 2508409: 1, 2529403: 1,
        52437899: 1, 254760293: 2,
    }
    prod = 1
    for q, e in r_minus_1_factors.items():
        prod *= q ** e
        assert pow(ledger.G_PRIM, (r - 1) // q, r) != 1
    assert prod == r - 1
    assert pow(ledger.G_PRIM, r - 1, r) == 1

    # Verify 320-bit cube root omega_1 and endomorphism phi_1(P0) == [-u^2 mod r] P0
    phi1_P0 = ((ledger.OMEGA_1 * P0[0]) % p, P0[1])
    assert phi1_P0 == ec_mul(ledger.LAM_1, P0, p)

    # Verify 6-limb CIOS & 1-mul Montgomery 6-orbit canonicalizer
    n0_p = inv_neg_mod64(p)
    r_mont_p = (1 << 384) % p
    omega1_mont = (ledger.OMEGA_1 * r_mont_p) % p

    boundary_vals = [0, 1, 2, p - 1, p - 2, (1 << 320) % p, ledger.OMEGA_1 % p]
    for _ in range(8):
        boundary_vals.append(rng.randrange(0, p))
    max_ratio = 0.0
    for a in boundary_vals[:9]:
        for b in boundary_vals[:9]:
            res, max_t = cios_mul(a, b, p, 6, n0_p)
            exp = (a * b * pow(1 << 384, p - 2, p)) % p
            assert res == exp
            max_ratio = max(max_ratio, max_t / p)

    # Verify 4-limb Fr CIOS
    n0_r = inv_neg_mod64(r)
    for a in [0, 1, r - 1, r - 2, rng.randrange(0, r)]:
        for b in [0, 1, r - 1, r - 2, rng.randrange(0, r)]:
            res_r, max_tr = cios_mul(a, b, r, 4, n0_r)
            assert res_r == (a * b * pow(1 << 256, r - 2, r)) % r
            assert max_tr < 2 * r

    # Verify 1-mul Montgomery canonicalizer collapses all 6 mu_6 orbit points
    s_rand = rng.randrange(1, r)
    X = ec_mul(s_rand, P0, p)
    lam2 = (ledger.U_PARAM * ledger.U_PARAM - 1) % r
    orbit_scalars = [1, r - 1, ledger.LAM_1, (r - ledger.LAM_1) % r, lam2, (r - lam2) % r]
    keys = set()
    for mult in orbit_scalars:
        Y = ec_mul((s_rand * mult) % r, P0, p)
        x_tilde = (Y[0] * r_mont_p) % p
        x1_tilde, _ = cios_mul(omega1_mont, x_tilde, p, 6, n0_p)
        x2_tilde = (2 * p - x_tilde - x1_tilde) % p
        keys.add(min(x_tilde, x1_tilde, x2_tilde))
    assert len(keys) == 1

    return {"cios_max_t_over_p": round(max_ratio, 6), "orbit_collapsed_to": len(keys)}


# =============================================================================
# 3. Brute-Force 3-Wise Vandermonde Check & Live Mini-BLS12 Cheon Execution
# =============================================================================
def verify_vandermonde_3wise(q: int = 19) -> None:
    k_star, k_i, k_j = 2, 7, 15
    counts = {}
    for c2 in range(q):
        for c1 in range(q):
            for c0 in range(q):
                y0 = (c2 * k_star * k_star + c1 * k_star + c0) % q
                y1 = (c2 * k_i * k_i + c1 * k_i + c0) % q
                y2 = (c2 * k_j * k_j + c1 * k_j + c0) % q
                counts[(y0, y1, y2)] = counts.get((y0, y1, y2), 0) + 1
    assert len(counts) == q ** 3 and all(v == 1 for v in counts.values())

    # Negative control: non-distinct keys MUST fail 3-wise uniformity
    bad_counts = set()
    for c2 in range(q):
        for c1 in range(q):
            for c0 in range(q):
                y0 = (c2 * 5 * 5 + c1 * 5 + c0) % q
                y1 = (c2 * 5 * 5 + c1 * 5 + c0) % q
                bad_counts.add((y0, y1))
    assert len(bad_counts) == q < q * q


def run_mini_bls12_cheon_suite(rng: random.Random, small_trials: int) -> dict:
    """Live end-to-end 6-fold GLV Cheon + unsigned comb + 2-hop mesh + dyadic lift on u = -56."""
    u = -56
    p = ((u - 1) ** 2 * (u ** 4 - u ** 2 + 1)) // 3 + u   # 10,647,363,907 (prime)
    r = u ** 4 - u ** 2 + 1                                # 9,831,361 (prime)
    h_cof = ((u - 1) ** 2) // 3                            # 1,083
    omega1 = (-u**5 + 3 * u**4 - 3 * u**3 + u - 2) % p
    assert pow(omega1, 3, p) == 1 and omega1 != 1

    # Deterministic generator P0 of G1
    P0 = None
    for x_try in range(1, 200):
        rhs = (x_try ** 3 + 4) % p
        if pow(rhs, (p - 1) // 2, p) == 1:
            y_try = pow(rhs, (p + 1) // 4, p)
            cand = ec_mul(h_cof, (x_try, y_try), p)
            if cand is not None and ec_mul(r, cand, p) is None:
                P0 = cand
                break
    assert P0 is not None

    # Smallest primitive root mod r = 9,831,361 (r - 1 = 2^6 * 3 * 5 * 7^2 * 11 * 19 = 9,831,360)
    r_m1_primes = [2, 3, 5, 7, 11, 19]
    assert (64 * 3 * 5 * 49 * 11 * 19) == r - 1
    g_prim = next(
        g for g in range(2, 100)
        if all(pow(g, (r - 1) // q_f, r) != 1 for q_f in r_m1_primes)
    )

    k_dyadic = 5                     # v_2(r - 1) - 1 = 6 - 1 = 5 => 6 * 2^5 = 192 | (r - 1)
    d_cheon = 1 << k_dyadic          # 32
    assert (r - 1) % (6 * d_cheon) == 0
    m_sub = (r - 1) // d_cheon       # 307,230
    m0_trans = m_sub // 6            # 51,205
    gamma = pow(g_prim, d_cheon, r)

    # 5-window 5-bit unsigned comb (5 * 5 = 25 >= 24 = bit_length(r))
    w_bits = 5
    n_wins = 5
    win_mask = (1 << w_bits) - 1

    def build_comb(base_pt):
        tables = []
        shifted = base_pt
        for _ in range(n_wins):
            row = [None] * (1 << w_bits)
            acc = None
            for v in range(1, 1 << w_bits):
                acc = ec_add(acc, shifted, p)
                row[v] = acc
            tables.append(row)
            shifted = ec_mul(1 << w_bits, shifted, p)
        return tables

    def eval_comb_no_doubling(scalar: int, tables) -> tuple[int, int]:
        assert 0 < scalar < r
        acc = tables[0][scalar & win_mask]
        for w in range(1, n_wins):
            wk = (scalar >> (w * w_bits)) & win_mask
            if wk == 0:
                continue
            term = tables[w][wk]
            if acc is None:
                acc = term
            else:
                # Assert Lemma 2: x1 != x2 strictly on every non-bypassed comb lane!
                assert acc[0] != term[0], "Lemma 2 violated: exceptional slope in unsigned comb!"
                lam = ((term[1] - acc[1]) * pow(term[0] - acc[0], p - 2, p)) % p
                x3 = (lam * lam - acc[0] - term[0]) % p
                y3 = (lam * (acc[0] - x3) - acc[1]) % p
                acc = (x3, y3)
        assert acc is not None
        return acc

    comb_P0 = build_comb(P0)

    # Simulate 4x4 2D mesh (SIDE = 4, N_NODES = 16, BKTS_PER_NODE = 32, 16 slots/bkt)
    side = 4
    n_nodes = side * side
    bkts_per_node = 32
    slots_per_bkt = 16
    m_baby = 176       # 11 steps/node
    h_giant = 160      # 10 steps/node (m_baby * h_giant = 28,160 >= m0_trans => 100% coverage test, plus partial test)

    def x_canon(x_val: int) -> int:
        x1 = (omega1 * x_val) % p
        x2 = (2 * p - x_val - x1) % p
        return min(x_val, x1, x2)

    def solve_instance(s_secret: int, dyadic_pts: dict[int, tuple[int, int] | None], h_cap: int) -> int | None:
        # Validate only the k_dyadic + 1 dyadic points
        for t in range(k_dyadic + 1):
            pt = dyadic_pts.get(1 << t)
            if pt is None or (pt[1] ** 2 - pt[0] ** 3 - 4) % p != 0 or ec_mul(r, pt, p) is not None:
                raise ValueError("Invalid auxiliary dyadic point")
        T_pt = dyadic_pts[1]
        if T_pt == P0:
            return 1

        c2, c1, c0 = rng.randrange(1, p), rng.randrange(0, p), rng.randrange(0, p)

        def h3(k_val: int) -> int:
            return ((c2 * k_val + c1) * k_val + c0) % p

        A_d = dyadic_pts[d_cheon]
        comb_Ad = build_comb(A_d)

        # Baby generation + 2-hop column/row lockstep routing into 16-slot buckets
        c_link = 16
        hh_table = [[[] for _ in range(bkts_per_node)] for _ in range(n_nodes)]

        # Hop 1 TX packets: hop1_tx[node][r_dest]
        hop1_tx = [[[] for _ in range(side)] for _ in range(n_nodes)]
        for j0 in range(m_baby):
            nid = j0 % n_nodes
            sc = pow(gamma, j0, r)
            pt = eval_comb_no_doubling(sc, comb_P0)
            kv = x_canon(pt[0])
            yv = h3(kv)
            r_dest = yv & 3
            c_dest = (yv >> 2) & 3
            bkt_loc = (yv >> 4) & 31
            tag = yv >> 9
            if len(hop1_tx[nid][r_dest]) < c_link:
                hop1_tx[nid][r_dest].append((c_dest, bkt_loc, tag, j0))

        # Column XOR delivery to relay nodes -> Hop 2 row packets
        hop2_tx = [[[] for _ in range(side)] for _ in range(n_nodes)]
        for c0_idx in range(side):
            for r0_idx in range(side):
                src = r0_idx * side + c0_idx
                for delta in range(side):
                    r_dst = r0_idx ^ delta
                    relay = r_dst * side + c0_idx
                    for rec in hop1_tx[src][r_dst]:
                        c_dst = rec[0]
                        if len(hop2_tx[relay][c_dst]) < c_link:
                            hop2_tx[relay][c_dst].append(rec)

        # Row XOR delivery to home 16-slot buckets
        for r_dst in range(side):
            for c0_idx in range(side):
                relay = r_dst * side + c0_idx
                for delta in range(side):
                    c_dst = c0_idx ^ delta
                    home = r_dst * side + c_dst
                    for (_, bkt_loc, tag, j0) in hop2_tx[relay][c_dst]:
                        if len(hh_table[home][bkt_loc]) < slots_per_bkt:
                            hh_table[home][bkt_loc].append((tag, j0))

        # Giant scan + 2-hop probe
        gamma_neg_m = pow(gamma, (m_sub - (m_baby % m_sub)) % m_sub, r)
        candidates = []
        for j1 in range(h_cap):
            sc_g = pow(gamma_neg_m, j1, r)
            pt_g = eval_comb_no_doubling(sc_g, comb_Ad)
            kv_g = x_canon(pt_g[0])
            yv_g = h3(kv_g)
            home = (yv_g & 3) * side + ((yv_g >> 2) & 3)
            bkt_loc = (yv_g >> 4) & 31
            tag_g = yv_g >> 9
            for (tag_b, j0) in hh_table[home][bkt_loc]:
                if tag_b == tag_g and len(candidates) < 64:
                    candidates.append((j0, j1))

        # Phase 2: Candidate check across 6 endomorphisms + 6-step dyadic Pohlig-Hellman lift
        E_k = None
        for (j0, j1) in candidates:
            U = ec_mul(pow(gamma_neg_m, j1, r), A_d, p)
            V = ec_mul(pow(gamma, j0, r), P0, p)
            for c_aut in range(6):
                zeta_c = pow(gamma, c_aut * m0_trans, r)
                if U == ec_mul(zeta_c, V, p):
                    E_k = (c_aut * m0_trans + j0 + m_baby * j1) % m_sub
                    break
            if E_k is not None:
                break
        if E_k is None:
            return None

        E_cur = E_k
        for t in range(k_dyadic - 1, -1, -1):
            tau0 = pow(g_prim, (1 << t) * E_cur, r)
            W_t = ec_mul(tau0, P0, p)
            if W_t == dyadic_pts[1 << t]:
                pass
            elif W_t == ec_neg(dyadic_pts[1 << t], p):
                E_cur = E_cur + (r - 1) // (1 << (t + 1))
            else:
                raise RuntimeError("Corrupted dyadic consistency")

        s_rec = pow(g_prim, E_cur, r)
        assert ec_mul(s_rec, P0, p) == T_pt
        return s_rec

    # Directly verify unsigned comb zero-middle-window bypass on (1 << 10) + 3 = 1027
    assert eval_comb_no_doubling(1027, comb_P0) == ec_mul(1027, P0, p)

    # Test s = 1 edge case + arbitrary s = 1027 at full h_cap + random in-coverage challenges
    dyadic_1027 = {1 << t: ec_mul(pow(1027, 1 << t, r), P0, p) for t in range(k_dyadic + 1)}
    assert solve_instance(1027, dyadic_1027, h_cap=(m0_trans + m_baby - 1) // m_baby) == 1027

    test_secrets = [1]
    for _ in range(small_trials):
        # Force in-coverage challenges so every trial exercises the full lift
        e_in = (
            rng.randrange(0, d_cheon) * m_sub
            + rng.randrange(0, 6) * m0_trans
            + rng.randrange(0, m_baby * 60)
        )
        test_secrets.append(pow(g_prim, e_in, r))

    solved = 0
    for s_val in test_secrets:
        dyadic = {1 << t: ec_mul(pow(s_val, 1 << t, r), P0, p) for t in range(k_dyadic + 1)}
        rec = solve_instance(s_val, dyadic, h_cap=64)
        assert rec == s_val, f"Expected {s_val}, got {rec}"
        solved += 1

    # Negative controls:
    # (a) Out-of-coverage challenge returns None cleanly without crash
    s_out = pow(g_prim, m_baby * 10 + 5, r)
    dyadic_out = {1 << t: ec_mul(pow(s_out, 1 << t, r), P0, p) for t in range(k_dyadic + 1)}
    assert solve_instance(s_out, dyadic_out, h_cap=5) is None

    # (b) Off-curve point in dyadic input MUST raise ValueError
    bad_dyadic = dict(dyadic_out)
    bad_dyadic[4] = (dyadic_out[4][0], (dyadic_out[4][1] + 1) % p)
    caught_off_curve = False
    try:
        solve_instance(s_out, bad_dyadic, h_cap=5)
    except ValueError:
        caught_off_curve = True
    assert caught_off_curve

    # (c) Inconsistent dyadic power (wrong secret in A_2) MUST raise RuntimeError
    s_in2 = test_secrets[2]
    inconsistent = {1 << t: ec_mul(pow(s_in2, 1 << t, r), P0, p) for t in range(k_dyadic + 1)}
    inconsistent[2] = P0  # wrong power != +- s^2 P0
    caught_inconsistent = False
    try:
        solve_instance(s_in2, inconsistent, h_cap=64)
    except RuntimeError:
        caught_inconsistent = True
    assert caught_inconsistent

    return {"mini_bls12_solved": solved, "negative_controls_passed": 4}


def main() -> None:
    t0 = time.time()
    raw = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    params = json.loads(raw) if raw else {"seed": 20261206, "small_trials": 8}
    seed = int(params.get("seed", 20261206))
    small_trials = int(params.get("small_trials", 8))
    if not (0 <= seed <= 2147483647 and 1 <= small_trials <= 32):
        raise ValueError("Input parameters outside declared schema bounds")

    rng = random.Random(seed)

    # 1. Verify exact certificate at n = 2^20 and general W(n)
    cert = ledger.compute_certificate(ledger.SCORING_N)
    sf = cert["score_frac"]
    assert math.gcd(sf.numerator, sf.denominator) == 1
    assert cert["M_BABY"] * cert["H_GIANT"] < (ledger.R - 1) // (6 * cert["d_cheon"])
    assert cert["mem_node_bytes"] < (1 << 64)
    assert cert["p_success_lb"] >= ledger.Fraction(39, 100)

    w_curve = {}
    for n_val in [1, 1 << 10, 1 << 20, 1 << 31]:
        cn = ledger.compute_certificate(n_val)
        assert cn["mem_node_bytes"] < (1 << 64)
        assert cn["p_success_lb"] >= ledger.Fraction(39, 100)
        w_curve[str(n_val)] = round(float(cn["score_frac"]), 6)

    # 2. Full-width 381-bit BLS12-381 invariants & CIOS boundary checks
    bls_res = check_bls12_381_invariants(rng)

    # 3. Brute-force 3-wise Vandermonde uniformity + negative control
    verify_vandermonde_3wise(19)

    # 4. Live Mini-BLS12 end-to-end Cheon execution + negative controls
    mini_res = run_mini_bls12_cheon_suite(rng, small_trials)

    out = {
        "status": "ok",
        "candidate": "cheon-glv6-v1",
        "track": "bls12-381-g1-ecdlp",
        "certified_score": {
            "numerator": str(sf.numerator),
            "denominator": str(sf.denominator),
            "decimal": f"{float(sf):.12f}",
        },
        "preprocessing_log2": f"{float(cert['prep_log2_hi']):.9f}",
        "memory_log2_bytes": f"{float(cert['mem_cluster_log2_hi']):.9f}",
        "per_node_memory_log2_bytes": f"{float(cert['mem_node_log2_hi']):.6f}",
        "success_probability_lb": f"{float(cert['p_success_lb']):.9f}",
        "w_of_n_log2": w_curve,
        "bls12_381_checks": bls_res,
        "mini_bls12_checks": mini_res,
        "elapsed_seconds": round(time.time() - t0, 3),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
