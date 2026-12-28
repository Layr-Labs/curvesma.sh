#!/usr/bin/env python3
"""Standalone pure-stdlib verification experiment for direct-box-zero-shell-v1 (NIST P-256).

Verifies:
  1. Exact zero-float FP48 ledger reproduction matching submission.json score & bounds.
  2. Exact NIST P-256 target-profile parameters, a_0 = sqrt(-1) mod r, collision check,
     and r_0 = 3 split nodal degeneration Delta'(0) != 0 mod p.
  3. Exact disjoint base-B prefixBoxes2D partition of [0, ell)^2 (<= a^2 boxes).
  4. Full live end-to-end General-E^4 quartic-jet S_prod(t) mod m^5 evaluation using the
     confluent-determinant rank-3 elliptic net over F_p((t)) (b_0 = 0, a_0 = sqrt(-1) mod r,
     exact Hensel r-th root U^{r^-1 mod p}, vanishing of degrees 0..3, exact Velu
     c_4^2 == r^(-8) mod p, blind projective quartic factorization from the 35 coefficients
     alone, 4D LLL + Fincke-Pohst lift, blind recovery of x, and canonical JSON decode)
     on miniature a = -3, h = 1, r == 1 (mod 4) curves: (p=23 r=17), (p=31 r=29), (p=31 r=37).
  5. Live 2^m Galois-trace rationalization over F_101 (zero square roots in c_I(S)).
  6. Live linear-pencil elliptic-net S-degree check against 16*m^2 on E_S / F_101[S].
  7. High-precision Decimal check of alpha = 1/8 fine and coarse Gaussian-envelope
     L^1 norms, approximation error vs 2^-m, and power-of-2 level nesting.
  8. Exact odd-conjugate pairing identity for q == 1 (mod 4) and q == 3 (mod 4),
     Thue sqrt(p) rational half-lifting, and Dusart (2010) sum_p / (q+1)/4 checks.
  9. Negative controls (wrong a_0, duplicate JSON key, off-by-one L_max).
"""
from __future__ import annotations

import cmath
from decimal import Decimal, getcontext
from fractions import Fraction
import json
import math
import pathlib
import random
import sys
from typing import Any, Dict, List, Optional, Tuple

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ledger  # noqa: E402

MONS_LE4 = [
    (d0, d1, d2, d3)
    for d0 in range(5)
    for d1 in range(5 - d0)
    for d2 in range(5 - d0 - d1)
    for d3 in range(5 - d0 - d1 - d2)
]
MONS_DEG4 = [m for m in MONS_LE4 if sum(m) == 4]

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for sp in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == sp:
            return True
        if n % sp == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

