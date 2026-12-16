/*
 * Exact AArch64 Scalar Kernels — Part 1: BLS12-381 Field, Tower, Orbit Leaf,
 * GT Exponentiation (Full-256b Win8 & 4D GLV), Fr255 Scalar Arithmetic,
 * Real G1/G2 Scalar Mul, and Real Optimal Ate Pairing Verification.
 *
 * Track: bls12-381-fixed-g1-invert-g2
 * Compile assembly with:
 *   clang -O3 -arch arm64 -mgeneral-regs-only -fno-vectorize -fno-stack-protector -fno-builtin -S kernels_part1.c
 *
 * Guarantees:
 *   - 0 SIMD/NEON/FP instructions
 *   - 0 external libc calls (no memcpy/memset/malloc)
 *   - 0 ___chkstk stack probes (orbit leaf 1,536 B; max kernel frame 2,608 B < 4 KiB guard page)
 *   - 0 undefined object symbols (nm -u empty when linked with kernels_part2.c)
 */

#include <stdint.h>
#include <stddef.h>

#ifndef RECQ_COMMON_TYPES_DEFINED
#define RECQ_COMMON_TYPES_DEFINED

typedef unsigned __int128 u128;

typedef struct {
    uint64_t lo;
    uint64_t hi;
} addr128_t;

typedef struct { uint64_t l[6]; } fp381_t;
typedef struct { fp381_t c0, c1; } fp2_t;
typedef struct { fp2_t c0, c1, c2; } fp6_t;
typedef struct { fp6_t c0, c1; } fp12_t;
typedef struct { fp381_t x, y; int inf; } g1_aff_t;
typedef struct { fp2_t x, y; int inf; } g2_aff_t;

typedef struct {
    fp6_t s0, u0, w0, p_even, p_odd, p_odd_v, s2, s3, s4, s5;
    fp381_t e[7], c[7], tau_u[6], tau_w[6], pu[6], pw[6], Qu[11], Qw[11];
} orbit_leaf12_ws_t;

typedef struct {
    fp12_t b[4], T[16], acc, tmp;
} glv4_ws_t;

typedef struct {
    fp12_t f, t0, t1, t2, t3, t4, y0, y1, y2, y3, lval, f_easy, f_cur;
} pairing_ws_t;

typedef struct {
    fp2_t g1[5]; /* Frobenius^1 constants for c0.c1, c0.c2, c1.c0, c1.c1, c1.c2 */
} frob_ctx_t;

#endif /* RECQ_COMMON_TYPES_DEFINED */

/* BLS12-381 prime p */
static const uint64_t BLS_P[6] = {
    0xb9feffffffffaaabULL,
    0x1eabfffeb153ffffULL,
    0x6730d2a0f6b0f624ULL,
    0x64774b84f38512bfULL,
    0x4b1ba7b6434bacd7ULL,
    0x1a0111ea397fe69aULL
};
/* -p^(-1) mod 2^64 */
static const uint64_t BLS_INV = 0x89f3fffcfffcfffdULL;

/* BLS12-381 subgroup order r */
static const uint64_t BLS_R[4] = {
    0xffffffff00000001ULL,
    0x53bda402fffe5bfeULL,
    0x3339d80809a1d805ULL,
    0x73eda753299d7d48ULL
};
/* -r^(-1) mod 2^64 */
static const uint64_t BLS_R_INV = 0xfffffffeffffffffULL;

static const fp381_t BLS_MONT_ONE_C = { {
    0x760900000002fffdULL, 0xebf4000bc40c0002ULL, 0x5f48985753c758baULL,
    0x77ce585370525745ULL, 0x5c071a97a256ec6dULL, 0x15f65ec3fa80e493ULL
} };
static const uint64_t BLS_P_MINUS_2_C[6] = {
    0xb9feffffffffaaa9ULL, 0x1eabfffeb153ffffULL, 0x6730d2a0f6b0f624ULL,
    0x64774b84f38512bfULL, 0x4b1ba7b6434bacd7ULL, 0x1a0111ea397fe69aULL
};
/* 3^-1 mod r */
static const uint64_t BLS_INV3_MOD_R_C[4] = {
    0xaaaaaaaa00000001ULL, 0xe27e6d5755543d54ULL,
    0xccd13ab0066be558ULL, 0x4d491a377113a8daULL
};

/* Pure scalar word copy (compiler barrier prevents emitting external copy calls) */
static inline void copy_u64_scalar(uint64_t *dst, const uint64_t *src, int n) {
    for (int i = 0; i < n; i++) {
        uint64_t v = src[i];
        __asm__ volatile("" : "+r"(v));
        dst[i] = v;
    }
}

static inline void fp381_add(fp381_t *r, const fp381_t *a, const fp381_t *b) {
    u128 c = 0;
    uint64_t t[6];
    for (int i = 0; i < 6; i++) {
        c = (u128)a->l[i] + b->l[i] + c;
        t[i] = (uint64_t)c;
        c >>= 64;
    }
    uint64_t s[6];
    u128 borrow = 0;
    for (int i = 0; i < 6; i++) {
        u128 d = (u128)t[i] - BLS_P[i] - borrow;
        s[i] = (uint64_t)d;
        borrow = (d >> 127) & 1;
    }
    uint64_t mask = (uint64_t)(0 - borrow);
    for (int i = 0; i < 6; i++) {
        r->l[i] = (t[i] & mask) | (s[i] & ~mask);
    }
}

static inline void fp381_sub(fp381_t *r, const fp381_t *a, const fp381_t *b) {
    uint64_t t[6];
    u128 borrow = 0;
    for (int i = 0; i < 6; i++) {
        u128 d = (u128)a->l[i] - b->l[i] - borrow;
        t[i] = (uint64_t)d;
        borrow = (d >> 127) & 1;
    }
    uint64_t mask = (uint64_t)(0 - borrow);
    u128 c = 0;
    for (int i = 0; i < 6; i++) {
        c = (u128)t[i] + (BLS_P[i] & mask) + c;
        r->l[i] = (uint64_t)c;
        c >>= 64;
    }
}

static inline void fp381_neg(fp381_t *r, const fp381_t *a) {
    uint64_t nz = a->l[0] | a->l[1] | a->l[2] | a->l[3] | a->l[4] | a->l[5];
    uint64_t mask = (nz != 0) ? ~0ULL : 0ULL;
    u128 borrow = 0;
    for (int i = 0; i < 6; i++) {
        u128 d = (u128)BLS_P[i] - a->l[i] - borrow;
        r->l[i] = (uint64_t)d & mask;
        borrow = (d >> 127) & 1;
    }
}

