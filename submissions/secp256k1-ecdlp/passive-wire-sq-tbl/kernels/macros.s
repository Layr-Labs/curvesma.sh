// ============================================================
// macros.s - Assembly macros for secp256k1 ECDLP solver
// ============================================================
// Common macros used by all kernels

#ifndef _MACROS_S_
#define _MACROS_S_

// ============================================================
// Include Address Definitions
// ============================================================

#include "addresses.s"

// ============================================================
// Load/Store Macros
// ============================================================

// Load 64-bit value into register
.macro LDR64 rd, base, offset
    ldr \rd, [\base, \offset]
.endm

// Store 64-bit value from register
.macro STR64 rs, base, offset
    str \rs, [\base, \offset]
.endm

// Load 256-bit value (four registers)
// rd: start register, base+offset: memory location
.macro LDR256 rd, base, offset
    ldp \rd\()2, \rd\()3, [\base, #(\offset + 16)]
    ldp \rd\()0, \rd\()1, [\base, #(\offset + 0)]
.endm

// Store 256-bit value (four registers)
.macro STR256 rs, base, offset
    stp \rs\()0, \rs\()1, [\base, #(\offset + 0)]
    stp \rs\()2, \rs\()3, [\base, #(\offset + 16)]
.endm

// Load 512-bit affine point (x, y)
// Only loads x-coord since y is derived
.macro LDR_POINT rd, base, offset
    LDR256 \rd, \base, \offset
.endm

// Store 512-bit affine point
.macro STR_POINT rs, base, offset
    STR256 \rs, \base, \offset
.endm

// ============================================================
// Memory Barrier Macros
// ============================================================

// Full system data synchronization barrier
.macro BARRIER_DSB
    dsb sy
.endm

// Data memory barrier
.macro BARRIER_DMB
    dmb ish
.endm

// Instruction synchronization barrier
.macro BARRIER_ISB
    isb sy
.endm

// ============================================================
// Cache Operation Macros
// ============================================================

// Zero a cache line using DC ZVA
// va: virtual address (must be aligned to cache line size)
.macro DC_ZERO_CACHELINE va
    dc zva, \va
.endm

// Zero a 2 KiB block (Quarter-zeroed HH_INLINE stride)
// Uses 32 DC ZVA operations
// va: start address (must be 64-byte aligned)
.macro DC_ZERO_BLOCK_2K va, tmp
    add \tmp, \va, #2048
1:
    DC_ZERO_CACHELINE \va
    add \va, \va, #64
    cmp \va, \tmp
    b.ne 1b
.endm

// ============================================================
// Atomic Operation Macros
// ============================================================

// LL/SC pair load
.macro ATOMIC_LDLR rd, addr
    ldaxr \rd, [\addr]
.endm

// LL/SC pair store
.macro ATOMIC_STLX status, rs, addr
    stlxr \status, \rs, [\addr]
.endm

// LSE atomic swap (swap and return old value)
.macro ATOMIC_SWAP rd, rs, addr
    swp \rd, \rs, [\addr]
.endm

// LSE atomic compare-and-swap (CAS)
.macro ATOMIC_CASP rd, rn, addr
    casp \rd, \rn, [\addr]
.endm

// LSE atomic add
.macro ATOMIC_ADD rd, rs, addr
    ldadd \rs, \rd, [\addr]
.endm

// LSE atomic increment
.macro ATOMIC_INC rd, addr
    ldadd xzr, \rd, [\addr]
.endm

// ============================================================
// Arithmetic Macros
// ============================================================

// Add with carry (extended precision)
// Add with carry flag detection
.macro ADCX rd, rs1, rs2
    adds \rd, \rs1, \rs2
    cinc \rd, \rd, cs  // Increment if carry
.endm

// Multiply and add (core of field multiplication)
// Generic NEON is preferred for full 256-bit ops
.macro MULADD rd, rs1, rs2, carry
    umulh \carry, \rs1, \rs2
    madd \rd, \rs1, \rs2, \rd
.endm

// ============================================================
// Condition Code Macros
// ============================================================

// Test if bit set (preferred over tst + bne)
.macro TEST_BIT reg, bit, label
    tbnz \reg, \bit, \label
.endm

// Test if bit clear
.macro TEST_BIT_CLR reg, bit, label
    tbz \reg, \bit, \label
.endm

// ============================================================
// Loop Macros
// ============================================================

// Unrolled loop macro
.macro UNROLL_LOOP count, body
    .irp i, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
        .if \i < \count
            \body \i
        .endif
    .endr
.endm

// Fixed-point iteration loop
.macro LOOP_ITER count, label
    mov x0, \count
    \label:
    subs x0, x0, #1
    b.ne \label
.endm

// ============================================================
// Pointer Calculation Macros
// ============================================================

// Calculate address from base + index * scale
.macro INDEX_ADDR rd, base, idx, scale
    mov \rd, \idx
    lsl \rd, \rd, \scale  // scale = log2(bytes)
    add \rd, \base, \rd
.endm

// Load address from constant pool
.macro LOAD_ADDR rd, sym
    adrp \rd, \sym
    add \rd, \rd, #:lo12:\sym
.endm

// Load 128-bit constant (NEON pair)
.macro LOAD_CONST_V128 rd, sym, tmp
    LOAD_ADDR \tmp, \sym
    ldr q\rd, [\tmp]
.endm

// ============================================================
// RNDR Access Macro
// ============================================================

// Read from hardware RNG
// Must check RNDRRS if RNDR fails
.macro READ_RNDR rd
    mrs \rd, rndr
.endm

// Read from hardware RNG (with retry status)
.macro READ_RNDRRS rd, status
    mrs \rd, rndrrs
.endm

// ============================================================
// Branch Macros
// ============================================================

// Call function with return address
.macro CALL fn
    bl \fn
.endm

// Return from function
.macro RET_FN
    ret
.endm

// Unconditional branch with hint
.macro B_HINT label
    b \label
    .hint 0
.endm

// ============================================================
// Stack Frame Macros
// ============================================================

// Push callee-saved registers
.macro PUSH_CALLEE_REGS
    stp x19, x20, [sp, #-96]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
.endm

// Pop callee-saved registers
.macro POP_CALLEE_REGS
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #96
.endm

// Push 256-bit value
.macro PUSH256 r
    stp \r\()0, \r\()1, [sp, #-32]!
    stp \r\()2, \r\()3, [sp, #16]
.endm

// Pop 256-bit value
.macro POP256 r
    ldp \r\()2, \r\()3, [sp, #16]
    ldp \r\()0, \r\()1, [sp], #32
.endm

// ============================================================
// NEON/SVE Macros for SIMD Operations
// ============================================================

.macro VZERO_V128 vd
    movi v\vd\().2d, #0
.endm

.macro VLOAD_V128 vd, addr
    ldr q\vd, [\addr]
.endm

.macro VSTORE_V128 vs, addr
    str q\vs, [\addr]
.endm

// ============================================================
// Error Handling Macros
// ============================================================

// Branch to error handler if carry (overflow)
.macro CHECK_OVERFLOW reg, handler
    b.cs \handler
.endm

// Branch to error if zero (div by zero)
.macro CHECK_ZERO reg, handler
    cbz \reg, \handler
.endm

// ============================================================
// Timing/Placeholder Macros
// ============================================================

// No-operation macro (for alignment)
.macro NOP_FILL count
    .rept \count
        nop
    .endr
.endm

// ============================================================
// Entry/Exit Function Macros
// ============================================================

// Begin function definition
.macro BEGIN_FUNC name
    .global \name
    .type \name, %function
    .balign 16
\name:
    // Function prologue
.endm

// End function definition
.macro END_FUNC name
    .size \name, . - \name
.endm

#endif // _MACROS_S_
