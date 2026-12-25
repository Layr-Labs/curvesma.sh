"""Self-contained static ISA, call-inclusive structural prologue, 42+ stage deterministic
amplitude fixed-point proof (including explicit dft12, r2_ct_untw, fold_mod_root, and idft12
for BOTH 5x-headroom and 8.64x-headroom primes), 0-ULP cold twiddle builder, RED384 & Fused
CRT14 + 12x32b Bank-0 r_12-offset P167 + direct F_{P167} degree-5 k=6-wise Horner (< 2^48 B/node
VA-checked), Side-B Shoup scale-and-shrink _ntt61_shoup_scale_soa8_ls64_asm, V55-LEAF Granger-Scott
cyclotomic squaring, S3-V54 5-pt Toom-3 comb multiply + 1024B scatter, and 8.64x-headroom R16
(+-8.5q stress) auditor for bls-v55b-stacked (28 v54+v55b symbols across 9 .s files).
Pure Python 3 stdlib, zero external dependencies, 7-bit ASCII.
"""
from __future__ import annotations

import os
import random
import re
import sys
from typing import Dict, List, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import CRT14_PRIME_SPECS, center_mod, exact_round_div
from curves_bls12 import CURVES, Fp2, Fp12
from ledger import (
    PROF_LS64,
    PROF_V80_SOA4,
    RED384_BANK_ROWS,
    RED384_BYTES_NODE,
    RED384_TOTAL_ROWS,
    V54_FUSED_TW_BYTES_NODE,
    V54_FUSED_TW_PAIRS_NODE,
    V55_P167_TBL_BYTES_NODE,
    V55_P167_TBL_ROWS_NODE,
)
from ledger_prob import BLS_P, HEADLINE_D, P167_PRIME, V55_HIGH8X_CS

MASK64 = (1 << 64) - 1
VA_LIMIT = 1 << 48
RED384_VA_BASE = 0xC000_0000_0000
CRT_P167_VA_BASE = 0x2000_0000_0000

V55_ASM_FILES = (
    "ntt60_5x_r16_ct_ls64.s",
    "ntt60_5x_r16_gs_ls64.s",
    "ntt60_5x_local_twgen_ls64.s",
    "fp381_red384_lazy12_ls64.s",
    "fp6_toom3_comb_v54_ls64.s",
    "fp12_cyclo_sqr_v55_ls64.s",
    "crt14_p167_fused_v55_ls64.s",
    "ntt60_8x_r16_ct_v55_ls64.s",
    "ntt60_8x_r16_gs_v55_ls64.s",
)


def _shoup_pair(v: int, q: int) -> Tuple[int, int]:
    c = center_mod(v, q)
    return c, exact_round_div(c << 64, q)


def _wu(emu: ScalarArm64Emu, addr: int, val: int, n_limbs: int = 6) -> None:
    for i in range(n_limbs):
        emu.write_u64(addr + 8 * i, (val >> (64 * i)) & MASK64)


def _ru(emu: ScalarArm64Emu, addr: int, n_limbs: int = 6) -> int:
    acc = 0
    for i in range(n_limbs):
        acc |= emu.read_u64(addr + 8 * i) << (64 * i)
    return acc


def write_r16_spec(emu: ScalarArm64Emu, addr: int, q: int, mu: int, w16: int) -> None:
    exps = (4, 2, 6, 1, 3, 9)
    vals = [q, mu] + [x for e in exps for x in _shoup_pair(pow(w16, e, q), q)]
    for i, v in enumerate(vals):
        emu.write_s64(addr + 8 * i, v)


def write_r8_wino_spec(emu: ScalarArm64Emu, addr: int, q: int, mu: int, w8: int) -> None:
    inv2 = (q + 1) // 2
    w4 = pow(w8, 2, q)
    w8_3 = pow(w8, 3, q)
    c_plus = ((w8 + w8_3) * inv2) % q
    c_minus = ((w8 - w8_3) * inv2) % q
    vals = [q, mu] + list(_shoup_pair(w4, q)) + list(_shoup_pair(c_plus, q)) + list(_shoup_pair(c_minus, q))
    for i, v in enumerate(vals):
        emu.write_s64(addr + 8 * i, v)


def write_r16_tight_tw_group(emu: ScalarArm64Emu, addr: int, w_base: int, w16: int, q: int) -> None:
    vals = [pow(w_base, 4, q), pow(w_base, 8, q), pow(w_base, 12, q)]
    for k2 in range(4):
        for c in (1, 2, 3):
            vals.append((pow(w_base, c, q) * pow(w16, c * k2, q)) % q)
    for i, v in enumerate(vals):
        w, wp = _shoup_pair(v, q)
        emu.write_s64(addr + 16 * i, w)
        emu.write_s64(addr + 16 * i + 8, wp)


class Red384PrivateRamEmu(ScalarArm64Emu):
    """Strict < 2^48 B/node private-RAM emulator for 12x32b RED384 tables."""

    def __init__(self, mem_bytes: int = 2 << 20) -> None:
        super().__init__(mem_bytes=mem_bytes)
        self.ptrs: List[int] = []
        self.spans: List[Tuple[int, int, int]] = []
        cur = RED384_VA_BASE
        for k, rows in enumerate(RED384_BANK_ROWS):
            self.ptrs.append(cur)
            sz = rows * 64
            self.spans.append((cur, sz, k))
            cur += sz
        self.end_va = cur
        if self.end_va >= VA_LIMIT:
            raise AssertionError(f"RED384 VA overflow: 0x{self.end_va:x} >= 2^48")
        self.priv_reads = 0

    def read_u64(self, addr: int) -> int:
        if addr < 0 or addr >= VA_LIMIT:
            raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x} outside [0, 2^48)")
        if addr + 8 <= len(self.mem):
            return int.from_bytes(self.mem[addr: addr + 8], "little")
        if RED384_VA_BASE <= addr < self.end_va:
            for base, sz, k in self.spans:
                if base <= addr < base + sz:
                    off = addr - base
                    row = off >> 6
                    limb = (off & 63) >> 3
                    self.priv_reads += 1
                    if limb >= 6:
                        return 0
                    val = (row << (384 + 32 * k)) % BLS_P
                    return (val >> (64 * limb)) & MASK64
            raise IndexError(f"RED384 OOB 0x{addr:x}")
        raise IndexError(f"read_u64 OOB 0x{addr:x}")


class FusedCrtP167PrivateRamEmu(ScalarArm64Emu):
    """Strict < 2^48 B/node private-RAM emulator serving BOTH L3a (2x31b CRT14) AND 12x32b P167 tables,
    with uniform non-zero Bank-0 offset r_12 in F_{P167} folded into T_0[row] = (r_12 + row * r_0) mod P167."""

    def __init__(
        self,
        primes: List[int],
        pi_s_modp: List[int],
        p167_r: List[int],
        p167_r12: int,
        mem_bytes: int = 4 << 20,
    ) -> None:
        super().__init__(mem_bytes=mem_bytes)
        if not (0 < p167_r12 < P167_PRIME):
            raise AssertionError(f"P167 Bank-0 offset r_12 must lie in (0, P167_PRIME), got {p167_r12}")
        self.l3a_ptrs: List[int] = []
        self.l3a_spans: List[Tuple[int, int, int, int]] = []
        self.p167_ptrs: List[int] = []
        self.p167_spans: List[Tuple[int, int, int]] = []
        self.primes = primes
        self.pi_s_modp = pi_s_modp
        self.p167_r = p167_r
        self.p167_r12 = p167_r12
        self.priv_reads = 0

        cur = CRT_P167_VA_BASE
        for s, q in enumerate(primes):
            sz_lo = (1 << 31) * 64
            self.l3a_ptrs.append(cur)
            self.l3a_spans.append((cur, sz_lo, s, 0))
            cur += sz_lo
            n_hi = (q + (1 << 31) - 1) // (1 << 31)
            sz_hi = n_hi * 64
            self.l3a_ptrs.append(cur)
            self.l3a_spans.append((cur, sz_hi, s, 1))
            cur += sz_hi
        for k in range(12):
            sz = (1 << 32) * 32
            self.p167_ptrs.append(cur)
            self.p167_spans.append((cur, sz, k))
            cur += sz
        self.end_va = cur
        if self.end_va >= VA_LIMIT:
            raise AssertionError(f"CRT+P167 VA overflow: 0x{self.end_va:x} >= 2^48")

    def read_u64(self, addr: int) -> int:
        if addr < 0 or addr >= VA_LIMIT:
            raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x} outside [0, 2^48)")
        if addr + 8 <= len(self.mem):
            return int.from_bytes(self.mem[addr: addr + 8], "little")
        for base, sz, s, is_hi in self.l3a_spans:
            if base <= addr < base + sz:
                off = addr - base
                row = off >> 6
                limb = (off & 63) >> 3
                self.priv_reads += 1
                if limb >= 6:
                    return 0
                if is_hi == 0:
                    half_q = self.primes[s] >> 1
                    val = ((row - half_q) * self.pi_s_modp[s]) % BLS_P
                else:
                    val = ((row << 31) * self.pi_s_modp[s]) % BLS_P
                return (val >> (64 * limb)) & MASK64
        for base, sz, k in self.p167_spans:
            if base <= addr < base + sz:
                off = addr - base
                row = off >> 5
                limb = (off & 31) >> 3
                self.priv_reads += 1
                if limb >= 3:
                    return 0
                val = ((self.p167_r12 if k == 0 else 0) + row * self.p167_r[k]) % P167_PRIME
                return (val >> (64 * limb)) & MASK64
        raise IndexError(f"read_u64 OOB 0x{addr:x}")


