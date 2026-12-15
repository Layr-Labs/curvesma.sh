#!/usr/bin/env python3
"""Checks for the GT gated early-stop birthday design (v7).

1. Toy Fp12 tower (p=211, GT order 229): conjugation is inversion,
   canonical orbit representative (lexicographic minimum over the 12
   Frobenius conjugates) collision recovers the secret.
2. Full-size tower for this curve: Frobenius formula equals z^p by
   exponentiation on random GT elements; conjugates are z^(p^k);
   canonical minimum and SHAKE256 hash invariant across the orbit;
   distinct random orbits have distinct canonical representatives;
   lazy coefficient representatives canonicalise identically.
3. Abstract block simulation vs the derived 11/12 clustering model;
   dangerous-set sizes per Frobenius channel.
4. SHAKE256-key linear-probing table statistics.
5. Score arithmetic recomputation.
Does not validate production heuristics or assembly counts.
"""
import hashlib, json, math, random, sys

P, R = 211, 229
COFACTOR = (P**12 - 1) // R

# ---- full-size parameters for this curve ----
FP = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
FR = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
XI = (1, 1)          # Fp2 nonresidue: v^3 = XI
LIMBS = 6
COND = 9
COEFF_BYTES = 48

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
def canon_rep_toy(a):
    return min(power(a, pow(P, k, R)) for k in range(12))

def toy_tower(rng):
    g = ONE
    while g == ONE:
        g = power(tuple(rng.randrange(P) for _ in range(12)), COFACTOR)
    assert power(g, R) == ONE
    inv_ok = mul(g, conj(g)) == ONE
    assert inv_ok and pow(P, 6, R) == R - 1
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
            key = canon_rep_toy(leaf)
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
    return inv_ok, leaves

def block_simulation(rng):
    r, mult = 5000077, 3732355
    assert pow(mult, 6, r) == r - 1 and pow(mult, 12, r) == 1
    N = r / 12
    m, K = 8, 17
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
    L_sim = blocks * K
    model = 1 - math.exp(-11 * L_sim**2 / (24 * N))
    halved = 1 - math.exp(-L_sim**2 / (4 * N))
    assert abs(sim - model) < 0.035, (sim, model)
    assert abs(sim - model) < abs(sim - halved)
    return ratios, sim, model, halved

# ---- full-size Fp12 tower ----
def f2mul(a, b):
    return ((a[0]*b[0]-a[1]*b[1]) % FP, (a[0]*b[1]+a[1]*b[0]) % FP)
def f2add(a, b): return ((a[0]+b[0]) % FP, (a[1]+b[1]) % FP)
def f2xi(a): return f2mul(a, XI)
def f2pow(a, e):
    res = (1, 0)
    while e:
        if e & 1: res = f2mul(res, a)
        a = f2mul(a, a); e >>= 1
    return res
def f6mul(a, b):
    t = [[f2mul(a[i], b[j]) for j in range(3)] for i in range(3)]
    return (f2add(t[0][0], f2xi(f2add(t[1][2], t[2][1]))),
            f2add(f2add(t[0][1], t[1][0]), f2xi(t[2][2])),
            f2add(f2add(t[0][2], t[1][1]), t[2][0]))
def f6add(a, b): return tuple(f2add(x, y) for x, y in zip(a, b))
def f6v(a): return (f2xi(a[2]), a[0], a[1])
def f12mul(a, b):
    return (f6add(f6mul(a[0], b[0]), f6v(f6mul(a[1], b[1]))),
            f6add(f6mul(a[0], b[1]), f6mul(a[1], b[0])))
F12_ONE = (((1, 0), (0, 0), (0, 0)), ((0, 0), (0, 0), (0, 0)))
def f12pow(a, e):
    res = F12_ONE
    while e:
        if e & 1: res = f12mul(res, a)
        a = f12mul(a, a); e >>= 1
    return res

