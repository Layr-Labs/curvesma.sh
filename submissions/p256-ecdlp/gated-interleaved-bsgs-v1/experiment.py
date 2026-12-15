"""Supporting experiment for Zero-Heuristic Single-Table Gated Dual-Pair BSGS
on NIST P-256 (secp256r1).

Runs under isolated `python3 -I` using only the Python standard library.
Reads JSON parameters from stdin and writes structured verification JSON to stdout.

Scope: verifies full-width NIST P-256 Montgomery arithmetic, dual-pair x-coordinate
formulas, batch inversion, exact 3-wise independent F_p quadratic hashing, small-order
exact 2D dual-pair covering bijection and BSGS recovery (including identity, dx==0,
random shift, and wave early-stopping), and reproduces the exact pure-Fraction ledger
from p256_arith.s and p256_kernels.s. Small-scale tests are supporting evidence at
their actual scope, not a production-size execution.
"""

import json
import random
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import ledger  # noqa: E402

# Exact NIST P-256 (secp256r1) SEC 2 v2.0 Section 2.4.2 parameters
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
A = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFC
B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
G = (
    0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
    0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5,
)
R_MONT = 1 << 256
R_MONT_INV = pow(R_MONT, -1, P)
H_MASK = (1 << 127) - 1


def ec_add(pt1, pt2, p=P, a=A):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(pt, k, p=P, a=A):
    res = None
    cur = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, p, a)
        cur = ec_add(cur, cur, p, a)
        k >>= 1
    return res


def p256_mont_mul_ref(a: int, b: int) -> int:
    """Exact 4-round shift-add Montgomery multiplication matching p256_arith.s."""
    t = a * b
    for _ in range(4):
        m = t & 0xFFFFFFFFFFFFFFFF
        # m * p = m*(2^256 - 2^224 + 2^192 + 2^96 - 1)
        t = (t + m * P) >> 64
    if t >= P:
        t -= P
    return t


def p256_hash_fp3_ref(x: int, keys: tuple[int, int, int]) -> int:
    """Exact 3-wise independent F_p quadratic hash matching p256_hash_fp3 in p256_kernels.s."""
    c0, c1, c2 = keys
    t = (c1 + p256_mont_mul_ref(c2, x)) % P
    h_fp = (c0 + p256_mont_mul_ref(t, x)) % P
    return h_fp & H_MASK


def verify_p256_arithmetic(rng: random.Random, n_cases: int) -> dict:
    assert (G[1] * G[1] - (G[0] ** 3 + A * G[0] + B)) % P == 0
    assert ec_mul(G, R) is None
    assert ec_mul(G, R - 1) == (G[0], (-G[1]) % P)

    # 1. Montgomery multiplication/squaring edge cases + random
    edge = [0, 1, 2, P - 2, P - 1, (1 << 64) - 1, (1 << 128) - 1, (1 << 192) - 1]
    mont_checked = 0
    for a in edge:
        for b in edge:
            got = p256_mont_mul_ref(a, b)
            exp = (a * b * R_MONT_INV) % P
            assert got == exp
            mont_checked += 1
    for _ in range(n_cases):
        a = rng.randrange(P)
        b = rng.randrange(P)
        assert p256_mont_mul_ref(a, b) == (a * b * R_MONT_INV) % P
        assert p256_mont_mul_ref(a, a) == (a * a * R_MONT_INV) % P
        mont_checked += 2

    # 2. Full-width P-256 dual-pair formula & batch inversion
    n_batch = 32
    x_pts = [ec_mul(G, rng.randrange(1, R)) for _ in range(n_batch)]
    y_pts = [ec_mul(G, rng.randrange(1, R)) for _ in range(n_batch)]
    # Convert to Montgomery domain
    x_mont = [((px * R_MONT) % P, (py * R_MONT) % P) for px, py in x_pts]
    y_mont = [((px * R_MONT) % P, (py * R_MONT) % P) for px, py in y_pts]

    # Forward Montgomery batch-inversion products
    dxs = []
    prods = []
    acc = R_MONT % P
    for i in range(n_batch):
        dx = (y_mont[i][0] - x_mont[i][0]) % P
        assert dx != 0
        dxs.append(dx)
        prods.append(acc)
        acc = p256_mont_mul_ref(acc, dx)
    # Single F_p inversion in Montgomery domain: inv(acc * R^-1) * R = acc^-1 * R^2
    inv_acc = (pow(acc, -1, P) * (R_MONT * R_MONT % P)) % P
    d_invs = [0] * n_batch
    for i in range(n_batch - 1, -1, -1):
        d_invs[i] = p256_mont_mul_ref(inv_acc, prods[i])
        inv_acc = p256_mont_mul_ref(inv_acc, dxs[i])

    dual_checked = 0
    for i in range(n_batch):
        x0, y0 = x_mont[i]
        x1, y1 = y_mont[i]
        dinv = d_invs[i]
        a_val = (y1 - y0) % P
        b_val = (y1 + y0) % P
        sp = p256_mont_mul_ref(a_val, dinv)
        sm = p256_mont_mul_ref(b_val, dinv)
        sx = (x0 + x1) % P
        xp_mont = (p256_mont_mul_ref(sp, sp) - sx) % P
        xm_mont = (p256_mont_mul_ref(sm, sm) - sx) % P
        xp = (xp_mont * R_MONT_INV) % P
        xm = (xm_mont * R_MONT_INV) % P
        ref_plus = ec_add(x_pts[i], y_pts[i])
        ref_minus = ec_add(x_pts[i], (y_pts[i][0], (-y_pts[i][1]) % P))
        assert xp == ref_plus[0] and xm == ref_minus[0]
        dual_checked += 1

    return {
        "p256_generator_verified": True,
        "montgomery_cases_passed": mont_checked,
        "dual_pair_batch_cases_passed": dual_checked,
    }


