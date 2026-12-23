#!/usr/bin/env python3
"""v30 secp256k1 routing sim (standalone evidence, not a declared
experiments[] entry). Scaled
routing.md (1)-(122): D=6 (prod 40), CAP=4 (256), FL=2 (64), waiter
cap 8 (256; max/link 7, prod 41). Explicit inj/fwd/trn/con/dst;
doorbell timing is routing.md's premise. Seed JSON stdin (argv/
default fallback), masked 64-bit; one JSON object out.
ring [slots,head,tail,occ,blocked,owed,cum], out [slots,head,tail,
occ,credit,waiters,whead,wtail,mailbox,last,batch,rtail],
desc [dest,slot,X,id,hops,last,src]."""
import copy,json,random,sys
D,CAP,FL,WC,TS,PC=6,4,2,8,4096,1024
SL,HD,TL,OC=0,1,2,3  # shared ring/out fields
BLK,OW,CUM=4,5,6  # ring fields
CR,W,WH,WT,MB,LS,BA,RT=range(4,12)  # out fields
DE,SO,X,ID,HO,LA,SR=range(7)  # desc fields
def lb(x):return(x&-x).bit_length()-1  # (8)-(9)
def pack(r,h,l):return r|(h<<8)|(l<<16)  # (37)-(39)
def probe(table,size,cap,slot,x,tid,st):
  # linear probe, full-X only; st=[notice,notices,alias]
  for i in range(cap):
    s=(slot+i)%size
    if s not in table:table[s]=(x,tid);return "insert"  # X=0 ok
    sx,sid=table[s]
    if sx==x:
      if sid==tid:return "duplicate"
      if st[0]:return "suppressed"
      st[0]=True;st[1]+=1;return "collision"
    if sx[0]==x[0]:st[2]+=1  # word-0 alias: keep probing
  return "probe_cap"
