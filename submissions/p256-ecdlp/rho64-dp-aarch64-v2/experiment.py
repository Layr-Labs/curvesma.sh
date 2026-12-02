#!/usr/bin/env python3
"""Self-contained verification, ARMv8-A scalar simulator, and exact rational ledger for P-256 rho64-dp-v2."""

from __future__ import annotations

import hashlib
import json
import math
import random
import re
import sys
from fractions import Fraction
from pathlib import Path

# Exact NIST P-256 (secp256r1) constants from tracks/p256-ecdlp/target-profile.json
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
EXPECTED_ASM_SHA256 = "787198ab09c76b8f21c8aa25af236f9da9fb0d47a9882314e989d271c112eedd"

ALLOWED_OPCODES = frozenset({
    "mul", "umulh", "add", "adds", "adc", "adcs", "sub", "subs", "sbc", "sbcs",
    "lsl", "lsr", "and", "orr", "eor", "mov", "movz", "movk", "csel",
    "ldr", "ldp", "str", "stp", "cbz", "cbnz", "tbnz", "b", "b.ne", "bl", "ret",
})

# Deterministic builder reproducing batch_step_p256.s byte-for-byte
# (SHA-256 787198ab09c76b8f21c8aa25af236f9da9fb0d47a9882314e989d271c112eedd),
# so the single-file isolated Docker runner needs no external file lookup.
def fp_sub_inline(a, b, t0, t1, t2):
    """a = (a - b) mod p, preserving all registers except a[0..3], t0, t1, t2.
    Requires x25 = p1 = 0x00000000ffffffff, x26 = p3 = 0xffffffff00000001.
    Exactly 11 scalar AArch64 instructions.
    """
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


