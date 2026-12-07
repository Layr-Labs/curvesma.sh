#!/usr/bin/env python3
"""
toy_experiment.py -- toy-scale TNFS relation-yield sanity check.

Purpose: validate, at exact/enumerable scale, the smoothness-yield
heuristic that workmodel.py uses at production scale: the probability
that a sieved cell (a, b) yields a relation is estimated by a Dickman
rho product evaluated at the cell's OWN two norms (a Monte Carlo sum
over exact norms -- the same estimator shape as Botrel's H1/H2 pools),
not by rho at a single mean norm.

Toy instance: a genuine special pair of tower shape (2, 2) for the BN
family at seed u = 1, i.e. p = F(1) = 103, r = G(1) = 97 with
F(z) = 36 z^4 + 36 z^3 + 24 z^2 + 6 z + 1 (the BN254 family
polynomial).  Base field Kh = Q(i), h(y) = y^2 + 1, w = i:
    f(x) = w^2 F(x^2 / w) = -36 x^8 - 36 i x^6 + 24 x^4 + 6 i x^2 - 1
    g(x) = x^2 - u w      = x^2 - i
Modulo (p, g): x^2 = i, so x^2 / w = u = 1 and f = w^2 F(1) = -p = 0
in Fp -- the pair is valid (checked in code below).

For a cell (a, b) in Z[i]^2, the two x-resultants
    Nf(a,b) = Res_x(f, a - b x),   Ng(a,b) = Res_x(g, a - b x) = a^2 - i b^2
are Gaussian integers computed EXACTLY (integer arithmetic); the
integer norms are |Nf|^2 and |Ng|^2.  A cell is a "relation" at bound
B if both integer norms are B-smooth.  We enumerate ALL base-primitive
cells with coefficients in [-A, A] for A = 2, 3, 4 and compare the
measured relation yield against the per-cell Dickman prediction
    (1/cells) * sum_cells rho(log2|Nf|^2 / log2 B) * rho(log2|Ng|^2 / log2 B).

What this validates: the Dickman-product estimator, applied per cell
to exact norms, tracks the true two-norm smoothness yield of a
special-pair TNFS sieve at toy scale to within a small factor
(the Murphy-alpha-type residual that workmodel.py carries as an
explicit calibration constant).

What this does NOT validate: the twisted tower / order-4 automorphism,
the fundamental-domain (unit-duplicate) correction, filtering ratios,
block Wiedemann behaviour, the descent, kernel instruction prices, or
anything at production scale.  It is a yield-estimator check only.
"""

import itertools
import math
import sys

# ----------------------------------------------------------------------
# Dickman rho via RK4 on the delay equation (same code as workmodel.py;
# explicit Euler is not accurate enough at these u values).
# ----------------------------------------------------------------------

_RHO_H = 0.0005
_RHO_MAX_U = 12.0
_rho_table = None


def _build_rho_table():
    global _rho_table
    import numpy as np

    n = int(_RHO_MAX_U / _RHO_H) + 1
    rho = np.ones(n)
    h = _RHO_H

    def hist(t):
        if t <= 0.0:
            return 1.0
        x = t / h
        i = int(x)
        if i >= n - 1:
            return float(rho[n - 1])
        frac = x - i
        return float(rho[i] * (1.0 - frac) + rho[i + 1] * frac)

    def deriv(t):
        return -hist(t - 1.0) / t if t > 0.0 else 0.0

    for i in range(n - 1):
        t = i * h
        if t < 1.0:
            rho[i + 1] = 1.0
            continue
        y = rho[i]
        k1 = deriv(t)
        k2 = deriv(t + h / 2.0)
        k3 = deriv(t + h / 2.0)
        k4 = deriv(t + h)
        rho[i + 1] = max(y + h / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4), 0.0)
    _rho_table = rho


def dickman_rho(u):
    if u <= 0:
        return 1.0
    if _rho_table is None:
        _build_rho_table()
    x = u / _RHO_H
    i = int(x)
    if i >= len(_rho_table) - 1:
        return float(_rho_table[-1])
    frac = x - i
    return float(_rho_table[i] * (1 - frac) + _rho_table[i + 1] * frac)


# ----------------------------------------------------------------------
# Gaussian integers as (re, im) pairs; exact resultants.
# ----------------------------------------------------------------------


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gpow(a, n):
    r = (1, 0)
    while n:
        if n & 1:
            r = gmul(r, a)
        a = gmul(a, a)
        n >>= 1
    return r


def gnorm2(a):
    return a[0] * a[0] + a[1] * a[1]


