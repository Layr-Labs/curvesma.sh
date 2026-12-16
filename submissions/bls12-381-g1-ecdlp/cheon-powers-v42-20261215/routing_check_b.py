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
assert hq.enqwait("ctrl",("stall",4))=="wtg";hq.deq();assert"ctrl"not in D.wait;assert hq.enqwait("ctrl",("stall",4))is True;hq2=LQ("trm-test","hq-gen");hq2.enq(("stall",1));hq2.enq(("stop",2));hq2.enq(("trm",3));assert[hq2.deq(),hq2.deq(),hq2.deq()]==[("stall",1),("stop",2),("trm",3)];S.append("hando")
hq3=LQ("wrap","hq-gen");hq3.hd=hq3.tl=(1<<64)-2;D.wds[hq3.sgen]=(1<<64)-1
for i in range(4):hq3.enq(("stall",i))
assert hq3.tl==2 and hq3.occ()==4;assert hq3.enqwait("ctrl3",("stop",9))=="wtg";assert hq3.deq()==("stall",0)and hq3.hd==(1<<64)-1 and D.wds[hq3.sgen]==0 and"ctrl3"not in D.wait
assert hq3.enqwait("ctrl3",("stop",9))is True and hq3.tl==3;assert[hq3.deq()for _ in range(4)]==[("stall",1),("stall",2),("stall",3),("stop",9)]and hq3.hd==3 and hq3.occ()==0;S.append("hando")
Rr,Ss=2,2;D.wds["rc"]=0;rc={"C":0,"active":None,"ack_count":0,"cur":0,"stop":False,"trm":False,"stale_acks":0}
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
 def write_low(s,new_value):s.low=new_value&((1<<64)-1)
 def write_high(s,new_value):s.high=new_value>>64
 def write_words(s,new_value):
  s.write_low(new_value);s.write_high(new_value)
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
  val=s.read_words();O["dmb_ishld"]+=1;return val if s.read_end(ver)is not None else None
 def read(s):
  for _ in range(4):
   val=s.read_once()
   if val is not None:return val
   s.rspins+=1
  O["o35"]+=1;return"wtg"
trigger=TC();probe=TC();probe.low=(1<<64)-1;probe.write_begin();ver=probe.read_begin();assert probe.read_end(ver)is None;probe.write_low(1<<64);assert probe.read_end(ver)is None
probe.write_high(1<<64);assert probe.read_end(ver)is None;probe.write_commit();assert probe.read()==1<<64 and probe.rets==3;probe2=TC();probe2._ver_add((1<<64)-2);probe2.vreg=probe2.ver()
assert probe2.read_begin()==(0,(1<<64)-2);probe2.increment();assert probe2.read_begin()==(1,0)and probe2.read()==1;ver=probe2.read_begin();probe2._ver_add(1<<64);probe2.vreg=probe2.ver();probe2.write_words(999)
assert probe2.read_begin()[1]==ver[1];assert probe2.read_end(ver)is None and probe2.rets==1;probe3=TC();probe3.clrn=True;probe3.increment();assert probe3.sret==1 and probe3.read()==1;probe3.write_begin();probe3.write_words(2)
assert probe3.nb_store("ctr") is False and probe3.nb_store("trm") is False;assert probe3.read()=="wtg" and probe3.rspins==4 and probe3.clrex==6 and not probe3.rm;probe3.write_commit();assert probe3.read()==2 and not probe3.rm and not probe3.ev;S.append("seqlo")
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
  O["dmb_ish"]+=1;issued_low=s.ctr.low;O["o0"]+=1;pend=(issued_low-s.compl())%M64
  if 1<=pend<=s.cap:
   D.bump(s.ga);O["o40"]+=1;return True
  O["o41"]+=1;return False
 def fir(s,kind):
  s.cyc=0;s.ep+=1;s.dcnt=0
  if s.ep==1<<64:
   s.dtag={g:0 for g in s.dtag};s.ep=1;O["o13"]+=s.G
  s.ctr.increment();O["o43"]+=1;s.gld();return kind
 def rel(s):s.park=set();s.pcnt=0;s.curwave+=1;return"R"
 def count(s,rec_):
  g=up(rec_);assert g["type"]in(8,13)and g["src"]<s.G;src=g["src"]
  if g["type"]==13:
   assert g["pay"]==s.curwave and src not in s.exh
   if src in s.park:return"type13-dupli"
   s.park.add(src);s.pcnt+=1
   if s.dtag.get(src)==s.ep:s.dcnt-=1
   s.dtag[src]=0;assert s.pcnt==len(s.park)and not(s.park&s.dist)
   if s.pcnt==s.G:s.we+=1;O["o42"]+=1;return"wave-end-tri"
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
_ec=TC();D.wds["epoch-gen"]=0;_ert=RT(2,100,4,"epoch-gen",_ec,lambda:0);assert _ert.ep==1 and _ert.dcnt==0 and _ert.dist==set()
assert _ert.count(pp((1<<63)-1,0,8,0,0,16|(1<<94)))=="counted"and _ert.dcnt==1;assert _ert.count(pp((1<<63)-1,1,8,0,0,16|(1<<95)))=="tt"and _ert.ep==2 and _ert.dcnt==0
_ert.ep=(1<<64)-1;_ert.dtag={0:(1<<64)-1};_ert.dcnt=1;assert _ert.count(pp((1<<63)-1,1,8,0,0,32|(1<<94)))=="tt";assert _ert.ep==1 and _ert.dcnt==0 and all(t==0 for t in _ert.dtag.values())
_ert.exh=set();_ert.ecnt=0;assert _ert.count(pp((1<<63)-1,0,8,0,0,48|(1<<94)))=="counted"and _ert.dcnt==1;assert _ert.count(pp((1<<63)-1,1,8,0,0,48|(1<<95)))=="tt";S.append("epoch")
_pc=TC();D.wds["wave-gen"]=0;_prt=RT(4,100,4,"wave-gen",_pc,lambda:0);_dm=lambda s,b:_prt.count(pp((1<<63)-1,s,8,0,0,b|(1<<94)));_t13=lambda s,w=0:_prt.count(pp((1<<63)-1,s,13,0,0,w))
assert _t13(0)=="t13"and _t13(1)=="t13"and _dm(3,16)=="counted"and(_prt.pcnt,_prt.dcnt,_prt.cyc)==(2,1,1)
assert _t13(2)=="pt"and(_prt.pcnt,_prt.dcnt,_prt.cyc)==(3,0,0)and _t13(2)=="type13-dupli"and _dm(0,32)=="counted"and _prt.dcnt==0
assert _dm(3,32)=="pt"and _prt.pcnt==3 and _t13(3)=="wave-end-tri"and _prt.we==1 and _prt.rel()=="R"and(_prt.pcnt,_prt.curwave)==(0,1);S.append("parke")
def ackjoin(G=8,W=128):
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
ajr=ackjoin();S.append("ack-b");rt=RT(3,3,3,"rc",trigger,lambda:D.wds["wc"]);root_ring=Rng("admit-rt_",8,"ra")
class DP:
 def __init__(s,name,src,rt_,rng):
  s.ds=DS(name,src=src);s.rt=rt_;s.rng=rng;s.igen=f" insert:{name}";D.wds[s.igen]=0;s.outbox=Obx(name,s.igen)
  s.chan=mkc(f" admit-prod:{name}","ra",rng,48,cap=PCAP,imm=True);s.prod=OP(f" admit-prod:{name}",s.outbox,s.chan)
  s.grant_ring=Rng(f" grant:{name}",1,f" insert:{name}",ga=s.igen);s.reply_ring=Rng(f" reply:{name}",1,f" insert:{name}",ga=s.igen)
  s.bulk_ring=Rng(f" bulk:{name}",1,f" insert:{name}",ga=s.igen);s.grant_chan=mkc("l1gd",f" insert:{name}",s.grant_ring,48,cap=PCAP,imm=True)
  s.reply_chan=mkc("l1rd",f" insert:{name}",s.reply_ring,48,cap=PCAP,imm=True);s.bulk_chan=mkc("l1d",f" insert:{name}",s.bulk_ring,24);s.sord=[];s.res=[];s.ign=[]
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
tcnt=TC();D.wds["tail-gen"]=0;tcomp=[0];tail_rt=RT(4,4,4,"tail-gen",tcnt,lambda:tcomp[0])
tail_ring=Rng("tail-rt_",8,"ra");tdp=[DP(f" tail{g}",g,tail_rt,tail_ring)for g in range(4)];assert tdp[0].send(16)=="counted"and tdp[1].send(16)=="counted"
assert tdp[2].send(16)=="counted"and tdp[3].send(16)=="tc";assert tail_rt.dcnt==0 and tail_rt.ecnt==0;tcomp[0]=1;assert tdp[0].send(16,fin=True)=="en"
assert tdp[1].send(16,fin=True)=="en";assert tdp[2].send(32)=="counted";assert tdp[3].send(32)=="tt"
assert tcnt.val()==2 and tail_rt.cyc==0 and tail_rt.dcnt==0 and tail_rt.ecnt==2;tcomp[0]=2;assert tdp[2].send(48)=="counted";assert tdp[3].send(48)=="tt";assert tcnt.val()==3
dup_rec=pp((1<<63)-1,0,8,0,0,16|(1<<95));tdp[0].chan.append(dup_rec)
try:tdp[0].dlvr();raise SystemExit
except AssertionError as e:assert"de"in str(e)
lcnt=TC();D.wds["loss-gen"]=0;loss_rt=RT(2,10,4,"loss-gen",lcnt,lambda:0);loss_ring=Rng("loss-rt_",8,"ra");ldp=[DP(f" loss{g}",g,loss_rt,loss_ring)for g in range(2)]
assert ldp[1].send(16)=="counted";assert loss_rt.dcnt==1 and loss_rt.ecnt==0;assert ldp[0].ds.iset(16,fin=True)=="pending";ldp[0].scan();ldp[0].prod.step()
assert loss_ring.hrd()and loss_rt.ecnt==0 and lcnt.val()==0;ldp[0].dlvr();assert ldp[0].res[-1]=="tt"and lcnt.val()==1;S.append("tail-");S.append("deman")
_dupc=TC();D.wds["dup-gen"]=0;_drt=RT(3,100,4,"dup-gen",_dupc,lambda:0);_dring=Rng("dup-rt_",8,"ra");_ddp=[DP(f" dup{g}",g,_drt,_dring)for g in range(3)]
assert _ddp[0].send(16)=="counted"and(_drt.cyc,_drt.dcnt)==(1,1);_ddp[0].chan.append(pp((1<<63)-1,0,8,0,0,16|(1<<94)));_ddp[0].dlvr();assert(_drt.cyc,_drt.dcnt)==(2,1)
assert _ddp[1].ds.iset(16)=="pending";_ddp[1].scan();_ddp[1].prod.step();assert _dring.hrd()and(_drt.cyc,_drt.dcnt)==(2,1);_ddp[1].dlvr();assert(_drt.cyc,_drt.dcnt)==(3,2);S.append("dupli");acnt=TC();D.wds["adv-gen"]=0;adv_rt=RT(4,4,4,"adv-gen",acnt,lambda:0)
adv_ring=Rng("adv-rt_",8,"ra");adp=[DP(f" adv{g}",g,adv_rt,adv_ring)for g in range(4)]
for g,b in((0,16),(1,16),(0,32),(1,32)):result=adp[g].send(b)
assert result=="tc"and acnt.val()==1;assert adp[0].send(32,fin=True)=="en";assert adp[1].send(32,fin=True)=="en"
assert adp[2].send(16)=="counted";assert adp[3].send(16)=="tt";assert acnt.val()==2;scnt=TC();D.wds["sup-gen"]=0;scomp=[0]
sup_rt=RT(1,1,2,"sup-gen",scnt,lambda:scomp[0]);sup_ring=Rng("sup-rt_",8,"ra");sdp=DP("sup0",0,sup_rt,sup_ring)
def sup_check():
 D.wds["sup-comp"]=scomp[0];O["dmb_ish"]+=1;gen=D.wds["sup-gen"];O["reg_load"]+=1;psites.add("root")
 if scnt.read()!=scomp[0]:return"runnable"
 return D.reg("sup-rt_-con","sup-gen",gen,"root")
