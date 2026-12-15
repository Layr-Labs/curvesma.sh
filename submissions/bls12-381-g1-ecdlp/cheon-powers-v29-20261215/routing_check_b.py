M64=1<<64
class LQ:
 def __init__(self,name,tgen):
  self.name,self.tgen=name,tgen;self.cap=4;self.rng=[None]*4;self.hd=self.tl=0;self.sgen=f" handoff-space:{name}";pw.wds[self.sgen]=0
 KINDS={"stall":1,"stop":2,"term":3}
 def occ(self):return(self.tl-self.hd)%M64
 @property
 def items(self):return[self.rng[(self.hd+k)%self.cap]for k in range(self.occ())]
 def enq(self,entry):
  assert self.occ()<self.cap,"handoff capacity";kind,seq=entry;assert kind in self.KINDS;assert self.rng[self.tl%self.cap]is None;self.rng[self.tl%self.cap]=struct.pack("<QQ",self.KINDS[kind],seq)
  self.tl=(self.tl+1)%M64;ops["handoff_enqueue"]+=1;pw.bump(self.tgen);return True
 def deq(self):
  assert self.occ()>0;b=self.rng[self.hd%self.cap];assert isinstance(b,bytes)and len(b)==16;self.rng[self.hd%self.cap]=None;self.hd=(self.hd+1)%M64;kind,seq=struct.unpack("<QQ",b)
  ops["handoff_dequeue"]+=1;pw.bump(self.sgen);return({v:k for k,v in self.KINDS.items()}[kind],seq)
 def enqpark(self,thr,entry):
  if self.occ()>=self.cap:return pc(thr,self.sgen,lambda:self.occ()<self.cap,site="handoff-space")
  return self.enq(entry)
pw.wds["hq-gen"]=0;hq=LQ("test","hq-gen")
for i in range(4):hq.enq(("stall",i))
assert hq.enqpark("ctrl",("stall",4))=="parked";hq.deq();assert"ctrl"not in pw.pkd;assert hq.enqpark("ctrl",("stall",4))is True;hq2=LQ("term-test","hq-gen");hq2.enq(("stall",1));hq2.enq(("stop",2));hq2.enq(("term",3));assert[hq2.deq(),hq2.deq(),hq2.deq()]==[("stall",1),("stop",2),("term",3)];S.append("handoff-space-park-term")
hq3=LQ("wrap","hq-gen");hq3.hd=hq3.tl=(1<<64)-2;pw.wds[hq3.sgen]=(1<<64)-1
for i in range(4):hq3.enq(("stall",i))
assert hq3.tl==2 and hq3.occ()==4;assert hq3.enqpark("ctrl3",("stop",9))=="parked";assert hq3.deq()==("stall",0)and hq3.hd==(1<<64)-1 and pw.wds[hq3.sgen]==0 and"ctrl3"not in pw.pkd
assert hq3.enqpark("ctrl3",("stop",9))is True and hq3.tl==3;assert[hq3.deq()for _ in range(4)]==[("stall",1),("stall",2),("stall",3),("stop",9)]and hq3.hd==3 and hq3.occ()==0;S.append("handoff-gen-mod64-wrap")
Rr,Ss=2,2;pw.wds["root-control-gen"]=0;rc={"completed":0,"active":None,"ack_count":0,"cursor":0,"stop":False,"term":False,"stale_acks":0}
class TC:
 def __init__(self):
  self.vlo=self.vhi=self.low=self.high=0;self.vreg=0;self.rets=0;self.mon=False;self.clrn=False;self.sret=0;self.rspins=0;self.wfe=0;self.sev=0
 def ver(self):return self.vlo|(self.vhi<<64)
 def val(self):return self.low|(self.high<<64)
 def _ver_add(self,n):
  v=(self.ver()+n)%(1<<128);self.vlo,self.vhi=v&((1<<64)-1),v>>64
 def _stlxp_version(self):
  while True:
   loaded=self.ver();assert loaded==self.vreg;self.mon=True;ops["seqlock_ldaxp"]+=1
   if self.clrn:
    self.clrn=False;self.mon=False;self.sret+=1;continue
   self.vreg=(self.vreg+1)%(1<<128);self._ver_add(1);ops["seqlock_stlxp"]+=1;return loaded
 def write_begin(self):
  self._stlxp_version();ops["seqlock_writer"]+=1;ops["dmb_ish"]+=1;assert self.ver()%2==1
 def write_low(self,new_value):self.low=new_value&((1<<64)-1)
 def write_high(self,new_value):self.high=new_value>>64
 def write_words(self,new_value):
  self.write_low(new_value);self.write_high(new_value)
 def write_commit(self):
  self._stlxp_version();ops["seqlock_writer"]+=1;assert self.ver()%2==0;self.sev+=1;ops["seqlock_sev"]+=1
 def increment(self):
  self.write_begin();self.write_words(self.val()+1);self.write_commit()
 def read_begin(self):return(self.vhi,self.vlo)
 def read_words(self):return self.low|(self.high<<64)
 def read_end(self,ver):
  if ver[1]%2==1 or self.read_begin()!=ver:
   self.rets+=1;return None
  return self.read_words()
 def read_once(self):
  ver=self.read_begin()
  if ver[1]%2==1:self.rets+=1;return None
  val=self.read_words();ops["dmb_ishld"]+=1;return val if self.read_end(ver)is not None else None
 def read(self,sev_step=None):
  spins=0
  while True:
   val=self.read_once()
   if val is not None:return val
   spins+=1;self.rspins+=1
   if spins>=4:
    self.wfe+=1;ops["seqlock_reader_wfe"]+=1;spins=0;assert sev_step is not None;sev_step()
trigger=TC();probe=TC();probe.low=(1<<64)-1;probe.write_begin();ver=probe.read_begin();assert probe.read_end(ver)is None;probe.write_low(1<<64);assert probe.read_end(ver)is None
probe.write_high(1<<64);assert probe.read_end(ver)is None;probe.write_commit();assert probe.read()==1<<64 and probe.rets==3;probe2=TC();probe2._ver_add((1<<64)-2);probe2.vreg=probe2.ver()
assert probe2.read_begin()==(0,(1<<64)-2);probe2.increment();assert probe2.read_begin()==(1,0)and probe2.read()==1;ver=probe2.read_begin();probe2._ver_add(1<<64);probe2.vreg=probe2.ver();probe2.write_words(999)
assert probe2.read_begin()[1]==ver[1];assert probe2.read_end(ver)is None and probe2.rets==1;probe3=TC();probe3.clrn=True;probe3.increment();assert probe3.sret==1 and probe3.read()==1;probe3.write_begin();probe3.write_words(2)
assert probe3.read(sev_step=probe3.write_commit)==2;assert probe3.wfe==1 and probe3.rspins==4 and probe3.sev>=1;S.append("seqlock-ldaxp-stlxp-wfe");pw.wds["waves-completed-low"]=0
class RT:
 def __init__(self,G,thrsh,cap,ga,ctr,compl):
  self.G,self.thrsh,self.cap=G,thrsh,cap;self.ga=ga;self.ctr,self.compl=ctr,compl;self.cyc=0;self.dtag={};self.ep=1;self.dcnt=0;self.exh=set();self.ecnt=0;self.park=set();self.pcnt=0;self.curwave=0;self.we=0
 @property
 def dist(self):return{g for g,t in self.dtag.items()if t==self.ep}
 def gld(self):
  ops["dmb_ish"]+=1;issued_low=self.ctr.low;ops["acquire_load_waves_issued_low"]+=1;pend=(issued_low-self.compl())%M64
  if 1<=pend<=self.cap:
   pw.bump(self.ga);ops["trigger_ldadd_gated"]+=1;return True
  ops["trigger_ldadd_suppressed"]+=1;return False
 def fir(self,kind):
  self.cyc=0;self.ep+=1;self.dcnt=0
  if self.ep==1<<64:
   self.dtag={g:0 for g in self.dtag};self.ep=1;ops["epoch_wrap_zeroing_entries"]+=self.G
  self.ctr.increment();ops["wave_trigger_counted"]+=1;self.gld();return kind
 def rel(self):self.park=set();self.pcnt=0;self.curwave+=1;return"released"
 def count(self,rec_):
  g=up(rec_);assert g["type"]in(8,13)and g["src"]<self.G;src=g["src"]
  if g["type"]==13:
   assert g["payload"]==self.curwave and src not in self.exh
   if src in self.park:return"type13-duplicate"
   self.park.add(src);self.pcnt+=1
   if self.dtag.get(src)==self.ep:self.dcnt-=1
   self.dtag[src]=0;assert self.pcnt==len(self.park)and not(self.park&self.dist)
   if self.pcnt==self.G:self.we+=1;ops["wave_end_trigger"]+=1;return"wave-end-trigger"
   if self.dcnt and self.ecnt+self.pcnt+self.dcnt>=self.G:return self.fir("parked-trigger")
   return"type13-parked"
  fin=bool(g["payload"]>>95);cnt=bool((g["payload"]>>94)&1);assert cnt or fin
  if fin:
   assert src not in self.exh,"duplicate exhaustion";assert src not in self.park;self.exh.add(src);self.ecnt+=1
   if self.dtag.get(src)==self.ep:self.dcnt-=1
   self.dtag[src]=0
   if cnt:self.cyc+=1
  else:
   self.cyc+=1
   if src not in self.exh and src not in self.park and self.dtag.get(src)!=self.ep:
    self.dtag[src]=self.ep;self.dcnt+=1
  assert self.ecnt==len(self.exh)and self.dcnt==len(self.dist)and self.pcnt==len(self.park)
  if self.cyc>=self.thrsh:return self.fir("trigger-counted")
  if self.dcnt and(self.ecnt or self.pcnt)and self.ecnt+self.pcnt+self.dcnt>=self.G:
   return self.fir("parked-trigger"if self.pcnt and not self.ecnt else"tail-trigger")
  return"exhaustion-notice"if fin and not cnt else"counted"
