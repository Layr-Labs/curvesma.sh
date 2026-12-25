"""Shared definitions/constants for the BLS12-381 L1 lowmem_n1b2 evidence split.

Readable helper module for l1_experiment.py (part 1 of 3): stdlib imports,
budgets, canonical constants, and shared pure helper functions/classes.
Shipped in the same candidate directory; no network, writes, or external data.
"""
import hashlib
import json
import math
import random
import struct
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

sys.set_int_max_str_digits(100000)
getcontext().prec = 100

CHECKS = []

def check(name, ok, detail=""):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    return bool(ok)

def near(a, b, rel=1e-12):
    return abs(a - b) <= rel * max(1.0, abs(a), abs(b))

# ------------------- canonical geometric-shift/shell constants -------------------
D_L1 = 33473749824754599258488832
N1A_L1 = 151209086550016
N1B_L1 = 2
N2_L1 = 9223913773
PLAN_A_PRIME = 52437899
PLAN_A_M = 2**18 * 11
RADER_NRED = 2**27
P_PLAN_L1 = 19327352832
M0_FROZEN_TILES = 8
PAIRS_NEED_PINNED = 1.3980265621808878
EF_PINNED = 3.7869109054173484
EM_PINNED = 2.3782630978707258
SHELL_TAIL_PINNED = 5.13075479629167e-15
SUCCESS_THRESHOLD = 39.0 / 100.0

# Canonical proof-equation spec asserted by the experiment; the mismatched
# arithmetic-progression two-list narrative is only used as a negative control.
ALGORITHM_SPEC = {
    "algorithm": "geometric_shift_tiled_cyclic_convolution",
    "index_set": "Z_d={0,...,d-1}; H=<omega> <= F_r^*, |H|=d",
    "frozen_list": "c_F[j]=alpha_F+beta_F*omega^j mod r",
    "target_list": "c_T[j]=alpha_T+x*beta_T*omega^j mod r",
    "coset_collision": "exists jF,jT,h in H: alpha_T+x*beta_T*omega^jT=h*(alpha_F+beta_F*omega^jF)",
    "recovery": "x=(h*(alpha_F+beta_F*omega^jF)-alpha_T)*inv(beta_T*omega^jT) mod r",
    "kummer": "Fp2->Fp6->Fp12 sparse-xi normal/dual basis (13/13/28 Fp muls), folded channel k=12",
    "shell": {
        "pairsNeed": "r/d^3=1.3980265621808878",
        "eF": EF_PINNED,
        "eM": EM_PINNED,
        "M0": M0_FROZEN_TILES,
        "tail": SHELL_TAIL_PINNED,
    },
}
FORBIDDEN_AP_TOKENS = (
    "A_i = x + alpha + i*beta",
    "B_j = gamma + j*delta",
    "x_cand = h*(gamma + j*delta) - (alpha + i*beta)",
    "N_{a,beta}(X) / D_beta(X)",
)
MISMATCHED_AP_SPEC = {
    "algorithm": "arithmetic_progression_two_list_rational_series",
    "index_set": "A_i=x+alpha+i*beta, B_j=gamma+j*delta (0<=i,j<M)",
    "frozen_list": "A_i = x + alpha + i*beta",
    "target_list": "B_j = gamma + j*delta",
    "coset_collision": "A_i H = B_j H",
    "recovery": "x_cand = h*(gamma + j*delta) - (alpha + i*beta)",
    "kummer": "none (rational series N_{a,beta}(X) / D_beta(X) with Newton inversion)",
    "shell": {"M0": "unspecified"},
}

def validate_proof_equations(eqs):
    if not isinstance(eqs, dict):
        return False
    if eqs.get("algorithm") != ALGORITHM_SPEC["algorithm"]:
        return False
    for key in ("index_set", "frozen_list", "target_list", "coset_collision", "recovery", "kummer"):
        if eqs.get(key) != ALGORITHM_SPEC[key]:
            return False
    shell = eqs.get("shell")
    if not isinstance(shell, dict):
        return False
    if shell != ALGORITHM_SPEC["shell"]:
        return False
    blob = json.dumps(eqs, sort_keys=True)
    if any(tok in blob for tok in FORBIDDEN_AP_TOKENS):
        return False
    return True

# Shell KRR schedule model copied exactly from the shell K_{R,R} model
# (expected distinct pairs DEFFS[m] per shell, survival exp(-DEFFS/pairsNeed)).
def shell_schedule_model(max_shell=420):
    stepF, deffs = [], [0.0]
    M = P2 = C4 = 0
    for s in range(max_shell):
        def add(du, dv, c4, f_new):
            nonlocal M, P2, C4
            M += 1; P2 += du + dv; C4 += c4; stepF.append(f_new)
            Ddisj = M * (M - 1) / 2 - P2
            Deff = (Ddisj - C4) + 0.5 * P2 + 0.25 * M
            deffs.append(Deff)
        add(0, 0, 0, 2)
        for i in range(s):
            add(s, 1 + i, i * (s + 1), 0)
            add(1 + i, s, i * (s + 1) + 1, 0)
    return stepF, deffs

def shell_expected_counts(pairs_need, max_shell=420):
    stepF, deffs = shell_schedule_model(max_shell)
    eF = eM = tail = 0.0
    shells = 0
    for m, sf in enumerate(stepF):
        surv = math.exp(-deffs[m] / pairs_need)
        if surv < 1e-14:
            tail = surv; break
        eF += sf * surv; eM += surv; tail = surv; shells = m + 1
    return eF, eM, tail, shells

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
    """Exact Fp2 -> Fp6 -> Fp12 tower; adapted from the toy tower model."""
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
    """Fixed-window comb for a fixed Fp12 base (same style as the toy comb model)."""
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

