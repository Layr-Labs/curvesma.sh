#!/usr/bin/env python3
"""Checks for the GT gated early-stop birthday design (v10).

1. Toy Fp12 tower (p=211, GT order 229): conjugation is inversion,
   canonical orbit representative (lexicographic minimum over the 12
   Frobenius conjugates) collision recovers the secret.
2. Full-size tower for this curve: Frobenius formula equals z^p by
   exponentiation on random GT elements; conjugates are z^(p^k);
   canonical minimum and TurboSHAKE256 hash invariant across
   the orbit; TurboSHAKE256 vs RFC 9861 test vectors.
   distinct random orbits have distinct canonical representatives;
   lazy coefficient representatives canonicalise identically.
3. Abstract block simulation vs the derived 11/12 clustering model;
   dangerous-set sizes per Frobenius channel.
4. TurboSHAKE256-key linear-probing table statistics.
5. BN254 Fp Montgomery multiplication: line-by-line model of
   the supplied fp_mont.c vs a*b*R^{-1} mod p, canonical output.
6. Production packed collision-table record at exact widths
   (129-bit identifier + 63-bit extended key in the 192-bit
   field; word 3 bit 0 = identifier bit 128, bits 1-63 =
   extended key, extracted by shift right by one): pack/
   decode round-trip, genuine-collision probe matches incl.
   top extended-key bit set, truncation near-misses.
7. Score arithmetic recomputation.
Does not validate production heuristics or assembly counts.
"""
import hashlib, json, math, random, sys

P, R = 211, 229
COFACTOR = (P**12 - 1) // R

# ---- full-size parameters for this curve ----
FP = 21888242871839275222246405745257275088696311157297823662689037894645226208583
FR = 21888242871839275222246405745257275088548364400416034343698204186575808495617
XI = (9, 1)          # Fp2 nonresidue: v^3 = XI
LIMBS = 4
COND = 5
COEFF_BYTES = 32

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

# TurboSHAKE256 (RFC 9861): Keccak-p[1600,12] = last 12 of the
# 24 Keccak-f[1600] rounds (RC[12..23]), rate 136 bytes,
# capacity 512 bits, domain byte D (default 0x1F), pad10*1.
# Same implementation as the v18-ec packages.
_KECCAK_RC12 = [
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089,
    0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
    0x000000000000800A, 0x800000008000000A, 0x8000000080008081,
    0x8000000000008080, 0x0000000080000001, 0x8000000080008008]
_KECCAK_R = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2],
             [62, 6, 43, 15, 61], [28, 55, 25, 21, 56],
             [27, 20, 39, 8, 14]]
_M64 = (1 << 64) - 1

def _rol64(v, n):
    return ((v << n) | (v >> (64 - n))) & _M64 if n else v

def _keccak_p1600_12(st):
    for rc in _KECCAK_RC12:
        c = [st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20]
             for x in range(5)]
        d = [c[(x - 1) % 5] ^ _rol64(c[(x + 1) % 5], 1)
             for x in range(5)]
        for y in range(5):
            for x in range(5):
                st[x + 5 * y] ^= d[x]
        b = [0] * 25
        for y in range(5):
            for x in range(5):
                b[y + 5 * ((2 * x + 3 * y) % 5)] = _rol64(
                    st[x + 5 * y], _KECCAK_R[x][y])
        for y in range(5):
            for x in range(5):
                st[x + 5 * y] = (b[x + 5 * y] ^ (
                    ~b[(x + 1) % 5 + 5 * y]
                    & b[(x + 2) % 5 + 5 * y])) & _M64
        st[0] ^= rc
    return st

