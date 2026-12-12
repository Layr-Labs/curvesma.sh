"""ls64_ntt_verifiers.py: Verbatim live AArch64 +ls64 emulators for 2^49 Signed-Shoup NTT3, emit_id_ls64, LA SpMV, 4-stage Barrett row_red5_mid_z12, mont3/4_cios, & bmul_6_l1.""";import math,random,re;from decimal import Decimal,localcontext;from fractions import Fraction as F;M64=(1<<64)-1;S63=1<<63;M32=0xFFFFFFFF;_s64=lambda v:(v&M64)-(1<<64)if(v&M64)>=S63 else (v&M64);_CC={}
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
 if t in("xzr","wzr"):return 32,M64
 if t=="sp":return 31,M64
 return int(t[1:]),(M32 if t[0]=="w"else M64)
def _comp(lines):
 key=tuple(lines);c=_CC.get(key)
 if c is not None:return c
 b=[];lbs={}
 for s in lines:
  if s.endswith(":"):lbs[s[:-1]]=len(b);continue
  p=s.replace("["," [ ").replace("]"," ] ").replace(","," ").split();b.append((p[0],p[1:],s))
 ins=[]
 for op,a,raw in b:
  if op=="ret":ins.append((0,))
  elif op=="ld64b":ins.append((1,int(a[0][1:]),_pr(a[2])[0]))
  elif op=="st64b":ins.append((2,int(a[0][1:]),_pr(a[2])[0]))
  elif op=="staddb":ins.append((3,_pr(a[0])[0],_pr(a[2])[0]))
  elif op in("ldp","stp"):
   r0,r1,rb=_pr(a[0])[0],_pr(a[1])[0],_pr(a[3])[0];po=(a[4]=="]");pre=(not po and len(a)>6 and a[6]=="!");o=0 if po else int(a[4][1:],0);pi=(int(a[5][1:],0)if po and len(a)>5 else 0);ins.append((4 if op=="ldp"else 5,r0,r1,rb,o,pre,pi))
  elif op in("ldr","str","ldrb"):
   r0,w0=_pr(a[0]);rb=_pr(a[2])[0];po=(a[3]=="]");o=0 if po else int(a[3][1:],0);pi=(int(a[4][1:],0)if po and len(a)>4 else 0);ins.append((6 if op=="ldr"else (7 if op=="str"else 8),r0,w0,rb,o,pi))
  elif op=="mov":r0,w0=_pr(a[0]);is_i=a[1].startswith("#");ins.append((9,r0,w0,is_i,int(a[1][1:],0)if is_i else _pr(a[1])[0]))
  elif op=="add":
   r0,w0=_pr(a[0]);r1=_pr(a[1])[0]
   if a[2].startswith("#"):ins.append((10,r0,w0,r1,int(a[2][1:],0)))
   else:
    r2=_pr(a[2])[0];sh=0 if len(a)<=3 else (int(a[4][1:],0)if a[3]=="lsl"else -int(a[4][1:],0));ins.append((11,r0,w0,r1,r2,sh))
  elif op in("adds","adcs"):r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((12 if op=="adds"else 13,r0,w0,r1,is_i,int(a[2][1:],0)if is_i else _pr(a[2])[0]))
  elif op=="adc":ins.append((14,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="sub":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((15,r0,w0,r1,is_i,int(a[2][1:],0)if is_i else _pr(a[2])[0]))
  elif op in("subs","sbcs","cmp"):
   if op=="cmp":r0,w0,r1,s2=32,0,_pr(a[0])[0],a[1]
   else:r0,w0=_pr(a[0]);r1,s2=_pr(a[1])[0],a[2]
   is_i=s2.startswith("#");ins.append((17 if op=="sbcs"else 16,r0,w0,r1,is_i,int(s2[1:],0)if is_i else _pr(s2)[0]))
  elif op=="sbc":ins.append((18,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="csel":cc={"lt":0,"ge":1,"hs":2,"lo":3,"eq":4}[a[3]];r0,w0=_pr(a[0]);ins.append((19,r0,w0,_pr(a[1])[0],_pr(a[2])[0],cc))
  elif op=="mul":ins.append((20,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="smulh":ins.append((21,_pr(a[0])[0],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="umulh":ins.append((22,_pr(a[0])[0],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="msub":ins.append((23,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0],_pr(a[3])[0]))
  elif op=="and":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((24,r0,w0,r1,is_i,int(a[2][1:],0)if is_i else _pr(a[2])[0]))
  elif op=="orr":
   r0,w0=_pr(a[0]);r1=_pr(a[1])[0];r2=_pr(a[2])[0];sh=int(a[4][1:],0)if len(a)>3 and a[3]=="lsr"else 0;ins.append((25,r0,w0,r1,r2,sh))
  elif op=="eor":ins.append((26,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],_pr(a[2])[0]))
  elif op=="lsl":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((27,r0,w0,r1,is_i,(int(a[2][1:],0)&63)if is_i else _pr(a[2])[0]))
  elif op=="lsr":r0,w0=_pr(a[0]);r1=_pr(a[1])[0];is_i=a[2].startswith("#");ins.append((33,r0,w0,r1,is_i,(int(a[2][1:],0)&63)if is_i else _pr(a[2])[0]))
  elif op=="asr":ins.append((28,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0],int(a[2][1:],0)&63))
  elif op=="clz":ins.append((29,_pr(a[0])[0],_pr(a[0])[1],_pr(a[1])[0]))
  elif op in("b","b.ne","b.eq","b.hs","b.lo"):tk={"b":0,"b.ne":1,"b.eq":2,"b.hs":3,"b.lo":4}[op];ins.append((30,tk,lbs.get(a[0],-1),a[0]))
  elif op in("tbz","tbnz"):ins.append((31,1 if op=="tbnz"else 0,_pr(a[0])[0],int(a[1][1:],0),lbs.get(a[2],-1),a[2]))
  elif op in("cbz","cbnz"):ins.append((32,1 if op=="cbnz"else 0,_pr(a[0])[0],lbs.get(a[1],-1),a[1]))
  else:raise ValueError(raw)
 res=(tuple(ins),lbs);_CC[key]=res;return res
_JC={}
def _jit(lines,stop_lbl):
 key=(tuple(lines),stop_lbl);fn=_JC.get(key)
 if fn is not None:return fn
 ins,lbs=_comp(lines);nins=len(ins);spc=lbs[stop_lbl]if stop_lbl else -1;cuts={0,nins}
 if spc>=0:cuts.add(spc)
 for i,t in enumerate(ins):
  op=t[0]
  if op==0:cuts.add(i+1)
  elif op==30:
   if t[2]>=0:cuts.add(t[2])
   cuts.add(i+1)
  elif op==31:
   if t[4]>=0:cuts.add(t[4])
   cuts.add(i+1)
  elif op==32:
   if t[3]>=0:cuts.add(t[3])
   cuts.add(i+1)
 cs=sorted(c for c in cuts if 0<=c<=nins);src=["def _f(R,mem,sb2,ms,stp):"," r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31=R[:32];r32=0;mg=mem.get;pc=st=Z=N=C=V=0;m64=0xFFFFFFFFFFFFFFFF;s63=0x8000000000000000;t64=0x10000000000000000"," while pc<"+str(nins)+":"];rg=lambda x:"0"if x==32 else f"r{x}";msks=lambda w:"m64"if w==M64 else hex(w)
 for bi in range(len(cs)-1):
  b0,b1=cs[bi],cs[bi+1];src.append(f"  {'if' if bi==0 else 'elif'} pc=={b0}:")
  if b0==spc:src.append("   break");continue
  ended=False
  for i in range(b0,b1):
   t=ins[i];op=t[0]
   if op==21:
    src.append(f"   v1={rg(t[2])};v2={rg(t[3])}");src.append("   if v1>=s63:v1-=t64");src.append("   if v2>=s63:v2-=t64")
    if t[1]<32:src.append(f"   r{t[1]}=((v1*v2)>>64)&m64")
   elif op==23:
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[5])}-{rg(t[3])}*{rg(t[4])})&{msks(t[2])}")
   elif op==20:
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}*{rg(t[4])})&{msks(t[2])}")
   elif op==11:
    v2=rg(t[4]);sh=t[5];v2s=f"({v2}<<{sh})"if sh>0 else (f"({v2}>>{-sh})"if sh<0 else v2)
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}+{v2s})&{msks(t[2])}")
   elif op==15:
    v2=str(t[5])if t[4]else rg(t[5])
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}-{v2})&{msks(t[2])}")
   elif op==10:
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}+{t[4]})&{msks(t[2])}")
   elif op==4 or op==5:
    r0,r1,rb,o,pre,pi=t[1],t[2],t[3],t[4],t[5],t[6]
    if pre:src.append(f"   ad=({rg(rb)}+{o})&m64;r{rb}=ad;a0=ad")
    else:src.append(f"   ad={rg(rb)};a0=ad+{o}")
    src.append("   if a0&7:raise AssertionError(f'unal {a0:#x}')")
    if op==4:
     if r0<32:src.append(f"   r{r0}=mg(a0,0)")
     if r1<32:src.append(f"   r{r1}=mg(a0+8,0)")
    else:src.append(f"   mem[a0]={rg(r0)};mem[a0+8]={rg(r1)}")
    if pi:src.append(f"   r{rb}=(ad+{pi})&m64")
   elif op==1:
    r0,rb=t[1],t[2];src.append(f"   ad={rg(rb)}");src.append("   if ad&63:raise AssertionError(f'unal64 {ad:#x}')");src.append("   "+";".join(f"r{r0+j}=mg(ad+{8*j},0)"for j in range(8)))
   elif op==2:
    r0,rb=t[1],t[2];src.append(f"   ad={rg(rb)}");src.append("   if ad&63:raise AssertionError(f'unal64 {ad:#x}')");src.append("   "+";".join(f"mem[ad+{8*j}]=r{r0+j}"for j in range(8)))
   elif op==6 or op==7 or op==8:
    r0,rb,o,pi=t[1],t[3],t[4],t[5];src.append(f"   ad={rg(rb)};a0=ad+{o}")
    if op!=8:src.append("   if a0&7:raise AssertionError(f'unal {a0:#x}')")
    if op==6 and r0<32:src.append(f"   r{r0}=mg(a0,0)")
    elif op==7:src.append(f"   mem[a0]={rg(r0)}")
    elif op==8 and r0<32:src.append(f"   r{r0}=(mg(a0&~7,0)>>(8*(a0&7)))&255")
    if pi:src.append(f"   r{rb}=(ad+{pi})&m64")
   elif op==3:src.append(f"   ad={rg(t[2])};sb2[ad]=(sb2.get(ad,0)+({rg(t[1])}&255))&255")
   elif op==16 or op==17:
    v2=str(t[5])if t[4]else rg(t[5]);ci="C"if op==17 else "1";src.append(f"   v1={rg(t[3])};v2={v2};sm=v1+(v2^m64)+{ci};rv=sm&m64;C=1 if sm>=t64 else 0;Z=1 if rv==0 else 0;N=1 if rv>=s63 else 0;V=1 if((v1^v2)&(v1^rv))>=s63 else 0")
    if t[1]<32:src.append(f"   r{t[1]}=rv&{msks(t[2])}")
   elif op==12 or op==13:
    v2=str(t[5])if t[4]else rg(t[5]);ci="+C"if op==13 else "";src.append(f"   v1={rg(t[3])};v2={v2};sm=v1+v2{ci};rv=sm&m64;C=1 if sm>=t64 else 0;Z=1 if rv==0 else 0;N=1 if rv>=s63 else 0;V=1 if((v1^rv)&(v2^rv))>=s63 else 0")
    if t[1]<32:src.append(f"   r{t[1]}=rv&{msks(t[2])}")
   elif op==22:
    if t[1]<32:src.append(f"   r{t[1]}=(({rg(t[2])}*{rg(t[3])})>>64)&m64")
   elif op==14:
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}+{rg(t[4])}+C)&{msks(t[2])}")
   elif op==18:
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}+({rg(t[4])}^m64)+C)&{msks(t[2])}")
   elif op==19:
    cc=("N!=V","N==V","C==1","C==0","Z==1")[t[5]]
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])} if {cc} else {rg(t[4])})&{msks(t[2])}")
   elif op==9:
    v=str(t[4])if t[3]else rg(t[4])
    if t[1]<32:src.append(f"   r{t[1]}=({v})&{msks(t[2])}")
   elif op==24:
    v2=str(t[5])if t[4]else rg(t[5])
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}&{v2})&{msks(t[2])}")
   elif op==25:
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}|({rg(t[4])}>>{t[5]}))&{msks(t[2])}")
   elif op==26:
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}^{rg(t[4])})&{msks(t[2])}")
   elif op==27:
    v2=str(t[5])if t[4]else f"({rg(t[5])}&63)"
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}<<{v2})&{msks(t[2])}")
   elif op==33:
    v2=str(t[5])if t[4]else f"({rg(t[5])}&63)"
    if t[1]<32:src.append(f"   r{t[1]}=({rg(t[3])}>>{v2})&{msks(t[2])}")
   elif op==28:
    src.append(f"   v1={rg(t[3])}");src.append("   if v1>=s63:v1-=t64")
    if t[1]<32:src.append(f"   r{t[1]}=(v1>>{t[4]})&{msks(t[2])}")
   elif op==29:
    src.append(f"   v1={rg(t[3])}")
    if t[1]<32:src.append(f"   r{t[1]}=(64 if v1==0 else 64-v1.bit_length())&{msks(t[2])}")
   elif op==0:
    src.append(f"   st+={i-b0+1};break");ended=True
   elif op==30 or op==31 or op==32:
    src.append(f"   st+={i-b0+1}")
    if op==30:cond=("True","not Z","Z","C","not C")[t[1]];tgt,lbl=t[2],t[3]
    elif op==31:cond=f"(({rg(t[2])}>>{t[3]})&1)=={t[1]}";tgt,lbl=t[4],t[5]
    else:cond=f"{rg(t[2])}!=0"if t[1]else f"{rg(t[2])}==0";tgt,lbl=t[3],t[4]
    src.append(f"   if {cond}:");src.append(f"    if stp and {lbl!r} in stp:break");src.append(f"    pc={tgt}");src.append("    if st>ms:raise AssertionError(f'step_limit {st}')");src.append("    continue");src.append(f"   pc={b1}");ended=True
  if not ended:src.append(f"   st+={b1-b0};pc={b1}")
 src.append(" if st>ms:raise AssertionError(f'step_limit {st}')");src.append(" return st,[r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31]");ns={};exec("\n".join(src),ns);fn=ns["_f"];_JC[key]=fn;return fn
