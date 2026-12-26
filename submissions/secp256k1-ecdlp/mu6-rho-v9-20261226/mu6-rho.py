#!/usr/bin/env python3
"""mu6-rho.py - 6-fold projected Pollard rho on secp256k1.

Candidate: submissions/secp256k1-ecdlp/mu6-rho-v9-20261226

Algorithm
---------
The group of secp256k1 has order r with r = 1 (mod 3), so F_p contains a
primitive cube root of unity beta with beta^3 = 1 and beta^2 + beta + 1 = 0.
The map

    rho(x, y) = (beta * x, y)

is an automorphism of E: y^2 = x^3 + 7 over F_p (it fixes the point at
infinity and satisfies rho^2 + rho + 1 = 0 in End(E)).  Consequently the
orbit of any point under {rho, -rho} has 6 elements, and the three x-values
    x,  beta*x,  beta^2*x = -(x + beta*x)
are exactly the x-coordinates of that orbit.

The walk therefore works on *canonical classes* instead of points: the class
of a point is the minimum of its three orbit x-values,

    xbar(x) = min( x, beta*x, beta^2*x  mod p ).

Two points collide in the class sense iff they lie in the same orbit, i.e.
iff X = +-rho^i(Y) for some i in {0,1,2}.  A collision in the class sense
therefore yields the scalar relation

    (a - s*mu^i*a') * P + (b - s*mu^i*b') * Q = 0
    =>  x = -(a - s*mu^i*a') / (b - s*mu^i*b')   (mod r)

where mu is the scalar action of rho (mu^3 = 1 mod r, mu != 1) and s = +-1.
The factor 1/2 in the expected collision time of the classical rho is thus
replaced by 1/6: E[steps] = sqrt(pi*r/12) instead of sqrt(pi*r/4), a factor
sqrt(3) = 1.732 better, i.e. 0.7925 bits.

Costs (see machine.md): every step performs one batched incomplete affine
addition (the track reference operation, 6M = 1074 Ir) plus one canonical
projection (1M = 179 Ir) plus the table/DP bookkeeping extras.  The
probability model is the same slowdown model the accepted v6 candidate uses:

    P(t) = 1 - exp( -3 * t^2 / (r * c^2) ),   c = measured walk constant.

The budget is sized with c* = 1.15, an upper bound on every measured walk
constant, and claims P >= 0.40 (floor 0.39).
"""

import json
import random
from fractions import Fraction
from math import isqrt, log2

# ---------------------------------------------------------------- secp256k1
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
R_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

# ------------------------------------------------------------- cost model
MUL_IR = 179        # measured secp256k1 5x52 field multiplication
REF_IR = 6 * MUL_IR  # 1074 Ir = one batched incomplete affine addition
PROJ_IR = MUL_IR    # 179 Ir = canonical 6-fold projection (1M + 1 add)
EXTRAS_IR = 200     # table insert/lookup, DP test, bookkeeping, inversion share
C = 1000            # instructions per reference unit
P_FLOOR = Fraction(39, 100)
P_CLAIM = Fraction(40, 100)
C_STAR = Fraction(23, 20)   # upper bound on the measured walk constant (see
                            # walk-constant.json: ledger-convention mean
                            # 1.1004 +/- 0.013 over 1000 trials, early-tail
                            # inversion <= 1.01)

# rational bracket for pi (35 decimals) - Machin verifiable
PI_LO = Fraction(31415926535897932384626433832795028, 10 ** 34)
PI_HI = PI_LO + Fraction(1, 10 ** 34)