_ec=TC();pw.wds["epoch-gen"]=0;_ert=RT(2,100,4,"epoch-gen",_ec,lambda:0);assert _ert.ep==1 and _ert.dcnt==0 and _ert.dist==set()
assert _ert.count(pp((1<<63)-1,0,8,0,0,16|(1<<94)))=="counted"and _ert.dcnt==1;assert _ert.count(pp((1<<63)-1,1,8,0,0,16|(1<<95)))=="tail-trigger"and _ert.ep==2 and _ert.dcnt==0
_ert.ep=(1<<64)-1;_ert.dtag={0:(1<<64)-1};_ert.dcnt=1;assert _ert.count(pp((1<<63)-1,1,8,0,0,32|(1<<94)))=="tail-trigger";assert _ert.ep==1 and _ert.dcnt==0 and all(t==0 for t in _ert.dtag.values())
_ert.exh=set();_ert.ecnt=0;assert _ert.count(pp((1<<63)-1,0,8,0,0,48|(1<<94)))=="counted"and _ert.dcnt==1;assert _ert.count(pp((1<<63)-1,1,8,0,0,48|(1<<95)))=="tail-trigger";S.append("epoch-first-cycle-post-wrap")
_pc=TC();pw.wds["park-gen"]=0;_prt=RT(4,100,4,"park-gen",_pc,lambda:0);_dm=lambda s,b:_prt.count(pp((1<<63)-1,s,8,0,0,b|(1<<94)));_t13=lambda s,w=0:_prt.count(pp((1<<63)-1,s,13,0,0,w))
assert _t13(0)=="type13-parked"and _t13(1)=="type13-parked"and _dm(3,16)=="counted"and(_prt.pcnt,_prt.dcnt,_prt.cyc)==(2,1,1)
assert _t13(2)=="parked-trigger"and(_prt.pcnt,_prt.dcnt,_prt.cyc)==(3,0,0)and _t13(2)=="type13-duplicate"and _dm(0,32)=="counted"and _prt.dcnt==0
assert _dm(3,32)=="parked-trigger"and _prt.pcnt==3 and _t13(3)=="wave-end-trigger"and _prt.we==1 and _prt.rel()=="released"and(_prt.pcnt,_prt.curwave)==(0,1);S.append("parked-trigger-refire-release")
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
 return{"occ":62,"order":o,"ack_total":W,"p_at_ack":G-1,"releases":2,"wave_end":2}
ajr=ackjoin();S.append("ack-before-type13-join");rt=RT(3,3,3,"root-control-gen",trigger,lambda:pw.wds["waves-completed-low"]);root_ring=Ring("admit-root",8,"root-admit")
class DP:
 def __init__(self,name,src,rt_,rng):
  self.ds=DS(name,src=src);self.rt=rt_;self.rng=rng;self.igen=f" insert:{name}";pw.wds[self.igen]=0;self.outbox=Outbox(name,self.igen)
  self.chan=mkchan(f" admit-prod:{name}","root-admit",rng,48,cap=PCAP,immediate=True);self.prod=OP(f" admit-prod:{name}",self.outbox,self.chan)
  self.grant_ring=Ring(f" grant:{name}",1,f" insert:{name}",ga=self.igen);self.reply_ring=Ring(f" reply:{name}",1,f" insert:{name}",ga=self.igen)
  self.bulk_ring=Ring(f" bulk:{name}",1,f" insert:{name}",ga=self.igen);self.grant_chan=mkchan("l1gd",f" insert:{name}",self.grant_ring,48,cap=PCAP,immediate=True)
  self.reply_chan=mkchan("l1rd",f" insert:{name}",self.reply_ring,48,cap=PCAP,immediate=True);self.bulk_chan=mkchan("l1d",f" insert:{name}",self.bulk_ring,24);self.sord=[];self.res=[];self.ign=[]
 def scan(self):
  while self.grant_ring.hready():
   _,recs,*_=consume(self.grant_ring);assert up(recs[0])["type"]==2;self.sord.append("grant")
  while self.reply_ring.hready():
   _,recs,*_=consume(self.reply_ring);assert up(recs[0])["type"]==3;self.sord.append("reply")
  if self.ds.st=="pending-unenqueued":
   r=self.ds.itry(self.outbox);self.sord.append("demand-"+r)
  ops["home_priority_check"]+=1
  if self.bulk_ring.hready():
   _,recs,*_=consume(self.bulk_ring);self.sord.append("bulk")
 def dlvr(self):
  while self.rng.hready():
   _,recs,*_=consume(self.rng)
   for r in recs:
    if up(r)["type"]in(8,13):self.res.append(self.rt.count(r))
    else:self.ign.append(up(r)["type"])
 def drv(self):
  for _ in range(64):
   self.scan()
   if self.outbox.items or self.chan.ret:self.prod.step()
   self.dlvr()
   if self.ds.st!="pending-unenqueued"and not self.outbox.items and not self.rng.hready():return
  raise AssertionError("demand path did not drain")
 def send(self,b,fin=False):
  n=len(self.res);assert self.ds.iset(b,fin=fin)=="pending";self.drv();assert len(self.res)==n+1;return self.res[-1]
tcnt=TC();pw.wds["tail-gen"]=0;tcomp=[0];tail_rt=RT(4,4,4,"tail-gen",tcnt,lambda:tcomp[0])
tail_ring=Ring("tail-root",8,"root-admit");tdp=[DP(f" tail{g}",g,tail_rt,tail_ring)for g in range(4)];assert tdp[0].send(16)=="counted"and tdp[1].send(16)=="counted"
assert tdp[2].send(16)=="counted"and tdp[3].send(16)=="trigger-counted";assert tail_rt.dcnt==0 and tail_rt.ecnt==0;tcomp[0]=1;assert tdp[0].send(16,fin=True)=="exhaustion-notice"
assert tdp[1].send(16,fin=True)=="exhaustion-notice";assert tdp[2].send(32)=="counted";assert tdp[3].send(32)=="tail-trigger"
assert tcnt.val()==2 and tail_rt.cyc==0 and tail_rt.dcnt==0 and tail_rt.ecnt==2;tcomp[0]=2;assert tdp[2].send(48)=="counted";assert tdp[3].send(48)=="tail-trigger";assert tcnt.val()==3
dup_rec=pp((1<<63)-1,0,8,0,0,16|(1<<95));tdp[0].chan.append(dup_rec)
try:tdp[0].dlvr();raise SystemExit
except AssertionError as e:assert"duplicate exhaustion"in str(e)
lcnt=TC();pw.wds["loss-gen"]=0;loss_rt=RT(2,10,4,"loss-gen",lcnt,lambda:0);loss_ring=Ring("loss-root",8,"root-admit");ldp=[DP(f" loss{g}",g,loss_rt,loss_ring)for g in range(2)]
assert ldp[1].send(16)=="counted";assert loss_rt.dcnt==1 and loss_rt.ecnt==0;assert ldp[0].ds.iset(16,fin=True)=="pending";ldp[0].scan();ldp[0].prod.step()
assert loss_ring.hready()and loss_rt.ecnt==0 and lcnt.val()==0;ldp[0].dlvr();assert ldp[0].res[-1]=="tail-trigger"and lcnt.val()==1;S.append("tail-half-exhausted");S.append("demand-loss-duplication")
_dupc=TC();pw.wds["dup-gen"]=0;_drt=RT(3,100,4,"dup-gen",_dupc,lambda:0);_dring=Ring("dup-root",8,"root-admit");_ddp=[DP(f" dup{g}",g,_drt,_dring)for g in range(3)]
assert _ddp[0].send(16)=="counted"and(_drt.cyc,_drt.dcnt)==(1,1);_ddp[0].chan.append(pp((1<<63)-1,0,8,0,0,16|(1<<94)));_ddp[0].dlvr();assert(_drt.cyc,_drt.dcnt)==(2,1)
assert _ddp[1].ds.iset(16)=="pending";_ddp[1].scan();_ddp[1].prod.step();assert _dring.hready()and(_drt.cyc,_drt.dcnt)==(2,1);_ddp[1].dlvr();assert(_drt.cyc,_drt.dcnt)==(3,2);S.append("duplicate-dropped-demand");acnt=TC();pw.wds["adv-gen"]=0;adv_rt=RT(4,4,4,"adv-gen",acnt,lambda:0)
adv_ring=Ring("adv-root",8,"root-admit");adp=[DP(f" adv{g}",g,adv_rt,adv_ring)for g in range(4)]
for g,b in((0,16),(1,16),(0,32),(1,32)):result=adp[g].send(b)
assert result=="trigger-counted"and acnt.val()==1;assert adp[0].send(32,fin=True)=="exhaustion-notice";assert adp[1].send(32,fin=True)=="exhaustion-notice"
assert adp[2].send(16)=="counted";assert adp[3].send(16)=="tail-trigger";assert acnt.val()==2;scnt=TC();pw.wds["sup-gen"]=0;scomp=[0]
sup_rt=RT(1,1,2,"sup-gen",scnt,lambda:scomp[0]);sup_ring=Ring("sup-root",8,"root-admit");sdp=DP("sup0",0,sup_rt,sup_ring)
def sup_check():
 pw.wds["sup-completed-low"]=scomp[0];ops["dmb_ish"]+=1;gen=pw.wds["sup-gen"];ops["park_gen_load_before_check"]+=1;psites.add("root-control")
 if scnt.read()!=scomp[0]:return"runnable"
 return pw.prk("sup-root-control","sup-gen",gen)
assert sup_check()=="parked";assert sdp.send(16)=="trigger-counted"and"sup-root-control"not in pw.pkd;assert sdp.send(32)=="trigger-counted";assert sdp.send(48)=="trigger-counted"
assert scnt.val()==3 and pw.wds["sup-gen"]==2;assert sup_check()=="runnable";S.append("gated-ldadd-suppression")
fin_counter=TC();pw.wds["fin-gen"]=0;fin_rt=RT(4,100,4,"fin-gen",fin_counter,lambda:0);fin_ring=Ring("fin-root",8,"root-admit");fdp=[DP(f" fin{g}",g,fin_rt,fin_ring)for g in range(4)];eof_events=[]
def make_eof(dp):
 er=Ring(f" eof:{dp.ds.src}",1,"rootreq");ec=mkchan(f" gen:{dp.ds.src}","rootreq",er,24)
 def eof():
  assert ec.publish(typ=2)=="published";_,_,typ,*_=consume(er);assert typ==2;eof_events.append((dp.ds.src,len(dp.res),fin_rt.ecnt))
 return eof
f0=fdp[0]
for i in range(5):assert f0.outbox.try_enq(pp(7,0,0,0,i,i),"admit")
assert f0.outbox.try_enq(pp((1<<63)-1,0,5,0,0,77),"stop");f0.grant_chan.append(pp(0,7,2,0,5,0));assert f0.ds.iset(30)=="pending";assert f0.ds.itry(f0.outbox)=="blocked";_refilled=[False]
def f0_step():
 f0.drv()
 if not _refilled[0]:
  _refilled[0]=True
  for i in range(5):assert f0.outbox.try_enq(pp(7,0,0,0,10+i,i),"admit")
  assert f0.outbox.try_enq(pp((1<<63)-1,0,5,0,0,78),"stop")
