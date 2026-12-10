import bisect as _bs, hashlib as _hl, re as _re;M64=2**64-1;DEV=[]
_XREGS=frozenset(["sp","xzr"]+["x%d"%i for i in range(31)])
_WR_MAP={**{"x%d"%i:"x%d"%i for i in range(31)},**{"w%d"%i:"x%d"%i for i in range(31)},"sp":"sp","xzr":None,"wzr":None}
_RE_IM=_re.compile(r"#?(-?(0x[0-9a-fA-F]+|0b[01]+|[0-9]+))")
_RE_W=_re.compile(r"w([12]?[0-9]|30)|wzr")
_RE_SH=_re.compile(r"(lsl|lsr|asr|ror) #[0-9]+")
_RE_BAD=_re.compile(r"[xwqdshbp][0-9]+|[vz][0-9]+(\.[0-9]*[bhsdq])?|zt[0-9]+|ffr|lr|fp|wsp|ip[01]|nzcv|al|nv")
_RE_LBL=_re.compile(r"[A-Za-z_.][A-Za-z0-9_.]*|[0-9]+[fb]")
def nd(o):assert not any(a<=o<b for a,b in DEV),"Device atomic 0x%x"%o;return o
def va64(o,n=8):assert 0<=o and o+n<=1<<64,"data address 0x%x outside 64-bit flat address space"%o;return o
va55=va64
class S1Mem:
 """Optional read-only page wrapper helper (unused in the current flat 64-bit analytical map)."""
 def __init__(z,m,rg,al,vbar):z.m,z.rg,z.al,z.vbar,z.log=m,rg,al,vbar,[]
 def ro(z,a):return a&4096!=0 and any(lo<=a<hi for lo,hi in z.rg)
 def k(z,a):return z.al+(a&4095)if z.ro(a)else a
 def __getitem__(z,a):return z.m[z.k(a)]
 def get(z,a,d=None):return z.m.get(z.k(a),d)
 def __setitem__(z,a,v):assert not z.ro(a),"store to a read-only page 0x%x"%a;z.m[a]=v
 def __contains__(z,a):return z.k(a)in z.m
 def __iter__(z):return iter(z.m)
 def __len__(z):return len(z.m)
 def __getattr__(z,n):return getattr(z.__dict__["m"],n)
def _s1(mem):return mem if isinstance(mem,S1Mem)else mem.m if isinstance(getattr(mem,"m",None),S1Mem)else None
_SYSR=("elr_el1","spsr_el1","esr_el1","far_el1")
def _iter_expand(text,emit_cb=None,flat_cb=None):
 o,out,a6={},[],None
 for J in text.split("\n"):
  i=J.find("//")
  s=(J[:i]if i>=0 else J).strip()
  if not s:continue
  if s[0]==".":
   if s.startswith(".macro"):a4=s[6:].replace(","," ").split();a6=o[a4[0]]=(a4[1:],[]);continue
   if s.startswith(".endm"):a6=None;continue
  (a6[1]if a6 is not None else out).append(s)
 a7=0;om={}
 for nm,(ps,bd)in o.items():
  ptoks=tuple("\\"+p_ for p_ in ps)
  lines=[];has_sub=False
  for b in bd:
   if"\\"in b:
    used=tuple((idx,tok)for idx,tok in enumerate(ptoks)if tok in b)
    ha="\\@"in b
   else:used=();ha=False
   if b[-1]!=":":
    sp_=b.find(" ");nm_=b if sp_<0 else b[:sp_]
    if nm_ in o:has_sub=True
   if len(used)==1 and not ha:
    idx_,tok_=used[0];parts=b.split(tok_)
    if len(parts)==2:lines.append((1,parts[0],parts[1],idx_))
    else:lines.append((2,b,used,ha))
   elif not used and not ha:lines.append((0,b))
   elif not used and ha:
    parts=b.split("\\@")
    if len(parts)==2:lines.append((3,parts[0],parts[1]))
    else:lines.append((2,b,used,ha))
   else:lines.append((2,b,used,ha))
  om[nm]=(tuple(lines),has_sub)
 flat={}
 def _build_flat(nm,dep):
  if nm in flat:return flat[nm]
  ps_,bd_=o[nm]
  if ps_ or dep>=16:flat[nm]=None;return None
  out_f=[];cnt_=1
  for ln in bd_:
   if"\\@"in ln:flat[nm]=None;return None
   if ln[-1]!=":":
    sp_=ln.find(" ");nm_=ln if sp_<0 else ln[:sp_]
    if nm_ in o:
     if sp_>=0:flat[nm]=None;return None
     cf=_build_flat(nm_,dep+1)
     if cf is None:flat[nm]=None;return None
     out_f.extend(cf[0]);cnt_+=cf[1];continue
   out_f.append(ln)
  r=(tuple(out_f),cnt_);flat[nm]=r;return r
 for nm in o:_build_flat(nm,0)
 flat={k:v for k,v in flat.items()if v is not None}
 res=[]if emit_cb is None else None
 app=res.append if emit_cb is None else emit_cb
 def emit(aa,a5):
  nonlocal a7
  assert a5<16
  for s in aa:
   if s[-1]!=":":
    sp=s.find(" ");I=s if sp<0 else s[:sp]
    if sp<0:
     fl=flat.get(I)
     if fl is not None:
      a7+=fl[1]
      if flat_cb is not None and flat_cb(I,fl[0]):continue
      for x in fl[0]:app(x)
      continue
    entry=om.get(I)
    if entry is not None:
     bd,has_sub=entry;rest=s[sp+1:].strip()if sp>=0 else""
     ac=(()if not rest else(rest,)if","not in rest else[a.strip()for a in rest.split(",")]);a7+=1;at=str(a7)
     if not has_sub:
      for item in bd:
       kd=item[0]
       if kd==0:app(item[1])
       elif kd==1:app(item[1]+ac[item[3]]+item[2])
       elif kd==3:app(item[1]+at+item[2])
       else:
        b=item[1]
        for idx,tok in item[2]:b=b.replace(tok,ac[idx])
        if item[3]:b=b.replace("\\@",at)
        app(b)
      continue
     sub=[]
     for item in bd:
      kd=item[0]
      if kd==0:sub.append(item[1])
      elif kd==1:sub.append(item[1]+ac[item[3]]+item[2])
      elif kd==3:sub.append(item[1]+at+item[2])
      else:
       b=item[1]
       for idx,tok in item[2]:b=b.replace(tok,ac[idx])
       if item[3]:b=b.replace("\\@",at)
       sub.append(b)
     emit(sub,a5+1);continue
   app(s)
 emit(out,0)
 return res
def expand(text):return"\n".join(_iter_expand(text))
_SHA_EXP={}
def expand_sha256(text):
 tk=_hl.sha256(text.encode()).digest()
 d=_SHA_EXP.get(tk)
 if d is not None:return d
 h=_hl.sha256();first=[True]
 def _cb(ln):
  if first[0]:first[0]=False
  else:h.update(b"\n")
  h.update(ln.encode())
 _iter_expand(text,_cb);d=h.hexdigest();_SHA_EXP[tk]=d;return d
def _ops(s):
 J,I,o=[],"",0
 for ch in s:
  if ch=="[":o+=1
  if ch=="]":o-=1
  if ch==","and o==0:J+=[I.strip()];I=""
  else:I+=ch
 if I.strip():J+=[I.strip()]
 return J
def _i(o):
 m=_RE_IM.fullmatch(o.strip())
 if not m:raise ValueError("bad immediate: "+o)
 return int(m.group(1),0)
def _xr(o):return o.strip()in _XREGS
def _bm(v):
 if not-(1<<63)<=v<1<<64:return False
 v&=M64
 if v in(0,M64):return False
 for e in(2,4,8,16,32,64):
  m=(1<<e)-1;o=v&m
  if any(v>>k&m!=o for k in range(0,64,e)):continue
  if o in(0,m):continue
  if sum(1 for i in range(e)if o>>i&1 and not o>>(i-1)%e&1)==1:return True
 return False
def _aim(v):v=abs(v);return 0<=v<4096 or(v%4096==0 and v>>12<4096)
def _mvi(v):
 if not-(1<<63)<=v<1<<64:return False
 v&=M64;return any(v&~(0xFFFF<<s)&M64==0 for s in(0,16,32,48))or any(~v&M64&~(0xFFFF<<s)&M64==0 for s in(0,16,32,48))or _bm(v)
def _mem(I):
 I=I.strip();pre=I.endswith("!");I=I[:-1]if pre else I
 if not(I[:1]=="["and I[-1:]=="]"):raise AssertionError("not a memory operand: "+I)
 o=[q.strip()for q in I[1:-1].split(",")]
 if not _xr(o[0])or o[0]=="xzr":raise AssertionError("bad base register: "+I)
 if pre and len(o)==1:raise AssertionError("not encodable: "+I)
 if len(o)>1 and not o[1][:1]=="#":return o[0],0,pre,o[1:]
 if len(o)>2:raise AssertionError("not encodable: "+I)
 try:return o[0],_i(o[1])if len(o)>1 else 0,pre,None
 except ValueError:raise AssertionError("not encodable: "+I)
def _rgk(J,I):
 regs=[o.strip()for o in I if _xr(o.strip())]
 if J in("add","sub","adds","subs","cmp","cmn"):
  k=1 if J in("cmp","cmn")else 2;a8,a5=[]if k==1 else[I[0]],I[k-1:k];a6=len(I)>k and I[k][:1]=="#";a7=a6 or(len(I)<=k+2 and"sp"in I[:k]and(len(I)==k+1 or I[k+1].split()[0]=="lsl"))
  if not a7:return"sp"not in I
  if"sp"in I[k:]:return False
  if J in("adds","subs","cmp","cmn"):return"xzr"not in a5 and"sp"not in a8
  return"xzr"not in I[:k]
 if J in("and","orr","eor")and len(I)==3 and I[2][:1]=="#":return I[1]!="sp"and I[0]!="xzr"
 if J=="mov":
  if I[1][:1]=="#":v=_i(I[1])&M64;a4=any(v&~(0xFFFF<<q)&M64==0 or~v&M64&~(0xFFFF<<q)&M64==0 for q in(0,16,32,48));return a4 if I[0]=="xzr"else _bm(v)if I[0]=="sp"else True
  return not("sp"in I and"xzr"in I)
 return"sp"not in regs or J in("ldp","stp","ldr","str","stlur","stlr","ld64b","st64b","stadd","staddl","ldadd","swp","casp","ldaxr")