def _audit_static_isa(path: str) -> Tuple[List, Dict[str, int]]:
    insns, labels = parse_and_audit_scalar_asm(path)
    raw = open(path, "r", encoding="ascii").read()
    for line in raw.splitlines():
        code = re.sub(r"(//|;).*", "", line)
        if re.search(r"\b[xw]18\b", code):
            raise AssertionError(f"Forbidden x18/w18 register in {os.path.basename(path)}: {line!r}")
    for mnem, ops, _ in insns:
        if mnem in ("ld64b", "st64b"):
            rt = int(ops[0][1:])
            if rt not in (0, 8):
                raise AssertionError(f"{mnem} Rt must be x0 or x8, got {ops[0]} in {path}")
    return insns, labels


def load_v55_syms(base_dir: str | None = None) -> Dict[str, Tuple[List, Dict[str, int]]]:
    here = base_dir or _HERE
    syms: Dict[str, Tuple[List, Dict[str, int]]] = {}
    for fn in V55_ASM_FILES:
        insns, labels = _audit_static_isa(os.path.join(here, fn))
        for lb in labels:
            if fn == "crt14_p167_fused_v55_ls64.s" and lb == "_explicit_crt14_modp_ls64_asm":
                continue
            if lb.startswith("_"):
                if lb in syms:
                    raise AssertionError(f"Duplicate v55 symbol {lb}")
                syms[lb] = (insns, labels)
    return syms


def _prove_tier_42stage_bounds(q_s: int, is_8x: bool) -> Dict:
    """100% deterministic worst-case interval-arithmetic proof across ALL 42+ forward, pointwise,
    and inverse NTT stages INCLUDING explicit dft12, r2_ct_untw, r2_ct_shr, fold_mod_root, and idft12
    steps (closing v54 minor m4!), plus CRT14 Barrett-entry range verification."""
    H = (1 << 63) / q_s
    min_H = 8.60 if is_8x else 5.05
    if H <= min_H:
        raise AssertionError(f"Headroom violated (is_8x={is_8x}): {H:.6f} <= {min_H}")

    def bar_iv(iv: Tuple[float, float]) -> Tuple[float, float]:
        B = max(abs(iv[0]), abs(iv[1]))
        if B >= H:
            raise AssertionError(f"Deterministic Barrett overflow: {B:.5f}q >= {H:.5f}q")
        eps = 0.5 * B * q_s / (1 << 64)
        return (-eps, 1.0 + eps)

    def sh_iv(iv: Tuple[float, float]) -> Tuple[float, float]:
        B = max(abs(iv[0]), abs(iv[1]))
        if B >= H:
            raise AssertionError(f"Deterministic Shoup overflow: {B:.5f}q >= {H:.5f}q")
        eps = 0.5 * B * q_s / (1 << 64)
        return (-eps, 1.0 + eps)

    def add_iv(a, b): return (a[0] + b[0], a[1] + b[1])
    def sub_iv(a, b): return (a[0] - b[1], a[1] - b[0])
    def uni_iv(ivs): return (min(x[0] for x in ivs), max(x[1] for x in ivs))
    def mx(ivs): return max(max(abs(a), abs(b)) for a, b in ivs)

    def dft12_step(in_iv):
        s_bc = add_iv(in_iv, in_iv)
        d_bc = sub_iv(in_iv, in_iv)
        x19 = add_iv(in_iv, s_bc)
        x16 = add_iv(in_iv, sh_iv(s_bc))
        x17 = sh_iv(d_bc)
        b3 = uni_iv([bar_iv(x19), bar_iv(add_iv(x16, x17)), bar_iv(sub_iv(x16, x17))])
        t0 = (add_iv(b3, b3)[0] - 1.0, add_iv(b3, b3)[1] - 1.0)
        t1 = sub_iv(b3, b3)
        t2 = (add_iv(b3, b3)[0] - 1.0, add_iv(b3, b3)[1] - 1.0)
        t3_in = sub_iv(b3, b3)
        t3 = sh_iv(t3_in)
        outs = [add_iv(t0, t2), sub_iv(t0, t2), add_iv(t1, t3), sub_iv(t1, t3)]
        pk = mx([in_iv, s_bc, d_bc, x19, x16, x17, b3, t0, t1, t2, t3_in, t3] + outs)
        if pk >= H:
            raise AssertionError(f"dft12/idft12 overflow {pk:.5f}q >= {H:.5f}q")
        return pk, uni_iv(outs)

    def fold_mod_root_step(in_iv):
        hi_s = sh_iv(in_iv)
        sm = add_iv(in_iv, hi_s)
        out = bar_iv(sm)
        pk = mx([in_iv, hi_s, sm, out])
        if pk >= H:
            raise AssertionError(f"fold_mod_root overflow {pk:.5f}q >= {H:.5f}q")
        return pk, out

    def r2_ct_untw_step(in_iv):
        y0, y1 = add_iv(in_iv, in_iv), sub_iv(in_iv, in_iv)
        pk = mx([in_iv, y0, y1])
        if pk >= H:
            raise AssertionError(f"r2_ct_untw overflow {pk:.5f}q >= {H:.5f}q")
        return pk, uni_iv([y0, y1])

    def r2_ct_shr_step(in_iv):
        a0, a1 = bar_iv(in_iv), sh_iv(in_iv)
        y0, y1 = add_iv(a0, a1), sub_iv(a0, a1)
        return mx([a0, a1, y0, y1]), uni_iv([y0, y1])

    def r4_gen(iv0, iv123):
        t0, t1 = add_iv(iv0, iv123), sub_iv(iv0, iv123)
        t2, t3_in = add_iv(iv123, iv123), sub_iv(iv123, iv123)
        t3 = sh_iv(t3_in)
        ys = [add_iv(t0, t2), sub_iv(t0, t2), add_iv(t1, t3), sub_iv(t1, t3)]
        pk = mx([iv0, iv123, t0, t1, t2, t3_in, t3] + ys)
        if pk >= H:
            raise AssertionError(f"r4 overflow {pk:.5f}q >= {H:.5f}q")
        return pk, uni_iv(ys)

    def r16_ct(in_iv):
        pk1, ya = r4_gen(bar_iv(in_iv), sh_iv(in_iv))
        b0 = ya if is_8x else bar_iv(ya)
        pk2, out = r4_gen(b0, sh_iv(ya))
        return max(pk1, pk2), out

    def r16_gs(in_iv):
        pk1, ya = r4_gen(in_iv, in_iv)
        b0 = ya if is_8x else bar_iv(ya)
        pk2, yb = r4_gen(b0, sh_iv(ya))
        out = uni_iv([bar_iv(yb), sh_iv(yb)])
        return max(pk1, pk2, mx([out])), out

    def r8_ct(in_iv):
        a0 = uni_iv([bar_iv(in_iv), sh_iv(in_iv)])
        e, o = add_iv(a0, a0), sub_iv(a0, a0)
        s0, d0 = add_iv(e, e), sub_iv(e, e)
        b_ev = uni_iv([bar_iv(s0), bar_iv(d0), sh_iv(d0)])
        y_ev = uni_iv([(add_iv(b_ev, b_ev)[0] - 2, add_iv(b_ev, b_ev)[1] - 2), sub_iv(b_ev, b_ev), add_iv(b_ev, b_ev)])
        o0b, o2s = bar_iv(o), sh_iv(o)
        o5, o7 = sh_iv(add_iv(o, o)), sh_iv(sub_iv(o, o))
        m5, m7 = add_iv(o5, o7), sub_iv(o5, o7)
        t16, t17 = add_iv(o0b, o2s), sub_iv(o0b, o2s)
        y_od = uni_iv([(add_iv(t16, m5)[0] - 2, add_iv(t16, m5)[1] - 2), sub_iv(t16, m5), add_iv(t17, m7), sub_iv(t17, m7)])
        return mx([e, o, s0, d0, b_ev, y_ev, o0b, o2s, o5, o7, m5, m7, t16, t17, y_od]), uni_iv([y_ev, y_od])

    def r8_gs(in_iv):
        t16, t17 = add_iv(in_iv, in_iv), sub_iv(in_iv, in_iv)
        x4 = bar_iv((add_iv(t16, t16)[0] - 2, add_iv(t16, t16)[1] - 2))
        x6 = sh_iv(sub_iv(t16, t16))
        x5, x7 = sh_iv(add_iv(t17, t17)), sh_iv(sub_iv(t17, t17))
        m5, m7 = add_iv(x5, x7), sub_iv(x5, x7)
        x0_3 = uni_iv([
            bar_iv((add_iv(t16, t16)[0] - 2, add_iv(t16, t16)[1] - 2)),
            bar_iv(sub_iv(t16, t16)),
            bar_iv(add_iv(t17, sh_iv(t17))),
            bar_iv(sub_iv(t17, sh_iv(t17))),
        ])
        fin_in = uni_iv([
            add_iv(x0_3, x4), sub_iv(x0_3, x4), add_iv(x0_3, m5), sub_iv(x0_3, m5),
            add_iv(x0_3, x6), sub_iv(x0_3, x6), add_iv(x0_3, m7), sub_iv(x0_3, m7),
        ])
        out = uni_iv([bar_iv(fin_in), sh_iv(fin_in)])
        return mx([t16, t17, x4, x6, x5, x7, m5, m7, x0_3, fin_in, out]), out

    def r4_gs_u(in_iv):
        pk, y = r4_gen(in_iv, in_iv)
        out = bar_iv(y)
        return max(pk, mx([out])), out

    def pw_mul(iv_a, iv_b):
        Ba, Bb = max(abs(iv_a[0]), abs(iv_a[1])), max(abs(iv_b[0]), abs(iv_b[1]))
        mb = (Ba * Bb * q_s) / (1 << 64) + 0.5
        if mb >= H:
            raise AssertionError(f"Deterministic pw_mul overflow: {mb:.5f}q >= {H:.5f}q")
        return mb, bar_iv((-mb, mb))

    peaks: List[float] = []
    iv = (-0.5, 0.5)
    pk_d12, iv = dft12_step(iv); peaks.append(pk_d12)
    for fn in (r16_ct, r16_ct, r16_ct, r8_ct, r16_ct, r16_ct, r16_ct, r8_ct):
        pk, iv = fn(iv); peaks.append(pk)
    iv_shr = bar_iv(iv)
    pk_r2u, iv_a = r2_ct_untw_step(iv_shr); peaks.append(pk_r2u)
    pk_r2s, iv_b = r2_ct_shr_step(iv_shr); peaks.append(pk_r2s)
    iv = uni_iv([iv_a, iv_b])
    for _ in range(12):
        pk, iv = r16_ct(iv); peaks.append(pk)
    ct_out_max = max(abs(iv[0]), abs(iv[1]))
    pk_pw, iv = pw_mul(iv, iv); peaks.append(pk_pw)
    for _ in range(12):
        pk, iv = r16_gs(iv); peaks.append(pk)
    pk, iv = r4_gs_u(iv); peaks.append(pk)
    gs_fold_iv = iv
    pk_fold, iv = fold_mod_root_step(iv); peaks.append(pk_fold)
    for fn in (r8_gs, r16_gs, r16_gs, r16_gs, r8_gs, r16_gs, r16_gs, r16_gs):
        pk, iv = fn(iv); peaks.append(pk)
    pk_id12, iv = dft12_step(iv); peaks.append(pk_id12)
    idft12_out_max = max(abs(iv[0]), abs(iv[1]))

    global_peak = max(peaks)
    if global_peak >= H - 0.05:
        raise AssertionError(f"Global deterministic peak {global_peak:.5f}q too close to {H:.5f}q")
    if gs_fold_iv[0] <= -0.25 or gs_fold_iv[1] >= 1.25:
        raise AssertionError(f"GS fold range out of (-0.25q, +1.25q): {gs_fold_iv}")
    if idft12_out_max >= 4.95:
        raise AssertionError(f"idft12 exit {idft12_out_max:.4f}q exceeds CRT14 +-4.95q Barrett window!")
    return {
        "headroom_mult": round(H, 6),
        "global_42stage_peak_q": round(global_peak, 6),
        "deterministic_margin_q": round(H - global_peak, 6),
        "dft12_peak_q": round(pk_d12, 6),
        "r2_ct_untw_peak_q": round(pk_r2u, 6),
        "fold_mod_root_peak_q": round(pk_fold, 6),
        "idft12_exit_max_q": round(idft12_out_max, 6),
        "ct_fixed_point_max_q": round(ct_out_max, 6),
        "gs_fixed_point_lo_q": round(gs_fold_iv[0], 6),
        "gs_fixed_point_hi_q": round(gs_fold_iv[1], 6),
        "deterministic_zero_overflow_proved": True,
    }


