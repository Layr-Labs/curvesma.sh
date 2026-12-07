"""Exact integer ledger for the 39%-coverage BSGS bound on plain BLS12-381 G1.

Recomputes every number quoted in proof.md, including a level-by-level
reconciliation of the batch-inversion hierarchy. Standard library only.

    python3 ledger.py

One reference operation is the protected 6M batched incomplete affine G1
addition (C = 2,000 instructions).  Every instruction is counted once and the
total divided by C.  A 6M addition is charged its full 2,298 pinned
instructions, above the 2,000-instruction reference price, so the group term is
conservative and no addition is double counted.  Declared logarithms are rounded
up, never down.  The index checks bucket capacity before every write, so the
build has no post-construction scan and no write ever leaves its bucket.
"""
from fractions import Fraction
from functools import lru_cache
from math import ceil, exp, lgamma, log, log2

# ------------------------------------------------------------- protected
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 2000                 # tracks/classical-group-work-v2.json: bls12-381-g1-ecdlp-plain
M_FP = 383               # pinned blst_fp_mul, tracks/docs/COST_MODEL.md
ADD6 = 6 * M_FP          # 2,298: 6M batched incomplete affine G1 addition
I_FP = 800 * M_FP        # 306,400: inversion by p-2, <=381 squarings + <=381 muls

# ------------------------------------------------------------- design
COVER_NUM, COVER_DEN = 390001, 1000000   # coverage 0.390001 > 0.39
m = 1 << 127             # baby entries
BLK = 1 << 32            # largest batch-inversion width
SEQ = 1 << 10            # sequential base table
HB = 1 << 128            # buckets (128-bit keyed index)
HC = 40                  # slots per bucket
I_HASH = 512             # two SipHash-1-3 calls, 256 instructions each
I_SLOT = 22              # 6 loads, 6 compares, 6 branches, 4 addressing
# insert: hash 512, counter load 1, capacity compare 1, branch 1, address 2,
# 8 word stores 8, counter store 1, loop and addressing 10 = 536, rounded to 544
I_INS = 544
I_LOOKUP = I_HASH + 2 + HC * I_SLOT      # hash, counter load, full 40-slot scan
INIT = HB * 4            # clear all 2^128 bucket counters before the build
FIXED = (1 << 24) + 4 * 383 * ADD6       # decode/encode reserve + 4 scalar mults

M = -(-COVER_NUM * R // COVER_DEN)       # ceil(0.390001 r)
h = -(-M // m)                           # ceil(M/m)


@lru_cache(maxsize=None)
def gen(n, blk):
    """Cost of producing n points {k*Q + c} for a fixed offset c.

    A batch of width w produces {t*w*Q + c + k*Q : k<w} from the small table
    {k*Q : k<w} and the block starts {t*w*Q + c}, so one batch costs one
    inversion plus the two recursive tables.  Returns (additions, inversions).
    The small table is rebuilt per level, which slightly over-counts.
    """
    if n <= SEQ:
        return n, n
    w = min(blk, max(SEQ, n // 2))
    blocks = -(-n // w)
    sa, si = gen(w, SEQ)
    ta, ti = gen(blocks, w)
    return n + sa + ta, blocks + si + ti


def level_table(n, blk):
    rows = []
    while n > SEQ:
        w = min(blk, max(SEQ, n // 2))
        blocks = -(-n // w)
        rows.append((n, w, blocks))
        n = blocks
        blk = w
    rows.append((n, 1, n))
    return rows


baby_add, baby_inv = gen(m, BLK)
giant_add, giant_inv = gen(h, BLK)
giant_add += 4 * BLK          # at most two exceptional blocks, two passes each
giant_inv += 4

baby_instr = baby_add * ADD6 + baby_inv * I_FP + m * I_INS
giant_instr = giant_add * ADD6 + giant_inv * I_FP + h * I_LOOKUP
total = baby_instr + INIT + giant_instr + FIXED

W = Fraction(total, C)
pre = Fraction(baby_instr + INIT, C)
mem = HB * HC * 64 + HB * 8 + BLK * 96 + (1 << 20) + SEQ * 48

# bucket-overflow bound: m balls into HB bins, Poisson(lambda), union bound
lam = m / HB
def _tail(k, lam):
    s, term, i = 0.0, exp(-lam + k * log(lam) - lgamma(k + 1)), k
    while term > 1e-320 and i < k + 500:
        s += term
        i += 1
        term *= lam / i
    return s
pfail = _tail(HC + 1, lam) * HB


def up6(x):
    return Fraction(ceil(x * 10 ** 6), 10 ** 6)


def report():
    lg = log2(float(W))
    print("m = %d = 2^127     h = %d = 2^%.9f" % (m, h, log2(h)))
    print("M = %d   M/r = %.9f   h*m - M = %d" % (M, float(Fraction(M, R)), h * m - M))
    print()
    print("reconciliation of the batch-inversion hierarchy")
    for name, n in (("baby", m), ("giant", h)):
        print("  %s chain" % name)
        for (nn, w, blocks) in level_table(n, BLK):
            print("    points 2^%-9.3f  width 2^%-6.2f  batches 2^%.3f  (one inversion each)"
                  % (log2(nn), log2(w), log2(blocks)))
    print("  baby: additions %d, inversions %d" % (baby_add, baby_inv))
    print("  giant: additions %d, inversions %d" % (giant_add, giant_inv))
    print()
    print("counter clear     = %d  (2^%.6f)" % (INIT, log2(INIT)))
    print("baby inserts      = %d  (2^%.6f)" % (m * I_INS, log2(m * I_INS)))
    print("giant lookups     = %d  (2^%.6f)" % (h * I_LOOKUP, log2(h * I_LOOKUP)))
    print("baby instructions = %d  (2^%.6f)" % (baby_instr, log2(baby_instr)))
    print("giant instructions= %d  (2^%.6f)" % (giant_instr, log2(giant_instr)))
    print("fixed             = %d" % FIXED)
    print("total instructions= %d  (2^%.6f)" % (total, log2(total)))
    print()
    print("W                 = %d/%d" % (W.numerator, W.denominator))
    print("log2 W            = %.12f" % lg)
    print("time_log2         = %s = %.6f (rounded up)" % (up6(lg), float(up6(lg))))
    print("preprocessing     = %.12f -> %s (rounded up)" % (log2(float(pre)), up6(log2(float(pre)))))
    print("peak memory       = %d bytes = 2^%.12f -> %s (rounded up)"
          % (mem, log2(mem), up6(log2(mem))))
    print("nonuniform advice = 0")
    print("bucket overflow   <= 2^%.3f" % log2(pfail))
    print("success           >= 0.390001*(1-2^%.2f) > 0.39" % log2(pfail))


if __name__ == "__main__":
    report()