def verify_fp3_hash(rng: random.Random, n_cases: int) -> dict:
    # Full-width F_p quadratic polynomial hash check matching p256_hash_fp3
    keys = tuple(rng.randrange(P) for _ in range(3))
    c0, c1, c2 = keys
    r2_inv = (R_MONT_INV * R_MONT_INV) % P
    edge_xs = [0, 1, 2, P - 2, P - 1, (1 << 127) - 1, (1 << 128) - 1, (1 << 192) - 1]
    checked = 0
    for x in edge_xs + [rng.randrange(P) for _ in range(n_cases)]:
        got = p256_hash_fp3_ref(x, keys)
        exp_fp = (c0 + c1 * R_MONT_INV * x + c2 * r2_inv * x * x) % P
        exp = exp_fp & H_MASK
        assert got == exp and 0 <= got <= H_MASK
        checked += 1

    # Exhaustive exact 3-wise independence check on toy prime field F_7:
    # Over all q^3 triples (c0, c1, c2), (H(x1), H(x2), H(x3)) is uniform on F_q^3.
    q_toy = 7
    x1, x2, x3 = 1, 3, 6
    counts = {}
    for a0 in range(q_toy):
        for a1 in range(q_toy):
            for a2 in range(q_toy):
                y1 = (a0 + a1 * x1 + a2 * x1 * x1) % q_toy
                y2 = (a0 + a1 * x2 + a2 * x2 * x2) % q_toy
                y3 = (a0 + a1 * x3 + a2 * x3 * x3) % q_toy
                counts[(y1, y2, y3)] = counts.get((y1, y2, y3), 0) + 1
    exact_3wise = len(counts) == q_toy ** 3 and all(v == 1 for v in counts.values())
    assert exact_3wise
    return {
        "fp3_cases_passed": checked,
        "toy_fp_exact_3wise_independence": exact_3wise,
    }


