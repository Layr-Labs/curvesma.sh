#!/usr/bin/env python3
"""Self-contained verification, ARMv8-A scalar simulator, and exact rational expected-work ledger for rho1024-dp-gated-v3."""

from __future__ import annotations

import hashlib
import json
import math
import random
import re
import sys
from fractions import Fraction
from pathlib import Path

P256_P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
P256_R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
P256_A = (P256_P - 3) % P256_P
P256_B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
P256_GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
P256_GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
P256_G = (P256_GX, P256_GY)
P256_R256 = (1 << 256) % P256_P
P256_RINV = pow(1 << 256, -1, P256_P)

MASK64 = (1 << 64) - 1
EXPECTED_ASM_SHA256 = "f04b38c270cc3e38c951de34686e84f1ecc120c9cba7cee40b1f2cda8270b957"

ALLOWED_OPCODES = frozenset({
    "mul", "umulh", "add", "adds", "adc", "adcs", "sub", "subs", "sbc", "sbcs",
    "lsl", "lsr", "and", "orr", "eor", "mov", "movz", "movk", "csel", "csinv",
    "ldr", "ldp", "str", "stp", "cbz", "cbnz", "tbnz", "b", "b.ne", "bl", "ret",
})

def fp_sub_inline(a, b, t0, t1, t2):
    """a = (a - b) mod p (canonical [0, p-1] when a, b in [0, p-1]). Exactly 11 instructions."""
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return [
        f"    subs  {a0}, {a0}, {b0}",
        f"    sbcs  {a1}, {a1}, {b1}",
        f"    sbcs  {a2}, {a2}, {b2}",
        f"    sbcs  {a3}, {a3}, {b3}",
        f"    sbc   {t0}, xzr, xzr",
        f"    and   {t1}, {t0}, x25",
        f"    and   {t2}, {t0}, x26",
        f"    adds  {a0}, {a0}, {t0}",
        f"    adcs  {a1}, {a1}, {t1}",
        f"    adcs  {a2}, {a2}, xzr",
        f"    adc   {a3}, {a3}, {t2}",
    ]


def _mont_red_4steps():
    """Exact 28-instruction 4-step Montgomery reduction of (x8..x11) using shifted-register subs/adds."""
    out = []
    rot = [("x8", "x9", "x10", "x11"), ("x9", "x10", "x11", "x8"),
           ("x10", "x11", "x8", "x9"), ("x11", "x8", "x9", "x10")]
    for s0, s1, s2, s3 in rot:
        out += [
            f"    lsr   x17, {s0}, #32",
            f"    subs  x19, {s0}, {s0}, lsl #32",
            f"    sbc   x20, {s0}, x17",
            f"    adds  {s1}, {s1}, {s0}, lsl #32",
            f"    adcs  {s2}, {s2}, x17",
            f"    adcs  {s3}, {s3}, x19",
            f"    adc   {s0}, x20, xzr",
        ]
    return out


def _mul_4x4():
    """Exact 63-instruction 4x4 -> 8-limb schoolbook multiply (x0..x3)*(x4..x7) -> (x8..x15)."""
    return [
        "    mul   x8,  x0, x4",
        "    mul   x9,  x0, x5",
        "    mul   x10, x0, x6",
        "    mul   x11, x0, x7",
        "    umulh x16, x0, x4",
        "    umulh x17, x0, x5",
        "    umulh x19, x0, x6",
        "    umulh x12, x0, x7",
        "    adds  x9,  x9,  x16",
        "    adcs  x10, x10, x17",
        "    adcs  x11, x11, x19",
        "    adc   x12, x12, xzr",
        "    mul   x16, x1, x4",
        "    mul   x17, x1, x5",
        "    mul   x19, x1, x6",
        "    mul   x20, x1, x7",
        "    adds  x9,  x9,  x16",
        "    adcs  x10, x10, x17",
        "    adcs  x11, x11, x19",
        "    adcs  x12, x12, x20",
        "    adc   x13, xzr, xzr",
        "    umulh x16, x1, x4",
        "    umulh x17, x1, x5",
        "    umulh x19, x1, x6",
        "    umulh x20, x1, x7",
        "    adds  x10, x10, x16",
        "    adcs  x11, x11, x17",
        "    adcs  x12, x12, x19",
        "    adc   x13, x13, x20",
        "    mul   x16, x2, x4",
        "    mul   x17, x2, x5",
        "    mul   x19, x2, x6",
        "    mul   x20, x2, x7",
        "    adds  x10, x10, x16",
        "    adcs  x11, x11, x17",
        "    adcs  x12, x12, x19",
        "    adcs  x13, x13, x20",
        "    adc   x14, xzr, xzr",
        "    umulh x16, x2, x4",
        "    umulh x17, x2, x5",
        "    umulh x19, x2, x6",
        "    umulh x20, x2, x7",
        "    adds  x11, x11, x16",
        "    adcs  x12, x12, x17",
        "    adcs  x13, x13, x19",
        "    adc   x14, x14, x20",
        "    mul   x16, x3, x4",
        "    mul   x17, x3, x5",
        "    mul   x19, x3, x6",
        "    mul   x20, x3, x7",
        "    adds  x11, x11, x16",
        "    adcs  x12, x12, x17",
        "    adcs  x13, x13, x19",
        "    adcs  x14, x14, x20",
        "    adc   x15, xzr, xzr",
        "    umulh x16, x3, x4",
        "    umulh x17, x3, x5",
        "    umulh x19, x3, x6",
        "    umulh x20, x3, x7",
        "    adds  x12, x12, x16",
        "    adcs  x13, x13, x17",
        "    adcs  x14, x14, x19",
        "    adc   x15, x15, x20",
    ]


def _reduce_256():
    """Exact 11-instruction add V4+Thi and conditional -p on carry out of 2^256 (output in [0, 2^256-1])."""
    return [
        "    adds  x0,  x8,  x12",
        "    adcs  x1,  x9,  x13",
        "    adcs  x2,  x10, x14",
        "    adcs  x3,  x11, x15",
        "    csinv x16, xzr, xzr, cc",
        "    and   x17, x16, x25",
        "    and   x19, x16, x26",
        "    subs  x0,  x0,  x16",
        "    sbcs  x1,  x1,  x17",
        "    sbcs  x2,  x2,  xzr",
        "    sbc   x3,  x3,  x19",
    ]


def _reduce_canon():
    """Exact 14-instruction add V4+Thi and canonical conditional -p (output in [0, p-1] for inputs < p or semi-red)."""
    # Note: for inputs in [0, 2^256-1], V4 + Thi <= (2^256-1)^2/2^256 + p < 2^256 + p < 2p + 2^224.
    # For canonical output when one input is in [0, 2^256-1] and the other is in [0, p-1]:
    # (2^256 - 1)(p - 1) + (2^256 - 1)p < 2^256 * (2p - 1) => (T + m*p)/2^256 < 2p!
    # So ONE conditional subtraction of p ALWAYS yields canonical [0, p-1]!
    return [
        "    adds  x0,  x8,  x12",
        "    adcs  x1,  x9,  x13",
        "    adcs  x2,  x10, x14",
        "    adcs  x3,  x11, x15",
        "    adc   x16, xzr, xzr",
        "    subs  x17, x0,  x24",
        "    sbcs  x19, x1,  x25",
        "    sbcs  x20, x2,  xzr",
        "    sbcs  x21, x3,  x26",
        "    sbcs  xzr, x16, xzr",
        "    csel  x0,  x17, x0, cs",
        "    csel  x1,  x19, x1, cs",
        "    csel  x2,  x20, x2, cs",
        "    csel  x3,  x21, x3, cs",
    ]


def fp_mul_256_inline():
    """102 instructions: MontMul(x0..x3, x4..x7) -> [0, 2^256-1] for any inputs in [0, 2^256-1]."""
    return ["    // fp_mul_256 (102 instructions)"] + _mul_4x4() + _mont_red_4steps() + _reduce_256()


def fp_mul_canon_inline():
    """105 instructions: MontMul(x0..x3, x4..x7) -> [0, p-1] when at least one input is in [0, p-1]."""
    return ["    // fp_mul_canon (105 instructions)"] + _mul_4x4() + _mont_red_4steps() + _reduce_canon()


