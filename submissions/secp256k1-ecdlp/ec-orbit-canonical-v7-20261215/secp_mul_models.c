typedef unsigned long u64;
typedef unsigned __int128 u128;
typedef struct { u64 v[4]; } fe;
#define P0 0xfffffffefffffc2fULL

/* Schoolbook product + special reduction, 2^256 = 2^32+977 =: c,
   p = 2^256 - c.  Normal (non-Montgomery) form.
   Precondition: a, b canonical, 0 <= a, b < p.
   Postcondition: r canonical, r = a*b mod p, 0 <= r < p.

   Correctness sketch.  Write a*b = hi*2^256 + lo.  The first fold
   computes V = lo + hi*c = a*b - hi*p.  Since a*b <= (p-1)^2,
   hi <= 2^256 - 2c - 2, so V < (c+1)*2^256 and the second fold's
   carry hi2 = floor(V / 2^256) satisfies hi2 <= c.  The second fold
   computes F = (V mod 2^256) + hi2*c = V - hi2*p, keeping the
   possible overflow bit e = floor(F / 2^256) in {0,1} (F can exceed
   2^256: e.g. a, b near p; discarding e would break congruence).
   F <= (2^256 - 1) + c^2 < 2p, and F = a*b mod p, so one conditional
   subtraction of p canonicalises F.  The subtraction below is done
   modulo 2^256 on the low limbs: if e = 1 then F - p = (F mod
   2^256) + c, which is exactly the modulo-2^256 difference, and it
   is < c^2 + c < p; if e = 0 the difference is selected iff it does
   not borrow, i.e. iff F >= p.  Hence the selected value is the
   canonical representative in all cases.

   This is the only multiplication kernel in the package and the one
   priced in the ledger (M = S = 145 compiled count: 144
   instructions in-function in secp_mul_models.s including ret,
   plus the call instruction; see kernel-analysis.md).  An earlier sparse-Montgomery model was
   removed in v3: it was not congruent for all canonical inputs and
   is not used or priced anywhere. */
void fe_mul_reduce(fe *r, const fe *a, const fe *b){
    u64 t[8]={0,0,0,0,0,0,0,0};
    for(int i=0;i<4;i++){
        u128 carry=0;
        for(int j=0;j<4;j++){
            u128 cur=(u128)t[i+j]+(u128)a->v[i]*b->v[j]+carry;
            t[i+j]=(u64)cur; carry=cur>>64;
        }
        t[i+4]=(u64)carry;
    }
    const u64 c=0x1000003d1ULL; /* 2^32+977 */
    /* fold high limbs t[4..7] * c into t[0..3], carry into hi */
    u128 carry=0;
    for(int i=0;i<4;i++){
        u128 cur=(u128)t[i]+(u128)t[i+4]*c+carry;
        t[i]=(u64)cur; carry=cur>>64;
    }
    u64 hi=(u64)carry; /* <= c, see sketch */
    /* fold hi*c into low limbs, keeping the overflow bit e */
    carry=(u128)hi*c;
    for(int i=0;i<4;i++){
        u128 cur=(u128)t[i]+(u64)carry;
        t[i]=(u64)cur; carry=(cur>>64)+(carry>>64);
    }
    u64 e=(u64)carry; /* 0 or 1 */
    /* s = t - p (mod 2^256); p limbs are [P0, 2^64-1, 2^64-1, 2^64-1],
       so t_i - (2^64-1) - bor = t_i + 1 - bor with borrow
       bor | (t_i != 2^64-1) for i >= 1. */
    u64 s0=t[0]-P0; u64 bor=(s0>t[0]);
    u64 s1=t[1]+1-bor; bor=bor|(t[1]!=0xffffffffffffffffULL);
    u64 s2=t[2]+1-bor; bor=bor|(t[2]!=0xffffffffffffffffULL);
    u64 s3=t[3]+1-bor; bor=bor|(t[3]!=0xffffffffffffffffULL);
    u64 sel=e|(bor^1ULL); /* select s iff e=1 or t >= p */
    r->v[0]=sel?s0:t[0];
    r->v[1]=sel?s1:t[1];
    r->v[2]=sel?s2:t[2];
    r->v[3]=sel?s3:t[3];
}
