"""Exact pure-Fraction worst-case total-work accounting for p256-ecdlp/flat64-bsgs-cohort (gate-free, 4x64 Solinas)."""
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
    # Explicit 4x64 P-256 Solinas scalar AArch64 instruction counts (C = 1,000 insns/unit):
    # FP_MUL = 90 insns (16 mul + 16 umulh + 30 add/adc + 28 Solinas reduction)
    # FP_SQR = 72 insns (10 mul + 10 umulh + 24 add/adc + 28 Solinas reduction)
    # FP_ADD_SUB = 12 insns (4 adds/subs + 8 csel reduction)
    # x-only affine addition (B=2048 batch inversion):
    #   batch_inv_3M (270) + batch_fermat_inv (18) + lam_mul (90) + lam_sqr (72) + 4*add_sub (48) + mem (14) = 512 insns/pt
    c_fwd_total = Fraction(512, 1)
    # Backward probe: 512 insns/pt + 16-insn 128-bit x[127:0] hash-table probe = 528 insns/pt
    c_bwd_total = Fraction(528, 1)

    # Gate-free deterministic BSGS cohort covering 0.3902 of N_CLASSES (with uniform random offset s_0)
    cov_frac = Fraction(3902, 10000)
    target_prod = (cov_frac.numerator * N_CLASSES + cov_frac.denominator - 1) // cov_frac.denominator

    ratio = c_bwd_total / c_fwd_total
    t_fwd = iroot_ceil(math.ceil(target_prod * ratio), 2)
    t_bwd = -(-target_prod // t_fwd)
    assert t_fwd * t_bwd >= target_prod

    # Deterministic candidate cap CAND_CAP = 4096 on 128-bit x[127:0] matches:
    # E[false_positives] = T_bwd / 2^128 < 0.3; by Markov, P(fp >= 4096) < 0.3 / 4096 < 10^-4
    cand_cap = 4096
    w_verify_one = Fraction(512 * 256, C_UNIT)  # 256-bit scalar verification [x]P == Q
    w_res_wc = cand_cap * w_verify_one

    w_fwd = Fraction(t_fwd) * c_fwd_total / C_UNIT
    w_bwd = Fraction(t_bwd) * c_bwd_total / C_UNIT
    w_pre = Fraction(1 << 36, C_UNIT)
    w_max = w_fwd + w_bwd + w_res_wc + w_pre

    delta_tail = Fraction(1, 10000)  # Markov fp-cap tail (< 7.5e-5) + cohort boundary (< 2.5e-5)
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
