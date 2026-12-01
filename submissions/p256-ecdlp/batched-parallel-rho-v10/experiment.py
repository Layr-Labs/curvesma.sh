"""Combined evidence for the batched parallel-rho P-256 DLP construction.

Part A (parallel_batched_rho): runs the EXACT attack structure of proof.md
Section 1 -- m parallel r-adding walks advancing in lockstep, one shared
Montgomery batch inversion per round, full-memory exact collision
detection, modular-inverse recovery -- on five fixed, independently
verified prime-order elliptic curves, at the standard total-work budget
T=ceil(sqrt(pi*order/2)) summed across all walks. Reports success rate vs
the ideal birthday prediction 1-exp(-pi/4) and the required 0.39. This
directly tests that total work T suffices for parallel walks (no sqrt(m)
penalty) and that the batched inversion + recovery are correct (zero wrong
recoveries expected). Toy scale only; not a production guarantee.

Part B (montgomery_and_batchinv_check): verifies the CIOS Montgomery
modular multiplication (proof.md Section 3) computes a*b*R^-1 mod m
correctly for both production moduli p and r, and that the Montgomery
simultaneous (batch) inversion equals individual inversion. Functional
correctness only; instruction counts are analytic (proof.md Section 3).

Reads {"rho_trials": int, "mont_trials": int} from stdin; writes JSON.
"""
import json, math, random, sys

P256_P = int("ffffffff00000001000000000000000000000000ffffffffffffffffffffffff",16)
P256_R = int("ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551",16)
MASK64 = (1<<64)-1

CURVES = [
    {"p":1009,"a":519,"b":219,"order":1033,"P0":(1,235)},
    {"p":1009,"a":141,"b":143,"order":991,"P0":(0,446)},
    {"p":3001,"a":1159,"b":1467,"order":3019,"P0":(1,714)},
    {"p":5003,"a":1251,"b":2687,"order":4987,"P0":(0,1917)},
    {"p":10007,"a":4203,"b":4719,"order":9973,"P0":(0,2755)},
]

def ec_add(P,Q,p,a):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P; x2,y2=Q
    if x1==x2 and (y1+y2)%p==0: return None
    if P==Q: lam=(3*x1*x1+a)*pow(2*y1,p-2,p)%p
    else: lam=(y2-y1)*pow((x2-x1)%p,p-2,p)%p
    x3=(lam*lam-x1-x2)%p; y3=(lam*(x1-x3)-y1)%p
    return (x3,y3)

def ec_mul(k,P,p,a):
    R=None;Q=P
    while k>0:
        if k&1: R=ec_add(R,Q,p,a)
        Q=ec_add(Q,Q,p,a); k>>=1
    return R

def batch_inverse(vals,p):
    n=len(vals); pref=[1]*(n+1)
    for i in range(n):
        pref[i+1]=pref[i]*(vals[i] if vals[i]!=0 else 1)%p
    inv=pow(pref[n],p-2,p)
    out=[0]*n
    for i in range(n-1,-1,-1):
        if vals[i]!=0:
            out[i]=inv*pref[i]%p
            inv=inv*vals[i]%p
    return out

