"""Ledger v8 = v7 + the generation lifetime trace (forward/reverse passes,
where each array lives), corrected subtraction flag argument, and an explicit
fabric topology + queue budget."""
from fractions import Fraction
from functools import lru_cache
from math import ceil, exp, lgamma, log, log2

R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
ADD6 = 6 * 383
I_FP = 800 * 383
WORD = 8

# ---- point generation, one point, two passes over the same record
# forward pass reads x(S_k) only; the reverse pass re-reads x and y.
GEN_POINT_SCHEDULE = [
    ("F  load x(S_k): 6 limbs", 6),
    ("F  den = x(S_k) - x(G_t): modular subtraction", 18),
    ("F  store den_k to the prefix-product scratch", 6),
    ("F  load running product prod_{k-1}", 6),
    ("F  store prod_k", 6),
    ("R  load prod_{k-1}, den_k, inv_k; store inv_k", 24),
    ("R  load x(S_k), y(S_k): 12 limbs (second read, after inversion)", 12),
    ("R  num = y(S_k) - y(G_t): modular subtraction", 18),
    ("R  x3 = lambda^2 - x(S_k) - x(G_t): two modular subtractions", 36),
    ("R  y3 = lambda*(x(S_k) - x3) - y(S_k): two modular subtractions", 36),
    ("R  store x3, y3: 12 limbs", 12),
    ("   loop: index advance, bounds check, branch", 8),
]
GEN_POINT = sum(c for _, c in GEN_POINT_SCHEDULE)
GEN_BATCH_SCHEDULE = [
    ("batch setup: pointers, width, running-product initialisation", 24),
    ("load x(G_t), y(G_t): 12 limbs, once per batch, held in registers", 16),
    ("completion: publish batch results, release scratch", 16),
    ("batch loop control", 8),
    ("test G_t = O at the start of every batch (infinity flag compare, branch)", 2),
]
GEN_BATCH = sum(c for _, c in GEN_BATCH_SCHEDULE)
I_POINT = ADD6 + GEN_POINT
I_BATCH_INV = I_FP + GEN_BATCH

# ---- store
HOPS = 6
HOP_CTRL = 20
HDR = 4
CALLER_FRAME = 24
COMPLETION = 16
SHARD_ADDR = 6
SHARD_INSERT = 12
SLOTS = 32
SHARD_SCAN = SLOTS * 22
# 33-wise independent polynomial hash over F_p: h(x) = sum_{i<33} a_i x^i mod p,
# bucket = h mod 2^128.  33 Horner steps x 383 plus input and output reduction.
HASH_MULS = 33
I_HASH = HASH_MULS * 383 + 150
def frame(words):
    return HOP_CTRL + (HDR + words) * WORD
INS_ACCESS = (CALLER_FRAME + HOPS * frame(8) + SHARD_ADDR + SHARD_INSERT
              + HOPS * frame(2) + COMPLETION)
LOOK_ACCESS = (CALLER_FRAME + HOPS * frame(6) + SHARD_ADDR + 2 + SHARD_SCAN
               + HOPS * frame(17) + COMPLETION)
I_INS = I_HASH + INS_ACCESS
I_LOOKUP = I_HASH + LOOK_ACCESS

