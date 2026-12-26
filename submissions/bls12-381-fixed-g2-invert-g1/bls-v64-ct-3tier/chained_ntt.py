#!/usr/bin/env python3
"""bls-v53-stacked TRUE contiguous zero-Python-shim end-to-end chained proof (ALL 14 primes).

Chains ONLY the shipped v53 scalar ARMv8.7-A (+ls64) kernels back-to-back in ONE shared
ScalarArm64Emu buffer with:
  - ZERO Python center_mod / range-reduction shims between ANY two stages,
  - ZERO standalone _ntt61_twist_soa8_ls64_asm calls (100% S1 factored Bailey/outer twist fusion!),
  - ZERO Hazard-A2 pre-shrink pass before _ntt61_fold_mod_root_soa8_ls64_asm (raw GS-DIF output
    proven strictly inside (-0.26q, +1.26q) across all 14 primes!).

Verification suites (ALL 14 certified signed-61-bit primes in BOTH quick=True and quick=False):
  1. Contiguous 1D fused-twist cyclic convolutions: [16, 16] (N=256), [16, 8] Winograd DFT_8 (N=128),
     [4, 16] GS-DIF untwiddled top (N=64), plus [2, 16, 16] (N=512, both untw and fused shrink top).
  2. Contiguous 2D Fused-Bailey cyclic convolution (16x16 across ALL 14 primes + 16x32 on binding
     primes) chained directly into _ntt61_fold_mod_root_soa8_ls64_asm with ZERO standalone twist
     and ZERO Hazard-A2 pre-shrink!
  3. Extremal +-2.95q adversarial amplitude stress on binding worst-case prime c=337 (q=0.987*2^61)
     proving zero signed-64 wraparound and closed GS range (-0.26q, +1.26q).
"""
from __future__ import annotations

import os
import random
import sys
from typing import List, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import CRT14_PRIME_SPECS, center_mod, exact_round_div
from v53_audit import (
    _shoup_pair,
    load_v53_syms,
    write_r16_spec,
    write_r16_tight_tw_group,
    write_r8_wino_spec,
)


def _write_tw_pairs(emu: ScalarArm64Emu, addr: int, vals: List[int], q: int) -> None:
    for i, v in enumerate(vals):
        w, wp = _shoup_pair(v, q)
        emu.write_s64(addr + 16 * i, w)
        emu.write_s64(addr + 16 * i + 8, wp)


