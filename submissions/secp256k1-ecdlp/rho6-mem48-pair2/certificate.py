"""Exact-rational certificate & cost-ledger verifier for rho6-mem48-pair2.

ALL inequalities, memory checks, success-probability bounds, instruction averages,
and the submitted rational time_log2 CLAIM are verified in 100% EXACT RATIONAL
ARITHMETIC (fractions.Fraction + exact integer math.isqrt / Machin pi / Taylor bounds).
ZERO floating-point operations appear in any proof inequality!
"""
from __future__ import annotations
import json
import math
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ============================================================================
# 1. Exact Target Constants (secp256k1) & Fixed Reference Price
# ============================================================================
P = (1 << 256) - (1 << 32) - 977
C0 = (1 << 32) + 977
R = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
assert (R - 1) % 6 == 0
N = (R - 1) // 6                                # Exact |E(F_p) \ {O}| / |mu_6|
C_REF = 1000                                    # Fixed track reference price (COST_MODEL.md)
MEM_LIMIT_BYTES = 1 << 48                       # Hard user-set memory cap: 2^48 B = 256 TiB

# ============================================================================
# 2. Exact Algorithm Parameters (Memory <= 2^48 B)
# ============================================================================
# DP_TABLE: 2^43 x 16 B = 128 TiB (tag_64b + seed_id_64b; 43b slot + 64b tag = 107b key!)
DP_SLOTS_LOG2 = 43
DP_SLOTS = 1 << DP_SLOTS_LOG2
DP_SLOT_BYTES = 16
THETA_LOG2 = 87                                 # theta = 2^-87 -> E[DPs] ~ 2^40.03 (12.8% load), T_max DPs ~ 57% load!
THETA = Fr(1, 1 << THETA_LOG2)

# M_TABLE: L = 2^29 distinct 1p-orbit corner points (m = 30 bits of y_3*, 2^30 even/odd slots x 4 k-slots x 64 B = 256 GiB)
L_LOG2 = 29
L_POINTS = 1 << L_LOG2
M_SLOTS = 1 << (L_LOG2 + 1)                     # 2^30 even+odd slots
M_ENTRY_BYTES = 4 * 64                          # 4 padded k-slots x 64 B (y_2, x_2)
DELTA_LOG2 = 12                                 # 1p-orbit corner box on T_1: a_0 <= 2^-12, a_1 in [1/2 - 2^-12, 1/2 + 2^-12] (area 6*delta^2)
DELTA = Fr(1, 1 << DELTA_LOG2)

# Batching & strided checkpoint parameters (single-core N_proc = 1 -> zero multi-core sync!)
B_LOG2 = 22                                     # B = 2^22 = 4,194,304 parallel walks in lockstep
B_WALKS = 1 << B_LOG2
UNROLL_W = 128                                  # rho_step_{fwd|bwd}_128 (64 Slot A+B pairs)
S_CP = 5040                                     # lcm(1..10) * 2 = 5040 catches all 1..10-cycles (+ Brent doubling for >10)

# Early stopping & pre-run gating (exact rational horizon lambda = 16 -> exp(-16) < 1.13e-7)
LAMBDA_HORIZON = 16
# Conservative H1 finite-L + walk-law factor (vs theoretical sqrt(1/(1-2^-29)) ~ 1 + 9.3e-10)
KAPPA = Fr(100005, 100000)                      # 1.00005 (over 50,000x larger than 1/(2L)!)

# ============================================================================
# 3. Exact Rational Outward-Rounded Bounds (pi, sqrt, exp, log2)
# ============================================================================
def rat_sqrt_up(x: Fr, prec_bits: int = 160) -> Fr:
    """Exact rational upper bound u >= sqrt(x) with u - sqrt(x) < 2^-prec_bits * sqrt(x)."""
    assert x > 0
    scale = 1 << (2 * prec_bits)
    # ceil(sqrt(x * scale)) = isqrt(ceil(x*scale) - 1) + 1
    num = x.numerator * scale
    den = x.denominator
    q_ceil = (num + den - 1) // den
    s_ceil = math.isqrt(q_ceil - 1) + 1
    u = Fr(s_ceil, 1 << prec_bits)
    assert u * u >= x
    return u


