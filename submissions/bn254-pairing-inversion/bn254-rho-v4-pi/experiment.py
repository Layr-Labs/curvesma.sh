#!/usr/bin/env python3
"""Pure-stdlib self-contained verifier for bn254-rho-v4-pi (BN254 Pairing Inversion).

Checks:
  1. Pinned BN254 parameters (p, r, u, P0 on G1, Q0 on G2, [r]Q0 == O, exact optimal Ate
     pairing e(P0, Q0) == g bit-exact against all 12 pinned hex coefficients, g^r == 1),
     plus (P0, [x]Q0) bilinearity reduction, identity Q = O check, and 100% COMPLETE
     instrumented primitive counting (OpCounter) across EVERY modular arithmetic operation
     of PI post-processing — including derivation of B2 = 3/(9+alpha), ZETA6 = 82^((p-1)/6),
     ZETA6^0..5, Frobenius constants cx1/cy1/cx2/cy2, Fermat a^(p-2) inversions, worst-case
     254-bit Q = [x]Q0, on-curve/[r]Q == O, and full optimal Ate pairing e(P0, Q) == z with
     explicit binary square-and-multiply hard final exp (p^4 - p^2 + 1)//r. Zero bare pow()
     or uninstrumented derived constants exist anywhere in the PI pipeline.
  2. Live instruction-by-instruction pure base ARMv8-A scalar emulation of kernels_add.s
     (-march=armv8-a -mgeneral-regs-only; zero SIMD/NEON/LSE/LS64/x18; self-contained via
     SHA-256-verified zlib+base64 embedding, cross-checked bit-for-bit against sibling
     kernels_add.s when present). Verifies fp_add_mod, fp_mul_unred, fp_mont_red_8,
     fp_mont_red_signed9, fp12_mul_kara_pre, 128-bit trail_len carry across 2^64, 88-bit DP
     hit return (x0 == 1), constant-time 9,777 Ir/step across 20 steps, and bit-exact g^a z^b == R.
  3. 2,048-step real 254-bit BN254 G_T pure-additive Teske 64-offset walk using the exact
     production 256-bit salted 128-bit SplitMix/ARX mixer on c_{0,0} Montgomery limbs.
  4. Toy empirical validation on 254-bit prime-field subgroups (r_1 = 15,101 and r_2 = 60,013)
     using the exact same 4x64 Montgomery coordinate layout and exact same production mix_128
     hash: single-walk scaling and multi-trail DP scalar recovery (200 trials each).
  5. Complete C = 20,000 instruction ledger deriving ALL PI post-processing costs strictly
     from the three live-emulated base ARMv8-A primitives (fp_mul = 200 Ir, fp_add_sub = 50 Ir,
     fp12_mul = 12,000 Ir), peak memory census, exact rational FIX-U gate (lo_run = 98/100,
     K_gate = 7,341,051,213,006,862,378), slowdown sensitivity up to c = 1.25, and claimed
     score bound <= 125.10 (12510/100).
"""
import base64
import hashlib
import json
import math
import os
import random
import struct
import sys
import time
import zlib
from fractions import Fraction

TRACK = "bn254-pairing-inversion"
CLAIMED_NUM = 12510
CLAIMED_DEN = 100
CLAIMED_SCORE = CLAIMED_NUM / CLAIMED_DEN

# Embedded pure base ARMv8-A assembly (kernels_add.s) with exact SHA-256 integrity check
EMBEDDED_ASM_SHA256 = "45a15275220788e7120495cfe0cca2327be287b34a4c043f6969abaa8b7d4500"
EMBEDDED_ASM_BYTES_LEN = 27350
EMBEDDED_ASM_ZLIB_B64 = (
    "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"
    "U6Vf"
)

# Pinned Ethereum BN254 (alt_bn128) protected profile constants ONLY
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
G_POLY_HEX = [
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
]
G_POLY = [int(h, 16) for h in G_POLY_HEX]

# Public Montgomery representation constants of the fixed modulus p
R_MONT = pow(2, 256, P)
R_MONT_INV = pow(R_MONT, P - 2, P)
P_INV = (-pow(P, -1, 1 << 64)) % (1 << 64)
MU64 = (1 << 314) // P
MASK64 = (1 << 64) - 1
MIX_C1 = 0xbf58476d1ce4e5b9
MIX_C2 = 0x94d049bb133111eb

# Non-sparse 254-bit primes near BN254 P with exact prime-order subgroups for toy validation
TOY_SUBGROUPS = [
    (
        15101,
        0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d886c93b,
        0x24fbb7452f847b23a36b7bc54e712a860e5d6e35cc43bf1caae20aeaea7ad114,
    ),
    (
        60013,
        0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d895e77b,
        0x1a3c18d03ebd7e4df2f876dbeabc2f60d76ba43fcf3f1e7f5bb5f326199c36e3,
    ),
]

ALLOWED_BASE_ARMV8A = {
    "add", "adds", "adc", "adcs", "sub", "subs", "sbc", "sbcs",
    "mul", "umulh", "madd",
    "and", "ands", "orr", "eor", "lsl", "lsr", "extr", "ubfx",
    "mov", "cmp", "csel", "cset",
    "b", "b.lt", "b.ge", "b.eq", "b.ne", "b.hs", "b.lo", "b.gt", "b.le",
    "cbz", "cbnz", "tbz", "tbnz", "bl", "ret",
    "ldr", "str", "ldp", "stp",
}


class OpCounter:
    """Complete primitive operation counter for ALL BN254 F_p, G_2, and Ate pairing ops.

    Every modular operation outside fp12_mul goes strictly through fp_add, fp_sub, fp_neg,
    fp_mul (including Fermat inversion a^{p-2} and all derived constant constructions:
    B2 = 3/(9+alpha), ZETA6 = 82^((p-1)/6), ZETA6^0..5, and cx1/cy1/cx2/cy2).
    """
    def __init__(self):
        self.fp_mul = 0
        self.fp_add_sub = 0
        self.fp12_mul = 0
        self._in_fp12 = 0

    def add_fp_mul(self, n=1):
        if self._in_fp12 == 0:
            self.fp_mul += n

    def add_fp_add_sub(self, n=1):
        if self._in_fp12 == 0:
            self.fp_add_sub += n

    def add_fp12_mul(self, n=1):
        self.fp12_mul += n

    def snapshot(self):
        return {
            "fp_mul": self.fp_mul,
            "fp_add_sub": self.fp_add_sub,
            "fp12_mul": self.fp12_mul,
        }

    @staticmethod
    def diff(after, before):
        return {k: after[k] - before[k] for k in ("fp_mul", "fp_add_sub", "fp12_mul")}


ACTIVE_CTR = None


def load_asm_source():
    asm_bytes = zlib.decompress(base64.b64decode(EMBEDDED_ASM_ZLIB_B64))
    assert len(asm_bytes) == EMBEDDED_ASM_BYTES_LEN
    sha = hashlib.sha256(asm_bytes).hexdigest()
    assert sha == EMBEDDED_ASM_SHA256
    sibling_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kernels_add.s")
    if os.path.isfile(sibling_path):
        with open(sibling_path, "rb") as f:
            sib = f.read()
        assert sib == asm_bytes, "Sibling kernels_add.s differs from embedded SHA-256-pinned copy!"
        src_mode = "sibling_and_embedded_sha256_matched"
    else:
        src_mode = "embedded_sha256_verified"
    return asm_bytes.decode("utf-8"), len(asm_bytes), sha, src_mode


