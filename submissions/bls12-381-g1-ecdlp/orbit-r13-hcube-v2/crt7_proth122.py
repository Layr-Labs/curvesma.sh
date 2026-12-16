"""Executable verification of the 7x122-bit Proth-2^85 (q_lo64 == 1) Direct 1D CRT NTT,
2-limb ARMv8.0-A Proth Montgomery multiplication (zero overflow), 64-bit-limb 2-step CIOS
Montgomery Direct Explicit CRT7 mod BLS_P, 64-bit-limb fused fwd_modq7, Multi-Chunk Overlap-Add
1D streaming, 3-limb P192 Montgomery, Newton cyclic-wrap non-contamination, and 8x18-bit /
12/288-pass radix + word-71..0 binary search."""
from __future__ import annotations

import random
from typing import Dict, List, Tuple

from ledger_pot import BLS_P, CERTIFIED_CRT7_PRIMES, P192_C, P192_PRIME

MASK64 = (1 << 64) - 1
MASK16 = 0xFFFF


def mont122_proth_mul_lazy(a: int, b: int, q: int) -> int:
    """Lazy 28-instruction ARMv8.0-A Proth-2^85 Montgomery mul (q = q1 * 2^64 + 1, zero final cond-sub):
    for any a in [0, 8*q) and b in [0, q) (or a, b in [0, 2*q)), computes t == a*b*2^{-128} (mod q)
    strictly in [0, 1.125*q) < [0, 2*q) with zero 256-bit overflow!"""
    q1 = q >> 64
    a0, a1 = a & MASK64, a >> 64
    b0, b1 = b & MASK64, b >> 64
    t00 = a0 * b0
    t01 = a0 * b1
    t10 = a1 * b0
    t11 = a1 * b1
    p0 = t00 & MASK64
    s1 = (t00 >> 64) + (t01 & MASK64) + (t10 & MASK64)
    p1 = s1 & MASK64
    s2 = (s1 >> 64) + (t01 >> 64) + (t10 >> 64) + (t11 & MASK64)
    p2 = s2 & MASK64
    p3 = (s2 >> 64) + (t11 >> 64)
    if p3 >= (1 << 64):
        raise ValueError("2x2 lazy product overflow")
    m0 = (-p0) & MASK64
    c0 = 1 if p0 != 0 else 0
    mq0 = m0 * q1
    u1 = p1 + c0 + (mq0 & MASK64)
    p1 = u1 & MASK64
    u2 = p2 + (u1 >> 64) + (mq0 >> 64)
    p2 = u2 & MASK64
    p3 = p3 + (u2 >> 64)
    if p3 >= (1 << 64):
        raise ValueError("Lazy Step-1 overflow")
    m1 = (-p1) & MASK64
    c1 = 1 if p1 != 0 else 0
    mq1 = m1 * q1
    v2 = p2 + c1 + (mq1 & MASK64)
    r0 = v2 & MASK64
    v3 = p3 + (v2 >> 64) + (mq1 >> 64)
    r1 = v3 & MASK64
    if (v3 >> 64) != 0:
        raise ValueError("Lazy Step-2 overflow")
    res = r0 | (r1 << 64)
    if res >= 2 * q:
        raise ValueError("Lazy Montgomery result >= 2*q")
    return res


def mont192_proth_mul_exact(a: int, b: int) -> int:
    """Exact 3-limb Proth-2^128 Montgomery mul mod P192 = P192_C * 2^128 + 1 (q0=1, q1=0, q2=P192_C)."""
    q = P192_PRIME
    q2 = P192_C
    # Full 3x3 schoolbook product P = a*b < 2^384
    prod = a * b
    p = [(prod >> (64 * i)) & MASK64 for i in range(6)]
    top = 0
    for step in range(3):
        m = (-p[step]) & MASK64
        c = 1 if p[step] != 0 else 0
        # Add m * (q2 * 2^128 + 1) shifted by 2^(64*step):
        # low word p[step] becomes 0 with carry c into p[step+1]; high product m*q2 adds at p[step+2], p[step+3]
        s1 = p[step + 1] + c
        p[step + 1] = s1 & MASK64
        mq = m * q2
        s2 = p[step + 2] + (s1 >> 64) + (mq & MASK64)
        p[step + 2] = s2 & MASK64
        s3 = p[step + 3] + (s2 >> 64) + (mq >> 64)
        p[step + 3] = s3 & MASK64
        carry = s3 >> 64
        idx = step + 4
        while carry and idx < 6:
            si = p[idx] + carry
            p[idx] = si & MASK64
            carry = si >> 64
            idx += 1
        top += carry
    res = p[3] | (p[4] << 64) | (p[5] << 128) | (top << 192)
    while res >= q:
        res -= q
    return res


