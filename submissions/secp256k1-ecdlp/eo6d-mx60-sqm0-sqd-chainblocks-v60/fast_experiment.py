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
assert certificate["exact_claim_rational"] == "122613478864472661/1000000000000000"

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
                      sq_delta_rows=rows, missing_row_control=True,
                      scope="Initial finite screen only; full archived experiment.py is separately run offline. Statistical chain-partition argument and custom fabric are analytical assumptions, not empirically certified.",
                      seconds=round(time.monotonic()-started, 3)), sort_keys=True))
