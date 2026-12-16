"""Exact pure-Fraction accounting ledger for Zero-Heuristic Interleaved
Dual-Table Dual-Pair BSGS (v4) on NIST P-256 (secp256r1).

Parses p256_arith.s and p256_kernels.s directly (expanding .macro/.endm blocks
identically to clang), verifies 64-byte stack-frame alignment on every
SP-modifying instruction, verifies pure ARMv8.0 scalar instructions (no SIMD,
no LS64, no x18), and computes an exact pure-Fraction upper bound on
log2(expected total work / 1000) under classical-group-work-v2.

Key v4 mathematical repair & improvements over v3:
  1. Airtight joint expectation E[I_w * C_w] with ZERO independence assumption
     between E_drop and chain lengths C_w: p256_home_insert_and_probe_batch
     enforces a deterministic chain-traversal cap L_MAX = 8192 per probe,
     giving pointwise I_w * C_w <= I_w^0 * C_w + 1{E_drop} * N_pts_w * L_MAX.
     Term 1 uses exact independence of x' = (x+s) mod r from the fresh random
     tabulation tables T_0..T_4; Term 2 uses the deterministic cap L_MAX.
  2. 5-chunk (52+51+51+51+51 = 256b) exact 3-wise independent simple tabulation
     hash with full 128-bit utilization: 35b Stage-0 + 36b Stage-1 + 57b bucket
     (N_NODES = 2^71, B_BUCKETS = 2^57, H_SPACE_EFF = 2^128).
  3. W_Y = B_INV = 131072 batch inversion, W_WAVES = 4096, and 512x routing
     port slack (per-node RAM <= 2^63.910464 B < 2^64 B, p_drop_total < 1.09e-7).
  4. Pure ARMv8.0 scalar AArch64 micro-optimizations: adds #1 canonical
     reduction, x29=T0 + stack-cached T1..T4 in P256_HASH_TAB5_INL, pinned
     x_pt.x[0..1] in L_bfwd_loop, pinned out_ptrs_ends (x0) and 2j+1 (x30),
     post-indexed own_arena write pointer (x21), cmp+3x ccmp chain check, and
     32x-unrolled p256_zero_buckets.
"""

from fractions import Fraction
import json
import math
from pathlib import Path
import re

# Exact NIST P-256 (secp256r1) SEC 2 v2.0 Section 2.4.2 parameters
P_FIELD = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R_ORDER = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
C_REF = 1000  # Borrowed secp256k1 normalization unit (classical-group-work-v2)

# Exact 3-wise independent 5-chunk simple tabulation hash:
#   h: {0..2^52-1} x {0..2^51-1}^4 -> {0,1}^128
# Exact 256-bit partition: 52 + 4 * 51 = 256 bits, zero overlap, zero gaps.
# Output is EXACTLY uniform on {0,1}^128 with ZERO modulus bias (P_BIAS = 1).
TAB_CHUNKS = 5
TAB_ENTRIES_52 = 1 << 52
TAB_ENTRIES_51 = 1 << 51
TAB_TOTAL_ENTRIES = TAB_ENTRIES_52 + 4 * TAB_ENTRIES_51
TAB_ENTRY_BYTES = 16

# Cluster & table architecture (flat 64-bit addressing per node)
# 71-bit node address (Stage 0: h0[34:0], Stage 1: {h1[6:0], h0[63:35]})
# 57-bit bucket index (h1[63:7]); total 128 disjoint uniform bits -> H_SPACE_EFF = 2^128
N_NODES = 1 << 71           # 2^35 x 2^36 2D row/column cluster
RADIX_0 = 1 << 35           # 35 bits for Stage-0 routing
RADIX_1 = 1 << 36           # 36 bits for Stage-1 routing
N_STAGES = 2                # 35 + 36 = 71 node-address bits
B_BUCKETS = 1 << 57         # 57-bit bucket index (h1 >> 7)
H_SPACE_EFF = N_NODES * B_BUCKETS  # 2^128 disjoint (node, bucket) bins
REC_BYTES = 64              # 32B x-coord + 16B scalar index + 16B next/hash
L_MAX = 8192                # Deterministic chain-traversal cap per probe in AArch64 kernel

