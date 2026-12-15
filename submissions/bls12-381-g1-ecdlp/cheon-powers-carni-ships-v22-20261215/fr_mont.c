typedef unsigned long u64;
typedef unsigned __int128 u128;
typedef struct { u64 v[4]; } fr;
static const u64 R_[4] = {0xffffffff00000001ULL,0x53bda402fffe5bfeULL,0x3339d80809a1d805ULL,0x73eda753299d7d48ULL};
static const u64 RINV = 0xfffffffeffffffffULL; /* -r^-1 mod 2^64 */
/* CIOS Montgomery multiplication mod the BLS12-381 scalar order r,
   R = 2^256.  Precondition: a, b canonical, 0 <= a, b < r.
   Postcondition: out canonical, out = a*b*R^-1 mod r, 0 <= out < r.
   The CIOS loop proper yields t = (a*b + m*r)/R for some m < R,
   hence t = a*b*R^-1 (mod r) and t < r + r^2/R < 2r; the final
   conditional subtraction of r below therefore canonicalises the
   output and is part of the priced kernel.  No lazy (< 2r)
   representative ever leaves this function.
   Leaf use: delta_block and the step multipliers A_j (baby) and B_j (giant,
   B_j = a^{-delta'_j}) are stored in Montgomery form, so one call gives the
   canonical Montgomery form eR mod r of the leaf scalar e.
   Comb digits are taken from eR directly; the comb tables absorb
   the R^-1 factor (table_i[x] = [x * 2^(85i) * R^-1 mod r] Base),
   so no conversion multiplication is needed per leaf. */
void fr_montmul(fr *out, const fr *a, const fr *b){
    u64 t[5] = {0,0,0,0,0};
    for(int i=0;i<4;i++){
        u128 carry=0;
        for(int j=0;j<4;j++){
            u128 cur=(u128)t[j]+(u128)a->v[j]*b->v[i]+carry;
            t[j]=(u64)cur; carry=cur>>64;
        }
        u128 cur=(u128)t[4]+carry; t[4]=(u64)cur;
        u64 m=t[0]*RINV;
        carry=0;
        for(int j=0;j<4;j++){
            u128 c=(u128)t[j]+(u128)m*R_[j]+carry;
            t[j]=(u64)c; carry=c>>64;
        }
        cur=(u128)t[4]+carry; t[4]=(u64)cur;
        for(int j=0;j<4;j++) t[j]=t[j+1];
        t[4]=0;
    }
    /* final conditional subtraction: s = t - r, select s iff no borrow */
    u64 s[4]; u64 bor=0;
    for(int j=0;j<4;j++){
        u128 d=(u128)t[j]-R_[j]-bor;
        s[j]=(u64)d; bor=(u64)(d>>127);
    }
    u64 sel=bor^1ULL;
    for(int j=0;j<4;j++) out->v[j]=sel?s[j]:t[j];
}
