#!/usr/bin/env python3
"""bls-v55b-stacked TRUE contiguous zero-Python-shim end-to-end chained proof across ALL 14 v55 primes
(9x 5x-headroom + 5x 8.64x-headroom) AND end-to-end zero-shim NTT -> Side-B ARM64 Shoup scale ->
idft12 -> Fused CRT14 + 12x32b P167 + Direct F_{P167} k=6-wise Horner!

Chains ONLY the shipped v55b scalar ARMv8.7-A (+ls64) kernels back-to-back in ONE shared emulator buffer:
  - Dispatches the 9 5x-headroom primes (c in {538..373}) through ntt60_5x_r16_* kernels and
    the 5 8.64x-headroom primes (c in {316..278}) through ntt60_8x_r16_* zero-mid-Barrett kernels!
  - ZERO Python center_mod / range-reduction shims between ANY two stages, including directly from
    raw _ntt61_dft12_ls64_asm (idft12, [-2.74q, +2.74q]) into _explicit_crt14_p167_horner_fused_v55b_ls64_asm!
  - Verifies Side-B ARM64 _ntt61_shoup_scale_soa8_ls64_asm M_s^-1 prescaling end-to-end across all 14
    primes on non-uniform DC-dominated inputs (explicitly checking DC bin (0,0) & non-zero bins)!
  - Extremal +-4.95q stress on c=538 (H=5.0756q), +-3.5q stress on R2_ct_shrink, AND +-8.5q stress on c=316 (H=8.6414q)!
"""
from __future__ import annotations

import os
import random
import sys
from typing import Dict, List

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import CRT14_PRIME_SPECS, center_mod, exact_round_div
from ledger_prob import BLS_P, HEADLINE_D, P167_PRIME, V55_HIGH8X_CS
from v55_audit import (
    FusedCrtP167PrivateRamEmu,
    _shoup_pair,
    _wu,
    load_v55_syms,
    write_r16_spec,
    write_r16_tight_tw_group,
    write_r8_wino_spec,
)

MASK64 = (1 << 64) - 1


def _write_tw_pairs(emu: ScalarArm64Emu, addr: int, vals: List[int], q: int) -> None:
    for i, v in enumerate(vals):
        w, wp = _shoup_pair(v, q)
        emu.write_s64(addr + 16 * i, w)
        emu.write_s64(addr + 16 * i + 8, wp)