def _sqr_4x4():
    """Exact 44-instruction 4x4 -> 8-limb squaring of (x0..x3) into (x8..x15)."""
    return [
        "    mul   x9,  x0, x1",
        "    mul   x10, x0, x2",
        "    mul   x11, x0, x3",
        "    umulh x16, x0, x1",
        "    umulh x17, x0, x2",
        "    umulh x12, x0, x3",
        "    adds  x10, x10, x16",
        "    adcs  x11, x11, x17",
        "    adc   x12, x12, xzr",
        "    mul   x16, x1, x2",
        "    mul   x17, x1, x3",
        "    mul   x13, x2, x3",
        "    adds  x11, x11, x16",
        "    adcs  x12, x12, x17",
        "    adcs  x13, x13, xzr",
        "    adc   x14, xzr, xzr",
        "    umulh x16, x1, x2",
        "    umulh x17, x1, x3",
        "    umulh x19, x2, x3",
        "    adds  x12, x12, x16",
        "    adcs  x13, x13, x17",
        "    adc   x14, x14, x19",
        "    adds  x9,  x9,  x9",
        "    adcs  x10, x10, x10",
        "    adcs  x11, x11, x11",
        "    adcs  x12, x12, x12",
        "    adcs  x13, x13, x13",
        "    adcs  x14, x14, x14",
        "    adc   x15, xzr, xzr",
        "    mul   x8,  x0, x0",
        "    umulh x16, x0, x0",
        "    mul   x17, x1, x1",
        "    umulh x19, x1, x1",
        "    mul   x20, x2, x2",
        "    umulh x21, x2, x2",
        "    mul   x4,  x3, x3",
        "    umulh x5,  x3, x3",
        "    adds  x9,  x9,  x16",
        "    adcs  x10, x10, x17",
        "    adcs  x11, x11, x19",
        "    adcs  x12, x12, x20",
        "    adcs  x13, x13, x21",
        "    adcs  x14, x14, x4",
        "    adc   x15, x15, x5",
    ]


def fp_sqr_256_inline():
    """83 instructions: MontSqr(x0..x3) -> [0, 2^256-1] for any input in [0, 2^256-1]."""
    return ["    // fp_sqr_256 (83 instructions)"] + _sqr_4x4() + _mont_red_4steps() + _reduce_256()


def fp_sqr_canon_inline():
    """86 instructions: MontSqr(x0..x3) -> [0, p-1] when input is in [0, 2^256-1] and a^2 < 2^256*p."""
    # Check: (2^256 - 1)^2 / 2^256 + p = 2^256 - 2 + p. Wait: 2^256 - 2 + p > 2p by (2^256 - p - 2) ~ 2^224!
    # So fp_sqr_canon requires input in [0, p-1] (or < sqrt(2^256*p) ~ p + 2^223)!
    # Make lam canonical (fp_mul_canon, 105) -> lam < p -> lam^2 < p^2 -> fp_sqr_canon ALWAYS in [0, p-1]!
    return ["    // fp_sqr_canon (86 instructions)"] + _sqr_4x4() + _mont_red_4steps() + _reduce_canon()


