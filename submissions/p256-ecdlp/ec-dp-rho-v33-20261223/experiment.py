import json,math,sys;M_MUL=109.0;S_SQR=64+31+7/3;FO=5*M_MUL+S_SQR;OVH=89.9375;IA=0.8;PERTURB=1.5
SPILL=0.0;MARGIN=6.0
PS=(FO+OVH+IA
+PERTURB+SPILL
+MARGIN)
PSO=PS-MARGIN;LSN=127.5000;GG=0.390531;CK=4.0;WB=0.0017;CL=126.469166;TL=-36
PD=4608+32+40*128+32+256;HI=36+10+18+14+22+6+16
def score(per_step):
  return CL+math.log2(per_step/1000.0)+WB
def live_c(seed):
  import random;rng=random.Random(seed^0x11FE);cases=0
  for arrival in range(-1,40):
    for _ in range(64):
      mask=rng.getrandbits(40)&(~0<<(arrival+1));mask&=(1<<40)-1
      if mask==0:
        continue
      link=(mask&-mask).bit_length()-1;assert link>arrival,(arrival,link);cases+=1
  assert ((1<<39)&-(1<<39)).bit_length()-1==39;assert 41<256 and 4*64==256
  flood_log2=math.log2((2**40-1)*128/1000.0);latency=40*1024
  batch_overshoot_log2=56+math.log2(PS/1000.0);latency_work_log2=40+math.log2(latency/1000.0)
  inflight_log2=54.3+math.log2(PD/1000.0);detection_log2=92+math.log2(PS/1000.0)
  assert flood_log2<47 and latency<2**16;assert batch_overshoot_log2<56 and latency_work_log2<46
  assert inflight_log2<58 and detection_log2<92
  assert max(flood_log2,batch_overshoot_log2,latency_work_log2,
       inflight_log2,detection_log2)<126.05-34
  stop_check_per_step=3.0/2**16;assert stop_check_per_step<5e-5;assert score(PS+stop_check_per_step) \
-score(PS)<1e-7
  return {"wait_graph_cases": cases, "flood_log2_equiv": round(flood_log2, 3),
      "batch_overshoot_log2_equiv": round(batch_overshoot_log2, 3),
      "detection_delay_log2_equiv": round(detection_log2, 3),
      "stop_check_per_step": stop_check_per_step}
def checks(seed):
  s_open=1.0-math.exp(-CK**2/2.0);e_min=math.sqrt(math.pi/2.0)*math.erf(CK/math.sqrt(2.0))
  cold_success=GG*s_open;cold_steps_log2=LSN+math.log2(GG*e_min)
  assert abs(s_open-0.99966454)<1e-8,s_open;assert abs(e_min-1.25323475)<1e-7,e_min
  assert cold_success>=0.39015,cold_success;assert abs(cold_steps_log2-CL)<1e-5,cold_steps_log2
  assert abs(FO-642.333333)<1e-6;assert abs(PS-740.570833)<1e-6,PS;assert abs(PSO-734.570833)<1e-6,PSO
  assert abs(score(PS)-126.037576)<1e-6;assert abs(score(PSO)-126.025840)<1e-6
  assert abs(score(776.7375)-126.106365)<1e-6;assert abs(score(808.7375)-126.164609)<1e-6
  assert HI==122 and HI<=128;assert PD==10048,PD;amortised_per_step_log2=math.log2(PD)+TL
  assert amortised_per_step_log2<-22.0;assert abs(score(PS+(6*160-FO))-126.552529)<1e-6
  assert abs(score(PS+11.666667)-126.060126)<1e-6;assert abs(score(PS+68.833333)-126.165798)<1e-6
  assert abs(score(PS+77.666667)-126.181458)<1e-6;assert abs(score(PS+125.666667)-126.263701)<1e-6
  assert abs(score(2*FO+98.2375)-126.938567)<1e-6;assert abs(score(FO+2*98.2375)-126.217279)<1e-6
  assert score(PS+999*PD/2**36)-score(PS)<1e-6;assert abs(1000*2**(126.05-CL-WB)-746.976)<0.01
  kern=kern_c(seed);ovh=ovh_c(seed);walk=walk_c(seed);succ=succ_c(seed);rout=rout_c(seed);prf=prf_c(seed)
  live=live_c(seed);coll=coll_c(seed);pre=pre_c(seed);ctr=ctr_c(seed);heur=heur_c(seed);gate=gate_c(seed)
  reg=reg_c(seed);deg=deg_c(seed);sc,so=score(PS),score(PSO);assert 126.03<sc<126.05,sc;assert so<sc
  for h in (0,(1<<128)-1,(1<<33)-1,0xDEADBEEF<<80):
    w6,w7=h&(2**64-1),h>>64;dest,slot=w7>>24,((w7&0xFFFFFF)<<31)|(w6>>33)
    assert dest==h>>88 and slot==(h>>33)&(2**55-1)
  return {
    "ok": True, "seed": seed, "version": "v33",
    "checks": {
      "score_recomputation": True,
      "gate_cap_arithmetic": True,
      "routing_amortisation": True,
      "descriptor_extraction_spot": True,
      "kernel_asm_transliteration": kern,
      "canonical_sub_parity_overhead": ovh,
      "walk_phases_transliteration": walk,
      "success_simulation": succ,
      "routing_credit_simulation": rout,
      "gate_prf_specification": prf,
      "liveness_overshoot_arithmetic": live,
      "collision_handoff": coll,
      "preprocessing_itemisation": pre,
      "counter_widths_layouts": ctr,
      "heuristic_distribution": heur,
      "gate_expected_total": gate,
      "kernel_register_allocation": reg,
      "degenerate_redraw_epoch": deg,
    },
    "per_step_conservative": round(PS,6),
    "per_step_optimistic": round(PSO,6),
    "score_conservative": round(sc, 6),
    "score_optimistic": round(so, 6),
    "claim": 126.05,
    "cold_success": round(cold_success, 6),
    "expected_cold_log2_steps": round(cold_steps_log2, 6),
    "per_dp_instructions": PD,
    "routing_amortised_log2_per_step": round(amortised_per_step_log2, 4),
  }
import hashlib as _hashlib,os as _os,random as _random
MMS = '''// P-256 Montgomery mul a*b*R^-1 mod p, R=2^256, SOS/Comba, inlined
// a=x0-x3 b=x4-x7 p1=x18 p3=x19 (hoisted consts; p0 not materialised); out x12 x8 x9 x10
	.text
	.globl mont_mul_inlined
mont_mul_inlined:
	mul x13, x0, x4
	umulh x14, x0, x4
	mul x20, x0, x5
	umulh x21, x0, x5
	adds x14, x14, x20
	adcs x15, x21, xzr
	adc x16, xzr, xzr
	mul x20, x1, x4
	umulh x21, x1, x4
	adds x14, x14, x20
	adcs x15, x15, x21
	adc x16, x16, xzr
	mul x20, x0, x6
	umulh x21, x0, x6
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, xzr, xzr
	mul x20, x1, x5
	umulh x21, x1, x5
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, x12, xzr
	mul x20, x2, x4
	umulh x21, x2, x4
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, x12, xzr
	mul x20, x0, x7
	umulh x21, x0, x7
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, xzr, xzr
	mul x20, x1, x6
	umulh x21, x1, x6
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x2, x5
	umulh x21, x2, x5
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x3, x4
	umulh x21, x3, x4
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x1, x7
	umulh x21, x1, x7
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, xzr, xzr
	mul x20, x2, x6
	umulh x21, x2, x6
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, x9, xzr
	mul x20, x3, x5
	umulh x21, x3, x5
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, x9, xzr
	mul x20, x2, x7
	umulh x21, x2, x7
	adds x8, x8, x20
	adcs x9, x9, x21
	adc x10, xzr, xzr
	mul x20, x3, x6
	umulh x21, x3, x6
	adds x8, x8, x20
	adcs x9, x9, x21
	adc x10, x10, xzr
	mul x20, x3, x7
	umulh x21, x3, x7
	adds x9, x9, x20
	adcs x10, x10, x21
	lsr x21, x13, #32
	mul x11, x13, x19
	umulh x20, x13, x19
	adds x14, x14, x13, lsl #32
	adcs x15, x15, x21
	adcs x16, x16, x11
	adcs x12, x12, x20
	lsr x21, x14, #32
	mul x11, x14, x19
	umulh x20, x14, x19
	adc x20, x20, xzr
	adds x15, x15, x14, lsl #32
	adcs x16, x16, x21
	adcs x12, x12, x11
	adcs x8, x8, x20
	lsr x21, x15, #32
	mul x11, x15, x19
	umulh x20, x15, x19
	adc x20, x20, xzr
	adds x16, x16, x15, lsl #32
	adcs x12, x12, x21
	adcs x8, x8, x11
	adcs x9, x9, x20
	lsr x21, x16, #32
	mul x11, x16, x19
	umulh x20, x16, x19
	adc x20, x20, xzr
	adds x12, x12, x16, lsl #32
	adcs x8, x8, x21
	adcs x9, x9, x11
	adcs x10, x10, x20
	adc x16, xzr, xzr
	cbnz x16, 1f
	cmp x10, x19
	b.lo 2f
	adds x13, x12, #1
	sbcs x14, x8, x18
	sbcs x15, x9, xzr
	sbcs x20, x10, x19
	b.cc 2f
	mov x12, x13
	mov x8, x14
	mov x9, x15
	mov x10, x20
	b 2f
1:
	adds x12, x12, #1
	sbcs x8, x8, x18
	sbcs x9, x9, xzr
	sbcs x10, x10, x19
2:
// output limbs: x12 x8 x9 x10 (canonical, in [0,p))
'''
MSS = '''// P-256 Montgomery squaring a^2*R^-1 mod p, R=2^256, SOS/Comba, inlined
// a=x0-x3 p1=x18 p3=x19 (hoisted consts; p0 not materialised); out x12 x8 x9 x10
	.text
	.globl mont_sqr_inlined
mont_sqr_inlined:
	mul x13, x0, x0
	umulh x14, x0, x0
	mul x20, x0, x1
	umulh x21, x0, x1
	adds x14, x14, x20
	adcs x15, x21, xzr
	adc x16, xzr, xzr
	adds x14, x14, x20
	adcs x15, x15, x21
	adc x16, x16, xzr
	mul x20, x0, x2
	umulh x21, x0, x2
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, xzr, xzr
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, x12, xzr
	mul x20, x1, x1
	umulh x21, x1, x1
	adds x15, x15, x20
	adcs x16, x16, x21
	adc x12, x12, xzr
	mul x20, x0, x3
	umulh x21, x0, x3
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, xzr, xzr
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x1, x2
	umulh x21, x1, x2
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	adds x16, x16, x20
	adcs x12, x12, x21
	adc x8, x8, xzr
	mul x20, x1, x3
	umulh x21, x1, x3
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, xzr, xzr
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, x9, xzr
	mul x20, x2, x2
	umulh x21, x2, x2
	adds x12, x12, x20
	adcs x8, x8, x21
	adc x9, x9, xzr
	mul x20, x2, x3
	umulh x21, x2, x3
	adds x8, x8, x20
	adcs x9, x9, x21
	adc x10, xzr, xzr
	adds x8, x8, x20
	adcs x9, x9, x21
	adc x10, x10, xzr
	mul x20, x3, x3
	umulh x21, x3, x3
	adds x9, x9, x20
	adcs x10, x10, x21
	lsr x21, x13, #32
	mul x11, x13, x19
	umulh x20, x13, x19
	adds x14, x14, x13, lsl #32
	adcs x15, x15, x21
	adcs x16, x16, x11
	adcs x12, x12, x20
	lsr x21, x14, #32
	mul x11, x14, x19
	umulh x20, x14, x19
	adc x20, x20, xzr
	adds x15, x15, x14, lsl #32
	adcs x16, x16, x21
	adcs x12, x12, x11
	adcs x8, x8, x20
	lsr x21, x15, #32
	mul x11, x15, x19
	umulh x20, x15, x19
	adc x20, x20, xzr
	adds x16, x16, x15, lsl #32
	adcs x12, x12, x21
	adcs x8, x8, x11
	adcs x9, x9, x20
	lsr x21, x16, #32
	mul x11, x16, x19
	umulh x20, x16, x19
	adc x20, x20, xzr
	adds x12, x12, x16, lsl #32
	adcs x8, x8, x21
	adcs x9, x9, x11
	adcs x10, x10, x20
	adc x16, xzr, xzr
	cbnz x16, 1f
	cmp x10, x19
	b.lo 2f
	adds x13, x12, #1
	sbcs x14, x8, x18
	sbcs x15, x9, xzr
	sbcs x20, x10, x19
	b.cc 2f
	mov x12, x13
	mov x8, x14
	mov x9, x15
	mov x10, x20
	b 2f
1:
	adds x12, x12, #1
	sbcs x8, x8, x18
	sbcs x9, x9, xzr
	sbcs x10, x10, x19
2:
// output limbs: x12 x8 x9 x10 (canonical, in [0,p))
'''
MMH = "87d389687e9342843efb430ed6d4be16591d56b504230aedd2ed9f16ec262c7f"
MSH = "821a77ddea28bb3c2af51fa1e76872a04f461aa2e4dcb8d412dad4dfcff26543"
_PP=(1<<256)-(1<<224)+(1<<192)+(1<<96)-1;_M64=(1<<64)-1
def _pa(text):
  prog,labels=[],[];labels={}
  for line in text.splitlines():
    line=line.strip()
    if not line or line.startswith("//") or line.startswith("."): continue
    if line.endswith(":"): labels[line[:-1]]=len(prog); continue
    op,rest=line.split(None,1) if " " in line else (line,"")
    prog.append((op,[a.strip() for a in rest.split(",")] if rest else []))
  return prog,labels
