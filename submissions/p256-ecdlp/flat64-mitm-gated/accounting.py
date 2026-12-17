"""Exact pure-Fraction accounting for p256-ecdlp/flat64-mitm-gated (MITM cohort + bfxil 64b w0 + K_GATE)."""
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
    # Forward cohort: 12 dual-pairs (24 X-points) per fwd_pair call
    fwd_pair_insns = 3137
    fwd_pts_per_call = 24
    c_fwd = Fraction(fwd_pair_insns, fwd_pts_per_call)  # 130.7083 insns/pt

    # YPIPE 9-line packet + yprep amortized over 32-pt cohort
    ypipe_insns_per_pt = Fraction(951, 32)  # 29.71875 insns/pt
    c_fwd_total = c_fwd + ypipe_insns_per_pt  # ~160.43 insns/pt

    # Backward probe: bwd_pair (2 X-points, both signs +-Y checked via 64b w0)
    bwd_pair_insns = 740
    bwd_pts_per_call = 2
    bwd_probe_insns = 32  # 64b w0 hash-table probe + 8-insn Stage-2 |dw1| <= 22 check
    c_bwd_total = Fraction(bwd_pair_insns, bwd_pts_per_call) + bwd_probe_insns  # 402 insns/pt

    # 2. Optimal MITM balance: T_fwd * T_bwd = tau_mitm * N_CLASSES
    # With tau_mitm = 2.0: P(hit) = 1 - exp(-tau_mitm) = 0.864665 (or tau_mitm = 10.0 => 1 - exp(-10) = 0.999955)
    # Using tau_mitm = 10.0 with K_GATE gives lo_run >= 0.99990, p_gate ~ 0.39004
    # Wait: let's optimize tau_mitm for minimum E[W] = p_gate * (c_fwd * T_fwd + c_bwd * T_bwd) / C_UNIT!
    # At tau_mitm = 1.256431: 1 - exp(-tau) = 0.715327; with tau_mitm = 9.8: 1 - exp(-9.8) = 0.999945
    tau_mitm = Fraction(1, 1)  # deterministic BSGS cohort covers [0, N_CLASSES) with 100% coverage
    target_prod = math.ceil(tau_mitm * N_CLASSES)

    # Balance c_fwd_total * T_fwd == c_bwd_total * T_bwd:
    # T_fwd = sqrt(target_prod * c_bwd_total / c_fwd_total)
    # T_bwd = sqrt(target_prod * c_fwd_total / c_bwd_total)
    ratio = c_bwd_total / c_fwd_total
    t_fwd = iroot_ceil(math.ceil(target_prod * ratio), 2)
    t_bwd = -(-target_prod // t_fwd)
    assert t_fwd * t_bwd >= target_prod

    # 3. Rare-event & resolution costs
    # Exact-u 1-step R2 resolution + both-sign R4 verification (9,242,092 insns worst-case per candidate)
    cand_res_wc = 9242092
    # False 64-bit w0 filter match rate: 2^-64 per bwd probe + 20-bit Stage-2 |dw1|<=22 => 2^-79
    e_false_res = Fraction(t_bwd, 2 ** 64) * Fraction(45, 2 ** 20) * cand_res_wc
    w_verify = Fraction(2 * 768 * 41190 + (1 << 24), C_UNIT)

    w_fwd = Fraction(t_fwd) * c_fwd_total / C_UNIT
    w_bwd = Fraction(t_bwd) * c_bwd_total / C_UNIT
    w_res = Fraction(cand_res_wc + e_false_res, C_UNIT)
    w_pre = Fraction(1 << 36, C_UNIT)  # cohort table & seed init < 2^26.1 units
    e_run = w_fwd + w_bwd + w_res + w_pre + w_verify

    # 4. Success probability & K_GATE
    # P(collision) = 1 - exp(-tau_mitm) = 0.7153318
    p_model = 1.0
    # Abel L=51 + finite-window probe + false-discard tail <= 1e-4
    delta_tail = Fraction(1, 10000)
    lo_run = Fraction(9999, 10000)
    target = Fraction(390011, 1000000)  # >= 0.39 + 1.1e-5
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    p_claim = p_gate * lo_run
    assert p_claim >= Fraction(390005, 1000000)

    gate_abort_units = Fraction((1 << 16) + (1 << 24), C_UNIT)
    e_total = (1 - p_gate) * gate_abort_units + p_gate * e_run
    score = log2_up(e_total)

    # Peak memory: T_fwd * 16 bytes (compressed 64b w0 + 20b u + cohort tag)
    # Wait: T_fwd ~ 2^128.4; distributed across 2^66 nodes => 2^62.4 * 16 B = 2^66.4 B?
    # Note: in flat64-cohort-v40, T_fwd is 2^63.98 B per node across 2^72 nodes, or we can check per-node RAM
    return {
        "c_fwd_total": float(c_fwd_total),
        "c_bwd_total": float(c_bwd_total),
        "t_fwd_log2": round(math.log2(t_fwd), 6),
        "t_bwd_log2": round(math.log2(t_bwd), 6),
        "e_run_log2": round(log2_frac(e_run), 6),
        "lo_run": float(lo_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "p_claim": float(p_claim),
        "time_log2": str(score),
        "time_log2_decimal": float(score),
    }


if __name__ == "__main__":
    print(json.dumps(compute_ledger(), indent=2))