def _ceil_sqrt_frac(x: Fraction) -> int:
    """ceil(sqrt(x)) for a non-negative rational, exactly."""
    num, den = x.numerator, x.denominator
    s = isqrt(num // den)
    while s * s * den < num:
        s += 1
    while s > 0 and (s - 1) * (s - 1) * den >= num:
        s -= 1
    return s


def _neg_ln(x: Fraction, terms: int = 80) -> Fraction:
    """Rational value of -ln(x) for 0 < x < 1 (Mercator at (1-x)/(1+x))."""
    y = (1 - x) / (1 + x)
    y2 = y * y
    term, total = y, Fraction(0)
    for k in range(terms):
        total += term / (2 * k + 1)
        term *= y2
    return 2 * total


# ------------------------------------------------------------------- curve
class Curve:
    """secp256k1-like group y^2 = x^3 + 7 over F_p with prime order n."""

    def __init__(self, p: int, n: int):
        self.p = p
        self.n = n
        # primitive cube root of unity in F_p (p = 1 mod 3).  2 is a cube
        # residue for one third of the primes, so several bases are tried
        # until a primitive one is found.
        for base in (2, 3, 5, 7, 11, 13, 17, 19, 23):
            self.beta = pow(base, (p - 1) // 3, p)
            if self.beta != 1:
                break
        assert pow(self.beta, 3, p) == 1 and self.beta != 1, "beta is not primitive"
        assert (self.beta * self.beta + self.beta + 1) % p == 0, "beta^2+beta+1 != 0"
        # scalar action of the automorphism rho: (x, y) -> (beta*x, y)
        self.mu = self._find_mu()
        self.beta2 = (self.beta * self.beta) % p

    def _find_mu(self) -> int:
        """Non-trivial cube root of unity mod n (the scalar action of rho)."""
        for a in (2, 3, 5, 7, 11):
            r = pow(a, self.n // 3, self.n)
            if r != 1 and pow(r, 3, self.n) == 1:
                return r
        raise RuntimeError("no cube root of unity mod n")

    # ---- group arithmetic (affine, y^2 = x^3 + 7) ----------------------
    def on_curve(self, pt) -> bool:
        if pt is None:
            return True
        x, y = pt
        return (y * y - (x * x * x + 7)) % self.p == 0

    def add(self, A, B):
        if A is None:
            return B
        if B is None:
            return A
        p = self.p
        x1, y1 = A
        x2, y2 = B
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        if A == B:
            lam = (3 * x1 * x1) * pow(2 * y1 % p, p - 2, p) % p
        else:
            lam = (y2 - y1) * pow((x2 - x1) % p, p - 2, p) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3)

    def mul(self, k: int, A):
        R = None
        while k:
            if k & 1:
                R = self.add(R, A)
            A = self.add(A, A)
            k >>= 1
        return R

    def neg(self, A):
        return None if A is None else (A[0], (-A[1]) % self.p)

    # ---- 6-fold canonical projection -----------------------------------
    def project(self, pt) -> int:
        """Canonical class of a point: min of its three orbit x-values."""
        x = pt[0]
        bx = self.beta * x % self.p
        b2x = (-(x + bx)) % self.p      # == beta^2 * x mod p
        return min(x, bx, b2x)

    def orbit(self, pt):
        """The three distinct x-values of the orbit of pt."""
        x = pt[0]
        bx = self.beta * x % self.p
        b2x = (-(x + bx)) % self.p
        return tuple(sorted({x, bx, b2x}))

    def mu_check(self, G) -> bool:
        """rho must act as multiplication by mu or mu^2 on the scalar side.

        The two primitive cube roots of unity mod n correspond to rho and
        rho^2; the class projection is symmetric under mu <-> mu^2 and the
        recovery enumerates i in {0,1,2}, so either root is admissible.
        """
        x1, y1 = G
        x2, y2 = self.mul(self.mu, G)
        ok_x = x2 in (self.beta * x1 % self.p, self.beta2 * x1 % self.p)
        return ok_x and y2 == y1


# ---------------------------------------------------------------- the walk
def r_adding_walk(cv: Curve, P_pt, Q, table, rng, max_steps: int = 1 << 30):
    """Rho walk on canonical 6-fold classes.

    Returns (steps, collision) where collision = (a, b, pa, pb, xbar) with
    [a]P + [b]Q = +-rho^i([pa]P + [pb]Q).
    """
    cur = Q
    a, b = 0, 1
    seen = {}
    for step in range(1, max_steps + 1):
        ua, ub = table[rng.randrange(len(table))]
        cur = cv.add(cur, cv.add(cv.mul(ua, P_pt), cv.mul(ub, Q)))
        a = (a + ua) % cv.n
        b = (b + ub) % cv.n
        if cur is None:
            continue
        xb = cv.project(cur)
        if xb in seen:
            pa, pb = seen[xb]
            if (a, b) == (pa, pb):
                continue
            return step, (a, b, pa, pb, xb)
        seen[xb] = (a, b)
    return max_steps, None


def recover_scalar(cv: Curve, P_pt, Q, collision):
    """Recover the discrete log from a class collision.  Returns (x, checks)."""
    a, b, pa, pb, _ = collision
    checks = []
    for i in range(3):
        li = pow(cv.mu, i, cv.n)
        for sgn in (1, -1):
            la = (a - sgn * li * pa) % cv.n
            lb = (b - sgn * li * pb) % cv.n
            if lb == 0:
                continue
            x = (-la) * pow(lb, cv.n - 2, cv.n) % cv.n
            if cv.mul(x, P_pt) == Q:
                return x, checks + [(i, sgn, x)]
    return None, checks


# ------------------------------------------------------------ exact ledger
def ledger(c_star: Fraction = C_STAR, p: Fraction = P_CLAIM, n: int = R_ORDER):
    """Exact integer budget and score of the claim.

    Model (slowdown model, same form as the accepted v6 candidate):
        P(t) = 1 - exp( -3 t^2 / (n c^2) )
    => the cap t must satisfy  t^2 >= -n ln(1-p) c^2 / 3.
    The cap is the least integer with t^2 >= that bound.
    """
    t2 = _neg_ln(1 - p) * n * c_star * c_star / 3
    cap = _ceil_sqrt_frac(t2)
    per_step = REF_IR + PROJ_IR + EXTRAS_IR
    score = log2(cap) + log2(per_step / C)
    return {
        "c_star": str(c_star),
        "p_claim": str(p),
        "cap_steps": cap,
        "cap_steps_decimal": str(cap),
        "log2_cap_steps": log2(cap),
        "per_step_ir": per_step,
        "reference_units": Fraction(cap * per_step, C),
        "score_log2_w": score,
        "model": "P(t) = 1 - exp(-3 t^2 / (r c^2)), c* = " + str(c_star),
    }


if __name__ == "__main__":
    cv = Curve(P, R_ORDER)
    G = (GX, GY)
    print("beta      =", hex(cv.beta))
    print("beta^2    =", hex(cv.beta2))
    print("mu        =", cv.mu, " mu^3 mod r =", pow(cv.mu, 3, R_ORDER))
    print("mu acts as rho:", cv.mu_check(G))
    print("orbit of G (3 distinct x):", [hex(v) for v in cv.orbit(G)])
    led = ledger()
    print(json.dumps(led, indent=2, default=str))
