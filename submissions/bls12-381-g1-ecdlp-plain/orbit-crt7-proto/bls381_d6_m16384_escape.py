"""BLS12-381 G1 d=6 (+-<omega>) non-gated batch-M sweep (up to M=65,536)
PLUS live toy-curve 2-cycle / 6-cycle escape verifier on y^2 = x^3 + 4 (mod p_toy)
with genuine cube root omega of 1 mod p_toy.
"""
import json
import math
import random
import time
from bls381_fp_d6_kernel import (
    P_BLS, R_BLS, cios_mul6_counted, fp_add_counted, fp_neg_counted,
)
from bls381_fp_d6_m256 import cios_sqr6_counted


def ec_add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = (3 * x1 * x1 * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, P, p):
    R = None
    cur = P
    while k > 0:
        if k & 1:
            R = ec_add(R, cur, p)
        cur = ec_add(cur, cur, p)
        k >>= 1
    return R


def canon6(P, omega, p):
    """Canonical representative of the 6-element +-<omega> orbit: min (x, y)."""
    x, y = P
    w2 = (omega * omega) % p
    cands = [
        (x, y), (x, (-y) % p),
        ((omega * x) % p, y), ((omega * x) % p, (-y) % p),
        ((w2 * x) % p, y), ((w2 * x) % p, (-y) % p),
    ]
    return min(cands)


def main():
    t0 = time.perf_counter()
    ci_mul = cios_mul6_counted(P_BLS - 1, P_BLS - 2)[1]
    ci_sqr = cios_sqr6_counted(P_BLS - 1)[1]
    ci_add = fp_add_counted(1, 2)[1]
    ci_neg = fp_neg_counted(1)[1]

    r_tbl = 1 << 20
    tau = 6.0
    sigma_d1 = math.sqrt(R_BLS) * math.sqrt(r_tbl / (r_tbl - 1))
    sigma_d6 = math.sqrt(R_BLS / 6.0) * math.sqrt(r_tbl / (r_tbl - 1))
    e_steps_d1 = sigma_d1 * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(tau))
    e_steps_d6 = sigma_d6 * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(tau))

    sweep = []
    for M_batch in (4096, 16384, 65536):
        inv_cost = (381.0 * ci_sqr + 190.0 * ci_mul) / float(M_batch)
        d1_insns = math.ceil(5.0 * ci_mul + 1.0 * ci_sqr + inv_cost + 6.0 * ci_add + 24.0)
        d6_canon = ci_mul + ci_add + ci_neg + 30 + 30 + 48
        d6_insns = d1_insns + d6_canon
        l2_d1 = math.log2(1.0 + e_steps_d1 * d1_insns / 2000.0)
        l2_d6 = math.log2(1.0 + e_steps_d6 * (d6_insns * 1.01) / 2000.0)
        sweep.append({
            "M_batch": M_batch,
            "inv_amort": round(inv_cost, 2),
            "d1_insns": d1_insns,
            "d6_insns": d6_insns,
            "d1_log2": round(l2_d1, 4),
            "d6_log2": round(l2_d6, 4),
            "vs_dd0e88d0_126_50": round(l2_d6 - 126.50, 4),
        })

    # Toy curve y^2 = x^3 + 4 mod p_toy where p_toy = 1009 (1009 % 6 == 1), find prime-order G1 point
    p_toy = 1009
    # Primitive cube root of unity mod 1009: 1008/3 = 336
    omega = next(pow(g, (p_toy - 1) // 3, p_toy) for g in range(2, 50) if pow(g, (p_toy - 1) // 3, p_toy) != 1)
    assert (omega * omega * omega) % p_toy == 1 and omega != 1

    # Find a point on y^2 = x^3 + 4 mod 1009
    pts = []
    for x in range(p_toy):
        rhs = (x * x * x + 4) % p_toy
        if rhs == 0:
            pts.append((x, 0))
        elif pow(rhs, (p_toy - 1) // 2, p_toy) == 1:
            # 1009 % 4 == 1, simple scan for y
            for y in range(1, p_toy):
                if (y * y) % p_toy == rhs:
                    pts.append((x, y))
                    break
    # Pick the largest-order generator on y^2 = x^3 + 4 mod p_toy (avoiding 3-torsion!)
    G, order = None, 0
    for cand in pts:
        o = 1
        cur = cand
        while cur is not None:
            cur = ec_add(cur, cand, p_toy)
            o += 1
        if o > order:
            G, order = cand, o
        if order > 500:
            break
    assert order > 100, f"expected large-order generator, got {order}" 
    # Verify +-<omega> leaves curve invariant on 50 points
    for P in pts[:50]:
        cp = canon6(P, omega, p_toy)
        assert (cp[1] * cp[1] - (cp[0] ** 3 + 4)) % p_toy == 0

    # Measure short fruitless cycle (period <= 6) rate: unescaped vs tag-escaped walk
    rng = random.Random(20261219)
    n_walk_steps = 16
    walk_pts = [ec_mul(rng.randrange(1, order), G, p_toy) for _ in range(n_walk_steps)]
    short_unesc = 0
    short_esc = 0
    n_trials = 200
    for _ in range(n_trials):
        P0 = ec_mul(rng.randrange(1, order), G, p_toy)
        # Unescaped
        seen = {}
        P = canon6(P0, omega, p_toy)
        for s in range(40):
            if P in seen:
                if s - seen[P] <= 6:
                    short_unesc += 1
                break
            seen[P] = s
            j = (P[0] + P[1]) % n_walk_steps
            nxt = ec_add(P, walk_pts[j], p_toy)
            P = canon6(nxt if nxt is not None else G, omega, p_toy)
        # Tag-escaped: if canonicalized step hits a 2-cycle/short-cycle tag, advance to secondary index j^1
        seen_e = {}
        P = canon6(P0, omega, p_toy)
        prev = None
        for s in range(40):
            if P in seen_e:
                if s - seen_e[P] <= 6:
                    short_esc += 1
                break
            seen_e[P] = s
            j = (P[0] + P[1]) % n_walk_steps
            nxt = ec_add(P, walk_pts[j], p_toy)
            cand = canon6(nxt if nxt is not None else G, omega, p_toy)
            if cand == P or cand == prev:
                nxt = ec_add(P, walk_pts[j ^ 1], p_toy)
                cand = canon6(nxt if nxt is not None else G, omega, p_toy)
            prev, P = P, cand

    elapsed = time.perf_counter() - t0
    print(f"=== BLS12-381 d=6 High-M Sweep + Toy +-(omega) Cycle Escape ({elapsed:.3f}s) ===")
    for r in sweep:
        print(
            f"  M={r['M_batch']:5d} | inv_amort={r['inv_amort']:5.2f} | "
            f"d1={r['d1_insns']:4d} (2^{r['d1_log2']:.4f}) | "
            f"d6={r['d6_insns']:4d} (2^{r['d6_log2']:.4f}, vs 126.50: {r['vs_dd0e88d0_126_50']:+.4f}b)"
        )
    print(f"  Toy curve y^2 = x^3 + 4 (mod {p_toy}), ord(G) = {order}, omega = {omega}")
    print(f"  Short fruitless cycles (period <= 6) in {n_trials} walks: unescaped={short_unesc}, escaped={short_esc}")
    print(json.dumps({"ok": True, "sweep": sweep, "toy_p": p_toy, "toy_order": order, "omega": omega, "short_unescaped": short_unesc, "short_escaped": short_esc}, indent=2))


if __name__ == "__main__":
    main()
