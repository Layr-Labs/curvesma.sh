"""poisson_stats.py -- exact Poisson statistics for the r4 decreasing-descent cohort.

Pure stdlib.  The r3/early-r4 analysis computed tail sums by adding *log* probabilities
into a linear accumulator (so the tail always returned 0 and the reported 95% confidence
limits were nonsense, e.g. 2.9e13).  This module implements the regularized incomplete
gamma (series for x < a+1, continued fraction otherwise) and derives:

  cdf(k, lam) = P(X <= k),  sf(s, lam) = P(X >= s)
  quantile(s, target): the unique lam with sf(s, lam) = target (sf is decreasing in lam)
  ci(S, M): Garwood / Clopper-Pearson exact 95% interval for the mean of a Poisson count S
            [q(S, 0.025), q(S+1, 0.975)], returned as a ratio to the model total M.
  p_le(S, M) = P(X <= S | lam = M)  (one-sided p-value for 'observed <= model')

Validated in the docstring examples below (assert on import is avoided; the analysis script
prints a self-test line).
"""
import math

_EPS = 1e-16
_TINY = 1e-300


def _gser(a, x):
    """Regularized lower incomplete gamma P(a, x) by its series (x < a+1)."""
    if x <= 0.0:
        return 0.0
    ap = a
    s = 1.0 / a
    d = s
    for _ in range(10000):
        ap += 1.0
        d *= x / ap
        s += d
        if abs(d) < abs(s) * _EPS:
            break
    return s * math.exp(-x + a * math.log(x) - math.lgamma(a))


def _gcf(a, x):
    """Regularized upper incomplete gamma Q(a, x) by the Lentz continued fraction (x >= a+1)."""
    b = x + 1.0 - a
    c = 1.0 / _TINY
    d = 1.0 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < _TINY:
            d = _TINY
        c = b + an / c
        if abs(c) < _TINY:
            c = _TINY
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < _EPS:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def cdf(k, lam):
    """P(X <= k) for X ~ Poisson(lam)."""
    if lam <= 0.0:
        return 1.0
    if k < 0:
        return 0.0
    # P(X <= k) = Q(k+1, lam) = 1 - P(k+1, lam)  (integer-shape identity)
    a = k + 1.0
    if lam < a + 1.0:
        return min(1.0, max(0.0, 1.0 - _gser(a, lam)))
    return min(1.0, max(0.0, _gcf(a, lam)))


def sf(s, lam):
    """P(X >= s) for X ~ Poisson(lam)."""
    if s <= 0:
        return 1.0
    return min(1.0, max(0.0, 1.0 - cdf(s - 1, lam)))


def quantile(s, target):
    """The lam with P(X >= s | lam) = target (sf is strictly increasing in lam for s >= 1)."""
    if s <= 0:
        return 0.0
    if not (0.0 < target < 1.0):
        raise ValueError("target must be in (0,1)")
    lo, hi = _TINY, 1.0
    while sf(s, hi) < target:
        lo, hi = hi, hi * 2.0
        if hi > 1e300:
            raise ValueError("quantile did not bracket")
    for _ in range(300):
        mid = 0.5 * (lo + hi)
        if sf(s, mid) < target:
            lo = mid
        else:
            hi = mid
        if hi - lo <= 1e-12 * max(1.0, hi):
            break
    return 0.5 * (lo + hi)


def ci_ratio(S, M, alpha=0.05):
    """Exact central (1-alpha) interval for the Poisson mean of S, as a ratio to M."""
    lo = 0.0 if S == 0 else quantile(S, alpha / 2.0)
    hi = quantile(S + 1, 1.0 - alpha / 2.0)
    return lo / M, hi / M


def p_le(S, M):
    """P(X <= S | lam = M): one-sided p-value against 'the model over-predicts'."""
    return cdf(S, M)


def _betacf(a, b, x):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < _TINY:
        d = _TINY
    d = 1.0 / d
    h = d
    for m in range(1, 10000):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < _TINY:
            d = _TINY
        c = 1.0 + aa / c
        if abs(c) < _TINY:
            c = _TINY
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < _TINY:
            d = _TINY
        c = 1.0 + aa / c
        if abs(c) < _TINY:
            c = _TINY
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < _EPS:
            break
    return h


def betainc(a, b, x):
    """Regularized incomplete beta I_x(a,b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    lbeta = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    front = math.exp(lbeta + a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - front * _betacf(b, a, 1.0 - x) / b


def binom_cdf(k, n, q):
    """P(X <= k) for X ~ Binomial(n, q)."""
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    return betainc(n - k, k + 1.0, 1.0 - q)


def binom_upper(k, n, conf=0.95):
    """Exact one-sided Clopper-Pearson upper confidence bound on q from k successes in n."""
    if k >= n:
        return 1.0
    target = 1.0 - conf
    lo, hi = k / n, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if binom_cdf(k, n, mid) > target:
            lo = mid
        else:
            hi = mid
        if hi - lo <= 1e-14:
            break
    return 0.5 * (lo + hi)


def empty_fraction_yield_lb(n_slots, n_empty, conf=0.95):
    """Distribution-free lower bound on the mean per-slot yield from the empty-slot fraction:
    q = P(a slot is empty); a one-sided Clopper-Pearson upper bound q_up on q gives
    lam_lb = -ln(q_up) (since P(empty) = e^-lam for a Poisson slot; for arbitrary exchangeable
    slots this bounds the mean of -ln P(empty) and hence a lower bound on the mean count when
    counts are nonnegative integers: P(M=0) = e^-lam only under Poisson, so this is reported as
    a Poisson-mean lower bound and labelled as such)."""
    if n_slots <= 0:
        return None
    q_up = binom_upper(n_empty, n_slots, conf)
    if q_up >= 1.0:
        return 0.0
    return -math.log(q_up)


def _selftest():
    # Poisson(4.3): P(X<=1) = e^-4.3 (1+4.3) = 0.0719136...
    assert abs(cdf(1, 4.3) - 0.0719136) < 2e-6, cdf(1, 4.3)
    # Poisson(42.47): P(X<=40) ~ 0.4; CI for S=40 brackets 40
    lo, hi = ci_ratio(40, 42.472733890237386)
    assert 0.6 < lo < 0.75 and 1.25 < hi < 1.45, (lo, hi)
    assert 0.3 < p_le(40, 42.472733890237386) < 0.6
    # binomial sanity: 5/100 -> upper ~0.11; 0/1000 -> upper ~0.003
    assert 0.09 < binom_upper(5, 100) < 0.13, binom_upper(5, 100)
    assert 0.001 < binom_upper(0, 1000) < 0.006, binom_upper(0, 1000)
    return True


SELFTEST_OK = _selftest()
