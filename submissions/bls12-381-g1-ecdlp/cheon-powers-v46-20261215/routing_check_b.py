D=dsp
M64=1<<64
class LQ:
 def __init__(s,name,tgen):
  s.name,s.tgen=name,tgen;s.cap=4;s.rng=[None]*4;s.hd=s.tl=0;s.sgen=f" handoff:{name}";D.wds[s.sgen]=0
 KINDS={"stall":1,"stop":2,"trm":3}
 def occ(s):return(s.tl-s.hd)%M64
 @property
 def items(s):return[s.rng[(s.hd+k)%s.cap]for k in range(s.occ())]
 def enq(s,entry):
  assert s.occ()<s.cap,"handoff cap_";kind,seq=entry;assert kind in s.KINDS;assert s.rng[s.tl%s.cap]is None;s.rng[s.tl%s.cap]=st.pack("<QQ",s.KINDS[kind],seq)
  s.tl=(s.tl+1)%M64;O["o15"]+=1;D.bump(s.tgen);return True
 def deq(s):
  assert s.occ()>0;b=s.rng[s.hd%s.cap];assert isinstance(b,bytes)and len(b)==16;s.rng[s.hd%s.cap]=None;s.hd=(s.hd+1)%M64;kind,seq=st.unpack("<QQ",b)
  O["o14"]+=1;D.bump(s.sgen);return({v:k for k,v in s.KINDS.items()}[kind],seq)
 def enqwait(s,thr,entry):
  if s.occ()>=s.cap:return wc(thr,s.sgen,lambda:s.occ()<s.cap,site="handoff")
  return s.enq(entry)
