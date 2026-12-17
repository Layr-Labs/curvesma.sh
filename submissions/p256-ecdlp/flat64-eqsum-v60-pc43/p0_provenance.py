#!/usr/bin/env python3
"""Phase-0 provenance/resolution check for flat64-eqsum-v60-pc43 (phase0.md
Section 5): bit-exact record layouts, origin-record routing, the exact-(1,1) and
exactly-3 emission rules, true-common-sum recovery, the mod-r representation
update, and delivery-record algebra. Self-contained (standard library only);
invoked by experiment.py."""
from __future__ import annotations
import random

# NIST P-256 field prime p and base-point group order r (SEC 2 v2.0 Section 2.4.2).
_P256 = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
_R256 = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
_M64 = (1 << 64) - 1


def _limbs(v, n):
    return [(v >> (64 * i)) & _M64 for i in range(n)]


def _pint(ls):
    return sum(l << (64 * i) for i, l in enumerate(ls))


def incr_mod_r(a, s, r):
    """The Section 5.8 representation update, realized exactly as specified:
    a 4-limb carry-add forms the 257-bit sum a + s, then ONE 257-bit conditional
    subtraction of r is applied (the sum >= r test is: carry limb set, or the
    256-bit part >= r). Because a, s < r gives a + s < 2r, at most one correction
    is ever needed and the result is canonical in [0, r). Returns (result, nsub)."""
    al, sl, rl = _limbs(a, 4), _limbs(s, 4), _limbs(r, 4)
    carry = 0
    t = [0] * 4
    for i in range(4):
        v = al[i] + sl[i] + carry
        t[i] = v & _M64
        carry = v >> 64
    ge = carry == 1
    if not ge:
        for i in range(3, -1, -1):
            if t[i] != rl[i]:
                ge = t[i] > rl[i]
                break
        else:
            ge = True  # t == r
    if ge:
        S5 = t + [carry]      # 257-bit sum, little-endian (carry is the 5th limb)
        R5 = rl + [0]
        borrow = 0
        out = [0] * 5
        for i in range(5):
            d = S5[i] - R5[i] - borrow
            if d < 0:
                d += (1 << 64)
                borrow = 1
            else:
                borrow = 0
            out[i] = d & _M64
        assert out[4] == 0    # result < r < 2^256, so the carry limb clears
        return _pint(out[:4]), 1
    return _pint(t), 0


def chk_mod_r_realization(rng: random.Random):
    """Validate the mod-r representation update against closed-form Python integer
    arithmetic on the real P-256 order r, including the reviewer's mod-p trap and
    the 2^256 boundary. The field kernels (gfp_mul/fe_add, mod p, Montgomery) are
    never used for scalars; this is the realization the spec charges."""
    P, R = _P256, _R256
    assert 0 < R < P < 2 * R and P % R == P - R
    # Reviewer's exact counterexample: a_c = r-1, s_c = p-r+1, k = 1. The required
    # scalar is (r-1 + p-r+1) mod r = p mod r = p - r; mod-p arithmetic returns 0.
    a_c, s_c = R - 1, P - R + 1
    assert 0 <= s_c < R
    required = (a_c + 1 * s_c) % R
    modp = (a_c + 1 * s_c) % P
    a1, nsub = incr_mod_r(a_c, s_c, R)
    assert required == P - R and modp == 0 and required != modp
    assert a1 == required and nsub <= 1
    # Incremental chains match the closed form (a_c + k*s_c) mod r for every k,
    # over boundary and random seeds, applying at most one correction per step.
    def chain(a0, s0, K):
        a = a0
        for k in range(1, K + 1):
            a, ns = incr_mod_r(a, s0, R)
            assert ns <= 1
            assert a == (a0 + k * s0) % R
    for a0 in (0, 1, R - 1, R - 2, R - 100):
        for s0 in (1, 2, R - 1, R - 2, P - R + 1):
            if 0 <= s0 < R:
                chain(a0, s0, 300)
    for _ in range(150):
        chain(rng.randrange(R), 1 + rng.randrange(R - 1), rng.randrange(1, 60))
    return {"p_minus_r": P - R, "reviewer_modp_trap": modp, "incremental_matches": True,
            "max_corrections": 1}