# f coefficients by x-power: {0: -1, 2: 6i, 4: 24, 6: -36i, 8: -36}
F_COEFS = {0: (-1, 0), 2: (0, 6), 4: (24, 0), 6: (0, -36), 8: (-36, 0)}
F_DEG = 8
P_TOY = 103
R_TOY = 97


def resultant_f(a, b):
    total = (0, 0)
    for j, c in F_COEFS.items():
        total = gadd(total, gmul(c, gmul(gpow(a, j), gpow(b, F_DEG - j))))
    return total


def resultant_g(a, b):
    # Res_x(x^2 - i, a - b x) = a^2 - i b^2
    return gadd(gpow(a, 2), gmul((0, -1), gpow(b, 2)))


def is_smooth(n, B):
    if n <= 1:
        return n == 1
    d = 2
    while d * d <= n and d <= B:
        while n % d == 0:
            n //= d
        d += 1 if d == 2 else 2
    return n == 1 or n <= B


def check_pair_validity():
    """f must vanish modulo (p, g): with x^2 = i, f = w^2 F(1) = -p."""
    # Evaluate sum_j coef_j * (i)^(j/2) over even powers j=2k: x^{2k} = i^k
    total = (0, 0)
    for j, c in F_COEFS.items():
        total = gadd(total, gmul(c, gpow((0, 1), j // 2)))
    assert total == (-P_TOY, 0), f"pair validity failed: {total} != {-P_TOY}"
    # Cross-check the resultant formulas against sympy on random cells.
    import random

    import sympy as sp

    x = sp.symbols("x")
    I = sp.I
    f_sp = -36 * x**8 - 36 * I * x**6 + 24 * x**4 + 6 * I * x**2 - 1
    g_sp = x**2 - I
    rng = random.Random(20261207)
    for _ in range(12):
        a = (rng.randint(-3, 3), rng.randint(-3, 3))
        b = (rng.randint(-3, 3), rng.randint(-3, 3))
        if a == (0, 0) or b == (0, 0):
            continue
        lin = (a[0] + a[1] * I) - (b[0] + b[1] * I) * x
        rf = sp.resultant(f_sp, lin, x)
        rg = sp.resultant(g_sp, lin, x)
        assert complex(rf) == complex(*resultant_f(a, b)), "f resultant mismatch"
        assert complex(rg) == complex(*resultant_g(a, b)), "g resultant mismatch"
    print("pair validity: f = -p (mod g) exactly; resultants cross-checked "
          "against sympy on random cells: OK")


def enumerate_cells(A):
    cells = []
    for ar, ai, br, bi in itertools.product(range(-A, A + 1), repeat=4):
        a = (ar, ai)
        b = (br, bi)
        if a == (0, 0) or b == (0, 0):
            continue
        if math.gcd(math.gcd(abs(ar), abs(ai)), math.gcd(abs(br), abs(bi))) > 1:
            continue  # base-primitive cells only
        Nf = gnorm2(resultant_f(a, b))
        Ng = gnorm2(resultant_g(a, b))
        if Nf <= 1 or Ng <= 1:
            continue
        cells.append((Nf, Ng))
    return cells


def main():
    check_pair_validity()
    print()
    print(f"{'A':>2} {'B':>5} {'cells':>6} {'relations':>9} "
          f"{'measured':>10} {'predicted':>10} {'ratio':>6}")
    results = {}
    for A in (2, 3, 4):
        cells = enumerate_cells(A)
        for B in (100, 200, 500, 1000):
            rel = sum(1 for Nf, Ng in cells if is_smooth(Nf, B) and is_smooth(Ng, B))
            lb = math.log2(B)
            pred = sum(
                dickman_rho(math.log2(Nf) / lb) * dickman_rho(math.log2(Ng) / lb)
                for Nf, Ng in cells
            ) / len(cells)
            measured = rel / len(cells)
            ratio = measured / pred if pred > 0 else float("nan")
            results[(A, B)] = (len(cells), rel, measured, pred, ratio)
            print(f"{A:>2} {B:>5} {len(cells):>6} {rel:>9} "
                  f"{measured:>10.5f} {pred:>10.5f} {ratio:>6.2f}")
    print()
    print("Reading: 'predicted' is the per-cell Dickman product averaged "
          "over the exact")
    print("norms of every enumerated cell (the estimator shape used at "
          "production scale).")
    print("Ratios of order 1 (a small Murphy-alpha-type residual) are "
          "the expected")
    print("behaviour; workmodel.py carries that residual as an explicit "
          "calibration")
    print("constant (0.614) fitted to Botrel's production parameters.")
    return results


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