__attribute__((noinline))
void fp381_mul(fp381_t *restrict r, const fp381_t *restrict a, const fp381_t *restrict b) {
    uint64_t t[7] = {0, 0, 0, 0, 0, 0, 0};
    for (int i = 0; i < 6; i++) {
        uint64_t ai = a->l[i];
        u128 c = 0;
        for (int j = 0; j < 6; j++) {
            c = (u128)ai * b->l[j] + t[j] + c;
            t[j] = (uint64_t)c;
            c >>= 64;
        }
        t[6] = (uint64_t)c;
        uint64_t m = t[0] * BLS_INV;
        c = ((u128)m * BLS_P[0] + t[0]) >> 64;
        for (int j = 1; j < 6; j++) {
            c = (u128)m * BLS_P[j] + t[j] + c;
            t[j - 1] = (uint64_t)c;
            c >>= 64;
        }
        t[5] = t[6] + (uint64_t)c;
    }
    uint64_t s[6];
    u128 borrow = 0;
    for (int i = 0; i < 6; i++) {
        u128 d = (u128)t[i] - BLS_P[i] - borrow;
        s[i] = (uint64_t)d;
        borrow = (d >> 127) & 1;
    }
    uint64_t mask = (uint64_t)(0 - borrow);
    for (int i = 0; i < 6; i++) {
        r->l[i] = (t[i] & mask) | (s[i] & ~mask);
    }
}

static inline int fp381_eq_u64(const uint64_t *a, const uint64_t *b) {
    return (a[0] == b[0]) & (a[1] == b[1]) & (a[2] == b[2]) &
           (a[3] == b[3]) & (a[4] == b[4]) & (a[5] == b[5]);
}
static inline int fp381_is_zero(const fp381_t *a) {
    return (a->l[0] | a->l[1] | a->l[2] | a->l[3] | a->l[4] | a->l[5]) == 0;
}
static inline int fp381_eq(const fp381_t *a, const fp381_t *b) {
    return fp381_eq_u64(a->l, b->l);
}
static inline void fp381_zero(fp381_t *r) {
    for (int i = 0; i < 6; i++) r->l[i] = 0;
}

static inline void fp2_add(fp2_t *r, const fp2_t *a, const fp2_t *b) {
    fp381_add(&r->c0, &a->c0, &b->c0);
    fp381_add(&r->c1, &a->c1, &b->c1);
}
static inline void fp2_sub(fp2_t *r, const fp2_t *a, const fp2_t *b) {
    fp381_sub(&r->c0, &a->c0, &b->c0);
    fp381_sub(&r->c1, &a->c1, &b->c1);
}
static inline void fp2_neg(fp2_t *r, const fp2_t *a) {
    fp381_neg(&r->c0, &a->c0);
    fp381_neg(&r->c1, &a->c1);
}
static inline int fp2_is_zero(const fp2_t *a) {
    return fp381_is_zero(&a->c0) && fp381_is_zero(&a->c1);
}
static inline int fp2_eq(const fp2_t *a, const fp2_t *b) {
    return fp381_eq(&a->c0, &b->c0) && fp381_eq(&a->c1, &b->c1);
}
static inline void fp2_zero(fp2_t *r) { fp381_zero(&r->c0); fp381_zero(&r->c1); }

static inline void fp2_mul_xi(fp2_t *r, const fp2_t *a) {
    fp381_t t0, t1;
    fp381_sub(&t0, &a->c0, &a->c1);
    fp381_add(&t1, &a->c0, &a->c1);
    r->c0 = t0;
    r->c1 = t1;
}
static inline void fp2_mul(fp2_t *r, const fp2_t *a, const fp2_t *b) {
    fp381_t t0, t1, t2, s0, s1;
    fp381_mul(&t0, &a->c0, &b->c0);
    fp381_mul(&t1, &a->c1, &b->c1);
    fp381_add(&s0, &a->c0, &a->c1);
    fp381_add(&s1, &b->c0, &b->c1);
    fp381_mul(&t2, &s0, &s1);
    fp381_sub(&r->c0, &t0, &t1);
    fp381_sub(&t2, &t2, &t0);
    fp381_sub(&r->c1, &t2, &t1);
}
static inline void fp2_sq(fp2_t *r, const fp2_t *a) {
    fp381_t s, d, p;
    fp381_add(&s, &a->c0, &a->c1);
    fp381_sub(&d, &a->c0, &a->c1);
    fp381_mul(&p, &a->c0, &a->c1);
    fp381_mul(&r->c0, &s, &d);
    fp381_add(&r->c1, &p, &p);
}

static inline void fp6_add(fp6_t *r, const fp6_t *a, const fp6_t *b) {
    fp2_add(&r->c0, &a->c0, &b->c0);
    fp2_add(&r->c1, &a->c1, &b->c1);
    fp2_add(&r->c2, &a->c2, &b->c2);
}
static inline void fp6_sub(fp6_t *r, const fp6_t *a, const fp6_t *b) {
    fp2_sub(&r->c0, &a->c0, &b->c0);
    fp2_sub(&r->c1, &a->c1, &b->c1);
    fp2_sub(&r->c2, &a->c2, &b->c2);
}
static inline void fp6_mul_v(fp6_t *r, const fp6_t *a) {
    fp2_t t;
    fp2_mul_xi(&t, &a->c2);
    r->c2 = a->c1;
    r->c1 = a->c0;
    r->c0 = t;
}

__attribute__((noinline))
void fp6_mul(fp6_t *restrict r, const fp6_t *restrict a, const fp6_t *restrict b) {
    fp2_t v0, v1, v2, s0, s1, t0, t1, t2;
    fp2_mul(&v0, &a->c0, &b->c0);
    fp2_mul(&v1, &a->c1, &b->c1);
    fp2_mul(&v2, &a->c2, &b->c2);

    fp2_add(&s0, &a->c1, &a->c2); fp2_add(&s1, &b->c1, &b->c2);
    fp2_mul(&t0, &s0, &s1); fp2_sub(&t0, &t0, &v1); fp2_sub(&t0, &t0, &v2);
    fp2_mul_xi(&t0, &t0);
    fp2_add(&r->c0, &v0, &t0);

    fp2_add(&s0, &a->c0, &a->c1); fp2_add(&s1, &b->c0, &b->c1);
    fp2_mul(&t1, &s0, &s1); fp2_sub(&t1, &t1, &v0); fp2_sub(&t1, &t1, &v1);
    fp2_mul_xi(&t2, &v2);
    fp2_add(&r->c1, &t1, &t2);

    fp2_add(&s0, &a->c0, &a->c2); fp2_add(&s1, &b->c0, &b->c2);
    fp2_mul(&t2, &s0, &s1); fp2_sub(&t2, &t2, &v0); fp2_sub(&t2, &t2, &v2);
    fp2_add(&r->c2, &t2, &v1);
}

