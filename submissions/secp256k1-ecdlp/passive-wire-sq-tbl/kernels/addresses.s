// ============================================================
// addresses.s - Address definitions for secp256k1 ECDLP solver
// ============================================================
// Memory layout and table addresses

#ifndef _ADDRESSES_S_
#define _ADDRESSES_S_

// ============================================================
// Memory Region Layout
// ============================================================

// Main memory arena: 4 GiB total
// Physical address (zero-based for kernel)
.set ADDR_BASE,          0x8000000000
.set ADDR_ARENA_START,   ADDR_BASE
.set ADDR_ARENA_END,     ADDR_BASE + 0x100000000  // 4 GiB

// ------------------------------------------------------------
// Working memory: 128 MiB for active computation
// ------------------------------------------------------------
.set ADDR_WORKING_BASE,  ADDR_BASE + 0x00000000
.set ADDR_WORKING_END,   ADDR_BASE + 0x08000000  // 128 MiB

// ------------------------------------------------------------
// Table memory: 512 MiB for precomputed tables
// ------------------------------------------------------------
.set ADDR_TABLE_BASE,    ADDR_BASE + 0x08000000
.set ADDR_TABLE_END,     ADDR_BASE + 0x28000000  // 512 MiB

// ------------------------------------------------------------
// Output memory: 1 MiB for results
// ------------------------------------------------------------
.set ADDR_OUTPUT_BASE,   ADDR_BASE + 0x28000000
.set ADDR_OUTPUT_END,    ADDR_BASE + 0x28100000  // 1 MiB

// ------------------------------------------------------------
// Scratch memory: 64 KiB for temp storage
// ------------------------------------------------------------
.set ADDR_SCRATCH_BASE,  ADDR_BASE + 0x28100000
.set ADDR_SCRATCH_END,   ADDR_BASE + 0x28110000  // 64 KiB

// ------------------------------------------------------------
// Counter memory: 16 KiB for atomic counters
// ------------------------------------------------------------
.set ADDR_COUNTER_BASE,  ADDR_BASE + 0x28110000
.set ADDR_COUNTER_END,   ADDR_BASE + 0x28114000  // 16 KiB

// ============================================================
// SQ Table Addresses (Point Squaring Tables)
// ============================================================
// Each table: 256 entries × 64 bytes = 16 KiB
// Total per SQ_*: 256 tables × 16 KiB = 4 MiB

// SQ_0: Standard squaring table (distinguished point set)
.set ADDR_SQ_0_START,    ADDR_TABLE_BASE + 0x00000000
.set ADDR_SQ_0_END,      ADDR_TABLE_BASE + 0x00400000

// SQ_1: First alternate squaring table
.set ADDR_SQ_1_START,    ADDR_TABLE_BASE + 0x00400000
.set ADDR_SQ_1_END,      ADDR_TABLE_BASE + 0x00800000

// SQ_2: Second alternate squaring table
.set ADDR_SQ_2_START,    ADDR_TABLE_BASE + 0x00800000
.set ADDR_SQ_2_END,      ADDR_TABLE_BASE + 0x00C00000

// SQ_M: Alternative table path (parallel walk)
.set ADDR_SQ_M_START,    ADDR_TABLE_BASE + 0x00C00000
.set ADDR_SQ_M_END,      ADDR_TABLE_BASE + 0x01000000

// ============================================================
// Window Table Addresses
// ============================================================
// Each fe_ge: 64 bytes (affine: 32B x + 32B y)
// Window tables: 2^w entries per table

// WBASE: Base point window table (256 windows)
// 16-bit windows × 65536 entries × 64B = 4 GiB per table (too large)
// Use 4-bit windows instead: 16 entries × 64B × 64 windows = 64 KiB
.set ADDR_WBASE_START,   ADDR_TABLE_BASE + 0x01000000
.set ADDR_WBASE_END,     ADDR_TABLE_BASE + 0x01010000

