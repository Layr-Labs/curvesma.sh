#!/usr/bin/env python3
"""
Standalone BLS12 pairing curve library for bls12-381-fixed-g1-invert-g2.
Pure Python 3 standard library only (zero external dependencies).
Implements Fp2, Fp12, E1, E2, Optimal Ate pairing, exact py_ecc v8.0.0 FQ12
basis isomorphism (i = w^6 - 1), and the target-profile.json curve parameters.
"""
from __future__ import annotations

from typing import List, Optional, Tuple


# Exact target-profile.json constants for bls12-381-fixed-g1-invert-g2
TARGET_TRACK_ID = "bls12-381-fixed-g1-invert-g2"
TARGET_U = -0xD201000000010000
TARGET_U_ABS = 0xD201000000010000
TARGET_P = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
TARGET_R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
TARGET_COFACTOR_G1 = 0x396C8C005555E1568C00AAAB0000AAAB
TARGET_P0 = (
    0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB,
    0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1,
)
TARGET_Q0 = (
    (
        0x024AA2B2F08F0A91260805272DC51051C6E47AD4FA403B02B4510B647AE3D1770BAC0326A805BBEFD48056C8C121BDB8,
        0x13E02B6052719F607DACD3A088274F65596BD0D09920B61AB5DA61BBDC7F5049334CF11213945D57E5AC7D055D042B7E,
    ),
    (
        0x0CE5D527727D6E118CC9CDC6DA2E351AADFD9BAA8CBDD3A76D429A695160D12C923AC9CC3BACA289E193548608B82801,
        0x0606C4A02EA734CC32ACD2B02BC28B99CB3E287E85A763AF267492AB572E99AB3F370D275CEC1DA1AAA9075FF05F79BE,
    ),
)

# Pinned py_ecc v8.0.0 (commit 04151f01f59f902ab932a51e0ca0ebce3883fc51,
# optimized_pairing.py sha256 0763415a7de64375dccfa62156d06505923ac6f8f3e1abab87126018d95abef9)
# exact 12-coordinate FQ12 golden vector for pairing(Q0, P0, final_exponentiate=True):
PYECC_V8_GOLDEN_E_P0_Q0 = (
    0x1625CBE5B8F9885DA3ECCB3B15CEB7646A1565FE42582504E54B29C30019F6B06BCB8385A3243D0C1BA15DEA3C023184,
    0x069C0A3357B3FA19F80DF30CA4C19ADC29443253B0CF971B6824F4280C69E30C4B44444450F7FF81F83621D6B4A36EB3,
    0x0C788D3B1B51C02EE78FE6CC41BFAEB58946E0FC615B5F493F9521028E781165DC7888126296311E6A8CBC7E6AF205DE,
    0x018477C61E0A374942B6DB3850429EAE7DBE33A03EC5BE749EA0C4B5EE7AFA6B1E1CFD0D495AF57864920033680251CE,
    0x12B9DCE6CFCCF7C3C4F6CDCA4518B20E428EAD36196401A7C3211459685FC93F8BEBFF732CDF0943612265C79CE3E12C,
    0x03C47E1687572031E5303603AC470ACF5CA4883BDC3592A2DA21985D20898511ED6C7815B311D797F786AB44EB2F74C5,
    0x153CE14A76A53E205BA8F275EF1137C56A566F638B52D34BA3BF3BF22F277D70F76316218C0DFD583A394B8448D2BE7F,
    0x11780AC3C545C705A3026D9FDB4AF55EED32A2D765557F598BBA4C626D657C12466C6F263DFD816255A2308DA4CCD83C,
    0x16DEEDAA683124FE7260085184D88F7D036B86F53BB5B7F1FC5E248814782065413E7D958D17960109EA006B2AFDEB5F,
    0x0A1AD2D1DA290971360BE31D875D054DFA8F6401EF4EF1E43339789B560E27C7DA8014FF13B26A00A4E8B3FF5498ECCD,
    0x111061F398EFC2A97FF825B04D21089E24FD8B93A47E41E60EAE7E9B2A38D54FA4DEDCED0811C34CE528781AB9E929C7,
    0x05AC909B08F9F5B3EAF9604F2787A41B96574464DE4E9132D7131553D61B189D5CBF747622FA9EE0595BFE508888EC6E,
)


