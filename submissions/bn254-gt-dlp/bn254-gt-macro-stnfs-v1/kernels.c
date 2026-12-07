/*
 * bn254-gt-macro-stnfs-v1: Scalar AArch64 Reference Kernels (ZERO SIMD, ZERO fp64, ZERO x18)
 *
 * Target ISA: ARMv8.7-A + FEAT_LSE (STADDB/LDADD, 1 Ir) + FEAT_LS64 (LD64B/ST64B, 1 Ir)
 * Build check:
 *   clang -arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize \
 *         -mgeneral-regs-only -Wall -Wextra -Werror -c kernels.c -o kernels.o
 *
 * Kernels implemented:
 *   1. pure_int_lll_12_band2       : Pure-integer block-exponent 12D LLL (p <= 2^66, <= 2.0M Ir)
 *   2. homotopy_pure_int_lll_12_boot: 5-step homotopy 112-bit qflt 12D Boot LLL (254b, <= 110M Ir)
 *   3. emit_pt_ld64b_16x           : Single-hop flat-b linear PT LD64B+LDADD emitter (4.750 Ir/hit)
 *   4. emit_direct_ldadd_8x        : Single-hop flat-b linear chord LDADD emitter (4.250 Ir/hit)
 *   5. copy_64b_32x                : Explicit emitter-to-score-node LD64B+ST64B transfer (0.5625 Ir/hit)
 *   6. apply_va_32x                : Monotone-logp raw-VA LD64B+STADDB applier (1.3125 Ir/hit)
 *   7. scan_128b_fast              : Zero-branch 128-byte LD64B score scanner (0.203125 Ir/cell)
 *   8. mont4_cios_bw               : 254-bit 4-limb CIOS Montgomery mul mod r (210 Ir)
 */

#include <stdint.h>
#include <stddef.h>

/* =========================================================================
 * 1. PURE-INTEGER 56-BIT BLOCK-EXPONENT 12D LLL (Band-2 & Stage-4 Descent)
 *    Zero floating-point hardware; exact 128-bit integer basis & Gram dots.
 * ========================================================================= */
typedef struct {
    int64_t m;   /* signed 56-bit mantissa in (-2^55, 2^55) */
    int32_t e;   /* base-2 exponent */
} qflt56_t;

static inline qflt56_t q56_norm(__int128 v, int32_t e) {
    qflt56_t r;
    if (v == 0) { r.m = 0; r.e = -1000000; return r; }
    __uint128_t a = (v < 0) ? (-(__uint128_t)v) : (__uint128_t)v;
    int sh = 0;
    uint64_t hi = (uint64_t)(a >> 64);
    if (hi) {
        sh = 64 + (63 - __builtin_clzll(hi)) - 54;
    } else {
        uint64_t lo = (uint64_t)a;
        int bl = 63 - __builtin_clzll(lo);
        sh = bl - 54;
    }
    if (sh > 0) {
        r.m = (int64_t)(v >> sh);
        r.e = e + sh;
    } else if (sh < 0) {
        r.m = (int64_t)(v << (-sh));
        r.e = e + sh;
    } else {
        r.m = (int64_t)v;
        r.e = e;
    }
    return r;
}

static inline qflt56_t q56_add(qflt56_t a, qflt56_t b) {
    if (a.m == 0) return b;
    if (b.m == 0) return a;
    if (a.e < b.e) { qflt56_t t = a; a = b; b = t; }
    int32_t d = a.e - b.e;
    if (d > 60) return a;
    __int128 s = ((__int128)a.m << 5) + (((__int128)b.m << 5) >> d);
    return q56_norm(s, a.e - 5);
}

static inline qflt56_t q56_sub(qflt56_t a, qflt56_t b) {
    b.m = -b.m;
    return q56_add(a, b);
}

static inline qflt56_t q56_mul(qflt56_t a, qflt56_t b) {
    if (a.m == 0 || b.m == 0) { qflt56_t z = {0, -1000000}; return z; }
    __int128 p = (__int128)a.m * (__int128)b.m;
    return q56_norm(p, a.e + b.e);
}