def mix_128_u256(val_u256, salt):
    """Exact bit-for-bit match of gt_add_trail_run's 256-bit salted 128-bit SplitMix/ARX mixer."""
    w0 = (val_u256 & MASK64) ^ salt[0]
    w1 = ((val_u256 >> 64) & MASK64) ^ salt[1]
    w2 = ((val_u256 >> 128) & MASK64) ^ salt[2]
    w3 = ((val_u256 >> 192) & MASK64) ^ salt[3]
    x = (w0 ^ w2) & MASK64
    y = (w1 ^ w3) & MASK64
    x = ((x ^ (x >> 30)) * MIX_C1) & MASK64
    y = ((y ^ (y >> 30)) * MIX_C2) & MASK64
    x = (x ^ y) & MASK64
    y = (y ^ (x >> 27)) & MASK64
    x = ((x ^ (x >> 27)) * MIX_C2) & MASK64
    y = ((y ^ (y >> 31)) * MIX_C1) & MASK64
    return x ^ (x >> 31), y ^ (y >> 31)


# ---- Fully Instrumented BN254 F_p / F_p2 / F_p6 / F_p12 / G_2 / Optimal Ate Pairing ----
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
    """Exact binary square-and-multiply in F_p; every squaring and multiply hits fp_mul."""
    res, base = 1, a % P
    while e > 0:
        if e & 1:
            res = fp_mul(res, base)
        e >>= 1
        if e > 0:
            base = fp_mul(base, base)
    return res

def fp_inv(a):
    """Exact Fermat inversion a^{p-2} mod p using only instrumented fp_mul."""
    return fp_pow(a, P - 2)

def poly_to_tower(c):
    def pair(i): return ((c[i] + 9 * c[i + 6]) % P, c[i + 6] % P)
    return ((pair(0), pair(2), pair(4)), (pair(1), pair(3), pair(5)))

def tower_to_poly(T):
    (g0, g1, g2), (h0, h1, h2) = T
    c = [0] * 12
    for i, (re, im) in enumerate([g0, h0, g1, h1, g2, h2]):
        c[i] = (re - 9 * im) % P
        c[i + 6] = im % P
    return c

def fp2_add(a, b): return (fp_add(a[0], b[0]), fp_add(a[1], b[1]))
def fp2_sub(a, b): return (fp_sub(a[0], b[0]), fp_sub(a[1], b[1]))
def fp2_neg(a): return (fp_neg(a[0]), fp_neg(a[1]))
def fp2_conj(a): return (a[0], fp_neg(a[1]))

def fp2_mul(a, b):
    return (
        fp_sub(fp_mul(a[0], b[0]), fp_mul(a[1], b[1])),
        fp_add(fp_mul(a[0], b[1]), fp_mul(a[1], b[0])),
    )

def fp2_sq(a):
    t = fp_mul(a[0], a[1])
    return (fp_mul(fp_add(a[0], a[1]), fp_sub(a[0], a[1])), fp_add(t, t))

def fp2_scale(a, s):
    return (fp_mul(a[0], s), fp_mul(a[1], s))

def fp2_mul_xi(a):
    # 9*x = 8*x + x via 3 doublings + 1 add (4 fp_add_sub per coord, plus 1 sub & 1 add = 10 total)
    a0_2 = fp_add(a[0], a[0]); a0_4 = fp_add(a0_2, a0_2); a0_8 = fp_add(a0_4, a0_4); a0_9 = fp_add(a0_8, a[0])
    a1_2 = fp_add(a[1], a[1]); a1_4 = fp_add(a1_2, a1_2); a1_8 = fp_add(a1_4, a1_4); a1_9 = fp_add(a1_8, a[1])
    return (fp_sub(a0_9, a[1]), fp_add(a[0], a1_9))

def fp2_inv(a):
    norm = fp_add(fp_mul(a[0], a[0]), fp_mul(a[1], a[1]))
    ni = fp_inv(norm)
    return (fp_mul(a[0], ni), fp_neg(fp_mul(a[1], ni)))

def fp2_pow(a, e):
    res, base = (1, 0), a
    while e > 0:
        if e & 1:
            res = fp2_mul(res, base)
        e >>= 1
        if e > 0:
            base = fp2_mul(base, base)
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
    if ACTIVE_CTR is not None:
        ACTIVE_CTR.add_fp12_mul(1)
        ACTIVE_CTR._in_fp12 += 1
    try:
        v0, v1 = fp6_mul(a[0], b[0]), fp6_mul(a[1], b[1])
        return (fp6_add(v0, fp6_mul_v(v1)), fp6_sub(fp6_mul(fp6_add(a[0], a[1]), fp6_add(b[0], b[1])), fp6_add(v0, v1)))
    finally:
        if ACTIVE_CTR is not None:
            ACTIVE_CTR._in_fp12 -= 1

def fp12_pow(a, e):
    res, base = fp12_one(), a
    while e > 0:
        if e & 1: res = fp12_mul(res, base)
        e >>= 1
        if e > 0: base = fp12_mul(base, base)
    return res

def g2_on_curve(Q):
    """Checks y^2 == x^3 + 3/(9+alpha), deriving B2 = 3/(9+alpha) via instrumented fp2 ops."""
    if Q is None: return True
    b2 = fp2_mul((3, 0), fp2_inv((9, 1)))
    x, y = Q
    return fp2_sq(y) == fp2_add(fp2_mul(fp2_sq(x), x), b2)

def g2_add(A, B):
    if A is None: return B
    if B is None: return A
    x1, y1 = A; x2, y2 = B
    if x1 == x2:
        if y1 != y2 or y1 == (0, 0): return None
        lam = fp2_mul(fp2_scale(fp2_sq(x1), 3), fp2_inv(fp2_scale(y1, 2)))
    else:
        lam = fp2_mul(fp2_sub(y2, y1), fp2_inv(fp2_sub(x2, x1)))
    x3 = fp2_sub(fp2_sub(fp2_sq(lam), x1), x2)
    y3 = fp2_sub(fp2_mul(lam, fp2_sub(x1, x3)), y1)
    return (x3, y3)

def g2_mul(Q, k):
    res, base = None, Q
    while k > 0:
        if k & 1: res = g2_add(res, base)
        k >>= 1
        if k > 0: base = g2_add(base, base)
    return res