assert sup_check()=="wtg";assert sdp.send(16)=="tc"and"sup-rt_-con"not in D.wait;assert sdp.send(32)=="tc";assert sdp.send(48)=="tc"
assert scnt.val()==3 and D.wds["sup-gen"]==2;assert sup_check()=="runnable";S.append("gated")
fin_counter=TC();D.wds["fin-gen"]=0;fin_rt=RT(4,100,4,"fin-gen",fin_counter,lambda:0);fin_ring=Rng("fin-rt_",8,"ra");fdp=[DP(f" fin{g}",g,fin_rt,fin_ring)for g in range(4)];eof_events=[]
def make_eof(dp):
 er=Rng(f" eof:{dp.ds.src}",1,"rootreq");ec=mkc(f" gen:{dp.ds.src}","rootreq",er,24)
 def eof():
  assert ec.pub(typ=2)=="P";_,_,typ,*_=cons(er);assert typ==2;eof_events.append((dp.ds.src,len(dp.res),fin_rt.ecnt))
 return eof
f0=fdp[0]
for i in range(5):assert f0.outbox.try_enq(pp(7,0,0,0,i,i),"admit")
assert f0.outbox.try_enq(pp((1<<63)-1,0,5,0,0,77),"stop");f0.grant_chan.append(pp(0,7,2,0,5,0));assert f0.ds.iset(30)=="pending";assert f0.ds.itry(f0.outbox)=="blk";_refilled=[False]
def f0_step():
 f0.drv()
 if not _refilled[0]:
  _refilled[0]=True
  for i in range(5):assert f0.outbox.try_enq(pp(7,0,0,0,10+i,i),"admit")
  assert f0.outbox.try_enq(pp((1<<63)-1,0,5,0,0,78),"stop")
assert f0.ds.fdemand(f0.outbox,31,f0_step,make_eof(f0))=="eof";assert f0.sord[0]=="grant"and f0.sord.count("dem-blk")>=2;assert f0.res[-1]=="counted";assert fin_rt.ecnt==1 and eof_events[-1][0]==0
f1=fdp[1];assert f1.send(48)=="counted";assert f1.ds.fdemand(f1.outbox,48,f1.drv,make_eof(f1))=="eof";assert f1.res[-1]=="en"and fin_rt.ecnt==2
f2=fdp[2];assert f2.ds.st=="none"and f2.ds.last==0;assert f2.ds.fdemand(f2.outbox,20,f2.drv,make_eof(f2))=="eof";assert f2.res[-1]=="counted"and fin_rt.ecnt==3;f3=fdp[3];assert f3.ds.iset(16)=="pending"
assert f3.ds.wenq(f3.drv,interleave=f3.drv)=="E";assert("reg",D.wds[f3.ds.gen]-1,"imm")in f3.ds.ev;assert f3.res[-1]=="tt"and fin_counter.val()==1
S.append("final");ctrl_chan=[];ctrl_ring=[];ack_chan=[];ack_ring=Rng("rt_-ack",Rr,"rc",ga="rc");grc=[];grr=[];sc=[];shard_ring=[]
src_=[];resp_ring=[];rtc=[];rtr=[];rqh=[];rsh=[];ack_state=[];shard_dirty=[]
for ri in range(Rr):
 D.wds[f" rootreq{ri}-gen "]=0;D.wds[f" rootresp{ri}-gen "]=0;D.wds[f" rootctrl{ri}-gen "]=0;rr=Rng(f" ctrl{ri}",1,f" rootctrl{ri}",ga=f" rootctrl{ri}-gen ")
 ctrl_ring.append(rr);ctrl_chan.append(mkc("rc",f" rootctrl{ri}",rr,48,cap=PCAP,imm=True))
 ack_chan.append(mkc(f" rootresp{ri}","rc",ack_ring,48,cap=PCAP,imm=True));rr=Rng(f" genreq{ri}",1,f" rootreq{ri}",ga=f" rootreq{ri}-gen ")
 grr.append(rr);grc.append(mkc("gen",f" rootreq{ri}",rr,24));bkts=[];dty=Dirty(bkts);shard_dirty.append(dty);sc.append([]);shard_ring.append([])
 for si in range(Ss):
  rr=Rng(f" shd{ri}-{si}",1,f" shd{ri}-{si}");shard_ring[ri].append(rr);ch=mkc(f" rootreq{ri}",f" shd{ri}-{si}",rr,24,dty=dty);sc[ri].append(ch);bkts.append(ch)
 rr=Rng(f" resp{ri}",Ss,f" rootresp{ri}",ga=f" rootresp{ri}-gen ");resp_ring.append(rr);src_.append([])
 for si in range(Ss):
  src_[ri].append(mkc(f" shd{ri}-{si}",f" rootresp{ri}",rr,24))
 rr=Rng(f" return{ri}",1,"genresp");rtr.append(rr);rtc.append(mkc(f" rootresp{ri}","genresp",rr,24));rqh.append(LQ(f" req{ri}",f" rootreq{ri}-gen "));rsh.append(LQ(f" resp{ri}",f" rootresp{ri}-gen "));ack_state.append(None)
