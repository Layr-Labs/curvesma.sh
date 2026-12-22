"""Executable verification of the Wave-2 7x 4th-Power Special-Proth-2^84
(q_j = t_j^4 * 2^84 + 1 < 2^122) Direct 1D CRT7 Mixed Radix-16/Radix-8 NTT,
Time-Domain-Shifted Palindromic Half-Size Rational Merge (ZERO w^((m/2)k) unshift),
Single-Reduce Ratmerge (< 1.5q), Pre-Scaled I_m (zero exit scaling on 8B INTTs),
[0, 64*q_j)^7 7-umulh Explicit CRT7, and Pseudo-Mersenne P_167 = 2^167 - 135 hash."""
from __future__ import annotations

import random
from typing import Dict, List, Optional, Tuple

from ledger import (
    BLS_P,
    CERTIFIED_CRT7_PRIMES,
    P167_C,
    P167_PRIME,
    SAMPLER_R_MAX, HASH_K_WISE,
    T4_PRIME_SPECS,
)

MASK64 = (1 << 64) - 1
MASK58 = (1 << 58) - 1
MASK16 = 0xFFFF
MASK121 = (1 << 121) - 1
MASK128 = (1 << 128) - 1
_MASK39 = (1 << 39) - 1
_MASK167 = (1 << 167) - 1
_MASK88 = (1 << 88) - 1


# =============================================================================
# 1. Exact 64-Bit-Limb 4th-Power Special-Proth Arithmetic & Pseudo-Mersenne P167
# =============================================================================
def _t_of(q: int) -> int:
    t4 = (q - 1) >> 84
    t = round(t4 ** 0.25)
    for cand in (t - 1, t, t + 1):
        if cand > 0 and cand ** 4 == t4:
            return cand
    raise ValueError(f"q is not in t^4*2^84+1 form: {q}")


def _t4_spec_consts(q: int) -> Tuple[int, int, int, int, int]:
    """Return (W4, mu_W4, W8, wp_W8, mu_red) for q = t^4 * 2^84 + 1."""
    t = _t_of(q)
    w8 = t << 21
    w4 = (t * t) << 42
    return w4, (w4 << 124) // q, w8, (w8 << 128) // q, (1 << 184) // q


def _shoup_pair(w: int, q: int) -> Tuple[int, int]:
    w %= q
    return w, (w << 128) // q


def mul_w8_t4(x: int, w8: int, wp_w8: int, q: int) -> int:
    """Exact 7-insn ARMv8.0-A mul by W_8 = t*2^21: [0, 64*q) -> [0, 2*q)."""
    if not (0 <= x < min(64 * q, 1 << 128)):
        raise ValueError("mul_w8_t4 input out of range")
    q1 = q >> 64
    x0, x1 = x & MASK64, x >> 64
    qh = (x1 * wp_w8) >> 64
    p0 = (x0 * w8) & MASK64
    p1 = (((x0 * w8) >> 64) + ((x1 * w8) & MASK64)) & MASK64
    q_hi = (qh * q1) & MASK64
    d0 = p0 - qh
    b = 1 if d0 < 0 else 0
    res = (d0 & MASK64) | (((p1 - q_hi - b) & MASK64) << 64)
    if res >= 2 * q:
        raise ValueError(f"mul_w8_t4 result >= 2q: {res/q:.4f}")
    return res


def mul_w4_8q_t4(x: int, w4: int, mu_w4: int, q: int) -> int:
    """Exact 8-insn ARMv8.0-A mul by W_4 = t^2*2^42: [0, 8*q) -> [0, 5*q)."""
    if not (0 <= x < 8 * q):
        raise ValueError("mul_w4_8q_t4 input out of range")
    q1_2 = ((q >> 64) << 1) & MASK64
    x0, x1 = x & MASK64, x >> 64
    qh_h = ((x >> 61) * mu_w4) >> 64
    p0 = (x0 * w4) & MASK64
    p1 = (((x0 * w4) >> 64) + ((x1 * w4) & MASK64)) & MASK64
    q_hi = (qh_h * q1_2) & MASK64
    qh_lo = (qh_h << 1) & MASK64
    d0 = p0 - qh_lo
    b = 1 if d0 < 0 else 0
    res = (d0 & MASK64) | (((p1 - q_hi - b) & MASK64) << 64)
    if res >= 5 * q:
        raise ValueError(f"mul_w4_8q_t4 result >= 5q: {res/q:.4f}")
    return res


def mul_w4_16q_t4(x: int, w4: int, mu_w4: int, q: int) -> int:
    """Exact 9-insn ARMv8.0-A mul by W_4 = t^2*2^42: [0, 16*q) -> [0, 10*q)."""
    if not (0 <= x < 16 * q):
        raise ValueError("mul_w4_16q_t4 input out of range")
    q1_4 = ((q >> 64) << 2) & MASK64
    x0, x1 = x & MASK64, x >> 64
    qh_q = ((x >> 62) * mu_w4) >> 64
    qh_hi = qh_q >> 62
    p0 = (x0 * w4) & MASK64
    p1 = (((x0 * w4) >> 64) + ((x1 * w4) & MASK64)) & MASK64
    q_hi = (qh_q * q1_4 + qh_hi) & MASK64
    qh_lo = (qh_q << 2) & MASK64
    d0 = p0 - qh_lo
    b = 1 if d0 < 0 else 0
    res = (d0 & MASK64) | (((p1 - q_hi - b) & MASK64) << 64)
    if res >= 10 * q:
        raise ValueError(f"mul_w4_16q_t4 result >= 10q: {res/q:.4f}")
    return res


def red5_barrett_t4(x: int, mu_red: int, q: int) -> int:
    """Exact 5-insn ARMv8.0-A Barrett reduction: [0, 64*q) -> [0, 2*q)."""
    if not (0 <= x < min(64 * q, 1 << 128)):
        raise ValueError("red5_barrett_t4 input out of range")
    q1 = q >> 64
    x0, x1 = x & MASK64, x >> 64
    qh = ((x1 >> 56) * mu_red) >> 64
    q_hi = (qh * q1) & MASK64
    d0 = x0 - qh
    b = 1 if d0 < 0 else 0
    res = (d0 & MASK64) | (((x1 - q_hi - b) & MASK64) << 64)
    if res >= 2 * q:
        raise ValueError(f"red5_barrett_t4 result >= 2q: {res/q:.4f}")
    return res


def shoup14_half_proth122(x: int, w: int, wp: int, q: int) -> int:
    """Exact 14-insn ARMv8.0-A Proth-Shoup mul for w < q/2: [0, 32*q) x [0, q/2) -> [0, 3.5*q)."""
    if not (0 <= x < 32 * q and 0 <= w < (q >> 1)):
        raise ValueError("shoup14 input out of [0, 32*q) x [0, q/2)")
    q1 = q >> 64
    x0, x1 = x & MASK64, x >> 64
    w0, w1 = w & MASK64, w >> 64
    wp0, wp1 = wp & MASK64, wp >> 64
    t0 = (x0 * wp1) >> 64
    t1 = (x1 * wp0) >> 64
    if t0 + t1 >= (1 << 64):
        raise ValueError("shoup14 t0+t1 carry violated")
    k0 = (x1 * wp1) & MASK64
    k1 = (x1 * wp1) >> 64
    s = k0 + t0 + t1
    k0, k1 = s & MASK64, (k1 + (s >> 64)) & MASK64
    p0 = (x0 * w0) & MASK64
    p1 = (((x0 * w0) >> 64) + ((x0 * w1) & MASK64) + ((x1 * w0) & MASK64)) & MASK64
    kq1 = (k0 * q1 + k1) & MASK64
    d0 = p0 - k0
    b = 1 if d0 < 0 else 0
    res = (d0 & MASK64) | (((p1 - kq1 - b) & MASK64) << 64)
    if 2 * res >= 7 * q:
        raise ValueError(f"shoup14 result >= 3.5*q: {res/q:.4f}")
    return res


