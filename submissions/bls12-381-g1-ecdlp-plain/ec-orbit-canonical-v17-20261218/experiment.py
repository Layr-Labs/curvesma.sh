#!/usr/bin/env python3
"""Checks for the bls12-381-g1-ecdlp-plain gated early-stop paired-leaf design (v17).

1. Limb-for-limb transliteration of the supplied kernel algorithm
   vs Python big integers: exact equality, canonical output < p,
   edge cases incl. a=p-1, b=p-2.
2. TurboSHAKE256 (RFC 9861, Keccak-p[1600,12], rate 136,
   capacity 512, D=0x1F) implemented in Python and verified
   against RFC 9861 test vectors; full-size canonical orbit
   representative invariant across the orbit, TurboSHAKE256
   hash invariant, distinct random orbits distinct.
3. Toy exponent-group dangerous-set sizes per automorphism channel
   and abstract block simulation vs the derived clustering model.
4. TurboSHAKE256-key linear-probing table statistics (mean
   displacement and 256-shard balance chi-square vs uniform).
5. Bounded step-identity redraw policy (step-2 PRF remains
   SHAKE256): distinct PRF input per attempt, abort after
   exactly 8 identity attempts.
6. Dimension-order forwarding simulation (proof step 5 rule):
   flags masked from descriptor word 1 before the address XOR,
   arrival iff both XOR words are zero, lowest differing bit
   with explicit conditional +64 link selection; random
   source/destination pairs, bit-64 edge case, nonzero flags,
   arrival. Asserts delivery in exactly Hamming-distance hops.
   Plus exact-mechanism queue/credit transport simulation
   modelling guard invocation counts explicitly (pending
   activations, not polling): blocked-arrival doorbell
   suppression, direct next-head service without a second
   entry guard, entry-guard executions at most one per
   descriptor-hop, dispatcher guard executions at most the
   returned batch size including batch size 1, blocked-flag
   set/clear counts, stale-tail and exactly-one-debit checks.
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

P = 4002409555221667393417789825735904156556882819939007885332058136124031650490837864442687629129015664037894272559787
R = 52435875175126190479447740508185965837690552500527637822603658699938581184513
FOLD = 6
LIMBS = 6
MONT_BITS = 384
KEY_BYTES = 48
C = 2000
PER_LEAF = 17771.0
CLAIM = 128.5
LOG2_COLD_LEAVES = 125.235607
M64 = (1 << 64) - 1
KERNEL_FILE = "fp_mont.c"
KERNEL_SHA256 = "179430eaeece6e983a1f8d8afa5a84a73620adc56091f15fc5ff77a8700a7bbe"
EXT_BITS = 62
ID_BITS = 130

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
    # leaf-size fixed wrapper: 32/48-byte input + D byte fits one
    # rate block, 40-byte output needs no second permutation;
    # distinct domain byte gives a distinct hash (domain separation)
    for _ln in (32, 48):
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
    shard_counts = [0] * 256
    for i in range(n_ins):
        h = int.from_bytes(turboshake256(
            canonical_rep(rng.randrange(1, P)).to_bytes(KEY_BYTES, "little"),
            16), "little")
        # shard balance: top byte of the same hash (disjoint
        # from the low slot-index bits) over 256 shards
        shard_counts[(h >> 112) & 255] += 1
        idx = h % slots
        d = 0
        while table[(idx + d) % slots] is not None:
            d += 1
        table[(idx + d) % slots] = i
        disp += d
    mean_disp = disp / n_ins
    disp_out = round(mean_disp, 3)
    assert 0.05 < mean_disp < 0.35
    shard_expected = n_ins / 256
    shard_chi2 = sum((c - shard_expected) ** 2 / shard_expected
                     for c in shard_counts)
    # chi-square, 255 dof: mean 255, sd about 22.6; bound is
    # about 5 sd above the mean under uniform shard assignment
    assert shard_chi2 < 370, shard_chi2
    shard_chi2_out = round(shard_chi2, 1)

    # 5. bounded step-identity redraw policy (proof step 3;
    # step-2 PRF remains SHAKE256, distinct from the leaf hash):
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
        dest_hi = dest_word1 & 0x1FF          # step (5) and-mask
        flags = (dest_word1 >> 9) & 0xFF      # flags ubfx (descriptor word 1)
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

    # 6b. Queue/credit transport sim (proof step 5), scaled
    # parameters (4-dim, ring cap 4, waiter cap 8, batch 2).
    # Invocation counts modelled explicitly via level-pending
    # activations, not polling: blocked arrival = publication
    # only (doorbell suppressed, no service/guard); dispatch
    # clears flag, continuation directly services next head
    # with no second entry guard; continuation-tail
    # decrement-and-branch exits at batch_remaining=0 with no
    # final guard re-test. Asserts entry-guard <=1 per
    # descriptor-hop, dispatcher guard <= batch size (incl.
    # batch 1), flag set/clear counts = parks/resumes,
    # delivery, capacity, exactly-one debit, fresh tail.
    class QueueSim:
        def __init__(self, dim, cap, batch, waiter_cap):
            self.dim, self.cap, self.batch = dim, cap, batch
            self.waiter_cap = waiter_cap
            self.nodes = list(range(1 << dim))
            self.in_slots = dict()
            self.in_head = dict(); self.in_tail = dict()
            for n in self.nodes:
                for l in range(dim + 1):
                    self.in_slots[(n, l)] = [None] * cap
                    self.in_head[(n, l)] = 0; self.in_tail[(n, l)] = 0
            self.out_slots = dict(); self.out_head = dict()
            self.out_tail = dict(); self.credits = dict()
            self.waiters = dict(); self.owed = dict()
            self.in_occ_count = dict(); self.out_occ_count = dict()
            for n in self.nodes:
                for l in range(dim + 1):
                    self.in_occ_count[(n, l)] = 0
            self.cum_returned = dict(); self.mailbox = dict()
            self.last_seen = dict(); self.doorbell = set()
            for n in self.nodes:
                for l in range(dim):
                    self.out_slots[(n, l)] = [None] * cap
                    self.out_head[(n, l)] = 0; self.out_tail[(n, l)] = 0
                    self.credits[(n, l)] = cap
                    self.waiters[(n, l)] = []
                    self.owed[(n, l)] = 0
                    self.out_occ_count[(n, l)] = 0
                    self.cum_returned[(n, l)] = 0
                    self.mailbox[(n, l)] = 0
                    self.last_seen[(n, l)] = 0
            self.blocked = set()  # (node, ring) with a parked head
            self.forward_pending = set()
            self.transport_pending = set()
            self.delivered = []
            self.stats = dict(parks=0, resumes=0, transports=0,
                              max_ring=0, stale_tail_cases=0,
                              waiter_max=0, flushes=0, flush_checks=0,
                              credit_return_messages=0,
                              dispatcher_guard_executions=0,
                              dispatcher_batches=0,
                              dispatcher_batch_credits=0,
                              dispatcher_guard_max_excess_over_batch=0,
                              resumed_credit_store_cases=0,
                              mailbox_writes=0,
                              mailbox_overwrites=0,
                              mailbox_services=0,
                              mailbox_credits_accounted=0,
                              blocked_flag_sets=0,
                              blocked_flag_clears=0,
                              blocked_arrivals_suppressed=0,
                              direct_next_head_services=0,
                              direct_transport_next_head_services=0,
                              entry_guard_executions=0,
                              entry_guard_max_per_descriptor_hop=0,
                              transport_guard_executions=0,
                              transport_guard_max_per_descriptor_hop=0,
                              destination_guard_executions=0,
                              forward_activations=0,
                              transport_activations=0)
        def in_occ(self, n, l):
            occ = self.in_occ_count[(n, l)]
            assert occ == sum(1 for x in self.in_slots[(n, l)]
                              if x is not None)
            assert 0 <= occ <= self.cap
            return occ
        def out_occ(self, n, l):
            occ = self.out_occ_count[(n, l)]
            assert occ == sum(1 for x in self.out_slots[(n, l)]
                              if x is not None)
            assert 0 <= occ <= self.cap
            return occ
        def in_push(self, n, l, d):
            tail = self.in_tail[(n, l)]
            assert self.in_slots[(n, l)][tail] is None, "inbound overflow"
            self.in_slots[(n, l)][tail] = d
            self.in_occ_count[(n, l)] += 1
            self.in_tail[(n, l)] = (tail + 1) % self.cap
            self.stats["max_ring"] = max(self.stats["max_ring"],
                                         self.in_occ(n, l))
            assert self.in_occ(n, l) <= self.cap
            if (n, l) in self.blocked:
                self.stats["blocked_arrivals_suppressed"] += 1
                assert (n, l) not in self.forward_pending
                assert d["entry_guard_hop"] == 0
            else:
                self.forward_pending.add((n, l))
        def in_head_desc(self, n, l):
            return self.in_slots[(n, l)][self.in_head[(n, l)]]
        def in_pop_head(self, n, l):
            head = self.in_head[(n, l)]
            d = self.in_slots[(n, l)][head]
            assert d is not None
            self.in_slots[(n, l)][head] = None
            self.in_head[(n, l)] = (head + 1) % self.cap
            self.in_occ_count[(n, l)] -= 1
            assert self.in_occ_count[(n, l)] >= 0
            return d
        def link_of(self, d):
            diff = d["node"] ^ d["dst"]
            assert diff != 0
            return (diff & -diff).bit_length() - 1
        def enqueue_outbound(self, n, link, d, fresh_tail):
            assert fresh_tail == self.out_tail[(n, link)], "stale tail"
            assert self.out_slots[(n, link)][fresh_tail] is None,                 "outbound slot overwrite"
            self.out_slots[(n, link)][fresh_tail] = d
            self.out_tail[(n, link)] = (fresh_tail + 1) % self.cap
            self.out_occ_count[(n, link)] += 1
            assert self.out_occ(n, link) <= self.cap
            self.transport_pending.add((n, link))
        def continuation_credit_store(self, n, link, d, reserved,
                                      credit_reg,
                                      dispatcher_debited=None):
            credit_dec = credit_reg - 1  # step (32)
            credit_next = credit_dec  # step (34): both paths
            self.credits[(n, link)] = credit_next  # step (35)
            if reserved:
                assert dispatcher_debited is not None
                assert d["debits_hop"] == 1
                assert self.credits[(n, link)] == dispatcher_debited,                     "resumed store restored pre-debit credit count"
                assert self.credits[(n, link)] == credit_reg - 1
                self.stats["resumed_credit_store_cases"] += 1
            else:
                assert credit_reg >= 1
                d["debits_hop"] += 1
                assert d["debits_hop"] == 1, "double credit debit"
                assert self.credits[(n, link)] == credit_reg - 1
        def owed_credit(self, n, ring):
            if ring >= self.dim:
                return
            self.stats["flush_checks"] += 1
            self.owed[(n, ring)] += 1
            sent = 0
            while self.owed[(n, ring)] >= self.batch:
                self.owed[(n, ring)] -= self.batch
                sent += 1
                self.return_credits(n, ring, self.batch)
            if self.owed[(n, ring)] > 0 and self.in_occ(n, ring) == 0:
                count = self.owed[(n, ring)]
                self.owed[(n, ring)] = 0
                self.stats["flushes"] += 1
                sent += 1
                self.return_credits(n, ring, count)
            assert sent <= 1, "two credit-return messages one drain"
            self.stats["credit_return_messages"] += sent
        def return_credits(self, receiver, link, count):
            sender = receiver ^ (1 << link)
            if self.mailbox[(sender, link)] != self.last_seen[(sender, link)]:
                self.stats["mailbox_overwrites"] += 1
            self.cum_returned[(receiver, link)] += count
            self.mailbox[(sender, link)] = self.cum_returned[(receiver, link)]
            self.doorbell.add((sender, link))
            self.stats["mailbox_writes"] += 1
        def service_mailboxes(self):
            progress = False
            while self.doorbell:
                for (sender, link) in sorted(self.doorbell):
                    self.doorbell.discard((sender, link))
                    cum = self.mailbox[(sender, link)]
                    diff = cum - self.last_seen[(sender, link)]
                    assert diff >= 0, "cumulative mailbox went back"
                    self.stats["mailbox_services"] += 1
                    if diff:
                        self.credits[(sender, link)] += diff
                        assert self.credits[(sender, link)] <= self.cap
                        self.last_seen[(sender, link)] = cum
                        self.stats["mailbox_credits_accounted"] += diff
                        progress = True
                        self.dispatch(sender, link, diff)
            return progress
        def park(self, n, ring, d, link):
            assert d["parks_hop"] == 0, "second park on same hop"
            assert (n, ring) not in self.blocked,                 "second waiter for one inbound ring"
            assert len(self.waiters[(n, link)]) < self.waiter_cap,                 "waiter-list capacity exceeded"
            assert self.in_head_desc(n, ring) is d
            d["parks_hop"] = 1
            self.stats["parks"] += 1
            entry = dict(ring=ring, head=self.in_head[(n, ring)],
                         link=link, desc=d,
                         tail_at_park=self.out_tail[(n, link)])
            self.waiters[(n, link)].append(entry)
            assert (n, ring) not in self.blocked
            self.blocked.add((n, ring))
            self.forward_pending.discard((n, ring))
            self.stats["blocked_flag_sets"] += 1
            self.stats["waiter_max"] = max(
                self.stats["waiter_max"], len(self.waiters[(n, link)]))
        def dispatch(self, n, link, batch_remaining):
            batch_size = batch_remaining
            assert batch_size > 0
            guard_executions = 0
            resumes_batch = 0
            unblocked_rings = []
            while True:
                guard_executions += 1
                self.stats["dispatcher_guard_executions"] += 1
                if not (batch_remaining > 0
                        and self.waiters[(n, link)]):
                    break
                entry = self.waiters[(n, link)].pop(0)
                d, ring = entry["desc"], entry["ring"]
                assert entry["link"] == link
                assert (n, ring) in self.blocked
                assert self.in_head_desc(n, ring) is d,                     "parked descriptor not at inbound head"
                assert self.in_head[(n, ring)] == entry["head"]
                fresh_tail = self.out_tail[(n, link)]  # step (59)
                credit_reg = self.credits[(n, link)]  # step (59)
                if fresh_tail != entry["tail_at_park"]:
                    self.stats["stale_tail_cases"] += 1
                assert credit_reg >= 1
                dispatcher_debited = credit_reg - 1
                self.credits[(n, link)] = dispatcher_debited
                d["debits_hop"] += 1
                assert d["debits_hop"] == 1, "double credit debit"
                reserved = 1  # step (62)
                assert (n, ring) in self.blocked
                self.blocked.discard((n, ring))
                self.stats["blocked_flag_clears"] += 1
                unblocked_rings.append(ring)
                self.enqueue_outbound(n, link, d, fresh_tail)
                self.continuation_credit_store(
                    n, link, d, reserved, credit_reg,
                    dispatcher_debited=dispatcher_debited)
                self.in_pop_head(n, ring)
                assert (n, ring) not in self.blocked,                     "blocked flag not cleared on dispatch"
                self.stats["resumes"] += 1
                resumes_batch += 1
                self.owed_credit(n, ring)
                batch_remaining -= 1
                if batch_remaining == 0:
                    break  # exit, no final dispatcher guard re-test
            assert guard_executions <= batch_size,                 "dispatcher guard executions exceed batch size"
            assert resumes_batch <= batch_size
            if batch_size == 1:
                assert guard_executions == 1,                     "batch-size-1 must execute dispatcher guard once"
            self.stats["dispatcher_batches"] += 1
            self.stats["dispatcher_batch_credits"] += batch_size
            self.stats["dispatcher_guard_max_excess_over_batch"] = max(
                self.stats["dispatcher_guard_max_excess_over_batch"],
                guard_executions - batch_size)
            assert self.stats["dispatcher_guard_max_excess_over_batch"] <= 0
            for ring in unblocked_rings:
                if self.in_occ(n, ring) > 0                         and (n, ring) not in self.blocked:
                    self.forward_pending.discard((n, ring))
                    self.forward_service(n, ring, via_guard=False)
            return dict(batch=batch_size,
                        guard_executions=guard_executions,
                        resumes=resumes_batch)
        def forward_service(self, n, ring, via_guard=True):
            assert (n, ring) not in self.blocked,                 "forwarding activation on blocked ring"
            assert self.in_occ(n, ring) > 0,                 "forwarding activation on empty ring"
            self.forward_pending.discard((n, ring))
            self.stats["forward_activations"] += 1
            first = True
            while self.in_occ(n, ring) > 0                     and (n, ring) not in self.blocked:
                d = self.in_head_desc(n, ring)
                assert d is not None
                if first and via_guard:
                    if d["node"] == d["dst"]:
                        assert d["destination_guard"] == 0
                        d["destination_guard"] = 1
                        self.stats["destination_guard_executions"] += 1
                    else:
                        assert d["entry_guard_hop"] == 0,                             "second entry guard in descriptor-hop"
                        d["entry_guard_hop"] = 1
                        self.stats["entry_guard_executions"] += 1
                        self.stats["entry_guard_max_per_descriptor_hop"] = max(
                            self.stats["entry_guard_max_per_descriptor_hop"],
                            d["entry_guard_hop"])
                else:
                    self.stats["direct_next_head_services"] += 1
                    assert d["entry_guard_hop"] == 0
                    assert d["destination_guard"] == 0
                first = False
                if d["node"] == d["dst"]:
                    self.in_pop_head(n, ring)
                    self.delivered.append(d)
                    self.owed_credit(n, ring)
                    continue
                link = self.link_of(d)
                if self.credits[(n, link)] < 1:
                    self.park(n, ring, d, link)
                    break
                fresh_tail = self.out_tail[(n, link)]  # step (18)
                credit_reg = self.credits[(n, link)]  # step (18)
                self.enqueue_outbound(n, link, d, fresh_tail)
                self.continuation_credit_store(n, link, d, 0, credit_reg)
                self.in_pop_head(n, ring)
                self.owed_credit(n, ring)
            if (n, ring) in self.blocked:
                assert (n, ring) not in self.forward_pending
            assert self.stats["entry_guard_max_per_descriptor_hop"] <= 1
            return True
        def service_forward_pending(self):
            progress = False
            while self.forward_pending:
                for (n, ring) in sorted(list(self.forward_pending)):
                    if (n, ring) not in self.forward_pending:
                        continue
                    assert (n, ring) not in self.blocked,                         "pending invocation for blocked ring"
                    assert self.in_occ(n, ring) > 0,                         "pending invocation for empty ring"
                    self.forward_service(n, ring, via_guard=True)
                    progress = True
            return progress
        def transport_service(self, n, link, via_guard=True):
            assert self.out_occ(n, link) > 0
            self.transport_pending.discard((n, link))
            self.stats["transport_activations"] += 1
            first = True
            while self.out_occ(n, link) > 0:
                head = self.out_head[(n, link)]
                d = self.out_slots[(n, link)][head]
                assert d is not None
                if first and via_guard:
                    assert d["transport_guard_hop"] == 0,                         "second transport guard in descriptor-hop"
                    d["transport_guard_hop"] = 1
                    self.stats["transport_guard_executions"] += 1
                    self.stats["transport_guard_max_per_descriptor_hop"] = max(
                        self.stats["transport_guard_max_per_descriptor_hop"],
                        d["transport_guard_hop"])
                else:
                    self.stats["direct_transport_next_head_services"] += 1
                    assert d["transport_guard_hop"] == 0
                first = False
                self.out_slots[(n, link)][head] = None
                self.out_head[(n, link)] = (head + 1) % self.cap
                self.out_occ_count[(n, link)] -= 1
                nb = n ^ (1 << link)
                assert d["debits_hop"] == 1
                assert d["entry_guard_hop"] <= 1
                assert d["transport_guard_hop"] <= 1
                d["node"] = nb; d["hops"] += 1
                d["parks_hop"] = 0; d["debits_hop"] = 0
                d["entry_guard_hop"] = 0; d["transport_guard_hop"] = 0
                self.in_push(nb, link, d)
                self.stats["transports"] += 1
            assert self.stats["transport_guard_max_per_descriptor_hop"] <= 1
            return True
        def service_transports(self):
            progress = False
            while self.transport_pending:
                for (n, link) in sorted(list(self.transport_pending)):
                    if (n, link) not in self.transport_pending:
                        continue
                    assert self.out_occ(n, link) > 0
                    self.transport_service(n, link, via_guard=True)
                    progress = True
            return progress
    def mk_desc(i, dst, node=0):
        return dict(id=i, dst=dst, node=node, parks_hop=0,
                    debits_hop=0, hops=0, entry_guard_hop=0,
                    transport_guard_hop=0, destination_guard=0)
    def stale_tail_scenario():
        sim = QueueSim(3, 4, 2, 8)
        for key in list(sim.credits):
            sim.credits[key] = 0
        a, b, c = mk_desc(1, 1), mk_desc(2, 1), mk_desc(3, 1)
        sim.in_push(0, 1, a); sim.in_push(0, 2, b)
        sim.in_push(0, 3, c)  # source ring
        assert sim.forward_pending == set([(0, 1), (0, 2), (0, 3)])
        sim.forward_service(0, 1)  # A parks, entry guard once
        sim.forward_service(0, 2)  # B parks, entry guard once
        assert sim.in_head_desc(0, 1) is a
        assert sim.in_head_desc(0, 2) is b
        assert len(sim.waiters[(0, 0)]) == 2
        assert sim.blocked == set([(0, 1), (0, 2)])
        assert sim.forward_pending == set([(0, 3)])
        assert a["entry_guard_hop"] == 1 and b["entry_guard_hop"] == 1
        assert sim.stats["entry_guard_executions"] == 2
        assert sim.stats["blocked_flag_sets"] == 2
        sim.credits[(0, 0)] = 1  # one credit returns; C uses it
        sim.forward_service(0, 3)
        assert sim.out_tail[(0, 0)] == 1
        assert c["debits_hop"] == 1 and sim.credits[(0, 0)] == 0
        sim.credits[(0, 0)] += 2  # batch return, then dispatch
        result = sim.dispatch(0, 0, 2)
        assert result["guard_executions"] == 2
        assert result["resumes"] == 2
        assert sim.out_slots[(0, 0)][:3] == [c, a, b]
        assert a["debits_hop"] == 1 and b["debits_hop"] == 1
        assert sim.credits[(0, 0)] == 0
        assert sim.stats["stale_tail_cases"] == 2
        assert sim.stats["parks"] == 2 and sim.stats["resumes"] == 2
        assert not sim.blocked and not sim.waiters[(0, 0)]
        assert sim.stats["blocked_flag_clears"] == 2
        assert sim.stats["blocked_flag_sets"] == sim.stats["parks"]
        assert sim.stats["blocked_flag_clears"] == sim.stats["resumes"]
        return sim.stats
    def blocked_arrival_batch1_scenario():
        sim = QueueSim(3, 4, 2, 8)
        for key in list(sim.credits):
            sim.credits[key] = 0
        a, d = mk_desc(1, 1), mk_desc(2, 1)
        sim.in_push(0, 1, a)
        sim.forward_service(0, 1)  # A parks
        assert a["entry_guard_hop"] == 1
        assert sim.stats["blocked_flag_sets"] == 1
        assert sim.blocked == set([(0, 1)])
        sim.in_push(0, 1, d)  # arrival at blocked ring
        assert sim.stats["blocked_arrivals_suppressed"] == 1
        assert d["entry_guard_hop"] == 0
        assert sim.stats["entry_guard_executions"] == 1
        assert not sim.forward_pending
        assert sim.in_head_desc(0, 1) is a
        sim.credits[(0, 0)] += 1  # batch size 1 return
        result = sim.dispatch(0, 0, 1)
        assert result["batch"] == 1
        assert result["guard_executions"] == 1
        assert result["resumes"] == 1
        assert a["debits_hop"] == 1 and sim.credits[(0, 0)] == 0
        assert sim.stats["direct_next_head_services"] == 1
        assert d["entry_guard_hop"] == 0
        assert sim.stats["entry_guard_executions"] == 1
        assert sim.in_head_desc(0, 1) is d
        assert sim.blocked == set([(0, 1)])
        assert sim.stats["blocked_flag_sets"] == 2
        assert sim.stats["blocked_flag_clears"] == 1
        sim.credits[(0, 0)] += 1  # second batch size 1 return
        result = sim.dispatch(0, 0, 1)
        assert result["guard_executions"] == 1
        assert result["resumes"] == 1
        assert d["debits_hop"] == 1 and d["entry_guard_hop"] == 0
        assert sim.out_slots[(0, 0)][:2] == [a, d]
        assert not sim.blocked
        assert sim.stats["dispatcher_guard_executions"] == 2
        assert sim.stats["dispatcher_batches"] == 2
        assert sim.stats["dispatcher_batch_credits"] == 2
        assert sim.stats["blocked_flag_sets"] == sim.stats["parks"] == 2
        assert sim.stats["blocked_flag_clears"] == sim.stats["resumes"] == 2
        assert sim.stats["entry_guard_max_per_descriptor_hop"] <= 1
        return sim.stats
    def mailbox_scenario():
        sim = QueueSim(3, 4, 2, 8)
        sim.credits[(0, 0)] = 0
        sim.return_credits(1, 0, 1)
        sim.return_credits(1, 0, 2)
        assert sim.mailbox[(0, 0)] == 3
        assert sim.credits[(0, 0)] == 0
        assert sim.service_mailboxes()
        assert sim.credits[(0, 0)] == 3
        assert sim.last_seen[(0, 0)] == 3
        assert sim.stats["dispatcher_guard_executions"] == 1
        sim.doorbell.add((0, 0))  # spurious, diff 0
        assert not sim.service_mailboxes()
        assert sim.credits[(0, 0)] == 3
        assert sim.stats["dispatcher_guard_executions"] == 1
        sim.return_credits(1, 0, 1)
        assert sim.service_mailboxes()
        assert sim.credits[(0, 0)] == 4
        assert sim.stats["dispatcher_guard_executions"] == 2
        assert sim.stats["mailbox_overwrites"] == 1
        assert sim.stats["mailbox_credits_accounted"] == 4
        return sim.stats
    mailbox_stats = mailbox_scenario()
    stale_stats = stale_tail_scenario()
    blocked_stats = blocked_arrival_batch1_scenario()
    def queue_transport_sim(seed_rng):
        sim = QueueSim(4, 4, 2, 8)
        descs = []
        for i in range(600):
            src = seed_rng.randrange(16)
            dst = seed_rng.randrange(16)
            d = mk_desc(i, dst, node=src)
            descs.append(d)
            if src == dst:
                sim.delivered.append(d)
            else:
                d["pending_src"] = src
        pending = [d for d in descs if "pending_src" in d]
        for _round in range(100000):
            if len(sim.delivered) == len(descs):
                break
            progress = False
            still = []
            for d in pending:
                src = d["pending_src"]
                if sim.in_occ(src, sim.dim) < sim.cap:
                    sim.in_push(src, sim.dim, d); progress = True
                else:
                    still.append(d)
            pending = still
            if sim.service_forward_pending():
                progress = True
            if sim.service_transports():
                progress = True
            if sim.service_mailboxes():
                progress = True
            assert progress, "deadlock in queue transport sim"
        assert len(sim.delivered) == len(descs)
        for d in descs:
            assert d["hops"] <= sim.dim
            assert d["entry_guard_hop"] <= 1
            assert d["transport_guard_hop"] <= 1
        assert sim.stats["resumes"] <= sim.stats["parks"]
        assert sim.stats["waiter_max"] <= sim.waiter_cap
        assert sim.stats["flushes"] > 0
        assert sim.stats["credit_return_messages"] >= sim.stats["flushes"]
        sim.service_mailboxes()
        for n in sim.nodes:
            for l in range(sim.dim):
                assert sim.credits[(n, l)] == sim.cap
                assert sim.mailbox[(n, l)] == sim.last_seen[(n, l)]
                assert sim.owed[(n, l)] == 0
        assert sim.stats["mailbox_overwrites"] > 0
        assert sim.stats["mailbox_credits_accounted"] == sum(sim.cum_returned.values())
        assert sim.stats["entry_guard_max_per_descriptor_hop"] <= 1
        assert sim.stats["transport_guard_max_per_descriptor_hop"] <= 1
        assert sim.stats["entry_guard_executions"] <= sim.stats["transports"]
        assert sim.stats["transport_guard_executions"] <= sim.stats["transports"]
        assert sim.stats["dispatcher_guard_executions"] <=             sim.stats["dispatcher_batch_credits"]
        assert sim.stats["dispatcher_guard_max_excess_over_batch"] <= 0
        assert sim.stats["dispatcher_batches"] > 0
        assert sim.stats["blocked_flag_sets"] == sim.stats["parks"]
        assert sim.stats["blocked_flag_clears"] == sim.stats["resumes"]
        assert not sim.blocked
        assert not sim.forward_pending
        assert not sim.transport_pending
        return sim.stats
    qt_stats = queue_transport_sim(rng)
    assert qt_stats["transports"] > 0
    assert stale_stats["stale_tail_cases"] == 2
    assert blocked_stats["blocked_arrivals_suppressed"] == 1
    assert blocked_stats["direct_next_head_services"] == 1
    assert stale_stats["resumed_credit_store_cases"] == 2
    assert qt_stats["resumed_credit_store_cases"] == qt_stats["resumes"] > 0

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
        "hashed_table_shard_balance_chi2_256_shards": shard_chi2_out,
        "hashed_table_shard_balance_vs_uniform": True,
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
        "queue_transport_sim_delivered_all": True,
        "queue_transport_parks": qt_stats["parks"],
        "queue_transport_resumes_le_parks": True,
        "queue_transport_stale_tail_scenario_cases": stale_stats["stale_tail_cases"],
        "queue_transport_exactly_one_debit_per_hop": True,
        "queue_transport_resumed_credit_store_equals_dispatcher_debit": True,
        "queue_transport_resumed_credit_store_cases": qt_stats["resumed_credit_store_cases"] + stale_stats["resumed_credit_store_cases"],
        "queue_transport_waiter_capacity_enforced": True,
        "queue_transport_partial_flushes": qt_stats["flushes"],
        "queue_transport_flush_checks": qt_stats["flush_checks"],
        "queue_transport_credit_return_messages": qt_stats["credit_return_messages"],
        "queue_transport_entry_guard_executions": qt_stats["entry_guard_executions"],
        "queue_transport_entry_guard_max_per_descriptor_hop": max(qt_stats["entry_guard_max_per_descriptor_hop"], stale_stats["entry_guard_max_per_descriptor_hop"], blocked_stats["entry_guard_max_per_descriptor_hop"]),
        "queue_transport_entry_guard_le_one_per_descriptor_hop": True,
        "queue_transport_transport_guard_max_per_descriptor_hop": qt_stats["transport_guard_max_per_descriptor_hop"],
        "queue_transport_dispatcher_guard_executions": qt_stats["dispatcher_guard_executions"],
        "queue_transport_dispatcher_batches": qt_stats["dispatcher_batches"],
        "queue_transport_dispatcher_batch_credits": qt_stats["dispatcher_batch_credits"],
        "queue_transport_dispatcher_guard_le_batch_size": True,
        "queue_transport_blocked_arrivals_suppressed": qt_stats["blocked_arrivals_suppressed"] + blocked_stats["blocked_arrivals_suppressed"],
        "queue_transport_direct_next_head_services": qt_stats["direct_next_head_services"] + blocked_stats["direct_next_head_services"],
        "queue_transport_blocked_arrival_batch1_scenario_batches": blocked_stats["dispatcher_batches"],
        "queue_transport_blocked_arrival_batch1_scenario_guard_executions_total": blocked_stats["dispatcher_guard_executions"],
        "queue_transport_blocked_arrival_batch1_scenario_resumes_total": blocked_stats["resumes"],
        "queue_transport_max_ring_le_capacity": True,
        "queue_transport_mailbox_overwrites": qt_stats["mailbox_overwrites"],
        "queue_transport_mailbox_writes": qt_stats["mailbox_writes"],
        "queue_transport_mailbox_credits_accounted": qt_stats["mailbox_credits_accounted"],
        "queue_transport_mailbox_exactly_once": True,
        "queue_transport_mailbox_scenario_overwrites": mailbox_stats["mailbox_overwrites"],
        "queue_transport_blocked_flag_sets": qt_stats["blocked_flag_sets"] + stale_stats["blocked_flag_sets"] + blocked_stats["blocked_flag_sets"],
        "queue_transport_blocked_flag_clears": qt_stats["blocked_flag_clears"] + stale_stats["blocked_flag_clears"] + blocked_stats["blocked_flag_clears"],
        "queue_transport_blocked_flag_sets_equal_parks": True,
        "queue_transport_blocked_flag_clears_equal_resumes": True,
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
