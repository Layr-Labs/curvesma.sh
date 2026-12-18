import math
from fractions import Fraction

r = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
N = (r - 1) // 6
R_WALKS = 2 ** 20
N_PRIME = Fraction(N * R_WALKS, R_WALKS - 1)
KAPPA = 1.01
PRICE_STEP = 0.647

S_MAX_RUN = math.sqrt(2.0 * float(N_PRIME) * math.log(1.0 / 0.220)) * KAPPA
assert S_MAX_RUN < 2.0 ** 128

# Upper Riemann sum (10000 left-endpoint slices) of survival curve exp(-(t/kappa)^2 / (2 N'))
n_slices = 10000
dt = S_MAX_RUN / n_slices
E_S_RUN = sum(math.exp(-((i * dt) / KAPPA) ** 2 / (2.0 * float(N_PRIME))) * dt for i in range(n_slices))

# dp_bits = 64 => expected reports at S_max_run is 2^63.5211 < 0.78 * D_cap (D_cap = ceil(2^63.90))
d_cap = math.ceil(2.0 ** 63.90)
assert 32 * d_cap < 1000 * (1 << 59)
e_reports_max = S_MAX_RUN / (2.0 ** 64)
assert e_reports_max < 0.78 * d_cap

e_run_units = PRICE_STEP * (E_S_RUN + 2.0 ** 60) + 2.0 ** 113.5
lo_run = Fraction(7794, 10000)
target = Fraction(39, 100)
k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
p_gate = Fraction(k_gate, 1 << 64)
assert p_gate * lo_run >= target
assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

e_total_units = 1.0 + float(p_gate) * e_run_units
e_total_log2 = math.log2(e_total_units)
CLAIMED = 125.30
assert e_total_log2 <= CLAIMED
print(f"gated_certificate ok: e_total_log2={e_total_log2:.6f} <= {CLAIMED:.2f}, S_max=2^{math.log2(S_MAX_RUN):.6f} < 2^128")
