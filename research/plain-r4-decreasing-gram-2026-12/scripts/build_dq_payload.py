#!/usr/bin/env python3
"""build_dq_payload.py -- build the in-package r4 payload z15_dq_cohort.b85 from the standalone
(stdlib-only, no package code) decreasing-law cohort runs of dq_cohort.py.

Shipped (compact; the 1 MiB package cap and the 32-file intake cap bind):
  law / b0 / qband / mesh / shape   the decreasing law and its production-shape ratios
  cohorts[].sides[side]             [n_slots, sum_m, sum_mu_model, nonempty_slots, sum(1 - e^-mu)]
  fb_structure                      [n_rel, n_no_fb_ideal_f, n_no_fb_ideal_g, n_no_fb_ideal_both, n_fb_ideals]
  sample                            K full slot rows [side, q, s, t, n_surv, m, mu_model] (ideal-checked in-package)
  live                              one cohort row with m >= 1: the slot re-scanned bit-exactly in-package

Usage: python3 -B build_dq_payload.py <out.b85> <live_record.json> <dqA.json> [<dqB.json> ...]

The live record is one full slot record from dq_cohort.scan_slot at a SMALL cell count
(chosen so the in-package replay fits the hosted 20 s / 256 MiB budget); it is re-scanned
bit for bit by q15_exact_h5_diag.verify_q15_dq_cohort.
"""
import base64
import json
import lzma
import math
import sys


def fb_counts(rel):
    return rel["n_fb_f"], rel["n_fb_g"]


def main():
    out_path, live_path, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
    cohorts, allres, law, seed0 = [], [], None, None
    for p in paths:
        d = json.load(open(p))
        law = law or d["cfg"]
        assert d["cfg"] == law and d["protocol"] == "dq_cohort_v1" and d["tower"] == [-5, 7207, 601, 72, 24]
        assert d["qband"] == [1 << 29, 1 << 30]
        rs = d["results"]
        allres += rs
        sides = {}
        for sd in ("f", "g"):
            sel = [r for r in rs if r["side"] == sd]
            S = sum(r["m"] for r in sel)
            M = sum(r["mu_model"] for r in sel)
            p1 = sum(1.0 - math.exp(-r["mu_model"]) for r in sel)
            ne = sum(1 for r in sel if r["m"] >= 1)
            sides[sd] = [len(sel), S, round(M, 6), ne, round(p1, 4)]
        cohorts.append(dict(cells_log2=d["cells_log2"], seed=d["seed"], n_primes=d["n_primes"], n_slots=len(rs), sides=sides))
        print("%s: cells 2^%d slots %d  f %s  g %s" % (p.rsplit("/", 1)[-1], d["cells_log2"], len(rs), sides["f"], sides["g"]))
    lb, nA, n, kA, kB = law
    b0 = 29
    assert nA < b0 and n < b0 and kB == 1
    rels = [x for r in allres for x in r["rels"]]
    nff = sum(1 for x in rels if x["n_fb_f"] == 0)
    nfg = sum(1 for x in rels if x["n_fb_g"] == 0)
    nfb = sum(1 for x in rels if x["n_fb_f"] == 0 and x["n_fb_g"] == 0)
    nfbi = sum(x["n_fb_f"] + x["n_fb_g"] for x in rels)
    print("relations %d; no FB ideal on f %d, on g %d, on both %d; FB ideals total %d" % (len(rels), nff, nfg, nfb, nfbi))
    # live anchor: a full record scanned separately at a small cell count (see make_live_anchor.py)
    live_r = json.load(open(live_path))
    assert live_r["m"] >= 1 and live_r["cfg"] == list(law)
    # sample: every slot with m >= 1 (up to 24) + seeded random m = 0 slots up to 40 rows total;
    # the live slot is always included so the in-package verifier can find its sample row.
    import random
    rng = random.Random(20261241)
    pos = [r for r in allres if r["m"] >= 1]
    pos.sort(key=lambda r: (r["q"], r["s"], r["t"]))
    zero = [r for r in allres if r["m"] == 0]
    rng.shuffle(zero)
    keep = [r for r in pos[:24]]
    sample = keep + [live_r]
    sample = sample[:24] + zero[: max(0, 40 - min(24, len(sample)))]
    rows = [[0 if r["side"] == "g" else 1, r["q"], r["s"], r["t"], r["n_surv"], r["m"], round(r["mu_model"], 6)] for r in sample]
    lrow = [0 if live_r["side"] == "g" else 1, live_r["q"], live_r["s"], live_r["t"], live_r["n_surv"], live_r["m"], round(live_r["mu_model"], 6)]
    if lrow not in rows:
        rows = [lrow] + rows[:-1]
    shape = dict(LX_over_b0=round(lb / b0, 4), n_over_b0=round(n / b0, 4), nA_over_n=round(nA / n, 4), nA_over_LX=round(nA / lb, 4), n_over_LX=round(n / lb, 4),
                 S_over_b0={str(c["cells_log2"]): round(c["cells_log2"] / b0, 4) for c in cohorts},
                 plan16_range=dict(LX_over_b0=[0.2676, 1.0], n_over_b0=[0.6154, 1.0], nA_over_n=[0.6653, 0.9995], nA_over_LX=[1.1668, 2.1172], n_over_LX=[1.0989, 2.6374], S_over_b0=[0.3699, 1.2347], u_special=[9.39, 19.63]))
    out = dict(protocol="z15_dq_cohort_v1", tower=[-5, 7207, 601, 72, 24], law=list(law), mesh=384, b0=b0, qband=[1 << 29, 1 << 30], shape=shape,
               cohorts=cohorts, fb_structure=[len(rels), nff, nfg, nfb, nfbi], sample=rows,
               live=dict(slot=[0 if live_r["side"] == "g" else 1, live_r["q"], live_r["s"], live_r["t"]], cells_log2=live_r["cells_log2"],
                         rec=dict({k: live_r[k] for k in ("n_raw", "n_sector", "n_prim", "n_fvor", "n_surv", "n_coprime", "m", "mu_model")}, digest=live_r["surv_digest"]),
                         rels=[[x["a"], x["b"], x["nf"], x["ng"], x["lp_f"], x["lp_g"], x["S_f"], x["S_g"]] for x in live_r["rels"]]))
    raw = json.dumps(out, separators=(",", ":")).encode()
    comp = lzma.compress(raw, preset=9 | lzma.PRESET_EXTREME)
    b85 = base64.b85encode(comp)
    lines = [b85[i:i + 120].decode() for i in range(0, len(b85), 120)]
    open(out_path, "w").write("\n".join(lines) + "\n")
    print("payload: raw %d B, lzma %d B, b85 %d B; sample %d rows; live slot side %s q %d m %d" % (len(raw), len(comp), len(b85) + len(lines), len(rows), live_r["side"], live_r["q"], live_r["m"]))


if __name__ == "__main__":
    main()
