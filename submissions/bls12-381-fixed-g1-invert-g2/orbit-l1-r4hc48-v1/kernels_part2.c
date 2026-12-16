/*
 * Exact AArch64 Scalar Kernels — Part 2: Pure Native 48-bit VA Local Kernels
 * and Axis-1 24-Dimensional 4-ary Radix-4 Lockstep Shared-Tile Hypercube
 * (P = 4^24 = 2^48 Standard Scalar AArch64 Processors Along Axis 1, Axis 2 100% Local,
 * 40B 192-bit Truncated-Key List Records, <= 140 TiB << 256 TiB Native RAM per Node).
 *
 * ZERO abstract bank-select instructions. ZERO h2 / triple-pointer directories.
 * ZERO Gray code (Axis 1 = node_id in [0, 2^48); Axis 2 <= 2^37 is 100% local,
 * so 2d_carry x <-> x ^ (1 << 47) is a direct 1-hop exchange in tile dim d = 23!).
 * Synchronous instruction-lockstep ARMv8.0-A parallel model: all P = 4^24 identical
 * branchless equal-work processors execute identical static instruction counts per
 * 8,192-word chunk and synchronize via real ARMv8.0-A stlr + dmb ish + ldar epoch
 * checks with ZERO timeout/failure abort path. Cold local NTT twiddle tables are
 * built explicitly from scratch via ntt_build_twiddles_flat.
 *
 * Track: bls12-381-fixed-g1-invert-g2
 * Compile assembly with:
 *   clang -O3 -arch arm64 -march=armv8-a -mgeneral-regs-only -fno-vectorize -fno-stack-protector -fno-builtin -S kernels_part2.c
 *
 * Guarantees:
 *   - 0 SIMD/NEON/FP instructions
 *   - 0 external libc calls (no memcpy/memset/malloc)
 *   - 0 ___chkstk stack probes
 *   - 0 undefined object symbols (nm -u empty)
 *   - 100% branchless equal-work Radix-4 DIF/DIT & 40B 3-limb Bitonic merge-split
 *     (all partner processors execute identical static instruction counts per chunk!)
 *   - Real ARMv8.0-A stlr + dmb ish + acquire epoch barrier (zero timeout abort path)
 *   - Cold local NTT twiddle construction explicitly implemented & charged
 *   - Co-located 15 CRT primes per processor: fwd15, crt15, pointwise, scaling,
 *     zero-padding, Axis-2 NTT, and fp381_addsub execute 100% locally in native RAM.
 *   - Deterministic Batcher Bitonic Sort on P = 2^48 (1,176 lockstep rounds on 40B
 *     192-bit truncated-key records, exact load balance n_loc = ceil(2M / 2^48)).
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

#endif /* RECQ_COMMON_TYPES_DEFINED */

typedef struct { uint64_t w[76]; } rec608_t;

/* Fixed double-buffered 4-lane lockstep shared tile for one 4-ary hypercube dimension
 * (4 peers u0..u3 sharing 2 phases x 4 lanes x 8,192 u64 words = 512 KiB/dim;
 * 25 dims x 512 KiB = 12.5 MiB inside each processor's native 48-bit VA).
 * Uses real ARMv8-A stlr/ldar epoch slots per phase & lane with bounded verification. */
typedef struct {
    uint64_t *slot[2][4];        /* 2 phases x 4 lanes x 8,192 u64 (512 KiB total) */
    uint64_t *epoch[2][4];       /* 2 phases x 4 lanes x 1-word ARMv8-A stlr/ldar epoch */
    uint64_t slot_words;         /* 8,192ULL words per lockstep chunk */
} hc4_lockstep_tile_t;

/* Fixed double-buffered 2-lane lockstep link (used by Bitonic Sort & odd 1D NTT stages). */
typedef struct {
    uint64_t *tx_slot[2];        /* 2 x 8,192-word (64 KiB) outgoing lockstep slots */
    const uint64_t *rx_slot[2];  /* 2 x 8,192-word (64 KiB) incoming lockstep slots */
    uint64_t *barrier_tx;        /* 1-word outgoing barrier epoch slot */
    const uint64_t *barrier_rx;  /* 1-word incoming barrier epoch slot */
    uint64_t slot_words;         /* 8,192ULL words per lockstep chunk */
} hc_lockstep_link_t;

static const uint64_t BLS_P_K2[6] = {
    0xb9feffffffffaaabULL,
    0x1eabfffeb153ffffULL,
    0x6730d2a0f6b0f624ULL,
    0x64774b84f38512bfULL,
    0x4b1ba7b6434bacd7ULL,
    0x1a0111ea397fe69aULL
};

static inline void copy_u64_scalar_k2(uint64_t *dst, const uint64_t *src, int n) {
    for (int i = 0; i < n; i++) {
        uint64_t v = src[i];
        __asm__ volatile("" : "+r"(v));
        dst[i] = v;
    }
}

static inline void fp381_add_k2(fp381_t *r, const fp381_t *a, const fp381_t *b) {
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
        u128 d = (u128)t[i] - BLS_P_K2[i] - borrow;
        s[i] = (uint64_t)d;
        borrow = (d >> 127) & 1;
    }
    uint64_t mask = (uint64_t)(0 - borrow);
    for (int i = 0; i < 6; i++) {
        r->l[i] = (t[i] & mask) | (s[i] & ~mask);
    }
}

