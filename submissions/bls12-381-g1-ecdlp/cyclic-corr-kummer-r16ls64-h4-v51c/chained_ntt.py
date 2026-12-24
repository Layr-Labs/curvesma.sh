#!/usr/bin/env python3
"""v51c Option-A TRUE contiguous zero-Python-shim end-to-end chained proof (100% self-contained).

Chains ALL billed v51c Option-A .s kernels directly in ONE shared ScalarArm64Emu buffer with:
  - ZERO hardcoded paths (co-located _HERE only),
  - ZERO Python center_mod / range-reduction shims between ANY two stages,
  - ZERO Python Fa * Fb pointwise multiply (always _ntt61_pw_mul_soa8_ls64_asm).

The only Python arithmetic on output data is the single final (2^64 / N) mod q readout
normalization (absorbed at 0 cost into Explicit-CRT14) and the independent schoolbook cyclic
convolution reference used for bit-exact verification.

Verification suites (all 14 CRT primes when run standalone or quick=False; 3 primes incl.
binding prime c=337 when quick=True):
  1. Static anti-tamper: verifies inline lane-x0 Barrett shrink is present at ENTRY of BOTH
     _ntt61_r{16,8}_ct_tw_local_ls64_asm (raw R16_CT_fast outputs up to +-2.923q) AND at EXIT
     of BOTH _ntt61_r{16,8}_gs_tw_local_ls64_asm (preserving (-0.26q, +1.26q) into R16_GS_fast).
  2. Contiguous zero-shim 1D Option-A cyclic convolution chains (56/56 exact across all 14 primes):
       - s=8  [16, 16]      (N=256):  R16_CT_fast -> R16_CT_tw_local -> pw_mul -> R16_GS_tw_local -> R16_GS_fast
       - s=9  [2, 16, 16]   (N=512):  R2_top_ct -> R16_CT_fast -> R16_CT_tw_local -> pw_mul -> R16_GS_tw_local -> R16_GS_fast -> R2_top_gs
       - s=10 zero-padded   (N=1024): pruned_copy + odd twist_soa8 + two [2,16,16] -> pw_mul -> [2,2,16,16] inv
       - s=11 [16, 16, 8]   (N=2048): R16_CT_fast -> R16_CT_fast -> R8_CT_tw_local -> pw_mul -> R8_GS_tw_local -> R16_GS_fast -> R16_GS_fast
  3. Contiguous zero-shim 2D Bailey 4-step cyclic convolution (16x16 N=256 and 32x32 N=1024)
     combining _ntt61_transpose_8x8_ls64_asm, Option-A 1D ([16] / [2,16]), standalone
     _ntt61_twist_soa8_ls64_asm Bailey diagonals, and _ntt61_pw_mul_soa8_ls64_asm.
  4. Adversarial range/overflow audits on BOTH CT_tw_local (inputs in [-2.923q, +2.923q]) and
     GS_tw_local (inputs in [-0.25q, +1.25q] -> outputs strictly in (-0.26q, +1.26q)).
"""
from __future__ import annotations

import os
import random
import re
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import CRT14_PRIME_SPECS, center_mod, exact_round_div
import arm64_kernel_audit as aka

_SYMS = aka._load_all_asm()
_fins, _flab = parse_and_audit_scalar_asm(os.path.join(_HERE, "ntt61_v51_r16fast_ls64.s"))
for _lb in _flab:
    if _lb.startswith("_") and _lb not in _SYMS:
        _SYMS[_lb] = (_fins, _flab)


def _run(emu, name, args):
    return aka._run(emu, _SYMS, name, args)


def _shoup_pair(v, q):
    c = center_mod(v, q)
    return c, exact_round_div(c << 64, q)


def _write_r16_fast_spec(emu, addr, q, mu, w16):
    exps = (4, 2, 6, 1, 3, 9)
    vals = [q, mu] + [x for e in exps for x in _shoup_pair(pow(w16, e, q), q)]
    for i, v in enumerate(vals):
        emu.write_s64(addr + 8 * i, v)


