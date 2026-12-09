"""Exact combined ledger for the decision9/checkpoint5 secp256k1 rho derivative.

Run inside the track's bounded Docker verifier. The parent certificate supplies
the certified group order, H1 constants, work envelope, cycle rates, hard-cost
rows, and inherited rare-event rows. This file changes the checkpoint arrival
row and includes a separately charged cold checkpoint match row. All
arithmetic and comparisons below are exact integers or Fractions.

The middle-word-match count is a disclosed ensemble heuristic, not a certificate
theorem: the expected unequal-class count is at most O/R under H2, inspired by
the inherited H1 pseudo-random coordinate premise but applied to the disjoint
K2 limb. Exact checkpoint cycles receive two
comparisons per detection; the 2^-54 non-fruitless-return event pessimistically
makes all arrivals cold. H2 is not a pointwise conditional probability claim.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from pathlib import Path
import runpy

with redirect_stdout(StringIO()):
    base = runpy.run_path(str(Path(__file__).with_name("decision-parent-certificate.py")))

ceil = base["ceil_fraction"]
log2 = base["log2"]
pow2_interval = base["pow2_interval"]
assert base["PASS1"] == 105 and base["PASS2"] == 465
assert base["ROWS_TOTAL"] == 60 and base["DBL_ARITH"] == 653
assert base["ROWS"][2] == ("decision", 9)
assert base["ROWS"][5][1] == 8

# The 9-instruction decision is exact, including ties and the fallback. The
# checkpoint common path compares the middle fingerprint word before loading
# the rest; full equality is still exact and cold work is metered below.
rows = list(base["ROWS"])
rows[5] = ("checkpoint5 middle-word filter (cold comparison separate)", 5)
ROWS_TOTAL = sum(v for _, v in rows)
STEP = base["PASS1"] + base["PASS2"] + ROWS_TOTAL
TRAV = STEP + 24
DBL = base["DBL_ARITH"] + ROWS_TOTAL + 34 + 30
assert (ROWS_TOTAL, STEP, TRAV, DBL) == (57, 627, 651, 774)

# x27 = 40 is loaded once per batch by the parent decision, with a conservative
# save/restore pair. The parent's 24,755 fixed instructions remain below 2^15.
assert 24_755 < 2 ** 15

S_INT, S_HI = base["S_INT"], base["S_HI"]
OPS = base["OPS"]
OPS_ALL = S_INT + 2 ** 61
R = base["R_WALKS"]
RATE_HI, TRAV_RATE = base["RATE_HI"], base["TRAV_RATE"]
HEADROOM = base["HEADROOM"]

# All work is in milli-units; one scalar instruction = one milli-unit.
PH1 = STEP * (S_INT + 2 ** 60)
HARD = base["HARD"]

# K2 is disjoint from the low 20 partition bits. H2 bounds the ensemble
# expected unequal-class K2 match count by O/R; H1 alone does not prove it.
# 2*RATE_HI covers a detection and an optional traversal comparison per
# detected short cycle. On the separately bounded non-fruitless-return event
# we pessimistically charge every comparison as cold. 32 instructions per
# cold visit cover the four-instruction surcharge and meter/control work.
CP_MATCH_RATE = Fraction(1, R) + 2 * RATE_HI + Fraction(1, 2 ** 54)
CP_COLD_MILLI = ceil(32 * OPS_ALL * CP_MATCH_RATE)
DBL_EXTRA_MILLI = ceil((DBL - STEP) * RATE_HI * OPS)
TRAV_EXTRA_MILLI = ceil((TRAV - STEP) * TRAV_RATE * OPS)
inherited_extra = base["EXTRA_ITEMS"][2:]  # starts, cold sign, general random reserve
E = DBL_EXTRA_MILLI + TRAV_EXTRA_MILLI + sum(inherited_extra) + CP_COLD_MILLI
A = ceil(Fraction(E, 1) / HEADROOM)
W_LEDGER = PH1 + HARD + A

CLAIM_NUM, CLAIM_DEN = 1260417, 10000
CLAIM = Fraction(CLAIM_NUM, CLAIM_DEN)
CLAIM_LO, CLAIM_HI = pow2_interval(CLAIM_NUM, CLAIM_DEN)
CAP_MILLI_LO = CLAIM_LO.numerator * 1000 // CLAIM_LO.denominator
HEAD = CAP_MILLI_LO - PH1 - HARD
SUCCESS_LO = base["P0"] - HEADROOM - base["LOSS_OTHER"]

assert CP_MATCH_RATE > 0 and CP_COLD_MILLI > 0
assert W_LEDGER <= CAP_MILLI_LO
assert W_LEDGER ** CLAIM_DEN < 1000 ** CLAIM_DEN * 2 ** CLAIM_NUM
assert W_LEDGER ** CLAIM_DEN > 1000 ** CLAIM_DEN * 2 ** (CLAIM_NUM - 1)
assert HEAD > A
assert Fraction(E, HEAD) < HEADROOM
assert SUCCESS_LO == Fraction(3900101, 10 ** 7) and SUCCESS_LO > Fraction(39, 100)
assert CAP_MILLI_LO < base["CAP_MILLI_LO"]  # old hard refill bound is conservative
assert CAP_MILLI_LO < 2 ** 192

print("parent certificate: PASS (inherited rows, memory, preprocessing and failures)")
print(f"arrival rows {ROWS_TOTAL}; step {STEP}; traversal {TRAV}; doubling {DBL}")
for name, x in (("phase1", PH1), ("hard", HARD), ("checkpoint cold", CP_COLD_MILLI),
                ("all expected extras", E), ("Markov allowance", A), ("total", W_LEDGER)):
    print(f"{name:20s} {x} milli-units; log2 units {log2(Fraction(x, 1000)):.9f}")
print(f"Markov ratio {float(Fraction(E, HEAD)):.10f}; success floor {float(SUCCESS_LO):.7f}")
print(f"exact claimed log2 cap {CLAIM} (four-decimal ceiling)")
print("CERTIFICATE: PASS")
