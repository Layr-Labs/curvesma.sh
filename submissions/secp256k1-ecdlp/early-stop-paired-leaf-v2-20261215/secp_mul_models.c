typedef unsigned long u64;
typedef unsigned __int128 u128;
typedef struct { u64 v[4]; } fe;
#define P0 0xfffffffefffffc2fULL
#define PP 0xd838091dd2253531ULL

/* Sparse CIOS Montgomery, R=2^256, p limbs [P0,2^64-1,2^64-1,2^64-1].
   Reduction: m=t0*PP; t += m*p; low limb becomes 0; shift.
   m*p limbs 1..3 are each m*(2^64-1), handled via __int128 expressions. */
void fe_montmul_sparse(fe *r, const fe *a, const fe *b){
    u64 t0=0,t1=0,t2=0,t3=0,t4=0;
    for(int i=0;i<4;i++){
        u128 carry=0, cur;
        cur=(u128)t0+(u128)a->v[0]*b->v[i]+carry; t0=(u64)cur; carry=cur>>64;
        cur=(u128)t1+(u128)a->v[1]*b->v[i]+carry; t1=(u64)cur; carry=cur>>64;
        cur=(u128)t2+(u128)a->v[2]*b->v[i]+carry; t2=(u64)cur; carry=cur>>64;
        cur=(u128)t3+(u128)a->v[3]*b->v[i]+carry; t3=(u64)cur; carry=cur>>64;
        t4+=(u64)carry;
        u64 m=t0*PP;
        cur=(u128)t0+(u128)m*P0; /* low limb 0 */
        carry=cur>>64;
        cur=(u128)t1+(u128)m*0xffffffffffffffffULL+carry; t1=(u64)cur; carry=cur>>64;
        cur=(u128)t2+(u128)m*0xffffffffffffffffULL+carry; t2=(u64)cur; carry=cur>>64;
        cur=(u128)t3+(u128)m*0xffffffffffffffffULL+carry; t3=(u64)cur; carry=cur>>64;
        t4+=(u64)carry;
        t0=t1; t1=t2; t2=t3; t3=t4; t4=0;
    }
    r->v[0]=t0; r->v[1]=t1; r->v[2]=t2; r->v[3]=t3;
}

/* Schoolbook product + special reduction, 2^256 = 2^32+977 =: c.
   Non-Montgomery form. Two folding rounds; final conditional
   subtraction omitted in count model (budgeted separately). */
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
    /* fold high limbs t[4..7] * c into t[0..3], carry into t[4] */
    u128 carry=0;
    for(int i=0;i<4;i++){
        u128 cur=(u128)t[i]+(u128)t[i+4]*c+carry;
        t[i]=(u64)cur; carry=cur>>64;
    }
    u64 hi=(u64)carry; /* < 2^34 */
    /* fold hi*c into low limbs */
    carry=(u128)hi*c;
    for(int i=0;i<4;i++){
        u128 cur=(u128)t[i]+(u64)carry;
        t[i]=(u64)cur; carry=(cur>>64)+(carry>>64);
        if(!carry) break;
    }
    r->v[0]=t[0]; r->v[1]=t[1]; r->v[2]=t[2]; r->v[3]=t[3];
}