def prove_v55_42stage_deterministic_amplitude_bounds() -> Dict:
    q_5x_max = max(q for _, q, _ in CRT14_PRIME_SPECS)
    q_8x_max = max(q for c, q, _ in CRT14_PRIME_SPECS if c in V55_HIGH8X_CS)
    t5 = _prove_tier_42stage_bounds(q_5x_max, is_8x=False)
    t8 = _prove_tier_42stage_bounds(q_8x_max, is_8x=True)
    return {
        "tier_5x_qmax": t5,
        "tier_8x_qmax": t8,
        "explicit_dft12_r2untw_fold_idft12_included": True,
        "deterministic_zero_overflow_proved": t5["deterministic_zero_overflow_proved"] and t8["deterministic_zero_overflow_proved"],
    }


def verify_v55_kernels(quick: bool = True, base_dir: str | None = None) -> Dict:
    here = base_dir or _HERE
    syms = load_v55_syms(here)
    assert len(syms) == 28, f"Expected 28 v54+v55b symbols across 9 .s files, got {len(syms)}"

    amp_proof = prove_v55_42stage_deterministic_amplitude_bounds()

    # 1. Exact call-inclusive T(1), T(2), T(1, B=2) structural prologue, per_grp, per_blk, & +3*ls64 audit
    c0, q0, g0 = CRT14_PRIME_SPECS[0]
    mu0 = exact_round_div(1 << 64, q0)
    w16_0 = pow(g0, (q0 - 1) // 16, q0)
    w8_0 = pow(g0, (q0 - 1) // 8, q0)
    emu = ScalarArm64Emu(2 << 20)
    buf, tw, sp_addr, sp8_addr = 0x10000, 0x100000, 0x180000, 0x180400
    write_r16_spec(emu, sp_addr, q0, mu0, w16_0)
    write_r8_wino_spec(emu, sp8_addr, q0, mu0, w8_0)
    for b in range(4):
        write_r16_tight_tw_group(emu, tw + b * 240, pow(g0, b + 1, q0), w16_0, q0)

    def _run(sym: str, args: List[int]) -> Tuple[int, int]:
        ins, lbl = syms[sym]
        ir = emu.run(ins, lbl, sym, args)
        return ir, emu.last_ls64_ops

    measured: Dict[str, Dict[str, int]] = {}
    for sym in (
        "_ntt60_5x_r16_ct_ls64_asm", "_ntt60_5x_r16_gs_ls64_asm",
        "_ntt60_8x_r16_ct_ls64_asm", "_ntt60_8x_r16_gs_ls64_asm",
    ):
        t1_1, ls1 = _run(sym, [buf, 1, 64, tw, sp_addr, 1])
        t2_1, _ = _run(sym, [buf, 2, 128, tw, sp_addr, 1])
        t1_2, _ = _run(sym, [buf, 1, 64, tw, sp_addr, 2])
        per_blk = t2_1 - t1_1
        per_grp = (t1_2 - t1_1) - per_blk
        pro = t1_1 - per_blk - per_grp
        assert 10 <= pro <= 100 and 5 <= per_grp <= 30, f"Prologue check failed for {sym}: pro={pro}, grp={per_grp}"
        measured[sym] = {"per_blk": per_blk, "per_grp": per_grp, "pro": pro, "ls64": ls1}

    for sym, args1, args2 in [
        ("_ntt60_5x_r16_ct_untw_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr]),
        ("_ntt60_5x_r16_gs_untw_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr]),
        ("_ntt60_8x_r16_ct_untw_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr]),
        ("_ntt60_8x_r16_gs_untw_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr]),
        ("_ntt61_r2_ct_top_shrink_ls64_asm", [buf, 1, 64, 1, mu0, q0, mu0], [buf, 2, 128, 1, mu0, q0, mu0]),
        ("_ntt61_r2_ct_untw_top_ls64_asm", [buf, 1, 64], [buf, 2, 128]),
        ("_ntt61_r4_gs_untw_top_ls64_asm", [buf, 1, 64, sp_addr], [buf, 2, 128, sp_addr]),
        ("_ntt60_5x_r16_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt60_5x_r16_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt60_8x_r16_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt60_8x_r16_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt61_r8_ct_tw_local_tight_ls64_asm", [buf, 1, sp8_addr, tw], [buf, 2, sp8_addr, tw]),
        ("_ntt61_r8_gs_tw_local_tight_ls64_asm", [buf, 1, sp8_addr, tw], [buf, 2, sp8_addr, tw]),
    ]:
        t1, ls1 = _run(sym, args1)
        t2, _ = _run(sym, args2)
        per_blk = t2 - t1
        pro = t1 - per_blk
        assert pro > 0, f"Non-positive prologue for {sym}: {pro}"
        measured[sym] = {"per_blk": per_blk, "pro": pro, "ls64": ls1}

    # Budget + pure ARMv8.0-A (+3*ls64) checks on ALL 5x AND 8x NTT kernels!
    for _sym, _blk_ls, _grp_ls, _pro_ls, _blk_v80 in [
        ("_ntt60_5x_r16_ct_ls64_asm", PROF_LS64.ir_v53_r16_ct_blk, PROF_LS64.ir_v53_r16_grp, PROF_LS64.ir_v53_r16_pro, PROF_V80_SOA4.ir_v53_r16_ct_blk),
        ("_ntt60_5x_r16_gs_ls64_asm", PROF_LS64.ir_v53_r16_gs_blk, PROF_LS64.ir_v53_r16_grp, PROF_LS64.ir_v53_r16_pro, PROF_V80_SOA4.ir_v53_r16_gs_blk),
        ("_ntt60_8x_r16_ct_ls64_asm", PROF_LS64.ir_v55_8x_r16_ct_blk, PROF_LS64.ir_v53_r16_grp, PROF_LS64.ir_v53_r16_pro, PROF_V80_SOA4.ir_v55_8x_r16_ct_blk),
        ("_ntt60_8x_r16_gs_ls64_asm", PROF_LS64.ir_v55_8x_r16_gs_blk, PROF_LS64.ir_v53_r16_grp, PROF_LS64.ir_v53_r16_pro, PROF_V80_SOA4.ir_v55_8x_r16_gs_blk),
    ]:
        _m = measured[_sym]
        assert _m["per_blk"] <= _blk_ls, f"{_sym} per_blk {_m['per_blk']} > {_blk_ls}"
        assert _m["per_grp"] <= _grp_ls, f"{_sym} per_grp {_m['per_grp']} > {_grp_ls}"
        assert _m["pro"] <= _pro_ls, f"{_sym} pro {_m['pro']} > {_pro_ls}"
        assert _m["per_blk"] + 3 * _m["ls64"] <= _blk_v80, f"{_sym} v80 {_m['per_blk']+3*_m['ls64']} > {_blk_v80}"

    for _sym, _blk_ls, _pro_ls, _blk_v80 in [
        ("_ntt60_5x_r16_ct_untw_ls64_asm", PROF_LS64.ir_v53_r16_ct_untw, PROF_LS64.ir_v53_r16_untw_pro, PROF_V80_SOA4.ir_v53_r16_ct_untw),
        ("_ntt60_5x_r16_gs_untw_ls64_asm", PROF_LS64.ir_v53_r16_gs_untw, PROF_LS64.ir_v53_r16_untw_pro, PROF_V80_SOA4.ir_v53_r16_gs_untw),
        ("_ntt60_8x_r16_ct_untw_ls64_asm", PROF_LS64.ir_v55_8x_r16_ct_untw, PROF_LS64.ir_v53_r16_untw_pro, PROF_V80_SOA4.ir_v55_8x_r16_ct_untw),
        ("_ntt60_8x_r16_gs_untw_ls64_asm", PROF_LS64.ir_v55_8x_r16_gs_untw, PROF_LS64.ir_v53_r16_untw_pro, PROF_V80_SOA4.ir_v55_8x_r16_gs_untw),
        ("_ntt61_r2_ct_top_shrink_ls64_asm", PROF_LS64.ir_v53_r2_ct_shrink, PROF_LS64.ir_v53_r2_ct_shrink_pro, PROF_V80_SOA4.ir_v53_r2_ct_shrink),
        ("_ntt61_r2_ct_untw_top_ls64_asm", PROF_LS64.ir_v53_r2_ct_untw, PROF_LS64.ir_v53_r2_ct_untw_pro, PROF_V80_SOA4.ir_v53_r2_ct_untw),
        ("_ntt61_r4_gs_untw_top_ls64_asm", PROF_LS64.ir_v53_r4_gs_untw, PROF_LS64.ir_v53_r4_gs_untw_pro, PROF_V80_SOA4.ir_v53_r4_gs_untw),
        ("_ntt60_5x_r16_ct_tw_loc_ls64_asm", PROF_LS64.ir_v53_r16_tw_loc, PROF_LS64.ir_v53_r16_tw_loc_pro, PROF_V80_SOA4.ir_v53_r16_tw_loc),
        ("_ntt60_5x_r16_gs_tw_loc_ls64_asm", PROF_LS64.ir_v53_r16_tw_loc, PROF_LS64.ir_v53_r16_tw_loc_pro, PROF_V80_SOA4.ir_v53_r16_tw_loc),
        ("_ntt60_8x_r16_ct_tw_loc_ls64_asm", PROF_LS64.ir_v55_8x_r16_ct_tw_loc, PROF_LS64.ir_v53_r16_tw_loc_pro, PROF_V80_SOA4.ir_v55_8x_r16_ct_tw_loc),
        ("_ntt60_8x_r16_gs_tw_loc_ls64_asm", PROF_LS64.ir_v55_8x_r16_gs_tw_loc, PROF_LS64.ir_v53_r16_tw_loc_pro, PROF_V80_SOA4.ir_v55_8x_r16_gs_tw_loc),
        ("_ntt61_r8_ct_tw_local_tight_ls64_asm", PROF_LS64.ir_v53_r8_tw_loc_ct, PROF_LS64.ir_v53_r8_tw_loc_pro, PROF_V80_SOA4.ir_v53_r8_tw_loc_ct),
        ("_ntt61_r8_gs_tw_local_tight_ls64_asm", PROF_LS64.ir_v53_r8_tw_loc_gs, PROF_LS64.ir_v53_r8_tw_loc_pro, PROF_V80_SOA4.ir_v53_r8_tw_loc_gs),
    ]:
        _m = measured[_sym]
        assert _m["per_blk"] <= _blk_ls, f"{_sym} per_blk {_m['per_blk']} > {_blk_ls}"
        assert _m["pro"] <= _pro_ls, f"{_sym} pro {_m['pro']} > {_pro_ls}"
        assert _m["per_blk"] + 3 * _m["ls64"] <= _blk_v80, f"{_sym} v80 {_m['per_blk']+3*_m['ls64']} > {_blk_v80}"

    # 1b. Bit-exact differential audit of ALL 6 8x-R16 symbols vs 5x across ALL 5 high-headroom primes + +-8.5q stress!
    rng_8x = random.Random(20261226)
    max_ext85_q = 0.0
    for c_s, q, g in CRT14_PRIME_SPECS:
        if c_s not in V55_HIGH8X_CS:
            continue
        mu = exact_round_div(1 << 64, q)
        w16 = pow(g, (q - 1) // 16, q)
        w16_inv = pow(w16, -1, q)
        w_base = pow(g, rng_8x.randrange(1, q - 1), q)
        for sym8, sym5, args1, wr, nel, (lo_m, hi_m) in [
            ("_ntt60_8x_r16_ct_ls64_asm", "_ntt60_5x_r16_ct_ls64_asm", [buf, 1, 64, tw, sp_addr, 1], w16, 128, (-8.5, 8.5)),
            ("_ntt60_8x_r16_ct_untw_ls64_asm", "_ntt60_5x_r16_ct_untw_ls64_asm", [buf, 1, 64, tw, sp_addr], w16, 128, (-0.25, 1.25)),
            ("_ntt60_8x_r16_gs_ls64_asm", "_ntt60_5x_r16_gs_ls64_asm", [buf, 1, 64, tw, sp_addr, 1], w16_inv, 128, (-0.25, 1.25)),
            ("_ntt60_8x_r16_gs_untw_ls64_asm", "_ntt60_5x_r16_gs_untw_ls64_asm", [buf, 1, 64, tw, sp_addr], w16_inv, 128, (-0.25, 1.25)),
            ("_ntt60_8x_r16_ct_tw_loc_ls64_asm", "_ntt60_5x_r16_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], w16, 16, (-8.5, 8.5)),
            ("_ntt60_8x_r16_gs_tw_loc_ls64_asm", "_ntt60_5x_r16_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], w16_inv, 16, (-0.25, 1.25)),
        ]:
            write_r16_spec(emu, sp_addr, q, mu, wr)
            if "tw_loc" in sym8:
                for j in range(1, 16):
                    wv, wvp = _shoup_pair(pow(w_base, j, q), q)
                    emu.write_s64(tw + 16 * (j - 1), wv)
                    emu.write_s64(tw + 16 * (j - 1) + 8, wvp)
            else:
                write_r16_tight_tw_group(emu, tw, w_base, wr, q)
            vec = [int(rng_8x.choice([lo_m, hi_m]) * q) if (i % 3 == 0) else rng_8x.randrange(int(lo_m * q), int(hi_m * q)) for i in range(nel)]
            for i, v in enumerate(vec):
                emu.write_s64(buf + 8 * i, v)
            _run(sym8, args1)
            raw8 = [emu.read_s64(buf + 8 * i) for i in range(nel)]
            for v8 in raw8:
                max_ext85_q = max(max_ext85_q, abs(v8) / q)
                if abs(v8) >= 8.5 * q:
                    raise AssertionError(f"8x R16 output >= 8.5q on {sym8} c={c_s}: {v8/q:.4f}q")
            for i, v in enumerate(vec):
                emu.write_s64(buf + 8 * i, center_mod(v, q))
            _run(sym5, args1)
            got5 = [emu.read_s64(buf + 8 * i) % q for i in range(nel)]
            if [x % q for x in raw8] != got5:
                raise AssertionError(f"{sym8} mod-q mismatch vs {sym5} at c={c_s} under [{lo_m}q, {hi_m}q]")

    # 2. 0-ULP EXACT cold fused-twiddle builder across ALL 14 v55 primes (+ adversarial +1/-1 residual branch triggers!)
    max_wp_err = 0
    twgen_per_pair = 0
    twgen_pro = 0
    twgen_pos_hits = 0
    twgen_neg_hits = 0
    for idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
        Q128 = exact_round_div(1 << 128, q)
        Q_hi, Q_lo = Q128 >> 64, Q128 & MASK64
        wN = pow(g, (q - 1) // 64, q)
        sw, swp = _shoup_pair(wN, q)
        w0 = center_mod(pow(g, 17, q), q)
        if idx == 0:
            t1, ls_tw = _run("_ntt60_tw_gen_fused_step_asm", [tw, 1, w0, sw, swp, q, Q_hi, Q_lo])
            t2, _ = _run("_ntt60_tw_gen_fused_step_asm", [tw, 2, w0, sw, swp, q, Q_hi, Q_lo])
            twgen_per_pair = t2 - t1
            twgen_pro = t1 - twgen_per_pair
            assert twgen_per_pair <= PROF_LS64.ir_v53_tw_gen_pair and twgen_pro <= 20 and ls_tw == 0
        _run("_ntt60_tw_gen_fused_step_asm", [tw, 64, w0, sw, swp, q, Q_hi, Q_lo])
        cur = w0 % q
        for i in range(64):
            got_w = emu.read_s64(tw + 16 * i)
            got_wp = emu.read_s64(tw + 16 * i + 8)
            exp_w, exp_wp = _shoup_pair(cur, q)
            if got_w != exp_w or abs(got_wp - exp_wp) != 0:
                raise AssertionError(f"0-ULP tw_gen violation c={c_s} i={i}")
            cur = (cur * wN) % q
        # Adversarial trigger exercising BOTH +1 (R > q/2) and -1 (R < -q/2) 0-ULP residual adjustment branches!
        err_sign = (1 << 128) - Q128 * q
        w_adv = None
        for step in range(4096):
            cand = (q - 1 - step * 1000003) % q
            t_est = (((cand * Q_lo) + (1 << 63)) >> 64) + cand * Q_hi
            r_s64 = (-(t_est * q)) & MASK64
            if r_s64 >= (1 << 63):
                r_s64 -= (1 << 64)
            if err_sign > 0 and r_s64 > (q >> 1):
                w_adv = cand
                twgen_pos_hits += 1
                break
            if err_sign < 0 and r_s64 < -(q >> 1):
                w_adv = cand
                twgen_neg_hits += 1
                break
        if w_adv is not None:
            _run("_ntt60_tw_gen_fused_step_asm", [tw, 1, center_mod(w_adv, q), sw, swp, q, Q_hi, Q_lo])
            got_w = emu.read_s64(tw)
            got_wp = emu.read_s64(tw + 8)
            exp_w, exp_wp = _shoup_pair(w_adv, q)
            if got_w != exp_w or got_wp != exp_wp:
                raise AssertionError(f"0-ULP tw_gen adversarial residual branch violation c={c_s} w={w_adv}")
    assert twgen_pos_hits >= 5 and twgen_neg_hits >= 5, f"Insufficient 0-ULP residual branch coverage: +{twgen_pos_hits}/-{twgen_neg_hits}"
    measured["_ntt60_tw_gen_fused_step_asm"] = {"per_pair": twgen_per_pair, "pro": twgen_pro, "ls64": 0}

    # 3. Standard Fp12_mul + S3-V54 5-pt Comb Fp12_mul + S1-V55 Granger-Scott Cyclotomic Squaring!
    ins_t3, lbl_t3 = parse_and_audit_scalar_asm(os.path.join(here, "fp6_toom3_lazy_ls64.s"))
    ins_fp, lbl_fp = parse_and_audit_scalar_asm(os.path.join(here, "fp381_kummer_ls64.s"))
    ins_r384, lbl_r384 = syms["_fp381_red384_priv12x32_12x_ls64_asm"]
    ins_gl12, lbl_gl12 = syms["_fp381_fp12_karat_glue_lazy12_ls64_asm"]
    ins_s3, lbl_s3 = syms["_fp381_toom3_5pt_addsub_asm"]
    ins_cyc, lbl_cyc = syms["_v55_fp2_sqr_9x_lazy12_asm"]

    emu2 = Red384PrivateRamEmu(2 << 20)
    p_spec, p2_ptr, p4_ptr, bias12_ptr, tbl_ptrs, red_tab = 0x10000, 0x10200, 0x10400, 0x10600, 0x10800, 0x11000
    cyc_bias = 0x10A00
    p_inv0 = (-pow(BLS_P, -1, 1 << 64)) & MASK64
    _wu(emu2, p_spec, BLS_P, 6); emu2.write_u64(p_spec + 48, p_inv0)
    _wu(emu2, p2_ptr, BLS_P * BLS_P, 12)
    _wu(emu2, p4_ptr, 4 * BLS_P * BLS_P, 12); _wu(emu2, p4_ptr + 96, 2 * BLS_P * BLS_P, 12)
    _wu(emu2, bias12_ptr, 8 * BLS_P * BLS_P, 12); _wu(emu2, bias12_ptr + 96, 16 * BLS_P * BLS_P, 12)
    _wu(emu2, cyc_bias + 0, 2 * BLS_P * BLS_P, 12)
    _wu(emu2, cyc_bias + 96, 4 * BLS_P * BLS_P, 12)
    _wu(emu2, cyc_bias + 192, 12 * BLS_P * BLS_P, 12)
    _wu(emu2, cyc_bias + 288, 18 * BLS_P * BLS_P, 12)
    _wu(emu2, cyc_bias + 384, 2 * BLS_P, 12)
    for k, ptr in enumerate(emu2.ptrs):
        emu2.write_u64(tbl_ptrs + 8 * k, ptr)
    for q_est in range(36):
        _wu(emu2, red_tab + 64 * q_est, ((q_est << 380) // BLS_P) * BLS_P, 8)
    _wu(emu2, red_tab + 64 * 36, BLS_P, 8)

    c_spec = CURVES["BLS12_381"]
    rng = random.Random(2026122455)

    # 3a. S1-V55 Granger-Scott Cyclotomic Squaring bit-exact on production BLS12-381 G_T elements!
    g_gt = c_spec.pairing_pyecc_compat(c_spec.P, c_spec.Q)
    in_cyc, sq9_cyc, lazy_cyc, out_cyc = 0x15000, 0x15800, 0x16800, 0x17800
    max_cyc_body_ir = 0
    max_cyc_r384_ir = 0
    max_cyc_ratio_p2 = 0.0
    n_cyc = 8 if quick else 24
    for t in range(n_cyc):
        x = g_gt.pow_fast(rng.randrange(1, c_spec.r))
        ref_sq = x * x
        for ci, v in enumerate(x.to_fp_vec()):
            _wu(emu2, in_cyc + 48 * ci, v, 6)
        ir_s1 = emu2.run(ins_cyc, lbl_cyc, "_v55_fp2_sqr_9x_lazy12_asm", [sq9_cyc, in_cyc, p_spec])
        assert emu2.last_ls64_ops == 0
        ir_s2 = emu2.run(ins_cyc, lbl_cyc, "_fp381_fp12_cyclo_sqr_combine_lazy12_asm", [lazy_cyc, sq9_cyc, in_cyc, cyc_bias])
        assert emu2.last_ls64_ops == 0
        max_cyc_body_ir = max(max_cyc_body_ir, ir_s1 + ir_s2)
        ref_vec = ref_sq.to_fp_vec()
        for ci in range(12):
            lv = _ru(emu2, lazy_cyc + 96 * ci, 12)
            max_cyc_ratio_p2 = max(max_cyc_ratio_p2, lv / (BLS_P * BLS_P))
            if lv >= 24 * BLS_P * BLS_P or lv % BLS_P != ref_vec[ci]:
                raise AssertionError(f"V55-LEAF cyclo_sqr lazy12 mismatch at t={t} ci={ci}")
        ir_r = emu2.run(ins_r384, lbl_r384, "_fp381_red384_priv12x32_12x_ls64_asm", [out_cyc, lazy_cyc, tbl_ptrs, red_tab])
        max_cyc_r384_ir = max(max_cyc_r384_ir, ir_r)
        for ci in range(12):
            if _ru(emu2, out_cyc + 48 * ci, 6) != ref_vec[ci]:
                raise AssertionError(f"V55-LEAF cyclo_sqr+RED384 mismatch at t={t} ci={ci}")
    assert max_cyc_body_ir <= PROF_LS64.ir_v55_cyclo_sqr_body and max_cyc_body_ir <= PROF_V80_SOA4.ir_v55_cyclo_sqr_body
    assert max_cyc_body_ir + max_cyc_r384_ir <= PROF_LS64.fp12_cyclo_sqr_ir()
    measured["_v55_fp2_sqr_9x_lazy12_asm"] = {"ir": ir_s1, "ls64": 0}
    measured["_fp381_fp12_cyclo_sqr_combine_lazy12_asm"] = {"ir": ir_s2, "ls64": 0}

    # 3b. Standard Fp12_mul + S3-V54 Signed-Comb 5-pt Toom-3 multiply (4 sign combinations)
    def _rand_fp12(mode: str) -> Fp12:
        if mode == "one":
            return Fp12([Fp2(1, 0, BLS_P, c_spec.beta)] + [Fp2(0, 0, BLS_P, c_spec.beta)] * 5, c_spec.xi)
        cs = []
        for _ in range(6):
            if mode == "max": c0, c1 = BLS_P - 1, BLS_P - 1
            elif mode == "zero": c0, c1 = 0, 0
            elif mode == "alt": c0, c1 = BLS_P - 1, 0
            elif mode == "alt2": c0, c1 = 0, BLS_P - 1
            else: c0, c1 = rng.randrange(BLS_P), rng.randrange(BLS_P)
            cs.append(Fp2(c0, c1, BLS_P, c_spec.beta))
        return Fp12(cs, c_spec.xi)

    def _conj_fp12(X: Fp12) -> Fp12:
        return Fp12([X.c[i] if i % 2 == 0 else -X.c[i] for i in range(6)], c_spec.xi)

    def _write_preeval_5pt(dst_5pt: int, fp6_buf: int, ev_scr: int) -> None:
        emu2.run(ins_t3, lbl_t3, "_fp381_fp6_toom3_eval_asm", [ev_scr, fp6_buf, p_spec])
        for w in range(12):
            emu2.write_u64(dst_5pt + 8 * w, emu2.read_u64(fp6_buf + 8 * w))
            emu2.write_u64(dst_5pt + 96 + 8 * w, emu2.read_u64(fp6_buf + 192 + 8 * w))
        for w in range(36):
            emu2.write_u64(dst_5pt + 192 + 8 * w, emu2.read_u64(ev_scr + 8 * w))

    cases = [(_rand_fp12("max"), _rand_fp12("max")), (_rand_fp12("zero"), _rand_fp12("max")), (_rand_fp12("alt"), _rand_fp12("alt2"))] + [
        (_rand_fp12("rand"), _rand_fp12("rand")) for _ in range(4 if quick else 16)
    ]
    a0b, a1b, asb, b0b, b1b, bsb = 0x22000, 0x22400, 0x22800, 0x22C00, 0x23000, 0x23400
    eva0, eva1, evb0, evb1, evas, evbs = 0x27000, 0x27400, 0x27800, 0x27C00, 0x28000, 0x28400
    m0b, m1b, m2b, glue_out, final_out, scr = 0x24000, 0x24400, 0x24800, 0x25000, 0x26000, 0x30000
    max_gl_ir, max_gl_neg_ir, max_addsub_ir, max_r384_ir, max_r384_ls = 0, 0, 0, 0, 0
    max_fp12_ir, max_comb_pair_ir, max_mult_p2 = 0, 0, 0.0

    for idx, (A, B) in enumerate(cases):
        for k in range(3):
            _wu(emu2, a0b + 96 * k, A.c[2 * k].c0, 6); _wu(emu2, a0b + 96 * k + 48, A.c[2 * k].c1, 6)
            _wu(emu2, a1b + 96 * k, A.c[2 * k + 1].c0, 6); _wu(emu2, a1b + 96 * k + 48, A.c[2 * k + 1].c1, 6)
            _wu(emu2, b0b + 96 * k, B.c[2 * k].c0, 6); _wu(emu2, b0b + 96 * k + 48, B.c[2 * k].c1, 6)
            _wu(emu2, b1b + 96 * k, B.c[2 * k + 1].c0, 6); _wu(emu2, b1b + 96 * k + 48, B.c[2 * k + 1].c1, 6)
        tot_ir = 0
        for j in range(6):
            tot_ir += emu2.run(ins_fp, lbl_fp, "_fp381_add6_modp_asm", [asb + 48 * j, a0b + 48 * j, a1b + 48 * j, p_spec])
            tot_ir += emu2.run(ins_fp, lbl_fp, "_fp381_add6_modp_asm", [bsb + 48 * j, b0b + 48 * j, b1b + 48 * j, p_spec])
        ev_a, ev_b, y5 = scr, scr + 320, scr + 640
        for mbuf, pa, pb in [(m0b, a0b, b0b), (m1b, a1b, b1b), (m2b, asb, bsb)]:
            tot_ir += emu2.run(ins_t3, lbl_t3, "_fp381_fp6_toom3_eval_asm", [ev_a, pa, p_spec])
            tot_ir += emu2.run(ins_t3, lbl_t3, "_fp381_fp6_toom3_eval_asm", [ev_b, pb, p_spec])
            for k, p_a, p_b in ((0, pa, pb), (1, pa + 192, pb + 192), (2, ev_a, ev_b), (3, ev_a + 96, ev_b + 96), (4, ev_a + 192, ev_b + 192)):
                tot_ir += emu2.run(ins_fp, lbl_fp, "_fp381_fp2_mul_lazy_asm", [y5 + 256 * k, y5 + 256 * k + 128, p_a, p_b, p2_ptr])
            tot_ir += emu2.run(ins_t3, lbl_t3, "_fp381_fp6_toom3_interp_ls64_asm", [mbuf, y5, p_spec, p4_ptr])
        ir_g = emu2.run(ins_gl12, lbl_gl12, "_fp381_fp12_karat_glue_lazy12_ls64_asm", [glue_out, m0b, m1b, m2b, bias12_ptr])
        assert emu2.last_ls64_ops == 0
        max_gl_ir = max(max_gl_ir, ir_g)
        for j in range(12):
            v = _ru(emu2, glue_out + 96 * j, 12)
            max_mult_p2 = max(max_mult_p2, v / (BLS_P * BLS_P))
            assert v < 24 * BLS_P * BLS_P
        ir_r = emu2.run(ins_r384, lbl_r384, "_fp381_red384_priv12x32_12x_ls64_asm", [final_out, glue_out, tbl_ptrs, red_tab])
        max_r384_ir = max(max_r384_ir, ir_r); max_r384_ls = max(max_r384_ls, emu2.last_ls64_ops)
        tot_ir += ir_g + ir_r; max_fp12_ir = max(max_fp12_ir, tot_ir)
        got = Fp12([Fp2(_ru(emu2, final_out + 96 * i, 6), _ru(emu2, final_out + 96 * i + 48, 6), BLS_P, c_spec.beta) for i in range(6)], c_spec.xi)
        assert got == (A * B), f"Std Fp12_mul mismatch at {idx}"

        _write_preeval_5pt(eva0, a0b, scr); _write_preeval_5pt(eva1, a1b, scr)
        _write_preeval_5pt(evb0, b0b, scr); _write_preeval_5pt(evb1, b1b, scr)
        for s0 in (0, 1):
            for s1 in (0, 1):
                c_ir = 0
                ir_as0 = emu2.run(ins_s3, lbl_s3, "_fp381_toom3_5pt_addsub_asm", [evas, eva0, eva1, p_spec, s0])
                ir_as1 = emu2.run(ins_s3, lbl_s3, "_fp381_toom3_5pt_addsub_asm", [evbs, evb0, evb1, p_spec, s1])
                max_addsub_ir = max(max_addsub_ir, ir_as0, ir_as1)
                c_ir += ir_as0 + ir_as1
                for mbuf, pa5, pb5 in [(m0b, eva0, evb0), (m1b, eva1, evb1), (m2b, evas, evbs)]:
                    for pt in range(5):
                        c_ir += emu2.run(ins_fp, lbl_fp, "_fp381_fp2_mul_lazy_asm", [y5 + 256 * pt, y5 + 256 * pt + 128, pa5 + 96 * pt, pb5 + 96 * pt, p2_ptr])
                    c_ir += emu2.run(ins_t3, lbl_t3, "_fp381_fp6_toom3_interp_ls64_asm", [mbuf, y5, p_spec, p4_ptr])
                if s0 == s1:
                    ir_gc = emu2.run(ins_gl12, lbl_gl12, "_fp381_fp12_karat_glue_lazy12_ls64_asm", [glue_out, m0b, m1b, m2b, bias12_ptr])
                else:
                    ir_gc = emu2.run(ins_s3, lbl_s3, "_fp381_fp12_karat_glue_lazy12_neg_ls64_asm", [glue_out, m0b, m1b, m2b, bias12_ptr])
                    max_gl_neg_ir = max(max_gl_neg_ir, ir_gc)
                ir_rc = emu2.run(ins_r384, lbl_r384, "_fp381_red384_priv12x32_12x_ls64_asm", [final_out, glue_out, tbl_ptrs, red_tab])
                c_ir += ir_gc + ir_rc; max_comb_pair_ir = max(max_comb_pair_ir, c_ir)
                got_c = Fp12([Fp2(_ru(emu2, final_out + 96 * i, 6), _ru(emu2, final_out + 96 * i + 48, 6), BLS_P, c_spec.beta) for i in range(6)], c_spec.xi)
                exp_c = (_conj_fp12(A) if s0 else A) * (_conj_fp12(B) if s1 else B)
                if got_c != exp_c:
                    raise AssertionError(f"S3-V54 signed-comb Fp12_mul mismatch case={idx} s0={s0} s1={s1}")

    # 4. S3-V54 _part_comb_resp1024_s0_ls64_asm audit
    emu_p = ScalarArm64Emu(8 << 20)
    hist_a, ptr_a, in_a, out_a = 0x10000, 0x20000, 0x40000, 0x80000
    test_bks = (5, 1029, 2053, 4095)
    for b in range(4096): emu_p.write_u64(hist_a + 8 * b, 0); emu_p.write_u64(ptr_a + 8 * b, out_a + b * 1024)
    for i, bk in enumerate(test_bks):
        emu_p.write_u64(in_a + i * 1024, (0x12340000 << 12) | bk)
        for w in range(1, 128): emu_p.write_u64(in_a + i * 1024 + 8 * w, (i + 1) * 777 + w)
    t2_p = emu_p.run(ins_s3, lbl_s3, "_part_comb_resp1024_s0_ls64_asm", [in_a, 2, hist_a, ptr_a]); ls2_p = emu_p.last_ls64_ops
    for b in range(4096): emu_p.write_u64(hist_a + 8 * b, 0); emu_p.write_u64(ptr_a + 8 * b, out_a + b * 1024)
    t4_p = emu_p.run(ins_s3, lbl_s3, "_part_comb_resp1024_s0_ls64_asm", [in_a, 4, hist_a, ptr_a]); ls4_p = emu_p.last_ls64_ops
    resp1024_ir = (t4_p - t2_p) // 2; resp1024_ls = (ls4_p - ls2_p) // 2
    for i, bk in enumerate(test_bks):
        assert emu_p.read_u64(hist_a + 8 * bk) == 1 and emu_p.read_u64(ptr_a + 8 * bk) == out_a + bk * 1024 + 1024

    # 5. S2-V55b Fused CRT14 + 12x32b Bank-0 r_12-offset P167 + Direct F_{P167} k=6-wise Horner + Side-B Shoup Scaler + Cold Builder!
    ins_crt, lbl_crt = syms["_explicit_crt14_p167_horner_fused_v55b_ls64_asm"]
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
    emu3 = FusedCrtP167PrivateRamEmu(primes, pi_s_modp, p167_r, p167_r12)
    out_c, r14_c, crt_t, l3a_p, p167_p, p167_ct, idx_c = 0x10000, 0x10100, 0x11000, 0x13000, 0x13200, 0x13400, 0x13600
    for s, q in enumerate(primes):
        emu3.write_s64(crt_t + 32 * s, q)
        emu3.write_s64(crt_t + 32 * s + 8, q >> 1)
        emu3.write_s64(crt_t + 32 * s + 16, exact_round_div(1 << 120, q))
        emu3.write_s64(crt_t + 32 * s + 24, exact_round_div(1 << 64, q))
    for kq in range(-7, 8): _wu(emu3, crt_t + 512 + 64 * (kq + 7), (-kq * Pi_modp) % BLS_P, 8)
    for top in range(48): _wu(emu3, crt_t + 1536 + 64 * top, ((top << 380) // BLS_P) * BLS_P, 8)
    _wu(emu3, crt_t + 4608, BLS_P, 8)
    for i, ptr in enumerate(emu3.l3a_ptrs): emu3.write_u64(l3a_p + 8 * i, ptr)
    for i, ptr in enumerate(emu3.p167_ptrs): emu3.write_u64(p167_p + 8 * i, ptr)
    for i, cv in enumerate(p167_c): _wu(emu3, p167_ct + 32 * i, cv, 4)
    crt_fused_ir_max, crt_fused_ls_max = 0, 0
    max_abs_c = HEADLINE_D * ((BLS_P - 1) // 2) ** 2
    near_half_pi = (Pi * 499) // 1000
    det_extremes = [0, 1, -1, BLS_P, -BLS_P, max_abs_c, -max_abs_c, near_half_pi, -near_half_pi]
    n_crt_rand = 24 if quick else 64
    crt_cases = det_extremes + [rng.randrange(-near_half_pi, near_half_pi) for _ in range(n_crt_rand)]
    for t, C_true in enumerate(crt_cases):
        for s, q in enumerate(primes):
            base_r = center_mod((C_true * inv_pi[s]) % q, q)
            shift = rng.choice((-4, -3, -2, -1, 0, 1, 2, 3, 4))
            r_in = base_r + shift * q
            if abs(r_in) > int(4.95 * q):
                r_in = base_r + (shift - (1 if shift > 0 else -1)) * q
            emu3.write_s64(r14_c + 8 * s, r_in)
        idx89 = rng.randrange(1 << 88); tag = t & 1
        emu3.write_u64(idx_c, idx89 & MASK64)
        emu3.write_u64(idx_c + 8, ((idx89 >> 64) << 39) | (tag << 63))
        ir_c = emu3.run(ins_crt, lbl_crt, "_explicit_crt14_p167_horner_fused_v55b_ls64_asm", [out_c, r14_c, crt_t, l3a_p, p167_p, p167_ct, idx_c])
        crt_fused_ir_max = max(crt_fused_ir_max, ir_c); crt_fused_ls_max = max(crt_fused_ls_max, emu3.last_ls64_ops)
        c_modp = C_true % BLS_P
        u167 = (p167_r12 + sum(((c_modp >> (32 * k)) & 0xFFFFFFFF) * p167_r[k] for k in range(12))) % P167_PRIME
        h167 = 0
        for cv in p167_c: h167 = (h167 * u167 + cv) % P167_PRIME
        exp_rec = (
            h167 & MASK64,
            (h167 >> 64) & MASK64,
            (h167 >> 128) | ((idx89 & ((1 << 25) - 1)) << 39),
            (idx89 >> 25) | (tag << 63),
        )
        got_rec = tuple(emu3.read_u64(out_c + 8 * i) for i in range(4))
        if got_rec != exp_rec:
            raise AssertionError(f"S2-V55b fused CRT14+P167-Horner mismatch at t={t}")

    # B1 regression guard: Bank-0 offset r_12 != 0 ensures u167(0) = r_12 != 0 (strict 2-wise indep on F_{P167}^2)!
    for s, q in enumerate(primes):
        emu3.write_s64(r14_c + 8 * s, 0)
    emu3.write_u64(idx_c, 0); emu3.write_u64(idx_c + 8, 0)
    emu3.run(ins_crt, lbl_crt, "_explicit_crt14_p167_horner_fused_v55b_ls64_asm", [out_c, r14_c, crt_t, l3a_p, p167_p, p167_ct, idx_c])
    h167_zero = emu3.read_u64(out_c) | (emu3.read_u64(out_c + 8) << 64) | ((emu3.read_u64(out_c + 16) & ((1 << 39) - 1)) << 128)
    h167_exp0 = 0
    for cv in p167_c: h167_exp0 = (h167_exp0 * p167_r12 + cv) % P167_PRIME
    if h167_zero != h167_exp0 or h167_zero == p167_c[-1]:
        raise AssertionError("B1 regression failure: Bank-0 offset r_12 missing or zero on C=0!")

    # Cold builder _tbld_p167_12x32_step_asm audit (Bank-0 initialized with acc_b = p167_r12 -> 0 extra build Ir!)
    dst_b, acc_b, stp_b = 0x15000, 0x15100, 0x15200
    acc_ref = p167_r12; step_val = p167_r[0]
    _wu(emu3, acc_b, p167_r12, 3); _wu(emu3, stp_b, step_val, 3)
    p167_bld_ir_max = 0
    for _ in range(16):
        ir_b = emu3.run(ins_crt, lbl_crt, "_tbld_p167_12x32_step_asm", [dst_b, acc_b, stp_b])
        assert emu3.last_ls64_ops == 0
        p167_bld_ir_max = max(p167_bld_ir_max, ir_b)
        acc_ref = (acc_ref + step_val) % P167_PRIME
        if _ru(emu3, dst_b, 3) != acc_ref:
            raise AssertionError("_tbld_p167_12x32_step_asm mismatch")

    # 5b. Fix-4 Side-B Shoup scale-and-shrink _ntt61_shoup_scale_soa8_ls64_asm audit (scales DC bin 0 & all bins!)
    sh_c, sh_cp = _shoup_pair(inv_pi[0], q0)
    sh_buf = 0x16000
    for i in range(16):
        emu3.write_s64(sh_buf + 8 * i, int(rng.choice([-4.5, 4.5]) * q0) if i % 4 == 0 else rng.randrange(-4 * q0, 4 * q0))
    orig_sh = [emu3.read_s64(sh_buf + 8 * i) for i in range(16)]
    t1_sh = emu3.run(ins_crt, lbl_crt, "_ntt61_shoup_scale_soa8_ls64_asm", [sh_buf, 1, sh_c, sh_cp, q0])
    ls1_sh = emu3.last_ls64_ops
    for i in range(16): emu3.write_s64(sh_buf + 8 * i, orig_sh[i])
    t2_sh = emu3.run(ins_crt, lbl_crt, "_ntt61_shoup_scale_soa8_ls64_asm", [sh_buf, 2, sh_c, sh_cp, q0])
    ls2_sh = emu3.last_ls64_ops
    shoup_per8_ir = t2_sh - t1_sh
    shoup_pro_ir = t1_sh - shoup_per8_ir
    shoup_per8_ls = ls2_sh - ls1_sh
    for i in range(16):
        got_s = emu3.read_s64(sh_buf + 8 * i)
        if abs(got_s) >= q0 or got_s % q0 != (orig_sh[i] * inv_pi[0]) % q0:
            raise AssertionError(f"_ntt61_shoup_scale_soa8_ls64_asm mismatch at lane {i}: got={got_s}")

    # Strict budget + pure ARMv8.0-A (+3*ls64) checks on ALL S1/S2/S3/S4/S5 kernels!
    assert crt_fused_ir_max <= PROF_LS64.ir_v55_crt_p167_fused
    assert crt_fused_ir_max + 3 * crt_fused_ls_max <= PROF_V80_SOA4.ir_v55_crt_p167_fused
    assert p167_bld_ir_max <= PROF_LS64.ir_v55_tbld_p167 and p167_bld_ir_max <= PROF_V80_SOA4.ir_v55_tbld_p167
    assert shoup_per8_ir <= PROF_LS64.ir_v55b_shoup_scale_per8 and shoup_pro_ir <= PROF_LS64.ir_v55b_shoup_scale_pro
    assert shoup_per8_ir + 3 * shoup_per8_ls <= PROF_V80_SOA4.ir_v55b_shoup_scale_per8
    assert max_gl_ir <= PROF_LS64.ir_v53_fp12_glue_lazy12 and max_gl_neg_ir <= PROF_LS64.ir_v54_fp12_glue_neg
    assert max_addsub_ir <= PROF_LS64.ir_v54_toom3_5pt_addsub
    assert max_r384_ir <= PROF_LS64.ir_v53_red384_12x and max_r384_ir + 3 * max_r384_ls <= PROF_V80_SOA4.ir_v53_red384_12x
    assert resp1024_ir <= PROF_LS64.ir_part_comb_resp1024 and resp1024_ir + 3 * resp1024_ls <= PROF_V80_SOA4.ir_part_comb_resp1024
    assert max_fp12_ir <= PROF_LS64.fp12_lazy_mul_ir() and max_comb_pair_ir <= PROF_LS64.fp12_comb_pair_mul_ir()

    measured["_explicit_crt14_p167_horner_fused_v55b_ls64_asm"] = {"ir": crt_fused_ir_max, "ls64": crt_fused_ls_max}
    measured["_tbld_p167_12x32_step_asm"] = {"ir": p167_bld_ir_max, "ls64": 0}
    measured["_ntt61_shoup_scale_soa8_ls64_asm"] = {"per8": shoup_per8_ir, "pro": shoup_pro_ir, "ls64": shoup_per8_ls}
    measured["_fp381_fp12_karat_glue_lazy12_ls64_asm"] = {"ir": max_gl_ir, "ls64": 0}
    measured["_fp381_fp12_karat_glue_lazy12_neg_ls64_asm"] = {"ir": max_gl_neg_ir, "ls64": 0}
    measured["_fp381_toom3_5pt_addsub_asm"] = {"ir": max_addsub_ir, "ls64": 0}
    measured["_fp381_red384_priv12x32_12x_ls64_asm"] = {"ir": max_r384_ir, "ls64": max_r384_ls}
    measured["_part_comb_resp1024_s0_ls64_asm"] = {"ir": resp1024_ir, "ls64": resp1024_ls}
    assert len(measured) == 28

    # Positive VA-cap guard self-checks on BOTH private-RAM emulators!
    va_guard_r384 = False
    try:
        emu2.read_u64(VA_LIMIT + 64)
    except IndexError as exc:
        if "VA_CAP_VIOLATION" in str(exc):
            va_guard_r384 = True
    va_guard_crt = False
    try:
        emu3.read_u64(VA_LIMIT + 64)
    except IndexError as exc:
        if "VA_CAP_VIOLATION" in str(exc):
            va_guard_crt = True
    assert va_guard_r384 and va_guard_crt

    return {
        "v55_symbols_audited": len(syms),
        "v55_static_isa_pass": True,
        "v55_zero_x18": True,
        "v55_va_guard_ok": va_guard_r384 and va_guard_crt,
        "v55_all_pro_grp_ls64_checked": True,
        "v55_all_addrs_lt_2p48": True,
        "v55_tw_gen_0ulp_all14_ok": True,
        "v55_tw_gen_max_wp_err_ulp": max_wp_err,
        "v55_42stage_deterministic_amp_proof": amp_proof,
        "v55_8x_r16_ext85q_max_q": round(max_ext85_q, 4),
        "v55_8x_r16_all5_primes_exact": True,
        "v55_cyclo_sqr_body_ir": max_cyc_body_ir,
        "v55_cyclo_sqr_total_ls64_ir": max_cyc_body_ir + max_cyc_r384_ir,
        "v55_cyclo_sqr_max_ratio_p2": round(max_cyc_ratio_p2, 4),
        "v55_crt14_p167_fused_ir": crt_fused_ir_max,
        "v55_crt14_p167_fused_v80_ir": crt_fused_ir_max + 3 * crt_fused_ls_max,
        "v55b_shoup_scale_per8_ir": shoup_per8_ir,
        "v55b_shoup_scale_pro_ir": shoup_pro_ir,
        "v55_p167_cold_bld_ir": p167_bld_ir_max,
        "v55_p167_bank0_r12_nonzero": bool(p167_r12 != 0),
        "v55_b1_bank0_r12_nonzero_on_c0_ok": True,
        "v55_crt14_det_extremes_checked": len(det_extremes),
        "v55_p167_bytes_node": V55_P167_TBL_BYTES_NODE,
        "v55_p167_rows_node": V55_P167_TBL_ROWS_NODE,
        "v55_fp12_measured_max_ir": max_fp12_ir,
        "v55_s3_comb_pair_measured_max_ir": max_comb_pair_ir,
        "v55_red384_bytes_node": RED384_BYTES_NODE,
        "v55_fused_tw_bytes_node": V54_FUSED_TW_BYTES_NODE,
        "v55_measured": measured,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify_v55_kernels(quick=True), indent=2, sort_keys=True))
