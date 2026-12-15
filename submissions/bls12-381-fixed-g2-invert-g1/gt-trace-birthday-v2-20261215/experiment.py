#!/usr/bin/env python3
"""Toy checks for the GT gated early-stop birthday design (v2).

1. Toy Fp12 tower (p=211, GT order 229): coeff0 Frobenius-invariant,
   conjugation is inversion on cyclotomic elements, coeff0 collision
   recovers the secret via the 12 Frobenius exponent equations.
2. Abstract block-structure simulation in Z_r with 12-fold orbit keys
   and symmetric step set S={0,+/-t_j}: measured success at
   L=1.5 sqrt(N) compared with the derived model
   s(L)=1-exp(-11 L^2/(24 N)) and with the incorrect halved-exponent
   model 1-exp(-L^2/(4N)). Also measures dangerous-set sizes
   |p^k S - S|/K^2 per Frobenius channel k.
3. Score arithmetic recomputation.
Does not validate production heuristics or assembly counts.
"""
import json, math, random, sys

P, R = 211, 229
COFACTOR = (P**12 - 1) // R

def mul(a, b):
    p = P
    def m2(x, y): return ((x[0]*y[0]-x[1]*y[1]) % p, (x[0]*y[1]+x[1]*y[0]) % p)
    def a2(x, y): return ((x[0]+y[0]) % p, (x[1]+y[1]) % p)
    def xi(x): return ((x[0]-x[1]) % p, (x[0]+x[1]) % p)
    def m6(x, y):
        r = [(0, 0)] * 5
        for i in range(3):
            for j in range(3):
                r[i+j] = a2(r[i+j], m2(x[i], y[j]))
        for k in (4, 3):
            r[k-3] = a2(r[k-3], xi(r[k]))
        return tuple(r[:3])
    def a6(x, y): return tuple(a2(x[i], y[i]) for i in range(3))
    def vmul(x): return (xi(x[2]), x[0], x[1])
    A = [tuple(a[i*2:(i+1)*2]) for i in range(6)]
    B = [tuple(b[i*2:(i+1)*2]) for i in range(6)]
    lo = a6(m6(tuple(A[:3]), tuple(B[:3])), vmul(m6(tuple(A[3:]), tuple(B[3:]))))
    hi = a6(m6(tuple(A[:3]), tuple(B[3:])), m6(tuple(A[3:]), tuple(B[:3])))
    out = []
    for part in (lo, hi):
        for c in part: out.extend(c)
    return tuple(out)

ONE = tuple([1] + [0]*11)
def power(a, e):
    r = ONE
    while e:
        if e & 1: r = mul(r, a)
        a = mul(a, a); e >>= 1
    return r
def conj(a): return tuple(a[i] if i < 6 else (-a[i]) % P for i in range(12))

def toy_tower(rng):
    g = ONE
    while g == ONE:
        g = power(tuple(rng.randrange(P) for _ in range(12)), COFACTOR)
    assert power(g, R) == ONE
    trace_ok = power(g, P)[0] == g[0]
    inv_ok = mul(g, conj(g)) == ONE
    assert trace_ok and inv_ok and pow(P, 6, R) == R - 1
    secret = rng.randrange(1, R)
    z = power(g, secret)
    steps = []
    for _ in range(16):
        aj, bj = rng.randrange(R), rng.randrange(R)
        T = mul(power(g, aj), power(z, bj))
        steps.append((T, conj(T), aj, bj))
    seen, recovered, leaves = {}, None, 0
    cap = 40 * int(math.sqrt(R)) + 100
    while recovered is None and leaves < cap:
        a0, b0 = rng.randrange(R), rng.randrange(R)
        mid = mul(power(g, a0), power(z, b0))
        block = [(mid, a0, b0)]
        for T, Tinv, aj, bj in steps:
            block.append((mul(mid, T), (a0+aj) % R, (b0+bj) % R))
            block.append((mul(mid, Tinv), (a0-aj) % R, (b0-bj) % R))
        for leaf, ai, bi in block:
            leaves += 1
            key = leaf[0]
            if key in seen:
                ak, bk, leaf_k = seen[key]
                for k in range(12):
                    f = pow(P, k, R)
                    if power(leaf_k, f) != leaf: continue
                    denom = (bi - f*bk) % R
                    if denom == 0: continue
                    cand = (f*ak - ai) * pow(denom, -1, R) % R
                    if power(g, cand) == z:
                        recovered = cand; break
                if recovered is not None: break
            else:
                seen[key] = (ai, bi, leaf)
    assert recovered == secret
    return trace_ok, inv_ok, leaves

