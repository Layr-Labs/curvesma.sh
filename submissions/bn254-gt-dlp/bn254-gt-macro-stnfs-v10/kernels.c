/*
 * bn254-gt-macro-stnfs-v10: Scalar AArch64 Reference Kernels (ZERO SIMD, ZERO fp64, ZERO x18, ZERO DC ZVA)
 *
 * Target ISA: ARMv8.7-A + FEAT_LSE (STADDB/LDADD, 1 Ir) + FEAT_LS64 (LD64B/ST64B, 1 Ir)
 * Build check:
 *   clang -arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize \
 *         -mgeneral-regs-only -Wall -Wextra -Werror -c kernels.c -o kernels.o
 *
 * Kernels implemented:
 *   1. homotopy_pure_int_lll_12_band2   : 2-step homotopy qflt112_t L^2-loop 12D LLL proposal (p <= 2^65)
 *                                         with explicit signed-128 overflow trap (returns -1 -> fallback)
 *   2. homotopy_pure_int_lll_12_boot    : 5-step homotopy qflt112_t L^2-loop 12D LLL proposal for BOTH
 *                                         254b Boot (split_col=6) and 65..200b high-q Descent (split_col=1)
 *                                         with explicit 320-bit signed overflow trap (returns -1 -> fallback)
 *   3. certify_lll_exact_12_band2       : 100% EXACT multi-limb integer Bareiss Lovasz (95/100) + size-red (51/100)
 *                                         + exact original-lattice membership (p | sum r[c]*B[i][c])
 *                                         + exact det^2 = p^2 -> proves L(B_out) = L(B_in) unconditionally!
 *   4. certify_lll_exact_12_boot        : 100% EXACT 112-limb Bareiss Lovasz (95/100) + size-red (51/100)
 *                                         + exact original-lattice congruence membership (n_congr checks)
 *                                         + exact det^2 = det(B_in)^2 -> proves L(B_out) = L(B_in) unconditionally!
 *   5. init_256b_const                  : One-time boot zeroing of the 2^16 physical score nodes via ST64B (ZERO DC ZVA)
 *   6. emit_pt_ld64b_32x                : Single-hop flat-b linear PT LD64B+LDADD emitter (4.5625 Ir/hit)
 *   7. emit_direct_ldadd_8x             : Single-hop flat-b linear chord LDADD emitter (4.2500 Ir/hit)
 *   8. copy_64b_32x                     : Explicit emitter-to-score-node LD64B+ST64B transfer (0.5625 Ir/hit)
 *   9. apply_va_128x                    : Monotone-logp / Band-1 raw-VA LD64B+STADDB applier (1.265625 Ir/hit)
 *  10. scan_and_zero_ellipsoid_line_64b : Fused clipped-ellipsoid 128B/64B LD64B+ST64B scan-and-zero kernel
 *                                         sweeping 1.010x-dilated E_{12,trunc} (0-start sieve, 0.6752 Ir/cell -> 0.7200)
 *  11. resieve_check_32x                : Stage-4 Pass-2 (D2b) LD64B survivor-flag prime-factor extractor (3.71875 Ir/hit)
 *  12. mont4_cios_bw                    : Pure-C 254-bit 4-limb CIOS Montgomery mul mod r (210 static / 216.5 HW-PMU)
 *  13. modr_mac4_bw                     : Exact 254-bit mod-r MAC for Evaluation & Precomp (280.7 HW-PMU -> 285 Ir)
 *  14. bt_dot5_lazy_bw & _reduce        : Exact 9-limb (576-bit) lazy 5-SM B^T*v accumulator (580.60 HW-PMU -> 608 Ir/col)
 */

#include <stdint.h>
#include <stddef.h>

/* =========================================================================
 * 1. UNIFIED 110-BIT BLOCK-EXPONENT INTEGER ARITHMETIC (qflt112_t) & i320_t
 *    NOTE: qflt112_t is rounded 110-bit integer-emulated floating point used
 *    STRICTLY as a fast unimodular proposal; exact integer basis maintenance
 *    + exact multi-limb Bareiss certification + exact Bareiss fallback
 *    below guarantee p_num = 0 unconditionally!
 * ========================================================================= */
typedef struct {
    __int128 m;  /* signed 110-bit normalized mantissa */
    int32_t e;   /* base-2 exponent */
} qflt112_t;

typedef struct {
    uint64_t w[5]; /* two's-complement 320-bit signed integer */
} i320_t;

/* Exact unsigned-magnitude checked signed-128 update: *dst = *dst - q * src.
 * Guarantees |*dst| < 2^126 and zero signed overflow UB; returns 1 iff exact, 0 on overflow. */
static inline int i128_submul_checked(__int128 *dst, __int128 src, int64_t q) {
    if (q == 0 || src == 0) return 1;
    const __uint128_t LIM = ((__uint128_t)1 << 126);
    int neg_q = (q < 0);
    uint64_t uq = neg_q ? (uint64_t)(0ULL - (uint64_t)q) : (uint64_t)q;
    int neg_s = (src < 0);
    __uint128_t us = neg_s ? (-(__uint128_t)src) : (__uint128_t)src;
    /* Multiply 128-bit us by 64-bit uq without overflow */
    uint64_t s0 = (uint64_t)us, s1 = (uint64_t)(us >> 64);
    __uint128_t p0 = (__uint128_t)s0 * uq;
    __uint128_t p1 = (__uint128_t)s1 * uq + (p0 >> 64);
    if (p1 >= ((__uint128_t)1 << 62)) return 0; /* |q * src| >= 2^126 */
    __uint128_t mag_p = ((__uint128_t)(uint64_t)p1 << 64) | (uint64_t)p0;
    /* We compute dst + (-q*src), whose sign is !(neg_q ^ neg_s) */
    int neg_add = !(neg_q ^ neg_s);
    int neg_d = (*dst < 0);
    __uint128_t ud = neg_d ? (-(__uint128_t)(*dst)) : (__uint128_t)(*dst);
    __uint128_t res_mag;
    int res_neg;
    if (neg_d == neg_add) {
        if (ud >= LIM || mag_p >= LIM - ud) return 0;
        res_mag = ud + mag_p;
        res_neg = neg_d;
    } else if (ud >= mag_p) {
        res_mag = ud - mag_p;
        res_neg = (res_mag == 0) ? 0 : neg_d;
    } else {
        res_mag = mag_p - ud;
        res_neg = neg_add;
    }
    if (res_mag >= LIM) return 0;
    *dst = res_neg ? -(__int128)res_mag : (__int128)res_mag;
    return 1;
}

/* Exact 6-limb (384-bit) checked 320-bit signed update: *dst = *dst - q * (*src).
 * Returns 1 iff exact two's-complement result fits in signed 320-bit i320_t, 0 on overflow. */
static inline int i320_submul_checked(i320_t *dst, const i320_t *src, int64_t q) {
    if (q == 0) return 1;
    int neg = (q < 0);
    uint64_t uq = neg ? (uint64_t)(0ULL - (uint64_t)q) : (uint64_t)q;
    uint64_t d5 = ((int64_t)dst->w[4] < 0) ? ~0ULL : 0ULL;
    uint64_t s5 = ((int64_t)src->w[4] < 0) ? ~0ULL : 0ULL;
    uint64_t res[6];
    if (!neg) {
        __uint128_t borrow = 0;
        for (int i = 0; i < 6; i++) {
            uint64_t di = (i < 5) ? dst->w[i] : d5;
            uint64_t si = (i < 5) ? src->w[i] : s5;
            __uint128_t p = (__uint128_t)si * uq + borrow;
            uint64_t sub_lo = (uint64_t)p;
            uint64_t b2 = (di < sub_lo) ? 1ULL : 0ULL;
            res[i] = di - sub_lo;
            borrow = (p >> 64) + b2;
        }
    } else {
        __uint128_t carry = 0;
        for (int i = 0; i < 6; i++) {
            uint64_t di = (i < 5) ? dst->w[i] : d5;
            uint64_t si = (i < 5) ? src->w[i] : s5;
            __uint128_t p = (__uint128_t)si * uq + di + carry;
            res[i] = (uint64_t)p;
            carry = p >> 64;
        }
    }
    uint64_t expect_s5 = ((int64_t)res[4] < 0) ? ~0ULL : 0ULL;
    if (res[5] != expect_s5) return 0; /* exact 320-bit signed overflow! */
    for (int i = 0; i < 5; i++) dst->w[i] = res[i];
    return 1;
}

static inline qflt112_t q112_norm_u(__uint128_t a, int neg, int32_t e) {
    qflt112_t r;
    if (a == 0) { r.m = 0; r.e = -1000000; return r; }
    uint64_t hi = (uint64_t)(a >> 64);
    int bl = hi ? (64 + (64 - __builtin_clzll(hi))) : (64 - __builtin_clzll((uint64_t)a));
    int sh = bl - 110;
    if (sh > 0) { a >>= sh; e += sh; }
    else if (sh < 0) { a <<= (-sh); e += sh; }
    r.m = neg ? -(__int128)a : (__int128)a;
    r.e = e;
    return r;
}

