"""Ledger v13: skip-on-full buckets + pairwise-independent index + 40% coverage.

Success argument (no max-load tail, no k-wise independence):

  insert records in increasing j; keep the first 40 in a bucket, skip later ones.
  For a required record j, C_j = #{j' < j : h(j') = h(j)}.
  E[C_j] <= (m-1) * 2^-128 < 1/2   (pairwise bound, multiply-shift, w=384, s=129)
  record dropped only if C_j >= 40   =>  P(drop) <= E[C_j]/40 <= 1/80  (Markov)
  x uniform => j = x mod m, and seed independent of x, so
  P(success) >= 0.40 * (79/80) = 0.39500 > 0.39
"""
from fractions import Fraction
from functools import lru_cache
from math import ceil, log2

R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
ADD6 = 6 * 383
I_FP = 800 * 383

# generation (unchanged from v11)
GEN_POINT = 188
GEN_BATCH = 66
I_POINT = ADD6 + GEN_POINT

# multiply-shift hash: load a and x (12), 36 word muls with carry (~144), shift (6)
# Evaluated ONCE, at the caller. The 129-bit result travels in the frame.
I_HASH = 256
# caller packs (12): ubfx H[64:33], lsl 32, and H[31:0], orr -> word1 (4);
#                    lsr H>>1, lsl top bit, orr -> word0 (3);
#                    bfi H[32] into opcode word bit 32 (1); three stores (3).
#                    The six 16-bit routing extracts live in HOP_CTRL, not here.
# receiver unpacks (12): two loads, ubfx low32, ubfx bit32, orr lsl32,
#                        mov 2568, madd, addressing (7) rounded up.
PACK = 12
UNPACK = 12
HOP_CTRL, WORD, HDR = 20, 8, 4
CALLER_FRAME, COMPLETION, SHARD_ADDR, SHARD_INSERT = 24, 16, 6, 12
SLOTS = 40
SHARD_SCAN = SLOTS * 22
HOPS = 6
def frame(words):
    return HOP_CTRL + (HDR + words) * WORD
INS_ACCESS = (CALLER_FRAME + HOPS * frame(8) + SHARD_ADDR + SHARD_INSERT
              + HOPS * frame(2) + COMPLETION)
LOOK_ACCESS = (CALLER_FRAME + HOPS * frame(6) + SHARD_ADDR + 2 + SHARD_SCAN
               + HOPS * frame(17) + COMPLETION)
I_INS = I_HASH + INS_ACCESS + PACK + UNPACK
I_LOOKUP = I_HASH + LOOK_ACCESS + PACK + UNPACK

# geometry
BUCKETS_LOG2, SHARD_BITS = 129, 96          # 2^129 buckets, 2^33 per shard
HB, HC = 1 << BUCKETS_LOG2, SLOTS
BLK, SEQ = 1 << 32, 1 << 10
INIT = HB * 4
# one global odd 384-bit multiplier broadcast to all 2^96 shards: 6 words each
DISTRIB = (1 << 96) * 6 * 8
INDEX_MUL_BYTES = (1 << 96) * 48
FIXED = (1 << 24) + 4 * 383 * ADD6

COVER = Fraction(40, 100)                   # 0.40, so 0.40*79/80 = 0.395
M = -(-COVER.numerator * R // COVER.denominator)
m = 1 << 127
h = -(-M // m)


@lru_cache(maxsize=None)
def gen(n, blk):
    if n <= SEQ:
        return n + 4, n + 4
    w = min(blk, max(SEQ, n // 2))
    blocks = -(-n // w)
    sa, si = gen(w, SEQ)
    ta, ti = gen(blocks, w)
    return n + sa + ta + 4 * w, blocks + si + ti + 4


baby_add, baby_inv = gen(m, BLK)
giant_add, giant_inv = gen(h, BLK)
baby_instr = baby_add * I_POINT + baby_inv * (I_FP + GEN_BATCH) + m * I_INS
giant_instr = giant_add * I_POINT + giant_inv * (I_FP + GEN_BATCH) + h * I_LOOKUP
total = baby_instr + INIT + giant_instr + FIXED + DISTRIB
W = Fraction(total, 2000)
pre = Fraction(baby_instr + INIT + DISTRIB, 2000)

INDEX = HB * HC * 64 + HB * 8
LEVELS = 4
SMALL_TABLES = LEVELS * BLK * 96
SCRATCH = LEVELS * BLK * 96
OUT_BUF = BLK * 96
FIFO = 6 * 2 * 96
ROUTER = 6 * (1 << 96) * 16
FRAME_BYTES = 192
QUEUES = 6 * (1 << 96) * 8 * FRAME_BYTES
MISC = (1 << 20) + SEQ * 96 + 384
mem = INDEX + SMALL_TABLES + SCRATCH + OUT_BUF + FIFO + ROUTER + QUEUES + MISC + INDEX_MUL_BYTES

lg = log2(float(W))
print("I_HASH", I_HASH, "PACK", PACK, "UNPACK", UNPACK, "I_INS", I_INS, "I_LOOKUP", I_LOOKUP)
print("DISTRIB", DISTRIB, "2^%.3f" % log2(DISTRIB))
print("M/r = %.6f  h = 2^%.6f  m*h - M = %d" % (float(Fraction(M, R)), log2(h), h * m - M))
print("baby_instr", baby_instr, "2^%.6f" % log2(baby_instr))
print("giant_instr", giant_instr, "2^%.6f" % log2(giant_instr))
print("total", total, "2^%.6f" % log2(total))
print("W =", W.numerator, "/", W.denominator)
print("log2W %.12f" % lg)
print("time_up", Fraction(ceil(lg * 1e6), 10 ** 6), float(Fraction(ceil(lg * 1e6), 10 ** 6)))
print("pre %.12f -> %s" % (log2(float(pre)), Fraction(ceil(log2(float(pre)) * 1e6), 10 ** 6)))
print("mem %d 2^%.12f -> %s" % (mem, log2(mem), Fraction(ceil(log2(mem) * 1e6), 10 ** 6)))
print("success 0.40 * 79/80 = %.5f" % (0.40 * 79 / 80))
print("balance %.3f" % abs(log2(baby_instr) - log2(giant_instr)))
