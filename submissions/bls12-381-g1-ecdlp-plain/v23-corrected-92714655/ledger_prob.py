"""Exact probability, RAM and cold-preprocessing accounting (clean-room).

Original implementation; no v80/v76 source or ledger code copied.
All values are exact Python fractions/integers unless marked as decimal logs.

V19 active package accounting (PRIMARY = PROVEN leafbound worst<=11909 row;
avg/main388/max600 sensitivities; submission candidate (frozen); no submission
performed). V16 gating correction (rules.md: charge all preprocessing, advice,
trials and failures; do not assume free advice / free oracles): deterministic cold
preprocessing, geometry/table build and barriers are paid unconditionally
(ungated) because they must be built for a challenge regardless of the fresh
acceptance coin; only variable runtime buckets and BSGS/trial work are
multiplied by p_gate. Fixed setup/pairing and the 16-Ir fresh coin are ungated;
API root guard is added outside the outer ceiling.
"""
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction
import sys
sys.set_int_max_str_digits(0)


def frac(text):
    if isinstance(text, Fraction):
        return text
    if isinstance(text, int):
        return Fraction(text, 1)
    s = str(text)
    if "/" in s:
        a, b = s.split("/", 1)
        return Fraction(int(a), int(b))
    return Fraction(int(s), 1)


