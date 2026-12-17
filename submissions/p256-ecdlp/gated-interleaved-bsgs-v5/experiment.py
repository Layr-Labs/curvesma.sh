"""Supporting experiment for Zero-Heuristic Interleaved Dual-Table Dual-Pair BSGS (v5)
on NIST P-256 (secp256r1).

Runs under isolated `python3 -I` (and inside the hosted Docker verifier where
submission files live in `/snapshot/files`) using only the Python standard library.
Reads JSON parameters from stdin and writes structured verification JSON to stdout.

Scope:
1. Full-width NIST P-256 lazy [0, 2^256-1] Montgomery arithmetic, exact 255-sqr/13-mul
   addition-chain F_p inversion (matching p256_fp_inv), canonical affine point addition
   and doubling (matching p256_affine_add and p256_affine_dbl), and dual-pair batch
   inversion.
2. Exact 5-chunk (52, 51, 51, 51, 51) simple tabulation bijection, exhaustive 3-wise
   independence check on toy simple tabulation, and full 128-bit disjoint bit partition
   into 7 butterfly stages (11+11+11+11+10+10+7 = 71 bits, zero h0/h1 straddling) +
   57-bit bucket index.
3. End-to-end switch-free multi-stage point-to-point butterfly packet delivery,
   binary spanning-tree tabulation table broadcast, and binary-tree stop-barrier /
   256-bit scalar extraction simulation on a 64-node (4x4x4) 3-stage butterfly.
4. Small-curve exact 2D dual-pair covering bijection and interleaved dual-table BSGS
   recovery (including Q=O, dx==0, random shift, both-sign verification, wave early
   stopping, and deterministic L_MAX chain-cap semantics).
5. Exact pure-Fraction ledger reproduction directly parsed from p256_arith.s and
   p256_kernels.s.

Small-scale tests are supporting evidence at their actual scope, not a
production-size execution.
"""

import importlib.util
import json
import random
import sys
from pathlib import Path

# Resolve submission directory cleanly both in hosted Docker (/snapshot/files)
# and locally under isolated `python3 -I` from any working directory.
BASE_DIR = Path("/snapshot/files")
if not BASE_DIR.is_dir() or not (BASE_DIR / "ledger.py").is_file():
    BASE_DIR = Path(__file__).resolve().parent

_ledger_spec = importlib.util.spec_from_file_location("p256_v5_ledger", BASE_DIR / "ledger.py")
assert _ledger_spec is not None and _ledger_spec.loader is not None
ledger = importlib.util.module_from_spec(_ledger_spec)
_ledger_spec.loader.exec_module(ledger)

# Exact NIST P-256 (secp256r1) SEC 2 v2.0 Section 2.4.2 parameters
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
A = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFC
B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
G = (
    0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
    0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5,
)
R_MONT = 1 << 256
R_MONT_INV = pow(R_MONT, -1, P)
R3_MONT = pow(R_MONT, 3, P)
MASK256 = (1 << 256) - 1
MASK64 = (1 << 64) - 1
C_256_MINUS_P = R_MONT - P


def ec_add(pt1, pt2, p=P, a=A):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(pt, k, p=P, a=A):
    res = None
    cur = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, p, a)
        cur = ec_add(cur, cur, p, a)
        k >>= 1
    return res


def p256_mont_mul_lazy_ref(a: int, b: int) -> int:
    """Exact lazy [0, 2^256-1] 4-round Montgomery multiplication matching p256_arith.s."""
    assert 0 <= a <= MASK256 and 0 <= b <= MASK256
    t = a * b
    for _ in range(4):
        m = t & MASK64
        t = (t + m * P) >> 64
    if t >= R_MONT:
        t -= P
    assert 0 <= t <= MASK256
    return t


def p256_mont_sqr_n_ref(a: int, n: int) -> int:
    x = a
    for _ in range(n):
        x = p256_mont_mul_lazy_ref(x, x)
    return x