def _ra(parsed,inputs,out_regs=("x12","x8","x9","x10")):
  prog,labels=parsed;R={f"x{i}":(0x9E3779B97F4A7C15*(i+1))&_M64 for i in range(31)};R["xzr"]=0;R.update(inputs)
  R["x18"],R["x19"]=(_PP>>64)&_M64,(_PP>>192)&_M64;N=Z=C=V=pc=executed=0
  val=lambda a:int(a[1:],0) if a.startswith("#") else R[a]
  def setr(d,v):
    if d!="xzr": R[d]=v&_M64
  while pc<len(prog):
    op,args=prog[pc];executed+=1;pc+=1;assert executed<=200
    if op=="mul": setr(args[0],val(args[1])*val(args[2]))
    elif op=="umulh": setr(args[0],(val(args[1])*val(args[2]))>>64)
    elif op in ("adds","adcs","adc"):
      src=val(args[2])
      if len(args)==4:
        assert op=="adds" and args[3]=="lsl #32";src=(src<<32)&_M64
      v=val(args[1])+src+(C if op in ("adcs","adc") else 0);setr(args[0],v)
      if op!="adc": N,Z,C,V=(v>>63)&1,int((v&_M64)==0),int(v>>64>0),0
    elif op in ("subs","sbcs","cmp"):
      a,b=(args[0],args[1]) if op=="cmp" else (args[1],args[2]);v=val(a)-val(b)-(0 if op in ("subs","cmp") else 1-C)
      if op!="cmp": setr(args[0],v)
      N,Z,C,V=(v>>63)&1,int((v&_M64)==0),int(v>=0),0
    elif op=="lsr": setr(args[0],val(args[1])>>val(args[2]))
    elif op=="mov": setr(args[0],val(args[1]))
    elif op=="mvn": setr(args[0],~val(args[1]))
    elif op=="cbz":
      if val(args[0])==0: pc=labels[args[1][:-1]]
    elif op=="cbnz":
      if val(args[0])!=0: pc=labels[args[1][:-1]]
    elif op=="tbz":
      assert args[1]=="#0"
      if val(args[0])&1==0: pc=labels[args[2][:-1]]
    elif op=="b": pc=labels[args[0][:-1]]
    elif op in ("b.lo","b.cc"):
      if C==0: pc=labels[args[0][:-1]]
    elif op=="b.cs":
      if C==1: pc=labels[args[0][:-1]]
    else: raise AssertionError(op)
  return sum(R[r]<<(64*i) for i,r in enumerate(out_regs)),executed
def _limbs(x,base):
  return {f"x{base+i}":(x>>(64*i))&_M64 for i in range(4)}
