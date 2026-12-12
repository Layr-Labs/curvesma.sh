"""ls64_ntt_verifiers.py: Verbatim live AArch64 +ls64 emulators for 2^49 Signed-Shoup NTT3, emit_id_ls64, LA SpMV, 4-stage Barrett row_red5_mid_z12, mont3/4_cios, & bmul_6_l1.""";import math,random,re;from decimal import Decimal,localcontext;from fractions import Fraction as F;M64=(1<<64)-1;S63=1<<63;M32=0xFFFFFFFF;_s64=lambda v:(v&M64)-(1<<64)if(v&M64)>=S63 else(v&M64);_CC={}
def _xb(kt,nm,mp=None):
 m=re.search(rf"```asm\n; kernel: {re.escape(nm)} [^\n]*\n(.*?)```",kt,flags=re.S);assert m;out=[]
 for ln in m.group(1).splitlines():
  s=ln.split(";")[0].strip()
  if not s:continue
  if mp and not s.endswith(":"):
   for k in sorted(mp,key=len,reverse=True):s=re.sub(rf"\b{re.escape(k)}\b",mp[k],s)
  out.append(s)
 return out
def _pr(t):
 if t in("xzr","wzr"):return 32,0
 if t=="sp":return 31,0
 return int(t[1:]),(1 if t[0]=="w" else 0)
