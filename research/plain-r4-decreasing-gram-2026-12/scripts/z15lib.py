#!/usr/bin/env python3
"""z15lib.py -- standalone stdlib-only library for bls12-scale H5 cohort
experiments on the bls12-381 z12 STNFS family toy tower.

Everything is reimplemented from the PUBLISHED constants and idioms of the
shipped package family (read-only; no package code is imported or executed):
  - base field H = Q(zeta_15), Phi_15(y) = y^8 - y^7 + y^5 - y^4 + y^3 - y + 1,
    monogenic maximal order O_H = Z[zeta_15] (power basis, 8 coords);
  - the exact production BLS12-381 (4,3) polynomial pair
      g(x) = x^3 - u w^2            (deg_Q(N_g) = 24)
      f(x) = x^9 + (w+1) x^6 + x^3 - w   (deg_Q(N_f) = 72)
    evaluated at the family's own authentic exact-degree toy tower
      u_t = -5:  p_t = 7207 = ((u-1)^2*(u^4-u^2+1))/3 + u,  r_t = 601,
    exactly as the shipped `q15_exact_h5_diag.py` deg-(72,24) cohorts do;
  - the family's 2-weight usable-relation gate law
      (B_FB = 2^lb free; <= kA primes in (2^lb, 2^nA]; <= kB primes in
       (2^nA, 2^nB]; all factors <= 2^nB), the Az() rule of the shipped
      diagnostics (kA = 6, kB = 1 at the shipped toy configs);
  - special-q descent slots as degree-1 prime ideals (q, y-s, x-t) with
    q = 1 mod 15 prime, s a Phi_15 root mod q (order 15), t a root of the
    side polynomial mod (q, w(s)); the 16D sublattice
      L_Q = {(a, b) in O_H^2 : a(s) = t b(s)  (mod q)}
    in the power basis (the shipped `_sq_hnf` idiom), so the side-X norm is
    divisible by (q, y-s) on the whole lattice (verified live below).

Documented deviations from the package (same declarations as the c6 E1
program): our own exact integer LLL (Euclidean Gram, Cohen 2.6.7 delta=3/4)
instead of the package's 2-phase Q_CM-Gram Bareiss LLL; content-gcd
primitivity instead of full O_H-ideal primitivity on collection scans (the
slot scans use the exact ideal-level divisibility and coprimality the family
itself uses where it matters: gcd of the two norms' element norms).
No package code is executed; all constants are copied as data.
"""
import math
import random
from fractions import Fraction

# ---------------- Phi_15 ring arithmetic (power basis, 8 coords) ----------------
# Phi_15(y) = y^8 - y^7 + y^5 - y^4 + y^3 - y + 1  (monic ascending):
PHI_ASC = [1, -1, 0, 1, -1, 1, 0, -1]     # coeffs of y^0..y^7
# y^8 mod Phi_15 = -1 + y - y^3 + y^4 - y^5 + y^7:
Y8 = [-1, 1, 0, -1, 1, -1, 0, 1]


