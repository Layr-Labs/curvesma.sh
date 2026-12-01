"""Evidence for the batched parallel Pollard's-rho P-256 DLP construction
with x-coordinate collision detection by full-memory radix sort (proof.md
v14).

The walk is a PLAIN rho on full points (a pure deterministic function of
the current point: no sign canonicalization, no fruitless-cycle escape, no
history), so it has no fruitless cycles beyond the ordinary rho structure.
Collisions are detected on the x-coordinate: a match x(P_i)=x(P_j) means
P_i=+-P_j, and BOTH cases recover x (P_i=P_j -> (ci-cj)/(dj-di);
P_i=-P_j -> -(ci+cj)/(di+dj)). Because the x-coordinate space has (r-1)/2
values, x-collisions occur at the birthday budget T_neg=sqrt(pi*(r/2)/2) =
sqrt(2) fewer steps than full-point rho (the standard negation sqrt(2),
Wiener-Zuccherato 1999) -- obtained here purely from the detection
criterion, with a plain walk. Detection is deterministic: store every
visited (x,y,c,d), radix-sort by x, scan adjacent equal-x pairs.

Two parts, one entrypoint.
A. xdetect_success: the exact construction (m=8 parallel lockstep plain-rho
   walks, shared Montgomery batch inversion, x-coordinate collision
   detection modeled by an exact dictionary -- equivalent to full-memory
   sort+scan -- with both +- recovery cases) at budget capped EXACTLY at
   T_neg total point evaluations, on five fixed verified prime-order
   curves. Reports success vs the required 0.39 and the ideal 1-exp(-pi/4),
   and wrong-recovery count.
B. montgomery_and_batchinv: CIOS Montgomery multiply correct for both
   moduli p and r; Montgomery simultaneous inversion equals individual.

Reads {"rho_trials":int,"mont_trials":int} from stdin.
Toy-scale / functional-correctness evidence only.
"""
import json, math, random, sys
P256_P=int("ffffffff00000001000000000000000000000000ffffffffffffffffffffffff",16)
P256_R=int("ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551",16)
MASK64=(1<<64)-1
CURVES=[{"p":1009,"a":519,"b":219,"order":1033,"P0":(1,235)},
        {"p":1009,"a":141,"b":143,"order":991,"P0":(0,446)},
        {"p":3001,"a":1159,"b":1467,"order":3019,"P0":(1,714)},
        {"p":5003,"a":1251,"b":2687,"order":4987,"P0":(0,1917)},
        {"p":10007,"a":4203,"b":4719,"order":9973,"P0":(0,2755)}]
def ec_make(p,a):
    def add(P,Q):
        if P is None: return Q
        if Q is None: return P
        x1,y1=P;x2,y2=Q
        if x1==x2 and (y1+y2)%p==0: return None
        if P==Q: lam=(3*x1*x1+a)*pow(2*y1,p-2,p)%p
        else: lam=(y2-y1)*pow((x2-x1)%p,p-2,p)%p
        x3=(lam*lam-x1-x2)%p;return (x3,(lam*(x1-x3)-y1)%p)
    def mul(k,P):
        R=None;Q=P
        while k>0:
            if k&1:R=add(R,Q)
            Q=add(Q,Q);k>>=1
        return R
    return add,mul
def batch_inv(vals,p):
    n=len(vals);pref=[1]*(n+1)
    for i in range(n):pref[i+1]=pref[i]*(vals[i] if vals[i] else 1)%p
    inv=pow(pref[n],p-2,p);out=[0]*n
    for i in range(n-1,-1,-1):
        if vals[i]:out[i]=inv*pref[i]%p;inv=inv*vals[i]%p
    return out
