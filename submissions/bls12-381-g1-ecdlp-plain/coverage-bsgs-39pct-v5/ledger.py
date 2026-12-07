"""Exact instruction ledger for the 39%-coverage BSGS bound on plain BLS12-381 G1.

Recomputes every number quoted in proof.md from an explicit execution model:

  * one point-generation cost, itemised per point and per batch, applied to the
    level-by-level batch-inversion hierarchy;
  * one complete insert cost and one complete worst-case lookup cost, hop by
    hop, through a specified distributed store with a 128-bit bucket index.

Standard library only.

    python3 ledger.py

The score is total instructions divided once by the protected C = 2,000.  A 6M
addition is charged its full 2,298 pinned instructions, above C, so the kernel
term is conservative and nothing is double counted.  Declared logarithms round
up, never down.
"""
from fractions import Fraction
from functools import lru_cache
from math import ceil, exp, lgamma, log, log2

# ------------------------------------------------------------- protected
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 2000                 # tracks/classical-group-work-v2.json: bls12-381-g1-ecdlp-plain
M_FP = 383               # pinned blst_fp_mul, tracks/docs/COST_MODEL.md
ADD6 = 6 * M_FP          # 2,298: 6M batched incomplete affine G1 addition

# ------------------------------------------------------------- design
COVER_NUM, COVER_DEN = 390001, 1000000   # coverage 0.390001 > 0.39
m = 1 << 127             # baby entries
BLK = 1 << 32            # largest batch-inversion width
SEQ = 1 << 10            # sequential base table
HB = 1 << 128            # buckets (128-bit keyed index)
HC = 40                  # slots per bucket
SHARD_BITS = 96          # 2^96 shards of 2^32 buckets each

# ------------------------------------------------------------- generation
# 6M kernel 2,298 + per-point surround: load S_k 6, denominator 6, numerator 6,
# copy 6, result stores 12, loop control 6, slack 6 = 48
GEN_POINT = 48
# per batch: setup, buffer hand-off, start-of-batch bookkeeping, completion
GEN_BATCH = 64
I_POINT = ADD6 + GEN_POINT             # 2,346
I_BATCH_INV = 800 * M_FP + GEN_BATCH   # 306,464 (inversion + batch surround)

# ------------------------------------------------------------- index access
I_HASH = 512             # two SipHash-1-3 calls, 256 instructions each
I_SLOT = 22              # 6 loads, 6 compares, 6 branches, 4 addressing
# insert: hash 512
#   + request descriptor (id 2 words, opcode, payload pointer)        16
#   + shard select from the 2-word id (shift, mask, move)              6
#   + local bucket index (low 32 bits: and, move)                      2
#   + local byte offset = index * 2568 + base (mul, add, move)         4
#   + dispatch: queue, frame, completion registration                 120
#   + payload transfer, 8 words x 8                                    64
#   + at shard: counter read, compare, 8-word store, counter write     12
#   + ack, 2 words x 8                                                 16
#   + completion handling                                              16
INS_ACCESS = 16 + 6 + 2 + 4 + 120 + 64 + 12 + 16 + 16   # 256
I_INS = I_HASH + INS_ACCESS                             # 768
# lookup: hash 512
#   + request/address/dispatch 16 + 6 + 2 + 4 + 120                  148
#   + at shard: counter read                                            2
#   + full 40-slot scan, 22 each                                      880
#   + return of up to two matching records, 2 x 8 words x 8           128
#   + completion and status                                            24
LOOK_ACCESS = 16 + 6 + 2 + 4 + 120 + 2 + 128 + 24       # 302
I_LOOKUP = I_HASH + LOOK_ACCESS + HC * I_SLOT            # 1,694

INIT = HB * 4            # clear all 2^128 bucket counters before the build
FIXED = (1 << 24) + 4 * 383 * ADD6       # decode/encode reserve + 4 scalar mults

M = -(-COVER_NUM * R // COVER_DEN)       # ceil(0.390001 r)
h = -(-M // m)                           # ceil(M/m)


@lru_cache(maxsize=None)
def gen(n, blk):
    """(additions, inversions) to produce n points {k*Q + c} for a fixed c."""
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
        n, blk = blocks, w
    rows.append((n, 1, n))
    return rows


baby_add, baby_inv = gen(m, BLK)
giant_add, giant_inv = gen(h, BLK)
giant_add += 4 * BLK          # at most two exceptional batches, two passes each
giant_inv += 4

baby_instr = baby_add * I_POINT + baby_inv * I_BATCH_INV + m * I_INS
giant_instr = giant_add * I_POINT + giant_inv * I_BATCH_INV + h * I_LOOKUP
total = baby_instr + INIT + giant_instr + FIXED
W = Fraction(total, C)
pre = Fraction(baby_instr + INIT, C)
mem = HB * HC * 64 + HB * 8 + BLK * 96 + (1 << 20) + SEQ * 48 + (1 << SHARD_BITS) * 64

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
    print("m = 2^127   h = %d = 2^%.9f" % (h, log2(h)))
    print("M/r = %.9f   h*m - M = %d" % (float(Fraction(M, R)), h * m - M))
    print()
    print("STORE: %d B/bucket; 2^%d shards x 2^%d buckets = 2^%.3f B/shard; local"
          " offsets fit one 64-bit register" %
          (HC * 64 + 8, SHARD_BITS, 128 - SHARD_BITS,
           log2((HC * 64 + 8) * 2 ** (128 - SHARD_BITS))))
    print("GENERATION: %d per point, %d per batch (inversion + surround)"
          % (I_POINT, I_BATCH_INV))
    print("ACCESS: insert %d, worst-case lookup %d" % (I_INS, I_LOOKUP))
    print()
    print("level table (points, width, batches = inversions)")
    for name, n in (("baby", m), ("giant", h)):
        for (nn, w, b) in level_table(n, BLK):
            print("  %-5s points 2^%-9.3f width 2^%-6.2f batches 2^%.3f"
                  % (name, log2(nn), log2(w), log2(b)))
    print("  totals: baby %d adds / %d invs; giant %d adds / %d invs"
          % (baby_add, baby_inv, giant_add, giant_inv))
    print()
    print("counter clear     = %d  (2^%.6f)" % (INIT, log2(INIT)))
    print("baby  instructions= %d  (2^%.6f)" % (baby_instr, log2(baby_instr)))
    print("giant instructions= %d  (2^%.6f)" % (giant_instr, log2(giant_instr)))
    print("fixed             = %d" % FIXED)
    print("total instructions= %d  (2^%.6f)" % (total, log2(total)))
    print()
    print("W = %d/%d" % (W.numerator, W.denominator))
    print("log2 W            = %.12f" % lg)
    print("time_log2         = %s = %.6f (rounded up)" % (up6(lg), float(up6(lg))))
    print("preprocessing     = %.12f -> %s (rounded up)"
          % (log2(float(pre)), up6(log2(float(pre)))))
    print("peak memory       = %d bytes = 2^%.12f -> %s (rounded up)"
          % (mem, log2(mem), up6(log2(mem))))
    print("nonuniform advice = 0")
    print("bucket overflow   <= 2^%.3f" % log2(pfail))
    print("success           >= 0.390001*(1-2^%.2f) > 0.39" % log2(pfail))
    print("half balance      = %.3f bits" % abs(log2(baby_instr) - log2(giant_instr)))


if __name__ == "__main__":
    report()