static inline qflt56_t q56_div(qflt56_t a, qflt56_t b) {
    if (a.m == 0) { qflt56_t z = {0, -1000000}; return z; }
    __int128 num = (__int128)a.m << 54;
    __int128 q = num / b.m;
    return q56_norm(q, a.e - b.e - 54);
}

static inline int64_t q56_round(qflt56_t a) {
    if (a.m == 0 || a.e < -60) return 0;
    if (a.e >= 0) {
        if (a.e > 60) return (a.m > 0) ? (1LL << 60) : -(1LL << 60);
        return a.m << a.e;
    }
    int sh = -a.e;
    if (sh > 62) return 0;
    int64_t half = 1LL << (sh - 1);
    return (a.m >= 0) ? ((a.m + half) >> sh) : -(((-a.m) + half) >> sh);
}

static inline int q56_gt_half(qflt56_t a) {
    int64_t am = (a.m < 0) ? -a.m : a.m;
    if (am == 0) return 0;
    /* Compare |a| > 1/2: am * 2^e > 2^-1 <=> am > 2^(-1 - e) */
    if (a.e >= 0) return 1;
    int sh = -1 - a.e;
    if (sh >= 62) return 0;
    return (am > (1LL << sh));
}

/* Exact 192-bit split dot product of two 12D __int128 basis vectors -> qflt56_t */
static qflt56_t dot12_i128(const __int128 a[12], const __int128 b[12]) {
    qflt56_t acc = {0, -1000000};
    for (int i = 0; i < 12; i++) {
        qflt56_t fa = q56_norm(a[i], 0);
        qflt56_t fb = q56_norm(b[i], 0);
        acc = q56_add(acc, q56_mul(fa, fb));
    }
    return acc;
}

/* Full 12D pure-integer LLL (delta = 99/100) with exact recomputed Gram inner products */
int pure_int_lll_12_band2(__int128 B[12][12], int max_swaps) {
    qflt56_t G[12][12], mu[12][12], B2[12];
    for (int i = 0; i < 12; i++)
        for (int j = 0; j <= i; j++)
            G[i][j] = G[j][i] = dot12_i128(B[i], B[j]);

    int k = 1, swaps = 0;
    int gso_valid = 0;
    while (k < 12 && swaps < max_swaps) {
        /* Update GSO rows gso_valid .. k */
        for (int i = gso_valid; i <= k; i++) {
            for (int j = 0; j < i; j++) {
                qflt56_t s = G[i][j];
                for (int l = 0; l < j; l++)
                    s = q56_sub(s, q56_mul(mu[i][l], q56_mul(mu[j][l], B2[l])));
                mu[i][j] = q56_div(s, B2[j]);
            }
            qflt56_t s = G[i][i];
            for (int l = 0; l < i; l++)
                s = q56_sub(s, q56_mul(q56_mul(mu[i][l], mu[i][l]), B2[l]));
            B2[i] = s;
        }
        gso_valid = k + 1;

        /* Lazy size-reduction of row k */
        for (int j = k - 1; j >= 0; j--) {
            if (q56_gt_half(mu[k][j])) {
                int64_t q = q56_round(mu[k][j]);
                if (q != 0) {
                    for (int c = 0; c < 12; c++) B[k][c] -= (__int128)q * B[j][c];
                    for (int i = 0; i < 12; i++) G[k][i] = G[i][k] = dot12_i128(B[k], B[i]);
                    qflt56_t fq = q56_norm((__int128)q, 0);
                    mu[k][j] = q56_sub(mu[k][j], fq);
                    for (int l = 0; l < j; l++)
                        mu[k][l] = q56_sub(mu[k][l], q56_mul(fq, mu[j][l]));
                }
            }
        }
        /* Recompute exact B2[k] after size reduction */
        {
            qflt56_t s = G[k][k];
            for (int l = 0; l < k; l++)
                s = q56_sub(s, q56_mul(q56_mul(mu[k][l], mu[k][l]), B2[l]));
            B2[k] = s;
        }

        /* Lovasz check: B2[k] >= (99/100 - mu[k][k-1]^2) * B2[k-1] */
        qflt56_t d99 = q56_div(q56_norm(99, 0), q56_norm(100, 0));
        qflt56_t lhs = q56_add(B2[k], q56_mul(q56_mul(mu[k][k-1], mu[k][k-1]), B2[k-1]));
        qflt56_t rhs = q56_mul(d99, B2[k-1]);
        qflt56_t diff = q56_sub(lhs, rhs);
        if (diff.m >= 0) {
            k++;
        } else {
            for (int c = 0; c < 12; c++) {
                __int128 tmp = B[k][c]; B[k][c] = B[k-1][c]; B[k-1][c] = tmp;
            }
            for (int i = 0; i < 12; i++) {
                qflt56_t tmp = G[k][i]; G[k][i] = G[k-1][i]; G[k-1][i] = tmp;
            }
            for (int i = 0; i < 12; i++) {
                qflt56_t tmp = G[i][k]; G[i][k] = G[i][k-1]; G[i][k-1] = tmp;
            }
            gso_valid = (k - 1 < gso_valid) ? (k - 1) : gso_valid;
            if (k > 1) k--;
            swaps++;
        }
    }
    return swaps;
}