def run_curve(cv, m_walks, trials):
    p,a,b,order,P0 = cv["p"],cv["a"],cv["b"],cv["order"],cv["P0"]
    k=20
    T=math.ceil(math.sqrt(math.pi*order/2))
    rounds=max(1,math.ceil(T/m_walks))
    succ=0; wrong=0; batchinv_checks=0; batchinv_fails=0
    for t in range(trials):
        rng=random.Random((t*1000003)^p^order)
        x=rng.randrange(0,order)
        if x==0: succ+=1; continue
        Q=ec_mul(x,P0,p,a)
        tab=[(rng.randrange(0,order),rng.randrange(0,order)) for _ in range(k)]
        Rt=[ec_add(ec_mul(aj,P0,p,a),ec_mul(bj,Q,p,a),p,a) for aj,bj in tab]
        walks=[]
        for _ in range(m_walks):
            c=rng.randrange(0,order); d=rng.randrange(0,order)
            walks.append([ec_add(ec_mul(c,P0,p,a),ec_mul(d,Q,p,a),p,a),c,d])
        seen={}; found=False; rec=None
        for X,c,d in walks:
            key=X if X is not None else 'inf'
            if key in seen:
                oc,od=seen[key]
                if (od-d)%order!=0: rec=((c-oc)*pow((od-d)%order,order-2,order))%order; found=True; break
            else: seen[key]=(c,d)
        st=0
        while not found and st<rounds:
            st+=1
            dxs=[]
            for w in range(m_walks):
                X=walks[w][0]
                if X is None: dxs.append(0); continue
                Rj=Rt[X[0]%k]
                dxs.append(0 if (Rj is None or Rj[0]==X[0]) else (Rj[0]-X[0])%p)
            invs=batch_inverse(dxs,p)
            # spot-check one batched inverse against direct inverse
            if st==1 and m_walks>1:
                for w in range(m_walks):
                    if dxs[w]!=0:
                        batchinv_checks+=1
                        if invs[w]!=pow(dxs[w],p-2,p): batchinv_fails+=1
                        break
            for w in range(m_walks):
                X,c,d=walks[w]; j=(X[0]%k) if X is not None else 0
                aj,bj=tab[j]; Rj=Rt[j]
                if X is None: Xn=Rj
                elif Rj is None: Xn=X
                elif Rj[0]==X[0]: Xn=ec_add(X,Rj,p,a)
                else:
                    lam=(Rj[1]-X[1])*invs[w]%p
                    x3=(lam*lam-X[0]-Rj[0])%p; Xn=(x3,(lam*(X[0]-x3)-X[1])%p)
                nc=(c+aj)%order; nd=(d+bj)%order; walks[w]=[Xn,nc,nd]
                key=Xn if Xn is not None else 'inf'
                if key in seen:
                    oc,od=seen[key]
                    if (od-nd)%order!=0: rec=((nc-oc)*pow((od-nd)%order,order-2,order))%order; found=True; break
                else: seen[key]=(nc,nd)
            if found: break
        if found:
            if rec==x: succ+=1
            else: wrong+=1
    return {"order":order,"m_walks":m_walks,"budget_T":T,"trials":trials,
            "success_rate":succ/trials,"wrong":wrong,
            "batchinv_checks":batchinv_checks,"batchinv_fails":batchinv_fails}

def montmul(a,b,mod,s=4):
    modinv=(-pow(mod,-1,1<<64))%(1<<64)
    A=[0]*(s+2)
    al=[(a>>(64*i))&MASK64 for i in range(s)]
    bl=[(b>>(64*i))&MASK64 for i in range(s)]
    ml=[(mod>>(64*i))&MASK64 for i in range(s)]
    for i in range(s):
        carry=0
        for j in range(s):
            t=A[j]+al[j]*bl[i]+carry; A[j]=t&MASK64; carry=t>>64
        t=A[s]+carry; A[s]=t&MASK64; A[s+1]=t>>64
        mp=(A[0]*modinv)&MASK64
        t=A[0]+mp*ml[0]; carry=t>>64
        for j in range(1,s):
            t=A[j]+mp*ml[j]+carry; A[j-1]=t&MASK64; carry=t>>64
        t=A[s]+carry; A[s-1]=t&MASK64; A[s]=A[s+1]+(t>>64); A[s+1]=0
    res=0
    for i in range(s+1): res|=(A[i]&MASK64)<<(64*i)
    if res>=mod: res-=mod
    return res

def montgomery_check(trials):
    rng=random.Random(12345); out={}
    for name,mod in (("p",P256_P),("r",P256_R)):
        R=1<<256; Rinv=pow(R,-1,mod); fails=0
        for _ in range(trials):
            a=rng.randrange(0,mod); b=rng.randrange(0,mod)
            if montmul(a,b,mod)!=(a*b*Rinv)%mod: fails+=1
        out["montmul_mod_"+name]={"trials":trials,"fails":fails}
    # batch inverse == individual inverse
    bi_fails=0
    for _ in range(50):
        vals=[rng.randrange(1,P256_P) for _ in range(16)]
        inv=batch_inverse(vals,P256_P)
        for v,iv in zip(vals,inv):
            if iv!=pow(v,P256_P-2,P256_P): bi_fails+=1
    out["batch_inverse_vs_individual"]={"trials":50*16,"fails":bi_fails}
    return out

def main():
    raw=sys.stdin.read(); pl=json.loads(raw) if raw.strip() else {}
    rt=max(1,min(int(pl.get("rho_trials",150)),2000))
    mt=max(10,min(int(pl.get("mont_trials",200)),3000))
    per_curve=[run_curve(cv,8,rt) for cv in CURVES]
    rates=[c["success_rate"] for c in per_curve]
    print(json.dumps({
        "parallel_batched_rho":{
            "m_walks":8,"per_curve":per_curve,
            "min_success_rate":min(rates),"max_success_rate":max(rates),
            "ideal_birthday_prediction":1-math.exp(-math.pi/4),
            "required_threshold":0.39,
            "meets_threshold_every_curve":all(r>=0.39 for r in rates),
            "total_wrong":sum(c["wrong"] for c in per_curve),
            "total_batchinv_fails":sum(c["batchinv_fails"] for c in per_curve)},
        "montgomery_and_batchinv_check":montgomery_check(mt)}))

if __name__=="__main__": main()