assert f0.ds.fdemand(f0.outbox,31,f0_step,make_eof(f0))=="eof";assert f0.sord[0]=="grant"and f0.sord.count("demand-blocked")>=2;assert f0.res[-1]=="counted";assert fin_rt.ecnt==1 and eof_events[-1][0]==0
f1=fdp[1];assert f1.send(48)=="counted";assert f1.ds.fdemand(f1.outbox,48,f1.drv,make_eof(f1))=="eof";assert f1.res[-1]=="exhaustion-notice"and fin_rt.ecnt==2
f2=fdp[2];assert f2.ds.st=="none"and f2.ds.last==0;assert f2.ds.fdemand(f2.outbox,20,f2.drv,make_eof(f2))=="eof";assert f2.res[-1]=="counted"and fin_rt.ecnt==3;f3=fdp[3];assert f3.ds.iset(16)=="pending"
assert f3.ds.wenq(f3.drv,interleave=f3.drv)=="enqueued";assert("park",pw.wds[f3.ds.gen]-1,"returned-immediately")in f3.ds.ev;assert f3.res[-1]=="tail-trigger"and fin_counter.val()==1
S.append("final-demand-branches");ctrl_chan=[];ctrl_ring=[];ack_chan=[];ack_ring=Ring("root-ack",Rr,"root-control",ga="root-control-gen");grc=[];grr=[];shard_chan=[];shard_ring=[]
src_=[];resp_ring=[];rtc=[];rtr=[];rqh=[];rsh=[];ack_state=[];shard_dirty=[]
for ri in range(Rr):
 pw.wds[f" rootreq{ri}-gen "]=0;pw.wds[f" rootresp{ri}-gen "]=0;pw.wds[f" rootctrl{ri}-gen "]=0;rr=Ring(f" ctrl{ri}",1,f" rootctrl{ri}",ga=f" rootctrl{ri}-gen ")
 ctrl_ring.append(rr);ctrl_chan.append(mkchan("root-control",f" rootctrl{ri}",rr,48,cap=PCAP,immediate=True))
 ack_chan.append(mkchan(f" rootresp{ri}","root-control",ack_ring,48,cap=PCAP,immediate=True));rr=Ring(f" genreq{ri}",1,f" rootreq{ri}",ga=f" rootreq{ri}-gen ")
 grr.append(rr);grc.append(mkchan("gen",f" rootreq{ri}",rr,24));bkts=[];dty=Dirty(bkts);shard_dirty.append(dty);shard_chan.append([]);shard_ring.append([])
 for si in range(Ss):
  rr=Ring(f" shard{ri}-{si}",1,f" shard{ri}-{si}");shard_ring[ri].append(rr);ch=mkchan(f" rootreq{ri}",f" shard{ri}-{si}",rr,24,dty=dty);shard_chan[ri].append(ch);bkts.append(ch)
 rr=Ring(f" resp{ri}",Ss,f" rootresp{ri}",ga=f" rootresp{ri}-gen ");resp_ring.append(rr);src_.append([])
 for si in range(Ss):
  src_[ri].append(mkchan(f" shard{ri}-{si}",f" rootresp{ri}",rr,24))
 rr=Ring(f" return{ri}",1,"genresp");rtr.append(rr);rtc.append(mkchan(f" rootresp{ri}","genresp",rr,24));rqh.append(LQ(f" req{ri}",f" rootreq{ri}-gen "));rsh.append(LQ(f" resp{ri}",f" rootresp{ri}-gen "));ack_state.append(None)
rev=[]
def rccp():
 pw.wds["waves-completed-low"]=rc["completed"]%M64;ops["waves_completed_low_store"]+=1;ops["dmb_ish"]+=1;gen=pw.wds["root-control-gen"];ops["park_gen_load_before_check"]+=1;psites.add("root-control")
 if rc["stop"]or rc["term"]or ack_ring.hready()or trigger.read()!=rc["completed"]:
  return"runnable"
 r=pw.prk("root-control","root-control-gen",gen)
 if r=="parked":pw.parked_sites.add("root-control")
 return r
def rcs():
 if rc["stop"]or rc["term"]:return None
 if rc["active"]is not None or trigger.read()==rc["completed"]:
  return None
 rc["active"]=rc["completed"]+1;rc["ack_count"]=0;rc["cursor"]=0;return rc["active"]
def rcb():
 while rc["cursor"]<Rr:
  ri=rc["cursor"];ch=ctrl_chan[ri]
  if ch.ret:result=ch.resm()[0]
  else:result=ch.append(pp(ri,(1<<63)-1,9,0,0,rc["active"]))
  if result=="parked":return"parked"
  rc["cursor"]+=1
 return"broadcast-done"
def rcca():
 while ack_ring.hready():
  _,recs,*_=consume(ack_ring);seq=up(recs[0])["payload"]
  if seq==rc["active"]:
   rc["ack_count"]+=1
   if rc["ack_count"]==Rr:
    rc["completed"]=rc["active"];rc["active"]=None;pw.wds["waves-completed-low"]=rc["completed"]%M64;return"wave-complete"
  else:
   rc["stale_acks"]+=1
 return"waiting-acks"
def ccons(ri):
 def enqueue_handoffs(chan,recs,typ,flags,w1,w2,pay):
  g=up(recs[0]);assert g["type"]==9 and g["src"]==(1<<63)-1;rsh[ri].enq(("stall",g["payload"]));rqh[ri].enq(("stall",g["payload"]))
 consume(ctrl_ring[ri],process=enqueue_handoffs)
def rhandoff(ri):
 kind,seq=rsh[ri].deq();assert kind=="stall";ack_state[ri]={"seq":seq,"count":0,"target":Ss,"stale":0}
def scons(ri,si):
 while shard_ring[ri][si].hready():
  _,recs,typ,flags,w1,_=consume(shard_ring[ri][si])
  if typ==0:
   for r in recs:
    result=src_[ri][si].append(rec(tags([r])[0]+500))
    if result=="parked":
     rcons(ri);assert src_[ri][si].resm()[0]in("appended","published")
  elif typ==3 and flags&1:
   src_[ri][si].flush();result=src_[ri][si].publish(typ=3,flags=2,word1=w1)
   if result=="parked":
    rcons(ri);assert src_[ri][si].resm()[0]=="published"
  else:
   raise AssertionError((typ,flags))
def rcons(ri):
 while resp_ring[ri].hready():
  _,recs,typ,flags,w1,_=consume(resp_ring[ri])
  if typ==0:
   rev.append((ri,"data",tags(recs)))
   for r in recs:
    result=rtc[ri].append(r)
    if result=="parked":
     grcons(ri);assert rtc[ri].resm()[0]in("appended","published")
  elif typ==3 and flags&2:
   st=ack_state[ri]
   if st is not None and w1==st["seq"]:
    st["count"]+=1;rev.append((ri,"ack",w1,st["count"]))
    if st["count"]==st["target"]:
     if rtc[ri].cur:ops["stall_flush_scan_exam"]+=1;ops["stall_flush_scan_cost"]+=6
     rtc[ri].flush();assert ack_chan[ri].append(pp((1<<63)-1,ri,10,0,0,st["seq"]))=="published";ack_state[ri]=None;rev.append((ri,"root-ack",w1))
   else:
    rev.append((ri,"stale-ack",w1))
  else:
   raise AssertionError((typ,flags))
def grcons(ri):
 got=[]
 while rtr[ri].hready():
  _,recs,*_=consume(rtr[ri]);got+=tags(recs)
 return got
def rstall(ri):
 kind,seq=rqh[ri].deq();assert kind=="stall";snapshot=grr[ri].tl;ops["snapshot_tail_acquire_load"]+=1
 while grr[ri].hd<snapshot:
  _,recs,*_=consume(grr[ri])
  for r in recs:
   si=tags([r])[0]%Ss;result=shard_chan[ri][si].append(r)
   if result=="parked":
    scons(ri,si);assert shard_chan[ri][si].resm()[0]in("appended","published")
 for ch in list(shard_dirty[ri].bkts):
  if ch.dl:
   ops["stall_flush_scan_exam"]+=1;ops["stall_flush_scan_cost"]+=6;ch.flush()
 for si in range(Ss):
  result=shard_chan[ri][si].publish(typ=3,flags=1,word1=seq)
  if result=="parked":
   scons(ri,si);assert shard_chan[ri][si].resm()[0]=="published"
 return seq
for i in range(16):
 shard_chan[0][0].append(rec(11000+i))
