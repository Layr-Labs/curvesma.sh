"""Toy-scope checks for the P-256 early-stop paired-leaf design.

This does NOT establish production cost bounds. It checks, on a small
elliptic curve with prime-order subgroup, that:
  * paired leaves R+T and R-T share a denominator and give correct x-coords;
  * an x-coordinate collision between leaves with known relation
    coefficients recovers the discrete logarithm;
  * the score arithmetic in proof.md recomputes from the stated ledger.
Standard library only. Input: {"seed": int} on stdin.
"""
import json
import math
import random
import sys
from fractions import Fraction

# Small curve y^2 = x^3 - 3x + b over Fp, chosen with a prime-order subgroup.
# We search deterministically for a suitable small example at runtime.
def find_curve():
    for p in range(2000, 20000):
        # primality by trial division (toy scope)
        if any(p % d == 0 for d in range(2, int(p ** 0.5) + 1)):
            continue
        for b in range(1, 50):
            # count points
            squares = {}
            for y in range(p):
                squares.setdefault((y * y) % p, []).append(y)
            pts = []
            for x in range(p):
                rhs = (x * x * x - 3 * x + b) % p
                for y in squares.get(rhs, []):
                    pts.append((x, y))
            n = len(pts) + 1
            # want n = 2 * prime (cofactor 2), prime > 500
            if n % 2 == 0:
                q = n // 2
                if q > 500 and all(q % d for d in range(2, int(q ** 0.5) + 1)):
                    return p, b, pts, q
    raise AssertionError("no toy curve found")

P_FIELD, B_CURVE, POINTS, ORDER = find_curve()

def add(Pt, Qt):
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % P_FIELD == 0:
        return None
    if Pt == Qt:
        lam = (3 * x1 * x1 - 3) * pow(2 * y1, -1, P_FIELD) % P_FIELD
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, P_FIELD) % P_FIELD
    x3 = (lam * lam - x1 - x2) % P_FIELD
    y3 = (lam * (x1 - x3) - y1) % P_FIELD
    return (x3, y3)

def mul(k, Pt):
    k %= ORDER
    R = None
    while k:
        if k & 1:
            R = add(R, Pt)
        Pt = add(Pt, Pt)
        k >>= 1
    return R

def neg(Pt):
    return None if Pt is None else (Pt[0], (-Pt[1]) % P_FIELD)


def block_simulation(seed):
    """Abstract block-structure simulation in Z_{2N} with negation classes.

    Symmetric step set S={0,+/-T_j}; leaves R+S per block.  Checks that
    simulated success matches the corrected model 1-exp(-L^2/(4N)) and
    not the naive Poisson model 1-exp(-L^2/(2N)).
    """
    rng = random.Random(seed ^ 0x5eed)
    N, m, trials = 200000, 32, 200
    K = 2 * m + 1
    results = {}
    for Lmult in (2.0, 4.0):
        blocks = int(Lmult * math.sqrt(N)) // K
        succ = 0
        for _ in range(trials):
            S = [0]
            for _ in range(m):
                t = rng.randrange(2 * N)
                S.append(t); S.append((-t) % (2 * N))
            seen = set(); hit = False
            for _b in range(blocks):
                R = rng.randrange(2 * N)
                for s in S:
                    v = (R + s) % (2 * N)
                    key = v if v <= N else 2 * N - v
                    if key in seen:
                        hit = True; break
                    seen.add(key)
                if hit: break
            succ += hit
        sim = succ / trials
        corrected = 1.0 - math.exp(-Lmult ** 2 / 4.0)
        naive = 1.0 - math.exp(-Lmult ** 2 / 2.0)
        assert abs(sim - corrected) < 0.09, (Lmult, sim, corrected)
        assert abs(sim - corrected) < abs(sim - naive), (Lmult, sim)
        results[str(Lmult)] = {"simulated": sim, "corrected_model": corrected,
                               "naive_model": naive}
    return results