rev=[]
def rccp():
 D.wds["wc"]=rc["C"]%M64;O["o44"]+=1;O["dmb_ish"]+=1;gen=D.wds["rc"];O["reg_load"]+=1;psites.add("root")
 if rc["stop"]or rc["trm"]or ack_ring.hrd()or trigger.read()!=rc["C"]:
  return"runnable"
 r=D.reg("rc","rc",gen,"root")
 if r=="wtg":D.wsites.add("root")
 return r
def rcs():
 if rc["stop"]or rc["trm"]:return None
 if rc["active"]is not None or trigger.read()==rc["C"]:
  return None
 rc["active"]=rc["C"]+1;rc["ack_count"]=0;rc["cur"]=0;return rc["active"]
def rcb():
 while rc["cur"]<Rr:
  ri=rc["cur"];ch=ctrl_chan[ri]
  if ch.ret:result=ch.resm()[0]
  else:result=ch.append(pp(ri,(1<<63)-1,9,0,0,rc["active"]))
  if result=="wtg":return"wtg"
  rc["cur"]+=1
 return"bd"
def rcca():
 while ack_ring.hrd():
  _,recs,*_=cons(ack_ring);seq=up(recs[0])["pay"]
  if seq==rc["active"]:
   rc["ack_count"]+=1
   if rc["ack_count"]==Rr:
    rc["C"]=rc["active"];rc["active"]=None;D.wds["wc"]=rc["C"]%M64;return"wv"
  else:
   rc["stale_acks"]+=1
 return"wa"
def ccons(ri):
 def enqueue_handoffs(chan,recs,typ,flags,w1,w2,pay):
  g=up(recs[0]);assert g["type"]==9 and g["src"]==(1<<63)-1;rsh[ri].enq(("stall",g["pay"]));rqh[ri].enq(("stall",g["pay"]))
 cons(ctrl_ring[ri],process=enqueue_handoffs)
def rhandoff(ri):
 kind,seq=rsh[ri].deq();assert kind=="stall";ack_state[ri]={"seq":seq,"count":0,"target":Ss,"stale":0}
def scons(ri,si):
 while shard_ring[ri][si].hrd():
  _,recs,typ,flags,w1,_=cons(shard_ring[ri][si])
  if typ==0:
   for r in recs:
    result=src_[ri][si].append(rec(tags([r])[0]+500))
    if result=="wtg":
     rcons(ri);assert src_[ri][si].resm()[0]in("A","P")
  elif typ==3 and flags&1:
   src_[ri][si].flush();result=src_[ri][si].pub(typ=3,flags=2,word1=w1)
   if result=="wtg":
    rcons(ri);assert src_[ri][si].resm()[0]=="P"
  else:
   raise AssertionError((typ,flags))
def rcons(ri):
 while resp_ring[ri].hrd():
  _,recs,typ,flags,w1,_=cons(resp_ring[ri])
  if typ==0:
   rev.append((ri,"data",tags(recs)))
   for r in recs:
    result=rtc[ri].append(r)
    if result=="wtg":
     grcons(ri);assert rtc[ri].resm()[0]in("A","P")
  elif typ==3 and flags&2:
   st=ack_state[ri]
   if st is not None and w1==st["seq"]:
    st["count"]+=1;rev.append((ri,"ack",w1,st["count"]))
    if st["count"]==st["target"]:
     if rtc[ri].cur:O["sexam"]+=1;O["scost"]+=6
     rtc[ri].flush();assert ack_chan[ri].append(pp((1<<63)-1,ri,10,0,0,st["seq"]))=="P";ack_state[ri]=None;rev.append((ri,"rt_-ack",w1))
   else:
    rev.append((ri,"stale-ack",w1))
  else:
   raise AssertionError((typ,flags))
def grcons(ri):
 got=[]
 while rtr[ri].hrd():
  _,recs,*_=cons(rtr[ri]);got+=tags(recs)
 return got
def rstall(ri):
 kind,seq=rqh[ri].deq();assert kind=="stall";snap=grr[ri].tl;O["o38"]+=1
 while grr[ri].hd<snap:
  _,recs,*_=cons(grr[ri])
  for r in recs:
   si=tags([r])[0]%Ss;result=sc[ri][si].append(r)
   if result=="wtg":
    scons(ri,si);assert sc[ri][si].resm()[0]in("A","P")
 for ch in list(shard_dirty[ri].bkts):
  if ch.dl:
   O["sexam"]+=1;O["scost"]+=6;ch.flush()
 for si in range(Ss):
  result=sc[ri][si].pub(typ=3,flags=1,word1=seq)
  if result=="wtg":
   scons(ri,si);assert sc[ri][si].resm()[0]=="P"
 return seq
for i in range(16):
 sc[0][0].append(rec(11000+i))