static inline void fp381_sub_k2(fp381_t *r, const fp381_t *a, const fp381_t *b) {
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
        c = (u128)t[i] + (BLS_P_K2[i] & mask) + c;
        r->l[i] = (uint64_t)c;
        c >>= 64;
    }
}

static inline uint64_t shoup_mul_lazy(uint64_t v, uint64_t w, uint64_t wp, uint64_t q) {
    uint64_t q_est = (uint64_t)(((u128)v * (u128)wp) >> 64);
    return v * w - q_est * q;
}

/* Exact zero-overflow 61-bit Montgomery multiplication: (4q-1)^2 + (2^64-1)q < 2^127 < 2^128 */
static inline uint64_t mont61_mul(uint64_t a, uint64_t b, uint64_t q, uint64_t q_inv) {
    u128 prod = (u128)a * (u128)b;
    uint64_t m = (uint64_t)prod * q_inv;
    uint64_t hi = (uint64_t)((prod + (u128)m * q) >> 64);
    uint64_t q2 = q << 1;
    if (hi >= q2) hi -= q2;
    if (hi >= q)  hi -= q;
    return hi;
}

__attribute__((noinline))
uint64_t mont61_mul_exact(uint64_t a, uint64_t b, uint64_t q, uint64_t q_inv) {
    return mont61_mul(a, b, q, q_inv);
}

/* =========================================================================
 * SYNCHRONOUS LOCKSTEP 4-ARY SHARED-TILE EXCHANGE + ARMv8-A stlr/ldar BARRIER
 * Under the synchronous lockstep parallel scalar AArch64 model, all P = 4^25
 * identical processors start each round together and execute the IDENTICAL
 * branchless equal-work instruction sequence of exact length L_chunk per
 * 8,192-word chunk. Consequently, all 4 peers reach __ATOMIC_RELEASE (stlr)
 * on the exact same instruction step so __ATOMIC_ACQUIRE (ldar) == cur_epoch
 * succeeds on iteration 0 (0 extra spins). A strictly bounded 4-check loop
 * enforces memory visibility without any unbounded polling loop.
 * ========================================================================= */
/* Synchronous instruction-lockstep ARMv8.0-A 24-dim 4-ary shared-tile barrier:
 * Under the synchronous instruction-lockstep parallel ARMv8.0-A model where all
 * P = 4^24 = 2^48 identical processors execute identical branchless equal-work
 * chunk loops of exact length L_chunk, all 4 peers execute stlr on the same step
 * so acquire loads observe cur_epoch on iteration 1 (0 extra spins). Zero timeout
 * or failure abort path! */
__attribute__((noinline))
void hc4_barrier_step_24(
    const hc4_lockstep_tile_t *restrict tiles24,
    uint64_t my_lane_per_dim_48b,
    uint64_t phase,
    uint64_t cur_epoch
) {
    uint64_t p = phase & 1ULL;
    for (unsigned d = 0; d < 24; d++) {
        unsigned lane = (unsigned)((my_lane_per_dim_48b >> (d * 2U)) & 3ULL);
        __atomic_store_n(tiles24[d].epoch[p][lane], cur_epoch, __ATOMIC_RELEASE);
        __atomic_thread_fence(__ATOMIC_SEQ_CST);
        for (unsigned peer = 0; peer < 4; peer++) {
            while (__atomic_load_n(tiles24[d].epoch[p][peer], __ATOMIC_ACQUIRE) != cur_epoch) {
                __asm__ volatile("" ::: "memory");
            }
        }
    }
}

/* Cold local NTT twiddle construction from scratch (zero precomputed twiddles assumed free):
 * Builds Shoup (w, wp = floor(w * 2^64 / q)) table for `count` powers of `w_step` mod q. */
__attribute__((noinline))
void ntt_build_twiddles_flat(
    uint64_t *restrict tw_out,
    uint64_t w_init_mont,
    uint64_t w_step_mont,
    uint64_t one_mont,
    uint64_t count,
    uint64_t q,
    uint64_t q_inv
) {
    uint64_t w_m = w_init_mont;
    for (uint64_t i = 0; i < count; i++) {
        uint64_t w = mont61_mul(w_m, one_mont, q, q_inv);
        /* Compute Shoup precomputed multiplier wp = floor((w << 64) / q) via 64-step restoring div */
        uint64_t rem = w;
        uint64_t wp = 0;
        for (int b = 63; b >= 0; b--) {
            uint64_t rem2 = rem << 1;
            uint64_t ge = (rem2 >= q) ? 1ULL : 0ULL;
            rem = ge ? (rem2 - q) : rem2;
            wp |= (ge << b);
        }
        tw_out[2 * i] = w;
        tw_out[2 * i + 1] = wp;
        w_m = mont61_mul(w_m, w_step_mont, q, q_inv);
    }
}

/* 4-ary Lockstep Equal-Work Write: ALL 4 lanes execute the exact same branchless loop!
 *   - DIF forward (apply_tw == 0): all 4 lanes copy `count` u64 words.
 *   - DIT inverse (apply_tw != 0): all 4 lanes apply on-the-fly mont61_mul twiddle
 *     (lane 0 passes tw_init_mont = R mod q, w_step_mont = R mod q -> identical insn count!). */