def chk_p0_provenance(rng: random.Random):
    """phase0.md Section 5: bit-exact record layouts, origin-record provenance,
    true-common-sum recovery and delivery-record algebra on toy parameters
    (E/F_1009), plus the mod-r representation realization on the real P-256 r."""
    p_s = 1009
    b_s = 6
    assert (4 * (-27) + 27 * b_s * b_s) % p_s != 0  # nonsingular

    def t_add(u, v):
        if u is None:
            return v
        if v is None:
            return u
        x1, y1 = u
        x2, y2 = v
        if x1 == x2:
            if (y1 + y2) % p_s == 0:
                return None
            lam = ((3 * x1 * x1 - 3) * pow((2 * y1) % p_s, -1, p_s)) % p_s
        else:
            lam = ((y2 - y1) * pow((x2 - x1) % p_s, -1, p_s)) % p_s
        x3 = (lam * lam - x1 - x2) % p_s
        return (x3, (lam * (x1 - x3) - y1) % p_s)

    def t_mul(k, pt):
        acc = None
        while k > 0:
            if k & 1:
                acc = t_add(acc, pt)
            pt = t_add(pt, pt)
            k >>= 1
        return acc

    # Toy curve E/F_1009; r_s = ord(P) by stepping (no primality needed: the Section 2
    # chain identity and the Section 5.8 resolution hold for any point's order).
    P_t = None
    for x in range(p_s):
        rhs = (x * x * x - 3 * x + b_s) % p_s
        for y in range(p_s):
            if (y * y) % p_s == rhs and (x, y) != (0, 0):
                P_t = (x, y)
                break
        if P_t:
            break
    assert P_t is not None
    r_s = 0
    acc = None
    while True:
        acc = t_add(acc, P_t)
        r_s += 1
        if acc is None:
            break
        if r_s > 4 * p_s:
            r_s = 0
            break
    assert acc is None and 0 < r_s <= 4 * p_s
    Q_t = t_mul(7, P_t)

    # --- bit-exact record layouts (production widths, phase0.md Section 5.1) ---
    def pack(fields):
        v = 0
        for val, w in fields:
            assert 0 <= val < (1 << w)
            v = (v << w) | val
        return v.to_bytes((sum(w for _, w in fields) + 7) // 8, "little")

    def unpack(blob, fields):
        v = int.from_bytes(blob, "little")
        out = []
        for val, w in reversed(fields):
            out.insert(0, v & ((1 << w) - 1))
            v >>= w
        return out, v

    POINT_LAYOUT = [(None, 256), (None, 73), (None, 18), (None, 20), (None, 1), (None, 16)]
    PAIR_LAYOUT = [(None, 71), (None, 73), (None, 45), (None, 45), (None, 16)]
    assert sum(w for _, w in POINT_LAYOUT) == 384 <= 512
    assert sum(w for _, w in PAIR_LAYOUT) == 250 <= 512

    prov = [(rng.randrange(1 << 73), rng.randrange(1 << 18), rng.randrange(1 << 20), rng.randrange(2))
            for _ in range(6)]
    xs = [rng.randrange(1 << 256) for _ in range(6)]
    # Hexad record: six x-coordinates + six origin records + serial/flags, NO sum field
    # (the true common sum is recovered from the x-coordinates at resolution, §5.8).
    HEX_LAYOUT = [(x, 256) for x in xs] + [(0, 112) for _ in range(6)] + [(0, 96)]
    assert sum(w for _, w in HEX_LAYOUT) == 1536 + 672 + 96 == 2304 <= 2560
    # Delivery record: six x-coordinates + six canonical (a_j, b_j) mod r + true sum + serial.
    reps = [(rng.randrange(1 << 256), rng.randrange(1 << 256)) for _ in range(6)]
    s_true = rng.randrange(1 << 256)
    DEL_LAYOUT = ([(x, 256) for x in xs] + [(v, 256) for ab in reps for v in ab]
                  + [(s_true, 256), (0, 256)])
    assert sum(w for _, w in DEL_LAYOUT) == 1536 + 3072 + 256 + 256 == 5120

    hx = pack([(rng.randrange(1 << 256), 256) for _ in range(6)] +
              [(0, 112) for _ in range(6)] + [(0, 96), (0, 256)])
    assert len(hx) == 320
    vals, rest = unpack(hx, [(0, 256)] * 6 + [(0, 112)] * 6 + [(0, 96), (0, 256)])
    assert rest == 0 and len(vals) == 14
    dl = pack([(rng.randrange(1 << 256), 256) for _ in range(18)] + [(0, 256), (0, 256)])
    assert len(dl) == 640

    # --- protocol flow: chains -> origin records -> Stage-A (1,1) -> Stage-B exactly-3
    #     -> hexad record -> seed resolution -> delivery record ---
    # The toy modulus collapses the Stage-B sum space (every exact-(1,1) pair has
    # f_0a + f_0b = 0 mod 101, so all pairs share one sum); binning statistics are
    # the lemmas' job — this check covers provenance, resolution and record algebra.
    N_NODES = 8
    CHAINS_PER_NODE = 4  # 2 per side: toy load ~0.5 points per Stage-A key
    TOY_LEN = 31
    M0 = 37  # f_0(x) = (M0*x + A0) mod p_s is a bijection on F_p_s
    A0 = 53
    f0 = lambda x: (M0 * x + A0) % p_s
    f0_inv = lambda v: (pow(M0, -1, p_s) * (v - A0)) % p_s

    chains = []  # (node_id, side, chain_id, a_c, b_c, s_c)
    cid = 0
    for node in range(N_NODES):
        for side in (0, 1):
            for _ in range(CHAINS_PER_NODE // 2):
                chains.append((node, side, cid, rng.randrange(r_s), rng.randrange(r_s),
                               1 + rng.randrange(r_s - 1)))
                cid += 1
    seed_of = {(node, c): (a_c, b_c, s_c) for (node, side, c, a_c, b_c, s_c) in chains}

    records = []  # point records: (f_0 value, origin record); origin = (node, chain, k, side)
    for (node, side, c, a_c, b_c, s_c) in chains:
        Z = t_add(t_mul(a_c, P_t), t_mul(b_c, Q_t))
        for k in range(TOY_LEN):
            Zk = t_add(t_mul((a_c + k * s_c) % r_s, P_t), t_mul(b_c, Q_t))
            assert Zk == Z  # Section 2 identity: stepping equals the closed form
            if Z is not None:
                records.append((f0(Z[0]), (node, c, k, side)))
            Z = t_add(Z, t_mul(s_c, P_t))
    assert len(records) > 0

    # Stage A: scan every routing key u; a bin emits the pair (X_a, X_b) iff it
    # receives exactly one L_0 point with f_0 = u and exactly one L_1 point with
    # f_0 = -u (routing h_A = f_0 mod B_low for L_0, -f_0 mod B_low for L_1). Every
    # emitted pair then has exact sum s(e) = f_0a + f_0b = 0 mod B_low.
    candidates = []
    for u in range(p_s):
        l0 = [rec for rec in records if rec[0] == u % p_s and rec[1][3] == 0]
        l1 = [rec for rec in records if rec[0] == (-u) % p_s and rec[1][3] == 1]
        if len(l0) == 1 and len(l1) == 1:
            candidates.append((l0[0], l1[0]))
    assert len(candidates) >= 3, "toy density too low for exact-(1,1) bins"
    pairs = [(ra, rb, (ra[0] + rb[0]) % p_s) for (ra, rb) in candidates[:4]]
    assert all(pr[2] == 0 for pr in pairs)

    # Stage B: group pairs by exact sum; a bin emits iff its set count is exactly 3.
    def assemble(group):
        by_sum = {}
        for pr in group:
            by_sum.setdefault(pr[2], []).append(pr)
        out = []
        for s_e, grp in by_sum.items():
            if len(grp) != 3:
                continue  # 2-pair and 4+-pair bins deterministically emit nothing
            xcs, provs = [], []
            for (ra, rb, _) in grp:
                for (f, org) in (ra, rb):
                    xcs.append(f0_inv(f))                   # recover x from the stored f_0
                    provs.append(org)                   # origin record travels verbatim
            if len(set(xcs)) != 6:
                continue
            out.append((xcs, provs, s_e))
        return out

    # Negative control first: with all four candidate pairs the (single) sum bin has
    # set count 4, so the exactly-3 rule emits nothing (order-free, post-barrier).
    assert assemble(pairs) == []
    # Now drop one pair: set count 3 emits exactly one hexad. Retry across candidate
    # combinations until the six x-coordinates are pairwise distinct (assembly check).
    hexads = []
    for _ in range(400):
        trip = [pairs[i] for i in rng.sample(range(len(pairs)), 3)]
        hexads = assemble(trip)
        if hexads:
            break
    assert len(hexads) == 1

    # Resolution (phase0.md Section 5.8): origin records -> stored seeds -> exact
    # representations (a_j, b_j); recover the TRUE common sum s = (x_0+x_1) mod p_s
    # (the coordinate system proof.md Section 2 consumes), NOT the f_0-coordinate
    # sum s(e); build the delivery record on E/F_1009.
    xcs, provs, s_e = hexads[0]
    # True common sum from the recovered x-coordinates; equal across all three pairs
    # because f_0 is an affine bijection (s(e) = M0*s + 2*A0, M0 != 0).
    s_true = (xcs[0] + xcs[1]) % p_s
    assert (xcs[2] + xcs[3]) % p_s == s_true and (xcs[4] + xcs[5]) % p_s == s_true
    # Conversion identity: s = M0^{-1}(s(e) - 2*A0) mod p_s. With s_e = 0, M0 = 37,
    # A0 = 53, p_s = 1009 this is the reviewer's example: s(e) = 0 but the x-pairs sum
    # to 488, so the delivered value must be 488, not 0.
    assert s_true == (pow(M0, -1, p_s) * (s_e - 2 * A0)) % p_s == 488
    del_fields = [(x, 256) for x in xcs]
    for j, org in enumerate(provs):
        a_c, b_c, s_c = seed_of[org[:2]]
        a_j = (a_c + org[2] * s_c) % r_s
        b_j = b_c
        Zj = t_add(t_mul(a_j, P_t), t_mul(b_j, Q_t))
        assert Zj is not None and Zj[0] == xcs[j]
        del_fields += [(a_j, 256), (b_j, 256)]
    del_fields += [(s_true, 256), (0, 256)]
    del_blob = pack(del_fields)
    assert len(del_blob) == 640
    vals, rest = unpack(del_blob, [(0, 256)] * 6 + [(0, 256)] * 12 + [(0, 256), (0, 256)])
    assert rest == 0 and vals[18] == s_true == 488 and vals[18] != s_e
    for j, org in enumerate(provs):
        a_c, b_c, s_c = seed_of[org[:2]]
        assert vals[6 + 2 * j] == (a_c + org[2] * s_c) % r_s
        assert vals[7 + 2 * j] == b_c

    # Negative controls.
    # (a) wrong position: shifting k by 1 changes the point (s_c != 0 mod r), so the
    #     delivered representation is position-sensitive.
    node, c, k, side = provs[0]
    a_c, b_c, s_c = seed_of[(node, c)]
    Zk = t_add(t_mul((a_c + k * s_c) % r_s, P_t), t_mul(b_c, Q_t))
    Zk1 = t_add(t_mul((a_c + (k + 1) * s_c) % r_s, P_t), t_mul(b_c, Q_t))
    assert Zk is not None and Zk[0] == xcs[0] and Zk1 != Zk
    # (b) unknown origin: a record whose origin names a chain outside the buffer
    #     cannot be resolved — the mapping is total only over stored chains.
    try:
        seed_of[(N_NODES, 0)]
        assert False
    except KeyError:
        pass

    mod_r = chk_mod_r_realization(rng)
    return {"nodes": N_NODES, "chains": len(chains), "point_records": len(records),
            "stage_a_candidates": len(candidates), "pairs_exercised": len(pairs),
            "hexads_assembled": len(hexads), "points_resolved": 6,
            "delivered_true_sum": s_true, "delivered_f0_sum": s_e,
            "mod_r_realization": mod_r,
            "record_bits": {"point": 384, "pair": 250, "hexad": 2304, "delivery": 5120}}
