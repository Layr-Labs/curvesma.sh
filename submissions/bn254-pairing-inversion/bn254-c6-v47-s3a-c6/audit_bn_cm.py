BH='sensitivity'
BG='boot_dp_surv_margin'
BF='f_node_log2'
BE='boot_x_ea'
BD='boot_root_retained_bytes_log2'
BC='mem_1own_log2'
BB='b2_build_1p_ram_log2'
BA='b2_1p_ram_log2'
B9='score_1node_ram_log2'
B8='emit_1own_ram_log2'
B7='list_1node_ram_log2'
B6='fail_terms'
B5='ram_log2'
B4='success'
B3='succ_exact'
B2='merge_backsub_errors'
B1='k5_exp'
B0='N_sw_U'
A_='n_nonprim_in'
Az='n_prim_in'
Ay='diagnostics'
Ax='boot_mini'
Aw='ht_run'
Av='zero_float_geom'
Au='all_off'
At='descbk'
As='lat_lll'
Ar='lat_b2'
Aq='phi_dag_one'
Ap='declared.json'
B='files'
Ah='checks'
Ag='boot_root_bytes_log2'
Af='score_numerator'
Ae='post_merge_cols_lost'
Ad='filtsim_cur20'
Ac='plan59'
Ab=range
AP="kernel-emulation and boot-replay checks; not in the default run because of the board's per-run time limit"
AO='K_gate'
AN='boot_dp'
AM='kernels_v32.s'
AL='two_logs'
AK=bool
A8='u13'
A7='kernels'
A6=SystemExit
A1='not_run'
A0='all_on'
z=float
y=max
s='part'
r=abs
o=1.
n='claim'
m='rows'
j=None
d='stor_bound'
c='claim_exact'
b=all
a=str
U='per_cell'
T=print
S='exp_run'
R=True
P='la'
N=int
G='descent'
F='geometry'
E=dict
D='ok'
C=round
import json,math as l,sys,time
from pathlib import Path
A=Path(__file__).resolve().parent
i=A/B if(A/B/Ap).is_file()else A
if a(i)not in sys.path:sys.path.insert(0,a(i))
import model_bn254_v6 as M,verify_bn254_v6 as V,descent_bn254_v6 as DESC,hx_z6 as An,c6_adaptive as AZ,v20_lat_b2 as Z,v25_verify as Aa,boot_dp as A5,boot_mini as AJ,v32_verify as Bn,pt_verify as Ao,os