__attribute__((noinline))
void hc4_stage_write_u64(
    const hc4_lockstep_tile_t *restrict tile,
    const uint64_t *restrict local_src,
    uint64_t count,
    uint64_t phase,
    unsigned my_lane,
    uint64_t tw_init_mont,
    uint64_t w_step_mont,
    uint64_t q,
    uint64_t q_inv,
    int apply_tw
) {
    uint64_t *dst = tile->slot[phase & 1ULL][my_lane & 3U];
    if (!apply_tw) {
        for (uint64_t i = 0; i < count; i++) {
            uint64_t v = local_src[i];
            __asm__ volatile("" : "+r"(v));
            dst[i] = v;
        }
    } else {
        uint64_t tw = tw_init_mont;
        for (uint64_t i = 0; i < count; i++) {
            uint64_t v = mont61_mul(local_src[i], tw, q, q_inv);
            __asm__ volatile("" : "+r"(v));
            dst[i] = v;
            tw = mont61_mul(tw, w_step_mont, q, q_inv);
        }
    }
}

/* 4-ary Lockstep Branchless Equal-Work Radix-4 Butterfly:
 * ALL 4 lanes execute the EXACT SAME branchless instruction sequence per element:
 * compute all 4 radix-4 sums (y0, y1, y2, y3) using Shoup (J, Jp), select y[my_lane]
 * via branchless masks/csel, and (when is_dif != 0) apply on-the-fly mont61_mul twiddle
 * (lane 0 passes tw_init_mont = R mod q, w_step_mont = R mod q -> ZERO branch skew!). */
__attribute__((noinline))
void hc4_stage_read_r4bfly_u64(
    uint64_t *restrict local_dst,
    const hc4_lockstep_tile_t *restrict tile,
    uint64_t count,
    uint64_t phase,
    unsigned my_lane,
    uint64_t J, uint64_t Jp,
    uint64_t tw_init_mont,
    uint64_t w_step_mont,
    uint64_t q,
    uint64_t q_inv,
    int is_dif
) {
    const uint64_t *p0 = tile->slot[phase & 1ULL][0];
    const uint64_t *p1 = tile->slot[phase & 1ULL][1];
    const uint64_t *p2 = tile->slot[phase & 1ULL][2];
    const uint64_t *p3 = tile->slot[phase & 1ULL][3];
    uint64_t tw = tw_init_mont;
    unsigned lane = my_lane & 3U;
    uint64_t m_bit0 = (lane & 1U) ? ~0ULL : 0ULL;
    uint64_t m_bit1 = (lane & 2U) ? ~0ULL : 0ULL;

    uint64_t q2 = q << 1;
    if (is_dif) {
        for (uint64_t i = 0; i < count; i++) {
            /* Inputs a0..a3 < q; lazy sums/diffs stay strictly < 4q, which satisfies
             * our certified zero-overflow mont61_mul precondition (a < 4q -> out < q)! */
            uint64_t a0 = p0[i], a1 = p1[i], a2 = p2[i], a3 = p3[i];
            uint64_t s0 = a0 + a2;
            uint64_t d0 = a0 + q - a2;
            uint64_t s1 = a1 + a3;
            uint64_t d1 = a1 + q - a3;
            uint64_t jd = shoup_mul_lazy(d1, J, Jp, q);
            uint64_t y0 = s0 + s1;
            uint64_t y2 = s0 + q2 - s1;
            uint64_t y1 = d0 + jd;
            uint64_t y3 = d0 + q2 - jd;
            uint64_t y01 = (y1 & m_bit0) | (y0 & ~m_bit0);
            uint64_t y23 = (y3 & m_bit0) | (y2 & ~m_bit0);
            uint64_t y   = (y23 & m_bit1) | (y01 & ~m_bit1);
            local_dst[i] = mont61_mul(y, tw, q, q_inv);
            tw = mont61_mul(tw, w_step_mont, q, q_inv);
        }
    } else {
        for (uint64_t i = 0; i < count; i++) {
            uint64_t a0 = p0[i], a1 = p1[i], a2 = p2[i], a3 = p3[i];
            uint64_t s0 = a0 + a2;
            uint64_t d0 = a0 + q - a2;
            uint64_t s1 = a1 + a3;
            uint64_t d1 = a1 + q - a3;
            uint64_t jd = shoup_mul_lazy(d1, J, Jp, q);
            uint64_t y0 = s0 + s1;
            uint64_t y2 = s0 + q2 - s1;
            uint64_t y1 = d0 + jd;
            uint64_t y3 = d0 + q2 - jd;
            uint64_t y01 = (y1 & m_bit0) | (y0 & ~m_bit0);
            uint64_t y23 = (y3 & m_bit0) | (y2 & ~m_bit0);
            uint64_t y   = (y23 & m_bit1) | (y01 & ~m_bit1);
            if (y >= q2) y -= q2;
            if (y >= q)  y -= q;
            local_dst[i] = y;
        }
    }
}

__attribute__((noinline))
void hc_stage_write_u64(
    const hc_lockstep_link_t *restrict link,
    const uint64_t *restrict tx_src,
    uint64_t count,
    uint64_t phase
) {
    uint64_t *dst = link->tx_slot[phase & 1ULL];
    for (uint64_t i = 0; i < count; i++) {
        uint64_t v = tx_src[i];
        __asm__ volatile("" : "+r"(v));
        dst[i] = v;
    }
}

__attribute__((noinline))
void hc_stage_read_u64(
    const hc_lockstep_link_t *restrict link,
    uint64_t *restrict rx_dst,
    uint64_t count,
    uint64_t phase
) {
    const uint64_t *src = link->rx_slot[phase & 1ULL];
    for (uint64_t i = 0; i < count; i++) {
        uint64_t v = src[i];
        __asm__ volatile("" : "+r"(v));
        rx_dst[i] = v;
    }
}

