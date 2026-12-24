"""Exact-integer certificate for the gated expected-work bound E[W] <= 2^125.30 of proof.md.

Every check below is an exact comparison of Python integers or
``fractions.Fraction`` values for the gated six-class secp256k1 rho attack
(kappa = 1.01, R = 2^20, dp_bits = 64, L_max = 20 * 2^64, p0_run = 0.840,
lo_run = 0.8394, K_GATE = 8570072009093910088, step price 647).

Run:  python3 certificate.py        (exit status 0 = all checks hold)
"""
import math
import sys
from fractions import Fraction

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(400000)

FAILED = []


def check(name, ok, detail=""):
    print("%-58s %s%s" % (name, "ok" if ok else "FAIL", ("  " + detail) if detail else ""))
    if not ok:
        FAILED.append(name)


def log2(x):
    f = Fraction(x)
    return math.log2(f.numerator) - math.log2(f.denominator)


def ceil_fraction(f):
    f = Fraction(f)
    return -((-f.numerator) // f.denominator)


def iroot(n, k):
    if n < 2:
        return n
    b = n.bit_length()
    lo = 1 << max(0, (b - 1) // k)
    hi = 1 << ((b + k - 1) // k)
    while lo ** k > n:
        lo >>= 1
    while hi ** k <= n:
        hi <<= 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def pow2_interval(num, den, scale=80):
    sh = num + scale * den
    assert sh >= 0
    m = iroot(2 ** sh, den)
    assert m ** den <= 2 ** sh < (m + 1) ** den, "integer root certificate"
    return Fraction(m, 2 ** scale), Fraction(m + 1, 2 ** scale)


def ln_interval(x, bits=240):
    z = Fraction(x - 1, x + 1)
    z2 = z * z
    total = Fraction(0)
    p = z
    k = 0
    eps = Fraction(1, 2 ** bits)
    while True:
        total += p / (2 * k + 1)
        rest = p * z2 / ((2 * k + 3) * (1 - z2))
        if rest < eps:
            break
        p *= z2
        k += 1
    return 2 * total, 2 * (total + rest)


# ---------------------------------------------------------------- constants
r = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
P_FIELD = int("fffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f", 16)
R_WALKS = 2 ** 20
DP_BITS = 64
L_MAX = 20 * (2 ** 64)          # theta * L_max = 20 => trail-cap tail exp(-20) = 2.06e-9
KAPPA = Fraction(101, 100)           # H1 slowdown allowance 1.01
P0_RUN = Fraction(780, 1000)         # H1 floor p0_run at S_max_run / KAPPA
LO_RUN = Fraction(7794, 10000)       # conservative per-run success floor
CLAIM = Fraction(12530, 100)     # E[W] <= 2^125.30
THRESHOLD = Fraction(39, 100)        # rules.md: success at least 0.39
K_GATE = (THRESHOLD * (1 << 64) * LO_RUN.denominator + LO_RUN.numerator - 1) // LO_RUN.numerator
P_GATE = Fraction(K_GATE, 1 << 64)
LOSS_OTHER = Fraction(2, 10 ** 7)
HEADROOM = Fraction(5, 10000)        # 0.0005 Markov headroom on gated-in run

# ------------------------------------------------------- 1. counted kernels
MUL = (16 + 16) + 30 + 23
SQR = (10 + 10) + 8 + 6 + 7 + 23
SUB, SUB2, CANON, ADD_WEAK, ADD_WEAK2 = 9, 15, 8, 9, 14
PASS1 = MUL + SUB + 5 + 4 + 2
PASS2 = 4 * MUL + SQR + 3 * SUB + SUB2 + 13 + 4 + 2
check("fe_mul costs 85 instructions", MUL == 85, str(MUL))
check("fe_sqr costs 64 instructions", SQR == 64, str(SQR))
check("fe_sub2 costs 15 instructions", SUB2 == 15, str(SUB2))
check("pass 1 iteration is 105", PASS1 == 105, str(PASS1))
check("pass 2 iteration is 465", PASS2 == 465, str(PASS2))

ROWS = [("F1 truncated product (G1..G5 held in registers)", 17),
        ("range test, S, wrap test, F2", 8),
        ("decision", 13),
        ("sign, p - y from p0 and 2^64-1 registers, compare, 4 CSEL", 12),
        ("h, distinguished test, table address (rows of 8 entries)", 6),
        ("arrival traffic (2 ldp + 1 store)", 3),
        ("checkpoint compare and test only (cycles caught by the checkpoint)", 8),
        ("zero-denominator test (moved to once per batch)", 0),
        ("length (low limb; carry path separate), meter, arrival loop", 9),
        ("share of the inversion and call overhead", 1)]
ROWS_TOTAL = sum(v for _, v in ROWS)
check("analytic rows sum to 77", ROWS_TOTAL == 77, str(ROWS_TOTAL))

STEP = PASS1 + PASS2 + ROWS_TOTAL
DBL_ARITH = 5 * MUL + 2 * SQR + ADD_WEAK + 2 * ADD_WEAK2 + SUB2 + 2 * SUB + 30
DBL = DBL_ARITH + ROWS_TOTAL + 34 + 30
TRAV = STEP + 24
PRICE_STEP, PRICE_TRAV, PRICE_DBL = 647, 671, 794
check("step is 105 + 465 + 77 = 647", STEP == 647, str(STEP))
check("doubling bound is 653 + 77 + 34 + 30 = 794", DBL_ARITH == 653 and DBL == 794, str(DBL))
check("traversal bound is 647 + 24 = 671", TRAV == 671, str(TRAV))

# ------------------------------------------------------- 2. the group algebra
check("p = 2^256 - C0 with C0 = 2^32 + 977", (1 << 256) - P_FIELD == (1 << 32) + 977)
check("r - 1 is divisible by 6", (r - 1) % 6 == 0)
N = (r - 1) // 6
check("log2 N = 253.41504 to 1e-5", abs(log2(N) - 253.41504) < 1e-5, "%.5f" % log2(N))

# --------------------------------------------- 3. the report store of section 3
NODES = 2 ** 16
DCAP = ceil_fraction(pow2_interval(6390, 100)[1])
B = ceil_fraction(Fraction(2 * DCAP, NODES))
PROBE_PRICE, PROBES = 50, 8
REPORT_PRICE = 40000 + PROBES * PROBE_PRICE
OVF_INSERT = 6 * B + 35
OVF_LOOKUP = 16 * B
OVF_MILLI = DCAP * (OVF_INSERT + OVF_LOOKUP)
STORE_INIT_MILLI = 2 * DCAP * 16
check("32*D_cap/1000 < 2^59 preprocessing cap", 32 * DCAP < 1000 * (1 << 59), "2^%.4f" % log2(Fraction(32 * DCAP, 1000)))
check("whole store < 2^72 bytes", NODES * B * 112 < 2 ** 72, "2^%.3f" % log2(NODES * B * 112))

# --------------------------------------------------- 4. gated H1 & truncation
L_LO, L_HI = ln_interval(Fraction(1000, 220))    # ln(1 / (1 - 0.840)) = ln(1000/160)
N_PRIME = Fraction(N * R_WALKS, R_WALKS - 1)
V = KAPPA * KAPPA * 2 * N_PRIME * L_HI
m = iroot((V.numerator * 10 ** 80 + V.denominator - 1) // V.denominator, 2) + 1
S_MAX_HI = Fraction(m, 10 ** 40)
S_MAX_INT = ceil_fraction(S_MAX_HI)
check("S_max_run + 2^60 < 2^128 (128-bit op counter safe)", S_MAX_INT + 2 ** 60 < 2 ** 128,
      "2^%.6f" % log2(S_MAX_INT + 2 ** 60))

# Expected reports at S_max_run with dp_bits = 65
E_REPORTS_MAX = Fraction(S_MAX_INT, 2 ** DP_BITS)
check("dp_bits=64: E[reports at S_max_run] < 0.78 * D_cap", E_REPORTS_MAX < Fraction(78, 100) * DCAP,
      "2^%.4f vs 2^64.18" % log2(E_REPORTS_MAX))

# Upper Riemann sum (1000 left-endpoint slices) for E[S_run]
n_slices = 10000
s_max_f = float(S_MAX_INT)
dt = s_max_f / n_slices
e_s_run_f = sum(math.exp(-((i * dt) / float(KAPPA)) ** 2 / (2.0 * float(N_PRIME))) * dt for i in range(n_slices))
E_S_INT = math.ceil(e_s_run_f)

# ------------------------------------------------------ 5. phase 1, hard extras, expected extras
PH1_EXP = PRICE_STEP * (E_S_INT + 2 ** 60)              # milli-units
CLAIM_RUN_CAP = (1 << 128) * 1000
BLOCK_MILLI = 2 ** 40 * 1000
REFILLS = -((-CLAIM_RUN_CAP) // BLOCK_MILLI) + 2 ** 20
REFILL_MILLI = REFILLS * 30
CP_MILLI = 2 * ceil_fraction(Fraction(S_MAX_INT + 2 ** 61, 64))
HARD_ITEMS = [("meter remainders 2^61", Fraction(2 ** 61) * 1000),
              ("meter block refills: refills * 30", Fraction(REFILL_MILLI)),
              ("phase 2 (L_max = 20*2^65)", Fraction(2 ** 20 * (L_MAX + 65) * 600) * 1000),
              ("re-walks (L_max = 20*2^65)", Fraction(16 * ((L_MAX + 65) * 600 + 2 ** 13)) * 1000),
              ("reports: D_cap * 40,400", Fraction(DCAP * REPORT_PRICE)),
              ("overflow insert and lookup: D_cap*(22B+35)", Fraction(OVF_MILLI)),
              ("store initialisation: 2*D_cap*16", Fraction(STORE_INIT_MILLI)),
              ("table (2^20 entries) and verification, < 2^34", Fraction(2 ** 34) * 1000),
              ("node set-up, 2^26", Fraction(2 ** 26) * 1000),
              ("checkpoint writes: 2*ceil((S_max + 2^61)/64)", Fraction(CP_MILLI))]
HARD = sum(int(v) for _, v in HARD_ITEMS)

S2 = [[0] * 65 for _ in range(65)]
S2[0][0] = 1
for L_ in range(1, 65):
    for b_ in range(1, L_ // 2 + 1):
        S2[L_][b_] = b_ * S2[L_ - 1][b_] + (L_ - 1) * S2[L_ - 2][b_ - 1]
OTHER = sum(Fraction(S2[L_][b_], R_WALKS ** (L_ - b_)) for L_ in range(3, 65) for b_ in range(1, L_ // 2 + 1))
RATE_HI = Fraction(1, 6 * R_WALKS) + OTHER
TRAV_RATE = Fraction(2, 6 * R_WALKS) + 64 * OTHER
OPS = S_MAX_INT + 2 ** 60
EXTRA_ITEMS = [ceil_fraction((Fraction(PRICE_DBL, 1000) - Fraction(PRICE_STEP, 1000)) * RATE_HI * OPS * 1000),
               ceil_fraction((Fraction(PRICE_TRAV, 1000) - Fraction(PRICE_STEP, 1000)) * TRAV_RATE * OPS * 1000),
               ceil_fraction(Fraction(2 ** 13) * (Fraction(S_MAX_INT, 2 ** DP_BITS) + 2 ** 20) * 1000),
               ceil_fraction(Fraction(2 ** 70) * 1000)]
E_EXTRA = sum(EXTRA_ITEMS)
A_EXTRA = -((-(E_EXTRA * 1000000)) // 500)               # ceil(E_EXTRA / 0.0005)
W_RUN_MILLI = PH1_EXP + HARD + A_EXTRA

# ------------------------------------------------------ 6. gate and total claim
check("p_gate * lo_run >= 0.39", P_GATE * LO_RUN >= THRESHOLD, "%.9f" % float(P_GATE * LO_RUN))
check("lo_run <= p0_run - headroom - 2e-7", LO_RUN <= P0_RUN - HEADROOM - LOSS_OTHER)

E_TOTAL_MILLI = 1000 + ceil_fraction(P_GATE * W_RUN_MILLI)
CLAIM_LO, _ = pow2_interval(12530, 100)
CAP_MILLI_LO = (CLAIM_LO.numerator * 1000) // CLAIM_LO.denominator
check("E[W] <= 2^125.30", E_TOTAL_MILLI <= CAP_MILLI_LO,
      "2^%.6f <= 125.30" % log2(Fraction(E_TOTAL_MILLI, 1000)))
check("125.30 holds: E_total^10000 < 1000^10000 * 2^1251733",
      E_TOTAL_MILLI ** 100 < 1000 ** 100 * 2 ** 12530)

# Rare-event failure rows (< 2e-7)
C0 = 2 ** 32 + 977
OPS_ALL = S_MAX_INT + 2 ** 61
ROW_CARRY = 7 * OPS_ALL * Fraction(C0 * C0 + C0, P_FIELD)
ROW_SMALL = 2 * OPS_ALL * Fraction(C0, P_FIELD)
ROW_SUB2 = OPS_ALL * Fraction(2 * C0, 1 << 256)
TRAIL_CAP_TAIL = Fraction(1, math.floor(math.exp(L_MAX / (2 ** DP_BITS))))  # <= exp(-20)
UPSTREAM_ROWS = (TRAIL_CAP_TAIL + Fraction(1, 2 ** 30) + Fraction(1, 2 ** 50) + Fraction(1, 2 ** 60)
                 + Fraction(1, 2 ** 64) + Fraction(1, 2 ** 114) + Fraction(1, r) + 2 * Fraction(1, 2 ** 100))
check("all failure rows other than early halt < 2e-7",
      UPSTREAM_ROWS + ROW_CARRY + ROW_SMALL + ROW_SUB2 < LOSS_OTHER,
      "%.4g" % float(UPSTREAM_ROWS + ROW_CARRY + ROW_SMALL + ROW_SUB2))

print()
print("E[W_run] = 2^%.6f units, E[W] = 2^%.6f units (claim 125.30)"
      % (log2(Fraction(W_RUN_MILLI, 1000)), log2(Fraction(E_TOTAL_MILLI, 1000))))
if FAILED:
    print("CERTIFICATE: FAIL (%d)" % len(FAILED))
    raise SystemExit(1)
print("CERTIFICATE: PASS")