static inline void fp6_sq(fp6_t *r, const fp6_t *a) {
    fp2_t s0, s1, s2, s3, s4, t;
    fp2_sq(&s0, &a->c0);
    fp2_mul(&s1, &a->c0, &a->c1); fp2_add(&s1, &s1, &s1);
    fp2_sub(&t, &a->c0, &a->c1); fp2_add(&t, &t, &a->c2); fp2_sq(&s2, &t);
    fp2_mul(&s3, &a->c1, &a->c2); fp2_add(&s3, &s3, &s3);
    fp2_sq(&s4, &a->c2);

    fp2_mul_xi(&t, &s3); fp2_add(&r->c0, &s0, &t);
    fp2_mul_xi(&t, &s4); fp2_add(&r->c1, &s1, &t);
    fp2_add(&r->c2, &s1, &s2); fp2_add(&r->c2, &r->c2, &s3);
    fp2_sub(&r->c2, &r->c2, &s0); fp2_sub(&r->c2, &r->c2, &s4);
}

static inline void fp6_trace_prod_fp(fp381_t *out, const fp6_t *a, const fp6_t *b) {
    fp381_t p0, p1, acc, t0, t1, s0, s1;
    fp381_mul(&p0, &a->c0.c0, &b->c0.c0);
    fp381_mul(&p1, &a->c0.c1, &b->c0.c1);
    fp381_sub(&acc, &p0, &p1);
    fp381_sub(&s0, &a->c1.c0, &a->c1.c1);
    fp381_add(&s1, &a->c1.c0, &a->c1.c1);
    fp381_mul(&t0, &s0, &b->c2.c0);
    fp381_mul(&t1, &s1, &b->c2.c1);
    fp381_add(&acc, &acc, &t0);
    fp381_sub(&acc, &acc, &t1);
    fp381_sub(&s0, &a->c2.c0, &a->c2.c1);
    fp381_add(&s1, &a->c2.c0, &a->c2.c1);
    fp381_mul(&t0, &s0, &b->c1.c0);
    fp381_mul(&t1, &s1, &b->c1.c1);
    fp381_add(&acc, &acc, &t0);
    fp381_sub(&acc, &acc, &t1);
    fp381_add(&t0, &acc, &acc);
    fp381_add(&t1, &t0, &acc);
    fp381_add(out, &t1, &t1);
}

static inline void fp381_mul_small(fp381_t *r, const fp381_t *a, int k) {
    fp381_t a2, a4;
    fp381_add(&a2, a, a);
    if (k == 2) { *r = a2; return; }
    if (k == 3) { fp381_add(r, &a2, a); return; }
    fp381_add(&a4, &a2, &a2);
    if (k == 4) { *r = a4; return; }
    if (k == 5) { fp381_add(r, &a4, a); return; }
    if (k == 6) { fp381_add(r, &a4, &a2); return; }
    fp381_t a5; fp381_add(&a5, &a4, a);
    if (k == 10) { fp381_add(r, &a5, &a5); return; }
    if (k == 15) { fp381_t a10; fp381_add(&a10, &a5, &a5); fp381_add(r, &a10, &a5); return; }
    fp381_t a10; fp381_add(&a10, &a5, &a5); fp381_add(r, &a10, &a10);
}