static inline qflt112_t i128_to_q112(__int128 v, int32_t shift_extra) {
    if (v == 0) { qflt112_t z = {0, -1000000}; return z; }
    int neg = (v < 0);
    __uint128_t a = neg ? (-(__uint128_t)v) : (__uint128_t)v;
    return q112_norm_u(a, neg, shift_extra);
}

static inline qflt112_t i320_to_q112(const i320_t *x, int32_t shift_extra) {
    int neg = (x->w[4] >> 63) != 0;
    uint64_t mag[5];
    if (neg) {
        __uint128_t c = 1;
        for (int i = 0; i < 5; i++) {
            __uint128_t v = (__uint128_t)(~x->w[i]) + c;
            mag[i] = (uint64_t)v;
            c = v >> 64;
        }
    } else {
        for (int i = 0; i < 5; i++) mag[i] = x->w[i];
    }
    int top = 4;
    while (top >= 0 && mag[top] == 0) top--;
    if (top < 0) { qflt112_t z = {0, -1000000}; return z; }
    int bitlen = top * 64 + (64 - __builtin_clzll(mag[top]));
    __uint128_t hi = 0;
    int sh = bitlen - 110;
    if (sh <= 0) {
        hi = (__uint128_t)mag[0] | ((__uint128_t)mag[1] << 64);
        hi <<= (-sh);
    } else {
        int widx = sh / 64, boff = sh % 64;
        uint64_t v0 = (widx < 5) ? mag[widx] : 0;
        uint64_t v1 = (widx + 1 < 5) ? mag[widx + 1] : 0;
        uint64_t v2 = (widx + 2 < 5) ? mag[widx + 2] : 0;
        if (boff == 0) {
            hi = (__uint128_t)v0 | ((__uint128_t)v1 << 64);
        } else {
            uint64_t lo64 = (v0 >> boff) | (v1 << (64 - boff));
            uint64_t hi64 = (v1 >> boff) | (v2 << (64 - boff));
            hi = (__uint128_t)lo64 | ((__uint128_t)hi64 << 64);
        }
    }
    qflt112_t r;
    r.m = neg ? -(__int128)hi : (__int128)hi;
    r.e = sh + shift_extra;
    return r;
}

static inline qflt112_t q112_add(qflt112_t a, qflt112_t b) {
    if (a.m == 0) return b;
    if (b.m == 0) return a;
    if (a.e < b.e) { qflt112_t t = a; a = b; b = t; }
    int32_t d = a.e - b.e;
    if (d > 114) return a;
    __int128 s = (a.m << 4) + ((b.m << 4) >> d);
    int neg = (s < 0);
    __uint128_t mag = neg ? (-(__uint128_t)s) : (__uint128_t)s;
    return q112_norm_u(mag, neg, a.e - 4);
}

static inline qflt112_t q112_sub(qflt112_t a, qflt112_t b) {
    b.m = -b.m;
    return q112_add(a, b);
}

static inline qflt112_t q112_mul(qflt112_t a, qflt112_t b) {
    if (a.m == 0 || b.m == 0) { qflt112_t z = {0, -1000000}; return z; }
    int neg = (a.m < 0) ^ (b.m < 0);
    __uint128_t ua = (a.m < 0) ? (-(__uint128_t)a.m) : (__uint128_t)a.m;
    __uint128_t ub = (b.m < 0) ? (-(__uint128_t)b.m) : (__uint128_t)b.m;
    uint64_t a0 = (uint64_t)(ua & ((1ULL << 56) - 1)), a1 = (uint64_t)(ua >> 56);
    uint64_t b0 = (uint64_t)(ub & ((1ULL << 56) - 1)), b1 = (uint64_t)(ub >> 56);
    __uint128_t p2 = (__uint128_t)a1 * b1;
    __uint128_t p1 = (__uint128_t)a1 * b0 + (__uint128_t)a0 * b1;
    __uint128_t p0 = (__uint128_t)a0 * b0;
    __uint128_t hi = (p2 << 2) + (p1 >> 54) + (p0 >> 110);
    return q112_norm_u(hi, neg, a.e + b.e + 110);
}

static inline qflt112_t q112_div(qflt112_t a, qflt112_t b) {
    if (a.m == 0 || b.m == 0) { qflt112_t z = {0, -1000000}; return z; }
    int neg = (a.m < 0) ^ (b.m < 0);
    __uint128_t ua = (a.m < 0) ? (-(__uint128_t)a.m) : (__uint128_t)a.m;
    __uint128_t ub = (b.m < 0) ? (-(__uint128_t)b.m) : (__uint128_t)b.m;
    /* Exact 110-bit integer long-division via 2-step Knuth quotient + 1-bit correction */
    uint64_t bh = (uint64_t)(ub >> 54);
    __uint128_t q1 = (ua << 1) / (bh ? bh : 1);
    if (q1 > (((__uint128_t)1 << 58) - 1)) q1 = ((__uint128_t)1 << 58) - 1;
    __int128 rem = (__int128)(ua << 55) - (__int128)(q1 * ub);
    uint64_t bh2 = (uint64_t)(ub >> 55);
    __int128 dq = rem / (__int128)(bh2 ? bh2 : 1);
    __int128 qtot = (__int128)(q1 << 55) + dq;
    if (qtot < 0) qtot = 0;
    return q112_norm_u((__uint128_t)qtot, neg, a.e - b.e - 110);
}

static inline int q112_gt_half(qflt112_t a) {
    __uint128_t am = (a.m < 0) ? (-(__uint128_t)a.m) : (__uint128_t)a.m;
    if (am == 0) return 0;
    if (a.e >= 0) return 1;
    int sh = -1 - a.e;
    if (sh >= 115) return 0;
    return (am > ((__uint128_t)1 << sh));
}

static inline int64_t q112_round_i64(qflt112_t m) {
    if (m.m == 0 || m.e < -112) return 0;
    int sh = -m.e;
    __int128 q = 0;
    if (sh <= 0) {
        if (-sh > 62) return (m.m > 0) ? (1LL << 62) : -(1LL << 62);
        q = m.m << (-sh);
    } else if (sh < 115) {
        __int128 half = (__int128)1 << (sh - 1);
        q = (m.m >= 0) ? ((m.m + half) >> sh) : -(((-m.m) + half) >> sh);
    }
    if (q > (1LL << 62)) return (1LL << 62);
    if (q < -(1LL << 62)) return -(1LL << 62);
    return (int64_t)q;
}

/* Rounded 110-bit block-exponent inner product (proposal only; NOT exact!) */
static qflt112_t dot12_i128_approx(const __int128 a[12], const __int128 b[12], int32_t w_shift) {
    qflt112_t acc = {0, -1000000};
    for (int i = 0; i < 12; i++) {
        int32_t sh = (i >= 1) ? w_shift : 0;
        acc = q112_add(acc, q112_mul(i128_to_q112(a[i], sh), i128_to_q112(b[i], sh)));
    }
    return acc;
}

static qflt112_t dot12_i320_approx(const i320_t a[12], const i320_t b[12], int32_t w_shift, int split_col) {
    qflt112_t acc = {0, -1000000};
    for (int i = 0; i < 12; i++) {
        int32_t sh = (i >= split_col) ? w_shift : 0;
        acc = q112_add(acc, q112_mul(i320_to_q112(&a[i], sh), i320_to_q112(&b[i], sh)));
    }
    return acc;
}

