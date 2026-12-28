#!/usr/bin/env python3
"""Exact zero-float outward-rounded AArch64 instruction ledger for Direct-Box Zero-Shell on NIST P-256.

Pure Python 3 standard library. Uses exact integer arithmetic and outward-rounded
FP72/FP48 interval arithmetic for every parameter, upper bound, peak memory figure,
and final claimed score time_log2 = log2(W), W = R / 1000 (C = 1,000 scalar 64-bit
AArch64 instruction equivalents per reference unit).
"""
from __future__ import annotations

from fractions import Fraction
import functools
import json
import math
from typing import Any, Dict, Tuple

# Exact NIST P-256 (secp256r1) parameters from SEC 2 v2.0 Section 2.4.2 / target-profile.json
P256_P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
P256_R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
P256_A = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFC
P256_B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
P256_PX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
P256_PY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
P256_COFACTOR = 1
REF_UNIT_C = 1000

# Fixed-point interval arithmetic (zero IEEE-754 floats anywhere in certified bounds)
FP_BITS = 72
FP_SCALE = 1 << FP_BITS
S48 = 1 << 48
DUSART_X2 = 3_594_641
DUSART_SAFE_EXP = 22  # 2^22 = 4,194,304 > DUSART_X2


def ceil_div(num: int, den: int) -> int:
    if den <= 0:
        raise ValueError("den must be positive")
    return (num + den - 1) // den


def ceil_kth_root(x: int, k: int) -> int:
    if x <= 1 or k <= 1:
        return x
    lo = 1
    hi = 1 << ceil_div(x.bit_length(), k)
    while lo < hi:
        mid = (lo + hi) // 2
        if pow(mid, k) >= x:
            hi = mid
        else:
            lo = mid + 1
    assert pow(lo, k) >= x and pow(lo - 1, k) < x
    return lo


def _ln_unit_frac_fp72(z: Fraction, terms: int = 56) -> Tuple[int, int]:
    assert 1 <= z <= 2
    if z == 1:
        return 0, 0
    num = z.numerator - z.denominator
    den = z.numerator + z.denominator
    u_lo = (num * FP_SCALE) // den
    u_hi = u_lo if (num * FP_SCALE) % den == 0 else u_lo + 1
    u2_lo = (u_lo * u_lo) // FP_SCALE
    u2_hi = ceil_div(u_hi * u_hi, FP_SCALE)
    s_lo = s_hi = 0
    p_lo, p_hi = u_lo, u_hi
    for j in range(terms):
        d = 2 * j + 1
        s_lo += (2 * p_lo) // d
        s_hi += ceil_div(2 * p_hi, d)
        p_lo = (p_lo * u2_lo) // FP_SCALE
        p_hi = ceil_div(p_hi * u2_hi, FP_SCALE)
    # Since u <= 1/3, sum_{j>=terms} 2 u^{2j+1}/(2j+1) <= (2 u^{2t+1}/(2t+1)) * (1/(1 - 1/9)) = (9/4) u^{2t+1}/(2t+1)
    rem_hi = ceil_div(9 * p_hi, 4 * (2 * terms + 1))
    return s_lo, s_hi + rem_hi


def _atan_inv_fp72(q: int, terms: int = 36) -> Tuple[int, int]:
    q2 = q * q
    s_lo = s_hi = 0
    p_lo = FP_SCALE // q
    p_hi = ceil_div(FP_SCALE, q)
    for j in range(terms):
        d = 2 * j + 1
        t_lo = p_lo // d
        t_hi = ceil_div(p_hi, d)
        if j % 2 == 0:
            s_lo += t_lo
            s_hi += t_hi
        else:
            s_lo -= t_hi
            s_hi -= t_lo
        p_lo //= q2
        p_hi = ceil_div(p_hi, q2)
    rem = ceil_div(p_hi, 2 * terms + 1)
    return s_lo - rem, s_hi + rem


LN2_72_LO, LN2_72_HI = _ln_unit_frac_fp72(Fraction(2), terms=56)
_A5_LO, _A5_HI = _atan_inv_fp72(5, 36)
_A239_LO, _A239_HI = _atan_inv_fp72(239, 18)
PI_72_LO = 16 * _A5_LO - 4 * _A239_HI
PI_72_HI = 16 * _A5_HI - 4 * _A239_LO