def build_batch_step_p256_asm() -> str:
    lines = [
        "// Baseline ARMv8-A scalar assembly for P-256 batched incomplete affine K=1024 rho step.",
        "// Uses only 64-bit general-purpose integer registers (x0-x17, x19-x30, sp).",
        "// Zero SIMD/NEON, zero crypto extensions, zero LS64, standard 64-bit addressing.",
        ".text",
        ".p2align 4",
        ".global batch_step_p256",
        ".global _batch_step_p256",
        "",
        "// BatchCtx layout (all 64-bit fields):",
        "//   [x0, #0]  B             (uint64_t, batch size >= 2)",
        "//   [x0, #8]  states        (uint64_t*, B * 64 bytes: X[4], Y[4] in canonical Mont [0, p-1])",
        "//   [x0, #16] addends       (uint64_t*, 1024 * 64 bytes: Rx[4], Ry[4] in canonical Mont [0, p-1])",
        "//   [x0, #24] dx_buf        (uint64_t*, B * 32 bytes)",
        "//   [x0, #32] prod_buf      (uint64_t*, B * 32 bytes)",
        "//   [x0, #40] step_idx      (uint64_t*, B * 8 bytes; bit 63 = exceptional flag)",
        "//   [x0, #48] counters      (uint64_t*, B * 1024 * 16 bytes: 128-bit counters)",
        "//   [x0, #56] dp_hits       (uint64_t*, B * 8 bytes)",
        "//   [x0, #64] dp_hit_count  (uint64_t, reset to 0 on entry)",
        "//   [x0, #72] exc_hits      (uint64_t*, B * 8 bytes)",
        "//   [x0, #80] exc_hit_count (uint64_t, reset to 0 on entry)",
        "batch_step_p256:",
        "_batch_step_p256:",
        "    sub   sp, sp, #224",
        "    stp   x19, x20, [sp, #128]",
        "    stp   x21, x22, [sp, #144]",
        "    stp   x23, x24, [sp, #160]",
        "    stp   x25, x26, [sp, #176]",
        "    stp   x27, x28, [sp, #192]",
        "    stp   x29, x30, [sp, #208]",
        "",
        "    str   x0, [sp, #72]",
        "    str   xzr, [x0, #64]",
        "    str   xzr, [x0, #80]",
        "",
        "    mov   x24, #-1",
        "    movz  x25, #0xffff",
        "    movk  x25, #0xffff, lsl #16",
        "    movz  x26, #0x0001",
        "    movk  x26, #0xffff, lsl #32",
        "    movk  x26, #0xffff, lsl #48",
        "",
        "    ldr   x1,  [x0, #0]",
        "    str   x1,  [sp, #88]",
        "    ldr   x22, [x0, #8]",
        "    ldr   x27, [x0, #16]",
        "    ldr   x23, [x0, #24]",
        "    ldr   x28, [x0, #32]",
        "    ldr   x29, [x0, #40]",
        "    ldr   x2,  [x0, #48]",
        "    str   x2,  [sp, #80]",
        "",
        "    // Forward sweep: i = 0",
        "    ldp   x8,  x9,  [x22, #0]",
        "    ldp   x10, x11, [x22, #16]",
        "    ldr   x12, [x22, #32]",
        "    eor   x16, x8,  x12",
        "    and   x16, x16, #1023",
        "    str   x16, [x29], #8",
        "    add   x17, x27, x16, lsl #6",
        "    ldp   x0,  x1,  [x17, #0]",
        "    ldp   x2,  x3,  [x17, #16]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x8", "x9", "x10", "x11"), "x12", "x13", "x14")
    lines += [
        "    orr   x12, x0,  x1",
        "    orr   x13, x2,  x3",
        "    orr   x12, x12, x13",
        "    cbz   x12, L_fwd0_exc",
        "L_fwd0_resume:",
        "    stp   x0,  x1,  [x23], #16",
        "    stp   x2,  x3,  [x23], #16",
        "    stp   x0,  x1,  [x28], #16",
        "    stp   x2,  x3,  [x28], #16",
        "    add   x22, x22, #64",
        "    ldr   x30, [sp, #88]",
        "    sub   x30, x30, #1",
        "",
        "    // Forward sweep hot loop: i = 1 .. B-1 (133 instructions/chain)",
        "L_fwd_loop:",
        "    ldp   x8,  x9,  [x22, #0]",
        "    ldp   x10, x11, [x22, #16]",
        "    ldr   x12, [x22, #32]",
        "    eor   x16, x8,  x12",
        "    and   x16, x16, #1023",
        "    str   x16, [x29], #8",
        "    add   x17, x27, x16, lsl #6",
        "    ldp   x4,  x5,  [x17, #0]",
        "    ldp   x6,  x7,  [x17, #16]",
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x8", "x9", "x10", "x11"), "x12", "x13", "x14")
    lines += [
        "    orr   x12, x4,  x5",
        "    orr   x13, x6,  x7",
        "    orr   x12, x12, x13",
        "    cbz   x12, L_fwd_exc",
        "L_fwd_resume:",
        "    stp   x4,  x5,  [x23], #16",
        "    stp   x6,  x7,  [x23], #16",
    ]
    lines += fp_mul_256_inline()
    lines += [
        "    stp   x0,  x1,  [x28], #16",
        "    stp   x2,  x3,  [x28], #16",
        "    add   x22, x22, #64",
        "    subs  x30, x30, #1",
        "    b.ne  L_fwd_loop",
        "",
        "    // Single batch inversion: (x0..x3) = P_{B-1}^-1 mod p in [0, 2^256-1]",
        "    bl    L_fp_inv_p256",
        "",
        "    sub   x22, x22, #64",
        "    sub   x23, x23, #32",
        "    sub   x28, x28, #64",
        "    sub   x29, x29, #8",
        "    ldr   x30, [sp, #88]",
        "    sub   x30, x30, #1",
        "",
        "    // Backward sweep hot loop: i = B-1 .. 1 (602 instructions/chain)",
        "L_bwd_loop:",
        "    stp   x0,  x1,  [sp, #0]",
        "    stp   x2,  x3,  [sp, #16]",
        "    ldp   x4,  x5,  [x28, #0]",
        "    ldp   x6,  x7,  [x28, #16]",
        "    sub   x28, x28, #32",
    ]
    lines += fp_mul_256_inline()
    lines += [
        "    ldr   x16, [x29], #-8",
        "    tbnz  x16, #63, L_bwd_exc_skip",
        "    add   x17, x27, x16, lsl #6",
        "    str   x17, [sp, #64]",
        "    ldp   x4,  x5,  [x17, #32]",
        "    ldp   x6,  x7,  [x17, #48]",
        "    ldp   x8,  x9,  [x22, #32]",
        "    ldp   x10, x11, [x22, #48]",
        "    ldr   x12, [sp, #80]",
        "    add   x12, x12, x30, lsl #14",
        "    add   x12, x12, x16, lsl #4",
        "    ldp   x13, x14, [x12, #0]",
        "    adds  x13, x13, #1",
        "    adc   x14, x14, xzr",
        "    stp   x13, x14, [x12, #0]",
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x8", "x9", "x10", "x11"), "x12", "x13", "x14")
    # dy is in [0, p-1], inv_dx is in [0, 2^256-1] => fp_mul_canon returns lam strictly in [0, p-1]!
    lines += fp_mul_canon_inline()
    lines += [
        "    stp   x0,  x1,  [sp, #32]",
        "    stp   x2,  x3,  [sp, #48]",
    ]
    # lam in [0, p-1] => fp_sqr_canon returns lam^2 strictly in [0, p-1]!
    lines += fp_sqr_canon_inline()
    lines += [
        "    ldp   x4,  x5,  [x22, #0]",
        "    ldp   x6,  x7,  [x22, #16]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    ldr   x17, [sp, #64]",
        "    ldp   x4,  x5,  [x17, #0]",
        "    ldp   x6,  x7,  [x17, #16]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    ldp   x4,  x5,  [x22, #0]",
        "    ldp   x6,  x7,  [x22, #16]",
        "    stp   x0,  x1,  [x22, #0]",
        "    stp   x2,  x3,  [x22, #16]",
        "    // Check 98-bit DP predicate x3_mont < 2^158 before computing y3 (saves ldp + skips y3 on DP)",
        "    orr   x12, x3,  x2, lsr #30",
        "    cbz   x12, L_bwd_dp_hit",
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x0", "x1", "x2", "x3"), "x12", "x13", "x14")
    lines += [
        "    ldp   x0,  x1,  [sp, #32]",
        "    ldp   x2,  x3,  [sp, #48]",
    ]
    lines += fp_mul_canon_inline()
    lines += [
        "    ldp   x4,  x5,  [x22, #32]",
        "    ldp   x6,  x7,  [x22, #48]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    stp   x0,  x1,  [x22, #32]",
        "    stp   x2,  x3,  [x22, #48]",
        "L_bwd_exc_skip:",
        "    ldp   x0,  x1,  [sp, #0]",
        "    ldp   x2,  x3,  [sp, #16]",
        "    ldp   x4,  x5,  [x23, #0]",
        "    ldp   x6,  x7,  [x23, #16]",
        "    sub   x23, x23, #32",
    ]
    lines += fp_mul_256_inline()
    lines += [
        "    sub   x22, x22, #64",
        "    subs  x30, x30, #1",
        "    b.ne  L_bwd_loop",
        "",
        "    // Backward sweep epilogue: i = 0",
        "    ldr   x16, [x29, #0]",
        "    tbnz  x16, #63, L_bwd0_done",
        "    add   x17, x27, x16, lsl #6",
        "    str   x17, [sp, #64]",
        "    ldp   x4,  x5,  [x17, #32]",
        "    ldp   x6,  x7,  [x17, #48]",
        "    ldp   x8,  x9,  [x22, #32]",
        "    ldp   x10, x11, [x22, #48]",
        "    ldr   x12, [sp, #80]",
        "    add   x12, x12, x16, lsl #4",
        "    ldp   x13, x14, [x12, #0]",
        "    adds  x13, x13, #1",
        "    adc   x14, x14, xzr",
        "    stp   x13, x14, [x12, #0]",
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x8", "x9", "x10", "x11"), "x12", "x13", "x14")
    lines += fp_mul_canon_inline()
    lines += [
        "    stp   x0,  x1,  [sp, #32]",
        "    stp   x2,  x3,  [sp, #48]",
    ]
    lines += fp_sqr_canon_inline()
    lines += [
        "    ldp   x4,  x5,  [x22, #0]",
        "    ldp   x6,  x7,  [x22, #16]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    ldr   x17, [sp, #64]",
        "    ldp   x4,  x5,  [x17, #0]",
        "    ldp   x6,  x7,  [x17, #16]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    ldp   x4,  x5,  [x22, #0]",
        "    ldp   x6,  x7,  [x22, #16]",
        "    stp   x0,  x1,  [x22, #0]",
        "    stp   x2,  x3,  [x22, #16]",
        "    orr   x12, x3,  x2, lsr #30",
        "    cbz   x12, L_bwd0_dp_hit",
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x0", "x1", "x2", "x3"), "x12", "x13", "x14")
    lines += [
        "    ldp   x0,  x1,  [sp, #32]",
        "    ldp   x2,  x3,  [sp, #48]",
    ]
    lines += fp_mul_canon_inline()
    lines += [
        "    ldp   x4,  x5,  [x22, #32]",
        "    ldp   x6,  x7,  [x22, #48]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    stp   x0,  x1,  [x22, #32]",
        "    stp   x2,  x3,  [x22, #48]",
        "L_bwd0_done:",
        "    ldp   x19, x20, [sp, #128]",
        "    ldp   x21, x22, [sp, #144]",
        "    ldp   x23, x24, [sp, #160]",
        "    ldp   x25, x26, [sp, #176]",
        "    ldp   x27, x28, [sp, #192]",
        "    ldp   x29, x30, [sp, #208]",
        "    add   sp, sp, #224",
        "    ret",
        "",
        "    // Cold paths: exceptional dx == 0 and DP hit recording",
        "L_fwd0_exc:",
        "    ldr   x12, [sp, #72]",
        "    ldr   x13, [x12, #72]",
        "    ldr   x14, [x12, #80]",
        "    str   xzr, [x13, x14, lsl #3]",
        "    add   x14, x14, #1",
        "    str   x14, [x12, #80]",
        "    orr   x16, x16, #0x8000000000000000",
        "    str   x16, [x29, #-8]",
        "    movz  x0,  #1",
        "    movz  x1,  #0xffff, lsl #32",
        "    movk  x1,  #0xffff, lsl #48",
        "    mov   x2,  #-1",
        "    movz  x3,  #0xfffe",
        "    movk  x3,  #0xffff, lsl #16",
        "    b     L_fwd0_resume",
        "",
        "L_fwd_exc:",
        "    ldr   x12, [sp, #72]",
        "    ldr   x13, [x12, #72]",
        "    ldr   x14, [x12, #80]",
        "    ldr   x15, [sp, #88]",
        "    sub   x15, x15, x30",
        "    str   x15, [x13, x14, lsl #3]",
        "    add   x14, x14, #1",
        "    str   x14, [x12, #80]",
        "    orr   x16, x16, #0x8000000000000000",
        "    str   x16, [x29, #-8]",
        "    movz  x4,  #1",
        "    movz  x5,  #0xffff, lsl #32",
        "    movk  x5,  #0xffff, lsl #48",
        "    mov   x6,  #-1",
        "    movz  x7,  #0xfffe",
        "    movk  x7,  #0xffff, lsl #16",
        "    b     L_fwd_resume",
        "",
        "L_bwd_dp_hit:",
        "    ldr   x12, [sp, #72]",
        "    ldr   x13, [x12, #56]",
        "    ldr   x14, [x12, #64]",
        "    str   x30, [x13, x14, lsl #3]",
        "    add   x14, x14, #1",
        "    str   x14, [x12, #64]",
        "    b     L_bwd_exc_skip",
        "",
        "L_bwd0_dp_hit:",
        "    ldr   x12, [sp, #72]",
        "    ldr   x13, [x12, #56]",
        "    ldr   x14, [x12, #64]",
        "    str   xzr, [x13, x14, lsl #3]",
        "    add   x14, x14, #1",
        "    str   x14, [x12, #64]",
        "    b     L_bwd0_done",
        "",
        "    // Internal Fermat inversion mod p (255 squarings + 12 multiplications)",
        "    // Works for any input in [0, 2^256-1], outputs a^(p-2) in [0, 2^256-1].",
        "L_fp_inv_p256:",
        "    sub   sp, sp, #176",
        "    stp   x22, x30, [sp, #160]",
        "    stp   x0,  x1,  [sp, #0]",
        "    stp   x2,  x3,  [sp, #16]",
        "    movz  x22, #1",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #0]",
        "    ldp   x6,  x7,  [sp, #16]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #32]",
        "    stp   x2,  x3,  [sp, #48]",
        "    movz  x22, #1",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #0]",
        "    ldp   x6,  x7,  [sp, #16]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #64]",
        "    stp   x2,  x3,  [sp, #80]",
        "    movz  x22, #3",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #64]",
        "    ldp   x6,  x7,  [sp, #80]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #128]",
        "    stp   x2,  x3,  [sp, #144]",
        "    movz  x22, #6",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    movz  x22, #3",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #64]",
        "    ldp   x6,  x7,  [sp, #80]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #128]",
        "    stp   x2,  x3,  [sp, #144]",
        "    movz  x22, #15",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #96]",
        "    stp   x2,  x3,  [sp, #112]",
        "    movz  x22, #2",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #32]",
        "    ldp   x6,  x7,  [sp, #48]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #128]",
        "    stp   x2,  x3,  [sp, #144]",
        "    movz  x22, #32",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #0]",
        "    ldp   x6,  x7,  [sp, #16]",
        "    bl    L_fp_mul_fn",
        "    movz  x22, #128",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    movz  x22, #32",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    movz  x22, #30",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #96]",
        "    ldp   x6,  x7,  [sp, #112]",
        "    bl    L_fp_mul_fn",
        "    movz  x22, #2",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #0]",
        "    ldp   x6,  x7,  [sp, #16]",
        "    bl    L_fp_mul_fn",
        "    ldp   x22, x30, [sp, #160]",
        "    add   sp, sp, #176",
        "    ret",
        "",
        "L_fp_sqr_n:",
    ]
    lines += fp_sqr_256_inline()
    lines += [
        "    subs  x22, x22, #1",
        "    b.ne  L_fp_sqr_n",
        "    ret",
        "",
        "L_fp_mul_fn:",
    ]
    lines += fp_mul_256_inline()
    lines += [
        "    ret",
    ]
    return "\n".join(lines) + "\n"




def ec_is_on_curve(pt, p, a, b):
    if pt is None:
        return True
    x, y = pt
    return (y * y - (x * x * x + a * x + b)) % p == 0


def ec_neg(pt, p):
    return None if pt is None else (pt[0], (-pt[1]) % p)


def ec_add(pt1, pt2, p, a):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 + a) * pow(2 * y1, p - 2, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, p - 2, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, pt, p, a):
    res = None
    addend = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, addend, p, a)
        addend = ec_add(addend, addend, p, a)
        k >>= 1
    return res


def ec_shamir_mul(u, v, P_pt, Q_pt, PQ_pt, p, a, bits):
    res = None
    for bit in range(bits - 1, -1, -1):
        res = ec_add(res, res, p, a)
        ub = (u >> bit) & 1
        vb = (v >> bit) & 1
        if ub and vb:
            res = ec_add(res, PQ_pt, p, a)
        elif ub:
            res = ec_add(res, P_pt, p, a)
        elif vb:
            res = ec_add(res, Q_pt, p, a)
    return res


def to_mont_p256(v: int) -> int:
    return (v * P256_R256) % P256_P


def from_mont_p256(v: int) -> int:
    return (v * P256_RINV) % P256_P


def to_limbs(v: int) -> list[int]:
    return [(v >> (64 * i)) & MASK64 for i in range(4)]


def from_limbs(ls: list[int]) -> int:
    return sum((ls[i] & MASK64) << (64 * i) for i in range(4))


class ScalarAArch64Sim:
    """Exact architectural simulator for baseline ARMv8-A scalar instructions in batch_step_p256.s."""

    def __init__(self, asm_text: str):
        self.insns: list[tuple[str, list[str]]] = []
        self.labels: dict[str, int] = {}
        self._parse(asm_text)

    @staticmethod
    def _split_operands(rest: str) -> list[str]:
        ops, depth, cur = [], 0, []
        for ch in rest:
            if ch == "[":
                depth += 1
                cur.append(ch)
            elif ch == "]":
                depth -= 1
                cur.append(ch)
            elif ch == "," and depth == 0:
                ops.append("".join(cur).strip())
                cur = []
            else:
                cur.append(ch)
        if cur:
            ops.append("".join(cur).strip())
        return [o for o in ops if o]

    def _parse(self, asm_text: str):
        for raw_line in asm_text.splitlines():
            line = raw_line.split("//", 1)[0].strip()
            if not line or line.startswith("."):
                continue
            if line.endswith(":"):
                self.labels[line[:-1].strip()] = len(self.insns)
                continue
            parts = line.split(None, 1)
            op = parts[0].lower()
            if op not in ALLOWED_OPCODES:
                raise ValueError(f"Disallowed opcode: {op}")
            ops = self._split_operands(parts[1]) if len(parts) > 1 else []
            for tok in ops:
                if re.search(r"\b(x18|v\d+|q\d+|d\d+|s\d+|z\d+)\b", tok):
                    raise ValueError(f"Disallowed register: {tok}")
            self.insns.append((op, ops))

    @staticmethod
    def _imm(tok: str) -> int:
        return int(tok.lstrip("#").strip(), 0)

    def run(self, entry: str, regs_init: dict[str, int], mem: dict[int, int], max_steps: int = 2_000_000):
        RET_SENTINEL = MASK64
        regs = {f"x{i}": 0 for i in range(31)}
        regs["sp"] = 0x7FFF_0000_0000
        regs["x30"] = RET_SENTINEL
        regs.update(regs_init)
        flag_z = 0
        flag_c = 0

        def get_r(name: str) -> int:
            return 0 if name == "xzr" else (regs[name] & MASK64)

        def set_r(name: str, val: int):
            if name != "xzr":
                regs[name] = val & MASK64

        def load64(addr: int) -> int:
            assert 0 <= addr < (1 << 64) and (addr & 7) == 0
            return mem.get(addr, 0) & MASK64

        def store64(addr: int, val: int):
            assert 0 <= addr < (1 << 64) and (addr & 7) == 0
            mem[addr] = val & MASK64

        def parse_addr(addr_expr: str, post_imm: str | None = None):
            m_post = re.fullmatch(r"\[(\w+)\]", addr_expr)
            if m_post and post_imm is not None:
                base = m_post.group(1)
                return get_r(base), base, self._imm(post_imm)
            m_off = re.fullmatch(r"\[(\w+)(?:,\s*(#-?0x[0-9a-fA-F]+|#-?\d+))?\]", addr_expr)
            if m_off:
                base = m_off.group(1)
                off = self._imm(m_off.group(2)) if m_off.group(2) else 0
                return (get_r(base) + off) & MASK64, None, 0
            m_idx = re.fullmatch(r"\[(\w+),\s*(\w+),\s*lsl\s*#(\d+)\]", addr_expr)
            if m_idx:
                base, idx, sh = m_idx.group(1), m_idx.group(2), int(m_idx.group(3))
                return (get_r(base) + (get_r(idx) << sh)) & MASK64, None, 0
            raise ValueError(f"Unsupported addressing: {addr_expr} / {post_imm}")

        def rhs_shifted(ops: list[str]) -> int:
            if len(ops) == 4 and ops[3].startswith("lsl"):
                sh = self._imm(ops[3].split()[1])
                return (get_r(ops[2]) << sh) & MASK64
            if len(ops) == 4 and ops[3].startswith("lsr"):
                sh = self._imm(ops[3].split()[1])
                return get_r(ops[2]) >> sh
            if ops[2].startswith("#"):
                return self._imm(ops[2])
            return get_r(ops[2])

        pc = self.labels[entry]
        executed = 0
        while pc != RET_SENTINEL:
            if executed >= max_steps:
                raise RuntimeError("Simulator step limit exceeded")
            op, ops = self.insns[pc]
            executed += 1
            next_pc = pc + 1

            if op == "mul":
                set_r(ops[0], get_r(ops[1]) * get_r(ops[2]))
            elif op == "umulh":
                set_r(ops[0], (get_r(ops[1]) * get_r(ops[2])) >> 64)
            elif op == "add":
                set_r(ops[0], get_r(ops[1]) + rhs_shifted(ops))
            elif op == "adds":
                res = get_r(ops[1]) + rhs_shifted(ops)
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "adc":
                set_r(ops[0], get_r(ops[1]) + get_r(ops[2]) + flag_c)
            elif op == "adcs":
                res = get_r(ops[1]) + get_r(ops[2]) + flag_c
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "sub":
                set_r(ops[0], get_r(ops[1]) - rhs_shifted(ops))
            elif op == "subs":
                b = rhs_shifted(ops)
                res = get_r(ops[1]) + ((~b) & MASK64) + 1
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "sbc":
                set_r(ops[0], get_r(ops[1]) + ((~get_r(ops[2])) & MASK64) + flag_c)
            elif op == "sbcs":
                res = get_r(ops[1]) + ((~get_r(ops[2])) & MASK64) + flag_c
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "lsl":
                set_r(ops[0], get_r(ops[1]) << self._imm(ops[2]))
            elif op == "lsr":
                set_r(ops[0], get_r(ops[1]) >> self._imm(ops[2]))
            elif op == "and":
                set_r(ops[0], get_r(ops[1]) & rhs_shifted(ops))
            elif op == "orr":
                set_r(ops[0], get_r(ops[1]) | rhs_shifted(ops))
            elif op == "eor":
                set_r(ops[0], get_r(ops[1]) ^ get_r(ops[2]))
            elif op == "mov":
                set_r(ops[0], self._imm(ops[1]) if ops[1].startswith("#") else get_r(ops[1]))
            elif op == "movz":
                sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
                set_r(ops[0], self._imm(ops[1]) << sh)
            elif op == "movk":
                sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
                cur = get_r(ops[0]) & ~(0xFFFF << sh)
                set_r(ops[0], cur | (self._imm(ops[1]) << sh))
            elif op == "csel":
                cond = ops[3].lower()
                take = (flag_c == 1) if cond == "cs" else (flag_c == 0)
                set_r(ops[0], get_r(ops[1]) if take else get_r(ops[2]))
            elif op == "csinv":
                cond = ops[3].lower()
                take = (flag_c == 0) if cond == "cc" else (flag_c == 1)
                set_r(ops[0], get_r(ops[1]) if take else ((~get_r(ops[2])) & MASK64))
            elif op == "ldr":
                addr, base, post = parse_addr(ops[1], ops[2] if len(ops) == 3 else None)
                set_r(ops[0], load64(addr))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "ldp":
                addr, base, post = parse_addr(ops[2], ops[3] if len(ops) == 4 else None)
                set_r(ops[0], load64(addr))
                set_r(ops[1], load64(addr + 8))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "str":
                addr, base, post = parse_addr(ops[1], ops[2] if len(ops) == 3 else None)
                store64(addr, get_r(ops[0]))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "stp":
                addr, base, post = parse_addr(ops[2], ops[3] if len(ops) == 4 else None)
                store64(addr, get_r(ops[0]))
                store64(addr + 8, get_r(ops[1]))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "cbz":
                if get_r(ops[0]) == 0:
                    next_pc = self.labels[ops[1]]
            elif op == "cbnz":
                if get_r(ops[0]) != 0:
                    next_pc = self.labels[ops[1]]
            elif op == "tbnz":
                if (get_r(ops[0]) >> self._imm(ops[1])) & 1:
                    next_pc = self.labels[ops[2]]
            elif op == "b":
                next_pc = self.labels[ops[0]]
            elif op == "b.ne":
                if flag_z == 0:
                    next_pc = self.labels[ops[0]]
            elif op == "bl":
                regs["x30"] = next_pc
                next_pc = self.labels[ops[0]]
            elif op == "ret":
                next_pc = regs["x30"]
            else:
                raise ValueError(f"Unhandled opcode: {op}")
            pc = next_pc
        return executed, regs


def run_asm_verification(seed: int):
    asm_text = build_batch_step_p256_asm()
    asm_sha256 = hashlib.sha256(asm_text.encode("utf-8")).hexdigest()
    assert asm_sha256 == EXPECTED_ASM_SHA256

    sibling = Path(__file__).resolve().parent / "batch_step_p256.s"
    sibling_matched = None
    if sibling.exists():
        assert hashlib.sha256(sibling.read_text(encoding="utf-8").encode("utf-8")).hexdigest() == asm_sha256
        sibling_matched = True

    sim = ScalarAArch64Sim(asm_text)
    rng = random.Random(seed)
    const_regs = {"x24": MASK64, "x25": 0x00000000FFFFFFFF, "x26": 0xFFFFFFFF00000001}

    # Stress-test fp_mul_256 and fp_sqr_256 on extreme semi-reduced inputs in [p, 2^256 - 1]
    edges_256 = [0, 1, P256_P - 1, P256_P, P256_P + 1, (1 << 256) - 2, (1 << 256) - 1]
    semi_checks = 0
    for a in edges_256:
        la = to_limbs(a)
        ir_s, rout_s = sim.run("L_fp_sqr_n", {**const_regs, "x22": 1, "x0": la[0], "x1": la[1], "x2": la[2], "x3": la[3]}, {}, 1000)
        got_s = from_limbs([rout_s[f"x{k}"] for k in range(4)])
        assert got_s < (1 << 256) and (got_s % P256_P) == ((a * a * P256_RINV) % P256_P)
        semi_checks += 1
        for b in edges_256:
            lb = to_limbs(b)
            ir_m, rout_m = sim.run("L_fp_mul_fn", {**const_regs, "x0": la[0], "x1": la[1], "x2": la[2], "x3": la[3], "x4": lb[0], "x5": lb[1], "x6": lb[2], "x7": lb[3]}, {}, 1000)
            got_m = from_limbs([rout_m[f"x{k}"] for k in range(4)])
            assert got_m < (1 << 256) and (got_m % P256_P) == ((a * b * P256_RINV) % P256_P)
            semi_checks += 1

    # Exact dynamic instruction count of L_fp_inv_p256
    inv_in = rng.randrange(1, P256_P)
    li = to_limbs(to_mont_p256(inv_in))
    ir_fp_inv, inv_out = sim.run("L_fp_inv_p256", {**const_regs, "x0": li[0], "x1": li[1], "x2": li[2], "x3": li[3]}, {}, 100_000)
    got_inv = from_mont_p256(from_limbs([inv_out[f"x{k}"] for k in range(4)]) % P256_P)
    assert (inv_in * got_inv) % P256_P == 1

    # Build 1024 valid P-256 addends quickly (exact curve points)
    step_pt = ec_mul(rng.randrange(2, P256_R - 1), P256_G, P256_P, P256_A)
    cur = ec_mul(rng.randrange(2, P256_R - 1), P256_G, P256_P, P256_A)
    addends = []
    for _ in range(1024):
        addends.append(cur)
        cur = ec_add(cur, step_pt, P256_P, P256_A)

    # Real P-256 DP point with to_mont(x) < 2^158
    dp_point = None
    for t in range(1, 200):
        x = (t * P256_RINV) % P256_P
        rhs = (pow(x, 3, P256_P) + P256_A * x + P256_B) % P256_P
        y = pow(rhs, (P256_P + 1) // 4, P256_P)
        if (y * y) % P256_P == rhs:
            dp_point = (x, y)
            assert to_mont_p256(x) < (1 << 158)
            break
    assert dp_point is not None

    def exec_batch(B: int, states_in, addends_in):
        mem: dict[int, int] = {}
        ctx_addr, states_addr, addends_addr = 0x1000_0000, 0x2000_0000, 0x3000_0000
        dx_addr, prod_addr, idx_addr = 0x4000_0000, 0x5000_0000, 0x6000_0000
        cnt_addr, dp_addr, exc_addr = 0x7000_0000, 0x8000_0000, 0x9000_0000

        for k, v in enumerate([B, states_addr, addends_addr, dx_addr, prod_addr, idx_addr, cnt_addr, dp_addr, 0, exc_addr, 0]):
            mem[ctx_addr + 8 * k] = v
        for s, (ax, ay) in enumerate(addends_in):
            for k, w in enumerate(to_limbs(to_mont_p256(ax)) + to_limbs(to_mont_p256(ay))):
                mem[addends_addr + s * 64 + 8 * k] = w
        for i, (sx, sy) in enumerate(states_in):
            for k, w in enumerate(to_limbs(to_mont_p256(sx)) + to_limbs(to_mont_p256(sy))):
                mem[states_addr + i * 64 + 8 * k] = w

        executed, _ = sim.run("batch_step_p256", {"x0": ctx_addr}, mem, max_steps=1_000_000)

        out_states, out_cnts = [], []
        for i in range(B):
            lx = [mem[states_addr + i * 64 + 8 * k] for k in range(4)]
            ly = [mem[states_addr + i * 64 + 32 + 8 * k] for k in range(4)]
            out_states.append((from_mont_p256(from_limbs(lx)), from_mont_p256(from_limbs(ly))))
            out_cnts.append(sum(mem.get(cnt_addr + i * 16384 + s * 16, 0) for s in range(1024)))
        dp_hits = [mem[dp_addr + 8 * j] for j in range(mem[ctx_addr + 64])]
        exc_hits = [mem[exc_addr + 8 * j] for j in range(mem[ctx_addr + 80])]
        return executed, out_states, out_cnts, dp_hits, exc_hits

    clean_ir = {}
    for B in (4, 8, 12):
        st = []
        p_cur = ec_mul(rng.randrange(2, P256_R - 1), P256_G, P256_P, P256_A)
        for _ in range(B):
            st.append(p_cur)
            p_cur = ec_add(p_cur, step_pt, P256_P, P256_A)
        ir, got_st, got_cnt, dp_h, exc_h = exec_batch(B, st, addends)
        assert len(dp_h) == 0 and len(exc_h) == 0
        for i in range(B):
            s = (to_mont_p256(st[i][0]) ^ to_mont_p256(st[i][1])) & 1023
            assert got_st[i] == ec_add(st[i], addends[s], P256_P, P256_A) and got_cnt[i] == 1
        clean_ir[B] = ir

    assert (clean_ir[8] - clean_ir[4]) % 4 == 0
    c_per = (clean_ir[8] - clean_ir[4]) // 4
    c_const = clean_ir[4] - 4 * c_per
    assert clean_ir[12] == c_const + 12 * c_per

    def make_unique_s_states(count: int):
        pts, used_s = [], set()
        p_cur = ec_mul(rng.randrange(2, P256_R - 1), P256_G, P256_P, P256_A)
        for _ in range(count):
            s = (to_mont_p256(p_cur[0]) ^ to_mont_p256(p_cur[1])) & 1023
            while s in used_s:
                p_cur = ec_add(p_cur, P256_G, P256_P, P256_A)
                s = (to_mont_p256(p_cur[0]) ^ to_mont_p256(p_cur[1])) & 1023
            used_s.add(s)
            pts.append((p_cur, s))
            p_cur = ec_add(p_cur, step_pt, P256_P, P256_A)
        return pts

    pts_a = make_unique_s_states(6)
    add_a = list(addends)
    for idx in (0, 3):
        pt, s = pts_a[idx]
        add_a[s] = ec_add(dp_point, ec_neg(pt, P256_P), P256_P, P256_A)
    for idx in (1, 5):
        pt, s = pts_a[idx]
        add_a[s] = pt
    _, got_st_a, got_cnt_a, dp_a, exc_a = exec_batch(6, [p for p, _ in pts_a], add_a)
    assert sorted(dp_a) == [0, 3] and sorted(exc_a) == [1, 5]
    assert got_st_a[0][0] == dp_point[0] and got_st_a[3][0] == dp_point[0]
    assert got_cnt_a[0] == 1 and got_cnt_a[3] == 1 and got_cnt_a[1] == 0 and got_cnt_a[5] == 0

    pts_b = make_unique_s_states(4)
    add_b = list(addends)
    for idx in (0, 2):
        pt, s = pts_b[idx]
        add_b[s] = pt
    pt3, s3 = pts_b[3]
    add_b[s3] = ec_add(dp_point, ec_neg(pt3, P256_P), P256_P, P256_A)
    _, got_st_b, got_cnt_b, dp_b, exc_b = exec_batch(4, [p for p, _ in pts_b], add_b)
    assert sorted(exc_b) == [0, 2] and sorted(dp_b) == [3]
    assert got_st_b[3][0] == dp_point[0] and got_cnt_b[0] == 0 and got_cnt_b[2] == 0 and got_cnt_b[3] == 1

    return {
        "asm_sha256": asm_sha256,
        "sibling_file_matched": sibling_matched,
        "static_instruction_count": len(sim.insns),
        "baseline_armv8a_scalar_only": True,
        "semi_reduced_boundary_checks": semi_checks,
        "ir_fp_inv_exact": ir_fp_inv,
        "clean_ir": clean_ir,
        "c_per_chain": c_per,
        "c_const_per_batch": c_const,
        "ir_at_B8192_exact": c_const + 8192 * c_per,
        "cold_case_a_dp_exc": {"dp": sorted(dp_a), "exc": sorted(exc_a)},
        "cold_case_b_dp_exc": {"dp": sorted(dp_b), "exc": sorted(exc_b)},
        "bit_exact_p256_match": True,
    }


def verify_production_moduli_and_edges(seed: int, trials: int):
    assert ec_is_on_curve(P256_G, P256_P, P256_A, P256_B)
    assert ec_mul(P256_R, P256_G, P256_P, P256_A) is None
    assert ec_mul(0, P256_G, P256_P, P256_A) is None
    assert ec_mul(1, P256_G, P256_P, P256_A) == P256_G
    assert ec_mul(P256_R - 1, P256_G, P256_P, P256_A) == ec_neg(P256_G, P256_P)

    rng = random.Random(seed + 1)
    x_test = rng.randrange(2, P256_R - 1)
    Q_test = ec_mul(x_test, P256_G, P256_P, P256_A)
    PQ_test = ec_add(P256_G, Q_test, P256_P, P256_A)
    assert PQ_test is not None

    v_lucky = rng.randrange(1, P256_R)
    u_lucky = (-v_lucky * x_test) % P256_R
    assert ec_shamir_mul(u_lucky, v_lucky, P256_G, Q_test, PQ_test, P256_P, P256_A, 256) is None
    cand_lucky = ((-u_lucky) * pow(v_lucky, P256_R - 2, P256_R)) % P256_R
    assert ec_mul(cand_lucky, P256_G, P256_P, P256_A) == Q_test and cand_lucky == x_test
    assert ec_shamir_mul(0, 0, P256_G, Q_test, PQ_test, P256_P, P256_A, 256) is None

    ok = 0
    for _ in range(trials):
        x = rng.randrange(2, P256_R - 1)
        u1, v1 = rng.randrange(P256_R), rng.randrange(P256_R)
        v2 = rng.randrange(P256_R)
        while v2 == v1 or (v1 + v2) % P256_R == 0:
            v2 = rng.randrange(P256_R)
        u2_pos = (u1 + (v1 - v2) * x) % P256_R
        assert ((u1 - u2_pos) * pow((v2 - v1) % P256_R, P256_R - 2, P256_R)) % P256_R == x
        u2_neg = (-(u1 + (v1 + v2) * x)) % P256_R
        assert ((-(u1 + u2_neg)) * pow((v1 + v2) % P256_R, P256_R - 2, P256_R)) % P256_R == x
        ok += 1

    return {
        "profile_p_r_valid": True,
        "special_challenges_O_P_negP_ok": True,
        "identity_start_v_nonzero_immediate_solve_ok": True,
        "identity_start_v_zero_immediate_abort_ok": True,
        "mod_r_dual_sign_recovery_trials": ok,
    }


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def _find_small_a_minus_3_curve(p: int):
    a = (p - 3) % p
    for b in range(1, 200):
        if (4 * a * a * a + 27 * b * b) % p == 0:
            continue
        pts = []
        for x in range(p):
            rhs = (x * x * x + a * x + b) % p
            if rhs == 0:
                pts.append((x, 0))
            elif pow(rhs, (p - 1) // 2, p) == 1:
                y = pow(rhs, (p + 1) // 4, p)
                pts.append((x, y))
                pts.append((x, p - y))
        order = len(pts) + 1
        if _is_prime(order):
            return p, a, b, order, pts[0]
    raise RuntimeError(f"No prime-order curve over F_{p}")


def run_small_curve_online_dp_rho(seed: int, num_trials: int):
    """Test online 2-universal DP hash table + early stopping + zero-retry SampleFinitePoint on E/F_10007."""
    p, a, b, r, G = _find_small_a_minus_3_curve(10007)
    bits_r = r.bit_length()
    rng = random.Random(seed + 2)
    r_mont_small = (1 << 16) % p

    def to_m(v: int) -> int:
        return (v * r_mont_small) % p

    K = 64  # small-scale K (production uses K=1024; r=10193 << 1024^2)
    B = 4
    L_max = 120  # 480 max steps (~4.75 * sqrt(r), high opened-run success)
    dp_thresh = p // 8
    T_ht = 128
    S_max = 1024
    E_cap = 64

    opened_successes = 0
    wrong_recoveries = 0
    total_steps_opened = 0
    total_dps_opened = 0

    for _ in range(num_trials):
        x_true = rng.randrange(0, r)
        Q = ec_mul(x_true, G, p, a)
        recovered = None
        aborted = False

        if Q is None:
            recovered = 0
        elif Q == G:
            recovered = 1
        elif Q == ec_neg(G, p):
            recovered = r - 1
        else:
            PQ = ec_add(G, Q, p, a)
            ha = rng.randrange(1, p)
            hb = rng.randrange(0, p)
            buckets: list[list[tuple[int, int, int]]] = [[] for _ in range(T_ht)]
            dp_count = 0
            exc_count = 0
            rec_attempts = 0
            R_cap_small = 1024

            def sample_finite_point():
                nonlocal recovered, aborted
                u = rng.randrange(0, r)
                v = rng.randrange(0, r)
                pt = ec_shamir_mul(u, v, G, Q, PQ, p, a, bits_r)
                if pt is None:
                    if v != 0:
                        cand = ((-u) * pow(v, r - 2, r)) % r
                        if ec_mul(cand, G, p, a) == Q:
                            recovered = cand
                    else:
                        aborted = True
                    return None
                return pt, u, v

            a_tab, b_tab, R_tab = [], [], []
            for _s in range(K):
                res = sample_finite_point()
                if res is None:
                    break
                R_tab.append(res[0])
                a_tab.append(res[1])
                b_tab.append(res[2])

            chains = []
            if recovered is None and not aborted:
                for _ci in range(B):
                    res = sample_finite_point()
                    if res is None:
                        break
                    chains.append([res[0], res[1], res[2], [0] * K])

            if recovered is None and not aborted:
                for _step in range(L_max):
                    if recovered is not None or aborted:
                        break
                    for ci in range(B):
                        if recovered is not None or aborted:
                            break
                        pt, u0, v0, cnts = chains[ci]
                        s = (to_m(pt[0]) ^ to_m(pt[1])) & (K - 1)
                        if pt[0] == R_tab[s][0]:
                            if exc_count >= E_cap:
                                aborted = True
                                break
                            exc_count += 1
                        nxt = ec_add(pt, R_tab[s], p, a)
                        total_steps_opened += 1
                        cnts[s] += 1
                        if nxt is None:
                            u_end = (u0 + sum(cnts[k] * a_tab[k] for k in range(K))) % r
                            v_end = (v0 + sum(cnts[k] * b_tab[k] for k in range(K))) % r
                            if v_end != 0:
                                cand = ((-u_end) * pow(v_end, r - 2, r)) % r
                                if ec_mul(cand, G, p, a) == Q:
                                    recovered = cand
                                    break
                            res = sample_finite_point()
                            if res is None:
                                break
                            chains[ci] = [res[0], res[1], res[2], [0] * K]
                        else:
                            chains[ci][0] = nxt
                            if to_m(nxt[0]) < dp_thresh:
                                if dp_count >= S_max:
                                    aborted = True
                                    break
                                u_end = (u0 + sum(cnts[k] * a_tab[k] for k in range(K))) % r
                                v_end = (v0 + sum(cnts[k] * b_tab[k] for k in range(K))) % r
                                xm = to_m(nxt[0])
                                bidx = ((ha * xm + hb) % p) & (T_ht - 1)
                                # Online lookup + immediate early stopping!
                                for ox, ou, ov in buckets[bidx]:
                                    if ox == xm:
                                        if rec_attempts >= R_cap_small:
                                            aborted = True
                                            break
                                        rec_attempts += 1
                                        cands = []
                                        if ov != v_end:
                                            cands.append(((ou - u_end) * pow((v_end - ov) % r, r - 2, r)) % r)
                                        if (ov + v_end) % r != 0:
                                            cands.append(((-(ou + u_end)) * pow((ov + v_end) % r, r - 2, r)) % r)
                                        for cand in cands:
                                            if ec_mul(cand, G, p, a) == Q:
                                                recovered = cand
                                                break
                                        if recovered is not None:
                                            break
                                if recovered is not None:
                                    break
                                buckets[bidx].append((xm, u_end, v_end))
                                dp_count += 1
                                total_dps_opened += 1
                                res = sample_finite_point()
                                if res is None:
                                    break
                                chains[ci] = [res[0], res[1], res[2], [0] * K]

        if recovered is not None:
            if recovered == x_true:
                opened_successes += 1
            else:
                wrong_recoveries += 1

    return {
        "curve_p": p,
        "curve_r": r,
        "B": B,
        "L_max": L_max,
        "trials": num_trials,
        "opened_successes": opened_successes,
        "opened_success_rate": opened_successes / num_trials,
        "avg_steps_opened": total_steps_opened / num_trials,
        "max_steps_cap": B * L_max,
        "avg_dps_opened": total_dps_opened / num_trials,
        "wrong_recoveries": wrong_recoveries,
    }


def _rational_exp_neg(z: int, terms: int = 35) -> Fraction:
    """Strict rational upper bound on exp(-z) = 1 / exp(z) via truncated positive Taylor series for exp(z)."""
    denom = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        if k > 0:
            term = term * Fraction(z, k)
        denom += term
    return Fraction(1, 1) / denom


def compute_exact_gated_ledger(c_per_chain: int, c_const_per_batch: int):
    """Exact rational expected-work ledger for gated online K=1024 DP Pollard's rho."""
    r = P256_R
    p = P256_P
    C = 1000
    B = 8192
    K = 1024
    # DP predicate: x_mont < 2^158 => theta in [2^-98*(1 - 2^-20), 2^-98*(1 + 2^-20)] by Polya-Vinogradov + Weil
    theta_inv = 1 << 98
    delta_flush = 16 * theta_inv  # 2^102 batch steps per chain

    # Opened-run collision phase: exponent z = 7 => exp(-7) < 0.000912
    # (1023/1024) * N_col*(N_col - 1) / (2r) >= 7  =>  N_col >= sqrt((1024/1023) * 14 * r) + 1
    n_col_sq_num = 1024 * 14 * r
    n_col_sq_den = 1023
    n_col_min = math.isqrt((n_col_sq_num + n_col_sq_den - 1) // n_col_sq_den) + 2
    L_col = (n_col_min + B - 1) // B
    N_col = L_col * B
    L_max = L_col + delta_flush
    N_max = L_max * B
    assert Fraction(1023, 1024) * Fraction(N_col * (N_col - 1), 2 * r) >= 7

    # Online 2-universal DP hash table parameters (all natively 64-bit addressable):
    # mu_DP <= N_max * 2^-98 * (1 + 2^-20) ~ 4.02e9; S_max = 2^33 (~8.59e9, 2.13x mu_DP)
    S_max = 1 << 33
    T_ht = 1 << 34  # 16G 8-byte heads = 128 GiB
    # Expected non-matching probes <= S_max^2 / (2 * T_ht) + S_max^2 / (2*p) <= 2^31 + 1
    # Cap probes at Z_cap = 2^51 => Markov prob <= 2^31 / 2^51 = 2^-20 < 10^-6!
    Z_cap = 1 << 51
    E_cap = 64
    max_point_samples = K + B + S_max + E_cap

    # Exact rational failure bounds on an opened run:
    loss_trunc = _rational_exp_neg(7, 35)  # < 0.000911882
    loss_self = Fraction(1, B) + Fraction(1, B * B) + Fraction(B**4, 2 * r)
    loss_second_col = Fraction(B * delta_flush * N_max, r)
    # (1 - theta_min)^delta_flush <= exp(-16*(1 - 2^-20)) < exp(-15) < 3.1e-7
    loss_no_dp = _rational_exp_neg(15, 50)
    # Chernoff on genuine Binomial(N_max, theta_max) at S_max = 2^33 (> 2.13 * mu_DP, mu_DP ~ 4.02e9):
    # exp(-mu*(2.13*ln(2.13) - 1.13)) < exp(-1.9e9) << 10^-12
    loss_dp_overflow = Fraction(1, 10**12)
    loss_probe_cap = Fraction(S_max * (S_max - 1), 2 * Z_cap) * (Fraction(1, T_ht) + Fraction(1, p))
    loss_exc = Fraction((2 * K + 1) * N_max, E_cap * r)
    loss_zero_denom = Fraction(1, r)
    loss_zero_pair = Fraction(max_point_samples, r * r)
    loss_coins = Fraction(1, 10**12)

    delta_bad = (
        loss_self
        + loss_second_col
        + loss_no_dp
        + loss_dp_overflow
        + loss_probe_cap
        + loss_exc
        + loss_zero_denom
        + loss_zero_pair
        + loss_coins
    )
    p_run_lb = Fraction(1, 1) - loss_trunc - delta_bad
    assert p_run_lb > Fraction(998, 1000)

    # 64-bit coin-flip gate: choose least K_gate such that (K_gate / 2^64) * p_run_lb >= 39001 / 100000
    target_overall = Fraction(39001, 100000)
    gate_den = 1 << 64
    req_frac = target_overall * gate_den / p_run_lb
    K_gate = req_frac.numerator // req_frac.denominator
    if Fraction(K_gate, gate_den) * p_run_lb < target_overall:
        K_gate += 1
    assert Fraction(K_gate, gate_den) * p_run_lb >= target_overall
    assert Fraction(K_gate - 1, gate_den) * p_run_lb < target_overall
    p_gate = Fraction(K_gate, gate_den)
    p_overall_lb = p_gate * p_run_lb
    assert p_overall_lb >= Fraction(39, 100)

    # Exact rational upper bound on E[T_batch] for an opened run:
    # E[T_batch] <= delta_flush + 2 + (1/B) * sqrt((1024/1023) * (pi * r / 2)) + delta_bad * L_col
    pi_ub = Fraction(31415926535897932385, 10**19)  # strict upper bound on pi
    rad = Fraction(1024, 1023) * pi_ub * Fraction(r, 2)
    scale = 10**24
    # sqrt(rad) <= (isqrt(ceil(rad * scale^2)) + 1) / scale
    rad_scaled = (rad.numerator * scale * scale + rad.denominator - 1) // rad.denominator
    sqrt_rad_ub = Fraction(math.isqrt(rad_scaled) + 1, scale)
    E_T_batch_ub = Fraction(delta_flush + 2, 1) + sqrt_rad_ub / B + delta_bad * L_col

    # Exact verified batch instruction count
    ir_batch_clean = c_const_per_batch + B * c_per_chain
    # Outer loop per batch step: mov(1), bl(1), ldr+cbnz dp(2), ldr+cbnz exc(2), 128-bit L_max dec+test(4) = 10 insts
    ir_outer = 10
    ir_per_batch = ir_batch_clean + ir_outer

    # Deterministic upper bounds on all non-hot opened-run work (charged in full on every opened run):
    # - Preprocessing: decode, [r]Q=O, Q in {O,P,-P}, PQ=P+Q, K=1024 addends, B=8192 starts (9216 * 1.4e7 < 1.3e11),
    #   plus ht_heads[2^34] zero-init (2^33 stp xzr,xzr * 3 < 2.6e10), plus (ha, hb) coins -> charge 10^12!
    inst_preproc = 10**12
    # - Cold DP hits (capped at S_max = 2^33): counter flush (1024*2*600 ~ 1.23e6) + zero 1024 counters (2048)
    #   + 2-universal hash (130) + prepend node (30) + zero-retry SampleFinitePoint (< 1.4e7) => < 1.6e7; charge 20,000,000!
    inst_dp_cold = S_max * 20_000_000
    # - Online hash-chain non-matching probes (capped at Z_cap = 2^51): 30 insts/probe
    inst_probes = Z_cap * 30
    # - Online match recovery checks: at most 1 successful match (halts!) + at most 1/r degenerate matches;
    #   even better, cap total equal-x dual-sign recovery attempts at R_cap = 64 (prob > 64 equal-x degenerate matches < 2^-200!)
    #   No, even simpler: charge 10^4 recovery attempts * 4e7 = 4e11 (negligible)! Wait: keep 100% deterministic cap R_cap = 1024
    #   (prob >= 2 degenerate equal-x matches is <= (S_max^2 / r^2) < 2^-440, already covered by loss_zero_denom = 1/r!)
    R_cap = 1024
    inst_recovery = R_cap * 40_000_000
    # - Cold exceptional hits (capped at E_cap = 64): 20,000,000 each
    inst_exc_cold = E_cap * 20_000_000
    # - At most 1 immediate identity-start solve + output formatting
    inst_lucky_and_out = 21_000_000

    inst_non_hot_run = inst_preproc + inst_dp_cold + inst_probes + inst_recovery + inst_exc_cold + inst_lucky_and_out

    # Expected instructions on an opened run:
    E_inst_run_frac = E_T_batch_ub * ir_per_batch + inst_non_hot_run
    # Gate cost charged on EVERY run (1 fresh 64-bit coin read + compare + branch + fail return <= 16 insts):
    inst_gate = 16
    E_inst_total_frac = Fraction(inst_gate, 1) + p_gate * E_inst_run_frac
    E_inst_total_ceil = (E_inst_total_frac.numerator + E_inst_total_frac.denominator - 1) // E_inst_total_frac.denominator

    # Strict deterministic worst-case instructions on an opened run (disclosed alongside E_total):
    inst_run_worst = L_max * ir_per_batch + inst_non_hot_run

    W_total_expected = Fraction(E_inst_total_ceil, C)
    W_run_expected = E_inst_run_frac / C
    W_run_worst = Fraction(inst_run_worst, C)
    W_preproc = Fraction(inst_preproc, C)

    # Peak memory in bytes (all natively 64-bit addressable on a single machine):
    # - ht_heads[2^34] * 8 = 137,438,953,472 bytes (128 GiB)
    # - dp_nodes[2^33] * 104 = 893,353,197,568 bytes (832 GiB)
    # - Hot buffers for B=8192, K=1024:
    #   states(524288) + addends(65536) + dx(262144) + prod(262144) + idx(65536) +
    #   counters(8192*1024*16 = 134,217,728) + starts(524288) + queues(131072) = 136,052,736 bytes (~129.75 MiB)
    # - Code + stack + PQ + scratch <= 1,048,576 bytes (1 MiB)
    peak_bytes = T_ht * 8 + S_max * 104 + 136_052_736 + (1 << 20)

    time_log2_float = math.log2(float(W_total_expected))
    time_log2_num = math.ceil(time_log2_float * 10**6)
    time_log2_den = 10**6
    assert (time_log2_num / time_log2_den) - time_log2_float > 1e-7

    return {
        "B": B,
        "K": K,
        "L_col": L_col,
        "delta_flush": delta_flush,
        "L_max": L_max,
        "N_max": N_max,
        "K_gate": K_gate,
        "p_gate_float": float(p_gate),
        "p_run_lb_float": float(p_run_lb),
        "p_overall_lb_float": float(p_overall_lb),
        "loss_trunc_float": float(loss_trunc),
        "loss_self_float": float(loss_self),
        "loss_second_col_float": float(loss_second_col),
        "loss_probe_cap_float": float(loss_probe_cap),
        "delta_bad_float": float(delta_bad),
        "ir_batch_clean": ir_batch_clean,
        "eff_insts_per_step": float(Fraction(ir_per_batch, B)),
        "E_inst_total_ceil": E_inst_total_ceil,
        "W_total_expected_float": float(W_total_expected),
        "time_log2_exact_float": time_log2_float,
        "time_log2_claim_numerator": str(time_log2_num),
        "time_log2_claim_denominator": str(time_log2_den),
        "time_log2_claim_decimal": f"{time_log2_num / time_log2_den:.6f}",
        "opened_run_E_log2_float": math.log2(float(W_run_expected)),
        "per_run_worst_log2_float": math.log2(float(W_run_worst)),
        "preprocessing_log2_float": math.log2(float(W_preproc)),
        "memory_bytes": peak_bytes,
        "memory_log2_bytes_float": math.log2(float(peak_bytes)),
        "success_ge_0_39": p_overall_lb >= Fraction(39, 100),
    }


def main():
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {}
    seed = int(params.get("seed", 20261201))
    mod_r_trials = int(params.get("mod_r_trials", 50))
    small_rho_trials = int(params.get("small_rho_trials", 40))

    asm_res = run_asm_verification(seed)
    mod_res = verify_production_moduli_and_edges(seed, mod_r_trials)
    rho_res = run_small_curve_online_dp_rho(seed, small_rho_trials)
    ledger_res = compute_exact_gated_ledger(asm_res["c_per_chain"], asm_res["c_const_per_batch"])

    out = {
        "asm_simulation": asm_res,
        "production_moduli_and_edges": mod_res,
        "small_curve_online_dp_rho": rho_res,
        "cost_ledger": ledger_res,
        "all_checks": bool(
            asm_res["bit_exact_p256_match"]
            and asm_res["baseline_armv8a_scalar_only"]
            and mod_res["profile_p_r_valid"]
            and mod_res["identity_start_v_nonzero_immediate_solve_ok"]
            and mod_res["identity_start_v_zero_immediate_abort_ok"]
            and rho_res["wrong_recoveries"] == 0
            and ledger_res["success_ge_0_39"]
        ),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