_COND={"eq","ne","hs","lo","ge","lt"};_CBR=("cbhs","cbhi","cbeq","cbne","cblt","cbge");_D3=["rrr"];_AR=["rri","rrr","rrrs"];_SHAPES=dict(mul=_D3,umulh=_D3,smulh=_D3,udiv=_D3,clz=["rr"],adc=_D3,adcs=_D3,sbc=_D3,sbcs=_D3,madd=["rrrr"],msub=["rrrr"],csel=["rrrc"],cset=["rc"],cinc=["rrc"],mvn=["rr","rrs"],lsl=["rri","rrr"],lsr=["rri","rrr"],ubfx=["rrii"],ubfiz=["rrii"],bfi=["rrii"],bfxil=["rrii"],extr=["rrri"],add=_AR,adds=_AR,sub=_AR,subs=_AR,cmp=["ri","rr","rrs"],cmn=["ri","rr","rrs"],tst=["ri","rr","rrs"],mov=["rr","ri"],movk=["ri","ris"],movn=["ri","ris"],ldp=["rrm","rrmi"],stp=["rrm","rrmi"],ldr=["rm","rmi"],str=["rm","rmi"],stlur=["rm"],stlr=["rm"],ld64b=["rm"],st64b=["rm"],stadd=["rm"],staddl=["rm"],ldadd=["rrm"],swp=["rrm"],casp=["rrrrm"],ldaxr=["rm"],blr=["r"],wfe=[""],ret=["","r"],mrs=["rl"],msr=["lr"],eret=[""],br=["r"],adr=["rl"],udf=["i"],b=["l"],bl=["l"],cbz=["rl"],cbnz=["rl"],tbz=["ril"],tbnz=["ril"],**{k:["rrl"]for k in _CBR},**{k:_AR for k in("and","orr","eor","bic")},**{"b."+c:["l"]for c in _COND})
def _kd(o):
 o=o.strip()
 if o in _XREGS:return"r"
 if o=="nzcv":return"l"
 if _RE_W.fullmatch(o):return"w"
 if o[:1]=="#":
  try:_i(o);return"i"
  except ValueError:return"?"
 if o.startswith("["):return"m"
 if _RE_SH.fullmatch(o):return"s"
 if o in _COND:return"c"
 if _RE_BAD.fullmatch(o):return"?"
 if _RE_LBL.fullmatch(o):return"l"
 return"?"
def _shp(mn,J):
 I=[_kd(o)for o in J]
 if"w"in I:
  if mn!="cset"or"r"in I:return False
  I=["r"if k=="w"else k for k in I]
 return"".join(I)in _SHAPES[mn]
_OK,_IM,_EA,_OP=set(),{},{},{}
def encodable(I,o):
 k=I,*o
 if k in _OK:return
 try:_enc(I,o)
 except ValueError as ex:raise AssertionError("not encodable (bad immediate): %s %s (%s)"%(I,",".join(o),ex))
 _OK.add(k)
def _enc(J,I):
 def bad(w=""):raise AssertionError("not encodable%s: %s %s"%(w,J,",".join(I)))
 if J=="dsb":
  if I!=["sy"]:bad()
  return
 if J=="dmb":
  if I!=["ish"]:bad()
  return
 if J=="dc":
  if not(len(I)==2 and I[0]in("zva","cvac")and _xr(I[1])and I[1]not in("sp","xzr")):bad()
  return
 if J not in _SHAPES or not _shp(J,I):bad()
 if not _rgk(J,I):bad()
 if J in("ldr","str","ldp","stp","stlur","stlr","ld64b","st64b","ldaxr")and I[0]=="sp":bad()
 if J in("stadd","staddl","ldadd","swp","casp")and"sp"in I[:-1]:bad()
 if J in("tbz","tbnz")and not 0<=_i(I[1])<=63:bad()
 for o in I:
  if _kd(o)=="s":
   kd,a6=o.split()[0],_i(o.split()[1])
   if not 0<=a6<=63 or(J in("movk","movn")and kd!="lsl")or(J in("add","adds","sub","subs","cmp","cmn")and kd=="ror"):bad()
 if J in("cbz","cbnz","tbz","tbnz")and I[0]=="sp"or J in _CBR and"sp"in I[:2]:bad()
 if J=="mrs"and I[1]not in _SYSR+("rndr","nzcv",) or J=="msr"and I[0]not in("elr_el1","nzcv")or J=="br"and I[0]=="xzr"or J=="udf"and not 0<=_i(I[0])<=0xFFFF:bad()
 if J in("ldp","stp"):
  if not(3<=len(I)<=4 and _xr(I[0])and _xr(I[1])and"sp"not in I[:2]):bad()
  bs,off,pre,a4=_mem(I[2])
  if a4 is not None:bad()
  if len(I)==4:
   if pre or off:bad()
   off=_i(I[3])
  if off%8 or not-512<=off<=504 or(pre or len(I)==4)and bs!="sp"and bs in I[:2]or(J=="ldp"and I[0]==I[1]):bad()
 elif J in("ldr","str"):
  if not(2<=len(I)<=3 and _xr(I[0])and I[0]!="sp"):bad()
  bs,off,pre,a4=_mem(I[1])
  if a4 is not None:
   if pre or len(I)==3 or not _xr(a4[0])or a4[0]=="sp"or len(a4)>2 or(len(a4)==2 and a4[1].replace(" ","")not in("lsl#0","lsl#3")):bad()
   return
  if len(I)==3:
   if pre or off:bad()
   off=_i(I[2])
  if pre or len(I)==3:
   if not-256<=off<=255 or(bs==I[0]and bs!="xzr"):bad()
  elif not((off%8==0 and 0<=off<=32760)or-256<=off<=255):bad()
 elif J=="stlur":
  bs,off,pre,a4=_mem(I[1])
  if pre or a4 is not None or not-256<=off<=255:bad()
 elif J in("stlr","ldaxr","ld64b","st64b","stadd","staddl","ldadd","swp","casp"):
  bs,off,pre,a4=_mem(I[-1])
  if pre or a4 is not None or","in I[-1]:bad()
  if J in("ld64b","st64b")and not(I[0][:1]=="x"and I[0][1:].isdigit()and int(I[0][1:])%2==0 and int(I[0][1:])<=22):bad(" LS64")
  if J=="casp":
   if any(r=="xzr"or not(r[:1]=="x"and r[1:].isdigit())for r in I[:4]):bad(" CASP")
   s0,s1,t0,t1=[int(r[1:])for r in I[:4]]
   if not(s0%2==0 and s0<=28 and s1==s0+1 and t0%2==0 and t0<=28 and t1==t0+1):bad(" CASP")
 elif J in("add","adds","sub","subs","cmp","cmn"):
  k=1 if J in("cmp","cmn")else 2
  if len(I)==k+1 and I[k][:1]=="#":
   if not _aim(_i(I[k])):bad()
  elif len(I)==k+2:
   if I[k][:1]=="#":bad()
   kd,a6=I[k+1].split();a8=4 if"sp"in I[:k+1]else 63
   if kd not in("lsl","lsr","asr")or not 0<=_i(a6)<=a8 or"sp"in I[:k+1]and kd!="lsl":bad()
 elif J in("and","orr","eor","tst","bic"):
  k=1 if J=="tst"else 2
  if I[k][:1]=="#":
   if J=="bic"or len(I)!=k+1 or not _bm(_i(I[k])):bad()
  elif len(I)==k+2:
   kd,a6=I[k+1].split()
   if kd not in("lsl","lsr","asr","ror")or not 0<=_i(a6)<=63:bad()
 elif J=="mov":
  if I[1][:1]=="#"and not _mvi(_i(I[1])):bad()
 elif J in("movk","movn"):
  sh=_i(I[2].split()[1])if len(I)>2 else 0
  if not(0<=_i(I[1])<=0xFFFF and sh in(0,16,32,48)):bad()
 elif J in("lsl","lsr"):
  if I[2][:1]=="#"and not 0<=_i(I[2])<=63:bad()
 elif J in("ubfx","ubfiz","bfi","bfxil"):
  a7,w=_i(I[2]),_i(I[3])
  if not(0<=a7<=63 and 1<=w<=64-a7):bad()
 elif J=="extr":
  if not 0<=_i(I[3])<=63:bad()