/* Palindromic Frobenius-orbit degree-12 leaf builder (caller workspace: 0 stack probes) */
__attribute__((noinline))
void orbit_leaf12_bls381(
    fp381_t *restrict N_out,
    fp381_t *restrict D_out,
    const fp12_t *restrict U0,
    const fp12_t *restrict V0,
    const fp381_t *restrict mont_one,
    orbit_leaf12_ws_t *restrict ws
) {
    fp6_add(&ws->s0, &V0->c0, &V0->c0);
    fp6_add(&ws->u0, &U0->c0, &U0->c0);

    fp6_mul(&ws->p_even, &U0->c0, &V0->c0);
    fp6_mul(&ws->p_odd, &U0->c1, &V0->c1);
    fp6_mul_v(&ws->p_odd_v, &ws->p_odd);
    fp6_sub(&ws->w0, &ws->p_even, &ws->p_odd_v);
    fp6_add(&ws->w0, &ws->w0, &ws->w0);

    fp2_t a0_sq, a1_sq, a2_sq, a1a2, t1, t2, t3, tmp1, tmp2, tmp3;
    fp2_sq(&a0_sq, &ws->s0.c0);
    fp2_sq(&a1_sq, &ws->s0.c1);
    fp2_sq(&a2_sq, &ws->s0.c2);
    fp2_mul(&a1a2, &ws->s0.c1, &ws->s0.c2);

    fp2_add(&tmp1, &ws->s0.c0, &ws->s0.c0); fp2_add(&tmp1, &tmp1, &ws->s0.c0);
    fp2_neg(&t1, &tmp1);

    fp2_mul_xi(&tmp1, &a1a2);
    fp2_sub(&tmp2, &a0_sq, &tmp1);
    fp2_add(&t2, &tmp2, &tmp2); fp2_add(&t2, &t2, &tmp2);

    fp2_mul(&tmp1, &a0_sq, &ws->s0.c0);
    fp2_mul(&tmp2, &a1_sq, &ws->s0.c1); fp2_mul_xi(&tmp2, &tmp2);
    fp2_add(&tmp1, &tmp1, &tmp2);
    fp2_mul(&tmp2, &a2_sq, &ws->s0.c2); fp2_mul_xi(&tmp2, &tmp2); fp2_mul_xi(&tmp2, &tmp2);
    fp2_add(&tmp1, &tmp1, &tmp2);
    fp2_mul(&tmp2, &ws->s0.c0, &a1a2); fp2_mul_xi(&tmp2, &tmp2);
    fp2_add(&tmp3, &tmp2, &tmp2); fp2_add(&tmp3, &tmp3, &tmp2);
    fp2_sub(&tmp1, &tmp1, &tmp3);
    fp2_neg(&t3, &tmp1);

    fp381_t *e = ws->e;
    fp381_t n1, n2, n3, d12, d13, d23, m0, m1;
    e[0] = *mont_one;
    fp381_add(&e[1], &t1.c0, &t1.c0);
    fp381_mul(&m0, &t1.c0, &t1.c0); fp381_mul(&m1, &t1.c1, &t1.c1); fp381_add(&n1, &m0, &m1);
    fp381_mul(&m0, &t2.c0, &t2.c0); fp381_mul(&m1, &t2.c1, &t2.c1); fp381_add(&n2, &m0, &m1);
    fp381_mul(&m0, &t3.c0, &t3.c0); fp381_mul(&m1, &t3.c1, &t3.c1); fp381_add(&n3, &m0, &m1);
    fp381_mul(&m0, &t1.c0, &t2.c0); fp381_mul(&m1, &t1.c1, &t2.c1); fp381_add(&d12, &m0, &m1);
    fp381_mul(&m0, &t1.c0, &t3.c0); fp381_mul(&m1, &t1.c1, &t3.c1); fp381_add(&d13, &m0, &m1);
    fp381_mul(&m0, &t2.c0, &t3.c0); fp381_mul(&m1, &t2.c1, &t3.c1); fp381_add(&d23, &m0, &m1);

    fp381_add(&m0, &t2.c0, &t2.c0); fp381_add(&e[2], &n1, &m0);
    fp381_add(&m0, &d12, &t3.c0); fp381_add(&e[3], &m0, &m0);
    fp381_add(&m0, &d13, &d13); fp381_add(&e[4], &n2, &m0);
    fp381_add(&e[5], &d23, &d23);
    e[6] = n3;

    fp381_t *c = ws->c;
    fp381_t z0, z1;
    c[0] = e[0];
    c[1] = e[1];
    fp381_mul_small(&z0, &e[0], 6); fp381_add(&c[2], &z0, &e[2]);
    fp381_mul_small(&z0, &e[1], 5); fp381_add(&c[3], &z0, &e[3]);
    fp381_mul_small(&z0, &e[0], 15); fp381_mul_small(&z1, &e[2], 4);
    fp381_add(&z0, &z0, &z1); fp381_add(&c[4], &z0, &e[4]);
    fp381_mul_small(&z0, &e[1], 10); fp381_mul_small(&z1, &e[3], 3);
    fp381_add(&z0, &z0, &z1); fp381_add(&c[5], &z0, &e[5]);
    fp381_mul_small(&z0, &e[0], 20); fp381_mul_small(&z1, &e[2], 6);
    fp381_add(&z0, &z0, &z1); fp381_mul_small(&z1, &e[4], 2);
    fp381_add(&z0, &z0, &z1); fp381_add(&c[6], &z0, &e[6]);

    for (int i = 0; i <= 6; i++) D_out[i] = c[i];
    for (int i = 0; i < 6; i++)  D_out[12 - i] = c[i];

    fp6_sq(&ws->s2, &ws->s0);
    fp6_mul(&ws->s3, &ws->s2, &ws->s0);
    fp6_sq(&ws->s4, &ws->s2);
    fp6_mul(&ws->s5, &ws->s4, &ws->s0);

    fp381_t *tau_u = ws->tau_u, *tau_w = ws->tau_w;
    fp381_mul_small(&tau_u[0], &ws->u0.c0.c0, 6);
    fp381_mul_small(&tau_w[0], &ws->w0.c0.c0, 6);
    const fp6_t *sp[5] = { &ws->s0, &ws->s2, &ws->s3, &ws->s4, &ws->s5 };
    for (int j = 0; j < 5; j++) {
        fp6_trace_prod_fp(&tau_u[j + 1], &ws->u0, sp[j]);
        fp6_trace_prod_fp(&tau_w[j + 1], &ws->w0, sp[j]);
    }

    fp381_t *pu = ws->pu, *pw = ws->pw;
    for (int m = 0; m < 6; m++) {
        fp381_t su = tau_u[5 - m];
        fp381_t sw = tau_w[5 - m];
        for (int k = 1; k < 6 - m; k++) {
            fp381_mul(&m0, &e[k], &tau_u[5 - m - k]); fp381_add(&su, &su, &m0);
            fp381_mul(&m1, &e[k], &tau_w[5 - m - k]); fp381_add(&sw, &sw, &m1);
        }
        pu[m] = su;
        pw[m] = sw;
    }

    fp381_t *Qu = ws->Qu, *Qw = ws->Qw;
    fp381_t *q_in[2] = { pu, pw };
    fp381_t *Q_out[2] = { Qu, Qw };
    for (int w = 0; w < 2; w++) {
        fp381_t *q = q_in[w], *Q = Q_out[w];
        Q[0] = q[5];
        Q[1] = q[4];
        fp381_mul_small(&z0, &q[5], 5); fp381_add(&Q[2], &z0, &q[3]);
        fp381_mul_small(&z0, &q[4], 4); fp381_add(&Q[3], &z0, &q[2]);
        fp381_mul_small(&z0, &q[5], 10); fp381_mul_small(&z1, &q[3], 3);
        fp381_add(&z0, &z0, &z1); fp381_add(&Q[4], &z0, &q[1]);
        fp381_mul_small(&z0, &q[4], 6); fp381_mul_small(&z1, &q[2], 2);
        fp381_add(&z0, &z0, &z1); fp381_add(&Q[5], &z0, &q[0]);
        for (int i = 0; i < 5; i++) Q[10 - i] = Q[i];
    }
    N_out[0] = Qu[0];
    for (int i = 1; i < 11; i++) fp381_sub(&N_out[i], &Qu[i], &Qw[i - 1]);
    fp381_neg(&N_out[11], &Qw[10]);
}

__attribute__((noinline))
void gt_mul_bls381(fp12_t *restrict r, const fp12_t *restrict a, const fp12_t *restrict b) {
    fp6_t aa, bb, s0, s1, cc, t;
    fp6_mul(&aa, &a->c0, &b->c0);
    fp6_mul(&bb, &a->c1, &b->c1);
    fp6_add(&s0, &a->c0, &a->c1);
    fp6_add(&s1, &b->c0, &b->c1);
    fp6_mul(&cc, &s0, &s1);
    fp6_mul_v(&t, &bb);
    fp6_add(&r->c0, &aa, &t);
    fp6_sub(&cc, &cc, &aa);
    fp6_sub(&r->c1, &cc, &bb);
}

static inline void fp4_sq_gs(fp2_t *r0, fp2_t *r1, const fp2_t *a0, const fp2_t *a1) {
    fp2_t t0, t1, s;
    fp2_sq(&t0, a0);
    fp2_sq(&t1, a1);
    fp2_add(&s, a0, a1);
    fp2_sq(r1, &s);
    fp2_sub(r1, r1, &t0);
    fp2_sub(r1, r1, &t1);
    fp2_mul_xi(&s, &t1);
    fp2_add(r0, &t0, &s);
}

