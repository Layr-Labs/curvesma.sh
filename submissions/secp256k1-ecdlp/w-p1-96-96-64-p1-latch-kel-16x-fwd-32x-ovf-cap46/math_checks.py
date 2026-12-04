"""Finite field and selected-X coefficient facts for the supplied proofs.
The raw Eisenstein inventory follows the denominator-clearing check accompanying
submission283cdacf. These checks establish finite algebra, not the production
pole-degree, collision, or performance arguments.
"""
def check(K=None,full=False):
    import itertools,math,time
    from fractions import Fraction as F
    from types import SimpleNamespace
    started=time.monotonic()
    if K is None:
        K=SimpleNamespace(p=int('fffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f',16),r=int('fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141',16),LAM_R=int('5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72',16),NODES=1<<58,N_CLUST=1<<48,M_G=1024,LEAVES=6,MX=12)
    def rem(a,b):
        while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
        return a
    def gcd(a,b):
        while b:a,b=b,rem(a,b)
        return a
    def polymul(a,b):
        z=0
        while b:
            if b&1:z^=a
            a<<=1;b>>=1
        return z
    def irreducible(f):
        powers=[2]
        for _ in range(10):powers.append(rem(polymul(powers[-1],powers[-1]),f))
        return powers[10]==2 and gcd(f,powers[5]^2)==1 and gcd(f,powers[2]^2)==1
    assert irreducible(0x409) and not irreducible(0x400)
    def gf(a,b):return rem(polymul(a,b),0x409)
    def rank(vs):
        piv={}
        for a in vs:
            while a:
                i=a.bit_length()-1
                if i in piv:a^=piv[i]
                else:piv[i]=a;break
        return len(piv)
    assert all(rank([gf(a,1<<i)&31 for i in range(10)])==5 for a in range(1,1024))
    assert rank([gf(1,1<<i)&15 for i in range(10)])==4
    # Low5(gf(v,m)) has 32 preimages when v!=0; v=0 is constant.
    # Count every(delta_u,delta_v) residue with the exact linear-map rank.
    counts=[]
    enumerated=0
    for v in range(1024):
        hist=[32]*32 if v else[1024]+[0]*31
        if full or v in(0,1,2,512,1023):
            observed=[0]*32
            for m in range(1024):observed[gf(v,m)&31]+=1
            assert observed==hist;enumerated+=1024
        counts.extend(hist)
    mean=F(sum(a*(a-1) for a in counts),32768)
    avg=(K.LEAVES*K.MX)**2*(1+2*mean/K.M_G**2)
    # Removing identical fullcluster pairs costsatmostN/(N-1).
    avg_distinct=avg*F(K.N_CLUST,K.N_CLUST-1)
    assert avg_distinct<9216 and K.NODES//32768==1<<43
    units=((1,0),(-1,0),(0,1),(0,-1),(-1,-1),(1,1))
    def add(a,b):return(a[0]+b[0],a[1]+b[1])
    def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
    def conj(a):return(a[0]-a[1],-a[1])
    def norm(a):return a[0]*a[0]-a[0]*a[1]+a[1]*a[1]
    def val(a):return(a[0]+a[1]*K.LAM_R)%K.r
    def ratio(a,b):
        c=mul(a,conj(b));d=norm(b);g=math.gcd(math.gcd(c[0],c[1]),d)
        return(c[0]//g,c[1]//g,d//g)
    assert(K.LAM_R*K.LAM_R+K.LAM_R+1)%K.r==0
    assert all(norm(u)==1 and mul(u,conj(u))==(1,0)for u in units)
    assert all(mul(u,v)in units for u,v in itertools.product(units,repeat=2))
    def partitions(t=(0,)):
        if len(t)==4:yield t;return
        for a in range(max(t)+2):yield from partitions(t+(a,))
    parts=list(partitions());assert len(parts)==15
    norms=set();eta=set();inventory={};invs={};zero_cases=0;eligible=0
    for k in range(1,5):
        seenQ=set();seenF=set()
        for part in parts:
            if max(part)+1!=k:continue
            for perm in itertools.permutations(range(k)):
                asg=tuple(perm[z]for z in part);sizes=[asg.count(i)for i in range(k)]
                for uu in itertools.product(units,repeat=3):
                    co=[(0,0)]*k
                    for slot,u in zip(asg,uu+((1,0),)):co[slot]=add(co[slot],u)
                    if(0,0)in co:zero_cases+=1;continue
                    for c in co:
                        n=norm(c);norms.add(n)
                        assert 1<=n<=16 and math.gcd(n,K.r)==math.gcd(n,K.p)==1 and val(c)!=0
                        assert mul(c,conj(c))==(n,0)
                    den=co[-1]
                    if den not in invs:invs[den]=pow(val(den),-1,K.r)
                    qs=tuple(ratio(c,den)for c in co[:-1]);fs=tuple(val(c)*invs[den]%K.r for c in co[:-1])
                    assert tuple((a+b*K.LAM_R)*pow(d,-1,K.r)%K.r for a,b,d in qs)==fs
                    seenQ.add(qs);seenF.add(fs)
                    if k>=3:
                        for i,j in itertools.combinations(range(k),2):
                            assert min(sizes[i],sizes[j])==1
                            a,b=co[i],co[j];unit,other=(a,b)if norm(a)==1 else(b,a)
                            assert norm(unit)==1 and norm(other)in(1,3,4)
                            eta.add(norm(mul(conj(unit),other)));eligible+=1
        assert len(seenQ)==len(seenF)=={1:1,2:78,3:252,4:216}[k]
        inventory[k]=len(seenQ)
    assert norms=={1,3,4,7,9,12,13,16} and eta=={1,3,4} and zero_cases>0
    # Restrictedgrowth partitions for2..4slots into>=2selectedpair blocks.
    assignments={}
    for k in (2,3,4):
        ps=set(tuple(p[:k])for p in parts)
        assignments[k]=sum(2**(max(t)+1)for t in ps if max(t)>=1)
    assert assignments=={2:4,3:20,4:92}
    assert max(assignments.values())<=96 and 96*sum(inventory[k]for k in(2,3,4))<65536
    fiber12=sum(1 for x in range(61) for y in range(61) if (y*y-x*x*x-7)%61==0 and 22*(y*y-15)*(y*y-34)%61==1)
    assert fiber12==12 and fiber12>6
    # Self-contained algebraic/geometric checks accompanying lemmas.md (SHX exact count,
    # Lattice Lemma basis, g/h cross-section bounds for Lemma R, and _npad 57-piece linearity).
    C0=getattr(K,'C0',(1<<32)+977)
    N64=1<<64
    shx_exact=((N64-1)*(C0-1)+math.gcd(N64,C0)-1)//2
    assert shx_exact<(1<<96)<(1<<97) and (1<<97)>3*shx_exact
    FA=getattr(K,'FA',int('114ca50f7a8e2f3f657c1108d9d44cfd9',16))
    FB=getattr(K,'FB',int('e4437ed6010e88286f547fa90abfe4c3',16))
    BETA_P=getattr(K,'BETA_P',int('7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee',16))
    assert 0<FB<FA and FA*FA-FA*FB+FB*FB==K.p
    assert (FB*BETA_P)%K.p==(FA-FB)%K.p and ((FA-FB)*BETA_P)%K.p==(-FA)%K.p
    w1,w2=(FB,FA-FB),(FA-FB,-FA)
    assert abs(w1[0]*w2[1]-w1[1]*w2[0])==K.p
    assert max(0,w1[0],w2[0],w1[0]+w2[0])-min(0,w1[0],w2[0],w1[0]+w2[0])==FA
    assert max(0,w1[1],w2[1],w1[1]+w2[1])-min(0,w1[1],w2[1],w1[1]+w2[1])==2*FA-FB
    P=F(K.p);l_test=F(345*(1<<128))
    gv=lambda v:max(F(0),P-3*v)+max(F(0),min(P,2*P-2*v)-max(v,P-v))
    hu=lambda u:max(F(0),min(u,(P-u)/2))+max(F(0),min(u,P-u/2)-(P-u))
    # Exact integrals of piecewise-linear g(v) and h(u) over [0, p] equal p^2 / 3.
    g_knots=(F(0),P/3,P/2,2*P/3,P)
    assert sum((gv(a)+gv(b))*(b-a)/2 for a,b in zip(g_knots,g_knots[1:]))==P*P/3
    assert sum((hu(a)+hu(b))*(b-a)/2 for a,b in zip(g_knots,g_knots[1:]))==P*P/3
    for t in [F(0),P/3-l_test,P/3,P/3+l_test,P/2-l_test,P/2,P/2+l_test,2*P/3-l_test,2*P/3,2*P/3+l_test,P-l_test,P]:
        assert max(F(0),P-3*t)+max(F(0),min(P,2*P-2*t)-max(t,P-t-l_test))<=gv(t)+l_test
        assert max(F(0),min(t+l_test,(P-t)/2))+max(F(0),min(t+l_test,P-t/2)-(P-t-l_test))<=hu(t)+3*l_test
    # Verify exact 4-strip horizontal-slice bound H4(t)=sum_{k=0}^3 h(t+k/4) <= 3/2 and exact L2 factor F4 = 1037/1024,
    # plus finite-prime (p0=1009) 1-interval bin-agreement identity, 2D triangle Fourier L1 bound, and Schmidt character sums.
    four_strip_knots=(F(0),P/12,P/6,P/4)
    h4=lambda t:sum(hu(t+F(k,4)*P) for k in range(4))
    assert max(h4(t) for t in four_strip_knots)==3*P/2 and all(h4(a)<=h4(b) for a,b in zip(four_strip_knots,four_strip_knots[1:]))
    int_h4_sq=sum((h4(a)**2+h4(a)*h4(b)+h4(b)**2)*(b-a)/3 for a,b in zip(four_strip_knots,four_strip_knots[1:]))
    assert F(9,4)*int_h4_sq/(P**3)==F(1037,1024)
    if hasattr(K,'F4_L2'): assert K.F4_L2==F(1037,1024)
    assert pow((-7)%K.p,(K.p-1)//3,K.p)!=1
    # Finite-prime p0=1009 = 1 mod 3 with (-7)^((p0-1)/3) != 1 mod p0: exhaustive 1-interval + Schmidt character-sum checks:
    import cmath
    p0=1009; assert p0%3==1 and pow((-7)%p0,(p0-1)//3,p0)!=1
    w0=[cmath.exp(2j*math.pi*k/p0) for k in range(p0)]
    c3=[(-1 if pow((v*v*v+7)%p0,(p0-1)//2,p0)==p0-1 else 1) for v in range(p0)]
    assert max(abs(sum(c3[v]*w0[(k*v)%p0] for v in range(p0))) for k in range(p0))<=3*math.sqrt(p0)
    for d0 in (1,7,100,503):
        c6=[c3[v]*c3[(v+d0)%p0] for v in range(p0)]
        assert max(abs(sum(c6[v]*w0[(k*v)%p0] for v in range(p0))) for k in range(p0))<=6*math.sqrt(p0)
    # Exhaustive 1-interval bin-agreement identity for 2^6 divisible by 2^4 on all p0^2 pairs (d, v):
    for d0 in range(p0):
        rem0=(4*d0)%p0; td0=rem0-p0 if 2*rem0>p0 else rem0
        for v0 in range(p0):
            lhs=((64*v0)//p0)%16==((64*((v0+d0)%p0))//p0)%16
            rhs=False if abs(td0)*16>=p0 else ((0<=(64*v0)%p0<p0-16*td0) if td0>=0 else (16*(-td0)<=(64*v0)%p0<p0))
            assert lhs==rhs
    # Exact 2D triangle partition & 2D Fourier L1-norm verification on p1 = 61 (= 6*10 + 1):
    p1=61; k1=p1//6; B1_p1=math.log(p1)+2.0; w1=[cmath.exp(2j*math.pi*k/p1) for k in range(p1)]
    T1={(v,u) for v in range(2*k1) for u in range(v+1,p1-2*v)}
    T2a={(v,u) for v in range(1,3*k1+1) for u in range(p1-v+1,p1)}
    T2b={(v,u) for v in range(3*k1+1,4*k1+1) for u in range(v+1,2*p1-2*v)}
    RM1={(v,u) for v in range(p1) for u in range(p1) if v<u and v<((-v-u)%p1)}
    assert len(T1)+len(T2a)+len(T2b)==len(RM1) and (T1|T2a|T2b)==RM1
    def l1_2d(pts):
        by_v={}; tot=0.0
        for v,u in pts: by_v.setdefault(v,[]).append(u)
        for t in range(p1):
            row={v:sum(w1[(t*u)%p1] for u in us) for v,us in by_v.items()}
            for s in range(p1): tot+=abs(sum(rv*w1[(s*v)%p1] for v,rv in row.items()))
        return tot/(p1*p1)
    B1_ex1=max(sum(abs(sum(w1[(h*x)%p1] for x in range(L))) for h in range(1,p1))/p1 for L in range(1,p1))
    assert B1_ex1<=B1_p1 and 2.0*B1_ex1*B1_ex1<math.sqrt(len(T1)) and 6.0*B1_ex1*B1_ex1<math.sqrt(len(RM1))
    assert max(l1_2d(T1),l1_2d(T2a),l1_2d(T2b))<=2.0*B1_ex1*B1_ex1 and l1_2d(RM1)<=6.0*B1_ex1*B1_ex1
    import random as _rnd_p1
    _rand_T1=set(_rnd_p1.Random(42).sample([(v,u) for v in range(p1) for u in range(p1)],len(T1)))
    assert l1_2d(_rand_T1)>2.0*B1_ex1*B1_ex1
    assert all(math.comb(max(n-1,0),2)<=math.comb(n,3) and max(n-1,0)<=math.comb(n,2) for n in range(101))
    assert all(math.comb(max(n+d-1,0),2)<=math.comb(max(n-1,0),2)+d*n+math.comb(d,2) for n in range(31) for d in range(31))
    assert all(max(n+d-1,0)-max(n-1,0)<=d*n+math.comb(d,2) for n in range(31) for d in range(31))
    # Verify 256-chain yround propagation fits inside D_SITES fiber slack (lemmas.md Section 1.4),
    # Lemma K fractional-carry witness diff_L=13 lies inside KT['F'][0][1], and keys rational sum KEY_INC+6*(167/216)==4715/36.
    yround_256_slack_ok=None
    lemma_k_carry14_ok=None
    keys_cfg_exact_ok=None
    if hasattr(K,'D_BATCH') and hasattr(K,'D_YGEN') and hasattr(K,'L_CHAIN'):
        d_sites_tight=F(K.L_CHAIN*(336*K.SHX_BAD+76*K.FOLD_BAD),K.r-1)
        d_eff=F(K.CH,K.L_CHAIN)*(d_sites_tight+K.Q2*F(6*(C0+1),K.r-1)+K.D_PAIR_INVERSE_CHAIN)+256*K.CH*K.D_YGEN
        assert d_eff<K.D_BATCH; yround_256_slack_ok=True
        # Verify 144-mode Lemma V bc+FS/FA cardinality (3 values, not 4) and exact D_M = 38,007:
        assert len({-b*(1<<64)+s*(1<<64) for b in (0,1) for s in (0,1)})==3
        assert len({-b*(1<<64)-s*(1<<64) for b in (0,1) for s in (0,1)})==3
        assert K.D_M==F(38007)
        # Verify R_PAIR madd (c <= 9, -2^64 drop) and SPLIT3_BODY FDX_U (j <= 3, -2^128 drop) exact mod-p error on boundary cases:
        for top_ in (0, 1, 5, 9):
            for lo_ in (0, (1<<64)-1, (1<<64)-top_*C0 if top_ else 0, (1<<64)-top_*C0-1 if top_ else 0):
                full_ = lo_ + (top_ << 256)
                out_ = ((lo_ + top_ * C0) & ((1<<64)-1))
                drop_ = 1 if lo_ + top_ * C0 >= (1<<64) else 0
                assert (out_ - (full_ % K.p)) % K.p == (-drop_ * (1<<64)) % K.p
        for j_ in (0, 1, 2, 3):
            for i_ in (0, 1, (1<<64)-1):
                h_ = (j_ * C0 + ((i_ * C0) >> 64))
                l_ = (i_ * C0) & ((1<<64)-1)
                assert h_ < (1<<64)
                hl_ = (h_ << 64) + l_
                for fe_ in (0, (1<<128)-1, (1<<128)-hl_ if hl_ else 0, (1<<128)-hl_-1 if hl_ else 0):
                    full_ = fe_ + ((j_ << 64) + i_) * (1<<256)
                    out_ = (fe_ + hl_) & ((1<<128)-1)
                    drop_ = 1 if fe_ + hl_ >= (1<<128) else 0
                    assert (out_ - (full_ % K.p)) % K.p == (-drop_ * (1<<128)) % K.p
        # Reconstruct a high-carry Lemma K witness against QG + 3-window BT W_BT=(109,109,38).
        w_=0x41350fe923b9bad5747d058d014e30be1d6394e42f1b0938fff8ba355cb603c0
        c1_=0x6c5882100711056aafffffffffffffd2d;c2_=0xf80d19531cb3c8a2ffffffffffffffe1
        M64=(1<<64)-1;M256=(1<<256)-1
        y0_=(w_+((w_>>192)*C0>>64))&M256
        a_,q_,cc_,d_=w_&M64,(w_>>64)&M64,(w_>>128)&M64,(w_>>192)&M64
        bt_=lambda dk:((BETA_P*dk)%K.p+((((BETA_P*dk)%K.p)*C0+(1<<255))>>256))&M256
        y1_=(bt_((q_<<64)+(a_&((1<<45)-1)))+bt_((cc_<<128)+((d_>>19)<<211))+bt_(((d_&((1<<19)-1))<<192)+((a_>>45)<<45)))&M256
        qgl=lambda M,y:((((M&M64)*((y>>64)&M64))>>64)+(M&M64)*((y>>128)&M64)+((((M>>64)&M64)*(y&M64))>>64)+((M>>64)&M64)*((y>>64)&M64)+((M>>128)&M64)*(y&M64))&M64
        exl_=((((c1_+BETA_P*c2_)*w_)%K.p)<<128)//K.p&M64
        dl_=((exl_-((qgl(c1_,y0_)+qgl(c2_,y1_))&M64)+(1<<63))%(1<<64))-(1<<63)
        assert dl_==13 and K.KT['F'][0][1][0]<=dl_<=K.KT['F'][0][1][1]; lemma_k_carry14_ok=True
        assert K.KEY_INC+6*F(167,216)==F(4715,36); keys_cfg_exact_ok=True
    # SQ_TBL W=(30,113,113) exact polarization constants, bias bounds, and gcd(2c, 2^64) divisibility identity:
    sq_k0=(pow(2,60,K.p)-pow(2,173,K.p))%K.p; sq_k1=(pow(2,286,K.p)-pow(2,173,K.p))%K.p; sq_k2=pow(2,173,K.p)
    assert (sq_k0+sq_k2)%K.p==pow(2,60,K.p) and (sq_k1+sq_k2)%K.p==pow(2,286,K.p)
    assert (1<<28)*C0>((1<<30)-1)**2 and ((1<<31)+2+(1<<28))*C0<(1<<64)
    assert all((1<<31)%(1<<(v2+1))==0 and (1<<(v2+1))*((1<<31)//(1<<(v2+1)))==(1<<31) for v2 in range(30))
    # Exhaustive reduced-width verification (16-bit limb, c in [1,2^6), 2c < 2^7): every c has EXACTLY 2^7 bad z_i!
    assert all(sum(1 for zi in range(1<<16) if ((2*c*zi)&0xffff)>=(1<<16)-(1<<7))==(1<<7) for c in range(1,1<<6))
    # Exhaustive finite-prime p_s = 1039 (p_s == 7 mod 12, -7 non-cube) verification of Weil/Jacobi N([0,L)) character-sum bound:
    ps_=1039; assert ps_%12==7 and pow((-7)%ps_,(ps_-1)//3,ps_)!=1
    by_A_=[0]*ps_
    for xv_ in range(ps_):
        Av_=(xv_*xv_*xv_+7)%ps_
        if Av_==0: by_A_[0]+=1
        elif pow(Av_,(ps_-1)//2,ps_)==1: by_A_[Av_]+=2
    # Exact character-sum identity on A not in {0, 7}: #pts(A) == (1 + chi2(A))*(1 + chi3(A-7) + chi3^2(A-7))
    for Av_ in range(1,ps_):
        if Av_==7: continue
        c2_=1 if pow(Av_,(ps_-1)//2,ps_)==1 else -1
        c3_=(3 if pow((Av_-7)%ps_,(ps_-1)//3,ps_)==1 else 0)
        assert by_A_[Av_]==(1+c2_)*c3_
    # Non-trivial Weil individual character-sum cancellation across all h in [1, p_s): |S(h)| <= 7*sqrt(p_s) << p_s,
    # plus exact per-L Dirichlet-kernel completion bound (all strictly tighter than trivial cardinality p_s):
    w_ps_=[cmath.exp(2j*math.pi*k/ps_) for k in range(ps_)]
    max_S_ps_=max(abs(sum((by_A_[Av_]-1)*w_ps_[(h_*Av_)%ps_] for Av_ in range(ps_))) for h_ in range(1,ps_))
    assert max_S_ps_<=7.0*math.sqrt(ps_) and 7.0*math.sqrt(ps_)<ps_/4.0
    sin_inv_ps_=[1.0/math.sin(math.pi*h_/ps_) for h_ in range(1,ps_)]
    B1_ps_upper_=sum(sin_inv_ps_)/ps_
    B1_ps_=math.log(ps_)+2.0; assert B1_ps_upper_<=B1_ps_
    max_B1_ps_L_=max(sum(abs(math.sin(math.pi*h_*L_/ps_))*sin_inv_ps_[h_-1] for h_ in range(1,ps_))/ps_ for L_ in range(1,ps_))
    assert max_B1_ps_L_<=B1_ps_upper_
    bound_ps_=7.0*math.sqrt(ps_)*max_B1_ps_L_+2.0; assert bound_ps_<ps_; acc_ps_=0
    for L_ in range(1,ps_+1):
        acc_ps_+=by_A_[L_-1]
        assert abs(acc_ps_-L_)<=bound_ps_ and abs(acc_ps_-L_)<=7.0*math.sqrt(ps_)
    # Exact Y <-> -Y indicator disjointness on [0, p) x (0, p): 1[w<v]+1[w-v>=C0]<=1 and 1[w+v>=2^256]+1[w+v<p]<=1
    for w_,v_ in ((0,1),(C0,1),(K.p-1,1),(K.p-1,K.p-1),(1<<255,1<<254),(K.p-C0,C0),(C0-1,1)):
        assert (1 if w_<v_ else 0)+(1 if w_+K.p-v_>=(1<<256) else 0)<=1
        assert (1 if w_+v_>=(1<<256) else 0)+(1 if w_<K.p-v_ else 0)<=1
    # Exact real-error cancellation check (QG+KEC+KFC+NETS+LJ0C on 600 random + corner vectors vs ERRH9/ERRL9):
    real_err_9_ok=None
    if hasattr(K,'ERRH9') and hasattr(K,'ERRL9'):
        import random as _rnd
        assert pow(7,(K.p-1)//2,K.p)!=1
        _r9=_rnd.Random(20261204); _M64=(1<<64)-1; _M128=(1<<128)-1; _M256=(1<<256)-1; _BT=(1,BETA_P,(BETA_P*BETA_P)%K.p)
        _qgh=lambda M,y:((((M&_M64)*((y>>128)&_M64))>>64)+(M&_M64)*((y>>192)&_M64)+((((M>>64)&_M64)*((y>>64)&_M64))>>64)+((M>>64)&_M64)*((y>>128)&_M64)+((M>>128)&_M64)*((y>>64)&_M64))&_M64
        _qgl=lambda M,y:((((M&_M64)*((y>>64)&_M64))>>64)+(M&_M64)*((y>>128)&_M64)+((((M>>64)&_M64)*(y&_M64))>>64)+((M>>64)&_M64)*((y>>64)&_M64)+((M>>128)&_M64)*(y&_M64))&_M64
        _t128=lambda v:((v%K.p)<<128)//K.p
        _bt3=lambda w:((((BETA_P*(((w>>64)&_M64)<<64|(w&((1<<45)-1))))%K.p+((((BETA_P*(((w>>64)&_M64)<<64|(w&((1<<45)-1))))%K.p)*C0+(1<<255))>>256))&_M256)+(((BETA_P*((((w>>128)&_M64)<<128)|((w>>211)<<211)))%K.p+((((BETA_P*((((w>>128)&_M64)<<128)|((w>>211)<<211)))%K.p)*C0+(1<<255))>>256))&_M256)+(((BETA_P*(((((w>>192)&((1<<19)-1))<<192)|(((w>>45)&((1<<19)-1))<<45))))%K.p+((((BETA_P*(((((w>>192)&((1<<19)-1))<<192)|(((w>>45)&((1<<19)-1))<<45))))%K.p)*C0+(1<<255))>>256))&_M256))&_M256
        def _nets1(a,c,e,g,w0,w2):
            x0=(c+2*a)&_M64; a=(a-g)&_M64; c=(c-w0)&_M64; t0=(w0-a)&_M64; t2=(e-c)&_M64; a=(a-t2)&_M64; w2=(a-w2)&_M64; g=(g+w2)&_M64; w2=(w2-x0)&_M64; a=(a+2*w0)&_M64; c=(c-g)&_M64; g=(g+2*e)&_M64
            return ((a,c,(~(a+c))&_M64),(w2,t2,(~(w2+t2))&_M64),(g,t0,(~(g+t0))&_M64))
        for _tr in range(600):
            _cn=_tr>=300
            _ws=[_r9.choice((1,K.p-1,(_M64<<192)|_r9.randrange(1<<20),_r9.randrange(1,K.p))) if _cn else _r9.randrange(1,K.p) for _ in range(3)]
            _cs=[(_r9.choice((-C_,C_,0,-1,1)) if _cn else _r9.randint(-C_,C_), _r9.choice((0,_M128,_r9.randrange(1<<128))) if _cn else _r9.randint(0,_M128)) for C_ in (K.C_E,K.C_FG,K.C_FG)]
            _ktv=[]
            for _w,(_c1,_c2) in zip(_ws,_cs):
                _y0=(_w+((((_w>>211)<<19)*C0)>>64))&_M256; _y1=_bt3(_w); _y2=(_y0+_y1)&_M256; _c3=_c1-_c2
                _p1h,_p1l,_p2h,_p2l,_p3h,_p3l=_qgh(_c1,_y0),_qgl(_c1,_y0),_qgh(_c2,_y1),_qgl(_c2,_y1),_qgh(_c3,_y2),_qgl(_c3,_y2)
                _ktv.append(((_p1l+_p2l)&_M64,(_p1h+_p2h)&_M64,(_p3l-_p1l)&_M64,(_p3h-_p1h)&_M64))
            _xY,_xX=_r9.randrange(1,K.p),_r9.randrange(1,K.p)
            _k0,_k1,_kf0,_kf1=_t128(_xY),_t128(BETA_P*_xY),_t128(_xX),_t128(BETA_P*_xX)
            _e0l,_e0h,_e1l,_e1h=(_ktv[0][0]-_k0)&_M64,(_ktv[0][1]-(_k0>>64))&_M64,(_ktv[0][2]-_k1)&_M64,(_ktv[0][3]-(_k1>>64))&_M64
            _f0l,_f0h,_f1l,_f1h=(_ktv[1][0]+_kf0)&_M64,(_ktv[1][1]+(_kf0>>64))&_M64,(_ktv[1][2]+_kf1)&_M64,(_ktv[1][3]+(_kf1>>64))&_M64
            _Ho=_nets1(_f0h,_f1h,_e0h,_e1h,_ktv[2][1],_ktv[2][3]); _Lo=_nets1(_f0l,_f1l,_e0l,_e1l,_ktv[2][0],_ktv[2][2])
            _vE=((_cs[0][0]+BETA_P*_cs[0][1])*_ws[0]-_xY)%K.p; _vF=(-((_cs[1][0]+BETA_P*_cs[1][1])*_ws[1]+_xX))%K.p; _vG=((_cs[2][0]+BETA_P*_cs[2][1])*_ws[2])%K.p
            for _t,_o in enumerate((2,2,0)):
                for _i in range(3):
                    _m=_o+_i; _te=_t128(_BT[_m%3]*_vE+_BT[(_m+_t)%3]*_vF+_BT[(_m+2*_t+1)%3]*_vG)
                    _dh=(((_te>>64)-_Ho[_t][_i]+(1<<63))%(1<<64))-(1<<63); _dl=(((_te&_M64)-_Lo[_t][_i]+(1<<63))%(1<<64))-(1<<63)
                    assert K.ERRH9[_t][_i][0]<=_dh<=K.ERRH9[_t][_i][1] and K.ERRL9[_t][_i][0]<=_dl<=K.ERRL9[_t][_i][1]
        real_err_9_ok=True
    return dict(all_checks_pass=True,pair_inverse_fiber_counterexample=dict(p=61,A0=15,A1=34,inverse=22,fiber=fiber12,wrong_six_bound_rejected=True),lemmas_algebra_checks=dict(shx_exact_lt_2p96_lt_2p97=True,lattice_basis_det_p=True,lemma_r_gh_integrals_p2_over_3=True,lemma_r_strip_bounds_checked=12,four_strip_F4_1037_over_1024_verified=True,finite_prime_p1009_schmidt_and_1interval_ok=True,finite_prime_p1039_weil_jacobi_ok=True,y_neg_y_involution_disjoint_ok=True,real_error_cancellation_9slot_ok=real_err_9_ok,ovf_combinatorial_identities_verified=True,yround_256_slack_ok=yround_256_slack_ok,lemma_k_carry14_ok=lemma_k_carry14_ok,keys_cfg_rational_sum_ok=keys_cfg_exact_ok,sq_tbl_gcd_and_bias_ok=True),gf_polynomial=0x409,gf_nonzero_multiplier_rank_checks=1023,gf_residue_pairs=len(counts),gf_projection_enumerated_products=enumerated,GF_pool_size=K.NODES//32768,nonsingleton_bound_numerator=str(avg_distinct.numerator),nonsingleton_bound_denominator=str(avg_distinct.denominator),nonsingleton_bound_lt_9216=True,normalized_inventory=inventory,raw_norms=sorted(norms),eta_norms=sorted(eta),eligible_two_slot_choices=eligible,zero_coefficient_cases_excluded=zero_cases,partition_member_counts=assignments,union_assignment_allowance=65536,degree_bound=6*(1+max(eta)),controls=dict(reducible_polynomial_detected=True,rank3_projection_detected=True),scope='Finitefield/ring/inventory/algebraic facts only; production divisor and probability arguments remain analytic.',seconds=time.monotonic()-started)

if __name__=='__main__':
    import json,sys
    cfg=json.loads(sys.stdin.read()or'{}')
    print(json.dumps(check(full=bool(cfg.get('full',False))),sort_keys=True))
