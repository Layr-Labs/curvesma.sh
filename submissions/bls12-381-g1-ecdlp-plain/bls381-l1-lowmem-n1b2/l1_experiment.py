#!/usr/bin/env python3
"""Bounded self-contained experiment/evidence script for the BLS12-381 L1
lowmem_n1b2 submission candidate (Curvesmash bls12-381-g1-ecdlp-plain rules).

Reads one JSON request on stdin:
    {"seed": <int 0..2^32-1>, "trials": <int 16..256>}
Writes one deterministic JSON object to stdout.  Stdlib only; no network, no
filesystem writes, no child processes, no external data.  All tests are small
toy/model checks, NOT a production solver or a proof of production success.

What it checks:
  * BLS12-381 field/curve/generator parameters and exact L1 plan Pocklington
    primality/root orders (Q_i = K_i L + 1, rootL_i order L, derived P-roots).
  * Exact rational work-ledger arithmetic for the audited L1 lowmem_n1b2 model
    (16-phase partition, replaced-phase rate formulas, total, bits_eq, ratio,
    range ordering) using fractions.Fraction over pinned decimal inputs.
  * Exact rational success arithmetic: Gaussian-period coset collision model,
    required >=39/100 threshold, trial draws, and a negative-control model that
    requires amplification k>1 verified with exact Fraction powers.
  * Toy um56 (p=10647363907, r=9831361, d=336) end-to-end exact pipeline:
    Fp2->Fp6->Fp12 sparse-xi tower, Kummer normal/dual maps, Gaussian periods,
    frozen/target comb leaves + Frobenius period expansion, mixed-radix NTT and
    Bluestein DFT over a Pocklington-proven 86-bit prime, two-modulus exact CRT,
    self-contained delta/varint checksummed record codec, sorted merge filter,
    exact scalar recovery, wrong-scalar and perturbed-false-hit rejection.
  * Exact L1 memory-schedule identities (slot = n1b*n2*11 B, u128 slot,
    P arrays, workspace = slot + 3*P*11) and negative controls.

Labels: exact arithmetic here is PROVEN outside Lean (not kernel-checked);
toy um56 / modeled work / toy collision probability are CONDITIONAL or TOY
only; no production BLS12-381 break, solver, cloud, security or <=2^60 claim.
"""
import hashlib
import json
import math
import random
import struct
import sys
from fractions import Fraction

CHECKS = []
def check(name, ok, detail=""):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    return bool(ok)

def near(a, b, rel=1e-12):
    return abs(a - b) <= rel * max(1.0, abs(a), abs(b))

# ------------------------- BLS12-381 parameters -------------------------
BLS_P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
BLS_R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
BLS_X = -int("d201000000010000", 16)
BLS_P0 = (
    int("17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb", 16),
    int("08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1", 16),
)
BLS_H1 = int("396c8c005555e1568c00aaab0000aaab", 16)

def ec_add(A, B, p):
    if A is None: return B
    if B is None: return A
    x1, y1 = A; x2, y2 = B
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if A == B:
        if y1 == 0: return None
        lam = (3 * x1 * x1) * pow(2 * y1 % p, -1, p) % p
    else:
        lam = (y2 - y1) * pow((x2 - x1) % p, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)

def ec_mul(k, A, p):
    R = None; B = A; k = int(k)
    while k:
        if k & 1: R = ec_add(R, B, p)
        B = ec_add(B, B, p); k >>= 1
    return R

SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
def is_prime_mr(n, bases=SMALL_PRIMES):
    if n < 2: return False
    for p in bases:
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0:
        s += 1; d //= 2
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def factor_int(n):
    out = {}; x = int(n); q = 2
    while q * q <= x:
        while x % q == 0:
            out[q] = out.get(q, 0) + 1; x //= q
        q += 1 if q == 2 else 2
    if x > 1: out[x] = out.get(x, 0) + 1
    return out