D.wds["hq-gen"]=0;hq=LQ("test","hq-gen")
for i in range(4):hq.enq(("stall",i))
assert hq.enqwait("ctrl",("stall",4))=="wtg";hq.deq();assert"ctrl"not in D.wait;assert hq.enqwait("ctrl",("stall",4))is True;hq2=LQ("zvbg","hq-gen");hq2.enq(("stall",1));hq2.enq(("stop",2));hq2.enq(("trm",3));assert[hq2.deq(),hq2.deq(),hq2.deq()]==[("stall",1),("stop",2),("trm",3)];S.append("hando")
hq3=LQ("wrap","hq-gen");hq3.hd=hq3.tl=(1<<64)-2;D.wds[hq3.sgen]=(1<<64)-1
for i in range(4):hq3.enq(("stall",i))
assert hq3.tl==2 and hq3.occ()==4;assert hq3.enqwait("ctrl3",("stop",9))=="wtg";assert hq3.deq()==("stall",0)and hq3.hd==(1<<64)-1 and D.wds[hq3.sgen]==0 and"ctrl3"not in D.wait
assert hq3.enqwait("ctrl3",("stop",9))is True and hq3.tl==3;assert[hq3.deq()for _ in range(4)]==[("stall",1),("stall",2),("stall",3),("stop",9)]and hq3.hd==3 and hq3.occ()==0;S.append("hando")
Rr,Ss=2,2;D.wds["rc"]=0;rc={"C":0,"active":None,"zvb":0,"cur":0,"stop":False,"trm":False,"zve":0}
class TC:
 def __init__(s):
  s.vlo=s.vhi=s.low=s.high=0;s.vreg=0;s.rets=0;s.mon=False;s.clrn=False;s.sret=0;s.rspins=0;s.clrex=0;s.rm=False;s.ev=False;s.residle=0;s.off=dict(ver=0,ctr=64,stop=128,trm=192,compl=256,event=320);assert len({v//64 for v in s.off.values()})==6
 def ver(s):return s.vlo|(s.vhi<<64)
 def val(s):return s.low|(s.high<<64)
 def _ver_add(s,n):
  v=(s.ver()+n)%(1<<128);s.vlo,s.vhi=v&((1<<64)-1),v>>64
  if s.rm:s.ev=True;s.rm=False
 def _stlxp_version(s):
  while True:
   loaded=s.ver();assert loaded==s.vreg;s.mon=True;O["o34"]+=1
   if s.clrn:
    s.clrn=False;s.mon=False;s.sret+=1;continue
   s.vreg=(s.vreg+1)%(1<<128);s._ver_add(1);s.mon=False;O["o36"]+=1;return loaded
 def write_begin(s):
  s._stlxp_version();O["o37"]+=1;O["dmb_ish"]+=1;assert s.ver()%2==1
 def write_low(s,_vab):s.low=_vab&((1<<64)-1)
 def write_high(s,_vab):s.high=_vab>>64
 def write_words(s,_vab):
  s.write_low(_vab);s.write_high(_vab)
 def write_commit(s):
  s._stlxp_version();O["o37"]+=1;assert s.ver()%2==0;O["o33"]+=1
 def increment(s):
  s.write_begin();s.write_words(s.val()+1);s.write_commit()
 def nb_store(s,name):assert s.off[name]//64!=0;return s.ev
 def iwfe(s):
  if s.ev:s.ev=False;s.residle+=1;return"residue"
  return"wtg"
 def read_ldaxp(s):s.rm=True;return(s.vhi,s.vlo)
 def read_clrex(s):s.clrex+=1;O["o32"]+=1;s.rm=False
 def read_begin(s):
  v=s.read_ldaxp();s.read_clrex();return v
 def read_words(s):return s.low|(s.high<<64)
 def read_end(s,ver):
  if ver[1]%2==1 or s.read_begin()!=ver:
   s.rets+=1;return None
  return s.read_words()
 def read_once(s):
  ver=s.read_begin()
  if ver[1]%2==1:s.rets+=1;return None
  val=s.read_words();O["zvaq"]+=1;return val if s.read_end(ver)is not None else None
 def read(s):
  for _ in range(4):
   val=s.read_once()
   if val is not None:return val
   s.rspins+=1
  O["o35"]+=1;return"wtg"
trigger=TC();probe=TC();probe.low=(1<<64)-1;probe.write_begin();ver=probe.read_begin();assert probe.read_end(ver)is None;probe.write_low(1<<64);assert probe.read_end(ver)is None
probe.write_high(1<<64);assert probe.read_end(ver)is None;probe.write_commit();assert probe.read()==1<<64 and probe.rets==3;_vg=TC();_vg._ver_add((1<<64)-2);_vg.vreg=_vg.ver()
assert _vg.read_begin()==(0,(1<<64)-2);_vg.increment();assert _vg.read_begin()==(1,0)and _vg.read()==1;ver=_vg.read_begin();_vg._ver_add(1<<64);_vg.vreg=_vg.ver();_vg.write_words(999)
assert _vg.read_begin()[1]==ver[1];assert _vg.read_end(ver)is None and _vg.rets==1;_ve=TC();_ve.clrn=True;_ve.increment();assert _ve.sret==1 and _ve.read()==1;_ve.write_begin();_ve.write_words(2)
assert _ve.nb_store("ctr") is False and _ve.nb_store("trm") is False;assert _ve.read()=="wtg" and _ve.rspins==4 and _ve.clrex==6 and not _ve.rm;_ve.write_commit();assert _ve.read()==2 and not _ve.rm and not _ve.ev;S.append("seqlo")
p4=TC();p4.read_ldaxp()
for nm in("ctr","stop","trm","compl","event"):assert p4.nb_store(nm) is False and p4.rm and not p4.ev
p4.read_clrex();assert not p4.rm and p4.iwfe()=="wtg" and p4.residle==0
p4.read_ldaxp();p4.write_begin();p4.read_clrex();assert p4.ev and p4.iwfe()=="residue" and p4.residle==1 and p4.iwfe()=="wtg"
c0=p4.clrex;assert p4.read_once() is None and p4.clrex==c0+1 and not p4.rm
p4.write_words(7);assert p4.read()=="wtg" and p4.rspins==4 and not p4.rm;p4.write_commit();v=p4.read_begin();p4.increment();assert p4.read_end(v)is None and not p4.rm and not p4.ev and p4.read()==8;S.append("seqlo");D.wds["wc"]=0
class RT:
 def __init__(s,G,thrsh,cap,ga,ctr,compl):
  s.G,s.thrsh,s.cap=G,thrsh,cap;s.ga=ga;s.ctr,s.compl=ctr,compl;s.cyc=0;s.dtag={};s.ep=1;s.dcnt=0;s.exh=set();s.ecnt=0;s.park=set();s.pcnt=0;s.curwave=0;s.we=0
 @property
 def dist(s):return{g for g,t in s.dtag.items()if t==s.ep}
 def gld(s):
  O["dmb_ish"]+=1;_vhf=s.ctr.low;O["o0"]+=1;pend=(_vhf-s.compl())%M64
  if 1<=pend<=s.cap:
   D.bump(s.ga);O["o40"]+=1;return True
  O["o41"]+=1;return False
 def fir(s,kind):
  s.cyc=0;s.ep+=1;s.dcnt=0
  if s.ep==1<<64:
   s.dtag={g:0 for g in s.dtag};s.ep=1;O["o13"]+=s.G
  s.ctr.increment();O["o43"]+=1;s.gld();return kind
 def rel(s):s.park=set();s.pcnt=0;s.curwave+=1;return"R"
 def count(s,_va):
  g=up(_va);assert g["type"]in(8,13)and g["src"]<s.G;src=g["src"]
  if g["type"]==13:
   assert g["pay"]==s.curwave and src not in s.exh
   if src in s.park:return"zvh"
   s.park.add(src);s.pcnt+=1
   if s.dtag.get(src)==s.ep:s.dcnt-=1
   s.dtag[src]=0;assert s.pcnt==len(s.park)and not(s.park&s.dist)
   if s.pcnt==s.G:s.we+=1;O["o42"]+=1;return"zvi"
   if s.dcnt and s.ecnt+s.pcnt+s.dcnt>=s.G:return s.fir("pt")
   return"t13"
  fin=bool(g["pay"]>>95);cnt=bool((g["pay"]>>94)&1);assert cnt or fin
  if fin:
   assert src not in s.exh,"de";assert src not in s.park;s.exh.add(src);s.ecnt+=1
   if s.dtag.get(src)==s.ep:s.dcnt-=1
   s.dtag[src]=0
   if cnt:s.cyc+=1
  else:
   s.cyc+=1
   if src not in s.exh and src not in s.park and s.dtag.get(src)!=s.ep:
    s.dtag[src]=s.ep;s.dcnt+=1
  assert s.ecnt==len(s.exh)and s.dcnt==len(s.dist)and s.pcnt==len(s.park)
  if s.cyc>=s.thrsh:return s.fir("tc")
  if s.dcnt and(s.ecnt or s.pcnt)and s.ecnt+s.pcnt+s.dcnt>=s.G:
   return s.fir("pt"if s.pcnt and not s.ecnt else"tt")
  return"en"if fin and not cnt else"counted"
_ec=TC();D.wds["epoch-gen"]=0;_vo=RT(2,100,4,"epoch-gen",_ec,lambda:0);assert _vo.ep==1 and _vo.dcnt==0 and _vo.dist==set()
assert _vo.count(pp((1<<63)-1,0,8,0,0,16|(1<<94)))=="counted"and _vo.dcnt==1;assert _vo.count(pp((1<<63)-1,1,8,0,0,16|(1<<95)))=="tt"and _vo.ep==2 and _vo.dcnt==0
_vo.ep=(1<<64)-1;_vo.dtag={0:(1<<64)-1};_vo.dcnt=1;assert _vo.count(pp((1<<63)-1,1,8,0,0,32|(1<<94)))=="tt";assert _vo.ep==1 and _vo.dcnt==0 and all(t==0 for t in _vo.dtag.values())
_vo.exh=set();_vo.ecnt=0;assert _vo.count(pp((1<<63)-1,0,8,0,0,48|(1<<94)))=="counted"and _vo.dcnt==1;assert _vo.count(pp((1<<63)-1,1,8,0,0,48|(1<<95)))=="tt";S.append("epoch")
_pc=TC();D.wds["wave-gen"]=0;_vae=RT(4,100,4,"wave-gen",_pc,lambda:0);_dm=lambda s,b:_vae.count(pp((1<<63)-1,s,8,0,0,b|(1<<94)));_vfl=lambda s,w=0:_vae.count(pp((1<<63)-1,s,13,0,0,w))
assert _vfl(0)=="t13"and _vfl(1)=="t13"and _dm(3,16)=="counted"and(_vae.pcnt,_vae.dcnt,_vae.cyc)==(2,1,1)
assert _vfl(2)=="pt"and(_vae.pcnt,_vae.dcnt,_vae.cyc)==(3,0,0)and _vfl(2)=="zvh"and _dm(0,32)=="counted"and _vae.dcnt==0
assert _dm(3,32)=="pt"and _vae.pcnt==3 and _vfl(3)=="zvi"and _vae.we==1 and _vae.rel()=="R"and(_vae.pcnt,_vae.curwave)==(0,1);S.append("parke")
def _vjn(G=8,W=128):
 P=set(range(G-1));s=[0,0,0,0,0,0]
 def join():
  if s[2]and len(P)==G:P.clear();s[2]=s[1]=0;s[0]+=1;s[3]+=1;return 1
  return 0
 def t13(g,w=0):
  if w!=s[0]:raise ValueError("stale")
  if g in P:return 2
  P.add(g);s[4]+=len(P)==G;return join()
 occ=62;o=[];assert not occ<62 and occ<63;o.append(11);occ+=1;pend=1;assert o==[11]and pend and occ==63;s[5]=1;s[1]=W;s[2]=1
 assert join()==0 and len(P)==G-1 and s[0]==s[3]==0 and t13(0)==2 and s[4]==0;occ-=2;assert occ==61<62;o.append(13);occ+=1;pend=0;assert o==[11,13]and not pend;assert t13(G-1)==1 and not P and s==[1,0,0,1,1,1]
 try:t13(G-1,0);x=0
 except ValueError:x=1
 assert x and not P and s[3]==1;P.update(range(G));s[4]+=1;assert join()==0 and len(P)==G and s[3]==1;s[1]=W;s[2]=1;assert join()==1 and not P and s==[2,0,0,2,2,1]
 return{"occ":62,"ord":o,"acl":W,"p_a":G-1,"rel":2,"wad":2}
ajr=_vjn();S.append("ack-b");rt=RT(3,3,3,"rc",trigger,lambda:D.wds["wc"]);_vhv=Rng("admit-rt_",8,"ra")
class DP:
 def __init__(s,name,src,rt_,rng):
  s.ds=DS(name,src=src);s.rt=rt_;s.rng=rng;s.igen=f" insert:{name}";D.wds[s.igen]=0;s.outbox=Obx(name,s.igen)
  s.chan=mkc(f" admit-prod:{name}","ra",rng,48,cap=_vl,imm=True);s.prod=OP(f" admit-prod:{name}",s.outbox,s.chan)
  s.grant_ring=Rng(f" grant:{name}",1,f" insert:{name}",ga=s.igen);s.reply_ring=Rng(f" reply:{name}",1,f" insert:{name}",ga=s.igen)
  s.bulk_ring=Rng(f" bulk:{name}",1,f" insert:{name}",ga=s.igen);s.grant_chan=mkc("l1gd",f" insert:{name}",s.grant_ring,48,cap=_vl,imm=True)
  s.reply_chan=mkc("l1rd",f" insert:{name}",s.reply_ring,48,cap=_vl,imm=True);s.bulk_chan=mkc("l1d",f" insert:{name}",s.bulk_ring,24);s.sord=[];s.res=[];s.ign=[]
 def scan(s):
  while s.grant_ring.hrd():
   _,recs,*_=cons(s.grant_ring);assert up(recs[0])["type"]==2;s.sord.append("grant")
  while s.reply_ring.hrd():
   _,recs,*_=cons(s.reply_ring);assert up(recs[0])["type"]==3;s.sord.append("reply")
  if s.ds.st=="pu":
   r=s.ds.itry(s.outbox);s.sord.append("dem-"+r)
  O["o18"]+=1
  if s.bulk_ring.hrd():
   _,recs,*_=cons(s.bulk_ring);s.sord.append("bulk")
 def dlvr(s):
  while s.rng.hrd():
   _,recs,*_=cons(s.rng)
   for r in recs:
    if up(r)["type"]in(8,13):s.res.append(s.rt.count(r))
    else:s.ign.append(up(r)["type"])
 def drv(s):
  for _ in range(64):
   s.scan()
   if s.outbox.items or s.chan.ret:s.prod.step()
   s.dlvr()
   if s.ds.st!="pu"and not s.outbox.items and not s.rng.hrd():return
  raise AssertionError("dpnd")
 def send(s,b,fin=False):
  n=len(s.res);assert s.ds.iset(b,fin=fin)=="pending";s.drv();assert len(s.res)==n+1;return s.res[-1]
_viy=TC();D.wds["tail-gen"]=0;_vhk=[0];_vba=RT(4,4,4,"tail-gen",_viy,lambda:_vhk[0])
_vhw=Rng("tail-rt_",8,"ra");tdp=[DP(f" tail{g}",g,_vba,_vhw)for g in range(4)];assert tdp[0].send(16)=="counted"and tdp[1].send(16)=="counted"
assert tdp[2].send(16)=="counted"and tdp[3].send(16)=="tc";assert _vba.dcnt==0 and _vba.ecnt==0;_vhk[0]=1;assert tdp[0].send(16,fin=True)=="en"
assert tdp[1].send(16,fin=True)=="en";assert tdp[2].send(32)=="counted";assert tdp[3].send(32)=="tt"
assert _viy.val()==2 and _vba.cyc==0 and _vba.dcnt==0 and _vba.ecnt==2;_vhk[0]=2;assert tdp[2].send(48)=="counted";assert tdp[3].send(48)=="tt";assert _viy.val()==3
_vjp=pp((1<<63)-1,0,8,0,0,16|(1<<95));tdp[0].chan.append(_vjp)
try:tdp[0].dlvr();raise SystemExit
except AssertionError as e:assert"de"in str(e)
_vik=TC();D.wds["loss-gen"]=0;_vcz=RT(2,10,4,"loss-gen",_vik,lambda:0);_vev=Rng("loss-rt_",8,"ra");ldp=[DP(f" loss{g}",g,_vcz,_vev)for g in range(2)]
assert ldp[1].send(16)=="counted";assert _vcz.dcnt==1 and _vcz.ecnt==0;assert ldp[0].ds.iset(16,fin=True)=="pending";ldp[0].scan();ldp[0].prod.step()
assert _vev.hrd()and _vcz.ecnt==0 and _vik.val()==0;ldp[0].dlvr();assert ldp[0].res[-1]=="tt"and _vik.val()==1;S.append("tail-");S.append("deman")
_vkl=TC();D.wds["dup-gen"]=0;_vbu=RT(3,100,4,"dup-gen",_vkl,lambda:0);_vhn=Rng("dup-rt_",8,"ra");_vdl=[DP(f" dup{g}",g,_vbu,_vhn)for g in range(3)]
assert _vdl[0].send(16)=="counted"and(_vbu.cyc,_vbu.dcnt)==(1,1);_vdl[0].chan.append(pp((1<<63)-1,0,8,0,0,16|(1<<94)));_vdl[0].dlvr();assert(_vbu.cyc,_vbu.dcnt)==(2,1)
assert _vdl[1].ds.iset(16)=="pending";_vdl[1].scan();_vdl[1].prod.step();assert _vhn.hrd()and(_vbu.cyc,_vbu.dcnt)==(2,1);_vdl[1].dlvr();assert(_vbu.cyc,_vbu.dcnt)==(3,2);S.append("dupli");_vib=TC();D.wds["adv-gen"]=0;_vjt=RT(4,4,4,"adv-gen",_vib,lambda:0)
_vic=Rng("adv-rt_",8,"ra");adp=[DP(f" adv{g}",g,_vjt,_vic)for g in range(4)]
for g,b in((0,16),(1,16),(0,32),(1,32)):result=adp[g].send(b)
assert result=="tc"and _vib.val()==1;assert adp[0].send(32,fin=True)=="en";assert adp[1].send(32,fin=True)=="en"
assert adp[2].send(16)=="counted";assert adp[3].send(16)=="tt";assert _vib.val()==2;_vip=TC();D.wds["sup-gen"]=0;_vhi=[0]
_vki=RT(1,1,2,"sup-gen",_vip,lambda:_vhi[0]);_viw=Rng("sup-rt_",8,"ra");sdp=DP("sup0",0,_vki,_viw)
def _vfa():
 D.wds["zvbd"]=_vhi[0];O["dmb_ish"]+=1;gen=D.wds["sup-gen"];O["zva"]+=1;_vv.add("root")
 if _vip.read()!=_vhi[0]:return"runnable"
 return D.reg("zvk","sup-gen",gen,"root")
assert _vfa()=="wtg";assert sdp.send(16)=="tc"and"zvk"not in D.wait;assert sdp.send(32)=="tc";assert sdp.send(48)=="tc"
assert _vip.val()==3 and D.wds["sup-gen"]==2;assert _vfa()=="runnable";S.append("gated")
_vde=TC();D.wds["fin-gen"]=0;_vcl=RT(4,100,4,"fin-gen",_vde,lambda:0);_vii=Rng("fin-rt_",8,"ra");fdp=[DP(f" fin{g}",g,_vcl,_vii)for g in range(4)];_vee=[]
def _vdq(dp):
 er=Rng(f" eof:{dp.ds.src}",1,"rootreq");ec=mkc(f" gen:{dp.ds.src}","rootreq",er,24)
 def eof():
  assert ec.pub(typ=2)=="P";_,_,typ,*_=cons(er);assert typ==2;_vee.append((dp.ds.src,len(dp.res),_vcl.ecnt))
 return eof
f0=fdp[0]
for i in range(5):assert f0.outbox.try_enq(pp(7,0,0,0,i,i),"admit")
assert f0.outbox.try_enq(pp((1<<63)-1,0,5,0,0,77),"stop");f0.grant_chan.append(pp(0,7,2,0,5,0));assert f0.ds.iset(30)=="pending";assert f0.ds.itry(f0.outbox)=="blk";_vet=[False]
def _vjq():
 f0.drv()
 if not _vet[0]:
  _vet[0]=True
  for i in range(5):assert f0.outbox.try_enq(pp(7,0,0,0,10+i,i),"admit")
  assert f0.outbox.try_enq(pp((1<<63)-1,0,5,0,0,78),"stop")
assert f0.ds.fdemand(f0.outbox,31,_vjq,_vdq(f0))=="eof";assert f0.sord[0]=="grant"and f0.sord.count("dem-blk")>=2;assert f0.res[-1]=="counted";assert _vcl.ecnt==1 and _vee[-1][0]==0
f1=fdp[1];assert f1.send(48)=="counted";assert f1.ds.fdemand(f1.outbox,48,f1.drv,_vdq(f1))=="eof";assert f1.res[-1]=="en"and _vcl.ecnt==2
f2=fdp[2];assert f2.ds.st=="none"and f2.ds.last==0;assert f2.ds.fdemand(f2.outbox,20,f2.drv,_vdq(f2))=="eof";assert f2.res[-1]=="counted"and _vcl.ecnt==3;f3=fdp[3];assert f3.ds.iset(16)=="pending"
assert f3.ds.wenq(f3.drv,_vah=f3.drv)=="E";assert("reg",D.wds[f3.ds.gen]-1,"imm")in f3.ds.ev;assert f3.res[-1]=="tt"and _vde.val()==1
S.append("final");_var=[];_veu=[];_vdm=[];_vbw=Rng("rt_-ack",Rr,"rc",ga="rc");grc=[];grr=[];sc=[];_vaz=[]
_vbq=[];_vac=[];rtc=[];rtr=[];rqh=[];rsh=[];_vap=[];_vdf=[]
for ri in range(Rr):
 D.wds[f" rootreq{ri}-gen "]=0;D.wds[f" rootresp{ri}-gen "]=0;D.wds[f" rootctrl{ri}-gen "]=0;rr=Rng(f" ctrl{ri}",1,f" rootctrl{ri}",ga=f" rootctrl{ri}-gen ")
 _veu.append(rr);_var.append(mkc("rc",f" rootctrl{ri}",rr,48,cap=_vl,imm=True))
 _vdm.append(mkc(f" rootresp{ri}","rc",_vbw,48,cap=_vl,imm=True));rr=Rng(f" genreq{ri}",1,f" rootreq{ri}",ga=f" rootreq{ri}-gen ")
 grr.append(rr);grc.append(mkc("gen",f" rootreq{ri}",rr,24));bkts=[];dty=Dirty(bkts);_vdf.append(dty);sc.append([]);_vaz.append([])
 for si in range(Ss):
  rr=Rng(f" shd{ri}-{si}",1,f" shd{ri}-{si}");_vaz[ri].append(rr);ch=mkc(f" rootreq{ri}",f" shd{ri}-{si}",rr,24,dty=dty);sc[ri].append(ch);bkts.append(ch)
 rr=Rng(f" resp{ri}",Ss,f" rootresp{ri}",ga=f" rootresp{ri}-gen ");_vac.append(rr);_vbq.append([])
 for si in range(Ss):
  _vbq[ri].append(mkc(f" shd{ri}-{si}",f" rootresp{ri}",rr,24))
 rr=Rng(f" return{ri}",1,"genresp");rtr.append(rr);rtc.append(mkc(f" rootresp{ri}","genresp",rr,24));rqh.append(LQ(f" req{ri}",f" rootreq{ri}-gen "));rsh.append(LQ(f" resp{ri}",f" rootresp{ri}-gen "));_vap.append(None)
rev=[]
def _vkg():
 D.wds["wc"]=rc["C"]%M64;O["o44"]+=1;O["dmb_ish"]+=1;gen=D.wds["rc"];O["zva"]+=1;_vv.add("root")
 if rc["stop"]or rc["trm"]or _vbw.hrd()or trigger.read()!=rc["C"]:
  return"runnable"
 r=D.reg("rc","rc",gen,"root")
 if r=="wtg":D.wsites.add("root")
 return r
def rcs():
 if rc["stop"]or rc["trm"]:return None
 if rc["active"]is not None or trigger.read()==rc["C"]:
  return None
 rc["active"]=rc["C"]+1;rc["zvb"]=0;rc["cur"]=0;return rc["active"]
def rcb():
 while rc["cur"]<Rr:
  ri=rc["cur"];ch=_var[ri]
  if ch.ret:result=ch.resm()[0]
  else:result=ch.append(pp(ri,(1<<63)-1,9,0,0,rc["active"]))
  if result=="wtg":return"wtg"
  rc["cur"]+=1
 return"bd"
def _vgc():
 while _vbw.hrd():
  _,recs,*_=cons(_vbw);seq=up(recs[0])["pay"]
  if seq==rc["active"]:
   rc["zvb"]+=1
   if rc["zvb"]==Rr:
    rc["C"]=rc["active"];rc["active"]=None;D.wds["wc"]=rc["C"]%M64;return"wv"
  else:
   rc["zve"]+=1
 return"wa"
def _vhb(ri):
 def _vdn(chan,recs,typ,flags,w1,w2,pay):
  g=up(recs[0]);assert g["type"]==9 and g["src"]==(1<<63)-1;rsh[ri].enq(("stall",g["pay"]));rqh[ri].enq(("stall",g["pay"]))
 cons(_veu[ri],_vx=_vdn)
def _vdt(ri):
 kind,seq=rsh[ri].deq();assert kind=="stall";_vap[ri]={"seq":seq,"count":0,"target":Ss,"stale":0}
def _vcd(ri,si):
 while _vaz[ri][si].hrd():
  _,recs,typ,flags,w1,_=cons(_vaz[ri][si])
  if typ==0:
   for r in recs:
    result=_vbq[ri][si].append(rec(tags([r])[0]+500))
    if result=="wtg":
     _vbl(ri);assert _vbq[ri][si].resm()[0]in("A","P")
  elif typ==3 and flags&1:
   _vbq[ri][si].flush();result=_vbq[ri][si].pub(typ=3,flags=2,_vn=w1)
   if result=="wtg":
    _vbl(ri);assert _vbq[ri][si].resm()[0]=="P"
  else:
   raise AssertionError((typ,flags))
def _vbl(ri):
 while _vac[ri].hrd():
  _,recs,typ,flags,w1,_=cons(_vac[ri])
  if typ==0:
   rev.append((ri,"data",tags(recs)))
   for r in recs:
    result=rtc[ri].append(r)
    if result=="wtg":
     _vfv(ri);assert rtc[ri].resm()[0]in("A","P")
  elif typ==3 and flags&2:
   st=_vap[ri]
   if st is not None and w1==st["seq"]:
    st["count"]+=1;rev.append((ri,"ack",w1,st["count"]))
    if st["count"]==st["target"]:
     if rtc[ri].cur:O["sexam"]+=1;O["scost"]+=6
     rtc[ri].flush();assert _vdm[ri].append(pp((1<<63)-1,ri,10,0,0,st["seq"]))=="P";_vap[ri]=None;rev.append((ri,"rt_-ack",w1))
   else:
    rev.append((ri,"stale-ack",w1))
  else:
   raise AssertionError((typ,flags))
def _vfv(ri):
 got=[]
 while rtr[ri].hrd():
  _,recs,*_=cons(rtr[ri]);got+=tags(recs)
 return got
def _veh(ri):
 kind,seq=rqh[ri].deq();assert kind=="stall";snap=grr[ri].tl;O["o38"]+=1
 while grr[ri].hd<snap:
  _,recs,*_=cons(grr[ri])
  for r in recs:
   si=tags([r])[0]%Ss;result=sc[ri][si].append(r)
   if result=="wtg":
    _vcd(ri,si);assert sc[ri][si].resm()[0]in("A","P")
 for ch in list(_vdf[ri].bkts):
  if ch.dl:
   O["sexam"]+=1;O["scost"]+=6;ch.flush()
 for si in range(Ss):
  result=sc[ri][si].pub(typ=3,flags=1,_vn=seq)
  if result=="wtg":
   _vcd(ri,si);assert sc[ri][si].resm()[0]=="P"
 return seq
for i in range(16):
 sc[0][0].append(rec(11000+i))
assert sc[0][0].outst()==2;assert sc[0][0].append(rec(11100),rp=11100)=="wtg";assert sc[0][0].ret;grc[0].append(rec(11200));grc[0].append(rec(11201))
grc[0].flush();sc[0][1].append(rec(11301));_vbq[0][1].append(rec(11401));grc[1].append(rec(12000));grc[1].append(rec(12001));grc[1].flush();_vbq[1][1].append(rec(12101));_veq=[DP(f" main{g}",g,rt,_vhv)for g in range(3)]
for g in range(3):_veq[g].send(16)
assert trigger.read()==1 and rt.cyc==0;assert rcs()==1;assert rcb()=="bd";assert[c.snext for c in _var]==[1,1]
for g in range(6):_veq[g%3].send(32+16*(g//3))
assert trigger.read()==3 and rc["active"]==1;assert rcs()is None;assert[c.snext for c in _var]==[1,1]
for ri in range(Rr):
 _vhb(ri);_vdt(ri)
assert len(rqh[0].items)==1;assert sc[0][0].ret;_vcd(0,0);_vbl(0);assert"rootreq0"not in D.wait;assert sc[0][0].resm()==("A",11100);sc[0][0].append(rec(11101));assert _veh(0)==1
for si in range(Ss):_vcd(0,si)
_vbl(0);assert _vap[0]is None;assert _vgc()=="wa";assert rc["active"]==1 and rc["zvb"]==1;assert[c.snext for c in _var]==[1,1];assert _veh(1)==1
for si in range(Ss):_vcd(1,si)
_vbl(1);assert _vgc()=="wv";assert rc["C"]==1 and rc["active"]is None;_vex=_vfv(0);_vhu=_vfv(1)
assert 11600 in _vex and 11401 in _vex;assert 12101 in _vhu;_vlh=O["cp"];assert rcs()==2;assert rcb()=="bd"
for ri in range(Rr):
 _vhb(ri);_vdt(ri);assert _veh(ri)==2
 for si in range(Ss):_vcd(ri,si)
 _vbl(ri)
assert _vgc()=="wv";assert rc["C"]==2;assert O["cp"]-_vlh==12;assert rcs()==3;assert rcb()=="bd"
for ri in range(Rr):
 _vhb(ri);_vdt(ri);assert _veh(ri)==3
 for si in range(Ss):_vcd(ri,si)
 _vbl(ri)
assert _vgc()=="wv";assert rc["C"]==3 and trigger.read()==3;_vbq[0][0].pub(typ=3,flags=2,_vn=1);_vbl(0);assert(0,"stale-ack",1)in rev;_vdm[0].append(pp((1<<63)-1,0,10,0,0,1))
assert _vgc()=="wa";assert rc["zve"]==1 and rc["active"]is None;assert _vkg()=="wtg"and"rc"in D.wait
for g in range(3):_veq[g].send(64)
assert trigger.read()==4 and"rc"not in D.wait;assert _vkg()=="runnable";rc["C"]=4;D.wds["wc"]=4;S.append("root1")
S.append("stall");S.append("stal1");_vby=[Rng(f" bc{ri}",1,f" bc-cons{ri}")for ri in range(2)]
_vfr=[mkc("rc",f" bc-cons{ri}",_vby[ri],48,cap=_vl,imm=True)for ri in range(2)]
for tag in(900,901):
 _vfr[1].append(pp(1,(1<<63)-1,9,0,0,tag))
cur={"rt_":0};_vka=[0]
def _vhq(seq):
 while cur["rt_"]<2:
  ri=cur["rt_"];ch=_vfr[ri]
  if ch.ret:result=ch.resm()[0]
  else:result=ch.append(pp(ri,(1<<63)-1,9,0,0,seq))
  if result=="wtg":return"wtg"
  cur["rt_"]+=1
 return"done"
assert _vhq(7)=="wtg";assert cur["rt_"]==1;_vka[0]+=1;_,recs,*_=cons(_vby[1]);assert up(recs[0])["pay"]==900;assert _vhq(7)=="done";_vkh=[]
while _vby[1].hrd():
 _,recs,*_=cons(_vby[1]);_vkh.append(up(recs[0])["pay"])
assert _vkh==[901,7]and _vka[0]==1;S.append("rt_-")
for flag,typ in(("stop",6),("trm",7)):
 rings=[Rng(f" ab-{flag}{i}",1,f" ab-cons{i}")for i in range(3)];_vji=[mkc("rc",f" ab-cons{i}",rings[i],48,cap=_vl,imm=True)for i in range(3)];bst={"cur":0,"active":9,"pending":2,flag:False}
 def _vjh():
  while bst["cur"]<3:
   if bst[flag]:
    bst["active"]=None;bst["pending"]=0
    for ch in _vji:
     ch.append(pp(0,(1<<63)-1,typ,0,0,4242))
    return"abandoned"
   ri=bst["cur"];_vji[ri].append(pp(ri,(1<<63)-1,9,0,0,9));bst["cur"]+=1
   if ri==0:return"zvm"
  return"done"
 assert _vjh()=="zvm";bst[flag]=True;D.bump("rc");assert _vjh()=="abandoned";assert bst["active"]is None and bst["pending"]==0;got=[]
 for rng in rings:
  types=[]
  while rng.hrd():
   _,recs,*_=cons(rng);types.append(up(recs[0])["type"])
  got.append(types)
 assert got==[[9,typ],[typ],[typ]],(flag,got)
_vfo=[Rng(f" ab-shd{i}",1,f" ab-shd{i}")for i in range(2)];_vfn=[mkc("rootreq-ab",f" ab-shd{i}",_vfo[i],24)for i in range(2)];_vfn[0].pub(typ=3,flags=1,_vn=9)
for ch in _vfn:ch.pub(typ=3,flags=4,_vn=0)
shf=[]
for rng in _vfo:
 flags=[]
 while rng.hrd():
  _,_,typ,fl,*_=cons(rng);flags.append(fl)
 shf.append(flags)
assert shf==[[1,4],[4]],shf;S.append("stop-")
class Agg:
 def __init__(s,exp_):s.exp_,s.total,s.sent=exp_,0,False
 def add(s,r):
  g=up(r);assert g["type"]==4;s.total+=g["pay"];assert s.total<=s.exp_
  if s.total==s.exp_ and not s.sent:
   s.sent=True;return pp((1<<63)-1,0,4,0,0,s.total)
  return None
l1a,l1b,_vge=Agg(2),Agg(3),Agg(5);assert l1a.add(pp((1<<63)-1,1,4,0,0,1))is None;_vjg=l1a.add(pp((1<<63)-1,2,4,0,0,1));_vfd=None
for lf in range(3):
 _vfd=l1b.add(pp((1<<63)-1,lf,4,0,0,1))or _vfd
assert up(_vjg)["pay"]==2;assert up(_vfd)["pay"]==3;assert _vge.add(_vjg)is None;assert up(_vge.add(_vfd))["pay"]==5
class _vjf:
 def __init__(s):s.seen=False
 def offer(s,r):
  assert up(r)["type"]==5
  if s.seen:return None
  s.seen=True;return r
_vfq,_vey=_vjf(),_vjf();_vek=pp((1<<63)-1,10,5,0,0,4242);_vku=pp((1<<63)-1,11,5,0,0,4343);assert _vfq.offer(_vek)==_vek and _vfq.offer(_vku)is None
assert _vey.offer(_vek)==_vek and _vey.offer(_vek)is None;D.wds["rc"]=0;_vcv={"set":False};assert wc("rc","rc",lambda:_vcv["set"],site="root")=="wtg";_vcv["set"]=True;D.bump("rc")
assert"rc"not in D.wait and _vcv["set"];cs=Rng("zvap",1,"shd");_vax=mkc("zvau","shd",cs,24);_vax.append(rec(12000));_vax.flush();_vax.pub(typ=3,flags=4);_vei=False
while cs.hrd():
 _,_,typ,flags,*_=cons(cs)
 if typ==3 and flags==4:_vei=True
assert _vei;_vax.pub(typ=3,flags=8);_,_,typ,flags,*_=cons(cs);assert(typ,flags)==(3,8);S.append("done-")
_vbx,_vcm=Rng("aggin",2,"agg"),Rng("homein",1,"hm");src1=mkc("src1","agg",_vbx,24);src2=mkc("src2","agg",_vbx,24);_vem=mkc("agg","hm",_vcm,24)
for src,tag in((src1,10000),(src2,10001)):
 src.append(rec(tag));src.flush();src.pub(typ=2)
_vjz=0
while _vbx.hrd():
 _,recs,typ,*_=cons(_vbx)
 if typ==2:_vjz+=1
 else:
  for r in recs:_vem.append(r)
assert _vjz==2;_vem.flush();_vem.pub(typ=2);got,_vfw=[],0
while _vcm.hrd():
 _,recs,typ,*_=cons(_vcm);got+=tags(recs);_vfw+=1 if typ==2 else 0
assert got==[10000,10001]and _vfw==1;regen.append(rec(13100));_,recs,*_=cons(_vca);assert tags(recs)==[13100];_vez,processed={"v":0},[]
for ct in range(4):
 O["zvat"]+=1
 if _vez["v"]:break
 processed.append(ct)
 if ct==1:_vez["v"]=1
assert processed==[0,1];S.append("cap-d");D.wds["win"]=0;slot={"arr":0,"target":3};dem={"block":-1,"count":0}
def _vcx(block):
 if dem["block"]==block:return"deduped"
 dem["block"]=block;dem["count"]+=1;return"demanded"
assert _vcx(16)=="demanded"and _vcx(16)=="deduped";_vlm=D.wds["win"];O["zva"]+=1;_vv.add("window");_vhz=Rng("wf-gen",2,"rootreq");_vfm=[];_vgk=Dirty(_vfm)
for _i in range(2):
 _ch=mkc("gen-wf",f" rootreq-wf{_i}",_vhz,24,dty=_vgk);_vfm.append(_ch);_ch.append(rec(15000+_i))
_vgw=O["wexam"]
for ch in list(_vgk.bkts):
 if ch.dl:O["wexam"]+=1;O["o45"]+=6;ch.flush()
assert O["wexam"]-_vgw==2 and O["o45"]==6*O["wexam"]
assert D.reg("issue","win",_vlm,"window")=="wtg";assert wc("asm","arr:slot",lambda:slot["arr"]>=slot["target"],site="asm")=="wtg"
for _ in range(3):
 slot["arr"]+=1;O["o3"]+=1
D.bump("arr:slot");assert"asm"not in D.wait;assert slot["arr"]==slot["target"];slot["arr"]=0;D.bump("win");assert"issue"not in D.wait and slot["arr"]==0
assert _vcx(17)=="demanded"and dem["count"]==2;S.append("windo");_vau=Rng("rand",3,"rc");_vct=[mkc(f" rp{k}","rc",_vau,24)for k in range(3)]
exp_={k:[]for k in range(3)};_vfg={k:[]for k in range(3)};pend=[(k,20000+k*1000+i)for k in range(3)for i in range(40)];rnd.shuffle(pend)
for k,tag in pend:exp_[k].append(tag)
def _vbz(_vlg=1.0):
 while _vau.hrd()and rnd.random()<_vlg:
  got,recs,*_=cons(_vau);_vfg[_vct.index(got)]+=tags(recs)
for k,tag in pend:
 ch=_vct[k]
 if ch.append(rec(tag),rp=tag)=="wtg":
  _vbz(0);got,recs,*_=cons(_vau);_vfg[_vct.index(got)]+=tags(recs);assert ch.resm()[0]in("A","P")
 _vbz(0.5)
for ch in _vct:
 while ch.cur:
  if ch.flush()=="wtg":
   got,recs,*_=cons(_vau);_vfg[_vct.index(got)]+=tags(recs);assert ch.resm()[0]in("A","P")
_vbz(1.0);assert _vfg==exp_;S.append("seede")
def _vce():
 assert st.pack("<H",1024)!=st.pack("<H",1023);_vs=[None]*2;adh=_vb=0;_vr=[None]*2;_vf=_vy=0;ev=[];_vj=[bytearray(192)for _ in range(2)]
 for _i,_s in enumerate(_vj):st.pack_into("<H",_s,60,_i+1)
 _vm=0;afr=2;_vz=[None]*2;_vp=_vq=0;gl=7;_vch=[];adc={"ring":None,"chan":None,"par":0,"cur":0,"count":0,"seq":0}
 for w in("adm-space","adm-nonempty","sn","ma"):D.wds[w]=0
 def _vh(h,t):return(t-h)%M64
 def abort(m):raise RuntimeError("fail-stop abort: "+m)
 def _vft(fn,snap):
  before=snap()
  try:fn()
  except RuntimeError as e:assert"fail-stop abort"in str(e)
  else:raise AssertionError("efsa")
  assert snap()==before
 def _vt():
  nonlocal _vb
  if"ac"in D.wait:return"wtg"
  while True:
   if adc["ring"]is None:
    ready=[r for r in _vch if r.hrd()]
    if not ready:return"idle"
    ring=ready[0];cid,seq,_vbb=ring.pek();chan=_vgy[(id(ring),cid)];assert seq==chan.eseq;par,rem=divmod(_vbb-chan.bbase,64+chan.cap*48);assert rem==0 and par in(0,1);hw=_vcf.unpack_from(chan.bufs[par],0);cnt=(hw[0]>>32)&0x7FF
    assert hw[0]&0xFFFFFFFF==seq and 1<=cnt<=chan.cap;adc.update(ring=ring,chan=chan,par=par,cur=0,count=cnt,seq=seq)
   chan=adc["chan"];ring=adc["ring"]
   while adc["cur"]<adc["count"]:
    if _vh(adh,_vb)>=2:
     mb0=chan.mb_val();_vla=adc["cur"];r=wc("ac","adm-space",lambda:_vh(adh,_vb)<2,site="adm-space");assert chan.mb_val()==mb0 and adc["cur"]==_vla
     if r=="wtg":return"wtg"
     continue
    off=64+adc["cur"]*48;rec=bytes(chan.bufs[adc["par"]][off:off+48]);assert _vs[_vb%2]is None;_vs[_vb%2]=rec;_vb=(_vb+1)%M64;adc["cur"]+=1;D.bump("adm-nonempty");O["o1"]+=1
   seq=adc["seq"];pg(chan.key,seq,"R","reg_waiter",39)
   for _vi,amt in(("slot_load_compare",3),("entry_loads",2),("descriptor_seq_compare",4),("header_extract",3),("cred_ret",4),("disp_prod",68),("seq_advance",2),("slot_reset_head",3),("loop_slack",3)):
    pg(chan.key,seq,"R",_vi,amt)
   pg(chan.key,seq,"O","polling",4);pg(chan.key,seq,"O","ord_rechk",6);chan.eseq+=1;chan._mb_store(chan.mb_val()+1);O["cred_ret"]+=1;O["cc"]+=1
   O["o28"]+=adc["count"];D.dsp(chan.mb);ring.rhead();chan._rdesc_store();adc.update(ring=None,chan=None,cur=0,count=0)
 def drain():
  nonlocal _vm,afr,_vp
  while _vp!=_vq:
   i,gen=_vz[_vp%2];slot=_vj[i];assert i<2 and slot[13]==2 and st.unpack_from("<H",slot,14)[0]==gen,"bad return entry"
   slot[12]=0;slot[13]=0;st.pack_into("<H",slot,60,_vm);_vm=i;afr+=1;_vz[_vp%2]=None;_vp=(_vp+1)%M64;O["afr"]+=1;ev.append("asm-f")
 def _vkr():
  nonlocal adh,_vm,afr
  drain()
  if not(_vh(adh,_vb)>0 and afr>0):
   return wc("adm-thr","adm-nonempty",lambda:_vh(adh,_vb)>0 and afr>0,site="adm-nonempty")
  g=up(_vs[adh%2]);assert g["type"]==0 and g["dest"]==gl;i=_vm;slot=_vj[i];assert i<2 and slot[13]==0;_vm=st.unpack_from("<H",slot,60)[0];afr-=1;assert(afr==0)==(_vm==2)
  gen=(st.unpack_from("<H",slot,14)[0]+1)%(1<<16);st.pack_into("<QI",slot,0,g["src"],g["tag"]);slot[12]=0;slot[13]=1;st.pack_into("<H",slot,14,gen)
  slot[16:31]=g["pay"].to_bytes(15,"little");slot[31]=0;slot[32:64]=bytes(32);slot[64:]=bytes(128);_vs[adh%2]=None;adh=(adh+1)%M64;D.bump("adm-space");O["o5"]+=1;ev.append("grant")
  return pp(g["src"],gl,2,0,g["tag"],i|(gen<<10))
 def apart(r):
  nonlocal _vy;g=up(r);i=(g["pay"]>>108)&1023;gen=(g["pay"]>>118)&0xFFFF
  if g["type"]!=1 or g["dest"]!=gl or g["part"]>1 or g["pay"]>>(193+g["part"])or i>=2:
   O["o7"]+=1;abort("invalid part")
  slot=_vj[i]
  if slot[13]!=1 or st.unpack_from("<H",slot,14)[0]!=gen or st.unpack_from("<Q",slot,0)[0]!=g["src"]or st.unpack_from("<I",slot,8)[0]!=g["tag"]or(slot[12]>>g["part"])&1:
   O["o7"]+=1;abort("stale/duplicate part")
  slot[64+g["part"]*48:112+g["part"]*48]=r;slot[32+g["part"]*14:46+g["part"]*14]=(g["pay"]&((1<<108)-1)).to_bytes(14,"little");slot[12]|=1<<g["part"];O["o4"]+=1
  if slot[12]==3:
   assert _vh(_vf,_vy)<2 and _vr[_vy%2]is None;slot[13]=2;cp=bytearray(slot);st.pack_into("<H",cp,60,i);_vr[_vy%2]=bytes(cp);_vy=(_vy+1)%M64;D.bump("sn")
  return"accepted"
 mbx={"slots":[bytearray(128)for _ in range(3)],"arr":0,"ew":0}
 def _val():return mbx["arr"]&0xFF
 def _vda():return(mbx["arr"]>>8)&7
 def _vgn():return([bytes(x)for x in mbx["slots"]],mbx["arr"],mbx["ew"])
 def _vcp(gen,side,off):
  assert gen<(1<<20)and side<2 and off<(1<<20);mbx["ew"]=gen|(side<<20)|(off<<21)|(1<<41);ev.append("expec")
 def _vay(resp):
  assert len(resp)==104;tag=st.unpack_from("<Q",resp,96)[0];ew=mbx["ew"];got=(tag&0xFFFFF,(tag>>20)&31,(tag>>25)&3,(tag>>27)&1,(tag>>28)&0xFFFFF,(tag>>48)&1);exp=(ew&0xFFFFF,(ew>>20)&1,(ew>>21)&0xFFFFF)
  if not(ew>>41)&1 or ew>>42 or got!=(exp[0],16,got[2],exp[1],exp[2],1)or got[2]>2 or tag>>49 or(_vda()>>got[2])&1:
   O["o19"]+=1;abort("idmr")
  d=got[2];mbx["slots"][d][:104]=resp;mbx["slots"][d][104:]=bytes(24);mbx["arr"]=(_val()+1)|((_vda()|(1<<d))<<8);assert D.wds["ma"]!=mbx["arr"]
  D.wds["ma"]=mbx["arr"];D.dsp("ma");return"stored"
 _vfb=[0];_vdd=[None]
 def rgp(lid):return(lid*0x9E3779B97F4A7C15+12345)&((1<<216)-1)
 def rgu(lid):return((lid*0xC2B2AE3D27D4EB4F+6789)>>17)&((1<<165)-1)
 rqb=[(r,mkc("svc",f"shd{d}",r,24,cap=_vl,imm=True))for d,r in enumerate(Rng(f"regen-req{d}",1,f"shd{d}")for d in range(3))]
 rsb=[(r,mkc(f"shd{d}","zvq",r,104,cap=_vl,imm=True))for d,r in enumerate(Rng(f"regen-resp{d}",1,"zvq")for d in range(3))]
 def assemble(prefix,upper,side,offset,label):
  assert mbx["arr"]==0 and mbx["ew"]==0 and D.wds["ma"]==0;assert all(r.tl-r.hd==0 for r,_ in rqb+rsb)
  _vcp(gl,side,offset);assert mbx["ew"]==gl|(side<<20)|(offset<<21)|(1<<41);ev.append(label+"-expect")
  for d in range(3):
   digit=(prefix>>(72*d))&((1<<85)-1);table=d+(3 if side else 0);assert table<6;w1=(digit>>64)|(table<<21)|(gl<<24)|(16<<44)|(d<<49)|(side<<51)|(1<<52)
   assert rqb[d][1].append(st.pack("<QQQ",digit&((1<<64)-1),w1,offset))=="P"
  ev.append(label+"-issue-all");assert all(r.tl-r.hd==1 for r,_ in rqb)and mbx["arr"]==0;assert wc("svc","ma",lambda:_val()>=3,site="regen")=="wtg"
  assert D.wtrs["ma"]=="svc" and D.w7["svc"]&63==9;ev.append(label+"-wtg")
  def shd(c,recs,t,f,h1,h2,p):
   w0,w1,w2=st.unpack("<QQQ",recs[0]);d=(w1>>49)&3;assert(w1>>52)&1 and(w1>>44)&31==16 and(w1>>21)&7==d+(3 if side else 0)and d<3;assert((w1>>51)&1)==side and(w2&0xFFFFF)==offset and w2>>20==0
   dig=w0|((w1&0x1FFFFF)<<64);assert dig==(prefix>>(72*d))&((1<<85)-1);tag=((w1>>24)&0xFFFFF)|(((w1>>44)&31)<<20)|(d<<25)|(((w1>>51)&1)<<27)|((w2&0xFFFFF)<<28)|(1<<48);_vel=(upper>>(55*d))&((1<<55)-1)
   assert rsb[d][1].append(dig.to_bytes(48,"little")+(dig^_vel^0xA5A5).to_bytes(48,"little")+st.pack("<Q",tag))=="P"
  for _r,_ in rqb:cons(_r,_vx=shd)
  order=[(2,0,1),(1,2,0),(0,2,1),(2,1,0)][_vfb[0]%4];_vfb[0]+=1;assert list(order)!=sorted(order)
  for k,d in enumerate(order):
   cons(rsb[d][0],_vx=lambda c,recs,t,f,h1,h2,p:_vay(recs[0]));_vih=sum(1<<x for x in order[:k+1]);assert mbx["arr"]==(k+1)|(_vih<<8)==D.wds["ma"],(order,k,mbx["arr"])
   assert"svc"not in D.wait
   if k<2:assert wc("svc","ma",lambda:_val()>=3,site="regen")=="wtg"
  assert _val()==3 and _vda()==7 and mbx["arr"]==1795;assembled=0;_vcw=0
  for d in range(3):
   dig=int.from_bytes(mbx["slots"][d][:48],"little");_vel=int.from_bytes(mbx["slots"][d][48:96],"little")^dig^0xA5A5;assert _vel<1<<55;assembled|=dig<<(72*d);_vcw|=_vel<<(55*d)
  assert assembled==prefix and _vcw==upper;O["o20"]+=3;ev.append(label+"-assembled");return assembled,_vcw
 def _vbc(reply_chan):
  nonlocal _vf,_vq
  if _vh(_vf,_vy)==0:return wc("svc","sn",lambda:_vh(_vf,_vy)>0,site="regen")
  start=len(ev);cp=bytearray(_vr[_vf%2]);i=st.unpack_from("<H",cp,60)[0];gen=st.unpack_from("<H",cp,14)[0];assert _vj[i][13]==2 and st.unpack_from("<H",_vj[i],14)[0]==gen
  cp[13]=3;_vr[_vf%2]=bytes(cp);lid=int.from_bytes(cp[16:31],"little");side=lid&1;offset=(lid>>99)&0xFFFFF;assert cp[45]<16 and cp[59]<16 and cp[62:64]==bytes(2)and cp[12]==3 and cp[160:]==bytes(32)
  cand=int.from_bytes(cp[32:46],"little")|(int.from_bytes(cp[46:60],"little")<<108);assembled,_viv=assemble(rgp(lid),rgu(lid),side,offset,"stored")
  cp[160:192]=_viv.to_bytes(32,"little");_vr[_vf%2]=bytes(cp);ev.append("scra1");assert int.from_bytes(_vr[_vf%2][160:192],"little")==_viv;_vcr=assembled==cand
  if not _vcr:match=0
  else:
   p0=up(bytes(cp[64:112]))["pay"];p1=up(bytes(cp[112:160]))["pay"];assert p0>>193==0 and p1>>194==0;_veo=((p0>>134)&((1<<59)-1))|(((p1>>134)&((1<<60)-1))<<59);O["o2"]+=1
   _vjj=_veo&1;_vgm=(_veo>>99)&0xFFFFF;_vdd[0]=(_vjj,_vgm);assert _val()==3 and _vda()==7 and(mbx["ew"]>>41)&1;mbx["arr"]=0;D.wds["ma"]=0;ev.append("cand-")
   assert mbx["arr"]==0 and(mbx["ew"]>>41)&1,"reset order";mbx["ew"]=0;ev.append("cand1");assert mbx["ew"]==0
   scratch=bytes(_vr[_vf%2][160:192]);assert scratch==_viv.to_bytes(32,"little");_vgh,_vha=assemble(cand,rgu(_veo),_vjj,_vgm,"cand");assert _vgh==cand
   assert bytes(_vr[_vf%2][160:192])==scratch;ev.append("scrat");match=int(_vha==int.from_bytes(scratch,"little"))
  reply=pp(st.unpack_from("<Q",cp,0)[0],gl,3,0,st.unpack_from("<I",cp,8)[0],match);assert reply_chan.append(reply)=="P";ev.append("reply");assert _val()==3 and(mbx["ew"]>>41)&1
  mbx["arr"]=0;D.wds["ma"]=0;ev.append("mailb");assert mbx["arr"]==0 and(mbx["ew"]>>41)&1;mbx["ew"]=0;ev.append("expe1");assert mbx["ew"]==0
  _vr[_vf%2]=None;_vf=(_vf+1)%M64;ev.append("svc-d");assert _vh(_vp,_vq)<2 and _vz[_vq%2]is None;_vz[_vq%2]=(i,gen);_vq=(_vq+1)%M64;ev.append("retur")
  D.bump("adm-nonempty");O["o6"]+=1;seq=ev[start:];_vdv=["stored-expect","stored-issue-all","stored-wtg","stored-assembled","scra1"]
  if _vcr:_vdv+=["cand-","cand1","cand-expect","cand-issue-all","cand-wtg","cand-assembled","scrat"]
  _vdv+=["reply","mailb","expe1","svc-d","retur"];assert[seq.index(x)for x in _vdv]==sorted(seq.index(x)for x in _vdv),(_vdv,seq);return reply,i,gen,match
 def _vhs(addr):
  D.wds[f" hm{addr}-gen"]=0;h={"addr":addr,"pend":[bytearray(64)for _ in range(2)],"bump":0,"head":2,"seq":0,"results":[],"admit_out":Obx(f"adm{addr}",f" hm{addr}-gen"),"part_out":Obx(f"part{addr}",f" hm{addr}-gen")}
  for kind,prod,cons in(("admit",f"adm-prod{addr}","ac"),("part",f"part-prod{addr}","part-cons")):
   r=Rng(f"{kind}{addr}",1,cons);h[kind+"_chan"]=mkc(prod,cons,r,48,cap=_vl,imm=True);h[kind+"_ring"]=r;h[kind+"_op"]=OP(prod,h[kind+"_out"],h[kind+"_chan"])
  _vch.append(h["admit_ring"])
  for kind,prod in(("grant","adm-thr"),("reply","svc")):
   r=Rng(f"{kind}{addr}",1,f"hm{addr}");h[kind+"_chan"]=mkc(prod,f"hm{addr}",r,48,cap=_vl,imm=True);h[kind+"_ring"]=r
  return h
 ha,_vbs=_vhs(1001),_vhs(2002)
 def _vw(h,prefix,lid,side,res,cand=None):
  if h["head"]!=2:idx=h["head"];h["head"]=st.unpack_from("<H",h["pend"][idx],62)[0]
  elif h["bump"]<2:idx=h["bump"];h["bump"]+=1
  else:return None
  tag=idx|(h["seq"]<<10);h["seq"]+=1;h.setdefault("stored",{})[idx]=lid;h["pend"][idx][:]=pk(tag,1,3,side,res,prefix,lid if cand is None else cand,flags=1);assert h["pend"][idx][58:62]==bytes(4);return idx,tag
 def _vag(h,idx):
  g=uk(bytes(h["pend"][idx]));assert h["pend"][idx][4]==1;assert h["admit_out"].try_enq(pp(gl,h["addr"],0,0,g["tag"],h["stored"][idx]),"admit");assert h["admit_op"].step()=="P";_vt()
 def gth(h):
  rec=_vkr()
  if rec=="wtg":return rec
  assert h["grant_chan"].append(rec)=="P"
  def _vil(c,recs,t,f,h1,h2,p):
   g=up(recs[0]);assert g["type"]==2 and g["dest"]==h["addr"]and g["pay"]>>26==0;idx=g["tag"]&1023;slot=h["pend"][idx];pend=uk(bytes(slot));assert pend["tag"]==g["tag"]and slot[4]==1
   ai,ag=g["pay"]&1023,(g["pay"]>>10)&0xFFFF;assert ai<2;st.pack_into("<HH",slot,58,ai,ag);slot[4]=3;slot[7]|=0b1100;ev.append("pendi")
   for part in(1,0):
    plx=(pend["prefix"]>>(108*part))&((1<<108)-1);cid=pend["lid"];_vkp=(cid&((1<<59)-1))if part==0 else((cid>>59)&((1<<60)-1))
    assert h["part_out"].try_enq(pp(gl,h["addr"],1,part,g["tag"],plx|(ai<<108)|(ag<<118)|(_vkp<<134)),"part")
  cons(h["grant_ring"],_vx=_vil)
  for _ in range(2):
   assert h["part_op"].step()=="P";cons(h["part_ring"],_vx=lambda c,recs,t,f,h1,h2,p:apart(recs[0]))
  return rec
 def rth(h):
  def _vim(c,recs,t,f,h1,h2,p):
   g=up(recs[0]);assert g["type"]==3 and g["dest"]==h["addr"]and g["pay"]in(0,1);idx=g["tag"]&1023;slot=h["pend"][idx];assert uk(bytes(slot))["tag"]==g["tag"]and slot[4]==3
   slot[4]=4;slot[7]|=0b10000;h["results"].append((g["tag"],g["pay"]));st.pack_into("<H",slot,62,h["head"]);slot[4]=0;h["head"]=idx
  cons(h["reply_ring"],_vx=_vim);return h["results"][-1]
 _vdo=(1<<99)|(5<<1);_vkb=(2<<99)|1;_vkc=3<<99;a1=_vw(ha,rgp(_vdo),_vdo,0,111);b1=_vw(_vbs,rgp(_vkb)^1,_vkb,1,222);assert a1[0]==b1[0]==0 and ha["bump"]==1 and ha["head"]==2
 _vag(ha,a1[0]);_vag(_vbs,b1[0]);assert _vh(adh,_vb)==2;a2=_vw(ha,rgp(_vkc),_vkc,0,333);assert a2[0]==1 and ha["bump"]==2;assert _vw(ha,0,1,0,0)is None
 _vag(ha,a2[0]);assert"ac"in D.wait and _vh(adh,_vb)==2 and adc["cur"]==0;assert adc["chan"]is ha["admit_chan"]and ha["admit_chan"].mb_val()==1
 assert _vt()=="wtg"and _vh(adh,_vb)==2;gth(ha);assert ha["pend"][0][58:62]==st.pack("<HH",0,1)and afr==1;assert"ac"not in D.wait;_vt()
 assert _vh(adh,_vb)==2 and ha["admit_chan"].mb_val()==2;gth(_vbs);assert _vbs["pend"][0][58:62]==st.pack("<HH",1,1)and afr==0 and _vm==2
 assert gth(ha)=="wtg"and"adm-thr"in D.wait and _vh(adh,_vb)==1;_vkn=lambda:[bytes(s)for s in _vj]
 for bad in(pp(gl,9999,1,0,a1[1],1),pp(gl,ha["addr"],1,0,a1[1],9<<118),pp(gl,ha["addr"],1,0,a1[1],1<<118),pp(gl,ha["addr"],1,2,a1[1],1)):
  _vft(lambda bad=bad:apart(bad),_vkn)
 _vcp(gl,0,1)
 def _ver(tag,fill=0x5A):return bytes([fill])*96+st.pack("<Q",tag)
 assert _vay(_ver(gl|(16<<20)|(2<<25)|(1<<28)|(1<<48)))=="stored";assert mbx["arr"]==1025==D.wds["ma"]
 for tag in(gl|(16<<20)|(2<<25)|(1<<28)|(1<<48),gl|(16<<20)|(0<<25)|(2<<28)|(1<<48),gl|(16<<20)|(1<<25)|(1<<27)|(1<<28)|(1<<48),(gl+1)|(16<<20)|(1<<28)|(1<<48),gl|(15<<20)|(1<<28)|(1<<48),gl|(16<<20)|(3<<25)|(1<<28)|(1<<48),gl|(16<<20)|(1<<28),gl|(16<<20)|(1<<28)|(1<<48)|(1<<49)):
  _vft(lambda tag=tag:_vay(_ver(tag,0xA5)),_vgn)
 _vcp(gl,1,9);_vft(lambda:_vay(_ver(gl|(16<<20)|(0<<25)|(1<<28)|(1<<48))),_vgn);mbx["arr"]=0;D.wds["ma"]=0;mbx["ew"]=0
 for _s in mbx["slots"]:_s[:]=bytes(128)
 reply,_vef,_vfu,match=_vbc(ha["reply_chan"]);assert match==1 and _vef==0 and afr==0 and _vh(_vp,_vq)==1 and _vj[0][13]==2 and mbx["arr"]==0 and mbx["ew"]==0
 assert ev.index("expec")<ev.index("stored-issue-all")<ev.index("reply");assert ev.index("reply")<ev.index("mailb")<ev.index("expe1")<ev.index("svc-d")<ev.index("retur")
 assert rth(ha)==(a1[1],1)and ha["head"]==0 and st.unpack_from("<H",ha["pend"][0],62)[0]==2;gth(ha);assert ha["pend"][1][58:62]==st.pack("<HH",0,2);assert ev.index("retur")<ev.index("asm-f")
 reply,_vef,_vfu,match=_vbc(_vbs["reply_chan"]);assert match==0 and _vef==1;assert rth(_vbs)==(b1[1],0);_vbc(ha["reply_chan"]);assert rth(ha)==(a2[1],1);assert afr==0 and _vm==2 and _vh(_vp,_vq)==2
 _vfx=(7<<99)|1;assert rgu(_vdo)!=rgu(_vfx);al=_vw(ha,rgp(_vdo),_vdo,0,555,cand=_vfx);_vag(ha,al[0]);gth(ha)
 reply,_vef,_vfu,match=_vbc(ha["reply_chan"]);assert match==0;assert _vdd[0]==(1,7);assert rth(ha)==(al[1],0)and O["o2"]==3 and afr==1 and _vh(_vp,_vq)==1
 a3=_vw(ha,rgp(_vdo),_vdo,0,444);assert a3[0]==1 and ha["bump"]==2 and ha["head"]==0;drain();assert afr==2 and _vm==0;st.pack_into("<H",_vj[0],14,0xFFFF);adh=_vb=(1<<64)-1;_vf=_vy=(1<<64)-1;_vp=_vq=(1<<64)-1
 _vag(ha,a3[0]);assert _vb==0 and _vh(adh,_vb)==1;gth(ha);assert adh==0 and ha["pend"][1][58:62]==st.pack("<HH",0,0)
 _vbc(ha["reply_chan"]);assert rth(ha)==(a3[1],1)and _vf==0 and _vq==0 and _vh(_vp,_vq)==1;drain();assert afr==2 and _vp==0;assert wc("svc","sn",lambda:_vh(_vf,_vy)>0,site="regen")=="wtg";D.bump("sn");assert"svc"not in D.wait
 S.extend(["asm-e2e","zvaj","zvag","zvae","zvai","zvz","asm-gen"])
 assert _vh(adh,_vb)==0 and adc["ring"]is None;_vhp=Rng("adm-bound",1,"ac");_vk=mkc("adm-bound-pr","ac",_vhp,48,cap=_vl,imm=True)
 _vch.append(_vhp);_vci=[pp(gl,4242,0,0,700+i,i)for i in range(5)]
 for r in _vci[:2]:assert _vk.append(r)=="P";_vt()
 assert _vh(adh,_vb)==2 and _vk.mb_val()==2;assert _vk.append(_vci[2])=="P";assert _vt()=="wtg";assert adc["cur"]==0 and _vk.mb_val()==2 and"ac"in D.wait;off=64+adc["cur"]*48
 assert bytes(_vk.bufs[adc["par"]][off:off+48])==_vci[2];assert _vk.append(_vci[3])=="P"and _vk.outst()==2,"second slot"
 assert _vk.append(_vci[4])=="wtg"and _vk.ret and"adm-bound-pr"in D.wait;assert _vk.mb_val()==2 and _vt()=="wtg";_vak=[]
 for _vcj in(3,4,5):
  _vak.append(up(_vs[adh%2])["tag"]);_vs[adh%2]=None;adh=(adh+1)%M64;D.bump("adm-space");_vt();assert _vk.mb_val()==_vcj,(_vcj,_vk.mb_val())
  if _vcj==3:
   assert"adm-bound-pr"not in D.wait;assert _vk.resm()[0]=="P"
 while _vh(adh,_vb):
  _vak.append(up(_vs[adh%2])["tag"]);_vs[adh%2]=None;adh=(adh+1)%M64
 assert _vak==[700,701,702,703,704]and _vk.outst()==0 and adc["ring"]is None;S.append("adm-r");_vc=Obx("wrap64","i2g");_vc.hd=_vc.tl=(1<<64)-2
 for i in range(3):assert _vc.try_enq(pp(1,2,0,0,50+i,i),"admit")
 assert _vc.tl==1 and _vc.occ()==3 and[up(r)["tag"]for _,r in _vc.items]==[50,51,52];assert up(_vc.deq()[1])["tag"]==50 and _vc.hd==(1<<64)-1
 assert up(_vc.deq()[1])["tag"]==51 and _vc.hd==0 and _vc.occ()==1;S.append("outbo")
 def down(name,p,c):
  r=Rng(name,1,c);return mkc(p,c,r,48),r
 _vky,_vli=down("b-h0","rt_","l2h0");_vkz,_vlj=down("b-h1","rt_","l2h1");_vbp,_vlk=down("b-s0","l2h0","l1s0");_vko,_vks=down("b-oth","l2h0","l1oth");_vas=[];_vbj=[]
 for gi in range(3):
  ch,rr=down(f" b-g{gi}","l1s0",f" ins-g{gi}");_vas.append(ch);_vbj.append(rr)
 _vgz,_vkf=down("b-ng","l1s0","ins-ng");stream=bytes(range(256))*5;_vcq=CAP*48;chunks=[stream[i:i+_vcq]for i in range(0,len(stream),_vcq)];_vej=[False]*3
 for gi in range(3):
  D.wds[f" start:gen{gi}"]=0;assert wc(f" gen{gi}",f" start:gen{gi}",lambda gi=gi:_vej[gi],site="start")=="wtg"
 def _vjs(ch,rng):
  got=b""
  def dr1():
   nonlocal got;_,_,typ,flags,w1,pay=cons(rng);assert typ==1 and w1==len(got);got+=pay[:min(_vcq,len(stream)-len(got))]
  for i,chunk in enumerate(chunks):
   while ch.outst()>=2:dr1()
   ch.pub(typ=1,_vn=i*_vcq,_vbo=len(chunk)if i==len(chunks)-1 else 0,pay=chunk)
  while rng.hrd():dr1()
  return got
 assert _vjs(_vky,_vli)==stream and not _vlj.hrd()and _vkz.snext==0 and not _vks.hrd()and _vko.snext==0;_vck=[];waits=0;received=[b""for _ in range(3)];_vam=[0];_vao=[None]
 def _vdh():
  while _vam[0]<len(chunks):
   ci=_vam[0]
   if _vbp.ret:
    if _vbp.outst()>=2:return"wtg"
    assert _vbp.resm(source=chunks[ci])[0]=="P";_vao[0]=None;_vam[0]+=1;continue
   r=_vbp.pub(typ=1,_vn=ci*_vcq,_vbo=len(chunks[ci])if ci==len(chunks)-1 else 0,pay=chunks[ci],rp=ci)
   if r=="wtg":_vao[0]=ci;return"wtg"
   _vam[0]+=1
  return"done"
 def _vjy(gi):
  while _vbj[gi].hrd():
   _,_,typ,flags,w1,pay=cons(_vbj[gi]);assert typ==1 and w1==len(received[gi]);received[gi]+=pay[:min(_vcq,len(stream)-len(received[gi]))]
   if len(received[gi])==len(stream):_vej[gi]=True;D.bump(f" start:gen{gi}")
 assert _vdh()=="wtg"and _vam[0]==2 and _vao[0]==2 and _vbp.outst()==2
 for ci in range(len(chunks)):
  def fanout(chan,recs,typ,flags,w1,w2,pay,ci=ci):
   nonlocal waits;assert typ==1 and w1==ci*_vcq;source=pay[:len(chunks[ci])];assert source==chunks[ci]
   _vco=_vbp.mb_val();assert _vco==ci
   for gi in range(3):
    ch=_vas[gi]
    while True:
     if ch.ret:
      assert len(ch.pend)==32 and chunks[ci]not in ch.pend;result=ch.resm(source=source)[0]
     else:result=ch.pub(typ=1,_vn=ci*_vcq,_vbo=len(chunks[ci])if ci==len(chunks)-1 else 0,pay=source,rp=ci|(gi<<11))
     if result=="wtg":
      waits+=1;assert _vbp.mb_val()==_vco;assert _vbp.outst()==2 and(_vao[0]==ci+2 or _vam[0]==len(chunks));_vjy(gi);continue
     assert result=="P";_vck.append((ci,gi));break
   assert _vbp.mb_val()==_vco
  cons(_vlk,_vx=fanout);assert _vbp.mb_val()==ci+1;_vdh()
 assert _vck==[(ci,gi)for ci in range(len(chunks))for gi in range(3)]and waits>=1
 for gi in range(3):
  _vjy(gi);assert received[gi]==stream and f" gen{gi}"not in D.wait
 assert not _vkf.hrd()and _vgz.snext==0;data=pp(5,6,0,0,1,2);_vas[0].append(data);_vas[0].flush();cons(_vbj[0]);assert _vas[0].eseq==len(chunks)+1;_vgz.append(data);_vgz.flush();cons(_vkf);assert _vgz.eseq==1
 S.extend(["bcast-cur","bcast-hdr","bcast-second"])
_vce()
def _vjm():
 o=[];DB,PC="doorbell","prod-credit"
 q=Dsp(cap=1024);N=600
 for i in range(N):q.hm[i]=7;assert q.reg(i,i+10000,0,PC,cur=i)=="wtg"
 assert{_vbd(q.cw[i+10000])[0]for i in range(N)}=={_vd.index(PC)}
 assert[q.cl_(i+10000)for i in range(N)]==list(range(N));r=q._rg(7);assert(r[0]-r[1])%(1<<64)==N<=q.cap and 9 not in q.ring
 assert q.drain(7)==list(range(N))and all(q.res[i]==1 and q.re[i]==7 and q.dec[i]==PC and q.cur[i]==i for i in range(N));o.append("casca")
 for i in range(N):assert q.reg(i,i+10000,0,PC)=="wtg"
 assert[q.cl_(i+10000)for i in range(N)]==list(range(N))and len(q.drain(7))==N;o.append("casc1")
 p=Dsp()
 for i in range(32):p.hm[i]=3;assert p.reg(i,5000+i,0,DB)=="wtg";assert p.cl_(5000+i)==i
 assert p._rg(3)[0]-p._rg(3)[1]==32<=64 and p.drain(3)==list(range(32));o.append("prod-")
 f=Dsp()
 for t in("wait1","queue1","run1","wait2"):f.hm[t]=2
 assert f.reg("wait1","tw1",0,PC)=="wtg"and f.reg("queue1","tq1",0,DB)=="wtg"
 assert f.cl_("tq1")=="queue1"and f.reg("wait2","tw2",0,"wave")=="wtg"
 cw=f.cw["tw1"];assert f.term_sweep(2,["wait1","queue1","run1","wait2"])==["wait1","wait2"]
 assert f.cw["tw1"]==0 and f.cl_("tw1")is None;assert f.drain(2)==["queue1","wait1","wait2"]
 assert f.tr==["queue1","wait1","wait2"]and all(f.w7[t]>>6==3 for t in f.tr)
 assert f.reg("run1","tr1",0,DB)=="trm"and f.w7["run1"]>>6==3;o.append("trm-")
 for i,site in enumerate(_vd):
  d=Dsp();d.hm["s"]=i;assert not d.reg_term("s",site);g=d.reg_snapshot("s","a");d.wds["a"]=g+1;assert d.reg_cond(site,lambda:True)
  d=Dsp();d.hm["s"]=i;assert not d.reg_term("s",site);g=d.reg_snapshot("s","a");assert not d.reg_cond(site,lambda:False);d.wds["a"]=g+1;assert d.cl_("a")is None;d.reg_publish("s","a",g,site,cur=i);assert d.reg_recheck("s","a",g)=="imm"and d.dec["s"]==site and d.cur["s"]==i
  d=Dsp();d.hm["s"]=i;assert d.reg("s","a",0,site,cur=i)=="wtg";_vv.add(site);D.wsites.add(site);assert d.w7["s"]==i|(1<<6);assert d.bump("a")=="s"and d.dec["s"]==site and d.cur["s"]==i and d.re["s"]==i
 o.append("per-s")
 d=Dsp();d.hm["r"]=5;assert not d.reg_term("r",PC);g=d.reg_snapshot("r","a");assert not d.reg_cond(PC,lambda:False)
 assert d.term_sweep(5,["r"])==[];d.reg_publish("r","a",g,PC);assert d.reg_recheck("r","a",g)=="trm"and d.w7["r"]>>6==3 and"r"not in d.wait and d.cl_("a")is None
 d=Dsp();d.hm["r"]=5;assert d.reg("r","a",0,PC)=="wtg";assert d.term_sweep(5,["r"])==["r"];assert d.drain(5)==["r"]and d.w7["r"]>>6==3
 o.append("term1")
 d=Dsp();r=d._rg(3);r[0]=r[1]=r[2]=r[3]=(1<<64)-2
 for i in range(4):
  d.hm["w%d"%i]=3;assert d.reg("w%d"%i,"a%d"%i,0,DB)=="wtg";assert d.cl_("a%d"%i)=="w%d"%i
 assert r[0]==2 and r[1]==(1<<64)-2 and(r[0]-r[1])%(1<<64)==4
 assert d.drain(3)==["w0","w1","w2","w3"]and r[1]==2 and r[0]==r[1];o.append("ring-")
 d=Dsp();d.hm["y1"]=d.hm["y2"]=4;assert d.reg("y1","a1",0,PC)=="wtg";assert d.bump("a1")=="y1"and d.dec["y1"]==PC
 assert d.reg("y2","a2",0,DB)=="wtg";assert d.cl_("a2")=="y2"
 d.ret["y1"]=0;c0=d.cost;assert d.yield_requeue("y1",128)=="queued"and d.cost-c0==17 and d.w7["y1"]==(4|(2<<6))and d.cur["y1"]==128 and d.ret["y1"]==0
 assert d.drain(4)==["y2","y1"]and d.dec["y1"]==PC and d.cur["y1"]==128 and d.ret["y1"]==0
 d.ret["y1"]=1
 try:d.yield_requeue("y1",128);assert False
 except AssertionError:pass
 d.ret["y1"]=0;assert d.yield_requeue("y1",256)=="queued";d.set_term(4);assert d.drain(4)==["y1"]and d.w7["y1"]>>6==3
 gr=lambda x:x//64;assert len({gr(x)for x in(0,64,160,4096,4160)})==5
 mon=[None];ev=[False]
 def store(off):
  if mon[0]is not None and gr(off)==mon[0]:ev[0]=True
 def wfe():
  r=ev[0];ev[0]=False;return r
 mon[0]=gr(64);store(0);store(160);assert not wfe()
 store(64);assert wfe()
 mon[0]=gr(4096);store(4160);assert not wfe()
 store(4104);assert wfe()
 mon[0]=None;store(4096);assert not wfe()
 o+=["granule-tail","zvak"]
 o+=["zvan","zvao"]
 src=b"S"*20;ds=[];rs=[]
 for i in range(3):
  r=Rng(f"bc{i}",1,f"bcons{i}");rs.append(r);ds.append(mkc("f",f"bcons{i}",r,48,cap=_vl,imm=True))
 for w in(900,901):assert ds[1].pub(typ=1,_vn=w,pay=b"a"*4)=="P"
 pend=[ds[0]._ppend((1,0,7,0,src),0)]
 stt=lambda ch:((_vdj.unpack_from(ch.desc,0)[1]>>44)&1,pend[0][0])
 d=Dsp();d.hm["f"]=8;d.w7["f"]=0;sent=[];cur=0
 while cur<3:
  ch=ds[cur];assert stt(ch)==(0,2)
  if cur==1:
   d.ret["f"]=0;assert d.yield_requeue("f",cur)=="queued"and d.drain(8)==["f"]and stt(ch)==(0,2)
  r=ch.pub(typ=1,_vn=7,pay=src,rp=cur)
  if r=="wtg":
   pend[0]=ch.pend;assert stt(ch)==(1,2);d.ret["f"]=1
   try:d.yield_requeue("f",cur);assert False
   except AssertionError:pass
   _,_,ty,fl,w1,py=cons(rs[1]);assert(ty,w1)==(1,900)and ch.outst()<2
   r,rp=ch.resm(source=src);assert rp==cur
  assert r=="P";sent.append(cur);cur+=1
  pend[0]=ds[0]._ppend((1,0,7,0,src),cur)if cur<3 else bytes(32)
 assert sent==[0,1,2]and pend[0][0]==0
 for i in(0,2):
  _,_,ty,fl,w1,py=cons(rs[i]);assert(ty,w1)==(1,7)and py[:20]==src
 _,_,ty,fl,w1,py=cons(rs[1]);assert w1==901
 _,_,ty,fl,w1,py=cons(rs[1]);assert(ty,w1)==(1,7)and py[:20]==src
 er=Rng("beof",1,"econs");ec=mkc("f","econs",er,48,cap=_vl,imm=True)
 for w in(910,911):assert ec.pub(typ=1,_vn=w,pay=b"a"*4)=="P"
 pend[0]=ec._ppend((2,0,0,0,b""),0);assert stt(ec)==(0,1);d.ret["f"]=0
 assert d.yield_requeue("f",0)=="queued"and d.drain(8)==["f"]and stt(ec)==(0,1)
 assert ec.pub(typ=2)=="wtg";pend[0]=ec.pend;assert stt(ec)==(1,1)
 _,_,ty,fl,w1,py=cons(er);assert w1==910
 assert ec.resm()[0]=="P";pend[0]=bytes(32);assert stt(ec)==(0,0)
 _,_,ty,fl,w1,py=cons(er);assert w1==911
 _,_,ty,fl,w1,py=cons(er);assert ty==2
 o+=["zvah","zvas"]
 return o
_ved.extend(_vjm())
