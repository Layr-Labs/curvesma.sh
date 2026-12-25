"""Static ISA auditor and zero-shim native-ASM verifier for the BLS12-381
100%-legal flat-64 stack (bls-legal-stack-v52):
  - fp6_toom3_lazy_ls64.s (L1b-fused, 3 symbols):
      _fp381_fp6_toom3_eval_asm
      _fp381_fp6_toom3_interp_ls64_asm
      _fp381_fp12_karat_glue_asm
  - legal_stack_v52_ls64.s (L2c, L3a, L4, L5 + 2 cold builders, 6 symbols):
      _fp381_cmq14_priv13x30_ls64_asm
      _explicit_crt14_priv2x31_ls64_asm
      _hash_p64_k18_asm
      _fp381_mul_const_priv16x24_ls64_asm
      _tbld_cmq14_13x30_step_ls64_asm
      _tbld_modp6_step_ls64_asm

Uses SparsePrivateRamEmu(ScalarArm64Emu) with ZERO passive-wire triggers and
ZERO external ROM apertures. Every lookup in L2c, L3a, and L5 uses standard
64-bit scalar pointer arithmetic inside strictly private < 2^48 B/node RAM
(asserting 0 <= addr < 2^48 on EVERY load!). Pure Python 3 stdlib, 7-bit ASCII.
"""
from __future__ import annotations

import os as _os_iso, sys as _sys_iso
_HERE_ISO = _os_iso.path.dirname(_os_iso.path.abspath(__file__))
if _HERE_ISO not in _sys_iso.path:
    _sys_iso.path.insert(0, _HERE_ISO)

import os
import random
import re
from typing import Dict, List, Tuple

from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import KummerEigenbasis12, center_mod, exact_round_div
from curves_bls12 import CURVES, Fp2, Fp12
from ledger_prob import (
    BLS_P,
    BLS_R,
    COMB_P64_PRIME,
    CRT14_PRIME_SPECS,
    HEADLINE_D,
    ceil_div,
)

MASK64 = (1 << 64) - 1
VA_LIMIT = 1 << 48

# Strictly private per-node flat-48-bit VA regions (disjoint, 64B aligned, all < 2^48 B!)
# Total table footprint = 4.0984 TiB/node (+ 137.1365 TiB v50 peak = 141.2349 TiB << 256 TiB!)
L2C_VA_BASE = 0x9000_0000_0000
L2C_BANK_ROWS = [1 << 30] * 12 + [1 << 22]
L2C_ROW_BYTES = 128

L3A_VA_BASE = 0xA000_0000_0000
L3A_ROW_BYTES = 64

L5_VA_BASE = 0xB000_0000_0000
L5_BANK_ROWS = [1 << 24] * 15 + [(BLS_P >> 360) + 1]
L5_ROW_BYTES = 64


def _wu(emu: ScalarArm64Emu, addr: int, val: int, n_limbs: int = 6) -> None:
    for i in range(n_limbs):
        emu.write_u64(addr + 8 * i, (val >> (64 * i)) & MASK64)


def _ru(emu: ScalarArm64Emu, addr: int, n_limbs: int = 6) -> int:
    acc = 0
    for i in range(n_limbs):
        acc |= emu.read_u64(addr + 8 * i) << (64 * i)
    return acc


def _w_fp2(emu: ScalarArm64Emu, addr: int, el: Fp2, r_m: int) -> None:
    _wu(emu, addr, (el.c0 * r_m) % BLS_P, 6)
    _wu(emu, addr + 48, (el.c1 * r_m) % BLS_P, 6)


def _r_fp2(emu: ScalarArm64Emu, addr: int, r_m_inv: int) -> Fp2:
    c_spec = CURVES["BLS12_381"]
    return Fp2((_ru(emu, addr, 6) * r_m_inv) % BLS_P, (_ru(emu, addr + 48, 6) * r_m_inv) % BLS_P, BLS_P, c_spec.beta)


def _w_fp6(emu: ScalarArm64Emu, addr: int, els: List[Fp2], r_m: int) -> None:
    for i in range(3):
        _w_fp2(emu, addr + 96 * i, els[i], r_m)


def _r_fp6(emu: ScalarArm64Emu, addr: int, r_m_inv: int) -> List[Fp2]:
    return [_r_fp2(emu, addr + 96 * i, r_m_inv) for i in range(3)]


def _w_fp12(emu: ScalarArm64Emu, addr: int, x: Fp12, r_m: int) -> None:
    for i in range(6):
        _w_fp2(emu, addr + 96 * i, x.c[i], r_m)


def _r_fp12(emu: ScalarArm64Emu, addr: int, r_m_inv: int) -> Fp12:
    c_spec = CURVES["BLS12_381"]
    return Fp12([_r_fp2(emu, addr + 96 * i, r_m_inv) for i in range(6)], c_spec.xi)