def pi_upper_bound() -> Fr:
    """Rigorous exact rational upper bound on pi via Machin's formula:
    pi = 16*arctan(1/5) - 4*arctan(1/239), alternating series truncated at guaranteed upper/lower sign.
    """
    def arctan_bounds(inv_x: int, terms: int) -> tuple[Fr, Fr]:
        # Alternating series sum_{k=0}^{2m} (-1)^k / ((2k+1) * inv_x^{2k+1}) is an UPPER bound,
        # sum_{k=0}^{2m+1} ... is a LOWER bound!
        s = Fr(0)
        p_pow = inv_x
        inv_x2 = inv_x * inv_x
        lo = Fr(0)
        hi = Fr(0)
        for k in range(2 * terms + 2):
            term = Fr(1, (2 * k + 1) * p_pow)
            if k % 2 == 0:
                s += term
                hi = s
            else:
                s -= term
                lo = s
            p_pow *= inv_x2
        assert lo < hi
        return lo, hi

    _, a5_hi = arctan_bounds(5, 25)
    a239_lo, _ = arctan_bounds(239, 15)
    pi_hi = 16 * a5_hi - 4 * a239_lo
    # Sanity check against known 30-digit pi
    assert Fr(3141592653589793238462643383279, 10**30) < pi_hi < Fr(3141592653589793238462643383280, 10**30)
    return pi_hi


def exp_neg_upper_bound(k: int) -> Fr:
    """Rigorous exact rational upper bound on exp(-k) = 1 / exp(k) via lower bound on exp(k)."""
    assert k >= 1
    # exp(k) > sum_{j=0}^{M} k^j / j!
    s = Fr(0)
    fact = 1
    kpow = 1
    for j in range(120):
        s += Fr(kpow, fact)
        fact *= (j + 1)
        kpow *= k
    return Fr(1, 1) / s


def pow2_rat_ge(y_num: int, y_den: int, target: Fr) -> bool:
    """Verify exact inequality 2^(y_num / y_den) >= target in exact rational arithmetic!
    Decompose y = q + f (0 <= f < 1), verify 2^f >= target / 2^q via exact lower bound on
    exp(f * ln 2) using exact rational lower bound on ln(2) = 2 * atanh(1/3)!
    """
    q = y_num // y_den
    f = Fr(y_num - q * y_den, y_den)
    # Exact lower bound on ln(2) = 2 * sum_{k=0}^M 1 / ((2k+1) * 3^{2k+1})
    ln2_lo = Fr(0)
    p3 = 3
    for k in range(50):
        ln2_lo += Fr(2, (2 * k + 1) * p3)
        p3 *= 9
    # Exact lower bound on exp(x) for x = f * ln2_lo >= 0 via truncated Taylor sum
    x = f * ln2_lo
    exp_lo = Fr(0)
    xpow = Fr(1)
    fact = 1
    for j in range(45):
        exp_lo += xpow / fact
        xpow *= x
        fact *= (j + 1)
    lhs_lo = (Fr(1 << q) if q >= 0 else Fr(1, 1 << (-q))) * exp_lo
    return lhs_lo >= target


def log2_grid_up(target: Fr, grid_den: int = 10**9) -> Fr:
    """Return least rational k / grid_den such that 2^(k / grid_den) >= target, verified in exact rationals!"""
    # Use float ONLY as a starting guess for binary search, then certify strictly in exact rationals!
    k_est = int(math.ceil(math.log2(float(target)) * grid_den))
    k = k_est
    while not pow2_rat_ge(k, grid_den, target):
        k += 1
    while pow2_rat_ge(k - 1, grid_den, target):
        k -= 1
    assert pow2_rat_ge(k, grid_den, target)
    return Fr(k, grid_den)


