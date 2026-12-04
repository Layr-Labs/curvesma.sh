"";import json,os,random,re,sys
# Instruction-by-instruction interpreter for krylov5c.s (c39; owner_part with absolute entry addresses, unit loop unrolled x4, general groups in two passes).
# Checks the five-vector positive/negative sums against Python integers and the count against F + 36.5 u + 103 g (overhead_max = F).
M64=(1<<64)-1;_H=os.path.dirname(os.path.abspath(__file__))
def listing(sec="krylov5c.s"):
	import base64,lzma
	t=lzma.decompress(base64.b85decode("".join(open(os.path.join(_H,"kernels_asm.b85")).read().split()))).decode()
	return re.split(r"(?m)^@@ "+re.escape(sec)+r"\n",t)[1].split("\n@@ ")[0]
def parse(src):
	prog=[];lab={}
	for l in src.splitlines():
		l=l.split(";")[0].strip()
		if not l:continue
		if l.endswith(":"):lab[l[:-1]]=len(prog);continue
		op,_,rest=l.partition(" ");prog.append((op,[x.strip()for x in re.split(r",(?![^\[]*\])",rest)if x.strip()]))
	return prog,lab
class CPU:
	def __init__(s,prog,lab):s.p,s.l=prog,lab;s.x=[0]*31;s.sp=0;s.C=0;s.Z=0;s.mem={};s.n=0
	def r(s,a):
		a=a.lower()
		if a in("xzr","wzr"):return 0
		if a=="sp":return s.sp
		v=s.x[int(a[1:])];return v&0xffffffff if a[0]=="w"else v
	def w(s,a,v):
		a=a.lower()
		if a in("xzr","wzr"):return
		if a=="sp":s.sp=v&M64;return
		s.x[int(a[1:])]=v&(0xffffffff if a[0]=="w"else M64)
	def ld(s,ad,n=8):
		assert ad%n==0,"unaligned";return sum(s.mem.get(ad+i,0)<<(8*i)for i in range(n))
	def st(s,ad,v,n=8):
		assert ad%n==0,"unaligned"
		for i in range(n):s.mem[ad+i]=(v>>(8*i))&255
	def addr(s,ops):
		m=re.match(r"\[(\w+)(?:,\s*#(-?\d+))?\](!?)",ops[0]);base,off,pre=m.group(1),int(m.group(2)or 0),m.group(3)=="!";post=int(ops[1][1:])if len(ops)>1 else None
		b=s.r(base);ea=b+off if post is None else b
		if pre:s.w(base,b+off)
		if post is not None:s.w(base,b+post)
		return ea&M64
	def imm(s,a):return int(a[1:])if a.startswith("#")else s.r(a)
	def run(s,entry,ret=M64):
		pc=s.l[entry];s.x[30]=ret
		while pc!=ret:
			op,a=s.p[pc];pc+=1;s.n+=1
			if op=="ldp":ea=s.addr(a[2:]);s.w(a[0],s.ld(ea));s.w(a[1],s.ld(ea+8))
			elif op=="stp":v0,v1=s.r(a[0]),s.r(a[1]);ea=s.addr(a[2:]);s.st(ea,v0);s.st(ea+8,v1)
			elif op=="ldr":ea=s.addr(a[1:]);s.w(a[0],s.ld(ea,4 if a[0][0]=="w"else 8))
			elif op=="ldrb":ea=s.addr(a[1:]);s.w(a[0],s.ld(ea,1))
			elif op=="str":v=s.r(a[0]);ea=s.addr(a[1:]);s.st(ea,v)
			elif op=="mov":s.w(a[0],s.r(a[1]))
			elif op=="add":s.w(a[0],s.r(a[1])+s.imm(a[2]))
			elif op in("adds","adcs","adc"):
				t=s.r(a[1])+s.imm(a[2])+(s.C if op!="adds"else 0);s.w(a[0],t)
				if op!="adc":s.C=t>>64
			elif op=="subs":t=s.r(a[1])-s.imm(a[2]);s.w(a[0],t);s.C=int(t>=0);s.Z=int(t&M64==0)
			elif op=="cinc":assert a[2]=="hs";s.w(a[0],s.r(a[1])+s.C)
			elif op=="mul":s.w(a[0],s.r(a[1])*s.r(a[2]))
			elif op=="umulh":s.w(a[0],(s.r(a[1])*s.r(a[2]))>>64)
			elif op=="and":s.w(a[0],s.r(a[1])&s.imm(a[2]))
			elif op=="lsr":s.w(a[0],s.r(a[1])>>s.imm(a[2]))
			elif op=="tbnz":pc=s.l[a[2]]if(s.r(a[0])>>s.imm(a[1]))&1 else pc
			elif op=="b":pc=s.l[a[0]]
			elif op=="b.ne":pc=s.l[a[0]]if not s.Z else pc
			elif op=="cbz":pc=s.l[a[1]]if s.r(a[0])==0 else pc
			elif op=="ret":pc=s.x[30]
			else:raise ValueError(op)
		return s.n
