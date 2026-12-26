from __future__ import annotations
import re
from typing import Dict,List,Tuple
_MASK64=(1<<64)-1
_MASK32=(1<<32)-1
_SIGN64=1<<63
ALLOWED_SCALAR_ARMV87_LS64=frozenset({"adc","adcs","add","adds","and","asr","b","b.eq","b.ge","b.gt","b.hi","b.hs","b.le","b.lo","b.ls","b.lt","b.ne","cbnz","cbz","cmn","cmp","csel","csneg","eor","extr","ld64b","ldp","ldr","ldrb","lsl","lsr","madd","mov","movk","movz","msub","mul","neg","orr","ret","sbc","sbcs","smulh","st64b","stp","str","sub","subs","tbnz","tbz","ubfx","umaddl","umulh",})
ALLOWED_SCALAR_ARMV8=ALLOWED_SCALAR_ARMV87_LS64
_VALID_GPR_PAT=r"^(?:[xw](?:[0-9]|[12][0-9]|30)|sp|xzr|wzr)$"
_COND_TOKENS=frozenset({"hi","hs","lo","ls","eq","ne","lt","ge","gt","le"})
def _s64(v:int)->int:
 v&=_MASK64
 return v-(1<<64) if (v&_SIGN64) else v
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
  a3=s[:-1] if s.endswith("!") else s
  if not a3.endswith("]"):
   raise ValueError(f"Malformed memory operand: {op!r}")
  for tok in a3[1:-1].split(","):
   _check_operand_scalar_only(tok.strip(),labels)
  return
 if not re.match(_VALID_GPR_PAT,s):
  raise ValueError(f"Disallowed or non-scalar register/operand: {op!r}")
def parse_and_audit_scalar_asm(path:str)->Tuple[List[Tuple[str,List[str],str]],Dict[str,int]]:
 insns:List[Tuple[str,List[str],str]]=[]
 labels:Dict[str,int]={}
 with open(path,"r",encoding="utf-8") as fh:
  aa=fh.read().splitlines()
 a5=False
 for raw in aa:
  line=re.sub(r"(//|;).*","",raw).strip()
  if not line:
   continue
  if line.startswith("."):
   ae=line.split()[0].lower()
   if a5 and ae in (".align",".p2align",".balign"):
    raise ValueError(f"Disallowed mid-function alignment directive {line!r} in {path}")
   continue
  if line.endswith(":"):
   labels[line[:-1].strip()]=len(insns)
   a5=True
   continue
  a2=line.split(None,1)
  mnem=a2[0].lower()
  if mnem not in ALLOWED_SCALAR_ARMV87_LS64:
   raise ValueError(f"Disallowed non-scalar opcode {mnem!r} in {path}: {raw!r}")
  if mnem=="ret":
   a5=False
  ops:List[str]=[]
  if len(a2)>1:
   buf=""
   a8=0
   for ch in a2[1]:
    if ch=="[":
     a8+=1
    elif ch=="]":
     a8-=1
    if ch=="," and a8==0:
     ops.append(buf.strip())
     buf=""
    else:
     buf+=ch
   if buf.strip():
    ops.append(buf.strip())
  if mnem in ("add","sub") and ops and ops[0]=="sp" and len(ops)>=3 and ops[2].startswith("#"):
   imm_val=int(ops[2][1:],0)
   if imm_val%16!=0:
    raise ValueError(f"SP misaligned ({imm_val}) in {path}: {raw!r}")
  if mnem in ("ld64b","st64b"):
   if len(ops)!=2 or not ops[0].startswith("x") or not ops[1].startswith("[") or not ops[1].endswith("]"):
    raise ValueError(f"Malformed {mnem} operand in {path}: {raw!r}")
   rt=int(ops[0][1:])
   if rt%2!=0 or rt>22:
    raise ValueError(f"{mnem} requires even Rt <= 22, got {ops[0]} in {path}: {raw!r}")
   base_tok=ops[1][1:-1].strip()
   if "," in base_tok:
    raise ValueError(f"{mnem} does not allow offset in {path}: {raw!r}")
   if mnem=="ld64b" and base_tok.startswith("x"):
    rn=int(base_tok[1:])
    if rt<=rn<=rt+7:
     raise ValueError(f"ld64b base {base_tok} overlaps Rt..Rt+7 ({rt}..{rt+7}) in {path}: {raw!r}")
  if mnem=="ubfx":
   if len(ops)!=4 or not ops[2].startswith("#") or not ops[3].startswith("#"):
    raise ValueError(f"Malformed ubfx operand in {path}: {raw!r}")
   lsb=int(ops[2][1:],0)
   width=int(ops[3][1:],0)
   if not (0<=lsb<64 and 1<=width<=64-lsb):
    raise ValueError(f"Invalid ubfx bitfield ({lsb}, {width}) in {path}: {raw!r}")
  if mnem in ("ldp","stp") and len(ops)>=3 and ops[2].startswith("["):
   a3=ops[2][1:-1].split(",")
   if len(a3)==2 and a3[1].strip().startswith("#"):
    off=int(a3[1].strip()[1:],0)
    if off%8!=0 or not (-512<=off<=504):
     raise ValueError(f"{mnem} offset {off} out of [-512, 504] or unaligned in {path}: {raw!r}")
  insns.append((mnem,ops,raw.strip()))
 for _mnem,ops,_raw in insns:
  for op in ops:
   _check_operand_scalar_only(op,labels)
 return insns,labels
