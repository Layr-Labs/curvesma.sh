# HOT_REORDERED
"""Pure-Python strict scalar ARMv8.7-A (+ls64) static ISA auditor and dynamic functional emulator.
Enforces GPR-only scalar ARMv8.7-A +ls64 opcodes, zero NEON/SIMD/FP/SVE, zero mid-function
alignment directives, 16-byte SP alignment on every stack allocation, strict 64-byte alignment
and even-Rt<=22 / non-overlapping-base rules on ld64b/st64b, and tracks exact retired Ir
alongside exact no-LS64 ARMv8.0-A equivalent Ir (+3 insns per ld64b/st64b)."""
from __future__ import annotations
import re,struct
from typing import Dict,List,Tuple
_U64=struct.Struct('<Q')
_U64X8=struct.Struct('<8Q')
_XREG_IDX={f'x{i}':i for i in range(31)}
_REG_IDX={f'x{i}':i for i in range(31)}
_REG_IDX.update({f'w{i}':i for i in range(31)})
_MASK64=(1 << 64)-1
_BIT64=1 << 64
_MASK32=(1 << 32)-1
_SIGN64=1 << 63
_CS_CAN=tuple((0xC001CAFE00000019+0x0123456789ABCDEF*k)&_MASK64 for k in range(12))
ALLOWED_SCALAR_ARMV87_LS64=frozenset({
"adc","adcs","add","adds","and","asr","b","b.eq","b.ge","b.gt",
"b.hi","b.hs","b.le","b.lo","b.ls","b.lt","b.ne","cbnz","cbz","cmn","cmp",
"csel","csneg","eor","extr","ld64b","ldp","ldr","ldrb","lsl","lsr",
"madd","mov","movk","movz","msub","mul","neg","orr","ret","sbc","sbcs",
"smulh","st64b","stp","str","sub","subs","tbnz","tbz","ubfx","umaddl","umulh",
})
ALLOWED_SCALAR_ARMV8=ALLOWED_SCALAR_ARMV87_LS64
_VALID_GPR_PAT=r"^(?:[xw](?:[0-9]|[12][0-9]|30)|sp|xzr|wzr)$"
_COND_TOKENS=frozenset({"hi","hs","lo","ls","eq","ne","lt","ge","gt","le"})
def _s64(v:int)->int:
 v&=_MASK64
 return v-(1 << 64) if(v&_SIGN64) else v
def _check_operand_scalar_only(op:str,labels:Dict[str,int])->None:
 s=op.strip()
 if s.startswith("#") or s in _COND_TOKENS or s in labels:
  return
 if s.lower().startswith(("lsl ","lsr ","asr ")):
  imm=s.split(None,1)[1].strip()
  if not imm.startswith("#"):
   raise ValueError(f"Non-immediate shift operand: {op!r}")
  return
 if s.startswith("["):
  inner=s[:-1] if s.endswith("!") else s
  if not inner.endswith("]"):
   raise ValueError(f"Malformed memory operand: {op!r}")
  for tok in inner[1:-1].split(","):
   _check_operand_scalar_only(tok.strip(),labels)
  return
 if not re.match(_VALID_GPR_PAT,s) or s in("x18","w18"):
  raise ValueError(f"Disallowed or non-scalar register/operand: {op!r}")
def _split_macro_args(s:str)->List[str]:
 s=s.strip()
 if not s:
  return[]
 out:List[str]=[]
 buf=""
 depth=0
 for ch in s:
  if ch=="[":depth+=1
  elif ch=="]":depth-=1
  if ch=="," and depth==0:
   out.append(buf.strip());buf=""
  else:
   buf+=ch
 if buf.strip():
  out.append(buf.strip())
 return out
def _parse_macro_defs(raw_lines:List[str],path:str)->Tuple[Dict[str,Tuple[List[str],List[str]]],List[str]]:
 macros:Dict[str,Tuple[List[str],List[str]]]={}
 top_lines:List[str]=[]
 cur_name:str=""
 cur_params:List[str]=[]
 cur_body:List[str]=[]
 for raw in raw_lines:
  line=re.sub(r"(//|;).*","",raw).strip()
  if not line:
   continue
  low=line.lower()
  if low.startswith(".macro"):
   if cur_name:
    raise ValueError(f"Nested .macro in {path}: {raw!r}")
   rest=line[6:].strip()
   parts=rest.split(None,1)
   if not parts:
    raise ValueError(f"Empty .macro header in {path}")
   mname=parts[0].lower()
   if mname in macros or mname in ALLOWED_SCALAR_ARMV87_LS64:
    raise ValueError(f"Duplicate or reserved .macro {mname!r} in {path}")
   params=[p.strip() for p in re.split(r"[,\s]+",parts[1].strip()) if p.strip()] if len(parts)>1 else[]
   cur_name,cur_params,cur_body=mname,params,[]
   continue
  if low==".endm":
   if not cur_name:
    raise ValueError(f"Stray .endm in {path}")
   macros[cur_name]=(cur_params,cur_body)
   cur_name=""
   continue
  if cur_name:
   cur_body.append(line)
  else:
   top_lines.append(line)
 if cur_name:
  raise ValueError(f"Unclosed .macro {cur_name!r} in {path}")
 return macros,top_lines