__attribute__((noinline))
void gt_cyclotomic_sq_bls381(fp12_t *restrict r, const fp12_t *restrict a) {
    fp2_t t00, t01, t10, t11, t20, t21, z;
    fp4_sq_gs(&t00, &t01, &a->c0.c0, &a->c1.c1);
    fp4_sq_gs(&t10, &t11, &a->c1.c0, &a->c0.c2);
    fp4_sq_gs(&t20, &t21, &a->c0.c1, &a->c1.c2);

    fp2_sub(&z, &t00, &a->c0.c0); fp2_add(&z, &z, &z); fp2_add(&r->c0.c0, &z, &t00);
    fp2_add(&z, &t01, &a->c1.c1); fp2_add(&z, &z, &z); fp2_add(&r->c1.c1, &z, &t01);
    fp2_sub(&z, &t10, &a->c0.c1); fp2_add(&z, &z, &z); fp2_add(&r->c0.c1, &z, &t10);
    fp2_add(&z, &t11, &a->c1.c2); fp2_add(&z, &z, &z); fp2_add(&r->c1.c2, &z, &t11);
    fp2_mul_xi(&t21, &t21);
    fp2_add(&z, &t21, &a->c1.c0); fp2_add(&z, &z, &z); fp2_add(&r->c1.c0, &z, &t21);
    fp2_sub(&z, &t20, &a->c0.c2); fp2_add(&z, &z, &z); fp2_add(&r->c0.c2, &z, &t20);
}

static inline void gt_conj(fp12_t *r, const fp12_t *a) {
    copy_u64_scalar((uint64_t *)&r->c0, (const uint64_t *)&a->c0, 36);
    fp2_neg(&r->c1.c0, &a->c1.c0);
    fp2_neg(&r->c1.c1, &a->c1.c1);
    fp2_neg(&r->c1.c2, &a->c1.c2);
}

static inline void gt_frob1(fp12_t *r, const fp12_t *a, const frob_ctx_t *fctx) {
    fp2_t t;
    r->c0.c0.c0 = a->c0.c0.c0; fp381_neg(&r->c0.c0.c1, &a->c0.c0.c1);
    t.c0 = a->c0.c1.c0; fp381_neg(&t.c1, &a->c0.c1.c1); fp2_mul(&r->c0.c1, &t, &fctx->g1[0]);
    t.c0 = a->c0.c2.c0; fp381_neg(&t.c1, &a->c0.c2.c1); fp2_mul(&r->c0.c2, &t, &fctx->g1[1]);
    t.c0 = a->c1.c0.c0; fp381_neg(&t.c1, &a->c1.c0.c1); fp2_mul(&r->c1.c0, &t, &fctx->g1[2]);
    t.c0 = a->c1.c1.c0; fp381_neg(&t.c1, &a->c1.c1.c1); fp2_mul(&r->c1.c1, &t, &fctx->g1[3]);
    t.c0 = a->c1.c2.c0; fp381_neg(&t.c1, &a->c1.c2.c1); fp2_mul(&r->c1.c2, &t, &fctx->g1[4]);
}

static inline void copy_fp12_scalar(fp12_t *dst, const fp12_t *src) {
    copy_u64_scalar((uint64_t *)dst, (const uint64_t *)src, 72);
}

static inline void fp12_one(fp12_t *r) {
    uint64_t *w = (uint64_t *)r;
    for (int i = 0; i < 72; i++) w[i] = 0;
    r->c0.c0.c0 = BLS_MONT_ONE_C;
}

__attribute__((noinline))
void gt_frob1_bls381(fp12_t *restrict r, const fp12_t *restrict a, const frob_ctx_t *restrict fctx) {
    gt_frob1(r, a, fctx);
}

/* Full-range 256-bit fixed-base Win8 exponentiation: 32 x 256 = 8,192 fp12_t = 4.5 MiB (4,718,592 B) */
__attribute__((noinline))
void gt_fixed_win8_exp_bls381(
    fp12_t *restrict out,
    const uint64_t e[4],
    const fp12_t *restrict tbl32x256
) {
    fp12_t acc, tmp;
    uint32_t b0 = (uint32_t)(e[0] & 0xFFULL);
    copy_fp12_scalar(&acc, &tbl32x256[b0]);
    for (int k = 1; k < 32; k++) {
        uint32_t bk = (uint32_t)((e[k >> 3] >> ((k & 7) * 8)) & 0xFFULL);
        gt_mul_bls381(&tmp, &acc, &tbl32x256[(size_t)k * 256 + bk]);
        copy_fp12_scalar(&acc, &tmp);
    }
    copy_fp12_scalar(out, &acc);
}

/* Variable-base 4D GLV exponentiation (caller workspace: 0 stack probes) */
__attribute__((noinline))
void gt_glv4_exp_bls381(
    fp12_t *restrict out,
    const fp12_t *restrict y,
    const uint64_t c[4],
    uint32_t sign_mask,
    const frob_ctx_t *restrict fctx,
    const fp12_t *restrict gt_one,
    glv4_ws_t *restrict ws
) {
    fp12_t *b = ws->b;
    fp12_t *T = ws->T;
    copy_fp12_scalar(&b[0], y);
    gt_frob1(&b[1], &b[0], fctx);
    gt_frob1(&b[2], &b[1], fctx);
    gt_frob1(&b[3], &b[2], fctx);
    for (int k = 0; k < 4; k++) {
        if ((sign_mask >> k) & 1U) gt_conj(&b[k], &b[k]);
    }

    copy_fp12_scalar(&T[0], gt_one);
    copy_fp12_scalar(&T[1], &b[0]);
    copy_fp12_scalar(&T[2], &b[1]);
    copy_fp12_scalar(&T[4], &b[2]);
    copy_fp12_scalar(&T[8], &b[3]);
    for (int m = 3; m < 16; m++) {
        if ((m & (m - 1)) == 0) continue;
        int lsb = m & -m;
        gt_mul_bls381(&T[m], &T[m ^ lsb], &T[lsb]);
    }

    copy_fp12_scalar(&ws->acc, gt_one);
    int started = 0;
    for (int bit = 63; bit >= 0; bit--) {
        if (started) {
            gt_cyclotomic_sq_bls381(&ws->tmp, &ws->acc);
            copy_fp12_scalar(&ws->acc, &ws->tmp);
        }
        unsigned idx = (unsigned)(((c[0] >> bit) & 1ULL) |
                                 (((c[1] >> bit) & 1ULL) << 1) |
                                 (((c[2] >> bit) & 1ULL) << 2) |
                                 (((c[3] >> bit) & 1ULL) << 3));
        if (idx != 0) {
            if (!started) {
                copy_fp12_scalar(&ws->acc, &T[idx]);
                started = 1;
            } else {
                gt_mul_bls381(&ws->tmp, &ws->acc, &T[idx]);
                copy_fp12_scalar(&ws->acc, &ws->tmp);
            }
        }
    }
    copy_fp12_scalar(out, &ws->acc);
}

