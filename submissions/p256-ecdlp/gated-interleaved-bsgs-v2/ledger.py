"""Exact pure-Fraction accounting ledger for Zero-Heuristic Interleaved
Dual-Table Dual-Pair BSGS on NIST P-256 (secp256r1).

Parses p256_arith.s and p256_kernels.s directly (expanding .macro/.endm blocks
identically to clang), verifies 64-byte stack-frame alignment on every
SP-modifying instruction, verifies pure ARMv8.0 scalar instructions (no SIMD,
no LS64, no x18), and computes an exact pure-Fraction upper bound on
log2(expected total work / 1000) under classical-group-work-v2.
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

# Exact 3-wise independent 8-chunk 32-bit simple tabulation hash h: {0..2^32-1}^8 -> {0,1}^128.
# Output is EXACTLY uniform on {0,1}^128 with ZERO modulus bias (P_BIAS = 1).
H_SPACE = 1 << 128
TAB_CHUNKS = 8
TAB_ENTRIES_PER_CHUNK = 1 << 32
TAB_ENTRY_BYTES = 16

# Cluster & table architecture (flat 64-bit addressing per node)
N_NODES = 1 << 72           # 2^36 x 2^36 2D row/column cluster
RADIX = 1 << 36             # 36 bits per routing stage
N_STAGES = 2                # 2 * 36 = 72 node-address bits
B_BUCKETS = 1 << 56         # Remaining 56 bits of 128-bit hash (h1 >> 8)
REC_BYTES = 64              # 32B x-coord + 16B scalar index + 16B next/hash

# 2D dual-pair grid dimensions (exact gap-free covering bijection):
#   Baby:  M = 2 * W_X * W_Y, with W_X even, W_Y = 2^12 = 4096.
#   Giant: G = 2 * W_X * W_Y = M, stride S = 2*M + 1, requiring G * S >= R_ORDER.
#   Interleaved across W_WAVES = 512 waves so each wave processes M/W_WAVES baby
#   points and G/W_WAVES giant points symmetrically across all N_NODES nodes.
W_Y = 4096
B_INV = 4096                # One full Y-row per Montgomery batch inversion
W_WAVES = 512               # 2^9 interleaved waves

# Minimum even K_WAVE such that M = G = 2 * W_Y * N_NODES * W_WAVES * K_WAVE
# satisfies G * (2*M + 1) >= R_ORDER.
_WAVE_UNIT = 2 * W_Y * N_NODES * W_WAVES
# Solve 2 * (_WAVE_UNIT * k)^2 + (_WAVE_UNIT * k) >= R_ORDER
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
# Arena capacity per table: 5% slack above expected load
C_ARENA = int(MU_NODE_GIANT_UB * Fraction(105, 100)) + 2

# Wave routing output-queue capacity (per node, per RADIX = 2^36 output port):
# Points per node per wave (for baby or giant half-wave): m_wave = 2 * W_Y * K_WAVE.
# Conditioned on h(x*), expected OTHER packets reaching (u*, d*) at stage t in {0, 1}:
#   Baby:  mu_port_b <= m_wave / RADIX
#   Giant: mu_port_g <= 1 + m_wave / RADIX
M_WAVE_NODE = M_BABY // (N_NODES * W_WAVES)
MU_PORT_BABY_UB = Fraction(M_WAVE_NODE, RADIX)
MU_PORT_GIANT_UB = Fraction(1, 1) + Fraction(M_WAVE_NODE, RADIX)
# 32x slack => Delta_port >= 31 * mu_port => Chebyshev drop < 1e-5 across all stages
C_PORT = 32 * (int(MU_PORT_GIANT_UB) + 2)

# Pre-walk 64-bit randomized run gate
GATE_BITS = 64
GATE_DENOM = 1 << GATE_BITS
P_SUCC_TARGET = Fraction(39001, 100000)  # 0.39001 >= 0.39 + 1e-5


def parse_asm_file(path: Path) -> tuple[dict[str, int], dict[str, int], list[tuple[str, str, int]]]:
    """Parse AArch64 .s file with .macro/.endm expansion, loop-body counts,
    SP alignment checks, and pure ARMv8.0 scalar register/opcode audit.

    Returns (func_counts, loop_counts, sp_ops).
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
    active_loop: str | None = None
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
                active_loop = None
            elif lbl.startswith("L_") and lbl.endswith("_loop"):
                active_loop = lbl
                loop_counts[active_loop] = 0
            continue
        if cur_func is not None:
            assert not forbidden_re.search(line), f"Forbidden ISA/reg in {cur_func}: {line}"
            func_counts[cur_func] += 1
            if active_loop is not None:
                loop_counts[active_loop] += 1
                # End loop count on backward branch to active_loop
                parts = line.split()
                if len(parts) >= 2 and parts[-1] == active_loop and parts[0].startswith("b"):
                    active_loop = None
                elif len(parts) >= 3 and parts[-1] == active_loop and parts[0] in ("cbz", "cbnz"):
                    active_loop = None
            mnem = line.split()[0]
            if ("sp" in line) and (
                (mnem in ("sub", "add") and line.split()[1].rstrip(",") == "sp")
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


def exact_interleaved_wave_expectations(p_drop_total: Fraction) -> tuple[Fraction, Fraction]:
    """Compute EXACT pure-Fraction upper bounds on:
      1. e_waves_ub: expected number of interleaved waves executed (out of W_WAVES)
      2. e_chain_weighted_ub: sum_{w=0}^{W_WAVES-1} Pr[wave w runs] * (expected chain len at wave w)

    Exact integer counting over all R_ORDER residues x' in {0, ..., R_ORDER - 1}:
    Under the bijection (u, v) -> (u - v*S_STRIDE) mod R_ORDER for
    (u, v) in {-M_BABY..M_BABY} x {1..G_GIANT}, the first R_ORDER integers in
    [M_BABY + 1, M_BABY + R_ORDER] cover {0, ..., R_ORDER - 1} exactly once.
    Wave w in {0, ..., W_WAVES - 1} brings cumulative baby coverage to
    M_w = (w + 1) * M_step and giant coverage to G_w = (w + 1) * G_step.
    If no target packet is dropped, the run halts at the end of wave w_hit
    where both |u*| <= M_{w_hit} and v* <= G_{w_hit} (for u* = 0, halting occurs
    even earlier at the giant wave containing v*, which is <= w_hit).
    """
    m_step = M_BABY // W_WAVES
    g_step = G_GIANT // W_WAVES
    # Number of full giant indices v in 1..v_full where all 2*M_BABY+1 u-values are in [0, R_ORDER)
    v_full = R_ORDER // S_STRIDE
    rem_u = R_ORDER - v_full * S_STRIDE  # residues in v = v_full + 1 (at most S_STRIDE - 1)
    assert v_full <= G_GIANT and (v_full < G_GIANT or rem_u == 0)

    # Exact count N_found(w) of residues x' in {0..R_ORDER-1} found by end of wave w
    # (ignoring drops). For v <= min(G_w, v_full), all u in [-M_w, M_w] count: (2*M_w + 1) per v.
    # For v = v_full + 1 (if G_w >= v_full + 1 and rem_u > 0), conservatively count 0 extra
    # (or exact subset of [-M_w, M_w] in the first rem_u offsets of [-M_BABY, M_BABY]).
    # Counting 0 extra for the partial last row is a strict LOWER bound on N_found(w),
    # hence a strict UPPER bound on Pr[wave w+1 runs] = 1 - N_found(w) / R_ORDER!
    e_waves_nodrop = Fraction(0, 1)
    e_weighted_other_load = Fraction(0, 1)
    prev_found = 0
    for w in range(W_WAVES):
        # Wave w runs (when no drop) iff not found by end of wave w-1
        prob_run_nodrop = Fraction(R_ORDER - prev_found, R_ORDER)
        prob_run_ub = min(Fraction(1, 1), prob_run_nodrop + p_drop_total)
        e_waves_nodrop += prob_run_nodrop
        # During wave w:
        #   - Baby half-wave w probes Table G which currently holds w * G_step giant points.
        #     Expected chain length per baby point = (w * G_step) / 2^128.
        #   - Giant half-wave w probes Table B which currently holds (w + 1) * M_step baby points.
        #     Expected chain length per giant point = ((w + 1) * M_step) / 2^128.
        # Average expected chain length across the (baby + giant) points of wave w:
        avg_chain_w = Fraction((2 * w + 1) * m_step, 2 * H_SPACE)
        e_weighted_other_load += prob_run_ub * avg_chain_w

        m_w = (w + 1) * m_step
        g_w = (w + 1) * g_step
        v_covered = min(g_w, v_full)
        prev_found = v_covered * (2 * m_w + 1)
        assert prev_found <= R_ORDER

    e_waves_ub = e_waves_nodrop + p_drop_total * Fraction(W_WAVES, 1)
    return e_waves_ub, e_weighted_other_load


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

    # Exact parsed kernel & loop-body instruction counts
    c_mul = insns["p256_mont_mul_lazy"]
    c_sqr = insns["p256_mont_sqr_lazy"]
    c_canon = insns["p256_canon_sub_p"]
    c_bfwd_total = insns["p256_batch_fwd_loop"]
    c_bfwd_loop = loops["L_bfwd_loop"]
    c_bbwd_total = insns["p256_batch_bwd_loop"]
    c_bbwd_loop = loops["L_bbwd_loop"]
    c_dxh_total = insns["p256_dual_x_hash_loop"]
    c_dxh_loop = loops["L_dxh_loop"]
    c_rs0_loop = loops["L_rs0_loop"]
    c_rs1_loop = loops["L_rs1_loop"]
    c_hip_total = insns["p256_home_insert_and_probe"]
    c_hip_loop = loops["L_hip_loop"]

    # 1. Fused per-point arithmetic + exact 3-wise 8-chunk tabulation hash cost
    # One F_p inversion via P-256 addition chain: 255 squarings + 15 multiplications + 1 canon + 64 control
    c_fp_inv = 255 * c_sqr + 15 * c_mul + c_canon + 64
    # One batch of B_INV = 4096 dual pairs (8192 points):
    #   - p256_batch_fwd_loop: (total - loop) prologue/epilogue + B_INV * loop
    #   - 1 F_p inversion (c_fp_inv)
    #   - p256_batch_bwd_loop: (total - loop) prologue/epilogue + B_INV * loop
    #   - p256_dual_x_hash_loop: (total - loop) prologue/epilogue + B_INV * loop
    #   - Plus 32 insns batch-driver call/setup overhead
    c_batch_arith_hash = (
        (c_bfwd_total - c_bfwd_loop) + B_INV * c_bfwd_loop
        + c_fp_inv
        + (c_bbwd_total - c_bbwd_loop) + B_INV * c_bbwd_loop
        + (c_dxh_total - c_dxh_loop) + B_INV * c_dxh_loop
        + 32
    )
    c_arith_hash_per_pt = Fraction(c_batch_arith_hash, 2 * B_INV)

    # 2. 2-stage radix-2^36 routing cost per point
    # Stage 0: L_rs0_loop (18 insns/pkt) + 4 insns/pkt link TX/RX handoff
    # Stage 1: L_rs1_loop (19 insns/pkt) + 4 insns/pkt link TX/RX handoff
    c_link_handoff = 4
    c_route_per_pt = Fraction((c_rs0_loop + c_link_handoff) + (c_rs1_loop + c_link_handoff), 1)

    # 3. Fused home insert + probe base cost per point (excluding chain-loop iterations)
    # p256_home_insert_and_probe total = 39 insns = 25 fixed (insert+probe setup/ret) + 14 loop.
    # Charge fixed part (c_hip_total - c_hip_loop) + 4 call/loop overhead + 2 hit-check allowance.
    c_home_fixed_per_pt = Fraction((c_hip_total - c_hip_loop) + 6, 1)
    c_home_chain_step = Fraction(c_hip_loop, 1)

    # Fixed per-point cost (before variable chain-probing term)
    c_pt_fixed = c_arith_hash_per_pt + c_route_per_pt + c_home_fixed_per_pt

    # 4. Unconditional per-instance Chebyshev drop bounds (ZERO heuristics!)
    # Simple tabulation over 8 x 32-bit chunks is exact 3-wise independent with zero bias.
    # Conditioned on target hash h(x*), all other distinct x_j != x* are exact pairwise
    # independent and uniform on {0,1}^128.
    delta_arena_b = Fraction(C_ARENA, 1) - MU_NODE_BABY_UB
    delta_arena_g = Fraction(C_ARENA, 1) - MU_NODE_GIANT_UB
    assert delta_arena_b > 0 and delta_arena_g > 0
    p_drop_arena_baby = MU_NODE_BABY_UB / (delta_arena_b * delta_arena_b)
    p_drop_arena_giant = Fraction(2, 1) * MU_NODE_GIANT_UB / (delta_arena_g * delta_arena_g)

    delta_port_b = Fraction(C_PORT, 1) - MU_PORT_BABY_UB
    delta_port_g = Fraction(C_PORT, 1) - MU_PORT_GIANT_UB
    assert delta_port_b > 0 and delta_port_g > 0
    p_drop_route_baby = Fraction(N_STAGES, 1) * MU_PORT_BABY_UB / (delta_port_b * delta_port_b)
    p_drop_route_giant = Fraction(2 * N_STAGES, 1) * MU_PORT_GIANT_UB / (delta_port_g * delta_port_g)

    p_drop_total = p_drop_arena_baby + p_drop_arena_giant + p_drop_route_baby + p_drop_route_giant
    p_run_succ = Fraction(1, 1) - p_drop_total
    assert p_run_succ > P_SUCC_TARGET

    # 5. Exact interleaved wave early-stopping & chain-length expectations
    e_waves_ub, e_chain_weighted_ub = exact_interleaved_wave_expectations(p_drop_total)
    e_wave_frac = e_waves_ub / Fraction(W_WAVES, 1)
    pts_per_wave_cluster = 2 * (M_BABY // W_WAVES)  # M_BABY/W_WAVES baby + G_GIANT/W_WAVES giant

    w_hot_fixed = e_waves_ub * Fraction(pts_per_wave_cluster, 1) * c_pt_fixed
    w_hot_chain = e_chain_weighted_ub * Fraction(pts_per_wave_cluster, 1) * c_home_chain_step
    w_hot_total = w_hot_fixed + w_hot_chain

    # 6. All non-hot costs charged in full (zero amortization)
    # (a) Zeroing TWO bucket arrays of B_BUCKETS = 2^56 8-byte pointers per node:
    #     Using 4x-unrolled stp xzr, xzr (6 insns / 8 buckets = 0.75 insns/bucket; charge 1 insn/bucket).
    w_zero_total = Fraction(2 * B_BUCKETS * N_NODES, 1)
    # (b) Tabulation table generation (8 * 2^32 random 128-bit entries) & 2-stage broadcast
    #     to all 2^72 nodes: charge 16 insns per 16-byte entry per node.
    w_tab_init = Fraction(16 * TAB_CHUNKS * TAB_ENTRIES_PER_CHUNK * N_NODES, 1)
    # (c) Per-node Y-tables (2 * W_Y affine additions) + node start-point scalar mults:
    w_prep_tables = Fraction((2 * W_Y * 1000 + 2_000_000) * N_NODES, 1)
    # (d) Row-base X_i affine updates (every 2*W_Y = 8192 points): charge 2000 insns/row.
    w_x_advances = e_wave_frac * Fraction((W_X_BABY + W_X_GIANT) * 2000, 1)
    # (e) Wave barriers (72-level binary tree across 2^72 nodes, 2000 insns/node/barrier)
    #     + routing port-pointer resets & TX/RX port scans (2 stages * RADIX = 2^36 ports * 16 insns/port, 2 half-waves/wave):
    w_barriers = e_waves_ub * Fraction(2 * (N_STAGES * RADIX * 16 + 2000) * N_NODES, 1)
    # (f) Input decoding, [r]Q=O validation, 64-bit gate, candidate verification (both signs),
    #     72-level binary-tree scalar extraction to node 0, and canonical JSON output:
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
    ram_route_bufs_node = 2 * RADIX * C_PORT * REC_BYTES
    ram_route_ptrs_node = RADIX * 16
    ram_tab_node = TAB_CHUNKS * TAB_ENTRIES_PER_CHUNK * TAB_ENTRY_BYTES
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
        "sp_ops_checked": len(sp_ops),
        "all_sp_64b_aligned": all_sp_aligned,
        "params": {
            "W_Y": W_Y,
            "B_INV": B_INV,
            "N_NODES": N_NODES,
            "RADIX": RADIX,
            "N_STAGES": N_STAGES,
            "B_BUCKETS": B_BUCKETS,
            "W_WAVES": W_WAVES,
            "K_WAVE": K_WAVE,
            "M_BABY": M_BABY,
            "G_GIANT": G_GIANT,
            "S_STRIDE": S_STRIDE,
            "coverage_holds": G_GIANT * S_STRIDE >= R_ORDER,
            "C_ARENA": C_ARENA,
            "C_PORT": C_PORT,
            "K_GATE": k_gate,
        },
        "per_pt_insns": {
            "arith_hash": float(c_arith_hash_per_pt),
            "route": float(c_route_per_pt),
            "home_fixed": float(c_home_fixed_per_pt),
            "eff_home_chain": float(w_hot_chain / (e_waves_ub * Fraction(pts_per_wave_cluster, 1))),
            "eff_total_per_pt": float(eff_c_pt),
            "e_wave_frac": float(e_wave_frac),
        },
        "probabilities": {
            "p_drop_arena_baby": float(p_drop_arena_baby),
            "p_drop_arena_giant": float(p_drop_arena_giant),
            "p_drop_route_baby": float(p_drop_route_baby),
            "p_drop_route_giant": float(p_drop_route_giant),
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