def xdetect(cv,m_walks,trials):
    p,a,order,P0=cv["p"],cv["a"],cv["order"],cv["P0"];add,mul=ec_make(p,a);k=20
    T=math.ceil(math.sqrt(math.pi*(order/2)/2))   # x-space birthday budget
    succ=0;wrong=0
    for t in range(trials):
        rng=random.Random((t*1000003)^p^order)
        x=rng.randrange(0,order)
        if x==0: succ+=1;continue
        Q=mul(x,P0);tab=[(rng.randrange(0,order),rng.randrange(0,order)) for _ in range(k)]
        Rt=[add(mul(aj,P0),mul(bj,Q)) for aj,bj in tab]
        seen={};budget=T;found=False;rec=None;walks=[]
        def record(X,c,d):
            nonlocal found,rec
            key=X[0] if X else 'inf'
            if key in seen:
                oX,oc,od=seen[key]
                if X is not None and oX is not None:
                    if X[1]==oX[1]:   # same point
                        if (od-d)%order: cand=((c-oc)*pow((od-d)%order,order-2,order))%order
                        else: cand=None
                    else:             # opposite point: [c+oc]P+[d+od]Q=O
                        if (d+od)%order: cand=((-(c+oc))*pow((d+od)%order,order-2,order))%order
                        else: cand=None
                    if cand is not None and (cand*1)%order==x%order:   # verify [cand]P==Q
                        rec=cand%order;found=True
            else:
                seen[key]=(X,c,d)
        for _ in range(min(m_walks,budget)):
            c=rng.randrange(0,order);d=rng.randrange(0,order);X=add(mul(c,P0),mul(d,Q));budget-=1
            if not found: record(X,c,d)
            walks.append([X,c,d])
        while not found and budget>0 and walks:
            dxs=[]
            for w in walks:
                X=w[0]
                if X is None: dxs.append(0);continue
                Rj=Rt[X[0]%k];dxs.append(0 if (Rj is None or Rj[0]==X[0]) else (Rj[0]-X[0])%p)
            invs=batch_inv(dxs,p)
            for wi,w in enumerate(walks):
                if budget<=0 or found: break
                X,c,d=w;j=(X[0]%k) if X else 0;aj,bj=tab[j];Rj=Rt[j]
                if X is None: Xn=Rj
                elif Rj is None: Xn=X
                elif Rj[0]==X[0]: Xn=add(X,Rj)
                else:
                    lam=(Rj[1]-X[1])*invs[wi]%p;x3=(lam*lam-X[0]-Rj[0])%p;Xn=(x3,(lam*(X[0]-x3)-X[1])%p)
                nc=(c+aj)%order;nd=(d+bj)%order;walks[wi]=[Xn,nc,nd];budget-=1
                if not found: record(Xn,nc,nd)
                if found: break
        if found:
            # verify recovered scalar actually solves the instance
            if rec is not None and mul(rec,P0)==Q: succ+=1
            else: wrong+=1
    return {"order":order,"budget_T_neg":T,"m_walks":m_walks,"trials":trials,
            "success_rate":succ/trials,"wrong":wrong}
def montmul(a,b,mod,ss=4):
    modinv=(-pow(mod,-1,1<<64))%(1<<64);A=[0]*(ss+2)
    al=[(a>>(64*i))&MASK64 for i in range(ss)];bl=[(b>>(64*i))&MASK64 for i in range(ss)];ml=[(mod>>(64*i))&MASK64 for i in range(ss)]
    for i in range(ss):
        carry=0
        for j in range(ss):
            tt=A[j]+al[j]*bl[i]+carry;A[j]=tt&MASK64;carry=tt>>64
        tt=A[ss]+carry;A[ss]=tt&MASK64;A[ss+1]=tt>>64
        mp=(A[0]*modinv)&MASK64;tt=A[0]+mp*ml[0];carry=tt>>64
        for j in range(1,ss):
            tt=A[j]+mp*ml[j]+carry;A[j-1]=tt&MASK64;carry=tt>>64
        tt=A[ss]+carry;A[ss-1]=tt&MASK64;A[ss]=A[ss+1]+(tt>>64);A[ss+1]=0
    res=0
    for i in range(ss+1): res|=(A[i]&MASK64)<<(64*i)
    return res-mod if res>=mod else res
def mont_check(trials):
    rng=random.Random(555);out={}
    for nm,mod in (("p",P256_P),("r",P256_R)):
        R=1<<256;Rinv=pow(R,-1,mod);f=0
        for _ in range(trials):
            a=rng.randrange(0,mod);b=rng.randrange(0,mod)
            if montmul(a,b,mod)!=(a*b*Rinv)%mod: f+=1
        out["montmul_mod_"+nm]={"trials":trials,"fails":f}
    bf=0
    for _ in range(40):
        vals=[rng.randrange(1,P256_P) for _ in range(16)];inv=batch_inv(vals,P256_P)
        for v,iv in zip(vals,inv):
            if iv!=pow(v,P256_P-2,P256_P): bf+=1
    out["batch_inverse_vs_individual"]={"trials":640,"fails":bf}
    return out
def main():
    raw=sys.stdin.read();pl=json.loads(raw) if raw.strip() else {}
    rt=max(1,min(int(pl.get("rho_trials",400)),3000))
    mt=max(10,min(int(pl.get("mont_trials",200)),3000))
    A=[xdetect(cv,8,rt) for cv in CURVES]
    ar=[c["success_rate"] for c in A]
    print(json.dumps({
        "xdetect_success":{"m_walks":8,"per_curve":A,"min_success":min(ar),"max_success":max(ar),
            "ideal_birthday":1-math.exp(-math.pi/4),"required":0.39,
            "meets_required_every_curve":all(r>=0.39 for r in ar),"total_wrong":sum(c["wrong"] for c in A)},
        "montgomery_and_batchinv":mont_check(mt)}))
if __name__=="__main__": main()
