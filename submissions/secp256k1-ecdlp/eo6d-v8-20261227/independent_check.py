"""Independent re-derivation of the eo6d-v8 score, gate and memory bounds.

This is deliberately NOT a copy of the upstream certificate code path.  It
re-derives, from the numbers stated in proof.md / success.md and the raw
certificate constants, using plain `decimal` arithmetic with a high
precision context:

  * E_RUN  = sum(ROWS)                      (total run-side work, in Ir)
  * E_TOTAL = 256 + P_GATE * E_RUN
  * W       = E_TOTAL / 1000                 (C = 1000 Ir per reference unit)
  * score   = log2(W)

The claimed score is the least multiple of 1e-15 that is >= log2(W); we
recompute it and check it matches the rational in submission.json exactly.

Run:  python3 -B independent_check.py
Exit code 0 means every check passed.
"""
import decimal
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
decimal.getcontext().prec = 120

FAIL = []


def check(name, ok, detail=""):
    if not ok:
        FAIL.append((name, detail))
    print("%-46s %s%s" % (name, "OK" if ok else "FAIL", ("  " + detail) if detail else ""))


def dec(x):
    if isinstance(x, decimal.Decimal):
        return x
    if isinstance(x, int):
        return decimal.Decimal(x)
    if isinstance(x, float):
        return decimal.Decimal(repr(x))
    if isinstance(x, str):
        return decimal.Decimal(x)
    if isinstance(x, tuple):  # (numerator, denominator)
        return decimal.Decimal(x[0]) / decimal.Decimal(x[1])
    if hasattr(x, "numerator") and hasattr(x, "denominator"):
        return decimal.Decimal(x.numerator) / decimal.Decimal(x.denominator)
    raise TypeError(type(x))


def ln(x):
    """ln via the atanh series, valid for x > 0."""
    x = dec(x)
    if x <= 0:
        raise ValueError("ln of non-positive")
    # ln(x) = 2 * atanh((x-1)/(x+1)); reduce x to [1,2) by halving.
    e = 0
    while x >= 2:
        x /= 2
        e += 1
    while x < 1:
        x *= 2
        e -= 1
    y = (x - 1) / (x + 1)
    y2 = y * y
    term = y
    s = decimal.Decimal(0)
    k = 0
    while True:
        s += term / (2 * k + 1)
        k += 1
        term *= y2
        if abs(term / (2 * k + 1)) < decimal.Decimal(10) ** -110:
            break
        if k > 400:
            break
    return 2 * s + decimal.Decimal(e) * ln2()


def ln2():
    # ln 2 via atanh series on 1 directly: y = 1/3
    y = decimal.Decimal(1) / 3
    y2 = y * y
    term = y
    s = decimal.Decimal(0)
    k = 0
    while True:
        s += term / (2 * k + 1)
        k += 1
        term *= y2
        if abs(term / (2 * k + 1)) < decimal.Decimal(10) ** -110:
            break
    return 2 * s


LN2 = ln2()


def log2(x):
    return ln(dec(x)) / LN2