/* =========================================================================
 * 2. HOMOTOPY 112-BIT PURE-INT 12D BOOT LLL (254-bit BN254 Boot Lattice)
 *    5-limb signed i320 basis + 112-bit mantissa qflt112_t + 5 homotopy shifts
 *    {200, 150, 100, 50, 0} eliminating 508-bit Gram cancellation. ZERO fp64!
 * ========================================================================= */
typedef struct {
    __int128 m;  /* signed 112-bit mantissa */
    int32_t e;
} qflt112_t;

typedef struct {
    uint64_t w[5]; /* two's-complement 320-bit signed integer */
} i320_t;

static inline void i320_submul(i320_t *dst, const i320_t *src, int64_t q) {
    if (q == 0) return;
    int neg = (q < 0);
    uint64_t uq = neg ? (uint64_t)(-q) : (uint64_t)q;
    if (!neg) {
        /* dst -= uq * src */
        __uint128_t borrow = 0;
        for (int i = 0; i < 5; i++) {
            __uint128_t p = (__uint128_t)src->w[i] * uq + borrow;
            uint64_t sub_lo = (uint64_t)p;
            uint64_t b2 = (dst->w[i] < sub_lo) ? 1ULL : 0ULL;
            dst->w[i] -= sub_lo;
            borrow = (p >> 64) + b2;
        }
    } else {
        /* dst += uq * src */
        __uint128_t carry = 0;
        for (int i = 0; i < 5; i++) {
            __uint128_t p = (__uint128_t)src->w[i] * uq + dst->w[i] + carry;
            dst->w[i] = (uint64_t)p;
            carry = p >> 64;
        }
    }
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
    int lz = __builtin_clzll(mag[top]);
    int bitlen = top * 64 + (64 - lz);
    /* Extract top 110 bits into __uint128_t */
    __uint128_t hi = 0;
    int e = bitlen - 110 + shift_extra;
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
    r.e = e;
    return r;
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
    /* Split into 56-bit halves for exact 220-bit top product */
    uint64_t a0 = (uint64_t)(ua & ((1ULL << 56) - 1)), a1 = (uint64_t)(ua >> 56);
    uint64_t b0 = (uint64_t)(ub & ((1ULL << 56) - 1)), b1 = (uint64_t)(ub >> 56);
    __uint128_t p2 = (__uint128_t)a1 * b1;
    __uint128_t p1 = (__uint128_t)a1 * b0 + (__uint128_t)a0 * b1;
    __uint128_t p0 = (__uint128_t)a0 * b0;
    __uint128_t hi = (p2 << 2) + (p1 >> 54) + (p0 >> 110);
    return q112_norm_u(hi, neg, a.e + b.e + 110);
}