def turboshake256(msg, outlen, domain=0x1F):
    rate = 136
    st = [0] * 25
    data = bytearray(msg)
    data.append(domain)
    while len(data) % rate:
        data.append(0)
    data[-1] |= 0x80
    # 384-byte leaf input: 384 + D byte + padding = 408 = 3 blocks,
    # exactly the 3 permutations priced in proof.md.
    for off in range(0, len(data), rate):
        block = data[off:off + rate]
        for i in range(rate // 8):
            st[i] ^= int.from_bytes(block[8 * i:8 * i + 8], "little")
        _keccak_p1600_12(st)
    out = bytearray()
    while len(out) < outlen:
        for i in range(rate // 8):
            out += st[i].to_bytes(8, "little")
        if len(out) < outlen:
            _keccak_p1600_12(st)
    return bytes(out[:outlen])

def turbo_key(rep):
    return turboshake256(encode(rep), 40, domain=0x1F)

def turboshake_checks(rng):
    # RFC 9861 test vectors (D=0x1F unless noted; ptn(n) =
    # 00 01 .. FA repeated, truncated to n bytes), as in v18-ec.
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
    # Production shape: 384-byte input (3 rate blocks incl. D byte
    # and padding), 40-byte output, no further squeeze permutation.
    for _ in range(20):
        m = bytes(rng.randrange(256) for _ in range(384))
        assert len(turboshake256(m, 40)) == 40
        assert turboshake256(m, 40) == turboshake256(m, 40, domain=0x1F)
        # domain separation, and not SHAKE256 (12 rounds, not 24;
        # the step-2 coefficient PRF keeps SHAKE256)
        assert turboshake256(m, 40) != turboshake256(m, 40, domain=0x02)
        assert turboshake256(m, 40) != hashlib.shake_256(m).digest(40)
        # last input byte matters (third absorb block is really read)
        m2 = m[:383] + bytes([m[383] ^ 1])
        assert turboshake256(m, 40) != turboshake256(m2, 40)
    return 3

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
            assert turbo_key(canonical_rep(cur)) == turbo_key(rep)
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
    # TurboSHAKE256 keys of structured canonical-representative-like inputs
    # (quadratic sequence in coefficient 0, fixed others) inserted
    # into an actual linear-probing table at load factor 0.25.
    size = 1 << 15  # v10: scaled for pure-Python TurboSHAKE256 runtime (v9: 1 << 18 with hashlib SHAKE256); same load 0.25
    n = size // 4
    table = [None] * size
    total_disp, max_disp = 0, 0
    shards = [0] * 1024
    a, b, c = 1234567891011, 987654321, 55555
    for i in range(n):
        rep = [(a * i * i + b * i + c) % FP] + [i % 97] * 11
        enc = b"".join(x.to_bytes(COEFF_BYTES, "little") for x in rep)
        h = int.from_bytes(turboshake256(enc, 40), "little")
        idx = h & (size - 1)
        shards[(h >> 15) & 1023] += 1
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


# ---- BN254 Fp Montgomery multiplication: model of fp_mont.c ----
# Line-by-line Python model of the supplied C implementation
# (CIOS, 4x64-bit limbs, final conditional subtraction).  The
# runner cannot compile C; this verifies the algorithm and its
# canonical output.  The instruction price is derived in
# proof.md from fp_mont_aarch64.s (259 compiled instructions,
# ledgered at 300), not from this model.
M64 = (1 << 64) - 1
P_LIMBS = [0x3c208c16d87cfd47, 0x97816a916871ca8d,
           0xb85045b68181585d, 0x30644e72e131a029]
PINV = 0x87d20782e4866389

def fp_mont_mul_model(a, b):
    al = [(a >> (64 * i)) & M64 for i in range(4)]
    bl = [(b >> (64 * i)) & M64 for i in range(4)]
    t = [0] * 6
    for i in range(4):
        carry = 0
        for j in range(4):
            cur = al[j] * bl[i] + t[j] + carry
            t[j] = cur & M64
            carry = cur >> 64
        cur = t[4] + carry
        t[4] = cur & M64
        t[5] += cur >> 64
        m = (t[0] * PINV) & M64
        carry = (m * P_LIMBS[0] + t[0]) >> 64
        for j in range(1, 4):
            cur = m * P_LIMBS[j] + t[j] + carry
            t[j - 1] = cur & M64
            carry = cur >> 64
        cur = t[4] + carry
        t[3] = cur & M64
        t[4] = t[5] + (cur >> 64)
        t[5] = 0
    d = [0] * 4
    borrow = 0
    for j in range(4):
        cur = t[j] - P_LIMBS[j] - borrow
        d[j] = cur & M64
        borrow = 1 if cur < 0 else 0
    mask = M64 if (t[4] | (borrow ^ 1)) & 1 else 0
    out = [(d[j] & mask) | (t[j] & (~mask & M64)) for j in range(4)]
    return sum(x << (64 * i) for i, x in enumerate(out))

def fp_mont_checks(rng):
    assert sum(x << (64 * i) for i, x in enumerate(P_LIMBS)) == FP
    assert (-FP * PINV) % (1 << 64) == 1
    rinv = pow(1 << 256, -1, FP)
    cases = [(0, 0), (0, FP - 1), (1, 1), (1, FP - 1),
             (FP - 1, FP - 1), (FP - 1, FP - 2), (FP - 2, FP - 2),
             (2, 2)]
    cases += [(rng.randrange(FP), rng.randrange(FP))
              for _ in range(2000)]
    cases += [(FP - 1 - rng.randrange(1000),
               FP - 1 - rng.randrange(1000)) for _ in range(200)]
    for a, b in cases:
        o = fp_mont_mul_model(a, b)
        assert o == a * b * rinv % FP and 0 <= o < FP
    return len(cases)


# ---- production packed collision-table record (proof step 5) ----
# Exact production widths.  Hash H (320 bits): index bits 0-130
# (131 bits), fingerprint bits 131-194 (64), extended key bits
# 195-257 (63); 258 stored hash bits in total.  Leaf identifier:
# block-attempt counter c (107 bits) and within-block offset
# (22 bits), packed as identifier = (c << 22) | offset, 129 bits.
# Identifier field (192 bits) = identifier | (extended << 129).
# Slot (32 bytes, four 64-bit words): word 0 = fingerprint;
# words 1-2 = identifier low 128 bits; word 3 bit 0 = identifier
# bit 128 (the ONE remaining identifier bit), word 3 bits 1-63 =
# the 63-bit extended key.  Probe extraction is therefore
# word3 >> 1 (shift by ONE), yielding exactly the 63-bit extended
# key, compared against the incoming 63-bit extended key
# untruncated.  (The v8 layout reserved two identifier bits in
# word 3 and shifted by two, holding/comparing only 62 bits; the
# checks below include the genuine-collision case that layout
# missed, an extended key with its top bit, bit 62, set.)
INDEX_BITS, FP_BITS, EXT_BITS = 131, 64, 63
C_BITS, OFFSET_BITS = 107, 22
ID_BITS = C_BITS + OFFSET_BITS
assert (INDEX_BITS + FP_BITS + EXT_BITS) == 258
assert ID_BITS == 129 and ID_BITS + EXT_BITS == 192
assert ID_BITS - 128 == 1 and 64 - 1 == EXT_BITS

def hash_fields(h):
    """Split the 320-bit TurboSHAKE256 output integer into its fields."""
    assert 0 <= h < (1 << 320)
    return (h & ((1 << INDEX_BITS) - 1),
            (h >> 131) & ((1 << FP_BITS) - 1),
            (h >> 195) & ((1 << EXT_BITS) - 1))

def pack_record(fingerprint, c, offset, extended):
    assert 0 <= fingerprint < (1 << FP_BITS)
    assert 0 <= c < (1 << C_BITS)
    assert 0 <= offset < (1 << OFFSET_BITS)
    assert 0 <= extended < (1 << EXT_BITS)
    identifier = (c << OFFSET_BITS) | offset
    field = identifier | (extended << ID_BITS)
    words = (fingerprint,
             field & M64,
             (field >> 64) & M64,
             (field >> 128) & M64)
    # word 3: bit 0 is identifier bit 128, bits 1-63 extended key
    assert words[3] == ((identifier >> 128) & 1) | (extended << 1)
    return words

def unpack_record(words):
    fingerprint = words[0]
    field = words[1] | (words[2] << 64) | (words[3] << 128)
    identifier = field & ((1 << ID_BITS) - 1)
    extended = field >> ID_BITS
    assert extended < (1 << EXT_BITS)
    return fingerprint, identifier >> OFFSET_BITS, \
        identifier & ((1 << OFFSET_BITS) - 1), extended

def probe_compare(words, fingerprint, extended):
    """Mirror the itemised probe sequence of proof step 5.

    Occupancy is the OR of all four slot words (empty slot is the
    all-zero record); the extended key is extracted by shifting
    word 3 right by ONE and compared, untruncated, with the
    incoming 63-bit extended key, alongside the fingerprint.
    Returns "empty", "match" (regeneration candidate) or
    "continue" (occupied, not a candidate: keep probing)."""
    if words[0] | words[1] | words[2] | words[3] == 0:
        return "empty"
    extracted = words[3] >> 1
    assert extracted < (1 << EXT_BITS)
    if words[0] == fingerprint and extracted == extended:
        return "match"
    return "continue"

def packed_record_checks(rng):
    cases = []
    # Edge cases at every field boundary, incl. top bits set.
    for c in (0, 1, (1 << 106) - 1, 1 << 106, (1 << C_BITS) - 1):
        for offset in (0, 1, 2097152, (1 << OFFSET_BITS) - 1):
            for extended in (0, 1, 1 << 62, (1 << EXT_BITS) - 1,
                             (1 << 62) | 1):
                for fingerprint in (0, 1, (1 << FP_BITS) - 1):
                    cases.append((fingerprint, c, offset, extended))
    cases += [(rng.getrandbits(FP_BITS), rng.getrandbits(C_BITS),
               rng.randrange(2097153), rng.getrandbits(EXT_BITS))
              for _ in range(2000)]
    for fingerprint, c, offset, extended in cases:
        words = pack_record(fingerprint, c, offset, extended)
        # 32-byte little-endian serialisation round-trips exactly
        raw = b"".join(w.to_bytes(8, "little") for w in words)
        assert len(raw) == 32
        words2 = tuple(int.from_bytes(raw[i:i + 8], "little")
                       for i in range(0, 32, 8))
        assert words2 == words
        assert unpack_record(words) == (fingerprint, c, offset,
                                        extended)
        # Genuine collision: same fingerprint + extended key, any
        # identifier (here: a different leaf) must match, including
        # when the top extended-key bit is set.  This is the case
        # the v8 shift-by-two extraction missed.
        assert probe_compare(words, fingerprint, extended) == \
            ("empty" if words == (0, 0, 0, 0) else "match")
        # Truncation / near-miss cases must NOT match: differing
        # only in the top extended-key bit (bit 62), only in the
        # low extended-key bit, or only in the fingerprint.
        if words != (0, 0, 0, 0):
            assert probe_compare(
                words, fingerprint,
                extended ^ (1 << 62)) == "continue"
            assert probe_compare(
                words, fingerprint, extended ^ 1) == "continue"
            assert probe_compare(
                words, fingerprint ^ 1, extended) == "continue"
            assert probe_compare(
                words, fingerprint ^ (1 << 63),
                extended) == "continue"
    # Regression witness: with the top extended-key bit set, the
    # old shift-by-two extraction does not recover the declared
    # 63-bit key, while shift-by-one does.
    words = pack_record(1, 1 << 106, 2097152, (1 << 62) | 5)
    assert words[3] >> 1 == (1 << 62) | 5
    assert words[3] >> 2 != (1 << 62) | 5
    # Identifier top bit: c >= 2^106 sets identifier bit 128, which
    # lands in word 3 bit 0 and must not disturb the extended key.
    for c in ((1 << 106) - 1, 1 << 106, (1 << C_BITS) - 1):
        w = pack_record(7, c, 3, (1 << EXT_BITS) - 1)
        assert (w[3] & 1) == ((c >> 106) & 1)
        assert w[3] >> 1 == (1 << EXT_BITS) - 1
        assert unpack_record(w) == (7, c, 3, (1 << EXT_BITS) - 1)
    # Hash-field slicing at production widths: index/fingerprint/
    # extended key are exactly H bits 0-130 / 131-194 / 195-257,
    # and a record packed from them probe-matches its own fields.
    for _ in range(500):
        h = rng.getrandbits(320)
        index, fingerprint, extended = hash_fields(h)
        assert index == h & ((1 << 131) - 1)
        assert fingerprint == (h >> 131) & ((1 << 64) - 1)
        assert extended == (h >> 195) & ((1 << 63) - 1)
        w = pack_record(fingerprint, rng.getrandbits(C_BITS),
                        rng.randrange(2097153), extended)
        assert probe_compare(w, fingerprint, extended) == \
            ("empty" if w == (0, 0, 0, 0) else "match")
    # Empty slot: all-zero record is empty even for zero fields.
    assert probe_compare((0, 0, 0, 0), 0, 0) == "empty"
    return len(cases) + 500

def main():
    data = json.load(sys.stdin)
    rng = random.Random(int(data["seed"]))
    inv_ok, leaves = toy_tower(rng)
    ratios, sim, model, halved = block_simulation(rng)
    n_orbits = full_size_checks(rng)
    n_fp_cases = fp_mont_checks(rng)
    n_packed_cases = packed_record_checks(rng)
    n_turbo_vectors = turboshake_checks(rng)
    per_leaf = 122147
    sqrt_n_log2 = 125.005864
    s_cap = 1.0 - math.exp(-11 * 36 / 24)
    p_gate = 0.3902
    emin = math.sqrt(6 * math.pi / 11)
    expected_leaves_log2 = sqrt_n_log2 + math.log2(p_gate * emin)
    score = expected_leaves_log2 + math.log2(per_leaf / 20000.0)
    mean_disp, model_disp, max_disp, shard_ratio = hashed_table_simulation(rng)
    assert score < 126.75, score
    assert 126.75 - score >= 0.10, score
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
        "fp_mont_model_cases_checked": n_fp_cases,
        "fp_mont_canonical_output": True,
        "packed_record_cases_checked": n_packed_cases,
        "packed_record_layout": "word0 fingerprint(64); words1-2 identifier low 128; word3 bit0 identifier bit128, bits1-63 extended key(63), extraction shift right by 1",
        "packed_record_genuine_collision_match_incl_top_extended_bit": True,
        "turboshake256_rfc9861_test_vector_cases": n_turbo_vectors,
        "turboshake256_rfc9861_vectors_ok": True,
        "leaf_hash": "TurboSHAKE256 RFC 9861 D=0x1F, 384-byte input, 3 Keccak-p[1600,12] permutations at 4352 + 384 absorb/squeeze = 13440/leaf; step-2 PRF remains SHAKE256",
        "per_leaf_instructions": per_leaf,
        "s_cap": s_cap, "p_gate": p_gate,
        "success_lower_bound_model": p_gate * s_cap,
        "expected_leaves_log2": expected_leaves_log2,
        "recomputed_score": score, "claimed_score": 126.75,
        "hashed_table_mean_displacement": mean_disp,
        "hashed_table_model_displacement": model_disp,
        "hashed_table_max_displacement": max_disp,
        "hashed_table_shard_variance_ratio": shard_ratio,
        "all_checks_pass": True,
        "scope": "toy tower + TurboSHAKE256 RFC 9861 test vectors + full-size Frobenius/canonical-rep checks + abstract block simulation + TurboSHAKE256 hashed-table statistics + fp_mont.c model verification + production packed-record pack/decode/probe-compare checks at exact widths + arithmetic recomputation only; does not compile C or validate production heuristics or assembly counts (259-instruction count is read off supplied fp_mont_aarch64.s)",
    }))

if __name__ == "__main__":
    main()