def _expand_gas_macros(raw_lines:List[str],path:str)->List[str]:
 macros,top_lines=_parse_macro_defs(raw_lines,path)
 if not macros:
  return top_lines
 m_cache:Dict[str,List[str]]={}
 def _exp(seq:List[str],depth:int)->Tuple[List[str],bool]:
  if depth>16:
   raise ValueError(f"Macro recursion limit exceeded in {path}")
  out:List[str]=[]
  has_lbl=False
  for ln in seq:
   if ln.startswith("."):
    out.append(ln);continue
   if ln.endswith(":"):
    has_lbl=True;out.append(ln);continue
   pts=ln.split(None,1)
   tok=pts[0].lower()
   if tok in macros:
    params,body=macros[tok]
    if not params:
     if len(pts)>1 and _split_macro_args(pts[1]):
      raise ValueError(f"Macro {tok!r} arity mismatch in {path}: expected 0")
     hit=m_cache.get(tok)
     if hit is not None:
      out.extend(hit);continue
     exp_b,b_lbl=_exp(body,depth+1)
     if b_lbl:
      has_lbl=True
     else:
      m_cache[tok]=exp_b
     out.extend(exp_b);continue
    args=_split_macro_args(pts[1]) if len(pts)>1 else[]
    if len(args)!=len(params):
     raise ValueError(f"Macro {tok!r} arity mismatch in {path}: expected {len(params)}, got {len(args)}")
    order=sorted(range(len(params)),key=lambda i:len(params[i]),reverse=True)
    subbed:List[str]=[]
    for bl in body:
     s=bl
     for i in order:
      pn,av=params[i],args[i]
      s=s.replace("\\"+pn+"\\()",av).replace("\\"+pn,av)
     subbed.append(s)
    exp_s,s_lbl=_exp(subbed,depth+1)
    if s_lbl:
     has_lbl=True
    out.extend(exp_s)
   else:
    out.append(ln)
  return out,has_lbl
 return _exp(top_lines,0)[0]
def _compile_fast_rec(mnem:str,ops:List[str]):
 xr=_XREG_IDX
 if mnem=="smulh":
  d,n,m=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2])
  if d is not None and n is not None and m is not None:return(1,d,n,m)
 elif mnem=="madd":
  d,n,m,a=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2]),xr.get(ops[3])
  if d is not None and n is not None and m is not None and a is not None:return(2,d,n,m,a)
 elif mnem=="msub":
  d,n,m,a=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2]),xr.get(ops[3])
  if d is not None and n is not None and m is not None and a is not None:return(3,d,n,m,a)
 elif mnem=="mul":
  d,n,m=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2])
  if d is not None and n is not None and m is not None:return(4,d,n,m)
 elif mnem=="sub":
  d,n,m=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2])
  if d is not None and n is not None and m is not None:
   if len(ops)==3:return(5,d,n,m,0)
   if len(ops)==4 and ops[3].lower().startswith("lsl #"):
    return(5,d,n,m,int(ops[3].split("#",1)[1],0))
 elif mnem=="add":
  d,n=xr.get(ops[0]),xr.get(ops[1])
  if d is not None and n is not None and len(ops)==3:
   if ops[2].startswith("#"):return(6,d,n,int(ops[2][1:],0)&_MASK64)
   m=xr.get(ops[2])
   if m is not None:return(7,d,n,m)
 elif mnem=="ld64b" and len(ops)==2:
  rt=xr.get(ops[0]);inn=ops[1][1:-1].strip()
  rb=31 if inn=="sp" else xr.get(inn)
  if rt is not None and rb is not None:return(8,rt,rb)
 elif mnem=="st64b" and len(ops)==2:
  rt=xr.get(ops[0]);inn=ops[1][1:-1].strip()
  rb=31 if inn=="sp" else xr.get(inn)
  if rt is not None and rb is not None:return(9,rt,rb)
 elif mnem=="ldp" and len(ops)==3 and not ops[2].endswith("!"):
  r1,r2=xr.get(ops[0]),xr.get(ops[1]);inn=ops[2][1:-1]
  if "," in inn:
   b_s,o_s=[p.strip() for p in inn.split(",",1)]
   rb=31 if b_s=="sp" else xr.get(b_s)
   if r1 is not None and r2 is not None and rb is not None and o_s.startswith("#"):
    return(10,r1,r2,rb,int(o_s[1:],0))
 elif mnem=="umulh":
  d,n,m=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2])
  if d is not None and n is not None and m is not None:return(11,d,n,m)
 elif mnem=="adds" and len(ops)==3:
  d,n,m=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2])
  if d is not None and n is not None and m is not None:return(12,d,n,m)
 elif mnem=="adcs" and len(ops)==3:
  d,n,m=xr.get(ops[0]),xr.get(ops[1]),xr.get(ops[2])
  if d is not None and n is not None and m is not None:return(13,d,n,m)
 return None
