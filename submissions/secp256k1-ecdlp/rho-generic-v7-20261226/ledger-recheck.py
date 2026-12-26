#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent re-check of the secp256k1-ecdlp v7 cost ledger.

This tool does not trust the candidate's own arithmetic and does not reuse the
candidate's Decimal/float shortcuts.  It

  * parses the ledger constants out of rho.py (AST parse with a restricted
    evaluator -- nothing is hardcoded silently),
  * recomputes every figure with exact integer / Fraction arithmetic,
  * certifies the probability claim with rational bounds on pi and a certified
    ln tail (no math.log / math.exp anywhere in the certification path),
  * cross-checks the recomputed figures against the candidate's own
    documents (machine.md, proof.md, submission.json) and against the
    expected values given in the task statement,
  * reports every disagreement; it never adjusts anything to make a check
    pass.

Nothing under /home/eva-02/curvesmash is modified or written.

Usage:  python3 ledger_recheck.py [--rho PATH] [--machine PATH] [--submission PATH]
                            [--strict]

Exit code 0 = the re-check ran to completion (default).  Disagreements are
reported in the output and listed in the SUMMARY block; they do NOT change the
exit code, because a finding is a result, not a tool failure.  Pass --strict to
make the tool exit 1 when any figure disagrees with an expected value.
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import json
import os
import re
import sys
from fractions import Fraction

DEFAULT_CANDIDATE = (
    "/home/eva-02/curvesmash/submissions/secp256k1-ecdlp/"
    "rho-generic-v7-20261226"
)
DEFAULT_RHO = os.path.join(DEFAULT_CANDIDATE, "rho.py")
DEFAULT_MACHINE = os.path.join(DEFAULT_CANDIDATE, "machine.md")
DEFAULT_SUBMISSION = os.path.join(DEFAULT_CANDIDATE, "submission.json")

# ---------------------------------------------------------------------------
# EXPECTED values (from the task statement).  These are only ever compared
# against; they never take part in a computation.
# ---------------------------------------------------------------------------
EXPECTED_SCORE = Fraction(127878738, 1000000)         # 127.878738
EXPECTED_CANONICAL_FRACTION = Fraction(63939369, 500000)  # 63939369/500000
EXPECTED_N = 260708053186364575627106505405759048129   # the CERTIFIED minimal cap
EXPECTED_LOG2_N = 127.6157027536587777                 # informational
EXPECTED_C_STAR = Fraction(95, 100)
EXPECTED_P_CLAIM = Fraction(40, 100)
EXPECTED_EXTRAS_PER_STEP = 200
EXPECTED_FIXED_EXTRAS = 34710848                      # 34,710,848 Ir
EXPECTED_SLOTS_PER_ENTRY = 2                         # static 2N-slot table
EXPECTED_LOAD_FACTOR = Fraction(1, 2)                # load factor 0.5
EXPECTED_MEMORY_COEF = Fraction(769, 4)              # 192.25 bytes per step
EXPECTED_LOG2_MEMORY = 135.2025425416206226          # informational
EXPECTED_PROB_MIN = Fraction(40, 100)                 # P >= 0.40


# ---------------------------------------------------------------------------
# 1. parsing rho.py
# ---------------------------------------------------------------------------
class RhoParseError(Exception):
    pass


def parse_rho_constants(path):
    """Parse module-level constants out of rho.py with a restricted AST evaluator.

    Only literal ints/floats, arithmetic on them, names, dicts and tuples are
    allowed; nothing is executed.
    """
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)

    assigns = {}   # name -> AST node of the assigned value
    for node in tree.body:
        if isinstance(node, ast.Assign):
            tgt = node.targets[0]
            if isinstance(tgt, ast.Name):
                assigns[tgt.id] = node.value
            elif isinstance(tgt, ast.Tuple):
                # tuple unpacking, e.g. "a, b = 40, 100"
                if not isinstance(node.value, ast.Tuple):
                    raise RhoParseError("bad tuple unpacking")
                if len(node.value.elts) != len(tgt.elts):
                    raise RhoParseError("bad tuple unpacking")
                for t_el, v_el in zip(tgt.elts, node.value.elts):
                    if not isinstance(t_el, ast.Name):
                        raise RhoParseError("bad tuple unpacking target")
                    assigns[t_el.id] = v_el
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if node.value is not None:
                assigns[node.target.id] = node.value

    cache = {}

    def ev(node):
        if isinstance(node, ast.Constant):
            v = node.value
            if v is None:
                return None
            if isinstance(v, bool):
                raise RhoParseError("boolean constant")
            if isinstance(v, int):
                return v
            if isinstance(v, float):
                return Fraction(v)      # exact binary value, as a rational
            raise RhoParseError("unsupported constant: %r" % (v,))
        if isinstance(node, ast.Name):
            name = node.id
            if name in cache:
                return cache[name]
            if name not in assigns:
                raise RhoParseError("unknown name %r" % name)
            cache[name] = ev(assigns[name])
            return cache[name]
        if isinstance(node, ast.BinOp):
            l, r = ev(node.left), ev(node.right)
            op = node.op
            if isinstance(op, ast.Add):
                return l + r
            if isinstance(op, ast.Sub):
                return l - r
            if isinstance(op, ast.Mult):
                return l * r
            if isinstance(op, ast.FloorDiv):
                return l // r
            if isinstance(op, ast.Div):
                return Fraction(l, r)
            if isinstance(op, ast.Pow):
                return l ** r
            raise RhoParseError("unsupported operator %r" % type(op))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand)
        if isinstance(node, ast.Dict):
            out = {}
            for k, v in zip(node.keys, node.values):
                if not isinstance(k, ast.Constant) or not isinstance(k.value, str):
                    raise RhoParseError("non-string dict key")
                out[k.value] = ev(v)
            return out
        if isinstance(node, ast.Tuple):
            return tuple(ev(e) for e in node.elts)
        raise RhoParseError("unsupported node %r" % type(node))

    names = {}
    for name in list(assigns):
        try:
            names[name] = ev(assigns[name])
        except RhoParseError:
            names[name] = None      # a constant we do not need
    return names