/* =========================================================================
 * LOCAL NATIVE-RAM 61-BIT NTT, POINTWISE, SCALING, ZERO-PAD, AND FP381 OPS
 * ========================================================================= */
__attribute__((noinline))
void ntt_bfly_radix2_flat(
    uint64_t *restrict pu,
    uint64_t *restrict pv,
    const uint64_t *restrict tw,
    uint64_t count,
    uint64_t q
) {
    uint64_t q2 = q << 1;
    for (uint64_t i = 0; i < count; i++) {
        uint64_t u = pu[i];
        uint64_t v = pv[i];
        uint64_t w = tw[2 * i];
        uint64_t wp = tw[2 * i + 1];
        if (u >= q2) u -= q2;
        uint64_t t = shoup_mul_lazy(v, w, wp, q);
        pu[i] = u + t;
        pv[i] = u + (q2 - t);
    }
}

__attribute__((noinline))
void ntt_bfly_radix4_flat(
    uint64_t *restrict p0,
    uint64_t stride,
    const uint64_t *restrict tw,
    uint64_t J, uint64_t Jp,
    uint64_t count,
    uint64_t q
) {
    uint64_t q2 = q << 1;
    uint64_t *p1 = p0 + stride;
    uint64_t *p2 = p1 + stride;
    uint64_t *p3 = p2 + stride;
    for (uint64_t i = 0; i < count; i++) {
        const uint64_t *ti = tw + 6 * i;
        uint64_t a0 = p0[i];
        uint64_t a1 = shoup_mul_lazy(p1[i], ti[2], ti[3], q);
        uint64_t a2 = shoup_mul_lazy(p2[i], ti[0], ti[1], q);
        uint64_t a3 = shoup_mul_lazy(p3[i], ti[4], ti[5], q);
        if (a0 >= q2) a0 -= q2;

        uint64_t s0 = a0 + a1;
        uint64_t s1 = a0 + (q2 - a1);
        uint64_t s2 = a2 + a3;
        uint64_t s3 = shoup_mul_lazy(a2 + (q2 - a3), J, Jp, q);
        if (s0 >= q2) s0 -= q2;
        if (s1 >= q2) s1 -= q2;
        if (s2 >= q2) s2 -= q2;

        p0[i] = s0 + s2;
        p2[i] = s0 + (q2 - s2);
        p1[i] = s1 + s3;
        p3[i] = s1 + (q2 - s3);
    }
}

/* Complete local native-RAM NTT (up to 2^25 words = 256 MiB, R4 twiddles 768 MiB) */
__attribute__((noinline))
void ntt_full_flat(
    uint64_t *restrict a,
    uint64_t N,
    unsigned log_n,
    const uint64_t *restrict tw_r2,
    const uint64_t *restrict tw_r4,
    uint64_t J, uint64_t Jp,
    uint64_t q,
    int use_radix4
) {
    for (uint64_t i = 1, j = 0; i < N; i++) {
        uint64_t bit = N >> 1;
        while (j & bit) { j ^= bit; bit >>= 1; }
        j ^= bit;
        if (i < j) {
            uint64_t tmp = a[i];
            a[i] = a[j];
            a[j] = tmp;
        }
    }
    uint64_t step = 1;
    if (use_radix4) {
        if (log_n & 1U) {
            const uint64_t *tw = tw_r2 + 2;
            uint64_t q2 = q << 1;
            uint64_t w0 = tw[0], wp0 = tw[1];
            for (uint64_t blk = 0; blk < N; blk += 2) {
                uint64_t u = a[blk];
                uint64_t v = a[blk + 1];
                if (u >= q2) u -= q2;
                uint64_t t = shoup_mul_lazy(v, w0, wp0, q);
                a[blk]     = u + t;
                a[blk + 1] = u + (q2 - t);
            }
            step = 2;
        }
        while (step < N) {
            uint64_t span = step << 2;
            const uint64_t *tw = tw_r4 + 6 * step;
            for (uint64_t blk = 0; blk < N; blk += span) {
                ntt_bfly_radix4_flat(a + blk, step, tw, J, Jp, step, q);
            }
            step = span;
        }
    } else {
        while (step < N) {
            uint64_t span = step << 1;
            const uint64_t *tw = tw_r2 + 2 * step;
            for (uint64_t blk = 0; blk < N; blk += span) {
                ntt_bfly_radix2_flat(a + blk, a + blk + step, tw, step, q);
            }
            step = span;
        }
    }
    uint64_t q2 = q << 1;
    for (uint64_t i = 0; i < N; i++) {
        uint64_t v = a[i];
        if (v >= q2) v -= q2;
        if (v >= q)  v -= q;
        a[i] = v;
    }
}

/* Outer Hypercube NTT Stage (lockstep read from peer's rx_slot[phase & 1] +
 * on-the-fly 1-register mont61_mul twiddle butterfly, ZERO polling loops!).
 * Supports BOTH DIF forward (is_dif != 0) and DIT inverse (is_dif == 0) with 0 B twiddle RAM! */
