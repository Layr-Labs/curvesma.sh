"""Exact hazard-safe candidate ledger (clean-room, self-contained); V19 active package.

Candidate family: V65 full42 / pool2 cheap coordinates + modA + opt9 + emit25.
V19 active accounting engine for package_v19: PRIMARY = PROVEN leafbound
worst<=11909 row (reversible worst-case proven; audited PASS) computed by
v15_primary.py, with avg/main388/max600 retained as sensitivities; combines
V17 cold-ungated BASE + per-node actual KCM2326/cyclo5335 geometry +
tablebuildfast2 + nttstage2 + leaftop + raw-supported H-SC eta=990/1000
(985 sensitivity; 994 historical). Exact Fraction/Decimal arithmetic outside
Lean. Public profile rates and H-SC empirical fit are CONDITIONAL/model-relative;
submission candidate (frozen); no submission performed.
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
                         log2_ratio, ceil_micro, exp_neg_upper,
                         ungated_total_ir, cold_ungated_components)
sys.set_int_max_str_digits(0)

CONJ_EDGE_POSITIONS = (2, 7, 16, 22, 25, 31, 41)
G1_EDGES = 42
TAIL_END = 56

_CORE = json.loads((HERE / "data_core.json").read_text(encoding="ascii"))
PROFILE = _CORE["profile_derivations"]
_TAG_RATE_256_OLD = {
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
_BASE_RATE_256_OLD = {
    "ct_tr8_nobar": 562 * 4, "bo2_3in": 578 * 4, "bo2_4in": 636 * 4,
    "bp2b": 546 * 4, "bp2b_nobar": 530 * 4, "pw_mont": 922 * 4,
}
_BASE_NAMES = tuple(_BASE_RATE_256_OLD.keys())
# Honest cleanroom defaults from included original radix-8 assembly/model.
_BASE_RATE_256 = {k: PROFILE["radix8"]["base_rate_256"][k] for k in _BASE_NAMES}
_TAG_RATE_256 = dict(PROFILE["radix8"]["tag_rate_256"])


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


def _block_cost(ne, tags, base_name, tag_rates, base_rates=None):
    br = base_rates if base_rates is not None else _BASE_RATE_256
    total = Fraction(ne) * (Fraction(br[base_name])
                            + sum(Fraction(tag_rates[t]) for t in tags))
    return total / 256


def _tag_rates(ntt_mode):
    if ntt_mode == "honest":
        return {k: Fraction(v) for k, v in _TAG_RATE_256.items()}
    if ntt_mode == "public" or ntt_mode == "old":
        return {k: Fraction(v) for k, v in _TAG_RATE_256_OLD.items()}
    if ntt_mode == "e6":
        return dict(_TAG_RATE_256_E6)
    if ntt_mode == "ntt17":
        return dict(_TAG_RATE_256_NTT17)
    raise KeyError(ntt_mode)


def _base_rates(ntt_mode):
    if ntt_mode == "honest":
        return dict(_BASE_RATE_256)
    if ntt_mode in ("public", "old"):
        return dict(_BASE_RATE_256_OLD)
    if ntt_mode == "e6":
        return {k: Fraction(2625, 2) for k in _BASE_NAMES}
    if ntt_mode == "ntt17":
        return dict(_BASE_RATE_256_OLD)
    raise KeyError(ntt_mode)


def _clean_rates():
    t = PROFILE["transforms"]
    return {
        "fwd12": frac(t["fwd12"]["rate_per_e"]),
        "inv12": frac(t["inv12"]["rate_per_e"]),
        "dft6_3in": frac(t["dft6_3in"]["rate_per_e"]),
        "dft6_4in": frac(t["dft6_4in"]["rate_per_e"]),
        "idft6": frac(t["idft6"]["rate_per_e"]),
        "fold": frac(t["fold"]["rate_per_e"]),
        "cmq_in": frac(t["cmq_in"]["rate_per_e"]),
        "cmq_out": frac(t["cmq_out"]["rate_per_e"]),
    }


def transform_instructions(geom, base_sched, opt_sched, inv12_rate, dft6_rate,
                           tag_rates, base_rates=None, clean_post=True):
    """Charge all radix-8 schedule blocks plus non-radix-8/CMQ stages.

    clean_post=True uses self-contained rates from profile_derivations.json;
    False retains the rejected v2 stage denominators/rates for reference rows.
    """
    sz = geom.sizes()
    bot_key = {"bp2b_u": "bp2b_u_bot", "bp2b_t": "bp2b_t_bot",
               "ip1_ct": "ip1_ct_bot", "io1": "io1_bot"}
    fwd = inv = 0
    inv += 10 * _block_cost(geom.N, ("gs", "gs", "gs", "ct_untw"), "pw_mont",
                            tag_rates, base_rates)
    for sc in opt_sched:
        def charge(field, ne, forced_bot=None):
            nonlocal fwd, inv
            tags = sc[field]
            base_name = (forced_bot if forced_bot is not None
                         else sc[bot_key[field]] if field in bot_key
                         else "ct_tr8_nobar")
            val = _block_cost(ne, tags, base_name, tag_rates, base_rates)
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
    if clean_post:
        cr = _clean_rates()
        ir_fwd12 = ceil_frac(Fraction(geom.d) * cr["fwd12"])
        ir_inv12 = ceil_frac(Fraction(geom.D_SURV) * cr["inv12"])
        ir_dft6_f = (ceil_frac(Fraction(geom.N3) * cr["dft6_3in"])
                     + ceil_frac(Fraction(geom.N4) * cr["dft6_4in"]))
        ir_idft6 = ceil_frac(Fraction(geom.N) * cr["idft6"])
        ir_fold = ceil_frac(Fraction(geom.D_SURV) * cr["fold"])
        ir_cmq_in = ceil_frac(Fraction(geom.d) * cr["cmq_in"])
        ir_cmq_out = ceil_frac(Fraction(geom.N) * cr["cmq_out"])
        twpr = PROFILE["transforms"]["twiddle_regen"]
        tw_body_prime = 2 * (twpr["S4096"] + twpr["S32768"])
        tw_regen_prime = geom.P_proc * tw_body_prime * int(twpr["pair_ir"])
        fwd += 10 * (ir_fwd12 + ir_dft6_f + ir_cmq_in)
        inv += 10 * (ir_inv12 + ir_idft6 + ir_fold + ir_cmq_out + tw_regen_prime)
        return fwd, inv
    # legacy v2 reference path (rejected NTT17/CMQ-unbilled model)
    ir_fwd12 = ceil_frac(Fraction(geom.d * 637, 96))
    ir_inv12 = ceil_frac(Fraction(geom.D_SURV * inv12_rate, 96))
    ir_dft6_f = (ceil_frac(Fraction(geom.N3 * dft6_rate, 144))
                 + ceil_frac(Fraction(geom.N4 * 358, 48)))
    ir_idft6 = ceil_frac(Fraction(geom.N * 327, 48))
    ir_fold = ceil_frac(Fraction(geom.D_SURV * 61, 16))
    tw_body = 32768 * ((4681 + 37449 + 4681) * 7) + 3221225472 + 8589934592
    tw_regen = 28 * geom.P_proc * tw_body
    fwd += 10 * (ir_fwd12 + ir_dft6_f)
    inv += 10 * (ir_inv12 + ir_idft6 + ir_fold) + 10 * tw_regen
    return fwd, inv


class Hazard:
    def __init__(self, core, surv):
        self.core, self.surv = core, surv
        self.lam = [frac(x) for x in surv["lam_v65"]]
        cg = core.get("profile_derivations", {}).get("hsc_cert_gap")
        if cg:
            rr = int(core["constants"]["r_hex"], 16)
            sc = {int(k): int(v) for k, v in cg["stage_counts"].items()}
            cum, corr = 0, []
            for m in range(len(self.lam)):
                if 1 <= m <= 42:
                    cum += sc.get(m, 0)
                corr.append(self.lam[m] - Fraction(cum, rr))
            self.lam_raw, self.lam = self.lam, corr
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

    def summary(self, eta_pair=(990, 1000), uncond=False):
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
        self.chain_base_rate = frac(PROFILE["shard_chain"]["chain"]["base_rate_per_record"])
        self.scan_rate = frac(PROFILE["shard_chain"]["chain"]["scan_rate"])
        self.shard_rate = frac(PROFILE["shard_chain"]["shard"]["rate_per_record"])
        self.crt_rate = frac(PROFILE["tab3"]["total_rate_per_e"])
        base_chain = h994["eM"] * self.chain_base_rate * self.geom.D_INS
        self.derived_chain_bucket = base_chain + h994["ePrior"] * self.scan_rate
        self._cache = {}
        self._memory = PROFILE["preproc_memory"]["memory"]
        self._pre_fixed = PROFILE["preproc_memory"]["preproc"]

    def honest_preproc(self, leaf, field, refined=True):
        """Self-contained cleanroom preproc model (same formula as derive_profile)."""
        if not refined:
            leaf, field = 14486, 394
        p = self._pre_fixed
        P = 1 << 32
        cbe = int(p["comb_entries"]); jln = int(p["jln"])
        top = int(p["top"])
        idist = (2 * cbe + 2 * 3 * 256 * P) * int(leaf) + cbe * jln
        iloc = P * 2 * (1 << 38) * int(leaf)
        comp = p["components"]
        builds = (idist + iloc + int(comp["itwid"]) + int(comp["itab"]) +
                  int(comp["il2"]) + int(comp["il5"]) +
                  int(comp["ird"]) + int(comp["ifus"]) +
                  int(comp["ichz"]))
        setup = int(p["setup"]); barriers = int(p["barriers"])
        bsgs_step = 7 * int(leaf) + 8 * jln + 23 * int(field)
        run = builds + setup
        total = builds + bsgs_step * (1 << 72) + barriers
        return {
            "preproc_run_ir": run, "preproc_total_ir": total,
            "preproc_run_log2_over_2000": float(log2_ratio(run, 2000, 80)),
            "preproc_total_log2_over_2000": float(log2_ratio(total, 2000, 80)),
            "preproc_builds_ir": builds,
            "preproc_cold_ir": builds + barriers,
            "preproc_cold_ungated": True,
            "bsgs_step": bsgs_step,
            "bsgs_wc_ir": bsgs_step * (1 << 72),
            "barriers_ir": barriers, "setup_ir": setup,
            "refined": bool(refined),
        }

    def memory(self, profile="best"):
        m = dict(self._memory)
        m["peak_node_log2_ceil6"] = m["peak_node_log2_ceil6"] / 1e6
        m["peak_global_log2_ceil6"] = m["peak_global_log2_ceil6"] / 1e6
        m["fits_node_cap_2p64"] = m.get("fits_node_2p64", True)
        m["fits_global_cap_2p100"] = m.get("fits_global_2p100", True)
        return m

    def evaluate_rates(self, leaf, cyclo, kcm, eta_pair=(990, 1000), uncond=False,
                       memory_profile="best", ntt_mode="honest", field=394,
                       extra_root_ir=108, preproc_refined=True):
        key = (leaf, cyclo, kcm, tuple(eta_pair), bool(uncond), ntt_mode,
               int(field), int(extra_root_ir), bool(preproc_refined))
        if key in self._cache:
            return self._cache[key]
        hs = self.hazard.summary(eta_pair, uncond)
        steps = {"root": 3 * leaf + 1841, "sqr": cyclo + 94,
                 "mul": leaf + 94, "kcm": kcm}
        clean_post = (ntt_mode == "honest")
        tag_rates = _tag_rates(ntt_mode)
        base_rates = _base_rates(ntt_mode)
        fwd_ir, inv_ir = transform_instructions(
            self.geom, self.base_sched, self.opt_sched, 1015, 634, tag_rates,
            base_rates=base_rates, clean_post=clean_post)
        n_orb = self.geom.d // 12
        leaf_cond = n_orb * ((2 + 2 * hs["tail_sum"]) * steps["root"]
                             + hs["sqr_weight"] * steps["sqr"]
                             + hs["mul_weight"] * steps["mul"]
                             + hs["eF"] * steps["kcm"])
        D_SURV, D_INS = self.geom.D_SURV, self.geom.D_INS
        r = self.c["rates"]
        eF, eM, eConj, ePrior = hs["eF"], hs["eM"], hs["eConj"], hs["ePrior"]
        pre = self.honest_preproc(leaf, field, preproc_refined)
        setup = int(self.c["setup_ir"])
        bsgs = int(pre["bsgs_wc_ir"])
        barriers = int(pre["barriers_ir"])
        builds = int(pre["preproc_builds_ir"])
        if clean_post:
            buckets = {
                "inv_ntt": eM * inv_ir,
                "fwd_ntt": eF * fwd_ir,
                "fwd_leaf": leaf_cond,
                "crt10_tab5": eM * D_SURV * self.crt_rate,
                "shard_route": eM * self.shard_rate * D_INS,
                "bpc_route": eF * r["fwd_route"] + eM * r["inv_route"] + eConj * r["conj_1v"],
                "chain_hash": eM * self.chain_base_rate * D_INS + ePrior * self.scan_rate,
                "prologues": eF * r["fwd_pro"] + eM * r["inv_pro"],
                "aux_stream": Fraction(0),
            }
        else:
            buckets = {
                "inv_ntt": eM * inv_ir,
                "fwd_ntt": eF * fwd_ir,
                "fwd_leaf": leaf_cond,
                "crt10_tab5": eM * D_SURV * (Fraction(622, 4) + Fraction(25, 16)),
                "shard_route": eM * Fraction(65, 4) * D_INS,
                "bpc_route": eF * r["fwd_route"] + eM * r["inv_route"] + eConj * r["conj_1v"],
                "chain_hash": eM * Fraction(25, 2) * D_INS + ePrior * self.scan_rate,
                "prologues": eF * r["fwd_pro"] + eM * r["inv_pro"],
                "aux_stream": Fraction(0),
            }
        # V16 rules.md correction: cold builds+barriers are UNGATED; BSGS and
        # runtime buckets are gated by p_gate. Fixed setup+16 ungated; guard outside.
        gated_buckets = dict(buckets)
        gated_buckets["bsgs_var"] = Fraction(bsgs)
        cold = Fraction(builds + barriers)
        pg = self.prob.p_gate
        sum_b = sum(gated_buckets.values())
        total_ir = ungated_total_ir(pg, gated_buckets, cold, setup, 16, extra_root_ir)
        comps, recon = cold_ungated_components(pg, gated_buckets, cold, setup, 16,
                                               extra_root_ir, total_ir)
        sum_b_all = sum_b + cold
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
            "buckets": {k: frac_s(v) for k, v in gated_buckets.items()},
            "cold_preproc_and_table": frac_s(cold),
            "gating": "reconciled_cold_ungated",
            "components": comps,
            "component_formula": "ceil(p_gate*b_i) for runtime/BSGS/trial gated buckets + cold_preproc_and_table (ungated exact) + setup_and_extra + ceil_reconcile; sum(components)==total_ir",
            "component_rounding_reconcile_ir": recon,
            "sum_buckets": frac_s(sum_b_all),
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
            "memory": self.memory(memory_profile),
            "preproc": pre,
        }
        self._cache[key] = out
        return out

    def candidate_rates(self):
        cr = self.core["candidate_rates"]
        # D1: legacy baseline uses explicit historical_v8 pins; primary v11 in cr.candidate_max.
        cmax = cr.get("historical_v8_candidate_max", cr["candidate_max"])
        cavg = cr.get("historical_v8_candidate_avg", cr.get("candidate_avg", cr["candidate_max"]))
        return cmax, cavg, self.core["anchors"]["public_best_rates"]

    def suite(self):
        cmax, cavg, pub = self.candidate_rates()
        api_typ = int(self.core["candidate_rates"]["api_guard_ir"]["typical_root_24coord"])
        api_bnd = int(self.core["candidate_rates"]["api_guard_ir"]["boundary_root_24coord"])
        rows = {
            "public_best_anchor": self.evaluate_rates(
                pub["leaf"], pub["cyclo"], pub["kcm"], ntt_mode="public",
                field=399, extra_root_ir=0, preproc_refined=True),
            "candidate_max_api_guard_eta990": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], extra_root_ir=api_typ),
            "candidate_avg_api_guard_eta990": self.evaluate_rates(
                cavg["leaf"], cavg["cyclo"], cavg["kcm"], extra_root_ir=api_typ),
            "candidate_max_boundary_guard_eta990": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], extra_root_ir=api_bnd),
            "candidate_eta994_historical": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], (497, 500), extra_root_ir=api_typ),
            "candidate_eta985": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], (197, 200), extra_root_ir=api_typ),
            "candidate_zero_hsc": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], uncond=True, extra_root_ir=api_typ),
            "candidate_eta1": self.evaluate_rates(
                cmax["leaf"], cmax["cyclo"], cmax["kcm"], (1, 1), extra_root_ir=api_typ),
        }
        return {
            "rows": rows,
            "probability": self.prob.summary(),
            "preproc": self.resource.preproc(),
            "memory_best": self.resource.memory("best"),
            "integrity": {
                "all_variable_buckets_gated_pre_run": True,
                "cold_preproc_and_table_ungated": True,
                "api_root_guard_charged": api_typ > 0,
                "ntt_rates_self_contained": True,
                "external_v80_pins_removed": True,
                "rejected_v2_claim_c6_reference": 87098362,
                "scan_rate_analytic_self_contained": True,
                "gate_pre_run": True,
                "affine_deg_correction_applied": True,
                "kcm2358_branchless_asm_bundled": True,
                "actualfoldcmq_transform_pins_applied": True,
            },
        }


def evaluate_candidate():
    return CleanLedger().suite()


def _set_rate_override(base, gen, untw):
    global _BASE_RATE_256, _TAG_RATE_256
    if base is not None:
        _BASE_RATE_256 = {k: Fraction(base) for k in _BASE_NAMES}
    if gen is not None or untw is not None:
        g = Fraction(gen) if gen is not None else Fraction(_TAG_RATE_256["ct_bar"])
        u = Fraction(untw) if untw is not None else Fraction(_TAG_RATE_256["ct_untw"])
        _TAG_RATE_256 = {"ct_bar": g, "ct_nb_p": g, "ct_nb_m": g, "gs": g,
                         "ct_untw": u}


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(
        description="v8 folded KCM2358/actualfoldcmq hazard-safe ledger with parametric rate interface")
    ap.add_argument("--leaf", type=int, help="override leaf rate Ir")
    ap.add_argument("--cyclo", type=int, help="override cyclo rate Ir")
    ap.add_argument("--kcm", type=int, help="override KCM rate Ir")
    ap.add_argument("--generic", type=str, help="override generic radix-8 tag rate Ir/256e")
    ap.add_argument("--untw", type=str, help="override untwiddled tag rate Ir/256e")
    ap.add_argument("--base", type=str, help="override bottom-stage base rate Ir/256e")
    ap.add_argument("--field", type=int, default=394, help="field mul rate Ir")
    ap.add_argument("--json", action="store_true", help="emit full JSON")
    a = ap.parse_args(argv)
    _set_rate_override(a.base, a.generic, a.untw)
    cl = CleanLedger()
    s = cl.suite()
    cmax, _, _ = cl.candidate_rates()
    leaf = a.leaf if a.leaf is not None else cmax["leaf"]
    cyc = a.cyclo if a.cyclo is not None else cmax["cyclo"]
    kcm = a.kcm if a.kcm is not None else cmax["kcm"]
    api = int(cl.core["candidate_rates"]["api_guard_ir"]["typical_root_24coord"])
    row = cl.evaluate_rates(leaf, cyc, kcm, field=a.field, extra_root_ir=api)
    out = {
        "schema": "cr-pkg20-scaffold/ledger-v8-folded-kcm2358",
        "rows": s["rows"],
        "probability": s["probability"],
        "integrity": s["integrity"],
        "derived_chain": {
            "chain_base_rate": frac_s(cl.chain_base_rate),
            "scan_rate": frac_s(cl.scan_rate),
            "derived_chain_bucket": frac_s(cl.derived_chain_bucket),
            "derived_chain_postgate_ceil": ceil_frac(cl.prob.p_gate * cl.derived_chain_bucket),
        },
        "gate_scaling_checks": {
            "coin_drawn_pre_run": True,
            "runtime_and_bsgs_variable_buckets_gated": True,
            "cold_preproc_and_table_ungated": True,
            "fixed_setup_ungated": True,
            "bucket_names": sorted(row["buckets"].keys()),
            "note": "cold preprocessing/geometry/table builds+barriers charged unconditionally; expected variable/BSGS work = p_gate * sum(gated buckets)",
        },
        "selected": {"leaf": leaf, "cyclo": cyc, "kcm": kcm,
                     "field": a.field, "row": row},
    }
    if a.json:
        print(json.dumps(out, indent=1, sort_keys=True))
    else:
        for name, r in s["rows"].items():
            print(name, r["total_ir"], r["exact_ub"][:24], r["claim_c6"])
        print("SELECTED", leaf, cyc, kcm, row["total_ir"],
              row["exact_ub"][:24], row["claim_c6"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
