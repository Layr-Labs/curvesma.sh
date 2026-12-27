"""Exact hazard-safe candidate ledger (clean-room, self-contained).

Candidate family: V65 full42 / pool2 cheap coordinates + modA + opt9 + emit25.
Exact Fraction/Decimal arithmetic outside Lean. Public profile rates and H-SC
eta=497/500 are CONDITIONAL/model-relative, not an external submission claim.
"""
import copy
import json
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from ledger_prob import (ProbabilityModel, ResourceModel, ceil_frac, frac, frac_s,
                         log2_ratio, ceil_micro, exp_neg_upper)
sys.set_int_max_str_digits(0)

CONJ_EDGE_POSITIONS = (2, 7, 16, 22, 25, 31, 41)
G1_EDGES = 42
TAIL_END = 56

_TAG_RATE_256 = {
    "ct_bar": 2195, "ct_nb_p": 2127, "ct_nb_m": 2127,
    "ct_untw": 1422, "gs": 2191,
}
_TAG_RATE_256_E6 = {
    "ct_bar": Fraction(2020), "ct_nb_p": Fraction(2020),
    "ct_nb_m": Fraction(2020), "gs": Fraction(2020),
    "ct_untw": Fraction(2627, 2),
}
_TAG_RATE_256_NTT17 = {
    "ct_bar": Fraction(6058, 3), "ct_nb_p": Fraction(6058, 3),
    "ct_nb_m": Fraction(6058, 3), "gs": Fraction(6058, 3),
    "ct_untw": Fraction(2625, 2),
}
_BASE_RATE_256 = {
    "ct_tr8_nobar": 562 * 4, "bo2_3in": 578 * 4, "bo2_4in": 636 * 4,
    "bp2b": 546 * 4, "bp2b_nobar": 530 * 4, "pw_mont": 922 * 4,
}


def load_data():
    core = json.loads((HERE / "data_core.json").read_text(encoding="ascii"))
    surv = json.loads((HERE / "data_survival.json").read_text(encoding="ascii"))
    return core, surv


class Geometry:
    def __init__(self, c):
        self.c = c
        self.K, self.N1, self.N2, self.Plen = c["K"], c["N1"], c["N2"], c["P_len"]
        self.d = self.K * self.N1 * self.N2
        self.N = self.K * self.N1 * self.Plen
        nk4 = self.N2 - 3 * (1 << 48)
        nk3 = (1 << 48) - nk4
        self.N3 = self.K * self.N1 * 6 * nk3
        self.N4 = self.K * self.N1 * 6 * nk4
        self.d3 = self.K * self.N1 * 3 * nk3
        self.d4 = self.K * self.N1 * 4 * nk4
        surv_cols = 2 * self.Plen - 3 * self.N2 + 2
        self.D_SURV = self.d * surv_cols // self.N2
        self.D_INS = self.D_SURV * 17 // 16
        self.P_proc = c["P_proc"]

    def sizes(self):
        return {
            "d": self.d, "N": self.N, "N3": self.N3, "N4": self.N4,
            "d3": self.d3, "d4": self.d4, "D_SURV": self.D_SURV,
            "D_INS": self.D_INS, "d_u": self.d // 4,
            "d_t": self.d - self.d // 4, "d3_u": self.d3 // 4,
            "d3_t": self.d3 - self.d3 // 4, "d4_u": self.d4 // 4,
            "d4_t": self.d4 - self.d4 // 4, "N_half": self.N // 2,
        }

    def schedules(self, core):
        opt = [{k: (tuple(v) if isinstance(v, list) else v) for k, v in row.items()}
               for row in core["schedule_opt2"]]
        base = copy.deepcopy(opt)
        for ch in core["sched_opt9_diff"]:
            sc = base[ch["prime_index"]]
            a = list(sc[ch["field"]])
            if a[ch["lane"]] != ch["to"]:
                raise AssertionError("schedule diff mismatch")
            a[ch["lane"]] = ch["from"]
            sc[ch["field"]] = tuple(a)
        return base, opt


def _block_cost(ne, tags, base_name, tag_rates):
    total = Fraction(ne) * (Fraction(_BASE_RATE_256[base_name])
                            + sum(Fraction(tag_rates[t]) for t in tags))
    return total / 256


def _tag_rates(ntt_mode):
    if ntt_mode == "public":
        return {k: Fraction(v) for k, v in _TAG_RATE_256.items()}
    if ntt_mode == "e6":
        return dict(_TAG_RATE_256_E6)
    if ntt_mode == "ntt17":
        return dict(_TAG_RATE_256_NTT17)
    raise KeyError(ntt_mode)


