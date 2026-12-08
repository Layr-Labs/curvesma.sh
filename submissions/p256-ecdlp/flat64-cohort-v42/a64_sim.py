"""Exact scalar AArch64 (ARMv8.7-A +ls64 +lse +rng) flat 64-bit simulator.
Models standard flat 64-bit byte-addressed local RAM in [0, 2^64) per node,
plus five physically separate bounded 1-packet hardware FIFO ports mapped in a
standard 4 KiB MMIO window [PORT_BASE, PORT_BASE + 0x1000):
  - PORT_COL     (PORT_BASE + 0x000): 257-line (16,448 B) TX + 257-line (16,448 B) RX
  - PORT_ROW     (PORT_BASE + 0x100): 257-line (16,448 B) TX + 257-line (16,448 B) RX
  - PORT_YPIPE   (PORT_BASE + 0x200): 512-line (32,768 B) TX + 512-line (32,768 B) RX
  - PORT_BAR_COL (PORT_BASE + 0x300):   1-line (   64 B) TX +   1-line (   64 B) RX
  - PORT_BAR_ROW (PORT_BASE + 0x400):   1-line (   64 B) TX +   1-line (   64 B) RX
Total bounded FIFO storage per node: 131,584 B (128.5 KiB).
Each port supports BOTH single-instruction 64B FEAT_LS64 access (st64b at +0x40,
ld64b at +0xC0) AND the no-LS64 sequential scalar 8-word subaccess protocol
(four stp/str across +0x40..+0x78 committing the 64B line on +0x78; four ldp/ldr
across +0xC0..+0xF8 popping the 64B line on +0xF8).
Each core implements the standard ARMv8 1-bit Event Register + WFE wakeup
semantics driven solely by 0->1 transitions of RX_READY or TX_READY on its own
5 local ports (zero spurious wakeups, zero external barrier magic, zero races).
"""
from __future__ import annotations
import re
from collections import deque
from dataclasses import dataclass,field
from typing import Callable,Dict,List,Optional,Tuple
MASK64=(1<<64)-1
PORT_BASE=0xFFC9_1000_0000_0000
PORT_END=PORT_BASE+0x1000
PORT_COL_BASE=PORT_BASE+0x000
PORT_ROW_BASE=PORT_BASE+0x100
PORT_YPIPE_BASE=PORT_BASE+0x200
PORT_BAR_COL_BASE=PORT_BASE+0x300
PORT_BAR_ROW_BASE=PORT_BASE+0x400
OFF_TX_PEER=0x00
OFF_STATUS=0x10
OFF_TX_DATA=0x40
OFF_RX_PEER=0x80
OFF_RX_DATA=0xC0
PORT_TX_PEER=PORT_COL_BASE+OFF_TX_PEER
PORT_STATUS=PORT_COL_BASE+OFF_STATUS
PORT_TX_DATA=PORT_COL_BASE+OFF_TX_DATA
PORT_RX_PEER=PORT_COL_BASE+OFF_RX_PEER
PORT_RX_DATA=PORT_COL_BASE+OFF_RX_DATA
class BoundedPort:
 """Strict 1-packet TX / 1-packet RX bounded hardware FIFO channel."""
 def __init__(
  self,
  default_lines: int,
  max_lines: int,
  name: str="port",
  tx_sink: Optional[List[Tuple[int,List[Tuple[int,...]]]]]=None,
 )->None:
  assert 1<=default_lines<=max_lines
  self.default_lines=default_lines
  self.max_lines=max_lines
  self.name=name
  self.tx_sink=tx_sink
  self.tx_state: str="empty"
  self.tx_peer: int=0
  self.tx_expected_lines: int=0
  self.tx_buf: List[Tuple[int,...]]=[]
  self.rx_occupied: bool=False
  self.rx_peer: int=0
  self.rx_buf: deque[Tuple[int,...]]=deque()
  self._tx_sub_words: List[int]=[]
  self._rx_sub_idx: int=0
  self.tx_packets_sent: int=0
  self.rx_packets_recvd: int=0
  self.tx_transitions: int=0
  self.rx_transitions: int=0
 @property
 def tx_ready(self)->bool:
  return self.tx_state=="empty"
 @property
 def tx_committed(self)->bool:
  return self.tx_state=="committed"
 @property
 def rx_ready(self)->bool:
  return self.rx_occupied
 def can_accept_rx(self)->bool:
  return not self.rx_occupied
 def total_fifo_bytes(self)->int:
  return 2*self.max_lines*64
 def status(self)->int:
  return (2 if self.rx_occupied else 0)|(1 if self.tx_state=="empty" else 0)
 def set_tx_peer(self,raw_val: int)->None:
  assert self.tx_state=="empty",(
   f"{self.name}: TX FIFO overflow (tx_state={self.tx_state}, "
   f"peer={self.tx_peer}, lines={len(self.tx_buf)}/{self.tx_expected_lines})"
  )
  raw_val&=MASK64
  peer=raw_val&0xFFFF_FFFF_FFFF
  n_lines=(raw_val>>48)&0xFFFF
  if n_lines==0:
   n_lines=self.default_lines
  assert 1<=n_lines<=self.max_lines,(
   f"{self.name}: invalid packet length {n_lines} (max {self.max_lines})"
  )
  self.tx_peer=peer
  self.tx_expected_lines=n_lines
  self.tx_buf=[]
  self._tx_sub_words=[]
  self.tx_state="building"
 def push_tx_64b(self,words: Tuple[int,...])->None:
  assert len(words)==8
  assert not self._tx_sub_words,f"{self.name}: st64b mixed with partial scalar TX subaccess"
  assert self.tx_state=="building",(
   f"{self.name}: TX data push when tx_state={self.tx_state}"
  )
  assert len(self.tx_buf)<self.tx_expected_lines,(
   f"{self.name}: TX line overflow ({len(self.tx_buf)} >= {self.tx_expected_lines})"
  )
  self.tx_buf.append(tuple(w&MASK64 for w in words))
  if len(self.tx_buf)==self.tx_expected_lines:
   self.tx_state="committed"
   if self.tx_sink is not None:
    pkt=self.take_committed_tx()
    self.tx_sink.append(pkt)
 def push_tx_word(self,word_idx: int,val: int)->None:
  """no-LS64 scalar TX subaccess: sequential writes to +0x40..+0x78; word 7 commits line."""
  assert self.tx_state=="building",f"{self.name}: scalar TX word in tx_state={self.tx_state}"
  assert word_idx==len(self._tx_sub_words),(
   f"{self.name}: out-of-order scalar TX subaccess word {word_idx} != expected {len(self._tx_sub_words)}"
  )
  self._tx_sub_words.append(val&MASK64)
  if len(self._tx_sub_words)==8:
   words=tuple(self._tx_sub_words)
   self._tx_sub_words=[]
   self.push_tx_64b(words)
 def take_committed_tx(self)->Tuple[int,List[Tuple[int,...]]]:
  assert self.tx_state=="committed",f"{self.name}: take_committed_tx in state {self.tx_state}"
  peer=self.tx_peer
  lines=self.tx_buf
  self.tx_buf=[]
  self.tx_expected_lines=0
  self.tx_state="empty"
  self.tx_packets_sent+=1
  self.tx_transitions+=1
  return peer,lines
 def deliver_rx(self,src_peer: int,lines: List[Tuple[int,...]],preserve_hdr: bool=False)->None:
  assert not self.rx_occupied,f"{self.name}: RX FIFO overflow (already occupied)"
  assert 1<=len(lines)<=self.max_lines,(
   f"{self.name}: RX packet length {len(lines)} exceeds max {self.max_lines}"
  )
  self.rx_peer=(src_peer&MASK64) if preserve_hdr else (src_peer&0xFFFF_FFFF_FFFF)
  self.rx_buf=deque(tuple(w&MASK64 for w in ln) for ln in lines)
  self.rx_occupied=True
  self.rx_packets_recvd+=1
  self.rx_transitions+=1
 def read_rx_peer(self)->int:
  assert self.rx_occupied,f"{self.name}: RX_PEER read on empty RX FIFO"
  return self.rx_peer
 def pop_rx_64b(self)->Tuple[int,...]:
  assert self.rx_occupied and self.rx_buf,f"{self.name}: RX_DATA underflow"
  assert self._rx_sub_idx==0,f"{self.name}: ld64b mixed with partial scalar RX subaccess"
  ln=self.rx_buf.popleft()
  if not self.rx_buf:
   self.rx_occupied=False
  return ln
 def pop_rx_word(self,word_idx: int)->int:
  """no-LS64 scalar RX subaccess: sequential reads from +0xC0..+0xF8; word 7 pops line."""
  assert self.rx_occupied and self.rx_buf,f"{self.name}: scalar RX underflow"
  assert word_idx==self._rx_sub_idx,(
   f"{self.name}: out-of-order scalar RX subaccess word {word_idx} != expected {self._rx_sub_idx}"
  )
  val=self.rx_buf[0][word_idx]
  self._rx_sub_idx+=1
  if self._rx_sub_idx==8:
   self._rx_sub_idx=0
   self.pop_rx_64b()
  return val
class PortBank:
 """Five physically separate bounded-FIFO ports in [PORT_BASE, PORT_BASE+0x1000)."""
 def __init__(
  self,
  tx_sinks: Optional[Dict[str,List[Tuple[int,List[Tuple[int,...]]]]]]=None,
 )->None:
  sinks=tx_sinks or {}
  self.col=BoundedPort(256,257,"PORT_COL",tx_sink=sinks.get("col"))
  self.row=BoundedPort(256,257,"PORT_ROW",tx_sink=sinks.get("row"))
  self.yp=BoundedPort(512,512,"PORT_YPIPE",tx_sink=sinks.get("yp"))
  self.bar_col=BoundedPort(1,1,"PORT_BAR_COL",tx_sink=sinks.get("bar_col"))
  self.bar_row=BoundedPort(1,1,"PORT_BAR_ROW",tx_sink=sinks.get("bar_row"))
  self._by_base: Dict[int,BoundedPort]={
   PORT_COL_BASE: self.col,
   PORT_ROW_BASE: self.row,
   PORT_YPIPE_BASE: self.yp,
   PORT_BAR_COL_BASE: self.bar_col,
   PORT_BAR_ROW_BASE: self.bar_row,
  }
 def all_ports(self)->Tuple[BoundedPort,...]:
  return (self.col,self.row,self.yp,self.bar_col,self.bar_row)
 def total_fifo_bytes(self)->int:
  return sum(p.total_fifo_bytes() for p in self.all_ports())
 def _resolve(self,addr: int)->Tuple[BoundedPort,int]:
  base=addr&~0xFF
  off=addr&0xFF
  assert base in self._by_base,f"Bad port MMIO address {hex(addr)}"
  return self._by_base[base],off
 def load64(self,addr: int)->int:
  port,off=self._resolve(addr)
  if off==OFF_STATUS:
   return port.status()
  if off==OFF_RX_PEER:
   return port.read_rx_peer()
  if OFF_RX_DATA<=off<OFF_RX_DATA+64 and (off&7)==0:
   return port.pop_rx_word((off-OFF_RX_DATA)>>3)
  raise AssertionError(f"Bad port load64 {hex(addr)}")
 def store64(self,addr: int,val: int)->None:
  port,off=self._resolve(addr)
  if off==OFF_TX_PEER:
   port.set_tx_peer(val)
   return
  if OFF_TX_DATA<=off<OFF_TX_DATA+64 and (off&7)==0:
   port.push_tx_word((off-OFF_TX_DATA)>>3,val)
   return
  raise AssertionError(f"Bad port store64 {hex(addr)}")
 def load64b(self,addr: int)->Tuple[int,...]:
  port,off=self._resolve(addr)
  assert off==OFF_RX_DATA,f"Bad port ld64b {hex(addr)}"
  return port.pop_rx_64b()
 def store64b(self,addr: int,vals: Tuple[int,...])->None:
  port,off=self._resolve(addr)
  assert off==OFF_TX_DATA,f"Bad port st64b {hex(addr)}"
  port.push_tx_64b(vals)
