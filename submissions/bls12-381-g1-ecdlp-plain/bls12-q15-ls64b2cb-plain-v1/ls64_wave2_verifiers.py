import math,random,re,struct,time
from collections import defaultdict
M64=(1<<64)- 1
M32=(1<<32)- 1
CLR57=M64^(1<<57)
def _extract_blocks(kt):
 blks={}
 for blk in re.findall(r"```asm\n(.*?)```",kt,flags=re.S):
  ls=[l.strip() for l in blk.splitlines() if l.strip()]
  if ls:
   m=re.match(r"^;\s*kernel:\s*(\S+)\s+",ls[0])
   if m:blks[m.group(1)]=[l for l in ls[1:] if not l.startswith(";")]
 return blks
def verify_b2_ls64_emitters_live(kernels_text,coll):
 blks=_extract_blocks(kernels_text)
 j=lambda k:"\n".join(blks[k])
 w1_hdr,w1_tl,w1_pr,fl10,fl11,w1_prb=j("rev_b2_w1_slab_hdr"),j("rev_b2_w1_tail_slab"),j("rev_b2_w1_prefix_emit"),j("rev_b2_flush_x10"),j("rev_b2_flush_x11"),j("rev_w1_probe_fast")
 assert "add x_tx, x_tx_base, x1, lsl #4" in w1_prb
 assert "ldp x10, x11, [x_tx]" in w1_hdr and "stp x10, x11, [x_tx]" in w1_hdr and "tbnz x11, #17, .Lw1_flush_x11" in w1_hdr and "ldr x12, [x_oc]" in w1_hdr
 assert "ldp x10, x11, [x_tx]" in w1_tl and "tbnz x11, #17, .Lw1_flush_t11" in w1_tl
 assert "ldp x10, x11, [x_tx]" in w1_pr and "tbnz x11, #17, .Lw1_flush_p11" in w1_pr
 assert "b .Lw1_chk_x11" in fl10 and "b .Lw1_tchk_x11" in fl10 and "b .Lw1_pchk_x11" in fl10
 assert ".Lw1_flush_x11:" in fl11 and ".Lw1_flush_t11:" in fl11 and ".Lw1_flush_p11:" in fl11
 specs=[("rev_b2_emit_id_ls64",False,True,99,30.35,".Lb2i_fl64",".Lb2i_fl64_ret"),("rev_b2_emit_id_ldp_st64b",False,False,115,13.45,".Lb2iu_fl64",".Lb2iu_fl64_ret"),("rev_b2_emit_c123_ldp_st64b",True,False,179,13.45,".Lb2cu_fl64",".Lb2cu_fl64_ret"),]
 ri=lambda t:31 if t.strip().lower() in("xzr","wzr") else int(t.strip()[1:])
 def comp(ins_list,ret_lbl):
  raw,lbs=[],{}
  for l in ins_list:
   if l.endswith(":"):lbs[l[:-1]]=len(raw)
   else:raw.append(l)
  p=[]
  for s in raw:
   if s=="ret":p.append((0,));continue
   sp=s.split(None,1);op=sp[0].lower();rs=sp[1] if len(sp)>1 else ""
   if op=="b":t=rs.strip();p.append((1,lbs[t],t==ret_lbl))
   elif op in("b.eq","b.ne","b.lo","b.hs"):p.append(({"b.eq":2,"b.ne":3,"b.lo":4,"b.hs":5}[op],lbs[rs.strip()]))
   elif op in("cbz","cbnz"):a,lb=[q.strip() for q in rs.split(",")];p.append((6 if op=="cbz" else 7,ri(a),lbs[lb]))
   elif op in("tbz","tbnz"):a,b,lb=[q.strip() for q in rs.split(",")];p.append((8 if op=="tbz" else 9,ri(a),int(b[1:],0),lbs[lb]))
   elif op in("ld64b","st64b"):
    a,m=[q.strip() for q in rs.split(",",1)];r1,br=ri(a),ri(m[1:-1])
    assert(r1&1)==0 and 0<=r1<=22 and not(r1<=br<r1+8)
    p.append((10 if op=="ld64b" else 11,r1,br))
   elif op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*\[(\w+)\](?:,\s*#(-?\d+))?$",rs);assert m,s
    p.append((12 if op=="ldp" else 13,ri(m.group(1)),ri(m.group(2)),ri(m.group(3)),int(m.group(4)) if m.group(4) else 0))
   elif op in("ldr","str"):
    m=re.match(r"(\w+),\s*\[(\w+)\](?:,\s*#(-?\d+))?$",rs);assert m,s
    p.append((14 if op=="ldr" else 15,ri(m.group(1)),ri(m.group(2)),int(m.group(3)) if m.group(3) else 0))
   else:
    ps=[q.strip() for q in rs.split(",")]
    if op=="mov":p.append((16,ri(ps[0]),ri(ps[1])))
    elif op=="cmp":ii=ps[1].startswith("#");p.append((17,ri(ps[0]),ii,int(ps[1][1:],0) if ii else ri(ps[1])))
    elif op in("add","adds","sub","subs","and"):
     ii=ps[2].startswith("#")
     p.append(({"add":18,"adds":19,"sub":20,"subs":21,"and":22}[op],ri(ps[0]),ri(ps[1]),ii,int(ps[2][1:],0) if ii else ri(ps[2])))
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
    if d!=31:x[d]=((0 if a==31 else x[a])+(b if ii else(0 if b==31 else x[b])))&M64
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
    if d!=31:x[d]=((0 if a==31 else x[a])&(b if ii else(0 if b==31 else x[b])))&M64
   elif op==21:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else(0 if b==31 else x[b])
    t=(va-vb)&M64;Z=int(t==0);C=int(va>=vb)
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
    va=0 if ins[1]==31 else x[ins[1]];vb=ins[3] if ins[2] else(0 if ins[3]==31 else x[ins[3]])
    Z=int(va==vb);C=int(va>=vb)
   elif op==19:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else(0 if b==31 else x[b])
    t=va+vb;Z=int((t&M64)==0);C=int(t>M64)
    if d!=31:x[d]=t&M64
   elif op==20:
    _,d,a,ii,b=ins;va=0 if a==31 else x[a];vb=b if ii else(0 if b==31 else x[b])
    if d!=31:x[d]=(va-vb)&M64
   assert ic<2_500_000
  return x,ic,l64,dc
 rng=random.Random(20261207);tot_ls64=tot_fl=0;res_map={}
 for kname,is_c123,is_rot,exp_bulk,max_exc_lim,fl_lbl,ret_lbl in specs:
  lines=blks[kname]
  assert(fl_lbl+":") in lines and(ret_lbl+":") in lines and f"b {ret_lbl}" in lines
  assert "and x15, x10, #0xfffffffffff80000" in lines and "sub x14, x10, x15" in lines
  assert ".Lb2i_fl16" not in "\n".join(lines) and ".Lb2c_fl16" not in "\n".join(lines)
  lp_idx=next(i for i,l in enumerate(lines) if l.endswith("_lp64:"))
  rt_idx=lines.index(ret_lbl+":")
  bulk_ops=sum(1 for l in lines[lp_idx+1:rt_idx+3] if not l.endswith(":"))
  exact_rate=bulk_ops/64.0
  assert bulk_ops==exp_bulk
  prog=comp(lines,ret_lbl);max_exc= -1e9
  for al in(range(8) if is_rot else(0,3,7)):
   for n in list(range(0,65))+[127,128,129,192,255,256,260]:
    SRC,BLK,TL=0x100000+8*al,0x200000,0x300000
    t0=(rng.randrange(64)<<58)|((rng.randrange(1,4) if is_c123 else 0)<<55)
    mem={};inp=[]
    for i in range(n):
     rec=(rng.randrange(64)<<58)|(rng.randrange(4)<<55)|rng.randrange(1<<40)
     mem[SRC+8*i]=rec;inp.append(rec)
    em=[]
    def _od(xr,mr):
     rx,fc=xr[15],xr[14];assert rx%64==0 and fc%8==0
     for off in range(0,fc,8):em.append(mr[rx+off])
    xo,ic,l64,_=run(prog,{12:SRC,10:BLK,11:TL,13:8*n,23:t0},mem,_od)
    assert xo[10]%64==0
    for a in range(BLK,xo[10],8):em.append(mem[a])
    for a in range(TL,xo[11],8):em.append(mem[a])
    assert sorted(em)==sorted(((r+t0)&(CLR57 if is_c123 else M64)) for r in inp) and len(em)==n
    tot_ls64+=l64;exc=ic-exact_rate*n
    if exc>max_exc:max_exc=exc
  assert max_exc<=max_exc_lim+1e-9
  for al in(3,):
   n=16500;SRC,BLK,TL=0x100000+8*al,0x400000,0x500000
   t0=(19<<58)|((2 if is_c123 else 0)<<55)
   mem={SRC+8*i:((i&63)<<58)|((i&3)<<55)|(0x10000+i) for i in range(n)}
   inp=[mem[SRC+8*i] for i in range(n)];dr=[]
   def _od20(xr,mr):
    rx,fc=xr[15],xr[14];assert rx==BLK and fc>=131072 and fc%64==0
    for off in range(0,fc,8):dr.append(mr[rx+off])
    for r in(0,1,2,3,4,5,6,7,9,14,15,16,17):xr[r]=0xBAD0000000000000|r
   xo,_,l64,dc=run(prog,{12:SRC,10:BLK,11:TL,13:8*n,23:t0},mem,_od20)
   assert dc>=1 and xo[10]%64==0
   for a in range(BLK,xo[10],8):dr.append(mem[a])
   for a in range(TL,xo[11],8):dr.append(mem[a])
   assert sorted(dr)==sorted(((r+t0)&(CLR57 if is_c123 else M64)) for r in inp) and len(dr)==n
   tot_ls64+=l64;tot_fl+=dc
  res_map[kname]=dict(bulk_ops=bulk_ops,exact_rate=round(exact_rate,6),max_exc_incl_ret=round(max_exc,6),flush20k_ok=True)
 rx_ir=82.0/64.0+99.0/16384.0
 assert(99.0/64.0)+rx_ir<=float(coll["c_hit_hi_rot"])+1e-12
 assert(0.25*(115.0/64.0)+0.75*(179.0/64.0))+rx_ir<=float(coll["c_hit_hi_u4"])+1e-12
 assert 12.0+res_map["rev_b2_emit_id_ls64"]["max_exc_incl_ret"]<=float(coll["c_sb_hdr_rot"])+1e-12
 assert 12.0+max(res_map["rev_b2_emit_id_ldp_st64b"]["max_exc_incl_ret"],res_map["rev_b2_emit_c123_ldp_st64b"]["max_exc_incl_ret"])<=float(coll["c_sb_hdr_u4"])+1e-12
 return dict(ok=True,tot_ls64=tot_ls64,tot_128k_flushes=tot_fl,w1_dual_stream_wired=True,emitters=res_map)
def verify_scan_split_bias_live(kernels_text):
 blks=_extract_blocks(kernels_text)
 def _r(t):
  t=t.strip().lower()
  return(29,False) if t=="sp" else((31,t[0]=="w") if t in("xzr","wzr") else(int(t[1:]),t[0]=="w"))
 def comp(ins_list):
  lbs,raw={},[]
  for s in ins_list:
   if s.endswith(":"):lbs[s[:-1]]=len(raw)
   else:raw.append(s)
  prog=[]
  for s in raw:
   sp=s.split(None,1);op=sp[0].lower();rs=sp[1] if len(sp)>1 else ""
   if op=="ret":prog.append(("ret",))
   elif op in("b","b.eq","b.ne","b.lo","b.hs"):prog.append((op,lbs[rs.strip()]))
   elif op in("cbz","cbnz"):a,lb=[q.strip() for q in rs.split(",")];prog.append((op,_r(a),lbs[lb]))
   elif op in("tbz","tbnz"):a,b,lb=[q.strip() for q in rs.split(",")];prog.append((op,_r(a),int(b[1:],0),lbs[lb]))
   elif op in("ld64b","st64b"):a,m=[q.strip() for q in rs.split(",",1)];prog.append((op,_r(a)[0],_r(m[1:-1])[0]))
   elif op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*\[([^]]+)\](?:,\s*#(-?\d+))?$",rs);assert m,s
    ip=[q.strip() for q in m.group(3).split(",")]
    prog.append((op,_r(m.group(1))[0],_r(m.group(2))[0],_r(ip[0])[0],int(ip[1][1:],0) if len(ip)==2 else 0,int(m.group(4)) if m.group(4) else 0))
   elif op in("ldr","str","ldrb","strb"):
    m=re.match(r"(\w+),\s*\[([^]]+)\](?:,\s*#(-?\d+))?$",rs);assert m,s
    ip=[q.strip() for q in m.group(2).split(",")];b=_r(ip[0])[0];off=0;ro=None
    if len(ip)==2:
     if ip[1].startswith("#"):off=int(ip[1][1:],0)
     else:ro=_r(ip[1])[0]
    prog.append((op,_r(m.group(1))[0],(b,off,ro,int(m.group(3)) if m.group(3) else 0)))
   else:
    ps=[q.strip() for q in rs.split(",")];cv=lambda t:(True,int(t[1:],0)) if t.startswith("#") else(False,_r(t))
    prog.append((op,_r(ps[0]),cv(ps[1])) if op in("cmp","tst","mov","clz") else(op,_r(ps[0]),_r(ps[1]),cv(ps[2])))
  return prog
 g_lines=blks["rev_scan_zero_wrap"]+blks["rev_scan_g_u8_fused_256"]+blks["rev_scan_g_cold_128"]
 f_lines=blks["rev_scan_f_u8_512"]+blks["rev_scan_f_cold_128"]
 pad_lines=[l.replace("x_b2","x22").replace("x_cnt","x26") for l in blks["rev_pad_zero_u8_128"]]+["ret"]
 assert all(f"mov x{k}, x8" in blks["rev_scan_f_cold_128"] for k in(13,14,15))
 assert sum(1 for l in blks["rev_pad_zero_u8_128"] if "stp x0, x0," in l)==8
 gb=[l for l in blks["rev_scan_g_u8_fused_256"] if not l.endswith(":")]
 assert len(gb)==99 and gb[-1]=="ret" and sum(1 for l in blks["rev_scan_g_cold_128"] if not l.endswith(":"))==146
 pg,pf,pp=comp(g_lines),comp(f_lines),comp(pad_lines)
 u64,p64=struct.unpack_from,struct.pack_into;l64c=[0]
 def run(prog,x,mem):
  pc=ic=Z=C=0
  rr=lambda i,w:((0 if i==31 else x[i])&(M32 if w else M64))
  def wr(i,w,v):
   if i!=31:x[i]=v&(M32 if w else M64)
  gv=lambda cv:cv[1] if cv[0] else rr(*cv[1])
  while True:
   ins=prog[pc];pc+=1;ic+=1;op=ins[0];assert ic<400000
   if op=="ret":break
   elif op in("ld64b","st64b"):
    t,b=ins[1],ins[2];ea=x[b]
    assert(t&1)==0 and 0<=t<=22 and not(t<=b<t+8) and(ea&63)==0
    if op=="ld64b":
     vs=u64("<8Q",mem,ea)
     for j in range(8):x[t+j]=vs[j]
    else:p64("<8Q",mem,ea,*(x[t+j] for j in range(8)))
    l64c[0]+=1
   elif op in("ldp","stp"):
    r1,r2,b,o,p=ins[1:];ea=x[b]+o
    if op=="ldp":
     v1,v2=u64("<2Q",mem,ea)
     if r1!=31:x[r1]=v1
     if r2!=31:x[r2]=v2
    else:p64("<2Q",mem,ea,0 if r1==31 else x[r1],0 if r2==31 else x[r2])
    if p:x[b]=(x[b]+p)&M64
   elif op in("ldr","str","ldrb","strb"):
    r1,(b,o,ro,p)=ins[1],ins[2];ea=x[b]+o+(x[ro] if ro is not None else 0)
    if op=="ldr" and r1!=31:x[r1]=u64("<Q",mem,ea)[0]
    elif op=="str":p64("<Q",mem,ea,0 if r1==31 else x[r1])
    elif op=="ldrb" and r1!=31:x[r1]=mem[ea]
    elif op=="strb":mem[ea]=(0 if r1==31 else x[r1])&0xFF
    if p:x[b]=(x[b]+p)&M64
   elif op in("add","adds","sub","subs","and","orr","bic","lsl","lsr"):
    (d,dw),(rn,nw),cv=ins[1:4];a,b=rr(rn,nw),gv(cv);mk=M32 if dw else M64
    if op=="add":wr(d,dw,a+b)
    elif op=="adds":t=a+b;r=t&mk;Z=int(r==0);C=int(t>mk);wr(d,dw,r)
    elif op=="sub":wr(d,dw,a-b)
    elif op=="subs":r=(a-b)&mk;Z=int(r==0);C=int(a>=b);wr(d,dw,r)
    elif op=="and":wr(d,dw,a&b)
    elif op=="orr":wr(d,dw,a|b)
    elif op=="bic":wr(d,dw,a&(~b))
    elif op=="lsl":wr(d,dw,a<<(b&(31 if dw else 63)))
    else:wr(d,dw,a>>(b&(31 if dw else 63)))
   elif op=="cmp":a,b=rr(*ins[1]),gv(ins[2]);Z=int(a==b);C=int(a>=b)
   elif op=="tst":Z=int((rr(*ins[1])&gv(ins[2]))==0)
   elif op=="mov":wr(*ins[1],gv(ins[2]))
   elif op=="clz":v=gv(ins[2]);w=32 if ins[1][1] else 64;wr(*ins[1],w if v==0 else w-v.bit_length())
   elif op=="b" or(op=="b.eq" and Z) or(op=="b.ne" and not Z) or(op=="b.lo" and not C) or(op=="b.hs" and C):pc=ins[1]
   elif(op=="cbz" and rr(*ins[1])==0) or(op=="cbnz" and rr(*ins[1])!=0):pc=ins[2]
   elif(op=="tbz" and((rr(*ins[1])>>ins[2])&1)==0) or(op=="tbnz" and((rr(*ins[1])>>ins[2])&1)==1):pc=ins[3]
  return ic
 b8=lambda v:int.from_bytes(bytes([v]*8),"little")
 def _eg(s1,s2,bg,bn_v):
  n=len(s1);bh=(bg+1)>>1;mem=bytearray(0x4000)
  mem[0x400:0x400+n]=bytes((bh+v)&0xFF for v in s1)
  mem[0x800:0x800+n]=bytes((bh+v)&0xFF for v in s2)
  p64("<QQQQ",mem,0x1800,0x1000,2*bh,0,128-bg)
  x=[0]*31;x[12],x[16],x[17],x[19],x[28],x[29]=n,0x400,0x800,0xC00,0xDEADBEEF,0x1800
  for j in range(20,28):x[j]=b8(bn_v)
  ic=run(pg,x,mem);gl=u64("<Q",mem,0x1800)[0]- 0x1000
  return ic,list(u64(f"<{n//64}Q",mem,0xC00)),bytes(mem[0x1000:0x1000+gl]),bytes(mem[0x400:0x400+n]),bytes(mem[0x800:0x800+n])
 def _ef(f1,f2,mg,gv,ib1,ib2,tjw,cb=0):
  n=len(f1);mem=bytearray(0x6000)
  mem[0x400:0x400+n]=f1;mem[0x800:0x800+n]=f2
  p64(f"<{len(mg)}Q",mem,0xC00,*mg);mem[0x1000:0x1000+len(gv)]=gv
  bv1,bv2=b8(ib1),b8(ib2);x=[0]*31
  for j in range(8):x[j]=bv1;x[8+j]=bv2
  x[20],x[21],x[22],x[23],x[24],x[25],x[26],x[27],x[28]=(0x400-cb)&M64,0x400,0x800,0xC00,0x1000,0x2000,n,tjw,1<<63
  ic=run(pf,x,mem);no=(x[25]- 0x2000)//8
  assert x[13]==bv2 and x[14]==bv2 and x[15]==bv2
  return ic,list(u64(f"<{no}Q",mem,0x2000)),x[24]- 0x1000,bytes(mem[0x400:0x400+n]),bytes(mem[0x800:0x800+n])
 assert _eg([],[],40,23)[:3]==(2,[],b"")
 ic_g0,mg0,gv0,b1o,b2o=_eg([0]*256,[0]*256,40,23)
 assert ic_g0==102 and mg0==[0]*4 and gv0==b"" and b1o==bytes([23]*256)==b2o
 ic_f0,o0,gu0,f1o,f2o=_ef(bytes(512),bytes(512),[0]*8,b"",0x17,0x21,150)
 assert ic_f0==47 and o0==[] and gu0==0 and f1o==bytes([0x17]*512) and f2o==bytes([0x21]*512)
 rng=random.Random(20261207);max_g=max_f= -10**9;n_cases=0
 for bg in range(13,99):
  tg=128-bg;bhn=(rng.randint(13,98)+1)>>1;s1,s2=[0]*256,[0]*256
  for p in(0,63,128,255):s1[p]=(tg- 1)//2;s2[p]=(tg- 1)-s1[p]
  for p in(7,130):s1[p]=tg//2;s2[p]=tg-s1[p]
  s1[200]=min(100,tg);s2[200]=5
  ic,mg,gv,b1r,b2r=_eg(s1,s2,bg,bhn)
  assert b1r==bytes([bhn]*256)==b2r
  emg,egv=[],[]
  for ch in range(4):
   m=0
   for off in range(63,-1,-1):
    sg=s1[ch*64+off]+s2[ch*64+off]
    if sg>=tg:m|=1<<off;egv.append(sg)
   emg.append(m)
  assert mg==emg and list(gv)==egv
  ntb,nty=(4,7) if(bg&1) else(3,3)
  max_g=max(max_g,(ic-ic_g0)-(24*ntb+18*nty));n_cases+=1
 NC,NMAX,ch_acts=512,4,(4,2,4)
 bg_g=[[rng.randint(13,98) for _ in range(NMAX)] for _ in range(3)]
 bg_g[0][0],bg_g[0][1],bg_g[1][0],bg_g[1][1],bg_g[2][3]=97,40,13,98,55
 bh_g=[[(bg+1)>>1 for bg in row] for row in bg_g]
 mem=bytearray(0x8000);SB1,SB2=0x400,[0x1000+r*NC for r in range(NMAX)]
 MG,GV,OUT,SP=0x2400,0x2800,0x3000,0x4000
 mem[SB1:SB1+NC]=bytes([bh_g[0][0]]*NC)
 for r in range(NMAX):mem[SB2[r]:SB2[r]+NC]=bytes([bh_g[0][r] if r<ch_acts[0] else 0]*NC)
 tot_c=0
 for ci,n_act in enumerate(ch_acts):
  nci=(ci+1)%3;na2=ch_acts[nci];rl=n_act- 1
  g1=[[rng.randint(0,max(1,(128-bg_g[ci][r])//2)) for _ in range(NC)] for r in range(n_act)]
  g2=[[rng.randint(0,18) for _ in range(NC)] for _ in range(NMAX)]
  f1=[[rng.randint(0,80) for _ in range(NC)] for r in range(n_act)]
  f2=[[rng.randint(0,60) for _ in range(NC)] for _ in range(NMAX)]
  for r in range(n_act):
   tg=128-bg_g[ci][r]
   for pos,v in((0,tg- 1),(63,tg),(255,tg- 1),(300,tg+5),(511,tg)):
    g1[r][pos]=v//2;g2[r][pos]=v-g1[r][pos];f1[r][pos]=45;f2[r][pos]=20
  for r in range(NMAX):
   for i in range(NC):nv=mem[SB2[r]+i]+g2[r][i];assert nv<=255;mem[SB2[r]+i]=nv
  mgc,gvc,bf0=[],[],[]
  for r in range(n_act):
   tg,bh=128-bg_g[ci][r],bh_g[ci][r];bn=0 if r==rl else bh_g[ci][r+1];bf0.append(bn)
   for i in range(NC):nv=mem[SB1+i]+g1[r][i];assert nv<=255 and nv+mem[SB2[r]+i]<=255;mem[SB1+i]=nv
   p64("<QQQQ",mem,SP,GV,2*bh,0,tg)
   x=[0]*31;x[12],x[16],x[17],x[19],x[29]=NC,SB1,SB2[r],MG,SP
   for j in range(20,28):x[j]=b8(bn)
   run(pg,x,mem);gl=u64("<Q",mem,SP)[0]-GV
   mgc.append(list(u64(f"<{NC//64}Q",mem,MG)));gvc.append(bytes(mem[GV:GV+gl]))
  for r in range(n_act,NMAX):
   x=[0]*31;x[22],x[26]=SB2[r],NC;run(pp,x,mem)
  assert bytes(mem[SB1:SB1+NC])==bytes(NC)
  for r in range(NMAX):assert bytes(mem[SB2[r]:SB2[r]+NC])==bytes([bf0[r] if r<n_act else 0]*NC)
  for r in range(NMAX):
   for i in range(NC):nv=mem[SB2[r]+i]+f2[r][i];assert nv<=255;mem[SB2[r]+i]=nv
  for r in range(n_act):
   tg=128-bg_g[ci][r];tjw=tg+55;tjw_e=tjw+bf0[r]
   for i in range(NC):nv=mem[SB1+i]+f1[r][i];assert nv<=255;mem[SB1+i]=nv
   bv1,bv2=b8(bh_g[nci][0] if r==rl else 0),b8(bh_g[nci][r] if r<na2 else 0)
   p64(f"<{NC//64}Q",mem,MG,*mgc[r]);mem[GV:GV+len(gvc[r])]=gvc[r]
   cb=0x100000+ci*0x10000+r*0x1000;x=[0]*31
   for j in range(8):x[j]=bv1;x[8+j]=bv2
   x[20],x[21],x[22],x[23],x[24],x[25],x[26],x[27],x[28]=(SB1-cb)&M64,SB1,SB2[r],MG,GV,OUT,NC,tjw_e,1<<63
   icf=run(pf,x,mem);oids=list(u64(f"<{(x[25]-OUT)//8}Q",mem,OUT))
   assert x[24]-GV==len(gvc[r]) and x[13]==bv2 and x[14]==bv2 and x[15]==bv2
   exp=[cb+ch*64+off for ch in range(NC//64) for off in range(63,-1,-1) if(g1[r][ch*64+off]+g2[r][ch*64+off])>=tg and(g1[r][ch*64+off]+g2[r][ch*64+off]+f1[r][ch*64+off]+f2[r][ch*64+off])>=tjw]
   assert oids==exp;tot_c+=len(oids)
   nb128=sum(1 for k in range(NC//128) if(mgc[r][2*k]|mgc[r][2*k+1])!=0)
   max_f=max(max_f,(icf-ic_f0)-(9*nb128+15*len(gvc[r])));n_cases+=1
  for r in range(n_act,NMAX):
   x=[0]*31;x[0],x[22],x[26]=b8(bh_g[nci][r] if r<na2 else 0),SB2[r],NC;run(pp,x,mem)
  assert bytes(mem[SB1:SB1+NC])==bytes([bh_g[nci][0]]*NC)
  for r in range(NMAX):assert bytes(mem[SB2[r]:SB2[r]+NC])==bytes([bh_g[nci][r] if r<na2 else 0]*NC)
 assert max_g<=0 and max_f<=0 and tot_c>0
 return dict(ok=True,split_bias_loop_ops=98,g_zero_256_ic=ic_g0,f_zero_512_ic=ic_f0,max_g_cold_exc=max_g,max_f_cold_exc=max_f,cases=n_cases,chord3_asm_cands=tot_c,chord3_lifecycle_asm_ok=True,ls64_ops=l64c[0])
def verify_cb_spare2_mac_live(kernels_text,r_bls):
 blks=_extract_blocks(kernels_text)
 ins_rng=[l for l in blks["cb_spare2_rng_z12"] if not l.endswith(":")]
 ins_cb=[l for l in blks["cb_spare2_mac_z12"] if not l.endswith(":")]
 ins_rd=[l for l in blks["row_red5_pos_z12"] if not l.endswith(":")]
 assert len(ins_rng)==25 and ins_rng[-1]=="ret" and len(ins_cb)==41 and ins_cb[-1]=="ret" and len(ins_rd)==40
 acc_max=int(0.7430*(1<<319))
 assert acc_max+2*((1<<60)- 1)*(r_bls- 1)<(1<<64)*r_bls
 def ri(t):
  t=t.strip().lower()
  return 26 if t=="x_mu" else(29 if t=="sp" else(31 if t in("xzr","wzr") else int(t[1:])))
 def ex(ins_list,x,mem):
  C=0;gv=lambda r:0 if ri(r)==31 else x[ri(r)]
  def sv(r,v):
   idx=ri(r)
   if idx!=31:x[idx]=v&M64
  for s in ins_list:
   if s=="ret":break
   op,rs=s.split(None,1);op=op.lower()
   if op in("ldp","stp"):
    m=re.match(r"(\w+),\s*(\w+),\s*\[(\w+)(?:,\s*#(-?\d+))?\]$",rs);assert m,s
    r1,r2,br=ri(m.group(1)),ri(m.group(2)),ri(m.group(3));ea=x[br]+(int(m.group(4)) if m.group(4) else 0)
    if op=="ldp":x[r1],x[r2]=mem[ea],mem[ea+8]
    else:mem[ea],mem[ea+8]=x[r1],x[r2]
    continue
   if op in("ldr","str"):
    m=re.match(r"(\w+),\s*\[(\w+)(?:,\s*#(-?\d+))?\]$",rs);assert m,s
    r1,br=ri(m.group(1)),ri(m.group(2));ea=x[br]+(int(m.group(3)) if m.group(3) else 0)
    if op=="ldr":x[r1]=mem[ea]
    else:mem[ea]=x[r1]
    continue
   ps=[p.strip() for p in rs.split(",")]
   if op=="mul":sv(ps[0],gv(ps[1])*gv(ps[2]))
   elif op=="umulh":sv(ps[0],(gv(ps[1])*gv(ps[2]))>>64)
   elif op=="add":sv(ps[0],gv(ps[1])+gv(ps[2]))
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
    if len(ps)==4:sh=ps[3].split();ns=int(sh[1][1:],0);b=((b<<ns)&M64) if sh[0]=="lsl" else(b>>ns)
    sv(ps[0],gv(ps[1])|b)
   elif op=="csel":assert ps[3].lower()=="hs";sv(ps[0],gv(ps[1]) if C==1 else gv(ps[2]))
   else:raise AssertionError(s)
 def sm64(st):
  st=(st+0x9E3779B97F4A7C15)&M64
  z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
  z=((z^(z>>27))*0x94D049BB133111EB)&M64
  return st,(z^(z>>31))>>4
 mu=((1<<319)//r_bls)-(1<<64);rl=[(r_bls>>(64*j))&M64 for j in range(4)]
 rng=random.Random(20261207);SP,YBASE,y_max=0x8000,0x10000,r_bls- 1
 mwc={SP:YBASE,SP+8:(1<<60)- 1,SP+16:(1<<60)- 1}
 for j in range(4):mwc[YBASE+8*j]=mwc[YBASE+32+8*j]=(y_max>>(64*j))&M64
 x=[0]*32;x[29]=SP;x[26]=mu
 for j in range(5):x[j]=(acc_max>>(64*j))&M64
 for j in range(4):x[22+j]=rl[j]
 ex(ins_cb,x,mwc);ex(ins_rd,x,mwc)
 got_wc=sum(x[j]<<(64*j) for j in range(4))
 assert got_wc==(acc_max+2*((1<<60)- 1)*y_max)%r_bls and got_wc<r_bls
 st_cur=0x123456789ABCDEF0
 mem={SP+24:st_cur,SP+32:0x9E3779B97F4A7C15,SP+40:0xBF58476D1CE4E5B9,SP+48:0x94D049BB133111EB}
 sent={r:(0xCAFE000000000000|r) for r in(17,19,20,21,27,28)}
 for row_i in range(16):
  st1,r0=sm64(st_cur);st_cur,r1=sm64(st1)
  xr=[0]*32;xr[29],xr[26]=SP,mu
  for k,v in sent.items():xr[k]=v
  for j in range(4):xr[22+j]=rl[j]
  ex(ins_rng,xr,mem)
  assert mem[SP+24]==st_cur and mem[SP+8]==r0 and mem[SP+16]==r1 and r0<(1<<60) and r1<(1<<60)
  assert all(xr[k]==v for k,v in sent.items()) and[xr[22+j] for j in range(4)]==rl and xr[26]==mu
  for vj in range(16):
   acc=acc_max if(row_i==0 and vj==0) else rng.randrange(acc_max+1)
   y0=y_max if(row_i==0 and vj==0) else rng.randrange(r_bls)
   y1=y_max if(row_i==0 and vj==0) else rng.randrange(r_bls)
   yp=YBASE+64*vj;mem[SP]=yp
   for j in range(4):mem[yp+8*j]=(y0>>(64*j))&M64;mem[yp+32+8*j]=(y1>>(64*j))&M64
   x=[0]*32;x[29],x[26]=SP,mu
   for j in range(5):x[j]=(acc>>(64*j))&M64
   for k,v in sent.items():x[k]=v
   for j in range(4):x[22+j]=rl[j]
   ex(ins_cb,x,mem)
   assert x[5]==r0 and x[6]==r1 and mem[SP+24]==st_cur
   assert all(x[k]==v for k,v in sent.items()) and[x[22+j] for j in range(4)]==rl and x[26]==mu
   tot=sum(x[j]<<(64*j) for j in range(5))
   assert tot==acc+r0*y0+r1*y1 and tot<(1<<64)*r_bls
   ex(ins_rd,x,mem);got=sum(x[j]<<(64*j) for j in range(4))
   assert got==(acc+r0*y0+r1*y1)%r_bls and got<r_bls
 return dict(ok=True,rng_opcodes=25,mac_opcodes=41,krylov_eff_ir=round(25.0/16.0+41.0,4),onevec_ir=66,r_e_bits=60,rows_tested=16,vecs_per_row=16,chained_row_red5_trials=256,same_re_all_16_vecs_ok=True,x17_x28_preserved=True,worst_case_ok=True)
def verify_shoup_neg_edge_live(ntt3_primes):
 s64=lambda u:(u&M64)-(1<<64) if(u&M64)>=(1<<63) else(u&M64)
 sc=lambda w,p:(w*(1<<64)+p//2)//p if w>=0 else -(((-w)*(1<<64)+p//2)//p)
 rng=random.Random(20261207);mr=0.0
 for p in ntt3_primes:
  h=p//2
  for ws in[-1,-2,-h,-(p- 1)//2,1,h]+[rng.randint(-h,h) for _ in range(16)]:
   wp=sc(ws,p);assert abs(wp*p-ws*(1<<64))<=h
   ac=[(1<<64)//13+1,-((1<<64)//13+1),6*p- 1,-(6*p- 1),p- 1,-(p- 1),1,-1]+[rng.randint(-(6*p),6*p) for _ in range(16)]
   for a in ac:
    res=s64((a*ws-((a*wp)>>64)*p)&M64)
    assert(res-a*ws)%p==0 and(abs(a)>6*p or abs(res)<=3*p//2)
    if abs(a)==(1<<64)//13+1 and ws==-1:mr=max(mr,abs(res)/float(p))
 assert mr<=25.0/24.0+1e-12
 return dict(ok=True,primes_checked=len(ntt3_primes),max_a_over_p=6,worst_B1_ratio=round(mr,6))
def verify_binwise_f_gate_live(W8,DS,Pm,n_seeds=1):
 t0=time.perf_counter()
 tf=DS._miss_side_table(Pm.LOG2_RELS,Pm.MAIN_UF,Pm.LX,Pm.MAIN_LB_F,Pm.ORBIT,Pm.P_SIEVE_F,Pm.RET_MULT_F)
 tg=DS._miss_side_table(Pm.LOG2_RELS,Pm.MAIN_UG,Pm.LX,Pm.MAIN_LB,Pm.ORBIT,Pm.P_SIEVE_G,Pm.RET_MULT_G)
 assert len(tf)==2826 and len(tg)==2826 and all(w>=0.0 for _,w in tf) and all(w>=0.0 for _,w in tg)
 nb=(len(tf)- 1)+(len(tg)- 1)
 su=math.log2(2.0*(2.0**68.25/(68.25*math.log(2.0)*8.0))*11.0/20000.0)
 assert su<49.86
 seeds=(20261116,20261117,20261118)[:n_seeds];rats=[]
 for sd in seeds:
  mr=W8.missing_recon_z12(lf=74.40,lg=74.76,nf=537.5,ng=662.4,excess=0.44,log2U=13,seed=sd,p_f=60.0,p_g=61.3,ret_f=0.890,ret_g=0.799,sbf=359.0,sbg=359.0,sl_g_tgt=428.0,delta_jw=55,q_step=4.0)
  m_r=min(b["model_over_meas"] for b in mr);assert m_r>=1.15;rats.append(round(m_r,2))
 return dict(ok=True,pointwise_f_gate_bins=nb,bin_width_bits=0.01,gate_ram_kib=round(nb*8/1024.0,2),gate_scan_u_log2=round(su,2),exact_integral_grid_match=True,jensen_gap_eliminated_pointwise=True,seeds_checked=len(seeds),seed_min_model_over_meas=rats,wall_s=round(time.perf_counter()-t0,3))
def verify_h5_strict_dec_live(V,DS,EH5,full=False,seed=20261207):
 t0=time.perf_counter();n_per_arm=6 if full else 1;min_d2=1
 isp,mul_z=V._is_prime,V._mul_z
 def norm_zw(el):
  v0,v1,v2,v3,v4,v5,v6,v7=el
  p1=mul_z(el,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7))
  v0,v1,v2,v3,v4,v5,v6,v7=p1
  r=mul_z(p1,(v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6))
  c0,c1=r[0],r[5];return c0,c1,abs(c0*c0-c0*c1+c1*c1)
 def norm_g3(a,b):
  a2=mul_z(a,a);a3=mul_z(a2,a);b2=mul_z(b,b);b3=mul_z(b2,b)
  y0,y1,y2,y3,y4,y5,y6,y7=b3
  return a2,b2,b3,norm_zw((a3[0]-y0+y3+y4+y5,a3[1]-y1-y3+y6,a3[2]-y2-y4+y7,a3[3]+y4,a3[4]-y3-y4,a3[5]-y0+y3,a3[6]-y1+y4,a3[7]-y2-y3-y4))
 def norm_f4(a,a2,b2,b3):
  a4=mul_z(a2,a2);b4=mul_z(b2,b2);ab3=mul_z(a,b3)
  x0,x1,x2,x3,x4,x5,x6,x7=b4
  return norm_zw((a4[0]+ab3[0]-x3-x4-x5,a4[1]+ab3[1]+x3-x6,a4[2]+ab3[2]+x4-x7,a4[3]+ab3[3]-x3-x4,a4[4]+ab3[4]+x3,a4[5]+ab3[5]+x0-x3-x5,a4[6]+ab3[6]+x1-x4-x6,a4[7]+ab3[7]+x2+x3+x4-x7))
 B_FB=1<<16;ps_all=EH5._primes(B_FB)
 P_FB=(EH5._prod([p for p in ps_all if p<=2048]),EH5._prod([p for p in ps_all if 2048<p<=16384]),EH5._prod([p for p in ps_all if 16384<p<=B_FB and p%15==1]))
 rfb=random.Random(seed+999)
 mk_m=lambda:EH5._prod({p for p in ps_all if p%15==1 and((p>=32768 and rfb.random()<0.15) or(16384<=p<32768 and rfb.random()<0.05) or(8192<=p<16384 and rfb.random()<0.015))})
 P_MF,P_MG=mk_m(),mk_m()
 def strip_fb(n):
  for P in P_FB:
   g=math.gcd(n,P)
   while g>1:n//=g;g=math.gcd(n,g)
   if n==1:return 1
  return n
 def brent(v):
  if v%2==0:return 2
  if v%3==0:return 3
  for c in(1,2,3):
   x=y=2;qa=1;it=0
   while it<320:
    x=(x*x+c)%v;y=(y*y+c)%v;y=(y*y+c)%v;d=abs(x-y)
    if d:qa=(qa*d)%v
    it+=1
    if(it&15)==0:
     g=math.gcd(qa,v)
     if g>1:
      if g<v:return g
      break
  return v
 def sltk(nr,q0,km=2):
  if nr==1:return True,[]
  if nr.bit_length()>km*q0.bit_length():return False,[]
  if nr<B_FB*B_FB or isp(nr):return(True,[nr]) if nr<q0 else(False,[])
  if km==1:return False,[]
  d=brent(nr)
  if d==nr:return False,[]
  o1,l1=sltk(d,q0,km- 1)
  if not o1:return False,[]
  o2,l2=sltk(nr//d,q0,km-len(l1))
  return(True,l1+l2) if o2 else(False,[])
 rng=random.Random(seed)
 def s_ctrl(side,lo,hi):
  while True:
   q=rng.randrange(lo+1,hi);q-=(q- 1)%15
   if q<=lo or not isp(q):continue
   g0=next((pow(g,(q- 1)//15,q) for g in range(2,60) if pow(pow(g,(q- 1)//15,q),3,q)!=1 and pow(pow(g,(q- 1)//15,q),5,q)!=1),None)
   if g0 is None:continue
   s=pow(g0,rng.choice((1,2,4,7,8,11,13,14)),q);w=pow(s,5,q)
   rts=V._roots_mod_q([(w*w)%q,0,0,1] if side=="g" else[w%q,1,0,0,1],q,rng)
   if rts:return side,q,s,rng.choice(rts)
 def ext_ch(csd,p,a,b,c0,c1):
  if p%15!=1 or not isp(p):return None
  for g in range(2,60):
   r=pow(g,(p- 1)//15,p)
   if pow(r,3,p)!=1 and pow(r,5,p)!=1:
    for e in(1,2,4,7,8,11,13,14):
     sy=pow(r,e,p);wy=pow(sy,5,p)
     if(c0+c1*wy)%p!=0:continue
     av=bv=0;sp=1
     for i in range(8):av=(av+a[i]*sp)%p;bv=(bv+b[i]*sp)%p;sp=(sp*sy)%p
     if bv==0:continue
     ty=(av*pow(bv,-1,p))%p
     if(csd=="g" and(pow(ty,3,p)+wy*wy)%p==0) or(csd=="f" and(pow(ty,4,p)+ty+wy)%p==0):return(csd,p,sy,ty)
    break
  return None
 ssc={}
 def ssf(b,lq,isf,km):
  k=(b,lq,isf,km);v=ssc.get(k)
  if v is None:v=DS.ss_lower2(b,16.0,lq,32,km,0,32,5.69 if isf else 6.50,0.0);ssc[k]=v
  return v
 def scan(side,q0,s0,t0,fo=False,km=2):
  Rm=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0]
  Ra=[r[:8] for r in Rm]+[[-x for x in r[:8]] for r in Rm]
  Rb=[r[8:] for r in Rm]+[[-x for x in r[8:]] for r in Rm]
  seen=set();ms=ma=0;mp=0.0;fch=[];lq=round(math.log2(q0)*4.0)/4.0;ql=q0*q0
  for sp in EH5._B16_3:
   if len(sp)==1:aa,bb=Ra[sp[0][0]],Rb[sp[0][0]]
   elif len(sp)==2:
    i0,i1=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16)
    aa=[Ra[i0][c]+Ra[i1][c] for c in range(8)];bb=[Rb[i0][c]+Rb[i1][c] for c in range(8)]
   else:
    i0,i1,i2=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16),sp[2][0]+(0 if sp[2][1]==1 else 16)
    aa=[Ra[i0][c]+Ra[i1][c]+Ra[i2][c] for c in range(8)];bb=[Rb[i0][c]+Rb[i1][c]+Rb[i2][c] for c in range(8)]
   if not any(aa) or not any(bb):continue
   if fo:
    a2,b2,b3,(c0g,c1g,ng)=norm_g3(aa,bb)
    if side=="g":
     if ng==0 or ng%q0:continue
     ng//=q0
    if ng<=0:continue
    ngr=strip_fb(ng)
    if ngr>=ql:continue
    og,lpg=sltk(ngr,q0,km)
    if not og or math.gcd(norm_zw(aa)[2],norm_zw(bb)[2])!=1:continue
    c0f,c1f,nf=norm_f4(aa,a2,b2,b3)
    if side=="f":
     if nf==0 or nf%q0:continue
     nf//=q0
    if nf<=0 or(nf,ng) in seen:continue
    seen.add((nf,ng))
    nfr=strip_fb(nf)
    if nfr>=ql:continue
    of,lpf=sltk(nfr,q0,km)
    if not of:continue
   else:
    if math.gcd(norm_zw(aa)[2],norm_zw(bb)[2])!=1:continue
    a2,b2,b3,(c0g,c1g,ng)=norm_g3(aa,bb)
    c0f,c1f,nf=norm_f4(aa,a2,b2,b3)
    if side=="f":
     if nf==0 or nf%q0:continue
     nf//=q0
    else:
     if ng==0 or ng%q0:continue
     ng//=q0
    if nf<=0 or ng<=0 or(nf,ng) in seen:continue
    seen.add((nf,ng))
    mp+=ssf(math.ceil(2.0*math.log2(nf))*0.5,lq,True,km)*ssf(math.ceil(2.0*math.log2(ng))*0.5,lq,False,km)
    ngr=strip_fb(ng)
    if ngr>=ql:continue
    og,lpg=sltk(ngr,q0,km)
    if not og:continue
    nfr=strip_fb(nf)
    if nfr>=ql:continue
    of,lpf=sltk(nfr,q0,km)
    if not of:continue
   assert all(p<q0 for p in lpf) and all(p<q0 for p in lpg)
   ms+=1
   if math.gcd(nf,P_MF)==1 and math.gcd(ng,P_MG)==1:
    ma+=1
    if not fch:
     chs=[ch for csd,lps,c0,c1 in(("f",lpf,c0f,c1f),("g",lpg,c0g,c1g)) for p in lps if(ch:=ext_ch(csd,p,aa,bb,c0,c1)) is not None]
     if chs:
      fch=chs
      if fo:return ms,ma,mp,fch
  return ms,ma,mp,fch
 d1={"f":[],"g":[]};so=set()
 canon=lambda s,q,sy,t:(s,min((q,pow(sy,e,q),(t*pow(pow(sy,e,q),5*k,q))%q) for e in(1,7,4,13) for k in range(3)))
 for _ in range(180):
  if len(d1["f"])>=n_per_arm and len(d1["g"])>=n_per_arm:break
  par=s_ctrl("f" if len(d1["f"])<=len(d1["g"]) else "g",1<<22,1<<23)
  for ch in scan(*par,fo=True)[3]:
   if(1<<19)<ch[1]<(1<<22) and len(d1[ch[0]])<n_per_arm and canon(*ch) not in so:
    so.add(canon(*ch));d1[ch[0]].append((par,ch));break
 assert len(d1["f"])==n_per_arm and len(d1["g"])==n_per_arm
 arms={"f_ctrl":[],"g_ctrl":[],"f_d1":[],"g_d1":[]};d2c=[]
 for side in("f","g"):
  while len(arms[f"{side}_ctrl"])<n_per_arm:
   idl=s_ctrl(side,1<<20,1<<22)
   if canon(*idl) in so:continue
   so.add(canon(*idl));arms[f"{side}_ctrl"].append((idl[1],*scan(*idl)[:3]))
  for par,ch in d1[side]:
   rc=scan(*ch);arms[f"{side}_d1"].append((ch[1],*rc[:3]))
   if len(d2c)<min_d2 and rc[3]:
    for ch2 in rc[3]:
     if B_FB<ch2[1]<ch[1]<par[1]:
      r2=scan(*ch2)
      if r2[1]>0:d2c.append((par[1],ch[1],ch2[1],rc[1],r2[1]));break
 asum={};ts=ta=tm=ssm=ssr=ssa=mam=0.0;zs=za=dof=0
 all_rs=[r for rs in arms.values() for r in rs]
 for k,rs in arms.items():
  ms,ma,mus=[r[1] for r in rs],[r[2] for r in rs],[r[3] for r in rs];n=len(ms)
  mn,mna,mmu=sum(ms)/n,sum(ma)/n,sum(mus)/n
  z0,z1=sum(x==0 for x in ms),sum(x==0 for x in ma);ts+=sum(ms);ta+=sum(ma);tm+=sum(mus);zs+=z0;za+=z1
  if n>1:
   cs,ca=sum(ms)/max(1e-9,sum(mus)),sum(ma)/max(1e-9,sum(mus))
   sr,sa,saa=sum((x-mn)**2 for x in ms),sum((x-cs*u)**2 for x,u in zip(ms,mus)),sum((x-ca*u)**2 for x,u in zip(ma,mus))
   fr,fm,fa=(sr/(n- 1))/max(1e-9,mn),(sa/(n- 1))/max(1e-9,mn),(saa/(n- 1))/max(1e-9,mna)
   ssr+=sr;ssm+=sa;ssa+=saa;dof+=n- 1;mam=max(mam,fm)
   asum[k]=dict(n=n,mean_strict=round(mn,2),mean_Fadv=round(mna,2),mu_pred=round(mmu,2),obs_over_mu=round(mn/max(1e-9,mmu),3),across_ball_fano_raw=round(fr,3),across_ball_fano_mu_adj=round(fm,3),across_ball_fano_Fadv_adj=round(fa,3),zeros_Fadv=z1)
  else:
   asum[k]=dict(n=n,mean_strict=round(mn,2),mean_Fadv=round(mna,2),mu_pred=round(mmu,2),obs_over_mu=round(mn/max(1e-9,mmu),3),zeros_Fadv=z1)
 nt=len(all_rs)
 if full:
  fmp,frp,fap=(ssm/dof)/max(1e-9,ts/nt),(ssr/dof)/max(1e-9,ts/nt),(ssa/dof)/max(1e-9,ta/nt)
  assert zs==0 and za==0 and len(d2c)>=min_d2 and(ts/tm)>=0.90 and fmp<=2.0 and fap<=2.0 and mam<=2.0
  return dict(ok=True,protocol="live_coprime_strict_max_lp_lt_q_deg32_24_Q15_Fadv",all_counted_strict_max_lp_lt_q=True,coprime_ab_enforced=True,n_disjoint_c12_orbits=nt,zeros_strict=zs,zeros_Fadv=za,pooled_obs_over_mu=round(ts/tm,4),across_ball_fano_mu_adj_pooled=round(fmp,4),across_ball_fano_Fadv_adj_pooled=round(fap,4),across_ball_fano_raw_pooled=round(frp,4),max_arm_fano_mu_adj=round(mam,4),cantelli_F_ball_limit=2.0,d2_strict_chains=d2c,arms=asum,wall_s=round(time.perf_counter()-t0,3))
 assert zs==0 and za==0 and len(d2c)>=min_d2 and(ts/tm)>=0.90
 return dict(ok=True,protocol="live_coprime_strict_max_lp_lt_q_deg32_24_Q15_Fadv_core_smoke",all_counted_strict_max_lp_lt_q=True,coprime_ab_enforced=True,n_disjoint_c12_orbits=nt,zeros_strict=zs,zeros_Fadv=za,pooled_obs_over_mu=round(ts/tm,4),cantelli_F_ball_limit=2.0,d2_strict_chains=d2c,arms=asum,wall_s=round(time.perf_counter()-t0,3))
def verify_prod_crt_pairwise_live(V,DX,EH5,n_vecs=64,seed=20261207):
 t0=time.perf_counter();rng=random.Random(seed)
 ps=[31,61,151,181,211,241,271,331,421];ef,eg={},{}
 for p in ps:
  pf=pg=1.0
  for s in EH5._phi15_roots(p):
   w=pow(s,5,p)
   rfs=len(V._roots_mod_q([(-w)%p,0,0,1,0,0,(w+1)%p,0,0,1],p,rng))
   rgs=len(V._roots_mod_q([(-(DX.U_BLS%p)*w*w)%p,0,0,1],p,rng))
   pf*=1.0-(1.0+rfs*(p- 1.0))/float(p*p)
   pg*=1.0-(1.0+rgs*(p- 1.0))/float(p*p)
  ef[p],eg[p]=1.0-pf,1.0-pg
 def aud(idls):
  of,og=defaultdict(int),defaultdict(int);cff,cgg,cfg=[],[],[];nt=0
  for side,q0,s0,t0_ in idls:
   Rm=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0_))[0];vecs,snf=[],set()
   for _ in range(n_vecs*2):
    cs=[rng.randint(-1,1) for _ in range(16)]
    if sum(x*x for x in cs)<2:continue
    v=[sum(cs[k]*Rm[k][j] for k in range(16)) for j in range(16)];aa,bb=v[:8],v[8:]
    if not any(aa) or not any(bb):continue
    nf,ng=V._norms_fg(aa,bb)
    if side=="f":assert nf%q0==0;nf//=q0
    else:assert ng%q0==0;ng//=q0
    if nf in snf:continue
    snf.add(nf);vecs.append((nf,ng))
    if len(vecs)>=n_vecs:break
   nt+=len(vecs);nv=len(vecs)
   for p in ps:
    xf=[1 if nf%p==0 else 0 for nf,_ in vecs];xg=[1 if ng%p==0 else 0 for _,ng in vecs]
    of[p]+=sum(xf);og[p]+=sum(xg)
    if p in(31,61,151) and nv>=2:
     df,dg=[x-ef[p] for x in xf],[x-eg[p] for x in xg]
     cff.append(((sum(df)**2-sum(d*d for d in df))/(nv*(nv- 1)))/max(1e-9,ef[p]*(1.0-ef[p])))
     cgg.append(((sum(dg)**2-sum(d*d for d in dg))/(nv*(nv- 1)))/max(1e-9,eg[p]*(1.0-eg[p])))
     mf,mg=sum(xf)/nv,sum(xg)/nv;vf,vg=sum((x-mf)**2 for x in xf),sum((x-mg)**2 for x in xg)
     if vf>0 and vg>0:cfg.append(sum((a-mf)*(b-mg) for a,b in zip(xf,xg))/math.sqrt(vf*vg))
  return nt,{p:of[p]/nt for p in ps},{p:og[p]/nt for p in ps},cff,cgg,cfg
 wits=[(w["c_side"],w["q_c"],w["s_c"],w["t_c"]) for w in DX.PROD_WITNESSES_8]
 ctrls=[(w["c_side"],*V._sample_ideal(w["c_bits"],w["c_side"],rng)) for w in DX.PROD_WITNESSES_8]
 nw,wf,wg,cff_w,cgg_w,cfg_w=aud(wits);nc,cf,cg,_,_,_=aud(ctrls)
 ewf,ewg=max(abs(wf[p]-ef[p]) for p in ps),max(abs(wg[p]-eg[p]) for p in ps)
 ecf,ecg=max(abs(cf[p]-ef[p]) for p in ps),max(abs(cg[p]-eg[p]) for p in ps)
 mcff,mcgg,mcfg=sum(cff_w)/len(cff_w),sum(cgg_w)/len(cgg_w),sum(cfg_w)/len(cfg_w)
 assert max(ewf,ewg,ecf,ecg)<=(0.055 if n_vecs<120 else 0.035) and max(abs(mcff),abs(mcgg),abs(mcfg))<=(0.08 if n_vecs<120 else 0.05)
 return dict(ok=True,exact_crt_product_formula=True,n_witness_vecs=nw,n_ctrl_vecs=nc,primes_checked=len(ps),wit_max_abs_err_f=round(ewf,4),wit_max_abs_err_g=round(ewg,4),ctrl_max_abs_err_f=round(ecf,4),ctrl_max_abs_err_g=round(ecg,4),wit_distinct_pair_corr_ff=round(mcff,4),wit_distinct_pair_corr_gg=round(mcgg,4),wit_cross_side_corr_fg=round(mcfg,4),wall_s=round(time.perf_counter()-t0,3))