def fp_mul_inline():
    """(x0..x3) = (x0..x3) * (x4..x7) * R^-1 mod p.
    Uses x0..x17, x19..x21; reads x24=-1, x25=p1, x26=p3.
    Preserves x22, x23, x24..x30, sp.
    Exactly 109 scalar AArch64 instructions.
    """
    return [
        "    // fp_mul_p256 (109 instructions): (x0..x3) = MontMul(x0..x3, x4..x7)",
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
        "    lsl   x16, x8,  #32",
        "    lsr   x17, x8,  #32",
        "    subs  x19, x8,  x16",
        "    sbc   x20, x8,  x17",
        "    adds  x9,  x9,  x16",
        "    adcs  x10, x10, x17",
        "    adcs  x11, x11, x19",
        "    adc   x8,  x20, xzr",
        "    lsl   x16, x9,  #32",
        "    lsr   x17, x9,  #32",
        "    subs  x19, x9,  x16",
        "    sbc   x20, x9,  x17",
        "    adds  x10, x10, x16",
        "    adcs  x11, x11, x17",
        "    adcs  x8,  x8,  x19",
        "    adc   x9,  x20, xzr",
        "    lsl   x16, x10, #32",
        "    lsr   x17, x10, #32",
        "    subs  x19, x10, x16",
        "    sbc   x20, x10, x17",
        "    adds  x11, x11, x16",
        "    adcs  x8,  x8,  x17",
        "    adcs  x9,  x9,  x19",
        "    adc   x10, x20, xzr",
        "    lsl   x16, x11, #32",
        "    lsr   x17, x11, #32",
        "    subs  x19, x11, x16",
        "    sbc   x20, x11, x17",
        "    adds  x8,  x8,  x16",
        "    adcs  x9,  x9,  x17",
        "    adcs  x10, x10, x19",
        "    adc   x11, x20, xzr",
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


def fp_sqr_inline():
    """(x0..x3) = (x0..x3)^2 * R^-1 mod p.
    Uses x0..x5, x8..x17, x19..x21; reads x24=-1, x25=p1, x26=p3.
    Preserves x6, x7, x22, x23, x24..x30, sp.
    Exactly 90 scalar AArch64 instructions.
    """
    return [
        "    // fp_sqr_p256 (90 instructions): (x0..x3) = MontSqr(x0..x3)",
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
        "    lsl   x16, x8,  #32",
        "    lsr   x17, x8,  #32",
        "    subs  x19, x8,  x16",
        "    sbc   x20, x8,  x17",
        "    adds  x9,  x9,  x16",
        "    adcs  x10, x10, x17",
        "    adcs  x11, x11, x19",
        "    adc   x8,  x20, xzr",
        "    lsl   x16, x9,  #32",
        "    lsr   x17, x9,  #32",
        "    subs  x19, x9,  x16",
        "    sbc   x20, x9,  x17",
        "    adds  x10, x10, x16",
        "    adcs  x11, x11, x17",
        "    adcs  x8,  x8,  x19",
        "    adc   x9,  x20, xzr",
        "    lsl   x16, x10, #32",
        "    lsr   x17, x10, #32",
        "    subs  x19, x10, x16",
        "    sbc   x20, x10, x17",
        "    adds  x11, x11, x16",
        "    adcs  x8,  x8,  x17",
        "    adcs  x9,  x9,  x19",
        "    adc   x10, x20, xzr",
        "    lsl   x16, x11, #32",
        "    lsr   x17, x11, #32",
        "    subs  x19, x11, x16",
        "    sbc   x20, x11, x17",
        "    adds  x8,  x8,  x16",
        "    adcs  x9,  x9,  x17",
        "    adcs  x10, x10, x19",
        "    adc   x11, x20, xzr",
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


def build_batch_step_p256_asm() -> str:
    lines = [
        "// Baseline ARMv8-A scalar assembly for P-256 batched incomplete affine rho step.",
        "// Uses only 64-bit general-purpose integer registers (x0-x17, x19-x30, sp).",
        "// Zero SIMD/NEON, zero crypto extensions, zero LS64, standard 64-bit addressing.",
        ".text",
        ".p2align 4",
        ".global batch_step_p256",
        ".global _batch_step_p256",
        "",
        "// BatchCtx layout (all 64-bit fields):",
        "//   [x0, #0]  B             (uint64_t, batch size >= 2)",
        "//   [x0, #8]  states        (uint64_t*, B * 64 bytes: X[4], Y[4] in Mont form)",
        "//   [x0, #16] addends       (uint64_t*, 64 * 64 bytes: Rx[4], Ry[4] in Mont form)",
        "//   [x0, #24] dx_buf        (uint64_t*, B * 32 bytes)",
        "//   [x0, #32] prod_buf      (uint64_t*, B * 32 bytes)",
        "//   [x0, #40] step_idx      (uint64_t*, B * 8 bytes; bit 63 = exceptional flag)",
        "//   [x0, #48] counters      (uint64_t*, B * 64 * 16 bytes: 128-bit counters)",
        "//   [x0, #56] dp_hits       (uint64_t*, B * 8 bytes)",
        "//   [x0, #64] dp_hit_count  (uint64_t, reset to 0 on entry)",
        "//   [x0, #72] exc_hits      (uint64_t*, B * 8 bytes)",
        "//   [x0, #80] exc_hit_count (uint64_t, reset to 0 on entry)",
        "batch_step_p256:",
        "_batch_step_p256:",
        "    // Prologue: save x19..x30 (96 bytes) + 128 bytes local frame = 224 bytes",
        "    sub   sp, sp, #224",
        "    stp   x19, x20, [sp, #128]",
        "    stp   x21, x22, [sp, #144]",
        "    stp   x23, x24, [sp, #160]",
        "    stp   x25, x26, [sp, #176]",
        "    stp   x27, x28, [sp, #192]",
        "    stp   x29, x30, [sp, #208]",
        "",
        "    // Save ctx and reset dp_hit_count, exc_hit_count to 0",
        "    str   x0, [sp, #72]",
        "    str   xzr, [x0, #64]",
        "    str   xzr, [x0, #80]",
        "",
        "    // Load P-256 modulus constants into pinned registers x24, x25, x26",
        "    mov   x24, #-1",
        "    movz  x25, #0xffff",
        "    movk  x25, #0xffff, lsl #16",
        "    movz  x26, #0x0001",
        "    movk  x26, #0xffff, lsl #32",
        "    movk  x26, #0xffff, lsl #48",
        "",
        "    // Load pointers from ctx",
        "    ldr   x1,  [x0, #0]       // B",
        "    str   x1,  [sp, #88]",
        "    ldr   x22, [x0, #8]       // states_ptr",
        "    ldr   x27, [x0, #16]      // addends_base",
        "    ldr   x23, [x0, #24]      // dx_ptr",
        "    ldr   x28, [x0, #32]      // prod_ptr",
        "    ldr   x29, [x0, #40]      // step_idx_ptr",
        "    ldr   x2,  [x0, #48]      // counters_base",
        "    str   x2,  [sp, #80]",
        "",
        "    // =====================================================================",
        "    // Forward sweep: i = 0 (no multiplication needed)",
        "    // =====================================================================",
        "    ldp   x8,  x9,  [x22, #0]",
        "    ldp   x10, x11, [x22, #16]",
        "    ldr   x12, [x22, #32]",
        "    eor   x16, x8,  x12",
        "    and   x16, x16, #63",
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
        "    sub   x30, x30, #1        // remaining count = B - 1",
        "",
        "    // =====================================================================",
        "    // Forward sweep hot loop: i = 1 .. B-1 (140 instructions per chain)",
        "    // Invariant: P_{i-1} in (x0..x3), x30 = B - i",
        "    // =====================================================================",
        "L_fwd_loop:",
        "    ldp   x8,  x9,  [x22, #0]",
        "    ldp   x10, x11, [x22, #16]",
        "    ldr   x12, [x22, #32]",
        "    eor   x16, x8,  x12",
        "    and   x16, x16, #63",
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
    lines += fp_mul_inline()
    lines += [
        "    stp   x0,  x1,  [x28], #16",
        "    stp   x2,  x3,  [x28], #16",
        "    add   x22, x22, #64",
        "    subs  x30, x30, #1",
        "    b.ne  L_fwd_loop",
        "",
        "    // =====================================================================",
        "    // Single batch inversion: (x0..x3) = P_{B-1}^-1 mod p (Mont form)",
        "    // =====================================================================",
        "    bl    L_fp_inv_p256",
        "",
        "    // Set up pointers for backward sweep (i = B-1 down to 1)",
        "    // Currently: x22 = &states[B], x23 = &dx_buf[B], x28 = &prod_buf[B], x29 = &step_idx[B]",
        "    sub   x22, x22, #64       // &states[B-1]",
        "    sub   x23, x23, #32       // &dx_buf[B-1]",
        "    sub   x28, x28, #64       // &prod_buf[B-2]",
        "    sub   x29, x29, #8        // &step_idx[B-1]",
        "    ldr   x30, [sp, #88]",
        "    sub   x30, x30, #1        // x30 = i = B - 1",
        "",
        "    // =====================================================================",
        "    // Backward sweep hot loop: i = B-1 .. 1 (629 instructions per chain)",
        "    // Invariant: inv = P_i^-1 in (x0..x3), x30 = i",
        "    // =====================================================================",
        "L_bwd_loop:",
        "    stp   x0,  x1,  [sp, #0]",
        "    stp   x2,  x3,  [sp, #16]",
        "    ldp   x4,  x5,  [x28, #0]",
        "    ldp   x6,  x7,  [x28, #16]",
        "    sub   x28, x28, #32",
    ]
    lines += fp_mul_inline()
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
        "    add   x12, x12, x30, lsl #10",
        "    add   x12, x12, x16, lsl #4",
        "    ldp   x13, x14, [x12, #0]",
        "    adds  x13, x13, #1",
        "    adc   x14, x14, xzr",
        "    stp   x13, x14, [x12, #0]",
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x8", "x9", "x10", "x11"), "x12", "x13", "x14")
    lines += fp_mul_inline()
    lines += [
        "    stp   x0,  x1,  [sp, #32]",
        "    stp   x2,  x3,  [sp, #48]",
    ]
    lines += fp_sqr_inline()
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
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x0", "x1", "x2", "x3"), "x12", "x13", "x14")
    lines += [
        "    ldp   x0,  x1,  [sp, #32]",
        "    ldp   x2,  x3,  [sp, #48]",
    ]
    lines += fp_mul_inline()
    lines += [
        "    ldp   x4,  x5,  [x22, #32]",
        "    ldp   x6,  x7,  [x22, #48]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    stp   x0,  x1,  [x22, #32]",
        "    stp   x2,  x3,  [x22, #48]",
        "    ldp   x2,  x3,  [x22, #16]",
        "    orr   x12, x3,  x2, lsr #28",
        "    cbz   x12, L_bwd_dp_hit",
        "L_bwd_dp_resume:",
        "L_bwd_exc_skip:",
        "    ldp   x0,  x1,  [sp, #0]",
        "    ldp   x2,  x3,  [sp, #16]",
        "    ldp   x4,  x5,  [x23, #0]",
        "    ldp   x6,  x7,  [x23, #16]",
        "    sub   x23, x23, #32",
    ]
    lines += fp_mul_inline()
    lines += [
        "    sub   x22, x22, #64",
        "    subs  x30, x30, #1",
        "    b.ne  L_bwd_loop",
        "",
        "    // =====================================================================",
        "    // Backward sweep epilogue: i = 0 (inv in x0..x3 is already dx_0^-1)",
        "    // =====================================================================",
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
    lines += fp_mul_inline()
    lines += [
        "    stp   x0,  x1,  [sp, #32]",
        "    stp   x2,  x3,  [sp, #48]",
    ]
    lines += fp_sqr_inline()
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
    ]
    lines += fp_sub_inline(("x4", "x5", "x6", "x7"), ("x0", "x1", "x2", "x3"), "x12", "x13", "x14")
    lines += [
        "    ldp   x0,  x1,  [sp, #32]",
        "    ldp   x2,  x3,  [sp, #48]",
    ]
    lines += fp_mul_inline()
    lines += [
        "    ldp   x4,  x5,  [x22, #32]",
        "    ldp   x6,  x7,  [x22, #48]",
    ]
    lines += fp_sub_inline(("x0", "x1", "x2", "x3"), ("x4", "x5", "x6", "x7"), "x12", "x13", "x14")
    lines += [
        "    stp   x0,  x1,  [x22, #32]",
        "    stp   x2,  x3,  [x22, #48]",
        "    ldp   x2,  x3,  [x22, #16]",
        "    orr   x12, x3,  x2, lsr #28",
        "    cbz   x12, L_bwd0_dp_hit",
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
        "    // =====================================================================",
        "    // Cold paths: exceptional dx == 0 and DP hit recording",
        "    // =====================================================================",
        "L_fwd0_exc:",
        "    ldr   x12, [sp, #72]      // ctx",
        "    ldr   x13, [x12, #72]     // exc_hits",
        "    ldr   x14, [x12, #80]     // exc_hit_count",
        "    str   xzr, [x13, x14, lsl #3]",
        "    add   x14, x14, #1",
        "    str   x14, [x12, #80]",
        "    orr   x16, x16, #0x8000000000000000",
        "    str   x16, [x29, #-8]",
        "    // Replace dx_0 with 1_mont = (1, 0xffffffff00000000, -1, 0x00000000fffffffe)",
        "    movz  x0,  #1",
        "    movz  x1,  #0xffff, lsl #32",
        "    movk  x1,  #0xffff, lsl #48",
        "    mov   x2,  #-1",
        "    movz  x3,  #0xfffe",
        "    movk  x3,  #0xffff, lsl #16",
        "    b     L_fwd0_resume",
        "",
        "L_fwd_exc:",
        "    ldr   x12, [sp, #72]      // ctx",
        "    ldr   x13, [x12, #72]     // exc_hits",
        "    ldr   x14, [x12, #80]     // exc_hit_count",
        "    ldr   x15, [sp, #88]      // B",
        "    sub   x15, x15, x30       // chain index i = B - x30",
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
        "    ldr   x12, [sp, #72]      // ctx",
        "    ldr   x13, [x12, #56]     // dp_hits",
        "    ldr   x14, [x12, #64]     // dp_hit_count",
        "    str   x30, [x13, x14, lsl #3]",
        "    add   x14, x14, #1",
        "    str   x14, [x12, #64]",
        "    b     L_bwd_dp_resume",
        "",
        "L_bwd0_dp_hit:",
        "    ldr   x12, [sp, #72]      // ctx",
        "    ldr   x13, [x12, #56]     // dp_hits",
        "    ldr   x14, [x12, #64]     // dp_hit_count",
        "    str   xzr, [x13, x14, lsl #3]",
        "    add   x14, x14, #1",
        "    str   x14, [x12, #64]",
        "    b     L_bwd0_done",
        "",
        "    // =====================================================================",
        "    // Internal Fermat inversion mod p (255 squarings + 12 multiplications)",
        "    // Input:  (x0..x3) in Montgomery form, x24=-1, x25=p1, x26=p3",
        "    // Output: (x0..x3) = a^(p-2) in Montgomery form",
        "    // Preserves x22, x23, x24..x29, sp",
        "    // =====================================================================",
        "L_fp_inv_p256:",
        "    sub   sp, sp, #176",
        "    stp   x22, x30, [sp, #160]",
        "    // Stack layout: [0..31]=x1, [32..63]=x2, [64..95]=x3, [96..127]=x30, [128..159]=tmp",
        "    stp   x0,  x1,  [sp, #0]",
        "    stp   x2,  x3,  [sp, #16]",
        "    // x2 = x1^2 * x1 (2^2 - 1)",
        "    movz  x22, #1",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #0]",
        "    ldp   x6,  x7,  [sp, #16]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #32]",
        "    stp   x2,  x3,  [sp, #48]",
        "    // x3 = x2^2 * x1 (2^3 - 1)",
        "    movz  x22, #1",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #0]",
        "    ldp   x6,  x7,  [sp, #16]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #64]",
        "    stp   x2,  x3,  [sp, #80]",
        "    // x6 = x3^(2^3) * x3 (2^6 - 1)",
        "    movz  x22, #3",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #64]",
        "    ldp   x6,  x7,  [sp, #80]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #128]",
        "    stp   x2,  x3,  [sp, #144]",
        "    // x12 = x6^(2^6) * x6 (2^12 - 1)",
        "    movz  x22, #6",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    // x15 = x12^(2^3) * x3 (2^15 - 1)",
        "    movz  x22, #3",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #64]",
        "    ldp   x6,  x7,  [sp, #80]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #128]",
        "    stp   x2,  x3,  [sp, #144]",
        "    // x30 = x15^(2^15) * x15 (2^30 - 1)",
        "    movz  x22, #15",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #96]",
        "    stp   x2,  x3,  [sp, #112]",
        "    // x32 = x30^(2^2) * x2 (2^32 - 1), save into [sp, #128]",
        "    movz  x22, #2",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #32]",
        "    ldp   x6,  x7,  [sp, #48]",
        "    bl    L_fp_mul_fn",
        "    stp   x0,  x1,  [sp, #128]",
        "    stp   x2,  x3,  [sp, #144]",
        "    // t = x32^(2^32) * x1 -> 0xffffffff_00000001",
        "    movz  x22, #32",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #0]",
        "    ldp   x6,  x7,  [sp, #16]",
        "    bl    L_fp_mul_fn",
        "    // t = t^(2^128) * x32 -> ...00000000_00000000_00000000_ffffffff",
        "    movz  x22, #128",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    // t = t^(2^32) * x32",
        "    movz  x22, #32",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #128]",
        "    ldp   x6,  x7,  [sp, #144]",
        "    bl    L_fp_mul_fn",
        "    // t = t^(2^30) * x30",
        "    movz  x22, #30",
        "    bl    L_fp_sqr_n",
        "    ldp   x4,  x5,  [sp, #96]",
        "    ldp   x6,  x7,  [sp, #112]",
        "    bl    L_fp_mul_fn",
        "    // t = t^(2^2) * x1 -> p - 2",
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
    lines += fp_sqr_inline()
    lines += [
        "    subs  x22, x22, #1",
        "    b.ne  L_fp_sqr_n",
        "    ret",
        "",
        "L_fp_mul_fn:",
    ]
    lines += fp_mul_inline()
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
    if pt is None:
        return None
    return (pt[0], (-pt[1]) % p)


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
    """Complete affine Shamir simultaneous double-and-add for [u]P + [v]Q (<= 2*bits group ops)."""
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


# ---------------------------------------------------------------------------
# Pure-Python Baseline ARMv8-A Scalar Simulator
# ---------------------------------------------------------------------------
class ScalarAArch64Sim:
    """Exact architectural simulator for the baseline ARMv8-A scalar subset in batch_step_p256.s."""

    def __init__(self, asm_text: str):
        self.insns: list[tuple[str, list[str]]] = []
        self.labels: dict[str, int] = {}
        self._parse(asm_text)

    @staticmethod
    def _split_operands(rest: str) -> list[str]:
        ops = []
        depth = 0
        cur = []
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
                raise ValueError(f"Disallowed opcode in scalar ARMv8-A audit: {op}")
            ops = self._split_operands(parts[1]) if len(parts) > 1 else []
            for tok in ops:
                if re.search(r"\b(x18|v\d+|q\d+|d\d+|s\d+|z\d+)\b", tok):
                    raise ValueError(f"Disallowed register in scalar ARMv8-A audit: {tok}")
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
            assert 0 <= addr < (1 << 64) and (addr & 7) == 0, f"Invalid 64-bit aligned load: {addr:#x}"
            return mem.get(addr, 0) & MASK64

        def store64(addr: int, val: int):
            assert 0 <= addr < (1 << 64) and (addr & 7) == 0, f"Invalid 64-bit aligned store: {addr:#x}"
            mem[addr] = val & MASK64

        def parse_addr(addr_expr: str, post_imm: str | None = None) -> tuple[int, str | None, int]:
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
            raise ValueError(f"Unsupported addressing mode: {addr_expr} / {post_imm}")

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
                a = get_r(ops[1])
                if len(ops) == 4 and ops[3].startswith("lsl"):
                    sh = self._imm(ops[3].split()[1])
                    b = (get_r(ops[2]) << sh) & MASK64
                elif ops[2].startswith("#"):
                    b = self._imm(ops[2])
                else:
                    b = get_r(ops[2])
                set_r(ops[0], a + b)
            elif op == "adds":
                a = get_r(ops[1])
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                res = a + b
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
                a = get_r(ops[1])
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                set_r(ops[0], a - b)
            elif op == "subs":
                a = get_r(ops[1])
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                res = a + ((~b) & MASK64) + 1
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
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                set_r(ops[0], get_r(ops[1]) & b)
            elif op == "orr":
                a = get_r(ops[1])
                if len(ops) == 4 and ops[3].startswith("lsr"):
                    sh = self._imm(ops[3].split()[1])
                    b = get_r(ops[2]) >> sh
                elif ops[2].startswith("#"):
                    b = self._imm(ops[2])
                else:
                    b = get_r(ops[2])
                set_r(ops[0], a | b)
            elif op == "eor":
                set_r(ops[0], get_r(ops[1]) ^ get_r(ops[2]))
            elif op == "mov":
                val = self._imm(ops[1]) if ops[1].startswith("#") else get_r(ops[1])
                set_r(ops[0], val)
            elif op == "movz":
                imm = self._imm(ops[1])
                sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
                set_r(ops[0], imm << sh)
            elif op == "movk":
                imm = self._imm(ops[1])
                sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
                cur = get_r(ops[0]) & ~(0xFFFF << sh)
                set_r(ops[0], cur | (imm << sh))
            elif op == "csel":
                cond = ops[3].lower()
                take = (flag_c == 1) if cond == "cs" else False
                set_r(ops[0], get_r(ops[1]) if take else get_r(ops[2]))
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
                bit = self._imm(ops[1])
                if (get_r(ops[0]) >> bit) & 1:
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
    """Audit and simulate embedded batch_step_p256.s on real P-256 vectors and verify Ir(B) and L_fp_inv_p256."""
    asm_text = build_batch_step_p256_asm()
    asm_sha256 = hashlib.sha256(asm_text.encode("utf-8")).hexdigest()
    assert asm_sha256 == EXPECTED_ASM_SHA256

    sibling = Path(__file__).resolve().parent / "batch_step_p256.s"
    sibling_matched = None
    if sibling.exists():
        sibling_sha = hashlib.sha256(sibling.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
        assert sibling_sha == asm_sha256
        sibling_matched = True

    sim = ScalarAArch64Sim(asm_text)
    rng = random.Random(seed)

    # Measure exact dynamic instruction count of L_fp_inv_p256 directly
    inv_test_val = rng.randrange(1, P256_P)
    inv_mont_in = to_mont_p256(inv_test_val)
    inv_limbs = to_limbs(inv_mont_in)
    inv_regs_in = {
        "x0": inv_limbs[0],
        "x1": inv_limbs[1],
        "x2": inv_limbs[2],
        "x3": inv_limbs[3],
        "x24": MASK64,
        "x25": 0x00000000FFFFFFFF,
        "x26": 0xFFFFFFFF00000001,
    }
    ir_fp_inv, inv_regs_out = sim.run("L_fp_inv_p256", inv_regs_in, {}, max_steps=100_000)
    got_inv = from_mont_p256(from_limbs([inv_regs_out[f"x{k}"] for k in range(4)]))
    assert (inv_test_val * got_inv) % P256_P == 1

    Q = ec_mul(rng.randrange(2, P256_R - 1), P256_G, P256_P, P256_A)
    PQ = ec_add(P256_G, Q, P256_P, P256_A)
    addends = []
    for _ in range(64):
        u_s, v_s = rng.randrange(1, P256_R), rng.randrange(1, P256_R)
        pt = ec_shamir_mul(u_s, v_s, P256_G, Q, PQ, P256_P, P256_A, 256)
        assert pt is not None
        addends.append(pt)

    # Find a valid P-256 point whose Montgomery x-coordinate is < 2^156 (a true production DP)
    dp_point = None
    for t in range(1, 200):
        x = (t * P256_RINV) % P256_P
        rhs = (pow(x, 3, P256_P) + P256_A * x + P256_B) % P256_P
        y = pow(rhs, (P256_P + 1) // 4, P256_P)
        if (y * y) % P256_P == rhs:
            dp_point = (x, y)
            assert to_mont_p256(x) < (1 << 156)
            break
    assert dp_point is not None

    def exec_batch(B: int, states_in, addends_in):
        mem: dict[int, int] = {}
        ctx_addr = 0x1000_0000
        states_addr = 0x2000_0000
        addends_addr = 0x3000_0000
        dx_addr = 0x4000_0000
        prod_addr = 0x5000_0000
        idx_addr = 0x6000_0000
        cnt_addr = 0x7000_0000
        dp_addr = 0x8000_0000
        exc_addr = 0x9000_0000

        ctx_fields = [B, states_addr, addends_addr, dx_addr, prod_addr, idx_addr, cnt_addr, dp_addr, 0, exc_addr, 0]
        for k, v in enumerate(ctx_fields):
            mem[ctx_addr + 8 * k] = v
        for s, (ax, ay) in enumerate(addends_in):
            for k, w in enumerate(to_limbs(to_mont_p256(ax)) + to_limbs(to_mont_p256(ay))):
                mem[addends_addr + s * 64 + 8 * k] = w
        for i, (sx, sy) in enumerate(states_in):
            for k, w in enumerate(to_limbs(to_mont_p256(sx)) + to_limbs(to_mont_p256(sy))):
                mem[states_addr + i * 64 + 8 * k] = w

        executed, _ = sim.run("batch_step_p256", {"x0": ctx_addr}, mem, max_steps=1_000_000)

        out_states = []
        out_cnts = []
        for i in range(B):
            lx = [mem[states_addr + i * 64 + 8 * k] for k in range(4)]
            ly = [mem[states_addr + i * 64 + 32 + 8 * k] for k in range(4)]
            out_states.append((from_mont_p256(from_limbs(lx)), from_mont_p256(from_limbs(ly))))
            c_tot = sum(mem.get(cnt_addr + i * 1024 + s * 16, 0) for s in range(64))
            out_cnts.append(c_tot)
        n_dp = mem[ctx_addr + 64]
        n_exc = mem[ctx_addr + 80]
        dp_hits = [mem[dp_addr + 8 * j] for j in range(n_dp)]
        exc_hits = [mem[exc_addr + 8 * j] for j in range(n_exc)]
        return executed, out_states, out_cnts, dp_hits, exc_hits

    # 1) Exact clean dynamic Ir(B) measurement for B = 4, 8, 12
    clean_ir = {}
    for B in (4, 8, 12):
        st = [
            ec_shamir_mul(rng.randrange(1, P256_R), rng.randrange(1, P256_R), P256_G, Q, PQ, P256_P, P256_A, 256)
            for _ in range(B)
        ]
        ir, got_st, got_cnt, dp_h, exc_h = exec_batch(B, st, addends)
        assert len(dp_h) == 0 and len(exc_h) == 0
        for i in range(B):
            s = (to_mont_p256(st[i][0]) ^ to_mont_p256(st[i][1])) & 63
            exp_pt = ec_add(st[i], addends[s], P256_P, P256_A)
            assert got_st[i] == exp_pt
            assert got_cnt[i] == 1
        clean_ir[B] = ir

    assert (clean_ir[8] - clean_ir[4]) % 4 == 0
    c_per = (clean_ir[8] - clean_ir[4]) // 4
    c_const = clean_ir[4] - 4 * c_per
    assert clean_ir[12] == c_const + 12 * c_per

    # 2) Verify all 4 cold paths across two batches:
    #    Case A (B=6): DP at i=0 (L_bwd0_dp_hit), i=3 (L_bwd_dp_hit); exc at i=1, 5 (L_fwd_exc).
    #    Case B (B=4): exc at i=0 (L_fwd0_exc), i=2 (L_fwd_exc); DP at i=3 (L_bwd_dp_hit).
    def make_unique_s_states(count: int):
        pts = []
        used_s = set()
        for _ in range(count):
            pt = ec_shamir_mul(rng.randrange(1, P256_R), rng.randrange(1, P256_R), P256_G, Q, PQ, P256_P, P256_A, 256)
            s = (to_mont_p256(pt[0]) ^ to_mont_p256(pt[1])) & 63
            while s in used_s:
                pt = ec_add(pt, P256_G, P256_P, P256_A)
                s = (to_mont_p256(pt[0]) ^ to_mont_p256(pt[1])) & 63
            used_s.add(s)
            pts.append((pt, s))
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
    assert got_st_a[0] == dp_point and got_st_a[3] == dp_point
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
    assert got_st_b[3] == dp_point and got_cnt_b[0] == 0 and got_cnt_b[2] == 0 and got_cnt_b[3] == 1

    return {
        "asm_sha256": asm_sha256,
        "sibling_file_matched": sibling_matched,
        "static_instruction_count": len(sim.insns),
        "baseline_armv8a_scalar_only": True,
        "ir_fp_inv_exact": ir_fp_inv,
        "clean_ir": clean_ir,
        "c_per_chain": c_per,
        "c_const_per_batch": c_const,
        "ir_at_B4096_exact": c_const + 4096 * c_per,
        "cold_case_a_dp_exc": {"dp": sorted(dp_a), "exc": sorted(exc_a)},
        "cold_case_b_dp_exc": {"dp": sorted(dp_b), "exc": sorted(exc_b)},
        "bit_exact_p256_match": True,
    }


def verify_production_moduli_and_edge_cases(seed: int, trials: int):
    """Verify P-256 profile parameters, mod-r recovery, Q in {O, P, -P}, Shamir, and SampleFinitePoint O-branches."""
    assert ec_is_on_curve(P256_G, P256_P, P256_A, P256_B)
    assert ec_mul(P256_R, P256_G, P256_P, P256_A) is None

    # Special challenges Q in {O, P, -P}
    assert ec_mul(0, P256_G, P256_P, P256_A) is None
    assert ec_mul(1, P256_G, P256_P, P256_A) == P256_G
    assert ec_mul(P256_R - 1, P256_G, P256_P, P256_A) == ec_neg(P256_G, P256_P)

    rng = random.Random(seed + 1)

    # Verify SampleFinitePoint() zero-retry O-handling on production P-256:
    x_test = rng.randrange(2, P256_R - 1)
    Q_test = ec_mul(x_test, P256_G, P256_P, P256_A)
    PQ_test = ec_add(P256_G, Q_test, P256_P, P256_A)
    assert PQ_test is not None

    # Case A: [u]P + [v]Q == O with v != 0 => immediate solve without retry
    v_lucky = rng.randrange(1, P256_R)
    u_lucky = (-v_lucky * x_test) % P256_R
    y_lucky = ec_shamir_mul(u_lucky, v_lucky, P256_G, Q_test, PQ_test, P256_P, P256_A, 256)
    assert y_lucky is None
    cand_lucky = ((-u_lucky) * pow(v_lucky, P256_R - 2, P256_R)) % P256_R
    assert ec_mul(cand_lucky, P256_G, P256_P, P256_A) == Q_test and cand_lucky == x_test

    # Case B: [0]P + [0]Q == O with v == 0 => immediate abort without retry
    y_zero = ec_shamir_mul(0, 0, P256_G, Q_test, PQ_test, P256_P, P256_A, 256)
    assert y_zero is None

    # Test production scalar recovery mod r (both signed identities)
    ok = 0
    for _ in range(trials):
        x = rng.randrange(2, P256_R - 1)
        u1, v1 = rng.randrange(P256_R), rng.randrange(P256_R)
        v2 = rng.randrange(P256_R)
        while v2 == v1 or (v1 + v2) % P256_R == 0:
            v2 = rng.randrange(P256_R)
        # Positive match: u1 + v1*x == u2 + v2*x mod r
        u2_pos = (u1 + (v1 - v2) * x) % P256_R
        x_pos = ((u1 - u2_pos) * pow((v2 - v1) % P256_R, P256_R - 2, P256_R)) % P256_R
        assert x_pos == x
        # Negated match: u1 + v1*x == -(u2 + v2*x) mod r
        u2_neg = (-(u1 + (v1 + v2) * x)) % P256_R
        x_neg = ((-(u1 + u2_neg)) * pow((v1 + v2) % P256_R, P256_R - 2, P256_R)) % P256_R
        assert x_neg == x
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
    raise RuntimeError(f"No prime-order a=-3 curve found over F_{p}")


def run_small_curve_dp_rho_trials(seed: int, num_trials: int):
    """Run genuine multi-step K=64-adding DP Pollard's rho with strictly zero-retry SampleFinitePoint."""
    p, a, b, r, G = _find_small_a_minus_3_curve(10007)
    bits_r = r.bit_length()
    rng = random.Random(seed + 2)
    r_mont_small = (1 << 16) % p

    def to_m(v: int) -> int:
        return (v * r_mont_small) % p

    K = 64
    B = 4
    n_col = int(math.ceil(math.sqrt((64.0 / 63.0) * 2.0 * math.log(1.0 / 0.59) * r)))
    L_col = max(1, (n_col + B - 1) // B)
    dp_thresh = p // 8
    flush_steps = 12
    L_total = L_col + flush_steps
    S_max = 1024
    E_cap = 64

    successes = 0
    wrong_recoveries = 0
    lucky_identity_solves = 0
    zero_pair_aborts = 0
    total_dps = 0
    total_steps_exec = 0

    for _ in range(num_trials):
        x_true = rng.randrange(0, r)
        Q = ec_mul(x_true, G, p, a)

        # Solver sees ONLY (p, a, b, r, G, Q), NEVER x_true!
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
            assert PQ is not None

            def sample_finite_point():
                """Strictly bounded single-draw construction (ZERO retry loops)."""
                nonlocal recovered, aborted, lucky_identity_solves, zero_pair_aborts
                u = rng.randrange(0, r)
                v = rng.randrange(0, r)
                pt = ec_shamir_mul(u, v, G, Q, PQ, p, a, bits_r)
                if pt is None:
                    if v != 0:
                        cand = ((-u) * pow(v, r - 2, r)) % r
                        if ec_mul(cand, G, p, a) == Q:
                            recovered = cand
                            lucky_identity_solves += 1
                    else:
                        aborted = True
                        zero_pair_aborts += 1
                    return None
                return pt, u, v

            # Build K=64 addends using zero-retry single-draw rule
            a_tab = []
            b_tab = []
            R_tab = []
            for _s in range(K):
                res = sample_finite_point()
                if res is None:
                    break
                pt_s, a_s, b_s = res
                R_tab.append(pt_s)
                a_tab.append(a_s)
                b_tab.append(b_s)

            # Build B initial chain starts using zero-retry single-draw rule
            chains = []
            if recovered is None and not aborted:
                for _ci in range(B):
                    res = sample_finite_point()
                    if res is None:
                        break
                    pt0, u0, v0 = res
                    chains.append([pt0, u0, v0, [0] * K])

            dp_records = []
            exc_count = 0

            if recovered is None and not aborted:
                for _step in range(L_total):
                    if recovered is not None or aborted:
                        break
                    for ci in range(B):
                        if recovered is not None or aborted:
                            break
                        pt, u0, v0, cnts = chains[ci]
                        s = (to_m(pt[0]) ^ to_m(pt[1])) & 63
                        if pt[0] == R_tab[s][0]:
                            if exc_count >= E_cap:
                                aborted = True
                                break
                            exc_count += 1
                        nxt = ec_add(pt, R_tab[s], p, a)
                        total_steps_exec += 1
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
                                if len(dp_records) >= S_max:
                                    aborted = True
                                    break
                                u_end = (u0 + sum(cnts[k] * a_tab[k] for k in range(K))) % r
                                v_end = (v0 + sum(cnts[k] * b_tab[k] for k in range(K))) % r
                                dp_records.append((nxt[0], u_end, v_end))
                                res = sample_finite_point()
                                if res is None:
                                    break
                                chains[ci] = [res[0], res[1], res[2], [0] * K]

                total_dps += len(dp_records)
                if recovered is None and not aborted:
                    dp_records.sort(key=lambda rec: rec[0])
                    for idx in range(len(dp_records) - 1):
                        x1, u1, v1 = dp_records[idx]
                        x2, u2, v2 = dp_records[idx + 1]
                        if x1 == x2:
                            cands = []
                            if v1 != v2:
                                cands.append(((u1 - u2) * pow((v2 - v1) % r, r - 2, r)) % r)
                            if (v1 + v2) % r != 0:
                                cands.append(((-(u1 + u2)) * pow((v1 + v2) % r, r - 2, r)) % r)
                            for cand in cands:
                                if ec_mul(cand, G, p, a) == Q:
                                    recovered = cand
                                    break
                            if recovered is not None:
                                break

        if recovered is not None:
            if recovered == x_true:
                successes += 1
            else:
                wrong_recoveries += 1

    return {
        "curve_p": p,
        "curve_r": r,
        "K": K,
        "B": B,
        "L_col": L_col,
        "flush_steps": flush_steps,
        "trials": num_trials,
        "successes": successes,
        "empirical_success_rate": successes / num_trials,
        "wrong_recoveries": wrong_recoveries,
        "lucky_identity_solves": lucky_identity_solves,
        "zero_pair_aborts": zero_pair_aborts,
        "avg_dps_per_trial": total_dps / num_trials,
        "avg_steps_per_trial": total_steps_exec / num_trials,
    }


def compute_exact_cost_ledger(c_per_chain: int, c_const_per_batch: int):
    """Compute exact rational deterministic worst-case instruction bound and verify all inequalities."""
    r = P256_R
    C = 1000
    B = 4096
    K = 64
    S_max = 1 << 30
    E_cap = 64

    # Step budget: Teske-adjusted collision prob >= 0.41
    n_col_sq_num = 64 * 2 * 527633 * r
    n_col_sq_den = 63 * 1_000_000
    n_col = math.isqrt((n_col_sq_num + n_col_sq_den - 1) // n_col_sq_den) + 1
    L_col = (n_col + B - 1) // B

    theta_inv = 1 << 100
    delta_flush = 20 * theta_inv
    L_total = L_col + delta_flush
    N_total = L_total * B

    # Exact non-birthday loss bounds:
    loss_self = Fraction(1, B) + Fraction(1, B * B) + Fraction(B**4, 2 * r)
    loss_second_col = Fraction(B * delta_flush * N_total, r)
    loss_no_dp = Fraction(1, 10**8)
    loss_dp_overflow = Fraction(1, 10**12)
    loss_exc = Fraction(65 * N_total, E_cap * r)
    loss_zero_denom = Fraction(1, r)
    # Total calls to SampleFinitePoint() <= K + B + S_max + E_cap:
    # - u=v=0 identity-abort prob: <= (K + B + S_max + E_cap) / r^2 < 2^-480
    # - 64-draw scalar rejection failure: <= 2*(K + B + S_max + E_cap) * (2^-31)^64 < 2^-1950
    max_point_samples = K + B + S_max + E_cap
    loss_zero_pair_abort = Fraction(max_point_samples, r * r)
    loss_coins = Fraction(1, 10**12)

    total_non_birthday_loss = (
        loss_self
        + loss_second_col
        + loss_no_dp
        + loss_dp_overflow
        + loss_exc
        + loss_zero_denom
        + loss_zero_pair_abort
        + loss_coins
    )
    p_success_lb = Fraction(41, 100) - total_non_birthday_loss
    assert p_success_lb >= Fraction(409, 1000)

    # Exact deterministic worst-case instruction ledger (all paths strictly capped):
    ir_batch_clean = c_const_per_batch + B * c_per_chain
    ir_outer_per_batch = 10
    inst_hot_batches = L_total * (ir_batch_clean + ir_outer_per_batch)

    # Cold DP handling + single-draw Shamir fresh restart (capped at S_max = 2^30)
    inst_dp_cold_total = S_max * 20_000_000

    # Cold exceptional addition handling + possible single-draw restart (capped at E_cap = 64)
    inst_exc_cold_total = E_cap * 20_000_000

    # At most one immediate halt solve when SampleFinitePoint() hits [u]P+[v]Q=O with v!=0
    inst_lucky_solve = 20_000_000

    # Preprocessing & setup (input decode, [r]Q=O, Q in {O, P, -P}, PQ=P+Q, K=64 addends, B=4096 starts, zero buffers)
    inst_preprocessing = 10**12

    # 16-pass 16-bit LSD radix sort of <= S_max = 2^30 96-byte records (all 64-bit counters/offsets)
    inst_radix_sort = S_max * 16 * 100 + 16 * 10**6

    # Full worst-case dual-sign adjacent scan across ALL S_max pairs (zero rarity assumption)
    inst_scan_and_recovery = S_max * 40_000_000

    # Final canonical JSON output formatting
    inst_output = 10**6

    inst_total = (
        inst_preprocessing
        + inst_hot_batches
        + inst_dp_cold_total
        + inst_exc_cold_total
        + inst_lucky_solve
        + inst_radix_sort
        + inst_scan_and_recovery
        + inst_output
    )
    W_total = Fraction(inst_total, C)
    W_preproc = Fraction(inst_preprocessing, C)

    peak_bytes = 2 * S_max * 96 + 524_288 + 5_083_136 + (1 << 20)

    time_log2_float = math.log2(float(W_total))
    preproc_log2_float = math.log2(float(W_preproc))
    mem_log2_float = math.log2(float(peak_bytes))

    time_log2_num = math.ceil(time_log2_float * 10**6)
    time_log2_den = 10**6
    assert (time_log2_num / time_log2_den) - time_log2_float > 1e-7

    return {
        "B": B,
        "K": K,
        "L_col": L_col,
        "delta_flush": delta_flush,
        "L_total": L_total,
        "N_total": N_total,
        "max_point_samples": max_point_samples,
        "ir_batch_clean": ir_batch_clean,
        "eff_insts_per_step": float(Fraction(ir_batch_clean + ir_outer_per_batch, B)),
        "inst_hot_batches": inst_hot_batches,
        "inst_non_hot_total": inst_total - inst_hot_batches,
        "inst_total": inst_total,
        "W_total_float": float(W_total),
        "time_log2_exact_float": time_log2_float,
        "time_log2_claim_numerator": str(time_log2_num),
        "time_log2_claim_denominator": str(time_log2_den),
        "time_log2_claim_decimal": f"{time_log2_num / time_log2_den:.6f}",
        "preprocessing_log2_float": preproc_log2_float,
        "memory_bytes": peak_bytes,
        "memory_log2_bytes_float": mem_log2_float,
        "loss_self_float": float(loss_self),
        "loss_second_col_float": float(loss_second_col),
        "loss_zero_pair_abort_float": float(loss_zero_pair_abort),
        "total_non_birthday_loss_float": float(total_non_birthday_loss),
        "p_success_lb_float": float(p_success_lb),
        "success_ge_0_39": p_success_lb >= Fraction(39, 100),
    }


def main():
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {}
    seed = int(params.get("seed", 20261201))
    mod_r_trials = int(params.get("mod_r_trials", 50))
    small_rho_trials = int(params.get("small_rho_trials", 60))

    asm_res = run_asm_verification(seed)
    mod_res = verify_production_moduli_and_edge_cases(seed, mod_r_trials)
    rho_res = run_small_curve_dp_rho_trials(seed, small_rho_trials)
    ledger_res = compute_exact_cost_ledger(asm_res["c_per_chain"], asm_res["c_const_per_batch"])

    out = {
        "asm_simulation": asm_res,
        "production_moduli_and_edges": mod_res,
        "small_curve_dp_rho": rho_res,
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