def verify_s3a_c6_and_sectors(kpath):
	import random,re,math;from fractions import Fraction as Fr;import stor_bound as SB
	M64=(1<<64)-1;S64=1<<63;kraw=SB.ko(kpath).read();klines=kraw.splitlines()
	def ps(path,seg):
		raw=klines;ins=[];on=False;macs={};cm=None;rp=None
		for ln in raw:
			st=ln.split('//',1)[0].strip()
			if ln.strip().startswith('//@seg '):snm=ln.strip().split()[1];on=(snm in seg if isinstance(seg,(tuple,list,set))else snm==seg);continue
			if ln.strip().startswith('//@end'):on=False;continue
			if not on or not st or st.startswith('.arch'):continue
			if st.startswith('.macro '):
				ps0=st[7:].split(None,1);nm=ps0[0];ag=[x.strip()for x in ps0[1].split(',')]if len(ps0)>1 else[];cm=(nm,ag,[]);continue
			if st=='.endm':macs[cm[0]]=(cm[1],cm[2]);cm=None;continue
			if cm is not None:cm[2].append(st);continue
			if st.startswith('.rept '):rp=(int(st.split()[1]),[]);continue
			if st=='.endr':ins.extend(rp[1]*rp[0]);rp=None;continue
			dst=rp[1]if rp is not None else ins;tok=st.split(None,1)
			if tok[0]in macs:
				ag,bd=macs[tok[0]];vs=[x.strip()for x in tok[1].split(',')]if len(tok)>1 else[]
				for bl in bd:
					x0=bl
					for a0,v0 in zip(ag,vs):x0=x0.replace('\\'+a0,v0)
					dst.append(x0)
			else:dst.append(st)
		lb={};cl=[];nlb={}
		for ln in ins:
			if ln.endswith(':'):
				k_=ln[:-1]
				if k_.isdigit():nlb.setdefault(k_,[]).append(len(cl))
				else:lb[k_]=len(cl)
			else:cl.append(ln)
		for i_,ln in enumerate(cl):
			for d_ in('1','2'):
				if ln.endswith(' '+d_+'f')or ln.endswith(','+d_+'f'):
					tgt=next(p_ for p_ in nlb[d_]if p_>i_);kn=f'__n{d_}_{tgt}';lb[kn]=tgt;cl[i_]=ln[:-2]+kn
		return cl,lb
	STOP_PC=0xdead0000
	_rxs=re.compile(r',(?![^\[]*\])').split
	def ru(ins,lb,r0,mem,mx=500000,bmem=None,pc0=0,pc_ge=None):
		R=[0]*32;R[30]=STOP_PC
		for k0,v0 in r0.items():R[k0]=v0&M64
		Z=N0=C0=V0=0;pc=pc0;ops=0;lops=0;n_i=len(ins)
		dec=[]
		for ln in ins:
			op,rest=(ln.split(None,1)+[''])[:2];dec.append((op,[x.strip()for x in _rxs(rest)]if rest else[],ln))
		def rg(t):return 31 if t in('xzr','wzr')else int(t[1:])
		def gr(t):
			if t in('xzr','wzr'):return 0
			v0=R[int(t[1:])];return(v0&0xffffffff)if t[0]=='w' else v0
		def sr(t,v0):
			if t in('xzr','wzr'):return
			R[int(t[1:])]=(v0&0xffffffff)if t[0]=='w' else(v0&M64)
		def im(t):return int(t.lstrip('#'),0)
		while pc<n_i:
			ops+=1
			if pc_ge is not None and pc>=pc_ge:lops+=1
			if ops>mx:raise RuntimeError('emu timeout')
			op,a0,ln=dec[pc];pc+=1
			if op=='ret':
				tgt=R[30]if not a0 else R[rg(a0[0])]
				if tgt==STOP_PC:break
				pc=tgt;continue
			if op=='mov':sr(a0[0],im(a0[1])if a0[1].startswith('#')else gr(a0[1]))
			elif op=='ld64b':
				rt=rg(a0[0]);rn=rg(a0[1].strip('[]'));ad=R[rn]
				assert ad%64==0 and rt%2==0 and rt<=22 and not(rt<=rn<rt+8)
				for k0 in range(8):R[rt+k0]=mem.get(ad+8*k0,0)
			elif op=='st64b':
				rt=rg(a0[0]);rn=rg(a0[1].strip('[]'));ad=R[rn]
				assert ad%64==0 and rt%2==0 and rt<=22 and not(rt<=rn<rt+8)
				for k0 in range(8):mem[ad+8*k0]=R[rt+k0]
			elif op=='ldr':
				pi=len(a0)==3 and a0[2].startswith('#');inside=a0[1].strip('[]');pp=[x.strip()for x in inside.split(',')]
				if len(pp)==1:ad=R[rg(pp[0])]
				elif len(pp)==2:ad=(R[rg(pp[0])]+(im(pp[1])if pp[1].startswith('#')else R[rg(pp[1])]))&M64
				else:sh=int(pp[2].split('#')[1]);ad=(R[rg(pp[0])]+(R[rg(pp[1])]<<sh))&M64
				sr(a0[0],mem.get(ad,0))
				if pi:R[rg(pp[0])]=(R[rg(pp[0])]+im(a0[2]))&M64
			elif op=='str':
				pi=len(a0)==3 and a0[2].startswith('#');inside=a0[1].strip('[]');pp=[x.strip()for x in inside.split(',')]
				if len(pp)==1:ad=R[rg(pp[0])]
				elif len(pp)==2:ad=(R[rg(pp[0])]+(im(pp[1])if pp[1].startswith('#')else R[rg(pp[1])]))&M64
				else:sh=int(pp[2].split('#')[1]);ad=(R[rg(pp[0])]+(R[rg(pp[1])]<<sh))&M64
				mem[ad]=gr(a0[0])
				if pi:R[rg(pp[0])]=(R[rg(pp[0])]+im(a0[2]))&M64
			elif op=='ldp':
				pi=len(a0)==4 and a0[3].startswith('#');inside=a0[2].strip('[]');pp=[x.strip()for x in inside.split(',')]
				ad=(R[rg(pp[0])]+(im(pp[1])if len(pp)>1 else 0))&M64;sr(a0[0],mem.get(ad,0));sr(a0[1],mem.get(ad+8,0))
				if pi:R[rg(pp[0])]=(R[rg(pp[0])]+im(a0[3]))&M64
			elif op=='stp':
				inside=a0[2].strip('[]');pp=[x.strip()for x in inside.split(',')]
				ad=(R[rg(pp[0])]+(im(pp[1])if len(pp)>1 else 0))&M64;mem[ad]=gr(a0[0]);mem[ad+8]=gr(a0[1])
			elif op=='ldadd':
				ad=R[rg(a0[2].strip('[]'))];ov=mem.get(ad,0);mem[ad]=(ov+gr(a0[0]))&M64;sr(a0[1],ov)
			elif op=='bfi':
				lsb=im(a0[2]);wd=im(a0[3]);msk=(1<<wd)-1;sr(a0[0],(gr(a0[0])&~(msk<<lsb))|((gr(a0[1])&msk)<<lsb))
			elif op=='blr':R[30]=pc;pc=R[rg(a0[0])]
			elif op in('add','adds','sub','subs','adc','adcs','sbc','sbcs'):
				w32=a0[0][0]=='w';mk_=0xffffffff if w32 else M64;sg_=1<<31 if w32 else S64
				x0=gr(a0[1]);y0=im(a0[2])if a0[2].startswith('#')else gr(a0[2])
				if len(a0)==4 and a0[3].startswith('lsl'):y0=(y0<<int(a0[3].split('#')[1]))&mk_
				if op.startswith('add'):r1=x0+y0;C0=1 if r1>mk_ else 0
				elif op.startswith('adc'):r1=x0+y0+C0;C0=1 if r1>mk_ else 0
				elif op.startswith('sub'):r1=x0-y0;C0=1 if x0>=y0 else 0
				else:r1=x0-y0-(1-C0);C0=1 if x0>=y0+(1-C0)else 0
				res=r1&mk_
				if op.endswith('s'):Z=1 if res==0 else 0;N0=1 if res>=sg_ else 0
				sr(a0[0],res)
			elif op in('cmp','cmn'):
				w32=a0[0][0]=='w';mk_=0xffffffff if w32 else M64;sg_=1<<31 if w32 else S64
				x0=gr(a0[0]);y0=im(a0[1])if a0[1].startswith('#')else gr(a0[1])
				if op=='cmp':r1=x0-y0;C0=1 if x0>=y0 else 0
				else:r1=x0+y0;C0=1 if r1>mk_ else 0
				res=r1&mk_;Z=1 if res==0 else 0;N0=1 if res>=sg_ else 0
			elif op=='csel':
				cnd=a0[3];tk=(C0==1)if cnd=='hs'else(C0==0)if cnd=='lo'else(Z==1)if cnd=='eq'else(Z==0)
				sr(a0[0],gr(a0[1])if tk else gr(a0[2]))
			elif op=='and':
				y0=(~int(a0[2][2:],0)&M64)if a0[2].startswith('#~')else(im(a0[2])if a0[2].startswith('#')else gr(a0[2]))
				sr(a0[0],gr(a0[1])&y0)
			elif op=='orr':
				y0=im(a0[2])if a0[2].startswith('#')else gr(a0[2])
				if len(a0)==4 and a0[3].startswith('lsl'):y0=(y0<<int(a0[3].split('#')[1]))&M64
				sr(a0[0],gr(a0[1])|y0)
			elif op=='eor':sr(a0[0],gr(a0[1])^gr(a0[2]))
			elif op=='lsr':sh0=(im(a0[2])if a0[2].startswith('#')else gr(a0[2]))&63;sr(a0[0],gr(a0[1])>>sh0)
			elif op=='staddb':ad=R[rg(a0[1].strip('[]'))];bmem[ad]=(bmem.get(ad,0)+gr(a0[0]))&0xff
			elif op=='mul':sr(a0[0],(gr(a0[1])*gr(a0[2]))&M64)
			elif op=='umulh':sr(a0[0],(gr(a0[1])*gr(a0[2]))>>64)
			elif op=='b':pc=lb[a0[0]]
			elif op=='cbz':
				if gr(a0[0])==0:pc=lb[a0[1]]
			elif op=='cbnz':
				if gr(a0[0])!=0:pc=lb[a0[1]]
			elif op=='cset':
				cnd=a0[1];sr(a0[0],1 if((C0==1)if cnd=='hs'else(C0==0)if cnd=='lo'else(Z==1)if cnd=='eq'else(Z==0))else 0)
			elif op.startswith('b.'):
				cc=op[2:];tk=(C0==0)if cc=='lo'else(C0==1)if cc=='hs'else(C0==1 and Z==0)if cc=='hi'else(Z==1)if cc=='eq'else(Z==0)if cc=='ne'else(N0==0)
				if tk:pc=lb[a0[0]]
			else:raise RuntimeError(f'unhandled op {ln}')
		return R,mem,(lops if pc_ge is not None else ops)
	rng=random.Random(20261129);errs=0
	pv=1009;r0v=373;pr=17;Nc=128;i1,l1=ps(kpath,'list_p1');i2,l2=ps(kpath,'list_b1_p2')
	CB,TB,BB,PB,OB=0x10000,0x20000,0x30000,0x40000,0x100000;mm={}
	_,mm,o1=ru(i1,l1,{7:pr,12:CB,13:TB,14:TB+8*Nc,20:r0v,21:pv,22:1},mm)
	er=[];ec={};cu=pr
	for k0 in range(Nc):cu=(cu+r0v)%pv;er.append(cu);ec[cu]=ec.get(cu,0)+1
	for k0 in range(Nc):errs+=mm.get(TB+8*k0)!=er[k0]
	for rv,cv in ec.items():errs+=mm.get(CB+8*rv)!=cv
	bo=[rng.randrange(1,1<<52)for _ in range(Nc)];bo[0]=(1<<49)-1;bo[1]=(1<<52)-1
	for k0,v0 in enumerate(bo):mm[BB+8*k0]=v0
	co=OB;st={}
	for rv in range(pv):st[rv]=co;mm[PB+8*rv]=co;co+=8*mm.get(CB+8*rv,0)
	_,mm,o2=ru(i2,l2,{19:TB,20:BB,21:TB+8*Nc,22:8,25:PB},mm)
	eb={}
	for rv,bv in zip(er,bo):eb.setdefault(rv,[]).append(bv)
	for rv,ls in eb.items():errs+=[mm.get(st[rv]+8*k0)for k0 in range(len(ls))]!=ls
	i3d,l3d=ps(kpath,('list_b2_p2_dispatch','list_b2_p2_w8_k52','list_b2_p2_w8_k49','list_b2_p2_w4_k52','list_b2_p2_w4_k49'))
	ixp,lxp=ps(kpath,'x16_nobfi_pos');ixb,lxb=ps(kpath,'x16_nobfi_bnd2')
	b2_rates={};b2_e2e_ok=True
	for Wv,kv in((8,52),(8,49),(4,52),(4,49)):
		shv=3 if Wv==8 else 2;mskv=Wv-1;sgn=f'list_b2_p2_w{Wv}_k{kv}'
		i3k,l3k=ps(kpath,sgn)
		PP,OP0,ON0=0x200000,0x400000,0x500000;mb2={};sc={}
		bk=[rng.randrange(1,1<<kv)for _ in range(Nc)];bk[0]=(1<<kv)-1;bk[1]=1
		for k0 in range(Nc):mb2[TB+8*k0]=er[k0];mb2[BB+8*k0]=bk[k0];sc[er[k0]>>shv]=sc.get(er[k0]>>shv,0)+1
		cp=OP0;cn=ON0;sp={};sn={}
		for sb in range((pv>>shv)+1):sp[sb]=cp;sn[sb]=cn;mb2[PP+8*sb]=cp;cp+=8*sc.get(sb,0);cn+=8*sc.get(sb,0)
		_,mb2,o3k=ru(i3k,l3k,{19:TB,20:BB,21:TB+8*Nc,22:8,24:mskv<<kv,25:PP,26:ON0-OP0},mb2)
		b2_rates[f'w{Wv}_k{kv}']=C((o3k-1)/Nc,4)
		ep={};en={}
		for rv,bv in zip(er,bk):ep.setdefault(rv>>shv,[]).append(((rv&mskv)<<kv)|bv);en.setdefault(rv>>shv,[]).append(((mskv-(rv&mskv))<<kv)|bv)
		for sb in ep:errs+=[mb2.get(sp[sb]+8*k0)for k0 in range(len(ep[sb]))]!=ep[sb];errs+=[mb2.get(sn[sb]+8*k0)for k0 in range(len(en[sb]))]!=en[sb]
		mbc={};sb0=2;rv_c=[sb0*Wv+(k0%Wv)for k0 in range(Nc)];bk_c=[rng.randrange(1,1<<kv)for _ in range(Nc)];bk_c[0]=(1<<kv)-1;bk_c[1]=1
		for k0 in range(Nc):mbc[TB+8*k0]=rv_c[k0];mbc[BB+8*k0]=bk_c[k0]
		mbc[PP+8*sb0]=OP0
		_,mbc,o3d=ru(i3d,l3d,{19:TB,20:BB,21:TB+8*Nc,22:8,24:mskv<<kv,25:PP,26:ON0-OP0,28:kv,29:Wv},mbc)
		errs+=(o3d-o3k>5)
		BASE64=1<<60;wl=5;bm_p={};bm_n={};bm_b={}
		ru(ixp,lxp,{22:OP0,23:OP0+8*Nc,10:BASE64,19:wl},mbc,bmem=bm_p)
		ru(ixp,lxp,{22:ON0,23:ON0+8*Nc,10:BASE64,19:wl},mbc,bmem=bm_n)
		ru(ixb,lxb,{22:OP0,21:OP0+8*Nc,10:BASE64,19:wl,24:kv,25:1,26:1},mbc,bmem=bm_b)
		ex_p={};ex_n={};ex_b={}
		for rv,bv in zip(rv_c,bk_c):
			ln0=rv&mskv;ap=BASE64+(ln0<<kv)+bv;an=BASE64+((mskv-ln0)<<kv)+bv
			ex_p[ap]=(ex_p.get(ap,0)+wl)&0xff;ex_n[an]=(ex_n.get(an,0)+wl)&0xff
			if 1<=ln0<=2:ex_b[ap]=(ex_b.get(ap,0)+wl)&0xff
		c_ok=(bm_p==ex_p and bm_n==ex_n and bm_b==ex_b and bm_p.get(BASE64+(1<<kv)+1,0)==ex_p[BASE64+(1<<kv)+1])
		b2_e2e_ok&=c_ok;errs+=not c_ok
	r_b2_max=max(b2_rates.values())
	i4,l4=ps(kpath,'bcast_ls64');SB0,DB0=0x600000,0x700000
	for k0 in range(128):mm[SB0+8*k0]=rng.randrange(1<<64)
	_,mm,o4=ru(i4,l4,{19:SB0,20:DB0,21:SB0+1024},mm)
	for k0 in range(128):errs+=mm.get(DB0+8*k0)!=mm.get(SB0+8*k0)
	i5,l5=ps(kpath,('b1_row_sec','delta_b1_copy'));cpc=l5['delta_b1_copy'];epc=l5['seg_b1_row_sec'];DTB,RBASE,OBUF=0x800000,0x900000,0xA00000;nr5=16;m5={};ex5=[]
	for k0 in range(nr5):
		so=k0*1024;nb=rng.randrange(1,4)*256;eo=so+nb
		m5[DTB+16*k0]=so;m5[DTB+16*k0+8]=eo
		for w0 in range(0,nb,8):v5=rng.randrange(1<<64);m5[RBASE+so+w0]=v5;ex5.append(v5)
	R5,m5,o5=ru(i5,l5,{19:DTB,24:RBASE,21:nr5,22:cpc,25:OBUF},m5,pc0=epc,pc_ge=epc)
	got5=[m5.get(OBUF+8*k0)for k0 in range(len(ex5))]
	clob_ok=True
	for sgn_ in('b1_copy','b1_flush','delta_b1_copy'):
		m_=re.search(rf'//@seg {sgn_}\n(.*?)//@end',kraw,re.S)
		regs_={int(t_)for t_ in re.findall(r'\b[xw](\d+)\b',m_.group(1))}
		clob_ok&=regs_.isdisjoint({19,21,22,23,24})
	i5_bad=['ret'if ln=='ret x23'else ln for ln in i5];neg_caught=False
	try:ru(i5_bad,l5,{19:DTB,24:RBASE,21:nr5,22:cpc,25:OBUF},dict(m5),mx=20000,pc0=epc)
	except RuntimeError:neg_caught=True
	brs_ok=(got5==ex5 and R5[21]==0 and R5[30]==l5['.Lbrs']+4 and R5[30]!=STOP_PC and R5[23]==STOP_PC and o5==6*nr5+2 and clob_ok and neg_caught)
	errs+=not brs_ok;r_brs=(o5-2)/nr5
	i_iv,l_iv=ps(kpath,'inv64_odd');iv_err=0;iv_x3=0
	for x0_ in[1,3,5,7,(1<<64)-1]+[rng.randrange(1<<64)|1 for _ in range(32)]:
		Riv,_,oiv=ru(i_iv,l_iv,{0:x0_},{});iv_err+=((x0_*Riv[1])&M64!=1)+(oiv!=21)
		if x0_==3:iv_x3=Riv[1]
	errs+=iv_err+(iv_x3!=0xaaaaaaaaaaaaaaab)
	i7,l7=ps(kpath,'emit8_step1');errs+=len(i7)!=7
	AT,B0,B1,B2,PT0,EP0=0x100000,0x200000,0x210000,0x220000,0x300000,0x400000;m7={}
	for s0 in range(8):m7[PT0+8*s0]=EP0+s0*0x10000
	am=[(1,0x1000,B0),(2,0x2000,B1),(3,0x3000,B2),(1,0x1000,B0),(0,0,B0)]
	for k0,(sn0,rb0,bp0)in enumerate(am):
		m7[AT+64*k0]=PT0+8*sn0;m7[AT+64*k0+8]=rb0;m7[AT+64*k0+16]=bp0
		for zi in range(3,8):m7[AT+64*k0+8*zi]=0
	bm=[11,22,0,44,55]
	for k0 in range(5):m7[B0+8*k0]=bm[k0];m7[B1+8*k0]=bm[(k0+1)%5];m7[B2+8*k0]=bm[(k0+2)%5]
	R7={1:8,2:AT,5:0,26:64,27:1};ex7={s0:[]for s0 in range(8)}
	for k0 in range(5):
		sn0,rb0,bp0=am[k0];bv0=m7[bp0+8*k0];ex7[sn0].append(rb0+bv0)
		R7,m7,o7=ru(i7,l7,{1:8,2:R7[2],5:R7[5],26:64,27:1},m7);errs+=o7!=7
	for s0 in range(8):
		stp=EP0+s0*0x10000;cn=(m7[PT0+8*s0]-stp)//8;errs+=[m7[stp+8*k0]for k0 in range(cn)]!=ex7[s0]
	dat=M.load_data();t4=dat['t4_geom'];ez=t4['EMB_ZK'];U6=[]
	for um in t4['UMATS']:
		v0=[um[r0][0]for r0 in range(6)]
		U6.append([sum(v0[k0]*ez[pl][k0][0]for k0 in range(6))**2+sum(v0[k0]*ez[pl][k0][1]for k0 in range(6))**2 for pl in range(3)])
	Cf=[[Fr(x).limit_denominator(10**9)-1 for x in u]for u in U6]
	Cflt=[[float(x)for x in row]for row in Cf]
	def cl(P0,g0):
		o0=[];n0=len(P0);fv=[g0[0]*p0[0]+g0[1]*p0[1]+g0[2]*p0[2]for p0 in P0]
		for i0 in range(n0):
			p1,p2,a1,b1=P0[i0],P0[(i0+1)%n0],fv[i0],fv[(i0+1)%n0]
			if a1>=0:o0.append(p1)
			if a1*b1<0:s0=a1/(a1-b1);o0.append((p1[0]+s0*(p2[0]-p1[0]),p1[1]+s0*(p2[1]-p1[1]),p1[2]+s0*(p2[2]-p1[2])))
		return o0
	def ar(P0):return abs(sum(P0[i0][0]*P0[i0-1][1]-P0[i0-1][0]*P0[i0][1]for i0 in range(len(P0))))if len(P0)>2 else Fr(0)
	T0=[(Fr(1),Fr(0),Fr(0)),(Fr(0),Fr(1),Fr(0)),(Fr(0),Fr(0),Fr(1))]
	def frot(ui,sh):
		tg=[U6[ui][(j0-sh)%3]for j0 in(0,1,2)]
		return min(range(6),key=lambda vi:max(abs(U6[vi][j0]-tg[j0])for j0 in(0,1,2)))
	def bsec(cuts):
		iv=[(None,cuts[0])]+[(cuts[i0],cuts[i0+1])for i0 in range(len(cuts)-1)]+[(cuts[-1],None)]
		secs=[];tot=Fr(0)
		for cr in range(3):
			c1,c2=(cr+1)%3,(cr+2)%3;g1=[0,0,0];g1[cr]=1;g1[c1]=-1;g2=[0,0,0];g2[cr]=1;g2[c2]=-1
			Fc=cl(cl(T0,g1),g2);u3,u5=frot(3,cr),frot(5,cr)
			for l3,h3 in iv:
				P3=Fc
				if l3 is not None:P3=cl(P3,[Cf[u3][m0]-l3 for m0 in(0,1,2)])
				if h3 is not None:P3=cl(P3,[h3-Cf[u3][m0]for m0 in(0,1,2)])
				if len(P3)<3:continue
				for l5,h5 in iv:
					P0=P3
					if l5 is not None:P0=cl(P0,[Cf[u5][m0]-l5 for m0 in(0,1,2)])
					if h5 is not None:P0=cl(P0,[h5-Cf[u5][m0]for m0 in(0,1,2)])
					a2=ar(P0)
					if a2>0:
						tot+=a2;Mk=[float(max(Cf[k0][0]*v[0]+Cf[k0][1]*v[1]+Cf[k0][2]*v[2]for v in P0))+1e-9 for k0 in range(6)]
						secs.append((float(a2),Mk,cr,float(l3)if l3 is not None else -1e9,float(h3)if h3 is not None else 1e9,float(l5)if l5 is not None else -1e9,float(h5)if h5 is not None else 1e9))
		return secs,tot
	cuts8=[Fr(c_,100)for c_ in(-56,-46,-36,-27,-18,-9,0,12,26,45,70)]
	cuts2=[Fr(-15,100)]
	secs8,tot8=bsec(cuts8);secs2,tot2=bsec(cuts2);nsec8=len(secs8);nsec2=len(secs2)
	QA,SH=M.QA_MAX,.455;SH0,SH1,sh3=SH,QA-SH,SH**3
	Fq=lambda q:q**3/3.-.75*q**4+.6*q**5-q**6/6.
	inv_I=1./(.15**3+(3./QA**3)*(Fq(QA)-Fq(.15)))
	f8=[(s[0],s[1][0],s[1][1],s[1][2],s[1][3],s[1][4],s[1][5])for s in secs8]
	f2=[(s[0],s[1][0],s[1][1],s[1][2],s[1][3],s[1][4],s[1][5])for s in secs2]
	def mk_bn(fs):
		pms=[sum(1<<k for k in range(6)if q[1+k]>0.)for q in fs]
		return[[(q[0],tuple((k,-1./q[1+k])for k in range(6)if m>>k&1),tuple((k,-1./q[1+k])for k in range(6)if not(m>>k&1)and q[1+k]<0.))for q,pm in zip(fs,pms)if not(m&~pm)]for m in range(64)]
	b8=mk_bn(f8);b2=mk_bn(f2);C00,C01,C02=Cflt[0];C10,C11,C12=Cflt[1];C20,C21,C22=Cflt[2];C30,C31,C32=Cflt[3];C40,C41,C42=Cflt[4];C50,C51,C52=Cflt[5];_ceil=math.ceil;_floor=math.floor
	def evs(qa,e0,e1,e2,bn,K,sc):
		c0=qa*(C00*e0+C01*e1+C02*e2);c1=qa*(C10*e0+C11*e1+C12*e2);c2=qa*(C20*e0+C21*e1+C22*e2);c3=qa*(C30*e0+C31*e1+C32*e2);c4=qa*(C40*e0+C41*e1+C42*e2);c5=qa*(C50*e0+C51*e1+C52*e2)
		cs=c0,c1,c2,c3,c4,c5;m=(c0<0)|(c1<0)<<1|(c2<0)<<2|(c3<0)<<3|(c4<0)<<4|(c5<0)<<5;qc=QA if 1.-qa>QA else 1.-qa;vp=vs=0.;rp=0;i0=K/SH0;d0=SH0/K;i1=K/SH1;d1=SH1/K
		for ar,lq,hq in bn[m]:
			lo=0.;hi=qc
			for k,im in lq:
				t=cs[k]*im
				if t>lo:lo=t
			for k,im in hq:
				t=cs[k]*im
				if t<hi:hi=t
			if lo>hi:continue
			if lo<=SH:
				if hi>=SH:h0=SH
				else:u=hi*i0;n=int(u);h0=(n+1 if u>n else n)*d0;h0=SH if h0>SH else h0
				h3=h0*h0*h0;rp+=1;vp+=ar*h3
				if sc:l0=0. if lo<=0. else int(lo*i0)*d0;vs+=ar*(h3-l0*l0*l0)
			if hi>SH:
				if hi>=QA:h1=QA
				else:u=(hi-SH)*i1;n=int(u);h1=SH+(n+1 if u>n else n)*d1;h1=QA if h1>QA else h1
				h3=h1*h1*h1;rp+=1;vp+=ar*(h3-sh3)
				if sc:l1=SH if lo<=SH else SH+int((lo-SH)*i1)*d1;vs+=ar*(h3-l1*l1*l1)
		return vp*inv_I,rp,vs*inv_I
	NQ,NG,NS=32,4,4;tris=[]
	for ix in range(NG):
		for iy in range(NG):
			x0,x1=ix/NG,(ix+1)/NG;y0,y1=iy/NG,(iy+1)/NG
			tris.append(((x0,y0),(x1,y0),(x0,y1)));tris.append(((x1,y1),(x1,y0),(x0,y1)))
	Hst=NQ*len(tris);sums=[0.]*5;vars_=[0.]*5;_rmc=random.Random(20261129);_rnd=_rmc.random;du=1./NQ
	for iq in range(NQ):
		u0=iq/NQ
		for(p0,p1,p2)in tris:
			p00,p01=p0;dx1,dy1=p1[0]-p00,p1[1]-p01;dx2,dy2=p2[0]-p00,p2[1]-p01
			v0=[];v1=[];v2=[];v3=[];v4=[]
			for _ in range(NS):
				qa=QA*((u0+du*_rnd())**(1./3.));r1=_rnd();r2=_rnd()
				if r1+r2>1.:r1=1.-r1;r2=1.-r2
				ux=p00+r1*dx1+r2*dx2;vy=p01+r1*dy1+r2*dy2
				if ux+vy>1.:ux=1.-ux;vy=1.-vy
				s1a,r1a,ssc=evs(qa,ux,vy,1.-ux-vy,b8,M.K_RAD_B1A,True);s1b,r1b,_=evs(qa,ux,vy,1.-ux-vy,b2,M.K_RAD_B1B,False)
				v0.append(s1a);v1.append(r1a);v2.append(ssc);v3.append(s1b);v4.append(r1b)
			for idx,vl in enumerate((v0,v1,v2,v3,v4)):mu=sum(vl)/NS;sums[idx]+=mu;vars_[idx]+=sum((x-mu)**2 for x in vl)/(NS-1)/NS
	mc_m=[sums[k0]/Hst for k0 in range(5)];mc_se=[math.sqrt(vars_[k0])/Hst for k0 in range(5)];mc_ub=[mc_m[k0]+3.78*mc_se[k0]for k0 in range(5)]
	xG,yG,_,_,_,AR=M.build_exact_int_geom(t4);Pq=dat['pool_quad'];wa,wb,ra0,rb0=Pq['wa'],Pq['wb'],Pq['ra0'],Pq['rb0_ga']
	nn=wa*int(round(ra0*ra0))*AR;GA=t4['GA'];Lc=[[0.]*6 for _ in range(6)]
	for i0 in range(6):
		for j0 in range(i0+1):sv=GA[i0][j0]-sum(Lc[i0][k0]*Lc[j0][k0]for k0 in range(j0));Lc[i0][j0]=math.sqrt(sv)if i0==j0 else sv/Lc[j0][j0]
	Li=[[0.]*6 for _ in range(6)]
	for i0 in range(6):
		Li[i0][i0]=1./Lc[i0][i0]
		for j0 in range(i0):Li[i0][j0]=-sum(Lc[i0][k0]*Li[k0][j0]for k0 in range(j0,i0))/Lc[i0][i0]
	s8c=[[s for s in secs8 if s[2]==c0]for c0 in range(3)];s2c=[[s for s in secs2 if s[2]==c0]for c0 in range(3)]
	u35=[(frot(3,c0),frot(5,c0))for c0 in range(3)]
	_sp=math.sumprod;qf=lambda mat,v:v[0]*_sp(mat[0],v)+v[1]*_sp(mat[1],v)+v[2]*_sp(mat[2],v)+v[3]*_sp(mat[3],v)+v[4]*_sp(mat[4],v)+v[5]*_sp(mat[5],v)
	def embe(v):
		sq=[sum(v[k0]*ez[pl][k0][0]for k0 in range(6))**2+sum(v[k0]*ez[pl][k0][1]for k0 in range(6))**2 for pl in range(3)];ts=sq[0]+sq[1]+sq[2];return(sq[0]/ts,sq[1]/ts,sq[2]/ts)
	def fsec(eb,sc_by_c):
		cr=0 if(eb[0]>=eb[1]and eb[0]>=eb[2])else(1 if eb[1]>=eb[2]else 2);u3,u5=u35[cr]
		c3=Cflt[u3][0]*eb[0]+Cflt[u3][1]*eb[1]+Cflt[u3][2]*eb[2];c5=Cflt[u5][0]*eb[0]+Cflt[u5][1]*eb[1]+Cflt[u5][2]*eb[2]
		for s in sc_by_c[cr]:
			if s[3]-1e-12<=c3<=s[4]+1e-12 and s[5]-1e-12<=c5<=s[6]+1e-12:return s[1]
		return None
	fn_b1a=fn_b1b=fn_sc=chk=0;_g=_rmc.gauss
	while chk<2000:
		gs=[_g(0,1)for _ in range(12)];rad=(_rnd()**(1./12.))/math.sqrt(sum(g*g for g in gs))
		av=[int(round(sum(Li[k0][j0]*gs[k0]*rad*ra0 for k0 in range(j0,6))))for j0 in range(6)]
		bv=[int(round(sum(Li[k0][j0]*gs[6+k0]*rad*rb0 for k0 in range(j0,6))))for j0 in range(6)]
		if not any(av)or not any(bv):continue
		qai=wa*qf(xG,av);qbi=wb*qf(xG,bv)
		if qai+qbi>nn or 20*qai>17*nn or 20*qbi>17*nn:continue
		if any(wa*qf(yG[k0],av)+wb*qf(yG[k0],bv)<0 for k0 in range(6)):continue
		chk+=1;qa=qai/nn;qb=qbi/nn;ea=embe(av);eb=embe(bv);ck=[Cflt[k0][0]*ea[0]+Cflt[k0][1]*ea[1]+Cflt[k0][2]*ea[2]for k0 in range(6)]
		for md,sc_by_c,K_rad in(('8',s8c,M.K_RAD_B1A),('2',s2c,M.K_RAD_B1B)):
			Mk=fsec(eb,sc_by_c)
			if Mk is None:
				if md=='8':fn_b1a+=1;fn_sc+=1
				else:fn_b1b+=1
				continue
			qlo=0.;qhi=min(QA,1.-qa);ok=True
			for k0 in range(6):
				ca=qa*ck[k0];mk=Mk[k0]
				if ca<0.:
					if mk<=0.:ok=False;break
					lb=-ca/mk
					if lb>qlo:qlo=lb
				elif mk<0.:
					ub=ca/(-mk)
					if ub<qhi:qhi=ub
			if not ok or qlo>qhi:
				if md=='8':fn_b1a+=1;fn_sc+=1
				else:fn_b1b+=1
				continue
			if qb<=SH:
				hi0=min(SH,_ceil(min(SH,qhi)*K_rad/SH0)*(SH0/K_rad));lo0=0. if qlo<=0. else _floor(qlo*K_rad/SH0)*(SH0/K_rad)
				if not(qlo<=SH and qb<=hi0+1e-12):
					if md=='8':fn_b1a+=1
					else:fn_b1b+=1
				if md=='8'and not(qlo<=SH and lo0-1e-12<=qb<=hi0+1e-12):fn_sc+=1
			else:
				hi1=min(QA,SH+_ceil((min(QA,qhi)-SH)*K_rad/SH1)*(SH1/K_rad));lo1=SH if qlo<=SH else SH+_floor((qlo-SH)*K_rad/SH1)*(SH1/K_rad)
				if not(qhi>SH and qb<=hi1+1e-12):
					if md=='8':fn_b1a+=1
					else:fn_b1b+=1
				if md=='8'and not(qhi>SH and lo1-1e-12<=qb<=hi1+1e-12):fn_sc+=1
	r_p1=(o1-1)/Nc;r_b1=(o2-1)/Nc;r_bc=(o4-1)/128.
	mc_ok=(mc_ub[0]<=M.S_B1A_SEC and mc_ub[1]<=M.RUNS_B1A_SEC and mc_ub[2]<=M.S_SC_SEC and mc_ub[3]<=M.S_B1B_SEC and mc_ub[4]<=M.RUNS_B1B_SEC)
	ok_all=(errs==0 and b2_e2e_ok and r_p1<=5.3751 and r_p1+r_b1<=M.C_LIST_B1 and r_p1+M.B2_PREFIX_MULT*r_b2_max<=M.C_LIST_B2 and r_bc*2.<=1.035 and r_brs<=M.C_B1_ROW_RUN and nsec8==SB.N_SEC==M.N_SEC_B1A and nsec2==M.N_SEC_B1B and tot8==ar(T0) and tot2==ar(T0) and SB.SEC_PAD==1+nsec8*128 and mc_ok and chk==2000 and fn_b1a==0 and fn_b1b==0 and fn_sc==0)
	return E(ok=ok_all,errs=errs,list_p1_ir=C(r_p1,4),list_b1_total_ir=C(r_p1+r_b1,4),list_b2_rates=b2_rates,list_b2_total_ir=C(r_p1+M.B2_PREFIX_MULT*r_b2_max,4),list_b2_e2e_consumer_ok=b2_e2e_ok,bcast_ir_per_16b=C(r_bc*2.,5),b1_row_sec_ir=C(r_brs,4),b1_row_sec_e2e_ok=brs_ok,inv64_odd_ops=len(i_iv),inv64_odd_x3_hex=hex(iv_x3),inv64_odd_errs=iv_err,ebody_ops=len(i7),delta2_12x12_sectors=nsec8,delta2_2x2_sectors=nsec2,delta2_areas_exact=[a(tot8),a(tot2)],mc_samples=Hst*NS,mc_strata=Hst,mc_z=3.78,mc_s_b1a=E(mean=C(mc_m[0],5),se=C(mc_se[0],5),ub=C(mc_ub[0],5),cap=M.S_B1A_SEC),mc_runs_b1a=E(mean=C(mc_m[1],3),se=C(mc_se[1],3),ub=C(mc_ub[1],3),cap=M.RUNS_B1A_SEC),mc_s_sc=E(mean=C(mc_m[2],5),se=C(mc_se[2],5),ub=C(mc_ub[2],5),cap=M.S_SC_SEC),mc_s_b1b=E(mean=C(mc_m[3],5),se=C(mc_se[3],5),ub=C(mc_ub[3],5),cap=M.S_B1B_SEC),mc_runs_b1b=E(mean=C(mc_m[4],3),se=C(mc_se[4],3),ub=C(mc_ub[4],3),cap=M.RUNS_B1B_SEC),jointvor_lattice_pairs=chk,fn_b1a=fn_b1a,fn_b1b=fn_b1b,fn_sc=fn_sc)