_LC={};_INS={};_LINE_INS={};_LS8={"x%d"%t:tuple("x%d"%(t+k)for k in range(8))for t in range(0,24,2)};_LS_XN={}
_BR_REACH={"tbz":1<<15,"tbnz":1<<15,"b":1<<27,"bl":1<<27,"cbz":1<<20,"cbnz":1<<20,"adr":1<<20,**{"b."+c:1<<20 for c in _COND},**{k:1<<10 for k in _CBR}}
def a64_load(text):
 if text in _LC:p,lb=_LC[text];return list(p),{k:list(v)for k,v in lb.items()}
 om,oc,dm,dc,in_c=[],[],{},{},[False]
 _h=_hl.sha256();_hbuf=[];_hfirst=[True]
 _ins_get=_INS.get;_line_get=_LINE_INS.get;_om_app=om.append;_oc_app=oc.append;_hb_app=_hbuf.append
 def _flush_h():
  if not _hbuf:return
  if _hfirst[0]:_hfirst[0]=False
  else:_h.update(b"\n")
  _h.update("\n".join(_hbuf).encode());_hbuf.clear()
 _cur_app=_om_app;_fc={}
 def _on_flat(nm,lines):
  e=_fc.get(nm)
  if e is None:
   if not lines or any(x[0]=="."or x[-1]==":"for x in lines):_fc[nm]=False;return False
   ins_l=[]
   for a5 in lines:
    ins=_line_get(a5)
    if ins is None:
     sp=a5.find(" ")
     mn,J=(a5,"")if sp<0 else(a5[:sp],a5[sp+1:].lstrip())
     ik=(mn,J);ins=_ins_get(ik)
     if ins is None:
      a8=_OP.get(J)
      if a8 is None:a8=_OP[J]=_ops(J)
      encodable(mn,a8);ins=(mn,a8);_INS[ik]=ins
     if len(_LINE_INS)<65536:_LINE_INS[a5]=ins
    ins_l.append(ins)
   e=(tuple(ins_l),"\n".join(lines).encode());_fc[nm]=e
  elif e is False:return False
  _flush_h()
  if _hfirst[0]:_hfirst[0]=False
  else:_h.update(b"\n")
  _h.update(e[1])
  if in_c[0]:oc.extend(e[0])
  else:om.extend(e[0])
  return True
 def _on_line(a5):
  nonlocal _cur_app
  _hb_app(a5)
  if len(_hbuf)>=16384:_flush_h()
  ins=_line_get(a5)
  if ins is not None:_cur_app(ins);return
  if a5[0]==".":
   if a5.startswith(".pushsection"):assert not in_c[0];in_c[0]=True;_cur_app=_oc_app;return
   if a5.startswith(".popsection"):assert in_c[0];in_c[0]=False;_cur_app=_om_app;return
   if a5.split()[0]in(".org",".p2align"):
    assert not in_c[0],"layout directive outside .text: "+a5;a=a5.split(None,1)[1].replace(" ","")
    if a5.startswith(".p2align"):n,f=(a.split(",")+[None])[:2];m=1<<int(n);t=-(-4*len(om)//m)*m;assert f=="0"or t==4*len(om),"fill .p2align with 0: "+a5
    else:l,_,v=a.partition("+");t=(_i(l)if l[:1].isdigit()else 4*dm[l][0])+(_i(v)if v else 0);assert l[:1].isdigit()or len(dm[l])==1,a5
    assert t%4==0 and t>=4*len(om),"layout directive moves backwards: "+a5;om.extend([("udf",["#0"])]*((t-4*len(om))//4))
   return
  if a5[-1]==":":
   if in_c[0]:dc.setdefault(a5[:-1],[]).append(len(oc))
   else:dm.setdefault(a5[:-1],[]).append(len(om))
   return
  sp=a5.find(" ")
  if sp<0:mn,J=a5,""
  else:mn,J=a5[:sp],a5[sp+1:].lstrip()
  ik=(mn,J)
  ins=_ins_get(ik)
  if ins is None:
   a8=_OP.get(J)
   if a8 is None:a8=_OP[J]=_ops(J)
   encodable(mn,a8);ins=(mn,a8);_INS[ik]=ins
  if len(_LINE_INS)<65536:_LINE_INS[a5]=ins
  _cur_app(ins)
 _iter_expand(text,_on_line,_on_flat)
 _flush_h()
 assert not in_c[0]
 _SHA_EXP[_hl.sha256(text.encode()).digest()]=_h.hexdigest()
 n_m=len(om);o=om;o.extend(oc);del oc
 d=dm
 for k,vs in dc.items():d.setdefault(k,[]).extend(v+n_m for v in vs)
 del dc
 _br_get=_BR_REACH.get;_bsr=_bs.bisect_right
 for i,(mn,a8)in enumerate(o):
  aa=_br_get(mn)
  if aa is not None:
   t=a8[-1];a9=t[:-1].isdigit()and t[-1:]in("f","b");a7=d[t[:-1]]if a9 else d[t]
   if a9:idx=_bsr(a7,i);ac=a7[idx]if t[-1]=="f"else a7[idx-1]
   else:ac=a7[0]
   if not((a9 or len(a7)==1)and-aa<=4*(ac-i)<aa):raise AssertionError(("branch reach",mn,t))
 if len(o)>50000:_CC_CACHE.clear();_TG_CACHE.clear()
 if len(o)<=20000:_LC[text]=(tuple(o),{k:tuple(v)for k,v in d.items()})
 return o,d
_EA2={};_TG_CACHE={};_CC_CACHE={}
_XNAMES=tuple("x%d"%i for i in range(31))
_R2I={**{"x%d"%i:i for i in range(31)},**{"w%d"%i:i for i in range(31)},"sp":31,"xzr":32,"wzr":32}
_LS8I={"x%d"%t:(t,t+1,t+2,t+3,t+4,t+5,t+6,t+7)for t in range(0,24,2)}
_CID={"lo":0,"hs":1,"eq":2,"ne":3,"lt":4,"ge":5}
def _parse_ea2(op):
 a5=op.strip();pre=a5.endswith("!");a4=[p.strip()for p in a5.rstrip("!")[1:-1].split(",")]
 bs=a4[0]
 if len(a4)>1 and a4[1][:1]=="x":
  sh=a4[2].split()if len(a4)>2 else["lsl","#0"]
  assert len(a4)<=3 and sh[0]=="lsl"and int(sh[1].lstrip("#"),0)in(0,3)
  res=(pre,bs,0,a4[1],int(sh[1].lstrip("#"),0))
 else:
  off=int(a4[1].lstrip("#"),0)if len(a4)>1 else 0
  res=(pre,bs,off,None,0)
 _EA2[op]=res;return res
def _im_fast(o):
 v=_IM.get(o)
 if v is None:v=int(o.lstrip("#"),0);_IM[o]=v
 return v
def _tgt_pc(d,t,pc1,_bsl=_bs.bisect_left):
 c=d[t[:-1]]if t[:-1].isdigit()else None
 if c is None:return d[t][0]
 idx=_bsl(c,pc1);return c[idx-1]if t[-1]=="b"else c[idx]
def _compile_ins(pc,ab,d):
 J,o=ab[pc];pc1=pc+1;r2i=_R2I
 if J=="madd":return(0,r2i[o[0]],r2i[o[1]],r2i[o[2]],r2i[o[3]])
 if J=="umulh":return(1,r2i[o[0]],r2i[o[1]],r2i[o[2]])
 if J=="mul":return(2,r2i[o[0]],r2i[o[1]],r2i[o[2]])
 if J=="add":
  if len(o)==3:return(4,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(3,r2i[o[0]],r2i[o[1]],r2i[o[2]])
  kd,k=o[3].split();ki=_im_fast(k);assert kd in("lsl","lsr","asr")and 0<=ki<64
  return(5,r2i[o[0]],r2i[o[1]],r2i[o[2]],0 if kd=="lsl"else(1 if kd=="lsr"else 2),ki)
 if J=="adds":
  if len(o)==3:return(7,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(6,r2i[o[0]],r2i[o[1]],r2i[o[2]])
  return(-1,J,o)
 if J=="adcs":return(8,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(9,r2i[o[0]],r2i[o[1]],r2i[o[2]])
 if J=="adc":return(10,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(11,r2i[o[0]],r2i[o[1]],r2i[o[2]])
 if J=="sub":
  if len(o)==3:return(13,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(12,r2i[o[0]],r2i[o[1]],r2i[o[2]])
  return(-1,J,o)
 if J=="subs":
  if len(o)==3:return(15,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(14,r2i[o[0]],r2i[o[1]],r2i[o[2]])
  return(-1,J,o)
 if J=="sbcs":return(16,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(17,r2i[o[0]],r2i[o[1]],r2i[o[2]])
 if J=="sbc":return(18,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(19,r2i[o[0]],r2i[o[1]],r2i[o[2]])
 if J=="ldp"or J=="stp":
  info=_EA2.get(o[2])
  if info is None:info=_parse_ea2(o[2])
  pre,bs,off,rx,_=info;assert rx is None
  if len(o)==4:mode,off=2,_im_fast(o[3])
  elif pre:mode=1
  else:mode=0
  return(20 if J=="ldp"else 21,r2i[o[0]],r2i[o[1]],r2i[bs],off,mode)
 if J=="ldr"or J=="str":
  info=_EA2.get(o[1])
  if info is None:info=_parse_ea2(o[1])
  pre,bs,off,rx,rsh=info
  if rx is not None:assert len(o)==2 and not pre;return(22 if J=="ldr"else 23,r2i[o[0]],r2i[bs],0,3,r2i[rx],rsh)
  if len(o)==3:mode,off=2,_im_fast(o[2])
  elif pre:mode=1
  else:mode=0
  return(22 if J=="ldr"else 23,r2i[o[0]],r2i[bs],off,mode,0,0)
 if J=="ld64b"or J=="st64b":
  t,a5=o[0],o[1];xn=_LS_XN.get(a5)
  if xn is None:a5s=a5.strip();xn=a5s[1:-1].replace(",#0","").strip();assert a5s[0]=="["and a5s[-1]=="]"and(xn[0]=="x"or xn=="sp");_LS_XN[a5]=xn
  assert len(o)==2 and t in _LS8I,"LS64 Xt must be even and <= 22";rns=_LS8I[t];bsi=r2i[xn]
  if J=="ld64b":assert bsi not in rns,"LS64 LD64B base overlaps Xt..Xt+7"
  return(24 if J=="ld64b"else 25,rns,bsi)
 if J=="orr":
  if len(o)==3:return(27,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(26,r2i[o[0]],r2i[o[1]],r2i[o[2]])
  kd,k=o[3].split();ki=_im_fast(k);assert o[2][0]!="#"and kd in("lsl","lsr","asr")and 0<=ki<64
  return(28,r2i[o[0]],r2i[o[1]],r2i[o[2]],0 if kd=="lsl"else(1 if kd=="lsr"else 2),ki)
 if J=="and":
  if len(o)==3:return(30,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(29,r2i[o[0]],r2i[o[1]],r2i[o[2]])
  return(-1,J,o)
 if J=="eor":
  if len(o)==3:return(32,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(31,r2i[o[0]],r2i[o[1]],r2i[o[2]])
  return(-1,J,o)
 if J=="mov":return(34,r2i[o[0]],_im_fast(o[1])&M64)if o[1][0]=="#"else(33,r2i[o[0]],r2i[o[1]])
 if J=="extr":return(35,r2i[o[0]],r2i[o[1]],r2i[o[2]],_im_fast(o[3]))
 if J=="ubfx":i2,i3=_im_fast(o[2]),_im_fast(o[3]);assert i2+i3<=64;return(36,r2i[o[0]],r2i[o[1]],i2,(1<<i3)-1)
 if J=="bfxil":i2,i3=_im_fast(o[2]),_im_fast(o[3]);m=(1<<i3)-1;return(37,r2i[o[0]],r2i[o[1]],i2,m,~m)
 if J=="bfi":i2,i3=_im_fast(o[2]),_im_fast(o[3]);m=((1<<i3)-1)<<i2;return(38,r2i[o[0]],r2i[o[1]],i2,m,~m)
 if J=="lsr":return(39,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(-1,J,o)
 if J=="lsl":return(40,r2i[o[0]],r2i[o[1]],_im_fast(o[2]))if o[2][0]=="#"else(-1,J,o)
 if J=="csel":return(41,r2i[o[0]],r2i[o[1]],r2i[o[2]],_CID[o[3]])
 if J=="cinc":return(42,r2i[o[0]],r2i[o[1]],_CID[o[2]])
 if J=="cset":return(43,r2i[o[0]],_CID[o[1]])
 if J=="cmp"and len(o)==2:return(45,r2i[o[0]],_im_fast(o[1]))if o[1][0]=="#"else(44,r2i[o[0]],r2i[o[1]])
 if J=="cbhi":return(46,r2i[o[0]],r2i[o[1]],_tgt_pc(d,o[2],pc1))
 if J=="cbhs":return(47,r2i[o[0]],r2i[o[1]],_tgt_pc(d,o[2],pc1))
 if J=="cbnz":return(48,r2i[o[0]],_tgt_pc(d,o[1],pc1))
 if J=="cbz":return(49,r2i[o[0]],_tgt_pc(d,o[1],pc1))
 if J=="b":return(50,_tgt_pc(d,o[0],pc1))
 if J[:2]=="b.":return(51,_CID[J[2:]],_tgt_pc(d,o[0],pc1))
 if J=="bl":return(52,_tgt_pc(d,o[0],pc1))
 if J=="ret":return(53,)
 return(-1,J,o)
_LIM64=1<<64
def a64_run(ab,d,entry,regs,mem,limit=10**7,out_regs=None,visits=None,dev=None,ls64=None,wfe=None,ev0=0,stop_pc=None,blr_bytes=False):
 instruction_hook=getattr(mem,"instruction",None)
 if instruction_hook is not None:return _a64_run_slow(ab,d,entry,regs,mem,limit,out_regs,visits,dev,ls64,wfe,ev0,stop_pc,blr_bytes,instruction_hook)
 M=M64;L64=_LIM64;R=[0]*33;r2i=_R2I
 for k_,v_ in regs.items():
  if k_ in r2i:
   idx_=r2i[k_]
   if idx_<32:R[idx_]=v_
 ad=R[30];a8,ev=[None],[ev0];nz0=regs.get("nzcv",0);fN,fZ,fC,fV=(nz0>>31)&1,(nz0>>30)&1,(nz0>>29)&1,(nz0>>28)&1
 pc,steps,a7=d[entry][0],0,0;s1=_s1(mem);has_s1=s1 is not None;has_dev=dev is not None;has_visits=visits is not None;has_stop=stop_pc is not None
 spb=getattr(mem,"sp_bounds",None);has_spb=spb is not None
 if has_spb:sp_lo,sp_hi=spb;min_sp=getattr(mem,"min_sp",sp_hi)
 SR=dict.fromkeys(_SYSR,0);DAIF=[15]
 st64b_fn=getattr(mem,"st64b",None);ld64b_fn=getattr(mem,"ld64b",None);casp_fn=getattr(mem,"casp",None);ldadd_fn=getattr(mem,"ldadd",None)
 has_wfe=wfe is not None;defer_lw=getattr(mem,"defer_load_wake",False)
 _cc_ent=_CC_CACHE.get(id(d))
 if _cc_ent is not None and _cc_ent[0] is d and _cc_ent[1] is ab:CC=_cc_ent[2]
 else:
  if sum(len(v_[2])for v_ in _CC_CACHE.values())>1600000:_CC_CACHE.clear()
  CC=[None]*len(ab)
  if len(ab)<=1030000:_CC_CACHE[id(d)]=(d,ab,CC)
 ls64_r=ls64[0]if ls64 is not None else();ls64_w=ls64[1]if ls64 is not None else()
 has_meta=has_stop or has_spb or has_visits
 def _dump_out():
  if has_spb:mem.min_sp=min_sp
  if out_regs is not None:
   for i_ in range(31):out_regs[_XNAMES[i_]]=R[i_]
   out_regs["sp"]=R[31];out_regs["xzr"]=0;out_regs["nzcv"]=fN<<31|fZ<<30|fC<<29|fV<<28
 def mon_wr(a):
  if a8[0]is not None and a>>11==a8[0]:a8[0]=None;ev[0]=1
 def pf(I,n,J):
  nonlocal pc
  if not(s1.ro(I)or s1.ro(I+n-1)):return False
  assert J=="stp"and I%16==0,"unmodelled fault: %s at 0x%x"%(J,I)
  SR["spsr_el1"]=fN<<31|fZ<<30|fC<<29|fV<<28|DAIF[0]<<6|0b0101;SR["elr_el1"]=4*(pc-1)
  SR["esr_el1"]=0x25<<26|1<<25|1<<6|0b001111;SR["far_el1"]=I;DAIF[0]=15
  s1.log.append((SR["elr_el1"],SR["esr_el1"],SR["far_el1"],SR["spsr_el1"]));pc=d[s1.vbar][0]+0x200//4;return True
 def sd(I,v):
  if dev[0]<=I<dev[0]+dev[1]:dev[2](I-dev[0],v)
 def ea(op,post,regoff=False):
  info=_EA2.get(op)
  if info is None:info=_parse_ea2(op)
  pre,bs,off,rx,rsh=info;bsi=r2i[bs]
  if rx is not None:assert regoff and post is None and not pre;return(R[bsi]+(R[r2i[rx]]<<rsh))&M,None,bsi
  if post is not None:return R[bsi],(R[bsi]+_im_fast(post))&M,bsi
  if pre:v=(R[bsi]+off)&M;return v,v,bsi
  return(R[bsi]+off)&M,None,bsi
 while True:
  if has_meta:
   if has_stop and steps and pc==stop_pc:_dump_out();return steps
   if has_spb:
    sp_=R[31]
    if not(sp_lo<=sp_<=sp_hi):raise AssertionError((hex(sp_),hex(sp_lo),hex(sp_hi)))
    if sp_<min_sp:min_sp=sp_
   if has_visits and pc in visits:visits[pc]+=1
  ci=CC[pc]
  if ci is None:ci=_compile_ins(pc,ab,d);CC[pc]=ci
  steps+=1
  if steps>=limit:raise AssertionError("step limit exceeded")
  pc+=1;op=ci[0]
  if 0<=op<20:
   if op==0:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]*R[ci[3]]+R[ci[4]])&M
   elif op==1:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]*R[ci[3]]>>64
   elif op==2:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]*R[ci[3]]&M
   elif op==9:
    a=R[ci[2]];b=R[ci[3]];t=a+b+fC;r0=ci[1];r=t&M
    if r0<32:R[r0]=r
    st=r>>63;sa=a>>63;fC=t>>64;fZ=0 if r else 1;fN=st;fV=1 if sa==(b>>63)and st!=sa else 0
   elif op==6:
    a=R[ci[2]];b=R[ci[3]];t=a+b;r0=ci[1];r=t&M
    if r0<32:R[r0]=r
    st=r>>63;sa=a>>63;fC=t>>64;fZ=0 if r else 1;fN=st;fV=1 if sa==(b>>63)and st!=sa else 0
   elif op==7:
    a=R[ci[2]];b=ci[3];t=a+b;r0=ci[1];r=t&M
    if r0<32:R[r0]=r
    st=r>>63;sa=a>>63;fC=t>>64;fZ=0 if r else 1;fN=st;fV=1 if sa==(b>>63)and st!=sa else 0
   elif op==3:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]+R[ci[3]])&M
   elif op==4:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]+ci[3])&M
   elif op==11:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]+R[ci[3]]+fC)&M
   elif op==12:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]-R[ci[3]])&M
   elif op==13:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]-ci[3])&M
   elif op==14:
    a=R[ci[2]];b=R[ci[3]];t=a+(~b&M)+1;r0=ci[1];r=t&M
    if r0<32:R[r0]=r
    st=r>>63;sa=a>>63;fC=t>>64;fZ=0 if r else 1;fN=st;fV=1 if sa!=(b>>63)and st!=sa else 0
   elif op==15:
    a=R[ci[2]];b=ci[3];t=a+(~b&M)+1;r0=ci[1];r=t&M
    if r0<32:R[r0]=r
    st=r>>63;sa=a>>63;fC=t>>64;fZ=0 if r else 1;fN=st;fV=1 if sa!=(b>>63)and st!=sa else 0
   elif op==17:
    a=R[ci[2]];b=R[ci[3]];t=a+(~b&M)+fC;r0=ci[1];r=t&M
    if r0<32:R[r0]=r
    st=r>>63;sa=a>>63;fC=t>>64;fZ=0 if r else 1;fN=st;fV=1 if sa!=(b>>63)and st!=sa else 0
   elif op==19:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]+(~R[ci[3]]&M)+fC)&M
   elif op==5:
    _,r0,r1,r2,sk,sa=ci;v=R[r2];b=(v<<sa)&M if sk==0 else(v>>sa if sk==1 else((v-(v>>63<<64))>>sa)&M)
    if r0<32:R[r0]=(R[r1]+b)&M
   elif op==8:
    a=R[ci[2]];b=ci[3];t=a+b+fC;r0=ci[1]
    if r0<32:R[r0]=t&M
    st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63==b>>63 and st!=a>>63)
   elif op==10:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]+ci[3]+fC)&M
   elif op==16:
    a=R[ci[2]];b=ci[3];t=a+(~b&M)+fC;r0=ci[1]
    if r0<32:R[r0]=t&M
    st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
   else:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]+(~ci[3]&M)+fC)&M
  elif 20<=op<35:
   if op==20:
    _,r0,r1,bs,off,mode=ci
    if mode==0:I=(R[bs]+off)&M
    elif mode==1:I=(R[bs]+off)&M;R[bs]=I
    else:I=R[bs];R[bs]=(I+off)&M
    if not(0<=I and I+16<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
    if r0<32:R[r0]=mem[I]&M
    if r1<32:R[r1]=mem[I+8]&M
   elif op==21:
    _,r0,r1,bs,off,mode=ci
    if mode==0:I=(R[bs]+off)&M
    elif mode==1:I=(R[bs]+off)&M
    else:I=R[bs]
    if not(0<=I and I+16<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
    if has_s1 and pf(I,16,"stp"):continue
    v0=R[r0];v1=R[r1];mem[I]=v0;mem[I+8]=v1
    if has_dev:sd(I,v0);sd(I+8,v1)
    if mode==1:R[bs]=I
    elif mode==2:R[bs]=(I+off)&M
   elif op==22:
    _,r0,bs,off,mode,rx,rsh=ci
    if mode==0:I=(R[bs]+off)&M
    elif mode==3:I=(R[bs]+(R[rx]<<rsh))&M
    elif mode==1:I=(R[bs]+off)&M;R[bs]=I
    else:I=R[bs];R[bs]=(I+off)&M
    if not(0<=I and I+8<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
    if has_wfe and not defer_lw and not mem[I]:wfe(mem,a8,ev)
    if r0<32:R[r0]=mem[I]&M
   elif op==23:
    _,r0,bs,off,mode,rx,rsh=ci
    if mode==0:I=(R[bs]+off)&M
    elif mode==3:I=(R[bs]+(R[rx]<<rsh))&M
    elif mode==1:I=(R[bs]+off)&M
    else:I=R[bs]
    if not(0<=I and I+8<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
    if has_s1 and pf(I,8,"str"):continue
    v0=R[r0];mem[I]=v0
    if has_dev:sd(I,v0)
    if mode==1:R[bs]=I
    elif mode==2:R[bs]=(I+off)&M
   elif op==24:
    rns,bs=ci[1],ci[2];I=R[bs]
    if I&63 or I<0 or I+64>L64:raise AssertionError("LS64 address invalid")
    _ok=False
    for _lo,_hi in ls64_r:
     if _lo<=I and I+64<=_hi:_ok=True;break
    if not _ok:raise AssertionError("LS64 outside a permitted region")
    if ld64b_fn is not None:
     w0,w1,w2,w3,w4,w5,w6,w7=ld64b_fn(I)
     R[rns[0]]=w0&M;R[rns[1]]=w1&M;R[rns[2]]=w2&M;R[rns[3]]=w3&M;R[rns[4]]=w4&M;R[rns[5]]=w5&M;R[rns[6]]=w6&M;R[rns[7]]=w7&M
    else:
     R[rns[0]]=mem[I]&M;R[rns[1]]=mem[I+8]&M;R[rns[2]]=mem[I+16]&M;R[rns[3]]=mem[I+24]&M;R[rns[4]]=mem[I+32]&M;R[rns[5]]=mem[I+40]&M;R[rns[6]]=mem[I+48]&M;R[rns[7]]=mem[I+56]&M
   elif op==25:
    rns,bs=ci[1],ci[2];I=R[bs]
    if I&63 or I<0 or I+64>L64:raise AssertionError("LS64 address invalid")
    _ok=False
    for _lo,_hi in ls64_w:
     if _lo<=I and I+64<=_hi:_ok=True;break
    if not _ok:raise AssertionError("LS64 outside a permitted region")
    if has_s1 and pf(I,64,"st64b"):continue
    if st64b_fn is not None:st64b_fn(I,[R[rns[0]],R[rns[1]],R[rns[2]],R[rns[3]],R[rns[4]],R[rns[5]],R[rns[6]],R[rns[7]]])
    else:
     mem[I]=R[rns[0]];mem[I+8]=R[rns[1]];mem[I+16]=R[rns[2]];mem[I+24]=R[rns[3]];mem[I+32]=R[rns[4]];mem[I+40]=R[rns[5]];mem[I+48]=R[rns[6]];mem[I+56]=R[rns[7]]
   elif op==28:
    _,r0,r1,r2,sk,sa=ci;v=R[r2];b=(v<<sa)&M if sk==0 else(v>>sa if sk==1 else((v-(v>>63<<64))>>sa)&M)
    if r0<32:R[r0]=(R[r1]|b)&M
   elif op==26:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]|R[ci[3]]
   elif op==27:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]|ci[3])&M
   elif op==29:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]&R[ci[3]]
   elif op==30:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]&ci[3]&M
   elif op==31:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]^R[ci[3]]
   elif op==32:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]^ci[3])&M
   elif op==33:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]
   else:
    r0=ci[1]
    if r0<32:R[r0]=ci[2]
  elif op>=35:
   if op==46:
    if R[ci[1]]>R[ci[2]]:pc=ci[3]
   elif op==47:
    if R[ci[1]]>=R[ci[2]]:pc=ci[3]
   elif op==48:
    if R[ci[1]]!=0:pc=ci[2]
   elif op==49:
    if R[ci[1]]==0:pc=ci[2]
   elif op==50:pc=ci[1]
   elif op==51:
    c=ci[1];ok=fC==0 if c==0 else(fC==1 if c==1 else(fZ==1 if c==2 else(fZ==0 if c==3 else(fN!=fV if c==4 else fN==fV))))
    if ok:pc=ci[2]
   elif op==36:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]>>ci[3])&ci[4]
   elif op==35:
    r0=ci[1]
    if r0<32:R[r0]=((R[ci[2]]<<64|R[ci[3]])>>ci[4])&M
   elif op==39:
    r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]>>ci[3]
   elif op==40:
    r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]<<ci[3])&M
   elif op==37:
    r0=ci[1]
    if r0<32:R[r0]=((R[r0]&ci[5])|((R[ci[2]]>>ci[3])&ci[4]))&M
   elif op==38:
    r0=ci[1]
    if r0<32:R[r0]=((R[r0]&ci[5])|((R[ci[2]]<<ci[3])&ci[4]))&M
   elif op==41:
    c=ci[4];ok=fC==0 if c==0 else(fC==1 if c==1 else(fZ==1 if c==2 else(fZ==0 if c==3 else(fN!=fV if c==4 else fN==fV))));r0=ci[1]
    if r0<32:R[r0]=R[ci[2]]if ok else R[ci[3]]
   elif op==42:
    c=ci[3];ok=fC==0 if c==0 else(fC==1 if c==1 else(fZ==1 if c==2 else(fZ==0 if c==3 else(fN!=fV if c==4 else fN==fV))));r0=ci[1]
    if r0<32:R[r0]=(R[ci[2]]+int(ok))&M
   elif op==43:
    c=ci[2];ok=fC==0 if c==0 else(fC==1 if c==1 else(fZ==1 if c==2 else(fZ==0 if c==3 else(fN!=fV if c==4 else fN==fV))));r0=ci[1]
    if r0<32:R[r0]=int(ok)
   elif op==44:
    a=R[ci[1]];b=R[ci[2]];t=a+(~b&M)+1;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
   elif op==45:
    a=R[ci[1]];b=ci[2];t=a+(~b&M)+1;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
   elif op==52:R[30]=pc;a7+=1;pc=ci[1]
   else:
    if a7:a7-=1;pc=R[30];continue
    assert R[30]==ad,"outermost RET with a clobbered x30";assert not has_dev or len(dev)<4 or dev[4](),"a completed message without a DMB ISH before RET"
    _dump_out();return steps
  else:
   J,o=ci[1],ci[2]
   if J=="casp":
    I,a6,bs=ea(o[4],None);va55(nd(I),16);assert I%16==0,"CASP address not 16-byte aligned: 0x%x"%I
    if has_s1 and pf(I,16,J):continue
    i0,i1,i2,i3=r2i[o[0]],r2i[o[1]],r2i[o[2]],r2i[o[3]]
    if casp_fn is not None:v0,v1=casp_fn(I,R[i0],R[i1],R[i2],R[i3])
    else:
     v0,v1=mem[I],mem[I+8]
     if v0==R[i0]and v1==R[i1]:mem[I],mem[I+8]=R[i2],R[i3]
    if i0<32:R[i0]=v0&M
    if i1<32:R[i1]=v1&M
   elif J=="smulh":
    r0=r2i[o[0]]
    if r0<32:
     a=R[r2i[o[1]]];b=R[r2i[o[2]]]
     if a>>63:a-=1<<64
     if b>>63:b-=1<<64
     R[r0]=(a*b>>64)&M
   elif J=="msub":
    r0=r2i[o[0]]
    if r0<32:R[r0]=(R[r2i[o[3]]]-R[r2i[o[1]]]*R[r2i[o[2]]])&M
   elif J=="udiv":
    a,b=R[r2i[o[1]]],R[r2i[o[2]]];r0=r2i[o[0]]
    if r0<32:R[r0]=0 if b==0 else a//b
   elif J=="clz":
    r0=r2i[o[0]]
    if r0<32:R[r0]=64-R[r2i[o[1]]].bit_length()
   elif J=="tst":
    b=_im_fast(o[1])if o[1][0]=="#"else R[r2i[o[1]]];t=R[r2i[o[0]]]&b;fN,fZ,fC,fV=(t>>63)&1,int(t==0),0,0
   elif J=="cmn":
    a=R[r2i[o[0]]];b=_im_fast(o[1])if o[1][0]=="#"else R[r2i[o[1]]];t=a+b;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63==b>>63 and st!=a>>63)
   elif J=="cmp":
    a=R[r2i[o[0]]];b=_im_fast(o[1])if o[1][0]=="#"else R[r2i[o[1]]]
    if len(o)==3:assert o[2][:4]=="asr ";b=(b-(b>>63<<64))>>_im_fast(o[2][4:])&M
    t=a+(~b&M)+1;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
   elif J in("adds","sub","subs"):
    a=R[r2i[o[1]]];b=_im_fast(o[2])if o[2][0]=="#"else R[r2i[o[2]]]
    if len(o)==4:sh=o[3].split();assert sh[0]=="lsl";b=(b<<_im_fast(sh[1]))&M
    r0=r2i[o[0]]
    if J=="adds":t=a+b;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63==b>>63 and st!=a>>63)
    elif J=="sub":t=a-b
    else:t=a+(~b&M)+1;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
    if r0<32:R[r0]=t&M
   elif J in("and","eor","bic"):
    b=_im_fast(o[2])if o[2][0]=="#"else R[r2i[o[2]]]
    if len(o)==4:kd,k=o[3].split();ki=_im_fast(k);b=(b<<ki)&M if kd=="lsl"else(b>>ki if kd=="lsr"else((b-(b>>63<<64))>>ki)&M)
    if J=="bic":b=~b&M
    r0=r2i[o[0]]
    if r0<32:R[r0]=(R[r2i[o[1]]]^b if J=="eor"else R[r2i[o[1]]]&b)&M
   elif J in("lsr","lsl"):
    r0=r2i[o[0]];sh=R[r2i[o[2]]]&63
    if r0<32:R[r0]=(R[r2i[o[1]]]>>sh if J=="lsr"else R[r2i[o[1]]]<<sh)&M
   elif J=="ubfiz":
    i2,i3=_im_fast(o[2]),_im_fast(o[3]);assert i2+i3<=64;r0=r2i[o[0]]
    if r0<32:R[r0]=((R[r2i[o[1]]]&((1<<i3)-1))<<i2)&M
   elif J=="mvn":
    r0=r2i[o[0]]
    if r0<32:R[r0]=~R[r2i[o[1]]]&M
   elif J=="movn":
    r0=r2i[o[0]]
    if r0<32:R[r0]=~(_im_fast(o[1])<<(_im_fast(o[2].split()[1])if len(o)>2 else 0))&M
   elif J=="movk":
    sh=_im_fast(o[2].split()[1])if len(o)>2 else 0;r0=r2i[o[0]]
    if r0<32:R[r0]=(R[r0]&~(0xFFFF<<sh)|(_im_fast(o[1])&0xFFFF)<<sh)&M
   elif J in("tbz","tbnz"):
    v=(R[r2i[o[0]]]>>_im_fast(o[1]))&1
    if(v==0)==(J=="tbz"):pc=_tgt_pc(d,o[2],pc)
   elif J in _CBR:
    a,b=R[r2i[o[0]]],R[r2i[o[1]]];sa,sb=a-(1<<64)if a>>63 else a,b-(1<<64)if b>>63 else b
    if(a==b if J=="cbeq"else a!=b if J=="cbne"else sa<sb if J=="cblt"else sa>=sb):pc=_tgt_pc(d,o[2],pc)
   elif J in("stlr","stlur"):
    a5=o[1].strip()[1:-1].split(",");assert len(o)==2 and(len(a5)==1 if J=="stlr"else-256<=_im_fast(a5[1].strip())<256);I,_,_=ea(o[1],None);va55(I)
    if has_s1 and pf(I,8,J):continue
    mem[I]=R[r2i[o[0]]];mon_wr(I)
    if has_dev:sd(I,mem[I])
   elif J=="dmb":
    assert o==["ish"]
    if has_dev and len(dev)>3:dev[3]()
   elif J=="dsb":
    assert o==["sy"]
    if hasattr(mem,"barrier"):mem.barrier()
   elif J=="dc"and o[0]=="cvac":
    va55(nd(R[r2i[o[1]]]));assert hasattr(mem,"clean"),"CVAC needs explicit memory model";mem.clean(R[r2i[o[1]]]&~63)
   elif J=="dc":
    I=R[r2i[o[1]]];assert o[0]=="zva"and I%2048==0 and not has_dev,"DC ZVA on a 2048-B aligned Normal-memory block only";va55(nd(I),2048)
    if has_s1 and pf(I,2048,J):continue
    if hasattr(mem,"zva2048"):mem.zva2048(I)
    else:
     for k in range(0,2048,8):mem[I+k]=0
   elif J in("stadd","staddl"):
    I,_,_=ea(o[1],None);va55(nd(I))
    if has_s1 and pf(I,8,J):continue
    mem[I]=mem[I]+R[r2i[o[0]]]&M
   elif J in("ldadd","swp"):
    I,_,_=ea(o[2],None);va55(nd(I))
    if has_s1 and pf(I,8,J):continue
    r0=r2i[o[0]];r1=r2i[o[1]]
    if J=="ldadd"and ldadd_fn is not None:v_=ldadd_fn(I,R[r0])
    else:v_=mem[I];mem[I]=v_+R[r0]&M if J=="ldadd"else R[r0]
    if r1<32:R[r1]=v_&M
   elif J=="ldaxr":
    I,_,_=ea(o[1],None);va55(nd(I));a8[0]=I>>11;r0=r2i[o[0]]
    if r0<32:R[r0]=mem[I]&M
   elif J=="wfe":
    if ev[0]:ev[0]=0
    else:assert has_wfe,"WFE sleep without wake source";wfe(mem,a8,ev);assert ev[0],"WFE wake left event unset";ev[0]=0
   elif J=="blr":
    ac=R[r2i[o[0]]]
    if blr_bytes:assert ac%4==0 and 0<=ac//4<len(ab),"BLR byte address 0x%x"%ac
    R[30]=pc;a7+=1;pc=ac//4 if blr_bytes else ac
   elif J=="mrs"and o[1]=="rndr":
    r0=r2i[o[0]]
    if r0<32:R[r0]=mem.rndr()&M
    fN=fZ=fC=fV=0
   elif J=="mrs":
    r0=r2i[o[0]]
    if r0<32:R[r0]=(fN<<31|fZ<<30|fC<<29|fV<<28 if o[1]=="nzcv"else SR[o[1]])&M
   elif J=="msr":
    v_=R[r2i[o[1]]]
    if o[0]=="nzcv":fN,fZ,fC,fV=(v_>>31)&1,(v_>>30)&1,(v_>>29)&1,(v_>>28)&1
    else:SR["elr_el1"]=v_
   elif J=="eret":
    s_=SR["spsr_el1"];fN,fZ,fC,fV=s_>>31&1,s_>>30&1,s_>>29&1,s_>>28&1;DAIF[0]=s_>>6&15;assert s_&31==0b0101 and SR["elr_el1"]%4==0;pc=SR["elr_el1"]//4;ev[0]=1
   elif J=="adr":
    r0=r2i[o[0]]
    if r0<32:R[r0]=4*_tgt_pc(d,o[1],pc)
   elif J=="br":t=R[r2i[o[0]]];assert t%4==0 and 0<=t//4<len(ab),"BR target 0x%x"%t;pc=t//4
   elif J=="udf":raise AssertionError("UDF executed at %d"%(4*(pc-1)))
   else:raise ValueError("unsupported instruction: "+J)