class SwitchPortBank(PortBank):
 """8-input / 8-output static 1-to-1 point-to-point FIFO bank for scalar switch cores."""
 def __init__(self,default_lines: int=256,max_lines: int=257)->None:
  self.in_ports=[BoundedPort(default_lines,max_lines,f"SW_IN{i}") for i in range(8)]
  self.out_ports=[BoundedPort(default_lines,max_lines,f"SW_OUT{i}") for i in range(8)]
  self._by_base: Dict[int,BoundedPort]={}
  for i in range(8):
   self._by_base[PORT_BASE+(i<<8)]=self.in_ports[i]
   self._by_base[PORT_BASE+((8+i)<<8)]=self.out_ports[i]
 def all_ports(self)->Tuple[BoundedPort,...]:
  return tuple(self.in_ports)+tuple(self.out_ports)
class FlatMemory:
 """Standard flat 64-bit byte-addressed local memory in [0, 2^64)."""
 def __init__(self,ports: Optional[PortBank]=None)->None:
  self.words: Dict[int,int]={}
  self.ports=ports
  self.zva_count=0
  self.ld64b_count=0
  self.st64b_count=0
  self.ldadd_count=0
 def _check_addr(self,addr: int,align: int)->int:
  addr&=MASK64
  assert addr%align==0,f"Unaligned access {hex(addr)} (align {align})"
  return addr
 def load64(self,addr: int)->int:
  a=self._check_addr(addr,8)
  if PORT_BASE<=a<PORT_END:
   assert self.ports is not None,f"Port MMIO access {hex(a)} with no PortBank"
   return self.ports.load64(a)
  return self.words.get(a,0)
 def store64(self,addr: int,val: int)->None:
  a=self._check_addr(addr,8)
  v=val&MASK64
  if PORT_BASE<=a<PORT_END:
   assert self.ports is not None,f"Port MMIO access {hex(a)} with no PortBank"
   self.ports.store64(a,v)
   return
  if v==0:
   self.words.pop(a,None)
  else:
   self.words[a]=v
 def load64b(self,addr: int)->Tuple[int,...]:
  a=self._check_addr(addr,64)
  self.ld64b_count+=1
  if PORT_BASE<=a<PORT_END:
   assert self.ports is not None,f"Port MMIO access {hex(a)} with no PortBank"
   return self.ports.load64b(a)
  return tuple(self.words.get((a+8*i)&MASK64,0) for i in range(8))
 def store64b(self,addr: int,vals: Tuple[int,...])->None:
  a=self._check_addr(addr,64)
  assert len(vals)==8
  self.st64b_count+=1
  if PORT_BASE<=a<PORT_END:
   assert self.ports is not None,f"Port MMIO access {hex(a)} with no PortBank"
   self.ports.store64b(a,vals)
   return
  for i,v in enumerate(vals):
   self.store64((a+8*i)&MASK64,v)
 def ldadd64(self,addr: int,delta: int)->int:
  a=self._check_addr(addr,8)
  assert not (PORT_BASE<=a<PORT_END),"ldadd forbidden on MMIO port"
  self.ldadd_count+=1
  old=self.words.get(a,0)
  new=(old+delta)&MASK64
  if new==0:
   self.words.pop(a,None)
  else:
   self.words[a]=new
  return old
 def dc_zva_2048(self,addr: int)->None:
  a=(addr&MASK64)&~2047
  assert not (PORT_BASE<=a<PORT_END),"dc zva forbidden on MMIO port"
  self.zva_count+=1
  for off in range(0,2048,8):
   self.words.pop((a+off)&MASK64,None)
 def write_u256(self,addr: int,val: int)->None:
  for i in range(4):
   self.store64(addr+8*i,(val>>(64*i))&MASK64)
 def read_u256(self,addr: int)->int:
  out=0
  for i in range(4):
   out|=self.load64(addr+8*i)<<(64*i)
  return out
 def write_node_ctx(
  self,
  ctx_addr: int,
  h2_ptrs: int=0,
  hh_base: int=0,
  cand_base: int=0,
  cand_cnt_ptr: int=0,
  cand_cap: int=0,
  req_base: int=0,
  req_cnt_ptr: int=0,
  req_cap: int=0,
 )->None:
  """Populate the uniform 96B NodeCtx structure expected by all assembled kernels."""
  fields=(
   PORT_COL_BASE,
   PORT_ROW_BASE,
   PORT_YPIPE_BASE,
   h2_ptrs,
   hh_base,
   cand_base,
   cand_cnt_ptr,
   cand_cap,
   req_base,
   req_cnt_ptr,
   req_cap,
   0,
  )
  for i,v in enumerate(fields):
   self.store64(ctx_addr+8*i,v)
_REG_CACHE: Dict[str,int]={
 ** {f"x{i}": i for i in range(31)},
 ** {f"w{i}": i for i in range(31)},
 "xzr": 31,"wzr": 31,"sp": 32,"lr": 30,
}
_IMM_CACHE: Dict[str,int]={}
def _parse_reg(tok: str)->int:
 v=_REG_CACHE.get(tok)
 if v is not None:
  return v
 t=tok.strip().lower()
 v=_REG_CACHE.get(t)
 assert v is not None,f"Bad reg: {tok!r}"
 _REG_CACHE[tok]=v
 return v
def _parse_imm(tok: str)->int:
 v=_IMM_CACHE.get(tok)
 if v is not None:
  return v
 t=tok.strip()
 if t.startswith("#"):
  t=t[1:].strip()
 v=int(t,0)
 _IMM_CACHE[tok]=v
 return v
def _split_ops(s: str)->List[str]:
 out: List[str]=[]
 depth=0
 cur: List[str]=[]
 for ch in s:
  if ch=="[":
   depth+=1
  elif ch=="]":
   depth-=1
  if ch=="," and depth==0:
   out.append("".join(cur).strip())
   cur=[]
  else:
   cur.append(ch)
 if cur:
  out.append("".join(cur).strip())
 return out
@dataclass
class CoreState:
 """Architectural state of one scalar AArch64 core with ARMv8 Event Register."""
 mem: FlatMemory
 pc: int=MASK64
 regs: List[int]=field(default_factory=lambda: [0]*33)
 N: int=0
 Z: int=0
 C: int=0
 V: int=0
 rndr_fn: Optional[Callable[[],int]]=None
 steps: int=0
 wfe_count: int=0
 wfe_sleeps: int=0
 waiting_wfe: bool=False
 event_reg: bool=False
 halted: bool=False
 def signal_event(self)->bool:
  """ARMv8 port 0->1 event: wakes sleeping core or sets 1-bit Event Register."""
  if self.waiting_wfe:
   self.waiting_wfe=False
   return True
  self.event_reg=True
  return False
 def regs_dict(self)->Dict[str,int]:
  out={f"x{i}": self.regs[i] for i in range(31)}
  out["sp"]=self.regs[32]
  return out
