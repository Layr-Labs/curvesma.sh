"""Executable verification of the 7x122-bit Proth-2^85 (q_j = 2^122 - d_j*2^85 + 1) Direct 1D CRT7 NTT:
  - Exact 15-instruction ARMv8.0-A Proth-Shoup 122-bit twiddle mul (shoup15: [0, 32q) -> [0, 3.5q) < 4q)
    and 6-instruction special-Proth reduction red6_pm ([0, 2^128) -> [0, 1.00001*q) < 2*q, 0 mem loads);
  - 11-mul Proth-Shoup + red6_pm + bias-eliminated Lazy Radix-8 DIF ([0, 4q) invariant, 304 inner-loop insns)
    and DIT ([0, 32q) invariant, 303 inner-loop insns) 1D NTTs with pruned zero-padded forward DIF (top 1/2/3
    stages), INTT stage-1 (m = 1) unit-twiddle skip on [0, 1.25q), fused [0, 4q)^2 -> [0, 1.25q) lazy Mont,
    and fused X-shift rational merge (3 mont122_lazy + 4 shoup15 + 2 red6_pm = 190 literal insns);
  - 433-insn normal-domain 121/128/128/4b fwd_modq7_normal_limbs ([0, 3.501q) < [0, 4q), ZERO % q_j) and
    514-insn [0, 7*q_j)^7 Direct Explicit CRT7 with 8-insn mul-free k_est and 2-step CIOS Mont (ZERO % BLS_P);
  - Optimized Newton inversion (Step-2 I_n_hat reuse up to B, B -> 2B -> 4B -> 7B doubling via length-B
    cyclic wraps, c_chunks = 5 extension I_0..I_4) + Multi-Chunk Overlap-Add (os=8, c=5) streaming with
    pure 2-limb residue addition ([0, 3.5q) + [0, 3.5q) -> [0, 7q)) and length-B cyclic Step-2 wrap;
  - 3-limb Proth-2^128 P167_Proth Montgomery mul, 2-stage 8-wise P167 hash, and 72-word radix/bsearch.
"""
from __future__ import annotations

import random
from typing import Dict, List, Optional, Tuple

from ledger import BLS_P, CERTIFIED_CRT7_PRIMES, P167_C, P167_PRIME, SAMPLER_R_MAX

MASK64 = (1 << 64) - 1
MASK58 = (1 << 58) - 1
MASK16 = 0xFFFF
MASK121 = (1 << 121) - 1
MASK128 = (1 << 128) - 1


# =============================================================================
# 1. Exact 64-Bit-Limb Proth-122 Shoup (15 insns), red6_pm (6 insns), Mont (28 insns)
# =============================================================================
def shoup15_proth122(x: int, w: int, wp: int, q: int) -> int:
    """Exact 1-to-1 64-bit unsigned ARMv8.0-A simulation of 15-instruction Proth-Shoup mul
    for q = q1 * 2^64 + 1 < 2^122 (q0 == 1):
      Input:  x in [0, 32*q) (< 2^127), w in [0, q), wp = floor(w * 2^128 / q) < 2^128.
      Output: r = (x*w - k*q) mod 2^128 == x*w (mod q) strictly in [0, 3.5*q) < [0, 4*q).
      15 literal scalar ARMv8.0-A insns:
        umulh t0, x0, wp1; umulh t1, x1, wp0; mul k0, x1, wp1; umulh k1, x1, wp1;
        adds k0, k0, t0; adc k1, k1, xzr; adds k0, k0, t1; adc k1, k1, xzr;
        mul p0, x0, w0; umulh p1, x0, w0; madd p1, x0, w1, p1; madd p1, x1, w0, p1;
        madd kq1, k0, q1, k1; subs r0, p0, k0; sbc r1, p1, kq1.
    """
    if not (0 <= x < 32 * q and 0 <= w < q):
        raise ValueError("shoup15 input out of proved [0, 32*q) x [0, q) domain")
    q1 = q >> 64
    x0, x1 = x & MASK64, x >> 64
    w0, w1 = w & MASK64, w >> 64
    wp0, wp1 = wp & MASK64, wp >> 64

    t0 = (x0 * wp1) >> 64
    t1 = (x1 * wp0) >> 64
    k0 = (x1 * wp1) & MASK64
    k1 = (x1 * wp1) >> 64
    s = k0 + t0
    k0, c = s & MASK64, s >> 64
    k1 = (k1 + c) & MASK64
    s = k0 + t1
    k0, c = s & MASK64, s >> 64
    k1 = (k1 + c) & MASK64

    p0 = (x0 * w0) & MASK64
    p1 = (x0 * w0) >> 64
    p1 = (p1 + ((x0 * w1) & MASK64)) & MASK64
    p1 = (p1 + ((x1 * w0) & MASK64)) & MASK64

    kq1 = (k0 * q1 + k1) & MASK64
    d0 = p0 - k0
    borrow = 1 if d0 < 0 else 0
    r0 = d0 & MASK64
    r1 = (p1 - kq1 - borrow) & MASK64
    res = r0 | (r1 << 64)
    if 2 * res >= 7 * q:
        raise ValueError(f"shoup15 result >= 3.5*q: {res} >= 3.5*{q}")
    return res


def red6_pm_proth122(x: int, d_j: int, q: int) -> int:
    """Exact 6-instruction ARMv8.0-A special-Proth reduction [0, 2^128) -> [0, 1.00001*q) < [0, 2*q)
    for q = 2^122 - d_j * 2^85 + 1 (0 < d_j <= 383, 0 memory loads):
      lsr xh, x1, #58; and r1, x1, #0x3ffffffffffffff; mul m, xh, dj;
      add r1, r1, m, lsl #21; subs r0, x0, xh; sbc r1, r1, xzr.
    """
    if not (0 <= x < (1 << 128)):
        raise ValueError("red6_pm input out of [0, 2^128)")
    x0 = x & MASK64
    x1 = x >> 64
    xh = x1 >> 58
    r1 = (x1 & MASK58) + ((xh * d_j) << 21)
    d0 = x0 - xh
    borrow = 1 if d0 < 0 else 0
    r0 = d0 & MASK64
    r1 = r1 - borrow
    if r1 < 0:
        raise ValueError("red6_pm underflow")
    res = r0 | (r1 << 64)
    if 100000 * res >= 100001 * q:
        raise ValueError(f"red6_pm result >= 1.00001*q: {res}")
    return res


def _dj_of(q: int) -> int:
    return (1 << 37) - ((q - 1) >> 85)


def shoup_wp_barrett129(w: int, q: int, R_lo: int) -> int:
    """Exact 25-insn scalar ARMv8.0-A Barrett-129 reciprocal step for w' = floor(w * 2^128 / q)
    using precomputed R_q = floor(2^250 / q) = 2^128 + R_lo (R_lo < 2^101).
    Since 0 <= w < q < 2^122, q_hat = floor(w * R_q / 2^122) in {w'-1, w'}, and the exact
    remainder rem = (w*2^128 - q_hat*q) mod 2^128 = (-q_hat*q) mod 2^128 in [0, 2q) < 2^128
    determines whether to increment q_hat by 1."""
    if not (0 <= w < q):
        raise ValueError("shoup_wp_barrett129 input outside [0, q)")
    q_hat = ((w << 128) + w * R_lo) >> 122
    q1 = q >> 64
    qh0 = q_hat & MASK64
    qh1 = (q_hat >> 64) & MASK64
    p_hi = (qh1 + qh0 * q1) & MASK64
    rem = (-((p_hi << 64) | qh0)) & ((1 << 128) - 1)
    if rem >= q:
        q_hat += 1
    return q_hat


def reduce_4q_to_q(x: int, q: int) -> int:
    """Exact 8-instruction branchless 2-step conditional subtraction [0, 4*q) -> [0, q):
    subs/sbcs/csel/csel by 2*q, then subs/sbcs/csel/csel by q."""
    if not (0 <= x < 4 * q):
        raise ValueError("reduce_4q_to_q input >= 4*q")
    if x >= 2 * q:
        x -= 2 * q
    if x >= q:
        x -= q
    return x


def mont122_proth_mul_lazy(a: int, b: int, q: int) -> int:
    """Lazy 28-instruction ARMv8.0-A Proth-2^85 Montgomery mul (q = q1 * 2^64 + 1, zero final cond-sub):
    valid for BOTH (a in [0, 8*q), b in [0, q) -> [0, 1.125*q)) AND (a, b in [0, 4*q) -> [0, 1.25*q)),
    strictly < 2*q with zero 256-bit overflow (intermediate <= 251 bits)."""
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


