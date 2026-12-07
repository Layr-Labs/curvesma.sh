"""Ledger v7 = v6 with the three review fixes (local index at the shard,
consistent 18-instruction subtractions, inline frames per hop)."""
from fractions import Fraction
from functools import lru_cache
from math import ceil, exp, lgamma, log, log2

R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
ADD6 = 6 * 383
I_FP = 800 * 383

# ---- generation: one point inside a batch
SUB18 = 18   # 6 SUBS/SBCS (flag from the first SUBS), 6 ADCS add-back, 6 CSEL
GEN_POINT_SCHEDULE = [
    ("load x(S_k), y(S_k): 12 words", 12),
    ("den = x(S_k) - x(G_t): modular subtraction", SUB18),
    ("store den_k to scratch", 6),
    ("load running product prod_{k-1}", 6),
    ("store prod_k", 6),
    ("reverse pass: load prod_{k-1}, den_k, inv_k; store inv_k", 24),
    ("num = y(S_k) - y(G_t): modular subtraction", SUB18),
    ("x3 = lambda^2 - x(S_k) - x(G_t): two modular subtractions", 2 * SUB18),
    ("y3 = lambda*(x(S_k) - x3) - y(S_k): two modular subtractions", 2 * SUB18),
    ("store x3, y3: 12 words", 12),
    ("loop: index advance, bounds check, branch", 8),
]
GEN_POINT = sum(c for _, c in GEN_POINT_SCHEDULE)
GEN_BATCH = 64
I_POINT = ADD6 + GEN_POINT
I_BATCH_INV = I_FP + GEN_BATCH

# ---- store
HOPS = 6
HOP_CTRL = 20
WORD = 8
HDR = 4
CALLER_FRAME = 24
COMPLETION = 16
SHARD_ADDR = 6      # extract 32-bit local index from id word 1, offset = i*2568 + base
SHARD_INSERT = 12   # counter read, compare 40, 8-word store, counter write
SHARD_SCAN = 880

def frame(words):
    return HOP_CTRL + (HDR + words) * WORD

INS_ACCESS = (CALLER_FRAME + HOPS * frame(8) + SHARD_ADDR + SHARD_INSERT
              + HOPS * frame(2) + COMPLETION)
LOOK_ACCESS = (CALLER_FRAME + HOPS * frame(6) + SHARD_ADDR + 2 + SHARD_SCAN
               + HOPS * frame(17) + COMPLETION)
I_HASH = 512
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
# port tables: 6 levels x 2^96 entries x 16 B (router state, not the shard array)
ROUTER_BYTES = 6 * (1 << SHARD_BITS) * 16
mem = HB * HC * 64 + HB * 8 + BLK * 96 + (1 << 20) + SEQ * 48 + (1 << SHARD_BITS) * 64 + ROUTER_BYTES

lam = m / HB
def tail(k, lam):
    s, term, i = 0.0, exp(-lam + k * log(lam) - lgamma(k + 1)), k
    while term > 1e-320 and i < k + 500:
        s += term; i += 1; term *= lam / i
    return s
pfail = tail(HC + 1, lam) * HB

print("GEN_POINT", GEN_POINT, "I_POINT", I_POINT)
print("frame(8)=%d frame(6)=%d frame(2)=%d frame(17)=%d" %
      (frame(8), frame(6), frame(2), frame(17)))
print("INS_ACCESS", INS_ACCESS, "I_INS", I_INS)
print("LOOK_ACCESS", LOOK_ACCESS, "I_LOOKUP", I_LOOKUP)
lg = log2(float(W))
print()
print("baby instr", baby_instr, "2^%.6f" % log2(baby_instr))
print("giant instr", giant_instr, "2^%.6f" % log2(giant_instr))
print("total", total, "2^%.6f" % log2(total))
print("W =", W.numerator, "/", W.denominator)
print("log2W %.12f" % lg)
print("time_up", Fraction(ceil(lg * 1e6), 10 ** 6))
print("pre %.12f -> %s" % (log2(float(pre)), Fraction(ceil(log2(float(pre)) * 1e6), 10 ** 6)))
print("mem %d 2^%.12f -> %s" % (mem, log2(mem), Fraction(ceil(log2(mem) * 1e6), 10 ** 6)))
print("pfail 2^%.2f" % log2(pfail))
print("balance %.3f" % abs(log2(baby_instr) - log2(giant_instr)))
