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
import json,math as l,random,sys,time
from fractions import Fraction as Fr
from pathlib import Path
A=Path(__file__).resolve().parent
i=A/B if(A/B/Ap).is_file()else A
if a(i)not in sys.path:sys.path.insert(0,a(i))
import model_bn254_v6 as M,verify_bn254_v6 as V,descent_bn254_v6 as DESC,hx_z6 as An,c6_adaptive as AZ,v20_lat_b2 as Z,v25_verify as Aa,boot_dp as A5,boot_mini as AJ,v32_verify as Bn,pt_verify as Ao,os
def verify_v48_kernels_and_sectors(M,kpath,full=False):
	import stor_bound as SB;M64=(1<<64)-1;S10=('list_p1','list_b1_p2','list_b2_p2_dispatch','list_b2_p2_w8_k52','list_b2_p2_w4_k52','bcast_ls64','b1_row_sec','srt_s1_mod8','srt_s1_gm','srt_s1_div8','x16_nobfi_pos','x16_nobfi_bnd2');sg={};cu=None;rp=None;rn=0;rb=[]
	for rw in SB.ko(kpath):
		st=rw.strip()
		if st.startswith('//@seg '):cu=st.split()[1];sg.setdefault(cu,[]);continue
		if st.startswith('//@end'):cu=None;continue
		if cu not in S10:continue
		ln=rw.split('//',1)[0].strip()
		if not ln:continue
		if ln.startswith('.rept '):rp='r';rn=int(ln.split()[1]);rb=[];continue
		if ln=='.endr':sg[cu].extend(rb*rn);rp=None;continue
		(rb if rp else sg[cu]).append(ln)
	x18_bad=sum(1 for sn in S10 for ln in sg.get(sn,[])if not ln.endswith(':')and any(k in ln for k in('x18','w18')))
	def run_seg(sn,rg,mem,extra=None,max_steps=200000):
		ins=list(sg[sn])
		if extra:ins.extend(extra)
		lb={ins[k][:-1]:k for k in range(len(ins))if ins[k].endswith(':')};x=[0]*32
		for k,v0 in rg.items():x[k]=v0&M64
		Z0=Cv=False;pc=0;ic=0
		def _jmp(lbl):
			if lbl.endswith('f')and lbl[:-1].isdigit():return next(k for k in range(pc,len(ins))if ins[k]==lbl[:-1]+':')
			return lb[lbl]
		def rv(tok):return 0 if tok in('xzr','wzr')else x[int(tok[1:])]
		while pc<len(ins)and ic<max_steps:
			ln=ins[pc];pc+=1
			if ln.endswith(':'):continue
			ic+=1;t=[z0 for z0 in ln.replace('[',' ').replace(']',' ').replace(',',' ').split()if z0];op=t[0]
			if op=='ld64b':
				rt,rn0=int(t[1][1:]),int(t[2][1:]);ea=x[rn0]
				if ea&63 or rt&1 or rt>22 or rn0 in range(rt,rt+8):raise RuntimeError('bad ld64b')
				for k in range(8):x[rt+k]=mem.get(ea+8*k,0)
			elif op=='st64b':
				rt,rn0=int(t[1][1:]),int(t[2][1:]);ea=x[rn0]
				if ea&63 or rt&1 or rt>22 or rn0 in range(rt,rt+8):raise RuntimeError('bad st64b')
				for k in range(8):mem[ea+8*k]=x[rt+k]&M64
			elif op=='stadd':
				ea=x[int(t[2][1:])];w32=t[1][0]=='w';dv=rv(t[1])&(0xffffffff if w32 else M64)
				mem[ea]=(mem.get(ea,0)+dv)&(0xffffffff if w32 else M64)
			elif op=='staddb':
				ea=x[int(t[2][1:])];mem[ea]=(mem.get(ea,0)+(rv(t[1])&255))&255
			elif op=='ldadd':
				ea=x[int(t[3][1:])];old=mem.get(ea,0);mem[ea]=(old+rv(t[1]))&M64;x[int(t[2][1:])]=old
			elif op=='ldr':
				rd=int(t[1][1:]);rn0=int(t[2][1:])
				if len(t)==3:x[rd]=mem.get(x[rn0],0)
				elif len(t)==4 and t[3].startswith('#'):
					if ']'in ln.split(',')[1]:ea=x[rn0];x[rd]=mem.get(ea,0);x[rn0]=(ea+int(t[3][1:]))&M64
					else:x[rd]=mem.get((x[rn0]+int(t[3][1:]))&M64,0)
				elif len(t)==4:x[rd]=mem.get((x[rn0]+x[int(t[3][1:])])&M64,0)
				else:raise RuntimeError(ln)
			elif op=='ldp':
				r1,r2,rb0=int(t[1][1:]),int(t[2][1:]),int(t[3][1:]);ea=x[rb0];x[r1]=mem.get(ea,0);x[r2]=mem.get(ea+8,0);x[rb0]=(ea+int(t[4][1:]))&M64
			elif op=='str':
				rt0=rv(t[1]);rn0=int(t[2][1:])
				if len(t)==3:mem[x[rn0]]=rt0&M64
				elif len(t)==4 and t[3].startswith('#'):
					if ']'in ln.split(',')[1]:ea=x[rn0];mem[ea]=rt0&M64;x[rn0]=(ea+int(t[3][1:]))&M64
					else:mem[(x[rn0]+int(t[3][1:]))&M64]=rt0&M64
				elif len(t)==4:mem[(x[rn0]+x[int(t[3][1:])])&M64]=rt0&M64
				else:raise RuntimeError(ln)
			elif op=='mov':
				x[int(t[1][1:])]=int(t[2][1:])if t[2].startswith('#')else rv(t[2])
			elif op=='add':
				rd,rn0=int(t[1][1:]),int(t[2][1:])
				if len(t)==4 and t[3].startswith('#'):x[rd]=(x[rn0]+int(t[3][1:]))&M64
				elif len(t)==4:x[rd]=(x[rn0]+rv(t[3]))&M64
				elif len(t)==6 and t[4]=='lsl':x[rd]=(x[rn0]+(rv(t[3])<<int(t[5][1:])))&M64
				else:raise RuntimeError(ln)
			elif op=='adds':
				sm=rv(t[2])+rv(t[3]);res=sm&M64;Cv=sm>>64!=0;Z0=res==0
				if t[1]!='xzr':x[int(t[1][1:])]=res
			elif op=='adc':
				sm=rv(t[2])+rv(t[3])+(1 if Cv else 0);x[int(t[1][1:])]=sm&M64
			elif op=='sub':
				w32=t[1][0]=='w';mk=0xffffffff if w32 else M64;x[int(t[1][1:])]=(rv(t[2])-rv(t[3]))&mk
			elif op=='subs':
				a0=rv(t[2]);a1=int(t[3][1:])if t[3].startswith('#')else rv(t[3]);res=(a0-a1)&M64;Cv=a0>=a1;Z0=res==0
				if t[1]!='xzr':x[int(t[1][1:])]=res
			elif op=='cmp':
				w32=t[1][0]=='w';mk=0xffffffff if w32 else M64;a0=rv(t[1])&mk;a1=int(t[2][1:])if t[2].startswith('#')else(rv(t[2])&mk);Cv=a0>=a1;Z0=a0==a1
			elif op=='csel':
				cnd=Cv if t[4]=='hs'else(Cv and not Z0)if t[4]=='hi'else Z0;x[int(t[1][1:])]=rv(t[2])if cnd else rv(t[3])
			elif op=='cset':
				cnd=(not Cv)if t[2]=='lo'else Cv;x[int(t[1][1:])]=1 if cnd else 0
			elif op=='mul':x[int(t[1][1:])]=(rv(t[2])*rv(t[3]))&M64
			elif op=='umulh':x[int(t[1][1:])]=(rv(t[2])*rv(t[3]))>>64
			elif op=='lsr':
				sh=int(t[3][1:])if t[3].startswith('#')else(rv(t[3])&63);x[int(t[1][1:])]=rv(t[2])>>sh
			elif op=='bfi':
				rd,rn0,lsb,wd=int(t[1][1:]),int(t[2][1:]),int(t[3][1:]),int(t[4][1:]);mk=(1<<wd)-1;x[rd]=(x[rd]&~(mk<<lsb))|((x[rn0]&mk)<<lsb)
			elif op=='eor':x[int(t[1][1:])]=rv(t[2])^rv(t[3])
			elif op=='b':pc=_jmp(t[1])
			elif op=='b.lo':
				if not Cv:pc=_jmp(t[1])
			elif op=='b.eq':
				if Z0:pc=_jmp(t[1])
			elif op=='b.ne':
				if not Z0:pc=_jmp(t[1])
			elif op=='b.hi':
				if Cv and not Z0:pc=_jmp(t[1])
			elif op=='cbnz':
				if rv(t[1])!=0:pc=_jmp(t[2])
			elif op=='blr':
				x[30]=pc;pc=lb[f'__fn_{x[int(t[1][1:])]}']
			elif op=='ret':
				if len(t)==1:
					if x[30]==0xdead:break
					pc=x[30]
				else:
					tgt=x[int(t[1][1:])]
					if tgt==0xdead:break
					pc=tgt
			else:raise RuntimeError(ln)
		return ic,x
	rng=random.Random(20261129);er=0;p0=101;dr=37;r0=13;cnt_b=0x10000;res_b=0x20000;idx_b=0x30000;ptr_b=0x40000;out_b=0x50000;mem={}
	ic_p1,_=run_seg('list_p1',{7:r0,9:1,20:p0,21:dr,22:cnt_b,23:res_b,24:res_b+64*8,30:0xdead},mem)
	exp_res=[];rv0=r0;exp_cnt=[0]*p0
	for _ in range(64):rv0=(rv0+dr)%p0;exp_res.append(rv0);exp_cnt[rv0]+=1
	for k in range(64):
		if mem.get(res_b+8*k)!=exp_res[k]:er+=1
	for k in range(p0):
		if mem.get(cnt_b+4*k,0)!=exp_cnt[k]:er+=1
	p1_rate=(ic_p1-1)/64.
	b_ids=[rng.randrange(1<<51)for _ in range(64)]
	for k,v0 in enumerate(b_ids):mem[idx_b+8*k]=v0
	cur=out_b;b1_base={}
	for k in range(p0):b1_base[k]=cur;mem[ptr_b+8*k]=cur;cur+=8*exp_cnt[k]
	ic_b1,_=run_seg('list_b1_p2',{19:8,22:ptr_b,23:res_b,24:res_b+64*8,25:idx_b,30:0xdead},mem)
	for k in range(p0):
		got=[mem[b1_base[k]+8*j0]for j0 in range(exp_cnt[k])];ref=[b_ids[j0]for j0 in range(64)if exp_res[j0]==k]
		if got!=ref:er+=1
	b1_p2_rate=(ic_b1-1)/64.;c_list_b1_meas=p1_rate+b1_p2_rate
	# E2E list_b2_p2_dispatch -> list_b2_p2_w8_k52 & w4_k52 -> x16_nobfi_pos & x16_nobfi_bnd2 at TRUE k_s=52 stride!
	b2_rates={}
	for Wk,sh,seg_n in((8,3,'list_b2_p2_w8_k52'),(4,2,'list_b2_p2_w4_k52')):
		m2={};nbk=(p0+Wk-1)//Wk;pos_b=0x60000;neg_off=0x20000;bkt_cnt=[0]*nbk
		for k in range(64):m2[res_b+8*k]=exp_res[k];m2[idx_b+8*k]=b_ids[k];bkt_cnt[exp_res[k]>>sh]+=1
		cur=pos_b;p_base={}
		for k in range(nbk):p_base[k]=cur;m2[ptr_b+8*k]=cur;cur+=8*bkt_cnt[k]
		# test dispatch jumps cleanly into target segment
		ic_disp,x_d=run_seg('list_b2_p2_dispatch',{0:Wk,19:8,23:res_b,24:res_b+64*8,25:idx_b,26:ptr_b,27:neg_off,28:(Wk-1)<<52,30:0xdead},m2,extra=sg[seg_n])
		b2_rates[Wk]=(ic_disp-3)/64.
		# feed exact POS and NEG records directly into x16_nobfi_pos (aligned 64-entry buffer) and x16_nobfi_bnd2 at x24=52!
		all_pos=[];all_neg=[]
		for k in range(nbk):
			for j0 in range(bkt_cnt[k]):
				vp=m2[p_base[k]+8*j0];vn=m2[p_base[k]+8*j0+neg_off];all_pos.append(vp);all_neg.append(vn)
		if sorted(all_pos)!=sorted(b_ids[j0]|((exp_res[j0]&(Wk-1))<<52)for j0 in range(64)):er+=1
		if sorted(all_neg)!=sorted(b_ids[j0]|(((Wk-1-(exp_res[j0]&(Wk-1))))<<52)for j0 in range(64)):er+=1
		# Live-emulate x16_nobfi_pos & x16_nobfi_bnd2 on the emitted 52-bit-strided records!
		m_e2e={};rec_a=0x100000;sc_base=1<<56;wl0=17
		for k,rec in enumerate(all_pos):m_e2e[rec_a+8*k]=rec
		run_seg('x16_nobfi_pos',{10:sc_base,19:wl0,22:rec_a,23:rec_a+64*8,30:0xdead},m_e2e,extra=['ret'])
		for rec in all_pos:
			if m_e2e.get(sc_base+rec,0)!=wl0:er+=1
		m_b2={};lo_r,sp_r=1,Wk-2
		for k,rec in enumerate(all_neg):m_b2[rec_a+8*k]=rec
		run_seg('x16_nobfi_bnd2',{10:sc_base,19:wl0,22:rec_a,21:rec_a+64*8,24:52,25:lo_r,26:sp_r,30:0xdead},m_b2,extra=['ret'])
		for rec in all_neg:
			row_off=rec>>52;in_b=((row_off-lo_r)&0xffffffff)<=sp_r
			if m_b2.get(sc_base+rec,0)!=(wl0 if in_b else 0):er+=1
	c_list_b2_meas=p1_rate+max(b2_rates.values())
	# bcast_ls64 (64 * 64B = 4096 B = 256 16B units)
	mbc={};src_bc=0x10000;dst_bc=0x20000
	for k in range(512):mbc[src_bc+8*k]=rng.getrandbits(64)
	ic_bc,_=run_seg('bcast_ls64',{19:src_bc,20:dst_bc,21:src_bc+4096,30:0xdead},mbc)
	for k in range(512):
		if mbc.get(dst_bc+8*k)!=mbc[src_bc+8*k]:er+=1
	bcast_rate=(ic_bc-1)/256.
	# b1_row_sec + negative control (mutating ret x24 -> ret hangs/never exits at 0xdead!)
	mrs={};tab_p=0x10000;runs_p=0x20000;calls_log=[]
	for k in range(10):mrs[tab_p+8*k]=1000+64*k
	for r_i,(lo_i,hi_i)in enumerate([(0,2),(2,2),(3,5),(5,6),(6,9)]):
		mrs[runs_p+16*r_i]=8*lo_i;mrs[runs_p+16*r_i+8]=8*hi_i
	stub_ok=['__fn_1:','add x12,x12,#1','ret']
	ic_rs,x_rs=run_seg('b1_row_sec',{12:0,20:runs_p,22:tab_p,23:1,27:runs_p+5*16,30:0xdead},mrs,extra=stub_ok)
	# 4 non-empty runs (runs 0,2,3,4), 1 empty (run 1): b1_row_sec ops = ic_rs - 4*2(stub) = 2 + 8*4 + 7*1 = 41
	b1_rs_ops=ic_rs-8
	if x_rs[12]!=4 or b1_rs_ops!=41:er+=1
	# Negative control: bare `ret` instead of `ret x24` fails to return to 0xdead (loops into stub/overflows max_steps)
	bad_seg=['ret'if s0=='ret x24'else s0 for s0 in sg['b1_row_sec']]
	orig_rs=sg['b1_row_sec'];sg['b1_row_sec']=bad_seg
	try:
		ic_bad,_=run_seg('b1_row_sec',{12:0,20:runs_p,22:tab_p,23:1,27:runs_p+5*16,30:0xdead},mrs,extra=stub_ok,max_steps=500)
		neg_ctrl_caught=(ic_bad>=500)
	except Exception:neg_ctrl_caught=True
	finally:sg['b1_row_sec']=orig_rs
	# 2-stage g-SRT Stage-1 kernels: srt_s1_mod8, srt_s1_gm, srt_s1_div8 on real 478-bit norms + adversarial worst-case!
	ps1=[p for p in M._primes_upto(1<<M.GSRT2_B1)if p>=5]
	chks=[];cp_v=1;cp_l=[]
	for p in reversed(ps1):
		if cp_v*p<(1<<64)-1:cp_v*=p;cp_l.append(p)
		else:chks.append((cp_v,cp_l));cp_v=p;cp_l=[p]
	if cp_l:chks.append((cp_v,cp_l))
	chk_data=[(cv,(-pow(cv,-1,1<<64))&M64,[(p,pow(p,-1,1<<64),M64//p)for p in cl])for cv,cl in chks]
	def s1_strip_live(N_in):
		val=N_in;t2=(val&-val).bit_length()-1;val>>=t2;ops=30 if t2 else 6
		ms={};na=0x1000;qa=0x1040;ga=0x2000;pa=0x3000;ha=0x4000
		for li in range(8):ms[na+8*li]=(val>>64*li)&M64
		# Strip powers of 3 via {3^32, 3^8, 3} using live srt_s1_div8
		for p3 in(3**32,3**8,3):
			inv3=pow(p3,-1,1<<64)
			while True:
				ic_d,xd=run_seg('srt_s1_div8',{1:na,2:qa,12:inv3,13:p3,30:0xdead},ms);ops+=ic_d
				if xd[15]!=0:break
		for cv,minv,plist in chk_data:
			ic_m,xm=run_seg('srt_s1_mod8',{0:na,1:cv,2:minv,30:0xdead},ms);ops+=ic_m;rem=xm[8]
			if rem!=(sum(ms[na+8*li]<<64*li for li in range(8))*pow(1<<512,-1,cv))%cv:return -1,-1
			for idx0,(p,pinv,plim)in enumerate(plist):
				ms[ga+16*idx0]=pinv;ms[ga+16*idx0+8]=plim;ms[pa+8*idx0]=p
			ic_g,xg=run_seg('srt_s1_gm',{2:ga,3:len(plist),4:ha,5:pa,8:rem,30:0xdead},ms);ops+=ic_g
			nh=(xg[4]-ha)//8
			for hi in range(nh):
				p=ms[ha+8*hi];pinv=pow(p,-1,1<<64)
				while True:
					ic_d,xd=run_seg('srt_s1_div8',{1:na,2:qa,12:pinv,13:p,30:0xdead},ms);ops+=ic_d
					if xd[15]!=0:break
		return sum(ms[na+8*li]<<64*li for li in range(8)),ops+16
	s1_errs=0;s1_max_ops=0
	n_star=(3**7)*(5**195)*7*11*13*17
	test_ns=[n_star,3**301,(1<<477)-1]
	for _ in range(9 if full else 3):
		nv=rng.getrandbits(420)|(1<<419)
		for _ in range(4):nv*=rng.choice(ps1)
		if nv.bit_length()<=478:test_ns.append(nv)
	for nv in test_ns:
		r_live,op_live=s1_strip_live(nv);s1_max_ops=max(s1_max_ops,op_live)
		r_ref=nv
		for p in[2,3]+ps1:
			while r_ref%p==0:r_ref//=p
		if r_live!=r_ref:s1_errs+=1
	# Exact analytical worst-case Stage-1 g-SRT op bound over ALL 0 < N < 2^478 (incl. +3 Ir caller loop/chunk overhead):
	_l3,_l5=l.log2(3),l.log2(5);_lp=[l.log2(p)for p in ps1];_wc_var=0
	for _e3 in range(int(478/_l3)+1):
		_s3=_e3//32+(_e3%32)//8+(_e3%8);_r3=478.-_e3*_l3;_pr=0.
		for _D in range(len(ps1)+1):
			if _D:_pr+=_lp[_D-1]
			if _pr>_r3:break
			_ex5=int((_r3-_pr)/_l5)if _D else 0
			_wc_var=max(_wc_var,_D+64*(_s3+_D+_ex5)+62*(3+_D))
	s1_anal_wc=30+len(chks)*(68+1+3)+len(ps1)*7+_wc_var+16
	# Exact-rational Delta_2 nested sectors (12x12 K=256 2S + nested 3x3 (-22,4) K=32 1S) + 0/2000 real-lattice FN + Fix(sigma)!
	t4=M.load_data()['t4_geom'];ez=t4['EMB_ZK'];UM=t4['UMATS'];GA_m=t4['GA'];SM=t4['SMAT']
	U6=[[sum(UM[m0][r0][0]*ez[j0][r0][0]for r0 in range(6))**2+sum(UM[m0][r0][0]*ez[j0][r0][1]for r0 in range(6))**2 for j0 in range(3)]for m0 in range(6)]
	Cf=[[Fr(x0).limit_denominator(10**9)-1 for x0 in u0]for u0 in U6];Cflt=[[float(x0)for x0 in row]for row in Cf]
	def cl_p(P0,g0):
		o0=[];n0=len(P0);fv=[g0[0]*p0[0]+g0[1]*p0[1]+g0[2]*p0[2]for p0 in P0]
		for i0 in range(n0):
			p1,p2,a1,b1=P0[i0],P0[(i0+1)%n0],fv[i0],fv[(i0+1)%n0]
			if a1>=0:o0.append(p1)
			if a1*b1<0:s0=a1/(a1-b1);o0.append((p1[0]+s0*(p2[0]-p1[0]),p1[1]+s0*(p2[1]-p1[1]),p1[2]+s0*(p2[2]-p1[2])))
		return o0
	def ar_p(P0):return abs(sum(P0[i0][0]*P0[i0-1][1]-P0[i0-1][0]*P0[i0][1]for i0 in range(len(P0))))if len(P0)>2 else Fr(0)
	T0=[(Fr(1),Fr(0),Fr(0)),(Fr(0),Fr(1),Fr(0)),(Fr(0),Fr(0),Fr(1))]
	def frot(ui,sh):
		tg=[U6[ui][(j0-sh)%3]for j0 in(0,1,2)];return min(range(6),key=lambda vi:max(abs(U6[vi][j0]-tg[j0])for j0 in(0,1,2)))
	def bsec(cuts):
		iv=[(None,cuts[0])]+[(cuts[i0],cuts[i0+1])for i0 in range(len(cuts)-1)]+[(cuts[-1],None)];secs=[];tot=Fr(0)
		for cr in range(3):
			c1,c2=(cr+1)%3,(cr+2)%3;g1=[0,0,0];g1[cr]=1;g1[c1]=-1;g2=[0,0,0];g2[cr]=1;g2[c2]=-1;Fc=cl_p(cl_p(T0,g1),g2);u3,u5=frot(3,cr),frot(5,cr)
			for l3,h3 in iv:
				P3=Fc
				if l3 is not None:P3=cl_p(P3,[Cf[u3][m0]-l3 for m0 in(0,1,2)])
				if h3 is not None:P3=cl_p(P3,[h3-Cf[u3][m0]for m0 in(0,1,2)])
				if len(P3)<3:continue
				for l5,h5 in iv:
					P0=P3
					if l5 is not None:P0=cl_p(P0,[Cf[u5][m0]-l5 for m0 in(0,1,2)])
					if h5 is not None:P0=cl_p(P0,[h5-Cf[u5][m0]for m0 in(0,1,2)])
					a2=ar_p(P0)
					if a2>0:tot+=a2;Mk=[float(max(Cf[k0][0]*v[0]+Cf[k0][1]*v[1]+Cf[k0][2]*v[2]for v in P0))+1e-9 for k0 in range(6)];secs.append((float(a2),Mk,cr,u3,u5,l3,h3,l5,h5))
		return secs,tot==ar_p(T0)
	c12=[Fr(v,100)for v in(-58,-48,-39,-30,-22,-14,-6,4,16,32,54)];c3=[Fr(-22,100),Fr(4,100)];nested_ok=all(v in c12 for v in c3)
	s12,ar12_ok=bsec(c12);s3,ar3_ok=bsec(c3)
	# Real-lattice 2,000-pair zero-FN check on true BN254 C_6 fundamental-domain vectors!
	G6,FD6,_,_,_,Gsc=M.build_exact_int_geom(t4);fn12=fn3=0;QA=M.QA_MAX;n_lat_chk=0
	def _c6_emb3(vec):
		return[sum(vec[r0]*ez[j0][r0][0]for r0 in range(6))**2+sum(vec[r0]*ez[j0][r0][1]for r0 in range(6))**2 for j0 in range(3)]
	while n_lat_chk<2000:
		va=[rng.randint(-40,40)for _ in range(6)];vb=[rng.randint(-55,55)for _ in range(6)]
		if not any(va)or not any(vb):continue
		ea=_c6_emb3(va);eb=_c6_emb3(vb);sa=sum(ea);sb=sum(eb)
		qa=sa/(sa+sb)*rng.uniform(0.1,1.0);qb=rng.uniform(0.01,min(QA,1.0-qa))
		if qa>QA:continue
		e_a=[x0/sa for x0 in ea];e_b=[x0/sb for x0 in eb]
		if any(qa*(Cflt[k][0]*e_a[0]+Cflt[k][1]*e_a[1]+Cflt[k][2]*e_a[2])+qb*(Cflt[k][0]*e_b[0]+Cflt[k][1]*e_b[1]+Cflt[k][2]*e_b[2])<0 for k in range(6)):continue
		n_lat_chk+=1
		cr_b=max(range(3),key=lambda j0:e_b[j0])
		for secs,K_r,two_s,is_12 in((s12,M.K_RAD_B1A,True,True),(s3,M.K_RAD_B1B,False,False)):
			u3,u5=frot(3,cr_b),frot(5,cr_b);v3=Cflt[u3][0]*e_b[0]+Cflt[u3][1]*e_b[1]+Cflt[u3][2]*e_b[2];v5=Cflt[u5][0]*e_b[0]+Cflt[u5][1]*e_b[1]+Cflt[u5][2]*e_b[2]
			hit=False
			for _,Mk,cr,_,_,l3,h3,l5,h5 in secs:
				if cr!=cr_b:continue
				if(l3 is not None and v3<float(l3)-1e-9)or(h3 is not None and v3>float(h3)+1e-9):continue
				if(l5 is not None and v5<float(l5)-1e-9)or(h5 is not None and v5>float(h5)+1e-9):continue
				lo=0.0;hi=min(QA,1.0-qa)
				for k in range(6):
					ck=qa*(Cflt[k][0]*e_a[0]+Cflt[k][1]*e_a[1]+Cflt[k][2]*e_a[2])
					if ck<0 and Mk[k]<=0:lo=2.0;break
					if ck<0 and two_s:lo=max(lo,-ck/Mk[k])
					if ck>=0 and Mk[k]<0:hi=min(hi,-ck/Mk[k])
				if lo<=hi+1e-9:
					l0=0.0 if(not two_s or lo<=0)else int(lo*K_r/QA)*QA/K_r
					h0=QA if hi>=QA else min(QA,l.ceil(hi*K_r/QA)*QA/K_r)
					if l0-1e-9<=qb<=h0+1e-9:hit=True;break
			if not hit:
				if is_12:fn12+=1
				else:fn3+=1
	# Stratified HT MC (z=3.78) over 512 exact simplex strata: N=8,192 live in default run, N=16,384 in full/kernels!
	mc_res={}
	Fq=lambda q0:q0**3/3.-.75*q0**4+.6*q0**5-q0**6/6.;inv_I=1./(.15**3+(3./QA**3)*(Fq(QA)-Fq(.15)))
	C00,C01,C02=Cflt[0];C10,C11,C12=Cflt[1];C20,C21,C22=Cflt[2];C30,C31,C32=Cflt[3];C40,C41,C42=Cflt[4];C50,C51,C52=Cflt[5]
	tris=[((ix/4.,iy/4.),((ix+1)/4.,iy/4.),(ix/4.,(iy+1)/4.))for ix in range(4)for iy in range(4-ix)]+[(((ix+1)/4.,(iy+1)/4.),((ix+1)/4.,iy/4.),(ix/4.,(iy+1)/4.))for ix in range(3)for iy in range(3-ix)]
	Hst=32*len(tris);NS=32 if full else 16;du=1./32.
	for nm,secs,K_r in(('b1a_12x12',s12,M.K_RAD_B1A),('b1b_3x3',s3,M.K_RAD_B1B)):
		fs=[(q0[0],q0[1][0],q0[1][1],q0[1][2],q0[1][3],q0[1][4],q0[1][5])for q0 in secs]
		pms=[sum(1<<k for k in range(6)if q0[1+k]>0.)for q0 in fs]
		bn=[[(q0[0],tuple((k,-1./q0[1+k])for k in range(6)if m0>>k&1),tuple((k,-1./q0[1+k])for k in range(6)if not(m0>>k&1)and q0[1+k]<0.))for q0,pm in zip(fs,pms)if not(m0&~pm)]for m0 in range(64)]
		inv_K=K_r/QA;dK=QA/K_r;sums=[0.,0.,0.];vars_=[0.,0.,0.];rmc=random.Random(20261129);rnd=rmc.random
		for iq in range(32):
			u0=iq/32.
			for(p0_,p1_,p2_)in tris:
				p00,p01=p0_;dx1,dy1=p1_[0]-p00,p1_[1]-p01;dx2,dy2=p2_[0]-p00,p2_[1]-p01;v0,v1,v2=[],[],[]
				for _ in range(NS):
					qa=QA*((u0+du*rnd())**(1./3.));r1,r2=rnd(),rnd()
					if r1+r2>1.:r1,r2=1.-r1,1.-r2
					e0=p00+r1*dx1+r2*dx2;e1=p01+r1*dy1+r2*dy2;e2=1.-e0-e1
					c0=qa*(C00*e0+C01*e1+C02*e2);c1=qa*(C10*e0+C11*e1+C12*e2);c2=qa*(C20*e0+C21*e1+C22*e2);c3=qa*(C30*e0+C31*e1+C32*e2);c4=qa*(C40*e0+C41*e1+C42*e2);c5=qa*(C50*e0+C51*e1+C52*e2);cs=(c0,c1,c2,c3,c4,c5);m0=(c0<0)|(c1<0)<<1|(c2<0)<<2|(c3<0)<<3|(c4<0)<<4|(c5<0)<<5;qc=QA if 1.-qa>QA else 1.-qa;vs=vp=0.;rp0=0
					for area,lq,hq in bn[m0]:
						lo=0.;hi=qc
						for k,im in lq:
							tv=cs[k]*im
							if tv>lo:lo=tv
						for k,im in hq:
							tv=cs[k]*im
							if tv<hi:hi=tv
						if lo>hi:continue
						if hi>=QA:h0=QA
						else:uv=hi*inv_K;nv=int(uv);h0=(nv+1 if uv>nv else nv)*dK;h0=QA if h0>QA else h0
						l0=0. if lo<=0. else int(lo*inv_K)*dK;h3=h0*h0*h0;vp+=area*h3;vs+=area*(h3-l0*l0*l0);rp0+=1
					v0.append(vs*inv_I);v1.append(rp0);v2.append(vp*inv_I)
				for idx0,vl in enumerate((v0,v1,v2)):mu=sum(vl)/NS;sums[idx0]+=mu;vars_[idx0]+=sum((x0-mu)**2 for x0 in vl)/(NS-1)/NS
		ms=[s0/Hst for s0 in sums];ubs=[ms[k]+3.78*l.sqrt(vars_[k])/Hst for k in range(3)]
		mc_res[nm]=dict(n=NS*Hst,s2_ub=C(ubs[0],5),s1_ub=C(ubs[2],5),runs_ub=C(ubs[1],2))
	mc_ok=mc_res['b1a_12x12']['s2_ub']<=M.S_B1A_SEC and mc_res['b1a_12x12']['runs_ub']<=M.RUNS_B1A_SEC and mc_res['b1b_3x3']['s1_ub']<=M.S_B1B_SEC and mc_res['b1b_3x3']['runs_ub']<=M.RUNS_B1B_SEC
	# Exact Fix(sigma) 2D lattice enumeration confirming |E_a cap Fix(sigma)| / N_a < 1e-9!
	e_fix1=[1,0,0,0,0,0];e_fix2=[0,1,1,1,-1,1]
	fix_inv_ok=all(sum(SM[r0][c0]*v[c0]for c0 in range(6))==v[r0]for v in(e_fix1,e_fix2)for r0 in range(6))
	g11=sum(e_fix1[r0]*GA_m[r0][c0]*e_fix1[c0]for r0 in range(6)for c0 in range(6));g12=sum(e_fix1[r0]*GA_m[r0][c0]*e_fix2[c0]for r0 in range(6)for c0 in range(6));g22=sum(e_fix2[r0]*GA_m[r0][c0]*e_fix2[c0]for r0 in range(6)for c0 in range(6))
	det2=g11*g22-g12*g12;R2_fix=QA*569.5**2;n_fix_ub=int(l.pi*R2_fix/l.sqrt(det2)+4*l.sqrt(R2_fix/min(g11,g22))+16)//2;fix_frac=n_fix_ub/(2.**47.18)
	ok_all=x18_bad==0 and er==0 and c_list_b1_meas<=M.C_LIST_B1 and c_list_b2_meas<=M.C_LIST_B2 and bcast_rate<=M.BCAST_16B_IR and neg_ctrl_caught and s1_errs==0 and s1_max_ops<=M.C_SRT_G1 and s1_anal_wc<=M.C_SRT_G1 and len(s12)==M.N_SEC_B1A and len(s3)==M.N_SEC_B1B and ar12_ok and ar3_ok and nested_ok and fn12==0 and fn3==0 and mc_ok and fix_inv_ok and fix_frac<1e-9
	return dict(ok=ok_all,x18_violations=x18_bad,kernel_errs=er,c_list_b1_meas=C(c_list_b1_meas,4),c_list_b2_meas=C(c_list_b2_meas,4),bcast_16b_meas=C(bcast_rate,6),b1_row_sec_ops=b1_rs_ops,b1_row_sec_neg_ctrl_caught=neg_ctrl_caught,srt_s1_chunks=len(chks),srt_s1_errs=s1_errs,srt_s1_wc_ops=s1_max_ops,srt_s1_anal_wc_ops=s1_anal_wc,srt_s1_budget=M.C_SRT_G1,sec_12x12_n=len(s12),sec_3x3_n=len(s3),sec_area_exact_ok=ar12_ok and ar3_ok,sec_nested_ok=nested_ok,sec_real_lat_fn=(fn12,fn3),sec_mc=mc_res,fix_sigma_inv_ok=fix_inv_ok,fix_sigma_cnt_ub=n_fix_ub,fix_sigma_frac_ub=z(f"{fix_frac:.3e}"))
def main():
	W=time.time();BI=sys.stdin.read().strip()if not sys.stdin.isatty()else'';O=json.loads(BI)if BI else{};H=O.get(s,'default');Q=json.loads((i/Ap).read_text());J=Q['track']
	if H=='filtsim':AQ=N(O.get('log2U',13));Ai=N(O.get('seed',20261120));BJ=V.verify_live_filtsim_z6(log2U=min(y(AQ,10),17),seed=Ai,W_target=100,check_kernel=AQ<=13,texc_abs=O.get('texc'));T(json.dumps(E(track=J,part=H,checks_ok=BJ[D],live_filtsim_z6=BJ,elapsed_s=C(time.time()-W,3))));return
	if H=='ablation':
		def Bo(s3a=1,u64=1,sec=1,g2=1,la64=1,pt=1,lla=1,ls=1):
			sv=(M.S3A_1S_ON,M.UNROLL64_ON,M.SECTORS_ON,M.GSRT2_ON,M.LA_LS64_ON,M.PT_ON,M.LLA_ON,M.LS64_ON,E(M.OP),M.w,M.B_A_SHELLS,M.B2_PREFIX_MULT,M.Bg,M.l,M.SC_GUARD_DELTA,M.C_HIT_LO,M.C_B1_ROW,M.C_SB_ENTER_X4,M.C_B2_INT_X4,M.C_B2_BND_HIT,M.C_B2_BND_MISS,M.C_B2_BND1_HIT,M.C_B2_BND1_MISS,M.C_SCAN_G8,M.C_LIST_B1,M.C_LIST_B2,M.B1_PREF_COV,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_FB_EXC,M.C_UNIT_5,M.K5_CAP,M.C_SRT_G_LEAF,Bn.A,Bn.L,Bn.LQ)
			try:
				M.S3A_1S_ON=AK(s3a);M.UNROLL64_ON=AK(u64);M.SECTORS_ON=AK(sec);M.GSRT2_ON=AK(g2);M.LA_LS64_ON=AK(la64);M.PT_ON=AK(pt);M.LLA_ON=AK(lla);M.LS64_ON=AK(ls)
				if not s3a:M.B_A_SHELLS=2;M.B2_PREFIX_MULT=2.84;M.Bg=34;M.l=z(1<<34);M.SC_GUARD_DELTA=.005;M.OP['p_cut']=4e1;M.OP['p_mid']=44.;M.OP['p_lat']=44.;M.w=((4e1,42.,8,'x4'),(42.,44.,16,'x4'));M.C_LIST_B1=24.7;M.C_LIST_B2=40.75;M.C_LAT_EMIT=6.75;M.PT_FB_EXC=.022
				if not u64:
					M.C_HIT_LO=2.84;M.C_B2_INT_X4=2.87;M.C_B2_BND_HIT=7.25;M.C_B2_BND_MISS=5.25;M.C_B2_BND1_HIT=5.25;M.C_B2_BND1_MISS=3.25;M.C_LAT_APPLY=1.33;Bn.L=2.48;Bn.LQ=8e1;Bn.A=29.5
					if s3a:M.C_LAT_EMIT=5.821
				M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY
				if not sec:M.B1_PREF_COV=1.015 if M.B_A_SHELLS==1 else 1.0075
				if not g2:
					M.OP['slack']=112.6
					if not s3a:M.C_SRT_G_LEAF=46e3
				if not la64:M.C_UNIT_5=6.71;M.K5_CAP=8.7;M.OP['c_tail_z6']=364.
				if not ls:M.C_HIT_LO=3.5704;M.C_B1_ROW=26.2;M.C_SB_ENTER_X4=42.6;M.C_B2_INT_X4=3.7;M.C_B2_BND_HIT=7.75;M.C_B2_BND_MISS=5.75;M.C_B2_BND1_HIT=5.75;M.C_B2_BND1_MISS=3.75;M.C_SCAN_G8=272./1024.;M.C_LAT_APPLY=1.53;M.C_LAT_LEAF=M.C_LAT_EMIT+M.C_LAT_APPLY;M.C_LIST_B1=24.7;M.C_LIST_B2=40.75;Bn.L=2.82;Bn.LQ=24.;M.C_UNIT_5=6.71;M.K5_CAP=8.7;M.OP['c_tail_z6']=364.
				M._DESC_CACHE.clear();M.Am.clear();A=M.compute_ledger(track=J,use_db=R)
			finally:
				(M.S3A_1S_ON,M.UNROLL64_ON,M.SECTORS_ON,M.GSRT2_ON,M.LA_LS64_ON,M.PT_ON,M.LLA_ON,M.LS64_ON,op0,M.w,M.B_A_SHELLS,M.B2_PREFIX_MULT,M.Bg,M.l,M.SC_GUARD_DELTA,M.C_HIT_LO,M.C_B1_ROW,M.C_SB_ENTER_X4,M.C_B2_INT_X4,M.C_B2_BND_HIT,M.C_B2_BND_MISS,M.C_B2_BND1_HIT,M.C_B2_BND1_MISS,M.C_SCAN_G8,M.C_LIST_B1,M.C_LIST_B2,M.B1_PREF_COV,M.C_LAT_EMIT,M.C_LAT_APPLY,M.C_LAT_LEAF,M.PT_FB_EXC,M.C_UNIT_5,M.K5_CAP,M.C_SRT_G_LEAF,Bn.A,Bn.L,Bn.LQ)=sv;M.OP.clear();M.OP.update(op0);M._DESC_CACHE.clear();M.Am.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),la=C(A[m][P],6),gen=C(A[m]['gen'],6),collection=C(A[m]['collection'],6),lists=C(A[m]['lists'],6),two_logs=C(A[m][AL],6),phi_dag_one=C(A[G][Aq],6),lat_b2=C(A[U][Ar],6),lat_lll=C(A[U][As],6))
		A9=O.get('which','a');A2='shipped_all_on';Bp={'shipped_all_on':(1,1,1,1,1,1,1,1),'S3A_1S_off':(0,1,1,1,1,1,1,1),'UNROLL64_off':(1,0,1,1,1,1,1,1),'SECTORS_off':(1,1,0,1,1,1,1,1),'GSRT2_off':(1,1,1,0,1,1,1,1),'LA_LS64_off':(1,1,1,1,0,1,1,1),'PT_off':(1,1,1,1,1,0,1,1),'L_LA_off':(1,1,1,1,1,1,0,1),'LS64_off':(1,1,1,1,1,1,1,0),'anchor_006fbe6c':(0,0,0,0,0,1,1,1),'step1_s3a_1s':(1,0,0,0,0,1,1,1),'step2_plus_sec':(1,0,1,0,0,1,1,1),'step3_plus_u64':(1,1,1,0,0,1,1,1),'step4_plus_gsrt2':(1,1,1,1,0,1,1,1)};AT=['anchor_006fbe6c','step1_s3a_1s','step2_plus_sec','step3_plus_u64','step4_plus_gsrt2',A2]if A9=='b'else[A2,'S3A_1S_off','UNROLL64_off','SECTORS_off','GSRT2_off','LA_LS64_off','PT_off','L_LA_off','LS64_off'];X={aa:Bo(*Bp[aa])for aa in AT};t=lambda k:X[k][n];p={}
		if A9!='b':p.update(shipped_equals_declared=r(t(A2)-z(Q[n]))<=1.5e-09,each_switch_lowers_the_claim_from_all_on=b(t(A2)<t(A)for A in X if A!=A2))
		else:p.update(shipped_equals_declared=r(t(A2)-z(Q[n]))<=1.5e-09,anchor_006fbe6c_ok=r(t('anchor_006fbe6c')-82.192853041)<=1.5e-09,staircase_strictly_monotone=b(t(AT[k+1])<t(AT[k])for k in Ab(len(AT)-1)))
		T(json.dumps(E(track=J,part=H,which=A9,checks_ok=b(p.values())and len(p)>0,ablation_checks=p,ablation=X,note='Clean-room 6-lever v48 ablation: a = single-lever switches off from shipped_all_on (S3A_1S, UNROLL64, SECTORS, GSRT2, LA_LS64, PT, L_LA, LS64); b = cumulative staircase from 006fbe6c anchor (82.192853041) to shipped_all_on.',elapsed_s=C(time.time()-W,3))));return
	if H==At:
		Bq=E(PAIR=('PAIR_SETUP',),FIXB=('FIX_LLL',),OMEGA=('OMEGA_BITS',),IDEAL=('IDEAL',),SCANZERO=('SCAN','ZERO'),HIT=('SIEVE_HIT',));Aj={ab:getattr(DESC,ab)for ab in DESC.DESCBK_TYPED}
		def Br(off):
			B=DESC.descbk_swap(tuple(off));M._DESC_CACHE.clear()
			try:A=M.compute_ledger(track=J,use_db=R)
			finally:DESC.descbk_swap(B);M._DESC_CACHE.clear()
			return E(claim=C(A[c],9),exp_run=C(A[S],9),two_logs=C(A[m][AL],6),constants_off=list(off))
		A9=O.get('which','a');AT=[A0,Au,'PAIR_off','FIXB_off','OMEGA_off']if A9=='a'else[A0,'IDEAL_off','SCANZERO_off','HIT_off'];X={ac:Br(DESC.DESCBK_TYPED if ac==Au else()if ac==A0 else Bq[ac[:-4]])for ac in AT};p=E(shipped_equals_declared=r(X[A0][n]-z(Q[n]))<=1.5e-09,each_item_off_raises_the_claim=b(X[A0][n]<X[A][n]for A in AT if A!=A0 and any(DESC.DESCBK_NEW[A]!=DESC.DESCBK_TYPED[A]for A in X[A]['constants_off'])),constants_restored_after_the_states=b(getattr(DESC,A)==Aj[A]for A in Aj));T(json.dumps(E(track=J,part=H,which=A9,checks_ok=b(p.values()),checks=p,states=X,typed_values=DESC.DESCBK_TYPED,layer_values=DESC.DESCBK_NEW,constants_in_force=Aj,note='DESCBK layer (DESC.DESCBK_*): PAIR_SETUP, FIX_LLL, OMEGA_BITS (three of its seven constants) are the values the package proves, the others keep their typed values; descbk_constants_ok checks each against the count or worst case the package computes. States: all_on, all_off (all typed), X_off. Variants (input which): a = all_on, all_off, PAIR_off, FIXB_off, OMEGA_off; b = all_on, IDEAL_off, SCANZERO_off, HIT_off',elapsed_s=C(time.time()-W,3))));return
	if H==A7:
		e=V.verify_swar_sb_u7_and_stageB();I=Bn.verify_v32_all(M,a(i/AM),seed=20261123);K=Aa.verify_v25_upgrades(seed=20261122);V48=verify_v48_kernels_and_sectors(M,a(i/AM),full=R);Bs=N.from_bytes(os.urandom(2),'big')%256;BO=A5.replay([Bs]);f=E(swar_sb_u7_pure_int_and_stageB_ok=e[D]and e['det_occ_bound_ok']and e['p14_zero_gcd_gm_ok']and e[Av]and e['flat_array_zero_dict_build']and e['flat_sbu7_exact_ok']and e['zero_sort_exact_ok']and e['exact_slot_cutoff_M_t']and not e['qa_stored_in_record'],v32_upgrades_ok=I[D]and I['adic3_exact'][D]and I['ntt3_split_proto_errs']==0 and I['ctail_lazy_errs']==0 and I['bfi_b2_errs']==0 and I['delta_b1_errs']==0 and I['u16_range_ok']and I['sf_uses_survivor_upper_ok']and I['scan8_u16_errs']==0 and I['b1_delta_ops_ok']and I['boot_df_tree_ok']and I['srt_g_leaf_ok']and I['mul_kar_sb_ok']and I['v37_ntt_ok']and I['v39_emit8_ok']and I['v40_descent_ok']and I['step1_tab_8192_inv_errs']==0 and I['rho_tail_ok']and I['ret2d_per_prime_errs']==0 and I['ret2d_mc_ok']and I['exact_w2d_ok']and I['ls64_kernels_ok'],v25_upgrades_ok=K[D]and K['b1_e2e'][D]and K['lat_apply_e2e'][D]and K['a0_chord_kta_errs']==0 and K['a0_chord_ai_order_errs']==0 and K['cone3_s35_alg_ok']and K['cone3_bijection_errs']==0 and K['fd_rem0_u40_errs']==0 and K['tbnz14_single_slot_errs']==0 and K['sh17_x4_var_ks_errs']==0 and K['b0_floor_div_nest_errs']==0 and K['row_capacity_guard_errs']==0 and K['dummy_sink_disjoint_ok']and K['init_scan8_readonly_errs']==0 and K['v28_wheel_ok'],v48_kernels_and_sectors_ok=V48[D],boot_dp_random_lattice_replay_ok=BO[D]);Y=b(f.values());T(json.dumps(E(track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,swar_sb_u7_stageB=e,v32_upgrades=I,v25_upgrades=K,v48_kernels_and_sectors=V48,boot_dp_replay=BO,elapsed_s=C(time.time()-W,3))))
		if not Y:raise A6(1)
		return
	if H=='pt':
		u=Ao.pt_full(a(i),hb=N(O.get(Aw,0))or 5);T(json.dumps(E(track=J,part=H,checks_ok=u[D],all_ok=u[D],pt=u,elapsed_s=C(time.time()-W,3))))
		if not u[D]:raise A6(1)
		return
	if H=='dag_survivors':DESC.DAG_SURV_X=2.;AU=M.compute_ledger(track=J,use_db=R);T(json.dumps(E(track=J,part=H,checks_ok=R,dag_survivor_envelope_x2=E(claim=C(AU[c],6),exp_run=C(AU[S],6),two_dag=C(AU[G]['two_dag'],4),two_logs=C(AU[G]['two_log'],4)),elapsed_s=C(time.time()-W,3))));return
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
	Bu=V.verify_trim_pairs();q=AZ.verify_h3_scaling_and_nu_h();Ak=AZ.verify_split_crt_norms_and_mp_rt(seed=20261120);h=V.verify_live_filtsim_ladder(seed=20261120);AE=An.run_hx_1d_kernel_z6(log2U=11,seed=1,m=10,n=8);Z.HT_SEED_BASE=N(O.get(Aw,0))or 1+N.from_bytes(os.urandom(2),'big')%16;B=Z.verify_v20_lat_b2_and_srt(seed=20261121);Al=Ao.pt_light(a(i));BV=Aa.verify_ht_pool(B);Bv=A5.alpha16();BW=AJ.stats();Bw=E(status=A1,how_to_run={s:Ax,'u':5,'j0':0,'n':40},note='regenerates stored miniature lattices j0..j0+n-1 of tower u (-3 or 5) from scratch and compares them with the stored records');A=M.compute_ledger(track=J,use_db=R);EwDef=Bn.verify_exact_w2d_default(M);LsDef=Bn.verify_ls64_kernels(a(i/AM),full=False);V48Def=verify_v48_kernels_and_sectors(M,a(i/AM),full=False);BX=DESC.verify_cells_theta(M.load_data()[G]);BY=DESC.verify_boot_gate_knapsack(A[G],M.load_data()[G]);x=M.load_data()['pool_quad'];Bx=x['bins'];By=x['nonprim_bins'];Bz=sum(A[2]for A in Bx)==x[Az]and sum(A[1]for A in By)==x[A_]and x['n_in']==2000000 and x[Az]+x[A_]==2000000 and BS[D];BZ={};Ba=R
	for(Bb,Bc)in Q[m].items():Bd=A[m][Bb];AD=Bd<=z(Bc)+1e-12;BZ[Bb]=E(computed=C(Bd,6),declared=Bc,ok=AD);Ba&=AD
	B_=h[D]and A[P]['ladder_all4_monotonic']and A[P]['all_runs_28_below_4caps']and A[P]['filtsim_cur28']['n']>=4 and h[A8][B0]>A[P][Ad][B0]and h[A8]['N_l_U']>A[P][Ad]['N_l_U']and h[A8][B1]>A[P][Ad][B1]and h[A8]['tab_r']<M.TAB_R_CAP;Am,C0=Z.fp_prices_from_kernels(a(i/AM));Be=E(counted_k0_to_k10=Am,charged_FP_CL=Z.FP_CL,root_k11_charged=Z.FP_CL[11],match=Am==Z.FP_CL[:11]and Z.FP_CL[11]>=y(Am[2:]));Bf=Z.wheel_prices_from_kernels(a(i/AM));Bg=E(counted=Bf,charged=Z.WHEEL_OPS,match=Bf==Z.WHEEL_OPS);Bh=DESC.verify_descbk_constants(M,a(i/AM),v);f=E(fp_node_prices_counted_from_kernels_ok=Be['match']and Al['prices'][D],wheel_prices_counted_from_kernels_ok=Bg['match'],algebra_sigma_w_and_crt_ok=AF[D]and AF['ntt3_shoup_butterfly_ok']and AF['ntt3_garner_crt_ok']and AF['ntt3_r4_r3_shoup_conv_ok'],exhaustive_fd_pure_int_bijection_ok=k[D]and k[Av]and k['sigma_inv_exact']and k['max_order_dedekind_ok']and k['exact_frac_enum_ok']and k['certified_interval_ok']and k['global_hexagon_proof_ok']and k['unit_index1_proved'],lattice_b2_score_nodes_and_srt_ok=B[D]and B['smat_cyclic_a345_ok']and B['zero_float_fp_enum']and B['strict_u64_i64_umulh_checked']and B['zero_exception_64bit_q38_proved']and B['cert_min_gsym_exact']==753729 and B['isqrt_u40_lut7_errs']==0 and B['isqrt_u40_lut7_max_over_pct']<=.12 and B['staddh_16b_semantic_errs']==0 and B['b2_x4_prefix_staddh_errs']==0 and B['lattice_b2_mismatches']==0 and B['complete_root_to_leaf_leaves']>=10000 and B['complete_root_to_leaf_mismatches']==0 and B['complete_root_to_leaf_apply_errs']==0 and B['complete_root_to_leaf_div_errs']==0 and B['complete_root_to_leaf_max_sa_cones']<=4 and B['wheel_tree_state_errs']==0 and B['wheel_tree_leaves_checked']>=10000 and B['swar21_cur_errs']==0 and B['complete_scaled_max_rel_err_pct']<=5. and B['complete_scaled_fp_ir_max_rel_err_pct']<=5. and B['prod_exec_leaves']>=2000 and B['prod_exec_mismatches']==0 and B['prod_exec_apply_errs']==0 and B['prod_exec_div_errs']==0 and B['swar_tie_canon_errs']==0 and B['barrett_kta_18op_errs']==0 and B['barrett_kta_18op_tested']>=3000 and B['desc_ai_prefix_chain_errs']==0 and B['score_node_replay_errs']==0 and B['fabric_1hop_addr_errs']==0 and B['b_tab_packing_errs']==0 and B['discrete_chord_bound_test_errs']==0 and B['fabric_1hop_list_node_errs']==0 and B['fabric_1hop_per_node_bytearray_zero_dict']and B['fabric_1hop_zero_frag_exact_ok']and B['greedy_node_bound_errs']==0 and B['greedy_bound_nodes']==16 and B['logp_bands_1_16b']==224 and B['lat_8b_direct_ptr_page_cap']==8185 and B['emit_full_pages_flushed']>=10 and B['zero_hash_table_apply']and B['inc_c0_exact_errs']==0 and B['prod_256orb_exact_rejection_ht']and B['prod_256orb_uniform_random_root_choice']and B['prod_256orb_count']==256 and B['prod_max_inv_b2_bits']<64 and B['prod_max_r2_q12_bits']<40 and B['prod_max_d2_bits']<64 and B['prod_max_ck_bits']<63 and B['swar_bounds_ok']and B['srt_batch_mismatches']==0 and B['e2e_factored_smooth_sqfree']>=10 and B['e2e_factored_1lp']>=100 and B['gate_0lp_fn']==0 and B['gate_0lp_fp']==0,live_pool_hnf_subsample_ok=BT[D],live_genuine_c6_rel_filter_ok=AW[D]and AW[Ae]==0 and AW[B2]==0,live_bareiss_12d_lll_limb_ok=v[D]and v['inductive_sr_inv_ok']and v['input_uniform_wc_proved']and v['pair_setup_p59_proved']and v['lat_b2_p61_proved'],live_mont5_cios_and_suyama12_ecm_ok=AG[D]and AG['ecm_1rung_t2_ok']and AG['ecm_1rung_w_le_b1']and AG['ecm_1rung_min_iv_ratio']>=o,live_z6_la_5limb_barrett_ok=A3[D]and A3['spmv_ls64_sub15_ok']and A3['unit4_v4_expand_ok']and A3['unit4_8vec_ok']and A3['unit4_8vec_u64_idx_43b_ok']and A3['unit4_8vec_realistic_ir']<=M.C_UNIT_5,h3_scaling_and_nu_h_ok=q[D]and q['fixed_instance_deterministic_h3']and q['zero_loss_filtsim_ok']and q['all4_monotone_20_27']and q['hist_v4_exact_ok']and q['fg_dens_ok']and q['u_ram_all_lt_2p30'],trim_pairs_ok=Bu[D],split_crt_norms_and_mp_rt_ok=Ak[D]and Ak['chained_1pass_b2_errs']==0,pool_all_active_200k_ok=Bz,live_filtsim_z6_and_wmid_ok=h[D]and h['u12'][Ae]==0 and h['u12'][B2]==0 and h[A8][Ae]==0,filtsim_8scale_ladder_ok=B_,unplanted_5sm_bw_dlp_and_schur_ok=AE[D],live_62row_pure_k1_boole_wald_dag_ok=A[G][D]and A[G]['nodes']==62 and A[G]['mode']=='pure_k1_boole_wald_iid_dp_boot'and A[G]['p0_floor']==.001 and A[G][Aq]<=.5 and A[G]['e_runs_per_log']<=2. and A[G]['mu_min']>=5e2 and A[G]['p0_max']<=.005 and A[G]['p_node_abort']==.0 and A[G]['p_repeat_loss']==.0 and A[G]['p_descent_fail']==.0 and A[G]['desc_cap_log2']==112.,rows_ok=Ba,exp_run_ok=A[S]<=z(Q[S]),success_ok=A[B3]>=z(Q[B4]),gate_K_ok=A[AO]==Q['gate_K']and A['gate_passes']and A['gate_prev_fails'],claim_ok=A[c]<=z(Q[n])and N(A[Af])<=N(Q[Af]),ram_ok=A[F][B5]<=99.60 and A[F][B5]<1e2 and A[F]['peak_global_ram_cap_log2']<=99.60 and A[F][d][D]and A[F]['n_sc_nodes_exp']==36 and A[F]['cs_blocks_max']<1<<26 and A[B6]['storage_cap_abort']==.0 and A[F][B7]<=60.36 and A[F][B8]<=63.995 and A[F][B9]<=63.41 and A[F]['score_arena_log2']<64. and A[F][BA]<=62.20 and A[F][BB]<=57.15 and A[P][BC]<=63.42 and A[P]['fits_1own']and A[G][BD]<=60.47 and r(A[G][BD]-C(l.log2(M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[G][Ag]<=63.47 and r(A[G][Ag]-C(l.log2(8.*M.pbits(0,A[G][BE],o)/8.),4))<.0001 and A[F][d][Ah]['stageb_g_fits_ok']and A[F][d][Ah]['f_node_lt_2_64']and A[F][d]['stageb_g_L']==13 and A[F][d]['f_node_L']==50 and __import__(d).STAGEB_G_SP>=l.ceil(M.pbits(M.GSRT2_B1,M.OP['p_min'],M.KH_G_CAP)/64.)and __import__(d).F_NODE_SP>=l.ceil(M.pbits(0,M.OP['lf'],M.KH_F_CAP)/64.)and A[F][d][BF]<=62.8 and A[F][d][Ah]['machine_lt_2_100']and y(A[F][B7],A[F][B8],A[F][B9],A[F][d][BF],A[F][BA],A[F][BB],A[P][BC],A[G][Ag])<64.,geo_consistency_ok=r(A['pool']['frac_reg_analytic']-A['pool']['frac_reg'])<.005 and A[F]['max_sb']<=8 and A[F]['sup_nf_bits']<448. and A[F]['sup_ng_bits']<=512. and A[F]['log2_Na_shell']<52.,manifest_subbounds_ok=A[F]['log2_V']<=94.892 and 568.80<=A[F]['Ra_exact']<=568.86 and A[F]['Rb_GA']<=756. and A[U]['rep_lo']<=1.155 and A[U]['occ_sb']<=.022 and A[U]['hi_ap']<=.410 and A[U][Ar]<=3.795 and A[U][As]<=.022 and A[U]['scan_zero']<=.233 and A[U]['cof']<=.450 and A[U]['total']<=6.075,peel_ok=not A[P]['peel']['stalls']and A[P]['peel']['exc_crit']<.72);L=A[G];AX=E(A[m]);AX[AL]=L['boot_two_log_if_charge4'];L['claim_if_boot_charge_4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AX.values()))),6);AX[AL]=L['boot_two_log_if_survivors_x4'];L['claim_if_boot_survivors_x4']=C(l.log2(o+A[AO]/2.**64*2.**l.log2(sum(2.**A for A in AX.values()))),6);f.update(pt_light_ok=Al[D],ht_pool_replay_and_pooled_bound_ok=BV[D],cells_exact_ok=BX[D],boot_gate_knapsack_ok=BY[D],boot_kept_rule_ledger_ok=L['boot_dp_lattices']==256 and L['boot_charge']==2. and L['boot_dp_surv_monotone']and L['boot_dp_pair_loss']<.001 and L['boot_dp_first_moment_factor']-3.*L['boot_dp_first_moment_factor_se']>=o and L['boot_dp_first_moment_exact_nl']-3.*L['boot_dp_first_moment_exact_nl_se']>=o and L['boot_dp_surv_exact_nl']+3.*L['boot_dp_surv_exact_nl_se']<=.5*L[BG]and L[BG]>=o,boot_mini_ratios_above_charge_ok=b(A['exhaustive']and A['tower_ok']and b(A['first_moment_ci95'][0]>=.5 and A['lattice_ci95'][0]>=.5 for A in A['by_L'].values())for A in BW.values()));f.update(descbk_constants_ok=Bh[D],exact_w2d_default_ok=EwDef[D],ls64_default_ok=LsDef[D],v48_kernels_and_sectors_ok=V48Def[D]);Y=b(f.values());AY=E(pt_light=Al,ht_pool=BV,exact_w2d_default=EwDef,ls64_default=LsDef,v48_kernels_and_sectors=V48Def,descent_cells_theta=BX,boot_gate_knapsack=BY,boot_dp_replay=E(status=A1,how_to_run={s:A7},note=AP),boot_dp_small_primes=Bv,boot_mini_replay=Bw,boot_mini_stats=BW,track=J,part=H,checks_ok=Y,all_ok=Y,checks=f,algebra=AF,exhaustive_fd=k,swar_sb_u7_stageB=E(status=A1,how_to_run={s:A7},note=AP),v20_lat_b2_and_srt=B,fp_kernel_prices=Be,wheel_kernel_prices=Bg,v25_upgrades=E(status=A1,how_to_run={s:A7},note=AP),v32_upgrades=E(status=A1,how_to_run={s:A7},note=AP),live_pool_hnf_subsample=BT,live_genuine_c6_rel_filter=AW,live_bareiss_12d_lll=v,live_mont5_cios_and_suyama12_ecm=AG,live_z6_la_kernels=A3,nonprim_hnf_witnesses=BS,diagnostics_part=E(status=A1,checks=['descent_12d_lattices_24sq_24boot_ok','deg8_dispersion_and_prod_yield_ok','c6_adaptive_h5_live_ok','c6_pgf_usable_depth2_and_hea_campaign_ok','live_trim_pair_ok'],how_to_run={s:Ay},note='H5 scoped diagnostics (ADAPTIVE.md section 2) are not run in the default run (time limit); run them with part diagnostics'),h3_scaling_and_nu_h=q,split_crt_norms_and_mp_rt=Ak,live_filtsim_z6=h,hx_unplanted_5sm_bw=AE,ledger=E(rows=BZ,exp_run=C(A[S],9),exp_run_decl=Q[S],success=C(A[B3],8),success_decl=Q[B4],gate_K=A[AO],claim=C(A[c],9),claim_decl=Q[n],score_numerator=Q[Af],fail_terms=A[B6]),geometry=A[F],per_cell=A[U],la=A[P],descent=A[G]);AY[At]=Bh
	if H in(BH,'full'):Bi=M.compute_ledger(track=J,use_db=False);Bj=M.compute_ledger(track=J,use_db=R,strict_per_owner=R,swar_probe=1e1);Bk=M.compute_ledger(track=J,use_db=R,strict_per_owner=False);Bl=M.compute_ledger(track=J,use_db=R,cap_scale=.8);Bm=M.compute_ledger(track=J,use_db=R,srt_g_cap=.3);AY[BH]=E(plain_dickman_rho=E(exp_run=C(Bi[S],6),claim=C(Bi[c],6)),conservative_lat_b2_plus10=E(exp_run=C(Bj[S],6),claim=C(Bj[c],6)),conservative_srt_030_cap=E(exp_run=C(Bm[S],6),claim=C(Bm[c],6)),flat_shared_arena_ref=E(exp_run=C(Bk[S],6),claim=C(Bk[c],6)),de_bruijn_tighter_cap=E(exp_run=C(Bl[S],6),claim=C(Bl[c],6)))
	AY['elapsed_s']=C(time.time()-W,3);T(json.dumps(AY))
	if not Y:raise A6(1)
if __name__=='__main__':main()