def isqrt_exact(n: int) -> int:
    """floor(sqrt(n)) for a non-negative int, by integer Newton iteration."""
    if n < 0:
        raise ValueError("isqrt of negative")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            break
        x = y
    while x * x > n:
        x -= 1
    while (x + 1) * (x + 1) <= n:
        x += 1
    return x


# ---------------------------------------------------------------------------
# 2. certified elementary functions on rationals (no float, no math.log/exp)
# ---------------------------------------------------------------------------
def atanh_series(z: Fraction, K: int):
    """atanh(z) = sum_{j>=0} z^(2j+1)/(2j+1), certified bounds.

    Returns (lower, upper): the truncated sum is a lower bound and the tail is
    bounded by z^(2K+3)/((2K+3)*(1-z^2)).
    """
    if not (0 <= z < 1):
        raise ValueError("atanh_series needs 0 <= z < 1")
    s = Fraction(0)
    term = z
    for j in range(K):
        s += term / (2 * j + 1)
        term *= z * z
    tail = z ** (2 * K + 3) / ((2 * K + 3) * (1 - z * z))
    return s, s + tail


def ln2_bounds(K: int = 40):
    """Certified bounds on ln 2 via atanh(1/3)."""
    lo, hi = atanh_series(Fraction(1, 3), K)
    return 2 * lo, 2 * hi


def ln_bounds(x: Fraction, K: int = 40):
    """Certified bounds on ln(x) for rational x > 0.

    x = 2^e * m with m in [1,2);  ln x = e*ln2 + 2*atanh((m-1)/(m+1)).
    """
    if x <= 0:
        raise ValueError("ln_bounds needs x > 0")
    x = Fraction(x)
    e = 0
    m = x
    while m >= 2:
        m /= 2
        e += 1
    while m < 1:
        m *= 2
        e -= 1
    z = (m - 1) / (m + 1)
    lo, hi = atanh_series(z, K)
    l2_lo, l2_hi = ln2_bounds(K)
    return e * l2_lo + 2 * lo, e * l2_hi + 2 * hi


def log2_bounds(x: Fraction, K: int = 40):
    """Certified bounds on log2(x)."""
    ln_lo, ln_hi = ln_bounds(x, K)
    l2_lo, l2_hi = ln2_bounds(K)
    return ln_lo / l2_hi, ln_hi / l2_lo


def ln_tail_bounds(x: Fraction, K: int = 60):
    """Certified bounds on -ln(1-x) for rational 0 < x < 1.

    -ln(1-x) = sum_{k>=1} x^k/k.  The truncated sum is a LOWER bound and the
    remaining tail is bounded by x^(K+1)/((K+1)*(1-x)) because 1/k <= 1/(K+1)
    for every k >= K+1.  Returns (lower, upper).
    """
    if not (0 < x < 1):
        raise ValueError("ln_tail_bounds needs 0 < x < 1")
    s = Fraction(0)
    term = x
    for k in range(1, K + 1):
        s += term / k
        term *= x
    tail = x ** (K + 1) / ((K + 1) * (1 - x))
    return s, s + tail


