import random as rn,struct as st;from collections import Counter as Ctr
def pp(dest,src,typ,part,tag,pay):
 import struct as s;assert dest<(1<<63)and src<(1<<63)and typ<16 and part<4;assert tag<(1<<32)and pay<(1<<220);r=pay>>28
 return s.pack("<QQQQQQ",dest|((typ&1)<<63),src|(((typ>>1)&1)<<63),tag|(part<<32)|(((typ>>2)&3)<<34)|((pay&((1<<28)-1))<<36),r&((1<<64)-1),(r>>64)&((1<<64)-1),(r>>128)&((1<<64)-1))
def up(rec):
 import struct as s;assert len(rec)==48
 w=s.unpack("<QQQQQQ",rec);return{"dest":w[0]&((1<<63)-1),"src":w[1]&((1<<63)-1),"type":(w[0]>>63)|(((w[1]>>63)&1)<<1)|(((w[2]>>34)&3)<<2),"part":(w[2]>>32)&3,"tag":w[2]&0xFFFFFFFF,"pay":((w[2]>>36)|(w[3]<<28)|(w[4]<<92)|(w[5]<<156))&((1<<220)-1)}
def pk(tag,st,pcnt2,side,resm,prefix,lid,flags=0,parity=0,asm_idx=0,asm_gen=0):
 import struct as s;assert pcnt2<=4096 and resm<(1<<58)and side<2 and flags<64 and parity<2 and st<=5;assert prefix<(1<<216)and lid<(1<<119);assert asm_idx<1024 and asm_gen<(1<<16);b=bytearray(64);s.pack_into("<I",b,0,tag);b[4]=st
 s.pack_into("<H",b,5,pcnt2);b[7]=side|(flags<<1);s.pack_into("<Q",b,8,resm|(parity<<58));b[16:43]=prefix.to_bytes(27,"little");b[43:58]=lid.to_bytes(15,"little");s.pack_into("<HH",b,58,asm_idx,asm_gen);return bytes(b)
def uk(b):
 import struct as s;assert len(b)==64 and b[62:]==bytes(2);pc_=s.unpack_from("<H",b,5)[0];rw=s.unpack_from("<Q",b,8)[0];ai,ag=s.unpack_from("<HH",b,58);assert pc_<=4096 and pc_>>13==0 and rw>>59==0 and ai<1024;return{"tag":s.unpack_from("<I",b,0)[0],"state":b[4],"pcnt2":pc_,"side":b[7]&1,"flags":b[7]>>1,"resume_index":rw&((1<<58)-1),"parity":(rw>>58)&1,"prefix":int.from_bytes(b[16:43],"little"),"lid":int.from_bytes(b[43:58],"little"),"asm_idx":ai,"asm_gen":ag}
pack_priority=pp;unpack_priority=up;pack_pending=pk;unpack_pending=uk
def packed_record_checks(seed):
 rng=rn.Random(seed^0x9AC3);assert 1+95+160==256 and 63+32==95 and 28+192==220
 for _ in range(2000):
  key=rng.randrange(1<<381);index=key&((1<<121)-1);fp=(key>>121)&((1<<95)-1);prefix=key&((1<<216)-1);assert prefix==index|(fp<<121);side=rng.randrange(2);block=rng.randrange(1<<98);offset=rng.randrange(1<<20)
  lid=side|(block<<1)|(offset<<99);assert lid<(1<<119);slot=st.pack("<QI20s",(1<<63)|(fp&((1<<63)-1)),(fp>>63)&0xFFFFFFFF,lid.to_bytes(20,"little"))
  gw0,gfp,gid=st.unpack("<QI20s",slot);assert len(slot)==32;assert gw0>>63==1 and(gw0&((1<<63)-1))|(gfp<<63)==fp;assert int.from_bytes(gid,"little")==lid
  w=[index&((1<<64)-1),((index>>64)&((1<<57)-1))|((fp&0x7F)<<57),(fp>>7)&((1<<64)-1),((fp>>71)&((1<<24)-1))|((lid&((1<<40)-1))<<24),(lid>>40)&((1<<64)-1),(lid>>104)&((1<<15)-1)]
  gw=st.unpack("<QQQQQQ",st.pack("<QQQQQQ",*w));assert gw[0]|((gw[1]&((1<<57)-1))<<64)==index;assert(gw[1]>>57)|(gw[2]<<7)|((gw[3]&((1<<24)-1))<<71)==fp;assert(gw[3]>>24)|(gw[4]<<40)|(gw[5]<<104)==lid
  dest=index>>58;assert dest<(1<<63);assert(gw[1]>>56)&1==dest>>62;assert(gw[1]>>25)&((1<<31)-1)==(dest>>31)&((1<<31)-1);assert((gw[0]>>58)|((gw[1]&((1<<25)-1))<<6))&((1<<31)-1)==dest&((1<<31)-1)
  digit=rng.randrange(1<<85);table=rng.randrange(6);gen=rng.randrange(1<<20);pipe=rng.choice(list(range(16))+[16]);didx=rng.randrange(3);prio=rng.randrange(2)
  cw1=((digit>>64)|(table<<21)|(gen<<24)|(pipe<<44)|(didx<<49)|(side<<51)|(prio<<52));rq=st.unpack("<QQQ",st.pack("<QQQ",digit&((1<<64)-1),cw1,offset));assert rq[0]|((rq[1]&((1<<21)-1))<<64)==digit
  assert(rq[1]>>21)&7==table and(rq[1]>>24)&((1<<20)-1)==gen;assert(rq[1]>>44)&31==pipe and(rq[1]>>49)&3==didx;assert(rq[1]>>51)&1==side and(rq[1]>>52)&1==prio and rq[1]>>53==0
  tag_word=(gen|(pipe<<20)|(didx<<25)|(side<<27)|(offset<<28)|(prio<<48));assert(((rq[1]>>24)&((1<<28)-1))|(offset<<28)|(((rq[1]>>52)&1)<<48))==tag_word;tag=rng.randrange(1<<10)|(rng.randrange(1<<22)<<10)
  hm=rng.randrange(1<<63);gl=rng.randrange(1<<20);a=unpack_priority(pack_priority(gl,hm,0,0,tag,lid));assert a=={"dest":gl,"src":hm,"type":0,"part":0,"tag":tag,"pay":lid};parts=[]
  asm_idx=rng.randrange(1024);asm_gen=rng.randrange(1<<16);grant=unpack_priority(pack_priority(hm,gl,2,0,tag,asm_idx|(asm_gen<<10)))
  assert grant["pay"]&1023==asm_idx and(grant["pay"]>>10)&0xFFFF==asm_gen and grant["pay"]>>26==0
  for part in(0,1):
   pl=(prefix>>(108*part))&((1<<108)-1);ch=(lid&((1<<59)-1))if part==0 else((lid>>59)&((1<<60)-1));pay=pl|(asm_idx<<108)|(asm_gen<<118)|(ch<<134);g=unpack_priority(pack_priority(gl,hm,1,part,tag,pay));assert(g["src"],g["dest"],g["type"],g["part"],g["tag"],g["pay"])==(hm,gl,1,part,tag,pay);assert g["pay"]&((1<<108)-1)==pl and(g["pay"]>>108)&1023==asm_idx and(g["pay"]>>118)&0xFFFF==asm_gen and(g["pay"]>>134)==ch and g["pay"]>>(193+part)==0;parts.append((pl,ch))
  assert parts[0][0]|(parts[1][0]<<108)==prefix and parts[0][1]|(parts[1][1]<<59)==lid
  for typ in(3,5,6):
   for part,lid in((0,lid),(1,lid^1)):
    pl=1|(lid<<1)|(hm<<120)|(tag<<183);g=unpack_priority(pack_priority((1<<63)-1,hm,typ,part,tag,pl));assert g["type"]==typ and g["part"]==part and g["pay"]==pl and(g["pay"]>>1)&((1<<119)-1)==lid
  for typ,pl in((4,12345),(7,0),(8,999),(9,7)):
   g=unpack_priority(pack_priority((1<<63)-1,hm,typ,0,tag,pl));assert g["type"]==typ and g["pay"]==pl and g["src"]==hm
  res=rng.randrange(1<<58);flags=rng.randrange(64);parity=rng.randrange(2);assert unpack_pending(pack_pending(tag,2,4096,side,res,prefix,lid,flags,parity,asm_idx,asm_gen))=={"tag":tag,"state":2,"pcnt2":4096,"side":side,"flags":flags,"resume_index":res,"parity":parity,"prefix":prefix,"lid":lid,"asm_idx":asm_idx,"asm_gen":asm_gen}
 return{"pac":2000,"pay":220,"prefix_b":216}
