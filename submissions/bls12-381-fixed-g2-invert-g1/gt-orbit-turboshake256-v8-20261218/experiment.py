#!/usr/bin/env python3
"""Checks for the GT gated early-stop birthday design (v8,
TurboSHAKE256 leaf hash; only the leaf hash changed from v7).

1. Toy Fp12 tower (p=211, GT order 229): conjugation is inversion,
   canonical orbit representative (lexicographic minimum over the 12
   Frobenius conjugates) collision recovers the secret.
2. Full-size tower for this curve: Frobenius formula equals z^p by
   exponentiation on random GT elements; conjugates checked
   against z^(p^k) exponentiation on sampled channels
   (k=2..11 on one orbit, k=6 inversion on every orbit);
   canonical minimum and TurboSHAKE256 hash invariant across
   the orbit; TurboSHAKE256 vs RFC 9861 test vectors;
   distinct random orbits have distinct canonical representatives;
   lazy coefficient representatives canonicalise identically.
3. Abstract block simulation vs the derived 11/12 clustering model;
   dangerous-set sizes per Frobenius channel.
4. TurboSHAKE256-key linear-probing table statistics
   (2048 full-576-byte-input inserts; reduced count only for
   pure-Python TurboSHAKE256 runtime, load factor unchanged).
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

# TurboSHAKE256 (RFC 9861): Keccak-p[1600,12] = last 12 of the
# 24 Keccak-f[1600] rounds (RC[12..23]), rate 136 bytes,
# capacity 512 bits, domain byte D (default 0x1F), pad10*1.
# Compact rho/pi chain (ROTC/PILN) form; verified against the
# RFC 9861 test vectors in turboshake_checks() below.
import struct as _struct
_M64 = (1 << 64) - 1
_KECCAK_RC12 = [
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089,
    0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
    0x000000000000800A, 0x800000008000000A, 0x8000000080008081,
    0x8000000000008080, 0x0000000080000001, 0x8000000080008008]
_KECCAK_ROTC = [1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 2, 14,
                27, 41, 56, 8, 25, 43, 62, 18, 39, 61, 20, 44]
_KECCAK_PILN = [10, 7, 11, 17, 18, 3, 5, 16, 8, 21, 24, 4,
                15, 23, 19, 13, 12, 2, 20, 14, 22, 9, 6, 1]
_UNPACK17 = _struct.Struct("<17Q").unpack_from

_RHO_PI = tuple((r, 64 - r, j)
                for r, j in zip(_KECCAK_ROTC, _KECCAK_PILN))

def _keccak_p1600_12(st):
    # locals + unrolled theta/chi for pure-Python runtime; the
    # permutation itself is unchanged and vector-verified below
    m = _M64; rho_pi = _RHO_PI
    for rc in _KECCAK_RC12:
        c0 = st[0] ^ st[5] ^ st[10] ^ st[15] ^ st[20]
        c1 = st[1] ^ st[6] ^ st[11] ^ st[16] ^ st[21]
        c2 = st[2] ^ st[7] ^ st[12] ^ st[17] ^ st[22]
        c3 = st[3] ^ st[8] ^ st[13] ^ st[18] ^ st[23]
        c4 = st[4] ^ st[9] ^ st[14] ^ st[19] ^ st[24]
        d0 = c4 ^ (((c1 << 1) | (c1 >> 63)) & m)
        d1 = c0 ^ (((c2 << 1) | (c2 >> 63)) & m)
        d2 = c1 ^ (((c3 << 1) | (c3 >> 63)) & m)
        d3 = c2 ^ (((c4 << 1) | (c4 >> 63)) & m)
        d4 = c3 ^ (((c0 << 1) | (c0 >> 63)) & m)
        st[0] ^= d0; st[5] ^= d0; st[10] ^= d0; st[15] ^= d0; st[20] ^= d0
        st[1] ^= d1; st[6] ^= d1; st[11] ^= d1; st[16] ^= d1; st[21] ^= d1
        st[2] ^= d2; st[7] ^= d2; st[12] ^= d2; st[17] ^= d2; st[22] ^= d2
        st[3] ^= d3; st[8] ^= d3; st[13] ^= d3; st[18] ^= d3; st[23] ^= d3
        st[4] ^= d4; st[9] ^= d4; st[14] ^= d4; st[19] ^= d4; st[24] ^= d4
        t = st[1]
        for r, s, j in rho_pi:
            bc = st[j]; st[j] = ((t << r) | (t >> s)) & m; t = bc
        for j in (0, 5, 10, 15, 20):
            a, b, c, d, e = st[j], st[j+1], st[j+2], st[j+3], st[j+4]
            st[j] = a ^ ((~b) & c); st[j+1] = b ^ ((~c) & d)
            st[j+2] = c ^ ((~d) & e); st[j+3] = d ^ ((~e) & a)
            st[j+4] = e ^ ((~a) & b)
        st[0] ^= rc
    return st

def turboshake256(msg, outlen, domain=0x1F):
    rate = 136
    st = [0] * 25
    unpack = _UNPACK17; permute = _keccak_p1600_12
    off = 0; n = len(msg)
    while off + rate <= n:
        w = unpack(msg, off)
        for i in range(17):
            st[i] ^= w[i]
        permute(st)
        off += rate
    tail = bytearray(rate)
    rem = n - off
    tail[:rem] = msg[off:]
    tail[rem] = domain
    tail[-1] |= 0x80
    w = unpack(tail, 0)
    for i in range(17):
        st[i] ^= w[i]
    permute(st)
    if outlen <= rate:
        return _struct.pack("<17Q", *st[:17])[:outlen]
    out = bytearray()
    while len(out) < outlen:
        out += _struct.pack("<17Q", *st[:17])
        if len(out) < outlen:
            permute(st)
    return bytes(out[:outlen])

def turboshake_checks():
    # RFC 9861 TurboSHAKE256 test vectors (D=0x1F unless noted;
    # ptn(n) = 00 01 .. FA repeated, truncated to n bytes)
    def _ptn(n):
        pat = bytes(range(0xFB))
        return (pat * (n // len(pat) + 1))[:n]
    assert turboshake256(b"", 64).hex() == (
        "367a329dafea871c7802ec67f905ae13c57695dc2c6663c61035f59a18f8e7db"
        "11edc0e12e91ea60eb6b32df06dd7f002fbafabb6e13ec1cc20d995547600db0")
    assert turboshake256(_ptn(17), 64).hex() == (
        "b3bab0300e6a191fbe6137939835923578794ea54843f5011090fa2f3780a9e5"
        "cb22c59d78b40a0fbff9e672c0fbe0970bd2c845091c6044d687054da5d8e9c7")
    assert turboshake256(b"\xff\xff\xff", 64, domain=0x07).hex() == (
        "18b3b5b7061c2e67c1753a00e6ad7ed7ba1c906cf93efb7092eaf27fbeebb755"
        "ae6e292493c110e48d260028492b8e09b5500612b8f2578985ded5357d00ec67")
    # production input length: 576 bytes = 5 rate blocks with
    # padding; deterministic, domain-separated, not SHAKE256
    # (12 rounds, not 24; step-2 PRF keeps SHAKE256)
    _m = bytes((i * 37 + 11) % 256 for i in range(576))
    _h = turboshake256(_m, 40)
    assert len(_h) == 40 and _h == turboshake256(_m, 40)
    assert _h != turboshake256(_m, 40, domain=0x02)
    assert _h != hashlib.shake_256(_m).digest(40)
    return 3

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
    randrange = rng.randrange
    for _ in range(trials):
        S = [0]
        for _ in range(m):
            t = randrange(r); S += [t, (-t) % r]
        seen, hit = set(), False
        seen_add = seen.add
        for _b in range(blocks):
            Rm = randrange(r)
            for s in S:
                v = Rm + s
                if v >= r: v -= r
                # orbit minimum over the 12 Frobenius conjugates;
                # 11 steps unrolled (identical result, faster)
                key = v; w = v
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                w = w * mult % r
                if w < key: key = w
                if key in seen: hit = True; break
                seen_add(key)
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

_ENCODE_CACHE = {}
def encode(a):
    enc = _ENCODE_CACHE.get(a)
    if enc is None:
        enc = b"".join(canon_coeff(c).to_bytes(COEFF_BYTES, "little")
                       for c in coeffs(a))
        _ENCODE_CACHE[a] = enc
    return enc

def canonical_rep(a):
    orbit = []
    cur = a
    for _ in range(12):
        orbit.append(cur)
        cur = frob12(cur)
    assert cur == a
    return min(orbit, key=encode)

_TURBO_KEY_CACHE = {}
def turbo_key(rep):
    key = _TURBO_KEY_CACHE.get(rep)
    if key is None:
        key = turboshake256(encode(rep), 40, domain=0x1F)
        _TURBO_KEY_CACHE[rep] = key
    return key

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
    for orbit_no in range(6):
        z = f12pow(g, rng.randrange(1, FR))
        # Frobenius formula equals exponentiation by p
        assert frob12(z) == f12pow(z, FP)
        # conjugates vs z^(p^k): channels 2..11 by exponentiation
        # on the first orbit (k=0 trivial, k=1 duplicates the z^p
        # check above, which runs on every orbit); k=6 inversion
        # by multiplication on every orbit. Canonical-rep/hash
        # invariance is checked for every conjugate of every orbit.
        rep = canonical_rep(z)
        rep_key = turbo_key(rep)
        exp_channels = range(2, 12) if orbit_no == 0 else ()
        cur = z
        for k in range(12):
            if k in exp_channels:
                assert cur == f12pow(z, pow(FP, k, FR))
            if k == 6:
                assert f12mul(z, cur) == F12_ONE
            assert canonical_rep(cur) == rep
            assert turbo_key(canonical_rep(cur)) == rep_key
            cur = frob12(cur)
        # lazy coefficient representatives canonicalise identically
        # (encode() applies canon_coeff; check on raw coefficient list)
        raw = coeffs(z)
        lazy_raw = [c + (i % (COND + 1)) * FP for i, c in enumerate(raw)]
        assert [canon_coeff(c) for c in lazy_raw] == list(raw)
        reps.append(rep)
    # distinct random orbits have distinct canonical representatives
    assert len({encode(r) for r in reps}) == len(reps)
    return len(reps)

def hashed_table_simulation(rng):
    # TurboSHAKE256 keys of structured canonical-representative-like
    # 576-byte inputs (quadratic sequence in coefficient 0, fixed
    # others) inserted into an actual linear-probing table at load
    # factor 0.25. 2048 inserts (v7: 65536 with C-speed hashlib
    # SHAKE256) for pure-Python TurboSHAKE256 runtime: restoring
    # 4096 inserts measured about 8.6 s isolated on the build VM,
    # above the 8 s target used here, while 2048 keeps the whole
    # experiment at roughly 7 s isolated (measured; runner CPU
    # speed may differ). Input length, load factor and model are
    # unchanged.
    size = 1 << 13
    n = size // 4
    table = [None] * size
    total_disp, max_disp = 0, 0
    shards = [0] * 64
    a, b, c = 1234567891011, 987654321, 55555
    suffixes = [i.to_bytes(COEFF_BYTES, "little") * 11
                for i in range(97)]
    for i in range(n):
        coeff0 = (a * i * i + b * i + c) % FP
        enc = (coeff0.to_bytes(COEFF_BYTES, "little")
               + suffixes[i % 97])
        assert len(enc) == 576
        h = int.from_bytes(turboshake256(enc, 40), "little")
        idx = h & (size - 1)
        shards[(h >> 13) & 63] += 1
        disp = 0
        while table[(idx + disp) & (size - 1)] is not None:
            disp += 1
            assert disp < 4096
        table[(idx + disp) & (size - 1)] = h
        total_disp += disp
        max_disp = max(max_disp, disp)
    mean_disp = total_disp / n
    model_disp = 1.0 / 6.0
    assert abs(mean_disp - model_disp) < 0.04, (mean_disp, model_disp)
    assert max_disp < 64, max_disp
    exp_shard = n / 64
    shard_var = sum((s - exp_shard) ** 2 for s in shards) / 64
    assert 0.35 * exp_shard < shard_var < 2.2 * exp_shard, shard_var
    return mean_disp, model_disp, max_disp, shard_var / exp_shard

def main():
    # seed: int(JSON["seed"]) from stdin; argv[1] only on
    # empty/malformed/missing/non-integer stdin, else default
    try:
        seed = int(json.loads(sys.stdin.read())["seed"])
    except Exception:
        try:
            seed = int(sys.argv[1])
        except Exception:
            seed = 20261218
    rng = random.Random(seed)
    turbo_vector_cases = turboshake_checks()
    inv_ok, leaves = toy_tower(rng)
    ratios, sim, model, halved = block_simulation(rng)
    n_orbits = full_size_checks(rng)
    # ledger arithmetic (proof.md): hash 5 perms, key, per-leaf
    hash_instructions = 5 * 4352 + 512
    assert hash_instructions == 22272
    key_instructions = 23328 + 90673 + 3168 + hash_instructions + 48 + 25
    assert key_instructions == 139514
    per_leaf = 22996 + key_instructions + 1060 + 22 + 48
    assert per_leaf == 163640
    sqrt_n_log2 = 125.636063
    s_cap = 1.0 - math.exp(-11 * 36 / 24)
    p_gate = 0.3902
    emin = math.sqrt(6 * math.pi / 11)
    expected_leaves_log2 = sqrt_n_log2 + math.log2(p_gate * emin)
    score = expected_leaves_log2 + math.log2(per_leaf / 20000.0)
    mean_disp, model_disp, max_disp, shard_ratio = hashed_table_simulation(rng)
    assert score < 127.85, score
    assert 127.85 - score >= 0.10, score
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
        "recomputed_score": score, "claimed_score": 127.85,
        "claim_margin_bits": 127.85 - score,
        "turboshake256_rfc9861_test_vector_cases": turbo_vector_cases,
        "turboshake256_rfc9861_vectors_ok": True,
        "leaf_hash_instructions": hash_instructions,
        "key_extraction_instructions": key_instructions,
        "hashed_table_mean_displacement": mean_disp,
        "hashed_table_model_displacement": model_disp,
        "hashed_table_max_displacement": max_disp,
        "hashed_table_shard_variance_ratio": shard_ratio,
        "all_checks_pass": True,
        "scope": "TurboSHAKE256 RFC 9861 test vectors + toy tower + full-size Frobenius/canonical-rep checks + abstract block simulation + TurboSHAKE256 hashed-table statistics (2048 inserts) + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))

if __name__ == "__main__":
    main()