class ScalarArm64Emu:
 def __init__(self,mem_bytes:int=2<<20)->None:
  self.mem=bytearray(mem_bytes)
  self.regs=[0]*31
  self.sp=mem_bytes-4096
  self.flag_c=0
  self.flag_z=0
  self.flag_n=0
  self.flag_v=0
  self.last_ls64_ops=0
 def write_u64(self,addr:int,val:int)->None:
  if addr<0 or addr+8>len(self.mem):
   raise IndexError(f"write_u64 OOB addr={addr:#x} mem={len(self.mem):#x}")
  self.mem[addr:addr+8]=(val&_MASK64).to_bytes(8,"little")
 def read_u64(self,addr:int)->int:
  if addr<0 or addr+8>len(self.mem):
   raise IndexError(f"read_u64 OOB addr={addr:#x} mem={len(self.mem):#x}")
  return int.from_bytes(self.mem[addr:addr+8],"little")
 def write_s64(self,addr:int,val:int)->None:
  self.write_u64(addr,val&_MASK64)
 def read_s64(self,addr:int)->int:
  return _s64(self.read_u64(addr))
 def write_u128(self,addr:int,val:int)->None:
  self.write_u64(addr,val&_MASK64)
  self.write_u64(addr+8,(val>>64)&_MASK64)
 def read_u128(self,addr:int)->int:
  return self.read_u64(addr)|(self.read_u64(addr+8)<<64)
 _XREG={f"x{i}":i for i in range(31)}
 _WREG={f"w{i}":i for i in range(31)}
 def _get(self,op:str)->int:
  idx=self._XREG.get(op)
  if idx is not None:
   return self.regs[idx]
  if op in ("xzr","wzr"):
   return 0
  if op=="sp":
   return self.sp
  if op[0]=="#":
   return int(op[1:],0)&_MASK64
  a4=self._WREG.get(op)
  if a4 is not None:
   return self.regs[a4]&_MASK32
  raise ValueError(f"Unknown operand {op!r}")
 def _get_imm_signed(self,op:str)->int:
  return int(op[1:],0)
 def _set(self,op:str,val:int)->None:
  idx=self._XREG.get(op)
  if idx is not None:
   self.regs[idx]=val&_MASK64
   return
  if op in ("xzr","wzr"):
   return
  if op=="sp":
   self.sp=val&_MASK64
   return
  a4=self._WREG.get(op)
  if a4 is not None:
   self.regs[a4]=val&_MASK32
   return
  raise ValueError(f"Unknown destination {op!r}")
 def _apply_shift(self,val:int,sh_op:str)->int:
  af,imm=sh_op.split(None,1)
  amt=int(imm.strip()[1:],0)
  k=af.lower()
  if k=="lsl":
   return (val<<amt)&_MASK64
  if k=="lsr":
   return (val&_MASK64)>>amt
  if k=="asr":
   return (_s64(val)>>amt)&_MASK64
  raise ValueError(f"Unsupported shift {sh_op!r}")
 def _set_add_flags(self,a:int,b:int,c_in:int=0)->int:
  a&=_MASK64
  b&=_MASK64
  s=a+b+c_in
  r=s&_MASK64
  self.flag_c=1 if s>_MASK64 else 0
  self.flag_z=1 if r==0 else 0
  self.flag_n=(r>>63)&1
  sa,sb,sr=(a>>63)&1,(b>>63)&1,(r>>63)&1
  self.flag_v=1 if (sa==sb and sr!=sa) else 0
  return r
 def _set_sub_flags(self,a:int,b:int,borrow:int=0)->int:
  a&=_MASK64
  b&=_MASK64
  ab=(~b)&_MASK64
  c_in=1-borrow
  s=a+ab+c_in
  r=s&_MASK64
  self.flag_c=1 if s>_MASK64 else 0
  self.flag_z=1 if r==0 else 0
  self.flag_n=(r>>63)&1
  sa,sb,sr=(a>>63)&1,(b>>63)&1,(r>>63)&1
  self.flag_v=1 if (sa!=sb and sr!=sa) else 0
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
   return self.flag_z==0 and (self.flag_n==self.flag_v)
  if c=="le":
   return self.flag_z==1 or (self.flag_n!=self.flag_v)
  raise ValueError(f"Unsupported condition {cond!r}")
 def _ea(self,ops:List[str],mem_idx:int)->Tuple[int,str,int]:
  m=ops[mem_idx]
  a3=m[1:-1]
  a2=[p.strip() for p in a3.split(",")]
  a0=a2[0]
  ac=self._get(a0)
  off=0
  a9=0
  if len(a2)==2:
   off=int(a2[1][1:],0) if a2[1].startswith("#") else self._get(a2[1])
  elif len(a2)==3:
   ag=self._get(a2[1])
   off=self._apply_shift(ag,a2[2])
  if mem_idx+1<len(ops):
   a9=int(ops[mem_idx+1][1:],0)
  return (ac+off)&_MASK64,a0,a9
 def run(self,insns:List[Tuple[str,List[str],str]],labels:Dict[str,int],entry:str,args:List[int],max_steps:int=8_000_000,)->int:
  for i in range(31):
   self.regs[i]=0
  for i,v in enumerate(args):
   self.regs[i]=v&_MASK64
  sp0=self.sp
  pc=labels[entry]
  a6=0
  a7=0
  ad=len(insns)
  while 0<=pc<ad:
   if a6>=max_steps:
    raise RuntimeError(f"Emulator step limit exceeded in {entry}")
   mnem,ops,_raw=insns[pc]
   a6+=1
   if mnem=="ret":
    if self.sp!=sp0:
     raise RuntimeError(f"SP unbalanced on ret in {entry}: {self.sp} != {sp0}")
    self.last_ls64_ops=a7
    return a6
   elif mnem=="mov":
    self._set(ops[0],self._get(ops[1]))
   elif mnem=="movz":
    val=self._get(ops[1])
    if len(ops)==3:
     val=self._apply_shift(val,ops[2])
    self._set(ops[0],val)
   elif mnem=="movk":
    cur=self._get(ops[0])
    ah=self._get(ops[1])&0xFFFF
    sh=int(ops[2].split(None,1)[1].strip()[1:],0) if len(ops)==3 else 0
    self._set(ops[0],(cur&~(0xFFFF<<sh))|(ah<<sh))
   elif mnem=="add":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])+v2)
   elif mnem=="adds":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._set_add_flags(self._get(ops[1]),v2,0))
   elif mnem=="adc":
    self._set(ops[0],self._get(ops[1])+self._get(ops[2])+self.flag_c)
   elif mnem=="adcs":
    self._set(ops[0],self._set_add_flags(self._get(ops[1]),self._get(ops[2]),self.flag_c))
   elif mnem=="sub":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])-v2)
   elif mnem=="subs":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._set_sub_flags(self._get(ops[1]),v2,0))
   elif mnem=="sbc":
    self._set(ops[0],self._get(ops[1])-self._get(ops[2])-(1-self.flag_c))
   elif mnem=="sbcs":
    self._set(ops[0],self._set_sub_flags(self._get(ops[1]),self._get(ops[2]),1-self.flag_c))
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
    self._set(ops[0],self._get(ops[1])&self._get(ops[2]))
   elif mnem=="orr":
    v2=self._get(ops[2])
    if len(ops)==4:
     v2=self._apply_shift(v2,ops[3])
    self._set(ops[0],self._get(ops[1])|v2)
   elif mnem=="eor":
    self._set(ops[0],self._get(ops[1])^self._get(ops[2]))
   elif mnem=="lsl":
    self._set(ops[0],(self._get(ops[1])<<self._get(ops[2]))&_MASK64)
   elif mnem=="lsr":
    self._set(ops[0],self._get(ops[1])>>self._get(ops[2]))
   elif mnem=="asr":
    self._set(ops[0],(_s64(self._get(ops[1]))>>self._get(ops[2]))&_MASK64)
   elif mnem=="extr":
    hi,lo,sh=self._get(ops[1]),self._get(ops[2]),self._get(ops[3])
    self._set(ops[0],(((hi<<64)|lo)>>sh)&_MASK64)
   elif mnem=="ubfx":
    lsb=int(ops[2][1:],0)
    width=int(ops[3][1:],0)
    self._set(ops[0],(self._get(ops[1])>>lsb)&((1<<width)-1))
   elif mnem=="mul":
    self._set(ops[0],(self._get(ops[1])*self._get(ops[2]))&_MASK64)
   elif mnem=="umulh":
    self._set(ops[0],(self._get(ops[1])*self._get(ops[2]))>>64)
   elif mnem=="smulh":
    self._set(ops[0],((_s64(self._get(ops[1]))*_s64(self._get(ops[2])))>>64)&_MASK64)
   elif mnem=="madd":
    self._set(ops[0],(self._get(ops[1])*self._get(ops[2])+self._get(ops[3]))&_MASK64)
   elif mnem=="msub":
    self._set(ops[0],(self._get(ops[3])-self._get(ops[1])*self._get(ops[2]))&_MASK64)
   elif mnem=="umaddl":
    v1=self._get(ops[1])&_MASK32
    v2=self._get(ops[2])&_MASK32
    self._set(ops[0],(v1*v2+self._get(ops[3]))&_MASK64)
   elif mnem=="csel":
    self._set(ops[0],self._get(ops[1]) if self._cond_holds(ops[3]) else self._get(ops[2]))
   elif mnem=="csneg":
    self._set(ops[0],self._get(ops[1]) if self._cond_holds(ops[3]) else ((-self._get(ops[2]))&_MASK64))
   elif mnem=="ldr":
    addr,a0,a1=self._ea(ops,1)
    self._set(ops[0],self.read_u64(addr))
    if a1:
     self._set(a0,self._get(a0)+a1)
   elif mnem=="ldrb":
    addr,a0,a1=self._ea(ops,1)
    self._set(ops[0],self.mem[addr])
    if a1:
     self._set(a0,self._get(a0)+a1)
   elif mnem=="str":
    addr,a0,a1=self._ea(ops,1)
    self.write_u64(addr,self._get(ops[0]))
    if a1:
     self._set(a0,self._get(a0)+a1)
   elif mnem=="ldp":
    addr,a0,a1=self._ea(ops,2)
    self._set(ops[0],self.read_u64(addr))
    self._set(ops[1],self.read_u64(addr+8))
    if a1:
     self._set(a0,self._get(a0)+a1)
   elif mnem=="stp":
    addr,a0,a1=self._ea(ops,2)
    self.write_u64(addr,self._get(ops[0]))
    self.write_u64(addr+8,self._get(ops[1]))
    if a1:
     self._set(a0,self._get(a0)+a1)
   elif mnem=="ld64b":
    rt=int(ops[0][1:])
    addr,_base,_pinc=self._ea(ops,1)
    if addr&63:
     raise RuntimeError(f"Unaligned ld64b address 0x{addr:x} in {entry}")
    for k in range(8):
     self.regs[rt+k]=self.read_u64(addr+8*k)
    a7+=1
   elif mnem=="st64b":
    rt=int(ops[0][1:])
    addr,_base,_pinc=self._ea(ops,1)
    if addr&63:
     raise RuntimeError(f"Unaligned st64b address 0x{addr:x} in {entry}")
    for k in range(8):
     self.write_u64(addr+8*k,self.regs[rt+k])
    a7+=1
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
    if ((self._get(ops[0])>>bit)&1)==0:
     pc=labels[ops[2]]
     continue
   elif mnem=="tbnz":
    bit=int(ops[1][1:],0)
    if ((self._get(ops[0])>>bit)&1)!=0:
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