def _write_tw_pairs(emu, addr, vals, q):
    for i, v in enumerate(vals):
        w, wp = _shoup_pair(v, q)
        emu.write_s64(addr + 16 * i, w)
        emu.write_s64(addr + 16 * i + 8, wp)


def _schoolbook_cyclic_conv(a, b, q):
    N = len(a)
    return [sum(a[i] * b[(n - i) % N] for i in range(N)) % q for n in range(N)]


def _option_a_1d_fwd(emu, base_buf, radices, q, g, scr):
    """In-place Option-A Harvey CT-DIT (hi->lo) using ONLY billed v51c .s kernels (zero shims)."""
    N = 1
    for r in radices:
        N *= r
    mu = exact_round_div(1 << 64, q)
    w16 = pow(g, (q - 1) // 16, q)
    wN = pow(g, (q - 1) // N, q)

    sp_fast = scr
    sp_loc = scr + 0x1000
    tw_buf = scr + 0x2000
    _write_r16_fast_spec(emu, sp_fast, q, mu, w16)
    aka._write_r16_spec(emu, sp_loc, q, mu, w16)

    freqs = [0]
    B = 1
    max_into_bottom_q = 0.0

    for st_idx, R in enumerate(radices):
        M = N // (B * R)
        is_bottom = (st_idx == len(radices) - 1)
        w_BR = pow(wN, N // (B * R), q)

        if not is_bottom:
            new_freqs = []
            nb = M // 8
            stride = M * 8
            if R == 2:
                for b in range(B):
                    fb = freqs[b]
                    wv, wvp = _shoup_pair(pow(w_BR, fb, q), q)
                    blk_addr = base_buf + b * (2 * M) * 8
                    _run(emu, "_ntt61_r2_ct_top_soa8_ls64_asm", [blk_addr, nb, stride, wv, wvp, q, mu])
                    new_freqs.append(fb)
                    new_freqs.append(fb + B)
            elif R == 16:
                for b in range(B):
                    fb = freqs[b]
                    tws = [pow(w_BR, fb * j, q) for j in range(1, 16)]
                    _write_tw_pairs(emu, tw_buf, tws, q)
                    blk_addr = base_buf + b * (16 * M) * 8
                    _run(emu, "_ntt61_r16_ct_soa8_fast_ls64_asm", [blk_addr, nb, stride, tw_buf, sp_fast])
                    for p in range(16):
                        new_freqs.append(fb + B * (4 * (p % 4) + (p // 4)))
            else:
                raise ValueError(f"Unsupported non-bottom radix {R}")
            freqs = new_freqs
            B *= R
        else:
            for i in range(N):
                v = emu.read_s64(base_buf + 8 * i)
                max_into_bottom_q = max(max_into_bottom_q, abs(v) / q)
            tw_all = [pow(wN, freqs[b] * j, q) for b in range(B) for j in range(1, R)]
            _write_tw_pairs(emu, tw_buf, tw_all, q)
            nm = "_ntt61_r16_ct_tw_local_ls64_asm" if R == 16 else "_ntt61_r8_ct_tw_local_ls64_asm"
            _run(emu, nm, [base_buf, B, sp_loc, tw_buf])

    # Final output frequency index for each slot (used by 2D Bailey diagonal twist):
    R_bot = radices[-1]
    out_freqs = []
    for b, fb in enumerate(freqs):
        if R_bot == 16:
            for p in range(16):
                out_freqs.append(fb + B * (4 * (p % 4) + (p // 4)))
        else:
            for p in range(8):
                out_freqs.append(fb + B * (2 * (p % 4) + (p // 4)))
    return out_freqs, max_into_bottom_q


def _option_a_1d_inv(emu, base_buf, radices, q, g, scr):
    """In-place Option-A Harvey GS-DIF (lo->hi) using ONLY billed v51c .s kernels (zero shims)."""
    N = 1
    for r in radices:
        N *= r
    mu = exact_round_div(1 << 64, q)
    w16_inv = pow(g, -(q - 1) // 16, q)
    wN_inv = pow(g, -(q - 1) // N, q)

    sp_fast = scr
    sp_loc = scr + 0x1000
    tw_buf = scr + 0x2000
    _write_r16_fast_spec(emu, sp_fast, q, mu, w16_inv)
    aka._write_r16_spec(emu, sp_loc, q, mu, w16_inv)

    stage_freqs = [[0]]
    B = 1
    for R in radices[:-1]:
        new_f = []
        for fb in stage_freqs[-1]:
            if R == 2:
                new_f.extend([fb, fb + B])
            elif R == 16:
                for p in range(16):
                    new_f.append(fb + B * (4 * (p % 4) + (p // 4)))
        stage_freqs.append(new_f)
        B *= R

    gs_min_q, gs_max_q = 0.0, 0.0
    for st_idx in range(len(radices) - 1, -1, -1):
        R = radices[st_idx]
        freqs = stage_freqs[st_idx]
        B_cur = len(freqs)
        M = N // (B_cur * R)
        w_BR_inv = pow(wN_inv, N // (B_cur * R), q)

        if st_idx == len(radices) - 1:
            tw_all = [pow(wN_inv, freqs[b] * j, q) for b in range(B_cur) for j in range(1, R)]
            _write_tw_pairs(emu, tw_buf, tw_all, q)
            nm = "_ntt61_r16_gs_tw_local_ls64_asm" if R == 16 else "_ntt61_r8_gs_tw_local_ls64_asm"
            _run(emu, nm, [base_buf, B_cur, sp_loc, tw_buf])
            vals_q = [emu.read_s64(base_buf + 8 * i) / q for i in range(N)]
            gs_min_q = min(vals_q)
            gs_max_q = max(vals_q)
            if not (gs_min_q > -0.26 and gs_max_q < 1.26):
                raise AssertionError(f"GS_tw_local output out of (-0.26q,+1.26q): [{gs_min_q:.4f}q, {gs_max_q:.4f}q]")
        else:
            nb = M // 8
            stride = M * 8
            if R == 16:
                for b in range(B_cur):
                    fb = freqs[b]
                    tws = [pow(w_BR_inv, fb * j, q) for j in range(1, 16)]
                    _write_tw_pairs(emu, tw_buf, tws, q)
                    blk_addr = base_buf + b * (16 * M) * 8
                    _run(emu, "_ntt61_r16_gs_soa8_fast_ls64_asm", [blk_addr, nb, stride, tw_buf, sp_fast])
            elif R == 2:
                for b in range(B_cur):
                    fb = freqs[b]
                    wv, wvp = _shoup_pair(pow(w_BR_inv, fb, q), q)
                    blk_addr = base_buf + b * (2 * M) * 8
                    _run(emu, "_ntt61_r2_gs_top_soa8_ls64_asm", [blk_addr, nb, stride, wv, wvp, q, mu])
    return gs_min_q, gs_max_q


def _native_transpose_rect(emu, dst, src, rows, cols):
    """Transpose rows x cols (multiples of 8) using ONLY _ntt61_transpose_8x8_ls64_asm."""
    for rb in range(rows // 8):
        _run(emu, "_ntt61_transpose_8x8_ls64_asm", [
            dst + rb * 64,
            src + rb * 8 * cols * 8,
            rows * 8,
            cols * 8,
            cols // 8,
        ])


def _bailey_2d_option_a_conv(emu, buf_a, buf_b, buf_c, buf_tmp, scr, N1, N2, q, g):
    """True contiguous zero-shim 2D Bailey N1 x N2 cyclic convolution using ONLY Option-A kernels:
    transpose_8x8 -> Option-A 1D(N1) -> transpose_8x8 -> standalone twist_soa8 -> Option-A 1D(N2)
    -> pw_mul -> Option-A 1D(N2) inv -> standalone inv twist_soa8 -> transpose_8x8 -> Option-A 1D(N1) inv -> transpose_8x8."""
    N = N1 * N2
    mu = exact_round_div(1 << 64, q)
    q_inv = pow(q, -1, 1 << 64)
    wN = pow(g, (q - 1) // N, q)
    wN_inv = pow(wN, -1, q)
    R64 = (1 << 64) % q
    tw_init = scr + 0x40000
    rads1 = [16] if N1 == 16 else [2, 16]
    rads2 = [16] if N2 == 16 else [2, 16]

    k1_freqs = None
    for buf in (buf_a, buf_b):
        # 1. Transpose N1 x N2 -> N2 x N1 (columns contiguous)
        _native_transpose_rect(emu, buf_tmp, buf, N1, N2)
        # 2. Option-A 1D(N1) CT-DIT on each of the N2 columns
        for c in range(N2):
            f1, _ = _option_a_1d_fwd(emu, buf_tmp + c * N1 * 8, rads1, q, g, scr)
            if k1_freqs is None:
                k1_freqs = f1
        # 3. Transpose N2 x N1 -> N1 x N2 (rows contiguous)
        _native_transpose_rect(emu, buf, buf_tmp, N2, N1)
        # 4. Standalone Bailey diagonal twist wN^(k1_true * c) via _ntt61_twist_soa8_ls64_asm
        for p in range(N1):
            k1 = k1_freqs[p]
            st_w, st_wp = _shoup_pair(pow(wN, 8 * k1, q), q)
            for j in range(8):
                emu.write_s64(tw_init + 8 * j, center_mod(pow(wN, k1 * j, q) * R64 % q, q))
            _run(emu, "_ntt61_twist_soa8_ls64_asm", [buf + p * N2 * 8, N2 // 8, tw_init, st_w, st_wp, q, q_inv, mu])
        # 5. Option-A 1D(N2) CT-DIT on each of the N1 rows
        for p in range(N1):
            _option_a_1d_fwd(emu, buf + p * N2 * 8, rads2, q, g, scr)

    # 6. Pointwise multiply via _ntt61_pw_mul_soa8_ls64_asm
    _run(emu, "_ntt61_pw_mul_soa8_ls64_asm", [buf_c, buf_a, buf_b, N // 8, q, q_inv, mu])

    # 7. Inverse 2D Bailey (exact reverse, zero shims)
    for p in range(N1):
        _option_a_1d_inv(emu, buf_c + p * N2 * 8, rads2, q, g, scr)
    for p in range(N1):
        k1 = k1_freqs[p]
        st_w, st_wp = _shoup_pair(pow(wN_inv, 8 * k1, q), q)
        for j in range(8):
            emu.write_s64(tw_init + 8 * j, center_mod(pow(wN_inv, k1 * j, q) * R64 % q, q))
        _run(emu, "_ntt61_twist_soa8_ls64_asm", [buf_c + p * N2 * 8, N2 // 8, tw_init, st_w, st_wp, q, q_inv, mu])
    _native_transpose_rect(emu, buf_tmp, buf_c, N1, N2)
    for c in range(N2):
        _option_a_1d_inv(emu, buf_tmp + c * N1 * 8, rads1, q, g, scr)
    _native_transpose_rect(emu, buf_c, buf_tmp, N2, N1)


def _static_x0_shrink_present():
    """Static anti-tamper: verify BOTH CT entry x0 Barrett shrink (for raw R16_CT_fast outputs
    up to +-2.923q) AND GS exit x0 Barrett shrink (for (-0.26q, +1.26q) into R16_GS_fast) are
    present verbatim in ntt61_tw_local_ls64.s."""
    src = open(os.path.join(_HERE, "ntt61_tw_local_ls64.s"), encoding="utf-8").read()
    pat_ct_r16 = re.compile(r"ld64b\s+x8,\[x23\]\s*\n\s*smulh\s+x16,x0,x27\s*\n\s*msub\s+x0,x16,x28,x0")
    pat_ct_r8 = re.compile(r"ld64b\s+x0,\[x24\]\s*\n\s*smulh\s+x16,x0,x27\s*\n\s*msub\s+x0,x16,x28,x0")
    pat_gs = re.compile(r"smulh\s+x16,x0,x27\s*\n\s*msub\s+x0,x16,x28,x0\s*\n\s*st64b\s+x0,\[x2[34]\]")
    for lbl, pat, why in (
        ("_ntt61_r16_ct_tw_local_ls64_asm", pat_ct_r16, "CT entry lane-x0 Barrett shrink after ld64b"),
        ("_ntt61_r8_ct_tw_local_ls64_asm", pat_ct_r8, "CT entry lane-x0 Barrett shrink after ld64b"),
        ("_ntt61_r16_gs_tw_local_ls64_asm", pat_gs, "GS exit lane-x0 Barrett shrink before st64b"),
        ("_ntt61_r8_gs_tw_local_ls64_asm", pat_gs, "GS exit lane-x0 Barrett shrink before st64b"),
    ):
        body = src.split(lbl + ":", 1)[1].split("_ret:", 1)[0]
        if not pat.search(body):
            raise AssertionError(f"{lbl} missing {why}")
    return True


def _run_1d_chains(primes):
    """Contiguous zero-shim Option-A 1D chains: s=8 [16,16], s=9 [2,16,16], s=10 zero-padded, s=11 [16,16,8]."""
    emu = ScalarArm64Emu(16 << 20)
    BUF_A, BUF_B, BUF_C, SCR = 0x100000, 0x200000, 0x300000, 0x400000
    configs = (
        ("s8_16_16", [16, 16], False),
        ("s9_2_16_16", [2, 16, 16], False),
        ("s10_zeropad", [2, 2, 16, 16], True),
        ("s11_16_16_8", [16, 16, 8], False),
    )
    summary = {}
    worst_into_ct = 0.0
    worst_gs_abs = 0.0
    total_exact = 0
    total_cases = 0

    for cname, radices, zeropad in configs:
        N = 1
        for r in radices:
            N *= r
        passed = 0
        for pi, (q, g) in enumerate(primes):
            mu = exact_round_div(1 << 64, q)
            q_inv = pow(q, -1, 1 << 64)
            rng = random.Random(0xC4A1 + N + pi)
            if zeropad:
                a = [center_mod(rng.randrange(q), q) for _ in range(N // 2)] + [0] * (N // 2)
                b = [center_mod(rng.randrange(q), q) for _ in range(N // 2)] + [0] * (N // 2)
            else:
                a = [center_mod(rng.randrange(q), q) for _ in range(N)]
                b = [center_mod(rng.randrange(q), q) for _ in range(N)]
            for i in range(N):
                emu.write_s64(BUF_A + 8 * i, a[i])
                emu.write_s64(BUF_B + 8 * i, b[i])

            if not zeropad:
                _, m_a = _option_a_1d_fwd(emu, BUF_A, radices, q, g, SCR)
                _, m_b = _option_a_1d_fwd(emu, BUF_B, radices, q, g, SCR)
                worst_into_ct = max(worst_into_ct, m_a, m_b)
            else:
                wN = pow(g, (q - 1) // N, q)
                half = N // 2
                tw_init = SCR + 0x80000
                R64 = (1 << 64) % q
                st_w, st_wp = _shoup_pair(pow(wN, 8, q), q)
                for buf in (BUF_A, BUF_B):
                    _run(emu, "_ntt61_pruned_copy_soa8_ls64_asm", [buf + 8 * half, buf, half // 8])
                    for j in range(8):
                        emu.write_s64(tw_init + 8 * j, center_mod(pow(wN, j, q) * R64 % q, q))
                    _run(emu, "_ntt61_twist_soa8_ls64_asm", [buf + 8 * half, half // 8, tw_init, st_w, st_wp, q, q_inv, mu])
                    _, m1 = _option_a_1d_fwd(emu, buf, [2, 16, 16], q, g, SCR)
                    _, m2 = _option_a_1d_fwd(emu, buf + 8 * half, [2, 16, 16], q, g, SCR)
                    worst_into_ct = max(worst_into_ct, m1, m2)

            _run(emu, "_ntt61_pw_mul_soa8_ls64_asm", [BUF_C, BUF_A, BUF_B, N // 8, q, q_inv, mu])
            gmin, gmax = _option_a_1d_inv(emu, BUF_C, radices, q, g, SCR)
            worst_gs_abs = max(worst_gs_abs, abs(gmin), abs(gmax))

            scale = (1 << 64) * pow(N, -1, q) % q
            got = [(emu.read_s64(BUF_C + 8 * i) * scale) % q for i in range(N)]
            ref = _schoolbook_cyclic_conv(a, b, q)
            if got != ref:
                raise AssertionError(f"Option-A zero-shim 1D chain {cname} (N={N}) mismatch on prime q={q}")
            passed += 1
            total_exact += 1
            total_cases += 1
        summary[cname] = f"{passed}/{len(primes)}"
    return total_exact == total_cases, total_exact, total_cases, summary, round(worst_into_ct, 4), round(worst_gs_abs, 4)


def _run_2d_bailey_chains(primes):
    """Contiguous zero-shim 2D Bailey 16x16 (N=256) and 32x32 (N=1024) using standalone twist_soa8."""
    emu = ScalarArm64Emu(16 << 20)
    BUF_A, BUF_B, BUF_C, BUF_T, SCR = 0x100000, 0x200000, 0x300000, 0x400000, 0x500000
    passed = 0
    total = 0
    for N1, N2 in ((16, 16), (32, 32)):
        N = N1 * N2
        for pi, (q, g) in enumerate(primes):
            rng = random.Random(0xB2D0 + N + pi)
            a = [center_mod(rng.randrange(q), q) for _ in range(N)]
            b = [center_mod(rng.randrange(q), q) for _ in range(N)]
            for i in range(N):
                emu.write_s64(BUF_A + 8 * i, a[i])
                emu.write_s64(BUF_B + 8 * i, b[i])
            _bailey_2d_option_a_conv(emu, BUF_A, BUF_B, BUF_C, BUF_T, SCR, N1, N2, q, g)
            scale = (1 << 64) * pow(N, -1, q) % q
            got = [(emu.read_s64(BUF_C + 8 * i) * scale) % q for i in range(N)]
            ref = _schoolbook_cyclic_conv(a, b, q)
            if got != ref:
                raise AssertionError(f"Option-A 2D Bailey {N1}x{N2} mismatch on prime q={q}")
            passed += 1
            total += 1
    return passed == total, passed, total


def _run_adversarial_tw_local(primes, trials_per_prime):
    """Adversarial [-2.923q, +2.923q] CT_tw_local and [-0.25q, +1.25q] GS_tw_local range/overflow audit."""
    emu = ScalarArm64Emu(2 << 20)
    A, B, SP, TW = 0x40000, 0x50000, 0x80000, 0xC0000
    worst_ct_out = 0.0
    worst_gs_out = 0.0
    ct_trials_total = 0
    gs_trials_total = 0

    for R, ct_nm, gs_nm, npair in (
        (16, "_ntt61_r16_ct_tw_local_ls64_asm", "_ntt61_r16_gs_tw_local_ls64_asm", 15),
        (8, "_ntt61_r8_ct_tw_local_ls64_asm", "_ntt61_r8_gs_tw_local_ls64_asm", 7),
    ):
        for pi, (q, g) in enumerate(primes):
            mu = exact_round_div(1 << 64, q)
            w16 = pow(g, (q - 1) // 16, q)
            # CT adversarial [-2.923q, +2.923q]
            aka._write_r16_spec(emu, SP, q, mu, w16)
            lim = int(2.923 * q)
            rng = random.Random(0xAD7 + R + pi)
            for tr in range(trials_per_prime):
                if tr == 0:
                    xs = [-lim] * R
                elif tr == 1:
                    xs = [lim] * R
                elif tr == 2:
                    xs = [-lim if i % 2 == 0 else lim for i in range(R)]
                else:
                    xs = [rng.choice([-lim, lim, -int(2.9 * q), int(2.9 * q), -int(2.5 * q), int(2.5 * q), rng.randint(-lim, lim)]) for _ in range(R)]
                tws = [pow(g, rng.randrange(q - 1), q) for _ in range(npair)]
                _write_tw_pairs(emu, TW, tws, q)
                for i, v in enumerate(xs):
                    emu.write_s64(A + 8 * i, v)
                    emu.write_s64(B + 8 * i, center_mod(v, q))
                _run(emu, ct_nm, [A, 1, SP, TW])
                _run(emu, ct_nm, [B, 1, SP, TW])
                for i in range(R):
                    gv = emu.read_s64(A + 8 * i)
                    rv = emu.read_s64(B + 8 * i)
                    worst_ct_out = max(worst_ct_out, abs(gv) / q)
                    if abs(gv) >= 3.0 * q or (gv - rv) % q != 0:
                        raise AssertionError(f"{ct_nm} overflow/mismatch on [-2.923q,+2.923q] q={q} tr={tr} lane={i}")
                ct_trials_total += 1
            # GS adversarial [-0.25q, +1.25q] -> (-0.26q, +1.26q)
            aka._write_r16_spec(emu, SP, q, mu, pow(w16, -1, q))
            lo, hi = -(25 * q) // 100, (125 * q) // 100
            for tr in range(trials_per_prime):
                if tr == 0:
                    xs = [hi] * R
                elif tr == 1:
                    xs = [lo] * R
                elif tr == 2:
                    xs = [hi if i % 2 == 0 else lo for i in range(R)]
                else:
                    xs = [rng.choice([lo, hi, 0, q, q - 1, -q // 4, rng.randint(lo, hi)]) for _ in range(R)]
                tws = [pow(g, rng.randrange(q - 1), q) for _ in range(npair)]
                _write_tw_pairs(emu, TW, tws, q)
                for i, v in enumerate(xs):
                    emu.write_s64(A + 8 * i, v)
                    emu.write_s64(B + 8 * i, center_mod(v, q))
                _run(emu, gs_nm, [A, 1, SP, TW])
                _run(emu, gs_nm, [B, 1, SP, TW])
                for i in range(R):
                    gv = emu.read_s64(A + 8 * i)
                    rv = emu.read_s64(B + 8 * i)
                    worst_gs_out = max(worst_gs_out, abs(gv) / q)
                    if not (-0.26 * q < gv < 1.26 * q) or (gv - rv) % q != 0:
                        raise AssertionError(f"{gs_nm} range/mismatch q={q} tr={tr} lane={i} val={gv/q:.4f}q")
                gs_trials_total += 1
    return True, ct_trials_total, gs_trials_total, round(worst_ct_out, 4), round(worst_gs_out, 4)


def run(quick=True):
    """Run full contiguous zero-shim Option-A NTT verification suite."""
    x0_shrink_ok = _static_x0_shrink_present()
    allp = [(q, g) for (_c, q, g) in CRT14_PRIME_SPECS]
    primes = allp[:3] if quick else allp
    trials = 10 if quick else 200

    ok_1d, exact_1d, total_1d, summary_1d, max_in_ct, max_gs_1d = _run_1d_chains(primes)
    ok_2d, exact_2d, total_2d = _run_2d_bailey_chains(primes)
    adv_ok, ct_trials, gs_trials, worst_ct_out, worst_gs_out = _run_adversarial_tw_local(primes, trials)
    peak_gs = max(max_gs_1d, worst_gs_out)

    res = {
        "self_contained": True,
        "zero_python_shim": True,
        "x0_shrink_ct_entry_and_gs_exit_present": x0_shrink_ok,
        "option_a_1d_zero_shim_exact": f"{exact_1d}/{total_1d}",
        "option_a_1d_chains": summary_1d,
        "option_a_2d_bailey_exact": f"{exact_2d}/{total_2d}",
        "adversarial_ct_tw_local_trials": ct_trials,
        "adversarial_gs_tw_local_trials": gs_trials,
        "adversarial_ct_tw_local_max_out_q": worst_ct_out,
        "adversarial_gs_tw_local_max_out_q": worst_gs_out,
        "max_into_ct_tw_local_q": max_in_ct,
        "n_primes": len(primes),
        # compat keys for evidence.py:
        "chained_1d_ok": bool(ok_1d and adv_ok and x0_shrink_ok),
        "bailey_2d_xcorr_ok": bool(ok_2d),
        "inter_stage_peak_q": round(peak_gs, 4),
        "range_safe_lt_2_1q": bool(peak_gs < 1.26 and worst_ct_out < 2.1),
    }
    assert res["chained_1d_ok"] and res["bailey_2d_xcorr_ok"] and res["range_safe_lt_2_1q"]
    return res


if __name__ == "__main__":
    import json
    r = run(quick="--quick" in sys.argv)
    print(json.dumps(r, indent=2, sort_keys=True))