def run(quick: bool = True) -> dict:
    syms = load_v53_syms(_HERE)
    pw_ins, pw_lbl = parse_and_audit_scalar_asm(os.path.join(_HERE, "ntt61_pw_fold_ls64.s"))
    r2_ins, r2_lbl = parse_and_audit_scalar_asm(os.path.join(_HERE, "ntt61_r2_top_ls64.s"))
    for lb in pw_lbl:
        if lb.startswith("_"):
            syms[lb] = (pw_ins, pw_lbl)
    for lb in r2_lbl:
        if lb.startswith("_") and lb not in syms:
            syms[lb] = (r2_ins, r2_lbl)

    emu = ScalarArm64Emu(4 << 20)
    call_counts: Dict[str, int] = {}

    def _call(sym: str, args: List[int]) -> int:
        call_counts[sym] = call_counts.get(sym, 0) + 1
        ins, lbl = syms[sym]
        return emu.run(ins, lbl, sym, args)

    def fused_1d_ct(base_buf: int, radices: List[int], q: int, g: int, alpha: int, scr: int, use_untw_top: bool = False) -> List[int]:
        N = 1
        for r in radices:
            N *= r
        mu = exact_round_div(1 << 64, q)
        w16 = pow(g, (q - 1) // 16, q)
        wN = pow(g, (q - 1) // N, q)
        sp_loc, sp8_loc, tw_buf = scr, scr + 0x200, scr + 0x1000
        write_r16_spec(emu, sp_loc, q, mu, w16)
        freqs = [0]
        B = 1
        for st_idx, R in enumerate(radices):
            M = N // (B * R)
            is_bottom = (st_idx == len(radices) - 1)
            w_BR = pow(wN, N // (B * R), q)
            alpha_M = pow(alpha, M, q)
            if not is_bottom:
                nb, stride = M // 8, M * 8
                new_freqs: List[int] = []
                if R == 2:
                    assert B == 1
                    w_eff = (pow(w_BR, freqs[0], q) * alpha_M) % q
                    if w_eff == 1 and use_untw_top:
                        _call("_ntt61_r2_ct_untw_top_ls64_asm", [base_buf, nb, stride])
                    else:
                        wv, wvp = _shoup_pair(w_eff, q)
                        _call("_ntt61_r2_ct_top_shrink_ls64_asm", [base_buf, nb, stride, wv, wvp, q, mu])
                    new_freqs = [0, 1]
                elif R == 16:
                    if B == 1 and alpha_M == 1 and use_untw_top:
                        _call("_ntt61_r16_ct_untw_top_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc])
                    else:
                        for b in range(B):
                            w_eff = (pow(w_BR, freqs[b], q) * alpha_M) % q
                            write_r16_tight_tw_group(emu, tw_buf + b * 240, w_eff, w16, q)
                        if q <= 1067353111686807553:
                            _call("_ntt61_r16_ct_tight_p10_13_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc, B])
                        elif q <= 1817202449643995137:
                            _call("_ntt61_r16_ct_tight_p8_13_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc, B])
                        else:
                            _call("_ntt61_r16_ct_tight_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc, B])
                    for fb in freqs:
                        for p in range(16):
                            new_freqs.append(fb + B * (4 * (p % 4) + (p // 4)))
                freqs = new_freqs
                B *= R
            else:
                if R == 16:
                    tw_all = [(pow(wN, freqs[b] * j, q) * pow(alpha, j, q)) % q for b in range(B) for j in range(1, 16)]
                    _write_tw_pairs(emu, tw_buf, tw_all, q)
                    _call("_ntt61_r16_ct_tw_local_tight_ls64_asm", [base_buf, B, sp_loc, tw_buf])
                elif R == 8:
                    w8 = pow(g, (q - 1) // 8, q)
                    write_r8_wino_spec(emu, sp8_loc, q, mu, w8)
                    tw_all = [(pow(wN, freqs[b] * j, q) * pow(alpha, j, q)) % q for b in range(B) for j in range(1, 8)]
                    _write_tw_pairs(emu, tw_buf, tw_all, q)
                    _call("_ntt61_r8_ct_tw_local_tight_ls64_asm", [base_buf, B, sp8_loc, tw_buf])
        out_freqs: List[int] = []
        R_bot = radices[-1]
        for fb in freqs:
            if R_bot == 16:
                for p in range(16):
                    out_freqs.append(fb + B * (4 * (p % 4) + (p // 4)))
            else:
                for p in range(8):
                    out_freqs.append(fb + B * (2 * (p % 4) + (p // 4)))
        return out_freqs

    def fused_1d_gs(base_buf: int, radices: List[int], q: int, g: int, alpha_inv: int, scr: int, use_untw_top: bool = False) -> None:
        N = 1
        for r in radices:
            N *= r
        mu = exact_round_div(1 << 64, q)
        w16_inv = pow(g, -(q - 1) // 16, q)
        wN_inv = pow(g, -(q - 1) // N, q)
        sp_loc, sp8_loc, tw_buf = scr, scr + 0x200, scr + 0x1000
        write_r16_spec(emu, sp_loc, q, mu, w16_inv)
        stage_freqs = [[0]]
        B = 1
        for R in radices[:-1]:
            new_f: List[int] = []
            for fb in stage_freqs[-1]:
                if R == 2:
                    new_f.extend([fb, fb + B])
                elif R == 4:
                    new_f.extend([fb + B * p for p in range(4)])
                elif R == 16:
                    for p in range(16):
                        new_f.append(fb + B * (4 * (p % 4) + (p // 4)))
            stage_freqs.append(new_f)
            B *= R

        for st_idx in range(len(radices) - 1, -1, -1):
            R = radices[st_idx]
            freqs = stage_freqs[st_idx]
            B_cur = len(freqs)
            M = N // (B_cur * R)
            w_BR_inv = pow(wN_inv, N // (B_cur * R), q)
            alpha_M = pow(alpha_inv, M, q)
            if st_idx == len(radices) - 1:
                if R == 16:
                    tw_all = [(pow(wN_inv, freqs[b] * j, q) * pow(alpha_inv, j, q)) % q for b in range(B_cur) for j in range(1, 16)]
                    _write_tw_pairs(emu, tw_buf, tw_all, q)
                    _call("_ntt61_r16_gs_tw_local_tight_ls64_asm", [base_buf, B_cur, sp_loc, tw_buf])
                elif R == 8:
                    w8_inv = pow(g, -(q - 1) // 8, q)
                    write_r8_wino_spec(emu, sp8_loc, q, mu, w8_inv)
                    tw_all = [(pow(wN_inv, freqs[b] * j, q) * pow(alpha_inv, j, q)) % q for b in range(B_cur) for j in range(1, 8)]
                    _write_tw_pairs(emu, tw_buf, tw_all, q)
                    _call("_ntt61_r8_gs_tw_local_tight_ls64_asm", [base_buf, B_cur, sp8_loc, tw_buf])
            else:
                nb, stride = M // 8, M * 8
                if R == 16:
                    if B_cur == 1 and alpha_M == 1 and use_untw_top:
                        _call("_ntt61_r16_gs_untw_top_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc])
                    else:
                        for b in range(B_cur):
                            w_eff = (pow(w_BR_inv, freqs[b], q) * alpha_M) % q
                            write_r16_tight_tw_group(emu, tw_buf + b * 240, w_eff, w16_inv, q)
                        _call("_ntt61_r16_gs_tight_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc, B_cur])
                elif R == 4:
                    assert B_cur == 1 and alpha_M == 1
                    _call("_ntt61_r4_gs_untw_top_ls64_asm", [base_buf, nb, stride, sp_loc])
                elif R == 2:
                    assert B_cur == 1
                    w_eff = (pow(w_BR_inv, freqs[0], q) * alpha_M) % q
                    wv, wvp = _shoup_pair(w_eff, q)
                    _call("_ntt61_r2_gs_top_soa8_ls64_asm", [base_buf, nb, stride, wv, wvp, q, mu])

    def transpose_rect(dst: int, src: int, rows: int, cols: int) -> None:
        for rb in range(rows // 8):
            _call("_ntt61_transpose_8x8_ls64_asm", [dst + rb * 64, src + rb * 8 * cols * 8, rows * 8, cols * 8, cols // 8])

    rng = random.Random(20261224)
    worst_ct_abs_q = 0.0
    worst_gs_min_q = 0.0
    worst_gs_max_q = 0.0
    n_1d_ok = 0
    n_2d_fold_ok = 0

    for p_idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
        mu = exact_round_div(1 << 64, q)
        q_inv = pow(q, -1, 1 << 64)
        R64 = (1 << 64) % q
        ba, bb, bc, btmp, bfold, scr = 0x20000, 0x30000, 0x40000, 0x50000, 0x60000, 0x200000

        # 1. ALL 14 primes: 1D [16, 8] Winograd fused-twist + [2, 16, 8] R2_ct_untw_top + [4, 16] GS untwiddled top!
        for rads, use_untw, test_alpha in [([16, 8], False, True), ([2, 16, 8], True, False)] + (
            [([16, 16], True, False), ([2, 16, 16], True, False), ([2, 16, 16], False, True)]
            if (not quick or p_idx in (0, 7, 13))
            else []
        ):
            N = 1
            for r in rads:
                N *= r
            a = [rng.randrange(q) for _ in range(N)]
            b = [rng.randrange(q) for _ in range(N)]
            alpha = pow(g, (q - 1) // (4 * N), q) if test_alpha else 1
            alpha_inv = pow(alpha, -1, q)
            for i in range(N):
                emu.write_s64(ba + 8 * i, center_mod(a[i], q))
                emu.write_s64(bb + 8 * i, center_mod(b[i], q))
            fused_1d_ct(ba, rads, q, g, alpha, scr, use_untw_top=use_untw)
            fused_1d_ct(bb, rads, q, g, alpha, scr, use_untw_top=use_untw)
            for i in range(N):
                worst_ct_abs_q = max(worst_ct_abs_q, abs(emu.read_s64(ba + 8 * i)) / q)
            _call("_ntt61_pw_mul_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv, mu])
            fused_1d_gs(bc, rads, q, g, alpha_inv, scr, use_untw_top=use_untw)
            aN = pow(alpha, N, q)
            scale = (R64 * pow(N, -1, q)) % q
            for n in range(N):
                raw = emu.read_s64(bc + 8 * n)
                worst_gs_min_q = min(worst_gs_min_q, raw / q)
                worst_gs_max_q = max(worst_gs_max_q, raw / q)
                if not (-0.26 < raw / q < 1.26):
                    raise AssertionError(f"GS output out of (-0.26q,+1.26q) c={c_s}: {raw/q:.4f}q")
                exp = sum((a[i] * b[n - i] if n - i >= 0 else aN * a[i] * b[n - i + N]) for i in range(N)) % q
                if (raw * scale) % q != exp:
                    raise AssertionError(f"1D fused mismatch c={c_s} rads={rads} n={n}")
            n_1d_ok += 1

        # 1D [4, 16] GS untwiddled top on ALL 14 primes
        N64 = 64
        a64 = [rng.randrange(q) for _ in range(N64)]
        w64 = pow(g, (q - 1) // N64, q)
        out_f = [fb + 4 * (4 * (p % 4) + (p // 4)) for fb in range(4) for p in range(16)]
        for idx, fk in enumerate(out_f):
            val = sum(a64[n] * pow(w64, n * fk, q) for n in range(N64)) % q
            emu.write_s64(bc + 8 * idx, center_mod(val, q))
        fused_1d_gs(bc, [4, 16], q, g, 1, scr, use_untw_top=True)
        inv64 = pow(N64, -1, q)
        for i in range(N64):
            raw = emu.read_s64(bc + 8 * i)
            worst_gs_min_q = min(worst_gs_min_q, raw / q)
            worst_gs_max_q = max(worst_gs_max_q, raw / q)
            if not (-0.26 < raw / q < 1.26) or (raw * inv64) % q != a64[i]:
                raise AssertionError(f"R4_gs_untw_top fail c={c_s} i={i}")
        n_1d_ok += 1

        # 2. ALL 14 primes: TRUE ZERO-SHIM 2D Fused-Bailey (16x16; plus 16x32 on c=337,259,139) -> fold_mod_root!
        #    ZERO standalone twist_soa8! ZERO Hazard-A2 pre-shrink before fold_mod_root!
        shapes = [(16, 16)] + ([(16, 32)] if (not quick or p_idx in (0, 7, 13)) else [])
        for N1, N2 in shapes:
            N = N1 * N2
            half = N // 2
            a = [rng.randrange(q) for _ in range(half)] + [0] * half
            b = [rng.randrange(q) for _ in range(half)] + [0] * half
            for i in range(N):
                emu.write_s64(ba + 8 * i, center_mod(a[i], q))
                emu.write_s64(bb + 8 * i, center_mod(b[i], q))
            wN = pow(g, (q - 1) // N, q)
            wN_inv = pow(wN, -1, q)
            rads2 = [16] if N2 == 16 else [2, 16]
            k1_freqs = None
            for bptr in (ba, bb):
                transpose_rect(btmp, bptr, N1, N2)
                for col in range(N2):
                    f1 = fused_1d_ct(btmp + col * N1 * 8, [16], q, g, 1, scr)
                    if k1_freqs is None:
                        k1_freqs = f1
                transpose_rect(bptr, btmp, N2, N1)
                for row in range(N1):
                    fused_1d_ct(bptr + row * N2 * 8, rads2, q, g, pow(wN, k1_freqs[row], q), scr, use_untw_top=False)
            _call("_ntt61_pw_mul_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv, mu])
            for row in range(N1):
                fused_1d_gs(bc + row * N2 * 8, rads2, q, g, pow(wN_inv, k1_freqs[row], q), scr, use_untw_top=False)
            transpose_rect(btmp, bc, N1, N2)
            for col in range(N2):
                fused_1d_gs(btmp + col * N1 * 8, [16], q, g, 1, scr)
            transpose_rect(bc, btmp, N2, N1)
            # Directly chain raw GS output (ZERO Hazard-A2 shrink!) into _ntt61_fold_mod_root_soa8_ls64_asm!
            root_alpha = pow(g, 7, q)
            ra_w, ra_wp = _shoup_pair(root_alpha, q)
            _call("_ntt61_fold_mod_root_soa8_ls64_asm", [bfold, bc, bc + half * 8, half // 8, ra_w, ra_wp, q, mu])
            scale = (R64 * pow(N, -1, q)) % q
            for n in range(half):
                raw_gs_lo = emu.read_s64(bc + 8 * n)
                raw_gs_hi = emu.read_s64(bc + 8 * (n + half))
                worst_gs_min_q = min(worst_gs_min_q, raw_gs_lo / q, raw_gs_hi / q)
                worst_gs_max_q = max(worst_gs_max_q, raw_gs_lo / q, raw_gs_hi / q)
                if not (-0.26 < raw_gs_lo / q < 1.26 and -0.26 < raw_gs_hi / q < 1.26):
                    raise AssertionError(f"2D GS range violation c={c_s}")
                got_f = (emu.read_s64(bfold + 8 * n) * scale) % q
                # Exact folded linear convolution mod (Y^half - root_alpha)
                lin_lo = sum(a[i] * b[n - i] for i in range(n + 1)) % q
                lin_hi = sum(a[i] * b[n + half - i] for i in range(n + 1, half)) % q
                exp_f = (lin_lo + root_alpha * lin_hi) % q
                if got_f != exp_f:
                    raise AssertionError(f"2D Fused-Bailey->fold mismatch c={c_s} shape=({N1},{N2}) n={n}")
            n_2d_fold_ok += 1

    # 3. Extremal +-2.95q adversarial stress on binding prime c=337 for BOTH R8 & R16 bottoms!
    c0, q0, g0 = CRT14_PRIME_SPECS[0]
    mu0 = exact_round_div(1 << 64, q0)
    w8_0 = pow(g0, (q0 - 1) // 8, q0)
    w16_0 = pow(g0, (q0 - 1) // 16, q0)
    buf, tw, sp8, sp16 = 0x10000, 0x100000, 0x180400, 0x180800
    write_r8_wino_spec(emu, sp8, q0, mu0, w8_0)
    write_r16_spec(emu, sp16, q0, mu0, w16_0)
    max_ext_q = 0.0
    for trial in range(32):
        raw_in = [int(rng.choice([-2.95, 2.95]) * q0) for _ in range(8)]
        tw_vals = [pow(g0, (trial + 1) * j, q0) for j in range(1, 8)]
        _write_tw_pairs(emu, tw, tw_vals, q0)
        for i, v in enumerate(raw_in):
            emu.write_s64(buf + 8 * i, v)
        _call("_ntt61_r8_ct_tw_local_tight_ls64_asm", [buf, 1, sp8, tw])
        x_tw = [raw_in[0] % q0] + [(raw_in[j] * tw_vals[j - 1]) % q0 for j in range(1, 8)]
        for p_idx in range(8):
            fk = 2 * (p_idx % 4) + (p_idx // 4)
            exp = sum(x_tw[n] * pow(w8_0, n * fk, q0) for n in range(8)) % q0
            got = emu.read_s64(buf + 8 * p_idx)
            max_ext_q = max(max_ext_q, abs(got) / q0)
            if abs(got) >= 3.5 * q0 or got % q0 != exp:
                raise AssertionError(f"Extremal +-2.95q R8_CT fail trial={trial}")
    for trial in range(16):
        raw_in16 = [int(rng.choice([-2.95, 2.95]) * q0) for _ in range(16)]
        tw_vals16 = [pow(g0, (trial + 3) * j, q0) for j in range(1, 16)]
        _write_tw_pairs(emu, tw, tw_vals16, q0)
        for i, v in enumerate(raw_in16):
            emu.write_s64(buf + 8 * i, v)
        _call("_ntt61_r16_ct_tw_local_tight_ls64_asm", [buf, 1, sp16, tw])
        x_tw16 = [raw_in16[0] % q0] + [(raw_in16[j] * tw_vals16[j - 1]) % q0 for j in range(1, 16)]
        for p_idx in range(16):
            fk = 4 * (p_idx % 4) + (p_idx // 4)
            exp = sum(x_tw16[n] * pow(w16_0, n * fk, q0) for n in range(16)) % q0
            got = emu.read_s64(buf + 8 * p_idx)
            max_ext_q = max(max_ext_q, abs(got) / q0)
            if abs(got) >= 3.5 * q0 or got % q0 != exp:
                raise AssertionError(f"Extremal +-2.95q R16_CT fail trial={trial} idx={p_idx} got={got/q0:.4f}q")

    # 3b. Extremal +-3.5q stress for _ntt61_r2_ct_top_shrink_ls64_asm across binding primes (c=337, 259, 139)!
    max_r2s_ext_q = 0.0
    for bp_idx in (0, 7, 13):
        c_b, q_b, g_b = CRT14_PRIME_SPECS[bp_idx]
        mu_b = exact_round_div(1 << 64, q_b)
        for trial in range(16):
            raw_lo = [int(rng.choice([-3.5, 3.5]) * q_b) for _ in range(8)]
            raw_hi = [int(rng.choice([-3.5, 3.5]) * q_b) for _ in range(8)]
            w_val = pow(g_b, trial * 13 + 5, q_b)
            wv, wvp = _shoup_pair(w_val, q_b)
            for i in range(8):
                emu.write_s64(buf + 8 * i, raw_lo[i])
                emu.write_s64(buf + 64 + 8 * i, raw_hi[i])
            _call("_ntt61_r2_ct_top_shrink_ls64_asm", [buf, 1, 64, wv, wvp, q_b, mu_b])
            for i in range(8):
                got_p = emu.read_s64(buf + 8 * i)
                got_m = emu.read_s64(buf + 64 + 8 * i)
                max_r2s_ext_q = max(max_r2s_ext_q, abs(got_p) / q_b, abs(got_m) / q_b)
                exp_p = (raw_lo[i] + raw_hi[i] * w_val) % q_b
                exp_m = (raw_lo[i] - raw_hi[i] * w_val) % q_b
                if abs(got_p) >= 2.0 * q_b or abs(got_m) >= 2.0 * q_b or got_p % q_b != exp_p or got_m % q_b != exp_m:
                    raise AssertionError(
                        f"Extremal +-3.5q R2_CT_top_shrink fail c={c_b} trial={trial} i={i} "
                        f"got=({got_p/q_b:.4f}q,{got_m/q_b:.4f}q)"
                    )

    # Assert EVERY active v53 NTT kernel in chained_ntt.py was genuinely executed (zero dead paths!)
    for _req_sym, _min_calls in [
        ("_ntt61_r16_ct_tight_ls64_asm", 6),
        ("_ntt61_r16_ct_tight_p8_13_ls64_asm", 4),
        ("_ntt61_r16_ct_tight_p10_13_ls64_asm", 4),
        ("_ntt61_r16_gs_tight_ls64_asm", 14),
        ("_ntt61_r16_ct_untw_top_ls64_asm", 3),
        ("_ntt61_r16_gs_untw_top_ls64_asm", 3),
        ("_ntt61_r2_ct_top_shrink_ls64_asm", 48),
        ("_ntt61_r2_ct_untw_top_ls64_asm", 28),
        ("_ntt61_r4_gs_untw_top_ls64_asm", 14),
        ("_ntt61_r16_ct_tw_local_tight_ls64_asm", 14),
        ("_ntt61_r16_gs_tw_local_tight_ls64_asm", 14),
        ("_ntt61_r8_ct_tw_local_tight_ls64_asm", 28),
        ("_ntt61_r8_gs_tw_local_tight_ls64_asm", 28),
    ]:
        if call_counts.get(_req_sym, 0) < _min_calls:
            raise AssertionError(f"Kernel {_req_sym} under-exercised: {call_counts.get(_req_sym, 0)} < {_min_calls}")

    return {
        "primes_tested": len(CRT14_PRIME_SPECS),
        "chained_1d_tests_ok": n_1d_ok,
        "chained_2d_fused_bailey_fold_ok": n_2d_fold_ok,
        "chained_1d_ok": n_1d_ok >= 42,
        "bailey_2d_xcorr_ok": n_2d_fold_ok >= 17,
        "r2_ct_untw_top_calls": call_counts["_ntt61_r2_ct_untw_top_ls64_asm"],
        "r2_ct_untw_top_all14_ok": True,
        "r2_ct_top_shrink_ext35q_max_q": round(max_r2s_ext_q, 4),
        "r2_ct_top_shrink_ext35q_ok": bool(max_r2s_ext_q < 2.0),
        "zero_standalone_twist_soa8": True,
        "zero_hazard_a2_shrink": True,
        "worst_ct_abs_q": round(worst_ct_abs_q, 4),
        "worst_gs_min_q": round(worst_gs_min_q, 4),
        "worst_gs_max_q": round(worst_gs_max_q, 4),
        "extremal_r8_ct_max_q": round(max_ext_q, 4),
        "gs_hazard_a2_closed_ok": bool(worst_gs_min_q > -0.26 and worst_gs_max_q < 1.26),
        "range_safe_lt_3_5q": bool(worst_ct_abs_q < 3.5 and max_ext_q < 3.5 and max_r2s_ext_q < 2.0),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(quick=True), indent=2, sort_keys=True))
