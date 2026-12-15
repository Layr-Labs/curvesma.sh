"""Exact pure-Fraction worst-case total-work accounting for p256-ecdlp/flat64-bsgs-cohort (gate-free)."""
import json
import math
from fractions import Fraction

R_ORDER = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
P_FIELD = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
C_UNIT = 1000
N_CLASSES = (R_ORDER - 1) // 2 + 1  # |Gamma| = 2 sign classes {P, -P}


def iroot_ceil(n: int, k: int) -> int:
    x = 1 << (n.bit_length() // k + 1)
    while True:
        y = ((k - 1) * x + n // (x ** (k - 1))) // k
        if y >= x:
            break
        x = y
    while x ** k < n:
        x += 1
    return x


def log2_frac(v: Fraction) -> float:
    return math.log2(v.numerator) - math.log2(v.denominator)


def log2_up(v: Fraction, places: int = 6) -> Fraction:
    approx = log2_frac(v)
    scale = 10 ** places
    q = math.ceil(approx * scale + 1e-4)
    assert q / scale >= approx
    return Fraction(q, scale)


def compute_ledger() -> dict:
    # 1. Kernel instruction counts (AArch64 scalar, C = 1,000 insns/unit)
    fwd_pair_insns = 3137
    fwd_pts_per_call = 24
    c_fwd = Fraction(fwd_pair_insns, fwd_pts_per_call)  # 130.7083 insns/pt
    ypipe_insns_per_pt = Fraction(951, 32)  # 29.71875 insns/pt
    c_fwd_total = c_fwd + ypipe_insns_per_pt  # 160.427083 insns/pt

    bwd_pair_insns = 740
    bwd_pts_per_call = 2
    bwd_probe_insns = 32  # 64b w0 hash-table probe + 8-insn Stage-2 |dw1| <= 22 check
    c_bwd_total = Fraction(bwd_pair_insns, bwd_pts_per_call) + bwd_probe_insns  # 402 insns/pt

    # 2. Gate-free deterministic BSGS cohort covering 0.3902 of N_CLASSES (with random offset s_0)
    # T_fwd * T_bwd >= ceil(0.3902 * N_CLASSES) => deterministic coverage >= 0.3902 - delta_tail >= 0.3901 >= 0.39
    cov_frac = Fraction(3902, 10000)
    target_prod = (cov_frac.numerator * N_CLASSES + cov_frac.denominator - 1) // cov_frac.denominator

    ratio = c_bwd_total / c_fwd_total
    t_fwd = iroot_ceil(math.ceil(target_prod * ratio), 2)
    t_bwd = -(-target_prod // t_fwd)
    assert t_fwd * t_bwd >= target_prod

    # 3. Rare-event & resolution worst-case costs
    cand_res_wc = 9242092
    e_false_res = Fraction(t_bwd, 2 ** 64) * Fraction(45, 2 ** 20) * cand_res_wc
    w_verify = Fraction(2 * 768 * 41190 + (1 << 24), C_UNIT)

    w_fwd = Fraction(t_fwd) * c_fwd_total / C_UNIT
    w_bwd = Fraction(t_bwd) * c_bwd_total / C_UNIT
    w_res = Fraction(cand_res_wc + e_false_res, C_UNIT)
    w_pre = Fraction(1 << 36, C_UNIT)
    w_max = w_fwd + w_bwd + w_res + w_pre + w_verify

    delta_tail = Fraction(1, 10000)
    p_success = cov_frac - delta_tail
    assert p_success >= Fraction(3901, 10000)

    score = log2_up(w_max)
    return {
        "c_fwd_total": float(c_fwd_total),
        "c_bwd_total": float(c_bwd_total),
        "t_fwd_log2": round(math.log2(t_fwd), 6),
        "t_bwd_log2": round(math.log2(t_bwd), 6),
        "w_max_log2": round(log2_frac(w_max), 6),
        "p_success": float(p_success),
        "time_log2": str(score),
        "time_log2_decimal": float(score),
    }


if __name__ == "__main__":
    print(json.dumps(compute_ledger(), indent=2))