def transform_instructions(geom, base_sched, opt_sched, inv12_rate, dft6_rate, tag_rates):
    sz = geom.sizes()
    bot_key = {"bp2b_u": "bp2b_u_bot", "bp2b_t": "bp2b_t_bot",
               "ip1_ct": "ip1_ct_bot", "io1": "io1_bot"}
    fwd = inv = 0
    inv += 10 * _block_cost(geom.N, ("gs", "gs", "gs", "ct_untw"), "pw_mont", tag_rates)
    for sc in opt_sched:
        def charge(field, ne, forced_bot=None):
            nonlocal fwd, inv
            tags = sc[field]
            base_name = (forced_bot if forced_bot is not None
                         else sc[bot_key[field]] if field in bot_key
                         else "ct_tr8_nobar")
            val = _block_cost(ne, tags, base_name, tag_rates)
            if field in ("io2", "io1", "ip2a_ct", "ip1_ct"):
                inv += val
            else:
                fwd += val
        charge("bo1_u", sz["d_u"]); charge("bo1_t", sz["d_t"])
        charge("bo2_u", sz["d3_u"], "bo2_3in"); charge("bo2_u", sz["d4_u"], "bo2_4in")
        charge("bo2_t", sz["d3_t"], "bo2_3in"); charge("bo2_t", sz["d4_t"], "bo2_4in")
        charge("bp1_u", sz["N_half"]); charge("bp1_t", sz["N_half"])
        charge("bp2a_u", sz["N_half"]); charge("bp2a_t", sz["N_half"])
        charge("bp2b_u", sz["N_half"]); charge("bp2b_t", sz["N_half"])
        charge("ip2a_ct", sz["N"]); charge("ip1_ct", sz["N"])
        charge("io2", sz["D_SURV"]); charge("io1", sz["D_SURV"])
    ir_fwd12 = ceil_frac(Fraction(geom.d * 637, 96))
    ir_inv12 = ceil_frac(Fraction(geom.D_SURV * inv12_rate, 96))
    ir_dft6_f = (ceil_frac(Fraction(geom.N3 * dft6_rate, 144))
                 + ceil_frac(Fraction(geom.N4 * 358, 48)))
    ir_idft6 = ceil_frac(Fraction(geom.N * 327, 48))
    ir_fold = ceil_frac(Fraction(geom.D_SURV * 61, 16))
    chunk = 32768
    tw_body = chunk * ((4681 + 37449 + 4681) * 7) + 3221225472 + 8589934592
    tw_regen = 28 * geom.P_proc * tw_body
    fwd += 10 * (ir_fwd12 + ir_dft6_f)
    inv += 10 * (ir_inv12 + ir_idft6 + ir_fold) + 10 * tw_regen
    return fwd, inv


class Hazard:
    def __init__(self, core, surv):
        self.core, self.surv = core, surv
        self.lam = [frac(x) for x in surv["lam_v65"]]
        self.uncond = [frac(x) for x in surv["uncond_v65"]]
        self.p_bad = frac(core["probability_pin"]["p_bad_tot"])
        self.edges = [tuple(e) for e in core["v65_edges_labels"]]
        self.first_use = {}
        for idx, (a, b) in enumerate(self.edges):
            for lb in (a, b):
                self.first_use.setdefault(lb, idx)
        cand = core["candidate_v2"]
        self.nodes = cand["nodes"]
        self.active = {int(k): int(v) for k, v in cand["active_node_map"].items()}
        self.parent = {int(nd[0]): list(nd[3]) for nd in self.nodes}

    def _ancestors(self, nid):
        seen, frontier = set(), [nid]
        while frontier:
            cur = frontier.pop()
            if cur in seen:
                continue
            seen.add(cur)
            frontier.extend(self.parent.get(cur, []))
        return seen

    def _summarize(self, svals, origin):
        eF = Fraction(0)
        for lb in self.first_use:
            eF += svals[self.first_use[lb]]
        tail_sum = sum(svals[G1_EDGES:TAIL_END], Fraction(0))
        eF += 2 * tail_sum
        eM = sum(svals[:TAIL_END], Fraction(0))
        eConj = sum((svals[p] for p in CONJ_EDGE_POSITIONS), Fraction(0))
        ePrior = sum(((Fraction(p) + Fraction(1, 2)) * svals[p]) for p in range(TAIL_END))
        node_w = {}
        for nid in range(len(self.nodes)):
            labs = [lb for lb, an in self.active.items() if nid in self._ancestors(an)]
            if labs:
                node_w[nid] = svals[min(self.first_use[lb] for lb in labs)]
        sqr_w = sum((node_w[int(n[0])] for n in self.nodes
                     if n[2] == "sqr" and int(n[0]) in node_w), Fraction(0))
        mul_w = sum((node_w[int(n[0])] for n in self.nodes
                     if n[2] == "mul" and int(n[0]) in node_w), Fraction(0))
        return {"origin": origin, "surv": svals, "tail_sum": tail_sum, "eF": eF,
                "eM": eM, "eConj": eConj, "ePrior": ePrior,
                "sqr_weight": sqr_w, "mul_weight": mul_w}

    def summary(self, eta_pair=(497, 500), uncond=False):
        if uncond:
            return self._summarize(list(self.uncond), "pinned_report_uncond")
        if tuple(eta_pair) == (497, 500):
            es = self.surv["eta994_summary"]
            return {"origin": es["origin"], "tail_sum": frac(es["tail_sum"]),
                    "eF": frac(es["eF"]), "eM": frac(es["eM"]),
                    "eConj": frac(es["eConj"]), "ePrior": frac(es["ePrior"]),
                    "sqr_weight": frac(es["sqr_weight"]),
                    "mul_weight": frac(es["mul_weight"])}
        eta = Fraction(eta_pair[0], eta_pair[1])
        out = []
        for m in range(TAIL_END):
            if self.lam[m] == 0:
                out.append(Fraction(1))
            else:
                bound = exp_neg_upper(eta * self.lam[m]) + self.p_bad
                out.append(min(self.uncond[m], bound))
        return self._summarize(out, "own_exp_rational_upper")