class Sim:
  def __init__(s):
    s.R,s.O,s.T,s.N={},{},{},{}  # rings, outs, tables, notice
    s.injset,s.done,s.links=set(),set(),set()
    s.c=dict(parks=0,resumes=0,full=0,partial=0,stalls=0,
        delivered=0,inserts=0,collisions=0)
  def ring(s,node,r):
    if(node,r) not in s.R:
      s.R[node,r]=[{},0,0,0,0,0,0]
      if r<D:s.links.add((node^(1<<r),r))
    return s.R[node,r]
  def out(s,node,link):
    if(node,link) not in s.O:
      s.O[node,link]=[{},0,0,0,CAP,{},0,0,0,0,0,0]; s.links.add((node,link))
    return s.O[node,link]
  def inj(s,node,d):  # source-ring only, never inbound
    r=s.ring(node,D)
    if r[OC]==CAP:s.c["stalls"]+=1;s.check();return False
    assert r[TL] not in r[SL] and d[ID] not in s.injset; r[SL][r[TL]]=d;r[TL]=(r[TL]+1)%CAP;r[OC]+=1
    s.injset.add(d[ID]);s.check();return True
  def _fl(s,node,r,n,full):  # producer (86)-(90)
    ring=s.R[node,r];ring[CUM]+=n
    s.out(node^(1<<r),r)[MB]=ring[CUM]  # cumulative overwrite
    s.c["full" if full else "partial"]+=1
  def _drn(s,node,r):  # owed (30)-(35), partial (79)-(85)
    if r==D:return  # source drain owes nothing
    ring=s.R[node,r];ring[OW]+=1
    if ring[OW]==FL:ring[OW]=0;s._fl(node,r,FL,True)
    elif ring[OC]==0 and ring[OW]:
      n,ring[OW]=ring[OW],0;s._fl(node,r,n,False)
  def _enq(s,node,r,link,reserved,cred):
    # (15)-(35) fresh tail, one debit/hop: stored credit cred
    # (normal) or cred-1 (pre-debit (55)); store cred-1 both paths.
    ring,o=s.R[node,r],s.O[node,link];d=ring[SL][ring[HD]]; assert o[CR]==cred-reserved and cred>=1
    assert o[TL] not in o[SL] and link>d[LA]; o[SL][o[TL]]=d;o[TL]=(o[TL]+1)%CAP;o[OC]+=1
    del ring[SL][ring[HD]];ring[HD]=(ring[HD]+1)%CAP; ring[OC]-=1;o[CR]=cred-1;d[HO]+=1;d[LA]=link
    s._drn(node,r)
  def fwd(s,node,r):  # guards (107)-(112), then (1)-(14)
    ring=s.R.get((node,r))
    if ring is None or ring[OC]==0:return "empty"
    if ring[BLK]:return "blocked"
    d=ring[SL][ring[HD]];xor=d[DE]^node
    if xor==0:return s.dst(node,r)
    link=lb(xor)
    if r<D:assert r<link
    o=s.out(node,link)
    if o[CR]<1:  # park (37)-(46), head stays
      assert o[WT] not in o[W]; o[W][o[WT]]=pack(r,ring[HD],link)
      o[WT]=(o[WT]+1)%WC;ring[BLK]=o[WT]+1; s.c["parks"]+=1;s.check();return "parked"
    s._enq(node,r,link,0,o[CR]);s.check();return "sent"
  def dst(s,node,r):
    ring=s.R[node,r];d=ring[SL][ring[HD]]; assert d[DE]==node and not ring[BLK]
    assert d[HO]==bin(d[DE]^d[SR]).count("1")  # hops = popcount
    del ring[SL][ring[HD]];ring[HD]=(ring[HD]+1)%CAP
    ring[OC]-=1;s._drn(node,r)  # owed before probe outcome
    st=s.N.setdefault(node,[False,0,0])
    out=probe(s.T.setdefault(node,{}),TS,PC,d[SO],d[X],
        d[ID],st)
    s.done.add(d[ID]);s.c["delivered"]+=1
    if out=="insert":s.c["inserts"]+=1
    if out=="collision":s.c["collisions"]+=1
    s.check();return out
  def trn(s,node,link):  # transport (65)-(78)
    o=s.O.get((node,link))
    if o is None or o[OC]==0:return "empty"
    rr=s.ring(node^(1<<link),link); assert o[RT]==rr[TL] and o[RT] not in rr[SL] and rr[OC]<CAP
    rr[SL][o[RT]]=o[SL].pop(o[HD]);rr[OC]+=1
    o[RT]=(o[RT]+1)%CAP;rr[TL]=o[RT]  # publish (73)
    o[HD]=(o[HD]+1)%CAP;o[OC]-=1;s.check();return "moved"
  def con(s,node,link):  # consumer (91)-(106), dispatch (47)-(64)
    o=s.O.get((node,link))
    if o is None:return 0
    diff=o[MB]-o[LS];assert 0<=diff<=CAP
    o[CR]+=diff;o[LS]=o[MB];o[BA]=diff  # (96)-(99)
    done=0
    while o[WH]!=o[WT] and o[BA]>0:  # guard (101)-(104)
      e=o[W].pop(o[WH]);r,head,wl=e&63,(e>>8)&255,e>>16; ring=s.R[node,r]
      assert wl==link and o[CR]>=o[BA]>=1; assert ring[BLK] and ring[HD]==head
      cred=o[CR];o[CR]=cred-1  # (53)-(55) pre-debit
      o[WH]=(o[WH]+1)%WC;o[BA]-=1
      ring[BLK]=0;s.c["resumes"]+=1;done+=1  # (63)
      s._enq(node,r,link,1,cred)  # reserved = 1
    s.check();return done
  def check(s):  # invariants after every service
    ids,held=[],{}
    for(node,r),ring in s.R.items():
      assert 0<=ring[OC]<=CAP and ring[OC]==len(ring[SL]); assert ring[TL]==(ring[HD]+ring[OC])%CAP
      assert 0<=ring[OW]<FL
      for d in ring[SL].values():
        ids.append(d[ID]); assert r==D or d[DE]==node or lb(d[DE]^node)>r
    for(node,link),o in s.O.items():
      assert 0<=o[OC]<=CAP and o[OC]==len(o[SL]); assert o[TL]==(o[HD]+o[OC])%CAP
      assert 0<=o[CR]<=CAP and o[BA]>=0; assert(o[WT]-o[WH])%WC==len(o[W])<=D+1
      for e in o[W].values():
        r=e&63;assert e>>16==link and(node,r) not in held; held[node,r]=link;assert s.R[node,r][BLK]
        assert s.R[node,r][HD]==(e>>8)&255
      for d in o[SL].values():
        ids.append(d[ID]); assert lb(d[DE]^node)==link and d[LA]==link
    for k,ring in s.R.items():
      assert bool(ring[BLK])==(k in held)
    for node,link in s.links:  # credit conservation per link
      o,rr=s.out(node,link),s.ring(node^(1<<link),link); assert rr[CUM]==o[MB] and o[MB]>=o[LS]
      assert o[CR]+o[OC]+rr[OC]+rr[OW]+o[MB]-o[LS]==CAP
    assert len(ids)==len(set(ids))  # exactly-once
    assert not set(ids)&s.done; assert set(ids)|s.done==s.injset
  def snap(s):return copy.deepcopy(s.__dict__)
def probe_ck():
  for r,h,l in[(r,h,l) for r in(0,40) for h in(0,255)
      for l in(0,39)]:  # pack exact at production ranges
    e=pack(r,h,l); assert(e&63,(e>>8)&255,e>>16)==(r,h,l)
  t,st,x={},[False,0,0],(11,22,33,44)
  cases=[(5,x,1),(4,(11,99,33,44),2),(4,x,3),(4,x,4),(5,x,1),
      (4,(11,77,88,99),5),(10,(0,0,0,0),6)]
  # insert, alias, alias-before-genuine collision, suppressed,
  # duplicate, alias-then-insert, X=0 insert
  out=[probe(t,64,8,slot,key,tid,st) for slot,key,tid in cases]
  assert out==["insert","insert","collision","suppressed",
      "duplicate","insert","insert"],out
  assert st[1]==1 and st[2]==4 and len(t)==4
  assert t[5]==(x,1)  # stored unchanged
  full={i:((100+i,0,0,0),50+i) for i in range(4)}; st2=[False,0,0]
  assert probe(full,16,4,0,(999,0,0,0),60,st2)=="probe_cap"
  assert len(full)==4 and st2[1]==0
  return{"outcomes":out+["probe_cap"],"notices":1,"alias":4}