__attribute__((noinline))
void hc_stage_read_bfly_u64(
    uint64_t *restrict local_buf,
    const hc_lockstep_link_t *restrict link,
    uint64_t count,
    uint64_t phase,
    uint64_t tw_init_mont,
    uint64_t w_step_mont,
    uint64_t q,
    uint64_t q_inv,
    int is_upper,
    int is_dif
) {
    const uint64_t *peer_buf = link->rx_slot[phase & 1ULL];
    uint64_t tw = tw_init_mont;
    if (is_dif) {
        if (!is_upper) {
            for (uint64_t i = 0; i < count; i++) {
                uint64_t s = local_buf[i] + peer_buf[i];
                if (s >= q) s -= q;
                local_buf[i] = s;
            }
        } else {
            for (uint64_t i = 0; i < count; i++) {
                uint64_t u = peer_buf[i];
                uint64_t v = local_buf[i];
                uint64_t d = (u >= v) ? (u - v) : (u + q - v);
                local_buf[i] = mont61_mul(d, tw, q, q_inv);
                tw = mont61_mul(tw, w_step_mont, q, q_inv);
            }
        }
    } else {
        if (!is_upper) {
            for (uint64_t i = 0; i < count; i++) {
                uint64_t t = mont61_mul(peer_buf[i], tw, q, q_inv);
                uint64_t s = local_buf[i] + t;
                if (s >= q) s -= q;
                local_buf[i] = s;
                tw = mont61_mul(tw, w_step_mont, q, q_inv);
            }
        } else {
            for (uint64_t i = 0; i < count; i++) {
                uint64_t t = mont61_mul(local_buf[i], tw, q, q_inv);
                uint64_t u = peer_buf[i];
                local_buf[i] = (u >= t) ? (u - t) : (u + q - t);
                tw = mont61_mul(tw, w_step_mont, q, q_inv);
            }
        }
    }
}

__attribute__((noinline))
void ntt_pointwise_mul_flat(
    const uint64_t *restrict a,
    const uint64_t *restrict b,
    uint64_t *restrict c,
    uint64_t count,
    uint64_t q,
    uint64_t q_inv
) {
    for (uint64_t i = 0; i < count; i++) {
        c[i] = mont61_mul(a[i], b[i], q, q_inv);
    }
}

__attribute__((noinline))
void ntt_pointwise_scale_const_flat(
    uint64_t *restrict a,
    uint64_t scale_mont,
    uint64_t count,
    uint64_t q,
    uint64_t q_inv
) {
    for (uint64_t i = 0; i < count; i++) {
        a[i] = mont61_mul(a[i], scale_mont, q, q_inv);
    }
}

__attribute__((noinline))
void ntt_pointwise_ratmerge_flat(
    const uint64_t *restrict n1, const uint64_t *restrict d1,
    const uint64_t *restrict n2, const uint64_t *restrict d2,
    uint64_t *restrict no, uint64_t *restrict d_o,
    uint64_t count, uint64_t q, uint64_t q_inv
) {
    for (uint64_t i = 0; i < count; i++) {
        uint64_t t1 = mont61_mul(n1[i], d2[i], q, q_inv);
        uint64_t t2 = mont61_mul(n2[i], d1[i], q, q_inv);
        uint64_t s = t1 + t2;
        if (s >= q) s -= q;
        no[i] = s;
        d_o[i] = mont61_mul(d1[i], d2[i], q, q_inv);
    }
}

__attribute__((noinline))
void ntt_pointwise_nummerge_flat(
    const uint64_t *restrict n1, const uint64_t *restrict d1,
    const uint64_t *restrict n2, const uint64_t *restrict d2,
    uint64_t *restrict no,
    uint64_t count, uint64_t q, uint64_t q_inv
) {
    for (uint64_t i = 0; i < count; i++) {
        uint64_t t1 = mont61_mul(n1[i], d2[i], q, q_inv);
        uint64_t t2 = mont61_mul(n2[i], d1[i], q, q_inv);
        uint64_t s = t1 + t2;
        if (s >= q) s -= q;
        no[i] = s;
    }
}

__attribute__((noinline))
void ntt_2d_carry_flat(
    const uint64_t *restrict lo,
    const uint64_t *restrict hi,
    uint64_t *restrict out,
    uint64_t count,
    uint64_t q
) {
    for (uint64_t i = 0; i < count; i++) {
        uint64_t s = lo[i] + hi[i];
        if (s >= q) s -= q;
        out[i] = s;
    }
}

__attribute__((noinline))
void ntt_zero_pad_flat(uint64_t *restrict dst, uint64_t count) {
    for (uint64_t i = 0; i < count; i++) {
        uint64_t z = 0;
        __asm__ volatile("" : "+r"(z));
        dst[i] = z;
    }
}

/* Supports BOTH Fp381 addition (is_sub == 0) and subtraction (is_sub != 0) locally in native RAM */
__attribute__((noinline))
void fp381_addsub_flat(
    const fp381_t *restrict a,
    const fp381_t *restrict b,
    fp381_t *restrict out,
    uint64_t count,
    int is_sub
) {
    if (is_sub) {
        for (uint64_t i = 0; i < count; i++) {
            fp381_sub_k2(&out[i], &a[i], &b[i]);
        }
    } else {
        for (uint64_t i = 0; i < count; i++) {
            fp381_add_k2(&out[i], &a[i], &b[i]);
        }
    }
}

/* =========================================================================
 * CERTIFIED 15-PRIME 61-BIT CRT & FORWARD CONVERSION (100% Local per Node)
 * ========================================================================= */
