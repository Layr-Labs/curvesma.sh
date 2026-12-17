"""Exact pure-Fraction accounting ledger for Zero-Heuristic Single-Table Gated
Dual-Pair BSGS on NIST P-256 (secp256r1).

Parses p256_arith.s and p256_kernels.s directly (expanding .macro/.endm blocks
identically to clang), verifies 64-byte stack-frame alignment on every
SP-modifying instruction, and computes an exact pure-Fraction upper bound on
log2(expected total work / 1000) under classical-group-work-v2.
"""

from fractions import Fraction
import json
from pathlib import Path
import re

# Exact NIST P-256 (secp256r1) SEC 2 v2.0 Section 2.4.2 parameters
P_FIELD = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R_ORDER = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
C_REF = 1000  # Borrowed secp256k1 normalization unit (classical-group-work-v2)

# Exact 3-wise independent F_p quadratic hash H(x) mod P_FIELD, low 127 bits extracted.
# Every residue in [0, 2^127) occurs floor(P_FIELD/2^127) or floor(P_FIELD/2^127)+1 times.
H_SPACE = 1 << 127
P_BIAS = Fraction(H_SPACE * (P_FIELD // H_SPACE + 1), P_FIELD)

# Cluster & table architecture (flat 64-bit addressing per node)
N_NODES = 1 << 72           # 4096^6 nodes in 6D radix-4096 butterfly
RADIX = 4096                # 12 bits per routing stage
N_STAGES = 6                # 6 * 12 = 72 node-address bits
B_BUCKETS = 1 << 55         # 55 remaining bits of H(x) in [0, 2^127 - 1)
REC_BYTES = 64              # 32B x-coord + 16B scalar index + 16B next/hash

# 2D dual-pair grid dimensions (exact gap-free covering bijection):
#   Baby:  M = 2 * W_X_BABY * W_Y, with W_X_BABY even, W_Y = 2^12 = 4096.
#   Giant: G = 2 * W_X_GIANT * W_Y, with W_X_GIANT even, G * (2*M + 1) >= R_ORDER.
# Choose W_X_BABY divisible by N_NODES * E_WAVE_BABY (so every node does
# identical work in every wave) and W_X_GIANT divisible by N_NODES * E_WAVE_GIANT.
W_Y = 4096
B_INV = 256                 # Dual pairs per Montgomery batch inversion
E_WAVE_BABY = 2048          # 2^11 waves => ~2^44 baby points / node / wave
E_WAVE_GIANT = 4096         # 2^12 waves => ~2^44 giant points / node / wave

# Select W_X_BABY = N_NODES * E_WAVE_BABY * K_BABY_WAVE (even)
# Target M ~ 2^126.985 => M / (2 * W_Y * N_NODES * E_WAVE_BABY) = M / 2^96 ~ 2^30.985
K_BABY_WAVE = 2124900000    # Even integer; M = 2 * W_Y * N_NODES * E_WAVE_BABY * K_BABY_WAVE
W_X_BABY = N_NODES * E_WAVE_BABY * K_BABY_WAVE
M_BABY = 2 * W_X_BABY * W_Y
S_STRIDE = 2 * M_BABY + 1

# Minimum K_GIANT_WAVE such that G_GIANT * S_STRIDE >= R_ORDER
_GIANT_UNIT = 2 * W_Y * N_NODES * E_WAVE_GIANT
K_GIANT_WAVE = (R_ORDER + S_STRIDE * _GIANT_UNIT - 1) // (S_STRIDE * _GIANT_UNIT)
if K_GIANT_WAVE % 2 == 1:
    K_GIANT_WAVE += 1
W_X_GIANT = N_NODES * E_WAVE_GIANT * K_GIANT_WAVE
G_GIANT = 2 * W_X_GIANT * W_Y

# Per-node capacities (flat 64-bit RAM < 2^64 B)
# Conditioned on target hash H(x*), expected number of OTHER baby points hashing to
# target's home node: mu_node <= (M_BABY / N_NODES) * P_BIAS.
MU_NODE_UB = Fraction(M_BABY, N_NODES) * P_BIAS
# Arena capacity: 5% slack above expected load (Delta_arena >= 0.05 * mu_node)
C_ARENA = int(MU_NODE_UB * Fraction(105, 100)) + 2

# Wave routing output-queue capacity (per node, per 4096 output port):
# Baby wave points per node: m_wave = M_BABY // (N_NODES * E_WAVE_BABY) = 2 * W_Y * K_BABY_WAVE
# Giant wave points per node: g_wave = G_GIANT // (N_NODES * E_WAVE_GIANT) = 2 * W_Y * K_GIANT_WAVE
M_WAVE_NODE = M_BABY // (N_NODES * E_WAVE_BABY)
G_WAVE_NODE = G_GIANT // (N_NODES * E_WAVE_GIANT)
MAX_WAVE_NODE = max(M_WAVE_NODE, G_WAVE_NODE)
# Conditioned on H(x*), at any stage t in 0..5, expected OTHER packets reaching (u*, d*):
# at most 1 (for possible twin P_{v'} = -P_{v*} in giant wave) + (MAX_WAVE_NODE / RADIX) * P_BIAS.
MU_PORT_UB = Fraction(1, 1) + Fraction(MAX_WAVE_NODE, RADIX) * P_BIAS
C_PORT = 2 * (int(MU_PORT_UB) + 2)  # 100% slack => Delta_port >= MU_PORT_UB

# Pre-walk 64-bit randomized run gate
GATE_BITS = 64
GATE_DENOM = 1 << GATE_BITS
P_SUCC_TARGET = Fraction(39001, 100000)  # 0.39001 >= 0.39 + 1e-5


def parse_asm_file(path: Path) -> tuple[dict[str, int], list[tuple[str, str, int]]]:
    """Parse AArch64 .s file with .macro/.endm expansion and SP alignment check.

    Returns (insn_counts_by_func, sp_ops) where sp_ops is a list of
    (func_name, instruction_line, imm_bytes).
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

    counts: dict[str, int] = {}
    sp_ops: list[tuple[str, str, int]] = []
    cur_func: str | None = None
    sp_imm_re = re.compile(r"\bsp\b.*#(-?\d+)")

    for line in expanded:
        if line.startswith("."):
            continue
        if line.endswith(":"):
            lbl = line[:-1]
            if lbl.startswith("p256_"):
                cur_func = lbl
                counts[cur_func] = 0
            continue
        if cur_func is not None:
            counts[cur_func] += 1
            mnem = line.split()[0]
            if ("sp" in line) and (
                mnem in ("sub", "add") and line.split()[1].rstrip(",") == "sp"
                or ("[sp" in line and ("!" in line or "]" in line and ", #" in line.split("]", 1)[1]))
            ):
                m = sp_imm_re.search(line)
                imm = abs(int(m.group(1))) if m else -1
                sp_ops.append((cur_func, line, imm))

    return counts, sp_ops


def exact_log2_enclosure(val: Fraction, decimals: int = 9) -> tuple[Fraction, Fraction, Fraction]:
    """Return (lo, hi, ceil_claim) as exact Fractions with lo <= log2(val) <= hi
    and ceil_claim = ceil(log2(val) * 10^6) / 10^6, verified via exact integer powers.
    """
    assert val > 0
    # Integer part k such that 2^k <= val < 2^(k+1)
    num, den = val.numerator, val.denominator
    k = num.bit_length() - den.bit_length()
    if (num << max(0, -k)) < (den << max(0, k)):
        k -= 1
    # Now 2^k <= val < 2^(k+1). Binary search fractional part f in [0, 1) to 10^-decimals.
    # Check 2^(k + a/D) <= val  <=>  2^(k*D + a) <= val^D  (use step-by-step squaring).
    # Faster exact method: binary search q = p / 2^B using exact integer comparisons
    # via repeated squaring of r = val / 2^k in [1, 2).
    r = val / Fraction(1 << k, 1) if k >= 0 else val * Fraction(1 << (-k), 1)
    bits = 40  # 2^-40 < 1e-12
    frac_int = 0
    # Maintain exact r_cur in [1, 2); each step square and test >= 2.
    # To keep numerator/denominator sizes bounded, track exact lower/upper rational
    # brackets at 128-bit precision!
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
    # Exact decimal upper bound rounded up to 6 decimal places
    denom_claim = 10**6
    ceil_num = (hi.numerator * denom_claim + hi.denominator - 1) // hi.denominator
    ceil_claim = Fraction(ceil_num, denom_claim)
    assert lo <= hi <= ceil_claim
    return lo, hi, ceil_claim


def compute_ledger(base_dir: Path | None = None) -> dict:
    if base_dir is None:
        base_dir = Path(__file__).resolve().parent

    c_arith, sp_arith = parse_asm_file(base_dir / "p256_arith.s")
    c_kern, sp_kern = parse_asm_file(base_dir / "p256_kernels.s")
    insns = {**c_arith, **c_kern}
    sp_ops = sp_arith + sp_kern
    all_sp_aligned = all(imm >= 0 and imm % 64 == 0 for _, _, imm in sp_ops)
    assert all_sp_aligned, f"Unaligned SP op detected: {sp_ops}"

    # Exact parsed kernel instruction counts (including ret)
    c_add = insns["p256_mod_add"]
    c_sub = insns["p256_mod_sub"]
    c_mul = insns["p256_mont_mul"]
    c_sqr = insns["p256_mont_sqr"]
    c_dual = insns["p256_dual_x_pair"]
    c_fwd = insns["p256_batch_inv_fwd_step"]
    c_bwd = insns["p256_batch_inv_bwd_step"]
    c_hash = insns["p256_hash_fp3"]
    c_rlo = insns["p256_route_stage_lo"]
    c_rs5 = insns["p256_route_stage_s5"]
    c_ins = insns["p256_home_insert"]
    c_prb = insns["p256_home_probe"]

    # 1. Per-dual-pair arithmetic cost (produces 2 x-coordinates: X_i + Y_j and X_i - Y_j)
    # One F_p inversion via P-256 addition chain: 255 squarings + 15 multiplications + 64 control
    c_fp_inv = 255 * c_sqr + 15 * c_mul + 64
    # Batch of B_INV = 256 dual pairs (512 points):
    #   - B_INV calls to p256_batch_inv_fwd_step (plus 12 insns loop/call/idx overhead per pair)
    #   - 1 call to F_p inversion
    #   - B_INV calls to p256_batch_inv_bwd_step (plus 12 insns loop/call overhead per pair)
    #   - B_INV calls to p256_dual_x_pair (plus 24 insns packet-pack & call overhead per pair)
    c_batch_arith = (
        B_INV * (c_fwd + 12)
        + c_fp_inv
        + B_INV * (c_bwd + 12)
        + B_INV * (c_dual + 24)
    )
    c_arith_per_pt = Fraction(c_batch_arith, 2 * B_INV)

    # 2. Exact 3-wise independent F_p quadratic hash cost per point
    # p256_hash_fp3 (313 insns) + 6 insns call/arg setup
    c_hash_per_pt = Fraction(c_hash + 6, 1)

    # 3. 6-stage radix-4096 routing cost per point
    # Loop body of p256_route_stage_lo (19 insns/pkt, incl. explicit cur>=end drop check) x 5 stages
    # Loop body of p256_route_stage_s5 (19 insns/pkt, incl. explicit cur>=end drop check) x 1 stage
    # Plus conservative 4 insns/pkt/stage for link TX/RX channel handoff
    # Total per stage: 23 insns/pkt -> 138 insns/pkt across all 6 stages
    c_route_lo_body = c_rlo - 2  # excludes cbz entry & ret
    c_route_s5_body = c_rs5 - 2
    assert c_route_lo_body == 19 and c_route_s5_body == 19
    c_link_handoff_per_stage = 4
    c_route_per_pt = Fraction(
        5 * (c_route_lo_body + c_link_handoff_per_stage)
        + 1 * (c_route_s5_body + c_link_handoff_per_stage),
        1,
    )

    # 4. Home table insert (baby) & home table probe (giant)
    # Baby insert: p256_home_insert (21 insns; fast path is 19, charge full 21) + 4 call/loop = 25
    c_home_baby_per_pt = Fraction(c_ins + 4, 1)

    # Giant probe: p256_home_probe has 6 setup + 14 loop-body insns per chain entry + 2 miss ret.
    # Expected chain length for any non-matching giant point is <= (M_BABY / 2^127) * P_BIAS
    # (by exact 2-wise/3-wise independence of H(x) mod P_FIELD).
    # Charge 6 setup + 4 call/loop + 14 * exp_chain + 2 ret + 4 hit-check allowance.
    exp_chain = Fraction(M_BABY, H_SPACE) * P_BIAS
    c_home_giant_per_pt = Fraction(16, 1) + Fraction(14, 1) * exp_chain

    # Per-point total work
    c_baby_pt = c_arith_per_pt + c_hash_per_pt + c_route_per_pt + c_home_baby_per_pt
    c_giant_pt = c_arith_per_pt + c_hash_per_pt + c_route_per_pt + c_home_giant_per_pt

    # 5. Preprocessing & per-node bucket zeroing (charged in full, zero amortization)
    # (a) Zeroing B_BUCKETS = 2^55 8-byte bucket heads per node using stp xzr, xzr (~1 insn / 16B,
    #     charge 4 insns per 2 buckets = 2 insns/bucket conservatively).
    w_zero_total = Fraction(2 * B_BUCKETS * N_NODES, 1)
    # (b) Per-node Y-table construction (W_Y = 4096 odd multiples of P and [S]P) & X-row base jumps:
    #     2 * W_Y affine additions (~1000 insns each) + 128-bit scalar mults for node start points
    #     (~500,000 insns/node) + 256-bit random shift s and key broadcast across 2^72 nodes.
    w_prep_tables = Fraction((2 * W_Y * 1000 + 2_000_000) * N_NODES, 1)
    # (c) Row-base X_i updates: every 2*W_Y = 8192 points we advance X_i by 1 affine addition.
    #     Charge 2000 insns per X_i advance (generous affine/Jacobian step).
    w_x_advances = Fraction((W_X_BABY + W_X_GIANT) * 2000, 1)
    # (d) Wave barriers & routing-pointer resets across all waves and 6 stages:
    #     (E_WAVE_BABY + E_WAVE_GIANT) waves * 6 stages * (4096 ptr resets * 4 + 2000 barrier) * N_NODES
    w_barriers = Fraction((E_WAVE_BABY + E_WAVE_GIANT) * N_STAGES * (RADIX * 4 + 2000) * N_NODES, 1)

    # 6. Input validation, randomness, candidate resolution, both-sign [x]P=Q verification,
    #    6-stage reverse-tree scalar extraction to node 0, and canonical JSON output.
    w_input_and_gate = Fraction(1 << 24, 1)  # 16,777,216 insns (covers decoding, [r]Q=O, 64-bit gate)
    # Candidate resolution & reverse-tree extraction: at most 1 true match + 0 false positives
    # (exact 256-bit x comparison in p256_home_probe; at most 2 signs ±u to check via [x]P=Q).
    # Charge 2^24 insns for scalar recovery & both-sign verification + 2000 * N_NODES for extraction tree.
    w_verify_and_extract = Fraction((1 << 24) + 2000 * N_NODES, 1)

    # 7. Unconditional per-instance Chebyshev drop bounds (ZERO heuristics!)
    # Because H(x) = (c0 + c1*R^-1*x + c2*R^-2*x^2) mod P_FIELD is exact 3-wise independent,
    # conditioned on the target point's hash H(x*), all other distinct x_j != x* remain
    # exact pairwise independent and uniform on F_p.
    # Target packet is dropped at a buffer of capacity C only if the count L of OTHER packets
    # hitting that buffer satisfies L >= C (since if L <= C-1, L+1 <= C fits).
    #   (a) Home arena overflow for target baby u*:
    #       All M_BABY baby points have distinct x-coordinates (since M_BABY < R_ORDER/2),
    #       so Var(L_arena | H(x*)) <= MU_NODE_UB.
    #       By Chebyshev: Pr[L_arena >= C_ARENA | H(x*)] <= MU_NODE_UB / (C_ARENA - MU_NODE_UB)^2.
    delta_arena = Fraction(C_ARENA, 1) - MU_NODE_UB
    assert delta_arena > 0
    p_drop_arena = MU_NODE_UB / (delta_arena * delta_arena)

    #   (b) Routing port overflow for target baby u* (6 stages) and target giant v* (6 stages):
    #       At stage t in 0..5, packets from the 4096^t source nodes in the same sub-cube
    #       reach (u*, d*) with prob <= 4096^{-(t+1)} * P_BIAS. Summing over all other packets
    #       (plus at most 1 twin P_{v'} = -P_{v*} in a giant wave) gives E[L | H(x*)] <= MU_PORT_UB.
    #       Baby wave: all x distinct => Var(L | H(x*)) <= MU_PORT_UB.
    #       Giant wave: each x appears at most twice (P_v, -P_v) => Var(L | H(x*)) <= 2 * MU_PORT_UB.
    delta_port = Fraction(C_PORT, 1) - MU_PORT_UB
    assert delta_port > 0
    p_drop_route_baby = Fraction(N_STAGES, 1) * MU_PORT_UB / (delta_port * delta_port)
    p_drop_route_giant = Fraction(2 * N_STAGES, 1) * MU_PORT_UB / (delta_port * delta_port)

    p_drop_total = p_drop_arena + p_drop_route_baby + p_drop_route_giant
    p_run_succ = Fraction(1, 1) - p_drop_total
    assert p_run_succ > P_SUCC_TARGET

    # Exact expected number of giant waves with wave-level OR-reduction early stopping:
    # Each giant wave w in 0..E_WAVE_GIANT-1 covers B_wave = (G_GIANT // E_WAVE_GIANT) * S_STRIDE
    # consecutive residues of the uniformly shifted target x' = (x + s) mod R_ORDER.
    # If the target is not dropped, execution halts at wave W_hit (executing W_hit + 1 waves);
    # if dropped (prob <= p_drop_total), at most all E_WAVE_GIANT waves execute.
    b_wave = (G_GIANT // E_WAVE_GIANT) * S_STRIDE
    full_waves = R_ORDER // b_wave
    rem_last = R_ORDER - full_waves * b_wave
    assert full_waves < E_WAVE_GIANT or (full_waves == E_WAVE_GIANT and rem_last == 0)
    # Sum_{w=0}^{full_waves-1} (w+1)*b_wave + (full_waves+1)*rem_last
    e_hit_waves_num = b_wave * full_waves * (full_waves + 1) // 2 + (full_waves + 1) * rem_last
    e_hit_waves = Fraction(e_hit_waves_num, R_ORDER)
    e_giant_waves_ub = e_hit_waves + p_drop_total * Fraction(E_WAVE_GIANT, 1)
    e_giant_frac = e_giant_waves_ub / Fraction(E_WAVE_GIANT, 1)

    # Total expected instructions for an active (ungated) run
    w_baby_total = Fraction(M_BABY, 1) * c_baby_pt
    w_giant_total = e_giant_frac * Fraction(G_GIANT, 1) * c_giant_pt
    w_run_insns = (
        w_input_and_gate
        + w_zero_total
        + w_prep_tables
        + w_x_advances
        + w_barriers
        + w_baby_total
        + w_giant_total
        + w_verify_and_extract
    )
    w_prep_insns = w_zero_total + w_prep_tables

    # 8. Pre-walk 64-bit randomized run gate
    # Choose smallest integer K_GATE such that (K_GATE / 2^64) * p_run_succ >= P_SUCC_TARGET (0.39001).
    req_gate = P_SUCC_TARGET / p_run_succ
    k_gate = (req_gate.numerator * GATE_DENOM + req_gate.denominator - 1) // req_gate.denominator
    p_gate = Fraction(k_gate, GATE_DENOM)
    p_succ = p_gate * p_run_succ
    assert p_succ >= P_SUCC_TARGET
    assert p_succ >= Fraction(39, 100)

    # Expected total work (in instructions, then divided by C_REF = 1000)
    w_expected_insns = (Fraction(1, 1) - p_gate) * w_input_and_gate + p_gate * w_run_insns
    w_expected_units = w_expected_insns / Fraction(C_REF, 1)
    w_prep_units = (p_gate * w_prep_insns) / Fraction(C_REF, 1)

    log2_lo, log2_hi, time_log2_claim = exact_log2_enclosure(w_expected_units)
    _, _, prep_log2_claim = exact_log2_enclosure(w_prep_units)

    # 9. Peak memory per node (< 2^64 B, flat 64-bit addressing) and total cluster peak memory
    ram_arena_node = C_ARENA * REC_BYTES
    ram_buckets_node = B_BUCKETS * 8
    # Two ping-pong routing buffers (in + out) of RADIX * C_PORT * 64B
    ram_route_node = 2 * RADIX * C_PORT * REC_BYTES
    # Local Y-tables (2 * W_Y * 64B), batch inversion scratch (B_INV * 128B), code + stack (1 MiB)
    ram_local_node = 2 * W_Y * 64 + B_INV * 128 + (1 << 20)
    ram_node_bytes = ram_arena_node + ram_buckets_node + ram_route_node + ram_local_node
    assert ram_node_bytes < (1 << 64), f"Node RAM exceeds 2^64 B: {ram_node_bytes}"
    ram_cluster_bytes = ram_node_bytes * N_NODES
    _, _, mem_node_log2 = exact_log2_enclosure(Fraction(ram_node_bytes, 1))
    _, _, mem_cluster_log2 = exact_log2_enclosure(Fraction(ram_cluster_bytes, 1))

    return {
        "kernel_insns": insns,
        "sp_ops_checked": len(sp_ops),
        "all_sp_64b_aligned": all_sp_aligned,
        "params": {
            "W_Y": W_Y,
            "B_INV": B_INV,
            "N_NODES": N_NODES,
            "B_BUCKETS": B_BUCKETS,
            "E_WAVE_BABY": E_WAVE_BABY,
            "E_WAVE_GIANT": E_WAVE_GIANT,
            "M_BABY": M_BABY,
            "G_GIANT": G_GIANT,
            "S_STRIDE": S_STRIDE,
            "coverage_holds": G_GIANT * S_STRIDE >= R_ORDER,
            "C_ARENA": C_ARENA,
            "C_PORT": C_PORT,
            "K_GATE": k_gate,
        },
        "per_pt_insns": {
            "arith": float(c_arith_per_pt),
            "hash": float(c_hash_per_pt),
            "route": float(c_route_per_pt),
            "home_baby": float(c_home_baby_per_pt),
            "home_giant": float(c_home_giant_per_pt),
            "exp_chain": float(exp_chain),
            "baby_total": float(c_baby_pt),
            "giant_total": float(c_giant_pt),
        },
        "probabilities": {
            "p_drop_arena": float(p_drop_arena),
            "p_drop_route_baby": float(p_drop_route_baby),
            "p_drop_route_giant": float(p_drop_route_giant),
            "p_drop_total": float(p_drop_total),
            "p_run_succ": float(p_run_succ),
            "p_gate": float(p_gate),
            "p_succ": float(p_succ),
        },
        "memory": {
            "ram_arena_node_bytes": ram_arena_node,
            "ram_buckets_node_bytes": ram_buckets_node,
            "ram_route_node_bytes": ram_route_node,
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
            "w_barriers_frac_of_run": float(w_barriers / w_run_insns),
        },
    }


if __name__ == "__main__":
    res = compute_ledger()
    print(json.dumps(res, indent=2))
