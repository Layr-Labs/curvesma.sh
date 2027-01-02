"""Exact Z/2^64Z algebraic proof, single-source interval steps, exact Farkas 171/342 proof,
and adversarial corner-vector auditor for Track W50 (bls-v108-w52):
  - Fused 6-bit 64e in-register R8x8_bot v107 (pp/bp/pb + _pos, 17-add DP ptrs + u64)
  - NEW12BF_untw / NEW12BF_B4 / NEW12BF_B5 / NEW12BF_B4_neg / NEW12BF_B5_neg (u64)
  - NEW12BF_pw_mont_tr8 u128 (folded #464, 664.0625 Ir/64e)
  - 16-sym R8_12BF v107 (u128/m128/m64_4g/m32_4g/nv8_8g + nr8bf, zero r8_ex!)
  - Fused-Shoup R4 inv12_u64 (+, -, Seam B s8, ns8, 877.0625 Ir/96e)
  - Offset-x19 idft6_u64 (nobar_x0 & bar2 + Seam B off3_u64, s4 u64 + s1..s5 u32), fwd12_u64, Seams B/C/D/E.
Author: odinfree | Pure 7-bit ASCII.
"""
from __future__ import annotations
from fractions import Fraction
from typing import Callable, Dict, List, Tuple
import math
import random
from ledger_prob import BLS_P, HEADLINE_CRT_STEP, HEADLINE_D, V76_CRT10_18X_C_LIST, V110_18X_HYBRID_SCHEDS

MASK192 = (1 << 192) - 1
MASK256 = (1 << 256) - 1
MASK64 = (1 << 64) - 1
SIGN64 = 1 << 63
S_R8_12BF = (1, 1, 1, 1, -1, -1, -1, -1)
S_R4 = (1, 1, -1, -1)
FWD12_SIGNS = (1, 1, 1, -1, 1, -1, 1, 1, 1, 1, -1, -1)


def _s64(x: int) -> int:
    v = x & MASK64
    return v - (1 << 64) if v >= SIGN64 else v


def _exact_round_div(num: int, den: int) -> int:
    return (num + (den >> 1)) // den


def _center_mod(x: int, q: int) -> int:
    r = x % q
    return r - q if r > (q >> 1) else r


def _shoup_pair(w: int, q: int, neg_sh: bool = False) -> Tuple[int, int]:
    wc = _center_mod(w, q)
    sh = _exact_round_div(wc << 64, q) if wc >= 0 else -_exact_round_div((-wc) << 64, q)
    return wc, (-sh if neg_sh else sh)


