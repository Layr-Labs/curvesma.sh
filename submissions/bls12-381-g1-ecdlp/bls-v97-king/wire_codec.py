from __future__ import annotations
import json
import random
import tracemalloc
from typing import Dict,List,Optional,Tuple
import os as _wc_os,sys as _wc_sys
_WC_HERE=_wc_os.path.dirname(_wc_os.path.abspath(__file__))
if _WC_HERE not in _wc_sys.path:
 _wc_sys.path.insert(0,_WC_HERE)
from curves_bls12 import (CURVES,CurveSpec,Fp2,Fp12,PyEccFQ12,PINNED_PYECC_V8_G0_COEFFS,PINNED_PYECC_V8_G7_11_COEFFS,pairing_pyecc_v8_reference,poly_coeffs_to_tower,pyecc_fq12_to_tower,tower_to_poly_coeffs,tower_to_pyecc_fq12,)
_LOWER_HEX=frozenset("0123456789abcdef")
def _strict_no_dup_object(pairs:List[Tuple[str,object]])->Dict[str,object]:
 obj:Dict[str,object]={}
 for k,v in pairs:
  if k in obj:
   raise ValueError(f"Duplicate JSON key: {k!r}")
  obj[k]=v
 return obj
def _parse_canonical_hex(val:object,width:int,modulus:int,label:str)->int:
 if not isinstance(val,str) or len(val)!=width or any(ch not in _LOWER_HEX for ch in val):
  raise ValueError(f"Non-canonical {label} hex encoding")
 iv=int(val,16)
 if not (0<=iv<modulus):
  raise ValueError(f"{label} integer out of canonical range [0, modulus)")
 return iv
def _encode_g1_pt(P:Optional[Tuple[int,int]],fp_hex_len:int=96):
 if P is None:
  return None
 return {"x":f"{P[0]:0{fp_hex_len}x}","y":f"{P[1]:0{fp_hex_len}x}"}
def _decode_g1_pt(val:object,C:CurveSpec,fp_hex_len:int=96,allow_null:bool=True)->Optional[Tuple[int,int]]:
 if val is None:
  if not allow_null:
   raise ValueError("G1 point infinity (null) is forbidden here")
  return None
 if not isinstance(val,dict) or set(val.keys())!={"x","y"}:
  raise ValueError("Non-null G1 point must have exact keys {'x', 'y'}")
 bl=_parse_canonical_hex(val["x"],fp_hex_len,C.p,"Fp x")
 bm=_parse_canonical_hex(val["y"],fp_hex_len,C.p,"Fp y")
 pt=(bl,bm)
 if not C.is_on_e1(pt):
  raise ValueError("Point is not on curve E1")
 if C.mul1(C.r,pt) is not None:
  raise ValueError("Point is not in prime-order subgroup G1 ([r]P != infinity)")
 return pt
def _encode_g2_pt(Q:Optional[Tuple[Fp2,Fp2]],fp_hex_len:int=96):
 if Q is None:
  return None
 return {"x":[f"{Q[0].c0:0{fp_hex_len}x}",f"{Q[0].c1:0{fp_hex_len}x}"],"y":[f"{Q[1].c0:0{fp_hex_len}x}",f"{Q[1].c1:0{fp_hex_len}x}"],}
def _decode_g2_pt(val:object,C:CurveSpec,fp_hex_len:int=96,allow_null:bool=True)->Optional[Tuple[Fp2,Fp2]]:
 if val is None:
  if not allow_null:
   raise ValueError("G2 point infinity (null) is forbidden here")
  return None
 if not isinstance(val,dict) or set(val.keys())!={"x","y"}:
  raise ValueError("Non-null G2 point must have exact keys {'x', 'y'}")
 al=[]
 for k in ("x","y"):
  arr=val[k]
  if not isinstance(arr,list) or len(arr)!=2:
   raise ValueError(f"G2 coordinate {k} must be a 2-element Fp2 list")
  c0=_parse_canonical_hex(arr[0],fp_hex_len,C.p,f"G2 {k}[0]")
  c1=_parse_canonical_hex(arr[1],fp_hex_len,C.p,f"G2 {k}[1]")
  al.append(Fp2(c0,c1,C.p,C.beta))
 pt=(al[0],al[1])
 if not C.is_on_e2(pt):
  raise ValueError("Point is not on curve E2")
 if C.mul2(C.r,pt) is not None:
  raise ValueError("Point is not in prime-order subgroup G2 ([r]Q != infinity)")
 return pt