def main():
    seed = json.load(sys.stdin).get("seed", 1)
    rng = random.Random(seed)
    # generator of prime-order subgroup: double a random point until order q
    while True:
        cand = POINTS[rng.randrange(len(POINTS))]
        G = add(cand, cand)
        if G is not None and mul(ORDER, G) is None:
            break
    secret = rng.randrange(1, ORDER)
    Q = mul(secret, G)

    # Fixed set of random step points T_j = [a_j]G + [b_j]Q, known coeffs.
    # (A common arithmetic-progression step across blocks would cluster
    # collisions into interval overlaps and break the birthday model;
    # a fixed random step set with random midpoints does not.)
    m = 24
    step_pts = [None]
    step_coeffs = [None]
    for j in range(1, m + 1):
        aj = rng.randrange(ORDER); bj = rng.randrange(ORDER)
        step_pts.append(add(mul(aj, G), mul(bj, Q)))
        step_coeffs.append((aj, bj))

    # Paired-leaf formula check + collision search with early stopping.
    table = {}
    recovered = None
    leaves_seen = 0
    # cap leaves at 6*sqrt(N), N=(ORDER-1)/2 classes under negation
    cap = int(6 * math.sqrt((ORDER - 1) / 2)) + 10
    while leaves_seen < cap and recovered is None:
        a0 = rng.randrange(ORDER)
        b0 = rng.randrange(ORDER)
        R = add(mul(a0, G), mul(b0, Q))
        if R is None:
            continue
        block = [(R, a0, b0)]
        for j in range(1, m + 1):
            Tj = step_pts[j]
            if Tj is None or R[0] == Tj[0]:
                continue
            d = (R[0] - Tj[0]) % P_FIELD
            inv_d = pow(d, -1, P_FIELD)
            for sign in (+1, -1):
                # leaf = R + sign*Tj ; lambda = (y_R - sign*y_T)/(x_R-x_T)
                lam = (R[1] - sign * Tj[1]) * inv_d % P_FIELD
                x_leaf = (lam * lam - R[0] - Tj[0]) % P_FIELD
                # verify against direct group arithmetic
                direct = add(R, Tj if sign > 0 else neg(Tj))
                assert direct is not None and direct[0] == x_leaf
                aj, bj = step_coeffs[j]
                block.append((direct, (a0 + sign * aj) % ORDER,
                              (b0 + sign * bj) % ORDER))
        for pt, acoef, bcoef in block:
            leaves_seen += 1
            key = pt[0]
            if key in table:
                a2, b2 = table[key]
                # pt = +/- other  =>  a + b*x = +/- (a2 + b2*x) (mod ORDER)
                for sgn in (+1, -1):
                    den = (bcoef - sgn * b2) % ORDER
                    if den == 0:
                        continue
                    cand_x = ((sgn * a2 - acoef) * pow(den, -1, ORDER)) % ORDER
                    if mul(cand_x, G) == Q:
                        recovered = cand_x
                        break
                if recovered is not None:
                    break
            else:
                table[key] = (acoef, bcoef)
    assert recovered == secret, "secret not recovered"
    # Score arithmetic recomputation (production ledger from proof.md)
    per_leaf = 209 + 139 + 139 + 35 + 12 + 24 + 5
    assert per_leaf == 563
    sqrt_n_log2 = 127.5
    cap_mult = 6.0
    # Corrected clustering model: s(L)=1-exp(-L^2/(4N))
    s_cap = 1.0 - math.exp(-cap_mult ** 2 / 4.0)
    emin = math.sqrt(math.pi) * math.erf(cap_mult / 2.0)
    p_gate = 0.3902
    assert p_gate * s_cap >= 0.39015
    expected_leaves_log2 = sqrt_n_log2 + math.log2(p_gate * emin)
    score = expected_leaves_log2 + math.log2(per_leaf / 1000.0)
    assert score < 126.20, score
    sim = block_simulation(seed)
    print(json.dumps({
        "paired_leaf_formula_checked": True,
        "collision_recovered_secret": recovered == secret,
        "leaves_seen_toy": leaves_seen,
        "block_simulation": sim,
        "per_leaf_instructions": per_leaf,
        "s_cap": s_cap,
        "p_gate": p_gate,
        "success_lower_bound_model": p_gate * s_cap,
        "expected_leaves_log2": expected_leaves_log2,
        "recomputed_score": score,
        "claimed_score": 126.20,
        "all_checks_pass": True,
        "scope": "toy curve + block simulation + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))

if __name__ == "__main__":
    main()
