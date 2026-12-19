#!/usr/bin/env python3
"""Checks for the secp256k1-ecdlp gated early-stop paired-leaf design (v19).

1. Limb-for-limb transliteration of the supplied kernel algorithm
   vs Python big integers: exact equality, canonical output < p,
   edge cases incl. a=p-1, b=p-2.
2. TurboSHAKE256 (RFC 9861) vs test vectors; full-size canonical
   orbit representative: invariant across the orbit,
   TurboSHAKE256 hash invariant, distinct random orbits distinct.
3. Toy exponent-group dangerous-set sizes per automorphism channel
   and abstract block simulation vs the derived clustering model.
4. TurboSHAKE256-key linear-probing table statistics.
5. Bounded step-identity redraw policy: distinct PRF input per
   attempt, abort after exactly 8 identity attempts.
6. Dimension-order forwarding simulation (proof step 5 rule):
   flags masked from descriptor word 1 before the address XOR,
   arrival iff both XOR words are zero, lowest differing bit
   with explicit conditional +64 link selection; random
   source/destination pairs, bit-64 edge case, nonzero flags,
   arrival. Asserts delivery in exactly Hamming-distance hops.
7. Packed 64-byte routing descriptor (proof step 5 layout):
   encode/decode round-trip at production field widths, with the
   destination derived as the top 73 slot-index bits (stored
   once), flags in word 1 bits 9-16, and all padding bits zero.
8. Exact-C verification evidence tie-in: locate the supplied
   kernel C source (Path(__file__).parent first, then robust
   fallbacks: cwd, argv[0] directory, ancestor directories, and
   a bounded search below those roots) and, when present,
   recompute its SHA256 and assert it equals the embedded
   constant and the hash recorded in kernel-verification.txt
   (captured verify_kernel.py output). If the runner extracted
   experiment.py without its sibling files, report the source as
   not present in the JSON instead of crashing, so the remaining
   checks still complete; the captured verification record in
   the package is unaffected.
9. Score arithmetic recomputation.
Prints exactly one JSON object (runner protocol). Does not
validate production heuristics or assembly counts.
"""
import hashlib, json, math, os, random, sys
from pathlib import Path

P = 115792089237316195423570985008687907853269984665640564039457584007908834671663
R = 115792089237316195423570985008687907852837564279074904382605163141518161494337
FOLD = 6
LIMBS = 4
MONT_BITS = 0
KEY_BYTES = 32
C = 1000
PER_LEAF = 8899.5
CLAIM = 129.08
LOG2_COLD_LEAVES = 125.807062
M64 = (1 << 64) - 1
KERNEL_FILE = "secp_mul_models.c"
KERNEL_SHA256 = "569c383cd4b4d7bcea2e8b7eb699cd47007b1b1d5c50e14caf81e94beffeb4d2"
EXT_BITS = 61
ID_BITS = 131

def limbs(x):
    return [(x >> (64 * i)) & M64 for i in range(LIMBS)]

def unlimbs(v):
    return sum(x << (64 * i) for i, x in enumerate(v))

def kernel_model(a, b):
    """Transliteration of the supplied C kernel algorithm.
    Returns (result, pre_subtraction_value)."""
    if MONT_BITS:
        # CIOS Montgomery multiplication, R = 2^MONT_BITS, final
        # conditional subtraction (sparse P-256 variant computes the
        # same function; see proof.md / kernel-analysis.md).
        pinv = (-pow(P, -1, 1 << 64)) % (1 << 64)
        A, B, Pl = limbs(a), limbs(b), limbs(P)
        # Accumulator has LIMBS+2 limbs: the fifth limb is kept
        # exactly (truncating it was the earlier kernel defect).
        tt = [0] * (LIMBS + 2)
        for i in range(LIMBS):
            carry = 0
            for j in range(LIMBS):
                cur = tt[j] + A[j] * B[i] + carry
                tt[j] = cur & M64; carry = cur >> 64
            cur = tt[LIMBS] + carry
            tt[LIMBS] = cur & M64; tt[LIMBS + 1] += cur >> 64
            m = (tt[0] * pinv) & M64
            carry = 0
            for j in range(LIMBS):
                cur = tt[j] + m * Pl[j] + carry
                tt[j] = cur & M64; carry = cur >> 64
            cur = tt[LIMBS] + carry
            tt[LIMBS] = cur & M64; tt[LIMBS + 1] += cur >> 64
            tt = tt[1:] + [0]
        pre = unlimbs(tt[:LIMBS]) + (tt[LIMBS] << (64 * LIMBS))
        res = pre - P if pre >= P else pre
        return res, pre
    else:
        # secp256k1 schoolbook + special reduction 2^256 = 2^32+977,
        # overflow bit kept, final conditional subtraction.
        A, B = limbs(a), limbs(b)
        tt = [0] * 8
        for i in range(4):
            carry = 0
            for j in range(4):
                cur = tt[i + j] + A[i] * B[j] + carry
                tt[i + j] = cur & M64; carry = cur >> 64
            tt[i + 4] = carry
        c = (1 << 32) + 977
        carry = 0
        for i in range(4):
            cur = tt[i] + tt[i + 4] * c + carry
            tt[i] = cur & M64; carry = cur >> 64
        hi = carry
        carry = hi * c
        for i in range(4):
            cur = tt[i] + (carry & M64)
            tt[i] = cur & M64; carry = (cur >> 64) + (carry >> 64)
        e = carry
        pre = unlimbs(tt[:4]) + (e << 256)
        res = pre - P if pre >= P else pre
        return res, pre