class AArch64Sim:
 """Instruction-exact scalar AArch64 interpreter over FlatMemory."""
 def __init__(self,asm_text: str)->None:
  self.insns: List[Tuple[str,List[str],str]]=[]
  self.labels: Dict[str,int]={}
  self._parse(asm_text)
 def _parse(self,asm_text: str)->None:
  for raw_line in asm_text.splitlines():
   line=raw_line.split("//",1)[0].split(";",1)[0].strip()
   if not line or line.startswith("."):
    continue
   while ":" in line:
    m=re.match(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$",line)
    if not m:
     break
    lbl,line=m.group(1),m.group(2).strip()
    self.labels[lbl]=len(self.insns)
    if not line:
     break
   if not line:
    continue
   parts=line.split(None,1)
   mnem=parts[0].lower()
   ops=_split_ops(parts[1]) if len(parts)>1 else []
   self.insns.append((mnem,ops,line))
 @staticmethod
 def _add64(a: int,b: int,c_in: int=0)->Tuple[int,int,int,int,int]:
  a&=MASK64
  b&=MASK64
  full=a+b+c_in
  res=full&MASK64
  n=(res>>63)&1
  z=1 if res==0 else 0
  c=1 if full>MASK64 else 0
  sa=a>>63
  sb=b>>63
  sr=res>>63
  v=1 if (sa==sb and sr!=sa) else 0
  return res,n,z,c,v
 @staticmethod
 def _cond_holds(cc: str,n: int,z: int,c: int,v: int)->bool:
  if cc=="eq":
   return z==1
  if cc=="ne":
   return z==0
  if cc in ("cs","hs"):
   return c==1
  if cc in ("cc","lo"):
   return c==0
  if cc=="mi":
   return n==1
  if cc=="pl":
   return n==0
  if cc=="hi":
   return c==1 and z==0
  if cc=="ls":
   return c==0 or z==1
  if cc=="ge":
   return n==v
  if cc=="lt":
   return n!=v
  if cc=="gt":
   return z==0 and n==v
  if cc=="le":
   return z==1 or n!=v
  raise AssertionError(f"Unsupported cond: {cc}")
 @staticmethod
 def _parse_mem(op: str,regs: List[int])->Tuple[int,Optional[int],int]:
  """Parse [Xn], [Xn, #imm], [Xn, #imm]!, or [Xn], #imm. Returns (addr, wb_reg, wb_val)."""
  s=op.strip()
  if s.endswith("!"):
   inner=s[1:-2].strip()
   parts=_split_ops(inner)
   rn=_parse_reg(parts[0])
   off=_parse_imm(parts[1]) if len(parts)>1 else 0
   addr=(regs[rn]+off)&MASK64
   return addr,rn,addr
  assert s.startswith("[") and s.endswith("]"),f"Bad mem op: {op!r}"
  parts=_split_ops(s[1:-1])
  rn=_parse_reg(parts[0])
  base=regs[rn]
  if len(parts)==1:
   return base,None,0
  if len(parts)==2:
   if parts[1].startswith("#") or parts[1][0] in "-0123456789":
    return (base+_parse_imm(parts[1]))&MASK64,None,0
   rm=_parse_reg(parts[1])
   return (base+regs[rm])&MASK64,None,0
  rm=_parse_reg(parts[1])
  sh_tok=parts[2].lower().split()
  assert sh_tok[0]=="lsl"
  sh=_parse_imm(sh_tok[1])
  return (base+((regs[rm]<<sh)&MASK64))&MASK64,None,0
 def init_core(
  self,
  entry: str,
  init_regs: Dict[str,int],
  mem: FlatMemory,
  rndr_fn: Optional[Callable[[],int]]=None,
  sp_init: int=0x8313_001F_FFFF_0000,
 )->CoreState:
  regs=[0]*33
  regs[32]=sp_init&MASK64
  regs[30]=MASK64
  for k,v in init_regs.items():
   idx=_parse_reg(k)
   if idx!=31:
    regs[idx]=v&MASK64
  return CoreState(mem=mem,pc=self.labels[entry],regs=regs,rndr_fn=rndr_fn)
 def reset_call(self,core: CoreState,entry: str,init_regs: Dict[str,int])->None:
  """Start a new kernel invocation on an existing CoreState (preserving sp & event_reg)."""
  core.regs[30]=MASK64
  for k,v in init_regs.items():
   idx=_parse_reg(k)
   if idx!=31:
    core.regs[idx]=v&MASK64
  core.pc=self.labels[entry]
  core.halted=False
  core.waiting_wfe=False
 def step_core(self,core: CoreState)->None:
  """Retire exactly one scalar AArch64 instruction on core."""
  if core.halted or core.waiting_wfe:
   return
  pc=core.pc
  if pc==MASK64:
   core.halted=True
   return
  assert 0<=pc<len(self.insns),f"PC out of bounds: {pc}"
  mnem,ops,raw=self.insns[pc]
  regs=core.regs
  mem=core.mem
  N,Z,C,V=core.N,core.Z,core.C,core.V
  core.steps+=1
  next_pc=pc+1
  def rget(idx: int)->int:
   return 0 if idx==31 else regs[idx]
  def rset(idx: int,val: int)->None:
   if idx!=31:
    regs[idx]=val&MASK64
  if mnem=="nop":
   pass
  elif mnem=="wfe":
   core.wfe_count+=1
   if core.event_reg:
    core.event_reg=False
   else:
    core.waiting_wfe=True
    core.wfe_sleeps+=1
  elif mnem=="ret":
   next_pc=regs[30]
  elif mnem=="bl":
   regs[30]=pc+1
   next_pc=self.labels[ops[0]]
  elif mnem=="b":
   next_pc=self.labels[ops[0]]
  elif mnem.startswith("b."):
   if self._cond_holds(mnem[2:],N,Z,C,V):
    next_pc=self.labels[ops[0]]
  elif mnem=="cbz":
   if rget(_parse_reg(ops[0]))==0:
    next_pc=self.labels[ops[1]]
  elif mnem=="cbnz":
   if rget(_parse_reg(ops[0]))!=0:
    next_pc=self.labels[ops[1]]
  elif mnem=="tbz":
   if ((rget(_parse_reg(ops[0]))>>_parse_imm(ops[1]))&1)==0:
    next_pc=self.labels[ops[2]]
  elif mnem=="tbnz":
   if ((rget(_parse_reg(ops[0]))>>_parse_imm(ops[1]))&1)==1:
    next_pc=self.labels[ops[2]]
  elif mnem=="mov":
   rd=_parse_reg(ops[0])
   if ops[1].startswith("#") or ops[1][0] in "-0123456789":
    rset(rd,_parse_imm(ops[1]))
   else:
    rset(rd,rget(_parse_reg(ops[1])))
  elif mnem=="movz":
   rd=_parse_reg(ops[0])
   imm=_parse_imm(ops[1])
   sh=_parse_imm(ops[2].split()[1]) if len(ops)>2 else 0
   rset(rd,imm<<sh)
  elif mnem=="movk":
   rd=_parse_reg(ops[0])
   imm=_parse_imm(ops[1])&0xFFFF
   sh=_parse_imm(ops[2].split()[1]) if len(ops)>2 else 0
   cur=rget(rd)&~(0xFFFF<<sh)
   rset(rd,cur|(imm<<sh))
  elif mnem=="movn":
   rd=_parse_reg(ops[0])
   imm=_parse_imm(ops[1])
   sh=_parse_imm(ops[2].split()[1]) if len(ops)>2 else 0
   rset(rd,(~(imm<<sh))&MASK64)
  elif mnem in ("add","adds","sub","subs"):
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   if ops[2].startswith("#") or ops[2][0] in "-0123456789":
    op2=_parse_imm(ops[2])
    if len(ops)>3:
     st=ops[3].lower().split()
     assert st[0]=="lsl"
     op2=(op2<<_parse_imm(st[1]))&MASK64
   else:
    op2=rget(_parse_reg(ops[2]))
    if len(ops)>3:
     st=ops[3].lower().split()
     sh=_parse_imm(st[1])
     if st[0]=="lsl":
      op2=(op2<<sh)&MASK64
     elif st[0]=="lsr":
      op2=op2>>sh
     else:
      raise AssertionError(f"Unsupported shift in {raw}")
   if mnem in ("sub","subs"):
    res,n,z,c,v=self._add64(rn,(~op2)&MASK64,1)
   else:
    res,n,z,c,v=self._add64(rn,op2,0)
   rset(rd,res)
   if mnem.endswith("s"):
    N,Z,C,V=n,z,c,v
  elif mnem in ("adc","adcs","sbc","sbcs"):
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   rm=rget(_parse_reg(ops[2]))
   if mnem in ("sbc","sbcs"):
    res,n,z,c,v=self._add64(rn,(~rm)&MASK64,C)
   else:
    res,n,z,c,v=self._add64(rn,rm,C)
   rset(rd,res)
   if mnem.endswith("s"):
    N,Z,C,V=n,z,c,v
  elif mnem in ("neg","negs"):
   rd=_parse_reg(ops[0])
   rm=rget(_parse_reg(ops[1]))
   res,n,z,c,v=self._add64(0,(~rm)&MASK64,1)
   rset(rd,res)
   if mnem=="negs":
    N,Z,C,V=n,z,c,v
  elif mnem in ("cmp","cmn"):
   rn=rget(_parse_reg(ops[0]))
   op2=_parse_imm(ops[1]) if (ops[1].startswith("#") or ops[1][0] in "-0123456789") else rget(_parse_reg(ops[1]))
   if len(ops)>2:
    st=ops[2].lower().split()
    sh=_parse_imm(st[1])
    if st[0]=="lsl":
     op2=(op2<<sh)&MASK64
    elif st[0]=="lsr":
     op2=(op2>>sh)&MASK64
    else:
     raise AssertionError(f"Unsupported shift in {raw}")
   if mnem=="cmp":
    _,N,Z,C,V=self._add64(rn,(~op2)&MASK64,1)
   else:
    _,N,Z,C,V=self._add64(rn,op2,0)
  elif mnem in ("and","ands","orr","eor","bic","tst"):
   if mnem=="tst":
    rd=31
    rn=rget(_parse_reg(ops[0]))
    op_src=ops[1]
    rest=ops[2:]
   else:
    rd=_parse_reg(ops[0])
    rn=rget(_parse_reg(ops[1]))
    op_src=ops[2]
    rest=ops[3:]
   op2=_parse_imm(op_src) if (op_src.startswith("#") or op_src[0] in "-0123456789") else rget(_parse_reg(op_src))
   if rest:
    st=rest[0].lower().split()
    sh=_parse_imm(st[1])
    if st[0]=="lsl":
     op2=(op2<<sh)&MASK64
    elif st[0]=="lsr":
     op2=op2>>sh
    else:
     raise AssertionError(f"Unsupported shift in {raw}")
   if mnem in ("and","ands","tst"):
    res=(rn&op2)&MASK64
   elif mnem=="orr":
    res=(rn|op2)&MASK64
   elif mnem=="eor":
    res=(rn^op2)&MASK64
   else:
    res=(rn&(~op2))&MASK64
   rset(rd,res)
   if mnem in ("ands","tst"):
    N,Z,C,V=(res>>63)&1,1 if res==0 else 0,0,0
  elif mnem=="mvn":
   rset(_parse_reg(ops[0]),(~rget(_parse_reg(ops[1])))&MASK64)
  elif mnem in ("lsl","lsr","asr"):
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   sh=(_parse_imm(ops[2]) if ops[2].startswith("#") else rget(_parse_reg(ops[2])))&63
   if mnem=="lsl":
    rset(rd,(rn<<sh)&MASK64)
   elif mnem=="lsr":
    rset(rd,rn>>sh)
   else:
    sval=rn-(1<<64) if (rn>>63) else rn
    rset(rd,(sval>>sh)&MASK64)
  elif mnem=="extr":
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   rm=rget(_parse_reg(ops[2]))
   lsb=_parse_imm(ops[3])
   assert 0<=lsb<64
   comb=(rn<<64)|rm
   rset(rd,(comb>>lsb)&MASK64)
  elif mnem=="ubfx":
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   lsb=_parse_imm(ops[2])
   width=_parse_imm(ops[3])
   rset(rd,(rn>>lsb)&((1<<width)-1))
  elif mnem=="bfi":
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   lsb=_parse_imm(ops[2])
   width=_parse_imm(ops[3])
   mask=((1<<width)-1)<<lsb
   cur=rget(rd)&~mask
   rset(rd,cur|((rn&((1<<width)-1))<<lsb))
  elif mnem=="bfxil":
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   lsb=_parse_imm(ops[2])
   width=_parse_imm(ops[3])
   mask=(1<<width)-1
   cur=rget(rd)&~mask
   rset(rd,cur|((rn>>lsb)&mask))
  elif mnem=="mul":
   rset(_parse_reg(ops[0]),(rget(_parse_reg(ops[1]))*rget(_parse_reg(ops[2])))&MASK64)
  elif mnem=="madd":
   rset(_parse_reg(ops[0]),(rget(_parse_reg(ops[1]))*rget(_parse_reg(ops[2]))+rget(_parse_reg(ops[3])))&MASK64)
  elif mnem=="umulh":
   rset(_parse_reg(ops[0]),(rget(_parse_reg(ops[1]))*rget(_parse_reg(ops[2])))>>64)
  elif mnem=="csel":
   rd=_parse_reg(ops[0])
   v=rget(_parse_reg(ops[1])) if self._cond_holds(ops[3].lower(),N,Z,C,V) else rget(_parse_reg(ops[2]))
   rset(rd,v)
  elif mnem=="cinc":
   rd=_parse_reg(ops[0])
   rn=rget(_parse_reg(ops[1]))
   rset(rd,rn+(1 if self._cond_holds(ops[2].lower(),N,Z,C,V) else 0))
  elif mnem=="cset":
   rset(_parse_reg(ops[0]),1 if self._cond_holds(ops[1].lower(),N,Z,C,V) else 0)
  elif mnem=="ldr":
   rt=_parse_reg(ops[0])
   if len(ops)==3 and ops[1].startswith("[") and ops[1].endswith("]"):
    rn=_parse_reg(ops[1][1:-1])
    addr=regs[rn]
    rset(rt,mem.load64(addr))
    regs[rn]=(addr+_parse_imm(ops[2]))&MASK64
   else:
    addr,wb_r,wb_v=self._parse_mem(ops[1],regs)
    rset(rt,mem.load64(addr))
    if wb_r is not None:
     regs[wb_r]=wb_v
  elif mnem=="str":
   rt=_parse_reg(ops[0])
   if len(ops)==3 and ops[1].startswith("[") and ops[1].endswith("]"):
    rn=_parse_reg(ops[1][1:-1])
    addr=regs[rn]
    mem.store64(addr,rget(rt))
    regs[rn]=(addr+_parse_imm(ops[2]))&MASK64
   else:
    addr,wb_r,wb_v=self._parse_mem(ops[1],regs)
    mem.store64(addr,rget(rt))
    if wb_r is not None:
     regs[wb_r]=wb_v
  elif mnem=="ldp":
   rt1,rt2=_parse_reg(ops[0]),_parse_reg(ops[1])
   if len(ops)==4 and ops[2].startswith("[") and ops[2].endswith("]"):
    rn=_parse_reg(ops[2][1:-1])
    addr=regs[rn]
    v1,v2=mem.load64(addr),mem.load64((addr+8)&MASK64)
    rset(rt1,v1)
    rset(rt2,v2)
    regs[rn]=(addr+_parse_imm(ops[3]))&MASK64
   else:
    addr,wb_r,wb_v=self._parse_mem(ops[2],regs)
    v1,v2=mem.load64(addr),mem.load64((addr+8)&MASK64)
    rset(rt1,v1)
    rset(rt2,v2)
    if wb_r is not None:
     regs[wb_r]=wb_v
  elif mnem=="stp":
   rt1,rt2=_parse_reg(ops[0]),_parse_reg(ops[1])
   if len(ops)==4 and ops[2].startswith("[") and ops[2].endswith("]"):
    rn=_parse_reg(ops[2][1:-1])
    addr=regs[rn]
    mem.store64(addr,rget(rt1))
    mem.store64((addr+8)&MASK64,rget(rt2))
    regs[rn]=(addr+_parse_imm(ops[3]))&MASK64
   else:
    addr,wb_r,wb_v=self._parse_mem(ops[2],regs)
    mem.store64(addr,rget(rt1))
    mem.store64((addr+8)&MASK64,rget(rt2))
    if wb_r is not None:
     regs[wb_r]=wb_v
  elif mnem=="ld64b":
   rt=_parse_reg(ops[0])
   assert ops[1].startswith("[") and ops[1].endswith("]") and "," not in ops[1],f"Bad ld64b addr: {raw}"
   rn=_parse_reg(ops[1][1:-1])
   assert 0<=rt<=22 and (rt%2==0),f"Invalid LD64B Xt: {raw}"
   assert not (rt<=18<=rt+7),f"LD64B x18 overlap forbidden: {raw}"
   assert not (rt<=rn<=rt+7),f"ARMv8.7-A LD64B overlap forbidden: {raw}"
   vals=mem.load64b(rget(rn))
   for i in range(8):
    rset(rt+i,vals[i])
  elif mnem=="st64b":
   rt=_parse_reg(ops[0])
   assert ops[1].startswith("[") and ops[1].endswith("]") and "," not in ops[1],f"Bad st64b addr: {raw}"
   rn=_parse_reg(ops[1][1:-1])
   assert 0<=rt<=22 and (rt%2==0),f"Invalid ST64B Xt: {raw}"
   assert not (rt<=18<=rt+7),f"ST64B x18 overlap forbidden: {raw}"
   assert not (rt<=rn<=rt+7),f"ARMv8.7-A ST64B overlap forbidden: {raw}"
   vals=tuple(rget(rt+i) for i in range(8))
   mem.store64b(rget(rn),vals)
  elif mnem=="ldadd":
   rs,rt=_parse_reg(ops[0]),_parse_reg(ops[1])
   assert ops[2].startswith("[") and ops[2].endswith("]") and "," not in ops[2],f"Bad ldadd addr: {raw}"
   rn=_parse_reg(ops[2][1:-1])
   old=mem.ldadd64(rget(rn),rget(rs))
   rset(rt,old)
  elif mnem=="dc":
   assert ops[0].lower()=="zva",f"Unsupported dc: {raw}"
   mem.dc_zva_2048(rget(_parse_reg(ops[1])))
  elif mnem=="mrs":
   rd=_parse_reg(ops[0])
   assert ops[1].lower()=="rndr",f"Unsupported mrs: {raw}"
   assert core.rndr_fn is not None,"rndr_fn required for mrs Xd, rndr"
   rset(rd,core.rndr_fn())
   N,Z,C,V=0,0,0,0
  else:
   raise AssertionError(f"Unsupported instruction: {raw}")
  core.N,core.Z,core.C,core.V=N,Z,C,V
  core.pc=next_pc
  if next_pc==MASK64:
   core.halted=True
 def run(
  self,
  entry: str,
  init_regs: Dict[str,int],
  mem: FlatMemory,
  rndr_fn: Optional[Callable[[],int]]=None,
  max_steps: int=5_000_000,
 )->Tuple[Dict[str,int],int]:
  core=self.init_core(entry,init_regs,mem,rndr_fn=rndr_fn)
  while not core.halted:
   assert core.steps<max_steps,(
    f"Step cap {max_steps} exceeded at PC={core.pc}: {self.insns[core.pc][2]}"
   )
   self.step_core(core)
   assert not core.waiting_wfe,(
    f"Standalone core entered WFE at PC={core.pc} without concurrent fabric"
   )
  return core.regs_dict(),core.steps
class MeshClusterSim:
 """Concurrent multi-node AArch64 mesh simulator over strict 1-packet bounded FIFOs.
 Every node (r, c) has its own flat 64-bit memory and 5 physically separate
 1-packet hardware FIFO ports (PORT_COL, PORT_ROW, PORT_YPIPE, PORT_BAR_COL,
 PORT_BAR_ROW; 131,584 B total). A committed TX packet is transferred ONLY
 when the destination's matching 1-packet RX FIFO is empty; any circular wait
 immediately raises RuntimeError. Quiescence is established solely by the
 nodes' own distributed AArch64 barrier kernels (zero host-side shortcuts).
 """
 def __init__(
  self,
  sim: AArch64Sim,
  rows: int,
  cols: int,
  ypipe_route_fn: Optional[Callable[[int,int,int],Tuple[int,int]]]=None,
 )->None:
  self.sim=sim
  self.rows=rows
  self.cols=cols
  self.ypipe_route_fn=ypipe_route_fn
  self.ports: Dict[Tuple[int,int],PortBank]={}
  self.mems: Dict[Tuple[int,int],FlatMemory]={}
  self.cores: Dict[Tuple[int,int],CoreState]={}
  self.tasks: Dict[Tuple[int,int],deque[Tuple[str,Dict[str,int]]]]={}
  self.delivered_counts: Dict[str,int]={
   "col": 0,"row": 0,"yp": 0,"bar_col": 0,"bar_row": 0,
  }
  self._rr_tick=0
  for r in range(rows):
   for c in range(cols):
    pb=PortBank()
    mem=FlatMemory(ports=pb)
    core=CoreState(mem=mem,halted=True)
    core.regs[32]=0x8313_001F_FFFF_0000
    self.ports[(r,c)]=pb
    self.mems[(r,c)]=mem
    self.cores[(r,c)]=core
    self.tasks[(r,c)]=deque()
 def queue_call(self,coord: Tuple[int,int],entry: str,init_regs: Dict[str,int])->None:
  self.tasks[coord].append((entry,dict(init_regs)))
 def _start_next_task(self,coord: Tuple[int,int])->bool:
  core=self.cores[coord]
  if core.halted and self.tasks[coord]:
   entry,init_regs=self.tasks[coord].popleft()
   self.sim.reset_call(core,entry,init_regs)
   return True
  return False
 def _route_dest(
  self,src: Tuple[int,int],chan: str,dst_peer: int
 )->Tuple[Tuple[int,int],int]:
  r,c=src
  if chan in ("col","bar_col"):
   assert 0<=dst_peer<self.rows,f"{chan} dst_peer {dst_peer} out of [0, {self.rows})"
   return (dst_peer,c),r
  if chan in ("row","bar_row"):
   assert 0<=dst_peer<self.cols,f"{chan} dst_peer {dst_peer} out of [0, {self.cols})"
   return (r,dst_peer),c
  assert chan=="yp"
  if self.ypipe_route_fn is not None:
   dst=self.ypipe_route_fn(r,c,dst_peer)
  else:
   dst=(dst_peer//self.cols,dst_peer%self.cols)
   assert dst in self.ports,f"YPIPE dst_peer {dst_peer} -> {dst} out of mesh"
  return dst,r*self.cols+c
 def deliver_all_ready(self)->int:
  """Transfer every committed TX packet whose target 1-packet RX FIFO is empty."""
  total=0
  coords=list(self.ports.keys())
  n=len(coords)
  while True:
   moved=0
   shift=self._rr_tick%n
   self._rr_tick+=1
   ordered=coords[shift:]+coords[: shift]
   for src in ordered:
    spb=self.ports[src]
    for chan,sport in (
     ("row",spb.row),("col",spb.col),("yp",spb.yp),
     ("bar_row",spb.bar_row),("bar_col",spb.bar_col),
    ):
     if not sport.tx_committed:
      continue
     dst,src_id=self._route_dest(src,chan,sport.tx_peer)
     dport=getattr(self.ports[dst],chan)
     if not dport.can_accept_rx():
      continue
     _,lines=sport.take_committed_tx()
     dport.deliver_rx(src_id,lines)
     self.cores[src].signal_event()
     self.cores[dst].signal_event()
     self.delivered_counts[chan]+=1
     moved+=1
     total+=1
   if moved==0:
    break
  return total
 def has_pending_packets(self)->bool:
  for pb in self.ports.values():
   for p in pb.all_ports():
    if p.tx_state!="empty" or p.rx_occupied:
     return True
  return False
 def run_until_all_halted(
  self,
  quantum: int=17,
  max_total_steps: int=20_000_000,
 )->int:
  """Execute all queued AArch64 tasks concurrently until every core halts naturally.
  Performs ZERO host-side quiescence injection or RX servicing: nodes must
  drain channels and synchronize exclusively via their own AArch64 code.
  Raises RuntimeError immediately on any bounded-FIFO deadlock.
  """
  coords=list(self.cores.keys())
  for coord in coords:
   self._start_next_task(coord)
  total_steps=0
  while True:
   delivered=self.deliver_all_ready()
   if all(self.cores[c].halted and not self.tasks[c] for c in coords):
    break
   progressed=0
   for coord in coords:
    self._start_next_task(coord)
    core=self.cores[coord]
    for _ in range(quantum):
     if core.halted or core.waiting_wfe:
      break
     self.sim.step_core(core)
     progressed+=1
     total_steps+=1
     assert total_steps<max_total_steps,(
      f"MeshClusterSim step cap {max_total_steps} exceeded"
     )
    delivered+=self.deliver_all_ready()
    self._start_next_task(coord)
   if progressed==0 and delivered==0:
    diag=[]
    for coord in coords:
     core=self.cores[coord]
     pb=self.ports[coord]
     diag.append(
      f"{coord}: halted={core.halted} wfe={core.waiting_wfe} ev={core.event_reg} "
      f"pc={core.pc} col=({pb.col.tx_state},{pb.col.rx_occupied}) "
      f"row=({pb.row.tx_state},{pb.row.rx_occupied}) "
      f"yp=({pb.yp.tx_state},{pb.yp.rx_occupied}) "
      f"bc=({pb.bar_col.tx_state},{pb.bar_col.rx_occupied}) "
      f"br=({pb.bar_row.tx_state},{pb.bar_row.rx_occupied})"
     )
    raise RuntimeError("DEADLOCK DETECTED in MeshClusterSim:\n"+"\n".join(diag))
  return total_steps
 def verify_wfe_wakeup_bound(self)->Dict[Tuple[int,int],Tuple[int,int]]:
  """Assert WFE_count <= sum(TX_transitions + RX_transitions) across all 5 ports on every node."""
  out: Dict[Tuple[int,int],Tuple[int,int]]={}
  for coord,core in self.cores.items():
   pb=self.ports[coord]
   transitions=sum(p.tx_transitions+p.rx_transitions for p in pb.all_ports())
   assert core.wfe_count<=transitions,(
    f"WFE bound violated at {coord}: wfe={core.wfe_count} > trans={transitions}"
   )
   out[coord]=(core.wfe_count,transitions)
  return out
class SwitchedAxisClusterSim:
 """Concurrent 64-endpoint, 2-stage radix-8 (8x8) scalar-switched butterfly simulator.

 Wires 64 endpoints over TWO physically separate 2-stage radix-8 butterfly networks
 built strictly from static 1-to-1 point-to-point 1-packet hardware FIFOs:
 - DATA network (`PORT_ROW`): 16 scalar AArch64 switch cores (`8` Stage-0 + `8` Stage-1)
  executing `sw8_step_p256` with in-band bit-47 MARKER wave absorption & broadcast.
 - BARRIER network (`PORT_BAR_ROW`): 16 physically separate scalar AArch64 switch cores
  executing `sw8_step_p256` for the 64-node binary barrier tree (`PORT_BAR_ROW`).
 Supports adversarial freezing of any subset of switch cores to verify switch-inclusive
 quiescence (zero premature barrier completion while packets remain buffered in switches).
 """
 def __init__(self,sim: AArch64Sim)->None:
  self.sim=sim
  self.n_ep=64
  self.ep_ports: List[PortBank]=[]
  self.ep_mems: List[FlatMemory]=[]
  self.ep_cores: List[CoreState]=[]
  self.ep_tasks: List[deque]=[]
  self.ctx_addrs: List[int]=[]
  self.tree_addrs: List[int]=[]
  self.hh_base=0x0000_0000_0000_0000
  self.cand_base=0xFFD0_0000_0000_0000
  self.req_base=0xFFE0_0000_0000_0000
  self.scr_base=0xFFC9_0000_0000_0000
  for i in range(self.n_ep):
   pb=PortBank()
   mem=FlatMemory(ports=pb)
   core=CoreState(mem=mem,halted=True)
   core.regs[32]=0xFFC9_0000_0008_0000
   ctx=self.scr_base+0x1000
   tree=self.scr_base+0x1100
   cand_cnt=self.scr_base+0x1200
   req_cnt=self.scr_base+0x1208
   for off,val in (
    (0x00,PORT_COL_BASE),(0x08,PORT_ROW_BASE),(0x10,PORT_YPIPE_BASE),
    (0x18,0xFFC8_0080_0000_0000),(0x20,self.hh_base),(0x28,self.cand_base),
    (0x30,cand_cnt),(0x38,16),(0x40,self.req_base),(0x48,req_cnt),
    (0x50,16),(0x58,0),
   ):
    mem.store64(ctx+off,val)
   c0=2*i+1
   c1=2*i+2
   n_ch=(1 if c0<self.n_ep else 0)+(1 if c1<self.n_ep else 0)
   par=((i-1)//2) if i>0 else MASK64
   mem.store64(tree+0x00,PORT_BAR_ROW_BASE)
   mem.store64(tree+0x08,n_ch)
   mem.store64(tree+0x10,par)
   mem.store64(tree+0x18,c0 if c0<self.n_ep else 0)
   mem.store64(tree+0x20,c1 if c1<self.n_ep else 0)
   self.ep_ports.append(pb)
   self.ep_mems.append(mem)
   self.ep_cores.append(core)
   self.ep_tasks.append(deque())
   self.ctx_addrs.append(ctx)
   self.tree_addrs.append(tree)
  self.sw_ports: Dict[Tuple[str,int,int],SwitchPortBank]={}
  self.sw_mems: Dict[Tuple[str,int,int],FlatMemory]={}
  self.sw_cores: Dict[Tuple[str,int,int],CoreState]={}
  self.sw_cfgs: Dict[Tuple[str,int,int],int]={}
  self.sw_pkt_counts: Dict[Tuple[str,int,int],Dict[int,int]]={}
  self.sw_marker_waves: Dict[Tuple[str,int,int],int]={}
  for net,dflt,mx in (("data",256,257),("bar",1,1)):
   for stg in (0,1):
    for idx in range(8):
     key=(net,stg,idx)
     spb=SwitchPortBank(default_lines=dflt,max_lines=mx)
     smem=FlatMemory(ports=spb)
     cfg=self.scr_base+0x2000
     for k in range(8):
      smem.store64(cfg+8*k,PORT_BASE+(k<<8))
      smem.store64(cfg+64+8*k,PORT_BASE+((8+k)<<8))
     smem.store64(cfg+128,3*stg)
     smem.store64(cfg+136,dflt)
     smem.store64(cfg+144,0)
     smem.store64(cfg+152,0)
     smem.store64(cfg+160,0)
     score=CoreState(mem=smem,halted=True)
     score.regs[32]=0xFFC9_0000_0008_0000
     self.sw_ports[key]=spb
     self.sw_mems[key]=smem
     self.sw_cores[key]=score
     self.sw_cfgs[key]=cfg
     self.sw_pkt_counts[key]={}
     self.sw_marker_waves[key]=0
  self.wires: List[Tuple[BoundedPort,CoreState,BoundedPort,CoreState,Optional[Tuple[str,int,int]]]]=[]
  for net,ep_attr in (("data","row"),("bar","bar_row")):
   for ep in range(self.n_ep):
    s0,k0=ep>>3,ep&7
    k_s0=(net,0,s0)
    self.wires.append((
     getattr(self.ep_ports[ep],ep_attr),self.ep_cores[ep],
     self.sw_ports[k_s0].in_ports[k0],self.sw_cores[k_s0],k_s0,
    ))
   for s0 in range(8):
    for s1 in range(8):
     k_s0,k_s1=(net,0,s0),(net,1,s1)
     self.wires.append((
      self.sw_ports[k_s0].out_ports[s1],self.sw_cores[k_s0],
      self.sw_ports[k_s1].in_ports[s0],self.sw_cores[k_s1],k_s1,
     ))
   for s1 in range(8):
    for j in range(8):
     dst_ep=(j<<3)|s1
     k_s1=(net,1,s1)
     self.wires.append((
      self.sw_ports[k_s1].out_ports[j],self.sw_cores[k_s1],
      getattr(self.ep_ports[dst_ep],ep_attr),self.ep_cores[dst_ep],None,
     ))
 def queue_ep(self,ep: int,entry: str,init_regs: Dict[str,int])->None:
  self.ep_tasks[ep].append((entry,dict(init_regs)))
 def _start_ep(self,ep: int)->bool:
  c=self.ep_cores[ep]
  if c.halted and self.ep_tasks[ep]:
   e,r=self.ep_tasks[ep].popleft()
   self.sim.reset_call(c,e,r)
   return True
  return False
 def deliver_wires(self)->int:
  total=0
  while True:
   moved=0
   for sport,score,dport,dcore,sw_key in self.wires:
    if not sport.tx_committed or not dport.can_accept_rx():
     continue
    peer,lines=sport.take_committed_tx()
    hdr=((len(lines)&0xFFFF)<<48)|(peer&0xFFFF_FFFF_FFFF)
    dport.deliver_rx(hdr,lines,preserve_hdr=True)
    score.signal_event()
    dcore.signal_event()
    if sw_key is not None:
     if (peer>>47)&1:
      self.sw_marker_waves[sw_key]+=1
     else:
      d=self.sw_pkt_counts[sw_key]
      d[len(lines)]=d.get(len(lines),0)+1
    moved+=1
    total+=1
   if moved==0:
    break
  return total
 def run_phase(
  self,
  frozen_switches: Optional[set]=None,
  stop_on_stall: bool=False,
  quantum: int=23,
  max_steps: int=25_000_000,
 )->int:
  """Run all 64 endpoints + 32 scalar switches concurrently until halted or stalled."""
  frozen=frozen_switches or set()
  for ep in range(self.n_ep):
   self._start_ep(ep)
  for key,sc in self.sw_cores.items():
   if sc.halted and key not in frozen:
    self.sim.reset_call(sc,"sw8_step_p256",{"x0": self.sw_cfgs[key]})
  total_steps=0
  while True:
   delivered=self.deliver_wires()
   if all(self.ep_cores[i].halted and not self.ep_tasks[i] for i in range(self.n_ep)):
    sw_prog=0
    for key,sc in self.sw_cores.items():
     if key in frozen:
      continue
     if sc.halted:
      if any(p.rx_occupied for p in self.sw_ports[key].in_ports) or self.sw_mems[key].load64(self.sw_cfgs[key]+144)!=0:
       self.sim.reset_call(sc,"sw8_step_p256",{"x0": self.sw_cfgs[key]})
     for _ in range(quantum):
      if sc.halted or sc.waiting_wfe:
       break
      self.sim.step_core(sc)
      sw_prog+=1
      total_steps+=1
    delivered+=self.deliver_wires()
    if sw_prog==0 and delivered==0:
     break
    continue
   prog=0
   for ep in range(self.n_ep):
    self._start_ep(ep)
    c=self.ep_cores[ep]
    for _ in range(quantum):
     if c.halted or c.waiting_wfe:
      break
     self.sim.step_core(c)
     prog+=1
     total_steps+=1
     assert total_steps<max_steps,"SwitchedAxisClusterSim step cap exceeded"
    delivered+=self.deliver_wires()
    self._start_ep(ep)
   for key,sc in self.sw_cores.items():
    if key in frozen:
     continue
    if sc.halted:
     self.sim.reset_call(sc,"sw8_step_p256",{"x0": self.sw_cfgs[key]})
    for _ in range(quantum):
     if sc.halted or sc.waiting_wfe:
      break
     self.sim.step_core(sc)
     prog+=1
     total_steps+=1
     assert total_steps<max_steps,"SwitchedAxisClusterSim step cap exceeded"
    delivered+=self.deliver_wires()
   if prog==0 and delivered==0:
    if stop_on_stall:
     return total_steps
    raise RuntimeError("DEADLOCK DETECTED in SwitchedAxisClusterSim")
  return total_steps
 def all_fifos_empty(self)->bool:
  for pb in self.ep_ports:
   for p in pb.all_ports():
    if p.tx_state!="empty" or p.rx_occupied:
     return False
  for key,spb in self.sw_ports.items():
   for p in spb.all_ports():
    if p.tx_state!="empty" or p.rx_occupied:
     return False
   if self.sw_mems[key].load64(self.sw_cfgs[key]+144)!=0:
    return False
   if self.sw_mems[key].load64(self.sw_cfgs[key]+152)!=0:
    return False
  return True
def run_multistage_sw8_quiesce_test(sim: AArch64Sim,cnt: Dict[str,int])->Dict[str,object]:
 """Execute live 64-ep, 2-stage radix-8 DATA+BARRIER switch test with adversarial stall."""
 cl=SwitchedAxisClusterSim(sim)
 m_p1=(1<<48)|(1<<47)|1
 m_p2=(1<<48)|(1<<47)|2
 buf_off=cl.scr_base+0x4000
 for src,dst,tag in ((0,57,0x44),(9,57,0x88),(20,3,0xCC)):
  m=cl.ep_mems[src]
  for rec in range(512):
   w0=(rec<<16)|tag
   w1=(src<<32)|rec
   w2=(dst<<16)|tag
   w3=(1<<63)|(src<<20)|rec
   a=buf_off+32*rec
   m.store64(a,w0); m.store64(a+8,w1); m.store64(a+16,w2); m.store64(a+24,w3)
  cl.queue_ep(src,"tx_row_sched_p256",{"x0": cl.ctx_addrs[src],"x1": dst,"x2": buf_off})
 for ep in range(cl.n_ep):
  cl.queue_ep(ep,"sw8_quiesce_axis_p256",{
   "x0": cl.ctx_addrs[ep],"x1": 2,"x2": cl.tree_addrs[ep],"x3": m_p1,
  })
 st_stall=cl.run_phase(frozen_switches={("data",1,1)},stop_on_stall=True)
 assert all(pb.row.tx_state=="empty" for pb in cl.ep_ports),"Expected all 64 endpoint TX FIFOs empty"
 s1_1=cl.sw_ports[("data",1,1)]
 assert s1_1.in_ports[0].rx_occupied and s1_1.in_ports[1].rx_occupied,"Expected stalled data pkts in S1[1]"
 assert not cl.ep_ports[57].row.rx_occupied,"Expected ep 57 RX empty while S1[1] frozen"
 assert cl.ep_mems[57].load64(cl.hh_base+64*1)==0,"Expected ep 57 HH_TABLE empty while S1[1] frozen"
 assert all(not c.halted for c in cl.ep_cores),"Premature quiescence exit while S1[1] held data!"
 st_p1=st_stall+cl.run_phase()
 assert cl.all_fifos_empty(),"Residual packets in switches/endpoints after Phase 1 quiescence!"
 assert cl.ep_mems[57].load64(cl.hh_base+64*1)==0x44
 assert cl.ep_mems[57].load64(cl.hh_base+64*2)==0x88
 assert cl.ep_mems[3].load64(cl.hh_base+64*3)==0xCC
 r1_buf=cl.scr_base+0x9000
 for src,mag in ((0,0xCAFE_0001),(9,0xCAFE_0002)):
  m=cl.ep_mems[src]
  for w in range(8):
   m.store64(r1_buf+8*w,mag+w)
  cl.queue_ep(src,"res_tx_row_sched_p256",{"x0": cl.ctx_addrs[src],"x1": 57,"x2": r1_buf,"x3": 0})
 for ep in range(cl.n_ep):
  cl.queue_ep(ep,"sw8_quiesce_axis_p256",{
   "x0": cl.ctx_addrs[ep],"x1": 6,"x2": cl.tree_addrs[ep],"x3": m_p2,
  })
 st_p2=cl.run_phase()
 assert cl.all_fifos_empty(),"Residual packets after Phase 2 quiescence!"
 assert cl.ep_mems[57].load64(cl.scr_base+0x1208)==2
 got_r1={cl.ep_mems[57].load64(cl.req_base),cl.ep_mems[57].load64(cl.req_base+128)}
 assert got_r1=={0xCAFE_0001,0xCAFE_0002},f"Bad Phase-2 R1 payloads: {got_r1}"
 ans_buf=cl.scr_base+0xA000
 ans_w=(1,0x1122334455667788,0x99AABBCCDDEEFF01,0x23456789ABCDEF02,0x3456789ABCDEF013,0,57,0)
 for w in range(8):
  assert cl.ep_mems[0].load64(ans_buf+8*w)==0
  cl.ep_mems[57].store64(ans_buf+8*w,ans_w[w])
 for ep in range(cl.n_ep):
  cl.queue_ep(ep,"ans_tree_pass_p256",{"x0": cl.tree_addrs[ep],"x1": ans_buf})
 st_p3=cl.run_phase()
 assert cl.all_fifos_empty(),"Residual packets after Phase 3 ans_tree_pass!"
 assert all(c.regs[0]==1 for c in cl.ep_cores)
 assert tuple(cl.ep_mems[0].load64(ans_buf+8*w) for w in range(8))==ans_w
 for i,c in enumerate(cl.ep_cores):
  tr=sum(p.tx_transitions+p.rx_transitions for p in cl.ep_ports[i].all_ports())
  assert c.wfe_count<=tr,f"EP {i} WFE {c.wfe_count} > {tr}"
 max_sw_steps=0
 for key,sc in cl.sw_cores.items():
  tr=sum(p.tx_transitions+p.rx_transitions for p in cl.sw_ports[key].all_ports())
  assert sc.wfe_count<=tr,f"SW {key} WFE {sc.wfe_count} > {tr}"
  pc=cl.sw_pkt_counts[key]
  nw=cl.sw_marker_waves[key]//8
  assert cl.sw_marker_waves[key]%8==0
  bound=(
   cnt["sw8_scan_wc"]
   +pc.get(256,0)*cnt["sw8_pkt256_stage_wc"]
   +pc.get(1,0)*cnt["sw8_pkt1_stage_wc"]
   +pc.get(2,0)*cnt["sw8_pkt2_stage_wc"]
   +nw*cnt["sw8_marker_wave_core_wc"]
  )
  assert sc.steps<=bound,f"SW {key} steps {sc.steps} > ledger bound {bound}"
  if sc.steps>max_sw_steps:
   max_sw_steps=sc.steps
 pb_c=PortBank()
 m_c=FlatMemory(ports=pb_c)
 ctx_c,tree_c=cl.scr_base+0x1000,cl.scr_base+0x1100
 for off,val in (
  (0x00,PORT_COL_BASE),(0x08,PORT_ROW_BASE),(0x10,PORT_YPIPE_BASE),
  (0x18,0xFFC8_0080_0000_0000),(0x20,cl.hh_base),(0x28,cl.cand_base),
  (0x30,cl.scr_base+0x1200),(0x38,16),(0x40,cl.req_base),
  (0x48,cl.scr_base+0x1208),(0x50,16),(0x58,0),
 ):
  m_c.store64(ctx_c+off,val)
 m_c.store64(tree_c+0x00,PORT_BAR_COL_BASE)
 m_c.store64(tree_c+0x08,0)
 m_c.store64(tree_c+0x10,MASK64)
 c_col=sim.init_core("sw8_quiesce_axis_p256",{"x0": ctx_c,"x1": 4,"x2": tree_c,"x3": m_p1},m_c)
 while not c_col.halted and not c_col.waiting_wfe:
  sim.step_core(c_col)
 assert c_col.waiting_wfe and pb_c.col.tx_committed
 m_out_p,m_out_l=pb_c.col.take_committed_tx()
 assert m_out_p==((1<<47)|1) and len(m_out_l)==1
 r1_ln=[(0x11,0x22,0x33,(1<<63)|(5<<27),0,0,0,0)]
 pb_c.col.deliver_rx((1<<48)|0,r1_ln,preserve_hdr=True)
 c_col.signal_event()
 while not c_col.halted and not c_col.waiting_wfe:
  sim.step_core(c_col)
 assert c_col.waiting_wfe and pb_c.row.tx_committed
 assert pb_c.row.take_committed_tx()==(5,r1_ln)
 pb_c.col.deliver_rx(m_p1,[(0,)*8],preserve_hdr=True)
 c_col.signal_event()
 while not c_col.halted:
  sim.step_core(c_col)
 assert not pb_c.col.rx_occupied and not pb_c.row.tx_committed
 pb_m1=PortBank()
 m_m1=FlatMemory(ports=pb_m1)
 h2p=0xFFC8_0080_0000_0000
 h2s=0xFFB8_0000_0000_0000
 for off,val in (
  (0x00,PORT_COL_BASE),(0x08,PORT_ROW_BASE),(0x10,PORT_YPIPE_BASE),
  (0x18,h2p),(0x20,cl.hh_base),(0x28,cl.cand_base),
  (0x30,cl.scr_base+0x1200),(0x38,16),(0x40,cl.req_base),
  (0x48,cl.scr_base+0x1208),(0x50,16),(0x58,0),
 ):
  m_m1.store64(ctx_c+off,val)
 m_m1.store64((h2p|0x7F_FFFF_FFF8),h2s)
 m_m1.store64(tree_c+0x00,PORT_BAR_COL_BASE)
 m_m1.store64(tree_c+0x08,1)
 m_m1.store64(tree_c+0x10,MASK64)
 m_m1.store64(tree_c+0x18,1)
 def _mk_full256(base_rec: int,tag: int)->List[Tuple[int,...]]:
  lns=[]
  for ln in range(256):
   r0,r1=base_rec+2*ln,base_rec+2*ln+1
   lns.append((
    (r0<<16)|tag,r0,tag,(1<<63)|r0,
    (r1<<16)|tag,r1,tag,(1<<63)|r1,
   ))
  return lns
 c_m1=sim.init_core("sw8_quiesce_axis_p256",{"x0": ctx_c,"x1": 1,"x2": tree_c,"x3": m_p1},m_m1)
 while not c_m1.halted and not c_m1.waiting_wfe:
  sim.step_core(c_m1)
 assert c_m1.waiting_wfe and pb_m1.col.tx_committed
 assert pb_m1.col.take_committed_tx()==((1<<47)|1,[(0,)*8])
 pb_m1.row.deliver_rx((256<<48)|0,_mk_full256(1,0x55),preserve_hdr=True)
 c_m1.signal_event()
 while not c_m1.halted and not c_m1.waiting_wfe:
  sim.step_core(c_m1)
 assert c_m1.waiting_wfe and not pb_m1.row.rx_occupied
 bkt_a=(((1<<16)|0x55)*993)>>16
 assert m_m1.load64(cl.hh_base+64*bkt_a)==((1<<16)|0x55)
 col_var=[(1,0,0,0,0,0,0,0),(0x7777,0x0,0x8888,(1<<63),0,0,0,0)]
 pb_m1.col.deliver_rx((2<<48)|0,col_var,preserve_hdr=True)
 c_m1.signal_event()
 while not c_m1.halted and not c_m1.waiting_wfe:
  sim.step_core(c_m1)
 assert c_m1.waiting_wfe and not pb_m1.col.rx_occupied and m_m1.load64(h2s)==0x7777
 pb_m1.col.deliver_rx(m_p1,[(0,)*8],preserve_hdr=True)
 c_m1.signal_event()
 while not c_m1.halted and not c_m1.waiting_wfe:
  sim.step_core(c_m1)
 assert c_m1.waiting_wfe and not pb_m1.col.rx_occupied
 pb_m1.row.deliver_rx((256<<48)|0,_mk_full256(513,0x66),preserve_hdr=True)
 c_m1.signal_event()
 while not c_m1.halted and not c_m1.waiting_wfe:
  sim.step_core(c_m1)
 assert c_m1.waiting_wfe and not pb_m1.row.rx_occupied
 bkt_b=(((513<<16)|0x66)*993)>>16
 assert m_m1.load64(cl.hh_base+64*bkt_b)==((513<<16)|0x66)
 pb_m1.bar_col.deliver_rx((1<<48)|1,[(1,0,0,0,0,0,0,0)],preserve_hdr=True)
 c_m1.signal_event()
 while not c_m1.halted:
  sim.step_core(c_m1)
 assert pb_m1.bar_col.take_committed_tx()==(1,[(1,0,0,0,0,0,0,0)])
 assert all(p.tx_state=="empty" and not p.rx_occupied for p in pb_m1.all_ports())
 return {
  "endpoints": 64,"data_switches": 16,"bar_switches": 16,
  "stall_held_all_64_eps": True,"zero_format_mixing_p1_p2": True,
  "r4_ans_tree_over_barsw_ep57_to_ep0_ok": True,
  "col_mode_sw8_quiesce_ok": True,
  "col_mode1_delayed_full256_row_ok": True,
  "all_96_cores_wfe_and_step_bounds_ok": True,
  "p1_steps": st_p1,"p2_steps": st_p2,"p3_ans_steps": st_p3,"max_sw_steps": max_sw_steps,
 }
def _wtcfg(m: FlatMemory,addr: int,bar_port: int,idx: int,size: int)->None:
 ch=[k for k in (2*idx+1,2*idx+2) if k<size]
 par=((idx-1)//2) if idx>0 else MASK64
 m.store64(addr,bar_port);m.store64(addr+8,len(ch));m.store64(addr+16,par)
 m.store64(addr+24,ch[0] if len(ch)>0 else 0);m.store64(addr+32,ch[1] if len(ch)>1 else 0)
def run_distributed_r1_r4_e2e_test(sim: AArch64Sim,rng,mem_H: FlatMemory,ci: int,hx: int,hy: int,src_A: Tuple,src_B: Tuple,m_hash: int,a_hash: int,d0_star: int,d1_star: int,Q_pt: Tuple,P_mod: int,R_ord: int,G_PT: Tuple,ec_add,ec_mul,tm,fm)->Tuple[int,int]:
 """Live 3x3 zero-prepopulation follower YPIPE seed archive + non-origin R1-R4 + 2D ans_tree_pass to (0,0)."""
 rr=rng.randrange;r_A,c_A,seg_A,uhi_A,yA_p,yA_q,X1_A,X2_A,a1=src_A;r_B,c_B,seg_B,uhi_B,yB_p,yB_q,X1_B,X2_B,b1=src_B
 assert (hx,hy)!=(0,0) and c_A>0 and c_B>0
 M36=(1<<36)-1;HH0,H2P,CBASE,SCR=0x0,0xFFC8_0080_0000_0000,0xFFD0_0000_0000_0000,0xFFC9_0000_0000_0000
 NCTX,cand_cnt_addr=SCR+0x5100,SCR+0x5000
 REQ_B,RCNT_A,SEED_B,XMEM_A=0xFFE0_0000_0000_0000,SCR+0x5200,0xFFC8_0100_0000_0000,SCR+0x6400
 CT_A,RT_A,ANS_B,TX_B=SCR+0x5300,SCR+0x5380,SCR+0x5400,SCR+0x7000
 sc_A,sc_B=rr(1,R_ord),rr(1,R_ord);ulo_A,ulo_B=rr(16),rr(16)
 bc_A=(yA_p-(16*uhi_A+ulo_A)*sc_A)%R_ord;bc_B=(yB_p-(16*uhi_B+ulo_B)*sc_B)%R_ord
 cl=MeshClusterSim(sim,rows=3,cols=3)
 for (rr_n,cc_n),mm in cl.mems.items():
  mm.write_node_ctx(NCTX,H2P,HH0,CBASE,cand_cnt_addr,1024,REQ_B,RCNT_A,16)
  _wtcfg(mm,CT_A,PORT_BAR_COL_BASE,rr_n,3);_wtcfg(mm,RT_A,PORT_BAR_ROW_BASE,cc_n,3)
  for w in range(8): assert mm.load64(ANS_B+8*w)==0
 for r_coh,seg_v,bc_v,cq_v,sc_v in [(r_A,seg_A,bc_A,yA_q,sc_A),(r_B,seg_B,bc_B,yB_q,sc_B)]:
  s_slot=SEED_B+(seg_v<<7)
  for c_f in (1,2):
   for w in range(16): assert cl.mems[(r_coh,c_f)].load64(s_slot+8*w)==0
  lm=cl.mems[(r_coh,0)];lm.write_u256(s_slot,bc_v);lm.write_u256(s_slot+32,cq_v);lm.write_u256(s_slot+64,sc_v);lm.store64(s_slot+96,seg_v)
  cl.queue_call((r_coh,0),"ypipe_tx_seed_p256",{"x0":NCTX,"x1":s_slot,"x2":r_coh*3+1})
  cl.queue_call((r_coh,1),"ypipe_rx_seed_p256",{"x0":NCTX,"x1":SEED_B,"x2":1,"x3":r_coh*3+2})
  cl.queue_call((r_coh,2),"ypipe_rx_seed_p256",{"x0":NCTX,"x1":SEED_B,"x2":0,"x3":0})
 br_st=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound()
 for coord,xl in [((r_A,c_A),[(0,X2_A),(a1,X1_A)]),((r_B,c_B),[(0,X2_B),(b1,X1_B)])]:
  sm=cl.mems[coord]
  for xi,(ax_v,xp_v) in enumerate(xl):
   sm.write_u256(XMEM_A+96*xi,ax_v);sm.write_u256(XMEM_A+96*xi+32,xp_v[0]);sm.write_u256(XMEM_A+96*xi+64,xp_v[1])
 hm_d=cl.mems[(hx,hy)]
 for ep_i in (0,1):
  ws=[mem_H.load64(CBASE+128*ci+32*ep_i+8*k) for k in range(4)]
  for k in range(4): hm_d.store64(TX_B+64*ep_i+8*k,ws[k])
  hm_d.store64(TX_B+64*ep_i+32,hx);hm_d.store64(TX_B+64*ep_i+40,hy);hm_d.store64(TX_B+64*ep_i+48,0);hm_d.store64(TX_B+64*ep_i+56,ep_i)
  cl.queue_call((hx,hy),"res_tx_col_sched_p256",{"x0":NCTX,"x1":(ws[2]>>28)&M36,"x2":TX_B+64*ep_i,"x3":0})
 for coord in cl.mems:
  cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":0,"x2":CT_A})
  cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":2,"x2":RT_A})
 r1_st_cl=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound()
 for coord,mm in cl.mems.items(): assert mm.load64(RCNT_A)==(1 if coord in ((r_A,c_A),(r_B,c_B)) else 0)
 for coord in ((r_A,c_A),(r_B,c_B)):
  sm=cl.mems[coord];w0_t,w1_t,w2_t,w3_t=[sm.load64(REQ_B+8*k) for k in range(4)]
  uh,l0t_t,g0_t,g2_t=(w3_t>>19)&0xFF,(w1_t>>20)&0xFF,w1_t&0xFFFFF,w2_t&0x3FFF
  seg_d=((w3_t&0x7FFFF)<<13)|((w2_t>>15)&0x1FFF);s_slot=SEED_B+(seg_d<<7);assert sm.load64(s_slot+96)==seg_d
  bc_e,cq_e,sc_e=sm.read_u256(s_slot),sm.read_u256(s_slot+32),sm.read_u256(s_slot+64)
  xlist=[(sm.read_u256(XMEM_A+96*xi),(sm.read_u256(XMEM_A+96*xi+32),sm.read_u256(XMEM_A+96*xi+64))) for xi in (0,1)]
  rm=FlatMemory();rb=SCR;rm.write_u256(rb+0x100,tm(m_hash))
  y0_e=ec_add(ec_mul((bc_e+16*uh*sc_e)%R_ord,G_PT),ec_mul(cq_e,Q_pt));s1_e,s4_e=ec_mul(sc_e,G_PT),ec_mul((4*sc_e)%R_ord,G_PT)
  pts_a,stp_a,scr_a=rb+0x1000,rb+0x2000,rb+0x3000;cur_p=y0_e
  for l in range(4):
   rm.write_u256(pts_a+64*l,tm(cur_p[0]));rm.write_u256(pts_a+64*l+32,tm(cur_p[1]))
   rm.write_u256(stp_a+64*l,tm(s4_e[0]));rm.write_u256(stp_a+64*l+32,tm(s4_e[1]));cur_p=ec_add(cur_p,s1_e)
  found_ep=None
  for bi in range(4):
   for l in range(4):
    yx,yy=fm(rm.read_u256(pts_a+64*l)),fm(rm.read_u256(pts_a+64*l+32))
    for ax_e,xpt_e in xlist:
     for sb in (0,1):
      zpt=ec_add(xpt_e,(yx,(-yy)%P_mod) if sb else (yx,yy))
      if zpt is None: continue
      rm.write_u256(rb+0x120,tm(zpt[0]))
      _,st_m=sim.run("gfp_mul_p256",{"x0":rb+0x140,"x1":rb+0x100,"x2":rb+0x120},rm)
      rm.write_u256(rb+0x160,(fm(rm.read_u256(rb+0x140))+a_hash)%P_mod)
      _,st_f=sim.run("yprep_frac256_p256",{"x0":rb+0x180,"x1":rb+0x160},rm)
      br_st+=st_m+st_f;l192_c=rm.read_u256(rb+0x180)>>64;w0_c=(((l192_c>>64)&(MASK64^0x3FFF))|((l192_c>>142)&0x3FFF))
      if (((l192_c>>156)&M36)==d0_star and ((l192_c>>28)&M36)==d1_star and w0_c==w0_t and ((l192_c>>20)&0xFF)==l0t_t and (((g0_t-(l192_c&0xFFFFF)+21)&0xFFFFF)<=30) and (((g2_t-((l192_c>>128)&0x3FFF)+10)&0x3FFF)<=19)):
       u_hit=16*uh+4*bi+l;sg_v=-1 if sb else 1;found_ep=((ax_e+sg_v*(bc_e+u_hit*sc_e))%R_ord,(sg_v*cq_e)%R_ord);break
     if found_ep: break
    if found_ep: break
   if found_ep: break
   if bi<3:
    _,st_y=sim.run("ychain_batch_p256",{"x0":pts_a,"x1":stp_a,"x2":scr_a,"x3":4},rm);br_st+=st_y
  assert found_ep is not None and sm.load64(REQ_B+32)==hx and sm.load64(REQ_B+40)==hy
  sm.write_u256(REQ_B+64,found_ep[0]);sm.write_u256(REQ_B+96,found_ep[1])
  cl.queue_call(coord,"res_tx_col_sched_p256",{"x0":NCTX,"x1":sm.load64(REQ_B+32),"x2":REQ_B,"x3":1})
 for coord in cl.mems:
  cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":1,"x2":CT_A})
  cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":3,"x2":RT_A})
 r3_st_cl=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound()
 assert cl.mems[(0,0)].read_u256(CBASE)==0
 ep1,ep2=(hm_d.read_u256(CBASE),hm_d.read_u256(CBASE+32)),(hm_d.read_u256(CBASE+64),hm_d.read_u256(CBASE+96))
 home_x=None
 for es in (1,-1):
  lp,rq=(ep1[0]-es*ep2[0])%R_ord,(es*ep2[1]-ep1[1])%R_ord
  if rq!=0:
   xc=(lp*pow(rq,-1,R_ord))%R_ord
   if ec_mul(xc,G_PT)==Q_pt: home_x=xc;break
 assert home_x is not None;hm_d.store64(ANS_B,1);hm_d.write_u256(ANS_B+8,home_x);hm_d.store64(ANS_B+40,hx);hm_d.store64(ANS_B+48,hy)
 assert cl.mems[(0,0)].load64(ANS_B)==0 and cl.mems[(0,0)].read_u256(ANS_B+8)==0
 for coord in cl.mems: cl.queue_call(coord,"ans_tree_pass_p256",{"x0":RT_A,"x1":ANS_B})
 r4_row_st=cl.run_until_all_halted(quantum=19)
 assert cl.cores[(0,0)].regs[0]==0 and cl.mems[(0,0)].read_u256(ANS_B+8)==0 and cl.cores[(hx,0)].regs[0]==1 and cl.mems[(hx,0)].read_u256(ANS_B+8)==home_x
 for coord in cl.mems: cl.queue_call(coord,"ans_tree_pass_p256",{"x0":CT_A,"x1":ANS_B})
 r4_col_st=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound()
 assert all(cl.cores[k].regs[0]==1 for k in cl.cores);br_st+=r1_st_cl+r3_st_cl+r4_row_st+r4_col_st
 m00=cl.mems[(0,0)];assert m00.load64(ANS_B)==1 and m00.load64(ANS_B+40)==hx and m00.load64(ANS_B+48)==hy
 rec_x=m00.read_u256(ANS_B+8);assert ec_mul(rec_x,G_PT)==Q_pt
 pb_rc=PortBank();pb_rc.row.deliver_rx(0,[(0,)*8]);m_rc=FlatMemory(ports=pb_rc);m_rc.store64(RCNT_A,1)
 m_rc.write_node_ctx(NCTX,H2P,HH0,CBASE,cand_cnt_addr,1,REQ_B,RCNT_A,1);sim.run("res_rx_row_p256",{"x0":NCTX,"x1":0},m_rc)
 assert m_rc.load64(RCNT_A)==1 and not pb_rc.row.rx_ready
 return rec_x,br_st
def run_ans_tree_matrix_test(sim: AArch64Sim,cnt: Dict[str,int],rng,R_ord: int)->int:
 """Verify 3x3 2D ans_tree_pass_p256 across all 8 non-origin homes, zero-winner, and dual-winner non-OR."""
 rr=rng.randrange;SCR=0xFFC9_0000_0000_0000;CT3,RT3,ANS3=SCR+0x5300,SCR+0x5380,SCR+0x5400;max_st=0
 cases=[("zero",[])]+[(f"h_{r}_{c}",[(r,c,rr(1,R_ord))]) for r in range(3) for c in range(3) if (r,c)!=(0,0)]+[("dual",[(1,2,rr(1,R_ord)),(2,1,rr(1,R_ord))])]
 for _,winners in cases:
  m3=MeshClusterSim(sim,rows=3,cols=3)
  for (rn,cn),mm in m3.mems.items(): _wtcfg(mm,CT3,PORT_BAR_COL_BASE,rn,3);_wtcfg(mm,RT3,PORT_BAR_ROW_BASE,cn,3)
  for wr,wc,wx in winners: mm=m3.mems[(wr,wc)];mm.store64(ANS3,1);mm.write_u256(ANS3+8,wx);mm.store64(ANS3+40,wr);mm.store64(ANS3+48,wc)
  for pass_t in (RT3,CT3):
   pre={k:c.steps for k,c in m3.cores.items()}
   for k in m3.mems: m3.queue_call(k,"ans_tree_pass_p256",{"x0":pass_t,"x1":ANS3})
   m3.run_until_all_halted(quantum=13)
   for k,c in m3.cores.items(): st_p=c.steps-pre[k];assert st_p<=cnt["ans_tree_pass_wc"];max_st=max(max_st,st_p)
  assert not m3.has_pending_packets() and m3.verify_wfe_wakeup_bound();m00=m3.mems[(0,0)]
  if not winners: assert all(m3.cores[k].regs[0]==0 for k in m3.cores) and m00.load64(ANS3)==0 and m00.read_u256(ANS3+8)==0
  else:
   assert all(m3.cores[k].regs[0]==1 for k in m3.cores) and m00.load64(ANS3)==1
   assert (m00.load64(ANS3+40),m00.load64(ANS3+48),m00.read_u256(ANS3+8)) in winners
 return max_st
def run_lemma4b_verification(rng)->Dict[str,object]:
 """Verify Lemma 4B miniature-cluster multiplicities, P2 fixed-(f,X) bijection, and P3 averages."""
 for C,L,K,MX,Cn,leaf_mode in ((5,3,2,2,2,False),(5,2,2,1,2,True)):
  M,Ls,Lsn=2*K*MX,L*2*K*MX,L*2*MX;Ln,S=Cn*Lsn,C*Ls
  c4=c3=c2s=c2d=r4=r3_aa=r3_bb=r3_ab=r3_ba=r2s=r2d=0
  if leaf_mode:
   lvs=[(c,u,nd,j) for c in range(C) for u in range(L) for nd in range(K) for j in range(2*MX)]
   cp=[(a,b) for a in lvs for b in lvs if a[0]<b[0]];rp=[(a,b) for a in lvs if a[0]<Cn and a[2]==0 for b in lvs if b[0]!=a[0]];wc=wr=1
  else:
   st=[(c,u) for c in range(C) for u in range(L)]
   cp=[(a,b) for a in st for b in st if a[0]<b[0]];rp=[(a,b) for a in st if a[0]<Cn for b in st if b[0]!=a[0]];wc,wr=M**4,(2*MX*M)**2
  for a,b in cp:
   ca,cb,ua,ub=a[0],b[0],a[1],b[1]
   for ap,bp in cp:
    ns=len({ca,cb,ap[0],bp[0]})
    if ns==4: c4+=wc
    elif ns==3: c3+=wc
    elif ua==ap[1] and ub==bp[1]: c2s+=wc
    else: c2d+=wc
  assert c4+c3+c2s+c2d==len(cp)**2*wc
  for a,b in rp:
   ca,cb,ua,ub=a[0],b[0],a[1],b[1]
   for ap,bp in rp:
    cap,cbp,uap,ubp=ap[0],bp[0],ap[1],bp[1];ns=len({ca,cb,cap,cbp})
    if ns==4: r4+=wr
    elif ns==3:
     if ca==cap: r3_aa+=wr
     elif cb==cbp: r3_bb+=wr
     elif ca==cbp: r3_ab+=wr
     else: r3_ba+=wr
    elif (ua==uap and ub==ubp) if ca==cap else (ua==ubp and ub==uap): r2s+=wr
    else: r2d+=wr
  assert r4+r3_aa+r3_bb+r3_ab+r3_ba+r2s+r2d==len(rp)**2*wr
  assert 4*c4<=S**4 and c3<=S**3*Ls and 2*c2s<=S*S*M*M and c2d<=S*S*Ls*Ls
  assert r4<=(Ln*S)**2 and r3_aa<=Ln*Lsn*S*S and max(r3_bb,r3_ab,r3_ba)<=Ln*Ln*S*Ls
  assert (r3_aa+r3_bb+r3_ab+r3_ba)<=Ln*Lsn*S*S+3*Ln*Ln*S*Ls and r2s<=2*Ln*S*M*M and r2d<=4*Ln*S*Ls*Ls
 p_c,r_c=67,79
 def ec_add_s(p1,p2):
  if p1 is None: return p2
  if p2 is None: return p1
  x1,y1=p1;x2,y2=p2
  if x1==x2:
   if (y1+y2)%p_c==0: return None
   lm=((3*x1*x1+1)*pow((2*y1)%p_c,-1,p_c))%p_c
  else: lm=((y2-y1)*pow((x2-x1)%p_c,-1,p_c))%p_c
  x3=(lm*lm-x1-x2)%p_c;return (x3,(lm*(x1-x3)-y1)%p_c)
 pts=[None];cur=(1,55)
 for _ in range(r_c-1): pts.append(cur);cur=ec_add_s(cur,(1,55))
 assert ec_add_s(pts[-1],(1,55)) is None and len(set(pts))==r_c
 mh,ah=rng.randrange(1,p_c),rng.randrange(p_c);ff=lambda pt: -1 if pt is None else (mh*pt[0]+ah)%p_c
 A1={i for i,pt in enumerate(pts) if 0<=ff(pt)<23};A2={i for i,pt in enumerate(pts) if 17<=ff(pt)<41}
 u1,u2,cc_fix,xq_fix=1,4,rng.randrange(1,r_c),rng.randrange(1,r_c);q_off=(cc_fix*xq_fix)%r_c;seen=set()
 for xb,xbp,sb,sbp in ((7,7,1,1),(7,7,1,-1),(7,19,1,-1)):
  hits=0
  for bc in range(r_c):
   for sc in range(r_c):
    y1,y2=(bc+u1*sc+q_off)%r_c,(bc+u2*sc+q_off)%r_c
    if (xb,xbp,sb,sbp)==(7,7,1,1): seen.add((y1,y2))
    if ((xb+sb*y1)%r_c) in A1 and ((xbp+sbp*y2)%r_c) in A2: hits+=1
  assert hits==len(A1)*len(A2)
 assert len(seen)==r_c*r_c
 p2b_h=sum(1 for bc in range(r_c) for sc in range(r_c) if ((7+bc+u1*sc+q_off)%r_c) in A1 and abs(ff(pts[(7+bc+u1*sc+q_off)%r_c])-ff(pts[(7+bc+u2*sc+q_off)%r_c]))<=5)
 assert p2b_h<=len(A1)*max(sum(1 for j in range(r_c) if abs(ff(pts[i])-ff(pts[j]))<=5) for i in A1)
 def _w_max_inv(Mw,dl,dh,tol,bo=False):
  def cl(la):
   ivs=[]
   for da in range(dl,dh+1):
    xa=la+da;lo=(xa//Mw)*Mw
    if bo: ivs.append((lo-dh,lo+Mw-1-dl))
    else:
     off=xa-lo
     for df in range(-tol,tol+1): xb=lo+((off+df)%Mw);ivs.append((xb-dh,xb-dl))
   ivs.sort();m=[]
   for a,b in ivs:
    if m and a<=m[-1][1]+1: m[-1]=(m[-1][0],max(m[-1][1],b))
    else: m.append((a,b))
   return sum(b-a+1 for a,b in m),len(m)
  mg=abs(dl)+abs(dh)+tol+4;mc=mi=0
  for la in list(range(mg))+[Mw//2]+list(range(Mw-mg,Mw)):
   c,k=cl(la);mc=max(mc,c);mi=max(mi,k)
  return mc,mi
 w2_inv,w2_iv=_w_max_inv(1<<14,-10,9,19);w1_inv,w1_iv=_w_max_inv(1<<14,-10,9,0,True);w0_inv,w0_iv=_w_max_inv(1<<20,-21,9,30)
 w0_144,w0_144_iv=_w_max_inv(1<<20,-21,9,0,True);w0_l1,w0_l1_iv=_w_max_inv(1<<28,-21,9,0,True)
 assert (w2_inv,w1_inv,w0_inv)==(153,32787,241) and w2_iv<=3 and w1_iv==1 and w0_iv<=3
 assert w0_144==2*(1<<20)+30 and w0_144_iv==1 and w0_l1==2*(1<<28)+30 and w0_l1_iv==1
 return {"mini_cluster_8_topologies_exhaustive_ok":True,"prime_curve_r79_exact_r2_fixed_f_reused_X_p2_ok":True,"rep_inv_max_widths":[w2_inv,w1_inv,w0_inv]}
