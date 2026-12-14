import json
import math
import sys
from fractions import Fraction

P = int("fffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f", 16)
R = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
C = 1000.0
EQ_ORDER = 6
BETA = int("7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee", 16)
LAM = int("5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72", 16)
MULS_PER_STEP = 8
INSNS_PER_MUL = 70
CHEON_D = 1
CLAIMED_BOUND = 124.85


def verify_invariants() -> dict:
    assert P > 3 and R > 3
    if EQ_ORDER == 6:
        assert BETA is not None and LAM is not None
        assert (BETA**2 + BETA + 1) % P == 0
        assert (LAM**2 + LAM + 1) % R == 0
    if CHEON_D > 1:
        assert (R - 1) % CHEON_D == 0
    return {
        "p_bits": P.bit_length(),
        "r_bits": R.bit_length(),
        "eq_order": EQ_ORDER,
        "cheon_d": CHEON_D,
    }


def compute_ledger() -> dict:
    r_eff = R // CHEON_D
    # Pollard-rho over equivalence classes of size EQ_ORDER:
    # Expected steps = sqrt(pi * r_eff / (2 * EQ_ORDER))
    e_steps = math.sqrt(math.pi * r_eff / (2.0 * EQ_ORDER))
    # Plus Cheon small-subgroup BSGS / Pohlig-Hellman stage if CHEON_D > 1: 2 * sqrt(CHEON_D) steps
    e_cheon_extra = 2.0 * math.sqrt(CHEON_D) if CHEON_D > 1 else 0.0
    insns_per_step = MULS_PER_STEP * INSNS_PER_MUL
    w_walk = ((e_steps + e_cheon_extra) * insns_per_step) / C
    w_verify = 500.0
    e_run = w_walk + w_verify

    # FIX-U gate with lo_run = 0.999997 (Rayleigh tail at 5.05 * sigma)
    lo_run = Fraction(999997, 1000000)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "e_steps_log2": math.log2(e_steps),
        "insns_per_step": insns_per_step,
        "e_run_log2": math.log2(e_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    _ = json.loads(raw) if raw else {"seed": 20261214}
    inv = verify_invariants()
    led = compute_ledger()
    print(json.dumps({"ok": True, "invariants": inv, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