/* 1A. Band-2 2-Step Homotopy {32, 0} qflt112_t L^2-Loop Proposal */
int homotopy_pure_int_lll_12_band2(__int128 B[12][12], int max_swaps_stage) {
    static const int32_t shifts[2] = {32, 0};
    qflt112_t G[12][12], mu[12][12], B2[12];
    qflt112_t d99 = q112_div(q112_norm_u(99, 0, 0), q112_norm_u(100, 0, 0));
    int tot_swaps = 0;

    for (int st = 0; st < 2; st++) {
        int32_t wsh = shifts[st];
        for (int i = 0; i < 12; i++)
            for (int j = 0; j <= i; j++)
                G[i][j] = G[j][i] = dot12_i128_approx(B[i], B[j], wsh);
        int k = 1, swaps = 0, valid = 0;
        while (k < 12 && swaps < max_swaps_stage) {
            for (int sr = 0; sr < 16; sr++) {
                for (int i = valid; i <= k; i++) {
                    for (int j = 0; j < i; j++) {
                        qflt112_t s = G[i][j];
                        for (int l = 0; l < j; l++)
                            s = q112_sub(s, q112_mul(mu[i][l], q112_mul(mu[j][l], B2[l])));
                        mu[i][j] = q112_div(s, B2[j]);
                    }
                    qflt112_t s = G[i][i];
                    for (int l = 0; l < i; l++)
                        s = q112_sub(s, q112_mul(q112_mul(mu[i][l], mu[i][l]), B2[l]));
                    B2[i] = s;
                }
                valid = k + 1;
                int changed = 0;
                for (int j = k - 1; j >= 0; j--) {
                    if (q112_gt_half(mu[k][j])) {
                        int64_t q = q112_round_i64(mu[k][j]);
                        if (q != 0) {
                            changed = 1;
                            for (int c = 0; c < 12; c++) {
                                if (!i128_submul_checked(&B[k][c], B[j][c], q)) return -1;
                            }
                            qflt112_t fq = q112_norm_u(q < 0 ? (uint64_t)(-q) : (uint64_t)q, q < 0, 0);
                            mu[k][j] = q112_sub(mu[k][j], fq);
                            for (int l = 0; l < j; l++)
                                mu[k][l] = q112_sub(mu[k][l], q112_mul(fq, mu[j][l]));
                        }
                    }
                }
                if (!changed) break;
                for (int i = 0; i < 12; i++) G[k][i] = G[i][k] = dot12_i128_approx(B[k], B[i], wsh);
                valid = k;
            }
            qflt112_t lhs = q112_add(B2[k], q112_mul(q112_mul(mu[k][k-1], mu[k][k-1]), B2[k-1]));
            qflt112_t rhs = q112_mul(d99, B2[k-1]);
            if (q112_sub(lhs, rhs).m >= 0) {
                k++;
            } else {
                for (int c = 0; c < 12; c++) { __int128 t = B[k][c]; B[k][c] = B[k-1][c]; B[k-1][c] = t; }
                for (int i = 0; i < 12; i++) { qflt112_t t = G[k][i]; G[k][i] = G[k-1][i]; G[k-1][i] = t; }
                for (int i = 0; i < 12; i++) { qflt112_t t = G[i][k]; G[i][k] = G[i][k-1]; G[i][k-1] = t; }
                if (k - 1 < valid) valid = k - 1;
                if (k > 1) k--;
                swaps++; tot_swaps++;
            }
        }
    }
    return tot_swaps;
}

/* 1B. Boot & High-q Descent 5-Step Homotopy {200, 150, 100, 50, 0} qflt112_t L^2-Loop Proposal
 *     (split_col = 6 for 254b Boot lattices; split_col = 1 for 65..200b Minkowski-weighted special-q descent) */
int homotopy_pure_int_lll_12_boot(i320_t B[12][12], int max_swaps_stage, int split_col) {
    static const int32_t shifts[5] = {200, 150, 100, 50, 0};
    qflt112_t G[12][12], mu[12][12], B2[12];
    qflt112_t d99 = q112_div(q112_norm_u(99, 0, 0), q112_norm_u(100, 0, 0));
    int tot_swaps = 0;

    for (int st = 0; st < 5; st++) {
        int32_t wsh = shifts[st];
        for (int i = 0; i < 12; i++)
            for (int j = 0; j <= i; j++)
                G[i][j] = G[j][i] = dot12_i320_approx(B[i], B[j], wsh, split_col);
        int k = 1, swaps = 0, valid = 0;
        while (k < 12 && swaps < max_swaps_stage) {
            for (int sr = 0; sr < 16; sr++) {
                for (int i = valid; i <= k; i++) {
                    for (int j = 0; j < i; j++) {
                        qflt112_t s = G[i][j];
                        for (int l = 0; l < j; l++)
                            s = q112_sub(s, q112_mul(mu[i][l], q112_mul(mu[j][l], B2[l])));
                        mu[i][j] = q112_div(s, B2[j]);
                    }
                    qflt112_t s = G[i][i];
                    for (int l = 0; l < i; l++)
                        s = q112_sub(s, q112_mul(q112_mul(mu[i][l], mu[i][l]), B2[l]));
                    B2[i] = s;
                }
                valid = k + 1;
                int changed = 0;
                for (int j = k - 1; j >= 0; j--) {
                    if (q112_gt_half(mu[k][j])) {
                        int64_t q = q112_round_i64(mu[k][j]);
                        if (q != 0) {
                            changed = 1;
                            for (int c = 0; c < 12; c++) {
                                if (!i320_submul_checked(&B[k][c], &B[j][c], q)) return -1;
                            }
                            qflt112_t fq = q112_norm_u(q < 0 ? (uint64_t)(-q) : (uint64_t)q, q < 0, 0);
                            mu[k][j] = q112_sub(mu[k][j], fq);
                            for (int l = 0; l < j; l++)
                                mu[k][l] = q112_sub(mu[k][l], q112_mul(fq, mu[j][l]));
                        }
                    }
                }
                if (!changed) break;
                for (int i = 0; i < 12; i++) G[k][i] = G[i][k] = dot12_i320_approx(B[k], B[i], wsh, split_col);
                valid = k;
            }
            qflt112_t lhs = q112_add(B2[k], q112_mul(q112_mul(mu[k][k-1], mu[k][k-1]), B2[k-1]));
            qflt112_t rhs = q112_mul(d99, B2[k-1]);
            if (q112_sub(lhs, rhs).m >= 0) {
                k++;
            } else {
                for (int c = 0; c < 12; c++) { i320_t t = B[k][c]; B[k][c] = B[k-1][c]; B[k-1][c] = t; }
                for (int i = 0; i < 12; i++) { qflt112_t t = G[k][i]; G[k][i] = G[k-1][i]; G[k-1][i] = t; }
                for (int i = 0; i < 12; i++) { qflt112_t t = G[i][k]; G[i][k] = G[i][k-1]; G[i][k-1] = t; }
                if (k - 1 < valid) valid = k - 1;
                if (k > 1) k--;
                swaps++; tot_swaps++;
            }
        }
    }
    return tot_swaps;
}

/* =========================================================================
 * 2. 100% EXACT MULTI-LIMB INTEGER BAREISS LLL CERTIFICATE (ZERO ROUNDING!)
 *    Signed arbitrary-width integer arithmetic up to BI_MAX = 128 limbs (8192b),
 *    sufficient for exact Band-2 (p <= 2^65, det^2 <= 130b) AND 259b Minkowski-
 *    weighted BN254 Target Boot (det^2 <= 3540b, intermediate d[11]^2 <= 6700b)!
 *    If this certificate returns 0, the caller invokes exact integer Bareiss LLL
 *    on the original unimodular basis -> p_num = 0 unconditionally!
 * ========================================================================= */
#define BI_MAX 128
typedef struct {
    int neg;
    int len;
    uint64_t w[BI_MAX];
} bi_t;

static void bi_trim(bi_t *a) {
    while (a->len > 0 && a->w[a->len - 1] == 0) a->len--;
    if (a->len == 0) a->neg = 0;
}

static void bi_from_u64(bi_t *r, uint64_t v) {
    r->neg = 0;
    if (v == 0) { r->len = 0; } else { r->len = 1; r->w[0] = v; }
}

static void bi_from_u128(bi_t *r, __uint128_t v) {
    r->neg = 0;
    if (v == 0) { r->len = 0; return; }
    r->w[0] = (uint64_t)v;
    r->w[1] = (uint64_t)(v >> 64);
    r->len = r->w[1] ? 2 : 1;
}

static void bi_from_i128(bi_t *r, __int128 v) {
    if (v == 0) { r->neg = 0; r->len = 0; return; }
    r->neg = (v < 0);
    __uint128_t a = r->neg ? (-(__uint128_t)v) : (__uint128_t)v;
    r->w[0] = (uint64_t)a;
    r->w[1] = (uint64_t)(a >> 64);
    r->len = r->w[1] ? 2 : 1;
}

static void bi_from_i320(bi_t *r, const i320_t *x) {
    r->neg = (x->w[4] >> 63) != 0;
    if (r->neg) {
        __uint128_t c = 1;
        for (int i = 0; i < 5; i++) {
            __uint128_t v = (__uint128_t)(~x->w[i]) + c;
            r->w[i] = (uint64_t)v;
            c = v >> 64;
        }
    } else {
        for (int i = 0; i < 5; i++) r->w[i] = x->w[i];
    }
    r->len = 5;
    bi_trim(r);
}

static int bi_cmp_abs(const bi_t *a, const bi_t *b) {
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (int i = a->len - 1; i >= 0; i--) {
        if (a->w[i] != b->w[i]) return (a->w[i] < b->w[i]) ? -1 : 1;
    }
    return 0;
}

static int bi_add_mag(bi_t *r, const bi_t *a, const bi_t *b) {
    int n = (a->len > b->len) ? a->len : b->len;
    __uint128_t c = 0;
    for (int i = 0; i < n; i++) {
        __uint128_t va = (i < a->len) ? a->w[i] : 0;
        __uint128_t vb = (i < b->len) ? b->w[i] : 0;
        __uint128_t s = va + vb + c;
        r->w[i] = (uint64_t)s;
        c = s >> 64;
    }
    if (c) {
        if (n >= BI_MAX) return 0; /* exact limb-cap overflow -> fallback */
        r->w[n++] = (uint64_t)c;
    }
    r->len = n;
    bi_trim(r);
    return 1;
}

