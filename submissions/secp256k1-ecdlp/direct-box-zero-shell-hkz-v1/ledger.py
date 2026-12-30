#!/usr/bin/env python3
"""Exact outward-rounded AArch64 instruction ledger for Direct-Box Zero-Shell CM E^2
(DB-Sp2s-HKZ, arcsin-sn lam=0.35, lam0_base, oversampled streaming RAM) on secp256k1.

Pure Python 3 standard library. Uses exact integer arithmetic, Fraction, and
28-digit Decimal with explicit outward rounding (zero IEEE-754 float64 in any
certified bound). Output unit: time_log2 = log2(W), W = R / 1000, where C = 1,000
scalar 64-bit AArch64 instruction equivalents per reference unit.
"""
from __future__ import annotations

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
import functools
import json
import math
from typing import Any, Dict, List, Tuple

# Exact secp256k1 parameters from SEC 2 v2.0 Section 2.4.1 / target-profile.json
SECP_P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
SECP_R = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
SECP_A = 0
SECP_B = 7
SECP_PX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
SECP_PY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
SECP_COFACTOR = 1
REF_UNIT_C = 1000

# Fixed-point interval arithmetic for integer sums (zero float64)
S48 = 1 << 48
DUSART_X2 = 3_594_641
DUSART_SAFE_EXP = 22  # 2^22 = 4,194,304 > DUSART_X2

# 28-digit Decimal precision for transcendentals (with generous outward pads >= 1e-20)
DEC_PREC = 28
OUT_PAD = Decimal("1e-20")

# Certified constant for lam = 0.35 (re-verified at import time via d_erf_iv and power series)
CERT_035 = {
    "lam": Decimal("0.35"),
    "C_norm_hi": Decimal("0.5136622829911880"),
}


def ceil_div(num: int, den: int) -> int:
    if den <= 0:
        raise ValueError("den must be positive")
    return (num + den - 1) // den


def dec_ceil_str(x: Decimal, digits: int = 4) -> str:
    q = Decimal(10) ** (-digits)
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        r = x.quantize(q, rounding=ROUND_CEILING)
    assert r >= x
    return f"{r:.{digits}f}"


def ceil_kth_root(x: int, k: int) -> int:
    if x <= 1 or k <= 1:
        return x
    lo = 1
    hi = 1 << ceil_div(x.bit_length(), k)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** k >= x:
            hi = mid
        else:
            lo = mid + 1
    return lo


def dec_pi_iv() -> Tuple[Decimal, Decimal]:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        a = Decimal(1)
        b = Decimal(1) / Decimal(2).sqrt()
        t = Decimal(1) / Decimal(4)
        p = Decimal(1)
        tol = Decimal("1e-24")
        for _ in range(12):
            if abs(a - b) <= tol:
                break
            an = (a + b) / 2
            b = (a * b).sqrt()
            t -= p * (a - an) * (a - an)
            a = an
            p *= 2
        else:
            raise RuntimeError("dec_pi_iv did not converge")
        pi_v = ((a + b) * (a + b)) / (4 * t)
        return pi_v - Decimal("1e-22"), pi_v + Decimal("1e-22")


PI_LO, PI_HI = dec_pi_iv()
with localcontext() as _c:
    _c.prec = DEC_PREC
    LN2_LO = Decimal(2).ln() - Decimal("1e-22")
    LN2_HI = Decimal(2).ln() + Decimal("1e-22")