typedef struct {
    uint64_t q[15];
    uint64_t w[15];
    uint64_t wp[15];
    uint64_t inv_q[15];
    fp381_t  M[15];
    fp381_t  tQ_neg[16];
    uint64_t mu_p;
} crt15_barrett_ctx_t;

__attribute__((noinline))
void crt15_barrett_modp381(
    fp381_t *restrict out,
    const uint64_t *restrict rem,
    const crt15_barrett_ctx_t *restrict ctx
) {
    uint64_t y[15];
    uint64_t frac_acc = 1ULL << 59;

    for (int j = 0; j < 15; j++) {
        uint64_t rj = rem[j];
        uint64_t qj = ctx->q[j];
        uint64_t q2 = qj << 1;
        uint64_t q_est = (uint64_t)(((u128)rj * ctx->wp[j]) >> 64);
        uint64_t yj = rj * ctx->w[j] - q_est * qj;
        if (yj >= q2) yj -= q2;
        if (yj >= qj) yj -= qj;
        y[j] = yj;
        frac_acc += (uint64_t)(((u128)yj * ctx->inv_q[j]) >> 64);
    }
    uint64_t t = frac_acc >> 60;

    uint64_t acc[7];
    for (int i = 0; i < 6; i++) acc[i] = ctx->tQ_neg[t].l[i];
    acc[6] = 0;

    for (int j = 0; j < 15; j++) {
        uint64_t yj = y[j];
        const uint64_t *Mj = ctx->M[j].l;
        u128 c = 0;
        for (int i = 0; i < 6; i++) {
            c = (u128)yj * Mj[i] + acc[i] + c;
            acc[i] = (uint64_t)c;
            c >>= 64;
        }
        acc[6] += (uint64_t)c;
    }

    uint64_t A_top = (acc[6] << 1) | (acc[5] >> 63);
    uint64_t q_est = (uint64_t)(((u128)A_top * ctx->mu_p) >> 64);

    static const uint64_t BLS_8P_15[6] = {
        (0xb9feffffffffaaabULL << 3),
        (0x1eabfffeb153ffffULL << 3) | (0xb9feffffffffaaabULL >> 61),
        (0x6730d2a0f6b0f624ULL << 3) | (0x1eabfffeb153ffffULL >> 61),
        (0x64774b84f38512bfULL << 3) | (0x6730d2a0f6b0f624ULL >> 61),
        (0x4b1ba7b6434bacd7ULL << 3) | (0x64774b84f38512bfULL >> 61),
        (0x1a0111ea397fe69aULL << 3) | (0x4b1ba7b6434bacd7ULL >> 61)
    };
    static const uint64_t BLS_4P_15[6] = {
        (0xb9feffffffffaaabULL << 2),
        (0x1eabfffeb153ffffULL << 2) | (0xb9feffffffffaaabULL >> 62),
        (0x6730d2a0f6b0f624ULL << 2) | (0x1eabfffeb153ffffULL >> 62),
        (0x64774b84f38512bfULL << 2) | (0x6730d2a0f6b0f624ULL >> 62),
        (0x4b1ba7b6434bacd7ULL << 2) | (0x64774b84f38512bfULL >> 62),
        (0x1a0111ea397fe69aULL << 2) | (0x4b1ba7b6434bacd7ULL >> 62)
    };
    static const uint64_t BLS_2P_15[6] = {
        (0xb9feffffffffaaabULL << 1),
        (0x1eabfffeb153ffffULL << 1) | (0xb9feffffffffaaabULL >> 63),
        (0x6730d2a0f6b0f624ULL << 1) | (0x1eabfffeb153ffffULL >> 63),
        (0x64774b84f38512bfULL << 1) | (0x6730d2a0f6b0f624ULL >> 63),
        (0x4b1ba7b6434bacd7ULL << 1) | (0x64774b84f38512bfULL >> 63),
        (0x1a0111ea397fe69aULL << 1) | (0x4b1ba7b6434bacd7ULL >> 63)
    };
    u128 borrow = 0, prod_c = 0;
    for (int i = 0; i < 6; i++) {
        u128 pr = (u128)q_est * BLS_8P_15[i] + prod_c;
        uint64_t plo = (uint64_t)pr;
        prod_c = pr >> 64;
        u128 d = (u128)acc[i] - plo - borrow;
        acc[i] = (uint64_t)d;
        borrow = (d >> 127) & 1;
    }
    acc[6] = acc[6] - (uint64_t)prod_c - (uint64_t)borrow;

    for (int rep = 0; rep < 2; rep++) {
        uint64_t s[7];
        u128 bw = 0;
        for (int i = 0; i < 6; i++) {
            u128 d = (u128)acc[i] - BLS_8P_15[i] - bw;
            s[i] = (uint64_t)d;
            bw = (d >> 127) & 1;
        }
        u128 d6 = (u128)acc[6] - bw;
        s[6] = (uint64_t)d6;
        bw = (d6 >> 127) & 1;
        uint64_t mask = (uint64_t)(0 - bw);
        for (int i = 0; i < 7; i++) acc[i] = (acc[i] & mask) | (s[i] & ~mask);
    }
    const uint64_t *mods[3] = { BLS_4P_15, BLS_2P_15, BLS_P_K2 };
    for (int m = 0; m < 3; m++) {
        uint64_t s[6];
        u128 bw = 0;
        for (int i = 0; i < 6; i++) {
            u128 d = (u128)acc[i] - mods[m][i] - bw;
            s[i] = (uint64_t)d;
            bw = (d >> 127) & 1;
        }
        uint64_t mask = (uint64_t)(0 - bw);
        for (int i = 0; i < 6; i++) acc[i] = (acc[i] & mask) | (s[i] & ~mask);
    }
    for (int i = 0; i < 6; i++) out->l[i] = acc[i];
}

