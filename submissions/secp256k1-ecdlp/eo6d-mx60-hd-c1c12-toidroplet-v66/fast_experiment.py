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
import archive_check
import math_checks
import table_check

certificate = cert.summary()
assert certificate["all_checks_pass"] and not certificate["failed"]
assert certificate["exact_claim_decimal"] < "122.590000000000000"

output = io.StringIO()
with contextlib.redirect_stdout(output):
    runpy.run_path(str(root / "numeric_check.py"), run_name="__main__")
numeric = json.loads(output.getvalue())
assert numeric["all_checks_pass"] and numeric["certificate"] == json.loads(json.dumps(certificate))
assert numeric["source_sha256"] == hashlib.sha256((root / "certificate.py").read_bytes()).hexdigest()

count_out = io.StringIO()
with contextlib.redirect_stdout(count_out):
    runpy.run_path(str(root / "count_audit.py"), run_name="__main__")
count_report = json.loads(count_out.getvalue())
assert count_report["total_bytes"] == cert.PROGRAM_SOURCE_BYTES

math = math_checks.check(cert)
assert math["all_checks_pass"]
table = table_check.check(root, cert)
assert table["ok"]
archive = archive_check.check(root)
assert archive["all_checks_pass"]

leaf = (root / "kernels/leaf.s").read_text()
sq_probe = leaf[:leaf.index(".globl fwd")] + "\n.globl fast_sq\nfast_sq:\nSQ_TBL x8,x9,x10,x11\nfast_sq_end:\nret\n"
sq_code, sq_labels = a64.a64_load(sq_probe)
assert sq_labels["fast_sq_end"][0] - sq_labels["fast_sq"][0] == 28
assert "ubfx x28,\\a,#1,#31" not in leaf[leaf.index(".macro SQ_TBL"):leaf.index(".endm", leaf.index(".macro SQ_TBL"))]
secp_txt = (root / "kernels/secp_fe.s").read_text()
ys_txt = (root / "kernels/ystage.s").read_text()
secp_code, secp_labels = a64.a64_load(secp_txt + "\n" + ys_txt[ys_txt.index(".globl yalloc_b\n"):ys_txt.index("yfatal:\n")])
assert (secp_labels["fe_sqr_r"][0] - secp_labels["fe_sqr_f"][0] == 71
        and secp_labels["fe_sqr1_nc_h"][0] - secp_labels["fe_sqr_r"][0] == 67
        and secp_labels["fe_sqr_k_nc_h"][0] - secp_labels["fe_sqr1_nc_h"][0] == 57)
del sq_code, sq_labels, secp_code, secp_labels, leaf, secp_txt, ys_txt
a64._CC_CACHE.clear(); a64._TG_CACHE.clear()
import gc; gc.collect()

tree = ast.parse((root / "experiment.py").read_text())
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "DirectHomeMem")
mask = lambda n: (1 << n) - 1
ctx = {"SQ_T0_BASE": cert.SQ_AP_T0_LO, "SQ_LEAF_BASE": cert.SQ_AP_LEAF_LO, "M64": mask(64), "mask": mask}
for name in ("st64b", "ld64b", "_sq_target"):
    fn = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == name)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[fn], type_ignores=[])), "experiment.py:" + name, "exec"), ctx)
class _Latch:
    def __init__(self):
        self.latch_sq = [None] * 3; self.latch_m0 = None; self.latch_z3 = None; self.nstores = 0; self.sto = {}
route = (root / "kernels/route.s").read_text()
code, labels = a64.a64_load(route[route.index(".globl tbld_sq_m0\n"):])
ls64_m0 = ([(0, 1 << 64)], [(cert.SQ_M0_DATA_LO, cert.SQ_M0_DATA_LO + 64)])
leaf_decoder_vectors = 0
for aa, bb, mm in ((0, 0, 0), (1, 1, 1), (mask(64), 1, 0), (mask(112), mask(112), mask(31)), (1 << 63, 1 << 63, 77), (mask(112), 0, mask(31))):
    z = 1 + (mm << 1) + (aa << 32) + (bb << 144)
    raw = tuple((z >> (64 * i)) & mask(64) for i in range(4))
    m0_mem = {}
    cnt_m0 = a64.a64_run(code, labels, "tbld_sq_m0", dict(x0=raw[0], x1=cert.SQ_M0_DATA_LO, sp=0x800000, x30=0x51515151), m0_mem, ls64=ls64_m0, limit=100)
    assert cnt_m0 == 11
    row = {8 * i: m0_mem[cert.SQ_M0_DATA_LO + 8 * i] for i in range(8)}
    prod_m0 = mm * raw[0]
    assert tuple(row[8 * i] for i in range(8)) == (cert.C0, prod_m0 & mask(64), prod_m0 >> 64, mm, cert.SQ_AP_T0_LO, 0, 0, 0)
    for pad in ((0, 0, 0, 0), (mask(64),) * 4):
        latch = _Latch(); ctx["st64b"](latch, cert.SQ_AP_LEAF_LO, raw + pad)
        expect = [((1 << 63) | (aa & mask(63)), aa >> 63), ((1 << 63) | (bb & mask(63)), bb >> 63), ((aa + bb) & mask(64), (aa + bb) >> 64)]
        assert latch.latch_sq == expect and latch.latch_m0 == raw[0] and latch.latch_z3 == raw[3]
        calls = []
        class _Packet:
            latch_m0 = raw[0]
            def _row(self, addr, n): calls.append((addr, n)); return row, 0
        _Packet.ld64b = ctx["ld64b"]; ctx["DirectHomeMem"] = _Packet
        got = _Packet().ld64b(cert.SQ_AP_LEAF_LO)
        assert got == tuple(row[8 * i] for i in range(8)) and calls == [(cert.SQ_AP_LEAF_LO, 8)]
        assert ctx["_sq_target"](latch, cert.SQ_AP_LEAF_LO)[2:] == ("SQ_M0", raw[0], 0, 0)
        assert ctx["_sq_target"](latch, cert.SQ_AP_T0_LO + 72)[2:] == ("SQ_M0", raw[0], 0, 8)
        assert ctx["_sq_target"](latch, cert.SQ_AP_T0_LO + 80)[2:] == ("SQ_M0", raw[0], 0, 16)
        leaf_decoder_vectors += 1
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
                assert mem[dst + 8 * c] == (cert.C0 * ((1 << 30) + ((m * d) >> 64) + c) - m * m) & mod64
                rows += 1
            del mem[dst]
            try: mem[dst]
            except KeyError: pass
            else: raise AssertionError("missing H_D row was accepted")

sub_doc = json.loads((root / "submission.json").read_text())
sub_sc = sub_doc["claims"][0]["score"]
assert f"{sub_sc['numerator']}/{sub_sc['denominator']}" == certificate["exact_claim_rational"]

print(json.dumps(dict(all_checks_pass=True, score=certificate["exact_claim_decimal"],
                      exact_rational=certificate["exact_claim_rational"],
                      certificate_checks=len(cert.FAILED), numeric_checks=numeric["all_checks_pass"],
                      math_checks=math["all_checks_pass"], table_checks=table["ok"], archive_checks=archive["all_checks_pass"],
                      assembled_bytes=count_report["total_bytes"],
                      sq_delta_rows=rows, leaf_decoder_vectors=leaf_decoder_vectors, separate_m0_pair=True, missing_row_control=True,
                      scope="Initial finite screen only; full archived experiment.py is separately selectable via mode='full'. Statistical chain-partition argument and custom fabric are analytical assumptions, not empirically certified.",
                      seconds=round(time.monotonic() - started, 3)), sort_keys=True))