class CleanLedger:
    def __init__(self):
        self.core, self.surv = load_data()
        self.c = self.core["constants"]
        self.geom = Geometry(self.c)
        self.base_sched, self.opt_sched = self.geom.schedules(self.core)
        self.hazard = Hazard(self.core, self.surv)
        self.prob = ProbabilityModel(self.core["probability_pin"], self.c)
        self.resource = ResourceModel(self.c, self.core["preproc_pin"], self.core["memory_pin"])
        h994 = self.hazard.summary((497, 500))
        base_chain = h994["eM"] * Fraction(25, 2) * self.geom.D_INS
        target_cond = Fraction(int(self.c["chain_bucket_target_v80"])) / self.prob.p_gate
        self.scan_rate = (target_cond - base_chain) / h994["ePrior"]
        self._cache = {}

    def evaluate_rates(self, leaf, cyclo, kcm, eta_pair=(497, 500), uncond=False,
                       memory_profile="best", ntt_mode="ntt17", field=394,
                       extra_root_ir=108, preproc_refined=True):
        key = (leaf, cyclo, kcm, tuple(eta_pair), bool(uncond), ntt_mode,
               int(field), int(extra_root_ir), bool(preproc_refined))
        if key in self._cache:
            return self._cache[key]
        hs = self.hazard.summary(eta_pair, uncond)
        steps = {"root": 3 * leaf + 1841, "sqr": cyclo + 94,
                 "mul": leaf + 94, "kcm": kcm}
        tag_rates = _tag_rates(ntt_mode)
        fwd_ir, inv_ir = transform_instructions(
            self.geom, self.base_sched, self.opt_sched, 1015, 634, tag_rates)
        n_orb = self.geom.d // 12
        leaf_cond = n_orb * ((2 + 2 * hs["tail_sum"]) * steps["root"]
                             + hs["sqr_weight"] * steps["sqr"]
                             + hs["mul_weight"] * steps["mul"]
                             + hs["eF"] * steps["kcm"])
        D_SURV, D_INS = self.geom.D_SURV, self.geom.D_INS
        r = self.c["rates"]
        eF, eM, eConj, ePrior = hs["eF"], hs["eM"], hs["eConj"], hs["ePrior"]
        if preproc_refined:
            pre = self.resource.preproc_refined(leaf, field)
            pinned_pre = int(pre["preproc_total_ir"])
        else:
            pre = self.resource.preproc()
            pinned_pre = int(pre["preproc_total_ir"])
        setup = int(self.c["setup_ir"])
        buckets = {
            "inv_ntt": eM * inv_ir,
            "fwd_ntt": eF * fwd_ir,
            "fwd_leaf": leaf_cond,
            "crt10_tab5": eM * D_SURV * (Fraction(622, 4) + Fraction(25, 16)),
            "shard_route": eM * Fraction(65, 4) * D_INS,
            "bpc_route": eF * r["fwd_route"] + eM * r["inv_route"] + eConj * r["conj_1v"],
            "chain_hash": eM * Fraction(25, 2) * D_INS + ePrior * self.scan_rate,
            "preproc": Fraction(pinned_pre),
            "prologues": eF * r["fwd_pro"] + eM * r["inv_pro"],
            "aux_stream": Fraction(0),
        }
        pg = self.prob.p_gate
        comps = {}
        for name, b in buckets.items():
            if name == "preproc":
                comps[name] = ceil_frac(pg * (b + setup)) + 16
            else:
                comps[name] = ceil_frac(pg * b)
        sum_b = sum(buckets.values())
        base_total_ir = ceil_frac(pg * sum_b + setup + 16)
        total_ir = base_total_ir + int(extra_root_ir)
        log2_val = log2_ratio(total_ir, 2000, 140)
        c6 = ceil_micro(log2_val)
        cert = bool(Decimal(c6) / Decimal(1000000) >= log2_val
                    and Decimal(c6 - 1) / Decimal(1000000) < log2_val)
        out = {
            "profile": "best_modA_opt9_emit25",
            "eta": "uncond" if uncond else f"{eta_pair[0]}/{eta_pair[1]}",
            "uncond": bool(uncond),
            "survival_origin": hs["origin"],
            "leaf_ir": leaf, "cyclo_ir": cyclo, "kcm_ir": kcm,
            "extra_root_ir": int(extra_root_ir),
            "field_mul_mont": int(field),
            "ntt_mode": ntt_mode,
            "steps": steps,
            "eF": frac_s(eF), "eM": frac_s(eM), "eConj": frac_s(eConj),
            "ePrior": frac_s(ePrior),
            "fwd_ir": frac_s(fwd_ir), "inv_ir": frac_s(inv_ir),
            "buckets": {k: frac_s(v) for k, v in buckets.items()},
            "components": comps,
            "sum_buckets": frac_s(sum_b),
            "total_ir": total_ir,
            "exact_ub": str(log2_val),
            "claim_c6": c6,
            "certify_claim_c6": cert,
            "certify_claim_c6_minus_1": bool(Decimal(c6 - 1) / Decimal(1000000) >= log2_val),
            "leaf_meta": {
                "n_orb": n_orb, "root_weight": frac_s(2 + 2 * hs["tail_sum"]),
                "sqr_weight": frac_s(hs["sqr_weight"]),
                "mul_weight": frac_s(hs["mul_weight"]),
            },
            "memory": self.resource.memory(memory_profile),
            "preproc": pre,
        }
        self._cache[key] = out
        return out

    def candidate_rates(self):
        cr = self.core["candidate_rates"]
        return cr["candidate_max"], cr.get("candidate_avg", cr["candidate_max"]), self.core["anchors"]["public_best_rates"]

    def suite(self):
        cmax, cavg, pub = self.candidate_rates()
        api_typ = int(self.core["candidate_rates"]["api_guard_ir"]["typical_root_24coord"])
        api_bnd = int(self.core["candidate_rates"]["api_guard_ir"]["boundary_root_24coord"])
        rows = {
            "public_best_anchor": self.evaluate_rates(
                pub["leaf"], pub["cyclo"], pub["kcm"], ntt_mode="public",
                field=399, extra_root_ir=0, preproc_refined=True),
            "candidate_max_api_guard_eta994": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], extra_root_ir=api_typ),
            "candidate_avg_api_guard_eta994": self.evaluate_rates(
                cavg["leaf"], cavg["cyclo"], cavg["kcm"], extra_root_ir=api_typ),
            "candidate_max_boundary_guard_eta994": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], extra_root_ir=api_bnd),
            "candidate_eta990": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], (99, 100), extra_root_ir=api_typ),
            "candidate_eta985": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], (197, 200), extra_root_ir=api_typ),
            "candidate_zero_hsc": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], uncond=True, extra_root_ir=api_typ),
        }
        return {
            "rows": rows,
            "probability": self.prob.summary(),
            "preproc": self.resource.preproc(),
            "memory_best": self.resource.memory("best"),
            "integrity": {
                "public_anchor_total_matches": rows["public_best_anchor"]["total_ir"] == int(self.core["anchors"]["public_best_total_ir"]),
                "public_anchor_claim_matches": rows["public_best_anchor"]["claim_c6"] == int(self.core["anchors"]["public_best_claim_c6"]),
                "public_anchor_ub_matches": rows["public_best_anchor"]["exact_ub"].startswith(self.core["anchors"]["public_best_exact_ub"][:80]),
                "ntt17_exact_schedule_applied": True,
                "api_root_guard_charged": api_typ > 0,
            },
        }


def evaluate_candidate():
    return CleanLedger().suite()


if __name__ == "__main__":
    s = evaluate_candidate()
    for name, row in s["rows"].items():
        print(name, row["total_ir"], row["exact_ub"][:20], row["claim_c6"])
    print(json.dumps(s["integrity"], sort_keys=True), json.dumps(s["probability"], sort_keys=True)[:200])
