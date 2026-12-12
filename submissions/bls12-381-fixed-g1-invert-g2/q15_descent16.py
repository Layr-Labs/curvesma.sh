import functools;import json;import math;from decimal import Decimal,localcontext;from math import exp,factorial,floor,log,log1p,log2;from pathlib import Path;LN2=log(2.0);UNIT=20000.0;KMAX=64;RSTEP=1.0/1024.0;MONT5=300.0
def _rho_coefficients(kmax=KMAX,nt=600):
 with localcontext()as ctx:
  ctx.prec=200;zero,one=Decimal(0),Decimal(1);coefs=[None,[one]+[zero]*(nt-1)]
  for k in range(2,kmax+1):
   previous,c=coefs[k-1],[zero]*nt
   for m in range(nt-1):c[m+1]=(previous[m]+m*c[m])/(k*(m+1))
   c[0]=previous[0]-sum(c[1:]);coefs.append(c)
  out=[None]
  for c in coefs[1:]:
   big=max(abs(x)for x in c)
   while len(c)>1 and abs(c[-1])<big*Decimal("1e-25"):c=c[:-1]
   out.append([float(x)for x in c])
  return out
RHO_COEFS=_rho_coefficients();_RHO_COEFS_REV=tuple(tuple(reversed(c))if c is not None else None for c in RHO_COEFS)
def rho_series(u):
 if u<=1.0:return 1.0
 k=math.ceil(u)
 if k>KMAX:return 0.0
 x,value=k-u,0.0
 for c in _RHO_COEFS_REV[k]:value=value*x+c
 return value if value>0.0 else 0.0
RHO_TAB=[rho_series(i*RSTEP)for i in range(int(KMAX/RSTEP)+2)];_ONE_IDX=int(round(1.0/RSTEP));import struct as _ST_ULP
def _step_ulp(v,target,steps=16):
 if v>=0.0 and math.isfinite(v):
  u=_ST_ULP.unpack("<Q",_ST_ULP.pack("<d",v))[0]
  if target>v:return _ST_ULP.unpack("<d",_ST_ULP.pack("<Q",u+steps))[0]
  if target<v:return _ST_ULP.unpack("<d",_ST_ULP.pack("<Q",u-steps))[0]if u>=steps else 0.0
 for _ in range(steps):v=math.nextafter(v,target)
 return v
RHO_TAB_LO=[_step_ulp(v,0.0,16)if i>_ONE_IDX and v>0.0 else v for i,v in enumerate(RHO_TAB)];RHO_TAB_HI=[_step_ulp(v,math.inf,16)if i>_ONE_IDX else v for i,v in enumerate(RHO_TAB)];import operator as _OP;_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)))
def rho_lo(u):
 if u<=1.0:return 1.0
 i=math.ceil(u/RSTEP);return RHO_TAB_LO[i]if i<len(RHO_TAB_LO)else 0.0
def rho_hi(u):
 if u<=1.0:return 1.0
 i=floor(u/RSTEP)
 if i+1>=len(RHO_TAB_HI):return 1.0/factorial(floor(u))
 return RHO_TAB_HI[i]
def kappa(u,t):ru=rho_series(u);return rho_series(u-t)/ru if ru>0 else 0.0
@functools.lru_cache(maxsize=8)
def _miss_side_tgrid(lx):
 steps=100;h=1.0/steps;lo_i=int(round(40.0*steps));hi_i=int(math.ceil(lx*steps-1e-12));return tuple(min(lx,(i+1)*h)/lx for i in range(lo_i,hi_i))+(40.0/lx,)
@functools.lru_cache(maxsize=256)
def _miss_side_rvec(u4,lx):
 u=u4/4.0;return tuple(rho_series(u-t)for t in _miss_side_tgrid(lx))
@functools.lru_cache(None)
def _miss_side_table(log2_rels,u_main,lx=68.50,main_lb=78.00,orbit=12,p_sieve=61.1,ret_mult=1.0):
 steps=100;h=1.0/steps;lo_i=int(round(40.0*steps));hi_i=int(math.ceil(lx*steps-1e-12));prev_lam=None;ws=[]
 for i in range(lo_i,hi_i):
  b_lo=i*h;b_hi=min(lx,(i+1)*h);rm=ret_mult if b_hi>p_sieve else 1.0;lam=(2.0**(log2_rels-b_hi))*orbit*kappa(u_main,b_hi/main_lb)*rm
  if prev_lam is not None and lam>=prev_lam:raise ValueError(f"miss_side lam(b) not strictly decreasing at b={b_hi}: {lam} >= {prev_lam}")
  prev_lam=lam;lp=0.032*lam;p_thin=exp(-lp)if lp<700.0 else 1e-290;p_p3=exp(-lam)*(1.0+lam+0.5*lam*lam+(lam*lam*lam)/6.0)if lam<700.0 else 1e-290;p_miss=max(p_p3,p_thin);ws.append(log(b_hi/b_lo)*p_miss)
 assert abs(min(lx,hi_i*h)/lx-1.0)<1e-12;lam40=(2.0**(log2_rels-40.0))*orbit*kappa(u_main,40.0/main_lb)*(ret_mult if 40.0>p_sieve else 1.0)
 if lam40*0.032<700.0:raise ValueError(f"miss_side b<40 tail assumption violated: 0.032*lam(40)={0.032*lam40}")
 ws.append(log(40.0/2.0)*1e-290);return tuple(ws)
@functools.lru_cache(None)
def miss_side(u4,log2_rels,u_main,lx=68.25,main_lb=74.76,orbit=12,p_sieve=68.25,ret_mult=1.0):
 u=u4/4.0;ru=rho_series(u)
 if ru<=0.0:return 0.0
 return _SUMPROD(_miss_side_rvec(u4,lx),_miss_side_table(log2_rels,u_main,lx,main_lb,orbit,p_sieve,ret_mult))/ru
def missing(Pm,nf,ng):f=lambda m,um,lb,ps,rm:miss_side(math.ceil(4.0*m/Pm.LX),Pm.LOG2_RELS,um,Pm.LX,lb,Pm.ORBIT,ps,rm);return((f(nf,Pm.MAIN_UF,Pm.MAIN_LB_F,Pm.P_SIEVE_F,Pm.RET_MULT_F)if nf else 0.0)+(f(ng,Pm.MAIN_UG,Pm.MAIN_LB,Pm.P_SIEVE_G,Pm.RET_MULT_G)if ng else 0.0))
KA_MAX=20
def _conv(a,b):
 la,lb=len(a),len(b);out=[0.0]*(la+lb-1);a0=next((i for i,x in enumerate(a)if x),-1)
 if a0<0:return out
 b0=next((i for i,x in enumerate(b)if x),-1)
 if b0<0:return out
 a1=la-next(i for i,x in enumerate(reversed(a))if x);b1=lb-next(i for i,x in enumerate(reversed(b))if x);aa=a[a0:a1];bb_rev=b[b0:b1][::-1];La,Lb=a1-a0,b1-b0;pad=[0.0]*(Lb-1);ap=pad+aa+pad;sp=_SUMPROD;base=a0+b0;out[base:base+La+Lb-1]=[sp(ap[k:k+Lb],bb_rev)for k in range(La+Lb-1)];return out
_WR_STATE={}
def _get_wr_state(n,base,iA,mesh):
 key=(n,base,iA,mesh);st=_WR_STATE.get(key)
 if st is None:
  if len(_WR_STATE)>=64:_WR_STATE.clear()
  h=(n-base)/mesh;wA=[log1p(h/(base+i*h))if i<iA else 0.0 for i in range(mesh)];wB=[log1p(h/(base+i*h))if i>=iA else 0.0 for i in range(mesh)];PA=[[1.0]];rows={(0,0):([1.0],0,1)};st=[h,wA,wB,PA,rows];_WR_STATE[key]=st
 return st
def window_rows(n,base,iA,mesh,kmax=KA_MAX,need_b=1):
 h,wA,wB,PA,rows=_get_wr_state(n,base,iA,mesh)
 while len(PA)<=kmax:
  j=len(PA);r=[x/j for x in _conv(PA[-1],wA)];i0=next((idx for idx,v in enumerate(r)if v),len(r));i1=len(r)-next((idx for idx,v in enumerate(reversed(r))if v),len(r));PA.append(r);rows[j,0]=(r,i0,i1)
 if need_b:
  for jA in range(kmax+1):
   if(jA,1)not in rows:r=_conv(PA[jA],wB);i0=next((idx for idx,v in enumerate(r)if v),len(r));i1=len(r)-next((idx for idx,v in enumerate(reversed(r))if v),len(r));rows[jA,1]=(r,i0,i1)
 return rows,h
