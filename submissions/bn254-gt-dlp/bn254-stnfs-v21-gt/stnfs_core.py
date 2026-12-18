"""Core verified primitives for bn254-stnfs-v21: pinned BN254 + OpCounter, C_6/MONIC_M1 algebra, LLL brick geometry, AArch64 emulator."""
import cmath
import hashlib
import math
import os
import random
import struct
from decimal import Decimal, getcontext
from fractions import Fraction

ASM_SHA256 = "5462dc72e346d4b47a2be96ba46d487968387c3e3eaaa02879a8f94682ee49e7"
ASM_BYTES_LEN = 64798

U_PARAM = 0x44e992b44a6909f1
ATE_LOOP = 0x19d797039be763ba8
P = 0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47
R = 0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001
E_HARD = (P**4 - P**2 + 1) // R
P0 = (1, 2)
Q0 = (
    (0x1800deef121f1e76426a00665e5c4479674322d4f75edadd46debd5cd992f6ed,
     0x198e9393920d483a7260bfb731fb5d25f1aa493335a9e71297e485b7aef312c2),
    (0x12c85ea5db8c6deb4aab71808dcb408fe3d1e7690c43d37b4ce6cc0166fa7daa,
     0x090689d0585ff075ec9e99ad690c3395bc4b313370b38ef355acdadcd122975b),
)
G_POLY = [int(h, 16) for h in [
    "28c6e04df059260df7d2d2a1f9b5f77676d1939847852c4ed50d2318744c1d5f",
    "17bb74adab1705c26133af1dac87044a3833ac011018e8158da48382bbd2dcd6",
    "0d3bd72f54d742f78ea9e6015c8ea2f2e7fbb728c9c905ec531dcf7de5b246f0",
    "090cb8ee97e091a667af03882b06c3ecb4e437993cbd1b05b98c7f9dfcfe9c40",
    "016b6d855b5cbf76f9829a309db52f5c442f65ae29f996af59d65f85f4afe78a",
    "0a0272204db51dadc0342bd318b9302a44faec12ff500bdd4d4b012ffe45f36f",
    "084f330485b09e866bc2f2ea2b897394deaf3f12aa31f28cb0552990967d4704",
    "27ed208e7a0b55ae6e710bbfbd2fd922669c026360e37cc5b2ab862411536104",
    "2067586885c3318eeffa1938c754fe3c60224ee5ae15e66af6b5104c47c8c5d8",
    "279db296f9d479292532c7c493d8e0722b6efae42158387564889c79fc038ee3",
    "2b03614464f04dd772d86df88674c270ffc8747ea13e72da95e3594468f222c4",
    "108c19d15f9446f744d0f110405d3856d6cc3bda6c4d537663729f5257628417",
]]

MASK64, MASK32 = (1 << 64) - 1, (1 << 32) - 1
R_MONT_P, R_MONT_R = pow(2, 256, P), pow(2, 256, R)
R_MONT_P_INV = pow(R_MONT_P, P - 2, P)
P_INV = (-pow(P, -1, 1 << 64)) & MASK64
R_INV = (-pow(R, -1, 1 << 64)) & MASK64
MU64_P = (1 << 314) // P
LAM10 = pow(P, 10, R)