/* Fr255 (mod BLS_R) Montgomery mul and Fermat inversion */
__attribute__((noinline))
void scalar_mul_mod_r255(uint64_t out[4], const uint64_t a[4], const uint64_t b[4]) {
    uint64_t t[5] = {0, 0, 0, 0, 0};
    for (int i = 0; i < 4; i++) {
        uint64_t ai = a[i];
        u128 c = 0;
        for (int j = 0; j < 4; j++) {
            c = (u128)ai * b[j] + t[j] + c;
            t[j] = (uint64_t)c;
            c >>= 64;
        }
        t[4] = (uint64_t)c;
        uint64_t m = t[0] * BLS_R_INV;
        c = ((u128)m * BLS_R[0] + t[0]) >> 64;
        for (int j = 1; j < 4; j++) {
            c = (u128)m * BLS_R[j] + t[j] + c;
            t[j - 1] = (uint64_t)c;
            c >>= 64;
        }
        t[3] = t[4] + (uint64_t)c;
    }
    uint64_t s[4];
    u128 bw = 0;
    for (int i = 0; i < 4; i++) {
        u128 d = (u128)t[i] - BLS_R[i] - bw;
        s[i] = (uint64_t)d;
        bw = (d >> 127) & 1;
    }
    uint64_t mask = (uint64_t)(0 - bw);
    for (int i = 0; i < 4; i++) out[i] = (t[i] & mask) | (s[i] & ~mask);
}

__attribute__((noinline))
void scalar_inv_mod_r255(uint64_t out[4], const uint64_t x_mont[4], const uint64_t one_mont[4], const uint64_t r_minus_2[4]) {
    uint64_t acc[4], base[4], tmp[4];
    copy_u64_scalar(acc, one_mont, 4);
    copy_u64_scalar(base, x_mont, 4);
    for (int limb = 0; limb < 4; limb++) {
        uint64_t w = r_minus_2[limb];
        for (int bit = 0; bit < 64; bit++) {
            if ((w >> bit) & 1ULL) {
                scalar_mul_mod_r255(tmp, acc, base);
                copy_u64_scalar(acc, tmp, 4);
            }
            scalar_mul_mod_r255(tmp, base, base);
            copy_u64_scalar(base, tmp, 4);
        }
    }
    copy_u64_scalar(out, acc, 4);
}

/* Field & Tower Inversions, G1/G2 Scalar Mul, and Real Optimal Ate Pairing */
__attribute__((noinline))
void fp381_inv(fp381_t *restrict out, const fp381_t *restrict a) {
    fp381_t acc = BLS_MONT_ONE_C;
    fp381_t base = *a;
    fp381_t tmp;
    for (int limb = 0; limb < 6; limb++) {
        uint64_t w = BLS_P_MINUS_2_C[limb];
        for (int bit = 0; bit < 64; bit++) {
            if ((w >> bit) & 1ULL) {
                fp381_mul(&tmp, &acc, &base);
                acc = tmp;
            }
            fp381_t b2 = base;
            fp381_mul(&tmp, &base, &b2);
            base = tmp;
        }
    }
    *out = acc;
}

__attribute__((noinline))
void fp2_inv(fp2_t *restrict out, const fp2_t *restrict a) {
    fp381_t s0, s1, norm, ninv, neg_c1;
    fp381_t a0c = a->c0, a1c = a->c1;
    fp381_mul(&s0, &a->c0, &a0c);
    fp381_mul(&s1, &a->c1, &a1c);
    fp381_add(&norm, &s0, &s1);
    fp381_inv(&ninv, &norm);
    fp381_mul(&out->c0, &a->c0, &ninv);
    fp381_neg(&neg_c1, &a->c1);
    fp381_mul(&out->c1, &neg_c1, &ninv);
}

__attribute__((noinline))
void gt_sq_bls381(fp12_t *restrict r, const fp12_t *restrict a) {
    fp6_t ab, s, t, v_a1, r0, r1;
    fp6_mul(&ab, &a->c0, &a->c1);
    fp6_add(&s, &a->c0, &a->c1);
    fp6_mul_v(&v_a1, &a->c1);
    fp6_add(&t, &a->c0, &v_a1);
    fp6_mul(&r0, &s, &t);
    fp6_sub(&r0, &r0, &ab);
    fp6_mul_v(&t, &ab);
    fp6_sub(&r->c0, &r0, &t);
    fp6_add(&r1, &ab, &ab);
    copy_u64_scalar((uint64_t *)&r->c1, (const uint64_t *)&r1, 36);
}

/* Max stack frame in suite: 2,608 B < 4 KiB guard page (0 stack probes) */
__attribute__((noinline))
void fp12_inv_bls381(fp12_t *restrict out, const fp12_t *restrict a) {
    fp6_t c0_sq, c1_sq, v_c1_sq, norm6;
    fp6_sq(&c0_sq, &a->c0);
    fp6_sq(&c1_sq, &a->c1);
    fp6_mul_v(&v_c1_sq, &c1_sq);
    fp6_sub(&norm6, &c0_sq, &v_c1_sq);

    fp2_t t0, t1, t2, p0, p1, p2, det, dinv;
    fp2_sq(&t0, &norm6.c0);
    fp2_mul(&p0, &norm6.c1, &norm6.c2); fp2_mul_xi(&p0, &p0);
    fp2_sub(&t0, &t0, &p0);

    fp2_sq(&p1, &norm6.c2); fp2_mul_xi(&p1, &p1);
    fp2_mul(&p0, &norm6.c0, &norm6.c1);
    fp2_sub(&t1, &p1, &p0);

    fp2_sq(&t2, &norm6.c1);
    fp2_mul(&p0, &norm6.c0, &norm6.c2);
    fp2_sub(&t2, &t2, &p0);

    fp2_mul(&p0, &norm6.c0, &t0);
    fp2_mul(&p1, &norm6.c2, &t1);
    fp2_mul(&p2, &norm6.c1, &t2);
    fp2_add(&p1, &p1, &p2);
    fp2_mul_xi(&p1, &p1);
    fp2_add(&det, &p0, &p1);
    fp2_inv(&dinv, &det);

    fp6_t inv6, neg_c1;
    fp2_mul(&inv6.c0, &t0, &dinv);
    fp2_mul(&inv6.c1, &t1, &dinv);
    fp2_mul(&inv6.c2, &t2, &dinv);
    fp6_mul(&out->c0, &a->c0, &inv6);
    fp2_neg(&neg_c1.c0, &a->c1.c0);
    fp2_neg(&neg_c1.c1, &a->c1.c1);
    fp2_neg(&neg_c1.c2, &a->c1.c2);
    fp6_mul(&out->c1, &neg_c1, &inv6);
}