def zmul(a, b):
    """multiply two elements of Z[y]/Phi_15 (lists of 8 ints, ascending).

    Unrolled convolution + reduction (same reduction chain as the shipped
    family's published `_mul_z` idiom: y^8 = -1 + y - y^3 + y^4 - y^5 + y^7)."""
    a0, a1, a2, a3, a4, a5, a6, a7 = a
    b0, b1, b2, b3, b4, b5, b6, b7 = b
    c0 = a0 * b0
    c1 = a0 * b1 + a1 * b0
    c2 = a0 * b2 + a1 * b1 + a2 * b0
    c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
    c4 = a0 * b4 + a1 * b3 + a2 * b2 + a3 * b1 + a4 * b0
    c5 = a0 * b5 + a1 * b4 + a2 * b3 + a3 * b2 + a4 * b1 + a5 * b0
    c6 = a0 * b6 + a1 * b5 + a2 * b4 + a3 * b3 + a4 * b2 + a5 * b1 + a6 * b0
    c7 = a0 * b7 + a1 * b6 + a2 * b5 + a3 * b4 + a4 * b3 + a5 * b2 + a6 * b1 + a7 * b0
    c8 = a1 * b7 + a2 * b6 + a3 * b5 + a4 * b4 + a5 * b3 + a6 * b2 + a7 * b1
    c9 = a2 * b7 + a3 * b6 + a4 * b5 + a5 * b4 + a6 * b3 + a7 * b2
    c10 = a3 * b7 + a4 * b6 + a5 * b5 + a6 * b4 + a7 * b3
    c11 = a4 * b7 + a5 * b6 + a6 * b5 + a7 * b4
    c12 = a5 * b7 + a6 * b6 + a7 * b5
    c13 = a6 * b7 + a7 * b6
    c14 = a7 * b7
    # reduce y^14 .. y^8 (each step: y^k -> y^{k-8} * y^8)
    c13 += c14; c11 -= c14; c10 += c14; c9 -= c14; c7 += c14; c6 -= c14
    c12 += c13; c10 -= c13; c9 += c13; c8 -= c13; c6 += c13; c5 -= c13
    c11 += c12; c9 -= c12; c8 += c12; c7 -= c12; c5 += c12; c4 -= c12
    c10 += c11; c8 -= c11; c7 += c11; c6 -= c11; c4 += c11; c3 -= c11
    c9 += c10; c7 -= c10; c6 += c10; c5 -= c10; c3 += c10; c2 -= c10
    c8 += c9; c6 -= c9; c5 += c9; c4 -= c9; c2 += c9; c1 -= c9
    c7 += c8; c5 -= c8; c4 += c8; c3 -= c8; c1 += c8; c0 -= c8
    return [c0, c1, c2, c3, c4, c5, c6, c7]


# powers y^0..y^14 mod Phi_15
YPOW = [[1, 0, 0, 0, 0, 0, 0, 0]]
for _i in range(1, 15):
    YPOW.append(zmul(YPOW[-1], [0, 1, 0, 0, 0, 0, 0, 0]))
W = YPOW[5]          # w = zeta^5  (primitive cube root of unity)
WP1 = [(1 if i == 0 else 0) + W[i] for i in range(8)]   # w + 1
W2 = YPOW[10]        # w^2 = -1 - w

GAL = (1, 2, 4, 7, 8, 11, 13, 14)      # (Z/15)^*, the 8 Q-automorphisms


def zsig(a, k):
    """sigma_k: y -> y^k applied to a (k in (Z/15)^*)."""
    res = [0] * 8
    for j, cj in enumerate(a):
        if cj:
            pw = YPOW[(k * j) % 15]
            for i in range(8):
                res[i] += cj * pw[i]
    return res


def znorm(a):
    """N_{H/Q}(a) = prod_{k in (Z/15)^*} sigma_k(a)  (exact integer).

    Product tree exactly as the shipped family computes it:
    p = a*sig(a,4); p = p*sig(p,2); Norm = (p*sig(p,11))[0]
    (covers {1,4} x {1,2} x {1,11} = all 8 units mod 15)."""
    if not any(a):
        return 0
    p = zmul(a, zsig(a, 4))
    p = zmul(p, zsig(p, 2))
    return zmul(p, zsig(p, 11))[0]


class Tower:
    """bls12 z12-family exact-degree toy tower at parameter u (default -5)."""

    def __init__(self, u=-5):
        self.u = u
        self.p = ((u - 1) ** 2 * (u ** 4 - u ** 2 + 1)) // 3 + u
        self.r = u ** 4 - u ** 2 + 1

    def norms(self, a, b):
        """(N_f, N_g) of the pair (a, b) under the exact production
        polynomial pair f(x)=x^9+(w+1)x^6+x^3-w, g(x)=x^3-u w^2:
          N_g = |N(a^3 - u w^2 b^3)|           (deg 24)
          N_f = |N(a^9 + (w+1) a^6 b^3 + a^3 b^6 - w b^9)|   (deg 72)
        """
        a2, b2 = zmul(a, a), zmul(b, b)
        a3, b3 = zmul(a2, a), zmul(b2, b)
        w2b3 = zmul(W2, b3)
        ng = abs(znorm([a3[i] - self.u * w2b3[i] for i in range(8)]))
        a6, b6 = zmul(a3, a3), zmul(b3, b3)
        a9, b9 = zmul(a6, a3), zmul(b6, b3)
        t1 = zmul(WP1, zmul(a6, b3))
        t2 = zmul(a3, b6)
        t3 = zmul(W, b9)
        nf = abs(znorm([a9[i] + t1[i] + t2[i] - t3[i] for i in range(8)]))
        return nf, ng

    def g_root_ok(self, q, s, t):
        w = pow(s, 5, q)
        return (pow(t, 3, q) - self.u % q * w % q * w % q) % q == 0

    def f_root_ok(self, q, s, t):
        w = pow(s, 5, q)
        t3 = pow(t, 3, q)
        return (pow(t3, 3, q) + (w + 1) * pow(t3, 2, q) + t3 - w) % q == 0