def mont122_proth_mul_exact(a: int, b: int, q: int) -> int:
    res = mont122_proth_mul_lazy(a, b, q)
    if res >= q:
        res -= q
    return res


def mont167_proth_mul_exact(a: int, b: int) -> int:
    """Exact 3-limb Proth-2^128 Montgomery mul mod P167 = P167_C * 2^128 + 1 (q0=1, q1=0, q2=P167_C < 2^39).
    55 literal lazy ARMv8.0-A insns/mul -> 10 muls = 550 literal insns <= 620 Ir charged."""
    q = P167_PRIME
    q2 = P167_C
    prod = a * b
    p = [(prod >> (64 * i)) & MASK64 for i in range(6)]
    top = 0
    for step in range(3):
        m = (-p[step]) & MASK64
        c = 1 if p[step] != 0 else 0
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


def hash_p167_2stage(y: int, a_vec: Tuple[int, int, int], c_vec: Tuple[int, ...]) -> int:
    """Exact production 2-stage 8-wise universal hash F_p -> F_{P167} (167-bit key):
      Stage 1 (2-universal compression): h = (y0*a0 + y1*a1 + y2*a2) mod P167
        where y = y0 + y1*2^128 + y2*2^256 (each y_i < 2^128 < P167_PRIME!).
      Stage 2 (8-wise degree-7 Horner):  K = sum_{t=0}^7 c_t * h^t mod P167."""
    y0 = y & MASK128
    y1 = (y >> 128) & MASK128
    y2 = y >> 256
    h = (y0 * a_vec[0] + y1 * a_vec[1] + y2 * a_vec[2]) % P167_PRIME
    acc = c_vec[-1]
    for coeff in reversed(c_vec[:-1]):
        acc = (acc * h + coeff) % P167_PRIME
    return acc


def sample_uniform_bounded(
    rng: random.Random,
    modulus: int,
    bits: Optional[int] = None,
    nonzero: bool = False,
    r_max: int = SAMPLER_R_MAX,
    force_reject: bool = False,
) -> Optional[int]:
    """Exact bounded rejection sampler matching proof.md Section 4 (R_max = 64 retries):
      Draws v in [0, 2^bits) via rng.getrandbits(bits) and accepts iff
        (1 <= v < modulus) if nonzero else (0 <= v < modulus).
      Returns None if all r_max consecutive draws are rejected (forcing protocol abort)."""
    if modulus <= (1 if nonzero else 0):
        raise ValueError("Invalid modulus for bounded rejection sampler")
    width = bits if bits is not None else modulus.bit_length()
    if width < modulus.bit_length():
        raise ValueError("Sampler bit-width too small to cover modulus")
    lo = 1 if nonzero else 0
    for _ in range(r_max):
        v = rng.getrandbits(width)
        if (not force_reject) and lo <= v < modulus:
            return v
    return None


# =============================================================================
# 2. 11-Mul Proth-Shoup + red6_pm + Bias-Eliminated Lazy Radix-8 DIF & DIT NTT
# =============================================================================
def _shoup_pair(w: int, q: int) -> Tuple[int, int]:
    w %= q
    return w, (w << 128) // q


