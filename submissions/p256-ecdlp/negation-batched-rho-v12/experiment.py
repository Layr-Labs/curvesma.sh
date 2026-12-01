"""Evidence for the negation-class batched parallel Pollard's-rho P-256 DLP
construction with distinguished-point (restart) detection (proof.md v12).

The walk operates on negation classes {P,-P} (sigma-rho, Wiener-Zuccherato
1999): the class space has (r-1)/2 elements, so the birthday collision
budget is T_neg=ceil(sqrt(pi*(r/2)/2)) = sqrt(2) fewer steps than plain
rho (~0.5 bit). The x-coordinate pair identity x(X+-Y)=xX+c1 i+c2 w -+ 2 yY
(yX w), i=1/(t-xX), underlies computing a point and its negation from one
inversion; here the transferable consequence used is that classes are
represented by their x-coordinate (identical for P and -P), so collision
detection is on x alone and the search space halves. Fruitless 2-cycles
(A->B->A), which occur ~1/(2k) of steps in a negation-class walk, are
detected by comparing the new x to the x two steps back and escaped by a
deterministic alternate adder (Bos-Kleinjung et al. 2010); the escape
point-ops are counted within the budget.

Three parts, one entrypoint.
A. neg_class_success: the negation-class batched walk (m=8 lockstep walks,
   shared Montgomery batch inversion, canonical even-y class reps, fruitless
   handling, recovery x=(ci-cj)(dj-di)^-1 mod r unifying the +- cases via
   canonicalization) with EXACT detection, budget capped at EXACTLY T_neg
   total point evaluations (m starts counted), on five fixed verified
   prime-order curves. Reports success vs required 0.39 and ideal
   1-exp(-pi/4), and wrong-recovery count.
B. dp_restart: the same negation-class walk with distinguished-point
   restart detection on the largest curve at two theta, confirming correct
   recovery (zero wrong) and that success tracks exact detection as
   1/theta shrinks relative to T_neg.
C. montgomery_and_batchinv: CIOS Montgomery multiply correct for both
   moduli p and r; Montgomery simultaneous inversion equals individual.

Reads {"rho_trials":int,"dp_trials":int,"mont_trials":int} from stdin.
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
def canon(X,c,d,p,order):
    if X is None: return X,c,d
    x,y=X
    if y>p//2: return (x,(p-y)%p),(-c)%order,(-d)%order
    return X,c,d

def neg_walk(cv,m_walks,trials,dp_bits=None):
    p,a,order,P0=cv["p"],cv["a"],cv["order"],cv["P0"];add,mul=ec_make(p,a);k=20
    T=math.ceil(math.sqrt(math.pi*(order/2)/2))   # negation-class total budget
    dmask=((1<<dp_bits)-1) if dp_bits else None
    succ=0;wrong=0
    for t in range(trials):
        rng=random.Random((t*1000003)^p^order^(dp_bits or 0))
        x=rng.randrange(0,order)
        if x==0: succ+=1;continue
        Q=mul(x,P0);tab=[(rng.randrange(0,order),rng.randrange(0,order)) for _ in range(k)]
        Rt=[add(mul(aj,P0),mul(bj,Q)) for aj,bj in tab]
        seen={};budget=T;found=False;rec=None;walks=[]
        def record(X,c,dd):
            nonlocal found,rec
            if dmask is not None:
                if X is not None and (X[0]&dmask)!=0: return 'walk'
            key=X[0] if X else 'inf'
            if key in seen:
                oc,od=seen[key]
                if (od-dd)%order: rec=((c-oc)*pow((od-dd)%order,order-2,order))%order;found=True
                return 'hit'
            else:
                seen[key]=(c,dd); return 'dp' if dmask is not None else 'walk'
        for _ in range(min(m_walks,budget)):
            c=rng.randrange(0,order);dd=rng.randrange(0,order)
            X=add(mul(c,P0),mul(dd,Q));X,c,dd=canon(X,c,dd,p,order);budget-=1
            walks.append([X,c,dd,None])
            if not found: record(X,c,dd)
        while not found and budget>0 and walks:
            # batched inversion of the m denominators
            dxs=[]
            for w in walks:
                X=w[0]
                if X is None: dxs.append(0);continue
                Rj=Rt[X[0]%k];dxs.append(0 if (Rj is None or Rj[0]==X[0]) else (Rj[0]-X[0])%p)
            invs=batch_inv(dxs,p)
            for wi,w in enumerate(walks):
                if budget<=0 or found: break
                X,c,dd,prevx=w;j=(X[0]%k) if X else 0;aj,bj=tab[j];Rj=Rt[j]
                if X is None: Xn=Rj
                elif Rj is None: Xn=X
                elif Rj[0]==X[0]: Xn=add(X,Rj)
                else:
                    lam=(Rj[1]-X[1])*invs[wi]%p;x3=(lam*lam-X[0]-Rj[0])%p;Xn=(x3,(lam*(X[0]-x3)-X[1])%p)
                nc=(c+aj)%order;nd=(dd+bj)%order;Xn,nc,nd=canon(Xn,nc,nd,p,order);budget-=1
                newx=Xn[0] if Xn else 'inf'
                if Xn is not None and newx==prevx and budget>0:   # fruitless 2-cycle escape
                    j2=(j+1)%k;aj2,bj2=tab[j2];Xn=add(X,Rt[j2]);nc=(c+aj2)%order;nd=(dd+bj2)%order
                    Xn,nc,nd=canon(Xn,nc,nd,p,order);budget-=1
                st='walk'
                if Xn is not None and not found: st=record(Xn,nc,nd)
                if dmask is not None and st=='dp':
                    # restart at distinguished point
                    c2=rng.randrange(0,order);d2=rng.randrange(0,order)
                    X2=add(mul(c2,P0),mul(d2,Q));X2,c2,d2=canon(X2,c2,d2,p,order)
                    walks[wi]=[X2,c2,d2,None]
                else:
                    walks[wi]=[Xn,nc,nd,X[0] if X else 'inf']
                if found: break
        if found:
            if rec==x: succ+=1
            else: wrong+=1
    return {"order":order,"budget_T_neg":T,"m_walks":m_walks,
            "theta":("1/%d"%(1<<dp_bits)) if dp_bits else "exact",
            "success_rate":succ/trials,"wrong":wrong}

def montmul(a,b,mod,s=4):
    modinv=(-pow(mod,-1,1<<64))%(1<<64);A=[0]*(s+2)
    al=[(a>>(64*i))&MASK64 for i in range(s)];bl=[(b>>(64*i))&MASK64 for i in range(s)];ml=[(mod>>(64*i))&MASK64 for i in range(s)]
    for i in range(s):
        carry=0
        for j in range(s):
            tt=A[j]+al[j]*bl[i]+carry;A[j]=tt&MASK64;carry=tt>>64
        tt=A[s]+carry;A[s]=tt&MASK64;A[s+1]=tt>>64
        mp=(A[0]*modinv)&MASK64;tt=A[0]+mp*ml[0];carry=tt>>64
        for j in range(1,s):
            tt=A[j]+mp*ml[j]+carry;A[j-1]=tt&MASK64;carry=tt>>64
        tt=A[s]+carry;A[s-1]=tt&MASK64;A[s]=A[s+1]+(tt>>64);A[s+1]=0
    res=0
    for i in range(s+1): res|=(A[i]&MASK64)<<(64*i)
    return res-mod if res>=mod else res
def mont_check(trials):
    rng=random.Random(777);out={}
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
    rt=max(1,min(int(pl.get("rho_trials",300)),2000))
    dt=max(1,min(int(pl.get("dp_trials",300)),2000))
    mt=max(10,min(int(pl.get("mont_trials",200)),3000))
    A=[neg_walk(cv,8,rt) for cv in CURVES]
    ar=[c["success_rate"] for c in A]
    B=[neg_walk(CURVES[-1],8,dt,dp_bits=db) for db in (1,2)]
    print(json.dumps({
        "neg_class_success":{"m_walks":8,"per_curve":A,"min_success":min(ar),"max_success":max(ar),
            "ideal_birthday":1-math.exp(-math.pi/4),"required":0.39,
            "meets_required_every_curve":all(r>=0.39 for r in ar),"total_wrong":sum(c["wrong"] for c in A)},
        "dp_restart":{"per_config":B,"total_wrong":sum(c["wrong"] for c in B),
            "note":"toy regime cramped (tiny T_neg); production loss m*2^d/T_neg ~ 2^-32 per proof.md Sec 5"},
        "montgomery_and_batchinv":mont_check(mt)}))
if __name__=="__main__": main()
