/* Corrected sparse-CIOS Montgomery multiplication for NIST P-256.
 *
 *   p = 2^256 - 2^224 + 2^192 + 2^96 - 1,  R = 2^256,  B = 2^64.
 *   p limbs (little-endian): [B-1, 2^32-1, 0, B-2^32+1].
 *   p' = -p^{-1} mod B = 1, since p mod B = B-1.
 *
 * Precondition:  a, b canonical, i.e. 0 <= a, b < p.
 * Postcondition: r = a*b*R^{-1} mod p, canonical, 0 <= r < p.
 * r may alias a and/or b (all input reads precede the final stores),
 * so squaring is fe_montmul_sparse(r, a, a) with S = M; no dedicated
 * squaring discount is claimed.
 *
 * This fixes the previous kernel, which truncated the fifth
 * limb to 64 bits, discarded its high carry on the shift, reset the
 * fifth limb to zero each iteration, and omitted the final modular
 * correction (counterexample a = p-1, b = p-2).
 *
 * Correctness sketch.  Let T = t0 + t1*B + t2*B^2 + t3*B^3 + t4*B^4 be
 * the accumulator before an iteration.  Invariant: 0 <= T <= 2p-1
 * (hence t4 is 0 or 1, as 2p-1 < 2^257).  One STEP computes exactly
 *     T' = (T + a*b_i + m*p) / B,
 * where b_i is limb i of b and m is the low limb after adding a*b_i.
 * Divisibility: m = (t0 + a0*b_i) mod B and p0 = B-1 = -1 (mod B), so
 * the numerator is 0 mod B.  The sparse reduction adds m*p exactly:
 * limb 0: m + m*(B-1) = m*B (carry m into limb 1);
 * limb 1: add m + m*(2^32-1) = m<<32;  limb 2: add carry (p2 = 0);
 * limb 3: add carry + m*(B-2^32+1);    limb 4: add carry from limb 3.
 * No truncation: t4p = t4 + carry_prod is exact in 64 bits because
 * carry_prod <= B-2^32+2 (a3 <= p3 = B-2^32+1 for canonical a, and
 * t3, b_i, carry_in <= B-1 give the limb-3 sum <= (B-1)*(B-2^32+3),
 * whose high limb is <= B-2^32+2) and t4 <= 1.  The fifth-limb sum
 * t4p + carry3 is split exactly into nt3 + o2*B via
 * __builtin_add_overflow, and o2 becomes the new fifth limb t4.
 * Bound: T <= 2p-1, a <= p-1, b_i <= B-1, m <= B-1 give numerator
 * <= (2p-1) + (p-1)*(B-1) + (B-1)*p = B*(2p-1), so T' <= 2p-1 and
 * the invariant is preserved.  After four steps
 * R*T = a*b + p*M with M = sum_i m_i*B^i < R, hence
 * T = a*b*R^{-1} mod p and 0 <= T <= 2p-1.
 *
 * Final conditional subtraction: d = T - p (mod R) limbwise, using
 * d0 = t0+1 (since -p0 = 1 mod B; borrow out iff d0 != 0),
 * d1 = t1-(2^32-1)-bor, d2 = t2-bor, d3 = t3+(2^32-1)-bor
 * (since -p3 = 2^32-1 mod B; overflow cy iff no borrow out of
 * limb 3).  ge = t4|cy is 1 iff T >= p (t4 = 1 means T >= R > p;
 * t4 = 0 and cy = 1 means the 4-limb subtraction did not borrow).
 * Selecting d when ge and T otherwise gives the canonical residue
 * in [0, p): if T >= p then 0 <= T-p <= p-1 and d = T-p (also when
 * t4 = 1, since d = (T-R-p) mod R = T-p); if T < p the output is T.
 */

typedef unsigned long u64;
typedef unsigned __int128 u128;
typedef struct { u64 v[4]; } fe;

#define STEP(i)                                                        \
    {                                                                  \
        u64 bi = b->v[i];                                              \
        u128 cur;                                                      \
        /* T += a * b_i, limbwise with exact carries. */               \
        cur = (u128)t0 + (u128)a->v[0] * bi;                           \
        t0 = (u64)cur; u64 carry = (u64)(cur >> 64);                   \
        cur = (u128)t1 + (u128)a->v[1] * bi + carry;                   \
        t1 = (u64)cur; carry = (u64)(cur >> 64);                       \
        cur = (u128)t2 + (u128)a->v[2] * bi + carry;                   \
        t2 = (u64)cur; carry = (u64)(cur >> 64);                       \
        cur = (u128)t3 + (u128)a->v[3] * bi + carry;                   \
        t3 = (u64)cur; carry = (u64)(cur >> 64);                       \
        /* Exact fifth limb before reduction (bound in header). */     \
        u64 t4p = t4 + carry;                                          \
        u64 m = t0; /* p' = 1 */                                      \
        /* T += m * p, sparse; limb 0 cancels, see header. */          \
        cur = (u128)t1 + ((u128)m << 32);                              \
        t1 = (u64)cur; carry = (u64)(cur >> 64);                       \
        cur = (u128)t2 + carry;                                        \
        t2 = (u64)cur; carry = (u64)(cur >> 64);                       \
        cur = (u128)t3 + carry + (u128)m * 0xffffffff00000001ULL;      \
        t3 = (u64)cur; carry = (u64)(cur >> 64);                       \
        /* Fifth limb kept exactly: nt3 + o2*B = t4p + carry. */       \
        u64 nt3;                                                       \
        u64 o2 = __builtin_add_overflow(t4p, carry, &nt3);             \
        /* Divide by B: shift limbs down, o2 is the new t4. */         \
        t0 = t1; t1 = t2; t2 = t3; t3 = nt3; t4 = o2;                  \
    }

void fe_montmul_sparse(fe *r, const fe *a, const fe *b)
{
    u64 t0 = 0, t1 = 0, t2 = 0, t3 = 0, t4 = 0;

    STEP(0)
    STEP(1)
    STEP(2)
    STEP(3)

    /* Final conditional subtraction of p; T in [0, 2p), t4 in {0,1}. */
    u64 d0 = t0 + 1;
    u64 bor = (d0 != 0);
    u64 d1, d2, d3;
    bor = __builtin_sub_overflow(t1, 0xffffffffULL + bor, &d1);
    bor = __builtin_sub_overflow(t2, bor, &d2);
    u64 cy = __builtin_add_overflow(t3, 0xffffffffULL - bor, &d3);
    u64 ge = t4 | cy; /* 1 iff T >= p */

    r->v[0] = ge ? d0 : t0;
    r->v[1] = ge ? d1 : t1;
    r->v[2] = ge ? d2 : t2;
    r->v[3] = ge ? d3 : t3;
}