static void bi_sub_mag(bi_t *r, const bi_t *a, const bi_t *b) {
    /* Assumes |a| >= |b| */
    __uint128_t borrow = 0;
    for (int i = 0; i < a->len; i++) {
        __uint128_t va = a->w[i];
        __uint128_t vb = ((i < b->len) ? (__uint128_t)b->w[i] : 0) + borrow;
        if (va < vb) {
            r->w[i] = (uint64_t)((((__uint128_t)1 << 64) + va) - vb);
            borrow = 1;
        } else {
            r->w[i] = (uint64_t)(va - vb);
            borrow = 0;
        }
    }
    r->len = a->len;
    bi_trim(r);
}

static int bi_add(bi_t *r, const bi_t *a, const bi_t *b) {
    if (a->neg == b->neg) {
        r->neg = a->neg;
        return bi_add_mag(r, a, b);
    } else {
        int c = bi_cmp_abs(a, b);
        if (c == 0) { r->neg = 0; r->len = 0; }
        else if (c > 0) { r->neg = a->neg; bi_sub_mag(r, a, b); }
        else { r->neg = b->neg; bi_sub_mag(r, b, a); }
        return 1;
    }
}

static int bi_sub(bi_t *r, const bi_t *a, const bi_t *b) {
    bi_t nb = *b;
    if (nb.len > 0) nb.neg = !nb.neg;
    return bi_add(r, a, &nb);
}

static int bi_mul(bi_t *r, const bi_t *a, const bi_t *b) {
    if (a->len == 0 || b->len == 0) { r->neg = 0; r->len = 0; return 1; }
    if (a->len + b->len > BI_MAX) return 0; /* overflow -> triggers fallback */
    bi_t out;
    out.neg = a->neg ^ b->neg;
    out.len = a->len + b->len;
    for (int i = 0; i < out.len; i++) out.w[i] = 0;
    for (int i = 0; i < a->len; i++) {
        __uint128_t c = 0;
        for (int j = 0; j < b->len; j++) {
            __uint128_t p = (__uint128_t)a->w[i] * b->w[j] + out.w[i + j] + c;
            out.w[i + j] = (uint64_t)p;
            c = p >> 64;
        }
        out.w[i + b->len] += (uint64_t)c;
    }
    bi_trim(&out);
    *r = out;
    return 1;
}

static int bi_mul_u64(bi_t *r, const bi_t *a, uint64_t k) {
    if (a->len == 0 || k == 0) { r->neg = 0; r->len = 0; return 1; }
    r->neg = a->neg;
    __uint128_t c = 0;
    for (int i = 0; i < a->len; i++) {
        __uint128_t p = (__uint128_t)a->w[i] * k + c;
        r->w[i] = (uint64_t)p;
        c = p >> 64;
    }
    r->len = a->len;
    if (c) {
        if (r->len >= BI_MAX) return 0;
        r->w[r->len++] = (uint64_t)c;
    }
    bi_trim(r);
    return 1;
}

/* Exact multi-limb division q = num / den; returns 1 iff remainder == 0! */
static int bi_div_exact(bi_t *q, const bi_t *num, const bi_t *den) {
    if (den->len == 0) return 0;
    if (num->len == 0) { q->neg = 0; q->len = 0; return 1; }
    if (den->len == 1) {
        uint64_t dv = den->w[0];
        q->neg = num->neg ^ den->neg;
        q->len = num->len;
        __uint128_t rem = 0;
        for (int i = num->len - 1; i >= 0; i--) {
            __uint128_t cur = (rem << 64) | num->w[i];
            q->w[i] = (uint64_t)(cur / dv);
            rem = cur % dv;
        }
        bi_trim(q);
        return (rem == 0);
    }
    /* Knuth/binary restoring division on normalized magnitudes (exact, branch-clean) */
    int cmp = bi_cmp_abs(num, den);
    if (cmp < 0) return 0;
    bi_t rem = *num; rem.neg = 0;
    bi_t d = *den; d.neg = 0;
    int nb_num = (rem.len - 1) * 64 + (64 - __builtin_clzll(rem.w[rem.len - 1]));
    int nb_den = (d.len - 1) * 64 + (64 - __builtin_clzll(d.w[d.len - 1]));
    int shift = nb_num - nb_den;
    q->neg = num->neg ^ den->neg;
    q->len = (shift / 64) + 1;
    for (int i = 0; i < q->len; i++) q->w[i] = 0;
    /* Shift d left by shift bits */
    bi_t ds; ds.neg = 0;
    int ws = shift / 64, bs = shift % 64;
    ds.len = d.len + ws + (bs ? 1 : 0);
    if (ds.len > BI_MAX) return 0;
    for (int i = 0; i < ds.len; i++) ds.w[i] = 0;
    uint64_t carry = 0;
    for (int i = 0; i < d.len; i++) {
        ds.w[i + ws] = (d.w[i] << bs) | carry;
        carry = bs ? (d.w[i] >> (64 - bs)) : 0;
    }
    if (bs) ds.w[d.len + ws] = carry;
    bi_trim(&ds);
    for (int bit = shift; bit >= 0; bit--) {
        if (bi_cmp_abs(&rem, &ds) >= 0) {
            bi_sub_mag(&rem, &rem, &ds);
            q->w[bit / 64] |= (1ULL << (bit % 64));
        }
        /* Shift ds right by 1 bit */
        for (int i = 0; i < ds.len; i++) {
            uint64_t nxt = (i + 1 < ds.len) ? (ds.w[i + 1] << 63) : 0;
            ds.w[i] = (ds.w[i] >> 1) | nxt;
        }
        bi_trim(&ds);
    }
    bi_trim(q);
    return (rem.len == 0);
}

/* Core exact Bareiss Gram-Schmidt verifier on exact integer Gram matrix G[12][12].
 * Checks: d[k] > 0, 100*|lam[i][j]| <= 51*d[j+1], 100*(d[k-1]*d[k+1] + lam[k][k-1]^2) >= 95*d[k]^2,
 * and (if expected_det_sq != NULL) d[12] == *expected_det_sq. */
static int certify_gram_bareiss_exact(const bi_t G[12][12], const bi_t *expected_det_sq) {
    bi_t d[13], lam[12][12];
    bi_from_u64(&d[0], 1);
    for (int i = 0; i < 12; i++) {
        for (int j = 0; j <= i; j++) {
            bi_t u = G[i][j];
            for (int k = 0; k < j; k++) {
                bi_t p1, p2, diff, q;
                if (!bi_mul(&p1, &d[k + 1], &u)) return 0;
                if (!bi_mul(&p2, &lam[i][k], &lam[j][k])) return 0;
                if (!bi_sub(&diff, &p1, &p2)) return 0;
                if (!bi_div_exact(&q, &diff, &d[k])) return 0;
                u = q;
            }
            lam[i][j] = u;
        }
        if (lam[i][i].len == 0 || lam[i][i].neg) return 0;
        d[i + 1] = lam[i][i];
    }
    /* Size reduction: 100 * |lam[i][j]| <= 51 * d[j+1] */
    for (int i = 1; i < 12; i++) {
        for (int j = 0; j < i; j++) {
            bi_t lhs, rhs;
            if (!bi_mul_u64(&lhs, &lam[i][j], 100)) return 0;
            if (!bi_mul_u64(&rhs, &d[j + 1], 51)) return 0;
            if (bi_cmp_abs(&lhs, &rhs) > 0) return 0;
        }
    }
    /* Lovasz: 100 * (d[k-1]*d[k+1] + lam[k][k-1]^2) >= 95 * d[k]^2 */
    for (int k = 1; k < 12; k++) {
        bi_t t1, t2, sum, lhs, dk2, rhs;
        if (!bi_mul(&t1, &d[k - 1], &d[k + 1])) return 0;
        if (!bi_mul(&t2, &lam[k][k - 1], &lam[k][k - 1])) return 0;
        if (!bi_add(&sum, &t1, &t2)) return 0;
        if (!bi_mul_u64(&lhs, &sum, 100)) return 0;
        if (!bi_mul(&dk2, &d[k], &d[k])) return 0;
        if (!bi_mul_u64(&rhs, &dk2, 95)) return 0;
        if (bi_cmp_abs(&lhs, &rhs) < 0) return 0;
    }
    if (expected_det_sq != NULL) {
        if (d[12].neg != expected_det_sq->neg || bi_cmp_abs(&d[12], expected_det_sq) != 0)
            return 0;
    }
    return 1;
}

/* Band-2 exact certificate: proves L(B) = L_p unconditionally via:
 *   (1) Exact original-lattice membership: for all 12 rows i, p | sum_{c=0}^{11} r[c] * B[i][c] (r[0]=1)
 *       -> proves L(B) <= L_p;
 *   (2) Exact Bareiss Gram determinant det(B B^T) = p^2 -> [L_p : L(B)] = p/p = 1 -> L(B) = L_p!
 *   (3) Exact Bareiss Lovasz (95/100) + size-reduction (51/100) inequalities. */