def _emu(lines,regs,mem,stops=None,ms=5000000,sb2=None,stop_lbl=None):
 fn=_jit(lines,stop_lbl);R=[0]*32
 for k,v in regs.items():R[31 if k=="sp"else int(k[1:])]=v&M64
 return fn(R,mem,sb2,ms,set(stops)if stops else None)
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
 assert len(ps)==3 and math.log2(ps[0]*ps[1]*ps[2])>181.16;T64=1<<64;D=1<<48;y=0;z=0
 for p in ps:
  assert(p-1)%(3*(1<<49))==0 and((1<<63)-1)/p>6.04 and(12.0*p)/T64>=0.972 and pow(2,p-1,p)==1 and pow(3,p-1,p)==1;hp=p//2
  for ws in(-hp,-hp+1,-2,-1,0,1,2,hp-1,hp):
   w=ws%p;ws2,whu=_sp(w,p);wh=_s64(whu);assert _s64(ws2)==ws;cs=[0,1,-1,p-1,1-p,6*p,-6*p,(T64+12)//13]
   if wh:q0=(T64+abs(wh)-1)//abs(wh);cs+=[q0,-q0,q0-1,1-q0]
   for a in cs:
    if abs(a)>6*p:continue
    r=a*ws-((a*wh)>>64)*p;B=F(abs(a),p);assert r%p==(a*w)%p and-B*p/24<=r<(1+B/24)*p
  LIM=((S63-1)*D)//p;dc_lo=((T64-12*p)*D)//T64;dc_hi=((T64-12*p)*D+T64-1)//T64;ks_hi=((p-1)*D+2*T64-1)//(2*T64);assert ks_hi*24<D
  def cl(x):
   a,b=x;return(-((-a*dc_hi+D-1)//D)if a<0 else (a*dc_lo)//D),((b*dc_hi+D-1)//D+D if b>=0 else -(((-b)*dc_lo)//D)+D)
  def ms(x):a,b=x;m=-a if-a>b else b;e=(m*ks_hi+D-1)//D;return-e,D+e
  I0=(0,(((T64-1)*(T64-(T64//p)*p))*D+T64*p-1)//(T64*p)+D);assert I0[1]<2*D
  def _dit_iv(I,r3,k2):
   lo,hi=I
   if r3:
    a0l,a0h=cl((lo,hi));m=-lo if-lo>hi else hi;e=(m*ks_hi+D-1)//D;t1l,t1h=-e,D+e;dfl,dfh=t1l-t1h,t1h-t1l;sml,smh=t1l+t1l,t1h+t1h;ms_m=-sml if-sml>smh else smh;em=(ms_m*ks_hi+D-1)//D;ml,mh=a0l-em,a0h+D+em;df_m=-dfl if-dfl>dfh else dfh;ed=(df_m*ks_hi+D-1)//D;djl,djh=-ed,D+ed;lo=min(a0l+sml,ml+djl,ml-djh);hi=max(a0h+smh,mh+djh,mh-djl);assert(-lo if-lo>hi else hi)<=LIM
   if k2&1:m=-lo if-lo>hi else hi;e=(m*ks_hi+D-1)//D;t1l,t1h=-e,D+e;lo=min(lo+t1l,lo-t1h);hi=max(hi+t1h,hi-t1l);assert(-lo if-lo>hi else hi)<=LIM
   ci=0 if(r3 and(k2&1))else 1
   for _ in range(k2>>1):
    m=-lo if-lo>hi else hi;e=(m*ks_hi+D-1)//D;t1l,t1h=-e,D+e;s1l,s1h=t1l-t1h,t1h-t1l;st_l,st_h=t1l+t1l,t1h+t1h;ms_m=-st_l if-st_l>st_h else st_h;ej=(ms_m*ks_hi+D-1)//D;j1l,j1h=-ej,D+ej;a0l,a0h=cl((lo,hi))if ci==0 else (lo,hi);u0l,u0h=a0l-t1h,a0h-t1l;u1l,u1h=a0l+t1l,a0h+t1h;lo=min(u0l+s1l,u0l-s1h,u1l+j1l,u1l-j1h);hi=max(u0h+s1h,u0h-s1l,u1h+j1h,u1h-j1l);assert(-lo if-lo>hi else hi)<=LIM;ci^=1
   return lo,hi
  def _dif_iv(Is,r3,k2):
   lo,hi=Is
   for _ in range(k2>>1):
    s0l,s0h=lo+lo,hi+hi;d0l,d0h=lo-hi,hi-lo;dm=-d0l if-d0l>d0h else d0h;ej=(dm*ks_hi+D-1)//D;j1l,j1h=-ej,D+ej;z0l,z0h=s0l+s0l,s0h+s0h;z1l,z1h=s0l-s0h,s0h-s0l;z2l,z2h=d0l+j1l,d0h+j1h;z3l,z3h=d0l-j1h,d0h-j1l;assert max(-z0l,z0h,-z1l,z1h,-z2l,z2h,-z3l,z3h)<=LIM;c0l,c0h=cl((z0l,z0h));m123=max(-z1l,z1h,-z2l,z2h,-z3l,z3h);e123=(m123*ks_hi+D-1)//D;lo=c0l if c0l<-e123 else -e123;hi=c0h if c0h>D+e123 else D+e123
   if k2&1:
    sl,sh=lo+lo,hi+hi;dl,dh=lo-hi,hi-lo;assert max(-sl,sh,-dl,dh)<=LIM;c0l,c0h=cl((sl,sh));dm=-dl if-dl>dh else dh;ed=(dm*ks_hi+D-1)//D;lo=c0l if c0l<-ed else -ed;hi=c0h if c0h>D+ed else D+ed
   if r3:
    dfl,dfh=lo-hi,hi-lo;sml,smh=lo+lo,hi+hi;ms_m=-sml if-sml>smh else smh;em=(ms_m*ks_hi+D-1)//D;ml,mh=lo-em,hi+D+em;df_m=-dfl if-dfl>dfh else dfh;ed=(df_m*ks_hi+D-1)//D;djl,djh=-ed,D+ed;z0l,z0h=lo+sml,hi+smh;z1l,z1h=ml+djl,mh+djh;z2l,z2h=ml-djh,mh-djl;assert max(-z0l,z0h,-z1l,z1h,-z2l,z2h)<=LIM;c0l,c0h=cl((z0l,z0h));m12=max(-z1l,z1h,-z2l,z2h);e12=(m12*ks_hi+D-1)//D;lo=c0l if c0l<-e12 else -e12;hi=c0h if c0h>D+e12 else D+e12
   return lo,hi
  ma=lambda x:(-x[0]if-x[0]>x[1]else x[1])
  for r3 in(0,1):
   for k2 in range(4,50):
    I=_dit_iv(I0,r3,k2);mI=ma(I);y=max(y,mI);assert mI*mI*p*p<(1<<127)*D*D;bp=(mI*mI*p+D*T64-1)//(D*T64)+(D>>1);assert bp<=LIM;Is=_dif_iv(ms((-bp,bp)),r3,k2);assert Is[0]>-D and Is[1]<2*D;z=max(z,ma(Is));assert ma(ms(I))<2*D and ma(ms(Is))<2*D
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
    kn="ntt_ss_r4_dit_nc_ls64"if(r4i%2==0)else "ntt_ss_r4_dit_c_ls64";r4i+=1
    for gi,e in enumerate(el):w=pow(wN,e//4,p);w2=(w*w)%p;_ptw(mm,tw,(w,(-w2)%p,(-(w2*w))%p,J),p);gb=ab+8*gi*4*m;oo+=_emu(B[kn],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x23":gb+24*m,"x24":s0,"x25":s1,"x26":tw,"x27":m},mm)[0]
   else:
    ptr=tw
    for e in el:w=pow(wN,e//4,p);w2=(w*w)%p;ptr=_ptw(mm,ptr,(w,(-w2)%p,(-(w2*w))%p),p)
    kn="ntt_ss_r4_dit_m4"if m==4 else "ntt_ss_r4_dit_m1";tr="x22"if m==4 else "x23";oo+=_emu(B[kn],{"x19":p,"x20":ab,tr:tw,"x24":Jp[0],"x25":Jp[1],"x26":12,"x27":N},mm)[0]
  return oo
 def _iv(mm,ab,N,st,p,wNi,Ji,W3i,s0,s1,tw):
  oo=0;i2=(p+1)//2;Jip=_sp(Ji,p)
  for kd,m,el in reversed(st):
   if kd=="r4"and m<8:
    ptr=tw
    for e in el:w=pow(wNi,e//4,p);w2=(w*w)%p;ptr=_ptw(mm,ptr,(w,w2,(w2*w)%p),p)
    kn="ntt_ss_r4_dif_m4"if m==4 else "ntt_ss_r4_dif_m1";tr="x22"if m==4 else "x23";oo+=_emu(B[kn],{"x19":p,"x20":ab,tr:tw,"x24":Jip[0],"x25":Jip[1],"x26":12,"x27":N},mm)[0]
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
 d=0.0;h=0.0;f=0.0;l=0.0
 for bits,Ns in((64,(32,48,64,96,128,192,256)),(56,(48,64,192,256)),(48,(48,64,192,256))):
  for N in Ns:
   rng=random.Random(20261206+N+bits);gb=rng.getrandbits;Av=[gb(bits)for _ in range(N//2)]+[0]*(N//2);Bv=[gb(bits)for _ in range(N//2)]+[0]*(N//2);rf=[0]*N
   for i in range(N//2):
    for j in range(N//2):rf[i+j]+=Av[i]*Bv[j]
   mem={};bA,bB,bO,bPk=0x10000,0x20000,0xb0000,0xd0000;bP=[0x30000,0x40000,0x50000];bQ=[0x60000,0x70000,0x80000];s0,s1,tw,ct=0x90000,0x90100,0xa0000,0xc0000;ops=0;r3,k2,odd,st=_st_plan(N);C=sum(Av[i]<<(bits*i)for i in range(N//2));A=sum(Bv[i]<<(bits*i)for i in range(N//2))
   if bits==64:
    for i in range(N):mem[bA+8*i]=Av[i];mem[bB+8*i]=Bv[i]
   else:
    assert N%8==0;nw=(N*bits)//64;up_k=f"ntt_unpack{bits}_ls64"
    for w in range(nw):mem[bA+8*w]=(C>>(64*w))&M64;mem[bB+8*w]=(A>>(64*w))&M64
    H=_emu(B[up_k],{"x20":bA,"x21":bP[0],"x22":bP[1],"x23":bP[2],"x27":N},mem)[0];M=_emu(B[up_k],{"x20":bB,"x21":bQ[0],"x22":bQ[1],"x23":bQ[2],"x27":N},mem)[0];ops+=H+M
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
    ops+=_crt3(mem,ct,bO,bP,N,"ntt_crt3_garner");assert sum(mem[bO+8*i]<<(64*i)for i in range(N))==C*A
   else:
    o_gb=_crt3(mem,ct,bO,bP,N,f"ntt_crt3_garner{bits}");assert all(0<=mem[bO+8*i]<(1<<bits)for i in range(N));assert sum(mem[bO+8*i]<<(bits*i)for i in range(N))==C*A;o_rp=_emu(B[f"ntt_repack{bits}_ls64"],{"x20":bO,"x21":bPk,"x27":N},mem)[0];assert sum(mem[bPk+8*w]<<(64*w)for w in range((N*bits)//64))==C*A;ops+=o_gb+o_rp;t=(H+M+(o_gb-64*N)+o_rp)/N;G=(H+2*(o_gb-64*N)+2*o_rp)/N;assert t<=40.0 and G<=60.0
    if bits==56:d=max(d,t);h=max(h,G)
    else:f=max(f,t);l=max(l,G)
   mod=N*(27.50*k2+(16.0 if odd else 0.0)+(86.0 if r3 else 0.0)+(144.0 if bits==64 else 168.0));assert ops<=mod;mxr=max(mxr,ops/mod)
 rng4=random.Random(20261209);N4=256;gb4=rng4.getrandbits;A4=[gb4(64)for _ in range(128)]+[0]*128;B4=[gb4(64)for _ in range(128)]+[0]*128;m4={};bA4,bB4,bO4,bT4,sT4,tw4,twh4,tws4,ct4=0x10000,0x20000,0x100000,0x90000,0x98000,0xa0000,0xb0000,0xc0000,0xd0000;bP4=[0x30000,0x40000,0x50000];bQ4=[0x60000,0x70000,0x80000]
 for i in range(N4):m4[bA4+8*i]=A4[i];m4[bB4+8*i]=B4[i]
 q=tuple(4*(i%4)+(i//4)for i in range(16));g=0;r316,k216,odd16,st16=_st_plan(16)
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
     for dc in range(8):ws,wh=_sp(pow(wN,q[8*tc+dc]*(8*tr+dr),p),p);m4[twh4+ti+8*(8*dr+dc)]=wh;m4[tws4+ti+8*(8*dr+dc)]=ws
  for ab in(bP4[pi],bQ4[pi]):
   g+=_tp16(ab,bT4)
   for r in range(16):_fw(m4,bT4+128*r,16,r316,odd16,st16,p,w16,J,1,0,0,tw4)
   g+=_tp16(bT4,ab,p)
   for r in range(16):_fw(m4,ab+128*r,16,r316,odd16,st16,p,w16,J,1,0,0,tw4)
  _emu(B["ntt_pwise_mont_ls64"],{"x19":p,"x20":bP4[pi],"x21":bQ4[pi],"x22":pow(p,-1,1<<64),"x23":N4},m4);scs,sch=_sp((pow(N4,-1,p)*((1<<64)%p))%p,p);_emu(B["ntt_scale_ls64"],{"x16":scs,"x17":sch,"x19":p,"x20":bP4[pi],"x27":N4},m4)
  for r in range(16):_iv(m4,bP4[pi]+128*r,16,st16,p,w16i,Ji,1,0,0,tw4)
  for tr in(0,1):
   for tc in(0,1):
    ti=512*(2*tr+tc)
    for dr in range(8):
     for dc in range(8):ws,wh=_sp(pow(wNi,q[8*tr+dr]*(8*tc+dc),p),p);m4[twh4+ti+8*(8*dr+dc)]=wh;m4[tws4+ti+8*(8*dr+dc)]=ws
  g+=_tp16(bP4[pi],bT4,p)
  for r in range(16):_iv(m4,bT4+128*r,16,st16,p,w16i,Ji,1,0,0,tw4)
  g+=_tp16(bT4,bP4[pi])
 _crt3(m4,ct4,bO4,bP4,N4);assert sum(m4[bO4+8*i]<<(64*i)for i in range(N4))==sum(A4[i]<<(64*i)for i in range(128))*sum(B4[i]<<(64*i)for i in range(128));assert g/N4<=96.0;u=0.0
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
  ort+=_crt3(m2,ct2,bO1,bPy1,N)+_crt3(m2,ct2,bO2,bPy2,N);yi=sum(Yv[i]<<(64*i)for i in range(N//2));assert sum(m2[bO1+8*i]<<(64*i)for i in range(N))==yi*sum(ZLv[i]<<(64*i)for i in range(N//2))and sum(m2[bO2+8*i]<<(64*i)for i in range(N))==yi*sum(ZRv[i]<<(64*i)for i in range(N//2));K=N*(27.90*k2+(20.0 if odd else 0.0)+(90.0 if r3 else 0.0)+228.0);assert ort<=K;u=max(u,ort/K)
 m2d={};bY2,bZL2,bZR2,bO21,bO22,bT2,sT2d=0x10000,0x20000,0x30000,0x100000,0x120000,0x140000,0x148000;s=[0x40000,0x50000,0x60000];L=[0x70000,0x80000,0x90000];bPl2=[0xa0000,0xb0000,0xc0000];bPr2=[0xd0000,0xe0000,0xf0000];tw2d,ct2d=0x150000,0x160000;Y2v=[gb4(64)for _ in range(128)]+[0]*128;ZL2v=[gb4(64)for _ in range(128)]+[0]*128;ZR2v=[gb4(64)for _ in range(128)]+[0]*128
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
 c=0
 for pi,p in enumerate(ps):
  wN=pow(gs[pi],(p-1)//256,p);wNi=pow(wN,-1,p);w16=pow(wN,16,p);w16i=pow(w16,-1,p);J=pow(w16,4,p);Ji=pow(J,-1,p);mu=(1<<64)//p;pinv=pow(p,-1,1<<64);scs,sch=_sp((pow(256,-1,p)*((1<<64)%p))%p,p)
  for tr in(0,1):
   for tc in(0,1):
    ti=512*(2*tr+tc)
    for dr in range(8):
     for dc in range(8):ws,wh=_sp(pow(wN,q[8*tc+dc]*(8*tr+dr),p),p);m2d[tw2d+0x4000+ti+8*(8*dr+dc)]=wh;m2d[tw2d+0x6000+ti+8*(8*dr+dc)]=ws
  for src,dst in((bZL2,bPl2[pi]),(bZR2,bPr2[pi])):_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":src,"x21":dst,"x27":256},m2d);_fwd2d(dst,p,w16,J,p)
  c+=_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":bY2,"x21":s[pi],"x27":256},m2d)[0]+_fwd2d(s[pi],p,w16,J,p);c+=_emu(B["ntt_4step_tile_stream_ls64"],{"x21":s[pi],"x23":L[pi],"x26":64,"x27":32},m2d)[0]
  for tr in(0,1):
   for tc in(0,1):
    ti=512*(2*tr+tc)
    for dr in range(8):
     for dc in range(8):ws,wh=_sp(pow(wNi,q[8*tr+dr]*(8*tc+dc),p),p);m2d[tw2d+0x4000+ti+8*(8*dr+dc)]=wh;m2d[tw2d+0x6000+ti+8*(8*dr+dc)]=ws
  for dst,zbuf in((s[pi],bPl2[pi]),(L[pi],bPr2[pi])):
   c+=_emu(B["ntt_pwise_mont_ls64"],{"x19":p,"x20":dst,"x21":zbuf,"x22":pinv,"x23":256},m2d)[0]+_emu(B["ntt_scale_ls64"],{"x16":scs,"x17":sch,"x19":p,"x20":dst,"x27":256},m2d)[0]
   for r in range(16):c+=_iv(m2d,dst+128*r,16,st16,p,w16i,Ji,1,0,0,tw2d)
   c+=_tp16_2d(dst,bT2,p)
   for r in range(16):c+=_iv(m2d,bT2+128*r,16,st16,p,w16i,Ji,1,0,0,tw2d)
   c+=_tp16_2d(bT2,dst)
 c+=_crt3(m2d,ct2d,bO21,s,256)+_crt3(m2d,ct2d,bO22,L,256);y2i=sum(Y2v[i]<<(64*i)for i in range(128));assert sum(m2d[bO21+8*i]<<(64*i)for i in range(256))==y2i*sum(ZL2v[i]<<(64*i)for i in range(128))and sum(m2d[bO22+8*i]<<(64*i)for i in range(256))==y2i*sum(ZR2v[i]<<(64*i)for i in range(128));n=256.0*(2.0*(27.90*4.0+96.0)+228.0+48.0+60.0);assert c<=n;E=c/n;return dict(ss_ntt3_15_e2e_ok=True,s56_std_ir=round(d,3),s56_rt_ir=round(h,3),s48_std_ir=round(f,3),s48_rt_ir=round(l,3),ntt_4step_16x16_ok=True,ntt_4step_2pass_iv_ok=True,ntt_4step_tp_ir=round(g/N4,4),cached_z_rt_7_ok=True,cached_z_rt_max_ratio=round(u,4),cached_z_2d_16x16_ok=True,cached_z_2d_rt_ratio=round(E,4),max_model_ratio=round(mxr,4),max_dit_p=round(y/D,4),max_dif_p=round(z/D,4),depths_proved=92*3)
def verify_la_ls64_and_arith_live(kt,r_bls):
 rng=random.Random(20261208);K=16;vb,cb,sb=0x10000,0x20000,0x30000
 for neg in(False,True):
  sgn=-1 if neg else 1;blk=_xb(kt,"gen_run1_2v_neg_z12"if neg else "gen_run1_2v_z12");mem={};vs=[[rng.getrandbits(256),rng.getrandbits(256)]for _ in range(K)]
  for i in range(K):
   for w in range(4):mem[vb+64*i+8*w]=(vs[i][0]>>(64*w))&M64;mem[vb+64*i+32+8*w]=(vs[i][1]>>(64*w))&M64
  cs=[rng.randrange(K)for _ in range(8)];sc=[rng.randrange(1,256)for _ in range(8)]
  for i,c in enumerate(cs):mem[cb+8*i]=64*c
  mem[sb]=sum(sc[i]<<(8*i)for i in range(8));a0,a1=rng.getrandbits(290)+(1<<295),rng.getrandbits(290)+(1<<295);Ri={"x9":vb,"x21":cb,"x23":sb,"x24":4,**{f"x{10+w}":(a0>>(64*w))&M64 for w in range(5)},**{f"x{rn}":(a1>>(64*w))&M64 for w,rn in enumerate((15,16,17,19,20))}};o,R=_emu(blk,Ri,mem);assert o==304;assert sum(R[10+w]<<(64*w)for w in range(5))==(a0+sgn*sum(sc[i]*vs[cs[i]][0]for i in range(8)))%(1<<320);assert sum(R[rn]<<(64*w)for w,rn in enumerate((15,16,17,19,20)))==(a1+sgn*sum(sc[i]*vs[cs[i]][1]for i in range(8)))%(1<<320);b1=_xb(kt,"unit_run_1vec4_neg_z12"if neg else "unit_run_1vec4_z12");m1={};v1=[rng.getrandbits(256)for _ in range(K)]
  for i in range(K):
   for w in range(4):m1[vb+32*i+8*w]=(v1[i]>>(64*w))&M64
  c1=[rng.randrange(K)for _ in range(16)]
  for i,c in enumerate(c1):m1[cb+8*i]=512*c
  o1,R1=_emu(b1,{"x4":cb,"x5":8,"x6":vb,**{f"x{8+w}":(a0>>(64*w))&M64 for w in range(5)}},m1);assert o1==140 and sum(R1[8+w]<<(64*w)for w in range(5))==(a0+sgn*sum(v1[c]for c in c1))%(1<<320);bg=_xb(kt,"gen_run1_1v_neg_z12"if neg else "gen_run1_1v_z12");m1[sb]=mem[sb];og,Rg=_emu(bg,{"x9":vb,"x21":cb,"x23":sb,"x24":4,**{f"x{10+w}":(a0>>(64*w))&M64 for w in range(5)}},m1);assert og==176 and sum(Rg[10+w]<<(64*w)for w in range(5))==(a0+sgn*sum(sc[i]*v1[c1[i]]for i in range(8)))%(1<<320)
 h=0xd201000000010000;M255=(1<<319)//r_bls;mu=M255-(1<<64);eps=(1<<319)-M255*r_bls;g=(1<<24)*r_bls-1;m=2*((1<<60)-1)*(r_bls-1);assert 0<eps<r_bls and 0<=mu<(1<<64);t_ub=0;f=[];n=[]
 for stg in range(4):
  U_ub=(g if stg==0 else (t_ub*h+g+(m if stg==3 else 0)));assert U_ub<(1<<319)and U_ub<(1<<64)*r_bls;p=U_ub>>255;assert p<(1<<64)and(p*M255)<(1<<128);l=int(F((1<<255)-1)+F(((1<<64)-1)*r_bls+p*eps,1<<64));assert l<3*r_bls and l<(1<<256);f.append(U_ub)
  if stg<2:t_ub=l-r_bls;assert r_bls<=t_ub<(1<<256);n.append(t_ub)
  elif stg==2:t_ub=r_bls-1;n.append(t_ub)
 assert f[3]<int(0.8562*(1<<319))and f[2]<int(0.8934*(1<<319));bm,bp,bh=_xb(kt,"row_red5_mid_z12",{"x_mu":"x26"}),_xb(kt,"row_red5_pos_z12",{"x_mu":"x26"}),_xb(kt,"row_horner_u_mul_z12",{"x_u":"x27"});rl=[(r_bls>>(64*w))&M64 for w in range(4)];x5_hi=f[1]>>255;_,r=max((((x5_hi-d)*M255)&M64,x5_hi-d)for d in range(2048));q=(r<<255)+((1<<255)-1);assert q<=f[1];tvs=[0,1,r_bls-1,r_bls,2*r_bls-1,f[0],f[1],q]+[rng.randrange(f[1]+1)for _ in range(64)];k=False
 for tv in tvs:
  om,Rm=_emu(bm,{"x26":mu,**{f"x{w}":(tv>>(64*w))&M64 for w in range(5)},**{f"x{22+w}":rl[w]for w in range(4)}},{});vm=sum(Rm[w]<<(64*w)for w in range(4));assert om==30 and Rm[4]==0 and vm<=n[1]and vm<(1<<256)and vm%r_bls==tv%r_bls
  if tv==q:assert vm>r_bls;k=True
  oh,Rh=_emu(bh,{"x27":h,**{f"x{w}":Rm[w]for w in range(4)},**{f"x{rn}":(g>>(64*w))&M64 for w,rn in enumerate((14,15,16,17,19))}},{});Uh=sum(Rh[w]<<(64*w)for w in range(5));assert oh==17 and Uh==vm*h+g and Uh<=f[2]and Uh<(1<<319);op,Rp=_emu(bp,{"x26":mu,**{f"x{w}":Rh[w]for w in range(5)},**{f"x{22+w}":rl[w]for w in range(4)}},{});t2=sum(Rp[w]<<(64*w)for w in range(4));assert op==40 and t2==(tv*h+g)%r_bls and t2<r_bls;oh3,Rh3=_emu(bh,{"x27":h,**{f"x{w}":Rp[w]for w in range(4)},**{f"x{rn}":(g>>(64*w))&M64 for w,rn in enumerate((14,15,16,17,19))}},{});U3=sum(Rh3[w]<<(64*w)for w in range(5))+m;assert oh3==17 and U3<=f[3]and U3<(1<<319);op3,Rp3=_emu(bp,{"x26":mu,**{f"x{w}":(U3>>(64*w))&M64 for w in range(5)},**{f"x{22+w}":rl[w]for w in range(4)}},{});assert op3==40 and sum(Rp3[w]<<(64*w)for w in range(4))==(t2*h+g+m)%r_bls
 assert k
 for Ll,kn,cap in((3,"mont3_cios",108),(4,"mont4_cios",192)):
  blk=_xb(kt,kn);Rm=1<<(64*Ll);mds=[r_bls if Ll==4 else ((1<<191)-19),Rm-1,Rm-59,(1<<(64*Ll-1))+1]+[rng.getrandbits(64*Ll)|1|(1<<(64*Ll-2))for _ in range(28)]
  for md in mds:
   n0=(-pow(md,-1,1<<64))&M64;ri=pow(Rm,-1,md);a,b=rng.randrange(md),rng.randrange(md);Ri={**{f"x{j}":(a>>(64*j))&M64 for j in range(Ll)},**{f"x{Ll+j}":(b>>(64*j))&M64 for j in range(Ll)},**{f"x{2*Ll+j}":(md>>(64*j))&M64 for j in range(Ll)},f"x{3*Ll}":n0};o,R=_emu(blk,Ri,{});assert o<=cap and sum(R[j]<<(64*j)for j in range(Ll))==(a*b*ri)%md
 bbm=_xb(kt,"bmul_6_l1")
 with localcontext()as ctx:
  ctx.prec=50;p2=lambda e:Decimal(2)**e
  for ti in range(100):
   ra,ia,ea,sa=(1<<58,1<<58,1<<40,0)if ti==0 else (rng.randint(-(1<<58),1<<58),rng.randint(-(1<<58),1<<58),rng.randrange(1<<40),rng.randint(-100,100));rb,ib,eb,sb=(-(1<<58),-(1<<58),1<<40,0)if ti==0 else (rng.randint(-(1<<58),1<<58),rng.randint(-(1<<58),1<<58),rng.randrange(1<<40),rng.randint(-100,100));o,R=_emu(bbm,{"x0":ra,"x1":ia,"x2":ea,"x3":sa,"x4":abs(ra)+abs(ia),"x5":rb,"x6":ib,"x7":eb,"x8":sb,"x9":abs(rb)+abs(ib)},{});rc,ic,ec,sc,l1c=_s64(R[10]),_s64(R[11]),R[12],_s64(R[13]),R[14];assert o==34 and l1c==abs(rc)+abs(ic)
   for d1,d2 in((-1,-1),(1,1),(-1,1),(1,-1)):
    ar=(Decimal(ra)+d1*Decimal(ea))*p2(sa);ai=(Decimal(ia)+d2*Decimal(ea))*p2(sa);br=(Decimal(rb)-d1*Decimal(eb))*p2(sb);bi=(Decimal(ib)+d2*Decimal(eb))*p2(sb);assert abs(ar*br-ai*bi-Decimal(rc)*p2(sc))<=Decimal(ec)*p2(sc)and abs(ar*bi+ai*br-Decimal(ic)*p2(sc))<=Decimal(ec)*p2(sc)
 return dict(la_ls64_spmv_ok=True,row_red5_mid_ok=True,row_red5_mid_4stage_exact_proof=True,row_red5_mid_adv319_ok=True,row_red5_mid_max_t_over_r=round(n[1]/r_bls,6),mont3_4_cios_ok=True,bmul_6_l1_ok=True)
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
 blks=_extract_blocks(kernels_text);j=lambda k:"\n".join(blks[k]);o,z,A,fl10,fl11,D=j("rev_b2_w1_slab_hdr"),j("rev_b2_w1_tail_slab"),j("rev_b2_w1_prefix_emit"),j("rev_b2_flush_x10"),j("rev_b2_flush_x11"),j("rev_w1_probe_fast");assert"add x_tx, x_tx_base, x1, lsl #4"in D;assert"ldp x10, x11, [x_tx]"in o and"stp x10, x11, [x_tx]"in o and"tbnz x11, #17, .Lw1_flush_x11"in o and"ldr x12, [x_oc]"in o;assert"ldp x10, x11, [x_tx]"in z and"tbnz x11, #17, .Lw1_flush_t11"in z;assert"ldp x10, x11, [x_tx]"in A and"tbnz x11, #17, .Lw1_flush_p11"in A;assert"b .Lw1_chk_x11"in fl10 and"b .Lw1_tchk_x11"in fl10 and"b .Lw1_pchk_x11"in fl10;assert".Lw1_flush_x11:"in fl11 and".Lw1_flush_t11:"in fl11 and".Lw1_flush_p11:"in fl11;J=[("rev_b2_emit_id_ls64",False,True,99,64,28.35,".Lb2i_fl64",".Lb2i_fl64_ret"),("rev_b2_emit_id_ldp_st64b",False,False,31,16,8.45,".Lb2iu_fl64",".Lb2iu_fl64_ret"),("rev_b2_emit_c123_ldp_st64b",True,False,47,16,8.45,".Lb2cu_fl64",".Lb2cu_fl64_ret"),];ri=lambda t:31 if t.strip().lower()in("xzr","wzr")else int(t.strip()[1:])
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
   elif op in("cbz","cbnz"):a,lb=[q.strip()for q in rs.split(",")];p.append((6 if op=="cbz"else 7,ri(a),lbs[lb]))
   elif op in("tbz","tbnz"):a,b,lb=[q.strip()for q in rs.split(",")];p.append((8 if op=="tbz"else 9,ri(a),int(b[1:],0),lbs[lb]))
   elif op in("ld64b","st64b"):
    a,m=[q.strip()for q in rs.split(",",1)];r1,br=ri(a),ri(m[1:-1]);assert(r1&1)==0 and 0<=r1<=22 and not(r1<=br<r1+8);p.append((10 if op=="ld64b"else 11,r1,br))
   elif op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*\[(\w+)\](?:,\s*#(-?\d+))?$",rs);assert m;p.append((12 if op=="ldp"else 13,ri(m.group(1)),ri(m.group(2)),ri(m.group(3)),int(m.group(4))if m.group(4)else 0))
   elif op in("ldr","str"):
    m=re.match(r"(\w+),\s*\[(\w+)\](?:,\s*#(-?\d+))?$",rs);assert m;p.append((14 if op=="ldr"else 15,ri(m.group(1)),ri(m.group(2)),int(m.group(3))if m.group(3)else 0))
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
    if d!=31:x[d]=((0 if a==31 else x[a])+(b if ii else (0 if b==31 else x[b])))&M64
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
    if d!=31:x[d]=((0 if a==31 else x[a])&(b if ii else (0 if b==31 else x[b])))&M64
   elif op==21:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else (0 if b==31 else x[b]);t=(va-vb)&M64;Z=int(t==0);C=int(va>=vb)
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
    va=0 if ins[1]==31 else x[ins[1]];vb=ins[3]if ins[2]else (0 if ins[3]==31 else x[ins[3]]);Z=int(va==vb);C=int(va>=vb)
   elif op==19:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else (0 if b==31 else x[b]);t=va+vb;Z=int((t&M64)==0);C=int(t>M64)
    if d!=31:x[d]=t&M64
   elif op==20:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else (0 if b==31 else x[b])
    if d!=31:x[d]=(va-vb)&M64
   assert ic<2_500_000
  return x,ic,l64,dc
 rng=random.Random(20261207);_gb=rng.getrandbits;f=w=0;c={}
 for B,is_c123,H,y,E,u,I,ret_lbl in J:
  lines=blks[B];assert(I+":")in lines and(ret_lbl+":")in lines and f"b {ret_lbl}"in lines;assert"and x15, x10, #0xfffffffffff80000"in lines and"sub x14, x10, x15"in lines;assert".Lb2i_fl16"not in"\n".join(lines)and".Lb2c_fl16"not in"\n".join(lines);lp_idx=next(i for i,l in enumerate(lines)if l.endswith("_lp64:")or l.endswith("_lp16:"));rt_idx=lines.index(ret_lbl+":");h=sum(1 for l in lines[lp_idx+1:rt_idx+3]if not l.endswith(":"));g=h/float(E);assert h==y;prog=comp(lines,ret_lbl);e=-1e9
  for al in(range(8)if H else (0,3,7)):
   for n in list(range(0,65))+[127,128,129,192,255,256,260]:
    SRC,BLK,TL=0x100000+8*al,0x200000,0x300000;t0=(_gb(6)<<58)|((rng.randrange(1,4)if is_c123 else 0)<<55);mem={};inp=[]
    for i in range(n):
     rec=(_gb(6)<<58)|(_gb(2)<<55)|_gb(40);mem[SRC+8*i]=rec;inp.append(rec)
    em=[]
    def _od(xr,mr):
     rx,fc=xr[15],xr[14];assert rx%64==0 and fc%8==0
     for off in range(0,fc,8):em.append(mr[rx+off])
    xo,ic,l64,_=run(prog,{12:SRC,10:BLK,11:TL,13:8*n,23:t0},mem,_od);assert xo[10]%64==0
    for a in range(BLK,xo[10],8):em.append(mem[a])
    for a in range(TL,xo[11],8):em.append(mem[a])
    assert sorted(em)==sorted(((r+t0)&(CLR57 if is_c123 else M64))for r in inp)and len(em)==n;f+=l64;exc=ic-g*n
    if exc>e:e=exc
  assert e<=u+1e-9
  for al in(3,):
   n=16500;SRC,BLK,TL=0x100000+8*al,0x400000,0x500000;t0=(19<<58)|((2 if is_c123 else 0)<<55);mem={SRC+8*i:((i&63)<<58)|((i&3)<<55)|(0x10000+i)for i in range(n)};inp=[mem[SRC+8*i]for i in range(n)];dr=[]
   def _od20(xr,mr):
    rx,fc=xr[15],xr[14];assert rx==BLK and fc>=131072 and fc%64==0
    for off in range(0,fc,8):dr.append(mr[rx+off])
    for r in(0,1,2,3,4,5,6,7,9,14,15,16,17):xr[r]=0xBAD0000000000000|r
   xo,_,l64,dc=run(prog,{12:SRC,10:BLK,11:TL,13:8*n,23:t0},mem,_od20);assert dc>=1 and xo[10]%64==0
   for a in range(BLK,xo[10],8):dr.append(mem[a])
   for a in range(TL,xo[11],8):dr.append(mem[a])
   assert sorted(dr)==sorted(((r+t0)&(CLR57 if is_c123 else M64))for r in inp)and len(dr)==n;f+=l64;w+=dc
  c[B]=dict(bulk_ops=h,exact_rate=round(g,6),max_exc_incl_ret=round(e,6),flush20k_ok=True)
 G=162.0/128.0+99.0/16384.0;K=162.0/128.0+47.0/16384.0;assert(99.0/64.0)+G<=float(coll["c_hit_hi_rot"])+1e-12;assert(0.25*(31.0/16.0)+0.75*(47.0/16.0))+K<=float(coll["c_hit_hi_u4"])+1e-12;assert 12.0+c["rev_b2_emit_id_ls64"]["max_exc_incl_ret"]<=float(coll["c_sb_hdr_rot"])+1e-12;assert 12.0+max(c["rev_b2_emit_id_ldp_st64b"]["max_exc_incl_ret"],c["rev_b2_emit_c123_ldp_st64b"]["max_exc_incl_ret"])<=float(coll["c_sb_hdr_u4"])+1e-12;return dict(ok=True,tot_ls64=f,tot_128k_flushes=w,w1_dual_stream_wired=True,emitters=c)
def verify_cb_spare2_mac_live(kernels_text,r_bls):
 blks=_extract_blocks(kernels_text);h=[l for l in blks["cb_spare2_load_z12"]if not l.endswith(":")];e=[l for l in blks["cb_spare2_mac_z12"]if not l.endswith(":")];g=[l for l in blks["row_red5_pos_z12"]if not l.endswith(":")];assert len(h)==6 and h[-1]=="ret"and len(e)==41 and e[-1]=="ret"and len(g)==40;c=int(0.7430*(1<<319));assert c+2*((1<<60)-1)*(r_bls-1)<(1<<64)*r_bls
 def ri(t):
  t=t.strip().lower();return 26 if t=="x_mu"else (29 if t=="sp"else (31 if t in("xzr","wzr")else int(t[1:])))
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
    if len(ps)==4:sh=ps[3].split();ns=int(sh[1][1:],0);b=((b<<ns)&M64)if sh[0]=="lsl"else (b>>ns)
    sv(ps[0],gv(ps[1])|b)
   elif op=="csel":assert ps[3].lower()=="hs";sv(ps[0],gv(ps[1])if C==1 else gv(ps[2]))
   else:raise AssertionError(s)
 mu=((1<<319)//r_bls)-(1<<64);rl=[(r_bls>>(64*j))&M64 for j in range(4)];rng=random.Random(20261207);SP,n,a,i=0x8000,0x10000,0x20000,r_bls-1;mwc={SP:n,SP+8:(1<<60)-1,SP+16:(1<<60)-1}
 for j in range(4):mwc[n+8*j]=mwc[n+32+8*j]=(i>>(64*j))&M64
 x=[0]*32;x[29]=SP;x[26]=mu
 for j in range(5):x[j]=(c>>(64*j))&M64
 for j in range(4):x[22+j]=rl[j]
 ex(e,x,mwc);ex(g,x,mwc);o=sum(x[j]<<(64*j)for j in range(4));assert o==(c+2*((1<<60)-1)*i)%r_bls and o<r_bls;d=[(rng.randrange(1<<60),rng.randrange(1<<60))for _ in range(16)];mem={SP+24:a}
 for ri_i,(r0,r1)in enumerate(d):mem[a+16*ri_i]=r0;mem[a+16*ri_i+8]=r1
 sent={r:(0xCAFE000000000000|r)for r in(17,19,20,21,27,28)}
 for f,(r0,r1)in enumerate(d):
  xr=[0]*32;xr[29],xr[26]=SP,mu
  for k,v in sent.items():xr[k]=v
  for j in range(4):xr[22+j]=rl[j]
  ex(h,xr,mem);assert mem[SP+24]==a+16*(f+1)and mem[SP+8]==r0 and mem[SP+16]==r1 and r0<(1<<60)and r1<(1<<60);assert all(xr[k]==v for k,v in sent.items())and[xr[22+j]for j in range(4)]==rl and xr[26]==mu
  for vj in range(16):
   acc=c if(f==0 and vj==0)else rng.randrange(c+1);y0=i if(f==0 and vj==0)else rng.randrange(r_bls);y1=i if(f==0 and vj==0)else rng.randrange(r_bls);yp=n+64*vj;mem[SP]=yp
   for j in range(4):mem[yp+8*j]=(y0>>(64*j))&M64;mem[yp+32+8*j]=(y1>>(64*j))&M64
   x=[0]*32;x[29],x[26]=SP,mu
   for j in range(5):x[j]=(acc>>(64*j))&M64
   for k,v in sent.items():x[k]=v
   for j in range(4):x[22+j]=rl[j]
   ex(e,x,mem);assert x[5]==r0 and x[6]==r1 and mem[SP+24]==a+16*(f+1);assert all(x[k]==v for k,v in sent.items())and[x[22+j]for j in range(4)]==rl and x[26]==mu;tot=sum(x[j]<<(64*j)for j in range(5));assert tot==acc+r0*y0+r1*y1 and tot<(1<<64)*r_bls;ex(g,x,mem);got=sum(x[j]<<(64*j)for j in range(4));assert got==(acc+r0*y0+r1*y1)%r_bls and got<r_bls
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
  elif op in("subs","adds"):is_i=a[2].startswith("#");P.append((6 if op=="subs"else 7,Rh(a[0],hdr),Rh(a[1],hdr),is_i,int(a[2][1:])if is_i else Rh(a[2],hdr)))
  elif op=="add":
   if len(a)==4 and a[3].lower().startswith("lsl #"):P.append((8,Rh(a[0],hdr),Rh(a[1],hdr),Rh(a[2],hdr),int(a[3].split("#")[1])))
   else:P.append((9,Rh(a[0],hdr),Rh(a[1],hdr),int(a[2][1:])))
  elif op in("b.lo","b.hs","b.eq","b.ne"):P.append((10,{"b.lo":0,"b.hs":1,"b.eq":2,"b.ne":3}[op],lb[a[0]]))
  elif op=="tbz":P.append((11,Rh(a[0],hdr),int(a[1][1:]),lb[a[2]]))
  elif op in("ld64b","st64b"):b,_=A(a[1],hdr);P.append((12 if op=="ld64b"else 13,Rh(a[0],hdr),b))
  elif op in("ldp","stp"):
   s2=",".join(a[2:]).strip();r1,r2=Rh(a[0],hdr),Rh(a[1],hdr);mp=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]!$",s2)
   if mp:P.append((14 if op=="ldp"else 15,r1,r2,Rh(mp.group(1),hdr),int(mp.group(2)),True,hdr))
   else:b,po=A(s2,hdr);P.append((14 if op=="ldp"else 15,r1,r2,b,po,False,hdr))
  elif op in("ldr","str"):
   s1=",".join(a[1:]).strip();r1=Rh(a[0],hdr);mo=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]$",s1)
   if mo:P.append((16 if op=="ldr"else 17,r1,Rh(mo.group(1),hdr),int(mo.group(2)),True))
   else:b,po=A(s1,hdr);P.append((16 if op=="ldr"else 17,r1,b,po,False))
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
    if(not C)if k==0 else (C if k==1 else (Z if k==2 else (not Z))):pc=t[2]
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
 rng=random.Random(20261201);_gb=rng.getrandbits;mx=-1e9;t64=0;c=0;cases=[(k,cap)for k in range(256)]+[(k,1024)for k in(128,129,192,255,256,300)]+[(k,2048)for k in(256,257,384,385)];e=1024;d=4096;f=sum(((8*kl+63)&-64)for kl,_ in cases);rxb=((d+f+127)&-64);mem=bytearray(rxb+max(cap if cap<65536 else 4096,4096)+64)
 for a in range(d,d+f,8):struct.pack_into("<Q",mem,a,POISON)
 cur=d;q=[]
 for k,(kl,_)in enumerate(cases):
  z=8*kl;h=(z+63)&-64;j=h-z;assert cur%64==0 and 0<=j<=56 and j%8==0;struct.pack_into("<Q",mem,e+8*k,cur|j);pts=[_gb(9)for _ in range(kl)];q.append(pts)
  for i,p in enumerate(pts):struct.pack_into("<Q",mem,cur+8*i,p)
  c+=j//8;cur+=h
 struct.pack_into("<Q",mem,e+8*len(cases),cur);assert cur==d+f and c>0
 for k,(kl,cp)in enumerate(cases):
  sl=bytearray(512);rf=bytearray(512)
  for p in q[k]:rf[p]=(rf[p]+13)&255
  g=[0]*32;g[0]=k;g[23]=e;g[26]=13;g[28]=rxb;g[17]=cp;n,n64=run(g,mem,sl);t64+=n64;w=struct.unpack_from("<Q",mem,e+8*k)[0]&-64;assert sl==rf and g[19]==w+8*kl and g[27]==0 and n64==3*sum(min(8*kl-o,cp)//64 for o in range(0,8*kl,cp))
  if cp==cap:mx=max(mx,n-1.78125*kl)
  else:assert n<=1.78125*kl+mx+28*(-(-8*kl//cp)-1)
 lk=6.0+mx;assert lk<=lk_cap;rm2={"x_rx":15,"x_fcnt":14,"w_lp":28,"sp":31}
 def R2(t):
  t=t.strip().lower();return rm2[t]if t in rm2 else int(t[1:])
 u,lb2=[],{}
 for nm in("rev_b2_rx_drain_pre128","rev_b2_rx_drain_u128","rev_b2_rx_drain_bin64"):
  for l in bl[nm]:
   if l.endswith(":"):lb2[l[:-1]]=len(u)
   else:u.append(l)
 P2=[]
 for ins in u:
  op,r=(ins.split(None,1)+[""])[:2];a=[x.strip()for x in re.split(r",(?![^\[]*\])",r)]
  if op in("subs","adds"):is_i=a[2].startswith("#");P2.append((0 if op=="subs"else 1,R2(a[0]),R2(a[1]),is_i,int(a[2][1:])if is_i else R2(a[2])))
  elif op=="add":P2.append((2,R2(a[0]),R2(a[1]),int(a[2][1:])))
  elif op in("b.lo","b.hs","b.eq"):P2.append((3,{"b.lo":0,"b.hs":1,"b.eq":2}[op],lb2[a[0]]))
  elif op=="tbz":P2.append((4,R2(a[0]),int(a[1][1:]),lb2[a[2]]))
  elif op=="cbnz":P2.append((5,R2(a[0]),lb2[a[1]]))
  elif op=="ld64b":m=re.match(r"^\[([^,\]]+)\]$",a[1]);P2.append((6,R2(a[0]),R2(m.group(1))))
  elif op in("ldp","stp"):
   s2=",".join(a[2:]).strip();r1,r2=R2(a[0]),R2(a[1]);mp=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]!$",s2)
   if mp:P2.append((7 if op=="ldp"else 8,r1,r2,R2(mp.group(1)),int(mp.group(2)),True))
   else:m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s2);P2.append((7 if op=="ldp"else 8,r1,r2,R2(m.group(1)),int(m.group(2)or 0),False))
  elif op in("ldr","str"):
   s1=",".join(a[1:]).strip();r1=R2(a[0]);mo=re.match(r"^\[([^,\]]+),\s*#(-?\d+)\]$",s1)
   if mo:P2.append((9 if op=="ldr"else 10,r1,R2(mo.group(1)),int(mo.group(2)),True))
   else:m=re.match(r"^\[([^,\]]+)\](?:,\s*#(\d+))?$",s1);P2.append((9 if op=="ldr"else 10,r1,R2(m.group(1)),int(m.group(2)or 0),False))
  elif op=="staddb":m=re.match(r"^\[([^,\]]+)\]$",a[1]);P2.append((11,R2(a[0]),R2(m.group(1))))
  else:raise AssertionError(f"b2 drain op: {op} {a}")
 P2=tuple(P2);np2=len(P2);B=0;m64=M64
 for kl in range(256):
  tx=4096;sp0=32768;mem=bytearray(sp0+64);pts=[_gb(9)for _ in range(kl)];sl=bytearray(512);rf=bytearray(512)
  for i,p in enumerate(pts):_p1(mem,tx+8*i,p);rf[p]=(rf[p]+19)&255
  g=[0]*32;g[15]=tx;g[14]=8*kl;g[28]=19;g[31]=sp0;g[1]=0x1111;g[2]=0x2222;g[3]=0x3333;pc=0;C=Z=False
  while pc<np2:
   t=P2[pc];pc+=1;op=t[0]
   if op==11:ad=g[t[2]];sl[ad]=(sl[ad]+(g[t[1]]&255))&255
   elif op==6:ad=g[t[2]];assert(ad&63)==0;B+=1;r0=t[1];g[r0:r0+8]=_u8(mem,ad)
   elif op==2:g[t[1]]=(g[t[2]]+t[3])&m64
   elif op==0:x=g[t[2]];y=t[4]if t[3]else g[t[4]];v=(x-y)&m64;C=x>=y;g[t[1]]=v;Z=(v==0)
   elif op==1:x=g[t[2]];y=t[4]if t[3]else g[t[4]];s=x+y;v=s&m64;C=s>m64;g[t[1]]=v;Z=(v==0)
   elif op==3:
    k=t[1]
    if(not C)if k==0 else (C if k==1 else Z):pc=t[2]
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
 return dict(b1a_cases=266,b1a_long_lk_live=round(lk,4),ld64b_ops=t64,p64_poison_pad_words=c,p64_hdr_e2e_ok=True,b2_rx_cases=256,b2_rx_ld64b_ops=B,unaligned=0)
