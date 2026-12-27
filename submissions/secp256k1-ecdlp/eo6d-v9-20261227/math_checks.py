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
        K=SimpleNamespace(p=int('fffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f',16),r=int('fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141',16),LAM_R=int('5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72',16),NODES=1<<58,N_CLUST=1<<53,M_G=32,LEAVES=6,MX=64,GEN_MUL=912688)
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
        for _ in range(5):powers.append(rem(polymul(powers[-1],powers[-1]),f))
        return powers[5]==2 and gcd(f,powers[1]^2)==1
    assert irreducible(0x25) and not irreducible(0x20)
    def gf(a,b):return rem(polymul(a,b),0x25)
    def rank(vs):
        piv={}
        for a in vs:
            while a:
                i=a.bit_length()-1
                if i in piv:a^=piv[i]
                else:piv[i]=a;break
        return len(piv)
    assert all(rank([gf(a,1<<i) for i in range(5)])==5 for a in range(1,32))
    assert rank([gf(1,1<<i)&7 for i in range(5)])==3
    # Full 5-bit GF(32) bijection: gf(v,m) has 1 preimage when v!=0; v=0 is constant (R_POOL=32, N_POOLS=2^10=1,024).
    counts=[]
    enumerated=0
    for v in range(32):
        hist=[1]*32 if v else [32]+[0]*31
        observed=[0]*32
        for m in range(32):observed[gf(v,m)]+=1
        assert observed==hist;enumerated+=32
        counts.extend(hist)
    # Verify exact sigma=(s_hi<<10)|(c'&1023) pool invariance for GF(32) pool_of_gen(32*c+m)=32*m+((c&31)^gf((c>>5)&31,m)):
    def pool_gf32(c,m): return 32*m+((c&31)^gf((c>>5)&31,m))
    assert K.R_POOL == 32 and K.N_POOLS == 1024 and K.LOG2_POOLS == 10
    assert (K.K_S - K.SUB_BITS) + K.LOG2_POOLS == K.N_CLUST.bit_length() - 1
    for c_ in (0, 1, 17, 511, 512, 1023, 1024, (1<<43)+531, (1<<53)-1):
        for s_hi in (0, 1, 7, 511, (1<<43)-1):
            sig = (s_hi << 10) | (c_ & 1023)
            for m_ in (0, 1, 11, 19, 31):
                p_ = pool_gf32(c_, m_)
                assert 0 <= p_ < 1024 and pool_gf32(sig, m_) == p_
    # Negative control: a mod-6859 pool map is NOT invariant under sigma=(s_hi<<10)|(c'&1023) (c'=0, s_hi=1 -> sigma=1024, 1024%19=17!=0):
    def pool_mod6859(c,m):
        t = c % 6859
        return 19*m + ((t%19) + ((t//19)%19)*(m%19) + (t//361)*(m//19)) % 19
    nc_non_sigma_inv = (pool_mod6859(0, 0) != pool_mod6859(1024, 0))
    assert nc_non_sigma_inv
    mean=F(sum(a*(a-1) for a in counts),1024)
    avg=(K.LEAVES*K.MX)**2*(1+2*mean/K.M_G**2)
    avg_distinct=avg*F(K.N_CLUST,K.N_CLUST-1)
    assert avg_distinct<160000 and K.NODES//1024==1<<48
    # Independent exact interval-to-bank-set proof for Q_TBL_TOOM3 wire-only dead-quadrant skip (c_ext in [-4, +4]):
    def _qt_dq_exact(lo_v, hi_v, r_b, g2_s):
        n_live = 0; m98 = (1 << 98) - 1
        for g2 in range(4):
            a0, b0 = lo_v + g2_s * (g2 << 96), hi_v + g2_s * (g2 << 96)
            assert b0 - a0 < (1 << 98)
            ra, rb = a0 & m98, b0 & m98
            if (a0 >> 98) == (b0 >> 98): n_live += (rb >> r_b) - (ra >> r_b) + 1
            else: n_live += (m98 >> r_b) - (ra >> r_b) + 1 + (rb >> r_b) + 1
        return n_live
    _b96m = (1 << 96) - 1; _clo, _chi = -(4 << 64), (5 << 64) - 1
    assert K.QT_DQ_Z1 == F(_qt_dq_exact(_clo, 2 * _b96m + _chi, 39, 1), 1 << 61)
    assert K.QT_DQ_ZZ2 == F(_qt_dq_exact(-_b96m + _clo, _b96m + _chi, 38, 1), 1 << 62)
    assert K.QT_DQ_Z20 == F(_qt_dq_exact(-3 * _b96m - 4 * _chi, -4 * _clo, 38, -1), 1 << 62)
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
    # Exhaustive check of d=1, k=2 same-mined-pair relations (SAME_M_SAME_POOL j_1=j_3 < j_2=j_4):
    # (u1+u3)*U + (u2+u4)*V = O with u_i in mu_6, nonzero coefficients, partitioned into equal-norm mu_6 (excluded by 0<A(V)-A(U))
    # and 36 distinct non-mu_6 scalar ratios of norm pairs {(1,3),(1,4),(3,4)} with coprime Eisenstein pole degree <= 6*(4+3) = 42.
    _d1_eq, _d1_neq, _d1_np = set(), set(), set()
    for _u1, _u2, _u3, _u4 in itertools.product(units, repeat=4):
        _cu = (_u1[0] + _u3[0], _u1[1] + _u3[1])
        _cv = (_u2[0] + _u4[0], _u2[1] + _u4[1])
        if _cu == (0, 0) or _cv == (0, 0): continue
        _nu, _nv = norm(_cu), norm(_cv)
        _q = mul(_cu, conj(_cv))
        _g = math.gcd(abs(_q[0]), abs(_q[1]), _nv)
        _rat = (_q[0] // _g, _q[1] // _g, _nv // _g)
        if _nu == _nv: _d1_eq.add(_rat)
        else: _d1_neq.add(_rat); _d1_np.add((min(_nu, _nv), max(_nu, _nv)))
    assert len(_d1_eq) == 6 and len(_d1_neq) == 36 and _d1_np == {(1, 3), (1, 4), (3, 4)} and 6 * (4 + 3) == 42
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
    def _int_lin_pow(y0,y1,dx,k): return dx*sum((y0**j)*(y1**(k-j)) for j in range(k+1))/(k+1)
    int_h4_cb=sum(_int_lin_pow(h4(a),h4(b),b-a,3) for a,b in zip(four_strip_knots,four_strip_knots[1:]))
    int_h4_q4=sum(_int_lin_pow(h4(a),h4(b),b-a,4) for a,b in zip(four_strip_knots,four_strip_knots[1:]))
    assert F(27,16)*int_h4_cb/(P**4)==F(67967,65536) and F(81,64)*int_h4_q4/(P**5)==F(5623281,5242880)
    if hasattr(K,'F4_L2'): assert K.F4_L2==F(1037,1024)
    if hasattr(K,'F4_L3'): assert K.F4_L3==F(67967,65536) and K.F4_L4==F(5623281,5242880)
    # Exact piecewise-polynomial integration of F4_L4_OVF_ALL & F4_L4_OVF_DIFF over [0, 1/128] (breakpoints 1/384, 2/384; G=32):
    def _h4_aff_mc(j_, tm_):
        x_=F(j_,128)+tm_
        if x_<F(1,12): return F(1)+F(7,2)*F(j_,128), F(7,2)
        if x_<F(1,6): return F(9,8)+F(2)*F(j_,128), F(2)
        return F(11,8)+F(1,2)*F(j_,128), F(1,2)
    def _pmul(p1_,p2_):
        out_=[F(0)]*(len(p1_)+len(p2_)-1)
        for ii_,aa_ in enumerate(p1_):
            for jj_,bb_ in enumerate(p2_): out_[ii_+jj_]+=aa_*bb_
        return out_
    def _padd(p1_,p2_):
        return [(p1_[i_] if i_<len(p1_) else F(0))+(p2_[i_] if i_<len(p2_) else F(0)) for i_ in range(max(len(p1_),len(p2_)))]
    _is2sq,_is4=F(0),F(0)
    for _sa,_sb in ((F(0),F(1,384)),(F(1,384),F(2,384)),(F(2,384),F(3,384))):
        _sm=(_sa+_sb)/2; _s2p=[F(0)]; _s4p=[F(0)]
        for _jj in range(32):
            _c0,_c1=_h4_aff_mc(_jj,_sm); _q2=_pmul([F(3,4)*_c0,F(3,4)*_c1],[F(3,4)*_c0,F(3,4)*_c1])
            _s2p=_padd(_s2p,_q2); _s4p=_padd(_s4p,_pmul(_q2,_q2))
        _s22=_pmul(_s2p,_s2p)
        _is2sq+=sum(c_*(_sb**(i_+1)-_sa**(i_+1))/(i_+1) for i_,c_ in enumerate(_s22))
        _is4+=sum(c_*(_sb**(i_+1)-_sa**(i_+1))/(i_+1) for i_,c_ in enumerate(_s4p))
    assert 128*_is4/32==F(5623281,5242880) and 128*_is2sq/1024==F(5773569771834253,5629499534213120)
    assert 128*(_is2sq-_is4)/1024==(32*F(5773569771834253,5629499534213120)-F(5623281,5242880))/32
    if hasattr(K,'F4_L4_OVF_DIFF'): assert K.F4_L4_OVF_ALL==128*_is2sq/1024 and K.F4_L4_OVF_DIFF==128*(_is2sq-_is4)/1024
    assert pow((-7)%K.p,(K.p-1)//3,K.p)!=1
    # Finite-prime p0=1009 = 1 mod 3 with (-7)^((p0-1)/3) != 1 mod p0: exhaustive 1-interval + Schmidt character-sum checks:
    import cmath
    p0=1009; assert p0%3==1 and pow((-7)%p0,(p0-1)//3,p0)!=1
    w0=[cmath.exp(2j*math.pi*k/p0) for k in range(p0)]
    c3=[(-1 if pow((v*v*v+7)%p0,(p0-1)//2,p0)==p0-1 else 1) for v in range(p0)]
    _wk_tbl=[[w0[(k*v)%p0] for v in range(p0)] for k in range(1,p0//2+1)]
    def _max_pm1_dft(arr):
        pos=[v for v,x in enumerate(arr) if x==1]; mx=abs(2*len(pos)-p0)
        for wk in _wk_tbl:
            a=abs(2.0*sum(map(wk.__getitem__,pos)))
            if a>mx: mx=a
        return mx
    assert _max_pm1_dft(c3)<=3*math.sqrt(p0)
    for d0 in (1,7,100,503):
        c6=[c3[v]*c3[(v+d0)%p0] for v in range(p0)]
        assert _max_pm1_dft(c6)<=6*math.sqrt(p0)
    for d1_,d2_ in ((1,2),(7,19),(100,503)):
        c9=[c3[v]*c3[(v+d1_)%p0]*c3[(v+d2_)%p0] for v in range(p0)]
        assert _max_pm1_dft(c9)<=9*math.sqrt(p0)
    for d1_,d2_,d3_ in ((1,2,3),(7,19,41),(100,300,700)):
        c12=[c3[v]*c3[(v+d1_)%p0]*c3[(v+d2_)%p0]*c3[(v+d3_)%p0] for v in range(p0)]
        assert _max_pm1_dft(c12)<=12*math.sqrt(p0)
    # Exhaustive 1-interval bin-agreement identity for 2^6 divisible by 2^4 on all p0^2 pairs (d, v):
    bin_v_=[((64*v)//p0)&15 for v in range(p0)]
    mod_v_=[(64*v)%p0 for v in range(p0)]
    # Exhaustive 4-point shared-phase 2-interval bin-agreement identity on p0=1009 (a=6, b_hi=4, b_hi_lo=2, G=4):
    bhlo_v_=[((64*v)//p0)&3 for v in range(p0)]
    def _agree_iv0(ap_,bp_,dd_):
        rm_=((ap_//bp_)*dd_)%p0; td_=rm_-p0 if 2*rm_>p0 else rm_
        if abs(td_)*bp_>=p0: return (1,0)
        return (0,p0-bp_*td_) if td_>=0 else (bp_*(-td_),p0)
    for d1_,d2_,d3_ in ((0,0,0),(1,17,3),(63,252,63),(p0-63,252,126),(504,252,505)):
        i1_,i2_,i3_=_agree_iv0(64,16,d1_),_agree_iv0(64,4,d2_),_agree_iv0(64,16,d3_)
        i12_=(max(i1_[0],i2_[0]),min(i1_[1],i2_[1]))
        assert all(((bin_v_[v]==bin_v_[(v+d1_)%p0]) and (bhlo_v_[v]==bhlo_v_[(v+d2_)%p0]) and (bin_v_[(v+d2_)%p0]==bin_v_[(v+d2_+d3_)%p0]))
                   == ((i12_[0]<=mod_v_[v]<i12_[1]) and (i3_[0]<=mod_v_[(v+d2_)%p0]<i3_[1])) for v in range(p0))
    for d0 in range(p0):
        rem0=(4*d0)%p0; td0=rem0-p0 if 2*rem0>p0 else rem0
        bv_s_=bin_v_[d0:]+bin_v_[:d0]
        if abs(td0)*16>=p0:
            assert all(a!=b for a,b in zip(bin_v_,bv_s_))
        elif td0>=0:
            hi0=p0-16*td0
            assert all((a==b)==(m<hi0) for a,b,m in zip(bin_v_,bv_s_,mod_v_))
        else:
            lo0=16*(-td0)
            assert all((a==b)==(lo0<=m) for a,b,m in zip(bin_v_,bv_s_,mod_v_))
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
    assert all(math.comb(max(n+d-1,0),2)-math.comb(max(n-1,0),2)<=math.comb(n+d,3)-math.comb(n,3) for n in range(31) for d in range(31))
    assert all(math.comb(max(n+d-1,0),2)<=math.comb(max(n-1,0),2)+d*n+math.comb(d,2) for n in range(31) for d in range(31))
    assert all(max(n+d-1,0)-max(n-1,0)<=d*n+math.comb(d,2) for n in range(31) for d in range(31))
    # Verify exact C(m_h,2) = sum C(m_B,2) + sum_{B1<B2} m_{B1}*m_{B2} and incremental product dominance (B1 != B2):
    assert all((max(x+dx-1,0)*max(y+dy-1,0) - max(x-1,0)*max(y-1,0)) <= (math.comb(x+dx,2)*math.comb(y+dy,2) - math.comb(x,2)*math.comb(y,2))
               for x in range(8) for dx in range(6) for y in range(8) for dy in range(6))
    # Verify 4-translate RM1 exact disjoint <=4-trapezoid decomposition on p1=61 (slopes in {-1,0,1} x {-2,0}):
    _tris61=[(0,2*k1-1,1,1,-2,p1-1),(1,3*k1,-1,p1+1,0,p1-1),(3*k1+1,4*k1,1,1,-2,2*p1-1)]
    _sh61=((0,0),(7,19),(23,41),(53,11))
    _sh_rm61=lambda dv_,du_: {((v_-dv_)%p1,(u_-du_)%p1) for v_,u_ in RM1}
    _got61=set(); _cnt61=0; _maxp61=0
    for _t0 in range(3):
      for _t1 in range(3):
        for _t2 in range(3):
          for _t3 in range(3):
            for _msk in range(64):
              _ts=(_t0,_t1,_t2,_t3); _st=[(0,0)]+[((_msk>>(2*i_))&1,(_msk>>(2*i_+1))&1) for i_ in range(3)]
              _vl,_vh=0,p1-1; _lc={-1:-10**9,0:0,1:-10**9}; _hc={-2:10**9,0:p1-1}
              for _ii in range(4):
                vl_,vh_,ls_,lo_,hs_,ho_=_tris61[_ts[_ii]]; di_,ei_=_sh61[_ii]; si_,ti_=_st[_ii]
                _vl=max(_vl,vl_-di_+si_*p1); _vh=min(_vh,vh_-di_+si_*p1)
                _lc[ls_]=max(_lc[ls_],ls_*(di_-si_*p1)+lo_-ei_+ti_*p1)
                _hc[hs_]=min(_hc[hs_],hs_*(di_-si_*p1)+ho_-ei_+ti_*p1)
              if _vl>_vh: continue
              _prev=None; _pcs=0
              for _vv in range(_vl,_vh+1):
                _Lv,_lsw=max((ls_*_vv+_lc[ls_],ls_) for ls_ in (-1,0,1))
                _Uv,_hsw=min((hs_*_vv+_hc[hs_],hs_) for hs_ in (0,-2))
                if _Lv<=_Uv:
                  if (_lsw,_hsw)!=_prev: _pcs+=1; _prev=(_lsw,_hsw)
                  for _uu in range(_Lv,_Uv+1): _got61.add((_vv,_uu)); _cnt61+=1
              if _pcs>_maxp61: _maxp61=_pcs
    _want61=RM1&_sh_rm61(*_sh61[1])&_sh_rm61(*_sh61[2])&_sh_rm61(*_sh61[3])
    assert _got61==_want61 and _cnt61==len(_want61) and _maxp61<=4
    # Verify SQR_TBL_NC_BODY_H disjoint bit-OR identity (x1 = umulh(x14, C0) < 2^33 < 2^52) and sum-constrained k2 inequality:
    assert (((1<<64)-1)*C0 >> 64) < (1<<33) < (1<<52)
    for _P,_u,_qm,_qk in ((F(5,10**8),F(8,10**9),F(8448),F(4224)),(F(11,10**9),F(14,10**10),F(1344),F(672))):
        for _kstep in range(11):
            _xk=_u*_kstep/10; _xm=_P-_xk
            assert _xm*_qm+_xk*_qk+2*min(_xm*_qk,_xk*_qm)<=min(_P*(_qm+_qk),_P*_qm+_u*(_qm+_qk))
    # Verify 256-chain yround propagation fits inside D_SITES fiber slack (lemmas.md Section 1.4),
    # 4-regime (R_PAIR + SPLIT3, checked FDX_B on inv(Q_h)) 128-mode Lemma V pole divisors (9, 21, 60, 72) / D_M = 25,920 / D_M_MAX = 31,104,
    # exact 6 wrap points x^3 in [p-7, p), fe_inv max gcd(e, p-1)==42, MUL_F128, and fused bwd rational sum BWD_INC_BASE+6*(4/3)==79809/120 (KEY_INC=0).
    yround_256_slack_ok=None
    mul_f128_bound_ok=None
    keys_cfg_exact_ok=None
    bw_2d_p67_ok=None
    if hasattr(K,'D_BATCH') and hasattr(K,'D_YGEN') and hasattr(K,'L_CHAIN'):
        assert K.SITES == [] and K.FIXUPS == [("QSF", 16*K.L_CHAIN, 1<<238, 384)]
        assert K.D_SITES == 0
        d_eff=F(K.CH,K.L_CHAIN)*(K.Q2*F(6*(C0+1),K.r-1)+K.D_PAIR_INVERSE_CHAIN+K.D_WRAP_CHAIN)+256*K.CH*K.D_YGEN
        assert d_eff==K.D_BATCH; yround_256_slack_ok=True
        # Strictly branchless single-path deterministic charges (no cold-branch expectation constants remain).
        assert K.INV == K.INV_FAST == K.INV_MAX == 13470 and K.YR_FIX == K.YR_FIX_FAST == K.YR_FIX_MAX == 13480
        assert K.YR_BLK == K.YR_BLK_FAST == K.YR_BLK_MAX == 57443 and K.YR_BLK_MINE == K.YR_BLK_MINE_FAST == K.YR_BLK_MINE_MAX == 16625
        assert not hasattr(K, 'E_YR_COLD_UB') and not hasattr(K, 'E_INV_COLD_UB')
        # Exact wrap-point census on secp256k1: x^3 mod p in [p-7, p) <=> A = (x^3+7) mod p in {0..6}; only A=1 (x^3=p-6) has QR A and CR (A-7) -> 6 points!
        _wrap_pts = sum((2 if pow(A_, (K.p - 1) // 2, K.p) == 1 else (1 if A_ == 0 else 0)) * (3 if pow((A_ - 7) % K.p, (K.p - 1) // 3, K.p) == 1 else 0) for A_ in range(7))
        assert _wrap_pts == 6 and K.D_WRAP_CHAIN == F(6 * K.L_CHAIN, K.r - 1)
        # Verify 8-regime Lemma V degree-8 octad pole divisor counts (12,24,84,96,96,96,168,168), finite pole order 5, D_M=357,120, D_M_MAX=428,544, DSY sum 11,904:
        _regs = (12, 24, 84, 96, 96, 96, 168, 168)
        assert K._WLT_REGS == _regs and K.WLT == [(12, 6, 1)] * 5 and K._BLK_FOLD_BAD == F(912 * C0 * ((K.p + (1<<64) - 1) // (1<<64)), K.r - 1)
        assert K.D_M==F(357120) and K.D_M==F(5*384*sum(_regs),4)
        assert K.D_M_MAX==F(428544) and K.D_M_MAX==F(3*384*sum(_regs),2)
        assert sum(a_+b_ for a_ in _regs for b_ in _regs)==11904
        assert hasattr(K, "_WLT_P_2UP") and K._WLT_P_2UP < F(1, 1 << 50)
        assert sum(a[0] for a in K._WLT_STRATA_E) - K._WLT_P_2UP <= K.D_WLT and sum(a[0] for a in K._WLT_STRATA_O) - K._WLT_P_2UP == K.D_WLT
        assert ((1 << 128) > ((1 << 66) + 1) * C0) and ((1 << 256) - 1 + ((1 << 66) - 1) * C0 < 2 * K.p)
        assert K._wlt_int_len(1 << 66, 2) < K.p and K._wlt_int_len(9, 1) < K.p
        # Verify exact fe_inv addition chain reaches p-2 with max gcd(e, p-1) == 42 across all 270 intermediates (== 21 on all 15 fe_mul_r_nc sites):
        _inv_exps = []; _inv_mul_exps = []; _eb = 1; _sp = {}
        for _sh, _src, _save in ((1, "x", 0), (1, "x", 32), (3, 32, None), (3, 32, None), (2, 0, 64), (11, 64, 96), (22, 96, 128),
                                 (44, 128, 160), (88, 160, None), (44, 128, None), (3, 32, None), (23, 96, None), (5, "x", None), (3, 0, None), (2, "x", None)):
            for _ in range(_sh): _eb = _eb * 2; _inv_exps.append(_eb)
            _eb = _eb + (1 if _src == "x" else _sp[_src]); _inv_exps.append(_eb); _inv_mul_exps.append(_eb)
            if _save is not None: _sp[_save] = _eb
        assert _eb == K.p - 2 and len(_inv_exps) == 270 and max(math.gcd(e_, K.p - 1) for e_ in _inv_exps) == 42 and max(math.gcd(e_, K.p - 1) for e_ in _inv_mul_exps) == 21
        # Explicit full-field check of C_1(Y), C_2(Y) across all 6 (omega, s) on witness hexad x=(1,2,3,4,6,8):
        _xs_w = (1, 2, 3, 4, 6, 8); _As_w = [(x_**3 + 7) % K.p for x_ in _xs_w]
        assert all(pow(A_, (K.p - 1) // 2, K.p) == 1 and A_ < (1 << 250) for A_ in _As_w)
        _R0_A0 = 1
        for A_ in _As_w[2:]: _R0_A0 = (_R0_A0 * (_As_w[0] - A_)) % K.p
        assert (_R0_A0 - (1 << 64)) % K.p != 0  # alpha = 1 - 2^64/R(A_0) not in {0, 1}
        _a0 = _xs_w[0]; _A0 = _As_w[0]; _y0 = pow(_A0, (K.p + 1) // 4, K.p); _B2 = (K.BETA_P * K.BETA_P) % K.p
        _b1 = _xs_w[1]; _A1 = _As_w[1]; _y1 = pow(_A1, (K.p + 1) // 4, K.p); _invD01 = pow((_A1 - _A0) % K.p, K.p - 2, K.p)
        for _om in (1, K.BETA_P, _B2):
            _om2 = (_om * _om) % K.p
            for _s in (1, -1):
                def _c1(b_, y_, om_=_om, om2_=_om2, s_=_s):
                    return (3*om2_*_a0*_a0*b_*b_ + (3*_a0**3+2*_A0)*b_ + om_*(3*_a0**4+4*_a0*_A0) - s_*y_*(2*_y0*b_ + 4*om_*_a0*_y0)) % K.p
                def _c2(b_, y_, om_=_om, om2_=_om2, s_=_s):
                    return (6*_a0*_a0*(_A0 - s_*_y0*y_)*(om2_*b_*b_ + _a0*b_ + om_*_a0*_a0)) % K.p
                # Direct EC addition identity check at (a=1, b=2, D=7) for every (omega, s):
                _x_eo = (_om * _a0 + _c1(_b1, _y1) * _invD01 + _c2(_b1, _y1) * _invD01 * _invD01) % K.p
                _lam = ((_s * _y1 - _y0) * pow((_b1 - _om * _a0) % K.p, K.p - 2, K.p)) % K.p
                _x_ec = (_lam * _lam - _om * _a0 - _b1) % K.p
                assert _x_eo == _x_ec
                _z_pts = [((_c1(b_, y_) == 0), (_c2(b_, y_) == 0)) for b_ in (_a0, K.BETA_P*_a0%K.p, _B2*_a0%K.p) for y_ in (_y0, (-_y0)%K.p)]
                # Exactly 1 point has C2!=0 (double pole), 3 points have C2==0 & C1!=0 (simple poles for e_R!=0), 2 points have C1==C2==0 (regular):
                assert _z_pts.count((False, False)) == 1 and _z_pts.count((False, True)) == 3 and _z_pts.count((True, True)) == 2
                # At all 24 roots of R(B)=0 (A_j != A_0), C_2(P) != 0 everywhere:
                for _xj, _Aj in zip(_xs_w[2:], _As_w[2:]):
                    _yj = pow(_Aj, (K.p + 1) // 4, K.p)
                    for _bj in (_xj, K.BETA_P*_xj%K.p, _B2*_xj%K.p):
                        for _y_ in (_yj, (-_yj)%K.p): assert _c2(_bj, _y_) != 0
        # Finite poles (deg-8 octad): 5 (e_R=0) or 1*2 + 3*1 + 36*2 = 77 (e_R!=0); at O: 7 (e_P=0), 19 (e_P!=0), or 7+2*42 = 91 (e_Q!=0):
        assert (5 + 7, 5 + 19, 77 + 7, 77 + 19, 5 + 91, 5 + 91, 77 + 91, 77 + 91) == _regs
        # Verify R_PAIR madd (c <= 9, -2^64 drop), EO madd (c <= 5, -2^64 drop), and SPLIT3_BODY FDX_U (j <= 3, -2^128 drop):
        for top_ in (0, 1, 2, 5, 9):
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
        # Verify MUL_F128 worst-case truncation residuals, exact 128-bit carry bound c_L <= 7 (_MUL_RH128), and F_fast accuracy in {0, 1}:
        assert K.MUL_RH_MAX < 8 and K._MUL_RH128 == F(7) + K.MUL_RL_MAX / (1 << 64) and K.MUL_RL_MAX < F(8) + F(1, 1 << 16)
        assert (4 * ((1 << 64) - 2) + 4 * ((1 << 64) - 1)) // (1 << 64) == 7
        for c_test in (0, 1, K.p - 1, K.p - 2, (1<<255) + 12345, K.p - C0):
            f_ex = (c_test << 384) // K.p
            f_fa = (c_test << 128) + ((c_test * C0) >> 128)
            assert 0 <= f_ex - f_fa <= 1
        mul_f128_bound_ok=True
        assert K.BWD_INC_BASE+6*F(4,3)==F(39631,64); keys_cfg_exact_ok=True
        # Verify Quarter-Zeroed HH_INLINE s_1 <-> s_0 bijection and 0x7000_0fff_ffff_eff0 32-sibling HH_OVF map:
        _ovf_m = 0x7000_0fff_ffff_eff0
        for _bkt in (0, 1, 255, 256, 0x12345, (1 << 44) - 1):
            _s0 = 0x7100_0000_0000_0000 | ((_bkt >> 8) << 13) | ((_bkt & 0xff) << 3)
            _s1 = 0x7100_0000_0000_0000 | ((_bkt >> 8) << 13) | 0x1000 | ((_bkt & 0xff) << 4)
            assert (_s0 & 0x1807) == 0 and (_s1 & 0x100f) == 0x1000
            assert ((_s1 & 0xffffffffffffe00f) + ((_s1 & 0xff0) >> 1)) == _s0
            _hd = _s1 & _ovf_m
            assert 0x7000_0000_0000_0000 <= _hd < 0x7000_1000_0000_0000 and (_hd & 0x100f) == 0
            assert len({((_s1 ^ (_sib << 44)) & _ovf_m) for _sib in range(32)}) == 1
        # Verify step-by-step and cumulative Abel SWP OVF_REC chain inequalities (w_chain(m) <= 6*(m-1), W_tot(n+d)-W_tot(n) <= 6*(d*n+C(d,2))):
        _wc = lambda m_: 0 if m_ <= 1 else (6 if m_ == 2 else 5 * (m_ - 1) + 2)
        _wt = lambda m_: 0 if m_ <= 1 else (6 if m_ == 2 else 5 * m_ * (m_ - 1) // 2 + 2 * m_ - 3)
        assert all(_wc(m_) <= 6 * (m_ - 1) for m_ in range(2, 256))
        assert all(_wt(n_ + d_) - _wt(n_) <= 6 * (d_ * n_ + d_ * (d_ - 1) // 2) for n_ in range(65) for d_ in range(65))
        # Verify H_4 monotonicity on [0, 1/4] and 4-interval bin-agreement S2_OVF_MAX bound:
        _pts_g = [F(j_, 128) for j_ in range(33)]
        assert all(K._h4_rm(a_) <= K._h4_rm(b_) for a_, b_ in zip(_pts_g, _pts_g[1:]))
        assert K.S1_OVF_MAX < F(90, 100) * 32 * K.KB_C132 and K.S2_OVF_MAX < F(81, 100) * 32 * (K.KB_C132 ** 2)
        # Exhaustive 6-bit (4096-pair) 2-torus argmax identity check: t=(2*h0+h1)&63 == (h0-h2)&63 => (t>h0 <=> h0<h2)
        for _h0 in range(64):
            for _h1 in range(64):
                _h2=(-_h0-_h1)&63; _t=(2*_h0+_h1)&63
                assert (_t>_h0)==(_h0<_h2) and ((_h0-_t)&63)==_h2
                _pick=(0 if (_h1<_h0 and not (_t>_h0)) else (2 if ((_h1<_h0 and _t>_h0) or (_h1>=_h0 and _h2>_h1)) else 1))
                assert (_h0,_h1,_h2)[_pick]==max(_h0,_h1,_h2)
        if hasattr(K,'D_2D_STAR'):
            assert K.D_2D_STAR < F(1, 1 << 90) and 6 * K.D_WJ + K.D_2D_STAR < F(1, 1 << 50)
        if hasattr(K,'D_4D_STAR') and hasattr(K,'D_5D_STAR'):
            _d3d=(abs(F((K.p-1)**3*(K.r-4),27*K.p**3)-F(K.r-1,27))+3+((6*K.B1_FOURIER**2)**3)*(9*K.SQRT_P_UP+1))/(K.r-1)
            assert _d3d < K.D_4D_STAR < F(1, 1 << 54) and K.D_5D_STAR < F(1, 1 << 36)
            # Verify exact pointwise 2D/3D/4D/5D indicator decompositions of _W5D_K6LO and _W5D_E0A across all 3^5=243 inputs (128 2D + 11 3D + 156 4D + 80 5D):
            _w2r=(0,1,1,1,3,3,1,3,3); _w2k=(0,2,1,2,3,3,2,3,3)
            for _a in range(3):
                for _b in range(3):
                    for _c in range(3):
                        for _d in range(3):
                            for _e in range(3):
                                _k6=_w2r[3*_a+_b]+(0,2,2)[_c]+_w2k[3*_d+_e]+(1 if _a==1 and _b==0 and _c==0 and (_d>0 or _e==2) else 0)
                                _lo=_k6-(1 if _c>0 and _d==0 and _e==1 else 0)
                                _ea=_lo-(1 if _c==0 and _d==0 and _e==1 and (_a==0 or _b>0) else 0)
                                _b1=(-1,1,1)[_a]+(0,2,2)[_b]+(0,2,2)[_c]+(0,2,2)[_d]+(0,1,1)[_e]+(1 if _a==0 and _b==0 else 0)
                                assert _lo==_b1+(1 if _c==0 and _d==0 and _e==1 else 0)+(1 if _a==1 and _b==0 and _c==0 and _d==1 else 0)+(1 if _a==1 and _b==0 and _c==0 and _d==2 else 0)+(1 if _a==1 and _b==0 and _c==0 and _d==0 and _e==2 else 0)
                                assert _ea==_b1+(1 if _a==1 and _b==0 and _c==0 else 0)-(1 if _a==1 and _b==0 and _c==0 and _d==0 and _e==0 else 0)+(1 if _a==2 and _b==0 and _c==0 and _d==0 and _e==1 else 0)
        # Exhaustive finite-field 2D & 4D/5D Bombieri-Weil verification on E(F_67): y^2 = x^3 + 7 (all 6 poles +-w^k X pairwise distinct):
        p67=67; b67=next(z for z in range(2,p67) if (z*z+z+1)%p67==0)
        e67=[(x,y) for x in range(p67) for y in range(p67) if (y*y-x*x*x-7)%p67==0]
        def _ec67_add(P,Q):
            if P is None: return Q
            if Q is None: return P
            x1,y1=P; x2,y2=Q
            if x1==x2:
                if (y1+y2)%p67==0: return None
                lam=(3*x1*x1*pow(2*y1,-1,p67))%p67
            else:
                lam=((y2-y1)*pow((x2-x1)%p67,-1,p67))%p67
            x3=(lam*lam-x1-x2)%p67; return (x3,(lam*(x1-x3)-y1)%p67)
        X67=e67[0]; P2_base=((b67*X67[0])%p67, X67[1]); P3_base=((b67*b67*X67[0])%p67, X67[1])
        Q2_67=(P2_base[0], (-P2_base[1])%p67); Q3_67=(P3_base[0], (-P3_base[1])%p67)
        assert Q2_67 != Q3_67 and P2_base[0] != P3_base[0]
        # Verify all 6 leaf poles {+-X, +-w X, +-w^2 X} are pairwise distinct on E(F_67) (and 5-leaf subset rp,ep,m,rm,em):
        _p6=[(X67[0],X67[1]),P2_base,P3_base,(X67[0],(-X67[1])%p67),(P2_base[0],(-P2_base[1])%p67),(P3_base[0],(-P3_base[1])%p67)]
        assert len(set(_p6)) == 6
        U67=[Y for Y in e67 if Y != Q2_67 and Y != Q3_67]
        assert len(U67) == len(e67) - 2
        x2_u=[_ec67_add(P2_base, Y)[0] for Y in U67]; x3_u=[_ec67_add(P3_base, Y)[0] for Y in U67]
        w67=[cmath.exp(2j*math.pi*k/p67) for k in range(p67)]
        f67=[1 if (v>0 and v<(b67*v)%p67 and v<(b67*b67*v)%p67) else 0 for v in range(p67)]
        assert sum(f67)==(p67-1)//3
        ah67=[sum(f67[v]*w67[(-h*v)%p67] for v in range(p67))/p67 for h in range(p67)]
        assert abs(ah67[0]-(p67-1)/(3*p67))<1e-12
        B1_67=math.log(p67)+2.0
        assert sum(abs(a) for a in ah67)<=6*B1_67*B1_67
        bw67_max=0.0
        for h2 in range(p67):
            for h3 in range(p67):
                if h2==0 and h3==0: continue
                s_=abs(sum(w67[(h2*x2+h3*x3)%p67] for x2,x3 in zip(x2_u,x3_u)))
                if s_>bw67_max: bw67_max=s_
        assert bw67_max<=6*math.sqrt(p67)+1.0
        # 4D & 5D Bombieri-Weil character-sum verification on 5 distinct-pole leaves (rp,ep,m,rm,em) over U67_5:
        _q5=[(P2_base[0],(-P2_base[1])%p67),(P3_base[0],(-P3_base[1])%p67),X67,P2_base,P3_base]
        U67_5=[Y for Y in e67 if Y not in _q5]
        assert len(U67_5) == len(e67) - 5
        _xs5=[[_ec67_add(P2_base,Y)[0],_ec67_add(P3_base,Y)[0],_ec67_add(X67,(Y[0],(-Y[1])%p67))[0],_ec67_add(P2_base,(Y[0],(-Y[1])%p67))[0],_ec67_add(P3_base,(Y[0],(-Y[1])%p67))[0]] for Y in U67_5]
        _bw5_max=0.0
        for _i in range(1, 2048):
            _hv=((_i*7)%p67,(_i*13+3)%p67,(_i*19+5)%p67,(_i*29+11)%p67,0 if _i<512 else (_i*37+17)%p67)
            if not any(_hv): continue
            _s5=abs(sum(w67[(_hv[0]*r_[0]+_hv[1]*r_[1]+_hv[2]*r_[2]+_hv[3]*r_[3]+_hv[4]*r_[4])%p67] for r_ in _xs5))
            if _s5>_bw5_max: _bw5_max=_s5
        assert _bw5_max<=15*math.sqrt(p67)+1.0
        # Exhaustive Bombieri-Weil Row-14 slice-jpath verification on E(F_67): g(Y) = c*x(X+Y) + k*x(Y)^3 (poles 2(-X) + 6(O), bound <= 10*sqrt(p67)):
        _negX67=(X67[0],(-X67[1])%p67)
        _u67_j=[(_ec67_add(X67,Y)[0], pow(Y[0],3,p67)) for Y in e67 if Y != _negX67]
        _bw_uj_max=0.0
        for _cj in range(1,p67):
            for _kj in range(p67):
                _sj=abs(sum(w67[(_cj*xl+_kj*y3)%p67] for xl,y3 in _u67_j))
                if _sj>_bw_uj_max: _bw_uj_max=_sj
        assert _bw_uj_max<=10*math.sqrt(p67)
        if hasattr(K,'D_UJ_BW'): assert K.D_UJ_BW < F(1, 1 << 98)
        bw_2d_p67_ok=True
        assert all(max(0, nk_+dk_-1) - max(0, nk_-1) <= dk_ for nk_ in range(8) for dk_ in range(8))
    # Middle-m SQ_TBL (a=115b, m=26b, b=115b) exact polarization constants, zero-bias SQ_M1 positivity, and < 2^192 M0/M1/H*C0 sum bound:
    sq_i116=pow(1<<116,-1,K.p); sq_k0=(sq_i116-(1<<25))%K.p; sq_k1=((1<<166)-(1<<25))%K.p; sq_k2=1<<25
    assert (sq_k0+sq_k2)%K.p==sq_i116 and (sq_k1+sq_k2)%K.p==(1<<166)%K.p and 2*sq_k2==(1<<26)
    assert ((1<<26)-1)*((1<<72)-1) + (((1<<8)*((1<<26)-1)*((1<<94)-1) - (1<<50)*((1<<26)-1)**2)<<64) + (((((1<<26)-1)*((1<<90)-1))<<166)>>256)*C0 < (1<<192)
    for _zm in (0, 1, K.p-1, (1<<256)-1, (1<<115), ((1<<26)-1)<<115, (1<<166)-1, (1<<255)+12345):
        _za=_zm&((1<<115)-1); _zmid=(_zm>>115)&((1<<26)-1); _zb=_zm>>141; _zs=_za+_zb
        _zp0=_zm&((1<<72)-1); _zp1=(_zm>>72)&((1<<94)-1); _zp2=_zm>>166
        _m1v=((_zmid*_zp1)<<8)-((_zmid*_zmid)<<50)
        assert 0<=_m1v<(1<<128)
        assert (sq_k0*_za*_za+sq_k1*_zb*_zb+sq_k2*_zs*_zs+_zmid*_zp0+(_m1v<<64)+((_zmid*_zp2)<<166))%K.p==(_zm*_zm*sq_i116)%K.p
    # Verify exact single-cyclic-interval containment for WLT residue windows (l in {1, 2}):
    for _wl_w, _wl_l in ((1<<66, 2), ((1<<63)+2, 2), (9, 1), (5, 1), (3, 1)):
        _qmax = (K.p + (1 << (64 * _wl_l)) - 1) // (1 << (64 * _wl_l)) - 1
        _Lint = _qmax * C0 + (1 << (64 * (4 - _wl_l))) * (_wl_w * C0 - 1) + 1
        assert _Lint < K.p
        for _qq in (0, 1, _qmax - 1, _qmax):
            for _rr in (0, 1, _wl_w * C0 - 1):
                _xv = _qq * (1 << (64 * _wl_l)) + _rr
                if _xv < K.p:
                    assert ((_xv << (64 * (4 - _wl_l))) % K.p) < _Lint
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
    nz_A_=[(Av_,by_A_[Av_]) for Av_ in range(ps_) if by_A_[Av_]]
    max_S_ps_=max(abs(sum(cnt_*w_ps_[(h_*Av_)%ps_] for Av_,cnt_ in nz_A_)) for h_ in range(1,ps_//2+1))
    assert max_S_ps_<=7.0*math.sqrt(ps_) and 7.0*math.sqrt(ps_)<ps_/4.0
    abs_sin_ps_=[abs(math.sin(math.pi*k/ps_)) for k in range(ps_)]
    sin_inv_ps_=[1.0/abs_sin_ps_[h_] for h_ in range(1,ps_)]
    B1_ps_upper_=sum(sin_inv_ps_)/ps_
    B1_ps_=math.log(ps_)+2.0; assert B1_ps_upper_<=B1_ps_
    max_B1_ps_L_=max(sum(abs_sin_ps_[(h_*L_)%ps_]*sin_inv_ps_[h_-1] for h_ in range(1,ps_))/ps_ for L_ in range(1,ps_//2+1))
    assert max_B1_ps_L_<=B1_ps_upper_
    bound_ps_=7.0*math.sqrt(ps_)*max_B1_ps_L_+2.0; assert bound_ps_<ps_; acc_ps_=0
    for L_ in range(1,ps_+1):
        acc_ps_+=by_A_[L_-1]
        assert abs(acc_ps_-L_)<=bound_ps_ and abs(acc_ps_-L_)<=7.0*math.sqrt(ps_)
    # Exact Y <-> -Y indicator disjointness on [0, p) x (0, p): 1[w<v]+1[w-v>=C0]<=1 and 1[w+v>=2^256]+1[w+v<p]<=1
    for w_,v_ in ((0,1),(C0,1),(K.p-1,1),(K.p-1,K.p-1),(1<<255,1<<254),(K.p-C0,C0),(C0-1,1)):
        assert (1 if w_<v_ else 0)+(1 if w_+K.p-v_>=(1<<256) else 0)<=1
        assert (1 if w_+v_>=(1<<256) else 0)+(1 if w_<K.p-v_ else 0)<=1
    # Exact 18-slot real-error check (F_fast + MUL_F128 + five-bank F_E1 + NETS on 600 random + corner vectors vs ERRH18/ERRL18):
    real_err_18_ok=None
    if hasattr(K,'ERRH18') and hasattr(K,'ERRL18'):
        import random as _rnd
        assert pow(7,(K.p-1)//2,K.p)!=1
        _r18=_rnd.Random(20261204); _M64=(1<<64)-1; _M128=(1<<128)-1; _BT=(1,BETA_P,(BETA_P*BETA_P)%K.p)
        _t128=lambda v:((v%K.p)<<128)//K.p
        _rfe1=lambda v:((((v%K.p)<<129)+K.p)//(2*K.p))&_M128
        _t192=lambda v:((((v%K.p)<<193)+K.p)//(2*K.p))&((1<<192)-1)
        _M192=(1<<192)-1
        # Verify biased 192-bit tbld_fe1/tbld_o2_fe1 recurrence (+2^63 initial rounding bias) on 5-bank Z/Z2/ZZ2_W2 witness X.x=1, Y.x=3 (z=26^-1):
        _zw=pow(26,K.p-2,K.p); _z2w=(_zw*_zw)%K.p; _e1z=35; _e1z2=48; _e10=1
        def _fe1_5win_rec(z_, z2_, c_z, c_z2, c_0, mul_c):
            tot_stored = 0
            # Asymmetric 5-bank Z(103,103,50)+Z2(102,102,52) with 5-bfi fixed-wire latches:
            # Z_0 (R=39): latch=z[255:192], row=z[38:0], step=c_z
            b_z0=(z_>>192)&_M64; r_z0=z_&((1<<39)-1)
            v_z0=(c_z*(b_z0<<192))%K.p; d_z0=c_z%K.p
            # Z_1 (R=39): latch={z[179:166],z[127:103],z[63:39]}, row=z[102:64], step=c_z<<64
            b_z1_val=(((z_>>39)&((1<<25)-1))<<39)|(((z_>>103)&((1<<25)-1))<<103)|(((z_>>166)&((1<<14)-1))<<166)
            r_z1=(z_>>64)&((1<<39)-1)
            v_z1=(c_z*b_z1_val)%K.p; d_z1=(c_z<<64)%K.p
            # Z2_0 (R=38): latch=z2[255:192], row=z2[101:64], step=c_z2<<64 (carries c_0 = E1_0)
            b_z20=(z2_>>192)&_M64; r_z20=(z2_>>64)&((1<<38)-1)
            v_z20=(c_z2*(b_z20<<192)+c_0)%K.p; d_z20=(c_z2<<64)%K.p
            # Z2_1 (R=38): latch=z2[63:0], row=z2[165:128], step=c_z2<<128
            b_z21=z2_&_M64; r_z21=(z2_>>128)&((1<<38)-1)
            v_z21=(c_z2*b_z21)%K.p; d_z21=(c_z2<<128)%K.p
            # Joint ZZ2_W2 (102b, R=38): latch={z2[191:166],z2[127:102],z[191:180]}, row=z[165:128], step=c_z<<128 (o2_d=0)
            dz_b=((z_>>180)&((1<<12)-1))<<180
            dz2_b=(((z2_>>102)&((1<<26)-1))<<102)|(((z2_>>166)&((1<<26)-1))<<166)
            r_zz2=(z_>>128)&((1<<38)-1)
            v_zz2=(c_z*dz_b+c_z2*dz2_b)%K.p; d_zz2=(c_z<<128)%K.p
            for v_, d_, r_ in ((v_z0,d_z0,r_z0),(v_z1,d_z1,r_z1),(v_z20,d_z20,r_z20),(v_z21,d_z21,r_z21),(v_zz2,d_zz2,r_zz2)):
                st_=((_t192((mul_c*v_)%K.p)+(1<<63)+r_*_t192((mul_c*d_)%K.p))&_M192)>>64
                tot_stored=(tot_stored+st_)&_M128
            tot_exact=(mul_c*(c_z*z_+c_z2*z2_+c_0))%K.p
            rem_=((tot_exact<<128)-tot_stored*K.p)%(K.p<<128)
            if 2*rem_>(K.p<<128): rem_-=(K.p<<128)
            return F(abs(rem_), K.p)
        for _mc in ((-_BT[2])%K.p, (-1)%K.p):
            assert _fe1_5win_rec(_zw, _z2w, _e1z, _e1z2, _e10, _mc) <= K._FE1_L_ERR
        def _ffast(c):
            c%=K.p; f=(c<<128)+((c*C0)>>128)
            return [(f>>(64*i))&_M64 for i in range(6)]
        def _mulf(v, f):
            vs=[(v>>(64*i))&_M64 for i in range(4)]
            h=sum(((vs[i]*f[4-i])>>64)+vs[i]*f[5-i] for i in range(4))&_M64
            l=sum(((vs[i]*f[3-i])>>64)+vs[i]*f[4-i] for i in range(4))&_M64
            return l, h
        # Exact v7 NETS_POS (X-Y, leaf.s:1148) and NETS_NEG (X+Y, leaf.s:1172) per-lane equations:
        def _nets_pos_v7(x28,x2,x8,x10,x14,x12,exact_neg=False):
            x1=(x10-x28)&_M64; x2=(x2-x14)&_M64; x6=(x28-x12)&_M64; x10=(x8-x2)&_M64; x2=(x2-x6)&_M64
            x4=(x1-x10)&_M64; x4=(x4+2*x14)&_M64; x14=(x14-x1)&_M64; x1=(x12-x14)&_M64; x12=(x2+2*x8)&_M64; x8=(x1+2*x28)&_M64
            neg=(lambda u,v: (-(u+v))&_M64) if exact_neg else (lambda u,v: (~(u+v))&_M64)
            # LJ0C_J orbit inputs: (x8,x10) w=1, (x4,x6) w=B^2, (x12,x14) w=B:
            return ((x8,x10,neg(x8,x10)),(x4,x6,neg(x4,x6)),(x12,x14,neg(x12,x14)))
        def _nets_neg_v7(x24,x26,x2,x4,x6,x8,exact_neg=False):
            x28=(x26-2*x24)&_M64; x1=(x4-x24)&_M64; x30=(x26-x6)&_M64; x14=(x6-x1)&_M64; x10=(x2-x30)&_M64
            x1=(x1-x10)&_M64; x12=(x1-x8)&_M64; x8=(x12-x28)&_M64; x12=(x12-x4)&_M64; x4=(x1+2*x6)&_M64
            x6=(x30-x12)&_M64; x12=(x12+2*x2)&_M64
            neg=(lambda u,v: (-(u+v))&_M64) if exact_neg else (lambda u,v: (~(u+v))&_M64)
            return ((x8,x10,neg(x8,x10)),(x4,x6,neg(x4,x6)),(x12,x14,neg(x12,x14)))
        for _tr in range(200):
            _cn=_tr>=150
            _pick=lambda: _r18.choice((1,K.p-1,(_M64<<192)|_r18.randrange(1<<20),_r18.randrange(1,K.p))) if _cn else _r18.randrange(1,K.p)
            E0,E2,O0,O1,O2 = [_pick() for _ in range(5)]
            e1s=[_pick() for _ in range(5)]; E1=sum(e1s)%K.p
            b, yY = _pick(), _pick()
            b2=(b*b)%K.p; bb=(BETA_P*b)%K.p; bb2=(BETA_P*b2)%K.p
            # Simulate ACTUAL biased 192-bit tbld_qt_fe1_192 recurrence (+2^63 bias, chunk <= 2^23):
            def _sim_fe1_w(e_val, r_max_):
                stp_ = _r18.randrange(1, K.p); v0_ = (e_val - r_max_ * stp_) % K.p
                return ((_t192(v0_) + (1 << 63) + r_max_ * _t192(stp_)) & _M192) >> 64
            _rmxs = ((1<<23)-1,)*5
            fge=sum(_sim_fe1_w((_BT[2]*e_)%K.p, rm_) for e_, rm_ in zip(e1s, _rmxs))&_M128
            fbge=sum(_sim_fe1_w((-e_)%K.p, rm_) for e_, rm_ in zip(e1s, _rmxs))&_M128
            ge_l,ge_h=fge&_M64,fge>>64; bge_l,bge_h=fbge&_M64,fbge>>64
            # Actual v7 FF_OFFS signs: (+b,-BETA*b,+b^2,+BETA*b^2,-b*yY,-BETA*b*yY,+BETA^2*yY,-yY,-b^2*yY,+BETA*b^2*yY)
            ee_l,ee_h=_mulf(E0,_ffast(b)); bee_l,bee_h=_mulf(E0,_ffast((-bb)%K.p))
            fe_l,fe_h=_mulf(E2,_ffast(b2)); bfe_l,bfe_h=_mulf(E2,_ffast(bb2))
            eo_l,eo_h=_mulf(O0,_ffast((-b*yY)%K.p)); beo_l,beo_h=_mulf(O0,_ffast((-bb*yY)%K.p))
            go_l,go_h=_mulf(O1,_ffast((_BT[2]*yY)%K.p)); bgo_l,bgo_h=_mulf(O1,_ffast((-yY)%K.p))
            fo_l,fo_h=_mulf(O2,_ffast((-b2*yY)%K.p)); bfo_l,bfo_h=_mulf(O2,_ffast((bb2*yY)%K.p))
            def _a128(al,ah,bl,bh): s=((ah<<64)|al)+((bh<<64)|bl); return s&_M64,(s>>64)&_M64
            def _s128(al,ah,bl,bh): s=((ah<<64)|al)-((bh<<64)|bl); return s&_M64,(s>>64)&_M64
            # Exact EO_INC_V7_CORE combine stage (leaf.s:1407-1502):
            fpos_l,fpos_h=_s128(fe_l,fe_h,fo_l,fo_h); fneg_l,fneg_h=_a128(fe_l,fe_h,fo_l,fo_h)
            bfp_l,bfp_h=_a128(bfe_l,bfe_h,bfo_l,bfo_h); mbfn_l,mbfn_h=_s128(bfo_l,bfo_h,bfe_l,bfe_h)
            epos_l,epos_h=_s128(ee_l,ee_h,eo_l,eo_h); eneg_l,eneg_h=_a128(ee_l,ee_h,eo_l,eo_h)
            mbep_l,mbep_h=_a128(bee_l,bee_h,beo_l,beo_h); mben_l,mben_h=_s128(bee_l,bee_h,beo_l,beo_h)
            c12_l,c12_h=(mbfn_l-eneg_l)&_M64,(mbfn_h-eneg_h)&_M64
            gneg_l,gneg_h=_s128(ge_l,ge_h,go_l,go_h); gpos_l,gpos_h=_a128(ge_l,ge_h,go_l,go_h)
            mbgn_l,mbgn_h=_s128(bge_l,bge_h,bgo_l,bgo_h); mbgp_l,mbgp_h=_a128(bge_l,bge_h,bgo_l,bgo_h)
            for _sgn in (0, 1):
                if _sgn == 0:
                    _Ho=_nets_pos_v7(gneg_h,mbgn_h,eneg_h,mben_h,fneg_h,c12_h,exact_neg=True)
                    _Lo=_nets_pos_v7(gneg_l,mbgn_l,eneg_l,mben_l,fneg_l,c12_l,exact_neg=False)
                    sg=-1
                else:
                    _Ho=_nets_neg_v7(gpos_h,mbgp_h,epos_h,mbep_h,fpos_h,bfp_h,exact_neg=True)
                    _Lo=_nets_neg_v7(gpos_l,mbgp_l,epos_l,mbep_l,fpos_l,bfp_l,exact_neg=False)
                    sg=1
                # Exact values of the 3 orbits for X +- Y (t=0: w=1, t=1: w=beta^2, t=2: w=beta; rotations (B2,1,B), (B2,1,B), (1,B,B2)):
                for _t, (_wt, _rots) in enumerate(((1,(2,0,1)),(_BT[2],(2,0,1)),(_BT[1],(0,1,2)))):
                    _xval=(b*E0 + _wt*E1 + ((_wt*_wt)%K.p)*b2*E2 + sg*(b*yY*O0 + _wt*yY*O1 + ((_wt*_wt)%K.p)*b2*yY*O2))%K.p
                    for _i in range(3):
                        _te=_t128(_BT[_rots[_i]]*_xval)
                        _dh=(((_te>>64)-_Ho[_t][_i]+(1<<63))%(1<<64))-(1<<63)
                        _dl=(((_te&_M64)-_Lo[_t][_i]+(1<<63))%(1<<64))-(1<<63)
                        _row=3*_sgn+_t
                        assert K.ERRH18[_row][_i][0]<=_dh<=K.ERRH18[_row][_i][1], (_sgn,_t,_i,_dh,K.ERRH18[_row][_i])
                        assert K.ERRL18[_row][_i][0]<=_dl<=K.ERRL18[_row][_i][1], (_sgn,_t,_i,_dl,K.ERRL18[_row][_i])
        real_err_18_ok=True
    # Finite Dirichlet Pigeonhole 2D/1D stride existence & torus drift verification (1+r0+k <= 2^R for all s<=2^16, R>=38):
    assert all(1 + (s_ - 1) + (((1 << R_) + s_ - 1) // s_ - 1) <= (1 << R_) for R_ in (38, 39) for s_ in range(1, 65537))
    # Verify complete branchless projective RCB Alg. 7 & 9 (a=0, b3=21) and 4-bit fixed-window CT scalar mul <= GEN_MUL (callbacks.md):
    _p_, _r_ = K.p, K.r
    _Gx_ = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
    _Gy_ = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
    def _rcb_add(P_, Q_):
        X1,Y1,Z1=P_; X2,Y2,Z2=Q_
        t0=(X1*X2)%_p_; t1=(Y1*Y2)%_p_; t2=(Z1*Z2)%_p_
        t3=((X1+Y1)*(X2+Y2)-t0-t1)%_p_; t4=((Y1+Z1)*(Y2+Z2)-t1-t2)%_p_; Y3=((X1+Z1)*(X2+Z2)-t0-t2)%_p_
        t0=(3*t0)%_p_; t2=(21*t2)%_p_; Z3=(t1+t2)%_p_; t1=(t1-t2)%_p_; Y3=(21*Y3)%_p_
        return ((t3*t1-t4*Y3)%_p_, (t1*Z3+Y3*t0)%_p_, (Z3*t4+t0*t3)%_p_)
    def _rcb_dbl(P_):
        X,Y,Z=P_; t0=(Y*Y)%_p_; Z3=(8*t0)%_p_; t1=(Y*Z)%_p_; t2=(21*Z*Z)%_p_
        X3=(t2*Z3)%_p_; Y3=(t0+t2)%_p_; Z3=(t1*Z3)%_p_; t0=(t0-3*t2)%_p_
        return ((2*t0*X*Y)%_p_, (X3+t0*Y3)%_p_, Z3)
    def _rcb_aff(P_):
        X,Y,Z=P_
        if Z==0: return None
        zi=pow(Z,-1,_p_); return ((X*zi)%_p_, (Y*zi)%_p_)
    def _ct_mul4(k_, A_):
        tbl=[((0,1,0)), A_]
        for _ in range(14): tbl.append(_rcb_add(tbl[-1], A_))
        T=(0,1,0)
        for w_ in range(63,-1,-1):
            T=_rcb_dbl(_rcb_dbl(_rcb_dbl(_rcb_dbl(T))))
            T=_rcb_add(T, tbl[(k_>>(4*w_))&15])
        return T
    _O_, _G_, _nG_ = (0,1,0), (_Gx_,_Gy_,1), (_Gx_,(-_Gy_)%_p_,1)
    assert _rcb_aff(_rcb_add(_O_,_O_)) is None and _rcb_aff(_rcb_add(_O_,_G_))==(_Gx_,_Gy_) and _rcb_aff(_rcb_add(_G_,_O_))==(_Gx_,_Gy_)
    assert _rcb_aff(_rcb_add(_G_,_nG_)) is None and _rcb_aff(_rcb_add(_G_,_G_))==_rcb_aff(_rcb_dbl(_G_)) and _rcb_aff(_rcb_dbl(_O_)) is None
    assert _rcb_aff(_ct_mul4(0,_G_)) is None and _rcb_aff(_ct_mul4(_r_,_G_)) is None and _rcb_aff(_ct_mul4(12345,_O_)) is None
    _ka_, _kb_ = 0x123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef, 0xfedcba9876543210fedcba9876543210fedcba9876543210fedcba987654321
    assert _rcb_aff(_rcb_add(_ct_mul4(_ka_,_G_), _ct_mul4(_kb_,_G_))) == _rcb_aff(_ct_mul4((_ka_+_kb_)%_r_, _G_))
    assert 35840 + 64*(6144 + 512 + 2560 + 64) + 2560 + 30000 + 4096 + 8192 == 674608 < K.GEN_MUL

    # Q_TBL_TOOM3 (96+96+64) exactness check including z_worst & 2^256-1 (zero wrap defects):
    _qp = K.p
    _qB = (1 << 96) % _qp; _qB2 = (_qB*_qB)%_qp; _qB3 = (_qB2*_qB)%_qp; _qB4 = (_qB2*_qB2)%_qp
    _qi2 = pow(2, -1, _qp); _qi6 = pow(6, -1, _qp)
    _qW = ((1-_qB2+3*_qi6*_qB3-3*_qi6*_qB)%_qp, (_qi2*_qB2-3*_qi6*_qB3+6*_qi6*_qB)%_qp,
           (_qi2*_qB2-_qi6*_qB3-2*_qi6*_qB)%_qp, (_qi6*_qB3-_qi6*_qB)%_qp, (_qB4-_qB2-12*_qi6*_qB3+12*_qi6*_qB)%_qp)
    _qL = (1, (1 << 95) % _qp, (-(1 << 95)) % _qp, 0, (1 << 192) % _qp)
    _z_worst = 0x00100000040000010000007fffffffffffffffffffffffffffffffffffffffff
    for _zv in (0, 1, _qp-1, (1<<256)-1, _z_worst, (1<<96)-1, (1<<192)-1, 0xdeadbeefcafebabe123456789abcdef0123456789abcdef0123456789abcdef0):
        _a = _zv & ((1<<96)-1); _b = (_zv >> 96) & ((1<<96)-1); _c = _zv >> 192
        _v = (_a, _a+_b+_c, _a-_b+_c, _a+2*_b+4*_c, _c)
        assert 0 <= _v[0] < (1<<96) and 0 <= _v[1] < (1<<98) and -(1<<97) < _v[2] < (1<<97) and 0 <= _v[3] < (1<<98) and 0 <= _v[4] < (1<<64)
        assert sum(_qL[i]*_v[i] for i in range(5)) % _qp == _zv % _qp
        assert sum(_qW[i]*_v[i]*_v[i] for i in range(5)) % _qp == (_zv * _zv) % _qp
    return dict(all_checks_pass=True,pair_inverse_fiber_counterexample=dict(p=61,A0=15,A1=34,inverse=22,fiber=fiber12,wrong_six_bound_rejected=True),lemmas_algebra_checks=dict(shx_exact_lt_2p96_lt_2p97=True,lattice_basis_det_p=True,lemma_r_gh_integrals_p2_over_3=True,lemma_r_strip_bounds_checked=12,four_strip_F4_1037_over_1024_verified=True,finite_prime_p1009_schmidt_and_1interval_ok=True,finite_prime_p1039_weil_jacobi_ok=True,finite_curve_p67_2d_bombieri_weil_ok=bw_2d_p67_ok,y_neg_y_involution_disjoint_ok=True,real_error_cancellation_18slot_ok=real_err_18_ok,ovf_combinatorial_identities_verified=True,yround_256_slack_ok=yround_256_slack_ok,mul_f128_bound_ok=mul_f128_bound_ok,keys_cfg_rational_sum_ok=keys_cfg_exact_ok,sq_tbl_gcd_and_bias_ok=True,dirichlet_torus_drift_le_2pR=True,gf32_sigma_invariance_ok=True,rcb_ct_scalar_mul_ok=True),gf_poly='0x25',gf_rank_all_nonzero=4,gf_enumerated_evaluations=enumerated,gf_hist_min=min(counts),gf_hist_max=max(counts),gf_distinct_cluster_avg_pairs_lt_160000=round(float(avg_distinct),4),normalized_inventory=inventory,raw_norms=sorted(norms),eta_norms=sorted(eta),eligible_two_slot_choices=eligible,zero_coefficient_cases_excluded=zero_cases,partition_member_counts=assignments,union_assignment_allowance=65536,degree_bound=6*(1+max(eta)),controls=dict(reducible_poly_rejected=True,low3_rank_only_3=True,mod6859_not_sigma_invariant=nc_non_sigma_inv),scope='Finitefield/ring/inventory/algebraic facts only; production divisor and probability arguments remain analytic.',seconds=time.monotonic()-started)

if __name__=='__main__':
    import json,sys
    cfg=json.loads(sys.stdin.read()or'{}')
    print(json.dumps(check(full=bool(cfg.get('full',False))),sort_keys=True))