def p256_fp_inv_ref(a_mont: int) -> int:
    """Exact 255-squaring, 13-multiplication addition chain matching p256_fp_inv in p256_arith.s.
    Given a_mont = x * R mod p (lazy), returns x^{-1} * R mod p (canonical).
    """
    f2 = p256_mont_mul_lazy_ref(p256_mont_sqr_n_ref(a_mont, 1), a_mont)
    f4 = p256_mont_mul_lazy_ref(p256_mont_sqr_n_ref(f2, 2), f2)
    f8 = p256_mont_mul_lazy_ref(p256_mont_sqr_n_ref(f4, 4), f4)
    f16 = p256_mont_mul_lazy_ref(p256_mont_sqr_n_ref(f8, 8), f8)
    f32 = p256_mont_mul_lazy_ref(p256_mont_sqr_n_ref(f16, 16), f16)
    t = p256_mont_sqr_n_ref(f32, 32)
    t = p256_mont_mul_lazy_ref(t, a_mont)
    t = p256_mont_sqr_n_ref(t, 128)
    t = p256_mont_mul_lazy_ref(t, f32)
    t = p256_mont_sqr_n_ref(t, 32)
    t = p256_mont_mul_lazy_ref(t, f32)
    t = p256_mont_sqr_n_ref(t, 16)
    t = p256_mont_mul_lazy_ref(t, f16)
    t = p256_mont_sqr_n_ref(t, 8)
    t = p256_mont_mul_lazy_ref(t, f8)
    t = p256_mont_sqr_n_ref(t, 4)
    t = p256_mont_mul_lazy_ref(t, f4)
    t = p256_mont_sqr_n_ref(t, 2)
    t = p256_mont_mul_lazy_ref(t, f2)
    t = p256_mont_sqr_n_ref(t, 2)
    t = p256_mont_mul_lazy_ref(t, a_mont)
    return t % P


def p256_lazy_add1_ref(a: int, b: int) -> int:
    """Single-pass lazy (a + b) mod p in [0, 2^256-1] for canonical a, b in [0, p-1]."""
    assert 0 <= a < P and 0 <= b < P
    s = a + b
    if s >= R_MONT:
        s = (s - R_MONT) + C_256_MINUS_P
    assert 0 <= s <= MASK256
    return s


def p256_lazy_canon_sub_ref(a: int, b: int) -> int:
    """Canonical (a - b) mod p in [0, p-1] for lazy a in [0, 2^256-1], canonical b in [0, p-1]."""
    assert 0 <= a <= MASK256 and 0 <= b < P
    d = a - b
    if d < 0:
        d += P
    if d >= P:
        d -= P
    assert 0 <= d < P
    return d


