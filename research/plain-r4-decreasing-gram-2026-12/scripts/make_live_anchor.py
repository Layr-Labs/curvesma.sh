#!/usr/bin/env python3
"""make_live_anchor.py -- scan ONE decreasing-law slot at several cell counts with the
standalone harness (dq_cohort.scan_slot) to pick a SMALL bit-exact replay anchor that the
in-package verifier can re-derive inside the hosted 20 s / 256 MiB budget.

Usage: python3 -B make_live_anchor.py <dqA.json> <out.json> [cells ...]
"""
import json
import random
import sys
import time

sys.path.insert(0, ".")
import dq_cohort as D
import ge_cohort as G

d = json.load(open(sys.argv[1]))
out_path = sys.argv[2]
cells_list = [float(x) for x in sys.argv[3:]] or [9.0, 10.0, 11.0, 12.0]
cfg = tuple(d["cfg"])
lb, nA, nB, kA, kB = cfg
D._KERN = D.Kernel(lb, nA, nB, kA, kB)
D._ROOTS = D.fb_root_table(lb, d["seed"] + 2)
# the densest slots by survivor count at the cohort cell count
rs = sorted(d["results"], key=lambda r: -r["n_surv"])
picks = []
seen = set()
for r in rs:
    if r["side"] in seen and len(seen) < 2 and len(picks) >= 1:
        continue
    picks.append(r)
    seen.add(r["side"])
    if len(picks) >= 6:
        break
res = []
for r in picks:
    for cl in cells_list:
        t0 = time.time()
        try:
            o = D.scan_slot((r["side"], r["q"], r["s"], r["t"], cfg, cl, d["seed"]))
        except Exception as e:  # noqa: BLE001
            print("FAIL", r["side"], r["q"], cl, repr(e), flush=True)
            continue
        print("side %s q %d cells 2^%g -> n_surv %d m %d mu %.6g  (%.2fs)" % (r["side"], r["q"], cl, o["n_surv"], o["m"], o["mu_model"], time.time() - t0), flush=True)
        res.append(o)
        if o["m"] >= 1:
            break
    if any(x["m"] >= 1 for x in res):
        break
json.dump(dict(cfg=list(cfg), picks=[dict(side=x["side"], q=x["q"], s=x["s"], t=x["t"], cells_log2=x["cells_log2"], n_surv=x["n_surv"], m=x["m"], mu_model=x["mu_model"], digest=x["surv_digest"]) for x in res]), open(out_path, "w"), indent=1)