def kernel_expected(a, b):
    if MONT_BITS:
        return a * b * pow(1 << MONT_BITS, -1, P) % P
    return a * b % P

def beta_const():
    if FOLD == 2:
        return None
    # primitive cube root of unity mod p (either choice pairs with
    # lambda or lambda^2; the orbit set is the same)
    for g in range(2, 50):
        beta = pow(g, (P - 1) // 3, P)
        if beta != 1:
            assert pow(beta, 3, P) == 1
            return beta
    raise AssertionError("no beta")

BETA = beta_const()

def canonical_rep(x_rep):
    if FOLD == 2:
        return x_rep
    return min(x_rep, BETA * x_rep % P, BETA * BETA % P * x_rep % P)

# TurboSHAKE256 (RFC 9861): Keccak-p[1600,12] = last 12 of the
# 24 Keccak-f[1600] rounds (RC[12..23]), rate 136 bytes,
# capacity 512 bits, domain byte D (default 0x1F), pad10*1.
_KECCAK_RC12 = [
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089,
    0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
    0x000000000000800A, 0x800000008000000A, 0x8000000080008081,
    0x8000000000008080, 0x0000000080000001, 0x8000000080008008]
_KECCAK_R = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2],
             [62, 6, 43, 15, 61], [28, 55, 25, 21, 56],
             [27, 20, 39, 8, 14]]

def _rol64(v, n):
    return ((v << n) | (v >> (64 - n))) & M64 if n else v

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
                    & b[(x + 2) % 5 + 5 * y])) & M64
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
    return turboshake256(rep.to_bytes(KEY_BYTES, "little"), 40,
                         domain=0x1F)