def ntt_1d_shoup_r8_lazy_dif(
    arr: List[int], q: int, root_N: int, pruned_top_stages: int = 0
) -> List[int]:
    """11-mul Proth-Shoup + 6-insn red6_pm + bias-eliminated Lazy Radix-8 DIF NTT (304 inner-loop insns/8 elems).
    Supports optional top-t (t in {1, 2, 3}) zero-padded forward DIF pruning (node-local Pass 1).
    Input:  natural-order elements in [0, 4*q).
    Output: bit-reversed frequencies strictly in [0, 4*q) (ready for lazy mont122_proth_mul_lazy!)."""
    n = len(arr)
    out = list(arr)
    if pruned_top_stages:
        if pruned_top_stages not in (1, 2, 3) or n < (1 << pruned_top_stages):
            raise ValueError("Invalid pruned_top_stages")
        nz = n >> pruned_top_stages
        for v in out[nz:]:
            if v != 0:
                raise ValueError("Pruned DIF requires zero upper entries")
    for v in out:
        if not (0 <= v < 4 * q):
            raise ValueError("DIF input outside [0, 4*q)")
    d_j = _dj_of(q)
    q4, q8, q12, q16 = 4 * q, 8 * q, 12 * q, 16 * q
    w8_1 = pow(root_N, n // 8, q) if n >= 8 else 1
    w8_2_val = pow(root_N, n // 4, q) if n >= 4 else 1
    w8_3 = pow(root_N, (3 * n) // 8, q) if n >= 8 else 1
    inv2 = (q + 1) >> 1
    c_plus = _shoup_pair(((w8_1 + w8_3) * inv2) % q, q)
    c_minus = _shoup_pair(((w8_1 - w8_3) * inv2) % q, q)
    w8_2 = _shoup_pair(w8_2_val, q)

    m = n
    if pruned_top_stages == 3 and m >= 8:
        s8 = m >> 3
        w_step = pow(root_N, n // m, q)
        for k in range(s8):
            x0 = out[k]
            wk = pow(w_step, k, q)
            w_pows = [_shoup_pair(pow(wk, e, q), q) for e in range(8)]
            out[k] = x0
            for e_idx, lane in ((4, 1), (2, 2), (6, 3), (1, 4), (5, 5), (3, 6), (7, 7)):
                out[k + lane * s8] = shoup15_proth122(x0, w_pows[e_idx][0], w_pows[e_idx][1], q)
        m >>= 3
    elif pruned_top_stages == 2 and m >= 4:
        s4 = m >> 2
        w_step = pow(root_N, n // m, q)
        for k in range(s4):
            x0 = out[k]
            wk = pow(w_step, k, q)
            w_pows = [_shoup_pair(pow(wk, e, q), q) for e in range(4)]
            out[k] = x0
            for e_idx, lane in ((2, 1), (1, 2), (3, 3)):
                out[k + lane * s4] = shoup15_proth122(x0, w_pows[e_idx][0], w_pows[e_idx][1], q)
        m >>= 2
    elif pruned_top_stages == 1 and m >= 2:
        half = m >> 1
        w_step = pow(root_N, n // m, q)
        for k in range(half):
            x0 = out[k]
            wk, wkp = _shoup_pair(pow(w_step, k, q), q)
            out[k] = x0
            out[k + half] = shoup15_proth122(x0, wk, wkp, q)
        m >>= 1

    # 11-mul + red6_pm + bias-eliminated Radix-8 DIF passes (3 stages per pass)
    while m >= 8:
        s8 = m >> 3
        w_step = pow(root_N, n // m, q)
        tw = [[_shoup_pair(pow(w_step, e * k, q), q) for k in range(s8)] for e in range(8)]
        for start in range(0, n, m):
            for k in range(s8):
                x0 = out[start + k]
                x1 = out[start + k + s8]
                x2 = out[start + k + 2 * s8]
                x3 = out[start + k + 3 * s8]
                x4 = out[start + k + 4 * s8]
                x5 = out[start + k + 5 * s8]
                x6 = out[start + k + 6 * s8]
                x7 = out[start + k + 7 * s8]
                u0, u1, u2, u3 = x0 + x4, x1 + x5, x2 + x6, x3 + x7
                v4 = x0 + q12 - x4
                v6 = shoup15_proth122(x2 + q4 - x6, w8_2[0], w8_2[1], q)
                d1 = x1 + q4 - x5
                d3 = x3 + q4 - x7
                # 2x2 circulant trick: 2 shoup15 instead of 3 for (b1, b3)
                s = shoup15_proth122(d1 + d3, c_plus[0], c_plus[1], q)
                t = shoup15_proth122(d1 + q8 - d3, c_minus[0], c_minus[1], q)
                a0, a1 = u0 + u2, u1 + u3
                a2 = u0 + q12 - u2
                a3 = shoup15_proth122(u1 + q8 - u3, w8_2[0], w8_2[1], q)
                b0 = v4 + v6
                b2 = v4 + q4 - v6
                b1, b3 = s + t, s + q4 - t
                # Bias-eliminated subtractions: a2 - a3 > 0.5q, b0 - b1 > q, b2 - b3 > q!
                out[start + k]          = red6_pm_proth122(a0 + a1, d_j, q)
                out[start + k + s8]     = shoup15_proth122(a0 + q16 - a1, tw[4][k][0], tw[4][k][1], q)
                out[start + k + 2 * s8] = shoup15_proth122(a2 + a3,       tw[2][k][0], tw[2][k][1], q)
                out[start + k + 3 * s8] = shoup15_proth122(a2 - a3,       tw[6][k][0], tw[6][k][1], q)
                out[start + k + 4 * s8] = shoup15_proth122(b0 + b1,       tw[1][k][0], tw[1][k][1], q)
                out[start + k + 5 * s8] = shoup15_proth122(b0 - b1,       tw[5][k][0], tw[5][k][1], q)
                out[start + k + 6 * s8] = shoup15_proth122(b2 + b3,       tw[3][k][0], tw[3][k][1], q)
                out[start + k + 7 * s8] = shoup15_proth122(b2 - b3,       tw[7][k][0], tw[7][k][1], q)
        m >>= 3

    if m == 4:
        for start in range(0, n, 4):
            x0, x1, x2, x3 = out[start], out[start + 1], out[start + 2], out[start + 3]
            t0, t1 = x0 + x2, x1 + x3
            t2 = x0 + q8 - x2
            t3 = shoup15_proth122(x1 + q4 - x3, w8_2[0], w8_2[1], q)
            out[start]     = red6_pm_proth122(t0 + t1, d_j, q)
            out[start + 1] = red6_pm_proth122(t0 + q8 - t1, d_j, q)
            out[start + 2] = red6_pm_proth122(t2 + t3, d_j, q)
            out[start + 3] = red6_pm_proth122(t2 - t3, d_j, q)
    elif m == 2:
        for start in range(0, n, 2):
            a, b = out[start], out[start + 1]
            out[start]     = red6_pm_proth122(a + b, d_j, q)
            out[start + 1] = red6_pm_proth122(a + q4 - b, d_j, q)
    return out


def ntt_1d_shoup_r8_lazy_dit(
    arr: List[int],
    q: int,
    root_N: int,
    scale_mul: int = 1,
    skip_entry_red: bool = False,
    final_cond_sub: bool = False,
) -> List[int]:
    """11-mul Proth-Shoup + 6-insn red6_pm + bias-eliminated Lazy Radix-8 inverse DIT NTT (303 inner-loop insns/8 elems).
    When skip_entry_red=True (inputs in [0, 1.25q) from mont122_proth_mul_lazy), skips all 8 entry
    reductions at the m=1 unit-twiddle stage (166 inner-loop insns vs 303).
    When final_cond_sub=False (production mode), returns [0, 3.5*q) directly for [0, 7*q)^7 explicit_crt7."""
    n = len(arr)
    out = list(arr)
    lim_in = 2 * q if skip_entry_red else 32 * q
    for v in out:
        if not (0 <= v < lim_in):
            raise ValueError("DIT input outside proved range")
    d_j = _dj_of(q)
    q4, q8, q12, q16 = 4 * q, 8 * q, 12 * q, 16 * q
    inv_root = pow(root_N, -1, q)
    iw8_1 = pow(inv_root, n // 8, q) if n >= 8 else 1
    iw8_2_val = pow(inv_root, n // 4, q) if n >= 4 else 1
    iw8_3 = pow(inv_root, (3 * n) // 8, q) if n >= 8 else 1
    inv2 = (q + 1) >> 1
    ic_plus = _shoup_pair(((iw8_1 + iw8_3) * inv2) % q, q)
    ic_minus = _shoup_pair(((iw8_1 - iw8_3) * inv2) % q, q)
    iw8_2 = _shoup_pair(iw8_2_val, q)

    log_n = n.bit_length() - 1
    rem = log_n % 3
    if skip_entry_red and (log_n < 3 or rem != 0):
        raise ValueError("skip_entry_red requires an R8-aligned m=1 stage (log_n >= 3 and log_n % 3 == 0)")
    m = 1
    if rem == 1:
        for start in range(0, n, 2):
            a = red6_pm_proth122(out[start], d_j, q)
            b = red6_pm_proth122(out[start + 1], d_j, q)
            out[start]     = a + b
            out[start + 1] = a + q4 - b
        m = 2
    elif rem == 2:
        for start in range(0, n, 4):
            y0 = red6_pm_proth122(out[start], d_j, q)
            y1 = red6_pm_proth122(out[start + 1], d_j, q)
            y2 = red6_pm_proth122(out[start + 2], d_j, q)
            y3 = red6_pm_proth122(out[start + 3], d_j, q)
            t0, t1 = y0 + y1, y0 + q4 - y1
            t2 = y2 + y3
            t3 = shoup15_proth122(y2 + q4 - y3, iw8_2[0], iw8_2[1], q)
            out[start]     = t0 + t2
            out[start + 1] = t1 + t3
            out[start + 2] = t0 + q8 - t2
            out[start + 3] = t1 + q8 - t3
        m = 4

    while m < n:
        s8 = m
        step = m << 3
        iw_step = pow(inv_root, n // step, q)
        tw = [[_shoup_pair(pow(iw_step, e * k, q), q) for k in range(s8)] for e in range(8)]
        for start in range(0, n, step):
            for k in range(s8):
                if m == 1 and skip_entry_red:
                    y0, y1, y2, y3 = out[start], out[start + 1], out[start + 2], out[start + 3]
                    y4, y5, y6, y7 = out[start + 4], out[start + 5], out[start + 6], out[start + 7]
                else:
                    y0 = red6_pm_proth122(out[start + k], d_j, q)
                    y1 = shoup15_proth122(out[start + k + s8],     tw[4][k][0], tw[4][k][1], q)
                    y2 = shoup15_proth122(out[start + k + 2 * s8], tw[2][k][0], tw[2][k][1], q)
                    y3 = shoup15_proth122(out[start + k + 3 * s8], tw[6][k][0], tw[6][k][1], q)
                    y4 = shoup15_proth122(out[start + k + 4 * s8], tw[1][k][0], tw[1][k][1], q)
                    y5 = shoup15_proth122(out[start + k + 5 * s8], tw[5][k][0], tw[5][k][1], q)
                    y6 = shoup15_proth122(out[start + k + 6 * s8], tw[3][k][0], tw[3][k][1], q)
                    y7 = shoup15_proth122(out[start + k + 7 * s8], tw[7][k][0], tw[7][k][1], q)
                # Bias-eliminated DIT layers + 2x2 circulant transpose
                a0, a1 = y0 + y1, y0 + q16 - y1
                a2 = y2 + y3
                a3 = shoup15_proth122(y2 + q4 - y3, iw8_2[0], iw8_2[1], q)
                b0, b1 = y4 + y5, y4 + q4 - y5
                b2 = y6 + y7
                d6 = y6 + q4 - y7
                u0, u2 = a0 + a2, a0 + q12 - a2
                u1, u3 = a1 + a3, a1 - a3
                v4 = b0 + b2
                v6 = shoup15_proth122(b0 + q8 - b2, iw8_2[0], iw8_2[1], q)
                s = shoup15_proth122(b1 + d6, ic_plus[0], ic_plus[1], q)
                t = shoup15_proth122(b1 + q8 - d6, ic_minus[0], ic_minus[1], q)
                v5, v7 = s + t, s + q4 - t
                out[start + k]          = u0 + v4
                out[start + k + s8]     = u1 + v5
                out[start + k + 2 * s8] = u2 + v6
                out[start + k + 3 * s8] = u3 + v7
                out[start + k + 4 * s8] = u0 + q16 - v4
                out[start + k + 5 * s8] = u1 - v5
                out[start + k + 6 * s8] = u2 - v6
                out[start + k + 7 * s8] = u3 - v7
        m = step

    sc, scp = _shoup_pair((pow(n, -1, q) * scale_mul) % q, q)
    scaled = [shoup15_proth122(v, sc, scp, q) for v in out]
    if final_cond_sub:
        return [reduce_4q_to_q(v, q) for v in scaled]
    return scaled


def poly_mul_shoup_r8_modq(
    a: List[int],
    b: List[int],
    n: int,
    q: int,
    g: int,
    prune_a: int = 0,
    prune_b: int = 0,
    final_cond_sub: bool = True,
    scale_extra: int = 1,
) -> List[int]:
    """Full end-to-end cyclic convolution mod q using 11-mul Lazy Radix-8 DIF +
    lazy mont122_proth_mul_lazy ([0, 4q)^2 -> [0, 1.25q)) + INTT (skip_entry_red iff R8-aligned).
    Optional scale_extra (e.g. CRT inv_M_j) is fused into the single INTT exit scaling constant."""
    root_n = pow(g, (q - 1) // n, q)
    fa = ntt_1d_shoup_r8_lazy_dif(a + [0] * (n - len(a)), q, root_n, pruned_top_stages=prune_a)
    fb = ntt_1d_shoup_r8_lazy_dif(b + [0] * (n - len(b)), q, root_n, pruned_top_stages=prune_b)
    fc = [mont122_proth_mul_lazy(fa[i], fb[i], q) for i in range(n)]
    can_skip = n >= 8 and ((n.bit_length() - 1) % 3 == 0)
    return ntt_1d_shoup_r8_lazy_dit(
        fc,
        q,
        root_n,
        scale_mul=((1 << 128) * scale_extra) % q,
        skip_entry_red=can_skip,
        final_cond_sub=final_cond_sub,
    )


def fused_ratmerge_shoup_r8_modq(
    N1: List[int], Dt1: List[int], N2: List[int], Dt2: List[int], n: int, q: int, g: int
) -> Tuple[List[int], List[int]]:
    """Exact fused X-shift constant-1 split rational merge in the bit-reversed 11-mul Lazy Radix-8 DIF domain:
      Dt_out = Dt1 + Dt2 + X * Dt1 * Dt2
      N_out  = N1 + N2 + X * (N1 * Dt2 + N2 * Dt1)
    Uses pruned top-1 fwds + 3 mont122_lazy + 4 shoup15 + 2 red6_pm (190 literal insns <= 210 Ir)."""
    root_n = pow(g, (q - 1) // n, q)
    log_n = n.bit_length() - 1
    d_j = _dj_of(q)
    r_inv_pair = _shoup_pair(pow(1 << 128, -1, q), q)

    fN1 = ntt_1d_shoup_r8_lazy_dif(N1 + [0] * (n - len(N1)), q, root_n, pruned_top_stages=1)
    fD1 = ntt_1d_shoup_r8_lazy_dif(Dt1 + [0] * (n - len(Dt1)), q, root_n, pruned_top_stages=1)
    fN2 = ntt_1d_shoup_r8_lazy_dif(N2 + [0] * (n - len(N2)), q, root_n, pruned_top_stages=1)
    fD2 = ntt_1d_shoup_r8_lazy_dif(Dt2 + [0] * (n - len(Dt2)), q, root_n, pruned_top_stages=1)

    fD_out = [0] * n
    fN_out = [0] * n
    for idx in range(n):
        k, t = 0, idx
        for _ in range(log_n):
            k = (k << 1) | (t & 1)
            t >>= 1
        wk, wkp = _shoup_pair(pow(root_n, k, q), q)
        pDD = mont122_proth_mul_lazy(fD1[idx], fD2[idx], q)
        xDD = shoup15_proth122(pDD, wk, wkp, q)
        sumD = shoup15_proth122(fD1[idx] + fD2[idx], r_inv_pair[0], r_inv_pair[1], q)
        fD_out[idx] = red6_pm_proth122(xDD + sumD, d_j, q)

        pND1 = mont122_proth_mul_lazy(fN1[idx], fD2[idx], q)
        pND2 = mont122_proth_mul_lazy(fN2[idx], fD1[idx], q)
        xND = shoup15_proth122(pND1 + pND2, wk, wkp, q)
        sumN = shoup15_proth122(fN1[idx] + fN2[idx], r_inv_pair[0], r_inv_pair[1], q)
        fN_out[idx] = red6_pm_proth122(xND + sumN, d_j, q)

    R_mod_q = (1 << 128) % q
    can_skip_d = log_n >= 3 and (log_n % 3 == 0)
    D_out = ntt_1d_shoup_r8_lazy_dit(fD_out, q, root_n, scale_mul=R_mod_q, skip_entry_red=can_skip_d, final_cond_sub=True)
    N_out = ntt_1d_shoup_r8_lazy_dit(fN_out, q, root_n, scale_mul=R_mod_q, skip_entry_red=False, final_cond_sub=True)
    return N_out, D_out


# =============================================================================
# 3. Normal-Domain 3x128b Fused fwd_modq7 & Direct Explicit CRT7 (ZERO % p)
# =============================================================================
def garner_crt7_mod_p(residues: List[int]) -> int:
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
    inv_M_j_wp = [(inv_M_j[j] << 128) // qs[j] for j in range(7)]
    r_mont2 = 1 << 128
    C_limbs = [
        [(((M_j[j] * r_mont2) % BLS_P) >> (64 * i)) & MASK64 for i in range(6)]
        for j in range(7)
    ]
    # Support direct preweighted unreduced u_j in [0, 7*q_j)^7 (where inv_M_j is fused into INTT exit scaling):
    # sum(u_j/q_j) < 49 -> k_exact in [0, 48] (table size 56 covers 0..55 with safety margin).
    Mk_limbs = [
        [((((-k * Q) * r_mont2) % BLS_P) >> (64 * i)) & MASK64 for i in range(6)]
        for k in range(56)
    ]
    # 121/128/128/4-bit normal-domain split: x = c0 + c1*2^121 + c2*2^249 + c3*2^377
    # Multiply by 2^128 mod q_j: S = (c0<<128) + c1*w1 + c2*w2 + c3*w3 < 2^252 -> 2-step Proth Mont -> [0, 3.501*q_j)
    fwd_w_fast = []
    for q in qs:
        w1 = pow(2, 249, q)
        w2 = pow(2, 377, q)
        w3 = pow(2, 505, q)
        fwd_w_fast.append((w1, w2, w3))
    return qs, inv_M_j, inv_M_j_wp, C_limbs, Mk_limbs, fwd_w_fast


_EXPLICIT_CRT7 = _build_explicit_crt7_tables()
EXPLICIT_CRT7_INV_M_J: Tuple[int, ...] = tuple(_EXPLICIT_CRT7[1])


def fwd_modq7_normal_limbs(x: int) -> List[int]:
    """Exact 433-insn ARMv8.0-A Fp -> 7x normal-domain Proth-122 residues in [0, 3.501*q_j) < [0, 4*q_j) (ZERO % q_j):
    121/128/128/4-bit split: S = (c0 << 128) + c1*w1 + c2*w2 + c3*w3 < 2^252 (only 2 2x2 muls/prime) + 2-step Proth Mont."""
    qs, _, _, _, _, fwd_w_fast = _EXPLICIT_CRT7
    c0 = x & MASK121
    c1 = (x >> 121) & MASK128
    c2 = (x >> 249) & MASK128
    c3 = x >> 377
    if c3 >= 16:
        raise ValueError("fwd_modq7 input >= 2^381")
    out: List[int] = []
    for q, (w1, w2, w3) in zip(qs, fwd_w_fast):
        S = (c0 << 128) + c1 * w1 + c2 * w2 + c3 * w3
        if S >= (1 << 252):
            raise ValueError("fwd_modq7 S bound >= 2^252 violated")
        m0 = (-S) & MASK64
        S1 = (S + m0 * q) >> 64
        m1 = (-S1) & MASK64
        t = (S1 + m1 * q) >> 64
        if not (0 <= t < 4 * q):
            raise ValueError("fwd_modq7_normal output range violated")
        out.append(t)
    return out


def explicit_crt7_preweighted_mod_p(u: List[int], return_k: bool = False):
    """Exact 514-insn ARMv8.0-A Direct Explicit CRT7 accepting PREWEIGHTED unreduced u_j in [0, 7*q_j)^7 directly
    (with inv_M_j fused into INTT exit scaling (N^{-1} R * inv_M_j) mod q_j; ZERO shoup15 inside CRT7!):
      - Direct input domain u_j in [0, 7*q_j) (covering [0, 3.5*q_j) INTT exits and [0, 7*q_j) 2-limb overlap-adds)
      - 8-insn mul-free k_est = (sum_{j=0}^6 (u_j >> 64) + 2^55) >> 58 (exact in [0, 48] since q_j = 2^122 - d_j*2^85 + 1
        and X/Q < 2^-12.598)
      - 8-limb accumulation A = M_k + sum u_j*C_j < 2^509 < 2^512 + 2-step CIOS Montgomery reduction mod BLS_P
        (< 1.77*p < 2*p) + branchless '-p' (ZERO Garner loop, ZERO '% q_j', ZERO '% BLS_P')."""
    qs, _, _, C_limbs, Mk_limbs, _ = _EXPLICIT_CRT7
    if len(u) != 7:
        raise ValueError("Explicit CRT7 expects 7 preweighted residues")
    hi_sum = 1 << 55
    for j in range(7):
        uj = u[j]
        if not (0 <= uj < 7 * qs[j]):
            raise ValueError(f"Explicit CRT7 preweighted input u[{j}] outside [0, 7*q_j)")
        hi_sum += uj >> 64
    k_est = hi_sum >> 58
    if not (0 <= k_est < len(Mk_limbs)):
        raise ValueError(f"Explicit CRT7 quotient k={k_est} out of range")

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
    return (res, k_est) if return_k else res


def poly_mul_crt7_1d(a: List[int], b: List[int], n: int, prune_a: int = 0, prune_b: int = 0) -> List[int]:
    """Direct 1D length-n cyclic convolution over F_p[X] via normal-domain fwd_modq7 +
    11-mul Lazy Radix-8 Proth-Shoup DIF/DIT NTT (fusing inv_M_j into INTT exit scaling, zero INTT cond-sub!)
    + direct preweighted [0, 7q)^7 Explicit CRT7."""
    a_r7 = [fwd_modq7_normal_limbs(x % BLS_P) for x in a] + [[0] * 7 for _ in range(n - len(a))]
    b_r7 = [fwd_modq7_normal_limbs(x % BLS_P) for x in b] + [[0] * 7 for _ in range(n - len(b))]
    per_prime = []
    for p_i, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
        ap = [a_r7[k][p_i] for k in range(n)]
        bp = [b_r7[k][p_i] for k in range(n)]
        per_prime.append(
            poly_mul_shoup_r8_modq(
                ap,
                bp,
                n,
                q,
                g,
                prune_a=prune_a,
                prune_b=prune_b,
                final_cond_sub=False,
                scale_extra=EXPLICIT_CRT7_INV_M_J[p_i],
            )
        )
    return [explicit_crt7_preweighted_mod_p([per_prime[p_i][i] for p_i in range(7)]) for i in range(n)]


# =============================================================================
# 4. Main CRT7, 11-Mul Proth-Shoup R8 NTT, Optimized Newton & Multi-Chunk Suite
# =============================================================================
def verify_crt7_and_1d_ntt(quick: bool = True) -> Dict:
    rng = random.Random(20261216)

    # 1. Exact 15-insn shoup15 & 6-insn red6_pm verification across ALL 7 Proth-2^85 primes
    shoup_tests = 0
    shoup_max_ratio = 0.0
    red6_max_ratio = 0.0
    for _, q, _ in CERTIFIED_CRT7_PRIMES:
        d_j = _dj_of(q)
        w_vals = [0, 1, 2, q - 1, q >> 1] + [rng.randrange(q) for _ in range(4 if quick else 10)]
        x_vals_red6 = [0, 1, q - 1, q, (1 << 122) - 1, 1 << 122, 1 << 127, (1 << 128) - 1] + [
            rng.randrange(1 << 128) for _ in range(6 if quick else 16)
        ]
        for x in x_vals_red6:
            rr = red6_pm_proth122(x, d_j, q)
            if rr % q != x % q or 100000 * rr >= 100001 * q:
                raise ValueError("red6_pm mismatch or >= 1.00001*q")
            if rr / q > red6_max_ratio:
                red6_max_ratio = rr / q
            if reduce_4q_to_q(rr, q) != x % q:
                raise ValueError("reduce_4q_to_q mismatch")
        x_vals = [0, 1, q - 1, q, 16 * q - 1, 32 * q - 1] + [rng.randrange(32 * q) for _ in range(6 if quick else 16)]
        R_lo = ((1 << 250) // q) - (1 << 128)
        if not (0 <= R_lo < (1 << 101)):
            raise ValueError("Barrett-129 R_lo out of 101-bit bound")
        for w in w_vals:
            wp = (w << 128) // q
            if shoup_wp_barrett129(w, q, R_lo) != wp:
                raise ValueError("shoup_wp_barrett129 mismatch")
            for x in x_vals:
                r = shoup15_proth122(x, w, wp, q)
                if r % q != (x * w) % q or 2 * r >= 7 * q:
                    raise ValueError("shoup15 mismatch or >= 3.5*q")
                if r / q > shoup_max_ratio:
                    shoup_max_ratio = r / q
                shoup_tests += 1

    # 2. Exact & Lazy [0, 8q)x[0, q) AND extremal [0, 4q)^2 (incl. (4q-3, 4q-5) & (4q-1, 4q-1)) Proth-122 Mont checks
    boundary_pairs = 0
    lazy_pairs = 0
    for _, q, _ in CERTIFIED_CRT7_PRIMES:
        r_inv = pow(1 << 128, -1, q)
        for a in (0, 1, q - 1, q, 2 * q - 1, 4 * q - 5, 4 * q - 3, 4 * q - 1):
            for b in (0, 1, q - 1, 2 * q - 1, 4 * q - 5, 4 * q - 3, 4 * q - 1):
                got = mont122_proth_mul_lazy(a, b, q)
                if not (got < (5 * q) // 4 and got % q == (a * b * r_inv) % q):
                    raise ValueError("Lazy [0,4q)^2 Proth-122 Mont mismatch")
                lazy_pairs += 1
        for a in (0, 1, q - 1, 4 * q - 1, 8 * q - 1):
            for b in (0, 1, q >> 1, q - 1):
                got = mont122_proth_mul_exact(a, b, q)
                if got != (a * b * r_inv) % q:
                    raise ValueError("Exact [0,8q)x[0,q) Proth-122 Mont mismatch")
                boundary_pairs += 1

    # 3. Executable 11-mul Lazy Radix-8 DIF + DIT (incl. pruned top 1/2/3 & INTT m=1 skip) & fused X-shift ratmerge
    q0 = CERTIFIED_CRT7_PRIMES[0][1]
    g0 = CERTIFIED_CRT7_PRIMES[0][2]
    r8_sizes = (16, 32, 64, 128) if quick else (16, 32, 64, 128, 256, 512)
    for n_sz in r8_sizes:
        va = [rng.randrange(4 * q0) for _ in range(n_sz)]
        vb = [rng.randrange(4 * q0) for _ in range(n_sz)]
        got_c = poly_mul_shoup_r8_modq(va, vb, n_sz, q0, g0)
        exp_c = [0] * n_sz
        for i in range(n_sz):
            for j in range(n_sz):
                exp_c[(i + j) % n_sz] = (exp_c[(i + j) % n_sz] + va[i] * vb[j]) % q0
        if got_c != exp_c:
            raise ValueError(f"11-mul Lazy Radix-8 DIF/DIT cyclic conv mismatch at N={n_sz}")
    # Verify skip_entry_red rejects non-R8-aligned transform lengths (e.g. N=32, log_n=5 % 3 == 2)
    try:
        ntt_1d_shoup_r8_lazy_dit([0] * 32, q0, pow(g0, (q0 - 1) // 32, q0), skip_entry_red=True)
        raise ValueError("Expected skip_entry_red=True at N=32 to raise ValueError")
    except ValueError as exc:
        if "R8-aligned" not in str(exc):
            raise
    # Verify pruned top-1, top-2, top-3 zero-padded forward DIF match unpruned DIF bit-for-bit!
    for p_top in (1, 2, 3):
        n_pr = 64
        nz = n_pr >> p_top
        v_pad = [rng.randrange(4 * q0) for _ in range(nz)] + [0] * (n_pr - nz)
        rn = pow(g0, (q0 - 1) // n_pr, q0)
        f_unpruned = [x % q0 for x in ntt_1d_shoup_r8_lazy_dif(v_pad, q0, rn, pruned_top_stages=0)]
        f_pruned = [x % q0 for x in ntt_1d_shoup_r8_lazy_dif(v_pad, q0, rn, pruned_top_stages=p_top)]
        if f_unpruned != f_pruned:
            raise ValueError(f"Pruned top-{p_top} forward DIF mismatch")

    for n_rm in (32, 64):
        deg_h = n_rm // 2 - 2
        N1 = [rng.randrange(4 * q0) for _ in range(deg_h)]
        D1 = [rng.randrange(4 * q0) for _ in range(deg_h)]
        N2 = [rng.randrange(4 * q0) for _ in range(deg_h)]
        D2 = [rng.randrange(4 * q0) for _ in range(deg_h)]
        got_N, got_D = fused_ratmerge_shoup_r8_modq(N1, D1, N2, D2, n_rm, q0, g0)
        exp_D = [0] * n_rm
        exp_N = [0] * n_rm
        for i in range(deg_h):
            exp_D[i] = (exp_D[i] + D1[i] + D2[i]) % q0
            exp_N[i] = (exp_N[i] + N1[i] + N2[i]) % q0
            for j in range(deg_h):
                exp_D[i + j + 1] = (exp_D[i + j + 1] + D1[i] * D2[j]) % q0
                exp_N[i + j + 1] = (exp_N[i + j + 1] + N1[i] * D2[j] + N2[i] * D1[j]) % q0
        if got_N != exp_N or got_D != exp_D:
            raise ValueError(f"Fused X-shift Shoup R8 ratmerge mismatch at N={n_rm}")

    # 4. Direct 1D linear & cyclic CRT7 NTT (via 11-mul Lazy Radix-8 + [0, 7q)^7 Explicit CRT7) vs schoolbook mod BLS_P
    m_deg = 16 if quick else 32
    A = [rng.randrange(BLS_P) for _ in range(m_deg)]
    B = [rng.randrange(BLS_P) for _ in range(m_deg)]
    lin_exp = [0] * (2 * m_deg)
    for i in range(m_deg):
        for j in range(m_deg):
            lin_exp[i + j] = (lin_exp[i + j] + A[i] * B[j]) % BLS_P
    if poly_mul_crt7_1d(A, B, 2 * m_deg, prune_a=1, prune_b=1) != lin_exp:
        raise ValueError("1D linear CRT7 polynomial multiplication mismatch")
    cyc_exp = [0] * m_deg
    for i in range(m_deg):
        for j in range(m_deg):
            cyc_exp[(i + j) % m_deg] = (cyc_exp[(i + j) % m_deg] + A[i] * B[j]) % BLS_P
    if poly_mul_crt7_1d(A, B, m_deg) != cyc_exp:
        raise ValueError("1D cyclic CRT7 polynomial multiplication mismatch")

    # 5. Optimized Newton Inversion: Step-2 reuse up to B + B -> 2B -> 4B -> 7B doubling via length-B cyclic wrap
    #    + c=5 chunks I_0..I_4 + Multi-Chunk Overlap-Add (os=8, c=5) with [0,7q) pure add & length-B cyclic Step-2 wrap!
    B_nw = 8
    D_deg_nw = 6  # D_deg + 1 = 7 < B_nw = 8
    os_nw = 8
    S1_nw = (os_nw - 1) * B_nw  # 56
    ring_nw = os_nw * B_nw      # 64
    c_nw = 5
    D_nw = [1] + [rng.randrange(BLS_P) for _ in range(D_deg_nw)]
    I_truth = [1]
    for k in range(1, c_nw * S1_nw):
        acc = 0
        for j in range(1, min(k, D_deg_nw) + 1):
            acc = (acc + D_nw[j] * I_truth[k - j]) % BLS_P
        I_truth.append((-acc) % BLS_P)

    def fold_mod_xb_minus_1(poly: List[int], B_len: int) -> List[int]:
        out_f = [0] * B_len
        for idx_f, val_f in enumerate(poly):
            out_f[idx_f % B_len] = (out_f[idx_f % B_len] + val_f) % BLS_P
        return out_f

    # (a) Doubling n = 1 -> 2 -> 4 -> B_nw = 8 reusing NTT_{2n}(I_n) from Step 1 inside Step 2!
    I_cur = [1]
    n_step = 1
    while n_step < B_nw:
        n2 = 2 * n_step
        D_2n = [D_nw[k] if k < len(D_nw) else 0 for k in range(n2)]
        I_r7 = [fwd_modq7_normal_limbs(x) for x in I_cur] + [[0] * 7 for _ in range(n2 - n_step)]
        D_r7 = [fwd_modq7_normal_limbs(x) for x in D_2n]
        I_hat_7 = []
        s1_per_p = []
        can_skip_nw = n2 >= 8 and ((n2.bit_length() - 1) % 3 == 0)
        for p_i, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
            rn = pow(g, (q - 1) // n2, q)
            Ih = ntt_1d_shoup_r8_lazy_dif([I_r7[k][p_i] for k in range(n2)], q, rn, pruned_top_stages=1)
            Dh = ntt_1d_shoup_r8_lazy_dif([D_r7[k][p_i] for k in range(n2)], q, rn)
            I_hat_7.append(Ih)
            prod_s1 = [mont122_proth_mul_lazy(Ih[k], Dh[k], q) for k in range(n2)]
            sc_pw = ((1 << 128) * EXPLICIT_CRT7_INV_M_J[p_i]) % q
            s1_per_p.append(ntt_1d_shoup_r8_lazy_dit(prod_s1, q, rn, scale_mul=sc_pw, skip_entry_red=can_skip_nw, final_cond_sub=False))
        H1 = [explicit_crt7_preweighted_mod_p([s1_per_p[p_i][n_step + k] for p_i in range(7)]) for k in range(n_step)]
        H1_r7 = [fwd_modq7_normal_limbs(x) for x in H1] + [[0] * 7 for _ in range(n2 - n_step)]
        s2_per_p = []
        for p_i, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
            rn = pow(g, (q - 1) // n2, q)
            H1h = ntt_1d_shoup_r8_lazy_dif([H1_r7[k][p_i] for k in range(n2)], q, rn, pruned_top_stages=1)
            prod_s2 = [mont122_proth_mul_lazy(I_hat_7[p_i][k], H1h[k], q) for k in range(n2)]
            sc_pw = ((1 << 128) * EXPLICIT_CRT7_INV_M_J[p_i]) % q
            s2_per_p.append(ntt_1d_shoup_r8_lazy_dit(prod_s2, q, rn, scale_mul=sc_pw, skip_entry_red=can_skip_nw, final_cond_sub=False))
        I_hi = [(-explicit_crt7_preweighted_mod_p([s2_per_p[p_i][k] for p_i in range(7)])) % BLS_P for k in range(n_step)]
        I_cur = I_cur + I_hi
        n_step = n2
    if I_cur != I_truth[:B_nw]:
        raise ValueError("Optimized Newton Step-2 I_n_hat reuse doubling mismatch")

    # (b) B -> 2B -> 4B -> 7B doubling via exact length-B cyclic wraps!
    # b1: B -> 2B
    w_b1 = poly_mul_crt7_1d(I_cur, D_nw, B_nw)
    R_1 = [((1 if j == 0 else 0) - w_b1[j]) % BLS_P for j in range(D_deg_nw)]
    I_2B = I_cur + poly_mul_crt7_1d(I_cur, R_1, 2 * B_nw, prune_a=1, prune_b=1)[:B_nw]
    # b2: 2B -> 4B
    w_b2 = poly_mul_crt7_1d(fold_mod_xb_minus_1(I_2B, B_nw), D_nw, B_nw)
    R_2 = [((1 if j == 0 else 0) - w_b2[j]) % BLS_P for j in range(D_deg_nw)]
    I_4B = I_2B + poly_mul_crt7_1d(I_2B, R_2, 4 * B_nw, prune_a=1, prune_b=2)[: 2 * B_nw]
    # b3: 4B -> 7B (I_{3B} * R_4 mod X^{3B}, exact degree < 4B fits length-4B NTT!)
    w_b4 = poly_mul_crt7_1d(fold_mod_xb_minus_1(I_4B, B_nw), D_nw, B_nw)
    R_4 = [((1 if j == 0 else 0) - w_b4[j]) % BLS_P for j in range(D_deg_nw)]
    I_0 = I_4B + poly_mul_crt7_1d(I_4B[: 3 * B_nw], R_4, 4 * B_nw, prune_a=0, prune_b=2)[: 3 * B_nw]
    if I_0 != I_truth[:S1_nw]:
        raise ValueError("Optimized Newton B->2B->4B->7B length-B cyclic wrap mismatch")

    # (c) Extend I_0 -> I_1 .. I_4 (c_chunks = 5) via length-B cyclic wraps + pruned top-3 8B fwds!
    I_chunks = [I_0]
    R_ext_prev = [1] + [0] * (D_deg_nw - 1)
    for _ in range(1, c_nw):
        w_ext = poly_mul_crt7_1d(fold_mod_xb_minus_1(I_chunks[-1], B_nw), D_nw, B_nw)
        R_ext = [(R_ext_prev[j] - w_ext[j]) % BLS_P for j in range(D_deg_nw)]
        I_chunks.append(poly_mul_crt7_1d(R_ext, I_0, ring_nw, prune_a=3, prune_b=0)[:S1_nw])
        R_ext_prev = R_ext
    if [c for ch in I_chunks for c in ch] != I_truth:
        raise ValueError("Newton c_chunks=5 length-B cyclic extension I_0..I_4 mismatch")

    # Stream 2 outer blocks using pure 2-limb unreduced [0, 3.5q)+[0, 3.5q) -> [0, 7q) overlap-add + length-B cyclic Step-2 wrap!
    N_nw = [rng.randrange(BLS_P) for _ in range(D_deg_nw)]
    tot_out = 2 * c_nw * S1_nw
    I_full = list(I_truth)
    for k in range(len(I_full), tot_out):
        acc = 0
        for j in range(1, min(k, D_deg_nw) + 1):
            acc = (acc + D_nw[j] * I_full[k - j]) % BLS_P
        I_full.append((-acc) % BLS_P)
    S_truth = [sum(N_nw[j] * I_full[k - j] for j in range(min(k + 1, D_deg_nw))) % BLS_P for k in range(tot_out)]

    R_cur = list(N_nw)
    got_mc: List[int] = []
    I_ch_hat = []
    for ch in I_chunks:
        ch_r7 = [fwd_modq7_normal_limbs(x) for x in ch] + [[0] * 7 for _ in range(ring_nw - S1_nw)]
        I_ch_hat.append([
            ntt_1d_shoup_r8_lazy_dif([ch_r7[k][p_i] for k in range(ring_nw)], q, pow(g, (q - 1) // ring_nw, q))
            for p_i, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES)
        ])
    for _ in range(2):
        Rc_r7 = [fwd_modq7_normal_limbs(x) for x in R_cur] + [[0] * 7 for _ in range(ring_nw - len(R_cur))]
        R_hat = [
            ntt_1d_shoup_r8_lazy_dif(
                [Rc_r7[k][p_i] for k in range(ring_nw)], q, pow(g, (q - 1) // ring_nw, q), pruned_top_stages=3
            )
            for p_i, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES)
        ]
        prev_hi = [[0] * B_nw for _ in range(7)]
        block_fold = [0] * B_nw
        for ch_i in range(c_nw):
            per_p = []
            for p_i, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
                rn = pow(g, (q - 1) // ring_nw, q)
                pw = [mont122_proth_mul_lazy(R_hat[p_i][k], I_ch_hat[ch_i][p_i][k], q) for k in range(ring_nw)]
                # Fused inv_M_j into INTT exit scaling & zero final_cond_sub -> preweighted outputs in [0, 3.5*q)!
                sc_pw = ((1 << 128) * EXPLICIT_CRT7_INV_M_J[p_i]) % q
                prod_q = ntt_1d_shoup_r8_lazy_dit(
                    pw, q, rn, scale_mul=sc_pw, skip_entry_red=True, final_cond_sub=False
                )
                # Pure 2-limb preweighted overlap-add (ZERO % q, ZERO shoup15): [0, 3.5*q) + [0, 3.5*q) -> [0, 7*q)!
                comb = [prod_q[k] + (prev_hi[p_i][k] if k < B_nw else 0) for k in range(S1_nw)]
                prev_hi[p_i] = prod_q[S1_nw : S1_nw + B_nw]
                per_p.append(comb)
            chunk_fp = [explicit_crt7_preweighted_mod_p([per_p[p_i][k] for p_i in range(7)]) for k in range(S1_nw)]
            got_mc.extend(chunk_fp)
            for idx_k, val_k in enumerate(chunk_fp):
                block_fold[idx_k % B_nw] = (block_fold[idx_k % B_nw] + val_k) % BLS_P
        # Length-B cyclic Step-2 wrap: R_{t+1} = (R_t - (F_t mod (X^B-1)) * D) mod (X^B-1)!
        wprod = poly_mul_crt7_1d(block_fold, D_nw, B_nw)
        R_cur = [(R_cur[j] - wprod[j]) % BLS_P for j in range(D_deg_nw)]
    if got_mc != S_truth:
        raise ValueError("Multi-chunk overlap-add (os=8, c=5) length-B cyclic streaming mismatch")

    # 6. P167_Proth 3-limb Mont + 2-stage hash, [0, 7q)^7 Direct Explicit CRT7 at X_max-1, and 433-insn fwd_modq7 check
    r167_inv = pow(1 << 192, -1, P167_PRIME)
    for a in (0, 1, P167_PRIME - 1, (1 << 128) + 7, P167_PRIME >> 1):
        for b in (0, 1, P167_PRIME - 1, (1 << 128) - 1):
            if mont167_proth_mul_exact(a, b) != (a * b * r167_inv) % P167_PRIME:
                raise ValueError("P167_Proth 3-limb Montgomery mismatch")
    a_t_l = [sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX) for _ in range(3)]
    c_t_l = [sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX) for _ in range(8)]
    if any(v is None for v in a_t_l) or any(v is None for v in c_t_l):
        raise ValueError("Bounded P167 sampler aborted unexpectedly")
    a_t = (a_t_l[0], a_t_l[1], a_t_l[2])
    c_t = tuple(c_t_l)
    # Explicitly verify full-field [0, P167_PRIME) support (incl. zero coefficients) and bounded rejection abort!
    if sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX, force_reject=True) is not None:
        raise ValueError("Bounded rejection sampler failed to abort after R_max rejections")
    if sample_uniform_bounded(rng, BLS_P, BLS_P.bit_length(), nonzero=True, r_max=SAMPLER_R_MAX, force_reject=True) is not None:
        raise ValueError("Nonzero bounded rejection sampler failed to abort after R_max rejections")
    a_zero = (0, 0, 0)
    c_zero = (0,) * 8
    a_bnd = (0, 1, P167_PRIME - 1)
    c_bnd = (0, 1, 0, P167_PRIME - 1, 0, 0, 1, P167_PRIME - 1)
    for y_t in (0, 1, BLS_P - 1, (1 << 128) - 1, (1 << 256) - 1):
        if hash_p167_2stage(y_t, a_zero, c_zero) != 0:
            raise ValueError("hash_p167_2stage all-zero coefficients did not evaluate to 0")
        y0, y1, y2 = y_t & MASK128, (y_t >> 128) & MASK128, y_t >> 256
        for av, cv in ((a_bnd, c_bnd), (a_t, c_t)):
            hv = (y0 * av[0] + y1 * av[1] + y2 * av[2]) % P167_PRIME
            exp_kv = sum(cv[t] * pow(hv, t, P167_PRIME) for t in range(8)) % P167_PRIME
            kv = hash_p167_2stage(y_t, av, cv)
            if kv != exp_kv or not (0 <= kv < P167_PRIME):
                raise ValueError("hash_p167_2stage full-field mismatch")

    X_max = 2 * (1 << 79) * (BLS_P - 1) ** 2
    qs_all = [q for _, q, _ in CERTIFIED_CRT7_PRIMES]
    Q_all = 1
    for q in qs_all:
        Q_all *= q
    M_j_all = [Q_all // q for q in qs_all]
    # Construct extremal X_48 < X_max whose preweighted [0, 7*q_j)^7 residues achieve the exact maximum k_est = 48!
    P6 = 1
    for q in qs_all[:6]:
        P6 *= q
    X_48 = 0
    for j in range(6):
        mj6 = P6 // qs_all[j]
        X_48 = (X_48 + ((-M_j_all[j]) % qs_all[j]) * mj6 * pow(mj6, -1, qs_all[j])) % P6
    if not (0 <= X_48 < X_max):
        raise ValueError("Extremal X_48 exceeded X_max")
    # Explicitly test advertised boundary u_j = 6*q_j (X = 0 -> exact k_est = 42) and X_48 (exact k_est = 48)!
    got42, k42 = explicit_crt7_preweighted_mod_p([6 * q for q in qs_all], return_k=True)
    if got42 != 0 or k42 != 42:
        raise ValueError(f"Direct CRT7 boundary u_j=6*q_j mismatch: got={got42}, k_est={k42}")
    max_k_tested = k42
    for X_val in (0, 1, BLS_P - 1, BLS_P, X_48, X_max - 1, rng.randrange(X_max)):
        # Test direct preweighted canonical [0, q_j), extremal +6*q_j ([6*q_j, 7*q_j)), and random [0, 7*q_j) directly!
        u_canon = [(X_val * EXPLICIT_CRT7_INV_M_J[j]) % qs_all[j] for j in range(7)]
        u_unred6 = [u_canon[j] + 6 * qs_all[j] for j in range(7)]
        u_unred_rnd = [u_canon[j] + rng.randrange(7) * qs_all[j] for j in range(7)]
        for u7 in (u_canon, u_unred6, u_unred_rnd):
            got_p, k_est_v = explicit_crt7_preweighted_mod_p(u7, return_k=True)
            k_ex = (sum(u7[j] * M_j_all[j] for j in range(7)) - X_val) // Q_all
            if k_est_v != k_ex or got_p != X_val % BLS_P:
                raise ValueError(f"Direct preweighted CRT7 [0, 7q)^7 mismatch (k_est={k_est_v}, k_ex={k_ex})")
            if k_est_v > max_k_tested:
                max_k_tested = k_est_v
        if garner_crt7_mod_p([X_val % q for q in qs_all]) != X_val % BLS_P:
            raise ValueError("Garner CRT7 mismatch")
    if max_k_tested != 48:
        raise ValueError(f"Direct preweighted CRT7 extremal test failed to reach k_est=48 (got {max_k_tested})")
    try:
        explicit_crt7_preweighted_mod_p([7 * qs_all[0]] + [0] * 6)
        raise ValueError("Expected u_0 = 7*q_0 to be rejected")
    except ValueError as exc:
        if "[0, 7*q_j)" not in str(exc):
            raise

    for xv in [0, 1, BLS_P - 1, (1 << 121) - 1, (1 << 128) - 1, (1 << 249) - 1, (1 << 256) - 1] + [
        rng.randrange(BLS_P) for _ in range(24)
    ]:
        got_n = fwd_modq7_normal_limbs(xv)
        for j, q in enumerate(qs_all):
            if not (0 <= got_n[j] < 4 * q and got_n[j] % q == xv % q):
                raise ValueError("fwd_modq7_normal_limbs mismatch")

    return {
        "shoup15_tests": shoup_tests,
        "shoup15_max_r_over_q": round(shoup_max_ratio, 6),
        "red6_pm_max_r_over_q_ub": round(red6_max_ratio + 1e-6, 6),
        "shoup15_and_red6_pm_exact": True,
        "radix8_lazy_dif_dit_sizes": list(r8_sizes),
        "radix8_lazy_dif_dit_exact": True,
        "pruned_fwd_and_skip1_intt_exact": True,
        "fused_ratmerge_shoup_r8_exact": True,
        "opt_newton_step2_reuse_and_ext_exact": True,
        "multichunk_overlap_add_os8_c5_exact": True,
        "length_B_cyclic_wrap_exact": True,
        "mont122_boundary_pairs": boundary_pairs,
        "mont122_lazy_pairs": lazy_pairs,
        "explicit_crt7_unreduced_7q_exact": True,
        "explicit_crt7_max_k_tested": max_k_tested,
        "explicit_crt7_mont2_limbs_exact": True,
        "explicit_crt7_exact": True,
        "fwd_modq7_normal_limbs_exact": True,
        "p167_mont_and_hash_exact": True,
        "bounded_sampler_and_zero_hash_exact": True,
        "ntt_1d_degree_m": m_deg,
        "linear_crt7_exact": True,
        "cyclic_crt7_exact": True,
    }


# =============================================================================
# 5. Shared 72-Word GT Serialization, Radix Sort, & Word-71..0 Binary Search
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
    for p in range(n_words * 4):
        w_idx = p >> 2
        shift = (p & 3) * 16
        buckets: Dict[int, List[Tuple[List[int], object]]] = {}
        for rec in arr:
            d = (rec[0][w_idx] >> shift) & MASK16
            buckets.setdefault(d, []).append(rec)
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



_MASK167 = (1 << 167) - 1
_MASK88 = (1 << 88) - 1


def pack_rec32(key167: int, idx_u88: int, valid1: int = 1) -> Tuple[int, int, int, int]:
    """Pack production 32-byte record into 4 aligned 64-bit words:
    bits 0..166 = 167-bit P167 key, bits 167..254 = 88-bit biased idx_u, bit 255 = valid."""
    if not (0 <= key167 < (1 << 167) and 0 <= idx_u88 < (1 << 88) and valid1 in (0, 1)):
        raise ValueError("32B record field out of bit-width bounds")
    packed = key167 | (idx_u88 << 167) | (valid1 << 255)
    return (
        packed & MASK64,
        (packed >> 64) & MASK64,
        (packed >> 128) & MASK64,
        (packed >> 192) & MASK64,
    )


def unpack_rec32(rec: Tuple[int, int, int, int]) -> Tuple[int, int, int]:
    """Unpack 4-word 32B record into (key167, idx_u88, valid1)."""
    packed = rec[0] | (rec[1] << 64) | (rec[2] << 128) | (rec[3] << 192)
    return packed & _MASK167, (packed >> 167) & _MASK88, (packed >> 255) & 1


def lsd_radix16_rec32_rem(
    records: List[Tuple[int, int, int, int]], dest_bits: int = 48
) -> Tuple[List[Tuple[int, int, int, int]], int]:
    """Exact 16-bit LSD radix sort on packed 4-word 32B records over the remaining
    (167 - dest_bits) upper key bits above the routed destination bits.
    For production H(6, 256) (dest_bits = 48), 167 - 48 = 119 bits -> exactly 8 passes."""
    rem_bits = 167 - dest_bits
    n_passes = (rem_bits + 15) // 16
    rem_mask = (1 << rem_bits) - 1
    arr = list(records)
    passes_run = 0
    for p_idx in range(n_passes):
        shift = p_idx * 16
        buckets: Dict[int, List[Tuple[int, int, int, int]]] = {}
        for rec in arr:
            packed = rec[0] | (rec[1] << 64) | (rec[2] << 128) | (rec[3] << 192)
            rem_key = ((packed & _MASK167) >> dest_bits) & rem_mask
            d = (rem_key >> shift) & MASK16
            buckets.setdefault(d, []).append(rec)
        out: List[Tuple[int, int, int, int]] = []
        for d in sorted(buckets):
            out.extend(buckets[d])
        arr = out
        passes_run += 1
    return arr, passes_run


def verify_radix_bsearch_and_merge() -> Dict:
    rng = random.Random(20261216)
    recs_608 = [(fp_vec12_to_words72([rng.randrange(BLS_P) for _ in range(12)]), idx) for idx in range(24)]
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

    # Exercise exact packed 32-byte (4-word: 167b key + 88b idx_u + 1b valid) production layout
    # on records co-located on one H(6, 256) destination node (shared low 48 bits -> exact 8 passes on upper 119 bits)!
    dest_u48 = 0xABCDEF012345
    dup_rem119 = (0x5A5A5A5A5A5A5A5A << 55) | 0x123456789ABCD
    dup_key167 = ((dup_rem119 & ((1 << 119) - 1)) << 48) | dest_u48
    list_a_32 = [
        pack_rec32(dup_key167, (1 << 87) | 10, 1),
        pack_rec32(dup_key167, 3, 1),
        pack_rec32(dup_key167, 25, 1),
    ] + [
        pack_rec32((rng.randrange(1 << 119) << 48) | dest_u48, 100 + i, 1) for i in range(12)
    ]
    list_b_32 = [
        pack_rec32(dup_key167, (1 << 87) | 40, 1),
        pack_rec32(dup_key167, 7, 1),
    ] + [
        pack_rec32((rng.randrange(1 << 119) << 48) | dest_u48, 200 + i, 1) for i in range(12)
    ]
    sa32, passes_a = lsd_radix16_rec32_rem(list_a_32, dest_bits=48)
    sb32, passes_b = lsd_radix16_rec32_rem(list_b_32, dest_bits=48)
    if passes_a != 8 or passes_b != 8:
        raise ValueError(f"Expected exactly 8 passes for 119 remaining key bits, ran {passes_a}/{passes_b}")
    for seq in (sa32, sb32):
        for k_i in range(len(seq) - 1):
            k1, _, v1 = unpack_rec32(seq[k_i])
            k2, _, v2 = unpack_rec32(seq[k_i + 1])
            if v1 != 1 or v2 != 1 or k1 > k2:
                raise ValueError("Packed 32B 8-pass radix sort order/valid mismatch")
    ia, ib, dup_pairs = 0, 0, 0
    min_pair = None
    while ia < len(sa32) and ib < len(sb32):
        ka, _, _ = unpack_rec32(sa32[ia])
        kb, _, _ = unpack_rec32(sb32[ib])
        if ka < kb:
            ia += 1
        elif ka > kb:
            ib += 1
        else:
            ja, min_i = ia, unpack_rec32(sa32[ia])[1]
            while ja < len(sa32) and unpack_rec32(sa32[ja])[0] == ka:
                idx_a = unpack_rec32(sa32[ja])[1]
                if idx_a < min_i:
                    min_i = idx_a
                ja += 1
            jb, min_j = ib, unpack_rec32(sb32[ib])[1]
            while jb < len(sb32) and unpack_rec32(sb32[jb])[0] == kb:
                idx_b = unpack_rec32(sb32[jb])[1]
                if idx_b < min_j:
                    min_j = idx_b
                jb += 1
            dup_pairs += (ja - ia) * (jb - ib)
            if ka == dup_key167:
                min_pair = (min_i, min_j)
            ia, ib = ja, jb
    if dup_pairs != 6 or min_pair != (3, 7):
        raise ValueError("Packed 32B 8-pass radix + two-pointer merge mismatch")

    return {
        "radix32_rem_passes": passes_a,
        "radix32_packed_4word_exact": True,
        "radix608_passes": 288,
        "bsearch_608b_hits": hits,
        "cartesian_dup_pairs_found": dup_pairs,
        "linear_min_pair": list(min_pair),
        "sort_bsearch_aligned_word71_msb": True,
    }
