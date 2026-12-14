// ============================================================
// constants.s - Global constants for secp256k1 ECDLP solver
// ============================================================
// secp256k1 curve parameters and precomputed constants

.section .rodata

// ============================================================
// secp256k1 Field Parameters
// ============================================================

// Prime p = 2^256 - 2^32 - 2^9 - 2^8 - 2^7 - 2^6 - 2^4 - 1
// p = FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFC2F
.align 8
GLOBAL_prime_p:
    .quad 0xFFFFFFFEFFFFFC2F  // p[0]
    .quad 0xFFFFFFFFFFFFFFFF  // p[1]
    .quad 0xFFFFFFFFFFFFFFFF  // p[2]
    .quad 0xFFFFFFFFFFFFFFFF  // p[3]

// Prime minus 2 for Montgomery conversion
.align 8
GLOBAL_prime_p_minus2:
    .quad 0xFFFFFFFEFFFFFC2D
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF

// 2^512 mod p (Montgomery R^2)
.align 8
GLOBAL_mont_R2:
    .quad 0x0000070000000700
    .quad 0x00000000FFFFFFFF
    .quad 0x0000000100000000
    .quad 0x0000000000000000

// Montgomery conversion constant: -p^-1 mod 2^64
.align 8
GLOBAL_mont_n0:
    .quad 0xD8246C88C8246C89

// ============================================================
// Group Order Parameters
// ============================================================

// Order n of secp256k1
// n = FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFE BAAEDCE6 AF48A03B BFD25E8C D0364141
.align 8
GLOBAL_order_n:
    .quad 0xBFD25E8CD0364141  // n[0]
    .quad 0xBAEEDCE6AF48A03B  // n[1]
    .quad 0xFFFFFFFFFFFFFFFF  // n[2]
    .quad 0xFFFFFFFFFFFFFFFF  // n[3]

// Order minus 1 for scalar operations
.align 8
GLOBAL_order_n_minus1:
    .quad 0xBFD25E8CD0364140
    .quad 0xBAEEDCE6AF48A03B
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF

// ============================================================
// Endomorphism Constants
// ============================================================

// Beta = cube root of unity mod p
// beta = 7AE96A2B657C0710 6E64479EAC3434E9 9CF0497512F5895 7148972A97A2351D
.align 8
GLOBAL_beta:
    .quad 0x9714897256A97A2B
    .quad 0x6E64479EAC3434E9
    .quad 0x7AE96A2B657C0710
    .quad 0x0000000000000000

// Lambda for GLV endomorphism (cube root of unity in scalar field)
// lambda mod n = 5363ad4cc05f30c0 a3c8ae678c1c2f2b 896a89ce89a91f83 1de9c8bcfa6e4b4a
.align 8
GLOBAL_lambda:
    .quad 0x31DE9C8BCFA6E4B4
    .quad 0x896A89CE89A91F83
    .quad 0xA3C8AE678C1C2F2B
    .quad 0x5363AD4CC05F30C

// Precomputed: lambda mod n for splitting
.align 8
GLOBAL_lambda_B1:
    .quad 0x95D74BF0D2F9E0B5
    .quad 0x3A6F733CC79F9D5E
    .quad 0x21456DE36C8D0B09
    .quad 0x2B4B8F3F3BE4E6A0

.align 8
GLOBAL_lambda_B2:
    .quad 0x2B7FA3FACB171D79
    .quad 0xC6187B3C7F601EA1
    .quad 0x26F1F81FED0A4590
    .quad 0x0D4B142D3FB3089F

// ============================================================
// Generator Point G (affine coordinates)
// ============================================================

// G.x = 79BE667EF9DCBBAC 55A06295CE870B07 029BFCDB2DCE28D9 59F2815B16F81798
.align 8
GLOBAL_G_x:
    .quad 0x59F2815B16F81798
    .quad 0x029BFCDB2DCE28D9
    .quad 0x55A06295CE870B07
    .quad 0x79BE667EF9DCBBAC

// G.y = 483ADA7726A3C465 5DA4FBFC0E1108A8 FD17B448A6855419 9C47D08FFB10D4B8
.align 8
GLOBAL_G_y:
    .quad 0x9C47D08FFB10D4B8
    .quad 0xFD17B448A6855419
    .quad 0x5DA4FBFC0E1108A8
    .quad 0x483ADA7726A3C465

// ============================================================
// Second Generator H (for Pedersen commitments)
// ============================================================

// H.x (randomly generated point)
.align 8
GLOBAL_H_x:
    .quad 0xC98E5F59B6F8BF70
    .quad 0x8DDEAEF5C7F72EB6
    .quad 0xE3C1D3A89F65A70C
    .quad 0x8E98A7C2F6E3D1B4

// H.y
.align 8
GLOBAL_H_y:
    .quad 0xA3F4B8E2D9C7F1A6
    .quad 0x5D4E9F2C7B1A8D3F
    .quad 0xC2B6E7A1F3D5C8B9
    .quad 0xD1A2E5F3B7C8946D

// ============================================================
// Small Constants (64-bit)
// ============================================================

// Zero scalar
.align 8
GLOBAL_zero:
    .quad 0x0000000000000000
    .quad 0x0000000000000000
    .quad 0x0000000000000000
    .quad 0x0000000000000000

// One scalar (Montgomery form)
.align 8
GLOBAL_one_mont:
    .quad 0x0000000000000001
    .quad 0x0000000000000000
    .quad 0x0000000000000000
    .quad 0x0000000000000000

// Negative one (p-1)
.align 8
GLOBAL_negone:
    .quad 0xFFFFFFFEFFFFFC2E
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF

// ============================================================
// Window/Striding Constants
// ============================================================

// Table size: 2^window_bits * sizeof(fe_ge)
.global GLOBAL_window_bits
GLOBAL_window_bits:
    .quad 16              // 16-bit windows

.global GLOBAL_table_count
GLOBAL_table_count:
    .quad 256             // 256 tables for 256-bit scalar

// Batch size for inversions
.global GLOBAL_batch_size
GLOBAL_batch_size:
    .quad 512             // Batch 512 inversions at once

// ============================================================
// Not-a-Number / Infinity Sentinel
// ============================================================

// 2^256 - 1 sentinel for INVALID points
.align 8
GLOBAL_invalid_sentinel:
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF
    .quad 0xFFFFFFFFFFFFFFFF

// Point at infinity flag (all zeros with marker)
.align 8
GLOBAL_infinity_marker:
    .quad 0x0000000000000000
    .quad 0x0000000000000000
    .quad 0x0000000000000000
    .quad 0x8000000000000000  // High bit set = infinity