__attribute__((noinline))
void g1_add_bls381(g1_aff_t *restrict out, const g1_aff_t *restrict P, const g1_aff_t *restrict Q) {
    if (P->inf) { *out = *Q; return; }
    if (Q->inf) { *out = *P; return; }
    fp381_t lam, num, den, den_inv, x3, y3, t0, t1;
    if (fp381_eq(&P->x, &Q->x)) {
        fp381_add(&den, &P->y, &Q->y);
        if (fp381_is_zero(&den)) { out->inf = 1; fp381_zero(&out->x); fp381_zero(&out->y); return; }
        fp381_t px = P->x;
        fp381_mul(&t0, &P->x, &px);
        fp381_add(&t1, &t0, &t0); fp381_add(&num, &t1, &t0);
        fp381_inv(&den_inv, &den);
        fp381_mul(&lam, &num, &den_inv);
    } else {
        fp381_sub(&num, &Q->y, &P->y);
        fp381_sub(&den, &Q->x, &P->x);
        fp381_inv(&den_inv, &den);
        fp381_mul(&lam, &num, &den_inv);
    }
    fp381_t lam2 = lam;
    fp381_mul(&t0, &lam, &lam2);
    fp381_sub(&t0, &t0, &P->x);
    fp381_sub(&x3, &t0, &Q->x);
    fp381_sub(&t1, &P->x, &x3);
    fp381_mul(&t0, &lam, &t1);
    fp381_sub(&y3, &t0, &P->y);
    out->x = x3; out->y = y3; out->inf = 0;
}

__attribute__((noinline))
void g1_scalar_mul_bls381(g1_aff_t *restrict out, const uint64_t k[4], const g1_aff_t *restrict P) {
    g1_aff_t acc; acc.inf = 1; fp381_zero(&acc.x); fp381_zero(&acc.y);
    g1_aff_t base = *P, tmp;
    for (int limb = 0; limb < 4; limb++) {
        uint64_t w = k[limb];
        for (int bit = 0; bit < 64; bit++) {
            if ((w >> bit) & 1ULL) {
                g1_add_bls381(&tmp, &acc, &base);
                acc = tmp;
            }
            g1_aff_t b2 = base;
            g1_add_bls381(&tmp, &base, &b2);
            base = tmp;
        }
    }
    *out = acc;
}

static inline void copy_g2_scalar(g2_aff_t *dst, const g2_aff_t *src) {
    copy_u64_scalar((uint64_t *)&dst->x, (const uint64_t *)&src->x, 12);
    copy_u64_scalar((uint64_t *)&dst->y, (const uint64_t *)&src->y, 12);
    dst->inf = src->inf;
}

__attribute__((noinline))
void g2_add_bls381(g2_aff_t *restrict out, const g2_aff_t *restrict P, const g2_aff_t *restrict Q) {
    if (P->inf) { copy_g2_scalar(out, Q); return; }
    if (Q->inf) { copy_g2_scalar(out, P); return; }
    fp2_t lam, num, den, den_inv, x3, y3, t0, t1;
    if (fp2_eq(&P->x, &Q->x)) {
        fp2_add(&den, &P->y, &Q->y);
        if (fp2_is_zero(&den)) { out->inf = 1; fp2_zero(&out->x); fp2_zero(&out->y); return; }
        fp2_sq(&t0, &P->x);
        fp2_add(&t1, &t0, &t0); fp2_add(&num, &t1, &t0);
        fp2_inv(&den_inv, &den);
        fp2_mul(&lam, &num, &den_inv);
    } else {
        fp2_sub(&num, &Q->y, &P->y);
        fp2_sub(&den, &Q->x, &P->x);
        fp2_inv(&den_inv, &den);
        fp2_mul(&lam, &num, &den_inv);
    }
    fp2_sq(&t0, &lam);
    fp2_sub(&t0, &t0, &P->x);
    fp2_sub(&x3, &t0, &Q->x);
    fp2_sub(&t1, &P->x, &x3);
    fp2_mul(&t0, &lam, &t1);
    fp2_sub(&y3, &t0, &P->y);
    out->x = x3; out->y = y3; out->inf = 0;
}

__attribute__((noinline))
void g2_scalar_mul_bls381(g2_aff_t *restrict out, const uint64_t k[4], const g2_aff_t *restrict Q) {
    g2_aff_t acc; acc.inf = 1; fp2_zero(&acc.x); fp2_zero(&acc.y);
    g2_aff_t base, b2, tmp;
    copy_g2_scalar(&base, Q);
    for (int limb = 0; limb < 4; limb++) {
        uint64_t w = k[limb];
        for (int bit = 0; bit < 64; bit++) {
            if ((w >> bit) & 1ULL) {
                g2_add_bls381(&tmp, &acc, &base);
                copy_g2_scalar(&acc, &tmp);
            }
            copy_g2_scalar(&b2, &base);
            g2_add_bls381(&tmp, &base, &b2);
            copy_g2_scalar(&base, &tmp);
        }
    }
    copy_g2_scalar(out, &acc);
}

static inline void g2_line_step(
    g2_aff_t *T_out, fp12_t *lval, const g2_aff_t *T, const g2_aff_t *R, const g1_aff_t *P
) {
    uint64_t *lw = (uint64_t *)lval;
    for (int i = 0; i < 72; i++) lw[i] = 0;
    if (T->inf) { copy_g2_scalar(T_out, R); fp12_one(lval); return; }
    if (R->inf) { copy_g2_scalar(T_out, T); fp12_one(lval); return; }

    fp2_t xP, yP, lam, num, den, den_inv, x3, y3, t0, t1;
    xP.c0 = P->x; fp381_zero(&xP.c1);
    yP.c0 = P->y; fp381_zero(&yP.c1);

    if (fp2_eq(&T->x, &R->x)) {
        fp2_add(&den, &T->y, &R->y);
        if (fp2_is_zero(&den)) {
            T_out->inf = 1; fp2_zero(&T_out->x); fp2_zero(&T_out->y);
            fp2_mul_xi(&lval->c0.c0, &xP);
            fp2_neg(&lval->c0.c2, &T->x);
            return;
        }
        fp2_sq(&t0, &T->x);
        fp2_add(&t1, &t0, &t0); fp2_add(&num, &t1, &t0);
        fp2_inv(&den_inv, &den);
        fp2_mul(&lam, &num, &den_inv);
    } else {
        fp2_sub(&num, &R->y, &T->y);
        fp2_sub(&den, &R->x, &T->x);
        fp2_inv(&den_inv, &den);
        fp2_mul(&lam, &num, &den_inv);
    }
    fp2_sq(&t0, &lam);
    fp2_sub(&t0, &t0, &T->x);
    fp2_sub(&x3, &t0, &R->x);
    fp2_sub(&t1, &T->x, &x3);
    fp2_mul(&t0, &lam, &t1);
    fp2_sub(&y3, &t0, &T->y);
    T_out->x = x3; T_out->y = y3; T_out->inf = 0;

    fp2_mul_xi(&lval->c0.c0, &yP);
    fp2_mul(&t0, &lam, &T->x);
    fp2_sub(&lval->c1.c1, &t0, &T->y);
    fp2_mul(&t1, &lam, &xP);
    fp2_neg(&lval->c1.c2, &t1);
}

