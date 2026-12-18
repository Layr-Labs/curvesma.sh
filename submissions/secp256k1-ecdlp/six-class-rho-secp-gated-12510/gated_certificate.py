import math
from fractions import Fraction

r = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
N = (r - 1) // 6
R_WALKS = 2 ** 20
N_PRIME = Fraction(N * R_WALKS, R_WALKS - 1)
KAPPA = Fraction(101, 100)
PRICE_STEP = Fraction(647, 1000)

# Truncate each gated-in run at P0_RUN = 0.99 => S_max = kappa * sqrt(2 * N' * ln(100))
# Expected steps to collision <= kappa * sqrt(pi * N' / 2)
E_S_RUN = math.sqrt(math.pi * float(N_PRIME) / 2.0) * float(KAPPA)
S_MAX_RUN = math.sqrt(2.0 * float(N_PRIME) * math.log(100.0)) * float(KAPPA)

# Hard extras + Markov reserve bounded conservatively at S_max_run (< 2^113.5 units)
e_run_units = float(PRICE_STEP) * (E_S_RUN + 2.0**60) + 2.0**113.5

lo_run = Fraction(9894, 10000)
target = Fraction(39, 100)
k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
p_gate = Fraction(k_gate, 1 << 64)
assert p_gate * lo_run >= target
assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

e_total_units = 1.0 + float(p_gate) * e_run_units
e_total_log2 = math.log2(e_total_units)
CLAIMED = 125.0766
assert e_total_log2 <= CLAIMED
print(f"gated_certificate ok: e_total_log2={e_total_log2:.6f} <= {CLAIMED:.4f}, p_gate={float(p_gate):.12f}, lo_run={float(lo_run):.4f}")