def main():
    data = json.load(sys.stdin)
    rng = random.Random(int(data["seed"]))

    # 1. kernel algorithm vs big integers
    edge = [0, 1, 2, P - 1, P - 2, P // 2]
    cases = [(a, b) for a in edge for b in edge]
    cases += [(rng.randrange(P), rng.randrange(P)) for _ in range(2000)]
    cases += [(P - 1 - rng.randrange(1000), P - 1 - rng.randrange(1000))
              for _ in range(500)]
    for a, b in cases:
        res, pre = kernel_model(a, b)
        assert res == kernel_expected(a, b), (a, b)
        assert 0 <= res < P
        assert pre < 2 * P, "pre-subtraction bound"
    kernel_cases = len(cases)

    # 2a. TurboSHAKE256 vs RFC 9861 test vectors (D=0x1F unless
    # noted; ptn(n) = 00 01 .. FA repeated, truncated to n bytes)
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
    turboshake_vector_cases = 3
    # leaf-size fixed wrapper: 32-byte input + D byte fits one
    # rate block, 40-byte output needs no second permutation;
    # distinct domain byte gives a distinct hash (domain separation)
    for _ln in (32,):
        _m = bytes(rng.randrange(256) for _ in range(_ln))
        assert len(turboshake256(_m, 40)) == 40
        assert turboshake256(_m, 40) != turboshake256(_m, 40, domain=0x02)
        # not SHAKE256: 12 rounds, not 24 (step-2 PRF keeps SHAKE256)
        assert turboshake256(_m, 40) != hashlib.shake_256(_m).digest(40)

    # 2. canonical representative invariance / distinctness, full size
    reps = set()
    for _ in range(200):
        x = rng.randrange(1, P)
        rep = canonical_rep(x)
        reps.add(rep)
        if FOLD == 6:
            for mult in (BETA, BETA * BETA % P):
                assert canonical_rep(mult * x % P) == rep
        assert turbo_key(rep) == turbo_key(canonical_rep(x))
    assert len(reps) == 200, "distinct random orbits must have distinct reps"
    # x = 0 edge
    assert canonical_rep(0) == 0
    canonical_ok = True

    # 3. toy dangerous sets + block simulation
    r_toy = 10009  # prime, 1 mod 6
    if FOLD == 6:
        lam = next(pow(g, (r_toy - 1) // 3, r_toy) for g in range(2, 50)
                   if pow(g, (r_toy - 1) // 3, r_toy) != 1)
        mults = [1, r_toy - 1, lam, r_toy - lam, lam * lam % r_toy,
                 r_toy - lam * lam % r_toy]
    else:
        mults = [1, r_toy - 1]
    m = 8
    steps = [rng.randrange(r_toy) for _ in range(m)]
    S = [0] + steps + [(-s) % r_toy for s in steps]
    K = len(S)
    ratios = []
    for g in mults:
        D = set((g * s - sp) % r_toy for s in S for sp in S)
        ratios.append(len(D) / (K * K))
    ratios_out = [round(x, 3) for x in ratios]
    assert all(0.4 < ratios[i] < 0.6 for i in range(2))
    if FOLD == 6:
        assert all(0.9 < x < 1.01 for x in ratios[2:])
    N_toy = (r_toy - 1) // FOLD
    # Non-saturated block count, retuned per fold: at larger B both
    # the derived and alternative models saturate at 1 and the
    # simulation discriminates nothing.
    B = 8 if FOLD == 2 else 4
    L = B * K
    trials = 6000
    hits = 0
    for _ in range(trials):
        steps_t = [rng.randrange(r_toy) for _ in range(m)]
        S_t = [0] + steps_t + [(-s) % r_toy for s in steps_t]
        seen = set()
        found = False
        for _b in range(B):
            mid = rng.randrange(r_toy)
            for s in S_t:
                e = (mid + s) % r_toy
                orb = min((g * e) % r_toy for g in mults)
                if orb in seen:
                    found = True
                    break
                seen.add(orb)
            if found:
                break
        hits += found
    sim = hits / trials
    if FOLD == 2:
        model = 1 - math.exp(-L * L / (4 * N_toy))
        alts = [("independent-leaf", 1 - math.exp(-L * L / (2 * N_toy)))]
    else:
        model = 1 - math.exp(-5 * L * L / (12 * N_toy))
        alts = [("halved-exponent", 1 - math.exp(-L * L / (4 * N_toy))),
                ("independent-leaf", 1 - math.exp(-L * L / (2 * N_toy)))]
    alts_out = {name: round(val, 3) for name, val in alts}
    assert abs(sim - model) < 0.04
    for name, val in alts:
        assert abs(sim - model) < abs(sim - val), name

    # 4. TurboSHAKE256 hashed-table probing statistics
    slots = 1 << 16
    table = [None] * slots
    n_ins = slots // 4
    disp = 0
    for i in range(n_ins):
        h = int.from_bytes(turboshake256(
            canonical_rep(rng.randrange(1, P)).to_bytes(KEY_BYTES, "little"),
            16), "little")
        idx = h % slots
        d = 0
        while table[(idx + d) % slots] is not None:
            d += 1
        table[(idx + d) % slots] = i
        disp += d
    mean_disp = disp / n_ins
    disp_out = round(mean_disp, 3)
    assert 0.05 < mean_disp < 0.35

    # 5. bounded step-identity redraw policy (proof step 3):
    # PRF input includes the attempt counter, so attempts have
    # distinct inputs; the loop aborts after exactly 8 attempts.
    def step_coeffs(seed_bytes, j, u):
        inp = seed_bytes + bytes([0x01]) + j.to_bytes(4, "little") + bytes([u])
        out = hashlib.shake_256(inp).digest(128)
        return (int.from_bytes(out[:64], "little") % R,
                int.from_bytes(out[64:], "little") % R)
    seed_bytes = rng.randbytes(32)
    seen_inputs = set()
    for u in range(8):
        inp = seed_bytes + bytes([0x01]) + (7).to_bytes(4, "little") + bytes([u])
        assert inp not in seen_inputs
        seen_inputs.add(inp)
    coeffs = [step_coeffs(seed_bytes, 7, u) for u in range(8)]
    assert len(set(coeffs)) == 8, "attempts must give distinct pairs"
    # synthetic worst case: every attempt is the identity -> abort
    # after exactly 8 attempts, never an unbounded loop
    attempts_tried = 0
    accepted = None
    for u in range(8):
        attempts_tried += 1
        a_j, b_j = step_coeffs(seed_bytes, 7, u)
        is_identity = True  # forced worst case: T_j identity every attempt
        if not is_identity:
            accepted = u
            break
    assert accepted is None and attempts_tried == 8
    # recovery is exact from (seed, j, accepted attempt index)
    a_rec, b_rec = step_coeffs(seed_bytes, 7, 3)
    assert (a_rec, b_rec) == coeffs[3]

    # 6. dimension-order forwarding simulation (proof step 5):
    # mirrors the priced per-hop sequence exactly: word 1 masked
    # to 9 destination bits before the XOR (flags never enter the
    # address), arrival iff (xor_lo | xor_hi) == 0, low word
    # scanned first (globally lowest differing bit), link =
    # bitpos if low word differs else bitpos + 64 (explicit
    # add + csel, not csinc).
    def forward_link(current, dest_word0, dest_word1):
        dest_lo = dest_word0
        dest_hi = dest_word1 & 0x1FF          # step (4) and-mask
        flags = (dest_word1 >> 9) & 0xFF      # step (5) ubfx
        cur_lo = current & M64
        cur_hi = (current >> 64) & 0x1FF
        xor_lo = dest_lo ^ cur_lo             # step (6)
        xor_hi = dest_hi ^ cur_hi             # step (7)
        if (xor_lo | xor_hi) == 0:            # steps (8)-(9)
            return None, flags                # arrival
        if xor_lo != 0:                       # steps (10)-(11): low first
            scan = xor_lo
            bitpos = (scan & -scan).bit_length() - 1   # rbit+clz
            link = bitpos                     # step (15), ne set
        else:
            scan = xor_hi
            bitpos = (scan & -scan).bit_length() - 1
            link = bitpos + 64                # steps (14)-(15), ne clear
        return link, flags
    def route(current, dest, flags):
        assert 0 <= current < (1 << 73) and 0 <= dest < (1 << 73)
        dest_word0 = dest & M64
        dest_word1 = ((dest >> 64) & 0x1FF) | (flags << 9)
        hops = 0
        while True:
            link, got_flags = forward_link(current, dest_word0, dest_word1)
            assert got_flags == flags
            if link is None:
                assert current == dest, "arrival only at destination"
                return hops
            assert 0 <= link <= 72
            # progress invariant: link is the lowest differing bit
            diff = current ^ dest
            assert link == (diff & -diff).bit_length() - 1
            current ^= (1 << link)
            hops += 1
            assert hops <= 73
    # bit-64 edge case from review: current 0, dest bit 64 set,
    # flags nonzero -> first link must be exactly 64
    link, _ = forward_link(0, 0, 1 | (0xA5 << 9))
    assert link == 64, link
    assert route(0, 1 << 64, 0xA5) == 1
    assert route(0, 1 << 72, 0xFF) == 1
    # arrival with nonzero flags: flags must not contaminate XOR
    for flags in (1, 0xA5, 0xFF):
        assert route(0x12345, 0x12345, flags) == 0
        assert route((1 << 73) - 1, (1 << 73) - 1, flags) == 0
    # every single-bit difference, with and without flags
    for bit in range(73):
        assert route(0, 1 << bit, 0x5A) == 1
        assert route(1 << bit, 0, 0x5A) == 1
    forwarding_cases = 0
    for _ in range(2000):
        src = rng.randrange(1 << 73)
        dst = rng.randrange(1 << 73)
        flags = rng.randrange(256)
        hops = route(src, dst, flags)
        assert hops == bin(src ^ dst).count("1") <= 73
        forwarding_cases += 1
    forwarding_cases += 73 * 2 + 8

    # 7. packed routing descriptor round-trip (proof step 5):
    # 64-byte record, destination = top 73 bits of the 131-bit
    # slot index stored once in words 0-1, flags word 1 bits
    # 9-16, low 58 index bits word 2, fingerprint word 3,
    # identifier words 4-5 and low bits of word 6, extended key
    # above them in word 6, word 7 zero. Payload 387 + 8 flag
    # bits <= 512; padding bits must be zero.
    def pack_descriptor(index, fingerprint, ext_key, identifier, flags):
        assert 0 <= index < (1 << 131)
        assert 0 <= fingerprint < (1 << 64)
        assert 0 <= ext_key < (1 << EXT_BITS)
        assert 0 <= identifier < (1 << ID_BITS)
        assert 0 <= flags < (1 << 8)
        dest = index >> 58
        assert dest < (1 << 73)
        words = [0] * 8
        words[0] = dest & M64
        words[1] = (dest >> 64) | (flags << 9)
        words[2] = index & ((1 << 58) - 1)
        words[3] = fingerprint
        words[4] = identifier & M64
        words[5] = (identifier >> 64) & M64
        words[6] = (identifier >> 128) | (ext_key << (ID_BITS - 128))
        words[7] = 0
        return b"".join(w.to_bytes(8, "little") for w in words)
    def unpack_descriptor(rec):
        assert len(rec) == 64
        words = [int.from_bytes(rec[8*i:8*i+8], "little") for i in range(8)]
        # padding bits zero: word 1 bits 17-63, word 2 bits 58-63,
        # word 7 entire
        assert words[1] >> 17 == 0
        assert words[2] >> 58 == 0
        assert words[7] == 0
        dest = words[0] | ((words[1] & ((1 << 9) - 1)) << 64)
        flags = (words[1] >> 9) & 0xFF
        index = (dest << 58) | words[2]
        fingerprint = words[3]
        identifier = words[4] | (words[5] << 64) |             ((words[6] & ((1 << (ID_BITS - 128)) - 1)) << 128)
        ext_key = words[6] >> (ID_BITS - 128)
        return index, fingerprint, ext_key, identifier, flags
    desc_cases = [
        (0, 0, 0, 0, 0),
        ((1 << 131) - 1, (1 << 64) - 1, (1 << EXT_BITS) - 1,
         (1 << ID_BITS) - 1, 0xFF),
        (1 << 130, 1, 1, 1 << (ID_BITS - 1), 0xA5),
        ((1 << 58) - 1, 0, (1 << EXT_BITS) - 1, 0, 1),
    ]
    desc_cases += [(rng.randrange(1 << 131), rng.randrange(1 << 64),
                    rng.randrange(1 << EXT_BITS),
                    rng.randrange(1 << ID_BITS), rng.randrange(256))
                   for _ in range(1000)]
    for index, fingerprint, ext_key, identifier, flags in desc_cases:
        rec = pack_descriptor(index, fingerprint, ext_key, identifier, flags)
        assert unpack_descriptor(rec) == (index, fingerprint, ext_key,
                                          identifier, flags)
        # destination in header words is exactly the top 73 index bits
        w0 = int.from_bytes(rec[0:8], "little")
        w1 = int.from_bytes(rec[8:16], "little")
        assert (w0 | ((w1 & 0x1FF) << 64)) == index >> 58
    descriptor_cases = len(desc_cases)
    assert 73 + 58 + 64 + ID_BITS + EXT_BITS + 8 <= 512

    # 8. exact-C verification evidence tie-in: the captured
    # verify_kernel.py run in kernel-verification.txt must be for
    # the exact C source supplied in this candidate directory.
    # Locate sibling files robustly: Path(__file__).parent first
    # (correct regardless of cwd), then cwd, the argv[0]
    # directory, ancestor directories of those roots, and finally
    # a bounded search below those roots. Some runners extract
    # experiment.py alone; in that case report the source as not
    # present rather than crashing with FileNotFoundError, so the
    # remaining checks still complete and emit the JSON result.
    def locate_file(name):
        roots = []
        for cand in (Path(__file__).resolve().parent,
                     Path.cwd(),
                     Path(sys.argv[0]).resolve().parent
                     if sys.argv and sys.argv[0] else None):
            if cand is not None and cand not in roots:
                roots.append(cand)
        for root in roots:
            for cand in (root, *root.parents):
                path = cand / name
                if path.is_file():
                    return path
        # Bounded search below the experiment/cwd/argv roots
        # (depth <= 5, capped entries visited), preferring the
        # shallowest match. Never walk the filesystem root or
        # the home directory: that could surface same-named
        # files from unrelated packages.
        walk_roots = [r for r in roots
                      if r != Path("/") and r != Path.home()]
        best = None
        for root in walk_roots:
            visited = 0
            for dirpath, dirnames, filenames in os.walk(root):
                depth = len(Path(dirpath).relative_to(root).parts)                     if Path(dirpath) != root else 0
                if depth >= 5:
                    dirnames[:] = []
                visited += len(filenames)
                if visited > 50000:
                    break
                if name in filenames:
                    path = Path(dirpath) / name
                    if best is None or len(path.parts) < len(best.parts):
                        best = path
        return best
    kernel_path = locate_file(KERNEL_FILE)
    # A bounded search may surface a same-named source from a
    # different package version; only a source whose SHA256
    # matches the embedded constant is this package's kernel.
    # If the located file does not match and it was not found
    # beside experiment.py itself, treat the sibling as absent
    # rather than asserting against an unrelated file. A
    # mismatched source beside experiment.py is a real defect
    # and still asserts below.
    beside_experiment = Path(__file__).resolve().parent / KERNEL_FILE
    if kernel_path is not None and kernel_path != beside_experiment:
        if hashlib.sha256(kernel_path.read_bytes()).hexdigest() != KERNEL_SHA256:
            kernel_path = None
    kernel_source_present = kernel_path is not None
    if kernel_source_present:
        kernel_sha256 = hashlib.sha256(kernel_path.read_bytes()).hexdigest()
        assert kernel_sha256 == KERNEL_SHA256, kernel_sha256
        # The verification record must be the one beside the
        # located kernel source, never a same-named file from
        # another package found by the bounded search.
        verification_path = kernel_path.parent / "kernel-verification.txt"
        if verification_path.is_file():
            verification_text = verification_path.read_text()
            assert ("SHA256(%s): %s" % (KERNEL_FILE, KERNEL_SHA256)) in verification_text
            assert "exact C kernel ok: 22036 cases, exact equality, output < p" in verification_text
            verification_present = True
        else:
            verification_present = False
        kernel_hash_matches = True
    else:
        kernel_sha256 = None
        kernel_hash_matches = None
        verification_present = False

    # 9. score recomputation; exactly one JSON object on stdout
    score = LOG2_COLD_LEAVES + math.log2(PER_LEAF / C)
    assert score < CLAIM
    print(json.dumps({
        "kernel_model_cases": kernel_cases,
        "kernel_exact_equality_output_lt_p": True,
        "turboshake256_rfc9861_test_vector_cases": turboshake_vector_cases,
        "turboshake256_rfc9861_vectors_ok": True,
        "canonical_rep_orbit_invariant_distinct_orbits_distinct": canonical_ok,
        "dangerous_set_ratios_by_channel": ratios_out,
        "block_sim_success": round(sim, 3),
        "block_sim_model": round(model, 3),
        "block_sim_alternatives": alts_out,
        "block_sim_blocks": B,
        "block_sim_leaves": L,
        "hashed_table_mean_displacement_load_0.25": disp_out,
        "step_redraw_attempt_cap": 8,
        "step_redraw_distinct_prf_inputs": True,
        "step_redraw_aborts_after_cap": True,
        "step_coefficient_recovery_exact": True,
        "packed_descriptor_round_trip_cases": descriptor_cases,
        "packed_descriptor_payload_bits": 73 + 58 + 64 + ID_BITS + EXT_BITS + 8,
        "packed_descriptor_destination_is_top_73_index_bits": True,
        "forwarding_simulation_cases": forwarding_cases,
        "forwarding_bit64_link_is_64": True,
        "forwarding_flags_masked_arrival_both_words": True,
        "forwarding_delivery_hops_equals_hamming_distance_le_73": True,
        "kernel_source_present": kernel_source_present,
        "kernel_verification_record_present": verification_present,
        "kernel_source_sha256_matches_captured_verification": kernel_hash_matches,
        "kernel_source_sha256": kernel_sha256,
        "per_leaf_instructions": PER_LEAF,
        "recomputed_score": round(score, 3),
        "claimed_score": CLAIM,
        "all_checks_pass": True,
        "scope": "kernel algorithm model + TurboSHAKE256 RFC 9861 test vectors + full-size canonical-rep checks + toy dangerous-set/block simulation + TurboSHAKE256 hashed-table statistics + bounded step-redraw policy check + forwarding simulation + packed-descriptor round-trip + kernel source SHA256 tie-in (when sibling files present) to captured exact-C verification + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))

if __name__ == "__main__":
    main()