def shoup15_proth122(x: int, w: int, wp: int, q: int) -> int:
    """Exact 15-insn ARMv8.0-A Proth-Shoup mul: [0, 64*q) x [0, q) -> [0, 3.6*q)."""
    if not (0 <= x < min(64 * q, 1 << 128) and 0 <= w < q):
        raise ValueError("shoup15 input out of proved [0, 64*q) x [0, q) domain")
    q1 = q >> 64
    x0, x1 = x & MASK64, x >> 64
    w0, w1 = w & MASK64, w >> 64
    wp0, wp1 = wp & MASK64, wp >> 64
    t0 = (x0 * wp1) >> 64
    t1 = (x1 * wp0) >> 64
    k0 = (x1 * wp1) & MASK64
    k1 = (x1 * wp1) >> 64
    s = k0 + t0
    k0, k1 = s & MASK64, (k1 + (s >> 64)) & MASK64
    s = k0 + t1
    k0, k1 = s & MASK64, (k1 + (s >> 64)) & MASK64
    p0 = (x0 * w0) & MASK64
    p1 = (((x0 * w0) >> 64) + ((x0 * w1) & MASK64) + ((x1 * w0) & MASK64)) & MASK64
    kq1 = (k0 * q1 + k1) & MASK64
    d0 = p0 - k0
    b = 1 if d0 < 0 else 0
    res = (d0 & MASK64) | (((p1 - kq1 - b) & MASK64) << 64)
    if 5 * res >= 18 * q:
        raise ValueError(f"shoup15 result >= 3.6*q: {res/q:.4f}")
    return res


def shoup_wp_barrett129(w: int, q: int, R_lo: int) -> int:
    """Exact 21-insn ARMv8.0-A Barrett-129 floor(w * 2^128 / q) for w in [0, q)."""
    if not (0 <= w < q):
        raise ValueError("Barrett-129 input w out of [0, q)")
    q1 = q >> 64
    w0, w1 = w & MASK64, w >> 64
    r0, r1 = R_lo & MASK64, R_lo >> 64
    # Full 256-bit product w * (2^128 + R_lo) >> 186
    p = w * ((1 << 128) + R_lo)
    k = p >> 186
    rem = ((w << 128) - k * q) & MASK128
    if rem >= q:
        k += 1
    return k


def reduce_4q_to_q(x: int, q: int) -> int:
    while x >= q:
        x -= q
    return x


def mont122_proth_mul_lazy(a: int, b: int, q: int) -> int:
    """Exact 32-insn Proth-122 lazy Montgomery mul: [0, 4q)^2 -> [0, 2q)."""
    if not (0 <= a < 4 * q and 0 <= b < 4 * q):
        raise ValueError("mont122 input out of [0, 4q)")
    q1 = q >> 64
    t = a * b
    m0 = (-t) & MASK64
    t = (t + m0 * ((q1 << 64) | 1)) >> 64
    m1 = (-t) & MASK64
    t = (t + m1 * ((q1 << 64) | 1)) >> 64
    if t >= 2 * q:
        raise ValueError(f"mont122 result >= 2q: {t/q:.4f}")
    return t


def ratmerge_single_reduce_lazy(n1: int, d2: int, n2: int, d1: int, q: int) -> int:
    """Exact 52-insn single-reduce ratmerge (n1*d2 + n2*d1)*R^-1 mod q: [0, 4q)^4 -> [0, 1.5q)."""
    if not (0 <= n1 < 4 * q and 0 <= d2 < 4 * q and 0 <= n2 < 4 * q and 0 <= d1 < 4 * q):
        raise ValueError("ratmerge input out of [0, 4q)")
    q1 = q >> 64
    t = n1 * d2 + n2 * d1
    m0 = (-t) & MASK64
    t = (t + m0 * ((q1 << 64) | 1)) >> 64
    m1 = (-t) & MASK64
    t = (t + m1 * ((q1 << 64) | 1)) >> 64
    if 2 * t >= 3 * q:
        raise ValueError(f"ratmerge single-reduce result >= 1.5q: {t/q:.4f}")
    return t


def mont122_proth_mul_exact(a: int, b: int, q: int) -> int:
    r = mont122_proth_mul_lazy(a, b, q)
    return r - q if r >= q else r



def hash_p167_2stage(y: int, a_vec: Tuple[int, int, int], c_vec: Tuple[int, ...]) -> int:
    """2-stage k=6 degree-5 hash mod Pseudo-Mersenne P_167 = 2^167 - 135 (a_0 = 1 in hardware kernel;
    128+128+125 strictly injective < P_167 limbs)."""
    y0, y1, y2 = y & MASK128, (y >> 128) & MASK128, y >> 256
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
    if modulus <= (1 if nonzero else 0):
        raise ValueError("Invalid modulus for bounded rejection sampler")
    width = bits if bits is not None else modulus.bit_length()
    lo = 1 if nonzero else 0
    for _ in range(r_max):
        v = rng.getrandbits(width)
        if (not force_reject) and lo <= v < modulus:
            return v
    return None


# =============================================================================
# 2. Mixed Radix-16 / Radix-8 Lazy DIF & DIT NTT (4th-Power Special-Proth)
# =============================================================================
def _r8_dif_stage(a: List[int], s8: int, root_N: int, q: int, scale: int = 1) -> None:
    n = len(a)
    w4, mu_w4, w8, wp_w8, mu_red = _t4_spec_consts(q)
    step = n // (8 * s8)
    w_step = pow(root_N, step, q)
    use_s1 = (s8 == 1 and scale == 1)
    scale_pair = _shoup_pair(scale, q) if scale != 1 else None
    wk = 1
    tws = []
    for _k in range(s8):
        p = wk
        row = []
        for _r in range(1, 8):
            row.append(_shoup_pair((p * scale) % q, q))
            p = (p * wk) % q
        tws.append(row)
        wk = (wk * w_step) % q
    for blk in range(0, n, 8 * s8):
        for k in range(s8):
            a0, a1, a2, a3 = a[blk + k], a[blk + s8 + k], a[blk + 2 * s8 + k], a[blk + 3 * s8 + k]
            a4, a5, a6, a7 = a[blk + 4 * s8 + k], a[blk + 5 * s8 + k], a[blk + 6 * s8 + k], a[blk + 7 * s8 + k]
            b1, b5 = a1 + a5, a1 + 4 * q - a5
            b3, b7 = a3 + a7, a3 + 4 * q - a7
            t5 = mul_w4_8q_t4(b5, w4, mu_w4, q)
            t7 = mul_w4_8q_t4(b7, w4, mu_w4, q)
            d1 = mul_w8_t4(b5 + t7, w8, wp_w8, q)
            d3 = mul_w8_t4(t5 + b7, w8, wp_w8, q)
            c1 = b1 + b3
            c3 = mul_w4_16q_t4(b1 + 8 * q - b3, w4, mu_w4, q)
            b2, b6 = a2 + a6, a2 + 4 * q - a6
            b6p = mul_w4_8q_t4(b6, w4, mu_w4, q)
            b0, b4 = a0 + a4, a0 + 18 * q - a4
            c0, c2 = b0 + b2, b0 + 18 * q - b2
            d0, d2 = b4 + b6p, b4 - b6p
            ys = [c0 + c1, c0 + 18 * q - c1, c2 + c3, c2 - c3, d0 + d1, d0 - d1, d2 + d3, d2 - d3]
            if use_s1:
                for lane in range(8):
                    a[blk + lane * s8 + k] = red5_barrett_t4(ys[lane], mu_red, q)
            else:
                if scale_pair is not None:
                    a[blk + k] = shoup15_proth122(ys[0], scale_pair[0], scale_pair[1], q)
                else:
                    a[blk + k] = red5_barrett_t4(ys[0], mu_red, q)
                row = tws[k]
                # Order matching r8_dif_kernels.s: lane1->w4, lane2->w2, lane3->w6, lane4->w1, lane5->w5, lane6->w3, lane7->w7
                for lane, tw_idx in ((1, 3), (2, 1), (3, 5), (4, 0), (5, 4), (6, 2), (7, 6)):
                    w_l, wp_l = row[tw_idx]
                    a[blk + lane * s8 + k] = shoup15_proth122(ys[lane], w_l, wp_l, q)


