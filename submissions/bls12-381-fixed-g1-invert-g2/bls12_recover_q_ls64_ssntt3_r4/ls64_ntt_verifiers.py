"""ls64_ntt_verifiers.py — Verbatim live AArch64 +ls64 emulators for 2^49 Signed-Shoup NTT3, emit_id_ls64, LA SpMV, mont3/4_cios, & bmul_6_l1."""
import math, random, re
from decimal import Decimal, localcontext
from fractions import Fraction as F
M64=(1<<64)-1;S63=1<<63
_u64=lambda v:v&M64
_s64=lambda v:(v&M64)-(1<<64)if(v&M64)>=S63 else(v&M64)
_clz64=lambda v:64 if(v&M64)==0 else 64-(v&M64).bit_length()
def _xb(kt,nm,mp=None):
 m=re.search(rf"```asm\n; kernel: {re.escape(nm)} [^\n]*\n(.*?)```",kt,flags=re.S);assert m,nm
 out=[]
 for ln in m.group(1).splitlines():
  s=ln.split(";")[0].strip()
  if not s:continue
  if mp and not s.endswith(":"):
   for k in sorted(mp,key=len,reverse=True):s=re.sub(rf"\b{re.escape(k)}\b",mp[k],s)
  out.append(s)
 return out
def _emu(lines,regs,mem,stops=None,ms=5000000,sb2=None,stop_lbl=None):
 ins=[];lbs={}
 for s in lines:
  if s.endswith(":"):lbs[s[:-1]]=len(ins);continue
  p=s.replace("["," [ ").replace("]"," ] ").replace(","," ").split();ins.append((p[0],p[1:],s))
 R=[0]*32
 for k,v in regs.items():R[31 if k=="sp" else int(k[1:])]=v&M64
 stp=set(stops or());stop_pc=lbs[stop_lbl]if stop_lbl else -1
 ri=lambda t:31 if t in("xzr","wzr","sp")else int(t[1:])
 rv=lambda t:0 if t in("xzr","wzr")else(R[31]if t=="sp" else((R[int(t[1:])]&0xFFFFFFFF)if t[0]=="w" else R[int(t[1:])]))
 def rs(t,v):
  if t in("xzr","wzr"):return
  if t=="sp":R[31]=v&M64;return
  R[int(t[1:])]=(v&0xFFFFFFFF)if t[0]=="w" else(v&M64)
 im=lambda t:int(t[1:],0)
 def g8(a):assert(a&7)==0,f"unal {a:#x}";return mem.get(a,0)
 def s8(a,v):assert(a&7)==0,f"unal {a:#x}";mem[a]=v&M64
 pc=st=Z=N=C=V=0
 while pc<len(ins):
  if pc==stop_pc:break
  op,a,raw=ins[pc];pc+=1;st+=1;assert st<=ms,raw
  if op=="ret":break
  if op=="ld64b":
   r0=int(a[0][1:]);ad=rv(a[2]);assert(ad&63)==0,f"unal64 {ad:#x}"
   for k in range(8):R[r0+k]=g8(ad+8*k)
  elif op=="st64b":
   r0=int(a[0][1:]);ad=rv(a[2]);assert(ad&63)==0,f"unal64 {ad:#x}"
   for k in range(8):s8(ad+8*k,R[r0+k])
  elif op=="staddb":
   ad=rv(a[2]);sb2[ad]=(sb2.get(ad,0)+(rv(a[0])&255))&255
  elif op in("ldp","stp"):
   ad=rv(a[3]);po=(a[4]=="]");pre=(not po and len(a)>6 and a[6]=="!")
   o=0 if po else im(a[4])
   if pre:ad=(ad+o)&M64;rs(a[3],ad);o=0
   if op=="ldp":R[ri(a[0])]=g8(ad+o);R[ri(a[1])]=g8(ad+o+8)
   else:s8(ad+o,rv(a[0]));s8(ad+o+8,rv(a[1]))
   if po and len(a)>5:rs(a[3],ad+im(a[5]))
  elif op in("ldr","str","ldrb"):
   ad=rv(a[2]);po=(a[3]=="]");o=0 if po else im(a[3])
   if op=="ldr":R[ri(a[0])]=g8(ad+o)
   elif op=="str":s8(ad+o,rv(a[0]))
   else:rs(a[0],(mem.get((ad+o)&~7,0)>>(8*((ad+o)&7)))&255)
   if po and len(a)>4:rs(a[2],ad+im(a[4]))
  elif op=="mov":rs(a[0],im(a[1])if a[1].startswith("#")else rv(a[1]))
  elif op=="add":
   v2=im(a[2])if a[2].startswith("#")else((rv(a[2])<<im(a[4]))if len(a)>3 and a[3]=="lsl" else((rv(a[2])>>im(a[4]))if len(a)>3 and a[3]=="lsr" else rv(a[2])))
   rs(a[0],rv(a[1])+v2)
  elif op in("adds","adcs"):
   v1=rv(a[1]);v2=im(a[2])if a[2].startswith("#")else rv(a[2]);t=v1+v2+(C if op=="adcs" else 0);r=t&M64
   C=int(t>=1<<64);Z=int(r==0);N=int(r>=S63);V=int(((v1^r)&(v2^r))>=S63);rs(a[0],r)
  elif op=="adc":rs(a[0],rv(a[1])+rv(a[2])+C)
  elif op=="sub":rs(a[0],rv(a[1])-(im(a[2])if a[2].startswith("#")else rv(a[2])))
  elif op in("subs","sbcs","cmp"):
   v1=rv(a[0]if op=="cmp" else a[1]);s2=a[1]if op=="cmp" else a[2];v2=im(s2)if s2.startswith("#")else rv(s2)
   t=v1+(v2^M64)+(C if op=="sbcs" else 1);r=t&M64
   C=int(t>=1<<64);Z=int(r==0);N=int(r>=S63);V=int(((v1^v2)&(v1^r))>=S63)
   if op!="cmp":rs(a[0],r)
  elif op=="sbc":rs(a[0],rv(a[1])+(rv(a[2])^M64)+C)
  elif op=="csel":
   cc=a[3];ok=(N!=V)if cc=="lt" else((N==V)if cc=="ge" else((C==1)if cc=="hs" else((C==0)if cc=="lo" else(Z==1))))
   rs(a[0],rv(a[1])if ok else rv(a[2]))
  elif op=="mul":rs(a[0],rv(a[1])*rv(a[2]))
  elif op=="smulh":rs(a[0],(_s64(rv(a[1]))*_s64(rv(a[2])))>>64)
  elif op=="umulh":rs(a[0],(rv(a[1])*rv(a[2]))>>64)
  elif op=="msub":rs(a[0],rv(a[3])-rv(a[1])*rv(a[2]))
  elif op=="and":rs(a[0],rv(a[1])&(im(a[2])if a[2].startswith("#")else rv(a[2])))
  elif op=="orr":rs(a[0],rv(a[1])|((rv(a[2])>>im(a[4]))if len(a)>3 and a[3]=="lsr" else rv(a[2])))
  elif op=="eor":rs(a[0],rv(a[1])^rv(a[2]))
  elif op=="lsl":rs(a[0],rv(a[1])<<((im(a[2])if a[2].startswith("#")else rv(a[2]))&63))
  elif op=="asr":rs(a[0],_s64(rv(a[1]))>>(im(a[2])&63))
  elif op=="clz":rs(a[0],_clz64(rv(a[1])))
  elif op in("b","b.ne","b.eq","b.hs","b.lo"):
   tk=(op=="b")or(op=="b.ne" and not Z)or(op=="b.eq" and Z)or(op=="b.hs" and C)or(op=="b.lo" and not C)
   if tk:
    if a[0]in stp:break
    pc=lbs[a[0]]
  elif op in("tbz","tbnz"):
   bit=(rv(a[0])>>im(a[1]))&1
   if(bit==0 if op=="tbz" else bit==1):
    if a[2]in stp:break
    pc=lbs[a[2]]
  elif op in("cbz","cbnz"):
   v0=rv(a[0])
   if(v0==0 if op=="cbz" else v0!=0):
    if a[1]in stp:break
    pc=lbs[a[1]]
  else:raise ValueError(raw)
 return st,R