def frac_s(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def _ln(x):
    return x.ln() if isinstance(x, Decimal) else Decimal(x).ln()


def log2_ratio(num, den, digits=140):
    with localcontext() as box:
        box.prec = digits
        return (_ln(num) - _ln(den)) / _ln(2)


def ceil_micro(d):
    return int((d * Decimal(1000000)).to_integral_value(rounding=ROUND_CEILING))


def ceil6(x):
    with localcontext() as box:
        box.prec = 80
        v = (_ln(x) / _ln(2) * Decimal(10 ** 6)).to_integral_value(rounding=ROUND_CEILING)
        return float(v / Decimal(10 ** 6))


def ceil6_ratio(x, den):
    with localcontext() as box:
        box.prec = 80
        v = ((_ln(x) - _ln(den)) / _ln(2) * Decimal(10 ** 6)).to_integral_value(rounding=ROUND_CEILING)
        return float(v / Decimal(10 ** 6))


def ungated_total_ir(p_gate, gated_buckets, cold_ir, setup_ir, gate_ir=16,
                     extra_root_ir=0):
    """Exact cold-ungated expected-work ceiling (V16 rules.md accounting).

    cold_ir is deterministic cold preprocessing/build/barrier/table work and is
    charged once unconditionally (NOT multiplied by p_gate). gated_buckets are
    runtime variables and BSGS/trial buckets performed only on gate acceptance
    and therefore included in expectation as p_gate * sum(gated_buckets).
    """
    vals = gated_buckets.values() if isinstance(gated_buckets, dict) else gated_buckets
    gated_sum = sum((frac(v) for v in vals), Fraction(0))
    return ceil_frac(frac(p_gate) * gated_sum + Fraction(cold_ir)
                     + Fraction(setup_ir) + Fraction(gate_ir)) + int(extra_root_ir)


def cold_ungated_components(p_gate, gated_buckets, cold_ir, setup_ir, gate_ir,
                            extra_root_ir, total_ir):
    """Exact component allocation with sum(components)==total_ir."""
    pg = frac(p_gate)
    comps = {k: ceil_frac(pg * frac(v)) for k, v in gated_buckets.items()}
    comps["cold_preproc_and_table"] = int(cold_ir)
    comps["setup_and_extra"] = int(setup_ir) + int(gate_ir) + int(extra_root_ir)
    recon = int(total_ir) - sum(comps.values())
    comps["ceil_reconcile"] = recon
    if sum(comps.values()) != int(total_ir):
        raise AssertionError("component allocation does not sum to total_ir")
    return comps, recon


def exp_neg_upper(x, guard_digits=140):
    """Deterministic rational upper approximation of exp(-x), x >= 0."""
    if x < 0:
        raise ValueError("x must be non-negative")
    with localcontext() as ctx:
        ctx.prec = guard_digits
        xd = Decimal(x.numerator) / Decimal(x.denominator)
        approx = (-xd).exp()
        exact_dec = Fraction(approx)
    return exact_dec + Fraction(1, 10 ** (guard_digits - 10))


class ProbabilityModel:
    def __init__(self, pin, constants):
        self.pin = pin
        self.c = constants
        self.p_run = frac(pin["p_run_lb"])
        self.p_bad_pin = frac(pin["p_bad_tot"])
        self.d = constants["K"] * constants["N1"] * constants["N2"]
        self.r = int(constants["r_hex"], 16)
        self.n_cosets = (self.r - 1) // self.d
        self.n_tot = 56 * (self.d * (2 * constants["P_len"] - 3 * constants["N2"] + 2)
                           // constants["N2"] * 17 // 16)
        self.sampler_loss = frac(pin["sampler_loss"])
        self.p_bad = Fraction(861, self.n_cosets) + Fraction(56 * self.d + 42, self.r)
        if self.p_bad != self.p_bad_pin:
            raise AssertionError("bad-event formula disagrees with pinned probability")
        self.exp_lsh = Fraction(self.n_tot * (self.n_tot - 1), 2 * 2 ** 157)
        self.exp_period = Fraction(self.n_tot * (self.n_tot - 1) * 2 ** 150,
                                   self.n_cosets * (self.n_cosets - 1))
        self.fp_cap = (self.exp_lsh + self.exp_period) / Fraction(2 ** 31)
        self.target = frac(f"{pin['target_num']}/{pin['target_den']}")
        required = self.target * Fraction(2 ** 128) / self.p_run
        self.k_gate = ceil_frac(required)
        self.p_gate = Fraction(self.k_gate, 2 ** 128)
        self.p_succ = self.p_gate * self.p_run
        prev = Fraction(self.k_gate - 1, 2 ** 128)
        self.k_minimal = bool(self.p_succ >= self.target and prev * self.p_run < self.target)

    @staticmethod
    def floor9(x):
        return int(x * 10 ** 9) / 10 ** 9

    def summary(self):
        residual = Fraction(1) - self.p_run - self.p_bad - self.fp_cap - self.sampler_loss
        return {
            "p_run_lb": frac_s(self.p_run),
            "p_run_floor9": self.floor9(self.p_run),
            "p_gate": frac_s(self.p_gate),
            "p_gate_floor9": self.floor9(self.p_gate),
            "p_gate_hex": hex(self.k_gate),
            "K_gate_hex": hex(self.k_gate),
            "p_succ_lb": frac_s(self.p_succ),
            "p_succ_floor9": self.floor9(self.p_succ),
            "p_succ_target": frac_s(self.target),
            "K_gate": self.k_gate,
            "K_minimal": self.k_minimal,
            "p_succ_margin_positive": bool(self.p_succ > self.target),
            "p_bad_formula": frac_s(self.p_bad),
            "fp_cap_formula": frac_s(self.fp_cap),
            "fp_cap_float": float(self.fp_cap),
            "exp_fp_lsh_float": float(self.exp_lsh),
            "exp_period_fp_float": float(self.exp_period),
            "sampler_loss": frac_s(self.sampler_loss),
            "residual_closure_positive": bool(residual > 0),
            "residual_closure_float": float(residual),
        }


class ResourceModel:
    def __init__(self, constants, preproc_pin, memory_pin):
        self.P = constants["P_proc"]
        self.setup = constants["setup_ir"]
        self.preproc_pin = preproc_pin
        self.memory_pin = memory_pin

    def preproc(self):
        return self._preproc_from(int(self.preproc_pin["bsgs_step"]),
                                  int(self.preproc_pin["run_ir"]), refined=False)

    def preproc_refined(self, leaf_raw, field):
        """Refined preproc (own cr-integrate17 model): baseline pin plus
        leaf-rate-dependent run and field bsgs adjustment (no guard in
        internal table generation). Exact linear identity checked against
        cr-integrate17/ledger17.json rows."""
        base_L = 11877
        base_field = 399
        base_run = int(self.preproc_pin["run_ir"])
        base_bsgs = int(self.preproc_pin["bsgs_step"])
        run = base_run + 16082916845816980869224 * (int(leaf_raw) - base_L)
        bsgs_step = base_bsgs + 7 * (int(leaf_raw) - base_L) + 23 * (int(field) - base_field)
        return self._preproc_from(bsgs_step, run, refined=True)

    def _preproc_from(self, bsgs_step, run, refined):
        pin = self.preproc_pin
        total = run + bsgs_step * (2 ** 72) + int(pin["barriers"]) - self.setup
        bsgs = bsgs_step * (2 ** 72)
        barriers = int(pin["barriers"])
        builds = run - self.setup
        out = {
            "preproc_run_ir": run,
            "preproc_total_ir": total,
            "preproc_builds_ir": builds,
            "preproc_cold_ir": builds + barriers,
            "preproc_cold_ungated": True,
            "preproc_bsgs_ir": bsgs,
            "preproc_run_log2_over_2000": ceil6_ratio(run, 2000),
            "preproc_total_log2_over_2000": ceil6_ratio(total, 2000),
            "bsgs_step": bsgs_step,
            "bsgs_wc_ir": bsgs,
            "barriers_ir": barriers,
            "setup_ir": self.setup,
            "refined": bool(refined),
            "log2_ceil6_pinned_check": int(pin["log2_over_2000_ceil6"]),
        }
        return out

    def memory(self, profile):
        pin = self.memory_pin[profile]
        peak = int(pin["peak_node_bytes"])
        glob = peak * self.P
        node_c6 = ceil6(peak)
        glob_c6 = ceil6(glob)
        if round(node_c6 * 1e6) != int(pin["peak_node_log2_ceil6"]):
            raise AssertionError("peak node log2 ceiling mismatch")
        if round(glob_c6 * 1e6) != int(pin["peak_global_log2_ceil6"]):
            raise AssertionError("global log2 ceiling mismatch")
        return {
            "peak_node_bytes": peak,
            "peak_node_step": int(pin["peak_node_step"]),
            "peak_global_bytes": glob,
            "peak_node_log2_ceil6": node_c6,
            "peak_global_log2_ceil6": glob_c6,
            "fits_node_cap_2p64": bool(peak < (1 << 64)),
            "fits_global_cap_2p100": bool(glob <= (1 << 100)),
        }
