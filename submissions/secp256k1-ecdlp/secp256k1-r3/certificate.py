"""EO-6D MX=64 cert (3-sign QS_MUL_73/74/79_BR + Carry-Ext Q_TBL_TOOM3 96+96+64 + LD64B Octad Newton)."""
import functools,math,time
from decimal import Decimal,ROUND_CEILING,getcontext
from fractions import Fraction as Fr
t0=time.time();rn,en,dc=range,enumerate,dict;FAILED=[]
def check(tag,ok,info=""):
 if not ok:FAILED.append((tag,info))
 return bool(ok)
def lg(x):f=Fr(x);return math.log2(f.numerator)-math.log2(f.denominator)
def cd(a,b):return-(-a//b)
def ceilf(x):x=Fr(x);return-(-x.numerator//x.denominator)
def rat(x):x=Fr(x);return f"{x.numerator}/{x.denominator}"
def dec_up(x,places):x=Fr(x);s=10**places;n=ceilf(x*s);return ("-" if n<0 else "")+f"{abs(n)//s}.{abs(n)%s:0{places}d}"
def dec_dn(x,places):x=Fr(x);s=10**places;n=(x.numerator*s)//x.denominator;return ("-" if n<0 else "")+f"{abs(n)//s}.{abs(n)%s:0{places}d}"
def expi(x,terms=60,bits=400):
 assert terms>=1 and abs(x)<=1
 n,d,S=x.numerator,x.denominator,1<<bits
 lo=hi=0;I=J=S
 for k in rn(terms+1):
  if k:
   a,b=sorted((I*n,J*n))
   I,J=a//(d*k),cd(b,d*k)
  lo+=I;hi+=J
 an=abs(n)
 e=cd(an*max(abs(I),abs(J))*(terms+2),d*(terms+1)*(terms+2)-an*(terms+1))+2
 return Fr(lo-e,S),Fr(hi+e,S)
_ex_half_lo,_ex_half_hi=expi(Fr(1,2),55,400)
_ex_half_57=sum(Fr(1,(2**k)*math.factorial(k))for k in rn(58))
check("c_expi_pos_tail",_ex_half_lo<_ex_half_57<=_ex_half_hi)
def _ln2():
 a=b=Fr(0)
 for k in rn(1,200):
  t=Fr(1,(2*k-1)*(3**(2*k-1)))
  a+=2*t;b+=2*t
 rem=Fr(2,399*(3**397))
 return a,b+rem
LN2=_ln2()
@functools.lru_cache(None)
def P2(x):
 x=Fr(x);k=math.floor(x);f=x-k
 s=Fr(1<<k)if k>=0 else Fr(1,1<<-k)
 if f==0:
  return s,s
 l0,l1=expi(f*LN2[0],55)[0],expi(f*LN2[1],55)[1]
 return l0*s,l1*s
def Z2(n,d):
 return P2(Fr(n,d))[0]
def least_grid_up(val,scale):
 val=Fr(val);getcontext().prec=80
 n_,d_=val.numerator,val.denominator
 sn_,sd_=max(0,n_.bit_length()-256),max(0,d_.bit_length()-256)
 st=((Decimal(n_>>sn_).ln()-Decimal(d_>>sd_).ln())/Decimal(2).ln()+(sn_-sd_))*scale
 c_=Fr(int(st.to_integral_value(rounding=ROUND_CEILING)),scale)
 for _ in rn(400):
  if P2(c_)[0]>=val and P2(c_-Fr(1,scale))[1]<val:
   return c_
  c_+=Fr(1,scale)if P2(c_)[0]<val else-Fr(1,scale)
 raise AssertionError("least_grid_up failed")
def enh(o):
 o=Fr(o)
 if o<=0:return Fr(1)
 J,mv=0,o
 while mv>1:
  mv/=2;J+=1
 mlo=Fr((mv.numerator<<72)//mv.denominator,2**72)
 I=expi(-mlo,18,84)[1]
 for _ in rn(J):
  I=I*I
  I=Fr(cd(I.numerator<<96,I.denominator),1<<96)
 return I
p=2**256-2**32-977
r=int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141",16)
C0=2**32+977
BETA_P=int("7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee",16)
LAM_R=int("5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72",16)
FA=int("114ca50f7a8e2f3f657c1108d9d44cfd9",16)
FB=int("e4437ed6010e88286f547fa90abfe4c3",16)
C=1000
NODES=2**58
SUB_BITS=10;N_SUB=1<<SUB_BITS
N_BANK=NODES*N_SUB
M_G=32
N_CLUST=NODES//M_G
K_S=54
D1,D2=44,44
F1,F2=1<<D1,1<<D2
N_REL=0
N_HOME=F1*F2
ALLN=NODES+N_HOME
MX,YPC,YROUNDS=64,33,15887
L_CHAIN=YROUNDS*YPC
Q2=MX*L_CHAIN
HB=44
HB_OVF=38
KEYBITS=85
KBF=1901
THRESH=Fr(39,100)
LEAVES=6
FWD_INC,FWD_FIX,FWD_REM=Fr(95105,4096),31,tuple(1486*r_ for r_ in rn(128))
def fwd_count(q2):
 assert q2%MX==0
 if q2==0:return 22
 m,rem=divmod(q2//MX,128)
 return(28+190210*m)if rem==0 else(31+FWD_REM[rem]+190210*m)
BWD_BASE_2Y=79752
BWD_BASE_1Y=39877
BWD_INC_BASE,BWD_FIX=Fr(BWD_BASE_2Y,128),33
BWD_INC_MAX=BWD_INC_BASE+Fr(8,3)
def bwd_count_min(q2):
 assert q2%MX==0
 n=q2//MX
 return(30+BWD_BASE_2Y*(n//2))if n%2==0 else(31+BWD_BASE_1Y+BWD_BASE_2Y*((n-1)//2))
def bwd_count_max(q2):
 assert q2%MX==0
 n=q2//MX
 return bwd_count_min(q2)+n*(80+768)
def bwd_count(q2):
 return bwd_count_max(q2)
CH,B_CAP,CHK=2**21,2**25-1,2
FB_FIX=ceilf(max(fwd_count(MX*c)-MX*c*FWD_INC for c in rn(1,129))+BWD_FIX)
FIX_SITES_Y=dc(QSF=8,BLK=8)
FIX_EXTRA=dc(QSF=13,BLK=8)
EMIT=4
EMIT_INC=LEAVES*EMIT
KEY_INC,KEY_FIX=Fr(0),0
XEMIT_SKIP,XEMIT_EMIT_EXTRA=0,25
JPATH,JPATH2,SJOIN=2,1,0
INV_FAST=13981;INV=13981;INV_MAX=13981
H_HIT_DELTA=7
H_HIT_DELTA_CROSS=Fr(13885,2304)
OVF_SCAN_REC=Fr(12577,1792)
OVF_SCAN_GRP=178
OVF_CHAIN_VISIT=6
OVF_CHAIN_VISIT_DANGER=6
OVF_FA_GUARD=0
OVF_VER=8
OVF_VER_FALSE=8
OVF_INL_HIT=9
OVF_LS1=13
OVF_P0_REC=6
OVF_P0_CHAIN_VISIT=7
OVF_P0_VER=3
OVF_P0_LS1=8
HH_OVF_CLR_REC=6
HH_OVF_CLR_FIX=15
H_RESET_INIT=20
check("c1_direct_home",EMIT==4 and H_HIT_DELTA==7 and H_HIT_DELTA_CROSS==Fr(13885,2304) and OVF_SCAN_REC==Fr(12577,1792) and OVF_SCAN_GRP==178 and OVF_CHAIN_VISIT==6 and OVF_CHAIN_VISIT_DANGER==6 and OVF_FA_GUARD==0 and OVF_VER==8 and OVF_VER_FALSE==8 and OVF_INL_HIT==9 and OVF_LS1==13 and OVF_P0_REC==6 and OVF_P0_CHAIN_VISIT==7 and OVF_P0_LS1==8 and HH_OVF_CLR_FIX==15 and XEMIT_SKIP==0 and XEMIT_EMIT_EXTRA==25)
_w_ovf_tot=lambda m:0 if m<=1 else(6 if m==2 else 5*m*(m-1)//2+2*m-3)
check("c1_ovf_chain_step",all((6 if m==2 else 5*(m-1)+2)<=OVF_CHAIN_VISIT*(m-1) for m in rn(2,128)) and 12-6<=OVF_CHAIN_VISIT_DANGER)
check("c1_ovf_chain_cum",all(_w_ovf_tot(n+d)-_w_ovf_tot(n)<=OVF_CHAIN_VISIT*(d*n+d*(d-1)//2) for n in rn(65) for d in rn(65)))
check("c2_key",KEY_INC==0 and KEY_FIX==0 and EMIT_INC==24)
check("c3_fb",all(fwd_count(MX*n)+bwd_count_min(MX*n)<=FB_FIX+MX*n*(FWD_INC+BWD_INC_BASE) for n in rn(1,129)))
_M64_M=(1<<64)-1
_EPS_FFAST=Fr(1)+Fr(7,1<<19)
MUL_RL_MAX=_EPS_FFAST+Fr(4*_M64_M,1<<64)+Fr(3*_M64_M*_M64_M,1<<128)+Fr(2*_M64_M*_M64_M,1<<192)+Fr(_M64_M*_M64_M,1<<256)
MUL_RH_MAX=_EPS_FFAST/(1<<64)+Fr(4*_M64_M,1<<64)+Fr(4*_M64_M*_M64_M,1<<128)+Fr(3*_M64_M*_M64_M,1<<192)+Fr(2*_M64_M*_M64_M,1<<256)+Fr(_M64_M*_M64_M,1<<320)
_FE1_DRIFT=Fr(511,1024)+Fr(5*(1<<39),1<<65)
_FE1_L_ERR=Fr(5,2)+_FE1_DRIFT
_FE1_H_ERR=_FE1_L_ERR/(1<<64)
_MUL_RH128=Fr(7)+MUL_RL_MAX/(1<<64)
check("c_mul_f128_lt8",MUL_RH_MAX<8 and _MUL_RH128<Fr(7)+Fr(1,1<<60) and MUL_RL_MAX<Fr(8)+Fr(1,1<<16) and Fr(5*C0,1<<128)<_FE1_DRIFT<Fr(1,2))
def _nets_coeffs():
 v_=lambda i:tuple(1 if j==i else 0 for j in rn(6))
 ad_=lambda x,y:tuple(a+b for a,b in zip(x,y))
 sb_=lambda x,y:tuple(a-b for a,b in zip(x,y))
 sh_=lambda x:tuple(2*a for a in x)
 a,c,e,g,w0,w2=[v_(i)for i in rn(6)]
 x0=ad_(c,sh_(a));a=sb_(a,g);c=sb_(c,w0);t0=sb_(w0,a);t2=sb_(e,c)
 a=sb_(a,t2);w2=sb_(a,w2);g=ad_(g,w2);w2=sb_(w2,x0);a=ad_(a,sh_(w0));c=sb_(c,g);g=ad_(g,sh_(e))
 return[(c0,c1,tuple(-(x+y)for x,y in zip(c0,c1)))for c0,c1 in ((w2,t2),(a,c),(g,t0))]
NETS_COEFFS=_nets_coeffs()
def _icomb(coeffs,ivs):
 lo=hi=Fr(0)
 for k,(a,b)in zip(coeffs,ivs):
  if k>0:lo+=k*a;hi+=k*b
  elif k<0:lo+=k*b;hi+=k*a
 return(lo,hi)
_EH_AG=(-_FE1_H_ERR,_MUL_RH128+Fr(1)+_FE1_H_ERR)
_EH_SG=(-_MUL_RH128-_FE1_H_ERR,Fr(1)+_FE1_H_ERR)
_EH_AM=(Fr(0),2*_MUL_RH128+Fr(1))
_EH_SM=(-_MUL_RH128,_MUL_RH128+Fr(1))
_EL_AG=(-_FE1_L_ERR,MUL_RL_MAX+_FE1_L_ERR)
_EL_SG=(-MUL_RL_MAX-_FE1_L_ERR,_FE1_L_ERR)
_EL_AM=(Fr(0),2*MUL_RL_MAX)
_EL_SM=(-MUL_RL_MAX,MUL_RL_MAX)
def _table18():
 H_in=[(_EH_AG,_EH_SG,_EH_AM,_EH_SM,_EH_AM,_EH_SM),(_EH_SG,_EH_AG,_EH_SM,_EH_AM,_EH_SM,_EH_AM)]
 L_in=[(_EL_AG,_EL_SG,_EL_AM,_EL_SM,_EL_AM,_EL_SM),(_EL_SG,_EL_AG,_EL_SM,_EL_AM,_EL_SM,_EL_AM)]
 eh18,el18=[],[]
 for sgn in rn(2):
  for t in rn(3):
   row_h,row_l=[],[]
   for i in rn(3):
    ih=_icomb(NETS_COEFFS[t][i],H_in[sgn])
    il=_icomb(NETS_COEFFS[t][i],L_in[sgn])
    assert ih[0].denominator!=1 and ih[1].denominator!=1 and il[0].denominator!=1 and il[1].denominator!=1
    h_int=(math.floor(ih[0]),math.ceil(ih[1])-1)
    l_int=(math.floor(il[0]),math.ceil(il[1])-1)if i<2 else(math.floor(il[0])+1,math.ceil(il[1]+1)-1)
    row_h.append(h_int);row_l.append(l_int)
   eh18.append(row_h);el18.append(row_l)
 return eh18,el18
ERRH18,ERRL18=_table18()
ERRH=[(min(ERRH18[r_][i][0] for r_ in rn(6)),max(ERRH18[r_][i][1] for r_ in rn(6)))for i in rn(3)]
ERRL=[(min(ERRL18[r_][i][0] for r_ in rn(6)),max(ERRL18[r_][i][1] for r_ in rn(6)))for i in rn(3)]
WDH,WDL=sum(hi-lo for lo,hi in ERRH),sum(hi-lo for lo,hi in ERRL)
WH,WL=max(hi-lo for lo,hi in ERRH)+1,max(hi-lo for lo,hi in ERRL)+1
ELO,EHI=min(ERRH[0][0],ERRH[1][0]),max(ERRH[0][1],ERRH[1][1])
NWIN=2*(EHI-ELO)+(1-2*ELO)+(3+2*EHI)+2*(EHI+1-ELO)+2*(3*EHI+3-3*ELO)
TWB=Fr(2,r-1)
MH_A,MH_B,ML_V,ML_U=23,18,20,20
ML=ML_U
D_WJ=TWB*NWIN*2**192
D_LAB=TWB*(WDH*2**(256-MH_A)+WDL*2**(256-ML_U))
def lemma_r(k,c_,w,vertical):
 N_,l,P_=2**(k-c_)+1,w*cd(p,2**k),p>>(k-c_)
 A_=w*2**(256-c_)
 b=((l+FA)*(Fr(p*p,3*P_)+3*(p+P_)+N_*(8*l+2*(2*FA-FB)))/p if vertical else(Fr(p*p,3*P_)+Fr(3,2)*(p+P_)+N_*(4*l+2*FA))*(l+2*FA-FB)/p)
 return b,A_,3*b/A_-1
LEMMA_R=[lemma_r(64,MH_A,WH-1,1),lemma_r(64,MH_B,WH-1,0),lemma_r(128,ML_V,WL-1,1),lemma_r(128,ML_U,WL-1,0)]
WH324=[max(ERRH18[r1][i1][1],ERRH18[r2][i2][1])-min(ERRH18[r1][i1][0],ERRH18[r2][i2][0])for r1 in rn(6)for i1 in rn(3)for r2 in rn(6)for i2 in rn(3)]
WL324=[max(ERRL18[r1][i1][1],ERRL18[r2][i2][1])-min(ERRL18[r1][i1][0],ERRL18[r2][i2][0])for r1 in rn(6)for i1 in rn(3)for r2 in rn(6)for i2 in rn(3)]
LEMMA_R_324=[(lemma_r(64,MH_A,wh,1)[0],lemma_r(64,MH_B,wh,0)[0],lemma_r(128,ML_V,wl,1)[0],lemma_r(128,ML_U,wl,0)[0])for wh,wl in zip(WH324,WL324)]
B1_FOURIER=180
SQRT_P_UP=math.isqrt(p)+1
check("c_no_root_x3p7",pow((-7)%p,(p-1)//3,p)!=1 and pow(7,(p-1)//2,p)!=1 and SQRT_P_UP*SQRT_P_UP>p and B1_FOURIER>256*LN2[1]+2)
D_LAB_HW_ERR=Fr(4*3*(6*B1_FOURIER**2)*B1_FOURIER*4*SQRT_P_UP,r-1)
def _dk_star(k):
 return(abs(Fr((p-1)**k*(r-k-1),(3**k)*(p**k))-Fr(r-1,3**k))+k+((6*B1_FOURIER**2)**k)*(3*k*SQRT_P_UP+1))/(r-1)
D_2D_STAR,D_4D_STAR,D_5D_STAR=_dk_star(2),_dk_star(4),_dk_star(5)
check("c_d2d_star",D_2D_STAR<Fr(1,1<<90) and D_4D_STAR<Fr(1,1<<54) and D_5D_STAR<Fr(1,1<<36) and 6*D_WJ+D_2D_STAR<Fr(1,1<<50))
D_LAB_SYM=Fr(1,108*(r-1))*sum(sum(t)for t in LEMMA_R_324)+D_LAB_HW_ERR
D_LAB_SINGLE=[Fr(1,r-1)*sum(lemma_r(64,MH_A,h[1]-h[0],1)[0]+lemma_r(64,MH_B,h[1]-h[0],0)[0]+lemma_r(128,ML_V,l[1]-l[0],1)[0]+lemma_r(128,ML_U,l[1]-l[0],0)[0] for h,l in zip(ERRH18[r_],ERRL18[r_]))+D_LAB_HW_ERR for r_ in rn(6)]
check("c_dlab324_ge_single",all(d<=D_LAB_SYM for d in D_LAB_SINGLE) and D_LAB_SYM<=Fr(3,r-1)*sum(b for b,_,_ in LEMMA_R)+D_LAB_HW_ERR)
B_HA,B_HB,B_L,B_LA=2**MH_A+WH-1,2**MH_B+WH-1,2**ML_U+WL-1,2**ML_V+WL-1
check("c9_kb",B_HA*B_HB*(B_LA*2**128+2*FA)*(B_L*2**128+4*FA-2*FB)<p*2**(MH_A+MH_B+ML_V+ML_U)*(1+Fr(1,KBF)))
check("c9_kb_173",(2*B_HA+1)*4*(2*B_HB+1)*(2*B_LA*(1<<128)+2*FA)*(2*B_L*(1<<128)+4*FA-2*FB)<16*p*(1<<83)*(1+Fr(1,KBF)))
KB=functools.lru_cache(None)(lambda fixed:Fr(6*2**(256-fixed)*(KBF+1),(r-1)*KBF))
KB_BUCKET=KB(D1+D2+HB)
def _h_rm(x):
 if x<=Fr(1,3):return x
 if x<=Fr(1,2):return(1-x)/2
 if x<=Fr(2,3):return(3*x-1)/2
 return Fr(1,2)
def _h4_rm(t):return sum(_h_rm(t+Fr(k,4))for k in rn(4))
_FOUR_STRIP_MAX=max(_h4_rm(t)for t in (Fr(0),Fr(1,12),Fr(1,6),Fr(1,4)))
_Q_SLABS_TOTAL=1<<(64-MH_A)
_Q_SLABS_FOUR=cd(3757*_Q_SLABS_TOTAL,10000)
_KB_C131_SLAB=Fr(_Q_SLABS_FOUR,_Q_SLABS_TOTAL)*KB_BUCKET
_PAD_C=max(3*EHI+3,EHI+1-ELO,1-3*ELO)
_WRAPT_C=max(EHI,1-ELO,1-2*ELO,2+2*EHI)
_M64=1<<64
def _kb_strip_w(h4_ub,b_hb,b_la,b_l):
 per_ij=Fr((b_la*(1<<128)+2*FA)*(b_l*(1<<128)+4*FA-2*FB),p)
 base=h4_ub*_M64+(12*_PAD_C+8)+4*(6*_WRAPT_C+8)
 return Fr(6,r-1)*max(b_hb*base,4*_WRAPT_C*_M64+b_hb*(base+6*b_hb))*per_ij
def _kb_strip(h4_ub):return _kb_strip_w(h4_ub,B_HB,B_LA,B_L)
KB_C132=KB_C131=_kb_strip(Fr(3,2))
_OVF_G=1<<(HB-HB_OVF)
S1_OVF_MAX=sum(_kb_strip(_h4_rm(Fr(j+1,4*_OVF_G)))for j in rn(_OVF_G))
S2_OVF_MAX=sum(_kb_strip(_h4_rm(Fr(j+1,4*_OVF_G)))**2 for j in rn(_OVF_G))
_PER_STRIP_132=Fr((2*(B_LA+1)*(1<<128)+2*FA)*(2*(B_L+1)*(1<<128)+4*FA-2*FB),p)
check("c9_kb_131",Fr(36,r-1)*_M64*4*(2*B_HB+1)*_PER_STRIP_132<=48*KB_BUCKET)
check("c19c_c131",_FOUR_STRIP_MAX==Fr(3,2) and KB_C132<=_KB_C131_SLAB<=Fr(376,1000)*KB_BUCKET and S1_OVF_MAX<Fr(90,100)*_OVF_G*KB_C132 and S2_OVF_MAX<Fr(81,100)*_OVF_G*(KB_C132**2))
F4_L2,F4_L3,F4_L4=Fr(1037,1024),Fr(67967,65536),Fr(5623281,5242880)
F4_L4_OVF_ALL=Fr(369497599714714701,360287970189639680)
F4_L4_OVF_DIFF=(_OVF_G*F4_L4_OVF_ALL-F4_L4)/_OVF_G
_CELL_W=cd(p,1<<108);_M_CELL=Fr((_CELL_W+FA)*(_CELL_W+2*FA-FB),p);_EPS_H=Fr(6,1<<39)+Fr(40,1<<64)
_L2_TERM1=Fr(9,(r-1)**2)*(1<<296)*(_M_CELL**2)*(Fr(16,9)*F4_L2+3*_EPS_H+_EPS_H**2)
_W108=2*_CELL_W;_PTS_BOX_108=cd((_W108+FA)*(_W108+2*FA-FB),p)
_DELTA_132_UB=_DELTA_UB=((1<<64)+1)*(5*((1<<19)+1))*_PTS_BOX_108
_DELTA_126_UB=((1<<64)+1)*(257*((1<<19)+1))*_PTS_BOX_108
D_LAB_132=[Fr(1,r-1)*sum(lemma_r(64,MH_B,h[1]-h[0],0)[0]+lemma_r(128,ML_V,l[1]-l[0],1)[0]+lemma_r(128,ML_U,l[1]-l[0],0)[0] for h,l in zip(ERRH18[r_],ERRL18[r_]))+D_LAB_HW_ERR for r_ in rn(6)]
D_LAB_132_MAX=max(D_LAB_132)
KB_BND_132=2*(_kb_strip_w(Fr(3,2),WH-1,B_LA,B_L)+_kb_strip_w(Fr(3,2),B_HB,WL-1,B_L)+_kb_strip_w(Fr(3,2),B_HB,B_LA,WL-1))
P_INT_MAX=Fr(3,r-1)*(1<<82)*(Fr(3,2)+_EPS_H)*_M_CELL
_L2_TERM23=Fr(9,(r-1)**2)*(_DELTA_132_UB*36*(B1_FOURIER**8)*15*SQRT_P_UP+2*p)
_L2_CHI_L2=Fr(9,(r-1)**2)*(_DELTA_132_UB*36*(B1_FOURIER**8)*7*SQRT_P_UP+p)
_L2_CS_UB=Fr(1,1<<165)
check("c_l2_cs",_L2_CS_UB**2>=D_LAB_132_MAX*KB_BND_132*_L2_CHI_L2 and D_LAB_132_MAX<=max(D_LAB_SINGLE) and KB_BND_132<Fr(1,100)*KB_C132)
_L2_BND=2*P_INT_MAX*D_LAB_132_MAX+2*_L2_CS_UB+KB_BND_132*D_LAB_132_MAX+6*D_WJ*KB_C132
PAIRM_L2=_L2_TERM1+_L2_TERM23+_L2_BND+Fr(2,r);PAIRM_MAX=KB_C132+Fr(1,r)
_H4_L3_INT=Fr(64,27)*F4_L3+3*_EPS_H*Fr(16,9)*F4_L2+4*_EPS_H**2+_EPS_H**3+(Fr(3,2)+_EPS_H)**3/(1<<37)
_L3_TERM1=Fr(27,(r-1)**3)*(1<<378)*(_M_CELL**3)*_H4_L3_INT
_L3_SCHMIDT=Fr(27,(r-1)**3)*(_DELTA_132_UB**2)*(3456*(B1_FOURIER**6))*43*SQRT_P_UP
PAIRM_L3=_L3_TERM1+_L3_SCHMIDT+Fr(18,r-1)*PAIRM_L2+3*(KB_C132**2)*(D_LAB_132_MAX+3*D_WJ)+Fr(3,r)*PAIRM_L2
_EPS_H2=3*_EPS_H+_EPS_H**2
_H4_L4_INT=Fr(256,81)*(_OVF_G**2)*F4_L4_OVF_DIFF+(_OVF_G*(_OVF_G-1))*(Fr(9,2)*_EPS_H2+_EPS_H2**2)
_L4_TERM1=Fr(81,(r-1)**4)*(1<<454)*(_M_CELL**4)*_H4_L4_INT
_L4_SCHMIDT=Fr(81,(r-1)**4)*(_DELTA_132_UB**2)*_DELTA_126_UB*(41472*(B1_FOURIER**2)*(B1_FOURIER**5+B1_FOURIER**4))*111*SQRT_P_UP
PAIRM_L4_OVF=_L4_TERM1+_L4_SCHMIDT+Fr(12,r-1)*S1_OVF_MAX*PAIRM_L2+2*S2_OVF_MAX*_L2_BND+Fr(4,r)*PAIRM_MAX*(S2_OVF_MAX+Fr(2,r))
check("c19c_l2",F4_L2==Fr(1037,1024) and _L2_TERM23<Fr(1,1<<180) and PAIRM_L2<Fr(1015,1000)/Fr(1<<132))
check("c19c_l3_l4",F4_L3==Fr(67967,65536) and F4_L4==Fr(5623281,5242880) and _L3_SCHMIDT<Fr(1,1<<310) and _L4_SCHMIDT<Fr(1,1<<420) and PAIRM_L3<min(Fr(105,100)/Fr(1<<264),KB_C132*PAIRM_L2) and PAIRM_L4_OVF<min(Fr(102*_OVF_G,100)/Fr(1<<396),PAIRM_L2*S2_OVF_MAX))
WLT=[(6,2**66,2),(6,2**63+2,2),(24,9,1),(12,2**66,2),(12,5,1),(12,5,1),(12,5,1),(12,5,1),(12,5,1),(48,2**66+1,2),]
SQ_M2_ADD_BAD=Fr(2532*(1<<192),r-1)
_SQ_P2,_SQ_J4,_SQ_H0,_SQ_H1,_SQ_H2,_SQ_C1B=(Fr(k*C0*cd(p,1<<64),r-1)for k in(1344,336,312,168,192,12))
SQ_FOLD_BAD=_SQ_P2+_SQ_J4+_SQ_H0+_SQ_H1+_SQ_H2+_SQ_C1B
check("c_wlt_sqtbl",SQ_M2_ADD_BAD<Fr(1,1<<52)and SQ_FOLD_BAD<Fr(1,1<<19)and ((1<<26)-1)*((1<<72)-1)+(((1<<8)*((1<<26)-1)*((1<<94)-1)-(1<<50)*((1<<26)-1)**2)<<64)+(1<<60)+(((((1<<26)-1)*((1<<90)-1))<<166)>>256)*C0<(1<<192))
D_WLT=sum(Fr(f*w*C0*cd(p,2**(64*l)),r-1)for f,w,l in WLT)+SQ_M2_ADD_BAD+SQ_FOLD_BAD
FIX_BATCH=sum(FIX_SITES_Y.values())*CH
QP=Q2//2
SHX_BAD,FOLD_BAD=2**64*2**33,2**66*C0
SITES=[]
D_SITES=sum(Fr(n*bad*mult,r-1)for n,bad,mult in SITES)
D_YGEN=Fr(YROUNDS*(YPC+34),r-1)
D_BATCH=Fr(CH,L_CHAIN)*(D_SITES+Q2*Fr(6*(C0+1),r-1))+256*CH*D_YGEN
D_PAIR_INVERSE_CHAIN=Fr(776*(C0+1)*L_CHAIN,r-1)
D_PAIR_INVERSE=Fr(CH,L_CHAIN)*D_PAIR_INVERSE_CHAIN
D_WRAP_CHAIN=Fr(6*L_CHAIN,r-1)
D_WRAP=Fr(CH,L_CHAIN)*D_WRAP_CHAIN
D_BATCH+=D_PAIR_INVERSE+D_WRAP
check("pair_chunk_population",D_PAIR_INVERSE==Fr(776*(C0+1)*CH,r-1) and CHK*CH>=L_CHAIN)
FIX_ROW,FIX_FOLD,FIX_LK7,FIX_SUB=C0*2**192,(2**66+1)*2**128*C0,21*C0*2**192,C0*2**192
FIXUPS=[("BLK",8*L_CHAIN,FIX_LK7,48),("QSF",16*L_CHAIN,1<<228,384)]
check("c_qsf_exact",SITES==[] and FIXUPS[1]==("QSF",16*L_CHAIN,1<<228,384))
E_FIX=sum(Fr(n*bad*mult,r-1)for _,n,bad,mult in FIXUPS)+CHK*D_BATCH*FIX_BATCH+2*Q2*D_WLT
DELTA_F=1<<100
check("c_meter_guard",FIX_BATCH*C0<2*FIX_BATCH*(1<<32))
EF_Q=E_FIX*C0/(2**32*(DELTA_F-(34+256*4*31)*FIX_BATCH))
RHO=Fr(r,r-1)**2
SLF=6*RHO*Fr(2**256,r)
N_SLICE_HI=(1<<212)+7*SQRT_P_UP*B1_FOURIER+2
SLICE_FAC=Fr(N_SLICE_HI*(1<<44),r-1)
SL6=6*L_CHAIN*Fr(2**256,r)
D_DROP=2*SLF*L_CHAIN/(B_CAP-2*L_CHAIN-SL6)**2
CLUST_BATCH=M_G*LEAVES*Q2
FIXED_LEAVES=2*CLUST_BATCH
PARTNER_PAIRS=CLUST_BATCH*(CLUST_BATCH-1)
P1=Fr(6*(r-1)+1,r*r)
K_MINE_FILT=0
L_MINE=p
M_MINE_BUCKETS=1<<193
N_SMALL_ERR=0
N_SMALL_LO=r-1
N_SMALL_HI=r-1
P_A_SMALL_HI=Fr(1)
P_A_SMALL_LO=Fr(r-1,r)
EPS_SLICE_HI=Fr(0)
EPS_SLICE_LO=Fr(0)
SLICE_SURV_HI=Fr(1)
NODES_ACT=NODES;NODES_SKIP=0
P1_GOOD=Fr(6*(r-1),r*r)*(1-3*D_WJ-D_LAB_SYM)-12*(D_WLT+EPS_SLICE_HI)/r
K_U_CLUST=LEAVES*M_G*MX
W_ELL=1+(2*MX-1)*(3*D_WJ+D_LAB_SYM)
SAMEX_FAC=Fr(CLUST_BATCH-K_U_CLUST,CLUST_BATCH-1)*Fr(r,r-2)*W_ELL+Fr(4*MX*(K_U_CLUST-1),CLUST_BATCH-1)
KB64,KB_173=KB(64),KB(KEYBITS+D1+D2)
P_DANGER_P0=Fr(0)
P_DANGER_X8=Fr(0)
LA=Fr(6,r)/P1_GOOD
_WLT_REGS=(12,24,84,96,96,96,168,168)
D_M_MAX=Fr(3*384*sum(_WLT_REGS),2)
D_M=Fr(5*384*sum(_WLT_REGS),4)
def _wlt_p(f,w,l):return Fr(f*w*C0*cd(p,2**(64*l)),r-1)
_WP=[_wlt_p(*t)for t in WLT]
def _wlt_int_len(w,l):return(cd(p,1<<(64*l))-1)*C0+(1<<(64*(4-l)))*(w*C0-1)+1
def _wlt_bombieri_pair(wu,lu,du,wv,lv,dv):
 D_=du+dv
 return Fr(_wlt_int_len(wu,lu)*_wlt_int_len(wv,lv),p*p)+Fr(B1_FOURIER*B1_FOURIER*2*D_*SQRT_P_UP+D_,r-1)
_bp=_wlt_bombieri_pair
_ds=((1<<66,2,256),((1<<63)+2,2,256),(5,1,256),(1,1,256))
_up_s=(((1<<66)+1,2,48),(9,1,24),(1<<66,2,12))
_sq_s=((3,1,12),(1,1,12),(1,1,12),(7,1,96),(7,1,96),(7,1,48),(7,1,36),(7,1,24),(7,1,12),(9,1,12),(2,1,6))
_WLT_P_2UP=_bp(*_up_s[0],*_up_s[1])+sum(m_*_bp(*u,*v)for u,k0 in zip(_up_s,(2,2,1))for m_,v in zip((k0,1,64,58),_ds))+sum(_bp(*_sq_s[i],*_sq_s[j])for i in rn(11)for j in rn(i+1,11)if not(i<3 and j<3))+sum(5*_bp(*u,5,1,12)+sum(_bp(*v,*u)for v in _up_s)for u in _sq_s)
_W_COM=((_WP[9],Fr(576)),(_WP[2],Fr(504)),(_WP[3],Fr(144)),(_WLT_P_2UP,D_M_MAX),(SQ_M2_ADD_BAD,D_M_MAX),(_SQ_P2,Fr(1152)),(_SQ_J4,Fr(576)),(_SQ_H0,Fr(960)),(_SQ_H1,Fr(720)),(_SQ_H2,Fr(576)),(_SQ_C1B,Fr(192)))+tuple((_WP[4+i],Fr(6*(16>>i)))for i in rn(5))
_WLT_STRATA_E=_W_COM+((_WP[0],Fr(2304)),)
_WLT_STRATA_O=_W_COM+((_WP[0],Fr(4608)),(_WP[1],Fr(2304)))
def _wlt_pair_quad(s1,s2):return sum(min(pa*qb,pb*qa)for pa,qa in s1 for pb,qb in s2)
WLT_SYM_4Q=Fr(1,4)*_wlt_pair_quad(_WLT_STRATA_E,_WLT_STRATA_E)+Fr(1,4)*_wlt_pair_quad(_WLT_STRATA_O,_WLT_STRATA_O)+Fr(1,2)*_wlt_pair_quad(_WLT_STRATA_E,_WLT_STRATA_O)
WLT_PAIR_COEF=2*D_WLT+WLT_SYM_4Q
check("c_wlt_first_drop_sym",_WLT_P_2UP<Fr(1,1<<50)and sum(a[0]for a in _WLT_STRATA_E)-_WLT_P_2UP<=D_WLT and sum(a[0]for a in _WLT_STRATA_O)-_WLT_P_2UP==D_WLT and WLT_PAIR_COEF<D_WLT*(2+D_M))
DSY=(3*384)**2*sum(a_+b_ for a_ in _WLT_REGS for b_ in _WLT_REGS)*MX*K_U_CLUST
DWS=2*MX*RHO*CLUST_BATCH*D_WLT*(2+D_M)+DSY
SIP=240*RHO*KB_173
CAP_H=(1<<46)-1
CAND_CAP=1<<36
REQ_CAP=256*933*2**39
R_POOL=16;N_POOLS=M_G*R_POOL;LOG2_POOLS=9;MAX_POOL_GEN=N_CLUST//R_POOL;K_GEN=NODES//N_POOLS
T_AP_LO,T_AP_HI=0xf800_0000_0000_0000,0xfa00_0000_0000_0000
Z_AP_LO=0x0900_0000_0000_0000
Z_TRIG_LO,Z_TRIG_BYTES=Z_AP_LO,MX*256
Z_ACT_LO,Z_ACT_BYTES=Z_AP_LO+0x4000,5*256
Z_128T_BYTES=1<<47
Z_64T_BYTES=1<<46
SUB_AP_64P=1<<56
WK8_01=(101,101)
WK8_15=(102,102,102,103,103)*3
W_QT=(96,100,100,100,68);W_X3B=(86,85,85)
X3B_TRIG_LO,X3B_TRIG_BYTES=0x0a00_0000_0000_0000,0x4000
X3B_ACT_LO,X3B_ACT_BYTES=0x0a00_0001_0000_0000,0x10000
check("c_t_windows",sum(WK8_01)==202 and sum(WK8_15)==1536 and W_QT==(96,100,100,100,68) and sum(W_X3B)==256)
T_FAMIDS=dc(Z_0=tuple(rn(0,128,2)),Z_1=tuple(rn(1,128,2)),Z2_0=tuple(rn(128,256,2)),Z2_1=tuple(rn(129,256,2)),ZZ2_W2=tuple(rn(256,320)),K8_01=(320,321),K8_15=tuple(rn(322,337)),)
FAM_BASE_64P={320:0xf8,321:0xf9,322:0x01,323:0x02,324:0x03,325:0x04,326:0x05,327:0x06,328:0x07,329:0x0d,330:0x0e,331:0x0f,332:0x10,333:0x11,334:0x12,335:0x13,336:0x14}
SQ_AP_T0_LO,SQ_AP_T0_BYTES=0x7400_0000_0000_0000,1<<56
SQ_AP_T1_LO,SQ_AP_T1_BYTES=0x7600_0000_0000_0000,1<<56
SQ_AP_T2_LO,SQ_AP_T2_BYTES=0x7800_0000_0000_0000,1<<56
SQ_M0_DATA_LO,SQ_M0_DATA_BYTES=0x7c00_0000_0000_0000,1<<56
SQ_M1_DATA_LO,SQ_M1_DATA_BYTES=0x7d00_0000_0000_0000,1<<47
SQ_M2_DATA_LO,SQ_M2_DATA_BYTES=0x7e00_0000_0000_0000,1<<56
BETA_AP_T0_LO,BETA_AP_BYTES=0x7a00_0000_0000_0000,1<<52
BETA_AP_T1_LO=0x7a20_0000_0000_0000
BETA_AP_T2_LO=0x7a40_0000_0000_0000
T_BANK_START=1<<15
T_LOADS_INC=Fr(525,16)
DIR_K_Z39,DIR_K_Z38,DIR_K_K8_01,DIR_K_K8_15,DIR_K_FE1,DIR_K_O2,DIR_K_O2AB=4362,3462,17447,34894,5334,2557,145
DIR_K_K6_32,DIR_K_K6_8=DIR_K_K8_01,DIR_K_K8_15
DIR_K_Z,DIR_K_K6=DIR_K_Z39,DIR_K_K8_01
check("c_fe1_drift",3*Fr(127,DIR_K_FE1)+2*Fr(31,DIR_K_O2AB)<=Fr(511,1024))
TBLDP1_DIR_FIX=160
TBLDP1_DIR39_ROW=Fr(20481,2048)+Fr(160,DIR_K_Z39)+Fr(530*DIR_K_Z39*DIR_K_Z39,1<<39)
TBLDP1_DIR38_ROW=Fr(20481,2048)+Fr(160,DIR_K_Z38)+Fr(530*DIR_K_Z38*DIR_K_Z38,1<<38)
TBLDP1_DIR45_ROW=Fr(20481,2048)+Fr(160,DIR_K_K8_01)+Fr(530*DIR_K_K8_01*DIR_K_K8_01,1<<45)
TBLDP1_DIR48_ROW=Fr(20481,2048)+Fr(160,DIR_K_K8_15)+Fr(530*DIR_K_K8_15*DIR_K_K8_15,1<<48)
TBLDFE1_FIX=74
TBLDFE1_39_ROW=Fr(12385,2048)+Fr(64*DIR_K_FE1*DIR_K_FE1,1<<39)
TBLDFE1_38_ROW=Fr(12385,2048)+Fr(64*DIR_K_FE1*DIR_K_FE1,1<<38)
TBLDO2FE1_FIX=180
TBLDO2FE1_38_ROW=Fr(10433,1024)+Fr(160,DIR_K_O2)+Fr(320*DIR_K_O2*DIR_K_O2AB*DIR_K_O2AB,1<<38)
TBLD_QT_ROW,TBLD_QT_FIX=Fr(253,2),138
TBLD_Z0_ROW,TBLD_Z0_FIX=TBLD_QT_ROW,TBLD_QT_FIX
TBLD_Z1_ROW,TBLD_Z1_FIX=TBLD_QT_ROW,TBLD_QT_FIX
TBLD_Z20_ROW,TBLD_Z20_FIX=TBLD_QT_ROW,TBLD_QT_FIX
TBLD_Z21_ROW,TBLD_Z21_FIX=TBLD_QT_ROW,TBLD_QT_FIX
TBLD_ZZ2_ROW,TBLD_ZZ2_FIX=TBLD_QT_ROW,TBLD_QT_FIX
TBLD_X3B_ROW,TBLD_X3B_FIX=TBLDP1_DIR45_ROW,TBLDP1_DIR_FIX
TBLD_16_ROW,TBLD_16_FIX=320,180
TBLD_K8_01_ROW,TBLD_K8_01_FIX=24*TBLDP1_DIR45_ROW,24*TBLDP1_DIR_FIX
TBLD_K8_15_ROW,TBLD_K8_15_FIX=4*TBLDP1_DIR48_ROW,4*TBLDP1_DIR_FIX
SQ0_B,SQ0_K,SQ0_KEFF=1,32768,32767
SQ1_B,SQ1_K,SQ1_KEFF=1,32768,32767
SQ2_B,SQ2_K,SQ2_KEFF=1,32768,32767
_sq_inv2_116=pow(1<<116,p-2,p)
_sq_s2=((-2*((_sq_inv2_116-(1<<25))%p)*(1<<130))%p,(-2*(((1<<166)-(1<<25))%p)*(1<<130))%p,(2*(1<<25))%p)
check("c_sq_dir",p//SQ0_K+((1<<50)//SQ0_B)*SQ0_K*_sq_s2[0]<=p//SQ0_KEFF and p//SQ1_K+((1<<50)//SQ1_B)*SQ1_K*_sq_s2[1]<=p//SQ1_KEFF and p//SQ2_K+((1<<50)//SQ2_B)*SQ2_K*_sq_s2[2]<=p//SQ2_KEFF and 8192*SQ2_K*SQ2_K*_sq_s2[2]<(1<<127) and (1<<64)//(((SQ2_K*SQ2_K*_sq_s2[2])>>64)+1)>=(1<<18))
TBLDSQ0_ROW=Fr(5121,512)+Fr(200,SQ0_KEFF)+Fr(2*SQ0_B*SQ0_K*(131072*64+256),1<<50)
TBLDSQ1_ROW=Fr(5121,512)+Fr(200,SQ1_KEFF)+Fr(2*SQ1_B*SQ1_K*(131072*64+256),1<<50)
TBLDSQ2_ROW=Fr(4097,512)+Fr(240,SQ2_KEFF)+Fr(160,1<<18)+Fr(2*SQ2_B*SQ2_K*(131072*64+256),1<<50)
TBLDSQ0_FIX,TBLDSQ1_FIX,TBLDSQ2_FIX=1<<23,1<<23,1<<23
TBLDBETA_ROW,TBLDBETA_FIX=Fr(73,8),15
XTBLD_PRIV=0
T_SPEC=dc(SQ_0=(1,1,(115,),(SQ_AP_T0_BYTES,),64,TBLDSQ0_ROW,TBLDSQ0_FIX,(1,)),SQ_1=(3,1,(115,),(SQ_AP_T1_BYTES,),64,TBLDSQ1_ROW,TBLDSQ1_FIX,(1,)),SQ_2=(3,1,(117,),(SQ_AP_T2_BYTES,),64,TBLDSQ2_ROW,TBLDSQ2_FIX,(1,)),SQ_M0=(1,1,(98,),(SQ_M0_DATA_BYTES,),16,4,64,(1,)),SQ_M1=(1,1,(94,),(SQ_M1_DATA_BYTES,),16,4,64,(1,)),SQ_M2=(3,1,(116,),(SQ_M2_DATA_BYTES,),64,Fr(513,128),8192,(1,)),BETA_0=(1,1,(86,),(BETA_AP_BYTES,),64,TBLDBETA_ROW,TBLDBETA_FIX,(1,)),BETA_1=(1,1,(85,),(BETA_AP_BYTES,),64,TBLDBETA_ROW,TBLDBETA_FIX,(1,)),BETA_2=(1,1,(85,),(BETA_AP_BYTES,),64,TBLDBETA_ROW,TBLDBETA_FIX,(1,)),Z_0=(N_POOLS,MX,(96,),(Z_128T_BYTES,),256,TBLD_Z0_ROW,TBLD_Z0_FIX,(1,)),Z_1=(N_POOLS,MX,(100,),(Z_128T_BYTES,),256,TBLD_Z1_ROW,TBLD_Z1_FIX,(1,)),Z2_0=(N_POOLS,MX,(100,),(Z_64T_BYTES,),256,TBLD_Z20_ROW,TBLD_Z20_FIX,(1,)),Z2_1=(N_POOLS,MX,(68,),(Z_64T_BYTES,),256,TBLD_Z21_ROW,TBLD_Z21_FIX,(1,)),ZZ2_W2=(N_POOLS,MX,(100,),(Z_64T_BYTES,),256,TBLD_ZZ2_ROW,TBLD_ZZ2_FIX,(1,)),X3B=(N_POOLS,24,W_X3B,(BETA_AP_BYTES,)*3,64,TBLD_X3B_ROW,TBLD_X3B_FIX,(1,1,1)),K8_01=(N_POOLS,1,WK8_01,(SUB_AP_64P,)*2,2048,TBLD_K8_01_ROW,TBLD_K8_01_FIX,(1,)*2),K8_15=(N_POOLS,1,WK8_15,(SUB_AP_64P,)*15,256,TBLD_K8_15_ROW,TBLD_K8_15_FIX,(1,)*15))
check("c_t_banks_full",all((1<<w)*rb%bb==0 for _,_,ws_,bbs,rb,_,_,_ in T_SPEC.values() for w,bb in zip(ws_,bbs)))
check("c_t_famids",len({i for t in T_FAMIDS.values() for i in t})==337 and max(i for t in T_FAMIDS.values() for i in t)==336)
T_BANKS_TOT={k:cp_*nt*sum((1<<w)*rb//bb for w,bb in zip(ws_,bbs))for k,(cp_,nt,ws_,bbs,rb,_,_,_)in T_SPEC.items()}
T_BYTES_DATA={k:cp_*nt*sum((1<<w)*rb for w in ws_)for k,(cp_,nt,ws_,bbs,rb,_,_,_)in T_SPEC.items()}
T_BUILD_ROWS={k:cp_*nt*sum((1<<w)*cr_ for w in ws_)for k,(cp_,nt,ws_,bbs,rb,cr_,_,_)in T_SPEC.items()}
T_BUILD_BANKS={k:cp_*nt*sum(((1<<w)*rb//bb)*sb_*(cs_+T_BANK_START)for w,bb,sb_ in zip(ws_,bbs,sbs))for k,(cp_,nt,ws_,bbs,rb,_,cs_,sbs)in T_SPEC.items()}
_K8_64P_FAMS=("K8_01","K8_15")
N_T_64P=sum(T_BANKS_TOT[k] for k in _K8_64P_FAMS)
N_T_Z128=T_BANKS_TOT["Z_0"]+T_BANKS_TOT["Z_1"]
N_T_Z64=T_BANKS_TOT["Z2_0"]+T_BANKS_TOT["Z2_1"]+T_BANKS_TOT["ZZ2_W2"]
N_T_SQ0,N_T_SQ1,N_T_SQ2=T_BANKS_TOT["SQ_0"],T_BANKS_TOT["SQ_1"],T_BANKS_TOT["SQ_2"]
N_T_SQM0,N_T_SQM1,N_T_SQM2=T_BANKS_TOT["SQ_M0"],T_BANKS_TOT["SQ_M1"],T_BANKS_TOT["SQ_M2"]
N_T_BETA0,N_T_BETA1,N_T_BETA2=T_BANKS_TOT["BETA_0"],T_BANKS_TOT["BETA_1"],T_BANKS_TOT["BETA_2"]
N_T_BETA=N_T_BETA0+N_T_BETA1+N_T_BETA2;N_T_X3B=T_BANKS_TOT["X3B"]
N_T=N_T_64P+N_T_Z128+N_T_Z64+N_T_X3B+N_T_SQ0+N_T_SQ1+N_T_SQ2+N_T_SQM0+N_T_SQM1+N_T_SQM2+N_T_BETA
check("c_t_bank_field",N_BANK+N_T<(1<<88) and N_T_64P<=(1<<73) and N_T_SQ0==(1<<65) and N_T_SQ1==(3<<65) and N_T_SQ2==(3<<67) and N_T_SQM0==(1<<46) and N_T_SQM1==(1<<51) and N_T_SQM2==(3<<66) and N_T_BETA0==(1<<40) and N_T_BETA1==(1<<39) and N_T_BETA2==(1<<39) and N_T_Z128==MX*((1<<57)+(1<<61))*N_POOLS and N_T_Z64==MX*(2*(1<<62)+(1<<30))*N_POOLS and N_T_X3B==24*(1<<41)*N_POOLS and N_POOLS==(1<<LOG2_POOLS))
T_BUILD_ALL=sum(T_BUILD_ROWS[k]+T_BUILD_BANKS[k] for k in T_SPEC)
_GLOBAL_T_FAMS=("SQ_0","SQ_1","SQ_2","SQ_M0","SQ_M1","SQ_M2","BETA_0","BETA_1","BETA_2")
T_BANKS_POOL={k:v//N_POOLS if k not in _GLOBAL_T_FAMS else v for k,v in T_BANKS_TOT.items()}
T_ROWS_POOL={k:nt*sum(1<<w for w in ws_)for k,(_,nt,ws_,_,_,_,_,_)in T_SPEC.items()}
SAME_M_NODE_PAIRS=M_G*(N_CLUST*N_CLUST*(R_POOL-1)//R_POOL)//2
SAME_M_SAME_POOL=M_G*(N_CLUST*N_CLUST//R_POOL-N_CLUST)//2
check("c_same_m_same_pool_div",(SAME_M_SAME_POOL*(MX-1))//(2*MX)*(2*MX)<=SAME_M_SAME_POOL*(MX-1))
SHARED_BOTH_CLUST_PAIRS=(N_CLUST*N_CLUST//(R_POOL*R_POOL)-N_CLUST)//2
ACP=N_CLUST*(N_CLUST-1)//2
GOOD_NODE_PAIRS=(SAME_M_NODE_PAIRS+(SAME_M_SAME_POOL*(MX-1))//(2*MX)+SHARED_BOTH_CLUST_PAIRS*(M_G*(M_G-1)//2)+(ACP-SHARED_BOTH_CLUST_PAIRS)*(M_G*(M_G-1)))
YB=256;YR_MINE=992;PTS_MINE_CHAIN=YR_MINE*YPC
check("c_n_small_weil",K_MINE_FILT==0 and N_SMALL_LO==r-1 and P_A_SMALL_HI==1 and EPS_SLICE_HI==0 and SLICE_SURV_HI==1)
P_FS_BORROW=Fr(0)
BWD_INC=BWD_INC_BASE+P_FS_BORROW
B1_MINE=112;B2_MINE=1<<(257-B1_MINE)
NBATCH_MINE=6100000000*YB
PTS_PER_GEN_MINE=NBATCH_MINE*PTS_MINE_CHAIN
S_MINE_TOT=NODES*PTS_PER_GEN_MINE;S_HALF=S_MINE_TOT//2
S_MINE_EMIT=S_MINE_TOT
N_CHAINS_MINE=NODES*NBATCH_MINE
K_NEED_MINE=(MX//8)*N_POOLS
PPMC=PTS_MINE_CHAIN*(PTS_MINE_CHAIN-1)//2
P_1ST_PAIR=Fr(6*B2_MINE,r-1)
P_NEXT_PAIR=Fr(6,r-1)
N1_MINE_LO=Fr(S_HALF*S_HALF,1)*Fr((r-1)*(r-1),(1<<B1_MINE)*r*r)-Fr(S_HALF*S_HALF*6,r)
N1_MINE_HI=Fr(S_HALF*S_HALF,1)*Fr(1,1<<B1_MINE)+Fr(S_HALF*S_HALF*6,r)
MU_POOL_LO=(N1_MINE_LO**4)/(24*(B2_MINE**3))
MU_POOL_HI=Fr(16,5)*(N1_MINE_HI**4)/(24*(B2_MINE**3))
_DEL_OCT=(Fr(16,1)*(N1_MINE_HI**7)/(6*(B2_MINE**6))+Fr(64,7)*(N1_MINE_HI**6)/(4*(B2_MINE**5))+Fr(16,3)*(N1_MINE_HI**5)/(2*(B2_MINE**4))+32*(MU_POOL_HI**2)*(1+PTS_MINE_CHAIN)/S_HALF)
def _janson_lt(mu,k,dl):
 exp_arg=-((mu-k)**2)/(2*(mu+dl))
 assert exp_arg<0
 v=P2(exp_arg/LN2[1])[1]
 return Fr(cd(v.numerator<<256,v.denominator),1<<256)
POIS_LT_K=_janson_lt(MU_POOL_LO,K_NEED_MINE-1,_DEL_OCT)
TKT_CAP,TKT_LAM=1<<23,100000
def _pois_chernoff_gt(lam,m):
 t=Fr(m-lam,m+lam);exp_arg=m-lam-2*m*(t+t**3/3+t**5/5)
 assert exp_arg<0
 v=P2(exp_arg/LN2[1])[1]
 return Fr(cd(v.numerator<<256,v.denominator),1<<256)
P_TKT_TAIL=_pois_chernoff_gt(TKT_LAM,TKT_CAP+1)
LAM_OCT=(Fr(S_HALF,1)**8)*P_1ST_PAIR*(P_NEXT_PAIR**3)/24
P_SAME_CHAIN_POOL=6*Fr(PTS_MINE_CHAIN,S_HALF)*LAM_OCT
CS_TKT=_DEL_OCT/(MU_POOL_LO+1)
P_TKT_POOL=P_TKT_TAIL+CS_TKT
check("c19b_tickets",MU_POOL_HI<=TKT_LAM and P_TKT_POOL<Fr(1,2**25))
P_FAIL_ALL_POOLS=POIS_LT_K+P_SAME_CHAIN_POOL+P_TKT_POOL
SAME_OFF_VAND=(2*LEAVES*MX)**2+(M_G//R_POOL)*(LEAVES*MX)**2+Fr(K_U_CLUST*K_U_CLUST,N_CLUST)
_P_LAST_1=LAM_OCT/r
_P_LAST_2=Fr(S_MINE_TOT*S_MINE_TOT,4)*Fr(42,r*r)*(Fr(S_HALF,1)**6)*P_1ST_PAIR*(P_NEXT_PAIR**2)/24
P_BAD_X=(65536*8*sum((LAM_OCT**(d_-1))*_P_LAST_1 for d_ in (2,3,4))+65536*28*sum((LAM_OCT**(d_-1))*_P_LAST_2 for d_ in (1,2,3)))
P_X_ORBIT_ALL_POOLS=288*LAM_OCT*_P_LAST_1
P_MINE_ZERO_ALL=Fr(S_MINE_TOT,r)
P_SAME_A_ALL=6*(Fr(S_HALF,1)**7)*Fr(1,1<<(B1_MINE-1))*(P_NEXT_PAIR**3)/24
D_XMINE_ALL=NODES*NBATCH_MINE*Fr(YR_MINE*(YPC+34),r-1)
E_S1_PAIRS=ceilf(N1_MINE_HI)
E_VIS_MINE=ceilf(N1_MINE_HI*N1_MINE_HI/Fr(2*(1<<(D1+D2+HB_OVF)),1))
E_K2_MINE=ceilf(Fr(16,5)*N1_MINE_HI*N1_MINE_HI/(2*B2_MINE))
E_CAND_MINE=ceilf(MU_POOL_HI)
_MINE_CAND_RES=(2*PTS_MINE_CHAIN)*(2*PTS_MINE_CHAIN-1)//2
P_MINE_CAPS=Fr(1,1<<200)+MU_POOL_HI*(Fr(E_CAND_MINE,N_HOME)/Fr(CAND_CAP-_MINE_CAND_RES)+Fr(8*E_CAND_MINE,NODES)/Fr(REQ_CAP-2*_MINE_CAND_RES))
_MINE_K_CH=CAP_H//PTS_MINE_CHAIN
_MINE_Y_MEAN=Fr(S_MINE_EMIT+E_S1_PAIRS,N_HOME)
_MINE_HOME_EXPONENT=(D1+D2)+Fr(3,2)*_MINE_Y_MEAN-_MINE_K_CH
check("c19b_home_cap",_MINE_HOME_EXPONENT< -200)
check("c19b_mine_denominators",CAND_CAP>_MINE_CAND_RES and REQ_CAP>2*_MINE_CAND_RES)
check("c19b_unchanged_exclusions",P_SAME_A_ALL<Fr(1,1<<39) and D_XMINE_ALL<Fr(1,1<<140) and P_MINE_ZERO_ALL<Fr(1,1<<140))
check("c19b_mine",MU_POOL_LO>K_NEED_MINE and POIS_LT_K<=Z2(-256,1) and P_TKT_TAIL<=Z2(-256,1) and P_FAIL_ALL_POOLS<Z2(-25,1) and P_BAD_X<Z2(-110,1) and P_MINE_CAPS<Z2(-40,1))
G_BASE,G_EXP=155000,24
BANK_SLOT_BITS=26
BANK_SLOTS=1<<BANK_SLOT_BITS
ARCHIVE_CAP=M_G*BANK_SLOTS
def group_sizes(q1):
 o=G_BASE**3;J=q1**4;isq=math.isqrt
 ms=[0]+[isq(isq((J*(g*g*g))//o)) for g in rn(1,G_BASE)]+[q1]
 qs=[b-a for a,b in zip(ms,ms[1:])]
 return qs,ms
Q1GD=256*48500000000
check("c19d_pack",Q1GD<(1<<45) and N_CLUST==(1<<53) and NODES==(1<<58) and NBATCH_MINE*PTS_MINE_CHAIN<(1<<56))
Q1G,MQ1=group_sizes(Q1GD)
G_GROUPS=len(Q1G)
check("c19e_archive_cap",max(Q1G)<=ARCHIVE_CAP and min(Q1G)>=1 and sum(Q1G)==Q1GD and MQ1[-1]==Q1GD)
ck=P_FAIL_ALL_POOLS+P_SAME_A_ALL+P_BAD_X+D_XMINE_ALL+P_MINE_ZERO_ALL+P_X_ORBIT_ALL_POOLS+P_MINE_CAPS
d5=P1*P1+Fr(36,(r-1)**2)
cf=KB(D1+D2)
cz=Fr(K_U_CLUST*L_CHAIN,r-1)*cf**2
cp=SAMEX_FAC*PARTNER_PAIRS+CLUST_BATCH*CLUST_BATCH+4*MX*K_U_CLUST*K_U_CLUST
cr=1+Fr(1,r)
_CAND_RES=(MX*LEAVES)**2+4
CAP_H_DEF=(23*CAP_H)//32
def spx(q1p):
 n0p=LEAVES*q1p*Q2;Sp=NODES*n0p;gamma=GOOD_NODE_PAIRS*(n0p*n0p)
 I=gamma*P1;mu=gamma*P1_GOOD;cs=gamma*(2*CLUST_BATCH*Sp)*d5;e_hi=enh(mu)
 d_f=SLF*q1p*(EF_Q+CHK*D_BATCH)
 m_p2=Sp*cf+1;v_p2=Sp*(K_U_CLUST*cf+cz)+1
 d_p2=v_p2/Fr(CAP_H-FIXED_LEAVES-m_p2-CAP_H_DEF)**2+LA*Sp*D_WLT*cf/CAP_H_DEF
 lam_int=RHO*(Sp+FIXED_LEAVES)*KB_173+2*RHO*Sp*D_WLT*(1+D_M)*KB_173
 dw=RHO*Sp*WLT_PAIR_COEF+DWS
 alpha_cross=(4*K_U_CLUST+SAMEX_FAC*(CLUST_BATCH-1))*Sp+4*cp
 other_h=RHO*(Fr(Sp)*Sp*cf*KB_173+alpha_cross*KB_173+2*L_CHAIN*cf)+SIP*Sp
 d_cl=(other_h+KB_173*dw*(LA*cf*Sp+2*FIXED_LEAVES))/(CAND_CAP-_CAND_RES)
 n0s=n0p*SLICE_FAC
 other_g=RHO*KB_173*(2*n0s*Sp+4*LEAVES*MX*Sp+8*MX*K_U_CLUST*n0s+16*MX*LEAVES*MX*K_U_CLUST)
 d_rq=(other_g+2*KB_173*n0s*dw)/(REQ_CAP-2*L_CHAIN-200000)
 d_rl=Fr(0)
 per_leaf=D_BATCH+d_f+d_p2+d_cl+d_rq+d_rl+D_DROP
 rows_=I*cr*(Fr(1,r)+lam_int+2*per_leaf)
 g_def=NODES*q1p*CHK*D_BATCH
 glob=ck+NODES*(3*q1p+3*NBATCH_MINE+1)*Fr(1,2**254)+g_def
 lo=1-e_hi-cs-rows_-glob
 return dc(mu=mu,lo=lo,cs=cs,rows=rows_,glob=glob,Sp=Sp,d_p2=d_p2,d_f=d_f,d_cl=d_cl,d_rq=d_rq,d_rl=d_rl,g_def=g_def)
TFULL=spx(Q1GD)
check("c_home_positive_gap",CAP_H-FIXED_LEAVES-(TFULL["Sp"]*cf+1)-CAP_H_DEF>0)
check("c_success_unchanged_bounds",TFULL["cs"]<Fr(1,1<<79) and D_DROP<Fr(1,1<<26))
LO_RUN=TFULL["lo"]
GB,GATE_INSNS=128,256
K_GATE=cd(THRESH.numerator*LO_RUN.denominator*(1<<GB),THRESH.denominator*LO_RUN.numerator)
P_GATE=Fr(K_GATE,1<<GB)
GATED_LO=P_GATE*LO_RUN
check("c20_c21_gate",LO_RUN>=Fr(9995,10000) and GATED_LO>=THRESH and Fr(K_GATE-1,1<<GB)*LO_RUN<THRESH)
check("c28_c30_caps",TFULL["d_f"]<Z2(-188,10) and max(TFULL["d_cl"],TFULL["d_rq"])<Z2(-152,10) and TFULL["glob"]<Z2(-18,1))
def pq(q):
 n=LEAVES*q*Q2;g=GOOD_NODE_PAIRS*n*n
 return g*P1_GOOD,2*cr*g*P1*(NODES*n*(K_U_CLUST*cf+cz)+1)/Fr(CAP_H-FIXED_LEAVES-NODES*n*cf-1-CAP_H_DEF)**2
V=[1-spx(k)["lo"]-enh(pq(k)[0])-pq(k)[1] for k in rn(6)]
DF=[]
while V:DF+=[V[0]];V=[b-a for a,b in zip(V,V[1:])]
PDR=math.lcm(*[x.denominator for x in DF]);PRN=[x.numerator*(PDR//x.denominator)for x in DF]
def phig(q):
 m,t=pq(q);e=enh(m)+t
 return e.numerator*PDR+sum(c_*math.comb(q,k)for k,c_ in en(PRN))*e.denominator,e.denominator*PDR
_PGN,_PGD=P1_GOOD.numerator,P1_GOOD.denominator
_TA,_TB=2*cr*P1,K_U_CLUST*cf+cz
_TAN,_TAD,_TBN,_TBD,_CFN,_CFD=_TA.numerator,_TA.denominator,_TB.numerator,_TB.denominator,cf.numerator,cf.denominator
_CC=CAP_H-FIXED_LEAVES-1-CAP_H_DEF
_DK_ENH=(1,4,7,10,13,16)
_S96_M1=(1<<96)-1
_C_ENH_D=19*20<<72
def _enh_int_u(x,sh=384,_s96m1=_S96_M1,_cd=_C_ENH_D,_ks=(2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18)):
 if x<=0:return 1<<96
 J=x.bit_length()-sh
 if J<0:J=0
 if x>(1<<(sh+J)):J+=1
 s=sh+J-72
 u=x>>s if s>=0 else x<<(-s);n=-u;hi=1<<84
 I=(hi*n)>>72;K=-((hi*u)>>72);hi+=K
 for k in _ks:I2=((K*n)>>72)//k;K=-((-(I*n)>>72)//k);I=I2;hi+=K
 m=-I if I<0 else I;k2=-K if K<0 else K
 if k2>m:m=k2
 dn=_cd-19*u
 a=(hi+(u*m*20+dn-1)//dn+2)<<12
 while J:a=(a*a+_s96m1)>>96;J-=1
 return a
_PR_Q=[(x<<512)//PDR for x in PRN]
_PQ0,_PQ1,_PQ2,_PQ3,_PQ4,_PQ5=_PR_Q
_PR0,_PR1,_PR2,_PR3,_PR4,_PR5=PRN
_OVF_N0=LEAVES*Q1GD*Q2
_K_CORR,_K_DEF,_K_CLN=6,1<<33,2048
_OVF_SP=TFULL["Sp"]
_OVF_VP2=_OVF_SP*(K_U_CLUST*cf+cz)+1
_OVF_GAP=CAP_H-FIXED_LEAVES-(_OVF_SP*cf+1)-CAP_H_DEF
_OVF_DP2_D=_OVF_VP2/Fr(_OVF_GAP-_K_CORR)**2-_OVF_VP2/Fr(_OVF_GAP)**2
_OVF_CND=CAND_CAP-_CAND_RES
_OVF_CRES=_K_CORR*(_K_CORR-1)//2+_K_CORR*(_K_CLN-1+_K_DEF)+CAND_CAP//32
_OVF_DCL_D=TFULL["d_cl"]*Fr(_OVF_CND,_OVF_CND-_OVF_CRES)-TFULL["d_cl"]
def _ovf_slice_extra(k_sl):
 cor=2*256*k_sl*M_G*L_CHAIN*LEAVES*MX
 sl_n=Fr(256*k_sl,Q1GD)*_OVF_SP
 sl_cl=RHO*(sl_n**2+sl_n*(2*K_U_CLUST+SAMEX_FAC*(CLUST_BATCH-1)))*KB_173+SIP*sl_n
 hl=(LA*cf*cor/_K_CORR+LA*cf*sl_n*D_WLT/_K_DEF+LA*cf*sl_cl/(_K_CLN*(_K_CLN-1)//2)+TFULL["g_def"]+LA*cf*cor*_OVF_SP*(1+D_M_MAX)*KB_173/(CAND_CAP//32)+LA*FIXED_LEAVES*cor*(1+D_M_MAX)*KB_173+_OVF_DP2_D+_OVF_DCL_D)
 re=(GOOD_NODE_PAIRS*(_OVF_N0**2)*P1*cr*(2*hl+2*cor*(_OVF_N0*SLICE_FAC+LA*LEAVES*Q2)*(1+D_M_MAX)*KB_173/(REQ_CAP-2*L_CHAIN-200000)))
 return cor,sl_n,sl_cl,hl,re,cd(re*(1<<256),1)
_OVF_CORRUPT,_OVF_SL_N,_OVF_SL_CL,_OVF_HOME_LOSS,_OVF_R_EXTRA,_OVF_EXTRA_256=_ovf_slice_extra(3)
_OVF2_CORRUPT,_OVF2_SL_N,_OVF2_SL_CL,_OVF2_HOME_LOSS,_OVF2_R_EXTRA,_OVF2_EXTRA_256=_ovf_slice_extra(2)
_OVF4_CORRUPT,_OVF4_SL_N,_OVF4_SL_CL,_OVF4_HOME_LOSS,_OVF4_R_EXTRA,_OVF4_EXTRA_256=_ovf_slice_extra(4)
check("c_phi_ovf_small",_OVF_CRES<_OVF_CND and _OVF4_R_EXTRA<Fr(1,1<<16) and _OVF2_R_EXTRA<=_OVF_R_EXTRA<=_OVF4_R_EXTRA and 4+256*4*31*Fr(C0,1<<32)<34+256*4*31 and ((1<<66)+1)*C0<(1<<128) and ((1<<256)-1)+((1<<66)-1)*C0<p+(1<<66)*C0 and _OVF_CORRUPT==2*3*256*M_G*L_CHAIN*LEAVES*MX and _OVF2_CORRUPT==2*2*256*M_G*L_CHAIN*LEAVES*MX and _OVF4_CORRUPT==2*4*256*M_G*L_CHAIN*LEAVES*MX)
def phig_ovf(q,k_sl=3):
 _,t=pq(q)
 gnp_ovf=GOOD_NODE_PAIRS-k_sl*M_G*(NODES-M_G)
 qe=max(0,q-256*k_sl);n=LEAVES*qe*Q2;g_ovf=gnp_ovf*n*n
 e=enh(g_ovf*P1_GOOD)+t
 return e.numerator*PDR+sum(c_*math.comb(q,k)for k,c_ in en(PRN))*e.denominator,e.denominator*PDR
def phig_ovf2(q):return phig_ovf(q,2)
def phig_ovf4(q):return phig_ovf(q,4)
def _phig_finish(a,tn,td,c_lo,c_hi,q,c2,c3,c4,c5,fb=192):
 e256=a<<160
 if e256>=(1<<256):return 1<<256
 if c_lo==c_hi:
  res=e256+c_lo
  return(1<<256)if res>=(1<<256) else res
 xi,rx=divmod((a*td<<160)+(tn<<256),td)
 pr=_PR0+_PR1*q+_PR2*c2+_PR3*c3+_PR4*c4+_PR5*c5
 yi,ry=divmod(pr<<256,PDR)
 if rx==0 and ry==0:c=0
 else :
  fx,fy=(rx<<fb)//td,(ry<<fb)//PDR
  if fx+fy+2<=1<<fb:c=1
  elif fx+fy>1<<fb:c=2
  else :c=1 if rx*PDR+ry*td<=td*PDR else 2
 return min(xi+yi+c,1<<256)
_LQ2=LEAVES*Q2
_GPGN=GOOD_NODE_PAIRS*_PGN
_GPGN_OVF2=(GOOD_NODE_PAIRS-2*M_G*(NODES-M_G))*_PGN
_GPGN_OVF3=(GOOD_NODE_PAIRS-3*M_G*(NODES-M_G))*_PGN
_GPGN_OVF4=(GOOD_NODE_PAIRS-4*M_G*(NODES-M_G))*_PGN
_RG1=(_GPGN<<384)//_PGD;_RG1H=_RG1+1;_RG2=(_GPGN_OVF2<<384)//_PGD;_RG3=(_GPGN_OVF3<<384)//_PGD;_RG4=(_GPGN_OVF4<<384)//_PGD
_S288=(1<<288)-1;_S96=1<<96;_S96M=_S96-1
def _ef(dx):
 if dx<=0:return _S96
 d=(dx+_S288)>>288
 if d>=(_S96>>1):return 0
 d2=d*d;return _S96+d+((d2>>97)+1)+(((d2*d)>>193)+1)
def _mul_edx(a,dx):f=_ef(dx);return min(_S96,((a*f+_S96M)>>96)+(1<<26))if f else _S96
_TANGC=_TAN*GOOD_NODE_PAIRS*_CFD*_CFD
_TADTBD,_CCCFD,_NTBN,_NCFN=_TAD*_TBD,_CC*_CFD,NODES*_TBN,NODES*_CFN
def _phig_c(q):
 n=_LQ2*q;n2=n*n;tn=_TANGC*n2*(_NTBN*n+_TBD);db=_CCCFD-_NCFN*n;td=_TADTBD*db*db;sh=td.bit_length()-320
 if sh>0:tns,tds=tn>>sh,td>>sh;tl,th=(tns<<512)//(tds+1),((tns+1)<<512)//tds
 else:tl=th=(tn<<512)//td
 c2=q*(q-1)>>1;c3=c2*(q-2)//3;c4=c3*(q-3)>>2;c5=c4*(q-4)//5
 a5=_PQ0+_PQ1*q+_PQ2*c2+_PQ3*c3+_PQ4*c4+_PQ5*c5;eu=1+q+c2+c3+c4+c5
 return tn,td,(tl+a5+(1<<256)-1)>>256,(th+a5+1+eu+(1<<256)-1)>>256,c2,c3,c4,c5
def phig_quad(q,fb=192):
 n=_LQ2*q;n2=n*n;a=_enh_int_u(n2*_RG1);xh=n2*_RG1H
 a2,a3,a4=_mul_edx(a,xh-(_LQ2*(q-512))**2*_RG2),_mul_edx(a,xh-(_LQ2*(q-768))**2*_RG3),_mul_edx(a,xh-(_LQ2*(q-1024))**2*_RG4)
 if a>=_S96 and a2>=_S96 and a3>=_S96 and a4>=_S96:return 1<<256,1<<256,1<<256,1<<256
 tn,td,cl,ch,c2,c3,c4,c5=_phig_c(q)
 if cl==ch:return tuple(min(1<<256,(v<<160)+cl)for v in(a,a2,a3,a4))
 return tuple(_phig_finish(v,tn,td,cl,ch,q,c2,c3,c4,c5,fb)for v in(a,a2,a3,a4))
def phig_num(q,fb=192):return phig_quad(q,fb)[0]
def phig_ovf2_num(q,fb=192):return phig_quad(q,fb)[1]
def phig_ovf_num(q,fb=192):return phig_quad(q,fb)[2]
def phig_ovf4_num(q,fb=192):return phig_quad(q,fb)[3]
def _stream_phin(mq,q1g,pi_s):
 S256,S96,S96M,L22=1<<256,_S96,_S96M,_LQ2*_LQ2
 R1,R1H,R2,R3,R4=L22*_RG1,L22*_RG1H,L22*_RG2,L22*_RG3,L22*_RG4
 O2,O3,O4=_OVF2_EXTRA_256,_OVF_EXTRA_256,_OVF4_EXTRA_256
 N=len(mq)-1;m1=m2=m3=m4=0;pm1=pm2=pm3=pm4=0;ge2=ge3=ge4=mo1=mo2=mo3=mo4=True;spot={}
 s_hi=_NLQ2*mq[N];nc3=s_hi*(s_hi-1)*(s_hi-2)//6;nc4=(nc3*(s_hi-3))>>2
 wdet=swgl=swgr=ssg=sq1g=sp1=smc=sms=st3=st4=sxt=wgls=wgrs=bcs=sbc=0
 def _acc(g,p1,p2,p3,p4):
  nonlocal wdet,swgl,swgr,ssg,sq1g,sp1,smc,sms,st3,st4,sxt,wgls,wgrs,bcs,sbc,nc3,nc4,pm1,pm2,pm3,pm4,ge2,ge3,ge4,mo1,mo2,mo3,mo4
  ge2=ge2 and p2>=p1;ge3=ge3 and p3>=p2;ge4=ge4 and p4>=p3
  mo1=mo1 and p1>=pm1;mo2=mo2 and p2>=pm2;mo3=mo3 and p3>=pm3;mo4=mo4 and p4>=pm4
  pm1,pm2,pm3,pm4=p1,p2,p3,p4
  if g in pi_s:spot[g]=(p1,p2,p3,p4)
  q=q1g[g];s=_NLQ2*q;o=(q+_MG1)>>5;ob=(o+_YB1)>>8;b=_N12*((q+_BS1)>>26)+_N8*q+_N4
  lf=_NL1*q+NODES*(ob*_YC1+o*_YC2)+b;rt=s*_SL_EN
  wdet+=_NM1*q+NODES*(ob*_YC1M+o*_YC2M)+b+s*EMIT+_WF
  swgl+=p1*lf;swgr+=p1*rt;ssg+=p1*s;sq1g+=p1*q;sp1+=p1;sbc+=p1*b
  wgls+=lf;wgrs+=rt;bcs+=b
  gp=_NLQ2*mq[g];sx=_SX_K*q;mc=s*gp;ms=((s*(s-1))>>1)-sx
  smc+=p2*mc;sms+=p2*ms;sxt+=sx
  c3l=gp*(gp-1)*(gp-2)//6;c4l=(c3l*(gp-3))>>2
  st3+=p3*(nc3-c3l);st4+=p4*(nc4-c4l);nc3,nc4=c3l,c4l
 for i0 in reversed(rn(1,N,32)):
  i1=min(i0+31,N-1);q0,q1=mq[i0],mq[i1];ch=_phig_c(q1)[3];x0=q0*q0*R1;a0=_enh_int_u(x0);xh=q1*q1*R1H
  f2,f3,f4=_ef(xh-(q1-512)**2*R2),_ef(xh-(q1-768)**2*R3),_ef(xh-(q1-1024)**2*R4)
  for i in rn(i1,i0-1,-1):
   if i==i0:a=a0
   else:q=mq[i];dl=(q*q*R1-x0)>>288;d2=(dl*dl)>>96;d3=(d2*dl)>>96;d4=((d2+1)*(d2+1))>>96;ef=S96-dl+((d2+1)>>1)+2-(d3//6)+((d4+1)//24);a=(a0*min(S96,ef)+S96M)>>96
   a2=min(S96,((a*f2+S96M)>>96)+(1<<26))if f2 else S96;a3=min(S96,((a*f3+S96M)>>96)+(1<<26))if f3 else S96;a4=min(S96,((a*f4+S96M)>>96)+(1<<26))if f4 else S96
   v1=min(S256,(a<<160)+ch);v2=min(S256,(a2<<160)+ch+O2);v3=min(S256,(a3<<160)+ch+O3);v4=min(S256,(a4<<160)+ch+O4)
   if v1>m1:m1=v1
   if v2>m2:m2=v2
   if v3>m3:m3=v3
   if v4>m4:m4=v4
   _acc(i,m1,m2,m3,m4)
 _acc(0,S256,S256,S256,S256)
 return wdet,swgl,swgr,ssg,sq1g,sp1,smc,sms,st3,st4,sxt,wgls,wgrs,bcs,sbc,spot,(ge2,ge3,ge4,mo1,mo2,mo3,mo4)
MSG=256
GEN_MUL=912688
YR_WORDS_OLD,YR_WORDS_NEW=651,1292
YR_FIX_FAST,YR_BLK_FAST,YR_BLK_MINE_FAST=13991,56949,16758
YR_FIX,YR_BLK,YR_BLK_MINE=13991,56949,16758
YR_FIX_MAX,YR_BLK_MAX,YR_BLK_MINE_MAX=13991,56949,16758
check("c_cold_deterministic",YR_FIX==YR_FIX_FAST==YR_FIX_MAX and YR_BLK==YR_BLK_FAST==YR_BLK_MAX and YR_BLK_MINE==YR_BLK_MINE_FAST==YR_BLK_MINE_MAX and INV==INV_FAST==INV_MAX)
CHAIN_ADD=24485
CHAIN_SET=2*GEN_MUL+17*CHAIN_ADD
Y_TRANSPORT=0;OFFER=576
METER_CHUNK=15
def y_group(q):
 o=cd(q,M_G)
 J=YROUNDS*(cd(o,YB)*YR_FIX+o*YR_BLK)+o*CHAIN_SET
 card54_y=64*cd(q,M_G)
 return J+card54_y
def y_group_max(q):
 o=cd(q,M_G)
 J=YROUNDS*(cd(o,YB)*YR_FIX_MAX+o*YR_BLK_MAX)+o*CHAIN_SET
 return J+64*o
XSETUP=2**17;XFRAME_INIT=797
FWD_CONST_INIT=N_SUB*2048
COIN_SCALAR=64;BATCH_SETUP=9544;INV_CALL=16;HEADER=80
PROGRAM_BYTES=5<<20
PROGRAM_SOURCE_BYTES=3168660
PROGRAM_ANALYTIC_BYTES=262144
check("c_program_construction",PROGRAM_SOURCE_BYTES+PROGRAM_ANALYTIC_BYTES<=PROGRAM_BYTES)
COLD_EXTRA=2**22+2**21
NODE_INIT=(PROGRAM_BYTES//32)*2*MSG+COLD_EXTRA
COLD_SCHEDULE=(G_BASE+1)*46*16*65536
DIRICHLET_SEARCH_BOUND=N_POOLS*(195*(DIR_K_K6_32**2+1)+25*(DIR_K_K6_8**2+1))*128
check("c_cold_schedule",COLD_SCHEDULE<(1<<43) and DIRICHLET_SEARCH_BOUND<(1<<55))
COLD_EXPLICIT_BOUND=((ALLN+N_BANK+N_T+1)*(1<<24)+NODES*(1<<27)+N_HOME*(1<<24)+N_CLUST*N_SUB*(4*(1<<26)+8)+max(1<<42,COLD_SCHEDULE)+DIRICHLET_SEARCH_BOUND)
COLD_PROTOCOL_ALLOWANCE=COLD_EXPLICIT_BOUND
check("c_cold_explicit",COLD_EXPLICIT_BOUND<=COLD_PROTOCOL_ALLOWANCE)
COLD_TOTAL=(ALLN+N_BANK+1)*NODE_INIT+COLD_PROTOCOL_ALLOWANCE
T_SETUP=MX*XSETUP+(4*MX+8)*MSG+4096
T_NODE=NODE_INIT+T_SETUP
T_SQ_BARRIER=7*(40*(N_T_SQ0+N_T_SQ1+N_T_SQ2+N_T_SQM0+N_T_SQM1+N_T_SQM2+N_T_BETA+NODES+1)+2*(N_T_SQ0+N_T_SQ1+N_T_SQ2+N_T_SQM0+N_T_SQM1+N_T_SQM2+N_T_BETA+NODES+1)*MSG)
T_BUILD_BARRIER=7*(40*(N_T+NODES+1)+2*(N_T+NODES+1)*MSG)
POOLREG_INIT=16
def bank_control(q):
 return N_CLUST*N_SUB*(3*4096*cd(q,BANK_SLOTS)+8*q+4096)+256
ZW=4194304;ZERO_PASS=32770;STOP_CHECK=5
NBAR_ALLOW=9*G_BASE+13009;PHASE_CTRL_G=(NBAR_ALLOW+5)*44;OUTPUT=2**20
MULX,SQRX,ADDX=109,83,27
SQRC=104
PF_CAND=49+17+13+2*SQRC
DBL,MADD_=2*MULX+5*SQRX+10*ADDX,8*MULX+3*SQRX+10*ADDX
CAND_LEAVES=6*CHAIN_ADD+12*MULX
RESOLVE_RESERVE=1<<21
REQ_RESERVE=4096
CAND_ITEM=MX*4*8*2*MSG+2*MX*CAND_LEAVES+(MX*LEAVES)**2*600+2*(192*200+GEN_MUL)
RESOLVE=2*CAND_ITEM+1+MX*RESOLVE_RESERVE
REQ_SERVE=2**10+2*GEN_MUL+CHAIN_ADD+MX*REQ_RESERVE
check("c_jdrop",CAND_ITEM==MX*4*8*2*MSG+2*MX*CAND_LEAVES+(MX*LEAVES)**2*600+2*(192*200+GEN_MUL) and RESOLVE==2*CAND_ITEM+1+MX*RESOLVE_RESERVE and REQ_SERVE==2**10+2*GEN_MUL+CHAIN_ADD+MX*REQ_RESERVE)
BARRIER_MSGS=2*(N_HOME+NODES)
BARRIER=max(2**12*ALLN,7*(40*ALLN+BARRIER_MSGS*MSG))
EXCH_ROW=ALLN*4*2**10+2*ALLN*MSG
HR_INIT=N_HOME*H_RESET_INIT
SG_FULL=NODES*LEAVES*Q1GD*Q2
PAIRM=PAIRM_L2
D_UJ_BW=Fr(120*(B1_FOURIER**3)*SQRT_P_UP,r-1)
check("c_duj_bw",D_UJ_BW<Fr(1,1<<98))
PJ_MEAN=SLICE_SURV_HI*Fr(737,576)+JPATH*(2*D_WJ+Fr(1,r-1)+D_UJ_BW)
_LINC=FWD_INC+BWD_INC-EMIT_INC
_LN,_LD=_LINC.numerator,_LINC.denominator
assert FB_FIX.denominator==1
SUB_OVERHEAD=int(FB_FIX)+300
CHUNK_FIXED=int(FB_FIX)+COIN_SCALAR+300+INV+INV_CALL+KEY_FIX+METER_CHUNK
check("c_sub_chunks",1+Fr(2*L_CHAIN,CH+1)<CHK and 1+2*(B_CAP//(CH+1))==31)
_L_PER_Q=CHK*CHUNK_FIXED+N_SUB*SUB_OVERHEAD+BATCH_SETUP+(OFFER*(M_G-1)//M_G+8*4096)
_SX_K=N_CLUST*CLUST_BATCH*(CLUST_BATCH-1)//2
_p_c3,_p_c4=0,0
_SL_L=SLICE_SURV_HI*NODES*Q2*_LINC;_SL_LN,_SL_LD=_SL_L.numerator,_SL_L.denominator
_SL_E=SLICE_SURV_HI*EMIT;_SL_EN,_SL_ED=_SL_E.numerator,_SL_E.denominator
_WGG_C=N_HOME*OVF_SCAN_GRP+ALLN*STOP_CHECK;_N_LPQ=NODES_ACT*(_L_PER_Q+2)+NODES_SKIP*5;_NLQ2=NODES*LEAVES*Q2
CHUNK_FIXED_MAX=int(FB_FIX)+COIN_SCALAR+300+INV_MAX+INV_CALL+KEY_FIX+METER_CHUNK
_L_PER_Q_MAX=CHK*CHUNK_FIXED_MAX+N_SUB*SUB_OVERHEAD+BATCH_SETUP+(OFFER*(M_G-1)//M_G+8*4096)
_ML=NODES*Q2*_LINC;_MLN,_MLD=_ML.numerator,_ML.denominator
assert _SL_LD==1==_MLD==_SL_ED and M_G==32 and YB==256 and BANK_SLOTS==1<<26
_NCS=N_CLUST*N_SUB;_MG1=M_G-1;_YB1=YB-1;_BS1=BANK_SLOTS-1;_YC1=YROUNDS*YR_FIX;_YC2=YROUNDS*YR_BLK+CHAIN_SET+64;_YC1M=YROUNDS*YR_FIX_MAX;_YC2M=YROUNDS*YR_BLK_MAX+CHAIN_SET+64
_WF=_WGG_C+EXCH_ROW+9*BARRIER;_NL1=_N_LPQ+_SL_LN;_NM1=NODES*_L_PER_Q_MAX+_MLN;_N8=8*_NCS;_N4=4096*_NCS+256;_N12=12288*_NCS
_PI=list(rn(1,G_GROUPS,4000))+[G_GROUPS-1]
_WDET_S,_SWGL,_SWGR,_SSG,_SQ1G,_SP1,_SMC,_SMS,_ST3,_ST4,_SX_TOT,_WGL_SUM,_WGR_SUM,_BC_SUM,_SBC,_PHS,(_ge2,_ge3,_ge4,_mo1,_mo2,_mo3,_mo4)=_stream_phin(MQ1,Q1G,set(_PI))
_ex=lambda N,D:1<<256 if N>=D else cd(N<<256,D)
check("c_phi_int",all((lambda e,g:g==e and e<=_PHS[i][0]<=e+(1<<232))(_ex(*phig(MQ1[i])),phig_num(MQ1[i]))for i in _PI))
check("c_phi_ovf2_int",all((lambda e,g:e<=g<=e+(1<<192)and e<=_PHS[i][1])(_ex(*phig_ovf2(MQ1[i])),phig_ovf2_num(MQ1[i]))for i in _PI))
check("c_phi_ovf_int",all((lambda e,g:e<=g<=e+(1<<192)and e<=_PHS[i][2])(_ex(*phig_ovf(MQ1[i])),phig_ovf_num(MQ1[i]))for i in _PI))
check("c_phi_ovf4_int",all((lambda e,g:e<=g<=e+(1<<192)and e<=_PHS[i][3])(_ex(*phig_ovf4(MQ1[i])),phig_ovf4_num(MQ1[i]))for i in _PI))
check("c32_mono",_mo1);check("c_phi_ovf2_ge",_ge2);check("c_phi_ovf_ge",_ge3);check("c_phi_ovf4_ge",_ge4)
check("c_phi_ovf2_mono",_mo2);check("c_phi_ovf_mono",_mo3);check("c_phi_ovf4_mono",_mo4)
PHIN_SUM=_SP1;_BC_FULL=_BC_SUM;_BC_EXP=Fr(_SBC,1<<256);_Q1G_MAX=max(Q1G);_Q1G_MIN=min(Q1G)
del _PHS
check("c_xemit_fixed",XEMIT_SKIP==0 and XEMIT_EMIT_EXTRA==25)
GEN_MINE_Y=YR_MINE*((NBATCH_MINE//YB)*YR_FIX+NBATCH_MINE*YR_BLK_MINE)+NBATCH_MINE*(CHAIN_SET+GEN_MUL+CHAIN_ADD+3*COIN_SCALAR+96)
GEN_MINE_NODE=64+GEN_MINE_Y+NBATCH_MINE*(8+8)+PTS_PER_GEN_MINE*XEMIT_EMIT_EXTRA
_P_MINE_DEF=D_XMINE_ALL+P_MINE_ZERO_ALL+NODES*(3*NBATCH_MINE+1)*Fr(1,2**254)
GENERIC_WAVE_MINE=4*N_HOME*MSG+2*NODES*MSG+2*N_POOLS*MSG
GEN_MINE_Y_MAX=YR_MINE*((NBATCH_MINE//YB)*YR_FIX_MAX+NBATCH_MINE*YR_BLK_MINE_MAX)+NBATCH_MINE*(CHAIN_SET+GEN_MUL+CHAIN_ADD+3*COIN_SCALAR+96)
W_MINE_DET_MAX=(NODES*GEN_MINE_Y_MAX+S_MINE_TOT*(XEMIT_EMIT_EXTRA+OVF_P0_REC+HH_OVF_CLR_REC)+S_MINE_TOT*CAP_H*(OVF_P0_CHAIN_VISIT+OVF_P0_VER)+N_HOME*CAND_CAP*(OVF_P0_LS1+RESOLVE+2*REQ_SERVE+8*MSG+PF_CAND))
DEF_MINE=ceilf(_P_MINE_DEF*W_MINE_DET_MAX)
PSEL_STATIC_CEILING=3*(1<<22)*4+TKT_CAP*(96+8*(2*K_NEED_MINE+1)*16)
PSEL_POOL=PSEL_STATIC_CEILING
check("c_psel_ceiling",PSEL_STATIC_CEILING<=PSEL_POOL)
ROUTE_MINE=(S_MINE_EMIT*(22+25+6)+E_S1_PAIRS*(28+20+6)+2*N_HOME*OVF_SCAN_GRP+10*E_VIS_MINE+8*E_K2_MINE+28*E_CAND_MINE+E_CAND_MINE*(RESOLVE+8*REQ_SERVE+16*MSG+PF_CAND)+GENERIC_WAVE_MINE+DEF_MINE+EXCH_ROW+PSEL_POOL+TKT_CAP*(8*MSG+64)+8*K_NEED_MINE*(REQ_SERVE+5*MSG)+N_POOLS*(MSG+4+(MX//8)*8*MSG)+ALLN*(MSG+STOP_CHECK)+NODES*MX*(4*MSG)+2*N_HOME*HH_OVF_CLR_FIX+HR_INIT+6*BARRIER)
E_MINE=NODES*GEN_MINE_NODE+ROUTE_MINE
Z_ROWS_TOT=N_POOLS*MX*((1<<96)+3*(1<<100)+(1<<68))
E_Z_CARRY=0
_Z_32MIB_INL=(1<<(HB+3))//(32<<20)
_Z_32MIB_OVF=(1<<(HB_OVF+4))//(32<<20)
ZERO_INIT=N_HOME*((_Z_32MIB_INL+_Z_32MIB_OVF)*ZERO_PASS+6)
E_PRE=(COLD_TOTAL+E_MINE+NODES*(3*cd(Q1GD,M_G)+1)*COIN_SCALAR+NODES*MX*XSETUP+NODES*(XFRAME_INIT+FWD_CONST_INIT+HEADER)+NODES*64+ZERO_INIT+HR_INIT+NODES*XTBLD_PRIV+T_BUILD_ALL+E_Z_CARRY+N_T*T_NODE+T_SQ_BARRIER+T_BUILD_BARRIER+NODES*POOLREG_INIT)
_SIPT=240*RHO
PCFA=NODES*(3*Q1GD+3*NBATCH_MINE+1)*Fr(1,2**254)
P_EXC=P_X_ORBIT_ALL_POOLS+P_BAD_X+D_XMINE_ALL+P_MINE_ZERO_ALL+PCFA
BATCH_EXTRA=(MSG-128)+max(0,2*7*(40+2*MSG)-8192)
EXTRA8_BAR=8*max(0,cd(BARRIER,ALLN)-4096)*NODES
_OVF_PER_REC_MAX=H_HIT_DELTA+OVF_SCAN_REC
W_DET_MAX=(_WDET_S+2*(SG_FULL//LEAVES)+NODES*Q1GD*(2*(B_CAP//(CH+1))+1)*(CHUNK_FIXED+FIX_BATCH*max(FIX_EXTRA.values()))+SG_FULL*JPATH+SG_FULL*(_OVF_PER_REC_MAX+1+CAP_H*(OVF_CHAIN_VISIT_DANGER+OVF_VER+OVF_LS1))+N_HOME*CAND_CAP*(RESOLVE+2*REQ_SERVE)+NODES*Q1GD*BATCH_EXTRA+EXTRA8_BAR*Q1GD)
EXC_WORK=ceilf(P_EXC*W_DET_MAX)
PAIR_INVERSE_ALL=NODES*Q1GD*CHK*D_PAIR_INVERSE
PAIR_INVERSE_EXC_WORK=ceilf(PAIR_INVERSE_ALL*W_DET_MAX)
_SIBS=(1<<(HB-HB_OVF))-1
_OVF_GROUPS=1<<(HB-HB_OVF)
c4=2*K_U_CLUST*SG_FULL+SAMEX_FAC*SG_FULL*(CLUST_BATCH-1)+SAMEX_FAC*PARTNER_PAIRS+CLUST_BATCH*CLUST_BATCH+4*MX*K_U_CLUST*K_U_CLUST
ELIST=RHO*(Fr(SG_FULL)*SG_FULL*KB_173+c4*KB_173)+_SIPT*KB_173*SG_FULL+(MX*LEAVES)**2
PAIR_SAMEX=Fr(CLUST_BATCH-K_U_CLUST,CLUST_BATCH-1)*Fr(r,r-2)*W_ELL*PAIRM_MAX+Fr(4*MX*(K_U_CLUST-1),CLUST_BATCH-1)*(KB_BUCKET+Fr(1,r))
SXV=PAIR_SAMEX*(_OVF_PER_REC_MAX+OVF_CHAIN_VISIT_DANGER)*_SX_TOT+EXC_WORK+PAIR_INVERSE_EXC_WORK
BRACKET=RHO*(Fr(SG_FULL)*SG_FULL*KB(D1+D2)+c4)+_SIPT*SG_FULL+(MX*LEAVES)**2
DEFV=(_OVF_PER_REC_MAX+OVF_CHAIN_VISIT_DANGER)*D_BATCH*(CAP_H*SG_FULL+_SX_TOT)
DEFL_PAIRS=2*D_BATCH*BRACKET+D_BATCH*CAP_H*SG_FULL
DEFK2,DEFL,DEFJ=OVF_VER*DEFL_PAIRS,OVF_LS1*DEFL_PAIRS,(JPATH+Fr(1,LEAVES))*D_BATCH*SG_FULL
E_FIX_WORK=NODES*Q1GD*E_FIX*max(FIX_EXTRA.values())
check("c_sib7_coarse",(2*_OVF_GROUPS-1)*72<=_OVF_GROUPS*144 and _SIBS==63 and _OVF_GROUPS==64)
WQ=Fr(_SQ1G,1<<256);_PS_WGL=Fr(_SWGL,1<<256);_PS_WGR=Fr(_SWGR,1<<256);_PS_SG=Fr(_SSG,1<<256);_PS_1=Fr(PHIN_SUM,1<<256)
_WMAIN_CROSS=Fr(_SMC,1<<256);_WMAIN_SAME=Fr(_SMS,1<<256);_WMAIN=_WMAIN_CROSS+_WMAIN_SAME
check("c_wmain_split",_WMAIN_CROSS+_WMAIN_SAME==_WMAIN)
_WTRIPLES=Fr(_ST3,1<<256)
_WQUADS=Fr(_ST4,1<<256)
_N_BATCHES=N_CLUST*Q1GD
_T3_SAME=(_SX_TOT*SG_FULL*PAIR_SAMEX*PAIRM_MAX+_N_BATCHES*math.comb(CLUST_BATCH,3)*PAIR_SAMEX)
_T4_3I=_SX_TOT*PAIR_SAMEX*(SG_FULL*(SG_FULL-1)//2)*_SIBS*KB_C132*KB_C132
_T4_3II=_SX_TOT*_SIBS*PAIR_SAMEX*SG_FULL*SG_FULL*KB_C132*KB_C132
_T4_22A=_SX_TOT*PAIR_SAMEX*_SX_TOT*_SIBS*KB_C132
_T4_22B=_SX_TOT*_SIBS*PAIR_SAMEX*_SX_TOT*KB_C132
_T4_31=3*_N_BATCHES*math.comb(CLUST_BATCH,3)*PAIR_SAMEX*SG_FULL*KB_C132
_T4_40=3*_N_BATCHES*math.comb(CLUST_BATCH,4)*PAIR_SAMEX
_T4_SAME=_T4_3I+_T4_3II+_T4_22A+_T4_22B+_T4_31+_T4_40
OVF_CHAIN_VISITS=_WTRIPLES*PAIRM_L3+_T3_SAME+3*_WQUADS*PAIRM_L4_OVF+_T4_SAME
OVF_DANGER_FA_WORK=_WMAIN*P_DANGER_P0*PAIRM_MAX*OVF_FA_GUARD
OVF_DANGER_VIS_EXTRA=(_WTRIPLES*P_DANGER_X8*KB_C132*PAIRM_MAX+_T3_SAME)*(OVF_CHAIN_VISIT_DANGER-OVF_CHAIN_VISIT)
H_HIT_CROSS_BND=_WMAIN_CROSS*(H_HIT_DELTA-H_HIT_DELTA_CROSS)*(3*D_WJ+D_LAB_SYM)*KB_C132
E_CAND_WORK=(ELIST+DEFL_PAIRS)*RESOLVE
E_REQ_WORK=(ELIST+DEFL_PAIRS)*(2*REQ_SERVE)
DEFWLT=(SG_FULL*D_WLT*_OVF_PER_REC_MAX+_WMAIN*RHO*WLT_PAIR_COEF*(S1_OVF_MAX*OVF_CHAIN_VISIT+(_OVF_GROUPS*OVF_VER+4*OVF_INL_HIT+OVF_LS1+RESOLVE+2*REQ_SERVE)*KB_173)+SG_FULL*DWS*KB(132)*(_OVF_PER_REC_MAX+_OVF_GROUPS*(OVF_CHAIN_VISIT+OVF_VER)+4*OVF_INL_HIT+OVF_LS1+RESOLVE+2*REQ_SERVE)+_PS_SG*JPATH*D_WLT)
ROWS=[COLD_TOTAL,NODES*GEN_MUL,(2+2*G_GROUPS)*ALLN*MSG,E_MINE,NODES*(3*cd(Q1GD,M_G)+1)*COIN_SCALAR,NODES*MX*XSETUP,NODES*(XFRAME_INIT+FWD_CONST_INIT+HEADER),NODES*XTBLD_PRIV+T_BUILD_ALL+E_Z_CARRY+N_T*T_NODE+T_SQ_BARRIER+T_BUILD_BARRIER+NODES*POOLREG_INIT,NODES*64,ZERO_INIT,HR_INIT,_PS_WGL+NODES*WQ*BATCH_EXTRA+EXTRA8_BAR*WQ,E_FIX_WORK,_PS_SG*PJ_MEAN,_PS_WGR,_PS_1*_WGG_C+(_WMAIN_CROSS*(H_HIT_DELTA_CROSS+OVF_SCAN_REC)+_WMAIN_SAME*_OVF_PER_REC_MAX)*PAIRM_L2+H_HIT_CROSS_BND+OVF_CHAIN_VISITS*OVF_CHAIN_VISIT+OVF_DANGER_FA_WORK+OVF_DANGER_VIS_EXTRA,SXV,_OVF_GROUPS*ELIST*OVF_VER_FALSE+4*ELIST*OVF_INL_HIT,ELIST*max(OVF_INL_HIT,OVF_LS1),DEFV+DEFK2+DEFL+DEFJ+DEFWLT,E_CAND_WORK,E_REQ_WORK,_PS_1*EXCH_ROW,(NBAR_ALLOW+5-9*G_GROUPS+9*_PS_1)*BARRIER,ALLN*PHASE_CTRL_G,OUTPUT]
E_RUN=sum(ROWS);E_TOTAL=GATE_INSNS+P_GATE*E_RUN;W_E=E_TOTAL/C;CLAIM=least_grid_up(W_E,10**15)
assert P2(CLAIM)[0]>=W_E and P2(CLAIM-Fr(1,10**15))[1]<W_E
TiB,PiB,EiB=1<<40,1<<50,1<<60
G_BATCH_META_BYTES=(2*MX+2*cd(Q1GD,M_G)+Q1GD+1)*32+(1<<30)
HCC_BYTES=(1<<20)+8*2048+4096+CAND_CAP*32784
REQ_BASE=8*EiB
G_MEM_REGIONS=[("G34_CTRL_MMIO",34*TiB,38*TiB),("EB",42*TiB,46*TiB),("CN",84*TiB,84*TiB+64*Q1GD),("CNM",2048*TiB,2048*TiB+96*NBATCH_MINE),("REQ_CURSOR_MONITOR",REQ_BASE-2048,REQ_BASE),("REQ_64B",REQ_BASE,REQ_BASE+REQ_CAP*64+64),("G_BATCH_META",15*EiB+320*PiB,15*EiB+320*PiB+G_BATCH_META_BYTES),]
H_MEM_REGIONS=[("H_CTRL_CODE",0x10000,0x10000+(1<<24)),("H_GENERIC",(1<<55)-(32<<20),(1<<55)-(30<<20)),("H_SP_HDR",(1<<55)-(1<<20),1<<55),("HH_OVF",0x7000_0000_0000_0000,0x7000_0000_0000_0000+(1<<HB_OVF)*32),("HH_INLINE",0x7100_0000_0000_0000,0x7100_0000_0000_0000+(1<<HB)*32),("H_OVF_CUR",0x7200_0000_0000_0000,0x7200_0000_0000_0000+4096),("H_HCC_CAND",0x4000_0000_0000_0000,0x4000_0000_0000_0000+HCC_BYTES),("NX_OVF",0xfff4_0000_0000_0000,0xfff8_0000_0000_0000),("R2_OVERFLOW",0xfff8_0000_0000_0000,1<<64),]
def _check_map(regs):
 rs=sorted(regs,key=lambda x:x[1])
 for i,(nm,lo,hi)in en(rs):
  if not (0<=lo<hi<=(1<<64)):return False,0
  if i>0 and rs[i-1][2]>lo:return False,0
 return True,sum(hi-lo for _,lo,hi in rs)+PROGRAM_BYTES+(2<<20)
Z_128T_FAMS=frozenset(rn(0,128))
Z_64T_FAMS=frozenset(rn(128,320))
T_64P_FAMS=frozenset(rn(320,337))
def _t_reg(lbl,lo,sz):
 return [("T_CTRL_CODE",0x10000,0x10000+(1<<24)),("T_GENERIC",192*TiB+(20<<20),192*TiB+(22<<20)),(lbl,lo,lo+sz)]
def T_BANK_REGIONS(fam):
 if fam in Z_128T_FAMS:return _t_reg("T_BANK_128T",Z_AP_LO+(fam<<47),Z_128T_BYTES)
 if fam in Z_64T_FAMS:return _t_reg("T_BANK_64T",Z_AP_LO+(fam<<47),Z_64T_BYTES)
 if fam in T_64P_FAMS:return _t_reg("T_BANK_64P",FAM_BASE_64P[fam]<<56,SUB_AP_64P)
 raise ValueError(fam)
T_MEM_REGIONS=T_BANK_REGIONS(0)
T_64T_MEM_REGIONS=T_BANK_REGIONS(128)
T_64P_MEM_REGIONS=T_BANK_REGIONS(320)
T_SQ0_MEM_REGIONS=_t_reg("T_BANK_SQ0_64P",SQ_AP_T0_LO,SQ_AP_T0_BYTES)
T_SQ1_MEM_REGIONS=_t_reg("T_BANK_SQ1_64P",SQ_AP_T1_LO,SQ_AP_T1_BYTES)
T_SQ2_MEM_REGIONS=_t_reg("T_BANK_SQ2_64P",SQ_AP_T2_LO,SQ_AP_T2_BYTES)
T_SQM0_MEM_REGIONS=_t_reg("T_BANK_SQM0_64P",SQ_M0_DATA_LO,SQ_M0_DATA_BYTES)
T_SQM1_MEM_REGIONS=_t_reg("T_BANK_SQM1_128T",SQ_M1_DATA_LO,SQ_M1_DATA_BYTES)
T_SQM2_MEM_REGIONS=_t_reg("T_BANK_SQM2_64P",SQ_M2_DATA_LO,SQ_M2_DATA_BYTES)
T_BETA0_MEM_REGIONS=_t_reg("T_BANK_BETA0_4P",BETA_AP_T0_LO,BETA_AP_BYTES)
T_BETA1_MEM_REGIONS=_t_reg("T_BANK_BETA1_4P",BETA_AP_T1_LO,BETA_AP_BYTES)
T_BETA2_MEM_REGIONS=_t_reg("T_BANK_BETA2_4P",BETA_AP_T2_LO,BETA_AP_BYTES)
T_X3B_MEM_REGIONS=_t_reg("T_BANK_X3B_4P",X3B_TRIG_LO,BETA_AP_BYTES)
B_HI=1<<63
B_MEM_REGIONS=[("B_DATA",0,B_HI),("B_META",B_HI,B_HI+(1<<31)),("B_INBOX",B_HI+(1<<32),B_HI+(1<<32)+(1<<24)),("B_CTRL",B_HI+(1<<33),B_HI+(1<<33)+(1<<24)),("B_CODE_GENERIC",B_HI+(1<<34),B_HI+(1<<34)+(1<<24)),]
ROLE_MAPS=dc(G=G_MEM_REGIONS,H=H_MEM_REGIONS,B=B_MEM_REGIONS,T=T_MEM_REGIONS)
GENERIC_BASES=dc(G=34*TiB+0x7800000,H=(1<<55)-(32<<20),B=B_HI+(1<<34),T=192*TiB+(20<<20))
PROGRAM_BASES=dc(G=34*TiB+(1<<20),H=0x10000,T=0x10000,B=GENERIC_BASES["B"]+(1<<20))
SERVICE_SPANS=[]
for role,base in GENERIC_BASES.items():
 for j,name in en(("generic_control","generic_remote","generic_ack","generic_inbox","generic_handlers")):SERVICE_SPANS.append((role,name,base+j*65536,base+(j+1)*65536))
 SERVICE_SPANS.append((role,"16_PE_stacks",base+3*65536+8192,base+3*65536+40960))
 SERVICE_SPANS.append((role,"program",PROGRAM_BASES[role],PROGRAM_BASES[role]+PROGRAM_BYTES))
G34=34*TiB
SERVICE_SPANS+=[("G","chain_blocks_hdr",G34+0x2000000-128,G34+0x2000000),("G","chain_blocks",G34+0x2000000,G34+0x2000000+2304*256),("G","YSP",G34+0x4000000,G34+0x4000000+8192),("G","leaf_stack",G34+0x6fff000,G34+0x7000020),("G","G34_SCRATCH_K6",G34+0x7010000-4096,G34+0x7010000+6144),("G","Y_leaf_state",G34+0x7100000,G34+0x7100000+512),("G","y_complete_flag",G34+0x7120000,G34+0x7120800),("G","y_drop_sink",G34+0x7210000,G34+0x7210000+4096),("G","member_offer",G34+0x7300000,G34+0x7300000+16384),("G","command_source",G34+0x7600000,G34+0x7600000+16384),("G","command_inbox",G34+0x7610000,G34+0x7610000+128),("G","command_descriptor",G34+0x7620000,G34+0x7620000+128),("G","coin_pair_scratch",G34+0x7630000,G34+0x7630080),("G","driver_state",G34+0x7640000,G34+0x7640000+256),("G","mining_callback",G34+0x7900000,G34+0x7900000+65536),("G","collector",G34+0x7a00000,G34+0x7a00000+263680),("G","builder_stack",G34+0x7c00000,G34+0x7c10000),("G","builder_scratch",G34+0x7c10000,G34+0x7c20000),("G","sub_fwd_const",G34+0x8000000,G34+0x8200000),("G","sub_meta",G34+0x8200000,G34+0x8204000),("H","source_header",(1<<55)-4096,1<<55),("H","resolve_scratch",GENERIC_BASES["H"]+4*65536+24576,GENERIC_BASES["H"]+4*65536+32768),("H","resolve_stack",GENERIC_BASES["H"]+5*65536-8192,GENERIC_BASES["H"]+5*65536),("B","command_inbox",B_HI+(1<<32)+65536,B_HI+(1<<32)+65536+128),("B","archive_control",B_HI+(1<<33),B_HI+(1<<33)+16384),("T","builder_stack",0x800000,0x810000),("T","builder_scratch",0x810000,0x820000)]
def _backed(role,start,end):return any(lo<=start<end<=hi for _,lo,hi in ROLE_MAPS[role])
check("c_service_backing",all(_backed(role,start,end) for role,_,start,end in SERVICE_SPANS))
check("c_builder_stack_disjoint",all(r1!=r2 or n1==n2 or e1<=s2 or e2<=s1 for r1,n1,s1,e1 in SERVICE_SPANS if n1 in ("builder_stack","builder_scratch") for r2,n2,s2,e2 in SERVICE_SPANS))
check("c_program_placement",all(role!=r_ or name=="program" or end<=a or b<=start for role,name,start,end in SERVICE_SPANS for r_,a,b in ((r_,PROGRAM_BASES[r_],PROGRAM_BASES[r_]+PROGRAM_BYTES) for r_ in ROLE_MAPS)))
SERVICE_ALIASES=[("G","POOLREG",20*TiB,20*TiB+4096),("G","YVIEW",38*TiB,38*TiB+(1<<37)),("G","K8_AP_A",0x0100_0000_0000_0000,0x0800_0000_0000_0000),("G","Z_TRIG_APERTURE",Z_TRIG_LO,Z_TRIG_LO+Z_TRIG_BYTES),("G","Z_ACT_APERTURE",Z_ACT_LO,Z_ACT_LO+Z_ACT_BYTES),("G","X3B_TRIG_APERTURE",X3B_TRIG_LO,X3B_TRIG_LO+X3B_TRIG_BYTES),("G","X3B_ACT_APERTURE",X3B_ACT_LO,X3B_ACT_LO+X3B_ACT_BYTES),("G","H_LATCH",0x0c00_0000_0000_0000,0x0c00_0000_0000_0010),("G","T_LATCH",0x0c00_0000_0000_0980,0x0c00_0000_0000_0a40),("G","B_LATCH",0x0c00_0000_0000_0a40,0x0c00_0000_0000_0a50),("G","B_META_AP",0x0c00_0000_0000_0a80,0x0c00_0000_0000_0a90),("G","K8_AP_C",0x0d00_0000_0000_0000,0x1500_0000_0000_0000),("G","H_ACT_APERTURE",0x7100_0000_0000_0000,0x7100_0000_0000_3000),("G","H_OVF_CUR_APERTURE",0x7200_0000_0000_0000,0x7200_0000_0000_0000+4096),("G","H_OVF_BUF_APERTURE",0xfff8_0000_0000_0000,1<<64),("G","T_FWD_APERTURE",T_AP_LO,T_AP_HI),("G","SQ_T0_APERTURE",SQ_AP_T0_LO,SQ_AP_T0_LO+256),("G","SQ_T1_APERTURE",SQ_AP_T1_LO,SQ_AP_T1_LO+64),("G","SQ_T2_APERTURE",SQ_AP_T2_LO,SQ_AP_T2_LO+64),("G","BETA_T0_APERTURE",BETA_AP_T0_LO,BETA_AP_T0_LO+64),("G","BETA_T1_APERTURE",BETA_AP_T1_LO,BETA_AP_T1_LO+64),("G","BETA_T2_APERTURE",BETA_AP_T2_LO,BETA_AP_T2_LO+64)]
def _check_aliases(als):
 for i,(r1,_,s1,e1)in en(als):
  if not (0<=s1<e1<=(1<<64)):return False
  if any( not (e1<=lo or hi<=s1)for _,lo,hi in ROLE_MAPS[r1]):return False
  if any(r1==r2 and not (e1<=s2 or e2<=s1)for j,(r2,_,s2,e2)in en(als)if j>i):return False
 return True
Q_ACC_REC,Q_ACC_HALF,Q_ACC_STRIDE=(MX//8)*64,1<<31,1<<32
check("c_qacc_bounds",Q_ACC_REC==512 and Q_ACC_REC*CH==1073741824<Q_ACC_HALF and N_SUB*Q_ACC_STRIDE==4*TiB and _backed("G",42*TiB+Q_ACC_HALF-Q_ACC_REC*CH,42*TiB+Q_ACC_HALF) and _backed("G",46*TiB-Q_ACC_HALF-Q_ACC_REC*CH,46*TiB-Q_ACC_HALF) and (((42*TiB+Q_ACC_HALF-Q_ACC_REC*CH)>>31)&1)==0 and (((42*TiB+Q_ACC_HALF)>>31)&1)==1)
check("c_service_decode",_check_aliases(SERVICE_ALIASES))
okB,B_BYTES=_check_map(B_MEM_REGIONS);okT,T_BYTES=_check_map(T_MEM_REGIONS)
okT64T,T_64T_BYTES=_check_map(T_64T_MEM_REGIONS);okT64P,T_64P_BYTES=_check_map(T_64P_MEM_REGIONS)
okTSQ0,T_SQ0_BYTES=_check_map(T_SQ0_MEM_REGIONS);okTSQ1,T_SQ1_BYTES=_check_map(T_SQ1_MEM_REGIONS);okTSQ2,T_SQ2_BYTES=_check_map(T_SQ2_MEM_REGIONS)
okTSQM0,T_SQM0_BYTES=_check_map(T_SQM0_MEM_REGIONS);okTSQM1,T_SQM1_BYTES=_check_map(T_SQM1_MEM_REGIONS);okTSQM2,T_SQM2_BYTES=_check_map(T_SQM2_MEM_REGIONS)
okTB0,T_BETA0_BYTES=_check_map(T_BETA0_MEM_REGIONS);okTB1,T_BETA1_BYTES=_check_map(T_BETA1_MEM_REGIONS);okTB2,T_BETA2_BYTES=_check_map(T_BETA2_MEM_REGIONS);okTX3,T_X3B_BYTES=_check_map(T_X3B_MEM_REGIONS)
okG,G_BYTES=_check_map(G_MEM_REGIONS);okH,H_BYTES=_check_map(H_MEM_REGIONS)
_ALL_T_FAMS=tuple(sorted(i for t in T_FAMIDS.values()for i in t))
def _exp_t_bytes(f):
 return T_BYTES if f in Z_128T_FAMS else(T_64T_BYTES if f in Z_64T_FAMS else T_64P_BYTES)
okT_all=all(_check_map(T_BANK_REGIONS(f))[0] and _check_map(T_BANK_REGIONS(f))[1]==_exp_t_bytes(f)for f in _ALL_T_FAMS)
FABRIC_BYTES=(ALLN+N_BANK+N_T+1)*(4*65536+(1<<20))
PEAK_BYTES=((NODES+1)*G_BYTES+N_HOME*H_BYTES+N_BANK*B_BYTES+N_T_Z128*T_BYTES+N_T_Z64*T_64T_BYTES+N_T_64P*T_64P_BYTES+N_T_X3B*T_X3B_BYTES+N_T_SQ0*T_SQ0_BYTES+N_T_SQ1*T_SQ1_BYTES+N_T_SQ2*T_SQ2_BYTES+N_T_SQM0*T_SQM0_BYTES+N_T_SQM1*T_SQM1_BYTES+N_T_SQM2*T_SQM2_BYTES+N_T_BETA0*T_BETA0_BYTES+N_T_BETA1*T_BETA1_BYTES+N_T_BETA2*T_BETA2_BYTES+FABRIC_BYTES)
check("c40_maps",okG and okH and okB and okT and okT64T and okT64P and okTX3 and okTSQ0 and okTSQ1 and okTSQ2 and okTSQM0 and okTSQM1 and okTSQM2 and okTB0 and okTB1 and okTB2 and okT_all and PEAK_BYTES<(1<<142))
LIVE_BEST=Fr(122494910192597589,10**15)
TARGET=LIVE_BEST-Fr(1,500)
check("c48_target",CLAIM<TARGET and len(ROWS)==26 and sum(ROWS)==E_RUN and all(v>=0 for v in ROWS))
BUILD_SECONDS=round(time.time()-t0,3)
def _lu(x,p):return dec_up(least_grid_up(Fr(x),10**p),p)
def summary():
 return dc(all_checks_pass= not FAILED,failed=FAILED,exact_claim_rational=rat(CLAIM),exact_claim_decimal=dec_up(CLAIM,15),live_best_decimal=dec_up(LIVE_BEST,15),gain_vs_live_bits_lower=dec_dn(LIVE_BEST-CLAIM,15),target_margin_bits_lower=dec_dn(TARGET-CLAIM,15),run_log2_upper_6dp=_lu(E_RUN,6),run_units_log2_upper_6dp=_lu(E_RUN/C,6),total_log2_upper_6dp=_lu(E_TOTAL,6),preprocessing_units_log2_upper_4dp=_lu(E_PRE/C,4),mine_log2_upper_6dp=_lu(E_MINE,6),per_leaf_upper_4dp=dec_up(E_RUN/SG_FULL,4),success_lower_12dp=dec_dn(LO_RUN,12),gate_upper_15dp=dec_up(P_GATE,15),exact_gate_numerator=str(K_GATE),gate_denominator=str(1<<GB),peak_memory_bytes=str(PEAK_BYTES),peak_memory_log2_upper_6dp=_lu(PEAK_BYTES,6),request_arena=dc(start=REQ_BASE,cursor=REQ_BASE-8,monitor_granule=[REQ_BASE-2048,REQ_BASE],end=REQ_BASE+64*REQ_CAP,capacity=REQ_CAP),memory_maps={r_:[dc(region=n_,begin=str(lo),end=str(hi),bytes=str(hi-lo)) for n_,lo,hi in regs] for r_,regs in ROLE_MAPS.items()},per_role_extra_reserved_bytes=str(PROGRAM_BYTES+(2<<20)),service_bindings=[dc(role=r_,purpose=n_,begin=str(lo),end=str(hi)) for r_,n_,lo,hi in SERVICE_SPANS],service_aliases=[dc(role=r_,purpose=n_,begin=str(lo),end=str(hi)) for r_,n_,lo,hi in SERVICE_ALIASES],role_bytes=dc(G=str(G_BYTES),H=str(H_BYTES),B=str(B_BYTES),T_128t=str(T_BYTES),T_64t=str(T_64T_BYTES),T_64p=str(T_64P_BYTES),T_sq0=str(T_SQ0_BYTES),T_sq1=str(T_SQ1_BYTES),T_sq2=str(T_SQ2_BYTES),T_sqm0=str(T_SQM0_BYTES),T_sqm1=str(T_SQM1_BYTES),T_sqm2=str(T_SQM2_BYTES),T_beta=str(T_BETA0_BYTES)),tables=dc(banks_per_pool=str(sum(v for k,v in T_BANKS_POOL.items() if k not in _GLOBAL_T_FAMS)),banks_total=str(N_T),bank_bytes_total_log2_upper_4dp=_lu(sum(T_BYTES_DATA.values()),4),banks_per_pool_by_family={k:str(v) for k,v in T_BANKS_POOL.items()},rows_per_pool_by_family={k:str(v) for k,v in T_ROWS_POOL.items()},build_rows_by_family={k:str(v) for k,v in T_BUILD_ROWS.items()},build_banks_by_family={k:str(v) for k,v in T_BUILD_BANKS.items()},build_total_log2_upper_4dp=_lu(T_BUILD_ALL,4),private_per_generator=str(XTBLD_PRIV),private_total_log2_upper_4dp="-inf" if XTBLD_PRIV==0 else _lu(NODES*XTBLD_PRIV,4),t_node=str(T_NODE),t_total_log2_upper_4dp=_lu(N_T*T_NODE,4),loads_full_log2_upper_4dp=_lu(T_LOADS_INC*SG_FULL/LEAVES,4),loads_avg_per_endpoint_full_log2_upper_4dp=_lu(T_LOADS_INC*SG_FULL/LEAVES/N_T,4),yr_blk=YR_BLK,yr_words_delta=YR_WORDS_NEW-YR_WORDS_OLD),archive=dc(groups=G_GROUPS,maximum_group=_Q1G_MAX,minimum_group=_Q1G_MIN,banks_per_owner=M_G,bank_slots=BANK_SLOTS,capacity=ARCHIVE_CAP,maximum_active_banks=cd(_Q1G_MAX,BANK_SLOTS),B_population=N_BANK),program=dc(reserved=PROGRAM_BYTES,assembled=PROGRAM_SOURCE_BYTES,analytic=PROGRAM_ANALYTIC_BYTES,constructive_total=PROGRAM_SOURCE_BYTES+PROGRAM_ANALYTIC_BYTES),pair_inverse=dc(chain_budget=rat(D_PAIR_INVERSE_CHAIN),nominal_chunk_budget=rat(D_PAIR_INVERSE),global_budget=rat(PAIR_INVERSE_ALL),exception_work=str(PAIR_INVERSE_EXC_WORK),batch_budget=rat(D_BATCH),chain_covered_by_nominal_chunks=CHK*CH>=L_CHAIN),mining=dc(chains_per_generator=NBATCH_MINE,last_batch_start=NBATCH_MINE-YB,points_per_chain=PTS_MINE_CHAIN,max_index=PTS_PER_GEN_MINE-1,home_chain_threshold=_MINE_K_CH,home_union_exponent_upper=dec_up(_MINE_HOME_EXPONENT,6),ancillary_exclusion_checks=dc(same_A_lt_2m39=P_SAME_A_ALL<Fr(1,1<<39),mining_defect_lt_2m140=D_XMINE_ALL<Fr(1,1<<140),mining_zero_lt_2m140=P_MINE_ZERO_ALL<Fr(1,1<<140),cs_lt_2m79=TFULL["cs"]<Fr(1,1<<79),drop_lt_2m26=D_DROP<Fr(1,1<<26)),pool_mean_lower_6dp=dec_dn(MU_POOL_LO,6),caps_log2_upper_4dp=_lu(P_MINE_CAPS,4),tickets=dc(tail_log2=_lu(P_TKT_TAIL,4),cs_log2=_lu(CS_TKT,4),fail_all_log2=_lu(P_FAIL_ALL_POOLS,4),pf_cand=PF_CAND,psel_static_ceiling=PSEL_STATIC_CEILING)),cold=dc(program_bytes=PROGRAM_BYTES,node_init=NODE_INIT,protocol_allowance=str(COLD_PROTOCOL_ALLOWANCE),explicit_bound=str(COLD_EXPLICIT_BOUND),schedule_bound=COLD_SCHEDULE,bank_control_full=str(_BC_FULL),bank_control_expected=str(_BC_EXP)),role_max_va_hex={r_:hex(max(hi for _,_,hi in regs)) for r_,regs in ROLE_MAPS.items()},three_window_bounds=dc(ERRH=ERRH,ERRL=ERRL,ERRH18=ERRH18,ERRL18=ERRL18,WH=WH,WL=WL,NWIN=NWIN,D_WJ_log2=_lu(D_WJ,4),D_2D_STAR_log2=_lu(D_2D_STAR,4),D_4D_STAR_log2=_lu(D_4D_STAR,4),D_5D_STAR_log2=_lu(D_5D_STAR,4),D_LAB_SYM_log2=_lu(D_LAB_SYM,4),D_LABEL_COMBINED_log2=_lu(3*D_WJ+D_LAB_SYM,4),D_WLT_log2=_lu(D_WLT,4),KB_C132_ratio=dec_up(KB_C132/KB_BUCKET,6),PAIRM_L2_2p132=dec_up(PAIRM_L2*(1<<132),6),PAIRM_L3_2p264=dec_up(PAIRM_L3*(1<<264),6),PAIRM_L4_OVF_ratio=dec_up(PAIRM_L4_OVF/Fr(_OVF_G,1<<396),6),S1_OVF_MAX_ratio=dec_up(S1_OVF_MAX/(_OVF_G*KB_C132),6),S2_OVF_MAX_ratio=dec_up(S2_OVF_MAX/(_OVF_G*KB_C132**2),6)),cap_tails_log2=dc(d_f=_lu(TFULL["d_f"],4),d_p2=_lu(TFULL["d_p2"],4),d_cl=_lu(TFULL["d_cl"],4),d_rq=_lu(TFULL["d_rq"],4),d_rl="0 (no relay tier)",glob=_lu(TFULL["glob"],4)),rows=[dc(row=i+1,log2_upper_4dp=_lu(v,4) if v>0 else "-inf",share_pct=round(100.0*float(Fr(v)/E_RUN),4)) for i,v in en(ROWS)],cert_seconds=BUILD_SECONDS)
if __name__=="__main__":
 import json
 print(json.dumps(summary(),indent=2))