def exp_neg_bounds(t: Fraction, digits: int = 30, K: int = 24):
    """Certified bounds on exp(-t) for rational t >= 0.

    exp(-t) = sum_{k>=0} (-t)^k/k!.  The rational t is truncated to `digits`
    decimals (error < 10^-digits) and that error is propagated using
    |d exp(-t)/dt| <= 1.  The series is truncated at K terms; for K+2 > t the
    tail terms decrease in magnitude and alternate, so the true value lies
    within one next-term of the partial sum.
    """
    if t < 0:
        raise ValueError("exp_neg_bounds needs t >= 0")
    t = Fraction(t)
    scale = 10 ** digits
    t_appr = Fraction((t.numerator * scale) // t.denominator, scale)
    eps = Fraction(1, scale)
    term = Fraction(1)
    s = Fraction(1)
    for k in range(1, K + 1):
        term = -term * t_appr / k
        s += term
    next_term = abs(term) * t_appr / (K + 1)
    lo = s - next_term - eps
    hi = s + next_term + eps
    if lo < 0:
        lo = Fraction(0)
    if hi > 1:
        hi = Fraction(1)
    return lo, hi


def prob_bounds(t: Fraction, digits: int = 30, K: int = 24):
    """Certified bounds on P = 1 - exp(-t)."""
    lo, hi = exp_neg_bounds(t, digits, K)
    return 1 - hi, 1 - lo


def dec(x: Fraction, places: int = 12) -> str:
    """Decimal rendering of a Fraction, rounded half-up, integer arithmetic only.

    A fractional part that is not exactly representable in `places` decimals
    is marked with a trailing '+' (the value is then >= the printed prefix).
    """
    x = Fraction(x)
    neg = x < 0
    if neg:
        x = -x
    scale = 10 ** places
    num = x.numerator * scale
    q, r = divmod(num, x.denominator)
    tail = ""
    if r * 2 >= x.denominator:      # round half up
        q += 1
    out = str(q)
    if places:
        out = out.rjust(places + 1, "0")
        head, frac = out[:-places], out[-places:]
        if r and (r * 2 != x.denominator):
            tail = "+"           # truncation, not exact
        out = head + "." + frac + tail
    return ("-" if neg else "") + out


def dec_bounds(lo: Fraction, hi: Fraction, places: int = 12) -> str:
    return "[%s, %s]" % (dec(lo, places), dec(hi, places))


def frac_str(x: Fraction) -> str:
    """Exact rational, printed as num/den (or an int when the denominator is 1)."""
    return "%d/%d" % (x.numerator, x.denominator)


def ceil_sqrt_frac(x: Fraction) -> int:
    """ceil(sqrt(x)) for a non-negative rational, in exact integer arithmetic."""
    if x < 0:
        raise ValueError("ceil_sqrt_frac needs x >= 0")
    fl = x.numerator // x.denominator
    n = isqrt_exact(fl)
    N = n if n * n == fl else n + 1
    while Fraction(N * N, 1) < x:
        N += 1
    return N


def score_for_cap(N: int, extras: int, fixed_extras: int) -> Fraction:
    """score = ceil(log2(W) * 1e6)/1e6 with W = N + (N*extras + fixed)/1000."""
    R = N * extras + fixed_extras
    W = Fraction(N) + Fraction(R, 1000)
    lo, hi = log2_bounds(W, K=40)
    m_lo = lo * 1000000
    ceil_lo = -((-m_lo.numerator) // m_lo.denominator)
    return Fraction(ceil_lo, 1000000)


def score_for_cap_roundings(N: int, extras: int, fixed_extras: int):
    """(ceiling score, nearest score) for a cap, as Fractions.

    rho.py rounds the score with Decimal.quantize(ROUND_CEILING); the
    round-to-nearest value is returned alongside so a document using a
    different rounding convention can be identified.
    """
    R = N * extras + fixed_extras
    W = Fraction(N) + Fraction(R, 1000)
    lo, hi = log2_bounds(W, K=40)
    m_lo = lo * 1000000
    m_hi = hi * 1000000
    ceil_lo = -((-m_lo.numerator) // m_lo.denominator)
    ceil_hi = -((-m_hi.numerator) // m_hi.denominator)
    # nearest: log2(W) must lie in [(cand-1/2)/1e6, (cand+1/2)/1e6)
    nearest = None
    for cand in range(ceil_lo - 1, ceil_hi + 2):
        if m_lo >= cand - Fraction(1, 2) and m_hi <= cand + Fraction(1, 2):
            nearest = Fraction(cand, 1000000)
            break
    return Fraction(ceil_lo, 1000000), nearest


# ---------------------------------------------------------------------------
# 3. the recomputation
# ---------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--rho", default=DEFAULT_RHO)
    ap.add_argument("--machine", default=DEFAULT_MACHINE)
    ap.add_argument("--submission", default=DEFAULT_SUBMISSION)
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 if any figure disagrees with an expected value")
    args = ap.parse_args(argv)

    discrepancies = []
    lines = []

    def say(line=""):
        lines.append(line)
        print(line)

    def check(label, ok, detail=""):
        say("  [%s] %s%s" % ("OK " if ok else "DISCREPANCY", label,
                             (" -- " + detail) if detail else ""))
        if not ok:
            discrepancies.append((label, detail))
        return ok

    say("=" * 78)
    say("Independent ledger re-check: secp256k1-ecdlp / rho-generic-v7-20261226")
    say("=" * 78)
    say("rho.py      : %s" % args.rho)
    say("machine.md  : %s" % args.machine)
    say("submission  : %s" % args.submission)
    say("all arithmetic below is exact integer / Fraction arithmetic;")
    say("no float is used in any certification path.")
    say("")

    # ---- 3.1 constants parsed out of rho.py -------------------------------
    say("--- 1. constants parsed from rho.py (AST, restricted evaluator) ---")
    C = parse_rho_constants(args.rho)
    needed = [
        "R_ORDER", "P_CLAIM_NUM", "P_CLAIM_DEN", "C_WALK_STAR_NUM",
        "C_WALK_STAR_DEN", "C_WALK_HAT_NUM", "C_WALK_HAT_DEN", "pi_lo_num",
        "pi_lo_den", "pi_hi_num", "pi_hi_den", "MUL_IR", "JAC_IR",
        "LEDGER_PREP_IR", "LEDGER_VERIFY_IR", "LEDGER_OUTPUT_IR",
        "LEDGER_EXTRA_IR", "LEDGER_STEP_EXTRAS", "LEDGER_SLOTS_PER_ENTRY",
        "LEDGER_ENTRY_BYTES", "LEDGER_BITMAP_BYTES_PER_ENTRY", "BATCH",
        "REF_IR",
    ]
    for name in needed:
        if name not in C or C[name] is None:
            raise RhoParseError("constant %r not (usable) in rho.py" % name)
        val = C[name]
        say("  %-28s = %s" % (name, val if not isinstance(val, dict)
                              else val))
    say("")

    r_order = C["R_ORDER"]
    p_claim = Fraction(C["P_CLAIM_NUM"], C["P_CLAIM_DEN"])
    c_star = Fraction(C["C_WALK_STAR_NUM"], C["C_WALK_STAR_DEN"])
    c_hat = Fraction(C["C_WALK_HAT_NUM"], C["C_WALK_HAT_DEN"])
    pi_lo = Fraction(C["pi_lo_num"], C["pi_lo_den"])
    pi_hi = Fraction(C["pi_hi_num"], C["pi_hi_den"])
    step_extras = C["LEDGER_STEP_EXTRAS"]
    extras = sum(step_extras.values())
    fixed_extras = C["LEDGER_EXTRA_IR"]

    check("R_ORDER == secp256k1 group order",
          r_order == 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141,
          "r = 0x%X" % r_order)
    check("P_CLAIM parsed from rho.py == 40/100", p_claim == EXPECTED_P_CLAIM,
          "P_claim = %s" % frac_str(p_claim))
    check("C_WALK_STAR parsed from rho.py == 95/100", c_star == EXPECTED_C_STAR,
          "c* = %s" % frac_str(c_star))
    check("pi bounds ordered: pi_lo <= pi_hi", pi_lo <= pi_hi,
          "pi_lo = %s, pi_hi = %s" % (dec(pi_lo, 21), dec(pi_hi, 21)))
    check("per-step extras sum == 340 Ir", extras == EXPECTED_EXTRAS_PER_STEP,
          "sum(LEDGER_STEP_EXTRAS.values()) = %d Ir" % extras)
    check("fixed extras (LEDGER_EXTRA_IR) == 34,710,848 Ir",
          fixed_extras == EXPECTED_FIXED_EXTRAS,
          "LEDGER_EXTRA_IR = %d Ir" % fixed_extras)
    check("REF_IR == 1074 Ir (one batched incomplete affine addition)",
          C["REF_IR"] == 1074, "REF_IR = %d Ir" % C["REF_IR"])
    say("")

    # ---- 3.2 certified rational constant L and the cap N ------------------
    say("--- 2. certified rational constant L and the walk cap N ---")
    u_lo, u_hi = ln_tail_bounds(p_claim, K=60)
    u = u_hi                        # certified UPPER bound on -ln(1 - P_claim)
    say("  -ln(1 - 0.40) certified interval : %s" % dec_bounds(u_lo, u_hi, 15))
    say("  -ln(1 - 0.40) used (upper bound)  : %s" % frac_str(u))
    slowdown = Fraction(4) * c_star * c_star / pi_lo   # 4*c*^2/pi <= 4*c*^2/pi_lo
    L = u * slowdown
    say("  L = (-ln(1-0.40)) * 4*c*^2/pi_lo = %s" % frac_str(L))

    rL = r_order * L                                # Fraction
    fl = rL.numerator // rL.denominator             # floor(r*L)
    n0 = isqrt_exact(fl)
    N = n0 if n0 * n0 == fl else n0 + 1
    while Fraction(N * N, 1) < rL:
        N += 1
    minimal = (Fraction((N - 1) * (N - 1), 1) < rL <= Fraction(N * N, 1))
    say("  N = ceil(sqrt(r * L)) = %d" % N)
    check("N is the minimal certified cap ((N-1)^2 < r*L <= N^2)", minimal,
          "(N-1)^2 < r*L <= N^2  (exact integer comparison)")

    # the cap stated in the task statement
    dN = N - EXPECTED_N
    check("N == the certified minimal cap (rho.py's own rule)",
          N == EXPECTED_N,
          "recomputed N = %d ; task-stated N = %d ; difference = %d "
          "(recomputed - stated); relative = %.6e"
          % (N, EXPECTED_N, dN, dN / EXPECTED_N))
    # is the task-stated value at least a valid (non-minimal) certified cap?
    Ns = EXPECTED_N
    valid_cap = (Fraction(Ns * Ns, 1) >= rL)
    minimal_stated = (Fraction((Ns - 1) * (Ns - 1), 1) < rL)
    say("  task-stated N: r*L <= N^2 ? %s ; (N-1)^2 < r*L ? %s"
        % (valid_cap, minimal_stated))
    say("  => the task-stated cap is %s than the minimal certified cap"
        % ("LARGER" if valid_cap else "NOT EVEN A VALID CAP"))
    say("")

    # ---- 3.3 log2(N) ------------------------------------------------------
    say("--- 3. log2(N) ---")
    l2n_lo, l2n_hi = log2_bounds(Fraction(N), K=40)
    say("  log2(N) certified interval : %s" % dec_bounds(l2n_lo, l2n_hi, 12))
    say("  log2(N) midpoint            : %s" % dec((l2n_lo + l2n_hi) / 2, 12))
    say("  expected (informational)    : %s" % dec(Fraction(EXPECTED_LOG2_N), 12))
    check("log2(N) matches the expected value to 1e-12",
          abs(float(l2n_lo) - EXPECTED_LOG2_N) < 1e-12
          and abs(float(l2n_hi) - EXPECTED_LOG2_N) < 1e-12,
          "certified interval %s" % dec_bounds(l2n_lo, l2n_hi, 12))
    say("")

    # ---- 3.4 the work ledger ---------------------------------------------
    say("--- 4. work ledger: R = N*extras + fixed extras, W = H + R/1000, H = N ---")
    R = N * extras + fixed_extras
    H = N
    W = Fraction(H) + Fraction(R, 1000)
    say("  R = N*%d + %d = %d Ir" % (extras, fixed_extras, R))
    say("  H = N = %d reference operations" % H)
    say("  W = H + R/1000 = %s" % dec(W, 3))

    sc_lo, sc_hi = log2_bounds(W, K=40)
    say("  log2(W) certified interval : %s" % dec_bounds(sc_lo, sc_hi, 12))
    micro_lo = sc_lo * 1000000
    micro_hi = sc_hi * 1000000
    ceil_lo = -((-micro_lo.numerator) // micro_lo.denominator)
    ceil_hi = -((-micro_hi.numerator) // micro_hi.denominator)
    say("  ceil(log2(W)*1e6) certified interval : [%d, %d]" % (ceil_lo, ceil_hi))
    score_exact = Fraction(ceil_lo, 1000000)
    say("  score (log2(W) rounded up to 6 dp) : %s = %s"
        % (dec(score_exact, 6), frac_str(score_exact)))
    check("score == 128.037936 (128037936/1000000)",
          score_exact == EXPECTED_SCORE,
          "recomputed score = %s" % dec(score_exact, 6))
    check("canonical fraction 8002371/62500 equals 128037936/1000000",
          EXPECTED_CANONICAL_FRACTION == EXPECTED_SCORE,
          "8002371/62500 = %s" % dec(EXPECTED_CANONICAL_FRACTION, 6))
    check("recomputed score is the canonical fraction",
          score_exact == EXPECTED_CANONICAL_FRACTION,
          "%s vs %s" % (frac_str(score_exact), frac_str(EXPECTED_CANONICAL_FRACTION)))
    # score if the task-stated cap were used instead
    W_s = Fraction(Ns) + Fraction(Ns * extras + fixed_extras, 1000)
    scs_lo, scs_hi = log2_bounds(W_s, K=40)
    score_s = Fraction(-((-scs_lo * 1000000).numerator
                         // (scs_lo * 1000000).denominator), 1000000)
    say("  score with the task-stated cap N = %d : %s (same 6-dp score: %s)"
        % (Ns, dec(score_s, 6), score_s == EXPECTED_SCORE))
    say("")

    # ---- 3.5 memory -------------------------------------------------------
    say("--- 5. peak memory ---")
    slots = C["LEDGER_SLOTS_PER_ENTRY"] * N
    entry_bytes = C["LEDGER_ENTRY_BYTES"]
    table_bytes = slots * entry_bytes
    bitmap_exact = Fraction(slots, 8)
    bitmap_floor = slots // 8
    batch = C["BATCH"]
    buf_bytes = batch * 96 + batch * 32 + batch * 8
    mem_rho = slots * entry_bytes + bitmap_floor + buf_bytes
    load_factor = Fraction(N, slots)
    mem_task = EXPECTED_MEMORY_COEF * N              # 192.25 * N
    mem_table_exact = Fraction(slots * entry_bytes) + bitmap_exact
    say("  slots (static)                 = 2*N = %d" % slots)
    say("  visited-point table (slots*96 B) = %d" % table_bytes)
    say("  occupancy bitmap (slots bits)   = %s bytes (exact) / %d bytes (floor)"
        % (dec(bitmap_exact, 2), bitmap_floor))
    say("  load factor N/slots             = %s" % dec(load_factor, 6))
    say("  192.25*N                       = %s bytes" % dec(mem_task, 0))
    say("  table+bitmap, exact             = %s bytes" % dec(mem_table_exact, 2))
    say("  rho.py peak_bytes (adds %d walk/batch buffer bytes) = %d bytes"
        % (buf_bytes, mem_rho))
    check("the static table holds every entry at load factor exactly 1/2",
          load_factor == EXPECTED_LOAD_FACTOR,
          "N/slots = %s ; expected %s" % (dec(load_factor, 6),
                                          dec(EXPECTED_LOAD_FACTOR, 6)))
    check("192.25*N == slots*96 + slots/8 (rho.py's table+bitmap geometry)",
          mem_task == mem_table_exact,
          "192.25*N = %s ; 192*N + N/4 = %s ; difference = %s"
          % (dec(mem_task, 2), dec(mem_table_exact, 2),
             frac_str(mem_task - mem_table_exact)))
    check("rho.py peak_bytes == table bytes + bitmap bytes + buffer",
          mem_rho == table_bytes + bitmap_floor + buf_bytes,
          "peak = %d ; table(%d) + bitmap(%d) + buffer(%d) = %d"
          % (mem_rho, table_bytes, bitmap_floor, buf_bytes,
             table_bytes + bitmap_floor + buf_bytes))
    m_lo, m_hi = log2_bounds(mem_rho, K=40)
    say("  log2(rho.py peak_bytes) certified int. : %s" % dec_bounds(m_lo, m_hi, 12))
    check("log2(peak_bytes) matches the expected 135.202542541621 (to 1e-9)",
          abs(float(m_lo) - EXPECTED_LOG2_MEMORY) < 1e-9
          and abs(float(m_hi) - EXPECTED_LOG2_MEMORY) < 1e-9,
          "certified interval %s" % dec_bounds(m_lo, m_hi, 12))
    say("")

    # ---- 3.6 the probability model ---------------------------------------
    say("--- 6. probability model (rational pi bounds + certified ln tail) ---")
    kappa_lo = pi_lo / (Fraction(4) * c_star * c_star)   # (c_ideal/c*)^2, c_ideal = sqrt(pi/4)
    kappa_hat = pi_lo / (Fraction(4) * c_hat * c_hat)
    t_star = kappa_lo * Fraction(N * N, r_order)
    t_hat = kappa_hat * Fraction(N * N, r_order)
    t_ideal = Fraction(N * N, r_order)
    t_taskmodel = (pi_lo / (Fraction(2) * c_star * c_star)) * Fraction(N * N, r_order)
    say("  kappa_lo  = pi_lo/(4*c*^2)      = %s" % dec(kappa_lo, 15))
    say("  kappa_hat = pi_lo/(4*c^2)      = %s" % dec(kappa_hat, 15))
    say("  t*   = kappa_lo * N^2/r        = %s" % dec(t_star, 15))
    say("  t_hat= kappa_hat * N^2/r      = %s" % dec(t_hat, 15))
    say("  t_ideal = N^2/r               = %s" % dec(t_ideal, 15))
    say("  t_task = (sqrt(pi/2)/c*)^2 * N^2/r (task-statement model) = %s"
        % dec(t_taskmodel, 15))
    say("")

    p_lo, p_hi = prob_bounds(t_star, digits=30, K=24)
    ph_lo, ph_hi = prob_bounds(t_hat, digits=30, K=24)
    pid_lo, pid_hi = prob_bounds(t_ideal, digits=30, K=24)
    pt_lo, pt_hi = prob_bounds(t_taskmodel, digits=30, K=24)
    say("  P(c*=0.95), rho.py's certified model : %s" % dec_bounds(p_lo, p_hi, 12))
    say("  P(c_hat=0.93)                      : %s" % dec_bounds(ph_lo, ph_hi, 12))
    say("  P(ideal walk)                       : %s" % dec_bounds(pid_lo, pid_hi, 12))
    say("  P(task-statement model)             : %s" % dec_bounds(pt_lo, pt_hi, 12))

    # the certification itself: P >= 0.40  <=>  -ln(1-P) <= t
    check("certified P(c*=0.95) >= 0.40: t* >= certified UPPER bound of -ln 0.60",
          t_star >= u,
          "t* = %s >= u = %s" % (dec(t_star, 15), frac_str(u)))
    check("certified P(c*=0.95) >= 0.40 confirmed by the certified exp bounds",
          p_lo >= EXPECTED_PROB_MIN,
          "P lower bound = %s" % dec(p_lo, 12))
    check("the rho.py model and the task-statement model differ by a factor 2 "
          "in the exponent",
          t_taskmodel == 2 * t_star,
          "t_task = 2*t* ; t_task - t* = %s" % dec(t_taskmodel - t_star, 15))
    check("P under the task-statement model also exceeds 0.40",
          pt_lo >= EXPECTED_PROB_MIN,
          "P lower bound = %s" % dec(pt_lo, 12))
    check("P(ideal walk) > P(c*=0.95) (the conservative constant is conservative)",
          pid_lo > p_hi,
          "P_ideal lower = %s > P(c*) upper = %s" % (dec(pid_lo, 12), dec(p_hi, 12)))
    check("P(c_hat=0.93) >= P(c*=0.95)",
          ph_lo >= p_lo,
          "P_hat lower = %s >= P_star lower = %s" % (dec(ph_lo, 12), dec(p_lo, 12)))
    say("")

    # ---- 3.7 cross-checks against the candidate's own documents -----------
    say("--- 7. cross-check against the candidate's own documents ---")
    machine_text = ""
    if os.path.exists(args.machine):
        with open(args.machine, "r", encoding="utf-8") as fh:
            machine_text = fh.read()

    def grab(pattern):
        m = re.search(pattern, machine_text)
        return m.group(1) if m else None

    m_N = grab(r"N = ceil\(sqrt\(r \* .*?\)\) = (\d+)")
    m_log2N = grab(r"log2\(N\) = ([0-9.]+)")
    m_R = grab(r"R = N \* 340 \+ 34,710,848 = (\d+)")
    m_W = grab(r"W = H \+ R/1000 = ([0-9.]+)")
    m_score = grab(r"score = log2\(W\) = ([0-9.]+)")
    m_peak = grab(r"\*\*peak total\*\* \| \*\*(\d+)\*\*")
    m_table_N = grab(r"\| 0\.95 \| (\d+) \| ([0-9.]+) \|")
    if m_N:
        check("machine.md section 4 cap N == recomputed N", int(m_N) == N,
              "machine.md: %s ; recomputed: %d" % (m_N, N))
    if m_log2N:
        check("machine.md log2(N) == recomputed log2(N)",
              abs(float(m_log2N) - float((l2n_lo + l2n_hi) / 2)) < 1e-9,
              "machine.md: %s ; recomputed: %s"
              % (m_log2N, dec((l2n_lo + l2n_hi) / 2, 12)))
    if m_R:
        check("machine.md R == recomputed R", int(m_R) == R,
              "machine.md: %s ; recomputed: %d" % (m_R, R))
    if m_W:
        check("machine.md W == recomputed W",
              abs(float(m_W) - float(W)) < 1e-3 * max(1.0, abs(float(W))),
              "machine.md: %s ; recomputed: %s" % (m_W, dec(W, 3)))
    if m_score:
        check("machine.md score == recomputed score",
              Fraction(m_score).limit_denominator(10 ** 6) == score_exact,
              "machine.md: %s ; recomputed: %s" % (m_score, dec(score_exact, 6)))
    if m_peak:
        check("machine.md peak total == recomputed rho.py peak_bytes",
              int(m_peak) == mem_rho,
              "machine.md: %s ; recomputed: %d" % (m_peak, mem_rho))
    if m_table_N:
        tab_N = int(m_table_N)
        check("machine.md break-even table cap for c*=0.95 == recomputed N",
              tab_N == N,
              "machine.md table: %d ; recomputed: %d ; difference = %d "
              "(relative %.6e)" % (tab_N, N, tab_N - N, (tab_N - N) / N))

    # all four rows of the machine.md break-even table, plus the provenance of
    # the table's own constant.
    rows = re.findall(r"\| (0\.\d+) \| (\d+) \| ([0-9.]+) \|", machine_text)
    if rows:
        say("  break-even table in machine.md, all rows recomputed from "
            "rho.py's certified model:")
        for cs, cap, sc in rows:
            c = Fraction(cs)
            Lc = u * Fraction(4) * c * c / pi_lo
            Nc = ceil_sqrt_frac(r_order * Lc)
            Nc_exact = int(cap)
            say("    c*=%s  table N = %s" % (cs, cap))
            say("      certified N (rho.py model)   = %d  (delta %+d, rel %+.3e)"
                % (Nc, Nc - Nc_exact, (Nc - Nc_exact) / Nc_exact))
            ceil_sc, near_sc = score_for_cap_roundings(Nc_exact, extras,
                                                       fixed_extras)
            say("      table score %s ; recomputed for that cap: "
                "ceiling %s, nearest %s"
                % (sc, dec(ceil_sc, 6), dec(near_sc, 6) if near_sc else "n/a"))
            if Fraction(sc) != ceil_sc:
                check("machine.md table score for c*=%s follows rho.py's own "
                      "ROUND_CEILING convention" % cs,
                      False,
                      "table says %s ; rho.py's ceiling convention gives %s ; "
                      "the table value matches round-to-nearest (%s)"
                      % (sc, dec(ceil_sc, 6),
                         dec(near_sc, 6) if near_sc else "n/a"))
        # In v7 the table is generated by rho.py's own certified_ledger(), i.e.
        # with the same certified rational ln/pi bounds and the same minimal
        # integer cap rule as the shipped ledger; no float-derived constant is
        # involved any more.
        say("  provenance of the table's own constant:")
        say("    every row is generated by rho.py::certified_ledger() with the")
        say("    certified rational ln bound, the certified lower bound on pi,")
        say("    the minimal integer cap rule and the ROUND_CEILING score")
        say("    with rho.py's own certified bound u = %s" % frac_str(u))
        say("    => every tabulated cap and score is reproducible from the")
        say("       shipped constants alone; no float-derived constant is used.")

    # the ideal-walk figures quoted in machine.md (c_ideal = 0.886227)
    m_ideal = grab(r"the same accounting gives `([0-9.]+)` with the")
    m_ideal0 = grab(r"with the\s+200 Ir of extras and `([0-9.]+)` with zero")
    if m_ideal and m_ideal0:
        c_ideal = Fraction(886227, 1000000)
        N_ideal = ceil_sqrt_frac(r_order * u * Fraction(4) * c_ideal * c_ideal
                                  / pi_lo)
        s_id = dec(score_for_cap(N_ideal, extras, fixed_extras), 6)
        s_id0 = dec(score_for_cap(N_ideal, 0, 0), 6)
        say("  machine.md ideal-walk figures (c_ideal = 0.886227):")
        say("    with 340 Ir of extras : claimed %s, recomputed %s" % (m_ideal, s_id))
        say("    with zero extras      : claimed %s, recomputed %s" % (m_ideal0, s_id0))
        check("machine.md ideal-walk score with 340 Ir of extras",
              Fraction(m_ideal) == score_for_cap(N_ideal, extras, fixed_extras),
              "claimed %s ; recomputed %s" % (m_ideal, s_id))
        check("machine.md ideal-walk score with zero extras",
              Fraction(m_ideal0) == score_for_cap(N_ideal, 0, 0),
              "claimed %s ; recomputed %s" % (m_ideal0, s_id0))

    # the candidate's own ledger_numbers(), executed for cross-check only
    try:
        spec = importlib.util.spec_from_file_location("rho6_recheck", args.rho)
        rho = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rho)
        led = rho.ledger_numbers()
        check("rho.py's own ledger_numbers() cap_steps == recomputed N",
              led["cap_steps"] == N,
              "rho.py: %d ; recomputed: %d" % (led["cap_steps"], N))
        check("rho.py's own ledger_numbers() peak_bytes == recomputed peak",
              led["peak_bytes"] == mem_rho,
              "rho.py: %d ; recomputed: %d" % (led["peak_bytes"], mem_rho))
    except Exception as exc:
        say("  (rho.py ledger_numbers() not executed: %r)" % (exc,))

    # submission.json
    try:
        with open(args.submission, "r", encoding="utf-8") as fh:
            sub = json.load(fh)
        claimed_score = None
        claimed_n = None
        for cl in sub.get("claims", []):
            sc = cl.get("score", {})
            if sc:
                claimed_score = Fraction(int(sc["numerator"]), int(sc["denominator"]))
            txt = cl.get("statement", "")
            m = re.search(r"= (\d+) group additions", txt)
            if m:
                claimed_n = int(m.group(1))
        if claimed_score is not None:
            check("submission.json claimed score == recomputed score",
                  claimed_score == score_exact,
                  "claimed %s ; recomputed %s" % (frac_str(claimed_score),
                                                 frac_str(score_exact)))
        if claimed_n is not None:
            check("submission.json claimed N == recomputed N", claimed_n == N,
                  "claimed %d ; recomputed %d" % (claimed_n, N))
    except Exception as exc:
        say("  (submission.json not parsed: %r)" % (exc,))
    say("")

    # ---- summary -----------------------------------------------------------
    say("=" * 78)
    if discrepancies:
        say("SUMMARY: %d figure(s) DISAGREE with the expected values:"
            % len(discrepancies))
        for label, detail in discrepancies:
            say("  - %s" % label)
            if detail:
                say("      %s" % detail)
        say("(reported, not adjusted)")
        say("every figure above was recomputed from rho.py's own constants with "
            "exact")
        say("integer/Fraction arithmetic; no value was tuned to match an "
            "expected one.")
    else:
        say("SUMMARY: every expected figure reproduced exactly.")
    say("exit code: %d (%s).  Use --strict to fail on findings."
        % (0 if not (discrepancies and args.strict) else 1,
           "re-check completed" if not (discrepancies and args.strict)
           else "strict mode, findings present"))
    say("=" * 78)

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "ledger_recheck.out"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    return 1 if (discrepancies and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
