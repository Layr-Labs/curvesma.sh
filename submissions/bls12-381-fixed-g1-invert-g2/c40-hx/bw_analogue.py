"";import json,os,random,sys
# Constructive Block Wiedemann observability experiment for H-X (c40).
# Earlier packages' [10x] only PARSED a record of analogue ranks. This module BUILDS small two-sided-NFS analogue
# square systems A=[M|S] over F_r (M: N sparse orbit columns with chi-like small coefficients; S: s dense Schirokauer
# columns), plants a one-dimensional right kernel k=(w,c) with the Schirokauer part c nonzero, and RECOMPUTES, by exact
# linear algebra mod r:
#   (i)   reachability: with n_r = n - s random starting blocks V0 = B z (B = [M|0], the s Schirokauer columns zeroed),
#         the block-Krylov space [V0, B V0, B^2 V0, ...] reaches rank N = rank B in d <= ceil(N/n_r)+1 steps
#         (Kaltofen 1995 / Villard 1997 for uniform starts);
#   (ii)  observability for the PRODUCTION block-diagonal projection X (s singleton block-rows on the pad coordinates =
#         the zero columns of B, the remaining coordinates shuffled into m-s blocks, each block-row a uniform
#         combination): the stacked map [X; XB; ...; X B^{e-1}], e <= ceil(D/m)+1, is injective on span(S)+Im(B), i.e.
#         the observability minor is nonzero for THIS structured support (not a generic dense projection);
#   (iii) recovery: dim ker A = 1, its generator (w,c) has c != 0, and A(w,c) = 0.
# Controls blind the projection X on the planted kernel's support with nullity held at 1, so observability (ii) and
# recovery (iii) FAIL while reachability still holds -- the checks therefore have teeth. Exact arithmetic throughout;
# no dependency on the rest of the package.

def inv(a,r):return pow(a%r,r-2,r)

def rref(M,ncol,r):
    # in-place RREF of a copy; returns (reduced rows, pivot columns)
    A=[row[:] for row in M];R=len(A);piv=[];row=0
    for c in range(ncol):
        p=None
        for i in range(row,R):
            if A[i][c]%r:p=i;break
        if p is None:continue
        A[row],A[p]=A[p],A[row];iv=inv(A[row][c],r);A[row]=[(x*iv)%r for x in A[row]]
        for i in range(R):
            if i!=row and A[i][c]%r:
                f=A[i][c]%r;Ai=A[i];Ar=A[row];A[i]=[(Ai[j]-f*Ar[j])%r for j in range(ncol)]
        piv.append(c);row+=1
        if row==R:break
    return A,piv

def rank_cols(cols,D,r):
    # cols: list of column vectors (len D); rank over F_r
    rows=[[cols[c][i] for c in range(len(cols))] for i in range(D)]
    return len(rref(rows,len(cols),r)[1])

def nullspace(A,r):
    D=len(A);red,piv=rref(A,D,r);free=[c for c in range(D) if c not in piv]
    vecs=[]
    for fc in free:
        v=[0]*D;v[fc]=1
        for ri,pc in enumerate(piv):v[pc]=(-red[ri][fc])%r
        vecs.append(v)
    return len(free),vecs

def mv(B,x,r):return [sum(B[i][j]*x[j] for j in range(len(x)))%r for i in range(len(B))]
def vmat(row,B,r):
    D=len(row);return [sum(row[k]*B[k][j] for k in range(D))%r for j in range(D)]