def wave_backpressure_check(seed):
 import heapq;G,Q,H,L1=8,16,32,4;W=G*Q;assert W==128
 for typ,pay in((13,7),(11,7|(12345<<64)),(12,7)):
  u=up(pp((1<<63)-1,3,typ,0,0,pay));assert u["type"]==typ and u["pay"]==pay
 def run(rng,gw,aw,nw):
  cand={}
  if aw is not None:cand[aw*W+37]="alias"
  if gw is not None:cand[gw*W+91]="genuine"
  oracle=(gw*W+92)if gw is not None else None;ev=[];seq=[0];D=lambda n=10**6:rng.randrange(1,n)
  def sched(delay,fn):
   seq[0]+=1;heapq.heappush(ev,(delay,seq[0],fn))
  st={"wave":0,"issued":0,"R":-1,"stop":False};gi=[0]*G;t13s=set();sd=[False];gm=[0];ackc=[False];hr=[0]*H;he=[0]*H;hp=[0]*H;hm=[False]*H;ha=[False]*H;lc=[0]*L1;ls=[0]*L1;rc=[0];rs=[0];resolved=[0]
  def release():
   if rc[0]==L1 and rs[0]==W:ackc[0]=True
   if ackc[0]and len(t13s)==G:
    assert not st["stop"]or gw is not None
    if st["stop"]:return
    assert len(t13s)==G;st["R"]=st["wave"]
    for dup in(st["wave"],st["wave"]-1):assert dup<=st["R"]
    if st["wave"]+1<nw:start(st["wave"]+1)
  def ack(h):
   if hm[h]and hp[h]==0 and hr[h]==he[h]and not ha[h]:
    ha[h]=True;cnt=hr[h]
    def dack(h=h,cnt=cnt):
     a=h//(H//L1);lc[a]+=1;ls[a]+=cnt;assert lc[a]<=H//L1
     if lc[a]==H//L1:
      s=ls[a]
      def rack(s=s):
       rc[0]+=1;rs[0]+=s;release()
      sched(D(),rack)
    sched(D(),dack)
  def start(w):
   st["wave"]=w;t13s.clear();sd[0]=False;gm[0]=0;ackc[0]=False
   for i in range(H):hr[i]=0;hp[i]=0;hm[i]=False;ha[i]=False
   for i in range(L1):lc[i]=0;ls[i]=0
   rc[0]=0;rs[0]=0
   for g in range(G):gi[g]=0
   for g in range(G):
    for _ in range(Q):
     assert gi[g]<Q;gi[g]+=1;st["issued"]+=1
    assert gi[g]==Q
   assert st["issued"]==(w+1)*W
   for g in range(G):
    for _ in range(1+rng.randrange(3)):
     def t13(g=g,w=w):
      if w!=st["wave"]:return
      if g not in t13s:
       t13s.add(g)
       if len(t13s)==G:
        def stall():
         sd[0]=True;markers()
        sched(D(),stall);release()
     sched(D(),t13)
   leaves=list(range(w*W,(w+1)*W));rng.shuffle(leaves);by_home={}
   for lid in leaves:by_home.setdefault(rng.randrange(H),[]).append(lid)
   for h in range(H):he[h]=len(by_home.get(h,[]))
   for h,lids in by_home.items():
    i=0
    while i<len(lids):
     chunk=lids[i:i+rng.randrange(1,5)];i+=len(chunk)
     def deliver(h=h,chunk=tuple(chunk)):
      hr[h]+=len(chunk)
      for lid in chunk:
       kind=cand.get(lid)
       if kind is None:resolved[0]+=1
       else:
        hp[h]+=1
        def verify(h=h,kind=kind):
         hp[h]-=1;resolved[0]+=1
         if kind=="genuine":
          def latch():st["stop"]=True
          sched(D(1000),latch);sched(2000,lambda:ack(h))
         else:ack(h)
        sched(D(10**7),verify)
      ack(h)
     sched(D(),deliver)
   for g in range(G):
    def marker():
     gm[0]+=1;markers()
    sched(D(),marker)
  def markers():
   if gm[0]==G and not any(hm):
    for h in range(H):
     def down(h=h):hm[h]=True;ack(h)
     sched(D(),down)
  start(0);steps=0
  while ev:
   _,_,fn=heapq.heappop(ev);fn();steps+=1;assert steps<100000;assert st["issued"]<=(st["wave"]+1)*W
  return st,oracle,resolved[0]
 rng=rn.Random(seed^0xAA7E);st,oracle,res=run(rng,1,0,4);assert st["issued"]==2*W and st["stop"]and st["R"]==0;assert st["issued"]-oracle<=W and res==2*W
 st,oracle,res=run(rng,0,None,4);assert st["issued"]==W and st["R"]==-1 and st["issued"]-oracle<=W;st,oracle,res=run(rng,None,1,3);assert st["issued"]==3*W and st["R"]==2 and res==3*W
 def parked(lags):
  out=[]
  for wave in range(2):
   P=set();D=set();E=set();cyc=0;trig=0;we=0;iss=[0]*G;inf=[[]for _ in range(G)];buck={}
   def fire():
    nonlocal cyc,trig
    if D and P and len(E)+len(P)+len(D)>=G:trig+=1;D.clear();cyc=0;return True
    return False
   def dem(g):
    nonlocal cyc;assert len(inf[g])==16 and iss[g]%16==0;cyc+=1
    if g not in P and g not in E:D.add(g)
    return fire()
   def park(g):
    nonlocal we
    if g in P:return"dup"
    P.add(g);D.discard(g);assert not(P&D)and not(P&E)
    if len(P)==G:we+=1;return"end"
    return"trig"if fire()else"set"
   def issue(g,strand):
    for _ in range(16):
     assert len(inf[g])<16 and iss[g]<48;iss[g]+=1;inf[g].append(iss[g])
     if strand:
      for s in(0,1):buck.setdefault((g,s),[]).append(iss[g])
   def drain():
    assert buck and all(len(v)==16<32<64 for v in buck.values());n=sum(len(v)for v in buck.values());buck.clear()
    for g in lags:inf[g]=[]
    return n
   others=[g for g in range(G)if g not in lags]
   for g in lags:issue(g,True);assert not dem(g)
   assert(len(P),len(D),len(E),cyc)==(0,len(lags),0,len(lags))
   for g in others:
    for _ in range(3):issue(g,False);inf[g]=[]
    r=park(g);assert r==("trig"if g==others[-1]else"set")
   assert trig==1 and(len(P),len(D),cyc)==(G-len(lags),0,0);assert park(others[0])=="dup";assert drain()==32*len(lags)
   for i,g in enumerate(lags):issue(g,True);assert dem(g)==(i==len(lags)-1)
   assert trig==2 and len(P)==G-len(lags);assert drain()==32*len(lags)
   for g in lags:issue(g,True);assert iss[g]==48
   for g in lags:assert park(g)==("end"if g==lags[-1]else"set")
   assert we==1 and len(P)==G and drain()==32*len(lags);P.clear();D.clear();cyc=0;out.append((wave,trig,we))
  return out
 assert parked([7])==[(0,2,1),(1,2,1)]and parked([6,7])==[(0,2,1),(1,2,1)]
 return{"G":G,"Q":Q,"W":W,"hom":H,"l1":L1,"ovo":W,"pal":{"win":16,"quo":48,"buc":16,"qui":32,"full":64,"was":2,"trs":2},"scn":["alias0-genui","genuine0","clean3","dup-t13-rele","adv-delay","parked-lagga","parked-two-l"]}