def _comp(lines):
 key=tuple(lines);c=_CC.get(key)
 if c is not None:return c
 raw_ins=[];lbs={}
 for s in lines:
  if s.endswith(":"):lbs[s[:-1]]=len(raw_ins);continue
  p=s.replace("["," [ ").replace("]"," ] ").replace(","," ").split();raw_ins.append((p[0],p[1:],s))
 ins=[]
 for op,a,raw in raw_ins:
  if op=="ret":ins.append((0,))
  elif op=="ld64b":ins.append((1,int(a[0][1:]),_pr(a[2])[0]))
  elif op=="st64b":ins.append((2,int(a[0][1:]),_pr(a[2])[0]))
  elif op=="staddb":ins.append((3,_pr(a[0])[0],_pr(a[2])[0]))
  elif op in("ldp","stp"):
   r0,r1,rb=_pr(a[0])[0],_pr(a[1])[0],_pr(a[3])[0];po=(a[4]=="]");pre=(not po and len(a)>6 and a[6]=="!");o=0 if po else int(a[4][1:],0);pi=(int(a[5][1:],0)if po and len(a)>5 else 0);ins.append((4 if op=="ldp" else 5,r0,r1,rb,o,pre,pi))
  elif op in("ldr","str","ldrb"):
   r0,w0=_pr(a[0]);rb=_pr(a[2])[0];po=(a[3]=="]");o=0 if po else int(a[3][1:],0);pi=(int(a[4][1:],0)if po and len(a)>4 else 0);ins.append((6 if op=="ldr" else(7 if op=="str" else 8),r0,w0,rb,o,pi))
  elif op=="mov":r0,w0=_pr(a[0]);is_i=a[1].startswith("#");ins.append((9,r0,w0,is_i,int(a[1][1:],0)if is_i else _pr(a[1])[0]))
  elif op=="add":
   r0,w0=_pr(a[0]);r1=_pr(a[1])[0]
   if a[2].startswith("#"):ins.append((10,r0,w0,r1,int(a[2][1:],0)))
   else:
    r2=_pr(a[2])[0];sh=0 if len(a)<=3 else(int(a[4][1:],0)if a[3]=="lsl" else-int(a[4][1:],0));ins.append((11,r0,w0,r1,r2,sh))
  elif op in("adds","adcs"):r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((12 if op=="adds" else 13,r0,w0,r1,is_i,int(a[2][1:],0)if is_i else _pr(a[2])[0]))
  elif op=="adc":ins.append((14,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="sub":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((15,r0,w0,r1,is_i,int(a[2][1:],0)if is_i else _pr(a[2])[0]))
  elif op in("subs","sbcs","cmp"):
   if op=="cmp":r0,w0,r1,s2=32,0,_pr(a[0])[0],a[1]
   else:r0,w0=_pr(a[0]);r1,s2=_pr(a[1])[0],a[2]
   is_i=s2.startswith("#");ins.append((17 if op=="sbcs" else 16,r0,w0,r1,is_i,int(s2[1:],0)if is_i else _pr(s2)[0]))
  elif op=="sbc":ins.append((18,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="csel":cc={"lt":0,"ge":1,"hs":2,"lo":3,"eq":4}[a[3]];r0,w0=_pr(a[0]);ins.append((19,r0,w0,_pr(a[1])[0],_pr(a[2])[0],cc))
  elif op=="mul":ins.append((20,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="smulh":ins.append((21,_pr(a[0])[0],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="umulh":ins.append((22,_pr(a[0])[0],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="msub":ins.append((23,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0],_pr(a[3])[0]))
  elif op=="and":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((24,r0,w0,r1,is_i,int(a[2][1:],0)if is_i else _pr(a[2])[0]))
  elif op=="orr":
   r0,w0=_pr(a[0]);r1=_pr(a[1])[0];r2=_pr(a[2])[0];sh=int(a[4][1:],0)if len(a)>3 and a[3]=="lsr" else 0;ins.append((25,r0,w0,r1,r2,sh))
  elif op=="eor":ins.append((26,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="lsl":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((27,r0,w0,r1,is_i,(int(a[2][1:],0)&63)if is_i else _pr(a[2])[0]))
  elif op=="lsr":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((33,r0,w0,r1,is_i,(int(a[2][1:],0)&63)if is_i else _pr(a[2])[0]))
  elif op=="asr":ins.append((28,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],int(a[2][1:],0)&63))
  elif op=="clz":ins.append((29,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0]))
  elif op in("b","b.ne","b.eq","b.hs","b.lo"):tk={"b":0,"b.ne":1,"b.eq":2,"b.hs":3,"b.lo":4}[op];ins.append((30,tk,lbs.get(a[0],-1),a[0]))
  elif op in("tbz","tbnz"):ins.append((31,1 if op=="tbnz" else 0,_pr(a[0])[0],int(a[1][1:],0),lbs.get(a[2],-1),a[2]))
  elif op in("cbz","cbnz"):ins.append((32,1 if op=="cbnz" else 0,_pr(a[0])[0],lbs.get(a[1],-1),a[1]))
  else:raise ValueError(raw)
 res=(tuple(ins),lbs);_CC[key]=res;return res
def _emu(lines,regs,mem,stops=None,ms=5000000,sb2=None,stop_lbl=None):
 ins,lbs=_comp(lines);nins=len(ins);R=[0]*33
 for k,v in regs.items():R[31 if k=="sp" else int(k[1:])]=v&M64
 stp=set(stops)if stops else None;stop_pc=lbs[stop_lbl]if stop_lbl else-1;mg=mem.get;pc=st=Z=N=C=V=0;m64=M64;s63=S63;t64=1<<64
 while pc<nins:
  if pc==stop_pc:break
  t=ins[pc];pc+=1;st+=1
  if st>ms:raise AssertionError(f"step_limit {st}")
  op=t[0]
  if op==11:
   r0,w0,r1,r2,sh=t[1],t[2],t[3],t[4],t[5];v2=R[r2]
   if sh>0:v2<<=sh
   elif sh<0:v2>>=-sh
   if r0<32:R[r0]=(R[r1]+v2)&(M32 if w0 else m64)
  elif op==10:
   r0,w0,r1,iv=t[1],t[2],t[3],t[4]
   if r0<32:R[r0]=(R[r1]+iv)&(M32 if w0 else m64)
  elif op==15:
   r0,w0,r1,is_i,v=t[1],t[2],t[3],t[4],t[5]
   if r0<32:R[r0]=(R[r1]-(v if is_i else R[v]))&(M32 if w0 else m64)
  elif op==20:
   r0,w0,r1,r2=t[1],t[2],t[3],t[4]
   if r0<32:R[r0]=(R[r1]*R[r2])&(M32 if w0 else m64)
  elif op==21:
   r0,r1,r2=t[1],t[2],t[3];v1=R[r1];v2=R[r2]
   if v1>=s63:v1-=t64
   if v2>=s63:v2-=t64
   if r0<32:R[r0]=((v1*v2)>>64)&m64
  elif op==22:
   r0,r1,r2=t[1],t[2],t[3]
   if r0<32:R[r0]=((R[r1]*R[r2])>>64)&m64
  elif op==23:
   r0,w0,r1,r2,r3=t[1],t[2],t[3],t[4],t[5]
   if r0<32:R[r0]=(R[r3]-R[r1]*R[r2])&(M32 if w0 else m64)
  elif op==1:
   r0,rb=t[1],t[2];ad=R[rb]
   if ad&63:raise AssertionError(f"unal64 {ad:#x}")
   R[r0]=mg(ad,0);R[r0+1]=mg(ad+8,0);R[r0+2]=mg(ad+16,0);R[r0+3]=mg(ad+24,0);R[r0+4]=mg(ad+32,0);R[r0+5]=mg(ad+40,0);R[r0+6]=mg(ad+48,0);R[r0+7]=mg(ad+56,0)
  elif op==2:
   r0,rb=t[1],t[2];ad=R[rb]
   if ad&63:raise AssertionError(f"unal64 {ad:#x}")
   mem[ad]=R[r0];mem[ad+8]=R[r0+1];mem[ad+16]=R[r0+2];mem[ad+24]=R[r0+3];mem[ad+32]=R[r0+4];mem[ad+40]=R[r0+5];mem[ad+48]=R[r0+6];mem[ad+56]=R[r0+7]
  elif op==3:ad=R[t[2]];sb2[ad]=(sb2.get(ad,0)+(R[t[1]]&255))&255
  elif op==4:
   r0,r1,rb,o,pre,pi=t[1],t[2],t[3],t[4],t[5],t[6];ad=R[rb]
   if pre:ad=(ad+o)&m64;R[rb]=ad;o=0
   a0=ad+o
   if a0&7:raise AssertionError(f"unal {a0:#x}")
   if r0<32:R[r0]=mg(a0,0)
   if r1<32:R[r1]=mg(a0+8,0)
   if pi:R[rb]=(ad+pi)&m64
  elif op==5:
   r0,r1,rb,o,pre,pi=t[1],t[2],t[3],t[4],t[5],t[6];ad=R[rb]
   if pre:ad=(ad+o)&m64;R[rb]=ad;o=0
   a0=ad+o
   if a0&7:raise AssertionError(f"unal {a0:#x}")
   mem[a0]=R[r0];mem[a0+8]=R[r1]
   if pi:R[rb]=(ad+pi)&m64
  elif op==6:
   r0,rb,o,pi=t[1],t[3],t[4],t[5];ad=R[rb];a0=ad+o
   if a0&7:raise AssertionError(f"unal {a0:#x}")
   if r0<32:R[r0]=mg(a0,0)
   if pi:R[rb]=(ad+pi)&m64
  elif op==7:
   r0,rb,o,pi=t[1],t[3],t[4],t[5];ad=R[rb];a0=ad+o
   if a0&7:raise AssertionError(f"unal {a0:#x}")
   mem[a0]=R[r0]
   if pi:R[rb]=(ad+pi)&m64
  elif op==8:
   r0,w0,rb,o,pi=t[1],t[2],t[3],t[4],t[5];ad=R[rb];a0=ad+o
   if r0<32:R[r0]=(mg(a0&~7,0)>>(8*(a0&7)))&255
   if pi:R[rb]=(ad+pi)&m64
  elif op==16 or op==17:
   r0,w0,r1,is_i,v=t[1],t[2],t[3],t[4],t[5];v1=R[r1];v2=v if is_i else R[v];sm=v1+(v2^m64)+(C if op==17 else 1);r=sm&m64;C=1 if sm>=t64 else 0;Z=1 if r==0 else 0;N=1 if r>=s63 else 0;V=1 if((v1^v2)&(v1^r))>=s63 else 0
   if r0<32:R[r0]=r&(M32 if w0 else m64)
  elif op==12 or op==13:
   r0,w0,r1,is_i,v=t[1],t[2],t[3],t[4],t[5];v1=R[r1];v2=v if is_i else R[v];sm=v1+v2+(C if op==13 else 0);r=sm&m64;C=1 if sm>=t64 else 0;Z=1 if r==0 else 0;N=1 if r>=s63 else 0;V=1 if((v1^r)&(v2^r))>=s63 else 0
   if r0<32:R[r0]=r&(M32 if w0 else m64)
  elif op==14:
   r0,w0,r1,r2=t[1],t[2],t[3],t[4]
   if r0<32:R[r0]=(R[r1]+R[r2]+C)&(M32 if w0 else m64)
  elif op==18:
   r0,w0,r1,r2=t[1],t[2],t[3],t[4]
   if r0<32:R[r0]=(R[r1]+(R[r2]^m64)+C)&(M32 if w0 else m64)
  elif op==19:
   r0,w0,r1,r2,cc=t[1],t[2],t[3],t[4],t[5];ok=(N!=V)if cc==0 else((N==V)if cc==1 else((C==1)if cc==2 else((C==0)if cc==3 else(Z==1))))
   if r0<32:R[r0]=(R[r1]if ok else R[r2])&(M32 if w0 else m64)
  elif op==9:
   r0,w0,is_i,v=t[1],t[2],t[3],t[4]
   if r0<32:R[r0]=(v if is_i else R[v])&(M32 if w0 else m64)
  elif op==24:
   r0,w0,r1,is_i,v=t[1],t[2],t[3],t[4],t[5]
   if r0<32:R[r0]=(R[r1]&(v if is_i else R[v]))&(M32 if w0 else m64)
  elif op==25:
   r0,w0,r1,r2,sh=t[1],t[2],t[3],t[4],t[5]
   if r0<32:R[r0]=(R[r1]|(R[r2]>>sh))&(M32 if w0 else m64)
  elif op==26:
   r0,w0,r1,r2=t[1],t[2],t[3],t[4]
   if r0<32:R[r0]=(R[r1]^R[r2])&(M32 if w0 else m64)
  elif op==27:
   r0,w0,r1,is_i,v=t[1],t[2],t[3],t[4],t[5]
   if r0<32:R[r0]=(R[r1]<<(v if is_i else(R[v]&63)))&(M32 if w0 else m64)
  elif op==33:
   r0,w0,r1,is_i,v=t[1],t[2],t[3],t[4],t[5]
   if r0<32:R[r0]=(R[r1]>>(v if is_i else(R[v]&63)))&(M32 if w0 else m64)
  elif op==28:
   r0,w0,r1,sh=t[1],t[2],t[3],t[4];v1=R[r1]
   if v1>=s63:v1-=t64
   if r0<32:R[r0]=(v1>>sh)&(M32 if w0 else m64)
  elif op==29:
   r0,w0,r1=t[1],t[2],t[3];v1=R[r1]
   if r0<32:R[r0]=(64 if v1==0 else 64-v1.bit_length())&(M32 if w0 else m64)
  elif op==30:
   tk,tg,ln=t[1],t[2],t[3]
   if tk==0 or(tk==1 and not Z)or(tk==2 and Z)or(tk==3 and C)or(tk==4 and not C):
    if stp and ln in stp:break
    pc=tg
  elif op==31:
   nz,r0,bt,tg,ln=t[1],t[2],t[3],t[4],t[5]
   if((R[r0]>>bt)&1)==nz:
    if stp and ln in stp:break
    pc=tg
  elif op==32:
   nz,r0,tg,ln=t[1],t[2],t[3],t[4]
   if(R[r0]!=0 if nz else R[r0]==0):
    if stp and ln in stp:break
    pc=tg
  elif op==0:break
 return st,R[:32]
def _sp(w,p):
 ws=w-p if w>p//2 else w;wh=((ws<<64)+(p>>1))//p;assert abs((ws<<64)-wh*p)<=p//2 and-(1<<63)<=wh<(1<<63);return ws&M64,wh&M64
def _ptw(mem,ptr,vals,p):
 for v in vals:ws,wh=_sp(v,p);mem[ptr]=ws;mem[ptr+8]=wh;ptr+=16
 return ptr
def _prm(p):
 fs=[];t=p-1;d=2
 while d*d<=t:
  if t%d==0:
   fs.append(d)
   while t%d==0:t//=d
  d+=1
 if t>1:fs.append(t)
 return next(g for g in range(2,p)if all(pow(g,(p-1)//f,p)!=1 for f in fs))
def verify_ss_ntt3_live(kt,ps):
 assert len(ps)==3 and math.log2(ps[0]*ps[1]*ps[2])>181.16;T64=1<<64;D=1<<48;mx_dit=0;mx_dif=0
 for p in ps:
  assert(p-1)%(3*(1<<49))==0 and((1<<63)-1)/p>6.04 and(12.0*p)/T64>=0.972 and pow(2,p-1,p)==1 and pow(3,p-1,p)==1;hp=p//2
  for ws in(-hp,-hp+1,-2,-1,0,1,2,hp-1,hp):
   w=ws%p;ws2,whu=_sp(w,p);wh=_s64(whu);assert _s64(ws2)==ws;cs=[0,1,-1,p-1,1-p,6*p,-6*p,(T64+12)//13]
   if wh:q0=(T64+abs(wh)-1)//abs(wh);cs+=[q0,-q0,q0-1,1-q0]
   for a in cs:
    if abs(a)>6*p:continue
    r=a*ws-((a*wh)>>64)*p;B=F(abs(a),p);assert r%p==(a*w)%p and-B*p/24<=r<(1+B/24)*p
  LIM=((S63-1)*D)//p;dc_lo=((T64-12*p)*D)//T64;dc_hi=((T64-12*p)*D+T64-1)//T64;ks_hi=((p-1)*D+2*T64-1)//(2*T64);assert ks_hi*24<D;ai=lambda x,y:(x[0]+y[0],x[1]+y[1]);si=lambda x,y:(x[0]-y[1],x[1]-y[0]);hu=lambda*xs:(min(x[0]for x in xs),max(x[1]for x in xs));ma=lambda x:max(-x[0],x[1])
  def cl(x):
   lo=-((-x[0]*dc_hi+D-1)//D)if x[0]<0 else(x[0]*dc_lo)//D;hi=(x[1]*dc_hi+D-1)//D+D if x[1]>=0 else-(((-x[1])*dc_lo)//D)+D;return(lo,hi)
  def ms(x):e=(ma(x)*ks_hi+D-1)//D;return(-e,D+e)
  I0=(0,(((T64-1)*(T64-(T64//p)*p))*D+T64*p-1)//(T64*p)+D);assert I0[1]<2*D
  def _dit_iv(I,r3,k2):
   if r3:a0=cl(I);t1=ms(I);t2=ms(I);df=si(t1,t2);sm=ai(t1,t2);m=ai(a0,ms(sm));dj=ms(df);I=hu(ai(a0,sm),ai(m,dj),si(m,dj));assert ma(I)<=LIM
   if k2&1:t1=ms(I);I=hu(ai(I,t1),si(I,t1));assert ma(I)<=LIM
   ci=0 if(r3 and(k2&1))else 1
   for _ in range(k2//2):t1=ms(I);t2=ms(I);t3=ms(I);s1=si(t1,t3);j1=ms(ai(t1,t3));a0=cl(I)if ci==0 else I;u0=si(a0,t2);u1=ai(a0,t2);I=hu(ai(u0,s1),si(u0,s1),ai(u1,j1),si(u1,j1));assert ma(I)<=LIM;ci^=1
   return I
  def _dif_iv(Is,r3,k2):
   for _ in range(k2//2):s0=ai(Is,Is);d0=si(Is,Is);s1=ai(Is,Is);d1=si(Is,Is);j1=ms(d1);ts=(ai(s0,s1),si(s0,s1),ai(d0,j1),si(d0,j1));assert all(ma(z)<=LIM for z in ts);Is=hu(cl(ts[0]),ms(ts[1]),ms(ts[2]),ms(ts[3]))
   if k2&1:s=ai(Is,Is);d=si(Is,Is);assert ma(s)<=LIM and ma(d)<=LIM;Is=hu(cl(s),ms(d))
   if r3:df=si(Is,Is);sm=ai(Is,Is);m=ai(Is,ms(sm));dj=ms(df);ts=(ai(Is,sm),ai(m,dj),si(m,dj));assert all(ma(z)<=LIM for z in ts);Is=hu(cl(ts[0]),ms(ts[1]),ms(ts[2]))
   return Is
  for r3 in(0,1):
   for k2 in range(4,50):
    I=_dit_iv(I0,r3,k2);mI=ma(I);mx_dit=max(mx_dit,mI);assert mI*mI*p*p<(1<<127)*D*D;bp=(mI*mI*p+D*T64-1)//(D*T64)+(D>>1);assert bp<=LIM;Is=_dif_iv(ms((-bp,bp)),r3,k2);assert Is[0]>-D and Is[1]<2*D;mx_dif=max(mx_dif,ma(Is));assert ma(ms(I))<2*D and ma(ms(Is))<2*D
  for r31,r32 in((0,0),(1,0),(0,1)):
   for k1 in range(3,26):
    I1=_dit_iv(I0,r31,k1);Itw=ms(I1);assert ma(Itw)<2*D
    for k2 in(3,4,24,25):
     I2=_dit_iv(Itw,r32,k2);m2=ma(I2);assert m2*m2*p*p<(1<<127)*D*D;bp2=(m2*m2*p+D*T64-1)//(D*T64)+(D>>1);assert bp2<=LIM;Is1=_dif_iv(ms((-bp2,bp2)),r32,k2);assert Is1[0]>-D and Is1[1]<2*D;Ist=ms(Is1);assert ma(Ist)<2*D;Is2=_dif_iv(Ist,r31,k1);assert Is2[0]>-D and Is2[1]<2*D
 nms=("ntt_in_red_ls64","ntt_scale_ls64","ntt_ss_r4_dit_c_ls64","ntt_ss_r4_dit_nc_ls64","ntt_ss_r4_dif_c_ls64","ntt_ss_r4_dit_m4","ntt_ss_r4_dit_m1","ntt_ss_r4_dif_m1","ntt_ss_r4_dif_m4","ntt_pwise_mont_ls64","ntt_ss_r2_dit","ntt_ss_r2_dif","ntt_ss_r3_dit","ntt_ss_r3_dif","ntt_crt3_garner","ntt_unpack56_ls64","ntt_crt3_garner56","ntt_repack56_ls64","ntt_unpack48_ls64","ntt_crt3_garner48","ntt_repack48_ls64","ntt_4step_tw_tpose8x8_ls64","ntt_4step_tpose8x8_ls64","ntt_4step_tile_stream_ls64");B={nm:_xb(kt,nm)for nm in nms};gs=[_prm(p)for p in ps];mxr=0.0;p0,p1,p2=ps;p01=p0*p1
 def _st_plan(N):
  r3=(N%3==0);n2=N//3 if r3 else N;k2=n2.bit_length()-1;odd=(k2&1)==1;st=[];ex=[0];cS=N
  if r3:st.append(("r3",cS//3,list(ex)));ex=[e//3+k*(N//3)for e in ex for k in(0,1,2)];cS//=3
  if odd:st.append(("r2",cS//2,list(ex)));ex=[e//2+k*(N//2)for e in ex for k in(0,1)];cS//=2
  while cS>1:st.append(("r4",cS//4,list(ex)));ex=[e//4+k*(N//4)for e in ex for k in(0,1,2,3)];cS//=4
  return r3,k2,odd,st
 def _fw(mm,ab,N,r3,odd,st,p,wN,J,W3,s0,s1,tw):
  oo=0;r4i=1 if(r3 and odd)else 0;i2=(p+1)//2;Jp=_sp(J,p)
  for kd,m,el in st:
   if kd=="r3":
    cs,cd=(-i2)%p,(W3+i2)%p
    for gi,e in enumerate(el):w=pow(wN,e//3,p);_ptw(mm,tw,(w,(w*w)%p,cs,cd),p);gb=ab+8*gi*3*m;oo+=_emu(B["ntt_ss_r3_dit"],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x26":tw,"x27":m},mm)[0]
   elif kd=="r2":
    for gi,e in enumerate(el):ws,wh=_sp(pow(wN,e//2,p),p);gb=ab+8*gi*2*m;oo+=_emu(B["ntt_ss_r2_dit"],{"x16":ws,"x17":wh,"x19":p,"x20":gb,"x21":gb+8*m,"x27":m},mm)[0]
   elif m>=8:
    kn="ntt_ss_r4_dit_nc_ls64" if(r4i%2==0)else "ntt_ss_r4_dit_c_ls64";r4i+=1
    for gi,e in enumerate(el):w=pow(wN,e//4,p);w2=(w*w)%p;_ptw(mm,tw,(w,(-w2)%p,(-(w2*w))%p,J),p);gb=ab+8*gi*4*m;oo+=_emu(B[kn],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x23":gb+24*m,"x24":s0,"x25":s1,"x26":tw,"x27":m},mm)[0]
   else:
    ptr=tw
    for e in el:w=pow(wN,e//4,p);w2=(w*w)%p;ptr=_ptw(mm,ptr,(w,(-w2)%p,(-(w2*w))%p),p)
    kn="ntt_ss_r4_dit_m4" if m==4 else "ntt_ss_r4_dit_m1";tr="x22" if m==4 else "x23";oo+=_emu(B[kn],{"x19":p,"x20":ab,tr:tw,"x24":Jp[0],"x25":Jp[1],"x26":12,"x27":N},mm)[0]
  return oo
 def _iv(mm,ab,N,st,p,wNi,Ji,W3i,s0,s1,tw):
  oo=0;i2=(p+1)//2;Jip=_sp(Ji,p)
  for kd,m,el in reversed(st):
   if kd=="r4" and m<8:
    ptr=tw
    for e in el:w=pow(wNi,e//4,p);w2=(w*w)%p;ptr=_ptw(mm,ptr,(w,w2,(w2*w)%p),p)
    kn="ntt_ss_r4_dif_m4" if m==4 else "ntt_ss_r4_dif_m1";tr="x22" if m==4 else "x23";oo+=_emu(B[kn],{"x19":p,"x20":ab,tr:tw,"x24":Jip[0],"x25":Jip[1],"x26":12,"x27":N},mm)[0]
   elif kd=="r4":
    for gi,e in enumerate(el):w=pow(wNi,e//4,p);w2=(w*w)%p;_ptw(mm,tw,(w,w2,(w2*w)%p,Ji),p);gb=ab+8*gi*4*m;oo+=_emu(B["ntt_ss_r4_dif_c_ls64"],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x23":gb+24*m,"x24":s0,"x25":s1,"x26":tw,"x27":m},mm)[0]
   elif kd=="r2":
    for gi,e in enumerate(el):ws,wh=_sp(pow(wNi,e//2,p),p);gb=ab+8*gi*2*m;oo+=_emu(B["ntt_ss_r2_dif"],{"x16":ws,"x17":wh,"x19":p,"x20":gb,"x21":gb+8*m,"x26":12,"x27":m},mm)[0]
   else:
    cs,cd=(-i2)%p,(W3i+i2)%p
    for gi,e in enumerate(el):w=pow(wNi,e//3,p);_ptw(mm,tw,(w,(w*w)%p,cs,cd),p);gb=ab+8*gi*3*m;oo+=_emu(B["ntt_ss_r3_dif"],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x26":tw,"x27":m},mm)[0]
  return oo
 def _crt3(mm,ct,bO,bP,N,kn="ntt_crt3_garner"):
  mm[ct]=p2
  for o,v,md in((8,pow(p0,-1,p1),p1),(24,p0%p2,p2),(40,pow(p01%p2,-1,p2),p2)):_ptw(mm,ct+o,(v,),md)
  mm[ct+56]=p01&M64;mm[ct+64]=p01>>64;mm[ct+72]=0;return _emu(B[kn],{"x19":bO,"x20":bP[0],"x21":bP[1],"x22":bP[2],"x23":N,"x24":0,"x25":0,"x26":ct,"x27":p0,"x28":p1},mm)[0]
 max_s56_std=0.0;max_s56_rt=0.0;max_s48_std=0.0;max_s48_rt=0.0
 for bits,Ns in((64,(32,48,64,96,128,192,256)),(56,(48,64,192,256)),(48,(48,64,192,256))):
  for N in Ns:
   rng=random.Random(20261206+N+bits);gb=rng.getrandbits;Av=[gb(bits)for _ in range(N//2)]+[0]*(N//2);Bv=[gb(bits)for _ in range(N//2)]+[0]*(N//2);rf=[0]*N
   for i in range(N//2):
    for j in range(N//2):rf[i+j]+=Av[i]*Bv[j]
   mem={};bA,bB,bO,bPk=0x10000,0x20000,0xb0000,0xd0000;bP=[0x30000,0x40000,0x50000];bQ=[0x60000,0x70000,0x80000];s0,s1,tw,ct=0x90000,0x90100,0xa0000,0xc0000
   ops=0;r3,k2,odd,st=_st_plan(N);A_int=sum(Av[i]<<(bits*i)for i in range(N//2));B_int=sum(Bv[i]<<(bits*i)for i in range(N//2))
   if bits==64:
    for i in range(N):mem[bA+8*i]=Av[i];mem[bB+8*i]=Bv[i]
   else:
    assert N%8==0;nw=(N*bits)//64;up_k=f"ntt_unpack{bits}_ls64"
    for w in range(nw):mem[bA+8*w]=(A_int>>(64*w))&M64;mem[bB+8*w]=(B_int>>(64*w))&M64
    o_upA=_emu(B[up_k],{"x20":bA,"x21":bP[0],"x22":bP[1],"x23":bP[2],"x27":N},mem)[0];o_upB=_emu(B[up_k],{"x20":bB,"x21":bQ[0],"x22":bQ[1],"x23":bQ[2],"x27":N},mem)[0];ops+=o_upA+o_upB
    for pi in range(3):
     for i in range(N):assert mem[bP[pi]+8*i]==Av[i]and mem[bQ[pi]+8*i]==Bv[i]
   for pi,p in enumerate(ps):
    wN=pow(gs[pi],(p-1)//N,p);wNi=pow(wN,-1,p);J=pow(wN,N//4,p);Ji=pow(J,-1,p);W3=pow(wN,N//3,p)if r3 else 1;W3i=pow(W3,-1,p)if r3 else 1
    if bits==64:
     mu=(1<<64)//p
     for src,dst in((bA,bP[pi]),(bB,bQ[pi])):ops+=_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":src,"x21":dst,"x27":N},mem)[0]
    for ab in(bP[pi],bQ[pi]):ops+=_fw(mem,ab,N,r3,odd,st,p,wN,J,W3,s0,s1,tw)
    ops+=_emu(B["ntt_pwise_mont_ls64"],{"x19":p,"x20":bP[pi],"x21":bQ[pi],"x22":pow(p,-1,1<<64),"x23":N},mem)[0];scs,sch=_sp((pow(N,-1,p)*((1<<64)%p))%p,p);ops+=_emu(B["ntt_scale_ls64"],{"x16":scs,"x17":sch,"x19":p,"x20":bP[pi],"x27":N},mem)[0];ops+=_iv(mem,bP[pi],N,st,p,wNi,Ji,W3i,s0,s1,tw)
    for i in range(N):gv=_s64(mem[bP[pi]+8*i]);assert abs(gv)<2*p and gv%p==rf[i]%p
   if bits==64:
    ops+=_crt3(mem,ct,bO,bP,N,"ntt_crt3_garner");assert sum(mem[bO+8*i]<<(64*i)for i in range(N))==A_int*B_int
   else:
    o_gb=_crt3(mem,ct,bO,bP,N,f"ntt_crt3_garner{bits}");assert all(0<=mem[bO+8*i]<(1<<bits)for i in range(N));assert sum(mem[bO+8*i]<<(bits*i)for i in range(N))==A_int*B_int;o_rp=_emu(B[f"ntt_repack{bits}_ls64"],{"x20":bO,"x21":bPk,"x27":N},mem)[0];assert sum(mem[bPk+8*w]<<(64*w)for w in range((N*bits)//64))==A_int*B_int;ops+=o_gb+o_rp;sb_std=(o_upA+o_upB+(o_gb-64*N)+o_rp)/N;sb_rt=(o_upA+2*(o_gb-64*N)+2*o_rp)/N;assert sb_std<=40.0 and sb_rt<=60.0
    if bits==56:max_s56_std=max(max_s56_std,sb_std);max_s56_rt=max(max_s56_rt,sb_rt)
    else:max_s48_std=max(max_s48_std,sb_std);max_s48_rt=max(max_s48_rt,sb_rt)
   mod=N*(27.50*k2+(16.0 if odd else 0.0)+(86.0 if r3 else 0.0)+(144.0 if bits==64 else 168.0));assert ops<=mod;mxr=max(mxr,ops/mod)
 rng4=random.Random(20261209);N4=256;gb4=rng4.getrandbits;A4=[gb4(64)for _ in range(128)]+[0]*128;B4=[gb4(64)for _ in range(128)]+[0]*128;m4={};bA4,bB4,bO4,bT4,sT4,tw4,twh4,tws4,ct4=0x10000,0x20000,0x100000,0x90000,0x98000,0xa0000,0xb0000,0xc0000,0xd0000;bP4=[0x30000,0x40000,0x50000];bQ4=[0x60000,0x70000,0x80000]
 for i in range(N4):m4[bA4+8*i]=A4[i];m4[bB4+8*i]=B4[i]
 perm16=tuple(4*(i%4)+(i//4)for i in range(16));ops4_tp=0;r316,k216,odd16,st16=_st_plan(16)
 def _tp16(src,dst,p_tw=None):
  oo=0
  for tr in(0,1):
   for tc in(0,1):
    sa=src+1024*tr+64*tc;da=dst+1024*tc+64*tr
    if p_tw is None:oo+=_emu(B["ntt_4step_tpose8x8_ls64"],{"x20":sa,"x21":sT4,"x22":128,"x27":8},m4)[0]
    else:ti=512*(2*tr+tc);oo+=_emu(B["ntt_4step_tw_tpose8x8_ls64"],{"x19":p_tw,"x20":sa,"x21":sT4,"x22":128,"x24":twh4+ti,"x25":tws4+ti,"x27":8},m4)[0]
    oo+=_emu(B["ntt_4step_tile_stream_ls64"],{"x21":sT4,"x23":da,"x26":128,"x27":8},m4)[0]+16
  return oo
 for pi,p in enumerate(ps):
  mu=(1<<64)//p;wN=pow(gs[pi],(p-1)//N4,p);wNi=pow(wN,-1,p);w16=pow(wN,16,p);w16i=pow(wNi,16,p);J=pow(w16,4,p);Ji=pow(J,-1,p)
  for src,dst in((bA4,bP4[pi]),(bB4,bQ4[pi])):_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":src,"x21":dst,"x27":N4},m4)
  for tr in(0,1):
   for tc in(0,1):
    ti=512*(2*tr+tc)
    for dr in range(8):
     for dc in range(8):ws,wh=_sp(pow(wN,perm16[8*tc+dc]*(8*tr+dr),p),p);m4[twh4+ti+8*(8*dr+dc)]=wh;m4[tws4+ti+8*(8*dr+dc)]=ws
  for ab in(bP4[pi],bQ4[pi]):
   ops4_tp+=_tp16(ab,bT4)
   for r in range(16):_fw(m4,bT4+128*r,16,r316,odd16,st16,p,w16,J,1,0,0,tw4)
   ops4_tp+=_tp16(bT4,ab,p)
   for r in range(16):_fw(m4,ab+128*r,16,r316,odd16,st16,p,w16,J,1,0,0,tw4)
  _emu(B["ntt_pwise_mont_ls64"],{"x19":p,"x20":bP4[pi],"x21":bQ4[pi],"x22":pow(p,-1,1<<64),"x23":N4},m4);scs,sch=_sp((pow(N4,-1,p)*((1<<64)%p))%p,p);_emu(B["ntt_scale_ls64"],{"x16":scs,"x17":sch,"x19":p,"x20":bP4[pi],"x27":N4},m4)
  for r in range(16):_iv(m4,bP4[pi]+128*r,16,st16,p,w16i,Ji,1,0,0,tw4)
  for tr in(0,1):
   for tc in(0,1):
    ti=512*(2*tr+tc)
    for dr in range(8):
     for dc in range(8):ws,wh=_sp(pow(wNi,perm16[8*tr+dr]*(8*tc+dc),p),p);m4[twh4+ti+8*(8*dr+dc)]=wh;m4[tws4+ti+8*(8*dr+dc)]=ws
  ops4_tp+=_tp16(bP4[pi],bT4,p)
  for r in range(16):_iv(m4,bT4+128*r,16,st16,p,w16i,Ji,1,0,0,tw4)
  ops4_tp+=_tp16(bT4,bP4[pi])
 _crt3(m4,ct4,bO4,bP4,N4);assert sum(m4[bO4+8*i]<<(64*i)for i in range(N4))==sum(A4[i]<<(64*i)for i in range(128))*sum(B4[i]<<(64*i)for i in range(128));assert ops4_tp/N4<=96.0;mxr_rt=0.0
 for N in(32,48,64,96,128,192,256):
  r3,k2,odd,st=_st_plan(N);m2={};bY,bZL,bZR,bO1,bO2=0x10000,0x20000,0x30000,0x100000,0x120000;bPy1=[0x40000,0x50000,0x60000];bPy2=[0x70000,0x80000,0x90000];bPl=[0xa0000,0xb0000,0xc0000];bPr=[0xd0000,0xe0000,0xf0000];s0,s1,tw2,ct2=0x140000,0x140100,0x150000,0x160000;Yv=[gb4(64)for _ in range(N//2)]+[0]*(N//2);ZLv=[gb4(64)for _ in range(N//2)]+[0]*(N//2);ZRv=[gb4(64)for _ in range(N//2)]+[0]*(N//2)
  for i in range(N):m2[bY+8*i]=Yv[i];m2[bZL+8*i]=ZLv[i];m2[bZR+8*i]=ZRv[i]
  ort=0
  for pi,p in enumerate(ps):
   wN=pow(gs[pi],(p-1)//N,p);wNi=pow(wN,-1,p);J=pow(wN,N//4,p);Ji=pow(J,-1,p);W3=pow(wN,N//3,p)if r3 else 1;W3i=pow(W3,-1,p)if r3 else 1;mu=(1<<64)//p
   for src,dst in((bZL,bPl[pi]),(bZR,bPr[pi])):_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":src,"x21":dst,"x27":N},m2);_fw(m2,dst,N,r3,odd,st,p,wN,J,W3,s0,s1,tw2)
   ort+=_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":bY,"x21":bPy1[pi],"x27":N},m2)[0]+_fw(m2,bPy1[pi],N,r3,odd,st,p,wN,J,W3,s0,s1,tw2);ort+=_emu(B["ntt_4step_tile_stream_ls64"],{"x21":bPy1[pi],"x23":bPy2[pi],"x26":64,"x27":N//8},m2)[0];pinv=pow(p,-1,1<<64);scs,sch=_sp((pow(N,-1,p)*((1<<64)%p))%p,p)
   for dst,zbuf in((bPy1[pi],bPl[pi]),(bPy2[pi],bPr[pi])):
    ort+=_emu(B["ntt_pwise_mont_ls64"],{"x19":p,"x20":dst,"x21":zbuf,"x22":pinv,"x23":N},m2)[0]+_emu(B["ntt_scale_ls64"],{"x16":scs,"x17":sch,"x19":p,"x20":dst,"x27":N},m2)[0]+_iv(m2,dst,N,st,p,wNi,Ji,W3i,s0,s1,tw2)
  ort+=_crt3(m2,ct2,bO1,bPy1,N)+_crt3(m2,ct2,bO2,bPy2,N);yi=sum(Yv[i]<<(64*i)for i in range(N//2));assert sum(m2[bO1+8*i]<<(64*i)for i in range(N))==yi*sum(ZLv[i]<<(64*i)for i in range(N//2))and sum(m2[bO2+8*i]<<(64*i)for i in range(N))==yi*sum(ZRv[i]<<(64*i)for i in range(N//2));mod_rt=N*(27.90*k2+(20.0 if odd else 0.0)+(90.0 if r3 else 0.0)+228.0);assert ort<=mod_rt;mxr_rt=max(mxr_rt,ort/mod_rt)
 m2d={};bY2,bZL2,bZR2,bO21,bO22,bT2,sT2d=0x10000,0x20000,0x30000,0x100000,0x120000,0x140000,0x148000;bPy21=[0x40000,0x50000,0x60000];bPy22=[0x70000,0x80000,0x90000];bPl2=[0xa0000,0xb0000,0xc0000];bPr2=[0xd0000,0xe0000,0xf0000];tw2d,ct2d=0x150000,0x160000;Y2v=[gb4(64)for _ in range(128)]+[0]*128;ZL2v=[gb4(64)for _ in range(128)]+[0]*128;ZR2v=[gb4(64)for _ in range(128)]+[0]*128
 for i in range(256):m2d[bY2+8*i]=Y2v[i];m2d[bZL2+8*i]=ZL2v[i];m2d[bZR2+8*i]=ZR2v[i]
 def _tp16_2d(src,dst,p_tw=None):
  ops=0
  for tr in(0,1):
   for tc in(0,1):
    sa=src+1024*tr+64*tc;da=dst+1024*tc+64*tr
    if p_tw is None:ops+=_emu(B["ntt_4step_tpose8x8_ls64"],{"x20":sa,"x21":sT2d,"x22":128,"x27":8},m2d)[0]
    else:ti=512*(2*tr+tc);ops+=_emu(B["ntt_4step_tw_tpose8x8_ls64"],{"x19":p_tw,"x20":sa,"x21":sT2d,"x22":128,"x24":tw2d+0x4000+ti,"x25":tw2d+0x6000+ti,"x27":8},m2d)[0]
    ops+=_emu(B["ntt_4step_tile_stream_ls64"],{"x21":sT2d,"x23":da,"x26":128,"x27":8},m2d)[0]+16
  return ops
 def _fwd2d(buf,p,w16,J,tw_p):
  o=_tp16_2d(buf,bT2)
  for r in range(16):o+=_fw(m2d,bT2+128*r,16,r316,odd16,st16,p,w16,J,1,0,0,tw2d)
  o+=_tp16_2d(bT2,buf,tw_p)
  for r in range(16):o+=_fw(m2d,buf+128*r,16,r316,odd16,st16,p,w16,J,1,0,0,tw2d)
  return o
 ort_2d=0
 for pi,p in enumerate(ps):
  wN=pow(gs[pi],(p-1)//256,p);wNi=pow(wN,-1,p);w16=pow(wN,16,p);w16i=pow(w16,-1,p);J=pow(w16,4,p);Ji=pow(J,-1,p);mu=(1<<64)//p;pinv=pow(p,-1,1<<64);scs,sch=_sp((pow(256,-1,p)*((1<<64)%p))%p,p)
  for tr in(0,1):
   for tc in(0,1):
    ti=512*(2*tr+tc)
    for dr in range(8):
     for dc in range(8):ws,wh=_sp(pow(wN,perm16[8*tc+dc]*(8*tr+dr),p),p);m2d[tw2d+0x4000+ti+8*(8*dr+dc)]=wh;m2d[tw2d+0x6000+ti+8*(8*dr+dc)]=ws
  for src,dst in((bZL2,bPl2[pi]),(bZR2,bPr2[pi])):_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":src,"x21":dst,"x27":256},m2d);_fwd2d(dst,p,w16,J,p)
  ort_2d+=_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":bY2,"x21":bPy21[pi],"x27":256},m2d)[0]+_fwd2d(bPy21[pi],p,w16,J,p)
  ort_2d+=_emu(B["ntt_4step_tile_stream_ls64"],{"x21":bPy21[pi],"x23":bPy22[pi],"x26":64,"x27":32},m2d)[0]
  for tr in(0,1):
   for tc in(0,1):
    ti=512*(2*tr+tc)
    for dr in range(8):
     for dc in range(8):ws,wh=_sp(pow(wNi,perm16[8*tr+dr]*(8*tc+dc),p),p);m2d[tw2d+0x4000+ti+8*(8*dr+dc)]=wh;m2d[tw2d+0x6000+ti+8*(8*dr+dc)]=ws
  for dst,zbuf in((bPy21[pi],bPl2[pi]),(bPy22[pi],bPr2[pi])):
   ort_2d+=_emu(B["ntt_pwise_mont_ls64"],{"x19":p,"x20":dst,"x21":zbuf,"x22":pinv,"x23":256},m2d)[0]+_emu(B["ntt_scale_ls64"],{"x16":scs,"x17":sch,"x19":p,"x20":dst,"x27":256},m2d)[0]
   for r in range(16):ort_2d+=_iv(m2d,dst+128*r,16,st16,p,w16i,Ji,1,0,0,tw2d)
   ort_2d+=_tp16_2d(dst,bT2,p)
   for r in range(16):ort_2d+=_iv(m2d,bT2+128*r,16,st16,p,w16i,Ji,1,0,0,tw2d)
   ort_2d+=_tp16_2d(bT2,dst)
 ort_2d+=_crt3(m2d,ct2d,bO21,bPy21,256)+_crt3(m2d,ct2d,bO22,bPy22,256);y2i=sum(Y2v[i]<<(64*i)for i in range(128));assert sum(m2d[bO21+8*i]<<(64*i)for i in range(256))==y2i*sum(ZL2v[i]<<(64*i)for i in range(128))and sum(m2d[bO22+8*i]<<(64*i)for i in range(256))==y2i*sum(ZR2v[i]<<(64*i)for i in range(128));mod_rt_2d=256.0*(2.0*(27.90*4.0+96.0)+228.0+48.0+60.0);assert ort_2d<=mod_rt_2d;mxr_rt_2d=ort_2d/mod_rt_2d
 return dict(ss_ntt3_15_e2e_ok=True,s56_std_ir=round(max_s56_std,3),s56_rt_ir=round(max_s56_rt,3),s48_std_ir=round(max_s48_std,3),s48_rt_ir=round(max_s48_rt,3),ntt_4step_16x16_ok=True,ntt_4step_2pass_iv_ok=True,ntt_4step_tp_ir=round(ops4_tp/N4,4),cached_z_rt_7_ok=True,cached_z_rt_max_ratio=round(mxr_rt,4),cached_z_2d_16x16_ok=True,cached_z_2d_rt_ratio=round(mxr_rt_2d,4),max_model_ratio=round(mxr,4),max_dit_p=round(mx_dit/D,4),max_dif_p=round(mx_dif/D,4),depths_proved=92*3)
def verify_la_ls64_and_arith_live(kt,r_bls):
 rng=random.Random(20261208);K=16;vb,cb,sb=0x10000,0x20000,0x30000
 for neg in(False,True):
  sgn=-1 if neg else 1;blk=_xb(kt,"gen_run1_2v_neg_z12" if neg else "gen_run1_2v_z12");mem={};vs=[[rng.getrandbits(256),rng.getrandbits(256)]for _ in range(K)]
  for i in range(K):
   for w in range(4):mem[vb+64*i+8*w]=(vs[i][0]>>(64*w))&M64;mem[vb+64*i+32+8*w]=(vs[i][1]>>(64*w))&M64
  cs=[rng.randrange(K)for _ in range(8)];sc=[rng.randrange(1,256)for _ in range(8)]
  for i,c in enumerate(cs):mem[cb+8*i]=64*c
  mem[sb]=sum(sc[i]<<(8*i)for i in range(8));a0,a1=rng.getrandbits(290)+(1<<295),rng.getrandbits(290)+(1<<295);Ri={"x9":vb,"x21":cb,"x23":sb,"x24":4,**{f"x{10+w}":(a0>>(64*w))&M64 for w in range(5)},**{f"x{rn}":(a1>>(64*w))&M64 for w,rn in enumerate((15,16,17,19,20))}};o,R=_emu(blk,Ri,mem);assert o==304;assert sum(R[10+w]<<(64*w)for w in range(5))==(a0+sgn*sum(sc[i]*vs[cs[i]][0]for i in range(8)))%(1<<320);assert sum(R[rn]<<(64*w)for w,rn in enumerate((15,16,17,19,20)))==(a1+sgn*sum(sc[i]*vs[cs[i]][1]for i in range(8)))%(1<<320);b1=_xb(kt,"unit_run_1vec4_neg_z12" if neg else "unit_run_1vec4_z12");m1={};v1=[rng.getrandbits(256)for _ in range(K)]
  for i in range(K):
   for w in range(4):m1[vb+32*i+8*w]=(v1[i]>>(64*w))&M64
  c1=[rng.randrange(K)for _ in range(16)]
  for i,c in enumerate(c1):m1[cb+8*i]=512*c
  o1,R1=_emu(b1,{"x4":cb,"x5":8,"x6":vb,**{f"x{8+w}":(a0>>(64*w))&M64 for w in range(5)}},m1);assert o1==140 and sum(R1[8+w]<<(64*w)for w in range(5))==(a0+sgn*sum(v1[c]for c in c1))%(1<<320);bg=_xb(kt,"gen_run1_1v_neg_z12" if neg else "gen_run1_1v_z12");m1[sb]=mem[sb];og,Rg=_emu(bg,{"x9":vb,"x21":cb,"x23":sb,"x24":4,**{f"x{10+w}":(a0>>(64*w))&M64 for w in range(5)}},m1);assert og==176 and sum(Rg[10+w]<<(64*w)for w in range(5))==(a0+sgn*sum(sc[i]*v1[c1[i]]for i in range(8)))%(1<<320)
 u_abs=0xd201000000010000;M255=(1<<319)//r_bls;mu=M255-(1<<64);eps=(1<<319)-M255*r_bls;A_max=(1<<24)*r_bls-1;CB_max=2*((1<<60)-1)*(r_bls-1);assert 0<eps<r_bls and 0<=mu<(1<<64);t_ub=0;U_ubs=[];t_ubs=[]
 for stg in range(4):
  U_ub=(A_max if stg==0 else(t_ub*u_abs+A_max+(CB_max if stg==3 else 0)));assert U_ub<(1<<319)and U_ub<(1<<64)*r_bls;x5_ub=U_ub>>255;assert x5_ub<(1<<64)and(x5_ub*M255)<(1<<128);rem_ub=int(F((1<<255)-1)+F(((1<<64)-1)*r_bls+x5_ub*eps,1<<64));assert rem_ub<3*r_bls and rem_ub<(1<<256);U_ubs.append(U_ub)
  if stg<2:t_ub=rem_ub-r_bls;assert r_bls<=t_ub<(1<<256);t_ubs.append(t_ub)
  elif stg==2:t_ub=r_bls-1;t_ubs.append(t_ub)
 assert U_ubs[3]<int(0.8562*(1<<319))and U_ubs[2]<int(0.8934*(1<<319));bm,bp,bh=_xb(kt,"row_red5_mid_z12",{"x_mu":"x26"}),_xb(kt,"row_red5_pos_z12",{"x_mu":"x26"}),_xb(kt,"row_horner_u_mul_z12",{"x_u":"x27"});rl=[(r_bls>>(64*w))&M64 for w in range(4)];x5_hi=U_ubs[1]>>255;_,x5_adv=max((((x5_hi-d)*M255)&M64,x5_hi-d)for d in range(2048));U_adv=(x5_adv<<255)+((1<<255)-1);assert U_adv<=U_ubs[1];tvs=[0,1,r_bls-1,r_bls,2*r_bls-1,U_ubs[0],U_ubs[1],U_adv]+[rng.randrange(U_ubs[1]+1)for _ in range(64)];adv_gt_r=False
 for tv in tvs:
  om,Rm=_emu(bm,{"x26":mu,**{f"x{w}":(tv>>(64*w))&M64 for w in range(5)},**{f"x{22+w}":rl[w]for w in range(4)}},{});vm=sum(Rm[w]<<(64*w)for w in range(4));assert om==30 and Rm[4]==0 and vm<=t_ubs[1]and vm<(1<<256)and vm%r_bls==tv%r_bls
  if tv==U_adv:assert vm>r_bls;adv_gt_r=True
  oh,Rh=_emu(bh,{"x27":u_abs,**{f"x{w}":Rm[w]for w in range(4)},**{f"x{rn}":(A_max>>(64*w))&M64 for w,rn in enumerate((14,15,16,17,19))}},{});Uh=sum(Rh[w]<<(64*w)for w in range(5));assert oh==17 and Uh==vm*u_abs+A_max and Uh<=U_ubs[2]and Uh<(1<<319);op,Rp=_emu(bp,{"x26":mu,**{f"x{w}":Rh[w]for w in range(5)},**{f"x{22+w}":rl[w]for w in range(4)}},{});t2=sum(Rp[w]<<(64*w)for w in range(4));assert op==40 and t2==(tv*u_abs+A_max)%r_bls and t2<r_bls;oh3,Rh3=_emu(bh,{"x27":u_abs,**{f"x{w}":Rp[w]for w in range(4)},**{f"x{rn}":(A_max>>(64*w))&M64 for w,rn in enumerate((14,15,16,17,19))}},{});U3=sum(Rh3[w]<<(64*w)for w in range(5))+CB_max;assert oh3==17 and U3<=U_ubs[3]and U3<(1<<319);op3,Rp3=_emu(bp,{"x26":mu,**{f"x{w}":(U3>>(64*w))&M64 for w in range(5)},**{f"x{22+w}":rl[w]for w in range(4)}},{});assert op3==40 and sum(Rp3[w]<<(64*w)for w in range(4))==(t2*u_abs+A_max+CB_max)%r_bls
 assert adv_gt_r
 for Ll,kn,cap in((3,"mont3_cios",108),(4,"mont4_cios",192)):
  blk=_xb(kt,kn);Rm=1<<(64*Ll);mds=[r_bls if Ll==4 else((1<<191)-19),Rm-1,Rm-59,(1<<(64*Ll-1))+1]+[rng.getrandbits(64*Ll)|1|(1<<(64*Ll-2))for _ in range(28)]
  for md in mds:
   n0=(-pow(md,-1,1<<64))&M64;ri=pow(Rm,-1,md);a,b=rng.randrange(md),rng.randrange(md);Ri={**{f"x{j}":(a>>(64*j))&M64 for j in range(Ll)},**{f"x{Ll+j}":(b>>(64*j))&M64 for j in range(Ll)},**{f"x{2*Ll+j}":(md>>(64*j))&M64 for j in range(Ll)},f"x{3*Ll}":n0};o,R=_emu(blk,Ri,{});assert o<=cap and sum(R[j]<<(64*j)for j in range(Ll))==(a*b*ri)%md
 bbm=_xb(kt,"bmul_6_l1")
 with localcontext()as ctx:
  ctx.prec=50;p2=lambda e:Decimal(2)**e
  for ti in range(100):
   ra,ia,ea,sa=(1<<58,1<<58,1<<40,0)if ti==0 else(rng.randint(-(1<<58),1<<58),rng.randint(-(1<<58),1<<58),rng.randrange(1<<40),rng.randint(-100,100));rb,ib,eb,sb=(-(1<<58),-(1<<58),1<<40,0)if ti==0 else(rng.randint(-(1<<58),1<<58),rng.randint(-(1<<58),1<<58),rng.randrange(1<<40),rng.randint(-100,100));o,R=_emu(bbm,{"x0":ra,"x1":ia,"x2":ea,"x3":sa,"x4":abs(ra)+abs(ia),"x5":rb,"x6":ib,"x7":eb,"x8":sb,"x9":abs(rb)+abs(ib)},{});rc,ic,ec,sc,l1c=_s64(R[10]),_s64(R[11]),R[12],_s64(R[13]),R[14];assert o==34 and l1c==abs(rc)+abs(ic)
   for d1,d2 in((-1,-1),(1,1),(-1,1),(1,-1)):
    ar=(Decimal(ra)+d1*Decimal(ea))*p2(sa);ai=(Decimal(ia)+d2*Decimal(ea))*p2(sa);br=(Decimal(rb)-d1*Decimal(eb))*p2(sb);bi=(Decimal(ib)+d2*Decimal(eb))*p2(sb);assert abs(ar*br-ai*bi-Decimal(rc)*p2(sc))<=Decimal(ec)*p2(sc)and abs(ar*bi+ai*br-Decimal(ic)*p2(sc))<=Decimal(ec)*p2(sc)
 return dict(la_ls64_spmv_ok=True,row_red5_mid_ok=True,row_red5_mid_4stage_exact_proof=True,row_red5_mid_adv319_ok=True,row_red5_mid_max_t_over_r=round(t_ubs[1]/r_bls,6),mont3_4_cios_ok=True,bmul_6_l1_ok=True)
import math,random,re,struct,time;from collections import defaultdict;M64=(1<<64)-1;M32=(1<<32)-1;CLR57=M64^(1<<57)
def _extract_blocks(kt):
 blks={}
 for blk in re.findall(r"```asm\n(.*?)```",kt,flags=re.S):
  ls=[l.strip()for l in blk.splitlines()if l.strip()]
  if ls:
   m=re.match(r"^;\s*kernel:\s*(\S+)\s+",ls[0])
   if m:blks[m.group(1)]=[l for l in ls[1:]if not l.startswith(";")]
 return blks
def verify_b2_ls64_emitters_live(kernels_text,coll):
 blks=_extract_blocks(kernels_text);j=lambda k:"\n".join(blks[k]);w1_hdr,w1_tl,w1_pr,fl10,fl11,w1_prb=j("rev_b2_w1_slab_hdr"),j("rev_b2_w1_tail_slab"),j("rev_b2_w1_prefix_emit"),j("rev_b2_flush_x10"),j("rev_b2_flush_x11"),j("rev_w1_probe_fast");assert "add x_tx, x_tx_base, x1, lsl #4" in w1_prb;assert "ldp x10, x11, [x_tx]" in w1_hdr and "stp x10, x11, [x_tx]" in w1_hdr and "tbnz x11, #17, .Lw1_flush_x11" in w1_hdr and "ldr x12, [x_oc]" in w1_hdr;assert "ldp x10, x11, [x_tx]" in w1_tl and "tbnz x11, #17, .Lw1_flush_t11" in w1_tl;assert "ldp x10, x11, [x_tx]" in w1_pr and "tbnz x11, #17, .Lw1_flush_p11" in w1_pr;assert "b .Lw1_chk_x11" in fl10 and "b .Lw1_tchk_x11" in fl10 and "b .Lw1_pchk_x11" in fl10;assert ".Lw1_flush_x11:" in fl11 and ".Lw1_flush_t11:" in fl11 and ".Lw1_flush_p11:" in fl11;specs=[("rev_b2_emit_id_ls64",False,True,99,64,28.35,".Lb2i_fl64",".Lb2i_fl64_ret"),("rev_b2_emit_id_ldp_st64b",False,False,31,16,8.45,".Lb2iu_fl64",".Lb2iu_fl64_ret"),("rev_b2_emit_c123_ldp_st64b",True,False,47,16,8.45,".Lb2cu_fl64",".Lb2cu_fl64_ret"),];ri=lambda t:31 if t.strip().lower()in("xzr","wzr")else int(t.strip()[1:])
 def comp(ins_list,ret_lbl):
  raw,lbs=[],{}
  for l in ins_list:
   if l.endswith(":"):lbs[l[:-1]]=len(raw)
   else:raw.append(l)
  p=[]
  for s in raw:
   if s=="ret":p.append((0,));continue
   sp=s.split(None,1);op=sp[0].lower();rs=sp[1]if len(sp)>1 else ""
   if op=="b":t=rs.strip();p.append((1,lbs[t],t==ret_lbl))
   elif op in("b.eq","b.ne","b.lo","b.hs"):p.append(({"b.eq":2,"b.ne":3,"b.lo":4,"b.hs":5}[op],lbs[rs.strip()]))
   elif op in("cbz","cbnz"):a,lb=[q.strip()for q in rs.split(",")];p.append((6 if op=="cbz" else 7,ri(a),lbs[lb]))
   elif op in("tbz","tbnz"):a,b,lb=[q.strip()for q in rs.split(",")];p.append((8 if op=="tbz" else 9,ri(a),int(b[1:],0),lbs[lb]))
   elif op in("ld64b","st64b"):
    a,m=[q.strip()for q in rs.split(",",1)];r1,br=ri(a),ri(m[1:-1]);assert(r1&1)==0 and 0<=r1<=22 and not(r1<=br<r1+8);p.append((10 if op=="ld64b" else 11,r1,br))
   elif op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*\[(\w+)\](?:,\s*#(-?\d+))?$",rs);assert m;p.append((12 if op=="ldp" else 13,ri(m.group(1)),ri(m.group(2)),ri(m.group(3)),int(m.group(4))if m.group(4)else 0))
   elif op in("ldr","str"):
    m=re.match(r"(\w+),\s*\[(\w+)\](?:,\s*#(-?\d+))?$",rs);assert m;p.append((14 if op=="ldr" else 15,ri(m.group(1)),ri(m.group(2)),int(m.group(3))if m.group(3)else 0))
   else:
    ps=[q.strip()for q in rs.split(",")]
    if op=="mov":p.append((16,ri(ps[0]),ri(ps[1])))
    elif op=="cmp":ii=ps[1].startswith("#");p.append((17,ri(ps[0]),ii,int(ps[1][1:],0)if ii else ri(ps[1])))
    elif op in("add","adds","sub","subs","and"):
     ii=ps[2].startswith("#");p.append(({"add":18,"adds":19,"sub":20,"subs":21,"and":22}[op],ri(ps[0]),ri(ps[1]),ii,int(ps[2][1:],0)if ii else ri(ps[2])))
    else:raise AssertionError(s)
  return p
 def run(prog,init_r,mem,on_d):
  x=[0]*32
  for k,v in init_r.items():x[k]=v&M64
  pc=ic=Z=C=l64=dc=0;lp=len(prog)
  while pc<lp:
   ins=prog[pc];pc+=1;ic+=1;op=ins[0]
   if op==0:break
   elif op==18:
    _,d,a,ii,b=ins
    if d!=31:x[d]=((0 if a==31 else x[a])+(b if ii else(0 if b==31 else x[b])))&M64
   elif op==10:
    _,r1,br=ins;ea=x[br];assert(ea&63)==0;l64+=1
    for k in range(8):x[r1+k]=mem[ea+8*k]
   elif op==11:
    _,r1,br=ins;ea=x[br];assert(ea&63)==0;l64+=1
    for k in range(8):mem[ea+8*k]=x[r1+k]
   elif op==12:
    _,r1,r2,br,inc=ins;ea=x[br];x[r1]=mem[ea];x[r2]=mem[ea+8]
    if inc:x[br]=(ea+inc)&M64
   elif op==13:
    _,r1,r2,br,inc=ins;ea=x[br];mem[ea]=x[r1];mem[ea+8]=x[r2]
    if inc:x[br]=(ea+inc)&M64
   elif op==22:
    _,d,a,ii,b=ins
    if d!=31:x[d]=((0 if a==31 else x[a])&(b if ii else(0 if b==31 else x[b])))&M64
   elif op==21:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else(0 if b==31 else x[b]);t=(va-vb)&M64;Z=int(t==0);C=int(va>=vb)
    if d!=31:x[d]=t
   elif op==5:
    if C==1:pc=ins[1]
   elif op==9:
    if((0 if ins[1]==31 else x[ins[1]])>>ins[2])&1:pc=ins[3]
   elif op==8:
    if(((0 if ins[1]==31 else x[ins[1]])>>ins[2])&1)==0:pc=ins[3]
   elif op==1:
    if ins[2]:on_d(x,mem);dc+=1
    pc=ins[1]
   elif op==2:
    if Z:pc=ins[1]
   elif op==3:
    if not Z:pc=ins[1]
   elif op==4:
    if C==0:pc=ins[1]
   elif op==6:
    if(0 if ins[1]==31 else x[ins[1]])==0:pc=ins[2]
   elif op==7:
    if(0 if ins[1]==31 else x[ins[1]])!=0:pc=ins[2]
   elif op==14:
    _,r1,br,inc=ins;ea=x[br];x[r1]=mem[ea]
    if inc:x[br]=(ea+inc)&M64
   elif op==15:
    _,r1,br,inc=ins;ea=x[br];mem[ea]=x[r1]
    if inc:x[br]=(ea+inc)&M64
   elif op==16:
    if ins[1]!=31:x[ins[1]]=0 if ins[2]==31 else x[ins[2]]
   elif op==17:
    va=0 if ins[1]==31 else x[ins[1]];vb=ins[3]if ins[2]else(0 if ins[3]==31 else x[ins[3]]);Z=int(va==vb);C=int(va>=vb)
   elif op==19:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else(0 if b==31 else x[b]);t=va+vb;Z=int((t&M64)==0);C=int(t>M64)
    if d!=31:x[d]=t&M64
   elif op==20:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else(0 if b==31 else x[b])
    if d!=31:x[d]=(va-vb)&M64
   assert ic<2_500_000
  return x,ic,l64,dc
 rng=random.Random(20261207);tot_ls64=tot_fl=0;res_map={}
 for kname,is_c123,is_rot,exp_bulk,unroll,max_exc_lim,fl_lbl,ret_lbl in specs:
  lines=blks[kname];assert(fl_lbl+":")in lines and(ret_lbl+":")in lines and f"b {ret_lbl}" in lines;assert "and x15, x10, #0xfffffffffff80000" in lines and "sub x14, x10, x15" in lines;assert ".Lb2i_fl16" not in "\n".join(lines)and ".Lb2c_fl16" not in "\n".join(lines);lp_idx=next(i for i,l in enumerate(lines)if l.endswith("_lp64:")or l.endswith("_lp16:"));rt_idx=lines.index(ret_lbl+":");bulk_ops=sum(1 for l in lines[lp_idx+1:rt_idx+3]if not l.endswith(":"));exact_rate=bulk_ops/float(unroll);assert bulk_ops==exp_bulk;prog=comp(lines,ret_lbl);max_exc=-1e9
  for al in(range(8)if is_rot else(0,3,7)):
   for n in list(range(0,65))+[127,128,129,192,255,256,260]:
    SRC,BLK,TL=0x100000+8*al,0x200000,0x300000;t0=(rng.randrange(64)<<58)|((rng.randrange(1,4)if is_c123 else 0)<<55);mem={};inp=[]
    for i in range(n):
     rec=(rng.randrange(64)<<58)|(rng.randrange(4)<<55)|rng.randrange(1<<40);mem[SRC+8*i]=rec;inp.append(rec)
    em=[]
    def _od(xr,mr):
     rx,fc=xr[15],xr[14];assert rx%64==0 and fc%8==0
     for off in range(0,fc,8):em.append(mr[rx+off])
    xo,ic,l64,_=run(prog,{12:SRC,10:BLK,11:TL,13:8*n,23:t0},mem,_od);assert xo[10]%64==0
    for a in range(BLK,xo[10],8):em.append(mem[a])
    for a in range(TL,xo[11],8):em.append(mem[a])
    assert sorted(em)==sorted(((r+t0)&(CLR57 if is_c123 else M64))for r in inp)and len(em)==n;tot_ls64+=l64;exc=ic-exact_rate*n
    if exc>max_exc:max_exc=exc
  assert max_exc<=max_exc_lim+1e-9
  for al in(3,):
   n=16500;SRC,BLK,TL=0x100000+8*al,0x400000,0x500000;t0=(19<<58)|((2 if is_c123 else 0)<<55);mem={SRC+8*i:((i&63)<<58)|((i&3)<<55)|(0x10000+i)for i in range(n)};inp=[mem[SRC+8*i]for i in range(n)];dr=[]
   def _od20(xr,mr):
    rx,fc=xr[15],xr[14];assert rx==BLK and fc>=131072 and fc%64==0
    for off in range(0,fc,8):dr.append(mr[rx+off])
    for r in(0,1,2,3,4,5,6,7,9,14,15,16,17):xr[r]=0xBAD0000000000000|r
   xo,_,l64,dc=run(prog,{12:SRC,10:BLK,11:TL,13:8*n,23:t0},mem,_od20);assert dc>=1 and xo[10]%64==0
   for a in range(BLK,xo[10],8):dr.append(mem[a])
   for a in range(TL,xo[11],8):dr.append(mem[a])
   assert sorted(dr)==sorted(((r+t0)&(CLR57 if is_c123 else M64))for r in inp)and len(dr)==n;tot_ls64+=l64;tot_fl+=dc
  res_map[kname]=dict(bulk_ops=bulk_ops,exact_rate=round(exact_rate,6),max_exc_incl_ret=round(max_exc,6),flush20k_ok=True)
 rx_rot=162.0/128.0+99.0/16384.0;rx_u4=162.0/128.0+47.0/16384.0;assert(99.0/64.0)+rx_rot<=float(coll["c_hit_hi_rot"])+1e-12;assert(0.25*(31.0/16.0)+0.75*(47.0/16.0))+rx_u4<=float(coll["c_hit_hi_u4"])+1e-12;assert 12.0+res_map["rev_b2_emit_id_ls64"]["max_exc_incl_ret"]<=float(coll["c_sb_hdr_rot"])+1e-12;assert 12.0+max(res_map["rev_b2_emit_id_ldp_st64b"]["max_exc_incl_ret"],res_map["rev_b2_emit_c123_ldp_st64b"]["max_exc_incl_ret"])<=float(coll["c_sb_hdr_u4"])+1e-12;return dict(ok=True,tot_ls64=tot_ls64,tot_128k_flushes=tot_fl,w1_dual_stream_wired=True,emitters=res_map)
def verify_cb_spare2_mac_live(kernels_text,r_bls):
 blks=_extract_blocks(kernels_text);ins_ld=[l for l in blks["cb_spare2_load_z12"]if not l.endswith(":")];ins_cb=[l for l in blks["cb_spare2_mac_z12"]if not l.endswith(":")];ins_rd=[l for l in blks["row_red5_pos_z12"]if not l.endswith(":")];assert len(ins_ld)==6 and ins_ld[-1]=="ret" and len(ins_cb)==41 and ins_cb[-1]=="ret" and len(ins_rd)==40;acc_max=int(0.7430*(1<<319));assert acc_max+2*((1<<60)-1)*(r_bls-1)<(1<<64)*r_bls
 def ri(t):
  t=t.strip().lower();return 26 if t=="x_mu" else(29 if t=="sp" else(31 if t in("xzr","wzr")else int(t[1:])))
 def ex(ins_list,x,mem):
  C=0;gv=lambda r:0 if ri(r)==31 else x[ri(r)]
  def sv(r,v):
   idx=ri(r)
   if idx!=31:x[idx]=v&M64
  for s in ins_list:
   if s=="ret":break
   op,rs=s.split(None,1);op=op.lower()
   if op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*\[(\w+)(?:,\s*#(-?\d+))?\]$",rs);assert m;r1,r2,br=ri(m.group(1)),ri(m.group(2)),ri(m.group(3));ea=x[br]+(int(m.group(4))if m.group(4)else 0)
    if op=="ldp":x[r1],x[r2]=mem[ea],mem[ea+8]
    else:mem[ea],mem[ea+8]=x[r1],x[r2]
    continue
   if op in("ldr","str"):
    m=re.match(r"(\w+),\s*\[(\w+)(?:,\s*#(-?\d+))?\]$",rs);assert m;r1,br=ri(m.group(1)),ri(m.group(2));ea=x[br]+(int(m.group(3))if m.group(3)else 0)
    if op=="ldr":x[r1]=mem[ea]
    else:mem[ea]=x[r1]
    continue
   ps=[p.strip()for p in rs.split(",")]
   if op=="mul":sv(ps[0],gv(ps[1])*gv(ps[2]))
   elif op=="umulh":sv(ps[0],(gv(ps[1])*gv(ps[2]))>>64)
   elif op=="add":
    b=int(ps[2][1:],0)if ps[2].startswith("#")else gv(ps[2]);sv(ps[0],gv(ps[1])+b)
   elif op=="adds":t=gv(ps[1])+gv(ps[2]);C=int(t>M64);sv(ps[0],t)
   elif op=="adcs":t=gv(ps[1])+gv(ps[2])+C;C=int(t>M64);sv(ps[0],t)
   elif op=="adc":sv(ps[0],gv(ps[1])+gv(ps[2])+C)
   elif op=="subs":t=gv(ps[1])-gv(ps[2]);C=int(t>=0);sv(ps[0],t)
   elif op=="sbcs":t=gv(ps[1])-gv(ps[2])-(1-C);C=int(t>=0);sv(ps[0],t)
   elif op=="sbc":sv(ps[0],gv(ps[1])-gv(ps[2])-(1-C))
   elif op=="lsl":sv(ps[0],gv(ps[1])<<int(ps[2][1:],0))
   elif op=="lsr":sv(ps[0],gv(ps[1])>>int(ps[2][1:],0))
   elif op=="eor":sv(ps[0],gv(ps[1])^gv(ps[2]))
   elif op=="orr":
    b=gv(ps[2])
    if len(ps)==4:sh=ps[3].split();ns=int(sh[1][1:],0);b=((b<<ns)&M64)if sh[0]=="lsl" else(b>>ns)
    sv(ps[0],gv(ps[1])|b)
   elif op=="csel":assert ps[3].lower()=="hs";sv(ps[0],gv(ps[1])if C==1 else gv(ps[2]))
   else:raise AssertionError(s)
 mu=((1<<319)//r_bls)-(1<<64);rl=[(r_bls>>(64*j))&M64 for j in range(4)];rng=random.Random(20261207);SP,YBASE,SHARD_BASE,y_max=0x8000,0x10000,0x20000,r_bls-1;mwc={SP:YBASE,SP+8:(1<<60)-1,SP+16:(1<<60)-1}
 for j in range(4):mwc[YBASE+8*j]=mwc[YBASE+32+8*j]=(y_max>>(64*j))&M64
 x=[0]*32;x[29]=SP;x[26]=mu
 for j in range(5):x[j]=(acc_max>>(64*j))&M64
 for j in range(4):x[22+j]=rl[j]
 ex(ins_cb,x,mwc);ex(ins_rd,x,mwc);got_wc=sum(x[j]<<(64*j)for j in range(4));assert got_wc==(acc_max+2*((1<<60)-1)*y_max)%r_bls and got_wc<r_bls;row_pairs=[(rng.randrange(1<<60),rng.randrange(1<<60))for _ in range(16)];mem={SP+24:SHARD_BASE}
 for ri_i,(r0,r1)in enumerate(row_pairs):mem[SHARD_BASE+16*ri_i]=r0;mem[SHARD_BASE+16*ri_i+8]=r1
 sent={r:(0xCAFE000000000000|r)for r in(17,19,20,21,27,28)}
 for row_i,(r0,r1)in enumerate(row_pairs):
  xr=[0]*32;xr[29],xr[26]=SP,mu
  for k,v in sent.items():xr[k]=v
  for j in range(4):xr[22+j]=rl[j]
  ex(ins_ld,xr,mem);assert mem[SP+24]==SHARD_BASE+16*(row_i+1)and mem[SP+8]==r0 and mem[SP+16]==r1 and r0<(1<<60)and r1<(1<<60);assert all(xr[k]==v for k,v in sent.items())and[xr[22+j]for j in range(4)]==rl and xr[26]==mu
  for vj in range(16):
   acc=acc_max if(row_i==0 and vj==0)else rng.randrange(acc_max+1);y0=y_max if(row_i==0 and vj==0)else rng.randrange(r_bls);y1=y_max if(row_i==0 and vj==0)else rng.randrange(r_bls);yp=YBASE+64*vj;mem[SP]=yp
   for j in range(4):mem[yp+8*j]=(y0>>(64*j))&M64;mem[yp+32+8*j]=(y1>>(64*j))&M64
   x=[0]*32;x[29],x[26]=SP,mu
   for j in range(5):x[j]=(acc>>(64*j))&M64
   for k,v in sent.items():x[k]=v
   for j in range(4):x[22+j]=rl[j]
   ex(ins_cb,x,mem);assert x[5]==r0 and x[6]==r1 and mem[SP+24]==SHARD_BASE+16*(row_i+1);assert all(x[k]==v for k,v in sent.items())and[x[22+j]for j in range(4)]==rl and x[26]==mu;tot=sum(x[j]<<(64*j)for j in range(5));assert tot==acc+r0*y0+r1*y1 and tot<(1<<64)*r_bls;ex(ins_rd,x,mem);got=sum(x[j]<<(64*j)for j in range(4));assert got==(acc+r0*y0+r1*y1)%r_bls and got<r_bls
 return dict(ok=True,load_opcodes=6,mac_opcodes=41,krylov_eff_ir=round(6.0/16.0+41.0,4),onevec_ir=47,r_e_bits=60,rows_tested=16,vecs_per_row=16,chained_row_red5_trials=256,same_re_all_16_vecs_ok=True,x17_x28_preserved=True,worst_case_ok=True,unconditional_uniform_r60=True)
def verify_b1a_ls64_live(kt,lk_cap,cap=1<<24):
 import random,struct;M64=(1<<64)-1;POISON=0xDEADBEEFDEADBEEF;bl={}
 for b in re.findall(r"```asm\n(.*?)```",kt,flags=re.S):
  ls=[l.strip()for l in b.splitlines()if l.strip()];m=re.match(r"^;\s*kernel:\s*(\S+)\s+",ls[0]);bl[m.group(1)]=[l for l in ls[1:]if not l.startswith(";")]
 rm_h={"x_off":23,"x_p":19,"x_end":24,"x_cnt":25};rm={"x_rem":27,"x_cap":17,"x_chk":16,"x_src":19,"x_dst":20,"x_p":20,"x_rxb":28,"x_cnt":25,"w_lp":26}
 def Rh(t,hdr):
  t=t.strip().lower();mp=rm_h if hdr else rm;return mp[t]if t in mp else int(t[1:])
 def A(s,hdr):
  m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s.strip());return Rh(m.group(1),hdr),int(m.group(2)or 0)
 code,lb=[],{}
 for nm in("rev_b1_bkt_hdr_cnt","rev_b1a_chunk_head","rev_b1_stream_pre128","rev_b1_stream_u128","rev_b1_stream_bin64","rev_b1a_chunk_mid","rev_b1a_apply_pre128","rev_b1a_apply_f_u128","rev_b1a_apply_f_bin64","rev_b1a_chunk_tail"):
  hdr=(nm=="rev_b1_bkt_hdr_cnt")
  for l in bl[nm]:
   if l.endswith(":"):lb[l[:-1]]=len(code)
   else:code.append((l,hdr))
 assert lb[".Lb1_empty"]==len(code);P=[]
 for ins,hdr in code:
  op,r=(ins.split(None,1)+[""])[:2];a=[x.strip()for x in re.split(r",(?![^\[]*\])",r)]
  if op=="dmb":P.append((0,))
  elif op=="mov":P.append((1,Rh(a[0],hdr),Rh(a[1],hdr)))
  elif op=="cmp":P.append((2,Rh(a[0],hdr),Rh(a[1],hdr)))
  elif op=="csel":P.append((3,Rh(a[0],hdr),Rh(a[1],hdr),Rh(a[2],hdr)))
  elif op=="and":is_i=a[2].startswith("#");P.append((4,Rh(a[0],hdr),Rh(a[1],hdr),is_i,(int(a[2][1:])&M64)if is_i else Rh(a[2],hdr)))
  elif op=="sub":is_i=a[2].startswith("#");P.append((5,Rh(a[0],hdr),Rh(a[1],hdr),is_i,int(a[2][1:])if is_i else Rh(a[2],hdr)))
  elif op in("subs","adds"):is_i=a[2].startswith("#");P.append((6 if op=="subs" else 7,Rh(a[0],hdr),Rh(a[1],hdr),is_i,int(a[2][1:])if is_i else Rh(a[2],hdr)))
  elif op=="add":
   if len(a)==4 and a[3].lower().startswith("lsl #"):P.append((8,Rh(a[0],hdr),Rh(a[1],hdr),Rh(a[2],hdr),int(a[3].split("#")[1])))
   else:P.append((9,Rh(a[0],hdr),Rh(a[1],hdr),int(a[2][1:])))
  elif op in("b.lo","b.hs","b.eq","b.ne"):P.append((10,{"b.lo":0,"b.hs":1,"b.eq":2,"b.ne":3}[op],lb[a[0]]))
  elif op=="tbz":P.append((11,Rh(a[0],hdr),int(a[1][1:]),lb[a[2]]))
  elif op in("ld64b","st64b"):b,_=A(a[1],hdr);P.append((12 if op=="ld64b" else 13,Rh(a[0],hdr),b))
  elif op in("ldp","stp"):
   s2=",".join(a[2:]).strip();r1,r2=Rh(a[0],hdr),Rh(a[1],hdr);mp=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]!$",s2)
   if mp:P.append((14 if op=="ldp" else 15,r1,r2,Rh(mp.group(1),hdr),int(mp.group(2)),True,hdr))
   else:b,po=A(s2,hdr);P.append((14 if op=="ldp" else 15,r1,r2,b,po,False,hdr))
  elif op in("ldr","str"):
   s1=",".join(a[1:]).strip();r1=Rh(a[0],hdr);mo=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]$",s1)
   if mo:P.append((16 if op=="ldr" else 17,r1,Rh(mo.group(1),hdr),int(mo.group(2)),True))
   else:b,po=A(s1,hdr);P.append((16 if op=="ldr" else 17,r1,b,po,False))
  elif op=="staddb":b,_=A(a[1],hdr);P.append((18,Rh(a[0],hdr),b))
  else:raise AssertionError(ins)
 P=tuple(P);_u8=struct.Struct("<8Q").unpack_from;_p8=struct.Struct("<8Q").pack_into;_u2=struct.Struct("<2Q").unpack_from;_p2=struct.Struct("<2Q").pack_into;_u1=struct.Struct("<Q").unpack_from;_p1=struct.Struct("<Q").pack_into
 def run(g,mem,sl):
  pc=n=n64=0;C=Z=False;np=len(P);m64=M64;psn=POISON;lsl=len(sl)
  while pc<np:
   t=P[pc];pc+=1;n+=1;op=t[0]
   if op==18:ad=g[t[2]];assert ad<lsl;sl[ad]=(sl[ad]+(g[t[1]]&255))&255
   elif op==12:
    ad=g[t[2]];assert(ad&63)==0;n64+=1;v=_u8(mem,ad);assert psn not in v;r0=t[1];g[r0:r0+8]=v
   elif op==13:ad=g[t[2]];assert(ad&63)==0;n64+=1;r0=t[1];_p8(mem,ad,*g[r0:r0+8])
   elif op==9:g[t[1]]=(g[t[2]]+t[3])&m64
   elif op==8:g[t[1]]=(g[t[2]]+(g[t[3]]<<t[4]))&m64
   elif op==6:
    x=g[t[2]];y=t[4]if t[3]else g[t[4]];v=(x-y)&m64;C=x>=y;g[t[1]]=v;Z=(v==0)
   elif op==7:
    x=g[t[2]];y=t[4]if t[3]else g[t[4]];s=x+y;v=s&m64;C=s>m64;g[t[1]]=v;Z=(v==0)
   elif op==10:
    k=t[1]
    if(not C)if k==0 else(C if k==1 else(Z if k==2 else(not Z))):pc=t[2]
   elif op==11:
    if not((g[t[1]]>>t[2])&1):pc=t[3]
   elif op==14:
    r1,r2,b,po,pre,hdr=t[1],t[2],t[3],t[4],t[5],t[6]
    if pre:g[b]+=po;g[r1],g[r2]=_u2(mem,g[b])
    else:
     w1,w2=_u2(mem,g[b])
     if not hdr:assert w1!=psn and w2!=psn
     g[r1],g[r2]=w1,w2;g[b]+=po
   elif op==15:
    r1,r2,b,po,pre,_=t[1],t[2],t[3],t[4],t[5],t[6]
    if pre:g[b]+=po;_p2(mem,g[b],g[r1],g[r2])
    else:_p2(mem,g[b],g[r1],g[r2]);g[b]+=po
   elif op==16:
    r1,b,po,off=t[1],t[2],t[3],t[4]
    if off:w1=_u1(mem,g[b]+po)[0];assert w1!=psn;g[r1]=w1
    else:w1=_u1(mem,g[b])[0];assert w1!=psn;g[r1]=w1;g[b]+=po
   elif op==17:
    r1,b,po,off=t[1],t[2],t[3],t[4]
    if off:_p1(mem,g[b]+po,g[r1])
    else:_p1(mem,g[b],g[r1]);g[b]+=po
   elif op==1:g[t[1]]=g[t[2]]
   elif op==2:x,y=g[t[1]],g[t[2]];C=x>=y;Z=(x==y)
   elif op==3:g[t[1]]=g[t[2]]if(C and not Z)else g[t[3]]
   elif op==4:g[t[1]]=g[t[2]]&(t[4]if t[3]else g[t[4]])
   elif op==5:g[t[1]]=(g[t[2]]-(t[4]if t[3]else g[t[4]]))&m64
  return n,n64
 rng=random.Random(20261201);mx=-1e9;t64=0;poison_pad_words=0;cases=[(k,cap)for k in range(256)]+[(k,1024)for k in(128,129,192,255,256,300)]+[(k,2048)for k in(256,257,384,385)];off_base=1024;l1a_base=4096;tot_pad=sum(((8*kl+63)&-64)for kl,_ in cases);rxb=((l1a_base+tot_pad+127)&-64);mem=bytearray(rxb+max(cap if cap<65536 else 4096,4096)+64)
 for a in range(l1a_base,l1a_base+tot_pad,8):struct.pack_into("<Q",mem,a,POISON)
 cur=l1a_base;bkt_pts=[]
 for k,(kl,_)in enumerate(cases):
  len_k=8*kl;padded_k=(len_k+63)&-64;pad_k=padded_k-len_k;assert cur%64==0 and 0<=pad_k<=56 and pad_k%8==0;struct.pack_into("<Q",mem,off_base+8*k,cur|pad_k);pts=[rng.randrange(512)for _ in range(kl)];bkt_pts.append(pts)
  for i,p in enumerate(pts):struct.pack_into("<Q",mem,cur+8*i,p)
  poison_pad_words+=pad_k//8;cur+=padded_k
 struct.pack_into("<Q",mem,off_base+8*len(cases),cur);assert cur==l1a_base+tot_pad and poison_pad_words>0
 for k,(kl,cp)in enumerate(cases):
  sl=bytearray(512);rf=bytearray(512)
  for p in bkt_pts[k]:rf[p]=(rf[p]+13)&255
  g=[0]*32;g[0]=k;g[23]=off_base;g[26]=13;g[28]=rxb;g[17]=cp;n,n64=run(g,mem,sl);t64+=n64;start_k=struct.unpack_from("<Q",mem,off_base+8*k)[0]&-64;assert sl==rf and g[19]==start_k+8*kl and g[27]==0 and n64==3*sum(min(8*kl-o,cp)//64 for o in range(0,8*kl,cp))
  if cp==cap:mx=max(mx,n-1.78125*kl)
  else:assert n<=1.78125*kl+mx+28*(-(-8*kl//cp)-1)
 lk=6.0+mx;assert lk<=lk_cap;rm2={"x_rx":15,"x_fcnt":14,"w_lp":28,"sp":31}
 def R2(t):
  t=t.strip().lower();return rm2[t]if t in rm2 else int(t[1:])
 code2,lb2=[],{}
 for nm in("rev_b2_rx_drain_pre128","rev_b2_rx_drain_u128","rev_b2_rx_drain_bin64"):
  for l in bl[nm]:
   if l.endswith(":"):lb2[l[:-1]]=len(code2)
   else:code2.append(l)
 P2=[]
 for ins in code2:
  op,r=(ins.split(None,1)+[""])[:2];a=[x.strip()for x in re.split(r",(?![^\[]*\])",r)]
  if op in("subs","adds"):is_i=a[2].startswith("#");P2.append((0 if op=="subs" else 1,R2(a[0]),R2(a[1]),is_i,int(a[2][1:])if is_i else R2(a[2])))
  elif op=="add":P2.append((2,R2(a[0]),R2(a[1]),int(a[2][1:])))
  elif op in("b.lo","b.hs","b.eq"):P2.append((3,{"b.lo":0,"b.hs":1,"b.eq":2}[op],lb2[a[0]]))
  elif op=="tbz":P2.append((4,R2(a[0]),int(a[1][1:]),lb2[a[2]]))
  elif op=="cbnz":P2.append((5,R2(a[0]),lb2[a[1]]))
  elif op=="ld64b":m=re.match(r"^\[([^,\]]+)\]$",a[1]);P2.append((6,R2(a[0]),R2(m.group(1))))
  elif op in("ldp","stp"):
   s2=",".join(a[2:]).strip();r1,r2=R2(a[0]),R2(a[1]);mp=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]!$",s2)
   if mp:P2.append((7 if op=="ldp" else 8,r1,r2,R2(mp.group(1)),int(mp.group(2)),True))
   else:m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s2);P2.append((7 if op=="ldp" else 8,r1,r2,R2(m.group(1)),int(m.group(2)or 0),False))
  elif op in("ldr","str"):
   s1=",".join(a[1:]).strip();r1=R2(a[0]);mo=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]$",s1)
   if mo:P2.append((9 if op=="ldr" else 10,r1,R2(mo.group(1)),int(mo.group(2)),True))
   else:m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s1);P2.append((9 if op=="ldr" else 10,r1,R2(m.group(1)),int(m.group(2)or 0),False))
  elif op=="staddb":m=re.match(r"^\[([^,\]]+)\]$",a[1]);P2.append((11,R2(a[0]),R2(m.group(1))))
  else:raise AssertionError(f"b2 drain op: {op} {a}")
 P2=tuple(P2);np2=len(P2);b2_64=0;m64=M64
 for kl in range(256):
  tx=4096;sp0=32768;mem=bytearray(sp0+64);pts=[rng.randrange(512)for _ in range(kl)];sl=bytearray(512);rf=bytearray(512)
  for i,p in enumerate(pts):_p1(mem,tx+8*i,p);rf[p]=(rf[p]+19)&255
  g=[0]*32;g[15]=tx;g[14]=8*kl;g[28]=19;g[31]=sp0;g[1]=0x1111;g[2]=0x2222;g[3]=0x3333;pc=0;C=Z=False
  while pc<np2:
   t=P2[pc];pc+=1;op=t[0]
   if op==11:ad=g[t[2]];sl[ad]=(sl[ad]+(g[t[1]]&255))&255
   elif op==6:ad=g[t[2]];assert(ad&63)==0;b2_64+=1;r0=t[1];g[r0:r0+8]=_u8(mem,ad)
   elif op==2:g[t[1]]=(g[t[2]]+t[3])&m64
   elif op==0:x=g[t[2]];y=t[4]if t[3]else g[t[4]];v=(x-y)&m64;C=x>=y;g[t[1]]=v;Z=(v==0)
   elif op==1:x=g[t[2]];y=t[4]if t[3]else g[t[4]];s=x+y;v=s&m64;C=s>m64;g[t[1]]=v;Z=(v==0)
   elif op==3:
    k=t[1]
    if(not C)if k==0 else(C if k==1 else Z):pc=t[2]
   elif op==4:
    if not((g[t[1]]>>t[2])&1):pc=t[3]
   elif op==5:
    if g[t[1]]:pc=t[2]
   elif op==7:
    r1,r2,b,po,pre=t[1],t[2],t[3],t[4],t[5]
    if pre:g[b]+=po;g[r1],g[r2]=_u2(mem,g[b])
    else:g[r1],g[r2]=_u2(mem,g[b]);g[b]+=po
   elif op==8:
    r1,r2,b,po,pre=t[1],t[2],t[3],t[4],t[5]
    if pre:g[b]+=po;_p2(mem,g[b],g[r1],g[r2])
    else:_p2(mem,g[b],g[r1],g[r2]);g[b]+=po
   elif op==9:
    r1,b,po,off=t[1],t[2],t[3],t[4]
    if off:g[r1]=_u1(mem,g[b]+po)[0]
    else:g[r1]=_u1(mem,g[b])[0];g[b]+=po
   else:
    r1,b,po,off=t[1],t[2],t[3],t[4]
    if off:_p1(mem,g[b]+po,g[r1])
    else:_p1(mem,g[b],g[r1]);g[b]+=po
  assert sl==rf and g[15]==tx+8*kl and g[31]==sp0 and(g[1],g[2],g[3])==(0x1111,0x2222,0x3333)
 return dict(b1a_cases=266,b1a_long_lk_live=round(lk,4),ld64b_ops=t64,p64_poison_pad_words=poison_pad_words,p64_hdr_e2e_ok=True,b2_rx_cases=256,b2_rx_ld64b_ops=b2_64,unaligned=0)
