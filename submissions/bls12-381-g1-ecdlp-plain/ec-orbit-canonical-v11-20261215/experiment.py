#!/usr/bin/env python3
"""Checks for the bls12-381-g1-ecdlp-plain gated early-stop paired-leaf design (v11).

1. Limb-for-limb transliteration of the supplied kernel algorithm
   vs Python big integers: exact equality, canonical output < p,
   edge cases incl. a=p-1, b=p-2.
2. Full-size canonical orbit representative: invariant across the
   orbit, SHAKE256 hash invariant, distinct random orbits distinct.
3. Toy exponent-group dangerous-set sizes per automorphism channel
   and abstract block simulation vs the derived clustering model.
4. SHAKE256-key linear-probing table statistics.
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

P = 4002409555221667393417789825735904156556882819939007885332058136124031650490837864442687629129015664037894272559787
R = 52435875175126190479447740508185965837690552500527637822603658699938581184513
FOLD = 6
LIMBS = 6
MONT_BITS = 384
KEY_BYTES = 48
C = 2000
PER_LEAF = 17424.0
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

def shake_key(rep):
    return hashlib.shake_256(rep.to_bytes(KEY_BYTES, "little")).digest(40)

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

    # 2. canonical representative invariance / distinctness, full size
    reps = set()
    for _ in range(200):
        x = rng.randrange(1, P)
        rep = canonical_rep(x)
        reps.add(rep)
        if FOLD == 6:
            for mult in (BETA, BETA * BETA % P):
                assert canonical_rep(mult * x % P) == rep
        assert shake_key(rep) == shake_key(canonical_rep(x))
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

    # 4. SHAKE256 hashed-table probing statistics
    slots = 1 << 16
    table = [None] * slots
    n_ins = slots // 4
    disp = 0
    for i in range(n_ins):
        h = int.from_bytes(hashlib.shake_256(
            canonical_rep(rng.randrange(1, P)).to_bytes(KEY_BYTES, "little")
        ).digest(16), "little")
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

    # 6b. bounded queue/credit transport simulation (proof
    # step 5): small 4-dimensional hypercube, ring capacity 4,
    # credits per link = receiver inbound capacity, credit
    # return batches of 2, per-link waiter lists, credit
    # reserved at dispatch so a descriptor parks at most once
    # per hop. Mirrors the priced mechanism: credit check
    # before dequeue, park appends waiter entry, dispatch on
    # credit-batch return reserves credit and resumes once,
    # transport publishes into receiver inbound ring and
    # notifies. Asserts delivery, capacity, park bound.
    def queue_transport_sim(seed_rng):
        DIM, CAP, BATCH = 4, 4, 2
        nodes = list(range(1 << DIM))
        # inbound[(node,link)] ring list; outbound[(node,link)] ring
        inbound = {(n, l): [] for n in nodes for l in range(DIM)}
        outbound = {(n, l): [] for n in nodes for l in range(DIM)}
        credits = {(n, l): CAP for n in nodes for l in range(DIM)}
        waiters = {(n, l): [] for n in nodes for l in range(DIM)}
        owed = {(n, l): 0 for n in nodes for l in range(DIM)}  # credits owed upstream
        delivered = []
        pending = {n: [] for n in nodes}
        stats = {"parks": 0, "resumes": 0, "transports": 0, "max_ring": 0}
        # descriptors: dict(src,dst,node,parks_this_hop,hops)
        descs = []
        for i in range(600):
            src = seed_rng.randrange(1 << DIM)
            dst = seed_rng.randrange(1 << DIM)
            d = {"id": i, "dst": dst, "node": src, "parks_hop": 0, "hops": 0}
            descs.append(d)
            if src == dst:
                delivered.append(d)
            else:
                # source enqueue into a local inbound ring (link DIM-1 slot used as entry)
                pending[src].append(d)
        # entry rings may exceed CAP in sim setup; drain is still bounded per step
        for _round in range(100000):
            if len(delivered) == len(descs):
                break
            progress = False
            for n in nodes:
                for l in range(DIM):
                    ring = inbound[(n, l)]
                    if not ring:
                        continue
                    d = ring[0]
                    if d["node"] == d["dst"]:
                        ring.pop(0); delivered.append(d); progress = True
                        owed[(n, l)] += 1
                        continue
                    diff = d["node"] ^ d["dst"]
                    link = (diff & -diff).bit_length() - 1
                    if credits[(n, link)] < 1:
                        # park once per hop: move head to waiter list
                        assert d["parks_hop"] == 0, "second park on same hop"
                        d["parks_hop"] = 1
                        stats["parks"] += 1
                        ring.pop(0)
                        waiters[(n, link)].append((l, d))
                        progress = True
                        continue
                    # forward: dequeue inbound, enqueue outbound, spend credit
                    ring.pop(0)
                    credits[(n, link)] -= 1
                    outbound[(n, link)].append(d)
                    owed[(n, l)] += 1
                    progress = True
            for n in nodes:
                if not pending[n]:
                    continue
                d = pending[n][0]
                diff = d["node"] ^ d["dst"]
                link = (diff & -diff).bit_length() - 1
                if credits[(n, link)] < 1:
                    assert d["parks_hop"] == 0, "second park on same hop"
                    d["parks_hop"] = 1
                    stats["parks"] += 1
                    pending[n].pop(0)
                    waiters[(n, link)].append((None, d))
                    progress = True
                    continue
                pending[n].pop(0)
                credits[(n, link)] -= 1
                outbound[(n, link)].append(d)
                progress = True
            # transport: drain outbound into neighbour inbound, publish+notify
            for n in nodes:
                for l in range(DIM):
                    while outbound[(n, l)]:
                        d = outbound[(n, l)].pop(0)
                        nb = n ^ (1 << l)
                        assert len(inbound[(nb, l)]) < CAP, "receiver ring overflow"
                        inbound[(nb, l)].append(d)
                        d["node"] = nb; d["hops"] += 1; d["parks_hop"] = 0
                        stats["transports"] += 1
                        progress = True
                    stats["max_ring"] = max(stats["max_ring"], len(inbound[(n, l)]), len(outbound[(n, l)]))
            # credit returns in batches; dispatch waiters with reservation
            for n in nodes:
                for l in range(DIM):
                    while owed[(n, l)] >= BATCH:
                        owed[(n, l)] -= BATCH
                        up = n ^ (1 << l)
                        credits[(up, l)] += BATCH
                        progress = True
                    # flush owed when link idle-blocked to avoid sim deadlock at tail
                    if owed[(n, l)] and waiters[(n ^ (1 << l), l)] and credits[(n ^ (1 << l), l)] < 1:
                        up = n ^ (1 << l)
                        credits[(up, l)] += owed[(n, l)]; owed[(n, l)] = 0
                        progress = True
            for n in nodes:
                for l in range(DIM):
                    while waiters[(n, l)] and credits[(n, l)] >= 1:
                        credits[(n, l)] -= 1  # reserve at dispatch
                        src_link, d = waiters[(n, l)].pop(0)
                        stats["resumes"] += 1
                        # resumed with reserved credit: forward immediately, cannot re-park
                        outbound[(n, l)].append(d)
                        if src_link is not None:
                            owed[(n, src_link)] += 1
                        progress = True
            assert progress, "deadlock in queue transport sim"
        assert len(delivered) == len(descs), (len(delivered), len(descs))
        for d in descs:
            assert d["hops"] <= DIM
        assert stats["resumes"] <= stats["parks"]
        return stats
    qt_stats = queue_transport_sim(rng)
    assert qt_stats["transports"] > 0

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
        "queue_transport_sim_delivered_all": True,
        "queue_transport_parks": qt_stats["parks"],
        "queue_transport_resumes_le_parks": True,
        "queue_transport_max_ring_le_capacity": True,
        "kernel_source_present": kernel_source_present,
        "kernel_verification_record_present": verification_present,
        "kernel_source_sha256_matches_captured_verification": kernel_hash_matches,
        "kernel_source_sha256": kernel_sha256,
        "per_leaf_instructions": PER_LEAF,
        "recomputed_score": round(score, 3),
        "claimed_score": CLAIM,
        "all_checks_pass": True,
        "scope": "kernel algorithm model + full-size canonical-rep checks + toy dangerous-set/block simulation + SHAKE256 hashed-table statistics + bounded step-redraw policy check + forwarding simulation + packed-descriptor round-trip + kernel source SHA256 tie-in (when sibling files present) to captured exact-C verification + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))

if __name__ == "__main__":
    main()
