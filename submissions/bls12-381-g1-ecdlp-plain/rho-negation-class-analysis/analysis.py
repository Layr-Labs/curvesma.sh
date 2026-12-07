"""Pollard-rho under the protected BLS G1 price, three state models.

Score = log2(total instructions / C).  C = 2000, one 6M batched affine
addition = 2298 instructions, one field inversion = 306400.
"""
from fractions import Fraction
from math import log2, ceil, exp

R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 2000
ADD6 = 2298
I_FP = 306400
M6 = 6 * 383

COVER = 0.39
# random map on N states: P(no repeat after T steps) ~ exp(-T^2/(2N))
# a repeat yields the scalar unless the two coefficient pairs coincide (~1/r)
# hence T such that exp(-T^2/(2N)) <= 1 - COVER
def T_for(N):
    return (2 * N * -log(1 - COVER)) ** 0.5

from math import log as _log
def log(x):  # noqa: F811  shadow for readability below
    return _log(x)

N_class = R // 2          # negation-class walk on the quotient
N_full = R

# ---- Design A: negation-class walk, canonical affine state
# per step: partition on x 4, affine add (inversion + 3M + subtractions) ,
# canonicalise 18, coefficient update 12
stepA = 4 + I_FP + M6 + 18 + 12
TA = T_for(N_class)
WA = Fraction(int(TA) * stepA, C)

# ---- Design B: plain rho, canonical affine state (no class speed-up)
stepB = 4 + I_FP + M6 + 12
TB = T_for(N_full)
WB = Fraction(int(TB) * stepB, C)

# ---- Design C: Jacobian walk (no per-step inversion), partition on Jacobian X
stepC = 4 + 16 * 383 + 12
TC = T_for(N_full)
WC = Fraction(int(TC) * stepC, C)

for name, T, s, W in (("A class/affine", TA, stepA, WA),
                      ("B plain/affine", TB, stepB, WB),
                      ("C jacobian", TC, stepC, WC)):
    print("%-14s T=2^%.3f steps=%.0f  step=%d instr (%.1f units)  log2W=%.4f"
          % (name, log2(T), T, s, s / C, log2(float(W))))

print()
print("sqrt(r) = 2^%.4f" % (log2(R) / 2))
print("reference: v6 BSGS = 128.675801, v6 with the three fixes ~ 128.96")
print()
print("Canonicality argument: for two walkers at the same point in different")
print("projective representations, the step depends on the stored triple, so the")
print("successors differ and the trails never merge.  A cycle in a non-canonical")
print("Jacobian walk is a cycle on (point, representation), i.e. ~2^636 states,")
print("not on the group.  Design C is only valid under an unproven 'the Jacobian")
print("walk is a random map on the group' heuristic; A and B are exact.")