def _find_g(c: int, q: int) -> int:
    pf = sorted({2, 3} | {df for df in range(2, 550) if c % df == 0})
    return next(x for x in range(2, 500) if all(pow(x, (q - 1) // f, q) != 1 for f in pf))


def _py_r8_ct_ref(vec8: List[int], tw7: List[int], w8: int, q: int) -> List[int]:
    r0 = vec8[0] % q
    r1 = (vec8[1] * tw7[3]) % q
    r2 = (vec8[2] * tw7[1]) % q
    r3 = (vec8[3] * tw7[5]) % q
    r4 = (vec8[4] * tw7[0]) % q
    r5 = (vec8[5] * tw7[4]) % q
    r6 = (vec8[6] * tw7[2]) % q
    r7 = (vec8[7] * tw7[6]) % q
    w2 = (w8 * w8) % q
    w3 = (w2 * w8) % q
    a0, a4 = r0 + r4, r0 - r4
    a1, a5 = r1 + r5, (r1 - r5) * w8
    a2, a6 = r2 + r6, (r2 - r6) * w2
    a3, a7 = r3 + r7, (r3 - r7) * w3
    b0, b2 = a0 + a2, a0 - a2
    b1, b3 = a1 + a3, (a1 - a3) * w2
    b4, b6 = a4 + a6, a4 - a6
    b5, b7 = a5 + a7, (a5 - a7) * w2
    return [
        (b0 + b1) % q, (b4 + b5) % q, (b2 + b3) % q, (b6 + b7) % q,
        (b0 - b1) % q, (b4 - b5) % q, (b2 - b3) % q, (b6 - b7) % q,
    ]


def _py_r8_gs_ref(vec8: List[int], tw7: List[int], w8i: int, q: int) -> List[int]:
    w2 = (w8i * w8i) % q
    w3 = (w2 * w8i) % q
    a0, a4 = vec8[0] + vec8[4], vec8[0] - vec8[4]
    a1, a5 = vec8[1] + vec8[5], (vec8[1] - vec8[5]) * w8i
    a2, a6 = vec8[2] + vec8[6], (vec8[2] - vec8[6]) * w2
    a3, a7 = vec8[3] + vec8[7], (vec8[3] - vec8[7]) * w3
    b0, b2 = a0 + a2, a0 - a2
    b1, b3 = a1 + a3, (a1 - a3) * w2
    b4, b6 = a4 + a6, a4 - a6
    b5, b7 = a5 + a7, (a5 - a7) * w2
    return [
        (b0 + b1) % q, ((b4 + b5) * tw7[3]) % q, ((b2 + b3) * tw7[1]) % q, ((b6 + b7) * tw7[5]) % q,
        ((b0 - b1) * tw7[0]) % q, ((b4 - b5) * tw7[4]) % q, ((b2 - b3) * tw7[2]) % q, ((b6 - b7) * tw7[6]) % q,
    ]


def _pack_r8_12bf_tw_grp(emu, addr: int, bt: int, w8: int, w4: int, q: int, is_neg: bool) -> None:
    w2 = (bt * bt) % q
    w4g = (w2 * w2) % q
    s = -1 if is_neg else 1
    vals = [w4g, w2, (-w4 * w2) % q, (s * bt) % q, (-s * w4 * bt) % q, (s * w8 * bt) % q, (-s * w4 * w8 * bt) % q]
    for k, v in enumerate(vals):
        wc, sh = _shoup_pair(v, q, neg_sh=is_neg)
        emu.write_s64(addr + 16 * k, wc)
        emu.write_s64(addr + 16 * k + 8, sh)
    emu.write_s64(addr + 112, 0)
    emu.write_s64(addr + 120, 0)


def _pack_r8x8_tile_tw(emu, addr: int, w_up: int, w_lo_list: List[int], w8: int, w4: int, q: int, is_neg_tile: bool, perm: bool = False) -> None:
    """Pack exact 128-word (16 x ld64b = 1024 B) twiddle block for one 64e tile of r8x8_bot (standard or W56 perm)."""
    def _up_pair(v: int) -> Tuple[int, int]:
        return _shoup_pair(v % q, q, neg_sh=is_neg_tile)

    def _lo7(w1: int, is_neg_vec: bool) -> List[Tuple[int, int]]:
        w2 = (w1 * w1) % q
        w4l = (w2 * w2) % q
        nj = (-w4) % q
        if perm or not is_neg_vec:
            vs = [w4l, (nj * w2) % q, w2, (w8 * w1) % q, w1, (nj * w1) % q, (nj * w8 * w1) % q]
        else:
            vs = [w4l, w2, (nj * w2) % q, (w4 * w8 * w1) % q, (w4 * w1) % q, (-w8 * w1) % q, (-w1) % q]
        return [_shoup_pair(v % q, q, neg_sh=False) for v in vs]

    u2 = (w_up * w_up) % q
    u4 = (u2 * u2) % q
    nj = (-w4) % q
    s = -1 if is_neg_tile else 1
    U_w4 = _up_pair(u4)
    U_w2 = _up_pair(u2)
    U_jw1 = _up_pair(s * nj * w_up)
    U_jw2 = _up_pair(nj * u2)
    U_w8w1 = _up_pair(s * w8 * w_up)
    U_w1 = _up_pair(s * w_up)
    U_jw8w1 = _up_pair(s * nj * w8 * w_up)
    if not is_neg_tile:
        p_s7 = _lo7(w_lo_list[6], True) + _lo7(w_lo_list[2], False)
        p_s10 = _lo7(w_lo_list[1], False) + _lo7(w_lo_list[5], True)
        p_s11 = _lo7(w_lo_list[4], True) + _lo7(w_lo_list[0], False)
        p_s12 = _lo7(w_lo_list[3], False) + _lo7(w_lo_list[7], True)
    else:
        p_s7 = _lo7(w_lo_list[2], False) + _lo7(w_lo_list[6], True)
        p_s10 = _lo7(w_lo_list[5], True) + _lo7(w_lo_list[1], False)
        p_s11 = _lo7(w_lo_list[0], False) + _lo7(w_lo_list[4], True)
        p_s12 = _lo7(w_lo_list[7], True) + _lo7(w_lo_list[3], False)
    pairs = [U_w4, U_w2, U_jw1] + p_s7 + [U_jw2, U_w8w1] + p_s10 + [U_w1] + p_s11 + [U_jw8w1] + p_s12 + [(0, 0)]
    assert len(pairs) == 64
    for i, (wc, sh) in enumerate(pairs):
        emu.write_s64(addr + 16 * i, wc)
        emu.write_s64(addr + 16 * i + 8, sh)


def _py_r8x8_ref(vec64: List[int], w_up: int, w_lo_list: List[int], w8: int, q: int) -> List[int]:
    tw_up = [pow(w_up, e, q) for e in (4, 2, 6, 1, 5, 3, 7)]
    st0 = [0] * 64
    for l in range(8):
        y8 = _py_r8_ct_ref([vec64[l + 8 * k] for k in range(8)], tw_up, w8, q)
        for k in range(8):
            st0[l + 8 * k] = y8[k]
    out = []
    for k in range(8):
        w1 = w_lo_list[k]
        tw_lo = [pow(w1, e, q) for e in (4, 2, 6, 1, 5, 3, 7)]
        out.extend(_py_r8_ct_ref(st0[8 * k : 8 * k + 8], tw_lo, w8, q))
    return out


def _pack_inv12_r4fuse_tw(emu, addr: int, w1: int, w4i: int, q: int) -> None:
    w2 = (w1 * w1) % q
    for k, v in enumerate((w2, w1, (-w4i * w1) % q)):
        wc, sh = _shoup_pair(v, q, False)
        emu.write_s64(addr + 16 * k, wc)
        emu.write_s64(addr + 16 * k + 8, sh)


def _pack_new12bf_spec(q: int, mu: int, w8: int, w4: int, is_neg: bool = False) -> List[int]:
    nj = (-w4) % q
    if not is_neg:
        return [q, mu, *_shoup_pair(nj, q, False), *_shoup_pair(w8, q, False), *_shoup_pair((-w4 * w8) % q, q, False)]
    return [
        q, mu, *_shoup_pair(nj, q, False), *_shoup_pair((-w8) % q, q, False),
        *_shoup_pair((w4 * w8) % q, q, False), *_shoup_pair(w4, q, False),
    ]


def add_iv(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub_iv(a, b):
    return (a[0] - b[1], a[1] - b[0])


def neg_iv(a):
    return (-a[1], -a[0])


def mul2_iv(a):
    return (2.0 * a[0], 2.0 * a[1])


def union_iv(*ivs):
    return (min(x[0] for x in ivs), max(x[1] for x in ivs))


def mx_iv(*ivs):
    return max(max(abs(x[0]), abs(x[1])) for x in ivs)


def bar_pos(a, qv):
    mu = _exact_round_div(1 << 64, qv)
    e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
    return (-e, 1.0 + e)


def bar_neg(a, qv):
    mu = _exact_round_div(1 << 64, qv)
    e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
    return (-1.0 - e, e)


def shoup_iv(a, H, is_madd: bool):
    e = mx_iv(a) / (4.0 * H)
    return (-1.0 - e, e) if is_madd else (-e, 1.0 + e)


def step_new12bf_untw_lanes(qv: int, H: float, r):
    """Single-source exact interval step for W45 NEW12BF_untw (0-bar, outputs S_R8_12BF)."""
    a0, nb0 = add_iv(r, r), sub_iv(r, r)
    u0, nu2 = add_iv(a0, a0), sub_iv(a0, a0)
    snb2 = shoup_iv(nb0, H, False)
    nu3, u1 = add_iv(nb0, snb2), sub_iv(snb2, nb0)
    y0, ny4 = add_iv(u0, u0), sub_iv(u0, u0)
    sv1 = shoup_iv(u1, H, False)
    y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
    snv2 = shoup_iv(nu2, H, False)
    ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
    snv3 = shoup_iv(nu3, H, False)
    ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    pk = mx_iv(r, a0, nb0, u0, nu2, snb2, nu3, u1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7)
    return pk, (y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))


def step_new12bf_b2(qv: int, H: float, r, is_neg: bool = False):
    """Single-source exact interval step for W56 NEW12BF_B2 (2 bars: u0, v0)."""
    assert not is_neg
    a0, nb0_raw = add_iv(r, r), sub_iv(r, r)
    u0_raw, nu2 = add_iv(a0, a0), sub_iv(a0, a0)
    u0, v0 = bar_pos(u0_raw, qv), bar_pos(u0_raw, qv)
    snb2 = shoup_iv(nb0_raw, H, False)
    nu3, u1 = add_iv(nb0_raw, snb2), sub_iv(snb2, nb0_raw)
    snb3 = shoup_iv(nb0_raw, H, False)
    nv3, v1 = add_iv(nb0_raw, snb3), sub_iv(snb3, nb0_raw)
    sv1, snv2, snv3 = shoup_iv(v1, H, False), shoup_iv(nu2, H, False), shoup_iv(nv3, H, False)
    y0, ny4 = add_iv(u0, v0), sub_iv(v0, u0)
    y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
    ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
    ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    pk = mx_iv(r, a0, nb0_raw, u0_raw, nu2, u0, v0, snb2, nu3, u1, snb3, nv3, v1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7)
    return pk, union_iv(y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))


def step_new12bf_b3(qv: int, H: float, r, is_neg: bool = False):
    """Single-source exact interval step for W56 NEW12BF_B3 (3 bars: u0, v0, nu2)."""
    assert not is_neg
    a0, nb0_raw = add_iv(r, r), sub_iv(r, r)
    u0_raw, nu2_raw = add_iv(a0, a0), sub_iv(a0, a0)
    u0, v0, nu2 = bar_pos(u0_raw, qv), bar_pos(u0_raw, qv), bar_pos(nu2_raw, qv)
    snb2 = shoup_iv(nb0_raw, H, False)
    nu3, u1 = add_iv(nb0_raw, snb2), sub_iv(snb2, nb0_raw)
    snb3 = shoup_iv(nb0_raw, H, False)
    nv3, v1 = add_iv(nb0_raw, snb3), sub_iv(snb3, nb0_raw)
    sv1, snv2, snv3 = shoup_iv(v1, H, False), shoup_iv(nu2_raw, H, False), shoup_iv(nv3, H, False)
    y0, ny4 = add_iv(u0, v0), sub_iv(v0, u0)
    y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
    ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
    ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    pk = mx_iv(r, a0, nb0_raw, u0_raw, nu2_raw, u0, v0, nu2, snb2, nu3, u1, snb3, nv3, v1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7)
    return pk, union_iv(y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))


def step_new12bf_b4s1(qv: int, H: float, r, is_neg: bool = False):
    """Single-source exact interval step for W56 NEW12BF_B4S1 (4 bars: Stage-1 sums a0,a2,a1,a3)."""
    assert not is_neg
    a0_raw, nb0_raw = add_iv(r, r), sub_iv(r, r)
    a0 = bar_pos(a0_raw, qv)
    u0, nu2 = add_iv(a0, a0), sub_iv(a0, a0)
    snb2 = shoup_iv(nb0_raw, H, False)
    nu3, u1 = add_iv(nb0_raw, snb2), sub_iv(snb2, nb0_raw)
    snb3 = shoup_iv(nb0_raw, H, False)
    nv3, v1 = add_iv(nb0_raw, snb3), sub_iv(snb3, nb0_raw)
    sv1, snv2, snv3 = shoup_iv(v1, H, False), shoup_iv(nu2, H, False), shoup_iv(nv3, H, False)
    y0, ny4 = add_iv(u0, u0), sub_iv(u0, u0)
    y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
    ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
    ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    pk = mx_iv(r, a0_raw, nb0_raw, a0, u0, nu2, snb2, nu3, u1, snb3, nv3, v1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7)
    return pk, union_iv(y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))


