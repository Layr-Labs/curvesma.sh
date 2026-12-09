"""Bounded initial screen. The archived experiment.py remains the full suite."""
import ast
import contextlib
import hashlib
import io
import json
import pathlib
import runpy
import sys
import time

started = time.monotonic()
root = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(root))
sys.path.insert(0, str(root / "kernels"))
import certificate as cert
import a64
import math_checks
import table_check

certificate = cert.summary()
assert certificate["all_checks_pass"] and not certificate["failed"]
assert certificate["exact_claim_decimal"] < "122.600000000000000"

output = io.StringIO()
with contextlib.redirect_stdout(output):
    runpy.run_path(str(root / "numeric_check.py"), run_name="__main__")
numeric = json.loads(output.getvalue())
assert numeric["all_checks_pass"] and numeric["certificate"] == json.loads(json.dumps(certificate))
assert numeric["source_sha256"] == hashlib.sha256((root / "certificate.py").read_bytes()).hexdigest()

math = math_checks.check(cert)
assert math["all_checks_pass"]
table = table_check.check(root, cert)
assert table["ok"]

leaf = (root / "kernels/leaf.s").read_text()
sq_probe = leaf[:leaf.index(".globl fwd")] + "\n.globl fast_sq\nfast_sq:\nSQ_TBL x8,x9,x10,x11\nfast_sq_end:\nret\n"
sq_code, sq_labels = a64.a64_load(sq_probe)
assert sq_labels["fast_sq_end"][0] - sq_labels["fast_sq"][0] == 28
assert "ubfx x28,\\a,#1,#31" not in leaf[leaf.index(".macro SQ_TBL"):leaf.index(".endm",leaf.index(".macro SQ_TBL"))]
tree = ast.parse((root / "experiment.py").read_text())
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "DirectHomeMem")
mask = lambda n: (1 << n) - 1
ctx = {"SQ_T0_BASE":cert.SQ_AP_T0_LO,"SQ_LEAF_BASE":cert.SQ_AP_LEAF_LO,"M64":mask(64),"mask":mask}
for name in ("st64b","ld64b","_sq_target"):
    fn=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name==name)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[fn],type_ignores=[])),"experiment.py:"+name,"exec"),ctx)
class _Latch:
    def __init__(self):
        self.latch_sq=[None]*3; self.latch_m0=None; self.nstores=0; self.sto={}
leaf_decoder_vectors=0
for aa,bb,mm in ((0,0,0),(1,1,1),(mask(64),1,0),(mask(112),mask(112),mask(31)),(1<<63,1<<63,77),(mask(112),0,mask(31))):
    z=1+(mm<<1)+(aa<<32)+(bb<<144)
    raw=tuple((z>>(64*i))&mask(64) for i in range(4))
    for pad in ((0,0,0,0),(mask(64),)*4):
        latch=_Latch();ctx["st64b"](latch,cert.SQ_AP_LEAF_LO,raw+pad)
        expect=[((1<<63)|(aa&mask(63)),aa>>63),((1<<63)|(bb&mask(63)),bb>>63),((aa+bb)&mask(64),(aa+bb)>>64)]
        assert latch.latch_sq==expect and latch.latch_m0==raw[0] and latch.latch_z3==raw[3]
        row={8*i:0x1100+i for i in range(8)}; calls=[]
        class _Packet:
            latch_m0=raw[0]
            def _row(self,addr,n): calls.append((addr,n)); return row,0
        _Packet.ld64b=ctx["ld64b"];ctx["DirectHomeMem"]=_Packet
        got=_Packet().ld64b(cert.SQ_AP_LEAF_LO)
        assert got[:4]==tuple(row[8*i] for i in range(4)) and got[4]==mm
        assert got[5:]==tuple(row[8*i] for i in range(5,8)) and calls==[(cert.SQ_AP_LEAF_LO,8)]
        assert ctx["_sq_target"](latch,cert.SQ_AP_LEAF_LO+64)[-1]==0
        assert ctx["_sq_target"](latch,cert.SQ_AP_LEAF_LO+72)[-1]==8
        leaf_decoder_vectors+=1
route = (root / "kernels/route.s").read_text()
code, labels = a64.a64_load(route[route.index(".globl tbld_sq_delta\n"):])
base, mod64 = cert.SQ_D_DATA_LO, mask(64)
rows = 0
for m in (0, 1, (1 << 30) + 77, (1 << 31) - 1):
    for hi in (0, 1, (1 << 32) + 39, (1 << 33) - 1):
        init = dict(x0=m, x1=hi, x2=base, sp=0x800000, x30=0x51515151)
        a64.a64_run(code, labels, "tbld_sq_delta", init, {}, out_regs=init,
                    stop_pc=labels["tbld_sq_delta_loop"][0], limit=100)
        assert init["x3"] == hi << 31 and init["x4"] == 1 << 31
        assert init["x6"] == cert.C0 and init["x8"] == (cert.C0 * (1 << 30) - m * m) & mod64
        for lo in (0, 1, (1 << 30) + 17, (1 << 31) - 1):
            d, dst = (hi << 31) | lo, base + 32 * lo
            regs = dict(init, x2=dst, x3=d, x4=1)
            mem = {}
            a64.a64_run(code, labels, "tbld_sq_delta_loop", regs, mem, out_regs=regs, limit=100)
            assert regs["x2"] == dst + 32 and regs["x4"] == 0
            for c in range(4):
                assert mem[dst + 8*c] == (cert.C0*((1<<30)+((m*d)>>64)+c)-m*m)&mod64
                rows += 1
            del mem[dst]
            try: mem[dst]
            except KeyError: pass
            else: raise AssertionError("missing H_D row was accepted")

print(json.dumps(dict(all_checks_pass=True, score=certificate["exact_claim_decimal"],
                      certificate_checks=len(cert.FAILED), numeric_checks=numeric["all_checks_pass"],
                      math_checks=math["all_checks_pass"], table_checks=table["ok"],
                      sq_delta_rows=rows, leaf_decoder_vectors=leaf_decoder_vectors, separate_m0_pair=True, missing_row_control=True,
                      scope="Initial finite screen only; full archived experiment.py is separately run offline. Statistical chain-partition argument and custom fabric are analytical assumptions, not empirically certified.",
                      seconds=round(time.monotonic()-started, 3)), sort_keys=True))