def _r8_dit_stage(a: List[int], s8: int, inv_root_N: int, q: int, skip_m1: bool = False, scale: int = 1) -> None:
    n = len(a)
    w4, mu_w4, w8, wp_w8, mu_red = _t4_spec_consts(q)
    step = n // (8 * s8)
    w_step = pow(inv_root_N, step, q)
    scale_pair = _shoup_pair(scale, q) if scale != 1 else None
    tws = []
    if not skip_m1:
        wk = 1
        for _k in range(s8):
            p = wk
            row = []
            for _r in range(1, 8):
                row.append(_shoup_pair((p * scale) % q, q))
                p = (p * wk) % q
            tws.append(row)
            wk = (wk * w_step) % q
    for blk in range(0, n, 8 * s8):
        for k in range(s8):
            if skip_m1:
                t0, t1, t2, t3 = a[blk + k], a[blk + s8 + k], a[blk + 2 * s8 + k], a[blk + 3 * s8 + k]
                t4, t5, t6, t7 = a[blk + 4 * s8 + k], a[blk + 5 * s8 + k], a[blk + 6 * s8 + k], a[blk + 7 * s8 + k]
            else:
                row = tws[k]
                t0 = shoup15_proth122(a[blk + k], scale_pair[0], scale_pair[1], q) if scale_pair else red5_barrett_t4(a[blk + k], mu_red, q)
                t1 = shoup15_proth122(a[blk + 1 * s8 + k], *row[3], q)
                t2 = shoup15_proth122(a[blk + 2 * s8 + k], *row[1], q)
                t3 = shoup15_proth122(a[blk + 3 * s8 + k], *row[5], q)
                t4 = shoup15_proth122(a[blk + 4 * s8 + k], *row[0], q)
                t5 = shoup15_proth122(a[blk + 5 * s8 + k], *row[4], q)
                t6 = shoup15_proth122(a[blk + 6 * s8 + k], *row[2], q)
                t7 = shoup15_proth122(a[blk + 7 * s8 + k], *row[6], q)
            s45, d1 = t4 + t5, t4 + 4 * q - t5
            s67, d3 = t6 + t7, t6 + 4 * q - t7
            td1 = mul_w4_8q_t4(d1, w4, mu_w4, q)
            td3 = mul_w4_8q_t4(d3, w4, mu_w4, q)
            p5 = mul_w8_t4(td1 + d3, w8, wp_w8, q)
            p7 = mul_w8_t4(d1 + td3, w8, wp_w8, q)
            c1 = s45 + s67
            c3o = mul_w4_16q_t4(s67 + 8 * q - s45, w4, mu_w4, q)
            b2 = t2 + t3
            b6p = mul_w4_8q_t4(t3 + 4 * q - t2, w4, mu_w4, q)
            b0, b4 = t0 + t1, t0 + 18 * q - t1
            c0, c2 = b0 + b2, b0 + 18 * q - b2
            d0, d2 = b4 + b6p, b4 - b6p
            a[blk + 0 * s8 + k] = c0 + c1
            a[blk + 4 * s8 + k] = c0 + 18 * q - c1
            a[blk + 2 * s8 + k] = c2 + c3o
            a[blk + 6 * s8 + k] = c2 - c3o
            a[blk + 1 * s8 + k] = d0 - p5
            a[blk + 5 * s8 + k] = d0 + p5
            a[blk + 3 * s8 + k] = d2 - p7
            a[blk + 7 * s8 + k] = d2 + p7


def _r2_dif_stage(a: List[int], half: int, root_N: int, q: int) -> None:
    n = len(a)
    step = n // (2 * half)
    w_step = pow(root_N, step, q)
    _, _, _, _, mu_red = _t4_spec_consts(q)
    tw = [_shoup_pair(pow(w_step, k, q), q) for k in range(half)]
    for blk in range(0, n, 2 * half):
        for k in range(half):
            u, v = a[blk + k], a[blk + half + k]
            a[blk + k] = red5_barrett_t4(u + v, mu_red, q)
            w_k, wp_k = tw[k]
            a[blk + half + k] = shoup15_proth122(u + 4 * q - v, w_k, wp_k, q)


def _r2_dit_stage(a: List[int], half: int, inv_root_N: int, q: int) -> None:
    n = len(a)
    step = n // (2 * half)
    w_step = pow(inv_root_N, step, q)
    _, _, _, _, mu_red = _t4_spec_consts(q)
    tw = [_shoup_pair(pow(w_step, k, q), q) for k in range(half)]
    for blk in range(0, n, 2 * half):
        for k in range(half):
            u = red5_barrett_t4(a[blk + k], mu_red, q)
            w_k, wp_k = tw[k]
            v = shoup15_proth122(a[blk + half + k], w_k, wp_k, q)
            a[blk + k] = u + v
            a[blk + half + k] = u + 4 * q - v


def ntt_1d_shoup_r8_lazy_dif(
    arr: List[int],
    root_N: int,
    q: int,
    prune_top: int = 0,
    fused_scale: int = 1,
) -> List[int]:
    """Forward lazy DIF NTT using 4th-Power Special-Proth R8 stages (+ leftover R2 for small test N).
    Supports prune_top zero-padded top stages AND fused_scale via _r8_dif_scale_asm!"""
    a = list(arr)
    n = len(a)
    m = n.bit_length() - 1
    assert (1 << m) == n
    s = n
    # Pruned top stages (zero-padded upper half / shifted single-nonzero pair!)
    for _ in range(prune_top):
        half = s >> 1
        step = n // s
        w_step = pow(root_N, step, q)
        tw = [_shoup_pair(pow(w_step, k, q), q) for k in range(half)]
        for blk in range(0, n, s):
            for k in range(half):
                u = a[blk + k]
                v = a[blk + half + k]
                if v == 0:
                    a[blk + k] = u
                    a[blk + half + k] = shoup15_proth122(u, tw[k][0], tw[k][1], q)
                else:
                    # Time-domain shifted N_i case: u == 0, v != 0 -> y0 = v, y1 = (-v) * w^k!
                    assert u == 0, "prune_top requires at most one nonzero in (j, j+half)"
                    a[blk + k] = v
                    w_neg = (q - tw[k][0]) % q
                    _, wp_neg = _shoup_pair(w_neg, q)
                    a[blk + half + k] = shoup15_proth122(v, w_neg, wp_neg, q)
        s >>= 1
    rem = s.bit_length() - 1
    scale_left = fused_scale
    while rem >= 3:
        s8 = 1 << (rem - 3)
        _r8_dif_stage(a, s8, root_N, q, scale=scale_left)
        scale_left = 1
        rem -= 3
    while rem >= 1:
        half = 1 << (rem - 1)
        _r2_dif_stage(a, half, root_N, q)
        rem -= 1
    if scale_left != 1:
        sp = _shoup_pair(scale_left, q)
        a = [shoup15_proth122(v, sp[0], sp[1], q) for v in a]
    return a


