"""Ledger v6: per-operation instruction schedules, summed in code."""
from fractions import Fraction
from functools import lru_cache
from math import ceil, exp, lgamma, log, log2

R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
ADD6 = 6 * 383

# ---- generation schedule, one point inside a batch (forward + reverse pass)
GEN_POINT_SCHEDULE = [
    ("load x(S_k), y(S_k): 12 words", 12),
    ("den = x(S_k) - x(G_t): 6 SUBS + 6 SBC, 6 conditional add-back, 6 select", 18),
    ("store den_k to scratch", 6),
    ("load running product prod_{k-1}", 6),
    ("store prod_k", 6),
    ("reverse pass: load prod_{k-1}, den_k, inv_k; store inv_k", 24),
    ("num = y(S_k) - y(G_t): 6 SUBS + 6 SBC, add-back, select", 18),
    ("x3 = lambda^2 - x(S_k) - x(G_t): two 6-limb modular subtractions", 24),
    ("y3 = lambda*(x(S_k) - x3) - y(S_k): two 6-limb modular subtractions", 24),
    ("store x3, y3: 12 words", 12),
    ("loop: index advance, bounds check, branch", 8),
]
GEN_POINT = sum(c for _, c in GEN_POINT_SCHEDULE)
GEN_BATCH_SCHEDULE = [
    ("batch setup: pointers, width, running-product initialisation", 24),
    ("small-table base address and start-point load", 16),
    ("completion: publish batch results, release scratch", 16),
    ("loop control across batches", 8),
]
GEN_BATCH = sum(c for _, c in GEN_BATCH_SCHEDULE)
I_POINT = ADD6 + GEN_POINT
I_BATCH_INV = 800 * 383 + GEN_BATCH

# ---- store topology: radix-2^16 butterfly, 96-bit shard id = 6 levels
HOPS = 6
HOP_SCHEDULE = [
    ("read 2-word destination id", 2),
    ("extract this level's 16-bit field: shift, and", 2),
    ("port table: index*8 + base, load descriptor", 3),
    ("enqueue: store tail slot, increment tail", 4),
    ("decrement TTL", 1),
    ("credit accounting", 2),
    ("loop and control", 6),
]
PER_HOP = sum(c for _, c in HOP_SCHEDULE)
ROUTE = HOPS * PER_HOP

CALLER_FRAME = 24      # build header 4 words, opcode/len, return addr, NIC push
COMPLETION = 16        # read status, copy result words, release buffer
SHARD_INSERT = 12      # counter read, compare 40, 8-word store, counter write
SHARD_SCAN = 880       # 40 slots x 22
KEY_WORDS, REC_WORDS, ACK_WORDS = 6, 8, 2
WORD_MOVE = 8          # pack at source, unpack at destination, queue bookkeeping

I_HASH = 512           # two SipHash-1-3 calls, 256 each

INS_ACCESS = (CALLER_FRAME + ROUTE + REC_WORDS * WORD_MOVE + SHARD_INSERT
              + ROUTE + ACK_WORDS * WORD_MOVE + COMPLETION)
LOOK_ACCESS = (CALLER_FRAME + ROUTE + KEY_WORDS * WORD_MOVE + 2 + SHARD_SCAN
               + ROUTE + 2 * REC_WORDS * WORD_MOVE + COMPLETION)
I_INS = I_HASH + INS_ACCESS
I_LOOKUP = I_HASH + LOOK_ACCESS

HB, HC, SHARD_BITS = 1 << 128, 40, 96
BLK, SEQ = 1 << 32, 1 << 10
INIT = HB * 4
FIXED = (1 << 24) + 4 * 383 * ADD6
COVER = Fraction(390001, 1000000)
M = -(-COVER.numerator * R // COVER.denominator)
m = 1 << 127
h = -(-M // m)


@lru_cache(maxsize=None)
def gen(n, blk):
    if n <= SEQ:
        return n, n
    w = min(blk, max(SEQ, n // 2))
    blocks = -(-n // w)
    sa, si = gen(w, SEQ)
    ta, ti = gen(blocks, w)
    return n + sa + ta, blocks + si + ti


baby_add, baby_inv = gen(m, BLK)
giant_add, giant_inv = gen(h, BLK)
giant_add += 4 * BLK
giant_inv += 4
baby_instr = baby_add * I_POINT + baby_inv * I_BATCH_INV + m * I_INS
giant_instr = giant_add * I_POINT + giant_inv * I_BATCH_INV + h * I_LOOKUP
total = baby_instr + INIT + giant_instr + FIXED
W = Fraction(total, 2000)
pre = Fraction(baby_instr + INIT, 2000)
mem = HB * HC * 64 + HB * 8 + BLK * 96 + (1 << 20) + SEQ * 48 + (1 << SHARD_BITS) * 64

lam = m / HB
def tail(k, lam):
    s, term, i = 0.0, exp(-lam + k * log(lam) - lgamma(k + 1)), k
    while term > 1e-320 and i < k + 500:
        s += term; i += 1; term *= lam / i
    return s
pfail = tail(HC + 1, lam) * HB

def level_table(n, blk):
    rows = []
    while n > SEQ:
        w = min(blk, max(SEQ, n // 2))
        blocks = -(-n // w)
        rows.append((n, w, blocks))
        n, blk = blocks, w
    rows.append((n, 1, n))
    return rows


for name, sched, base in (("point", GEN_POINT_SCHEDULE, ADD6),
                          ("batch", GEN_BATCH_SCHEDULE, 800 * 383),
                          ("hop", HOP_SCHEDULE, 0)):
    print("%s (%d + schedule):" % (name, base))
    for t, c in sched:
        print("   %3d  %s" % (c, t))
    print("   total %d" % (base + sum(c for _, c in sched)))
print()
print("PER_HOP", PER_HOP, "ROUTE", ROUTE)
print("INS_ACCESS", INS_ACCESS, "I_INS", I_INS)
print("LOOK_ACCESS", LOOK_ACCESS, "I_LOOKUP", I_LOOKUP)
print("I_POINT", I_POINT, "I_BATCH_INV", I_BATCH_INV)
print()
print("level table (points, width, batches = inversions)")
for nm, n in (("baby", m), ("giant", h)):
    for (nn, w, b) in level_table(n, BLK):
        print("  %-5s points 2^%-9.3f width 2^%-6.2f batches 2^%.3f"
              % (nm, log2(nn), log2(w), log2(b)))
print()
lg = log2(float(W))
print("total", total, "2^%.6f" % log2(total))
print("W =", W.numerator, "/", W.denominator)
print("log2W %.12f" % lg)
print("time_up", Fraction(ceil(lg * 1e6), 10 ** 6))
print("pre %.12f -> %s" % (log2(float(pre)), Fraction(ceil(log2(float(pre)) * 1e6), 10 ** 6)))
print("mem %.12f -> %s  (%d bytes)" % (log2(mem), Fraction(ceil(log2(mem) * 1e6), 10 ** 6), mem))
print("pfail 2^%.2f" % log2(pfail))
print("baby 2^%.6f giant 2^%.6f" % (log2(baby_instr), log2(giant_instr)))