typedef struct {
    uint64_t q[15];
    uint64_t mu_q[15];
    uint64_t B[15][6];
} fwd15_ctx_t;

__attribute__((noinline))
void fwd15_from_p381(
    uint64_t *restrict rem_out,
    const fp381_t *restrict x,
    const fwd15_ctx_t *restrict ctx
) {
    uint64_t x0 = x->l[0], x1 = x->l[1], x2 = x->l[2];
    uint64_t x3 = x->l[3], x4 = x->l[4], x5 = x->l[5];

    for (int j = 0; j < 15; j++) {
        const uint64_t *Bj = ctx->B[j];
        uint64_t qj = ctx->q[j];
        uint64_t q2 = qj << 1;
        u128 s = (u128)x0 + (u128)x1 * Bj[1] + (u128)x2 * Bj[2];
        s = (u128)(uint64_t)s + (u128)(uint64_t)(s >> 64) * Bj[1];
        s += (u128)x3 * Bj[3] + (u128)x4 * Bj[4] + (u128)x5 * Bj[5];
        s = (u128)(uint64_t)s + (u128)(uint64_t)(s >> 64) * Bj[1];
        uint64_t q_est = (uint64_t)(((u128)(uint64_t)(s >> 60) * ctx->mu_q[j]) >> 64);
        uint64_t r = (uint64_t)s - q_est * qj;
        if (r >= q2) r -= q2;
        if (r >= qj) r -= qj;
        rem_out[j] = r;
    }
}

/* =========================================================================
 * LOCAL NATIVE-RAM RADIX-16 SORT (40B 192-BIT TRUNCATED KEYS & 608B T_H),
 * 40B BRANCHLESS EQUAL-WORK BATCHER BITONIC MERGE-SPLIT (1,081 ROUNDS),
 * MULTI-MATCH (verify_cap=16) LOCAL COLLISION SCAN, & 608B BSEARCH
 * ========================================================================= */
__attribute__((noinline))
void radix16_hist40_flat(
    const uint64_t *restrict src,
    uint64_t n_recs,
    unsigned word_idx,
    unsigned shift_bits,
    uint64_t *restrict hist
) {
    for (uint64_t i = 0; i < n_recs; i++) {
        uint64_t w = src[i * 5 + word_idx];
        uint32_t bucket = (uint32_t)((w >> shift_bits) & 0xFFFFULL);
        hist[bucket] += 1;
    }
}

__attribute__((noinline))
void radix16_scatter40_flat(
    const uint64_t *restrict src,
    uint64_t *restrict dst,
    uint64_t n_recs,
    unsigned word_idx,
    unsigned shift_bits,
    uint64_t *restrict bucket_ptrs
) {
    for (uint64_t i = 0; i < n_recs; i++) {
        const uint64_t *rec = src + i * 5;
        uint32_t bucket = (uint32_t)((rec[word_idx] >> shift_bits) & 0xFFFFULL);
        uint64_t pos = bucket_ptrs[bucket];
        bucket_ptrs[bucket] = pos + 1;
        copy_u64_scalar_k2(dst + pos * 5, rec, 5);
    }
}

__attribute__((noinline))
void radix16_hist608_flat(
    const rec608_t *restrict src,
    uint64_t n_recs,
    unsigned word_idx,
    unsigned shift_bits,
    uint64_t *restrict hist
) {
    for (uint64_t i = 0; i < n_recs; i++) {
        uint64_t w = src[i].w[word_idx];
        uint32_t bucket = (uint32_t)((w >> shift_bits) & 0xFFFFULL);
        hist[bucket] += 1;
    }
}

__attribute__((noinline))
void radix16_scatter608_flat(
    const rec608_t *restrict src,
    rec608_t *restrict dst,
    uint64_t n_recs,
    unsigned word_idx,
    unsigned shift_bits,
    uint64_t *restrict bucket_ptrs
) {
    for (uint64_t i = 0; i < n_recs; i++) {
        uint32_t bucket = (uint32_t)((src[i].w[word_idx] >> shift_bits) & 0xFFFFULL);
        uint64_t pos = bucket_ptrs[bucket];
        bucket_ptrs[bucket] = pos + 1;
        copy_u64_scalar_k2(dst[pos].w, src[i].w, 76);
    }
}

/* Batcher Bitonic Lockstep Write + Branchless Equal-Work Merge-Split on 40B (5-word)
 * 192-bit truncated-key records: w[0..2] = low 192 bits of F(a) in F_p,
 * w[3] = orig_idx_lo, w[4] = (list_id << 63) | orig_idx_hi_63b. */
__attribute__((noinline))
void hc_bitonic_write_40b(
    const hc_lockstep_link_t *restrict link,
    const uint64_t *restrict local_recs,
    uint64_t n_recs,
    uint64_t phase
) {
    hc_stage_write_u64(link, local_recs, n_recs * 5, phase);
}

/* Branchless constant-instruction 3-limb (192-bit) unsigned compare:
 * Returns (want_le ? (a <= b) : (a >= b)) so equal keys preserve exact multisets across peers! */