HB, HC, SHARD_BITS, RADIX = 1 << 128, 32, 96, 16   # capacity 32, 33-wise hash
BLK, SEQ = 1 << 32, 1 << 10
INIT = HB * 4
FIXED = (1 << 24) + 4 * 383 * ADD6
COVER = Fraction(390001, 1000000)
M = -(-COVER.numerator * R // COVER.denominator)
m = 1 << 127
h = -(-M // m)


@lru_cache(maxsize=None)
def gen(n, blk):
    """(additions, inversions) to produce n points {k*Q + c} for a fixed c.

    Each invocation charges its own exceptional recovery at its own batch width:
    at most two positions (S_k = +-G_t) in THIS invocation, two passes each, so
    4*w additions and 4 inversions per invocation.  The base case charges the
    same minimum for a single exceptional point.
    """
    if n <= SEQ:
        return n + 4, n + 4
    w = min(blk, max(SEQ, n // 2))
    blocks = -(-n // w)
    sa, si = gen(w, SEQ)
    ta, ti = gen(blocks, w)
    return n + sa + ta + 4 * w, blocks + si + ti + 4


baby_add, baby_inv = gen(m, BLK)
giant_add, giant_inv = gen(h, BLK)
baby_instr = baby_add * I_POINT + baby_inv * I_BATCH_INV + m * I_INS
giant_instr = giant_add * I_POINT + giant_inv * I_BATCH_INV + h * I_LOOKUP
total = baby_instr + INIT + giant_instr + FIXED
W = Fraction(total, 2000)
pre = Fraction(baby_instr + INIT, 2000)

# ---- memory: one lifetime trace, per-level tables and pipelined scratch
# Each level j has its own step Q_j (Q_0 = P, Q_{j+1} = w*Q_j) and therefore its
# own small table {k*Q_j : k<w}, 2^32 affine points at 96 B (x and y are both
# read on the reverse pass).  Four baby levels and four giant levels are live.
INDEX = HB * HC * 64 + HB * 8
LEVELS = 4
SMALL_TABLES = LEVELS * BLK * 96            # per-level {k*Q_j : k<w}, affine 96 B
SCRATCH = LEVELS * BLK * 96                 # den (48 B) + prod (48 B), per level
OUT_BUF = BLK * 96                          # giant batch output, largest frame set
FIFO = 6 * 2 * 96                           # one start per level in flight, affine
ROUTER = 6 * (1 << 96) * 16                 # 6 stages x 2^80 switches x 2^16 ports x 16 B
FRAME_BYTES = 192                           # largest admitted frame is 21 words = 168 B
QUEUES = 6 * (1 << 96) * 8 * FRAME_BYTES    # 6 stages x 2^96 ports x depth 8
MISC = (1 << 20) + SEQ * 96
mem = INDEX + SMALL_TABLES + SCRATCH + OUT_BUF + FIFO + ROUTER + QUEUES + MISC

lam = m / HB
def tail(k, lam):
    s, term, i = 0.0, exp(-lam + k * log(lam) - lgamma(k + 1)), k
    while term > 1e-320 and i < k + 500:
        s += term; i += 1; term *= lam / i
    return s
pfail = tail(HC + 1, lam) * HB
lg = log2(float(W))

print("GEN_POINT", GEN_POINT, "GEN_BATCH", GEN_BATCH)
print("I_POINT", I_POINT, "I_BATCH_INV", I_BATCH_INV, "I_INS", I_INS, "I_LOOKUP", I_LOOKUP)
for nm, v in (("index", INDEX), ("small tables x%d" % LEVELS, SMALL_TABLES),
              ("pipelined scratch x%d" % LEVELS, SCRATCH), ("out buffer", OUT_BUF),
              ("start FIFOs", FIFO), ("router ports", ROUTER),
              ("queues (%d B slots)" % FRAME_BYTES, QUEUES), ("misc", MISC)):
    print("  mem %-14s %d  2^%.3f" % (nm, v, log2(v)))
print()
print("total", total, "2^%.6f" % log2(total))
print("W =", W.numerator, "/", W.denominator)
print("log2W %.12f" % lg)
print("time_up", Fraction(ceil(lg * 1e6), 10 ** 6))
print("pre %.12f -> %s" % (log2(float(pre)), Fraction(ceil(log2(float(pre)) * 1e6), 10 ** 6)))
print("mem %d 2^%.12f -> %s" % (mem, log2(mem), Fraction(ceil(log2(mem) * 1e6), 10 ** 6)))
print("pfail 2^%.2f" % log2(pfail))
print("balance %.3f" % abs(log2(baby_instr) - log2(giant_instr)))