def routing_protocol_check(seed):
 rnd=rn.Random(seed^0x8071);CAP,PCAP,QMIN=8,4,4;ops=O=Ctr()
 ITEMS="""S:hdr6,credit_check4,cursor_parity_seq6,dirty_unlink4,ring_ldadd1,entry_stores3,slot_release1,gen_ldadd2,disp_cons68,reg_waiter39,loop_slack6
R:reg_waiter39,slot_load_compare3,entry_loads2,descriptor_seq_compare4,header_extract3,cred_ret4,disp_prod68,seq_advance2,slot_reset_head3,loop_slack3
O:polling8,ord_rechk16,dma16
comb.gen_req:header_tag_pack4,app2,cursor_full_loop2
comb.root_req:load2,store2,desc1,cur2,full_check2,prefix_extract3,in_loop2,base2
comb.dma_req:dma6
comb.shd:load2,extract_index2,stream_cursor2,in_loop2,base1
comb.shard_resp:address2,load_entry6,app7,tag_assembly3,cursor_full_loop3,base1
comb.root_resp:load7,store7,desc1,cur2,full_check2,prefix_extract3,in_loop2,base2
comb.dma_resp:dma26
comb.gen_resp:load7,extract_tag3,cur1,arrival_flag1,in_loop2,base1
coll.gen:pack3,app3,cursor_full_loop3,base2
coll.intermediate:load3,store3,desc1,cur2,full_check2,prefix_extract3,in_loop2,base1
coll.link:dma6
coll.hm:load3,extract2,stream_cursor2,in_loop2,base1
coll.home_pri:load_gen1,compare1,branch1
"""
 prc={}
 for line in ITEMS.splitlines():
  pfx,rest=line.split(":",1)
  for tok in rest.split(","):
   nm=tok.rstrip("0123456789");prc[pfx+"."+nm]=int(tok[len(nm):])
 def _sub(pfx):
  return{k[len(pfx)+1:]:v for k,v in prc.items()if k.startswith(pfx+".")and"."not in k[len(pfx)+1:]}
 ps,pr,po=_sub("S"),_sub("R"),_sub("O");ctch={t:sum(v for k,v in prc.items()if k.startswith("comb."+t+"."))for t in("gen_req","root_req","dma_req","shd","shard_resp","root_resp","dma_resp","gen_resp")}
 ltch={"gen":sum(_sub("coll.gen").values()),"intermediate_x5":5*sum(_sub("coll.intermediate").values()),"links_x6":6*prc["coll.link.dma"],"hm":sum(_sub("coll.hm").values()),"home_pri":sum(_sub("coll.home_pri").values())}
 comb_base=sum(ctch.values());coll_base=sum(ltch.values());assert(sum(ps.values()),sum(pr.values()),sum(po.values()))==(140,131,40);assert 140+131+40==311<320;assert(comb_base,coll_base)==(128,145)
 assert comb_base+28+4+4==164 and coll_base+12+4+7==168;assert comb_base+4+4*320==1412 and coll_base+4+6*320==2069;import os as _os;_here=_os.path.dirname(_os.path.abspath(__file__))if"__file__"in globals()else""
 def _md_tables(fname):
  path=_os.path.join(_here,fname)
  if not _here or not _os.path.exists(path):return None
  rows={}
  for line in open(path):
   if line.strip().startswith("|"):
    cells=[c.strip()for c in line.strip().strip("|").split("|")]
    if len(cells)==3 and cells[2].isdigit():
     parts=[seg.strip()for seg in cells[1].split(";")]
     if len(parts)==1:rows[cells[0]]=([int(cells[2])],int(cells[2]))
     elif all(re_.search(r"\d",x)for x in parts):
      rows[cells[0]]=([int(re_.findall(r"\d+",x)[-1])for x in parts],int(cells[2]))
  return rows
 import re as re_;_rt=_md_tables("comb-routing.md");_tt=_md_tables("table-routing.md")
 if _rt is not None:
  _exp={"Generator request":"comb.gen_req","Root aggregator (request)":"comb.root_req","Link DMA (request, 2 traversals)":"comb.dma_req","Shard":"comb.shd","Shard response":"comb.shard_resp","Root aggregator (response)":"comb.root_resp","Link DMA (response, 2 traversals)":"comb.dma_resp","Generator response":"comb.gen_resp"}
  for name,pfx in _exp.items():
   segs,total=_rt[name];assert segs==list(_sub(pfx).values()),(name,segs,pfx);assert total==sum(segs)==ctch[pfx[5:]]
  _rmd=open(_os.path.join(_here,"routing.md")).read();assert"Sender subtotal 140"in _rmd and"Receiver subtotal 131"in _rmd and"**311**"in _rmd
 if _tt is not None:
  _exp2={"Generator leaf":"coll.gen","Intermediate aggregator (each of 5)":"coll.intermediate","Link transfer (each of 6)":"coll.link","Home leaf":"coll.hm","Home priority check":"coll.home_pri"}
  for name,pfx in _exp2.items():
   segs,total=_tt[name];assert segs==list(_sub(pfx).values()),(name,segs,pfx);assert total==sum(segs)
 pl={};_pub_limits={"S":ps,"R":pr,"O":po}
 def pg(cid,seq,side,cmp_,amt):
  entry=pl.setdefault((cid,seq),Ctr());entry[(side,cmp_)]+=amt;ops[f" cost_{side}_{cmp_}"]+=amt;assert entry[(side,cmp_)]<=_pub_limits[side][cmp_],(cid,seq,side,cmp_,entry[(side,cmp_)])
 def pub_total(cid,seq,side=None):
  entry=pl.get((cid,seq),Ctr());return sum(v for(sd,_),v in entry.items()if side is None or sd==side)
 tl=Ctr()
 def tc(path,tch,cmp_,amt,mult=1):
  key=(path,tch,cmp_);tl[key]+=amt;ops[f" touch_{path}_{tch}"]+=amt;limit=prc[f"{path}.{tch}.{cmp_}"]*mult;assert tl[key]<=limit,(key,tl[key],limit)
 DESC=st.Struct("<QQQQQQQQQ");RDESC=st.Struct("<QQQQQ");ENTRY=st.Struct("<QQQ");HEADER=st.Struct("<QQQQQQQQ");assert(DESC.size,RDESC.size,ENTRY.size,HEADER.size)==(72,40,24,64);_addrs={}
 def _addr(name,base):
  if name not in _addrs:_addrs[name]=base+len(_addrs)*8
  return _addrs[name]
 SITE_IDS="doorbell quiesc comb home prod-credit outbox adm-space adm-nonempty slotret regen window asm handoff root final start wave".split();assert len(SITE_IDS)==17
 def pack_claim(r,i):assert 0<=r<64 and 0<=i<2**32;return(1<<63)|(r<<57)|i
 def unpack_claim(w):assert w>>63==1 and(w>>32)&((1<<25)-1)==0;return(w>>57)&63,w&0xFFFFFFFF
 SITE_COST=dict(zip(SITE_IDS,[4,5,5,6,6,5,5,5,5,4,3,4,5,4,4,3,3]));assert max(SITE_COST.values())<=6
 class Dsp:
  def __init__(s,cap=64):
   s.cap=cap;s.wds,s.wtrs,s.wait,s.wsites,s.done,s.res={},{},set(),set(),set(),{}
   s.hm,s.ring,s.cw,s.w7,s.cur,s.snap,s.dec={},{},{},{},{},{},{}
   s.qd,s.tf,s.ts,s.re,s.ai,s.tr,s.hole,s.ret,s.idle=set(),{},set(),{},{},[],0,{},0
   s.cost=0;s.blk={};s.wakes=[];s.ev=[]
  def _hm(s,t):return s.hm.setdefault(t,0)
  def _rg(s,h):return s.ring.setdefault(h,[0,0,0,0,[[0,None]for _ in range(s.cap)]])
  def _tc(s,t):
   if s.tf.get(s._hm(t))and t not in s.ts:s.ts.add(t);s.tr.append(t);return True
   return False
  def set_term(s,h):s.tf[h]=True
  def reg_term(s,t,site):
   s.cost+=6
   if s._tc(t):s.w7[t]=SITE_IDS.index(site)|(3<<6);s.res[t]=s.res.get(t,0)+1;return True
   return False
  def reg_snapshot(s,t,a):s.cost+=3;g=s.wds.get(a,0);s.snap[t]=g;O["reg_load"]+=1;return g
  def reg_cond(s,site,cond):s.cost+=SITE_COST[site];return cond()
  def reg_publish(s,t,a,g,site,cur=0):
   s.cost+=6;assert a not in s.wtrs and t not in s.wait and t not in s.qd and site in SITE_IDS,site
   rid=SITE_IDS.index(site);s.w7[t]=rid|(1<<6);s.cur[t]=cur;s.snap[t]=g
   s.cw[a]=pack_claim(rid,s.ai.setdefault(t,len(s.ai)));s.wtrs[a]=t;s.wait.add(t)
  def reg_recheck(s,t,a,g):
   trm=bool(s.tf.get(s._hm(t)))
   if s.wds.get(a,0)==g and not trm:s.cost+=8;return"wtg"
   old=s.cw.get(a,0);s.cw[a]=0
   if old==0:s.cost+=11;return"clm"
   s.cost+=18;rid,idx=unpack_claim(old);assert idx==s.ai[t]and rid==(s.w7[t]&63);del s.wtrs[a];s.wait.discard(t)
   if s._tc(t):s.w7[t]=rid|(3<<6);return"trm"
   s.w7[t]=rid;s.dec[t]=SITE_IDS[rid];s.res[t]=s.res.get(t,0)+1;return"imm"
  def reg(s,t,a,g,site,cur=0):
   assert site in SITE_IDS,site
   if s.reg_term(t,site):return"trm"
   s.cost+=3;O["reg_load"]+=1;s.snap[t]=g;s.cost+=SITE_COST[site]
   s.reg_publish(t,a,g,site,cur);return s.reg_recheck(t,a,g)
  def claim_begin(s,a):
   O["disp_cnt"]+=1;old=s.cw.get(a,0)
   if old==0:s.cost+=7;O["o8"]+=1;return None
   s.cost+=10;s.cw[a]=0;rid,idx=unpack_claim(old);t=s.wtrs.pop(a);assert idx==s.ai[t]
   s.w7[t]=rid|(2<<6);s.wait.discard(t);assert t not in s.qd;s.qd.add(t);return t
  def prs(s,t):
   s.cost+=5;r=s._rg(s._hm(t));idx=r[0];r[0]=(idx+1)%(1<<64);assert(r[0]-r[1])%(1<<64)<=s.cap;return idx
  def push_store(s,t,idx):
   s.cost+=1;s._rg(s._hm(t))[4][idx%s.cap][1]=t;s.ev.append(("ptr-store",t))
   h=s._hm(t)
   if s.blk.get(h)==("hole",idx):s.wakes.append(s.blk.pop(h));s.ev.append(("hole-ptr-wak",t))
  def _wk(s,t,k,idx=None):
   h=s._hm(t)
   if s.blk.get(h)and s.blk[h][0]==k and(idx is None or s.blk[h][1]==idx):s.wakes.append(s.blk.pop(h))
  def push_ready(s,t):s.cost+=2;r=s._rg(s._hm(t));r[2]=(r[2]+1)%(1<<64);s.ev.append(("ready",t));s._wk(t,"idle")
  def push_seq(s,t,idx):s.cost+=2;s._rg(s._hm(t))[4][idx%s.cap][0]=(idx+1)%(1<<64);s.ev.append(("seq",t));s._wk(t,"hole",idx)
  def push_release(s,t,idx):s.push_ready(t);s.push_seq(t,idx)
  def cl_(s,a,*u):
   t=s.claim_begin(a)
   if t is None:return None
   idx=s.prs(t);s.push_store(t,idx);s.push_release(t,idx);return t
  def yield_requeue(s,t,cur):
   assert not s.ret.get(t);rid=s.w7[t]&63;s.cur[t]=cur;s.w7[t]=rid|(2<<6);s.cost+=7
   if s._tc(t):s.w7[t]=rid|(3<<6);return"trm"
   assert t not in s.qd and t not in s.wait;s.qd.add(t)
   idx=s.prs(t);s.push_store(t,idx);s.push_release(t,idx);return"queued"
  def dr1(s,h):
   r=s._rg(h);tail,head,ctr,seen,slots=r
   if tail==head:
    assert seen==ctr;s.cost+=7;s.idle+=1;s.blk[h]=("idle",ctr);return None
   seq,t=slots[head%s.cap]
   if seq!=(head+1)%(1<<64):
    s.cost+=4;s.hole+=1;s.blk[h]=("hole",head);return"hole"
   s.cost+=23;s.ev.append(("ptr-load",t));slots[head%s.cap][0]=(head+s.cap)%(1<<64);r[1]=(head+1)%(1<<64);r[3]=(seen+1)%(1<<64);s.qd.discard(t)
   rid=s.w7[t]&63;assert s.w7[t]>>6==2
   if s._tc(t):s.w7[t]=rid|(3<<6)
   else:s.w7[t]=rid
   s.dec[t]=SITE_IDS[rid];s.done.add(t);s.res[t]=s.res.get(t,0)+1;s.re[t]=h;return t
  def drain(s,hm=None):
   out=[]
   for h in([hm]if hm is not None else list(s.ring)):
    while True:
     t=s.dr1(h)
     if t is None or t=="hole":break
     out.append(t)
   return out
  def term_sweep(s,h,table):
   s.set_term(h);out=[]
   for t in table:
    a=[k for k,v in s.wtrs.items()if v==t]
    if a:out.append(s.cl_(a[0]))
   return out
  def dsp(s,a,*u):
   r=s.cl_(a)
   if r is not None:s.drain(s._hm(r))
   return r
  def bump(s,a,*u):s.wds[a]=(s.wds.get(a,0)+1)%(1<<64);O["gen_inc"]+=1;return s.dsp(a)
 dsp=D=Dsp();psites=set()
 def wc(thr,a,cond,site):
  psites.add(site)
  if D.reg_term(thr,site):return"trm"
  g=D.reg_snapshot(thr,a)
  if D.reg_cond(site,cond):return"runnable"
  D.reg_publish(thr,a,g,site);r=D.reg_recheck(thr,a,g)
  if r=="wtg":D.wsites.add(site)
  return r
 def disp_ilv():
  DB,PC="doorbell","prod-credit";d=Dsp();o=[]
  g=d.reg_snapshot("t0","a0");d.wds["a0"]=g+1;assert d.wds["a0"]!=g and"a0"not in d.wtrs;o.append("dk-b")
  g=d.reg_snapshot("t1","a");assert d.wds.get("a",0)==g;d.wds["a"]=g+1;assert d.cl_("a")is None
  d.reg_publish("t1","a",g,DB,cur=7);assert d.w7["t1"]==(0|(1<<6))and d.cur["t1"]==7
  assert d.reg_recheck("t1","a",g)=="imm"and d.dec["t1"]==DB and d.w7["t1"]==0 and d.dsp("a")is None;o.append("dk-p")
  g=d.reg_snapshot("t2","b");d.reg_publish("t2","b",g,DB);d.wds["b"]=g+1
  assert d.cl_("b")=="t2"and d.w7["t2"]==(0|(2<<6))and d.reg_recheck("t2","b",g)=="clm"
  assert d.drain()==["t2"]and d.dec["t2"]==DB and d.res["t2"]==1 and d.dsp("b")is None;o.append("pub-upd")
  assert d.reg("t3","c",0,DB)=="wtg"and d.bump("c")=="t3"and d.bump("c")is None and d.res["t3"]==1;o.append("dbl-cl_")
  d.wds["d"]=5;assert d.dsp("d")is None and d.reg("t4","d",5,DB)=="wtg"and d.bump("d")=="t4";o.append("cl_-1st")
  d.wds["cred:x"]=5;assert d.reg("prod","cred:x",5,PC)=="wtg";d.wds["cred:x"]=6
  assert d.cl_("cred:x")=="prod";d.wds["cred:x"]=7;assert d.cl_("cred:x")is None
  assert d.drain()==["prod"]and d.wds["cred:x"]-d.snap["prod"]==2 and d.res["prod"]==1;o.append("cr-coal")
  e=Dsp();e.hm["A"]=e.hm["B"]=e.hm["C"]=1
  for t in"ABC":assert e.reg(t,"w"+t,0,DB)=="wtg"
  ta,tb=e.claim_begin("wA"),e.claim_begin("wB");ia,ib=e.prs(ta),e.prs(tb)
  assert e.dr1(1)=="hole"and e.hole==1 and e._rg(1)[1]==0 and e.blk[1]==("hole",ia)
  e.push_store(tb,ib);e.push_release(tb,ib);assert e.blk.get(1)==("hole",ia)
  e.push_store(ta,ia);assert 1 not in e.blk and e.wakes[-1]==("hole",0)and("ptr-load","A")not in e.ev
  assert e.dr1(1)=="hole"and e.hole==2
  e.push_release(ta,ia);assert e.wakes[-1][0]=="hole"and e.drain(1)==["A","B"]
  tc=e.claim_begin("wC");ic=e.prs(tc);assert e.dr1(1)=="hole"
  e.push_store(tc,ic);assert e.dr1(1)=="hole";e.push_release(tc,ic);assert e.dr1(1)=="C"and e.dr1(1)is None and e._rg(1)[3]==e._rg(1)[2];o.append("pp-hole")
  o.append("pk-cl")
  assert d.reg("t5","e",0,DB)=="wtg"
  try:d.reg("t6","e",0,DB);assert False
  except AssertionError:pass
  assert d.bump("e")=="t5"and d.reg("issue","wave",0,"wave")=="wtg"and d.bump("wave")=="issue";o.append("sole")
  c=Dsp();c.wds["x"]=1;c0=c.cost;assert c.reg("r","x",0,PC)=="imm"and c.cost-c0==39
  c=Dsp();c.hm["y"]=9
  for cyc in range(3):
   assert c.reg("y","y%d"%cyc,0,DB)=="wtg";c0,i0,h0=c.cost,c.idle,c.hole
   assert c.dr1(9)is None and c._rg(9)[3]==c._rg(9)[2]==cyc
   ty=c.claim_begin("y%d"%cyc);iy=c.prs(ty);assert c.dr1(9)=="hole";c.push_store(ty,iy)
   assert c.dr1(9)=="hole";c.push_release(ty,iy);assert c.dr1(9)=="y"
   assert c.cost-c0==58<=68 and c.idle-i0==1 and c.hole-h0==2 and c.idle<=cyc+2 and c._rg(9)[3]==c._rg(9)[2]==cyc+1
  f=Dsp();f.hm["z"]=7;f.reg("z","wz",0,DB);assert f.dr1(7)is None
  tz=f.claim_begin("wz");iz=f.prs(tz);f.push_store(tz,iz);f.push_ready(tz)
  assert f.wakes[-1][0]=="idle"and f._rg(7)[2]-f._rg(7)[3]==1 and f.dr1(7)=="hole"and f._rg(7)[3]==0
  f.push_seq(tz,iz);assert f.wakes[-1]==("hole",iz)and f.dr1(7)=="z"and f._rg(7)[2]==f._rg(7)[3]==1 and f.dr1(7)is None;o.append("rdylag")
  o+=["c39-58","idl3","g64"];return o
 disp_tests=disp_ilv()
 def ring_cap(n):
  cap=4
  while cap<=3*n:cap*=2
  return cap
 assert(ring_cap(1),ring_cap(2),ring_cap(1<<16),ring_cap(1<<20),ring_cap(1<<31))==(4,8,1<<18,1<<22,1<<33)
 class Rng:
  def __init__(s,name,n,cons,ga=None):
   s.name,s.cons=name,cons;s.addr=_addr("ring:"+name,0x400000000);s.capc=ring_cap(n);s.tl=s.hd=0;s.next_cid=0;s.slts=[bytearray(24)for _ in range(s.capc)]
   for i in range(s.capc):st.pack_into("<Q",s.slts[i],0,i)
   s.sseq=list(range(s.capc));s.ga=ga or f" gen:{name}";D.wds.setdefault(s.ga,0)
  def resv(s):
   idx=s.tl;s.tl+=1;O["o29"]+=1;assert s.tl-s.hd<=s.capc;return idx
  def stor(s,idx,cid,seq,bufptr):
   assert cid<(1<<31);assert s.sseq[idx%s.capc]==idx,"hole reuse";ENTRY.pack_into(s.slts[idx%s.capc],0,idx+1,cid|(seq<<32),bufptr)
   s.sseq[idx%s.capc]=idx+1;O["o31"]+=1;D.bump(s.ga)
  def hrd(s):
   return(s.hd<s.tl and st.unpack_from("<Q",s.slts[s.hd%s.capc],0)[0]==s.hd+1==s.sseq[s.hd%s.capc])
  def pek(s):
   assert s.hrd();sw,cs,bufptr=ENTRY.unpack_from(s.slts[s.hd%s.capc],0);assert sw==s.hd+1;return(cs&0xFFFFFFFF,cs>>32,bufptr)
  def rhead(s):
   st.pack_into("<Q",s.slts[s.hd%s.capc],0,s.hd+s.capc);s.sseq[s.hd%s.capc]=s.hd+s.capc;s.hd+=1;O["o30"]+=1
 class Dirty:
  def __init__(s,bkts):
   s.bkts=bkts;s.hd=s.tl=None
  def _set(s,chan,nxt,prv):
   st.pack_into("<Q",chan.desc,56,nxt|(prv<<32));O["o12"]+=1
  def _get(s,chan):
   w7=DESC.unpack_from(chan.desc,0)[7];return w7&0xFFFFFFFF,w7>>32
  def lnk(s,chan):
   assert not chan.dl;idx=s.bkts.index(chan);prv=s.bkts.index(s.tl)+1 if s.tl else 0;s._set(chan,0,prv)
   if s.tl is not None:
    n,p=s._get(s.tl);s._set(s.tl,idx+1,p)
   else:s.hd=chan
   s.tl=chan;chan.dl=True;chan._pstore()
  def ulnk(s,chan):
   if not chan.dl:return
   nxt,prv=s._get(chan)
   if prv:
    pc=s.bkts[prv-1];n,p=s._get(pc);s._set(pc,nxt,p)
   else:s.hd=s.bkts[nxt-1]if nxt else None
   if nxt:
    nc=s.bkts[nxt-1];n,p=s._get(nc);s._set(nc,n,prv)
   else:s.tl=s.bkts[prv-1]if prv else None
   s._set(chan,0,0);chan.dl=False;chan._pstore()
  def ordr(s):
   out,chan,seen=[],s.hd,set()
   while chan is not None:
    assert id(chan)not in seen;seen.add(id(chan));out.append(chan.cid);nxt,_=s._get(chan);chan=s.bkts[nxt-1]if nxt else None
   return out
 class Chn:
  _next=[0];_tids={}
  def __init__(s,prod,cons,rng,rsz,cap=CAP,imm=False,dty=None):
   s.cid=rng.next_cid;rng.next_cid+=1;assert s.cid<(1<<31);s.key=(id(rng),s.cid);_seq=Chn._next[0];Chn._next[0]+=1;s.prod,s.cons,s.rng=prod,cons,rng;s.rsz,s.cap,s.imm=rsz,cap,imm
   s.bufs=[bytearray(64+cap*rsz)for _ in range(2)];s.cur=s.par=s.snext=s.eseq=0;s.mb=f" cred:{_seq}";D.wds[s.mb]=0
   s.ret=False;s.pend=None;s.dl=False;s.ep=s.act=0;s.dty=dty;s.eof_sent=False;s.eof_recv=False;s.desc=bytearray(72);s.rdesc=bytearray(40)
   s.bbase=0x100000000+_seq*0x40000;s.daddr=0x200000000+_seq*72;s.cons_desc=_addr("act:"+str(cons),0x500000000);s.gptr=s.cons_desc+16;s.tid=Chn._tids.setdefault(cons,len(Chn._tids));assert s.tid<(1<<32);s.ccode=rsz|(cap<<16)|(int(imm)<<27);s._init_pack()
  def mb_val(s):return DESC.unpack_from(s.desc,0)[5]
  def _mb_store(s,v):
   st.pack_into("<Q",s.desc,40,v%(1<<64));D.wds[s.mb]=v%(1<<64)
  def _w1(s):return(s.cur|(s.par<<11)|((s.snext&0xFFFFFFFF)<<12)|(int(s.ret)<<44)|(int(s.eof_sent)<<45)|(int(s.dl)<<46))
  def _pstore(s):
   st.pack_into("<Q",s.desc,8,s._w1());st.pack_into("<Q",s.desc,16,(s.ep&0xFFFFFFFF)|((s.act&0xFFFFFFFF)<<32));st.pack_into("<Q",s.desc,56,DESC.unpack_from(s.desc,0)[7])
  def _rdesc_store(s):
   st.pack_into("<Q",s.rdesc,0,(s.eseq&0xFFFFFFFF)|(int(s.eof_recv)<<32))
  def _init_pack(s):
   s.act_desc=_addr("act:"+str(s.prod),0x500000000)
   DESC.pack_into(s.desc,0,s.bbase,s._w1(),(s.ep&0xFFFFFFFF)|((s.act&0xFFFFFFFF)<<32),s.cid,s.rng.addr,0,s.cons_desc,0,s.act_desc)
   RDESC.pack_into(s.rdesc,0,(s.eseq&0xFFFFFFFF)|(int(s.eof_recv)<<32),s.daddr,s.bbase,s.tid|(s.ccode<<32),s.cons_desc)
  def dwords(s):return DESC.unpack_from(s.desc,0)
  def rdwords(s):return RDESC.unpack_from(s.rdesc,0)
  def outst(s):return s.snext-s.mb_val()
  def _ppend(s,rec_,rp):
   if isinstance(rec_,tuple):
    typ,flags,w1,w2,pay=rec_
    if typ==1:
     out=st.pack("<BBHIQQq",2,typ,flags,len(pay),w1,w2,-1 if rp is None else rp)
    else:
     assert len(pay)<=104;out=st.pack("<BBHIQQq",1,typ,flags,len(pay),w1,w2,-1 if rp is None else rp)+pay
   else:
    assert len(rec_)<=104;out=st.pack("<BBHIQQq",0,0,0,len(rec_),0,0,-1 if rp is None else rp)+rec_
   assert len(out)<=136;return out
  def _upend(s,b,source=None):
   kind,typ,flags,n,w1,w2,rp=st.unpack_from("<BBHIQQq",b,0)
   if kind==2:
    assert len(b)==32;assert source is not None and len(source)==n;body=bytes(source)
   else:
    body=b[32:32+n];assert len(body)==n
   return((typ,flags,w1,w2,body)if kind else body),(None if rp<0 else rp)
  def _resv(s,rec_,rp):
   loaded=s.mb_val();O["reg_load"]+=1;psites.add("prod-credit");O["o9"]+=1;seq=s.snext;entry=pl.get((s.key,seq),Ctr())
   if entry.get(("S","credit_check"),0)==0:
    pg(s.key,seq,"S","credit_check",4)
   else:
    pg(s.key,seq,"O","ord_rechk",4)
   if s.snext-loaded>=2:
    s.ret=True;s.pend=s._ppend(rec_,rp);s._pstore()
    if entry.get(("S","reg_waiter"),0)==0:
     pg(s.key,seq,"S","reg_waiter",39)
    else:
     pg(s.key,seq,"O","ord_rechk",8)
    result=D.reg(s.prod,s.mb,loaded,"prod-credit")
    if result=="wtg":D.wsites.add("prod-credit")
    return result
   return None
  def append(s,rec_,by=None,rp=None):
   assert(by or s.prod)==s.prod,"second prod";assert len(rec_)==s.rsz;assert not s.ret;assert s.cur<s.cap
   if s.cur==0:
    pkd=s._resv(rec_,rp)
    if pkd:return pkd
    s.act+=1
    if s.dty is not None:s.dty.lnk(s)
   off=64+s.cur*s.rsz;s.bufs[s.par][off:off+s.rsz]=rec_;s.cur+=1;O["o27"]+=1;s._pstore()
   if s.imm or s.cur==s.cap:return s.pub()
   return"A"
  def pub_b(s,typ=0,flags=0,word1=0,word2=0,pay=b"",rp=None):
   assert not hasattr(s,"_pub_state")or s._pub_state is None
   if typ!=0 and s.cur==0:
    pkd=s._resv((typ,flags,word1,word2,pay),rp)
    if pkd:return pkd
   assert s.cur>0 or typ!=0;count=s.cur;buf=s.bufs[s.par]
   if pay:
    assert len(pay)<=s.cap*s.rsz;buf[64:64+len(pay)]=pay
   HEADER.pack_into(buf,0,(s.snext&0xFFFFFFFF)|(count<<32)|(typ<<43)|(flags<<45),word1,word2,0,0,0,0,0);O["o16"]+=1;seq=s.snext
   pg(s.key,seq,"S","hdr",6);pg(s.key,seq,"O","polling",4);pg(s.key,seq,"O","dma",(HEADER.size+ENTRY.size+40)//8)
   idx=s.rng.resv();pg(s.key,seq,"S","ring_ldadd",1);s._pub_state=(idx,s.snext,s.par,count,flags,typ);return s._pub_state
  def pub_s(s,st=None):
   idx,seq,par,count,flags,typ=st or s._pub_state;s.rng.stor(idx,s.cid,seq,s.bbase+par*(64+s.cap*s.rsz));O["cp"]+=1
   for cmp_,amt in(("entry_stores",3),("slot_release",1),("gen_ldadd",2),("disp_cons",68),("cursor_parity_seq",6),("dirty_unlink",4),("loop_slack",6)):
    pg(s.key,seq,"S",cmp_,amt)
   pg(s.key,seq,"O","ord_rechk",6);s.snext+=1;s.par^=1;s.cur=0;s.ret=False;s._pub_state=None
   if typ==2:s.eof_sent=True
   if s.dty is not None:s.dty.ulnk(s)
   s._pstore();return"P"
  def pub(s,typ=0,flags=0,word1=0,word2=0,pay=b"",rp=None):
   begun=s.pub_b(typ,flags,word1,word2,pay,rp)
   if begun=="wtg":return"wtg"
   return s.pub_s(begun)
  def flush(s):return s.pub()if s.cur else"empty"
  def resm(s,source=None):
   assert s.ret and s.outst()<2;assert isinstance(s.pend,bytes);(rec_,rp),s.pend=s._upend(s.pend,source),None;s.ret=False
   if isinstance(rec_,tuple):
    typ,flags,w1,w2,pay=rec_;return s.pub(typ=typ,flags=flags,word1=w1,word2=w2,pay=pay),rp
   return s.append(rec_,rp=rp),rp
 by_id={}
 def mkc(p,c,rng,rs,**kw):
  ch=Chn(p,c,rng,rs,**kw);by_id[ch.key]=ch;return ch
 def cons(rng,process=None):
  assert wc(rng.cons,rng.ga,rng.hrd,site="doorbell")=="runnable"
  cid,seq,bufptr=rng.pek();chan=by_id[(id(rng),cid)];assert seq==chan.eseq;cbytes=64+chan.cap*chan.rsz;par,rem=divmod(bufptr-chan.bbase,cbytes);assert rem==0 and par in(0,1);buf=chan.bufs[par];hw=HEADER.unpack_from(buf,0);dw,rw=chan.dwords(),chan.rdwords();count=(hw[0]>>32)&0x7FF;typ=(hw[0]>>43)&3;flags=(hw[0]>>45)&0x7FFFF
  assert dw[3]==cid and dw[4]==rng.addr and dw[6]==chan.cons_desc and chan.gptr==dw[6]+16 and dw[8]==chan.act_desc and dw[0]==chan.bbase and dw[5]==chan.mb_val()==D.wds[chan.mb];assert rw[1]==chan.daddr and(rw[0]&0xFFFFFFFF)==chan.eseq and rw[2]==chan.bbase and rw[3]==chan.tid|(chan.ccode<<32);assert((rw[3]>>32)&0xFFFF,(rw[3]>>48)&0x7FF,(rw[3]>>59)&1)==(chan.rsz,chan.cap,int(chan.imm))
  assert hw[0]&0xFFFFFFFF==seq;recs=[bytes(buf[64+i*chan.rsz:64+(i+1)*chan.rsz])for i in range(count)];pay=bytes(buf[64:64+chan.cap*chan.rsz]);mb=chan.mb_val();ss=rng.sseq[rng.hd%rng.capc]
  if process:process(chan,recs,typ,flags,hw[1],hw[2],pay)
  if typ==2:assert not chan.eof_recv,"second EOF";chan.eof_recv=True
  assert chan.mb_val()==mb;assert rng.sseq[rng.hd%rng.capc]==ss;pg(chan.key,seq,"R","reg_waiter",39)
  for cmp_,amt in(("slot_load_compare",3),("entry_loads",2),("descriptor_seq_compare",4),("header_extract",3)):
   pg(chan.key,seq,"R",cmp_,amt)
  pg(chan.key,seq,"O","polling",4);pg(chan.key,seq,"O","ord_rechk",4);chan.eseq+=1;chan._mb_store(chan.mb_val()+1)
  for cmp_,amt in(("cred_ret",4),("disp_prod",68),("seq_advance",2),("slot_reset_head",3),("loop_slack",3)):
   pg(chan.key,seq,"R",cmp_,amt)
  pg(chan.key,seq,"O","ord_rechk",2);O["cred_ret"]+=1;O["cc"]+=1;O["o28"]+=count;D.dsp(chan.mb);rng.rhead();chan._rdesc_store();return chan,recs,typ,flags,hw[1],pay
 def rec(tag):return st.pack("<QQQ",tag,tag^0x5A5A,tag*7+1)
 def tags(rs):return[st.unpack("<QQQ",r)[0]for r in rs]
 S=[];D.wds["cr"]=5;seen=5;D.wds["cr"]=6
 assert D.dsp("cr")is None;assert D.reg("prod","cr",seen,"prod-credit")=="imm";assert D.reg("prod","cr",6,"prod-credit")=="wtg";assert D.dsp("cr")=="prod";S.append("reg")
 def root_index(table,digit):
  assert 0<=table<6,"invalid";return table*(1<<13)+((digit>>72)&0x1FFF)
 def shard_index(digit):return(digit>>56)&0xFFFF
 valid_roots={root_index(t,d<<72)for t in range(6)for d in(0,1,4096,8191)};assert len(valid_roots)==24 and max(valid_roots)<49152;assert 6*(1<<13)==49152 and 49152*(1<<16)==6*(1<<29)
 for bad in(6,7):
  try:root_index(bad,0);raise SystemExit
  except AssertionError as e:assert"invalid"in str(e)
 assert shard_index((0xABCD<<56)|(1<<72))==0xABCD;S.append("invalid-")
 def path_chan(name,prod,cons,rs=24):
  r=Rng(name,1,cons);return mkc(prod,cons,r,rs),r
 def ct(path,tch,amounts,mult=1):
  for cmp_,amt in amounts.items():tc(path,tch,cmp_,amt,mult)
 c1,r1=path_chan("tp-gr","gen","rootreq");c2,r2=path_chan("tp-rs","rootreq","shd");c3,r3=path_chan("tp-sr","shd","rootresp",104);c4,r4=path_chan("tp-rg","rootresp","genresp",104)
 digit=(5<<72)|(0xABCD<<56)|12345;req_rec=st.pack("<QQQ",digit&((1<<64)-1),((digit>>64)&0x1FFFFF)|(2<<21)|(7<<24)|(3<<44)|(1<<49),99);c1.append(req_rec);c1.flush();ct("comb","gen_req",{"header_tag_pack":4,"app":2,"cursor_full_loop":2})
 _,rs_,*_=cons(r1);w0,w1,w2=st.unpack("<QQQ",rs_[0]);assert root_index((w1>>21)&7,((w1&0x1FFFFF)<<64)|w0)==2*(1<<13)+5;ct("comb","root_req",{"load":len(rs_[0])//16+1,"store":2,"desc":1,"cur":2,"full_check":2,"prefix_extract":3,"in_loop":2,"base":2});c2.append(rs_[0]);c2.flush()
 _,rs_,*_=cons(r2);w0,w1,w2=st.unpack("<QQQ",rs_[0]);assert shard_index(((w1&0x1FFFFF)<<64)|w0)==0xABCD;assert w0&((1<<56)-1)==12345;ct("comb","shd",{"load":2,"extract_index":2,"stream_cursor":2,"in_loop":2,"base":1});tag=(7|(3<<20)|(1<<25)|(99<<28))
 resp_rec=bytes(96)+st.pack("<Q",tag);c3.append(resp_rec);c3.flush();ct("comb","shard_resp",{"address":2,"load_entry":96//16,"app":(len(resp_rec)+15)//16,"tag_assembly":3,"cursor_full_loop":3,"base":1});_,rs_,*_=cons(r3);assert st.unpack_from("<Q",rs_[0],96)[0]==tag;ct("comb","root_resp",{"load":(len(rs_[0])+15)//16,"store":7,"desc":1,"cur":2,"full_check":2,"prefix_extract":3,"in_loop":2,"base":2})
 c4.append(rs_[0]);c4.flush();_,rs_,*_=cons(r4);got_tag=st.unpack_from("<Q",rs_[0],96)[0];assert(got_tag&0xFFFFF,(got_tag>>20)&31,(got_tag>>28)&0xFFFFF)==(7,3,99)
 ct("comb","gen_resp",{"load":7,"extract_tag":3,"cur":1,"arrival_flag":1,"in_loop":2,"base":1});tc("comb","dma_req","dma",2*len(req_rec)//8);tc("comb","dma_resp","dma",2*len(resp_rec)//8);cex=sum(v for(path,_,_),v in tl.items()if path=="comb")
 assert cex==128,cex;prev_ring=None
 for hop in range(6):
  ch,rr=path_chan(f" tp-coll{hop}",f" coll{hop}",f" coll{hop+1}",48)
  if hop==0:
   ch.append(pp(9,1,0,0,3,77));ch.flush();ct("coll","gen",{"pack":3,"app":48//16,"cursor_full_loop":3,"base":2})
  else:
   _,rs_,*_=cons(prev_ring);g=up(rs_[0]);assert g["dest"]==9;ch.append(rs_[0]);ch.flush();ct("coll","intermediate",{"load":48//16,"store":3,"desc":1,"cur":2,"full_check":2,"prefix_extract":3,"in_loop":2,"base":1},mult=5)
  tc("coll","link","dma",48//8,mult=6);prev_ring=rr
 _,rs_,*_=cons(prev_ring);assert up(rs_[0])["pay"]==77;ct("coll","hm",{"load":3,"extract":2,"stream_cursor":2,"in_loop":2,"base":1});seen_gen=D.wds[r4.ga];assert D.wds[r4.ga]==seen_gen;ct("coll","home_pri",{"load_gen":1,"compare":1,"branch":1})
 lex=sum(v for(path,_,_),v in tl.items()if path=="coll");assert lex==145,lex;assert cex+28+4+4==164;assert lex+12+4+7==168;S.append("touch-pa");rng=Rng("basic",1,"con");assert rng.capc==4;chan=mkc("prod","con",rng,24)
 try:chan.append(rec(1),by="intruder");raise SystemExit
 except AssertionError as e:assert"second prod"in str(e)
 for i in range(CAP):chan.append(rec(i))
 got,recs,typ,*_=cons(rng);assert got is chan and tags(recs)==list(range(CAP))and typ==0;S.append("ownershi");ring2=Rng("cred",1,"c2");ch2=mkc("p2","c2",ring2,24);sent=[]
 for chunk in range(2):
  for i in range(CAP):ch2.append(rec(chunk*100+i));sent.append(chunk*100+i)
 assert ch2.append(rec(200),rp=200)=="wtg";sent.append(200);assert ch2.ret and ch2.cur==0 and ch2._upend(ch2.pend)[1]==200
 dlv=[];_,recs,*_=cons(ring2);dlv+=tags(recs);assert"p2"not in D.wait;assert ch2.resm()==("A",200)
 for i in range(1,CAP):ch2.append(rec(200+i));sent.append(200+i)
 while ring2.hrd():
  _,recs,*_=cons(ring2);dlv+=tags(recs)
 assert dlv==sent;S.append("cred-w");ring3=Rng("hole",2,"c3");ca=mkc("pA","c3",ring3,24);cb=mkc("pB","c3",ring3,24)
 for i in range(3):ca.append(rec(1000+i));cb.append(rec(2000+i))
 state_a=ca.pub_b();state_b=cb.pub_b();assert state_b[0]==state_a[0]+1;cb.pub_s(state_b);assert not ring3.hrd();assert wc("c3",ring3.ga,ring3.hrd,site="doorbell")=="wtg"
 ca.pub_s(state_a);assert"c3"not in D.wait;f,ra,*_=cons(ring3);s2,rb,*_=cons(ring3);assert f is ca and s2 is cb;assert tags(ra)==[1000,1001,1002]and tags(rb)==[2000,2001,2002]
 S.append("doorbell");ring4=Rng("fwd",1,"hm");out=mkc("fwd","hm",ring4,24)
 for chunk in range(2):
  for i in range(CAP):out.append(rec(3000+chunk*100+i))
 inbound=[rec(4000+i)for i in range(5)];assert uk(pk(7,1,3,0,12345,999,555))["resume_index"]==12345
 def forward(index):
  while index<len(inbound):
   if out.append(inbound[index],rp=index)=="wtg":
    return index
   index+=1
  return index
 assert forward(0)==0 and out._upend(out.pend)[1]==0;dlv=[];_,recs,*_=cons(ring4);dlv+=tags(recs);assert out.resm()==("A",0);assert forward(1)==5;out.flush()
 while ring4.hrd():
  _,recs,*_=cons(ring4);dlv+=tags(recs)
 assert dlv==([3000+i for i in range(CAP)]+[3100+i for i in range(CAP)]+[4000+i for i in range(5)])
 S.append("chunk-co");req_ring,resp_ring=Rng("req",1,"rt_"),Rng("resp",1,"gr");req=mkc("gen-req","rt_",req_ring,24);resp=mkc("rt_-resp","gr",resp_ring,24)
 for chunk in range(2):
  for i in range(CAP):req.append(rec(5000+chunk*100+i))
 assert req.append(rec(5200))=="wtg"
 for i in range(4):resp.append(rec(6000+i))
 resp.flush();_,recs,*_=cons(resp_ring);assert tags(recs)==[6000,6001,6002,6003]and"gen-req"in D.wait;cons(req_ring);assert req.resm()[0]=="A"
 bulk_ring,regen_ring=Rng("bulk",1,"rb"),Rng("regen",1,"rr");bulk=mkc("gen-bulk","rb",bulk_ring,24);regen=mkc("gen-regen","rr",regen_ring,24,cap=PCAP,imm=True)
 for chunk in range(2):
  for i in range(CAP):bulk.append(rec(8000+chunk*100+i))
 assert bulk.append(rec(8200))=="wtg";assert regen.append(rec(8300))=="P";_,recs,*_=cons(regen_ring);assert tags(recs)==[8300];assert"gen-bulk"in D.wait
 S.append("response");bkts=[];ring6=Rng("dirty",4,"c6");dty=Dirty(bkts);ba=mkc("gen","c6",ring6,24,dty=dty)
 bb=mkc("gen","c6",ring6,24,dty=dty);bc=mkc("gen","c6",ring6,24,dty=dty);bd=mkc("gen","c6",ring6,24,dty=dty);bkts+=[ba,bb,bc,bd];ba.ep=0;ba.append(rec(7000));bb.ep=1;bb.append(rec(7001));assert dty.ordr()==[ba.cid,bb.cid]
 for i in range(CAP-1):ba.append(rec(7010+i))
 assert dty.ordr()==[bb.cid];ba.ep=3;ba.append(rec(7020));assert dty.ordr()==[bb.cid,ba.cid]
 def tick(ep,th=4):
  flushed=[]
  while dty.hd is not None and(ep-dty.hd.ep)%(1<<32)>=th:
   assert dty.hd.cur>0;flushed.append(dty.hd.cid);dty.hd.flush()
  return flushed
 assert tick(5)==[bb.cid]and tick(7)==[ba.cid];bc.ep=8;bc.append(rec(7030));bc.append(rec(7031));bd.ep=9
 for i in range(QMIN+1):bd.append(rec(7040+i))
 assert bc.cur==2<QMIN and bd.cur==QMIN+1 and dty.ordr()==[bc.cid,bd.cid];qcache={}
 def qflush(gen):
  hd=dty.hd;key=(gen,hd.cid if hd else None,hd.act if hd else None,hd.cur if hd else 0)
  if qcache.get("key")==key:
   O["o26"]+=1;return[]
  flushed=[]
  while True:
   O["qexam"]+=1;O["qcost"]+=6;hd=dty.hd
   if hd is None or hd.cur<QMIN:break
   flushed.append(hd.cid);hd.flush()
  hd=dty.hd;qcache["key"]=(gen,hd.cid if hd else None,hd.act if hd else None,hd.cur if hd else 0);return flushed
 assert qflush(1)==[]and O["qexam"]==1;assert bd.dl and bd.cur==QMIN+1;assert qflush(1)==[]and O["qexam"]==1;assert O["o26"]==1
 assert tick(12)==[bc.cid];assert qflush(2)==[bd.cid]and dty.ordr()==[];assert O["qexam"]==3;assert O["qcost"]==6*O["qexam"]==18;O["o39"]+=1;dlv=[]
 while ring6.hrd():
  _,recs,*_=cons(ring6);dlv+=tags(recs)
 assert sorted(dlv)==sorted([7000,7001,7020,7030,7031]+[7010+i for i in range(CAP-1)]+[7040+i for i in range(QMIN+1)]);S.append("dirty-ag")
 class AgeFwd:
  def __init__(s,nb,unit,th):
   s.unit,s.th,s.recs=unit,th,0;s.rng=Rng(f" age{nb}-{unit}-{th}",nb,"age-cons");s.bkts=[];s.dty=Dirty(s.bkts)
   for i in range(nb):
    s.bkts.append(mkc("age-fwd","age-cons",s.rng,24,dty=s.dty))
   s.flushed=[]
  def ep(s):return s.recs//s.unit
  def cchunk(s,recs):
   for bi,tag in recs:
    ch=s.bkts[bi]
    if ch.cur==0:ch.ep=s.ep()&0xFFFFFFFF
    assert ch.append(rec(tag))in("A","P");s.recs+=1;s.drain()
   while(s.dty.hd is not None and(s.ep()-s.dty.hd.ep)%(1<<32)>=s.th):
    hd=s.dty.hd;s.flushed.append((hd.cid,hd.cur,s.recs));assert hd.flush()=="P"
   s.drain()
  def drain(s):
   got=[]
   while s.rng.hrd():
    _,rs,*_=cons(s.rng);got+=tags(rs)
   return got
 for chunk_size in(1,4,16,64):
  fwd=AgeFwd(2,4,17);fwd.cchunk([(0,21000)]);fed=1
  while not fwd.flushed:
   n=min(chunk_size,200-fed);fwd.cchunk([(1,21100+fed+i)for i in range(n)]);fed+=n;assert fed<=200
   if chunk_size==1 and fed<=67:
    assert not fwd.flushed
  cid,count,at_records=fwd.flushed[0];assert cid==fwd.bkts[0].cid and count==1;assert 64<at_records<=68+chunk_size,(chunk_size,at_records);fwd.drain()
 fwd=AgeFwd(9,4,17)
 for bi in range(8):fwd.cchunk([(bi,22000+bi)])
 fed=8
 while len(fwd.flushed)<8:
  fwd.cchunk([(8,22100+fed)]);fed+=1;assert fed<500
 assert len(fwd.flushed)==8;assert all(at>64 for _,_,at in fwd.flushed);fwd.drain();S.append("rec-e")
 hb,hp=Rng("hb",1,"insert"),Rng("hp",1,"insert");hbulk=mkc("l1d","insert",hb,24);hpri=mkc("l1pd","insert",hp,48,cap=PCAP,imm=True)
 for i in range(4):hbulk.append(rec(9000+i))
 hbulk.flush();hpri.append(pp(11,22,3,0,5,1));ordr,brecs,bcur=[],None,0
 while bcur<4 or hp.hrd():
  O["o17"]+=1
  if hp.hrd():
   _,recs,*_=cons(hp);ordr.append(up(recs[0])["type"]);continue
  if brecs is None:_,brecs,*_=cons(hb)
  ordr.append(tags([brecs[bcur]])[0]);bcur+=1
 assert ordr==[3,9000,9001,9002,9003]
 class Obx:
  LIMITS={"admit":5,"dem":6,"stop":8,"done":8,"part":8};KINDS=["admit","dem","stop","done","part"]
  def __init__(s,name,igen):
   s.name,s.igen=name,igen;s.cap=8;s.gen=f" outbox-gen:{name}";D.wds[s.gen]=0;s.rng=[None]*s.cap;s.tl=s.hd=0;s.wr=None
  @property
  def items(s):
   return[s._unpack(s.rng[(s.hd+k)%s.cap])for k in range((s.tl-s.hd)%(1<<64))]
  @property
  def slts(s):return[s.wr]if s.wr is not None else[]
  TYPE_KIND={0:"admit",8:"dem",5:"stop",4:"done",1:"part"}
  def _pack(s,kind,rec_):
   assert len(rec_)==48 and s.TYPE_KIND[up(rec_)["type"]]==kind,(kind,up(rec_)["type"]);return rec_
  def _unpack(s,b):
   assert len(b)==48;return s.TYPE_KIND[up(b)["type"]],b
  def occ(s):return(s.tl-s.hd)%(1<<64)+(1 if s.wr is not None else 0)
  def can_enq(s,kind):return s.occ()<s.LIMITS[kind]
  def wslot(s,rec_,kind):
   assert s.can_enq(kind)and s.wr is None;assert s.rng[s.tl%s.cap]is None;s.wr=s._pack(kind,rec_);O["o24"]+=1
  def ptail(s):
   assert s.wr is not None;s.rng[s.tl%s.cap]=s.wr;s.wr=None;s.tl=(s.tl+1)%(1<<64);O["o25"]+=1;D.bump(s.gen)
  def try_enq(s,rec_,kind):
   if not s.can_enq(kind):
    O["o23"]+=1;return False
   s.wslot(rec_,kind);s.ptail();O["o22"]+=1;return True
  def deq(s):
   assert(s.tl-s.hd)%(1<<64)>0,"tail publication";entry=s.rng[s.hd%s.cap];assert isinstance(entry,bytes);kind,rec_=s._unpack(entry);s.rng[s.hd%s.cap]=None;s.hd=(s.hd+1)%(1<<64)
   O["o21"]+=1;D.bump(s.igen);return kind,rec_
 class OP:
  def __init__(s,name,outbox,chan):
   s.name,s.outbox,s.chan=name,outbox,chan
  def step(s):
   if s.chan.ret:return s.chan.resm()[0]
   if not s.outbox.items:
    return wc(s.name,s.outbox.gen,lambda:bool(s.outbox.items),site="outbox")
   kind,rec_=s.outbox.deq();return s.chan.append(rec_)
 probe_out=Obx("probe","i2g");D.wds["i2g"]=0
 for i in range(5):
  assert probe_out.try_enq(pp(1,2,0,0,i,i),"admit")
 assert not probe_out.try_enq(pp(1,2,0,0,9,9),"admit");assert probe_out.try_enq(pp((1<<63)-1,2,8,0,0,16),"dem");assert not probe_out.try_enq(pp((1<<63)-1,2,8,0,0,17),"dem")
 assert probe_out.try_enq(pp((1<<63)-1,2,5,0,0,77),"stop");assert probe_out.try_enq(pp((1<<63)-1,2,4,0,0,1),"done");assert[k for k,_ in probe_out.items]==(["admit"]*5+["dem","stop","done"])
 D.wds["insert3-gen"]=0;drain_out=Obx("drain","insert3-gen");up_ring=Rng("admit-up",1,"l1admit");up_chan=mkc("ap","l1admit",up_ring,48,cap=PCAP,imm=True)
 prod=OP("ap",drain_out,up_chan);assert prod.step()=="wtg"and"ap"in D.wait;assert drain_out.try_enq(pp(1,2,0,0,1,1),"admit");assert"ap"not in D.wait
 assert prod.step()=="P";assert drain_out.try_enq(pp(1,2,0,0,2,2),"admit");assert prod.step()=="P";assert drain_out.try_enq(pp(1,2,0,0,3,3),"admit")
 assert prod.step()=="wtg";assert up_chan.ret and not drain_out.items;assert drain_out.try_enq(pp(1,2,0,0,4,4),"admit");assert"ap"in D.wait;_,recs,*_=cons(up_ring);assert up(recs[0])["tag"]==1
 assert prod.step()=="P";_,recs,*_=cons(up_ring);assert up(recs[0])["tag"]==2;assert prod.step()=="P";got_tags=[]
 while up_ring.hrd():
  _,recs,*_=cons(up_ring);got_tags.append(up(recs[0])["tag"])
 assert got_tags==[3,4];S.append("outbox-d");admit_out=Obx("admit2","i2g");part_out=Obx("part2","i2g")
 for i in range(5):
  assert admit_out.try_enq(pp(7,2,0,0,i,i),"admit")
 assert admit_out.try_enq(pp((1<<63)-1,2,8,0,0,16),"dem")
 class DS:
  RATE=16
  def __init__(s,name,src=2):
   s.st,s.blks,s.last="none",None,0;s.gen=f" dem-enqueued:{name}";D.wds[s.gen]=0;s.src=src;s.fin=False;s.cnt=True;s.ev=[];s.slot=bytearray(32)
  def _wbyte(s,off,v):s.slot[off]=v
  def _wword(s,off,v):st.pack_into("<Q",s.slot,off,v%(1<<64))
  def sfields(s):
   sta,fl=s.slot[0],s.slot[1];assert s.slot[2:8]==bytes(6)and fl<4;w1,gen,w3=st.unpack_from("<QQQ",s.slot,8);return sta,fl,w1|(w3<<64),gen
  def iset(s,b,fin=False):
   assert 1<=b<(1<<79)
   if not fin and b==s.last:return"deduped"
   if s.st=="pu":
    O["o11"]+=1;return"sp"
   if not fin and b-s.last<s.RATE:
    O["o10"]+=1;return"rl"
   if s.st=="E":s.ireset()
   assert s.st=="none";s.cnt=not(fin and b==s.last);s.blks=b;s.last=b;s.fin=fin;s._wword(8,b);s._wword(24,b>>64);s._wbyte(1,(int(s.cnt)<<1)|int(s.fin));s.ev.append(("dem-field",b,s.cnt,fin))
   s._wbyte(0,1);s.st="pu";s.ev.append(("dem-state",b));return"pending"
  def ireset(s):
   assert s.st=="E";s._wbyte(0,0);s._wword(8,0);s._wword(24,0);s._wbyte(1,0);s.st,s.blks="none",None;s.fin=False;return"reset"
  def ibegin(s,outbox):
   if s.st!="pu":return"no-dem"
   st,fl,blks,gen=s.sfields();assert st==1 and blks==s.blks and fl==((int(s.cnt)<<1)|int(s.fin));pay=blks|(int(s.cnt)<<94)|(int(s.fin)<<95);rec_=pp((1<<63)-1,s.src,8,0,0,pay)
   if not outbox.can_enq("dem"):return"blk"
   outbox.wslot(rec_,"dem");return"sw"
  def ipub(s,outbox):
   outbox.ptail();s._wbyte(0,2);s.st="E";gen=(s.sfields()[3]+1)%(1<<64);s._wword(16,gen);D.wds[s.gen]=gen;D.dsp(s.gen);return"E"
  def itry(s,outbox):
   begun=s.ibegin(outbox);return s.ipub(outbox)if begun=="sw"else begun
  def wenq(s,istep,interleave=None):
   while True:
    gen=s.sfields()[3];assert D.wds[s.gen]==gen;O["reg_load"]+=1;psites.add("final");s.ev.append(("gen-load",gen));s.ev.append(("state-check",s.st))
    if s.st=="E":return"E"
    if interleave is not None:
     interleave();interleave=None
    result=D.reg("issue-final",s.gen,gen,"final");s.ev.append(("reg",gen,result))
    if result=="wtg":D.wsites.add("final")
    if result=="imm":continue
    istep()
  def fdemand(s,outbox,final_b,istep,eof):
   while True:
    if s.st=="pu":s.wenq(istep)
    if s.st=="E":s.ireset()
    if s.st=="none":
     assert s.iset(final_b,fin=True)=="pending";break
   s.wenq(istep);s.ireset();eof();return"eof"
 ds=DS("main");assert ds.iset(17)=="pending";assert ds.iset(18)=="sp";assert ds.blks==17 and ds.last==17;pend={t:pk(t,1,2,t,100+t,1000+t,2000+t)for t in range(2)}
 bulk2_ring=Rng("bulk2",1,"insert2",ga="i2g");bulk2=mkc("l1d2","insert2",bulk2_ring,24);bulk2.append(rec(9100));bulk2.flush();grant_ring=Rng("grant2",1,"insert2",ga="i2g")
 grant_chan=mkc("l1gd","insert2",grant_ring,48,cap=PCAP,imm=True);rr2=Rng("reply2",1,"insert2",ga="i2g");reply_chan=mkc("l1rd","insert2",rr2,48,cap=PCAP,imm=True);sord=[]
 def iscan():
  while grant_ring.hrd():
   _,recs,*_=cons(grant_ring);g=up(recs[0]);assert g["type"]==2
   for part in(0,1):
    assert part_out.try_enq(pp(7,2,1,part,g["tag"],part),"part")
   sord.append("grant")
  while rr2.hrd():
   _,recs,*_=cons(rr2);g=up(recs[0]);assert g["type"]==3;del pend[g["tag"]];sord.append("reply")
  if ds.st=="pu":
   result=ds.itry(admit_out);sord.append("dem-"+result)
  O["o17"]+=1
  if bulk2_ring.hrd():
   if len(pend)>=2:
    sord.append("bulk-paused")
   else:
    _,recs,*_=cons(bulk2_ring);assert tags(recs)==[9100];pend[2]=pk(2,1,0,0,102,1002,2002);sord.append("bulk")
 grant_chan.append(pp(2,7,2,0,0,0));iscan();assert sord==["grant","dem-blk","bulk-paused"];assert bulk2_ring.hrd()and len(pend)==2;assert D.wds[bulk2.mb]==0
 reply_chan.append(pp(2,7,3,0,1,0));iscan();assert sord[-3:]==["reply","dem-blk","bulk"];assert set(pend)=={0,2}
 up2_ring=Rng("admit-up2",1,"l1admit2");up2_chan=mkc("admit-prod2","l1admit2",up2_ring,48,cap=PCAP,imm=True);producer2=OP("admit-prod2",admit_out,up2_chan);gen_before=D.wds["i2g"]
 assert producer2.step()=="P";assert D.wds["i2g"]==gen_before+1;gen_seen=D.wds[ds.gen];assert ds.st=="pu";iscan();assert sord[-1]=="dem-E"
 assert ds.st=="E"and D.wds[ds.gen]!=gen_seen;assert ds.wenq(lambda:None)=="E";assert[k for k,_ in admit_out.items]==(["admit"]*4+["dem","dem"])
 assert up(admit_out.items[-1][1])["pay"]&((1<<94)-1)==17;assert ds.ireset()=="reset";assert ds.st=="none"and ds.last==17;assert ds.iset(18)=="rl"and ds.st=="none";assert ds.iset(33)=="pending"
 iscan();assert sord[-1]=="dem-blk";assert producer2.step()=="P";iscan();assert sord[-1]=="dem-E";assert ds.ireset()=="reset"
 assert[up(r)["pay"]&((1<<94)-1)for k,r in admit_out.items if k=="dem"]==[16,17,33];assert wc("insert2","i2g",lambda:grant_ring.hrd()or rr2.hrd()or bulk2_ring.hrd()or(ds.st=="pu"and admit_out.can_enq("dem")),site="home")=="wtg"
 grant_chan.append(pp(2,7,2,0,9,0));assert"insert2"not in D.wait;iscan();S.append("second-d");S.append("dem-r")
 m2_out=Obx("m2","i2g");m2=DS("m2",src=4);assert m2.iset(64)=="pending";assert m2.ibegin(m2_out)=="sw";assert m2.st=="pu"and not m2_out.items
 try:m2_out.deq();raise SystemExit
 except AssertionError as e:assert"tail publication"in str(e)
 assert m2.ipub(m2_out)=="E"and m2.st=="E";assert up(m2_out.deq()[1])["pay"]&((1<<94)-1)==64;S.append("dem-p");tho=Obx("third","i2g")
 for i in range(5):
  assert tho.try_enq(pp(1,2,0,0,i,i),"admit")
 assert tho.try_enq(pp((1<<63)-1,2,8,0,0,16),"dem");third=DS("third");D.wds["wt"]=0
 assert third.iset(40)=="pending";assert third.itry(tho)=="blk";assert wc("it3","wt",lambda:False,site="window")=="wtg"
 D.bump("wt");assert"it3"not in D.wait;assert third.iset(41)=="sp";assert third.st=="pu"and third.blks==40 and third.last==40
 assert[k for k,_ in tho.items].count("dem")==1;assert wc("it3","wt",lambda:False,site="window")=="wtg";tho.deq();assert third.itry(tho)=="E"
 assert[up(r)["pay"]&((1<<94)-1)for k,r in tho.items if k=="dem"]==[16,40];D.bump("wt");assert"it3"not in D.wait
 assert third.iset(42)=="rl";assert third.iset(56)=="pending"and third.last==56;assert third.itry(tho)=="blk";tho.deq();assert third.itry(tho)=="E"
 assert[up(r)["pay"]&((1<<94)-1)for k,r in tho.items if k=="dem"]==[16,40,56];big=(1<<70)+17
 assert up(pp((1<<63)-1,2,8,0,0,big))["pay"]==big;assert big<(1<<96);S.append("third-de");S.append("pending-");big_out=Obx("bigb","i2g");big_ds=DS("bigb",src=9);big_b=(1<<78)+12345;assert big_ds.iset(big_b)=="pending";assert big_ds.sfields()==(1,2,big_b,0);assert st.unpack_from("<Q",big_ds.slot,24)[0]==big_b>>64
 assert big_ds.itry(big_out)=="E"and up(big_out.items[-1][1])["pay"]==big_b|(1<<94);S.append("dem-s")
 wrap_out=Obx("genwrap","i2g");wrap_ds=DS("genwrap",src=10);wrap_ds._wword(16,(1<<64)-1);D.wds[wrap_ds.gen]=(1<<64)-1;assert wrap_ds.iset(16)=="pending"and wrap_ds.sfields()[3]==(1<<64)-1
 assert wrap_ds.wenq(lambda:None,interleave=lambda:wrap_ds.itry(wrap_out))=="E";assert wrap_ds.sfields()[3]==0 and("reg",(1<<64)-1,"imm")in wrap_ds.ev;S.append("dem-g")
 wr=Rng("w",1,"w-cons");w=mkc("w-prod","w-cons",wr,104);w.cur=1;w._pstore();w._mb_store(7);w.cur=2;w._pstore();assert w.mb_val()==7 and w.dwords()[1]&0x7FF==2
 w.eseq=3;w._rdesc_store();w.cur=3;w._pstore();assert w.rdwords()[0]==3 and w.mb_val()==7
 wd=DS("w",src=11);wd._wword(16,41);D.wds[wd.gen]=41;assert wd.iset((1<<70)+5)=="pending"and wd.sfields()[3]==41;wo=Obx("w","i2g");assert wd.itry(wo)=="E"and wd.sfields()==(2,2,(1<<70)+5,42);S.append("word-sto")
 ret_ring=Rng("ret136",1,"ret-cons");ret_ch=mkc("ret-prod","ret-cons",ret_ring,104)
 for chunk in range(2):
  for i in range(CAP):ret_ch.append(bytes([chunk*CAP+i])*104)
  ret_ch.flush()
 assert ret_ch.append(bytes([99])*104,rp=99)=="wtg"and len(ret_ch.pend)==136;cons(ret_ring);assert ret_ch.resm()==("A",99);S.append("retained");_bs=globals().get("_B_SRC")
 if _bs is None:
  import os as _os;_bs=open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"routing_check_b.py")).read()
 _ctx=dict(globals());_ctx.update(locals());exec(compile(_bs,"routing_check_b.py","exec"),_ctx,_ctx)
 assert set(SITE_IDS)<=psites,psites;assert set(SITE_IDS)<=D.wsites,(D.wsites,psites)
 assert O["scost"]==6*O["sexam"]>0;assert O["qcost"]==6*O["qexam"]
 assert O["cp"]>0 and O["cred_ret"]>0;assert O["o16"]==O["cp"];assert O["o29"]==O["cp"];assert O["o31"]==O["cp"]
 assert O["cred_ret"]==O["cc"];assert O["o30"]==O["cc"];assert O["o9"]>=O["cp"];assert O["gen_inc"]>=O["cp"]
 assert O["disp_cnt"]>=O["cc"];chtot=[]
 for(cid,seq),entry in pl.items():
  assert pub_total(cid,seq,"S")<=140,(cid,seq);assert pub_total(cid,seq,"R")<=131,(cid,seq);assert pub_total(cid,seq,"O")<=40,(cid,seq);total=pub_total(cid,seq);chtot.append(total);assert total<=311<320,(cid,seq,total)
 assert max(chtot)<=311
 for side,lims in _pub_limits.items():
  for cmp_,lim in lims.items():assert max(e.get((side,cmp_),0)for e in pl.values())==lim,(side,cmp_,lim)
 assert cex+4+4*320==1412;assert lex+4+6*320==2069;S.append("executed")
 return{"cs":CAP,"ps":PCAP,"pp":16,"qs":QMIN,"rmn":4,"hb":64,"pi":311,"ri":39,"di":68,"din":disp_tests,"pb":320,"cb":comb_base,"cc":164,"cw":1412,"clb":coll_base,"clc":168,"clw":2069,"rdy":"mpsc","trm":"sep","ros":49152,"trig":1048576,"qsc":"head","qe":6,"slb":128,"tld":1048576,"dlm":16,"acct":"d+e+p","sls":4,"dmp":96,"dmb":94,"ws":sorted(psites),"wt":sorted(D.wsites),"shs":65536,"mxc":max(chtot),"chu":len(chtot),"ct":cex,"lt":lex,"ops":dict(sorted(ops.items())),"scn":S,"wave":{**wave_backpressure_check(seed),"aco":_ctx["ajr"]}}
