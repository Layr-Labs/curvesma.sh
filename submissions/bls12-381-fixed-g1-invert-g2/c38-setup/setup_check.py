"";import json,os,random,re,sys
# Instruction-by-instruction interpreter for setup6f.s (c38): the per-(slice, pair) and per-(run, pair) setup c = a(s) r^-1 mod p for p < 2^63.
# Pair entry (factor base, per ideal): F_j = e_j(s) r^-1 2^64 mod p (j = 0..5; e_0 = 1), O = p 2^40 (two words), p, n' = -p^-1 mod 2^64.
# c = REDC(O + sum_j a_j F_j) for any O = 0 mod p with 0 <= U <= p 2^64 (production O = p 2^40; edge cases O = p 2^64, p 2^63) = (U + m p)/2^64 (m = U n' mod 2^64), minus p if >= p; |a_j| < 2^37 keeps 0 <= U < p 2^41.
# Checks: c equals sum_j a_j e_j(s) r^-1 mod p and, in the power basis e_j(s) = s^j, slice12.c's setup6 (Horner with bar_red, ported below)
# bit for bit; 39 instructions on every input (straight-line); callee-saved registers, sp and x18 untouched, no memory written.
M64=(1<<64)-1;_H=os.path.dirname(os.path.abspath(__file__))
def listing():
	import base64,lzma
	t=lzma.decompress(base64.b85decode("".join(open(os.path.join(_H,"kernels_asm.b85")).read().split()))).decode()
	return re.split(r"(?m)^@@ setup6f.s\n",t)[1].split("\n@@ ")[0]
def parse(src):
	prog=[];lab={}
	for l in src.splitlines():
		l=l.split(";")[0].strip()
		if not l:continue
		if l.endswith(":"):lab[l[:-1]]=len(prog);continue
		op,_,rest=l.partition(" ");prog.append((op,[x.strip()for x in re.split(r",(?![^\[]*\])",rest)if x.strip()]))
	return prog,lab
def sg(v):return v-(1<<64)if v>>63 else v
class CPU:
	def __init__(s,prog,lab):s.p,s.l=prog,lab;s.x=[0]*31;s.sp=0;s.C=0;s.mem={};s.n=0;s.x18=False;s.wr=False
	def r(s,a):
		a=a.lower()
		if a in("x18","w18"):s.x18=True
		if a in("xzr","wzr"):return 0
		if a=="sp":return s.sp
		return s.x[int(a[1:])]
	def w(s,a,v):
		a=a.lower()
		if a in("x18","w18"):s.x18=True
		s.x[int(a[1:])]=v&M64
	def ld(s,ad):assert ad%8==0,"unaligned";return s.mem[ad]
	def addr(s,ops):m=re.match(r"\[(\w+)(?:,\s*#(-?\d+))?\]$",ops[0]);assert len(ops)==1;return(s.r(m.group(1))+int(m.group(2)or 0))&M64
	def imm(s,a):return int(a[1:])if a.startswith("#")else s.r(a)
	def run(s,entry,ret=M64):
		pc=s.l[entry];s.x[30]=ret
		while pc!=ret:
			op,a=s.p[pc];pc+=1;s.n+=1
			if op=="ldp":ea=s.addr(a[2:]);s.w(a[0],s.ld(ea));s.w(a[1],s.ld(ea+8))
			elif op=="mul":s.w(a[0],s.r(a[1])*s.r(a[2]))
			elif op=="smulh":s.w(a[0],(sg(s.r(a[1]))*sg(s.r(a[2])))>>64)
			elif op=="umulh":s.w(a[0],(s.r(a[1])*s.r(a[2]))>>64)
			elif op=="adds":t=s.r(a[1])+s.imm(a[2]);s.w(a[0],t);s.C=t>>64
			elif op=="adc":s.w(a[0],s.r(a[1])+s.imm(a[2])+s.C)
			elif op in("cmp","subs"):
				x,y=(s.r(a[0]),s.imm(a[1]))if op=="cmp"else(s.r(a[1]),s.imm(a[2]));s.C=int(x>=y)
				if op=="subs":s.w(a[0],x-y)
			elif op=="csel":assert a[3]=="hs";s.w(a[0],s.r(a[1])if s.C else s.r(a[2]))
			elif op=="ret":pc=s.x[30]
			else:raise ValueError(op)
		return s.n
