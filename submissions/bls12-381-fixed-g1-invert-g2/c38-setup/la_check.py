"";import os,random,re,sys
# Instruction-by-instruction interpreter for la_hand.s (c37): _chi_mul, _bw_dot2, _bw_full.
# _chi_mul: output equals REDC(y CM) = (y CM + M r)/2^256 (M = -y CM r^-1 mod 2^256), is chi y mod r and < 2r, for every input y < 2^256; 144 instructions.
# _bw_dot2 / _bw_full: acc (7 / 9 limbs) + sum a_k b_k mod 2^(64 limbs), exact; per-term loop 41 / 78 instructions (differential in n).
# Every case: callee-saved x19..x30 and sp restored, x18 never touched, only the documented memory written.
M64=(1<<64)-1;_H=os.path.dirname(os.path.abspath(__file__))
Z=0xd201000000010000;R=Z**4-Z**2+1;CHI=(R-Z**3)%R  # chi = p^3 mod r = z^3 mod r (z = -Z)
def listing():
	import base64,lzma
	t=lzma.decompress(base64.b85decode("".join(open(os.path.join(_H,"kernels_asm.b85")).read().split()))).decode()
	return re.split(r"(?m)^@@ la_hand.s\n",t)[1].split("\n@@ ")[0]
def parse(src):
	prog=[];lab={}
	for l in src.splitlines():
		l=l.split(";")[0].strip()
		if not l:continue
		if l.endswith(":"):lab[l[:-1]]=len(prog);continue
		op,_,rest=l.partition(" ");prog.append((op,[x.strip()for x in re.split(r",(?![^\[]*\])",rest)if x.strip()]))
	return prog,lab
class CPU:
	def __init__(s,prog,lab):s.p,s.l=prog,lab;s.x=[0]*31;s.sp=0;s.N=s.Z=s.C=s.V=0;s.mem={};s.n=0;s.x18=False;s.wr=set()
	def reg(s,a):
		a=a.lower()
		if a in("x18","w18"):s.x18=True
		return a
	def r(s,a):
		a=s.reg(a)
		if a in("xzr","wzr"):return 0
		if a=="sp":return s.sp
		v=s.x[int(a[1:])];return v&0xffffffff if a[0]=="w"else v
	def w(s,a,v):
		a=s.reg(a)
		if a in("xzr","wzr"):return
		if a=="sp":s.sp=v&M64;return
		s.x[int(a[1:])]=v&(0xffffffff if a[0]=="w"else M64)
	def ld(s,ad):
		assert ad%8==0,"unaligned";return sum(s.mem.get(ad+i,0)<<(8*i)for i in range(8))
	def st(s,ad,v):
		assert ad%8==0,"unaligned"
		for i in range(8):s.mem[ad+i]=(v>>(8*i))&255;s.wr.add(ad+i)
	def addr(s,ops):
		m=re.match(r"\[(\w+)(?:,\s*#(-?\d+))?\](!?)$",ops[0]);base,off,pre=m.group(1),int(m.group(2)or 0),m.group(3)=="!";post=int(ops[1][1:])if len(ops)>1 else None
		b=s.r(base);ea=b+off if post is None else b
		if pre:s.w(base,b+off)
		if post is not None:s.w(base,b+post)
		return ea&M64
	def imm(s,a):return int(a[1:])if a.startswith("#")else s.r(a)
	def sub(s,a,b):
		t=(a-b)&M64;s.N=t>>63;s.Z=int(t==0);s.C=int(a>=b);s.V=int(((a^b)&(a^t))>>63);return t
	def run(s,entry,ret=M64):
		pc=s.l[entry];s.x[30]=ret
		while pc!=ret:
			op,a=s.p[pc];pc+=1;s.n+=1
			if op=="ldp":ea=s.addr(a[2:]);s.w(a[0],s.ld(ea));s.w(a[1],s.ld(ea+8))
			elif op=="stp":v0,v1=s.r(a[0]),s.r(a[1]);ea=s.addr(a[2:]);s.st(ea,v0);s.st(ea+8,v1)
			elif op=="ldr":ea=s.addr(a[1:]);s.w(a[0],s.ld(ea))
			elif op=="str":v=s.r(a[0]);ea=s.addr(a[1:]);s.st(ea,v)
			elif op in("adds","adcs","adc"):
				t=s.r(a[1])+s.imm(a[2])+(s.C if op!="adds"else 0);s.w(a[0],t)
				if op!="adc":s.C=t>>64;t&=M64;s.N=t>>63;s.Z=int(t==0)
			elif op=="subs":s.w(a[0],s.sub(s.r(a[1]),s.imm(a[2])))
			elif op=="cmp":s.sub(s.r(a[0]),s.imm(a[1]))
			elif op=="movn":assert a[2]=="lsl #32";s.w(a[0],~(int(a[1][1:])<<32))
			elif op=="mul":s.w(a[0],s.r(a[1])*s.r(a[2]))
			elif op=="umulh":s.w(a[0],(s.r(a[1])*s.r(a[2]))>>64)
			elif op=="b.ne":pc=s.l[a[0]]if not s.Z else pc
			elif op=="b.lt":pc=s.l[a[0]]if s.N!=s.V else pc
			elif op=="ret":pc=s.x[30]
			else:raise ValueError(op)
		return s.n
