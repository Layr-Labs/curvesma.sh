#!/usr/bin/env python3
"""Toy checks for the GT gated early-stop birthday design (v6).

1. Toy Fp12 tower (p=211, GT order 229): coeff0 Frobenius-invariant,
   conjugation is inversion on cyclotomic elements, coeff0 collision
   recovers the secret via the 12 Frobenius exponent equations.
2. Abstract block-structure simulation in Z_r with 12-fold orbit keys
   and symmetric step set S={0,+/-t_j}: measured success at
   exact L_sim=952 leaves (56 blocks of 17) compared with the derived model at that count
   s(L)=1-exp(-11 L^2/(24 N)) and with the incorrect halved-exponent
   model 1-exp(-L^2/(4N)). Also measures dangerous-set sizes
   |p^k S - S|/K^2 per Frobenius channel k.
3. Exact production ARX mixer over canonical coeff0: orbit/lazy
   invariance, hashed-key linear-probing table statistics.
4. Score arithmetic recomputation.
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
    L_sim = blocks * K  # exact leaves per trial (952 = 56*17 here)
    model = 1 - math.exp(-11 * L_sim**2 / (24 * N))
    halved = 1 - math.exp(-L_sim**2 / (4 * N))
    assert abs(sim - model) < 0.035, (sim, model)
    assert abs(sim - model) < abs(sim - halved)
    return ratios, sim, model, halved


MASK64 = (1 << 64) - 1
PHI = 0x9E3779B97F4A7C15
M0 = 0xBF58476D1CE4E5B9
def _rotl(x, r):
    r %= 64
    return ((x << r) | (x >> (64 - r))) & MASK64 if r else x & MASK64
def mix_coeff0(limbs):
    """Exact production wide-state ARX mixer over canonical coeff0.

    State is five 64-bit words (320 bits) throughout: no stage
    compresses the input into fewer than 320 bits, so the state width is no narrower
    bottleneck than the stored-key width (surjectivity of the
    output map onto all 2^320 strings is not claimed). Absorb: each limb
    is xored into a distinct state word (limb 5, BLS only, into
    s_0 again) and a per-limb constant added. Then 8 ARX rounds,
    i ascending, using updated words:
      s_i ^= s_{i+1} << a(t,i);  s_i += s_{i+2} >> b(t,i);
      s_i *= rotl(M0, 17i) | 1
    with a(t,i) = 1 + (13 + 7t + 3i) mod 63 and
    b(t,i) = 1 + (7 + 5t + 11i) mod 63 (indices mod 5).
    Initial s_i = rotl(PHI, 13i) ^ (i + 1).
    """
    s = [_rotl(PHI, 13 * i) ^ (i + 1) for i in range(5)]
    mult = [_rotl(M0, 17 * i) | 1 for i in range(5)]
    for j, l in enumerate(limbs):
        s[j % 5] ^= l & MASK64
        s[j % 5] = (s[j % 5] + PHI * (j + 1)) & MASK64
    for t in range(8):
        for i in range(5):
            a = 1 + (13 + 7 * t + 3 * i) % 63
            b = 1 + (7 + 5 * t + 11 * i) % 63
            s[i] ^= (s[(i + 1) % 5] << a) & MASK64
            s[i] = (s[i] + (s[(i + 2) % 5] >> b)) & MASK64
            s[i] = (s[i] * mult[i]) & MASK64
    out = 0
    for i in range(5):
        out |= s[i] << (64 * i)
    return out

def mixer_entropy_check(rng, nlimbs):
    # State-width/entropy sanity: distinct inputs must give
    # distinct full 320-bit H (a <=64-bit-state mixer expanded to
    # 320 bits would still pass this at this scale, so also check
    # avalanche and per-bit balance, which a narrow-state
    # expansion with correlated output words would degrade).
    n = 20000
    seen = set()
    bit_counts = [0] * 320
    for _ in range(n):
        limbs = [rng.getrandbits(64) for _ in range(nlimbs)]
        h = mix_coeff0(limbs)
        assert h not in seen
        seen.add(h)
        for bit in range(320):
            bit_counts[bit] += (h >> bit) & 1
    assert all(0.46 * n < c < 0.54 * n for c in bit_counts), \
        (min(bit_counts), max(bit_counts))
    trials = 2000
    total_hd = 0
    for _ in range(trials):
        limbs = [rng.getrandbits(64) for _ in range(nlimbs)]
        h1 = mix_coeff0(limbs)
        limbs2 = list(limbs)
        limbs2[rng.randrange(nlimbs)] ^= 1 << rng.randrange(64)
        h2 = mix_coeff0(limbs2)
        total_hd += bin(h1 ^ h2).count("1")
    mean_hd = total_hd / trials
    assert 150 < mean_hd < 170, mean_hd
    return n, mean_hd, min(bit_counts) / n, max(bit_counts) / n

def canon_limbs(value, p, nlimbs, cond):
    """cond conditional subtractions of p, then little-endian limbs."""
    v = value
    for _ in range(cond):
        if v >= p:
            v -= p
    assert 0 <= v < p
    return [(v >> (64 * i)) & MASK64 for i in range(nlimbs)]

def hashed_table_simulation(rng, nlimbs, cond):
    # Structured coeff0-like inputs (quadratic sequence mod a
    # production-sized prime): raw low bits are highly structured,
    # so uniform probe behaviour must come from the mixer.
    p = (1 << (64 * nlimbs - 3)) - 1234567  # odd, production-sized
    a, b, c = 1234567891011, 987654321, 55555
    size = 1 << 18
    n = size // 4  # load factor 0.25
    table = [None] * size
    total_disp, max_disp = 0, 0
    shards = [0] * 1024
    for i in range(n):
        coeff0 = (a * i * i + b * i + c) % p
        # lazy representative coeff0 + k*p must hash identically
        lazy = coeff0 + (i % (cond + 1)) * p
        h = mix_coeff0(canon_limbs(lazy, p, nlimbs, cond))
        if i < 64:
            assert h == mix_coeff0(canon_limbs(coeff0, p, nlimbs, cond))
        idx = h & (size - 1)
        shards[(h >> 18) & 1023] += 1
        disp = 0
        while table[(idx + disp) & (size - 1)] is not None:
            disp += 1
            assert disp < 4096
        table[(idx + disp) & (size - 1)] = h
        total_disp += disp
        max_disp = max(max_disp, disp)
    mean_disp = total_disp / n
    # Uniform-hash linear probing, table filling 0 -> load 0.25:
    # mean insertion displacement = average over load a of
    # 0.5*(1/(1-a)^2 - 1), a in [0, 0.25], which is 1/6 = 0.1667.
    model_disp = 1.0 / 6.0
    assert abs(mean_disp - model_disp) < 0.03, (mean_disp, model_disp)
    assert max_disp < 64, max_disp
    exp_shard = n / 1024
    shard_var = sum((s - exp_shard) ** 2 for s in shards) / 1024
    # Poisson/binomial shard counts: variance ~ mean.
    assert 0.5 * exp_shard < shard_var < 2.0 * exp_shard, shard_var
    return mean_disp, model_disp, max_disp, shard_var / exp_shard

def main():
    data = json.load(sys.stdin)
    rng = random.Random(int(data["seed"]))
    trace_ok, inv_ok, leaves = toy_tower(rng)
    ratios, sim, model, halved = block_simulation(rng)
    per_leaf = 24553
    sqrt_n_log2 = 125.636063
    s_cap = 1.0 - math.exp(-11 * 36 / 24)
    p_gate = 0.3902
    emin = math.sqrt(6 * math.pi / 11)  # E[min(T,6sqrtN)]/sqrtN, erf corr < 1e-7
    expected_leaves_log2 = sqrt_n_log2 + math.log2(p_gate * emin)
    score = expected_leaves_log2 + math.log2(per_leaf / 20000.0)
    mean_disp, model_disp, max_disp, shard_ratio = hashed_table_simulation(rng, 6, 9)
    ent_n, ent_hd, ent_lo, ent_hi = mixer_entropy_check(rng, 6)
    assert score < 125.10, score
    print(json.dumps({
        "toy_tower": {"p": P, "gt_order": R},
        "coeff0_frobenius_invariant": trace_ok,
        "conjugation_is_inversion": inv_ok,
        "collision_recovered_secret": True,
        "dangerous_set_ratios_by_channel": ratios,
        "block_sim_success_exact_L952": sim,
        "model_11_12_success": model,
        "halved_exponent_model_success": halved,
        "per_leaf_instructions": per_leaf,
        "s_cap": s_cap, "p_gate": p_gate,
        "success_lower_bound_model": p_gate * s_cap,
        "expected_leaves_log2": expected_leaves_log2,
        "recomputed_score": score, "claimed_score": 125.10,
        "hashed_table_mean_displacement": mean_disp,
        "hashed_table_model_displacement": model_disp,
        "hashed_table_max_displacement": max_disp,
        "hashed_table_shard_variance_ratio": shard_ratio,
        "mixer_entropy_distinct_inputs": ent_n,
        "mixer_entropy_distinct_outputs": ent_n,
        "mixer_avalanche_mean_hamming": ent_hd,
        "mixer_bit_balance_min": ent_lo,
        "mixer_bit_balance_max": ent_hi,
        "all_checks_pass": True,
        "scope": "toy tower + abstract block simulation + exact-mixer hashed-table statistics + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))

if __name__ == "__main__":
    main()