def step_new12bf_b4(qv: int, H: float, r, is_neg: bool = False):
    """Single-source exact interval step for W45 NEW12BF_B4 / NEW12BF_B4_neg."""
    iv = neg_iv(r) if is_neg else r
    a0, nb0_raw = add_iv(iv, iv), sub_iv(iv, iv)
    u0_raw, nu2_raw = add_iv(a0, a0), sub_iv(a0, a0)
    u0 = bar_pos(u0_raw, qv)
    v0 = bar_pos(u0_raw, qv)
    nu2 = bar_pos(nu2_raw, qv)
    nb0_b = bar_pos(nb0_raw, qv)
    snb2 = shoup_iv(nb0_raw, H, False)
    nu3, u1 = add_iv(nb0_b, snb2), sub_iv(snb2, nb0_b)
    snb3 = shoup_iv(nb0_raw, H, False)
    nv3, v1 = add_iv(nb0_raw, snb3), sub_iv(snb3, nb0_raw)
    sv1 = shoup_iv(v1, H, False)
    snv2 = shoup_iv(nu2_raw, H, False)
    snv3 = shoup_iv(nv3, H, False)
    if not is_neg:
        y0, ny4 = add_iv(u0, v0), sub_iv(v0, u0)
        y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
        ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
        ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    else:
        ny4 = sub_iv(u0, v0)
        ny0 = add_iv(ny4, mul2_iv(v0))
        y0 = neg_iv(ny0)
        ny5, y1 = add_iv(u1, sv1), sub_iv(sv1, u1)
        y2, ny6 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
        y3, ny7 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    pk = mx_iv(
        iv, a0, nb0_raw, u0_raw, nu2_raw, u0, v0, nu2, nb0_b, snb2, nu3, u1,
        snb3, nv3, v1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7,
    )
    return pk, union_iv(y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))


def step_new12bf_b5(qv: int, H: float, r, is_neg: bool = False):
    """Single-source exact interval step for W45 NEW12BF_B5 / NEW12BF_B5_neg."""
    iv = neg_iv(r) if is_neg else r
    a0_raw, nb0_raw = add_iv(iv, iv), sub_iv(iv, iv)
    a0 = bar_pos(a0_raw, qv)
    nb0_b = bar_pos(nb0_raw, qv)
    u0, nu2 = add_iv(a0, a0), sub_iv(a0, a0)
    snb2 = shoup_iv(nb0_raw, H, False)
    nu3, u1 = add_iv(nb0_b, snb2), sub_iv(snb2, nb0_b)
    snb3 = shoup_iv(nb0_raw, H, False)
    nv3, v1 = add_iv(nb0_raw, snb3), sub_iv(snb3, nb0_raw)
    sv1 = shoup_iv(v1, H, False)
    snv2 = shoup_iv(nu2, H, False)
    snv3 = shoup_iv(nv3, H, False)
    if not is_neg:
        y0, ny4 = add_iv(u0, u0), sub_iv(u0, u0)
        y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
        ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
        ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    else:
        ny4 = sub_iv(u0, u0)
        ny0 = add_iv(ny4, mul2_iv(u0))
        y0 = neg_iv(ny0)
        ny5, y1 = add_iv(u1, sv1), sub_iv(sv1, u1)
        y2, ny6 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
        y3, ny7 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
    pk = mx_iv(
        iv, a0_raw, nb0_raw, a0, nb0_b, u0, nu2, snb2, nu3, u1,
        snb3, nv3, v1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7,
    )
    return pk, union_iv(y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))


def step_r8_12bf(qv: int, H: float, in_iv, bar_r0: bool):
    """Single-source exact interval step for 12-Butterfly Fused-Shoup Radix-8 CT (S_R8_12BF)."""
    pk_all = 0.0
    outs = []
    for neg_in in (False, True):
        m = neg_in
        iv = neg_iv(in_iv) if neg_in else in_iv
        r0 = (bar_neg(iv, qv) if neg_in else bar_pos(iv, qv)) if bar_r0 else iv
        t4 = shoup_iv(iv, H, m)
        t6 = shoup_iv(iv, H, m)
        t5 = shoup_iv(iv, H, m)
        t7 = shoup_iv(iv, H, m)
        a0, nb0 = add_iv(r0, t4), sub_iv(t4, r0)
        a2, nb2 = add_iv(iv, t6), sub_iv(t6, iv)
        a1, nb1 = add_iv(iv, t5), sub_iv(t5, iv)
        a3, nb3 = add_iv(iv, t7), sub_iv(t7, iv)
        sa2 = shoup_iv(a2, H, m)
        u0, nu2 = add_iv(a0, sa2), sub_iv(sa2, a0)
        snb2 = shoup_iv(nb2, H, m)
        nu3, u1 = add_iv(nb0, snb2), sub_iv(snb2, nb0)
        sa3 = shoup_iv(a3, H, m)
        v0, nv2 = add_iv(a1, sa3), sub_iv(sa3, a1)
        snb3 = shoup_iv(nb3, H, m)
        nv3, v1 = add_iv(nb1, snb3), sub_iv(snb3, nb1)
        sv0 = shoup_iv(v0, H, m)
        sv1 = shoup_iv(v1, H, m)
        snv2 = shoup_iv(nv2, H, m)
        snv3 = shoup_iv(nv3, H, m)
        if not neg_in:
            y0, ny4 = add_iv(u0, sv0), sub_iv(sv0, u0)
            y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
            ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
            ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
        else:
            ny4, y0 = add_iv(u0, sv0), sub_iv(sv0, u0)
            ny5, y1 = add_iv(u1, sv1), sub_iv(sv1, u1)
            y2, ny6 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
            y3, ny7 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
        pk_all = max(
            pk_all,
            mx_iv(
                iv, r0, t4, t6, t5, t7, a0, nb0, a2, nb2, a1, nb1, a3, nb3,
                sa2, u0, nu2, snb2, nu3, u1, sa3, v0, nv2, snb3, nv3, v1,
                sv0, sv1, snv2, snv3, y0, y1, y2, y3, ny4, ny5, ny6, ny7,
            ),
        )
        outs.extend([y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7)])
    return pk_all, union_iv(*outs)


def step_r8x8_bot(qv: int, H: float, in_iv, mode: str):
    """Single-source exact interval step for W48 R8x8_bot (PP/BP/PB, S_R8_12BF)."""
    pk_up, iv_up = step_r8_12bf(qv, H, in_iv, mode == "BP")
    iv_up_sym = union_iv(iv_up, neg_iv(iv_up))
    pk_lo, iv_lo = step_r8_12bf(qv, H, iv_up_sym, mode == "PB")
    return max(pk_up, pk_lo), iv_lo


def step_inv12_v110_iv(qv: int, H: float, iv_o, tier: int = 0, is_neg: bool = False):
    """Single-source exact interval step for W56 4-tier inv12_v110:
    tier=0 (3bar_s16: bars r0,r1,r2, bias +16,0), tier=1 (1bar10: bar r0, bias +10,+10),
    tier=2 (1bar16: bar r0, bias +16,+16), tier=3 (0bar12: 0 bars, bias +12,+12).
    """
    iv = neg_iv(iv_o) if is_neg else iv_o
    sgn = -1.0 if is_neg else 1.0
    if tier == 0:
        bars, biases = (True, True, True), (0.0, 16.0, 0.0)
    elif tier == 1:
        bars, biases = (True, False, False), (0.0, 10.0, 10.0)
    elif tier == 2:
        bars, biases = (True, False, False), (0.0, 16.0, 16.0)
    else:
        assert tier == 3
        bars, biases = (False, False, False), (0.0, 12.0, 12.0)
    wp, lo_p, hi_p = 0.0, 1e9, -1e9
    r_rows = []
    for k3 in range(3):
        r0 = bar_pos(iv, qv) if bars[k3] else iv
        if biases[k3] != 0.0:
            b_q = sgn * biases[k3]
            r0 = (r0[0] + b_q, r0[1] + b_q)
        t2 = shoup_iv(iv, H, False)
        a0, nb0 = add_iv(r0, t2), sub_iv(t2, r0)
        t3 = shoup_iv(iv, H, False)
        a1, nb1 = add_iv(iv, t3), sub_iv(t3, iv)
        sa1 = shoup_iv(a1, H, False)
        c0, nc2 = add_iv(a0, sa1), sub_iv(sa1, a0)
        snb1 = shoup_iv(nb1, H, False)
        nc3, c1 = add_iv(nb0, snb1), sub_iv(snb1, nb0)
        wp = max(wp, mx_iv(iv, r0, t2, a0, nb0, t3, a1, nb1, sa1, c0, nc2, snb1, nc3, c1))
        r_rows.append((c0, c1, nc2, nc3))
    for c4 in range(4):
        r0, r1, r2 = r_rows[0][c4], r_rows[1][c4], r_rows[2][c4]
        is_add_col = (c4 >= 2) if is_neg else (c4 < 2)
        if is_add_col:
            s3 = add_iv(r1, r2)
            d3_in = sub_iv(r1, r2)
            d3 = shoup_iv(d3_in, H, False)
            a2 = mul2_iv(r0)
            y0 = add_iv(r0, s3)
            mt = sub_iv(s3, a2)
            wp = max(wp, mx_iv(d3_in, d3, a2))
        else:
            ns3 = add_iv(r1, r2)
            d3_in = sub_iv(r1, r2)
            d3 = shoup_iv(d3_in, H, False)
            s3 = neg_iv(ns3)
            a2 = mul2_iv(r0)
            y0 = sub_iv(s3, r0)
            mt = add_iv(s3, a2)
            wp = max(wp, mx_iv(d3_in, d3, a2))
        y1, y2 = add_iv(mt, d3), sub_iv(mt, d3)
        lo_p = min(lo_p, y0[0], y1[0], y2[0])
        hi_p = max(hi_p, y0[1], y1[1], y2[1], s3[1])
    return wp, lo_p, hi_p