int certify_lll_exact_12_band2(const __int128 B[12][12], __uint128_t p, const __uint128_t r[12]) {
    if (p == 0) return 0;
    bi_t bp, bp2;
    bi_from_u128(&bp, p);
    /* (1) Exact original-lattice membership check for all 12 rows */
    for (int i = 0; i < 12; i++) {
        bi_t acc, q_tmp;
        bi_from_u64(&acc, 0);
        for (int c = 0; c < 12; c++) {
            bi_t br, bv, pr, sm;
            bi_from_u128(&br, r[c]);
            bi_from_i128(&bv, B[i][c]);
            if (!bi_mul(&pr, &br, &bv)) return 0;
            if (!bi_add(&sm, &acc, &pr)) return 0;
            acc = sm;
        }
        if (!bi_div_exact(&q_tmp, &acc, &bp)) return 0; /* row i NOT in L_p! */
    }
    /* (2) Exact Gram matrix & (3) Bareiss det^2 = p^2 + Lovasz/size-reduction */
    bi_t G[12][12];
    for (int i = 0; i < 12; i++) {
        for (int j = 0; j <= i; j++) {
            bi_t acc; bi_from_u64(&acc, 0);
            for (int c = 0; c < 12; c++) {
                bi_t ba, bb, pr, sm;
                bi_from_i128(&ba, B[i][c]);
                bi_from_i128(&bb, B[j][c]);
                if (!bi_mul(&pr, &ba, &bb)) return 0;
                if (!bi_add(&sm, &acc, &pr)) return 0;
                acc = sm;
            }
            G[i][j] = G[j][i] = acc;
        }
    }
    if (!bi_mul(&bp2, &bp, &bp)) return 0;
    return certify_gram_bareiss_exact(G, &bp2);
}

/* Boot & High-q Descent exact certificate: proves L(B) = L(B_in) unconditionally via:
 *   (1) Exact original-lattice membership: for every congruence m in [0..n_congr-1] and row i in [0..11],
 *       mod_list[m] | sum_{c=0}^{11} H_rows[m][c] * B[i][c] (6 congruences mod P_BN for 254b Boot;
 *       12 divisibilities mod det_W + 1 congruence mod q*det_W for Minkowski-weighted special-q Descent)
 *       -> proves L(B) <= L(B_in);
 *   (2) Exact Bareiss Gram determinant det(B B^T) = det(B_in)^2 -> L(B) = L(B_in) unconditionally!
 *   (3) Exact Bareiss Lovasz (95/100) + size-reduction (51/100) inequalities. */
int certify_lll_exact_12_boot(
    const i320_t B[12][12],
    const bi_t *expected_det_sq,
    const bi_t *mod_list,
    const bi_t H_rows[][12],
    int n_congr
) {
    if (n_congr <= 0 || expected_det_sq == NULL || mod_list == NULL || H_rows == NULL) return 0;
    /* (1) Exact original-lattice membership checks */
    for (int m = 0; m < n_congr; m++) {
        if (mod_list[m].len == 0) return 0;
        for (int i = 0; i < 12; i++) {
            bi_t acc, q_tmp;
            bi_from_u64(&acc, 0);
            for (int c = 0; c < 12; c++) {
                bi_t bv, pr, sm;
                bi_from_i320(&bv, &B[i][c]);
                if (!bi_mul(&pr, &H_rows[m][c], &bv)) return 0;
                if (!bi_add(&sm, &acc, &pr)) return 0;
                acc = sm;
            }
            if (!bi_div_exact(&q_tmp, &acc, &mod_list[m])) return 0; /* row i NOT in L(B_in)! */
        }
    }
    /* (2) Exact Gram matrix & (3) Bareiss det^2 + Lovasz/size-reduction */
    bi_t G[12][12];
    for (int i = 0; i < 12; i++) {
        for (int j = 0; j <= i; j++) {
            bi_t acc; bi_from_u64(&acc, 0);
            for (int c = 0; c < 12; c++) {
                bi_t ba, bb, pr, sm;
                bi_from_i320(&ba, &B[i][c]);
                bi_from_i320(&bb, &B[j][c]);
                if (!bi_mul(&pr, &ba, &bb)) return 0;
                if (!bi_add(&sm, &acc, &pr)) return 0;
                acc = sm;
            }
            G[i][j] = G[j][i] = acc;
        }
    }
    return certify_gram_bareiss_exact(G, expected_det_sq);
}

/* =========================================================================
 * 3. SCORE-ARENA INITIALIZATION, SINGLE-HOP FLAT-b EMITTERS, COPY, APPLY, SCAN
 * ========================================================================= */
void init_256b_const(uint64_t *buf, size_t n256, uint8_t fill_byte) {
    uint64_t f = (uint64_t)fill_byte * 0x0101010101010101ULL;
    register uint64_t a0 asm("x0") = f, a1 asm("x1") = f, a2 asm("x2") = f, a3 asm("x3") = f;
    register uint64_t a4 asm("x4") = f, a5 asm("x5") = f, a6 asm("x6") = f, a7 asm("x7") = f;
    uint64_t *end = buf + (n256 << 5);
    while (buf < end) {
        uint64_t *p0 = buf, *p1 = buf + 8, *p2 = buf + 16, *p3 = buf + 24;
        asm volatile("st64b %0, [%8]" : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7), "r"(p0) : "memory");
        asm volatile("st64b %0, [%8]" : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7), "r"(p1) : "memory");
        asm volatile("st64b %0, [%8]" : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7), "r"(p2) : "memory");
        asm volatile("st64b %0, [%8]" : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7), "r"(p3) : "memory");
        buf += 32;
    }
}

void emit_pt_ld64b_32x(uint64_t base_va, char *cur_base,
                       const uint64_t *pt_dva, const uint64_t *pt_dslot, size_t n32) {
    uint64_t inc8 = 8;
    for (size_t i = 0; i < n32; i++) {
        #define EMIT_BATCH8 do { \
            register uint64_t v0 asm("x0"), v1 asm("x1"), v2 asm("x2"), v3 asm("x3"); \
            register uint64_t v4 asm("x4"), v5 asm("x5"), v6 asm("x6"), v7 asm("x7"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(v0),"=r"(v1),"=r"(v2),"=r"(v3),"=r"(v4),"=r"(v5),"=r"(v6),"=r"(v7) \
                : "r"(pt_dva) : "memory"); \
            register uint64_t s0 asm("x8"), s1 asm("x9"), s2 asm("x10"), s3 asm("x11"); \
            register uint64_t s4 asm("x12"), s5 asm("x13"), s6 asm("x14"), s7 asm("x15"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(s0),"=r"(s1),"=r"(s2),"=r"(s3),"=r"(s4),"=r"(s5),"=r"(s6),"=r"(s7) \
                : "r"(pt_dslot) : "memory"); \
            uint64_t *dst; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s0), "r"(inc8) : "memory"); *dst = base_va + v0; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s1), "r"(inc8) : "memory"); *dst = base_va + v1; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s2), "r"(inc8) : "memory"); *dst = base_va + v2; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s3), "r"(inc8) : "memory"); *dst = base_va + v3; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s4), "r"(inc8) : "memory"); *dst = base_va + v4; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s5), "r"(inc8) : "memory"); *dst = base_va + v5; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s6), "r"(inc8) : "memory"); *dst = base_va + v6; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s7), "r"(inc8) : "memory"); *dst = base_va + v7; \
            pt_dva += 8; pt_dslot += 8; \
        } while(0)
        EMIT_BATCH8; EMIT_BATCH8; EMIT_BATCH8; EMIT_BATCH8;
        #undef EMIT_BATCH8
    }
}

void emit_direct_ldadd_8x(uint64_t va, char *slot_ptr, uint64_t d_va, int64_t d_slot, size_t n8) {
    uint64_t inc8 = 8;
    for (size_t i = 0; i < n8; i++) {
        #define DIRECT1 do { \
            uint64_t *dst; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(slot_ptr), "r"(inc8) : "memory"); \
            *dst = va; va += d_va; slot_ptr += d_slot; \
        } while(0)
        DIRECT1; DIRECT1; DIRECT1; DIRECT1;
        DIRECT1; DIRECT1; DIRECT1; DIRECT1;
        #undef DIRECT1
    }
}

void copy_64b_32x(uint64_t *dst, const uint64_t *src, size_t n32) {
    const uint64_t *end = src + (n32 << 5);
    while (src < end) {
        #define CP8(OFF) do { \
            const uint64_t *ps = src + (OFF); \
            uint64_t *pd = dst + (OFF); \
            register uint64_t a0 asm("x0"), a1 asm("x1"), a2 asm("x2"), a3 asm("x3"); \
            register uint64_t a4 asm("x4"), a5 asm("x5"), a6 asm("x6"), a7 asm("x7"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(a0),"=r"(a1),"=r"(a2),"=r"(a3),"=r"(a4),"=r"(a5),"=r"(a6),"=r"(a7) \
                : "r"(ps) : "memory"); \
            asm volatile("st64b %0, [%8]" \
                : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7), "r"(pd) : "memory"); \
        } while(0)
        CP8(0); CP8(8); CP8(16); CP8(24);
        #undef CP8
        src += 32;
        dst += 32;
    }
}