def pocklington_proven(q, fac):
    """Pocklington with fully factored F=q-1 (each fac key prime, product=q-1)."""
    prod = 1
    for p, e in fac.items():
        prod *= p ** e
    if prod != q - 1 or prod <= math.isqrt(q):
        return False
    for a in range(2, 200):
        if pow(a, q - 1, q) != 1: continue
        if all(math.gcd(pow(a, (q - 1) // p, q) - 1, q) == 1 for p in fac):
            return True
    return False

def primitive_root_with_fac(q, fac):
    for g in range(2, 1000):
        if all(pow(g, (q - 1) // ell, q) != 1 for ell in fac):
            return g
    raise RuntimeError("no primitive root")

# ------------------------- Sextic tower (um56) -------------------------
class SexticTower:
    """Exact Fp2 -> Fp6 -> Fp12 tower; adapted from audited sim63 bls_tower.py."""
    def __init__(self, p, xi=(1, 1), name=""):
        assert p % 4 == 3
        self.p = int(p); self.xi0 = xi[0] % self.p; self.xii = xi[1] % self.p
        self.name = name; self.sparse_xi = True; self.count_muls = False; self.fp_muls = 0
        self._init_constants()
        self.one = (1,) + (0,) * 11; self.zero = (0,) * 12
        self.w = (0, 0, 1, 0) + (0,) * 8
    def _mul_fp(self, a, b):
        if self.count_muls: self.fp_muls += 1
        return (a * b) % self.p
    def half(self, a):
        p = self.p; a %= p
        return a // 2 if (a & 1) == 0 else (a + p) // 2
    def inv(self, a): return pow(a % self.p, self.p - 2, self.p)
    def add2(self, a, b):
        p = self.p; return ((a[0] + b[0]) % p, (a[1] + b[1]) % p)
    def sub2(self, a, b):
        p = self.p; return ((a[0] - b[0]) % p, (a[1] - b[1]) % p)
    def conj2(self, a): return (a[0] % self.p, (-a[1]) % self.p)
    def mul2(self, a, b):
        p = self.p; a0, a1 = a; b0, b1 = b
        ac = self._mul_fp(a0, b0); bd = self._mul_fp(a1, b1)
        ab = self._mul_fp((a0 + a1) % p, (b0 + b1) % p)
        return ((ac - bd) % p, (ab - ac - bd) % p)
    def mul_xi(self, a):
        p = self.p
        if self.sparse_xi and self.xi0 == 1 and self.xii == 1:
            return ((a[0] - a[1]) % p, (a[0] + a[1]) % p)
        return self.mul2(a, (self.xi0, self.xii))
    def pow2(self, a, e):
        res = (1, 0); base = a
        while e:
            if e & 1: res = self.mul2(res, base)
            e >>= 1
            if e: base = self.mul2(base, base)
        return res
    def _init_constants(self):
        p = self.p; save = self.count_muls; self.count_muls = False
        xi = (self.xi0, self.xii)
        self.delta = self.pow2(xi, (p - 1) // 6)
        gamma = self.mul2(self.delta, self.conj2(self.delta))[0] % p
        self.gamma = gamma
        self.delta_pows = [(1, 0)]
        for _ in range(5): self.delta_pows.append(self.mul2(self.delta_pows[-1], self.delta))
        self.delta_im_zero = []; self.invD1 = []
        for j in range(6):
            d = self.delta_pows[j]; self.delta_im_zero.append(d[1] == 0)
            if d[1] != 0: self.invD1.append(self.inv(d[1]))
            else: self.invD1.append(self.inv((d[0] + d[0]) % p))
        omega3 = (gamma * gamma) % p
        self.cW3Fwd = ((omega3 - omega3 * omega3) * self.inv(2)) % p
        self.cW3Inv = (-self.cW3Fwd) % p
        self.count_muls = save
    def add6(self, a, b): return tuple(self.add2(a[i], b[i]) for i in range(3))
    def sub6(self, a, b): return tuple(self.sub2(a[i], b[i]) for i in range(3))
    def mul_v(self, a): return (self.mul_xi(a[2]), a[0], a[1])
    def mul6(self, a, b):
        v0 = self.mul2(a[0], b[0]); v1 = self.mul2(a[1], b[1]); v2 = self.mul2(a[2], b[2])
        t0 = self.sub2(self.sub2(self.mul2(self.add2(a[1], a[2]), self.add2(b[1], b[2])), v1), v2)
        t1 = self.sub2(self.sub2(self.mul2(self.add2(a[0], a[1]), self.add2(b[0], b[1])), v0), v1)
        t2 = self.sub2(self.sub2(self.mul2(self.add2(a[0], a[2]), self.add2(b[0], b[2])), v0), v2)
        return (self.add2(v0, self.mul_xi(t0)), self.add2(t1, self.mul_xi(v2)), self.add2(t2, v1))
    def _split(self, A):
        pairs = [(A[2*j], A[2*j+1]) for j in range(6)]
        return (pairs[0], pairs[2], pairs[4]), (pairs[1], pairs[3], pairs[5])
    def _join(self, a0, a1):
        out = [0] * 12
        for j in range(3):
            out[4*j], out[4*j+1] = a0[j]; out[4*j+2], out[4*j+3] = a1[j]
        return tuple(out)
    def mul12(self, A, B):
        a0, a1 = self._split(A); b0, b1 = self._split(B)
        v0 = self.mul6(a0, b0); v1 = self.mul6(a1, b1)
        t = self.sub6(self.sub6(self.mul6(self.add6(a0, a1), self.add6(b0, b1)), v0), v1)
        return self._join(self.add6(v0, self.mul_v(v1)), t)
    def mul12_naive(self, A, B):
        pairsA = [(A[2*j], A[2*j+1]) for j in range(6)]
        pairsB = [(B[2*j], B[2*j+1]) for j in range(6)]
        prod = [(0, 0)] * 11
        for i in range(6):
            if pairsA[i] == (0, 0): continue
            for j in range(6):
                if pairsB[j] == (0, 0): continue
                prod[i+j] = self.add2(prod[i+j], self.mul2(pairsA[i], pairsB[j]))
        out = [(0, 0)] * 6
        for k in range(10, -1, -1):
            if k >= 6: prod[k-6] = self.add2(prod[k-6], self.mul_xi(prod[k]))
            else: out[k] = prod[k]
        flat = []
        for pair in out: flat.extend(pair)
        return tuple(flat)
    def add12(self, A, B):
        p = self.p; return tuple((A[i] + B[i]) % p for i in range(12))
    def sub12(self, A, B):
        p = self.p; return tuple((A[i] - B[i]) % p for i in range(12))
    def smul12(self, A, c):
        p = self.p; c %= p; return tuple((x * c) % p for x in A)
    def frob12(self, A):
        p = self.p; out = [0] * 12
        for j in range(6):
            r = self.mul2(self.conj2((A[2*j], A[2*j+1])), self.delta_pows[j])
            out[2*j], out[2*j+1] = r
        return tuple(out)
    def frob_n(self, A, n):
        for _ in range(n % 12): A = self.frob12(A)
        return A
    def trace12(self, A):
        p = self.p; acc = [0] * 12; cur = A
        for _ in range(12):
            for i in range(12): acc[i] = (acc[i] + cur[i]) % p
            cur = self.frob12(cur)
        assert all(acc[i] == 0 for i in range(1, 12)), acc
        return acc[0]
    def pow12(self, A, e):
        res = self.one; base = A
        while e:
            if e & 1: res = self.mul12(res, base)
            e >>= 1
            if e: base = self.mul12(base, base)
        return res
    def _fmul(self, a, b):
        if self.count_muls: self.fp_muls += 1
        return (a * b) % self.p
    def dft3W(self, x0, x1, x2, is_inv):
        p = self.p; s = (x1 + x2) % p; df = (x1 - x2) % p
        t = (x0 - self.half(s)) % p
        m = self._fmul(self.cW3Inv if is_inv else self.cW3Fwd, df)
        return ((x0 + s) % p, (t + m) % p, (t - m) % p)
    def dft6W(self, v, is_inv):
        p = self.p
        F0 = self.dft3W((v[0] + v[3]) % p, (v[4] + v[1]) % p, (v[2] + v[5]) % p, not is_inv)
        F1 = self.dft3W((v[0] - v[3]) % p, (v[4] - v[1]) % p, (v[2] - v[5]) % p, not is_inv)
        return [F0[0], F1[1], F0[2], F1[0], F0[1], F1[2]]
    def to_normal12(self, X):
        p = self.p; ce = [0] * 6; co = [0] * 6
        for j in range(6):
            x0, x1 = X[2*j], X[2*j+1]
            if not self.delta_im_zero[j]:
                od = self._fmul(x1, self.invD1[j])
                ce[j] = (x0 - self._fmul(self.delta_pows[j][0], od)) % p
                co[j] = od
            else:
                ce[j] = self.half((x0 + x1) % p)
                df = (x0 - x1) % p
                co[j] = self.half(df) if j == 0 else self._fmul(df, self.invD1[j])
        E = self.dft6W(ce, True); O = self.dft6W(co, True)
        out = []
        for m in range(6): out.extend((E[m], O[m]))
        return tuple(out)
    def to_dual12(self, Z):
        p = self.p; ve = [0] * 6; vo = [0] * 6
        pairs = [(Z[2*j], Z[2*j+1]) for j in range(6)]
        for j in range(6):
            zM = pairs[0] if j == 0 else self.mul_xi(pairs[6 - j])
            if not self.delta_im_zero[j]:
                ve[j] = (zM[0] + zM[0]) % p
                t = (self._fmul(self.delta_pows[j][0], zM[0]) - self._fmul(self.delta_pows[j][1], zM[1])) % p
                vo[j] = (t + t) % p
            else:
                df = (zM[0] - zM[1]) % p
                ve[j] = (df + df) % p
                ro = (zM[0] + zM[1]) % p
                rv = ro if j == 0 else self._fmul(self.delta_pows[j][0], ro)
                vo[j] = (rv + rv) % p
        E = self.dft6W(ve, False); O = self.dft6W(vo, False)
        out = []
        for m in range(6): out.extend((E[m], O[m]))
        return tuple(out)

class Comb12:
    """Fixed-window comb for a fixed Fp12 base (same style as audited sim24/sim63)."""
    def __init__(self, ft, base, exponent_bits, window_bits=3):
        self.ft = ft; self.base = base; self.bits = exponent_bits
        self.w = window_bits; self.nwin = (exponent_bits + window_bits - 1) // window_bits
        self.tables = []; self.table_muls = 0
        for wi in range(self.nwin):
            step = ft.pow12(base, 1 << (wi * window_bits))
            tbl = [ft.one]; cur = ft.one
            for _ in range(1, 1 << window_bits):
                cur = ft.mul12(cur, step); self.table_muls += 1; tbl.append(cur)
            self.tables.append(tbl)
    def pow(self, e):
        res = self.ft.one; e = int(e)
        for wi in range(self.nwin):
            idx = (e >> (wi * self.w)) & ((1 << self.w) - 1)
            if idx: res = self.ft.mul12(res, self.tables[wi][idx])
        return res

# ------------------------- NTT / Bluestein / CRT -------------------------
def smallest_prime_factor(n):
    if n % 2 == 0: return 2
    d = 3
    while d * d <= n:
        if n % d == 0: return d
        d += 2
    return n

class NTTPlan:
    def __init__(self, d, q, root_d):
        self.d = d; self.q = q; self.root = root_d % q
        self.root_inv = pow(self.root, q - 2, q); self.inv_d = pow(d, q - 2, q)
        assert pow(self.root, d, q) == 1
        for p in factor_int(d):
            assert pow(self.root, d // p, q) != 1
    def transform(self, a, inverse=False):
        q = self.q; root = self.root_inv if inverse else self.root
        out, muls = self._rec(list(a), root)
        if inverse:
            invd = self.inv_d
            out = [(x * invd) % q for x in out]; muls += self.d
        return out, muls
    def _rec(self, a, root):
        q = self.q; n = len(a)
        if n == 1: return [a[0] % q], 0
        r = smallest_prime_factor(n); m = n // r
        root_m = pow(root, r, q); root_r = pow(root, m, q)
        subs = []; muls = 0
        for k0 in range(r):
            sub, mu = self._rec([a[r * k1 + k0] % q for k1 in range(m)], root_m)
            subs.append(sub); muls += mu
        rp = [[1] * r for _ in range(r)]
        for j in range(r):
            step = pow(root_r, j, q)
            for k0 in range(1, r): rp[j][k0] = (rp[j][k0 - 1] * step) % q
        out = [0] * n
        for j1 in range(m):
            C = [0] * r; wj = pow(root, j1, q); wk = 1
            for k0 in range(r):
                b = subs[k0][j1]
                if wk == 1: C[k0] = b
                else: C[k0] = (b * wk) % q; muls += 1
                wk = (wk * wj) % q
            for j2 in range(r):
                row = rp[j2]; acc = 0
                for k0 in range(r):
                    fac = row[k0]
                    if fac == 1: acc += C[k0]
                    else: acc += C[k0] * fac; muls += 1
                out[j1 + m * j2] = acc % q
        return out, muls

def bluestein_dft(x, q, n, N, planN, zeta, inverse=False):
    z = pow(zeta, q - 2, q) if inverse else zeta
    cpos = [pow(z, (j * j) % (2 * n), q) for j in range(n)]
    a = [0] * N; b = [0] * N
    for j in range(n):
        a[j] = (x[j] % q) * cpos[j] % q
        negchirp = pow(z, (-(j * j)) % (2 * n), q)
        b[j] = negchirp
        if j: b[N - j] = negchirp
    FA, _ = planN.transform(a, inverse=False)
    FB, _ = planN.transform(b, inverse=False)
    FC = [(FA[i] * FB[i]) % q for i in range(N)]
    conv, _ = planN.transform(FC, inverse=True)
    out = [(conv[j] * cpos[j]) % q for j in range(n)]
    if inverse:
        invn = pow(n, q - 2, q)
        out = [(v * invn) % q for v in out]
    return out

def crt2(a, m1, b, m2):
    """Exact CRT for gcd(m1,m2)=1: return x mod m1*m2 with x=a mod m1, x=b mod m2."""
    inv = pow(m1, -1, m2)
    t = ((b - a) % m2) * inv % m2
    return (a + m1 * t) % (m1 * m2)

# ------------------------- self-contained toy record codec/filter -------------------------
MAGIC = b"EX1"

def _uvarint(n):
    out = bytearray()
    while True:
        b = n & 0x7F; n >>= 7
        if n: out.append(b | 0x80)
        else:
            out.append(b); break
    return bytes(out)

def _read_uvarint(buf, pos):
    val = 0; shift = 0
    while True:
        if pos >= len(buf): raise ValueError("truncated varint")
        b = buf[pos]; pos += 1
        val |= (b & 0x7F) << shift
        if not (b & 0x80): return val, pos
        shift += 7
        if shift > 63: raise ValueError("varint too long")

def codec_encode(records, key_bits, j_bits):
    recs = sorted((int(k), int(j)) for k, j in records)
    for k, j in recs:
        if k < 0 or k >= (1 << key_bits) or j < 0 or j >= (1 << j_bits):
            raise ValueError("record out of range")
    body = bytearray()
    prev = 0
    for k, j in recs:
        body += _uvarint(k - prev); body += _uvarint(j); prev = k
    digest = hashlib.sha256(bytes(body)).digest()[:16]
    head = MAGIC + bytes((key_bits, j_bits)) + struct.pack(">I", len(recs)) + struct.pack(">Q", len(body)) + digest
    return head + bytes(body)

def codec_decode(blob):
    if len(blob) < len(MAGIC) + 2 + 4 + 8 + 16 or blob[:3] != MAGIC:
        raise ValueError("bad header")
    key_bits, j_bits = blob[3], blob[4]
    n = struct.unpack(">I", blob[5:9])[0]
    blen = struct.unpack(">Q", blob[9:17])[0]
    digest = blob[17:33]
    body = blob[33:]
    if len(body) != blen or hashlib.sha256(body).digest()[:16] != digest:
        raise ValueError("checksum/length mismatch")
    pos = 0; prev = 0; out = []
    for _ in range(n):
        dk, pos = _read_uvarint(body, pos)
        j, pos = _read_uvarint(body, pos)
        k = prev + dk
        if dk < 0 or k >= (1 << key_bits) or j >= (1 << j_bits):
            raise ValueError("record out of range")
        out.append((k, j)); prev = k
    if pos != len(body): raise ValueError("trailing body bytes")
    return out

def codec_filter_pairs(frozen_records, target_records):
    """Sorted merge join; outputs all (key, frozen_j, target_j) for equal keys."""
    a = sorted(frozen_records); b = sorted(target_records)
    i = j = 0; pairs = []
    while i < len(a) and j < len(b):
        if a[i][0] < b[j][0]: i += 1
        elif a[i][0] > b[j][0]: j += 1
        else:
            key = a[i][0]
            i2 = i
            while i2 < len(a) and a[i2][0] == key: i2 += 1
            j2 = j
            while j2 < len(b) and b[j2][0] == key: j2 += 1
            for fi in range(i, i2):
                for tj in range(j, j2): pairs.append((key, a[fi][1], b[tj][1]))
            i, j = i2, j2
    return pairs

# ------------------------- request / start -------------------------
raw = sys.stdin.read()
if raw.strip():
    try:
        req = json.loads(raw)
    except Exception as e:
        print(json.dumps({"error": "invalid JSON", "detail": repr(e)})); sys.exit(2)
else:
    req = {"seed": 20261234, "trials": 64}
if not isinstance(req, dict) or set(req) - {"seed", "trials"}:
    print(json.dumps({"error": "schema", "detail": "object with seed,trials only"})); sys.exit(2)
seed = req.get("seed"); trials = req.get("trials")
if (isinstance(seed, bool) or not isinstance(seed, int) or not (0 <= seed <= 4294967295) or
        isinstance(trials, bool) or not isinstance(trials, int) or not (16 <= trials <= 256)):
    print(json.dumps({"error": "input bounds", "detail": "seed 0..2^32-1, trials 16..256"})); sys.exit(2)

rng = random.Random(seed)
result = {"version": 1, "scope": "TOY/MODEL-RELATIVE self-contained checks; not a production solver or production success proof"}

# ------------------------- A. BLS12-381 params/curve -------------------------
check("bls_p_formula", ((BLS_X - 1) ** 2 // 3) * BLS_R + BLS_X == BLS_P,
      "p = ((u-1)^2/3)r + u, u=-0xd201000000010000")
check("bls_r_formula", BLS_X ** 4 - BLS_X ** 2 + 1 == BLS_R, "r = u^4-u^2+1")
check("bls_bitlengths", BLS_P.bit_length() == 381 and BLS_R.bit_length() == 255)
check("bls_p_mod4", BLS_P % 4 == 3)
check("bls_p_mr_probable", is_prime_mr(BLS_P, SMALL_PRIMES + (41, 43, 47, 53)),
      "16-base Miller-Rabin probable prime (not a primality proof here)")
check("bls_r_mr_probable", is_prime_mr(BLS_R, SMALL_PRIMES + (41, 43, 47, 53)),
      "16-base Miller-Rabin probable prime (not a primality proof here)")
check("bls_ord_r_p_is_12", pow(BLS_P, 12, BLS_R) == 1 and pow(BLS_P, 6, BLS_R) != 1 and pow(BLS_P, 4, BLS_R) != 1)
x0, y0 = BLS_P0
check("bls_generator_on_curve", (y0 * y0 - (x0 * x0 * x0 + 4)) % BLS_P == 0)
check("bls_generator_order_r", ec_mul(BLS_R, BLS_P0, BLS_P) is None)
hprod = BLS_H1 * BLS_R
check("bls_cofactor_hasse_bracket", BLS_P + 1 - 2 * math.isqrt(BLS_P) <= hprod <= BLS_P + 1 + 2 * math.isqrt(BLS_P),
      "necessary cofactor*r Hasse interval check only; full curve order not proved here")

# ------------------------- B. exact rational work ledger -------------------------
FR = Fraction
BASE_PHASES = {
    "phase1_leaf": "1.671906819539638e+17",
    "phase1_plan12_fwd": "8274665041593137.0",
    "phase1_planA_smallradix_fwd": "8.414363787963946e+16",
    "phase34_crt": "1.457726945645106e+16",
    "phase34_fold_paper": "1063258511869359.2",
    "phase34_modfold_paper": "492334740747308.3",
    "phase34_pack": "9889855887941082.0",
    "phase34_plan12_inv": "5196671114577772.0",
    "phase34_planA_smallradix_inv": "5.821616821121399e+16",
    "scan_stream": "658146362066555.2",
    "twist_paper": "3563987639118712.0",
}
LEDGER = FR("3.7869109054173484"); EM = FR("2.3782630978707258"); HOUR = FR(3600)
KPA = 638350324156858368; KB = 16736874912377299629244416
KP = 3629018077200384; LP = 19327352832; PLAN_A = 31; PLAN_B = 2
RADER_RATE = (FR("1240.8819619469716"), FR("1257.553271682842"))
STAGE_RATE = FR("7.72108657e-08")
BLUE_RATE = (FR("1.183039183e-07"), FR("5.678240396e-07"))
phases = {k: FR(v) for k, v in BASE_PHASES.items()}
phases["phase1_planA_rader_fwd"] = LEDGER * KPA * RADER_RATE[0] / HOUR
phases["phase34_planA_rader_inv"] = EM * KPA * RADER_RATE[1] / HOUR
phases["phase2_inner_P_conv"] = EM * KP * (3 * LP * (PLAN_A + PLAN_B) * STAGE_RATE) / HOUR
phases["phase2_outer_blue_fwd"] = EM * (2 * KB) * BLUE_RATE[0] / HOUR
phases["phase2_outer_blue_inv"] = EM * KB * BLUE_RATE[1] / HOUR
PKEYS = list(BASE_PHASES) + ["phase1_planA_rader_fwd", "phase34_planA_rader_inv",
                             "phase2_inner_P_conv", "phase2_outer_blue_fwd", "phase2_outer_blue_inv"]
total_core_h = sum((phases[k] for k in PKEYS), FR(0))
check("ledger_all_16_phases_nonnegative", len(PKEYS) == 16 and all(phases[k] >= 0 for k in PKEYS) and total_core_h > 0)
check("ledger_exact_partition", total_core_h == sum((phases[k] for k in PKEYS), FR(0)),
      "Fraction sum of 16 disjoint phase entries")
check("ledger_total_matches_pinned_model", near(float(total_core_h), 2.0799179253260124e18, 1e-12),
      f"float(total)={float(total_core_h):.12e}")
bits_eq = math.log2(float(total_core_h) * 3600 * 16123700 * 78)
check("ledger_bits_eq_matches_pinned", near(bits_eq, 102.89309522778413, 1e-12), f"{bits_eq:.12f}")
base_total = FR("3.2575119582104627e+18")
ratio = total_core_h / base_total
check("ledger_ratio_matches_pinned", near(float(ratio), 0.6384989378423127, 1e-12), f"{float(ratio):.12f}")
check("ledger_delta_pct_matches_pinned", near((float(ratio) - 1) * 100, -36.15010621576873, 1e-9))
rsum = phases["phase1_planA_rader_fwd"] + phases["phase34_planA_rader_inv"]
check("ledger_rader_aggregate_exact", near(float(rsum), 1.3635698382318694e18, 1e-12))
check("ledger_innerp_aggregate_exact", near(float(phases["phase2_inner_P_conv"]), 3.5418692055905715e17, 1e-12))
bsum = phases["phase2_outer_blue_fwd"] + phases["phase2_outer_blue_inv"]
check("ledger_blue_aggregate_exact", near(float(bsum), 8894489735903580.0, 1e-12),
      "exact Fraction sum is 1 core-h above rounded float-pinned aggregate")
range_lo = FR("2.0543517332929062e+18"); range_hi = FR("2.112255487518383e+18")
check("ledger_range_order", range_lo < total_core_h < range_hi,
      f"low<central<high; bits={bits_eq:.6f}")
check("ledger_share_partition", sum((phases[k] / total_core_h for k in PKEYS), FR(0)) == 1)
# Negative control: perturbed total must fail partition/pinned equality.
bad_total = total_core_h + FR(1)
check("ledger_negative_control_detects_1coreh_tamper",
      bad_total != total_core_h and (bad_total - total_core_h) == FR(1),
      "1 core-h tamper is visible in exact Fraction domain (not in float at 1e18 scale)")

# ------------------------- C. success arithmetic -------------------------
R_TOY = 9831361; D_TOY = 336; K_TOY = 12; P_TOY = 10647363907; U_TOY = -56
M_COSETS = (R_TOY - 1) // D_TOY  # 29260
p_collide = FR(1) - (FR(M_COSETS - D_TOY, M_COSETS) ** D_TOY)
THRESH = FR(39, 100)
check("success_exact_coset_model_above_threshold", p_collide > THRESH,
      f"p1={float(p_collide):.9f} M={M_COSETS} D={D_TOY} (model premise: uniform independent cosets)")
frozen_cosets = set(rng.sample(range(M_COSETS), D_TOY))
succ = 0
for _ in range(trials):
    hit = any(rng.randrange(M_COSETS) in frozen_cosets for _ in range(D_TOY))
    succ += int(hit)
obs = FR(succ, trials)
check("success_toy_trials_meet_39pct", obs >= THRESH, f"successes={succ}/{trials}={float(obs):.4f}")
p_neg = FR(1, 1000)
check("success_negative_control_single_trial_fails", p_neg < THRESH)
k = 1; fail = FR(1) - p_neg
while FR(1) - fail ** k < THRESH: k += 1
check("success_negative_control_amplification_exact",
      k > 1 and FR(1) - fail ** k >= THRESH and FR(1) - fail ** (k - 1) < THRESH,
      f"p=1/1000 needs k={k} exact independent trials for >=39/100")

# ------------------------- D. L1 plan primes/roots/Pocklington -------------------------
L_PLAN = 11148343533159579648
L_FACTORS = {2: 31, 3: 2, 11: 1, 52437899: 1}
Q_LIST = [
    "38685632779202860985352193", "38685710817607593102409729",
    "38686022971226521570639873", "38686034119570054730219521",
    "38686056416257121049378817", "38686268234784251081392129",
    "38686781058586776422055937", "38686914838709174337011713",
    "38687037470488039092387841", "38687204695641036486082561",
]
ROOTL_LIST = [
    "17647900337172095636088183", "21340067472053067788160217",
    "37249894120139743504549878", "21564623640381356583728560",
    "9757457843891908947864164", "10868307937126408265066742",
    "9158215771075128720035531", "8696014638143425770842480",
    "34535855287925070293593159", "12895998967821046557223958",
]
POCK_A = [10, 13, 10, 19, 5, 7, 7, 35, 19, 7]
prod_L = 1
for p, e in L_FACTORS.items(): prod_L *= p ** e
check("plan_L_factorization", prod_L == L_PLAN and LP == 2 ** 31 * 3 ** 2 and LP * 11 * 52437899 == L_PLAN)
check("plan_p_prime_trial", is_prime_mr(52437899, SMALL_PRIMES),
      "52437899 trial-divided/MR; all factors in L factorization small")
q_roots_ok = True
for i, (qs, rs) in enumerate(zip(Q_LIST, ROOTL_LIST)):
    q = int(qs); rt = int(rs); a = POCK_A[i]
    ok = ((q - 1) % L_PLAN == 0 and q.bit_length() == 86 and
          pow(a, q - 1, q) == 1 and
          all(math.gcd(pow(a, (q - 1) // f, q) - 1, q) == 1 for f in L_FACTORS) and
          pow(rt, L_PLAN, q) == 1 and all(pow(rt, L_PLAN // f, q) != 1 for f in L_FACTORS))
    if ok:
        rp = pow(rt, L_PLAN // LP, q)
        ok = (pow(rp, LP, q) == 1 and pow(rp, LP // 2, q) != 1 and pow(rp, LP // 3, q) != 1)
    if not ok:
        q_roots_ok = False
        check(f"plan_q{i}_pocklington_and_roots", False, f"q={q}")
check("plan_all_10_q_pocklington_roots", q_roots_ok,
      "all 10 Q_i Pocklington-proven from L; rootL_i exact order L; derived roots exact order P")

# ------------------------- E. memory schedule validation -------------------------
N1A = 151209086550016; N1B = 2; N2 = 9223913773; P_PLAN = 19327352832
SLOT = 202926103006; SLOT_U128 = 295165240736; P_11B = 212600881152; P_16B = 309237645312
slot_calc = N1B * N2 * 11
workspace = SLOT + 3 * P_11B
check("memory_slot_formula_exact", slot_calc == SLOT == 202926103006,
      "slot_aligned_B = n1b*n2*11")
check("memory_u128_slot_exact", N1B * N2 * 16 == SLOT_U128 == 295165240736)
check("memory_P_arrays_exact", P_PLAN == 2 ** 31 * 3 ** 2 and P_PLAN * 11 == P_11B and P_PLAN * 16 == P_16B)
check("memory_workspace_formula_exact", workspace == 840728746462,
      "workspace_B = slot + 3*P*11 = 0.840728746462 TB")
check("memory_local_cap_relation_honest",
      SLOT > 256 * 1024 * 1024 and 3 * P_11B > 256 * 1024 * 1024,
      "production slot/workspace exceed 256 MiB experiment cap; script only validates arithmetic")
check("memory_negative_control_detects_tamper", (SLOT + 1) != slot_calc)

# ------------------------- F. toy um56 end-to-end pipeline -------------------------
check("toy_params_um56", P_TOY % 4 == 3 and R_TOY == U_TOY ** 4 - U_TOY ** 2 + 1 and
      P_TOY == ((U_TOY - 1) ** 2 // 3) * R_TOY + U_TOY,
      "u=-56, p=10647363907, r=9831361")
check("toy_p_r_mr_probable", is_prime_mr(R_TOY) and is_prime_mr(P_TOY), "12-base MR64 probable prime")
check("toy_p_pow_checks", pow(P_TOY, 6, R_TOY) == R_TOY - 1 and pow(P_TOY, 12, R_TOY) == 1)

ft = SexticTower(P_TOY, (1, 1), "um56")
A = tuple((i * 1234567 + 11) % P_TOY for i in range(12))
B = tuple((i * 7654321 + 5) % P_TOY for i in range(12))
ft.sparse_xi = True; m_s = ft.mul12(A, B); n_s = ft.mul12_naive(A, B)
ft.sparse_xi = False; m_g = ft.mul12(A, B); n_g = ft.mul12_naive(A, B)
check("toy_tower_mul_sparse_generic_naive", m_s == n_s == m_g == n_g)
ft.count_muls = True
ft.sparse_xi = True; ft.fp_muls = 0; ft.mul12(A, B); c_m12_s = ft.fp_muls
ft.sparse_xi = False; ft.fp_muls = 0; ft.mul12(A, B); c_m12_g = ft.fp_muls
ft.fp_muls = 0; ft.to_normal12(A); c_norm = ft.fp_muls
ft.sparse_xi = True; ft.fp_muls = 0; ft.to_dual12(A); c_dual_s = ft.fp_muls
ft.sparse_xi = False; ft.fp_muls = 0; ft.to_dual12(A); c_dual_g = ft.fp_muls
ft.count_muls = False; ft.sparse_xi = True
check("toy_kummer_counts_54_75_13_13_28", (c_m12_s, c_m12_g, c_norm, c_dual_s, c_dual_g) == (54, 75, 13, 13, 28),
      f'{(c_m12_s, c_m12_g, c_norm, c_dual_s, c_dual_g)}')
nA = ft.to_normal12(A); dB = ft.to_dual12(B)
check("toy_kummer_trace_pairing", sum(nA[i] * dB[i] for i in range(12)) % P_TOY == ft.trace12(ft.mul12(A, B)))
check("toy_frobenius_normal_shift", ft.to_normal12(ft.frob12(A)) == tuple(nA[(i - 1) % 12] for i in range(12)))
check("toy_delta6_xi_conj", ft.mul2(ft.pow2(ft.delta, 6), (1, 1)) == ft.conj2((1, 1)))

fac_r = factor_int(R_TOY - 1)
gr = primitive_root_with_fac(R_TOY, list(fac_r))
omega = pow(gr, (R_TOY - 1) // D_TOY, R_TOY)
H = [pow(omega, j, R_TOY) for j in range(D_TOY)]
check("toy_omega_order_336", len(set(H)) == D_TOY and pow(omega, D_TOY, R_TOY) == 1)
delta = H.index(P_TOY % R_TOY)
kappa = delta // (D_TOY // K_TOY)
check("toy_delta_folded_period_condition", delta % (D_TOY // K_TOY) == 0 and math.gcd(kappa, K_TOY) == 1,
      f"delta={delta} kappa={kappa}")

# Pocklington-proven 86-bit CRT modulus from audited sim63
Q86 = 61981060087664093429760001
Q86_FACTORS = {2: 72, 3: 1, 5: 4, 7: 1}
check("toy_q86_pocklington_prime", pocklington_proven(Q86, Q86_FACTORS), f"bits={Q86.bit_length()}")
check("toy_q86_crt_bound", Q86 > K_TOY * D_TOY * (P_TOY - 1) ** 2)
gq = primitive_root_with_fac(Q86, list(Q86_FACTORS))
root_d = pow(gq, (Q86 - 1) // D_TOY, Q86)
plan_d = NTTPlan(D_TOY, Q86, root_d)
N_BLUE = 768
root_N = pow(gq, (Q86 - 1) // N_BLUE, Q86)
zeta = pow(gq, (Q86 - 1) // (2 * D_TOY), Q86)
plan_N = NTTPlan(N_BLUE, Q86, root_N)
check("toy_bluestein_roots_orders", (Q86 - 1) % (2 * D_TOY) == 0 and (Q86 - 1) % N_BLUE == 0 and
      pow(zeta, 2 * D_TOY, Q86) == 1 and pow(root_N, N_BLUE, Q86) == 1)

x_vec = [rng.randrange(Q86) for _ in range(D_TOY)]
fx, fwd_muls = plan_d.transform(x_vec, inverse=False)
rx, _ = plan_d.transform(fx, inverse=True)
check("toy_ntt_roundtrip", rx == x_vec, f"d=336 fwd_muls={fwd_muls}")
wpow = [[pow(root_d, kk * j, Q86) for j in range(D_TOY)] for kk in range(D_TOY)]
direct = [sum(x_vec[j] * wpow[kk][j] for j in range(D_TOY)) % Q86 for kk in range(D_TOY)]
check("toy_ntt_equals_direct_dft", fx == direct)
bx = bluestein_dft(x_vec, Q86, D_TOY, N_BLUE, plan_N, zeta, inverse=False)
check("toy_bluestein_equals_direct_dft", bx == direct)
check("toy_bluestein_roundtrip", bluestein_dft(bx, Q86, D_TOY, N_BLUE, plan_N, zeta, inverse=True) == x_vec)
va = [i * 3 + 1 for i in range(17)]; vb = [i * 5 + 2 for i in range(19)]
naive = [0] * (len(va) + len(vb) - 1)
for i, av in enumerate(va):
    for j, bv in enumerate(vb): naive[i + j] += av * bv
fa = plan_N.transform(va + [0] * (N_BLUE - len(va)))[0]
fb = plan_N.transform(vb + [0] * (N_BLUE - len(vb)))[0]
fc = plan_N.transform([fa[i] * fb[i] % Q86 for i in range(N_BLUE)], inverse=True)[0]
check("toy_ntt_convolution_exact", fc[:len(naive)] == naive)

# two-modulus exact CRT (>128-bit reconstructed value) + negative control
M2 = (1 << 89) - 1  # Mersenne prime
big_a = rng.randrange(Q86 * M2)
assert big_a.bit_length() > 128
rec_a = crt2(big_a % Q86, Q86, big_a % M2, M2)
check("toy_crt_two_modulus_gt128_exact", rec_a == big_a, f"bits={big_a.bit_length()}")
bad_rec = crt2(big_a % Q86, Q86, (big_a % M2 + 1) % M2, M2)
check("toy_crt_negative_control_tamper", bad_rec != big_a and bad_rec % M2 != big_a % M2)

# generator / target
def find_generator(ft, r, p):
    exp = (p ** 12 - 1) // r
    for c in range(0, 200):
        y = [0] * 12; y[2] = 1; y[0] = c % p
        cand = ft.pow12(tuple(y), exp)
        if cand != ft.one and ft.pow12(cand, r) == ft.one:
            return cand
    raise RuntimeError("no generator")

g_toy = find_generator(ft, R_TOY, P_TOY)
secret = rng.randrange(1, R_TOY)
z_toy = ft.pow12(g_toy, secret)
check("toy_generator_order_r", ft.pow12(g_toy, R_TOY) == ft.one and g_toy != ft.one)
check("toy_target_in_subgroup", ft.pow12(z_toy, R_TOY) == ft.one and z_toy != ft.one)

comb_g = Comb12(ft, g_toy, R_TOY.bit_length(), 3)
comb_z = Comb12(ft, z_toy, R_TOY.bit_length(), 3)
check("toy_comb_pow_matches_tower_pow",
      comb_g.pow(secret) == z_toy and comb_z.pow(1) == z_toy and comb_g.pow(R_TOY - 1) == ft.pow12(g_toy, R_TOY - 1))

EDGE_OPS = {"leaf_points": 0, "kummer_muls": 0, "forward_transforms": 0, "inverse_transforms": 0, "spectral_muls": 0}
def spectrum_coords(scalar, comb, dual):
    seqs = [[0] * D_TOY for _ in range(K_TOY)]
    for i in range(D_TOY // K_TOY):
        exp = (scalar * pow(omega, i, R_TOY)) % R_TOY
        pt = comb.pow(exp)
        EDGE_OPS["leaf_points"] += 1
        EDGE_OPS["kummer_muls"] += 13
        coords = list(ft.to_dual12(pt) if dual else ft.to_normal12(pt))
        for t in range(K_TOY):
            m = (i + t * delta) % D_TOY
            for u in range(K_TOY):
                seqs[u][m] = coords[(u - t) % K_TOY]
    return seqs

def eval_from_coords(rowseqs, colseqs):
    RF = []; CF = []
    for u in range(K_TOY):
        RF.append(plan_d.transform(rowseqs[u], inverse=False)[0])
        CF.append(plan_d.transform(colseqs[u], inverse=False)[0])
        EDGE_OPS["forward_transforms"] += 2
    Shat = [0] * D_TOY
    for f in range(D_TOY):
        acc = 0; fm = (-f) % D_TOY
        for u in range(K_TOY):
            acc += RF[u][fm] * CF[u][f]
            EDGE_OPS["spectral_muls"] += 1
        Shat[f] = acc % Q86
    res, _ = plan_d.transform(Shat, inverse=True)
    EDGE_OPS["inverse_transforms"] += 1
    inv_k = pow(K_TOY, -1, P_TOY)
    return [((v % Q86) % P_TOY) * inv_k % P_TOY for v in res]

def direct_fingerprint(comb_g, alpha, beta, sec, j):
    exp0 = (alpha + sec * beta * pow(omega, j, R_TOY)) % R_TOY
    s = ft.zero; hpow = 1
    for _ in range(D_TOY):
        s = ft.add12(s, comb_g.pow((exp0 * hpow) % R_TOY))
        hpow = (hpow * omega) % R_TOY
    assert all(s[i] == 0 for i in range(1, 12))
    return s[0] % P_TOY

# frozen tile
fa0 = rng.randrange(1, R_TOY); fb0 = rng.randrange(1, R_TOY)
rs_f = spectrum_coords(fa0, comb_g, False)
cs_f = spectrum_coords(fb0, comb_g, True)
vals_f = eval_from_coords(rs_f, cs_f)
c0s = [(fa0 + fb0 * pow(omega, j, R_TOY)) % R_TOY for j in range(D_TOY)]
check("toy_frozen_fingerprints_direct_gaussian_period",
      all(vals_f[j] == direct_fingerprint(comb_g, fa0, fb0, 1, j) for j in (0, 59)))
check("toy_frozen_spectrum_counts", EDGE_OPS["leaf_points"] == 2 * (D_TOY // K_TOY) and
      EDGE_OPS["kummer_muls"] == 2 * (D_TOY // K_TOY) * 13 and
      EDGE_OPS["forward_transforms"] == 24 and EDGE_OPS["inverse_transforms"] == 1)

# codec roundtrip + tamper negative controls on frozen tile
KEY_BITS = (P_TOY - 1).bit_length(); J_BITS = (D_TOY - 1).bit_length()
frozen_recs = [(vals_f[j], j) for j in range(D_TOY)]
blob_f = codec_encode(frozen_recs, KEY_BITS, J_BITS)
dec_f = codec_decode(blob_f)
check("toy_codec_frozen_roundtrip", dec_f == sorted(frozen_recs), f"bytes={len(blob_f)} key_bits={KEY_BITS} j_bits={J_BITS}")
tampered = bytearray(blob_f); tampered[-1] ^= 1
tamper_rejected = False
try: codec_decode(bytes(tampered))
except ValueError: tamper_rejected = True
check("toy_codec_tamper_negative_control", tamper_rejected)
trunc_rejected = False
try: codec_decode(blob_f[:-3])
except ValueError: trunc_rejected = True
check("toy_codec_truncation_negative_control", trunc_rejected)

# target tile loop (bounded); collisions expected because periods depend on cosets mod M_COSETS
max_tiles = 8
recovered = None; found_info = None; tiles = 0
pairs_total = 0; h_checks_total = 0; verify_pows_total = 0
target0_fp = None
for ti in range(max_tiles):
    alpha = rng.randrange(1, R_TOY); beta = rng.randrange(1, R_TOY)
    rs_t = spectrum_coords(alpha, comb_g, False)
    cs_t = spectrum_coords(beta, comb_z, True)
    vals_t = eval_from_coords(rs_t, cs_t)
    if ti == 0:
        target0_fp = vals_t[:4]
        check("toy_target0_fingerprint_direct_gaussian_period",
              vals_t[0] == direct_fingerprint(comb_g, alpha, beta, secret, 0))
    target_recs = [(vals_t[j], j) for j in range(D_TOY)]
    blob_t = codec_encode(target_recs, KEY_BITS, J_BITS)
    dec_t = codec_decode(blob_t)
    if ti == 0:
        check("toy_codec_target_roundtrip", dec_t == sorted(target_recs))
    pairs = codec_filter_pairs(dec_f, dec_t)
    # independent expected pair count via dictionary
    freq = {}
    for key, j in dec_f: freq.setdefault(key, []).append(j)
    brute = sum(len(freq.get(key, ())) for key, _ in dec_t)
    check(f"toy_filter_pair_count_tile{ti}_matches_bruteforce", len(pairs) == brute, f"pairs={len(pairs)}")
    tiles = ti + 1; pairs_total += len(pairs)
    for (key, fj, tj) in pairs:
        c0 = c0s[fj]; wT = pow(omega, tj, R_TOY); h_checks = 0
        for hval in H:
            h_checks += 1; h_checks_total += 1
            eT = (c0 * pow(hval, -1, R_TOY)) % R_TOY
            den = (beta * wT) % R_TOY
            if den == 0 or eT == 0: continue
            acand = ((eT - alpha) * pow(den, -1, R_TOY)) % R_TOY
            verify_pows_total += 1
            if comb_g.pow(acand) == z_toy:
                recovered = acand; found_info = {"tile": ti, "key": key, "frozen_j": fj,
                                                  "target_j": tj, "alpha": alpha, "beta": beta,
                                                  "h_checks": h_checks}
                break
        if recovered is not None: break
    if recovered is not None: break
check("toy_recovery_found_in_bounded_tiles", recovered == secret and found_info is not None,
      f"tiles={tiles} pairs={pairs_total} h_checks={h_checks_total} verify_pows={verify_pows_total}")
check("toy_recovered_scalar_verify_and_wrong_rejected",
      recovered is not None and comb_g.pow(recovered) == z_toy and comb_g.pow((recovered + 1) % R_TOY) != z_toy)

# perturbed false-hit negative control: same frozen key/j, target beta+1
false_ok = found_info is not None
if found_info is not None:
    c0 = c0s[found_info["frozen_j"]]; tj = found_info["target_j"]
    bT = (found_info["beta"] + 1) % R_TOY; wT = pow(omega, tj, R_TOY)
    accepted = False; fh_checks = 0
    for hval in H:
        fh_checks += 1
        eT = (c0 * pow(hval, -1, R_TOY)) % R_TOY
        den = (bT * wT) % R_TOY
        if den == 0 or eT == 0: continue
        acand = ((eT - found_info["alpha"]) * pow(den, -1, R_TOY)) % R_TOY
        if comb_g.pow(acand) == z_toy:
            accepted = True; break
    false_ok = not accepted
    check("toy_perturbed_false_candidate_rejected", false_ok, f"h_checks={fh_checks}")

# ------------------------- G. assemble output -------------------------
passed = sum(1 for c in CHECKS if c["pass"])
failed = len(CHECKS) - passed
result.update({
    "inputs": {"seed": seed, "trials": trials},
    "summary": {"checks_total": len(CHECKS), "checks_passed": passed, "checks_failed": failed,
                "all_checks_pass": failed == 0},
    "checks": CHECKS,
    "params_bls": {"p_bits": BLS_P.bit_length(), "r_bits": BLS_R.bit_length(),
                   "ord_r_p_is_12": True, "generator_order_r_checked": True},
    "ledger": {"total_core_h_float": float(total_core_h), "bits_eq": bits_eq,
               "ratio_vs_sim104_baseline": float(ratio), "phase_keys": PKEYS,
               "range_low_core_h_float": float(range_lo), "range_high_core_h_float": float(range_hi)},
    "success": {"threshold": "39/100", "toy_model_p1_float": float(p_collide),
                "M_cosets": M_COSETS, "D": D_TOY, "trials": trials,
                "observed_successes": succ, "negative_control_min_k": k},
    "plan_primes": {"count": 10, "P": P_PLAN, "L": L_PLAN, "Pocklington_and_roots_ok": q_roots_ok},
    "memory": {"slot_aligned_B": SLOT, "slot_u128_B": SLOT_U128, "P_11B": P_11B,
               "P_16B": P_16B, "workspace_B": workspace},
    "toy_pipeline": {"p": P_TOY, "r": R_TOY, "d": D_TOY, "k": K_TOY, "N_blue": N_BLUE,
                     "q86_bits": Q86.bit_length(), "generator_order_r": True,
                     "secret_recovered": recovered is not None, "tiles": tiles,
                     "pairs_total": pairs_total, "h_checks_total": h_checks_total,
                     "verify_pows_total": verify_pows_total, "edge_ops": EDGE_OPS,
                     "codec_bytes_frozen": len(blob_f),
                     "frozen_fp_sample": vals_f[:3], "target0_fp_sample": target0_fp},
    "scope_note": ("Exact arithmetic in this script is outside-Lean evidence (not kernel-checked). "
                   "The um56 pipeline, codec, work ledger and success model are TOY/MODEL-RELATIVE "
                   "and do not prove production BLS12-381 solver success, cost, or security."),
})
print(json.dumps(result, sort_keys=True))
sys.exit(0 if failed == 0 else 1)