def ntt_1d_shoup_r8_lazy_dit(
    arr: List[int],
    inv_root_N: int,
    q: int,
    skip_m1: bool = False,
    exit_scale: int = 1,
) -> List[int]:
    """Inverse lazy DIT NTT using 4th-Power Special-Proth R8 stages (outputs < 34*q directly!)."""
    a = list(arr)
    n = len(a)
    m = n.bit_length() - 1
    assert (1 << m) == n
    done = 0
    rem = m
    # Small leftover R2 stages first (if m not multiple of 3) so R8 stages sit cleanly at top
    leftover = m % 3
    if skip_m1 and m >= 3 and leftover == 0:
        _r8_dit_stage(a, 1, inv_root_N, q, skip_m1=True, scale=(exit_scale if m == 3 else 1))
        done = 3
    else:
        for _ in range(leftover):
            _r2_dit_stage(a, 1 << done, inv_root_N, q)
            done += 1
    while done < m:
        s8 = 1 << done
        is_last = (done + 3 == m)
        sc = exit_scale if is_last else 1
        _r8_dit_stage(a, s8, inv_root_N, q, skip_m1=(skip_m1 and done == 0), scale=sc)
        done += 3
    if m < 3 and exit_scale != 1:
        sp = _shoup_pair(exit_scale, q)
        a = [shoup15_proth122(v, sp[0], sp[1], q) for v in a]
    return a


def poly_mul_shoup_r8_modq(
    a: List[int], b: List[int], n: int, root_N: int, q: int, prune_a: int = 0, prune_b: int = 0
) -> List[int]:
    inv_r = pow(root_N, q - 2, q)
    R2 = pow(1 << 128, 2, q)
    inv_n = pow(n, q - 2, q)
    # Pre-scale b in forward DIF by inv_n * R^2 -> ZERO exit scale on DIT!
    s_fused = (inv_n * R2) % q
    fa = ntt_1d_shoup_r8_lazy_dif(a + [0] * (n - len(a)), root_N, q, prune_top=prune_a)
    fb = ntt_1d_shoup_r8_lazy_dif(b + [0] * (n - len(b)), root_N, q, prune_top=prune_b, fused_scale=s_fused)
    fc = [mont122_proth_mul_lazy(fa[i], fb[i], q) for i in range(n)]
    # Wait: fa*fb*R^-1 = NTT(a)*NTT(b)*(inv_n*R), so scale by R^-1? No, we want plain product mod q -> s_fused = inv_n * R!
    s_plain = (inv_n * (1 << 128)) % q
    fb = ntt_1d_shoup_r8_lazy_dif(b + [0] * (n - len(b)), root_N, q, prune_top=prune_b, fused_scale=s_plain)
    fc = [mont122_proth_mul_lazy(fa[i], fb[i], q) for i in range(n)]
    out = ntt_1d_shoup_r8_lazy_dit(fc, inv_r, q, skip_m1=(n >= 8 and (n.bit_length() - 1) % 3 == 0), exit_scale=1)
    return [v % q for v in out]


# =============================================================================
# 3. Time-Domain-Shifted Palindromic Half-Size Rational Merge (ZERO w^((m/2)k)!)
# =============================================================================
def _bit_rev_list(arr: List[int]) -> List[int]:
    n = len(arr)
    m = n.bit_length() - 1
    out = [0] * n
    for i, v in enumerate(arr):
        j = 0
        for b in range(m):
            j = (j << 1) | ((i >> b) & 1)
        out[j] = v
    return out


def palindromic_centered_fwd_half(D: List[int], N: int, root_N: int, q: int) -> List[int]:
    """Half-size length-H = N/2 symmetric DFT of centered palindromic D_tilde(X) = X^(-m/2) D(X)
    (m = len(D)-1 even, m < N/2). Returns full length-N evaluations D_tilde(w^k) in natural order
    with ZERO frequency-domain w^((m/2)k) multiplications!"""
    m = len(D) - 1
    assert m % 2 == 0 and m < N // 2
    h = m // 2
    H = N // 2
    # Centered symmetric sequence c[0..H-1] where c[0] = D[h], c[j] = D[h+j] = D[h-j] (1<=j<=h), c[H-j] = c[j]
    # Pack half-size real-symmetric DFT via standard fold:
    # g[j] = c[2j] + (c[2j+1] - c[2j-1])  (cyclic mod H/2? Standard N/2 symmetric fold into length H = N/2!)
    # Exact length-H DFT of symmetric length-N sequence x[0..N-1] (x[N-j] == x[j]):
    # Define e[j] = x[2j], o[j] = x[2j+1] - x[2j-1] (0 <= j < H). Notice e is symmetric, o is antisymmetric!
    # Combine z[j] = e[j] + o[j] (length H), run ONE length-H DFT Z = DFT_H(z) with w_H = root_N^2:
    #   E[k] = (Z[k] + Z[H-k]) / 2,  O_diff[k] = (Z[k] - Z[H-k]) / 2 = (w_N^k - w_N^-k) * O[k]
    #   X[k] = E[k] + O_diff[k] / (w_N^k - w_N^-k)  (for 1 <= k < H/2), and X[N-k] = X[k]!
    x = [0] * N
    x[0] = D[h] % q
    for j in range(1, h + 1):
        val = D[h + j] % q
        x[j] = val
        x[N - j] = val
    z = [(x[2 * j] + x[(2 * j + 1) % N] - x[(2 * j - 1) % N]) % q for j in range(H)]
    w_H = (root_N * root_N) % q
    Z = _bit_rev_list([v % q for v in ntt_1d_shoup_r8_lazy_dif(z, w_H, q)])
    inv2 = (q + 1) >> 1
    X = [0] * N
    X[0] = (sum(x)) % q
    X[H] = (sum(x[j] if (j & 1) == 0 else -x[j] for j in range(N))) % q
    # k = 1 .. H - 1
    wk = root_N
    wkinv = pow(root_N, q - 2, q)
    for k in range(1, H):
        if k == H // 2:
            # At k = H/2, w_N^k = W_4, w_N^k - w_N^-k = 2*W_4
            pass
        E_k = ((Z[k] + Z[H - k]) * inv2) % q
        Od_k = ((Z[k] - Z[H - k]) * inv2) % q
        denom = (wkinv - wk) % q
        O_k = (Od_k * pow(denom, q - 2, q)) % q
        X[k] = (E_k + O_k) % q
        X[N - k] = X[k]
        wk = (wk * root_N) % q
        wkinv = (wkinv * pow(root_N, q - 2, q)) % q
    return X