def step_fwd12_bar_r0_iv(qv: int, H: float, iv_cmq=(-4.0, 4.0)):
    """Single-source exact interval step for W56 fwd12_1mul_bar4_bar_r0 (1 bar on c0_r, 0 output bars on 0,4,8)."""
    c0_raw, c2_r = add_iv(iv_cmq, iv_cmq), sub_iv(iv_cmq, iv_cmq)
    c0_r = bar_pos(c0_raw, qv)
    sw4 = shoup_iv(iv_cmq, H, False)
    c13_r = union_iv(add_iv(iv_cmq, sw4), sub_iv(sw4, iv_cmq))
    s0_r, d0 = add_iv(c0_r, c0_r), sub_iv(c0_r, c0_r)
    s0 = bar_pos(s0_r, qv)
    w0 = shoup_iv(d0, H, False)
    r0_2, s0_2 = mul2_iv(c0_r), mul2_iv(s0)
    y0_0, m0 = add_iv(r0_2, s0_2), sub_iv(r0_2, s0)
    pk_f12 = mx_iv(c0_raw, c0_r, c2_r, sw4, c13_r, s0_r, s0, d0, w0, r0_2, s0_2, y0_0, m0, add_iv(m0, w0), sub_iv(m0, w0))
    iv_u = union_iv(y0_0, add_iv(m0, w0), sub_iv(m0, w0))
    t_outs = []
    for ci in (c2_r, c13_r):
        si_r, di = add_iv(ci, ci), sub_iv(ci, ci)
        si = bar_pos(si_r, qv)
        wi = shoup_iv(di, H, False)
        r0i_2, si_2 = mul2_iv(ci), mul2_iv(si)
        y0i, mi = add_iv(r0i_2, si_2), sub_iv(r0i_2, si)
        ny0i = sub_iv(neg_iv(r0i_2), si_2)
        nmi = add_iv(neg_iv(r0i_2), si)
        pk_f12 = max(
            pk_f12,
            mx_iv(
                ci, si_r, si, di, wi, r0i_2, si_2, y0i, mi, ny0i, nmi,
                add_iv(mi, wi), sub_iv(wi, mi), add_iv(nmi, wi), sub_iv(wi, nmi),
            ),
        )
        t_outs.extend([
            y0i, neg_iv(ny0i), add_iv(mi, wi), neg_iv(sub_iv(wi, mi)),
            sub_iv(wi, nmi), neg_iv(add_iv(nmi, wi)),
        ])
    return pk_f12, iv_u, union_iv(*t_outs)


def step_idft6_fold_iv(qv: int, H: float, iv_ct, id6_nb: int, odd_unreduced: bool = False):
    """Single-source exact interval step for Both-D3 Fused idft6_tw8 + fold."""
    s_e, d_e = add_iv(iv_ct, iv_ct), sub_iv(iv_ct, iv_ct)
    sb_e = bar_pos(s_e, qv)
    x0b_e = iv_ct if id6_nb >= 1 else bar_neg(iv_ct, qv)
    ndw_e = shoup_iv(d_e, H, False)
    e0 = add_iv(x0b_e, sb_e)
    t0_e = sub_iv(sb_e, mul2_iv(x0b_e))
    e2, ne1 = add_iv(t0_e, ndw_e), sub_iv(ndw_e, t0_e)
    pk_i0 = mx_iv(s_e, d_e, sb_e, x0b_e, ndw_e, e0, t0_e, e2, ne1)
    s_o, d_o = add_iv(iv_ct, iv_ct), sub_iv(iv_ct, iv_ct)
    so_sum, so_t0 = add_iv(iv_ct, s_o), sub_iv(s_o, mul2_iv(iv_ct))
    if odd_unreduced:
        o0, t0_o, dw_o = so_sum, so_t0, d_o
    else:
        o0, t0_o, dw_o = shoup_iv(so_sum, H, False), shoup_iv(so_t0, H, False), shoup_iv(d_o, H, False)
    o1, no2 = add_iv(t0_o, dw_o), sub_iv(dw_o, t0_o)
    pk_i1 = mx_iv(s_o, d_o, so_sum, so_t0, o0, t0_o, dw_o, o1, no2)
    y0, y3 = add_iv(e0, o0), sub_iv(e0, o0)
    y1, y4 = sub_iv(o1, ne1), neg_iv(add_iv(ne1, o1))
    y5, y2 = add_iv(e2, no2), sub_iv(e2, no2)
    pk_id6 = max(pk_i0, pk_i1, mx_iv(y0, y3, y1, y4, y2, y5))
    # Union BOTH sigma=+1 (off === 0 mod 8) and sigma=-1 (W50 Seam B off === 3 mod 8) fold combinations
    iv_sub2 = union_iv(sub_iv(y2, mul2_iv(y3)), add_iv(y2, mul2_iv(y3)))
    iv_fold = union_iv(
        add_iv(y0, y3), sub_iv(y0, y3),
        add_iv(y1, y4), sub_iv(y1, y4),
        add_iv(y2, y5), sub_iv(y2, y5),
        iv_sub2,
    )
    return pk_id6, mx_iv(iv_fold), iv_fold