def block_simulation(rng):
    # Abstract exponent-space model: prime r, multiplier of order 12,
    # orbit key min(p^k v), symmetric step set, random midpoints.
    r, mult = 5000077, 3732355
    assert pow(mult, 6, r) == r - 1 and pow(mult, 12, r) == 1
    N = r / 12
    m, K = 8, 17  # toy m; production m=2^20. Clustering factor is
    # m-independent while K^2 << r; dangerous-set ratios use m=64
    # dangerous-set sizes |p^k S - S| / K^2, larger m for resolution
    S = [0]
    for _ in range(64):
        t = rng.randrange(r); S += [t, (-t) % r]
    ratios = []
    for k in range(12):
        pk = pow(mult, k, r)
        A = {(pk * sp - s) % r for sp in S for s in S}
        ratios.append(round(len(A) / len(S)**2, 3))
    assert ratios[0] < 0.55 and ratios[6] < 0.55
    assert all(ratios[k] > 0.95 for k in range(12) if k not in (0, 6))
    Lmult, trials = 1.5, 4000
    blocks = max(1, int(Lmult * math.sqrt(N)) // K)
    succ = 0
    for _ in range(trials):
        S = [0]
        for _ in range(m):
            t = rng.randrange(r); S += [t, (-t) % r]
        seen, hit = set(), False
        for _b in range(blocks):
            Rm = rng.randrange(r)
            for s in S:
                v = (Rm + s) % r; key = v; w = v
                for _k in range(11):
                    w = w * mult % r
                    if w < key: key = w
                if key in seen: hit = True; break
                seen.add(key)
            if hit: break
        succ += hit
    sim = succ / trials
    model = 1 - math.exp(-11 * Lmult**2 / 24)
    halved = 1 - math.exp(-Lmult**2 / 4)
    assert abs(sim - model) < 0.035, (sim, model)
    assert abs(sim - model) < abs(sim - halved)
    return ratios, sim, model, halved

def main():
    data = json.load(sys.stdin)
    rng = random.Random(int(data["seed"]))
    trace_ok, inv_ok, leaves = toy_tower(rng)
    ratios, sim, model, halved = block_simulation(rng)
    per_leaf = 23152
    sqrt_n_log2 = 125.636063
    s_cap = 1.0 - math.exp(-11 * 36 / 24)
    p_gate = 0.3902
    emin = math.sqrt(6 * math.pi / 11)  # E[min(T,6sqrtN)]/sqrtN, erf corr < 1e-7
    expected_leaves_log2 = sqrt_n_log2 + math.log2(p_gate * emin)
    score = expected_leaves_log2 + math.log2(per_leaf / 20000.0)
    assert score < 125.00, score
    print(json.dumps({
        "toy_tower": {"p": P, "gt_order": R},
        "coeff0_frobenius_invariant": trace_ok,
        "conjugation_is_inversion": inv_ok,
        "collision_recovered_secret": True,
        "dangerous_set_ratios_by_channel": ratios,
        "block_sim_success_L1.5": sim,
        "model_11_12_success": model,
        "halved_exponent_model_success": halved,
        "per_leaf_instructions": per_leaf,
        "s_cap": s_cap, "p_gate": p_gate,
        "success_lower_bound_model": p_gate * s_cap,
        "expected_leaves_log2": expected_leaves_log2,
        "recomputed_score": score, "claimed_score": 125.00,
        "all_checks_pass": True,
        "scope": "toy tower + abstract block simulation + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))

if __name__ == "__main__":
    main()