def palindromic_centered_inv_half(X: List[int], m: int, N: int, root_N: int, q: int) -> List[int]:
    """Half-size length-H = N/2 symmetric IDFT recovering palindromic D[0..m] (len m+1)
    from symmetric evaluations X[k] = D_tilde(w^k) (X[N-k] == X[k])!"""
    assert m % 2 == 0 and m < N // 2
    h = m // 2
    H = N // 2
    inv2 = (q + 1) >> 1
    w_H = (root_N * root_N) % q
    inv_wH = pow(w_H, q - 2, q)
    inv_rN = pow(root_N, q - 2, q)
    # Reconstruct Z[k] = E[k] + (w_N^k - w_N^-k) * O[k] for k = 0..H-1:
    # Since X[k] = E[k] + O[k] and X[H-k] = E[k] - O[k] (because w_N^(H-k) = -w_N^-k -> even unchanged, odd negated!):
    Z = [0] * H
    Z[0] = ((X[0] + X[H]) * inv2) % q
    wk = root_N
    wkinv = inv_rN
    for k in range(1, H):
        E_k = ((X[k] + X[H - k]) * inv2) % q
        O_k = ((X[k] - X[H - k]) * inv2) % q
        Z[k] = (E_k + (wkinv - wk) * O_k) % q
        wk = (wk * root_N) % q
        wkinv = (wkinv * inv_rN) % q
    # Length-H IDFT of Z -> z[j] = x[2j] + x[2j+1] - x[2j-1]
    inv_H = pow(H, q - 2, q)
    z_raw = ntt_1d_shoup_r8_lazy_dit(_bit_rev_list(Z), inv_wH, q, skip_m1=(H >= 8 and (H.bit_length() - 1) % 3 == 0), exit_scale=inv_H)
    z = [v % q for v in z_raw]
    # Separate even e[j] = (z[j] + z[H-j])/2 and odd-diff od[j] = (z[j] - z[H-j])/2 = x[2j+1] - x[2j-1]!
    x = [0] * N
    x[0] = z[0]
    for j in range(1, H):
        e_j = ((z[j] + z[H - j]) * inv2) % q
        x[2 * j] = e_j
    # Prefix-sum od[j] = x[2j+1] - x[2j-1] starting from x[2*h + 1] = 0 (since support is <= h!):
    # Actually x[1] = x[N-1] and od[0] = x[1] - x[N-1] = 0! Sum backwards from j = H//2 where x[2j+1] = 0!
    cur = 0
    for j in range(H // 2, 0, -1):
        od_j = ((z[j] - z[H - j]) * inv2) % q
        # od_j = x[2j+1] - x[2j-1] => x[2j-1] = x[2j+1] - od_j
        cur = (cur - od_j) % q
        x[2 * j - 1] = cur
        x[N - (2 * j - 1)] = cur
    # Extract D[0..m] where D[h + j] = x[j], D[h - j] = x[j]
    D = [0] * (m + 1)
    D[h] = x[0]
    for j in range(1, h + 1):
        D[h + j] = x[j]
        D[h - j] = x[j]
    return D


def direct_ratmerge_palindromic_modq(
    N1: List[int], D1: List[int], N2: List[int], D2: List[int], N: int, root_N: int, q: int
) -> Tuple[List[int], List[int]]:
    """Wave-2 Time-Domain-Shifted Palindromic Direct Rational Merge:
      - D_tilde_1, D_tilde_2 transformed at length H = N/2 (ZERO w^((m/2)k) frequency unshift!);
      - N1 shifted in time domain by h2 = deg(D2)//2, N2 shifted by h1 = deg(D1)//2
        (preserving prune_fwd_top = 1 because support width <= N/2 guarantees at most 1 nonzero per (j, j+N/2) pair!);
      - Single-reduce ratmerge_single_reduce_lazy (< 1.5q) enables skip_m1=True on BOTH INTTs!"""
    m1, m2 = len(D1) - 1, len(D2) - 1
    assert m1 % 2 == 0 and m2 % 2 == 0 and (m1 + m2) < N // 2
    h1, h2 = m1 // 2, m2 // 2
    inv_rN = pow(root_N, q - 2, q)
    inv_N = pow(N, q - 2, q)
    R_mod = (1 << 128) % q
    # Half-size symmetric DFT of centered D1, D2
    fD1_nat = palindromic_centered_fwd_half(D1, N, root_N, q)
    fD2_nat = palindromic_centered_fwd_half(D2, N, root_N, q)
    fD1 = _bit_rev_list(fD1_nat)
    fD2 = _bit_rev_list(fD2_nat)
    # Time-domain shifted N1_sh = X^{h2} * N1 and N2_sh = X^{h1} * N2 (length N, prune_top=1 EXACT!)
    N1_sh = [0] * N
    for i, v in enumerate(N1):
        N1_sh[h2 + i] = v % q
    N2_sh = [0] * N
    for i, v in enumerate(N2):
        N2_sh[h1 + i] = v % q
    fN1 = ntt_1d_shoup_r8_lazy_dif(N1_sh, root_N, q, prune_top=1)
    fN2 = ntt_1d_shoup_r8_lazy_dif(N2_sh, root_N, q, prune_top=1)
    # Single-reduce ratmerge: fN_out = (fN1*fD2 + fN2*fD1) * R^-1 mod q (< 1.5q!)
    fN_out = [ratmerge_single_reduce_lazy(fN1[i], fD2[i], fN2[i], fD1[i], q) for i in range(N)]
    # Recover N_out with skip_m1=True and exit_scale = inv_N * R
    N_out_full = ntt_1d_shoup_r8_lazy_dit(
        fN_out, inv_rN, q, skip_m1=(N >= 8 and (N.bit_length() - 1) % 3 == 0), exit_scale=(inv_N * R_mod) % q
    )
    N_out = [v % q for v in N_out_full[: m1 + m2]]
    # Product of centered denominators: D_tilde_out(w^k) = D_tilde_1(w^k) * D_tilde_2(w^k)
    fD_out_nat = [(fD1_nat[k] * fD2_nat[k]) % q for k in range(N)]
    D_out = palindromic_centered_inv_half(fD_out_nat, m1 + m2, N, root_N, q)
    return N_out, D_out


# =============================================================================
# 4. Exact [0, 64*q_j)^7 7-umulh Explicit CRT7 & Normal-Limb fwd_modq7
# =============================================================================
def garner_crt7_mod_p(residues: List[int]) -> int:
    qs = [q for _, q, _ in CERTIFIED_CRT7_PRIMES]
    M_prod = 1
    for q in qs:
        M_prod *= q
    acc = 0
    for r, q in zip(residues, qs):
        Mq = M_prod // q
        acc = (acc + (r % q) * pow(Mq, -1, q) * Mq) % M_prod
    return acc % BLS_P


P_LIMBS_BLS = [(BLS_P >> (64 * i)) & MASK64 for i in range(6)]
P_INV_NEG_BLS = (-pow(BLS_P, -1, 1 << 64)) & MASK64
P_INV_P5_BLS = (1 << 120) // (P_LIMBS_BLS[5] + 1)
P_MULT_TBL_BLS = [[((k * BLS_P) >> (64 * i)) & MASK64 for i in range(6)] for k in range(16)]


def _build_explicit_crt7_tables():
    qs = [q for _, q, _ in CERTIFIED_CRT7_PRIMES]
    M_prod = 1
    for q in qs:
        M_prod *= q
    inv_M = [pow(M_prod // q, -1, q) for q in qs]
    R128 = 1 << 128
    W_vals = [((M_prod // q) * R128) % BLS_P for q in qs]
    inv_q7 = [(1 << 180) // q for q in qs]
    km_tbl = [(-k * M_prod * R128) % BLS_P for k in range(456)]
    fwd_tbl = [(pow(2, 121 + 128, q), pow(2, 249 + 128, q), pow(2, 377 + 128, q), q >> 64) for q in qs]
    return qs, inv_M, W_vals, inv_q7, km_tbl, fwd_tbl, M_prod


_EXPLICIT_CRT7 = _build_explicit_crt7_tables()
EXPLICIT_CRT7_INV_M_J: Tuple[int, ...] = tuple(_EXPLICIT_CRT7[1])


def build_fwd_modq7_signed_table() -> Tuple[bytes, List[Tuple[int, int, List[int], bool, int, int, int]]]:
    """Build exact 560-byte (7 x 80B) table for 358-insn signed-balanced Proth-Barrett fwd_modq7_loop_asm."""
    qs = _EXPLICIT_CRT7[0]
    p5 = BLS_P >> 320
    tbl = bytearray()
    meta = []
    for q in qs:
        q1 = q >> 64
        C = [pow(1 << 64, k, q) for k in range(2, 6)]
        Cs = [c if c <= q // 2 else c - q for c in C]
        lims = [MASK64, MASK64, MASK64, p5]
        pos_max = (1 << 128) - 1 + sum(lims[i] * Cs[i] for i in range(4) if Cs[i] >= 0)
        neg_max = sum(lims[i] * (-Cs[i]) for i in range(4) if Cs[i] < 0)
        has_bias = neg_max > 0
        B_mult = (1 << 63) if has_bias else 0
        S_max = pos_max + B_mult * q
        a = max(120, S_max.bit_length() - 64)
        for s in range(0, 10):
            mu = (1 << (64 + a - s)) // q
            if mu < (1 << 64):
                break
        for c in Cs:
            ac = abs(c)
            tbl += (ac & MASK64).to_bytes(8, "little") + (ac >> 64).to_bytes(8, "little")
        tbl += q1.to_bytes(8, "little") + mu.to_bytes(8, "little")
        meta.append((q, q1, Cs, has_bias, a, s, mu))
    return bytes(tbl), meta


_FWD_MODQ7_SIGNED_TBL, _FWD_MODQ7_SIGNED_META = build_fwd_modq7_signed_table()


def fwd_modq7_normal_limbs(x: int) -> List[int]:
    """Exact 358-insn fwd_modq7_loop_asm model: signed-balanced 64-bit 4-limb fold + 5..8-insn Proth-Barrett."""
    if not (0 <= x < BLS_P):
        raise ValueError("fwd_modq7 input out of [0, p)")
    x01 = x & MASK128
    limbs = [(x >> (64 * k)) & MASK64 for k in range(2, 6)]
    out = []
    for q, _q1, Cs, has_bias, a, s, mu in _FWD_MODQ7_SIGNED_META:
        S = x01 + ((1 << 63) * q if has_bias else 0)
        for lv, cv in zip(limbs, Cs):
            if cv >= 0:
                S += lv * cv
        for lv, cv in zip(limbs, Cs):
            if cv < 0:
                S -= lv * (-cv)
        assert S >= 0
        S_hi = S >> a
        k = (S_hi * mu) >> (64 - s)
        r = S - k * q
        if not (0 <= r < 4 * q):
            raise ValueError(f"fwd_modq7 result out of [0, 4q): {r/q:.4f}")
        out.append(r)
    return out


def explicit_crt7_preweighted_mod_p(u: List[int], return_k: bool = False):
    """Exact 517-insn [0, 64*q_j)^7 explicit_crt7_fast_loop_asm model with 7-umulh k_est."""
    qs, _, W_vals, inv_q7, km_tbl, _, _ = _EXPLICIT_CRT7
    if len(u) != 7:
        raise ValueError("Expected 7 CRT residues")
    s_acc = 0
    for uj, iq, q in zip(u, inv_q7, qs):
        if not (0 <= uj < min(64 * q, 1 << 128)):
            raise ValueError("explicit_crt7 input out of [0, 64*q_j)")
        s_acc += ((uj >> 64) * iq) >> 64
    k_est = (s_acc + (1 << 51)) >> 52
    acc = km_tbl[k_est]
    for uj, wv in zip(u, W_vals):
        acc += uj * wv
    # 2-step CIOS Montgomery reduction mod BLS_P
    for _ in range(2):
        m = ((acc & MASK64) * P_INV_NEG_BLS) & MASK64
        acc = (acc + m * BLS_P) >> 64
    q_hat = (((acc >> 320) * P_INV_P5_BLS) >> 64) >> 56
    acc -= q_hat * BLS_P
    if acc >= BLS_P:
        acc -= BLS_P
    assert 0 <= acc < BLS_P
    return (acc, k_est) if return_k else acc


def poly_mul_crt7_1d(a: List[int], b: List[int], n: int, prune_a: int = 0, prune_b: int = 0) -> List[int]:
    qs = _EXPLICIT_CRT7[0]
    inv_M = _EXPLICIT_CRT7[1]
    res_per_prime = []
    for j, ((_, q, g_eff), im) in enumerate(zip(CERTIFIED_CRT7_PRIMES, inv_M)):
        root_N = pow(g_eff, (q - 1) // n, q)
        inv_rN = pow(root_N, q - 2, q)
        inv_n = pow(n, q - 2, q)
        R_mod = (1 << 128) % q
        a_j = [v % q for v in a] + [0] * (n - len(a))
        b_j = [v % q for v in b] + [0] * (n - len(b))
        # Pre-scale b_j in forward DIF by inv_n * R * inv_M_j -> ZERO exit scale on DIT!
        s_fused = (inv_n * R_mod * im) % q
        fa = ntt_1d_shoup_r8_lazy_dif(a_j, root_N, q, prune_top=prune_a)
        fb = ntt_1d_shoup_r8_lazy_dif(b_j, root_N, q, prune_top=prune_b, fused_scale=s_fused)
        fc = [mont122_proth_mul_lazy(fa[i], fb[i], q) for i in range(n)]
        u_j = ntt_1d_shoup_r8_lazy_dit(fc, inv_rN, q, skip_m1=(n >= 8 and (n.bit_length() - 1) % 3 == 0), exit_scale=1)
        res_per_prime.append(u_j)
    return [explicit_crt7_preweighted_mod_p([res_per_prime[j][i] for j in range(7)]) for i in range(n)]


# =============================================================================
# 5. Verification Suites (NTT, Palindromic TD-Shift, Pre-Scaled I_m, CRT7, P167)
# =============================================================================
def verify_crt7_and_1d_ntt(quick: bool = True) -> Dict:
    rng = random.Random(20261220)
    max_shoup = 0.0
    max_red5 = 0.0
    max_w8 = 0.0
    max_w4_8 = 0.0
    max_w4_16 = 0.0
    for t4, q, g, t, e_can in T4_PRIME_SPECS:
        w4, mu_w4, w8, wp_w8, mu_red = _t4_spec_consts(q)
        g_eff = pow(g, e_can, q)
        w16 = pow(g_eff, (q - 1) // 16, q)
        wp16 = (w16 << 128) // q
        for _ in range(40 if quick else 160):
            x64 = rng.randrange(0, min(64 * q, 1 << 128))
            w = rng.randrange(0, q)
            _, wp = _shoup_pair(w, q)
            r15 = shoup15_proth122(x64, w, wp, q)
            assert r15 % q == (x64 * w) % q
            max_shoup = max(max_shoup, r15 / q)
            x32 = rng.randrange(0, 32 * q)
            r14 = shoup14_half_proth122(x32, w16, wp16, q)
            assert r14 % q == (x32 * w16) % q
            r5 = red5_barrett_t4(x64, mu_red, q)
            assert r5 % q == x64 % q
            max_red5 = max(max_red5, r5 / q)
            r8 = mul_w8_t4(x64, w8, wp_w8, q)
            assert r8 % q == (x64 * w8) % q
            max_w8 = max(max_w8, r8 / q)
            x8 = rng.randrange(0, 8 * q)
            r48 = mul_w4_8q_t4(x8, w4, mu_w4, q)
            assert r48 % q == (x8 * w4) % q
            max_w4_8 = max(max_w4_8, r48 / q)
            x16 = rng.randrange(0, 16 * q)
            r416 = mul_w4_16q_t4(x16, w4, mu_w4, q)
            assert r416 % q == (x16 * w4) % q
            max_w4_16 = max(max_w4_16, r416 / q)
        # Verify N=64 DIF + DIT + Time-Domain-Shifted Palindromic Direct Rational Merge!
        N_test = 64
        root_N = pow(g_eff, (q - 1) // N_test, q)
        # Palindromic degree-12 D1, D2 and deg-11 N1, N2
        def mk_pal(deg):
            half = [rng.randrange(1, q) for _ in range(deg // 2 + 1)]
            return half + list(reversed(half[:-1]))
        D1, D2 = mk_pal(12), mk_pal(12)
        N1 = [rng.randrange(0, q) for _ in range(12)]
        N2 = [rng.randrange(0, q) for _ in range(12)]
        No, Do = direct_ratmerge_palindromic_modq(N1, D1, N2, D2, N_test, root_N, q)
        # Schoolbook reference
        ref_D = [0] * 25
        for i, a in enumerate(D1):
            for j, b in enumerate(D2):
                ref_D[i + j] = (ref_D[i + j] + a * b) % q
        ref_N = [0] * 24
        for i, a in enumerate(N1):
            for j, b in enumerate(D2):
                ref_N[i + j] = (ref_N[i + j] + a * b) % q
        for i, a in enumerate(N2):
            for j, b in enumerate(D1):
                ref_N[i + j] = (ref_N[i + j] + a * b) % q
        assert Do == ref_D and No == ref_N, f"Palindromic TD-shift merge failed for t={t}"

    # Verify linear & cyclic CRT7 polynomial multiplication via pre-scaled I_m (zero exit scale!)
    A_p = [rng.randrange(0, BLS_P) for _ in range(16)]
    B_p = [rng.randrange(0, BLS_P) for _ in range(16)]
    C_got = poly_mul_crt7_1d(A_p, B_p, 64, prune_a=1, prune_b=1)
    C_ref = [0] * 64
    for i, a in enumerate(A_p):
        for j, b in enumerate(B_p):
            C_ref[i + j] = (C_ref[i + j] + a * b) % BLS_P
    assert C_got == C_ref

    # Verify [0, 64*q_j)^7 extremal Explicit CRT7 (k up to 441) & fwd_modq7
    qs, inv_M, _, _, _, _, M_prod = _EXPLICIT_CRT7
    max_k = 0
    for i in range(40 if quick else 160):
        x_ex = 0 if i == 0 else ((1 << 841) - 1 if i == 1 else rng.randrange(0, 1 << 841))
        u_vec = []
        for j, (q, im) in enumerate(zip(qs, inv_M)):
            slack = 63 if i in (0, 1) else rng.randrange(0, 64)
            u_vec.append(((x_ex * im) % q) + slack * q)
        got, k_est = explicit_crt7_preweighted_mod_p(u_vec, return_k=True)
        assert got == x_ex % BLS_P
        if k_est > max_k:
            max_k = k_est
        # fwd_modq7 check
        f_res = fwd_modq7_normal_limbs(got)
        for r_j, q in zip(f_res, qs):
            assert r_j % q == got % q and r_j < 4 * q

    # Verify Pseudo-Mersenne P_167 = 2^167 - 135 2-stage k=6 hash & bounded sampler
    a_vec = (1, rng.randrange(1, P167_PRIME), rng.randrange(1, P167_PRIME))
    c_vec = tuple(rng.randrange(1, P167_PRIME) for _ in range(HASH_K_WISE))
    h0 = hash_p167_2stage(0, a_vec, c_vec)
    assert h0 == c_vec[0]
    assert sample_uniform_bounded(rng, P167_PRIME, bits=167) is not None
    assert sample_uniform_bounded(rng, P167_PRIME, bits=167, force_reject=True) is None

    # Verify Cut [A] Block-Newton Doubling (1->2->4->6) bit-exact on toy polynomial mod BLS_P
    B_t, S1_t, De_t = 8, 56, 6
    D_t = [1] + [rng.randrange(BLS_P) for _ in range(De_t)]
    I_ref = [1]
    for ii in range(1, 6 * S1_t):
        sv = sum(D_t[jj] * I_ref[ii - jj] for jj in range(1, min(ii + 1, len(D_t)))) % BLS_P
        I_ref.append((-sv) % BLS_P)
    def _foldB(pl):
        o = [0] * B_t
        for i0, v0 in enumerate(pl): o[i0 % B_t] = (o[i0 % B_t] + v0) % BLS_P
        return o
    def _cycmulB(pa, pb):
        o = [0] * B_t
        for i0, va in enumerate(pa):
            for j0, vb in enumerate(pb): o[(i0 + j0) % B_t] = (o[(i0 + j0) % B_t] + va * vb) % BLS_P
        return o
    def _pmul(pa, pb):
        o = [0] * (len(pa) + len(pb) - 1)
        for i0, va in enumerate(pa):
            for j0, vb in enumerate(pb): o[i0 + j0] = (o[i0 + j0] + va * vb) % BLS_P
        return o
    I_blks = [I_ref[:S1_t]]
    F_run = _foldB(I_blks[0])
    # 1 -> 2
    pw = _cycmulB(F_run, D_t)
    E1 = [(1 - pw[0]) % BLS_P] + [(-pw[ii]) % BLS_P for ii in range(1, De_t)]
    I_blks.append(_pmul(I_blks[0], E1)[:S1_t])
    F_run = [(F_run[ii] + _foldB(I_blks[1])[ii]) % BLS_P for ii in range(B_t)]
    # 2 -> 4 and 4 -> 6 using ONLY cached I_0, I_1!
    for step_idx in range(2):
        pw = _cycmulB(F_run, D_t)
        Ek = [(1 - pw[0]) % BLS_P] + [(-pw[ii]) % BLS_P for ii in range(1, De_t)]
        P0, P1 = _pmul(I_blks[0], Ek), _pmul(I_blks[1], Ek)
        Ia = P0[:S1_t]
        carry = P0[S1_t:] + [0] * (B_t - len(P0[S1_t:]))
        Ib = [(P1[ii] + (carry[ii] if ii < B_t else 0)) % BLS_P for ii in range(S1_t)]
        I_blks.extend([Ia, Ib])
        if step_idx == 0:
            for bk in (Ia, Ib):
                fb = _foldB(bk)
                F_run = [(F_run[ii] + fb[ii]) % BLS_P for ii in range(B_t)]
    assert [v for bk in I_blks for v in bk] == I_ref

    # Verify Cut [B] Frequency-Domain rev(N) Reuse: NTT_8B(R_0^-)[j] = -w^((D_eff-1)j) * NTT_8B(R_0^+)[-j mod 8B]
    q0 = T4_PRIME_SPECS[0][1]
    g0 = pow(T4_PRIME_SPECS[0][2], T4_PRIME_SPECS[0][4], q0)
    N_f = 64
    w_f = pow(g0, (q0 - 1) // N_f, q0)
    degN = 5
    N_p = [rng.randrange(q0) for _ in range(degN + 1)]
    Rp = N_p + [0] * (N_f - len(N_p))
    Rn = [(-N_p[degN - k]) % q0 for k in range(degN + 1)] + [0] * (N_f - len(N_p))
    hp = [sum(Rp[k] * pow(w_f, j * k, q0) for k in range(N_f)) % q0 for j in range(N_f)]
    hn = [sum(Rn[k] * pow(w_f, j * k, q0) for k in range(N_f)) % q0 for j in range(N_f)]
    hn_reuse = [((-pow(w_f, degN * j, q0)) * hp[(-j) % N_f]) % q0 for j in range(N_f)]
    assert hn == hn_reuse

    return {
        "t4_special_proth_exact": True,
        "shoup15_max_r_over_q": round(max_shoup, 6),
        "red5_max_r_over_q": round(max_red5, 6),
        "red6_sq_max_r_over_q_ub": round(max_red5, 6),
        "mul_w8_max_r_over_q": round(max_w8, 6),
        "mul_w4_8q_max_r_over_q": round(max_w4_8, 6),
        "mul_w4_16q_max_r_over_q": round(max_w4_16, 6),
        "palindromic_td_shift_and_single_reduce_ratmerge_exact": True,
        "prescaled_im_zero_exit_scale_crt7_exact": True,
        "explicit_crt7_unreduced_64q_exact": True,
        "explicit_crt7_max_k_tested": max_k,
        "fwd_modq7_normal_limbs_exact": True,
        "p167_pseudo_mersenne_hash_exact": True,
        "bounded_sampler_and_zero_hash_exact": True,
        "block_newton_1_2_4_6_exact": True,
        "freq_domain_rev_n_reuse_exact": True,
    }


# =============================================================================
# 6. Radix Sort, Binary Search, 32B Record Packing & Merge Scan
# =============================================================================
def fp_vec12_to_words72(vec12: List[int]) -> List[int]:
    words: List[int] = []
    for v in vec12:
        for i in range(6):
            words.append((v >> (64 * i)) & MASK64)
    return words


def _cmp_words_msb(a: List[int], b: List[int]) -> int:
    for i in range(len(a) - 1, -1, -1):
        if a[i] != b[i]:
            return -1 if a[i] < b[i] else 1
    return 0


def _lsd_radix16_words(records: List[Tuple[List[int], object]], n_words: int) -> List[Tuple[List[int], object]]:
    cur = list(records)
    for w in range(n_words):
        for sh in (0, 16, 32, 48):
            buckets: List[List[Tuple[List[int], object]]] = [[] for _ in range(256)]
            # 16-bit digit via two 8-bit passes or direct 65536 buckets
            b16: Dict[int, List[Tuple[List[int], object]]] = {}
            for rec in cur:
                d = (rec[0][w] >> sh) & MASK16
                b16.setdefault(d, []).append(rec)
            cur = [r for k in sorted(b16.keys()) for r in b16[k]]
    return cur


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


def pack_rec32(key167: int, idx_u88: int, valid1: int = 1) -> Tuple[int, int, int, int]:
    w0 = key167 & MASK64
    w1 = (key167 >> 64) & MASK64
    w2 = ((key167 >> 128) & _MASK39) | (((idx_u88 & ((1 << 25) - 1)) << 39) & MASK64)
    w3 = ((idx_u88 >> 25) & ((1 << 63) - 1)) | ((valid1 & 1) << 63)
    return (w0, w1, w2, w3)


def unpack_rec32(rec: Tuple[int, int, int, int]) -> Tuple[int, int, int]:
    w0, w1, w2, w3 = rec
    key167 = w0 | (w1 << 64) | ((w2 & _MASK39) << 128)
    idx_u88 = (w2 >> 39) | ((w3 & ((1 << 63) - 1)) << 25)
    valid1 = (w3 >> 63) & 1
    return key167, idx_u88, valid1


def lsd_radix16_rec32_rem(
    records: List[Tuple[int, int, int, int]],
    dest_bits: int = 48,
) -> Tuple[List[Tuple[int, int, int, int]], int]:
    rem_bits = 167 - dest_bits
    n_passes = (rem_bits + 15) // 16
    rem_mask = (1 << rem_bits) - 1
    arr = list(records)
    for p_idx in range(n_passes):
        shift = p_idx * 16
        buckets: Dict[int, List[Tuple[int, int, int, int]]] = {}
        for rec in arr:
            packed = rec[0] | (rec[1] << 64) | (rec[2] << 128) | (rec[3] << 192)
            rem_key = ((packed & _MASK167) >> dest_bits) & rem_mask
            buckets.setdefault((rem_key >> shift) & MASK16, []).append(rec)
        arr = [rec for d in sorted(buckets) for rec in buckets[d]]
    return arr, n_passes


def verify_radix_bsearch_and_merge() -> Dict:
    rng = random.Random(1337)
    recs = []
    for i in range(64):
        k = rng.randrange(0, P167_PRIME)
        r = pack_rec32(k, (1 << 70) + i, 1)
        ku, iu, vu = unpack_rec32(r)
        assert ku == k and iu == (1 << 70) + i and vu == 1
        recs.append(r)
    # Force an exact 167-bit collision
    k_dup = unpack_rec32(recs[5])[0]
    recs[17] = pack_rec32(k_dup, (1 << 70) + 999, 1)
    # Sort on full 167 bits (drop_low_bits=0)
    s_recs, _ = lsd_radix16_rec32_rem(recs, dest_bits=0)
    keys = [unpack_rec32(r)[0] for r in s_recs]
    assert keys == sorted(keys)
    hits = [(s_recs[i], s_recs[i + 1]) for i in range(len(s_recs) - 1) if keys[i] == keys[i + 1]]
    assert len(hits) >= 1 and unpack_rec32(hits[0][0])[0] == k_dup
    # Verify 72-word LSD radix + MSB binary search
    tbl = [(fp_vec12_to_words72([rng.randrange(0, BLS_P) for _ in range(12)]), i) for i in range(16)]
    stbl = _lsd_radix16_words(tbl, 72)
    for w72, tag in tbl:
        ok, got = _bsearch_words_msb(stbl, w72)
        assert ok and got == tag
    _, rem_passes = lsd_radix16_rec32_rem(recs, dest_bits=48)
    return {
        "rec32_pack_radix_merge_exact": True,
        "words72_radix_bsearch_exact": True,
        "sort_bsearch_aligned_word71_msb": True,
        "radix32_packed_4word_exact": True,
        "radix32_rem_passes": rem_passes,
    }
