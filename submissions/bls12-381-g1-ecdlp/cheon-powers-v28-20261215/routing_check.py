"""v28 routing+handoff+wave+parked check.""";import random,struct;from collections import Counter
def pp(dest,src,typ,part,tag,pay):
 import struct as s;assert dest<(1<<63)and src<(1<<63)and typ<16 and part<4;assert tag<(1<<32)and pay<(1<<220);r=pay>>28
 return s.pack("<QQQQQQ",dest|((typ&1)<<63),src|(((typ>>1)&1)<<63),tag|(part<<32)|(((typ>>2)&3)<<34)|((pay&((1<<28)-1))<<36),r&((1<<64)-1),(r>>64)&((1<<64)-1),(r>>128)&((1<<64)-1))
def up(rec):
 import struct as s;assert len(rec)==48
 w=s.unpack("<QQQQQQ",rec);return{"dest":w[0]&((1<<63)-1),"src":w[1]&((1<<63)-1),"type":(w[0]>>63)|(((w[1]>>63)&1)<<1)|(((w[2]>>34)&3)<<2),"part":(w[2]>>32)&3,"tag":w[2]&0xFFFFFFFF,"payload":((w[2]>>36)|(w[3]<<28)|(w[4]<<92)|(w[5]<<156))&((1<<220)-1)}
def pk(tag,st,pcnt2,side,resm,prefix,leaf_id,flags=0,parity=0,asm_idx=0,asm_gen=0):
 import struct as s;assert pcnt2<=4096 and resm<(1<<58)and side<2 and flags<64 and parity<2 and st<=5;assert prefix<(1<<216)and leaf_id<(1<<119);assert asm_idx<1024 and asm_gen<(1<<16);b=bytearray(64);s.pack_into("<I",b,0,tag);b[4]=st
 s.pack_into("<H",b,5,pcnt2);b[7]=side|(flags<<1);s.pack_into("<Q",b,8,resm|(parity<<58));b[16:43]=prefix.to_bytes(27,"little");b[43:58]=leaf_id.to_bytes(15,"little");s.pack_into("<HH",b,58,asm_idx,asm_gen);return bytes(b)
def uk(b):
 import struct as s;assert len(b)==64 and b[62:]==bytes(2);pc_=s.unpack_from("<H",b,5)[0];rw=s.unpack_from("<Q",b,8)[0];ai,ag=s.unpack_from("<HH",b,58);assert pc_<=4096 and pc_>>13==0 and rw>>59==0 and ai<1024;return{"tag":s.unpack_from("<I",b,0)[0],"state":b[4],"pcnt2":pc_,"side":b[7]&1,"flags":b[7]>>1,"resume_index":rw&((1<<58)-1),"parity":(rw>>58)&1,"prefix":int.from_bytes(b[16:43],"little"),"leaf_id":int.from_bytes(b[43:58],"little"),"asm_idx":ai,"asm_gen":ag}
pack_priority=pp;unpack_priority=up;pack_pending=pk;unpack_pending=uk
def beta_checks(seed,P_FIELD,BETA):
 p=P_FIELD;assert pow(BETA,3,p)==1 and BETA!=1;widths=[48]*7+[45];offsets=[48*i for i in range(8)];rng=random.Random(seed^0xBE7A);cases=[0,1,2,p-2,p-1]+[rng.randrange(p)for _ in range(2000)]
 for x in cases:
  S=sum((BETA*((x>>off)&((1<<w)-1))*(1<<off))%p for w,off in zip(widths,offsets));assert S<8*p and S%p==BETA*x%p;q0=((((S>>368)+1)<<368)-1)//p;out=S-q0*p
  if out<0:
   out+=p
  assert out==BETA*x%p and out<p;bx=BETA*x%p;s=x+bx;t=(p-s)%(1<<384);out2=(t+p)%(1<<384)if s>p else t
  if x==0:
   assert out2==p and min(x,bx,out2)==0
  else:
   assert out2==BETA*BETA%p*x%p and out2<p
 return{"beta_cases":len(cases)}
G_POINT=(0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB,0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1)
def comb_construction_check(seed,P_FIELD):
 p=P_FIELD;rng=random.Random(seed^0xC04B)
 def add_affine(P,Q):
  if P is None:
   return Q
  if Q is None:
   return P
  if P[0]==Q[0]and(P[1]+Q[1])%p==0:
   return None
  lam=((Q[1]-P[1])*pow(Q[0]-P[0],p-2,p)%p if P!=Q else 3*P[0]*P[0]*pow(2*P[1],p-2,p)%p);x=(lam*lam-P[0]-Q[0])%p;return x,(lam*(P[0]-x)-P[1])%p
 def mul(k,P):
  out=None
  while k:
   if k&1:
    out=add_affine(out,P)
   P=add_affine(P,P);k>>=1
  return out
 step_scalar=rng.randrange(2,1<<40);S=mul(step_scalar,G_POINT);assert S[1]%p!=0;triples=[(0,1,0),(S[0],S[1],1)];xx,yy=S;a_=3*xx*xx%p;yy2=yy*yy%p;s_=4*xx*yy2%p;X=(a_*a_-2*s_)%p;Y=(a_*(s_-X)-8*yy2*yy2)%p;Z=2*yy%p
 assert(X*pow(Z,-2,p)%p,Y*pow(Z,-3,p)%p)==mul(2,S);triples.append((X,Y,Z))
 for _x in range(3,66):
  z1z1=Z*Z%p;u2=S[0]*z1z1%p;s2=S[1]*Z%p*z1z1%p;h=(u2-X)%p;hh=h*h%p;i_=4*hh%p;j_=h*i_%p;rr=2*(s2-Y)%p;v=X*i_%p;X,Y,Z=((rr*rr-j_-2*v)%p,(rr*(v-(rr*rr-j_-2*v)%p)-2*Y*j_)%p,((Z+h)**2-z1z1-hh)%p);triples.append((X,Y,Z))
 assert all(t[2]!=0 for t in triples[1:]);zs=[t[2]if t[2]else 1 for t in triples];pref,acc=[],1
 for z in zs:
  acc=acc*z%p;pref.append(acc)
 assert acc!=0;inv=pow(acc,p-2,p);zinvs=[0]*len(zs)
 for i in range(len(zs)-1,-1,-1):
  zinvs[i]=inv*(pref[i-1]if i else 1)%p;inv=inv*zs[i]%p
 for x in range(1,66):
  X,Y,Z=triples[x];zi2=zinvs[x]*zinvs[x]%p;affine=(X*zi2%p,Y*zi2%p*zinvs[x]%p);assert affine==mul(x,S),x
 dens=[rng.randrange(1,p)for _ in range(50)];dens[7]=0;batch=[d if d else 1 for d in dens];prod=1
 for d in batch:
  prod=prod*d%p
 assert prod!=0;return{"comb_entries":65}