_TAB_LO_J={};_TAB_HI_J={}
def _tab_lo_j(j):
 t=_TAB_LO_J.get(j)
 if t is None:t=[1.0]*(j*_ONE_IDX)+RHO_TAB_LO+[0.0]*16384;_TAB_LO_J[j]=t
 return t
def _tab_hi_j(j):
 t=_TAB_HI_J.get(j)
 if t is None:t=[1.0]*(j*_ONE_IDX)+RHO_TAB_HI;_TAB_HI_J[j]=t
 return t
@functools.lru_cache(maxsize=128)
def _window_merged(n,base,iA,mesh,kmax,need_b):
 rows,h=window_rows(n,base,iA,mesh,kmax,need_b);out=[];j_lim=kmax+(2 if need_b else 1);max_hi=0
 for j in range(j_lim):
  r0=rows[j,0]if j<=kmax else None;r1=rows[j-1,1]if(need_b and 1<=j<=kmax+1)else None
  if r0 is not None and r0[1]<r0[2]and r1 is not None and r1[1]<r1[2]:
   lo=r0[1]if r0[1]<r1[1]else r1[1];hi=r0[2]if r0[2]>r1[2]else r1[2];a,b=r0[0],r1[0];la,lb=len(a),len(b);rr=[0.0]*hi
   for idx in range(lo,hi):rr[idx]=(a[idx]if idx<la else 0.0)+(b[idx]if idx<lb else 0.0)
   out.append((j,rr,lo,hi));max_hi=hi if hi>max_hi else max_hi
  elif r0 is not None and r0[1]<r0[2]:out.append((j,r0[0],r0[1],r0[2]));max_hi=r0[2]if r0[2]>max_hi else max_hi
  elif r1 is not None and r1[1]<r1[2]:out.append((j,r1[0],r1[1],r1[2]));max_hi=r1[2]if r1[2]>max_hi else max_hi
 hk=h/(base*RSTEP);ihk=[i*hk for i in range(max_hi+j_lim+2)];return tuple(out),h,hk,ihk
@functools.lru_cache(maxsize=8192)
def _ss_lower2_core(m,base,n,iA,kA,nb,mesh,alpha,cap):
 m_rows,h,hk,ihk=_window_merged(n,base,iA,mesh,kA,nb);ntab,ceil=len(RHO_TAB_LO),math.ceil;sp=_SUMPROD;inv_br=1.0/(base*RSTEP);step_j=_ONE_IDX;k0_0=(m+alpha)*inv_br;plan=[];g_lo,g_hi=10**9,-1
 for j,row,r_lo,r_hi in m_rows:
  ifeas_j=int(floor((cap-j*h-j*base)/h))if h>0 else 10**9;ifeas=r_hi-1 if(r_hi-1)<ifeas_j else ifeas_j
  if ifeas<r_lo:continue
  k0=k0_0-j*step_j;i_ntab=int((k0-(ntab-1))/hk)if hk>0.0 else 0;imin=r_lo if r_lo>i_ntab else i_ntab
  if imin>ifeas:continue
  if imin<g_lo:g_lo=imin
  if ifeas>g_hi:g_hi=ifeas
  plan.append((j,imin,ifeas,row))
 tot=0.0
 if plan:
  idx0=list(map(ceil,map(k0_0.__sub__,ihk[g_lo:g_hi+1])))
  if idx0[-1]>=0 and idx0[0]<ntab+16380:
   for j,imin,ifeas,row in plan:tot+=sp(row[imin:ifeas+1],map(_tab_lo_j(j).__getitem__,idx0[imin-g_lo:ifeas-g_lo+1]))
  else:
   tab=RHO_TAB_LO
   for j,imin,ifeas,row in plan:sh=j*step_j;tot+=sp(row[imin:ifeas+1],[1.0 if(k:=x-sh)<=0 else(tab[k]if k<ntab else 0.0)for x in idx0[imin-g_lo:ifeas-g_lo+1]])
 return tot
@functools.lru_cache(maxsize=1024)
def ss_cum2(m,base,n,iA,mesh,alpha,trunc,kmax=KA_MAX,need_b=1):
 rows,h=window_rows(n,base,iA,mesh,kmax);out=[[0.0,0.0]for _ in range(kmax+1)];tab,ntab,ceil=RHO_TAB_LO,len(RHO_TAB_LO),math.ceil;sp=_SUMPROD;inv_br=1.0/(base*RSTEP);hk=h*inv_br;tr_span=int(trunc*base/h)+1 if(trunc and h>0)else 0;jBs=(0,1)if need_b else(0,);j_lim=kmax+(2 if need_b else 1);step_j=int(round(1.0/RSTEP));k0_0=(m+alpha)*inv_br;plan=[];g_lo,g_hi=10**9,-1
 for j in range(j_lim):
  items=[];ifeas_j=int(floor((m-j*h-j*base)/h))if h>0 else 10**9;k0=k0_0-j*step_j;i_ntab=int((k0-(ntab-1))/hk)if hk>0.0 else 0
  for jB in jBs:
   jA=j-jB
   if not(0<=jA<=kmax):continue
   row,r_lo,r_hi=rows[jA,jB]
   if r_lo>=r_hi:continue
   ifeas=r_hi-1 if(r_hi-1)<ifeas_j else ifeas_j
   if ifeas<r_lo:continue
   imin=r_lo if not trunc else(r_lo if r_lo>ifeas-tr_span else ifeas-tr_span)
   if i_ntab>imin:imin=i_ntab
   if imin<=ifeas:items.append((jA,jB,row,imin,ifeas))
  if not items:continue
  t0=min(it[3]for it in items);t1=max(it[4]for it in items)
  if t0<g_lo:g_lo=t0
  if t1>g_hi:g_hi=t1
  plan.append((j,k0,t0,t1,items))
 if plan:
  idx0=[ceil(k0_0-i*hk)for i in range(g_lo,g_hi+1)]
  for j,k0,t0,t1,items in plan:
   sh=j*step_j;sl=idx0[t0-g_lo:t1-g_lo+1]
   if k0-t1*hk<=0.0 or k0-t0*hk>=ntab:arr=[1.0 if(k:=x-sh)<=0 else(tab[k]if k<ntab else 0.0)for x in sl]
   else:arr=[tab[x-sh]for x in sl]
   for jA,jB,row,imin,ifeas in items:out[jA][jB]=sp(row[imin:ifeas+1],arr[imin-t0:ifeas-t0+1])
 cum=[[0.0,0.0]for _ in range(kmax+1)]
 for jB in jBs:
  acc=0.0
  for jA in range(kmax+1):acc+=out[jA][jB];cum[jA][jB]=acc
 return tuple(tuple(x)for x in cum)
def ss_lower2(m,base,n,iA,kA,kB,mesh,alpha,trunc=0.0):
 m=math.ceil(m)
 if n<=base:return rho_lo((m+alpha)/base)
 nb=1 if kB else 0
 if not trunc:return _ss_lower2_core(m,base,n,iA,kA,nb,mesh,alpha,m)
 cum=ss_cum2(m,base,n,iA,mesh,alpha,trunc,kA,nb);return cum[kA][0]+(cum[kA][1]if nb else 0.0)
def ss_lower2_tau(m,base,n,iA,kA,kB,mesh,alpha,tau):
 m=math.ceil(m)
 if n<=base:return rho_lo((m+alpha)/base)
 return _ss_lower2_core(m,base,n,iA,kA,1 if kB else 0,mesh,alpha,m if m<tau else tau)
def surv_upper(m,base,T):
 if T<0.0:return 0.0
 if T>=m:return 1.0
 return min(1.0,2.0*psurv(m,base,T))
def smooth_part_upper(c_bits,base,mesh=512):
 if c_bits<=0.0:return 1.0
 c_lo=math.nextafter(c_bits/base,0.0);um=64.0 if math.ceil(c_lo)+2.0<=64.0 else math.ceil(c_lo)+2.0;m,_,_,r_hi,_,_,_,tail_hi=psurv_iv_tab(um,mesh);k_c=max(0,int(floor(c_lo*m)));ub=math.nextafter(r_hi[k_c]+tail_hi[k_c],math.inf);return min(1.0,math.nextafter(2.0*ub,math.inf))