def _prove_fused_shoup_bf_z64(c_list: Tuple[int, ...], qs: List[int]) -> Dict:
    """Prove exact bit-identity over Z/2^64Z across all 10 CRT primes for 4-insn Fused Shoup-BF."""
    n_cases = 0
    for c, q in zip(c_list, qs):
        g = _find_g(c, q)
        mu = _exact_round_div(1 << 64, q)
        w8 = pow(g, (q - 1) // 8, q)
        w4 = pow(w8, 2, q)
        tws = [1, q - 1, (q - 1) // 2, (q + 1) // 2, w4, (-w4) % q, w8, (-w8) % q, (w4 * w8) % q, (-w4 * w8) % q]
        vals = [0, 1, -1, q, -q, 2 * q, -2 * q, 3 * q, -3 * q, 3 * q - 1, -3 * q + 1, 4 * q, -4 * q, 7 * q, -7 * q]
        for x in vals:
            nx = _s64(-x)
            qh_p = (x * mu) >> 64
            bp = _s64(x - qh_p * q)
            qh_n = (nx * (-mu)) >> 64
            bn = _s64(nx + qh_n * q)
            assert bp % q == x % q and bn % q == (-x) % q
            assert -1.1 * q <= bn <= 0.1 * q and -0.1 * q <= bp <= 1.1 * q
        for w in tws:
            for neg_sh in (False, True):
                wc, sh = _shoup_pair(w, q, neg_sh=neg_sh)
                for a in vals:
                    for x in vals:
                        qh = (x * sh) >> 64
                        r_ex = x * wc + qh * q if neg_sh else x * wc - qh * q
                        r_5 = _s64(_s64(x * wc) + qh * q) if neg_sh else _s64(_s64(x * wc) - qh * q)
                        assert r_5 == r_ex and r_5 % q == (x * w) % q
                        sum_ref = _s64(a + r_5)
                        diff_ref = _s64(a - r_5)
                        t_f = _s64(x * wc + a)
                        x_out = _s64(t_f + qh * q) if neg_sh else _s64(t_f - qh * q)
                        a_out = _s64(x_out - _s64(a << 1))
                        assert x_out == sum_ref == a + r_ex
                        assert a_out == -diff_ref == -(a - r_ex)
                        n_cases += 1
    return {
        "z64_exact_cases": n_cases,
        "bar_neg_exact_symmetry_ok": True,
        "all_10_primes_both_polarities_exact": True,
    }


def _corner_vec(q: int, n: int, b: int = 3, shift: int = 0) -> List[int]:
    pat = [0, b * q, -b * q, b * q - 1, -b * q + 1, q, -q, 2 * q, -2 * q, 3 * q, -3 * q, 1, -1, q - 1, -(q - 1), (b * q) // 2]
    return [pat[(i + shift + (i >> 3)) % len(pat)] for i in range(n)]


def verify_v108_fused_corners(emu, run: Callable, c_list: Tuple[int, ...], qs: List[int]) -> Dict:
    """Adversarial corner-vector audit across ALL W45 NTT kernels + Seams B/C/E (primes p0 & p9)."""
    alg = _prove_fused_shoup_bf_z64(c_list, qs)
    spec_a, tw_a, buf_a, out_a = 0x70000, 0x90000, 0x140000, 0x200000
    s3_a, tw8_a, s12_a, tw12_a = 0x7E000, 0x80000, 0x7E800, 0x7EA00
    tw_exp = [4, 2, 6, 1, 5, 3, 7]
    kernels_checked = 0
    for p_idx in (0, 9):
        c, q = c_list[p_idx], qs[p_idx]
        H = ((1 << 63) - 1) / q
        mu = _exact_round_div(1 << 64, q)
        g = _find_g(c, q)
        w8 = pow(g, (q - 1) // 8, q)
        w8i = pow(w8, -1, q)
        w4 = pow(w8, 2, q)
        w4i = pow(w8i, 2, q)
        w6 = pow(g, (q - 1) // 6, q)
        w6i = pow(w6, -1, q)
        w6ip = [pow(w6i, k, q) for k in range(6)]
        w3p = pow(g, (q - 1) // 3, q)
        w3i_p = pow(w3p, -1, q)
        w3ip = [pow(w3i_p, k, q) for k in range(3)]
        w4p = pow(g, (q - 1) // 4, q)
        w4i_p = pow(w4p, -1, q)
        w4ip = [pow(w4i_p, k, q) for k in range(4)]

        def _load_sp(sp):
            for i, sv in enumerate(sp):
                emu.write_s64(spec_a + 8 * i, sv)

        # 1. All 8 NEW12BF_untw variants (v108 untw/b4/b5/b4_neg/b5_neg + W56 b2/b3/b4s1)
        for sym, n_v, b_in, is_neg, tight_lanes, tight_lim in (
            ("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", 5, 1, False, (), H),
            ("_ntt60_v110_18x_r8_ct_untw_12bf_b2_u128_ls64_asm", 4, 3, False, (0, 4), 2.5),
            ("_ntt60_v110_18x_r8_ct_untw_12bf_b3_u128_ls64_asm", 4, 3, False, (0, 2, 4, 6), 2.5),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b4_u128_ls64_asm", 4, 3, False, (0, 2, 4, 6), 2.5),
            ("_ntt60_v110_18x_r8_ct_untw_12bf_b4s1_u128_ls64_asm", 4, 4, False, (0, 2, 4, 6), 4.5),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b5_u128_ls64_asm", 4, 3, False, (0, 2, 4, 6), 4.5),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b4_neg_u128_ls64_asm", 4, 3, True, (0, 2, 4, 6), 2.5),
            ("_ntt60_v108_18x_r8_ct_untw_12bf_b5_neg_u128_ls64_asm", 4, 3, True, (0, 2, 4, 6), 4.5),
        ):
            _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=is_neg))
            grp_e = n_v * 64
            u_in = _corner_vec(q, grp_e, b_in, 1) + _corner_vec(q, grp_e, b_in, 9)
            for l in range(8):
                u_in[l * (n_v * 8)] = b_in * q - 1
            for i, v in enumerate(u_in):
                emu.write_s64(buf_a + 8 * i, (-v) if is_neg else v)
            run(sym, [buf_a, n_v, grp_e, tw_a, spec_a, 2], sp_mod=48)
            for gi in (0, 1):
                for blk in range(n_v * 8):
                    g8 = [emu.read_s64(buf_a + 8 * (gi * grp_e + blk + (n_v * 8) * l)) for l in range(8)]
                    e8 = _py_r8_ct_ref([u_in[gi * grp_e + blk + (n_v * 8) * l] for l in range(8)], [1] * 7, w8, q)
                    for l, (gv, ev) in enumerate(zip(g8, e8)):
                        lim_l = tight_lim if l in tight_lanes else H
                        assert (S_R8_12BF[l] * gv) % q == ev and abs(gv) < lim_l * q
            kernels_checked += 1

        # 2. W56 NEW12BF_pw_mont_tr8_perm u256 (reads bp2b_perm order PERM=[5,1,3,7,2,6,4,0])
        _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
        q_inv_pos = pow(q, -1, 1 << 64)
        r_inv_q = pow(1 << 64, -1, q)
        pwA = _corner_vec(q, 192, 3, 2)
        pwB = _corner_vec(q, 192, 3, 11)
        _pw_perm = (5, 1, 3, 7, 2, 6, 4, 0)
        for rp in range(24):
            for ph in range(8):
                lk = _pw_perm[ph]
                emu.write_s64(buf_a + 8 * (8 * rp + ph), pwA[8 * rp + lk])
                emu.write_s64(buf_a + 16384 + 8 * (8 * rp + ph), pwB[8 * rp + lk])
        run("_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm", [out_a, buf_a, buf_a + 16384, 12, spec_a, q_inv_pos, 64], sp_mod=16)
        for t_pw in range(3):
            for r_loc in range(8):
                rp = 8 * t_pw + r_loc
                vr = [(pwA[8 * rp + k] * pwB[8 * rp + k] * r_inv_q) % q for k in range(8)]
                er = _py_r8_gs_ref(vr, [1] * 7, w8i, q)
                for k in range(8):
                    gv = emu.read_s64(out_a + t_pw * 512 + k * 64 + r_loc * 8)
                    assert (S_R8_12BF[k] * gv) % q == er[k] and abs(gv) < H * q
        kernels_checked += 1

        # 3. W56 fwd12_bar_r0 u128
        for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
            emu.write_s64(s12_a + 8 * i, sv)
        f12_in = [_corner_vec(q, 8, 4, k) for k in range(12)]
        for k in range(12):
            for l in range(8):
                emu.write_s64(buf_a + 64 * k + 8 * l, f12_in[k][l])
        run("_ntt60_v110_18x_fwd12_1mul_bar4_bar_r0_soa8_u128_ls64_asm", [buf_a, 1, s12_a], sp_mod=16)
        for l in range(8):
            xe = [f12_in[j][l] % q for j in range(6)]
            xo = [f12_in[6 + j][l] % q for j in range(6)]
            for k6 in range(6):
                r_ev = pow((q - w3p) % q, k6, q)
                gve = emu.read_s64(buf_a + 64 * (2 * k6) + 8 * l)
                assert (FWD12_SIGNS[2 * k6] * gve) % q == (2 * sum(xe[j] * pow(r_ev, j, q) for j in range(6))) % q and abs(gve) < H * q
                r_od = (w3i_p * w4i_p * r_ev) % q
                gvo = emu.read_s64(buf_a + 64 * (2 * k6 + 1) + 8 * l)
                assert (FWD12_SIGNS[2 * k6 + 1] * gvo) % q == (2 * sum(xo[j] * pow(r_od, j, q) for j in range(6))) % q and abs(gvo) < H * q
        kernels_checked += 1

        # 4. W56 inv12_r4fuse v110 (ALL 16 symbols explicitly listed: 3bar_s16 & 1bar10 on p0; nobar & 1bar16 on p9!)
        tw_b12 = pow(g, (q - 1) // 256 * 19, q)
        _pack_inv12_r4fuse_tw(emu, tw12_a, tw_b12, w4i_p, q)
        for i, sv in enumerate([q, mu, *_shoup_pair((-w4i_p) % q, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
            emu.write_s64(s12_a + 8 * i, sv)
        _sg_p = (1, 1, 1, 1, 1, 1, 1, 1)
        _sg_n = (-1, -1, -1, -1, -1, -1, -1, -1)
        _sg_ns8 = tuple(-s for s in S_R8_12BF)
        _i12_p0_syms = (
            ("_ntt60_v110_18x_inv12_r4fuse_crt10_aosoa8_640_u128_ls64_asm", 14, _sg_p),
            ("_ntt60_v110_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u128_ls64_asm", 14, _sg_n),
            ("_ntt60_v110_18x_inv12_r4fuse_s8_crt10_aosoa8_640_u128_ls64_asm", 14, S_R8_12BF),
            ("_ntt60_v110_18x_inv12_r4fuse_ns8_crt10_aosoa8_640_u128_ls64_asm", 14, _sg_ns8),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar10_crt10_aosoa8_640_u128_ls64_asm", 4, _sg_p),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar10_neg_crt10_aosoa8_640_u128_ls64_asm", 4, _sg_n),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar10_s8_crt10_aosoa8_640_u128_ls64_asm", 4, S_R8_12BF),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar10_ns8_crt10_aosoa8_640_u128_ls64_asm", 4, _sg_ns8),
        )
        _i12_p9_syms = (
            ("_ntt60_v110_18x_inv12_r4fuse_nobar_crt10_aosoa8_640_u128_ls64_asm", 4, _sg_p),
            ("_ntt60_v110_18x_inv12_r4fuse_nobar_neg_crt10_aosoa8_640_u128_ls64_asm", 4, _sg_n),
            ("_ntt60_v110_18x_inv12_r4fuse_nobar_s8_crt10_aosoa8_640_u128_ls64_asm", 4, S_R8_12BF),
            ("_ntt60_v110_18x_inv12_r4fuse_nobar_ns8_crt10_aosoa8_640_u128_ls64_asm", 4, _sg_ns8),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar16_crt10_aosoa8_640_u128_ls64_asm", 10, _sg_p),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar16_neg_crt10_aosoa8_640_u128_ls64_asm", 10, _sg_n),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar16_s8_crt10_aosoa8_640_u128_ls64_asm", 10, S_R8_12BF),
            ("_ntt60_v110_18x_inv12_r4fuse_1bar16_ns8_crt10_aosoa8_640_u128_ls64_asm", 10, _sg_ns8),
        )
        for sym_i12, _bin_i12, lane_sg in (_i12_p0_syms if p_idx == 0 else _i12_p9_syms):
            i12_in = [_corner_vec(q, 8, _bin_i12, k) for k in range(12)]
            for k in range(12):
                for l in range(8):
                    emu.write_s64(buf_a + 64 * k + 8 * l, lane_sg[l] * i12_in[k][l])
            run(sym_i12, [buf_a, 1, s12_a, out_a, tw12_a], sp_mod=32)
            for l in range(8):
                M12 = [[(i12_in[(4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
                A4 = [[sum(M12[k3][k4] * w4ip[(c4 * k4) & 3] for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
                for c3 in range(3):
                    for c4 in range(4):
                        uv = emu.read_u64(out_a + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * l)
                        ev = (2 * sum(A4[k3][c4] * w3ip[(c3 * k3) % 3] for k3 in range(3))) % q
                        assert 2.0 * q < uv < (2.0 * H - 2.0) * q and (((2 * uv) % q == ev) if c3 == 0 else ((-uv) % q == ev))
            kernels_checked += 1

        # 5. idft6 u64 (bar2, nobar_x0, AND Seam B bar2_off3, nobar_x0_off3): mode=0 n_vecs=9 + mode=12 edge
        d3_id6 = (w3i_p - w3p) % q
        for i, sv in enumerate([q, mu, *_shoup_pair((-d3_id6) % q, q, False)]):
            emu.write_s64(s3_a + 8 * i, sv)
        wl = [pow(g, (q - 1) // 1024 * (11 + 17 * l), q) for l in range(72)]
        for v_i in range(9):
            for l in range(8):
                w_v = wl[8 * v_i + l]
                wc_w, sh_w = _shoup_pair(w_v, q, False)
                wc_d, sh_d = _shoup_pair((w_v * d3_id6) % q, q, False)
                emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_w)
                emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_w)
                emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_d)
                emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_d)
        in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
        for sym, is_b2, is_off3 in (
            ("_ntt60_v110_idft6_nolsl_fold_bar2_u128_ls64_asm", True, False),
            ("_ntt60_v110_idft6_nolsl_fold_nobar_x0_u128_ls64_asm", False, False),
            ("_ntt60_v110_idft6_nolsl_fold_bar2_off3_u128_ls64_asm", True, True),
            ("_ntt60_v110_idft6_nolsl_fold_nobar_x0_off3_u128_ls64_asm", False, True),
        ):
            b_m0 = 8 if is_b2 else 3
            for _oe_cand in ((11, 19) if is_off3 else (16,)):
                t0_e = 24 if _oe_cand == 19 else 16
                off_e = _oe_cand
                rs_m0, off_m0 = 1536, off_e * 8
                n_tot_m0 = t0_e + 72
                c_m0 = [_corner_vec(q, n_tot_m0, b_m0, sl * 5 + 1) for sl in range(6)]
                for sl in range(6):
                    for l in range(n_tot_m0):
                        sg_l = S_R8_12BF[l & 7] if is_off3 else 1
                        emu.write_s64(buf_a + sl * rs_m0 + 8 * l, sg_l * c_m0[sl][l])
                run(sym, [buf_a + t0_e * 8, 9, rs_m0, s3_a, tw8_a, off_m0, 0], sp_mod=32)
                inv2_q = (q + 1) // 2
                sim_m0 = [list(r) for r in c_m0]
                for l in range(72):
                    ix = t0_e + l
                    Xn = [0] * 6
                    for sl, kn in enumerate(in_perm):
                        vs = sim_m0[sl][ix] % q
                        Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
                    ye = [(2 * sum(Xn[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                    yv = [(ye[j] * inv2_q) % q if j in (0, 3) else (-ye[j]) % q for j in range(6)]
                    for sl, jw, jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
                        sim_m0[sl][ix] = yv[jw]
                        sim_m0[sl][ix - off_e] = (sim_m0[sl][ix - off_e] + yv[jf]) % q
                for sl in (0, 2, 5):
                    for l in range(n_tot_m0):
                        gv = emu.read_s64(buf_a + sl * rs_m0 + 8 * l)
                        sg_l = S_R8_12BF[l & 7] if is_off3 else 1
                        is_folded = (t0_e - off_e) <= l < (t0_e + 72 - off_e)
                        lim_q = 1.25 if is_folded else (b_m0 + 0.01 if l < (t0_e - off_e) else (6.5 if is_b2 else H))
                        assert (sg_l * gv) % q == sim_m0[sl][l] % q and abs(gv) < lim_q * q
            c_id6 = [_corner_vec(q, 24, 3, sl * 3) for sl in range(6)]
            for sl in range(6):
                for l in range(24):
                    sg_l = S_R8_12BF[l & 7] if is_off3 else 1
                    emu.write_s64(buf_a + sl * 192 + 8 * l, sg_l * c_id6[sl][l])
            run(sym, [buf_a, 3, 192, s3_a, tw8_a, 0, 13 if is_off3 else 12], sp_mod=48)
            for l in range(24):
                Xn = [0] * 6
                for sl, kn in enumerate(in_perm):
                    vs = c_id6[sl][l] % q
                    Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
                ye = [(2 * sum(Xn[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                sg_l = S_R8_12BF[l & 7] if is_off3 else 1
                for sl, jn in enumerate(out_perm):
                    if jn == 3 or (is_off3 and jn == 0):
                        continue
                    gv = emu.read_s64(buf_a + sl * 192 + 8 * l)
                    assert abs(gv) < H * q and (((2 * sg_l * gv) % q == ye[jn]) if jn == 0 else ((-sg_l * gv) % q == ye[jn]))
            kernels_checked += 1

        # 6. ALL 16 R8_12BF v107 symbols (including nr8bf!)
        _load_sp([q, mu])
        r8_12bf_syms = [
            ("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", False, "r8bf", 0xF0F0),
            ("_ntt60_v108_18x_r8_12bf_nobar_nr8bf_ls64_asm", False, "nr8bf", 0x0F0F),
            ("_ntt60_v108_18x_r8_12bf_nobar_r8u_ls64_asm", False, "r8u", 0x5050),
            ("_ntt60_v108_18x_r8_12bf_nobar_r4in_ls64_asm", False, "r4in", 0xCCCC),
            ("_ntt60_v108_18x_r8_12bf_nobar_pos_ls64_asm", False, "pos", 0x0000),
            ("_ntt60_v108_18x_r8_12bf_nobar_neg1_ls64_asm", False, "neg1", 0xFFFF),
            ("_ntt60_v108_18x_r8_12bf_nobar_s1_r8u_ls64_asm", False, "s1_r8u", 0x2828),
            ("_ntt60_v108_18x_r8_12bf_nobar_s1_r8bf_ls64_asm", False, "s1_r8bf", 0x7878),
            ("_ntt60_v108_18x_r8_12bf_bar_r8bf_ls64_asm", True, "r8bf", 0xF0F0),
            ("_ntt60_v108_18x_r8_12bf_bar_nr8bf_ls64_asm", True, "nr8bf", 0x0F0F),
            ("_ntt60_v108_18x_r8_12bf_bar_r8u_ls64_asm", True, "r8u", 0x5050),
            ("_ntt60_v108_18x_r8_12bf_bar_r4in_ls64_asm", True, "r4in", 0xCCCC),
            ("_ntt60_v108_18x_r8_12bf_bar_pos_ls64_asm", True, "pos", 0x0000),
            ("_ntt60_v108_18x_r8_12bf_bar_neg1_ls64_asm", True, "neg1", 0xFFFF),
            ("_ntt60_v108_18x_r8_12bf_bar_s1_r8u_ls64_asm", True, "s1_r8u", 0x2828),
            ("_ntt60_v108_18x_r8_12bf_bar_s1_r8bf_ls64_asm", True, "s1_r8bf", 0x7878),
        ]
        for sym, is_bar, var, msk in r8_12bf_syms:
            b_in = 8 if is_bar else 3
            lim_q = 6.0 if is_bar else H
            ng = 1 if var in ("pos", "neg1") else (4 if var == "r4in" else (7 if var.startswith("s1_") else 8))
            nvs = (3,) if var in ("r8bf", "nr8bf") else (2,)
            for nv_c in nvs:
                st_b = nv_c * 64
                ge = nv_c * 64
                nl = nv_c * 8
                bts = [pow(g, (q - 1) // 64 * ((3 * gi + 5) % 63 + 1), q) for gi in range(ng)]
                vp = []
                for gi in range(ng):
                    isn = bool((msk >> (gi & 15)) & 1)
                    _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts[gi], w8, w4, q, isn)
                    cv = _corner_vec(q, ge, b_in, gi * 5 + nv_c)
                    vp.append(cv)
                    for j, v in enumerate(cv):
                        emu.write_s64(buf_a + 8 * (gi * ge + j), -v if isn else v)
                run(sym, [buf_a, nv_c, st_b, tw_a, spec_a, ng], sp_mod=(nv_c % 4) * 16)
                for gi in range(ng):
                    tr = [pow(bts[gi], e, q) for e in tw_exp]
                    for l in range(nl):
                        g8 = [emu.read_s64(buf_a + 8 * (gi * ge + l + nl * k)) for k in range(8)]
                        e8 = _py_r8_ct_ref([vp[gi][l + nl * k] for k in range(8)], tr, w8, q)
                        for k, (gv, ev) in enumerate(zip(g8, e8)):
                            assert (S_R8_12BF[k] * gv) % q == ev and abs(gv) < lim_q * q
            kernels_checked += 1

        # 7. ALL 6 R8x8_bot v106 u32 symbols (incl. worst-case signed b_in=20 check on p0 maximizing upper-R8 on ALL lanes 0..7!)
        def _w48_bp_max_x(w_val: int, max_mult: int = 12) -> int:
            wc = _center_mod(w_val, q)
            sh = _exact_round_div(wc << 64, q) if wc >= 0 else -_exact_round_div((-wc) << 64, q)
            base = ((q - 1) * pow(wc % q, -1, q)) % q
            best_sv, best_xv = -(1 << 63), 0
            for km in range(-max_mult, max_mult):
                for dl in (0, -1, -2, 1, 2):
                    xv = km * q + base + dl
                    if abs(xv) <= max_mult * q:
                        sv = xv * wc - ((xv * sh) >> 64) * q
                        if sv > best_sv:
                            best_sv, best_xv = sv, xv
            return best_xv

        for sym, var, pos_o, b_in, lim_q in (
            ("_ntt60_v108_18x_r8x8_bot_pp_u128_ls64_asm", "pp", False, 3, H),
            ("_ntt60_v108_18x_r8x8_bot_bp_u128_ls64_asm", "bp", False, 12, 8.5),
            ("_ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm", "pb", False, 12, 4.6),
            ("_ntt60_v108_18x_r8x8_bot_pp_pos_u128_ls64_asm", "pp_pos", True, 3, H),
            ("_ntt60_v108_18x_r8x8_bot_bp_pos_u128_ls64_asm", "bp_pos", True, 12, 8.5),
            ("_ntt60_v108_18x_r8x8_bot_pb_pos_u128_ls64_asm", "pb_pos", True, 12, 4.6),
        ):
            nt = 65 if c == c_list[0] else 9
            t_in = [_corner_vec(q, 64, b_in, 1 + (t & 3)) for t in range(nt)]
            t_in[0] = [b_in * q - 1 - (k & 7) if (k & 1) == 0 else -b_in * q + 1 + (k & 7) for k in range(64)]
            w_ups = [pow(g, (q - 1) // 64 * ((t * 5 + 1) % 63 + 1), q) for t in range(nt)]
            w_los = [[pow(g, (q - 1) // 64 * ((t * 7 + k * 3 + 2) % 63 + 1), q) for k in range(8)] for t in range(nt)]
            if c == c_list[0] and var in ("bp", "bp_pos"):
                wu1 = w_ups[1]
                u2_1 = (wu1 * wu1) % q
                u4_1 = (u2_1 * u2_1) % q
                rv_20 = [20 * q - 1, _w48_bp_max_x(wu1, 12), _w48_bp_max_x(u2_1, 12), 0, _w48_bp_max_x(u4_1, 12), 0, 0, 0]
                t_in[1] = [rv_20[r] for r in range(8) for _ in range(8)]
            for t in range(nt):
                isn = (t & 7) >= 4
                _pack_r8x8_tile_tw(emu, tw_a + t * 1024, w_ups[t], w_los[t], w8, w4, q, isn)
                for k in range(64):
                    emu.write_s64(buf_a + t * 512 + 8 * k, -t_in[t][k] if isn else t_in[t][k])
            run(sym, [buf_a, nt, spec_a, tw_a], sp_mod=(nt % 4) * 16)
            for t in ((0, 1, 3, 4, 7, 15, 31, 63, 64) if nt == 65 else (0, 1, 3, 4, 7, 8)):
                ref64 = _py_r8x8_ref(t_in[t], w_ups[t], w_los[t], w8, q)
                for k in range(64):
                    gv = emu.read_s64(buf_a + t * 512 + 8 * k)
                    sg = 1 if pos_o else S_R8_12BF[k & 7]
                    assert (sg * gv) % q == ref64[k] and abs(gv) < lim_q * q
            kernels_checked += 1

        # 8. W50 Corner Seam B: plain r8x8_bot_pb_u64 (S_R8_12BF) -> idft6_{bar2,nobar_x0}_u64
        sw_up = pow(g, (q - 1) // 64 * 5, q)
        sw_lo = [pow(g, (q - 1) // 64 * (k * 3 + 7), q) for k in range(8)]
        _pack_r8x8_tile_tw(emu, tw_a, sw_up, sw_lo, w8, w4, q, False)
        for id6_s in ("_ntt60_v110_idft6_nolsl_fold_bar2_u128_ls64_asm", "_ntt60_v110_idft6_nolsl_fold_nobar_x0_u128_ls64_asm"):
            raw_in = [_corner_vec(q, 64, 2, sl * 5) for sl in range(6)]
            for sl in range(6):
                for k in range(64):
                    emu.write_s64(buf_a + sl * 512 + 8 * k, raw_in[sl][k])
                run("_ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm", [buf_a + sl * 512, 1, spec_a, tw_a], sp_mod=16)
            run(id6_s, [buf_a, 3, 512, s3_a, tw8_a, 0, 12], sp_mod=32)
            p1 = [_py_r8x8_ref(raw_in[sl], sw_up, sw_lo, w8, q) for sl in range(6)]
            for l in range(24):
                Xn = [0] * 6
                for sl, kn in enumerate(in_perm):
                    vs = p1[sl][l]
                    Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
                ye = [(2 * sum(Xn[k] * w6ip[(j * k) % 6] for k in range(6))) % q for j in range(6)]
                sg_l = S_R8_12BF[l & 7]
                for sl, jn in enumerate(out_perm):
                    if jn == 3:
                        continue
                    gv = emu.read_s64(buf_a + sl * 512 + 8 * l)
                    assert abs(gv) < H * q and (((2 * sg_l * gv) % q == ye[jn]) if jn == 0 else ((-sg_l * gv) % q == ye[jn]))

        # 9. W56 Corner Seam C: r8x8_bot_{pb,bp}_perm_u128 -> pw_mont_12bf_tr8_perm_u256!
        _load_sp([q, mu])
        _pack_r8x8_tile_tw(emu, tw_a, sw_up, sw_lo, w8, w4, q, False, perm=True)
        s6A = _corner_vec(q, 64, 2, 3)
        s6B = _corner_vec(q, 64, 2, 19)
        for _s88, _spw in (
            ("_ntt60_v110_18x_r8x8_bot_pb_perm_u128_ls64_asm", "_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm"),
            ("_ntt60_v110_18x_r8x8_bot_bp_perm_u128_ls64_asm", "_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm"),
        ):
            _load_sp([q, mu])
            for k in range(64):
                emu.write_s64(buf_a + 8 * k, s6A[k])
                emu.write_s64(buf_a + 16384 + 8 * k, s6B[k])
            run(_s88, [buf_a, 1, spec_a, tw_a], sp_mod=16)
            run(_s88, [buf_a + 16384, 1, spec_a, tw_a], sp_mod=32)
            _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
            run(_spw, [out_a, buf_a, buf_a + 16384, 4, spec_a, q_inv_pos, 64], sp_mod=48)
            fA = _py_r8x8_ref(s6A, sw_up, sw_lo, w8, q)
            fB = _py_r8x8_ref(s6B, sw_up, sw_lo, w8, q)
            for r_loc in range(8):
                vr = [(fA[8 * r_loc + k] * fB[8 * r_loc + k] * r_inv_q) % q for k in range(8)]
                er = _py_r8_gs_ref(vr, [1] * 7, w8i, q)
                for k in range(8):
                    gv = emu.read_s64(out_a + k * 64 + r_loc * 8)
                    assert (S_R8_12BF[k] * gv) % q == er[k] and abs(gv) < H * q
            kernels_checked += 1

        # 10. Live W48/W50 Corner Seam E (s_bo2(k1) linear propagation):
        #     -A, -B -> NEW12BF_untw_u64 -> plain B4/B5 + r8_12bf_nobar_r8bf -> (-S_R8_12BF) -> pw_mont -> (-S)*(-S)=+1!
        _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=False))
        e_inA = [max(-(q >> 1), min(q >> 1, v)) for v in _corner_vec(q, 512, 1, 7)]
        e_inB = [max(-q, min(q, v)) for v in _corner_vec(q, 512, 1, 13)]
        w64 = pow(g, (q - 1) // 64, q)
        w64p = [pow(w64, k, q) for k in range(64)]
        for gi in range(8):
            _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, pow(w64, gi, q), w8, w4, q, gi >= 4)
        # 10a: Plain B4 on k0=0 of -A and plain B5 on k0=0 of -B preserve exact -S_R8_12BF
        for i, v in enumerate(e_inA):
            emu.write_s64(buf_a + 8 * i, -v)
            emu.write_s64(buf_a + 16384 + 8 * i, -e_inB[i])
        run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1], sp_mod=16)
        run("_ntt60_v108_18x_r8_ct_untw_12bf_b4_u128_ls64_asm", [buf_a, 1, 64, tw_a, spec_a, 1], sp_mod=32)
        run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [buf_a + 16384, 8, 512, tw_a, spec_a, 1], sp_mod=16)
        run("_ntt60_v108_18x_r8_ct_untw_12bf_b5_u128_ls64_asm", [buf_a + 16384, 1, 64, tw_a, spec_a, 1], sp_mod=48)
        # 10b: Full 8-group plain r8_12bf_nobar_r8bf on BOTH -A and -B -> exact -S_R8_12BF
        for i, v in enumerate(e_inA):
            emu.write_s64(out_a + 8 * i, -v)
            emu.write_s64(out_a + 16384 + 8 * i, -e_inB[i])
        run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [out_a, 8, 512, tw_a, spec_a, 1], sp_mod=16)
        run("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", [out_a, 1, 64, tw_a, spec_a, 8], sp_mod=48)
        run("_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm", [out_a + 16384, 8, 512, tw_a, spec_a, 1], sp_mod=32)
        run("_ntt60_v108_18x_r8_12bf_nobar_r8bf_ls64_asm", [out_a + 16384, 1, 64, tw_a, spec_a, 8], sp_mod=16)
        expA_k0, expB_k0 = [0] * 64, [0] * 64
        for l in range(8):
            xA = [e_inA[l + 8 * n] % q for n in range(64)]
            xB = [e_inB[l + 8 * n] % q for n in range(64)]
            for k0 in range(8):
                for k1 in range(8):
                    k_nat = k0 + 8 * k1
                    eA = sum(xA[n] * w64p[(n * k_nat) & 63] for n in range(64)) % q
                    eB = sum(xB[n] * w64p[(n * k_nat) & 63] for n in range(64)) % q
                    gA = emu.read_s64(out_a + 8 * (k0 * 64 + k1 * 8 + l))
                    gB = emu.read_s64(out_a + 16384 + 8 * (k0 * 64 + k1 * 8 + l))
                    assert (-S_R8_12BF[k1] * gA) % q == eA and abs(gA) < H * q
                    assert (-S_R8_12BF[k1] * gB) % q == eB and abs(gB) < H * q
                    if k0 == 0:
                        expA_k0[l * 8 + k1], expB_k0[l * 8 + k1] = eA, eB
                        gA0 = emu.read_s64(buf_a + 8 * (k1 * 8 + l))
                        gB0 = emu.read_s64(buf_a + 16384 + 8 * (k1 * 8 + l))
                        assert (-S_R8_12BF[k1] * gA0) % q == eA and abs(gA0) < H * q
                        assert (-S_R8_12BF[k1] * gB0) % q == eB and abs(gB0) < H * q
        # 10c: Transpose k0=0 slice in bp2b_perm order and feed live (-S_R8_12BF) pair into pw_mont_perm: (-S)*(-S)=+1!
        for l in range(8):
            for ph in range(8):
                k1 = _pw_perm[ph]
                emu.write_s64(buf_a + 8192 + 8 * (l * 8 + ph), emu.read_s64(out_a + 8 * (k1 * 8 + l)))
                emu.write_s64(buf_a + 24576 + 8 * (l * 8 + ph), emu.read_s64(out_a + 16384 + 8 * (k1 * 8 + l)))
        _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
        run("_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm", [out_a + 8192, buf_a + 8192, buf_a + 24576, 4, spec_a, q_inv_pos, 64], sp_mod=32)
        for l in range(8):
            vr = [(expA_k0[l * 8 + k] * expB_k0[l * 8 + k] * r_inv_q) % q for k in range(8)]
            er = _py_r8_gs_ref(vr, [1] * 7, w8i, q)
            for k in range(8):
                gv = emu.read_s64(out_a + 8192 + k * 64 + l * 8)
                assert (S_R8_12BF[k] * gv) % q == er[k] and abs(gv) < H * q
        # 10d: Verify conj_1v s_bo2(k1)*s_bo2((-k1)%2^30) == +1 ONLY on boundary k1 in {0, 2^29} (2^-29 fraction)
        _sbo2 = lambda idx: 1 if ((idx >> 29) & 1) == 0 else -1
        for idx in (0, 1 << 29):
            assert _sbo2(idx) * _sbo2((-idx) & ((1 << 30) - 1)) == 1
        for idx in (1, 7, (1 << 29) - 1, (1 << 29) + 1, (1 << 30) - 1):
            assert _sbo2(idx) * _sbo2((-idx) & ((1 << 30) - 1)) == -1

    return {
        "algebraic_z64_proof": alg,
        "corner_kernels_verified": kernels_checked,
        "corner_primes_tested": [c_list[0], c_list[9]],
        "corner_seam_b_ok": True,
        "corner_seam_c_ok": True,
        "corner_seam_e_zero_r8_ex_ok": True,
        "corner_seam_e_w48_sbo2_prop_ok": True,
        "corner_w48_r8x8_pw_12bf_seam_ok": True,
        "all_corners_pass": True,
    }