def bar_red(p,x):  # slice12.c bar_red (bar_init: k = bit length of p, mu = floor(2^(2k)/p))
	k=p.bit_length();mu=(1<<(2*k))//p;xs=(x>>(k-1))&M64;q=((xs*mu)>>(k+1))&M64;r=(x-q*p)%(1<<128)
	if r>=p:r-=p
	if r>=p:r-=p
	return r&M64
def setup6_ref(p,s,rinv,a,amax=4096):  # slice12.c setup6 (power basis)
	aoff=p*((amax+p-1)//p);v=0
	for i in range(5,-1,-1):
		v=bar_red(p,v*s);v+=bar_red(p,((a[i]&M64)+aoff)&M64)
		if v>=p:v-=p
	return bar_red(p,v*rinv)
PE,AE=0x10000,0x20000
def case(prog,lab,rng,p,E,rinv,a,O=None):
	c=CPU(prog,lab);c.sp=0x80000;c.x=[rng.getrandbits(64)for _ in range(31)];c.x[18]=0x1818;sv=c.x[19:30]+[c.sp]
	F=[e*rinv*2**64%p for e in E];O=p<<40 if O is None else O;inv=pow(p,-1,2**64)
	for i,v in enumerate(F+[O&M64,O>>64,p,(-inv)%2**64]):c.mem[PE+8*i]=v
	for i,v in enumerate(a):c.mem[AE+8*i]=v&M64
	mem0=dict(c.mem);c.x[0],c.x[1]=PE,AE;n=c.run("_setupf");out=c.x[0]
	ok=out==sum(x*e for x,e in zip(a,E))*rinv%p and c.x[19:30]+[c.sp]==sv and c.x[18]==0x1818 and not c.x18 and c.mem==mem0
	return n,out,ok
def check(seed=1,cases=3000):
	prog,lab=parse(listing());rng=random.Random("setup6f:%d"%seed);ok=True;cn=set();ref=0
	for t in range(cases):
		k=rng.choice([15,20,24,31,32,40,48,55,62,63]);p=rng.randrange(1<<(k-1),1<<k)|1
		if p<3:p=3
		s=rng.randrange(1,p);rinv=rng.randrange(1,p)
		amax=rng.choice([1<<13,1<<37])-1;a=[rng.choice([rng.randrange(-amax,amax+1),amax,-amax,0])for _ in range(6)]
		if t%2==0:  # power basis, |a_j| <= 4095 (slice12.c's a + aoff range): compare with slice12.c's setup6
			a=[rng.choice([rng.randrange(-4095,4096),4095,-4095,0])for _ in range(6)];E=[pow(s,j,p)for j in range(6)];n,out,g=case(prog,lab,rng,p,E,rinv,a);g&=out==setup6_ref(p,s,rinv,a);ref+=1
		else:E=[1]+[rng.randrange(p)for _ in range(5)];n,out,g=case(prog,lab,rng,p,E,rinv,a)
		ok&=g;cn.add(n)
	for t in range(64):  # edge: U = O = p 2^64 (low word 0, m = 0, no carry): c = p - p = 0; also O = p 2^63 + a = 0
		k=rng.choice([15,32,48,63]);p=rng.randrange(1<<(k-1),1<<k)|1;E=[1]+[rng.randrange(p)for _ in range(5)]
		n,out,g=case(prog,lab,rng,p,E,rng.randrange(1,p),[0]*6,O=p<<(64-(t&1)));ok&=g and out==0;cn.add(n)
	return dict(ok=bool(ok and cn=={39}),instructions=sorted(cn),cases=cases,vs_setup6=ref)
if __name__=="__main__":
	req=json.load(sys.stdin)if not sys.stdin.isatty()else{};print(json.dumps(check(int(req.get("seed",1)),int(req.get("cases",3000)))))