ACC,SLOT,IDX,COEF,HDR,SP=0x10000,1<<40,0x20000,0x30000,0x40000,0x80000
def case(cpu,rng,cu,cg,slots=24):
	X=[[rng.choice([rng.getrandbits(256)]*6+[0,M64<<192|M64,(1<<256)-1,1<<255])for _ in range(10)]for _ in range(slots)]
	for j in range(slots):
		for v in range(10):cpu.st(SLOT+320*j+(160 if v>=5 else 0)+32*(v%5),X[j][v]&M64);[cpu.st(SLOT+320*j+(160 if v>=5 else 0)+32*(v%5)+8*k,(X[j][v]>>(64*k))&M64)for k in range(4)]
	ent=lambda:(lambda j,h:(j,h))(rng.randrange(slots),rng.randrange(2))
	up,gp,un,gn=([ent()for _ in range(c)]for c in(cu[0],cg[0],cu[1],cg[1]))
	cp=[rng.choice([4,5,198,255,rng.randrange(4,256)])for _ in gp];cn=[rng.choice([4,255,rng.randrange(4,256)])for _ in gn]
	for i,(j,h)in enumerate(up+gp+un+gn):cpu.st(IDX+8*i,SLOT+320*j+160*h)
	for i,c in enumerate(cp+cn):cpu.st(COEF+i,c,1)
	for i,c in enumerate((len(up),len(gp),len(un),len(gn))):cpu.st(HDR+4*i,c,4)
	acc=[rng.choice([rng.getrandbits(320),(1<<320)-1,0])for _ in range(10)]
	for k in range(10):[cpu.st(ACC+40*k+8*i,(acc[k]>>(64*i))&M64)for i in range(5)]
	for v in range(5):
		acc[v]=(acc[v]+sum(X[j][v+5*h]for j,h in up)+sum(c*X[j][v+5*h]for(j,h),c in zip(gp,cp)))%(1<<320)
		acc[5+v]=(acc[5+v]+sum(X[j][v+5*h]for j,h in un)+sum(c*X[j][v+5*h]for(j,h),c in zip(gn,cn)))%(1<<320)
	return acc
def check(seed=1,trials=120,sec="krylov5c.s",U=36.5,G=103):
	prog,lab=parse(listing(sec));rng=random.Random(seed);ok=True;over=set();loops={}
	for t in range(trials):
		cu=(rng.randrange(0,9),rng.randrange(0,9));cg=(rng.randrange(0,5),rng.randrange(0,5))
		if t<16:cu=(t&1,(t>>2)&1);cg=((t>>1)&1,(t>>3)&1)
		elif t<80:cu=((t-16)%8+1,(t-16)//8+1);cg=(t%3,(t//3)%3)
		cpu=CPU(prog,lab);cpu.sp=SP;exp=case(cpu,rng,cu,cg);[cpu.w(r,v)for r,v in(("x0",ACC),("x1",0),("x2",IDX),("x3",COEF),("x4",HDR))]
		x19=[rng.getrandbits(64)for _ in range(11)];[cpu.w("x%d"%r,v)for r,v in zip(range(19,30),x19)]
		n=cpu.run("owner_part");got=[sum(cpu.ld(ACC+40*k+8*i)<<(64*i)for i in range(5))for k in range(10)]
		ok&=got==exp and[cpu.r("x%d"%r)for r in range(19,30)]==x19 and cpu.sp==SP
		over.add(n-U*sum(cu)-G*sum(cg))
	body=lambda L:[op for op,_ in prog[lab[L]:]][:[op for op,_ in prog[lab[L]:]].index("b.ne")+1]
	ub,ga,gb=body(".Lup_b0"),body(".LgpA"),body(".LgpB")
	return dict(ok=ok,cases=trials,overhead_max=max(over),overhead_all=sorted(over),unit_loop=len(ub),general_loop=[len(ga),len(gb)],branches=sorted({op for op,_ in prog if op in("b","b.ne","b.eq","cbz","cbnz","tbz","tbnz","br","bl")}),registers_x18_unused=all("x18"not in a for _,A in prog for a in A))
if __name__=="__main__":
	req=json.load(sys.stdin)if not sys.stdin.isatty()else{};print(json.dumps(check(int(req.get("seed",1)),int(req.get("trials",120)))))