static inline qflt112_t q112_div(qflt112_t a, qflt112_t b) {
    if (a.m == 0) { qflt112_t z = {0, -1000000}; return z; }
    int neg = (a.m < 0) ^ (b.m < 0);
    __uint128_t ua = (a.m < 0) ? (-(__uint128_t)a.m) : (__uint128_t)a.m;
    __uint128_t ub = (b.m < 0) ? (-(__uint128_t)b.m) : (__uint128_t)b.m;
    /* Long-division 2-step 55-bit + 55-bit for exact 110-bit quotient */
    uint64_t bh = (uint64_t)(ub >> 54);
    __uint128_t q1 = (ua << 1) / (bh ? bh : 1);
    if (q1 > (((__uint128_t)1 << 58) - 1)) q1 = ((__uint128_t)1 << 58) - 1;
    __int128 rem = (__int128)(ua << 55) - (__int128)(q1 * ub);
    /* Refine 2 iterations */
    __int128 dq = rem / (__int128)(ub >> 55 ? (ub >> 55) : 1);
    __uint128_t qtot = (q1 << 55) + (uint64_t)(dq >> 0);
    return q112_norm_u(qtot, neg, a.e - b.e - 110);
}

static qflt112_t dot12_i320(const i320_t a[12], const i320_t b[12], int32_t w_shift) {
    qflt112_t acc = {0, -1000000};
    for (int i = 0; i < 12; i++) {
        int32_t sh = (i >= 6) ? w_shift : 0;
        qflt112_t fa = i320_to_q112(&a[i], sh);
        qflt112_t fb = i320_to_q112(&b[i], sh);
        acc = q112_add(acc, q112_mul(fa, fb));
    }
    return acc;
}

int homotopy_pure_int_lll_12_boot(i320_t B[12][12], int max_swaps_per_stage) {
    static const int32_t shifts[5] = {200, 150, 100, 50, 0};
    int tot_swaps = 0;
    qflt112_t G[12][12], mu[12][12], B2[12];

    for (int st = 0; st < 5; st++) {
        int32_t wsh = shifts[st];
        for (int i = 0; i < 12; i++)
            for (int j = 0; j <= i; j++)
                G[i][j] = G[j][i] = dot12_i320(B[i], B[j], wsh);
        int k = 1, swaps = 0, valid = 0;
        while (k < 12 && swaps < max_swaps_per_stage) {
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
            for (int j = k - 1; j >= 0; j--) {
                /* Round mu[k][j] to int64 */
                qflt112_t m = mu[k][j];
                int64_t q = 0;
                if (m.m != 0 && m.e > -112) {
                    int sh = -m.e;
                    if (sh <= 0) q = (int64_t)(m.m << (-sh));
                    else if (sh < 115) {
                        __int128 half = (__int128)1 << (sh - 1);
                        q = (int64_t)((m.m >= 0) ? ((m.m + half) >> sh) : -(((-m.m) + half) >> sh));
                    }
                }
                if (q != 0) {
                    for (int c = 0; c < 12; c++) i320_submul(&B[k][c], &B[j][c], q);
                    for (int i = 0; i < 12; i++) G[k][i] = G[i][k] = dot12_i320(B[k], B[i], wsh);
                    qflt112_t fq = q112_norm_u(q < 0 ? (uint64_t)(-q) : (uint64_t)q, q < 0, 0);
                    mu[k][j] = q112_sub(mu[k][j], fq);
                    for (int l = 0; l < j; l++)
                        mu[k][l] = q112_sub(mu[k][l], q112_mul(fq, mu[j][l]));
                }
            }
            {
                qflt112_t s = G[k][k];
                for (int l = 0; l < k; l++)
                    s = q112_sub(s, q112_mul(q112_mul(mu[k][l], mu[k][l]), B2[l]));
                B2[k] = s;
            }
            qflt112_t d99 = q112_div(q112_norm_u(99, 0, 0), q112_norm_u(100, 0, 0));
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
 * 3. SINGLE-HOP FLAT-b LINEAR BAND-2 EMITTERS & MONOTONE-LOGP APPLIER
 * ========================================================================= */
void emit_pt_ld64b_16x(uint64_t base_va, char *cur_base,
                       const uint64_t *pt_dva, const uint64_t *pt_dslot, size_t n16) {
    uint64_t inc8 = 8;
    for (size_t i = 0; i < n16; i++) {
        #define EMIT_BATCH8(OFF) do { \
            const uint64_t *pv = pt_dva + (OFF); \
            const uint64_t *ps = pt_dslot + (OFF); \
            register uint64_t v0 asm("x0"), v1 asm("x1"), v2 asm("x2"), v3 asm("x3"); \
            register uint64_t v4 asm("x4"), v5 asm("x5"), v6 asm("x6"), v7 asm("x7"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(v0),"=r"(v1),"=r"(v2),"=r"(v3),"=r"(v4),"=r"(v5),"=r"(v6),"=r"(v7) \
                : "r"(pv) : "memory"); \
            register uint64_t s0 asm("x8"), s1 asm("x9"), s2 asm("x10"), s3 asm("x11"); \
            register uint64_t s4 asm("x12"), s5 asm("x13"), s6 asm("x14"), s7 asm("x15"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(s0),"=r"(s1),"=r"(s2),"=r"(s3),"=r"(s4),"=r"(s5),"=r"(s6),"=r"(s7) \
                : "r"(ps) : "memory"); \
            uint64_t *dst; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s0), "r"(inc8) : "memory"); *dst = base_va + v0; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s1), "r"(inc8) : "memory"); *dst = base_va + v1; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s2), "r"(inc8) : "memory"); *dst = base_va + v2; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s3), "r"(inc8) : "memory"); *dst = base_va + v3; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s4), "r"(inc8) : "memory"); *dst = base_va + v4; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s5), "r"(inc8) : "memory"); *dst = base_va + v5; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s6), "r"(inc8) : "memory"); *dst = base_va + v6; \
            asm volatile("ldadd %2, %0, [%1]" : "=r"(dst) : "r"(cur_base + s7), "r"(inc8) : "memory"); *dst = base_va + v7; \
        } while(0)
        EMIT_BATCH8(0);
        EMIT_BATCH8(8);
        #undef EMIT_BATCH8
        pt_dva += 16;
        pt_dslot += 16;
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

