#!/usr/bin/env python3
"""Phase-0 provenance/resolution check for flat64-eqsum-v60-pc43 (phase0.md
Section 5): bit-exact record layouts, origin-record routing, the exact-(1,1) and
exactly-3 emission rules, and seed-to-representation resolution. Self-contained
(standard library only); invoked by experiment.py."""
from __future__ import annotations
import random

def chk_p0_provenance(rng: random.Random):
    """phase0.md Section 5: bit-exact record layouts, origin-record provenance,
    seed resolution and delivery-record algebra on toy parameters (E/F_1009)."""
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
    s_com = rng.randrange(1 << 256)
    HEX_LAYOUT = [(x, 256) for x in xs] + [(0, 112) for _ in range(6)] + [(s_com, 256), (0, 96)]
    assert sum(w for _, w in HEX_LAYOUT) == 1536 + 672 + 256 + 96 == 2560
    reps = [(rng.randrange(1 << 256), rng.randrange(1 << 256)) for _ in range(6)]
    DEL_LAYOUT = ([(x, 256) for x in xs] + [(v, 256) for ab in reps for v in ab]
                  + [(s_com, 256), (0, 256)])
    assert sum(w for _, w in DEL_LAYOUT) == 1536 + 3072 + 256 + 256 == 5120

    hx = pack([(rng.randrange(1 << 256), 256) for _ in range(6)] +
              [(0, 112) for _ in range(6)] + [(s_com, 256), (0, 96)])
    assert len(hx) == 320
    vals, rest = unpack(hx, [(0, 256)] * 6 + [(0, 112)] * 6 + [(0, 256), (0, 96)])
    assert rest == 0 and len(vals) == 14 and vals[12] == s_com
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
    # representations (a_j, b_j); delivery-record algebra on E/F_101.
    xcs, provs, s_e = hexads[0]
    del_fields = [(x, 256) for x in xcs]
    for j, org in enumerate(provs):
        a_c, b_c, s_c = seed_of[org[:2]]
        a_j = (a_c + org[2] * s_c) % r_s
        b_j = b_c
        Zj = t_add(t_mul(a_j, P_t), t_mul(b_j, Q_t))
        assert Zj is not None and Zj[0] == xcs[j]
        del_fields += [(a_j, 256), (b_j, 256)]
    del_fields += [(s_e, 256), (0, 256)]
    del_blob = pack(del_fields)
    assert len(del_blob) == 640
    vals, rest = unpack(del_blob, [(0, 256)] * 6 + [(0, 256)] * 12 + [(0, 256), (0, 256)])
    assert rest == 0 and vals[18] == s_e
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
    # (b) unknown origin: a record whose origin names a chain outside the archive
    #     cannot be resolved — the mapping is total only over stored chains.
    try:
        seed_of[(N_NODES, 0)]
        assert False
    except KeyError:
        pass

    return {"nodes": N_NODES, "chains": len(chains), "point_records": len(records),
            "stage_a_candidates": len(candidates), "pairs_exercised": len(pairs),
            "hexads_assembled": len(hexads), "points_resolved": 6,
            "record_bits": {"point": 384, "pair": 250, "hexad": 2560, "delivery": 5120}}