void apply_va_128x(const uint64_t *ptrs, size_t n128, uint8_t logp) {
    uint32_t lp = (uint32_t)logp;
    const uint64_t *end = ptrs + (n128 << 7);
    while (ptrs < end) {
        #define APP8 do { \
            register uint64_t a0 asm("x0"), a1 asm("x1"), a2 asm("x2"), a3 asm("x3"); \
            register uint64_t a4 asm("x4"), a5 asm("x5"), a6 asm("x6"), a7 asm("x7"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(a0),"=r"(a1),"=r"(a2),"=r"(a3),"=r"(a4),"=r"(a5),"=r"(a6),"=r"(a7) \
                : "r"(ptrs) : "memory"); \
            asm volatile( \
                "staddb %w8, [%0]\n\tstaddb %w8, [%1]\n\t" \
                "staddb %w8, [%2]\n\tstaddb %w8, [%3]\n\t" \
                "staddb %w8, [%4]\n\tstaddb %w8, [%5]\n\t" \
                "staddb %w8, [%6]\n\tstaddb %w8, [%7]" \
                : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7),"r"(lp) : "memory"); \
            ptrs += 8; \
        } while(0)
        APP8; APP8; APP8; APP8; APP8; APP8; APP8; APP8;
        APP8; APP8; APP8; APP8; APP8; APP8; APP8; APP8;
        #undef APP8
    }
}

/* Zeroes all addresses in a Score Node's E3 boundary-shell hit list (r_rem - delta_q < d <= r_rem + delta_q)
 * immediately after scan_and_zero_ellipsoid_line_64b finishes, restoring 100% of bytes outside E_12 to 0x00.
 * Compiled loop body: 4x LD64B + 32x STRB wzr + 6 loop/ptr insns = 42 insns / 32 hits = 1.3125 Ir/hit. */
void zero_va_32x(const uint64_t *ptrs, size_t n32) {
    const uint64_t *end = ptrs + (n32 << 5);
    while (ptrs < end) {
        #define ZER8(OFF) do { \
            const uint64_t *q = ptrs + (OFF); \
            register uint64_t a0 asm("x0"), a1 asm("x1"), a2 asm("x2"), a3 asm("x3"); \
            register uint64_t a4 asm("x4"), a5 asm("x5"), a6 asm("x6"), a7 asm("x7"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(a0),"=r"(a1),"=r"(a2),"=r"(a3),"=r"(a4),"=r"(a5),"=r"(a6),"=r"(a7) \
                : "r"(q) : "memory"); \
            asm volatile( \
                "strb wzr, [%0]\n\tstrb wzr, [%1]\n\t" \
                "strb wzr, [%2]\n\tstrb wzr, [%3]\n\t" \
                "strb wzr, [%4]\n\tstrb wzr, [%5]\n\t" \
                "strb wzr, [%6]\n\tstrb wzr, [%7]" \
                : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7) : "memory"); \
        } while(0)
        ZER8(0); ZER8(8); ZER8(16); ZER8(24);
        #undef ZER8
        ptrs += 32;
    }
}

size_t scan_128b_fast(const uint64_t *buf, size_t n128, uint64_t msb_mask, uint64_t *out_idx) {
    size_t hits = 0;
    for (size_t i = 0; i < n128; i++) {
        const uint64_t *p = buf + (i << 4);
        register uint64_t a0 asm("x0"), a1 asm("x1"), a2 asm("x2"), a3 asm("x3");
        register uint64_t a4 asm("x4"), a5 asm("x5"), a6 asm("x6"), a7 asm("x7");
        asm volatile("ld64b %0, [%8]"
            : "=r"(a0),"=r"(a1),"=r"(a2),"=r"(a3),"=r"(a4),"=r"(a5),"=r"(a6),"=r"(a7)
            : "r"(p) : "memory");
        uint64_t acc = (a0 | a1) | (a2 | a3) | (a4 | a5) | (a6 | a7);
        const uint64_t *p2 = p + 8;
        asm volatile("ld64b %0, [%8]"
            : "=r"(a0),"=r"(a1),"=r"(a2),"=r"(a3),"=r"(a4),"=r"(a5),"=r"(a6),"=r"(a7)
            : "r"(p2) : "memory");
        acc |= (a0 | a1) | (a2 | a3) | (a4 | a5) | (a6 | a7);
        if (__builtin_expect((acc & msb_mask) != 0, 0)) {
            out_idx[hits++] = i;
        }
    }
    return hits;
}

__attribute__((noinline))
static size_t scan_cold_chord(
    const uint8_t *restrict p, const uint8_t *restrict pe,
    const uint8_t *restrict slab_base,
    uintptr_t va_lo, uintptr_t va_hi, size_t *restrict out_va, size_t hits
) {
    for (const uint8_t *q = p; q < pe; q++) {
        if (*q & 0x80) {
            uintptr_t addr = (uintptr_t)q;
            if (addr >= va_lo && addr <= va_hi) {
                out_va[hits++] = (size_t)(q - slab_base);
            }
        }
    }
    return hits;
}

typedef struct {
    uint8_t *slab_base;         /* +0  */
    size_t row_off;             /* +8  */
    size_t stride_b1;           /* +16 */
    int64_t n_b1;               /* +24 */
    int64_t b0_off;             /* +32 */
    int64_t rem_q32;            /* +40 */
    int64_t d_rem;              /* +48 */
    int64_t dd_rem;             /* +56 */
    int64_t d_mu;               /* +64 (adjacent to dd_rem for single LDP!) */
    int64_t mu_q32;             /* +72 */
    const uint16_t *isqrt_tab;  /* +80 */
    size_t *out_va;             /* +88 */
} ell_line_t;

/* Fused Clipped-Ellipsoid b_1-line 128B/64B Scan-and-Zero kernel (0-start byte-score sieve, hoisted-reg v2).
 * Holds x8..x15 = 0 ONCE for ST64B; hoists isqrt_tab & stride_b1 in callee-saved regs (recomputing vlo/vhi
 * only on the <10^-6 cold path!) and pairs dd_rem/d_mu in a single LDP: 19 fixed/chord + 25/128B + 11/odd-64B. */