def packed_record_checks(seed):
 import struct;rng=random.Random(seed^0x9AC3);assert 1+95+160==256 and 63+32==95 and 28+192==220
 for _ in range(2000):
  key=rng.randrange(1<<381);index=key&((1<<121)-1);fp=(key>>121)&((1<<95)-1);prefix=key&((1<<216)-1);assert prefix==index|(fp<<121);side=rng.randrange(2);block=rng.randrange(1<<98);offset=rng.randrange(1<<20)
  leaf_id=side|(block<<1)|(offset<<99);assert leaf_id<(1<<119);slot=struct.pack("<QI20s",(1<<63)|(fp&((1<<63)-1)),(fp>>63)&0xFFFFFFFF,leaf_id.to_bytes(20,"little"))
  gw0,gfp,gid=struct.unpack("<QI20s",slot);assert len(slot)==32;assert gw0>>63==1 and(gw0&((1<<63)-1))|(gfp<<63)==fp;assert int.from_bytes(gid,"little")==leaf_id
  w=[index&((1<<64)-1),((index>>64)&((1<<57)-1))|((fp&0x7F)<<57),(fp>>7)&((1<<64)-1),((fp>>71)&((1<<24)-1))|((leaf_id&((1<<40)-1))<<24),(leaf_id>>40)&((1<<64)-1),(leaf_id>>104)&((1<<15)-1)]
  gw=struct.unpack("<QQQQQQ",struct.pack("<QQQQQQ",*w));assert gw[0]|((gw[1]&((1<<57)-1))<<64)==index;assert(gw[1]>>57)|(gw[2]<<7)|((gw[3]&((1<<24)-1))<<71)==fp;assert(gw[3]>>24)|(gw[4]<<40)|(gw[5]<<104)==leaf_id
  dest=index>>58;assert dest<(1<<63);assert(gw[1]>>56)&1==dest>>62;assert(gw[1]>>25)&((1<<31)-1)==(dest>>31)&((1<<31)-1);assert((gw[0]>>58)|((gw[1]&((1<<25)-1))<<6))&((1<<31)-1)==dest&((1<<31)-1)
  digit=rng.randrange(1<<85);table=rng.randrange(6);gen=rng.randrange(1<<20);pipe=rng.choice(list(range(16))+[16]);didx=rng.randrange(3);prio=rng.randrange(2)
  cw1=((digit>>64)|(table<<21)|(gen<<24)|(pipe<<44)|(didx<<49)|(side<<51)|(prio<<52));rq=struct.unpack("<QQQ",struct.pack("<QQQ",digit&((1<<64)-1),cw1,offset));assert rq[0]|((rq[1]&((1<<21)-1))<<64)==digit
  assert(rq[1]>>21)&7==table and(rq[1]>>24)&((1<<20)-1)==gen;assert(rq[1]>>44)&31==pipe and(rq[1]>>49)&3==didx;assert(rq[1]>>51)&1==side and(rq[1]>>52)&1==prio and rq[1]>>53==0
  tag_word=(gen|(pipe<<20)|(didx<<25)|(side<<27)|(offset<<28)|(prio<<48));assert(((rq[1]>>24)&((1<<28)-1))|(offset<<28)|(((rq[1]>>52)&1)<<48))==tag_word;tag=rng.randrange(1<<10)|(rng.randrange(1<<22)<<10)
  home=rng.randrange(1<<63);gen_leaf=rng.randrange(1<<20);a=unpack_priority(pack_priority(gen_leaf,home,0,0,tag,leaf_id));assert a=={"dest":gen_leaf,"src":home,"type":0,"part":0,"tag":tag,"payload":leaf_id};parts=[]
  asm_idx=rng.randrange(1024);asm_gen=rng.randrange(1<<16);grant=unpack_priority(pack_priority(home,gen_leaf,2,0,tag,asm_idx|(asm_gen<<10)))
  assert grant["payload"]&1023==asm_idx and(grant["payload"]>>10)&0xFFFF==asm_gen and grant["payload"]>>26==0
  for part in(0,1):
   pl=(prefix>>(108*part))&((1<<108)-1);ch=(leaf_id&((1<<59)-1))if part==0 else((leaf_id>>59)&((1<<60)-1));pay=pl|(asm_idx<<108)|(asm_gen<<118)|(ch<<134);g=unpack_priority(pack_priority(gen_leaf,home,1,part,tag,pay));assert(g["src"],g["dest"],g["type"],g["part"],g["tag"],g["payload"])==(home,gen_leaf,1,part,tag,pay);assert g["payload"]&((1<<108)-1)==pl and(g["payload"]>>108)&1023==asm_idx and(g["payload"]>>118)&0xFFFF==asm_gen and(g["payload"]>>134)==ch and g["payload"]>>(193+part)==0;parts.append((pl,ch))
  assert parts[0][0]|(parts[1][0]<<108)==prefix and parts[0][1]|(parts[1][1]<<59)==leaf_id
  for typ in(3,5,6):
   for part,lid in((0,leaf_id),(1,leaf_id^1)):
    pl=1|(lid<<1)|(home<<120)|(tag<<183);g=unpack_priority(pack_priority((1<<63)-1,home,typ,part,tag,pl));assert g["type"]==typ and g["part"]==part and g["payload"]==pl and(g["payload"]>>1)&((1<<119)-1)==lid
  for typ,pl in((4,12345),(7,0),(8,999),(9,7)):
   g=unpack_priority(pack_priority((1<<63)-1,home,typ,0,tag,pl));assert g["type"]==typ and g["payload"]==pl and g["src"]==home
  resume=rng.randrange(1<<58);flags=rng.randrange(64);parity=rng.randrange(2);assert unpack_pending(pack_pending(tag,2,4096,side,resume,prefix,leaf_id,flags,parity,asm_idx,asm_gen))=={"tag":tag,"state":2,"pcnt2":4096,"side":side,"flags":flags,"resume_index":resume,"parity":parity,"prefix":prefix,"leaf_id":leaf_id,"asm_idx":asm_idx,"asm_gen":asm_gen}
 return{"packed":2000,"payload_bits":220,"prefix_bits":216}
def flag_sequence_checks(seed,P_FIELD,BETA):
 p=P_FIELD;rng=random.Random(seed^0xF1A6);M64=(1<<64)-1
 def limbs(x):
  return[(x>>(64*i))&M64 for i in range(6)]
 def add_chain(a,b):
  carry,out=0,[]
  for i in range(6):
   t=a[i]+b[i]+carry;out.append(t&M64);carry=t>>64
  return out,carry
 def sub_chain(a,b):
  borrow,out=0,[]
  for i in range(6):
   t=a[i]-b[i]-borrow;out.append(t&M64);borrow=1 if t<0 else 0
  return out,borrow
 def unlimb(v):
  return sum(v[i]<<(64*i)for i in range(6))
 pl=limbs(p);cases=[0,1,2,p-2,p-1]+[rng.randrange(p)for _ in range(2000)]
 for a in cases:
  for b in(0,1,p-1,a,rng.randrange(p)):
   t,borrow=sub_chain(limbs(a),limbs(b));u,carry=add_chain(t,pl);assert carry==borrow,(a,b);out=unlimb(u)if carry else unlimb(t);assert out==(a-b)%p and out<p;s_,_=add_chain(limbs(a),limbs(b));t2,borrow2=sub_chain(s_,pl)
   out2=unlimb(s_)if borrow2 else unlimb(t2);assert out2==(a+b)%p and out2<p
  bx=BETA*a%p;s_,_=add_chain(limbs(a),limbs(bx));t,borrow=sub_chain(pl,s_);u,carry=add_chain(t,pl);assert carry==borrow,a;out=unlimb(u)if carry else unlimb(t)
  if a==0:
   assert out==p
  else:
   assert out==BETA*BETA%p*a%p and out<p
  S=sum((BETA*((a>>off)&((1<<w)-1))*(1<<off))%p for w,off in zip([48]*7+[45],[48*i for i in range(8)]));q0=((((S>>368)+1)<<368)-1)//p;d,borrow=sub_chain(limbs(S),limbs(q0*p));u,carry=add_chain(d,pl)
  assert carry==borrow,a;out=unlimb(u)if carry else unlimb(d);assert out==bx and out<p;assert q0<=8 and(S>>368)<=53256
 return{"flag_cases":len(cases)}
def wave_backpressure_check(seed):
 import heapq;G,Q,H,L1=8,16,32,4;W=G*Q;assert W==128
 for typ,pay in((13,7),(11,7|(12345<<64)),(12,7)):
  u=up(pp((1<<63)-1,3,typ,0,0,pay));assert u["type"]==typ and u["payload"]==pay
 def run(rng,gw,aw,nw):
  cand={}
  if aw is not None:cand[aw*W+37]="alias"
  if gw is not None:cand[gw*W+91]="genuine"
  oracle=(gw*W+92)if gw is not None else None;ev=[];seq=[0];D=lambda n=10**6:rng.randrange(1,n)
  def sched(delay,fn):
   seq[0]+=1;heapq.heappush(ev,(delay,seq[0],fn))
  st={"wave":0,"issued":0,"released":-1,"stop":False};gi=[0]*G;t13s=set();sd=[False];gm=[0];ackc=[False];hr=[0]*H;he=[0]*H;hp=[0]*H;hm=[False]*H;ha=[False]*H;lc=[0]*L1;ls=[0]*L1;rc=[0];rs=[0];resolved=[0]
  def release():
   if rc[0]==L1 and rs[0]==W:ackc[0]=True
   if ackc[0]and len(t13s)==G:
    assert not st["stop"]or gw is not None
    if st["stop"]:return
    assert len(t13s)==G;st["released"]=st["wave"]
    for dup in(st["wave"],st["wave"]-1):assert dup<=st["released"]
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
 rng=random.Random(seed^0xAA7E);st,oracle,res=run(rng,1,0,4);assert st["issued"]==2*W and st["stop"]and st["released"]==0;assert st["issued"]-oracle<=W and res==2*W
 st,oracle,res=run(rng,0,None,4);assert st["issued"]==W and st["released"]==-1 and st["issued"]-oracle<=W;st,oracle,res=run(rng,None,1,3);assert st["issued"]==3*W and st["released"]==2 and res==3*W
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
 return{"G":G,"Q":Q,"W":W,"homes":H,"l1":L1,"overshoot_bound_leaves":W,"parked_laggard":{"window_blocks":16,"quota_blocks":48,"bucket_records":16,"quiescence_min":32,"full":64,"waves":2,"triggers_per_wave":2},"scenarios":["alias0-genuine1","genuine0","clean3","dup-t13-release","adv-delay","parked-laggard-dirty-buckets","parked-two-laggards-second-wave"]}