def _encode_gt_poly(coeffs:List[int],fp_hex_len:int=96)->List[str]:
 if len(coeffs)!=12:
  raise ValueError("GT polynomial encoding requires exactly 12 Fp coefficients")
 return [f"{c:0{fp_hex_len}x}" for c in coeffs]
def _decode_gt_poly(val:object,C:CurveSpec,fp_hex_len:int=96)->Tuple[List[int],Fp12]:
 if not isinstance(val,list) or len(val)!=12:
  raise ValueError("GT value must be a 12-element Fp coefficient list")
 coeffs=[_parse_canonical_hex(v,fp_hex_len,C.p,f"GT z[{i}]") for i,v in enumerate(val)]
 if all(c==0 for c in coeffs):
  raise ValueError("Zero is not in GT")
 a5=poly_coeffs_to_tower(coeffs,C.xi)
 if a5.pow_fast(C.r)!=Fp12.one(C.xi):
  raise ValueError("Fp12 element is outside GT (z^r != 1)")
 return coeffs,a5
def encode_challenge_json(n:int,A_pts:List[Optional[Tuple[int,int]]],T:Optional[Tuple[int,int]],fp_hex_len:int=96)->str:
 return json.dumps({"n":n,"A":[_encode_g1_pt(pt,fp_hex_len=fp_hex_len) for pt in A_pts],"T":_encode_g1_pt(T,fp_hex_len=fp_hex_len),},separators=(",",":"),)
class _CharStream:
 __slots__=("_it","_buf","_idx","_eof")
 def __init__(self,chunks):
  self._it=iter(chunks)
  self._buf=""
  self._idx=0
  self._eof=False
 def _refill(self)->None:
  while self._idx>=len(self._buf):
   try:
    nxt=next(self._it)
   except StopIteration:
    self._buf=""
    self._idx=0
    self._eof=True
    return
   if nxt:
    self._buf=nxt
    self._idx=0
 def peek(self)->str:
  if self._idx>=len(self._buf):
   if self._eof:
    return ""
   self._refill()
   if self._eof:
    return ""
  return self._buf[self._idx]
 def get(self)->str:
  ch=self.peek()
  if ch:
   self._idx+=1
  return ch
 def skip_ws(self)->str:
  while True:
   ch=self.peek()
   if ch in (" ","\t","\r","\n"):
    self._idx+=1
   else:
    return ch
def _stream_read_string(st:_CharStream,max_len:int=1024,capture:bool=True)->Optional[str]:
 if st.get()!='"':
  raise ValueError("Expected JSON string")
 out=['"'] if capture else None
 a6=0
 while True:
  ch=st.get()
  if not ch:
   raise ValueError("Unterminated JSON string")
  a6+=1
  if a6>max_len:
   raise ValueError("JSON string exceeds streaming bound")
  if out is not None:
   out.append(ch)
  if ch=='"':
   return json.loads("".join(out)) if out is not None else None
  if ch=="\\":
   esc=st.get()
   if not esc:
    raise ValueError("Unterminated escape in JSON string")
   if out is not None:
    out.append(esc)
   if esc=="u":
    for _ in range(4):
     hx=st.get()
     if not hx or hx not in "0123456789abcdefABCDEF":
      raise ValueError("Invalid unicode escape in JSON string")
     if out is not None:
      out.append(hx)
   elif esc not in '"\\/bfnrt':
    raise ValueError("Invalid escape character in JSON string")
  elif ord(ch)<0x20:
   raise ValueError("Unescaped control character in JSON string")