def _sp(w,p):
 ws=w-p if w>p//2 else w;wh=((ws<<64)+(p>>1))//p
 assert abs((ws<<64)-wh*p)<=p//2 and -(1<<63)<=wh<(1<<63);return ws&M64,wh&M64
def _ptw(mem,ptr,vals,p):
 for v in vals:ws,wh=_sp(v,p);mem[ptr]=ws;mem[ptr+8]=wh;ptr+=16
 return ptr
def _pr(p):
 fs=[];t=p-1;d=2
 while d*d<=t:
  if t%d==0:
   fs.append(d)
   while t%d==0:t//=d
  d+=1
 if t>1:fs.append(t)
 return next(g for g in range(2,p)if all(pow(g,(p-1)//f,p)!=1 for f in fs))
def verify_ss_ntt3_live(kt,ps):
 assert len(ps)==3 and math.log2(ps[0]*ps[1]*ps[2])>181.16
 T64=1<<64;mx_dit=F(0);mx_dif=F(0)
 for p in ps:
  assert (p-1)%(3*(1<<49))==0 and ((1<<63)-1)/p>6.04 and (12.0*p)/T64>=0.972 and pow(2,p-1,p)==1 and pow(3,p-1,p)==1
  hp=p//2
  for ws in(-hp,-hp+1,-2,-1,0,1,2,hp-1,hp):
   w=ws%p;ws2,whu=_sp(w,p);wh=_s64(whu);assert _s64(ws2)==ws
   cs=[0,1,-1,p-1,1-p,6*p,-6*p,(T64+12)//13]
   if wh:q0=(T64+abs(wh)-1)//abs(wh);cs+=[q0,-q0,q0-1,1-q0]
   for a in cs:
    if abs(a)>6*p:continue
    r=a*ws-((a*wh)>>64)*p;B=F(abs(a),p);assert r%p==(a*w)%p and -B*p/24<=r<(1+B/24)*p
  LIM=F(S63-1,p);dc=1-F(12*p,T64);ks=F(p-1,2*T64);assert ks<F(1,24)
  ai=lambda x,y:(x[0]+y[0],x[1]+y[1]);si=lambda x,y:(x[0]-y[1],x[1]-y[0]);hu=lambda *xs:(min(x[0]for x in xs),max(x[1]for x in xs));ma=lambda x:max(abs(x[0]),abs(x[1]))
  cl=lambda x:(x[0]*dc,x[1]*dc+1);ms=lambda x:(-ma(x)*ks,1+ma(x)*ks)
  I0=(F(0),F((T64-1)*(T64-(T64//p)*p),T64*p)+1);assert I0[1]<2
  for r3 in(0,1):
   for k2 in range(4,50):
    I=I0
    if r3:
     a0=cl(I);t1=ms(I);t2=ms(I);df=si(t1,t2);sm=ai(t1,t2);m=ai(a0,ms(sm));dj=ms(df);I=hu(ai(a0,sm),ai(m,dj),si(m,dj));assert ma(I)<=LIM
    if k2&1:t1=ms(I);I=hu(ai(I,t1),si(I,t1));assert ma(I)<=LIM
    ci=0 if(r3 and(k2&1))else 1
    for _ in range(k2//2):
     t1=ms(I);t2=ms(I);t3=ms(I);s1=si(t1,t3);j1=ms(ai(t1,t3));a0=cl(I)if ci==0 else I;u0=si(a0,t2);u1=ai(a0,t2);I=hu(ai(u0,s1),si(u0,s1),ai(u1,j1),si(u1,j1));assert ma(I)<=LIM;ci^=1
    mx_dit=max(mx_dit,ma(I));assert ma(I)*ma(I)*p*p<(1<<127);bp=ma(I)*ma(I)*F(p,T64)+F(1,2);assert bp<=LIM;Is=ms((-bp,bp))
    for _ in range(k2//2):
     s0=ai(Is,Is);d0=si(Is,Is);s1=ai(Is,Is);d1=si(Is,Is);j1=ms(d1);ts=(ai(s0,s1),si(s0,s1),ai(d0,j1),si(d0,j1));assert all(ma(z)<=LIM for z in ts);Is=hu(cl(ts[0]),ms(ts[1]),ms(ts[2]),ms(ts[3]))
    if k2&1:s=ai(Is,Is);d=si(Is,Is);assert ma(s)<=LIM and ma(d)<=LIM;Is=hu(cl(s),ms(d))
    if r3:
     df=si(Is,Is);sm=ai(Is,Is);m=ai(Is,ms(sm));dj=ms(df);ts=(ai(Is,sm),ai(m,dj),si(m,dj));assert all(ma(z)<=LIM for z in ts);Is=hu(cl(ts[0]),ms(ts[1]),ms(ts[2]))
    assert Is[0]>-1 and Is[1]<2;mx_dif=max(mx_dif,ma(Is))
 nms=("ntt_in_red_ls64","ntt_scale_ls64","ntt_ss_r4_dit_c_ls64","ntt_ss_r4_dit_nc_ls64","ntt_ss_r4_dif_c_ls64","ntt_ss_r4_dit_m4","ntt_ss_r4_dit_m1","ntt_ss_r4_dif_m1","ntt_ss_r4_dif_m4","ntt_pwise_mont_ls64","ntt_ss_r2_dit","ntt_ss_r2_dif","ntt_ss_r3_dit","ntt_ss_r3_dif","ntt_crt3_garner")
 B={nm:_xb(kt,nm)for nm in nms};gs=[_pr(p)for p in ps];mxr=0.0
 for bits,Ns in((64,(32,48,64,96,128,192,256)),(56,(48,64,192,256))):
  for N in Ns:
   rng=random.Random(20261206+N+bits)
   Av=[rng.randrange(1<<bits)for _ in range(N//2)]+[0]*(N//2);Bv=[rng.randrange(1<<bits)for _ in range(N//2)]+[0]*(N//2)
   rf=[0]*N
   for i in range(N//2):
    for j in range(N//2):rf[i+j]+=Av[i]*Bv[j]
   mem={};bA,bB,bO=0x10000,0x20000,0xb0000;bP=[0x30000,0x40000,0x50000];bQ=[0x60000,0x70000,0x80000];s0,s1,tw,ct=0x90000,0x90100,0xa0000,0xc0000
   for i in range(N):mem[bA+8*i]=Av[i];mem[bB+8*i]=Bv[i]
   ops=0;r3=(N%3==0);n2=N//3 if r3 else N;k2=n2.bit_length()-1;odd=(k2&1)==1
   for pi,p in enumerate(ps):
    wN=pow(gs[pi],(p-1)//N,p);wNi=pow(wN,-1,p);J=pow(wN,N//4,p);Ji=pow(J,-1,p);W3=pow(wN,N//3,p)if r3 else 1;W3i=pow(W3,-1,p)if r3 else 1
    i2=(p+1)//2;Jp=_sp(J,p);Jip=_sp(Ji,p)
    if bits==64:
     mu=(1<<64)//p
     for src,dst in((bA,bP[pi]),(bB,bQ[pi])):ops+=_emu(B["ntt_in_red_ls64"],{"x17":mu,"x19":p,"x20":src,"x21":dst,"x27":N},mem)[0]
    else:
     for i in range(N):mem[bP[pi]+8*i]=Av[i];mem[bQ[pi]+8*i]=Bv[i]
    st=[];ex=[0];cS=N
    if r3:st.append(("r3",cS//3,list(ex)));ex=[e//3+k*(N//3)for e in ex for k in(0,1,2)];cS//=3
    if odd:st.append(("r2",cS//2,list(ex)));ex=[e//2+k*(N//2)for e in ex for k in(0,1)];cS//=2
    while cS>1:st.append(("r4",cS//4,list(ex)));ex=[e//4+k*(N//4)for e in ex for k in(0,1,2,3)];cS//=4
    for ab in(bP[pi],bQ[pi]):
     r4i=1 if(r3 and odd)else 0
     for kd,m,el in st:
      if kd=="r3":
       cs,cd=(-i2)%p,(W3+i2)%p
       for gi,e in enumerate(el):
        w=pow(wN,e//3,p);_ptw(mem,tw,(w,(w*w)%p,cs,cd),p);gb=ab+8*gi*3*m
        ops+=_emu(B["ntt_ss_r3_dit"],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x26":tw,"x27":m},mem)[0]
      elif kd=="r2":
       for gi,e in enumerate(el):
        ws,wh=_sp(pow(wN,e//2,p),p);gb=ab+8*gi*2*m
        ops+=_emu(B["ntt_ss_r2_dit"],{"x16":ws,"x17":wh,"x19":p,"x20":gb,"x21":gb+8*m,"x27":m},mem)[0]
      elif m>=8:
       kn="ntt_ss_r4_dit_nc_ls64" if(r4i%2==0)else "ntt_ss_r4_dit_c_ls64";r4i+=1
       for gi,e in enumerate(el):
        w=pow(wN,e//4,p);w2=(w*w)%p;_ptw(mem,tw,(w,(-w2)%p,(-(w2*w))%p,J),p);gb=ab+8*gi*4*m
        ops+=_emu(B[kn],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x23":gb+24*m,"x24":s0,"x25":s1,"x26":tw,"x27":m},mem)[0]
      else:
       ptr=tw
       for e in el:w=pow(wN,e//4,p);w2=(w*w)%p;ptr=_ptw(mem,ptr,(w,(-w2)%p,(-(w2*w))%p),p)
       kn="ntt_ss_r4_dit_m4" if m==4 else "ntt_ss_r4_dit_m1";tr="x22" if m==4 else "x23"
       ops+=_emu(B[kn],{"x19":p,"x20":ab,tr:tw,"x24":Jp[0],"x25":Jp[1],"x26":12,"x27":N},mem)[0]
    ops+=_emu(B["ntt_pwise_mont_ls64"],{"x19":p,"x20":bP[pi],"x21":bQ[pi],"x22":pow(p,-1,1<<64),"x23":N},mem)[0]
    scs,sch=_sp((pow(N,-1,p)*((1<<64)%p))%p,p)
    ops+=_emu(B["ntt_scale_ls64"],{"x16":scs,"x17":sch,"x19":p,"x20":bP[pi],"x27":N},mem)[0]
    for kd,m,el in reversed(st):
     if kd=="r4" and m<8:
      ptr=tw
      for e in el:w=pow(wNi,e//4,p);w2=(w*w)%p;ptr=_ptw(mem,ptr,(w,w2,(w2*w)%p),p)
      kn="ntt_ss_r4_dif_m4" if m==4 else "ntt_ss_r4_dif_m1";tr="x22" if m==4 else "x23"
      ops+=_emu(B[kn],{"x19":p,"x20":bP[pi],tr:tw,"x24":Jip[0],"x25":Jip[1],"x26":12,"x27":N},mem)[0]
     elif kd=="r4":
      for gi,e in enumerate(el):
       w=pow(wNi,e//4,p);w2=(w*w)%p;_ptw(mem,tw,(w,w2,(w2*w)%p,Ji),p);gb=bP[pi]+8*gi*4*m
       ops+=_emu(B["ntt_ss_r4_dif_c_ls64"],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x23":gb+24*m,"x24":s0,"x25":s1,"x26":tw,"x27":m},mem)[0]
     elif kd=="r2":
      for gi,e in enumerate(el):
       ws,wh=_sp(pow(wNi,e//2,p),p);gb=bP[pi]+8*gi*2*m
       ops+=_emu(B["ntt_ss_r2_dif"],{"x16":ws,"x17":wh,"x19":p,"x20":gb,"x21":gb+8*m,"x26":12,"x27":m},mem)[0]
     else:
      cs,cd=(-i2)%p,(W3i+i2)%p
      for gi,e in enumerate(el):
       w=pow(wNi,e//3,p);_ptw(mem,tw,(w,(w*w)%p,cs,cd),p);gb=bP[pi]+8*gi*3*m
       ops+=_emu(B["ntt_ss_r3_dif"],{"x19":p,"x20":gb,"x21":gb+8*m,"x22":gb+16*m,"x26":tw,"x27":m},mem)[0]
    for i in range(N):gv=_s64(mem[bP[pi]+8*i]);assert abs(gv)<2*p and gv%p==rf[i]%p
   p0,p1,p2=ps;p01=p0*p1;mem[ct]=p2
   for o,v,md in((8,pow(p0,-1,p1),p1),(24,p0%p2,p2),(40,pow(p01%p2,-1,p2),p2)):_ptw(mem,ct+o,(v,),md)
   mem[ct+56]=p01&M64;mem[ct+64]=p01>>64
   ops+=_emu(B["ntt_crt3_garner"],{"x19":bO,"x20":bP[0],"x21":bP[1],"x22":bP[2],"x23":N,"x24":0,"x25":0,"x26":ct,"x27":p0,"x28":p1},mem)[0]
   if bits==64:assert sum(mem[bO+8*i]<<(64*i)for i in range(N))==sum(Av[i]<<(64*i)for i in range(N//2))*sum(Bv[i]<<(64*i)for i in range(N//2))
   mod=N*(27.50*k2+(16.0 if odd else 0.0)+(86.0 if r3 else 0.0)+(144.0 if bits==64 else 128.0))
   assert ops<=mod,f"{bits}b N={N}:{ops}>{mod}";mxr=max(mxr,ops/mod)
 return dict(ss_ntt3_11_e2e_ok=True,max_model_ratio=round(mxr,4),max_dit_p=round(float(mx_dit),4),max_dif_p=round(float(mx_dif),4),depths_proved=92*3)
def verify_emit_id_ls64_live(kt,coll):
 mp={"x_cnt":"x13","x_t0":"x23","x_rx":"x15","x_fcnt":"x14","w_lp":"w28"}
 blk=[]
 for nm in("rev_b2_emit_id_ls64","rev_b2_flush_x10","rev_b2_rx_drain_pre128","rev_b2_rx_drain_u128","rev_b2_rx_drain_bin64"):blk+=_xb(kt,nm,mp)
 rng=random.Random(20261207);t0=0x10000000;mx=-1e9;sp0=0x300000
 for n in(1,2,3,7,8,15,16,17,31,63,64,71,77,128,143,200):
  for am in range(8):
   for bm in range(8):
    if n>80 and(am>1 or bm>1):continue
    sr,ds=0x100000+8*am,0x200000+8*bm;mem={};vs=[rng.randrange(1<<40)for _ in range(n)]
    for i,v in enumerate(vs):mem[sr+8*i]=v
    o,R=_emu(blk,{"x10":ds,"x12":sr,"x13":8*n,"x16":0,"x23":t0,"x28":19,"sp":sp0},mem,sb2={},stop_lbl=".Lb2i_ls_done")
    assert sorted(mem[ds+8*i]for i in range(n))==sorted((v+t0)&M64 for v in vs)and R[10]==ds+8*n and R[16]==0 and R[31]==sp0
    mx=max(mx,o-1.5625*n)
 ch=float(coll.get("c_sb_hdr_rot",coll["c_sb_hdr_u4"]));assert 10.0+mx<=ch+1e-9,f"10+{mx:.4f}>{ch}"
 tx0=0x200000;fl_cases=0
 for bm,n in((0,200),(1,200),(3,200),(7,200),(3,16600)):
  pre=16320+bm;ds=tx0+8*pre;sr=0x100000+8*(bm&7);mem={};sb2={};exp={}
  for i in range(pre):
   tg=rng.randrange(4096);mem[tx0+8*i]=tg;exp[tg]=(exp.get(tg,0)+19)&255
  vs=[rng.randrange(4096)for _ in range(n)]
  for i,v in enumerate(vs):mem[sr+8*i]=v;tg=(v+t0)&M64;exp[tg]=(exp.get(tg,0)+19)&255
  o,R=_emu(blk,{"x10":ds,"x12":sr,"x13":8*n,"x16":0,"x23":t0,"x28":19,"sp":sp0},mem,sb2=sb2,stop_lbl=".Lb2i_ls_done",ms=2000000)
  assert tx0<=R[10]<tx0+0x20000 and R[16]==0 and R[31]==sp0 and len(sb2)>0
  rem=(R[10]-tx0)//8;nf=pre+n-rem;assert nf>=16384
  for i in range(rem):tg=mem[tx0+8*i];sb2[tg]=(sb2.get(tg,0)+19)&255
  assert sb2==exp and o<=1.5625*n+1.281*nf+39.0;fl_cases+=1
 return dict(emit_id_ls64_ok=True,emit_id_ls64_max_exc=round(mx,4),c_sb_hdr_rot=ch,flush_crossing_cases=fl_cases)
def verify_la_ls64_and_arith_live(kt,r_bls):
 rng=random.Random(20261208);K=16;vb,cb,sb=0x10000,0x20000,0x30000
 for neg in(False,True):
  sgn=-1 if neg else 1
  blk=_xb(kt,"gen_run1_2v_neg_z12" if neg else "gen_run1_2v_z12");mem={}
  vs=[[rng.getrandbits(256),rng.getrandbits(256)]for _ in range(K)]
  for i in range(K):
   for w in range(4):mem[vb+64*i+8*w]=(vs[i][0]>>(64*w))&M64;mem[vb+64*i+32+8*w]=(vs[i][1]>>(64*w))&M64
  cs=[rng.randrange(K)for _ in range(8)];sc=[rng.randrange(1,256)for _ in range(8)]
  for i,c in enumerate(cs):mem[cb+8*i]=64*c
  mem[sb]=sum(sc[i]<<(8*i)for i in range(8));a0,a1=rng.getrandbits(290)+(1<<295),rng.getrandbits(290)+(1<<295)
  Ri={"x9":vb,"x21":cb,"x23":sb,"x24":4,**{f"x{10+w}":(a0>>(64*w))&M64 for w in range(5)},**{f"x{rn}":(a1>>(64*w))&M64 for w,rn in enumerate((15,16,17,19,20))}}
  o,R=_emu(blk,Ri,mem);assert o==304
  assert sum(R[10+w]<<(64*w)for w in range(5))==(a0+sgn*sum(sc[i]*vs[cs[i]][0]for i in range(8)))%(1<<320)
  assert sum(R[rn]<<(64*w)for w,rn in enumerate((15,16,17,19,20)))==(a1+sgn*sum(sc[i]*vs[cs[i]][1]for i in range(8)))%(1<<320)
  b1=_xb(kt,"unit_run_1vec4_neg_z12" if neg else "unit_run_1vec4_z12");m1={};v1=[rng.getrandbits(256)for _ in range(K)]
  for i in range(K):
   for w in range(4):m1[vb+32*i+8*w]=(v1[i]>>(64*w))&M64
  c1=[rng.randrange(K)for _ in range(16)]
  for i,c in enumerate(c1):m1[cb+8*i]=512*c
  o1,R1=_emu(b1,{"x4":cb,"x5":8,"x6":vb,**{f"x{8+w}":(a0>>(64*w))&M64 for w in range(5)}},m1)
  assert o1==140 and sum(R1[8+w]<<(64*w)for w in range(5))==(a0+sgn*sum(v1[c]for c in c1))%(1<<320)
  bg=_xb(kt,"gen_run1_1v_neg_z12" if neg else "gen_run1_1v_z12");m1[sb]=mem[sb]
  og,Rg=_emu(bg,{"x9":vb,"x21":cb,"x23":sb,"x24":4,**{f"x{10+w}":(a0>>(64*w))&M64 for w in range(5)}},m1)
  assert og==176 and sum(Rg[10+w]<<(64*w)for w in range(5))==(a0+sgn*sum(sc[i]*v1[c1[i]]for i in range(8)))%(1<<320)
 bm,bp=_xb(kt,"row_red5_mid_z12",{"x_mu":"x26"}),_xb(kt,"row_red5_pos_z12",{"x_mu":"x26"})
 mu=((1<<319)//r_bls)-(1<<64);rl=[(r_bls>>(64*w))&M64 for w in range(4)]
 for tv in[0,1,r_bls-1,r_bls,2*r_bls-1,1<<290,4096*255*(r_bls-1)]+[rng.randrange(1<<296)for _ in range(64)]:
  om,Rm=_emu(bm,{"x26":mu,**{f"x{w}":(tv>>(64*w))&M64 for w in range(5)},**{f"x{22+w}":rl[w]for w in range(4)}},{})
  vm=sum(Rm[w]<<(64*w)for w in range(4));assert om==30 and vm<1.11*r_bls and vm<(1<<256)and vm%r_bls==tv%r_bls
  _,Rp=_emu(bp,{"x26":mu,"x4":0,**{f"x{w}":Rm[w]for w in range(4)},**{f"x{22+w}":rl[w]for w in range(4)}},{})
  assert sum(Rp[w]<<(64*w)for w in range(4))==tv%r_bls
 for Ll,kn,cap in((3,"mont3_cios",108),(4,"mont4_cios",192)):
  blk=_xb(kt,kn);Rm=1<<(64*Ll)
  mds=[r_bls if Ll==4 else((1<<191)-19),Rm-1,Rm-59,(1<<(64*Ll-1))+1]+[rng.getrandbits(64*Ll)|1|(1<<(64*Ll-2))for _ in range(28)]
  for md in mds:
   n0=(-pow(md,-1,1<<64))&M64;ri=pow(Rm,-1,md);a,b=rng.randrange(md),rng.randrange(md)
   Ri={**{f"x{j}":(a>>(64*j))&M64 for j in range(Ll)},**{f"x{Ll+j}":(b>>(64*j))&M64 for j in range(Ll)},**{f"x{2*Ll+j}":(md>>(64*j))&M64 for j in range(Ll)},f"x{3*Ll}":n0}
   o,R=_emu(blk,Ri,{});assert o<=cap and sum(R[j]<<(64*j)for j in range(Ll))==(a*b*ri)%md
 bbm=_xb(kt,"bmul_6_l1")
 with localcontext()as ctx:
  ctx.prec=50;p2=lambda e:Decimal(2)**e
  for ti in range(100):
   ra,ia,ea,sa=(1<<58,1<<58,1<<40,0)if ti==0 else(rng.randint(-(1<<58),1<<58),rng.randint(-(1<<58),1<<58),rng.randrange(1<<40),rng.randint(-100,100))
   rb,ib,eb,sb=(-(1<<58),-(1<<58),1<<40,0)if ti==0 else(rng.randint(-(1<<58),1<<58),rng.randint(-(1<<58),1<<58),rng.randrange(1<<40),rng.randint(-100,100))
   o,R=_emu(bbm,{"x0":ra,"x1":ia,"x2":ea,"x3":sa,"x4":abs(ra)+abs(ia),"x5":rb,"x6":ib,"x7":eb,"x8":sb,"x9":abs(rb)+abs(ib)},{})
   rc,ic,ec,sc,l1c=_s64(R[10]),_s64(R[11]),R[12],_s64(R[13]),R[14];assert o==34 and l1c==abs(rc)+abs(ic)
   for d1,d2 in((-1,-1),(1,1),(-1,1),(1,-1)):
    ar=(Decimal(ra)+d1*Decimal(ea))*p2(sa);ai=(Decimal(ia)+d2*Decimal(ea))*p2(sa)
    br=(Decimal(rb)-d1*Decimal(eb))*p2(sb);bi=(Decimal(ib)+d2*Decimal(eb))*p2(sb)
    assert abs(ar*br-ai*bi-Decimal(rc)*p2(sc))<=Decimal(ec)*p2(sc)and abs(ar*bi+ai*br-Decimal(ic)*p2(sc))<=Decimal(ec)*p2(sc)
 return dict(la_ls64_spmv_ok=True,row_red5_mid_ok=True,mont3_4_cios_ok=True,bmul_6_l1_ok=True)