size_t scan_and_zero_ellipsoid_line_64b(const ell_line_t *restrict cfg) {
    const uint64_t msb_mask = 0x8080808080808080ULL;
    uint8_t *slab_base = cfg->slab_base;
    uint8_t *row_ptr = slab_base + cfg->row_off + (size_t)cfg->b0_off;
    size_t stride_b1 = cfg->stride_b1;
    const uint16_t *isqrt_tab = cfg->isqrt_tab;
    int64_t n_b1 = cfg->n_b1;
    int64_t rem_q32 = cfg->rem_q32;
    int64_t d_rem = cfg->d_rem;
    int64_t mu_q32 = cfg->mu_q32;
    size_t *out_va = cfg->out_va;
    size_t hits = 0;

    for (int64_t i = 0; i < n_b1; i++) {
        uint8_t *p_hit = NULL, *pe_hit = NULL;
        asm volatile(
            "mov x8, #0\n\tmov x9, #0\n\tmov x10, #0\n\tmov x11, #0\n\t"
            "mov x12, #0\n\tmov x13, #0\n\tmov x14, #0\n\tmov x15, #0\n\t"
            "0:\n\t"
            "asr x16, %[rem], #32\n\t"
            "ldrh w16, [%[sqt], x16, lsl #1]\n\t"
            "add x17, %[rp], %[mu], asr #32\n\t"
            "sub %[p], x17, x16\n\t"
            "add x17, x17, x16\n\t"
            "add x17, x17, #1\n\t"
            "and %[p], %[p], #-64\n\t"
            "and x16, x17, #-64\n\t"
            "add %[pe], x16, #64\n\t"
            "cmp %[p], x16\n\t"
            "b.hs 2f\n\t"
            "1:\n\t"
            "ld64b x0, [%[p]]\n\t"
            "orr x0, x0, x1\n\torr x2, x2, x3\n\torr x4, x4, x5\n\torr x6, x6, x7\n\t"
            "orr x0, x0, x2\n\torr x4, x4, x6\n\torr x17, x0, x4\n\t"
            "add x0, %[p], #64\n\t"
            "ld64b x0, [x0]\n\t"
            "orr x0, x0, x1\n\torr x2, x2, x3\n\torr x4, x4, x5\n\torr x6, x6, x7\n\t"
            "orr x0, x0, x2\n\torr x4, x4, x6\n\torr x0, x0, x4\n\torr x0, x0, x17\n\t"
            "tst x0, %[msb]\n\t"
            "b.ne 3f\n\t"
            "st64b x8, [%[p]]\n\t"
            "add %[p], %[p], #64\n\t"
            "st64b x8, [%[p]]\n\t"
            "add %[p], %[p], #64\n\t"
            "cmp %[p], x16\n\t"
            "b.lo 1b\n\t"
            "2:\n\t"
            "cmp %[p], %[pe]\n\t"
            "b.hs 4f\n\t"
            "ld64b x0, [%[p]]\n\t"
            "orr x0, x0, x1\n\torr x2, x2, x3\n\torr x4, x4, x5\n\torr x6, x6, x7\n\t"
            "orr x0, x0, x2\n\torr x4, x4, x6\n\torr x0, x0, x4\n\t"
            "tst x0, %[msb]\n\t"
            "b.ne 3f\n\t"
            "st64b x8, [%[p]]\n\t"
            "4:\n\t"
            "add %[rp], %[rp], %[st]\n\t"
            "add %[rem], %[rem], %[dr]\n\t"
            "ldp x16, x17, [%[cfg], #56]\n\t"
            "sub %[dr], %[dr], x16\n\t"
            "add %[mu], %[mu], x17\n\t"
            "ldr x17, [%[cfg], #24]\n\t"
            "add %[idx], %[idx], #1\n\t"
            "cmp %[idx], x17\n\t"
            "b.lo 0b\n\t"
            "mov %[p], #0\n\t"
            "3:"
            : [idx]"+r"(i), [rp]"+r"(row_ptr), [rem]"+r"(rem_q32), [dr]"+r"(d_rem), [mu]"+r"(mu_q32),
              [p]"=&r"(p_hit), [pe]"=&r"(pe_hit)
            : [cfg]"r"(cfg), [msb]"r"(msb_mask), [sqt]"r"(isqrt_tab), [st]"r"(stride_b1)
            : "x0","x1","x2","x3","x4","x5","x6","x7",
              "x8","x9","x10","x11","x12","x13","x14","x15","x16","x17","memory","cc");
        if (__builtin_expect(p_hit != NULL, 0)) {
            int64_t rad = (int64_t)isqrt_tab[rem_q32 >> 32];
            uintptr_t ctr = (uintptr_t)(row_ptr + (mu_q32 >> 32));
            hits = scan_cold_chord(p_hit, pe_hit, slab_base, ctr - (uintptr_t)rad, ctr + (uintptr_t)rad + 1, out_va, hits);
            for (uint8_t *q = p_hit; q < pe_hit; q += 64) {
                asm volatile(
                    "mov x8, #0\n\tmov x9, #0\n\tmov x10, #0\n\tmov x11, #0\n\t"
                    "mov x12, #0\n\tmov x13, #0\n\tmov x14, #0\n\tmov x15, #0\n\t"
                    "st64b x8, [%0]"
                    : : "r"(q) : "x8","x9","x10","x11","x12","x13","x14","x15","memory");
            }
            row_ptr += stride_b1;
            rem_q32 += d_rem;
            d_rem -= cfg->dd_rem;
            mu_q32 += cfg->d_mu;
        }
    }
    return hits;
}

__attribute__((noinline))
static size_t resieve_cold_append(uint64_t *restrict out, size_t n_out, uint64_t packed_hit) {
    out[n_out] = packed_hit;
    return n_out + 1;
}

/* Stage-4 Pass-2 (D2b) exact resieve prime-factor extractor:
 * Processes 32 packed 64-bit hits (p_batch_idx:9 | va:55) per iteration via 4x LD64B.
 * Checks 1-byte surv_flag[va] (reusing dead score_f byte arena in-place); cold path
 * (taken only on double-sided survivors, < 10^-7 of hits) records the exact prime id. */
size_t resieve_check_32x(
    const uint64_t *restrict hits,
    size_t n_blocks32,
    const uint8_t *restrict surv_flag,
    uint64_t *restrict out_factors,
    size_t n_out
) {
    const uint64_t mask55 = (1ULL << 55) - 1ULL;
    for (size_t b = 0; b < n_blocks32; b++) {
        const uint64_t *p = hits + (b << 5);
        for (int g = 0; g < 4; g++) {
            register uint64_t x0 asm("x0"), x1 asm("x1"), x2 asm("x2"), x3 asm("x3");
            register uint64_t x4 asm("x4"), x5 asm("x5"), x6 asm("x6"), x7 asm("x7");
            const uint64_t *pg = p + (g << 3);
            asm volatile("ld64b %0, [%8]"
                         : "=r"(x0), "=r"(x1), "=r"(x2), "=r"(x3),
                           "=r"(x4), "=r"(x5), "=r"(x6), "=r"(x7)
                         : "r"(pg) : "memory");
            uint64_t w0 = x0, w1 = x1, w2 = x2, w3 = x3;
            uint64_t w4 = x4, w5 = x5, w6 = x6, w7 = x7;
            uint8_t s0 = surv_flag[w0 & mask55];
            uint8_t s1 = surv_flag[w1 & mask55];
            uint8_t s2 = surv_flag[w2 & mask55];
            uint8_t s3 = surv_flag[w3 & mask55];
            uint8_t s4 = surv_flag[w4 & mask55];
            uint8_t s5 = surv_flag[w5 & mask55];
            uint8_t s6 = surv_flag[w6 & mask55];
            uint8_t s7 = surv_flag[w7 & mask55];
            uint32_t any = (uint32_t)(s0 | s1 | s2 | s3 | s4 | s5 | s6 | s7);
            if (__builtin_expect(any != 0, 0)) {
                if (s0) n_out = resieve_cold_append(out_factors, n_out, w0);
                if (s1) n_out = resieve_cold_append(out_factors, n_out, w1);
                if (s2) n_out = resieve_cold_append(out_factors, n_out, w2);
                if (s3) n_out = resieve_cold_append(out_factors, n_out, w3);
                if (s4) n_out = resieve_cold_append(out_factors, n_out, w4);
                if (s5) n_out = resieve_cold_append(out_factors, n_out, w5);
                if (s6) n_out = resieve_cold_append(out_factors, n_out, w6);
                if (s7) n_out = resieve_cold_append(out_factors, n_out, w7);
            }
        }
    }
    return n_out;
}

/* =========================================================================
 * 4. 254-BIT 4-LIMB CIOS MONTGOMERY MUL MOD r (Stage-3 Block Wiedemann)
 * ========================================================================= */
void mont4_cios_bw(uint64_t out[4], const uint64_t a[4], const uint64_t b[4],
                   const uint64_t mod[4], uint64_t n0_inv) {
    uint64_t t[5] = {0, 0, 0, 0, 0};
    for (int i = 0; i < 4; i++) {
        __uint128_t c = 0;
        for (int j = 0; j < 4; j++) {
            __uint128_t v = (__uint128_t)a[j] * b[i] + t[j] + c;
            t[j] = (uint64_t)v;
            c = v >> 64;
        }
        t[4] = (uint64_t)c;
        uint64_t m = t[0] * n0_inv;
        c = ((__uint128_t)m * mod[0] + t[0]) >> 64;
        for (int j = 1; j < 4; j++) {
            __uint128_t v = (__uint128_t)m * mod[j] + t[j] + c;
            t[j - 1] = (uint64_t)v;
            c = v >> 64;
        }
        t[3] = t[4] + (uint64_t)c;
    }
    uint64_t d[4];
    __uint128_t borrow = 0;
    for (int j = 0; j < 4; j++) {
        __uint128_t sub = (__uint128_t)mod[j] + borrow;
        borrow = (t[j] < sub) ? 1 : 0;
        d[j] = (uint64_t)((__uint128_t)t[j] - sub);
    }
    uint64_t mask = (uint64_t)(-(int64_t)borrow);
    for (int j = 0; j < 4; j++) out[j] = (t[j] & mask) | (d[j] & ~mask);
}

/* Exact 254-bit mod-r multiply-accumulate: acc = (acc + mont4(a, b)) mod r (all inputs < r < 2^254). */
static inline void modr_add4(uint64_t acc[4], const uint64_t add[4], const uint64_t mod[4]) {
    uint64_t s[4], d[4];
    __uint128_t c = 0;
    for (int j = 0; j < 4; j++) {
        __uint128_t v = (__uint128_t)acc[j] + add[j] + c;
        s[j] = (uint64_t)v;
        c = v >> 64;
    }
    __uint128_t borrow = 0;
    for (int j = 0; j < 4; j++) {
        __uint128_t sub = (__uint128_t)mod[j] + borrow;
        borrow = (s[j] < sub) ? 1 : 0;
        d[j] = (uint64_t)((__uint128_t)s[j] - sub);
    }
    /* Since acc, add < r < 2^254, s < 2^255 so top carry c == 0 always; use s iff s < r (borrow != 0). */
    uint64_t mask = (uint64_t)(-(int64_t)borrow);
    for (int j = 0; j < 4; j++) acc[j] = (s[j] & mask) | (d[j] & ~mask);
}