def _stream_read_g1_value(st:_CharStream,max_len:int=1024)->str:
 ch=st.skip_ws()
 if ch=="n":
  tok="".join(st.get() for _ in range(4))
  if tok!="null":
   raise ValueError("Invalid JSON literal in G1 slot")
  return "null"
 if ch!="{":
  raise ValueError("Expected null or JSON object in G1 slot")
 buf=["{"]
 st.get()
 a4=["}"]
 am=False
 esc=False
 a6=1
 while a4:
  c=st.get()
  if not c:
   raise ValueError("Unterminated JSON object in G1 slot")
  a6+=1
  if a6>max_len:
   raise ValueError("G1 JSON object exceeds streaming size bound")
  buf.append(c)
  if am:
   if esc:
    esc=False
   elif c=="\\":
    esc=True
   elif c=='"':
    am=False
   elif ord(c)<0x20:
    raise ValueError("Control char in G1 JSON string")
  else:
   if c=='"':
    am=True
   elif c=="{":
    a4.append("}")
    if len(a4)>4:
     raise ValueError("Excessive nesting depth in G1 JSON slot")
   elif c=="[":
    a4.append("]")
    if len(a4)>4:
     raise ValueError("Excessive nesting depth in G1 JSON slot")
   elif c in "}]":
    if c!=a4[-1]:
     raise ValueError(f"Mismatched JSON delimiter in G1 slot: {c!r}")
    a4.pop()
 return "".join(buf)
def _validate_g1_wire_format_only(obj,p:int,fp_hex_len:int=96)->None:
 if obj is None:
  return
 if not isinstance(obj,dict) or set(obj.keys())!={"x","y"}:
  raise ValueError("Auxiliary entry A[i] must be null or {'x','y'}")
 for k in ("x","y"):
  v=obj[k]
  if not isinstance(v,str) or len(v)!=fp_hex_len or any(ch not in _LOWER_HEX for ch in v):
   raise ValueError(f"Noncanonical hex coordinate in A[i].{k}")
  if int(v,16)>=p:
   raise ValueError(f"Coordinate >= p in A[i].{k}")
def _stream_read_positive_int(st:_CharStream,max_digits:int=128)->int:
 ch=st.skip_ws()
 if not ch or ch not in "0123456789":
  raise ValueError("Expected non-negative integer for n")
 a7=[]
 while True:
  c=st.peek()
  if c and c in "0123456789":
   a7.append(st.get())
   if len(a7)>max_digits:
    raise ValueError("Integer n exceeds digit bound")
  else:
   break
 if a7[0]=="0" and len(a7)>1:
  raise ValueError("Leading zero in JSON integer n")
 if st.peek() in (".","e","E"):
  raise ValueError("Non-integer number for n")
 return int("".join(a7))
def decode_challenge_json_stream(chunks,C:CurveSpec,fp_hex_len:int=96)->Tuple[int,Tuple[int,int]]:
 st=_CharStream(chunks)
 if st.skip_ws()!="{":
  raise ValueError("Challenge JSON must begin with '{'")
 st.get()
 an=set()
 a8:Optional[int]=None
 ab:Optional[Tuple[int,int]]=None
 b3:Optional[Tuple[int,int]]=None
 ao:Optional[int]=None
 if st.skip_ws()=="}":
  raise ValueError("Empty challenge JSON object")
 while True:
  st.skip_ws()
  key=_stream_read_string(st,max_len=64,capture=True)
  if key in an:
   raise ValueError(f"Duplicate JSON root key: {key!r}")
  an.add(key)
  if st.skip_ws()!=":":
   raise ValueError("Expected ':' after JSON root key")
  st.get()
  if key=="n":
   a8=_stream_read_positive_int(st)
   if not (1<=a8<C.r):
    raise ValueError("Auxiliary parameter n must satisfy 1 <= n < r")
  elif key=="T":
   c7=_stream_read_g1_value(st,max_len=1024)
   c8=json.loads(c7,object_pairs_hook=_strict_no_dup_object)
   ab=_decode_g1_pt(c8,C,fp_hex_len=fp_hex_len,allow_null=False)
  elif key=="A":
   if st.skip_ws()!="[":
    raise ValueError("Auxiliary powers field A must be a JSON array")
   st.get()
   cnt=0
   if st.skip_ws()=="]":
    st.get()
   else:
    while True:
     ca=_stream_read_g1_value(st,max_len=1024)
     bk=json.loads(ca,object_pairs_hook=_strict_no_dup_object)
     if cnt==0:
      b3=_decode_g1_pt(bk,C,fp_hex_len=fp_hex_len,allow_null=False)
     else:
      _validate_g1_wire_format_only(bk,C.p,fp_hex_len=fp_hex_len)
     cnt+=1
     sep=st.skip_ws()
     if sep==",":
      st.get()
      continue
     if sep=="]":
      st.get()
      break
     raise ValueError("Expected ',' or ']' in auxiliary powers array A")
   ao=cnt
  else:
   raise ValueError(f"Unexpected root key in challenge JSON: {key!r}")
  sep=st.skip_ws()
  if sep==",":
   st.get()
   continue
  if sep=="}":
   st.get()
   break
  raise ValueError("Expected ',' or '}' in challenge JSON root object")
 if st.skip_ws()!="":
  raise ValueError("Trailing characters after challenge JSON")
 if an!={"n","A","T"} or a8 is None or ab is None or ao is None:
  raise ValueError("Challenge JSON must have exact keys {'n', 'A', 'T'}")
 if ao!=a8:
  raise ValueError("Auxiliary powers array length len(A) != n")
 if b3!=ab:
  raise ValueError("Auxiliary power A[0] must equal T")
 return a8,ab