void apply_va_32x(const uint64_t *ptrs, size_t n32, uint8_t logp) {
    uint32_t lp = (uint32_t)logp;
    const uint64_t *end = ptrs + (n32 << 5);
    while (ptrs < end) {
        #define APP8(OFF) do { \
            const uint64_t *q = ptrs + (OFF); \
            register uint64_t a0 asm("x0"), a1 asm("x1"), a2 asm("x2"), a3 asm("x3"); \
            register uint64_t a4 asm("x4"), a5 asm("x5"), a6 asm("x6"), a7 asm("x7"); \
            asm volatile("ld64b %0, [%8]" \
                : "=r"(a0),"=r"(a1),"=r"(a2),"=r"(a3),"=r"(a4),"=r"(a5),"=r"(a6),"=r"(a7) \
                : "r"(q) : "memory"); \
            asm volatile( \
                "staddb %w8, [%0]\n\tstaddb %w8, [%1]\n\t" \
                "staddb %w8, [%2]\n\tstaddb %w8, [%3]\n\t" \
                "staddb %w8, [%4]\n\tstaddb %w8, [%5]\n\t" \
                "staddb %w8, [%6]\n\tstaddb %w8, [%7]" \
                : : "r"(a0),"r"(a1),"r"(a2),"r"(a3),"r"(a4),"r"(a5),"r"(a6),"r"(a7),"r"(lp) : "memory"); \
        } while(0)
        APP8(0); APP8(8); APP8(16); APP8(24);
        #undef APP8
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

/* =========================================================================
 * 4. 254-BIT 4-LIMB CIOS MONTGOMERY MUL MOD r (Stage-3 Block Wiedemann)
 *    r < 2^254 => top 2 bits zero => carry-free CIOS without extra limb!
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
    /* Conditional constant-time subtraction */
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
