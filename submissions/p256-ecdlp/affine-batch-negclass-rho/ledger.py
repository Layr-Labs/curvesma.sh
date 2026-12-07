#!/usr/bin/env python3
"""Exact reproduction of the work, success and memory figures in proof.md.

Standard library only. No network, credentials or large allocation. Run:

    python3 ledger.py

Every printed quantity is derived from integers or high-precision Decimal;
none is copied from the submission manifest. The manifest score is accepted
only when it equals the ceiling produced here.
"""
from decimal import Decimal, getcontext, ROUND_CEILING
import hashlib
import json

getcontext().prec = 80

# Protected target constants, copied from tracks/p256-ecdlp/target-profile.json.
P = int("ffffffff00000001000000000000000000000000ffffffffffffffffffffffff", 16)
R = int("ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551", 16)
C = 1000
PROFILE_SHA = "802d2350d1804b19fcf0e1f6d80d816862e966625710abfa2b4244ca764aa605"
COST_SHA = "246c0dcdd29687f7200ee63eb78bc4501fb60b3caf3fb8d7aedda8b940182b86"

# Instruction prices (scalar AArch64, 64-bit GPRs); derived in proof.md.
M = 192                    # field multiply/square, upper bound
A = 32                     # field add/sub
INV_SQUARINGS = 255
INV_MULTS = 128
I = INV_SQUARINGS * M + INV_MULTS * M   # fixed-exponent inversion = 383 M
WALKERS = 1 << 16
R_ADDERS = 1 << 16
DP_RATE_EXP = 32           # theta = 2^-32
DP_CAP_EXP = 100
DP_INSN = 512
BUDGET_EXP = 128           # K = 2^128 processed states

# Deterministic adder coefficients: SHA-256(seed || tag || index), reduced
# without rejection. Tags b"c" and b"d" keep c_j and d_j independent. Range is
# [1, R-1], so no rejection loop.
SEED = b"p256-ecdlp/affine-batch-negclass-rho/v1"

def adder_coeff(j: int, tag: bytes, modulus: int) -> int:
    """Domain-separated bounded coefficient; tags are b\"c\" and b\"d\"."""
    h = hashlib.sha256(SEED + tag + j.to_bytes(4, "big")).digest()
    return 1 + (int.from_bytes(h, "big") % (modulus - 1))

# Per-step ledger, in instructions. See proof.md for each line item.
FORMULA = 3 * M + 6 * A            # affine (x,y) addition formula
BATCH = 3 * M + (I + WALKERS - 1) // WALKERS
CANON = 2 * A + 16                 # canonical representative min(y, p-y)
PART = 32                          # partition index from affine x
COEFF = 64                         # signed coefficient update mod r
DPTEST = 16                        # distinguished-point predicate
LOOP = 48                          # table load, address, loop control
G = FORMULA + BATCH + CANON + PART + COEFF + DPTEST + LOOP

K = 1 << BUDGET_EXP
DP_WORK = (1 << DP_CAP_EXP) * DP_INSN
ADDER_OP = I + 4 * M + 8 * A        # one full affine add/double with inversion
TABLE_WORK = R_ADDERS * 384 * ADDER_OP
VERIFY_WORK = 384 * ADDER_OP        # [x]P check by double-and-add
SETUP_WORK = 1 << 24
T = K * G + DP_WORK + TABLE_WORK + VERIFY_WORK + SETUP_WORK
W = Decimal(T) / Decimal(C)
log2w = (W.ln() / Decimal(2).ln())
score = int((log2w * 1000000).to_integral_value(rounding=ROUND_CEILING))

# Success under the disclosed random-mapping heuristic on N classes.
N = (R + 1) // 2
lam = Decimal(K) * Decimal(K) / (2 * Decimal(N))
p_collide = Decimal(1) - (-lam).exp()
# Deductions: all are negligible at production scale; each is bounded in proof.md.
p_bound = p_collide - Decimal("1e-12")
memory_bytes = (1 << DP_CAP_EXP) * 128 + (1 << 20) + WALKERS * 512 + R_ADDERS * 64

assert M == 192 and A == 32 and I == 73536 and G == 1586
assert score == 128665393, score
assert pow(-P, -1, 1 << 64) == 1, "Montgomery reduction constant changed"
assert P.bit_length() == 256 and R.bit_length() == 256
assert (N.bit_length() == 255)

if __name__ == "__main__":
    print(json.dumps({
        "protected_profile_sha256": PROFILE_SHA,
        "cost_model_sha256": COST_SHA,
        "instruction_prices": {"M": M, "A": A, "I": I},
        "step_ledger": {"formula": FORMULA, "batch_inversion": BATCH,
                        "canonical_representative": CANON, "partition": PART,
                        "coefficient_update": COEFF, "distinguished_test": DPTEST,
                        "loop_and_loads": LOOP, "total": G},
        "processed_states": K,
        "components_instructions": {"walk": K * G, "distinguished_points": DP_WORK,
                                    "adder_table": TABLE_WORK,
                                    "verification": VERIFY_WORK, "setup": SETUP_WORK},
        "total_instructions": T,
        "total_work_units": str(W),
        "time_log2": str(log2w),
        "score_numerator": score,
        "score_denominator": 1000000,
        "score_decimal": score / 1000000,
        "class_count": N,
        "collision_lambda": str(lam),
        "collision_probability": str(p_collide),
        "claimed_success_lower_bound": str(p_bound),
        "memory_bytes": memory_bytes,
        "memory_log2": str(Decimal(memory_bytes).ln() / Decimal(2).ln()),
        "preprocessing_instructions": TABLE_WORK + SETUP_WORK,
        "nonuniform_advice_bytes": 0,
    }, indent=2))