LN2_48 = (LN2_72_LO >> 24, ceil_div(LN2_72_HI, 1 << 24))
INV_LN2_48 = ((FP_SCALE * S48) // LN2_72_HI, ceil_div(FP_SCALE * S48, LN2_72_LO))
PI_48 = (PI_72_LO >> 24, ceil_div(PI_72_HI, 1 << 24))


def fp48_add(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


def fp48_sub(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] - b[1], a[1] - b[0])


def fp48_scale_int(a: Tuple[int, int], k: int) -> Tuple[int, int]:
    return (a[0] * k, a[1] * k) if k >= 0 else (a[1] * k, a[0] * k)


def fp48_mul_pos(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    assert a[0] >= 0 and b[0] >= 0
    return ((a[0] * b[0]) >> 48, ceil_div(a[1] * b[1], S48))


def fp48_div_pos(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    assert a[0] >= 0 and b[0] > 0
    return ((a[0] << 48) // b[1], ceil_div(a[1] << 48, b[0]))


def _build_log2_tab_256() -> Tuple[Tuple[int, int], ...]:
    tab = []
    for j in range(256):
        lo, hi = _ln_unit_frac_fp72(Fraction(256 + j, 256), terms=40)
        l2_lo = (lo * S48) // LN2_72_HI
        l2_hi = ceil_div(hi * S48, LN2_72_LO)
        tab.append((l2_lo, l2_hi))
    return tuple(tab)


LOG2_TAB_256_FP48 = _build_log2_tab_256()


def _exp_neg_unit_ub_fp48(x_fp48: int) -> int:
    # Upper bound on exp(-x / 2^48) for 0 <= x <= 2^48 using alternating Taylor series
    assert 0 <= x_fp48 <= S48
    if x_fp48 == 0:
        return S48
    s_hi = S48
    p_lo = p_hi = S48
    for j in range(1, 20):
        dj = S48 * j
        p_lo = (p_lo * x_fp48) // dj
        p_hi = ceil_div(p_hi * x_fp48, dj)
        if j & 1:
            s_hi -= p_lo
        else:
            s_hi += p_hi
    return s_hi + 2


def _build_exp_neg_tables() -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    e1_ub = _exp_neg_unit_ub_fp48(S48)
    e_int = [S48]
    cur = S48
    for _ in range(1, 64):
        cur = ceil_div(cur * e1_ub, S48)
        e_int.append(cur)
    e_q = [S48]
    for q in range(1, 256):
        e_q.append(_exp_neg_unit_ub_fp48(q << 40))
    return tuple(e_int), tuple(e_q)


EXP_NEG_INT_UB_48, EXP_NEG_Q256_UB_48 = _build_exp_neg_tables()


def exp_neg_ub_fp48(x_fp48: int) -> int:
    if x_fp48 <= 0:
        return S48
    k = x_fp48 >> 48
    if k >= 63:
        return 1
    rem = x_fp48 & (S48 - 1)
    e_k = EXP_NEG_INT_UB_48[k]
    if rem == 0:
        return e_k
    q = rem >> 40
    r = rem & ((1 << 40) - 1)
    base_ub = ceil_div(e_k * EXP_NEG_Q256_UB_48[q], S48) if q > 0 else e_k
    if r == 0:
        return base_ub
    s_hi = S48
    p_lo = p_hi = S48
    for j in range(1, 8):
        dj = S48 * j
        p_lo = (p_lo * r) // dj
        p_hi = ceil_div(p_hi * r, dj)
        if j & 1:
            s_hi -= p_lo
        else:
            s_hi += p_hi
    return ceil_div(base_ub * s_hi, S48)


def log2_unit_fp48(y_lo: int, y_hi: int, k: int) -> Tuple[int, int]:
    assert S48 <= y_lo <= y_hi <= 2 * S48
    if y_lo == S48 and y_hi == S48:
        return (k << 48, k << 48)
    j = min(255, (y_lo - S48) >> 40)
    b = (256 + j) << 40
    u_lo = ((y_lo - b) << 64) // (y_lo + b)
    u_hi = ceil_div((y_hi - b) << 64, y_hi + b)
    u2_lo = (u_lo * u_lo) >> 64
    u2_hi = ceil_div(u_hi * u_hi, 1 << 64)
    s_lo, s_hi = 2 * u_lo, 2 * u_hi
    p_lo, p_hi = u_lo, u_hi
    for d in (3, 5, 7, 9):
        p_lo = (p_lo * u2_lo) >> 64
        p_hi = ceil_div(p_hi * u2_hi, 1 << 64)
        s_lo += (2 * p_lo) // d
        s_hi += ceil_div(2 * p_hi, d)
    p_hi = ceil_div(p_hi * u2_hi, 1 << 64)
    # Remainder bound for |u| <= 1/512: factor <= 1 / (1 - 1/262144) < 3/2
    s_hi += ceil_div(3 * p_hi, 11)
    t_lo, t_hi = LOG2_TAB_256_FP48[j]
    l2_lo = t_lo + ((s_lo * INV_LN2_48[0]) >> 64)
    l2_hi = t_hi + ceil_div(s_hi * INV_LN2_48[1], 1 << 64)
    return ((k << 48) + l2_lo, (k << 48) + l2_hi)


@functools.lru_cache(maxsize=65536)
def log2_pos_int_fp48(x: int) -> Tuple[int, int]:
    assert x >= 1
    k = x.bit_length() - 1
    if x == (1 << k):
        return (k << 48, k << 48)
    if k >= 48:
        sh = k - 48
        y_lo = x >> sh
        y_hi = y_lo if (x & ((1 << sh) - 1)) == 0 else y_lo + 1
    else:
        y_lo = y_hi = x << (48 - k)
    return log2_unit_fp48(y_lo, y_hi, k)


def log2_fp48_val(v: Tuple[int, int]) -> Tuple[int, int]:
    assert v[0] > 0
    lo_iv = log2_pos_int_fp48(v[0])
    hi_iv = log2_pos_int_fp48(v[1])
    return (lo_iv[0] - (48 << 48), hi_iv[1] - (48 << 48))


def fp48_add_l2(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    if x[0] >= y[1]:
        d_lo = x[0] - y[1]
        if d_lo >= (50 << 48):
            # ceil(log2(1 + 2^-50) * 2^48) = ceil(0.25 / ln 2) = 1 <= 2
            return (x[0], x[1] + 2)
        ub_r = exp_neg_ub_fp48((d_lo * LN2_48[0]) >> 48)
        return (x[0], x[1] + log2_fp48_val((S48, S48 + ub_r))[1])
    if y[0] >= x[1]:
        return fp48_add_l2(y, x)
    return (max(x[0], y[0]), max(x[1], y[1]) + S48)


def fp48_ceil_decimal_str(val_fp48: int, digits: int = 12) -> Tuple[str, Fraction]:
    """Strictly outward-upward decimal rounding of val_fp48 / 2^48."""
    scale = 10 ** digits
    num = ceil_div(val_fp48 * scale, S48)
    assert num * S48 >= val_fp48 * scale
    sign = "" if num >= 0 else "-"
    av = abs(num)
    return f"{sign}{av // scale}.{av % scale:0{digits}d}", Fraction(num, scale)


# Dusart (2010) Thm. 5.2 certified Chebyshev / Abel prime-sum bounds (X >= 2^22 > 3,594,641)
def dusart_theta_lb_fp48(l2X: Tuple[int, int]) -> Tuple[int, int]:
    assert l2X[0] >= (DUSART_SAFE_EXP << 48)
    lnX = fp48_mul_pos(l2X, LN2_48)
    lnX2 = fp48_mul_pos(lnX, lnX)
    fac = fp48_sub((S48, S48), fp48_div_pos((S48, S48), lnX2))
    assert fac[0] > 0
    return fp48_add(l2X, log2_fp48_val(fac))


def dusart_sum_p_ub_log2_fp48(l2X: Tuple[int, int]) -> Tuple[int, int]:
    assert l2X[0] >= (DUSART_SAFE_EXP << 48)
    lnX = fp48_mul_pos(l2X, LN2_48)
    fac_1 = fp48_add((S48, S48), fp48_div_pos((S48, S48), lnX))
    main_l2 = fp48_add(
        fp48_sub(fp48_scale_int(l2X, 2), log2_fp48_val(fp48_scale_int(lnX, 2))),
        log2_fp48_val(fac_1),
    )
    return (main_l2[0], main_l2[1] + (1 << 32))


def certified_crt_X_and_sum_p_dusart_fp48(
    l2_Breq: Tuple[int, int],
    E_excl: int,
) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    # Requires prod_{q <= X, q not excluded} q > 2 * B_req + 1, i.e., theta(X) > ln(2 * B_req + 1) + E_excl * ln(X).
    # Note: 2 * B_req + 1 <= 3 * B_req for B_req >= 1; ln(3) < 1.10 < 2.
    l2_termB = fp48_add(l2_Breq, (S48, S48))  # log2(2*B_req + 1) <= log2(B_req) + 2 (using +1 +1 inside RHS)
    l2_base = fp48_add(l2_termB, (S48, S48))  # >= log2(4 * B_req)
    # Convert log2(ln(4*B_req)) = log2(l2_base * ln(2))
    l2_rhs_log = fp48_add(log2_fp48_val(l2_base), log2_fp48_val(LN2_48))
    l2_X_val = max(DUSART_SAFE_EXP << 48, l2_rhs_log[1] + S48)
    for _ in range(6):
        l2X_iv = (l2_X_val, l2_X_val)
        lnX_iv = fp48_mul_pos(l2X_iv, LN2_48)
        l2_excl = fp48_add(log2_pos_int_fp48(max(1, E_excl)), log2_fp48_val(lnX_iv))
        l2_rhs = fp48_add_l2(l2_rhs_log, l2_excl)
        lnX2_iv = fp48_mul_pos(lnX_iv, lnX_iv)
        inv_lnX2 = fp48_div_pos((S48, S48), lnX2_iv)
        fac_lo = S48 - inv_lnX2[1]
        assert fac_lo > 0
        inv_fac = fp48_div_pos((S48, S48), (fac_lo, fac_lo))
        l2_X_val = max(DUSART_SAFE_EXP << 48, l2_rhs[1] + log2_fp48_val(inv_fac)[1] + (1 << 20))
    l2X_cert = (l2_X_val, l2_X_val)
    assert l2X_cert[0] >= (DUSART_SAFE_EXP << 48)
    lnX_f = fp48_mul_pos(l2X_cert, LN2_48)
    l2_excl_f = fp48_add(log2_pos_int_fp48(max(1, E_excl)), log2_fp48_val(lnX_f))
    l2_rhs_f = fp48_add_l2(l2_rhs_log, l2_excl_f)
    # dusart_theta_lb_fp48 returns log2(theta(X))
    l2_lhs_f = dusart_theta_lb_fp48(l2X_cert)
    assert l2_lhs_f[0] >= l2_rhs_f[1], "Certified Dusart theta inequality failed"
    sum_p_l2 = dusart_sum_p_ub_log2_fp48(l2X_cert)
    return l2X_cert, sum_p_l2


# Self-contained alpha = 1/8, s = 2 nested power-of-2 Gaussian-envelope 1D node counts
def env18_band_p2(m_eff: int) -> int:
    # D_0 >= sqrt((32/pi)*(m_eff*ln2 + 4)) + 2  (32*ln2/pi = 7.06034 <= 707/100; 128/pi = 40.74 <= 41)
    d0_ceil = math.isqrt(ceil_div(707 * m_eff, 100) + 41) + 3
    d0_p2 = 1 << (d0_ceil - 1).bit_length()
    # xi_max >= sqrt((7/(8*pi))*(m_eff*ln2 + 12)) + 1 (7*ln2/(8*pi) = 0.19306 <= 194/1000; 84/(8*pi) = 3.34 <= 4)
    # Scaled by 1000 => sqrt(194_000 * m_eff + 4_000_000) + 1000
    xi_1000 = math.isqrt(194_000 * m_eff + 4_000_000) + 1000
    return 2 * ceil_div(xi_1000 * d0_p2, 1000)


def env18_coarse_p2(m_eff: int) -> int:
    # D_c >= sqrt((16/pi)*(m_eff*ln2 + 6)) + 2 (16*ln2/pi = 3.53017 <= 354/100; 96/pi = 30.56 <= 31)
    dc_ceil = math.isqrt(ceil_div(354 * m_eff, 100) + 31) + 3
    dc_p2 = 1 << (dc_ceil - 1).bit_length()
    xi_1000 = math.isqrt(194_000 * m_eff + 4_000_000) + 1000
    return 2 * ceil_div(xi_1000 * dc_p2, 1000) + 1


def env18_cur_n(m_eff: int, two_Js: int) -> int:
    return env18_coarse_p2(m_eff) + two_Js * env18_band_p2(m_eff)


def env18_smolyak_fp48(D: int, M_req: int, J_s: int, shift_bits: int) -> Tuple[Tuple[int, int], int]:
    # Exact Chernoff generating-function upper bound for distinct nested nodes:
    #   N_grid <= exp(lam * M_req) * (sum_{m=1}^{inf} (n(m) - n(m-1)) * exp(-lam * m))^D
    # with Q_0 = 0 (n(0) = 0), strictly non-decreasing n(m), and exact integral tail above m_cap.
    lam_lo = (D << 48) // M_req
    assert lam_lo > 0
    m_cap = max(128, ceil_div(48 << 48, lam_lo))
    assert m_cap <= 20000, f"m_cap too large: {m_cap}"
    two_Js = 2 * J_s
    Fx_ub = 0
    prev_n = 0
    for m in range(1, m_cap + 1):
        cur_n = env18_cur_n(m + shift_bits, two_Js)
        assert cur_n >= prev_n
        if cur_n > prev_n:
            Fx_ub += (cur_n - prev_n) * exp_neg_ub_fp48(m * lam_lo)
            prev_n = cur_n
    # Strict linear upper bound on env18_cur_n(m_eff, two_Js) for all m_eff >= 1:
    #   d0_p2 <= 2 * (sqrt(8*m_eff + 41) + 4), xi_max <= sqrt(0.194*m_eff + 4) + 2
    #   => env18_band_p2(m_eff) <= 4*(sqrt(0.194*m_eff+4)+2)*(sqrt(8*m_eff+41)+4) + 2 <= 16 * m_eff + 256
    #   Verified at m_eff = m_cap + shift_bits + 1 and asymptotically (4*sqrt(0.194*8) = 4.98 < 16).
    C_slope = (two_Js + 1) * 16
    assert env18_cur_n(m_cap + shift_bits + 1, two_Js) <= C_slope * (m_cap + shift_bits + 16)
    e_tail = exp_neg_ub_fp48(m_cap * lam_lo)
    t1 = ceil_div((m_cap + shift_bits + 16) * S48, lam_lo)
    t2 = ceil_div(S48 * S48, lam_lo * lam_lo)
    Fx_ub += C_slope * ceil_div(e_tail * (t1 + t2), S48)
    l2_Fx = log2_fp48_val((Fx_ub, Fx_ub))
    # Multiply by e^{lam_lo * M_req} <= e^D (since lam_lo = floor(D * 2^48 / M_req) <= D * 2^48 / M_req)
    res = fp48_add(fp48_scale_int(l2_Fx, D), fp48_scale_int(INV_LN2_48, D))
    return (res[0], res[1] + 4), m_cap


def a64_mul_insns(P_bits: int) -> int:
    # Schoolbook 64-bit limb multiplication of w = ceil(P_bits / 64) limbs:
    # each limb pair (mul, umulh, 2x adc/add, loads/stores/loop) <= 16 scalar AArch64 instructions.
    w = ceil_div(P_bits, 64)
    return 16 * w * w + 16 * w


def a64_div_insns(P_bits: int) -> int:
    w = ceil_div(P_bits, 64)
    return 16 * P_bits * w


def compute_p256_direct_box_ledger(a: int = 7) -> Dict[str, Any]:
    """Compute exact certified NIST P-256 Direct-Box Zero-Shell (unshifted, strip-free) parameters and score."""
    if a < 2:
        raise ValueError("a must be >= 2")
    # Verify exact P-256 curve order properties (r = 256-bit prime, r == 1 mod 4, h = 1)
    assert P256_P.bit_length() == 256 and P256_R.bit_length() == 256
    assert P256_P % 4 == 3 and P256_R % 4 == 1 and P256_R != P256_P
    assert P256_COFACTOR == 1

    B = ceil_kth_root(P256_R, a)
    assert B >= 3
    s_cols = 2 * a
    m_net = 2 * a
    m_marks = 4 * a
    s_lat = 2 * a + 4
    D_tot = 2 * a + 4
    net_mult = 4

    # Unshifted digits u_m, v_m in [0, B) => zero extra offset points O_box, exact <= a^2 disjoint prefix boxes
    M_inf = B + 2
    S_2 = s_cols * M_inf * M_inf + 2
    H_r = s_cols * M_inf + 2
    deg_wt_D_net = 4 * m_net + (m_net * (m_net - 1)) // 2
    deg_wt_1net = 16 * H_r * H_r + S_2 + (M_inf * M_inf) * deg_wt_D_net
    K = 2 * net_mult * deg_wt_1net + 4 * m_marks
    # Exact algebraic S-degree bound for h_I(S) = D_alg(S) * g_I(S) in F_p[S] (zero unformalized constant):
    #   deg_S(D_alg) = 6*a*(a-1)*M_inf^2, 4-factor cuspidal limit sum d_{v_i}/2 <= (a^2+4a)*M_inf^2,
    #   [t^d] (d<=4) <= 8, prod_{i in I} y_i^2 = prod f_i <= 3*m_marks = 12a => total <= (7a^2 - 2a)*M_inf^2 + 12a + 8.
    assert (7 * a * a - 2 * a) * M_inf * M_inf + 12 * a + 8 <= 4 * deg_wt_1net

    # Strict L_max so BOTH k = +(L_max + 1) and k = -(L_max + 1) satisfy k*(k-1)/2 > K
    L_max = (math.isqrt(1 + 8 * K) - 1) // 2 + 1
    assert (L_max * (L_max + 1)) // 2 > K
    assert ((L_max + 1) * (L_max + 2)) // 2 > K

    E_star = 32 * K
    E_q = 2 * (L_max + 1) * (L_max + 2)
    # Conservative non-Paley exponent upper bounds across all 4 Stange rank-s_cols factors + Xi^{j^2 + k^2}:
    # - D_net_sym(S) includes prod_{m=1}^{4a} U_m^{(K)}(S)^{E_{U,m}} with E_{U,m} = 2*L_max*M_inf + (5a-4)*M_inf^2
    #   using exact field inverse U_m^{(K)}(S_0)^{-1} mod p (no independent (U_i^{-1})^{(K)} polynomial!).
    #   Sum over all 4a base points: E_kv = 16a*L_max*M_inf covers E_{U,m}'s k-part + |k_i v_{i,m}|;
    #   E_U = 10*s_cols^2*M_inf^2 = 40a^2*M_inf^2 covers 4a*2*(5a-4)*M_inf^2 = (40a^2-32a)*M_inf^2.
    # - D_net_sym(S) uses Theta(U^{-1})=-U^{-1}Theta(U), Theta(U_m^{-1}U_n^{+-1})=-(U_m U_n^{-+1})^{-1}Theta(U_m U_n^{-+1}):
    #   max net Theta exp <= (21a^2-12a)*M_inf^2 <= E_diag+E_off.
    # - E_tp covers tau_S(S) := c_S(S)*(-tilde_theta'(0;q(S))) numerator exp d_tot in [-5a^2*M_inf^2-4, 12a*M_inf^2-4];
    #   multiplying by tau_S^{5a^2*M_inf^2+4} yields net exp in [0, (5a^2+12a)*M_inf^2] <= 24a^2*M_inf^2.
    E_kv = 8 * s_cols * L_max * M_inf
    E_diag = 4 * s_cols * s_cols * M_inf * M_inf
    E_off = 2 * s_cols * (s_cols - 1) * M_inf * M_inf
    assert (21 * a * a - 12 * a) * M_inf * M_inf <= E_diag + E_off
    E_xi = s_cols * M_inf * M_inf + s_cols * (s_cols - 1) * M_inf * M_inf
    E_U = 10 * s_cols * s_cols * M_inf * M_inf
    assert (40 * a * a - 32 * a) * M_inf * M_inf <= E_U
    E_tp = 6 * s_cols * s_cols * M_inf * M_inf
    assert (5 * a * a + 12 * a) * M_inf * M_inf <= E_tp
    E_lin = 4 * s_cols * M_inf + 16 * L_max + 32
    W_nonlam_max = E_kv + E_diag + E_off + E_xi + E_U + E_tp + E_lin

    # Exact S-degree upper bound for T_{L, sigma}(S) using truncated degree-K polynomials q^{(K)}(S), U_i^{(K)}(S), etc.
    N_0 = 1 + E_star + K * (E_q + W_nonlam_max)
    # Distinct base polynomials / Thue bases (exact itemized count = 16a^2 + 42a + 31 <= 16a^2 + 48a + 48;
    #   no separate (U_i^{-1})^{(K)} basis because exact field inverse U_i^{(K)}(S_0)^{-1} mod p is used):
    #   (4a^2 - 2a) pairwise Theta(U_m U_n) + (4a^2 - 2a) pairwise Theta(U_m U_n^{-1}) + (4a^2 - 2a) pairwise (x_m(S)-x_n(S))
    #   + 28a unary (4a each of x_i, y_i^{(K)}, U_i^{(K)}, f_i, Theta(U_i), Theta(U_i)^{-1}, tzeta^{(K)}(w_i))
    #   + 8 globals (q^{(K)}, E_2^{(K)}, E_4^{(K)}, c_S^{(K)}, tilde_theta'^{(K)}, tau_S^{(K)}, A(S), B(S))
    #   + (2a - 1) (Xi^{B^{m+m'}}) + (4a^2 + 2a) S=1 base-change constants c(v)
    #   + 16a (4 jet coeffs per Lambda_{W,m}(t)) + 24 aux (s_P, s_Q, a_E, b_E, r_0, c_k, etc.).
    n_bases = 16 * a * a + 48 * a + 48
    assert 16 * a * a + 42 * a + 31 <= n_bases
    max_coord = max(B, 2 * L_max + 1) + 2
    L_box_bits = max_coord.bit_length()

    # S-independent Stange base-change ratio c(v) = W_{(u,v)}(P,Q) / W_{(v)}(R) in F_p^x across 4 factors:
    E_conv = 6 * s_cols * s_cols * M_inf * M_inf
    # Exact integer sum height |Z| using Thue sqrt(p) rational half-lifting (|num|, den <= floor(sqrt(p)) < 2^128;
    # b_m^{E-e_m} denominator clearing keeps every base factor <= 2^129; use 130 bits/base
    # + |Box| (s_cols*L_box_bits) + |[-L_max,L_max]^4| (4*L_box_bits) + quartic moment (4*L_box_bits)).
    # No Farey nodes needed: q(S_0), U_i(S_0), and c(v) bases are lifted directly from F_p via Thue.
    LamZ_bits = (E_q + W_nonlam_max + E_conv) * 130 + (s_cols + 8) * L_box_bits + 32
    # Excluded primes <= X_crt: p, r, 2, plus prime divisors of <= 2*n_bases Thue integers (<= 130 bits each),
    # plus prime divisors of up to 2*n_bases non-zero base/curve constants of size <= p (<= 260 bits each).
    E_excl = (4 * n_bases + 16) * 260
    l2_Xcrt, sum_p_l2 = certified_crt_X_and_sum_p_dusart_fp48((LamZ_bits << 48, LamZ_bits << 48), E_excl)

    # Odd-conjugate character pairing: for odd prime q, number of evaluations is (q-1)/4 (q==1 mod 4)
    # or (q+1)/4 (q==3 mod 4), always <= (q+1)/4.
    # For X >= 2^22: sum_{q <= X} (q+1)/4 <= 0.25 * sum q + pi(X)/4 <= 0.251 * sum q (verified at X = 2^22 in experiment.py; pi(X)/sum q < 2e-6 for X >= 2^22).
    # Use conservative subtraction of 1.99 bits (< log2(1/0.251) = 1.99424...).
    Pi_crt_iv = (sum_p_l2[0] - (2 << 48), sum_p_l2[1] - ((199 * S48) // 100))

    # Fixed-point precision per CRT prime character sum: error < 2 / q^2 => 2 * ceil(log2 X_crt) + 8 bits
    P_0 = 8 + 2 * ceil_div(l2_Xcrt[1], S48)
    e4_moms = math.comb(2 * a + 8, 4) - 1
    boxes_max = a * a

    # Target amplitude precision base: |Box| * (2*L_max+3)^4 * max_coord^4 * 2^{P_0 + 24}
    l2_Bstar = fp48_add(
        fp48_add(
            fp48_scale_int(log2_pos_int_fp48(B + 2), s_cols),
            fp48_scale_int(log2_pos_int_fp48(2 * L_max + 3), 4),
        ),
        fp48_scale_int(log2_pos_int_fp48(max_coord), 4),
    )
    Lam0_base = ceil_div(l2_Bstar[1] + ((P_0 + 24) << 48), S48)

    # Self-contained alpha = 1/8, s = 2 nested power-of-2 Gaussian-envelope Smolyak fixed point
    Lam0 = Lam0_base + D_tot * 24 + 128
    M_req = max(4 * D_tot, Lam0_base + D_tot * 2 + 192)
    J_s = 0
    shift_bits = 0
    l2_Ngrid = (0, 0)
    m_cap_used = 0
    for _ in range(10):
        binom_bits = math.comb(M_req, D_tot).bit_length()
        need_M = max(4 * D_tot, Lam0_base + D_tot * 2 + binom_bits + 32)
        A0_bits = ceil_div((need_M + 16).bit_length() + 1, 2) + 1
        J_s = L_box_bits + A0_bits + 4
        # Extra +20 bits covers L_box, (2*J_s+4), and max_x (1+|x|)^4 * e^{-pi x^2 / 16}
        shift_bits = L_box_bits + (2 * J_s + 4).bit_length() + 20
        l2_Ngrid, m_cap_used = env18_smolyak_fp48(D_tot, M_req, J_s, shift_bits)
        # Weight L^1 bound: (||h_c||_1 + 2*J_s*||g_hat||_1) <= 1.12 + 0.54*J_s <= J_s + 2 => Delta <= 2*J_s + 4
        amp = D_tot * (2 * J_s + 4).bit_length() + binom_bits + 32
        need_Lam0 = Lam0_base + amp + 16
        if M_req >= need_M and Lam0 >= need_Lam0:
            break
        M_req = max(M_req, need_M + 16)
        Lam0 = max(Lam0, need_Lam0 + 16)
    else:
        raise RuntimeError("Smolyak fixed point did not converge")

    # Verify strict convergence invariants
    assert M_req >= 4 * D_tot
    assert M_req >= Lam0_base + D_tot * 2 + math.comb(M_req, D_tot).bit_length() + 32
    assert Lam0 >= Lam0_base + D_tot * (2 * J_s + 4).bit_length() + math.comb(M_req, D_tot).bit_length() + 32
    # Check coarse + fine telescoping cutoff: 2^{J_s} >= 2 * sqrt((M_req*ln2 + 8)/pi) * max_coord
    assert 2 * J_s >= 2 * L_box_bits + (M_req + 16).bit_length()

    # Self-contained Section 5: Sp_{2s}(Z) Siegel-LLL (delta = 0.98) + exact real perturbation (K, Q_t, c_t = 0)
    # + direct Fincke-Pohst enumeration over the shared ellipsoid for all poly_dim = binom(s + 4, 4) moments.
    poly_dim = math.comb(s_lat + 4, 4)
    assert e4_moms == poly_dim - 1
    m_y_bits = 2 * L_box_bits + 3
    M_y_bits = max(2 * J_s - 3, m_y_bits)
    det_ratio_bits = s_lat * (M_y_bits + m_y_bits)
    # log2(4/3) = 0.415037... > 415/1000
    T_max = ceil_div(det_ratio_bits * 1000, 415)
    # lambda_max(H_0) <= 2^{M_y_bits} * (1 + (1 + s/2)^2) <= 2^{M_y_bits + 2*bit_length(s+2)}
    assert 1 + (1 + s_lat // 2) ** 2 <= (1 << (2 * (s_lat + 2).bit_length()))
    lam_max_H0_bits = M_y_bits + 2 * (s_lat + 2).bit_length()
    # At termination (delta = 0.98 => delta - 1/4 = 0.73; y_1^* >= 1/sqrt(2), y_i^* >= 0.73^{i-1}/sqrt(2)):
    #   log2(1/0.73) = 0.45403... < 455/1000, log2(1.5) = 0.58496... < 585/1000
    lam_min_Yfin_inv_bits = 1 + ceil_div((s_lat - 1) * 455, 1000) + ceil_div(2 * s_lat * 585, 1000)
    lam_max_Yfin_bits = 2 * s_lat.bit_length() + M_y_bits
    l2_C_ub = ceil_div(s_lat.bit_length() + lam_max_H0_bits + lam_min_Yfin_inv_bits + 1, 2)
    l2_K_ub = ceil_div(lam_max_Yfin_bits + m_y_bits + 1, 2)
    l2_Q_ub = l2_C_ub + l2_K_ub
    l2_Cfac_ub = ceil_div(det_ratio_bits, 4)

    # Fixed-point iteration for P_sum (covers C_fac, K^4 / Q_t^2, |v^alpha|, poly_dim, and #FP_pts)
    P_sum = Lam0 + l2_Cfac_ub + max(4 * l2_K_ub, 2 * l2_Q_ub) + 512
    fp_pts_ub = 1
    R_cut_ceil = 1
    for _ in range(6):
        # Ellipsoid radius ensuring sum_{v^T Y_fin v > R_cut^2} |v^alpha| e^{-pi v^T Y_fin v} <= 2^{-P_sum}:
        # Split e^{-pi q} = e^{-0.9*pi*q} * e^{-0.1*pi*q} (0.9*pi = 2.8274 > 2.800);
        # extra s_lat*(lam_min_Yfin_inv_bits + 16) absorbs (1 + sqrt(20 / lam_min))^s and |v|^4.
        r_num = (P_sum + s_lat * (lam_min_Yfin_inv_bits + 16)) * 694 + 4000 * s_lat
        R_cut_ceil = math.isqrt(ceil_div(r_num, 2800)) + 2
        # Product over i=1..s_lat of ceil(1 + 2 * R_cut_ceil * 2^{1/4} * 0.73^{-(i-1)/2})
        # Use 2^{1/4} < 119/100 and 100/73 >= 1/0.73 with exact integer ceil_isqrt.
        fp_pts_ub = 1
        pow100 = 1
        pow73 = 1
        for _i in range(s_lat):
            # ceil(sqrt(pow100 / pow73))
            rat_ceil = math.isqrt(ceil_div(pow100, pow73)) + 1
            dim_cnt = 1 + ceil_div(2 * R_cut_ceil * 119 * rat_ceil, 100)
            fp_pts_ub *= dim_cnt
            pow100 *= 100
            pow73 *= 73
        l2_vmax = ceil_div(lam_min_Yfin_inv_bits + 2 * R_cut_ceil.bit_length() + 1, 2)
        need_P_sum = (
            Lam0
            + l2_Cfac_ub
            + max(4 * l2_K_ub, 2 * l2_Q_ub)
            + 4 * s_lat.bit_length()
            + 4 * l2_vmax
            + poly_dim.bit_length()
            + fp_pts_ub.bit_length()
            + 64
        )
        if P_sum >= need_P_sum:
            break
        P_sum = need_P_sum + 32
    else:
        raise RuntimeError("P_sum fixed point did not converge")

    # Per-step error amplification inside Sp_{2s}(Z) reduction (U_t + T_B + S_1 combined strictly)
    g_step = (
        4 * s_lat.bit_length()
        + 4 * ceil_div(s_lat * 585, 1000)
        + 3 * (M_y_bits + m_y_bits)
        + 3 * m_y_bits
        + 64
    )
    P_red = P_sum + T_max * g_step + 256
    # Total LLL swaps across ALL T_max flips bounded by potential D_LLL = prod_{k=1}^{s-1} prod_{i=1}^k y_i^*
    # (initial spread <= s(s-1)/2 * spread, S_1 total increase <= s(s-1) * spread; log2(1/0.98) = 0.029146 > 29/1000).
    tot_swaps_ub = ceil_div(
        ((s_lat * (s_lat - 1)) // 2 + s_lat * (s_lat - 1)) * (M_y_bits + m_y_bits) * 1000,
        29,
    )

    m_sum = a64_mul_insns(P_sum)
    d_sum = a64_div_insns(P_sum)
    m_red = a64_mul_insns(P_red)
    d_red = a64_div_insns(P_red)

    # Per quadrature node (shared Fincke-Pohst ellipsoid for all poly_dim moments):
    #   (a) Sp_{2s}(Z) Siegel-LLL reduction + exact (K, Q_t) computation at P_red precision
    #   (b) Direct Fincke-Pohst enumeration (exp() via sqrt(P_sum) halving <= 1024*m_sum + poly_dim*8*m_sum)
    #   (c) Post-FP linear map M_alpha -> [t^beta] F(b_0 + t) mod m^5 (poly_dim^2 * 16 * m_sum)
    red_ins = (
        tot_swaps_ub * (s_lat ** 2) * (16 * (m_red + d_red))
        + T_max * (s_lat ** 3) * (16 * (m_red + d_red))
        + (s_lat ** 3) * (16 * (m_red + d_red))
    )
    fp_ins = fp_pts_ub * (1024 * m_sum + poly_dim * 8 * m_sum)
    post_map_ins = poly_dim * poly_dim * 16 * m_sum
    per_node_ins = 2 * (red_ins + fp_ins + post_map_ins)
    l2_per_node = log2_pos_int_fp48(per_node_ins)

    # Main term (note e4_moms = poly_dim - 1 is ALREADY shared inside fp_ins!):
    #   boxes_max * N_0 * (sum_{q<=X} (q+1)/4) * 2^{m_marks} * N_grid * per_node_ins
    l2_moms = log2_pos_int_fp48(e4_moms)
    l2_boxes = log2_pos_int_fp48(boxes_max)
    l2_N0 = log2_pos_int_fp48(N_0)
    l2_marks = (m_marks << 48, m_marks << 48)
    l2_main_ins = fp48_add(
        fp48_add(l2_boxes, fp48_add(l2_N0, Pi_crt_iv)),
        fp48_add(l2_marks, fp48_add(l2_Ngrid, l2_per_node)),
    )

    # Explicit non-main-loop instruction bounds (all added via fp48_add_l2):
    l2_K = log2_pos_int_fp48(K)
    l2_setup = log2_pos_int_fp48(1 << 40)
    # Naive series reversion of 1/j(q) mod S^{K+1} takes O(K^3) ops (no FFT assumed).
    l2_series = fp48_add(log2_pos_int_fp48(n_bases * a64_mul_insns(256)), fp48_scale_int(l2_K, 3))
    l2_fib_eval = fp48_add(
        fp48_add(l2_N0, log2_pos_int_fp48(n_bases * 2 * a64_mul_insns(256))),
        l2_K,
    )
    # Streaming loop order places q_j inside (box, S_0, sigma) so RAM stays ~2^140.8 B:
    # per-prime discrete log table build + trial factoring q_j - 1 rebuilt per (box, S_0, sigma).
    l2_pdim = log2_pos_int_fp48(poly_dim)
    Xcrt_ceil = 1 << ceil_div(l2_Xcrt[1], S48)
    l2_dlog_tab = fp48_add(
        fp48_add(fp48_add(l2_boxes, l2_N0), l2_marks),
        fp48_add(sum_p_l2, log2_pos_int_fp48(128 * ceil_div(l2_Xcrt[1], S48))),
    )
    # Streaming M(S) mod S^{K+1} & M'(s_i) setup (using n_bases): <= (N_0 + n_bases*K) * K * n_bases * m_256
    l2_M_poly = fp48_add(
        fp48_add(log2_pos_int_fp48(N_0 + n_bases * K), l2_K),
        log2_pos_int_fp48(n_bases * a64_mul_insns(256)),
    )
    # 1D Fourier weight c_m evaluation via <= 2*P_sum Gauss-Legendre nodes per distinct 1D frequency
    n_1d_max = env18_cur_n(M_req + shift_bits, 2 * J_s)
    l2_quad_1d = log2_pos_int_fp48(n_1d_max * (2 * J_s + 2) * 2 * P_sum * 1024 * m_sum)
    # Streaming S_0 Lagrange accumulation + 2^{m_marks} WHT + D_net_sym^{-1}*D_alg mod S^{K+1} + h_I(1) (all poly_dim incl. M_0=1)
    l2_interp_wht = fp48_add(
        fp48_add(fp48_add(l2_pdim, l2_boxes), fp48_add(l2_marks, l2_N0)),
        fp48_add(fp48_scale_int(l2_K, 2), log2_pos_int_fp48(128 * a64_mul_insns(256))),
    )
    # Evaluating f_hat(chi) in O(q_j) + combining f_hat(chi)*S(chi) + CRT reconstruction for all poly_dim incl. M_0=1
    l2_crt_combine = fp48_add(
        fp48_add(fp48_add(l2_pdim, l2_boxes), fp48_add(l2_marks, l2_N0)),
        fp48_add(Pi_crt_iv, log2_pos_int_fp48(Xcrt_ceil * 64 * m_sum)),
    )
    l2_crt_recon = fp48_add_l2(
        l2_crt_combine,
        fp48_add(
            fp48_add(fp48_add(l2_pdim, l2_boxes), fp48_add(l2_marks, l2_N0)),
            log2_pos_int_fp48(32 * LamZ_bits * LamZ_bits),
        ),
    )
    l2_post = log2_pos_int_fp48(1 << 50)

    l2_total_ins = l2_main_ins
    for term in (l2_setup, l2_series, l2_fib_eval, l2_dlog_tab, l2_M_poly, l2_quad_1d, l2_interp_wht, l2_crt_recon, l2_post):
        l2_total_ins = fp48_add_l2(l2_total_ins, term)

    # Add explicit +1 bit multiplicative margin (2x) covering loop control, dispatch, and minor bookkeeping
    l2_total_ins_padded = fp48_add(l2_total_ins, (S48, S48))

    # Divide by fixed CurveSmash reference unit C = 1,000 scalar AArch64 instructions
    l2_C = log2_pos_int_fp48(REF_UNIT_C)
    l2_W = fp48_sub(l2_total_ins_padded, l2_C)

    # Strict outward-upward rounding to 12 decimal places
    score_str, score_frac = fp48_ceil_decimal_str(l2_W[1], digits=12)
    assert score_frac >= Fraction(l2_W[1], S48)

    # Peak RAM in bytes (exact integer upper bound), including dlog table, M(S), and 1D weight tables
    bytes_sum = ceil_div(P_sum, 8)
    bytes_red = ceil_div(P_red, 8)
    lat_bytes = 2 * poly_dim * bytes_sum + 16 * s_lat * s_lat * bytes_red + s_lat * 1024
    series_bytes = n_bases * (K + 1) * 32
    Xcrt_ceil = 1 << ceil_div(l2_Xcrt[1], S48)
    dlog_tab_bytes = Xcrt_ceil * ceil_div(ceil_div(l2_Xcrt[1], S48), 8) * 2
    M_poly_bytes = (K + 1) * 32 * 4
    quad_1d_bytes = n_1d_max * (2 * J_s + 2) * bytes_sum * 2
    accum_bytes = poly_dim * (1 << m_marks) * (K + 1) * 32
    crt_buf_bytes = poly_dim * ceil_div(LamZ_bits, 8) * 4
    peak_mem_bytes = lat_bytes + series_bytes + dlog_tab_bytes + M_poly_bytes + quad_1d_bytes + accum_bytes + crt_buf_bytes
    l2_mem_bytes_str, _ = fp48_ceil_decimal_str(log2_pos_int_fp48(peak_mem_bytes)[1], digits=4)
    l2_lat_bytes_str, _ = fp48_ceil_decimal_str(log2_pos_int_fp48(lat_bytes)[1], digits=4)

    return {
        "a": a,
        "B": B,
        "B_bits": B.bit_length(),
        "s_cols": s_cols,
        "m_net": m_net,
        "m_marks": m_marks,
        "s_lat": s_lat,
        "D_tot": D_tot,
        "M_inf": M_inf,
        "S_2": S_2,
        "H_r": H_r,
        "deg_wt_D_net": deg_wt_D_net,
        "deg_wt_1net": deg_wt_1net,
        "K": K,
        "K_bits": K.bit_length(),
        "L_max": L_max,
        "L_max_bits": L_max.bit_length(),
        "E_star": E_star,
        "E_q": E_q,
        "W_nonlam_max": W_nonlam_max,
        "N_0": N_0,
        "N_0_bits": N_0.bit_length(),
        "n_bases": n_bases,
        "max_coord": max_coord,
        "L_box_bits": L_box_bits,
        "LamZ_bits": LamZ_bits,
        "E_excl": E_excl,
        "l2_Xcrt_hi_str": fp48_ceil_decimal_str(l2_Xcrt[1], 4)[0],
        "P_0": P_0,
        "e4_moms": e4_moms,
        "boxes_max": boxes_max,
        "Lam0_base": Lam0_base,
        "M_req": M_req,
        "J_s": J_s,
        "shift_bits": shift_bits,
        "m_cap_used": m_cap_used,
        "Lam0": Lam0,
        "poly_dim": poly_dim,
        "T_max": T_max,
        "tot_swaps_ub": tot_swaps_ub,
        "R_cut_ceil": R_cut_ceil,
        "P_sum": P_sum,
        "P_red": P_red,
        "m_sum_ins_per_mul": m_sum,
        "d_sum_ins_per_div": d_sum,
        "m_red_ins_per_mul": m_red,
        "d_red_ins_per_div": d_red,
        "components_log2_ub": {
            "moms": fp48_ceil_decimal_str(l2_moms[1], 4)[0],
            "boxes": fp48_ceil_decimal_str(l2_boxes[1], 4)[0],
            "N_0": fp48_ceil_decimal_str(l2_N0[1], 4)[0],
            "CRT_chars": fp48_ceil_decimal_str(Pi_crt_iv[1], 4)[0],
            "m_marks": fp48_ceil_decimal_str(l2_marks[1], 4)[0],
            "N_grid": fp48_ceil_decimal_str(l2_Ngrid[1], 4)[0],
            "red_insns": fp48_ceil_decimal_str(log2_pos_int_fp48(red_ins)[1], 4)[0],
            "fp_pts": fp48_ceil_decimal_str(log2_pos_int_fp48(fp_pts_ub)[1], 4)[0],
            "fp_insns": fp48_ceil_decimal_str(log2_pos_int_fp48(fp_ins)[1], 4)[0],
            "post_map_insns": fp48_ceil_decimal_str(log2_pos_int_fp48(post_map_ins)[1], 4)[0],
            "per_node_insns": fp48_ceil_decimal_str(l2_per_node[1], 4)[0],
            "main_insns": fp48_ceil_decimal_str(l2_main_ins[1], 4)[0],
            "dlog_tab_insns": fp48_ceil_decimal_str(l2_dlog_tab[1], 4)[0],
            "M_poly_insns": fp48_ceil_decimal_str(l2_M_poly[1], 4)[0],
            "quad_1d_insns": fp48_ceil_decimal_str(l2_quad_1d[1], 4)[0],
            "interp_wht_insns": fp48_ceil_decimal_str(l2_interp_wht[1], 4)[0],
            "crt_recon_insns": fp48_ceil_decimal_str(l2_crt_recon[1], 4)[0],
            "total_insns_2x_padded": fp48_ceil_decimal_str(l2_total_ins_padded[1], 4)[0],
            "log2_C_1000": fp48_ceil_decimal_str(l2_C[0], 4)[0],
        },
        "claimed_score_exact_fp48_ub": fp48_ceil_decimal_str(l2_W[1], digits=15)[0],
        "claimed_score_str": score_str,
        "claimed_score_numerator": str(score_frac.numerator),
        "claimed_score_denominator": str(score_frac.denominator),
        "lat_bytes_log2_ub": l2_lat_bytes_str,
        "peak_mem_bytes": peak_mem_bytes,
        "peak_mem_bytes_log2_ub": l2_mem_bytes_str,
    }


def main() -> None:
    rows = [compute_p256_direct_box_ledger(a) for a in (5, 6, 7, 8, 9)]
    best = min(rows, key=lambda d: Fraction(int(d["claimed_score_numerator"]), int(d["claimed_score_denominator"])))
    summary = {
        "best_a": best["a"],
        "best_score": best["claimed_score_str"],
        "best_score_rational": f"{best['claimed_score_numerator']}/{best['claimed_score_denominator']}",
        "best_mem_log2_bytes": best["peak_mem_bytes_log2_ub"],
        "best_lat_log2_bytes": best["lat_bytes_log2_ub"],
        "sweep": [
            {
                "a": r["a"],
                "B_bits": r["B_bits"],
                "s_lat": r["s_lat"],
                "K_bits": r["K_bits"],
                "L_max_bits": r["L_max_bits"],
                "N_0": r["components_log2_ub"]["N_0"],
                "CRT": r["components_log2_ub"]["CRT_chars"],
                "mk": r["m_marks"],
                "win": r["components_log2_ub"]["N_grid"],
                "node_ins": r["components_log2_ub"]["per_node_insns"],
                "W_log2": r["claimed_score_str"],
                "mem_log2_B": r["peak_mem_bytes_log2_ub"],
            }
            for r in rows
        ],
        "best_detail": {
            k: (str(v) if isinstance(v, int) and v.bit_length() > 64 else v)
            for k, v in best.items()
        },
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