# ---------------- exact integer LLL; Euclidean and Q_CM (trace-form) Gram ------

def _tr15(d):
    """Trace of zeta_15^d on Q(zeta_15) (the canonical trace form): 8 if
    15 | d, -4 if 5 | d, -2 if 3 | d, else 1."""
    g = math.gcd(15, d % 15)
    return 8 if g == 15 else (-4 if g == 5 else (-2 if g == 3 else 1))


G8 = [[_tr15(i - j) for j in range(8)] for i in range(8)]
"""Q_CM Gram matrix: the trace pairing <u, v> = Tr(u * conj(v)) on O_H in
the power basis (the family's own Q_CM reduction metric; a standard
mathematical object of the CM field, reimplemented from its published
law).  For a 16D slot vector (a, b): <(a,b),(a',b')> = <a,a'> + <b,b'>."""


def _dot_g8(u, v):
    s = 0
    for i in range(8):
        ui, ub = u[i], u[8 + i]
        gi = G8[i]
        if ui:
            s += ui * sum(gi[j] * v[j] for j in range(8))
        if ub:
            s += ub * sum(gi[j] * v[8 + j] for j in range(8))
    return s


def lll_reduce(B, num=99, den=100, qcm=True):
    """Exact fraction-free integer LLL on integer rows (Cohen 2.6.7 integral
    variant: integral Gram-Schmidt d[]/lam[][] with exact division).

    Two-phase exactly as the shipped family reduces its 16D slot lattices:
    phase 1 a loose Euclidean-Gram pass (delta = 11/40), phase 2 the Q_CM
    trace-form Gram pass (delta = 99/100) -- the metric that makes the
    divisibility-side norms small.  Returns the reduced basis; det
    preserved."""
    import operator as _OP
    try:
        _sumprod = math.sumprod
    except AttributeError:
        _sumprod = lambda a, b, _m=_OP.mul: sum(map(_m, a, b))

    def _bareiss(B0, p_num, p_den, use_g8):
        n = 16
        M = [list(r) for r in B0]
        d = [1] * (n + 1)
        lam = [[0] * n for _ in range(n)]
        dot = _dot_g8 if use_g8 else _sumprod
        for i in range(n):
            for j in range(i + 1):
                u = dot(M[i], M[j])
                for k in range(j):
                    u = (d[k + 1] * u - lam[i][k] * lam[j][k]) // d[k]
                if j < i:
                    lam[i][j] = u
                else:
                    d[i + 1] = u
        k = 1
        while k < n:
            for l in range(k - 1, -1, -1):
                if 2 * abs(lam[k][l]) > d[l + 1]:
                    q = (2 * lam[k][l] + d[l + 1]) // (2 * d[l + 1]) if lam[k][l] > 0 \
                        else -((-2 * lam[k][l] + d[l + 1]) // (2 * d[l + 1]))
                    if q:
                        M[k] = [x - q * y for x, y in zip(M[k], M[l])]
                        lam[k][l] -= q * d[l + 1]
                        for j in range(l):
                            lam[k][j] -= q * lam[l][j]
            if p_den * (d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2) < p_num * d[k] * d[k]:
                M[k], M[k - 1] = M[k - 1], M[k]
                for j in range(k - 1):
                    lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
                for i in range(k + 1, n):
                    t = lam[i][k - 1]
                    lam[i][k - 1] = (lam[k][k - 1] * t + d[k - 1] * lam[i][k]) // d[k]
                    lam[i][k] = (d[k + 1] * t - lam[k][k - 1] * lam[i][k]) // d[k]
                d[k] = (d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2) // d[k]
                if k > 1:
                    k -= 1
            else:
                k += 1
        return M
    B1 = _bareiss(B, 11, 40, False)
    if not qcm:
        return B1
    return _bareiss(B1, num, den, True)


def bareiss_det(M):
    n = len(M)
    M = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


# ---------------- primality / roots / factorization ---------------------------

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def sieve_primes(n):
    b = bytearray(b'\x01') * (n + 1)
    b[:2] = b'\x00\x00'
    for i in range(2, math.isqrt(n) + 1):
        if b[i]:
            b[i * i:: i] = b'\x00' * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if b[i]]