@functools.lru_cache(None)
def psurv_iv_tab(u_max=45.0,m=512):
 na=math.nextafter;_pd=_ST_ULP.Struct("<d").pack;_ud=_ST_ULP.Struct("<d").unpack;_pq=_ST_ULP.Struct("<Q").pack;_uq=_ST_ULP.Struct("<Q").unpack;N=int(math.ceil(u_max*m))+2;h_hi=na(1.0/m,math.inf);h_lo=na(1.0/m,0.0);r_hi=[1.0]*(m+1);r_lo=[1.0]*(m+1);B=32;assert m%B==0;blk_hi=[];blk_lo=[];suf_hi=[0.0]*(N+1);suf_lo=[0.0]*(N+1)
 def _close_blk(bi):
  s0=bi*B;s1=s0+B;ah=0.0;al=0.0
  for idx in range(s1-1,s0-1,-1):ah=na(ah+r_hi[idx],math.inf);al=na(al+r_lo[idx],0.0);suf_hi[idx]=ah;suf_lo[idx]=al
  blk_hi.append(ah);blk_lo.append(al)
 for bi in range(m//B):_close_blk(bi)
 pref_hi=r_hi[m];pref_lo=r_lo[m]
 for k in range(m+1,N+1):
  u=k/m
  if k<=2*m:v=1.0-log(u);vh=na(na(v,math.inf),math.inf);vl=max(0.0,na(na(v,0.0),0.0))
  else:
   b1=k//B;b0=(k-m)//B
   if k==b1*B:sh=math.fsum(blk_hi[b0:b1]);sl=math.fsum(blk_lo[b0+1:b1])+suf_lo[k-m+1]
   else:sh=pref_hi+suf_hi[k-m]+math.fsum(blk_hi[b0+1:b1]);s1_idx=k-m+1;sl=(pref_lo+math.fsum(blk_lo[b0+1:b1]))if s1_idx==(b0+1)*B else(pref_lo+suf_lo[s1_idx]+math.fsum(blk_lo[b0+1:b1]))
   vh=sh/k;vl=sl/(k-1);vh=_ud(_pq(_uq(_pd(vh))[0]+16))[0];ul=_uq(_pd(vl))[0]if vl>0.0 else 0;vl=_ud(_pq(ul-16))[0]if ul>=16 else 0.0
  r_hi.append(vh);r_lo.append(vl)
  if(k+1)%B==0:_close_blk((k+1)//B-1);pref_hi=0.0;pref_lo=0.0
  else:pref_hi=na(pref_hi+vh,math.inf);pref_lo=na(pref_lo+vl,0.0)
 om_hi=[0.0]*N;om_lo=[0.0]*N;I_hi=[1.0]*(N+1);I_lo=[1.0]*(N+1)
 for j in range(m,N):
  if j<2*m:vh=m/float(j);vl=m/float(j+1)
  else:vh=I_hi[j+1-m]*m/float(j);vl=I_lo[j-m]*m/float(j+1)
  vh=_ud(_pq(_uq(_pd(vh))[0]+4))[0];ul=_uq(_pd(vl))[0]if vl>0.0 else 0;vl=_ud(_pq(ul-4))[0]if ul>=4 else 0.0;om_hi[j]=vh;om_lo[j]=vl;ih=I_hi[j]+h_hi*vh;il=I_lo[j]+h_lo*vl;ih=_ud(_pq(_uq(_pd(ih))[0]+4))[0];ul=_uq(_pd(il))[0]if il>0.0 else 0;il=_ud(_pq(ul-4))[0]if ul>=4 else 0.0;I_hi[j+1]=ih;I_lo[j+1]=il
 tail_hi=[0.0]*(N+1);iu_max=int(u_max);acc_t=math.nextafter(2.0*math.exp(-math.lgamma(iu_max+1)),math.inf)if iu_max>170 else(2.0/factorial(iu_max));tail_hi[N]=acc_t
 for j in range(N-1,-1,-1):acc_t=na(acc_t+h_hi*r_hi[j],math.inf);tail_hi[j]=acc_t
 return m,h_hi,h_lo,tuple(r_hi),tuple(r_lo),tuple(om_hi),tuple(om_lo),tuple(tail_hi)
@functools.lru_cache(None)
def _psurv_iv_rev(u_max=45.0,m=512):_,_,_,r_hi,r_lo,_,_,_=psurv_iv_tab(u_max,m);return r_hi[::-1],r_lo[::-1]
@functools.lru_cache(None)
def psurv_iv(m_bits,B,T,mesh=512):
 if T<0.0:return 0.0,0.0
 if m_bits<=T:return 1.0,1.0
 u=m_bits/B;v=T/B;um=64.0 if math.ceil(u)+2.0<=64.0 else math.ceil(u)+2.0;m,h_hi,h_lo,r_hi,r_lo,om_hi,om_lo,_=psurv_iv_tab(um,mesh);r_hi_rev,r_lo_rev=_psurv_iv_rev(um,mesh);u_lo_i=int(floor(u*m));u_hi_i=int(math.ceil(u*m));hi=min(u,v);nr=len(r_hi);ans_hi=r_hi[u_lo_i];ans_lo=r_lo[u_hi_i]if u_hi_i<nr else 0.0
 if hi<=1.0:return min(1.0,ans_lo),min(1.0,ans_hi)
 j_end_hi=int(math.ceil(hi*m));j_end_lo=int(floor(hi*m));sp=_SUMPROD;j_cut_hi=u_lo_i-1 if(u_lo_i-1)<j_end_hi else j_end_hi;s_hi=0.0
 if j_cut_hi>m:s_hi+=sp(r_hi_rev[nr-u_lo_i+m:nr-u_lo_i+j_cut_hi],om_hi[m:j_cut_hi])
 if j_end_hi>(j_cut_hi if j_cut_hi>m else m):s_hi+=math.fsum(om_hi[max(m,j_cut_hi):j_end_hi])
 j_start_lo=m if(u_hi_i-m)<nr else(u_hi_i-nr+1);j_cut_lo=u_hi_i if u_hi_i<j_end_lo else j_end_lo;s_lo=0.0
 if j_cut_lo>j_start_lo:s_lo+=sp(r_lo_rev[nr-1-u_hi_i+j_start_lo:nr-1-u_hi_i+j_cut_lo],om_lo[j_start_lo:j_cut_lo])
 if j_end_lo>(j_cut_lo if j_cut_lo>j_start_lo else j_start_lo):s_lo+=math.fsum(om_lo[max(j_start_lo,j_cut_lo):j_end_lo])
 na=math.nextafter
 for _ in range(8):s_hi=na(s_hi,math.inf);s_lo=na(s_lo,0.0)
 v_hi=min(1.0,na(ans_hi+na(h_hi*s_hi,math.inf),math.inf));v_lo=min(1.0,max(0.0,na(ans_lo+na(h_lo*max(0.0,s_lo),0.0),0.0)));return v_lo,v_hi
def psurv(m_bits,B,T,mesh=512):return psurv_iv(m_bits,B,T,mesh)[1]
def ecm_instr(fbits,nbits,success):import q15_ecm16;return q15_ecm16.ecm_instr(fbits,nbits,success)
def log2li_upper(l):x=l*LN2;return l-log2(x)+log2(1.01*(1.0+1.0/x+2.334/(x*x)))
CELLS={}
def load_cells():
 global CELLS
 if CELLS_16D:
  for k,v in CELLS_16D.items():
   if k in CELLS:assert CELLS[k]==v
   else:CELLS[k]=v
 elif not CELLS:cells,_,_=compute_cells_16d(RADII_16D);CELLS.update(cells)
 return CELLS
def _build_g8_gso():
 c=[sum(math.cos(2.0*math.pi*d*k/15.0)for k in(1,2,4,7,8,11,13,14))for d in range(8)];G=[[int(round(c[abs(i-j)]))for j in range(8)]for i in range(8)];L=[[0.0]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i+1):s=sum(L[i][k]*L[j][k]for k in range(j));L[i][j]=math.sqrt(G[i][i]-s)if i==j else(G[i][j]-s)/L[j][j]
 gr=[L[i][i]for i in range(7,-1,-1)];om=[math.pi**(d/2.0)/math.gamma(d/2.0+1.0)for d in range(17)];return tuple(gr),sum(x*x for x in gr),tuple(om)
_G8_GSO_REV,_G8_SUM_SQ8,_OMEGA_D=_build_g8_gso()
def n_int_ub_g8(R):
 R=float(R);tot=1.0;pd=1.0;sd=0.0;om=_OMEGA_D;gr=_G8_GSO_REV
 for d in range(1,8):b=gr[d-1];pd*=b;sd+=b*b;tot+=om[d]*((R+0.5*math.sqrt(sd))**d)/pd
 tot+=om[8]*((R+0.5*math.sqrt(_G8_SUM_SQ8))**8)/1125.0;pd=1.0;sd=0.0
 for d in range(1,8):b=gr[d-1];pd*=b;sd+=b*b;tot+=om[8+d]*((R+0.5*math.sqrt(_G8_SUM_SQ8+sd))**(8+d))/(30.0*1125.0*pd)
 return tot
class P:
 LB=69.25;LX=69.25;P0_FLOOR=0.001;NB_ALPHA=0.5;MU_MIN=4000.0;MAX_PHI_TREE=0.60;PMIN=8.0;SLACK=96.0;ALPHA_F=2.74;ALPHA_G=0.77;LOG2U8=8.0*log2(0xd201000000010000);LOG2P4=4.0*380.99700;QBINS=[(0.16666666666666666, -15.33, 14.44), (0.16666666666666666, -7.03, 14.44), (0.16666666666666666, -0.67, 14.44), (0.16666666666666666, 5.48, 14.44), (0.16666666666666666, 12.75, 14.44), (0.16666666666666666, 47.09, 14.44)];QBINS_LO=[(-98.61, -89.4), (-15.33, -89.4), (-7.03, -89.4), (-0.67, -89.4), (5.48, -89.4), (12.75, -89.4)];QBINS_SUB=[];BOOT_BINS=[(0.5,-260.0),(0.4,-250.0),(0.1,-225.22)];BOOT_SUB=[];BOOT_KEEP_FRAC=0.90;TAU_BOOT=2095;BOOT_LO_OFF=-300.0;BOOT_SURV_X=2.0;PRCAP_NODE=4.0;PRCAP_BOOT=1.5;LOG2_RELS=67.3;MAIN_LB_F=77.00;MAIN_LB=78.00;MAIN_UF=535.6/MAIN_LB_F;MAIN_UG=661.3/MAIN_LB;P_SIEVE_F=60.3;P_SIEVE_G=61.1;RET_MULT_F=0.844;RET_MULT_G=0.786;ORBIT=12;UDUP=0.40;UDUP_BOOT=0.40;UDUP_NODE=0.55;E16_COUNT_LO=1.0;E16_COUNT_HI=1.0;NODE_ENUM_STEP=256.0;BALL_PAIR=0.0;BOUND_CELL=2600.0;SIEVE_HIT=1150.0;SCAN=10.0;ZERO=2.0;PAIR_SETUP=2.0**35.2;LLL_NODE=2.0**40.0;LLL_BOOT=2.0**47.0;NORMS=2.0**27.0;TDIV=2.0**25.0;IDEAL=2.0**35.0;PRIME=2.0**24.0;ECM_SUCCESS=0.999;MESH=384;TRUNC=0.0;LMAX=260;BIN=5;FALLBACK_RET=None
def p0_modeA(mu,Pm=P):
 assert mu>=Pm.MU_MIN;return max(Pm.P0_FLOOR,(1.0+Pm.NB_ALPHA*mu)**(-1.0/Pm.NB_ALPHA))
def load_stats(stats_or_path,Pm=None):
 st=json.loads(Path(stats_or_path).read_text())if isinstance(stats_or_path,(str,Path))else stats_or_path;tgt=Pm if Pm is not None else P
 if "cells_16d" in st:CELLS.update({int(k):int(v)for k,v in st["cells_16d"].items()})
 load_cells();tw=st.get("tower",{})
 if "log2_U8" in tw:tgt.LOG2U8=float(tw["log2_U8"])
 if "log2_P4" in tw:tgt.LOG2P4=float(tw["log2_P4"])
 if "alpha_f" in tw:tgt.ALPHA_F=float(tw["alpha_f"])
 if "alpha_g" in tw:tgt.ALPHA_G=float(tw["alpha_g"])
 bnp=st.get("ball_norm_pool",st)
 for key in("QBINS","QBINS_LO","QBINS_SUB"):
  if key in bnp:setattr(tgt,key,[tuple(x)for x in bnp[key]])
 btp=st.get("boot_norm_pool",st)
 if "BOOT_BINS" in btp:tgt.BOOT_BINS=[tuple(x)for x in btp["BOOT_BINS"]]
 if "BOOT_SUB" in btp:tgt.BOOT_SUB=list(btp["BOOT_SUB"])
 if "BOOT_KEEP_FRAC" in btp:tgt.BOOT_KEEP_FRAC=float(btp["BOOT_KEEP_FRAC"])
 ud=st.get("unit_orbit_udup",{})
 if "recommended_UDUP" in ud:tgt.UDUP=float(ud["recommended_UDUP"])
 if "udup_boot_charged" in ud:tgt.UDUP_BOOT=float(ud["udup_boot_charged"])
 if "udup_node_charged" in ud:tgt.UDUP_NODE=float(ud["udup_node_charged"])
 if "e16_count_lo" in ud:tgt.E16_COUNT_LO=float(ud["e16_count_lo"])
 if "e16_count_hi" in ud:tgt.E16_COUNT_HI=float(ud["e16_count_hi"])
 if "prime_structure" in st and "omitted_law" in st:
  try:
   import q15_retain16;q15_retain16.load_table(st)
  except ImportError:
   pass
 return st
def pairs_count(Pm):return 2.0*(2.0**log2li_upper(Pm.LX))
def _get_retention(Pm,nf_max,ng_max,n,iA,kA,kB):
 if Pm.FALLBACK_RET is not None:return Pm.FALLBACK_RET,0.0,0.0
 import q15_retain16;return q15_retain16.retention(nf_max,ng_max,n,iA,kA,kB,slack=Pm.SLACK,lx=Pm.LX,mesh=Pm.MESH,alpha_f=Pm.ALPHA_F,alpha_g=Pm.ALPHA_G,)
def _get_counted_fraction(Pm):
 if Pm.FALLBACK_RET is not None:return Pm.FALLBACK_RET
 import q15_retain16;return q15_retain16.counted_fraction()
def bins_of(Pm):
 if Pm.BIN==1:
  first_hi=float(math.ceil(Pm.LX+1e-9));bins=[(float(Pm.LX),first_hi)];l=first_hi
  while l<Pm.LMAX-1e-9:bins.append((float(l),float(min(Pm.LMAX,l+1.0))));l+=1.0
  return bins
 first_hi=75.0 if Pm.LX<75.0 else float(int(Pm.LX//Pm.BIN)*Pm.BIN+Pm.BIN);bins=[(float(Pm.LX),first_hi)];l=first_hi
 while l<Pm.LMAX-1e-9:bins.append((float(l),float(min(Pm.LMAX,l+Pm.BIN))));l+=Pm.BIN
 return bins
def node_cost(Pm,l_lo,l_hi,side,n,iA,kA,kB,R,eval_cost=True):
 cells_map=load_cells();pairs=pairs_count(Pm);cfmax=max(b[1]for b in Pm.QBINS);cgmax=max(b[2]for b in Pm.QBINS);C_R=cells_map[R];S=log2(C_R);n_int_ub=n_int_ub_g8(R);enum_int_cost=Pm.NODE_ENUM_STEP*n_int_ub;c_hi=(l_hi+S)/16.0;c_lo=(l_lo+S)/16.0;s_f_hi=l_lo if side=="f" else 0.0;s_g_hi=l_lo if side=="g" else 0.0;s_f_lo=l_hi if side=="f" else 0.0;s_g_lo=l_hi if side=="g" else 0.0;h=(n-Pm.LX)/Pm.MESH if n>Pm.LX else 0.0;nA=Pm.LX+iA*h if n>Pm.LX else Pm.LX;T=kA*nA+kB*n+Pm.SLACK;T0=kA*nA+kB*n;nf_floor=72.0*c_lo+min(x[0]for x in Pm.QBINS_LO)-s_f_lo;ng_floor=24.0*c_lo+Pm.LOG2U8+min(x[1]for x in Pm.QBINS_LO)-s_g_lo;nf_max=72.0*c_hi+cfmax-s_f_hi;ng_max=24.0*c_hi+Pm.LOG2U8+cgmax-s_g_hi
 if not eval_cost:
  _pr_diag=1.0
  if l_lo in(69.25,75.0,80.0,85.0,90.0,95.0,100.0,105.0,135.0,180.0,230.0):
   _pr_diag=0.0
   for w,cf,cg in Pm.QBINS:_pr_diag+=w*ss_lower2(72.0*c_hi+cf-s_f_hi,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC)*ss_lower2(24.0*c_hi+Pm.LOG2U8+cg-s_g_hi,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)
   if Pm.QBINS_SUB:_pri=sum(ss_lower2(72.0*c_hi+cf-s_f_hi,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC)*ss_lower2(24.0*c_hi+Pm.LOG2U8+cg-s_g_hi,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)for cf,cg in Pm.QBINS_SUB);_pr_diag=min(_pri/len(Pm.QBINS_SUB),Pm.PRCAP_NODE*_pr_diag)
  return dict(own_1=1.0,own_1_log2=0.0,n=n,iA=iA,nA=nA,kA=kA,kB=kB,R=R,S=S,n_int_ub=n_int_ub,enum_int_cost=enum_int_cost,fixed_domain="S16_G8_W30_FVor16",cap_abort=False,mu=Pm.MU_MIN,p0=Pm.P0_FLOOR,how="sieve",miss=0.0,lin_keep=1.0,ret=1.0,loss_f=0.0,loss_g=0.0,pr_log2=log2(_pr_diag),surv_log2=0.0,sieve_log2=0.0,survcost_log2=0.0,nf=nf_max,ng=ng_max,nf_floor=nf_floor,ng_floor=ng_floor,det=1.0,T=T,T0=T0,sv0=0.0,sv_s1=0.0,sv_norms=0.0,sv_fT_g0=0.0,sv_f0_gT=0.0,global_floor_s1=True,cofac_frac=1.0,eager=True,)
 pr=0.0
 for w,cf,cg in Pm.QBINS:nf=72.0*c_hi+cf-s_f_hi;ng=24.0*c_hi+Pm.LOG2U8+cg-s_g_hi;pf=ss_lower2(nf,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC);pg=ss_lower2(ng,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC);pr+=w*pf*pg
 if Pm.QBINS_SUB:
  pri=0.0
  for cf,cg in Pm.QBINS_SUB:nf=72.0*c_hi+cf-s_f_hi;ng=24.0*c_hi+Pm.LOG2U8+cg-s_g_hi;pri+=(ss_lower2(nf,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC)*ss_lower2(ng,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC))
  pr=min(pri/len(Pm.QBINS_SUB),Pm.PRCAP_NODE*pr)
 if pr<=0.0:return None
 ps_f0=surv_upper(nf_floor,Pm.LX,T0);ps_g0=surv_upper(ng_floor,Pm.LX,T0);sv0=ps_f0*ps_g0;ps_fT=surv_upper(nf_floor,Pm.LX,T);ps_gT=surv_upper(ng_floor,Pm.LX,T);sv=ps_fT*ps_gT;sv_fT_g0=ps_fT*ps_g0;sv_f0_gT=ps_f0*ps_gT;sv_norms=smooth_part_upper(nf_floor-T,Pm.LX)*smooth_part_upper(ng_floor-T,Pm.LX);det=1.0-(1.0-Pm.ECM_SUCCESS)*((nf_max+ng_max)/16.0+2.0*(kA+kB));miss=missing(Pm,nf_max,ng_max);lin_keep=max(0.0,1.0-miss)
 if lin_keep<=0.0:return None
 assert Pm.E16_COUNT_LO==1.0 and Pm.E16_COUNT_HI==1.0;C_R_f=float(C_R);mu=C_R_f*pr*Pm.UDUP_NODE*det*lin_keep;n_lp_max=2*(kA+kB);nt=Pm.NORMS+Pm.TDIV;ef1=ecm_instr(Pm.LX,nf_max,Pm.ECM_SUCCESS);eg1=ecm_instr(Pm.LX,ng_max,Pm.ECM_SUCCESS);e_s1=nt+ef1+eg1
 if kA+kB==0:e_s2=0.0
 else:e_s2=(2.0*ecm_instr(nA,T0,Pm.ECM_SUCCESS)+max(2,n_lp_max)*Pm.PRIME+max(1,n_lp_max)*Pm.IDEAL)
 s2_tot=C_R_f*(sv0+pr)*e_s2;c_norms_bc=C_R_f*(sv_norms+pr)*Pm.NORMS;c_s1_bc=c_norms_bc+C_R_f*min((sv+pr)*(Pm.TDIV+eg1)+(sv_fT_g0+pr)*ef1,(sv+pr)*(Pm.TDIV+ef1)+(sv_f0_gT+pr)*eg1,);hits_pc=2.0*log(Pm.LX/Pm.PMIN);sieve=C_R_f*(hits_pc*Pm.SIEVE_HIT+Pm.SCAN+Pm.ZERO+Pm.BOUND_CELL)+enum_int_cost+pairs*Pm.PAIR_SETUP;own_sieve_bc=Pm.LLL_NODE+sieve+c_s1_bc+s2_tot;trials_direct=enum_int_cost+C_R_f*(Pm.BOUND_CELL+e_s1+(sv0+pr)*e_s2);own_direct=Pm.LLL_NODE+trials_direct
 if own_direct<own_sieve_bc:own_1=own_direct;how="ecm";survivors=C_R_f;surv_cost_tot=C_R_f*(e_s1+(sv0+pr)*e_s2);ret,loss_f,loss_g=_get_counted_fraction(Pm),0.0,0.0;mu*=ret
 else:own_1=own_sieve_bc;how="sieve";survivors=C_R_f*(sv+pr);surv_cost_tot=c_s1_bc+s2_tot;ret,loss_f,loss_g=_get_retention(Pm,nf_max,ng_max,n,iA,kA,kB);mu*=ret
 if mu<Pm.MU_MIN:return None
 p0=p0_modeA(mu,Pm);return dict(own_1=own_1,own_1_log2=log2(own_1),n=n,iA=iA,nA=nA,kA=kA,kB=kB,R=R,S=S,n_int_ub=n_int_ub,enum_int_cost=enum_int_cost,fixed_domain="S16_G8_W30_FVor16",cap_abort=False,mu=mu,p0=p0,how=how,miss=miss,lin_keep=lin_keep,ret=ret,loss_f=loss_f,loss_g=loss_g,pr_log2=log2(pr),surv_log2=log2(survivors),sieve_log2=log2(sieve),survcost_log2=log2(max(1.0,surv_cost_tot)),nf=nf_max,ng=ng_max,nf_floor=nf_floor,ng_floor=ng_floor,det=det,T=T,T0=T0,sv0=sv0,sv_s1=sv,sv_norms=sv_norms,sv_fT_g0=sv_fT_g0,sv_f0_gT=sv_f0_gT,global_floor_s1=True,cofac_frac=1.0,eager=True,)
def evaluate(Pm,PLAN,BOOT,eval_cost=True):
 cells_map=load_cells();bins=bins_of(Pm);W_NODE,PHI_NODE,C_DET,DET={},{},{},{}
 def w_max(side,lim):return max([W_NODE[b,side]for b in bins if(b,side)in W_NODE and b[0]<lim-1e-9]+[0.0])
 def phi_max(side,lim):return max([PHI_NODE[b,side]for b in bins if(b,side)in PHI_NODE and b[0]<lim-1e-9]+[0.0])
 def cdet_max(side,lim):return max([C_DET[b,side]for b in bins if(b,side)in C_DET and b[0]<lim-1e-9]+[0])
 _NEED_DIAG={69.25,75.0,80.0,85.0,90.0,95.0,100.0,105.0,135.0,180.0,230.0}
 for b in bins:
  if not eval_cost and b[0]not in _NEED_DIAG:continue
  for side in("f","g"):
   n,iA,kA,kB,R=PLAN[b[0],side];h_tmp=(n-Pm.LX)/Pm.MESH if n>Pm.LX else 0.0;nA_tmp=Pm.LX+iA*h_tmp if n>Pm.LX else Pm.LX
   if not((kA==0 or nA_tmp<b[0]-1e-9)and(kB==0 or n<b[0]-1e-9)):raise ValueError(f"non-decreasing plan at {b} {side}: n={n}, nA={nA_tmp}")
   d=node_cost(Pm,b[0],b[1],side,float(n),iA,kA,kB,R,eval_cost=eval_cost)
   if d is None:raise ValueError(f"infeasible plan entry {b} {side}")
   nA=d["nA"];c_det=(1+(kA*(cdet_max("f",nA)+cdet_max("g",nA))if kA else 0)+(kB*(cdet_max("f",float(n))+cdet_max("g",float(n)))if kB else 0));phi_n=(d["p0"]+(kA*(phi_max("f",nA)+phi_max("g",nA))if kA else 0.0)+(kB*(phi_max("f",float(n))+phi_max("g",float(n)))if kB else 0.0));w_n=(d["own_1"]+(kA*(w_max("f",nA)+w_max("g",nA))if kA else 0.0)+(kB*(w_max("f",float(n))+w_max("g",float(n)))if kB else 0.0));C_DET[b,side]=c_det;PHI_NODE[b,side]=phi_n;W_NODE[b,side]=w_n;DET[b,side]=dict(d,c_det=c_det,phi_node=phi_n,w_node_log2=log2(w_n/UNIT),)
 n1,iA_b,kA_b,Rb=BOOT
 if n1>Pm.LMAX:raise ValueError(f"boot window n1={n1} above LMAX={Pm.LMAX}")
 C_Rb=cells_map[Rb];Sb=log2(C_Rb);cb=(Pm.LOG2P4+Sb)/16.0;hb=(n1-Pm.LX)/Pm.MESH;nA_b=Pm.LX+iA_b*hb;m_max=24.0*cb+Pm.LOG2U8+max(x[1]for x in Pm.BOOT_BINS);tau_b=getattr(Pm,"TAU_BOOT",None);boot_lo_off=getattr(Pm,"BOOT_LO_OFF",-300.0);m_min=24.0*cb+Pm.LOG2U8+boot_lo_off
 if not eval_cost:boot=dict(n1=n1,nA=nA_b,kA=kA_b,R=Rb,S=Sb,m=m_max,m_min=m_min,tau_boot=tau_b,boot_lo_off=boot_lo_off,surv_b=0.0,boot_psurv_raw=0.0,boot_keep_frac=Pm.BOOT_KEEP_FRAC,boot_n_factors=0,pr_log2=0.0,trials_1run_log2=0.0,trial_log2=0.0,e_trials_log=1.0,miss=0.0,lin_keep=1.0,own_log2=0.0,sub_log2=0.0,boot_u=0.0,sub_u=0.0,phi_tree=0.0,c_det_one=1,e_boot_runs=1.0,p0_max=Pm.P0_FLOOR,mu_min=Pm.MU_MIN,phi=0.0,one_log_log2=0.0);return dict(W_NODE=W_NODE,PHI_NODE=PHI_NODE,C_DET=C_DET,DET=DET,bins=bins,boot=boot,two_log_units=0.0,one_log_instr=1.0)
 if tau_b is None:
  pr_b=sum(w*ss_lower2(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),iA_b,kA_b,1,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)for w,cg in Pm.BOOT_BINS)
  if Pm.BOOT_SUB:pri_b=sum(ss_lower2(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),iA_b,kA_b,1,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)for cg in Pm.BOOT_SUB);pr_b=min(pri_b/len(Pm.BOOT_SUB),Pm.PRCAP_BOOT*pr_b)
 else:
  pr_b=sum(w*ss_lower2_tau(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),iA_b,kA_b,1,Pm.MESH,Pm.ALPHA_G,tau_b)for w,cg in Pm.BOOT_BINS)
  if Pm.BOOT_SUB:pri_b=sum(ss_lower2_tau(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),iA_b,kA_b,1,Pm.MESH,Pm.ALPHA_G,tau_b)for cg in Pm.BOOT_SUB);pr_b=min(pri_b/len(Pm.BOOT_SUB),Pm.PRCAP_BOOT*pr_b)
 if pr_b<=0.0:raise ValueError("infeasible boot pr_b <= 0")
 boot_n_factors=math.ceil(m_max/16.0+kA_b+1.0);det_b=1.0-(1.0-Pm.ECM_SUCCESS)*(m_max/16.0+kA_b+1.0);mb=missing(Pm,0.0,m_max);lin_keep_b=max(0.0,1.0-mb)
 if lin_keep_b<=0.0:raise ValueError("infeasible boot lin_keep_b <= 0")
 prob_b=pr_b*Pm.BOOT_KEEP_FRAC*det_b*Pm.UDUP_BOOT*_get_counted_fraction(Pm)*lin_keep_b
 if tau_b is None:sv_b=1.0;trial_b=(Pm.LLL_BOOT+Pm.NORMS+Pm.TDIV+ecm_instr(nA_b,m_max,Pm.ECM_SUCCESS)+(kA_b+1)*(Pm.PRIME+Pm.IDEAL))
 else:ps_raw_b=psurv(m_min,Pm.LX,tau_b);sv_b=min(1.0,float(getattr(Pm,"BOOT_SURV_X",2.0))*ps_raw_b);ecm_s1=ecm_instr(Pm.LX,m_max,Pm.ECM_SUCCESS);ecm_s2=ecm_instr(nA_b,tau_b,Pm.ECM_SUCCESS);trial_b=(Pm.LLL_BOOT+Pm.NORMS+Pm.TDIV+ecm_s1+(sv_b+pr_b)*(ecm_s2+(kA_b+1)*(Pm.PRIME+Pm.IDEAL)))
 boot_own_1run=trial_b/prob_b;ch_boot=kA_b*w_max("g",nA_b)+w_max("g",float(n1));phi_tree=kA_b*phi_max("g",nA_b)+phi_max("g",float(n1));c_det_one=kA_b*cdet_max("g",nA_b)+cdet_max("g",float(n1))
 if phi_tree>Pm.MAX_PHI_TREE+1e-12:raise ValueError(f"Phi_tree={phi_tree:.6f} exceeds MAX_PHI_TREE={Pm.MAX_PHI_TREE}")
 e_boot_runs=1.0/(1.0-phi_tree);one_log=e_boot_runs*(boot_own_1run+ch_boot);two_log_u=log2(2.0*one_log/UNIT);boot_u=log2(2.0*e_boot_runs*boot_own_1run/UNIT);sub_u=log2(2.0*e_boot_runs*ch_boot/UNIT)if ch_boot>0 else 0.0;boot=dict(n1=n1,nA=nA_b,kA=kA_b,R=Rb,S=Sb,m=m_max,m_min=m_min,tau_boot=tau_b,boot_lo_off=boot_lo_off if tau_b is not None else None,surv_b=sv_b,boot_psurv_raw=ps_raw_b if tau_b is not None else 1.0,boot_keep_frac=Pm.BOOT_KEEP_FRAC,boot_n_factors=boot_n_factors,pr_log2=log2(pr_b),trials_1run_log2=log2(1.0/prob_b),trial_log2=log2(trial_b),e_trials_log=e_boot_runs/prob_b,miss=mb,lin_keep=lin_keep_b,own_log2=log2(e_boot_runs*boot_own_1run),sub_log2=log2(e_boot_runs*ch_boot),boot_u=boot_u,sub_u=sub_u,phi_tree=phi_tree,c_det_one=c_det_one,e_boot_runs=e_boot_runs,p0_max=max(d["p0"]for d in DET.values()),mu_min=min(d["mu"]for d in DET.values()),phi=0.0,one_log_log2=log2(one_log),);return dict(W_NODE=W_NODE,PHI_NODE=PHI_NODE,C_DET=C_DET,DET=DET,bins=bins,boot=boot,two_log_units=two_log_u,one_log_instr=one_log,)