class Fp2:
    __slots__ = ("c0", "c1", "p", "beta")

    def __init__(self, c0: int, c1: int, p: int, beta: int):
        self.c0 = c0 % p
        self.c1 = c1 % p
        self.p = p
        self.beta = beta  # u^2 = beta

    def __repr__(self) -> str:
        return f"Fp2({self.c0}, {self.c1})"

    def __eq__(self, o: object) -> bool:
        return isinstance(o, Fp2) and self.c0 == o.c0 and self.c1 == o.c1 and self.p == o.p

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


_FROB_CACHE = {}


class Fp12:
    """Tower Fp12 = Fp2[w] / (w^6 - xi)."""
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

    def __eq__(self, o: object) -> bool:
        return isinstance(o, Fp12) and self.c == o.c

    def __hash__(self) -> int:
        return hash(tuple(self.c))

    def to_fp_vec(self) -> List[int]:
        out = []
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
        ckey = (self.p, self.beta, self.xi.c0, self.xi.c1)
        w_frob = _FROB_CACHE.get(ckey)
        if w_frob is None:
            xi_p1_6 = self.xi ** ((self.p - 1) // 6)
            w_frob = [Fp2(1, 0, self.p, self.beta)]
            for _ in range(5):
                w_frob.append(w_frob[-1] * xi_p1_6)
            _FROB_CACHE[ckey] = w_frob
        res = self
        for _ in range(k):
            nc = [res.c[j].conj() * w_frob[j] for j in range(6)]
            res = Fp12(nc, self.xi)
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


class PyEccFQ12:
    """Exact py_ecc v8.0.0 FQ12 = F_p[w] / (w^12 - 2*w^6 + 2)."""
    __slots__ = ("c", "p")

    def __init__(self, coeffs: List[int], p: int = TARGET_P):
        assert len(coeffs) == 12
        self.c = tuple(x % p for x in coeffs)
        self.p = p

    @staticmethod
    def one(p: int = TARGET_P) -> "PyEccFQ12":
        return PyEccFQ12([1] + [0] * 11, p)

    def __eq__(self, o: object) -> bool:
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
        res = PyEccFQ12.one(self.p)
        base = self
        while e > 0:
            if e & 1:
                res = res * base
            base = base.sq()
            e >>= 1
        return res


def tower_to_pyecc_fq12(x: Fp12) -> PyEccFQ12:
    """Exact ring isomorphism phi: Fp2[w]/(w^6-(1+u)) -> Fp[w]/(w^12-2w^6+2), u = w^6 - 1."""
    p = x.p
    out = [0] * 12
    for j in range(6):
        a_j, b_j = x.c[j].c0, x.c[j].c1
        out[j] = (a_j - b_j) % p
        out[j + 6] = b_j % p
    return PyEccFQ12(out, p)


def pyecc_fq12_to_tower(y: PyEccFQ12, xi: Fp2) -> Fp12:
    """Inverse isomorphism phi^{-1}: py_ecc FQ12 -> tower Fp12."""
    p, beta = xi.p, xi.beta
    coeffs = []
    for j in range(6):
        b_j = y.c[j + 6]
        a_j = (y.c[j] + b_j) % p
        coeffs.append(Fp2(a_j, b_j, p, beta))
    return Fp12(coeffs, xi)


class CurveSpec:
    def __init__(self, name, u, loop_param, p, r, t, h1, h2, b, beta, xi_coeffs, twist_type, P, Q_fp2):
        self.name = name
        self.u = u
        self.loop_param = loop_param
        self.p = p
        self.r = r
        self.t = t
        self.h1 = h1
        self.h2 = h2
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
        return (y * y - (x * x * x + self.b)) % self.p == 0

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

    def easy_fe(self, f: Fp12) -> Fp12:
        f1 = f.conj() / f
        return f1.frob(2) * f1

    def hard_fe(self, t: Fp12) -> Fp12:
        if self.name == "BLS12_381":
            # Exact Hayashida-Hayasaka-Teruya chain:
            # hard_exp = ((u - 1)^2 // 3) * (u + p) * (u^2 + p^2 - 1) + 1
            # For u = -0xd201000000010000, 3 | (1 - u), so ((u - 1)^2 // 3) is exact.
            u_abs = -self.u
            def exp_u(x: Fp12) -> Fp12:
                return (x ** u_abs).conj()
            # a = t^((1 - u) // 3) -> then a^(1 - u) = t^((u - 1)^2 // 3)
            k1 = (1 - self.u) // 3
            a = t ** k1
            # b = a^(1 - u) = a * a^(-u) = a * (a ** u_abs)
            b = a * (a ** u_abs)
            # c = b^(u + p)
            c = exp_u(b) * b.frob(1)
            # d = c^(u^2 + p^2 - 1)
            c_u2 = exp_u(exp_u(c))
            d = c_u2 * c.frob(2) * c.conj()
            return d * t
        return t ** self.hard_exp

    def final_exponentiation(self, f: Fp12) -> Fp12:
        return self.hard_fe(self.easy_fe(f))

    def pairing_inverted_sign(self, P, Q) -> Fp12:
        """Standard Miller loop with f^-1 for negative u (demonstrates sign inverse vs py_ecc)."""
        if P is None or Q is None:
            return Fp12.one(self.xi)
        m = abs(self.loop_param)
        T = Q
        f = Fp12.one(self.xi)
        for bit in bin(m)[3:]:
            T, lval = self._line_e2_at_p(T, T, P)
            f = f.sq() * lval
            if bit == "1":
                T, lval = self._line_e2_at_p(T, Q, P)
                f = f * lval
        if self.loop_param < 0:
            f = f.inv()
        return self.final_exponentiation(f)


def pairing_fixed(C: CurveSpec, P, Q) -> Fp12:
    """Exact BLS12 Optimal Ate pairing matching py_ecc v8.0.0 positive-|u| convention."""
    if P is None or Q is None:
        return Fp12.one(C.xi)
    m = abs(C.loop_param)
    T = Q
    f = Fp12.one(C.xi)
    for bit in bin(m)[3:]:
        T, lval = C._line_e2_at_p(T, T, P)
        f = f.sq() * lval
        if bit == "1":
            T, lval = C._line_e2_at_p(T, Q, P)
            f = f * lval
    return C.final_exponentiation(f)


def pairing_pyecc_v8_reference(Q, P) -> PyEccFQ12:
    """Bit-exact reproduction of py_ecc v8.0.0 optimized_bls12_381.pairing(Q, P)."""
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

    xP = fp_to_fq12(P[0])
    yP = fp_to_fq12(P[1])

    def linefunc_pyecc(T1, T2):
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
    for bit in bin(TARGET_U_ABS)[3:]:
        R, lv = linefunc_pyecc(R, R)
        f = f.sq() * lv
        if bit == "1":
            R, lv = linefunc_pyecc(R, Q)
            f = f * lv
    f_tower = pyecc_fq12_to_tower(f, C.xi)
    fe_tower = C.final_exponentiation(f_tower)
    return tower_to_pyecc_fq12(fe_tower)


CURVES = {
    "BLS12_u4": CurveSpec(
        "BLS12_u4", 4, 4, 727, 241, 5, 3, 2197, 7, 726, [2, 1], "D",
        (189, 308), ((333, 537), (721, 545)),
    ),
    "BLS12_u-5": CurveSpec(
        "BLS12_u-5", -5, -5, 7207, 601, -4, 12, 86437, 1, 7206, [3, 1], "M",
        (455, 5761), ((3120, 6636), (3183, 461)),
    ),
    "BLS12_381": CurveSpec(
        "BLS12_381",
        TARGET_U,
        TARGET_U,
        TARGET_P,
        TARGET_R,
        TARGET_U + 1,
        TARGET_COFACTOR_G1,
        0x5D543A95414E7F1091D50792876A202CD91DE4547085ABAA68A205B2E5A7DDFA628F1CB4D9E82EF21537E293A6691AE1616EC6E786F0C70CF1C38E31C7238E5,
        4,
        TARGET_P - 1,
        [1, 1],
        "M",
        TARGET_P0,
        TARGET_Q0,
    ),
}
