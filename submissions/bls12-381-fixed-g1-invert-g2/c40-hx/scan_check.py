"";import json,os,random,re,sys
# Instruction-by-instruction interpreter for scan64b.s (scan_segment with 64/32/8-cell groups). Checks every cell and survivor
# against a Python reference and counts instructions per leaf length (no survivors) and per survivor (cold path).
M64=(1<<64)-1;_H=os.path.dirname(os.path.abspath(__file__));H=0x8000;SENT=0xFFFF
def listing():
	import base64,lzma
	t=lzma.decompress(base64.b85decode("".join(open(os.path.join(_H,"kernels_asm.b85")).read().split()))).decode()
	return re.split(r"(?m)^@@ scan64b.s\n",t)[1].split("\n@@ ")[0]
def parse(src):
	prog=[];lab={}
	for l in src.splitlines():
		l=l.split(";")[0].strip()
		if not l:continue
		if l.endswith(":"):lab[l[:-1]]=len(prog);continue
		op,_,rest=l.partition(" ");prog.append((op,[x.strip()for x in re.split(r",(?![^\[]*\])",rest)if x.strip()]))
	return prog,lab
class CPU:
	def __init__(s,prog,lab):s.p,s.l=prog,lab;s.x=[0]*31;s.sp=0;s.N=s.Z=s.C=0;s.mem={};s.n=0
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
	def ld(s,ad,n=8):return sum(s.mem.get(ad+i,0)<<(8*i)for i in range(n))
	def st(s,ad,v,n=8):
		for i in range(n):s.mem[ad+i]=(v>>(8*i))&255
	def imm(s,a):return int(a[1:],0)
	def op2(s,a):
		if len(a)==1:return s.imm(a[0])if a[0].startswith("#")else s.r(a[0])
		v=s.r(a[0]);k,sh=a[1].split();sh=int(sh[1:])
		return(v<<sh)&M64 if k=="lsl"else v>>sh
	def addr(s,ops):
		m=re.match(r"\[(\w+)(?:,\s*(#-?\w+|\w+)(?:,\s*lsl\s*#(\d+))?)?\](!?)",ops[0]);base,o,sh,pre=m.group(1),m.group(2),m.group(3),m.group(4)=="!"
		off=0 if o is None else(int(o[1:],0)if o.startswith("#")else s.r(o)<<int(sh or 0));post=int(ops[1][1:],0)if len(ops)>1 else None
		b=s.r(base);ea=b+off if post is None else b
		if pre:s.w(base,b+off)
		if post is not None:s.w(base,b+post)
		return ea&M64
	def flags(s,t,c=None):s.N=(t>>63)&1;s.Z=int(t&M64==0);s.C=s.C if c is None else c
	def run(s,entry,ret=M64):
		pc=s.l[entry];s.x[30]=ret
		while pc!=ret:
			op,a=s.p[pc];pc+=1;s.n+=1
			if op=="ldp":ea=s.addr(a[2:]);s.w(a[0],s.ld(ea));s.w(a[1],s.ld(ea+8))
			elif op=="stp":v0,v1=s.r(a[0]),s.r(a[1]);ea=s.addr(a[2:]);s.st(ea,v0);s.st(ea+8,v1)
			elif op=="ldr":ea=s.addr(a[1:]);s.w(a[0],s.ld(ea,4 if a[0][0]=="w"else 8))
			elif op=="ldrh":ea=s.addr(a[1:]);s.w(a[0],s.ld(ea,2))
			elif op=="str":v=s.r(a[0]);ea=s.addr(a[1:]);s.st(ea,v,4 if a[0][0]=="w"else 8)
			elif op=="strh":v=s.r(a[0]);ea=s.addr(a[1:]);s.st(ea,v&0xffff,2)
			elif op=="mov":s.w(a[0],s.imm(a[1])if a[1].startswith("#")else s.r(a[1]))
			elif op=="add":s.w(a[0],s.r(a[1])+s.op2(a[2:]))
			elif op=="sub":s.w(a[0],s.r(a[1])-s.op2(a[2:]))
			elif op=="mul":s.w(a[0],s.r(a[1])*s.r(a[2]))
			elif op in("and","ands"):t=s.r(a[1])&(s.op2(a[2:])&M64);s.w(a[0],t);(op=="ands")and s.flags(t,0)
			elif op=="tst":s.flags(s.r(a[0])&(s.op2(a[1:])&M64),0)
			elif op=="orr":s.w(a[0],s.r(a[1])|s.op2(a[2:]))
			elif op=="bic":s.w(a[0],s.r(a[1])&~s.op2(a[2:]))
			elif op=="cmp":t=s.r(a[0])-s.op2(a[1:]);s.flags(t&M64,int(t>=0))
			elif op=="lsr":s.w(a[0],s.r(a[1])>>((s.imm(a[2])if a[2].startswith("#")else s.r(a[2]))&63))
			elif op=="asr":v=s.r(a[1]);v-=(1<<64)if v>>63 else 0;s.w(a[0],v>>s.imm(a[2]))
			elif op=="rbit":s.w(a[0],int(format(s.r(a[1]),"064b")[::-1],2))
			elif op=="clz":v=s.r(a[1]);s.w(a[0],64-v.bit_length())
			elif op=="b":pc=s.l[a[0]]
			elif op=="b.eq":pc=s.l[a[0]]if s.Z else pc
			elif op=="b.ne":pc=s.l[a[0]]if not s.Z else pc
			elif op=="cbz":pc=s.l[a[1]]if s.r(a[0])==0 else pc
			elif op=="cbnz":pc=s.l[a[1]]if s.r(a[0])!=0 else pc
			elif op=="tbz":pc=s.l[a[2]]if not(s.r(a[0])>>s.imm(a[1]))&1 else pc
			elif op=="bl":s.x[30]=pc;pc=s.l[a[0]]
			elif op=="ret":pc=s.x[30]
			else:raise ValueError(op)
		return s.n
