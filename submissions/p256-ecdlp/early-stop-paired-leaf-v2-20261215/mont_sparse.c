typedef unsigned long u64;
typedef unsigned __int128 u128;
typedef struct { u64 v[4]; } fe;
// Montgomery multiplication R=2^256, p limbs LE:
// p = [2^64-1, 2^32-1, 0, 2^64-2^32+1], p' = -p^{-1} mod 2^64 = 1
// CIOS with sparse reduction step derived in analysis.md:
// m=t0; t1 += m<<32; t2 += carry; t3 += carry + m - (m<<32); t4 += m + carry/borrow
void fe_montmul_sparse(fe *r, const fe *a, const fe *b){
    u64 t0=0,t1=0,t2=0,t3=0,t4=0;
    for(int i=0;i<4;i++){
        u64 bi=b->v[i];
        u128 cur;
        cur=(u128)t0+(u128)a->v[0]*bi; t0=(u64)cur; u64 carry=(u64)(cur>>64);
        cur=(u128)t1+(u128)a->v[1]*bi+carry; t1=(u64)cur; carry=(u64)(cur>>64);
        cur=(u128)t2+(u128)a->v[2]*bi+carry; t2=(u64)cur; carry=(u64)(cur>>64);
        cur=(u128)t3+(u128)a->v[3]*bi+carry; t3=(u64)cur; carry=(u64)(cur>>64);
        t4+=carry;
        u64 m=t0;
        cur=(u128)t1+((u128)m<<32); t1=(u64)cur; carry=(u64)(cur>>64);
        cur=(u128)t2+carry; t2=(u64)cur; carry=(u64)(cur>>64);
        // t3 += carry + m - (m<<32), signed adjustment
        __int128 adj=(__int128)carry + (__int128)m - ((__int128)m<<32);
        __int128 cur3=(__int128)t3+adj;
        t3=(u64)cur3;
        long long c3 = (long long)(cur3>>64); /* floor, |c3| <= 2^32 */
        __int128 cur4=(__int128)t4 + m + c3; t4=(u64)cur4;
        t0=t1; t1=t2; t2=t3; t3=t4; t4=0;
    }
    r->v[0]=t0; r->v[1]=t1; r->v[2]=t2; r->v[3]=t3;
}
