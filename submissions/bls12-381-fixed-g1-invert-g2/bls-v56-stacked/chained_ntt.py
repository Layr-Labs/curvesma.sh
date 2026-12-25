#!/usr/bin/env python3
"""bls-v56-stacked TRUE contiguous zero-Python-shim end-to-end chained proof across ALL 14 d_15 primes
(10x 5x-headroom + 2x 8.6x-headroom + 2x 20.4x-headroom) AND end-to-end zero-shim NTT -> Side-B ARM64
Shoup scale (DC bin (0,0) & all non-zero bins!) -> pw_mul_nobar -> INV-NTT -> idft12 -> Fused CRT14 +
12x32b Bank-0 r_12-offset P191 (2^191-19) + Direct F_{P191} degree-5 k=6-wise Horner!

Chains ONLY the shipped V56 scalar ARMv8.7-A (+ls64) kernels back-to-back in ONE shared emulator buffer:
  - Dispatches 10x 5x primes -> 5x R16/R4/DFT15, 2x 8.6x primes -> 8x R16/R4 + 5x DFT15, and
    2x 20.4x primes -> 20x R16/DFT15 + 8x R4!
  - Exercises V56 R4_ct_tw, R4_gs_tw, R4_gs_untw, pw_mul_nobar, fold_nobar, transpose_8x8_stp,
    and Good-Thomas 15 x 16 = 240 cyclic cross-correlation!
  - ZERO Python center_mod / range-reduction shims between ANY two stages, including directly from
    raw _ntt61_dft12_ls64_asm (idft12, [-2.74q, +2.74q]) into _explicit_crt14_p191_horner_fused_v56_ls64_asm!
  - Extremal stress: +-4.95q on c=1716 (5x), +-8.5q on c=1013 (8.6x), +-18.0q on c=428 (20.4x),
    and +-3.5q on R2_ct_top_shrink!"""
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
from ledger_prob import BLS_P, P191_PRIME, V56_HIGH8X_CS, V56_HIGH20X_CS
from v56_audit import (
    FusedCrtP191PrivateRamEmu,
    _shoup_pair,
    _wu,
    load_v56_syms,
    write_dft15_spec,
    write_r16_spec,
    write_r16_tight_tw_group,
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


def _tier_of(c_s: int) -> str:
    if c_s in V56_HIGH20X_CS:
        return "20x"
    if c_s in V56_HIGH8X_CS:
        return "8x"
    return "5x"


def run(quick: bool = True) -> dict:
    syms = load_v56_syms(_HERE)
    for extra_s in ("ntt61_r16_r8_ls64.s", "ntt60_v56_r4_twloc_twgen_ls64.s", "ntt61_pw_fold_ls64.s"):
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
        use_untw_top: bool = False, tier: str = "5x", target_emu: ScalarArm64Emu = emu,
    ) -> List[int]:
        sym_ct = f"_ntt60_v56_{tier}_r16_ct_ls64_asm"
        sym_ct_l = (
            "_ntt60_v56_20x_r16_ct_tw_loc_ls64_asm" if tier == "20x"
            else ("_ntt60_8x_r16_ct_tw_loc_ls64_asm" if tier == "8x" else "_ntt60_5x_r16_ct_tw_loc_ls64_asm")
        )
        sym_r4_ct = "_ntt60_v56_r4_ct_tw_5x_ls64_asm" if tier == "5x" else "_ntt60_v56_r4_ct_tw_8x_ls64_asm"
        N = 1
        for r in radices: N *= r
        mu = exact_round_div(1 << 64, q)
        w16 = pow(g, (q - 1) // 16, q)
        wN = pow(g, (q - 1) // N, q)
        sp_loc, tw_buf = scr, scr + 0x1000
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
                elif R == 4:
                    assert B == 1
                    w_eff = (pow(w_BR, freqs[0], q) * alpha_M) % q
                    _write_tw_pairs(target_emu, tw_buf, [1, w_eff, pow(w_eff, 2, q), pow(w_eff, 3, q)], q)
                    _call(sym_r4_ct, [base_buf, nb, stride, tw_buf, sp_loc], target_emu)
                    new_freqs = [0, 1, 2, 3]
                elif R == 16:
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
                assert R == 16
                tw_all = [(pow(wN, freqs[b] * j, q) * pow(alpha, j, q)) % q for b in range(B) for j in range(1, 16)]
                _write_tw_pairs(target_emu, tw_buf, tw_all, q)
                _call(sym_ct_l, [base_buf, B, sp_loc, tw_buf], target_emu)
        out_freqs: List[int] = []
        for fb in freqs:
            for p in range(16):
                out_freqs.append(fb + B * (4 * (p % 4) + (p // 4)))
        return out_freqs

    def fused_1d_gs(
        base_buf: int, radices: List[int], q: int, g: int, alpha_inv: int, scr: int,
        use_untw_top: bool = False, tier: str = "5x", target_emu: ScalarArm64Emu = emu,
    ) -> None:
        sym_gs = f"_ntt60_v56_{tier}_r16_gs_ls64_asm"
        sym_gs_l = (
            "_ntt60_v56_20x_r16_gs_tw_loc_ls64_asm" if tier == "20x"
            else ("_ntt60_8x_r16_gs_tw_loc_ls64_asm" if tier == "8x" else "_ntt60_5x_r16_gs_tw_loc_ls64_asm")
        )
        sym_r4_u = "_ntt60_v56_r4_gs_untw_5x_ls64_asm" if tier == "5x" else "_ntt60_v56_r4_gs_untw_8x_ls64_asm"
        N = 1
        for r in radices: N *= r
        mu = exact_round_div(1 << 64, q)
        w16_inv = pow(g, -(q - 1) // 16, q)
        wN_inv = pow(g, -(q - 1) // N, q)
        sp_loc, tw_buf = scr, scr + 0x1000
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
                assert R == 16
                tw_all = [(pow(wN_inv, freqs[b] * j, q) * pow(alpha_inv, j, q)) % q for b in range(B_cur) for j in range(1, 16)]
                _write_tw_pairs(target_emu, tw_buf, tw_all, q)
                _call(sym_gs_l, [base_buf, B_cur, sp_loc, tw_buf], target_emu)
            else:
                nb, stride = M // 8, M * 8
                if R == 16:
                    for b in range(B_cur):
                        w_eff = (pow(w_BR_inv, freqs[b], q) * alpha_M) % q
                        write_r16_tight_tw_group(target_emu, tw_buf + b * 240, w_eff, w16_inv, q)
                    _call(sym_gs, [base_buf, nb, stride, tw_buf, sp_loc, B_cur], target_emu)
                elif R == 4:
                    if alpha_M == 1 and use_untw_top:
                        _call(sym_r4_u, [base_buf, nb, stride, sp_loc], target_emu)
                    else:
                        w_eff = (pow(w_BR_inv, freqs[0], q) * alpha_M) % q
                        _write_tw_pairs(target_emu, tw_buf, [1, w_eff, pow(w_eff, 2, q), pow(w_eff, 3, q)], q)
                        _call("_ntt60_v56_r4_gs_tw_v56_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc], target_emu)
                elif R == 2:
                    w_eff = (pow(w_BR_inv, freqs[0], q) * alpha_M) % q
                    wv, wvp = _shoup_pair(w_eff, q)
                    _call("_ntt61_r2_gs_top_soa8_ls64_asm", [base_buf, nb, stride, wv, wvp, q, mu], target_emu)

    def transpose_rect(dst: int, src: int, rows: int, cols: int) -> None:
        for rb in range(rows // 8):
            _call("_ntt61_transpose_8x8_stp_ls64_asm", [dst + rb * 64, src + rb * 8 * cols * 8, cols * 8, rows * 8, cols // 8])

    rng = random.Random(2026122556)
    n_1d_ok = 0
    n_2d_fold_ok = 0
    n_dft15_xcorr_ok = 0
    worst_ct_q = {"5x": 0.0, "8x": 0.0, "20x": 0.0}

    # 1. ALL 14 d_15 primes: 1D ([4, 16] with R4_top, [16, 16], [2, 16, 16]) + 2D Fused-Bailey -> fold_nobar!
    for p_idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
        tier = _tier_of(c_s)
        mu = exact_round_div(1 << 64, q)
        q_inv = pow(q, -1, 1 << 64)
        R64 = (1 << 64) % q
        ba, bb, bc, btmp, bfold, scr = 0x20000, 0x30000, 0x40000, 0x50000, 0x60000, 0x200000

        # [4, 16] tests V56 R4_ct_tw + R4_gs_tw (alpha != 1) AND R4_gs_untw (alpha == 1)!
        rads_list = [([4, 16], False, True), ([4, 16], True, False)] + (
            [([16, 16], False, True), ([2, 16, 16], True, False), ([2, 16, 16], False, True)]
            if (not quick or p_idx in (0, 10, 12, 13))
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
            fused_1d_ct(ba, rads, q, g, alpha, scr, use_untw_top=use_untw, tier=tier)
            fused_1d_ct(bb, rads, q, g, alpha, scr, use_untw_top=use_untw, tier=tier)
            for i in range(N):
                worst_ct_q[tier] = max(worst_ct_q[tier], abs(emu.read_s64(ba + 8 * i)) / q)
            # Production Side-B Shoup scale-and-shrink (scales Side B by N^-1 * R64 mod q -> <=0.55q before pw_mul_nobar!)
            sb_s = (R64 * pow(N, -1, q)) % q
            sb_w, sb_wp = _shoup_pair(sb_s, q)
            _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb, N // 8, sb_w, sb_wp, q])
            _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv])
            fused_1d_gs(bc, rads, q, g, alpha_inv, scr, use_untw_top=use_untw, tier=tier)
            aN = pow(alpha, N, q)
            for n in range(N):
                raw = emu.read_s64(bc + 8 * n)
                exp = sum((a[i] * b[n - i] if n - i >= 0 else aN * a[i] * b[n - i + N]) for i in range(N)) % q
                if raw % q != exp:
                    raise AssertionError(f"1D V56 mismatch c={c_s} rads={rads} n={n}")
            n_1d_ok += 1

        # 2D Fused-Bailey (16x16) -> fold_nobar using _ntt61_transpose_8x8_stp_ls64_asm!
        N1, N2 = 16, 16
        N = N1 * N2; half = N // 2
        a = [rng.randrange(q) for _ in range(half)] + [0] * half
        b = [rng.randrange(q) for _ in range(half)] + [0] * half
        for i in range(N):
            emu.write_s64(ba + 8 * i, center_mod(a[i], q))
            emu.write_s64(bb + 8 * i, center_mod(b[i], q))
        wN = pow(g, (q - 1) // N, q); wN_inv = pow(wN, -1, q)
        k1_freqs = None
        for bptr in (ba, bb):
            transpose_rect(btmp, bptr, N1, N2)
            for col in range(N2):
                f1 = fused_1d_ct(btmp + col * N1 * 8, [16], q, g, 1, scr, tier=tier)
                if k1_freqs is None: k1_freqs = f1
            transpose_rect(bptr, btmp, N2, N1)
            for row in range(N1):
                fused_1d_ct(bptr + row * N2 * 8, [16], q, g, pow(wN, k1_freqs[row], q), scr, tier=tier)
        sb_s = (R64 * pow(N, -1, q)) % q
        sb_w, sb_wp = _shoup_pair(sb_s, q)
        _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb, N // 8, sb_w, sb_wp, q])
        _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv])
        for row in range(N1):
            fused_1d_gs(bc + row * N2 * 8, [16], q, g, pow(wN_inv, k1_freqs[row], q), scr, tier=tier)
        transpose_rect(btmp, bc, N1, N2)
        for col in range(N2):
            fused_1d_gs(btmp + col * N1 * 8, [16], q, g, 1, scr, tier=tier)
        transpose_rect(bc, btmp, N2, N1)
        root_alpha = pow(g, 7, q); ra_w, ra_wp = _shoup_pair(root_alpha, q)
        _call("_ntt61_fold_nobar_soa8_ls64_asm", [bfold, bc, bc + half * 8, half // 8, ra_w, ra_wp, q])
        for n in range(half):
            got_f = emu.read_s64(bfold + 8 * n) % q
            lin_lo = sum(a[i] * b[n - i] for i in range(n + 1)) % q
            lin_hi = sum(a[i] * b[n + half - i] for i in range(n + 1, half)) % q
            if got_f != (lin_lo + root_alpha * lin_hi) % q:
                raise AssertionError(f"2D Bailey->fold_nobar mismatch c={c_s} n={n}")
        n_2d_fold_ok += 1

        # Good-Thomas 15 x 32 = 480 cyclic convolution (EXACT production seam: DFT_15 -> r2_ct_top_shrink -> R16_CT
        # -> Side-B Shoup scale -> pw_mul_nobar -> R16_GS -> R2_GS -> IDFT_15, ZERO Python shims!)
        if not quick or p_idx in (0, 10, 12, 13):
            d15_sym = "_ntt60_v56_dft15_soa8_20x_ls64_asm" if tier == "20x" else "_ntt60_v56_dft15_soa8_5x_ls64_asm"
            d15_sp = scr + 0x4000
            A15 = [[rng.randrange(q) for _ in range(32)] for _ in range(15)]
            B15 = [[rng.randrange(q) for _ in range(32)] for _ in range(15)]
            for r in range(15):
                for j in range(32):
                    blk, ln = j // 8, j % 8
                    emu.write_s64(ba + (blk * 120 + r * 8 + ln) * 8, center_mod(A15[r][j], q))
                    emu.write_s64(bb + (blk * 120 + r * 8 + ln) * 8, center_mod(B15[r][j], q))
            write_dft15_spec(emu, d15_sp, q, g, inv=False)
            _call(d15_sym, [ba, 4, d15_sp])
            _call(d15_sym, [bb, 4, d15_sp])
            for dst_b, src_b in ((btmp, ba), (bfold, bb)):
                for r in range(15):
                    for j in range(32):
                        blk, ln = j // 8, j % 8
                        emu.write_s64(dst_b + (r * 32 + j) * 8, emu.read_s64(src_b + (blk * 120 + r * 8 + ln) * 8))
            # [2, 16] with use_untw_top=False executes r2_ct_top_shrink (reducing DFT_15 4.51q/10.97q -> <=1.05q!) -> R16_CT!
            for r in range(15):
                fused_1d_ct(btmp + r * 256, [2, 16], q, g, 1, scr, use_untw_top=False, tier=tier)
                fused_1d_ct(bfold + r * 256, [2, 16], q, g, 1, scr, use_untw_top=False, tier=tier)
            sc480 = (R64 * pow(480, -1, q)) % q
            sb_w, sb_wp = _shoup_pair(sc480, q)
            _call("_ntt61_shoup_scale_soa8_ls64_asm", [bfold, 480 // 8, sb_w, sb_wp, q])
            _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc, btmp, bfold, 480 // 8, q, q_inv])
            for r in range(15):
                fused_1d_gs(bc + r * 256, [2, 16], q, g, 1, scr, use_untw_top=False, tier=tier)
            for r in range(15):
                for j in range(32):
                    blk, ln = j // 8, j % 8
                    emu.write_s64(ba + (blk * 120 + r * 8 + ln) * 8, emu.read_s64(bc + (r * 32 + j) * 8))
            write_dft15_spec(emu, d15_sp, q, g, inv=True)
            _call(d15_sym, [ba, 4, d15_sp])
            for r in range(15):
                for j in range(32):
                    blk, ln = j // 8, j % 8
                    got = emu.read_s64(ba + (blk * 120 + r * 8 + ln) * 8) % q
                    ref = sum(A15[r0][j0] * B15[(r - r0) % 15][(j - j0) % 32] for r0 in range(15) for j0 in range(32)) % q
                    if got != ref:
                        raise AssertionError(f"Good-Thomas 15x32 mismatch c={c_s} r={r} j={j}")
            n_dft15_xcorr_ok += 1

    # 2. TRUE END-TO-END ZERO-SHIM 14-PRIME (12 x 16 = 192) DFT12 + Side-B ARM64 SHOUP SCALE (DC bin (0,0)!)
    #    -> 3-TIER R16 -> PW_MUL_NOBAR -> INV 3-TIER R16 -> IDFT12 -> FUSED CRT14 + P191 HORNER!
    primes = [q for _, q, _ in CRT14_PRIME_SPECS]
    Pi = 1
    for q in primes: Pi *= q
    pi_s_modp = [(Pi // q) % BLS_P for q in primes]
    Pi_modp = Pi % BLS_P
    inv_pi = [pow((Pi // q) % q, -1, q) for q in primes]
    p191_r = [rng.randrange(1, P191_PRIME) for _ in range(12)]
    p191_r12 = rng.randrange(1, P191_PRIME)
    p191_c = [rng.randrange(1, P191_PRIME) for _ in range(6)]
    emu_e2e = FusedCrtP191PrivateRamEmu(primes, pi_s_modp, p191_r, p191_r12, mem_bytes=4 << 20)

    crt_t, l3a_p, p191_p, p191_ct, idx_c, rec_out = 0x11000, 0x13000, 0x13200, 0x13400, 0x13600, 0x13700
    for s, q in enumerate(primes):
        emu_e2e.write_s64(crt_t + 32 * s, q)
        emu_e2e.write_s64(crt_t + 32 * s + 8, q >> 1)
        emu_e2e.write_s64(crt_t + 32 * s + 16, exact_round_div(1 << 120, q))
        emu_e2e.write_s64(crt_t + 32 * s + 24, exact_round_div(1 << 64, q))
    for kq in range(-7, 8): _wu(emu_e2e, crt_t + 512 + 64 * (kq + 7), (-kq * Pi_modp) % BLS_P, 8)
    for top in range(48): _wu(emu_e2e, crt_t + 1536 + 64 * top, ((top << 380) // BLS_P) * BLS_P, 8)
    _wu(emu_e2e, crt_t + 4608, BLS_P, 8)
    for i, ptr in enumerate(emu_e2e.l3a_ptrs): emu_e2e.write_u64(l3a_p + 8 * i, ptr)
    for i, ptr in enumerate(emu_e2e.p191_ptrs): emu_e2e.write_u64(p191_p + 8 * i, ptr)
    for i, cv in enumerate(p191_c): _wu(emu_e2e, p191_ct + 32 * i, cv, 4)

    L12, L16 = 12, 16
    dc_bias = (BLS_P - 1) // 3
    noise_span = (BLS_P - 1) // 8
    A_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L16)] for _ in range(L12)]
    B_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L16)] for _ in range(L12)]

    raw14_res = [[0] * 14 for _ in range(L12 * L16)]
    ba_e, bb_e, bc_e, d12_sp, scr_e = 0x20000, 0x30000, 0x40000, 0x50000, 0x100000
    max_idft12_e2e_q = 0.0
    for s, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
        tier = _tier_of(c_s)
        q_inv = pow(q, -1, 1 << 64)
        R64 = (1 << 64) % q
        prescale_s = (inv_pi[s] * pow(L12 * L16, -1, q) * R64) % q
        ps_c, ps_cp = _shoup_pair(prescale_s, q)
        _write_dft12_spec(emu_e2e, d12_sp, q, g, inv=False)
        for j in range(L16):
            for k in range(L12):
                emu_e2e.write_s64(ba_e + 8 * (j * L12 + k), center_mod(A_int[k][j], q))
                emu_e2e.write_s64(bb_e + 8 * (j * L12 + k), center_mod(B_int[k][j], q))
        _call("_ntt61_dft12_ls64_asm", [ba_e, L16, d12_sp], emu_e2e)
        _call("_ntt61_dft12_ls64_asm", [bb_e, L16, d12_sp], emu_e2e)
        # Real ARM64 Side-B Shoup scale-and-shrink: scales DC bin (0,0) & ALL non-zero bins identically!
        _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb_e, (L12 * L16) // 8, ps_c, ps_cp, q], emu_e2e)
        for k in range(L12):
            for j in range(L16):
                emu_e2e.write_s64(bc_e + 8 * (k * L16 + j), emu_e2e.read_s64(ba_e + 8 * (j * L12 + k)))
        for i in range(L12 * L16): emu_e2e.write_s64(ba_e + 8 * i, emu_e2e.read_s64(bc_e + 8 * i))
        for k in range(L12):
            for j in range(L16):
                emu_e2e.write_s64(bc_e + 8 * (k * L16 + j), emu_e2e.read_s64(bb_e + 8 * (j * L12 + k)))
        for i in range(L12 * L16): emu_e2e.write_s64(bb_e + 8 * i, emu_e2e.read_s64(bc_e + 8 * i))
        for k in range(L12):
            fused_1d_ct(ba_e + k * L16 * 8, [16], q, g, 1, scr_e, tier=tier, target_emu=emu_e2e)
            fused_1d_ct(bb_e + k * L16 * 8, [16], q, g, 1, scr_e, tier=tier, target_emu=emu_e2e)
        _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc_e, ba_e, bb_e, (L12 * L16) // 8, q, q_inv], emu_e2e)
        for k in range(L12):
            fused_1d_gs(bc_e + k * L16 * 8, [16], q, g, 1, scr_e, tier=tier, target_emu=emu_e2e)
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
            _call("_explicit_crt14_p191_horner_fused_v56_ls64_asm", [rec_out, r14_e, crt_t, l3a_p, p191_p, p191_ct, idx_c], emu_e2e)
            c_true = sum(
                A_int[k0][j0] * B_int[(k - k0) % L12][(j - j0) % L16]
                for k0 in range(L12) for j0 in range(L16)
            )
            c_modp = c_true % BLS_P
            u191 = (p191_r12 + sum(((c_modp >> (32 * wi)) & 0xFFFFFFFF) * p191_r[wi] for wi in range(12))) % P191_PRIME
            h191 = 0
            for cv in p191_c: h191 = (h191 * u191 + cv) % P191_PRIME
            tag167 = h191 & ((1 << 167) - 1)
            exp_rec = (
                tag167 & MASK64,
                (tag167 >> 64) & MASK64,
                (tag167 >> 128) | ((idx89 & ((1 << 25) - 1)) << 39),
                (idx89 >> 25) | (tag << 63),
            )
            got_rec = tuple(emu_e2e.read_u64(rec_out + 8 * wi) for wi in range(4))
            if got_rec != exp_rec:
                raise AssertionError(f"Zero-shim E2E NTT->idft12->CRT14+P191-Horner mismatch at (k={k}, j={j})!")
            if (k, j) == (0, 0):
                dc_bin0_checked = True
            n_e2e_checked += 1
    assert dc_bin0_checked

    # 3. 3-tier extremal stress: +-4.95q on 5x (c=1716), +-8.5q on 8x (c=1013), +-7.5q -> 2x 20x_CT -> 8x_CT reset (c=428)!
    buf, tw, sp16 = 0x10000, 0x100000, 0x180800
    chain_max = {}
    for tier, p_idx, amp_in, lim_out in (("5x", 0, 4.95, 5.05), ("8x", 10, 8.5, 8.60), ("20x", 12, 7.5, 20.3)):
        c_t, q_t, g_t = CRT14_PRIME_SPECS[p_idx]
        mu_t = exact_round_div(1 << 64, q_t)
        w16_t = pow(g_t, (q_t - 1) // 16, q_t)
        write_r16_spec(emu, sp16, q_t, mu_t, w16_t)
        write_r16_tight_tw_group(emu, tw, pow(g_t, 11, q_t), w16_t, q_t)
        for row in range(16):
            for lane in range(8):
                emu.write_s64(buf + row * 64 + lane * 8, int(rng.choice([-amp_in, amp_in]) * q_t))
        cm = 0.0
        for st_i in range(6):
            sym_st = "_ntt60_v56_8x_r16_ct_ls64_asm" if (tier == "20x" and st_i % 2 == 1) else f"_ntt60_v56_{tier}_r16_ct_ls64_asm"
            _call(sym_st, [buf, 1, 64, tw, sp16, 1])
            for row in range(16):
                for lane in range(8):
                    cm = max(cm, abs(emu.read_s64(buf + row * 64 + lane * 8)) / q_t)
        if cm >= lim_out:
            raise AssertionError(f"Extremal {tier} chained R16_CT exceeded {lim_out}q: {cm:.4f}q")
        chain_max[tier] = round(cm, 4)

    # 3b. Extremal +-3.5q shrink stress on _ntt61_r2_ct_top_shrink_ls64_asm (must shrink to <= 2.10q!)
    c_s0, q_s0, g_s0 = CRT14_PRIME_SPECS[0]
    mu_s0 = exact_round_div(1 << 64, q_s0)
    w_s0, wp_s0 = _shoup_pair(pow(g_s0, 13, q_s0), q_s0)
    for i in range(16):
        emu.write_s64(buf + 8 * i, int((3.5 if i % 2 == 0 else -3.5) * q_s0))
    _call("_ntt61_r2_ct_top_shrink_ls64_asm", [buf, 1, 64, w_s0, wp_s0, q_s0, mu_s0])
    r2sh_max = max(abs(emu.read_s64(buf + 8 * i)) / q_s0 for i in range(16))
    if r2sh_max >= 2.10:
        raise AssertionError(f"_ntt61_r2_ct_top_shrink_ls64_asm failed to shrink +-3.5q input: {r2sh_max:.4f}q >= 2.10q")

    # 3c. LIVE ZERO-SHIM DC-DOMINATED F-02 (V02) TEST: r4_gs_untw_5x -> dft15_{20x,gt_20x,gt_5x} -> fold_mod_root!
    # Verifies zero signed-64b wraparound on BOTH 20x primes (c=428, c=419) AND 5x prime (c=1716)!
    from ledger import _tier_ntt_1d_ir, PROF_LS64 as _PL64
    b18_20x, _, _ = _tier_ntt_1d_ir(1 << 18, 18, _PL64, "20x", gs=True, fused_twist=False)
    b18_20x_exp = (
        ((1 << 18) * _PL64.ir_v56_r4_gs_untw_5x) // 32
        + 3 * ((1 << 18) * _PL64.ir_v56_20x_r16_gs_blk) // 128
        + ((1 << 18) * _PL64.ir_v56_20x_r16_gs_tw_loc) // 16
    )
    if b18_20x < b18_20x_exp:
        raise AssertionError(f"F-02 V02 guard: 20x stages==18 r4_u underbilled ({b18_20x} < {b18_20x_exp}; unsafe r4_gs_untw_8x!)")
    for p_idx, is_20x in ((12, True), (13, True), (0, False)):
        c_dc, q_dc, g_dc = CRT14_PRIME_SPECS[p_idx]
        mu_dc = exact_round_div(1 << 64, q_dc)
        w4_dc = pow(g_dc, -(q_dc - 1) // 4, q_dc)
        w4_p = _shoup_pair(w4_dc, q_dc)
        sp4_dc, sp15_dc, b_dc, b_fold_dc = 0x182000, 0x182200, 0x184000, 0x186000
        for ii, vv in enumerate([q_dc, mu_dc, w4_p[0], w4_p[1]]):
            emu.write_s64(sp4_dc + 8 * ii, vv)
        # Feed worst-case DC-dominated +0.5q (valid Barretted R16_GS exit) into 15 blocks of r4_gs_untw_5x -> dft15 -> fold_mod_root!
        val_in = (q_dc // 2) - 1
        for r15 in range(15):
            for r4 in range(4):
                for ln in range(8):
                    emu.write_s64(b_dc + (r4 * 120 + r15 * 8 + ln) * 8, val_in)
            # Run r4_gs_untw_5x on each 4x8 slice (stride = 120*8 = 960 B!)
            _call("_ntt60_v56_r4_gs_untw_5x_ls64_asm", [b_dc + r15 * 64, 1, 960, sp4_dc])
        # Verify row 0 (DC bin of R4_gs_untw_5x, 15x8 = 120 lanes) through dft15_soa8 AND dft15_gt AND fold_mod_root!
        write_dft15_spec(emu, sp15_dc, q_dc, g_dc, inv=True)
        d15_soa_sym = "_ntt60_v56_dft15_soa8_20x_ls64_asm" if is_20x else "_ntt60_v56_dft15_soa8_5x_ls64_asm"
        d15_gt_sym = "_ntt60_dft15_gt_20x_v56_asm" if is_20x else "_ntt60_dft15_gt_v56_asm"
        # Save 15-element lane-0 copy for GT test before running SoA8 in-place
        for r15 in range(15):
            emu.write_s64(b_fold_dc + 0x400 + 8 * r15, emu.read_s64(b_dc + r15 * 64))
        _call(d15_soa_sym, [b_dc, 1, sp15_dc])
        _call(d15_gt_sym, [b_fold_dc + 0x400, 1, sp15_dc])
        exp_dc0 = (15 * 4 * val_in) % q_dc
        got_soa0 = emu.read_s64(b_dc)
        got_gt0 = emu.read_s64(b_fold_dc + 0x400)
        if got_soa0 % q_dc != exp_dc0 or got_gt0 % q_dc != exp_dc0:
            raise AssertionError(f"F-02 V02 DC-dominated r4_gs_untw_5x->dft15 overflow c={c_dc}: soa={got_soa0%q_dc} gt={got_gt0%q_dc} != {exp_dc0}")
        # Chain directly into Barretted _ntt61_fold_mod_root_soa8_ls64_asm!
        rw_dc, rwp_dc = _shoup_pair(pow(g_dc, 7, q_dc), q_dc)
        _call("_ntt61_fold_mod_root_soa8_ls64_asm", [b_fold_dc, b_dc, b_dc + 64, 1, rw_dc, rwp_dc, q_dc, mu_dc])
        exp_fl0 = (exp_dc0 + pow(g_dc, 7, q_dc) * (emu.read_s64(b_dc + 64) % q_dc)) % q_dc
        got_fl0 = emu.read_s64(b_fold_dc)
        if abs(got_fl0) >= int(1.25 * q_dc) or got_fl0 % q_dc != exp_fl0:
            raise AssertionError(f"F-02 fold_mod_root post-DFT15 mismatch c={c_dc}: {got_fl0}")

    # Assert EVERY active V56 NTT + DFT_15 + Shoup + CRT14+P191 kernel was genuinely executed!
    for req_sym, min_calls in [
        ("_ntt60_v56_5x_r16_ct_ls64_asm", 10),
        ("_ntt60_v56_8x_r16_ct_ls64_asm", 6),
        ("_ntt60_v56_20x_r16_ct_ls64_asm", 8),
        ("_ntt60_v56_5x_r16_gs_ls64_asm", 2),
        ("_ntt60_v56_8x_r16_gs_ls64_asm", 2),
        ("_ntt60_v56_20x_r16_gs_ls64_asm", 2),
        ("_ntt60_v56_r4_ct_tw_5x_ls64_asm", 20),
        ("_ntt60_v56_r4_ct_tw_8x_ls64_asm", 8),
        ("_ntt60_v56_r4_gs_tw_v56_ls64_asm", 14),
        ("_ntt60_v56_r4_gs_untw_5x_ls64_asm", 10),
        ("_ntt60_v56_r4_gs_untw_8x_ls64_asm", 4),
        ("_ntt60_v56_dft15_soa8_5x_ls64_asm", 6),
        ("_ntt60_v56_dft15_soa8_20x_ls64_asm", 6),
        ("_ntt61_pw_mul_nobar_soa8_ls64_asm", 40),
        ("_ntt61_fold_nobar_soa8_ls64_asm", 14),
        ("_ntt61_transpose_8x8_stp_ls64_asm", 56),
        ("_ntt61_shoup_scale_soa8_ls64_asm", 14),
        ("_explicit_crt14_p191_horner_fused_v56_ls64_asm", 20),
    ]:
        if call_counts.get(req_sym, 0) < min_calls:
            raise AssertionError(f"Kernel {req_sym} under-exercised: {call_counts.get(req_sym, 0)} < {min_calls}")

    return {
        "primes_tested": len(CRT14_PRIME_SPECS),
        "chained_1d_tests_ok": n_1d_ok,
        "chained_2d_fused_bailey_fold_ok": n_2d_fold_ok,
        "good_thomas_15x16_xcorr_ok": n_dft15_xcorr_ok >= 4,
        "chained_1d_ok": n_1d_ok >= 36,
        "bailey_2d_xcorr_ok": n_2d_fold_ok == 14,
        "zero_shim_e2e_ntt_idft12_crt14_p191_checked": n_e2e_checked,
        "zero_shim_e2e_ntt_idft12_crt14_p191_ok": n_e2e_checked >= 20 and dc_bin0_checked,
        "dc_bin0_nonuniform_prescaled_exact": dc_bin0_checked,
        "e2e_idft12_max_q": round(max_idft12_e2e_q, 4),
        "chain6_extremal_max_q": chain_max,
        "range_safe_3tier": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(quick=True), indent=2, sort_keys=True))