# 2D dual-pair grid dimensions (exact gap-free covering bijection):
#   Baby:  M = 2 * W_X * W_Y, with W_X even, W_Y = 2^17 = 131072.
#   Giant: G = 2 * W_X * W_Y = M, stride S = 2*M + 1, requiring G * S >= R_ORDER.
#   Interleaved across W_WAVES = 4096 waves so each wave processes M/W_WAVES baby
#   points and G/W_WAVES giant points symmetrically across all N_NODES nodes.
W_Y = 131072
B_INV = 131072              # One full Y-row per Montgomery batch inversion
W_WAVES = 4096              # 2^12 interleaved waves

# Minimum even K_WAVE such that M = G = 2 * W_Y * N_NODES * W_WAVES * K_WAVE
# satisfies G * (2*M + 1) >= R_ORDER.
_WAVE_UNIT = 2 * W_Y * N_NODES * W_WAVES
_m_min = math.isqrt((R_ORDER + 1) // 2)
while 2 * _m_min * _m_min + _m_min < R_ORDER:
    _m_min += 1
K_WAVE = (_m_min + _WAVE_UNIT - 1) // _WAVE_UNIT
if K_WAVE % 2 == 1:
    K_WAVE += 1

W_X_BABY = N_NODES * W_WAVES * K_WAVE
W_X_GIANT = N_NODES * W_WAVES * K_WAVE
M_BABY = 2 * W_X_BABY * W_Y
G_GIANT = 2 * W_X_GIANT * W_Y
S_STRIDE = 2 * M_BABY + 1
assert G_GIANT * S_STRIDE >= R_ORDER and M_BABY < R_ORDER // 2

# Per-node capacities (flat 64-bit RAM < 2^64 B)
# Exact 3-wise independence with zero modulus bias: conditioned on target hash h(x*),
# expected number of OTHER points in a table hashing to target's home node:
#   Baby:  mu_node_b <= M_BABY / N_NODES
#   Giant: mu_node_g <= 1 + G_GIANT / N_NODES (at most 1 twin P_{v'} = -P_{v*})
MU_NODE_BABY_UB = Fraction(M_BABY, N_NODES)
MU_NODE_GIANT_UB = Fraction(1, 1) + Fraction(G_GIANT, N_NODES)
# Arena capacity per table: 1% slack above expected load (still p_drop_arena < 2e-13)
C_ARENA = int(MU_NODE_GIANT_UB * Fraction(101, 100)) + 2

# Wave routing output-queue capacities (per node):
# Stage 0 (along 2^35-row column): RADIX_0 = 2^35 ports, expected OTHER packets exiting d0*:
#   Baby:  mu_port0_b <= M_WAVE_NODE / RADIX_0
#   Giant: mu_port0_g <= 1 + M_WAVE_NODE / RADIX_0
# Stage 1 (along 2^36-col row): RADIX_1 = 2^36 ports, 2^35*M_WAVE_NODE packets in column,
#   each hits (d0*, d1*) with prob 2^-71 -> mean M_WAVE_NODE / RADIX_1:
#   Baby:  mu_port1_b <= M_WAVE_NODE / RADIX_1
#   Giant: mu_port1_g <= 1 + M_WAVE_NODE / RADIX_1
M_WAVE_NODE = M_BABY // (N_NODES * W_WAVES)
MU_PORT0_BABY_UB = Fraction(M_WAVE_NODE, RADIX_0)
MU_PORT0_GIANT_UB = Fraction(1, 1) + Fraction(M_WAVE_NODE, RADIX_0)
MU_PORT1_BABY_UB = Fraction(M_WAVE_NODE, RADIX_1)
MU_PORT1_GIANT_UB = Fraction(1, 1) + Fraction(M_WAVE_NODE, RADIX_1)
# 512x slack per stage => Chebyshev routing drop < 5e-8 across both stages while node RAM < 2^64 B
C_PORT_0 = 512 * (int(MU_PORT0_GIANT_UB) + 2)
C_PORT_1 = 512 * (int(MU_PORT1_GIANT_UB) + 2)

# Bucket-chain truncation capacity L_MAX = 8192 (per probe):
# Conditioned on target hash H(x*), expected OTHER keys in the target's exact 128-bit
# (node, bucket) bin:
#   Baby table:  mu_bkt_b = M_BABY / H_SPACE_EFF (all baby x-coords distinct)
#   Giant table: mu_bkt_g = 1 + G_GIANT / H_SPACE_EFF (at most 1 giant twin -P_{v*})
MU_BKT_BABY_UB = Fraction(M_BABY, H_SPACE_EFF)
MU_BKT_GIANT_UB = Fraction(1, 1) + Fraction(G_GIANT, H_SPACE_EFF)

# Pre-walk 64-bit randomized run gate
GATE_BITS = 64
GATE_DENOM = 1 << GATE_BITS
P_SUCC_TARGET = Fraction(39001, 100000)  # 0.39001 >= 0.39 + 1e-5


def parse_asm_file(path: Path) -> tuple[dict[str, int], dict[str, int], list[tuple[str, str, int]]]:
    """Parse AArch64 .s file with .macro/.endm expansion, nested loop-body counts,
    SP alignment checks, and pure ARMv8.0 scalar register/opcode audit.

    Returns (func_counts, loop_counts, sp_ops).
    For nested loops, each loop label counts all instructions from its label
    through its own backward branch inclusive.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    macros: dict[str, list[str]] = {}
    cur_macro: str | None = None
    expanded: list[str] = []

    for raw in lines:
        line = raw.split("//", 1)[0].strip()
        if not line:
            continue
        if line.startswith(".macro "):
            cur_macro = line.split()[1]
            macros[cur_macro] = []
            continue
        if line == ".endm":
            cur_macro = None
            continue
        if cur_macro is not None:
            macros[cur_macro].append(line)
            continue
        if line in macros:
            expanded.extend(macros[line])
        else:
            expanded.append(line)

    func_counts: dict[str, int] = {}
    loop_counts: dict[str, int] = {}
    sp_ops: list[tuple[str, str, int]] = []
    cur_func: str | None = None
    active_loops: set[str] = set()
    sp_imm_re = re.compile(r"\bsp\b.*#(-?\d+)")
    forbidden_re = re.compile(r"\b(x18|w18|v\d+|q\d+|d\d+|ld64b|st64b|st64bv|st64bv0)\b")

    for line in expanded:
        if line.startswith("."):
            continue
        if line.endswith(":"):
            lbl = line[:-1]
            if lbl.startswith("p256_"):
                cur_func = lbl
                func_counts[cur_func] = 0
                active_loops.clear()
            elif lbl.startswith("L_") and lbl.endswith("_loop"):
                active_loops.add(lbl)
                loop_counts[lbl] = 0
            continue
        if cur_func is not None:
            assert not forbidden_re.search(line), f"Forbidden ISA/reg in {cur_func}: {line}"
            func_counts[cur_func] += 1
            for al in list(active_loops):
                loop_counts[al] += 1
            parts = line.split()
            if len(parts) >= 2 and parts[-1] in active_loops and (
                parts[0].startswith("b") or parts[0] in ("cbz", "cbnz")
            ):
                active_loops.remove(parts[-1])
            mnem = parts[0]
            if ("sp" in line) and (
                (mnem in ("sub", "add") and parts[1].rstrip(",") == "sp")
                or ("[sp" in line and ("!" in line or ("]" in line and ", #" in line.split("]", 1)[1])))
            ):
                m = sp_imm_re.search(line)
                imm = abs(int(m.group(1))) if m else -1
                sp_ops.append((cur_func, line, imm))

    return func_counts, loop_counts, sp_ops


def exact_log2_enclosure(val: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Return (lo, hi, ceil_claim) as exact Fractions with lo <= log2(val) <= hi
    and ceil_claim = ceil(log2(val) * 10^6) / 10^6, verified via exact integer arithmetic.
    """
    assert val > 0
    num, den = val.numerator, val.denominator
    k = num.bit_length() - den.bit_length()
    if (num << max(0, -k)) < (den << max(0, k)):
        k -= 1
    r = val / Fraction(1 << k, 1) if k >= 0 else val * Fraction(1 << (-k), 1)
    bits = 40
    scale = 1 << 128
    lo_r = (r.numerator * scale) // r.denominator
    hi_r = (r.numerator * scale + r.denominator - 1) // r.denominator

    lo_bits = 0
    hi_bits = 0
    for _ in range(bits):
        lo_sq = (lo_r * lo_r) // scale
        hi_sq = (hi_r * hi_r + scale - 1) // scale
        lo_bits <<= 1
        hi_bits <<= 1
        if lo_sq >= 2 * scale:
            lo_bits |= 1
            lo_r = lo_sq // 2
        else:
            lo_r = lo_sq
        if hi_sq >= 2 * scale:
            hi_bits |= 1
            hi_r = (hi_sq + 1) // 2
        else:
            hi_r = hi_sq

    lo = Fraction(k, 1) + Fraction(lo_bits, 1 << bits)
    hi = Fraction(k, 1) + Fraction(hi_bits + 1, 1 << bits)
    denom_claim = 10**6
    ceil_num = (hi.numerator * denom_claim + hi.denominator - 1) // hi.denominator
    ceil_claim = Fraction(ceil_num, denom_claim)
    assert lo <= hi <= ceil_claim
    return lo, hi, ceil_claim


def exact_interleaved_wave_expectations(
    p_drop_total: Fraction,
) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Compute EXACT, AIRTIGHT pure-Fraction upper bounds with ZERO independence
    assumption between E_drop and chain lengths C_w:

    Let I_w = 1{wave w runs}, I_w^0 = 1{w <= W_hit(x')}, and E_drop be the union
    of all target drop/truncation events (routing, arena, or L_MAX chain cap).
    Pointwise on every outcome (x', T_0..T_4):
      I_w <= I_w^0 + 1{E_drop},
      I_w * C_w <= I_w^0 * C_w + 1{E_drop} * (pts_per_wave * L_MAX).

    Term 1: W_hit(x') depends ONLY on x' = (x + s) mod r, which is independent
    of the fresh random tabulation tables T_0..T_4. Conditioning on x', every
    distinct pair (z, y) in wave w x opposite_table has Pr_T[H(y) = H(z)] = 2^-128
    (exact 2-wise/3-wise independence, zero bias), and at most 2 pairs per wave
    have identical x-coordinates (the target match and at most one giant twin).
    Since each capped chain traversal is <= uncapped chain length,
      E_T[C_w | x'] <= pts_per_wave * avg_chain_w,
    giving E[I_w^0 * C_w] <= Pr[w <= W_hit] * pts_per_wave * avg_chain_w.

    Term 2: Since p256_home_insert_and_probe_batch enforces a deterministic cap
    of L_MAX = 8192 iterations per probe, C_w <= pts_per_wave * L_MAX pointwise,
    giving E[1{E_drop} * C_w] <= p_drop_total * pts_per_wave * L_MAX without
    any independence assumption between E_drop and C_w.

    Returns (e_waves_ub, e_chain_weighted_ub, e_chain_nodrop, e_chain_drop_wc).
    """
    m_step = M_BABY // W_WAVES
    g_step = G_GIANT // W_WAVES
    pts_per_wave = m_step + g_step
    v_full = R_ORDER // S_STRIDE
    rem_u = R_ORDER - v_full * S_STRIDE
    assert v_full <= G_GIANT and (v_full < G_GIANT or rem_u == 0)

    e_waves_nodrop = Fraction(0, 1)
    e_chain_nodrop = Fraction(0, 1)
    prev_found = 0
    for w in range(W_WAVES):
        prob_run_nodrop = Fraction(R_ORDER - prev_found, R_ORDER)
        e_waves_nodrop += prob_run_nodrop
        # Exact conditional expected chain iterations per point in wave w given x':
        #   Baby half-wave w (m_step pts) probes Table G holding w * g_step pts.
        #   Giant half-wave w (g_step pts) probes Table B holding (w + 1) * m_step pts.
        #   Plus at most 4 exact x-coordinate matches (since G*S < 2*r, at most 2
        #   representations mod r, each with at most 1 giant twin).
        assert G_GIANT * S_STRIDE < 2 * R_ORDER
        avg_chain_w = Fraction((2 * w + 1) * m_step, 2 * H_SPACE_EFF) + Fraction(4, pts_per_wave)
        e_chain_nodrop += prob_run_nodrop * avg_chain_w

        m_w = (w + 1) * m_step
        g_w = (w + 1) * g_step
        v_covered = min(g_w, v_full)
        prev_found = v_covered * (2 * m_w + 1)
        assert prev_found <= R_ORDER

    e_waves_ub = e_waves_nodrop + p_drop_total * Fraction(W_WAVES, 1)
    e_chain_drop_wc = p_drop_total * Fraction(W_WAVES * L_MAX, 1)
    e_chain_weighted_ub = e_chain_nodrop + e_chain_drop_wc
    return e_waves_ub, e_chain_weighted_ub, e_chain_nodrop, e_chain_drop_wc


def compute_ledger(base_dir: Path | None = None) -> dict:
    if base_dir is None:
        base_dir = Path(__file__).resolve().parent

    f_arith, l_arith, sp_arith = parse_asm_file(base_dir / "p256_arith.s")
    f_kern, l_kern, sp_kern = parse_asm_file(base_dir / "p256_kernels.s")
    insns = {**f_arith, **f_kern}
    loops = {**l_arith, **l_kern}
    sp_ops = sp_arith + sp_kern
    all_sp_aligned = all(imm >= 0 and imm % 64 == 0 for _, _, imm in sp_ops)
    assert all_sp_aligned, f"Unaligned SP op detected: {sp_ops}"

    # Verify L_MAX = 8192 immediate is present in p256_kernels.s
    kern_src = (base_dir / "p256_kernels.s").read_text(encoding="utf-8")
    assert f"#{L_MAX}" in kern_src, f"L_MAX immediate #{L_MAX} missing from p256_kernels.s"

    # Exact parsed kernel & loop-body instruction counts
    c_mul = insns["p256_mont_mul_lazy"]
    c_sqr = insns["p256_mont_sqr_lazy"]
    c_canon = insns["p256_canon_sub_p"]
    c_bfwd_total = insns["p256_batch_fwd_loop"]
    c_bfwd_loop = loops["L_bfwd_loop"]
    c_bdhs_total = insns["p256_bwd_dual_hash_stage0_loop"]
    c_bdhs_loop = loops["L_bdhs_loop"]
    c_rs1_total = insns["p256_route_stage1"]
    c_rs1_loop = loops["L_rs1_loop"]
    c_hipb_total = insns["p256_home_insert_and_probe_batch"]
    c_hipb_pkt_incl = loops["L_hipb_pkt_loop"]
    c_hipb_chain = loops["L_hipb_chain_loop"]
    c_hipb_pkt_fixed = c_hipb_pkt_incl - c_hipb_chain
    assert c_hipb_pkt_fixed > 0
    c_zbk_total = insns["p256_zero_buckets"]
    c_zbk_loop = loops["L_zbk_loop"]

    # 1. Fused per-point arithmetic + 5-chunk tabulation hash + Stage-0 scatter
    # One F_p inversion via P-256 addition chain: 255 squarings + 15 multiplications + 1 canon + 64 control
    c_fp_inv = 255 * c_sqr + 15 * c_mul + c_canon + 64
    c_link_handoff = 4
    c_batch_arith_hash_r0 = (
        (c_bfwd_total - c_bfwd_loop) + B_INV * c_bfwd_loop
        + c_fp_inv
        + (c_bdhs_total - c_bdhs_loop) + B_INV * c_bdhs_loop
        + 2 * B_INV * c_link_handoff
        + 32
    )
    c_arith_hash_r0_per_pt = Fraction(c_batch_arith_hash_r0, 2 * B_INV)

    # 2. Stage-1 radix-2^36 routing cost per point (Stage 0 is fused above)
    c_route1_per_pt = Fraction(c_rs1_loop + c_link_handoff, 1)

    # 3. Batched fused home insert + probe cost per point
    # L_hipb_pkt_loop (excluding nested L_hipb_chain_loop) + 1 insn/pt hit-check allowance
    c_home_fixed_per_pt = Fraction(c_hipb_pkt_fixed + 1, 1)
    c_home_chain_step = Fraction(c_hipb_chain, 1)

    # Fixed per-point cost (before variable chain-probing term)
    c_pt_fixed = c_arith_hash_r0_per_pt + c_route1_per_pt + c_home_fixed_per_pt

    # 4. Unconditional per-instance Chebyshev drop & chain-cap bounds (ZERO heuristics!)
    # 5-chunk simple tabulation over 52b + 4x51b is exact 3-wise independent with zero bias.
    delta_arena_b = Fraction(C_ARENA, 1) - MU_NODE_BABY_UB
    delta_arena_g = Fraction(C_ARENA, 1) - MU_NODE_GIANT_UB
    assert delta_arena_b > 0 and delta_arena_g > 0
    p_drop_arena_baby = MU_NODE_BABY_UB / (delta_arena_b * delta_arena_b)
    p_drop_arena_giant = Fraction(2, 1) * MU_NODE_GIANT_UB / (delta_arena_g * delta_arena_g)

    delta_port0_b = Fraction(C_PORT_0, 1) - MU_PORT0_BABY_UB
    delta_port0_g = Fraction(C_PORT_0, 1) - MU_PORT0_GIANT_UB
    delta_port1_b = Fraction(C_PORT_1, 1) - MU_PORT1_BABY_UB
    delta_port1_g = Fraction(C_PORT_1, 1) - MU_PORT1_GIANT_UB
    assert delta_port0_b > 0 and delta_port0_g > 0 and delta_port1_b > 0 and delta_port1_g > 0
    p_drop_route_baby = (
        MU_PORT0_BABY_UB / (delta_port0_b * delta_port0_b)
        + MU_PORT1_BABY_UB / (delta_port1_b * delta_port1_b)
    )
    p_drop_route_giant = (
        Fraction(2, 1) * MU_PORT0_GIANT_UB / (delta_port0_g * delta_port0_g)
        + Fraction(2, 1) * MU_PORT1_GIANT_UB / (delta_port1_g * delta_port1_g)
    )

    # Chain truncation at L_MAX = 8192: target missed only if >= L_MAX - 1 other keys
    # hash to the target's exact 128-bit (node, bucket) bin.
    delta_bkt_b = Fraction(L_MAX - 1, 1) - MU_BKT_BABY_UB
    delta_bkt_g = Fraction(L_MAX - 1, 1) - MU_BKT_GIANT_UB
    assert delta_bkt_b > 0 and delta_bkt_g > 0
    p_drop_chain_baby = MU_BKT_BABY_UB / (delta_bkt_b * delta_bkt_b)
    p_drop_chain_giant = Fraction(2, 1) * MU_BKT_GIANT_UB / (delta_bkt_g * delta_bkt_g)

    p_drop_total = (
        p_drop_arena_baby
        + p_drop_arena_giant
        + p_drop_route_baby
        + p_drop_route_giant
        + p_drop_chain_baby
        + p_drop_chain_giant
    )
    p_run_succ = Fraction(1, 1) - p_drop_total
    assert p_run_succ > P_SUCC_TARGET

    # 5. Airtight joint interleaved wave & chain-length expectations
    (
        e_waves_ub,
        e_chain_weighted_ub,
        e_chain_nodrop,
        e_chain_drop_wc,
    ) = exact_interleaved_wave_expectations(p_drop_total)
    e_wave_frac = e_waves_ub / Fraction(W_WAVES, 1)
    pts_per_wave_cluster = 2 * (M_BABY // W_WAVES)

    w_hot_fixed = e_waves_ub * Fraction(pts_per_wave_cluster, 1) * c_pt_fixed
    w_hot_chain = e_chain_weighted_ub * Fraction(pts_per_wave_cluster, 1) * c_home_chain_step
    w_hot_total = w_hot_fixed + w_hot_chain

    # 6. All non-hot costs charged in full (zero amortization)
    # (a) Zeroing TWO bucket arrays of B_BUCKETS = 2^57 8-byte pointers per node
    #     via 32x-unrolled p256_zero_buckets (64 buckets per L_zbk_loop iteration).
    w_zero_one_array = (B_BUCKETS // 64) * c_zbk_loop + (c_zbk_total - c_zbk_loop) + 16
    w_zero_total = Fraction(2 * N_NODES * w_zero_one_array, 1)
    # (b) 5-chunk tabulation table generation (2^52 + 4*2^51 = 3*2^52 random 128-bit entries)
    #     & 2-stage broadcast to all 2^71 nodes: charge 16 insns per 16-byte entry per node.
    w_tab_init = Fraction(16 * TAB_TOTAL_ENTRIES * N_NODES, 1)
    # (c) Per-node Y-tables (2 * W_Y affine additions) + node start-point scalar mults:
    w_prep_tables = Fraction((2 * W_Y * 1000 + 2_000_000) * N_NODES, 1)
    # (d) Row-base X_i affine updates (every 2*W_Y = 262144 points): charge 2000 insns/row.
    w_x_advances = e_wave_frac * Fraction((W_X_BABY + W_X_GIANT) * 2000, 1)
    # (e) Wave barriers + routing port-pointer resets & TX/RX port scans + Stage-1/Home prologues:
    per_halfwave_ovh = (RADIX_0 + RADIX_1) * 16 + 2000 + (c_rs1_total - c_rs1_loop) + (c_hipb_total - c_hipb_pkt_incl)
    w_barriers = e_waves_ub * Fraction(2 * per_halfwave_ovh * N_NODES, 1)
    # (f) Input decoding, [r]Q=O validation, 64-bit gate, candidate verification (both signs),
    #     71-level binary-tree scalar extraction to node 0, and canonical JSON output:
    w_input_and_gate = Fraction(1 << 24, 1)
    w_verify_and_extract = Fraction((1 << 24) + 2000 * N_NODES, 1)

    w_prep_insns = w_zero_total + w_tab_init + w_prep_tables
    w_run_insns = (
        w_input_and_gate
        + w_prep_insns
        + w_x_advances
        + w_barriers
        + w_hot_total
        + w_verify_and_extract
    )

    # 7. Pre-walk 64-bit randomized run gate
    req_gate = P_SUCC_TARGET / p_run_succ
    k_gate = (req_gate.numerator * GATE_DENOM + req_gate.denominator - 1) // req_gate.denominator
    p_gate = Fraction(k_gate, GATE_DENOM)
    p_succ = p_gate * p_run_succ
    assert p_succ >= P_SUCC_TARGET
    assert p_succ >= Fraction(39, 100)

    w_expected_insns = (Fraction(1, 1) - p_gate) * w_input_and_gate + p_gate * w_run_insns
    w_expected_units = w_expected_insns / Fraction(C_REF, 1)
    w_prep_units = (p_gate * w_prep_insns) / Fraction(C_REF, 1)

    log2_lo, log2_hi, time_log2_claim = exact_log2_enclosure(w_expected_units)
    _, _, prep_log2_claim = exact_log2_enclosure(w_prep_units)

    # 8. Peak memory per node (< 2^64 B, flat 64-bit addressing) and total cluster peak memory
    ram_arenas_node = 2 * C_ARENA * REC_BYTES
    ram_buckets_node = 2 * B_BUCKETS * 8
    ram_route_bufs_node = (RADIX_0 * C_PORT_0 + RADIX_1 * C_PORT_1) * REC_BYTES
    ram_route_ptrs_node = (RADIX_0 + RADIX_1) * 16
    ram_tab_node = TAB_TOTAL_ENTRIES * TAB_ENTRY_BYTES
    ram_local_node = 2 * W_Y * 64 + B_INV * 256 + (2 << 20)
    ram_node_bytes = (
        ram_arenas_node
        + ram_buckets_node
        + ram_route_bufs_node
        + ram_route_ptrs_node
        + ram_tab_node
        + ram_local_node
    )
    assert ram_node_bytes < (1 << 64), f"Node RAM exceeds 2^64 B: {ram_node_bytes}"
    ram_cluster_bytes = ram_node_bytes * N_NODES
    _, _, mem_node_log2 = exact_log2_enclosure(Fraction(ram_node_bytes, 1))
    _, _, mem_cluster_log2 = exact_log2_enclosure(Fraction(ram_cluster_bytes, 1))

    eff_c_pt = w_hot_total / (e_waves_ub * Fraction(pts_per_wave_cluster, 1))

    return {
        "kernel_insns": insns,
        "loop_insns": loops,
        "hipb_pkt_fixed_insns": c_hipb_pkt_fixed,
        "sp_ops_checked": len(sp_ops),
        "all_sp_64b_aligned": all_sp_aligned,
        "params": {
            "W_Y": W_Y,
            "B_INV": B_INV,
            "N_NODES": N_NODES,
            "RADIX_0": RADIX_0,
            "RADIX_1": RADIX_1,
            "N_STAGES": N_STAGES,
            "B_BUCKETS": B_BUCKETS,
            "H_SPACE_EFF": H_SPACE_EFF,
            "L_MAX": L_MAX,
            "W_WAVES": W_WAVES,
            "K_WAVE": K_WAVE,
            "M_BABY": M_BABY,
            "G_GIANT": G_GIANT,
            "S_STRIDE": S_STRIDE,
            "coverage_holds": G_GIANT * S_STRIDE >= R_ORDER,
            "C_ARENA": C_ARENA,
            "C_PORT_0": C_PORT_0,
            "C_PORT_1": C_PORT_1,
            "K_GATE": k_gate,
        },
        "per_pt_insns": {
            "arith_hash_r0": float(c_arith_hash_r0_per_pt),
            "route1": float(c_route1_per_pt),
            "home_fixed": float(c_home_fixed_per_pt),
            "eff_home_chain_nodrop": float(e_chain_nodrop * c_home_chain_step / e_waves_ub),
            "eff_home_chain_drop_wc": float(e_chain_drop_wc * c_home_chain_step / e_waves_ub),
            "eff_home_chain": float(w_hot_chain / (e_waves_ub * Fraction(pts_per_wave_cluster, 1))),
            "eff_total_per_pt": float(eff_c_pt),
            "e_wave_frac": float(e_wave_frac),
        },
        "probabilities": {
            "p_drop_arena_baby": float(p_drop_arena_baby),
            "p_drop_arena_giant": float(p_drop_arena_giant),
            "p_drop_route_baby": float(p_drop_route_baby),
            "p_drop_route_giant": float(p_drop_route_giant),
            "p_drop_chain_baby": float(p_drop_chain_baby),
            "p_drop_chain_giant": float(p_drop_chain_giant),
            "p_drop_total": float(p_drop_total),
            "p_run_succ": float(p_run_succ),
            "p_gate": float(p_gate),
            "p_succ": float(p_succ),
        },
        "memory": {
            "ram_arenas_node_bytes": ram_arenas_node,
            "ram_buckets_node_bytes": ram_buckets_node,
            "ram_route_bufs_node_bytes": ram_route_bufs_node,
            "ram_route_ptrs_node_bytes": ram_route_ptrs_node,
            "ram_tab_node_bytes": ram_tab_node,
            "ram_local_node_bytes": ram_local_node,
            "ram_node_bytes": ram_node_bytes,
            "ram_node_lt_2_64": ram_node_bytes < (1 << 64),
            "ram_node_log2": float(mem_node_log2),
            "ram_cluster_bytes": ram_cluster_bytes,
            "ram_cluster_log2_claim": str(mem_cluster_log2),
            "ram_cluster_log2_float": float(mem_cluster_log2),
        },
        "score": {
            "time_log2_lo": float(log2_lo),
            "time_log2_hi": float(log2_hi),
            "time_log2_claim_rational": f"{time_log2_claim.numerator}/{time_log2_claim.denominator}",
            "time_log2_claim_float": float(time_log2_claim),
            "prep_log2_claim_rational": f"{prep_log2_claim.numerator}/{prep_log2_claim.denominator}",
            "prep_log2_claim_float": float(prep_log2_claim),
            "w_zero_frac_of_run": float(w_zero_total / w_run_insns),
            "w_tab_frac_of_run": float(w_tab_init / w_run_insns),
            "w_barriers_frac_of_run": float(w_barriers / w_run_insns),
        },
    }


if __name__ == "__main__":
    res = compute_ledger()
    print(json.dumps(res, indent=2))