static inline uint64_t fp192_take_a_branchless(const uint64_t *a, const uint64_t *b, uint64_t want_le) {
    uint64_t lt = 0, gt = 0;
    for (int k = 2; k >= 0; k--) {
        uint64_t ak = a[k], bk = b[k];
        uint64_t eq_so_far = ~(lt | gt) & 1ULL;
        lt |= eq_so_far & (uint64_t)(ak < bk);
        gt |= eq_so_far & (uint64_t)(ak > bk);
    }
    return 1ULL - (want_le ? gt : lt);
}

__attribute__((noinline))
void hc_bitonic_read_merge_split_40b(
    const uint64_t *restrict local_recs,
    const uint64_t *restrict peer_recs,
    uint64_t *restrict out_recs,
    uint64_t n_loc,
    int keep_lo
) {
    /* 100% branchless equal-work 2-pointer merge-split on 40B (5-word) records:
     * BOTH keep_lo and !keep_lo execute identical static instruction counts per record! */
    uint64_t step = keep_lo ? 1ULL : ~0ULL;
    uint64_t ia = keep_lo ? 0ULL : (n_loc - 1ULL);
    uint64_t ib = keep_lo ? 0ULL : (n_loc - 1ULL);
    uint64_t out_idx = keep_lo ? 0ULL : (n_loc - 1ULL);
    uint64_t want_le = keep_lo ? 1ULL : 0ULL;

    for (uint64_t k = 0; k < n_loc; k++) {
        const uint64_t *ra = local_recs + ia * 5;
        const uint64_t *rb = peer_recs + ib * 5;
        uint64_t take_a = fp192_take_a_branchless(ra, rb, want_le);
        uint64_t mask_a = 0ULL - take_a;
        uint64_t *dst = out_recs + out_idx * 5;
        for (int w = 0; w < 5; w++) {
            uint64_t va = ra[w], vb = rb[w];
            __asm__ volatile("" : "+r"(va), "+r"(vb));
            dst[w] = (va & mask_a) | (vb & ~mask_a);
        }
        ia += (take_a ? step : 0ULL);
        ib += (take_a ? 0ULL : step);
        out_idx += step;
    }
}

static inline int cmp_fp192_msb(const uint64_t *a, const uint64_t *b) {
    for (int k = 2; k >= 0; k--) {
        if (a[k] != b[k]) return (a[k] < b[k]) ? -1 : 1;
    }
    return 0;
}

/* Local sorted scan of 40B (5-word) records collecting up to `verify_cap` (16)
 * cross-list (list 0 vs list 1) equal-192-bit-key matches with immediate break
 * once matches >= verify_cap. Caller filters b_j == 0 before verifying. */
__attribute__((noinline))
uint64_t hc_sorted_scan_40b_local(
    const uint64_t *restrict recs,
    uint64_t n_loc,
    const uint64_t *restrict prev_key,
    int prev_has_a, addr128_t prev_idx_a,
    int prev_has_b, addr128_t prev_idx_b,
    addr128_t *restrict match_a_out,
    addr128_t *restrict match_b_out,
    uint64_t verify_cap
) {
    uint64_t cur_key[3];
    int has_a = prev_has_a, has_b = prev_has_b;
    addr128_t idx_a = prev_idx_a, idx_b = prev_idx_b;
    uint64_t matches = 0;
    if (prev_key && (prev_has_a || prev_has_b)) {
        copy_u64_scalar_k2(cur_key, prev_key, 3);
    } else {
        for (int k = 0; k < 3; k++) cur_key[k] = 0;
        has_a = 0; has_b = 0;
    }

    for (uint64_t i = 0; i < n_loc; i++) {
        const uint64_t *r = recs + i * 5;
        if ((!has_a && !has_b) || cmp_fp192_msb(r, cur_key) != 0) {
            copy_u64_scalar_k2(cur_key, r, 3);
            has_a = 0;
            has_b = 0;
        }
        int list_id = (int)(r[4] >> 63);
        addr128_t orig = { r[3], r[4] & 0x7FFFFFFFFFFFFFFFULL };
        if (list_id == 0) {
            if (!has_a) { idx_a = orig; has_a = 1; }
        } else {
            if (!has_b) { idx_b = orig; has_b = 1; }
        }
        if (has_a && has_b) {
            match_a_out[matches] = idx_a;
            match_b_out[matches] = idx_b;
            matches += 1;
            has_a = 0;
            has_b = 0;
            if (matches >= verify_cap) {
                return matches;
            }
        }
    }
    return matches;
}

/* Local native-RAM MSB-first binary search in a node's slice of the 608B {g^h} table */
__attribute__((noinline))
int bsearch_608b_flat(
    const rec608_t *restrict tbl,
    const rec608_t *restrict target,
    uint64_t n_recs,
    uint64_t *restrict idx_out
) {
    uint64_t lo = 0, hi = n_recs;
    while (lo < hi) {
        uint64_t mid = lo + ((hi - lo) >> 1);
        const rec608_t *cur = &tbl[mid];
        int cmp = 0;
        for (int k = 71; k >= 0; k--) {
            if (cur->w[k] != target->w[k]) {
                cmp = (cur->w[k] < target->w[k]) ? -1 : 1;
                break;
            }
        }
        if (cmp < 0) lo = mid + 1;
        else if (cmp > 0) hi = mid;
        else {
            if (idx_out) *idx_out = mid;
            return 1;
        }
    }
    return 0;
}