// WINC: Incremental point window table
.set ADDR_WINC_START,    ADDR_TABLE_BASE + 0x01010000
.set ADDR_WINC_END,      ADDR_TABLE_BASE + 0x01020000

// ============================================================
// XFRAME: Frame pointer tables
// ============================================================
// Static frame: 85 pointers × 8B = 680B
// Dynamic frame: 731 pointers × 8B = 5.8 KiB

.set ADDR_XFRAME_STATIC,  ADDR_TABLE_BASE + 0x01020000
.set ADDR_XFRAME_STATIC_END, ADDR_TABLE_BASE + 0x010202A8

.set ADDR_XFRAME_DYNAMIC, ADDR_TABLE_BASE + 0x010202A8
.set ADDR_XFRAME_DYNAMIC_END, ADDR_TABLE_BASE + 0x01021800

// ============================================================
// Table Sizes and Offsets
// ============================================================

// Each affine point: 64 bytes
.set SIZE_FE_GE,         64

// Each scalar: 32 bytes (256-bit)
.set SIZE_SCALAR,        32

// Table entry stride
.set STRIDE_SQ_ENTRY,    64

// Number of SQ tables
.set COUNT_SQ_TABLES,    4

// Number of table entries per SQ (256 tables × entries)
.set COUNT_SQ_ENTRIES,   256

// ============================================================
// Counter Addresses (Atomic Operations)
// ============================================================

// 64-bit counters for solver statistics
.set ADDR_COUNTER_POINTS_PROCESSED, ADDR_COUNTER_BASE + 0x000
.set ADDR_COUNTER_DISTINGUISHED,   ADDR_COUNTER_BASE + 0x008
.set ADDR_COUNTER_COLLISIONS,      ADDR_COUNTER_BASE + 0x010
.set ADDR_COUNTER_ABORTS,          ADDR_COUNTER_BASE + 0x018
.set ADDR_COUNTER_CYCLES,          ADDR_COUNTER_BASE + 0x020
.set ADDR_COUNTER_RNG_CALLS,       ADDR_COUNTER_BASE + 0x028

// ============================================================
// Atomic Operation Constants
// ============================================================

// Memory page size for DC ZVA operations
.set PAGE_SIZE,          65536  // 64 KiB

// DC ZVA block size (architectural minimum: 4 or 64 bytes)
// We use 2 KiB strides for quarter-zeroed HH_INLINE
.set DCZVA_SIZE,         2048

// Cache line size for DC ZVA
.set CACHE_LINE_SIZE,    64

// Number of DC ZVA operations per 2 KiB block
.set DCZVA_COUNT_PER_BLK, 32  // 2048 / 64

// ============================================================
// Output Buffer Addresses
// ============================================================

// Distinguished point output buffer
// Each entry: 32B (scalar) + 8B (length) = 40B
// 32768 entries × 40B = 1.28 MiB
.set ADDR_DISTINGUISHED_START, ADDR_OUTPUT_BASE
.set ADDR_DISTINGUISHED_END,   ADDR_OUTPUT_BASE + 0x00140000

// Solution output (when collision found)
.set ADDR_SOLUTION_START,     ADDR_OUTPUT_BASE + 0x00140000
.set ADDR_SOLUTION_END,       ADDR_OUTPUT_BASE + 0x00140040

// ============================================================
// Register Aliases for Common Addresses
// ============================================================
// Used in inline assembly to load base addresses

// x0-x7: Arguments / Temp (caller-saved)
// x8: Direct result / Temp
// x9-x15: Temp (caller-saved)
// x16-x18: IP0, IP2, IP3 / Platform
// x19-x28: Callee-saved
// x29: Frame pointer
// x30: Link register
// x31 / sp: Stack pointer

// Prefer x28 as table base register
.set REG_TABLE_BASE,     x28
.set REG_WORKING_BASE,   x27
.set REG_OUTPUT_BASE,    x26
.set REG_SCRATCH_BASE,   x25
.set REG_COUNTER_BASE,   x24

#endif // _ADDRESSES_S_