def routing_protocol_check(seed):
 rnd=random.Random(seed^0x8071);CAP,PCAP,QMIN=8,4,4;ops=Counter()
 ITEMS="""sender:header6,credit_check4,cursor_parity_seq6,dirty_unlink4,ring_ldadd1,entry_stores3,slot_release1,gen_ldadd1,wake_consumer16,park_allowance8,loop_slack6
receiver:park_allowance8,slot_load_compare3,entry_loads2,descriptor_seq_compare4,header_extract3,credit_return4,wake_producer16,seq_advance2,slot_reset_head3,loop_slack3
other:polling8,ordering_recheck16,dma13
comb.gen_req:header_tag_pack4,append2,cursor_full_loop2
comb.root_req:load2,store2,descriptor1,cursor2,full_check2,prefix_extract3,inbound_loop2,base2
comb.dma_req:dma6
comb.shard:load2,extract_index2,stream_cursor2,inbound_loop2,base1
comb.shard_resp:address2,load_entry6,append7,tag_assembly3,cursor_full_loop3,base1
comb.root_resp:load7,store7,descriptor1,cursor2,full_check2,prefix_extract3,inbound_loop2,base2
comb.dma_resp:dma26
comb.gen_resp:load7,extract_tag3,cursor1,arrival_flag1,inbound_loop2,base1
coll.gen:pack3,append3,cursor_full_loop3,base2
coll.intermediate:load3,store3,descriptor1,cursor2,full_check2,prefix_extract3,inbound_loop2,base1
coll.link:dma6
coll.home:load3,extract2,stream_cursor2,inbound_loop2,base1
coll.home_priority:load_gen1,compare1,branch1
"""
 prc={}
 for line in ITEMS.splitlines():
  pfx,rest=line.split(":",1)
  for tok in rest.split(","):
   i=len(tok)
   while tok[i-1].isdigit():i-=1
   prc[pfx+"."+tok[:i]]=int(tok[i:])
 def _sub(pfx):
  return{k[len(pfx)+1:]:v for k,v in prc.items()if k.startswith(pfx+".")and"."not in k[len(pfx)+1:]}
 ps,pr,po=_sub("sender"),_sub("receiver"),_sub("other");ctch={t:sum(v for k,v in prc.items()if k.startswith("comb."+t+"."))for t in("gen_req","root_req","dma_req","shard","shard_resp","root_resp","dma_resp","gen_resp")}
 ltch={"gen":sum(_sub("coll.gen").values()),"intermediate_x5":5*sum(_sub("coll.intermediate").values()),"links_x6":6*prc["coll.link.dma"],"home":sum(_sub("coll.home").values()),"home_priority":sum(_sub("coll.home_priority").values())}
 comb_base=sum(ctch.values());coll_base=sum(ltch.values());assert(sum(ps.values()),sum(pr.values()),sum(po.values()))==(56,48,37);assert 56+48+37==141<160;assert(comb_base,coll_base)==(128,145)
 assert comb_base+16+4+4==152 and coll_base+8+4+7==164;assert comb_base+4+4*160==772 and coll_base+4+6*160==1109;import os as _os;_here=_os.path.dirname(_os.path.abspath(__file__))if"__file__"in globals()else""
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
  _exp={"Generator request":"comb.gen_req","Root aggregator (request)":"comb.root_req","Link DMA (request, 2 traversals)":"comb.dma_req","Shard":"comb.shard","Shard response":"comb.shard_resp","Root aggregator (response)":"comb.root_resp","Link DMA (response, 2 traversals)":"comb.dma_resp","Generator response":"comb.gen_resp"}
  for name,pfx in _exp.items():
   segs,total=_rt[name];assert segs==list(_sub(pfx).values()),(name,segs,pfx);assert total==sum(segs)==ctch[pfx[5:]]
  _rmd=open(_os.path.join(_here,"routing.md")).read();assert"Sender subtotal 56"in _rmd and"Receiver subtotal 48"in _rmd and"total **141**"in _rmd
 if _tt is not None:
  _exp2={"Generator leaf":"coll.gen","Intermediate aggregator (each of 5)":"coll.intermediate","Link transfer (each of 6)":"coll.link","Home leaf":"coll.home","Home priority check":"coll.home_priority"}
  for name,pfx in _exp2.items():
   segs,total=_tt[name];assert segs==list(_sub(pfx).values()),(name,segs,pfx);assert total==sum(segs)
 pl={};_pub_limits={"sender":ps,"receiver":pr,"other":po}
 def pg(cid,seq,side,cmp_,amt):
  entry=pl.setdefault((cid,seq),Counter());entry[(side,cmp_)]+=amt;ops[f" cost_{side}_{cmp_}"]+=amt;assert entry[(side,cmp_)]<=_pub_limits[side][cmp_],(cid,seq,side,cmp_,entry[(side,cmp_)])
 def pub_total(cid,seq,side=None):
  entry=pl.get((cid,seq),Counter());return sum(v for(sd,_),v in entry.items()if side is None or sd==side)
 tl=Counter()
 def tc(path,tch,cmp_,amt,mult=1):
  key=(path,tch,cmp_);tl[key]+=amt;ops[f" touch_{path}_{tch}"]+=amt;limit=prc[f"{path}.{tch}.{cmp_}"]*mult;assert tl[key]<=limit,(key,tl[key],limit)
 DESC=struct.Struct("<QQQQQQQQ");RDESC=struct.Struct("<QQQQ");ENTRY=struct.Struct("<QQQ");HEADER=struct.Struct("<QQQQQQQQ");assert(DESC.size,RDESC.size,ENTRY.size,HEADER.size)==(64,32,24,64);_addrs={}
 def _addr(name,base):
  if name not in _addrs:_addrs[name]=base+len(_addrs)*8
  return _addrs[name]
 class ParkWake:
  def __init__(self):self.wds,self.wtrs,self.pkd={},{},set();self.parked_sites=set();self.woken=set()
  def prk(self,thr,addr,expected):
   ops["park_compare"]+=1
   if self.wds.get(addr,0)!=expected:
    ops["park_immediate"]+=1;return"returned-immediately"
   assert addr not in self.wtrs,"second waiter";self.wtrs[addr]=thr;self.pkd.add(thr);ops["park_enqueue"]+=1;return"parked"
  def wk(self,addr):
   ops["wake"]+=1;t=self.wtrs.pop(addr,None)
   if t is not None:self.pkd.discard(t);self.woken.add(t)
   return t
  def bump(self,addr):
   self.wds[addr]=(self.wds.get(addr,0)+1)%(1<<64);ops["gen_increment"]+=1;return self.wk(addr)
 pw=ParkWake();psites=set()
 def pc(thr,addr,cond,site=None):
  gen=pw.wds.get(addr,0);ops["park_gen_load_before_check"]+=1;psites.add(site or thr)
  if cond():return"runnable"
  r=pw.prk(thr,addr,gen)
  if r=="parked":pw.parked_sites.add(site or thr)
  return r
 def ring_cap(n):
  cap=4
  while cap<=3*n:cap*=2
  return cap
 assert(ring_cap(1),ring_cap(2),ring_cap(1<<16),ring_cap(1<<20),ring_cap(1<<31))==(4,8,1<<18,1<<22,1<<33)
 class Ring:
  def __init__(self,name,n,cons,ga=None):
   self.name,self.cons=name,cons;self.addr=_addr("ring:"+name,0x400000000);self.capc=ring_cap(n);self.tl=self.hd=0;self.next_cid=0;self.slts=[bytearray(24)for _ in range(self.capc)]
   for i in range(self.capc):struct.pack_into("<Q",self.slts[i],0,i)
   self.sseq=list(range(self.capc));self.ga=ga or f" gen:{name}";pw.wds.setdefault(self.ga,0)
  def resv(self):
   idx=self.tl;self.tl+=1;ops["ring_reserve"]+=1;assert self.tl-self.hd<=self.capc;return idx
  def stor(self,idx,cid,seq,bufptr):
   assert cid<(1<<31),"ring-local channel id exceeds doorbell field";assert self.sseq[idx%self.capc]==idx,"hole reuse";ENTRY.pack_into(self.slts[idx%self.capc],0,idx+1,cid|(seq<<32),bufptr)
   self.sseq[idx%self.capc]=idx+1;ops["ring_entry_store"]+=1;pw.bump(self.ga)
  def hready(self):
   return(self.hd<self.tl and struct.unpack_from("<Q",self.slts[self.hd%self.capc],0)[0]==self.hd+1==self.sseq[self.hd%self.capc])
  def pek(self):
   assert self.hready();sw,cs,bufptr=ENTRY.unpack_from(self.slts[self.hd%self.capc],0);assert sw==self.hd+1;return(cs&0xFFFFFFFF,cs>>32,bufptr)
  def rhead(self):
   struct.pack_into("<Q",self.slts[self.hd%self.capc],0,self.hd+self.capc);self.sseq[self.hd%self.capc]=self.hd+self.capc;self.hd+=1;ops["ring_slot_reset"]+=1
 class Dirty:
  def __init__(self,bkts):
   self.bkts=bkts;self.hd=self.tl=None
  def _set(self,chan,nxt,prv):
   struct.pack_into("<Q",chan.desc,56,nxt|(prv<<32));ops["dirty_store"]+=1
  def _get(self,chan):
   w7=DESC.unpack_from(chan.desc,0)[7];return w7&0xFFFFFFFF,w7>>32
  def lnk(self,chan):
   assert not chan.dl;idx=self.bkts.index(chan);prv=self.bkts.index(self.tl)+1 if self.tl else 0;self._set(chan,0,prv)
   if self.tl is not None:
    n,p=self._get(self.tl);self._set(self.tl,idx+1,p)
   else:self.hd=chan
   self.tl=chan;chan.dl=True;chan._pstore()
  def ulnk(self,chan):
   if not chan.dl:return
   nxt,prv=self._get(chan)
   if prv:
    pc=self.bkts[prv-1];n,p=self._get(pc);self._set(pc,nxt,p)
   else:self.hd=self.bkts[nxt-1]if nxt else None
   if nxt:
    nc=self.bkts[nxt-1];n,p=self._get(nc);self._set(nc,n,prv)
   else:self.tl=self.bkts[prv-1]if prv else None
   self._set(chan,0,0);chan.dl=False;chan._pstore()
  def ordr(self):
   out,chan,seen=[],self.hd,set()
   while chan is not None:
    assert id(chan)not in seen;seen.add(id(chan));out.append(chan.cid);nxt,_=self._get(chan);chan=self.bkts[nxt-1]if nxt else None
   return out
 class Channel:
  _next=[0];_tids={}
  def __init__(self,prod,cons,rng,rec_size,cap=CAP,immediate=False,dty=None):
   self.cid=rng.next_cid;rng.next_cid+=1;assert self.cid<(1<<31);self.key=(id(rng),self.cid);_seq=Channel._next[0];Channel._next[0]+=1;self.prod,self.cons,self.rng=prod,cons,rng;self.rec_size,self.cap,self.immediate=rec_size,cap,immediate
   self.bufs=[bytearray(64+cap*rec_size)for _ in range(2)];self.cur=self.par=self.snext=self.eseq=0;self.mb=f" credit:{_seq}";pw.wds[self.mb]=0
   self.ret=False;self.pend=None;self.dl=False;self.ep=self.act=0;self.dty=dty;self.eof_sent=False;self.eof_recv=False;self.desc=bytearray(64);self.rdesc=bytearray(32)
   self.bbase=0x100000000+_seq*0x40000;self.daddr=0x200000000+_seq*64;self.gptr=_addr("gen:"+rng.ga,0x300000000);self.tid=Channel._tids.setdefault(cons,len(Channel._tids));assert self.tid<(1<<32);self.ccode=rec_size|(cap<<16)|(int(immediate)<<27);self._init_pack()
  def mb_val(self):return DESC.unpack_from(self.desc,0)[5]
  def _mb_store(self,v):
   struct.pack_into("<Q",self.desc,40,v%(1<<64));pw.wds[self.mb]=v%(1<<64)
  def _w1(self):return(self.cur|(self.par<<11)|((self.snext&0xFFFFFFFF)<<12)|(int(self.ret)<<44)|(int(self.eof_sent)<<45)|(int(self.dl)<<46))
  def _pstore(self):
   struct.pack_into("<Q",self.desc,8,self._w1());struct.pack_into("<Q",self.desc,16,(self.ep&0xFFFFFFFF)|((self.act&0xFFFFFFFF)<<32));struct.pack_into("<Q",self.desc,56,DESC.unpack_from(self.desc,0)[7])
  def _rdesc_store(self):
   struct.pack_into("<Q",self.rdesc,0,(self.eseq&0xFFFFFFFF)|(int(self.eof_recv)<<32))
  def _init_pack(self):
   DESC.pack_into(self.desc,0,self.bbase,self._w1(),(self.ep&0xFFFFFFFF)|((self.act&0xFFFFFFFF)<<32),self.cid,self.rng.addr,0,self.gptr,0)
   RDESC.pack_into(self.rdesc,0,(self.eseq&0xFFFFFFFF)|(int(self.eof_recv)<<32),self.daddr,self.bbase,self.tid|(self.ccode<<32))
  def dwords(self):return DESC.unpack_from(self.desc,0)
  def rdwords(self):return RDESC.unpack_from(self.rdesc,0)
  def outst(self):return self.snext-self.mb_val()
  def _ppend(self,rec_,resume_pos):
   if isinstance(rec_,tuple):
    typ,flags,w1,w2,pay=rec_
    if typ==1:
     out=struct.pack("<BBHIQQq",2,typ,flags,len(pay),w1,w2,-1 if resume_pos is None else resume_pos)
    else:
     assert len(pay)<=104,"retained control payload exceeds 136-byte slot";out=struct.pack("<BBHIQQq",1,typ,flags,len(pay),w1,w2,-1 if resume_pos is None else resume_pos)+pay
   else:
    assert len(rec_)<=104;out=struct.pack("<BBHIQQq",0,0,0,len(rec_),0,0,-1 if resume_pos is None else resume_pos)+rec_
   assert len(out)<=136;return out
  def _upend(self,b,source=None):
   kind,typ,flags,n,w1,w2,rp=struct.unpack_from("<BBHIQQq",b,0)
   if kind==2:
    assert len(b)==32,"broadcast retained slot must be header-only";assert source is not None and len(source)==n,"broadcast resume needs explicit source buffer";body=bytes(source)
   else:
    body=b[32:32+n];assert len(body)==n
   return((typ,flags,w1,w2,body)if kind else body),(None if rp<0 else rp)
  def _resv(self,rec_,resume_pos):
   loaded=self.mb_val();ops["park_gen_load_before_check"]+=1;psites.add("producer-credit-mailbox");ops["credit_check"]+=1;seq=self.snext;entry=pl.get((self.key,seq),Counter())
   if entry.get(("sender","credit_check"),0)==0:
    pg(self.key,seq,"sender","credit_check",4)
   else:
    pg(self.key,seq,"other","ordering_recheck",4)
   if self.snext-loaded>=2:
    self.ret=True;self.pend=self._ppend(rec_,resume_pos);self._pstore()
    if entry.get(("sender","park_allowance"),0)==0:
     pg(self.key,seq,"sender","park_allowance",8)
    else:
     pg(self.key,seq,"other","ordering_recheck",8)
    result=pw.prk(self.prod,self.mb,loaded)
    if result=="parked":pw.parked_sites.add("producer-credit-mailbox")
    return result
   return None
  def append(self,rec_,by=None,resume_pos=None):
   assert(by or self.prod)==self.prod,"second producer";assert len(rec_)==self.rec_size;assert not self.ret,"append while retained";assert self.cur<self.cap,"chunk capacity"
   if self.cur==0:
    pkd=self._resv(rec_,resume_pos)
    if pkd:return pkd
    self.act+=1
    if self.dty is not None:self.dty.lnk(self)
   off=64+self.cur*self.rec_size;self.bufs[self.par][off:off+self.rec_size]=rec_;self.cur+=1;ops["record_append"]+=1;self._pstore()
   if self.immediate or self.cur==self.cap:return self.publish()
   return"appended"
  def pub_b(self,typ=0,flags=0,word1=0,word2=0,pay=b"",resume_pos=None):
   assert not hasattr(self,"_pub_state")or self._pub_state is None
   if typ!=0 and self.cur==0:
    pkd=self._resv((typ,flags,word1,word2,pay),resume_pos)
    if pkd:return pkd
   assert self.cur>0 or typ!=0;count=self.cur;buf=self.bufs[self.par]
   if pay:
    assert len(pay)<=self.cap*self.rec_size;buf[64:64+len(pay)]=pay
   HEADER.pack_into(buf,0,(self.snext&0xFFFFFFFF)|(count<<32)|(typ<<43)|(flags<<45),word1,word2,0,0,0,0,0);ops["header_pack"]+=1;seq=self.snext
   pg(self.key,seq,"sender","header",6);pg(self.key,seq,"other","polling",4);pg(self.key,seq,"other","dma",(HEADER.size+ENTRY.size+16)//8)
   idx=self.rng.resv();pg(self.key,seq,"sender","ring_ldadd",1);self._pub_state=(idx,self.snext,self.par,count,flags,typ);return self._pub_state
  def pub_s(self,st=None):
   idx,seq,par,count,flags,typ=st or self._pub_state;self.rng.stor(idx,self.cid,seq,self.bbase+par*(64+self.cap*self.rec_size));ops["chunk_publish"]+=1
   for cmp_,amt in(("entry_stores",3),("slot_release",1),("gen_ldadd",1),("wake_consumer",16),("cursor_parity_seq",6),("dirty_unlink",4),("loop_slack",6)):
    pg(self.key,seq,"sender",cmp_,amt)
   pg(self.key,seq,"other","ordering_recheck",6);self.snext+=1;self.par^=1;self.cur=0;self.ret=False;self._pub_state=None
   if typ==2:self.eof_sent=True
   if self.dty is not None:self.dty.ulnk(self)
   self._pstore();return"published"
  def publish(self,typ=0,flags=0,word1=0,word2=0,pay=b"",resume_pos=None):
   begun=self.pub_b(typ,flags,word1,word2,pay,resume_pos)
   if begun=="parked":return"parked"
   return self.pub_s(begun)
  def flush(self):return self.publish()if self.cur else"empty"
  def resm(self,source=None):
   assert self.ret and self.outst()<2;assert isinstance(self.pend,bytes);(rec_,resume_pos),self.pend=self._upend(self.pend,source),None;self.ret=False
   if isinstance(rec_,tuple):
    typ,flags,w1,w2,pay=rec_;return self.publish(typ=typ,flags=flags,word1=w1,word2=w2,pay=pay),resume_pos
   return self.append(rec_,resume_pos=resume_pos),resume_pos
 by_id={}
 def mkchan(p,c,rng,rs,**kw):
  ch=Channel(p,c,rng,rs,**kw);by_id[ch.key]=ch;return ch
 def consume(rng,process=None):
  assert pc(rng.cons,rng.ga,rng.hready,site="doorbell-consumer")=="runnable"
  cid,seq,bufptr=rng.pek();chan=by_id[(id(rng),cid)];assert seq==chan.eseq,"per-channel order";cbytes=64+chan.cap*chan.rec_size;par,rem=divmod(bufptr-chan.bbase,cbytes);assert rem==0 and par in(0,1),"doorbell word2 buffer pointer";buf=chan.bufs[par];hw=HEADER.unpack_from(buf,0);dw,rw=chan.dwords(),chan.rdwords();count=(hw[0]>>32)&0x7FF;typ=(hw[0]>>43)&3;flags=(hw[0]>>45)&0x7FFFF
  assert dw[3]==cid and dw[4]==rng.addr and dw[6]==chan.gptr and dw[0]==chan.bbase and dw[5]==chan.mb_val()==pw.wds[chan.mb];assert rw[1]==chan.daddr and(rw[0]&0xFFFFFFFF)==chan.eseq and rw[2]==chan.bbase and rw[3]==chan.tid|(chan.ccode<<32);assert((rw[3]>>32)&0xFFFF,(rw[3]>>48)&0x7FF,(rw[3]>>59)&1)==(chan.rec_size,chan.cap,int(chan.immediate))
  assert hw[0]&0xFFFFFFFF==seq;recs=[bytes(buf[64+i*chan.rec_size:64+(i+1)*chan.rec_size])for i in range(count)];pay=bytes(buf[64:64+chan.cap*chan.rec_size]);mb=chan.mb_val();ss=rng.sseq[rng.hd%rng.capc]
  if process:process(chan,recs,typ,flags,hw[1],hw[2],pay)
  if typ==2:assert not chan.eof_recv,"second EOF";chan.eof_recv=True
  assert chan.mb_val()==mb,"credit before processing";assert rng.sseq[rng.hd%rng.capc]==ss,"reset before credit";pg(chan.key,seq,"receiver","park_allowance",8)
  for cmp_,amt in(("slot_load_compare",3),("entry_loads",2),("descriptor_seq_compare",4),("header_extract",3)):
   pg(chan.key,seq,"receiver",cmp_,amt)
  pg(chan.key,seq,"other","polling",4);pg(chan.key,seq,"other","ordering_recheck",4);chan.eseq+=1;chan._mb_store(chan.mb_val()+1)
  for cmp_,amt in(("credit_return",4),("wake_producer",16),("seq_advance",2),("slot_reset_head",3),("loop_slack",3)):
   pg(chan.key,seq,"receiver",cmp_,amt)
  pg(chan.key,seq,"other","ordering_recheck",2);ops["credit_return"]+=1;ops["chunk_consume"]+=1;ops["records_delivered"]+=count;pw.wk(chan.mb);rng.rhead();chan._rdesc_store();return chan,recs,typ,flags,hw[1],pay
 def rec(tag):return struct.pack("<QQQ",tag,tag^0x5A5A,tag*7+1)
 def tags(rs):return[struct.unpack("<QQQ",r)[0]for r in rs]
 S=[];pw.wds["credit:race"]=5;seen=5;pw.wds["credit:race"]=6
 assert pw.wk("credit:race")is None;assert pw.prk("prod","credit:race",seen)=="returned-immediately";assert pw.prk("prod","credit:race",6)=="parked";assert pw.wk("credit:race")=="prod";S.append("park-recheck")
 def root_index(table,digit):
  assert 0<=table<6,"invalid comb table";return table*(1<<13)+((digit>>72)&0x1FFF)
 def shard_index(digit):return(digit>>56)&0xFFFF
 valid_roots={root_index(t,d<<72)for t in range(6)for d in(0,1,4096,8191)};assert len(valid_roots)==24 and max(valid_roots)<49152;assert 6*(1<<13)==49152 and 49152*(1<<16)==6*(1<<29)
 for bad in(6,7):
  try:root_index(bad,0);raise SystemExit
  except AssertionError as e:assert"invalid"in str(e)
 assert shard_index((0xABCD<<56)|(1<<72))==0xABCD;S.append("invalid-roots")
 def path_chan(name,prod,cons,rs=24):
  r=Ring(name,1,cons);return mkchan(prod,cons,r,rs),r
 def ct(path,tch,amounts,mult=1):
  for cmp_,amt in amounts.items():tc(path,tch,cmp_,amt,mult)
 c1,r1=path_chan("tp-gr","gen","rootreq");c2,r2=path_chan("tp-rs","rootreq","shard");c3,r3=path_chan("tp-sr","shard","rootresp",104);c4,r4=path_chan("tp-rg","rootresp","genresp",104)
 digit=(5<<72)|(0xABCD<<56)|12345;req_rec=struct.pack("<QQQ",digit&((1<<64)-1),((digit>>64)&0x1FFFFF)|(2<<21)|(7<<24)|(3<<44)|(1<<49),99);c1.append(req_rec);c1.flush();ct("comb","gen_req",{"header_tag_pack":4,"append":2,"cursor_full_loop":2})
 _,rs_,*_=consume(r1);w0,w1,w2=struct.unpack("<QQQ",rs_[0]);assert root_index((w1>>21)&7,((w1&0x1FFFFF)<<64)|w0)==2*(1<<13)+5;ct("comb","root_req",{"load":len(rs_[0])//16+1,"store":2,"descriptor":1,"cursor":2,"full_check":2,"prefix_extract":3,"inbound_loop":2,"base":2});c2.append(rs_[0]);c2.flush()
 _,rs_,*_=consume(r2);w0,w1,w2=struct.unpack("<QQQ",rs_[0]);assert shard_index(((w1&0x1FFFFF)<<64)|w0)==0xABCD;assert w0&((1<<56)-1)==12345;ct("comb","shard",{"load":2,"extract_index":2,"stream_cursor":2,"inbound_loop":2,"base":1});tag=(7|(3<<20)|(1<<25)|(99<<28))
 resp_rec=bytes(96)+struct.pack("<Q",tag);c3.append(resp_rec);c3.flush();ct("comb","shard_resp",{"address":2,"load_entry":96//16,"append":(len(resp_rec)+15)//16,"tag_assembly":3,"cursor_full_loop":3,"base":1});_,rs_,*_=consume(r3);assert struct.unpack_from("<Q",rs_[0],96)[0]==tag;ct("comb","root_resp",{"load":(len(rs_[0])+15)//16,"store":7,"descriptor":1,"cursor":2,"full_check":2,"prefix_extract":3,"inbound_loop":2,"base":2})
 c4.append(rs_[0]);c4.flush();_,rs_,*_=consume(r4);got_tag=struct.unpack_from("<Q",rs_[0],96)[0];assert(got_tag&0xFFFFF,(got_tag>>20)&31,(got_tag>>28)&0xFFFFF)==(7,3,99)
 ct("comb","gen_resp",{"load":7,"extract_tag":3,"cursor":1,"arrival_flag":1,"inbound_loop":2,"base":1});tc("comb","dma_req","dma",2*len(req_rec)//8);tc("comb","dma_resp","dma",2*len(resp_rec)//8);cex=sum(v for(path,_,_),v in tl.items()if path=="comb")
 assert cex==128,cex;prev_ring=None
 for hop in range(6):
  ch,rr=path_chan(f" tp-coll{hop}",f" coll{hop}",f" coll{hop+1}",48)
  if hop==0:
   ch.append(pp(9,1,0,0,3,77));ch.flush();ct("coll","gen",{"pack":3,"append":48//16,"cursor_full_loop":3,"base":2})
  else:
   _,rs_,*_=consume(prev_ring);g=up(rs_[0]);assert g["dest"]==9;ch.append(rs_[0]);ch.flush();ct("coll","intermediate",{"load":48//16,"store":3,"descriptor":1,"cursor":2,"full_check":2,"prefix_extract":3,"inbound_loop":2,"base":1},mult=5)
  tc("coll","link","dma",48//8,mult=6);prev_ring=rr
 _,rs_,*_=consume(prev_ring);assert up(rs_[0])["payload"]==77;ct("coll","home",{"load":3,"extract":2,"stream_cursor":2,"inbound_loop":2,"base":1});seen_gen=pw.wds[r4.ga];assert pw.wds[r4.ga]==seen_gen;ct("coll","home_priority",{"load_gen":1,"compare":1,"branch":1})
 lex=sum(v for(path,_,_),v in tl.items()if path=="coll");assert lex==145,lex;assert cex+16+4+4==152;assert lex+8+4+7==164;S.append("touch-paths");rng=Ring("basic",1,"consumer");assert rng.capc==4;chan=mkchan("producer","consumer",rng,24)
 try:chan.append(rec(1),by="intruder");raise SystemExit
 except AssertionError as e:assert"second producer"in str(e)
 for i in range(CAP):chan.append(rec(i))
 got,recs,typ,*_=consume(rng);assert got is chan and tags(recs)==list(range(CAP))and typ==0;S.append("ownership-credit");ring2=Ring("credit",1,"c2");ch2=mkchan("p2","c2",ring2,24);sent=[]
 for chunk in range(2):
  for i in range(CAP):ch2.append(rec(chunk*100+i));sent.append(chunk*100+i)
 assert ch2.append(rec(200),resume_pos=200)=="parked";sent.append(200);assert ch2.ret and ch2.cur==0 and ch2._upend(ch2.pend)[1]==200
 delivered=[];_,recs,*_=consume(ring2);delivered+=tags(recs);assert"p2"not in pw.pkd;assert ch2.resm()==("appended",200)
 for i in range(1,CAP):ch2.append(rec(200+i));sent.append(200+i)
 while ring2.hready():
  _,recs,*_=consume(ring2);delivered+=tags(recs)
 assert delivered==sent;S.append("credit-park-retention");ring3=Ring("hole",2,"c3");ca=mkchan("pA","c3",ring3,24);cb=mkchan("pB","c3",ring3,24)
 for i in range(3):ca.append(rec(1000+i));cb.append(rec(2000+i))
 state_a=ca.pub_b();state_b=cb.pub_b();assert state_b[0]==state_a[0]+1;cb.pub_s(state_b);assert not ring3.hready();assert pc("c3",ring3.ga,ring3.hready,site="doorbell-consumer")=="parked"
 ca.pub_s(state_a);assert"c3"not in pw.pkd;f,ra,*_=consume(ring3);s2,rb,*_=consume(ring3);assert f is ca and s2 is cb;assert tags(ra)==[1000,1001,1002]and tags(rb)==[2000,2001,2002]
 S.append("doorbell-hole");ring4=Ring("fwd",1,"home");out=mkchan("fwd","home",ring4,24)
 for chunk in range(2):
  for i in range(CAP):out.append(rec(3000+chunk*100+i))
 inbound=[rec(4000+i)for i in range(5)];assert uk(pk(7,1,3,0,12345,999,555))["resume_index"]==12345
 def forward(index):
  while index<len(inbound):
   if out.append(inbound[index],resume_pos=index)=="parked":
    return index
   index+=1
  return index
 assert forward(0)==0 and out._upend(out.pend)[1]==0;delivered=[];_,recs,*_=consume(ring4);delivered+=tags(recs);assert out.resm()==("appended",0);assert forward(1)==5;out.flush()
 while ring4.hready():
  _,recs,*_=consume(ring4);delivered+=tags(recs)
 assert delivered==([3000+i for i in range(CAP)]+[3100+i for i in range(CAP)]+[4000+i for i in range(5)])
 S.append("chunk-continuation");req_ring,resp_ring=Ring("req",1,"root"),Ring("resp",1,"gr");req=mkchan("gen-req","root",req_ring,24);resp=mkchan("root-resp","gr",resp_ring,24)
 for chunk in range(2):
  for i in range(CAP):req.append(rec(5000+chunk*100+i))
 assert req.append(rec(5200))=="parked"
 for i in range(4):resp.append(rec(6000+i))
 resp.flush();_,recs,*_=consume(resp_ring);assert tags(recs)==[6000,6001,6002,6003]and"gen-req"in pw.pkd;consume(req_ring);assert req.resm()[0]=="appended"
 bulk_ring,regen_ring=Ring("bulk",1,"rb"),Ring("regen",1,"rr");bulk=mkchan("gen-bulk","rb",bulk_ring,24);regen=mkchan("gen-regen","rr",regen_ring,24,cap=PCAP,immediate=True)
 for chunk in range(2):
  for i in range(CAP):bulk.append(rec(8000+chunk*100+i))
 assert bulk.append(rec(8200))=="parked";assert regen.append(rec(8300))=="published";_,recs,*_=consume(regen_ring);assert tags(recs)==[8300];assert"gen-bulk"in pw.pkd
 S.append("response-drain-split-credit");bkts=[];ring6=Ring("dirty",4,"c6");dty=Dirty(bkts);ba=mkchan("gen","c6",ring6,24,dty=dty)
 bb=mkchan("gen","c6",ring6,24,dty=dty);bc=mkchan("gen","c6",ring6,24,dty=dty);bd=mkchan("gen","c6",ring6,24,dty=dty);bkts+=[ba,bb,bc,bd];ba.ep=0;ba.append(rec(7000));bb.ep=1;bb.append(rec(7001));assert dty.ordr()==[ba.cid,bb.cid]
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
   ops["quiescence_scan_skipped"]+=1;return[]
  flushed=[]
  while True:
   ops["quiescence_head_exam"]+=1;ops["quiescence_exam_cost"]+=6;hd=dty.hd
   if hd is None or hd.cur<QMIN:break
   flushed.append(hd.cid);hd.flush()
  hd=dty.hd;qcache["key"]=(gen,hd.cid if hd else None,hd.act if hd else None,hd.cur if hd else 0);return flushed
 assert qflush(1)==[]and ops["quiescence_head_exam"]==1;assert bd.dl and bd.cur==QMIN+1;assert qflush(1)==[]and ops["quiescence_head_exam"]==1;assert ops["quiescence_scan_skipped"]==1
 assert tick(12)==[bc.cid];assert qflush(2)==[bd.cid]and dty.ordr()==[];assert ops["quiescence_head_exam"]==3;assert ops["quiescence_exam_cost"]==6*ops["quiescence_head_exam"]==18;ops["stall_quiescence_flush"]+=1;delivered=[]
 while ring6.hready():
  _,recs,*_=consume(ring6);delivered+=tags(recs)
 assert sorted(delivered)==sorted([7000,7001,7020,7030,7031]+[7010+i for i in range(CAP-1)]+[7040+i for i in range(QMIN+1)]);S.append("dirty-age-quiescence")
 class AgeFwd:
  def __init__(self,nb,unit,th):
   self.unit,self.th,self.recs=unit,th,0;self.rng=Ring(f" age{nb}-{unit}-{th}",nb,"age-cons");self.bkts=[];self.dty=Dirty(self.bkts)
   for i in range(nb):
    self.bkts.append(mkchan("age-fwd","age-cons",self.rng,24,dty=self.dty))
   self.flushed=[]
  def ep(self):return self.recs//self.unit
  def cchunk(self,recs):
   for bi,tag in recs:
    ch=self.bkts[bi]
    if ch.cur==0:ch.ep=self.ep()&0xFFFFFFFF
    assert ch.append(rec(tag))in("appended","published");self.recs+=1;self.drain()
   while(self.dty.hd is not None and(self.ep()-self.dty.hd.ep)%(1<<32)>=self.th):
    hd=self.dty.hd;self.flushed.append((hd.cid,hd.cur,self.recs));assert hd.flush()=="published"
   self.drain()
  def drain(self):
   got=[]
   while self.rng.hready():
    _,rs,*_=consume(self.rng);got+=tags(rs)
   return got
 for chunk_size in(1,4,16,64):
  fwd=AgeFwd(2,4,17);fwd.cchunk([(0,21000)]);fed=1
  while not fwd.flushed:
   n=min(chunk_size,200-fed);fwd.cchunk([(1,21100+fed+i)for i in range(n)]);fed+=n;assert fed<=200
   if chunk_size==1 and fed<=67:
    assert not fwd.flushed,"small chunks advanced age"
  cid,count,at_records=fwd.flushed[0];assert cid==fwd.bkts[0].cid and count==1;assert 64<at_records<=68+chunk_size,(chunk_size,at_records);fwd.drain()
 fwd=AgeFwd(9,4,17)
 for bi in range(8):fwd.cchunk([(bi,22000+bi)])
 fed=8
 while len(fwd.flushed)<8:
  fwd.cchunk([(8,22100+fed)]);fed+=1;assert fed<500
 assert len(fwd.flushed)==8;assert all(at>64 for _,_,at in fwd.flushed);fwd.drain();S.append("record-epoch-age")
 hb,hp=Ring("hb",1,"insert"),Ring("hp",1,"insert");hbulk=mkchan("l1d","insert",hb,24);hpri=mkchan("l1pd","insert",hp,48,cap=PCAP,immediate=True)
 for i in range(4):hbulk.append(rec(9000+i))
 hbulk.flush();hpri.append(pp(11,22,3,0,5,1));ordr,brecs,bcur=[],None,0
 while bcur<4 or hp.hready():
  ops["home_priority_check"]+=1
  if hp.hready():
   _,recs,*_=consume(hp);ordr.append(up(recs[0])["type"]);continue
  if brecs is None:_,brecs,*_=consume(hb)
  ordr.append(tags([brecs[bcur]])[0]);bcur+=1
 assert ordr==[3,9000,9001,9002,9003]
 class Outbox:
  LIMITS={"admit":5,"demand":6,"stop":8,"done":8,"part":8};KINDS=["admit","demand","stop","done","part"]
  def __init__(self,name,igen):
   self.name,self.igen=name,igen;self.cap=8;self.gen=f" outbox-gen:{name}";pw.wds[self.gen]=0;self.rng=[None]*self.cap;self.tl=self.hd=0;self.wr=None
  @property
  def items(self):
   return[self._unpack(self.rng[(self.hd+k)%self.cap])for k in range((self.tl-self.hd)%(1<<64))]
  @property
  def slts(self):return[self.wr]if self.wr is not None else[]
  TYPE_KIND={0:"admit",8:"demand",5:"stop",4:"done",1:"part"}
  def _pack(self,kind,rec_):
   assert len(rec_)==48 and self.TYPE_KIND[up(rec_)["type"]]==kind,(kind,up(rec_)["type"]);return rec_
  def _unpack(self,b):
   assert len(b)==48;return self.TYPE_KIND[up(b)["type"]],b
  def occ(self):return(self.tl-self.hd)%(1<<64)+(1 if self.wr is not None else 0)
  def can_enq(self,kind):return self.occ()<self.LIMITS[kind]
  def wslot(self,rec_,kind):
   assert self.can_enq(kind)and self.wr is None;assert self.rng[self.tl%self.cap]is None,"slot reuse before dequeue/head-advance";self.wr=self._pack(kind,rec_);ops["outbox_slot_write"]+=1
  def ptail(self):
   assert self.wr is not None;self.rng[self.tl%self.cap]=self.wr;self.wr=None;self.tl=(self.tl+1)%(1<<64);ops["outbox_tail_publish"]+=1;pw.bump(self.gen)
  def try_enq(self,rec_,kind):
   if not self.can_enq(kind):
    ops["outbox_enqueue_blocked"]+=1;return False
   self.wslot(rec_,kind);self.ptail();ops["outbox_enqueue"]+=1;return True
  def deq(self):
   assert(self.tl-self.hd)%(1<<64)>0,"dequeue before tail publication";entry=self.rng[self.hd%self.cap];assert isinstance(entry,bytes);kind,rec_=self._unpack(entry);self.rng[self.hd%self.cap]=None;self.hd=(self.hd+1)%(1<<64)
   ops["outbox_dequeue"]+=1;pw.bump(self.igen);return kind,rec_
 class OP:
  def __init__(self,name,outbox,chan):
   self.name,self.outbox,self.chan=name,outbox,chan
  def step(self):
   if self.chan.ret:return self.chan.resm()[0]
   if not self.outbox.items:
    return pc(self.name,self.outbox.gen,lambda:bool(self.outbox.items),site="outbox-producer")
   kind,rec_=self.outbox.deq();return self.chan.append(rec_)
 probe_out=Outbox("probe","insert2-gen");pw.wds["insert2-gen"]=0
 for i in range(5):
  assert probe_out.try_enq(pp(1,2,0,0,i,i),"admit")
 assert not probe_out.try_enq(pp(1,2,0,0,9,9),"admit");assert probe_out.try_enq(pp((1<<63)-1,2,8,0,0,16),"demand");assert not probe_out.try_enq(pp((1<<63)-1,2,8,0,0,17),"demand")
 assert probe_out.try_enq(pp((1<<63)-1,2,5,0,0,77),"stop");assert probe_out.try_enq(pp((1<<63)-1,2,4,0,0,1),"done");assert[k for k,_ in probe_out.items]==(["admit"]*5+["demand","stop","done"])
 pw.wds["insert3-gen"]=0;drain_out=Outbox("drain","insert3-gen");up_ring=Ring("admit-up",1,"l1admit");up_chan=mkchan("admit-prod","l1admit",up_ring,48,cap=PCAP,immediate=True)
 prod=OP("admit-prod",drain_out,up_chan);assert prod.step()=="parked"and"admit-prod"in pw.pkd;assert drain_out.try_enq(pp(1,2,0,0,1,1),"admit");assert"admit-prod"not in pw.pkd
 assert prod.step()=="published";assert drain_out.try_enq(pp(1,2,0,0,2,2),"admit");assert prod.step()=="published";assert drain_out.try_enq(pp(1,2,0,0,3,3),"admit")
 assert prod.step()=="parked";assert up_chan.ret and not drain_out.items;assert drain_out.try_enq(pp(1,2,0,0,4,4),"admit");assert"admit-prod"in pw.pkd;_,recs,*_=consume(up_ring);assert up(recs[0])["tag"]==1
 assert prod.step()=="published";_,recs,*_=consume(up_ring);assert up(recs[0])["tag"]==2;assert prod.step()=="published";got_tags=[]
 while up_ring.hready():
  _,recs,*_=consume(up_ring);got_tags.append(up(recs[0])["tag"])
 assert got_tags==[3,4];S.append("outbox-drain-reservation");admit_out=Outbox("admit2","insert2-gen");part_out=Outbox("part2","insert2-gen")
 for i in range(5):
  assert admit_out.try_enq(pp(7,2,0,0,i,i),"admit")
 assert admit_out.try_enq(pp((1<<63)-1,2,8,0,0,16),"demand")
 class DS:
  RATE=16
  def __init__(self,name,src=2):
   self.st,self.blks,self.last="none",None,0;self.gen=f" demand-enqueued:{name}";pw.wds[self.gen]=0;self.src=src;self.fin=False;self.cnt=True;self.ev=[];self.slot=bytearray(32)
  def _wbyte(self,off,v):self.slot[off]=v
  def _wword(self,off,v):struct.pack_into("<Q",self.slot,off,v%(1<<64))
  def sfields(self):
   st,fl=self.slot[0],self.slot[1];assert self.slot[2:8]==bytes(6)and fl<4;w1,gen,w3=struct.unpack_from("<QQQ",self.slot,8);return st,fl,w1|(w3<<64),gen
  def iset(self,b,fin=False):
   assert 1<=b<(1<<79),"b=blocks issued, under 2^79, in 128-bit slot field"
   if not fin and b==self.last:return"deduped"
   if self.st=="pending-unenqueued":
    ops["demand_skipped_pending"]+=1;return"skipped-pending"
   if not fin and b-self.last<self.RATE:
    ops["demand_rate_limited"]+=1;return"rate-limited"
   if self.st=="enqueued":self.ireset()
   assert self.st=="none";self.cnt=not(fin and b==self.last);self.blks=b;self.last=b;self.fin=fin;self._wword(8,b);self._wword(24,b>>64);self._wbyte(1,(int(self.cnt)<<1)|int(self.fin));self.ev.append(("demand-fields",b,self.cnt,fin))
   self._wbyte(0,1);self.st="pending-unenqueued";self.ev.append(("demand-state-release",b));return"pending"
  def ireset(self):
   assert self.st=="enqueued";self._wbyte(0,0);self._wword(8,0);self._wword(24,0);self._wbyte(1,0);self.st,self.blks="none",None;self.fin=False;return"reset"
  def ibegin(self,outbox):
   if self.st!="pending-unenqueued":return"no-demand"
   st,fl,blks,gen=self.sfields();assert st==1 and blks==self.blks and fl==((int(self.cnt)<<1)|int(self.fin));pay=blks|(int(self.cnt)<<94)|(int(self.fin)<<95);rec_=pp((1<<63)-1,self.src,8,0,0,pay)
   if not outbox.can_enq("demand"):return"blocked"
   outbox.wslot(rec_,"demand");return"slot-written"
  def ipub(self,outbox):
   outbox.ptail();self._wbyte(0,2);self.st="enqueued";gen=(self.sfields()[3]+1)%(1<<64);self._wword(16,gen);pw.wds[self.gen]=gen;pw.wk(self.gen);return"enqueued"
  def itry(self,outbox):
   begun=self.ibegin(outbox);return self.ipub(outbox)if begun=="slot-written"else begun
  def wenq(self,istep,interleave=None):
   while True:
    gen=self.sfields()[3];assert pw.wds[self.gen]==gen;ops["park_gen_load_before_check"]+=1;psites.add("final-demand");self.ev.append(("gen-load",gen));self.ev.append(("state-check",self.st))
    if self.st=="enqueued":return"enqueued"
    if interleave is not None:
     interleave();interleave=None
    result=pw.prk("issue-final",self.gen,gen);self.ev.append(("park",gen,result))
    if result=="parked":pw.parked_sites.add("final-demand")
    if result=="returned-immediately":continue
    istep()
  def fdemand(self,outbox,final_b,istep,eof):
   while True:
    if self.st=="pending-unenqueued":self.wenq(istep)
    if self.st=="enqueued":self.ireset()
    if self.st=="none":
     assert self.iset(final_b,fin=True)=="pending";break
   self.wenq(istep);self.ireset();eof();return"eof"
 ds=DS("main");assert ds.iset(17)=="pending";assert ds.iset(18)=="skipped-pending";assert ds.blks==17 and ds.last==17;pend={t:pk(t,1,2,t,100+t,1000+t,2000+t)for t in range(2)}
 bulk2_ring=Ring("bulk2",1,"insert2",ga="insert2-gen");bulk2=mkchan("l1d2","insert2",bulk2_ring,24);bulk2.append(rec(9100));bulk2.flush();grant_ring=Ring("grant2",1,"insert2",ga="insert2-gen")
 grant_chan=mkchan("l1gd","insert2",grant_ring,48,cap=PCAP,immediate=True);rr2=Ring("reply2",1,"insert2",ga="insert2-gen");reply_chan=mkchan("l1rd","insert2",rr2,48,cap=PCAP,immediate=True);sord=[]
 def iscan():
  while grant_ring.hready():
   _,recs,*_=consume(grant_ring);g=up(recs[0]);assert g["type"]==2
   for part in(0,1):
    assert part_out.try_enq(pp(7,2,1,part,g["tag"],part),"part")
   sord.append("grant")
  while rr2.hready():
   _,recs,*_=consume(rr2);g=up(recs[0]);assert g["type"]==3;del pend[g["tag"]];sord.append("reply")
  if ds.st=="pending-unenqueued":
   result=ds.itry(admit_out);sord.append("demand-"+result)
  ops["home_priority_check"]+=1
  if bulk2_ring.hready():
   if len(pend)>=2:
    sord.append("bulk-paused")
   else:
    _,recs,*_=consume(bulk2_ring);assert tags(recs)==[9100];pend[2]=pk(2,1,0,0,102,1002,2002);sord.append("bulk")
 grant_chan.append(pp(2,7,2,0,0,0));iscan();assert sord==["grant","demand-blocked","bulk-paused"];assert bulk2_ring.hready()and len(pend)==2;assert pw.wds[bulk2.mb]==0
 reply_chan.append(pp(2,7,3,0,1,0));iscan();assert sord[-3:]==["reply","demand-blocked","bulk"];assert set(pend)=={0,2}
 up2_ring=Ring("admit-up2",1,"l1admit2");up2_chan=mkchan("admit-prod2","l1admit2",up2_ring,48,cap=PCAP,immediate=True);producer2=OP("admit-prod2",admit_out,up2_chan);gen_before=pw.wds["insert2-gen"]
 assert producer2.step()=="published";assert pw.wds["insert2-gen"]==gen_before+1;gen_seen=pw.wds[ds.gen];assert ds.st=="pending-unenqueued";iscan();assert sord[-1]=="demand-enqueued"
 assert ds.st=="enqueued"and pw.wds[ds.gen]!=gen_seen;assert ds.wenq(lambda:None)=="enqueued";assert[k for k,_ in admit_out.items]==(["admit"]*4+["demand","demand"])
 assert up(admit_out.items[-1][1])["payload"]&((1<<94)-1)==17;assert ds.ireset()=="reset";assert ds.st=="none"and ds.last==17;assert ds.iset(18)=="rate-limited"and ds.st=="none";assert ds.iset(33)=="pending"
 iscan();assert sord[-1]=="demand-blocked";assert producer2.step()=="published";iscan();assert sord[-1]=="demand-enqueued";assert ds.ireset()=="reset"
 assert[up(r)["payload"]&((1<<94)-1)for k,r in admit_out.items if k=="demand"]==[16,17,33];assert pc("insert2","insert2-gen",lambda:grant_ring.hready()or rr2.hready()or bulk2_ring.hready()or(ds.st=="pending-unenqueued"and admit_out.can_enq("demand")),site="home-insert")=="parked"
 grant_chan.append(pp(2,7,2,0,9,0));assert"insert2"not in pw.pkd;iscan();S.append("second-demand-backpressure");S.append("demand-reset-cycle")
 m2_out=Outbox("m2","insert2-gen");m2=DS("m2",src=4);assert m2.iset(64)=="pending";assert m2.ibegin(m2_out)=="slot-written";assert m2.st=="pending-unenqueued"and not m2_out.items
 try:m2_out.deq();raise SystemExit
 except AssertionError as e:assert"tail publication"in str(e)
 assert m2.ipub(m2_out)=="enqueued"and m2.st=="enqueued";assert up(m2_out.deq()[1])["payload"]&((1<<94)-1)==64;S.append("demand-publication");third_out=Outbox("third","insert2-gen")
 for i in range(5):
  assert third_out.try_enq(pp(1,2,0,0,i,i),"admit")
 assert third_out.try_enq(pp((1<<63)-1,2,8,0,0,16),"demand");third=DS("third");pw.wds["window-third"]=0
 assert third.iset(40)=="pending";assert third.itry(third_out)=="blocked";assert pc("issue-third","window-third",lambda:False,site="window-space")=="parked"
 pw.bump("window-third");assert"issue-third"not in pw.pkd;assert third.iset(41)=="skipped-pending";assert third.st=="pending-unenqueued"and third.blks==40 and third.last==40
 assert[k for k,_ in third_out.items].count("demand")==1;assert pc("issue-third","window-third",lambda:False,site="window-space")=="parked";third_out.deq();assert third.itry(third_out)=="enqueued"
 assert[up(r)["payload"]&((1<<94)-1)for k,r in third_out.items if k=="demand"]==[16,40];pw.bump("window-third");assert"issue-third"not in pw.pkd
 assert third.iset(42)=="rate-limited";assert third.iset(56)=="pending"and third.last==56;assert third.itry(third_out)=="blocked";third_out.deq();assert third.itry(third_out)=="enqueued"
 assert[up(r)["payload"]&((1<<94)-1)for k,r in third_out.items if k=="demand"]==[16,40,56];big=(1<<70)+17
 assert up(pp((1<<63)-1,2,8,0,0,big))["payload"]==big;assert big<(1<<96);S.append("third-demand-skipped");S.append("pending-full-pause");big_out=Outbox("bigb","insert2-gen");big_ds=DS("bigb",src=9);big_b=(1<<78)+12345;assert big_ds.iset(big_b)=="pending";assert big_ds.sfields()==(1,2,big_b,0);assert struct.unpack_from("<Q",big_ds.slot,24)[0]==big_b>>64
 assert big_ds.itry(big_out)=="enqueued"and up(big_out.items[-1][1])["payload"]==big_b|(1<<94);S.append("demand-slot-128bit-b")
 wrap_out=Outbox("genwrap","insert2-gen");wrap_ds=DS("genwrap",src=10);wrap_ds._wword(16,(1<<64)-1);pw.wds[wrap_ds.gen]=(1<<64)-1;assert wrap_ds.iset(16)=="pending"and wrap_ds.sfields()[3]==(1<<64)-1
 assert wrap_ds.wenq(lambda:None,interleave=lambda:wrap_ds.itry(wrap_out))=="enqueued";assert wrap_ds.sfields()[3]==0 and("park",(1<<64)-1,"returned-immediately")in wrap_ds.ev;S.append("demand-gen-wrap")
 wg_ring=Ring("wg",1,"wg-cons");wg=mkchan("wg-prod","wg-cons",wg_ring,104);wg.cur=1;wg._pstore();wg._mb_store(7);wg.cur=2;wg._pstore();assert wg.mb_val()==7 and wg.dwords()[1]&0x7FF==2
 wg.eseq=3;wg._rdesc_store();wg.cur=3;wg._pstore();assert wg.rdwords()[0]==3 and wg.mb_val()==7
 wg_ds=DS("wg",src=11);wg_ds._wword(16,41);pw.wds[wg_ds.gen]=41;assert wg_ds.iset((1<<70)+5)=="pending"and wg_ds.sfields()[3]==41;wg_out=Outbox("wg","insert2-gen");assert wg_ds.itry(wg_out)=="enqueued"and wg_ds.sfields()==(2,2,(1<<70)+5,42);S.append("word-stores-interleave")
 ret_ring=Ring("ret136",1,"ret-cons");ret_ch=mkchan("ret-prod","ret-cons",ret_ring,104)
 for chunk in range(2):
  for i in range(CAP):ret_ch.append(bytes([chunk*CAP+i])*104)
  ret_ch.flush()
 assert ret_ch.append(bytes([99])*104,resume_pos=99)=="parked"and len(ret_ch.pend)==136;consume(ret_ring);assert ret_ch.resm()==("appended",99);S.append("retained-record-136b");_bs=globals().get("_B_SRC")
 if _bs is None:
  import os as _os;_bs=open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"routing_check_b.py")).read()
 _ctx=dict(globals());_ctx.update(locals());exec(compile(_bs,"routing_check_b.py","exec"),_ctx,_ctx)
 assert{"doorbell-consumer","home-insert","outbox-producer","admission-space","admission-nonempty","regen-service-mailbox","window-space","handoff-space","root-control","final-demand","start-barrier","term","producer-credit-mailbox","assembly-arrival"}<=psites,psites;assert pw.parked_sites>=psites,(pw.parked_sites,psites)
 assert ops["stall_flush_scan_cost"]==6*ops["stall_flush_scan_exam"]>0;assert ops["quiescence_exam_cost"]==6*ops["quiescence_head_exam"]
 assert ops["chunk_publish"]>0 and ops["credit_return"]>0;assert ops["header_pack"]==ops["chunk_publish"];assert ops["ring_reserve"]==ops["chunk_publish"];assert ops["ring_entry_store"]==ops["chunk_publish"]
 assert ops["credit_return"]==ops["chunk_consume"];assert ops["ring_slot_reset"]==ops["chunk_consume"];assert ops["credit_check"]>=ops["chunk_publish"];assert ops["gen_increment"]>=ops["chunk_publish"]
 assert ops["wake"]>=ops["chunk_consume"];chtot=[]
 for(cid,seq),entry in pl.items():
  assert pub_total(cid,seq,"sender")<=56,(cid,seq);assert pub_total(cid,seq,"receiver")<=48,(cid,seq);assert pub_total(cid,seq,"other")<=37,(cid,seq);total=pub_total(cid,seq);chtot.append(total);assert total<=141<160,(cid,seq,total)
 assert chtot and max(chtot)==141
 for side,lims in _pub_limits.items():
  for cmp_,lim in lims.items():assert max(e.get((side,cmp_),0)for e in pl.values())==lim,(side,cmp_,lim)
 assert cex+4+4*160==772;assert lex+4+6*160==1109;S.append("executed-ops-itemisations")
 return{"chunk_capacity_scaled":CAP,"priority_capacity_scaled":PCAP,"priority_capacity_production":16,"quiescence_min_scaled":QMIN,"ring_min_capacity":4,"chunk_header_bytes":64,"publish_itemised":141,"publish_budget":160,"comb_base":comb_base,"comb_charged_per_digit":152,"comb_worst_per_digit":772,"collision_base":coll_base,"collision_charged_per_leaf":164,"collision_worst_per_leaf":1109,"valid_comb_roots":49152,"trigger_threshold_demands":1048576,"quiescence_scan":"head_only","quiescence_exam_instr":6,"seqlock_version_bits":128,"trigger_ldadd_cap":1048576,"demand_rate_limit_blocks":16,"accounted_trigger":"demanders_plus_exhausted_plus_parked","seqlock_reader_spin_bound":4,"demand_payload_bits":96,"demand_blocks_bits":94,"park_sites":sorted(psites),"parked_sites":sorted(pw.parked_sites),"shards_per_root":65536,"max_chunk_executed_cost":max(chtot),"chunks_costed":len(chtot),"comb_touch_executed":cex,"collision_touch_executed":lex,"executed_ops":dict(sorted(ops.items())),"scenarios":S,"alias_prefix":_ctx["alias_prefix"],"handoff":_ctx["handoff"],"wave":{**wave_backpressure_check(seed),"ack_before_type13":_ctx["ajr"]}}