def report(res):
 rows=[]
 for b in res["bins"]:
  for side in("f","g"):d=res["DET"][b,side];rows.append(dict(bin=b[0],side=side,n=d["n"],nA=round(d["nA"],2),kA=d["kA"],kB=d["kB"],R=d["R"],ret=round(d["ret"],4),loss_f=d["loss_f"],loss_g=d["loss_g"],how=d["how"],mu=round(d["mu"],2),p0=round(d["p0"],6),c_det=d["c_det"],phi_node=round(d["phi_node"],6),lin_keep=round(d["lin_keep"],4),own_1_log2=round(d["own_1_log2"],3),w_node_log2=round(d["w_node_log2"],3),nf=round(d["nf"],1),ng=round(d["ng"],1),T=round(d["T"],1),))
 return rows
PLAN_TAG="MODEA_H5_P0001_MU4000_LX6925_BIN5_CEXP032_S16G8_NTT3_PHI563_K1"
_PLAN={69.25:((69.25,0,0,0,123),(69.25,0,0,0,121)),75.0:((69.25,0,0,0,142),(69.25,0,0,0,142)),80.0:((69.25,0,0,0,167),(69.25,0,0,0,167)),85.0:((75.0,0,0,1,136),(75.0,372,1,0,137)),90.0:((80.0,0,0,1,137),(80.0,0,0,1,138)),95.0:((80.0,0,0,1,160),(80.0,0,0,1,162)),100.0:((85.0,0,0,1,169),(85.0,0,0,1,172)),105.0:((80.0,372,2,0,158),(80.0,372,2,0,163)),110.0:((85.0,216,1,1,167),(85.0,216,1,1,174)),115.0:((90.0,288,2,0,173),(90.0,288,2,0,181)),120.0:((85.0,216,2,1,172),(85.0,216,2,1,182)),125.0:((85.0,288,2,1,191),(105.0,144,1,1,176)),130.0:((90.0,288,3,0,196),(100.0,144,2,1,164)),135.0:((100.0,144,2,1,177),(105.0,144,2,1,166)),140.0:((105.0,144,2,1,178),(95.0,216,3,1,171)),145.0:((105.0,168,2,1,193),(105.0,144,3,1,175)),150.0:((105.0,144,3,1,182),(110.0,144,3,1,174)),155.0:((110.0,144,3,1,179),(110.0,144,3,1,205)),160.0:((120.0,216,2,1,176),(105.0,288,3,1,177)),165.0:((105.0,288,3,1,176),(105.0,372,4,0,176)),170.0:((110.0,288,3,1,165),(120.0,216,3,1,172)),175.0:((120.0,216,3,1,166),(115.0,288,3,1,190)),180.0:((120.0,216,3,1,193),(120.0,216,4,1,161)),185.0:((125.0,216,3,1,190),(115.0,288,4,1,167)),190.0:((125.0,240,3,1,199),(125.0,216,4,1,182)),195.0:((125.0,288,3,1,193),(130.0,216,4,1,177)),200.0:((130.0,288,3,1,186),(150.0,144,4,1,195)),205.0:((135.0,288,3,1,180),(130.0,288,4,1,164)),210.0:((150.0,216,3,1,186),(130.0,288,4,1,192)),215.0:((155.0,216,3,1,187),(150.0,216,4,1,170)),220.0:((150.0,288,3,1,166),(150.0,216,4,1,199)),225.0:((150.0,288,3,1,193),(155.0,216,4,1,199)),230.0:((155.0,288,3,1,189),(150.0,264,4,1,193)),235.0:((160.0,288,3,1,184),(150.0,288,4,1,194)),240.0:((180.0,216,3,1,196),(155.0,288,4,1,189)),245.0:((170.0,288,3,1,177),(180.0,216,4,1,176)),250.0:((175.0,288,3,1,174),(185.0,216,4,1,180)),255.0:((175.0,288,3,1,204),(170.0,288,4,1,178))}
PLAN16={}
for _b0,(_pf,_pg)in _PLAN.items():PLAN16[float(_b0),"f"]=_pf;PLAN16[float(_b0),"g"]=_pg
BOOT16=(230,310,12,2)
def expected_nodes(Pm,dres):bt=dres['boot'];return 2.0*bt['e_boot_runs']*bt['c_det_one'],dres['C_DET']
RADII_16D=[2,4,6,8,10,14,32,121,123,136,137,138,142,158,160,161,162,163,164,165,166,167,169,170,171,172,173,174,175,176,177,178,179,180,181,182,184,186,187,189,190,191,192,193,194,195,196,199,204,205,256]
def _pmul_bytes(a,b,nmax,b_nonneg=False,sqr=False):
 n=nmax+1;a=a[:n]+[0]*max(0,n-len(a));amin=min(a);amax=max(a)
 if amin==0 and amax==0:return[0]*n
 sh_a=-amin if amin<0 else 0;spa=amax+sh_a
 if sqr:b=a;sh_b=sh_a;spb=spa
 else:
  b=b[:n]+[0]*max(0,n-len(b));bmin=0 if b_nonneg else min(b);bmax=max(b)
  if bmin==0 and bmax==0:return[0]*n
  sh_b=-bmin if bmin<0 else 0;spb=bmax+sh_b
 nb=((n*spa*spb+4).bit_length()+8)//8;tb=int.to_bytes;fb=int.from_bytes;A=fb(b"".join(tb(x+sh_a,nb,"little")for x in a),"little");P=A*A if sqr else(A*fb(b"".join(tb(x+sh_b,nb,"little")for x in b),"little"));mv=memoryview(tb(P&((1<<(8*nb*n))-1),nb*n,"little"));out=[fb(mv[i:i+nb],"little")for i in range(0,nb*n,nb)]
 if sh_a or sh_b:
  pa=pb=0;msh=sh_a*sh_b
  for k in range(n):pa+=a[k];pb+=b[k];out[k]-=sh_a*pb+sh_b*pa+(k+1)*msh
 return out