def build(seed,N=120,s=7,m=16,n=11,r=65537,control=False):
    rng=random.Random("hx:%s:%s:%s:%s:%s:%s"%(seed,N,m,n,r,control))
    D=N+s;n_r=n-s
    # orbit block M with full column rank N (retry sparse draws); dense Schirokauer columns S.
    while True:
        A=[[0]*D for _ in range(D)]
        for i in range(D):
            for c in rng.sample(range(N),rng.randint(3,8)):A[i][c]=rng.choice([1,r-1,2,r-2,3,r-3])
            for c in range(N,D):A[i][c]=rng.randrange(r)
        Mcols=[[A[i][c] for i in range(D)] for c in range(N)]
        if rank_cols(Mcols,D,r)==N:break
    # plant a 1-dim kernel with c (SM part) != 0 by fixing the last SM column
    k=[rng.randrange(1,r) for _ in range(D)];last=D-1
    ivk=inv(k[last],r)
    for i in range(D):
        acc=sum(A[i][j]*k[j] for j in range(D) if j!=last)%r;A[i][last]=(-acc*ivk)%r
    nul,kv=nullspace(A,r);kvec=kv[0] if kv else None
    c_nz=kvec is not None and any(kvec[j]%r for j in range(N,D))
    B=[[A[i][j] if j<N else 0 for j in range(D)] for i in range(D)]
    rankB=rank_cols([[B[i][j] for i in range(D)] for j in range(D)],D,r)
    S=[[A[i][N+t] for i in range(D)] for t in range(s)]
    # (i) reachability from n_r random B z starting blocks
    d_pred=-(-N//max(n_r,1))+1
    V=[mv(B,[rng.randrange(r) for _ in range(D)],r) for _ in range(n_r)]
    allc=[c[:] for c in V];blk=[c[:] for c in V];d_actual=None
    for step in range(1,d_pred+3):
        rk=rank_cols(allc,D,r)
        if rk>=N:d_actual=step-1;break
        blk=[mv(B,c,r) for c in blk];allc+=blk
    reach=rank_cols(allc,D,r)
    if d_actual is None:d_actual=d_pred+3
    # (ii) observability for structured block-diagonal X
    coords=list(range(N));rng.shuffle(coords)
    ng=max(m-s,1);groups=[coords[i::ng] for i in range(ng)]
    X=[]
    for t in range(s):
        row=[0]*D;row[N+t]=rng.randrange(1,r);X.append(row)
    for g in groups:
        row=[0]*D
        for cc in g:row[cc]=rng.randrange(r)
        X.append(row)
    if control and kvec is not None:
        supp=[j for j in range(D) if kvec[j]%r]
        for row in X:
            for j in supp:row[j]=0
    e_pred=-(-D//m)+1
    stacked=[row[:] for row in X];cur=[row[:] for row in X]
    for _ in range(e_pred-1):
        cur=[vmat(row,B,r) for row in cur];stacked+=cur
    sub=[c[:] for c in S]+[[B[i][j] for i in range(D)] for j in range(N)]
    sub_dim=rank_cols(sub,D,r)
    img=[mv(stacked,v,r) for v in sub]
    obs_rank=rank_cols(img,len(stacked),r)
    observable=(obs_rank==sub_dim)
    recovered=(nul==1 and c_nz and observable)
    return dict(N=N,D=D,s=s,m=m,n_r=n_r,r=r,d_pred=d_pred,e_pred=e_pred,rankB=rankB,
                reach_rank=reach,reach_full=(reach>=N),d_actual=d_actual,
                nullity=nul,kernel_c_nonzero=bool(c_nz),sub_dim=sub_dim,obs_rank=obs_rank,
                observable=bool(observable),recovered=bool(recovered),control=control)

def check(seed=1,N=90,instances=4,controls=2):
    rng=random.Random("hxcheck:%s:%s"%(seed,N))
    prim=[];ctrl=[]
    for t in range(instances):
        m=rng.choice([12,16,20]);n=rng.choice([10,11,12])
        prim.append(build(seed*1000+t,N=N,s=7,m=m,n=n))
    for t in range(controls):
        ctrl.append(build(seed*1000+500+t,N=N,s=7,m=16,n=11,control=True))
    prim_ok=all(r['reach_full'] and r['d_actual']<=r['d_pred'] and r['nullity']==1 and r['kernel_c_nonzero']
                and r['observable'] and r['obs_rank']==r['sub_dim'] and r['recovered'] and r['rankB']==r['N']
                for r in prim)
    ctrl_ok=all(r['nullity']==1 and (not r['observable']) and (not r['recovered']) and r['reach_full'] for r in ctrl)
    return dict(ok=bool(prim_ok and ctrl_ok and len(prim)>=instances),
                instances=len(prim),controls=len(ctrl),primary=prim,control=ctrl)

if __name__=="__main__":
    req=json.load(sys.stdin) if not sys.stdin.isatty() else {}
    r=check(int(req.get("seed",1)),int(req.get("N",90)),int(req.get("instances",4)),int(req.get("controls",2)))
    keep=('N','D','s','m','n_r','d_pred','d_actual','reach_rank','rankB','nullity','sub_dim','obs_rank','observable','recovered','kernel_c_nonzero')
    out=dict(ok=r['ok'],instances=r['instances'],controls=r['controls'],
             primary=[{k:p[k] for k in keep} for p in r['primary']],
             control=[{k:c[k] for k in ('nullity','observable','recovered','reach_full')} for c in r['control']])
    print(json.dumps(out))