O,K,Y,A,B,SP=0x10000,0x20000,0x30000,0x40000,0x80000,0x200000
def le(v,n):return[(v>>(64*i))&M64 for i in range(n)]
def fresh(prog,lab,rng):
	c=CPU(prog,lab);c.sp=SP;c.x=[rng.getrandbits(64)for _ in range(31)];c.x[18]=0x1818;saved=c.x[19:30]+[c.sp];return c,saved
def restored(c,saved):return c.x[19:30]+[c.sp]==saved and c.x[18]==0x1818 and not c.x18
def chi_case(prog,lab,rng,y):
	CM=CHI*2**256%R;c,sv=fresh(prog,lab,rng)
	for i,v in enumerate(le(CM,4)+le(R,4)):c.st(K+8*i,v)
	for i,v in enumerate(le(y,4)):c.st(Y+8*i,v)
	c.wr=set();c.x[0],c.x[1],c.x[2]=O,Y,K;n=c.run("_chi_mul");o=sum(c.ld(O+8*i)<<(64*i)for i in range(4))
	T=y*CM;Mq=(-T*pow(R,-1,2**256))%2**256;ref=(T+Mq*R)>>256
	return n,o==ref and o%R==CHI*y%R and o<2*R and restored(c,sv)and c.wr==set(range(O,O+32))
def mac_case(prog,lab,rng,fn,accn,an,k):
	rv=lambda b:rng.choice([rng.getrandbits(b),(1<<b)-1,0,rng.getrandbits(b)|(((1<<b)-1)>>rng.randrange(b))])
	acc=rv(64*accn);a=[rv(64*an)for _ in range(k)];b=[rv(256)for _ in range(k)];c,sv=fresh(prog,lab,rng)
	for i,v in enumerate(le(acc,accn)):c.st(O+8*i,v)
	for j in range(k):
		for i,v in enumerate(le(a[j],an)):c.st(A+64*an//8*j+8*i,v)
		for i,v in enumerate(le(b[j],4)):c.st(B+32*j+8*i,v)
	c.wr=set();c.x[0],c.x[1],c.x[2],c.x[3]=O,A,B,k;n=c.run(fn);o=sum(c.ld(O+8*i)<<(64*i)for i in range(accn))
	ref=(acc+sum(x*y for x,y in zip(a,b)))%2**(64*accn);wr={w for w in c.wr if w<SP-0x1000}
	return n,o==ref and restored(c,sv)and wr==set(range(O,O+8*accn))
def check(seed=1,cases=400):
	prog,lab=parse(listing());rng=random.Random("la-hand:%d"%seed);ok=True;cn=set()
	ys=[0,1,R-1,R,2*R-1,2**256-1,2**255,M64,CHI]+[rng.choice([rng.getrandbits(256),rng.randrange(2*R),rng.getrandbits(256)|(M64<<rng.choice([0,64,128,192]))])for _ in range(cases)]
	for y in ys:n,g=chi_case(prog,lab,rng,y);ok&=g;cn.add(n)
	per={}
	for fn,accn,an in(("_bw_dot2",7,2),("_bw_full",9,4)):
		cnt={}
		for k in(0,1,2,3,7):
			for _ in range(max(4,cases//20)):n,g=mac_case(prog,lab,rng,fn,accn,an,k);ok&=g;cnt.setdefault(k,set()).add(n)
		ok&=all(len(v)==1 for v in cnt.values());c0,c1=min(cnt[1]),min(cnt[2]);loop=c1-c0
		ok&=all(min(cnt[k])==min(cnt[1])+(k-1)*loop for k in(1,2,3,7));per[fn]=dict(loop=loop,fixed=c0-loop,empty=min(cnt[0]))
	ok&=cn=={144}
	return dict(ok=bool(ok),chi_mul=sorted(cn),bw_dot2=per["_bw_dot2"],bw_full=per["_bw_full"],cases=len(ys))
if __name__=="__main__":
	import json;req=json.load(sys.stdin)if not sys.stdin.isatty()else{};print(json.dumps(check(int(req.get("seed",1)),int(req.get("cases",400)))))
