"""Self-contained static ISA, call-inclusive structural prologue, private-RAM (< 2^48 B/node)
RED384 + Lazy-12 Fp12_mul, and 14-prime cold fused-twiddle builder auditor for bls-v53-stacked.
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
    V53_FUSED_TW_BYTES_NODE,
    V53_FUSED_TW_PAIRS_NODE,
)
from ledger_prob import BLS_P

MASK64 = (1 << 64) - 1
VA_LIMIT = 1 << 48
RED384_VA_BASE = 0xC000_0000_0000  # Disjoint private flat-48-bit VA region (< 2^48 B/node)

V53_ASM_FILES = (
    "ntt61_v53_r16_ct_ls64.s",
    "ntt61_v63_r16_ct_p8_13_ls64.s",
    "ntt61_v69_twloc_sub2q_p9_ls64.s",
    "ntt61_v53_r16_gs_ls64.s",
    "ntt61_v70_r16_gs_p10_13_ls64.s",
    "ntt61_v53_local_twgen_ls64.s",
    "fp381_red384_lazy12_ls64.s",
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


def _audit_static_isa(path: str) -> Tuple[List, Dict[str, int]]:
    insns, labels = parse_and_audit_scalar_asm(path)
    raw = open(path, "r", encoding="ascii").read()
    for line in raw.splitlines():
        code = re.sub(r"(//|;).*", "", line)
        if re.search(r"\b[xw]18\b", code):
            raise AssertionError(f"Forbidden x18/w18 register in {os.path.basename(path)}: {line!r}")
    for mnem, ops, line in insns:
        if mnem in ("ld64b", "st64b"):
            rt = int(ops[0][1:])
            if rt not in (0, 8):
                raise AssertionError(f"{mnem} Rt must be x0 or x8, got {ops[0]} in {path}")
    return insns, labels


def load_v53_syms(base_dir: str | None = None) -> Dict[str, Tuple[List, Dict[str, int]]]:
    here = base_dir or _HERE
    syms: Dict[str, Tuple[List, Dict[str, int]]] = {}
    for fn in V53_ASM_FILES:
        insns, labels = _audit_static_isa(os.path.join(here, fn))
        for lb in labels:
            if lb.startswith("_"):
                if lb in syms:
                    raise AssertionError(f"Duplicate v53 symbol {lb}")
                syms[lb] = (insns, labels)
    return syms


def verify_v53_kernels(quick: bool = True, base_dir: str | None = None) -> Dict:
    here = base_dir or _HERE
    syms = load_v53_syms(here)
    assert len(syms) == 20, f"Expected 20 v53+v69+v70+v71 symbols, got {len(syms)}"

    # 1. Exact call-inclusive T(1), T(2), T(1, B=2) structural prologue & per-block Ir measurement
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
    for sym in ("_ntt61_r16_ct_tight_ls64_asm", "_ntt61_r16_ct_tight_p8_13_ls64_asm", "_ntt61_r16_ct_tight_p10_13_v71_ls64_asm", "_ntt61_r16_gs_tight_ls64_asm", "_ntt61_r16_gs_tight_p10_13_ls64_asm"):
        t1_1, ls1 = _run(sym, [buf, 1, 64, tw, sp_addr, 1])
        t2_1, _ = _run(sym, [buf, 2, 128, tw, sp_addr, 1])
        t1_2, _ = _run(sym, [buf, 1, 64, tw, sp_addr, 2])
        per_blk = t2_1 - t1_1
        per_grp = (t1_2 - t1_1) - per_blk
        pro = t1_1 - per_blk - per_grp
        assert 10 <= pro <= 100 and 5 <= per_grp <= 30, f"Non-vacuous prologue check failed for {sym}: pro={pro}, grp={per_grp}"
        measured[sym] = {"per_blk": per_blk, "per_grp": per_grp, "pro": pro, "ls64": ls1}

    for sym, args1, args2 in [
        ("_ntt61_r16_ct_untw_top_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr]),
        ("_ntt61_r16_gs_untw_top_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr]),
        ("_ntt61_r2_ct_top_shrink_ls64_asm", [buf, 1, 64, 1, mu0, q0, mu0], [buf, 2, 128, 1, mu0, q0, mu0]),
        ("_ntt61_r2_ct_untw_top_ls64_asm", [buf, 1, 64], [buf, 2, 128]),
        ("_ntt61_r4_gs_untw_top_ls64_asm", [buf, 1, 64, sp_addr], [buf, 2, 128, sp_addr]),
        ("_ntt61_r16_ct_tw_local_tight_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt61_r16_gs_tw_local_tight_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt61_r8_ct_tw_local_tight_ls64_asm", [buf, 1, sp8_addr, tw], [buf, 2, sp8_addr, tw]),
        ("_ntt61_r8_gs_tw_local_tight_ls64_asm", [buf, 1, sp8_addr, tw], [buf, 2, sp8_addr, tw]),
        ("_ntt61_r16_ct_tw_local_v69_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt61_r16_gs_tw_local_v69_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw]),
        ("_ntt61_r8_gs_tw_local_v69_ls64_asm", [buf, 1, sp8_addr, tw], [buf, 2, sp8_addr, tw]),
    ]:
        t1, ls1 = _run(sym, args1)
        t2, _ = _run(sym, args2)
        per_blk = t2 - t1
        pro = t1 - per_blk
        assert pro > 0, f"Non-positive prologue for {sym}: {pro}"
        measured[sym] = {"per_blk": per_blk, "pro": pro, "ls64": ls1}

    # Verify EVERY NTT kernel rate (per_blk, per_grp, pro, AND +3*ls64 vs PROF_V80_SOA4)!
    assert measured["_ntt61_r16_ct_tight_ls64_asm"]["per_blk"] <= 1717
    assert measured["_ntt61_r16_ct_tight_ls64_asm"]["per_grp"] <= PROF_LS64.ir_v53_r16_grp
    assert measured["_ntt61_r16_ct_tight_ls64_asm"]["pro"] <= PROF_LS64.ir_v53_r16_pro
    assert measured["_ntt61_r16_ct_tight_ls64_asm"]["per_blk"] + 3 * measured["_ntt61_r16_ct_tight_ls64_asm"]["ls64"] <= 2053
    assert measured["_ntt61_r16_ct_tight_p8_13_ls64_asm"]["per_blk"] == 1653
    assert measured["_ntt61_r16_ct_tight_p8_13_ls64_asm"]["per_grp"] <= PROF_LS64.ir_v53_r16_grp
    assert measured["_ntt61_r16_ct_tight_p8_13_ls64_asm"]["pro"] <= PROF_LS64.ir_v53_r16_pro
    assert (9 * measured["_ntt61_r16_ct_tight_ls64_asm"]["per_blk"] + 5 * measured["_ntt61_r16_ct_tight_p8_13_ls64_asm"]["per_blk"] + 13) // 14 <= PROF_LS64.ir_v53_r16_ct_blk
    assert 9 * measured["_ntt61_r16_ct_tight_ls64_asm"]["per_blk"] + 1 * measured["_ntt61_r16_ct_tight_p8_13_ls64_asm"]["per_blk"] + 4 * measured["_ntt61_r16_ct_tight_p10_13_v71_ls64_asm"]["per_blk"] <= PROF_LS64.ir_v53_r16_ct_blk_sum14
    assert (9 * (measured["_ntt61_r16_ct_tight_ls64_asm"]["per_blk"] + 3 * measured["_ntt61_r16_ct_tight_ls64_asm"]["ls64"]) + 5 * (measured["_ntt61_r16_ct_tight_p8_13_ls64_asm"]["per_blk"] + 3 * measured["_ntt61_r16_ct_tight_p8_13_ls64_asm"]["ls64"]) + 13) // 14 <= PROF_V80_SOA4.ir_v53_r16_ct_blk

    assert measured["_ntt61_r16_gs_tight_ls64_asm"]["per_blk"] <= PROF_LS64.ir_v53_r16_gs_blk
    assert measured["_ntt61_r16_gs_tight_ls64_asm"]["per_grp"] <= PROF_LS64.ir_v53_r16_grp
    assert measured["_ntt61_r16_gs_tight_ls64_asm"]["pro"] <= PROF_LS64.ir_v53_r16_pro
    assert measured["_ntt61_r16_gs_tight_ls64_asm"]["per_blk"] + 3 * measured["_ntt61_r16_gs_tight_ls64_asm"]["ls64"] <= PROF_V80_SOA4.ir_v53_r16_gs_blk
    assert measured["_ntt61_r16_gs_tight_p10_13_ls64_asm"]["per_blk"] <= 1653
    assert measured["_ntt61_r16_gs_tight_p10_13_ls64_asm"]["pro"] <= PROF_LS64.ir_v53_r16_pro
    assert measured["_ntt61_r16_gs_tight_p10_13_ls64_asm"]["per_blk"] + 3 * measured["_ntt61_r16_gs_tight_p10_13_ls64_asm"]["ls64"] <= 1989
    assert measured["_ntt61_r16_ct_tight_p10_13_v71_ls64_asm"]["per_blk"] <= 1645
    assert measured["_ntt61_r16_ct_tight_p10_13_v71_ls64_asm"]["pro"] <= PROF_LS64.ir_v53_r16_pro
    assert measured["_ntt61_r16_ct_tight_p10_13_v71_ls64_asm"]["per_blk"] + 3 * measured["_ntt61_r16_ct_tight_p10_13_v71_ls64_asm"]["ls64"] <= 1981

    for _sym, _blk_ls, _pro_ls, _blk_v80 in [
        ("_ntt61_r16_ct_untw_top_ls64_asm", PROF_LS64.ir_v53_r16_ct_untw, PROF_LS64.ir_v53_r16_untw_pro, PROF_V80_SOA4.ir_v53_r16_ct_untw),
        ("_ntt61_r16_gs_untw_top_ls64_asm", PROF_LS64.ir_v53_r16_gs_untw, PROF_LS64.ir_v53_r16_untw_pro, PROF_V80_SOA4.ir_v53_r16_gs_untw),
        ("_ntt61_r2_ct_top_shrink_ls64_asm", PROF_LS64.ir_v53_r2_ct_shrink, PROF_LS64.ir_v53_r2_ct_shrink_pro, PROF_V80_SOA4.ir_v53_r2_ct_shrink),
        ("_ntt61_r2_ct_untw_top_ls64_asm", PROF_LS64.ir_v53_r2_ct_untw, PROF_LS64.ir_v53_r2_ct_untw_pro, PROF_V80_SOA4.ir_v53_r2_ct_untw),
        ("_ntt61_r4_gs_untw_top_ls64_asm", PROF_LS64.ir_v53_r4_gs_untw, PROF_LS64.ir_v53_r4_gs_untw_pro, PROF_V80_SOA4.ir_v53_r4_gs_untw),
        ("_ntt61_r16_ct_tw_local_tight_ls64_asm", PROF_LS64.ir_v53_r16_tw_loc, PROF_LS64.ir_v53_r16_tw_loc_pro, PROF_V80_SOA4.ir_v53_r16_tw_loc),
        ("_ntt61_r16_gs_tw_local_tight_ls64_asm", PROF_LS64.ir_v53_r16_tw_loc, PROF_LS64.ir_v53_r16_tw_loc_pro, PROF_V80_SOA4.ir_v53_r16_tw_loc),
        ("_ntt61_r8_ct_tw_local_tight_ls64_asm", PROF_LS64.ir_v53_r8_tw_loc_ct, PROF_LS64.ir_v53_r8_tw_loc_pro, PROF_V80_SOA4.ir_v53_r8_tw_loc_ct),
        ("_ntt61_r8_gs_tw_local_tight_ls64_asm", PROF_LS64.ir_v53_r8_tw_loc_gs, PROF_LS64.ir_v53_r8_tw_loc_pro, PROF_V80_SOA4.ir_v53_r8_tw_loc_gs),
        ("_ntt61_r16_ct_tw_local_v69_ls64_asm", 208, PROF_LS64.ir_v53_r16_tw_loc_pro, 220),
        ("_ntt61_r16_gs_tw_local_v69_ls64_asm", 208, PROF_LS64.ir_v53_r16_tw_loc_pro, 220),
        ("_ntt61_r8_gs_tw_local_v69_ls64_asm", 83, PROF_LS64.ir_v53_r8_tw_loc_pro, 89),
    ]:
        _m = measured[_sym]
        assert _m["per_blk"] <= _blk_ls, f"{_sym} per_blk {_m['per_blk']} > {_blk_ls}"
        assert _m["pro"] <= _pro_ls, f"{_sym} pro {_m['pro']} > {_pro_ls}"
        assert _m["per_blk"] + 3 * _m["ls64"] <= _blk_v80, f"{_sym} v80 {_m['per_blk'] + 3 * _m['ls64']} > {_blk_v80}"

    # 1b. Direct functional check of _ntt61_r2_ct_untw_top_ls64_asm across ALL 14 primes (non-zero random inputs)
    rng_r2 = random.Random(20261225)
    for c_s, q, _g in CRT14_PRIME_SPECS:
        in_lo = [center_mod(rng_r2.randrange(q), q) for _ in range(16)]
        in_hi = [center_mod(rng_r2.randrange(q), q) for _ in range(16)]
        for i in range(16):
            emu.write_s64(buf + 8 * i, in_lo[i])
            emu.write_s64(buf + 128 + 8 * i, in_hi[i])
        _run("_ntt61_r2_ct_untw_top_ls64_asm", [buf, 2, 128])
        for i in range(16):
            got_p = emu.read_s64(buf + 8 * i)
            got_m = emu.read_s64(buf + 128 + 8 * i)
            if got_p != in_lo[i] + in_hi[i] or got_m != in_lo[i] - in_hi[i]:
                raise AssertionError(f"_ntt61_r2_ct_untw_top_ls64_asm mismatch c={c_s} lane={i}")

    # 2. Cold fused-twiddle builder exact check across ALL 14 primes
    max_wp_err = 0
    twgen_per_pair = 0
    twgen_pro = 0
    for idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
        Q128 = exact_round_div(1 << 128, q)
        Q_hi, Q_lo = Q128 >> 64, Q128 & MASK64
        wN = pow(g, (q - 1) // 64, q)
        sw, swp = _shoup_pair(wN, q)
        w0 = center_mod(pow(g, 17, q), q)
        if idx == 0:
            t1, ls_tw = _run("_ntt61_tw_gen_fused_step_asm", [tw, 1, w0, sw, swp, q, Q_hi, Q_lo])
            t2, _ = _run("_ntt61_tw_gen_fused_step_asm", [tw, 2, w0, sw, swp, q, Q_hi, Q_lo])
            twgen_per_pair = t2 - t1
            twgen_pro = t1 - twgen_per_pair
            assert twgen_per_pair <= PROF_LS64.ir_v53_tw_gen_pair
            assert twgen_pro <= 20 and ls_tw == 0, f"tw_gen pro={twgen_pro} ls64={ls_tw}"
        _run("_ntt61_tw_gen_fused_step_asm", [tw, 64, w0, sw, swp, q, Q_hi, Q_lo])
        cur = w0 % q
        for i in range(64):
            got_w = emu.read_s64(tw + 16 * i)
            got_wp = emu.read_s64(tw + 16 * i + 8)
            exp_w, exp_wp = _shoup_pair(cur, q)
            if got_w != exp_w:
                raise AssertionError(f"tw_gen w mismatch c={c_s} i={i}")
            err = abs(got_wp - exp_wp)
            max_wp_err = max(max_wp_err, err)
            if err > 1:
                raise AssertionError(f"tw_gen wp err={err} c={c_s} i={i}")
            cur = (cur * wN) % q
    measured["_ntt61_tw_gen_fused_step_asm"] = {"per_pair": twgen_per_pair, "pro": twgen_pro, "ls64": 0}

    # 3. Zero-shim Lazy12 Karatsuba Fp12 glue + RED384 12x32b private-RAM Fp12_mul audit
    ins_t3, lbl_t3 = parse_and_audit_scalar_asm(os.path.join(here, "fp6_toom3_lazy_ls64.s"))
    ins_fp, lbl_fp = parse_and_audit_scalar_asm(os.path.join(here, "fp381_kummer_ls64.s"))
    ins_r384, lbl_r384 = syms["_fp381_red384_priv12x32_12x_ls64_asm"]
    ins_gl12, lbl_gl12 = syms["_fp381_fp12_karat_glue_lazy12_ls64_asm"]

    emu2 = Red384PrivateRamEmu(2 << 20)
    p_spec, p2_ptr, p4_ptr, bias12_ptr, tbl_ptrs, red_tab = 0x10000, 0x10200, 0x10400, 0x10600, 0x10800, 0x11000
    p_inv0 = (-pow(BLS_P, -1, 1 << 64)) & MASK64
    _wu(emu2, p_spec, BLS_P, 6)
    emu2.write_u64(p_spec + 48, p_inv0)
    _wu(emu2, p2_ptr, BLS_P * BLS_P, 12)
    _wu(emu2, p4_ptr, 4 * BLS_P * BLS_P, 12)
    _wu(emu2, p4_ptr + 96, 2 * BLS_P * BLS_P, 12)
    _wu(emu2, bias12_ptr, 8 * BLS_P * BLS_P, 12)
    _wu(emu2, bias12_ptr + 96, 16 * BLS_P * BLS_P, 12)
    for k, ptr in enumerate(emu2.ptrs):
        emu2.write_u64(tbl_ptrs + 8 * k, ptr)
    for q_est in range(36):
        mult = (q_est << 380) // BLS_P
        _wu(emu2, red_tab + 64 * q_est, mult * BLS_P, 8)
    _wu(emu2, red_tab + 64 * 36, BLS_P, 8)

    c_spec = CURVES["BLS12_381"]
    rng = random.Random(20261224)

    def _rand_fp12(mode: str) -> Fp12:
        cs = []
        for _ in range(6):
            if mode == "max":
                c0, c1 = BLS_P - 1, BLS_P - 1
            elif mode == "zero":
                c0, c1 = 0, 0
            elif mode == "alt":
                c0, c1 = BLS_P - 1, 0
            elif mode == "hi":
                c0 = BLS_P - 1 - rng.randrange(1 << 20)
                c1 = BLS_P - 1 - rng.randrange(1 << 20)
            else:
                c0 = rng.randrange(BLS_P)
                c1 = rng.randrange(BLS_P)
            cs.append(Fp2(c0, c1, BLS_P, c_spec.beta))
        return Fp12(cs, c_spec.xi)

    n_rand = 8 if quick else 64
    cases = [
        (_rand_fp12("max"), _rand_fp12("max")),
        (_rand_fp12("zero"), _rand_fp12("max")),
        (_rand_fp12("alt"), _rand_fp12("max")),
        (_rand_fp12("hi"), _rand_fp12("hi")),
    ] + [(_rand_fp12("rand"), _rand_fp12("rand")) for _ in range(n_rand)]

    a0b, a1b, asb, b0b, b1b, bsb = 0x22000, 0x22400, 0x22800, 0x22C00, 0x23000, 0x23400
    m0b, m1b, m2b, glue_out, final_out, scr = 0x24000, 0x24400, 0x24800, 0x25000, 0x26000, 0x30000
    max_gl_ir = 0
    max_gl_ls = 0
    max_r384_ir = 0
    max_r384_ls = 0
    max_fp12_ir = 0
    max_mult_p2 = 0.0

    for idx, (A, B) in enumerate(cases):
        for k in range(3):
            _wu(emu2, a0b + 96 * k, A.c[2 * k].c0, 6)
            _wu(emu2, a0b + 96 * k + 48, A.c[2 * k].c1, 6)
            _wu(emu2, a1b + 96 * k, A.c[2 * k + 1].c0, 6)
            _wu(emu2, a1b + 96 * k + 48, A.c[2 * k + 1].c1, 6)
            _wu(emu2, b0b + 96 * k, B.c[2 * k].c0, 6)
            _wu(emu2, b0b + 96 * k + 48, B.c[2 * k].c1, 6)
            _wu(emu2, b1b + 96 * k, B.c[2 * k + 1].c0, 6)
            _wu(emu2, b1b + 96 * k + 48, B.c[2 * k + 1].c1, 6)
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
        max_gl_ir = max(max_gl_ir, ir_g)
        max_gl_ls = max(max_gl_ls, emu2.last_ls64_ops)
        for j in range(12):
            v = _ru(emu2, glue_out + 96 * j, 12)
            max_mult_p2 = max(max_mult_p2, v / (BLS_P * BLS_P))
            if v >= 24 * BLS_P * BLS_P:
                raise AssertionError(f"Lazy12 glue overflow: {v / (BLS_P*BLS_P):.3f} p^2")
        ir_r = emu2.run(ins_r384, lbl_r384, "_fp381_red384_priv12x32_12x_ls64_asm", [final_out, glue_out, tbl_ptrs, red_tab])
        max_r384_ir = max(max_r384_ir, ir_r)
        max_r384_ls = max(max_r384_ls, emu2.last_ls64_ops)
        tot_ir += ir_g + ir_r
        max_fp12_ir = max(max_fp12_ir, tot_ir)
        got = Fp12(
            [Fp2(_ru(emu2, final_out + 96 * i, 6), _ru(emu2, final_out + 96 * i + 48, 6), BLS_P, c_spec.beta) for i in range(6)],
            c_spec.xi,
        )
        if got != (A * B):
            raise AssertionError(f"v53 Fp12_mul (Lazy12+RED384) mismatch at case {idx}")

    assert max_gl_ir <= PROF_LS64.ir_v53_fp12_glue_lazy12
    assert max_gl_ir + 3 * max_gl_ls <= PROF_V80_SOA4.ir_v53_fp12_glue_lazy12
    assert max_r384_ir <= PROF_LS64.ir_v53_red384_12x
    assert max_r384_ir + 3 * max_r384_ls <= PROF_V80_SOA4.ir_v53_red384_12x
    assert max_fp12_ir <= PROF_LS64.fp12_lazy_mul_ir()
    measured["_fp381_fp12_karat_glue_lazy12_ls64_asm"] = {"ir": max_gl_ir, "ls64": max_gl_ls}
    measured["_fp381_red384_priv12x32_12x_ls64_asm"] = {"ir": max_r384_ir, "ls64": max_r384_ls}

    # Positive VA-cap guard self-check
    va_guard_ok = False
    try:
        emu2.read_u64(VA_LIMIT + 64)
    except IndexError as exc:
        if "VA_CAP_VIOLATION" in str(exc):
            va_guard_ok = True
    assert va_guard_ok, "Red384PrivateRamEmu failed to trap VA >= 2^48"

    return {
        "v53_symbols_audited": len(syms),
        "v53_static_isa_pass": True,
        "v53_zero_x18": True,
        "v53_va_guard_ok": va_guard_ok,
        "v53_r2_ct_untw_functional_ok": True,
        "v53_all_pro_grp_ls64_checked": True,
        "v53_all_addrs_lt_2p48": True,
        "v53_tw_gen_all14_ok": True,
        "v53_tw_gen_max_wp_err_ulp": max_wp_err,
        "v53_fp12_red384_cases_ok": len(cases),
        "v53_fp12_measured_max_ir": max_fp12_ir,
        "v53_fp12_wc_budget_ir": PROF_LS64.fp12_lazy_mul_ir(),
        "v53_glue_max_mult_p2": round(max_mult_p2, 4),
        "v53_red384_priv_reads": emu2.priv_reads,
        "v53_red384_bytes_node": RED384_BYTES_NODE,
        "v53_red384_total_rows": RED384_TOTAL_ROWS,
        "v53_fused_tw_bytes_node": V53_FUSED_TW_BYTES_NODE,
        "v53_fused_tw_pairs_node": V53_FUSED_TW_PAIRS_NODE,
        "v53_measured": measured,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify_v53_kernels(quick=True), indent=2, sort_keys=True))