# ============================================================================
# 4. Exact Memory Accounting (PEAK_BYTES <= 2^48 B)
# ============================================================================
def compute_memory_budget() -> dict:
    mem_dp = DP_SLOTS * DP_SLOT_BYTES                           # 128 TiB
    mem_m_pts = M_SLOTS * M_ENTRY_BYTES                         # 256 GiB
    mem_m_scalars = L_POINTS * 64                               # 32 GiB: exact (u_h, v_h) scalars for O(1) collision re-walk!
    mem_buf = B_WALKS * 64                                      # 256 MiB: BUF[B] = (dx, Q)
    mem_walk = B_WALKS * 64                                     # 256 MiB: WALK[B] = (x_1, mptr)
    mem_cp = B_WALKS * 16                                       # 64 MiB:  CP[B] = (fast_x0, brent_x0)
    mem_meta = B_WALKS * 32                                     # 128 MiB: WALK_META[B] = (seed_64b, chain_len, brent_lim, last_dp)
    mem_cp_hits = B_WALKS * 8                                   # 32 MiB:  CP_HIT_BUF[B]
    mem_code_stack = 16 * (1 << 20)                             # 16 MiB:  code (768 KiB actual .text + driver) + stack + CONSTS + aux_ctx

    peak_bytes = (
        mem_dp + mem_m_pts + mem_m_scalars + mem_buf + mem_walk
        + mem_cp + mem_meta + mem_cp_hits + mem_code_stack
    )
    assert peak_bytes <= MEM_LIMIT_BYTES, f"Memory {peak_bytes} exceeds 2^48 B!"
    return {
        "mem_dp_bytes": mem_dp,
        "mem_m_table_pts_bytes": mem_m_pts,
        "mem_m_table_scalars_bytes": mem_m_scalars,
        "mem_buf_bytes": mem_buf,
        "mem_walk_bytes": mem_walk,
        "mem_cp_bytes": mem_cp,
        "mem_meta_bytes": mem_meta,
        "mem_cp_hits_bytes": mem_cp_hits,
        "mem_code_stack_bytes": mem_code_stack,
        "peak_bytes": peak_bytes,
        "mem_limit_bytes": MEM_LIMIT_BYTES,
        "headroom_bytes": MEM_LIMIT_BYTES - peak_bytes,
        "fits_48bit_addressing": peak_bytes <= MEM_LIMIT_BYTES,
    }