assert shard_chan[0][0].outst()==2;assert shard_chan[0][0].append(rec(11100),resume_pos=11100)=="parked";assert shard_chan[0][0].ret;grc[0].append(rec(11200));grc[0].append(rec(11201))
grc[0].flush();shard_chan[0][1].append(rec(11301));src_[0][1].append(rec(11401));grc[1].append(rec(12000));grc[1].append(rec(12001));grc[1].flush();src_[1][1].append(rec(12101));main_dp=[DP(f" main{g}",g,rt,root_ring)for g in range(3)]
for g in range(3):main_dp[g].send(16)
assert trigger.read()==1 and rt.cyc==0;assert rcs()==1;assert rcb()=="broadcast-done";assert[c.snext for c in ctrl_chan]==[1,1]
for g in range(6):main_dp[g%3].send(32+16*(g//3))
assert trigger.read()==3 and rc["active"]==1;assert rcs()is None;assert[c.snext for c in ctrl_chan]==[1,1]
for ri in range(Rr):
 ccons(ri);rhandoff(ri)
assert len(rqh[0].items)==1;assert shard_chan[0][0].ret;scons(0,0);rcons(0);assert"rootreq0"not in pw.pkd;assert shard_chan[0][0].resm()==("appended",11100);shard_chan[0][0].append(rec(11101));assert rstall(0)==1
for si in range(Ss):scons(0,si)
rcons(0);assert ack_state[0]is None;assert rcca()=="waiting-acks";assert rc["active"]==1 and rc["ack_count"]==1;assert[c.snext for c in ctrl_chan]==[1,1];assert rstall(1)==1
for si in range(Ss):scons(1,si)
rcons(1);assert rcca()=="wave-complete";assert rc["completed"]==1 and rc["active"]is None;returned0=grcons(0);returned1=grcons(1)
assert 11600 in returned0 and 11401 in returned0;assert 12101 in returned1;pub0=ops["chunk_publish"];assert rcs()==2;assert rcb()=="broadcast-done"
for ri in range(Rr):
 ccons(ri);rhandoff(ri);assert rstall(ri)==2
 for si in range(Ss):scons(ri,si)
 rcons(ri)
assert rcca()=="wave-complete";assert rc["completed"]==2;assert ops["chunk_publish"]-pub0==12;assert rcs()==3;assert rcb()=="broadcast-done"
for ri in range(Rr):
 ccons(ri);rhandoff(ri);assert rstall(ri)==3
 for si in range(Ss):scons(ri,si)
 rcons(ri)
assert rcca()=="wave-complete";assert rc["completed"]==3 and trigger.read()==3;src_[0][0].publish(typ=3,flags=2,word1=1);rcons(0);assert(0,"stale-ack",1)in rev;ack_chan[0].append(pp((1<<63)-1,0,10,0,0,1))
assert rcca()=="waiting-acks";assert rc["stale_acks"]==1 and rc["active"]is None;assert rccp()=="parked"and"root-control"in pw.pkd
for g in range(3):main_dp[g].send(64)
assert trigger.read()==4 and"root-control"not in pw.pkd;assert rccp()=="runnable";rc["completed"]=4;pw.wds["waves-completed-low"]=4;S.append("root-control-park-episode")
S.append("stall-serialised-triggers");S.append("stall-while-credit-parked");bc_rings=[Ring(f" bc{ri}",1,f" bc-cons{ri}")for ri in range(2)]
bc_chans=[mkchan("root-control",f" bc-cons{ri}",bc_rings[ri],48,cap=PCAP,immediate=True)for ri in range(2)]
for tag in(900,901):
 bc_chans[1].append(pp(1,(1<<63)-1,9,0,0,tag))
cur={"root":0};ictr=[0]
def bcstep(seq):
 while cur["root"]<2:
  ri=cur["root"];ch=bc_chans[ri]
  if ch.ret:result=ch.resm()[0]
  else:result=ch.append(pp(ri,(1<<63)-1,9,0,0,seq))
  if result=="parked":return"parked"
  cur["root"]+=1
 return"done"
assert bcstep(7)=="parked";assert cur["root"]==1;ictr[0]+=1;_,recs,*_=consume(bc_rings[1]);assert up(recs[0])["payload"]==900;assert bcstep(7)=="done";seqs=[]
while bc_rings[1].hready():
 _,recs,*_=consume(bc_rings[1]);seqs.append(up(recs[0])["payload"])
assert seqs==[901,7]and ictr[0]==1;S.append("root-broadcast-cursor-park")
for flag,typ in(("stop",6),("term",7)):
 rings=[Ring(f" ab-{flag}{i}",1,f" ab-cons{i}")for i in range(3)];chans=[mkchan("root-control",f" ab-cons{i}",rings[i],48,cap=PCAP,immediate=True)for i in range(3)];st={"cursor":0,"active":9,"pending":2,flag:False}
 def bstep():
  while st["cursor"]<3:
   if st[flag]:
    st["active"]=None;st["pending"]=0
    for ch in chans:
     ch.append(pp(0,(1<<63)-1,typ,0,0,4242))
    return"abandoned"
   ri=st["cursor"];chans[ri].append(pp(ri,(1<<63)-1,9,0,0,9));st["cursor"]+=1
   if ri==0:return"sent-root0"
  return"done"
 assert bstep()=="sent-root0";st[flag]=True;pw.bump("root-control-gen");assert bstep()=="abandoned";assert st["active"]is None and st["pending"]==0;got=[]
 for rng in rings:
  types=[]
  while rng.hready():
   _,recs,*_=consume(rng);types.append(up(recs[0])["type"])
  got.append(types)
 assert got==[[9,typ],[typ],[typ]],(flag,got)
ab_rings=[Ring(f" ab-shard{i}",1,f" ab-shard{i}")for i in range(2)];ab_chans=[mkchan("rootreq-ab",f" ab-shard{i}",ab_rings[i],24)for i in range(2)];ab_chans[0].publish(typ=3,flags=1,word1=9)
for ch in ab_chans:ch.publish(typ=3,flags=4,word1=0)
shf=[]
for rng in ab_rings:
 flags=[]
 while rng.hready():
  _,_,typ,fl,*_=consume(rng);flags.append(fl)
 shf.append(flags)
assert shf==[[1,4],[4]],shf;S.append("stop-term-abandonment")
class Agg:
 def __init__(self,expected):self.expected,self.total,self.sent=expected,0,False
 def add(self,r):
  g=up(r);assert g["type"]==4;self.total+=g["payload"];assert self.total<=self.expected
  if self.total==self.expected and not self.sent:
   self.sent=True;return pp((1<<63)-1,0,4,0,0,self.total)
  return None
l1a,l1b,root_agg=Agg(2),Agg(3),Agg(5);assert l1a.add(pp((1<<63)-1,1,4,0,0,1))is None;agg_a=l1a.add(pp((1<<63)-1,2,4,0,0,1));agg_b=None
for leaf in range(3):
 agg_b=l1b.add(pp((1<<63)-1,leaf,4,0,0,1))or agg_b
assert up(agg_a)["payload"]==2;assert up(agg_b)["payload"]==3;assert root_agg.add(agg_a)is None;assert up(root_agg.add(agg_b))["payload"]==5
class Dedup:
 def __init__(self):self.seen=False
 def offer(self,r):
  assert up(r)["type"]==5
  if self.seen:return None
  self.seen=True;return r
agg_stop,root_stop=Dedup(),Dedup();stop1=pp((1<<63)-1,10,5,0,0,4242);stop2=pp((1<<63)-1,11,5,0,0,4343);assert agg_stop.offer(stop1)==stop1 and agg_stop.offer(stop2)is None
assert root_stop.offer(stop1)==stop1 and root_stop.offer(stop1)is None;pw.wds["root-control"]=0;term_flag={"set":False};assert pc("root-control","root-control",lambda:term_flag["set"],site="term")=="parked";term_flag["set"]=True;pw.bump("root-control")
assert"root-control"not in pw.pkd and term_flag["set"];cs=Ring("combshard",1,"shard");comb_shard=mkchan("combroot","shard",cs,24);comb_shard.append(rec(12000));comb_shard.flush();comb_shard.publish(typ=3,flags=4);shard_stop=False
while cs.hready():
 _,_,typ,flags,*_=consume(cs)
 if typ==3 and flags==4:shard_stop=True
assert shard_stop;comb_shard.publish(typ=3,flags=8);_,_,typ,flags,*_=consume(cs);assert(typ,flags)==(3,8);S.append("done-stop-term-delivery")
agg_ring,home_ring=Ring("aggin",2,"agg"),Ring("homein",1,"home");src1=mkchan("src1","agg",agg_ring,24);src2=mkchan("src2","agg",agg_ring,24);agg_out=mkchan("agg","home",home_ring,24)
for src,tag in((src1,10000),(src2,10001)):
 src.append(rec(tag));src.flush();src.publish(typ=2)
eofs=0
while agg_ring.hready():
 _,recs,typ,*_=consume(agg_ring)
 if typ==2:eofs+=1
 else:
  for r in recs:agg_out.append(r)
assert eofs==2;agg_out.flush();agg_out.publish(typ=2);got,home_eof=[],0
while home_ring.hready():
 _,recs,typ,*_=consume(home_ring);got+=tags(recs);home_eof+=1 if typ==2 else 0
assert got==[10000,10001]and home_eof==1;regen.append(rec(13100));_,recs,*_=consume(regen_ring);assert tags(recs)==[13100];stop_word,processed={"v":0},[]
for ct in range(4):
 ops["stop_poll"]+=1
 if stop_word["v"]:break
 processed.append(ct)
 if ct==1:stop_word["v"]=1
assert processed==[0,1];S.append("cap-drain-eof-stop-poll");pw.wds["window-space"]=0;slot={"arrival":0,"target":3};demand={"block":-1,"count":0}
def wf_demand(block):
 if demand["block"]==block:return"deduped"
 demand["block"]=block;demand["count"]+=1;return"demanded"
assert wf_demand(16)=="demanded"and wf_demand(16)=="deduped";wgen=pw.wds["window-space"];ops["park_gen_load_before_check"]+=1;psites.add("window-space");_wf_ring=Ring("wf-gen",2,"rootreq");_wf_bkts=[];_wf_dty=Dirty(_wf_bkts)
for _i in range(2):
 _ch=mkchan("gen-wf",f" rootreq-wf{_i}",_wf_ring,24,dty=_wf_dty);_wf_bkts.append(_ch);_ch.append(rec(15000+_i))
_wf_before=ops["window_flush_scan_exam"]
for ch in list(_wf_dty.bkts):
 if ch.dl:ops["window_flush_scan_exam"]+=1;ops["window_flush_scan_cost"]+=6;ch.flush()
assert ops["window_flush_scan_exam"]-_wf_before==2 and ops["window_flush_scan_cost"]==6*ops["window_flush_scan_exam"]
assert pw.prk("issue","window-space",wgen)=="parked";assert pc("assembly","arrival:slot",lambda:slot["arrival"]>=slot["target"],site="assembly-arrival")=="parked"
for _ in range(3):
 slot["arrival"]+=1;ops["arrival_immediate_recheck"]+=1
pw.bump("arrival:slot");assert"assembly"not in pw.pkd;assert slot["arrival"]==slot["target"];slot["arrival"]=0;pw.bump("window-space");assert"issue"not in pw.pkd and slot["arrival"]==0
assert wf_demand(17)=="demanded"and demand["count"]==2;S.append("window-demand-reset");rand_ring=Ring("rand",3,"rc");rchans=[mkchan(f" rp{k}","rc",rand_ring,24)for k in range(3)]
expected={k:[]for k in range(3)};got_r={k:[]for k in range(3)};pend=[(k,20000+k*1000+i)for k in range(3)for i in range(40)];rnd.shuffle(pend)
for k,tag in pend:expected[k].append(tag)
def drain_some(prob=1.0):
 while rand_ring.hready()and rnd.random()<prob:
  got,recs,*_=consume(rand_ring);got_r[rchans.index(got)]+=tags(recs)
for k,tag in pend:
 ch=rchans[k]
 if ch.append(rec(tag),resume_pos=tag)=="parked":
  drain_some(0);got,recs,*_=consume(rand_ring);got_r[rchans.index(got)]+=tags(recs);assert ch.resm()[0]in("appended","published")
 drain_some(0.5)
for ch in rchans:
 while ch.cur:
  if ch.flush()=="parked":
   got,recs,*_=consume(rand_ring);got_r[rchans.index(got)]+=tags(recs);assert ch.resm()[0]in("appended","published")
drain_some(1.0);assert got_r==expected;S.append("seeded-interleave")
def _assembly_broadcast():
 assert struct.pack("<H",1024)!=struct.pack("<H",1023);adm_ring=[None]*2;adm_hd=adm_tl=0;svc_ring=[None]*2;svc_hd=svc_tl=0;ev=[];asm_slots=[bytearray(192)for _ in range(2)]
 for _i,_s in enumerate(asm_slots):struct.pack_into("<H",_s,60,_i+1)
 asm_head=0;asm_free=2;ret_ring=[None]*2;ret_hd=ret_tl=0;gen_leaf=7;adm_rings=[];adm_cons={"ring":None,"chan":None,"par":0,"cursor":0,"count":0,"seq":0}
 for w in("adm-space","adm-nonempty","svc-nonempty","mailbox-arrival"):pw.wds[w]=0
 def _occ(h,t):return(t-h)%M64
 def abort(m):raise RuntimeError("fail-stop abort: "+m)
 def eabort(fn,snap):
  before=snap()
  try:fn()
  except RuntimeError as e:assert"fail-stop abort"in str(e)
  else:raise AssertionError("expected fail-stop abort")
  assert snap()==before
 def adm_sched():
  nonlocal adm_tl
  if"adm-cons"in pw.pkd:return"parked"
  while True:
   if adm_cons["ring"]is None:
    ready=[r for r in adm_rings if r.hready()]
    if not ready:return"idle"
    ring=ready[0];cid,seq,bufptr=ring.pek();chan=by_id[(id(ring),cid)];assert seq==chan.eseq;par,rem=divmod(bufptr-chan.bbase,64+chan.cap*48);assert rem==0 and par in(0,1);hw=HEADER.unpack_from(chan.bufs[par],0);cnt=(hw[0]>>32)&0x7FF
    assert hw[0]&0xFFFFFFFF==seq and 1<=cnt<=chan.cap;adm_cons.update(ring=ring,chan=chan,par=par,cursor=0,count=cnt,seq=seq)
   chan=adm_cons["chan"];ring=adm_cons["ring"]
   while adm_cons["cursor"]<adm_cons["count"]:
    if _occ(adm_hd,adm_tl)>=2:
     mb0=chan.mb_val();cur0=adm_cons["cursor"];r=pc("adm-cons","adm-space",lambda:_occ(adm_hd,adm_tl)<2,site="admission-space");assert chan.mb_val()==mb0 and adm_cons["cursor"]==cur0
     if r=="parked":return"parked"
     continue
    off=64+adm_cons["cursor"]*48;rec=bytes(chan.bufs[adm_cons["par"]][off:off+48]);assert adm_ring[adm_tl%2]is None;adm_ring[adm_tl%2]=rec;adm_tl=(adm_tl+1)%M64;adm_cons["cursor"]+=1;pw.bump("adm-nonempty");ops["adm_enqueue"]+=1
   seq=adm_cons["seq"];pg(chan.key,seq,"receiver","park_allowance",8)
   for cmp_,amt in(("slot_load_compare",3),("entry_loads",2),("descriptor_seq_compare",4),("header_extract",3),("credit_return",4),("wake_producer",16),("seq_advance",2),("slot_reset_head",3),("loop_slack",3)):
    pg(chan.key,seq,"receiver",cmp_,amt)
   pg(chan.key,seq,"other","polling",4);pg(chan.key,seq,"other","ordering_recheck",6);chan.eseq+=1;chan._mb_store(chan.mb_val()+1);ops["credit_return"]+=1;ops["chunk_consume"]+=1
   ops["records_delivered"]+=adm_cons["count"];pw.wk(chan.mb);ring.rhead();chan._rdesc_store();adm_cons.update(ring=None,chan=None,cursor=0,count=0)
 def drain():
  nonlocal asm_head,asm_free,ret_hd
  while ret_hd!=ret_tl:
   i,gen=ret_ring[ret_hd%2];slot=asm_slots[i];assert i<2 and slot[13]==2 and struct.unpack_from("<H",slot,14)[0]==gen,"bad return entry"
   slot[12]=0;slot[13]=0;struct.pack_into("<H",slot,60,asm_head);asm_head=i;asm_free+=1;ret_ring[ret_hd%2]=None;ret_hd=(ret_hd+1)%M64;ops["asm_free"]+=1;ev.append("asm-free")
 def gnext():
  nonlocal adm_hd,asm_head,asm_free
  drain()
  if not(_occ(adm_hd,adm_tl)>0 and asm_free>0):
   return pc("adm-thread","adm-nonempty",lambda:_occ(adm_hd,adm_tl)>0 and asm_free>0,site="admission-nonempty")
  g=up(adm_ring[adm_hd%2]);assert g["type"]==0 and g["dest"]==gen_leaf;i=asm_head;slot=asm_slots[i];assert i<2 and slot[13]==0;asm_head=struct.unpack_from("<H",slot,60)[0];asm_free-=1;assert(asm_free==0)==(asm_head==2)
  gen=(struct.unpack_from("<H",slot,14)[0]+1)%(1<<16);struct.pack_into("<QI",slot,0,g["src"],g["tag"]);slot[12]=0;slot[13]=1;struct.pack_into("<H",slot,14,gen)
  slot[16:31]=g["payload"].to_bytes(15,"little");slot[31]=0;slot[32:64]=bytes(32);slot[64:]=bytes(128);adm_ring[adm_hd%2]=None;adm_hd=(adm_hd+1)%M64;pw.bump("adm-space");ops["asm_reserve"]+=1;ev.append("grant")
  return pp(g["src"],gen_leaf,2,0,g["tag"],i|(gen<<10))
 def apart(r):
  nonlocal svc_tl;g=up(r);i=(g["payload"]>>108)&1023;gen=(g["payload"]>>118)&0xFFFF
  if g["type"]!=1 or g["dest"]!=gen_leaf or g["part"]>1 or g["payload"]>>(193+g["part"])or i>=2:
   ops["asm_stale_abort"]+=1;abort("invalid part")
  slot=asm_slots[i]
  if slot[13]!=1 or struct.unpack_from("<H",slot,14)[0]!=gen or struct.unpack_from("<Q",slot,0)[0]!=g["src"]or struct.unpack_from("<I",slot,8)[0]!=g["tag"]or(slot[12]>>g["part"])&1:
   ops["asm_stale_abort"]+=1;abort("stale/duplicate part")
  slot[64+g["part"]*48:112+g["part"]*48]=r;slot[32+g["part"]*14:46+g["part"]*14]=(g["payload"]&((1<<108)-1)).to_bytes(14,"little");slot[12]|=1<<g["part"];ops["asm_part_lookup"]+=1
  if slot[12]==3:
   assert _occ(svc_hd,svc_tl)<2 and svc_ring[svc_tl%2]is None;slot[13]=2;cp=bytearray(slot);struct.pack_into("<H",cp,60,i);svc_ring[svc_tl%2]=bytes(cp);svc_tl=(svc_tl+1)%M64;pw.bump("svc-nonempty")
  return"accepted"
 mailbox={"slots":[bytearray(128)for _ in range(3)],"arrival":0,"expect_word":0}
 def mb_count():return mailbox["arrival"]&0xFF
 def mb_mask():return(mailbox["arrival"]>>8)&7
 def mb_snap():return([bytes(x)for x in mailbox["slots"]],mailbox["arrival"],mailbox["expect_word"])
 def mb_expect(gen,side,off):
  assert gen<(1<<20)and side<2 and off<(1<<20);mailbox["expect_word"]=gen|(side<<20)|(off<<21)|(1<<41);ev.append("expect-stored")
 def mb_consume(resp):
  assert len(resp)==104;tag=struct.unpack_from("<Q",resp,96)[0];ew=mailbox["expect_word"];got=(tag&0xFFFFF,(tag>>20)&31,(tag>>25)&3,(tag>>27)&1,(tag>>28)&0xFFFFF,(tag>>48)&1);exp=(ew&0xFFFFF,(ew>>20)&1,(ew>>21)&0xFFFFF)
  if not(ew>>41)&1 or ew>>42 or got!=(exp[0],16,got[2],exp[1],exp[2],1)or got[2]>2 or tag>>49 or(mb_mask()>>got[2])&1:
   ops["mailbox_abort"]+=1;abort("invalid/duplicate mailbox response")
  d=got[2];mailbox["slots"][d][:104]=resp;mailbox["slots"][d][104:]=bytes(24);mailbox["arrival"]=(mb_count()+1)|((mb_mask()|(1<<d))<<8);assert pw.wds["mailbox-arrival"]!=mailbox["arrival"]
  pw.wds["mailbox-arrival"]=mailbox["arrival"];pw.wk("mailbox-arrival");return"stored"
 svc_calls=[0];cand_expect=[None]
 def rgp(lid):return(lid*0x9E3779B97F4A7C15+12345)&((1<<216)-1)
 def rgu(lid):return((lid*0xC2B2AE3D27D4EB4F+6789)>>17)&((1<<165)-1)
 rqb=[(r,mkchan("svc",f"shard{d}",r,24,cap=PCAP,immediate=True))for d,r in enumerate(Ring(f"regen-req{d}",1,f"shard{d}")for d in range(3))]
 rsb=[(r,mkchan(f"shard{d}","mailbox-cons",r,104,cap=PCAP,immediate=True))for d,r in enumerate(Ring(f"regen-resp{d}",1,"mailbox-cons")for d in range(3))]
 def assemble(prefix,upper,side,offset,label):
  assert mailbox["arrival"]==0 and mailbox["expect_word"]==0 and pw.wds["mailbox-arrival"]==0;assert all(r.tl-r.hd==0 for r,_ in rqb+rsb)
  mb_expect(gen_leaf,side,offset);assert mailbox["expect_word"]==gen_leaf|(side<<20)|(offset<<21)|(1<<41);ev.append(label+"-expect")
  for d in range(3):
   digit=(prefix>>(72*d))&((1<<85)-1);table=d+(3 if side else 0);assert table<6;w1=(digit>>64)|(table<<21)|(gen_leaf<<24)|(16<<44)|(d<<49)|(side<<51)|(1<<52)
   assert rqb[d][1].append(struct.pack("<QQQ",digit&((1<<64)-1),w1,offset))=="published"
  ev.append(label+"-issue-all");assert all(r.tl-r.hd==1 for r,_ in rqb)and mailbox["arrival"]==0;assert pc("svc","mailbox-arrival",lambda:mb_count()>=3,site="regen-service-mailbox")=="parked"
  assert pw.wtrs["mailbox-arrival"]=="svc";ev.append(label+"-parked")
  def shard(c,recs,t,f,h1,h2,p):
   w0,w1,w2=struct.unpack("<QQQ",recs[0]);d=(w1>>49)&3;assert(w1>>52)&1 and(w1>>44)&31==16 and(w1>>21)&7==d+(3 if side else 0)and d<3;assert((w1>>51)&1)==side and(w2&0xFFFFF)==offset and w2>>20==0
   dig=w0|((w1&0x1FFFFF)<<64);assert dig==(prefix>>(72*d))&((1<<85)-1);tag=((w1>>24)&0xFFFFF)|(((w1>>44)&31)<<20)|(d<<25)|(((w1>>51)&1)<<27)|((w2&0xFFFFF)<<28)|(1<<48);uchunk=(upper>>(55*d))&((1<<55)-1)
   assert rsb[d][1].append(dig.to_bytes(48,"little")+(dig^uchunk^0xA5A5).to_bytes(48,"little")+struct.pack("<Q",tag))=="published"
  for _r,_ in rqb:consume(_r,process=shard)
  order=[(2,0,1),(1,2,0),(0,2,1),(2,1,0)][svc_calls[0]%4];svc_calls[0]+=1;assert list(order)!=sorted(order)
  for k,d in enumerate(order):
   consume(rsb[d][0],process=lambda c,recs,t,f,h1,h2,p:mb_consume(recs[0]));exp_mask=sum(1<<x for x in order[:k+1]);assert mailbox["arrival"]==(k+1)|(exp_mask<<8)==pw.wds["mailbox-arrival"],(order,k,mailbox["arrival"])
   assert"svc"not in pw.pkd
   if k<2:assert pc("svc","mailbox-arrival",lambda:mb_count()>=3,site="regen-service-mailbox")=="parked"
  assert mb_count()==3 and mb_mask()==7 and mailbox["arrival"]==1795;assembled=0;upper_out=0
  for d in range(3):
   dig=int.from_bytes(mailbox["slots"][d][:48],"little");uchunk=int.from_bytes(mailbox["slots"][d][48:96],"little")^dig^0xA5A5;assert uchunk<1<<55;assembled|=dig<<(72*d);upper_out|=uchunk<<(55*d)
  assert assembled==prefix and upper_out==upper;ops["mailbox_read"]+=3;ev.append(label+"-assembled");return assembled,upper_out
 def svc_step(reply_chan):
  nonlocal svc_hd,ret_tl
  if _occ(svc_hd,svc_tl)==0:return pc("svc","svc-nonempty",lambda:_occ(svc_hd,svc_tl)>0,site="regen-service-mailbox")
  start=len(ev);cp=bytearray(svc_ring[svc_hd%2]);i=struct.unpack_from("<H",cp,60)[0];gen=struct.unpack_from("<H",cp,14)[0];assert asm_slots[i][13]==2 and struct.unpack_from("<H",asm_slots[i],14)[0]==gen
  cp[13]=3;svc_ring[svc_hd%2]=bytes(cp);lid=int.from_bytes(cp[16:31],"little");side=lid&1;offset=(lid>>99)&0xFFFFF;assert cp[45]<16 and cp[59]<16 and cp[62:64]==bytes(2)and cp[12]==3 and cp[160:]==bytes(32)
  cand=int.from_bytes(cp[32:46],"little")|(int.from_bytes(cp[46:60],"little")<<108);assembled,sup_=assemble(rgp(lid),rgu(lid),side,offset,"stored")
  cp[160:192]=sup_.to_bytes(32,"little");svc_ring[svc_hd%2]=bytes(cp);ev.append("scratch-stored");assert int.from_bytes(svc_ring[svc_hd%2][160:192],"little")==sup_;prefix_match=assembled==cand
  if not prefix_match:match=0
  else:
   p0=up(bytes(cp[64:112]))["payload"];p1=up(bytes(cp[112:160]))["payload"];assert p0>>193==0 and p1>>194==0;cand_id=((p0>>134)&((1<<59)-1))|(((p1>>134)&((1<<60)-1))<<59);ops["alias_full_compare"]+=1
   cside=cand_id&1;coffset=(cand_id>>99)&0xFFFFF;cand_expect[0]=(cside,coffset);assert mb_count()==3 and mb_mask()==7 and(mailbox["expect_word"]>>41)&1;mailbox["arrival"]=0;pw.wds["mailbox-arrival"]=0;ev.append("cand-reset-arrival")
   assert mailbox["arrival"]==0 and(mailbox["expect_word"]>>41)&1,"reset order";mailbox["expect_word"]=0;ev.append("cand-reset-expect");assert mailbox["expect_word"]==0
   scratch=bytes(svc_ring[svc_hd%2][160:192]);assert scratch==sup_.to_bytes(32,"little");cand_prefix,cand_upper=assemble(cand,rgu(cand_id),cside,coffset,"cand");assert cand_prefix==cand
   assert bytes(svc_ring[svc_hd%2][160:192])==scratch;ev.append("scratch-preserved");match=int(cand_upper==int.from_bytes(scratch,"little"))
  reply=pp(struct.unpack_from("<Q",cp,0)[0],gen_leaf,3,0,struct.unpack_from("<I",cp,8)[0],match);assert reply_chan.append(reply)=="published";ev.append("reply-appended");assert mb_count()==3 and(mailbox["expect_word"]>>41)&1
  mailbox["arrival"]=0;pw.wds["mailbox-arrival"]=0;ev.append("mailbox-reset");assert mailbox["arrival"]==0 and(mailbox["expect_word"]>>41)&1;mailbox["expect_word"]=0;ev.append("expect-cleared");assert mailbox["expect_word"]==0
  svc_ring[svc_hd%2]=None;svc_hd=(svc_hd+1)%M64;ev.append("svc-dequeue");assert _occ(ret_hd,ret_tl)<2 and ret_ring[ret_tl%2]is None;ret_ring[ret_tl%2]=(i,gen);ret_tl=(ret_tl+1)%M64;ev.append("return-enqueued")
  pw.bump("adm-nonempty");ops["asm_return"]+=1;seq=ev[start:];want=["stored-expect","stored-issue-all","stored-parked","stored-assembled","scratch-stored"]
  if prefix_match:want+=["cand-reset-arrival","cand-reset-expect","cand-expect","cand-issue-all","cand-parked","cand-assembled","scratch-preserved"]
  want+=["reply-appended","mailbox-reset","expect-cleared","svc-dequeue","return-enqueued"];assert[seq.index(x)for x in want]==sorted(seq.index(x)for x in want),(want,seq);return reply,i,gen,match
 def mkhome(addr):
  pw.wds[f" home{addr}-gen"]=0;h={"addr":addr,"pend":[bytearray(64)for _ in range(2)],"bump":0,"head":2,"seq":0,"results":[],"admit_out":Outbox(f"adm{addr}",f" home{addr}-gen"),"part_out":Outbox(f"part{addr}",f" home{addr}-gen")}
  for kind,prod,cons in(("admit",f"adm-prod{addr}","adm-cons"),("part",f"part-prod{addr}","part-cons")):
   r=Ring(f"{kind}{addr}",1,cons);h[kind+"_chan"]=mkchan(prod,cons,r,48,cap=PCAP,immediate=True);h[kind+"_ring"]=r;h[kind+"_op"]=OP(prod,h[kind+"_out"],h[kind+"_chan"])
  adm_rings.append(h["admit_ring"])
  for kind,prod in(("grant","adm-thread"),("reply","svc")):
   r=Ring(f"{kind}{addr}",1,f"home{addr}");h[kind+"_chan"]=mkchan(prod,f"home{addr}",r,48,cap=PCAP,immediate=True);h[kind+"_ring"]=r
  return h
 home_a,home_b=mkhome(1001),mkhome(2002)
 def home_alloc(h,prefix,lid,side,resume,cand=None):
  if h["head"]!=2:idx=h["head"];h["head"]=struct.unpack_from("<H",h["pend"][idx],62)[0]
  elif h["bump"]<2:idx=h["bump"];h["bump"]+=1
  else:return None
  tag=idx|(h["seq"]<<10);h["seq"]+=1;h.setdefault("stored",{})[idx]=lid;h["pend"][idx][:]=pk(tag,1,3,side,resume,prefix,lid if cand is None else cand,flags=1);assert h["pend"][idx][58:62]==bytes(4);return idx,tag
 def home_admit(h,idx):
  g=uk(bytes(h["pend"][idx]));assert h["pend"][idx][4]==1;assert h["admit_out"].try_enq(pp(gen_leaf,h["addr"],0,0,g["tag"],h["stored"][idx]),"admit");assert h["admit_op"].step()=="published";adm_sched()
 def gth(h):
  rec=gnext()
  if rec=="parked":return rec
  assert h["grant_chan"].append(rec)=="published"
  def on_grant(c,recs,t,f,h1,h2,p):
   g=up(recs[0]);assert g["type"]==2 and g["dest"]==h["addr"]and g["payload"]>>26==0;idx=g["tag"]&1023;slot=h["pend"][idx];pend=uk(bytes(slot));assert pend["tag"]==g["tag"]and slot[4]==1
   ai,ag=g["payload"]&1023,(g["payload"]>>10)&0xFFFF;assert ai<2;struct.pack_into("<HH",slot,58,ai,ag);slot[4]=3;slot[7]|=0b1100;ev.append("pending-grant")
   for part in(1,0):
    plx=(pend["prefix"]>>(108*part))&((1<<108)-1);cid=pend["leaf_id"];chalf=(cid&((1<<59)-1))if part==0 else((cid>>59)&((1<<60)-1))
    assert h["part_out"].try_enq(pp(gen_leaf,h["addr"],1,part,g["tag"],plx|(ai<<108)|(ag<<118)|(chalf<<134)),"part")
  consume(h["grant_ring"],process=on_grant)
  for _ in range(2):
   assert h["part_op"].step()=="published";consume(h["part_ring"],process=lambda c,recs,t,f,h1,h2,p:apart(recs[0]))
  return rec
 def rth(h):
  def on_reply(c,recs,t,f,h1,h2,p):
   g=up(recs[0]);assert g["type"]==3 and g["dest"]==h["addr"]and g["payload"]in(0,1);idx=g["tag"]&1023;slot=h["pend"][idx];assert uk(bytes(slot))["tag"]==g["tag"]and slot[4]==3
   slot[4]=4;slot[7]|=0b10000;h["results"].append((g["tag"],g["payload"]));struct.pack_into("<H",slot,62,h["head"]);slot[4]=0;h["head"]=idx
  consume(h["reply_ring"],process=on_reply);return h["results"][-1]
 id_a=(1<<99)|(5<<1);id_b=(2<<99)|1;id_c=3<<99;a1=home_alloc(home_a,rgp(id_a),id_a,0,111);b1=home_alloc(home_b,rgp(id_b)^1,id_b,1,222);assert a1[0]==b1[0]==0 and home_a["bump"]==1 and home_a["head"]==2
 home_admit(home_a,a1[0]);home_admit(home_b,b1[0]);assert _occ(adm_hd,adm_tl)==2;a2=home_alloc(home_a,rgp(id_c),id_c,0,333);assert a2[0]==1 and home_a["bump"]==2;assert home_alloc(home_a,0,1,0,0)is None
 home_admit(home_a,a2[0]);assert"adm-cons"in pw.pkd and _occ(adm_hd,adm_tl)==2 and adm_cons["cursor"]==0;assert adm_cons["chan"]is home_a["admit_chan"]and home_a["admit_chan"].mb_val()==1
 assert adm_sched()=="parked"and _occ(adm_hd,adm_tl)==2;gth(home_a);assert home_a["pend"][0][58:62]==struct.pack("<HH",0,1)and asm_free==1;assert"adm-cons"not in pw.pkd;adm_sched()
 assert _occ(adm_hd,adm_tl)==2 and home_a["admit_chan"].mb_val()==2;gth(home_b);assert home_b["pend"][0][58:62]==struct.pack("<HH",1,1)and asm_free==0 and asm_head==2
 assert gth(home_a)=="parked"and"adm-thread"in pw.pkd and _occ(adm_hd,adm_tl)==1;_snap=lambda:[bytes(s)for s in asm_slots]
 for bad in(pp(gen_leaf,9999,1,0,a1[1],1),pp(gen_leaf,home_a["addr"],1,0,a1[1],9<<118),pp(gen_leaf,home_a["addr"],1,0,a1[1],1<<118),pp(gen_leaf,home_a["addr"],1,2,a1[1],1)):
  eabort(lambda bad=bad:apart(bad),_snap)
 mb_expect(gen_leaf,0,1)
 def mb_resp(tag,fill=0x5A):return bytes([fill])*96+struct.pack("<Q",tag)
 assert mb_consume(mb_resp(gen_leaf|(16<<20)|(2<<25)|(1<<28)|(1<<48)))=="stored";assert mailbox["arrival"]==1025==pw.wds["mailbox-arrival"]
 for tag in(gen_leaf|(16<<20)|(2<<25)|(1<<28)|(1<<48),gen_leaf|(16<<20)|(0<<25)|(2<<28)|(1<<48),gen_leaf|(16<<20)|(1<<25)|(1<<27)|(1<<28)|(1<<48),(gen_leaf+1)|(16<<20)|(1<<28)|(1<<48),gen_leaf|(15<<20)|(1<<28)|(1<<48),gen_leaf|(16<<20)|(3<<25)|(1<<28)|(1<<48),gen_leaf|(16<<20)|(1<<28),gen_leaf|(16<<20)|(1<<28)|(1<<48)|(1<<49)):
  eabort(lambda tag=tag:mb_consume(mb_resp(tag,0xA5)),mb_snap)
 mb_expect(gen_leaf,1,9);eabort(lambda:mb_consume(mb_resp(gen_leaf|(16<<20)|(0<<25)|(1<<28)|(1<<48))),mb_snap);mailbox["arrival"]=0;pw.wds["mailbox-arrival"]=0;mailbox["expect_word"]=0
 for _s in mailbox["slots"]:_s[:]=bytes(128)
 reply,i_done,gen_done,match=svc_step(home_a["reply_chan"]);assert match==1 and i_done==0 and asm_free==0 and _occ(ret_hd,ret_tl)==1 and asm_slots[0][13]==2 and mailbox["arrival"]==0 and mailbox["expect_word"]==0
 assert ev.index("expect-stored")<ev.index("stored-issue-all")<ev.index("reply-appended");assert ev.index("reply-appended")<ev.index("mailbox-reset")<ev.index("expect-cleared")<ev.index("svc-dequeue")<ev.index("return-enqueued")
 assert rth(home_a)==(a1[1],1)and home_a["head"]==0 and struct.unpack_from("<H",home_a["pend"][0],62)[0]==2;gth(home_a);assert home_a["pend"][1][58:62]==struct.pack("<HH",0,2);assert ev.index("return-enqueued")<ev.index("asm-free")
 reply,i_done,gen_done,match=svc_step(home_b["reply_chan"]);assert match==0 and i_done==1;assert rth(home_b)==(b1[1],0);svc_step(home_a["reply_chan"]);assert rth(home_a)==(a2[1],1);assert asm_free==0 and asm_head==2 and _occ(ret_hd,ret_tl)==2
 id_alias=(7<<99)|1;assert rgu(id_a)!=rgu(id_alias);al=home_alloc(home_a,rgp(id_a),id_a,0,555,cand=id_alias);home_admit(home_a,al[0]);gth(home_a)
 reply,i_done,gen_done,match=svc_step(home_a["reply_chan"]);assert match==0;assert cand_expect[0]==(1,7);assert rth(home_a)==(al[1],0)and ops["alias_full_compare"]==3 and asm_free==1 and _occ(ret_hd,ret_tl)==1
 a3=home_alloc(home_a,rgp(id_a),id_a,0,444);assert a3[0]==1 and home_a["bump"]==2 and home_a["head"]==0;drain();assert asm_free==2 and asm_head==0;struct.pack_into("<H",asm_slots[0],14,0xFFFF);adm_hd=adm_tl=(1<<64)-1;svc_hd=svc_tl=(1<<64)-1;ret_hd=ret_tl=(1<<64)-1
 home_admit(home_a,a3[0]);assert adm_tl==0 and _occ(adm_hd,adm_tl)==1;gth(home_a);assert adm_hd==0 and home_a["pend"][1][58:62]==struct.pack("<HH",0,0)
 svc_step(home_a["reply_chan"]);assert rth(home_a)==(a3[1],1)and svc_hd==0 and ret_tl==0 and _occ(ret_hd,ret_tl)==1;drain();assert asm_free==2 and ret_hd==0;assert pc("svc","svc-nonempty",lambda:_occ(svc_hd,svc_tl)>0,site="regen-service-mailbox")=="parked";pw.bump("svc-nonempty");assert"svc"not in pw.pkd
 S.extend(["assembly-end-to-end-channels-pending-slot","stale-duplicate-part-fail-stop-abort","regen-mailbox-consumer-validation-reset-after-reply","pending-pop-else-bump-assembly-sentinel","slot-return-spsc","alias-second-assembly-reset-scratch-continue","assembly-generation-wrap-fifo-wrap"])
 assert _occ(adm_hd,adm_tl)==0 and adm_cons["ring"]is None;b_ring=Ring("adm-bound",1,"adm-cons");b_chan=mkchan("adm-bound-prod","adm-cons",b_ring,48,cap=PCAP,immediate=True)
 adm_rings.append(b_ring);b_recs=[pp(gen_leaf,4242,0,0,700+i,i)for i in range(5)]
 for r in b_recs[:2]:assert b_chan.append(r)=="published";adm_sched()
 assert _occ(adm_hd,adm_tl)==2 and b_chan.mb_val()==2;assert b_chan.append(b_recs[2])=="published";assert adm_sched()=="parked";assert adm_cons["cursor"]==0 and b_chan.mb_val()==2 and"adm-cons"in pw.pkd;off=64+adm_cons["cursor"]*48
 assert bytes(b_chan.bufs[adm_cons["par"]][off:off+48])==b_recs[2];assert b_chan.append(b_recs[3])=="published"and b_chan.outst()==2,"second slot"
 assert b_chan.append(b_recs[4])=="parked"and b_chan.ret and"adm-bound-prod"in pw.pkd;assert b_chan.mb_val()==2 and adm_sched()=="parked";got_tags=[]
 for expect_mb in(3,4,5):
  got_tags.append(up(adm_ring[adm_hd%2])["tag"]);adm_ring[adm_hd%2]=None;adm_hd=(adm_hd+1)%M64;pw.bump("adm-space");adm_sched();assert b_chan.mb_val()==expect_mb,(expect_mb,b_chan.mb_val())
  if expect_mb==3:
   assert"adm-bound-prod"not in pw.pkd;assert b_chan.resm()[0]=="published"
 while _occ(adm_hd,adm_tl):
  got_tags.append(up(adm_ring[adm_hd%2])["tag"]);adm_ring[adm_hd%2]=None;adm_hd=(adm_hd+1)%M64
 assert got_tags==[700,701,702,703,704]and b_chan.outst()==0 and adm_cons["ring"]is None;S.append("admission-retained-second-slot");wrap_out=Outbox("wrap64","insert2-gen");wrap_out.hd=wrap_out.tl=(1<<64)-2
 for i in range(3):assert wrap_out.try_enq(pp(1,2,0,0,50+i,i),"admit")
 assert wrap_out.tl==1 and wrap_out.occ()==3 and[up(r)["tag"]for _,r in wrap_out.items]==[50,51,52];assert up(wrap_out.deq()[1])["tag"]==50 and wrap_out.hd==(1<<64)-1
 assert up(wrap_out.deq()[1])["tag"]==51 and wrap_out.hd==0 and wrap_out.occ()==1;S.append("outbox-fifo-mod64-wrap")
 def down(name,p,c):
  r=Ring(name,1,c);return mkchan(p,c,r,48),r
 c_h0,r_h0=down("b-h0","root","l2h0");c_h1,r_h1=down("b-h1","root","l2h1");c_s0,r_s0=down("b-s0","l2h0","l1s0");c_oth,r_oth=down("b-oth","l2h0","l1oth");gen_chans=[];gen_rings=[]
 for gi in range(3):
  ch,rr=down(f" b-g{gi}","l1s0",f" ins-g{gi}");gen_chans.append(ch);gen_rings.append(rr)
 c_ng,r_ng=down("b-ng","l1s0","ins-ng");stream=bytes(range(256))*5;pcap=CAP*48;chunks=[stream[i:i+pcap]for i in range(0,len(stream),pcap)];start_flag=[False]*3
 for gi in range(3):
  pw.wds[f" start:gen{gi}"]=0;assert pc(f" gen{gi}",f" start:gen{gi}",lambda gi=gi:start_flag[gi],site="start-barrier")=="parked"
 def sstream(ch,rng):
  got=b""
  def drain_one():
   nonlocal got;_,_,typ,flags,w1,pay=consume(rng);assert typ==1 and w1==len(got);got+=pay[:min(pcap,len(stream)-len(got))]
  for i,chunk in enumerate(chunks):
   while ch.outst()>=2:drain_one()
   ch.publish(typ=1,word1=i*pcap,word2=len(chunk)if i==len(chunks)-1 else 0,pay=chunk)
  while rng.hready():drain_one()
  return got
 assert sstream(c_h0,r_h0)==stream and not r_h1.hready()and c_h1.snext==0 and not r_oth.hready()and c_oth.snext==0;fanout_order=[];parks=0;received=[b""for _ in range(3)];src_next=[0];src_parked=[None]
 def src_advance():
  while src_next[0]<len(chunks):
   ci=src_next[0]
   if c_s0.ret:
    if c_s0.outst()>=2:return"parked"
    assert c_s0.resm(source=chunks[ci])[0]=="published";src_parked[0]=None;src_next[0]+=1;continue
   r=c_s0.publish(typ=1,word1=ci*pcap,word2=len(chunks[ci])if ci==len(chunks)-1 else 0,pay=chunks[ci],resume_pos=ci)
   if r=="parked":src_parked[0]=ci;return"parked"
   src_next[0]+=1
  return"done"
 def dgen(gi):
  while gen_rings[gi].hready():
   _,_,typ,flags,w1,pay=consume(gen_rings[gi]);assert typ==1 and w1==len(received[gi]);received[gi]+=pay[:min(pcap,len(stream)-len(received[gi]))]
   if len(received[gi])==len(stream):start_flag[gi]=True;pw.bump(f" start:gen{gi}")
 assert src_advance()=="parked"and src_next[0]==2 and src_parked[0]==2 and c_s0.outst()==2
 for ci in range(len(chunks)):
  def fanout(chan,recs,typ,flags,w1,w2,pay,ci=ci):
   nonlocal parks;assert typ==1 and w1==ci*pcap;source=pay[:len(chunks[ci])];assert source==chunks[ci]
   mb_before=c_s0.mb_val();assert mb_before==ci
   for gi in range(3):
    ch=gen_chans[gi]
    while True:
     if ch.ret:
      assert len(ch.pend)==32 and chunks[ci]not in ch.pend;result=ch.resm(source=source)[0]
     else:result=ch.publish(typ=1,word1=ci*pcap,word2=len(chunks[ci])if ci==len(chunks)-1 else 0,pay=source,resume_pos=ci|(gi<<11))
     if result=="parked":
      parks+=1;assert c_s0.mb_val()==mb_before;assert c_s0.outst()==2 and(src_parked[0]==ci+2 or src_next[0]==len(chunks));dgen(gi);continue
     assert result=="published";fanout_order.append((ci,gi));break
   assert c_s0.mb_val()==mb_before
  consume(r_s0,process=fanout);assert c_s0.mb_val()==ci+1;src_advance()
 assert fanout_order==[(ci,gi)for ci in range(len(chunks))for gi in range(3)]and parks>=1
 for gi in range(3):
  dgen(gi);assert received[gi]==stream and f" gen{gi}"not in pw.pkd
 assert not r_ng.hready()and c_ng.snext==0;data=pp(5,6,0,0,1,2);gen_chans[0].append(data);gen_chans[0].flush();consume(gen_rings[0]);assert gen_chans[0].eseq==len(chunks)+1;c_ng.append(data);c_ng.flush();consume(r_ng);assert c_ng.eseq==1
 S.extend(["broadcast-fanout-cursor-credit-park-start-barrier","broadcast-retained-header-only-source-buffer","broadcast-source-credit-withheld-second-slot-bound"])
_assembly_broadcast()
def _alias_prefix_check(seed):
 import math as _m,random as _r
 def run(leaves):
  tab=[None]*8192;ev=[];tr=set()
  for lid,(side,key)in enumerate(leaves):
   pos=key&255;fp=(key>>8)&7
   while True:
    assert pos<8192;cur=tab[pos]
    if cur is None:tab[pos]=(lid,side,key);ev.append(("insert",lid,pos));break
    slid,sside,skey=cur
    if sside!=side and((skey>>8)&7)==fp:
     assert(lid,slid)not in tr;tr.add((lid,slid))
     if(skey&2047)==(key&2047):
      if skey==key:ev.append(("genuine",lid,slid));return ev,lid
      ev.append(("alias",lid,slid))
     else:ev.append(("false-fp",lid,slid))
    pos+=1
  return ev,None
 p=0b10101010101;A=p|(0b10101<<11);B=p|(0b01010<<11);assert A&2047==B&2047 and A!=B;ev,g=run([(0,A),(1,B),(1,A)]);assert[e[0]for e in ev]==["insert","alias","insert","genuine"],ev
 assert ev[1]==("alias",1,0)and ev[2][2]>ev[0][2]and ev[3]==("genuine",2,0)and g==2;rng=_r.Random(seed^0xA11A5);trials=150;cap=1536;aliases=0;gt=0
 for _ in range(trials):
  leaves=[(i&1,rng.randrange(1<<16))for i in range(cap)];ev,g=run(leaves);aliases+=sum(e[0]=="alias"for e in ev);seen={};oracle=None
  for lid,(side,key)in enumerate(leaves):
   if(key,1-side)in seen:oracle=lid;break
   seen.setdefault((key,side),lid)
  assert g==oracle,(g,oracle);gt+=g is not None
 model=trials*32*(1-_m.exp(-9));assert 0.7*model<aliases<1.25*model,(aliases,model)
 return{"prefix_bits":11,"full_key_bits":16,"constructed_alias_before_genuine":True,"trials":trials,"cap_leaves":cap,"alias_events":aliases,"alias_model":round(model,1),"genuine_trials":gt,"retrigger":False}
alias_prefix=_alias_prefix_check(seed)
def _handoff_check(seed):
 import random as _r;rng=_r.Random(seed^0x48414E44);home=rng.randrange(1<<63);gen=rng.randrange(1<<20);tag=rng.randrange(1<<32)
 stored=(rng.randrange(1<<97)<<1)|(rng.randrange(1<<20)<<99);cand=1|(rng.randrange(1<<97)<<1)|(rng.randrange(1<<20)<<99)
 def pay(lid):return 1|(lid<<1)|(home<<120)|(tag<<183)
 def fld(rec):
  u=up(rec);assert u["payload"]&1==1 and u["payload"]>>215==0;return u["part"],(u["payload"]>>1)&((1<<119)-1),(u["payload"]>>120)&((1<<63)-1),u["payload"]>>183,u["tag"]
 replies=[pp(home,gen,3,0,tag,pay(stored)),pp(home,gen,3,1,tag,pay(cand))];flags=0;held=None
 for rec in(replies[1],replies[0]):
  part,lid,hm,tg,ht=fld(rec);assert hm==home and tg==tag and ht==tag
  if part:assert lid==cand;flags|=64
  else:assert lid&1!=cand&1;held=lid;flags|=32
 assert flags==96 and held==stored;stops=[pp((1<<63)-1,home,5,0,tag,pay(held)),pp((1<<63)-1,home,5,1,tag,pay(cand))];win=None;mask=0;closed=False;fwd=[]
 def agg(rec):
  nonlocal win,mask,closed
  part,lid,hm,tg,_=fld(rec)
  if closed:return"closed"
  if win is None:win=(hm,tg)
  if(hm,tg)!=win or mask>>part&1:return"dup/losing"
  mask|=1<<part;fwd.append(rec);closed=mask==3;return"fwd"
 assert agg(stops[0])=="fwd"and agg(stops[0])=="dup/losing";lh=home^1;lose=[pp((1<<63)-1,lh,5,q,tag^1,1|((stored^2)<<1)|(lh<<120)|((tag^1)<<183))for q in(0,1)];assert agg(lose[1])=="dup/losing"and agg(stops[1])=="fwd"and closed
 assert agg(stops[1])=="closed"and agg(lose[0])=="closed"and fwd==stops;words=[0]*6;rmask=0;flag=False;latch=0
 def root(rec):
  nonlocal rmask,flag,latch
  part,lid,hm,tg,_=fld(rec)
  if flag:return"dup-stop"
  words[2*part]=lid&((1<<64)-1);words[2*part+1]=lid>>64;words[4]=hm;rmask|=1<<part;words[5]=tg|(rmask<<32)
  if rmask==3:flag=True;latch+=1;return"mask3"
  return"partial"
 assert root(fwd[1])=="partial"and not flag and latch==0;assert root(fwd[0])=="mask3"and flag and latch==1;assert root(stops[0])=="dup-stop"and latch==1;ds=words[0]|(words[1]<<64);dc=words[2]|(words[3]<<64)
 assert(ds,dc,words[4],words[5]&0xFFFFFFFF,words[5]>>32)==(stored,cand,home,tag,3);inputs={n:{"side":lid&1,"block":(lid>>1)&((1<<98)-1),"offset":lid>>99}for n,lid in(("stored",ds),("candidate",dc))}
 assert inputs["stored"]["side"]!=inputs["candidate"]["side"];S.append("handoff-both-ids-duplicate")
 return{"stored_id_bits":119,"candidate_id_bits":119,"payload_bits":215,"reply_parts":[1,0],"home_flags":flags,"aggregator_forwarded":2,"duplicate_stop_idempotent":True,"losing_pair_dropped":True,"root_mask":rmask,"root_words":6,"stage2_latch":latch,"stage2_inputs_from_delivered_only":True,"inputs":inputs}
handoff=_handoff_check(seed)