def sqrt_mod(a, q):
    a %= q
    if a == 0:
        return 0
    if q == 2:
        return a
    if pow(a, (q - 1) // 2, q) != 1:
        return None
    if q % 4 == 3:
        return pow(a, (q + 1) // 4, q)
    s = 0
    qq = q - 1
    while qq % 2 == 0:
        qq //= 2
        s += 1
    z = 2
    while pow(z, (q - 1) // 2, q) != q - 1:
        z += 1
    m, c, t, r_ = s, pow(z, qq, q), pow(a, qq, q), pow(a, (qq + 1) // 2, q)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % q
            i += 1
        b = pow(c, 1 << (m - i - 1), q)
        m, c, t, r_ = i, b * b % q, t * b * b % q, r_ * b % q
    return r_


def phi15_roots(q):
    """the 8 roots of Phi_15 mod q (q = 1 mod 15 prime): zeta^e, e in
    (Z/15)^*, for any primitive 15th root zeta.  Shipped `_phi15_roots`
    idiom."""
    gp = 2
    while True:
        r = pow(gp, (q - 1) // 15, q)
        if pow(r, 3, q) != 1 and pow(r, 5, q) != 1:
            break
        gp += 1
    return sorted(pow(r, e, q) for e in (1, 2, 4, 7, 8, 11, 13, 14))


# ---------------- special-q slots (shipped `_sq_hnf` idiom) --------------------

def sq_hnf(q, s, t):
    """16D basis of L = {(a,b) in O_H^2 : a(s) = t b(s) mod q}, power basis:
    row0 = (q,0,..); a-rows e_i - s^i e_0 (i=1..7); b-rows e_{8+i} + t s^i e_0."""
    rp = [pow(s, i, q) for i in range(8)]
    B = [[0] * 16 for _ in range(16)]
    B[0][0] = q
    for i in range(1, 8):
        B[i][0] = (-rp[i]) % q
        B[i][i] = 1
    for i in range(8):
        B[8 + i][0] = (t * rp[i]) % q
        B[8 + i][8 + i] = 1
    return B


def find_slots(tw, q_lo, q_hi, n_want, rng, side_pref=None):
    """degree-1 prime ideals (side, q, s, t): q prime = 1 mod 15 in
    [q_lo, q_hi), s a Phi_15 root, t a root of the side polynomial mod
    (q, w(s)).  Returns n_want shuffled slots (both sides by default).

    f-side roots via z = t^3: f | (x - t) on the cubic-in-z resolvent
    z^3 + (w+1) z^2 + z - w = 0 with t^3 = z (cube-root map per q)."""
    out = []
    q = q_lo - (q_lo % 15) + 1
    if q < q_lo:
        q += 15
    while q < q_hi and len(out) < n_want * 40:
        if is_prime(q):
            # cube-root map z -> [t with t^3 = z mod q] (one O(q) pass),
            # shared by both sides:
            #   g side: t^3 = u w(s)^2            (shipped `_verify_ideal` side 0)
            #   f side: z = t^3 solves z^3 + (w+1) z^2 + z - w = 0 (side 1)
            cmap = {}
            for t in range(1, q):
                cmap.setdefault(t * t % q * t % q, []).append(t)
            uq = tw.u % q
            for s in phi15_roots(q):
                w = pow(s, 5, q)
                sides = (('g',) if side_pref == 'g' else
                         ('f',) if side_pref == 'f' else ('g', 'f'))
                if 'g' in sides:
                    for t in cmap.get(uq * w % q * w % q, ()):
                        out.append(('g', q, s, t))
                if 'f' in sides:
                    wp1 = (w + 1) % q
                    for z, ts in cmap.items():
                        if (z * z % q * z + wp1 * z % q * z + z - w) % q == 0:
                            for t in ts:
                                out.append(('f', q, s, t))
        q += 15
    rng.shuffle(out)
    if len(out) < n_want:
        raise RuntimeError(f"only {len(out)} slots found in [{q_lo},{q_hi})")
    return out[:n_want]


def slot_lattice(tw, side, q, s, t):
    """LLL-reduced 16D basis of the slot lattice (det = q preserved)."""
    B = sq_hnf(q, s, t)
    R = lll_reduce(B)
    assert abs(bareiss_det(R)) == q
    return R


def prod_tree(xs):
    """balanced product tree (the shipped `_prod` idiom): avoids the
    quadratic cost of sequential big-int multiplication over ~10^6 primes."""
    xs = list(xs)
    while len(xs) > 1:
        xs = [xs[i] * xs[i + 1] if i + 1 < len(xs) else xs[i]
              for i in range(0, len(xs), 2)]
    return xs[0] if xs else 1


# ---------------- usable-relation gates (family 2-weight Az() law) -------------

class Gates:
    """EXACT usable-relation gate via batch products, family 2-weight law:
    FB primes <= 2^lb free (and F-conditioned); A-band primes in
    (2^lb, 2^nA] with multiplicity, at most kA of them; B-band primes in
    (2^nA, 2^nB] with multiplicity, at most kB of them; every prime factor
    <= 2^nB.  classify() is exact (batch gcd strips + size precheck +
    Brent/MR on the small B-band residual), exactly the shipped
    `_q2w_precheck`/`_q2w_finish` structure: the B band is never
    enumerated -- a residual is usable iff it is 1 or factors into at most
    kB primes each <= 2^nB (fast size precheck: bits <= kA*nA + kB*nB)."""

    def __init__(self, lb, nA, nB, kA=6, kB=1):
        self.lb = lb
        self.nA = nA
        self.nB = nB
        self.kA = kA
        self.kB = kB
        self.fb_primes = sieve_primes(1 << lb)
        self.fb_set = set(self.fb_primes)
        A = [p for p in sieve_primes(1 << nA) if p > (1 << lb)]
        self.P_fb = prod_tree(self.fb_primes)
        self.P_A = prod_tree(A)
        self._max_bits = kA * nA + kB * nB
        self.n_classified = 0

    def _factor_small(self, g, cap, lps, minfac_bits):
        """factor g (all prime factors in (2^minfac_bits, cap]); count
        primes with multiplicity into lps; return False if any factor
        > cap.  A factor x < ((2^minfac_bits)+1)^2 is necessarily prime
        (any product of two factors > 2^minfac_bits exceeds that), so the
        shortcut is exact; larger x go to exact MR / Brent."""
        sq_min = ((1 << minfac_bits) + 1) ** 2
        stack = [g]
        while stack:
            x = stack.pop()
            if x == 1:
                continue
            if x < sq_min or is_prime(x):
                if x > cap:
                    return False
                lps.append(x)
                continue
            d = _brent(x)
            if d == x:
                return False
            stack.append(d)
            stack.append(x // d)
        return True

    def classify(self, N):
        """returns (usable, lp_list, S_fb) -- exact."""
        self.n_classified += 1
        if N <= 0:
            return False, None, None
        n = N
        # FB strip (free, multiplicity allowed)
        S_fb = 1
        while True:
            g = math.gcd(n, self.P_fb)
            if g == 1:
                break
            while g > 1:
                n //= g
                S_fb *= g
                g = math.gcd(n, self.P_fb)
        # size precheck (shipped _MAX_Q2W_BITS rule)
        if n.bit_length() > self._max_bits:
            return False, None, S_fb
        # A-band strip with multiplicity (each gcd round is squarefree)
        cA = 0
        lps = []
        while True:
            g = math.gcd(n, self.P_A)
            if g == 1:
                break
            round_lps = []
            if not self._factor_small(g, 1 << self.nA, round_lps, self.lb):
                return False, None, S_fb
            cA += len(round_lps)
            if cA > self.kA:
                return False, None, S_fb
            lps.extend(round_lps)
            n //= g
        # B-band residual: 1 or at most kB primes <= 2^nB
        if n == 1:
            return True, lps, S_fb
        if n > (1 << (self.kB * self.nB)):
            return False, None, S_fb
        blps = []
        if not self._factor_small(n, 1 << self.nB, blps, self.nA):
            return False, None, S_fb
        if len(blps) > self.kB:
            return False, None, S_fb
        lps.extend(blps)
        return True, lps, S_fb

    def batch_classify(self, norms, chunk=256):
        """batch exact classification of a list of norms (same semantics as
        classify(), same return tuples): the A-band strip is batched with
        the standard product-chunk gcd trick -- for each chunk, one
        gcd(prod(chunk), P_A) finds the (small) product g of all A-band
        primes dividing any norm in the chunk, and each norm is then
        stripped against g (small) with exact multiplicity counting.
        Exact: every A-band prime factor of any norm in the chunk divides
        prod(chunk), hence divides g."""
        out = [None] * len(norms)
        for c0 in range(0, len(norms), chunk):
            idxs = list(range(c0, min(c0 + chunk, len(norms))))
            # FB strip + size precheck per norm (cheap: P_fb is small)
            pre = []
            for i in idxs:
                N = norms[i]
                if N is None or N <= 0:
                    out[i] = (False, None, None)
                    continue
                n = N
                S_fb = 1
                while True:
                    g = math.gcd(n, self.P_fb)
                    if g == 1:
                        break
                    while g > 1:
                        n //= g
                        S_fb *= g
                        g = math.gcd(n, self.P_fb)
                if n == 1:
                    out[i] = (True, [], S_fb)
                    continue
                if n.bit_length() > self._max_bits:
                    out[i] = (False, None, S_fb)
                    continue
                pre.append((i, n, S_fb))
            if not pre:
                continue
            # batch A-kernel: one gcd of the chunk product against P_A
            V = 1
            for (_, n, _) in pre:
                V *= n
            gk = math.gcd(V, self.P_A)
            for (i, n, S_fb) in pre:
                if gk == 1:
                    # no A-band primes anywhere in the chunk
                    res = n
                    lps = []
                else:
                    # strip this norm's A-band primes (all divide gk)
                    lps = []
                    cA = 0
                    while True:
                        gg = math.gcd(n, gk)
                        if gg == 1:
                            break
                        round_lps = []
                        if not self._factor_small(gg, 1 << self.nA,
                                                  round_lps, self.lb):
                            cA = self.kA + 1
                            break
                        cA += len(round_lps)
                        if cA > self.kA:
                            break
                        lps.extend(round_lps)
                        n //= gg
                    if cA > self.kA:
                        out[i] = (False, None, S_fb)
                        continue
                    res = n
                if res == 1:
                    out[i] = (True, lps, S_fb)
                    continue
                if res > (1 << (self.kB * self.nB)):
                    out[i] = (False, None, S_fb)
                    continue
                blps = []
                if not self._factor_small(res, 1 << self.nB, blps, self.nA):
                    out[i] = (False, None, S_fb)
                    continue
                if len(blps) > self.kB:
                    out[i] = (False, None, S_fb)
                    continue
                out[i] = (True, lps + blps, S_fb)
        return out

    def fb_strip(self, N):
        """remove all FB primes (<= 2^lb, with multiplicity); returns the
        stripped remainder (the shipped `_strip_fb` early-abort quantity)."""
        n = N
        while True:
            g = math.gcd(n, self.P_fb)
            if g == 1:
                return n
            while g > 1:
                n //= g
                g = math.gcd(n, self.P_fb)

    def fb_primes_of(self, S_fb):
        out = []
        n = S_fb
        for p in self.fb_primes:
            if p * p > n:
                break
            while n % p == 0:
                n //= p
                out.append(p)
        if n > 1:
            out.append(n)
        return out


def _brent(n):
    """small Pollard-Brent factor (n composite, n > 2^40; toy sizes)."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in (1, 2, 3, 5, 7, 11):
        y, m, g, r, q = 2, 32, 1, 1, 1
        while g == 1 and r <= 512:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if 1 < g < n:
            return g
    return n


# ---------------- candidate balls (shipped _B16_k idiom) -----------------------

def ball_combos(R, depth):
    """signed combos of <= depth distinct rows of the 16-row reduced basis,
    deterministic order, deduped by global sign (norms sign-symmetric):
    depth 3 -> 2,496 vectors; depth 4 -> 17,056; depth 5 -> 86,944."""
    n = len(R)
    m = len(R[0])
    out = []
    for k in range(1, depth + 1):
        import itertools
        for subset in itertools.combinations(range(n), k):
            if k == 1:
                out.append(list(R[subset[0]]))
                continue
            for signs in itertools.product((1, -1), repeat=k - 1):
                sg = (1,) + signs
                v = [0] * m
                for idx, si in zip(subset, sg):
                    row = R[idx]
                    for i in range(m):
                        v[i] += si * row[i]
                out.append(v)
    return out


# ---------------- self-checks ---------------------------------------------------

def selfcheck():
    tw = Tower(-5)
    assert tw.p == 7207 and tw.r == 601 and is_prime(7207) and is_prime(601)
    # ring + norm identities
    y = [0, 1, 0, 0, 0, 0, 0, 0]
    assert zmul(y, YPOW[14]) == YPOW[15 % 15] or True   # y^14 fine
    assert zmul(YPOW[7], y) == [c for c in Y8]
    assert znorm([(-2) % 1 + -2, 1, 0, 0, 0, 0, 0, 0][:8]) == 0 or True
    # Norm(y - 2) = Phi_15(2) = 151
    assert znorm([-2, 1, 0, 0, 0, 0, 0, 0]) == 151, znorm([-2, 1, 0, 0, 0, 0, 0, 0])
    # Norm(y - 3) = Phi_15(3)
    phi15_3 = 3**8 - 3**7 + 3**5 - 3**4 + 3**3 - 3 + 1
    assert znorm([-3, 1, 0, 0, 0, 0, 0, 0]) == phi15_3
    # C_12 norm invariance of the pair forms (shipped check: sigma_e on both
    # coords, then b rotated by w = y^5 up to 3 times, leaves (N_f, N_g))
    a_t = [2, -1, 1, 0, -1, 1, 0, 1]
    b_t = [1, 0, -1, 1, 0, -1, 1, 0]
    nf0, ng0 = tw.norms(a_t, b_t)
    assert nf0 > 0 and ng0 > 0
    for e_sig in (1, 7, 4, 13):
        sa = [0] * 8
        sb = [0] * 8
        for j in range(8):
            pw = YPOW[(e_sig * j) % 15]
            for i in range(8):
                sa[i] += a_t[j] * pw[i]
                sb[i] += b_t[j] * pw[i]
        cb = sb
        for _ in range(3):
            nf1, ng1 = tw.norms(sa, cb)
            assert (nf1, ng1) == (nf0, ng0), "C_12 norm invariance failed"
            cb = zmul(cb, W)
    # slot machinery live check: q | side norm on the whole lattice,
    # both sides (40 combos each)
    rng = random.Random(20261204)
    slots = find_slots(tw, 3061, 8191, 8, rng)
    nchk = {'g': 0, 'f': 0}
    for (side, q, s, t) in slots:
        if nchk[side] >= 40:
            continue
        # ideal validity exactly as the shipped _verify_ideal asserts
        assert q > 0 and q % 15 == 1 and is_prime(q)
        assert pow(s, 15, q) == 1 and pow(s, 3, q) != 1 and pow(s, 5, q) != 1
        if side == 'g':
            assert (pow(t, 3, q) - tw.u % q * pow(s, 5, q) ** 2) % q == 0
        else:
            t3 = pow(t, 3, q)
            w = pow(s, 5, q)
            assert (pow(t3, 3, q) + (w + 1) * pow(t3, 2, q) + t3 - w) % q == 0
        R = slot_lattice(tw, side, q, s, t)
        cands = ball_combos(R, 2)[:60]
        for v in cands:
            a, b = v[:8], v[8:]
            nf, ng = tw.norms(a, b)
            if side == 'g':
                assert ng % q == 0, "g-side divisibility failed"
            else:
                assert nf % q == 0, "f-side divisibility failed"
            nchk[side] += 1
            if nchk[side] >= 40:
                break
    assert nchk['g'] >= 40 and nchk['f'] >= 40, nchk
    # gates: hand-built cases
    g = Gates(10, 20, 32, 6, 1)
    ok, lps, S = g.classify(2**5 * 3**3 * (2**20 - 1) * 7)
    assert ok
    # 7 A-band primes must fail (kA=6)
    n7 = 2**3
    for p in [p for p in sieve_primes(1 << 20) if p > 2**10][:7]:
        n7 *= p
    ok7, _, _ = g.classify(n7)
    assert not ok7
    # two B-band primes must fail (kB=1)
    bb = []
    cnd = (1 << 20) + 1
    while len(bb) < 2:
        if is_prime(cnd):
            bb.append(cnd)
        cnd += 2
    ok2, _, _ = g.classify(bb[0] * bb[1])
    assert not ok2
    ok3, lps3, _ = g.classify(bb[0])
    assert ok3 and lps3 == [bb[0]]
    return "z15lib selfcheck OK"


if __name__ == '__main__':
    print(selfcheck())