def det_ck():
  s,tid=Sim(),[0]
  def mk(src):
    tid[0]+=1;t=tid[0]
    return[4,t*7%TS,(t,0,0,0),t,0,-1,src]
  for _ in range(CAP):assert s.inj(0,mk(0))
  fifth=mk(0);assert not s.inj(0,fifth)  # source-full stall
  for _ in range(CAP):assert s.fwd(0,D)=="sent"
  assert s.O[0,2][CR]==0
  for _ in range(CAP):assert s.trn(0,2)=="moved"
  assert s.R[4,2][OC]==CAP  # receiver link2 full
  assert s.inj(0,fifth) and s.fwd(0,D)=="parked"  # source waiter
  for src,link in((1,0),(2,1)):  # waiters in0, in1
    assert s.inj(src,mk(src)) and s.fwd(src,D)=="sent"; assert s.trn(src,link)=="moved"
    assert s.fwd(0,link)=="parked"
  assert len(s.O[0,2][W])==3 and s.c["parks"]==3
  snap=s.snap()  # spurious blocked/diff-0 identical
  assert s.fwd(0,D)=="blocked" and s.con(0,2)==0; assert s.snap()==snap
  assert s.fwd(4,2)==s.fwd(4,2)=="insert"
  assert s.O[0,2][MB]==2 and s.O[0,2][CR]==0  # delayed mailbox
  assert s.con(0,2)==2  # diff 2 resumes exactly 2
  assert s.c["resumes"]==2 and s.R[0,1][BLK]; snap=s.snap()
  assert s.con(0,2)==0 and s.snap()==snap  # no double credit
  for _ in range(2):assert s.trn(0,2)=="moved"
  assert s.fwd(4,2)==s.fwd(4,2)=="insert"
  assert s.con(0,2)==1 and s.trn(0,2)=="moved"  # 3rd resumes
  for _ in range(3):assert s.fwd(4,2)=="insert"
  assert s.con(0,2)==s.con(1,0)==s.con(2,1)==0
  assert s.c==dict(parks=3,resumes=3,full=3,partial=3,stalls=1,
      delivered=7,inserts=7,collisions=0),s.c
  for n,l in s.links:assert s.O[n,l][CR]==CAP
  return dict(s.c)
def rand_ck(seed):
  rng,s,pend=random.Random(seed&((1<<64)-1)),Sim(),[]
  for i in range(100):
    src=rng.randrange(1<<D)
    pend.append((src,[63,rng.randrange(TS),
        (i+1,rng.getrandbits(64),0,0),1000+i,0,-1,src]))
  def acts(burst):
    a=[("inj",src,d) for src,d in pend
        if s.R.get((src,D)) is None or s.R[src,D][OC]<CAP]
    for(node,r),ring in s.R.items():
      if ring[OC] and not ring[BLK]:
        if burst and ring[SL][ring[HD]][DE]==node:continue
        a.append(("fwd",node,r))
    a+=[("trn",n,l) for(n,l),o in s.O.items() if o[OC]]
    if not burst:
      a+=[("con",n,l) for(n,l),o in s.O.items()
          if o[MB]!=o[LS]]
    return a
  def step(act):
    k,a,b=act
    if k=="inj":assert s.inj(a,b);pend.remove((a,b))
    elif k=="fwd":s.fwd(a,b)
    elif k=="trn":s.trn(a,b)
    else:s.con(a,b)
  while acts(True):step(rng.choice(acts(True)))  # no con/dst drain
  bp=s.c["parks"];assert bp>=6,bp; steps=0
  while s.c["delivered"]<100:
    steps+=1;assert steps<100000
    if rng.random()<0.10:  # spurious service
      if rng.random()<0.5:s.fwd(rng.randrange(64),rng.randrange(7))
      else:s.con(rng.randrange(64),rng.randrange(D))
      continue
    a=acts(False);assert a,"deadlock";step(rng.choice(a))
  for n,l in list(s.links):s.con(n,l)
  assert not pend and s.c["parks"]==s.c["resumes"]; assert s.c["inserts"]==s.c["delivered"]==100
  for n,l in s.links:
    assert s.O[n,l][CR]==CAP and s.O[n,l][OC]==0
  return dict(s.c,burst_parks=bp,steps=steps)
def checks(seed):
  return{"ok":True,"seed":seed,"version":"v30-routing1",
      "scaled":{"dim":D,"cap":CAP,"flush_batch":FL,
          "waiter_cap":WC},
      "checks":{"destination_probe":probe_ck(),
          "deterministic":det_ck(),
          "random_burst":rand_ck(seed)}}
def read_seed():
  try:return int(json.loads(sys.stdin.read())["seed"])
  except Exception:
    try:return int(sys.argv[1])
    except Exception:return 20261223
if __name__=="__main__":print(json.dumps(checks(read_seed())))