assert sc[0][0].outst()==2;assert sc[0][0].append(rec(11100),rp=11100)=="wtg";assert sc[0][0].ret;grc[0].append(rec(11200));grc[0].append(rec(11201))
grc[0].flush();sc[0][1].append(rec(11301));src_[0][1].append(rec(11401));grc[1].append(rec(12000));grc[1].append(rec(12001));grc[1].flush();src_[1][1].append(rec(12101));main_dp=[DP(f" main{g}",g,rt,root_ring)for g in range(3)]
for g in range(3):main_dp[g].send(16)
assert trigger.read()==1 and rt.cyc==0;assert rcs()==1;assert rcb()=="bd";assert[c.snext for c in ctrl_chan]==[1,1]
for g in range(6):main_dp[g%3].send(32+16*(g//3))
assert trigger.read()==3 and rc["active"]==1;assert rcs()is None;assert[c.snext for c in ctrl_chan]==[1,1]
for ri in range(Rr):
 ccons(ri);rhandoff(ri)
assert len(rqh[0].items)==1;assert sc[0][0].ret;scons(0,0);rcons(0);assert"rootreq0"not in D.wait;assert sc[0][0].resm()==("A",11100);sc[0][0].append(rec(11101));assert rstall(0)==1
for si in range(Ss):scons(0,si)
rcons(0);assert ack_state[0]is None;assert rcca()=="wa";assert rc["active"]==1 and rc["ack_count"]==1;assert[c.snext for c in ctrl_chan]==[1,1];assert rstall(1)==1
for si in range(Ss):scons(1,si)
rcons(1);assert rcca()=="wv";assert rc["C"]==1 and rc["active"]is None;returned0=grcons(0);returned1=grcons(1)
assert 11600 in returned0 and 11401 in returned0;assert 12101 in returned1;pub0=O["cp"];assert rcs()==2;assert rcb()=="bd"
for ri in range(Rr):
 ccons(ri);rhandoff(ri);assert rstall(ri)==2
 for si in range(Ss):scons(ri,si)
 rcons(ri)
assert rcca()=="wv";assert rc["C"]==2;assert O["cp"]-pub0==12;assert rcs()==3;assert rcb()=="bd"
for ri in range(Rr):
 ccons(ri);rhandoff(ri);assert rstall(ri)==3
 for si in range(Ss):scons(ri,si)
 rcons(ri)
assert rcca()=="wv";assert rc["C"]==3 and trigger.read()==3;src_[0][0].pub(typ=3,flags=2,word1=1);rcons(0);assert(0,"stale-ack",1)in rev;ack_chan[0].append(pp((1<<63)-1,0,10,0,0,1))
assert rcca()=="wa";assert rc["stale_acks"]==1 and rc["active"]is None;assert rccp()=="wtg"and"rc"in D.wait
for g in range(3):main_dp[g].send(64)
assert trigger.read()==4 and"rc"not in D.wait;assert rccp()=="runnable";rc["C"]=4;D.wds["wc"]=4;S.append("root1")
S.append("stall");S.append("stal1");bc_rings=[Rng(f" bc{ri}",1,f" bc-cons{ri}")for ri in range(2)]
bc_chans=[mkc("rc",f" bc-cons{ri}",bc_rings[ri],48,cap=PCAP,imm=True)for ri in range(2)]
for tag in(900,901):
 bc_chans[1].append(pp(1,(1<<63)-1,9,0,0,tag))
cur={"rt_":0};ictr=[0]
def bcstep(seq):
 while cur["rt_"]<2:
  ri=cur["rt_"];ch=bc_chans[ri]
  if ch.ret:result=ch.resm()[0]
  else:result=ch.append(pp(ri,(1<<63)-1,9,0,0,seq))
  if result=="wtg":return"wtg"
  cur["rt_"]+=1
 return"done"
assert bcstep(7)=="wtg";assert cur["rt_"]==1;ictr[0]+=1;_,recs,*_=cons(bc_rings[1]);assert up(recs[0])["pay"]==900;assert bcstep(7)=="done";seqs=[]
while bc_rings[1].hrd():
 _,recs,*_=cons(bc_rings[1]);seqs.append(up(recs[0])["pay"])
assert seqs==[901,7]and ictr[0]==1;S.append("rt_-")
for flag,typ in(("stop",6),("trm",7)):
 rings=[Rng(f" ab-{flag}{i}",1,f" ab-cons{i}")for i in range(3)];chans=[mkc("rc",f" ab-cons{i}",rings[i],48,cap=PCAP,imm=True)for i in range(3)];bst={"cur":0,"active":9,"pending":2,flag:False}
 def bstep():
  while bst["cur"]<3:
   if bst[flag]:
    bst["active"]=None;bst["pending"]=0
    for ch in chans:
     ch.append(pp(0,(1<<63)-1,typ,0,0,4242))
    return"abandoned"
   ri=bst["cur"];chans[ri].append(pp(ri,(1<<63)-1,9,0,0,9));bst["cur"]+=1
   if ri==0:return"sent-root0"
  return"done"
 assert bstep()=="sent-root0";bst[flag]=True;D.bump("rc");assert bstep()=="abandoned";assert bst["active"]is None and bst["pending"]==0;got=[]
 for rng in rings:
  types=[]
  while rng.hrd():
   _,recs,*_=cons(rng);types.append(up(recs[0])["type"])
  got.append(types)
 assert got==[[9,typ],[typ],[typ]],(flag,got)
ab_rings=[Rng(f" ab-shd{i}",1,f" ab-shd{i}")for i in range(2)];ab_chans=[mkc("rootreq-ab",f" ab-shd{i}",ab_rings[i],24)for i in range(2)];ab_chans[0].pub(typ=3,flags=1,word1=9)
for ch in ab_chans:ch.pub(typ=3,flags=4,word1=0)
shf=[]
for rng in ab_rings:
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
l1a,l1b,root_agg=Agg(2),Agg(3),Agg(5);assert l1a.add(pp((1<<63)-1,1,4,0,0,1))is None;agg_a=l1a.add(pp((1<<63)-1,2,4,0,0,1));agg_b=None
for lf in range(3):
 agg_b=l1b.add(pp((1<<63)-1,lf,4,0,0,1))or agg_b
assert up(agg_a)["pay"]==2;assert up(agg_b)["pay"]==3;assert root_agg.add(agg_a)is None;assert up(root_agg.add(agg_b))["pay"]==5
class Dedup:
 def __init__(s):s.seen=False
 def offer(s,r):
  assert up(r)["type"]==5
  if s.seen:return None
  s.seen=True;return r
agg_stop,root_stop=Dedup(),Dedup();stop1=pp((1<<63)-1,10,5,0,0,4242);stop2=pp((1<<63)-1,11,5,0,0,4343);assert agg_stop.offer(stop1)==stop1 and agg_stop.offer(stop2)is None
assert root_stop.offer(stop1)==stop1 and root_stop.offer(stop1)is None;D.wds["rc"]=0;term_flag={"set":False};assert wc("rc","rc",lambda:term_flag["set"],site="root")=="wtg";term_flag["set"]=True;D.bump("rc")
assert"rc"not in D.wait and term_flag["set"];cs=Rng("combshard",1,"shd");comb_shard=mkc("combroot","shd",cs,24);comb_shard.append(rec(12000));comb_shard.flush();comb_shard.pub(typ=3,flags=4);shard_stop=False
while cs.hrd():
 _,_,typ,flags,*_=cons(cs)
 if typ==3 and flags==4:shard_stop=True
assert shard_stop;comb_shard.pub(typ=3,flags=8);_,_,typ,flags,*_=cons(cs);assert(typ,flags)==(3,8);S.append("done-")
agg_ring,home_ring=Rng("aggin",2,"agg"),Rng("homein",1,"hm");src1=mkc("src1","agg",agg_ring,24);src2=mkc("src2","agg",agg_ring,24);agg_out=mkc("agg","hm",home_ring,24)
for src,tag in((src1,10000),(src2,10001)):
 src.append(rec(tag));src.flush();src.pub(typ=2)
eofs=0
while agg_ring.hrd():
 _,recs,typ,*_=cons(agg_ring)
 if typ==2:eofs+=1
 else:
  for r in recs:agg_out.append(r)
assert eofs==2;agg_out.flush();agg_out.pub(typ=2);got,home_eof=[],0
while home_ring.hrd():
 _,recs,typ,*_=cons(home_ring);got+=tags(recs);home_eof+=1 if typ==2 else 0
assert got==[10000,10001]and home_eof==1;regen.append(rec(13100));_,recs,*_=cons(regen_ring);assert tags(recs)==[13100];stop_word,processed={"v":0},[]
for ct in range(4):
 O["stop_poll"]+=1
 if stop_word["v"]:break
 processed.append(ct)
 if ct==1:stop_word["v"]=1
assert processed==[0,1];S.append("cap-d");D.wds["win"]=0;slot={"arr":0,"target":3};dem={"block":-1,"count":0}
def wf_demand(block):
 if dem["block"]==block:return"deduped"
 dem["block"]=block;dem["count"]+=1;return"demanded"
assert wf_demand(16)=="demanded"and wf_demand(16)=="deduped";wgen=D.wds["win"];O["reg_load"]+=1;psites.add("window");_wf_ring=Rng("wf-gen",2,"rootreq");_wf_bkts=[];_wf_dty=Dirty(_wf_bkts)
for _i in range(2):
 _ch=mkc("gen-wf",f" rootreq-wf{_i}",_wf_ring,24,dty=_wf_dty);_wf_bkts.append(_ch);_ch.append(rec(15000+_i))
_wf_before=O["wexam"]
for ch in list(_wf_dty.bkts):
 if ch.dl:O["wexam"]+=1;O["o45"]+=6;ch.flush()
assert O["wexam"]-_wf_before==2 and O["o45"]==6*O["wexam"]
assert D.reg("issue","win",wgen,"window")=="wtg";assert wc("asm","arr:slot",lambda:slot["arr"]>=slot["target"],site="asm")=="wtg"
for _ in range(3):
 slot["arr"]+=1;O["o3"]+=1
D.bump("arr:slot");assert"asm"not in D.wait;assert slot["arr"]==slot["target"];slot["arr"]=0;D.bump("win");assert"issue"not in D.wait and slot["arr"]==0
assert wf_demand(17)=="demanded"and dem["count"]==2;S.append("windo");rand_ring=Rng("rand",3,"rc");rchans=[mkc(f" rp{k}","rc",rand_ring,24)for k in range(3)]
exp_={k:[]for k in range(3)};got_r={k:[]for k in range(3)};pend=[(k,20000+k*1000+i)for k in range(3)for i in range(40)];rnd.shuffle(pend)
for k,tag in pend:exp_[k].append(tag)
def drain_some(prob=1.0):
 while rand_ring.hrd()and rnd.random()<prob:
  got,recs,*_=cons(rand_ring);got_r[rchans.index(got)]+=tags(recs)
for k,tag in pend:
 ch=rchans[k]
 if ch.append(rec(tag),rp=tag)=="wtg":
  drain_some(0);got,recs,*_=cons(rand_ring);got_r[rchans.index(got)]+=tags(recs);assert ch.resm()[0]in("A","P")
 drain_some(0.5)
for ch in rchans:
 while ch.cur:
  if ch.flush()=="wtg":
   got,recs,*_=cons(rand_ring);got_r[rchans.index(got)]+=tags(recs);assert ch.resm()[0]in("A","P")
drain_some(1.0);assert got_r==exp_;S.append("seede")
def _assembly_broadcast():
 assert st.pack("<H",1024)!=st.pack("<H",1023);adm_ring=[None]*2;adh=adm_tl=0;svc_ring=[None]*2;svc_hd=svc_tl=0;ev=[];asm_slots=[bytearray(192)for _ in range(2)]
 for _i,_s in enumerate(asm_slots):st.pack_into("<H",_s,60,_i+1)
 asm_head=0;afr=2;ret_ring=[None]*2;ret_hd=ret_tl=0;gl=7;adm_rings=[];adc={"ring":None,"chan":None,"par":0,"cur":0,"count":0,"seq":0}
 for w in("adm-space","adm-nonempty","sn","ma"):D.wds[w]=0
 def _occ(h,t):return(t-h)%M64
 def abort(m):raise RuntimeError("fail-stop abort: "+m)
 def eabort(fn,snap):
  before=snap()
  try:fn()
  except RuntimeError as e:assert"fail-stop abort"in str(e)
  else:raise AssertionError("efsa")
  assert snap()==before
 def adm_sched():
  nonlocal adm_tl
  if"ac"in D.wait:return"wtg"
  while True:
   if adc["ring"]is None:
    ready=[r for r in adm_rings if r.hrd()]
    if not ready:return"idle"
    ring=ready[0];cid,seq,bufptr=ring.pek();chan=by_id[(id(ring),cid)];assert seq==chan.eseq;par,rem=divmod(bufptr-chan.bbase,64+chan.cap*48);assert rem==0 and par in(0,1);hw=HEADER.unpack_from(chan.bufs[par],0);cnt=(hw[0]>>32)&0x7FF
    assert hw[0]&0xFFFFFFFF==seq and 1<=cnt<=chan.cap;adc.update(ring=ring,chan=chan,par=par,cur=0,count=cnt,seq=seq)
   chan=adc["chan"];ring=adc["ring"]
   while adc["cur"]<adc["count"]:
    if _occ(adh,adm_tl)>=2:
     mb0=chan.mb_val();cur0=adc["cur"];r=wc("ac","adm-space",lambda:_occ(adh,adm_tl)<2,site="adm-space");assert chan.mb_val()==mb0 and adc["cur"]==cur0
     if r=="wtg":return"wtg"
     continue
    off=64+adc["cur"]*48;rec=bytes(chan.bufs[adc["par"]][off:off+48]);assert adm_ring[adm_tl%2]is None;adm_ring[adm_tl%2]=rec;adm_tl=(adm_tl+1)%M64;adc["cur"]+=1;D.bump("adm-nonempty");O["o1"]+=1
   seq=adc["seq"];pg(chan.key,seq,"R","reg_waiter",39)
   for cmp_,amt in(("slot_load_compare",3),("entry_loads",2),("descriptor_seq_compare",4),("header_extract",3),("cred_ret",4),("disp_prod",68),("seq_advance",2),("slot_reset_head",3),("loop_slack",3)):
    pg(chan.key,seq,"R",cmp_,amt)
   pg(chan.key,seq,"O","polling",4);pg(chan.key,seq,"O","ord_rechk",6);chan.eseq+=1;chan._mb_store(chan.mb_val()+1);O["cred_ret"]+=1;O["cc"]+=1
   O["o28"]+=adc["count"];D.dsp(chan.mb);ring.rhead();chan._rdesc_store();adc.update(ring=None,chan=None,cur=0,count=0)
 def drain():
  nonlocal asm_head,afr,ret_hd
  while ret_hd!=ret_tl:
   i,gen=ret_ring[ret_hd%2];slot=asm_slots[i];assert i<2 and slot[13]==2 and st.unpack_from("<H",slot,14)[0]==gen,"bad return entry"
   slot[12]=0;slot[13]=0;st.pack_into("<H",slot,60,asm_head);asm_head=i;afr+=1;ret_ring[ret_hd%2]=None;ret_hd=(ret_hd+1)%M64;O["afr"]+=1;ev.append("asm-f")
 def gnext():
  nonlocal adh,asm_head,afr
  drain()
  if not(_occ(adh,adm_tl)>0 and afr>0):
   return wc("adm-thr","adm-nonempty",lambda:_occ(adh,adm_tl)>0 and afr>0,site="adm-nonempty")
  g=up(adm_ring[adh%2]);assert g["type"]==0 and g["dest"]==gl;i=asm_head;slot=asm_slots[i];assert i<2 and slot[13]==0;asm_head=st.unpack_from("<H",slot,60)[0];afr-=1;assert(afr==0)==(asm_head==2)
  gen=(st.unpack_from("<H",slot,14)[0]+1)%(1<<16);st.pack_into("<QI",slot,0,g["src"],g["tag"]);slot[12]=0;slot[13]=1;st.pack_into("<H",slot,14,gen)
  slot[16:31]=g["pay"].to_bytes(15,"little");slot[31]=0;slot[32:64]=bytes(32);slot[64:]=bytes(128);adm_ring[adh%2]=None;adh=(adh+1)%M64;D.bump("adm-space");O["o5"]+=1;ev.append("grant")
  return pp(g["src"],gl,2,0,g["tag"],i|(gen<<10))
 def apart(r):
  nonlocal svc_tl;g=up(r);i=(g["pay"]>>108)&1023;gen=(g["pay"]>>118)&0xFFFF
  if g["type"]!=1 or g["dest"]!=gl or g["part"]>1 or g["pay"]>>(193+g["part"])or i>=2:
   O["o7"]+=1;abort("invalid part")
  slot=asm_slots[i]
  if slot[13]!=1 or st.unpack_from("<H",slot,14)[0]!=gen or st.unpack_from("<Q",slot,0)[0]!=g["src"]or st.unpack_from("<I",slot,8)[0]!=g["tag"]or(slot[12]>>g["part"])&1:
   O["o7"]+=1;abort("stale/duplicate part")
  slot[64+g["part"]*48:112+g["part"]*48]=r;slot[32+g["part"]*14:46+g["part"]*14]=(g["pay"]&((1<<108)-1)).to_bytes(14,"little");slot[12]|=1<<g["part"];O["o4"]+=1
  if slot[12]==3:
   assert _occ(svc_hd,svc_tl)<2 and svc_ring[svc_tl%2]is None;slot[13]=2;cp=bytearray(slot);st.pack_into("<H",cp,60,i);svc_ring[svc_tl%2]=bytes(cp);svc_tl=(svc_tl+1)%M64;D.bump("sn")
  return"accepted"
 mbx={"slots":[bytearray(128)for _ in range(3)],"arr":0,"ew":0}
 def mb_count():return mbx["arr"]&0xFF
 def mb_mask():return(mbx["arr"]>>8)&7
 def mb_snap():return([bytes(x)for x in mbx["slots"]],mbx["arr"],mbx["ew"])
 def mb_expect(gen,side,off):
  assert gen<(1<<20)and side<2 and off<(1<<20);mbx["ew"]=gen|(side<<20)|(off<<21)|(1<<41);ev.append("expec")
 def mb_consume(resp):
  assert len(resp)==104;tag=st.unpack_from("<Q",resp,96)[0];ew=mbx["ew"];got=(tag&0xFFFFF,(tag>>20)&31,(tag>>25)&3,(tag>>27)&1,(tag>>28)&0xFFFFF,(tag>>48)&1);exp=(ew&0xFFFFF,(ew>>20)&1,(ew>>21)&0xFFFFF)
  if not(ew>>41)&1 or ew>>42 or got!=(exp[0],16,got[2],exp[1],exp[2],1)or got[2]>2 or tag>>49 or(mb_mask()>>got[2])&1:
   O["o19"]+=1;abort("idmr")
  d=got[2];mbx["slots"][d][:104]=resp;mbx["slots"][d][104:]=bytes(24);mbx["arr"]=(mb_count()+1)|((mb_mask()|(1<<d))<<8);assert D.wds["ma"]!=mbx["arr"]
  D.wds["ma"]=mbx["arr"];D.dsp("ma");return"stored"
 svc_calls=[0];cand_expect=[None]
 def rgp(lid):return(lid*0x9E3779B97F4A7C15+12345)&((1<<216)-1)
 def rgu(lid):return((lid*0xC2B2AE3D27D4EB4F+6789)>>17)&((1<<165)-1)
 rqb=[(r,mkc("svc",f"shd{d}",r,24,cap=PCAP,imm=True))for d,r in enumerate(Rng(f"regen-req{d}",1,f"shd{d}")for d in range(3))]
 rsb=[(r,mkc(f"shd{d}","mbx-cons",r,104,cap=PCAP,imm=True))for d,r in enumerate(Rng(f"regen-resp{d}",1,"mbx-cons")for d in range(3))]
 def assemble(prefix,upper,side,offset,label):
  assert mbx["arr"]==0 and mbx["ew"]==0 and D.wds["ma"]==0;assert all(r.tl-r.hd==0 for r,_ in rqb+rsb)
  mb_expect(gl,side,offset);assert mbx["ew"]==gl|(side<<20)|(offset<<21)|(1<<41);ev.append(label+"-expect")
  for d in range(3):
   digit=(prefix>>(72*d))&((1<<85)-1);table=d+(3 if side else 0);assert table<6;w1=(digit>>64)|(table<<21)|(gl<<24)|(16<<44)|(d<<49)|(side<<51)|(1<<52)
   assert rqb[d][1].append(st.pack("<QQQ",digit&((1<<64)-1),w1,offset))=="P"
  ev.append(label+"-issue-all");assert all(r.tl-r.hd==1 for r,_ in rqb)and mbx["arr"]==0;assert wc("svc","ma",lambda:mb_count()>=3,site="regen")=="wtg"
  assert D.wtrs["ma"]=="svc" and D.w7["svc"]&63==9;ev.append(label+"-wtg")
  def shd(c,recs,t,f,h1,h2,p):
   w0,w1,w2=st.unpack("<QQQ",recs[0]);d=(w1>>49)&3;assert(w1>>52)&1 and(w1>>44)&31==16 and(w1>>21)&7==d+(3 if side else 0)and d<3;assert((w1>>51)&1)==side and(w2&0xFFFFF)==offset and w2>>20==0
   dig=w0|((w1&0x1FFFFF)<<64);assert dig==(prefix>>(72*d))&((1<<85)-1);tag=((w1>>24)&0xFFFFF)|(((w1>>44)&31)<<20)|(d<<25)|(((w1>>51)&1)<<27)|((w2&0xFFFFF)<<28)|(1<<48);uchunk=(upper>>(55*d))&((1<<55)-1)
   assert rsb[d][1].append(dig.to_bytes(48,"little")+(dig^uchunk^0xA5A5).to_bytes(48,"little")+st.pack("<Q",tag))=="P"
  for _r,_ in rqb:cons(_r,process=shd)
  order=[(2,0,1),(1,2,0),(0,2,1),(2,1,0)][svc_calls[0]%4];svc_calls[0]+=1;assert list(order)!=sorted(order)
  for k,d in enumerate(order):
   cons(rsb[d][0],process=lambda c,recs,t,f,h1,h2,p:mb_consume(recs[0]));exp_mask=sum(1<<x for x in order[:k+1]);assert mbx["arr"]==(k+1)|(exp_mask<<8)==D.wds["ma"],(order,k,mbx["arr"])
   assert"svc"not in D.wait
   if k<2:assert wc("svc","ma",lambda:mb_count()>=3,site="regen")=="wtg"
  assert mb_count()==3 and mb_mask()==7 and mbx["arr"]==1795;assembled=0;upper_out=0
  for d in range(3):
   dig=int.from_bytes(mbx["slots"][d][:48],"little");uchunk=int.from_bytes(mbx["slots"][d][48:96],"little")^dig^0xA5A5;assert uchunk<1<<55;assembled|=dig<<(72*d);upper_out|=uchunk<<(55*d)
  assert assembled==prefix and upper_out==upper;O["o20"]+=3;ev.append(label+"-assembled");return assembled,upper_out
 def svc_step(reply_chan):
  nonlocal svc_hd,ret_tl
  if _occ(svc_hd,svc_tl)==0:return wc("svc","sn",lambda:_occ(svc_hd,svc_tl)>0,site="regen")
  start=len(ev);cp=bytearray(svc_ring[svc_hd%2]);i=st.unpack_from("<H",cp,60)[0];gen=st.unpack_from("<H",cp,14)[0];assert asm_slots[i][13]==2 and st.unpack_from("<H",asm_slots[i],14)[0]==gen
  cp[13]=3;svc_ring[svc_hd%2]=bytes(cp);lid=int.from_bytes(cp[16:31],"little");side=lid&1;offset=(lid>>99)&0xFFFFF;assert cp[45]<16 and cp[59]<16 and cp[62:64]==bytes(2)and cp[12]==3 and cp[160:]==bytes(32)
  cand=int.from_bytes(cp[32:46],"little")|(int.from_bytes(cp[46:60],"little")<<108);assembled,sup_=assemble(rgp(lid),rgu(lid),side,offset,"stored")
  cp[160:192]=sup_.to_bytes(32,"little");svc_ring[svc_hd%2]=bytes(cp);ev.append("scra1");assert int.from_bytes(svc_ring[svc_hd%2][160:192],"little")==sup_;prefix_match=assembled==cand
  if not prefix_match:match=0
  else:
   p0=up(bytes(cp[64:112]))["pay"];p1=up(bytes(cp[112:160]))["pay"];assert p0>>193==0 and p1>>194==0;cand_id=((p0>>134)&((1<<59)-1))|(((p1>>134)&((1<<60)-1))<<59);O["o2"]+=1
   cside=cand_id&1;coffset=(cand_id>>99)&0xFFFFF;cand_expect[0]=(cside,coffset);assert mb_count()==3 and mb_mask()==7 and(mbx["ew"]>>41)&1;mbx["arr"]=0;D.wds["ma"]=0;ev.append("cand-")
   assert mbx["arr"]==0 and(mbx["ew"]>>41)&1,"reset order";mbx["ew"]=0;ev.append("cand1");assert mbx["ew"]==0
   scratch=bytes(svc_ring[svc_hd%2][160:192]);assert scratch==sup_.to_bytes(32,"little");cand_prefix,cand_upper=assemble(cand,rgu(cand_id),cside,coffset,"cand");assert cand_prefix==cand
   assert bytes(svc_ring[svc_hd%2][160:192])==scratch;ev.append("scrat");match=int(cand_upper==int.from_bytes(scratch,"little"))
  reply=pp(st.unpack_from("<Q",cp,0)[0],gl,3,0,st.unpack_from("<I",cp,8)[0],match);assert reply_chan.append(reply)=="P";ev.append("reply");assert mb_count()==3 and(mbx["ew"]>>41)&1
  mbx["arr"]=0;D.wds["ma"]=0;ev.append("mailb");assert mbx["arr"]==0 and(mbx["ew"]>>41)&1;mbx["ew"]=0;ev.append("expe1");assert mbx["ew"]==0
  svc_ring[svc_hd%2]=None;svc_hd=(svc_hd+1)%M64;ev.append("svc-d");assert _occ(ret_hd,ret_tl)<2 and ret_ring[ret_tl%2]is None;ret_ring[ret_tl%2]=(i,gen);ret_tl=(ret_tl+1)%M64;ev.append("retur")
  D.bump("adm-nonempty");O["o6"]+=1;seq=ev[start:];want=["stored-expect","stored-issue-all","stored-wtg","stored-assembled","scra1"]
  if prefix_match:want+=["cand-","cand1","cand-expect","cand-issue-all","cand-wtg","cand-assembled","scrat"]
  want+=["reply","mailb","expe1","svc-d","retur"];assert[seq.index(x)for x in want]==sorted(seq.index(x)for x in want),(want,seq);return reply,i,gen,match
 def mkhome(addr):
  D.wds[f" hm{addr}-gen"]=0;h={"addr":addr,"pend":[bytearray(64)for _ in range(2)],"bump":0,"head":2,"seq":0,"results":[],"admit_out":Obx(f"adm{addr}",f" hm{addr}-gen"),"part_out":Obx(f"part{addr}",f" hm{addr}-gen")}
  for kind,prod,cons in(("admit",f"adm-prod{addr}","ac"),("part",f"part-prod{addr}","part-cons")):
   r=Rng(f"{kind}{addr}",1,cons);h[kind+"_chan"]=mkc(prod,cons,r,48,cap=PCAP,imm=True);h[kind+"_ring"]=r;h[kind+"_op"]=OP(prod,h[kind+"_out"],h[kind+"_chan"])
  adm_rings.append(h["admit_ring"])
  for kind,prod in(("grant","adm-thr"),("reply","svc")):
   r=Rng(f"{kind}{addr}",1,f"hm{addr}");h[kind+"_chan"]=mkc(prod,f"hm{addr}",r,48,cap=PCAP,imm=True);h[kind+"_ring"]=r
  return h
 ha,home_b=mkhome(1001),mkhome(2002)
 def home_alloc(h,prefix,lid,side,res,cand=None):
  if h["head"]!=2:idx=h["head"];h["head"]=st.unpack_from("<H",h["pend"][idx],62)[0]
  elif h["bump"]<2:idx=h["bump"];h["bump"]+=1
  else:return None
  tag=idx|(h["seq"]<<10);h["seq"]+=1;h.setdefault("stored",{})[idx]=lid;h["pend"][idx][:]=pk(tag,1,3,side,res,prefix,lid if cand is None else cand,flags=1);assert h["pend"][idx][58:62]==bytes(4);return idx,tag
 def home_admit(h,idx):
  g=uk(bytes(h["pend"][idx]));assert h["pend"][idx][4]==1;assert h["admit_out"].try_enq(pp(gl,h["addr"],0,0,g["tag"],h["stored"][idx]),"admit");assert h["admit_op"].step()=="P";adm_sched()
 def gth(h):
  rec=gnext()
  if rec=="wtg":return rec
  assert h["grant_chan"].append(rec)=="P"
  def on_grant(c,recs,t,f,h1,h2,p):
   g=up(recs[0]);assert g["type"]==2 and g["dest"]==h["addr"]and g["pay"]>>26==0;idx=g["tag"]&1023;slot=h["pend"][idx];pend=uk(bytes(slot));assert pend["tag"]==g["tag"]and slot[4]==1
   ai,ag=g["pay"]&1023,(g["pay"]>>10)&0xFFFF;assert ai<2;st.pack_into("<HH",slot,58,ai,ag);slot[4]=3;slot[7]|=0b1100;ev.append("pendi")
   for part in(1,0):
    plx=(pend["prefix"]>>(108*part))&((1<<108)-1);cid=pend["lid"];chalf=(cid&((1<<59)-1))if part==0 else((cid>>59)&((1<<60)-1))
    assert h["part_out"].try_enq(pp(gl,h["addr"],1,part,g["tag"],plx|(ai<<108)|(ag<<118)|(chalf<<134)),"part")
  cons(h["grant_ring"],process=on_grant)
  for _ in range(2):
   assert h["part_op"].step()=="P";cons(h["part_ring"],process=lambda c,recs,t,f,h1,h2,p:apart(recs[0]))
  return rec
 def rth(h):
  def on_reply(c,recs,t,f,h1,h2,p):
   g=up(recs[0]);assert g["type"]==3 and g["dest"]==h["addr"]and g["pay"]in(0,1);idx=g["tag"]&1023;slot=h["pend"][idx];assert uk(bytes(slot))["tag"]==g["tag"]and slot[4]==3
   slot[4]=4;slot[7]|=0b10000;h["results"].append((g["tag"],g["pay"]));st.pack_into("<H",slot,62,h["head"]);slot[4]=0;h["head"]=idx
  cons(h["reply_ring"],process=on_reply);return h["results"][-1]
 id_a=(1<<99)|(5<<1);id_b=(2<<99)|1;id_c=3<<99;a1=home_alloc(ha,rgp(id_a),id_a,0,111);b1=home_alloc(home_b,rgp(id_b)^1,id_b,1,222);assert a1[0]==b1[0]==0 and ha["bump"]==1 and ha["head"]==2
 home_admit(ha,a1[0]);home_admit(home_b,b1[0]);assert _occ(adh,adm_tl)==2;a2=home_alloc(ha,rgp(id_c),id_c,0,333);assert a2[0]==1 and ha["bump"]==2;assert home_alloc(ha,0,1,0,0)is None
 home_admit(ha,a2[0]);assert"ac"in D.wait and _occ(adh,adm_tl)==2 and adc["cur"]==0;assert adc["chan"]is ha["admit_chan"]and ha["admit_chan"].mb_val()==1
 assert adm_sched()=="wtg"and _occ(adh,adm_tl)==2;gth(ha);assert ha["pend"][0][58:62]==st.pack("<HH",0,1)and afr==1;assert"ac"not in D.wait;adm_sched()
 assert _occ(adh,adm_tl)==2 and ha["admit_chan"].mb_val()==2;gth(home_b);assert home_b["pend"][0][58:62]==st.pack("<HH",1,1)and afr==0 and asm_head==2
 assert gth(ha)=="wtg"and"adm-thr"in D.wait and _occ(adh,adm_tl)==1;_snap=lambda:[bytes(s)for s in asm_slots]
 for bad in(pp(gl,9999,1,0,a1[1],1),pp(gl,ha["addr"],1,0,a1[1],9<<118),pp(gl,ha["addr"],1,0,a1[1],1<<118),pp(gl,ha["addr"],1,2,a1[1],1)):
  eabort(lambda bad=bad:apart(bad),_snap)
 mb_expect(gl,0,1)
 def mb_resp(tag,fill=0x5A):return bytes([fill])*96+st.pack("<Q",tag)
 assert mb_consume(mb_resp(gl|(16<<20)|(2<<25)|(1<<28)|(1<<48)))=="stored";assert mbx["arr"]==1025==D.wds["ma"]
 for tag in(gl|(16<<20)|(2<<25)|(1<<28)|(1<<48),gl|(16<<20)|(0<<25)|(2<<28)|(1<<48),gl|(16<<20)|(1<<25)|(1<<27)|(1<<28)|(1<<48),(gl+1)|(16<<20)|(1<<28)|(1<<48),gl|(15<<20)|(1<<28)|(1<<48),gl|(16<<20)|(3<<25)|(1<<28)|(1<<48),gl|(16<<20)|(1<<28),gl|(16<<20)|(1<<28)|(1<<48)|(1<<49)):
  eabort(lambda tag=tag:mb_consume(mb_resp(tag,0xA5)),mb_snap)
 mb_expect(gl,1,9);eabort(lambda:mb_consume(mb_resp(gl|(16<<20)|(0<<25)|(1<<28)|(1<<48))),mb_snap);mbx["arr"]=0;D.wds["ma"]=0;mbx["ew"]=0
 for _s in mbx["slots"]:_s[:]=bytes(128)
 reply,i_done,gen_done,match=svc_step(ha["reply_chan"]);assert match==1 and i_done==0 and afr==0 and _occ(ret_hd,ret_tl)==1 and asm_slots[0][13]==2 and mbx["arr"]==0 and mbx["ew"]==0
 assert ev.index("expec")<ev.index("stored-issue-all")<ev.index("reply");assert ev.index("reply")<ev.index("mailb")<ev.index("expe1")<ev.index("svc-d")<ev.index("retur")
 assert rth(ha)==(a1[1],1)and ha["head"]==0 and st.unpack_from("<H",ha["pend"][0],62)[0]==2;gth(ha);assert ha["pend"][1][58:62]==st.pack("<HH",0,2);assert ev.index("retur")<ev.index("asm-f")
 reply,i_done,gen_done,match=svc_step(home_b["reply_chan"]);assert match==0 and i_done==1;assert rth(home_b)==(b1[1],0);svc_step(ha["reply_chan"]);assert rth(ha)==(a2[1],1);assert afr==0 and asm_head==2 and _occ(ret_hd,ret_tl)==2
 id_alias=(7<<99)|1;assert rgu(id_a)!=rgu(id_alias);al=home_alloc(ha,rgp(id_a),id_a,0,555,cand=id_alias);home_admit(ha,al[0]);gth(ha)
 reply,i_done,gen_done,match=svc_step(ha["reply_chan"]);assert match==0;assert cand_expect[0]==(1,7);assert rth(ha)==(al[1],0)and O["o2"]==3 and afr==1 and _occ(ret_hd,ret_tl)==1
 a3=home_alloc(ha,rgp(id_a),id_a,0,444);assert a3[0]==1 and ha["bump"]==2 and ha["head"]==0;drain();assert afr==2 and asm_head==0;st.pack_into("<H",asm_slots[0],14,0xFFFF);adh=adm_tl=(1<<64)-1;svc_hd=svc_tl=(1<<64)-1;ret_hd=ret_tl=(1<<64)-1
 home_admit(ha,a3[0]);assert adm_tl==0 and _occ(adh,adm_tl)==1;gth(ha);assert adh==0 and ha["pend"][1][58:62]==st.pack("<HH",0,0)
 svc_step(ha["reply_chan"]);assert rth(ha)==(a3[1],1)and svc_hd==0 and ret_tl==0 and _occ(ret_hd,ret_tl)==1;drain();assert afr==2 and ret_hd==0;assert wc("svc","sn",lambda:_occ(svc_hd,svc_tl)>0,site="regen")=="wtg";D.bump("sn");assert"svc"not in D.wait
 S.extend(["asm-e2e","stale-part-a","regen-valida","pending-pop-","slotret-spsc","alias-second","asm-gen"])
 assert _occ(adh,adm_tl)==0 and adc["ring"]is None;b_ring=Rng("adm-bound",1,"ac");b_chan=mkc("adm-bound-pr","ac",b_ring,48,cap=PCAP,imm=True)
 adm_rings.append(b_ring);b_recs=[pp(gl,4242,0,0,700+i,i)for i in range(5)]
 for r in b_recs[:2]:assert b_chan.append(r)=="P";adm_sched()
 assert _occ(adh,adm_tl)==2 and b_chan.mb_val()==2;assert b_chan.append(b_recs[2])=="P";assert adm_sched()=="wtg";assert adc["cur"]==0 and b_chan.mb_val()==2 and"ac"in D.wait;off=64+adc["cur"]*48
 assert bytes(b_chan.bufs[adc["par"]][off:off+48])==b_recs[2];assert b_chan.append(b_recs[3])=="P"and b_chan.outst()==2,"second slot"
 assert b_chan.append(b_recs[4])=="wtg"and b_chan.ret and"adm-bound-pr"in D.wait;assert b_chan.mb_val()==2 and adm_sched()=="wtg";got_tags=[]
 for expect_mb in(3,4,5):
  got_tags.append(up(adm_ring[adh%2])["tag"]);adm_ring[adh%2]=None;adh=(adh+1)%M64;D.bump("adm-space");adm_sched();assert b_chan.mb_val()==expect_mb,(expect_mb,b_chan.mb_val())
  if expect_mb==3:
   assert"adm-bound-pr"not in D.wait;assert b_chan.resm()[0]=="P"
 while _occ(adh,adm_tl):
  got_tags.append(up(adm_ring[adh%2])["tag"]);adm_ring[adh%2]=None;adh=(adh+1)%M64
 assert got_tags==[700,701,702,703,704]and b_chan.outst()==0 and adc["ring"]is None;S.append("adm-r");wrap_out=Obx("wrap64","i2g");wrap_out.hd=wrap_out.tl=(1<<64)-2
 for i in range(3):assert wrap_out.try_enq(pp(1,2,0,0,50+i,i),"admit")
 assert wrap_out.tl==1 and wrap_out.occ()==3 and[up(r)["tag"]for _,r in wrap_out.items]==[50,51,52];assert up(wrap_out.deq()[1])["tag"]==50 and wrap_out.hd==(1<<64)-1
 assert up(wrap_out.deq()[1])["tag"]==51 and wrap_out.hd==0 and wrap_out.occ()==1;S.append("outbo")
 def down(name,p,c):
  r=Rng(name,1,c);return mkc(p,c,r,48),r
 c_h0,r_h0=down("b-h0","rt_","l2h0");c_h1,r_h1=down("b-h1","rt_","l2h1");c_s0,r_s0=down("b-s0","l2h0","l1s0");c_oth,r_oth=down("b-oth","l2h0","l1oth");gen_chans=[];gen_rings=[]
 for gi in range(3):
  ch,rr=down(f" b-g{gi}","l1s0",f" ins-g{gi}");gen_chans.append(ch);gen_rings.append(rr)
 c_ng,r_ng=down("b-ng","l1s0","ins-ng");stream=bytes(range(256))*5;pcap=CAP*48;chunks=[stream[i:i+pcap]for i in range(0,len(stream),pcap)];start_flag=[False]*3
 for gi in range(3):
  D.wds[f" start:gen{gi}"]=0;assert wc(f" gen{gi}",f" start:gen{gi}",lambda gi=gi:start_flag[gi],site="start")=="wtg"
 def sstream(ch,rng):
  got=b""
  def dr1():
   nonlocal got;_,_,typ,flags,w1,pay=cons(rng);assert typ==1 and w1==len(got);got+=pay[:min(pcap,len(stream)-len(got))]
  for i,chunk in enumerate(chunks):
   while ch.outst()>=2:dr1()
   ch.pub(typ=1,word1=i*pcap,word2=len(chunk)if i==len(chunks)-1 else 0,pay=chunk)
  while rng.hrd():dr1()
  return got
 assert sstream(c_h0,r_h0)==stream and not r_h1.hrd()and c_h1.snext==0 and not r_oth.hrd()and c_oth.snext==0;fanout_order=[];waits=0;received=[b""for _ in range(3)];src_next=[0];src_waiting=[None]
 def src_advance():
  while src_next[0]<len(chunks):
   ci=src_next[0]
   if c_s0.ret:
    if c_s0.outst()>=2:return"wtg"
    assert c_s0.resm(source=chunks[ci])[0]=="P";src_waiting[0]=None;src_next[0]+=1;continue
   r=c_s0.pub(typ=1,word1=ci*pcap,word2=len(chunks[ci])if ci==len(chunks)-1 else 0,pay=chunks[ci],rp=ci)
   if r=="wtg":src_waiting[0]=ci;return"wtg"
   src_next[0]+=1
  return"done"
 def dgen(gi):
  while gen_rings[gi].hrd():
   _,_,typ,flags,w1,pay=cons(gen_rings[gi]);assert typ==1 and w1==len(received[gi]);received[gi]+=pay[:min(pcap,len(stream)-len(received[gi]))]
   if len(received[gi])==len(stream):start_flag[gi]=True;D.bump(f" start:gen{gi}")
 assert src_advance()=="wtg"and src_next[0]==2 and src_waiting[0]==2 and c_s0.outst()==2
 for ci in range(len(chunks)):
  def fanout(chan,recs,typ,flags,w1,w2,pay,ci=ci):
   nonlocal waits;assert typ==1 and w1==ci*pcap;source=pay[:len(chunks[ci])];assert source==chunks[ci]
   mb_before=c_s0.mb_val();assert mb_before==ci
   for gi in range(3):
    ch=gen_chans[gi]
    while True:
     if ch.ret:
      assert len(ch.pend)==32 and chunks[ci]not in ch.pend;result=ch.resm(source=source)[0]
     else:result=ch.pub(typ=1,word1=ci*pcap,word2=len(chunks[ci])if ci==len(chunks)-1 else 0,pay=source,rp=ci|(gi<<11))
     if result=="wtg":
      waits+=1;assert c_s0.mb_val()==mb_before;assert c_s0.outst()==2 and(src_waiting[0]==ci+2 or src_next[0]==len(chunks));dgen(gi);continue
     assert result=="P";fanout_order.append((ci,gi));break
   assert c_s0.mb_val()==mb_before
  cons(r_s0,process=fanout);assert c_s0.mb_val()==ci+1;src_advance()
 assert fanout_order==[(ci,gi)for ci in range(len(chunks))for gi in range(3)]and waits>=1
 for gi in range(3):
  dgen(gi);assert received[gi]==stream and f" gen{gi}"not in D.wait
 assert not r_ng.hrd()and c_ng.snext==0;data=pp(5,6,0,0,1,2);gen_chans[0].append(data);gen_chans[0].flush();cons(gen_rings[0]);assert gen_chans[0].eseq==len(chunks)+1;c_ng.append(data);c_ng.flush();cons(r_ng);assert c_ng.eseq==1
 S.extend(["bcast-cur","bcast-hdr","bcast-second"])
_assembly_broadcast()
def _disp35():
 o=[];DB,PC="doorbell","prod-credit"
 q=Dsp(cap=1024);N=600
 for i in range(N):q.hm[i]=7;assert q.reg(i,i+10000,0,PC,cur=i)=="wtg"
 assert{unpack_claim(q.cw[i+10000])[0]for i in range(N)}=={SITE_IDS.index(PC)}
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
 for i,site in enumerate(SITE_IDS):
  d=Dsp();d.hm["s"]=i;assert not d.reg_term("s",site);g=d.reg_snapshot("s","a");d.wds["a"]=g+1;assert d.reg_cond(site,lambda:True)
  d=Dsp();d.hm["s"]=i;assert not d.reg_term("s",site);g=d.reg_snapshot("s","a");assert not d.reg_cond(site,lambda:False);d.wds["a"]=g+1;assert d.cl_("a")is None;d.reg_publish("s","a",g,site,cur=i);assert d.reg_recheck("s","a",g)=="imm"and d.dec["s"]==site and d.cur["s"]==i
  d=Dsp();d.hm["s"]=i;assert d.reg("s","a",0,site,cur=i)=="wtg";psites.add(site);D.wsites.add(site);assert d.w7["s"]==i|(1<<6);assert d.bump("a")=="s"and d.dec["s"]==site and d.cur["s"]==i and d.re["s"]==i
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
 o+=["granule-tail","event-clrex"]
 o+=["yld-requeu","yld-retain"]
 src=b"S"*20;ds=[];rs=[]
 for i in range(3):
  r=Rng(f"bc{i}",1,f"bcons{i}");rs.append(r);ds.append(mkc("f",f"bcons{i}",r,48,cap=PCAP,imm=True))
 for w in(900,901):assert ds[1].pub(typ=1,word1=w,pay=b"a"*4)=="P"
 pend=[ds[0]._ppend((1,0,7,0,src),0)]
 stt=lambda ch:((DESC.unpack_from(ch.desc,0)[1]>>44)&1,pend[0][0])
 d=Dsp();d.hm["f"]=8;d.w7["f"]=0;sent=[];cur=0
 while cur<3:
  ch=ds[cur];assert stt(ch)==(0,2)
  if cur==1:
   d.ret["f"]=0;assert d.yield_requeue("f",cur)=="queued"and d.drain(8)==["f"]and stt(ch)==(0,2)
  r=ch.pub(typ=1,word1=7,pay=src,rp=cur)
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
 er=Rng("beof",1,"econs");ec=mkc("f","econs",er,48,cap=PCAP,imm=True)
 for w in(910,911):assert ec.pub(typ=1,word1=w,pay=b"a"*4)=="P"
 pend[0]=ec._ppend((2,0,0,0,b""),0);assert stt(ec)==(0,1);d.ret["f"]=0
 assert d.yield_requeue("f",0)=="queued"and d.drain(8)==["f"]and stt(ec)==(0,1)
 assert ec.pub(typ=2)=="wtg";pend[0]=ec.pend;assert stt(ec)==(1,1)
 _,_,ty,fl,w1,py=cons(er);assert w1==910
 assert ec.resm()[0]=="P";pend[0]=bytes(32);assert stt(ec)==(0,0)
 _,_,ty,fl,w1,py=cons(er);assert w1==911
 _,_,ty,fl,w1,py=cons(er);assert ty==2
 o+=["ret-kind-bca","ret01-eof"]
 return o
disp_tests.extend(_disp35())