def _a64_run_slow(ab,d,entry,regs,mem,limit,out_regs,visits,dev,ls64,wfe,ev0,stop_pc,blr_bytes,instruction_hook):
 M=M64;L64=_LIM64;R={"x%d"%i:0 for i in range(31)};R["sp"]=0;R["xzr"]=0;R.update(regs);R["xzr"]=0;ad=R["x30"];a8,ev=[None],[ev0];fN,fZ,fC,fV=[regs.get("nzcv",0)>>i&1 for i in (31,30,29,28)]
 _WR=_WR_MAP;_im_d=_IM;_ea2_d=_EA2;_ls8=_LS8;_ls_xn=_LS_XN;_cbr=_CBR
 def mon_wr(a):
  if a8[0]is not None and a>>11==a8[0]:a8[0]=None;ev[0]=1
 pc,steps,a7=d[entry][0],0,0;s1=_s1(mem);has_s1=s1 is not None;has_dev=dev is not None;has_visits=visits is not None;has_stop=stop_pc is not None
 SR=dict.fromkeys(_SYSR,0);DAIF=[15]
 st64b_fn=getattr(mem,"st64b",None);ld64b_fn=getattr(mem,"ld64b",None);casp_fn=getattr(mem,"casp",None);ldadd_fn=getattr(mem,"ldadd",None)
 has_wfe=wfe is not None;defer_lw=getattr(mem,"defer_load_wake",False)
 def pf(I,n,J):
  # AArch64_MemSingleWrite: AArch64_TranslateAddress (its stage-1 permission check) comes before any write and returns
  # the fault, so a faulting store updates no memory; then AArch64_TakeException to EL1 from EL1h (synchronous, SP_ELx:
  # VBAR_EL1+0x200), with AArch64_ReportException's ESR_EL1 (EC 0x25, IL 1, ISV 0, WnR 1,
  # DFSC=EncodeLDFSC(Fault_Permission,3)=0b001111) and FAR_EL1 (the store's VA).
  nonlocal pc
  if not(s1.ro(I)or s1.ro(I+n-1)):return False
  assert J=="stp"and I%16==0,"unmodelled fault: %s at 0x%x"%(J,I)
  SR["spsr_el1"]=fN<<31|fZ<<30|fC<<29|fV<<28|DAIF[0]<<6|0b0101;SR["elr_el1"]=4*(pc-1)
  SR["esr_el1"]=0x25<<26|1<<25|1<<6|0b001111;SR["far_el1"]=I;DAIF[0]=15
  s1.log.append((SR["elr_el1"],SR["esr_el1"],SR["far_el1"],SR["spsr_el1"]));pc=d[s1.vbar][0]+0x200//4;return True
 def wr(o,v):
  dst=_WR[o]
  if dst is not None:R[dst]=v&M
 def im(o):
  v=_im_d.get(o)
  if v is None:v=int(o.lstrip("#"),0);_im_d[o]=v
  return v
 def ea(op,post,regoff=False):
  info=_ea2_d.get(op)
  if info is None:info=_parse_ea2(op)
  pre,bs,off,rx,rsh=info
  if rx is not None:assert regoff and post is None and not pre;return(R[bs]+(R[rx]<<rsh))&M,None,bs
  if post is not None:return R[bs],(R[bs]+im(post))&M,bs
  if pre:v=(R[bs]+off)&M;return v,v,bs
  return(R[bs]+off)&M,None,bs
 def shifted(v,sh):
  kd,k=sh.split();ki=im(k);assert kd in("lsl","lsr","asr")and 0<=ki<64
  if kd=="asr":return(v-(v>>63<<64))>>ki&M
  return v<<ki&M if kd=="lsl"else v>>ki
 def cond(c):assert c in _COND;return fC==0 if c=="lo"else fC==1 if c=="hs"else fZ==1 if c=="eq"else fZ==0 if c=="ne"else(fN!=fV if c=="lt"else fN==fV)
 def sd(I,v):
  if dev[0]<=I<dev[0]+dev[1]:dev[2](I-dev[0],v)
 _tg_ent=_TG_CACHE.get(id(d))
 if _tg_ent is not None and _tg_ent[0] is d:TG=_tg_ent[1]
 else:
  if len(_TG_CACHE)>=64:_TG_CACHE.clear()
  TG={};_TG_CACHE[id(d)]=(d,TG)
 def tgt(t):
  res=TG.get(pc)
  if res is None:c=d[t[:-1]]if t[:-1].isdigit()else None;res=d[t][0]if c is None else[p for p in c if p<pc][-1]if t[-1]=="b"else[p for p in c if p>=pc][0];TG[pc]=res
  return res
 instruction_hook=getattr(mem,"instruction",None);has_hook=instruction_hook is not None
 while True:
  if has_stop and steps and pc==stop_pc:
   if out_regs is not None:out_regs.update(R);out_regs["nzcv"]=fN<<31|fZ<<30|fC<<29|fV<<28
   return steps
  J,o=ab[pc]
  if has_hook:instruction_hook(pc,J,o,R,ev)
  steps+=1
  if steps>=limit:raise AssertionError("step limit exceeded")
  if has_visits and pc in visits:visits[pc]+=1
  pc+=1
  if J=="madd":
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]*R[o[2]]+R[o[3]])&M
  elif J=="umulh":
   dst=_WR[o[0]]
   if dst is not None:R[dst]=R[o[1]]*R[o[2]]>>64
  elif J=="smulh":
   dst=_WR[o[0]]
   if dst is not None:
    a,b=R[o[1]],R[o[2]]
    if a>>63:a-=1<<64
    if b>>63:b-=1<<64
    R[dst]=(a*b>>64)&M
  elif J=="mul":
   dst=_WR[o[0]]
   if dst is not None:R[dst]=R[o[1]]*R[o[2]]&M
  elif J=="adcs":
   a,o2=R[o[1]],o[2];b=R[o2]if o2[0]!="#"else(_im_d[o2]if o2 in _im_d else im(o2))
   t=a+b+fC;dst=_WR[o[0]]
   if dst is not None:R[dst]=t&M
   st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63==b>>63 and st!=a>>63)
  elif J=="adds":
   a,o2=R[o[1]],o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   if len(o)==4:sh=o[3].split();assert sh[0]=="lsl";b=b<<im(sh[1])&M
   t=a+b;dst=_WR[o[0]]
   if dst is not None:R[dst]=t&M
   st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63==b>>63 and st!=a>>63)
  elif J=="add":
   o2=o[2]
   if len(o)==3:v=R[o[1]]+(_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2]))
   else:v=R[o[1]]+shifted(R[o2],o[3])
   dst=_WR[o[0]]
   if dst is not None:R[dst]=v&M
  elif J=="adc":
   o2=o[2];dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]+(_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2]))+fC)&M
  elif J=="ldp":
   op2=o[2];info=_ea2_d.get(op2)
   if info is None:info=_parse_ea2(op2)
   pre,bs,off,rx,_=info;assert rx is None
   if len(o)==4:I=R[bs];a6=(I+(_im_d[o[3]]if o[3]in _im_d else im(o[3])))&M
   elif pre:I=(R[bs]+off)&M;a6=I
   else:I=(R[bs]+off)&M;a6=None
   if not(0<=I and I+16<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
   d0=_WR[o[0]];d1=_WR[o[1]]
   if d0 is not None:R[d0]=mem[I]&M
   if d1 is not None:R[d1]=mem[I+8]&M
   if a6 is not None:R[bs]=a6
  elif J=="stp":
   op2=o[2];info=_ea2_d.get(op2)
   if info is None:info=_parse_ea2(op2)
   pre,bs,off,rx,_=info;assert rx is None
   if len(o)==4:I=R[bs];a6=(I+(_im_d[o[3]]if o[3]in _im_d else im(o[3])))&M
   elif pre:I=(R[bs]+off)&M;a6=I
   else:I=(R[bs]+off)&M;a6=None
   if not(0<=I and I+16<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
   if has_s1 and pf(I,16,J):continue
   v0=R[o[0]];v1=R[o[1]];mem[I]=v0;mem[I+8]=v1
   if has_dev:sd(I,v0);sd(I+8,v1)
   if a6 is not None:R[bs]=a6
  elif J=="ldr":
   op1=o[1];info=_ea2_d.get(op1)
   if info is None:info=_parse_ea2(op1)
   pre,bs,off,rx,rsh=info
   if rx is not None:assert len(o)==2 and not pre;I=(R[bs]+(R[rx]<<rsh))&M;a6=None
   elif len(o)==3:I=R[bs];a6=(I+(_im_d[o[2]]if o[2]in _im_d else im(o[2])))&M
   elif pre:I=(R[bs]+off)&M;a6=I
   else:I=(R[bs]+off)&M;a6=None
   if not(0<=I and I+8<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
   if has_wfe and not defer_lw and not mem[I]:wfe(mem,a8,ev)
   dst=_WR[o[0]]
   if dst is not None:R[dst]=mem[I]&M
   if a6 is not None:R[bs]=a6
  elif J=="str":
   op1=o[1];info=_ea2_d.get(op1)
   if info is None:info=_parse_ea2(op1)
   pre,bs,off,rx,rsh=info
   if rx is not None:assert len(o)==2 and not pre;I=(R[bs]+(R[rx]<<rsh))&M;a6=None
   elif len(o)==3:I=R[bs];a6=(I+(_im_d[o[2]]if o[2]in _im_d else im(o[2])))&M
   elif pre:I=(R[bs]+off)&M;a6=I
   else:I=(R[bs]+off)&M;a6=None
   if not(0<=I and I+8<=L64):raise AssertionError("data address 0x%x outside 64-bit flat address space"%I)
   if has_s1 and pf(I,8,J):continue
   v0=R[o[0]];mem[I]=v0
   if has_dev:sd(I,v0)
   if a6 is not None:R[bs]=a6
  elif J=="ld64b":
   t,a5=o[0],o[1];xn=_ls_xn.get(a5)
   if xn is None:a5s=a5.strip();xn=a5s[1:-1].replace(",#0","").strip();assert a5s[0]=="["and a5s[-1]=="]"and(xn[0]=="x"or xn=="sp");_ls_xn[a5]=xn
   assert len(o)==2 and t in _ls8,"LS64 Xt must be even and <= 22";rns=_ls8[t];assert xn not in rns,"LS64 LD64B base overlaps Xt..Xt+7";I=R[xn];assert I&63==0,"LS64 address not 64-byte aligned";assert 0<=I and I+64<=L64;assert ls64 is not None and any(lo<=I and I+64<=hi for lo,hi in ls64[0]),"LS64 outside a permitted region"
   if ld64b_fn is not None:
    w0,w1,w2,w3,w4,w5,w6,w7=ld64b_fn(I)
    R[rns[0]]=w0&M;R[rns[1]]=w1&M;R[rns[2]]=w2&M;R[rns[3]]=w3&M;R[rns[4]]=w4&M;R[rns[5]]=w5&M;R[rns[6]]=w6&M;R[rns[7]]=w7&M
   else:
    R[rns[0]]=mem[I]&M;R[rns[1]]=mem[I+8]&M;R[rns[2]]=mem[I+16]&M;R[rns[3]]=mem[I+24]&M;R[rns[4]]=mem[I+32]&M;R[rns[5]]=mem[I+40]&M;R[rns[6]]=mem[I+48]&M;R[rns[7]]=mem[I+56]&M
  elif J=="st64b":
   t,a5=o[0],o[1];xn=_ls_xn.get(a5)
   if xn is None:a5s=a5.strip();xn=a5s[1:-1].replace(",#0","").strip();assert a5s[0]=="["and a5s[-1]=="]"and(xn[0]=="x"or xn=="sp");_ls_xn[a5]=xn
   assert len(o)==2 and t in _ls8,"LS64 Xt must be even and <= 22";rns=_ls8[t];I=R[xn];assert I&63==0,"LS64 address not 64-byte aligned";assert 0<=I and I+64<=L64;assert ls64 is not None and any(lo<=I and I+64<=hi for lo,hi in ls64[1]),"LS64 outside a permitted region"
   if has_s1 and pf(I,64,J):continue
   if st64b_fn is not None:st64b_fn(I,[R[rns[0]],R[rns[1]],R[rns[2]],R[rns[3]],R[rns[4]],R[rns[5]],R[rns[6]],R[rns[7]]])
   else:
    mem[I]=R[rns[0]];mem[I+8]=R[rns[1]];mem[I+16]=R[rns[2]];mem[I+24]=R[rns[3]];mem[I+32]=R[rns[4]];mem[I+40]=R[rns[5]];mem[I+48]=R[rns[6]];mem[I+56]=R[rns[7]]
  elif J=="sub":
   a,o2=R[o[1]],o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   if len(o)==4:sh=o[3].split();assert sh[0]=="lsl"and o2[0]!="#";b=b<<im(sh[1])&M
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(a-b)&M
  elif J=="subs":
   a,o2=R[o[1]],o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   if len(o)==4:sh=o[3].split();assert sh[0]=="lsl"and o2[0]!="#";b=b<<im(sh[1])&M
   t=a+(~b&M)+1;dst=_WR[o[0]]
   if dst is not None:R[dst]=t&M
   st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
  elif J=="sbcs":
   a,o2=R[o[1]],o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   t=a+(~b&M)+fC;dst=_WR[o[0]]
   if dst is not None:R[dst]=t&M
   st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
  elif J=="sbc":
   a,o2=R[o[1]],o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(a+(~b&M)+fC)&M
  elif J=="orr":
   o2=o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   if len(o)==4:assert o2[0]!="#";b=shifted(b,o[3])
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]|b)&M
  elif J=="and":
   o2=o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   if len(o)==4:assert o2[0]!="#";b=shifted(b,o[3])
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]&b)&M
  elif J=="eor":
   o2=o[2];b=_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2])
   if len(o)==4:assert o2[0]!="#";b=shifted(b,o[3])
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]^b)&M
  elif J=="bic":
   o2=o[2];assert o2[0]!="#";b=R[o2]
   if len(o)==4:b=shifted(b,o[3])
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]&(~b&M))&M
  elif J=="mov":
   o1=o[1];dst=_WR[o[0]]
   if dst is not None:R[dst]=(_im_d[o1]if o1 in _im_d else(im(o1)if o1[0]=="#"else R[o1]))&M
  elif J=="extr":
   o3=o[3];sh=_im_d[o3]if o3 in _im_d else im(o3);dst=_WR[o[0]]
   if dst is not None:R[dst]=((R[o[1]]<<64|R[o[2]])>>sh)&M
  elif J=="ubfx":
   o2,o3=o[2],o[3];i2=_im_d[o2]if o2 in _im_d else im(o2);i3=_im_d[o3]if o3 in _im_d else im(o3);assert i2+i3<=64;dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]>>i2)&((1<<i3)-1)
  elif J=="bfxil":
   o2,o3=o[2],o[3];i2=_im_d[o2]if o2 in _im_d else im(o2);i3=_im_d[o3]if o3 in _im_d else im(o3);mask=(1<<i3)-1;dst=_WR[o[0]]
   if dst is not None:R[dst]=((R[o[0]]&~mask)|(R[o[1]]>>i2&mask))&M
  elif J=="bfi":
   o2,o3=o[2],o[3];i2=_im_d[o2]if o2 in _im_d else im(o2);i3=_im_d[o3]if o3 in _im_d else im(o3);mask=((1<<i3)-1)<<i2;dst=_WR[o[0]]
   if dst is not None:R[dst]=((R[o[0]]&~mask)|(R[o[1]]<<i2&mask))&M
  elif J=="lsr":
   o2=o[2];dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]>>(_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2]&63)))&M
  elif J=="lsl":
   o2=o[2];dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]<<(_im_d[o2]if o2 in _im_d else(im(o2)if o2[0]=="#"else R[o2]&63)))&M
  elif J=="csel":
   c=o[3];ok=fC==0 if c=="lo"else fC==1 if c=="hs"else fZ==1 if c=="eq"else fZ==0 if c=="ne"else(fN!=fV if c=="lt"else fN==fV)
   dst=_WR[o[0]]
   if dst is not None:R[dst]=R[o[1]]if ok else R[o[2]]
  elif J=="cinc":
   c=o[2];ok=fC==0 if c=="lo"else fC==1 if c=="hs"else fZ==1 if c=="eq"else fZ==0 if c=="ne"else(fN!=fV if c=="lt"else fN==fV)
   dst=_WR[o[0]]
   if dst is not None:R[dst]=(R[o[1]]+int(ok))&M
  elif J=="cset":
   c=o[1];ok=fC==0 if c=="lo"else fC==1 if c=="hs"else fZ==1 if c=="eq"else fZ==0 if c=="ne"else(fN!=fV if c=="lt"else fN==fV)
   dst=_WR[o[0]]
   if dst is not None:R[dst]=int(ok)
  elif J=="cmp":
   a,o1=R[o[0]],o[1];b=_im_d[o1]if o1 in _im_d else(im(o1)if o1[0]=="#"else R[o1])
   if len(o)==3:assert o[2][:4]=="asr ";b=b-(b>>63<<64)>>im(o[2][4:])&M
   t=a+(~b&M)+1;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63!=b>>63 and st!=a>>63)
  elif J=="cmn":
   a,o1=R[o[0]],o[1];b=_im_d[o1]if o1 in _im_d else(im(o1)if o1[0]=="#"else R[o1])
   t=a+b;st=t>>63&1;fC,fZ,fN,fV=t>>64,int(t&M==0),st,int(a>>63==b>>63 and st!=a>>63)
  elif J=="cbhi":
   if R[o[0]]>R[o[1]]:pc=TG[pc]if pc in TG else tgt(o[2])
  elif J=="cbhs":
   if R[o[0]]>=R[o[1]]:pc=TG[pc]if pc in TG else tgt(o[2])
  elif J=="cbnz":
   if R[o[0]]!=0:pc=TG[pc]if pc in TG else tgt(o[1])
  elif J=="cbz":
   if R[o[0]]==0:pc=TG[pc]if pc in TG else tgt(o[1])
  elif J=="b":
   pc=TG[pc]if pc in TG else tgt(o[0])
  elif J[:2]=="b.":
   c=J[2:];ok=fC==0 if c=="lo"else fC==1 if c=="hs"else fZ==1 if c=="eq"else fZ==0 if c=="ne"else(fN!=fV if c=="lt"else fN==fV)
   if ok:pc=TG[pc]if pc in TG else tgt(o[0])
  elif J=="casp":
   I,a6,bs=ea(o[4],None);va55(nd(I),16)
   assert I%16==0,"CASP address not 16-byte aligned: 0x%x"%I
   if has_s1 and pf(I,16,J):continue
   if casp_fn is not None:v0,v1=casp_fn(I,R[o[0]],R[o[1]],R[o[2]],R[o[3]])
   else:
    v0,v1=mem[I],mem[I+8]
    if v0==R[o[0]]and v1==R[o[1]]:mem[I],mem[I+8]=R[o[2]],R[o[3]]
   wr(o[0],v0);wr(o[1],v1)
  elif J=="msub":wr(o[0],R[o[3]]-R[o[1]]*R[o[2]])
  elif J=="udiv":a,b=R[o[1]],R[o[2]];wr(o[0],0 if b==0 else a//b)
  elif J=="clz":v=R[o[1]];wr(o[0],64-v.bit_length())
  elif J=="tst":o1=o[1];t=R[o[0]]&(_im_d[o1]if o1 in _im_d else(im(o1)if o1[0]=="#"else R[o1]));fN,fZ,fC,fV=(t>>63)&1,int(t==0),0,0
  elif J=="ubfiz":o2,o3=o[2],o[3];i2=_im_d[o2]if o2 in _im_d else im(o2);i3=_im_d[o3]if o3 in _im_d else im(o3);assert i2+i3<=64;wr(o[0],(R[o[1]]&((1<<i3)-1))<<i2)
  elif J=="mvn":assert len(o)==2;wr(o[0],~R[o[1]]&M)
  elif J=="movn":wr(o[0],~(im(o[1])<<(im(o[2].split()[1])if len(o)>2 else 0))&M)
  elif J=="movk":sh=im(o[2].split()[1])if len(o)>2 else 0;wr(o[0],R[o[0]]&~(0xFFFF<<sh)|(im(o[1])&0xFFFF)<<sh)
  elif J in("tbz","tbnz"):
   v=R[o[0]]>>(_im_d[o[1]]if o[1]in _im_d else im(o[1]))&1
   if(v==0)==(J=="tbz"):pc=TG[pc]if pc in TG else tgt(o[2])
  elif J in _cbr:
   a,b=R[o[0]],R[o[1]];sa,sb=a-(1<<64)if a>>63 else a,b-(1<<64)if b>>63 else b
   if(a==b if J=="cbeq"else a!=b if J=="cbne"else sa<sb if J=="cblt"else sa>=sb):pc=TG[pc]if pc in TG else tgt(o[2])
  elif J=="bl":R["x30"]=pc;a7+=1;pc=TG[pc]if pc in TG else tgt(o[0])
  elif J=="ret":
   if a7:a7-=1;pc=R["x30"];continue
   assert R["x30"]==ad,"outermost RET with a clobbered x30";assert not has_dev or len(dev)<4 or dev[4](),"a completed message without a DMB ISH before RET"
   if out_regs is not None:out_regs.update(R);out_regs["nzcv"]=fN<<31|fZ<<30|fC<<29|fV<<28
   return steps
  elif J in("stlr","stlur"):
   a5=o[1].strip()[1:-1].split(",");assert len(o)==2 and(len(a5)==1 if J=="stlr"else-256<=im(a5[1].strip())<256);I,a6,bs=ea(o[1],None);va55(I)
   if has_s1 and pf(I,8,J):continue
   mem[I]=R[o[0]];mon_wr(I)
   if has_dev:sd(I,mem[I])
  elif J=="dmb":
   assert o==["ish"]
   if has_dev and len(dev)>3:dev[3]()
  elif J=="dsb":
   assert o==["sy"]
   if hasattr(mem,"barrier"):mem.barrier()
  elif J=="dc"and o[0]=="cvac":
   va55(nd(R[o[1]]))
   assert hasattr(mem,"clean"),"CVAC needs explicit memory model"
   mem.clean(R[o[1]]&~63)
  elif J=="dc":
   I=R[o[1]];assert o[0]=="zva"and I%2048==0 and not has_dev,"DC ZVA on a 2048-B aligned Normal-memory block only";va55(nd(I),2048)
   if has_s1 and pf(I,2048,J):continue
   if hasattr(mem,"zva2048"):mem.zva2048(I)
   else:
    for k in range(0,2048,8):mem[I+k]=0
  elif J in("stadd","staddl"):
   I,a6,bs=ea(o[1],None);va55(nd(I))
   if has_s1 and pf(I,8,J):continue
   mem[I]=mem[I]+R[o[0]]&M
  elif J in("ldadd","swp"):
   I,a6,bs=ea(o[2],None);va55(nd(I))
   if has_s1 and pf(I,8,J):continue
   if J=="ldadd"and ldadd_fn is not None:wr(o[1],ldadd_fn(I,R[o[0]]))
   else:aa=mem[I];mem[I]=aa+R[o[0]]&M if J=="ldadd"else R[o[0]];wr(o[1],aa)
  elif J=="ldaxr":I,_,_=ea(o[1],None);va55(nd(I));a8[0]=I>>11;wr(o[0],mem[I])
  elif J=="wfe":
   if ev[0]:ev[0]=0
   else:assert has_wfe,"WFE sleep without wake source";wfe(mem,a8,ev);assert ev[0],"WFE wake left event unset";ev[0]=0
  elif J=="blr":
   ac=R[o[0]]
   if blr_bytes:assert ac%4==0 and 0<=ac//4<len(ab),"BLR byte address 0x%x"%ac
   R["x30"]=pc;a7+=1;pc=ac//4 if blr_bytes else ac
  elif J=="mrs"and o[1]=="rndr":
   wr(o[0],mem.rndr());fN=fZ=fC=fV=0
  elif J=="mrs":wr(o[0],fN<<31|fZ<<30|fC<<29|fV<<28 if o[1]=="nzcv" else SR[o[1]])
  elif J=="msr":
   if o[0]=="nzcv":fN,fZ,fC,fV=[R[o[1]]>>i&1 for i in (31,30,29,28)]
   else:SR["elr_el1"]=R[o[1]]
  elif J=="eret":
   # ERET (AArch64_ExceptionReturn): PSTATE from SPSR_EL1 (NZCV, DAIF; EL1h), PC from ELR_EL1
   s_=SR["spsr_el1"];fN,fZ,fC,fV=s_>>31&1,s_>>30&1,s_>>29&1,s_>>28&1;DAIF[0]=s_>>6&15;assert s_&31==0b0101 and SR["elr_el1"]%4==0;pc=SR["elr_el1"]//4;ev[0]=1
  elif J=="adr":wr(o[0],4*(TG[pc]if pc in TG else tgt(o[1])))
  elif J=="br":t=R[o[0]];assert t%4==0 and 0<=t//4<len(ab),"BR target 0x%x"%t;pc=t//4
  elif J=="udf":raise AssertionError("UDF executed at %d"%(4*(pc-1)))
  else:raise ValueError("unsupported instruction: "+J)