def decode_challenge_json(raw_json:str,C:CurveSpec,fp_hex_len:int=96)->Tuple[int,Tuple[int,int]]:
 if not isinstance(raw_json,str):
  raise ValueError("Challenge input must be UTF-8 JSON string")
 return decode_challenge_json_stream((raw_json,),C,fp_hex_len=fp_hex_len)
def encode_scalar_json(s:int,r:int)->str:
 if not (isinstance(s,int) and not isinstance(s,bool) and 1<=s<r):
  raise ValueError("Scalar s out of [1, r)")
 return json.dumps({"s":f"{s:064x}"},separators=(",",":"))
def decode_scalar_json(raw_json:str,r:int)->int:
 obj=json.loads(raw_json,object_pairs_hook=_strict_no_dup_object)
 if not isinstance(obj,dict) or set(obj.keys())!={"s"}:
  raise ValueError("Output JSON must have exact key {'s'}")
 b4=_parse_canonical_hex(obj["s"],64,r,"scalar s")
 if b4==0:
  raise ValueError("Scalar s must satisfy 1 <= s < r")
 return b4
def _make_powers_payload(C:CurveSpec,s:int,n_pow:int=4,fp_hex_len:int=96)->str:
 A_pts=[]
 sp=s%C.r
 for _ in range(n_pow):
  A_pts.append(C.mul1(sp,C.P))
  sp=(sp*s)%C.r
 return encode_challenge_json(n_pow,A_pts,A_pts[0],fp_hex_len=fp_hex_len)
def _mul_fp12_raw_bls(A_r,B_r,xi_r,p_m):
 x0,x1=xi_r
 def _m2(u,v):
  t0,t1=u[0]*v[0],u[1]*v[1]
  return ((t0-t1)%p_m,((u[0]+u[1])*(v[0]+v[1])-t0-t1)%p_m)
 def _a2(u,v):
  return ((u[0]+v[0])%p_m,(u[1]+v[1])%p_m)
 def _s2(u,v):
  return ((u[0]-v[0])%p_m,(u[1]-v[1])%p_m)
 def _mxi(u):
  return ((u[0]*x0-u[1]*x1)%p_m,(u[0]*x1+u[1]*x0)%p_m)
 def _m6(a0,a1,a2,b0,b1,b2):
  v0,v1,v2=_m2(a0,b0),_m2(a1,b1),_m2(a2,b2)
  c0=_a2(v0,_mxi(_s2(_m2(_a2(a1,a2),_a2(b1,b2)),_a2(v1,v2))))
  c1=_a2(_s2(_m2(_a2(a0,a1),_a2(b0,b1)),_a2(v0,v1)),_mxi(v2))
  c2=_a2(_s2(_m2(_a2(a0,a2),_a2(b0,b2)),_a2(v0,v2)),v1)
  return c0,c1,c2
 a00,a01,a02=A_r[0],A_r[2],A_r[4]
 a10,a11,a12=A_r[1],A_r[3],A_r[5]
 b00,b01,b02=B_r[0],B_r[2],B_r[4]
 b10,b11,b12=B_r[1],B_r[3],B_r[5]
 t0=_m6(a00,a01,a02,b00,b01,b02)
 t1=_m6(a10,a11,a12,b10,b11,b12)
 t2=_m6(_a2(a00,a10),_a2(a01,a11),_a2(a02,a12),_a2(b00,b10),_a2(b01,b11),_a2(b02,b12))
 e0=_a2(t0[0],_mxi(t1[2]))
 e1=_a2(t0[1],t1[0])
 e2=_a2(t0[2],t1[1])
 o0=_s2(t2[0],_a2(t0[0],t1[0]))
 o1=_s2(t2[1],_a2(t0[1],t1[1]))
 o2=_s2(t2[2],_a2(t0[2],t1[2]))
 return [e0,o0,e1,o1,e2,o2]