def main():
    cert = HERE / "certificate.py"
    src = cert.read_text()

    # --- pull the raw constants straight out of the certificate source ---
    def const(name):
        m = re.search(r"^%s\s*=\s*([^\n#]+)" % re.escape(name), src, re.M)
        if not m:
            raise KeyError(name)
        return m.group(1).strip()

    # Execute the certificate in a namespace so we get the exact values it
    # computed (ROWS, P_GATE, LO_RUN, ...) rather than re-parsing source.
    ns = {"__name__": "certificate_under_test", "__file__": str(cert)}
    exec(compile(src, str(cert), "exec"), ns)

    ROWS = ns["ROWS"]
    P_GATE = ns["P_GATE"]
    LO_RUN = ns["LO_RUN"]
    K_GATE = ns["K_GATE"]
    PEAK_BYTES = ns["PEAK_BYTES"]
    CLAIM = ns["CLAIM"]
    E_RUN = ns["E_RUN"]
    E_TOTAL = ns["E_TOTAL"]
    C = ns.get("C", 1000)

    sub = json.loads((HERE / "submission.json").read_text())
    claim = sub["claims"][0]["score"]
    claimed = dec((int(claim["numerator"]), int(claim["denominator"])))

    # --- A. E_RUN is the plain sum of the ledger rows ---
    rows_sum = sum(dec(r) for r in ROWS)
    check("A1 E_RUN == sum(ROWS)", rows_sum == dec(E_RUN),
          "sum=%s E_RUN=%s" % (rows_sum, dec(E_RUN)))
    check("A2 ledger rows present", len(ROWS) >= 16, "rows=%d" % len(ROWS))

    # --- B. E_TOTAL = 256 + P_GATE*E_RUN (exact rational comparison) ---
    from fractions import Fraction as F
    exact_total = F(256) + F(P_GATE) * F(E_RUN)
    check("B1 E_TOTAL == 256 + P_GATE*E_RUN (exact)", exact_total == F(E_TOTAL),
          "mine=%s cert=%s" % (exact_total, F(E_TOTAL)))

    # --- C. score = log2(E_TOTAL / C) ---
    w = dec(exact_total) / dec(C)
    score = log2(w)
    check("C1 W = E_TOTAL / C", w == dec(E_TOTAL) / dec(C))

    # --- D. claimed score == least grid multiple of 1e-15 >= log2(W) ---
    grid = decimal.Decimal("1e-15")
    k = int((score / grid).to_integral_value(rounding=decimal.ROUND_CEILING))
    least = grid * k
    check("D1 claimed score == least 1e-15 grid >= log2 W",
          least == claimed, "grid=%s claimed=%s" % (least, claimed))
    # negative control: one grid step lower must be strictly below log2(W)
    check("D2 one grid step lower is below log2 W",
          grid * (k - 1) < score,
          "lower=%.18g" % (grid * (k - 1)))

    # --- E. success gate ---
    prod = dec(P_GATE) * dec(LO_RUN)
    check("E1 P_GATE*LO_RUN >= 0.39", prod >= decimal.Decimal("0.39"),
          "product=%s" % prod)
    # one gate unit lower must fall below the floor
    lo_unit = dec(K_GATE - 1) / dec(2) ** 128
    check("E2 (K_GATE-1) gate below floor",
          lo_unit * dec(LO_RUN) < decimal.Decimal("0.39"),
          "lower=%s" % (lo_unit * dec(LO_RUN)))

    # --- F. memory ---
    peak = dec(PEAK_BYTES)
    peak_log2 = log2(peak)
    check("F1 peak memory < 2^142 B", peak < dec(2) ** 142,
          "log2=%.6f" % peak_log2)
    claimed_peak_log2 = float(re.search(
        r"2\^([0-9]+\.[0-9]+)\s*B\s*<\s*2\^142", (HERE / "proof.md").read_text()).group(1))
    check("F2 peak log2 matches proof.md", abs(float(peak_log2) - claimed_peak_log2) < 1e-5,
          "mine=%.6f proof=%s" % (float(peak_log2), claimed_peak_log2))

    # --- G. score must be below the frontier leader's score ---
    leader = dec("122.466307478423504")
    check("G1 score below frontier leader 122.466307478423504", score < leader,
          "score=%.15f" % score)

    print()
    print("log2(W)            = %s" % score)
    print("W = E_TOTAL/C      = %s" % w)
    print("E_TOTAL            = %s" % exact_total)
    print("P_GATE*LO_RUN      = %s" % prod)
    print("peak memory log2   = %.6f" % peak_log2)
    print("claimed score      = %s" % claimed)
    print()
    if FAIL:
        print("FAILED CHECKS: %d" % len(FAIL))
        for n, d in FAIL:
            print("  - %s %s" % (n, d))
        raise SystemExit(1)
    print("ALL INDEPENDENT CHECKS PASSED")
    raise SystemExit(0)


if __name__ == "__main__":
    main()