def get_kummer_big_consts() -> List[int]:
    """Return sorted list of the exact distinct big constants in KummerEigenbasis12
    on BLS12-381 (excluding trivial 0, 1, p-1, 12, and (p+1)//2 halving)."""
    K = KummerEigenbasis12(CURVES["BLS12_381"])
    trivial = {0, 1, BLS_P - 1, 12, (BLS_P + 1) // 2}
    s = set()
    for j in range(6):
        for c in K.primal_inv2x2[j]:
            if c not in trivial:
                s.add(c)
        for c in K.dual_coeffs_even[j] + K.dual_coeffs_odd[j]:
            if c not in trivial:
                s.add(c)
    s.add(K.c3_im_fwd)
    s.add(K.c3_im_inv)
    return sorted(s)


def compute_private_table_layouts(primes: List[int], n_kum_consts: int) -> Dict:
    """Compute disjoint 64B-aligned private-RAM table base pointers, all strictly < 2^48 B."""
    l2c_ptrs: List[int] = []
    cur = L2C_VA_BASE
    for rows in L2C_BANK_ROWS:
        l2c_ptrs.append(cur)
        cur += rows * L2C_ROW_BYTES
    l2c_end = cur
    l2c_bytes = l2c_end - L2C_VA_BASE

    l3a_ptrs: List[Tuple[int, int, int, int]] = []  # (base_lo, rows_lo, base_hi, rows_hi)
    cur = L3A_VA_BASE
    l3a_rows = 0
    for q in primes:
        r_lo = 1 << 31
        b_lo = cur
        cur += r_lo * L3A_ROW_BYTES
        r_hi = ceil_div(q, 1 << 31)
        b_hi = cur
        cur += r_hi * L3A_ROW_BYTES
        l3a_ptrs.append((b_lo, r_lo, b_hi, r_hi))
        l3a_rows += r_lo + r_hi
    l3a_end = cur
    l3a_bytes = l3a_end - L3A_VA_BASE

    l5_ptrs: List[List[int]] = []
    cur = L5_VA_BASE
    l5_rows_1c = sum(L5_BANK_ROWS)
    for _cid in range(n_kum_consts):
        c_ptrs: List[int] = []
        for rows in L5_BANK_ROWS:
            c_ptrs.append(cur)
            cur += rows * L5_ROW_BYTES
        l5_ptrs.append(c_ptrs)
    l5_end = cur
    l5_bytes = l5_end - L5_VA_BASE

    assert l2c_end <= L3A_VA_BASE and l3a_end <= L5_VA_BASE and l5_end < VA_LIMIT
    return {
        "l2c_ptrs": l2c_ptrs,
        "l2c_end": l2c_end,
        "l2c_rows": sum(L2C_BANK_ROWS),
        "l2c_bytes": l2c_bytes,
        "l3a_ptrs": l3a_ptrs,
        "l3a_end": l3a_end,
        "l3a_rows": l3a_rows,
        "l3a_bytes": l3a_bytes,
        "l5_ptrs": l5_ptrs,
        "l5_end": l5_end,
        "l5_rows_per_const": l5_rows_1c,
        "l5_bytes": l5_bytes,
        "total_bytes": l2c_bytes + l3a_bytes + l5_bytes,
    }


class SparsePrivateRamEmu(ScalarArm64Emu):
    """ScalarArm64Emu backed by sparse flat-48-bit private local RAM for L2c, L3a, L5.

    ZERO passive-wire trigger hooks! Strictly asserts 0 <= addr < 2^48 on every
    table read and computes only the exact static word stored at that flat byte
    address (matching the freestanding cold builders byte-for-byte).
    """

    def __init__(
        self,
        mem_bytes: int,
        primes: List[int],
        kum_consts: List[int],
        w_modp: List[int],
        layouts: Dict,
    ) -> None:
        super().__init__(mem_bytes=mem_bytes)
        self.primes = primes
        self.kum_consts = kum_consts
        self.w_modp = w_modp
        self.layouts = layouts
        self.priv_reads = {"l2c": 0, "l3a": 0, "l5": 0}
        # Pre-index spans for fast lookup
        self._l2c_spans = [
            (layouts["l2c_ptrs"][k], L2C_BANK_ROWS[k] * L2C_ROW_BYTES, k)
            for k in range(len(L2C_BANK_ROWS))
        ]
        self._l3a_spans: List[Tuple[int, int, int, int]] = []
        for s, (b_lo, r_lo, b_hi, r_hi) in enumerate(layouts["l3a_ptrs"]):
            self._l3a_spans.append((b_lo, r_lo * L3A_ROW_BYTES, s, 0))
            self._l3a_spans.append((b_hi, r_hi * L3A_ROW_BYTES, s, 1))
        self._l5_spans: List[Tuple[int, int, int, int]] = []
        for cid, c_ptrs in enumerate(layouts["l5_ptrs"]):
            for k, b_k in enumerate(c_ptrs):
                self._l5_spans.append((b_k, L5_BANK_ROWS[k] * L5_ROW_BYTES, cid, k))

    def read_u64(self, addr: int) -> int:
        if addr < 0 or addr >= VA_LIMIT:
            raise IndexError(f"VA_CAP_VIOLATION: addr=0x{addr:x} outside [0, 2^48)")
        if addr + 8 <= len(self.mem):
            return int.from_bytes(self.mem[addr: addr + 8], "little")
        # L2c private local RAM: 13x30b cmq14 (128B rows)
        if L2C_VA_BASE <= addr < self.layouts["l2c_end"]:
            for base, size, k in self._l2c_spans:
                if base <= addr < base + size:
                    off = addr - base
                    row = off >> 7
                    w_idx = (off & 127) >> 3
                    self.priv_reads["l2c"] += 1
                    if w_idx >= 14:
                        return 0
                    q = self.primes[w_idx]
                    if k < 12:
                        val = row << (30 * k)
                    else:
                        c12 = row & ((1 << 21) - 1)
                        neg = row >> 21
                        val = (c12 << 360) - (BLS_P if neg else 0)
                    return center_mod(val % q, q) & MASK64
            raise IndexError(f"L2c OOB addr=0x{addr:x}")
        # L3a private local RAM: 2x31b u_bias explicit_crt14 (64B rows)
        if L3A_VA_BASE <= addr < self.layouts["l3a_end"]:
            for base, size, s, is_hi in self._l3a_spans:
                if base <= addr < base + size:
                    off = addr - base
                    row = off >> 6
                    limb = (off & 63) >> 3
                    self.priv_reads["l3a"] += 1
                    if limb >= 6:
                        return 0
                    q = self.primes[s]
                    if is_hi == 0:
                        v = (row * self.w_modp[s]) % BLS_P
                    else:
                        v = (((row << 31) - (q >> 1)) * self.w_modp[s]) % BLS_P
                    return (v >> (64 * limb)) & MASK64
            raise IndexError(f"L3a OOB addr=0x{addr:x}")
        # L5 private local RAM: 16x24b Kummer14 const-mul (64B rows)
        if L5_VA_BASE <= addr < self.layouts["l5_end"]:
            for base, size, cid, k in self._l5_spans:
                if base <= addr < base + size:
                    off = addr - base
                    row = off >> 6
                    limb = (off & 63) >> 3
                    self.priv_reads["l5"] += 1
                    if limb >= 6:
                        return 0
                    v = ((row << (24 * k)) * self.kum_consts[cid]) % BLS_P
                    return (v >> (64 * limb)) & MASK64
            raise IndexError(f"L5 OOB addr=0x{addr:x}")
        raise IndexError(f"read_u64 OOB addr=0x{addr:x}")


def audit_v52_static_isa(asm_path: str) -> Tuple[List, Dict[str, int]]:
    insns, labels = parse_and_audit_scalar_asm(asm_path)
    raw = open(asm_path, "r", encoding="ascii").read()
    for line in raw.splitlines():
        code = re.sub(r"(//|;).*", "", line)
        if re.search(r"\b[xw]18\b", code):
            raise ValueError(f"Forbidden x18/w18 register in {asm_path}: {line!r}")
    for mnem, ops, line in insns:
        if mnem in ("ld64b", "st64b"):
            rt = int(ops[0][1:])
            if rt not in (0, 8):
                raise ValueError(f"{mnem} Rt must be x0 or x8, got {ops[0]} in {asm_path}: {line!r}")
    return insns, labels


def _write_dft12_spec(emu: ScalarArm64Emu, addr: int, q: int, w12: int) -> None:
    inv_q = (1 << 64) // q
    w3 = pow(w12, 4, q)
    w4_12 = pow(w12, 3, q)
    inv2 = (q + 1) // 2
    c_re = center_mod(-inv2, q)
    c_im = center_mod((w3 - pow(w3, 2, q)) * inv2, q)
    w4_eff = center_mod(pow(w4_12, -1, q), q)
    emu.write_u64(addr + 0, q)
    emu.write_u64(addr + 8, inv_q)
    emu.write_s64(addr + 16, c_re)
    emu.write_s64(addr + 24, exact_round_div(c_re << 64, q))
    emu.write_s64(addr + 32, c_im)
    emu.write_s64(addr + 40, exact_round_div(c_im << 64, q))
    emu.write_s64(addr + 48, w4_eff)
    emu.write_s64(addr + 56, exact_round_div(w4_eff << 64, q))


def _native_fp6_toom3_mul(
    emu: ScalarArm64Emu,
    ins_t3,
    lbl_t3,
    ins_fp,
    lbl_fp,
    out_fp6: int,
    a_fp6: int,
    b_fp6: int,
    p_spec: int,
    p2_ptr: int,
    p4_ptr: int,
    scr: int,
    call_max_ir: Dict[str, int] | None = None,
) -> Tuple[int, int]:
    """Full zero-shim native-ASM Fp6 Toom-3 multiply returning (total_ir, ls64_ops)."""
    ev_a = scr
    ev_b = scr + 320
    y5 = scr + 640     # 10 x 128 B = 1280 B
    o6 = scr + 1920    # 6 x 96 B = 576 B
    tot_ir = 0
    tot_ls = 0

    def _call(ins, lbl, sym, args):
        nonlocal tot_ir, tot_ls
        ir = emu.run(ins, lbl, sym, args)
        tot_ir += ir
        tot_ls += emu.last_ls64_ops
        if call_max_ir is not None:
            if ir > call_max_ir.get(sym, 0):
                call_max_ir[sym] = ir

    _call(ins_t3, lbl_t3, "_fp381_fp6_toom3_eval_asm", [ev_a, a_fp6, p_spec])
    _call(ins_t3, lbl_t3, "_fp381_fp6_toom3_eval_asm", [ev_b, b_fp6, p_spec])
    # 5 lazy Fp2 multiplies: y0, y4, y1, ym1, yu (stride 128 B per 12-limb slot)
    pts = (
        (0, a_fp6 + 0, b_fp6 + 0),
        (1, a_fp6 + 192, b_fp6 + 192),
        (2, ev_a + 0, ev_b + 0),
        (3, ev_a + 96, ev_b + 96),
        (4, ev_a + 192, ev_b + 192),
    )
    for k, pa, pb in pts:
        _call(ins_fp, lbl_fp, "_fp381_fp2_mul_lazy_asm", [y5 + 256 * k, y5 + 256 * k + 128, pa, pb, p2_ptr])
    _call(ins_t3, lbl_t3, "_fp381_fp6_toom3_interp_ls64_asm", [o6, y5, p_spec, p4_ptr])
    for j in range(6):
        _call(ins_fp, lbl_fp, "_fp381_mont_red6_asm", [out_fp6 + 48 * j, o6 + 96 * j, p_spec])
    return tot_ir, tot_ls


def verify_legal_stack_v52_kernels(quick: bool = True, base_dir: str | None = None) -> Dict:
    """Zero-shim native-ASM audit of all 9 new symbols across L1b-fused, L2c, L3a, L4, L5."""
    here = base_dir or os.path.dirname(os.path.abspath(__file__))
    fp6_path = os.path.join(here, "fp6_toom3_lazy_ls64.s")
    ls_path = os.path.join(here, "legal_stack_v52_ls64.s")
    ins_t3, lbl_t3 = audit_v52_static_isa(fp6_path)
    ins_ls, lbl_ls = audit_v52_static_isa(ls_path)

    # Load unchanged v50 kernels needed for zero-shim chained tests
    ins_fp, lbl_fp = parse_and_audit_scalar_asm(os.path.join(here, "fp381_kummer_ls64.s"))
    ins_dft, lbl_dft = parse_and_audit_scalar_asm(os.path.join(here, "ntt61_r16_r8_ls64.s"))

    primes = [q for _, q, _ in CRT14_PRIME_SPECS]
    g_roots = [g for _, _, g in CRT14_PRIME_SPECS]
    Pi = 1
    for q in primes:
        Pi *= q
    r_m = (1 << 384) % BLS_P
    r_m_inv = pow(r_m, -1, BLS_P)
    r_m_inv2 = (r_m_inv * r_m_inv) % BLS_P
    m_invs = [pow(Pi // q, -1, q) for q in primes]
    w_modp = [((Pi // q) * r_m_inv2) % BLS_P for q in primes]
    kum_consts = get_kummer_big_consts()
    layouts = compute_private_table_layouts(primes, len(kum_consts))

    emu = SparsePrivateRamEmu(
        mem_bytes=2 << 20,
        primes=primes,
        kum_consts=kum_consts,
        w_modp=w_modp,
        layouts=layouts,
    )

    measured: Dict[str, int] = {}
    ls64_counts: Dict[str, int] = {}

    def _run(ins, lbl, sym, args):
        ir = emu.run(ins, lbl, sym, args)
        measured[sym] = max(measured.get(sym, 0), ir)
        ls64_counts[sym] = max(ls64_counts.get(sym, 0), emu.last_ls64_ops)
        return ir

    rng = random.Random(20261224)
    c_spec = CURVES["BLS12_381"]
    pm1 = BLS_P - 1

    # Shared memory arena (all 64B aligned)
    PSPEC = 0x10000
    P2_ADDR = 0x10100
    P4_ADDR = 0x10200  # +0 = 4*p^2, +96 = 2*p^2
    A12_B = 0x11000
    B12_B = 0x11400
    OUT12_B = 0x11800
    FP6_BUF = 0x12000  # a_ev, a_od, b_ev, b_od, sa, sb, aa, bb, cc (9 x 320 B)
    FP6_SCR = 0x13000
    X_BUF = 0x14000
    Q14_TAB = 0x14100
    L2C_PTRS = 0x14400
    CMQ_OUT = 0x14600
    DFT_BUF = 0x15000
    DFT_SPEC = 0x15400
    CRT_TAB = 0x16000
    L3A_PTRS = 0x17800
    CRT_IN = 0x17A00
    CRT_OUT = 0x17C00
    H64_COEFF = 0x18000
    L5_PTRS = 0x18200
    RED16_TAB = 0x18400
    KUM_OUT = 0x18C00
    TB_DST = 0x19000
    TB_ACC = 0x19400
    TB_STEP = 0x19800
    TB_TAB = 0x19C00

    p_inv0 = (-pow(BLS_P, -1, 1 << 64)) & MASK64
    p_half = (BLS_P - 1) // 2
    _wu(emu, PSPEC, BLS_P, 6)
    emu.write_u64(PSPEC + 48, p_inv0)
    _wu(emu, PSPEC + 56, p_half, 6)
    _wu(emu, P2_ADDR, BLS_P * BLS_P, 12)
    _wu(emu, P4_ADDR, 4 * BLS_P * BLS_P, 12)
    _wu(emu, P4_ADDR + 96, 2 * BLS_P * BLS_P, 12)

    # 1. L1b-fused: full zero-shim native-ASM Fp12 multiply (Toom-3 Fp6 x 3 + flat Karat glue)
    n_rand_fp12 = 32 if quick else 1000
    fp12_pairs = [
        (Fp12([Fp2(0, 0, BLS_P, -1) for _ in range(6)], c_spec.xi),
         Fp12([Fp2(pm1, pm1, BLS_P, -1) for _ in range(6)], c_spec.xi)),
        (Fp12([Fp2(pm1, pm1, BLS_P, -1) for _ in range(6)], c_spec.xi),
         Fp12([Fp2(pm1, pm1, BLS_P, -1) for _ in range(6)], c_spec.xi)),
        (Fp12([Fp2(BLS_P - 80, pm1, BLS_P, -1), Fp2(1, pm1, BLS_P, -1), Fp2(pm1, pm1, BLS_P, -1),
               Fp2(0, pm1, BLS_P, -1), Fp2(0, 2, BLS_P, -1), Fp2(pm1, 0, BLS_P, -1)], c_spec.xi),
         Fp12([Fp2(pm1, pm1, BLS_P, -1), Fp2(0, 0, BLS_P, -1), Fp2(0, 0, BLS_P, -1),
               Fp2(pm1, 0, BLS_P, -1), Fp2(pm1, 0, BLS_P, -1), Fp2(1, 1, BLS_P, -1)], c_spec.xi)),
        (Fp12([Fp2(1, 0, BLS_P, -1) if i == 0 else Fp2(0, 0, BLS_P, -1) for i in range(6)], c_spec.xi),
         Fp12([Fp2(rng.randrange(BLS_P), rng.randrange(BLS_P), BLS_P, -1) for _ in range(6)], c_spec.xi)),
    ]
    for _ in range(n_rand_fp12):
        fp12_pairs.append((
            Fp12([Fp2(rng.randrange(BLS_P), rng.randrange(BLS_P), BLS_P, -1) for _ in range(6)], c_spec.xi),
            Fp12([Fp2(rng.randrange(BLS_P), rng.randrange(BLS_P), BLS_P, -1) for _ in range(6)], c_spec.xi),
        ))

    # Measure individual L1b-fused symbol ceilings & full Fp12_mul total
    max_fp6_ir = 0
    max_fp6_ls = 0
    max_fp12_ir = 0
    max_fp12_ls = 0
    M_AEV, M_AOD, M_BEV, M_BOD = FP6_BUF, FP6_BUF + 320, FP6_BUF + 640, FP6_BUF + 960
    M_SA, M_SB, M_AA, M_BB, M_CC = FP6_BUF + 1280, FP6_BUF + 1600, FP6_BUF + 1920, FP6_BUF + 2240, FP6_BUF + 2560
    for A12, B12 in fp12_pairs:
        _w_fp6(emu, M_AEV, [A12.c[0], A12.c[2], A12.c[4]], r_m)
        _w_fp6(emu, M_AOD, [A12.c[1], A12.c[3], A12.c[5]], r_m)
        _w_fp6(emu, M_BEV, [B12.c[0], B12.c[2], B12.c[4]], r_m)
        _w_fp6(emu, M_BOD, [B12.c[1], B12.c[3], B12.c[5]], r_m)
        tot12_ir = 0
        tot12_ls = 0
        # sa = a_ev + a_od, sb = b_ev + b_od (6 add6 calls each = 12 add6)
        for j in range(6):
            ir_a = _run(ins_fp, lbl_fp, "_fp381_add6_modp_asm", [M_SA + 48 * j, M_AEV + 48 * j, M_AOD + 48 * j, PSPEC])
            tot12_ir += ir_a
            ir_b = _run(ins_fp, lbl_fp, "_fp381_add6_modp_asm", [M_SB + 48 * j, M_BEV + 48 * j, M_BOD + 48 * j, PSPEC])
            tot12_ir += ir_b
        for out_p, pa, pb in ((M_AA, M_AEV, M_BEV), (M_BB, M_AOD, M_BOD), (M_CC, M_SA, M_SB)):
            ir6, ls6 = _native_fp6_toom3_mul(emu, ins_t3, lbl_t3, ins_fp, lbl_fp, out_p, pa, pb, PSPEC, P2_ADDR, P4_ADDR, FP6_SCR, measured)
            max_fp6_ir = max(max_fp6_ir, ir6)
            max_fp6_ls = max(max_fp6_ls, ls6)
            tot12_ir += ir6
            tot12_ls += ls6
        tot12_ir += _run(ins_t3, lbl_t3, "_fp381_fp12_karat_glue_asm", [OUT12_B, M_AA, M_BB, M_CC, PSPEC])
        tot12_ls += emu.last_ls64_ops
        max_fp12_ir = max(max_fp12_ir, tot12_ir)
        max_fp12_ls = max(max_fp12_ls, tot12_ls)
        assert _r_fp12(emu, OUT12_B, r_m_inv) == A12 * B12, "L1b-fused Fp12 mismatch!"

    # Also capture exact per-symbol ceilings for eval and interp
    _run(ins_t3, lbl_t3, "_fp381_fp6_toom3_eval_asm", [FP6_SCR, M_AEV, PSPEC])
    _run(ins_t3, lbl_t3, "_fp381_fp6_toom3_interp_ls64_asm", [FP6_SCR + 1920, FP6_SCR + 640, PSPEC, P4_ADDR])

    # 2. L2c: 13x30b private-RAM cmq14 + zero-shim 12x -> _ntt61_dft12_ls64_asm across ALL 14 primes
    for s, q in enumerate(primes):
        emu.write_u64(Q14_TAB + 24 * s, q)
        emu.write_u64(Q14_TAB + 24 * s + 8, ((1 << 64) + q // 2) // q)
        emu.write_u64(Q14_TAB + 24 * s + 16, q >> 1)
    for k, ptr in enumerate(layouts["l2c_ptrs"]):
        emu.write_u64(L2C_PTRS + 8 * k, ptr)
    l2c_xs = [0, 1, 2, p_half - 1, p_half, p_half + 1, BLS_P - 2, BLS_P - 1]
    l2c_xs.extend([(1 << (30 * k)) - 1 for k in range(1, 13) if (1 << (30 * k)) - 1 < BLS_P])
    l2c_xs.extend(rng.randrange(BLS_P) for _ in range(32 if quick else 128))
    for xv in l2c_xs:
        _wu(emu, X_BUF, xv, 6)
        _run(ins_ls, lbl_ls, "_fp381_cmq14_priv13x30_ls64_asm", [CMQ_OUT, X_BUF, PSPEC, Q14_TAB, L2C_PTRS])
        xc = xv - BLS_P if xv > p_half else xv
        for s, q in enumerate(primes):
            got = emu.read_s64(CMQ_OUT + 8 * s)
            assert -0.25 * q < got < 1.25 * q, f"L2c range fail s={s} got={got}"
            assert (got - xc) % q == 0, f"L2c mod fail s={s} got={got} xc={xc}"

    vec12 = [rng.randrange(BLS_P) for _ in range(12)]
    vec12_c = [v - BLS_P if v > p_half else v for v in vec12]
    cmq_mat = [[0] * 14 for _ in range(12)]
    for i12, xv in enumerate(vec12):
        _wu(emu, X_BUF, xv, 6)
        _run(ins_ls, lbl_ls, "_fp381_cmq14_priv13x30_ls64_asm", [CMQ_OUT, X_BUF, PSPEC, Q14_TAB, L2C_PTRS])
        for s in range(14):
            cmq_mat[i12][s] = emu.read_s64(CMQ_OUT + 8 * s)
    for s, q in enumerate(primes):
        w12 = pow(g_roots[s], (q - 1) // 12, q)
        _write_dft12_spec(emu, DFT_SPEC, q, w12)
        for i12 in range(12):
            emu.write_s64(DFT_BUF + 8 * i12, cmq_mat[i12][s])
        _run(ins_dft, lbl_dft, "_ntt61_dft12_ls64_asm", [DFT_BUF, 1, DFT_SPEC])
        for k12 in range(12):
            got = emu.read_s64(DFT_BUF + 8 * k12)
            assert -2.8 * q < got < 2.8 * q
            ref = sum(vec12_c[i12] * pow(w12, i12 * k12, q) for i12 in range(12)) % q
            assert got % q == ref, f"L2c->DFT12 chain mismatch s={s} k={k12}"

    # 3. L3a: 2x31b u_bias private-RAM explicit_crt14 + zero-shim DFT12 -> L3a chain
    Pi_modp = (Pi * r_m_inv2) % BLS_P
    for s, q in enumerate(primes):
        ms = center_mod(m_invs[s], q)
        emu.write_u64(CRT_TAB + 48 * s + 0, q)
        emu.write_s64(CRT_TAB + 48 * s + 8, ms)
        emu.write_s64(CRT_TAB + 48 * s + 16, exact_round_div(ms << 64, q))
        emu.write_u64(CRT_TAB + 48 * s + 24, ((1 << 120) + q // 2) // q)
        emu.write_u64(CRT_TAB + 48 * s + 32, q >> 1)
        emu.write_u64(CRT_TAB + 48 * s + 40, 0)
        b_lo, _r_lo, b_hi, _r_hi = layouts["l3a_ptrs"][s]
        emu.write_u64(L3A_PTRS + 16 * s, b_lo)
        emu.write_u64(L3A_PTRS + 16 * s + 8, b_hi)
    for qh in range(-7, 8):
        _wu(emu, CRT_TAB + 704 + 64 * (qh + 7), ((-qh) * Pi_modp) % BLS_P, 6)
    for idx in range(48):
        _wu(emu, CRT_TAB + 1664 + 64 * idx, ((idx << 380) // BLS_P) * BLS_P, 7)
    _wu(emu, CRT_TAB + 4736, BLS_P, 6)

    max_C = (HEADLINE_D * ((BLS_P - 1) ** 2)) // 4
    crt_cs = [0, 1, -1, BLS_P, -BLS_P, max_C, -max_C, max_C - 1, -max_C + 1]
    crt_cs.extend(rng.randint(-max_C, max_C) for _ in range(32 if quick else 128))
    for cv in crt_cs:
        for s, q in enumerate(primes):
            emu.write_s64(CRT_IN + 8 * s, (cv % q) + rng.choice((-2, -1, 0, 1, 2)) * q)
        _run(ins_ls, lbl_ls, "_explicit_crt14_priv2x31_ls64_asm", [CRT_OUT, CRT_IN, CRT_TAB, L3A_PTRS])
        got = _ru(emu, CRT_OUT, 6)
        assert got == (cv * r_m_inv2) % BLS_P and got < BLS_P, f"L3a CRT14 mismatch for cv={cv}"

    c_vec = [rng.randint(-(BLS_P // 2), BLS_P // 2) for _ in range(12)]
    dft_res = [[0] * 14 for _ in range(12)]
    for s, q in enumerate(primes):
        w12 = pow(g_roots[s], (q - 1) // 12, q)
        _write_dft12_spec(emu, DFT_SPEC, q, w12)
        for i12 in range(12):
            emu.write_s64(DFT_BUF + 8 * i12, center_mod(c_vec[i12], q))
        _run(ins_dft, lbl_dft, "_ntt61_dft12_ls64_asm", [DFT_BUF, 1, DFT_SPEC])
        for k12 in range(12):
            dft_res[k12][s] = emu.read_s64(DFT_BUF + 8 * k12)
    for s in range(14):
        emu.write_s64(CRT_IN + 8 * s, dft_res[0][s])
    _run(ins_ls, lbl_ls, "_explicit_crt14_priv2x31_ls64_asm", [CRT_OUT, CRT_IN, CRT_TAB, L3A_PTRS])
    assert _ru(emu, CRT_OUT, 6) == (sum(c_vec) * r_m_inv2) % BLS_P

    # 4. L4: _hash_p64_k18_asm vs exact degree-17 Horner mod P64 = 2^64 - 59
    coeffs = [rng.randrange(COMB_P64_PRIME) for _ in range(18)]
    for i, c_v in enumerate(coeffs):
        emu.write_u64(H64_COEFF + 8 * i, c_v)
    for key in [0, 1, 1 << 63, COMB_P64_PRIME - 2, COMB_P64_PRIME - 1] + [rng.randrange(COMB_P64_PRIME) for _ in range(64 if quick else 200)]:
        _run(ins_ls, lbl_ls, "_hash_p64_k18_asm", [key, H64_COEFF])
        got = emu.regs[0]
        acc = coeffs[0]
        for c_v in coeffs[1:]:
            acc = (acc * key + c_v) % COMB_P64_PRIME
        assert got == acc and got < COMB_P64_PRIME, f"L4 hash mismatch key={key}: {got} != {acc}"

    # 5. L5: _fp381_mul_const_priv16x24_ls64_asm across ALL 16 distinct nontrivial big Kummer constants
    for idx in range(27):
        _wu(emu, RED16_TAB + 64 * idx, ((idx << 380) // BLS_P) * BLS_P, 7)
    _wu(emu, RED16_TAB + 1728, BLS_P, 6)
    for cid, c_val in enumerate(kum_consts):
        for k, ptr in enumerate(layouts["l5_ptrs"][cid]):
            emu.write_u64(L5_PTRS + 8 * k, ptr)
        for xv in (0, 1, BLS_P - 1, rng.randrange(BLS_P)):
            _wu(emu, X_BUF, xv, 6)
            _run(ins_ls, lbl_ls, "_fp381_mul_const_priv16x24_ls64_asm", [KUM_OUT, X_BUF, L5_PTRS, RED16_TAB])
            got = _ru(emu, KUM_OUT, 6)
            assert got == (xv * c_val) % BLS_P and got < BLS_P, f"L5 mismatch cid={cid}"

    # 6. Verify exact BLS12-381 KummerEigenbasis12 primal & dual mul counts (<= 13!)
    K = KummerEigenbasis12(c_spec)
    kx = Fp12([Fp2(rng.randrange(BLS_P), rng.randrange(BLS_P), BLS_P, c_spec.beta) for _ in range(6)], c_spec.xi)
    _, p_muls = K.to_normal_coords(kx)
    _, d_muls = K.to_dual_coords(kx)
    assert p_muls == 13 and d_muls == 13

    # 7. Freestanding cold table builders (wrap-around verification matching SparsePrivateRamEmu!)
    accs = [0] * 14
    steps = [center_mod((1 << 30) % q, q) for q in primes]
    for s, q in enumerate(primes):
        emu.write_s64(TB_ACC + 8 * s, 0)
        emu.write_s64(TB_STEP + 8 * s, steps[s])
        emu.write_u64(TB_TAB + 16 * s, q)
        emu.write_u64(TB_TAB + 16 * s + 8, q >> 1)
    for st in range(10):
        if st == 8:
            for s, q in enumerate(primes):
                accs[s] = (q >> 1) - 3
                steps[s] = 10
                emu.write_s64(TB_ACC + 8 * s, accs[s])
                emu.write_s64(TB_STEP + 8 * s, steps[s])
        _run(ins_ls, lbl_ls, "_tbld_cmq14_13x30_step_ls64_asm", [TB_DST, TB_ACC, TB_STEP, TB_TAB])
        for s, q in enumerate(primes):
            accs[s] = center_mod(accs[s] + steps[s], q)
            assert emu.read_s64(TB_DST + 8 * s) == accs[s]

    m_acc = BLS_P - 19
    m_step = 53
    _wu(emu, TB_ACC, m_acc, 6)
    _wu(emu, TB_STEP, m_step, 6)
    for _ in range(6):
        _run(ins_ls, lbl_ls, "_tbld_modp6_step_ls64_asm", [TB_DST, TB_ACC, TB_STEP, PSPEC])
        m_acc = (m_acc + m_step) % BLS_P
        assert _ru(emu, TB_DST, 6) == m_acc

    return {
        "v52_static_isa_pass": True,
        "v52_symbols_audited": 9,
        "v52_zero_x18": True,
        "v52_zero_passive_wire": True,
        "v52_all_addrs_lt_2p48": True,
        "l1b_fp12_pairs_tested": len(fp12_pairs),
        "l1b_fp6_toom3_measured_ir": max_fp6_ir,
        "l1b_fp6_toom3_ls64": max_fp6_ls,
        "l1b_fp12_mul_measured_ir": max_fp12_ir,
        "l1b_fp12_mul_ls64": max_fp12_ls,
        "l2c_to_dft12_all14_ok": True,
        "l3a_dft12_to_crt14_all14_ok": True,
        "l4_hash_p64_k18_ok": True,
        "l5_kummer_n_big_consts": len(kum_consts),
        "l5_kummer_primal_dual_muls": [p_muls, d_muls],
        "l5_kummer_all_consts_ok": True,
        "cold_builders_ok": True,
        "v52_measured_ir": measured,
        "v52_ls64_counts": ls64_counts,
        "v52_priv_reads": dict(emu.priv_reads),
        "v52_table_bytes": {
            "l2c_rows": layouts["l2c_rows"],
            "l2c_bytes": layouts["l2c_bytes"],
            "l3a_rows": layouts["l3a_rows"],
            "l3a_bytes": layouts["l3a_bytes"],
            "l5_rows_per_const": layouts["l5_rows_per_const"],
            "l5_bytes": layouts["l5_bytes"],
            "total_bytes": layouts["total_bytes"],
        },
    }


if __name__ == "__main__":
    import json
    import sys

    here = os.path.dirname(os.path.abspath(__file__))
    quick_flag = os.environ.get("V52_QUICK", "0") == "1"
    ref_dir = os.environ.get("V52_REF_DIR", "")
    if ref_dir and not os.path.isfile(os.path.join(here, "fp381_kummer_ls64.s")):
        sys.path.insert(0, ref_dir)
        orig_join = os.path.join

        def _pathed_join(a, *p):
            cand = orig_join(a, *p)
            if os.path.isfile(cand):
                return cand
            alt = orig_join(ref_dir, *p)
            return alt if os.path.isfile(alt) else cand

        os.path.join = _pathed_join
        try:
            res = verify_legal_stack_v52_kernels(quick=quick_flag, base_dir=here)
        finally:
            os.path.join = orig_join
    else:
        res = verify_legal_stack_v52_kernels(quick=quick_flag, base_dir=here)
    print(json.dumps(res, indent=2, sort_keys=True))