def compute_cells_16d(radii=RADII_16D):
 out={};g8_r=[r for r in radii if r!=2]
 if 2 in radii:out[2]=(32+480+4480+29120+32)//2
 if not g8_r:return out,[],[]
 rmax=max(g8_r);nmax=(rmax*rmax)//2;eul=[0]*(nmax+1);eul[0]=1;k=1
 while True:
  p1=k*(3*k-1)//2;p2=k*(3*k+1)//2
  if p1>nmax:break
  sg=-1 if(k&1)else 1;eul[p1]=sg
  if p2<=nmax:eul[p2]=sg
  k+=1
 def stretch(arr,d):
  o=[0]*(nmax+1)
  for i in range(nmax//d+1):o[i*d]=arr[i]
  return o
 sp1=[(i,v)for i,v in enumerate(eul)if v];eul2=[0]*(nmax+1)
 for i,v in sp1:
  rem=nmax-i
  for j,w in sp1:
   if j>rem:break
   eul2[i+j]+=v*w
 eul4=_pmul_bytes(eul2,eul2,nmax,sqr=True);b=[0]+_pmul_bytes(eul4,stretch(eul4,5),nmax-1);c=stretch(b,3)
 def sp_mul(spA,spB,lim):
  o=[0]*(lim+1)
  for i,v in spA:
   rem=lim-i
   for j,w in spB:
    if j>rem:break
    o[i+j]+=v*w
  return o
 sp3=[(3*i,v)for i,v in sp1 if 3*i<=nmax];sp5=[(5*i,v)for i,v in sp1 if 5*i<=nmax];sp15=[(15*i,v)for i,v in sp1 if 15*i<=nmax];a=[0]+_pmul_bytes(sp_mul(sp1,sp3,nmax-1),sp_mul(sp5,sp15,nmax-1),nmax-1);sig1=[0]*(nmax+1);sig3=[0]*(nmax+1)
 for d in range(1,nmax+1):
  d3=d*d*d
  for m in range(d,nmax+1,d):sig1[m]+=d;sig3[m]+=d3
 g23=[2]+[24*(sig1[n]-(3*sig1[n//3]if n%3==0 else 0))for n in range(1,nmax+1)];ga=_pmul_bytes(a,g23,nmax,b_nonneg=True);r8=[0]*(nmax+1);r8[0]=1
 for n in range(1,nmax+1):
  num=240*(sig3[n]-(9*sig3[n//3]if n%3==0 else 0)-(105*sig3[n//5]if n%5==0 else 0)+(945*sig3[n//15]if n%15==0 else 0))+288*c[n]-32*b[n]-104*ga[n];assert num%832==0;r8[n]=num//832
 S8=[0]*(nmax+1);acc8=0
 for n in range(nmax+1):acc8+=r8[n];S8[n]=acc8
 rset={}
 for r in g8_r:rset.setdefault((r*r)//2,[]).append(r)
 _sp=_SUMPROD
 for N,rs in rset.items():
  acc16=_sp(r8[:N+1],S8[N::-1]);d=acc16-S8[N];assert d%30==0;val=d//30
  for r in rs:out[r]=val
 return out,r8,[]
CELLS_16D={2:17072,4:43,6:20845,8:1961250,10:67843650,14:13997292149,32:7550714242808700,121:13087718929290167307774428,123:17009805113516643936074636,136:84926577381772924201100544,137:95445807112192749990354586,138:107276407509156989818288195,142:169447636793955466976895280,158:935196213755988835901691745,160:1143738446633728443302098313,161:1263258093363849476137445679,162:1395172351461022247091636739,163:1538992881369518266797023955,164:1697735006516909404871969155,165:1870664078695429985888765882,166:2061080483399915427238569076,167:2268293728088423530764580866,169:2744498189360022311354587614,170:3016977354319257209132499261,171:3312904142625045647152072632,172:3637668191511297168056177099,173:3990014930325670773084390676,174:4376725724561309061862187194,175:4795827880363384289883889066,176:5254794264222415974120161220,177:5751852111761888652158462621,178:6296225778993726049308992510,179:6885280192592909016105702945,180:7529050385066755596905390243,181:8224885491297217586690279169,182:8984579692451131019189832403,184:10701129513592802285391573549,186:12721983603365373408723614359,187:13858134718068346158881448698,189:16430717704973222293767279686,190:17882143267810657423225478808,191:19444843179433780933372307408,192:21143080750229421522423131283,193:22969779170031457650059981152,194:24955303467719867511301348656,195:27089833146829295411738093432,196:29405640317483138573784309620,199:37490250599912052644295292965,204:55771752236287692825347749401,205:60299799383535395824222258941,256:2109304523685790742345663363739}
U_BLS=-0xd201000000010000;LIM60=1<<60
def _norm_ball(re,im,err,sh):
 mx=max(abs(re),abs(im),err)
 if mx==0:return 0,0,0,sh
 bl=mx.bit_length()
 if bl>=60:
  rsh=bl-59;re2=re>>rsh if re>=0 else-((-re)>>rsh);im2=im>>rsh if im>=0 else-((-im)>>rsh);err2=((err+(1<<rsh)-1)>>rsh)+2
  if err2>=LIM60:re2=re2>>1 if re2>=0 else-((-re2)>>1);im2=im2>>1 if im2>=0 else-((-im2)>>1);err2=((err2+1)>>1)+2;rsh+=1
  return re2,im2,err2,sh+rsh
 lsh=60-bl;return re<<lsh,im<<lsh,err<<lsh,sh-lsh
def bmul_6(a,b):x0,x1,x2,s1=a;x3,x4,x5,s2=b;x8=((x0*x3)>>64)-((x1*x4)>>64);x10=((x0*x4)>>64)+((x1*x3)>>64);x12=abs(x0)+abs(x1);x13=abs(x3)+abs(x4);x14=((x12*x5)>>64)+((x13*x2)>>64)+((x2*x5)>>64)+6;return _norm_ball(x8,x10,x14,s1+s2+64)
def badd(a,b):
 x0,x1,x2,s1=a;x3,x4,x5,s2=b
 if x0==0 and x1==0 and x2==0:return b
 if x3==0 and x4==0 and x5==0:return a
 if s1<s2:x0,x1,x2,s1,x3,x4,x5,s2=x3,x4,x5,s2,x0,x1,x2,s1
 d=s1-s2
 if d>=120:return _norm_ball(x0,x1,x2+1,s1)
 b_re=x3>>d if x3>=0 else-((-x3)>>d);b_im=x4>>d if x4>=0 else-((-x4)>>d);b_err=((x5+(1<<d)-1)>>d)+(2 if d>0 else 0);return _norm_ball(x0+b_re,x1+b_im,x2+b_err,s1)
def bsub(a,b):return badd(a,(-b[0],-b[1],b[2],b[3]))
def _precompute_q15_balls():
 with localcontext()as ctx:
  ctx.prec=50
  def atan_dec(inv_x):
   x2=Decimal(inv_x*inv_x);term=Decimal(1)/Decimal(inv_x);s=term;k=1
   while True:
    term=-term/x2;add=term/Decimal(2*k+1)
    if abs(add)<Decimal("1e-48"):break
    s+=add;k+=1
   return s
  pi=Decimal(16)*atan_dec(5)-Decimal(4)*atan_dec(239)
  def cos_sin(theta):
   t2=theta*theta;c=Decimal(1);term=Decimal(1);k=1
   while True:
    term=-term*t2/Decimal((2*k-1)*(2*k))
    if abs(term)<Decimal("1e-48"):break
    c+=term;k+=1
   s=theta;term=theta;k=1
   while True:
    term=-term*t2/Decimal((2*k)*(2*k+1))
    if abs(term)<Decimal("1e-48"):break
    s+=term;k+=1
   return c,s
  scale=Decimal(1<<58);emb=[]
  for k in(1,2,4,7):
   pows=[]
   for j in range(15):ang=Decimal(2)*pi*Decimal((k*j)%15)/Decimal(15);cs,sn=cos_sin(ang);re=int((cs*scale).to_integral_value());im=int((sn*scale).to_integral_value());pows.append((re,im,1,-58))
   w=pows[5];wp1=badd(w,(1<<58,0,0,-58));w2=pows[10];u_ball=_norm_ball(U_BLS,0,0,0);uw2=bmul_6(u_ball,w2);emb.append((pows[:8],w,wp1,uw2))
  return emb
_EMB4=_precompute_q15_balls()
def _ball_abs_ub(b):
 re,im,err,sh=b
 if re==0 and im==0 and err==0:return 0,sh
 m2=re*re+im*im;sr=math.isqrt(m2)
 if sr*sr<m2:sr+=1
 return sr+err,sh
def _eval_lin_ball(vec8,pows):
 mx=max(abs(x)for x in vec8)
 if mx==0:return(0,0,0,0)
 re=0;im=0;err=0
 for j in range(8):
  cj=vec8[j]
  if cj:pr,pi_,pe,_=pows[j];re+=cj*pr;im+=cj*pi_;err+=abs(cj)*pe
 return _norm_ball(re,im,err,-58)
def bound_cell_int_fg(aa,bb):
 prod_f=1;sh_f=0;prod_g=1;sh_g=0
 for pows,w,wp1,uw2 in _EMB4:
  A=_eval_lin_ball(aa,pows);B=_eval_lin_ball(bb,pows);A2=bmul_6(A,A);A3=bmul_6(A2,A);B2=bmul_6(B,B);B3=bmul_6(B2,B);G=bsub(A3,bmul_6(uw2,B3));rg,sg=_ball_abs_ub(G)
  if rg==0:prod_g=0
  else:prod_g*=rg*rg;sh_g+=2*sg
  A6=bmul_6(A3,A3);B6=bmul_6(B3,B3);A9=bmul_6(A6,A3);B9=bmul_6(B6,B3);t1=bmul_6(wp1,bmul_6(A6,B3));t2=bmul_6(A3,B6);t3=bmul_6(w,B9);F=bsub(badd(badd(A9,t1),t2),t3);rf,sf=_ball_abs_ub(F)
  if rf==0:prod_f=0
  else:prod_f*=rf*rf;sh_f+=2*sf
 def _ub_bits(P,sh):
  if P==0:return-1.0,0
  bl=P.bit_length();c_int=(bl-1 if(P&(P-1))==0 else bl)+sh;f_ub=math.log2(P)+sh+1e-12;return f_ub,c_int
 nf_ub,nf_ceil=_ub_bits(prod_f,sh_f);ng_ub,ng_ceil=_ub_bits(prod_g,sh_g);return nf_ub,ng_ub,nf_ceil,ng_ceil
def bound_cell_check_and_cap(aa,bb,nf_max,ng_max,lq=0.0,side=None,hw_env=0.625,nf_floor=None,ng_floor=None):
 nf_ub,ng_ub,_,_=bound_cell_int_fg(aa,bb)
 if nf_ub<0.0 or ng_ub<0.0:return False,-1.0,-1.0,nf_ub,ng_ub
 nf_rem=(nf_ub+hw_env)-(lq if side=="f" else 0.0);ng_rem=(ng_ub+hw_env)-(lq if side=="g" else 0.0)
 if nf_rem>nf_max or ng_rem>ng_max:return False,nf_rem,ng_rem,nf_ub,ng_ub
 if(nf_floor is not None and nf_rem<nf_floor)or(ng_floor is not None and ng_rem<ng_floor):return False,nf_rem,ng_rem,nf_ub,ng_ub
 return True,nf_rem,ng_rem,nf_ub,ng_ub
def screen_special_q_basis(B_red,q,side,norms_fn):
 q2=q*q
 for row in B_red:
  nf,ng=norms_fn(row[:8],row[8:]);ns=nf if side=="f" else ng
  if ns==0 or(ns%q)!=0 or(ns%q2)==0:return False
 return True