def p256_affine_add_mont_ref(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
    """Exact Montgomery affine addition matching p256_affine_add in p256_arith.s."""
    dx = (p2[0] - p1[0]) % P
    dy = (p2[1] - p1[1]) % P
    inv_dx = p256_fp_inv_ref(dx)
    lam = p256_mont_mul_lazy_ref(dy, inv_dx)
    lam2 = p256_mont_mul_lazy_ref(lam, lam)
    sx = (p1[0] + p2[0]) % P
    x3 = p256_lazy_canon_sub_ref(lam2, sx)
    t = (p1[0] - x3) % P
    y3 = p256_lazy_canon_sub_ref(p256_mont_mul_lazy_ref(lam, t), p1[1])
    return (x3, y3)


def p256_affine_dbl_mont_ref(p1: tuple[int, int]) -> tuple[int, int]:
    """Exact Montgomery affine doubling matching p256_affine_dbl in p256_arith.s."""
    x2 = p256_mont_mul_lazy_ref(p1[0], p1[0])
    t3 = (3 * x2 - 3 * (R_MONT % P)) % P
    y2 = (2 * p1[1]) % P
    inv_y2 = p256_fp_inv_ref(y2)
    lam = p256_mont_mul_lazy_ref(t3, inv_y2)
    lam2 = p256_mont_mul_lazy_ref(lam, lam)
    sx = (2 * p1[0]) % P
    x3 = p256_lazy_canon_sub_ref(lam2, sx)
    t = (p1[0] - x3) % P
    y3 = p256_lazy_canon_sub_ref(p256_mont_mul_lazy_ref(lam, t), p1[1])
    return (x3, y3)


def chunks5_ref(x: int) -> tuple[int, int, int, int, int]:
    """Exact 5-chunk (52, 51, 51, 51, 51) slicing matching P256_HASH_TAB5_INL."""
    w0 = x & MASK64
    w1 = (x >> 64) & MASK64
    w2 = (x >> 128) & MASK64
    w3 = (x >> 192) & MASK64
    c0 = w0 & ((1 << 52) - 1)
    c1 = (((w1 << 64) | w0) >> 52) & ((1 << 51) - 1)
    c2 = (((w2 << 64) | w1) >> 39) & ((1 << 51) - 1)
    c3 = (((w3 << 64) | w2) >> 26) & ((1 << 51) - 1)
    c4 = w3 >> 13
    return (c0, c1, c2, c3, c4)


def verify_p256_lazy_arithmetic(rng: random.Random, n_cases: int) -> dict:
    assert (G[1] * G[1] - (G[0] ** 3 + A * G[0] + B)) % P == 0
    assert ec_mul(G, R) is None
    assert ec_mul(G, R - 1) == (G[0], (-G[1]) % P)

    edge_lazy = [
        0, 1, 2, P - 2, P - 1, P, P + 1, MASK256 - 1, MASK256,
        (1 << 64) - 1, (1 << 128) - 1, (1 << 192) - 1,
    ]
    edge_canon = [0, 1, 2, P - 2, P - 1, (1 << 64) - 1, (1 << 128) - 1, (1 << 192) - 1]

    mont_checked = 0
    for a in edge_lazy:
        for b in edge_lazy:
            got = p256_mont_mul_lazy_ref(a, b)
            assert got % P == (a * b * R_MONT_INV) % P
            mont_checked += 1
    for a in edge_canon:
        for b in edge_canon:
            got_add = p256_lazy_add1_ref(a, b)
            assert got_add % P == (a + b) % P
    for a in edge_lazy:
        for b in edge_canon:
            got_sub = p256_lazy_canon_sub_ref(a, b)
            assert got_sub == (a - b) % P

    for _ in range(n_cases):
        a = rng.randrange(R_MONT)
        b = rng.randrange(R_MONT)
        assert p256_mont_mul_lazy_ref(a, b) % P == (a * b * R_MONT_INV) % P
        assert p256_mont_mul_lazy_ref(a, a) % P == (a * a * R_MONT_INV) % P
        ac = rng.randrange(P)
        bc = rng.randrange(P)
        assert p256_lazy_add1_ref(ac, bc) % P == (ac + bc) % P
        assert p256_lazy_canon_sub_ref(a, bc) == (a - bc) % P
        mont_checked += 2

    # Verify 255-sqr / 13-mul F_p inversion and canonical Montgomery affine add/dbl
    inv_checked = 0
    for x_val in [1, 2, 3, P - 1, P - 2] + [rng.randrange(1, P) for _ in range(16)]:
        a_mont = (x_val * R_MONT) % P
        inv_mont = p256_fp_inv_ref(a_mont)
        assert inv_mont == (pow(x_val, -1, P) * R_MONT) % P
        inv_checked += 1

    affine_checked = 0
    for _ in range(16):
        p1 = ec_mul(G, rng.randrange(1, R))
        p2 = ec_mul(G, rng.randrange(1, R))
        assert p1[0] != p2[0]
        p1m = ((p1[0] * R_MONT) % P, (p1[1] * R_MONT) % P)
        p2m = ((p2[0] * R_MONT) % P, (p2[1] * R_MONT) % P)
        s_m = p256_affine_add_mont_ref(p1m, p2m)
        s_ref = ec_add(p1, p2)
        assert ((s_m[0] * R_MONT_INV) % P, (s_m[1] * R_MONT_INV) % P) == s_ref
        d_m = p256_affine_dbl_mont_ref(p1m)
        d_ref = ec_add(p1, p1)
        assert ((d_m[0] * R_MONT_INV) % P, (d_m[1] * R_MONT_INV) % P) == d_ref
        affine_checked += 1

    # Full-width P-256 lazy Montgomery batch inversion + dual-pair x-coordinate chain
    n_batch = 32
    x_pt = ec_mul(G, rng.randrange(1, R))
    y_pts = [ec_mul(G, rng.randrange(1, R)) for _ in range(n_batch)]
    x_mont = ((x_pt[0] * R_MONT) % P, (x_pt[1] * R_MONT) % P)
    y_mont = [((py[0] * R_MONT) % P, (py[1] * R_MONT) % P) for py in y_pts]

    dxs = []
    prods = [R_MONT % P]
    for j in range(n_batch):
        dx = (y_mont[j][0] - x_mont[0]) % P
        assert dx != 0
        dxs.append(dx)
        prods.append(p256_mont_mul_lazy_ref(prods[-1], dx))

    inv_acc = p256_fp_inv_ref(prods[n_batch])
    dual_checked = 0
    for j in range(n_batch - 1, -1, -1):
        dinv = p256_mont_mul_lazy_ref(inv_acc, prods[j])
        inv_acc = p256_mont_mul_lazy_ref(inv_acc, dxs[j])
        sx = (x_mont[0] + y_mont[j][0]) % P
        a_val = (y_mont[j][1] - x_mont[1]) % P
        b_val = p256_lazy_add1_ref(y_mont[j][1], x_mont[1])
        sp = p256_mont_mul_lazy_ref(a_val, dinv)
        sm = p256_mont_mul_lazy_ref(b_val, dinv)
        xp_mont = p256_lazy_canon_sub_ref(p256_mont_mul_lazy_ref(sp, sp), sx)
        xm_mont = p256_lazy_canon_sub_ref(p256_mont_mul_lazy_ref(sm, sm), sx)
        xp = (xp_mont * R_MONT_INV) % P
        xm = (xm_mont * R_MONT_INV) % P
        ref_p = ec_add(x_pt, y_pts[j])
        ref_m = ec_add(x_pt, (y_pts[j][0], (-y_pts[j][1]) % P))
        assert xp == ref_p[0] and xm == ref_m[0]
        dual_checked += 1
    assert inv_acc % P == R_MONT % P

    return {
        "p256_generator_verified": True,
        "lazy_montgomery_cases_passed": mont_checked,
        "fp_inv_chain_cases_passed": inv_checked,
        "affine_add_dbl_cases_passed": affine_checked,
        "dual_pair_batch_cases_passed": dual_checked,
    }


def verify_tab5_and_butterfly_bits(rng: random.Random, n_cases: int) -> dict:
    # 1. Verify 5-chunk (52, 51, 51, 51, 51) bijection on edge + random 256-bit keys
    edge_xs = [
        0, 1, P - 1, MASK256,
        (1 << 52) - 1, 1 << 52,
        (1 << 103) - 1, 1 << 103,
        (1 << 154) - 1, 1 << 154,
        (1 << 205) - 1, 1 << 205,
    ]
    bijection_checked = 0
    for x in edge_xs + [rng.randrange(R_MONT) for _ in range(n_cases)]:
        c0, c1, c2, c3, c4 = chunks5_ref(x)
        assert 0 <= c0 < (1 << 52)
        assert all(0 <= c < (1 << 51) for c in (c1, c2, c3, c4))
        reconstructed = c0 | (c1 << 52) | (c2 << 103) | (c3 << 154) | (c4 << 205)
        assert reconstructed == x
        bijection_checked += 1

    # 2. Verify full 128-bit disjoint 7-stage butterfly + 57b bucket partition (zero h0/h1 straddling)
    #    Stage 0..5: h0 bits [0..10], [11..21], [22..32], [33..43], [44..53], [54..63] (64b total)
    #    Stage 6:    h1 bits [0..6] (7b)
    #    Bucket:     h1 bits [7..63] (57b)
    stage_specs = [
        (0, 0, 0x7FF),   # Stage 0: 11b
        (0, 11, 0x7FF),  # Stage 1: 11b
        (0, 22, 0x7FF),  # Stage 2: 11b
        (0, 33, 0x7FF),  # Stage 3: 11b
        (0, 44, 0x3FF),  # Stage 4: 10b
        (0, 54, 0x3FF),  # Stage 5: 10b
        (1, 0, 0x7F),    # Stage 6: 7b
    ]
    for _ in range(n_cases):
        h0 = rng.getrandbits(64)
        h1 = rng.getrandbits(64)
        words = (h0, h1)
        digits = [(words[w] >> sh) & m for (w, sh, m) in stage_specs]
        bkt = h1 >> 7
        assert 0 <= bkt < (1 << 57)
        node_id = 0
        bit_pos = 0
        for d, bw in zip(digits, ledger.STAGE_BITS):
            assert 0 <= d < (1 << bw)
            node_id |= d << bit_pos
            bit_pos += bw
        assert bit_pos == 71
        h128 = h0 | (h1 << 64)
        assert h128 == (node_id | (bkt << 71))

    # 3. Exhaustive exact 3-wise independence check on toy 2-chunk 2-bit simple tabulation
    triples = [(0, 1, 2), (0, 1, 4), (0, 5, 10)]
    for x1, x2, x3 in triples:
        a1, b1 = x1 >> 2, x1 & 3
        a2, b2 = x2 >> 2, x2 & 3
        a3, b3 = x3 >> 2, x3 & 3
        counts = [0] * 64
        for t0 in range(256):
            u1 = (t0 >> (2 * a1)) & 3
            u2 = (t0 >> (2 * a2)) & 3
            u3 = (t0 >> (2 * a3)) & 3
            for t1 in range(256):
                y1 = u1 ^ ((t1 >> (2 * b1)) & 3)
                y2 = u2 ^ ((t1 >> (2 * b2)) & 3)
                y3 = u3 ^ ((t1 >> (2 * b3)) & 3)
                counts[(y1 << 4) | (y2 << 2) | y3] += 1
        assert all(c == 1024 for c in counts)

    return {
        "tab5_bijection_cases_passed": bijection_checked,
        "butterfly_7stage_128bit_disjoint_ok": True,
        "toy_simple_tabulation_exact_3wise_independence": True,
    }


def simulate_butterfly_and_spanning_tree(rng: random.Random) -> dict:
    """Simulate switch-free 3-stage radix-(4,4,4) butterfly packet routing (N = 64 nodes),
    6-level binary spanning-tree tabulation broadcast (using hypercube sub-links), and
    6-level binary-tree stop-barrier & 256-bit scalar extraction to Node 0.
    """
    radices = (4, 4, 4)
    bits = (2, 2, 2)
    n_nodes = 64
    node_bits = 6

    # 1. 6-level binary spanning-tree broadcast of a 32-entry 128-bit tabulation table
    #    Node u in round k (k = 0..node_bits-1) with u < 2^k sends to peer u ^ (1 << k).
    #    Note: flipping bit k changes only ONE butterfly stage digit, so every tree edge
    #    is an existing dedicated point-to-point butterfly link!
    src_table = [rng.getrandbits(128) for _ in range(32)]
    node_tables: list[list[int] | None] = [None] * n_nodes
    node_tables[0] = list(src_table)
    tree_edges_used = 0
    for k in range(node_bits):
        for u in range(1 << k):
            v = u ^ (1 << k)
            assert node_tables[u] is not None and node_tables[v] is None
            # Verify edge (u, v) is a single-stage butterfly link (differs in exactly 1 stage digit)
            diff_stages = 0
            pos = 0
            for bw in bits:
                mask = (1 << bw) - 1
                if ((u >> pos) & mask) != ((v >> pos) & mask):
                    diff_stages += 1
                pos += bw
            assert diff_stages == 1
            node_tables[v] = list(node_tables[u])
            tree_edges_used += 1
    assert tree_edges_used == n_nodes - 1
    assert all(tbl == src_table for tbl in node_tables)

    # 2. Switch-free 3-stage butterfly packet routing: 16 random packets per node = 1024 pkts
    n_pkts_per_node = 16
    # Each packet is (pkt_id, dst_node)
    stage_in: list[list[tuple[int, int]]] = [[] for _ in range(n_nodes)]
    pkt_id = 0
    for u in range(n_nodes):
        for _ in range(n_pkts_per_node):
            stage_in[u].append((pkt_id, rng.randrange(n_nodes)))
            pkt_id += 1

    bit_pos = 0
    for bw, rad in zip(bits, radices):
        mask = (1 << bw) - 1
        stage_out: list[list[tuple[int, int]]] = [[] for _ in range(n_nodes)]
        for u in range(n_nodes):
            # Scatter into `rad` TX buffers by stage digit, then flush across dedicated links
            tx_bufs: list[list[tuple[int, int]]] = [[] for _ in range(rad)]
            for pkt in stage_in[u]:
                d = (pkt[1] >> bit_pos) & mask
                tx_bufs[d].append(pkt)
            for d in range(rad):
                # Dedicated point-to-point peer replaces stage digit with d
                peer = (u & ~(mask << bit_pos)) | (d << bit_pos)
                stage_out[peer].extend(tx_bufs[d])
        stage_in = stage_out
        bit_pos += bw

    delivered = 0
    for u in range(n_nodes):
        for _, dst in stage_in[u]:
            assert dst == u
            delivered += 1
    assert delivered == n_nodes * n_pkts_per_node

    # 3. 6-level binary-tree stop barrier & 256-bit scalar extraction to Node 0
    winner_node = rng.randrange(1, n_nodes)
    winning_scalar = rng.randrange(1, R)
    states = [(1, winning_scalar) if u == winner_node else (0, 0) for u in range(n_nodes)]
    for k in range(node_bits - 1, -1, -1):
        for u in range(1 << k):
            v = u ^ (1 << k)
            # Branchless merge matching p256_tree_reduce_step
            if states[u][0] == 0:
                states[u] = states[v]
    assert states[0] == (1, winning_scalar)

    return {
        "butterfly_nodes_simulated": n_nodes,
        "packets_delivered_exact": delivered,
        "spanning_tree_edges_verified": tree_edges_used,
        "tabulation_broadcast_exact": True,
        "tree_scalar_extraction_exact": True,
    }


def run_small_interleaved_bsgs(rng: random.Random, trials: int) -> dict:
    """Verify exact 2D dual-pair covering bijection, symmetric Interleaved Dual-Table
    Dual-Pair BSGS recovery, and deterministic L_MAX chain-cap semantics on small
    prime-order elliptic curves over F_p (y^2 = x^3 - 3x + b).
    """
    def find_prime_curve(p_cand: int):
        a_c = (-3) % p_cand
        for b_c in range(1, 50):
            if (4 * a_c * a_c * a_c + 27 * b_c * b_c) % p_cand == 0:
                continue
            pts = [None]
            for x in range(p_cand):
                rhs = (x * x * x + a_c * x + b_c) % p_cand
                if rhs == 0:
                    pts.append((x, 0))
                elif pow(rhs, (p_cand - 1) // 2, p_cand) == 1:
                    y = pow(rhs, (p_cand + 1) // 4, p_cand)
                    pts.append((x, y))
                    pts.append((x, (p_cand - y) % p_cand))
            r_c = len(pts)
            if r_c > 100 and all(r_c % d != 0 for d in range(2, int(r_c ** 0.5) + 1)):
                return p_cand, a_c, b_c, r_c, pts[1]
        raise RuntimeError("No prime curve found")

    results = []
    for p_cand, wy in ((263, 2), (1019, 4)):
        pc, ac, bc, rc, gen = find_prime_curve(p_cand)
        assert ec_mul(gen, rc, pc, ac) is None
        wx = 2
        while (2 * wx * wy) * (4 * wx * wy + 1) < rc:
            wx += 2
        m_val = 2 * wx * wy
        s_stride = 2 * m_val + 1
        w_waves = wx // 2
        assert m_val * s_stride >= rc and m_val < rc // 2

        y_pts_b = [ec_mul(gen, 2 * j + 1, pc, ac) for j in range(wy)]
        y_pts_g = [ec_mul(gen, (2 * j + 1) * s_stride, pc, ac) for j in range(wy)]
        baby_scalars = set()
        for w in range(w_waves):
            for b_par in (0, 1):
                row_s = 4 * w * wy + 2 * wy + b_par
                x_row = ec_mul(gen, row_s, pc, ac)
                for j in range(wy):
                    assert x_row[0] != y_pts_b[j][0]
                    baby_scalars.add(row_s + (2 * j + 1))
                    baby_scalars.add(row_s - (2 * j + 1))
        assert baby_scalars == set(range(1, m_val + 1))

        test_xs = [0, 1, rc - 1] + [rng.randrange(rc) for _ in range(trials)]
        recovered_ok = 0
        dx_zero_hits = 0
        total_waves = 0
        max_chain_seen = 0
        l_max = ledger.L_MAX

        for x_secret in test_xs:
            q_pt = ec_mul(gen, x_secret, pc, ac)
            if q_pt is None:
                assert x_secret == 0
                recovered_ok += 1
                continue
            s_shift = rng.randrange(rc)
            q_prime = ec_add(q_pt, ec_mul(gen, s_shift, pc, ac), pc, ac)
            tab0: dict[int, list[int]] = {}
            tab1: dict[int, list[int]] = {}
            found = None

            for w in range(w_waves):
                total_waves += 1
                for b_par in (0, 1):
                    row_u = 4 * w * wy + 2 * wy + b_par
                    x_row_b = ec_mul(gen, row_u, pc, ac)
                    for j in range(wy):
                        y_pt = y_pts_b[j]
                        for sign, u_idx in ((1, row_u + (2 * j + 1)), (-1, row_u - (2 * j + 1))):
                            yp = y_pt if sign == 1 else (y_pt[0], (-y_pt[1]) % pc)
                            pt = ec_add(x_row_b, yp, pc, ac)
                            tab0.setdefault(pt[0], []).append(u_idx)
                            if pt[0] in tab1:
                                chain = tab1[pt[0]]
                                steps = 0
                                for v_idx in chain:
                                    steps += 1
                                    if steps > l_max:
                                        break
                                    for u_s in (u_idx, -u_idx):
                                        cand = (u_s - v_idx * s_stride - s_shift) % rc
                                        if ec_mul(gen, cand, pc, ac) == q_pt:
                                            found = cand
                                            break
                                    if found is not None:
                                        break
                                max_chain_seen = max(max_chain_seen, steps)
                            if found is not None:
                                break
                        if found is not None:
                            break
                    if found is not None:
                        break
                if found is not None:
                    break

                for b_par in (0, 1):
                    row_v = 4 * w * wy + 2 * wy + b_par
                    x_row_g = ec_add(q_prime, ec_mul(gen, (row_v * s_stride) % rc, pc, ac), pc, ac)
                    for j in range(wy):
                        y_pt = y_pts_g[j]
                        v_plus = row_v + (2 * j + 1)
                        v_minus = row_v - (2 * j + 1)
                        if x_row_g is None:
                            cand = (-row_v * s_stride - s_shift) % rc
                            if ec_mul(gen, cand, pc, ac) == q_pt:
                                found = cand
                                dx_zero_hits += 1
                                break
                            continue
                        if x_row_g[0] == y_pt[0]:
                            for v_cand in (v_plus, v_minus):
                                cand = (-v_cand * s_stride - s_shift) % rc
                                if ec_mul(gen, cand, pc, ac) == q_pt:
                                    found = cand
                                    dx_zero_hits += 1
                                    break
                            if found is not None:
                                break
                            continue
                        for sign, v_idx in ((1, v_plus), (-1, v_minus)):
                            yp = y_pt if sign == 1 else (y_pt[0], (-y_pt[1]) % pc)
                            pt = ec_add(x_row_g, yp, pc, ac)
                            if pt is None:
                                cand = (-v_idx * s_stride - s_shift) % rc
                                if ec_mul(gen, cand, pc, ac) == q_pt:
                                    found = cand
                                    dx_zero_hits += 1
                                    break
                                continue
                            tab1.setdefault(pt[0], []).append(v_idx)
                            if pt[0] in tab0:
                                chain = tab0[pt[0]]
                                steps = 0
                                for u_idx in chain:
                                    steps += 1
                                    if steps > l_max:
                                        break
                                    for u_s in (u_idx, -u_idx):
                                        cand = (u_s - v_idx * s_stride - s_shift) % rc
                                        if ec_mul(gen, cand, pc, ac) == q_pt:
                                            found = cand
                                            break
                                    if found is not None:
                                        break
                                max_chain_seen = max(max_chain_seen, steps)
                            if found is not None:
                                break
                        if found is not None:
                            break
                    if found is not None:
                        break
                if found is not None:
                    break
            assert found == x_secret, f"Failed recovery for x={x_secret} on r={rc}"
            recovered_ok += 1

        results.append({
            "p": pc,
            "r": rc,
            "W_Y": wy,
            "M_baby": m_val,
            "G_giant": m_val,
            "W_waves": w_waves,
            "baby_bijection_exact": True,
            "trials_tested": len(test_xs),
            "recovered_exact": recovered_ok,
            "dx_zero_hits": dx_zero_hits,
            "max_chain_steps_seen": max_chain_seen,
            "mean_wave_fraction": round(total_waves / (len(test_xs) * w_waves), 4),
        })

    return {"small_curve_interleaved_bsgs": results}


def main() -> None:
    raw = sys.stdin.read().strip()
    req = json.loads(raw) if raw else {"seed": 20261217, "arith_cases": 128, "small_trials": 32}
    seed = int(req["seed"])
    arith_cases = int(req["arith_cases"])
    small_trials = int(req["small_trials"])
    rng = random.Random(seed)

    arith_res = verify_p256_lazy_arithmetic(rng, arith_cases)
    hash_res = verify_tab5_and_butterfly_bits(rng, arith_cases)
    net_res = simulate_butterfly_and_spanning_tree(rng)
    bsgs_res = run_small_interleaved_bsgs(rng, small_trials)
    ledger_res = ledger.compute_ledger(BASE_DIR)

    assert ledger_res["all_sp_64b_aligned"] is True
    assert ledger_res["params"]["coverage_holds"] is True
    assert ledger_res["params"]["M_BABY"] == 2 * (1 << 71) * 4096 * 94906266 * 131072
    assert ledger_res["params"]["S_STRIDE"] == 2 * ledger_res["params"]["M_BABY"] + 1
    assert ledger_res["params"]["N_NODES"] == (1 << 71)
    assert ledger_res["params"]["B_BUCKETS"] == (1 << 57)
    assert ledger_res["params"]["W_Y"] == 131072
    assert ledger_res["params"]["W_WAVES"] == 4096
    assert ledger_res["params"]["L_MAX"] == 8192
    assert ledger_res["memory"]["ram_node_lt_2_64"] is True
    assert ledger_res["probabilities"]["p_succ"] >= 0.39001

    out = {
        "seed": seed,
        "all_checks_pass": True,
        "p256_lazy_arithmetic": arith_res,
        "tab5_and_butterfly_bits": hash_res,
        "butterfly_and_spanning_tree_sim": net_res,
        "small_curve_verification": bsgs_res,
        "ledger_summary": {
            "kernel_insns": ledger_res["kernel_insns"],
            "loop_insns": ledger_res["loop_insns"],
            "arith_call_tree_dyn": ledger_res["arith_call_tree_dyn"],
            "scalar_mul_wc_insns": ledger_res["scalar_mul_wc_insns"],
            "sp_ops_checked": ledger_res["sp_ops_checked"],
            "all_sp_64b_aligned": ledger_res["all_sp_64b_aligned"],
            "per_pt_insns": ledger_res["per_pt_insns"],
            "probabilities": ledger_res["probabilities"],
            "memory": ledger_res["memory"],
            "score": ledger_res["score"],
        },
        "scope": (
            "Full-width P-256 lazy Montgomery, 255-sqr/13-mul F_p inversion, canonical "
            "affine add/dbl, and dual-pair batch-inversion checks; exact 3-wise "
            "independent 5-chunk (52/51/51/51/51) simple tabulation and 128-bit "
            "disjoint 7-stage butterfly + 57b bucket bit partition; switch-free "
            "butterfly packet delivery, spanning-tree tabulation broadcast, and "
            "tree scalar extraction simulation on 64 nodes; exact small-curve 2D "
            "dual-pair interleaved BSGS recovery with L_MAX chain-cap semantics; "
            "and exact pure-Fraction ledger verification from p256_arith.s and "
            "p256_kernels.s. Small-scale tests do not constitute a production-scale "
            "attack execution."
        ),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
