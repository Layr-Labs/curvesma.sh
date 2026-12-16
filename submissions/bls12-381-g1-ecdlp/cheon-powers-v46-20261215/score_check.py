import math as mt,random as rn
L=mt.log2
R=0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001;P=0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab;B=0x5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe
def _bd(d):
 B=mt.isqrt(d-1)+1;return B,(d+B-1)//B
def s2dims():
 out={}
 for d in list(range(1,5001))+[8192,1<<20,1546904,1<<31]:
  B,T=_bd(d);dl=B*T-d;assert (B-1)**2<d<=B*B and T<=B and 0<=dl<B
  for k in(range(d)if d<=5000 else[0,1,B-1,B,d-1,d//2]):
   j,t=k%B,k//B;assert j<B and t<T and j+B*t==k
  for k in{0,max(dl-1,0),min(dl,d-1),d-1}:
   rp=[k]+([k+d]if k<dl else[]);assert len(rp)==1+(k<dl)<=2 and all(e<B*T and e%d==k for e in rp)and k+2*d>=B*T
  if d>5000:out[str(d)]=[B,T,round(L((6*(B+T)+6)*2**20+2*2**21.5),3),dl]
 assert out[str(1<<20)][2]<34 and out[str(1<<31)]==[46341,46341,39.085,4633]and[out[str(d)][3]for d in(1<<20,1546904)]==[0,632]
 return out
def score_check(RO):
 m=(RO-1)//(1<<20);NH=m/6;sNH=mt.sqrt(NH);eo=mt.sqrt(mt.pi*NH)*mt.erf(3);gate=0.3908;ec=gate*eo;cold=gate*(1-mt.exp(-9));assert cold-1e-6>=0.39075
 ledger={"zvy":11*383,"fr":384,"overhead":413,"glv":153,"key":11,"probe":21.4,"collision_routing":168,"zvab":3*164,"preprocessing":18.6};plf=mt.ceil(sum(ledger.values()));assert plf==5874
 bsc=L(ec)+L(plf/2000);claim=117.22;assert abs(bsc-117.160625)<0.000001;W=2**88;Q=2**68;_vje=2**48;assert W==(1<<20)*Q and Q==_vje*(1<<20);_vbn=eo/W+1;wcp=mt.ceil((6*sNH)/W);assert wcp==1769906445 and abs(L(_vbn)-28.962)<0.001;_vhl=[4*(W/1024+2**63),2**63*416,2*2**63*320,64*2**63,4*2**68,(1<<20)*49152*(6+1152),320*(49152*(1<<20)+4*49152*65536+2*49152)+192*49152,2048*(1<<20),2**32*256,4352+16*(1<<20),4*(1<<20)+16];_vgg=sum(_vhl);assert _vgg<=2**81 and abs(L(_vgg)-80.011)<0.01;wwe=2**81*_vbn;www=2**81*wcp;assert abs(L(wwe/2000)-99.0)<0.01 and abs(L(www)-111.722)<0.01;_vbr=320*(49152*(1<<20)+4*49152*65536+2*49152)+192*49152;ppw=(2**44+1)*_vbr;assert abs(L(_vbr)-44.229)<0.001 and abs(L(ppw)-88.229)<0.001 and abs(ppw/(3*W)-0.391)<0.001;_vhh=ppw*_vbn;_vga=ppw*wcp;assert abs(L(_vga)-118.950)<0.001;score=L(gate*((eo+W)*plf+wwe+_vhh)/2000);adb=score-bsc;assert 0.00028<adb<0.00030 and abs(score-117.160915)<0.000001 and claim-score>=0.05;assert abs(L(1+W/eo)-2.76e-9)<1e-10;assert 11+5*17+6*6+10+3==145 and 145+12+4+7==168;assert 145+4+6*320==2069
 assert 8+16+6+9+22+26+26+15==128 and 128+28+4+4==164;assert 128+4+4*320==1412;assert 140+131+40==311 and 311+9==320;assert 19*383+252+128+57+32+10==7756<8000;ccn=6*2**85*8000
 assert abs(L(ccn)-100.55)<0.01;assert ccn/eo<2**-16;pit=(2.125*2**120/eo+469*384/2**20+2*608*383/2**20+0.001+ccn/eo);assert abs(pit-18.073)<0.001 and pit<18.6
 bcc=mt.ceil((64*2**20+64)/(48*1024));assert bcc==1366
 _vbf=(6*2**46/8+(2**20+2)*bcc*320+16*2**20*469*384+16*2**20*1000+16*2**29)
 assert _vbf==56281789191936 and abs(L(_vbf)-45.677)<0.001 and L(_vbf)<47
 bnr=(6*2**46/8+(2**20+2)*bcc*320+2*2**20*469*384+2**31+2**30);assert L(bnr)<45.61
 w8c=224*3600+247*7000+471*64+1000;assert w8c==2566544 and w8c<2**21.5
 w8t=3*2**30+2*2**20+2;assert w8t*2**21.5<2**53.1
 w8e=32*3600+32*7000+232864+10000;assert w8e==582064 and w8e<2**20
 assert w8c+w8e>2**20;assert 2*w8c+(6*2048+6)*2**20<2**34 and _bd(1<<31)==(46341,46341);pun=(2.125*2**120+ccn+2**77+2**47+w8t*2**21.5+2**72.7)/2000;assert L(pun)<110.15;RR=6*2**13;SS=2**16;GG=2**20;assert RR==49152 and RR*SS==6*2**29
 cbk=2**20+2**32+2+2+2**32+2**63
 pap=2**63+2**32+2+2+2**32+2**63;pgr=2**20+2**32+2+2+2**32+2**63;cch=2*(GG*RR+RR*SS+RR*SS+RR*GG);kch=2+2**32+2**63+RR;_vho=RR
 chn=cbk+2*pap+2*pgr+cch+kch+_vho;obj=2*chn
 assert abs(L(chn)-66.000)<0.01;assert abs(L(obj)-67.000)<0.01
 def rcp(n):
  cap=4
  while cap<=3*n:cap*=2
  return cap
 ren=(2**63*6*rcp(1)+((2**32-1)*rcp(1)+rcp(GG))
 +2**32*(2*rcp(2**31)+6*rcp(1))+(2*rcp(GG)+(2**32-1)*2*rcp(1))+2*(5*rcp(2**31)+6*rcp(1))+5*rcp(2)+GG*2*rcp(RR)+RR*(2*rcp(GG)+2*rcp(SS)+rcp(1))+RR*SS*2*rcp(1)+rcp(RR))
 assert abs(L(ren)-68.000)<0.01;rings=(6*2**63+11*2**32+22+6+2*GG+5*RR+2*RR*SS);assert 2**31<(1<<32)and 6*2**31+5<2**34
 _vfp=dict(leaf=6,gen=13,l12=12,root=9,combroot=6,shard=3);assert max(_vfp.values())==13 and 80+10+6*12==162 and 80+10+13*12==246
 init=(chn*(36+20+1)+ren*3.5+rings*4+(24+162)*2**63+(4226+84)*GG+(64+234)*(2**32+RR+RR*SS));assert abs(L(chn*56)-71.807)<0.01;assert abs(L(ren*3.5)-69.807)<0.01
 assert abs(L(init)-72.60)<0.02 and init<2**72.7;assert init/eo<2**-44;assert L(init/2000)<61.7;assert abs(L(chn*112)-72.807)<0.01;assert abs(L(ren*24)-72.585)<0.01
 zer=2.125*2**120;assert abs(zer/eo-17.456)<0.01;clv=6*sNH;assert clv/2**121<0.207;assert 3*sNH/(1<<20)<2**98 and 1+98+20==119<=160;rex=clv*1.05*0.21*2**-95
 assert rex<2**25 and rex*2**21<2**46
 acp=9*NH*2**-216;aen=NH*2**-216*(1-mt.exp(-9));acl=gate*aen
 assert abs(L(acp)-19.442)<0.001 and abs(L(aen)-16.272)<0.001
 assert abs(L(NH/2**216)-16.272)<0.001;pal=469*384+3*1412+4213+413+153+384+11+512+64+2**20;assert pal==1238658 and pal<2**21
 aeo=acp*2**21;assert abs(L(aeo)-40.442)<0.001
 aec=gate*aeo/2000;assert abs(L(aec)-28.121)<0.001
 assert aec/2**score<2**-88 and claim-score>=0.03;assert 2**40*2**22==2**62
 _vkx=320*RR/(4*3*2**20);ars=320*SS/((65537-1)*128);asr=320/((9-1)*128);arg=320*GG/((2097153-1)*128)
 assert(ars,asr,arg)==(2.5,0.3125,1.25)
 for ibc in(1,16,64,128,256,1024):
  oob=max(1,ibc//2);oar=320/oob;nar=320*SS/((65537-1)*128);assert nar==2.5
  if ibc==64:
   assert oob==32 and oar==10.0
 assert 2**26//128==524288 and 1024//128==8;stw=(320*(RR*GG+4*RR*SS+2*RR)/(3*2**40)+192*RR/(3*2**40));dst=stw/16
 tfl=(320*(RR*GG+4*RR*SS+2*RR)+192*RR)/(24*2**40);pkd=ppw/(3*W);stt=dst+tfl+pkd;assert stw<6.26 and abs(stt-1.563)<0.01;assert stt<1.60<6.26
 assert GG==2**20;assert abs(L(clv)-118.721)<0.01;assert clv/2**44+clv/2**44+wcp*(2**44+1)<2**76.32;assert 2*(clv/2**44+clv/2**44+wcp*(2**44+1))<2**77.32<2**128;assert(1<<20)*((clv/2**44+clv/2**44+wcp*(2**44+1))/2**64+1)<2**32.32
 assert clv/2**40<2**79<2**94 and abs(L(clv/2**40)-78.721)<0.01;bpb=(4*320/1024+3*320/128+_vkx+ars+asr+arg+320*RR/(3*2**20)+stt);assert abs(bpb-20.625)<0.02
 scb=(6*3/128+6*2*bpb/320+6*RR/(3*2**20)+6*stt/320);assert abs(scb-1.037)<0.02;pbd=bpb+scb;assert abs(pbd-21.662)<0.02 and pbd<25.20<28
 agr=320*(1/256+1/128+1/1024+1/256);assert abs(agr-5.31)<0.01;assert(256,128,1024,256)==(64*4,1024//8,1024,64*4);bld=2**63*2*(64+48*1024);blo=(cbk-2**63)*2*(64+48*1024)
 prb=(2*pap+2*pgr)*2*(64+16*48);kbf=(kch+_vho)*2*(64+16*48);cbf=sum((GG*RR+RR*SS)*2*(64+cap*24)+(RR*SS+RR*GG)*2*(64+cap*104)for cap in(1024,16))
 buf=bld+blo+prb+kbf+cbf
 lsm=6*16+4*8+2*24+40
 gst=(1024*48+2*1024*192+1024*4+88+32+8+128+8+4*8+3*128+8+8+16+16);que=(buf+chn*112+ren*24+2**63*2*64*48+RR*2*4*16+chn*136+GG*32+(128*1024+8*1024*1024)+2**63*lsm+GG*gst+(rings-6*2**63)*16+48*2**63+64*(2**32+2)+128*GG+128*1024+2**63*5328)
 assert abs(L(buf)-79.748)<0.02
 assert que<2**80 and abs(L(que)-79.927)<0.02
 agl=(2**31*2*(64+48*1024)+5*2**31*2*832+(2*2**33+2*2**22)*24+2**22*24+6*2**32*72)
 assert agl<2**48.8 and abs(L(agl)-47.717)<0.01
 assert abs(L(2**31*2*(64+48*1024))-47.587)<0.01;assert abs(L(5*2**31*2*832)-44.022)<0.01
 cmn=dict(obx=2*64*48,rings=6*4*24,pending=1024*64,ring_head_tail=6*16,event_gens=4*8,outbox_head_tail_gen=2*24,stop_done_seq=5*8,dsp=5328)
 nnc=dict(cmn,buf=2*2*832,dsc=2*72+6*40,ret=2*80,wst_=48)
 gnc=dict(cmn,buf=2*(64+48*1024)+4*2*832,dsc=5*72+6*40,ret=5*80+2*56,
  demand_slot=32,admission_fifo=1024*48,assembly_slots=1024*192,service_fifo=1024*192,
  fifo_state=88,rtr=1024*4,wgn=8,arc=16*8,ldm=8,stg=4*8,
  mbp=3*128,mba=8,mbe=8,creg=2*8,dht=2*8,wst_=128,dse=1024)
 nnl=sum(nnc.values());gnl=sum(gnc.values())
 assert nnc["buf"]==3328 and gnc["stg"]==32 and gnc["mbp"]==384 and gnc["mbe"]==8
 assert nnl==81720 and gnl==632344,(nnl,gnl)
 assert abs(L(nnl)-16.318)<0.01 and abs(L(gnl)-19.270)<0.01
 assert(8*1024*1024)//64*2.125==278528 and 278528*4096<2**30.1;assert(8*1024*1024+128*1024)//64*2.125==282880 and 8*2**30==2**33;assert 47-L(_vbf)>1.32
 _vgi=(2*2**16*2*(64+24*1024)+2*2**20*2*(64+104*1024)+2*2**22*24+2*2**18*24+2*(2**20+2**16)*2*96);assert _vgi<2**38.8;assert chn*320<2**74.5;assert 2**63*320+RR*SS*320<2**71.9
 assert 1024*64*2**63==2**79;peak=(2**126+2**94.585+2**77+2**80+2**53+2**61+2**46+2**50+2**79);assert L(peak)<126.01;assert 7*383+252+42<3600 and 16*383+288+96<7000;assert w8e<2**20<w8c<2**21.5
 slots=2**121;n=2000;num=den=0.0
 for i in range(n+1):
  u=6*i/n;w=1 if i in(0,n)else(4 if i%2 else 2);_vkj=mt.exp(-u*u/4);alpha=u*sNH/slots;probes=0.5*(1+1/(1-alpha)**2);num+=w*_vkj*probes;den+=w*_vkj
 epr=num/den;assert 16*epr+4<=21.4;mu=clv*4096/2**121;tt=4096/mu;_vjv=mu*(tt*mt.log(tt)-tt+1)/mt.log(2);assert _vjv-121>4500;regen=(2**20+469*384+5*2069+3*1412+4213+413+153+384+11+21+512)
 assert regen==1248960 and abs(L(regen)-20.252)<0.01 and regen<2**21;handoff=24+2069+80+2*2069+3*48+96;assert handoff==6551 and handoff<=6656 and regen+pal+6656<2**22;worst=plf-21.4-168-492+(4096*16+4)+2069+3*1412;assert abs(worst-77037.6)<0.01;wlg=L(clv)+L(worst/2000)
 assert abs(wlg-123.989)<0.01 and wlg<=123.99
 def _vir(d):return round(bsc+L((plf+d)/plf),3)
 _vit=dict(zip("390 402 450 fr333 fr450 fr512 fr768 fp736 d2 fan comb worst dbl p24 p32 ov95 cset hole idle".split(),map(_vir,[77,209,737,-51.023,66.030,128.057,384.172,3883.409,255,56,311,5645,660,8*epr,16*epr,95,24,21.66/320*3+6/1024,21.66*11/320*3+66/1024])))
 assert list(_vit.values())==[117.179,117.211,117.331,117.148,117.177,117.192,117.252,117.893,117.222,117.174,117.235,118.132,117.314,117.163,117.165,117.184,117.167,117.161,117.161],_vit
 acl=gate*aen
 for X,_vdv in((333,117.148),(450,117.177),(512,117.192),(768,117.252)):
  d=(X-384)*(1+469/2**20+16*2**20*469/ec+acl*470/ec);assert _vir(d)==_vdv,(X,d,_vir(d))
 assert 147+3*62==333 and 384-333==51 and 221+5*103==736
 hrm=plf*(2**(claim-score)-1);_vec=L(ec)+L((plf+255)/2000);assert abs(hrm-245.56)<0.01 and int(hrm)==245;assert abs(_vec-117.221933)<0.000001 and abs((_vec-claim)-0.001933)<0.000001;assert abs(L(ccn/eo)+16.411)<0.01 and abs(L(6*2**85/eo)+29.377)<0.01
 def wn(d):
  NHd=(RO-1)/(6*d);Ed=mt.sqrt(mt.pi*NHd)*mt.erf(3);Pd=2.125*2**120+ccn+2**77+2**47+w8t*2**21.5+2**72.7
  B,T=_bd(d);return L(gate/2000*(Pd+5856.544*(Ed+W)+2**81*(Ed/W+1)+(2**44+1)*_vbr*(Ed/W+1)+(6*(B+T)+6)*2**20+2*2**21.5))
 _vjb,_vjc=wn(1<<20),wn(1<<31);assert abs(_vjb-score)<2e-6 and abs(_vjc-111.840)<0.01,(_vjb,_vjc)
 return{"col":round(L(ec),6),"ope":round(L(eo),6),"co1":round(cold,6),"per":plf,"sco":round(score,6),"cla":claim,"mar":round(claim-score,6),"wor":worst,"wo1":round(wlg,3),"pr2":round(L(pun),3),"hea":round(hrm,2),"non":nnl,"gen":gnl,"pub":round(pbd,3),"sen":_vit,"dis":68,"pu4":311,"pu5":320,"wn_":round(_vjb,6),"wn1":round(_vjc,6),"s2":s2dims()}
def slot_handoff_check(seed):
 from copy import deepcopy
 import random
 assert 84+18+44+9==155<=160<=512 and 1024*4+16==4112 and 621880+4112+6352==632344
 N=4
 class M:
  def __init__(s,old=0,chk=1):
   s.old=old;s.chk=chk;s.nxt=[1,2,3,4];s.head=0;s.cnt=N;s.state=[0]*N;s.gen=[0]*N;s.held=set()
   s.ring=[None]*N;s.rh=s.rp=s.rt=0;s.fifo=[None]*N;s.sh=s.st=0;s.gw=s.demand=s.imm=s.done=0
   s.waiting=False;s.ap=s.sp=s.cp=0;s.grants=[];s.g0=s.ts=s.ei=s.pi=s.si=s.sg=s.ci=None
   s.mb=s.rep=0;s.ord=[0,1,2,3,5,6,7,4,8,9]if old else range(10)
  def key(s):return repr(sorted(s.__dict__.items()))
  def inv(s):
   if not s.chk:return
   F=[];h=s.head
   while h!=N:assert h not in F and 0<=h<N;F.append(h);h=s.nxt[h]
   R=[s.ring[k%N][0]for k in range(s.rh,s.rt)]
   if s.ap in(6,7):R=R[1:]
   T={s.pi}if s.ap==12 else set()
   assert len(R)==len(set(R))and not(set(F)&set(R))and not(set(F)&s.held)and not(set(R)&s.held)
   assert set(F)|set(R)|s.held|T==set(range(N))and s.cnt==len(F)+(-1 if s.ap==6 else 1 if s.ap==12 else 0)
   assert 0<=s.rp<=s.rh<=s.rt<=s.rp+N and all(s.gen[s.ring[k%N][0]]==s.ring[k%N][1]for k in range(s.rh,s.rt))
   E=[s.fifo[k%N]for k in range(s.sh,s.st)]
   assert len(E)==len(set(E))and set(E)<=s.held and 0<=s.st-s.sh<=N and None not in E
   if s.cp:assert s.ci in s.held and s.ci not in E and s.fifo[s.st%N]==s.ci and s.st-s.sh<N
   if s.sp:
    done={s.ord[k]for k in range(s.sp)}
    if 4 not in done:assert s.si in E
    elif 7 not in done:assert s.si not in E and s.si in s.held
   assert all(s.state[i]==0 for i in F)and all(s.state[i]in(1,2)for i in s.held)
  def dispatch(s):
   if s.waiting:s.waiting=False;s.ap=0
  def adm(s):
   p=s.ap;s.ap=p+1
   if p==0:s.g0=s.gw
   elif p==1:s.ts=s.rt
   elif p==2:
    if s.rh==s.ts:s.ap=8
    else:s.ei,eg=s.ring[s.rh%N];assert s.ei<N and s.state[s.ei]==2 and s.gen[s.ei]==eg
   elif p==3:s.nxt[s.ei]=s.head
   elif p==4:s.state[s.ei]=0
   elif p==5:s.head=s.ei
   elif p==6:s.cnt+=1
   elif p==7:s.rh+=1;s.ap=2
   elif p==8:s.rp=s.rh
   elif p==9:s.ap=10 if s.demand>0 and s.cnt>0 else 13
   elif p==10:s.pi=s.head;assert s.pi<N
   elif p==11:s.head=s.nxt[s.pi]
   elif p==12:
    s.cnt-=1;s.gen[s.pi]=(s.gen[s.pi]+1)%65536;s.state[s.pi]=1;assert s.pi not in s.held
    s.held.add(s.pi);s.demand-=1;s.grants.append(s.pi);s.ap=0
   elif s.gw!=s.g0:s.imm+=1;s.ap=0
   else:s.waiting=True
   s.inv()
  def svc(s):
   assert s.sp or s.st>s.sh;op=s.ord[s.sp]
   if op==0:s.si=s.fifo[s.sh%N];assert s.si in s.held and s.state[s.si]==2;s.sg=s.gen[s.si];s.mb=3;s.rep=0
   elif op<4:assert s.rep==op-1;s.rep=op;s.mb=0 if op==2 else s.mb
   elif op==4:assert s.rep==3 and s.mb==0 and s.fifo[s.sh%N]==s.si;s.fifo[s.sh%N]=None;s.sh+=1
   elif op==5:assert s.rt-s.rp<N
   elif op==6:s.ring[s.rt%N]=(s.si,s.sg)
   elif op==7:s.rt+=1;s.held.discard(s.si)
   elif op==8:s.gw+=1
   else:s.dispatch();s.done+=1
   s.sp=(s.sp+1)%10;s.inv()
  def comp(s,i=None):
   if s.cp:s.st+=1;s.cp=0;s.ci=None
   else:
    cand=[j for j in s.held if s.state[j]==1];s.ci=cand[0]if i is None else i
    assert s.ci in cand and s.st-s.sh<N and s.fifo[s.st%N]is None
    s.state[s.ci]=2;s.fifo[s.st%N]=s.ci;s.cp=1
   s.inv()
  def arrive(s):s.demand+=1;s.gw+=1;s.dispatch();s.inv()
 def _vhr(m):
  for _ in range(N):m.arrive()
  while len(m.grants)<N:m.adm()
  assert m.cnt==0 and len(m.held)==N
 def full(old=0,chk=1):
  m=M(old,chk);_vhr(m)
  for i in list(m.grants):m.comp(i);m.comp()
  assert m.st-m.sh==N and None not in m.fifo;m.arrive();return m
 m0=full();first=m0.grants[0];seen={m0.key()};_vhj=[m0];states=trans=_vhe=lag=wst=imm=0
 while _vhj:
  m=_vhj.pop();states+=1;lag=max(lag,m.rh-m.rp);wst+=m.waiting;imm=max(imm,m.imm)
  if m.grants.count(first)==2 and not m.cp and first in[m.fifo[k%N]for k in range(m.sh,m.st)]:_vhe+=1;continue
  _vfp=(["A"]if not m.waiting and len(m.grants)<N+2 else[])+(["S"]if(m.sp or m.st>m.sh)and m.done<2 else[])+(["C"]if m.cp or any(m.state[i]==1 for i in m.held)else[])
  for a in _vfp:
   n=deepcopy(m);trans+=1
   if a=="A":n.adm()
   elif a=="S":n.svc()
   else:n.comp()
   if n.key()not in seen:seen.add(n.key());_vhj.append(n)
 assert _vhe>0 and states>100 and lag>=1 and wst>0 and imm>0
 rng=rn.Random(seed^0x5107)
 for trial in range(200):
  m=M()
  for _ in range(200):
   _vfp=(["A"]*3 if not m.waiting else[])+(["S"]*2 if m.sp or m.st>m.sh else[])+(["D"]if m.demand<3 else[])+(["C"]if m.cp or any(m.state[i]==1 for i in m.held)else[])
   a=rng.choice(_vfp)
   if a=="A":m.adm()
   elif a=="S":m.svc()
   elif a=="D":m.arrive()
   else:m.comp(rng.choice([i for i in m.held if m.state[i]==1])if not m.cp else None)
  for _ in range(500):
   if m.sp or m.st>m.sh:m.svc()
   elif m.cp or any(m.state[i]==1 for i in m.held):m.comp()
   elif(m.demand or m.rt>m.rh or m.rp<m.rh)and not m.waiting:m.adm()
   else:break
  assert not m.held and m.rt==m.rh==m.rp and m.cnt==N and m.st==m.sh
 m=full(old=1,chk=0)
 for _ in range(7):m.svc()
 assert m.st-m.sh==N and m.fifo[m.sh%N]==m.grants[0]
 while len(m.grants)<N+1:m.adm()
 assert m.grants[-1]==m.grants[0]
 try:m.comp(m.grants[0]);_vfz=False
 except AssertionError:_vfz=True
 assert _vfz
 head,cnt,nxt=0,1,[4,0,4,4];i=head;nxt[1]=head;head=1;cnt+=1;head=nxt[i];cnt-=1
 F=[];h=head
 while h!=4:F.append(h);h=nxt[h]
 assert cnt!=len(F)or 1 not in F
 return{"scs":N,"ret":4112,"ha_":64,"all":512,
 "zvo":states,"zvl":trans,"zvw":_vhe,"zvv":lag,
 "zvt":200,"zvaf":40000,"wst":wst,"zvg":imm,"zvd":True,"zvf":True}
def flag_sequence_checks(seed,_vaj,_vai):
 p=_vaj;rng=rn.Random(seed^0xF1A6);M64=(1<<64)-1
 def limbs(x):
  return[(x>>(64*i))&M64 for i in range(6)]
 def _vaq(a,b):
  carry,out=0,[]
  for i in range(6):
   t=a[i]+b[i]+carry;out.append(t&M64);carry=t>>64
  return out,carry
 def _vbm(a,b):
  borrow,out=0,[]
  for i in range(6):
   t=a[i]-b[i]-borrow;out.append(t&M64);borrow=1 if t<0 else 0
  return out,borrow
 def _vav(v):
  return sum(v[i]<<(64*i)for i in range(6))
 pl=limbs(p);cases=[0,1,2,p-2,p-1]+[rng.randrange(p)for _ in range(2000)]
 for a in cases:
  for b in(0,1,p-1,a,rng.randrange(p)):
   t,borrow=_vbm(limbs(a),limbs(b));u,carry=_vaq(t,pl);assert carry==borrow,(a,b);out=_vav(u)if carry else _vav(t);assert out==(a-b)%p and out<p;s_,_=_vaq(limbs(a),limbs(b));t2,_vjo=_vbm(s_,pl)
   _vdr=_vav(s_)if _vjo else _vav(t2);assert _vdr==(a+b)%p and _vdr<p
  bx=_vai*a%p;s_,_=_vaq(limbs(a),limbs(bx));t,borrow=_vbm(pl,s_);u,carry=_vaq(t,pl);assert carry==borrow,a;out=_vav(u)if carry else _vav(t)
  if a==0:
   assert out==p
  else:
   assert out==_vai*_vai%p*a%p and out<p
  S=sum((_vai*((a>>off)&((1<<w)-1))*(1<<off))%p for w,off in zip([48]*7+[45],[48*i for i in range(8)]));q0=((((S>>368)+1)<<368)-1)//p;d,borrow=_vbm(limbs(S),limbs(q0*p));u,carry=_vaq(d,pl)
  assert carry==borrow,a;out=_vav(u)if carry else _vav(d);assert out==bx and out<p;assert q0<=8 and(S>>368)<=53256
 return{"fla":len(cases)}
def bsim(seed):
 NH=14400;m=6*NH;M=12;cp=720;tr=4000;rng=rn.Random(seed^0xB10C);db=[rng.randrange(m)for _ in range(M)];dg=[rng.randrange(m)for _ in range(M)];D=len({(u+v)%NH for u in db for v in dg});stp=[]
 for _ in range(tr):
  k=rng.randrange(m);st=[set(),set()];L,T=0,None
  for blk in range(cp//M):
   mid=rng.randrange(m);side=blk%2
   for dj in(db if side==0 else dg):
    L+=1;c=(mid+dj)%NH if side==0 else(k-mid-dj)%NH
    if c in st[1-side]:T=L;break
    st[side].add(c)
   if T is not None:break
  stp.append(T if T is not None else cp+1)
 rw=[]
 for L in(120,240,360,480,720):
  Bs=L//(2*M);mu=Bs*Bs*D/NH;md=1-mt.exp(-mu);em=sum(t<=L for t in stp)/tr;sig=mt.sqrt(md*(1-md)/tr);assert abs(em-md)<=5*sig+0.005,(L,em,md)
  rw.append({"L":L,"empirical":round(em,4),"model":round(md,4),"z":round((em-md)/sig,2)})
 _vhc=rw[1]["empirical"];al={c:1-mt.exp(-c*240*240/NH)for c in(0.25,5/12,0.5)};assert abs(_vhc-al[0.25])<abs(_vhc-al[5/12]);assert abs(_vhc-al[0.25])<abs(_vhc-al[0.5])
 ms=sum(min(t,cp)for t in stp)/tr;mm=mt.sqrt(mt.pi*NH*M*M/D)*mt.erf(3);sm=mt.sqrt(sum((min(t,cp)-ms)**2 for t in stp)/tr)/mt.sqrt(tr);assert abs(ms-mm)<=5*sm+2.0,(ms,mm)
 return{"N_H":NH,"M":M,"cap":cp,"trials":tr,"sum":D,"rows":rw,"mea":round(ms,2),"mod":round(mm,2)}
KSHA={'fp_mont.c': 'fU~KGSNijDDez*;9l@K`nJlVIo16ci&~S0}s9r|Q', 'fr_mont.c': 'h=CbI@QX3WpEStnJm=U(ob4W5zLtNbU84Gmr7L_x'}
VSHA={'verify_fp.py': 'KSm9iw<Uah!`Js3vB49m', 'verify_fr.py': 'VkIIt&{SHO>bm$zP`)q8'}
KSRC={"fp_mont.c":'typedef unsigned long u64;\ntypedef unsigned __int128 u128;\ntypedef struct { u64 v[6]; } fe;\nstatic const u64 P[6] = {0xb9feffffffffaaabULL,0x1eabfffeb153ffffULL,0x6730d2a0f6b0f624ULL,0x64774b84f38512bfULL,0x4b1ba7b6434bacd7ULL,0x1a0111ea397fe69aULL};\nstatic const u64 PINV = 0x89f3fffcfffcfffdULL;\nvoid fe_montmul(fe *r, const fe *a, const fe *b){\n u64 t[7] = {0,0,0,0,0,0,0};\n for(int i=0;i<6;i++){\n u128 carry=0;\n for(int j=0;j<6;j++){\n u128 cur=(u128)t[j]+(u128)a->v[j]*b->v[i]+carry;\n t[j]=(u64)cur; carry=cur>>64;\n }\n u128 cur=(u128)t[6]+carry; t[6]=(u64)cur;\n u64 m=t[0]*PINV;\n carry=0;\n for(int j=0;j<6;j++){\n u128 c=(u128)t[j]+(u128)m*P[j]+carry;\n t[j]=(u64)c; carry=c>>64;\n }\n cur=(u128)t[6]+carry; t[6]=(u64)cur;\n for(int j=0;j<6;j++) t[j]=t[j+1];\n t[6]=0;\n }\n u64 s[6]; u64 bor=0;\n for(int j=0;j<6;j++){\n u128 d=(u128)t[j]-P[j]-bor;\n s[j]=(u64)d; bor=(u64)(d>>127);\n }\n u64 sel=bor^1ULL;\n for(int j=0;j<6;j++) r->v[j]=sel?s[j]:t[j];\n}\n',"fr_mont.c":'typedef unsigned long u64;\ntypedef unsigned __int128 u128;\ntypedef struct { u64 v[4]; } fr;\nstatic const u64 R_[4] = {0xffffffff00000001ULL,0x53bda402fffe5bfeULL,0x3339d80809a1d805ULL,0x73eda753299d7d48ULL};\nstatic const u64 RINV = 0xfffffffeffffffffULL;\nvoid fr_montmul(fr *out, const fr *a, const fr *b){\n u64 t[5] = {0,0,0,0,0};\n for(int i=0;i<4;i++){\n u128 carry=0;\n for(int j=0;j<4;j++){\n u128 cur=(u128)t[j]+(u128)a->v[j]*b->v[i]+carry;\n t[j]=(u64)cur; carry=cur>>64;\n }\n u128 cur=(u128)t[4]+carry; t[4]=(u64)cur;\n u64 m=t[0]*RINV;\n carry=0;\n for(int j=0;j<4;j++){\n u128 c=(u128)t[j]+(u128)m*R_[j]+carry;\n t[j]=(u64)c; carry=c>>64;\n }\n cur=(u128)t[4]+carry; t[4]=(u64)cur;\n for(int j=0;j<4;j++) t[j]=t[j+1];\n t[4]=0;\n }\n u64 s[4]; u64 bor=0;\n for(int j=0;j<4;j++){\n u128 d=(u128)t[j]-R_[j]-bor;\n s[j]=(u64)d; bor=(u64)(d>>127);\n }\n u64 sel=bor^1ULL;\n for(int j=0;j<4;j++) out->v[j]=sel?s[j]:t[j];\n}\n'}
def _vdp(n):
 S=[2,3,5,7,11,13,17,19,23,29,31,37]
 if n<2 or any(n%p==0 for p in S):return n in S
 d=n-1;s=0
 while d%2==0:s+=1;d//=2
 def ok(a):
  x=pow(a,d,n)
  return x in(1,n-1)or any((x:=x*x%n)==n-1 for _ in range(s-1))
 return all(ok(a)for a in(S if n<1<<64 else S+[41,43,47,53,59,61,67,71,73,79,83,89,97]))
def fchk(RO):
 fc={2:32,3:1,11:1,19:1,10177:1,125527:1,859267:1,906349:2,2508409:1,2529403:1,52437899:1,254760293:2};pr=1
 for p,e in fc.items():assert _vdp(p),p;pr*=p**e
 assert pr==RO-1;dv={1}
 for p,e in fc.items():
  dv={d*p**k for d in dv for k in range(e+1)if d*p**k<=1<<31}
 lo=sorted(d for d in dv if d<=1<<20);assert lo[-1]==1<<20 and lo[-2]==1004216
 def dn(n):return max((d for d in dv if 1<<20<=d<=min(n,1<<31)and d%3),default=None)if n>=1<<20 else None
 assert dn(1<<20)==1<<20 and dn(3<<19)==1546904 and dn(3<<19)!=3<<19 and dn(11<<20)==11<<20
 assert dn(1<<31)==1<<31 and dn((1<<31)+5)==1<<31 and dn((1<<20)-1) is None
 assert all(dn(n)%3 and (RO-1)//dn(n)%6==0 and dn(n)<=min(n,1<<31)for n in(1<<20,3<<19,3<<20,11<<20,1<<25,1<<31,1<<40))
 assert all(dn(n)==n for n in dv if 1<<20<=n<=1<<31 and n%3 and n%11==0)
 d=1<<20;m=(RO-1)//d;assert d*m==RO-1 and m%6==0
 for z in range(2,8):assert all(pow(z,(RO-1)//p,RO)!=1 for p in fc)==(z==7),z
 a=pow(7,d,RO);assert pow(a,m,RO)==1;assert pow(a,m//2,RO)==RO-1;lm=pow(7,(RO-1)//3,RO);assert pow(a,m//3,RO)==lm;beta=pow(7,m,RO);assert pow(beta,d,RO)==1 and pow(beta,d//2,RO)!=1
 return{"max":lo[-1],"dn3":dn(3<<19),"lom":L(m),"zvba":L(m/6)}
def ftp():
 d=1<<13;t=(1<<27)//(6*d);t+=t%2==0
 while not(_vdp(6*d*t+1)and _vdp(24*d*t+5)):t+=2
 return 6*d*t+1,24*d*t+5,d
def notify_check(seed):
 rng=rn.Random(seed^0x4e4f5449);M=(1<<64)-1;sc=[];mk=0
 for _ in range(300):
  c=rng.randrange(1<<63);k=rng.choice([0,1,2,3,17,1000,1000000]);mk=max(mk,k)
  assert(((c+k)&M)-c&M)==k
 sc.append("async");assert(((M-1+5)&M)-(M-1)&M)==5;sc.append("wrap-")
 import itertools as it
 def sim(o):
  c=s=cl=res=g=0;act=1;wait=0
  for st in o:
   if st==0:g=c
   elif st==1:
    if act and c!=s:res+=1;s=c;act=0
   elif st==2:
    if act:cl=1
   elif st==3:
    if act and c==g:act=0;wait=1
   elif st==4:
    if act:
     if cl:cl,res,s=0,res+1,c
     act=0
   elif st==5:c=(c+1)&M
   elif cl:cl,res,s,wait,act=0,res+1,c,0,0
  return res,cl,c,s,wait
 ni=0
 for pos in it.combinations(range(7),2):
  o=[];w=u=0
  for i in range(7):
   if i in pos:o.append(5+u);u+=1
   else:o.append(w);w+=1
  res,cl,c,s,wait=sim(o);ni+=1;assert res<=1,o
  if cl:assert wait and res==0,o;res,s=1,c
  if c!=s:assert res==1 and not cl,o
  assert res==(1 if 5 in o else 0)or cl==0,o
 sc.append("inter")
 def pk(r,i):assert 0<=r<64 and 0<=i<2**32;return(1<<63)|(r<<57)|i
 def up(w):assert w>>63==1 and(w>>32)&((1<<25)-1)==0;return(w>>57)&63,w&0xFFFFFFFF
 assert all(up(pk(r,i))==(r,i)for r in(0,1,63)for i in(0,1,2**32-1));sc.append("packe")
 cap=256;rings={h:[0,0,[[0,None]for _ in range(cap)]]for h in range(4)};qd=set();re={};w7={}
 for i in range(800):
  h=i%4;cw=pk(i%17,i);rid,idx=up(cw);assert idx==i;cw=0;assert i not in qd;qd.add(i);w7[i]=rid|(2<<6)
  r=rings[h];slot=r[0];r[0]+=1;assert r[0]-r[1]<=cap;r[2][slot%cap][1]=i
 mo=len(qd);assert mo==800>256
 for h in range(4):
  r=rings[h]
  for slot in range(r[0]-1,-1,-1):r[2][slot%cap][0]=slot+1
 res=0
 for h in range(4):
  r=rings[h]
  while r[1]!=r[0]:
   seq,i=r[2][r[1]%cap];assert seq==r[1]+1;r[2][r[1]%cap][0]=r[1]+cap;r[1]+=1
   assert(w7[i]&63)==i%17;w7[i]&=63;qd.discard(i);re[i]=h;res+=1
 assert not qd and res==800 and all(re[i]==i%4 for i in range(800));sc.append("casca")
 hole=[[0,"A"],[2,"B"]];assert hole[0][0]!=1;hole[0][0]=1;assert hole[0]==[1,"A"];sc.append("ready")
 tf=False;_vkv=0;seen=set();tr=[];cw=pk(3,7);waiting={"prod"};_vkv=1;tf=True
 assert cw==pk(3,7)and waiting=={"prod"};waiting.discard("prod")
 if tf and"prod"not in seen:seen.add("prod");tr.append("prod")
 assert tr==["prod"]
 def rtc(t):
  if tf and t not in seen:seen.add(t);tr.append(t);return"term"
  return"waiting"
 assert rtc("late")=="term";sc.append("term-")
 
 
 
 
 class Pu:
  def __init__(s,n):s.n=n;s.st=0;s.idx=None
 class Hx:
  def __init__(s):
   s.tail=s.head=s.ready=s.co=s.fn=0;s.sl={};s.mon=s.src=None;s.ev=False
   s.ch={};s.it=[];s.ps={}
  def st_(s,g,p,k):
   if s.mon==g and not s.ev:s.ev=True;s.src=(p,k)
  def pu(s,p):
   if p.st==0:p.idx=s.tail;s.tail+=1;s.sl[p.idx]=[p.idx,None];s.st_('tail',p.n,'tail')
   elif p.st==1:s.sl[p.idx][1]=p.n;s.st_(('s',p.idx%64),p.n,'ptr')
   elif p.st==2:s.ready+=1;s.st_('r',p.n,'ready')
   else:s.sl[p.idx][0]=p.idx+1;s.st_(('s',p.idx%64),p.n,'seq')
   p.st+=1;assert s.tail-s.head<=13
  def chg(s,k,wk,st):
   d=s.co-st;s.ch[wk[0]]=s.ch.get(wk[0],0)+d;s.it.append((k,wk,d));return d
  def hm(s):
   exp=1
   while True:
    st=s.co;gt=s.tail;s.co+=1;yield'g'
    if gt==s.head:
     s.co+=2;s.mon='r';diff=s.ready-s.head;s.co+=1;yield'i'
     assert diff>=0;s.co+=2;yield'i'
     if diff:
      s.mon=None;s.co+=2;yield's'
      cd=[p.n for p in sorted(s.ps.values(),key=lambda p:1<<60 if p.idx is None else p.idx)if p.idx is not None and p.idx>=s.head and p.st>2]
      assert cd and s.chg('stale',(cd[0],'ready'),st)==8;continue
     s.co+=1
     while not s.ev:
      if s.head==s.tail and all(p.st==4 for p in s.ps.values()):
       s.fn=s.co-st;yield'fn';return
      yield'B'
     wk=s.src;s.ev=False;s.src=None;yield'w'
     assert s.chg('idle',wk,st)==7;continue
    s.co+=5;yield'd'
    s.mon=('s',s.head%64);seq=s.sl[s.head][0];s.co+=1;yield'd'
    s.co+=2;yield'd'
    while seq!=exp:
     st=s.co;s.co+=1
     while not s.ev:yield'H'
     wk=s.src;s.ev=False;s.src=None;yield'w'
     s.mon=('s',s.head%64);seq=s.sl[s.head][0];s.co+=3;yield'h'
     assert s.chg('hole',wk,st)==4
    s.mon=None;s.sl[s.head][0]=s.head+64;s.head+=1;exp+=1;s.co+=14;yield'r'
 def sx(nm,ac):
  h=Hx();ps={n:Pu(n)for n in nm};h.ps=ps;g=h.hm();tag=[None]
  def un():
   if tag[0]=='fn':return
   while True:
    tag[0]=next(g)
    if tag[0]=='fn' or(tag[0]in('B','H')and not h.ev):break
  for a in ac:
   if a=='b':un()
   elif a=='f':un();assert tag[0]=='fn',(tag,h.it)
   elif isinstance(a,int):
    for _ in range(a):tag[0]=next(g)
   elif a[0]=='p':h.pu(ps[a[1]])
   elif a[0]=='P':
    while ps[a[1]].st<4:h.pu(ps[a[1]])
   else:assert h.src==a[1],(h.src,a)
  un();assert tag[0]=='fn'and all(p.st==4 for p in ps.values())and h.head==h.tail==len(nm)
  assert max(h.ch.values(),default=0)<=20 and h.fn==7
  assert h.co==23*len(nm)+sum(h.ch.values())+h.fn;return h
 
 _cs=[('rp','AB',['b','pA','pA','pA',3,'pB','pB','pB','pA','b','pB','f'],{'A':7,'B':8}),
 ('rs','AB',[1,'pA','pA','pA',1,'pB','pB','pB','b','pA','PB','f'],{'A':12,'B':4}),
 ('rh','ABC',['b','pA','pB','pB','pB',3,'pC','pC','pC','b','pA','b','pA','pA','PC','PB','f'],{'A':8,'B':7,'C':4}),
 ('rq','A',['pA','b','pA',1,'pA','pA','f'],{'A':11}),
 ('rd','AB',['b','pA','pA','pA',3,'pB','pB','pB','pA',8,'pB','f'],{'A':7,'B':11}),
 ('rt','ZA',['pZ','b','pZ',1,'pZ','pZ',6,1,'pA','pA','pA','b','pA','f'],{'Z':11,'A':16}),
 ('ru','ZA',['pZ','b','pZ',1,'pZ','pZ',6,1,'pA','pA','pA',8,'pA','f'],{'Z':11,'A':19}),
 ('rc','ABC',['b','pA','pA','pA',3,'pB','pB','pB','pC','pC','pC',('x',('B','ready')),2,'pA',('x',('B','ready')),'b','pB','PC','f'],{'A':7,'B':8})]
 _mx=0
 for _l,_n,_a,_w in _cs:
  _h=sx(_n,_a);assert _h.ch==_w,(_l,_h.ch,_h.it)
  _mx=max(_mx,max(_h.ch.values()));sc.append(_l)
 assert _mx==19
 _h=Hx();_h.mon='r';_h.st_('tail','A','tail');_h.st_('term','A','term')
 assert not _h.ev and _h.src is None;sc.append("neigh")
 return{"ibw":2,"tf":0,"mc":mk,"cd":[0,2],
 "rm":"mpsc64","mrm":mo,"ilv":ni,
 "sent":800,"rec":800,"resumes":res,"ep":800,"register":39,
 "dispatch":68,"dip":311,"mx":_mx,"scenarios":sc}
def kchk(seed,_vaj,RO,hr):
 import hashlib,os,shutil,subprocess,sys,tempfile,time,base64 as _b
 res=dict(vhash=[],hash=[],exact=[],trans=[],emb=sorted(KSRC));_t0=globals().get('_T0')or time.time()
 for vn,vh in VSHA.items():
  vp=os.path.join(hr,vn)
  if os.path.exists(vp):assert _b.b85encode(hashlib.sha256(open(vp,'rb').read()).digest()).decode()[:20]==vh,vn;res['vhash'].append(vn)
 rng=rn.Random(seed^0xCE11);sp=[("fp_mont.c","fe",6,_vaj,384),("fr_mont.c","fr",4,RO,256)];M64=(1<<64)-1
 def tr(a,b,nl,md):
  ml=[(md>>(64*i))&M64 for i in range(nl)];_vlf=(-pow(md,-1,1<<64))&M64
  al=[(a>>(64*i))&M64 for i in range(nl)];bl=[(b>>(64*i))&M64 for i in range(nl)];t=[0]*(nl+1)
  for i in range(nl):
   carry=0
   for j in range(nl):
    cur=t[j]+al[j]*bl[i]+carry;t[j]=cur&M64;carry=cur>>64
   t[nl]=(t[nl]+carry)&M64;m=t[0]*_vlf&M64;carry=0
   for j in range(nl):
    cur=t[j]+m*ml[j]+carry;t[j]=cur&M64;carry=cur>>64
   t[nl]=(t[nl]+carry)&M64;t=t[1:]+[0]
  pre=sum(t[j]<<(64*j)for j in range(nl));assert pre<2*md
  s=[];bor=0
  for j in range(nl):
   dd=t[j]-ml[j]-bor;s.append(dd&M64);bor=1 if dd<0 else 0
  return sum((t[j]if bor else s[j])<<(64*j)for j in range(nl)),pre
 for fn,ty,nl,md2,rb in sp:
  src=KSRC[fn];assert _b.b85encode(hashlib.sha256(src.encode()).digest()).decode()==KSHA[fn],fn
  path=os.path.join(hr,fn)
  if os.path.exists(path):assert _b.b85encode(hashlib.sha256(open(path,"rb").read()).digest()).decode()==KSHA[fn],fn
  res["hash"].append(fn)
  cs=[(a,b)for a in(0,1,2,md2-2,md2-1)for b in(0,1,2,md2-2,md2-1)]
  cs+=[(rng.randrange(md2),rng.randrange(md2))for _ in range(2000)]
  cs+=[(md2-1-rng.randrange(1<<42),md2-1-rng.randrange(1<<42))for _ in range(500)]
  ri=pow(1<<rb,-1,md2)
  for a,b in cs:
   out,pre=tr(a,b,nl,md2);assert out==a*b*ri%md2 and out<md2 and pre%md2==out
  res["trans"].append(fn);seen=set()
  for nm in("cc","gcc","clang"):
   if time.time()-_t0>7:break
   cc=shutil.which(nm)
   if not cc or os.path.realpath(cc)in seen:continue
   seen.add(os.path.realpath(cc));ph=0
   try:
    with tempfile.TemporaryDirectory()as td:
     cp=os.path.join(td,fn);open(cp,"w").write(src)
     hn=(f'#include <stdio.h>\n#include "{cp}"\nint main(void){{{ty} a,b,o,e;'
      f'for(;;){{for(int i=0;i<{nl};i++)if(scanf("%lx",&a.v[i])!=1)return 0;'
      f'for(int i=0;i<{nl};i++)scanf("%lx",&b.v[i]);for(int i=0;i<{nl};i++)scanf("%lx",&e.v[i]);'
      f'{ty}_montmul(&o,&a,&b);for(int i=0;i<{nl};i++)if(o.v[i]!=e.v[i])return 3;}}}}')
     hp=os.path.join(td,"harn.c");ex=os.path.join(td,"harn");open(hp,"w").write(hn)
     subprocess.run([cc,"-O2","-o",ex,hp],check=1,capture_output=1,timeout=max(.5,min(3,10-(time.time()-_t0))));ph=1
     ip="\n".join(" ".join(f"{(x>>(64*i))&M64:x}"for x in(a,b,a*b*ri%md2)for i in range(nl))for a,b in cs)
     subprocess.run([ex],input=ip.encode(),check=1,capture_output=1,timeout=max(.5,min(2,10-(time.time()-_t0))))
   except subprocess.CalledProcessError as e:
    if ph and e.returncode==3:raise
    continue
   except Exception:
    continue
   res["exact"].append(fn);break
 res["mode"]="exact-C+trans"if len(res["exact"])==2 else"exact-C(partial)+trans"if res["exact"]else"trans"
 return res
def beta_checks(seed,_vaj,_vai):
 p=_vaj;assert pow(_vai,3,p)==1 and _vai!=1;widths=[48]*7+[45];offsets=[48*i for i in range(8)];rng=rn.Random(seed^0xBE7A);cases=[0,1,2,p-2,p-1]+[rng.randrange(p)for _ in range(2000)]
 for x in cases:
  S=sum((_vai*((x>>off)&((1<<w)-1))*(1<<off))%p for w,off in zip(widths,offsets));assert S<8*p and S%p==_vai*x%p;q0=((((S>>368)+1)<<368)-1)//p;out=S-q0*p
  if out<0:
   out+=p
  assert out==_vai*x%p and out<p;bx=_vai*x%p;s=x+bx;t=(p-s)%(1<<384);_vdr=(t+p)%(1<<384)if s>p else t
  if x==0:
   assert _vdr==p and min(x,bx,_vdr)==0
  else:
   assert _vdr==_vai*_vai%p*x%p and _vdr<p
 return{"bet":len(cases)}
_vjl=(0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB,0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1)
def comb_construction_check(seed,_vaj):
 p=_vaj;rng=rn.Random(seed^0xC04B)
 def _vdy(P,Q):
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
    out=_vdy(out,P)
   P=_vdy(P,P);k>>=1
  return out
 _vgj=rng.randrange(2,1<<40);S=mul(_vgj,_vjl);assert S[1]%p!=0;triples=[(0,1,0),(S[0],S[1],1)];xx,yy=S;a_=3*xx*xx%p;yy2=yy*yy%p;s_=4*xx*yy2%p;X=(a_*a_-2*s_)%p;Y=(a_*(s_-X)-8*yy2*yy2)%p;Z=2*yy%p
 assert(X*pow(Z,-2,p)%p,Y*pow(Z,-3,p)%p)==mul(2,S);triples.append((X,Y,Z))
 for _x in range(3,66):
  _vjd=Z*Z%p;u2=S[0]*_vjd%p;s2=S[1]*Z%p*_vjd%p;h=(u2-X)%p;hh=h*h%p;i_=4*hh%p;j_=h*i_%p;rr=2*(s2-Y)%p;v=X*i_%p;X,Y,Z=((rr*rr-j_-2*v)%p,(rr*(v-(rr*rr-j_-2*v)%p)-2*Y*j_)%p,((Z+h)**2-_vjd-hh)%p);triples.append((X,Y,Z))
 assert all(t[2]!=0 for t in triples[1:]);zs=[t[2]if t[2]else 1 for t in triples];_vke,acc=[],1
 for z in zs:
  acc=acc*z%p;_vke.append(acc)
 assert acc!=0;inv=pow(acc,p-2,p);_vfk=[0]*len(zs)
 for i in range(len(zs)-1,-1,-1):
  _vfk[i]=inv*(_vke[i-1]if i else 1)%p;inv=inv*zs[i]%p
 for x in range(1,66):
  X,Y,Z=triples[x];zi2=_vfk[x]*_vfk[x]%p;affine=(X*zi2%p,Y*zi2%p*_vfk[x]%p);assert affine==mul(x,S),x
 _vjx=[rng.randrange(1,p)for _ in range(50)];_vjx[7]=0;batch=[d if d else 1 for d in _vjx];prod=1
 for d in batch:
  prod=prod*d%p
 assert prod!=0;return{"cos":65}
def pr(r):
 import collections as C;fc=C.Counter();n=r-1;p=2
 while p*p<=n:
  while n%p==0:fc[p]+=1;n//=p
  p+=1 if p==2 else 2
 if n>1:fc[n]+=1
 return next(z for z in range(2,1000)if all(pow(z,(r-1)//q,r)!=1 for q in fc))
def cr(r,Q,d,g,T,A_d,zeta):
 m=(r-1)//d;a=pow(zeta,d,r);B=mt.isqrt(m)+1;baby={};delta=1
 for j in range(B):baby.setdefault(pow(g,delta,Q),j);delta=delta*a%r
 _viu=pow(a,-B,r);delta=1;k0=None
 for t in range(m//B+2):
  pt=pow(A_d,delta,Q)
  if pt in baby:k0=(baby[pt]+B*t)%m;break
  delta=delta*_viu%r
 assert k0 is not None;return k0,s2(r,Q,d,g,T,zeta,k0)
def s2(r,Q,d,g,T,zeta,k0,all=0):
 m=(r-1)//d;beta=pow(zeta,m,r);B,_T=_bd(d);baby={};delta=pow(zeta,k0,r)
 for j in range(B):baby.setdefault(pow(g,delta,Q),j);delta=delta*beta%r
 assert len(baby)==B;_viu=pow(beta,-B,r);delta=1;bad=set();hits=[]
 for t in range(_T):
  pt=pow(T,delta,Q)
  if pt in baby:
   sp=pow(zeta,k0,r)*pow(beta,(baby[pt]+B*t)%d,r)%r
   if all:hits.append((baby[pt],t,sp))
   elif sp not in bad and pow(g,sp,Q)==T:return sp
   bad.add(sp)
  delta=delta*_viu%r
 return hits if all else None
def toy_check(seed,_pp,_up):
 r,Q,d=ftp();m=(r-1)//d;assert m%6==0;zeta=pr(r);g=next(pow(h,4,Q)for h in range(2,100)if pow(h,4,Q)!=1);assert pow(g,r,Q)==1;rng=rn.Random(seed^0xC0FFEE);tr=0
 for s in[rng.randrange(1,r)for _ in range(12)]+[1,r-1]:
  T=pow(g,s,Q);A_d=pow(g,pow(s,d,r),Q);k0,sr=cr(r,Q,d,g,T,A_d,zeta);assert sr==s and pow(g,sr,Q)==T;tr+=1
 br=pow(zeta,m,r);eg=0
 for s in[br,pow(br,2,r),pow(br,12345,r)]:
  assert pow(s,d,r)==1 and s!=1;T=pow(g,s,Q);A_d=pow(g,pow(s,d,r),Q);assert A_d==g and A_d!=1;sr=s2(r,Q,d,g,T,zeta,0);assert sr==s and pow(g,sr,Q)==T;eg+=1
 B2,T2=_bd(d)
 for k2 in(0,1,B2-1,B2,d-1):
  s=pow(zeta,12345,r)*pow(br,k2,r)%r;T=pow(g,s,Q);assert s2(r,Q,d,g,T,zeta,12345)==s;eg+=1
 assert B2*T2-d==89;S=lambda T,k,a=0:s2(r,Q,d,g,T,zeta,k,a)
 for k2 in(0,88,89,d-1):
  s=pow(zeta,999,r)*pow(br,k2,r)%r;T=pow(g,s,Q);h=S(T,999,1);assert len(h)==1+(k2<89)and all(x[2]==s and pow(g,x[2],Q)==T for x in h)and[x[1]for x in h]==sorted(x[1]for x in h);assert S(T,999)==s;assert all(S(T,(999+i*m//6)%m,1)==[]for i in range(1,6))
 assert pow(g,0,Q)==1 and pow(g,pow(0,d,r),Q)==1;eg+=1;NH=m//6;M=64;db=[rng.randrange(m)for _ in range(M)];dg=[rng.randrange(m)for _ in range(M)];cc2=0
 def mid(side,blk):return rn.Random(seed^0x4D4944^(side<<40)^blk).randrange(m)
 for _ in range(6):
  k=rng.randrange(r-1);s=pow(zeta,k,r);T=pow(g,s,Q);baby={};fd=None
  for blk in range(400):
   side=blk%2;mb=mid(side,blk//2);dls=db if side==0 else dg
   for j,dj in enumerate(dls):
    li=side|((blk//2)<<1)|(j<<99);c=(mb+dj)%NH if side==0 else(k-mb-dj)%NH;ot=baby.get(1-side,{})
    if c in ot:fd=(ot[c],li);break
    baby.setdefault(side,{})[c]=li
   if fd:break
  assert fd is not None;hm=rng.randrange(1<<63);tg=rng.randrange(1<<32)
  py=lambda li:1|(li<<1)|(hm<<120)|(tg<<183);wd=[0]*6;mk=0
  for part,li in enumerate(fd):
   for ty,src,dest in((3,7,hm),(5,hm,(1<<63)-1)):
    u=_up(_pp(dest,src,ty,part,tg,py(li)));assert u["type"]==ty and u["part"]==part and u["tag"]==tg and u["pay"]>>215==0;delta=(u["pay"]>>1)&((1<<119)-1);assert(u["pay"]>>120)&((1<<63)-1)==hm and u["pay"]>>183==tg
   wd[2*part]=delta&((1<<64)-1);wd[2*part+1]=delta>>64;mk|=1<<part
  dv2=[wd[0]|(wd[1]<<64),wd[2]|(wd[3]<<64)];assert mk==3 and dv2==list(fd)
  tm=[mid(li&1,(li>>1)&((1<<98)-1))+(db if li&1==0 else dg)[li>>99]for li in dv2]
  bs=sum(tm)%m;cd=[(bs+t*NH)%m for t in range(6)];assert k%m in cd;rc=[s2(r,Q,d,g,T,zeta,c)for c in cd];assert rc.count(s)==1 and rc.count(None)==5;cc2+=1
 return{"r_b":round(L(r),2),"d":d,"trials":tr,"edge":eg,"clh":cc2,"del":cc2,"s2":[B2,T2],"dup":4}
def alias_prefix_check(seed):
 import math as _m,random as _r
 def run(leaves):
  tab=[None]*8192;ev=[];tr=set()
  for lid,(side,key)in enumerate(leaves):
   pos=key&255;fp=(key>>8)&7
   while True:
    assert pos<8192;cur=tab[pos]
    if cur is None:tab[pos]=(lid,side,key);ev.append(("insert",lid,pos));break
    _vgf,_vkt,_vis=cur
    if _vkt!=side and((_vis>>8)&7)==fp:
     assert(lid,_vgf)not in tr;tr.add((lid,_vgf))
     if(_vis&2047)==(key&2047):
      if _vis==key:ev.append(("genuine",lid,_vgf));return ev,lid
      ev.append(("alias",lid,_vgf))
     else:ev.append(("zvaw",lid,_vgf))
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
 return{"zvr":11,"ful":16,"con":True,"trials":trials,"cas":cap,"alv":aliases,"alo":round(model,1),"ge_":gt,"rer":False}
def handoff_check(seed,pp,up):
 import random as _r;rng=_r.Random(seed^0x48414E44);home=rng.randrange(1<<63);gen=rng.randrange(1<<20);tag=rng.randrange(1<<32)
 stor=(rng.randrange(1<<97)<<1)|(rng.randrange(1<<20)<<99);cand=1|(rng.randrange(1<<97)<<1)|(rng.randrange(1<<20)<<99)
 def pay(lid):return 1|(lid<<1)|(home<<120)|(tag<<183)
 def fld(rec):
  u=up(rec);assert u["pay"]&1==1 and u["pay"]>>215==0;return u["part"],(u["pay"]>>1)&((1<<119)-1),(u["pay"]>>120)&((1<<63)-1),u["pay"]>>183,u["tag"]
 replies=[pp(home,gen,3,0,tag,pay(stor)),pp(home,gen,3,1,tag,pay(cand))];flags=0;held=None
 for rec in(replies[1],replies[0]):
  part,lid,hm,tg,ht=fld(rec);assert hm==home and tg==tag and ht==tag
  if part:assert lid==cand;flags|=64
  else:assert lid&1!=cand&1;held=lid;flags|=32
 assert flags==96 and held==stor;stops=[pp((1<<63)-1,home,5,0,tag,pay(held)),pp((1<<63)-1,home,5,1,tag,pay(cand))];win=None;mask=0;closed=False;fwd=[]
 def agg(rec):
  nonlocal win,mask,closed
  part,lid,hm,tg,_=fld(rec)
  if closed:return"closed"
  if win is None:win=(hm,tg)
  if(hm,tg)!=win or mask>>part&1:return"dup/losing"
  mask|=1<<part;fwd.append(rec);closed=mask==3;return"fwd"
 assert agg(stops[0])=="fwd"and agg(stops[0])=="dup/losing";lh=home^1;lose=[pp((1<<63)-1,lh,5,q,tag^1,1|((stor^2)<<1)|(lh<<120)|((tag^1)<<183))for q in(0,1)];assert agg(lose[1])=="dup/losing"and agg(stops[1])=="fwd"and closed
 assert agg(stops[1])=="closed"and agg(lose[0])=="closed"and fwd==stops;words=[0]*6;_veg=0;flag=False;latch=0
 def root(rec):
  nonlocal _veg,flag,latch
  part,lid,hm,tg,_=fld(rec)
  if flag:return"dup-stop"
  words[2*part]=lid&((1<<64)-1);words[2*part+1]=lid>>64;words[4]=hm;_veg|=1<<part;words[5]=tg|(_veg<<32)
  if _veg==3:flag=True;latch+=1;return"mask3"
  return"partial"
 assert root(fwd[1])=="partial"and not flag and latch==0;assert root(fwd[0])=="mask3"and flag and latch==1;assert root(stops[0])=="dup-stop"and latch==1;ds=words[0]|(words[1]<<64);dc=words[2]|(words[3]<<64)
 assert(ds,dc,words[4],words[5]&0xFFFFFFFF,words[5]>>32)==(stor,cand,home,tag,3);inputs={n:{"side":lid&1,"blk":(lid>>1)&((1<<98)-1),"off":lid>>99}for n,lid in(("stor",ds),("cand",dc))}
 assert inputs["stor"]["side"]!=inputs["cand"]["side"];return{"sto":119,"can":119,"pas":215,"rep":[1,0],"hos":flags,"agd":2,"dut":True,"los":True,"rok":_veg,"ros":6,"sth":latch,"sty":True,"inp":inputs}
def run_checks(seed,pp,up,r,D):
 slot_handoff_check(seed);return dict(zip('f toy b be fl co pack route kern sc notif al hand'.split(),[fchk(R),toy_check(seed,pp,up),bsim(seed),beta_checks(seed,P,B),flag_sequence_checks(seed,P,B),comb_construction_check(seed,P),r['packed_record_checks'](seed),r['routing_protocol_check'](seed),kchk(seed,P,R,D),score_check(R),notify_check(seed),alias_prefix_check(seed),handoff_check(seed,pp,up)]))
