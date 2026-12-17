"""Self-contained BLS12 curve library and py_ecc v8.0.0 FQ12 interop.

Pure Python 3 stdlib; zero external dependencies required inside Docker.
Implements Fp2, Fp12 = Fp2[w]/(w^6 - xi), PyEccFQ12 = Fp[w]/(w^12 - 2w^6 + 2),
tower isomorphism phi (i = w^6 - 1), G1/G2 arithmetic, and py_ecc-compatible
Optimal Ate pairing for BLS12_u4, BLS12_u-5, and production BLS12-381.
"""
from __future__ import annotations

from typing import List, Optional, Tuple


class Fp2:
    __slots__ = ("c0", "c1", "p", "beta")

    def __init__(self, c0: int, c1: int, p: int, beta: int):
        self.c0 = c0 % p
        self.c1 = c1 % p
        self.p = p
        self.beta = beta

    def __eq__(self, o) -> bool:
        return isinstance(o, Fp2) and self.c0 == o.c0 and self.c1 == o.c1 and self.p == o.p and self.beta == o.beta

    def __hash__(self) -> int:
        return hash((self.c0, self.c1, self.p))

    def is_zero(self) -> bool:
        return self.c0 == 0 and self.c1 == 0

    def __neg__(self) -> "Fp2":
        p = self.p
        return Fp2((-self.c0) % p, (-self.c1) % p, p, self.beta)

    def __add__(self, o) -> "Fp2":
        p = self.p
        if isinstance(o, int):
            return Fp2((self.c0 + o) % p, self.c1, p, self.beta)
        return Fp2((self.c0 + o.c0) % p, (self.c1 + o.c1) % p, p, self.beta)

    def __sub__(self, o) -> "Fp2":
        p = self.p
        if isinstance(o, int):
            return Fp2((self.c0 - o) % p, self.c1, p, self.beta)
        return Fp2((self.c0 - o.c0) % p, (self.c1 - o.c1) % p, p, self.beta)

    def __mul__(self, o) -> "Fp2":
        p, beta = self.p, self.beta
        if isinstance(o, int):
            return Fp2((self.c0 * o) % p, (self.c1 * o) % p, p, beta)
        a0, a1, b0, b1 = self.c0, self.c1, o.c0, o.c1
        return Fp2((a0 * b0 + beta * a1 * b1) % p, (a0 * b1 + a1 * b0) % p, p, beta)

    def sq(self) -> "Fp2":
        p, beta = self.p, self.beta
        a0, a1 = self.c0, self.c1
        return Fp2((a0 * a0 + beta * a1 * a1) % p, (2 * a0 * a1) % p, p, beta)

    def conj(self) -> "Fp2":
        return Fp2(self.c0, (-self.c1) % self.p, self.p, self.beta)

    def norm(self) -> int:
        return (self.c0 * self.c0 - self.beta * self.c1 * self.c1) % self.p

    def inv(self) -> "Fp2":
        n_inv = pow(self.norm(), -1, self.p)
        return Fp2((self.c0 * n_inv) % self.p, (-self.c1 * n_inv) % self.p, self.p, self.beta)

    def __truediv__(self, o: "Fp2") -> "Fp2":
        return self * o.inv()

    def __pow__(self, e: int) -> "Fp2":
        if e < 0:
            return self.inv() ** (-e)
        res = Fp2(1, 0, self.p, self.beta)
        base = self
        while e > 0:
            if e & 1:
                res = res * base
            base = base.sq()
            e >>= 1
        return res


