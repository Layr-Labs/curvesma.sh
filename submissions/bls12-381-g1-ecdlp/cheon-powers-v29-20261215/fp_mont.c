typedef unsigned long u64;
typedef unsigned __int128 u128;
typedef struct { u64 v[6]; } fe;
static const u64 P[6] = {0xb9feffffffffaaabULL,0x1eabfffeb153ffffULL,0x6730d2a0f6b0f624ULL,0x64774b84f38512bfULL,0x4b1ba7b6434bacd7ULL,0x1a0111ea397fe69aULL};
static const u64 PINV = 0x89f3fffcfffcfffdULL; /* -p^-1 mod 2^64 */
/* CIOS Montgomery multiplication, R=2^384.
   Precondition: a, b canonical, 0 <= a, b < p.
   Postcondition: r canonical, r = a*b*R^-1 mod p, 0 <= r < p.
   The CIOS loop proper yields t = a*b*R^-1 mod p with t < 2p
   (t = (a*b + m*p)/R for some m < R, so t < p + p^2/R < 2p);
   the final conditional subtraction of p below therefore
   canonicalises the output.  It is part of the priced kernel:
   no lazy (< 2p) representative ever leaves this function, so
   every kernel input and output in the leaf pipeline is
   canonical and the canonical-key invariant
   min{xR, beta*xR, beta^2*xR} is over canonical representatives. */
void fe_montmul(fe *r, const fe *a, const fe *b){
    u64 t[7] = {0,0,0,0,0,0,0};
    for(int i=0;i<6;i++){
        u128 carry=0;
        for(int j=0;j<6;j++){
            u128 cur=(u128)t[j]+(u128)a->v[j]*b->v[i]+carry;
            t[j]=(u64)cur; carry=cur>>64;
        }
        u128 cur=(u128)t[6]+carry; t[6]=(u64)cur;
        u64 m=t[0]*PINV;
        carry=0;
        for(int j=0;j<6;j++){
            u128 c=(u128)t[j]+(u128)m*P[j]+carry;
            t[j]=(u64)c; carry=c>>64;
        }
        cur=(u128)t[6]+carry; t[6]=(u64)cur;
        for(int j=0;j<6;j++) t[j]=t[j+1];
        t[6]=0;
    }
    /* final conditional subtraction: s = t - p, select s iff no borrow */
    u64 s[6]; u64 bor=0;
    for(int j=0;j<6;j++){
        u128 d=(u128)t[j]-P[j]-bor;
        s[j]=(u64)d; bor=(u64)(d>>127);
    }
    u64 sel=bor^1ULL;
    for(int j=0;j<6;j++) r->v[j]=sel?s[j]:t[j];
}
