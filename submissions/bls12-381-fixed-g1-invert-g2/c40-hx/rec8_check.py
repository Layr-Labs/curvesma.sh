"";import json,os,random,re,sys
# Instruction-by-instruction interpreter for scatter8.s (slice-walk records in the run walk's 8-byte format, lean8's input).
# Memory: byte-addressed, little-endian, in 64 KiB blocks (aligned accesses only).
# Checks every page's records (cell mod 2^32, score) in emission order per chunk, the hand-off queue, and the instruction counts.
M64=(1<<64)-1;_H=os.path.dirname(os.path.abspath(__file__))
def listing():
	import base64,lzma
	t=lzma.decompress(base64.b85decode("".join(open(os.path.join(_H,"kernels_asm.b85")).read().split()))).decode()
	return re.split(r"(?m)^@@ scatter8.s\n",t)[1].split("\n@@ ")[0]
def parse(src):
	prog=[];lab={}
	for l in src.splitlines():
		l=l.split(";")[0].strip()
		if not l:continue
		if l.endswith(":"):lab[l[:-1]]=len(prog);continue
		op,_,rest=l.partition(" ");prog.append((op,[x.strip()for x in re.split(r",(?![^\[]*\])",rest)if x.strip()]))
	return prog,lab
class CPU:
	def __init__(s,prog,lab):s.p,s.l=prog,lab;s.x=[0]*31;s.mem={};s.n=0
	def r(s,a):v=s.x[int(a[1:])];return v&0xffffffff if a[0]=="w"else v
	def w(s,a,v):s.x[int(a[1:])]=v&(0xffffffff if a[0]=="w"else M64)
	def blk(s,ad,n):
		assert ad%n==0,"unaligned";k=ad>>16
		if k not in s.mem:s.mem[k]=bytearray(1<<16)
		return s.mem[k],ad&0xffff
	def ld(s,ad,n=8):m,o=s.blk(ad,n);return int.from_bytes(m[o:o+n],"little")
	def st(s,ad,v,n=8):m,o=s.blk(ad,n);m[o:o+n]=(v&((1<<(8*n))-1)).to_bytes(n,"little")
	def addr(s,ops):
		m=re.match(r"\[(\w+)(?:,\s*(#-?\w+|\w+)(?:,\s*lsl\s*#(\d+))?)?\]$",ops[0]);base,o,sh=m.group(1),m.group(2),m.group(3)
		off=0 if o is None else(int(o[1:],0)if o.startswith("#")else s.r(o)<<int(sh or 0));post=int(ops[1][1:],0)if len(ops)>1 else None
		b=s.r(base)
		if post is not None:s.w(base,b+post);return b
		return(b+off)&M64
	def run(s,entry,ret=M64):
		pc=s.l[entry];s.x[30]=ret
		while pc!=ret:
			op,a=s.p[pc];pc+=1;s.n+=1
			if op=="lsr":s.w(a[0],s.r(a[1])>>int(a[2][1:],0))
			elif op=="sub":s.w(a[0],s.r(a[1])-int(a[2][1:],0))
			elif op=="ldr":ea=s.addr(a[1:]);s.w(a[0],s.ld(ea))
			elif op=="str":v=s.r(a[0]);ea=s.addr(a[1:]);s.st(ea,v)
			elif op=="stp":n=4 if a[0][0]=="w"else 8;v0,v1=s.r(a[0]),s.r(a[1]);ea=s.addr(a[2:]);s.st(ea,v0,n);s.st(ea+n,v1,n)
			elif op=="tbnz":pc=s.l[a[2]]if(s.r(a[0])>>int(a[1][1:],0))&1 else pc
			elif op=="ret":pc=s.x[30]
			else:raise ValueError(op)
		return s.n
TT,Q,FR,QB,FB=0x10000000,0x20000000,0x20000008,0x30000000,0x40000000
def check(seed=1,records=300000,chunks=5):
	prog,lab=parse(listing());rng=random.Random(seed);c=CPU(prog,lab);ok=True
	ids=[rng.randrange(1<<30)for _ in range(chunks)];win=lambda k:(1<<40)+(k<<21)
	for j,ch in enumerate(ids):c.st(TT+8*ch,win(j))
	nfree=4*chunks;[c.st(FB+8*k,win(chunks+k))for k in range(nfree)];c.st(Q,QB);c.st(FR,FB)
	exp={ch:[]for ch in ids};hot=cold=0;full=0
	for t in range(records):
		ch=ids[0]if t<270000 else rng.choice(ids);cell=(ch<<30)|rng.randrange(1<<30);sc=rng.randrange(1<<16)
		for r_,v in zip(("x0","x1","x2","x3","x4"),(cell,sc,TT,Q,FR)):c.w(r_,v)
		n0=c.n;c.run("scatter8");d=c.n-n0;exp[ch].append((cell&0xffffffff,sc))
		f=len(exp[ch])%(1<<17)==0;full+=f
		if f:cold=max(cold,d)
		else:ok&=d==6;hot+=1
	qn=(c.ld(Q)-QB)//16;ok&=qn==full
	got={ch:[]for ch in ids};q=[(c.ld(QB+16*k),c.ld(QB+16*k+8))for k in range(qn)]
	for pg,ch in q:ok&=pg%(1<<21)==0;got[ch]+=[(c.ld(pg+8*i,4),c.ld(pg+8*i+4,4))for i in range(1<<17)]
	for ch in ids:tail=c.ld(TT+8*ch);pg=tail&~((1<<21)-1);ok&=tail-pg<(1<<20);got[ch]+=[(c.ld(pg+8*i,4),c.ld(pg+8*i+4,4))for i in range((tail-pg)//8)]
	ok&=got==exp
	return dict(ok=ok,records=records,pages_handed=full,hot=6,inline_hot=5,cold_max=cold)
if __name__=="__main__":
	req=json.load(sys.stdin)if not sys.stdin.isatty()else{};print(json.dumps(check(int(req.get("seed",1)))))
