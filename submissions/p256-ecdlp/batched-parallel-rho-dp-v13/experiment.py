"""Evidence for the batched parallel Pollard's-rho P-256 DLP construction
with distinguished-point (restart) collision detection (proof.md v11).

Three parts, one entrypoint (the track permits one initial run).

A. exact_budget_success: the exact attack core -- m parallel lockstep
   r-adding walks, one shared Montgomery batch inversion per round,
   modular-inverse recovery -- on five fixed verified prime-order curves,
   with collision detection by EXACT full memoization and a budget capped
   at EXACTLY T=ceil(sqrt(pi*order/2)) total point evaluations (the m
   starting points are counted in the budget). This isolates the
   random-mapping success heuristic from any distinguished-point effect.
   Reports success vs the required 0.39 and the ideal 1-exp(-pi/4).

B. dp_restart_mechanism: the production detection method -- walks restart
   from fresh random starts when they hit a distinguished point, a
   collision is detected at a shared DP -- on the largest toy curve, at
   budget T. Confirms DP recovery is correct (zero wrong) and that the
   measured success approaches exact detection as the distinguished
   fraction theta shrinks (segment length 1/theta toward << T). At
   production parameters the DP detection loss is m*2^d/T ~ 2^-32
   (analytic, proof.md Section 5); the toy regime is deliberately cramped
   (tiny T), so these rates are a lower bound on the production behavior.

C. montgomery_and_batchinv: the CIOS Montgomery multiply computes
   a*b*R^-1 mod m correctly for both production moduli p and r, and the
   Montgomery simultaneous inversion equals individual inversion.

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

def exact_budget(cv,m_walks,trials):
    p,a,order,P0=cv["p"],cv["a"],cv["order"],cv["P0"];add,mul=ec_make(p,a);k=20
    T=math.ceil(math.sqrt(math.pi*order/2));succ=0;wrong=0
    for t in range(trials):
        rng=random.Random((t*1000003)^p^order)
        x=rng.randrange(0,order)
        if x==0: succ+=1;continue
        Q=mul(x,P0);tab=[(rng.randrange(0,order),rng.randrange(0,order)) for _ in range(k)]
        Rt=[add(mul(aj,P0),mul(bj,Q)) for aj,bj in tab]
        seen={};budget=T;found=False;rec=None;walks=[]
        for _ in range(min(m_walks,budget)):
            c=rng.randrange(0,order);dd=rng.randrange(0,order);X=add(mul(c,P0),mul(dd,Q));budget-=1
            key=X if X else 'inf'
            if key in seen:
                oc,od=seen[key]
                if (od-dd)%order: rec=((c-oc)*pow((od-dd)%order,order-2,order))%order;found=True;break
            else: seen[key]=(c,dd)
            walks.append([X,c,dd])
        while not found and budget>0 and walks:
            dxs=[]
            for w in walks:
                X=w[0]
                if X is None: dxs.append(0);continue
                Rj=Rt[X[0]%k];dxs.append(0 if (Rj is None or Rj[0]==X[0]) else (Rj[0]-X[0])%p)
            invs=batch_inv(dxs,p)
            for wi,w in enumerate(walks):
                if budget<=0 or found: break
                X,c,dd=w;j=(X[0]%k) if X else 0;aj,bj=tab[j];Rj=Rt[j]
                if X is None: Xn=Rj
                elif Rj is None: Xn=X
                elif Rj[0]==X[0]: Xn=add(X,Rj)
                else:
                    lam=(Rj[1]-X[1])*invs[wi]%p;x3=(lam*lam-X[0]-Rj[0])%p;Xn=(x3,(lam*(X[0]-x3)-X[1])%p)
                nc=(c+aj)%order;nd=(dd+bj)%order;walks[wi]=[Xn,nc,nd];budget-=1
                key=Xn if Xn else 'inf'
                if key in seen:
                    oc,od=seen[key]
                    if (od-nd)%order: rec=((nc-oc)*pow((od-nd)%order,order-2,order))%order;found=True;break
                else: seen[key]=(nc,nd)
        if found:
            if rec==x: succ+=1
            else: wrong+=1
    return {"order":order,"budget_T":T,"m_walks":m_walks,"trials":trials,"success_rate":succ/trials,"wrong":wrong}

def dp_restart(cv,m_walks,dbits,trials):
    p,a,order,P0=cv["p"],cv["a"],cv["order"],cv["P0"];add,mul=ec_make(p,a);k=20
    T=math.ceil(math.sqrt(math.pi*order/2));dmask=(1<<dbits)-1;succ=0;wrong=0
    for t in range(trials):
        rng=random.Random((t*1000003)^p^order^dbits)
        x=rng.randrange(0,order)
        if x==0: succ+=1;continue
        Q=mul(x,P0);tab=[(rng.randrange(0,order),rng.randrange(0,order)) for _ in range(k)]
        Rt=[add(mul(aj,P0),mul(bj,Q)) for aj,bj in tab]
        dptab={};budget=T;found=False;rec=None
        def fresh():
            c=rng.randrange(0,order);dd=rng.randrange(0,order);return [add(mul(c,P0),mul(dd,Q)),c,dd]
        walks=[fresh() for _ in range(m_walks)]
        isdp=lambda X:(X is None) or ((X[0]&dmask)==0)
        while not found and budget>0:
            for wi in range(m_walks):
                if budget<=0 or found: break
                X,c,dd=walks[wi];j=(X[0]%k) if X else 0;aj,bj=tab[j];Rj=Rt[j]
                if X is None: Xn=Rj
                elif Rj is None: Xn=X
                elif Rj[0]==X[0]: Xn=add(X,Rj)
                else:
                    inv=pow((Rj[0]-X[0])%p,p-2,p);lam=(Rj[1]-X[1])*inv%p
                    x3=(lam*lam-X[0]-Rj[0])%p;Xn=(x3,(lam*(X[0]-x3)-X[1])%p)
                nc=(c+aj)%order;nd=(dd+bj)%order;budget-=1
                if isdp(Xn):
                    key=Xn if Xn else 'inf'
                    if key in dptab:
                        oc,od=dptab[key]
                        if (od-nd)%order: rec=((nc-oc)*pow((od-nd)%order,order-2,order))%order;found=True;break
                    else: dptab[key]=(nc,nd)
                    walks[wi]=fresh()
                else: walks[wi]=[Xn,nc,nd]
        if found:
            if rec==x: succ+=1
            else: wrong+=1
    return {"order":order,"budget_T":T,"theta":"1/%d"%(1<<dbits),"success_rate":succ/trials,"wrong":wrong}

def montmul(a,b,mod,s=4):
    modinv=(-pow(mod,-1,1<<64))%(1<<64);A=[0]*(s+2)
    al=[(a>>(64*i))&MASK64 for i in range(s)];bl=[(b>>(64*i))&MASK64 for i in range(s)];ml=[(mod>>(64*i))&MASK64 for i in range(s)]
    for i in range(s):
        carry=0
        for j in range(s):
            t=A[j]+al[j]*bl[i]+carry;A[j]=t&MASK64;carry=t>>64
        t=A[s]+carry;A[s]=t&MASK64;A[s+1]=t>>64
        mp=(A[0]*modinv)&MASK64;t=A[0]+mp*ml[0];carry=t>>64
        for j in range(1,s):
            t=A[j]+mp*ml[j]+carry;A[j-1]=t&MASK64;carry=t>>64
        t=A[s]+carry;A[s-1]=t&MASK64;A[s]=A[s+1]+(t>>64);A[s+1]=0
    res=0
    for i in range(s+1): res|=(A[i]&MASK64)<<(64*i)
    return res-mod if res>=mod else res

def mont_check(trials):
    rng=random.Random(999);out={}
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
    rt=max(1,min(int(pl.get("rho_trials",250)),2000))
    dt=max(1,min(int(pl.get("dp_trials",250)),2000))
    mt=max(10,min(int(pl.get("mont_trials",200)),3000))
    A=[exact_budget(cv,8,rt) for cv in CURVES]
    ar=[c["success_rate"] for c in A]
    B=[dp_restart(CURVES[-1],8,db,dt) for db in (1,2)]
    print(json.dumps({
        "exact_budget_success":{"m_walks":8,"per_curve":A,"min_success":min(ar),"max_success":max(ar),
            "ideal_birthday":1-math.exp(-math.pi/4),"required":0.39,
            "meets_required_every_curve":all(r>=0.39 for r in ar),"total_wrong":sum(c["wrong"] for c in A)},
        "dp_restart_mechanism":{"per_config":B,"total_wrong":sum(c["wrong"] for c in B),
            "note":"toy regime is cramped (tiny T); production loss m*2^d/T ~ 2^-32 per proof.md Sec 5"},
        "montgomery_and_batchinv":mont_check(mt)}))

if __name__=="__main__": main()
