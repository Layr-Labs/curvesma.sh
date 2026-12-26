/* arithmetic.c -- structural reference for the secp256k1 batched incomplete affine
 * addition that the "rho-generic-v1-20261226" candidate charges in its ledger.
 *
 * What this file demonstrates (and self-checks):
 *   1. an affine addition costs three field multiplications (lambda, x3, y3)
 *      once the denominator is inverted;
 *   2. a round of W *independent* affine additions needs exactly ONE field
 *      inversion for the whole round, obtained with Montgomery's batch
 *      inversion trick (3(B-1)M + 1I for B elements, i.e. 3M per element);
 *   3. the single inversion per batch is precisely the cost that the 6M
 *      convention of tracks/docs/COST_MODEL.md leaves out (A = 0).  The claim
 *      charges it to R separately (12 instructions per walk step at a batch
 *      size of 4096), so it is never hidden inside the reference operation.
 *
 * This is a correctness-first reference, NOT the optimised implementation whose
 * instruction counts the claim uses: field multiplication here is schoolbook
 * 4x64 with a bitwise modular reduction.  The counts in machine.md refer to the
 * organisers' measured secp256k1 5x52 implementation (179 instructions per field
 * multiplication).
 *
 * Build: cc -O2 -o arithmetic arithmetic.c && ./arithmetic
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { uint64_t v[4]; } fe;          /* little-endian, value < p */
typedef struct { fe x, y; } pt;

/* p = 2^256 - 2^32 - 977, so 2^256 - p = 2^32 + 977 */
static const fe P = { { 0xFFFFFFFEFFFFFC2FULL, 0xFFFFFFFFFFFFFFFFULL,
                         0xFFFFFFFFFFFFFFFFULL, 0xFFFFFFFFFFFFFFFFULL } };
static const uint64_t K = 0x1000003D1ULL;

static int fe_geq(const fe *a, const fe *b)
{
    for (int i = 3; i >= 0; i--) {
        if (a->v[i] != b->v[i]) return a->v[i] > b->v[i];
    }
    return 1;
}

/* r = (a + b) mod p */
static void fe_addmod(fe *r, const fe *a, const fe *b)
{
    uint64_t s[4], carry = 0;
    for (int i = 0; i < 4; i++) {
        unsigned __int128 t = (unsigned __int128)a->v[i] + b->v[i] + carry;
        s[i] = (uint64_t)t;
        carry = (uint64_t)(t >> 64);
    }
    if (carry) {
        /* a + b = 2^256 + s with s < p, so (a + b) - p = s + K < 2^256 */
        unsigned __int128 u = (unsigned __int128)s[0] + K;
        s[0] = (uint64_t)u;
        carry = (uint64_t)(u >> 64);
        for (int i = 1; i < 4 && carry; i++) {
            u = (unsigned __int128)s[i] + carry;
            s[i] = (uint64_t)u;
            carry = (uint64_t)(u >> 64);
        }
    }
    for (int i = 0; i < 4; i++) r->v[i] = s[i];
    if (fe_geq(r, &P)) {                       /* at most one subtraction */
        unsigned __int128 borrow = 0;
        for (int i = 0; i < 4; i++) {
            unsigned __int128 t = (unsigned __int128)r->v[i] - P.v[i] - borrow;
            r->v[i] = (uint64_t)t;
            borrow = (t >> 64) ? 1 : 0;
        }
    }
}

/* r = (a - b) mod p */
static void fe_submod(fe *r, const fe *a, const fe *b)
{
    fe nb;
    unsigned __int128 borrow = 0;
    for (int i = 0; i < 4; i++) {
        unsigned __int128 t = (unsigned __int128)P.v[i] - b->v[i] - borrow;
        nb.v[i] = (uint64_t)t;
        borrow = (t >> 64) ? 1 : 0;
    }
    fe_addmod(r, a, &nb);
}

/* r = (a * b) mod p, schoolbook 4x64 followed by a bitwise reduction */
static void fe_mul(fe *r, const fe *a, const fe *b)
{
    uint64_t t[8];
    memset(t, 0, sizeof t);
    for (int i = 0; i < 4; i++) {
        unsigned __int128 carry = 0;
        for (int j = 0; j < 4; j++) {
            unsigned __int128 cur = (unsigned __int128)a->v[i] * b->v[j] + t[i + j] + carry;
            t[i + j] = (uint64_t)cur;
            carry = cur >> 64;
        }
        t[i + 4] = (uint64_t)carry;
    }
    fe acc = { { 0, 0, 0, 0 } };
    fe one = { { 1, 0, 0, 0 } };
    for (int i = 511; i >= 0; i--) {
        fe_addmod(&acc, &acc, &acc);                    /* doubling */
        if ((t[i >> 6] >> (i & 63)) & 1ULL) fe_addmod(&acc, &acc, &one);
    }
    *r = acc;
}