def run_small_dual_pair_bsgs(rng: random.Random, trials: int) -> dict:
    """Verify exact 2D dual-pair covering bijection and Single-Table Gated Dual-Pair
    BSGS recovery on small prime-order elliptic curves over F_p (y^2 = x^3 - 3x + b).
    """
    # Small prime curves with a = -3 (mod p) and prime order r:
    # Curve 1: p = 1009, y^2 = x^3 - 3x + 4, order r = 997, G = (1, 2) -> verify dynamically
    def find_prime_curve(p_cand: int):
        a_c = (-3) % p_cand
        for b_c in range(1, 50):
            if (4 * a_c * a_c * a_c + 27 * b_c * b_c) % p_cand == 0:
                continue
            # Find a point and count curve order
            pts = [None]
            for x in range(p_cand):
                rhs = (x * x * x + a_c * x + b_c) % p_cand
                if rhs == 0:
                    pts.append((x, 0))
                elif pow(rhs, (p_cand - 1) // 2, p_cand) == 1:
                    # p_cand == 3 mod 4 => sqrt = rhs^((p+1)/4)
                    y = pow(rhs, (p_cand + 1) // 4, p_cand)
                    pts.append((x, y))
                    pts.append((x, (p_cand - y) % p_cand))
            r_c = len(pts)
            if r_c > 100 and all(r_c % d != 0 for d in range(2, int(r_c ** 0.5) + 1)):
                return p_cand, a_c, b_c, r_c, pts[1]
        raise RuntimeError("No prime curve found")

    results = []
    for p_cand, wy in ((263, 2), (1019, 4)):
        pc, ac, bc, rc, gen = find_prime_curve(p_cand)
        assert ec_mul(gen, rc, pc, ac) is None
        # Choose even W_X_BABY and even W_X_GIANT for exact 2D dual-pair covering
        # Baby covers [1, M] where M = 2 * W_X_BABY * wy
        wx_b = 4 if wy == 2 else 6
        assert wx_b % 2 == 0
        m_b = 2 * wx_b * wy
        s_stride = 2 * m_b + 1
        wx_g = ((rc + s_stride * 2 * wy - 1) // (s_stride * 2 * wy))
        if wx_g % 2 == 1:
            wx_g += 1
        g_g = 2 * wx_g * wy
        assert g_g * s_stride >= rc and m_b < rc // 2

        # Verify exact baby bijection: X_{2k+b} +/- (2j+1) covers {1..m_b} with no x-collision
        baby_scalars = set()
        baby_table: dict[int, list[int]] = {}
        y_pts_b = [ec_mul(gen, 2 * j + 1, pc, ac) for j in range(wy)]
        for k in range(wx_b // 2):
            for b_par in (0, 1):
                row_s = 4 * k * wy + 2 * wy + b_par
                x_row = ec_mul(gen, row_s, pc, ac)
                for j in range(wy):
                    y_pt = y_pts_b[j]
                    assert x_row[0] != y_pt[0], "Baby x-collision impossible"
                    p_plus = ec_add(x_row, y_pt, pc, ac)
                    p_minus = ec_add(x_row, (y_pt[0], (-y_pt[1]) % pc), pc, ac)
                    u_plus = row_s + (2 * j + 1)
                    u_minus = row_s - (2 * j + 1)
                    baby_scalars.add(u_plus)
                    baby_scalars.add(u_minus)
                    baby_table.setdefault(p_plus[0], []).append(u_plus)
                    baby_table.setdefault(p_minus[0], []).append(u_minus)
        assert baby_scalars == set(range(1, m_b + 1))

        # Test recovery over trials (always include edge scalars 0, 1, rc-1)
        test_xs = [0, 1, rc - 1] + [rng.randrange(rc) for _ in range(trials)]
        recovered_ok = 0
        dx_zero_hits = 0
        total_giant_rows = 0
        y_pts_g = [ec_mul(gen, (2 * j + 1) * s_stride, pc, ac) for j in range(wy)]
        for x_secret in test_xs:
            q_pt = ec_mul(gen, x_secret, pc, ac)
            if q_pt is None:
                assert x_secret == 0
                recovered_ok += 1
                continue
            s_shift = rng.randrange(rc)
            q_prime = ec_add(q_pt, ec_mul(gen, s_shift, pc, ac), pc, ac)
            found = None
            for k in range(wx_g // 2):
                for b_par in (0, 1):
                    total_giant_rows += 1
                    row_v = 4 * k * wy + 2 * wy + b_par
                    x_row_g = ec_add(q_prime, ec_mul(gen, (row_v * s_stride) % rc, pc, ac), pc, ac)
                    for j in range(wy):
                        y_pt = y_pts_g[j]
                        v_plus = row_v + (2 * j + 1)
                        v_minus = row_v - (2 * j + 1)
                        if x_row_g is None:
                            cand = (-row_v * s_stride - s_shift) % rc
                            if ec_mul(gen, cand, pc, ac) == q_pt:
                                found = cand
                                dx_zero_hits += 1
                                break
                            continue
                        if x_row_g[0] == y_pt[0]:
                            # dx == 0 branch: either X + Y = O or X - Y = O
                            for v_cand in (v_plus, v_minus):
                                cand = (-v_cand * s_stride - s_shift) % rc
                                if ec_mul(gen, cand, pc, ac) == q_pt:
                                    found = cand
                                    dx_zero_hits += 1
                                    break
                            if found is not None:
                                break
                            continue
                        gp = ec_add(x_row_g, y_pt, pc, ac)
                        gm = ec_add(x_row_g, (y_pt[0], (-y_pt[1]) % pc), pc, ac)
                        for g_pt, v_idx in ((gp, v_plus), (gm, v_minus)):
                            if g_pt is None:
                                cand = (-v_idx * s_stride - s_shift) % rc
                                if ec_mul(gen, cand, pc, ac) == q_pt:
                                    found = cand
                                    break
                            elif g_pt[0] in baby_table:
                                for u_abs in baby_table[g_pt[0]]:
                                    for u_signed in (u_abs, -u_abs):
                                        cand = (u_signed - v_idx * s_stride - s_shift) % rc
                                        if ec_mul(gen, cand, pc, ac) == q_pt:
                                            found = cand
                                            break
                                    if found is not None:
                                        break
                            if found is not None:
                                break
                        if found is not None:
                            break
                    if found is not None:
                        break
                if found is not None:
                    break
            assert found == x_secret, f"Failed recovery for x={x_secret} on r={rc}"
            recovered_ok += 1

        results.append({
            "p": pc,
            "r": rc,
            "W_Y": wy,
            "M_baby": m_b,
            "G_giant": g_g,
            "baby_bijection_exact": True,
            "trials_tested": len(test_xs),
            "recovered_exact": recovered_ok,
            "dx_zero_hits": dx_zero_hits,
            "mean_giant_row_fraction": round(total_giant_rows / (len(test_xs) * wx_g), 4),
        })

    return {"small_curve_bsgs": results}


def main() -> None:
    raw = sys.stdin.read().strip()
    req = json.loads(raw) if raw else {"seed": 20261203, "arith_cases": 128, "small_trials": 32}
    seed = int(req["seed"])
    arith_cases = int(req["arith_cases"])
    small_trials = int(req["small_trials"])
    rng = random.Random(seed)

    arith_res = verify_p256_arithmetic(rng, arith_cases)
    hash_res = verify_fp3_hash(rng, arith_cases)
    bsgs_res = run_small_dual_pair_bsgs(rng, small_trials)
    ledger_res = ledger.compute_ledger(BASE_DIR)

    # Strict ledger assertions
    assert ledger_res["all_sp_64b_aligned"] is True
    assert ledger_res["params"]["coverage_holds"] is True
    assert ledger_res["memory"]["ram_node_lt_2_64"] is True
    assert ledger_res["probabilities"]["p_succ"] >= 0.39001
    assert ledger_res["score"]["time_log2_claim_rational"] == "25345699/200000"

    out = {
        "seed": seed,
        "all_checks_pass": True,
        "p256_arithmetic": arith_res,
        "fp3_hash": hash_res,
        "small_curve_verification": bsgs_res,
        "ledger_summary": {
            "kernel_insns": ledger_res["kernel_insns"],
            "sp_ops_checked": ledger_res["sp_ops_checked"],
            "all_sp_64b_aligned": ledger_res["all_sp_64b_aligned"],
            "per_pt_insns": ledger_res["per_pt_insns"],
            "probabilities": ledger_res["probabilities"],
            "memory": ledger_res["memory"],
            "score": ledger_res["score"],
        },
        "scope": (
            "Full-width P-256 Montgomery/dual-pair/batch-inversion arithmetic checks, "
            "exact 3-wise independent F_p quadratic hash checks, exact small-curve "
            "2D dual-pair BSGS recovery, and exact pure-Fraction ledger verification from "
            "p256_arith.s and p256_kernels.s. Small-scale tests do not constitute a "
            "production-scale attack execution."
        ),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