def main():
	W=time.time();BI=sys.stdin.read().strip()if not sys.stdin.isatty()else'';O=json.loads(BI)if BI else{};H=O.get(s,'default');Q=json.loads((i/Ap).read_text());J=Q['track']
	if H=='filtsim':AQ=N(O.get('log2U',13));Ai=N(O.get('seed',20261120));BJ=V.verify_live_filtsim_z6(log2U=min(y(AQ,10),17),seed=Ai,W_target=100,check_kernel=AQ<=13,texc_abs=O.get('texc'));T(json.dumps(E(track=J,part=H,checks_ok=BJ[D],live_filtsim_z6=BJ,elapsed_s=C(time.time()-W,3))));return
	if H=='ablation':
		AR=M.load_data()[G]
		def Bo(sec=1,lst=1,em7=1,pt=1,lla=1):
			B=M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON
			if not sec:M.S_B1A_SEC=1.;M.RUNS_B1A_SEC=1.;M.S_B1B_SEC=1.;M.RUNS_B1B_SEC=1.;M.S_SC_SEC=1.;M.B1_PREF_COV=1.008
			if not lst:M.C_LIST_B1=24.7;M.C_LIST_B2=40.75
			if not em7:M.C_LAT_EMIT=6.75;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
			M.PT_ON=AK(pt);M.LLA_ON=AK(lla);M._DESC_CACHE.clear();M.Am.clear()
			try:A=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.)
			finally:M.S_B1A_SEC,M.RUNS_B1A_SEC,M.S_B1B_SEC,M.RUNS_B1B_SEC,M.S_SC_SEC,M.B1_PREF_COV,M.C_LIST_B1,M.C_LIST_B2,DESC.BA,DESC.D2,M.C_LAT_EMIT,M.C_LAT_LEAF,M.PT_ON,M.LLA_ON=B;M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][AL],6),lat_b2=C(A[U][Ar],6),cof=C(A[U]['cof'],6))
		Bp=E(shipped_all_on=(1,1,1,1,1),SECTORS_off=(0,1,1,1,1),LISTS_LS64_off=(1,0,1,1,1),EMIT7_off=(1,1,0,1,1),PT_off=(1,1,1,0,1),L_LA_off=(1,1,1,1,0))
		X={aa:Bo(*ab)for(aa,ab)in Bp.items()};t=lambda k:X[k][n];p=E(shipped_equals_declared=r(t('shipped_all_on')-z(Q[n]))<=1.5e-09,each_switch_lowers_the_claim_from_all_on=b(t('shipped_all_on')<t(A)for A in X if A!='shipped_all_on'))
		T(json.dumps(E(track=J,part=H,checks_ok=b(p.values()),ablation_checks=p,ablation=X,elapsed_s=C(time.time()-W,3))));return
	if H==At:
		Bq=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Aj={ab:getattr(DESC,ab)for ab in DESC.DESCBK_TYPED}
		def Br(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][AL],6),constants_off=list(off))
		A9=O.get('which','a');AT=[A0,Au,'PAIR_off','FIXB_off','OMEGA_off']if A9=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];X={ac:Br(DESC.DESCBK_TYPED if ac==Au else()if ac==A0 else Bq[ac[:-4]])for ac in AT};p=E(shipped_equals_declared=r(X[A0][n]-z(Q[n]))<=1.5e-09,each_item_off_raises_the_claim=b(X[A0][n]<X[A][n]for A in AT if A!=A0 and any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in X[A]['constants_off'])),constants_restored_after_the_states=b(getattr(DESC,A)==Aj[A]for A in Aj));T(json.dumps(E(track=J,part=H,which=A9,checks_ok=b(p.values()),checks=p,states=X,typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=Aj,note='DESCBK layer (DESC.DESCBK_*): PAIR_SETUP, FIX_LLL, OMEGA_BITS (three of its seven constants) are the values the package proves, the others keep their typed values; descbk_constants_ok checks each against the count or worst case the package computes. States: all_on, all_off (all typed), X_off. Variants (input which): a = all_on, all_off, PAIR_off, FIXB_off, OMEGA_off; b = all_on, IDEAL_off, SCANZERO_off, HIT_off',elapsed_s=C(time.time()-W,3))));return
	if H==A7:
		e=V.verify_swar_sb_u7_and_stageB();I=Bn.verify_v32_all(M,a(i/AM),seed=20261123);K=Aa.verify_v25_upgrades(seed=20261122);Bs=N.from_bytes(os.urandom(2),'big')%256;BO=A5.replay([Bs]);f=E(swar_sb_u7_pure_int_and_stageB_ok=e[D]and e['det_occ_bound_ok']and e['p14_zero_gcd_gm_ok']and e[Av]and e['flat_array_zero_dict_build']and e['flat_sbu7_exact_ok']and e['zero_sort_exact_ok']and e['exact_slot_cutoff_M_t']and not e['qa_stored_in_record'],v32_upgrades_ok=I[D]and I['adic3_exact'][D]and I['ntt3_split_proto_errs']==0 and I['ctail_lazy_errs']==0 and I['bfi_b2_errs']==0 and I['delta_b1_errs']==0 and I['u16_range_ok']and I['sf_uses_survivor_upper_ok']and I['scan8_u16_errs']==0 and I['b1_delta_ops_ok']and I['boot_df_tree_ok']and I['srt_g_leaf_ok']and I['mul_kar_sb_ok']and I['v37_ntt_ok']and I['v39_emit8_ok']and I['v40_descent_ok']and I['step1_tab_8192_inv_errs']==0 and I['rho_tail_ok']and I['ret2d_per_prime_errs']==0 and I['ret2d_mc_ok']and I['exact_w2d_ok']and I['ls64_kernels_ok'],v25_upgrades_ok=K[D]and K['b1_e2e'][D]and K['lat_apply_e2e'][D]and K['a0_chord_kta_errs']==0 and K['a0_chord_ai_order_errs']==0 and K['cone3_s35_alg_ok']and K['cone3_bijection_errs']==0 and K['fd_rem0_u40_errs']==0 and K['tbnz14_single_slot_errs']==0 and K['sh17_x4_var_ks_errs']==0 and K['b0_floor_div_nest_errs']==0 and K['row_capacity_guard_errs']==0 and K['dummy_sink_disjoint_ok']and K['init_scan8_readonly_errs']==0 and K['v28_wheel_ok'],boot_dp_random_lattice_replay_ok=BO[D]);Y=b(f.values());T(json.dumps(E(track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,swar_sb_u7_stageB=e,v32_upgrades=I,v25_upgrades=K,boot_dp_replay=BO,elapsed_s=C(time.time()-W,3))))
		if not Y:raise A6(1)
		return
	if H=='pt':
		u=Ao.pt_full(a(i),hb=N(O.get(Aw,0))or 5);T(json.dumps(E(track=J,part=H,checks_ok=u[D],all_ok=u[D],pt=u,elapsed_s=C(time.time()-W,3))))
		if not u[D]:raise A6(1)
		return
	if H=='dag_survivors':DESC.DAG_SURV_X=2.;AU=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.);T(json.dumps(E(track=J,part=H,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(AU[c],6),exp_run=C(AU[S],6),two_dag=C(AU[G]['two_dag'],4),two_logs=C(AU[G]['two_log'],4)),elapsed_s=C(time.time()-W,3))));return
	if H in(AN,Ax):AB=N(O.get('u',-3));AB=AB if a(AB)in AJ.load()else-3;BP=256 if H==AN else AJ.load()[a(AB)]['n'];AC=min(y(N(O.get('j0',0)),0),BP-1);AV=min(y(N(O.get('n',4)),1),8 if H==AN else 40,BP-AC);u=A5.replay(list(Ab(AC,AC+AV)),full=R)if H==AN else AJ.replay(AB,list(Ab(AC,AC+AV)));T(json.dumps(E(track=J,part=H,checks_ok=u[D],replay=u,elapsed_s=C(time.time()-W,3))));return
	if H=='boot_evidence':
		BQ=A5.rough_med_audit(Ab(4),1<<20);BR=A5.joint_ea_mini_audit(-3,80);AD=AK(BQ[D]and BR[D]);T(json.dumps(E(track=J,part=H,checks_ok=AD,prod_rough_16_20=BQ,mini_joint_ea_m3=BR,elapsed_s=C(time.time()-W,3))))
		if not AD:raise A6(1)
		return
	if H=='hx':AQ=N(O.get('log2U',12));Ai=N(O.get('seed',1));Bt=N(O.get('m',10));AV=N(O.get('n',8));AE=An.run_hx_1d_kernel_z6(log2U=min(y(AQ,11),13),seed=Ai,m=Bt,n=AV);T(json.dumps(E(track=J,part=H,checks_ok=AE[D],hx_z6=AE,elapsed_s=C(time.time()-W,3))));return
	g=H==Ay;AF=M.verify_tower_algebra_and_crt()if not g else j;k=M.verify_exhaustive_fd(R2=5e1)if not g else j;BS=Aa.verify_nonprim_hnf_witnesses()if not g else j;BT=V.verify_live_c6_pool_hnf_subsample(n_tot=1000,seed=20261121)if not g else j;AW=V.verify_live_genuine_c6_relation_filter(seed=20261120)if not g else j;v=V.verify_live_bareiss_12d_lll(seed=20261120)if not g else j;AG=DESC.verify_live_mont5_and_suyama12_ecm(seed=20261120)if not g else j;A3=DESC.verify_live_z6_la_kernels(seed=20261120)if not g else j;A4=V.verify_12d_descent_lattices()if g else j
	if g:
		AH=V.verify_c6_pgf_and_hea_campaign();AI=DESC.verify_deg8_dispersion_and_prod_yield(seed=20261120);w=AZ.verify_c6_adaptive_h5_live();BU=V.verify_live_trim_pair();f=E(descent_12d_lattices_24sq_24boot_ok=A4[D]and A4['prenorm_gate_uniform_ok']and A4['all_24_sq_reduced_live_by_bareiss_910']and A4['all_24_boot_bareiss_910_certified']and A4['boot_candidates_gated']==3456,deg8_dispersion_and_prod_yield_ok=AI[D]and AI['tower_u5_p27631_r27481_deg8_frec_verified']and AI['all_100_above_fb_1024']and AI['live_6_deg8_ideals_and_2hop_d2_exact'],c6_adaptive_h5_live_ok=w[D]and w['strict_k1_zero_retry_protocol']and w['live_k1_zero_retry_ok']and w['live_witnesses_replayed']==3 and w['after_fail_total']==1856 and w['pooled_oe_fail']<.85,c6_pgf_usable_depth2_and_hea_campaign_ok=AH[D]and AH['exact_ideal_primitivity_checked']and AH['live_4_depth2_2hop_chains_exact']and AH['unified_bareiss_910_used'],live_trim_pair_ok=BU[D]);Y=b(f.values());T(json.dumps(E(track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,descent_12d_lattices=A4,deg8_dispersion_and_prod_yield=AI,c6_adaptive_h5_live=w,c6_pgf_campaign=AH,live_trim_pair=BU,elapsed_s=C(time.time()-W,3))))
		if not Y:raise A6(1)
		return
	Bu=V.verify_trim_pairs();q=AZ.verify_h3_scaling_and_nu_h();Ak=AZ.verify_split_crt_norms_and_mp_rt(seed=20261120);h=V.verify_live_filtsim_ladder(seed=20261120);AE=An.run_hx_1d_kernel_z6(log2U=11,seed=1,m=10,n=8);Z.HT_SEED_BASE=N(O.get(Aw,0))or 1+N.from_bytes(os.urandom(2),'big')%16;B=Z.verify_v20_lat_b2_and_srt(seed=20261121);Al=Ao.pt_light(a(i));BV=Aa.verify_ht_pool(B);Bv=A5.alpha16();BW=AJ.stats();Bw=E(status=A1,how_to_run={s:Ax,'u':5,'j0':0,'n':40},note='regenerates stored miniature lattices j0..j0+n-1 of tower u (-3 or 5) from scratch and compares them with the stored records');A=M.compute_ledger(track=J,use_db=R,c_tail_z6=364.);EwDef=Bn.verify_exact_w2d_default(M);LsDef=Bn.verify_ls64_kernels(a(i/AM),full=False);S3aRes=verify_s3a_c6_and_sectors(a(i/AM));BX=DESC.verify_cells_theta(M.load_data()[G]);BY=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);x=M.load_data()['pool_quad'];Bx=x['bins'];By=x['nonprim_bins'];Bz=sum(A[2]for A in Bx)==x[Az]and sum(A[1]for A in By)==x[A_]and x['n_in']==2000000 and x[Az]+x[A_]==2000000 and BS[D];BZ={};Ba=R
	for(Bb,Bc)in Q[m].items():Bd=A[m][Bb];AD=Bd<=z(Bc)+1e-12;BZ[Bb]=E(computed=C(Bd,6),declared=Bc,ok=AD);Ba&=AD
	B_=h[D]and A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28']['n']>=4 and h[A8][B0]>A[P][Ad][B0]and h[A8]['N_l_U']>A[P][Ad]['N_l_U']and h[A8][B1]>A[P][Ad][B1]and h[A8]['tab_r']<M.TAB_R_CAP;Am,C0=Z.fp_prices_from_kernels(a(i/AM));Be=E(counted_k0_to_k10=Am,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=Am==Z.FP_CL[:11]and Z.FP_CL[11]>=y(Am[2:]));Bf=Z.wheel_prices_from_kernels(a(i/AM));Bg=E(counted=Bf,charged=Z.WHEEL_OPS,match=Bf==Z.WHEEL_OPS);Bh=DESC.verify_descbk_constants(M,a(i/AM),v);f=E(fp_node_prices_counted_from_kernels_ok=Be['match']and Al['prices'][D],wheel_prices_counted_from_kernels_ok=Bg['match'],algebra_sigma_w_and_crt_ok=AF[D]and AF['ntt3_shoup_butterfly_ok']and AF['ntt3_garner_crt_ok']and AF['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=k[D]and k[Av]and k['sigma_inv_exact']and k['max_order_dedekind_ok']and k['exact_frac_enum_ok']and k['certified_interval_ok']and k['global_hexagon_proof_ok']and k['unit_index1_proved'],lattice_b2_score_nodes_and_srt_ok=B[D]and B['smat_cyclic_a345_ok']and B['zero_float_fp_enum']and B['strict_u64_i64_umulh_checked']and B['zero_exception_64bit_q38_proved']and B['cert_min_gsym_exact']==753729 and B['isqrt_u40_lut7_errs']==0 and B['isqrt_u40_lut7_max_over_pct']<=.12 and B['staddh_16b_semantic_errs']==0 and B['b2_x4_prefix_staddh_errs']==0 and B['lattice_b2_mismatches']==0 and B['complete_root_to_leaf_leaves']>=10000 and B['complete_root_to_leaf_mismatches']==0 and B['complete_root_to_leaf_apply_errs']==0 and B['complete_root_to_leaf_div_errs']==0 and B['complete_root_to_leaf_max_sa_cones']<=4 and B['wheel_tree_state_errs']==0 and B['wheel_tree_leaves_checked']>=10000 and B['swar21_cur_errs']==0 and B['complete_scaled_max_rel_err_pct']<=5. and B['complete_scaled_fp_ir_max_rel_err_pct']<=5. and B['prod_exec_leaves']>=2000 and B['prod_exec_mismatches']==0 and B['prod_exec_apply_errs']==0 and B['prod_exec_div_errs']==0 and B['swar_tie_canon_errs']==0 and B['barrett_kta_18op_errs']==0 and B['barrett_kta_18op_tested']>=3000 and B['desc_ai_prefix_chain_errs']==0 and B['score_node_replay_errs']==0 and B['fabric_1hop_addr_errs']==0 and B['b_tab_packing_errs']==0 and B['discrete_chord_bound_test_errs']==0 and B['fabric_1hop_list_node_errs']==0 and B['fabric_1hop_per_node_bytearray_zero_dict']and B['fabric_1hop_zero_frag_exact_ok']and B['greedy_node_bound_errs']==0 and B['greedy_bound_nodes']==16 and B['logp_bands_1_16b']==224 and B['lat_8b_direct_ptr_page_cap']==2046 and B['emit_full_pages_flushed']>=20 and B['zero_hash_table_apply']and B['inc_c0_exact_errs']==0 and B['prod_256orb_exact_rejection_ht']and B['prod_256orb_uniform_random_root_choice']and B['prod_256orb_count']==256 and B['prod_max_inv_b2_bits']<64 and B['prod_max_r2_q12_bits']<40 and B['prod_max_d2_bits']<64 and B['prod_max_ck_bits']<63 and B['swar_bounds_ok']and B['srt_batch_mismatches']==0 and B['e2e_factored_smooth_sqfree']>=10 and B['e2e_factored_1lp']>=100 and B['gate_0lp_fn']==0 and B['gate_0lp_fp']==0,live_pool_hnf_subsample_ok=BT[D],live_genuine_c6_rel_filter_ok=AW[D]and AW[Ae]==0 and AW[B2]==0,live_bareiss_12d_lll_limb_ok=v[D]and v['inductive_sr_inv_ok']and v['input_uniform_wc_proved']and v['pair_setup_p59_proved']and v['lat_b2_p61_proved'],live_mont5_cios_and_suyama12_ecm_ok=AG[D]and AG['ecm_1rung_t2_ok']and AG['ecm_1rung_w_le_b1']and AG['ecm_1rung_min_iv_ratio']>=o,live_z6_la_5limb_barrett_ok=A3[D]and A3['unit4_v4_expand_ok']and A3['unit4_8vec_ok']and A3['unit4_8vec_u64_idx_43b_ok']and A3['unit4_8vec_realistic_ir']<=M.C_UNIT_5,h3_scaling_and_nu_h_ok=q[D]and q['fixed_instance_deterministic_h3']and q['zero_loss_filtsim_ok']and q['all4_monotone_20_27']and q['hist_v4_exact_ok']and q['fg_dens_ok']and q['u_ram_all_lt_2p30'],trim_pairs_ok=Bu[D],split_crt_norms_and_mp_rt_ok=Ak[D]and Ak['chained_1pass_b2_errs']==0,pool_all_active_200k_ok=Bz,live_filtsim_z6_and_wmid_ok=h[D]and h['u12'][Ae]==0 and h['u12'][B2]==0 and h[A8][Ae]==0,filtsim_8scale_ladder_ok=B_,unplanted_5sm_bw_dlp_and_schur_ok=AE[D],live_62row_pure_k1_boole_wald_dag_ok=A[G][D]and A[G]['nodes']==62 and A[G]['mode']=='pure_k1_boole_wald_iid_dp_boot'and A[G]['p0_floor']==.001 and A[G][Aq]<=.5 and A[G]['e_runs_per_log']<=2. and A[G]['mu_min']>=5e2 and A[G]['p0_max']<=.005 and A[G]['p_node_abort']==.0 and A[G]['p_repeat_loss']==.0 and A[G]['p_descent_fail']==.0 and A[G]['desc_cap_log2']==112.,rows_ok=Ba,exp_run_ok=A[S]<=z(Q[S]),success_ok=A[B3]>=z(Q[B4]),gate_K_ok=A[AO]==Q['gate_K']and A['gate_passes']and A['gate_prev_fails'],claim_ok=A[c]<=z(Q[n])and N(A[Af])<=N(Q[Af]),ram_ok=A[F][B5]<=98.65 and A[F][B5]<1e2 and A[F]['peak_global_ram_cap_log2']<=98.65 and A[F][d][D]and A[F]['n_sc_nodes_exp']==35 and A[F]['cs_blocks_max']<1<<26 and A[B6]['storage_cap_abort']==.0 and A[F][B7]<=60.25 and A[F][B8]<64. and A[F][B9]<=63.35 and A[F]['score_arena_log2']<64. and A[F][BA]<=61.20 and A[F][BB]<=56.30 and A[P][BC]<=63.42 and A[P]['fits_1own']and A[G][BD]<=60.47 and r(A[G][BD]-C(l.log2(M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[G][Ag]<=63.47 and r(A[G][Ag]-C(l.log2(8.*M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[F][d][Ah]['stageb_g_fits_ok']and A[F][d][Ah]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==13 and A[F][d]['f_node_L']==50 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(0,M.OP['p_min'],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.OP['lf'],M.KH_F_CAP)/64.)and A[F][d][BF]<=62.8 and A[F][d][Ah]['machine_lt_2_100']and y(A[F][B7],A[F][B8],A[F][B9],A[F][d][BF],A[F][BA],A[F][BB],A[P][BC],A[G][Ag])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool']['frac_reg'])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<47.,manifest_subbounds_ok=A[F]['log2_V']<=94.8905 and 568.8<=A[F]['Ra']<=568.9 and A[F]['Rb_GA']<=755.6 and A[U]['rep_lo']<=1.210 and A[U]['occ_sb']<=.025 and A[U]['hi_ap']<=.370 and A[U][Ar]<=3.830 and A[U][As]<=.0225 and A[U]['scan_zero']<=.235 and A[U]['cof']<=.490 and A[U]['total']<=6.155,peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<.72);L=A[G];AX=E(A[m]);AX[AL]=L['boot_two_log_if_charge4'];L['claim_if_boot_charge_4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AX.values()))),6);AX[AL]=L['boot_two_log_if_survivors_x4'];L['claim_if_boot_survivors_x4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AX.values()))),6);f.update(pt_light_ok=Al[D],ht_pool_replay_and_pooled_bound_ok=BV[D],cells_exact_ok=BX[D],boot_gate_knapsack_ok=BY[D],boot_kept_rule_ledger_ok=L['boot_dp_lattices']==256 and L['boot_charge']==2. and L['boot_dp_surv_monotone']and L['boot_dp_pair_loss']<.001 and L['boot_dp_first_moment_factor']-3.*L['boot_dp_first_moment_factor_se']>=o and L['boot_dp_first_moment_exact_nl']-3.*L['boot_dp_first_moment_exact_nl_se']>=o and L['boot_dp_surv_exact_nl']+3.*L['boot_dp_surv_exact_nl_se']<=2. and L['boot_dp_surv_exact_nl']+3.*L['boot_dp_surv_exact_nl_se']<=L[BG]/2. and L[BG]>=o,boot_mini_ratios_above_charge_ok=b(A['exhaustive']and A['tower_ok']and b(A['first_moment_ci95'][0]>=.5 and A['lattice_ci95'][0]>=.5 for A in A['by_L'].values())for A in BW.values()));f.update(descbk_constants_ok=Bh[D],exact_w2d_default_ok=EwDef[D],ls64_default_ok=LsDef[D],s3a_c6_kernels_and_sectors_ok=S3aRes[D]);Y=b(f.values());AY=E(pt_light=Al,ht_pool=BV,exact_w2d_default=EwDef,ls64_default=LsDef,s3a_c6_kernels_and_sectors=S3aRes,descent_cells_theta=BX,boot_gate_knapsack=BY,boot_dp_replay=E(status=A1,how_to_run={s:A7},note=AP),boot_dp_small_primes=Bv,boot_mini_replay=Bw,boot_mini_stats=BW,track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,algebra=AF,exhaustive_fd=k,swar_sb_u7_stageB=E(status=A1,how_to_run={s:A7},note=AP),v20_lat_b2_and_srt=B,fp_kernel_prices=Be,wheel_kernel_prices=Bg,v25_upgrades=E(status=A1,how_to_run={s:A7},note=AP),v32_upgrades=E(status=A1,how_to_run={s:A7},note=AP),live_pool_hnf_subsample=BT,live_genuine_c6_rel_filter=AW,live_bareiss_12d_lll=v,live_mont5_cios_and_suyama12_ecm=AG,live_z6_la_kernels=A3,nonprim_hnf_witnesses=BS,diagnostics_part=E(status=A1,checks=['descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],how_to_run={s:Ay},note='H5 scoped diagnostics (ADAPTIVE.md section 2) are not run in the default run (time limit); run them with part diagnostics'),h3_scaling_and_nu_h=q,split_crt_norms_and_mp_rt=Ak,live_filtsim_z6=h,hx_unplanted_5sm_bw=AE,ledger=E(rows=BZ,exp_run=C(A[S],9),exp_run_decl=Q[S],success=C(A[B3],8),success_decl=Q[B4],gate_K=A[AO],claim=C(A[c],9),claim_decl=Q[n],score_numerator=Q[Af],fail_terms=A[B6]),geometry=A[F],per_cell=A[U],la=A[P],descent=A[G]);AY[At]=Bh
	if H in(BH,'full'):Bi=M.compute_ledger(track=J,use_db=False);Bj=M.compute_ledger(track=J,use_db=R,strict_per_owner=R,swar_probe=1e1);Bk=M.compute_ledger(track=J,use_db=R,strict_per_owner=False);Bl=M.compute_ledger(track=J,use_db=R,cap_scale=.8);Bm=M.compute_ledger(track=J,use_db=R,srt_g_cap=.3);AY[BH]=E(plain_dickman_rho=E(exp_run=C(Bi[S],6),claim=C(Bi[c],6)),conservative_lat_b2_plus10=E(exp_run=C(Bj[S],6),claim=C(Bj[c],6)),conservative_srt_030_cap=E(exp_run=C(Bm[S],6),claim=C(Bm[c],6)),flat_shared_arena_ref=E(exp_run=C(Bk[S],6),claim=C(Bk[c],6)),de_bruijn_tighter_cap=E(exp_run=C(Bl[S],6),claim=C(Bl[c],6)))
	AY['elapsed_s']=C(time.time()-W,3);T(json.dumps(AY))
	if not Y:raise A6(1)
if __name__=='__main__':main()
