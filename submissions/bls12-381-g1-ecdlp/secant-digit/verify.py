"""Secant Digit: exact conditional ledger and reduced-instance checks."""
import json
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, log2, prod, exp
from random import Random
from collections import Counter

u = -0xd201000000010000
r = u**4-u*u+1
p = (u-1)**2*r//3+u
d = 8*3*11*19*906349*2529403*52437899
B, P = 2**79, 2**48
M = 504*B
E = 906349
GROUPS = 2**41
m = M//P
q = ((2**64-63)<<128)+1
primes = [((k<<85)+1, a) for k,a in zip(
    (137438953469,137438953383,137438953371,137438953265,137438953251,137438953131,137438953089),
    (3,5,5,3,5,5,13))]
Q = prod(t for t,_ in primes)


def up(a,b):
    return (a+b-1)//b


def size(n):
    return 1 << (n-1).bit_length()


def distinct_factors(n):
    i = 2
    while i*i <= n:
        if n%i==0:
            yield i
            while n%i==0:n//=i
        i+=1
    if n>1:yield n


def generator(R,D):
    assert (R-1)%D==0
    factors=list(distinct_factors(D))
    for j in range(2,1000):
        w=pow(j,(R-1)//D,R)
        if all(pow(w,D//l,R)!=1 for l in factors):return w
    raise ArithmeticError('no generator found')


def certify():
    assert d==602998594393581220931448 and (r-1)%d==0 and d%12==0
    assert p%r==u%r and pow(p,12,r)==1 and all(pow(p,i,r)!=1 for i in (4,6))
    omega=pow(7,(r-1)//d,r)
    for l in (2,3,11,19,906349,2529403,52437899):
        assert all(l%j for j in range(2,isqrt(l)+1)) and pow(omega,d//l,r)!=1
    assert pow(omega,d,r)==1 and M<r and M%(2*P)==0
    for t,a in primes+[(q,3)]:
        twos=(t-1)&(1-t)
        assert (t-1)//twos<twos and pow(a,(t-1)//2,t)==t-1
    assert len(set(t for t,_ in primes))==7 and 16*B*(p-1)**2*128<Q
    pairs=M*(M-1)//2
    # A1: fraction of normalized shifts having a genuine pair >= 0.395
    # A2: at most 2^160 unordered aliases of distinct nonzero H-cosets
    alias=F(2*d*d*2**160,r*r)
    duplicates=pairs*(F(d+2,r)+alias+F(1,q))
    sampler=2*F(2**255-r,2**255)**64+11*F(2**192-q,2**192)**64
    route=F(0)
    for s in range(8,49,8):
        f=F(1,2**s)+F(1,q)
        for n,cap,count in [(m*2**s,up(101*m,100),1),(m*2**(s-8),up(11*m,2560),256)]:
            gap=cap-n*f-2**22
            assert gap>0
            # eighth centered moment, associated Stirling numbers
            route+=count*P*sum(a*(n*f)**i for i,a in enumerate([0,1,119,490,105]) if i)/gap**8
    steal=(pairs*F(1,2**144)*F(1,GROUPS)+(1+2**22)*M*F(1,2**144))*(1+F(2**144,q))**2
    lower=F(395,1000)-F(M+1,r)-pairs*(alias+F(1,q))-steal-duplicates/2**22-route-sampler
    assert lower>F(393,1000)
    lam=F(pairs*(d-1),r)
    return dict(omega=hex(omega),lam=float(lam),null_model=1-exp(-float(lam)),
                alias_loss=float(pairs*alias),hash_loss=float(pairs/q),group_loss=float(steal),
                duplicate_loss=float(duplicates/2**22),route_loss=float(route),
                conditional_floor=lower.numerator*10**10//lower.denominator/10**10)


def ft(n,k):
    s = n.bit_length()-1
    assert n==2**s and 0<=k<s<=85
    assert k==max(0,min(s-31,48))
    return 7*n*(21*s+18*up(k,8)+500)


@lru_cache(None)
def packed(leaves):
    if leaves==1:
        return 0
    # Height-67 tree over blocks of 341. The tail is padded with zero numerators
    # and denominators 1. Below a block use nearly equal halves, not a left comb.
    left = leaves//2
    right = leaves-left
    grid = 2*size(12*right)
    k = max(0, grid.bit_length()-1-31)
    return (packed(left)+packed(right)+6*ft(grid,k)
            +grid*(7*300+2*(1300+2000+80)+640))


def work():
    assert d//12<=341*2**67 and d<B and 341*12*2**67<B
    tree=packed(341*2**67)+sum(B*(2*k*40+200) for k in range(1,49))
    ring,wrap=ft(8*B,48),ft(2*B,48)
    inv=sum(6*ft(2**s,max(0,s-31))+2**s*(7*100+3*1300+2000+80+300)
            for s in range(1,80))
    inv+=wrap+B*1300+6*(4*wrap+4*B*7*50+2*B*1300+2*B*2000+B*80)
    inv+=5*(2*ring+2*wrap+10*B*7*50+2*B*1300+8*B*2000+B*80)
    stream=(6*(ring+7*B*1300)+wrap+B*1300+12*(ring+B*1300)
            +72*(ring+7*(8*B*50+20*B)+7*B*2000)
            +10*(2*wrap+B*(1300+2000+80+14*50))+B*6000)
    moves=2**55*2**16+2**86*120
    tables=2*7*(50*2**31+2**32+2**34+2**22)
    assert sum(2**min(s,31) for s in range(1,80))+2**32+2**34+50*6*256 <= tables//14
    setup=2**56+P*(2**37+tables*240+2**33)+2**94
    parts=dict(setup=setup,leaves=341*2**67*2_500_000,tree=tree,reciprocal=inv,
               stream=stream,moves=moves,routing=M*4600,recovery=GROUPS*2**54,distribution=P*2**32)
    assert d%E==0 and E<=2**20 and M==12*42*B
    assert up(d//E,2**30)==619613641
    assert (2**30+619613641+3*E+2)*2**23+2**49 < 2**54
    assert 6*(1011*60+1101*16)+6*1011*110+1000*(1900+110+750)<4600*1000
    total=sum(parts.values())
    peak=48*tables+2**43+max(32*(2*up(101*m,100)+512*up(11*m,2560)),32*m+2**46)
    assert total**20 <= 2000**20*2**1853 and setup+parts["distribution"] < 2000*2**87
    assert peak<2**48 and peak*P<2**96
    return dict(parts=parts,total=total,log_work=log2(total/2000),ram_node=peak,
                ram_log=log2(peak*P),pre_log=log2((setup+parts["distribution"])/2000))


def digit_tests(rng):
    b=1<<64; R=b*b
    cases=0; shapes=[]
    for t,base in primes:
        recip=R*R//t
        def twiddle(w):
            z=w*recip//R
            z+=int(w*R-z*t>=t)
            c0,c1=divmod(z,b)
            v=(w*b-c0*t)%R
            assert (c0,v)==divmod(w*b,t) and c1==v*b//t
            return (w,v),(c0,c1)
        def sh(x,tab):
            assert 0<=x<R
            y=0
            for limb,w,c in zip((x%b,x//b),*tab):
                z=(limb*w-(limb*c//b)*t)%R
                assert z<2*t
                y+=z
            assert y<4*t and y%t==x*tab[0][0]%t
            return y
        for w in [0,1,b-1,b,t-1]+[rng.randrange(t) for _ in range(64)]:
            tab=twiddle(w)
            for x in [0,b-1,b,8*t-1,32*t,64*t-1,R-1,rng.randrange(R)]:
                sh(x,tab); cases+=1
        for k,l,h in [(3,3,2),(4,4,2),(8,8,8)] if t==primes[0][0] else [(3,3,2)]:
            s=k+l; n=1<<s; root=pow(base,(t-1)//n,t)
            def transform(a,inverse):
                # Swap highest local bits with a whole digit. Do not undo until inverse.
                ops=list(range(s-1,k-1,-1))
                end=k
                while end:
                    width=1+(end-1)%h; lo=end-width
                    ops.append((lo,s-width,width))
                    ops.extend(range(end-1,lo-1,-1)); end=lo
                pos=list(range(s)); plan=[]
                for op in ops:
                    if isinstance(op,tuple):
                        lo,hi,w=op
                        pos[lo:lo+w],pos[hi:hi+w]=pos[hi:hi+w],pos[lo:lo+w]
                        plan.append(op)
                    else:
                        bit=pos.index(op); assert bit>=k
                        plan.append((op,bit))
                for op in reversed(plan) if inverse else plan:
                    if len(op)==3:
                        lo,hi,w=op; mask=(1<<w)-1
                        for j in range(n):
                            z=((j>>lo)^(j>>hi))&mask
                            i=j^(z<<lo)^(z<<hi)
                            if i<j:a[i],a[j]=a[j],a[i]
                        continue
                    j,bit=op; stride=1<<bit
                    # High digit can be short; all digits are aligned on h-bit boundaries.
                    low=j-j%h if j<k else j
                    tw=[twiddle(pow(root,(-1 if inverse else 1)*i*(n>>(j+1)),t)) for i in range(1<<j)]
                    for start in range(0,n,2*stride):
                        for i in range(start,start+stride):
                            ix=i%(1<<j) if j>=k else i%(1<<low)+((i>>(bit-j+low))%(1<<(j-low))<<low)
                            x,y=a[i],a[i+stride]
                            if inverse:
                                x%=4*t; v=sh(y,tw[ix]); a[i],a[i+stride]=x+v,x+4*t-v
                            else:
                                a[i],a[i+stride]=(x+y)%(32*t),sh(x+32*t-y,tw[ix])
                return [v*pow(n,-1,t)%t for v in a] if inverse else a
            xs=[rng.randrange(t) for _ in range(n)]
            taps={0:t-1,1:17,n//2:1,n-1:31}
            ys=[taps.get(i,0) for i in range(n)]
            left,right=transform(xs[:],False),transform(ys,False)
            out=transform([a*b1%t for a,b1 in zip(left,right)],True)
            assert out==[sum(c*xs[(j-i)%n] for i,c in taps.items())%t for j in range(n)]
            shapes.append(n)
    return dict(products=shapes,shoup=cases)


def arithmetic(rng):
    R = 2**128
    def red(x,t):
        for _ in range(2):
            x = (x+((-x*pow(t,-1,2**64))%2**64)*t)>>64
        return x
    for t,_ in primes:
        for a,b in product([0,1,t-1,2*t-1,8*t-1],[0,1,t-1]):
            y = red(a*b,t)
            assert y<2*t and y*R%t==a*b%t
    def crt(x):
        terms=[]
        for t,_ in primes:
            v=x%t*pow(Q//t,-1,t)%t
            terms.append((v,t))
        k=(2**32+sum(((v>>58)*(2**182//t))>>60 for v,t in terms))>>64
        acc=(-k*Q*R)%p+sum(v*((Q//t*R)%p) for v,t in terms)
        assert acc<p*R
        y=red(acc,p)
        return y-p if y>=p else y
    top=2*B*(p-1)**2
    for x in [0,1,p-1,p,top-1]+[rng.randrange(top) for _ in range(64)]:
        assert crt(x)==x%p
    # Batched product tree vs direct rational series on both sides of pack boundary.
    def mul(a,b):
        # Kronecker substitution for test polynomials over F_65537.
        def pack(f):return int.from_bytes(b''.join(x.to_bytes(6,'little') for x in f),'little')
        v=(pack(a)*pack(b)).to_bytes(6*(len(a)+len(b)-1),'little')
        return [int.from_bytes(v[i:i+6],'little')%65537 for i in range(0,len(v),6)]
    def merge(a,b):
        n,d=a; s,t=b
        return [ (x+y)%65537 for x,y in zip(mul(n,t),mul(s,d)) ], mul(d,t)
    def combine(rows):
        if len(rows)==1:return rows[0]
        k=len(rows)//2
        return merge(combine(rows[:k]),combine(rows[k:]))
    pairs=[(rng.randrange(65537),rng.randrange(1,65537)) for _ in range(342*12)]
    rows=[combine([([a],[1,-v%65537]) for a,v in pairs[j:j+12]]) for j in range(0,len(pairs),12)]
    n,h=merge(combine(rows[:341]),rows[-1]); assert (n,h)==combine(rows)
    def expand(n,h,length):
        out=[]
        for i in range(length):
            out.append(((n[i] if i<len(n) else 0)-sum(h[k]*out[i-k] for k in range(1,min(i+1,len(h)))))%65537)
        return out
    assert expand(n,h,16)==[sum(a*pow(v,i,65537) for a,v in pairs)%65537 for i in range(16)]
    b=8; h=[1]+[rng.randrange(65537) for _ in range(b-1)]; n=[rng.randrange(65537) for _ in range(b-1)]
    inv=expand([1],h,b)
    for length,steps in [(b,6),(7*b,5)]:
        for _ in range(steps):
            tail=[-x%65537 for x in mul(inv[-b:],h)[b:]]
            inv.extend(mul(tail,inv[:length])[:length])
    assert inv==expand([1],h,42*b)
    rem=n; out=[]
    for _ in range(3):
        buf=[0]*(43*b)
        for i in range(0,42*b,7*b):
            for j,x in enumerate(mul(rem,inv[i:i+7*b])):buf[i+j]=(buf[i+j]+x)%65537
        out.extend(buf[:42*b]);rem=[-x%65537 for x in mul(out[-b:],h)[b:]]
    assert out==expand(n,h,len(out))
    return {'crt_cases':69,'packed_leaves':342,'chunk_outputs':len(out)}


def model_rows():
    # Enumerate normalized shifts exactly using the union of intervals at fixed gap.
    rows=[]
    for seed,D in [(-38,12),(-38,156),(-56,12),(-56,24),(-56,48),(-56,132),
                   (-56,240),(-62,12),(-62,84),(-62,252)]:
        R=seed**4-seed**2+1; N=isqrt(10673*R//(10000*D))+1
        w=generator(R,D); marks=bytearray(R)
        for k in range(1,D):
            inv=pow(pow(w,k,R)-1,-1,R)
            for gap in range(1,N):
                lo=(gap*inv-(N-gap-1))%R; hi=lo+N-gap
                if hi>R:marks[:hi-R]=bytes([1])*(hi-R);hi=R
                marks[lo:hi]=bytes([1])*(hi-lo)
        if D==156:
            for t in range(0,R,991):
                assert bool(marks[t])==(len({pow(t+j,D,R) for j in range(N)})<N)
        rows.append([seed,D,N,round(marks.count(1)/R,6),round(1-exp(-N*(N-1)*(D-1)/(2*R)),6)])
    return rows


def larger(rng):
    out=[]
    for seed,D in [(100,264),(118,468),(-185,600),(229,1140),(-329,984),(-437,1308)]:
        R=seed**4-seed**2+1; N=isqrt(10673*R//(10000*D))+1
        assert (R-1)%D==0 and D%12==0 and all(R%j for j in range(2,isqrt(R)+1))
        hits=0
        for trial in range(256):
            t=rng.randrange(R)
            hits+=len({pow(t+i,D,R) for i in range(N)})<N
        out.append([seed,D,N,hits,256])
    return out


def short_ratios(rng):
    # Euclidean rational reconstruction: M^2 < r/2.
    assert 2*M*M<r
    def short(h):
        x,y,a,b=r,h,0,1
        while y>=M:
            k=x//y;x,y=y,x-k*y;a,b=b,a-k*b
        return 0<abs(b)<M and y>0
    w=pow(7,(r-1)//d,r)
    forced=[k for k in range(12) if short(pow(p,k,r))]
    assert 0 in forced and 1 in forced and 6 in forced
    return dict(generator_short=short(w),frobenius=forced,draws=8192,
                short=sum(short(pow(w,rng.randrange(d),r)) for _ in range(8192)))


def field(R,prime):
    # Binomial for primes 1 mod 12; actual tower for BLS12-381.
    assert pow(prime,12,R)==1 and all(pow(prime,k,R)!=1 for k in (4,6))
    if prime==p:
        low,mid=-2,2
    else:
        assert prime%12==1 and all(prime%j for j in range(2,isqrt(prime)+1))
        low=next(a for a in range(2,prime) if all(pow(a,(prime-1)//l,prime)!=1 for l in (2,3)))
        mid=0
    one=(1,)+(0,)*11
    def mul(a,b):
        c=[0]*23
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        for i in range(22,11,-1):
            c[i-12]+=low*c[i];c[i-6]+=mid*c[i]
        return tuple(x%prime for x in c[:12])
    def power(a,n):
        y=one
        while n:
            if n&1:y=mul(y,a)
            a=mul(a,a);n>>=1
        return y
    for k in range(1,10):
        root=power((k,1)+(0,)*10,(prime**12-1)//R)
        if root!=one:break
    assert root!=one and power(root,R)==one
    return mul,power,root,one


def census():
    # Fp12, actual order-12 Frobenius and one trace per coset of <p>.
    cases=[(1321,6637),(1381,23593),(1429,6397),(1453,8161),(1489,3181),
           (1549,8329),(1597,6673),(1609,421),(1621,6229),(1657,22453),
           (1693,7669),(1741,6793),(1753,757),(1777,577),(1801,25933),
           (1933,277),(1993,4861),(2017,21193),(2053,1093),(2089,7621)]
    obs=pred=0;rows=[];combined={}
    for R,prime in cases:
        assert all(R%j for j in range(2,isqrt(R)+1))
        mul,power,g,one=field(R,prime)
        traces={};visited=set();x=one
        for i in range(1,R):
            x=mul(x,g)
            if i in visited:continue
            visited.update(i*pow(prime,k,R)%R for k in range(12))
            traces[i]=12*x[0]%prime
        vals=Counter(traces.values())
        n=sum(vals.values());assert n*12==R-1
        for D in range(24,133,12):
            if (R-1)%D:continue
            groups=Counter()
            for rep,tr in traces.items():groups[pow(rep,D,R)]+=tr
            assert len(groups)*D==R-1
            bins=Counter(y%prime for y in groups.values())
            totals=combined.setdefault(D,[0,0,0])
            totals[0]+=1
            totals[1]+=sum(v*(v-1)//2 for v in bins.values())
            totals[2]+=len(groups)*(len(groups)-1)/(2*prime)
        k=sum(v*(v-1)//2 for v in vals.values());obs+=k;pred+=n*(n-1)/(2*prime)
        rows.append([R,prime,k])
    return dict(pairs=obs,mean=pred,rows=rows,combined=combined)


def production():
    # For w^12-2w^6+2 the normalized trace is c0+c6, not c0.
    mul,power,g,one=field(r,p);x=one;tr=[]
    for j in range(1,769):
        x=mul(x,g);tr.append(12*(x[0]+x[6])%p)
    w=pow(7,(r-1)//132,r);assert pow(w,132,r)==1 and pow(w,12,r)!=1
    totals=tr[:]; H=[pow(w,k,r) for k in range(132)]
    assert len(set(H))==132 and len({pow(i,132,r) for i in range(1,769)})==768
    for j in range(1,11):
        y=power(g,H[j]);x=one
        for i in range(len(totals)):
            x=mul(x,y);totals[i]=(totals[i]+12*(x[0]+x[6]))%p
    for D,arr in [(12,tr),(132,totals)]:
        exact=[0]*12
        for h in (H if D==132 else H[::11]):
            t=power(g,h);exact=[(a+b)%p for a,b in zip(exact,t)]
        assert tuple(exact)==(arr[0],)+(0,)*11
    return {str(D):[len(arr),len(set(arr))] for D,arr in [(12,tr),(132,totals)]}


def quotient_search(R,D,e,w,unit,power,U,V,Up,Vp):
    # U,V are encodings of s+c_i and s+c_j. Up,Vp encode their e-th powers.
    if V==unit or U==unit or D%e: return None
    L=D//e; a=isqrt(L-1)+1
    table={power(Up,pow(w,-e*l,R)):l for l in range(a)}
    for k in range(up(L,a)):
        key=power(Vp,pow(w,e*a*k,R))
        if key not in table: continue
        j=(a*k+table[key])%L
        # All e lifts, no extraction and no assumption that gcd(e,L)=1.
        for t in range(e):
            h=pow(w,j+t*L,R)
            if power(V,h)==U:return h
        return None
    return None


def shifted(A,c,e,R,unit,mul,power):
    # Decoded public A_k only. Here multiplication models point addition.
    y=unit;coef=1
    for k in range(e,-1,-1):
        y=mul(y,power(A[k],coef))
        if k:coef=coef*k*c*pow(e-k+1,-1,R)%R
    return y


def combined(rng):
    R,prime,D,N=1321,6637,132,7
    mul,power,g,one=field(R,prime)
    G=[one]
    for i in range(1,R):G.append(mul(G[-1],g))
    w=generator(R,D); H=[pow(w,k,R) for k in range(D)]
    # Test all lifts and a false multiplier in the order-R group, also e=2 | D/e.
    for e in (2,11):
        for h in H+[0,next(j for j in range(1,R) if j not in H)]:
            U,V=G[h],G[1]
            assert quotient_search(R,D,e,w,one,power,U,V,G[pow(h,e,R)],V)==(h if h in H else None)
    e=11;solved=miss=false=0
    periods=[sum(G[a*h%R][0] for h in H)%prime for a in range(R)]
    for v in range(R):
        s=rng.randrange(1,R);b=rng.randrange(1,R);alpha=(v*b-s)%R
        A=[G[pow(s,j,R)] for j in range(e+1)]
        # Artificial truncation to provoke false pairs; two recovery groups.
        bins={};candidates={}
        for i in range(-N//2+1,N//2+1):
            c=(alpha+i*b)%R;Y=mul(A[1],G[c])
            F=sum(power(Y,h)[0] for h in H[:D//12])*12%prime
            assert F==periods[(s+c)%R]
            key=F%16
            if key in bins:candidates.setdefault(key%2,(c,bins[key]))
            bins.setdefault(key,c)
        found=False
        for ci,cj in candidates.values():
            U,V=mul(A[1],G[ci]),mul(A[1],G[cj])
            Up,Vp=[shifted(A,c,e,R,one,mul,power) for c in (ci,cj)]
            assert Up==G[pow(s+ci,e,R)] and Vp==G[pow(s+cj,e,R)]
            h=quotient_search(R,D,e,w,one,power,U,V,Up,Vp)
            if h is None:false+=1;continue
            guess=(h*cj-ci)*pow(1-h,-1,R)%R
            assert guess==s and G[guess]==A[1];found=True
        if found:solved+=1
        else:miss+=1
    assert min(solved,miss,false)>0
    return dict(solved=solved,miss=miss,false=false,shifts=R,lifts=2*D)


def production_lifts(rng):
    # Heavy phase replaced only in this identity check: use scalar-field arithmetic.
    w=pow(7,(r-1)//d,r);L=d//E
    for j in [0,1,L-1,L,d-1]+[rng.randrange(d) for _ in range(123)]:
        h=pow(w,j,r);k,l=divmod(j%L,2**30)
        assert k<up(L,2**30) and pow(h,E,r)*pow(w,-E*l,r)%r==pow(w,E*2**30*k,r)
        assert pow(w,k*2**30+l+(j//L)*L,r)==h
    c=7;s=r-19;coef=1;acc=0
    # Check all E+1 shifted-power coefficients by Horner, no group shortcuts claimed.
    den=[0,1]
    for j in range(2,E+1):den.append((-(r//j))*den[r%j]%r)
    for k in range(E,-1,-1):
        acc=(acc*s+coef)%r
        if k:coef=coef*k*c*den[E-k+1]%r
    assert acc==pow(s+c,E,r)
    return dict(indices=128,coefficients=E+1)


if __name__=='__main__':
    rng=Random(json.load(sys.stdin)['seed'])
    print(json.dumps(dict(probability=certify(),work=work(),checks=arithmetic(rng),
                          exact=model_rows(),sample=larger(rng),ratios=short_ratios(rng),
                          census=census(),production=production(),end_to_end=combined(rng),
                          production_lifts=production_lifts(rng),digits=digit_tests(rng))))