@functools.lru_cache(maxsize=2048)
def d_ln_hi(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        v = x.ln()
        return v + abs(v) * OUT_PAD + OUT_PAD


@functools.lru_cache(maxsize=2048)
def d_ln_lo(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_FLOOR
        v = x.ln()
        return v - abs(v) * OUT_PAD - OUT_PAD


def d_exp_hi(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        v = x.exp()
        return v * (Decimal(1) + OUT_PAD)


def d_exp_lo(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_FLOOR
        v = x.exp()
        return v * (Decimal(1) - OUT_PAD)


def d_sqrt_hi(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        return x.sqrt() * (Decimal(1) + OUT_PAD)


def d_sqrt_lo(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_FLOOR
        return x.sqrt() * (Decimal(1) - OUT_PAD)


@functools.lru_cache(maxsize=256)
def d_lgamma_hi(x: Decimal) -> Decimal:
    """Upper bound on ln(Gamma(x)) for half-integer or integer x >= 1 (exact log-factorial / Legendre)."""
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        two_x = x * 2
        n2 = int(two_x)
        assert Decimal(n2) == two_x and n2 >= 2
        if n2 % 2 == 0:
            n = n2 // 2
            s = Decimal(0)
            for k in range(2, n):
                s = s + d_ln_hi(Decimal(k))
            return s
        # Half-integer n + 1/2: Gamma(n + 1/2) = sqrt(pi) * prod_{k=0}^{n-1} (k + 1/2)
        n = (n2 - 1) // 2
        s = Decimal("0.5") * d_ln_hi(PI_HI)
        for k in range(n):
            s = s + d_ln_hi(Decimal(2 * k + 1) / Decimal(2))
        return s


@functools.lru_cache(maxsize=256)
def d_lgamma_lo(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        two_x = x * 2
        n2 = int(two_x)
        assert Decimal(n2) == two_x and n2 >= 2
        if n2 % 2 == 0:
            n = n2 // 2
            s = Decimal(0)
            for k in range(2, n):
                s = s + d_ln_lo(Decimal(k))
            return s
        n = (n2 - 1) // 2
        s = Decimal("0.5") * d_ln_lo(PI_LO)
        for k in range(n):
            s = s + d_ln_lo(Decimal(2 * k + 1) / Decimal(2))
        return s


def d_cos_sin(x: Decimal) -> Tuple[Decimal, Decimal]:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        u = x / Decimal(256)
        u2 = -u * u
        s = u
        term = u
        k = 1
        tol = Decimal("1e-24")
        while abs(term) > tol:
            term = term * u2 / Decimal((2 * k) * (2 * k + 1))
            s += term
            k += 1
        c = (Decimal(1) - s * s).sqrt()
        for _ in range(8):
            s, c = 2 * s * c, c * c - s * s
        return c, s


def d_acos_iv(v: Decimal) -> Tuple[Decimal, Decimal]:
    """Outward interval for acos(v) on [0, 0.99]."""
    assert Decimal(0) <= v <= Decimal("0.99")
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        # Seed via math.acos for Newton only; result rigorously certified via cos(y) monotonicity on [0, pi/2]
        y = Decimal(str(math.acos(float(v))))
        for _ in range(10):
            cy, sy = d_cos_sin(y)
            dy = (cy - v) / sy
            y += dy
            if abs(dy) < Decimal("1e-22"):
                break
        lo = y - Decimal("1e-18")
        hi = y + Decimal("1e-18")
        c_lo, _ = d_cos_sin(lo)
        c_hi, _ = d_cos_sin(hi)
        assert c_lo > v > c_hi
        return lo, hi


def d_erf_iv(z: Decimal) -> Tuple[Decimal, Decimal]:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        z2 = -z * z
        s = z
        term = z
        k = 1
        tol = Decimal("1e-24")
        while abs(term) > tol:
            term = term * z2 / Decimal(k)
            s += term / Decimal(2 * k + 1)
            k += 1
        val = Decimal(2) * s / PI_LO.sqrt()
        return val - Decimal("1e-18"), val + Decimal("1e-18")


def d_agm_iv(a: Decimal, b: Decimal) -> Tuple[Decimal, Decimal]:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        alo, blo = a, b
        ahi, bhi = a, b
        for _ in range(24):
            an_lo = (alo + blo) / 2
            bn_lo = d_sqrt_lo(alo * blo)
            an_hi = (ahi + bhi) / 2
            bn_hi = d_sqrt_hi(ahi * bhi)
            alo, blo = an_lo, bn_lo
            ahi, bhi = an_hi, bn_hi
            if ahi - bhi < Decimal("1e-18") * ahi and alo - blo < Decimal("1e-18") * alo:
                break
        return min(alo, blo), max(ahi, bhi)


def d_log2_hi(x: Decimal) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        lv = d_ln_hi(x)
        return lv / (LN2_LO if lv >= 0 else LN2_HI)


def d_log2_int_iv(x: int) -> Tuple[int, int]:
    """Outward FP48 interval [lo, hi] enclosing log2(x) for positive integer x."""
    assert x >= 1
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        lnx_lo = d_ln_lo(Decimal(x))
        lnx_hi = d_ln_hi(Decimal(x))
        l2_lo = lnx_lo / LN2_HI
        l2_hi = lnx_hi / LN2_LO
        ctx.rounding = ROUND_FLOOR
        i_lo = int((l2_lo * Decimal(S48)).to_integral_value(rounding=ROUND_FLOOR))
        ctx.rounding = ROUND_CEILING
        i_hi = int((l2_hi * Decimal(S48)).to_integral_value(rounding=ROUND_CEILING))
        return i_lo, i_hi


def dec_to_fp48_ub(x: Decimal) -> Tuple[int, int]:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        i_lo = int((x * Decimal(S48)).to_integral_value(rounding=ROUND_FLOOR)) - 2
        i_hi = int((x * Decimal(S48)).to_integral_value(rounding=ROUND_CEILING)) + 2
        return i_lo, i_hi


def fp48_add(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


def fp48_sub(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] - b[1], a[1] - b[0])


def fp48_scale_int(a: Tuple[int, int], k: int) -> Tuple[int, int]:
    assert k >= 0
    return (a[0] * k, a[1] * k)


def fp48_mul_pos(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    assert a[0] >= 0 and b[0] >= 0
    return ((a[0] * b[0]) // S48, ceil_div(a[1] * b[1], S48))


def fp48_div_pos(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    assert a[0] >= 0 and b[0] > 0
    return ((a[0] * S48) // b[1], ceil_div(a[1] * S48, b[0]))


def _exp_neg_ub_fp48(x_fp48: int) -> int:
    """Strict upper bound on 2^{-x} in Q48 for x = x_fp48 / 2^48 >= 0."""
    if x_fp48 <= 0:
        return S48
    if x_fp48 >= (52 << 48):
        return 1
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        x = Decimal(x_fp48) / Decimal(S48)
        val = d_exp_hi(-x * LN2_LO)
        return int((val * Decimal(S48)).to_integral_value(rounding=ROUND_CEILING)) + 1


def fp48_add_l2(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    """Outward-rounded log2(2^x + 2^y) in Q48 (sound for all gaps, zero float64)."""
    lo_m, hi_m = max(x[0], y[0]), max(x[1], y[1])
    diff_lo = abs(x[0] - y[1]) if x[0] > y[1] else (abs(y[0] - x[1]) if y[0] > x[1] else 0)
    d_lo = diff_lo
    d_hi = max(abs(x[1] - y[0]), abs(y[1] - x[0]))
    if d_lo >= (52 << 48):
        return (lo_m, hi_m + 1)
    e_hi = _exp_neg_ub_fp48(d_lo)
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        add_hi = d_log2_hi(Decimal(1) + Decimal(e_hi) / Decimal(S48))
        i_add_hi = int((add_hi * Decimal(S48)).to_integral_value(rounding=ROUND_CEILING)) + 1
        # Conservative lower bound: log2(1 + 2^{-d_hi}) >= 0
        return (lo_m, hi_m + i_add_hi)


def fp48_ceil_decimal_str(val_fp48: int, digits: int = 12) -> Tuple[str, Fraction]:
    scale = 10 ** digits
    q = ceil_div(val_fp48 * scale, S48)
    int_part, frac_part = divmod(q, scale)
    s = f"{int_part}.{frac_part:0{digits}d}"
    return s, Fraction(q, scale)


def certified_crt_dusart_fp48(LamZ_bits: int, E_excl: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Binary-search minimal X >= 2^22 such that theta(X) - theta(sqrt(X)) - E_excl*ln2 >= LamZ_bits*ln2."""
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        target_ln = (Decimal(LamZ_bits) + Decimal(E_excl) + Decimal(2)) * LN2_HI
        # Binary search integer log2(X) with 1/256-bit resolution
        lo_256 = DUSART_SAFE_EXP * 256
        hi_256 = max(lo_256 + 256, ((LamZ_bits + E_excl).bit_length() + 8) * 256)

        def ok_frac(k256: int) -> bool:
            l2x = Decimal(k256) / Decimal(256)
            lnx_lo = l2x * LN2_LO
            x_lo = d_exp_lo(lnx_lo)
            # Dusart (2010) Thm. 5.2: for x >= 3,594,641, theta(x) >= x * (1 - 1 / (5 ln^2 x))
            theta_lo = x_lo * (Decimal(1) - Decimal(1) / (Decimal(5) * lnx_lo * lnx_lo))
            # Trivial upper bound on theta(sqrt(x)) <= 2 * sqrt(x) (Chebyshev bound; verified at x = 2^22)
            rem_lo = theta_lo - Decimal(2) * d_sqrt_hi(x_lo)
            return rem_lo >= target_ln

        assert ok_frac(hi_256)
        while lo_256 < hi_256:
            mid = (lo_256 + hi_256) // 2
            if ok_frac(mid):
                hi_256 = mid
            else:
                lo_256 = mid + 1
        l2X_dec_lo = Decimal(hi_256 - 1) / Decimal(256)
        l2X_dec_hi = Decimal(hi_256) / Decimal(256)
        l2X_iv = (
            int((l2X_dec_lo * Decimal(S48)).to_integral_value(rounding=ROUND_FLOOR)),
            int((l2X_dec_hi * Decimal(S48)).to_integral_value(rounding=ROUND_CEILING)),
        )
        # Rigorous Abel-summation upper bound on sum_{q <= X} q from Dusart (2010) Thm. 6.9
        # (t/ln t <= pi(t) <= (t/ln t)(1 + 1.2762/ln t) for t >= 17, pi(t) >= 0 on [2, 17]):
        #   sum_{q <= X} q = X*pi(X) - int_2^X pi(t) dt
        #     <= X^2/ln X*(1 + 1.2762/ln X) - (X^2/(2 ln X) - 52)
        #     = X^2/(2 ln X)*(1 + 2.5524/ln X) + 52 < ... + 54.
        x_hi = d_exp_hi(l2X_dec_hi * LN2_HI)
        lnx_lo = l2X_dec_lo * LN2_LO
        sum_p_hi = (x_hi * x_hi) / (Decimal(2) * lnx_lo) * (Decimal(1) + Decimal("2.5524") / lnx_lo) + Decimal(54)
        sum_p_lo = (d_exp_lo(l2X_dec_lo * LN2_LO) ** 2) / (Decimal(2) * l2X_dec_hi * LN2_HI)
        sum_p_iv = (
            dec_to_fp48_ub(d_ln_lo(sum_p_lo) / LN2_HI)[0],
            dec_to_fp48_ub(d_ln_hi(sum_p_hi) / LN2_LO)[1],
        )
        return l2X_iv, sum_p_iv


# Exact Hermite constants (k <= 8) and Blichfeldt proved upper bound (k >= 9)
EXACT_GAMMA_FRAC = {
    1: (Decimal(1), 1),
    2: (Decimal(4) / Decimal(3), 2),
    3: (Decimal(2), 3),
    4: (Decimal(2), 2),
    5: (Decimal(8), 5),
    6: (Decimal(64) / Decimal(3), 6),
    7: (Decimal(64), 7),
    8: (Decimal(2), 1),
}


@functools.lru_cache(maxsize=128)
def ln_gamma_ub_dec(k: int) -> Decimal:
    if k <= 1:
        return Decimal(0)
    if k in EXACT_GAMMA_FRAC:
        num, den = EXACT_GAMMA_FRAC[k]
        return d_ln_hi(num) / Decimal(den)
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        return d_ln_hi(Decimal(2) / PI_LO) + (Decimal(2) / Decimal(k)) * d_lgamma_hi(Decimal(2) + Decimal(k) / Decimal(2))


def log_theta3_hi(a: Decimal) -> Decimal:
    """Strict upper bound on ln(theta_3(0, exp(-pi * a))) for a > 0 via Jacobi modular transform."""
    assert a > 0
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        if a < Decimal(1):
            return Decimal("-0.5") * d_ln_lo(a) + log_theta3_hi(Decimal(1) / a)
        if a > Decimal(18):
            return Decimal(2) * d_exp_hi(-PI_LO * a) * (Decimal(1) + Decimal("1e-20"))
        tot = Decimal(1)
        for k in range(1, 30):
            t = Decimal(2) * d_exp_hi(-PI_LO * a * Decimal(k * k))
            tot += t
            if k >= 2 and t < Decimal("1e-18"):
                tot += Decimal(2) * t
                break
        else:
            raise RuntimeError(f"log_theta3_hi did not converge for a={a}")
        return d_ln_hi(tot)


def ln_alpha_lls90_hi(r: int) -> Decimal:
    if r <= 1:
        return Decimal(0)
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        s = (Decimal(r) / Decimal(r - 1)) * ln_gamma_ub_dec(r)
        for k in range(2, r):
            s += ln_gamma_ub_dec(k) / Decimal(k - 1)
        return s


def proved_det_upper_log2(s: int, m_y: int, M_y: int) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        best = Decimal(max(s * M_y, s * m_y))
        # A = s*(s+3)/4 = 52 covers both ||X_0||_2^2 + 1 <= s^2/4 + 1 = 43.25 and post-S_1 ||L'||_F^2 <= 36.34.
        A = Decimal(s * (s + 3)) / Decimal(4)
        for r in range(1, s):
            x = s - r
            cand = Decimal(x * M_y + r * m_y) + Decimal(2 * x) * d_log2_hi(A / Decimal(x))
            if cand > best:
                best = cand
        return best


def proved_T_max(s: int, m_y: int, M_y: int, theta_flip_det: Decimal) -> int:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        det_up = proved_det_upper_log2(s, m_y, M_y)
        denom = d_ln_lo(Decimal(1) / theta_flip_det) / LN2_HI
        return int(((Decimal(s * m_y) + det_up) / denom).to_integral_value(rounding=ROUND_FLOOR))


def _min_tau_ln_ub(fn, center_log_tau: Decimal) -> Decimal:
    """Any valid tau gives a rigorous upper bound; pick near-optimal tau via grid + golden section."""
    # Coarse grid (step 0.25)
    best_x = min((center_log_tau + Decimal(k) for k in range(-8, 9)), key=fn)
    lo = best_x - Decimal(1)
    hi = best_x + Decimal(1)
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        gr = (Decimal(5).sqrt() - Decimal(1)) / Decimal(2)
        for _ in range(14):
            x1 = hi - gr * (hi - lo)
            x2 = lo + gr * (hi - lo)
            if fn(x1) < fn(x2):
                hi = x2
            else:
                lo = x1
        mid = (lo + hi) / Decimal(2)
        return fn(mid)


def blichfeldt_theta_ln(d: int, tau_lo: Decimal, lam1_lb: Decimal) -> Decimal:
    """Proved upper bound on ln(sum_{v in L} exp(-pi*tau*||v-c||^2)) for any rank-d lattice with lambda_1 >= lam1_lb.

    Follows directly from Blichfeldt (1929) shifted ball packing |L cap B(c, r)| <= ((d+2)/2)*((r+r_B)/r_B)^d
    with r_B = lam1_lb / sqrt(2), integrated via layer-cake substitution u = pi*tau*r^2 and binomial expansion.
    """
    assert d >= 1 and tau_lo > 0 and lam1_lb > 0
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        r_B = lam1_lb / d_sqrt_hi(Decimal(2))
        fac = r_B * d_sqrt_lo(PI_LO * tau_lo)
        tot = Decimal(0)
        for j in range(d + 1):
            term = Decimal(math.comb(d, j)) * d_exp_hi(d_lgamma_hi(Decimal(j) / Decimal(2) + Decimal(1))) / (fac ** j)
            tot += term
        return d_ln_hi(Decimal(d + 2) / Decimal(2)) + d_ln_hi(tot)


def hkz_ellipsoid_bounds_log2(s: int, R_cut: int, y1_lb: Decimal) -> Tuple[Decimal, Decimal, Decimal]:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        R_dec = Decimal(R_cut)
        R_sq = R_dec * R_dec
        lam1_lb = d_sqrt_lo(y1_lb)

        def obj_ln(log_tau: Decimal) -> Decimal:
            tau = d_exp_hi(log_tau)
            tau_lo = d_exp_lo(log_tau)
            return PI_HI * tau * R_sq + blichfeldt_theta_ln(s, tau_lo, lam1_lb)

        center = d_ln_hi(Decimal(s) / (Decimal(2) * PI_LO * R_sq))
        th_l2 = _min_tau_ln_ub(obj_ln, center) / LN2_LO
        # Exact Blichfeldt (1929) shifted ball-packing bound (holds for every real shift c in R^s):
        # For r_B = lam_1 / sqrt(2) (lam_1 = sqrt(y1_lb)), sum_{v in L} (1 - ||x-v||^2/r_B^2)_+ <= 1,
        # so integrating over B(c, R_cut + r_B) yields |L cap B(c, R_cut)| <= ((s+2)/2) * ((R_cut + r_B)/r_B)^s.
        r_B = lam1_lb / d_sqrt_hi(Decimal(2))
        pk_ln = (
            d_ln_hi(Decimal(s + 2) / Decimal(2))
            + Decimal(s) * d_ln_hi((R_dec + r_B) / r_B)
        )
        pk_l2 = pk_ln / LN2_LO
        return th_l2, pk_l2, min(th_l2, pk_l2)


def khs_nodes_rigorous_log2(d: int, R_eff_sq: Decimal) -> Decimal:
    """Proved LLS(1990) + Blichfeldt(1929) enumeration tree-node upper bound (log2) for d <= 60.

    In Enum(d, R_eff_sq), pi_1(L) of rank d_sub = d-1 is HKZ-reduced and ||b_1||^2 <= R_eff_sq * ||b_2^*||^2,
    so the search radius satisfies R <= sqrt(R_eff_sq) * lambda_1(pi_1(L)).
    At depth m (1 <= m <= d_sub), Q_m = pi_{s_idx}(pi_1(L)) (s_idx = d_sub - m) is HKZ-reduced of rank m
    with lambda_1(Q_m) = ||u_{s_idx+1}^*|| >= alpha_LLS(s_idx+1)^{-1/2} * lambda_1(pi_1(L)).
    Blichfeldt (1929) packing yields |Q_m cap B(0, R)| <= ((m+2)/2) * (1 + sqrt(2*R_eff_sq)*sqrt(alpha_LLS(s_idx+1)))^m.
    """
    assert 2 <= d <= 60
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        d_sub = d - 1
        sqrt_2R2 = d_sqrt_hi(Decimal(2) * R_eff_sq)
        terms: List[Decimal] = [Decimal(0)]  # root node (m = 0)
        for m in range(1, d_sub + 1):
            s_idx = d_sub - m
            lam_q_inv = d_sqrt_hi(d_exp_hi(ln_alpha_lls90_hi(s_idx + 1)))
            t_ln = d_ln_hi(Decimal(m + 2) / Decimal(2)) + Decimal(m) * d_ln_hi(Decimal(1) + sqrt_2R2 * lam_q_inv)
            terms.append(t_ln)
        mx = max(terms)
        tot_ln = mx + d_ln_hi(sum(d_exp_hi(t - mx) for t in terms))
        return tot_ln / LN2_LO


_ERF035_LO, _ = d_erf_iv(CERT_035["lam"] * d_sqrt_lo(PI_LO))
assert Decimal(1) / (PI_LO * _ERF035_LO) <= CERT_035["C_norm_hi"]

# Verify Js = int_{-1/2}^{1/2} e^{2*pi*s^2} ds <= 1.9001 via exact positive Taylor series + geometric tail
def _js_ub_dec() -> Decimal:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        s_acc = Decimal(0)
        term = Decimal(1)  # (2*pi)^0 / (0! * 4^0)
        for n in range(30):
            s_acc += term / Decimal(2 * n + 1)
            term = term * (Decimal(2) * PI_HI) / Decimal(4 * (n + 1))
        # Tail n >= 30: ratio < (2*pi)/(4*31) < 0.06
        return s_acc + term / (Decimal("0.94") * Decimal(61))

JS_UB = _js_ub_dec()
assert JS_UB <= Decimal("1.9001")
_ERF_G0_HI = d_erf_iv(d_sqrt_hi(PI_HI) * d_sqrt_hi(Decimal(2)) * CERT_035["lam"])[1]
_W_FINE_TAIL_0 = (
    (CERT_035["C_norm_hi"] / (Decimal(2) * PI_LO * Decimal("12.5") ** 2))
    * d_exp_hi(-(PI_LO * Decimal("12.5") ** 2) / Decimal(2))
)
_W_FINE_SELF_UB = Decimal(2) * sum(
    (CERT_035["C_norm_hi"] / (Decimal(2) * PI_LO * (Decimal(n) + Decimal("0.5")) ** 2))
    * d_exp_hi(-(PI_LO * (Decimal(n) + Decimal("0.5")) ** 2) / Decimal(2))
    for n in range(-12, 12)
) + Decimal(4) * _W_FINE_TAIL_0 / (Decimal(1) - d_exp_hi(-PI_LO * Decimal(13)))


def proved_schedule_1d_dec(lnB: Decimal, ln_inv_eps1: Decimal) -> Dict[str, Any]:
    """Proved self-contained closed-form 1D atanh-sn-arcsin schedule (lam = 0.35, y_min = 1/B^2, y_max <= 1)."""
    assert lnB >= d_ln_hi(Decimal(16)) - Decimal("1e-20")
    assert ln_inv_eps1 > d_ln_hi(Decimal(4))
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        lam = CERT_035["lam"]
        C_norm = CERT_035["C_norm_hi"]
        c_W = Decimal(2) * C_norm
        alpha0 = d_sqrt_hi(Decimal(2))
        g0 = alpha0 * lam
        L_t = lnB - Decimal("0.5") * LN2_LO
        L_base = lnB + ln_inv_eps1

        # Exact closed-form unimodal Gaussian moment integral: int_{-inf}^{inf} (a+|u|)^4 e^{-c*pi*u^2} du
        def _gauss_m4_ub(a_c: Decimal, c_c: Decimal) -> Decimal:
            cpi = c_c * PI_LO
            sp = d_sqrt_hi(PI_HI)
            scpi = d_sqrt_lo(cpi)
            g_v = (sp, Decimal(1), Decimal("0.5") * sp, Decimal(1), Decimal("0.75") * sp)
            with localcontext() as c2:
                c2.prec = DEC_PREC
                c2.rounding = ROUND_CEILING
                return sum(Decimal(math.comb(4, k)) * (a_c ** (4 - k)) * g_v[k] / (scpi ** (k + 1)) for k in range(5))
        # Exact maximum of (a+v)^4 e^{-c*pi*v^2} on v >= 0 at positive root of 2*c*pi*v^2 + 2*c*pi*a*v - 4 = 0
        def _gauss_m4_max_ub(a_c: Decimal, c_c: Decimal) -> Decimal:
            v_lo = (-a_c + d_sqrt_lo(a_c * a_c + Decimal(8) / (c_c * PI_HI))) / Decimal(2)
            v_hi = (-a_c + d_sqrt_hi(a_c * a_c + Decimal(8) / (c_c * PI_LO))) / Decimal(2)
            return ((a_c + v_hi) ** 4) * d_exp_hi(-c_c * PI_LO * v_lo * v_lo)
        Js_ub = JS_UB
        K_gauss_ub = Decimal("14.1")
        K_al_pref_ub = Decimal("4.07")
        K_p3_ub = Decimal("56.0")
        assert _gauss_m4_ub(Decimal("1.53125"), Decimal(1)) + Decimal(2) * _gauss_m4_max_ub(Decimal("1.53125"), Decimal(1)) / Decimal(16) <= K_gauss_ub
        assert Decimal(2) * Decimal("1.01") * (_gauss_m4_ub(Decimal(1), Decimal(2)) + Decimal(2) * _gauss_m4_max_ub(Decimal(1), Decimal(2)) / Decimal(16)) <= K_al_pref_ub
        assert (
            Decimal(4) * Decimal(16)
            * (_W_FINE_SELF_UB / Decimal(2) + C_norm / (Decimal(2) * PI_LO * Decimal("20.25")))
            * Decimal("1.00001") / C_norm
            <= K_p3_ub
        )

        # Piece 1 (spatial aliasing <= eps1/8, freq truncation <= eps1/8; total <= eps1/4)
        K_alias = K_al_pref_ub * (Decimal(2) * PI_HI * g0 * C_norm * Js_ub)
        L1 = max(
            L_base + d_ln_hi(Decimal(8) * K_alias),
            L_base + d_ln_hi(Decimal(8) * K_gauss_ub * Js_ub * C_norm * d_sqrt_hi(PI_HI) / Decimal(2)),
        )
        assert L1 >= Decimal(4)
        for _ in range(16):
            L1_next = max(
                L_base + d_ln_hi(Decimal(8) * K_alias) + Decimal(4) * d_ln_hi(Decimal("3.5") + d_sqrt_hi(L1)),
                L_base + d_ln_hi(Decimal(8) * K_gauss_ub * Js_ub * C_norm * d_sqrt_hi(PI_HI) / (Decimal(2) * d_sqrt_lo(L1))),
            )
            if L1_next <= L1:
                break
            L1 = L1_next + Decimal("1e-6")
        assert L_base + d_ln_hi(Decimal(8) * K_alias) + Decimal(4) * d_ln_hi(Decimal("3.5") + d_sqrt_hi(L1)) <= L1
        assert L_base + d_ln_hi(Decimal(8) * K_gauss_ub * Js_ub * C_norm * d_sqrt_hi(PI_HI) / (Decimal(2) * d_sqrt_lo(L1))) <= L1
        Tu_B = Decimal(1) + d_sqrt_hi(Decimal(1) + Decimal(2) * L1 / PI_LO)
        h_tilde = Decimal(1) / Tu_B
        assert h_tilde <= Decimal("0.25")
        M_om = int((Tu_B * (g0 + d_sqrt_hi(L1 / PI_LO))).to_integral_value(rounding=ROUND_CEILING))
        N_coarse = 2 * M_om + 1

        # Piece 2: exact boundary-layer constant c_bl = 2*((1+1/(2B))^4 + 16)
        B_lo_p2 = d_exp_lo(lnB)
        c_bl = Decimal(2) * ((Decimal(1) + Decimal(1) / (Decimal(2) * B_lo_p2)) ** 4 + Decimal(16))
        L2_tail_0 = L_base + d_ln_hi(Decimal(4) * c_bl * C_norm * (Decimal(2) * L_t + Decimal("0.01")) * (Decimal(1) / (Decimal(4) * PI_LO) + Decimal("0.0625")))
        r0_ub = d_sqrt_hi((L2_tail_0 + Decimal(4) * d_ln_hi(Decimal(1) + d_sqrt_hi(L2_tail_0))) / (Decimal(2) * PI_LO))
        L2_tail = L2_tail_0 + Decimal(4) * d_ln_hi(Decimal(1) + r0_ub)
        r0 = d_sqrt_hi(L2_tail / (Decimal(2) * PI_LO))
        assert Decimal("1.2") <= r0 <= r0_ub
        S2_over_B = Decimal("0.2") * ((Decimal(1) + r0 + Decimal("0.03125")) ** 5 - Decimal(1))

        L2_gl_base = L_base + d_ln_hi(S2_over_B) + d_ln_hi(Decimal(4) * c_bl * C_norm * Decimal("2.01") / PI_LO)
        c2d = min(Decimal("0.55"), (PI_LO * lam * lam) / d_sqrt_hi(Decimal(2) * max(Decimal(4), L2_gl_base)))
        d_lo, d_hi = d_acos_iv(c2d)
        d_lo = d_lo / Decimal(2)
        d_hi = d_hi / Decimal(2)
        cd_hi, sd_hi = d_cos_sin(d_hi)
        cd_2_lo, _ = d_cos_sin(Decimal(2) * d_hi)
        growth = PI_HI * (lam * lam) * (sd_hi * sd_hi) / cd_2_lo
        arg = PI_LO * L_t / (Decimal(8) * d_hi)
        assert arg < Decimal(250), f"Unexpected arg={arg}"
        ea = d_exp_lo(arg)
        ema = d_exp_hi(-arg)
        ea_hi = d_exp_hi(arg)
        ema_lo = d_exp_lo(-arg)
        cosh_hi = (ea_hi + ema) / Decimal(2)
        a_sl_lo = (ea - ema) / (ea_hi + ema)
        a_sl_hi = (ea_hi - ema_lo) / (ea + ema_lo)
        k_lo = a_sl_lo * a_sl_lo
        k_hi = a_sl_hi * a_sl_hi
        sech2_hi = Decimal(1) / ((ea + ema_lo) / Decimal(2)) ** 2
        m1_hi = sech2_hi * (Decimal(1) + k_hi)
        sech2_lo = Decimal(1) / (cosh_hi * cosh_hi)
        m1_lo = sech2_lo * (Decimal(1) + k_lo)
        assert Decimal(0) < m1_lo <= m1_hi < Decimal(1)
        agm1_lo, _ = d_agm_iv(Decimal(1), d_sqrt_lo(m1_lo))
        _, agm1_hi = d_agm_iv(Decimal(1), d_sqrt_hi(m1_hi))
        Kv_hi = PI_HI / (Decimal(2) * agm1_lo)
        Kv_lo = PI_LO / (Decimal(2) * agm1_hi)
        _, agm2_hi = d_agm_iv(Decimal(1), d_sqrt_hi(Decimal(1) - m1_lo))
        agm2_lo, _ = d_agm_iv(Decimal(1), d_sqrt_lo(Decimal(1) - m1_hi))
        Kpv_lo = PI_LO / (Decimal(2) * agm2_hi)
        Kpv_hi = PI_HI / (Decimal(2) * agm2_lo)
        ln_rho_lo = PI_LO * Kpv_lo / (Decimal(4) * Kv_hi)
        ln_rhot_lo = Decimal("0.9") * ln_rho_lo
        # Self-contained 3-line Chebyshev remainder on E_{rho_eff} (ln rho_eff = ln rho - 0.5/M_t >= ln tilde{rho}):
        # rho_eff^{-2*M_t} = e * rho^{-2*M_t} (covered by Decimal(1) inside L2), and 1 - rho_eff^{-2} >= 1 - tilde{rho}^{-2}.
        pen_cheb = d_ln_hi(Decimal(4)) + d_ln_hi(Decimal(1) / (Decimal(1) - d_exp_hi(-Decimal(2) * ln_rhot_lo))) + d_ln_hi(Decimal(2) / (d_exp_lo(ln_rhot_lo) - d_exp_hi(-ln_rhot_lo)))
        A0 = L2_gl_base + growth + Decimal(1) + pen_cheb
        # Exact Liouville Mittag-Leffler arc-length bound on E_{rho_eff}:
        # (pi/(4d)) t'(u) = (pi/(2K'))(1 + sum_{m>=0}(-1)^m[(tanh(pi(u+(2m+1)K)/K')-1) - (tanh(pi(u-(2m+1)K)/K')+1)]).
        # Integrating over x in [0, K] (w = pi*x/K', L = pi*K/K') gives:
        # int_{E_{rho_eff}} |t'(s)||ds| <= (8d/pi)*(L + ln(1 + K'/eps) - ln(1 - e^{-2}) - ln(1 - e^{-2L})).
        L_ml_lo = PI_LO * Kv_lo / Kpv_hi
        L_ml_hi = PI_HI * Kv_hi / Kpv_lo
        ml_const = -d_ln_lo(Decimal(1) - d_exp_hi(-Decimal(2))) - d_ln_lo(Decimal(1) - d_exp_hi(-Decimal(2) * L_ml_lo))
        p0 = PI_HI * Kpv_hi / Kv_lo + Decimal(2) * A0
        I_max = (Decimal(8) * d_hi / PI_LO) * (L_ml_hi + d_ln_hi(Decimal(1) + Decimal(2) * p0) + ml_const)
        assert Decimal(2) * d_ln_hi(I_max) <= p0
        L2 = L2_gl_base + Decimal(1) + d_ln_hi(I_max) + pen_cheb
        assert L2 >= Decimal(10)
        M_t = int(((L2 + growth) / (Decimal(2) * ln_rho_lo)).to_integral_value(rounding=ROUND_CEILING))
        eps_ht_lo = Kv_lo / (PI_HI * Decimal(M_t))
        assert Kv_hi / (PI_LO * Decimal(M_t)) <= Kpv_lo / Decimal(8)
        assert ln_rho_lo - Decimal("0.5") / Decimal(M_t) >= Decimal("0.9") * ln_rho_lo
        I_HT_act = (Decimal(8) * d_hi / PI_LO) * (L_ml_hi + d_ln_hi(Decimal(1) + Kpv_hi / eps_ht_lo) + ml_const)
        assert I_HT_act <= I_max
        N_mid = 4 * M_t

        # Piece 3
        L3_0 = ln_inv_eps1 + d_ln_hi(Decimal(8) * K_p3_ub * C_norm)
        assert L3_0 >= Decimal(5)
        M_est = Decimal(2) * d_sqrt_hi((L3_0 + Decimal(4) * d_ln_hi(Decimal(1) + d_sqrt_hi(L3_0))) / PI_LO) + Decimal(2)
        B_lo = d_exp_lo(lnB)
        L3 = ln_inv_eps1 + d_ln_hi(Decimal(8) * K_p3_ub * C_norm) + Decimal(4) * d_ln_hi(Decimal(1) + (M_est + Decimal(1)) / B_lo)
        inner3 = Decimal(4) * L3 / PI_LO - Decimal(1)
        M_pt = max(4, int(d_sqrt_hi(inner3).to_integral_value(rounding=ROUND_CEILING)) if inner3 > 0 else 4)
        if M_pt % 2 == 1:
            M_pt += 1
        assert Decimal(M_pt) <= M_est
        # Two distinct Gaussian centers (x+1/2 and x-W+1/2), c_0=0 => 2*M_pt-1 nonzero terms per center.
        N_fine = 4 * M_pt - 2

        w_quad_pad = d_exp_hi(-ln_inv_eps1) * (Decimal(1) / (Decimal(16) * K_gauss_ub) + Decimal(1) / Decimal(54) + Decimal(1) / Decimal(150))
        W_mid_ub = c_W * (lnB - Decimal("0.5") * LN2_LO)
        W_coarse_ub = C_norm * Js_ub * (Decimal(2) * PI_HI * g0 + PI_HI * _ERF_G0_HI * h_tilde)
        W_fine_ub = _W_FINE_SELF_UB
        W1_ub = W_coarse_ub + W_mid_ub + W_fine_ub + w_quad_pad
        return {
            "N1": N_coarse + N_mid + N_fine,
            "counts": (N_coarse, N_mid, N_fine),
            "M_om": M_om, "M_t": M_t, "M_pt": M_pt,
            "W1_ub": W1_ub, "h_tilde": h_tilde,
        }


def aniso_smolyak_dec(D_u: int, lnWu: Decimal, D_k: int, lnWk: Decimal, ln_inv_eps: Decimal) -> Dict[str, Any]:
    D = D_u + D_k
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        sum_lnW = Decimal(D_u) * lnWu + Decimal(D_k) * lnWk
        lnW_max = max(lnWu, lnWk)

        def eval_Q(Q: int) -> Dict[str, Any]:
            ln_binom = d_lgamma_hi(Decimal(Q + D + 1)) - d_lgamma_lo(Decimal(D)) - d_lgamma_lo(Decimal(Q + 2))
            L_tot = ln_inv_eps + sum_lnW + Decimal(D) * d_ln_hi(Decimal("1.01")) + d_ln_hi(Decimal(2 * (16 + D))) + ln_binom
            beta = max(
                lnW_max + d_ln_hi(Decimal("4.001")),
                d_ln_hi(Decimal(100)),
                d_ln_hi(Decimal(2 * (Q + D + 1)) / Decimal(Q + 2)),
                L_tot / Decimal(Q + 1),
            )
            ru = [proved_schedule_1d_dec(lnWu, beta * Decimal(q + 1) - lnWu) for q in range(Q + 1)]
            rk = [proved_schedule_1d_dec(lnWk, beta * Decimal(q + 1) - lnWk) for q in range(Q + 1)]
            mu = [r["N1"] for r in ru]
            mk = [r["N1"] for r in rk]
            W1_u = max(r["W1_ub"] for r in ru)
            W1_k = max(r["W1_ub"] for r in rk)
            assert d_exp_hi(-beta) <= Decimal("0.01")
            # Exact integer polynomial convolution (zero float64 rounding in N_Sm!)
            def pmul(p1: List[int], p2: List[int]) -> List[int]:
                out = [0] * (Q + 1)
                for i, ai in enumerate(p1):
                    if ai:
                        for j in range(Q + 1 - i):
                            out[i + j] += ai * p2[j]
                return out
            pdp = [1] + [0] * Q
            for _ in range(D_u):
                pdp = pmul(pdp, mu)
            for _ in range(D_k):
                pdp = pmul(pdp, mk)
            s_lo = max(0, Q - D + 1)
            N_sm_int = sum(pdp[s_lo : Q + 1])
            w_mult_int = sum(math.comb(s + D - 1, D - 1) * math.comb(D - 1, Q - s) for s in range(s_lo, Q + 1))
            l2_W_ub = Decimal(D_u) * d_log2_hi(W1_u) + Decimal(D_k) * d_log2_hi(W1_k) + d_log2_hi(Decimal(w_mult_int))
            return {
                "Q": Q, "beta": beta, "N_sm_int": N_sm_int, "w_mult_int": w_mult_int,
                "l2_W_ub": l2_W_ub, "m_Q_u": mu[-1], "m_Q_k": mk[-1], "counts_Q_u": ru[-1]["counts"], "counts_Q_k": rk[-1]["counts"],
            }

        best = None
        worse_run = 0
        for Q in range(1, min(2 * D, 18) + 1):
            cand = eval_Q(Q)
            if best is None or cand["N_sm_int"] < best["N_sm_int"]:
                best = cand
                worse_run = 0
            else:
                worse_run += 1
                if worse_run >= 3 and Q >= 4:
                    break
        return best


def a64_mul_insns(P_bits: int) -> int:
    w = ceil_div(P_bits, 64)
    return 16 * w * w + 16 * w


def a64_div_insns(P_bits: int) -> int:
    w = ceil_div(P_bits, 64)
    return 16 * P_bits * w


def sp2s_precisions_and_gamma(s: int, m_y: int, M_y: int, P_sum: int) -> Dict[str, Any]:
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        l2_9_4 = d_log2_hi(Decimal("2.253001"))  # (1 + 0.501)^2 exact for LLL(0.99, 0.501)
        # A = s*(s+3)/4 covers both |X_{0,ij}| <= 1/2 and post-S_1 |L'_{1,j}| <= 0.7505.
        l2_A = d_log2_hi(Decimal(s * (s + 3)) / Decimal(4))
        l2_shift = Decimal(2) * d_log2_hi(Decimal(1) + Decimal(s) / Decimal(2))
        l2_inv_lam1_sq = max(Decimal(m_y) + Decimal(s) * l2_9_4, Decimal(M_y) + l2_A) + l2_shift
        # Pre-S_1 (HKZ-reduced) bounds:
        l2_ymax_pre = d_log2_hi(Decimal(s * s)) + Decimal(s - 1) + l2_inv_lam1_sq
        l2_ymin_pre = -Decimal(s * m_y) - Decimal(s - 1) * l2_ymax_pre
        l2_lam_max_pre = l2_ymax_pre + l2_A
        l2_lam_min_pre = l2_ymin_pre - Decimal(s - 1) * l2_9_4
        # Post-S_1 (before HKZ re-runs): y'_2..s = y_2..s^* unchanged, y'_1 >= y_1^*/0.80 > y_1^*,
        # and det(Y') = y'_1*P <= 2^{det_up} together with det(Y) = y_1^* * P >= det(Y_0) >= 2^{-s*m_y}
        # and y'_1 <= 1/y_1^* = P/det(Y) <= 2^{s*m_y}*P cancel P identically: y'_1 <= 2^{0.5*(det_up + s*m_y)}.
        det_up = proved_det_upper_log2(s, m_y, M_y)
        l2_ymax_post = max(l2_ymax_pre, Decimal("0.5") * (det_up + Decimal(s * m_y)))
        l2_lam_max_Y = l2_ymax_post + l2_A
        l2_lam_min_Y = l2_lam_min_pre
        # S_1 swaps rows 1 and s+1 of Gamma (orthogonal, ||S_1||_2 = 1), so ||Gamma_post||_2 == ||Gamma_pre||_2.
        l2_lam_max_G = max(l2_lam_max_pre, -l2_lam_min_pre) + l2_shift
        l2_norm_Gamma = Decimal("0.5") * (l2_lam_max_G + l2_inv_lam1_sq)
        l2_norm_Minv = Decimal("0.5") * (l2_lam_max_Y + Decimal(m_y) + Decimal(s - 1) * l2_9_4)
        l2_norm_Om0 = max(d_log2_hi(Decimal(s) / Decimal(2)), Decimal(M_y) + l2_A) + Decimal(1)
        l2_norm_Om_t = max(d_log2_hi(Decimal(s) / Decimal(2)), l2_lam_max_Y) + Decimal(1)
        l2_re_eval_loss = l2_norm_Gamma + l2_norm_Om0 + l2_norm_Om_t + l2_norm_Minv
        M_cur = max(0, int(l2_lam_max_Y.to_integral_value(rounding=ROUND_CEILING)))
        M_pre = max(0, int(l2_lam_max_pre.to_integral_value(rounding=ROUND_CEILING)))
        m_cur = max(0, int((-l2_lam_min_Y).to_integral_value(rounding=ROUND_CEILING)))
        # P_eval guarantees P_sum relative bits on lambda_min >= 2^{-m_cur} across the entire trajectory.
        P_eval = int((l2_re_eval_loss + Decimal(m_cur + P_sum + 64)).to_integral_value(rounding=ROUND_CEILING))
        # Babai q^2 clearance runs on final HKZ-reduced Y_fin (bounded by M_pre).
        My_lean = 2 * M_pre + m_cur + 2 * (s - 1)
        # During LLL/MLLL starting at post-S_1 Y', max_i ||b_i^*||^2 <= 2^{M_cur} never increases and
        # ||b_i||^2 <= s*2^{M_cur + 4}, so ||U||_F^2 <= s^2 * 2^{M_cur + m_cur + 4}.
        P_re_eval_lll = int((l2_re_eval_loss + Decimal(M_cur + m_cur + 2 * s.bit_length() + 4) + Decimal(m_cur + 64)).to_integral_value(rounding=ROUND_CEILING))
        P_Babai = max(P_eval, 2 * My_lean + m_cur + 4, P_re_eval_lll)
        B_Gamma = int(l2_norm_Gamma.to_integral_value(rounding=ROUND_CEILING)) + 2
        return {"P_eval": P_eval, "P_Babai": P_Babai, "B_Gamma": B_Gamma, "M_cur": M_cur, "M_pre": M_pre, "m_cur": m_cur}


def compute_secp256k1_cm_hkz_ledger(a: int = 11) -> Dict[str, Any]:
    assert a >= 2
    assert SECP_P.bit_length() == 256 and SECP_R.bit_length() == 256
    assert SECP_P % 3 == 1 and SECP_P % 4 == 3 and SECP_R % 3 == 1 and SECP_R % 4 == 1
    assert SECP_R < SECP_P and math.gcd(SECP_R, SECP_P - 1) == 1 and SECP_COFACTOR == 1
    assert SECP_A == 0 and SECP_B == 7 and (SECP_PY * SECP_PY - (SECP_PX ** 3 + 7)) % SECP_P == 0
    assert SECP_P > 16 * a + 5

    B = ceil_kth_root(SECP_R, a)
    assert B >= 16 and B ** a >= SECP_R and (B - 1) ** a < SECP_R
    assert B ** (a - 1) < (SECP_R - 1) // 2

    # CM E^2 parameters (single complete sum over j in [0, r) with phi(x,y)=(zeta_3*x,y), d_m=2)
    s_cols = a
    m_net = a
    m_marks = 2 * a
    n_theta_vars = 2
    net_mult = 2
    boxes_max = a
    deg_m = 2
    s_lat = s_cols + n_theta_vars

    M_inf = B + 2
    S_2 = s_cols * M_inf * M_inf + 2
    H_r = s_cols * M_inf + 2
    deg_wt_D_net = 4 * m_net + (m_net * (m_net - 1)) // 2
    deg_wt_1net = 16 * H_r * H_r + S_2 + (M_inf * M_inf) * deg_wt_D_net
    K = 2 * net_mult * deg_wt_1net + 4 * m_marks
    # Exact algebraic S-degree bound for h_I(S) = D_alg(S)*g_I(S) on CM E^2:
    #   deg_S(D_alg) <= 3*a*(a-1)*M_inf^2, 2-factor cuspidal limit <= (a^2 + 4*a)*M_inf^2,
    #   prod_{i in I} y_i^2 <= 3*m_marks = 6*a, [t^d] (d<=2) <= 4.
    assert (4 * a * a + a) * M_inf * M_inf + 6 * a + 4 <= 2 * deg_wt_1net < K

    L_max = (math.isqrt(1 + 8 * K) - 1) // 2 + 1
    assert (L_max * (L_max + 1)) // 2 > K and ((L_max + 1) * (L_max + 2)) // 2 > K

    E_star = 8 * net_mult * K  # 16*K
    E_q = (n_theta_vars // 2) * (L_max + 1) * (L_max + 2)
    E_kv = 8 * s_cols * L_max * M_inf
    E_diag = 4 * s_cols * s_cols * M_inf * M_inf
    # Strictly sigma-invariant 4-basis D_net,sym in F_p[S]: all 4 pairwise bases Theta_L(U_m^{(+-)} U_n^{(+-)}; q)
    # (4 * a*(a-1) bases, exponent M_inf^2 each) and both unary bases Theta_L(U_m^{(+-)}; q) (2*a*M_inf^2 per factor).
    E_off = 4 * s_cols * (s_cols - 1) * M_inf * M_inf
    # Covers both gamma_P^{j^2} and gamma_Q^{j^2} (2 factors of s_cols^2 * M_inf^2)
    E_xi = 2 * (s_cols * M_inf * M_inf + s_cols * (s_cols - 1) * M_inf * M_inf)
    # Strictly sigma-invariant clearing of U_m^{+-1} across 2 factors of a marks:
    # prod_{m=1}^{2a} [U_m^{(K)}(S) * U_m^{(-),(K)}(S)]^{E_{U,m}} (== 1 mod S^{K+1}, symmetric under U_m <-> U_m^-).
    # Bill explicit 2*M_ex headroom per mark (M_ex = L_max*M_inf + M_inf^2//2) so 2*E_{U,m} + 2*M_ex covers U_m^e directly.
    M_ex = L_max * M_inf + (M_inf * M_inf) // 2
    E_U_m = 2 * L_max * M_inf + (5 * a - 2) * M_inf * M_inf
    E_U = 2 * m_marks * (E_U_m + M_ex)
    E_tp = 6 * s_cols * s_cols * M_inf * M_inf
    E_lin = 4 * s_cols * M_inf + 4 * net_mult * L_max + 32
    W_nonlam_max = E_kv + E_diag + E_off + E_xi + E_U + E_tp + E_lin
    N_0 = 1 + E_star + K * (E_q + W_nonlam_max)
    N_0_stream = N_0 + m_marks * K  # Proposition (oversampled Lagrange-adjoint streaming)
    assert (N_0_stream).bit_length() < 256
    # Itemized distinct bases (4-basis Theta_L(U_m^{(+-)} U_n^{(+-)}), both Theta_L(U_m^{(+-)}), U_m^{(-),(K)},
    # distinct gamma_P/gamma_Q powers): 5*a*(a-1) + 16a + 8 + (4a-2) + (a^2+a) + 8a + 24 = 1020 <= 6a^2+26a+48 = 1060
    n_bases = 6 * s_cols * s_cols + 26 * s_cols + 48

    max_coord = max(B, 2 * L_max + 1) + 2
    L_box_bits = max_coord.bit_length()
    E_conv = 6 * s_cols * s_cols * M_inf * M_inf
    thue_bits = ceil_div(256, 2) + 2
    LamZ_bits = (E_q + W_nonlam_max + E_conv) * thue_bits + (s_cols + 2 * n_theta_vars) * L_box_bits + 32
    E_excl = (4 * n_bases + 16) * (256 + 4)
    l2_Xcrt, sum_p_l2 = certified_crt_dusart_fp48(LamZ_bits, E_excl)
    # Exact multiplicative DFT CRT on Z/(q_j-1)Z with centered odd weight 2*(g_j^c mod q_j)-q_j:
    # all even frequencies vanish identically; odd frequencies pair up to (q_j-1)/4 (q_j==1 mod 4)
    # or (q_j+1)/4 (q_j==3 mod 4), always <= (q_j+1)/4. For X >= 2^22, sum (q+1)/4 <= 0.251*sum q (-1.99b).
    Pi_crt_iv = (sum_p_l2[0] - (2 << 48), sum_p_l2[1] - ((199 * S48) // 100))
    P_0 = 8 + 2 * ceil_div(l2_Xcrt[1], S48)

    # Conservative lam0_base (trivial l^1 triangle bound, zero TightL1BoxBound assumption!)
    l2_Bstar = fp48_add(
        fp48_add(fp48_scale_int(d_log2_int_iv(B + 2), s_cols), fp48_scale_int(d_log2_int_iv(2 * L_max + 3), n_theta_vars)),
        fp48_scale_int(d_log2_int_iv(max_coord), n_theta_vars),
    )
    Lam0_base = ceil_div(l2_Bstar[1] + ((P_0 + 24) << 48), S48)

    # Proved arcsin-sn Accuracy-Level Smolyak (lam = 0.35, y_min = 1/W_axis^2, y_max <= 1)
    W_u, W_k = B, 2 * L_max + 1
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        lnWu = d_ln_hi(Decimal(W_u))
        lnWk = d_ln_hi(Decimal(W_k))
        ln_e = Decimal(Lam0_base + 32) * LN2_HI
    win_res = aniso_smolyak_dec(s_cols, lnWu, n_theta_vars, lnWk, ln_e)
    N_grid_int = win_res["N_sm_int"]
    l2_Ngrid = d_log2_int_iv(N_grid_int)
    l2_W_ub = win_res["l2_W_ub"]
    Lam0 = max(Lam0_base + s_lat * 8 + 64, Lam0_base + int(l2_W_ub.to_integral_value(rounding=ROUND_CEILING)) + 48)
    m_y_bits = 2 * L_box_bits
    M_y_bits = m_y_bits
    n_1d_precomp = (win_res["Q"] + 1) * (win_res["m_Q_u"] + win_res["m_Q_k"])

    # Exact recursive Kannan-HKZ inside Sp_{2s}(Z) with conservative FP hysteresis
    # (trigger < 0.75, err <= 0.05 => theta=0.80, y1_lb=sqrt(0.45)).
    # Each HKZ(k) runs LLL(0.99, 0.501), loops quasi-HKZ swaps when ||b_1||^2 > 3.99*||b_2^*||^2
    # (drop factor r_drop = 1/3.99 + 0.501^2 < 0.5017), runs Enum(k, R_eff_sq=4.0) with 3x c_1 lift,
    # inserts shortest vector v_1, and runs one final HKZ(k-1).
    poly_dim = math.comb(s_lat + deg_m, deg_m)
    theta_flip_det = Decimal("0.80")
    y1_lb = d_sqrt_lo(Decimal("0.45"))
    R_eff_sq = Decimal(4)
    T_max = proved_T_max(s_lat, m_y_bits, M_y_bits, theta_flip_det)
    det_up_dec = proved_det_upper_log2(s_lat, m_y_bits, M_y_bits)
    det_ratio_bits = s_lat * (M_y_bits + m_y_bits)
    lam_max_H0_bits = M_y_bits + 2 * (s_lat + 2).bit_length()
    prec_info = sp2s_precisions_and_gamma(s_lat, m_y_bits, M_y_bits, 1786)
    M_pre_bits = prec_info["M_pre"]
    lam_max_Yfin_bits = M_pre_bits

    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        y1_inv_bits = d_log2_hi(Decimal(1) / y1_lb)
        y_min_inv_bits = y1_inv_bits + min(
            ln_alpha_lls90_hi(s_lat) / LN2_LO,
            Decimal(s_lat - 1) * d_log2_hi(Decimal(1) / Decimal("0.738999")),
            Decimal(s_lat) * ln_gamma_ub_dec(s_lat) / LN2_LO,
        )
        lam_min_Yfin_inv_bits = int((y_min_inv_bits + Decimal(s_lat - 1) * d_log2_hi(Decimal("2.253001"))).to_integral_value(rounding=ROUND_CEILING)) + 1

    l2_C_ub = ceil_div(s_lat.bit_length() + lam_max_H0_bits + lam_min_Yfin_inv_bits + 1, 2)
    l2_K_ub = ceil_div(lam_max_Yfin_bits + m_y_bits + 1, 2)
    l2_Q_ub = l2_C_ub + l2_K_ub
    l2_Cfac_ub = int(((det_up_dec + Decimal(s_lat * m_y_bits)) / Decimal(4)).to_integral_value(rounding=ROUND_CEILING))

    P_sum = Lam0 + l2_Cfac_ub + max(deg_m * l2_K_ub, (deg_m // 2) * l2_Q_ub) + 512
    R_cut_ceil = 1
    e_theta_l2 = e_pack_l2 = e_l2_flt = Decimal(0)
    tail_l2 = Decimal(0)
    for _ in range(20):
        with localcontext() as ctx:
            ctx.prec = DEC_PREC
            ctx.rounding = ROUND_CEILING
            tail_l2 = blichfeldt_theta_ln(s_lat, Decimal("0.05"), d_sqrt_lo(y1_lb)) / LN2_LO
            need_tail_bits = Decimal(P_sum) + tail_l2 + Decimal("0.5") * Decimal(deg_m * lam_min_Yfin_inv_bits) + Decimal(deg_m * s_lat.bit_length()) + Decimal(64)
            R_cut_ceil = int(d_sqrt_hi(need_tail_bits * LN2_HI / (Decimal("0.9") * PI_LO)).to_integral_value(rounding=ROUND_CEILING)) + 2
        e_theta_l2, e_pack_l2, e_l2_flt = hkz_ellipsoid_bounds_log2(s_lat, R_cut_ceil, y1_lb)
        e_ceil = int(e_l2_flt.to_integral_value(rounding=ROUND_CEILING))
        l2_vmax = ceil_div(lam_min_Yfin_inv_bits + 2 * R_cut_ceil.bit_length() + 1, 2)
        need_P_sum = Lam0 + l2_Cfac_ub + max(deg_m * l2_K_ub, (deg_m // 2) * l2_Q_ub) + deg_m * s_lat.bit_length() + deg_m * l2_vmax + poly_dim.bit_length() + e_ceil + 64
        if P_sum >= need_P_sum:
            break
        P_sum = need_P_sum + 32
    else:
        raise RuntimeError("P_sum loop did not converge")

    prec_info = sp2s_precisions_and_gamma(s_lat, m_y_bits, M_y_bits, P_sum)
    P_eval, P_Babai, B_Gamma = prec_info["P_eval"], prec_info["P_Babai"], prec_info["B_Gamma"]
    P_w = max(P_eval, P_Babai)
    M_Gamma_bytes = (2 * s_lat) * (2 * s_lat) * ceil_div(B_Gamma, 8)
    M_KHS_bytes = 16 * s_lat * s_lat * ceil_div(P_w, 8)

    # Exact integer AArch64 costs (explicit restoring division 16*P*ceil(P/64)!)
    m_sum = a64_mul_insns(P_sum)
    m_eval = a64_mul_insns(P_eval)
    d_eval = a64_div_insns(P_eval)
    m_babai = a64_mul_insns(P_Babai)
    d_babai = a64_div_insns(P_Babai)
    m_pw = a64_mul_insns(P_w)
    d_pw = a64_div_insns(P_w)
    m_256 = a64_mul_insns(256)

    # Exact recursive Kannan-HKZ node + LLL(0.99, 0.501) accounting (R_eff_sq = 4.0)
    with localcontext() as ctx:
        ctx.prec = DEC_PREC
        ctx.rounding = ROUND_CEILING
        alpha_lll = Decimal("0.99") - Decimal("0.501") ** 2
        r_drop = Decimal(1) / Decimal("3.99") + Decimal("0.501") ** 2
        ln_inv_alpha = d_ln_hi(Decimal(1) / alpha_lll)
        ln_inv_rdrop = d_ln_lo(Decimal(1) / r_drop)
        # Recurrence over k = 2..s_lat: N(1)=0, C(1)=1, N(k) = c_k*N(k-1) + 3*Enum(k, 4.0), C(k) = c_k*C(k-1) + 1
        rec_nodes = Decimal(0)
        rec_calls = Decimal(1)
        for k_dim in range(2, s_lat + 1):
            sw_k = int((Decimal(k_dim - 1) * ln_inv_alpha / ln_inv_rdrop).to_integral_value(rounding=ROUND_CEILING))
            c_k = sw_k + 2
            ek_l2 = khs_nodes_rigorous_log2(k_dim, R_eff_sq)
            rec_nodes = Decimal(c_k) * rec_nodes + Decimal(3) * (Decimal(2) ** ek_l2)
            rec_calls = Decimal(c_k) * rec_calls + Decimal(1)
        khs_nodes_l2 = d_ln_hi(rec_nodes) / LN2_LO
        hkz_calls_l2 = d_ln_hi(rec_calls) / LN2_LO
        # Unconditional LLL(0.99) swap bounds using proved global floor m_cur (zero HKZ+S_1 drift or telescoping):
        # Every rank-k sublattice L_k of Y^{(t)} has 2^{-k*m_cur} <= det(L_k) <= det(Y^{(t)}) * 2^{(s-k)*m_cur},
        # so D = prod_{k=1}^{s-1} det(L_k)^2 changes by at most 2*(s-1)*(det_up + s*m_cur) per outer call.
        # Multiplying by (T_max + 1) covers all intervening HKZ calls unconditionally (no telescoping needed).
        m_cur_glob = prec_info["m_cur"]
        M_cur_glob = prec_info["M_cur"]
        lgamma_s_l2 = ln_gamma_ub_dec(s_lat) / LN2_LO
        lll_drop_l2 = d_ln_lo(Decimal(1) / Decimal("0.99")) / LN2_HI
        tot_swaps_ub = int(
            (Decimal(T_max + 1) * Decimal(2 * (s_lat - 1)) * (det_up_dec + Decimal(s_lat * m_cur_glob)) / lll_drop_l2)
            .to_integral_value(rounding=ROUND_CEILING)
        )
        inner_lll_swaps_ub = int(
            (Decimal(4 * (s_lat - 1)) * (det_up_dec + Decimal(s_lat * m_cur_glob) + Decimal(2 * s_lat) * lgamma_s_l2) / lll_drop_l2)
            .to_integral_value(rounding=ROUND_CEILING)
        )
        # Verify basis-independent Hermite+Minkowski projected-sublattice swap bounds strictly hold
        assert tot_swaps_ub >= int((Decimal(T_max + 1) * (Decimal((s_lat * (s_lat - 1)) // 2) * Decimal(M_cur_glob + m_cur_glob) + Decimal(s_lat * (s_lat - 1)) * lgamma_s_l2) / lll_drop_l2).to_integral_value(rounding=ROUND_CEILING))
        assert inner_lll_swaps_ub >= int(((Decimal((s_lat - 1) * (s_lat - 1)) * Decimal(M_cur_glob + m_cur_glob) + Decimal(s_lat * (s_lat - 1)) * lgamma_s_l2) / lll_drop_l2).to_integral_value(rounding=ROUND_CEILING))
    # T_prep = (T_max + 1) * [rec_nodes * 16*s^2*(m_pw+d_pw) + rec_calls * inner_lll_swaps_ub * 16*s^2*(m_pw+d_pw)]
    l2_khs_enum = fp48_add(
        fp48_add(d_log2_int_iv(T_max + 1), dec_to_fp48_ub(khs_nodes_l2)),
        d_log2_int_iv(16 * s_lat * s_lat * (m_pw + d_pw)),
    )
    l2_khs_lll = fp48_add(
        fp48_add(d_log2_int_iv(T_max + 1), dec_to_fp48_ub(hkz_calls_l2)),
        d_log2_int_iv(inner_lll_swaps_ub * 16 * s_lat * s_lat * (m_pw + d_pw)),
    )
    l2_khs_prep = fp48_add_l2(l2_khs_enum, l2_khs_lll)
    l2_lll_swaps = d_log2_int_iv(tot_swaps_ub * 16 * s_lat * s_lat * (m_pw + d_pw))
    l2_gamma_eval = d_log2_int_iv((T_max + 1) * 16 * (s_lat ** 3) * (m_pw + d_pw))
    l2_red_ins = fp48_add_l2(fp48_add_l2(l2_khs_prep, l2_lll_swaps), l2_gamma_eval)

    l2_fp_ins = fp48_add(dec_to_fp48_ub(e_l2_flt), d_log2_int_iv((1024 + 8 * poly_dim) * m_sum))
    l2_post_map = d_log2_int_iv(16 * poly_dim * poly_dim * m_sum)
    l2_per_node = fp48_add((S48, S48), fp48_add_l2(fp48_add_l2(l2_red_ins, l2_fp_ins), l2_post_map))

    # Bill oversampled N_0_stream = N_0 + m_marks*K everywhere streaming runs!
    l2_boxes = d_log2_int_iv(boxes_max)
    l2_N0 = d_log2_int_iv(N_0)
    l2_N0s = d_log2_int_iv(N_0_stream)
    l2_marks = (m_marks << 48, m_marks << 48)
    l2_main_ins = fp48_add(
        fp48_add(l2_boxes, fp48_add(l2_N0s, Pi_crt_iv)),
        fp48_add(l2_marks, fp48_add(l2_Ngrid, l2_per_node)),
    )

    # Secondary overheads (all explicitly billed)
    l2_K = d_log2_int_iv(K)
    l2_pdim = d_log2_int_iv(poly_dim)
    Xcrt_ceil = 1 << ceil_div(l2_Xcrt[1], S48)
    l2_setup = d_log2_int_iv(1 << 40)  # covers canonical JSON, Cornacchia, zeta_3/lam, sqrt(disc), [x]P==Q
    l2_series = fp48_add(d_log2_int_iv(n_bases * m_256), fp48_scale_int(l2_K, 3))
    l2_fib_eval = fp48_add(fp48_add(l2_N0s, d_log2_int_iv(n_bases * 2 * m_256)), l2_K)
    # Hua (1942) least positive primitive root bound g(q) < 2^{omega(q-1)+1} sqrt(q), testing <= omega_ub factors * 2*log2(q) muls
    omega_ub, _pr_prod = 0, 1
    for _pr in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        if _pr_prod * _pr > Xcrt_ceil:
            break
        _pr_prod *= _pr
        omega_ub += 1
    assert _pr_prod * 101 > Xcrt_ceil
    l2_Xcrt_bits = ceil_div(l2_Xcrt[1], S48)
    cand_test_insns = max(1, omega_ub) * 2 * l2_Xcrt_bits * 256
    l2_dlog_tab = fp48_add(
        fp48_add(fp48_add(l2_boxes, l2_N0s), l2_marks),
        fp48_add(sum_p_l2, d_log2_int_iv((1 << (omega_ub + 1)) * (1 << ceil_div(l2_Xcrt_bits, 2)) * cand_test_insns)),
    )
    # M(S) mod S^{K+1} setup + streaming M'(s_r) = (-1)^{N-s_r}(s_r-1)!(N-s_r)!/prod_{t=1}^{m_bad}(s_r - z_t)
    # Billing explicit 4x factor for factorial update, subtraction, multiplication, and field inversion per node.
    l2_M_poly = fp48_add(fp48_add(d_log2_int_iv(4 * (N_0_stream + n_bases * K)), l2_K), d_log2_int_iv(n_bases * m_256))
    l2_quad_1d = d_log2_int_iv(n_1d_precomp * 16 * P_sum * P_sum * m_sum)
    # Streaming oversampled Lagrange-adjoint weights + accumulation + WHT + D_net_sym^{-1}*D_alg mod S^{K+1}
    l2_interp_wht = fp48_add(
        fp48_add(fp48_add(l2_pdim, l2_boxes), fp48_add(l2_marks, l2_N0s)),
        fp48_add(fp48_scale_int(l2_K, 2), d_log2_int_iv(128 * m_256)),
    )
    l2_stream_extra = fp48_add(
        fp48_add(l2_boxes, l2_N0s),
        d_log2_int_iv(((m_marks + 1) * (K + 1) + poly_dim * (1 << m_marks)) * 16 * m_256),
    )
    # Direct O(q_j)-time / O(P_sum)-space DFT weight w_hat(t) evaluation per odd t + S_add(t) combine
    l2_crt_combine = fp48_add(
        fp48_add(fp48_add(l2_pdim, l2_boxes), fp48_add(l2_marks, l2_N0s)),
        fp48_add(Pi_crt_iv, d_log2_int_iv(Xcrt_ceil * 128 * m_sum)),
    )
    l2_crt_recon = fp48_add_l2(
        l2_crt_combine,
        fp48_add(fp48_add(fp48_add(l2_pdim, l2_boxes), fp48_add(l2_marks, l2_N0s)), d_log2_int_iv(32 * LamZ_bits * LamZ_bits)),
    )
    l2_post = d_log2_int_iv(1 << 50)

    l2_total_ins = l2_main_ins
    for term in (l2_setup, l2_series, l2_fib_eval, l2_dlog_tab, l2_M_poly, l2_quad_1d, l2_interp_wht, l2_stream_extra, l2_crt_recon, l2_post):
        l2_total_ins = fp48_add_l2(l2_total_ins, term)

    # Explicit +1 bit (2x) outer safety margin
    l2_total_padded = fp48_add(l2_total_ins, (S48, S48))
    l2_C = d_log2_int_iv(REF_UNIT_C)
    l2_W = fp48_sub(l2_total_padded, l2_C)

    score_str, score_frac = fp48_ceil_decimal_str(l2_W[1], digits=12)
    assert score_frac >= Fraction(l2_W[1], S48)

    # Exact integer peak RAM inventory (oversampled Lagrange-adjoint streaming)
    bytes_sum = ceil_div(P_sum, 8)
    lat_bytes = 2 * poly_dim * bytes_sum + M_Gamma_bytes + M_KHS_bytes + s_lat * 1024
    series_bytes = n_bases * (K + 1) * 32
    dlog_tab_bytes = Xcrt_ceil * ceil_div(ceil_div(l2_Xcrt[1], S48), 8) * 2  # dlog_{g_j} table for multiplicative CRT
    M_poly_bytes = (K + 1) * 32 * 4
    quad_1d_bytes = n_1d_precomp * bytes_sum * 4
    accum_unstr_bytes = poly_dim * (1 << m_marks) * (K + 1) * 32
    # Include bad_roots (n_bases * K * 32 B), per-s_r WHT buffer, and 3 single-pass h_I(1) accumulators for (c_1,c_2) in {(1,0),(0,1),(1,1)}
    bad_roots_bytes = n_bases * K * 32
    wht_buf_bytes = poly_dim * (1 << m_marks) * 32
    accum_2b_bytes = poly_dim * (1 << m_marks) * 32 + wht_buf_bytes + (m_marks + 2) * (K + 1) * 32 + 3 * (1 << m_marks) * 32
    crt_buf_bytes = poly_dim * ceil_div(LamZ_bits, 8) * 4
    peak_mem_str_bytes = lat_bytes + series_bytes + bad_roots_bytes + dlog_tab_bytes + M_poly_bytes + quad_1d_bytes + accum_2b_bytes + crt_buf_bytes
    peak_mem_unstr_bytes = lat_bytes + series_bytes + bad_roots_bytes + dlog_tab_bytes + M_poly_bytes + quad_1d_bytes + accum_unstr_bytes + crt_buf_bytes
    mem_str_log2, _ = fp48_ceil_decimal_str(d_log2_int_iv(peak_mem_str_bytes)[1], digits=4)
    mem_unstr_log2, _ = fp48_ceil_decimal_str(d_log2_int_iv(peak_mem_unstr_bytes)[1], digits=4)
    lat_mem_log2, _ = fp48_ceil_decimal_str(d_log2_int_iv(lat_bytes)[1], digits=4)

    return {
        "a": a, "B": B, "B_bits": B.bit_length(),
        "s_cols": s_cols, "m_net": m_net, "m_marks": m_marks, "s_lat": s_lat,
        "n_theta_vars": n_theta_vars, "deg_m": deg_m, "boxes_max": boxes_max,
        "M_inf": M_inf, "S_2": S_2, "H_r": H_r, "deg_wt_D_net": deg_wt_D_net, "deg_wt_1net": deg_wt_1net,
        "K": K, "L_max": L_max, "E_star": E_star, "E_q": E_q,
        "E_kv": E_kv, "E_diag": E_diag, "E_off": E_off, "E_xi": E_xi,
        "E_U_m": E_U_m, "E_U": E_U, "E_tp": E_tp, "E_lin": E_lin,
        "W_nonlam_max": W_nonlam_max, "N_0": N_0, "N_0_stream": N_0_stream, "n_bases": n_bases,
        "max_coord": max_coord, "L_box_bits": L_box_bits, "E_conv": E_conv,
        "LamZ_bits": LamZ_bits, "E_excl": E_excl,
        "l2_Xcrt_hi_str": fp48_ceil_decimal_str(l2_Xcrt[1], 4)[0],
        "P_0": P_0, "Lam0_base": Lam0_base, "Lam0": Lam0,
        "Q_smolyak": win_res["Q"], "N_grid_bits_ub": fp48_ceil_decimal_str(l2_Ngrid[1], 4)[0],
        "l2_W_smolyak_ub": dec_ceil_str(l2_W_ub, 4), "m_Q_u": win_res["m_Q_u"], "m_Q_k": win_res["m_Q_k"],
        "counts_Q_u": list(win_res["counts_Q_u"]), "counts_Q_k": list(win_res["counts_Q_k"]),
        "n_1d_precomp": n_1d_precomp,
        "poly_dim": poly_dim, "m_y_bits": m_y_bits, "M_y_bits": M_y_bits,
        "T_max": T_max, "tot_swaps_ub": tot_swaps_ub,
        "R_cut_ceil": R_cut_ceil, "lam_min_Yfin_inv_bits": lam_min_Yfin_inv_bits,
        "e_theta_log2": dec_ceil_str(e_theta_l2, 4), "e_pack_log2": dec_ceil_str(e_pack_l2, 4), "E_log2_ub": dec_ceil_str(e_l2_flt, 4),
        "tail_l2": dec_ceil_str(tail_l2, 4), "khs_nodes_log2_ub": dec_ceil_str(khs_nodes_l2, 4), "hkz_calls_log2_ub": dec_ceil_str(hkz_calls_l2, 4),
        "P_sum": P_sum, "P_eval": P_eval, "P_Babai": P_Babai, "B_Gamma": B_Gamma,
        "M_Gamma_bytes": M_Gamma_bytes, "M_KHS_bytes": M_KHS_bytes,
        "components_log2_ub": {
            "boxes": fp48_ceil_decimal_str(l2_boxes[1], 4)[0],
            "N_0": fp48_ceil_decimal_str(l2_N0[1], 4)[0],
            "N_0_stream": fp48_ceil_decimal_str(l2_N0s[1], 4)[0],
            "CRT_chars": fp48_ceil_decimal_str(Pi_crt_iv[1], 4)[0],
            "m_marks": fp48_ceil_decimal_str(l2_marks[1], 4)[0],
            "N_grid": fp48_ceil_decimal_str(l2_Ngrid[1], 4)[0],
            "khs_prep": fp48_ceil_decimal_str(l2_khs_prep[1], 4)[0],
            "lll_swaps": fp48_ceil_decimal_str(l2_lll_swaps[1], 4)[0],
            "gamma_eval": fp48_ceil_decimal_str(l2_gamma_eval[1], 4)[0],
            "red_insns": fp48_ceil_decimal_str(l2_red_ins[1], 4)[0],
            "fp_insns": fp48_ceil_decimal_str(l2_fp_ins[1], 4)[0],
            "post_map_insns": fp48_ceil_decimal_str(l2_post_map[1], 4)[0],
            "per_node_insns": fp48_ceil_decimal_str(l2_per_node[1], 4)[0],
            "main_insns": fp48_ceil_decimal_str(l2_main_ins[1], 4)[0],
            "stream_extra_insns": fp48_ceil_decimal_str(l2_stream_extra[1], 4)[0],
            "dlog_tab_insns": fp48_ceil_decimal_str(l2_dlog_tab[1], 4)[0],
            "M_poly_insns": fp48_ceil_decimal_str(l2_M_poly[1], 4)[0],
            "quad_1d_insns": fp48_ceil_decimal_str(l2_quad_1d[1], 4)[0],
            "interp_wht_insns": fp48_ceil_decimal_str(l2_interp_wht[1], 4)[0],
            "crt_recon_insns": fp48_ceil_decimal_str(l2_crt_recon[1], 4)[0],
            "total_insns_2x_padded": fp48_ceil_decimal_str(l2_total_padded[1], 4)[0],
            "log2_C_1000": fp48_ceil_decimal_str(l2_C[0], 4)[0],
        },
        "ram_breakdown_bytes": {
            "lat_bytes": lat_bytes, "series_bytes": series_bytes, "bad_roots_bytes": bad_roots_bytes,
            "dlog_tab_bytes": dlog_tab_bytes, "M_poly_bytes": M_poly_bytes, "quad_1d_bytes": quad_1d_bytes,
            "accum_2b_bytes": accum_2b_bytes, "wht_buf_bytes": wht_buf_bytes, "accum_unstr_bytes": accum_unstr_bytes, "crt_buf_bytes": crt_buf_bytes,
        },
        "peak_mem_bytes": peak_mem_str_bytes,
        "peak_mem_bytes_log2_ub": mem_str_log2,
        "peak_mem_unstr_bytes_log2_ub": mem_unstr_log2,
        "lat_bytes_log2_ub": lat_mem_log2,
        "claimed_score_exact_fp48_ub": fp48_ceil_decimal_str(l2_W[1], digits=15)[0],
        "claimed_score_str": score_str,
        "claimed_score_numerator": str(score_frac.numerator),
        "claimed_score_denominator": str(score_frac.denominator),
    }


def main() -> None:
    sweep = {}
    for a in (9, 10, 11, 12, 13):
        r = compute_secp256k1_cm_hkz_ledger(a)
        sweep[str(a)] = r["claimed_score_str"]
    best_a = min(sweep, key=lambda k: Decimal(sweep[k]))
    res = compute_secp256k1_cm_hkz_ledger(int(best_a))
    res["sweep_a_9_13"] = sweep
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