def kern_c(seed):
  for name,text,digest in (("mont_mul.s",MMS,MMH),
              ("mont_sqr.s",MSS,MSH)):
    assert _hashlib.sha256(text.encode()).hexdigest()==digest,name
    sib=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),name)
    if _os.path.exists(sib):
      with open(sib,"rb") as fh:
        assert _hashlib.sha256(fh.read()).hexdigest()==digest,name
    assert "x17" not in text and "ccmp" not in text and "csel" not in text;assert ", lsl #32" in text
    assert not any(l.strip().startswith("adcs") and ("lsl" in l or "lsr #" in l)
           for l in text.splitlines())
  mul_p,sqr_p=_pa(MMS),_pa(MSS);assert (len(mul_p[0]),len(sqr_p[0]))==(125,113)
  for (prog,labels),prod in ((mul_p,76),(sqr_p,64)):
    li=next(i for i,(op,a) in enumerate(prog) if op=="lsr");ci=next(i for i,(op,a) in enumerate(prog) if op=="cbnz")
    assert (li,ci-li,len(prog)-ci)==(prod,32,17)
    assert labels=={"mont_mul_inlined" if prod==76 else "mont_sqr_inlined":0,
            "1":ci+13,"2":len(prog)},labels
    assert prog[ci+12][0]=="b" and prog[ci+13][0]=="adds" and prog[-1][0]=="sbcs"
    assert prog[ci+1][0]=="cmp" and prog[ci+7][0]=="b.cc";assert not any(op=="adc" and a[0]=="x11" for op,a in prog)
    assert next(a for op,a in prog if "x11" in a)[0]=="x11";t=["x13","x14","x15","x16"];off=li
    for i in range(4):
      nrow=(7,8,8,9)[i];row=prog[off:off+nrow];off+=nrow
      assert [op for op,_ in row]==(["lsr","mul","umulh"]+(["adc"] if i else [])
       +["adds","adcs","adcs","adcs"]+(["adc"] if i==3 else [])),row
      assert all(a[0]!=t[i] for _,a in row[:nrow-(1 if i==3 else 0)])
      if i: assert row[3]==("adc",["x20","x20","xzr"])
      if i<3:
        assert row[-1][0]=="adcs" and [op for op,_ in prog[off:off+3]]==["lsr","mul","umulh"]
        assert prog[off+3]==("adc",["x20","x20","xzr"])
      else: assert row[-1]==("adc",[t[3],"xzr","xzr"])
      assert any(op=="adds" and a[2]==t[i] and a[3]=="lsl #32" for op,a in row)
      assert any(op=="umulh" and a[0]=="x20" for op,a in row)
    assert off==ci
  p,rinv=_PP,pow(1<<256,-1,_PP);rng=_random.Random(seed^0x6B65726E)
  mul_cases=[(0,0),(0,p-1),(1,1),(p-1,p-1),(p-1,p-2),(p-2,p-1),(1,p-1),
       (p-1,1),(2,p-1),((1<<255)-1,(1<<255)-1),((1<<255)+1,(1<<255)-1)]
  mul_cases+=[(rng.randrange(p),rng.randrange(p)) for _ in range(7500)]
  mul_cases+=[(rng.randrange(p),rng.choice([0,1,p-1,p-2])) for _ in range(2500)];cond=[]
  for a,b in mul_cases:
    inp=_limbs(a,0);inp.update(_limbs(b,4));r,n=_ra(mul_p,inp)
    cond.append(n-108);assert r==(a*b*rinv)%p and 0<=r<p and n-108 in (3,5,8,13)
  sqr_cases=[0,1,2,p-1,p-2,p//2,(1<<255)-1,1<<255];sqr_cases+=[rng.randrange(p) for _ in range(7500)]
  sqr_cases+=[rng.choice([0,1,p-1,p-2]) for _ in range(2500)];scond=[]
  for a in sqr_cases:
    r,n=_ra(sqr_p,_limbs(a,0));scond.append(n-96);assert r==(a*a*rinv)%p and 0<=r<p and n-96 in (3,5,8,13)
  mc,sc_=cond[11:7511],scond[8:7508];m_mean,s_mean=sum(mc)/len(mc),sum(sc_)/len(sc_)
  m_o=sum(c==5 for c in mc)/len(mc);s_o=sum(c==5 for c in sc_)/len(sc_);handler=sum(c>5 for c in cond+scond)
  assert 3.25<m_mean<3.75 and 3.45<s_mean<3.9 and abs(m_o-0.25)<0.02;assert abs(s_o-1/3)<0.02 and handler<=4
  frag_p=_pa(MMS[MMS.index("\tcbnz"):]);p3=p>>192
  synth=[(0,0,3),(p-1,0,8),(p,0,13),(p+1,0,13),((1<<256)-1,0,13),
     (p3<<192,0,8),((p3<<192)+5,0,8),((1<<255),1,5),(0,1,5),
     ((1<<256)-p,1,5)]
  for a,b in mul_cases[:11]+[((1<<256)-1,)*2]:
    assert (a*b)>>512==0
  for tval,o,want_n in synth:
    inp={r:(tval>>(64*i))&_M64 for i,r in enumerate(["x12","x8","x9","x10"])}
    inp["x16"]=o;r,n=_ra(frag_p,inp);T=tval+(o<<256)
    assert r==(T-p if T>=p else T) and 0<=r<p and n==want_n,(hex(T),n)
  assert synth[2][0]&_M64==_M64;_ct="\tadc x16, xzr, xzr\n\tcbnz x16, 1f\n"
  _lt="\tb.cc 2f\n\tadds x12, x12, #1\n\tsbcs x8, x8, x18\n\tsbcs x9, x9, xzr\n\tsbcs x10, x10, x19\n2:\n// output limbs: x12 x8 x9 x10 (lazy, in [0,2^256))\n"
  lazy={}
  for _nm,_txt,_prod in (("mul",MMS,76),("sqr",MSS,64)):
    _i=_txt.index(_ct);_pre=_txt[:_i];assert _txt.count(_ct)==1 and _pre.endswith("\tadcs x10, x10, x20\n")
    _lz=_pre+_lt;lazy[_nm]=_lz;_lp=_pa(_lz);_ops=[op for op,_ in _lp[0]]
    assert len(_lp[0])==_prod+31+5 and _lp[1]=={("mont_mul_inlined" if _prod==76 else "mont_sqr_inlined"):0,"2":len(_lp[0])}
    assert _ops[_prod+31:]==["b.cc","adds","sbcs","sbcs","sbcs"]
    assert _ops[_prod:_prod+31]==[op for op,_ in _pa(_txt)[0][_prod:_prod+31]]
    assert "cbnz" not in _lz and "cmp" not in _lz
  _pinv=pow(p,-1,1<<256)
  def _o_of(a,b):
    ab=a*b;T=(ab+((-(ab%(1<<256))*_pinv)%(1<<256))*p)>>256;assert T<(1<<256)+p and (T>>256) in (0,1);return T,T>>256
  _lm=_pa(lazy["mul"]);_ls=_pa(lazy["sqr"]);_M=(1<<256)-1
  _lc=[(0,0),(0,_M),(1,_M),(p,p),(p,_M),(_M,p),(_M,_M),(p-1,p-1),(1<<255,1<<255)]
  _lc+=[(rng.randrange(1<<256),rng.randrange(1<<256)) for _ in range(3000)]
  _lc+=[(rng.randrange(p),rng.randrange(p)) for _ in range(1000)];_lo=[];_lnon=0
  for a,b in _lc:
    inp=_limbs(a,0);inp.update(_limbs(b,4));r,n=_ra(_lm,inp);T,o=_o_of(a,b)
    assert 0<=r<1<<256 and r==(T if o==0 else T-p) and r%p==a*b*rinv%p;assert n==76+31+1+4*o;_lo.append(o);_lnon+=r>=p
  _sc=[0,1,p-1,p,_M,1<<255]+[rng.randrange(1<<256) for _ in range(3000)];_so=[]
  for a in _sc:
    r,n=_ra(_ls,_limbs(a,0));T,o=_o_of(a,a);assert 0<=r<1<<256 and r==(T if o==0 else T-p) and r%p==a*a*rinv%p
    assert n==64+31+1+4*o;_so.append(o);_lnon+=r>=p
  _qm=sum(_lo[9:3009])/3000;_qs=sum(_so[6:])/3000;assert abs(_qm-0.25)<0.035 and abs(_qs-1/3)<0.04,(_qm,_qs)
  _frag=_pa("\tadds x16, x20, #1\n"+_lt);_syn=[(0,0),(p-1,0),(p,0),(_M,0),(0,1),(p-1,1),(5,1)]
  for _tv,_o in _syn:
    inp={r:(_tv>>(64*i))&_M64 for i,r in enumerate(["x12","x8","x9","x10"])}
    inp["x20"]=_M64 if _o else 0;r,n=_ra(_frag,inp)
    assert r==(_tv if _o==0 else _tv+(1<<256)-p) and 0<=r<1<<256 and n==2+4*_o
  return {"mul_cases":len(mul_cases),"sqr_cases":len(sqr_cases),
   "mul_static":125,"sqr_static":113,"lazy_mul_static":112,"lazy_sqr_static":100,
   "mul_expected":109.0,"sqr_expected":round(64+31+7/3,4),"mul_worst_o1":112,"sqr_worst_o1":100,
   "canonical_condsel_mean_mul":round(m_mean,3),"canonical_condsel_mean_sqr":round(s_mean,3),
   "canonical_o_rate_mul":round(m_o,4),"canonical_o_rate_sqr":round(s_o,4),
   "lazy_mul_cases":len(_lc),"lazy_sqr_cases":len(_sc),
   "lazy_o_rate_mul":round(_qm,4),"lazy_o_rate_sqr":round(_qs,4),
   "lazy_noncanon_out":_lnon,"lazy_synthetic":len(_syn),
   "handler_cases":handler,"condsel_synthetic":len(synth)}
_P_LIMBS=[0xFFFFFFFFFFFFFFFF,0x00000000FFFFFFFF,0,
      0xFFFFFFFF00000001]
def _ll(x):
  return [(x>>(64*i))&_M64 for i in range(4)]
def _fl(limbs):
  return sum(v<<(64*i) for i,v in enumerate(limbs))
def _cs(a,b):
  A,B=_ll(a),_ll(b);d=[];C=1
  for i in range(4):
    v=A[i]-B[i]-(1-C);d.append(v&_M64);C=int(v>=0)
  if C: return _fl(d),5
  r=[];carry=0;add=[None,_P_LIMBS[1],0,_P_LIMBS[3]]
  for i in range(4):
    v=d[i]-1+(1<<64)+carry if i==0 else d[i]+add[i]+carry;r.append(v&_M64);carry=v>>64
  return _fl(r),9
def _npm(y):
  Y=_ll(y);d=[(~Y[0])&_M64];v=_P_LIMBS[1]-Y[1];d.append(v&_M64);C=int(v>=0)
  for i,pi in ((2,0),(3,_P_LIMBS[3])):
    v=pi-Y[i]-(1-C);d.append(v&_M64);C=int(v>=0)
  return _fl(d)
def _pc(y):
  return (_npm(y),True,5) if y&1 else (y,False,1)
def ovh_c(seed):
  p=_PP;assert _ll(p)==_P_LIMBS and _P_LIMBS[2]==0 and p&1==1;rng=_random.Random(seed^0x6F766865)
  sub_cases=[(0,0),(0,p-1),(p-1,0),(p-1,p-1),(1,p-1),(p-1,1),
       (p//2,p//2+1),(p//2+1,p//2),(2,1)]
  sub_cases+=[(rng.randrange(p),rng.randrange(p)) for _ in range(6000)]
  sub_cases+=[(rng.randrange(p),rng.choice([0,1,p-1,p-2])) for _ in range(2000)];borrows=0
  for a,b in sub_cases:
    r,n=_cs(a,b);borrows+=a<b;assert n==(9 if a<b else 5) and r==(a-b)%p and 0<=r<p
  borrow_rate=borrows/len(sub_cases);assert abs(borrow_rate-0.5)<0.03 and 5+4*0.5==7.0
  sites=[[0,1,2,3],[4,5,6,7],[8,9,10,11],[12,13,14,15],[20,21,22,23],[24,25,26,27]];site_cases=0
  for regs in sites:
    d=[f"x{r}" for r in regs]
    text=(f"\tsubs {d[0]}, {d[0]}, x28\n\tsbcs {d[1]}, {d[1]}, x29\n"
       f"\tsbcs {d[2]}, {d[2]}, x30\n\tsbcs {d[3]}, {d[3]}, x17\n"
       f"\tb.cs 1f\n\tsubs {d[0]}, {d[0]}, #1\n\tadcs {d[1]}, {d[1]}, x18\n"
       f"\tadcs {d[2]}, {d[2]}, xzr\n\tadcs {d[3]}, {d[3]}, x19\n1:\n")
    prog=_pa(text)
    for a,b in [(0,0),(0,1),(1,0),(p-1,p-1),(0,p-1),(p-1,0),(5,5),(5,6),(6,5),
          (0,1<<64),(1,1<<64)]:
      inp={d[i]:(a>>(64*i))&_M64 for i in range(4)}
      inp.update({r:(b>>(64*i))&_M64 for i,r in enumerate(["x28","x29","x30","x17"])})
      r,n=_ra(prog,inp,out_regs=tuple(d));assert r==(a-b)%p and n==(9 if a<b else 5);site_cases+=1
  parity_cases=[0,1,2,3,p-1,p-2,p//2-1,p//2,p//2+1,(1<<255)-1,1<<255]
  parity_cases+=[rng.randrange(p) for _ in range(6000)];parity_cases+=[rng.randrange(p)|1 for _ in range(250)]
  parity_cases+=[rng.randrange(p)&~1 for _ in range(250)];flips=0
  for y in parity_cases:
    yc,flip,n=_pc(y);flips+=flip;assert flip==bool(y&1) and yc==(p-y if flip else y)
    assert yc%2==0 and 0<=yc<p and n==(5 if flip else 1)
  assert abs(flips/len(parity_cases)-0.5)<0.03 and 0.5*5+0.5*1==3.0
  pprog=_pa("\ttbz x8, #0, 1f\n\tmvn x8, x8\n\tsubs x9, x18, x9\n"
          "\tsbcs x10, xzr, x10\n\tsbcs x11, x19, x11\n1:\n")
  for y in [0,1,2,3,p-1,p-2,_M64,_M64-1]:
    inp={f"x{8+i}":(y>>(64*i))&_M64 for i in range(4)};r,n=_ra(pprog,inp,out_regs=("x8","x9","x10","x11"))
    assert r==(p-y if y&1 else y) and n==(5 if y&1 else 1)
  for _ in range(2000):
    x=rng.randrange(p);d=_ll(x);assert (((x>>192)&0xFFFFFFFFF0000000)==0)==(x<(1<<220))
    assert 0<=(x&0xFFFFFFF)<(1<<28);assert ((d[0]|d[1]|d[2]|d[3])==0)==(x==0)
    assert (d[3]==0 and (d[0]|d[1]|d[2])==0)==(x==0)
  for dx,want_sub,want_cost in ((0,True,4),(1,False,4),((1<<192)-1,False,4),
                 (1<<192,False,1),(p-1,False,1)):
    d=_ll(dx);cost=1+(3 if d[3]==0 else 0);assert cost==want_cost and ((d[3]==0 and (d[0]|d[1]|d[2])==0)==want_sub)
  assert 2**-64*40<2**-58
  _cons=[("prefix","kernel/Fermat/store","lazy"),("inv_dx","lambda mul","lazy"),
   ("inv_acc","next mul","lazy"),("lambda","sqr/Y mul","lazy"),
   ("lambda2","X3 subs","lazy"),("Yprod","Y3 sub","lazy"),("Fermat","inv_acc init","lazy")]
  _subs=[("dx","canon","canon"),("dy","canon","canon"),("lambda2-X","lazy","canon"),
   ("pre-RX","lazy","canon"),("t=X-X3","canon","lazy+canon-handler"),
   ("Yprod-Y","lazy","canon")]
  assert all(c[2]=="lazy" for c in _cons) and len(_cons)==7
  assert not any(a=="lazy" and b=="lazy" for _,a,b in _subs) and len(_subs)==6
  _lb=0;_lc=[(rng.randrange(1<<256),rng.randrange(p)) for _ in range(2000)]
  for a,b in [(0,0),((1<<256)-1,0),((1<<256)-1,p-1),(p,1),(5,p-1)]+_lc:
    r,n=_cs(a,b) if a<p else ((a-b) if a>=b else a-b+p,9 if a<b else 5);_lb+=a<b
    assert 0<=r<1<<256 and r%p==(a-b)%p and n==(9 if a<b else 5)
  assert abs((_lb-3)/2000-0.5)<0.045
  _x3p=_pa("\tsubs x17, x0, x4\n\tsbcs x28, x1, x5\n\tsbcs x29, x2, x6\n\tsbcs x30, x3, x7\n"
   "\tb.cs 9f\n\tsubs x17, x17, #1\n\tadcs x28, x28, x18\n\tadcs x29, x29, xzr\n\tadcs x30, x30, x19\n"
   "\tcmp x7, x19\n\tb.lo 9f\n\tadds x11, x4, #1\n\tsbcs x20, x5, x18\n"
   "\tsbcs x21, x6, xzr\n\tsbcs x18, x7, x19\n\tb.cc 7f\n\tmov x4, x11\n\tmov x5, x20\n"
   "\tmov x6, x21\n\tmov x7, x18\n\tmov x18, #4294967295\n\tsubs x17, x0, x4\n\tsbcs x28, x1, x5\n"
   "\tsbcs x29, x2, x6\n\tsbcs x30, x3, x7\n\tb.cs 9f\n\tsubs x17, x17, #1\n\tadcs x28, x28, x18\n"
   "\tadcs x29, x29, xzr\n\tadcs x30, x30, x19\n\tb 9f\n7:\n\tmov x18, #4294967295\n9:\n")
  _x3cases=[(10,5,5),(5,10,11),(0,(p>>192)<<192,17),(0,p,26),(10,p+100,31),
   (0,(1<<256)-1,31),(p-1,p,26),(100,99,5)]
  for _X,_X3,_want in _x3cases:
    inp={f"x{i}":(_X>>(64*i))&_M64 for i in range(4)};inp.update({f"x{4+i}":(_X3>>(64*i))&_M64 for i in range(4)})
    _t,n=_ra(_x3p,inp,out_regs=("x17","x28","x29","x30"));_x3c,n2=_ra(_x3p,inp,out_regs=("x4","x5","x6","x7"))
    assert n==n2==_want and _x3c==_X3%p and 0<=_x3c<p and _t==(_X-_X3)%p and 0<=_t<p
  _y3p=_pa("\tcmp x7, x19\n\tb.lo 9f\n\tadds x13, x4, #1\n\tsbcs x14, x5, x18\n"
   "\tsbcs x15, x6, xzr\n\tsbcs x20, x7, x19\n\tb.cc 9f\n\tmov x4, x13\n\tmov x5, x14\n"
   "\tmov x6, x15\n\tmov x7, x20\n9:\n")
  _y3cases=[(5,2),(p-1,7),((p>>192)<<192,7),(p,11),(p+5,11),((1<<256)-1,11)]
  for _Y3,_want in _y3cases:
    inp={f"x{4+i}":(_Y3>>(64*i))&_M64 for i in range(4)};r,n=_ra(_y3p,inp,out_regs=("x4","x5","x6","x7"))
    assert r==_Y3%p and 0<=r<p and n==_want
  assert 2+2+1==5 and 4+1==5 and 6*2+1+1==14;U,B=16,2**16;assert B%U==0;loop=2/U;rec_ptr=1/4;dy_adv=1/U
  assert loop==0.125 and rec_ptr==0.25 and dy_adv==0.0625;assert 15*32+16<=504 and 6*80+32>504;assert 6*(1/U)==0.375<6
  phase_a=5+5+2*7.0+1+4+loop+rec_ptr;phase_b=2+2+loop;phase_c=14+4*7.0+1.0+2.0+3.0+2+1+5+loop+rec_ptr+dy_adv
  assert (phase_a,phase_b,phase_c)==(29.375,4.125,56.4375);assert phase_a+phase_b+phase_c==OVH==89.9375
  worst=(5*112+100+(5+5+18+4+4+loop+rec_ptr)+(2+2+loop)
+(14+36+22+13+5+2+1+5+dy_adv+rec_ptr+loop)+0.8+3+6)
  assert abs(worst-808.7375)<1e-9 and worst<1024 and site_cases==66;assert abs(score(776.7375)-126.106365)<1e-6
  assert abs(score(777.7375)-126.108221)<1e-6
  for delta,want in ((5.666667,126.048573),(17.666667,126.071588),
     (6.5,126.050183),(13,126.062681),(3.5,126.044378),(3.5,126.044378),
     (5.833333,126.048895),(6.0,126.049217),(1.0,126.039522),
     (0.9375,126.039401),(1.3125,126.040130)):
    assert abs(score(PS+delta)-want)<1e-6
  for j in (0,1,2**28-2,2**28-1):
    assert j<2**28 and ((j+1)&(2**28-1))==(j+1)%2**28
  return {"canon_sub_cases":len(sub_cases),"canon_sub_charged_expected":7.0,
   "canon_sub_worst":9,"borrow_rate":round(borrow_rate,4),
   "sub_site_cases":site_cases,"parity_cases":len(parity_cases),
   "parity_charged_expected":3.0,"parity_worst":5,"worst_case_step":worst,
   "x3_canon_cases":len(_x3cases),"y3_canon_cases":len(_y3cases),
   "consumer_sites":len(_cons),"sub_sites":len(_subs),"loads_c_itemised":14,
   "dx_handler_cases":2005,"unroll":U,"phase_overhead":[phase_a,phase_b,phase_c]}
_PR=0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
_PB=0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
_PG=(0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296,
     0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5)
def _ea(P,Q):
  p=_PP
  if P is None: return Q
  if Q is None: return P
  if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
  if P==Q: lam=(3*P[0]*P[0]-3)*pow(2*P[1],-1,p)%p
  else: lam=(Q[1]-P[1])*pow((Q[0]-P[0])%p,-1,p)%p
  x3=(lam*lam-P[0]-Q[0])%p;return (x3,(lam*(P[0]-x3)-P[1])%p)
def _em(k,P):
  R=None
  while k:
    if k&1: R=_ea(R,P)
    P=_ea(P,P); k>>=1
  return R
def walk_c(seed):
  import struct as _st;p,r,G=_PP,_PR,_PG;assert (G[1]*G[1]-G[0]**3+3*G[0]-_PB)%p==0
  rng=_random.Random(seed^0x77616c6b);secret=rng.randrange(1,r); Q=_em(secret,G);K,B,ITERS=64,32,100
  RM=(1<<256)%p;RI=pow(1<<256,-1,p);_pinv=pow(p,-1,1<<256);_p3=p>>192
  _ost={k:[0,0] for k in ("prefix","inv_dx","inv_acc","lambda","Y","lambda2","fermat")}
  _bor={k:[0,0] for k in ("lambda2-X","pre-RX","t","Yprod-Y")}
  _can={"x3_check":0,"x3_handler":0,"y3_handler":0,"noncanon_out":0}
  def mm(a,b,site=None):
    if site:
      assert 0<=a<1<<256 and 0<=b<1<<256;ab=a*b;T=(ab+((-(ab%(1<<256))*_pinv)%(1<<256))*p)>>256;o=T>>256
      assert T<(1<<256)+p and o in (0,1);rep=T if o==0 else T-p;assert 0<=rep<1<<256 and rep%p==ab*RI%p
      _ost[site][0]+=o;_ost[site][1]+=1;_can["noncanon_out"]+=rep>=p;return rep
    return a*b*RI%p
  def lsub(a,b,name):
    assert 0<=a<1<<256 and 0<=b<p;_bor[name][0]+=a<b;_bor[name][1]+=1
    r=a-b if a>=b else a-b+p;assert 0<=r<1<<256 and r%p==(a-b)%p;return r
  for v in (0,1,2,p-1,p//2):
    assert mm(v,(1<<512)%p)==v*RM%p and mm(v*RM%p,1)==v
  assert mm(RM,RM)==RM;steps=[]
  for j in range(K):
    a,b=rng.randrange(1,1<<40),rng.randrange(1,1<<40);P=_ea(_em(a,G),_em(b,Q))
    steps.append(((P[0]*RM%p,P[1]*RM%p),a,b))
  walkers=[]
  for _ in range(B):
    a,b=rng.randrange(1,1<<40),rng.randrange(1,1<<40);P=_ea(_em(a,G),_em(b,Q));Yc,flip,_=_pc(P[1]*RM%p)
    if flip: a,b=(-a)%r,(-b)%r
    walkers.append([P[0]*RM%p,Yc,a,b,None])
  stats={"steps":0,"flips":0,"perturbs":0,"dp_hits":0,"dx0_subs":0}
  def batch_step(walkers,steps):
    prep=[]
    for w in walkers:
      j=w[4] if w[4] is not None else (w[0]&0xFFFFFFF)%K;w[4]=None; tries=0
      while True:
        R,sa,sb=steps[j];dx,_=_cs(R[0],w[0]); dy,_=_cs(R[1],w[1])
        if dx!=0: break
        j=(j+1)%K; tries+=1; stats["dx0_subs"]+=1;assert tries<K
      prep.append([w,j,dx,dy,sa,sb])
    pref=[]; acc=RM
    for i,pr in enumerate(prep): acc=mm(acc,pr[2],'prefix' if i else None); pref.append(acc)
    inv,base,e=RM,acc,p-2
    while e:
      if e&1: inv=mm(inv,base,'fermat')
      base=mm(base,base,'fermat'); e>>=1
    assert mm(acc,inv)==RM and 0<=inv<1<<256;inv_dxs=[0]*len(prep)
    for i in range(len(prep)-1,-1,-1):
      inv_dxs[i]=mm(inv,pref[i-1] if i else RM,'inv_dx' if i else None);inv=mm(inv,prep[i][2],'inv_acc')
    assert inv%p==RM and 0<=inv<1<<256
    for pr,inv_dx in zip(prep,inv_dxs):
      w,j,dx,dy,sa,sb=pr; R=steps[j][0];assert mm(inv_dx,dx)==RM;lam=mm(dy,inv_dx,'lambda'); assert mm(lam,dx)==dy
      x3=lsub(mm(lam,lam,'lambda2'),w[0],"lambda2-X"); x3=lsub(x3,R[0],"pre-RX");_bor["t"][0]+=w[0]<x3;_bor["t"][1]+=1
      if w[0]>=x3: t=w[0]-x3
      else:
        _can["x3_check"]+=1
        if (x3>>192)>=_p3:
          _can["x3_handler"]+=1
          if x3>=p: x3-=p;t=(w[0]-x3)%p
          else: t=w[0]-x3+p
        else: t=w[0]-x3+p
      assert 0<=x3<p and 0<=t<p and t==(w[0]-x3)%p;y3=lsub(mm(lam,t,'Y'),w[1],"Yprod-Y")
      if (y3>>192)>=_p3:
        _can["y3_handler"]+=1
        if y3>=p: y3-=p
      assert 0<=y3<p;ref=_ea((w[0]*RI%p,w[1]*RI%p),(R[0]*RI%p,R[1]*RI%p));assert (x3,y3)==(ref[0]*RM%p,ref[1]*RM%p)
      yc,flip,_=_pc(y3);a,b=(w[2]+sa)%r,(w[3]+sb)%r
      if flip: a,b=(-a)%r,(-b)%r; stats["flips"]+=1
      j_new=(x3&0xFFFFFFF)%K;nxt=None
      if flip and j_new==j:
        nxt=(j_new+1)%K; stats["perturbs"]+=1
      if x3<(1<<220): stats["dp_hits"]+=1
      w[0],w[1],w[2],w[3],w[4]=x3,yc,a,b,nxt;stats["steps"]+=1
  for it in range(ITERS):
    batch_step(walkers,steps)
    if it%25==24:
      for w in walkers:
        assert _em((w[2]+w[3]*secret)%r,G)==(w[0]*RI%p,w[1]*RI%p);assert w[1]%2==0
  assert stats["steps"]==B*ITERS and stats["flips"]>0;_ms=("prefix","inv_dx","inv_acc","lambda","Y")
  _qm=sum(_ost[k][0] for k in _ms)/sum(_ost[k][1] for k in _ms);_qs=_ost["lambda2"][0]/_ost["lambda2"][1]
  assert sum(_ost[k][1] for k in _ms)==15800 and _ost["lambda2"][1]==3200
  assert abs(_qm-0.25)<0.02 and abs(_qs-1/3)<0.04,(_qm,_qs)
  for k in _ms: assert abs(_ost[k][0]/_ost[k][1]-0.25)<0.04,(k,_ost[k])
  for k,(bb,nn) in _bor.items(): assert nn==3200 and abs(bb/nn-0.5)<0.15,(k,bb,nn)
  assert abs(stats["flips"]/stats["steps"]-0.5)<0.04;assert _can["x3_handler"]==0 and _can["y3_handler"]==0
  assert abs(_can["x3_check"]/3200-0.5)<0.04
  stats["walk_o_rate_mul"]=round(_qm,4);stats["walk_o_rate_sqr"]=round(_qs,4);stats["walk_o_n"]=[15800,3200]
  stats["walk_o_site"]={k:round(v[0]/v[1],4) for k,v in _ost.items()}
  stats["borrow_rate"]={k:round(v[0]/v[1],4) for k,v in _bor.items()}
  stats["flip_rate"]=round(stats["flips"]/stats["steps"],4);stats["canon_counts"]=dict(_can)
  assert stats["perturbs"]>0, stats
  for sgn in (1,-1):
    a0=rng.randrange(1,1<<40); P=_em(a0,G);X,Y=P[0]*RM%p,P[1]*RM%p;Yc,flip,_=_pc(Y)
    if flip: a0=(-a0)%r
    j=(X&0xFFFFFFF)%K;tbl=list(steps);tbl[j]=((X,Yc if sgn>0 else (p-Yc)%p),a0 if sgn>0 else (-a0)%r,0)
    w=[[X,Yc,a0,0,None]]; before=stats["dx0_subs"];batch_step(w,tbl);assert stats["dx0_subs"]==before+1
    R=steps[(j+1)%K][0];ref=_ea((X*RI%p,Yc*RI%p),(R[0]*RI%p,R[1]*RI%p));rY,_,_=_pc(ref[1]*RM%p)
    assert (w[0][0],w[0][1])==(ref[0]*RM%p,rY)
  for w in walkers[:8]:
    off=(w[0]&0xFFFFFFF)
    rec=_st.pack("<32s32sQ8s",w[0].to_bytes(32,"little"),
          w[1].to_bytes(32,"little"),off,b"\0"*8)
    assert len(rec)==80;x2,y2,off2,pad=_st.unpack("<32s32sQ8s",rec);assert int.from_bytes(x2,"little")==w[0]
    assert int.from_bytes(y2,"little")==w[1] and off2==off
  return {"toy_K":K,"toy_B":B,"iterations":ITERS,"mont_form":True,**stats,
      "coeff_audits":4*B,"dx0_both_parities":True,
      "packed_record_bytes":80}
def _sm64(v):
  x=(v+0x9E3779B97F4A7C15)&((1<<64)-1);x=((x^(x>>30))*0xBF58476D1CE4E5B9)&((1<<64)-1)
  x=((x^(x>>27))*0x94D049BB133111EB)&((1<<64)-1);return x^(x>>31)
def succ_c(seed):
  n_toy,K_toy,theta_bits=4194301,256,6;No=(n_toy-1)//2;sqrt_no=math.sqrt(No);cap=int(CK*sqrt_no)
  trail_cap=20*(1<<theta_bits);e_min_model=math.sqrt(math.pi/2.0)*math.erf(CK/math.sqrt(2.0))*sqrt_no
  s_open_model=1.0-math.exp(-CK**2/2.0)
  def rm_trial(rng):
    seen,total,trails={},0,0
    while total<cap:
      trails+=1;v,tlen=rng.randrange(No),0
      while True:
        if _sm64(v)>>(64-theta_bits)==0:
          if v in seen and seen[v]!=trails:
            return total,True,trails
          seen[v]=trails;break
        if tlen>=trail_cap or total>=cap:
          break
        v=_sm64(v^0xABCDEF)%No;total+=1; tlen+=1
    return total,False,trails
  def aw_trial(rng):
    steps=[rng.randrange(1,n_toy) for _ in range(K_toy)]
    seen,total,trails,aborts,perturbs,flips={},0,0,0,0,0
    while total<cap:
      trails+=1;v=rng.randrange(1,n_toy)
      if v&1:
        v=n_toy-v
      nxt,tlen=None,0
      while True:
        hv=_sm64(v)
        if hv>>(64-theta_bits)==0:
          if v in seen and seen[v]!=trails:
            return total,True,trails,aborts,perturbs,flips
          seen[v]=trails;break
        if tlen>=trail_cap or total>=cap:
          aborts+=1;break
        j=nxt if nxt is not None else hv%K_toy;nxt=None;w=(v+steps[j])%n_toy
        if w==0:
          w=steps[(j+1)%K_toy]%n_toy
        flip=bool(w&1)
        if flip:
          w=n_toy-w; flips+=1
        jn=_sm64(w)%K_toy
        if flip and jn==j:
          nxt=(jn+1)%K_toy; perturbs+=1
        v=w; total+=1; tlen+=1
    return total,False,trails,aborts,perturbs,flips
  rng=_random.Random(seed^0x73756363);rm=[rm_trial(rng) for _ in range(96)]
  rm_mean=sum(r[0] for r in rm)/len(rm);rm_succ=sum(r[1] for r in rm)
  assert 0.80<rm_mean/e_min_model<1.35,rm_mean/e_min_model;assert rm_succ>=88,rm_succ
  for k,tol in ((1.0,0.16),(2.0,0.13)):
    emp=sum(1 for r in rm if r[1] and r[0]<=k*sqrt_no)/len(rm);model_k=1.0-math.exp(-k*k/2.0)
    assert abs(emp-model_k)<tol,(k,emp,model_k)
  cold_succ_est=GG*rm_succ/len(rm);cold_steps_est=GG*rm_mean
  assert abs(cold_succ_est-GG*s_open_model)<0.04;assert 0.80<cold_steps_est/(GG*e_min_model)<1.35
  aw=[aw_trial(rng) for _ in range(48)];aw_mean=sum(r[0] for r in aw)/len(aw);aw_succ=sum(r[1] for r in aw)
  aw_trails=sum(r[2] for r in aw);aw_aborts=sum(r[3] for r in aw)
  assert 0.85<aw_mean/e_min_model<1.50,aw_mean/e_min_model;assert aw_succ>=40,aw_succ
  assert aw_aborts/aw_trails<0.02,(aw_aborts,aw_trails)
  assert sum(r[4] for r in aw)>0 and sum(r[5] for r in aw)>0
  return {"toy_n": n_toy, "toy_N_o": No, "toy_K": K_toy,
      "theta_bits": theta_bits, "cap_steps": cap,
      "model_e_min_steps": round(e_min_model, 1),
      "model_s_open": round(s_open_model, 6),
      "rm_trials": len(rm), "rm_mean_ratio": round(rm_mean / e_min_model, 3),
      "rm_success": rm_succ,
      "cold_success_est": round(cold_succ_est, 4),
      "aw_trials": len(aw), "aw_mean_ratio": round(aw_mean / e_min_model, 3),
      "aw_success": aw_succ, "aw_abort_rate": round(aw_aborts / aw_trails, 4),
      "aw_perturbs": sum(r[4] for r in aw)}
def _link_of(cur,dest):
  xor=dest^cur
  if xor==0:
    return None
  return (xor&-xor).bit_length()-1
class _RouteSim:
  def __init__(self,dim=4,cap=8,batch=4,mailbox_delay=0):
    self.dim,self.cap,self.batch=dim,cap,batch;self.mailbox_delay=mailbox_delay
    self.nodes=list(range(1<<dim));self.inb={(n,l): [] for n in self.nodes for l in range(dim)}
    self.out={(n,l): [None]*cap for n in self.nodes for l in range(dim)}
    self.out_tail={(n,l): 0 for n in self.nodes for l in range(dim)}
    self.out_occ={(n,l): 0 for n in self.nodes for l in range(dim)}
    self.credits={(n,l): cap for n in self.nodes for l in range(dim)}
    self.owed={(n,l): 0 for n in self.nodes for l in range(dim)}
    self.cum={(n,l): 0 for n in self.nodes for l in range(dim)}
    self.mailbox={(n,l): 0 for n in self.nodes for l in range(dim)}
    self.last_seen={(n,l): 0 for n in self.nodes for l in range(dim)}
    self.waiters={(n,l): [] for n in self.nodes for l in range(dim)}
    self.blocked_flag={(n,r): 0 for n in self.nodes
              for r in range(dim+1)}
    self.src={n: [] for n in self.nodes};self.delivered=[]
    self.stats=dict(parks=0,resumes=0,flushes=0,returns=0,
             mailbox_accounted=0,waiter_max=0,hops=0,
             max_out_occ=0)
  def check_credits(self):
    for n in self.nodes:
      for l in range(self.dim):
        recv=n^(1<<l)
        pending=(self.mailbox[(recv,l)]
-self.last_seen[(recv,l)])%(1<<64)
        total=(self.credits[(n,l)]+len(self.inb[(recv,l)])
+self.out_occ[(n,l)]+self.owed[(recv,l)]
+pending)
        assert total==self.cap,(n,l,total);assert self.out_occ[(n,l)]<=self.cap
        assert len(self.inb[(n,l)])<=self.cap;assert len(self.waiters[(n,l)])<=self.dim+1
  def return_credits(self,receiver,link,count,deliver=True):
    self.cum[(receiver,link)]+=count;self.mailbox[(receiver,link)]=self.cum[(receiver,link)]
    self.stats["returns"] += 1
    if deliver and not self.mailbox_delay:
      self.consume_mailbox(receiver,link)
  def consume_mailbox(self,receiver,link):
    sender=receiver^(1<<link)
    diff=(self.mailbox[(receiver,link)]
-self.last_seen[(receiver,link)])%(1<<64)
    self.last_seen[(receiver,link)]=self.mailbox[(receiver,link)];self.credits[(sender,link)]+=diff
    assert self.credits[(sender, link)] <= self.cap;self.stats["mailbox_accounted"] += diff;batch_remaining = diff
    while batch_remaining>0 and self.waiters[(sender,link)]:
      self.dispatch(sender,link);batch_remaining-=1
  def owed_credit(self,receiver,link):
    self.owed[(receiver,link)]+=1;sent=0
    if self.owed[(receiver,link)]==self.batch:
      self.owed[(receiver,link)]=0;self.return_credits(receiver,link,self.batch);sent=1
    elif not self.inb[(receiver,link)] and self.owed[(receiver,link)]:
      count = self.owed[(receiver, link)];self.owed[(receiver, link)] = 0;self.stats["flushes"] += 1
      self.return_credits(receiver,link,count);sent=1
    assert sent<=1
  def _enqueue(self,n,link,d):
    tail = self.out_tail[(n, link)];assert self.out[(n, link)][tail] is None, "stale tail overwrite"
    self.out[(n,link)][tail]=d;self.out_tail[(n,link)]=(tail+1)%self.cap;self.out_occ[(n,link)]+=1
    self.stats["max_out_occ"] = max(self.stats["max_out_occ"],
                    self.out_occ[(n,link)])
    assert self.out_occ[(n,link)]<=self.cap
  def transport(self,n,link):
    while self.out_occ[(n,link)]>0:
      head=(self.out_tail[(n,link)]-self.out_occ[(n,link)])%self.cap;d=self.out[(n,link)][head]
      assert d is not None;self.out[(n,link)][head]=None;self.out_occ[(n,link)]-=1;recv=n^(1<<link)
      assert len(self.inb[(recv, link)]) < self.cap;self.inb[(recv, link)].append(d);d["debits"] = 0
      self.stats["hops"] += 1
  def queue_of(self,n,ring):
    return self.src[n] if ring==self.dim else self.inb[(n,ring)]
  def dispatch(self,n,link):
    ring,head,wlink=self.waiters[(n,link)].pop(0);assert wlink==link and self.blocked_flag[(n,ring)]==1
    d=self.queue_of(n,ring)[0];credit_reg=self.credits[(n,link)];assert credit_reg>=1
    self.credits[(n, link)] = credit_reg - 1;d["debits"] += 1;self.blocked_flag[(n, ring)] = 0
    self.queue_of(n, ring).pop(0);self.stats["resumes"] += 1;self._enqueue(n, link, d)
    self.credits[(n, link)] = credit_reg - 1;assert d["debits"] == 1
    if ring<self.dim:
      self.owed_credit(n,ring)
    self.transport(n,link)
  def forward_head(self,n,ring):
    if not self.queue_of(n,ring) or self.blocked_flag[(n,ring)]:
      return False
    d = self.queue_of(n, ring)[0];link = _link_of(n, d["dest"])
    if link is None:
      self.queue_of(n,ring).pop(0);self.delivered.append(d)
      if ring<self.dim:
        self.owed_credit(n,ring)
      return True
    if self.credits[(n,link)]<1:
      assert self.blocked_flag[(n,ring)]==0;assert len(self.waiters[(n,link)])<self.dim+1
      self.waiters[(n, link)].append((ring, 0, link));self.blocked_flag[(n, ring)] = 1;self.stats["parks"] += 1
      self.stats["waiter_max"] = max(self.stats["waiter_max"],
                     len(self.waiters[(n,link)]))
      return False
    credit_reg=self.credits[(n,link)];self.queue_of(n,ring).pop(0);self._enqueue(n,link,d)
    self.credits[(n, link)] = credit_reg - 1;d["debits"] += 1;assert d["debits"] == 1
    if ring<self.dim:
      self.owed_credit(n,ring)
    self.transport(n,link);return True
  def run(self,max_rounds=100000):
    for rnd in range(max_rounds):
      if self.mailbox_delay and rnd%self.mailbox_delay==self.mailbox_delay-1:
        for n in self.nodes:
          for l in range(self.dim):
            self.consume_mailbox(n,l)
      progress=False
      for n in self.nodes:
        for ring in range(self.dim+1):
          if self.forward_head(n,ring):
            progress=True
      self.check_credits()
      if all(not v for v in self.inb.values()) and \
       all(not v for v in self.src.values()) and \
       all(o==0 for o in self.out_occ.values()):
        for n in self.nodes:
          for l in range(self.dim):
            self.consume_mailbox(n,l)
        assert all(v==0 for v in self.blocked_flag.values());assert all(not v for v in self.waiters.values());return
      assert progress or any(self.blocked_flag.values()),\
        "deadlock: no progress, no park"
    raise AssertionError("did not quiesce")
def rout_c(seed):
  rng=_random.Random(seed^0x726f757465)
  for _ in range(4000):
    x,tid,h=rng.getrandbits(256),rng.getrandbits(97),rng.getrandbits(128)
    w=[x&_M64,(x>>64)&_M64,(x>>128)&_M64,
      (x>>192)&_M64,tid&_M64,(tid>>64)&_M64,
      h&_M64,(h>>64)&_M64]
    dest,slot=w[7]>>24,((w[7]&0xFFFFFF)<<31)|(w[6]>>33);spare=w[6]&((1<<33)-1)
    assert dest==h>>88 and dest<(1<<40);assert slot==(h>>33)&((1<<55)-1)
    assert (dest<<88)|(slot<<33)|spare==h;assert sum(w[i]<<(64*i) for i in range(4))==x
  assert ((1<<128)-1)>>88==(1<<40)-1;h=(1<<33)-1
  assert h>>88==0 and (h>>33)&((1<<55)-1)==0
  for _ in range(2000):
    cur,dest=rng.getrandbits(40),rng.getrandbits(40);node,hops,last=cur,0,-1
    while True:
      link=_link_of(node,dest)
      if link is None:
        break
      assert link>last and 0<=link<40;node^=1<<link;last,hops=link,hops+1
    assert node == dest and hops == bin(cur ^ dest).count("1") <= 40
  assert _link_of(0,1<<39)==39 and _link_of(5,5) is None
  for ring in range(41):
    for head in (0,1,255):
      for link in range(40):
        e=(head<<8)|ring|(link<<16);assert e&0x3F==ring;assert (e>>8)&0xFF==head
        assert (e>>16)&0x3F==link
  sim=_RouteSim();sent=0
  for i in range(400):
    src,dest=rng.randrange(16),rng.randrange(16)
    if len(sim.src[src])<sim.cap:
      sim.src[src].append(dict(dest=dest,debits=0,id=i));sent+=1
  sim.check_credits();sim.run();assert len(sim.delivered)==sent;sim.check_credits()
  assert sim.stats["parks"] == sim.stats["resumes"];sim3 = _RouteSim(dim=4, cap=4, batch=2);sent3 = 0
  for n in sim3.nodes:
    for i in range(4):
      sim3.src[n].append(dict(dest=15,debits=0,id=(n,i)));sent3+=1
  sim3.run();assert len(sim3.delivered) == sent3;assert sim3.stats["parks"] > 0
  assert sim3.stats["resumes"] == sim3.stats["parks"];sim3.check_credits()
  sim4=_RouteSim(dim=4,cap=4,batch=2,mailbox_delay=7);sent4=0
  for n in sim4.nodes:
    for i in range(4):
      sim4.src[n].append(dict(dest=15,debits=0,id=(n,i)));sent4+=1
  sim4.run();assert len(sim4.delivered) == sent4;assert sim4.stats["parks"] > 0
  assert sim4.stats["resumes"] == sim4.stats["parks"];assert sim4.stats["max_out_occ"] <= sim4.cap
  sim4.check_credits();sim2=_RouteSim();sim2.credits[(0,0)]=sim2.cap-5
  sim2.return_credits(1,0,3,deliver=False);sim2.return_credits(1,0,2,deliver=False)
  before=sim2.credits[(0,0)];sim2.consume_mailbox(1,0);assert sim2.credits[(0,0)]==before+5
  sim2.consume_mailbox(1,0);assert sim2.credits[(0,0)]==before+5
  return {"descriptor_cases": 4002, "routes_dim40": 2000,
      "waiter_pack_cases": 41 * 3 * 40,
      "random_delivered": sent, "random_parks": sim.stats["parks"],
      "contention_delivered": sent3,
      "contention_parks": sim3.stats["parks"],
      "delayed_mailbox_delivered": sent4,
      "delayed_mailbox_parks": sim4.stats["parks"],
      "max_out_occ_delayed": sim4.stats["max_out_occ"],
      "mailbox_overwrite": True}
def prf_c(seed):
  import hashlib,random;rng=random.Random(seed^0x505246)
  r=0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551;K=1<<28
  def step_input(sd,j,u):
    assert 0 <= j < K and 0 <= u < 4;return sd + bytes([0x01]) + j.to_bytes(4, "little") + bytes([u])
  def trail_id(node,walker,counter):
    assert 0<=node<(1<<40) and 0<=walker<(1<<16);assert 0<=counter<(1<<40)
    return (1<<127)|node|(walker<<40)|(counter<<56)
  def trail_input(sd,tid,v):
    assert tid >> 127 == 1 and 0 <= v < 4;return sd + bytes([0x02]) + tid.to_bytes(16, "little") + bytes([v])
  def coeffs(inp):
    out=hashlib.shake_256(inp).digest(128)
    return (int.from_bytes(out[:64], "little") % r,
        int.from_bytes(out[64:], "little") % r)
  sd=bytes(rng.randrange(256) for _ in range(32));assert len(step_input(sd,K-1,3))==38<136
  assert len(trail_input(sd,trail_id((1<<40)-1,(1<<16)-1,
                    (1<<40)-1),3))==50<136
  tid=trail_id((1<<40)-1,(1<<16)-1,(1<<40)-1);assert tid&((1<<40)-1)==(1<<40)-1
  assert (tid>>40)&0xFFFF==(1<<16)-1;assert (tid>>56)&((1<<40)-1)==(1<<40)-1
  assert tid>>96==(1<<31);inputs=set();pairs=set();cases=0
  for _ in range(256):
    j,u=rng.randrange(K),rng.randrange(4);inp=step_input(sd,j,u)
    if inp not in inputs:
      inputs.add(inp); pairs.add(coeffs(inp)); cases+=1
    tid2=trail_id(rng.randrange(1<<40),rng.randrange(1<<16),
            rng.randrange(1<<38))
    inp2=trail_input(sd,tid2,rng.randrange(4))
    if inp2 not in inputs:
      inputs.add(inp2); pairs.add(coeffs(inp2)); cases+=1
  assert len(pairs)==cases;assert len({step_input(sd,7,u) for u in range(4)})==4
  assert len({trail_input(sd,tid,v) for v in range(4)})==4
  assert step_input(sd,7,0)[32]!=trail_input(sd,tid,0)[32];thr=int(GG*(1<<128))
  assert 0<thr<(1<<128);assert abs(thr/(1<<128)-GG)<2**-128
  assert math.log2(2**37.5+2**26.8)<38<40;assert 2*95.5-513==-322.0;assert 28-4*256<-990
  assert 93.5-4*256<-925;assert (1<<512)//r>(1<<255)
  return {"step_input_bytes": 38, "trail_input_bytes": 50,
      "output_bytes": 128, "attempt_cap": 4,
      "seeded_cases": cases, "gate_threshold_bits": 128,
      "prf_price_per_call": 8448}
def coll_c(seed):
  import hashlib,random;rng=random.Random(seed^0xC0111510);r,G=_PR,_PG
  words=lambda x:[(x>>(64*i))&((1<<64)-1) for i in range(4)]
  def probe(table,ax,aid,st,cap=1024):
    aw,slot,pr,cm,ins=words(ax),0,0,0,0
    while pr<cap:
      pr+=1;rec=table[slot%len(table)];ins+=2
      if rec is None:
        table[slot%len(table)]=(ax,aid);return "inserted",pr,cm,ins
      sx,sid=rec;sw=words(sx);ins+=1;mism=None
      for i in range(4):
        ins+=1 if i==2 else 0;cm+=1;ins+=2
        if sw[i]!=aw[i]:mism=i;break
      if mism is None:
        if aid==sid:return "duplicate_self",pr,cm,ins
        if st[0]:return "suppressed_duplicate",pr,cm,ins
        st[0]=st[1]=True;st[2]=(ax,sid,aid);return "collision",pr,cm,ins
      ins+=4;slot+=1
    return "probe_cap_drop",pr,cm,ins
  gx=rng.getrandbits(220);gw=words(gx);al1,al2=gx^(1<<64),gx^(1<<192)
  assert words(al1)[0]==gw[0] and words(al2)[:3]==gw[:3]
  id_s=(1<<127)|111|(7<<40)|(3<<56);id_a=(1<<127)|222|(9<<40)|(5<<56);id_x=(1<<127)|333|(1<<40)
  base=[(al1,id_x),(al2,id_x+(1<<56)),(gx,id_s),None]+[None]*12
  for cap in (1,2):
    st=[False,False,None];assert probe(list(base),gx,id_a,st,cap)[0]=="probe_cap_drop"
    assert not st[1] and st[2] is None
  st=[False,False,None];table=list(base);out=probe(table,gx,id_a,st)
  assert out[0]=="collision" and out[1]==3 and out[2]==10;assert out[3]<=48 and st[1] and st[2]==(gx,id_s,id_a)
  assert table[2]==(gx,id_s);assert probe(table,gx,id_a+(1<<56),st)[0]=="suppressed_duplicate";st=[False,False,None]
  assert probe([(gx,id_s)]+[None]*15,gx,id_s,st)[0]=="duplicate_self";assert not st[1] and st[2] is None
  st=[False,False,None];t=[(al1,id_x),(al2,id_x+(1<<56)),None]+[None]*13
  assert probe(t,gx,id_a,st)[:2]==("inserted",3) and not st[1]
  nodes=1<<10;fwd=[False]*nodes;q=rng.sample(range(nodes),200);msgs=deliv=0
  while q:
    n=q.pop()
    if fwd[n]:continue
    fwd[n]=True
    if n==0:deliv+=1
    else:msgs+=1;q.append(n&(n-1))
  assert deliv==1 and msgs<=nodes-1
  sd=hashlib.shake_256(b"v24-collision-toy"
    +(seed&0xFFFFFFFF).to_bytes(4,"little")).digest(32)
  secret=rng.randrange(1,r);Q=_em(secret,G);K,dpb=64,1<<252;tid=lambda n,w,c:(1<<127)|n|(w<<40)|(c<<56)
  def coeffs(inp):
    o=hashlib.shake_256(inp).digest(128)
    return (int.from_bytes(o[:64],"little")%r,
        int.from_bytes(o[64:],"little")%r)
  def start(t):
    for v in range(4):
      a,b=coeffs(sd+b"\x02"+t.to_bytes(16,"little")+bytes([v]));P=_ea(_em(a,G),_em(b,Q))
      if P is not None:return a,b,P
    raise AssertionError("all-identity start")
  cache={}
  def entry(j,ovr):
    if j in ovr:return ovr[j]
    if j not in cache:
      for u in range(4):
        al,be=coeffs(sd+b"\x01"+j.to_bytes(4,"little")+bytes([u]));R=_ea(_em(al,G),_em(be,Q))
        if R is not None:cache[j]=(R,al,be);break
    return cache[j]
  RM=(1<<256)%_PP;RI=pow(1<<256,-1,_PP)
  def rewalk(t,ovr):
    a,b,P=start(t);Yc,flip,_=_pc(P[1]*RM%_PP)
    if flip:a,b=(-a)%r,(-b)%r
    P,steps,off=(P[0]*RM%_PP,Yc),0,None
    while P[0]>=dpb:
      j=off if off is not None else (P[0]&0xFFFFFFF)%K;off=None;tries=0
      while True:
        R,al,be=entry(j,ovr)
        if R[0]*RM%_PP!=P[0]:break
        j=(j+1)%K;tries+=1;assert tries<K
      S=_ea((P[0]*RI%_PP,P[1]*RI%_PP),R);a,b=(a+al)%r,(b+be)%r;XS=S[0]*RM%_PP;Yc,flip,_=_pc(S[1]*RM%_PP)
      if flip:a,b=(-a)%r,(-b)%r
      jn=(XS&0xFFFFFFF)%K
      if flip and jn==j:off=(jn+1)%K
      P,steps=(XS,Yc),steps+1;assert steps<=4096
    return P[0],a,b,steps
  def solve(notice,ovr):
    nx,i1,i2=notice;assert i1!=i2;x1,a1,b1,s1=rewalk(i1,ovr);x2,a2,b2,s2=rewalk(i2,ovr);assert x1==nx and x2==nx
    if (b1-b2)%r==0:return None,s1,s2
    rec=(-(a1-a2)*pow((b1-b2)%r,-1,r))%r;assert _em(rec,G)==Q;return rec,s1,s2
  idA=tid(12345,7,0);aA,bA,PA=start(idA);Yc,flip,_=_pc(PA[1]*RM%_PP)
  if flip:aA,bA=(-aA)%r,(-bA)%r
  PA=(PA[0]*RM%_PP,Yc);beta_c=12345;idB=None
  for c in range(64):
    cand=tid(54321,9,c);aB,bB,PB=start(cand);Yc,flip,_=_pc(PB[1]*RM%_PP)
    if flip:aB,bB=(-aB)%r,(-bB)%r
    PB=(PB[0]*RM%_PP,Yc)
    if PB[0]>=dpb and PB!=PA and (bB+beta_c-bA)%r:idB=cand;break
  assert idB is not None;alpha_c=((aA+bA*secret)-(aB+bB*secret)-beta_c*secret)%r;Rc=_ea(_em(alpha_c,G),_em(beta_c,Q))
  PBp=(PB[0]*RI%_PP,PB[1]*RI%_PP);PAp=(PA[0]*RI%_PP,PA[1]*RI%_PP)
  assert Rc is not None and Rc[0]*RM%_PP!=PB[0] and _ea(PBp,Rc)==PAp;ovr={(PB[0]&0xFFFFFFF)%K:(Rc,alpha_c,beta_c)}
  rec,sa,sb=solve((rewalk(idA,ovr)[0],idA,idB),ovr);assert rec==secret and sb==sa+1
  for log2n,bound in ((91.77,27.54),(93.5,31.0)):
    pairs=2*log2n-1;assert abs(pairs-95-(87.54 if log2n<92 else 91.0))<0.01;assert pairs-95-64+4<bound+0.01
  assert 16*16==256 and 31+math.log2(7)-math.log2(1000)<24;notice=16+32+40*128+32;assert notice<2**13<2**20
  per_iter=2**16*1024+2*2**21;rw_e=37+math.log2(per_iter)-math.log2(1000)
  rw_w=46.7+math.log2(per_iter)-math.log2(1000);assert rw_e<54 and rw_w<63 and 126.05-54>72
  assert math.log2(1+2**(54-126.137))<1e-18;assert 40+7-math.log2(1000)<38
  return {"alias_before_genuine_probes":3,"prefix_never_stops":True,
   "notice_bytes":64,"notice_instr_bound":notice,
   "forwarding_messages_bound_log2":40,"toy_recovery_steps":[sa,sb],
   "toy_recovered":True,"compared_alias_log2_cap":31.0,
   "rewalk_expected_equiv_log2":round(rw_e,2),
   "rewalk_worst_equiv_log2":round(rw_w,2)}
def pre_c(seed):
  import random;rng=random.Random(seed^0x9E37);G=_PG;r=_PR
  def shamir(a,b,Q):
    tab=[None,G,Q,_ea(G,Q)];acc=None
    for i in range(255,-1,-1):
      acc=_ea(acc,acc);acc=_ea(acc,tab[((a>>i)&1)|(((b>>i)&1)<<1)])
    return acc
  cases=0
  for Q in (G,_em(r-1,G),_em(12345,G)):
    for a,b in ((0,0),(0,1),(1,0),(1,1),(r-1,r-1),
          (rng.randrange(r),rng.randrange(r))):
      assert shamir(a,b,Q)==_ea(_em(a,G),_em(b,Q));cases+=1
  assert shamir(0,0,G) is None;per_bit=4*130+6*118+12*130+3*118+32;attempt=256*per_bit+8448+8192+64+8
  entry=4*attempt+66128;assert (per_bit,attempt,entry)==(3174,829256,3383152)
  assert entry<2**22 and attempt+66128<2**20;assert 34/16==2.125 and (2**55)%16==0 and (81*256)%16==0
  e,K=2**40-1,2**28;bcast=e*K*4.125+e*(K//2**16)*64+e*256;nodes,chunks=64,8;got={0:set(range(chunks))};desc=0
  for n in range(1,nodes):
    par=n&(n-1);got[n]=set(got[par]);desc+=chunks;assert got[n]==set(range(chunks))
  assert desc==(nodes-1)*chunks;zero=2**95*2.125
  rest=(2**40*(81*256+2**24//64+2**18//64)*2.125+2**40*32
+2**40*4096+2**56*8+K*entry+8192+bcast)
  tot=math.log2((zero+rest)/1000);assert 86.12<tot<86.2 and abs(tot-86.121679)<1e-6,tot
  return {"shamir_cases":cases,"entry_worst_instr":entry,
   "entry_cap":2**22,"broadcast_instr_log2":round(math.log2(bcast),3),
   "zeroing_per_store":2.125,"preproc_equiv_log2":round(tot,6)}
def ctr_c(seed):
  import random,struct as st;rng=random.Random(seed^0xC07)
  cases=[(0,0,0),(2**40-1,2**16-1,2**40-1)]+[(rng.getrandbits(40),
   rng.getrandbits(16),rng.getrandbits(40)) for _ in range(256)]
  for node,walk,ctr in cases:
    i=node|(walk<<40)|(ctr<<56)|(1<<127);assert i&(2**40-1)==node and (i>>40)&0xffff==walk
    assert (i>>56)&(2**40-1)==ctr and i>>96==1<<31
  assert 2**37.5+2**26.8<2**38<2**40;E=int(2**46.7); assert E<2**47 and 2**73.5/E<2**27<2**64<2**73.5;h=0
  for _ in range(300): h=(h+1)&255
  assert h==44 and 41<256 and 1024<2**11;assert ((2**55-1)+1024)&(2**55-1)==1023
  for base in (0,2**64-10,2**63,rng.getrandbits(64)):
    for d in (0,1,64,256):
      assert ((base+d)%2**64-base)%2**64==d
  off=2**28-1; assert off<2**28;rec=st.pack("<32s32sQ8s",b"\xff"*32,b"\x01"*32,off,b"\0"*8)
  assert len(rec)==80 and st.unpack("<32s32sQ8s",rec)[2]==off
  assert len(st.pack("<32s16s16s",b"\0"*32,b"\0"*16,b"\0"*16))==64
  assert len(st.pack("<32s16sQQ",b"\0"*32,b"\0"*16,0,0))==64
  for ring,head,link in [(0,0,0),(40,255,39),(40,0,0)]:
    e=ring|(head<<8)|(link<<16);assert e&0x3f==ring and (e>>8)&0xff==head and e>>16==link
  return {"trail_id_cases":len(cases),"epoch_E_log2":round(math.log2(E),4),
   "mailbox_wrap_exact":True,"layouts_bytes":[80,64,64]}
def heur_c(seed):
  rng=_random.Random(seed^0xBE57);p=_PP;RM=(1<<256)%p;N=16384;P=_em(rng.randrange(1,_PR),_PG)
  flip=dp=js=0;lo=[0]*16;hi=[0]*16;xs=set()
  for _ in range(N):
    X=P[0]*RM%p;Y=P[1]*RM%p;xs.add(X);j=X&(2**28-1);flip+=Y&1;dp+=X<1<<248;js+=j;lo[j&15]+=1;hi[j>>24]+=1;P=_ea(P,_PG)
  chi=lambda b:sum((c-N//16)**2/(N//16) for c in b);assert len(xs)==N and abs(flip/N-.5)<.02 and 32<=dp<=96
  assert chi(lo)<45 and chi(hi)<45 and abs(js/N/2**28-.5)<.012;assert score(PS+2)-score(PS)<.0039
  assert score(PS+2)<126.05;assert 126.05-score(PS)>.012
  return {"points":N,"flip_rate":round(flip/N,4),
   "dp_scaled_count":dp,"dp_scaled_expected":64,
   "chi2_partition_lo":round(chi(lo),1),
   "chi2_partition_hi":round(chi(hi),1)}
def gate_c(seed):
  emin=math.sqrt(math.pi/2)*math.erf(CK/math.sqrt(2));opened=LSN+math.log2(emin);step=opened+math.log2(PS/1000)+WB
  assert step>126.05;routing=opened-36+math.log2(PD/1000);starts=math.log2(2**(opened-36)+2**(opened-46.7)+2**56)
  restart=starts+20-math.log2(1000);aux=[86.2,math.log2(1.024),54,56,92+math.log2(PS/1000)]
  tot=math.log2(sum(2**v for v in aux+[step+math.log2(GG),
   routing+math.log2(GG),restart+math.log2(GG)]))
  unscaled=math.log2(sum(2**v for v in aux+[step+math.log2(GG),
   routing,restart]))
  assert abs(opened-127.825657)<1e-6 and abs(step-127.394066)<1e-6
  assert abs(routing-95.154493)<1e-6 and abs(restart-101.860739)<1e-6
  assert abs(tot-126.037576)<1e-6 and tot<126.05 and unscaled-tot<1e-7
  return {"opened_step_work_log2":round(step,6),
   "expected_total_log2":round(tot,6),"unscaled_aux_delta":round(unscaled-tot,9)}
def reg_c(seed):
  facts=[]
  for text,n,nd,inp in ((MMS,125,21,8),(MSS,113,17,4)):
    (prog,labels)=_pa(text); ops={op for op,_ in prog}
    regs={a for _,args in prog for a in args if a.startswith("x") and a[1:].isdigit()}
    writes={args[0] for op,args in prog if op not in ("cbz","cbnz","tbz","b","b.lo","b.cc","cmp")}
    assert len(prog)==n and len(regs)==nd and not ops&{"bl","ret"};assert "x17" not in regs
    assert not writes&{f"x{i}" for i in range(inp)};assert not writes&{"x18","x19"}
    if inp==4:
      assert not writes&{"x4","x5","x6","x7"}
    pool={int(r[1:]) for r in regs};live_across=[r for r in range(31) if r not in pool][:4];assert len(live_across)==4
    assert not writes&{f"x{i}" for i in live_across};facts.append((n,nd))
  live=[16+0+2+5+1,21+3,21+6,21+6+4,21+6+4,17+6+4,21+6+4];assert live==[24,24,27,31,31,27,31] and max(live)==31
  _pool={int(a[1:]) for _,args in _pa(MMS)[0] for a in args
     if a.startswith("x") and a[1:].isdigit()}
  assert 22 not in _pool and len([r for r in range(31) if r not in _pool])==10
  _A,_B,_O={0,1,2,3},{4,5,6,7},{12,8,9,10};_T={13,14,15,16}|_O;_lam={13,14,15,16}
  _L,_SCR,_C,_PTR={17,28,29,30},{11,20,21},{18,19},{22,23,24,25,26,27}
  _sites={"acc":((_A,_B,_T,_O,_L),(_O,_B,(_T-_O)|_A,_A,_L)),
   "inv_dx":((_A,_B,_lam|_L,_L,set()),(_O,_B,_lam|_L,_L,set())),
   "lambda":((_A,_L,_B|_lam,_lam,_O),(_B,_L,_O|_lam,_lam,_A)),
   "Y":((_lam,_B,_A|_L,_L,_O),(_lam,_O,_B|_L,_L,_A))}
  for _nm,_par in _sites.items():
    for _a,_b,_t,_out,_live in _par:
      _parts=[_a,_b,_t,_SCR,_C];_pl=set().union(*_parts)
      assert [len(_x) for _x in _parts]==[4,4,8,3,2] and len(_pl)==21
      assert sum(map(len,_parts))==21 and _out<_t and len(_out)==4
      assert not _pl&_PTR and 22 not in _pl and not _live&(_pl|_PTR)
      assert len(_pl|_PTR|_live)==(27 if _nm=="inv_dx" else 31)
      if _nm!="inv_dx": assert _pl|_PTR|_live==set(range(31))
  _acc=_sites["acc"];assert _acc[0][3]==_acc[1][0] and _acc[1][3]==_acc[0][0]
  assert _acc[0][0]!=_acc[1][0] and _acc[0][0]!=_acc[0][3]
  for _i in (0,1):
    assert set().union(*_acc[_i][:3],_SCR,_C)==_pool;assert _sites["lambda"][_i][4]==_acc[_i][3]==_sites["Y"][_i][4]
    assert _sites["inv_dx"][_i][3]==_acc[_i][4]==_L
  assert _sites["lambda"][0][3]==_sites["lambda"][1][3]==_lam
  assert math.lcm(2,4)==4 and math.lcm(16,4)==16 and 16%4==0 and (2**16)%16==0
  assert abs((128*109+256*(64+31+7/3))/2**16-0.593099)<1e-6;assert 384*112+20<0.8*2**16
  assert abs(PS-(642.333333+89.9375+0.8+1.5+0+6))<1e-6
  return {"mul_sqr_static_regs":facts,"live_sets":live,"dy_ptr":"x22","spill_itemised":0,
      "spill_allowance_kept":6,"renaming_period":2,"body_period":4}
def deg_c(seed):
  import math;epoch=2**36/2**46.7; l4=3/(4*2**56)*2**46.7/2; w=epoch+l4
  assert abs(epoch-2**-10.7)<1e-12 and abs(math.log2(1+w)-0.0017)<3e-5
  cold=0.390531*((1-math.exp(-8))-(1-math.exp(-8*(1-w)**2)));assert 0<cold<3e-6<2.5e-4
  assert 91.827+20-10-256<-154 and 28+math.log2(829256)-10-256<-218;assert 129.5+1-256<-125
  return {"epoch_discard_frac":round(epoch,6),"waste":round(w,6),
      "cold_loss":cold}
def read_seed():
  try:
    data = sys.stdin.read();return int(json.loads(data)["seed"])
  except Exception:
    try:
      return int(sys.argv[1])
    except Exception:
      return 20261223
if __name__ == "__main__":
  print(json.dumps(checks(read_seed())))