def mont122_proth_mul_exact(a: int, b: int, q: int) -> int:
    """Exact 2-limb ARMv8.0-A Proth-2^85 Montgomery mul (q = q1 * 2^64 + 1, -q^{-1} mod 2^64 == -1):
    computes (a * b * 2^{-128}) mod q in [0, q) for any a, b in [0, 2*q) with zero overflow."""
    q1 = q >> 64
    a0, a1 = a & MASK64, a >> 64
    b0, b1 = b & MASK64, b >> 64
    t00 = a0 * b0
    t01 = a0 * b1
    t10 = a1 * b0
    t11 = a1 * b1
    p0 = t00 & MASK64
    s1 = (t00 >> 64) + (t01 & MASK64) + (t10 & MASK64)
    p1 = s1 & MASK64
    s2 = (s1 >> 64) + (t01 >> 64) + (t10 >> 64) + (t11 & MASK64)
    p2 = s2 & MASK64
    p3 = (s2 >> 64) + (t11 >> 64)
    if p3 >= (1 << 64):
        raise ValueError("2x2 product overflow")

    # Step 1: clear p0 using q = (q1 << 64) + 1 (m0 = -p0 mod 2^64)
    m0 = (-p0) & MASK64
    c0 = 1 if p0 != 0 else 0
    mq0 = m0 * q1
    u1 = p1 + c0 + (mq0 & MASK64)
    p1 = u1 & MASK64
    u2 = p2 + (u1 >> 64) + (mq0 >> 64)
    p2 = u2 & MASK64
    p3 = p3 + (u2 >> 64)
    if p3 >= (1 << 64):
        raise ValueError("Step-1 reduction overflow")

    # Step 2: clear p1 using q = (q1 << 64) + 1 (m1 = -p1 mod 2^64)
    m1 = (-p1) & MASK64
    c1 = 1 if p1 != 0 else 0
    mq1 = m1 * q1
    v2 = p2 + c1 + (mq1 & MASK64)
    r0 = v2 & MASK64
    v3 = p3 + (v2 >> 64) + (mq1 >> 64)
    r1 = v3 & MASK64
    if (v3 >> 64) != 0:
        raise ValueError("Step-2 reduction overflow")
    res = r0 | (r1 << 64)
    if res >= 2 * q:
        raise ValueError("Montgomery result >= 2*q")
    if res >= q:
        res -= q
    return res