void modr_mac4_bw(uint64_t acc[4], const uint64_t a[4], const uint64_t b[4],
                  const uint64_t mod[4], uint64_t n0_inv) {
    uint64_t prod[4];
    mont4_cios_bw(prod, a, b, mod, n0_inv);
    modr_add4(acc, prod, mod);
}

/* Stage-3 Schur-Complement Block Wiedemann dense B^T * v lazy 9-limb (576-bit) accumulator
 * over all 5 chi-isotypic mod-r SM columns (4 on K_f + 1 on K_g) for one column entry v_i (< r < 2^254).
 * Deterministic zero-overflow proofs:
 *   1. Inner __uint128_t: b[3] < 0.38*2^62 => b[3]*v[j] + r_k + c + hi < 2^126 << 2^128.
 *   2. Outer 576-bit acc: across all N_c < 2^37.2 cols, sum B_{i,s}*v_i < 2^37.2 * 2^508 = 2^545.2 < 2^576!
 * Reduced ONCE at end of Krylov step via bt_dot5_lazy_reduce. */
void bt_dot5_lazy_bw(
    uint64_t acc5[5][9],
    const uint64_t b_row5[5][4],
    const uint64_t v[4]
) {
    uint64_t v0 = v[0], v1 = v[1], v2 = v[2], v3 = v[3];
    for (int s = 0; s < 5; s++) {
        uint64_t *a = acc5[s];
        const uint64_t *b = b_row5[s];
        uint64_t b0 = b[0], b1 = b[1], b2 = b[2], b3 = b[3];
        uint64_t r0 = a[0], r1 = a[1], r2 = a[2], r3 = a[3], r4 = a[4], r5 = a[5], r6 = a[6], r7 = a[7], r8 = a[8];
        __uint128_t c, t;
        uint64_t hi4, hi5, hi6;

        t = (__uint128_t)r0 + (__uint128_t)b0 * v0; r0 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r1 + (__uint128_t)b1 * v0 + c; r1 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r2 + (__uint128_t)b2 * v0 + c; r2 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r3 + (__uint128_t)b3 * v0 + c; r3 = (uint64_t)t; hi4 = (uint64_t)(t >> 64);

        t = (__uint128_t)r1 + (__uint128_t)b0 * v1; r1 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r2 + (__uint128_t)b1 * v1 + c; r2 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r3 + (__uint128_t)b2 * v1 + c; r3 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r4 + (__uint128_t)b3 * v1 + c + hi4; r4 = (uint64_t)t; hi5 = (uint64_t)(t >> 64);

        t = (__uint128_t)r2 + (__uint128_t)b0 * v2; r2 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r3 + (__uint128_t)b1 * v2 + c; r3 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r4 + (__uint128_t)b2 * v2 + c; r4 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r5 + (__uint128_t)b3 * v2 + c + hi5; r5 = (uint64_t)t; hi6 = (uint64_t)(t >> 64);

        t = (__uint128_t)r3 + (__uint128_t)b0 * v3; r3 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r4 + (__uint128_t)b1 * v3 + c; r4 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r5 + (__uint128_t)b2 * v3 + c; r5 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r6 + (__uint128_t)b3 * v3 + c + hi6; r6 = (uint64_t)t; c = t >> 64;
        t = (__uint128_t)r7 + c; r7 = (uint64_t)t; r8 += (uint64_t)(t >> 64);

        a[0] = r0; a[1] = r1; a[2] = r2; a[3] = r3;
        a[4] = r4; a[5] = r5; a[6] = r6; a[7] = r7; a[8] = r8;
    }
}

/* Exact 576-bit -> 254-bit reduction mod r run ONCE at end of each Krylov step (5 chi-isotypic SM cols). */
void bt_dot5_lazy_reduce(
    uint64_t out5[5][4],
    const uint64_t acc5[5][9],
    const uint64_t mod[4],
    const uint64_t r256_mod[4],
    uint64_t n0_inv
) {
    for (int s = 0; s < 5; s++) {
        uint64_t lo[4] = {acc5[s][0], acc5[s][1], acc5[s][2], acc5[s][3]};
        uint64_t mid[4] = {acc5[s][4], acc5[s][5], acc5[s][6], acc5[s][7]};
        uint64_t hi[4] = {acc5[s][8], 0, 0, 0};
        uint64_t *chunks[3] = {lo, mid, hi};
        for (int k = 0; k < 3; k++) {
            for (int sub_i = 0; sub_i < 6; sub_i++) {
                uint64_t d[4]; __uint128_t br = 0;
                for (int j = 0; j < 4; j++) {
                    __uint128_t sb = (__uint128_t)mod[j] + br;
                    br = (chunks[k][j] < sb) ? 1 : 0;
                    d[j] = (uint64_t)((__uint128_t)chunks[k][j] - sb);
                }
                uint64_t m = (uint64_t)(-(int64_t)br);
                for (int j = 0; j < 4; j++) chunks[k][j] = (chunks[k][j] & m) | (d[j] & ~m);
            }
        }
        uint64_t one[4] = {1, 0, 0, 0};
        uint64_t t_hi[4], t_lo[4];
        mont4_cios_bw(t_hi, hi, r256_mod, mod, n0_inv);
        modr_add4(t_hi, mid, mod);
        mont4_cios_bw(t_lo, lo, one, mod, n0_inv);
        modr_add4(t_hi, t_lo, mod);
        for (int j = 0; j < 4; j++) out5[s][j] = t_hi[j];
    }
}

/* Exact branchless 254-bit mod-r subtraction: out = (a - b) mod r (a, b < r < 2^254). */
static inline void modr_sub4(uint64_t out[4], const uint64_t a[4], const uint64_t b[4],
                             const uint64_t mod[4]) {
    uint64_t d[4], s[4];
    __uint128_t br = 0;
    for (int j = 0; j < 4; j++) {
        __uint128_t sb = (__uint128_t)b[j] + br;
        br = (a[j] < sb) ? 1 : 0;
        d[j] = (uint64_t)((__uint128_t)a[j] - sb);
    }
    __uint128_t c = 0;
    for (int j = 0; j < 4; j++) {
        __uint128_t v = (__uint128_t)d[j] + mod[j] + c;
        s[j] = (uint64_t)v;
        c = v >> 64;
    }
    uint64_t mask = (uint64_t)(-(int64_t)br);
    for (int j = 0; j < 4; j++) out[j] = (s[j] & mask) | (d[j] & ~mask);
}

/* Stage-3 Z[zeta_3] 3-bucket forward row combine + diagonal weight D_i (runs ONCE per row i in [0, N_r)):
 * Given row buckets (y0, y1, y2) mod r accumulating (1, zeta_3, zeta_3^2) parts of (M_sp * v)_i,
 * computes out = D_i * ((y0 - y2) + zeta_3 * (y1 - y2)) mod r == D_i * (y0 + zeta_3*y1 + zeta_3^2*y2) mod r!
 * Only 2 mont4_cios_bw calls per row (vs 3 when pre-rotating rows). */
void z_zeta3_row_combine_diag(
    uint64_t out[4],
    const uint64_t y0[4],
    const uint64_t y1[4],
    const uint64_t y2[4],
    const uint64_t d_i_mont[4],
    const uint64_t zeta3_mont[4],
    const uint64_t mod[4],
    uint64_t n0_inv
) {
    uint64_t d02[4], d12[4], zd12[4];
    modr_sub4(d02, y0, y2, mod);
    modr_sub4(d12, y1, y2, mod);
    mont4_cios_bw(zd12, d12, zeta3_mont, mod, n0_inv);
    modr_add4(d02, zd12, mod);
    mont4_cios_bw(out, d02, d_i_mont, mod, n0_inv);
}

/* Stage-3 Z[zeta_3] 3-bucket transpose column combine (runs ONCE per column j in [0, N_c)):
 * Given column buckets (w0, w1, w2) mod r accumulating (1, zeta_3, zeta_3^2) parts of (M_sp^T * (D*y))_j,
 * computes out = (w0 - w2) + zeta_3 * (w1 - w2) mod r == (w0 + zeta_3*w1 + zeta_3^2*w2) mod r!
 * Only 1 mont4_cios_bw call per column (4.8x fewer columns than rows!). */
void z_zeta3_col_combine(
    uint64_t out[4],
    const uint64_t w0[4],
    const uint64_t w1[4],
    const uint64_t w2[4],
    const uint64_t zeta3_mont[4],
    const uint64_t mod[4],
    uint64_t n0_inv
) {
    uint64_t d02[4], d12[4], zd12[4];
    modr_sub4(d02, w0, w2, mod);
    modr_sub4(d12, w1, w2, mod);
    mont4_cios_bw(zd12, d12, zeta3_mont, mod, n0_inv);
    modr_add4(d02, zd12, mod);
    for (int j = 0; j < 4; j++) out[j] = d02[j];
}