class Fp12:
    """Fp12 = Fp2[w] / (w^6 - xi)."""
    __slots__ = ("c", "p", "beta", "xi")

    def __init__(self, coeffs: List[Fp2], xi: Fp2):
        self.c = coeffs
        self.p = xi.p
        self.beta = xi.beta
        self.xi = xi

    @staticmethod
    def one(xi: Fp2) -> "Fp12":
        z = Fp2(0, 0, xi.p, xi.beta)
        o = Fp2(1, 0, xi.p, xi.beta)
        return Fp12([o, z, z, z, z, z], xi)

    @staticmethod
    def zero(xi: Fp2) -> "Fp12":
        z = Fp2(0, 0, xi.p, xi.beta)
        return Fp12([z, z, z, z, z, z], xi)

    def __eq__(self, o) -> bool:
        return isinstance(o, Fp12) and self.c == o.c and self.xi == o.xi

    def __hash__(self) -> int:
        return hash(tuple(self.c))

    def to_fp_vec(self) -> List[int]:
        out: List[int] = []
        for x in self.c:
            out.append(x.c0)
            out.append(x.c1)
        return out

    def __add__(self, o: "Fp12") -> "Fp12":
        return Fp12([self.c[i] + o.c[i] for i in range(6)], self.xi)

    def __sub__(self, o: "Fp12") -> "Fp12":
        return Fp12([self.c[i] - o.c[i] for i in range(6)], self.xi)

    def __neg__(self) -> "Fp12":
        return Fp12([-x for x in self.c], self.xi)

    def __mul__(self, o: "Fp12") -> "Fp12":
        a, b, xi = self.c, o.c, self.xi
        p, beta = self.p, self.beta
        z = Fp2(0, 0, p, beta)
        res = [z] * 6
        for i in range(6):
            ai = a[i]
            if ai.is_zero():
                continue
            for j in range(6):
                bj = b[j]
                if bj.is_zero():
                    continue
                k = i + j
                prod = ai * bj
                if k >= 6:
                    res[k - 6] = res[k - 6] + prod * xi
                else:
                    res[k] = res[k] + prod
        return Fp12(res, xi)

    def sq(self) -> "Fp12":
        return self * self

    def conj(self) -> "Fp12":
        return Fp12([self.c[i] if i % 2 == 0 else -self.c[i] for i in range(6)], self.xi)

    def frob(self, k: int = 1) -> "Fp12":
        k %= 12
        if k == 0:
            return self
        res = self
        xi_pow = self.xi ** ((self.p - 1) // 6)
        w_frob = [Fp2(1, 0, self.p, self.beta)]
        for _ in range(5):
            w_frob.append(w_frob[-1] * xi_pow)
        for _ in range(k):
            res = Fp12([res.c[j].conj() * w_frob[j] for j in range(6)], self.xi)
        return res

    def inv(self) -> "Fp12":
        c6 = self.conj()
        t = self * c6
        a0, a1, a2 = t.c[0], t.c[2], t.c[4]
        xi = self.xi
        t0 = a0.sq() - a1 * a2 * xi
        t1 = a2.sq() * xi - a0 * a1
        t2 = a1.sq() - a0 * a2
        det = a0 * t0 + xi * (a2 * t1 + a1 * t2)
        dinv = det.inv()
        z = Fp2(0, 0, self.p, self.beta)
        inv_t = Fp12([t0 * dinv, z, t1 * dinv, z, t2 * dinv, z], xi)
        return c6 * inv_t

    def __truediv__(self, o: "Fp12") -> "Fp12":
        return self * o.inv()

    def __pow__(self, e: int) -> "Fp12":
        if e < 0:
            return self.inv() ** (-e)
        res = Fp12.one(self.xi)
        base = self
        while e > 0:
            if e & 1:
                res = res * base
            base = base.sq()
            e >>= 1
        return res

    def pow_fast(self, e: int) -> "Fp12":
        """Exact Karatsuba Fp12 = Fp6[w]/(w^2-v) exponentiation (identical to __pow__)."""
        if e < 0:
            return self.inv().pow_fast(-e)
        p, beta = self.p, self.beta
        x0, x1 = self.xi.c0, self.xi.c1

        def _m2(u, v):
            a0, a1, b0, b1 = u[0], u[1], v[0], v[1]
            return ((a0 * b0 + beta * a1 * b1) % p, (a0 * b1 + a1 * b0) % p)

        def _a2(u, v):
            return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)

        def _s2(u, v):
            return ((u[0] - v[0]) % p, (u[1] - v[1]) % p)

        def _mxi(u):
            return ((u[0] * x0 + beta * u[1] * x1) % p, (u[0] * x1 + u[1] * x0) % p)

        def _m6(a0, a1, a2, b0, b1, b2):
            v0, v1, v2 = _m2(a0, b0), _m2(a1, b1), _m2(a2, b2)
            c0 = _a2(v0, _mxi(_s2(_m2(_a2(a1, a2), _a2(b1, b2)), _a2(v1, v2))))
            c1 = _a2(_s2(_m2(_a2(a0, a1), _a2(b0, b1)), _a2(v0, v1)), _mxi(v2))
            c2 = _a2(_s2(_m2(_a2(a0, a2), _a2(b0, b2)), _a2(v0, v2)), v1)
            return c0, c1, c2

        def _m12(A_r, B_r):
            a00, a01, a02 = A_r[0], A_r[2], A_r[4]
            a10, a11, a12 = A_r[1], A_r[3], A_r[5]
            b00, b01, b02 = B_r[0], B_r[2], B_r[4]
            b10, b11, b12 = B_r[1], B_r[3], B_r[5]
            t0 = _m6(a00, a01, a02, b00, b01, b02)
            t1 = _m6(a10, a11, a12, b10, b11, b12)
            t2 = _m6(_a2(a00, a10), _a2(a01, a11), _a2(a02, a12), _a2(b00, b10), _a2(b01, b11), _a2(b02, b12))
            e0 = _a2(t0[0], _mxi(t1[2]))
            e1 = _a2(t0[1], t1[0])
            e2 = _a2(t0[2], t1[1])
            o0 = _s2(t2[0], _a2(t0[0], t1[0]))
            o1 = _s2(t2[1], _a2(t0[1], t1[1]))
            o2 = _s2(t2[2], _a2(t0[2], t1[2]))
            return [e0, o0, e1, o1, e2, o2]

        R_r = [(1, 0)] + [(0, 0)] * 5
        B_r = [(c.c0, c.c1) for c in self.c]
        while e > 0:
            if e & 1:
                R_r = _m12(R_r, B_r)
            B_r = _m12(B_r, B_r)
            e >>= 1
        return Fp12([Fp2(c0, c1, p, beta) for c0, c1 in R_r], self.xi)


