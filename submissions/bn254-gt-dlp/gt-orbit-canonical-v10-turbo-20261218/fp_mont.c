/* BN254 base-field Montgomery multiplication, CIOS, 4x64-bit limbs.
 *
 * Computes out = a * b * R^{-1} mod p, R = 2^256, for canonical
 * inputs a, b in [0, p).  Output is canonical in [0, p): the CIOS
 * result is < 2p and a final conditional subtraction of p (with
 * borrow/select per limb) is always performed.
 *
 * p  = 21888242871839275222246405745257275088696311157297823662689037894645226208583
 * p' = -p^{-1} mod 2^64 = 0x87d20782e4866389
 *
 * This is the priced implementation: proof.md derives the
 * base-field instruction price from the AArch64 instruction count
 * of this exact source compiled with
 *   clang -target aarch64-linux-gnu -nostdinc -O3 -S
 * (see fp_mont_aarch64.s, generated from this file: 259 scalar
 * instructions, fully unrolled, including prologue/epilogue,
 * constant materialisation, loads/stores and the final
 * conditional subtraction), priced at 300 instructions in the
 * ledger (259 compiled + 41 allowance for call/loop integration).  experiment.py verifies a line-by-line Python
 * model of this algorithm against a*b*R^{-1} mod p with canonical
 * output, including edge cases; the runner cannot compile C.
 */
typedef unsigned long uint64_t; /* LP64: AArch64 and x86-64 */
typedef long int64_t;

static const uint64_t BN254_P[4] = {
    0x3c208c16d87cfd47ULL, 0x97816a916871ca8dULL,
    0xb85045b68181585dULL, 0x30644e72e131a029ULL
};
#define BN254_PINV 0x87d20782e4866389ULL

void bn254_fp_mont_mul(uint64_t out[4], const uint64_t a[4],
                       const uint64_t b[4])
{
    uint64_t t[6] = {0, 0, 0, 0, 0, 0};
    for (int i = 0; i < 4; i++) {
        /* t += a * b[i] */
        unsigned __int128 carry = 0;
        for (int j = 0; j < 4; j++) {
            unsigned __int128 cur =
                (unsigned __int128)a[j] * b[i] + t[j] + carry;
            t[j] = (uint64_t)cur;
            carry = cur >> 64;
        }
        unsigned __int128 cur = (unsigned __int128)t[4] + carry;
        t[4] = (uint64_t)cur;
        t[5] += (uint64_t)(cur >> 64);
        /* t = (t + m*p) / 2^64, m chosen to zero the low limb */
        uint64_t m = t[0] * BN254_PINV;
        carry = ((unsigned __int128)m * BN254_P[0] + t[0]) >> 64;
        for (int j = 1; j < 4; j++) {
            cur = (unsigned __int128)m * BN254_P[j] + t[j] + carry;
            t[j - 1] = (uint64_t)cur;
            carry = cur >> 64;
        }
        cur = (unsigned __int128)t[4] + carry;
        t[3] = (uint64_t)cur;
        t[4] = t[5] + (uint64_t)(cur >> 64);
        t[5] = 0;
    }
    /* t < 2p in t[0..3] (t[4] is 0 or 1); conditional subtraction. */
    uint64_t d[4];
    unsigned __int128 borrow = 0;
    for (int j = 0; j < 4; j++) {
        unsigned __int128 cur =
            (unsigned __int128)t[j] - BN254_P[j] - borrow;
        d[j] = (uint64_t)cur;
        borrow = (cur >> 64) & 1; /* 1 iff t[j] < p[j] + borrow_in */
    }
    /* Select d iff t >= p, i.e. iff t[4] != 0 or no borrow out. */
    uint64_t mask = (uint64_t)(-(int64_t)((t[4] | (borrow ^ 1)) & 1));
    for (int j = 0; j < 4; j++)
        out[j] = (d[j] & mask) | (t[j] & ~mask);
}
