#!/usr/bin/env python3
"""dq_analyze.py -- analysis of the standalone decreasing-law cohort runs (dq_cohort.py outputs).

Per cohort and side: observed usable relations vs the INDEPENDENT per-slot model yield (the
package's ss_lower2_tau product over each slot's O_H-coprime survivors), with exact Poisson
statistics (the counts of independent slots are Poisson with the slot's model mean under H0
"the model is exact", so the total is Poisson(sum of the model means)):
  * ratio S/M with the exact central 95% confidence limits (Clopper-Pearson / gamma quantiles),
  * the one-sided p-value of the event "observed <= model" (small = the model over-estimates),
  * non-empty slots observed vs expected sum(1 - e^-mu).
Also: production-shape ratios, the FB-ideal structure of the usable relations (which relations
are immune to a factor-base cut), and negatives.

Usage: python3 -B dq_analyze.py <out.md> <out.json> <dqA.json> [<dqB.json> ...]
"""
import json
import math
import sys

import poisson_stats as PS


def stats(sel):
    n = len(sel)
    S = sum(r["m"] for r in sel)
    M = sum(r["mu_model"] for r in sel)
    p1 = sum(1.0 - math.exp(-r["mu_model"]) for r in sel)
    ne = sum(1 for r in sel if r["m"] >= 1)
    ci = PS.ci_ratio(S, M) if M > 0 else None
    mus = sorted(r["mu_model"] for r in sel)
    dec = [round(mus[min(n - 1, int(n * f / 10))], 5) for f in range(10)] if n else []
    # independent per-slot yield LOWER bound: the CI-lower factor on the pooled ratio,
    # applied to each slot's model mean.  All slots have mu_model > 0, so the bound is > 0.
    lb_factor = ci[0] if ci else 0.0
    ylb = sorted(r["mu_model"] * lb_factor for r in sel)
    # non-empty slots: Poisson-binomial with p_s = 1-e^-mu_s; report the Poisson-limit p-value
    # (all p_s are < 0.03 here) and the normal z against sqrt(sum p(1-p)).
    pne = PS.cdf(ne, p1) if p1 > 0 else 1.0
    var_ne = sum(p * (1.0 - p) for p in (1.0 - math.exp(-r["mu_model"]) for r in sel))
    z_ne = (ne - p1) / math.sqrt(var_ne) if var_ne > 0 else 0.0
    lb_emp = PS.empty_fraction_yield_lb(n, n - ne)
    return dict(n_slots=n, sum_m=S, sum_mu_model=M, obs_over_model=round(S / M, 4) if M > 0 else None,
                ratio_ci95=[round(ci[0], 4), round(ci[1], 4)] if ci else None,
                p_obs_le_model=round(PS.p_le(S, M), 4) if M > 0 else 1.0,
                nonempty_slots=ne, expected_nonempty_slots=round(p1, 4),
                p_nonempty_le=round(pne, 4), z_nonempty=round(z_ne, 3),
                empty_yield_lb=round(lb_emp, 6) if lb_emp is not None else None,
                empty_yield_lb_over_model=round(lb_emp / (M / n), 4) if (M > 0 and n > 0 and lb_emp is not None) else None,
                yield_lb_factor=round(lb_factor, 4),
                per_slot_yield_lb=[round(ylb[0], 6), round(ylb[len(ylb) // 2], 6), round(ylb[-1], 6)] if ylb else [],
                max_slot_m=max((r["m"] for r in sel), default=0), mu_deciles=dec,
                n_surv_total=sum(r["n_surv"] for r in sel), n_coprime_total=sum(r["n_coprime"] for r in sel))


def main():
    md, js, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
    L = ["# Decreasing-descent (PLAN16-rule) Gram-ellipsoid cohorts: observed vs independent per-slot model yield", ""]
    rows_all, cohorts = [], []
    law = None
    for p in paths:
        d = json.load(open(p))
        law = d["cfg"]
        rs = d["results"]
        rows_all += rs
        cohorts.append((p.rsplit("/", 1)[-1], d, rs))
    lb, nA, n, kA, kB = law
    b0 = 29
    L += ["Law `[lb, nA, n, kA, kB] = %s` at `q in [2^29, 2^30)` (`b0 = 29`): FB primes `<= 2^%d` free, `<= %d` primes in `(2^%d, 2^%d]`, `<= %d` prime in `(2^%d, 2^%d]`; every child prime `< 2^%d < 2^%d <= q` (PLAN16 decreasing rule `nA < b0`, `n < b0`)." % (law, lb, kA, lb, nA, kB, nA, n, n, b0),
          "",
          "Production-shape ratios of the miniature (PLAN16 ranges computed from the shipped `_PLAN` table in brackets): `LX/b0 = %.3f` [0.268..1.000], `n/b0 = %.3f` [0.615..1.000], `nA/n = %.3f` [0.665..0.999], `nA/LX = %.3f` [1.167..2.117], `n/LX = %.3f` [1.099..2.637], `(kA, kB) = (%d, %d)` (the most common PLAN16 pair, 29 of 76 bin-side entries); `S/b0 = log2(C_R)/29` per cohort below [0.370..1.235]." % (lb / b0, n / b0, nA / n, nA / lb, n / lb, kA, kB),
          "NOT reproduced: the absolute rarity.  The special-side smoothness ratio `u = (N_special/q)/LX` of the miniature is about 8 on the f side (dq_norms.py, enumerated slots) against [9.39..19.63] (median 11.33) in PLAN16, so a miniature cell is vastly more likely to be a relation than a production cell (PLAN16 draws its `mu` from 2^84..2^96 cells at per-cell probabilities 2^-72..2^-84)."]
    pooled = {}
    for name, d, rs in cohorts:
        L += ["## Cohort `%s` (C_R = 2^%d, seed %d, %d primes, %d slots, wall %s s)" % (name, d["cells_log2"], d["seed"], d["n_primes"], len(rs), d["wall_s"]), "",
              "`yield_lb` is the independent per-slot lower bound: the exact 95% lower confidence factor on the pooled observed/model ratio, times the slot's model mean (min / median / max over the side).",
              "",
              "| side | slots | surv (coprime) | observed S | model M | S/M | 95% CL of S/M | P(X <= S) | nonempty obs / exp (P) | yield_lb min/med/max | max slot m |", "|---|---:|---:|---:|---:|---:|---|---:|---|---|---:|"]
        for sd in ("f", "g", "pooled"):
            sel = rs if sd == "pooled" else [r for r in rs if r["side"] == sd]
            st = stats(sel)
            if sd == "pooled":
                stc = st
            else:
                pooled.setdefault((d["cells_log2"], sd), []).append(sel)
            ci = st["ratio_ci95"]
            yl = st["per_slot_yield_lb"]
            L.append("| %s | %d | %d (%d) | %d | %.4f | %s | [%s, %s] | %s | %d / %.2f (%s) | %s | %d |" % (sd, st["n_slots"], st["n_surv_total"], st["n_coprime_total"], st["sum_m"], st["sum_mu_model"], st["obs_over_model"], ci[0] if ci else "-", ci[1] if ci else "-", st["p_obs_le_model"], st["nonempty_slots"], st["expected_nonempty_slots"], st["p_nonempty_le"], "%s/%s/%s" % tuple(yl) if yl else "-", st["max_slot_m"]))
        mus = [r["mu_model"] for r in rs if r["side"] == "f"]
        mug = [r["mu_model"] for r in rs if r["side"] == "g"]
        L += ["", "Per-slot model yield deciles: f side %s; g side %s." % ([round(x, 5) for x in sorted(mus)[:: max(1, len(mus) // 10)][:10]], [round(x, 5) for x in sorted(mug)[:: max(1, len(mug) // 10)][:10]]), ""]
    L += ["## Pooled over cohorts", "", "| C_R | side | slots | observed S | model M | S/M | 95% CL | P(X <= S) |", "|---|---|---:|---:|---:|---:|---|---:|"]
    for (cl, sd), groups in sorted(pooled.items()):
        sel = [r for g in groups for r in g]
        st = stats(sel)
        ci = st["ratio_ci95"]
        L.append("| 2^%d | %s | %d | %d | %.4f | %s | [%s, %s] | %s |" % (cl, sd, st["n_slots"], st["sum_m"], st["sum_mu_model"], st["obs_over_model"], ci[0] if ci else "-", ci[1] if ci else "-", st["p_obs_le_model"]))
    allf = [r for r in rows_all if r["side"] == "f"]
    allg = [r for r in rows_all if r["side"] == "g"]
    L += ["", "All cohorts pooled: f side %s; g side %s." % (json.dumps({k: v for k, v in stats(allf).items() if k not in ("mu_deciles",)}), json.dumps({k: v for k, v in stats(allg).items() if k not in ("mu_deciles",)})), ""]
    allp = stats(rows_all)
    L += ["Distribution-free pooled lower bound (empty-slot fraction, exact Clopper-Pearson one-sided 95%%): %d slots, %d empty; `lambda_lb = -ln(q_up) = %s` per slot against the model mean %s (ratio %s).  This bound does not assume the counts are Poisson; for a Poisson slot `P(empty) = e^-lambda`." % (allp["n_slots"], allp["n_slots"] - allp["nonempty_slots"], allp["empty_yield_lb"], round(allp["sum_mu_model"] / allp["n_slots"], 6), allp["empty_yield_lb_over_model"]), ""]
    rels = [x for r in rows_all for x in r["rels"]]
    nf = [x["n_fb_f"] for x in rels]
    ng = [x["n_fb_g"] for x in rels]
    L += ["## FB-ideal structure of the %d usable relations (factor-base conditioning)" % len(rels), "",
          "A relation is F-sensitive on a side iff it hits at least one degree-1 FB ideal (norm `<= 2^%d`) on that side. Observed: no FB ideal on the f side %d (%.1f%%), on the g side %d (%.1f%%), on neither side %d (%.1f%%); mean FB ideals per relation f %.2f, g %.2f." % (lb, sum(1 for v in nf if v == 0), 100.0 * sum(1 for v in nf if v == 0) / max(1, len(rels)), sum(1 for v in ng if v == 0), 100.0 * sum(1 for v in ng if v == 0) / max(1, len(rels)), sum(1 for a, b in zip(nf, ng) if a == 0 and b == 0), 100.0 * sum(1 for a, b in zip(nf, ng) if a == 0 and b == 0) / max(1, len(rels)), sum(nf) / max(1, len(rels)), sum(ng) / max(1, len(rels))),
          "", "Under a uniform per-ideal missing rate m on both sides: exact survival E[(1-m)^(n_f+n_g)] vs the linear union bound E[max(0, 1 - m (n_f+n_g))] used by the ledger (`lin_keep`):", "",
          "| m | exact survival | union-bound keep | ratio | immune share (survive any F) |", "|---|---:|---:|---:|---:|"]
    if rels:
        for m in (0.01, 0.05, 0.10, 0.20):
            ex = sum((1 - m) ** (a + b) for a, b in zip(nf, ng)) / len(rels)
            ub = sum(max(0.0, 1.0 - m * (a + b)) for a, b in zip(nf, ng)) / len(rels)
            L.append("| %.2f | %.4f | %.4f | %.3f | %.1f%% |" % (m, ex, ub, ub / ex if ex else float("nan"), 100.0 * sum(1 for a, b in zip(nf, ng) if a == 0 and b == 0) / len(rels)))
    kAused = [sum(1 for p in x["lp_f"] if p.bit_length() <= nA) + sum(1 for p in x["lp_g"] if p.bit_length() <= nA) for x in rels]
    L += ["", "A-band primes per relation (both sides): mean %.2f, max %d (law allows %d per side); B-band primes used: mean %.2f." % (sum(kAused) / max(1, len(rels)), max(kAused, default=0), kA, sum(1 for x in rels for p in x["lp_f"] + x["lp_g"] if p.bit_length() > nA) / max(1, len(rels))), ""]
    open(md, "w").write("\n".join(L) + "\n")
    json.dump(dict(law=law, b0=b0, cohorts=[dict(name=nm, cells_log2=d["cells_log2"], seed=d["seed"], n_primes=d["n_primes"], n_slots=len(rs), wall_s=d["wall_s"], f=stats([r for r in rs if r["side"] == "f"]), g=stats([r for r in rs if r["side"] == "g"]), pooled=stats(rs)) for nm, d, rs in cohorts],
                   all_f=stats(allf), all_g=stats(allg), n_rel=len(rels), fb=dict(no_f=sum(1 for v in nf if v == 0), no_g=sum(1 for v in ng if v == 0), no_both=sum(1 for a, b in zip(nf, ng) if a == 0 and b == 0), mean_f=sum(nf) / max(1, len(rels)), mean_g=sum(ng) / max(1, len(rels)))),
              open(js, "w"), indent=1)
    print("\n".join(L))


if __name__ == "__main__":
    main()