class PyEccFQ12:
    """Exact py_ecc v8.0.0 FQ12 = F_p[w] / (w^12 - 2*w^6 + 2)."""
    __slots__ = ("c", "p")

    def __init__(self, coeffs: List[int], p: int):
        assert len(coeffs) == 12
        self.c = tuple(x % p for x in coeffs)
        self.p = p

    @staticmethod
    def one(p: int) -> "PyEccFQ12":
        return PyEccFQ12([1] + [0] * 11, p)

    def __eq__(self, o) -> bool:
        return isinstance(o, PyEccFQ12) and self.c == o.c and self.p == o.p

    def __add__(self, o: "PyEccFQ12") -> "PyEccFQ12":
        p = self.p
        return PyEccFQ12([(a + b) % p for a, b in zip(self.c, o.c)], p)

    def __sub__(self, o: "PyEccFQ12") -> "PyEccFQ12":
        p = self.p
        return PyEccFQ12([(a - b) % p for a, b in zip(self.c, o.c)], p)

    def __mul__(self, o: "PyEccFQ12") -> "PyEccFQ12":
        p = self.p
        a, b = self.c, o.c
        prod = [0] * 23
        for i in range(12):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(12):
                prod[i + j] += ai * b[j]
        for k in range(22, 11, -1):
            ck = prod[k] % p
            if ck:
                prod[k - 6] += 2 * ck
                prod[k - 12] -= 2 * ck
        return PyEccFQ12([prod[k] % p for k in range(12)], p)

    def sq(self) -> "PyEccFQ12":
        return self * self

    def __pow__(self, e: int) -> "PyEccFQ12":
        if e < 0:
            raise ValueError("Negative exponent not supported in PyEccFQ12.__pow__")
        res = PyEccFQ12.one(self.p)
        base = self
        while e > 0:
            if e & 1:
                res = res * base
            base = base.sq()
            e >>= 1
        return res


