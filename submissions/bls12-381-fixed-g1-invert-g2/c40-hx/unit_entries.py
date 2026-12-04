"";import json,sys,os;_HERE=os.path.dirname(os.path.abspath(__file__));_DIR=os.path.join(_HERE,"files")if os.path.exists(os.path.join(_HERE,"files","filtsim.py"))else _HERE;sys.path.insert(0,_DIR);import filtsim;from filtsim import npt,U4;MID={};LAST=[];MUF,MUG,EXCESS=740.3,498.7,1.09;CHARGED,CK=.86,7.67;U5,G1=7.3,20.6
def cn(v):return next(w for w in(v*u for u in U4)if w.real>0 and w.imag>=0)
def cost(a):return U5*a if a<=4 else G1
def comb(i,p,m,pr):
	q=MID.get(p,{});c=cn(m)
	if c==1 and not q:return
	d=MID.setdefault(i,{})
	for k,x in([(1,pr[-2]-sum(q.values()))]if c!=1 else[])+list(q.items()):k=cn(c*k);d[k]=d.get(k,.0)+x
def stats(rows,alive):
	h={};mu=mp=mc=.0
	for i,r in enumerate(rows):
		if not alive[i]:continue
		for c,v in r.items():
			if c>=0:
				for a in abs(v.real),abs(v.imag):
					if a:h[a]=h.get(a,0)+1
		q=MID.get(i,{});u=r[-2]-sum(q.values());mu+=u;mp+=u;mc+=U5*u
		for k,x in q.items():mp+=x*npt(k);mc+=x*sum(cost(abs(z))for z in(k.real,k.imag)if z)
	return dict(explicit=sum(h.values()),ones=h.get(1,0),xcost=sum(cost(a)*n for a,n in h.items()),mid=mp,mid_unit=mu,mid_cost=mc,hist={str(int(k)):h[k]for k in sorted(h)[:8]})
def main():
	req=json.load(sys.stdin)
	if req.get("mode")=="ecm_detection":
		r=filtsim.ecm_detection(log2U=int(req.get("log2U",13)),seed0=int(req.get("seed",7)),pdet=float(req.get("pdet",0.999)),reps=int(req.get("reps",12)));env=r["envelope"]
		print(json.dumps(dict(mode="ecm_detection",log2U=int(req.get("log2U",13)),pdet=r["pdet"],U=r["U"],R=r["R"],drops_mean=round(r["drops_mean"],2),base_NU=round(r["base"],5),mean_NU=round(r["mean"],5),mean_shift=round(r["shift"],4),coin_sd=round(r["coin_sd"],6),envelope_10c=round(env,6),sd_over_envelope=round(r["sd_over_env"],3),ok=bool(r["sd_over_env"]<=0.25 and abs(r["shift"])<=0.02))));return
	log2U=int(req.get("log2U",12));seed=int(req.get("seed",1));W=int(req.get("weight",250));assert 10<=log2U<=17;MID.clear();L,ex=69.5,float(req.get("excess",EXCESS));cols,w,rows,w_mid=filtsim.build_system(L,(MUF/L,MUG/L),ex,seed,log2U);Usamp=sum(1 for(s_,t)in cols if t>=.8);rows2,nc=filtsim.purge(rows,len(cols),max(2,int(filtsim.PEXC*Usamp)),False);n,ncl,avg,maxc,cw,st=filtsim.merge(rows2,len(cols),(W,),kmax=64,verbose=False,hook=sys.modules[__name__])[W];tot=st['explicit']+st['mid'];unit=(st['ones']+st['mid_unit'])/tot;k5=(st['xcost']+st['mid_cost'])/tot
	print(json.dumps(dict(log2U=log2U,seed=seed,U_over_N=round(Usamp/n,3),mean_row_weight=round(avg,2),max_coef=int(maxc),explicit_fraction=round(st['explicit']/tot,4),unit_of_explicit=round(st['ones']/st['explicit'],4),implicit_nonunit_of_implicit=round(1-st['mid_unit']/st['mid'],4),unit_fraction=round(unit,4),charged_unit_fraction=CHARGED,small_shares=[round(st['hist'].get(str(c),0)/tot,5)for c in(2,3,4)],k5=round(k5,3),charged_k5=CK,ok=unit>=CHARGED,explicit_hist=st['hist'])))
if __name__=="__main__":sys.modules.setdefault("unit_entries",sys.modules[__name__]);main()
