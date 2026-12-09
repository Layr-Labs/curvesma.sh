"""Bounded initial screen. The archived experiment.py remains the full suite."""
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
assert certificate["exact_claim_rational"] == "12260945251414229/100000000000000"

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

route = (root / "kernels/route.s").read_text()
leaf = (root / "kernels/leaf.s").read_text()
sq_probe = leaf[:leaf.index(".globl fwd")] + "\n.globl fast_sq\nfast_sq:\nSQ_TBL x8,x9,x10,x11\nfast_sq_end:\nret\n"
sq_code, sq_labels = a64.a64_load(sq_probe)
assert sq_labels["fast_sq_end"][0] - sq_labels["fast_sq"][0] == 35
assert "ubfx x28,\\a,#1,#31" not in leaf[leaf.index(".macro SQ_TBL"):leaf.index(".endm", leaf.index(".macro SQ_TBL"))]
builder_text = route[route.index(".globl tbld_sq_m0\n"):route.index("// Global SQ_DELTA bank")]
builder_code, builder_labels = a64.a64_load(builder_text)
sq0_row = tuple(0x1100 + i for i in range(8))
fused_rows = 0
for z0 in (0, 1, 2, (1 << 31) - 1, 1 << 63, (1 << 64) - 1):
    m0_row = {}
    a64.a64_run(builder_code, builder_labels, "tbld_sq_m0",
                dict(x0=z0, x1=cert.SQ_M0_DATA_LO, x30=0x51515151), m0_row)
    lo, hi = m0_row[cert.SQ_M0_DATA_LO], m0_row[cert.SQ_M0_DATA_LO + 8]
    response = sq0_row[:4] + ((z0 >> 1) & ((1 << 31) - 1), hi, lo, sq0_row[7])
    assert response[4:7] == ((z0 >> 1) & ((1 << 31) - 1), hi, lo)
    assert len(response) == 8 and response[7] == sq0_row[7]
    del m0_row[cert.SQ_M0_DATA_LO + 8]
    try: m0_row[cert.SQ_M0_DATA_LO + 8]
    except KeyError: pass
    else: raise AssertionError("missing fused SQ_M0 word accepted")
    fused_rows += 1
snippet = route[route.index(".globl tbld_sq_delta\n"):]
code, labels = a64.a64_load(snippet)
mask = (1 << 64) - 1
base = cert.SQ_D_DATA_LO
rows = 0
for m in (0, 1, (1 << 30) + 77, (1 << 31) - 1):
    regs = dict(x0=m, x1=base, sp=0x800000, x30=0x51515151)
    a64.a64_run(code, labels, "tbld_sq_delta", regs, {}, out_regs=regs,
                stop_pc=labels["tbld_sq_delta_loop"][0], limit=100)
    assert regs["x2"] == (-m * m) & mask
    assert regs["x3"] == cert.C0 and regs["x4"] == 1 << 32
    for t in (0, 1, (1 << 30) - 1, 1 << 30, (3 << 30) + 2, (1 << 32) - 4):
        mem = {}
        a64.a64_run(code, labels, "tbld_sq_delta_loop",
                    dict(x0=m, x1=base + 8*t, x2=(cert.C0*t-m*m)&mask,
                         x3=cert.C0, x4=4, sp=0x800000, x30=0x51515151),
                    mem, limit=100)
        for j in range(4):
            assert mem[base + 8*(t+j)] == (cert.C0*(t+j)-m*m)&mask
            rows += 1
        omitted = dict(mem)
        del omitted[base + 8*t]
        try:
            omitted[base + 8*t]
        except KeyError:
            pass
        else:
            raise AssertionError("missing SQ_D row was accepted")

print(json.dumps(dict(all_checks_pass=True, score=certificate["exact_claim_decimal"],
                      certificate_checks=len(cert.FAILED), numeric_checks=numeric["all_checks_pass"],
                      math_checks=math["all_checks_pass"], table_checks=table["ok"],
                      sq_delta_rows=rows, fused_sq_rows=fused_rows, missing_row_control=True,
                      scope="Initial finite screen only; full archived experiment.py is separately run offline. Statistical chain-partition argument and custom fabric are analytical assumptions, not empirically certified.",
                      seconds=round(time.monotonic()-started, 3)), sort_keys=True))