def tower_to_pyecc_fq12(x: Fp12) -> PyEccFQ12:
    """Ring isomorphism phi: Fp2[w]/(w^6 - (1+i)) -> Fp[w]/(w^12 - 2w^6 + 2) via i = w^6 - 1."""
    p = x.p
    out = [0] * 12
    for j in range(6):
        a_j, b_j = x.c[j].c0, x.c[j].c1
        out[j] = (a_j - b_j) % p
        out[j + 6] = b_j % p
    return PyEccFQ12(out, p)


def pyecc_fq12_to_tower(y: PyEccFQ12, xi: Fp2) -> Fp12:
    """Inverse ring isomorphism phi^{-1}: py_ecc FQ12 -> tower Fp12."""
    p, beta = xi.p, xi.beta
    coeffs = []
    for j in range(6):
        b_j = y.c[j + 6]
        a_j = (y.c[j] + b_j) % p
        coeffs.append(Fp2(a_j, b_j, p, beta))
    return Fp12(coeffs, xi)


def tower_to_poly_coeffs(x: Fp12) -> List[int]:
    """Ring isomorphism Fp2[w]/(w^6 - (c0 + i)) -> Fp[w]/(w^12 - 2*c0*w^6 + (c0^2 - beta)) via i = w^6 - c0.
    For BLS12-381 (c0 = 1, beta = -1), identical to tower_to_pyecc_fq12(x).c."""
    p = x.p
    c0 = x.xi.c0
    out = [0] * 12
    for j in range(6):
        a_j, b_j = x.c[j].c0, x.c[j].c1
        out[j] = (a_j - c0 * b_j) % p
        out[j + 6] = b_j % p
    return out


def poly_coeffs_to_tower(coeffs: List[int], xi: Fp2) -> Fp12:
    """Inverse of tower_to_poly_coeffs; for BLS12-381 (xi = 1 + i), identical to pyecc_fq12_to_tower."""
    if len(coeffs) != 12:
        raise ValueError("Fp12 polynomial representation requires exactly 12 coefficients")
    p, beta, c0 = xi.p, xi.beta, xi.c0
    out = []
    for j in range(6):
        b_j = coeffs[j + 6] % p
        a_j = (coeffs[j] + c0 * b_j) % p
        out.append(Fp2(a_j, b_j, p, beta))
    return Fp12(out, xi)