F,BLK,TF,SEGT,SURVB,VARS,TK,SP=1<<40,0x400000,0x500000,0x600000,0x800000,0x700000,0x700100,0x900000
TAILK=[(a,b,a&0x8000800080008000,b&0x8000800080008000)for a,b in[(0,0),(0xFFFF,0),(0xFFFFFFFF,0),(0xFFFFFFFFFFFF,0),(M64,0),(M64,0xFFFF),(M64,0xFFFFFFFF),(M64,0xFFFFFFFFFFFF)]]
def call(prog,lab,f,leaves,si=3):
	c=CPU(prog,lab);c.sp=SP
	for i,v in enumerate(f):c.st(F+2*i,v,2)
	for k,(a,n,T)in enumerate(leaves):c.st(BLK+16*k,a);c.st(BLK+16*k+8,a+n);c.st(TF+2*k,T,2)
	c.st(SEGT+8*si,F);c.st(VARS,SURVB);c.st(VARS+8,0)
	for k,v in enumerate(TAILK):[c.st(TK+32*k+8*j,x)for j,x in enumerate(v)]
	saved=[random.getrandbits(64)for _ in range(10)];[c.w("x%d"%r,v)for r,v in zip(range(19,29),saved)]
	for r,v in zip(range(8),(si,BLK,TF,len(leaves),SEGT,VARS,VARS+8,TK)):c.w("x%d"%r,v)
	n=c.run("scan_segment");ns=c.ld(VARS+8);surv=[(c.ld(SURVB+32*k),c.ld(SURVB+32*k+8),c.ld(SURVB+32*k+16))for k in range(ns)]
	out=[c.ld(F+2*i,2)for i in range(len(f))];ok=[c.r("x%d"%r)for r in range(19,29)]==saved and c.sp==SP and c.r("x0")==ns
	return n,surv,out,ok
def ref(f,leaves,si=3):
	f=list(f);surv=[]
	for a,n,T in leaves:
		for i in range(a,a+n):
			s=f[i]-H;f[i]=H
			if s>=T:surv.append((i,si,s));f[i]=SENT
	return surv,f
def check(seed=1,trials=60):
	prog,lab=parse(listing());rng=random.Random(seed);ok=True
	for t in range(trials):
		L=[];c=rng.randrange(0,9)
		for k in range(rng.randrange(1,8)):n=rng.choice([rng.randrange(1,70),rng.randrange(1,200),64,63,65,32,31,8,7,1]);L.append((c,n,rng.randrange(1,1<<15)));c+=n+rng.choice([0,0,rng.randrange(0,5)])
		p=rng.choice([0,.002,.02,.3]);f=[H+(rng.randrange(0,1<<15)if rng.random()<p else rng.randrange(0,8))for _ in range(c+16)]
		n,surv,out,good=call(prog,lab,f,L);es,ef=ref(f,L);ok&=good and surv==es and out==ef
	def cost(Ls):
		f=[H]*(sum(n for n,_ in Ls)+16);lv=[];c=0
		for n,T in Ls:lv.append((c,n,T));c+=n
		return call(prog,lab,f,lv)[0]
	per={L:(cost([(L,1+k)for k in range(8)])-cost([(L,1+k)for k in range(4)]))/4 for L in list(range(1,65))+[256]}
	cell=51/64;over=max(per[L]-cell*L for L in per)
	per.update({L:(cost([(L,1+k)for k in range(8)])-cost([(L,1+k)for k in range(4)]))/4 for L in range(65,192)});ov=[per[L]-cell*L for L in range(1,192)]
	worst=0
	for L in(8,24,64,128):
		base=cost([(L,100)])
		for c0 in range(0,L,3):
			f=[H]*(L+16);f[c0]=H+105;worst=max(worst,call(prog,lab,f,[(0,L,100)])[0]-base)
	return dict(ok=ok,cases=trials,cell=cell,leaf_overhead_max=over,per_leaf={str(k):v for k,v in per.items()if k<=64 or k==256},ov=ov,survivor_path_max=worst,g64_loop=[op for op,_ in prog[lab[".Lg64"]:lab[".Lg64c"]+2]].__len__())
if __name__=="__main__":
	req=json.load(sys.stdin)if not sys.stdin.isatty()else{};r=check(int(req.get("seed",1)),int(req.get("trials",60)));r.pop("per_leaf");r.pop("ov");print(json.dumps(r))