_GLOBAL_FAST_CACHE:Dict[int,Tuple[object,List]]={}
class SparseAsmInsns:
 """Internal indexed program, intentionally not a general sequence API.
 
 The parser still expands and audits every instruction and keeps the complete
 compiled fast stream. Fast-executed instructions need no operand lists after
 that audit, so retaining their raw triples would only duplicate storage.
 Supported operations are len(), .fast, .ls64_count and indexing only at a
 slow-stream pc (used by ScalarArm64Emu). The old parser was package-private;
 arbitrary fast-pc indexing, iteration and slicing are deliberately not retained.
 """
 __slots__=("n","slow","fast","ls64_count")
 def __init__(self,n:int,slow:Dict[int,Tuple[str,List[str],str]],fast:List,ls64_count:int)->None:
  self.n=n;self.slow=slow;self.fast=fast;self.ls64_count=ls64_count
 def __len__(self)->int:
  return self.n
 def __getitem__(self,idx:int)->Tuple[str,List[str],str]:
  if idx<0:idx+=self.n
  if not 0<=idx<self.n:raise IndexError(idx)
  return self.slow[idx]
def parse_and_audit_scalar_asm(path:str)->Tuple[SparseAsmInsns,Dict[str,int]]:
 insns:List[Tuple[str,List[str],str]]=[]
 fast_out:List=[]
 labels:Dict[str,int]={}
 with open(path,"r",encoding="utf-8") as fh:
  macros,top_lines=_parse_macro_defs(fh.read().splitlines(),path)
 in_func=False
 line_cache:Dict[str,Tuple[Tuple[str,List[str],str],object]]={}
 lc_get=line_cache.get
 def _parse_one(line:str)->Tuple[Tuple[str,List[str],str],object]:
  cached=lc_get(line)
  if cached is not None:
   return cached
  parts=line.split(None,1)
  mnem=parts[0].lower()
  if mnem not in ALLOWED_SCALAR_ARMV87_LS64:
   raise ValueError(f"Disallowed non-scalar opcode {mnem!r} in {path}: {line!r}")
  ops:List[str]=[]
  if len(parts)>1:
   if "[" not in parts[1]:
    ops=[o.strip() for o in parts[1].split(",") if o.strip()]
   else:
    buf=""
    depth=0
    for ch in parts[1]:
     if ch=="[":
      depth+=1
     elif ch=="]":
      depth-=1
     if ch=="," and depth==0:
      ops.append(buf.strip())
      buf=""
     else:
      buf+=ch
    if buf.strip():
     ops.append(buf.strip())
  if mnem in("add","sub") and ops and ops[0]=="sp" and len(ops)>=3 and ops[2].startswith("#"):
   imm_val=int(ops[2][1:],0)
   if imm_val%16!=0:
    raise ValueError(f"SP misaligned ({imm_val}) in {path}: {line!r}")
  if mnem in("ld64b","st64b"):
   if len(ops)!=2 or not ops[0].startswith("x") or not ops[1].startswith("[") or not ops[1].endswith("]"):
    raise ValueError(f"Malformed {mnem} operand in {path}: {line!r}")
   rt=int(ops[0][1:])
   if rt%2!=0 or rt>22:
    raise ValueError(f"{mnem} requires even Rt <= 22, got {ops[0]} in {path}: {line!r}")
   base_tok=ops[1][1:-1].strip()
   if "," in base_tok:
    raise ValueError(f"{mnem} does not allow offset in {path}: {line!r}")
   if mnem=="ld64b" and base_tok.startswith("x"):
    rn=int(base_tok[1:])
    if rt<=rn<=rt+7:
     raise ValueError(f"ld64b base {base_tok} overlaps Rt..Rt+7 ({rt}..{rt+7}) in {path}: {line!r}")
  if mnem=="ubfx":
   if len(ops)!=4 or not ops[2].startswith("#") or not ops[3].startswith("#"):
    raise ValueError(f"Malformed ubfx operand in {path}: {line!r}")
   lsb=int(ops[2][1:],0)
   width=int(ops[3][1:],0)
   if not(0<=lsb<64 and 1<=width<=64-lsb):
    raise ValueError(f"Invalid ubfx bitfield ({lsb}, {width}) in {path}: {line!r}")
  if mnem in("ldp","stp") and len(ops)>=3 and ops[2].startswith("["):
   _m2=ops[2][:-1] if ops[2].endswith("!") else ops[2]
   inner=_m2[1:-1].split(",")
   if len(inner)==2 and inner[1].strip().startswith("#"):
    off=int(inner[1].strip()[1:],0)
    if off%8!=0 or not(-512<=off<=504):
     raise ValueError(f"{mnem} offset {off} out of [-512, 504] or unaligned in {path}: {line!r}")
  # Raw source text is never used by the interpreter; retain one empty singleton.
  rec=(mnem,ops,"")
  f_rec=_compile_fast_rec(mnem,ops)
  pair=(rec,f_rec)
  line_cache[line]=pair
  return pair
 m_chunk_cache:Dict[str,Tuple[List,List,bool]]={}
 def _emit_seq(seq:List[str],depth:int,dst_i:List,dst_f:List,allow_labels:bool)->Tuple[bool,bool]:
  nonlocal in_func
  if depth>16:
   raise ValueError(f"Macro recursion limit exceeded in {path}")
  saw_special=False
  saw_ret=False
  for line in seq:
   if not line:
    continue
   if line.startswith("."):
    saw_special=True
    dir_tok=line.split()[0].lower()
    if in_func and dir_tok in(".align",".p2align",".balign"):
     raise ValueError(f"Disallowed mid-function alignment directive {line!r} in {path}")
    continue
   if line.endswith(":"):
    saw_special=True
    if allow_labels:
     labels[line[:-1].strip()]=len(dst_i)
     in_func=True
    continue
   if macros:
    pts=line.split(None,1)
    tok=pts[0].lower()
    if tok in macros:
     params,body=macros[tok]
     if not params:
      if len(pts)>1 and _split_macro_args(pts[1]):
       raise ValueError(f"Macro {tok!r} arity mismatch in {path}: expected 0")
      hit=m_chunk_cache.get(tok)
      if hit is not None:
       ci,cf,cr=hit
       dst_i.extend(ci)
       dst_f.extend(cf)
       if cr:
        in_func=False;saw_ret=True
       continue
      tmp_i:List=[]
      tmp_f:List=[]
      sp_b,ret_b=_emit_seq(body,depth+1,tmp_i,tmp_f,False)
      if not sp_b:
       m_chunk_cache[tok]=(tmp_i,tmp_f,ret_b)
       dst_i.extend(tmp_i)
       dst_f.extend(tmp_f)
       if ret_b:
        in_func=False;saw_ret=True
      else:
       saw_special=True
       sp2,ret2=_emit_seq(body,depth+1,dst_i,dst_f,allow_labels)
       if ret2:
        saw_ret=True
      continue
     args=_split_macro_args(pts[1]) if len(pts)>1 else[]
     if len(args)!=len(params):
      raise ValueError(f"Macro {tok!r} arity mismatch in {path}: expected {len(params)}, got {len(args)}")
     order=sorted(range(len(params)),key=lambda i:len(params[i]),reverse=True)
     subbed:List[str]=[]
     for bl in body:
      s=bl
      for i in order:
       pn,av=params[i],args[i]
       s=s.replace("\\"+pn+"\\()",av).replace("\\"+pn,av)
      subbed.append(s)
     sp_s,ret_s=_emit_seq(subbed,depth+1,dst_i,dst_f,allow_labels)
     if sp_s:saw_special=True
     if ret_s:saw_ret=True
     continue
   rec,f_rec=_parse_one(line)
   if rec[0]=="ret":
    in_func=False;saw_ret=True
   dst_i.append(rec)
   dst_f.append(f_rec)
  return saw_special,saw_ret
 _emit_seq(top_lines,0,insns,fast_out,True)
 seen_ops=set()
 for rec_c,_f_c in line_cache.values():
  for op in rec_c[1]:
   if op not in seen_ops:
    seen_ops.add(op)
    _check_operand_scalar_only(op,labels)
 # Preserve every audit and every dynamic check, but do not retain millions
 # of raw operand triples for instructions handled by the compiled fast path.
 slow={i:rec for i,(rec,f_rec) in enumerate(zip(insns,fast_out)) if f_rec is None}
 ls64_count=sum(rec[0] in("ld64b","st64b") for rec in insns)
 return SparseAsmInsns(len(insns),slow,fast_out,ls64_count),labels