class CurveSpec:
    def __init__(self, name, u, p, r, h1, b, beta, xi_coeffs, twist_type, P, Q_fp2):
        self.name = name
        self.u = u
        self.p = p
        self.r = r
        self.h1 = h1
        self.b = b
        self.beta = beta
        self.xi = Fp2(xi_coeffs[0], xi_coeffs[1], p, beta)
        self.twist_type = twist_type
        self.b2 = (Fp2(b, 0, p, beta) / self.xi) if twist_type == "D" else (Fp2(b, 0, p, beta) * self.xi)
        self.P = (P[0] % p, P[1] % p)
        self.Q = (Fp2(Q_fp2[0][0], Q_fp2[0][1], p, beta), Fp2(Q_fp2[1][0], Q_fp2[1][1], p, beta))
        self.hard_exp = (pow(p, 4) - pow(p, 2) + 1) // r

    def is_on_e1(self, P) -> bool:
        if P is None:
            return True
        x, y = P
        return (
            isinstance(x, int)
            and isinstance(y, int)
            and 0 <= x < self.p
            and 0 <= y < self.p
            and (y * y - (x * x * x + self.b)) % self.p == 0
        )

    def add1(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        p = self.p
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2:
            if (y1 + y2) % p == 0:
                return None
            lam = (3 * x1 * x1 * pow(2 * y1, -1, p)) % p
        else:
            lam = ((y2 - y1) * pow((x2 - x1) % p, -1, p)) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3)

    def neg1(self, P):
        return None if P is None else (P[0], (-P[1]) % self.p)

    def mul1(self, k: int, P):
        if k < 0:
            return self.mul1(-k, self.neg1(P))
        res = None
        base = P
        while k > 0:
            if k & 1:
                res = self.add1(res, base)
            base = self.add1(base, base)
            k >>= 1
        return res

    def is_on_e2(self, Q) -> bool:
        if Q is None:
            return True
        x, y = Q
        return y.sq() == x * x * x + self.b2

    def add2(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2:
            if (y1 + y2).is_zero():
                return None
            lam = (x1.sq() * 3) / (y1 * 2)
        else:
            lam = (y2 - y1) / (x2 - x1)
        x3 = lam.sq() - x1 - x2
        y3 = lam * (x1 - x3) - y1
        return (x3, y3)

    def neg2(self, Q):
        return None if Q is None else (Q[0], -Q[1])

    def mul2(self, k: int, Q):
        if k < 0:
            return self.mul2(-k, self.neg2(Q))
        res = None
        base = Q
        while k > 0:
            if k & 1:
                res = self.add2(res, base)
            base = self.add2(base, base)
            k >>= 1
        return res

    def _line_e2_at_p(self, T, R, P) -> Tuple[Optional[Tuple[Fp2, Fp2]], Fp12]:
        xP = Fp2(P[0], 0, self.p, self.beta)
        yP = Fp2(P[1], 0, self.p, self.beta)
        z = Fp2(0, 0, self.p, self.beta)
        if T is None:
            return R, Fp12.one(self.xi)
        if R is None:
            return T, Fp12.one(self.xi)
        x1, y1 = T
        x2, y2 = R
        if x1 == x2 and (y1 + y2).is_zero():
            if self.twist_type == "D":
                return None, Fp12([xP, z, -x1, z, z, z], self.xi)
            return None, Fp12([xP, z, z, z, -(x1 / self.xi), z], self.xi)
        if x1 == x2:
            lam = (x1.sq() * 3) / (y1 * 2)
        else:
            lam = (y2 - y1) / (x2 - x1)
        x3 = lam.sq() - x1 - x2
        y3 = lam * (x1 - x3) - y1
        if self.twist_type == "D":
            val = Fp12([yP, -(lam * xP), z, lam * x1 - y1, z, z], self.xi)
        else:
            xinv = self.xi.inv()
            val = Fp12([yP, z, z, (lam * x1 - y1) * xinv, z, -(lam * xP) * xinv], self.xi)
        return (x3, y3), val

    def final_exponentiation(self, f: Fp12) -> Fp12:
        f1 = f.conj() / f
        f2 = f1.frob(2) * f1
        return f2.pow_fast(self.hard_exp)

    def pairing_pyecc_compat(self, P, Q) -> Fp12:
        """Optimal Ate pairing matching py_ecc v8.0.0 pairing(Q, P, final_exponentiate=True):
        uses positive loop count |u| with no extra sign inversion for u < 0."""
        if P is None or Q is None:
            return Fp12.one(self.xi)
        m = abs(self.u)
        T = Q
        f = Fp12.one(self.xi)
        for bit in bin(m)[3:]:
            T, lval = self._line_e2_at_p(T, T, P)
            f = f.sq() * lval
            if bit == "1":
                T, lval = self._line_e2_at_p(T, Q, P)
                f = f * lval
        return self.final_exponentiation(f)


CURVES = {
    "BLS12_u4": CurveSpec(
        "BLS12_u4", 4, 727, 241, 3, 7, 726, [2, 1], "D",
        (189, 308), ((333, 537), (721, 545)),
    ),
    "BLS12_u-5": CurveSpec(
        "BLS12_u-5", -5, 7207, 601, 12, 1, 7206, [3, 1], "M",
        (455, 5761), ((3120, 6636), (3183, 461)),
    ),
    "BLS12_381": CurveSpec(
        "BLS12_381",
        -0xd201000000010000,
        0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab,
        0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001,
        0x396c8c005555e1568c00aaab0000aaab,
        4,
        0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaaa,
        [1, 1],
        "M",
        (
            0x17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb,
            0x08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1,
        ),
        (
            (
                0x024aa2b2f08f0a91260805272dc51051c6e47ad4fa403b02b4510b647ae3d1770bac0326a805bbefd48056c8c121bdb8,
                0x13e02b6052719f607dacd3a088274f65596bd0d09920b61ab5da61bbdc7f5049334cf11213945d57e5ac7d055d042b7e,
            ),
            (
                0x0ce5d527727d6e118cc9cdc6da2e351aadfd9baa8cbdd3a76d429a695160d12c923ac9cc3baca289e193548608b82801,
                0x0606c4a02ea734cc32acd2b02bc28b99cb3e287e85a763af267492ab572e99ab3f370d275cec1da1aaa9075ff05f79be,
            ),
        ),
    ),
}


def pairing_pyecc_v8_reference(Q, P) -> PyEccFQ12:
    """Bit-exact reproduction of py_ecc v8.0.0 optimized_bls12_381.pairing(Q, P, final_exponentiate=True)."""
    C = CURVES["BLS12_381"]
    p = C.p
    if P is None or Q is None:
        return PyEccFQ12.one(p)

    def fp_to_fq12(v: int) -> PyEccFQ12:
        return PyEccFQ12([v % p] + [0] * 11, p)

    def fp2_to_fq12(v: Fp2) -> PyEccFQ12:
        out = [0] * 12
        out[0] = (v.c0 - v.c1) % p
        out[6] = v.c1 % p
        return PyEccFQ12(out, p)

    w = PyEccFQ12([0, 1] + [0] * 10, p)
    w2 = w.sq()
    w3 = w2 * w
    inv2 = (p + 1) // 2
    xi_inv = fp2_to_fq12(Fp2(inv2, (-inv2) % p, p, C.beta))
    w_inv = (w3 * w2) * xi_inv
    w_inv2 = (w2 * w2) * xi_inv
    w_inv3 = w3 * xi_inv
    assert w * w_inv == PyEccFQ12.one(p)

    xP = fp_to_fq12(P[0])
    yP = fp_to_fq12(P[1])

    def linefunc(T1, T2):
        x1, y1 = T1
        x2, y2 = T2
        if x1 == x2 and (y1 + y2).is_zero():
            return None, xP - fp2_to_fq12(x1) * w_inv2
        if x1 == x2:
            lam = (x1.sq() * 3) / (y1 * 2)
        else:
            lam = (y2 - y1) / (x2 - x1)
        x3 = lam.sq() - x1 - x2
        y3 = lam * (x1 - x3) - y1
        val = (yP - fp2_to_fq12(y1) * w_inv3) - (fp2_to_fq12(lam) * w_inv) * (xP - fp2_to_fq12(x1) * w_inv2)
        return (x3, y3), val

    R = Q
    f = PyEccFQ12.one(p)
    for bit in bin(abs(C.u))[3:]:
        R, lv = linefunc(R, R)
        f = f.sq() * lv
        if bit == "1":
            R, lv = linefunc(R, Q)
            f = f * lv
    f_tower = pyecc_fq12_to_tower(f, C.xi)
    return tower_to_pyecc_fq12(C.final_exponentiation(f_tower))
