"""Reproduce witness35 bounds; only standard Python, no external data."""
import json
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import log2, prod
from random import Random

u = -0xd201000000010000
r = u**4-u*u+1
p = (u-1)**2*r//3+u
d = 2**19*3*10177*859267*2508409
L, B, P, T = 35, 2**80, 2**50, 2**22
D, M = L*d, 756*B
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


def certify():
    assert d == 34501456565136939024384 and (r-1)%d == 0 and d%12 == 0
    assert p%r == u%r and pow(p,12,r)==1 and all(pow(p,i,r)!=1 for i in (4,6))
    omega = pow(7,(r-1)//d,r)
    for l in (2,3,10177,859267,2508409):
        assert all(l%j for j in range(2,1+int(l**0.5))) and pow(omega,d//l,r)!=1
    assert pow(omega,d,r)==1 and (2*d*r)**5 <= p*(r-1)**5
    assert D+1 < B and M<r and M%(2*P)==0
    for t,a in primes+[(q,3)]:
        twos = (t-1)&(1-t)
        assert (t-1)//twos < twos and pow(a,(t-1)//2,t)==t-1
    assert len(set(t for t,_ in primes))==7 and 2*B*(p-1)**2*1024 < Q
    lam = F(d*M*M,r)
    hit = lam-lam*lam/2+lam/(2*r)
    a = F(d+2,r)+F(1,10**L)+F(1,p)+F(1,q)
    b = a+F(1,q)
    endpoint = 2*(M-1)*b
    budget = (M*M-1)*b*(F(1,P)+F(1,q))/T
    route = F(0)
    for s in range(1,51):
        density = F(1,2**s)+F(1,q)
        for n,cap in [(m*2**s,up(101*m,100)),(m*2**(s-1),up(51*m,100))]:
            gap = cap-1-n*density
            assert gap>0
            route += 2*density*(n+n*n*a)/gap**2
    sampler = ((L+4)*F(2**255-r+1,2**255)**64 + L*F(2**381-p,2**381)**64
               + 11*F(2**192-q,2**192)**64 + F(1,p**L))
    assert sampler<F(1,10**40)
    lower = hit-lam*(endpoint+budget+route)-F(2*M+2,r)-sampler
    assert lower > F(397,1000)
    return dict(omega=hex(omega), hit=float(hit), conditional_route=float(route),
                conditional_cap=float(budget), conditional_endpoint=float(endpoint),
                success_floor_9=lower.numerator*10**9//lower.denominator)


# Inclusive costs, summed across processors. Each transform includes all seven primes.
def ft(n,k):
    s = n.bit_length()-1
    assert n==2**s and 0<=k<s<=85
    return 7*n*(32*s+12*k+220)


@lru_cache(None)
def packed(leaves):
    if leaves==1:
        return 0
    # Height-68 tree over blocks of 341. The tail is padded with zero numerators
    # and denominators 1. Below a block use nearly equal halves, not a left comb.
    left = leaves//2
    right = leaves-left
    grid = 2*size(12*right)
    k = max(0, grid.bit_length()-1-30)
    return (packed(left)+packed(right)+6*ft(grid,k)
            +grid*(7*300+2*(1300+2000+80)+640))


def work():
    assert up(D//12,341)<=2**68 and 341*12*2**68<B
    # Each node starts with 2^18 groups of 341 leaves. Nodes can locally host
    # FFTs with 2^30 points. Redistribute children on joining processor groups.
    tr = packed(341*2**68) + sum(B*(2*k*40+200) for k in range(1,51))
    inv = sum(6*ft(2**s,min(50,s-1))+2**s*(7*100+3*1300+2000+80+300)
              for s in range(1,84))
    R = 8*B
    ring, wrap = ft(R,50), ft(2*B,50)
    inv += 5*(2*ring+2*wrap+10*B*7*50+2*B*1300+8*B*2000+B*80)
    # Full caches, both signed halves, six 7B chunks per 42B block.
    stream = (6*(ring+7*B*1300)+wrap+B*1300+18*(ring+B*1300)
              +108*(ring+7*(R*50+20*B)+7*B*2000)
              +16*(2*wrap+B*(1300+2000+80+14*50))+B*6000)
    # Newton gather, scatter, inter-level array moves and one-time constants.
    moves = 2**55*2**16 + 2**86*120
    # Cold pairing, field and table setup; table regenerated per processor.
    setup = 2**56 + P*(2**36+7*2**34*80+2**32)
    table = 2**22*P*3_000_000
    assert up(d//12,P)<=2**22
    # Queries plus table: sorted globally and only adjacent hits compared.
    join = P*(T*40_000_000+2**23*(288*1200+1275*2400+5000)+2**30)
    leaves = 341*2**68*7_000_000
    parts = dict(setup=setup,table=table,join=join,leaves=2*leaves,tree=2*tr,
                 reciprocal=2*inv,stream=2*stream,move=2*moves,
                 lists=2*M*10000,control=2*M*500)
    total = sum(parts.values())
    assert total**20 <= 20000**20 * 2**1849
    assert setup+table < 20000*2**86
    fixed = 2**42
    peak = fixed + max(40*(3*up(101*m,100)+2*up(51*m,100)),
                       80*m+2**45, 80*up(101*m,100)+3*608*2**23)
    assert peak<2**48 and (peak*P)**10 < 2**979
    return dict(instructions=total,log_work=log2(total/20000),parts=parts,
                ram_node=peak,ram_total=peak*P,preprocess=log2((setup+table)/20000))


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
    inv=expand([1],h,42*b); rem=n; out=[]
    for _ in range(3):
        buf=[0]*(43*b)
        for i in range(0,42*b,7*b):
            for j,x in enumerate(mul(rem,inv[i:i+7*b])):buf[i+j]=(buf[i+j]+x)%65537
        out.extend(buf[:42*b]);rem=[-x%65537 for x in mul(out[-b:],h)[b:]]
    assert out==expand(n,h,len(out))
    return {'crt_cases':69,'packed_leaves':342,'chunk_outputs':len(out)}


def toy(rng):
    # Order 577 in F_3463; the 48 nonzero cosets have a real period alias.
    R,prime,N,nodes=577,3463,8,4
    g=next(pow(j,6,prime) for j in range(2,prime) if pow(j,6,prime)!=1)
    G=[pow(g,i,prime) for i in range(R)]
    H=[h for h in range(1,R) if pow(h,12,R)==1]
    tab={G[h]:h for h in H}
    periods=[sum(G[a*h%R] for h in H)%prime for a in range(R)]
    assert len(tab)==12 and len(set(periods[1:]))==47
    for h,i,j in product(H,range(N),range(N)):
        v=[(h,k-i,0) for k in range(N)]+[(1,0,k-j) for k in range(N)]
        for a,b in combinations(range(2*N),2):
            prop=all((v[a][s]*v[b][t]-v[b][s]*v[a][t])%R==0 for s,t in combinations(range(3),2))
            assert prop==((a,b)==(i,N+j))
    drops=hits=recovered=false=0
    for _ in range(600):
        x,alpha,beta,gamma,delta=[rng.randrange(R) for _ in range(5)]
        if x==0 or not beta*delta:continue
        z=G[x]; mult=rng.randrange(1,R); keys=[rng.randrange(31) for _ in range(prime)]
        def route(start,step,offset):
            nonlocal drops
            rows=[[] for _ in range(nodes)]
            for i in range(-N//2,N//2):
                y=start*G[i*step%R]%prime
                val=sum(pow(y,h*mult%R,prime) for h in H)%prime
                assert val==periods[(offset+i*step)*mult%R]
                source=(i if i>=0 else -1-i)%nodes
                rows[source].append((keys[val],i))
            assert all(len(row)==N//nodes for row in rows)
            for bit in (1,2):
                nxt=[[] for _ in rows]
                for node,row in enumerate(rows):
                    sent=0
                    for k,i in row:
                        dest=node^((node^k)&bit)
                        if dest!=node:
                            if sent==2:drops+=1;continue
                            sent+=1
                        if len(nxt[dest])==3:drops+=1;continue
                        nxt[dest].append((k,i))
                rows=nxt
            assert all(k%nodes==j for j,row in enumerate(rows) for k,i in row)
            return [dict(reversed(row)) for row in rows]
        A=route(z*G[alpha]%prime,beta,x+alpha); C=route(G[gamma],delta,gamma)
        queries=[]
        for a,c in zip(A,C):
            for k in sorted(a.keys()&c.keys())[:2]:
                i,j=a[k],c[k]; b=(gamma+j*delta)%R
                if b:
                    y=pow(z*G[(alpha+i*beta)%R],pow(b,-1,R),prime)
                    queries.append((y,1,(i,b)));false+=y not in tab
        full=sorted(queries+[(y,0,h) for y,h in tab.items()]);found=False
        for left,right in zip(full,full[1:]):
            if left[0]==right[0] and not left[1] and right[1]:
                i,b=right[2];assert (left[2]*b-alpha-i*beta)%R==x;found=True
        witness=any((x+alpha+i*beta-h*(gamma+j*delta))%R==0 and (gamma+j*delta)%R!=0
                    for h,i,j in product(H,range(-N//2,N//2),range(-N//2,N//2)))
        assert not found or witness
        recovered+=found;hits+=witness
    assert drops and false and 0<recovered<hits
    return dict(drops=drops,false_candidates=false,recovered=recovered,witnesses=hits)


if __name__=='__main__':
    rng=Random(json.load(sys.stdin)['seed'])
    print(json.dumps(dict(probability=certify(),work=work(),arithmetic=arithmetic(rng),toy=toy(rng))))