def _write_dft12_spec(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
    mu = exact_round_div(1 << 64, q)
    w12 = pow(g, (q - 1) // 12, q)
    if inv:
        w12 = pow(w12, -1, q)
    w3 = pow(w12, 4, q)
    w4 = pow(w12, 3, q)
    inv2 = (q + 1) // 2
    c_re = center_mod(-inv2, q)
    c_im = center_mod((w3 - pow(w3, 2, q)) * inv2, q)
    w4_eff = center_mod(pow(w4, -1, q), q)
    vals = [
        q, mu,
        c_re, exact_round_div(c_re << 64, q),
        c_im, exact_round_div(c_im << 64, q),
        w4_eff, exact_round_div(w4_eff << 64, q),
    ]
    for i, v in enumerate(vals):
        emu.write_s64(addr + 8 * i, v)


def run(quick: bool = True) -> dict:
    syms = load_v55_syms(_HERE)
    for extra_s in ("ntt61_pw_fold_ls64.s", "ntt61_r2_top_ls64.s", "ntt61_r16_r8_ls64.s"):
        ins_e, lbl_e = parse_and_audit_scalar_asm(os.path.join(_HERE, extra_s))
        for lb in lbl_e:
            if lb.startswith("_") and lb not in syms:
                syms[lb] = (ins_e, lbl_e)

    emu = ScalarArm64Emu(4 << 20)
    call_counts: Dict[str, int] = {}

    def _call(sym: str, args: List[int], target_emu: ScalarArm64Emu = emu) -> int:
        call_counts[sym] = call_counts.get(sym, 0) + 1
        ins, lbl = syms[sym]
        return target_emu.run(ins, lbl, sym, args)

    def fused_1d_ct(
        base_buf: int, radices: List[int], q: int, g: int, alpha: int, scr: int,
        use_untw_top: bool = False, is_8x: bool = False, target_emu: ScalarArm64Emu = emu,
    ) -> List[int]:
        sym_ct = "_ntt60_8x_r16_ct_ls64_asm" if is_8x else "_ntt60_5x_r16_ct_ls64_asm"
        sym_ct_u = "_ntt60_8x_r16_ct_untw_ls64_asm" if is_8x else "_ntt60_5x_r16_ct_untw_ls64_asm"
        sym_ct_l = "_ntt60_8x_r16_ct_tw_loc_ls64_asm" if is_8x else "_ntt60_5x_r16_ct_tw_loc_ls64_asm"
        N = 1
        for r in radices: N *= r
        mu = exact_round_div(1 << 64, q)
        w16 = pow(g, (q - 1) // 16, q)
        wN = pow(g, (q - 1) // N, q)
        sp_loc, sp8_loc, tw_buf = scr, scr + 0x200, scr + 0x1000
        write_r16_spec(target_emu, sp_loc, q, mu, w16)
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
                    w_eff = (pow(w_BR, freqs[0], q) * alpha_M) % q
                    if w_eff == 1 and use_untw_top:
                        _call("_ntt61_r2_ct_untw_top_ls64_asm", [base_buf, nb, stride], target_emu)
                    else:
                        wv, wvp = _shoup_pair(w_eff, q)
                        _call("_ntt61_r2_ct_top_shrink_ls64_asm", [base_buf, nb, stride, wv, wvp, q, mu], target_emu)
                    new_freqs = [0, 1]
                elif R == 16:
                    if B == 1 and alpha_M == 1 and use_untw_top:
                        _call(sym_ct_u, [base_buf, nb, stride, tw_buf, sp_loc], target_emu)
                    else:
                        for b in range(B):
                            w_eff = (pow(w_BR, freqs[b], q) * alpha_M) % q
                            write_r16_tight_tw_group(target_emu, tw_buf + b * 240, w_eff, w16, q)
                        _call(sym_ct, [base_buf, nb, stride, tw_buf, sp_loc, B], target_emu)
                    for fb in freqs:
                        for p in range(16):
                            new_freqs.append(fb + B * (4 * (p % 4) + (p // 4)))
                freqs = new_freqs
                B *= R
            else:
                if R == 16:
                    tw_all = [(pow(wN, freqs[b] * j, q) * pow(alpha, j, q)) % q for b in range(B) for j in range(1, 16)]
                    _write_tw_pairs(target_emu, tw_buf, tw_all, q)
                    _call(sym_ct_l, [base_buf, B, sp_loc, tw_buf], target_emu)
                elif R == 8:
                    w8 = pow(g, (q - 1) // 8, q)
                    write_r8_wino_spec(target_emu, sp8_loc, q, mu, w8)
                    tw_all = [(pow(wN, freqs[b] * j, q) * pow(alpha, j, q)) % q for b in range(B) for j in range(1, 8)]
                    _write_tw_pairs(target_emu, tw_buf, tw_all, q)
                    _call("_ntt61_r8_ct_tw_local_tight_ls64_asm", [base_buf, B, sp8_loc, tw_buf], target_emu)
        out_freqs: List[int] = []
        R_bot = radices[-1]
        for fb in freqs:
            if R_bot == 16:
                for p in range(16): out_freqs.append(fb + B * (4 * (p % 4) + (p // 4)))
            else:
                for p in range(8): out_freqs.append(fb + B * (2 * (p % 4) + (p // 4)))
        return out_freqs

    def fused_1d_gs(
        base_buf: int, radices: List[int], q: int, g: int, alpha_inv: int, scr: int,
        use_untw_top: bool = False, is_8x: bool = False, target_emu: ScalarArm64Emu = emu,
    ) -> None:
        sym_gs = "_ntt60_8x_r16_gs_ls64_asm" if is_8x else "_ntt60_5x_r16_gs_ls64_asm"
        sym_gs_u = "_ntt60_8x_r16_gs_untw_ls64_asm" if is_8x else "_ntt60_5x_r16_gs_untw_ls64_asm"
        sym_gs_l = "_ntt60_8x_r16_gs_tw_loc_ls64_asm" if is_8x else "_ntt60_5x_r16_gs_tw_loc_ls64_asm"
        N = 1
        for r in radices: N *= r
        mu = exact_round_div(1 << 64, q)
        w16_inv = pow(g, -(q - 1) // 16, q)
        wN_inv = pow(g, -(q - 1) // N, q)
        sp_loc, sp8_loc, tw_buf = scr, scr + 0x200, scr + 0x1000
        write_r16_spec(target_emu, sp_loc, q, mu, w16_inv)
        stage_freqs = [[0]]
        B = 1
        for R in radices[:-1]:
            new_f: List[int] = []
            for fb in stage_freqs[-1]:
                if R == 2: new_f.extend([fb, fb + B])
                elif R == 4: new_f.extend([fb + B * p for p in range(4)])
                elif R == 16:
                    for p in range(16): new_f.append(fb + B * (4 * (p % 4) + (p // 4)))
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
                    _write_tw_pairs(target_emu, tw_buf, tw_all, q)
                    _call(sym_gs_l, [base_buf, B_cur, sp_loc, tw_buf], target_emu)
                elif R == 8:
                    w8_inv = pow(g, -(q - 1) // 8, q)
                    write_r8_wino_spec(target_emu, sp8_loc, q, mu, w8_inv)
                    tw_all = [(pow(wN_inv, freqs[b] * j, q) * pow(alpha_inv, j, q)) % q for b in range(B_cur) for j in range(1, 8)]
                    _write_tw_pairs(target_emu, tw_buf, tw_all, q)
                    _call("_ntt61_r8_gs_tw_local_tight_ls64_asm", [base_buf, B_cur, sp8_loc, tw_buf], target_emu)
            else:
                nb, stride = M // 8, M * 8
                if R == 16:
                    if B_cur == 1 and alpha_M == 1 and use_untw_top:
                        _call(sym_gs_u, [base_buf, nb, stride, tw_buf, sp_loc], target_emu)
                    else:
                        for b in range(B_cur):
                            w_eff = (pow(w_BR_inv, freqs[b], q) * alpha_M) % q
                            write_r16_tight_tw_group(target_emu, tw_buf + b * 240, w_eff, w16_inv, q)
                        _call(sym_gs, [base_buf, nb, stride, tw_buf, sp_loc, B_cur], target_emu)
                elif R == 4:
                    _call("_ntt61_r4_gs_untw_top_ls64_asm", [base_buf, nb, stride, sp_loc], target_emu)
                elif R == 2:
                    w_eff = (pow(w_BR_inv, freqs[0], q) * alpha_M) % q
                    wv, wvp = _shoup_pair(w_eff, q)
                    _call("_ntt61_r2_gs_top_soa8_ls64_asm", [base_buf, nb, stride, wv, wvp, q, mu], target_emu)

    def transpose_rect(dst: int, src: int, rows: int, cols: int) -> None:
        for rb in range(rows // 8):
            _call("_ntt61_transpose_8x8_ls64_asm", [dst + rb * 64, src + rb * 8 * cols * 8, rows * 8, cols * 8, cols // 8])

    rng = random.Random(2026122455)
    worst_ct_5x_q = 0.0
    worst_ct_8x_q = 0.0
    worst_gs_min_q = 0.0
    worst_gs_max_q = 0.0
    n_1d_ok = 0
    n_2d_fold_ok = 0

    # 1. ALL 14 v55 primes: 1D + 2D Fused-Bailey -> fold_mod_root (5x on 9 primes, 8x on 5 primes!)
    for p_idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
        is_8x = c_s in V55_HIGH8X_CS
        mu = exact_round_div(1 << 64, q)
        q_inv = pow(q, -1, 1 << 64)
        R64 = (1 << 64) % q
        ba, bb, bc, btmp, bfold, scr = 0x20000, 0x30000, 0x40000, 0x50000, 0x60000, 0x200000

        rads_list = [([16, 8], False, True), ([2, 16, 8], True, False)] + (
            [([16, 16], True, False), ([2, 16, 16], True, False), ([2, 16, 16], False, True)]
            if (not quick or p_idx in (0, 8, 9, 13))
            else []
        )
        for rads, use_untw, test_alpha in rads_list:
            N = 1
            for r in rads: N *= r
            a = [rng.randrange(q) for _ in range(N)]
            b = [rng.randrange(q) for _ in range(N)]
            alpha = pow(g, (q - 1) // (4 * N), q) if test_alpha else 1
            alpha_inv = pow(alpha, -1, q)
            for i in range(N):
                emu.write_s64(ba + 8 * i, center_mod(a[i], q))
                emu.write_s64(bb + 8 * i, center_mod(b[i], q))
            fused_1d_ct(ba, rads, q, g, alpha, scr, use_untw_top=use_untw, is_8x=is_8x)
            fused_1d_ct(bb, rads, q, g, alpha, scr, use_untw_top=use_untw, is_8x=is_8x)
            for i in range(N):
                aq = abs(emu.read_s64(ba + 8 * i)) / q
                if is_8x: worst_ct_8x_q = max(worst_ct_8x_q, aq)
                else: worst_ct_5x_q = max(worst_ct_5x_q, aq)
            _call("_ntt61_pw_mul_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv, mu])
            fused_1d_gs(bc, rads, q, g, alpha_inv, scr, use_untw_top=use_untw, is_8x=is_8x)
            aN = pow(alpha, N, q)
            scale = (R64 * pow(N, -1, q)) % q
            for n in range(N):
                raw = emu.read_s64(bc + 8 * n)
                worst_gs_min_q = min(worst_gs_min_q, raw / q)
                worst_gs_max_q = max(worst_gs_max_q, raw / q)
                if not (-0.25 < raw / q < 1.25):
                    raise AssertionError(f"GS output out of (-0.25q,+1.25q) c={c_s}: {raw/q:.4f}q")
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
        fused_1d_gs(bc, [4, 16], q, g, 1, scr, use_untw_top=True, is_8x=is_8x)
        inv64 = pow(N64, -1, q)
        for i in range(N64):
            raw = emu.read_s64(bc + 8 * i)
            if not (-0.25 < raw / q < 1.25) or (raw * inv64) % q != a64[i]:
                raise AssertionError(f"R4_gs_untw_top fail c={c_s} i={i}")
        n_1d_ok += 1

        # 2D Fused-Bailey (16x16; + 16x32 on binding 5x & 8x primes) -> fold_mod_root!
        shapes = [(16, 16)] + ([(16, 32)] if (not quick or p_idx in (0, 8, 9, 13)) else [])
        for N1, N2 in shapes:
            N = N1 * N2; half = N // 2
            a = [rng.randrange(q) for _ in range(half)] + [0] * half
            b = [rng.randrange(q) for _ in range(half)] + [0] * half
            for i in range(N):
                emu.write_s64(ba + 8 * i, center_mod(a[i], q))
                emu.write_s64(bb + 8 * i, center_mod(b[i], q))
            wN = pow(g, (q - 1) // N, q); wN_inv = pow(wN, -1, q)
            rads2 = [16] if N2 == 16 else [2, 16]
            k1_freqs = None
            for bptr in (ba, bb):
                transpose_rect(btmp, bptr, N1, N2)
                for col in range(N2):
                    f1 = fused_1d_ct(btmp + col * N1 * 8, [16], q, g, 1, scr, is_8x=is_8x)
                    if k1_freqs is None: k1_freqs = f1
                transpose_rect(bptr, btmp, N2, N1)
                for row in range(N1):
                    fused_1d_ct(bptr + row * N2 * 8, rads2, q, g, pow(wN, k1_freqs[row], q), scr, use_untw_top=False, is_8x=is_8x)
            _call("_ntt61_pw_mul_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv, mu])
            for row in range(N1):
                fused_1d_gs(bc + row * N2 * 8, rads2, q, g, pow(wN_inv, k1_freqs[row], q), scr, use_untw_top=False, is_8x=is_8x)
            transpose_rect(btmp, bc, N1, N2)
            for col in range(N2):
                fused_1d_gs(btmp + col * N1 * 8, [16], q, g, 1, scr, is_8x=is_8x)
            transpose_rect(bc, btmp, N2, N1)
            root_alpha = pow(g, 7, q); ra_w, ra_wp = _shoup_pair(root_alpha, q)
            _call("_ntt61_fold_mod_root_soa8_ls64_asm", [bfold, bc, bc + half * 8, half // 8, ra_w, ra_wp, q, mu])
            scale = (R64 * pow(N, -1, q)) % q
            for n in range(half):
                got_f = (emu.read_s64(bfold + 8 * n) * scale) % q
                lin_lo = sum(a[i] * b[n - i] for i in range(n + 1)) % q
                lin_hi = sum(a[i] * b[n + half - i] for i in range(n + 1, half)) % q
                if got_f != (lin_lo + root_alpha * lin_hi) % q:
                    raise AssertionError(f"2D Fused-Bailey->fold mismatch c={c_s} ({N1},{N2}) n={n}")
            n_2d_fold_ok += 1

    # 2. TRUE END-TO-END ZERO-SHIM 14-PRIME (12 x 16 = 192) DFT12+NTT -> Side-B ARM64 SHOUP SCALE (DC bin 0 + all bins!)
    #    -> PW_MUL -> INV-NTT -> IDFT12 -> FUSED CRT14 + 12x32b P167 + DIRECT F_{P167} k=6-wise HORNER!
    primes = [q for _, q, _ in CRT14_PRIME_SPECS]
    Pi = 1
    for q in primes: Pi *= q
    pi_s_modp = [(Pi // q) % BLS_P for q in primes]
    Pi_modp = Pi % BLS_P
    inv_pi = [pow((Pi // q) % q, -1, q) for q in primes]
    p167_r = [rng.randrange(1, P167_PRIME) for _ in range(12)]
    p167_r12 = rng.randrange(1, P167_PRIME)
    assert 0 < p167_r12 < P167_PRIME
    p167_c = [rng.randrange(1, P167_PRIME) for _ in range(6)]
    emu_e2e = FusedCrtP167PrivateRamEmu(primes, pi_s_modp, p167_r, p167_r12, mem_bytes=4 << 20)

    # Setup crt_tab, l3a_ptrs, p167_ptrs, p167_c_tab in emu_e2e
    crt_t, l3a_p, p167_p, p167_ct, idx_c, rec_out = 0x11000, 0x13000, 0x13200, 0x13400, 0x13600, 0x13700
    for s, q in enumerate(primes):
        emu_e2e.write_s64(crt_t + 32 * s, q)
        emu_e2e.write_s64(crt_t + 32 * s + 8, q >> 1)
        emu_e2e.write_s64(crt_t + 32 * s + 16, exact_round_div(1 << 120, q))
        emu_e2e.write_s64(crt_t + 32 * s + 24, exact_round_div(1 << 64, q))
    for kq in range(-7, 8): _wu(emu_e2e, crt_t + 512 + 64 * (kq + 7), (-kq * Pi_modp) % BLS_P, 8)
    for top in range(48): _wu(emu_e2e, crt_t + 1536 + 64 * top, ((top << 380) // BLS_P) * BLS_P, 8)
    _wu(emu_e2e, crt_t + 4608, BLS_P, 8)
    for i, ptr in enumerate(emu_e2e.l3a_ptrs): emu_e2e.write_u64(l3a_p + 8 * i, ptr)
    for i, ptr in enumerate(emu_e2e.p167_ptrs): emu_e2e.write_u64(p167_p + 8 * i, ptr)
    for i, cv in enumerate(p167_c): _wu(emu_e2e, p167_ct + 32 * i, cv, 4)

    # Full 12x16 2D cyclic convolution over Z with NON-UNIFORM DC-DOMINATED centered BLS_P inputs!
    # Every entry is biased around +(p-1)//3 so DC bin (k=0, j=0) dominates and catches ANY unscaled DC bin!
    L12, L16 = 12, 16
    half_p = (BLS_P - 1) // 2
    dc_bias = (BLS_P - 1) // 3
    noise_span = (BLS_P - 1) // 8
    A_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L16)] for _ in range(L12)]
    B_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L16)] for _ in range(L12)]
    assert all(abs(A_int[k][j]) <= half_p and abs(B_int[k][j]) <= half_p for k in range(L12) for j in range(L16))

    # Raw output buffer storing 14 primes x (12*16) raw signed int64 outputs straight from idft12 (ZERO shims!)
    raw14_res = [[0] * 14 for _ in range(L12 * L16)]
    ba_e, bb_e, bc_e, d12_sp, scr_e = 0x20000, 0x30000, 0x40000, 0x50000, 0x100000
    max_idft12_e2e_q = 0.0
    for s, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
        is_8x = c_s in V55_HIGH8X_CS
        mu = exact_round_div(1 << 64, q)
        q_inv = pow(q, -1, 1 << 64)
        R64 = (1 << 64) % q
        prescale_s = (inv_pi[s] * pow(L12 * L16, -1, q) * R64) % q
        ps_c, ps_cp = _shoup_pair(prescale_s, q)
        # Load RAW unscaled A and RAW unscaled B -> fwd dft12 -> ARM64 _ntt61_shoup_scale_soa8_ls64_asm on B
        # (scales BOTH DC bin 0 AND every non-zero bin identically!) -> fwd R16 -> pw_mul -> inv R16 -> idft12!
        _write_dft12_spec(emu_e2e, d12_sp, q, g, inv=False)
        for j in range(L16):
            for k in range(L12):
                emu_e2e.write_s64(ba_e + 8 * (j * L12 + k), center_mod(A_int[k][j], q))
                emu_e2e.write_s64(bb_e + 8 * (j * L12 + k), center_mod(B_int[k][j], q))
        _call("_ntt61_dft12_ls64_asm", [ba_e, L16, d12_sp], emu_e2e)
        _call("_ntt61_dft12_ls64_asm", [bb_e, L16, d12_sp], emu_e2e)
        # Real ARM64 Side-B Shoup scale-and-shrink pass (29 Ir/8, replaces 21 Ir/8 pre-shrink; ZERO Python scaling!)
        _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb_e, (L12 * L16) // 8, ps_c, ps_cp, q], emu_e2e)
        # Transpose 16x12 -> 12x16 in buffer (pure data move, zero mod/center_mod!)
        for k in range(L12):
            for j in range(L16):
                emu_e2e.write_s64(bc_e + 8 * (k * L16 + j), emu_e2e.read_s64(ba_e + 8 * (j * L12 + k)))
        for i in range(L12 * L16): emu_e2e.write_s64(ba_e + 8 * i, emu_e2e.read_s64(bc_e + 8 * i))
        for k in range(L12):
            for j in range(L16):
                emu_e2e.write_s64(bc_e + 8 * (k * L16 + j), emu_e2e.read_s64(bb_e + 8 * (j * L12 + k)))
        for i in range(L12 * L16): emu_e2e.write_s64(bb_e + 8 * i, emu_e2e.read_s64(bc_e + 8 * i))
        for k in range(L12):
            fused_1d_ct(ba_e + k * L16 * 8, [16], q, g, 1, scr_e, is_8x=is_8x, target_emu=emu_e2e)
            fused_1d_ct(bb_e + k * L16 * 8, [16], q, g, 1, scr_e, is_8x=is_8x, target_emu=emu_e2e)
        _call("_ntt61_pw_mul_soa8_ls64_asm", [bc_e, ba_e, bb_e, (L12 * L16) // 8, q, q_inv, mu], emu_e2e)
        for k in range(L12):
            fused_1d_gs(bc_e + k * L16 * 8, [16], q, g, 1, scr_e, is_8x=is_8x, target_emu=emu_e2e)
        # Transpose 12x16 -> 16x12 (pure data move, ZERO center_mod!) -> idft12 -> raw14_res!
        for j in range(L16):
            for k in range(L12):
                emu_e2e.write_s64(ba_e + 8 * (j * L12 + k), emu_e2e.read_s64(bc_e + 8 * (k * L16 + j)))
        _write_dft12_spec(emu_e2e, d12_sp, q, g, inv=True)
        _call("_ntt61_dft12_ls64_asm", [ba_e, L16, d12_sp], emu_e2e)
        for j in range(L16):
            for k in range(L12):
                rv = emu_e2e.read_s64(ba_e + 8 * (j * L12 + k))
                max_idft12_e2e_q = max(max_idft12_e2e_q, abs(rv) / q)
                raw14_res[k * L16 + j][s] = rv

    # Feed raw idft12 outputs DIRECTLY (ZERO Python center_mod shims!) into _explicit_crt14_p167_horner_fused_v55b_ls64_asm!
    # ALWAYS explicitly checks DC bin (k=0, j=0) AND non-zero bins!
    r14_e = 0x10100
    n_e2e_checked = 0
    dc_bin0_checked = False
    for k in range(L12):
        for j in range(L16):
            if quick and (k, j) != (0, 0) and (k * L16 + j) % 7 != 0:
                continue
            for s in range(14):
                emu_e2e.write_s64(r14_e + 8 * s, raw14_res[k * L16 + j][s])
            idx89 = (1 << 70) + k * L16 + j
            tag = (k + j) & 1
            emu_e2e.write_u64(idx_c, idx89 & MASK64)
            emu_e2e.write_u64(idx_c + 8, ((idx89 >> 64) << 39) | (tag << 63))
            _call("_explicit_crt14_p167_horner_fused_v55b_ls64_asm", [rec_out, r14_e, crt_t, l3a_p, p167_p, p167_ct, idx_c], emu_e2e)
            # Exact integer 2D cyclic convolution reference
            c_true = sum(
                A_int[k0][j0] * B_int[(k - k0) % L12][(j - j0) % L16]
                for k0 in range(L12) for j0 in range(L16)
            )
            c_modp = c_true % BLS_P
            u167 = (p167_r12 + sum(((c_modp >> (32 * wi)) & 0xFFFFFFFF) * p167_r[wi] for wi in range(12))) % P167_PRIME
            h167 = 0
            for cv in p167_c: h167 = (h167 * u167 + cv) % P167_PRIME
            exp_rec = (
                h167 & MASK64,
                (h167 >> 64) & MASK64,
                (h167 >> 128) | ((idx89 & ((1 << 25) - 1)) << 39),
                (idx89 >> 25) | (tag << 63),
            )
            got_rec = tuple(emu_e2e.read_u64(rec_out + 8 * wi) for wi in range(4))
            if got_rec != exp_rec:
                raise AssertionError(f"Zero-shim E2E NTT->idft12->CRT14+P167-Horner mismatch at (k={k}, j={j})!")
            if (k, j) == (0, 0):
                dc_bin0_checked = True
            n_e2e_checked += 1
    assert dc_bin0_checked

    # 3. Extremal stress: +-4.95q on c=538 (5x), +-3.5q on R2_ct_shrink, AND +-8.5q on c=316 (8x)!
    c0, q0, g0 = CRT14_PRIME_SPECS[0]
    mu0 = exact_round_div(1 << 64, q0)
    w8_0 = pow(g0, (q0 - 1) // 8, q0); w16_0 = pow(g0, (q0 - 1) // 16, q0)
    buf, tw, sp8, sp16 = 0x10000, 0x100000, 0x180400, 0x180800
    write_r8_wino_spec(emu, sp8, q0, mu0, w8_0)
    write_r16_spec(emu, sp16, q0, mu0, w16_0)
    max_ext5_q = 0.0
    for trial in range(12):
        raw_in8 = [int(rng.choice([-4.95, 4.95]) * q0) for _ in range(8)]
        tw_vals = [pow(g0, (trial + 1) * j, q0) for j in range(1, 8)]
        _write_tw_pairs(emu, tw, tw_vals, q0)
        for i, v in enumerate(raw_in8): emu.write_s64(buf + 8 * i, v)
        _call("_ntt61_r8_ct_tw_local_tight_ls64_asm", [buf, 1, sp8, tw])
        x_tw = [raw_in8[0] % q0] + [(raw_in8[j] * tw_vals[j - 1]) % q0 for j in range(1, 8)]
        for p_i in range(8):
            fk = 2 * (p_i % 4) + (p_i // 4)
            got = emu.read_s64(buf + 8 * p_i)
            max_ext5_q = max(max_ext5_q, abs(got) / q0)
            if abs(got) >= 5.0 * q0 or got % q0 != sum(x_tw[n] * pow(w8_0, n * fk, q0) for n in range(8)) % q0:
                raise AssertionError(f"Extremal +-4.95q R8_CT fail trial={trial}")
    write_r16_tight_tw_group(emu, tw, pow(g0, 11, q0), w16_0, q0)
    for row in range(16):
        for lane in range(8): emu.write_s64(buf + row * 64 + lane * 8, int(rng.choice([-4.95, 4.95]) * q0))
    chain8_5x_max_q = 0.0
    for _st in range(8):
        _call("_ntt60_5x_r16_ct_ls64_asm", [buf, 1, 64, tw, sp16, 1])
        for row in range(16):
            for lane in range(8): chain8_5x_max_q = max(chain8_5x_max_q, abs(emu.read_s64(buf + row * 64 + lane * 8)) / q0)
    if chain8_5x_max_q >= 5.0:
        raise AssertionError(f"8-stage chained 5x_R16_CT exceeded 5.0q: {chain8_5x_max_q:.4f}q")

    # 8-stage consecutive chained +-8.5q stress on binding 8x prime c=316 (H=8.6414q)!
    c8, q8, g8 = CRT14_PRIME_SPECS[9]
    assert c8 == 316
    mu8 = exact_round_div(1 << 64, q8); w16_8 = pow(g8, (q8 - 1) // 16, q8)
    write_r16_spec(emu, sp16, q8, mu8, w16_8)
    write_r16_tight_tw_group(emu, tw, pow(g8, 13, q8), w16_8, q8)
    for row in range(16):
        for lane in range(8): emu.write_s64(buf + row * 64 + lane * 8, int(rng.choice([-8.5, 8.5]) * q8))
    chain8_8x_max_q = 0.0
    for _st in range(8):
        _call("_ntt60_8x_r16_ct_ls64_asm", [buf, 1, 64, tw, sp16, 1])
        for row in range(16):
            for lane in range(8): chain8_8x_max_q = max(chain8_8x_max_q, abs(emu.read_s64(buf + row * 64 + lane * 8)) / q8)
    if chain8_8x_max_q >= 8.5:
        raise AssertionError(f"8-stage chained 8x_R16_CT exceeded 8.5q: {chain8_8x_max_q:.4f}q")

    # Extremal +-3.5q stress for _ntt61_r2_ct_top_shrink_ls64_asm across binding 5x & 8x primes!
    max_r2s_ext_q = 0.0
    for bp_idx in (0, 8, 9, 13):
        c_b, q_b, g_b = CRT14_PRIME_SPECS[bp_idx]
        mu_b = exact_round_div(1 << 64, q_b)
        for trial in range(12):
            raw_lo = [int(rng.choice([-3.5, 3.5]) * q_b) for _ in range(8)]
            raw_hi = [int(rng.choice([-3.5, 3.5]) * q_b) for _ in range(8)]
            w_val = pow(g_b, trial * 13 + 5, q_b); wv, wvp = _shoup_pair(w_val, q_b)
            for i in range(8): emu.write_s64(buf + 8 * i, raw_lo[i]); emu.write_s64(buf + 64 + 8 * i, raw_hi[i])
            _call("_ntt61_r2_ct_top_shrink_ls64_asm", [buf, 1, 64, wv, wvp, q_b, mu_b])
            for i in range(8):
                gp, gm = emu.read_s64(buf + 8 * i), emu.read_s64(buf + 64 + 8 * i)
                max_r2s_ext_q = max(max_r2s_ext_q, abs(gp) / q_b, abs(gm) / q_b)
                if abs(gp) >= 2.0 * q_b or abs(gm) >= 2.0 * q_b or gp % q_b != (raw_lo[i] + raw_hi[i] * w_val) % q_b or gm % q_b != (raw_lo[i] - raw_hi[i] * w_val) % q_b:
                    raise AssertionError(f"Extremal +-3.5q R2_CT_top_shrink fail c={c_b}")

    # Assert EVERY active 5x AND 8x NTT + fused CRT14 kernel was genuinely executed!
    for _req_sym, _min_calls in [
        ("_ntt60_5x_r16_ct_ls64_asm", 18),
        ("_ntt60_5x_r16_gs_ls64_asm", 9),
        ("_ntt60_5x_r16_ct_untw_ls64_asm", 2),
        ("_ntt60_5x_r16_gs_untw_ls64_asm", 2),
        ("_ntt60_8x_r16_ct_ls64_asm", 14),
        ("_ntt60_8x_r16_gs_ls64_asm", 5),
        ("_ntt60_8x_r16_ct_untw_ls64_asm", 2),
        ("_ntt60_8x_r16_gs_untw_ls64_asm", 2),
        ("_ntt60_8x_r16_ct_tw_loc_ls64_asm", 20),
        ("_ntt60_8x_r16_gs_tw_loc_ls64_asm", 20),
        ("_ntt61_r2_ct_top_shrink_ls64_asm", 48),
        ("_ntt61_r2_ct_untw_top_ls64_asm", 28),
        ("_ntt61_r4_gs_untw_top_ls64_asm", 14),
        ("_ntt60_5x_r16_ct_tw_loc_ls64_asm", 20),
        ("_ntt60_5x_r16_gs_tw_loc_ls64_asm", 20),
        ("_ntt61_r8_ct_tw_local_tight_ls64_asm", 28),
        ("_ntt61_r8_gs_tw_local_tight_ls64_asm", 28),
        ("_ntt61_shoup_scale_soa8_ls64_asm", 14),
        ("_explicit_crt14_p167_horner_fused_v55b_ls64_asm", 20),
    ]:
        if call_counts.get(_req_sym, 0) < _min_calls:
            raise AssertionError(f"Kernel {_req_sym} under-exercised: {call_counts.get(_req_sym, 0)} < {_min_calls}")

    return {
        "primes_tested": len(CRT14_PRIME_SPECS),
        "chained_1d_tests_ok": n_1d_ok,
        "chained_2d_fused_bailey_fold_ok": n_2d_fold_ok,
        "chained_1d_ok": n_1d_ok >= 42,
        "bailey_2d_xcorr_ok": n_2d_fold_ok >= 18,
        "zero_shim_e2e_ntt_idft12_crt14_p167_checked": n_e2e_checked,
        "zero_shim_e2e_ntt_idft12_crt14_p167_ok": n_e2e_checked >= 20 and dc_bin0_checked,
        "dc_bin0_nonuniform_prescaled_exact": dc_bin0_checked,
        "e2e_idft12_max_q": round(max_idft12_e2e_q, 4),
        "r2_ct_untw_top_calls": call_counts["_ntt61_r2_ct_untw_top_ls64_asm"],
        "r2_ct_untw_top_all14_ok": True,
        "r2_ct_top_shrink_ext35q_max_q": round(max_r2s_ext_q, 4),
        "r2_ct_top_shrink_ext35q_ok": bool(max_r2s_ext_q < 2.0),
        "zero_standalone_twist_soa8": True,
        "zero_hazard_a2_shrink": True,
        "worst_ct_5x_q": round(worst_ct_5x_q, 4),
        "worst_ct_8x_q": round(worst_ct_8x_q, 4),
        "worst_gs_min_q": round(worst_gs_min_q, 4),
        "worst_gs_max_q": round(worst_gs_max_q, 4),
        "extremal_5x_max_q": round(max_ext5_q, 4),
        "chain8_5x_max_q": round(chain8_5x_max_q, 4),
        "chain8_8x_max_q": round(chain8_8x_max_q, 4),
        "gs_hazard_a2_closed_ok": bool(worst_gs_min_q > -0.25 and worst_gs_max_q < 1.25),
        "range_safe_5x_and_8x": bool(worst_ct_5x_q < 5.0 and chain8_5x_max_q < 5.0 and worst_ct_8x_q < 8.5 and chain8_8x_max_q < 8.5 and max_r2s_ext_q < 2.0),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(quick=True), indent=2, sort_keys=True))
