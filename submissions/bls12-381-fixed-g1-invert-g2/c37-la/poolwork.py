"""Recompute a work pool's sums (stats16 pool_d.sums[P]: work, work2) from the regenerated pool rows (c36).

Not an experiment: the S, G and K pools are 3,936,000 draws (hours of CPU). Usage:
    python3 poolwork.py S [first_draw last_draw]      -> JSON sums of model16.evaluate over the pool's rows

A pool row is a draw (seed, index) of common12.regenerate_pair whose a is canonical (ideal_canonical.canonical_a),
inside the class-scaled region (model16.reg: Q_a(a) <= s_c theta_region A^2 and Q_b(b) <= (lam_c A^2 - kap Q_a(a)), via model16.pool_row),
not a P2/P2 row (model16.skip) and whose canonical a-run (runs16.run) has T >= RUN_TMIN (shorter runs are charged through RUN_ALLOW and D_SUP).
At c35's constants this reproduces the stored S work to 2e-11; G and K come out 4.5e-5 and 3.6e-5 above the stored sums, and c36 uses the
recomputed (larger-basis) sums throughout.
"""
import base64,json,lzma,os,sys
from fractions import Fraction as F
_H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,_H)
import common12 as C,model16 as M,runs16 as ZJ,ideal_canonical as IC
def canonical(cfg,a):
	try:return IC.canonical_a(a,cfg['matrix_a'],100000)[0]
	except RuntimeError:return IC.canonical_a(a,cfg['matrix_a'],10**7)[0]
def rows(cfg,seed,lo,hi):
	qa,da,_=C.integer_metric(cfg['matrix_a']);qb,db,_=C.integer_metric(cfg['matrix_b']);A2=cfg['production_A_squared'];kap=F(cfg['production_region_kap'])
	units=ZJ.unit_list();out=[]
	for i in range(lo,hi):
		a,b,aq,bq=C.regenerate_pair(cfg,seed,i);lam,th=M.reg(cfg,a)
		if F(bq)>(lam*A2-kap*F(aq,da))*db or F(aq,da)>th*A2 or not canonical(cfg,a):continue
		r=M.pool_row(cfg,seed,i)
		if not r['inreg']or M.skip(r):continue
		lim=int(th*A2*da);l,h=list(ZJ.run(a,units,qa,lim))[-2:];r['T']=h-l+1
		if r['T']<M.RUN_TMIN:continue
		r['lrs']=ZJ.lrs(a,l,h,qa,da,A2,lam,kap);out.append(r)
	return out
if __name__=="__main__":
	P=sys.argv[1];st=C.stats();cfg,pd=st['config'],st['pool_d'];N=pd['draws_per_seed']
	lo,hi=(int(sys.argv[2]),int(sys.argv[3]))if len(sys.argv)>3 else(0,N)
	geo=M.Geometry(cfg,F(cfg['production_theta']));ret,cost=M.retentions(M.OP);R=[]
	for sd in pd['pools'][P]:R+=rows(cfg,sd,lo,hi)
	s=M.evaluate(R,1.,geo,M.OP,ret,cost)['sums'];print(json.dumps(dict(pool=P,draws=[lo,hi],rows=len(R),work=s['work'],work2=s['work2'],stored_work=pd['sums'][P]['work'],stored_work2=pd['sums'][P]['work2'])))