/* r = a^{-1} mod p, by exponentiation with p - 2 */
static void fe_inv(fe *r, const fe *a)
{
    fe e = { { 0xFFFFFFFEFFFFFC2DULL, 0xFFFFFFFFFFFFFFFFULL,
                0xFFFFFFFFFFFFFFFFULL, 0xFFFFFFFFFFFFFFFFULL } };  /* p - 2 */
    fe acc = { { 1, 0, 0, 0 } };
    fe base = *a;
    for (int i = 0; i < 256; i++) {
        if ((e.v[i >> 6] >> (i & 63)) & 1ULL) fe_mul(&acc, &acc, &base);
        fe_mul(&base, &base, &base);
    }
    *r = acc;
}

/* Montgomery batch inversion: one inversion for the whole array */
static void batch_inv(fe *out, const fe *in, size_t n)
{
    fe *prefix = (fe *)malloc(sizeof(fe) * (n ? n : 1));
    fe acc = { { 1, 0, 0, 0 } };
    for (size_t i = 0; i < n; i++) {
        prefix[i] = acc;
        fe_mul(&acc, &acc, &in[i]);
    }
    fe inv;
    fe_inv(&inv, &acc);
    for (size_t i = n; i-- > 0;) {
        fe_mul(&out[i], &inv, &prefix[i]);
        fe_mul(&inv, &inv, &in[i]);
    }
    free(prefix);
}

/* affine point addition with an explicit inversion */
static pt pt_add_naive(const pt *a, const pt *b)
{
    pt r;
    fe lam, dx, dy, t;
    fe_submod(&dx, &b->x, &a->x);
    fe_inv(&dx, &dx);
    fe_submod(&dy, &b->y, &a->y);
    fe_mul(&lam, &dy, &dx);
    fe_mul(&t, &lam, &lam);
    fe_submod(&r.x, &t, &a->x);
    fe_submod(&r.x, &r.x, &b->x);
    fe_submod(&t, &a->x, &r.x);
    fe_mul(&t, &t, &lam);
    fe_submod(&r.y, &t, &a->y);
    return r;
}

/* one round of W independent affine additions with a single batch inversion */
static void batch_add(pt *out, const pt *a, const pt *b, size_t n)
{
    fe *den = (fe *)malloc(sizeof(fe) * (n ? n : 1));
    fe *inv = (fe *)malloc(sizeof(fe) * (n ? n : 1));
    for (size_t i = 0; i < n; i++) fe_submod(&den[i], &b[i].x, &a[i].x);
    batch_inv(inv, den, n);
    for (size_t i = 0; i < n; i++) {
        fe lam, t;
        fe_submod(&t, &b[i].y, &a[i].y);
        fe_mul(&lam, &t, &inv[i]);
        fe_mul(&t, &lam, &lam);
        fe_submod(&out[i].x, &t, &a[i].x);
        fe_submod(&out[i].x, &out[i].x, &b[i].x);
        fe_submod(&t, &a[i].x, &out[i].x);
        fe_mul(&t, &t, &lam);
        fe_submod(&out[i].y, &t, &a[i].y);
    }
    free(den);
    free(inv);
}

/* ---------------------------------------------------------------- test data */
static const char *PTS[16] = {
  "cb75139e2ca3bf65e5ac3236e767e63a2b5173bd57e434da171749c6090fa1b9",
  "e06f6a77852015b95a0a26a82502264879092a71f74748cde4c5610f5d62a165",
  "249030440fc30b55992ec15059cce254a6d64a641f5a2b5098c7dfea78cd88c3",
  "9fc9dfe35e1b74d3c52980e33f343c9f7798a4a0f644744d4dba4709ed0dacd4",
  "4feb829064a42891c2322802d3fda9d39adeb780748239acfaa29e1e1b5a4cbd",
  "77f5021bf71d759bfa2888094c131bb21633d8254e4c4f368f34f46757323abe",
  "89013b0e5552713eec990a2b64b172a83fa24806b62faee6082de264b9437017",
  "699942c4c13f9497468014abb875a0889e5f593dc5f352b16cc465ab5dd7d4d0",
  "47f8a7ac54baef95db0686e3bde2f6b46480f4730bf2ec8c064a0766500d2c0a",
  "8f52d590430948b65537b86f1fcc09b41ffea0931176f9751a8f150dab54c64b",
  "a51a77a48bc072355927dbcfcff3baac4adc9eba47d05d0956877b38e4c3e2d8",
  "3fcc23ca4577d4e336456748b2def9599e25000684b93277f7a68299774d7cc6",
  "a67406fae06dcc9f4a0c1597244e67166a335dfee6fe9bf63bb9b54907cdaf42",
  "823fc06641dd466abc8c6295a416c8d981f3f3a5b919793889c96fee96e6447b",
  "5882436fdea7949c356ec08722510e0a6364767d1734eda784d6e749326d2ca3",
  "31173f81e11bc0a595f29cc30dddd5c8549966ed3667c52f06b3d15168a820d5"
};