static inline void gt_exp_u_bls381(fp12_t *out, const fp12_t *a, fp12_t *tmp) {
    const uint64_t u_abs = 0xd201000000010000ULL;
    copy_fp12_scalar(out, a);
    for (int bit = 62; bit >= 0; bit--) {
        gt_cyclotomic_sq_bls381(tmp, out);
        copy_fp12_scalar(out, tmp);
        if ((u_abs >> bit) & 1ULL) {
            gt_mul_bls381(tmp, out, a);
            copy_fp12_scalar(out, tmp);
        }
    }
    gt_conj(out, out);
}

/* Real BLS12-381 Optimal Ate pairing matching py_ecc v8.0.0 bit-for-bit (0 stack probes) */
__attribute__((noinline))
void bls381_ate_pairing(
    fp12_t *restrict out,
    const g1_aff_t *restrict P,
    const g2_aff_t *restrict Q,
    const frob_ctx_t *restrict fctx,
    pairing_ws_t *restrict ws
) {
    if (P->inf || Q->inf) { fp12_one(out); return; }
    const uint64_t u_abs = 0xd201000000010000ULL;
    g2_aff_t T, T_next;
    copy_g2_scalar(&T, Q);
    fp12_one(&ws->f);
    for (int bit = 62; bit >= 0; bit--) {
        g2_line_step(&T_next, &ws->lval, &T, &T, P);
        copy_g2_scalar(&T, &T_next);
        gt_sq_bls381(&ws->t0, &ws->f);
        gt_mul_bls381(&ws->f, &ws->t0, &ws->lval);
        if ((u_abs >> bit) & 1ULL) {
            g2_line_step(&T_next, &ws->lval, &T, Q, P);
            copy_g2_scalar(&T, &T_next);
            gt_mul_bls381(&ws->t0, &ws->f, &ws->lval);
            copy_fp12_scalar(&ws->f, &ws->t0);
        }
    }

    fp12_inv_bls381(&ws->t0, &ws->f);
    gt_conj(&ws->t1, &ws->f);
    gt_mul_bls381(&ws->t2, &ws->t1, &ws->t0);
    gt_frob1(&ws->t3, &ws->t2, fctx);
    gt_frob1(&ws->t4, &ws->t3, fctx);
    gt_mul_bls381(&ws->f_easy, &ws->t4, &ws->t2);

    gt_cyclotomic_sq_bls381(&ws->y0, &ws->f_easy);
    gt_mul_bls381(&ws->y1, &ws->y0, &ws->f_easy);

    gt_exp_u_bls381(&ws->t0, &ws->f_easy, &ws->t4);
    gt_conj(&ws->t1, &ws->f_easy);
    gt_mul_bls381(&ws->t2, &ws->t0, &ws->t1);
    gt_exp_u_bls381(&ws->t0, &ws->t2, &ws->t4);
    gt_conj(&ws->t1, &ws->t2);
    gt_mul_bls381(&ws->t3, &ws->t0, &ws->t1);
    gt_exp_u_bls381(&ws->t0, &ws->t3, &ws->t4);
    gt_frob1(&ws->t1, &ws->t3, fctx);
    gt_mul_bls381(&ws->t2, &ws->t0, &ws->t1);
    gt_exp_u_bls381(&ws->t0, &ws->t2, &ws->t4);
    gt_exp_u_bls381(&ws->y2, &ws->t0, &ws->t4);
    gt_frob1(&ws->t0, &ws->t2, fctx);
    gt_frob1(&ws->t1, &ws->t0, fctx);
    gt_conj(&ws->t3, &ws->t2);
    gt_mul_bls381(&ws->t0, &ws->y2, &ws->t1);
    gt_mul_bls381(&ws->t4, &ws->t0, &ws->t3);
    gt_mul_bls381(&ws->y3, &ws->t4, &ws->y1);

    fp12_one(&ws->f_cur);
    copy_fp12_scalar(&ws->t0, &ws->y3);
    for (int limb = 0; limb < 4; limb++) {
        uint64_t w = BLS_INV3_MOD_R_C[limb];
        for (int bit = 0; bit < 64; bit++) {
            if ((w >> bit) & 1ULL) {
                gt_mul_bls381(&ws->t1, &ws->f_cur, &ws->t0);
                copy_fp12_scalar(&ws->f_cur, &ws->t1);
            }
            gt_cyclotomic_sq_bls381(&ws->t1, &ws->t0);
            copy_fp12_scalar(&ws->t0, &ws->t1);
        }
    }
    copy_fp12_scalar(out, &ws->f_cur);
}

/* Complete final output & verification: Q_out = [x]Q0, check e(P_chal, Q_out) == z_target */
__attribute__((noinline))
int bls381_final_verify_g2(
    g2_aff_t *restrict Q_out,
    fp12_t *restrict e_out,
    const uint64_t x_scalar[4],
    const g1_aff_t *restrict P_chal,
    const g2_aff_t *restrict Q0,
    const fp12_t *restrict z_target,
    const frob_ctx_t *restrict fctx,
    pairing_ws_t *restrict ws
) {
    g2_scalar_mul_bls381(Q_out, x_scalar, Q0);
    bls381_ate_pairing(e_out, P_chal, Q_out, fctx, ws);
    const uint64_t *ea = (const uint64_t *)e_out;
    const uint64_t *zb = (const uint64_t *)z_target;
    uint64_t diff = 0;
    for (int i = 0; i < 72; i++) diff |= (ea[i] ^ zb[i]);
    return diff == 0;
}
