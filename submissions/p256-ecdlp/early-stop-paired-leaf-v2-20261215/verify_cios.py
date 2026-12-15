import random
p=(1<<256)-(1<<224)+(1<<192)+(1<<96)-1
MASK=(1<<64)-1
def limbs(x): return [(x>>(64*i))&MASK for i in range(4)]
def mont_sparse(a,b,track=None):
    av,bv=limbs(a),limbs(b)
    t=[0,0,0,0,0,0]  # 6 limbs, t5 is small carry limb
    for i in range(4):
        carry=0
        for j in range(4):
            cur=t[j]+av[j]*bv[i]+carry
            t[j]=cur&MASK; carry=cur>>64
        cur=t[4]+carry; t[4]=cur&MASK; t[5]+=cur>>64
        m=t[0]
        # add m*p, sparse: limb1 += m<<32 (after limb0 cancellation, carry m into limb1
        # is absorbed: t1 + m + (m<<32 - m) = t1 + (m<<32)); see analysis.md
        cur=t[1]+(m<<32); t[1]=cur&MASK; carry=cur>>64
        cur=t[2]+carry; t[2]=cur&MASK; carry=cur>>64
        adj=carry+m-(m<<32)
        cur3=t[3]+adj; t[3]=cur3&MASK
        c3=cur3>>64  # floor, magnitude up to 2^32
        cur4=t[4]+m+c3; t[4]=cur4&MASK; t[5]+=cur4>>64
        if track is not None:
            track['max_t5']=max(track['max_t5'],t[5])
        t=[t[1],t[2],t[3],t[4],t[5],0]
    return sum(t[i]<<(64*i) for i in range(5))
rng=random.Random(1)
for lim in [p,1<<256]:
    track={'max_t5':0}; maxout=0; bad=0; n=0
    for _ in range(30000):
        a=rng.randrange(lim); b=rng.randrange(lim); n+=1
        out=mont_sparse(a,b,track)
        if out%p!=(a*b*pow(1<<256,-1,p))%p: bad+=1
        maxout=max(maxout,out)
    print('lim bits',lim.bit_length(),'bad',bad,'/',n,'maxout/p',round(maxout/p,6),'max_t5',track['max_t5'])