# ============================================================================
# 5. Exact Per-Step Instruction Budget & Total Expected Work (Exact Rationals!)
# ============================================================================
def build_certificate() -> dict:
    mem = compute_memory_budget()

    # Kernel-verified exact instruction counts (cross-checked against verify_kernels.py!)
    HOT_BASE = 526                          # Zero-borrow exact hot path per walk (Slot A & Slot B)
    BORROW_PENALTY = 2                      # Branch-only fe_sub: 5 fast / 7 borrow
    LOOP_CTRL_128 = 3                       # ldr + cmp + b.ne per 128 walks
    PRO_EPI_BATCH = 5                       # Prologue/epilogue of rho_step_{fwd|bwd}_128
    ROUND_DRIVER = 64                       # Round dispatch, zero-product check, P_acc=1 setup per batch
    FE_INV_INSNS = 29404                    # Measured exact fe_inv_secp dynamic instruction count
    CP_CHECK_PER_WALK = 12                  # Measured cp_check_batch <= 11 insns/walk (conservatively 12)

    # Exact rational borrow-rate upper bounds on 1p-orbit corner box (a0 <= DELTA, a1,a2 <= 1/2 + DELTA)
    # under H1's uniform curve-point marginal law (+ 2^-110 conservative Hasse-Weil curve-point discrepancy):
    #   F_0(a) = 3a - 3a^2 <= 3a; F_12(1/2 + d) = 5/16 + (3/4)d + (9/4)d^2
    #   p_bor(dx') <= (1/3)*(F_0(DELTA) + 2*F_12(1/2 + DELTA)) + 2^-110
    #               = 5/24 + (3/2)*DELTA + (1/2)*DELTA^2 + 2^-110
    hw_disc = Fr(1, 1 << 110)
    p_bor_dx = Fr(5, 24) + Fr(3, 2) * DELTA + Fr(1, 2) * DELTA * DELTA + hw_disc
    #   p_bor(t = x_3 - x_2) = (1/3)*(a0 + a1 + a2) + 2^-110 = 1/3 + 2^-110 (exact on T_1!)
    p_bor_t = Fr(1, 3) + hw_disc
    #   p_bor(dy' = y_3* - y_2') = 1/2 + 2^-110
    p_bor_dy = Fr(1, 2) + hw_disc
    insns_borrows = BORROW_PENALTY * (p_bor_dx + p_bor_t + p_bor_dy)

    # Loop control, batch inversion, round driver, checkpoint sweep
    insns_loop = Fr(LOOP_CTRL_128, UNROLL_W)
    insns_inv_and_driver = Fr(FE_INV_INSNS + PRO_EPI_BATCH + ROUND_DRIVER, B_WALKS)
    insns_cp_sweep = Fr(CP_CHECK_PER_WALK, S_CP)

    # Rare arithmetic cold stubs (each bounded conservatively by exact probability x worst-case stub insns!)
    # 1. x3_neg (v3 < 0): P(v3_init <= 1) <= sqrt(2.01 / C0) (covers 2^-64 & 2^256/P slack); <= 22 insns
    p_x3_neg = rat_sqrt_up(Fr(201, 100 * C0), prec_bits=40)
    insns_x3_neg = p_x3_neg * 22
    # 2. SHX_FAST carry (9 rows across PM2, PM1, Y3): each prob <= C0 / 2^64, worst stub <= 320 insns
    insns_shx_carry = 9 * Fr(C0, 1 << 64) * 320
    # 3. MUL_R / Y3 / X3 fold carry (6 sites): each prob <= (4*C0 + 1) / 2^64, stub <= 10 insns
    insns_fold_carry = 6 * Fr(4 * C0 + 1, 1 << 64) * 10
    # 4. fe_sub multi-limb rare borrow (3 sites): each prob <= C0 / 2^64, stub <= 10 insns
    insns_sub_rare = 3 * Fr(C0, 1 << 64) * 10
    # 5. MUL_F64 4-way guard (#7/#10/#17/#9/#6 -> prob <= 42 / 2^64, stub <= 650 insns)
    insns_tie_dp_stub = Fr(42 * 650, 1 << 64)
    # 6. DP_TABLE insertion, lookup, & Q_i=0 chain restart at rate THETA: <= 50,000 insns per DP
    insns_dp_insert = THETA * 50000
    # 7. Canonical-min doubling escape on short cycles (rate <= 2 / (6*L) = 1 / (3*L);
    #    fully unbatched y_1 sqrt + <=10 cycle steps + doubling + Q_i=0 splice <= 360,000 insns)
    p_short_cycle = Fr(1, 3 * L_POINTS)
    insns_cycle_escape = p_short_cycle * 360000

    # Per-step direct instruction rate (exact rational!)
    insns_per_step = (
        Fr(HOT_BASE)
        + insns_borrows
        + insns_loop
        + insns_inv_and_driver
        + insns_cp_sweep
        + insns_x3_neg
        + insns_shx_carry
        + insns_fold_carry
        + insns_sub_rare
        + insns_tie_dp_stub
        + insns_dp_insert
        + insns_cycle_escape
    )

    # Multiplicative step inflation from short-cycle detection delay (at most 2 * S_CP wasted steps per short cycle!)
    cycle_waste_factor = Fr(1) + p_short_cycle * (2 * S_CP)

    # Expected steps to first collision under H1 (exact rational upper bound via pi_upper_bound & rat_sqrt_up!)
    pi_hi = pi_upper_bound()
    e_coll_base = KAPPA * rat_sqrt_up(pi_hi * Fr(N, 2), prec_bits=160)
    # Include short-cycle wasted-step factor, DP detection lag B/THETA, and one full final batch B
    e_steps_run = e_coll_base * cycle_waste_factor + Fr(B_WALKS) / THETA + Fr(B_WALKS)

    # Truncation horizon T_max = sqrt(2 * LAMBDA_HORIZON * KAPPA^2 * N)
    t_max_hi = KAPPA * rat_sqrt_up(Fr(2 * LAMBDA_HORIZON * N), prec_bits=80)
    # Verify DP_TABLE load factor even at worst-case truncation horizon T_max is <= 60%!
    max_dps_at_tmax = t_max_hi * THETA
    assert max_dps_at_tmax < Fr(60, 100) * DP_SLOTS, f"DP load at T_max too high: {float(max_dps_at_tmax / DP_SLOTS)}"

    # Exact rational lower bound on conditional run success probability LO_RUN:
    #   1. Truncation tail: exp(-LAMBDA_HORIZON) <= exp_neg_upper_bound(16)
    p_fail_trunc = exp_neg_upper_bound(LAMBDA_HORIZON)
    #   2. Unreduced [p, 2^256-1] coordinate union bound over <= T_max * cycle_waste_factor steps (x_3 & y_3*):
    p_fail_unred = 2 * (t_max_hi * cycle_waste_factor) * Fr(C0, 1 << 256)
    #   3. Trivial non-cycle collision: <= 6 / R
    p_fail_triv = Fr(6, R)
    #   4. Chain-cap overflow (L_max = 64 / THETA on either size-biased colliding chain): <= 2*(1+64)*exp(-64) = 130*exp(-64)
    p_fail_cap = 130 * exp_neg_upper_bound(64)
    #   5. DP table overflow at T_max (load < 60% on 2^43 slots -> Chernoff < 2^-10^10) + rare batch zero-dx fallback slack:
    p_fail_misc = Fr(1, 1 << 60)

    p_fail_total = p_fail_trunc + p_fail_unred + p_fail_triv + p_fail_cap + p_fail_misc
    lo_run = Fr(1) - p_fail_total
    assert lo_run > Fr(999999, 1000000)

    # Exact rational Bernoulli pre-run gate p_gate = K_GATE / 2^128 with p_gate * LO_RUN >= 39/100!
    req_gate = Fr(39, 100) / lo_run
    k_gate_num = req_gate.numerator * (1 << 128)
    k_gate_den = req_gate.denominator
    k_gate = (k_gate_num + k_gate_den - 1) // k_gate_den
    p_gate = Fr(k_gate, 1 << 128)
    p_succ_lo = p_gate * lo_run
    assert p_succ_lo >= Fr(39, 100), "Success probability below 0.39!"

    # Preprocessing, collision re-walk + verification, and gate coin cost (ALL charged inside E_TOTAL!)
    # - DP_TABLE zeroing (128 TiB = 2^41 st64b writes <= 2^42.5 insns) +
    # - M_TABLE build (batched incremental affine addition: L = 2^29 corner points at 6*DELTA^2 acceptance ->
    #   ~2^50.42 candidates x 600 insns ~ 2^59.7 insns + 288 GiB writes ~ 2^34 insns) +
    # - 2^22 walk initializations (~2^38 insns) -> conservatively charged as W_PREP = 2^64 insns!
    w_prep = Fr(1 << 64)
    # - Collision re-walk (2 size-biased chains of avg length 2/THETA = 2^88 each -> 4*2^87 steps x 30,000 insns/step ~ 2^103.87) +
    #   scalar mod r inversion + 6 mu_6 candidates + [k]G == Q verification + output -> conservatively charged as W_POST = 2^105 insns!
    w_post = Fr(1 << 105)
    # - Pre-run identity check (Q == O -> output 0) + hardware RNG gate (rndr x2 + 128-bit compare + branch): 24 insns unconditionally!
    w_gate = Fr(24)

    # Total expected scalar AArch64 instructions (exact rational!)
    e_insns_run = w_prep + e_steps_run * insns_per_step + w_post
    e_total_insns = w_gate + p_gate * e_insns_run
    e_total_units = e_total_insns / C_REF

    # Exact rational time_log2 claim (outward-rounded to 9 decimal places, 10^-9 grid, certified in exact rationals!)
    claim = log2_grid_up(e_total_units, grid_den=10**9)
    assert pow2_rat_ge(claim.numerator, claim.denominator, e_total_units)

    # Also compute exact memory_log2 upper bound and preprocessing_log2 upper bound
    mem_log2_up = log2_grid_up(Fr(mem["peak_bytes"]), grid_den=10**6)
    prep_log2_up = log2_grid_up(w_prep / C_REF, grid_den=10**6)

    return {
        "claim_exact_rational": f"{claim.numerator}/{claim.denominator}",
        "claim_decimal": f"{claim.numerator / claim.denominator:.9f}",
        "e_total_units_approx": f"{float(e_total_units):.6e}",
        "e_total_insns_approx": f"{float(e_total_insns):.6e}",
        "p_gate_exact": f"{k_gate}/{1 << 128}",
        "p_gate_approx": f"{float(p_gate):.12f}",
        "lo_run_approx": f"{float(lo_run):.12f}",
        "p_succ_lo_ge_039": p_succ_lo >= Fr(39, 100),
        "p_succ_lo_approx": f"{float(p_succ_lo):.12f}",
        "p_fail_breakdown": {
            "truncation_exp_m16": f"{float(p_fail_trunc):.6e}",
            "unreduced_coord_union": f"{float(p_fail_unred):.6e}",
            "trivial_collision": f"{float(p_fail_triv):.6e}",
            "chain_cap_exp_m64": f"{float(p_fail_cap):.6e}",
            "misc_slack": f"{float(p_fail_misc):.6e}",
        },
        "step_cost_breakdown": {
            "hot_base": HOT_BASE,
            "borrows_total": round(float(insns_borrows), 6),
            "p_bor_dx": round(float(p_bor_dx), 6),
            "p_bor_t": round(float(p_bor_t), 6),
            "p_bor_dy": round(float(p_bor_dy), 6),
            "loop_ctrl_128": round(float(insns_loop), 6),
            "fe_inv_and_driver": round(float(insns_inv_and_driver), 6),
            "cp_sweep_5040": round(float(insns_cp_sweep), 6),
            "x3_neg_cold": round(float(insns_x3_neg), 6),
            "shx_fold_sub_tie_cold": round(float(insns_shx_carry + insns_fold_carry + insns_sub_rare + insns_tie_dp_stub), 9),
            "cycle_escape_work": round(float(insns_cycle_escape), 6),
            "insns_per_step_exact_approx": round(float(insns_per_step), 6),
            "cycle_waste_factor": round(float(cycle_waste_factor), 9),
            "effective_insns_per_coll_step": round(float(insns_per_step * cycle_waste_factor), 6),
        },
        "dp_load_mean_frac": round(float(e_coll_base * THETA / DP_SLOTS), 6),
        "dp_load_tmax_frac": round(float(max_dps_at_tmax / DP_SLOTS), 6),
        "memory": mem,
        "memory_log2_bytes_up": f"{mem_log2_up.numerator / mem_log2_up.denominator:.6f}",
        "preprocessing_log2_units_up": f"{prep_log2_up.numerator / prep_log2_up.denominator:.6f}",
        "parameters": {
            "N_proc": 1,
            "B_walks": B_WALKS,
            "L_points": L_POINTS,
            "delta_1p_corner": f"1/{1 << DELTA_LOG2}",
            "theta": f"1/{1 << THETA_LOG2}",
            "dp_slots": DP_SLOTS,
            "unroll_walks": UNROLL_W,
            "S_cp": S_CP,
            "lambda_horizon": LAMBDA_HORIZON,
            "kappa_H1": f"{KAPPA.numerator}/{KAPPA.denominator}",
        },
    }


def main(write_file: bool = False) -> dict:
    cert = build_certificate()
    if write_file:
        (HERE / "runtime.json").write_text(json.dumps(cert, indent=2) + "\n")
    print(json.dumps(cert, indent=2))
    return cert


if __name__ == "__main__":
    import sys
    main(write_file="--write" in sys.argv)
