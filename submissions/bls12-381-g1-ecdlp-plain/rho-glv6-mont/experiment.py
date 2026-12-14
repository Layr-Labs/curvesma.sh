import json
import math
import sys
from fractions import Fraction

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 2000.0
EQ_ORDER = 6
BETA = int("5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe", 16)
LAM = int("73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001", 16)
H_PER_STEP = 1.0
FP_MUL_INSNS = 383
EXTRA_FP_MULS = 2.3
EXTRA_CTRL_INSNS = 91
CLAIMED_BOUND = 125.75


def verify_invariants() -> dict:
    assert P > 3 and R > 3
    if EQ_ORDER == 6:
        assert BETA is not None and LAM is not None
        assert (BETA**2 + BETA + 1) % P == 0
        assert (LAM**2 + LAM + 1) % R == 0
    return {
        "p_bits": P.bit_length(),
        "r_bits": R.bit_length(),
        "eq_order": EQ_ORDER,
    }


def compute_ledger() -> dict:
    e_steps = math.sqrt(math.pi * R / (2.0 * EQ_ORDER))
    r_insns_per_step = EXTRA_FP_MULS * FP_MUL_INSNS + EXTRA_CTRL_INSNS
    units_per_step = H_PER_STEP + (r_insns_per_step / C)
    w_walk = e_steps * units_per_step
    # Preprocessing (32 random multiples * 256 doublings/adds) + DP lookup (<= 2^39 probes * 32 insns / C) + final check
    w_pre_post = 32.0 * 384.0 + (2.0**39) * 32.0 / C + 384.0
    e_run = w_walk + w_pre_post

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
        "units_per_step": units_per_step,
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