def _pow_fp12_raw_bls(A_r,e_m,xi_r,p_m):
 R_r=[(1,0)]+[(0,0)]*5
 B_r=A_r
 while e_m:
  if e_m&1:
   R_r=_mul_fp12_raw_bls(R_r,B_r,xi_r,p_m)
  B_r=_mul_fp12_raw_bls(B_r,B_r,xi_r,p_m)
  e_m>>=1
 return R_r
def verify_production_pyecc_interop(quick:bool=True)->Dict:
 C=CURVES["BLS12_381"]
 rng=random.Random(20261216)
 assert C.is_on_e1(C.P) and C.mul1(C.r,C.P) is None
 assert C.is_on_e2(C.Q) and C.mul2(C.r,C.Q) is None
 def rand_fp12()->Fp12:
  return Fp12([Fp2(rng.randrange(C.p),rng.randrange(C.p),C.p,C.beta) for _ in range(6)],C.xi)
 for _ in range(3 if quick else 6):
  a,b=rand_fp12(),rand_fp12()
  assert a.pow_fast(17)==(a**17)
  assert pyecc_fq12_to_tower(tower_to_pyecc_fq12(a),C.xi)==a
  assert tower_to_pyecc_fq12(a+b)==tower_to_pyecc_fq12(a)+tower_to_pyecc_fq12(b)
  assert tower_to_pyecc_fq12(a*b)==tower_to_pyecc_fq12(a)*tower_to_pyecc_fq12(b)
 ac=None
 try:
  import importlib as _imp
  _pe=_imp.import_module('py_ecc.optimized_bls12_381')
  ac=(_pe.pairing,_pe.G1,_pe.G2,_pe.multiply)
 except ImportError:
  ac=None
 s_secret=12345678901234567890123456789012345%C.r
 bn=_make_powers_payload(C,s_secret,n_pow=4,fp_hex_len=96)
 bu,au=decode_challenge_json(bn,C,fp_hex_len=96)
 T_chal_raw=C.mul1(s_secret,C.P)
 assert bu==4 and au==T_chal_raw
 assert decode_scalar_json(encode_scalar_json(s_secret,C.r),C.r)==s_secret
 ad=json.dumps(_encode_g1_pt(T_chal_raw,96),separators=(",",":"))
 def _lazy_stream(n_entries:int):
  yield f'{{"n":{n_entries},"A":['
  yield ad
  for _ in range(n_entries-1):
   yield ","+ad
  yield '],"T":'+ad+"}"
 assert decode_challenge_json_stream(_lazy_stream(64),C,fp_hex_len=96)==(64,T_chal_raw)
 tracemalloc.start()
 try:
  tracemalloc.reset_peak()
  bz,c3=decode_challenge_json_stream(_lazy_stream(512),C,fp_hex_len=96)
  _,ax=tracemalloc.get_traced_memory()
  tracemalloc.reset_peak()
  c4,c5=decode_challenge_json_stream(_lazy_stream(4096),C,fp_hex_len=96)
  _,aj=tracemalloc.get_traced_memory()
 finally:
  tracemalloc.stop()
 b5=4096*(len(ad)+1)
 assert bz==512 and c3==T_chal_raw and c4==4096 and c5==T_chal_raw
 assert ax<65536 and aj<65536 and aj<=ax+8192
 assert aj*10<b5
 ae=None
 bo=(C.p+1)>>2
 for b6 in range(1,50):
  rhs=(pow(b6,3,C.p)+C.b)%C.p
  av=pow(rhs,bo,C.p)
  if (av*av)%C.p==rhs:
   ay=(b6,av)
   if C.is_on_e1(ay) and C.mul1(C.r,ay) is not None:
    ae=ay
    break
 assert ae is not None
 t_enc=json.dumps(_encode_g1_pt(T_chal_raw,96),separators=(",",":"))
 bp=C.mul1((s_secret*s_secret)%C.r,C.P)
 b7=[f'{{"n":1,"n":1,"A":[{t_enc}],"T":{t_enc}}}',f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{T_chal_raw[0]:096x}","x":"{T_chal_raw[0]:096x}","y":"{T_chal_raw[1]:096x}"}}}}',f'{{"n":1,"A":[{t_enc}],"T":{t_enc},"extra":1}}',f'{{"n":1,"T":{t_enc}}}',f'{{"n":0,"A":[],"T":{t_enc}}}',f'{{"n":{C.r},"A":[{t_enc}],"T":{t_enc}}}',f'{{"n":true,"A":[{t_enc}],"T":{t_enc}}}',f'{{"n":2,"A":[{t_enc}],"T":{t_enc}}}',encode_challenge_json(1,[bp],T_chal_raw,96),'{"n":1,"A":[null],"T":null}',f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{T_chal_raw[0]:096X}","y":"{T_chal_raw[1]:096x}"}}}}',f'{{"n":1,"A":[{t_enc}],"T":{{"x":"0x{T_chal_raw[0]:094x}","y":"{T_chal_raw[1]:096x}"}}}}',f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{f"{T_chal_raw[0]:096x}"[1:]}","y":"{T_chal_raw[1]:096x}"}}}}',f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{C.p:096x}","y":"{T_chal_raw[1]:096x}"}}}}',encode_challenge_json(1,[(T_chal_raw[0],(T_chal_raw[1]+1)%C.p)],(T_chal_raw[0],(T_chal_raw[1]+1)%C.p),96),encode_challenge_json(1,[ae],ae,96),f'{{"n":2,"A":[{t_enc},{{]],"T":{t_enc}}}',f'{{"n":2,"A":[{t_enc},{{"x":"{T_chal_raw[0]:096x}","x":"{T_chal_raw[0]:096x}","y":"{T_chal_raw[1]:096x}"}}],"T":{t_enc}}}',f'{{"n":2,"A":[{t_enc},{{"x":"bad","y":"bad"}}],"T":{t_enc}}}',]
 ap=0
 for bad_js in b7:
  try:
   decode_challenge_json(bad_js,C,fp_hex_len=96)
   raise AssertionError(f"Malformed JSON challenge unexpectedly accepted: {bad_js[:80]}")
  except ValueError:
   ap+=1
 assert ap==len(b7)
 for bad_out in (f'{{"s":"{"0"*64}"}}',f'{{"x":"{s_secret:064x}"}}',f'{{"s":"{C.r:064x}"}}'):
  try:
   decode_scalar_json(bad_out,C.r)
   raise AssertionError(f"Invalid scalar output unexpectedly accepted: {bad_out}")
  except ValueError:
   pass
 aq=C.pairing_pyecc_compat(C.P,C.Q)
 ar=tower_to_pyecc_fq12(aq)
 bq=pairing_pyecc_v8_reference(C.Q,C.P)
 assert ar==bq
 assert list(ar.c)==PINNED_PYECC_V8_G0_COEFFS
 br=tower_to_pyecc_fq12(C.pairing_pyecc_compat(C.mul1(7,C.P),C.mul2(11,C.Q)))
 assert list(br.c)==PINNED_PYECC_V8_G7_11_COEFFS
 a5=C.pairing_pyecc_compat(au,C.Q)
 assert aq.pow_fast(s_secret)==a5
 b8=tower_to_pyecc_fq12(a5) if quick else pairing_pyecc_v8_reference(C.Q,au)
 assert tower_to_pyecc_fq12(a5)==b8
 bs=encode_scalar_json(s_secret,C.r)
 assert decode_scalar_json(bs,C.r)==s_secret
 b9=False
 if ac is not None:
  bi,PY_G1,PY_G2,c6=ac
  bv=bi(PY_G2,PY_G1,final_exponentiate=True)
  assert ar==PyEccFQ12([int(c) for c in bv.coeffs],C.p)
  bw=bi(PY_G2,c6(PY_G1,s_secret),final_exponentiate=True)
  assert b8==PyEccFQ12([int(c) for c in bw.coeffs],C.p)
  b9=True
 ba=[]
 bt=C.p%C.r
 bb=514631507721405306298073637848375664226723355710112857507800679889911926255%C.r
 bc=7204841108099674382329556960677470761815203831870653198871861458001451107105%C.r
 a3=64 if quick else 128
 bd=[(c.c0,c.c1) for c in aq.c]
 a9=(C.xi.c0,C.xi.c1)
 be=_pow_fp12_raw_bls(bd,bb,a9,C.p)
 bf=_pow_fp12_raw_bls(bd,bc,a9,C.p)
 at:Dict[int,List[int]]={}
 for d_p in (12,24,48,96):
  assert (C.r-1)%d_p==0 and d_p%12==0
  af=pow(7,(C.r-1)//d_p,C.r)
  assert pow(af,d_p,C.r)==1 and pow(af,d_p//2,C.r)!=1 and pow(af,d_p//3,C.r)!=1
  H_p=[pow(af,k,C.r) for k in range(d_p)]
  assert len(set(H_p))==d_p
  aw=set()
  ag=[]
  for h_p in H_p:
   if h_p in aw:
    continue
   orb=[]
   ak=h_p
   for _ in range(12):
    orb.append(ak)
    aw.add(ak)
    ak=(ak*bt)%C.r
   ag.append(min(orb))
  assert len(ag)==d_p//12 and len(aw)==d_p
  for h0 in ag:
   if h0 not in at:
    az=be if h0==1 else _pow_fp12_raw_bls(be,h0,a9,C.p)
    c9=bf if h0==1 else _pow_fp12_raw_bls(bf,h0,a9,C.p)
    bj=[]
    for i in range(a3):
     bj.append((12*az[0][0])%C.p)
     if i+1<a3:
      az=_mul_fp12_raw_bls(az,c9,a9,C.p)
    at[h0]=bj
  aa=[]
  ah=set()
  for i in range(a3):
   ai=(bb+i*bc)%C.r
   ah.add(pow(ai,d_p,C.r))
   aa.append(sum(at[h0][i] for h0 in ag)%C.p)
  bg=[0]*16
  for v in aa:
   bg[v&15]+=1
  bx=sum((b-a3/16.0)**2/(a3/16.0) for b in bg)
  by=sum(v/float(C.p) for v in aa)/a3
  bh=len(ah)-len(set(aa))
  assert len(ah)==a3 and bh==0
  ba.append({"d":d_p,"samples":a3,"distinct_cosets":len(ah),"distinct_T":len(set(aa)),"colls":bh,"chi2_16":round(bx,2),"mean_T_over_p":round(by,4),})
 return {"ring_isomorphism_ok":True,"pinned_pyecc_v8_kat_and_indep_pairing_exact":True,"live_pyecc_checked":b9,"g1_to_gt_reduction_exact":True,"canonical_json_wire_codec_ok":True,"streaming_decoder_o1_heap_verified":True,"streaming_peak_bytes_n512":ax,"streaming_peak_bytes_n4096":aj,"streaming_payload_bytes_n4096":b5,"canonical_json_rejected_malformed":ap,"production_bls12_381_period_suite":ba,}
if __name__=="__main__":
 verify_production_pyecc_interop(quick=True)