H_COEFF = [3, -4, 0, 2, 1, -2, 1]
W_POLY = [0, -2, -1, 0, 1, -1]
B_OH = [[Fraction(1 if j == i else 0) for j in range(6)] for i in range(5)] + [
    [Fraction(0), Fraction(-1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(0), Fraction(1, 3)]
]
V0_COEFFS = [1, 0, 0, 7, 7, 0]  # primitive unimodular O_h vector (det = +1, ||v0||=58.87) for unclipped 7D slices

ALLOWED_BASE_ARMV8A = set(
    "add adds adc adcs sub subs sbc sbcs mul umulh smulh madd udiv sdiv clz asr and ands orr eor lsl lsr extr ubfx "
    "mov cmp csel cset csneg b b.lt b.ge b.eq b.ne b.hs b.lo b.gt b.le b.ls b.hi "
    "cbz cbnz tbz tbnz bl ret ldr str ldp stp ldrb strb".split()
)


class OpCounter:
    """100%-complete primitive counter for BN254 Stage-5 PI verification (zero bare pow)."""
    def __init__(self):
        self.fp_mul = self.fp_add_sub = self.fp12_mul = self._in_fp12 = 0
    def add_fp_mul(self, n=1):
        if self._in_fp12 == 0: self.fp_mul += n
    def add_fp_add_sub(self, n=1):
        if self._in_fp12 == 0: self.fp_add_sub += n
    def add_fp12_mul(self, n=1): self.fp12_mul += n
    def snapshot(self):
        return {"fp_mul": self.fp_mul, "fp_add_sub": self.fp_add_sub, "fp12_mul": self.fp12_mul}
    @staticmethod
    def diff(a, b):
        return {k: a[k] - b[k] for k in ("fp_mul", "fp_add_sub", "fp12_mul")}


ACTIVE_CTR = None


def load_asm_source():
    for base in (os.path.dirname(os.path.abspath(__file__)), "/snapshot/files"):
        cand = os.path.join(base, "kernels_stnfs_v21.s")
        if os.path.isfile(cand):
            with open(cand, "rb") as f: ab = f.read()
            assert len(ab) == ASM_BYTES_LEN and hashlib.sha256(ab).hexdigest() == ASM_SHA256
            return ab.decode("utf-8"), len(ab), ASM_SHA256, cand
    raise FileNotFoundError("kernels_stnfs_v21.s not found")


# ---- 100%-Instrumented BN254 Arithmetic & Optimal Ate Pairing ----
def fp_add(a, b):
    if ACTIVE_CTR is not None: ACTIVE_CTR.add_fp_add_sub(1)
    return (a + b) % P
def fp_sub(a, b):
    if ACTIVE_CTR is not None: ACTIVE_CTR.add_fp_add_sub(1)
    return (a - b) % P
def fp_neg(a):
    if ACTIVE_CTR is not None: ACTIVE_CTR.add_fp_add_sub(1)
    return (-a) % P
def fp_mul(a, b):
    if ACTIVE_CTR is not None: ACTIVE_CTR.add_fp_mul(1)
    return (a * b) % P
def fp_pow(a, e):
    res, base = 1, a % P
    while e > 0:
        if e & 1: res = fp_mul(res, base)
        e >>= 1
        if e > 0: base = fp_mul(base, base)
    return res
def fp_inv(a): return pow(a, -1, P) if ACTIVE_CTR is None else fp_pow(a, P - 2)
def poly_to_tower(c):
    p2 = lambda i: ((c[i] + 9 * c[i + 6]) % P, c[i + 6] % P)
    return ((p2(0), p2(2), p2(4)), (p2(1), p2(3), p2(5)))
def tower_to_poly(T):
    (g0, g1, g2), (h0, h1, h2) = T; c = [0] * 12
    for i, (re, im) in enumerate([g0, h0, g1, h1, g2, h2]): c[i], c[i + 6] = (re - 9 * im) % P, im % P
    return c
def fp2_add(a, b):
    if ACTIVE_CTR is None: return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
    return (fp_add(a[0], b[0]), fp_add(a[1], b[1]))
def fp2_sub(a, b):
    if ACTIVE_CTR is None: return ((a[0] - b[0]) % P, (a[1] - b[1]) % P)
    return (fp_sub(a[0], b[0]), fp_sub(a[1], b[1]))
def fp2_neg(a): return (fp_neg(a[0]), fp_neg(a[1]))
def fp2_conj(a): return (a[0], fp_neg(a[1]))
def fp2_mul(a, b):
    if ACTIVE_CTR is None: return ((a[0]*b[0] - a[1]*b[1]) % P, (a[0]*b[1] + a[1]*b[0]) % P)
    return (fp_sub(fp_mul(a[0], b[0]), fp_mul(a[1], b[1])), fp_add(fp_mul(a[0], b[1]), fp_mul(a[1], b[0])))
def fp2_sq(a):
    if ACTIVE_CTR is None: return (((a[0]+a[1])*(a[0]-a[1])) % P, (2*a[0]*a[1]) % P)
    t = fp_mul(a[0], a[1]); return (fp_mul(fp_add(a[0], a[1]), fp_sub(a[0], a[1])), fp_add(t, t))
def fp2_scale(a, s): return (fp_mul(a[0], s), fp_mul(a[1], s))
def fp2_mul_xi(a):
    a02 = fp_add(a[0], a[0]); a04 = fp_add(a02, a02); a08 = fp_add(a04, a04); a09 = fp_add(a08, a[0])
    a12 = fp_add(a[1], a[1]); a14 = fp_add(a12, a12); a18 = fp_add(a14, a14); a19 = fp_add(a18, a[1])
    return (fp_sub(a09, a[1]), fp_add(a[0], a19))
def fp2_inv(a):
    ni = fp_inv(fp_add(fp_mul(a[0], a[0]), fp_mul(a[1], a[1])))
    return (fp_mul(a[0], ni), fp_neg(fp_mul(a[1], ni)))
def fp2_pow(a, e):
    res, base = (1, 0), a
    while e > 0:
        if e & 1: res = fp2_mul(res, base)
        e >>= 1
        if e > 0: base = fp2_mul(base, base)
    return res
def fp6_add(a, b): return tuple(fp2_add(a[i], b[i]) for i in range(3))
def fp6_sub(a, b): return tuple(fp2_sub(a[i], b[i]) for i in range(3))
def fp6_mul(a, b):
    v0, v1, v2 = fp2_mul(a[0], b[0]), fp2_mul(a[1], b[1]), fp2_mul(a[2], b[2])
    c0 = fp2_add(v0, fp2_mul_xi(fp2_sub(fp2_mul(fp2_add(a[1], a[2]), fp2_add(b[1], b[2])), fp2_add(v1, v2))))
    c1 = fp2_add(fp2_sub(fp2_mul(fp2_add(a[0], a[1]), fp2_add(b[0], b[1])), fp2_add(v0, v1)), fp2_mul_xi(v2))
    c2 = fp2_add(fp2_sub(fp2_mul(fp2_add(a[0], a[2]), fp2_add(b[0], b[2])), fp2_add(v0, v2)), v1)
    return (c0, c1, c2)
def fp6_mul_v(a): return (fp2_mul_xi(a[2]), a[0], a[1])
def fp12_one(): return (((1, 0), (0, 0), (0, 0)), ((0, 0), (0, 0), (0, 0)))
def fp12_mul(a, b):
    if ACTIVE_CTR is not None: ACTIVE_CTR.add_fp12_mul(1); ACTIVE_CTR._in_fp12 += 1
    try:
        v0, v1 = fp6_mul(a[0], b[0]), fp6_mul(a[1], b[1])
        return (fp6_add(v0, fp6_mul_v(v1)), fp6_sub(fp6_mul(fp6_add(a[0], a[1]), fp6_add(b[0], b[1])), fp6_add(v0, v1)))
    finally:
        if ACTIVE_CTR is not None: ACTIVE_CTR._in_fp12 -= 1
def fp12_pow(a, e):
    res, base = fp12_one(), a
    while e > 0:
        if e & 1: res = fp12_mul(res, base)
        e >>= 1
        if e > 0: base = fp12_mul(base, base)
    return res
def g2_on_curve(Q):
    if Q is None: return True
    b2 = fp2_mul((3, 0), fp2_inv((9, 1))); x, y = Q
    return fp2_sq(y) == fp2_add(fp2_mul(fp2_sq(x), x), b2)
def g2_add(A, B):
    if A is None: return B
    if B is None: return A
    x1, y1 = A; x2, y2 = B
    if x1 == x2:
        if y1 != y2 or y1 == (0, 0): return None
        lam = fp2_mul(fp2_scale(fp2_sq(x1), 3), fp2_inv(fp2_scale(y1, 2)))
    else: lam = fp2_mul(fp2_sub(y2, y1), fp2_inv(fp2_sub(x2, x1)))
    x3 = fp2_sub(fp2_sub(fp2_sq(lam), x1), x2)
    return (x3, fp2_sub(fp2_mul(lam, fp2_sub(x1, x3)), y1))
def g2_mul(Q, k):
    res, base = None, Q
    while k > 0:
        if k & 1: res = g2_add(res, base)
        k >>= 1
        if k > 0: base = g2_add(base, base)
    return res
def pairing_bn254(P_pt, Q_pt, stage_log=None):
    if P_pt is None or Q_pt is None: return fp12_one()
    def line_eval(T, Q):
        x1, y1 = T; x2, y2 = Q; xp, yp = P_pt
        lam = fp2_mul(fp2_scale(fp2_sq(x1), 3), fp2_inv(fp2_scale(y1, 2))) if (x1 == x2 and y1 == y2) else fp2_mul(fp2_sub(y2, y1), fp2_inv(fp2_sub(x2, x1)))
        return (((yp, 0), (0, 0), (0, 0)), (fp2_neg(fp2_scale(lam, xp)), fp2_sub(fp2_mul(lam, x1), y1), (0, 0)))
    s0 = ACTIVE_CTR.snapshot() if (ACTIVE_CTR is not None and stage_log is not None) else None
    xi = (9, 1)
    cx1, cy1 = fp2_pow(xi, (P - 1) // 3), fp2_pow(xi, (P - 1) // 2)
    cx2, cy2 = fp2_pow(xi, (P * P - 1) // 3), fp2_pow(xi, (P * P - 1) // 2)
    f, T = fp12_one(), Q_pt
    for i in range(ATE_LOOP.bit_length() - 2, -1, -1):
        f = fp12_mul(fp12_mul(f, f), line_eval(T, T)); T = g2_add(T, T)
        if (ATE_LOOP >> i) & 1: f = fp12_mul(f, line_eval(T, Q_pt)); T = g2_add(T, Q_pt)
    Q1 = (fp2_mul(fp2_conj(Q_pt[0]), cx1), fp2_mul(fp2_conj(Q_pt[1]), cy1))
    Q2n = (fp2_mul(Q_pt[0], cx2), fp2_neg(fp2_mul(Q_pt[1], cy2)))
    f = fp12_mul(f, line_eval(T, Q1)); T = g2_add(T, Q1); f = fp12_mul(f, line_eval(T, Q2n))
    s1 = ACTIVE_CTR.snapshot() if s0 is not None else None
    d = fp6_sub(fp6_mul(f[0], f[0]), fp6_mul_v(fp6_mul(f[1], f[1])))
    t0 = fp2_sub(fp2_sq(d[0]), fp2_mul_xi(fp2_mul(d[1], d[2])))
    t1 = fp2_sub(fp2_mul_xi(fp2_sq(d[2])), fp2_mul(d[0], d[1]))
    t2 = fp2_sub(fp2_sq(d[1]), fp2_mul(d[0], d[2]))
    ni = fp2_inv(fp2_add(fp2_mul(d[0], t0), fp2_mul_xi(fp2_add(fp2_mul(d[2], t1), fp2_mul(d[1], t2)))))
    d_inv = (fp2_mul(t0, ni), fp2_mul(t1, ni), fp2_mul(t2, ni))
    f1 = fp12_mul((f[0], tuple(fp2_neg(x) for x in f[1])), (fp6_mul(f[0], d_inv), fp6_mul(tuple(fp2_neg(x) for x in f[1]), d_inv)))
    cs = [f1[0][0], f1[1][0], f1[0][1], f1[1][1], f1[0][2], f1[1][2]]
    z6 = fp_pow(fp_add(fp_mul(9, 9), fp_mul(1, 1)), (P - 1) // 6)
    zp, out = 1, []
    for i in range(6):
        out.append(cs[i] if i == 0 else fp2_scale(cs[i], zp))
        if i < 5: zp = fp_mul(zp, z6)
    f2 = fp12_mul(((out[0], out[2], out[4]), (out[1], out[3], out[5])), f1)
    s2 = ACTIVE_CTR.snapshot() if s0 is not None else None
    res = fp12_pow(f2, E_HARD)
    if s0 is not None:
        s3 = ACTIVE_CTR.snapshot()
        stage_log["miller_and_frob"] = OpCounter.diff(s1, s0)
        stage_log["easy_final_exp"] = OpCounter.diff(s2, s1)
        stage_log["hard_final_exp_binary"] = OpCounter.diff(s3, s2)
    return res


# ---- Shared Number Theory, Polynomial, Matrix & Hybrid LLL Helpers ----
def is_probable_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == q: return True
        if n % q == 0: return False
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1: break
        else: return False
    return True

def pdiv_q(a, m, mod):
    rem = [x % mod for x in a]
    while rem and rem[-1] == 0: rem.pop()
    dm = len(m) - 1; inv = 1 if m[-1] == 1 else pow(m[-1], -1, mod); qu = [0] * max(0, len(rem) - dm)
    while len(rem) - 1 >= dm:
        c = rem[-1] if inv == 1 else (rem[-1] * inv) % mod
        sh = len(rem) - 1 - dm; qu[sh] = c
        for i in range(dm + 1): rem[sh + i] = (rem[sh + i] - c * m[i]) % mod
        while rem and rem[-1] == 0: rem.pop()
    return qu, rem

def pmul_q(a, b, m, mod):
    r = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return pdiv_q(r, m, mod)[1]

def ppow_q(a, e, m, mod):
    r, b = [1], pdiv_q(a, m, mod)[1]
    while e > 0:
        if e & 1: r = pmul_q(r, b, m, mod)
        e >>= 1
        if e > 0: b = pmul_q(b, b, m, mod)
    return r

def pgcd_q(a, b, mod):
    a, b = [x % mod for x in a], [x % mod for x in b]
    while a and a[-1] == 0: a.pop()
    while b and b[-1] == 0: b.pop()
    while b: a, b = b, pdiv_q(a, b, mod)[1]
    if a: inv = pow(a[-1], -1, mod); a = [(x * inv) % mod for x in a]
    return a



def lll_lazy(B_in, prec=70, delta=Decimal("0.99")):
    """Exact lazy-GS Decimal LLL for fast 12D production special-q lattice reduction."""
    getcontext().prec = prec
    n, d = len(B_in), len(B_in[0])
    B = [list(r) for r in B_in]
    mu = [[Decimal(0)] * n for _ in range(n)]
    bn = [Decimal(0)] * n
    bs = [[Decimal(0)] * d for _ in range(n)]
    def upd(i):
        v = [Decimal(x) for x in B[i]]
        for j in range(i):
            mij = sum(v[c] * bs[j][c] for c in range(d)) / bn[j]
            mu[i][j] = mij
            for c in range(d): v[c] -= mij * bs[j][c]
        bs[i] = v; bn[i] = sum(x * x for x in v)
    upd(0); k, k_max = 1, 0
    while k < n:
        if k > k_max: upd(k); k_max = k
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > Decimal("0.501"):
                q = int(mu[k][j].to_integral_value())
                Bk, Bj = B[k], B[j]
                for c in range(d): Bk[c] -= q * Bj[c]
                mu[k][j] -= q
                for l in range(j): mu[k][l] -= q * mu[j][l]
        if bn[k] >= (delta - mu[k][k - 1] * mu[k][k - 1]) * bn[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            upd(k - 1); upd(k); k_max = k; k = max(k - 1, 1)
    return B




def lll_lazy_with_coords(B_in, C_in, prec=70, delta=Decimal("0.99")):
    """Exact lazy-GS Decimal LLL tracking both embedded vectors B and exact unimodular integer coordinates C."""
    getcontext().prec = prec
    n, d = len(B_in), len(B_in[0])
    B = [list(r) for r in B_in]
    C = [list(r) for r in C_in]
    mu = [[Decimal(0)] * n for _ in range(n)]
    bn = [Decimal(0)] * n
    bs = [[Decimal(0)] * d for _ in range(n)]
    def upd(i):
        v = [Decimal(x) for x in B[i]]
        for j in range(i):
            mij = sum(v[c] * bs[j][c] for c in range(d)) / bn[j]
            mu[i][j] = mij
            for c in range(d): v[c] -= mij * bs[j][c]
        bs[i] = v; bn[i] = sum(x * x for x in v)
    upd(0); k, k_max = 1, 0
    while k < n:
        if k > k_max: upd(k); k_max = k
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > Decimal("0.501"):
                q = int(mu[k][j].to_integral_value())
                Bk, Bj, Ck, Cj = B[k], B[j], C[k], C[j]
                for c in range(d): Bk[c] -= q * Bj[c]; Ck[c] -= q * Cj[c]
                mu[k][j] -= q
                for l in range(j): mu[k][l] -= q * mu[j][l]
        if bn[k] >= (delta - mu[k][k - 1] * mu[k][k - 1]) * bn[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            C[k], C[k - 1] = C[k - 1], C[k]
            upd(k - 1); upd(k); k_max = k; k = max(k - 1, 1)
    return B, C


def nullspace_mod(mat, mod):
    m, n = len(mat), len(mat[0])
    A = [[x % mod for x in row] for row in mat]
    pivs, r = [], 0
    for c in range(n):
        piv = next((i for i in range(r, m) if A[i][c] != 0), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]; inv = pow(A[r][c], mod - 2, mod)
        A[r] = [(x * inv) % mod for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [(A[i][j] - f * A[r][j]) % mod for j in range(n)]
        pivs.append((r, c)); r += 1
    pcols = {c for _, c in pivs}; basis = []
    for fc in [c for c in range(n) if c not in pcols]:
        v = [0] * n; v[fc] = 1
        for pr, pc in pivs: v[pc] = (-A[pr][fc]) % mod
        basis.append(v)
    return basis, len(pivs)

def oh_mul_mod(a, b, mult_oh, mod):
    out = [0] * 6
    for i in range(6):
        if a[i] == 0: continue
        for j in range(6):
            if b[j] == 0: continue
            pij = (a[i] * b[j]) % mod if mod else a[i] * b[j]; m = mult_oh[i][j]
            for k in range(6): out[k] = (out[k] + pij * m[k]) % mod if mod else out[k] + pij * m[k]
    return out

def oh_norm_int(a, mult_oh):
    """Exact Bareiss integer norm N_{K_h/Q}(a) for a in O_h."""
    M = [[sum(a[i] * mult_oh[i][j][k] for i in range(6)) for j in range(6)] for k in range(6)]
    sign = 1; prev = 1
    for k in range(6):
        if M[k][k] == 0:
            piv = next((r for r in range(k + 1, 6) if M[r][k] != 0), None)
            if piv is None: return 0
            M[k], M[piv] = M[piv], M[k]; sign = -sign
        for i in range(k + 1, 6):
            for j in range(k + 1, 6):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[5][5]

def lll_decimal(B_emb, B_coords=None, prec=90):
    n, d = len(B_emb), len(B_emb[0])
    B = [[int(x) for x in r] for r in B_emb]
    Um = [[int(x) for x in r] for r in B_coords] if B_coords is not None else None
    if prec >= 160:
        for _ in range(25):
            sh = max(0, max(abs(x).bit_length() for r in B for x in r) - 300); sc = 2.0**(-sh)
            Bs, mu, Bn = [[0.0] * d for _ in range(n)], [[0.0] * n for _ in range(n)], [0.0] * n
            def rrf(i):
                vi = [x * sc for x in B[i]]
                if d == 12:
                    vi0,vi1,vi2,vi3,vi4,vi5,vi6,vi7,vi8,vi9,vi10,vi11 = vi
                    v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11 = vi0,vi1,vi2,vi3,vi4,vi5,vi6,vi7,vi8,vi9,vi10,vi11
                    for j in range(i):
                        bnj = Bn[j]
                        if bnj > 1e-280:
                            bsj = Bs[j]
                            mij = (vi0*bsj[0]+vi1*bsj[1]+vi2*bsj[2]+vi3*bsj[3]+vi4*bsj[4]+vi5*bsj[5]
                                   +vi6*bsj[6]+vi7*bsj[7]+vi8*bsj[8]+vi9*bsj[9]+vi10*bsj[10]+vi11*bsj[11]) / bnj
                            mu[i][j] = mij
                            v0-=mij*bsj[0]; v1-=mij*bsj[1]; v2-=mij*bsj[2]; v3-=mij*bsj[3]
                            v4-=mij*bsj[4]; v5-=mij*bsj[5]; v6-=mij*bsj[6]; v7-=mij*bsj[7]
                            v8-=mij*bsj[8]; v9-=mij*bsj[9]; v10-=mij*bsj[10]; v11-=mij*bsj[11]
                        else:
                            mu[i][j] = 0.0
                    Bs[i] = [v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11]
                    Bn[i] = v0*v0+v1*v1+v2*v2+v3*v3+v4*v4+v5*v5+v6*v6+v7*v7+v8*v8+v9*v9+v10*v10+v11*v11
                elif d == 7:
                    vi0, vi1, vi2, vi3, vi4, vi5, vi6 = vi
                    v0, v1, v2, v3, v4, v5, v6 = vi0, vi1, vi2, vi3, vi4, vi5, vi6
                    for j in range(i):
                        bnj = Bn[j]
                        if bnj > 1e-280:
                            bsj = Bs[j]
                            mij = (vi0*bsj[0] + vi1*bsj[1] + vi2*bsj[2] + vi3*bsj[3] + vi4*bsj[4] + vi5*bsj[5] + vi6*bsj[6]) / bnj
                            mu[i][j] = mij
                            v0 -= mij*bsj[0]; v1 -= mij*bsj[1]; v2 -= mij*bsj[2]; v3 -= mij*bsj[3]
                            v4 -= mij*bsj[4]; v5 -= mij*bsj[5]; v6 -= mij*bsj[6]
                        else:
                            mu[i][j] = 0.0
                    Bs[i] = [v0, v1, v2, v3, v4, v5, v6]
                    Bn[i] = v0*v0 + v1*v1 + v2*v2 + v3*v3 + v4*v4 + v5*v5 + v6*v6
                else:
                    v = list(vi)
                    for j in range(i):
                        mij = (sum(vi[t] * Bs[j][t] for t in range(d)) / Bn[j]) if Bn[j] > 1e-280 else 0.0
                        mu[i][j] = mij; v = [v[t] - mij * Bs[j][t] for t in range(d)]
                    Bs[i], Bn[i] = v, sum(x * x for x in v)
            rrf(0); km = swaps = 0; k = 1
            while k < n and swaps < 400:
                if k > km: rrf(k); km = k
                ch = False
                for j in range(k - 1, -1, -1):
                    if abs(mu[k][j]) > 0.501:
                        qv = int(round(mu[k][j]))
                        if qv:
                            B[k] = [B[k][t] - qv * B[j][t] for t in range(d)]
                            if Um is not None: Um[k] = [Um[k][t] - qv * Um[j][t] for t in range(len(Um[0]))]
                            for i in range(j): mu[k][i] -= qv * mu[j][i]
                            mu[k][j] -= qv; ch = True
                if ch: rrf(k)
                if Bn[k] >= (0.95 - min(mu[k][k - 1]**2, 0.94)) * Bn[k - 1]: k += 1
                else:
                    B[k], B[k - 1] = B[k - 1], B[k]
                    if Um is not None: Um[k], Um[k - 1] = Um[k - 1], Um[k]
                    rrf(k - 1); rrf(k); km = k; k = max(k - 1, 1); swaps += 1
            if swaps == 0: break
        prec = 120
    getcontext().prec = prec
    Bs, mu, Bn = [[Decimal(0)] * d for _ in range(n)], [[Decimal(0)] * n for _ in range(n)], [Decimal(0)] * n
    def rr(i):
        v = [Decimal(x) for x in B[i]]
        for j in range(i):
            mij = sum(Decimal(B[i][t]) * Bs[j][t] for t in range(d)) / Bn[j]
            mu[i][j] = mij; v = [v[t] - mij * Bs[j][t] for t in range(d)]
        Bs[i], Bn[i] = v, sum(x * x for x in v)
    rr(0); kmax = 0; delta, half, k = Decimal("0.99"), Decimal("0.5"), 1
    while k < n:
        if k > kmax: rr(k); kmax = k
        ch = False
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > half:
                qv = int(mu[k][j].to_integral_value())
                B[k] = [B[k][t] - qv * B[j][t] for t in range(d)]
                if Um is not None: Um[k] = [Um[k][t] - qv * Um[j][t] for t in range(len(Um[0]))]
                qd = Decimal(qv)
                for i in range(j): mu[k][i] -= qd * mu[j][i]
                mu[k][j] -= qd; ch = True
        if ch: rr(k)
        if Bn[k] >= (delta - mu[k][k - 1]**2) * Bn[k - 1]: k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            if Um is not None: Um[k], Um[k - 1] = Um[k - 1], Um[k]
            rr(k - 1); rr(k); kmax = k; k = max(k - 1, 1)
    for i in range(n): rr(i)
    return B, Um, mu, Bn, Bs


# ---- Pure Base ARMv8-A Scalar CPU Emulator ----
class AArch64ScalarCPU:
    def __init__(self, asm_text):
        self.insns, self.labels, self.used_mnemonics = [], {}, set()
        for raw in asm_text.splitlines():
            line = raw.split("//", 1)[0].strip()
            if not line: continue
            if line.endswith(":"): self.labels[line[:-1]] = len(self.insns); continue
            if line.startswith("."): continue
            parts = line.split(None, 1); op = parts[0].lower()
            if op not in ALLOWED_BASE_ARMV8A: raise ValueError(f"Non-base mnemonic: {op}")
            self.used_mnemonics.add(op)
            self.insns.append((op, self._split_args(parts[1].strip() if len(parts) > 1 else "")))
        self.mem, self.regs, self.ir = bytearray(1 << 20), [0] * 32, 0
        self.N = self.Z = self.C = self.V = 0
    @staticmethod
    def _split_args(s):
        if not s: return []
        res, cur, depth = [], [], 0
        for ch in s:
            if ch == "[": depth += 1; cur.append(ch)
            elif ch == "]": depth -= 1; cur.append(ch)
            elif ch == "," and depth == 0: res.append("".join(cur).strip()); cur = []
            else: cur.append(ch)
        if cur: res.append("".join(cur).strip())
        return res
    @staticmethod
    def _is_w(n): return n.lower().startswith("w")
    def _ridx(self, n, allow_sp=False):
        n = n.lower()
        if n in ("xzr", "wzr"): return -1
        if n == "sp":
            if not allow_sp: raise ValueError("sp disallowed")
            return 31
        if n[0] in ("x", "w"):
            i = int(n[1:])
            if i == 18: raise ValueError("x18 forbidden")
            return i
        raise ValueError(f"Unknown reg: {n}")
    def rget(self, n, sp=False):
        i = self._ridx(n, sp)
        return 0 if i == -1 else ((self.regs[i] & MASK32) if self._is_w(n) else self.regs[i])
    def rset(self, n, v, sp=False):
        i = self._ridx(n, sp)
        if i >= 0: self.regs[i] = (v & MASK32) if self._is_w(n) else (v & MASK64)
    @staticmethod
    def _imm(s): s = s.strip(); return int(s[1:] if s.startswith("#") else s, 0)
    def _l64(self, a): return struct.unpack_from("<Q", self.mem, a)[0]
    def _s64(self, a, v): struct.pack_into("<Q", self.mem, a, v & MASK64)
    def _l32(self, a): return struct.unpack_from("<I", self.mem, a)[0]
    def _s32(self, a, v): struct.pack_into("<I", self.mem, a, v & MASK32)
    def write_u256(self, a, v):
        for i in range(4): self._s64(a + 8 * i, (v >> (64 * i)) & MASK64)
    def read_u256(self, a): return sum(self._l64(a + 8 * i) << (64 * i) for i in range(4))
    def _addr(self, args, idx):
        tok = args[idx].strip(); pre = tok.endswith("!")
        if pre: tok = tok[:-1]
        inn = [x.strip() for x in tok[1:-1].split(",")]; bv = self.rget(inn[0], True)
        off = (self._imm(inn[1]) if inn[1].startswith("#") else self.rget(inn[1])) if len(inn) > 1 else 0
        post = self._imm(args[idx + 1]) if idx + 1 < len(args) else None
        if pre: a = (bv + off) & MASK64; self.rset(inn[0], a, True); return a
        if post is not None: self.rset(inn[0], (bv + post) & MASK64, True); return bv
        return (bv + off) & MASK64
    def _addf(self, a, b, c):
        full = a + b + c; res = full & MASK64
        self.C, self.Z, self.N = int(full > MASK64), int(res == 0), (res >> 63) & 1
        self.V = int(((a >> 63) & 1) == ((b >> 63) & 1) and self.N != ((a >> 63) & 1))
        return res
    def _subf(self, a, b, c): return self._addf(a, (~b) & MASK64, c)
    def _logf(self, r):
        r &= MASK64; self.N, self.Z, self.C, self.V = (r >> 63) & 1, int(r == 0), 0, 0; return r
    def _cond(self, c):
        c = c.lower()
        return {"eq": self.Z == 1, "ne": self.Z == 0, "hs": self.C == 1, "cs": self.C == 1,
                "lo": self.C == 0, "cc": self.C == 0, "hi": self.C == 1 and self.Z == 0,
                "ls": self.C == 0 or self.Z == 1, "lt": self.N != self.V, "ge": self.N == self.V,
                "gt": self.Z == 0 and self.N == self.V, "le": self.Z == 1 or self.N != self.V}[c]
    def _op2(self, args, idx):
        t = args[idx]
        if t.startswith("#"): return self._imm(t)
        v = self.rget(t)
        if idx + 1 < len(args):
            sh = args[idx + 1].lower().split()
            v = ((v << self._imm(sh[1])) & MASK64) if sh[0] == "lsl" else (v >> self._imm(sh[1]))
        return v
    def call(self, fn, max_steps=1500000):
        SENT = 0xdeadbeef00000000; self.regs[30] = SENT; pc = self.labels[fn]; s0 = self.ir
        g, s, im, o2 = self.rget, self.rset, self._imm, self._op2; sg = lambda v: v - (1 << 64) if v >> 63 else v
        while pc != SENT:
            if self.ir - s0 > max_steps: raise RuntimeError(f"max_steps in {fn}")
            op, a = self.insns[pc]; self.ir += 1; npc = pc + 1
            if op == "add": s(a[0], g(a[1], True) + o2(a, 2), True)
            elif op == "adds": s(a[0], self._addf(g(a[1], True), o2(a, 2), 0))
            elif op == "adc": s(a[0], g(a[1]) + g(a[2]) + self.C)
            elif op == "adcs": s(a[0], self._addf(g(a[1]), g(a[2]), self.C))
            elif op == "sub": s(a[0], g(a[1], True) - o2(a, 2), True)
            elif op == "subs": s(a[0], self._subf(g(a[1], True), o2(a, 2), 1))
            elif op == "sbc": s(a[0], g(a[1]) + ((~g(a[2])) & MASK64) + self.C)
            elif op == "sbcs": s(a[0], self._subf(g(a[1]), g(a[2]), self.C))
            elif op == "mul": s(a[0], g(a[1]) * g(a[2]))
            elif op == "umulh": s(a[0], (g(a[1]) * g(a[2])) >> 64)
            elif op == "smulh": s(a[0], ((sg(g(a[1])) * sg(g(a[2]))) >> 64) & MASK64)
            elif op == "udiv": d = g(a[2]); s(a[0], 0 if d == 0 else g(a[1]) // d)
            elif op == "sdiv": n, d = sg(g(a[1])), sg(g(a[2])); s(a[0], 0 if d == 0 else ((-1 if (n < 0) ^ (d < 0) else 1) * (abs(n) // abs(d))) & MASK64)
            elif op == "clz": v = g(a[1]); s(a[0], 64 if v == 0 else 64 - v.bit_length())
            elif op == "madd": s(a[0], g(a[1]) * g(a[2]) + g(a[3]))
            elif op == "and": s(a[0], g(a[1]) & o2(a, 2))
            elif op == "ands": s(a[0], self._logf(g(a[1]) & o2(a, 2)))
            elif op == "orr": s(a[0], g(a[1]) | o2(a, 2))
            elif op == "eor": s(a[0], g(a[1]) ^ o2(a, 2))
            elif op == "lsl": s(a[0], g(a[1]) << (im(a[2]) if a[2][0] == "#" else g(a[2]) & 63))
            elif op == "lsr": s(a[0], g(a[1]) >> (im(a[2]) if a[2][0] == "#" else g(a[2]) & 63))
            elif op == "asr": s(a[0], (sg(g(a[1])) >> (im(a[2]) if a[2][0] == "#" else g(a[2]) & 63)) & MASK64)
            elif op == "extr": s(a[0], (((g(a[1]) << 64) | g(a[2])) >> im(a[3])) & MASK64)
            elif op == "ubfx": s(a[0], (g(a[1]) >> im(a[2])) & ((1 << im(a[3])) - 1))
            elif op == "mov": s(a[0], (im(a[1]) & MASK64) if a[1].startswith("#") else g(a[1], True), True)
            elif op == "cmp": self._subf(g(a[0], True), o2(a, 1), 1)
            elif op == "csel": s(a[0], g(a[1]) if self._cond(a[3]) else g(a[2]))
            elif op == "csneg": s(a[0], g(a[1]) if self._cond(a[3]) else ((-g(a[2])) & MASK64))
            elif op == "cset": s(a[0], 1 if self._cond(a[1]) else 0)
            elif op == "b": npc = self.labels[a[0]]
            elif op.startswith("b."):
                if self._cond(op[2:]): npc = self.labels[a[0]]
            elif op == "cbz":
                if g(a[0]) == 0: npc = self.labels[a[1]]
            elif op == "cbnz":
                if g(a[0]) != 0: npc = self.labels[a[1]]
            elif op == "tbz":
                if ((g(a[0]) >> im(a[1])) & 1) == 0: npc = self.labels[a[2]]
            elif op == "tbnz":
                if ((g(a[0]) >> im(a[1])) & 1) != 0: npc = self.labels[a[2]]
            elif op == "bl": self.regs[30] = pc + 1; npc = self.labels[a[0]]
            elif op == "ret": npc = self.regs[30]
            elif op == "ldr":
                ad = self._addr(a, 1); s(a[0], self._l32(ad) if self._is_w(a[0]) else self._l64(ad))
            elif op == "str":
                ad = self._addr(a, 1)
                if self._is_w(a[0]): self._s32(ad, g(a[0]))
                else: self._s64(ad, g(a[0]))
            elif op == "ldrb": s(a[0], self.mem[self._addr(a, 1)])
            elif op == "strb": self.mem[self._addr(a, 1)] = g(a[0]) & 0xff
            elif op == "ldp":
                ad = self._addr(a, 2); s(a[0], self._l64(ad)); s(a[1], self._l64(ad + 8))
            elif op == "stp":
                ad = self._addr(a, 2); self._s64(ad, g(a[0])); self._s64(ad + 8, g(a[1]))
            else: raise RuntimeError(f"Unhandled: {op}")
            pc = npc
        return self.ir - s0


# ---- Check 1: Pinned BN254 Invariants & (PI) 100%-Instrumented OpCounter ----
def verify_bn254_invariants(seed, is_pi):
    global ACTIVE_CTR
    assert P == 36 * U_PARAM**4 + 36 * U_PARAM**3 + 24 * U_PARAM**2 + 6 * U_PARAM + 1
    assert R == 36 * U_PARAM**4 + 36 * U_PARAM**3 + 18 * U_PARAM**2 + 6 * U_PARAM + 1
    assert ATE_LOOP == 6 * U_PARAM + 2 and P < (1 << 254) and R < (1 << 254)
    assert is_probable_prime(P) and is_probable_prime(R)
    assert (P0[1]**2 - (P0[0]**3 + 3)) % P == 0 and g2_on_curve(Q0) and g2_mul(Q0, R) is None
    g_tw = poly_to_tower(G_POLY)
    assert tower_to_poly(g_tw) == G_POLY and fp12_pow(g_tw, R) == fp12_one()
    assert tower_to_poly(pairing_bn254(P0, Q0)) == G_POLY
    res = {"p_bits": P.bit_length(), "r_bits": R.bit_length(), "log2_r": round(math.log2(R), 6),
           "g_order_r_and_ate_pairing_verified": True}
    if is_pi:
        x_pi = random.Random(seed ^ 0x5049).randrange(1, R)
        ACTIVE_CTR = OpCounter()
        try:
            c0 = ACTIVE_CTR.snapshot(); Qx = g2_mul(Q0, x_pi); c1 = ACTIVE_CTR.snapshot(); ops_s = OpCounter.diff(c1, c0)
            c1b = ACTIVE_CTR.snapshot(); _ = g2_mul(Q0, (1 << 254) - 1); c1c = ACTIVE_CTR.snapshot(); ops_w = OpCounter.diff(c1c, c1b)
            assert all(ops_s[k] <= ops_w[k] for k in ops_w)
            c2 = ACTIVE_CTR.snapshot(); assert g2_on_curve(Qx) and g2_mul(Qx, R) is None; c3 = ACTIVE_CTR.snapshot(); ops_sub = OpCounter.diff(c3, c2)
            ps = {}; ev = pairing_bn254(P0, Qx, stage_log=ps); c4 = ACTIVE_CTR.snapshot(); ops_p = OpCounter.diff(c4, c3)
            assert pairing_bn254(P0, None) == fp12_one()
        finally: ACTIVE_CTR = None
        assert ev == fp12_pow(g_tw, x_pi) and ps["hard_final_exp_binary"]["fp12_mul"] == (E_HARD.bit_length() - 1) + bin(E_HARD).count("1")
        res["pairing_inversion_reduction_check"] = {
            "g2_on_curve_and_order_r": True, "bilinearity_e_P0_xQ0_eq_gx": True,
            "identity_infinity_ok": True, "zero_uninstrumented_derived_constants": True,
            "instrumented_ops": {
                "g2_mul_xQ0_sample": ops_s, "g2_mul_xQ0_worst_254b": ops_w,
                "g2_on_curve_and_rQ_eq_O": ops_sub, "pairing_miller_and_frob": ps["miller_and_frob"],
                "pairing_easy_final_exp": ps["easy_final_exp"],
                "pairing_hard_final_exp_binary": ps["hard_final_exp_binary"],
                "pairing_total": ops_p,
            },
        }
    return res


# ---- Check 2: Unconditional C_6/MONIC_M1 Algebra, Zassenhaus p-Maximality, F_{p^12} Iso & LLL 7D Brick Geometry ----
def verify_monic_m1_algebra():
    def q_mul(a, b):
        res = [Fraction(0)] * 11
        for i in range(6):
            if a[i]:
                for j in range(6): res[i + j] += a[i] * b[j]
        for k in range(10, 5, -1):
            c = res[k]
            if c:
                for j in range(6): res[k - 6 + j] -= c * H_COEFF[j]
        return res[:6]
    def to_oh(v):
        c5 = v[5] * 3; rem = [v[j] - c5 * B_OH[5][j] for j in range(6)]
        assert rem[5] == 0; return [rem[0], rem[1], rem[2], rem[3], rem[4], c5]
    mult_oh = [[None] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6):
            c = to_oh(q_mul(B_OH[i], B_OH[j])); assert all(x.denominator == 1 for x in c)
            mult_oh[i][j] = [int(x) for x in c]
    def det_frac(M):
        n = len(M); A = [[Fraction(x) for x in r] for r in M]; det = Fraction(1)
        for col in range(n):
            piv = next((r for r in range(col, n) if A[r][col] != 0), None)
            if piv is None: return Fraction(0)
            if piv != col: A[col], A[piv] = A[piv], A[col]; det = -det
            det *= A[col][col]; inv = Fraction(1) / A[col][col]
            for r in range(col + 1, n):
                f = A[r][col] * inv
                for c in range(col, n): A[r][c] -= f * A[col][c]
        return det
    tr = lambda cs: sum(sum(cs[i] * mult_oh[i][j][j] for i in range(6)) for j in range(6))
    disc_oh = int(det_frac([[tr(mult_oh[i][j]) for j in range(6)] for i in range(6)]))
    assert disc_oh == -184832 == -(2**9) * (19**2)
    U_mat = [V0_COEFFS] + [[1 if j == i else 0 for j in range(6)] for i in range(1, 6)]
    assert int(det_frac(U_mat)) == 1
    def oh_pow_mod(a, e, mod):
        res, base = [1, 0, 0, 0, 0, 0], [x % mod for x in a]
        while e > 0:
            if e & 1: res = oh_mul_mod(res, base, mult_oh, mod)
            e >>= 1
            if e > 0: base = oh_mul_mod(base, base, mult_oh, mod)
        return res
    pmax = {}
    for pc in (2, 19):
        pk = pc
        while pk < 6: pk *= pc
        cols = [oh_pow_mod([1 if j == i else 0 for j in range(6)], pk, pc) for i in range(6)]
        ip_b, _ = nullspace_mod([[cols[j][i] for j in range(6)] for i in range(6)], pc)
        d = len(ip_b); h_ip, _ = nullspace_mod(ip_b, pc); rows_a = []
        for bi in range(d):
            pr = [oh_mul_mod(ip_b[ai], ip_b[bi], mult_oh, pc) for ai in range(d)]
            for crd in range(6): rows_a.append([pr[ai][crd] for ai in range(d)])
        ka, _ = nullspace_mod(rows_a, pc)
        xlifts = [[sum(v[ai] * ip_b[ai][k] for ai in range(d)) for k in range(6)] for v in ka]; rows_b = []
        for bi in range(d):
            qs = []
            for xv in xlifts:
                pr = oh_mul_mod(xv, ip_b[bi], mult_oh, 0); assert all(t % pc == 0 for t in pr)
                qs.append([(t // pc) % pc for t in pr])
            for hv in h_ip: rows_b.append([sum(hv[k] * qs[j][k] for k in range(6)) % pc for j in range(len(xlifts))])
        kb, _ = nullspace_mod(rows_b, pc) if rows_b else ([], 0); assert len(kb) == 0
        pmax[str(pc)] = {"dim_radical": d, "dim_overorder_ext": 0, "p_maximal": True}
    w_q = [Fraction(c) for c in W_POLY]; w2_q = q_mul(w_q, w_q)
    assert [w2_q[i] + 4 * w_q[i] + (6 if i == 0 else 0) for i in range(6)] == [Fraction(0)] * 6
    sig_q = [Fraction(c, 3) for c in [9, -4, -5, 1, 3, -2]]
    def q_sub(poly, val):
        acc, pw = [Fraction(0)] * 6, [Fraction(1)] + [Fraction(0)] * 5
        for c in poly:
            if c: acc = [acc[i] + c * pw[i] for i in range(6)]
            pw = q_mul(pw, val)
        return acc
    assert q_sub(H_COEFF, sig_q) == [Fraction(0)] * 6
    assert q_sub(sig_q, q_sub(sig_q, sig_q)) == [Fraction(0), Fraction(1)] + [Fraction(0)] * 4
    assert q_sub(w_q, sig_q) == w_q
    h_mod = [c % P for c in H_COEFF]
    yp = ppow_q([0, 1], P, h_mod, P); yp2 = ppow_q(yp, P, h_mod, P); yp3 = ppow_q(yp2, P, h_mod, P)
    yp4 = ppow_q(yp3, P, h_mod, P); assert ppow_q(yp3, P**3, h_mod, P) == [0, 1]
    for ypd in (yp, yp2, yp3):
        df = list(ypd) + [0] * max(0, 2 - len(ypd)); df[1] = (df[1] - 1) % P; assert pgcd_q(df, h_mod, P) == [1]
    i3p = pow(3, P - 2, P); assert yp4 == [(c * i3p) % P for c in [9, -4, -5, 1, 3, -2]]
    f6a = lambda a, b: [(a[i] + b[i]) % P for i in range(6)]
    f6s = lambda a, b: [(a[i] - b[i]) % P for i in range(6)]
    f6m = lambda a, b: (lambda r: r + [0] * (6 - len(r)))(pmul_q(a, b, h_mod, P))
    f6p = lambda a, e: (lambda r: r + [0] * (6 - len(r)))(ppow_q(a, e, h_mod, P))
    def f6i(a):
        r0, r1, t0, t1 = list(h_mod), list(a), [], [1]
        while r1 and r1[-1] == 0: r1.pop()
        while r1:
            q, rem = pdiv_q(r0, r1, P); r0, r1 = r1, rem; qt = [0] * (len(q) + len(t1))
            for i, x in enumerate(q):
                for j, y in enumerate(t1): qt[i + j] = (qt[i + j] + x * y) % P
            nt = [((t0[i] if i < len(t0) else 0) - (qt[i] if i < len(qt) else 0)) % P for i in range(max(len(t0), len(qt)))]
            while nt and nt[-1] == 0: nt.pop()
            t0, t1 = t1, nt
        assert len(r0) == 1; ic = pow(r0[0], P - 2, P); res = [(x * ic) % P for x in t0]
        return res + [0] * (6 - len(res))
    w_f6, one_f6 = [c % P for c in W_POLY], [1, 0, 0, 0, 0, 0]
    cg_f6 = [((U_PARAM + 1) * w_f6[i] + (2 if i == 0 else 0)) % P for i in range(6)]
    delta_f6 = [(-x) % P for x in f6i(cg_f6)]
    assert f6p(delta_f6, (P**6 - 1) // 2) == [P - 1, 0, 0, 0, 0, 0] and f6p(delta_f6, (P**4 - 1) // 2) == one_f6
    d2 = f6m(delta_f6, delta_f6); d3 = f6m(d2, delta_f6); d4 = f6m(d2, d2)
    lc = lambda a, b: [(a * w_f6[i] + (b if i == 0 else 0)) % P for i in range(6)]
    assert f6a(f6a(d4, f6m(lc(5, 8), d3)), f6a(f6m(lc(6, 30), d2), f6a(f6m(lc(-7, -4), delta_f6), lc(-2, -5)))) == [0] * 6
    f12a = lambda u, v: (f6a(u[0], v[0]), f6a(u[1], v[1]))
    f12s = lambda u, v: (f6s(u[0], v[0]), f6s(u[1], v[1]))
    f12m = lambda u, v: (f6a(f6m(u[0], v[0]), f6m(f6m(u[1], v[1]), delta_f6)), f6a(f6m(u[0], v[1]), f6m(u[1], v[0])))
    def f12p(u, e):
        r, b = (one_f6, [0] * 6), u
        while e > 0:
            if e & 1: r = f12m(r, b)
            e >>= 1
            if e > 0: b = f12m(b, b)
        return r
    rng_i = random.Random(42)
    i_f6 = next(c for c in (f6p([rng_i.randrange(P) for _ in range(6)], (P**6 - 1) // 4) for _ in range(64))
                if f6m(c, c) == [P - 1, 0, 0, 0, 0, 0])
    xi_f6 = [(i_f6[k] + (9 if k == 0 else 0)) % P for k in range(6)]
    def f6_root(a, qr):
        n = P**6 - 1; s = 0; t = n
        while t % qr == 0: t //= qr; s += 1
        z = next(c for c in ([rng_i.randrange(P) for _ in range(6)] for _ in range(64)) if f6p(c, n // qr) != one_f6)
        c = f6p(z, t); al = (-pow(t, -1, qr)) % qr; x = f6p(a, (al * t + 1) // qr)
        b = f6m(f6p(x, qr), f6i(a)); ze = f6p(c, qr**(s - 1))
        while b != one_f6:
            i = 1; tb = f6p(b, qr)
            while tb != one_f6: tb = f6p(tb, qr); i += 1
            bi = f6p(b, qr**(i - 1)); zj, j = one_f6, 0
            while zj != bi: zj = f6m(zj, ze); j += 1
            gj = f6p(f6p(c, qr**(s - i - 1)), (qr - j) % qr); x = f6m(x, gj); b = f6m(b, f6p(gj, qr))
        assert f6p(x, qr) == a; return x
    w0 = ([0] * 6, f6_root(f6m(f6_root(xi_f6, 3), f6i(delta_f6)), 2))
    w06 = f12p(w0, 6); w012 = f12m(w06, w06)
    assert f12a(f12s(w012, ([(18 * v) % P for v in w06[0]], [(18 * v) % P for v in w06[1]])),
                ([82, 0, 0, 0, 0, 0], [0] * 6)) == ([0] * 6, [0] * 6)
    g_img, wp = ([0] * 6, [0] * 6), (one_f6, [0] * 6)
    for cf in G_POLY:
        g_img = f12a(g_img, ([(cf * v) % P for v in wp[0]], [(cf * v) % P for v in wp[1]]))
        wp = f12m(wp, w0)
    assert g_img != (one_f6, [0] * 6) and f12p(g_img, R) == (one_f6, [0] * 6)
    p46, p62 = 49876612244467, 3850419185652678433
    assert is_probable_prime(p46) and is_probable_prime(p62)
    assert 6 * U_PARAM**2 + 4 * U_PARAM + 2 == 4 * 17 * 11329 * p46 * p62
    assert pow(LAM10, 3, R) == R - 1 and pow(LAM10, 6, R) == 1
    peval = lambda poly, z: sum(c * (z**i) for i, c in enumerate(poly))
    rh = [cmath.exp(2j * math.pi * k / 6 + 0.123j) * (1.2 + 0.1 * k) for k in range(6)]
    for _ in range(300):
        for i in range(6):
            dn = 1 + 0j
            for j in range(6):
                if i != j: dn *= (rh[i] - rh[j])
            rh[i] -= peval(H_COEFF, rh[i]) / dn
    assert max(abs(peval(H_COEFF, r)) for r in rh) < 1e-13
    pairs, seen = [], set()
    for i in range(6):
        if i in seen: continue
        j = min(range(6), key=lambda k: abs(rh[k] - rh[i].conjugate()))
        pairs.append((rh[i], rh[j])); seen.add(i); seen.add(j)
    w_pairs = [peval(W_POLY, r0) for r0, _ in pairs]
    m_oh = [[v for r0, _ in pairs for v in (sum(float(bv[k]) * (r0**k) for k in range(6)).real,
                                             sum(float(bv[k]) * (r0**k) for k in range(6)).imag)] for bv in B_OH]
    v0_norm = math.sqrt(sum(sum(V0_COEFFS[i] * m_oh[i][c] for i in range(6))**2 for c in range(6)))
    # Full-double M_lll = U_lll @ m_oh (exact unimodular U_lll, zero 2^-20 quantization!):
    S_b = 1 << 20
    M_int = [[int(round(x * S_b)) for x in row] for row in m_oh]
    _, U_lll, _, _, _ = lll_decimal(M_int, [[1 if j == i else 0 for j in range(6)] for i in range(6)], prec=80)
    assert abs(int(det_frac(U_lll))) == 1
    M_lll = [[sum(U_lll[i][k] * m_oh[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
    def inv6(A):
        M = [list(r) + [1.0 if j == i else 0.0 for j in range(6)] for i, r in enumerate(A)]
        for col in range(6):
            piv = max(range(col, 6), key=lambda r: abs(M[r][col]))
            M[col], M[piv] = M[piv], M[col]; dv = M[col][col]; M[col] = [x / dv for x in M[col]]
            for r in range(6):
                if r != col: f = M[r][col]; M[r] = [M[r][j] - f * M[col][j] for j in range(12)]
        return [r[6:] for r in M]
    Minv = inv6([[M_lll[i][j] for i in range(6)] for j in range(6)])
    # Order LLL axes by descending half-extent so axes 0..3 get 16-wide tiles and axes 4..5 get 8-wide tiles:
    det_Oh = math.sqrt(184832.0) / 8.0
    R_g = (((2.0**104.8) * (det_Oh**2)) / (math.pi**6 / 720.0))**(1.0 / 12.0)
    Ra, Rb = R_g / math.sqrt(1.35), R_g * math.sqrt(1.35)
    raw_he = [Ra * math.sqrt(sum(x * x for x in Minv[i])) for i in range(6)]
    perm6 = sorted(range(6), key=lambda i: raw_he[i], reverse=True)
    M_lll = [M_lll[i] for i in perm6]
    U_lll = [U_lll[i] for i in perm6]
    half_ext = [raw_he[i] for i in perm6] + [Rb / v0_norm]
    spans = [2 * int(math.ceil(h)) + 1 for h in half_ext]
    brick_shape = [16, 16, 16, 16, 8, 8, 1]
    nbricks = [math.ceil(s / b) for s, b in zip(spans, brick_shape)]
    brick_bits = [int(math.ceil(math.log2(n))) for n in nbricks]
    assert brick_bits == [7, 7, 6, 6, 7, 7, 6] and sum(brick_bits) == 46
    M7_lll = [M_lll[i] + [0.0] for i in range(6)] + [[0.0] * 6 + [v0_norm / 1.35]]
    max_hdiag = max(
        math.sqrt(sum(sum((1.0 if ((msk >> i) & 1) else -1.0) * (brick_shape[i] / 2.0) * M7_lll[i][c] for i in range(7))**2 for c in range(7)))
        for msk in range(128)
    )
    steiner_7d = (1.0 + 2.0 * max_hdiag / Ra)**7  # proved disjoint-packing upper bound (brick diameter 2*h)
    brick_geom = {
        "lll_Oh_det": int(det_frac(U_lll)), "brick_shape": brick_shape, "lll_coord_spans": spans,
        "lut_axis_bits": brick_bits, "lut_total_bits": sum(brick_bits),
        "max_brick_half_diag": round(max_hdiag, 3), "steiner_7d_expansion": round(steiner_7d, 4),
    }
    # Unconditional O_h^* unit-group proof:
    #   (a) Torsion mu(K_h) = {+-1}: q = 107 splits h completely (6 linear factors mod 107), and 3, 4, 7 nmid (107 - 1) = 106!
    q_tor = 107
    hm_107 = [c % q_tor for c in H_COEFF]
    xp_107 = ppow_q([0, 1], q_tor, hm_107, q_tor)
    df_107 = list(xp_107) + [0] * max(0, 2 - len(xp_107)); df_107[1] = (df_107[1] - 1) % q_tor
    assert len(pgcd_q(df_107, hm_107, q_tor)) == 7 and (q_tor - 1) % 3 != 0 and (q_tor - 1) % 4 != 0 and (q_tor - 1) % 7 != 0
    #   (b) Index-1 proof [O_h^*/{+-1} : <e1, e2>] = 1 via exhaustive 6D enumeration of ALL x in O_h with ||iota(x)||_2^2 <= 11.0:
    #       e1 = 1 - y ([1,-1,0,0,0,0]), e2 = e1 * sigma(e1) = sigma^2(e1)^-1 ([0,1,0,-1,0,1]) generate a hexagonal log-lattice of
    #       length L = 1.089534 -> covering radius r_cov = L/sqrt(3) = 0.629043 -> any smaller unit must have ||iota(eta)||_2^2 <= 3.990 << 11.0!
    # Compute exact sigma action matrix on B_OH programmatically from sigma(y) = (9-4y-5y^2+y^3+3y^4-2y^5)/3:
    sy = [3, -2, -1, 1, 1, -2]
    sy2 = oh_mul_mod(sy, sy, mult_oh, 0); sy3 = oh_mul_mod(sy2, sy, mult_oh, 0)
    sy4 = oh_mul_mod(sy3, sy, mult_oh, 0); sy5 = oh_mul_mod(sy4, sy, mult_oh, 0)
    sb5_num = [sy5[i] + sy3[i] + sy2[i] - sy[i] for i in range(6)]
    assert all(x % 3 == 0 for x in sb5_num)
    sig_oh = [[1, 0, 0, 0, 0, 0], sy, sy2, sy3, sy4, [x // 3 for x in sb5_num]]
    def apply_sig(v): return [sum(v[i] * sig_oh[i][j] for i in range(6)) for j in range(6)]
    assert apply_sig(apply_sig(apply_sig([0, 1, 0, 0, 0, 0]))) == [0, 1, 0, 0, 0, 0]
    assert apply_sig([0, -3, 0, 1, 1, -3]) == [0, -3, 0, 1, 1, -3]  # sigma(w) == w!
    e1_oh, e2_oh = [1, -1, 0, 0, 0, 0], [0, 1, 0, -1, 0, 1]
    assert abs(oh_norm_int(e1_oh, mult_oh)) == 1 and abs(oh_norm_int(e2_oh, mult_oh)) == 1
    assert oh_mul_mod(e1_oh, apply_sig(e1_oh), mult_oh, 0) == e2_oh
    assert oh_mul_mod(e2_oh, apply_sig(apply_sig(e1_oh)), mult_oh, 0) == [1, 0, 0, 0, 0, 0]
    def oh_log_emb(c):
        em = [complex(sum(c[i] * m_oh[i][2 * k] for i in range(6)), sum(c[i] * m_oh[i][2 * k + 1] for i in range(6))) for k in range(3)]
        return [math.log(abs(z)) for z in em]
    le1, le2 = oh_log_emb(e1_oh), oh_log_emb(e2_oh)
    L_hex = math.sqrt(sum(x * x for x in le1))
    r_cov = L_hex / math.sqrt(3.0)
    reg_Oh = 4.0 * abs(le1[0] * le2[1] - le1[1] * le2[0])
    # Exhaustive 6D Fincke-Pohst enumeration over M_lll with ||iota(x)||_2^2 <= 11.0:
    Bs6, mu6f, Bn6f = [], [[0.0] * 6 for _ in range(6)], [0.0] * 6
    for i in range(6):
        v = list(M_lll[i])
        for j in range(i):
            mu6f[i][j] = sum(M_lll[i][m] * Bs6[j][m] for m in range(6)) / Bn6f[j]
            v = [v[m] - mu6f[i][j] * Bs6[j][m] for m in range(6)]
        Bs6.append(v); Bn6f[i] = sum(x * x for x in v)
    xc6, n_pts11, units11 = [0] * 6, 0, []
    def enum_u(k, dist):
        nonlocal n_pts11
        ch = -sum(xc6[j] * mu6f[j][k] for j in range(k + 1, 6))
        rad = math.sqrt(max(0.0, (11.2 - dist) / Bn6f[k]))
        for xv in range(int(math.floor(ch - rad)) - 1, int(math.ceil(ch + rad)) + 2):
            nd = dist + (xv - ch)**2 * Bn6f[k]
            if nd <= 11.2:
                xc6[k] = xv
                if k == 0:
                    oh_c = [sum(xc6[i] * U_lll[i][m] for i in range(6)) for m in range(6)]
                    if any(oh_c):
                        n2 = sum(sum(xc6[i] * M_lll[i][col] for i in range(6))**2 for col in range(6))
                        if n2 <= 11.0:
                            n_pts11 += 1
                            if abs(oh_norm_int(oh_c, mult_oh)) == 1:
                                ln = math.sqrt(sum(x * x for x in oh_log_emb(oh_c)))
                                units11.append(ln)
                else:
                    enum_u(k - 1, nd)
    enum_u(5, 0.0)
    assert n_pts11 == 116 and len(units11) == 20
    assert all(ln < 1e-6 or ln > r_cov + 0.40 for ln in units11)  # ZERO units in (0, r_cov] -> EXACT index 1!
    # Live canonical (O_h^* x| C_6)-orbit deduplication test on 50 random pairs (a, b) in O_h^2:
    # Compute exact inverses of e1, e2 via exact linear solve over Q in mult_oh:
    def oh_inv_unit(u):
        M = [[Fraction(sum(u[i] * mult_oh[i][j][row] for i in range(6))) for j in range(6)] + [Fraction(1 if row == 0 else 0)] for row in range(6)]
        for col in range(6):
            piv = next(r for r in range(col, 6) if M[r][col] != 0)
            M[col], M[piv] = M[piv], M[col]; dv = M[col][col]; M[col] = [x / dv for x in M[col]]
            for r in range(6):
                if r != col and M[r][col] != 0:
                    f = M[r][col]; M[r] = [M[r][j] - f * M[col][j] for j in range(7)]
        res = [int(M[i][6]) for i in range(6)]
        assert oh_mul_mod(u, res, mult_oh, 0) == [1, 0, 0, 0, 0, 0]
        return res
    e1_inv, e2_inv = oh_inv_unit(e1_oh), oh_inv_unit(e2_oh)
    def unit_mul(k1, k2):
        res = [1, 0, 0, 0, 0, 0]
        b1, b2 = (e1_oh if k1 >= 0 else e1_inv), (e2_oh if k2 >= 0 else e2_inv)
        for _ in range(abs(k1)): res = oh_mul_mod(res, b1, mult_oh, 0)
        for _ in range(abs(k2)): res = oh_mul_mod(res, b2, mult_oh, 0)
        return res
    def canon_rep(a, b):
        # Canonicalize (a, b) under O_h^* x| C_6 by minimizing rounded Q = ||a||^2/Ra^2 + ||b||^2/Rb^2, then exact lex order:
        # First bring log-energy vector near 0 via Babai rounding in hexagonal lattice <le1, le2>, then check local 3x3 + 6 C_6 conjugates!
        def energy(aa, bb):
            ea = [sum(aa[i] * m_oh[i][2 * k] for i in range(6))**2 + sum(aa[i] * m_oh[i][2 * k + 1] for i in range(6))**2 for k in range(3)]
            eb = [sum(bb[i] * m_oh[i][2 * k] for i in range(6))**2 + sum(bb[i] * m_oh[i][2 * k + 1] for i in range(6))**2 for k in range(3)]
            return [ea[k] / (Ra * Ra) + eb[k] / (Rb * Rb) for k in range(3)]
        det_l = le1[0] * le2[1] - le1[1] * le2[0]
        ek = energy(a, b); lg = [0.5 * math.log(max(x, 1e-300)) for x in ek]
        avg_l = sum(lg) / 3.0; l0 = [x - avg_l for x in lg]
        n1_0 = int(round(-(l0[0] * le2[1] - l0[1] * le2[0]) / det_l))
        n2_0 = int(round(-(-l0[0] * le1[1] + l0[1] * le1[0]) / det_l))
        u0 = unit_mul(n1_0, n2_0)
        a0, b0 = oh_mul_mod(u0, a, mult_oh, 0), oh_mul_mod(u0, b, mult_oh, 0)
        best_key = None
        for d1 in (-1, 0, 1):
            for d2 in (-1, 0, 1):
                ud = unit_mul(d1, d2)
                aa, bb = oh_mul_mod(ud, a0, mult_oh, 0), oh_mul_mod(ud, b0, mult_oh, 0)
                for j in range(3):
                    for sgn_b in (1, -1):
                        bb_s = [sgn_b * v for v in bb]
                        for sgn_all in (1, -1):
                            ca, cb = tuple(sgn_all * v for v in aa), tuple(sgn_all * v for v in bb_s)
                            q_val = round(sum(energy(ca, cb)), 11)
                            ky = (q_val, ca, cb)
                            if best_key is None or ky < best_key: best_key = ky
                    aa, bb = apply_sig(aa), apply_sig(bb)
        return best_key[1], best_key[2]
    rng_u = random.Random(20261215 ^ 0x0417)
    for _ in range(50):
        aa = [rng_u.randint(-15, 15) for _ in range(6)]; bb = [rng_u.randint(-15, 15) for _ in range(6)]
        if aa == [0] * 6 or bb == [0] * 6: continue
        c0 = canon_rep(aa, bb)
        u_r = unit_mul(rng_u.randint(-2, 2), rng_u.randint(-2, 2))
        a2, b2 = oh_mul_mod(u_r, aa, mult_oh, 0), oh_mul_mod(u_r, bb, mult_oh, 0)
        for _ in range(rng_u.randrange(3)): a2, b2 = apply_sig(a2), apply_sig(b2)
        if rng_u.randrange(2): b2 = [-v for v in b2]
        assert canon_rep(a2, b2) == c0
    unit_proof = {
        "torsion_mu_eq_pm1_split_prime": q_tor, "unit_rank": 2,
        "fundamental_units": {"e1_1_minus_y": e1_oh, "e2_e1_mul_sigma_e1": e2_oh},
        "hex_log_length": round(L_hex, 6), "covering_radius_rcov": round(r_cov, 6),
        "regulator_Oh": round(reg_Oh, 6), "exhaustive_6d_ball_le_11_nonzero_pts": n_pts11,
        "exhaustive_6d_ball_units_found": len(units11), "unit_index1_proved": True,
        "canonical_dedup_50_random_orbits_exact": True,
    }
    return {
        "disc_Oh": disc_oh, "zassenhaus_p_maximal": pmax,
        "unit_group_Oh_proof": unit_proof,
        "unimodular_7d_slice_v0": {"coeffs": V0_COEFFS, "det": 1, "minkowski_norm": round(v0_norm, 6)},
        "brick_tiling_7d": brick_geom,
        "h_irred_mod_p_and_frob4_eq_sigma": True, "g_M1_divides_f_M1_and_irred_over_Fp6": True,
        "x_frob10_eq_neg_x_verified": True, "explicit_Fp12_isomorphism_Phi_g_order_r": True,
        "ncg_6u2_4u_2_factorization": "2^2 * 17 * 11329 * 49876612244467 (46b) * 3850419185652678433 (62b)",
        "tau_lambda10_order_6_verified": True, "chi_isotypic_sm_rank_verified_in": "stnfs_prod_sm.verify_prod_schirokauer_and_ideals",
        "canonical_det_Oh": round(det_Oh, 6),
    }, mult_oh, m_oh, w_pairs, v0_norm, U_lll, M_lll, brick_geom, (le1, le2)


# ---- Check 3: Live Pure Base ARMv8-A Emulation of 13 Shared Kernels (26 Total) ----
def verify_arm64_kernels(seed):
    asm_text, asm_len, asm_sha, _ = load_asm_source()
    cpu = AArch64ScalarCPU(asm_text); rng = random.Random(seed ^ 0xA864)
    def set4(base, val):
        for i in range(4): cpu.regs[base + i] = (val >> (64 * i)) & MASK64
    get4 = lambda: sum(cpu.regs[i] << (64 * i) for i in range(4))
    cpu.regs[31] = 0x90000
    buf = 0x10000
    for i in range(4096): cpu.mem[buf + i] = 40 + (i % 17)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = buf + 7, buf + 4007, 40, 9
    ir_sla = cpu.call("sieve_line_add")
    assert all(cpu.mem[buf + i] == ((40 + (i % 17)) + (9 if 7 <= i < 4007 and (i - 7) % 40 == 0 else 0)) & 0xff for i in range(4096))
    eps_t = 327
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4], cpu.regs[5] = (
        (-7) & MASK64, int(4.5 * 65536) & MASK64, int(3.0 * 65536), 500000, 1 << 45, eps_t
    )
    ir_fpn = cpu.call("sieve_fp7_node_step")
    df = max(0, abs(((-7) << 16) - int(4.5 * 65536)) - eps_t)
    assert cpu.regs[0] == 500000 + ((df * df * int(3.0 * 65536)) >> 16) and cpu.regs[1] == 1
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4], cpu.regs[5] = (
        4, (4 << 16) + 100, int(3.0 * 65536), 500000, 1 << 45, eps_t
    )
    _ = cpu.call("sieve_fp7_node_step"); assert cpu.regs[0] == 500000 and cpu.regs[1] == 1
    # Emulate sieve_fp7_brick_emit on 50 consecutive 7D leaf points testing COMPLETE ZERO-DROP FLUSH-AND-RESUME:
    #   brick 0: 16 active emits; brick 1: chunk cap = 6 entries -> PAUSES at point #23 (remaining=28, sentinel untouched!),
    #   caller flushes brick 1 via sieve_bucket_apply into persistent brick byte buffer, resets chunk, and RESUMES ->
    #   emits ALL remaining 10 active hits of brick 1 (total 32/32 active hits, ZERO DROPPED!) and skips 18 NULL brick-2 pts!
    pt_a, st_a, bp, b0, sbf, sbg, osrv = 0x18000, 0x18100, 0x20000, 0x30000, 0x40000, 0x42000, 0x50000
    for i, v in enumerate([0, 3, 5, 2, 1, 0, 0]): cpu._s64(pt_a + 8 * i, v)
    for i, v in enumerate([1, 0, 0, 0, 0, 0, 0]): cpu._s64(st_a + 8 * i, v)
    b1 = 0x30400
    cpu._s32(b1 + 24, 0xDEADBEEF)  # sentinel strictly at chunk end_ptr of brick 1!
    cpu._s64(bp + 0, b0); cpu._s64(bp + 8, b0 + 256)
    cpu._s64(bp + 16, b1); cpu._s64(bp + 24, b1 + 24)  # chunk cap = 6 entries -> triggers flush pause!
    cpu._s64(bp + 32, 0); cpu._s64(bp + 40, 0)         # NULL brick 2
    cpu._s64(bp + 48, 0); cpu._s64(bp + 56, 0)         # NULL brick 3
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = pt_a, st_a, 50, bp, 9 << 22
    ir_emit = cpu.call("sieve_fp7_brick_emit")
    assert cpu.regs[0] == 22 and cpu.regs[1] == 28 and cpu.regs[2] == bp + 16
    assert cpu._l64(bp + 0) == b0 + 64 and cpu._l64(bp + 16) == b1 + 24
    assert cpu._l32(b1 + 24) == 0xDEADBEEF  # chunk boundary NEVER overwritten!
    assert cpu._l64(pt_a) == 22             # exact saved resume coordinate a0=22!
    # Flush brick 1's 6 entries via sieve_bucket_apply into persistent brick buffer (at 0x60000), reset chunk, resume:
    pbuf1 = 0x60000
    for off_i in range(16):
        cpu.mem[pbuf1 + (off_i | (3 << 4) | (5 << 8) | (2 << 12) | (1 << 16))] = 50
    cpu.regs[0], cpu.regs[1], cpu.regs[2] = b1, b1 + 24, pbuf1
    cpu.call("sieve_bucket_apply")
    cpu._s64(bp + 16, b1); cpu._s64(bp + 24, b1 + 64)  # reset chunk after flush!
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = pt_a, st_a, 28, bp, 9 << 22
    cpu.call("sieve_fp7_brick_emit")
    assert cpu.regs[0] == 10 and cpu.regs[1] == 0 and cpu._l64(bp + 16) == b1 + 40
    cpu.regs[0], cpu.regs[1], cpu.regs[2] = b1, b1 + 40, pbuf1
    cpu.call("sieve_bucket_apply")
    # Verify ALL 16 brick-1 cells received +9 (6 before flush + 10 after flush = 16/16 ZERO DROPPED!):
    assert all(cpu.mem[pbuf1 + (off_i | (3 << 4) | (5 << 8) | (2 << 12) | (1 << 16))] == 59 for off_i in range(16))
    # Restore pt_a to initial point for steady-state measurement below:
    for i, v in enumerate([0, 3, 5, 2, 1, 0, 0]): cpu._s64(pt_a + 8 * i, v)
    exp_o0 = 0 | (3 << 4) | (5 << 8) | (2 << 12) | (1 << 16)
    assert cpu._l32(b0) == ((9 << 22) | exp_o0)
    # Test sieve_bucket_apply + sieve_threshold_scan_dual_reinit (biased non-wrapping s=1/7 constants):
    init_fb, init_gb = 61, 56
    for i in range(4096): cpu.mem[sbf + i] = init_fb; cpu.mem[sbg + i] = init_gb
    # Create a tiny 50-entry bucket for sieve_bucket_apply timing & correctness:
    ba = 0x31000
    for k in range(50): cpu._s32(ba + 4 * k, (9 << 22) | (17 + 61 * k))
    cpu.mem[sbf + 627], cpu.mem[sbg + 627] = 121, 132   # 627 (=17+10*61): +9 -> f=130, g=132 -> JOINT HIT
    cpu.mem[sbf + 2030], cpu.mem[sbg + 2030] = 130, 110 # f>=128, g<128 -> NOT joint
    cpu.mem[sbf + 1237], cpu.mem[sbg + 1237] = 120, 135 # 1237 (=17+20*61): +9 -> f=129, g=135 -> JOINT HIT
    cpu.regs[0], cpu.regs[1], cpu.regs[2] = ba, ba + 200, sbf
    ir_app = cpu.call("sieve_bucket_apply")
    assert cpu.mem[sbf + 17] == init_fb + 9 and cpu.mem[sbf + 627] == 130
    init_f64 = sum(init_fb << (8 * k) for k in range(8))
    init_g64 = sum(init_gb << (8 * k) for k in range(8))
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4], cpu.regs[5], cpu.regs[6] = (
        sbf, sbg, 256, 0x8080808080808080, init_f64, init_g64, osrv
    )
    ir_scn = cpu.call("sieve_threshold_scan_dual_reinit")
    assert cpu.regs[0] == 2 and (cpu._l32(osrv), cpu._l32(osrv + 4)) == (627, 1237)
    assert all(cpu.mem[sbf + i] == init_fb and cpu.mem[sbg + i] == init_gb for i in range(4096))
    for i in range(4): cpu.regs[19 + i] = (R >> (64 * i)) & MASK64
    cpu.regs[23] = R_INV
    for _ in range(8):
        a, b = rng.randrange(R), rng.randrange(R)
        set4(0, a); set4(4, b); ir_fa = cpu.call("fp_add_mod"); assert get4() == (a + b) % R
        set4(0, a); set4(4, b); ir_fs = cpu.call("fr_sub_mod"); assert get4() == (a - b) % R
        set4(0, (a * R_MONT_R) % R); set4(4, (b * R_MONT_R) % R)
        ir_fm = cpu.call("fr_mul_mont"); assert get4() == (a * b * R_MONT_R) % R
    va, ea, smc, smv, la, oa, da = 0x60000, 0x70000, 0x72000, 0x72200, 0x72400, 0x72600, 0x72800
    Vs = [rng.randrange(R) for _ in range(64)]
    for i, v in enumerate(Vs): cpu.write_u256(va + 32 * i, (v * R_MONT_R) % R)
    bl = [[(rng.randrange(64), (bi * 11 + k) % 2) for k in range(11)] for bi in range(3)]; off = ea
    for bkt in bl:
        for col, sgn in bkt: cpu._s64(off, (sgn << 63) | col); off += 8
    sc_v, sv_v = [rng.randrange(R) for _ in range(5)], [rng.randrange(R) for _ in range(5)]
    for m in range(5):
        cpu.write_u256(smc + 32 * m, (sc_v[m] * R_MONT_R) % R); cpu.write_u256(smv + 32 * m, (sv_v[m] * R_MONT_R) % R)
    cpu.write_u256(la, (LAM10 * R_MONT_R) % R)
    for bi in range(3): cpu._s64(da + 8 * bi, len(bl[bi]))
    cpu._s64(da + 24, ea); cpu._s64(da + 32, smc); cpu._s64(da + 40, smv)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = da, va, oa, la; ir_spmv = cpu.call("spmv_fr_row_z6")
    bs = [sum(((-Vs[c]) if s else Vs[c]) for c, s in bkt) % R for bkt in bl]
    assert cpu.read_u256(oa) == ((bs[2] + LAM10 * (bs[1] + LAM10 * bs[0]) + sum(sc_v[m] * sv_v[m] for m in range(5))) * R_MONT_R) % R
    for i in range(4): cpu.regs[19 + i] = (P >> (64 * i)) & MASK64
    cpu.regs[23] = P_INV; ca = 0x80000
    cpu.write_u256(ca, P); cpu._s64(ca + 32, P_INV); cpu._s64(ca + 40, MU64_P)
    for i in range(5): cpu._s64(ca + 48 + 8 * i, ((128 * P) >> (64 * i)) & MASK64)
    cpu.regs[24] = ca; af, bf = rng.randrange(P), rng.randrange(P)
    set4(0, (af * R_MONT_P) % P); set4(4, (bf * R_MONT_P) % P)
    ir_pmu = cpu.call("fp_mul_unred"); ir_pr8 = cpu.call("fp_mont_red_8"); assert get4() == (af * bf * R_MONT_P) % P
    vs9 = -(50 * P * P) + af * bf; vu = vs9 & ((1 << 576) - 1)
    for i in range(9): cpu.regs[8 + i] = (vu >> (64 * i)) & MASK64
    ir_pr9 = cpu.call("fp_mont_red_signed9"); assert get4() == (vs9 * R_MONT_P_INV) % P
    def pre_exp(T):
        (g0, g1, g2), (h0, h1, h2) = T
        m2 = lambda u: ((u[0] * R_MONT_P) % P, (u[1] * R_MONT_P) % P)
        a2 = lambda u, v: ((u[0] + v[0]) % P, (u[1] + v[1]) % P)
        def p6(X):
            x0, x1, x2 = m2(X[0]), m2(X[1]), m2(X[2])
            return [z for p in (x0, x1, x2, a2(x0, x1), a2(x0, x2), a2(x1, x2)) for z in (p[0], p[1], (p[0] + p[1]) % P)]
        G, H = (g0, g1, g2), (h0, h1, h2)
        return p6(G) + p6(H) + p6((a2(G[0], H[0]), a2(G[1], H[1]), a2(G[2], H[2])))
    gtw = poly_to_tower(G_POLY); rtw, mtw = fp12_pow(gtw, rng.randrange(1, R)), fp12_pow(gtw, rng.randrange(1, R))
    sa, mpa = 0x82000, 0x84000
    for i, c in enumerate([rtw[b][j][k] for b in range(2) for j in range(3) for k in range(2)]): cpu.write_u256(sa + 32 * i, (c * R_MONT_P) % P)
    for i, c in enumerate(pre_exp(mtw)): cpu.write_u256(mpa + 32 * i, c)
    cpu.regs[25], cpu.regs[0] = sa, mpa; ir_f12 = cpu.call("fp12_mul_kara_pre")
    gf = [(cpu.read_u256(sa + 32 * i) * R_MONT_P_INV) % P for i in range(12)]
    assert (((gf[0], gf[1]), (gf[2], gf[3]), (gf[4], gf[5])), ((gf[6], gf[7]), (gf[8], gf[9]), (gf[10], gf[11]))) == fp12_mul(rtw, mtw)
    # Measure EXACT steady-state active-hit Ir of hard-capped sieve_fp7_brick_emit via (64 active - 32 active) / 32:
    b2, b3 = 0x30800, 0x30c00
    for idx, base in enumerate((b0, b1, b2, b3)):
        cpu._s64(bp + 16 * idx, base); cpu._s64(bp + 16 * idx + 8, base + 256)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = pt_a, st_a, 32, bp, 9 << 22
    ir_e32 = cpu.call("sieve_fp7_brick_emit"); assert cpu.regs[0] == 32
    for idx, base in enumerate((b0, b1, b2, b3)):
        cpu._s64(bp + 16 * idx, base); cpu._s64(bp + 16 * idx + 8, base + 256)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = pt_a, st_a, 64, bp, 9 << 22
    ir_e64 = cpu.call("sieve_fp7_brick_emit"); assert cpu.regs[0] == 64
    emit_active_ir = round((ir_e64 - ir_e32) / 32.0, 2)
    return {
        "asm_bytes": asm_len, "asm_sha256": asm_sha, "asm_source_verified": True,
        "static_insns": len(cpu.insns), "mnemonics_count": len(cpu.used_mnemonics),
        "pure_base_armv8a_verified": True, "zero_drop_flush_resume_verified": True,
        "measured_ir": {
            "sieve_line_add_per_hit": round((ir_sla - 3) / 100.0, 2),
            "sieve_fp7_node_step": ir_fpn,
            "sieve_fp7_brick_emit_per_hit": emit_active_ir,
            "sieve_bucket_apply_per_hit": round((ir_app - 3) / 50.0, 2),
            "sieve_threshold_scan_dual_reinit_per_cell": round(ir_scn / 4096.0, 3),
            "fp_add_mod": ir_fa, "fr_sub_mod": ir_fs, "fr_mul_mont": ir_fm,
            "spmv_fr_row_z6_33sp_5sm": ir_spmv, "fp_mul_unred": ir_pmu,
            "fp_mont_red_8": ir_pr8, "fp_mont_red_signed9": ir_pr9, "fp12_mul_kara_pre": ir_f12,
        },
    }