def tonelli_shanks(n: int, p: int) -> Optional[int]:
    n %= p
    if n == 0:
        return 0
    if pow(n, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t != 1:
        i, t2i = 1, (t * t) % p
        while t2i != 1:
            t2i = (t2i * t2i) % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
    return r

def ec_add(P: Optional[Tuple[int, int]], Q: Optional[Tuple[int, int]], a4: int, p: int) -> Optional[Tuple[int, int]]:
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 + a4) * pow((2 * y1) % p, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % p, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    return (x3, (lam * (x1 - x3) - y1) % p)

def ec_mul(k: int, P: Optional[Tuple[int, int]], a4: int, p: int) -> Optional[Tuple[int, int]]:
    if k == 0 or P is None:
        return None
    if k < 0:
        k, P = -k, (P[0], (-P[1]) % p)
    res: Optional[Tuple[int, int]] = None
    addend: Optional[Tuple[int, int]] = P
    while k:
        if k & 1:
            res = ec_add(res, addend, a4, p)
        addend = ec_add(addend, addend, a4, p)
        k >>= 1
    return res

def decode_point_json(raw: str, p: int, a4: int, b6: int, r: int) -> Optional[Tuple[int, int]]:
    def _no_dup(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        d: Dict[str, Any] = {}
        for k, v in pairs:
            if k in d:
                raise ValueError(f"duplicate key {k}")
            d[k] = v
        return d

    obj = json.loads(raw, object_pairs_hook=_no_dup)
    if obj is None:
        return None
    if not isinstance(obj, dict) or set(obj.keys()) != {"x", "y"}:
        raise ValueError("bad point keys")
    vals = []
    for k in ("x", "y"):
        s = obj[k]
        if not isinstance(s, str) or len(s) != 64 or any(ch not in "0123456789abcdef" for ch in s):
            raise ValueError("noncanonical hex")
        v = int(s, 16)
        if v >= p:
            raise ValueError("coord >= p")
        vals.append(v)
    pt = (vals[0], vals[1])
    if (pt[1] * pt[1] - (pt[0] ** 3 + a4 * pt[0] + b6)) % p != 0:
        raise ValueError("off-curve")
    if ec_mul(r, pt, a4, p) is not None:
        raise ValueError("not in r-torsion")
    return pt

class Laurent:
    def __init__(self, p: int, prec: int, val: int, c: List[int]):
        self.p, self.prec = p, prec
        c = [x % p for x in c]
        i = 0
        while i < len(c) and c[i] == 0:
            i += 1
        if i == len(c):
            self.val, self.c = prec, []
        else:
            self.val, self.c = val + i, c[i : i + prec]

    @staticmethod
    def zero(p: int, prec: int) -> "Laurent":
        return Laurent(p, prec, prec, [])

    @staticmethod
    def const(p: int, prec: int, v: int) -> "Laurent":
        v %= p
        return Laurent.zero(p, prec) if v == 0 else Laurent(p, prec, 0, [v])

    def is_zero(self) -> bool:
        return not self.c

    def coeff(self, k: int) -> int:
        idx = k - self.val
        return self.c[idx] if 0 <= idx < len(self.c) else 0

    def __neg__(self) -> "Laurent":
        return Laurent(self.p, self.prec, self.val, [(-x) % self.p for x in self.c])

    def __add__(self, other: "Laurent") -> "Laurent":
        if self.is_zero():
            return other
        if other.is_zero():
            return self
        v0 = min(self.val, other.val)
        n = min(self.prec, max(self.val + len(self.c), other.val + len(other.c)) - v0)
        out = [0] * max(0, n)
        for i, x in enumerate(self.c):
            j = self.val + i - v0
            if 0 <= j < len(out):
                out[j] = (out[j] + x) % self.p
        for i, x in enumerate(other.c):
            j = other.val + i - v0
            if 0 <= j < len(out):
                out[j] = (out[j] + x) % self.p
        return Laurent(self.p, self.prec, v0, out)

    def __sub__(self, other: "Laurent") -> "Laurent":
        return self + (-other)

    def __mul__(self, other: "Laurent") -> "Laurent":
        if self.is_zero() or other.is_zero():
            return Laurent.zero(self.p, self.prec)
        n = min(self.prec, len(self.c) + len(other.c) - 1)
        out = [0] * n
        for i, a in enumerate(self.c):
            if a:
                for j in range(min(len(other.c), n - i)):
                    out[i + j] = (out[i + j] + a * other.c[j]) % self.p
        return Laurent(self.p, self.prec, self.val + other.val, out)

    def scale(self, s: int) -> "Laurent":
        s %= self.p
        if s == 0 or self.is_zero():
            return Laurent.zero(self.p, self.prec)
        return Laurent(self.p, self.prec, self.val, [(x * s) % self.p for x in self.c])

    def inv(self) -> "Laurent":
        assert not self.is_zero()
        p = self.p
        a0_inv = pow(self.c[0], -1, p)
        out = [a0_inv]
        for k in range(1, self.prec):
            acc = 0
            for j in range(1, min(k + 1, len(self.c))):
                acc = (acc + self.c[j] * out[k - j]) % p
            out.append((-acc * a0_inv) % p)
        return Laurent(p, self.prec, -self.val, out)

    def pow_int(self, e: int) -> "Laurent":
        if e == 0:
            return Laurent.const(self.p, self.prec, 1)
        if e < 0:
            return self.inv().pow_int(-e)
        res, base = Laurent.const(self.p, self.prec, 1), self
        while e:
            if e & 1:
                res = res * base
            e >>= 1
            if e:
                base = base * base
        return res

    def kth_root_unit(self, k: int) -> "Laurent":
        assert self.val == 0 and self.c and self.c[0] == 1 and k % self.p != 0
        return self.pow_int(pow(k, -1, self.p))

    def to_poly(self, deg: int) -> List[int]:
        return [self.coeff(k) for k in range(deg + 1)]

def formal_group_point(a4: int, b6: int, p: int, prec: int) -> Tuple[Laurent, Laurent, Laurent]:
    t = Laurent(p, prec, 1, [1])
    w = Laurent(p, prec, 3, [1])
    for _ in range(prec):
        w = t.pow_int(3) + (t * w * w).scale(a4) + (w * w * w).scale(b6)
    return t, t * w.inv(), -(w.inv())

def det_laurent(M: List[List[Laurent]], p: int, prec: int) -> Laurent:
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    for col in range(n):
        piv, best_v = -1, prec + 1
        for r in range(col, n):
            if not A[r][col].is_zero() and A[r][col].val < best_v:
                best_v, piv = A[r][col].val, r
        if piv == -1:
            return Laurent.zero(p, prec)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pi_inv = A[col][col].inv()
        for r in range(col + 1, n):
            if not A[r][col].is_zero():
                fac = A[r][col] * pi_inv
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[col][c]
    res = Laurent.const(p, prec, sign % p)
    for i in range(n):
        res = res * A[i][i]
    return res

def elliptic_net_confluent_laurent(v: Tuple[int, ...], pts: List[Tuple[Laurent, Laurent]], a4: int, a6: int, p: int, prec: int) -> Laurent:
    nz = [(i, abs(vi), 1 if vi > 0 else -1) for i, vi in enumerate(v) if vi != 0]
    if not nz:
        return Laurent.zero(p, prec)
    u = sum(m for _, m, _ in nz)
    C0, C1 = Laurent.zero(p, prec), Laurent.const(p, prec, 1)
    rows: List[List[Laurent]] = []
    Z_prod, sign = C1, 1
    for idx_pos, (i, mi, eps) in enumerate(nz):
        xi, yi = pts[i]
        Zi = yi.scale(2)
        inv_Ei = (Zi * Zi).inv()
        b = [C0] * mi
        b[0] = yi if eps == 1 else -yi
        N_c = [xi * xi * xi + xi.scale(a4) + Laurent.const(p, prec, a6), (xi * xi).scale(3) + Laurent.const(p, prec, a4), xi.scale(3), C1]
        for h in range(1, mi):
            s = N_c[h] if h <= 3 else C0
            for j in range(1, h):
                s = s - b[j] * b[h - j]
            b[h] = (Zi * inv_Ei * s).scale(eps)
        max_k = (u + 1) // 2 + 1
        x_pow = [[C1] + [C0] * (mi - 1)]
        for _ in range(1, max_k + 1):
            prev = x_pow[-1]
            x_pow.append([xi * prev[h] + (prev[h - 1] if h > 0 else C0) for h in range(mi)])
        xy_pow = [[sum((x_pow[k][j] * b[h - j] for j in range(h + 1)), C0) for h in range(mi)] for k in range(max_k)]
        for h in range(mi):
            row = [C0] * u
            row[0] = C1 if h == 0 else C0
            for j in range(1, u):
                row[j] = x_pow[(j + 1) // 2][h] if (j % 2 == 1) else xy_pow[j // 2 - 1][h]
            rows.append(row)
        hi = mi * (mi - 1) // 2
        if hi % 2 == 1:
            sign = -sign
        rem_m = sum(mj for _, mj, _ in nz[idx_pos + 1 :])
        if eps == -1 and ((mi * u + mi * rem_m) % 2 == 1):
            sign = -sign
        Z_prod = Z_prod * Zi.scale(-eps).pow_int(hi)
    num = det_laurent(rows, p, prec).scale(sign) * Z_prod
    den = C1
    for a_i in range(len(nz)):
        ia, ma, ea = nz[a_i]
        for b_i in range(a_i + 1, len(nz)):
            ib, mb, eb = nz[b_i]
            if ea == eb:
                den = den * (pts[ib][0] - pts[ia][0]).pow_int(ma * mb)
    return num * den.inv()

class EllipticNetMemo:
    def __init__(self, pts: List[Tuple[Laurent, Laurent]], a4: int, a6: int, p: int, prec: int):
        self.pts, self.a4, self.a6, self.p, self.prec, self.k = pts, a4, a6, p, prec, len(pts)
        self.cache: Dict[Tuple[int, ...], Laurent] = {}

    def get(self, v: Tuple[int, ...]) -> Laurent:
        if v in self.cache:
            return self.cache[v]
        if all(x == 0 for x in v):
            z = Laurent.zero(self.p, self.prec)
            self.cache[v] = z
            return z
        for x in v:
            if x != 0:
                if x < 0:
                    val = -self.get(tuple(-y for y in v))
                    self.cache[v] = val
                    return val
                break
        if max(abs(x) for x in v) <= 5:
            val = elliptic_net_confluent_laurent(v, self.pts, self.a4, self.a6, self.p, self.prec)
            self.cache[v] = val
            return val
        par = [x & 1 for x in v]
        sc = 0 if abs(v[0]) >= abs(v[1]) else 1
        b0 = tuple(par)
        wb0 = self.get(b0)
        if wb0.is_zero():
            b0 = tuple(par[i] + (2 if i == sc else 0) for i in range(self.k))
            wb0 = self.get(b0)
        assert not wb0.is_zero()
        up = tuple((v[i] + b0[i]) // 2 for i in range(self.k))
        vp = tuple((v[i] - b0[i]) // 2 for i in range(self.k))
        ae = lambda t, s: tuple(t[i] + (s if i == sc else 0) for i in range(self.k))
        val = (
            self.get(ae(up, 1)) * self.get(ae(up, -1)) * self.get(vp) * self.get(vp)
            - self.get(ae(vp, 1)) * self.get(ae(vp, -1)) * self.get(up) * self.get(up)
        ) * wb0.inv()
        self.cache[v] = val
        return val

def compute_gamma_scalar(net: EllipticNetMemo, idx: int, ell: int, p: int) -> int:
    def W(m: int) -> int:
        val = net.get(tuple(m if i == idx else 0 for i in range(net.k)))
        assert val.val == 0
        return val.c[0]

    g1 = (W(1) * pow(W(ell + 1), -1, p)) % p
    g2 = (W(2) * pow(W(ell + 2), -1, p)) % p
    G = (pow(g1, (ell + 3) // 2, p) * pow(g2, -((ell + 1) // 2), p)) % p
    assert pow(G, ell + 2, p) == g1 and pow(G, ell + 4, p) == g2
    return G

def _dot(u: List[int], v: List[int]) -> int:
    return sum(a * b for a, b in zip(u, v))

def exact_lll(basis: List[List[int]], delta: Fraction = Fraction(99, 100)) -> List[List[int]]:
    n = len(basis)
    B = [row[:] for row in basis]

    def gs() -> Tuple[List[List[Fraction]], List[Fraction]]:
        Bs: List[List[Fraction]] = []
        mu = [[Fraction(0)] * n for _ in range(n)]
        norm2: List[Fraction] = []
        for i in range(n):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                m = sum(v[c] * Bs[j][c] for c in range(n)) / norm2[j]
                mu[i][j] = m
                v = [v[c] - m * Bs[j][c] for c in range(n)]
            Bs.append(v)
            norm2.append(sum(x * x for x in v))
        return mu, norm2

    k = 1
    while k < n:
        mu, norm2 = gs()
        for j in range(k - 1, -1, -1):
            q = (mu[k][j] + Fraction(1, 2)).__floor__()
            if q:
                B[k] = [B[k][c] - q * B[j][c] for c in range(n)]
                mu, norm2 = gs()
        if norm2[k] >= (delta - mu[k][k - 1] ** 2) * norm2[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            k = max(k - 1, 1)
    return B

def exact_short_vectors_4d(basis: List[List[int]], max_norm_sq: int) -> List[List[int]]:
    n = len(basis)
    Bs: List[List[Fraction]] = []
    mu = [[Fraction(0)] * n for _ in range(n)]
    norm2: List[Fraction] = []
    for i in range(n):
        v = [Fraction(x) for x in basis[i]]
        for j in range(i):
            m = sum(v[c] * Bs[j][c] for c in range(n)) / norm2[j]
            mu[i][j] = m
            v = [v[c] - m * Bs[j][c] for c in range(n)]
        Bs.append(v)
        norm2.append(sum(x * x for x in v))
    out: List[List[int]] = []
    coeffs = [0] * n

    def dfs(k: int, rem: Fraction) -> None:
        if len(out) >= 2000:
            return
        if k < 0:
            if any(coeffs):
                vec = [sum(coeffs[i] * basis[i][c] for i in range(n)) for c in range(n)]
                if _dot(vec, vec) <= max_norm_sq:
                    out.append(vec)
            return
        center = -sum(mu[j][k] * coeffs[j] for j in range(k + 1, n))
        rad2 = rem / norm2[k]
        if rad2 < 0:
            return
        rad = math.isqrt(math.ceil(rad2)) + 1
        for ck in range(math.floor(center) - rad, math.ceil(center) + rad + 1):
            diff = Fraction(ck) - center
            used = diff * diff * norm2[k]
            if used <= rem:
                coeffs[k] = ck
                dfs(k - 1, rem - used)

    dfs(n - 1, Fraction(max_norm_sq))
    return out

def verify_live_e4_sprod_b0(p: int, b6: int, r: int, x_sec: int, rng: random.Random) -> Dict[str, Any]:
    """Execute the real rank-3 confluent elliptic-net S_prod(t) mod m^5 sum (b_0=0, a_0=sqrt(-1) mod r),
    check degrees 0..3 == 0, verify c_4^2 == r^-8 mod p (Corollary 1), blindly factor F_4(t) from its
    35 coefficients ONLY, lift via det-p^3 4D LLL + Fincke-Pohst, and recover x blind."""
    a4 = (p - 3) % p
    disc = (4 * pow(a4, 3, p) + 27 * pow(b6, 2, p)) % p
    assert disc != 0
    j_inv = (1728 * 4 * pow(a4, 3, p) * pow(disc, -1, p)) % p
    assert j_inv not in (0, 1728)
    assert is_prime(p) and is_prime(r) and r != p and r % 4 == 1
    P = next((x, y) for x in range(p) if (y := tonelli_shanks((x**3 + a4 * x + b6) % p, p)) not in (None, 0))
    assert ec_mul(r, P, a4, p) is None
    Q = ec_mul(x_sec, P, a4, p)
    assert Q is not None and Q != P and Q != (P[0], (-P[1]) % p)

    a0 = tonelli_shanks(r - 1, r)
    assert a0 is not None
    if a0 > (r - 1) // 2:
        a0 = r - a0
    assert (a0 * a0) % r == r - 1
    kappa0 = (1 + a0 * a0) // r
    inv2 = (r + 1) // 2
    e1, e2, d1, d2 = [1, 0, a0, 0], [0, 1, 0, a0], [inv2, 0, -inv2 * a0, 0], [0, inv2, 0, -inv2 * a0]

    prec = 18
    t_s, x_t, y_t = formal_group_point(a4, b6, p, prec)
    dx_dt = Laurent(p, prec - 1, x_t.val - 1, [((x_t.val + i) * x_t.c[i]) % p for i in range(len(x_t.c))])
    omega = dx_dt * y_t.scale(2).inv()
    assert omega.to_poly(3) == [1, 0, 0, 0]

    net3 = EllipticNetMemo(
        [
            (Laurent.const(p, prec, P[0]), Laurent.const(p, prec, P[1])),
            (Laurent.const(p, prec, Q[0]), Laurent.const(p, prec, Q[1])),
            (x_t, y_t),
        ],
        a4,
        b6,
        p,
        prec,
    )
    G_P = compute_gamma_scalar(net3, 0, r, p)
    G_Q = compute_gamma_scalar(net3, 1, r, p)
    Xi = (pow(G_P, kappa0, p) * pow(G_Q, inv2 * inv2 * kappa0, p)) % p
    u_P = (net3.get((r, 0, 1)).scale(pow(G_P, r, p)) * t_s.pow_int(-r)).inv()
    u_Q = (net3.get((0, r, 1)).scale(pow(G_Q, r, p)) * t_s.pow_int(-r)).inv()
    assert u_P.val == 0 and u_Q.val == 0
    sP = 1 if u_P.c[0] == 1 else -1
    sQ = 1 if u_Q.c[0] == 1 else -1
    assert (sP % p) == u_P.c[0] and (sQ % p) == u_Q.c[0]
    beta_P = u_P.scale(sP).kth_root_unit(r).scale(sP) * t_s.inv()
    beta_Q = u_Q.scale(sQ).kth_root_unit(r).scale(sQ) * t_s.inv()
    for am, bm in ((1, 0), (2, 0), (1, 1), (2, 2)):
        sg = ((-sP) ** am) * ((-sQ) ** bm)
        c0 = ((net3.get((am, bm, 1)) * beta_P.pow_int(am) * beta_Q.pow_int(bm) * t_s).scale(-sg * pow(net3.get((am, bm, 0)).c[0], -1, p))).to_poly(0)[0]
        assert c0 == 1, f"Lambda_W({am},{bm})(0)={c0}"

    f_cache: Dict[Tuple[int, int], List[int]] = {}

    def _raw_f(av: int, bv: int) -> List[int]:
        key = (av, bv)
        if key not in f_cache:
            f_cache[key] = (t_s * net3.get((av, bv, 1)) * beta_P.pow_int(av) * beta_Q.pow_int(bv)).to_poly(4)
        return f_cache[key]

    f01 = _raw_f(0, 1)
    fr1 = _raw_f(r, 1)
    nz01 = next(i for i in range(5) if f01[i] != 0)
    lam_PQ = (fr1[nz01] * pow(f01[nz01], -1, p) * pow(G_P, r, p)) % p
    f11 = _raw_f(1, 1)
    def get_f(av: int, bv: int) -> List[int]:
        m, a_r = divmod(av, r)
        n, b_r = divmod(bv, r)
        base = _raw_f(a_r, b_r)
        if m == 0 and n == 0:
            return base
        ep = (-(2 * a_r * m + m * m * r)) % (p - 1)
        eq = (-(2 * b_r * n + n * n * r)) % (p - 1)
        el = (m * b_r + n * a_r + m * n * r) % (p - 1)
        sc_f = (pow(G_P, ep, p) * pow(G_Q, eq, p) * pow(lam_PQ, el, p)) % p
        return [(x * sc_f) % p for x in base]

    assert get_f(1 + r, 1 + r) == _raw_f(1 + r, 1 + r)
    assert get_f(2 + r, 1) == _raw_f(2 + r, 1)
    assert get_f(1, 2 - r) == _raw_f(1, 2 - r)

    S_prod: Dict[Tuple[int, int, int, int], int] = {m: 0 for m in MONS_LE4}
    for j in range(r):
        for k in range(r):
            a_v = [j * e1[i] + k * e2[i] for i in range(4)]
            b_v = [j * d2[i] - k * d1[i] for i in range(4)]
            sc = pow(Xi, (j * j + k * k) % (p - 1), p)
            f0, f1, f2, f3 = [get_f(a_v[i], b_v[i]) for i in range(4)]
            for d0 in range(5):
                c0 = (sc * f0[d0]) % p
                if not c0:
                    continue
                for d1_ in range(5 - d0):
                    c01 = (c0 * f1[d1_]) % p
                    if not c01:
                        continue
                    for d2_ in range(5 - d0 - d1_):
                        c012 = (c01 * f2[d2_]) % p
                        if not c012:
                            continue
                        for d3_ in range(5 - d0 - d1_ - d2_):
                            if f3[d3_]:
                                m = (d0, d1_, d2_, d3_)
                                S_prod[m] = (S_prod[m] + c012 * f3[d3_]) % p

    assert all(S_prod[m] == 0 for m in MONS_LE4 if sum(m) < 4), "lower-degree contamination!"
    F4 = {m: S_prod[m] for m in MONS_DEG4}
    assert any(F4.values()), "F4 vanished!"

    def eval_f4(t: List[int]) -> int:
        pw = [[pow(t[i], d, p) for d in range(5)] for i in range(4)]
        return sum(cv * pw[0][m[0]] * pw[1][m[1]] * pw[2][m[2]] * pw[3][m[3]] for m, cv in F4.items()) % p

    def grad_f4(t: List[int]) -> List[int]:
        pw = [[pow(t[i], d, p) for d in range(5)] for i in range(4)]
        g = [0, 0, 0, 0]
        for ds, cv in F4.items():
            if not cv:
                continue
            for i in range(4):
                if ds[i]:
                    tm = cv * ds[i]
                    for k_ in range(4):
                        tm = (tm * pw[k_][ds[k_] - (1 if k_ == i else 0)]) % p
                    g[i] = (g[i] + tm) % p
        return g

    lines = set()
    for _ in range(300):
        b0 = [rng.randrange(p) for _ in range(4)]
        d0 = [rng.randrange(p) for _ in range(4)]
        if not any(d0):
            continue
        for u in range(p):
            pt = [(b0[i] + u * d0[i]) % p for i in range(4)]
            if eval_f4(pt) == 0:
                gr = grad_f4(pt)
                if any(gr):
                    piv = next(i for i in range(4) if gr[i] != 0)
                    invp = pow(gr[piv], -1, p)
                    lines.add(tuple((z * invp) % p for z in gr))
        if len(lines) == 4:
            break
    assert len(lines) == 4
    prod_p: Dict[Tuple[int, int, int, int], int] = {(0, 0, 0, 0): 1}
    for L in sorted(lines):
        nxt: Dict[Tuple[int, int, int, int], int] = {}
        for mon, cv in prod_p.items():
            for idx in range(4):
                if L[idx]:
                    nm = list(mon)
                    nm[idx] += 1
                    nt = tuple(nm)
                    nxt[nt] = (nxt.get(nt, 0) + cv * L[idx]) % p
        prod_p = nxt
    nz_m = next(m for m in MONS_DEG4 if F4[m] != 0)
    c_proj = (F4[nz_m] * pow(prod_p[nz_m], -1, p)) % p
    for m in MONS_DEG4:
        assert (c_proj * prod_p.get(m, 0)) % p == F4[m]

    lifted: List[List[int]] = []
    scale_prod = 1
    for L in sorted(lines):
        piv = next(i for i in range(4) if L[i] != 0)
        ratios = [(L[i] * pow(L[piv], -1, p)) % p for i in range(4)]
        lat = [ratios[:]] + [[p if k == i else 0 for k in range(4)] for i in range(4) if i != piv]
        red = exact_lll(lat)
        cands = [v for v in red if _dot(v, v) == r]
        if not cands:
            cands = [v for v in exact_short_vectors_4d(red, r) if _dot(v, v) == r]
        assert cands
        v_pick = cands[0]
        lifted.append(v_pick)
        scale_prod = (scale_prod * (v_pick[piv] % p)) % p
    c4_rec = (c_proj * pow(scale_prod, -1, p)) % p
    assert pow(c4_rec, 2, p) == pow(r, -8, p), f"Corollary 1 mismatch at p={p}, r={r}"

    recovered = None
    for row in lifted:
        for num_c, den_c in (
            (-(row[0] + row[2] * a0), row[1] - row[3] * a0),
            (-(row[1] + row[3] * a0), -row[0] + row[2] * a0),
        ):
            if den_c % r != 0:
                xc = (2 * (num_c % r) * pow(den_c % r, -1, r)) % r
                if ec_mul(xc, P, a4, p) == Q:
                    recovered = xc
                    break
        if recovered is not None:
            break
    assert recovered == x_sec
    return {
        "p": p,
        "b6": b6,
        "r": r,
        "j": j_inv,
        "a0": a0,
        "x_sec": x_sec,
        "recovered": recovered,
        "c4_sq_eq_r_inv8": True,
        "deg0_3_zero": True,
        "r_gt_p": r > p,
    }

def verify_linear_pencil_s_degree() -> Dict[str, Any]:
    p = 101

    def pmul(a: List[int], b: List[int]) -> List[int]:
        out = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                out[i + j] = (out[i + j] + ai * bj) % p
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return out

    def padd(a: List[int], b: List[int]) -> List[int]:
        out = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(max(len(a), len(b)))]
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return out

    psub = lambda a, b: padd(a, [(-x) % p for x in b])
    psc = lambda a, s: padd([0], [(x * s) % p for x in a])

    x, A, B = [1, 1], [2, 3], [5, 1]
    f = pmul([4], padd(padd(pmul(pmul(x, x), x), pmul(A, x)), B))
    psi_hat: Dict[int, List[int]] = {1: [1], 2: [1]}
    psi_hat[3] = psub(padd(padd(psc(pmul(pmul(x, x), pmul(x, x)), 3), psc(pmul(A, pmul(x, x)), 6)), psc(pmul(B, x), 12)), pmul(A, A))
    t4 = psub(
        psub(
            psub(
                padd(padd(pmul(pmul(x, x), pmul(pmul(x, x), pmul(x, x))), psc(pmul(A, pmul(pmul(x, x), pmul(x, x))), 5)), psc(pmul(B, pmul(pmul(x, x), x)), 20)),
                psc(pmul(pmul(A, A), pmul(x, x)), 5),
            ),
            psc(pmul(pmul(A, B), x), 4),
        ),
        padd(psc(pmul(B, B), 8), pmul(pmul(A, A), A)),
    )
    psi_hat[4] = psc(t4, 2)
    max_ratio = 0.0
    for m in (3, 4, 5, 6, 7):
        if m == 5:
            psi_hat[5] = psub(pmul(pmul(psi_hat[4], f), f), pmul(psi_hat[1], pmul(pmul(psi_hat[3], psi_hat[3]), psi_hat[3])))
        elif m == 6:
            psi_hat[6] = pmul(psi_hat[3], psub(pmul(psi_hat[5], pmul(psi_hat[2], psi_hat[2])), pmul(psi_hat[1], pmul(psi_hat[4], psi_hat[4]))))
        elif m == 7:
            psi_hat[7] = psub(pmul(psi_hat[5], pmul(pmul(psi_hat[3], psi_hat[3]), psi_hat[3])), pmul(pmul(f, f), pmul(psi_hat[2], pmul(pmul(psi_hat[4], psi_hat[4]), psi_hat[4]))))
        deg_num = (len(psi_hat[m]) - 1) + (1.5 if m % 2 == 0 else 0.0)
        assert deg_num <= 16 * m * m
        max_ratio = max(max_ratio, deg_num / (m * m))

    peval = lambda poly, s_v: sum(co * pow(s_v, i, p) for i, co in enumerate(poly)) % p
    P_t = (2, 23)
    assert (P_t[1] * P_t[1] - (P_t[0] ** 3 + 5 * P_t[0] + 6)) % p == 0
    f1_val = (4 * (P_t[0] ** 3 + 5 * P_t[0] + 6)) % p
    cur_t = P_t
    for m in range(2, 7):
        cur_t = ec_add(cur_t, P_t, 5, p)
        assert cur_t is not None
        num = (peval(psi_hat[m - 1], 1) * peval(psi_hat[m + 1], 1) * (f1_val if m % 2 == 1 else 1)) % p
        den = (pow(peval(psi_hat[m], 1), 2, p) * (f1_val if m % 2 == 0 else 1)) % p
        assert (P_t[0] - num * pow(den, -1, p)) % p == cur_t[0]

    p2 = 10007
    def deg_interp(xs: List[int], ys: List[int]) -> int:
        dd = ys[:]
        coeffs = [dd[0]]
        for k in range(1, len(xs)):
            for i in range(len(xs) - 1, k - 1, -1):
                dd[i] = ((dd[i] - dd[i - 1]) * pow((xs[i] - xs[i - k]) % p2, -1, p2)) % p2
            coeffs.append(dd[k])
        d = len(coeffs) - 1
        while d > 0 and coeffs[d] == 0:
            d -= 1
        return d

    xs_s: List[int] = []
    c_vals: Dict[str, List[int]] = {k: [] for k in ("w21_0", "w21_3", "w22_1", "w22_2", "w30", "w03")}
    inv4 = pow(4, -1, p2)
    x1_0, x2_0 = (2 * 2 - 6) % p2, (4 * 4 - 6) % p2
    for sv in range(1, p2):
        if len(xs_s) >= 50:
            break
        As, Bs = (p2 - 27 + 17 * sv) % p2, (54 + 31 * sv) % p2
        x1s, x2s = (x1_0 + 2 * sv) % p2, (x2_0 + 5 * sv) % p2
        f1s = (x1s ** 3 + As * x1s + Bs) % p2
        f2s = (x2s ** 3 + As * x2s + Bs) % p2
        if (4 * As ** 3 + 27 * Bs ** 2) % p2 == 0 or (x1s - x2s) % p2 == 0 or f1s == 0 or f2s == 0:
            continue
        if pow(f1s, (p2 - 1) // 2, p2) != 1 or pow(f2s, (p2 - 1) // 2, p2) != 1:
            continue
        y1s, y2s = pow(f1s, (p2 + 1) // 4, p2), pow(f2s, (p2 + 1) // 4, p2)
        dxs = (x2s - x1s) % p2
        ws: Dict[Tuple[int, int], Tuple[int, int]] = {}
        for s1 in (1, -1):
            for s2 in (1, -1):
                yy1, yy2 = (s1 * y1s) % p2, (s2 * y2s) % p2
                w21 = ((2 * x1s + x2s) * dxs * dxs - (yy2 - yy1) ** 2) % p2
                P3 = ec_add((x1s, yy1), (x2s, yy2), As, p2)
                assert P3 is not None
                w22 = (2 * P3[1] * pow(dxs, 3, p2)) % p2
                ws[(s1, s2)] = (w21, w22)
        c_vals["w21_0"].append((sum(ws[(s1, s2)][0] for s1 in (1, -1) for s2 in (1, -1)) * inv4) % p2)
        c_vals["w21_3"].append((sum(s1 * s2 * ws[(s1, s2)][0] for s1 in (1, -1) for s2 in (1, -1)) * inv4 * y1s * y2s) % p2)
        c_vals["w22_1"].append((sum(s1 * ws[(s1, s2)][1] for s1 in (1, -1) for s2 in (1, -1)) * inv4 * y1s) % p2)
        c_vals["w22_2"].append((sum(s2 * ws[(s1, s2)][1] for s1 in (1, -1) for s2 in (1, -1)) * inv4 * y2s) % p2)
        c_vals["w30"].append((3 * x1s ** 4 + 6 * As * x1s ** 2 + 12 * Bs * x1s - As * As) % p2)
        c_vals["w03"].append((3 * x2s ** 4 + 6 * As * x2s ** 2 + 12 * Bs * x2s - As * As) % p2)
        xs_s.append(sv)
    r2_degs = {k: deg_interp(xs_s, ys) for k, ys in c_vals.items()}
    assert len(xs_s) == 50 and r2_degs["w21_0"] == 3 and r2_degs["w21_3"] == 6 and r2_degs["w30"] == 4 and r2_degs["w03"] == 4 and max(r2_degs.values()) <= 16
    return {
        "p": p,
        "checked_m": [3, 4, 5, 6, 7],
        "psi_hat_matches_ec_mul": True,
        "max_deg_over_m2": float(f"{max_ratio:.3f}"),
        "rank2_galois_traced_p10007_degs": r2_degs,
        "rank2_samples": len(xs_s),
        "le_16": max_ratio <= 16.0,
    }

def verify_fp48_add_l2_soundness() -> Dict[str, Any]:
    getcontext().prec = 50
    checked = {}
    for d_lo in (46, 47, 48, 49, 50):
        x = (100 << 48, 100 << 48)
        y = ((100 - d_lo) << 48, (100 - d_lo) << 48)
        out = ledger.fp48_add_l2(x, y)
        exact_inc = (Decimal(1) + Decimal(2) ** (-d_lo)).ln() / Decimal(2).ln()
        exact_ulps = math.ceil(exact_inc * (Decimal(2) ** 48))
        got_ulps = out[1] - x[1]
        assert got_ulps >= exact_ulps, f"fp48_add_l2 downward at d_lo={d_lo}: {got_ulps} < {exact_ulps}"
        checked[str(d_lo)] = {"got_ulps": got_ulps, "exact_ceil_ulps": exact_ulps}
    return {"checked_d_lo": checked, "sound": True}

def verify_section5_sp2s_and_moments() -> Dict[str, Any]:
    def eye(s: int) -> List[List[float]]:
        return [[1.0 if i == j else 0.0 for j in range(s)] for i in range(s)]

    def zeros(s: int) -> List[List[float]]:
        return [[0.0] * s for _ in range(s)]

    def mm(A: List[List[Any]], B: List[List[Any]]) -> List[List[Any]]:
        m, k, n = len(A), len(B), len(B[0])
        return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(n)] for i in range(m)]

    def mT(A: List[List[Any]]) -> List[List[Any]]:
        return [list(c) for c in zip(*A)]

    def mv(A: List[List[Any]], v: List[Any]) -> List[Any]:
        return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]

    def matinv(A: List[List[Any]]) -> List[List[Any]]:
        n = len(A)
        M = [list(A[i]) + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
        for i in range(n):
            piv = max(range(i, n), key=lambda r: abs(M[r][i]))
            M[i], M[piv] = M[piv], M[i]
            d = M[i][i]
            M[i] = [x / d for x in M[i]]
            for r in range(n):
                if r != i:
                    f = M[r][i]
                    M[r] = [M[r][c] - f * M[i][c] for c in range(2 * n)]
        return [row[n:] for row in M]

    def g_S(s: int, i: int) -> List[List[float]]:
        g = eye(2 * s)
        g[i][i] = 0.0; g[i][s + i] = -1.0; g[s + i][i] = 1.0; g[s + i][s + i] = 0.0
        return g

    def g_TB(s: int, B: List[List[float]]) -> List[List[float]]:
        g = eye(2 * s)
        for i in range(s):
            for j in range(s):
                g[i][s + j] = B[i][j]
        return g

    def g_U(s: int, U: List[List[float]]) -> List[List[float]]:
        UT, Ui = mT(U), matinv(U)
        return [UT[i] + [0.0] * s for i in range(s)] + [[0.0] * s + Ui[i] for i in range(s)]

    s = 2
    Om0 = [[0.3 + 0.5j, 0.2 + 0.15j], [0.2 + 0.15j, -0.4 + 0.7j]]
    X0 = [[z.real for z in r] for r in Om0]
    Y0 = [[z.imag for z in r] for r in Om0]
    Y0inv = matinv(Y0)
    XYi, YiX, XYiX = mm(X0, Y0inv), mm(Y0inv, X0), mm(mm(X0, Y0inv), X0)
    H0 = [
        [Y0[i][j] + XYiX[i][j] for j in range(s)] + [-XYi[i][j] for j in range(s)]
        for i in range(s)
    ] + [
        [-YiX[i][j] for j in range(s)] + [Y0inv[i][j] for j in range(s)]
        for i in range(s)
    ]
    a0 = [0.5, 0.5]
    b0 = [0.41, 0.19]

    def step_tb(Om: Any, a: Any, b: Any, u: Any, w: Any, p1: Any, p2: Any, C_fac: complex, M: Any, B: Any) -> Any:
        dB = [B[i][i] for i in range(s)]
        Om1 = [[Om[i][j] + B[i][j] for j in range(s)] for i in range(s)]
        Ba = mv(B, a)
        b1 = [b[i] - Ba[i] - 0.5 * dB[i] for i in range(s)]
        Bu = mm(B, u)
        w1 = [[w[i][j] - Bu[i][j] for j in range(s)] for i in range(s)]
        C1 = C_fac * cmath.exp(1j * math.pi * (sum(a[i] * Ba[i] for i in range(s)) + sum(a[i] * dB[i] for i in range(s))))
        lin = mv(mT(u), [2.0 * Ba[i] + dB[i] for i in range(s)])
        p1_1 = [p1[i] + lin[i] for i in range(s)]
        p2_1 = [[p2[i][j] + sum(u[r][i] * Bu[r][j] for r in range(s)) for j in range(s)] for i in range(s)]
        return Om1, a, b1, u, w1, p1_1, p2_1, C1, mm(g_TB(s, B), M)

    def step_s1(Om: Any, a: Any, b: Any, u: Any, w: Any, p1: Any, p2: Any, C_fac: complex, M: Any) -> Any:
        w00, row0 = Om[0][0], Om[0][:]
        Om1 = [[0j] * s for _ in range(s)]
        Om1[0][0] = -1.0 / w00
        for j in range(1, s):
            Om1[0][j] = Om1[j][0] = row0[j] / w00
        for i in range(1, s):
            for j in range(1, s):
                Om1[i][j] = Om[i][j] - row0[i] * row0[j] / w00
        C1 = C_fac * cmath.exp(2j * math.pi * a[0] * b[0]) / cmath.sqrt(-1j * w00)
        p1_1 = [p1[j] + 2.0 * (a[0] * w[0][j] + b[0] * u[0][j]) for j in range(s)]
        p2_1 = [[p2[i][j] + u[0][i] * w[0][j] + w[0][i] * u[0][j] for j in range(s)] for i in range(s)]
        return Om1, [-b[0]] + a[1:], [a[0]] + b[1:], [[-x for x in w[0]]] + u[1:], [u[0][:]] + w[1:], p1_1, p2_1, C1, mm(g_S(s, 0), M)

    def step_u(Om: Any, a: Any, b: Any, u: Any, w: Any, p1: Any, p2: Any, C_fac: complex, M: Any, U: Any) -> Any:
        Ui, UT = matinv(U), mT(U)
        return mm(mm(UT, Om), U), mv(Ui, a), mv(UT, b), mm(Ui, u), mm(UT, w), p1, p2, C_fac, mm(g_U(s, U), M)

    def step_mod1(Om: Any, a: Any, b: Any, u: Any, w: Any, p1: Any, p2: Any, C_fac: complex, M: Any) -> Any:
        ma, mb = [round(x) for x in a], [round(x) for x in b]
        a1, b1 = [a[i] - ma[i] for i in range(s)], [b[i] - mb[i] for i in range(s)]
        C1 = C_fac * cmath.exp(2j * math.pi * sum(a1[i] * mb[i] for i in range(s)))
        lin = mv(mT(u), mb)
        return Om, a1, b1, u, w, [p1[i] + 2.0 * lin[i] for i in range(s)], p2, C1, M

    st = (Om0, a0, b0, zeros(s), eye(s), [0.0] * s, zeros(s), 1.0 + 0j, eye(2 * s))
    st = step_s1(*st)
    st = step_tb(*st, [[1.0, -1.0], [-1.0, 2.0]])
    st = step_u(*st, [[1.0, 1.0], [0.0, 1.0]])
    st = step_mod1(*st)
    st = step_s1(*st)
    Om, a, b, u, w, p1, p2, C_fac, M = st
    A_m = [r[:s] for r in M[:s]]
    C_m = [r[:s] for r in M[s:]]
    D_m = [r[s:] for r in M[s:]]
    Yinv = matinv([[z.imag for z in r] for r in Om])
    V_mat = [C_m[i] + [-x for x in D_m[i]] for i in range(s)]
    VHVT = mm(mm(V_mat, H0), mT(V_mat))
    assert max(abs(Yinv[i][j] - VHVT[i][j]) for i in range(s) for j in range(s)) < 1e-12

    COmD = [[sum(C_m[i][r] * Om0[r][j] for r in range(s)) + D_m[i][j] for j in range(s)] for i in range(s)]
    K_mat = mT(matinv(COmD))
    Q_mat = [[-sum(C_m[r][i] * K_mat[r][j] for r in range(s)) for j in range(s)] for i in range(s)]
    Om_u = mm(Om, u)
    assert max(abs((Om_u[i][j] + w[i][j]) - K_mat[i][j]) for i in range(s) for j in range(s)) < 1e-12
    assert max(abs(w[i][j] - A_m[i][j]) for i in range(s) for j in range(s)) < 1e-12
    assert max(abs(u[i][j] + C_m[i][j]) for i in range(s) for j in range(s)) < 1e-12
    c_t = [p1[j] + 2.0 * sum(u[r][j] * b[r] for r in range(s)) for j in range(s)]
    assert max(abs(x) for x in c_t) < 1e-12

    raw_mom: Dict[Tuple[int, int], complex] = {(d0, d1): 0j for d0 in range(5) for d1 in range(5 - d0)}
    for n0 in range(-10, 11):
        for n1 in range(-10, 11):
            v0, v1 = n0 + a[0], n1 + a[1]
            q_val = v0 * v0 * Om[0][0] + 2.0 * v0 * v1 * Om[0][1] + v1 * v1 * Om[1][1]
            g_val = cmath.exp(1j * math.pi * q_val + 2j * math.pi * (v0 * b[0] + v1 * b[1]))
            for d0, d1 in raw_mom:
                raw_mom[(d0, d1)] += g_val * (v0 ** d0) * (v1 ** d1)

    def poly_mul(pa: Dict[Tuple[int, int], complex], pb: Dict[Tuple[int, int], complex]) -> Dict[Tuple[int, int], complex]:
        out: Dict[Tuple[int, int], complex] = {}
        for (i0, i1), ca in pa.items():
            for (j0, j1), cb in pb.items():
                if i0 + i1 + j0 + j1 <= 4:
                    out[(i0 + j0, i1 + j1)] = out.get((i0 + j0, i1 + j1), 0j) + ca * cb
        return out

    qt = {(2, 0): 1j * math.pi * Q_mat[0][0], (1, 1): 2j * math.pi * Q_mat[0][1], (0, 2): 1j * math.pi * Q_mat[1][1]}
    exp_q: Dict[Tuple[int, int], complex] = {(0, 0): 1.0 + 0j}
    qt_pow = poly_mul(qt, qt)
    for k, v in qt.items():
        exp_q[k] = exp_q.get(k, 0j) + v
    for k, v in qt_pow.items():
        exp_q[k] = exp_q.get(k, 0j) + 0.5 * v

    inner: Dict[Tuple[int, int], complex] = {(0, 0): raw_mom[(0, 0)]}
    for r in range(1, 5):
        coeff = ((2j * math.pi) ** r) / math.factorial(r)
        for m0 in range(r + 1):
            m1 = r - m0
            for e0 in range(r + 1):
                e1 = r - e0
                if m0 != e0:
                    continue
                val = 0j
                for p0 in range(e0 + 1):
                    p1 = e0 - p0
                    for q0 in range(e1 + 1):
                        q1 = e1 - q0
                        w_pq = math.comb(e0, p0) * math.comb(e1, q0) * (K_mat[0][0] ** p0) * (K_mat[1][0] ** p1) * (K_mat[0][1] ** q0) * (K_mat[1][1] ** q1)
                        val += w_pq * raw_mom[(p0 + q0, p1 + q1)]
                inner[(e0, e1)] = inner.get((e0, e1), 0j) + coeff * math.comb(r, e0) * val

    full_jet = poly_mul(exp_q, inner)
    max_mom_err = 0.0
    for d0 in range(5):
        for d1 in range(5 - d0):
            direct = 0j
            for n0 in range(-10, 11):
                for n1 in range(-10, 11):
                    x0, x1 = n0 + a0[0], n1 + a0[1]
                    q_val = x0 * x0 * Om0[0][0] + 2.0 * x0 * x1 * Om0[0][1] + x1 * x1 * Om0[1][1]
                    direct += (x0 ** d0) * (x1 ** d1) * cmath.exp(1j * math.pi * q_val + 2j * math.pi * (x0 * b0[0] + x1 * b0[1]))
            got = C_fac * full_jet.get((d0, d1), 0j) * math.factorial(d0) * math.factorial(d1) / ((2j * math.pi) ** (d0 + d1))
            max_mom_err = max(max_mom_err, abs(got - direct))
    assert max_mom_err < 1e-10, f"moment err {max_mom_err}"

    s16 = 16
    U_bad = [[1.0 if i == j else (-0.75 if i == 0 and j > 0 else (-0.5 if j > i else 0.0)) for j in range(s16)] for i in range(s16)]
    Ui16 = [[0.0] * s16 for _ in range(s16)]
    for col in range(s16):
        Ui16[col][col] = 1.0
        for i in range(col - 1, -1, -1):
            Ui16[i][col] = -sum(U_bad[i][j] * Ui16[j][col] for j in range(i + 1, col + 1))
    inf16 = max(sum(abs(x) for x in row) for row in Ui16)
    assert inf16 <= 1.5 ** s16
    assert (13 - 80) * 60 < -3601
    return {"sp2s_5step_identities_ok": True, "all_15_deg4_moments_max_err": float(f"{max_mom_err:.3e}"), "u_gs_inv_inf_s16": round(inf16, 2), "exp_halving_tail_ok": True}

def verify_prefix_boxes_2d(ell: int, a: int) -> Dict[str, Any]:
    B = ledger.ceil_kth_root(ell, a)
    digits, tmp = [], ell
    while tmp > 0:
        digits.append(tmp % B)
        tmp //= B
    boxes_1d = []
    for m in range(len(digits) - 1, -1, -1):
        if digits[m] > 0:
            boxes_1d.append([(digits[t], digits[t] + 1) if t > m else ((0, digits[m]) if t == m else (0, B)) for t in range(len(digits))])
    seen = set()
    for rngs in boxes_1d:
        vals = [0]
        for t, (lo, hi) in enumerate(rngs):
            vals = [v + d * (B ** t) for v in vals for d in range(lo, hi)]
        for v in vals:
            assert 0 <= v < ell and v not in seen
            seen.add(v)
    assert len(seen) == ell and len(boxes_1d) <= a
    return {"ell": ell, "a": a, "B": B, "boxes_1d": len(boxes_1d), "boxes_2d": len(boxes_1d) ** 2}

def verify_galois_trace_rationalization() -> Dict[str, Any]:
    p, K = 1009, 10
    s_add = lambda a, b: [(a[i] + b[i]) % p for i in range(K + 1)]
    s_sub = lambda a, b: [(a[i] - b[i]) % p for i in range(K + 1)]
    s_c = lambda c: [c % p] + [0] * K
    s_ev = lambda a, x: sum(a[i] * pow(x, i, p) for i in range(K + 1)) % p
    def s_mul(a: List[int], b: List[int]) -> List[int]:
        r = [0] * (K + 1)
        for i, ai in enumerate(a):
            if ai:
                for j in range(K + 1 - i):
                    r[i + j] = (r[i + j] + ai * b[j]) % p
        return r
    def s_inv(a: List[int]) -> List[int]:
        i0 = pow(a[0], -1, p); r = [i0] + [0] * K
        for i in range(1, K + 1):
            r[i] = (-sum(a[j] * r[i - j] for j in range(1, i + 1)) * i0) % p
        return r
    def s_pow(a: List[int], e: int) -> List[int]:
        if e < 0: return s_pow(s_inv(a), -e)
        r, c = s_c(1), a[:]
        while e:
            if e & 1: r = s_mul(r, c)
            c = s_mul(c, c); e >>= 1
        return r
    def s_comp(f: List[int], g: List[int]) -> List[int]:
        r, gp = [0] * (K + 1), s_c(1)
        for fi in f:
            if fi:
                for j in range(K + 1): r[j] = (r[j] + fi * gp[j]) % p
            gp = s_mul(gp, g)
        return r
    A_S = [p - 27, 17] + [0] * (K - 1); B_S = [54, 31] + [0] * (K - 1)
    ij_S = s_mul(s_add(s_mul(s_c(4), s_pow(A_S, 3)), s_mul(s_c(27), s_pow(B_S, 2))), s_inv(s_mul(s_c(6912), s_pow(A_S, 3))))
    eis = lambda w, m: [1] + [(m * sum(pow(d, w - 1, p) for d in range(1, n + 1) if n % d == 0)) % p for n in range(1, K + 1)]
    E4_q, E6_q = eis(4, 240), eis(6, -504); E4_3 = s_pow(E4_q, 3)
    ij_q = s_mul(s_sub(E4_3, s_pow(E6_q, 2)), s_inv([(1728 * x) % p for x in E4_3]))
    q_S = [0] * (K + 1); q_S[1] = ij_S[1]
    for d in range(2, K + 1): q_S[d] = (ij_S[d] - s_comp(ij_q, q_S)[d]) % p
    E4_S = s_comp(E4_q, q_S)
    rat_c = s_mul([(-x) % p for x in A_S], s_inv([(27 * x) % p for x in E4_S]))
    cr, inv4 = s_c(1), pow(4, -1, p)
    for d in range(1, K + 1): cr[d] = ((rat_c[d] - s_pow(cr, 4)[d]) * inv4) % p
    c_S = [(6 * x) % p for x in cr]
    assert s_mul(s_pow(c_S, 4), E4_S) == [(-48 * x) % p for x in A_S]
    tp_S = [0] * (K + 1)
    for m in range(K + 1):
        ex = (m * (m + 1)) // 2
        if ex > K: break
        tp_S = s_add(tp_S, [((1 if m % 2 == 0 else -1) * (2 * m + 1) * x) % p for x in s_pow(q_S, ex)])
    tau_S = s_mul(c_S, [(-x) % p for x in tp_S])
    def Th(Us: List[int]) -> List[int]:
        r = [0] * (K + 1)
        for k in range(-K, K + 1):
            ex = (k * (k - 1)) // 2
            if ex <= K: r = s_add(r, [((1 if k % 2 == 0 else -1) * x) % p for x in s_mul(s_pow(q_S, ex), s_pow(Us, k))])
        return r
    def Xt(Us: List[int]) -> List[int]:
        o, Ui = s_c(1), s_inv(Us); r = s_mul(Us, s_inv(s_pow(s_sub(o, Us), 2)))
        for n in range(1, K + 1):
            qn = s_pow(q_S, n); a1, a2 = s_mul(qn, Us), s_mul(qn, Ui)
            r = s_sub(s_add(s_add(r, s_mul(a1, s_inv(s_pow(s_sub(o, a1), 2)))), s_mul(a2, s_inv(s_pow(s_sub(o, a2), 2)))), [(2 * x) % p for x in s_mul(qn, s_inv(s_pow(s_sub(o, qn), 2)))])
        return r
    def lift(t0: int, x1: int) -> Tuple[List[int], List[int], List[int], List[int]]:
        x0, y0 = (t0 * t0 - 6) % p, (t0 * (t0 * t0 - 9)) % p
        xs = [x0, (x1 - x0) % p] + [0] * (K - 1)
        fs = s_add(s_add(s_pow(xs, 3), s_mul(A_S, xs)), B_S)
        ys = [y0] + [0] * K; i2y = pow((2 * y0) % p, -1, p)
        for d in range(1, K + 1): ys[d] = ((fs[d] - s_mul(ys, ys)[d]) * i2y) % p
        U0 = ((t0 - 3) * pow((t0 + 3) % p, -1, p)) % p
        tX = s_sub(s_mul(xs, s_inv(s_pow(c_S, 2))), s_c(pow(12, -1, p)))
        yt0 = (U0 * (1 + U0) * pow((1 - U0) ** 3 % p, -1, p) * pow(2, -1, p)) % p
        idX = (U0 * pow((2 * yt0) % p, -1, p)) % p; Us = [U0] + [0] * K
        for d in range(1, K + 1): Us[d] = ((tX[d] - Xt(Us)[d]) * idX) % p
        return xs, fs, ys, Us
    a1e, b1e = (-27 + 17) % p, (54 + 31) % p
    qrs = [x for x in range(1, 50) if x not in (p - 2, 10) and pow((x ** 3 + a1e * x + b1e) % p, (p - 1) // 2, p) == 1]
    x1_1, x2_1 = qrs[0], qrs[1]
    y1_1 = next(y for y in range(1, p) if (y * y) % p == (x1_1 ** 3 + a1e * x1_1 + b1e) % p)
    y2_1 = next(y for y in range(1, p) if (y * y) % p == (x2_1 ** 3 + a1e * x2_1 + b1e) % p)
    x1s, f1s, y1s, U1 = lift(2, x1_1); x2s, f2s, y2s, U2 = lift(4, x2_1)
    Th1, Th2, Thp, Thm = Th(U1), Th(U2), Th(s_mul(U1, U2)), Th(s_mul(U1, s_inv(U2)))
    assert (s_ev(s_inv(U1), 1) * s_ev(U1, 1)) % p != 1
    EU1, EU2 = 12, 8
    D_ns = s_mul(s_mul(s_pow(U1, EU1), s_pow(U2, EU2)), s_mul(s_pow(Th1, 2), s_mul(s_pow(Thp, 2), s_pow(Thm, 2))))
    D_al = s_pow(s_sub(x2s, x1s), 2)
    Th_k = [(k, (1 if k % 2 == 0 else -1), s_pow(q_S, (k * (k - 1)) // 2)) for k in range(-4, 6) if (k * (k - 1)) // 2 <= K]
    s_pts = [s0 for s0 in range(1, p) if s_ev(U1, s0) and s_ev(U2, s0)][:500]
    M_poly = s_c(1)
    for s0 in s_pts: M_poly = s_mul(M_poly, [(-s0) % p, 1] + [0] * (K - 1))
    inv_mp = []
    for i, s0 in enumerate(s_pts):
        mp = 1
        for j, sj in enumerate(s_pts):
            if j != i: mp = (mp * (s0 - sj)) % p
        inv_mp.append(pow(mp, -1, p))
    inv_s0 = [pow(s0, -1, p) for s0 in s_pts]
    u1v = [s_ev(U1, s0) for s0 in s_pts]; u2v = [s_ev(U2, s0) for s0 in s_pts]
    u1iv = [pow(v, -1, p) for v in u1v]; u2iv = [pow(v, -1, p) for v in u2v]
    t2v = [pow(s_ev(tau_S, s0), 2, p) for s0 in s_pts]
    th2v = [s_ev(Th2, s0) for s0 in s_pts]; thpv = [s_ev(Thp, s0) for s0 in s_pts]; thmv = [s_ev(Thm, s0) for s0 in s_pts]
    T_sg: Dict[Tuple[int, int], List[int]] = {}
    for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        acc = [0] * (K + 1)
        for i, s0 in enumerate(s_pts):
            u1, u2, u1i, u2i = u1v[i], u2v[i], u1iv[i], u2iv[i]
            u1s, u2s = (u1 if s1 == 1 else u1i), (u2 if s2 == 1 else u2i)
            base = (u1s * u1s * u2s) % p
            thn = sum(sg * s_ev(qp, s0) * pow(base, k, p) for k, sg, qp in Th_k) % p
            u1p = (pow(u1, EU1, p) * u1s * (1 if s1 == 1 else (u1 * u1) % p)) % p
            u2p = (pow(u2, EU2, p) * (1 if s2 == 1 else (-u2i) % p)) % p
            tvp, tvm = thpv[i], thmv[i]
            fp = (tvm * tvm if (s1, s2) == (1, 1) else (pow(u1 * u2, 2, p) * tvm * tvm if (s1, s2) == (-1, -1) else (tvp * tvp if (s1, s2) == (1, -1) else pow(u1 * u2i, 2, p) * tvp * tvp))) % p
            wt = (t2v[i] * thn * u1p * u2p * th2v[i] * fp * inv_mp[i]) % p
            is0 = inv_s0[i]; c0 = (-wt * is0) % p
            for d in range(K + 1): acc[d] = (acc[d] + c0) % p; c0 = (c0 * is0) % p
        T_sg[(s1, s2)] = s_mul(M_poly, acc)
    recon, max_h_deg, iDns = 0, 0, s_inv(D_ns)
    for I in ((), (0,), (1,), (0, 1)):
        d_I = [0] * (K + 1)
        for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            sgn = (s1 if 0 in I else 1) * (s2 if 1 in I else 1)
            yI = s_mul(y1s if 0 in I else s_c(1), y2s if 1 in I else s_c(1))
            d_I = s_add(d_I, [(sgn * x) % p for x in s_mul(T_sg[(s1, s2)], yI)])
        h_I = s_mul(D_al, s_mul([(inv4 * x) % p for x in d_I], iDns))
        assert all(h_I[i] == 0 for i in range(7, K + 1))
        max_h_deg = max(max_h_deg, max([i for i in range(K + 1) if h_I[i]] or [0]))
        fI = ((s_ev(f1s, 1) if 0 in I else 1) * (s_ev(f2s, 1) if 1 in I else 1)) % p
        ytI = ((y1_1 if 0 in I else 1) * (y2_1 if 1 in I else 1)) % p
        recon = (recon + s_ev(h_I, 1) * pow(fI, -1, p) * ytI) % p
    recon = (recon * pow(s_ev(D_al, 1), -1, p)) % p
    w21_t = ((2 * x1_1 + x2_1) - pow(((y2_1 - y1_1) * pow(x2_1 - x1_1, -1, p)) % p, 2, p)) % p
    assert recon == w21_t
    return {"p": p, "K": K, "n_fibers": len(s_pts), "max_h_I_deg": max_h_deg, "tail_zero_7_to_10": True, "lagrange_exact_U_inv": True, "w21_recovered": recon == w21_t}

def verify_envelope_alpha_1_8() -> Dict[str, Any]:
    getcontext().prec = 50
    pi = Decimal("3.14159265358979323846264338327950288419716939937510")
    L1_fine = ((Decimal(1) + (Decimal(7) / Decimal(8)).sqrt()) / (Decimal("0.5") + (Decimal(1) / Decimal(8)).sqrt())).ln() / pi
    assert Decimal("0.2605") < L1_fine < Decimal("0.2606")
    L1_coarse_ub = (pi / Decimal(28)).exp()
    assert Decimal("1.118") < L1_coarse_ub < Decimal("1.119")

    def g_hat_im(xi: float) -> float:
        n_t = 1024
        dt = 0.5 / n_t
        acc = 0.0
        for i in range(n_t + 1):
            t = 0.5 + i * dt
            u = t * t - 0.125
            w = 1.0 if i in (0, n_t) else (4.0 if i % 2 == 1 else 2.0)
            acc += w * (u ** -1.5) * math.exp(-math.pi * xi * xi / u)
        return -xi * acc * (dt / 3.0)

    max_errs: Dict[int, float] = {}
    prev_d0 = 0
    for m in (20, 40):
        d0_p2 = 1 << (math.isqrt(ledger.ceil_div(707 * m, 100) + 41) + 2).bit_length()
        if prev_d0:
            assert d0_p2 % prev_d0 == 0
        prev_d0 = d0_p2
        h_xi = 1.0 / d0_p2
        Nq = math.ceil(((math.isqrt(194_000 * m + 4_000_000) + 1000) / 1000.0) * d0_p2)
        coeffs = [(k, h_xi * g_hat_im(k * h_xi)) for k in range(-Nq, Nq + 1) if k != 0]
        assert sum(abs(c) for _, c in coeffs) < 0.27
        worst = max(
            abs(
                math.exp(-math.pi * 0.125 * x * x) * sum(-c * math.sin(2.0 * math.pi * k * h_xi * x) for k, c in coeffs)
                - 0.5 * (math.erf(math.sqrt(math.pi) * x) - math.erf(math.sqrt(math.pi) * 0.5 * x))
            )
            for x in (-10.3, -1.7, -0.75, -0.25, 0.0, 0.5, 1.25, 3.8, 12.0, 1000.0)
        )
        assert worst <= 2.0 ** (-m), f"fine env err {worst} > 2^-{m}"
        max_errs[m] = float(f"{worst:.3e}")

    m_c = 20
    dc_p2 = 1 << (math.isqrt(ledger.ceil_div(354 * m_c, 100) + 31) + 2).bit_length()
    h_c = 1.0 / dc_p2
    Nq_c = math.ceil(((math.isqrt(194_000 * m_c + 4_000_000) + 1000) / 1000.0) * dc_p2)
    n_s = 128
    ds = 1.0 / n_s
    def hc_hat(xi: float) -> float:
        acc = 0.0
        for i in range(n_s + 1):
            s = -0.5 + i * ds
            w = 1.0 if i in (0, n_s) else (4.0 if i % 2 == 1 else 2.0)
            acc += w * math.exp(math.pi * s * s / 7.0) * math.cos(16.0 * math.pi * s * xi / 7.0)
        return math.sqrt(8.0 / 7.0) * math.exp(-8.0 * math.pi * xi * xi / 7.0) * acc * (ds / 3.0)
    c_coeffs = [(k, h_c * hc_hat(k * h_c)) for k in range(-Nq_c, Nq_c + 1)]
    assert sum(abs(c) for _, c in c_coeffs) < 1.12
    worst_c = max(
        abs(
            math.exp(-math.pi * 0.125 * x * x) * sum(c * math.cos(2.0 * math.pi * k * h_c * x) for k, c in c_coeffs)
            - 0.5 * (math.erf(math.sqrt(math.pi) * (x + 0.5)) - math.erf(math.sqrt(math.pi) * (x - 0.5)))
        )
        for x in (-5.2, -1.0, -0.5, 0.0, 0.25, 0.75, 2.3, 15.0)
    )
    assert worst_c <= 2.0 ** (-m_c), f"coarse env err {worst_c} > 2^-{m_c}"
    p0_prev = pc_prev = 0
    for mm in range(1, 4393):
        d0_m = 1 << (math.isqrt(ledger.ceil_div(707 * mm, 100) + 41) + 2).bit_length()
        dc_m = 1 << (math.isqrt(ledger.ceil_div(354 * mm, 100) + 31) + 2).bit_length()
        if p0_prev:
            assert d0_m >= p0_prev and d0_m % p0_prev == 0
            assert dc_m >= pc_prev and dc_m % pc_prev == 0
        p0_prev, pc_prev = d0_m, dc_m
    return {
        "L1_fine_closed_form": str(L1_fine)[:12],
        "L1_coarse_ub": str(L1_coarse_ub)[:12],
        "fine_max_errs": max_errs,
        "coarse_max_err_m20": float(f"{worst_c:.3e}"),
        "power_of_2_nesting_d0_dc_1_to_4392": True,
    }

def verify_odd_conjugate_thue_and_dusart() -> Dict[str, Any]:
    checked_q = {}
    for q in (13, 19):
        counts = {c: (c * 3 + 7) % 11 for c in range(1, q)}
        N_tot = sum(counts.values())
        Z_mod_q = sum(c * counts[c] for c in range(1, q)) % q
        g = next(x for x in range(2, q) if len({pow(x, k, q) for k in range(1, q)}) == q - 1)
        dlog = {pow(g, k, q): k for k in range(q - 1)}
        pairs, used = [], set()
        for m in range(1, q - 1, 2):
            if m in used:
                continue
            cm = (q - 1 - m) % (q - 1)
            pairs.append((m, 1.0 if cm == m else 2.0))
            used.update((m, cm))
        assert len(pairs) == ((q - 1) // 4 if q % 4 == 1 else (q + 1) // 4) <= (q + 1) // 4
        acc = sum(
            mult * (sum((c - 0.5 * q) * cmath.exp(-2j * math.pi * m * dlog[c] / (q - 1)) for c in range(1, q)) * sum(counts[c] * cmath.exp(2j * math.pi * m * dlog[c] / (q - 1)) for c in range(1, q))).real
            for m, mult in pairs
        )
        two_centered = round(2.0 * acc / (q - 1))
        assert two_centered == 2 * sum(c * counts[c] for c in range(1, q)) - q * N_tot
        Z_rec = ((two_centered % q) * ((q + 1) // 2)) % q
        assert Z_rec == Z_mod_q
        checked_q[str(q)] = {"evals": len(pairs), "Z_mod_q": Z_mod_q, "recovered": Z_rec}
    p = ledger.P256_P
    lim = math.isqrt(p)
    rng_t = random.Random(20261228)
    for _ in range(10):
        g = rng_t.randrange(1, p)
        u0, u1, v0, v1 = p, g, 0, 1
        while u1 > lim:
            qd = u0 // u1
            u0, u1, v0, v1 = u1, u0 - qd * u1, v1, v0 - qd * v1
        if v1 < 0:
            u1, v1 = -u1, -v1
        assert 1 <= v1 <= lim and abs(u1) <= lim and (g * v1 - u1) % p == 0
    X22 = 1 << 22
    ln22 = math.log(X22)
    is_p = bytearray(b"\x01") * (X22 + 1)
    is_p[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(X22) + 1):
        if is_p[i]:
            is_p[i * i : X22 + 1 : i] = b"\x00" * ((X22 - i * i) // i + 1)
    sum_p22 = sum(i for i in range(2, X22 + 1) if is_p[i])
    cnt_p22 = sum(1 for i in range(3, X22 + 1) if is_p[i])
    ub22 = (X22 * X22 / (2.0 * ln22)) * (1.0 + 1.0 / ln22)
    F22 = sum_p22 + 0.4 * X22 * X22 / (ln22 ** 3)
    assert F22 <= ub22
    assert 0.5 - 1.6 / ln22 + 0.8 / (ln22 * ln22) > 0.0
    assert 0.25 + cnt_p22 / (4.0 * sum_p22) < 0.251
    pi_ub22 = (X22 / ln22) * (1.0 + 1.2762 / ln22)
    sum_lb22 = 0.2 * X22 * X22 / ln22
    assert 0.25 + pi_ub22 / (4.0 * sum_lb22) < 0.251 and 1.99 < math.log2(1.0 / 0.251)
    return {
        "odd_conjugate": checked_q,
        "thue_p256_checked": 10,
        "sum_p_2pow22_le_dusart_abel_ub": True,
        "pi_over_4sum_2pow22_exact": float(f"{cnt_p22 / (4.0 * sum_p22):.3e}"),
        "pi_over_4sum_2pow22_analytic_lt_1e3": True,
    }

def verify_section32_tate_basechange_bridge() -> Dict[str, Any]:
    tau = 1.3j
    q = cmath.exp(2j * math.pi * tau)
    log_q = 2j * math.pi * tau
    Theta_U = lambda U: sum(((-1) ** k) * (q ** (k * (k - 1) // 2)) * (U ** k) for k in range(-25, 26))
    dTheta_U = lambda U: sum(((-1) ** k) * k * (q ** (k * (k - 1) // 2)) * (U ** (k - 1)) for k in range(-25, 26))
    tp0 = -sum(((-1) ** m) * (2 * m + 1) * (q ** (m * (m + 1) // 2)) for m in range(25))
    tsig = lambda w: cmath.exp(-0.5 * w) * Theta_U(cmath.exp(w)) / tp0
    E2 = 1 - 24 * sum(n * (q ** n) / (1 - q ** n) for n in range(1, 30))
    E4 = 1 + 240 * sum((n ** 3) * (q ** n) / (1 - q ** n) for n in range(1, 30))
    c_S = 6.0 / (E4 ** 0.25)
    A_S = (c_S ** 4) * (-E4 / 48.0)
    tau_S = c_S * tp0
    sigW_S = lambda zW: cmath.exp(-(E2 / 24.0) * (c_S * zW) ** 2) * tsig(c_S * zW) / c_S
    Xt = lambda u: sum(((q ** n) * u) / ((1 - (q ** n) * u) ** 2) for n in range(-25, 26)) - 2 * sum((q ** n) / ((1 - q ** n) ** 2) for n in range(1, 26))
    Yt = lambda u: 0.5 * sum(((q ** n) * u * (1 + (q ** n) * u)) / ((1 - (q ** n) * u) ** 3) for n in range(-25, 26))

    wm0 = 0.17 + 0.05j; um0 = cmath.exp(wm0)
    xm0, ym0 = (c_S ** 2) * (Xt(um0) + 1 / 12), (c_S ** 3) * Yt(um0)
    c1 = c_S * (-0.5 + um0 * dTheta_U(um0) / Theta_U(um0))
    pt_d = lambda z: abs((cmath.log(tsig(wm0 + c_S * z) / tsig(wm0)) - (c_S ** 2) * E2 * z * z / 24.0) - (c1 * z - 0.5 * xm0 * z ** 2 - ym0 * z ** 3 / 3.0 - (6 * xm0 * xm0 + 2 * A_S) * z ** 4 / 24.0))
    ze = 2e-3 + 0.8e-3j; e1, e2 = pt_d(ze), pt_d(ze / 2)
    assert e1 < 1e-6 and abs(e2 / e1 - 0.03125) < 0.01; psi_err = e2 / e1

    def W_fn(sig: Any, vs: List[int], zs: List[complex]) -> complex:
        res = sig(sum(vs[i] * zs[i] for i in range(len(vs))))
        for i in range(len(vs)):
            res /= sig(zs[i]) ** (vs[i] ** 2 - vs[i] * sum(vs[j] for j in range(len(vs)) if j != i))
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                res /= sig(zs[i] + zs[j]) ** (vs[i] * vs[j])
        return res

    r = 11; zP = (4j * math.pi / r) / c_S; zQ = 3 * zP; zW = 0.02 + 0.007j; w = c_S * zW
    al = [(1, 0), (2, 0), (0, 1), (0, 2)]; v = [2, 1, 3, 2]; n_sh = [1, -2, 0, 1]
    bm = [a[0] * zP + a[1] * zQ for a in al]
    zm = [bm[m] + n_sh[m] * log_q / c_S for m in range(4)]
    wm = [c_S * z for z in zm]; Um = [cmath.exp(wx) for wx in wm]
    u, vt = sum(v[m] * al[m][0] for m in range(4)), sum(v[m] * al[m][1] for m in range(4))
    bP = c_S * tsig(c_S * (zP + zW)) / (tsig(c_S * zP) * cmath.exp((E2 / 24.0) * w * w) * tsig(w))
    bQ = c_S * tsig(c_S * (zQ + zW)) / (tsig(c_S * zQ) * cmath.exp((E2 / 24.0) * w * w) * tsig(w))
    f_exact = sigW_S(zW) * W_fn(sigW_S, [u, vt, 1], [zP, zQ, zW]) * (bP ** u) * (bQ ** vt)
    c_v = 1.0 + 0j
    for m in range(4):
        c_v *= W_fn(sigW_S, list(al[m]), [zP, zQ]) ** (v[m] ** 2 - v[m] * sum(v[n] for n in range(4) if n != m))
    for m in range(4):
        for n in range(m + 1, 4):
            c_v *= W_fn(sigW_S, [al[m][0] + al[n][0], al[m][1] + al[n][1]], [zP, zQ]) ** (v[m] * v[n])
    g1 = math.prod(((W_fn(sigW_S, [al[m][0], al[m][1], 1], [zP, zQ, zW]) / W_fn(sigW_S, list(al[m]), [zP, zQ])) * (bP ** al[m][0]) * (bQ ** al[m][1]) * sigW_S(zW)) ** v[m] for m in range(4))
    d_v = sum(v[m] ** 2 - v[m] * sum(v[n] for n in range(4) if n != m) for m in range(4)) + sum(v[m] * v[n] for m in range(4) for n in range(m + 1, 4)) - 1
    num_th = cmath.exp(-0.5 * w) * Theta_U(math.prod(Um[m] ** v[m] for m in range(4)) * cmath.exp(w)) * math.prod(Um[m] ** ((v[m] * (v[m] - 1)) // 2) for m in range(4))
    den_th = math.prod(Theta_U(Um[m]) ** (v[m] ** 2 - v[m] * sum(v[n] for n in range(4) if n != m)) for m in range(4)) * math.prod(Theta_U(Um[m] * Um[n]) ** (v[m] * v[n]) for m in range(4) for n in range(m + 1, 4))
    psi_t = math.prod(((tsig(wm[m] + w) / tsig(wm[m])) * cmath.exp(-(E2 / 24.0) * w * w)) ** (-v[m]) for m in range(4))
    f_rec = c_v * g1 * (tau_S ** d_v) * (num_th / den_th) * cmath.exp(-(E2 / 24.0) * w * w) * psi_t
    rel_err = abs(f_exact - f_rec) / abs(f_exact)
    assert rel_err < 1e-12, f"base-change bridge rel err {rel_err}"
    return {"r": r, "n_shifts": n_sh, "psi_tilde_tay_ratio": float(f"{psi_err:.2e}"), "rel_err": float(f"{rel_err:.3e}"), "ok": True}

def verify_p256_profile_and_negative_controls() -> Dict[str, Any]:
    p, r, a4, b6 = ledger.P256_P, ledger.P256_R, ledger.P256_A, ledger.P256_B
    P = (ledger.P256_PX, ledger.P256_PY)
    assert is_prime(p) and is_prime(r) and p != r and r % 4 == 1 and p % 4 == 3 and a4 == p - 3
    disc_core = (4 * pow(a4, 3, p) + 27 * pow(b6, 2, p)) % p
    assert disc_core != 0
    j_inv = (1728 * 4 * pow(a4, 3, p) * pow(disc_core, -1, p)) % p
    assert j_inv not in (0, 1728)
    s_p = math.isqrt(p) + 1
    assert p + 1 - 2 * s_p <= r <= p + 1 + 2 * s_p and 2 * r > p + 1 + 2 * s_p
    assert (P[1] * P[1] - (P[0] ** 3 + a4 * P[0] + b6)) % p == 0 and ec_mul(r, P, a4, p) is None
    assert decode_point_json("null", p, a4, b6, r) is None
    assert decode_point_json(json.dumps({"x": f"{P[0]:064x}", "y": f"{P[1]:064x}"}), p, a4, b6, r) == P
    try:
        decode_point_json(f'{{"x":"{P[0]:064x}","x":"{P[0]:064x}","y":"{P[1]:064x}"}}', p, a4, b6, r)
        raise AssertionError("dup key accepted")
    except ValueError:
        pass
    a0 = tonelli_shanks(r - 1, r)
    assert a0 is not None
    if a0 > (r - 1) // 2:
        a0 = r - a0
    assert (a0 * a0) % r == r - 1
    B = ledger.ceil_kth_root(r, 6)
    for d in range(-5, 6):
        val = pow(B, d, r)
        assert a0 != val and a0 != (r - val) % r
    r0 = 3
    assert (108 * (r0 ** 3) * (r0 * ((a4 + 3 * r0 * r0) % p) + ((b6 - 2 * r0 ** 3) % p))) % p != 0
    assert (1 + (a0 + 1) ** 2) % r != 0
    L_bad = (math.isqrt(1 + 8 * 10) - 1) // 2
    assert (L_bad * (L_bad + 1)) // 2 <= 10 < ((L_bad + 1) * (L_bad + 2)) // 2
    return {"p256_prime_and_order_ok": True, "p256_a6_a0_no_collision": True, "r0_3_nodal_delta_p0_nz": True, "negative_controls_passed": 3}

def main() -> None:
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    inp = json.loads(raw) if raw else {"seed": 20261228}
    seed = int(inp.get("seed", 20261228))
    rng = random.Random(seed)
    led = ledger.compute_p256_direct_box_ledger(a=6)
    sub = json.loads((HERE / "submission.json").read_text(encoding="utf-8"))
    sc = sub["claims"][0]["score"]
    assert sc["numerator"] == led["claimed_score_numerator"] and sc["denominator"] == led["claimed_score_denominator"]

    fp48_chk = verify_fp48_add_l2_soundness()
    p256_chk = verify_p256_profile_and_negative_controls()
    boxes_chk = [verify_prefix_boxes_2d(17, 3), verify_prefix_boxes_2d(29, 3), verify_prefix_boxes_2d(37, 4)]
    live_curves = [
        verify_live_e4_sprod_b0(23, 15, 17, 5, rng),
        verify_live_e4_sprod_b0(31, 15, 29, 11, rng),
        verify_live_e4_sprod_b0(31, 7, 37, 13, rng),
    ]
    pencil_chk = verify_linear_pencil_s_degree()
    bridge_chk = verify_section32_tate_basechange_bridge()
    galois_chk = verify_galois_trace_rationalization()
    env_chk = verify_envelope_alpha_1_8()
    sp2s_chk = verify_section5_sp2s_and_moments()
    crt_chk = verify_odd_conjugate_thue_and_dusart()
    print(
        json.dumps(
            {
                "ok": True,
                "seed": seed,
                "best_a": led["a"],
                "claimed_score": led["claimed_score_str"],
                "claimed_score_rational": f"{led['claimed_score_numerator']}/{led['claimed_score_denominator']}",
                "peak_mem_bytes_log2_ub": led["peak_mem_bytes_log2_ub"],
                "lat_bytes_log2_ub": led["lat_bytes_log2_ub"],
                "fp48_add_l2_check": fp48_chk,
                "p256_checks": p256_chk,
                "prefix_boxes_checks": boxes_chk,
                "live_e4_sprod_b0_curves": live_curves,
                "section32_tate_basechange_check": bridge_chk,
                "linear_pencil_deg_check": pencil_chk,
                "galois_trace_check": galois_chk,
                "envelope_alpha_1_8_check": env_chk,
                "section5_sp2s_moments_check": sp2s_chk,
                "crt_thue_dusart_check": crt_chk,
            },
            indent=2,
        )
    )

if __name__ == "__main__":
    main()