class ScalarArm64Emu:
 def __init__(self,mem_bytes:int=2 << 20)->None:
  self.mem=bytearray(mem_bytes)
  self.regs=[0]*31
  self.sp=mem_bytes-4096
  self.flag_c=0
  self.flag_z=0
  self.flag_n=0
  self.flag_v=0
  self.last_ls64_ops=0
  self._flat_ram_read_ok=False
  self._fast_cache=_GLOBAL_FAST_CACHE
 def _get_fast(self,insns)->List:
  if isinstance(insns,SparseAsmInsns):return insns.fast
  is_tup=isinstance(insns,tuple)
  if is_tup:
   iid=id(insns)
   hit=self._fast_cache.get(iid)
   if hit is not None and hit[0] is insns:
    return hit[1]
  out=[_compile_fast_rec(m,o) for m,o,_r in insns]
  if is_tup:
   self._fast_cache[iid]=(insns,out)
  return out
 def write_u64(self,addr:int,val:int)->None:
  if addr<0 or addr+8>len(self.mem):
   raise IndexError(f"write_u64 OOB addr={addr:#x} mem={len(self.mem):#x}")
  _U64.pack_into(self.mem,addr,val&_MASK64)
 def read_u64(self,addr:int)->int:
  if addr<0 or addr+8>len(self.mem):
   raise IndexError(f"read_u64 OOB addr={addr:#x} mem={len(self.mem):#x}")
  return _U64.unpack_from(self.mem,addr)[0]
 def write_s64(self,addr:int,val:int)->None:
  self.write_u64(addr,val&_MASK64)
 def read_s64(self,addr:int)->int:
  return _s64(self.read_u64(addr))
 def write_u128(self,addr:int,val:int)->None:
  self.write_u64(addr,val&_MASK64)
  self.write_u64(addr+8,(val >> 64)&_MASK64)
 def read_u128(self,addr:int)->int:
  return self.read_u64(addr)|(self.read_u64(addr+8)<< 64)
 def _get(self,op:str)->int:
  idx=_REG_IDX.get(op)
  if idx is not None:
   return(self.regs[idx]&_MASK32) if op[0]=="w" else self.regs[idx]
  if op=="sp":
   return self.sp
  if op[0]=="#":
   return int(op[1:],0)&_MASK64
  return 0
 def _get_imm_signed(self,op:str)->int:
  return int(op[1:],0)
 def _set(self,op:str,val:int)->None:
  idx=_REG_IDX.get(op)
  if idx is not None:
   self.regs[idx]=(val&_MASK32) if op[0]=="w" else(val&_MASK64)
   return
  if op=="sp":
   self.sp=val&_MASK64
 def _apply_shift(self,val:int,sh_op:str)->int:
  kind,imm=sh_op.split(None,1)
  amt=int(imm.strip()[1:],0)
  k=kind.lower()
  if k=="lsl":
   return(val << amt)&_MASK64
  if k=="lsr":
   return(val&_MASK64)>> amt
  if k=="asr":
   return(_s64(val)>> amt)&_MASK64
  raise ValueError(f"Unsupported shift {sh_op!r}")
 def _set_add_flags(self,a:int,b:int,c_in:int=0)->int:
  a&=_MASK64
  b&=_MASK64
  s=a+b+c_in
  r=s&_MASK64
  self.flag_c=1 if s>_MASK64 else 0
  self.flag_z=1 if r==0 else 0
  self.flag_n=(r >> 63)&1
  sa,sb,sr=(a >> 63)&1,(b >> 63)&1,(r >> 63)&1
  self.flag_v=1 if(sa==sb and sr!=sa) else 0
  return r
 def _set_sub_flags(self,a:int,b:int,borrow:int=0)->int:
  a&=_MASK64
  b&=_MASK64
  inv_b=(~ b)&_MASK64
  c_in=1-borrow
  s=a+inv_b+c_in
  r=s&_MASK64
  self.flag_c=1 if s>_MASK64 else 0
  self.flag_z=1 if r==0 else 0
  self.flag_n=(r >> 63)&1
  sa,sb,sr=(a >> 63)&1,(b >> 63)&1,(r >> 63)&1
  self.flag_v=1 if(sa!=sb and sr!=sa) else 0
  return r
 def _cond_holds(self,cond:str)->bool:
  c=cond.lower()
  if c=="eq":
   return self.flag_z==1
  if c=="ne":
   return self.flag_z==0
  if c=="hs":
   return self.flag_c==1
  if c=="lo":
   return self.flag_c==0
  if c=="hi":
   return self.flag_c==1 and self.flag_z==0
  if c=="ls":
   return self.flag_c==0 or self.flag_z==1
  if c=="lt":
   return self.flag_n!=self.flag_v
  if c=="ge":
   return self.flag_n==self.flag_v
  if c=="gt":
   return self.flag_z==0 and(self.flag_n==self.flag_v)
  if c=="le":
   return self.flag_z==1 or(self.flag_n!=self.flag_v)
  raise ValueError(f"Unsupported condition {cond!r}")
 def _ea(self,ops:List[str],mem_idx:int)->Tuple[int,str,int]:
  m=ops[mem_idx]
  inner=m[1:-1]
  parts=[p.strip() for p in inner.split(",")]
  base_reg=parts[0]
  base=self._get(base_reg)
  off=0
  post_inc=0
  if len(parts)==2:
   off=int(parts[1][1:],0) if parts[1].startswith("#") else self._get(parts[1])
  elif len(parts)==3:
   idx_v=self._get(parts[1])
   off=self._apply_shift(idx_v,parts[2])
  if mem_idx+1<len(ops):
   post_inc=int(ops[mem_idx+1][1:],0)
  return(base+off)&_MASK64,base_reg,post_inc
 def run(
self,
insns:List[Tuple[str,List[str],str]],
labels:Dict[str,int],
entry:str,
args:List[int],
max_steps:int=8_000_000,
)->int:
  for i in range(19):
   self.regs[i]=0
  for k in range(12):
   self.regs[19+k]=_CS_CAN[k]
  for i,v in enumerate(args):
   self.regs[i]=v&_MASK64
  sp0=self.sp
  pc=labels[entry]
  steps=0
  ls64_ops=0
  n_insns=len(insns)
  fast=self._get_fast(insns)
  regs=self.regs
  mem=self.mem
  mem_len=len(mem)
  fast_r=getattr(self,"_flat_ram_read_ok",False) or (getattr(self.read_u64,"__func__",None) is ScalarArm64Emu.read_u64)
  fast_w=getattr(self.write_u64,"__func__",None) is ScalarArm64Emu.write_u64
  m64=_MASK64;b64=_BIT64;s64=_SIGN64;u8_unp=_U64X8.unpack_from;u8_pk=_U64X8.pack_into;u1_unp=_U64.unpack_from
  while 0<=pc<n_insns:
   if steps>=max_steps:
    raise RuntimeError(f"Emulator step limit exceeded in {entry}")
   steps+=1
   fi=fast[pc]
   if fi is not None:
    op_id=fi[0]
    if op_id==1:
     a=regs[fi[2]];b=regs[fi[3]]
     regs[fi[1]]=(((a-b64 if a>=s64 else a)*(b-b64 if b>=s64 else b))>> 64)&m64
    elif op_id==2:
     regs[fi[1]]=(regs[fi[2]]*regs[fi[3]]+regs[fi[4]])&m64
    elif op_id==3:
     regs[fi[1]]=(regs[fi[4]]-regs[fi[2]]*regs[fi[3]])&m64
    elif op_id==5:
     sh=fi[4]
     regs[fi[1]]=(regs[fi[2]]-((regs[fi[3]]<< sh)&m64 if sh else regs[fi[3]]))&m64
    elif op_id==8:
     rt=fi[1];rb=fi[2]
     addr=self.sp if rb==31 else regs[rb]
     if addr&63:raise RuntimeError(f"Unaligned ld64b address 0x{addr:x} in {entry}")
     if fast_r and 0<=addr and addr+64<=mem_len:
      regs[rt:rt+8]=u8_unp(mem,addr)
     else:
      for k in range(8):regs[rt+k]=self.read_u64(addr+8*k)
     ls64_ops+=1
    elif op_id==9:
     rt=fi[1];rb=fi[2]
     addr=self.sp if rb==31 else regs[rb]
     if addr&63:raise RuntimeError(f"Unaligned st64b address 0x{addr:x} in {entry}")
     if fast_w and 0<=addr and addr+64<=mem_len:
      u8_pk(mem,addr,*regs[rt:rt+8])
     else:
      for k in range(8):self.write_u64(addr+8*k,regs[rt+k])
     ls64_ops+=1
    elif op_id==6:
     regs[fi[1]]=(regs[fi[2]]+fi[3])&m64
    elif op_id==7:
     regs[fi[1]]=(regs[fi[2]]+regs[fi[3]])&m64
    elif op_id==4:
     regs[fi[1]]=(regs[fi[2]]*regs[fi[3]])&m64
    elif op_id==10:
     rb=fi[3]
     addr=((self.sp if rb==31 else regs[rb])+fi[4])&m64
     if fast_r and 0<=addr and addr+16<=mem_len:
      regs[fi[1]]=u1_unp(mem,addr)[0]
      regs[fi[2]]=u1_unp(mem,addr+8)[0]
     else:
      regs[fi[1]]=self.read_u64(addr)
      regs[fi[2]]=self.read_u64(addr+8)
    elif op_id==11:
     regs[fi[1]]=(regs[fi[2]]*regs[fi[3]])>> 64
    elif op_id==12:
     a=regs[fi[2]];b=regs[fi[3]];s=a+b;r=s&m64
     regs[fi[1]]=r
     self.flag_c=1 if s>m64 else 0
     self.flag_z=1 if r==0 else 0
     self.flag_n=(r>> 63)&1
     sa=(a>> 63)&1;self.flag_v=1 if(sa==((b>> 63)&1) and ((r>> 63)&1)!=sa) else 0
    else:
     a=regs[fi[2]];b=regs[fi[3]];s=a+b+self.flag_c;r=s&m64
     regs[fi[1]]=r
     self.flag_c=1 if s>m64 else 0
     self.flag_z=1 if r==0 else 0
     self.flag_n=(r>> 63)&1
     sa=(a>> 63)&1;self.flag_v=1 if(sa==((b>> 63)&1) and ((r>> 63)&1)!=sa) else 0
    pc+=1
    continue
   mnem,ops,_raw=insns[pc]
   if mnem=="smulh":
    self._set(ops[0],((_s64(self._get(ops[1]))*_s64(self._get(ops[2])))>> 64)&_MASK64)
   elif mnem=="mul":
    self._set(ops[0],(self._get(ops[1])*self._get(ops[2]))&_MASK64)
   elif mnem=="madd":
    self._set(ops[0],(self._get(ops[1])*self._get(ops[2])+self._get(ops[3]))&_MASK64)
   elif mnem=="msub":
    self._set(ops[0],(self._get(ops[3])-self._get(ops[1])*self._get(ops[2]))&_MASK64)
   elif mnem=="add":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])+v2)
   elif mnem=="sub":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])-v2)
   elif mnem=="ld64b":
    rt=_REG_IDX[ops[0]]
    addr,_base,_pinc=self._ea(ops,1)
    if addr&63:
     raise RuntimeError(f"Unaligned ld64b address 0x{addr:x} in {entry}")
    if addr>=0 and addr+64<=len(self.mem) and fast_r:
     self.regs[rt:rt+8]=_U64X8.unpack_from(self.mem,addr)
    else:
     for k in range(8):
      self.regs[rt+k]=self.read_u64(addr+8*k)
    ls64_ops+=1
   elif mnem=="st64b":
    rt=_REG_IDX[ops[0]]
    addr,_base,_pinc=self._ea(ops,1)
    if addr&63:
     raise RuntimeError(f"Unaligned st64b address 0x{addr:x} in {entry}")
    if addr>=0 and addr+64<=len(self.mem) and getattr(self.write_u64,"__func__",None) is ScalarArm64Emu.write_u64:
     _U64X8.pack_into(self.mem,addr,*self.regs[rt:rt+8])
    else:
     for k in range(8):
      self.write_u64(addr+8*k,self.regs[rt+k])
    ls64_ops+=1
   elif mnem=="umulh":
    self._set(ops[0],(self._get(ops[1])*self._get(ops[2]))>> 64)
   elif mnem=="adds":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._set_add_flags(self._get(ops[1]),v2,0))
   elif mnem=="adcs":
    self._set(ops[0],self._set_add_flags(self._get(ops[1]),self._get(ops[2]),self.flag_c))
   elif mnem=="subs":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._set_sub_flags(self._get(ops[1]),v2,0))
   elif mnem=="sbcs":
    self._set(ops[0],self._set_sub_flags(self._get(ops[1]),self._get(ops[2]),1-self.flag_c))
   elif mnem=="ldp":
    addr,base_reg,pinc=self._ea(ops,2)
    self._set(ops[0],self.read_u64(addr))
    self._set(ops[1],self.read_u64(addr+8))
    if pinc:
     self._set(base_reg,self._get(base_reg)+pinc)
   elif mnem=="stp":
    addr,base_reg,pinc=self._ea(ops,2)
    self.write_u64(addr,self._get(ops[0]))
    self.write_u64(addr+8,self._get(ops[1]))
    if pinc:
     self._set(base_reg,self._get(base_reg)+pinc)
   elif mnem=="ldr":
    addr,base_reg,pinc=self._ea(ops,1)
    self._set(ops[0],self.read_u64(addr))
    if pinc:
     self._set(base_reg,self._get(base_reg)+pinc)
   elif mnem=="str":
    addr,base_reg,pinc=self._ea(ops,1)
    self.write_u64(addr,self._get(ops[0]))
    if pinc:
     self._set(base_reg,self._get(base_reg)+pinc)
   elif mnem=="mov":
    self._set(ops[0],self._get(ops[1]))
   elif mnem=="ret":
    if self.sp!=sp0:
     raise RuntimeError(f"SP unbalanced on ret in {entry}: {self.sp} != {sp0}")
    for k in range(12):
     if self.regs[19+k]!=_CS_CAN[k]:
      raise RuntimeError(f"Callee-saved x{19+k} clobbered in {entry}")
    self.last_ls64_ops=ls64_ops
    return steps
   elif mnem=="movz":
    val=self._get(ops[1])
    if len(ops)==3:
     val=self._apply_shift(val,ops[2])
    self._set(ops[0],val)
   elif mnem=="movk":
    cur=self._get(ops[0])
    imm16=self._get(ops[1])&0xFFFF
    sh=int(ops[2].split(None,1)[1].strip()[1:],0) if len(ops)==3 else 0
    self._set(ops[0],(cur&~(0xFFFF << sh))|(imm16 << sh))
   elif mnem=="adc":
    self._set(ops[0],self._get(ops[1])+self._get(ops[2])+self.flag_c)
   elif mnem=="sbc":
    self._set(ops[0],self._get(ops[1])-self._get(ops[2])-(1-self.flag_c))
   elif mnem=="cmp":
    v2=self._get(ops[1])
    if len(ops)==3:
     v2=self._apply_shift(v2,ops[2])
    self._set_sub_flags(self._get(ops[0]),v2,0)
   elif mnem=="cmn":
    self._set_add_flags(self._get(ops[0]),self._get(ops[1]),0)
   elif mnem=="neg":
    self._set(ops[0],(-self._get(ops[1]))&_MASK64)
   elif mnem=="and":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])&v2)
   elif mnem=="orr":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])|v2)
   elif mnem=="eor":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])^v2)
   elif mnem=="lsl":
    self._set(ops[0],(self._get(ops[1])<< self._get(ops[2]))&_MASK64)
   elif mnem=="lsr":
    self._set(ops[0],self._get(ops[1])>> self._get(ops[2]))
   elif mnem=="asr":
    self._set(ops[0],(_s64(self._get(ops[1]))>> self._get(ops[2]))&_MASK64)
   elif mnem=="extr":
    hi,lo,sh=self._get(ops[1]),self._get(ops[2]),self._get(ops[3])
    self._set(ops[0],(((hi << 64)|lo)>> sh)&_MASK64)
   elif mnem=="ubfx":
    lsb=int(ops[2][1:],0)
    width=int(ops[3][1:],0)
    self._set(ops[0],(self._get(ops[1])>> lsb)&((1 << width)-1))
   elif mnem=="umaddl":
    v1=self._get(ops[1])&_MASK32
    v2=self._get(ops[2])&_MASK32
    self._set(ops[0],(v1*v2+self._get(ops[3]))&_MASK64)
   elif mnem=="csel":
    self._set(ops[0],self._get(ops[1]) if self._cond_holds(ops[3]) else self._get(ops[2]))
   elif mnem=="csneg":
    self._set(ops[0],self._get(ops[1]) if self._cond_holds(ops[3]) else((-self._get(ops[2]))&_MASK64))
   elif mnem=="ldrb":
    addr,base_reg,pinc=self._ea(ops,1)
    self._set(ops[0],self.mem[addr])
    if pinc:
     self._set(base_reg,self._get(base_reg)+pinc)
   elif mnem=="cbz":
    if self._get(ops[0])==0:
     pc=labels[ops[1]]
     continue
   elif mnem=="cbnz":
    if self._get(ops[0])!=0:
     pc=labels[ops[1]]
     continue
   elif mnem=="tbz":
    bit=int(ops[1][1:],0)
    if((self._get(ops[0])>> bit)&1)==0:
     pc=labels[ops[2]]
     continue
   elif mnem=="tbnz":
    bit=int(ops[1][1:],0)
    if((self._get(ops[0])>> bit)&1)!=0:
     pc=labels[ops[2]]
     continue
   elif mnem=="b":
    pc=labels[ops[0]]
    continue
   elif mnem.startswith("b."):
    if self._cond_holds(mnem[2:]):
     pc=labels[ops[0]]
     continue
   else:
    raise ValueError(f"Unhandled opcode {mnem!r}")
   pc+=1
  raise RuntimeError(f"Fell off end of function {entry}")