GAMMA = f2pow(XI, (FP - 1) // 3)
def f6pow(a, e):
    res = ((1, 0), (0, 0), (0, 0))
    while e:
        if e & 1: res = f6mul(res, a)
        a = f6mul(a, a); e >>= 1
    return res
DELTA = f6pow(((0, 0), (1, 0), (0, 0)), (FP - 1) // 2)

def frob12(a):
    def conj2(x): return (x[0], (-x[1]) % FP)
    g2 = f2mul(GAMMA, GAMMA)
    def frob6(c):
        return (conj2(c[0]), f2mul(conj2(c[1]), GAMMA),
                f2mul(conj2(c[2]), g2))
    return (frob6(a[0]), f6mul(frob6(a[1]), DELTA))

def coeffs(a):
    # 12 coefficients in basis order i + 2j + 6k
    out = []
    for part in a:
        for c in part:
            out.extend(c)
    return tuple(out)

def canon_coeff(v):
    for _ in range(COND):
        if v >= FP:
            v -= FP
    assert 0 <= v < FP
    return v

def encode(a):
    return b"".join(canon_coeff(c).to_bytes(COEFF_BYTES, "little")
                    for c in coeffs(a))

def canonical_rep(a):
    orbit = []
    cur = a
    for _ in range(12):
        orbit.append(cur)
        cur = frob12(cur)
    assert cur == a
    return min(orbit, key=encode)

def shake_key(rep):
    return hashlib.shake_256(encode(rep)).digest(40)

def full_size_checks(rng):
    assert FP % 4 == 3 and pow(FP, 6, FR) == FR - 1
    # delta = v^((p-1)/2) has a single nonzero Fp2 coefficient
    assert [i for i, c in enumerate(DELTA) if c != (0, 0)] == [0]
    # GT generator by cofactor exponentiation
    g = F12_ONE
    while g == F12_ONE:
        a = tuple(tuple((rng.randrange(FP), rng.randrange(FP))
                        for _ in range(3)) for _ in range(2))
        g = f12pow(a, (FP**12 - 1) // FR)
    assert f12pow(g, FR) == F12_ONE
    reps = []
    for _ in range(6):
        z = f12pow(g, rng.randrange(1, FR))
        # Frobenius formula equals exponentiation by p
        assert frob12(z) == f12pow(z, FP)
        # conjugates are z^(p^k), canonical rep invariant across orbit
        rep = canonical_rep(z)
        cur = z
        for k in range(12):
            assert cur == f12pow(z, pow(FP, k, FR))
            assert canonical_rep(cur) == rep
            assert shake_key(canonical_rep(cur)) == shake_key(rep)
            cur = frob12(cur)
        # lazy coefficient representatives canonicalise identically
        lazy = tuple(tuple((canon_coeff(c) + (i % (COND + 1)) * FP
                            for c in sum([list(x) for x in part], []))
                           for part in [z[0], z[1]]) for _ in [0])
        # (encode() applies canon_coeff; check on raw coefficient list)
        raw = coeffs(z)
        lazy_raw = [c + (i % (COND + 1)) * FP for i, c in enumerate(raw)]
        assert [canon_coeff(c) for c in lazy_raw] == list(raw)
        reps.append(rep)
    # distinct random orbits have distinct canonical representatives
    assert len({encode(r) for r in reps}) == len(reps)
    return len(reps)

def hashed_table_simulation(rng):
    # SHAKE256 keys of structured canonical-representative-like inputs
    # (quadratic sequence in coefficient 0, fixed others) inserted
    # into an actual linear-probing table at load factor 0.25.
    size = 1 << 18
    n = size // 4
    table = [None] * size
    total_disp, max_disp = 0, 0
    shards = [0] * 1024
    a, b, c = 1234567891011, 987654321, 55555
    for i in range(n):
        rep = [(a * i * i + b * i + c) % FP] + [i % 97] * 11
        enc = b"".join(x.to_bytes(COEFF_BYTES, "little") for x in rep)
        h = int.from_bytes(hashlib.shake_256(enc).digest(40), "little")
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
    model_disp = 1.0 / 6.0
    assert abs(mean_disp - model_disp) < 0.03, (mean_disp, model_disp)
    assert max_disp < 64, max_disp
    exp_shard = n / 1024
    shard_var = sum((s - exp_shard) ** 2 for s in shards) / 1024
    assert 0.5 * exp_shard < shard_var < 2.0 * exp_shard, shard_var
    return mean_disp, model_disp, max_disp, shard_var / exp_shard

def main():
    data = json.load(sys.stdin)
    rng = random.Random(int(data["seed"]))
    inv_ok, leaves = toy_tower(rng)
    ratios, sim, model, halved = block_simulation(rng)
    n_orbits = full_size_checks(rng)
    per_leaf = 182840
    sqrt_n_log2 = 125.636063
    s_cap = 1.0 - math.exp(-11 * 36 / 24)
    p_gate = 0.3902
    emin = math.sqrt(6 * math.pi / 11)
    expected_leaves_log2 = sqrt_n_log2 + math.log2(p_gate * emin)
    score = expected_leaves_log2 + math.log2(per_leaf / 20000.0)
    mean_disp, model_disp, max_disp, shard_ratio = hashed_table_simulation(rng)
    assert score < 128.00, score
    print(json.dumps({
        "toy_tower": {"p": P, "gt_order": R},
        "conjugation_is_inversion": inv_ok,
        "canonical_rep_collision_recovered_secret": True,
        "full_size_orbits_checked": n_orbits,
        "frobenius_formula_equals_z_pow_p": True,
        "canonical_rep_invariant_across_orbit": True,
        "distinct_orbits_distinct_reps": True,
        "dangerous_set_ratios_by_channel": ratios,
        "block_sim_success_exact_L952": sim,
        "model_11_12_success": model,
        "halved_exponent_model_success": halved,
        "per_leaf_instructions": per_leaf,
        "s_cap": s_cap, "p_gate": p_gate,
        "success_lower_bound_model": p_gate * s_cap,
        "expected_leaves_log2": expected_leaves_log2,
        "recomputed_score": score, "claimed_score": 128.00,
        "hashed_table_mean_displacement": mean_disp,
        "hashed_table_model_displacement": model_disp,
        "hashed_table_max_displacement": max_disp,
        "hashed_table_shard_variance_ratio": shard_ratio,
        "all_checks_pass": True,
        "scope": "toy tower + full-size Frobenius/canonical-rep checks + abstract block simulation + SHAKE256 hashed-table statistics + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))

if __name__ == "__main__":
    main()