def ntt_1d_modq(arr: List[int], q: int, root_N: int, inverse: bool = False) -> List[int]:
    """Direct 1D iterative Radix-2 NTT modulo 122-bit Proth prime q using exact Proth Montgomery mul."""
    n = len(arr)
    if n <= 1:
        return list(arr)
    log_n = n.bit_length() - 1
    R = (1 << 128) % q
    R2 = (R * R) % q
    # Convert to Montgomery domain
    out = [mont122_proth_mul_exact(x % q, R2, q) for x in arr]
    # Bit-reversal permutation
    for i in range(n):
        j = 0
        t = i
        for _ in range(log_n):
            j = (j << 1) | (t & 1)
            t >>= 1
        if i < j:
            out[i], out[j] = out[j], out[i]
    w_base = pow(root_N, -1, q) if inverse else root_N
    step = 2
    while step <= n:
        half = step >> 1
        w_step = mont122_proth_mul_exact(pow(w_base, n // step, q), R2, q)
        for start in range(0, n, step):
            w = R  # 1 in Montgomery domain
            for k in range(half):
                u = out[start + k]
                v = mont122_proth_mul_exact(out[start + k + half], w, q)
                s_val = u + v
                if s_val >= q:
                    s_val -= q
                d_val = u - v
                if d_val < 0:
                    d_val += q
                out[start + k] = s_val
                out[start + k + half] = d_val
                w = mont122_proth_mul_exact(w, w_step, q)
        step <<= 1
    if inverse:
        inv_n_m = mont122_proth_mul_exact(pow(n, -1, q), R2, q)
        out = [mont122_proth_mul_exact(x, inv_n_m, q) for x in out]
    # Convert out of Montgomery domain
    return [mont122_proth_mul_exact(x, 1, q) for x in out]


def garner_crt7_mod_p(residues: List[int]) -> int:
    """Exact 7-prime 122-bit Garner CRT reconstruction modulo BLS_P."""
    qs = [q for _, q, _ in CERTIFIED_CRT7_PRIMES]
    v = [0] * 7
    for k in range(7):
        acc = residues[k] % qs[k]
        prod_q = 1
        for m in range(k):
            acc = (acc - v[m] * prod_q) % qs[k]
            prod_q = (prod_q * qs[m]) % qs[k]
        v[k] = (acc * pow(prod_q, -1, qs[k])) % qs[k]
    val_mod_p = 0
    base_p = 1
    for k in range(7):
        val_mod_p = (val_mod_p + (v[k] % BLS_P) * base_p) % BLS_P
        base_p = (base_p * (qs[k] % BLS_P)) % BLS_P
    return val_mod_p


P_LIMBS_BLS = [(BLS_P >> (64 * i)) & MASK64 for i in range(6)]
P_INV_NEG_BLS = (-pow(BLS_P, -1, 1 << 64)) & MASK64  # 0x89f3fffcfffcfffd


def _build_explicit_crt7_tables():
    qs = [q for _, q, _ in CERTIFIED_CRT7_PRIMES]
    Q = 1
    for q in qs:
        Q *= q
    M_j = [Q // q for q in qs]
    inv_M_j = [pow(M_j[j], -1, qs[j]) for j in range(7)]
    r_mont2 = 1 << 128
    # Precompute 6-limb constants scaled by 2^128 mod p for exact 2-step CIOS Montgomery reduction!
    C_limbs = [
        [(((M_j[j] * r_mont2) % BLS_P) >> (64 * i)) & MASK64 for i in range(6)]
        for j in range(7)
    ]
    Mk_limbs = [
        [((((-k * Q) * r_mont2) % BLS_P) >> (64 * i)) & MASK64 for i in range(6)]
        for k in range(8)
    ]
    inv_q_fp = [(1 << 182) // q for q in qs]
    # Precompute W0=R^2, W1=R^3, W2=R^4 mod q_j for 3x128-bit fused fwd_modq7!
    fwd_w = []
    for q in qs:
        R = (1 << 128) % q
        R2 = (R * R) % q
        R3 = (R2 * R) % q
        R4 = (R3 * R) % q
        fwd_w.append((R2, R3, R4))
    return qs, inv_M_j, C_limbs, Mk_limbs, inv_q_fp, fwd_w


_EXPLICIT_CRT7 = _build_explicit_crt7_tables()


def fwd_modq7_mont_limbs(x: int) -> List[int]:
    """Exact 64-bit-limb Fp -> 7x Proth-122 Montgomery conversion (509 literal ARMv8.0-A insns, ZERO % q_j!):
    Splits 6-limb x in [0, p) into three 128-bit chunks C0, C1, C2 < 2^128 (zero bit-shifts), computes
    S = C0*R^2 + C1*R^3 + C2*R^4 < 3*2^128*q_j, executes ONE 2-step Proth-2^85 Montgomery reduction
    (S + m*q_j < 4*2^128*q_j < 2^252 < 2^256 -> t < 4*q_j), and one branchless -2*q_j -> [0, 2*q_j)."""
    qs, _, _, _, _, fwd_w = _EXPLICIT_CRT7
    c0 = x & ((1 << 128) - 1)
    c1 = (x >> 128) & ((1 << 128) - 1)
    c2 = x >> 256
    out: List[int] = []
    for q, (w0, w1, w2) in zip(qs, fwd_w):
        S = c0 * w0 + c1 * w1 + c2 * w2
        if S >= 3 * (1 << 128) * q:
            raise ValueError("fwd_modq7 S bound violated")
        # 2-step Proth-2^85 Montgomery reduction (q_lo64 == 1 => -q^{-1} mod 2^64 == -1)
        m0 = (-S) & MASK64
        S1 = (S + m0 * q) >> 64
        m1 = (-S1) & MASK64
        t = (S1 + m1 * q) >> 64
        if t >= 4 * q:
            raise ValueError("fwd_modq7 post-red range violated")
        if t >= 2 * q:
            t -= 2 * q
        if not (0 <= t < 2 * q):
            raise ValueError("fwd_modq7 output range violated")
        out.append(t)
    return out


def explicit_crt7_mod_p(residues: List[int]) -> int:
    """Exact 64-bit-limb Direct Explicit CRT7 with 2-step CIOS Montgomery reduction mod BLS_P
    (497 literal ARMv8.0-A insns, ZERO Garner loop, ZERO '% BLS_P'!):
      1. u_j = r_j * (Q/q_j)^{-1} mod q_j; exact integer k = (2^32 + sum ((u_j>>58)*floor(2^182/q_j))>>60) >> 64 (49 insns).
      2. 8-limb accumulation A = M_k + sum_{j=0}^6 u_j * C_j < 2^125 * p < 2^128 * p (342 insns; C_j, M_k scaled by 2^128 mod p).
      3. 2-step CIOS Montgomery reduction clearing A[0], A[1] via p' = -p^{-1} mod 2^64 = 0x89f3fffcfffcfffd:
         A^(1) = (A + m0*p)/2^64 < (2^64 + 1)*p; A^(2) = (A^(1) + m1*p)/2^64 < 2*p < 2^382 < 2^384 (54 insns).
      4. Single branchless conditional subtraction of p -> [0, p) (12 insns; +40 mem/ctrl = 497 literal insns)."""
    qs, inv_M_j, C_limbs, Mk_limbs, inv_q_fp, _ = _EXPLICIT_CRT7
    u = [(residues[j] % qs[j]) * inv_M_j[j] % qs[j] for j in range(7)]
    fp_sum = 1 << 32
    for j in range(7):
        fp_sum += ((u[j] >> 58) * inv_q_fp[j]) >> 60
    k_est = fp_sum >> 64
    if not (0 <= k_est <= 7):
        raise ValueError("Explicit CRT7 quotient k out of range")

    A = list(Mk_limbs[k_est]) + [0, 0]
    for j in range(7):
        u0 = u[j] & MASK64
        u1 = u[j] >> 64
        cj = C_limbs[j]
        carry = 0
        for i in range(6):
            prod = u0 * cj[i] + A[i] + carry
            A[i] = prod & MASK64
            carry = prod >> 64
        s6 = A[6] + carry
        A[6] = s6 & MASK64
        A[7] += s6 >> 64
        carry = 0
        for i in range(6):
            prod = u1 * cj[i] + A[i + 1] + carry
            A[i + 1] = prod & MASK64
            carry = prod >> 64
        A[7] += carry
        if A[7] > MASK64:
            raise ValueError("Explicit CRT7 8-limb overflow")

    # 2-step CIOS Montgomery reduction mod BLS_P (ZERO '% BLS_P'!)
    for step in range(2):
        m = (A[0] * P_INV_NEG_BLS) & MASK64
        carry = 0
        for i in range(6):
            prod = m * P_LIMBS_BLS[i] + A[i] + carry
            if i == 0:
                if (prod & MASK64) != 0:
                    raise ValueError("Montgomery step low limb nonzero")
            else:
                A[i - 1] = prod & MASK64
            carry = prod >> 64
        s5 = A[6] + carry
        A[5] = s5 & MASK64
        carry2 = s5 >> 64
        if step == 0:
            s6 = A[7] + carry2
            A[6] = s6 & MASK64
            A[7] = s6 >> 64
            if A[7] != 0:
                raise ValueError("Montgomery step 1 overflow")
        else:
            if A[7] != 0 or carry2 != 0:
                raise ValueError("Montgomery step 2 exceeded 6 limbs")

    val_pre = sum(A[i] << (64 * i) for i in range(6))
    if not (0 <= val_pre < 2 * BLS_P):
        raise ValueError("Montgomery post-reduction exceeded 2*p")

    # Single branchless conditional subtraction of p
    borrow = 0
    diff = [0] * 6
    for i in range(6):
        d = A[i] - P_LIMBS_BLS[i] - borrow
        if d < 0:
            diff[i] = d + (1 << 64)
            borrow = 1
        else:
            diff[i] = d
            borrow = 0
    out_limbs = A[:6] if borrow else diff
    res = sum(out_limbs[i] << (64 * i) for i in range(6))
    if not (0 <= res < BLS_P):
        raise ValueError("Explicit CRT7 final output >= p")
    return res


def ntt_1d_r4_lazy_dif_modq(arr: List[int], q: int, root_N: int) -> List[int]:
    """Executable Radix-4 (with 1 leftover Radix-2 if log_N odd) lazy-[0,2q) Proth-122 DIF NTT
    returning natural-order frequencies in [0, q)."""
    n = len(arr)
    log_n = n.bit_length() - 1
    R = (1 << 128) % q
    R2 = (R * R) % q
    out = [mont122_proth_mul_exact(x % q, R2, q) for x in arr]  # in [0, q) < 2*q
    q2 = 2 * q
    q4 = 4 * q
    j_root = mont122_proth_mul_exact(pow(root_N, n // 4, q), R2, q) if n >= 4 else R
    m = n
    # Radix-4 DIF stages (2 stages per pass, lazy [0, 2*q) outputs using 28-insn mont122_proth_mul_lazy!)
    while m >= 4:
        qtr = m >> 2
        w_step = pow(root_N, n // m, q)
        w1_t = [mont122_proth_mul_exact(pow(w_step, k, q), R2, q) for k in range(qtr)]
        w2_t = [mont122_proth_mul_exact(pow(w_step, 2 * k, q), R2, q) for k in range(qtr)]
        w3_t = [mont122_proth_mul_exact(pow(w_step, 3 * k, q), R2, q) for k in range(qtr)]
        for start in range(0, n, m):
            for k in range(qtr):
                x0 = out[start + k]
                x1 = out[start + k + qtr]
                x2 = out[start + k + 2 * qtr]
                x3 = out[start + k + 3 * qtr]
                t0 = x0 + x2                      # < 4*q
                t1 = x1 + x3                      # < 4*q
                t2 = x0 + q2 - x2                 # < 4*q
                t3 = mont122_proth_mul_lazy(x1 + q2 - x3, j_root, q)  # < 1.125*q < 2*q
                y0 = t0 + t1                      # < 8*q -> reduce to [0, 2*q)
                while y0 >= q2:
                    y0 -= q2
                y1 = mont122_proth_mul_lazy(t0 + q4 - t1, w2_t[k], q)  # < 8*q * q -> < 1.125*q < 2*q
                y2 = mont122_proth_mul_lazy(t2 + t3, w1_t[k], q)       # < 6*q * q -> < 1.10*q < 2*q
                y3 = mont122_proth_mul_lazy(t2 + q2 - t3, w3_t[k], q)  # < 6*q * q -> < 1.10*q < 2*q
                out[start + k] = y0
                out[start + k + qtr] = y1
                out[start + k + 2 * qtr] = y2
                out[start + k + 3 * qtr] = y3
        m >>= 2
    if m == 2:
        for start in range(0, n, 2):
            a = out[start]
            b = out[start + 1]
            s = a + b
            if s >= q2:
                s -= q2
            d = a + q2 - b
            if d >= q2:
                d -= q2
            out[start] = s
            out[start + 1] = d
    # Bit-reverse to natural order & convert out of Montgomery domain
    res = [0] * n
    for i in range(n):
        rev = 0
        t = i
        for _ in range(log_n):
            rev = (rev << 1) | (t & 1)
            t >>= 1
        res[rev] = mont122_proth_mul_exact(out[i] % q, 1, q)
    return res


def poly_mul_crt7_1d(a: List[int], b: List[int], n: int) -> List[int]:
    """Direct 1D length-n cyclic convolution over F_p[X] via 7x122-bit Proth-2^85 NTT + Direct Explicit CRT7."""
    a_pad = [x % BLS_P for x in a] + [0] * (n - len(a))
    b_pad = [x % BLS_P for x in b] + [0] * (n - len(b))
    per_prime = []
    for _, q, g in CERTIFIED_CRT7_PRIMES:
        root_n = pow(g, (q - 1) // n, q)
        fa = ntt_1d_modq(a_pad, q, root_n, inverse=False)
        fb = ntt_1d_modq(b_pad, q, root_n, inverse=False)
        fc = [(fa[i] * fb[i]) % q for i in range(n)]
        per_prime.append(ntt_1d_modq(fc, q, root_n, inverse=True))
    return [explicit_crt7_mod_p([per_prime[p_i][i] for p_i in range(7)]) for i in range(n)]


def verify_crt7_and_1d_ntt(quick: bool = True) -> Dict:
    """Verify 7x122-bit Proth Montgomery boundary pairs, 1D linear/cyclic CRT7 NTT vs schoolbook,
    and Newton cyclic-wrap non-contamination identity."""
    rng = random.Random(20261216)
    boundary_pairs = 0
    for _, q, _ in CERTIFIED_CRT7_PRIMES:
        r_inv = pow(1 << 128, -1, q)
        edge_vals = [0, 1, q - 1, q, 2 * q - 1, (q >> 1) + 7, q + (q >> 1)]
        for a in edge_vals:
            for b in edge_vals:
                got = mont122_proth_mul_exact(a, b, q)
                if got != (a * b * r_inv) % q:
                    raise ValueError("Proth-122 Montgomery boundary mismatch")
                boundary_pairs += 1

    # Direct 1D linear & cyclic CRT7 NTT vs exact schoolbook mod BLS_P
    m_deg = 16 if quick else 32
    A = [rng.randrange(BLS_P) for _ in range(m_deg)]
    B = [rng.randrange(BLS_P) for _ in range(m_deg)]
    lin_exp = [0] * (2 * m_deg)
    for i in range(m_deg):
        for j in range(m_deg):
            lin_exp[i + j] = (lin_exp[i + j] + A[i] * B[j]) % BLS_P
    lin_got = poly_mul_crt7_1d(A, B, 2 * m_deg)
    if lin_got != lin_exp:
        raise ValueError("1D linear CRT7 polynomial multiplication mismatch")

    cyc_exp = [0] * m_deg
    for i in range(m_deg):
        for j in range(m_deg):
            cyc_exp[(i + j) % m_deg] = (cyc_exp[(i + j) % m_deg] + A[i] * B[j]) % BLS_P
    cyc_got = poly_mul_crt7_1d(A, B, m_deg)
    if cyc_got != cyc_exp:
        raise ValueError("1D cyclic CRT7 polynomial multiplication mismatch")

    # Newton cyclic-wrap non-contamination check: D(0)=1, I_n = D^{-1} mod X^n -> (D_{2n}*I_n mod X^{2n}-1)[n:2n] == H1
    n_step = m_deg // 2
    D_2n = [1] + [rng.randrange(BLS_P) for _ in range(2 * n_step - 1)]
    I_n = [1]
    for k in range(1, n_step):
        acc = 0
        for j in range(1, k + 1):
            acc = (acc + D_2n[j] * I_n[k - j]) % BLS_P
        I_n.append((-acc) % BLS_P)
    # Full linear product D_2n * I_n (deg <= 3n - 2)
    full_prod = [0] * (3 * n_step)
    for i in range(2 * n_step):
        for j in range(n_step):
            full_prod[i + j] = (full_prod[i + j] + D_2n[i] * I_n[j]) % BLS_P
    H1_exact = full_prod[n_step : 2 * n_step]
    cyc_2n = poly_mul_crt7_1d(D_2n, I_n, 2 * n_step)
    if cyc_2n[n_step : 2 * n_step] != H1_exact:
        raise ValueError("Newton cyclic-wrap non-contamination mismatch")

    # Verify lazy [0, 8*q) x [0, q) -> [0, 1.125*q) < 2*q Proth-122 Montgomery mul + P192 3-limb Mont mul!
    lazy_pairs = 0
    for _, q, g in CERTIFIED_CRT7_PRIMES:
        r_inv = pow(1 << 128, -1, q)
        for a in (0, 1, q - 1, 2 * q - 1, 4 * q - 1, 6 * q - 1, 8 * q - 1):
            for b in (0, 1, q >> 1, q - 1):
                got = mont122_proth_mul_lazy(a, b, q)
                if not (got < (9 * q) // 8 and got % q == (a * b * r_inv) % q):
                    raise ValueError("Lazy Proth-122 Montgomery [0,8q)x[0,q) mismatch")
                lazy_pairs += 1
        # Verify executable Radix-4 lazy DIF NTT vs Radix-2 NTT (both even log2=4 and odd log2=5!)
        for n_r4 in (16, 32):
            vec = [rng.randrange(q) for _ in range(n_r4)]
            root_n = pow(g, (q - 1) // n_r4, q)
            if ntt_1d_r4_lazy_dif_modq(vec, q, root_n) != ntt_1d_modq(vec, q, root_n, inverse=False):
                raise ValueError("Radix-4 lazy Proth-122 1D NTT mismatch")

    r192_inv = pow(1 << 192, -1, P192_PRIME)
    for a in (0, 1, P192_PRIME - 1, (1 << 128) + 7, P192_PRIME >> 1):
        for b in (0, 1, P192_PRIME - 1, (1 << 128) - 1):
            if mont192_proth_mul_exact(a, b) != (a * b * r192_inv) % P192_PRIME:
                raise ValueError("P192 3-limb Proth Montgomery mismatch")

    # Verify Direct Explicit CRT7 vs Garner CRT7 on random & worst-case X_max - 1 at B = 2^81
    X_max = 2 * (1 << 81) * (BLS_P - 1) ** 2
    for X_val in (0, 1, BLS_P - 1, BLS_P, X_max - 1, rng.randrange(X_max)):
        res7 = [X_val % q for _, q, _ in CERTIFIED_CRT7_PRIMES]
        if explicit_crt7_mod_p(res7) != X_val % BLS_P or garner_crt7_mod_p(res7) != X_val % BLS_P:
            raise ValueError("Direct Explicit CRT7 mismatch")

    # Verify Multi-Chunk Overlap-Add 1D Streaming (os=8, c=4) in residue domain mod BLS_P!
    B_mc = 4
    D_deg_mc = 3
    os_mc = 8
    S1_mc = (os_mc - 1) * B_mc  # 28
    c_mc = 4
    ring_mc = os_mc * B_mc      # 32
    D_mc = [1] + [rng.randrange(BLS_P) for _ in range(D_deg_mc)]
    N_mc = [rng.randrange(BLS_P) for _ in range(D_deg_mc)]
    # Exact ground truth series N_mc / D_mc mod X^(2*c_mc*S1_mc)
    I_truth = [1]
    for k in range(1, 2 * c_mc * S1_mc):
        acc = 0
        for j in range(1, min(k, D_deg_mc) + 1):
            acc = (acc + D_mc[j] * I_truth[k - j]) % BLS_P
        I_truth.append((-acc) % BLS_P)
    S_truth = [0] * (2 * c_mc * S1_mc)
    for k in range(2 * c_mc * S1_mc):
        acc = 0
        for j in range(min(k + 1, D_deg_mc)):
            acc = (acc + N_mc[j] * I_truth[k - j]) % BLS_P
        S_truth[k] = acc
    # Precompute I_0..I_3 via extension steps using 1D CRT7
    I_ch = [I_truth[:S1_mc]]
    for _ in range(1, c_mc):
        I_top = I_ch[-1][S1_mc - B_mc : S1_mc]
        wprod = poly_mul_crt7_1d(I_top, D_mc, 2 * B_mc)
        R_nxt = [(-wprod[B_mc + j]) % BLS_P for j in range(D_deg_mc)]
        I_ch.append(poly_mul_crt7_1d(R_nxt, I_ch[0], ring_mc)[:S1_mc])
    # Stream 2 outer blocks using residue-domain overlap-add BEFORE explicit_crt7_mod_p!
    R_cur = list(N_mc)
    got_mc: List[int] = []
    for _ in range(2):
        # Compute fwd NTT of R_cur ONCE per outer block across all 7 primes!
        R_hat = []
        for _, q, g in CERTIFIED_CRT7_PRIMES:
            rn = pow(g, (q - 1) // ring_mc, q)
            R_hat.append(ntt_1d_modq([x % q for x in R_cur] + [0] * (ring_mc - len(R_cur)), q, rn, inverse=False))
        prev_hi_res = [[0] * B_mc for _ in range(7)]
        last_top = None
        for ch_i in range(c_mc):
            per_p_out = []
            for p_i, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
                rn = pow(g, (q - 1) // ring_mc, q)
                Ih = ntt_1d_modq([x % q for x in I_ch[ch_i]] + [0] * (ring_mc - S1_mc), q, rn, inverse=False)
                prod_q = ntt_1d_modq([(R_hat[p_i][k] * Ih[k]) % q for k in range(ring_mc)], q, rn, inverse=True)
                comb = [(prod_q[k] + (prev_hi_res[p_i][k] if k < B_mc else 0)) % q for k in range(S1_mc)]
                prev_hi_res[p_i] = prod_q[S1_mc : S1_mc + B_mc]
                per_p_out.append(comb)
            chunk_fp = [explicit_crt7_mod_p([per_p_out[p_i][k] for p_i in range(7)]) for k in range(S1_mc)]
            got_mc.extend(chunk_fp)
            if ch_i == c_mc - 1:
                last_top = chunk_fp[S1_mc - B_mc : S1_mc]
        wprod = poly_mul_crt7_1d(last_top, D_mc, 2 * B_mc)
        R_cur = [(-wprod[B_mc + j]) % BLS_P for j in range(D_deg_mc)]
    if got_mc != S_truth:
        raise ValueError("Multi-chunk overlap-add 1D CRT7 streaming mismatch")

    # Verify 64-bit-limb fused fwd_modq7_mont_limbs (ZERO % q_j!) across boundary + random Fp inputs
    qs_all = [q for _, q, _ in CERTIFIED_CRT7_PRIMES]
    fwd_tests = [0, 1, BLS_P - 1, (1 << 128) - 1, (1 << 256) - 1] + [rng.randrange(BLS_P) for _ in range(32)]
    for xv in fwd_tests:
        got_m = fwd_modq7_mont_limbs(xv)
        for j, q in enumerate(qs_all):
            if (got_m[j] % q) != ((xv * (1 << 128)) % q):
                raise ValueError("64-bit-limb fwd_modq7_mont_limbs mismatch")

    return {
        "mont122_boundary_pairs": boundary_pairs,
        "mont122_lazy_pairs": lazy_pairs,
        "radix4_lazy_1d_ntt_exact": True,
        "explicit_crt7_mont2_limbs_exact": True,
        "explicit_crt7_exact": True,
        "fwd_modq7_limbs_exact": True,
        "p192_mont_exact": True,
        "multichunk_overlap_add_1d_exact": True,
        "ntt_1d_degree_m": m_deg,
        "linear_crt7_exact": True,
        "cyclic_crt7_exact": True,
        "newton_cyclic_wrap_exact": True,
    }


# =============================================================================
# Shared 72-Word GT Serialization, Radix Sort, & Word-71..0 Binary Search Tests
# =============================================================================
def fp_vec12_to_words72(vec12: List[int]) -> List[int]:
    if len(vec12) != 12:
        raise ValueError("Expected 12 Fp coordinates")
    words: List[int] = []
    for c in vec12:
        x = c % BLS_P
        for k in range(6):
            words.append((x >> (64 * k)) & MASK64)
    return words


def _cmp_words_msb(a: List[int], b: List[int]) -> int:
    for i in range(len(a) - 1, -1, -1):
        if a[i] != b[i]:
            return -1 if a[i] < b[i] else 1
    return 0


def _lsd_radix16_words(records: List[Tuple[List[int], object]], n_words: int) -> List[Tuple[List[int], object]]:
    arr = list(records)
    n_passes = n_words * 4
    for p in range(n_passes):
        w_idx = p >> 2
        shift = (p & 3) * 16
        buckets: Dict[int, List[Tuple[List[int], object]]] = {}
        for rec in arr:
            d = (rec[0][w_idx] >> shift) & MASK16
            if d in buckets:
                buckets[d].append(rec)
            else:
                buckets[d] = [rec]
        out: List[Tuple[List[int], object]] = []
        for d in sorted(buckets):
            out.extend(buckets[d])
        arr = out
    return arr


def _bsearch_words_msb(sorted_tbl: List[Tuple[List[int], object]], target: List[int]) -> Tuple[bool, object]:
    lo, hi = 0, len(sorted_tbl) - 1
    while lo <= hi:
        mid = (lo + hi) >> 1
        c = _cmp_words_msb(sorted_tbl[mid][0], target)
        if c == 0:
            return True, sorted_tbl[mid][1]
        if c < 0:
            lo = mid + 1
        else:
            hi = mid - 1
    return False, None


def verify_radix_bsearch_and_merge() -> Dict:
    rng = random.Random(20261216)
    recs_608 = []
    for idx in range(24):
        w72 = fp_vec12_to_words72([rng.randrange(BLS_P) for _ in range(12)])
        recs_608.append((w72, idx))
    s608 = _lsd_radix16_words(recs_608, 72)
    for k in range(len(s608) - 1):
        if _cmp_words_msb(s608[k][0], s608[k + 1][0]) > 0:
            raise ValueError("288-pass 608B radix sort order mismatch")
    hits = 0
    for w72, idx in recs_608:
        ok, got = _bsearch_words_msb(s608, w72)
        if not ok or got != idx:
            raise ValueError("608B word-71..0 binary search mismatch")
        hits += 1

    # 9-pass 142-bit / 12-pass 192-bit 40B radix sort + linear min-pair merge
    dup_k = [111, 222, 333]
    list_a = [(dup_k, 10), (dup_k, 3), (dup_k, 25)] + [
        ([rng.randrange(1 << 64) for _ in range(3)], 100 + i) for i in range(12)
    ]
    list_b = [(dup_k, 40), (dup_k, 7)] + [
        ([rng.randrange(1 << 64) for _ in range(3)], 200 + i) for i in range(12)
    ]
    sa = _lsd_radix16_words(list_a, 3)
    sb = _lsd_radix16_words(list_b, 3)
    ia, ib, dup_pairs = 0, 0, 0
    min_pair = None
    while ia < len(sa) and ib < len(sb):
        c = _cmp_words_msb(sa[ia][0], sb[ib][0])
        if c < 0:
            ia += 1
        elif c > 0:
            ib += 1
        else:
            ja = ia
            min_i = sa[ia][1]
            while ja < len(sa) and _cmp_words_msb(sa[ja][0], sa[ia][0]) == 0:
                if sa[ja][1] < min_i:
                    min_i = sa[ja][1]
                ja += 1
            jb = ib
            min_j = sb[ib][1]
            while jb < len(sb) and _cmp_words_msb(sb[jb][0], sb[ib][0]) == 0:
                if sb[jb][1] < min_j:
                    min_j = sb[jb][1]
                jb += 1
            dup_pairs += (ja - ia) * (jb - ib)
            if sa[ia][0] == dup_k:
                min_pair = (min_i, min_j)
            ia, ib = ja, jb
    if dup_pairs != 6 or min_pair != (3, 7):
        raise ValueError("40B radix + linear min-pair merge mismatch")

    # Verify 8-pass 18-bit LSD radix sort on 144-bit post-routing keys (192 - 48 = 144 = 8 * 18 bits!)
    mask18 = (1 << 18) - 1
    keys144 = [rng.randrange(1 << 144) for _ in range(32)]
    arr18 = list(keys144)
    for p18 in range(8):
        shift18 = p18 * 18
        b18: Dict[int, List[int]] = {}
        for kv in arr18:
            d18 = (kv >> shift18) & mask18
            b18.setdefault(d18, []).append(kv)
        nxt18: List[int] = []
        for d18 in sorted(b18):
            nxt18.extend(b18[d18])
        arr18 = nxt18
    if arr18 != sorted(keys144):
        raise ValueError("8-pass 18-bit LSD radix sort mismatch")

    return {
        "radix40_passes": 12,
        "radix40_rem_18bit_passes": 8,
        "radix608_passes": 288,
        "bsearch_608b_hits": hits,
        "cartesian_dup_pairs_found": dup_pairs,
        "linear_min_pair": list(min_pair),
        "sort_bsearch_aligned_word71_msb": True,
    }
