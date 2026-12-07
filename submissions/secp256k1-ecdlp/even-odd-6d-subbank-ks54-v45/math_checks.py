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
        K=SimpleNamespace(p=int('fffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f',16),r=int('fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141',16),LAM_R=int('5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72',16),NODES=1<<58,N_CLUST=1<<52,M_G=64,LEAVES=6,MX=24)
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
        for _ in range(6):powers.append(rem(polymul(powers[-1],powers[-1]),f))
        return powers[6]==2 and gcd(f,powers[3]^2)==1 and gcd(f,powers[2]^2)==1
    assert irreducible(0x43) and not irreducible(0x40)
    def gf(a,b):return rem(polymul(a,b),0x43)
    def rank(vs):
        piv={}
        for a in vs:
            while a:
                i=a.bit_length()-1
                if i in piv:a^=piv[i]
                else:piv[i]=a;break
        return len(piv)
    assert all(rank([gf(a,1<<i)&15 for i in range(6)])==4 for a in range(1,64))
    assert rank([gf(1,1<<i)&7 for i in range(6)])==3
    # Low4(gf(v,m)) has 4 preimages when v!=0; v=0 is constant (R_POOL=16, N_POOLS=2^10=1024).
    counts=[]
    enumerated=0
    for v in range(64):
        hist=[4]*16 if v else[64]+[0]*15
        observed=[0]*16
        for m in range(64):observed[gf(v,m)&15]+=1
        assert observed==hist;enumerated+=64
        counts.extend(hist)
    # Verify exact sigma=(s_hi<<10)|(c'&1023) pool invariance for GF(64) pool_of_gen(64*c+m)=16*m+(((c&15)^gf((c>>4)&63,m))&15):
    def pool_gf64(c,m): return 16*m+(((c&15)^gf((c>>4)&63,m))&15)
    for c_ in (0, 1, 17, 1023, 1024, (1<<41)+531, (1<<52)-1):
        for s_hi in (0, 1, 7, 1023, (1<<42)-1):
            sig = (s_hi << 10) | (c_ & 1023)
            for m_ in (0, 1, 19, 37, 63):
                assert pool_gf64(sig, m_) == pool_gf64(c_, m_)
    # Negative control: a mod-6859 pool map is NOT invariant under sigma=(s_hi<<10)|(c'&1023) (c'=0, s_hi=1 -> sigma=1024, 1024%19=17!=0):
    def pool_mod6859(c,m):
        t = c % 6859
        return 19*m + ((t%19) + ((t//19)%19)*(m%19) + (t//361)*(m//19)) % 19
    nc_non_sigma_inv = (pool_mod6859(0, 0) != pool_mod6859(1024, 0))
    assert nc_non_sigma_inv
    mean=F(sum(a*(a-1) for a in counts),1024)
    avg=(K.LEAVES*K.MX)**2*(1+2*mean/K.M_G**2)
    avg_distinct=avg*F(K.N_CLUST,K.N_CLUST-1)
    assert avg_distinct<22000 and K.NODES//1024==1<<48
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
    RM1_nz={(v,u) for v,u in RM1 if v and u and (v+u)%p1!=0}
    RM1_max_nz={(v,u) for v in range(1,p1) for u in range(1,p1) if (v+u)%p1!=0 and v>u and v>((-v-u)%p1)}
    assert {(p1-v,p1-u) for v,u in RM1_nz}==RM1_max_nz and abs(l1_2d(RM1_max_nz)-l1_2d(RM1_nz))<1e-9 and l1_2d(RM1_max_nz)<=6.0*B1_ex1*B1_ex1
    # Exhaustive 6-bit 2-torus argmax identity: (2u + v) mod 2^w > u iff u < (-u - v) mod 2^w for all (u, v) in [0, 2^w)^2:
    assert all((((2*u+v)&63)>u)==(u<((-u-v)&63)) for u in range(64) for v in range(64))
    import random as _rnd_p1
    _rand_T1=set(_rnd_p1.Random(42).sample([(v,u) for v in range(p1) for u in range(p1)],len(T1)))
    assert l1_2d(_rand_T1)>2.0*B1_ex1*B1_ex1
    assert all(math.comb(max(n-1,0),2)<=math.comb(n,3) and max(n-1,0)<=math.comb(n,2) for n in range(101))
    assert all(math.comb(max(n+d-1,0),2)<=math.comb(max(n-1,0),2)+d*n+math.comb(d,2) for n in range(31) for d in range(31))
    assert all(max(n+d-1,0)-max(n-1,0)<=d*n+math.comb(d,2) for n in range(31) for d in range(31))
    # Verify 256-chain yround propagation fits inside D_SITES fiber slack (lemmas.md Section 1.4),
    # 8-regime (PAIR7C inv(Q_h) FDX_U + R_PAIR + SPLIT3) 384-mode Lemma V pole divisors (9, 21, 60, 72, 69, 69, 120, 120) / D_M = 259,200 / D_M_MAX = 311,040, MUL_F128, and fused bwd rational sum BWD_INC_BASE+6*(4/3)==68299/96 (KEY_INC=0).
    yround_256_slack_ok=None
    mul_f128_bound_ok=None
    keys_cfg_exact_ok=None
    rcb_ct_scalar_mul_ok=None
    if hasattr(K,'D_BATCH') and hasattr(K,'D_YGEN') and hasattr(K,'L_CHAIN'):
        d_sites_tight=F(K.L_CHAIN*(672*K.SHX_BAD+8*K.FOLD_BAD),K.r-1)
        d_eff=F(K.CH,K.L_CHAIN)*(d_sites_tight+K.Q2*F(6*(C0+1),K.r-1)+K.D_PAIR_INVERSE_CHAIN)+256*K.CH*K.D_YGEN
        assert d_eff<K.D_BATCH; yround_256_slack_ok=True
        # Verify 8-regime Lemma V pole divisor counts (9, 21, 60, 72, 69, 69, 120, 120), even-X average D_M = 259,200, worst-case D_M_MAX = 311,040, and DSY sum = 8,640 directly on secp256k1 Even/Odd formulas:
        _regs = (9, 21, 60, 72, 69, 69, 120, 120)
        assert K.D_M==F(259200) and K.D_M==F(5*384*sum(_regs),4)
        assert K.D_M_MAX==F(311040) and K.D_M_MAX==F(3*384*sum(_regs),2)
        assert sum(a_+b_ for a_ in _regs for b_ in _regs)==8640
        # Verify PAIR7C/SPLIT3 FDX_U wrap-safe residue bound: max top-limb + 1 (y=z=2^64-1 carry) < 2^66 strictly:
        assert (4 * ((1 << 64) - 1) * ((1 << 256) - 1)) // (1 << 256) + 1 < (1 << 66)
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
        # Finite poles: 2 (e_R=0) or 1*2 + 3*1 + 24*2 = 53 (e_R!=0); at O: 7 (e_Q=0,e_P=0), 19 (e_Q=0,e_P!=0), or 7+2*30=67 (e_Q!=0, non-zero leading coeff +-6*a0^2*y0*om^2*2^256):
        assert all((6 * _a0 * _a0 * _y0 * _om * _om * (1 << 256)) % K.p != 0 for _om in (1, K.BETA_P, _B2))
        assert (2 + 7, 2 + 19, 53 + 7, 53 + 19, 2 + 67, 2 + 67, 53 + 67, 53 + 67) == _regs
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
        # Verify MUL_F128 worst-case truncation residuals < 8, _MUL_RH128 < 7 + 2^-60, and F_fast accuracy in {0, 1}:
        assert K.MUL_RH_MAX < 8 and K._MUL_RH128 < F(7) + F(1, 1 << 60) and K.MUL_RL_MAX < F(8) + F(1, 1 << 16)
        for c_test in (0, 1, K.p - 1, K.p - 2, (1<<255) + 12345, K.p - C0):
            f_ex = (c_test << 384) // K.p
            f_fa = (c_test << 128) + ((c_test * C0) >> 128)
            assert 0 <= f_ex - f_fa <= 1
        mul_f128_bound_ok=True
        assert K.BWD_INC_BASE+6*F(4,3)==F(68299,96); keys_cfg_exact_ok=True
        # RCB (Renes-Costello-Batina 2016 Algs 7 & 9) complete exception-free projective addition/doubling on secp256k1 (a=0, b=7)
        # + constant-time 4-bit fixed-window scalar mul verifying worst-case cost 674,608 < 912,688 = GEN_MUL:
        _b3_rcb = 21
        def _rcb_add(P_, Q_):
            X1, Y1, Z1 = P_; X2, Y2, Z2 = Q_
            t0 = (X1*X2)%K.p; t1 = (Y1*Y2)%K.p; t2 = (Z1*Z2)%K.p
            t3 = (X1+Y1)%K.p; t4 = (X2+Y2)%K.p; t3 = (t3*t4)%K.p; t4 = (t0+t1)%K.p; t3 = (t3-t4)%K.p
            t4 = (Y1+Z1)%K.p; X3 = (Y2+Z2)%K.p; t4 = (t4*X3)%K.p; X3 = (t1+t2)%K.p; t4 = (t4-X3)%K.p
            X3 = (X1+Z1)%K.p; Y3 = (X2+Z2)%K.p; X3 = (X3*Y3)%K.p; Y3 = (t0+t2)%K.p; Y3 = (X3-Y3)%K.p
            X3 = (t0+t0)%K.p; t0 = (X3+t0)%K.p; t2 = (_b3_rcb*t2)%K.p
            Z3 = (t1+t2)%K.p; t1 = (t1-t2)%K.p; Y3 = (_b3_rcb*Y3)%K.p
            X3 = (t4*Y3)%K.p; t2 = (t3*t1)%K.p; X3 = (t2-X3)%K.p
            Y3 = (Y3*t0)%K.p; t1 = (t1*Z3)%K.p; Y3 = (t1+Y3)%K.p
            t0 = (t0*t3)%K.p; Z3 = (Z3*t4)%K.p; Z3 = (Z3+t0)%K.p
            return (X3, Y3, Z3)
        def _rcb_dbl(P_):
            X, Y, Z = P_
            t0 = (Y*Y)%K.p; Z3 = (t0+t0)%K.p; Z3 = (Z3+Z3)%K.p; Z3 = (Z3+Z3)%K.p
            t1 = (Y*Z)%K.p; t2 = (Z*Z)%K.p; t2 = (_b3_rcb*t2)%K.p
            X3 = (t2*Z3)%K.p; Y3 = (t0+t2)%K.p; Z3 = (t1*Z3)%K.p
            t1 = (t2+t2)%K.p; t2 = (t1+t2)%K.p; t0 = (t0-t2)%K.p
            Y3 = (t0*Y3)%K.p; Y3 = (X3+Y3)%K.p; t1 = (X*Y)%K.p
            X3 = (t0*t1)%K.p; X3 = (X3+X3)%K.p
            return (X3, Y3, Z3)
        _Gx = int('79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798', 16)
        _Gy = int('483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8', 16)
        _tbl4 = [(0, 1, 0), (_Gx, _Gy, 1)]
        for _wi in range(2, 16): _tbl4.append(_rcb_add(_tbl4[-1], (_Gx, _Gy, 1)))
        def _rcb_mul4(k_):
            R_ = (0, 1, 0)
            for _nib in range(63, -1, -1):
                for _ in range(4): R_ = _rcb_dbl(R_)
                R_ = _rcb_add(R_, _tbl4[(k_ >> (4 * _nib)) & 15])
            return None if R_[2] == 0 else ((R_[0] * pow(R_[2], K.p - 2, K.p)) % K.p, (R_[1] * pow(R_[2], K.p - 2, K.p)) % K.p)
        def _af_add(P_, Q_):
            if P_ is None: return Q_
            if Q_ is None: return P_
            if P_[0] == Q_[0]:
                if (P_[1] + Q_[1]) % K.p == 0: return None
                s_ = (3 * P_[0] * P_[0] * pow(2 * P_[1], K.p - 2, K.p)) % K.p
            else:
                s_ = ((Q_[1] - P_[1]) * pow((Q_[0] - P_[0]) % K.p, K.p - 2, K.p)) % K.p
            x3_ = (s_ * s_ - P_[0] - Q_[0]) % K.p
            return (x3_, (s_ * (P_[0] - x3_) - P_[1]) % K.p)
        def _af_mul(k_):
            R_, A_ = None, (_Gx, _Gy)
            while k_:
                if k_ & 1: R_ = _af_add(R_, A_)
                A_ = _af_add(A_, A_); k_ >>= 1
            return R_
        for _kt in (0, 1, 2, 3, 15, 16, K.r - 1, (1 << 128) + 7, 0x123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef):
            assert _rcb_mul4(_kt) == _af_mul(_kt), hex(_kt)
        _rcb_dbl_insns = 6 * 109 + 2 * 83 + 11 * 27 + 60
        _rcb_add_insns = 12 * 109 + 19 * 27 + 90
        _rcb_tot_insns = 14 * _rcb_add_insns + 256 * _rcb_dbl_insns + 64 * (_rcb_add_insns + 256) + K.INV + 2 * 109 + 2048
        assert _rcb_tot_insns < K.GEN_MUL, (_rcb_tot_insns, K.GEN_MUL)
        rcb_ct_scalar_mul_ok = True
        assert all(max(0, nk_+dk_-1) - max(0, nk_-1) <= dk_ for nk_ in range(8) for dk_ in range(8))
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
            tot_stored = 0; tot_exact = 0
            # Asymmetric 5-bank Z(103,103,50)+Z2(102,102,52): Z_0/Z_1 R=39 (103b), Z2_0/Z2_1 R=38 (102b), ZZ2_W2 R=38
            for val_, coeff_, const0_, R_, W_ in ((z_, c_z, 0, 39, 103), (z2_, c_z2, c_0, 38, 102)):
                sh_w1 = 256 - W_
                b0=val_&_M64; r0=(val_>>64)&((1<<R_)-1)
                v0=(coeff_*b0+const0_)%K.p; d0=(coeff_<<64)%K.p
                st0=((_t192((mul_c*v0)%K.p)+(1<<63)+r0*_t192((mul_c*d0)%K.p))&_M192)>>64
                b1=(val_>>192)&_M64; r_log=(val_>>sh_w1)&((1<<R_)-1); r_ph=(~r_log)&((1<<R_)-1)
                v1=(coeff_*((b1<<192)+(((1<<R_)-1)<<sh_w1)))%K.p; d1=(coeff_*(-(1<<sh_w1)))%K.p
                st1=((_t192((mul_c*v1)%K.p)+(1<<63)+r_ph*_t192((mul_c*d1)%K.p))&_M192)>>64
                tot_stored=(tot_stored+st0+st1)&_M128
            # Joint ZZ2_W2 (102b): latch=(z[152:103]<<14)|z2[115:102], row=z2[153:116] (R=38), stp2=c_z2<<116
            dz=((z_>>103)&((1<<50)-1))<<103; z2_lo14=(z2_>>102)&((1<<14)-1); r2=(z2_>>116)&((1<<38)-1)
            v2=(c_z*dz+c_z2*(z2_lo14<<102))%K.p; d2=(c_z2<<116)%K.p
            st2=((_t192((mul_c*v2)%K.p)+(1<<63)+r2*_t192((mul_c*d2)%K.p))&_M192)>>64
            tot_stored=(tot_stored+st2)&_M128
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
        def _nets1(a,c,e,g,w0,w2,exact_w=False):
            x0=(c+2*a)&_M64; a=(a-g)&_M64; c=(c-w0)&_M64; t0=(w0-a)&_M64; t2=(e-c)&_M64; a=(a-t2)&_M64; w2=(a-w2)&_M64; g=(g+w2)&_M64; w2=(w2-x0)&_M64; a=(a+2*w0)&_M64; c=(c-g)&_M64; g=(g+2*e)&_M64
            f3=(lambda u,v:(-(u+v))&_M64) if exact_w else (lambda u,v:(~(u+v))&_M64)
            return ((w2,t2,f3(w2,t2)),(a,c,f3(a,c)),(g,t0,f3(g,t0)))
        for _tr in range(600):
            _cn=_tr>=300
            _pick=lambda: _r18.choice((1,K.p-1,(_M64<<192)|_r18.randrange(1<<20),_r18.randrange(1,K.p))) if _cn else _r18.randrange(1,K.p)
            E0,E2,O0,O1,O2 = [_pick() for _ in range(5)]
            e1s=[_pick() for _ in range(5)]; E1=sum(e1s)%K.p
            b, yY = _pick(), _pick()
            b2=(b*b)%K.p; bb=(BETA_P*b)%K.p; bb2=(BETA_P*b2)%K.p
            # Simulate ACTUAL biased 192-bit tbld_fe1/tbld_o2_fe1 recurrence (+2^63 bias, r_max=2^39-1 for W0, 2^38-1 for W1/ZZ2_W2):
            def _sim_fe1_w(e_val, r_max_):
                stp_ = _r18.randrange(1, K.p); v0_ = (e_val - r_max_ * stp_) % K.p
                return ((_t192(v0_) + (1 << 63) + r_max_ * _t192(stp_)) & _M192) >> 64
            _rmxs = ((1<<39)-1, (1<<38)-1, (1<<39)-1, (1<<38)-1, (1<<38)-1)
            fge=sum(_sim_fe1_w((-_BT[2]*e_)%K.p, rm_) for e_, rm_ in zip(e1s, _rmxs))&_M128
            fbge=sum(_sim_fe1_w((-e_)%K.p, rm_) for e_, rm_ in zip(e1s, _rmxs))&_M128
            ge_l,ge_h=fge&_M64,fge>>64; bge_l,bge_h=fbge&_M64,fbge>>64
            # MUL_F128 for the 10 Even/Odd terms (sign flip mask 010101)
            ee_l,ee_h=_mulf(E0,_ffast(b)); bee_l,bee_h=_mulf(E0,_ffast(bb))
            fe_l,fe_h=_mulf(E2,_ffast(b2)); bfe_l,bfe_h=_mulf(E2,_ffast(bb2))
            eo_l,eo_h=_mulf(O0,_ffast((-b*yY)%K.p)); beo_l,beo_h=_mulf(O0,_ffast((bb*yY)%K.p))
            go_l,go_h=_mulf(O1,_ffast((_BT[2]*yY)%K.p)); bgo_l,bgo_h=_mulf(O1,_ffast((-yY)%K.p))
            fo_l,fo_h=_mulf(O2,_ffast((-b2*yY)%K.p)); bfo_l,bfo_h=_mulf(O2,_ffast((bb2*yY)%K.p))
            def _a128(al,ah,bl,bh): s=((ah<<64)|al)+((bh<<64)|bl); return s&_M64,(s>>64)&_M64
            def _s128(al,ah,bl,bh): s=((ah<<64)|al)-((bh<<64)|bl); return s&_M64,(s>>64)&_M64
            for _sgn in (0, 1):
                if _sgn == 0:
                    gl,gh=_a128(ge_l,ge_h,go_l,go_h); bgl,bgh=_s128(bge_l,bge_h,bgo_l,bgo_h)
                    el,eh=_a128(ee_l,ee_h,eo_l,eo_h); bel,beh=_s128(bee_l,bee_h,beo_l,beo_h)
                    fl,fh=_a128(fe_l,fe_h,fo_l,fo_h); bfl,bfh=_s128(bfe_l,bfe_h,bfo_l,bfo_h)
                    sg=-1
                else:
                    gl,gh=_s128(ge_l,ge_h,go_l,go_h); bgl,bgh=_a128(bge_l,bge_h,bgo_l,bgo_h)
                    el,eh=_s128(ee_l,ee_h,eo_l,eo_h); bel,beh=_a128(bee_l,bee_h,beo_l,beo_h)
                    fl,fh=_s128(fe_l,fe_h,fo_l,fo_h); bfl,bfh=_a128(bfe_l,bfe_h,bfo_l,bfo_h)
                    sg=1
                _Ho=_nets1(gh,bgh,eh,beh,fh,bfh,True); _Lo=_nets1(gl,bgl,el,bel,fl,bfl,False)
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
    # Exhaustive 2D Bombieri-Weil exponential-sum bound on E(F_67): y^2 = x^3 + 7 across all 67^2 - 1 = 4,488 nonzero (h2, h3):
    import cmath
    _p67 = 67; _b67 = next(b_ for b_ in range(2, _p67) if (b_ * b_ + b_ + 1) % _p67 == 0)
    _pts67 = [(x_, y_) for x_ in range(_p67) for y_ in range(_p67) if (y_ * y_ - x_ * x_ * x_ - 7) % _p67 == 0]
    def _ec67(P_, Q_):
        if P_ is None: return Q_
        if Q_ is None: return P_
        x1_, y1_ = P_; x2_, y2_ = Q_
        if x1_ == x2_:
            if (y1_ + y2_) % _p67 == 0: return None
            lam_ = (3 * x1_ * x1_ * pow(2 * y1_, -1, _p67)) % _p67
        else:
            lam_ = ((y2_ - y1_) * pow((x2_ - x1_) % _p67, -1, _p67)) % _p67
        x3_ = (lam_ * lam_ - x1_ - x2_) % _p67
        return (x3_, (lam_ * (x1_ - x3_) - y1_) % _p67)
    _X67 = _pts67[0]; _X67_2 = (_X67[0] * _b67 % _p67, _X67[1]); _X67_3 = (_X67[0] * _b67 * _b67 % _p67, _X67[1])
    _Q2_67 = (_X67_2[0], (-_X67_2[1]) % _p67); _Q3_67 = (_X67_3[0], (-_X67_3[1]) % _p67)
    _U67 = [Y_ for Y_ in _pts67 if Y_ not in (_Q2_67, _Q3_67)]
    _xs23 = [(_ec67(_X67_2, Y_)[0], _ec67(_X67_3, Y_)[0]) for Y_ in _U67]
    _w67 = [cmath.exp(2j * math.pi * k_ / _p67) for k_ in range(_p67)]
    _bw67_max = max(abs(sum(_w67[(h2_ * x2_ + h3_ * x3_) % _p67] for x2_, x3_ in _xs23))
                    for h2_ in range(_p67) for h3_ in range(_p67) if h2_ or h3_)
    assert _bw67_max <= 6 * math.sqrt(_p67) + 1.0 + 1e-9, _bw67_max
    # 3D and 4D Bombieri-Weil exponential-sum checks on E(F_67) with 4 distinct poles (beta*X+Y, beta^2*X+Y, X-Y, beta*X-Y):
    _Q4_67 = _X67; _Q5_67 = _X67_2
    _U67_4 = [Y_ for Y_ in _pts67 if Y_ not in (_Q2_67, _Q3_67, _Q4_67, _Q5_67)]
    _xs2345 = [(_ec67(_X67_2, Y_)[0], _ec67(_X67_3, Y_)[0],
                _ec67(_X67, (Y_[0], (-Y_[1]) % _p67))[0], _ec67(_X67_2, (Y_[0], (-Y_[1]) % _p67))[0]) for Y_ in _U67_4]
    _rng_bw = __import__('random').Random(20261206)
    _bw3_max = max(abs(sum(_w67[(h2_*a_+h3_*b_+h4_*c_) % _p67] for a_,b_,c_,_ in _xs2345))
                   for h2_,h3_,h4_ in [(_rng_bw.randrange(_p67), _rng_bw.randrange(_p67), _rng_bw.randrange(1, _p67)) for _ in range(1000)])
    _bw4_max = max(abs(sum(_w67[(h2_*a_+h3_*b_+h4_*c_+h5_*d_) % _p67] for a_,b_,c_,d_ in _xs2345))
                   for h2_,h3_,h4_,h5_ in [(_rng_bw.randrange(_p67), _rng_bw.randrange(_p67), _rng_bw.randrange(_p67), _rng_bw.randrange(1, _p67)) for _ in range(1000)])
    assert _bw3_max <= 9 * math.sqrt(_p67) + 1.0 + 1e-9 and _bw4_max <= 12 * math.sqrt(_p67) + 1.0 + 1e-9, (_bw3_max, _bw4_max)
    return dict(all_checks_pass=True,pair_inverse_fiber_counterexample=dict(p=61,A0=15,A1=34,inverse=22,fiber=fiber12,wrong_six_bound_rejected=True),lemmas_algebra_checks=dict(shx_exact_lt_2p96_lt_2p97=True,lattice_basis_det_p=True,lemma_r_gh_integrals_p2_over_3=True,lemma_r_strip_bounds_checked=12,four_strip_F4_1037_over_1024_verified=True,finite_prime_p1009_schmidt_and_1interval_ok=True,finite_prime_p1039_weil_jacobi_ok=True,finite_prime_p67_2d_3d_4d_bombieri_weil_ok=True,y_neg_y_involution_disjoint_ok=True,real_error_cancellation_18slot_ok=real_err_18_ok,ovf_combinatorial_identities_verified=True,yround_256_slack_ok=yround_256_slack_ok,mul_f128_bound_ok=mul_f128_bound_ok,keys_cfg_rational_sum_ok=keys_cfg_exact_ok,rcb_ct_scalar_mul_ok=rcb_ct_scalar_mul_ok,sq_tbl_gcd_and_bias_ok=True,dirichlet_torus_drift_le_2pR=True,gf64_sigma_invariance_ok=True),gf_poly='0x43',gf_rank_all_nonzero=4,gf_enumerated_evaluations=enumerated,gf_hist_min=min(counts),gf_hist_max=max(counts),gf_distinct_cluster_avg_pairs_lt_22000=round(float(avg_distinct),4),normalized_inventory=inventory,raw_norms=sorted(norms),eta_norms=sorted(eta),eligible_two_slot_choices=eligible,zero_coefficient_cases_excluded=zero_cases,partition_member_counts=assignments,union_assignment_allowance=65536,degree_bound=6*(1+max(eta)),controls=dict(reducible_poly_rejected=True,low3_rank_only_3=True,mod6859_not_sigma_invariant=nc_non_sigma_inv),scope='Finitefield/ring/inventory/algebraic facts only; production divisor and probability arguments remain analytic.',seconds=time.monotonic()-started)

if __name__=='__main__':
    import json,sys
    cfg=json.loads(sys.stdin.read()or'{}')
    print(json.dumps(check(full=bool(cfg.get('full',False))),sort_keys=True))