def pairing_bn254(P_pt, Q_pt, stage_log=None):
    """Exact optimal Ate pairing with 100% instrumented constant derivation and arithmetic."""
    if P_pt is None or Q_pt is None:
        return fp12_one()
    def line_eval(T, Q):
        x1, y1 = T; x2, y2 = Q; xp, yp = P_pt
        if x1 == x2 and y1 == y2:
            lam = fp2_mul(fp2_scale(fp2_sq(x1), 3), fp2_inv(fp2_scale(y1, 2)))
        else:
            lam = fp2_mul(fp2_sub(y2, y1), fp2_inv(fp2_sub(x2, x1)))
        return (((yp, 0), (0, 0), (0, 0)), (fp2_neg(fp2_scale(lam, xp)), fp2_sub(fp2_mul(lam, x1), y1), (0, 0)))

    s0 = ACTIVE_CTR.snapshot() if (ACTIVE_CTR is not None and stage_log is not None) else None
    xi = (9, 1)
    cx1, cy1 = fp2_pow(xi, (P - 1) // 3), fp2_pow(xi, (P - 1) // 2)
    cx2, cy2 = fp2_pow(xi, (P * P - 1) // 3), fp2_pow(xi, (P * P - 1) // 2)
    f, T = fp12_one(), Q_pt
    for i in range(ATE_LOOP.bit_length() - 2, -1, -1):
        f = fp12_mul(fp12_mul(f, f), line_eval(T, T))
        T = g2_add(T, T)
        if (ATE_LOOP >> i) & 1:
            f = fp12_mul(f, line_eval(T, Q_pt))
            T = g2_add(T, Q_pt)
    Q1 = (fp2_mul(fp2_conj(Q_pt[0]), cx1), fp2_mul(fp2_conj(Q_pt[1]), cy1))
    Q2_neg = (fp2_mul(Q_pt[0], cx2), fp2_neg(fp2_mul(Q_pt[1], cy2)))
    f = fp12_mul(f, line_eval(T, Q1)); T = g2_add(T, Q1)
    f = fp12_mul(f, line_eval(T, Q2_neg))
    s1 = ACTIVE_CTR.snapshot() if s0 is not None else None

    # Easy final exponentiation: (p^6 - 1)(p^2 + 1), deriving ZETA6 and ZETA6^i via instrumented fp_mul
    d = fp6_sub(fp6_mul(f[0], f[0]), fp6_mul_v(fp6_mul(f[1], f[1])))
    t0 = fp2_sub(fp2_sq(d[0]), fp2_mul_xi(fp2_mul(d[1], d[2])))
    t1 = fp2_sub(fp2_mul_xi(fp2_sq(d[2])), fp2_mul(d[0], d[1]))
    t2 = fp2_sub(fp2_sq(d[1]), fp2_mul(d[0], d[2]))
    ni = fp2_inv(fp2_add(fp2_mul(d[0], t0), fp2_mul_xi(fp2_add(fp2_mul(d[2], t1), fp2_mul(d[1], t2)))))
    d_inv = (fp2_mul(t0, ni), fp2_mul(t1, ni), fp2_mul(t2, ni))
    f_inv = (fp6_mul(f[0], d_inv), fp6_mul(tuple(fp2_neg(x) for x in f[1]), d_inv))
    f_conj = (f[0], tuple(fp2_neg(x) for x in f[1]))
    f1 = fp12_mul(f_conj, f_inv)
    cs = [f1[0][0], f1[1][0], f1[0][1], f1[1][1], f1[0][2], f1[1][2]]
    xi_norm = fp_add(fp_mul(9, 9), fp_mul(1, 1))  # 82 = N_{F_p2/F_p}(9 + alpha)
    zeta6 = fp_pow(xi_norm, (P - 1) // 6)
    zpow = 1
    out = []
    for i in range(6):
        out.append(cs[i] if i == 0 else fp2_scale(cs[i], zpow))
        if i < 5:
            zpow = fp_mul(zpow, zeta6)
    f2 = fp12_mul(((out[0], out[2], out[4]), (out[1], out[3], out[5])), f1)
    s2 = ACTIVE_CTR.snapshot() if s0 is not None else None

    # Hard final exponentiation: exact binary square-and-multiply by E_HARD = (p^4 - p^2 + 1) // r
    res = fp12_pow(f2, E_HARD)
    if s0 is not None:
        s3 = ACTIVE_CTR.snapshot()
        stage_log["miller_and_frob"] = OpCounter.diff(s1, s0)
        stage_log["easy_final_exp"] = OpCounter.diff(s2, s1)
        stage_log["hard_final_exp_binary"] = OpCounter.diff(s3, s2)
    return res

def is_probable_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == q: return True
        if n % q == 0: return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1: break
        else:
            return False
    return True


# ---- Strict Pure-Python Base ARMv8-A Scalar CPU Emulator ----
class AArch64ScalarCPU:
    def __init__(self, asm_text):
        self.insns = []
        self.labels = {}
        self.used_mnemonics = set()
        self._parse(asm_text)
        self.mem = bytearray(1 << 20)
        self.regs = [0] * 32
        self.N = self.Z = self.C = self.V = 0
        self.ir = 0

    def _parse(self, asm_text):
        for raw in asm_text.splitlines():
            line = raw.split("//", 1)[0].strip()
            if not line: continue
            if line.startswith("."):
                if line.endswith(":"): self.labels[line[:-1]] = len(self.insns)
                continue
            if line.endswith(":"):
                self.labels[line[:-1]] = len(self.insns)
                continue
            parts = line.split(None, 1)
            op = parts[0].lower()
            if op not in ALLOWED_BASE_ARMV8A:
                raise ValueError(f"Non-base ARMv8-A mnemonic: {op!r} in {line!r}")
            self.used_mnemonics.add(op)
            args = self._split_args(parts[1].strip() if len(parts) > 1 else "")
            self.insns.append((op, args))

    @staticmethod
    def _split_args(s):
        if not s: return []
        res, cur, depth = [], [], 0
        for ch in s:
            if ch == "[": depth += 1; cur.append(ch)
            elif ch == "]": depth -= 1; cur.append(ch)
            elif ch == "," and depth == 0:
                res.append("".join(cur).strip()); cur = []
            else: cur.append(ch)
        if cur: res.append("".join(cur).strip())
        return res

    def _ridx(self, name, allow_sp=False):
        name = name.lower()
        if name == "xzr": return -1
        if name == "sp":
            if not allow_sp: raise ValueError("sp disallowed")
            return 31
        if name.startswith("x"):
            idx = int(name[1:])
            if idx == 18: raise ValueError("x18 platform register forbidden")
            return idx
        raise ValueError(f"Unknown reg: {name}")

    def rget(self, name, allow_sp=False):
        idx = self._ridx(name, allow_sp=allow_sp)
        return 0 if idx == -1 else self.regs[idx]

    def rset(self, name, val, allow_sp=False):
        idx = self._ridx(name, allow_sp=allow_sp)
        if idx >= 0: self.regs[idx] = val & MASK64

    @staticmethod
    def _imm(s):
        s = s.strip()
        return int(s[1:] if s.startswith("#") else s, 0)

    def _load64(self, addr): return struct.unpack_from("<Q", self.mem, addr)[0]
    def _store64(self, addr, val): struct.pack_into("<Q", self.mem, addr, val & MASK64)

    def write_u256(self, addr, val):
        for i in range(4): self._store64(addr + 8 * i, (val >> (64 * i)) & MASK64)

    def read_u256(self, addr):
        v = 0
        for i in range(4): v |= self._load64(addr + 8 * i) << (64 * i)
        return v

    def _parse_addr(self, args, idx):
        tok = args[idx].strip()
        pre = tok.endswith("!")
        if pre: tok = tok[:-1]
        inner = [x.strip() for x in tok[1:-1].split(",")]
        base_reg = inner[0]
        base_val = self.rget(base_reg, allow_sp=True)
        off = self._imm(inner[1]) if len(inner) > 1 else 0
        post = self._imm(args[idx + 1]) if idx + 1 < len(args) else None
        if pre:
            addr = (base_val + off) & MASK64
            self.rset(base_reg, addr, allow_sp=True)
            return addr
        elif post is not None:
            self.rset(base_reg, (base_val + post) & MASK64, allow_sp=True)
            return base_val
        return (base_val + off) & MASK64

    def _set_add_flags(self, a, b, cin):
        full = a + b + cin
        res = full & MASK64
        self.C = 1 if full > MASK64 else 0
        self.Z = 1 if res == 0 else 0
        self.N = 1 if (res >> 63) & 1 else 0
        sa, sb, sr = (a >> 63) & 1, (b >> 63) & 1, self.N
        self.V = 1 if (sa == sb and sr != sa) else 0
        return res

    def _set_sub_flags(self, a, b, cin):
        return self._set_add_flags(a, (~b) & MASK64, cin)

    def _cond(self, c):
        c = c.lower()
        if c == "eq": return self.Z == 1
        if c == "ne": return self.Z == 0
        if c in ("hs", "cs"): return self.C == 1
        if c in ("lo", "cc"): return self.C == 0
        if c == "lt": return self.N != self.V
        if c == "ge": return self.N == self.V
        if c == "gt": return self.Z == 0 and self.N == self.V
        if c == "le": return self.Z == 1 or self.N != self.V
        raise ValueError(f"Unknown cond: {c}")

    def _op2(self, args, idx):
        tok = args[idx]
        if tok.startswith("#"): return self._imm(tok)
        val = self.rget(tok)
        if idx + 1 < len(args):
            sh = args[idx + 1].lower().split()
            if sh[0] == "lsl": val = (val << self._imm(sh[1])) & MASK64
            elif sh[0] == "lsr": val = val >> self._imm(sh[1])
            else: raise ValueError(f"Unknown shift: {args[idx+1]}")
        return val

    def call(self, func_name, max_steps=1500000):
        SENTINEL = 0xdeadbeef00000000
        self.regs[30] = SENTINEL
        pc = self.labels[func_name]
        start_ir = self.ir
        while pc != SENTINEL:
            if self.ir - start_ir > max_steps:
                raise RuntimeError(f"Exceeded max_steps in {func_name}")
            op, args = self.insns[pc]
            self.ir += 1
            next_pc = pc + 1
            if op == "add": self.rset(args[0], self.rget(args[1], True) + self._op2(args, 2), True)
            elif op == "adds": self.rset(args[0], self._set_add_flags(self.rget(args[1], True), self._op2(args, 2), 0))
            elif op == "adc": self.rset(args[0], self.rget(args[1]) + self.rget(args[2]) + self.C)
            elif op == "adcs": self.rset(args[0], self._set_add_flags(self.rget(args[1]), self.rget(args[2]), self.C))
            elif op == "sub": self.rset(args[0], self.rget(args[1], True) - self._op2(args, 2), True)
            elif op == "subs": self.rset(args[0], self._set_sub_flags(self.rget(args[1], True), self._op2(args, 2), 1))
            elif op == "sbc": self.rset(args[0], self.rget(args[1]) + ((~self.rget(args[2])) & MASK64) + self.C)
            elif op == "sbcs": self.rset(args[0], self._set_sub_flags(self.rget(args[1]), self.rget(args[2]), self.C))
            elif op == "mul": self.rset(args[0], self.rget(args[1]) * self.rget(args[2]))
            elif op == "umulh": self.rset(args[0], (self.rget(args[1]) * self.rget(args[2])) >> 64)
            elif op == "madd": self.rset(args[0], self.rget(args[1]) * self.rget(args[2]) + self.rget(args[3]))
            elif op == "and": self.rset(args[0], self.rget(args[1]) & self._op2(args, 2))
            elif op == "orr": self.rset(args[0], self.rget(args[1]) | self._op2(args, 2))
            elif op == "eor": self.rset(args[0], self.rget(args[1]) ^ self._op2(args, 2))
            elif op == "lsl": self.rset(args[0], self.rget(args[1]) << self._imm(args[2]))
            elif op == "lsr": self.rset(args[0], self.rget(args[1]) >> self._imm(args[2]))
            elif op == "extr":
                rn, rm, lsb = self.rget(args[1]), self.rget(args[2]), self._imm(args[3])
                self.rset(args[0], (((rn << 64) | rm) >> lsb) & MASK64)
            elif op == "ubfx":
                rn, lsb, w = self.rget(args[1]), self._imm(args[2]), self._imm(args[3])
                self.rset(args[0], (rn >> lsb) & ((1 << w) - 1))
            elif op == "mov":
                if args[1].startswith("#"): self.rset(args[0], self._imm(args[1]) & MASK64)
                else: self.rset(args[0], self.rget(args[1], True), True)
            elif op == "cmp": self._set_sub_flags(self.rget(args[0], True), self._op2(args, 1), 1)
            elif op == "csel": self.rset(args[0], self.rget(args[1]) if self._cond(args[3]) else self.rget(args[2]))
            elif op == "cset": self.rset(args[0], 1 if self._cond(args[1]) else 0)
            elif op == "b": next_pc = self.labels[args[0]]
            elif op.startswith("b."):
                if self._cond(op[2:]): next_pc = self.labels[args[0]]
            elif op == "cbz":
                if self.rget(args[0]) == 0: next_pc = self.labels[args[1]]
            elif op == "cbnz":
                if self.rget(args[0]) != 0: next_pc = self.labels[args[1]]
            elif op == "tbz":
                if ((self.rget(args[0]) >> self._imm(args[1])) & 1) == 0: next_pc = self.labels[args[2]]
            elif op == "tbnz":
                if ((self.rget(args[0]) >> self._imm(args[1])) & 1) != 0: next_pc = self.labels[args[2]]
            elif op == "bl": self.regs[30] = pc + 1; next_pc = self.labels[args[0]]
            elif op == "ret": next_pc = self.regs[30]
            elif op == "ldr": self.rset(args[0], self._load64(self._parse_addr(args, 1)))
            elif op == "str": self._store64(self._parse_addr(args, 1), self.rget(args[0]))
            elif op == "ldp":
                addr = self._parse_addr(args, 2)
                self.rset(args[0], self._load64(addr)); self.rset(args[1], self._load64(addr + 8))
            elif op == "stp":
                addr = self._parse_addr(args, 2)
                self._store64(addr, self.rget(args[0])); self._store64(addr + 8, self.rget(args[1]))
            else:
                raise RuntimeError(f"Unhandled op: {op}")
            pc = next_pc
        return self.ir - start_ir


def verify_bn254_invariants_and_pi_ops(seed):
    global ACTIVE_CTR
    assert P == 36 * U_PARAM**4 + 36 * U_PARAM**3 + 24 * U_PARAM**2 + 6 * U_PARAM + 1
    assert R == 36 * U_PARAM**4 + 36 * U_PARAM**3 + 18 * U_PARAM**2 + 6 * U_PARAM + 1
    assert ATE_LOOP == 6 * U_PARAM + 2
    assert P < (1 << 254) and R < (1 << 254)
    assert is_probable_prime(P) and is_probable_prime(R)
    assert (P0[1] * P0[1] - (P0[0] ** 3 + 3)) % P == 0
    assert g2_on_curve(Q0) and g2_mul(Q0, R) is None
    g_tw = poly_to_tower(G_POLY)
    assert tower_to_poly(g_tw) == G_POLY
    assert fp12_pow(g_tw, R) == fp12_one()
    assert tower_to_poly(pairing_bn254(P0, Q0)) == G_POLY

    # 100% instrumented PI reduction & full verification on random x in [1, R-1]
    x_pi = random.Random(seed ^ 0x5049).randrange(1, R)
    ACTIVE_CTR = OpCounter()
    try:
        # Stage PI-1: Q = [x]Q_0 (measured random x AND exact worst-case 254-bit all-ones scalar)
        c0 = ACTIVE_CTR.snapshot()
        Qx = g2_mul(Q0, x_pi)
        c1 = ACTIVE_CTR.snapshot()
        ops_g2_mul_sample = OpCounter.diff(c1, c0)

        c1b = ACTIVE_CTR.snapshot()
        _Q_wc = g2_mul(Q0, (1 << 254) - 1)
        c1c = ACTIVE_CTR.snapshot()
        ops_g2_mul_worst = OpCounter.diff(c1c, c1b)
        for k in ops_g2_mul_worst:
            assert ops_g2_mul_sample[k] <= ops_g2_mul_worst[k]

        # Stage PI-2: on-curve check (including B2 = 3/(9+alpha) derivation) + [r]Q == O
        c2 = ACTIVE_CTR.snapshot()
        assert g2_on_curve(Qx) and g2_mul(Qx, R) is None
        c3 = ACTIVE_CTR.snapshot()
        ops_subgroup_check = OpCounter.diff(c3, c2)

        # Stage PI-3: full optimal Ate pairing e(P0, Q) == g^x (including cx1/cy1/cx2/cy2, ZETA6, ZETA6^i)
        pairing_stages = {}
        e_val = pairing_bn254(P0, Qx, stage_log=pairing_stages)
        c4 = ACTIVE_CTR.snapshot()
        ops_pairing_total = OpCounter.diff(c4, c3)
        assert pairing_bn254(P0, None) == fp12_one()
    finally:
        ACTIVE_CTR = None

    assert e_val == fp12_pow(g_tw, x_pi)
    assert pairing_stages["hard_final_exp_binary"]["fp12_mul"] == (E_HARD.bit_length() - 1) + bin(E_HARD).count("1")

    pi_ops = {
        "g2_mul_xQ0_sample": ops_g2_mul_sample,
        "g2_mul_xQ0_worst_254b": ops_g2_mul_worst,
        "g2_on_curve_and_rQ_eq_O": ops_subgroup_check,
        "pairing_miller_and_frob": pairing_stages["miller_and_frob"],
        "pairing_easy_final_exp": pairing_stages["easy_final_exp"],
        "pairing_hard_final_exp_binary": pairing_stages["hard_final_exp_binary"],
        "pairing_total": ops_pairing_total,
    }
    res = {
        "p_bits": P.bit_length(),
        "r_bits": R.bit_length(),
        "log2_r": round(math.log2(R), 6),
        "p_minus_2_fermat_muls": (P - 2).bit_length() - 1 + bin(P - 2).count("1"),
        "e_hard_bits": E_HARD.bit_length(),
        "e_hard_hw": bin(E_HARD).count("1"),
        "g_order_r_and_ate_pairing_verified": True,
        "pairing_inversion_reduction_check": {
            "g2_on_curve_and_order_r": True,
            "bilinearity_e_P0_xQ0_eq_gx": True,
            "identity_infinity_ok": True,
            "zero_uninstrumented_derived_constants": True,
            "instrumented_ops": pi_ops,
        },
    }
    return res, g_tw, pi_ops


def verify_asm_and_emulate(seed, g_tw):
    asm_text, asm_len, asm_sha256, src_mode = load_asm_source()
    cpu = AArch64ScalarCPU(asm_text)
    rng = random.Random(seed)
    salt = [rng.getrandbits(64) for _ in range(4)]

    def tower_to_flat_mont(T):
        (g0, g1, g2), (h0, h1, h2) = T
        flat = [g0[0], g0[1], g1[0], g1[1], g2[0], g2[1], h0[0], h0[1], h1[0], h1[1], h2[0], h2[1]]
        return [(x * R_MONT) % P for x in flat]

    def flat_mont_to_tower(fm):
        st = [(x * R_MONT_INV) % P for x in fm]
        return (((st[0], st[1]), (st[2], st[3]), (st[4], st[5])), ((st[6], st[7]), (st[8], st[9]), (st[10], st[11])))

    def encode_fp6_kara_mont(B):
        b0, b1, b2 = B
        out = []
        for s0, s1 in (b0, b1, b2, fp2_add(b0, b1), fp2_add(b0, b2), fp2_add(b1, b2)):
            m0 = (s0 * R_MONT) % P; m1 = (s1 * R_MONT) % P
            out.extend([m0, m1, (m0 + m1) % P])
        return out

    def encode_M_entry(M):
        return encode_fp6_kara_mont(M[0]) + encode_fp6_kara_mont(M[1]) + encode_fp6_kara_mont(fp6_add(M[0], M[1]))

    CTX, STATE, MTAB, CDTAB, SP0 = 0x001000, 0x002000, 0x010000, 0x040000, 0x0F0000
    cpu.write_u256(CTX + 0, P)
    cpu._store64(CTX + 32, P_INV)
    cpu._store64(CTX + 40, MU64)
    p128 = 128 * P
    for i in range(5): cpu._store64(CTX + 48 + 8 * i, (p128 >> (64 * i)) & MASK64)
    cpu.write_u256(CTX + 96, R)
    for i in range(4): cpu._store64(CTX + 128 + 8 * i, salt[i])
    cpu._store64(CTX + 160, MIX_C1)
    cpu._store64(CTX + 168, MIX_C2)
    cpu._store64(CTX + 176, MTAB)
    cpu._store64(CTX + 184, CDTAB)

    def setup_pinned():
        cpu.regs = [0] * 32; cpu.regs[31] = SP0
        for i in range(4): cpu.regs[19 + i] = (P >> (64 * i)) & MASK64
        cpu.regs[23] = P_INV; cpu.regs[24] = CTX; cpu.regs[25] = STATE

    # 1. fp_add_mod, fp_mul_unred & fp_mont_red_8
    for a, b in [(0, 0), (P - 1, P - 1), (1, P - 1), (P - 1, 0)] + [(rng.randrange(P), rng.randrange(P)) for _ in range(8)]:
        setup_pinned()
        for i in range(4):
            cpu.regs[i] = (a >> (64 * i)) & MASK64
            cpu.regs[4 + i] = (b >> (64 * i)) & MASK64
        ir_add = cpu.call("fp_add_mod")
        assert sum(cpu.regs[i] << (64 * i) for i in range(4)) == (a + b) % P

        setup_pinned()
        for i in range(4):
            cpu.regs[i] = (a >> (64 * i)) & MASK64
            cpu.regs[4 + i] = (b >> (64 * i)) & MASK64
        ir_mul = cpu.call("fp_mul_unred")
        assert sum(cpu.regs[8 + i] << (64 * i) for i in range(8)) == a * b
        ir_red8 = cpu.call("fp_mont_red_8")
        assert sum(cpu.regs[i] << (64 * i) for i in range(4)) == (a * b * R_MONT_INV) % P

    # 2. fp_mont_red_signed9 across [-600*p^2, +600*p^2]
    for mult in (-600, -120, -1, 0, 1, 120, 600):
        setup_pinned()
        val = mult * (P - 1) * (P - 1) + rng.randrange(P)
        twos = val & ((1 << 576) - 1)
        for i in range(9): cpu.regs[8 + i] = (twos >> (64 * i)) & MASK64
        ir_red9 = cpu.call("fp_mont_red_signed9")
        assert sum(cpu.regs[i] << (64 * i) for i in range(4)) == (val * R_MONT_INV) % P

    # 3. fp12_mul_kara_pre (6 random G_T pairs)
    for _ in range(6):
        R_tw = fp12_pow(g_tw, rng.randrange(1, R))
        M_tw = fp12_pow(g_tw, rng.randrange(1, R))
        setup_pinned()
        for i, v in enumerate(tower_to_flat_mont(R_tw)): cpu.write_u256(STATE + 32 * i, v)
        for i, v in enumerate(encode_M_entry(M_tw)): cpu.write_u256(MTAB + 32 * i, v)
        cpu.regs[0] = MTAB
        ir_mul12 = cpu.call("fp12_mul_kara_pre")
        got = flat_mont_to_tower([cpu.read_u256(STATE + 32 * i) for i in range(12)])
        assert got == fp12_mul(R_tw, M_tw)

    # 4. Populate 64 pure-additive Teske offsets M_j = g^{c_j} z^{d_j} (M_j != 1)
    x_sec = rng.randrange(1, R)
    z_tw = fp12_pow(g_tw, x_sec)
    cj, dj, M_tab = [], [], []
    for j in range(64):
        while True:
            c = rng.randrange(R); d = rng.randrange(R)
            m = fp12_mul(fp12_pow(g_tw, c), fp12_pow(z_tw, d))
            if m != fp12_one():
                cj.append(c); dj.append(d); M_tab.append(m)
                break
        base_m = MTAB + j * 1728
        for i, v in enumerate(encode_M_entry(M_tab[j])): cpu.write_u256(base_m + 32 * i, v)
        base_cd = CDTAB + j * 64
        cpu.write_u256(base_cd, cj[j])
        cpu.write_u256(base_cd + 32, dj[j])

    a0 = rng.randrange(R); b0 = rng.randrange(R)
    R_init = fp12_mul(fp12_pow(g_tw, a0), fp12_pow(z_tw, b0))

    def run_trail(R_st, a_st, b_st, n_steps, start_ctr=0):
        for i, v in enumerate(tower_to_flat_mont(R_st)): cpu.write_u256(STATE + 32 * i, v)
        cpu.write_u256(STATE + 384, a_st)
        cpu.write_u256(STATE + 416, b_st)
        cpu._store64(STATE + 448, start_ctr & MASK64)
        cpu._store64(STATE + 456, (start_ctr >> 64) & MASK64)
        lim = start_ctr + n_steps
        cpu.regs = [0] * 32; cpu.regs[31] = SP0
        cpu.regs[0] = STATE; cpu.regs[1] = CTX
        cpu.regs[2] = lim & MASK64; cpu.regs[3] = (lim >> 64) & MASK64
        ir_tot = cpu.call("gt_add_trail_run", max_steps=1500000)
        assert cpu.regs[0] == 0 and cpu.regs[31] == SP0
        tl = cpu._load64(STATE + 448) | (cpu._load64(STATE + 456) << 64)
        assert tl == lim
        fm = [cpu.read_u256(STATE + 32 * i) for i in range(12)]
        return flat_mont_to_tower(fm), cpu.read_u256(STATE + 384), cpu.read_u256(STATE + 416), ir_tot

    run_trail(R_init, a0, b0, 2, start_ctr=(1 << 64) - 1)
    _, _, _, ir_0 = run_trail(R_init, a0, b0, 0)
    _, _, _, ir_1 = run_trail(R_init, a0, b0, 1)
    ir_step = ir_1 - ir_0
    R_20, a_20, b_20, ir_20 = run_trail(R_init, a0, b0, 20)
    assert ir_20 == ir_0 + 20 * ir_step
    assert fp12_mul(fp12_pow(g_tw, a_20), fp12_pow(z_tw, b_20)) == R_20

    ref_R, ref_a, ref_b = R_init, a0, b0
    for _ in range(20):
        c00_m = (ref_R[0][0][0] * R_MONT) % P
        _, h1 = mix_128_u256(c00_m, salt)
        j = (h1 >> 24) & 63
        ref_R = fp12_mul(ref_R, M_tab[j])
        ref_a = (ref_a + cj[j]) % R
        ref_b = (ref_b + dj[j]) % R
    assert ref_R == R_20 and ref_a == a_20 and ref_b == b_20

    c00_init_m = (R_init[0][0][0] * R_MONT) % P
    for i in range(4): cpu._store64(CTX + 128 + 8 * i, (c00_init_m >> (64 * i)) & MASK64)
    for i, v in enumerate(tower_to_flat_mont(R_init)): cpu.write_u256(STATE + 32 * i, v)
    cpu._store64(STATE + 448, 0); cpu._store64(STATE + 456, 0)
    cpu.regs = [0] * 32; cpu.regs[31] = SP0
    cpu.regs[0] = STATE; cpu.regs[1] = CTX; cpu.regs[2] = 10; cpu.regs[3] = 0
    ir_dp_hit = cpu.call("gt_add_trail_run")
    assert cpu.regs[0] == 1
    for i in range(4): cpu._store64(CTX + 128 + 8 * i, salt[i])

    # 2,048-step real 254-bit BN254 G_T walk diagnostics
    N_PROD = 2048
    counts = [0] * 64; dp4_hits = 0; lag1_same = 0; prev_j = -1
    cur_R, cur_a, cur_b = R_init, a0, b0
    for _ in range(N_PROD):
        c00_m = (cur_R[0][0][0] * R_MONT) % P
        h0, h1 = mix_128_u256(c00_m, salt)
        if (h0 & 0xF) == 0: dp4_hits += 1
        j = (h1 >> 24) & 63
        counts[j] += 1
        if j == prev_j: lag1_same += 1
        prev_j = j
        cur_R = fp12_mul(cur_R, M_tab[j])
        cur_a = (cur_a + cj[j]) % R
        cur_b = (cur_b + dj[j]) % R
    assert fp12_mul(fp12_pow(g_tw, cur_a), fp12_pow(z_tw, cur_b)) == cur_R
    exp_cnt = N_PROD / 64.0
    chi2 = sum((c - exp_cnt) ** 2 / exp_cnt for c in counts)
    distinct_b = sum(1 for c in counts if c > 0)
    assert distinct_b >= 55 and chi2 < 140.0
    assert 70 <= dp4_hits <= 200 and (lag1_same / (N_PROD - 1)) < 0.06

    return {
        "asm_file": "kernels_add.s",
        "asm_source": src_mode,
        "asm_bytes": asm_len,
        "asm_sha256": asm_sha256,
        "static_insns": len(cpu.insns),
        "base_armv8a_only": True,
        "simd_lse_ls64_x18_used": False,
        "ir_fp_add_mod": ir_add,
        "ir_fp_mul_unred": ir_mul,
        "ir_fp_mont_red_8": ir_red8,
        "ir_fp_mont_red_signed9": ir_red9,
        "ir_fp12_mul_kara_pre": ir_mul12,
        "ir_trail_prolog_epilog": ir_0,
        "ir_step_add_exact": ir_step,
        "constant_time_20steps_verified": True,
        "ir_dp_hit_exit": ir_dp_hit,
        "ir_20step_trail_total": ir_20,
        "counter_128bit_carry_verified": True,
        "prod_2048step_bn254_walk": {
            "steps": N_PROD,
            "ga_zb_eq_R_verified": True,
            "distinct_buckets_of_64": distinct_b,
            "bucket_chi2_df63": round(chi2, 2),
            "dp4_hits_of_2048": dp4_hits,
            "dp4_expected": N_PROD // 16,
            "lag1_bucket_match_rate": round(lag1_same / (N_PROD - 1), 5),
        },
    }


def run_toy_teske_validation(seed, trials_per_group):
    S = 64
    c_teske = 1.0 / math.sqrt(1.0 - 1.0 / S)
    out = {"single_walk_scaling": [], "multi_trail_dp_recovery": None}

    for r_t, p_t, g_t in TOY_SUBGROUPS:
        assert p_t.bit_length() == 254 and is_probable_prime(p_t) and is_probable_prime(r_t)
        assert (p_t - 1) % r_t == 0 and g_t != 1 and pow(g_t, r_t, p_t) == 1
        r_mont_t = pow(2, 256, p_t)
        ideal = math.sqrt(math.pi * r_t / 2.0)
        T_cap = int(math.ceil(5.0 * math.sqrt(r_t)))
        rng = random.Random(seed ^ r_t)
        steps_list = []; recovered = degen = fails = 0

        for _ in range(trials_per_group):
            x = rng.randrange(1, r_t)
            z_t = pow(g_t, x, p_t)
            cj, dj, M_t = [], [], []
            for _j in range(S):
                while True:
                    c = rng.randrange(r_t); d = rng.randrange(r_t)
                    m = (pow(g_t, c, p_t) * pow(z_t, d, p_t)) % p_t
                    if m != 1:
                        cj.append(c); dj.append(d); M_t.append(m)
                        break
            salt = [rng.getrandbits(64) for _ in range(4)]
            seen = {}
            a = rng.randrange(r_t); b = rng.randrange(r_t)
            val = (pow(g_t, a, p_t) * pow(z_t, b, p_t)) % p_t
            solved = False
            for st in range(1, T_cap + 1):
                if val in seen:
                    a0, b0 = seen[val]
                    db = (b - b0) % r_t
                    if db == 0: degen += 1
                    else:
                        assert (((a0 - a) * pow(db, r_t - 2, r_t)) % r_t) == x
                        recovered += 1
                    steps_list.append(st); solved = True; break
                seen[val] = (a, b)
                val_m = (val * r_mont_t) % p_t
                _, h1 = mix_128_u256(val_m, salt)
                j = (h1 >> 24) & 63
                val = (val * M_t[j]) % p_t
                a = (a + cj[j]) % r_t
                b = (b + dj[j]) % r_t
            if not solved: fails += 1

        mean_s = sum(steps_list) / len(steps_list)
        ratio = mean_s / ideal
        se = math.sqrt(sum((s - mean_s) ** 2 for s in steps_list) / (len(steps_list) ** 2)) / ideal
        assert degen <= 3 and recovered >= int(0.95 * trials_per_group)
        out["single_walk_scaling"].append({
            "r_t": r_t, "p_t_bits": p_t.bit_length(), "trials": trials_per_group,
            "recovered": recovered, "degen": degen, "fails": fails,
            "mean_steps": round(mean_s, 2), "ideal_sqrt_pi_r_over_2": round(ideal, 2),
            "empirical_ratio": round(ratio, 4), "stderr_ratio": round(se, 4),
            "teske_s64_ratio": round(c_teske, 6),
        })

    r_t, p_t, g_t = TOY_SUBGROUPS[1]
    r_mont_t = pow(2, 256, p_t)
    d_dp = 2; dp_mask = (1 << d_dp) - 1; L_cap = 20 * (1 << d_dp)
    T_cap = int(math.ceil(5.0 * math.sqrt(r_t))) + L_cap
    rng = random.Random(seed ^ 0x4450)
    steps_list = []; states_list = []; trails_list = []; recovered = degen = fails = restarts = 0

    for _ in range(trials_per_group):
        x = rng.randrange(1, r_t)
        z_t = pow(g_t, x, p_t)
        cj, dj, M_t = [], [], []
        for _j in range(S):
            while True:
                c = rng.randrange(r_t); d = rng.randrange(r_t)
                m = (pow(g_t, c, p_t) * pow(z_t, d, p_t)) % p_t
                if m != 1:
                    cj.append(c); dj.append(d); M_t.append(m)
                    break
        salt = [rng.getrandbits(64) for _ in range(4)]
        dp_table = {}; total_steps = 0; trails_started = 0; solved = False
        while total_steps < T_cap and not solved:
            a = rng.randrange(r_t); b = rng.randrange(r_t)
            val = (pow(g_t, a, p_t) * pow(z_t, b, p_t)) % p_t
            trails_started += 1; tlen = 0
            while tlen < L_cap and total_steps < T_cap:
                val_m = (val * r_mont_t) % p_t
                h0, h1 = mix_128_u256(val_m, salt)
                if (h0 & dp_mask) == 0:
                    if val in dp_table:
                        a0, b0 = dp_table[val]
                        db = (b - b0) % r_t
                        if db == 0: degen += 1
                        else:
                            assert (((a0 - a) * pow(db, r_t - 2, r_t)) % r_t) == x
                            recovered += 1
                        steps_list.append(total_steps)
                        states_list.append(total_steps + trails_started)
                        trails_list.append(trails_started)
                        solved = True; break
                    else:
                        dp_table[val] = (a, b); break
                total_steps += 1; tlen += 1
                j = (h1 >> 24) & 63
                val = (val * M_t[j]) % p_t
                a = (a + cj[j]) % r_t
                b = (b + dj[j]) % r_t
            if not solved and tlen >= L_cap: restarts += 1
        if not solved: fails += 1

    assert degen <= 3 and recovered >= int(0.95 * trials_per_group)
    ideal = math.sqrt(math.pi * r_t / 2.0)
    out["multi_trail_dp_recovery"] = {
        "r_t": r_t, "p_t_bits": p_t.bit_length(), "d_dp": d_dp, "L_cap": L_cap,
        "T_cap": T_cap, "trials": trials_per_group,
        "recovered": recovered, "degen": degen, "fails": fails, "restarts": restarts,
        "mean_walk_steps": round(sum(steps_list) / len(steps_list), 2),
        "mean_trails_started": round(sum(trails_list) / len(trails_list), 2),
        "mean_states_visited": round(sum(states_list) / len(states_list), 2),
        "teske_plus_dp_overshoot": round(ideal * c_teske + (1 << d_dp), 2),
    }
    return out


def compute_ledger(asm_res, pi_ops):
    C_REF = 20000.0
    S = 64; d_dp = 88; L_cap = 20 * (1 << d_dp)
    c_teske = 1.0 / math.sqrt(1.0 - 1.0 / S)
    ir_step = asm_res["ir_step_add_exact"]
    ir_prolog = asm_res["ir_trail_prolog_epilog"]

    E_steps = c_teske * math.sqrt(math.pi * R / 2.0) + (1 << d_dp)
    T_cap = int(math.ceil(5.0 * math.sqrt(R))) + L_cap
    assert L_cap < (1 << 128) and T_cap < (1 << 192)
    step_units = ir_step / C_REF

    # ONLY THREE primitive instruction prices, all strictly anchored to live-emulated base ARMv8-A kernels:
    #   fp_mul     : live-emulated fp_mul_unred (64) + fp_mont_red_8 (87) = 151 Ir -> charged 200 Ir (+49 Ir call/mem/loop)
    #   fp_add_sub : live-emulated fp_add_mod (13) -> charged 50 Ir (+37 Ir call/mem/loop)
    #   fp12_mul   : live-emulated fp12_mul_kara_pre (9,687) + 42*50 on-the-fly pre-exp = 11,787 -> charged 12,000 Ir
    IR_FP_MUL = 200
    IR_FP_ADD_SUB = 50
    MUL_AUX_IR = 12000
    assert asm_res["ir_fp_mul_unred"] + asm_res["ir_fp_mont_red_8"] <= IR_FP_MUL
    assert asm_res["ir_fp_add_mod"] <= IR_FP_ADD_SUB
    assert asm_res["ir_fp12_mul_kara_pre"] + 42 * IR_FP_ADD_SUB <= MUL_AUX_IR

    def price_ops(d):
        return (
            d["fp_mul"] * IR_FP_MUL
            + d["fp_add_sub"] * IR_FP_ADD_SUB
            + d["fp12_mul"] * MUL_AUX_IR
        )

    ir_pi_g2_mul_worst = price_ops(pi_ops["g2_mul_xQ0_worst_254b"])
    ir_pi_subgroup = price_ops(pi_ops["g2_on_curve_and_rQ_eq_O"])
    ir_pi_miller = price_ops(pi_ops["pairing_miller_and_frob"])
    ir_pi_easy = price_ops(pi_ops["pairing_easy_final_exp"])
    ir_pi_hard = price_ops(pi_ops["pairing_hard_final_exp_binary"])
    ir_pi_pairing = ir_pi_miller + ir_pi_easy + ir_pi_hard
    assert ir_pi_pairing == price_ops(pi_ops["pairing_total"])
    # Explicit loop/control overhead (2,500,000 Ir, > 2000 Ir per inversion/loop) + JSON (10,000 Ir)
    ir_pi_ctrl_and_json = 2500000 + 10000
    ir_pi_extra_total = ir_pi_g2_mul_worst + ir_pi_subgroup + ir_pi_pairing + ir_pi_ctrl_and_json

    w_decode_and_validate = (20000 + 10000 + (254 + 128) * MUL_AUX_IR) / C_REF
    w_prng_setup = 100000.0 / C_REF
    w_table_64_base = (64 * (254 + 192) * MUL_AUX_IR) / C_REF
    w_table_preexp = (67 * 15000.0) / C_REF
    w_dp_table_zero = ((1 << 49) * 2.0) / C_REF
    w_precomp = w_decode_and_validate + w_prng_setup + w_table_64_base + w_table_preexp + w_dp_table_zero

    w_walk = E_steps * step_units
    N_trails_bound = 1 << 43
    w_trail_init_each = ((254 + 192) * MUL_AUX_IR + 2000.0 + ir_prolog) / C_REF
    w_trail_inits = N_trails_bound * w_trail_init_each
    N_restarts_bound = 1 << 15
    w_restarts = N_restarts_bound * L_cap * step_units
    w_dp_io = N_trails_bound * (12000.0 / C_REF)

    w_solve_verify_gt = (100000.0 + (254 + 127) * MUL_AUX_IR + 5000.0) / C_REF
    w_pi_extra = ir_pi_extra_total / C_REF
    w_final = w_solve_verify_gt + w_pi_extra

    E_run = w_precomp + w_walk + w_trail_inits + w_restarts + w_dp_io + w_final

    lo_run = Fraction(98, 100)
    target_succ = Fraction(39, 100)
    K_gate = (target_succ.numerator * (1 << 64) * lo_run.denominator + target_succ.denominator * lo_run.numerator - 1) // (
        target_succ.denominator * lo_run.numerator
    )
    assert Fraction(K_gate, 1 << 64) * lo_run >= target_succ
    assert Fraction(K_gate - 1, 1 << 64) * lo_run < target_succ
    p_gate = K_gate / (1 << 64)

    E_W = 1.0 + p_gate * E_run
    log2_E_W = math.log2(E_W)
    assert log2_E_W < CLAIMED_SCORE

    sensitivity = {}
    for label, c_val in (("teske_s64", c_teske), ("c_1.05", 1.05), ("c_1.20", 1.20), ("c_1.25", 1.25)):
        ew_c = 1.0 + p_gate * (
            w_precomp + (c_val * math.sqrt(math.pi * R / 2.0) + (1 << d_dp)) * step_units
            + w_trail_inits + w_restarts + w_dp_io + w_final
        )
        l2_c = math.log2(ew_c)
        assert l2_c < CLAIMED_SCORE
        sensitivity[label] = {"c": round(c_val, 6), "E_W_log2": round(l2_c, 6), "headroom_bits": round(CLAIMED_SCORE - l2_c, 6)}

    p_rayleigh_trunc = math.exp(-((5.0 / c_teske) ** 2) / 2.0)
    p_rayleigh_c120 = math.exp(-((5.0 / 1.20) ** 2) / 2.0)
    p_lcap_coll_trunc = 42.0 * math.exp(-20.0)
    p_self_cycle_before_dp = N_trails_bound * ((1 << d_dp) ** 2) / float(R)
    p_degen = 1.0 / R
    p_fail_total = p_rayleigh_trunc + p_lcap_coll_trunc + p_self_cycle_before_dp + p_degen
    assert p_fail_total < float(1 - lo_run)

    peak_bytes = (1 << 43) * 512 + 67 * 1728 + 64 * 64 + 65536
    return {
        "track": TRACK,
        "C_ref": int(C_REF),
        "S_offsets": S,
        "d_dp": d_dp,
        "c_teske_s64": round(c_teske, 6),
        "ir_step_exact": ir_step,
        "step_units": round(step_units, 6),
        "L_cap_log2": round(math.log2(L_cap), 6),
        "T_cap_log2": round(math.log2(T_cap), 6),
        "L_cap_fits_u128": L_cap < (1 << 128),
        "T_cap_fits_u192": T_cap < (1 << 192),
        "pi_postproc_ir_breakdown": {
            "ir_prices": {"fp_mul": IR_FP_MUL, "fp_add_sub": IR_FP_ADD_SUB, "fp12_mul": MUL_AUX_IR},
            "g2_mul_xQ0_worst_254b_ir": ir_pi_g2_mul_worst,
            "g2_on_curve_and_rQ_eq_O_ir": ir_pi_subgroup,
            "pairing_miller_and_frob_ir": ir_pi_miller,
            "pairing_easy_final_exp_ir": ir_pi_easy,
            "pairing_hard_final_exp_binary_ir": ir_pi_hard,
            "pairing_total_ir": ir_pi_pairing,
            "control_and_json_ir": ir_pi_ctrl_and_json,
            "pi_extra_total_ir": ir_pi_extra_total,
            "pi_extra_units": round(w_pi_extra, 4),
            "final_total_units": round(w_final, 4),
        },
        "stages_log2": {
            "precomp_and_dp_zero_init": round(math.log2(w_precomp), 4),
            "main_walk": round(math.log2(w_walk), 4),
            "trail_inits": round(math.log2(w_trail_inits), 4),
            "lcap_restarts": round(math.log2(w_restarts), 4),
            "dp_io_and_host_ctr": round(math.log2(w_dp_io), 4),
            "final_solve_and_verify": round(math.log2(w_final), 4),
            "E_run": round(math.log2(E_run), 6),
        },
        "fix_u_gate": {
            "lo_run": "98/100",
            "K_gate": K_gate,
            "p_gate": round(p_gate, 12),
            "exact_rational_ge_39_100": True,
            "rayleigh_trunc_prob_teske": f"{p_rayleigh_trunc:.3e}",
            "rayleigh_trunc_prob_c120": f"{p_rayleigh_c120:.3e}",
            "self_cycle_before_dp_upper": f"{p_self_cycle_before_dp:.3e}",
            "total_fail_prob_upper": f"{p_fail_total:.3e}",
        },
        "E_W_log2": round(log2_E_W, 6),
        "claimed_time_log2": CLAIMED_SCORE,
        "claimed_rational": f"{CLAIMED_NUM}/{CLAIMED_DEN}",
        "headroom_bits": round(CLAIMED_SCORE - log2_E_W, 6),
        "slowdown_sensitivity": sensitivity,
        "peak_memory_bytes": peak_bytes,
        "memory_log2_bytes": round(math.log2(peak_bytes), 6),
        "preprocessing_log2": round(math.log2(w_precomp), 6),
        "nonuniform_advice_log2_bytes": 0,
    }


def main():
    t0 = time.monotonic()
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    seed = int(inp.get("seed", 20261215))
    trials = int(inp.get("trials", 200))

    inv_res, g_tw, pi_ops = verify_bn254_invariants_and_pi_ops(seed)
    asm_res = verify_asm_and_emulate(seed, g_tw)
    toy_res = run_toy_teske_validation(seed, trials)
    ledger = compute_ledger(asm_res, pi_ops)

    out = {
        "status": "PASS",
        "track": TRACK,
        "seed": seed,
        "elapsed_seconds": round(time.monotonic() - t0, 3),
        "bn254_invariants": inv_res,
        "armv8a_emulation": asm_res,
        "toy_teske_validation": toy_res,
        "ledger": ledger,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
