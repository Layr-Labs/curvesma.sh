"""Independent 100-digit Decimal cross-check of certificate.py (p256-pw-v20)."""
import json, pathlib, sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import certificate as cert

getcontext().prec = 100
def dfrac(f):
    f = Fr(f)
    return Decimal(f.numerator) / Decimal(f.denominator)
def dlog2(x):
    return x.ln() / Decimal(2).ln()

e_run = dfrac(cert.E_RUN)
e_tot = Decimal(cert.GATE_INSNS) + dfrac(cert.P_GATE) * e_run
w_e = e_tot / Decimal(cert.C)
claim_d = dfrac(cert.CLAIM)
lo_run = dfrac(cert.LO_RUN)
p_gate = dfrac(cert.P_GATE)

assert abs(dlog2(w_e) - claim_d) < Decimal("1e-14")
assert Decimal(2) ** claim_d >= w_e
assert p_gate * lo_run >= Decimal("0.39")
assert dlog2(dfrac(cert.PEAK_BYTES)) < Decimal(142)

# Cross-check sensitivities
e_nl = Decimal(cert.GATE_INSNS) + p_gate * dfrac(cert.E_RUN_NOLS64)
assert Decimal(2) ** dfrac(cert.CLAIM_NOLS64) >= e_nl / Decimal(cert.C)
e_z256 = Decimal(cert.GATE_INSNS) + p_gate * dfrac(cert.E_RUN_ZVA256)
assert Decimal(2) ** dfrac(cert.CLAIM_ZVA256) >= e_z256 / Decimal(cert.C)

# Cross-check NIST P-256 constants against SEC 2 v2.0
assert cert.p == 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
assert cert.r == 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
assert cert.A_CURVE == cert.p - 3
assert cert.B_CURVE == 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
assert cert.LEAVES == 2
assert cert.DIRICHLET_SEARCH_BOUND == 0

print(json.dumps({
    "all_pass": True,
    "exact_claim_rational": cert.rat(cert.CLAIM),
    "claim_log2_check": str(dlog2(w_e))[:22],
    "p_gate_lo_run": str(p_gate * lo_run)[:20],
    "peak_bytes_log2": str(dlog2(dfrac(cert.PEAK_BYTES)))[:12],
}))