static const char *EXP[8] = {
  "cdbc117e729082b9991614df891758a0a71dce16c6ff8c0787afa8c515653cd6",
  "82dc9d5a945d121c2cf09d9cb1972df1129b085cdd50c12c61da1d47910f325f",
  "eefb618ad46ee1cc38c891a44ddf4264ba96ca5087f735901b6441d4553e25cd",
  "1b716ddb24a83ae53cc3de028a22e854d73de9b38f5f91bfa416e9fa02431bb5",
  "eb5c982386562852b2f18d09d8d63c567683f60b5f1ca95fcdd25762974716ba",
  "8ca476483dcd2ee20230fd972383fd22e776001dfa37aa70916ffb5de45b4249",
  "c2f35c33c957bb352e60a98c0147f17ac031e338268858fe4a65947cad13e147",
  "c7b77ccb0d229c529f8ea7319809486a5cc1a298101d0f656b989e6a8800aa37"
};

static int hexval(char c)
{
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return 0;
}

/* parse a 64-character big-endian hex string into a field element */
static void parse_fe(fe *out, const char *hex)
{
    for (int i = 0; i < 4; i++) {
        const char *p = hex + 48 - 16 * i;         /* most significant limb first */
        uint64_t v = 0;
        for (int k = 0; k < 16; k++) v = (v << 4) | (uint64_t)hexval(p[k]);
        out->v[i] = v;
    }
}

static int fe_eq(const fe *a, const fe *b)
{
    return memcmp(a->v, b->v, sizeof a->v) == 0;
}

int main(void)
{
    int failures = 0;
    pt pts[8], exp[4];

    for (int i = 0; i < 8; i++) {
        parse_fe(&pts[i].x, PTS[2 * i]);
        parse_fe(&pts[i].y, PTS[2 * i + 1]);
    }
    for (int i = 0; i < 4; i++) {
        parse_fe(&exp[i].x, EXP[2 * i]);
        parse_fe(&exp[i].y, EXP[2 * i + 1]);
    }

    /* 1. every embedded point satisfies y^2 = x^3 + 7 (mod p) */
    for (int i = 0; i < 8; i++) {
        fe y2, x3, seven = { { 7, 0, 0, 0 } }, t;
        fe_mul(&y2, &pts[i].y, &pts[i].y);
        fe_mul(&t, &pts[i].x, &pts[i].x);
        fe_mul(&x3, &t, &pts[i].x);
        fe_addmod(&x3, &x3, &seven);
        if (!fe_eq(&y2, &x3)) { printf("point %d is not on the curve\n", i); failures++; }
    }

    /* 2. the batched round reproduces the reference sums */
    pt a[4], b[4], out[4];
    for (int i = 0; i < 4; i++) {
        a[i] = pts[2 * i];
        b[i] = pts[2 * i + 1];
    }
    batch_add(out, a, b, 4);
    for (int i = 0; i < 4; i++) {
        if (!fe_eq(&out[i].x, &exp[i].x) || !fe_eq(&out[i].y, &exp[i].y)) {
            printf("batched sum %d disagrees with the reference vector\n", i);
            failures++;
        }
    }

    /* 3. the batched round agrees with the naive (one inversion each) addition */
    for (int i = 0; i < 4; i++) {
        pt n = pt_add_naive(&a[i], &b[i]);
        if (!fe_eq(&n.x, &out[i].x) || !fe_eq(&n.y, &out[i].y)) {
            printf("batched and naive addition disagree at %d\n", i);
            failures++;
        }
    }

    /* 4. batch inversion agrees with the reference inversion */
    {
        fe vals[4], invs[4];
        for (int i = 0; i < 4; i++) {
            vals[i].v[0] = 0x1234567 + (uint64_t)i;
            vals[i].v[1] = 0x89abcdefULL * (uint64_t)(i + 1);
            vals[i].v[2] = 0x1111222233334444ULL;
            vals[i].v[3] = 0x5555666677778888ULL;
        }
        batch_inv(invs, vals, 4);
        for (int i = 0; i < 4; i++) {
            fe one = { { 1, 0, 0, 0 } }, prod;
            fe_mul(&prod, &vals[i], &invs[i]);
            if (!fe_eq(&prod, &one)) { printf("batch inversion failed at %d\n", i); failures++; }
        }
    }

    printf("arithmetic.c self-test: %s (%d failures)\n", failures ? "FAILED" : "OK", failures);
    printf("batched sum 0 x = 0x%016llx%016llx\n",
           (unsigned long long)out[0].x.v[3], (unsigned long long)out[0].x.v[2]);
    return failures ? 1 : 0;
}
