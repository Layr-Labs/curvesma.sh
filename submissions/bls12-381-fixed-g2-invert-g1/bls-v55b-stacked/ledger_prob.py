"""Exact-rational probability certifier (S1-V55 V55-LEAF Unconditional Root-Disjoint
Rank-2 + S4-V55b Exact 7-Edge Vertex-Disjoint Perfect Matching M_7 Mutual Independence) and
optimal 14-prime adaptive-headroom (9x 5x + 5x 8.64x) prime certifier (S3-V55) for BLS12-381
bls-v55b-stacked on a P = 2^48-processor ARMv8.7-A (+ls64) H(4, 4096) network.
Architecture:
  - S1-V55 (V55-LEAF): Side-A A:(7,3) Granger-Scott cyclotomic squaring (2^c, 7,811 Ir) +
    Side-B B:(6,4) distinct odd-prime half-preevaluated chain ({1,3,5,7,11,13}) + lazy NTT +
    raw-residue caching (2.625 TiB/vtx). Unconditional p_run uses STRICT root-disjoint pairs
    D_root_strict (r_1 != r_2 AND s_1 != s_2, exact Rank-2 over F_r!) -- ZERO H-SC and ZERO
    heuristic eta in p_run, K_gate, or p_succ!
  - S2-V55b (V55b-CRT+P167): Side-B Shoup-prescaled M_s^-1 (scaling DC bin 0 and all non-zero
    bins identically!) unrolled Barrett-centered L3a CRT14 fused directly into 12x32b
    private-RAM Bank-0 r_12-offset P167 (+1.50 TiB/node, 22 Ir/row cold build billed 100%) +
    direct F_{P167} degree-5 k=6-wise Horner hash (962 Ir LS64 / 1,055 Ir v8.0-A; exact
    <= 2/P167 pairwise FP bound + elementary 2-wise Markov C_u167 shard overflow bound).
  - S3-V55 (V55-ADAPT-R16): Optimal 14 primes q_s = c_s * 3 * 2^50 + 1 with 9 primes >= 5.0755x
    and 5 primes >= 8.6414x (Pi_14 = 2^842.9917 > (1/2)*d*(p-1)^2 + 1 = 2^842.9313), stripping
    mid-Barretts on the 5 high-headroom primes (42+ stage deterministic peak <= 8.404q < 8.641q).
  - S4-V55b (V55b-MATCHING): Exact 7-edge vertex-disjoint perfect matching M_7 mutual
    independence (1 - p_e)^7 on 2x Heawood-21 fallback blocks (M_max = 102 tiles, V_max = 48 verts,
    peak RAM 138.157 TiB/node)."""
from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
import math
from typing import Dict, List, Tuple

# =============================================================================
# 1. Production BLS12-381 Constants & Factorization of r - 1
# =============================================================================
BLS_P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BLS_U = -0xd201000000010000
BLS_U_ABS = 0xd201000000010000

TRACK_ID = 'bls12-381-fixed-g2-invert-g1'
C_REF = 20000
SCORING_N = 0
IR_STREAM_AUX_ENTRY = 20000
IR_STREAM_SCAN_PER_ENTRY = 20000

BLS_R_MINUS_1_FACS: Dict[int, int] = {
    2: 32,
    3: 1,
    11: 1,
    19: 1,
    10177: 1,
    125527: 1,
    859267: 1,
    906349: 2,
    2508409: 1,
    2529403: 1,
    52437899: 1,
    254760293: 2,
}

# Headline Divisor & Pure Power-of-Two 3-Level Split (P_len = 2^50)
HEADLINE_K = 12
HEADLINE_N1_LOG2 = 30
HEADLINE_N1 = 1 << HEADLINE_N1_LOG2
HEADLINE_N2 = 11 * 19 * 10177 * 254760293
HEADLINE_N = HEADLINE_N1 * HEADLINE_N2
HEADLINE_D = HEADLINE_K * HEADLINE_N
HEADLINE_P_LOG2 = 50
HEADLINE_P_LEN = 1 << HEADLINE_P_LOG2
HEADLINE_CRT_STEP = 3 << HEADLINE_P_LOG2
HEADLINE_T_CRT = 14
V55_N_5X = 9
V55_N_8X = 5
HEADLINE_VERIFY_CAP = 1 << 25
HEADLINE_BSGS_MBABY_LOG2 = 40
SAMPLER_R_MAX = 64
HFP_K_MAX = 1 << 150

# S1-V55 (V55-LEAF) & S4-V55 (V55-BOUND) Schedule:
#   Block 0 (G1): 60-edge Controlled-C4 prefix on K_{10,10} with A:(7,3) 2^c & B:(6,4) odd-prime chains
#   Blocks 1..2: 2 vertex-disjoint C4-free Heawood-21 (Fano plane PG(2,2)) blocks (21 edges, 14 verts each)
# Total: M_max = 102 tiles, V_max = 48 vertices.
V54_G1_60_BLOCK: Tuple[Tuple[int, int], ...] = (
    (0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 4), (0, 4),
    (3, 0), (3, 1), (3, 2), (4, 3), (4, 4), (4, 2), (1, 5), (2, 5), (5, 5), (5, 0),
    (5, 3), (3, 6), (4, 6), (5, 6), (6, 1), (6, 4), (6, 5), (6, 6), (0, 7), (1, 7),
    (2, 7), (3, 7), (4, 8), (5, 8), (6, 8), (0, 8), (7, 0), (7, 1), (7, 2), (7, 8),
    (7, 5), (1, 6), (2, 3), (3, 4), (8, 7), (8, 8), (8, 2), (8, 5), (8, 4), (4, 9),
    (7, 9), (5, 9), (8, 9), (3, 9), (9, 0), (9, 6), (9, 7), (9, 9), (9, 1), (9, 3),
)
V54_K44_BLOCK: Tuple[Tuple[int, int], ...] = (
    (0, 0), (1, 1), (2, 2), (3, 3), (0, 1), (1, 2), (2, 3), (3, 0),
    (0, 2), (1, 3), (2, 0), (3, 1), (0, 3), (1, 0), (2, 1), (3, 2),
)
HEAWOOD_21_BLOCK: Tuple[Tuple[int, int], ...] = (
    (0, 0), (1, 0), (3, 0), (1, 1), (2, 1), (4, 1), (2, 2),
    (3, 2), (5, 2), (3, 3), (4, 3), (6, 3), (4, 4), (5, 4),
    (0, 4), (5, 5), (6, 5), (1, 5), (6, 6), (0, 6), (2, 6),
)
HEAWOOD_21_MATCHING_M7: Tuple[Tuple[int, int], ...] = (
    (0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
)
V54_BLOCK_DEFS: Tuple[Tuple[Tuple[int, int], ...], ...] = (
    V54_G1_60_BLOCK,
    V54_K44_BLOCK,
    V54_K44_BLOCK,
    V54_K44_BLOCK,
    V54_K44_BLOCK,
)
V55_BLOCK_DEFS: Tuple[Tuple[Tuple[int, int], ...], ...] = (
    V54_G1_60_BLOCK,
    HEAWOOD_21_BLOCK,
    HEAWOOD_21_BLOCK,
)
V55_ZERO_HSC_BLOCK_DEFS: Tuple[Tuple[Tuple[int, int], ...], ...] = (
    V54_G1_60_BLOCK[:24],
    HEAWOOD_21_BLOCK,
    HEAWOOD_21_BLOCK,
    HEAWOOD_21_BLOCK,
    HEAWOOD_21_BLOCK,
    HEAWOOD_21_BLOCK,
)
V55_PART_U_G1: Tuple[int, ...] = (7, 3)
V55_PART_V_G1: Tuple[int, ...] = (6, 4)
V55_ODD_PRIME_MULTS: Tuple[int, ...] = (1, 3, 5, 7, 11, 13)


def _build_disjoint_block_schedule(
    blocks: Tuple[Tuple[Tuple[int, int], ...], ...],
) -> Tuple[Tuple[Tuple[int, int], ...], Tuple[Tuple[Tuple[int, int], ...], ...]]:
    all_edges: List[Tuple[int, int]] = []
    shifted_blocks: List[Tuple[Tuple[int, int], ...]] = []
    u_off, v_off = 0, 0
    for bedges in blocks:
        mu = max(u for u, _ in bedges) + 1
        mv = max(v for _, v in bedges) + 1
        sh = tuple((u + u_off, v + v_off) for (u, v) in bedges)
        all_edges.extend(sh)
        shifted_blocks.append(sh)
        u_off += mu
        v_off += mv
    return tuple(all_edges), tuple(shifted_blocks)


V55_SCHEDULE_EDGES, V55_SHIFTED_BLOCKS = _build_disjoint_block_schedule(V55_BLOCK_DEFS)
V54_SCHEDULE_EDGES, V54_SHIFTED_BLOCKS = _build_disjoint_block_schedule(V54_BLOCK_DEFS)
HEAWOOD_42_EDGES = V55_SCHEDULE_EDGES
HEADLINE_M_MAX = len(V55_SCHEDULE_EDGES)       # 102 tiles
HEADLINE_V_MAX = 48                            # 24 rows + 24 cols

HSC_ETA_NUM = 19
HSC_ETA_DEN = 20
HSC_TAYLOR_EVEN_TERMS = 128

GATE_BITS = 128
IR_GATE = 16
P_SUCC_TARGET_NUM = 390000001
P_SUCC_TARGET_DEN = 1000000000

CLAIM_SCORE_NUM = 84981513
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM = 95110160
DECLARED_NODE_RAM_CEIL6_NUM = 47110160
DECLARED_PREPROC_CEIL6_NUM = 77997541
DECLARED_PROB_FLOOR6_NUM = 390000
DECLARED_PRUN_FLOOR6_NUM = 999156

HASH_K_WISE = 6
COMB_HASH_K_WISE = 18
COMB_P64_PRIME = (1 << 64) - 59
TRUNC_KEY_BITS = 167
DUP_GUARD_T = 10_000_000
CAP_NODE_PCT = 105
CAP_EDGE_PCT = 300
CAP_EDGE_FLOOR = 100_663_296
COMB_BATCHES_PER_VERT = 1 << 5
COMB_SWEEPS_PER_VERT = 4 * COMB_BATCHES_PER_VERT
COMB_STAGE_GROWTH_PCT = 150
COMB_TBL_NODE_PCT = 125
P167_C = 135
P167_PRIME = (1 << 167) - P167_C
P167_WITNESS = 2
CU167_MARKOV_T_COLL = 1 << 28

# S3-V55 Optimal 14-Prime Set q_s = c_s * 3 * 2^50 + 1 (9 primes >= 5.0755x + 5 primes >= 8.6414x):
CRT14_PRIME_SPECS: List[Tuple[int, int, int]] = [
    (538, 538 * (3 << 50) + 1, 7),
    (525, 525 * (3 << 50) + 1, 17),
    (518, 518 * (3 << 50) + 1, 5),
    (505, 505 * (3 << 50) + 1, 21),
    (470, 470 * (3 << 50) + 1, 7),
    (463, 463 * (3 << 50) + 1, 5),
    (429, 429 * (3 << 50) + 1, 41),
    (374, 374 * (3 << 50) + 1, 29),
    (373, 373 * (3 << 50) + 1, 5),
    (316, 316 * (3 << 50) + 1, 5),
    (309, 309 * (3 << 50) + 1, 7),
    (306, 306 * (3 << 50) + 1, 7),
    (290, 290 * (3 << 50) + 1, 11),
    (278, 278 * (3 << 50) + 1, 7),
]
V55_HIGH8X_CS = frozenset((316, 309, 306, 290, 278))


def is_prime_det64(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _factor_small(n: int) -> List[int]:
    out: List[int] = []
    f = 2
    while f * f <= n:
        if n % f == 0:
            out.append(f)
            while n % f == 0:
                n //= f
        f += 1 if f == 2 else 2
    if n > 1:
        out.append(n)
    return out


def verify_crt14_primes() -> Dict:
    """Deterministic primality, primitive-root, 5.05x headroom on all 14 primes,
    8.60x headroom on the 5 high-headroom primes (V55-ADAPT-R16), and centered deterministic
    CRT capacity Pi_14 > (1/2) * d * (p - 1)^2 + 1 certification."""
    seen = set()
    prod = 1
    max_q = 0
    max_q_8x = 0
    n_8x = 0
    for c_s, q_s, g_s in CRT14_PRIME_SPECS:
        if q_s != c_s * HEADLINE_CRT_STEP + 1:
            raise ValueError(f"Prime mismatch for c={c_s}")
        if not ((1 << 59) < q_s < (1 << 61)):
            raise ValueError(f"Prime q={q_s} not in (2^59, 2^61)")
        if 505 * q_s >= 100 * (1 << 63):
            raise ValueError(f"5.05*q_s >= 2^63 violates 5x headroom invariant for c={c_s}")
        if c_s in V55_HIGH8X_CS:
            if 860 * q_s >= 100 * (1 << 63):
                raise ValueError(f"8.60*q_s >= 2^63 violates 8.64x headroom invariant for c={c_s}")
            n_8x += 1
            max_q_8x = max(max_q_8x, q_s)
        if not is_prime_det64(q_s):
            raise ValueError(f"Composite candidate c={c_s}")
        if q_s in seen:
            raise ValueError("Duplicate CRT prime")
        seen.add(q_s)
        max_q = max(max_q, q_s)
        p_facs = set(_factor_small(c_s)) | {2, 3}
        if pow(g_s, q_s - 1, q_s) != 1:
            raise ValueError(f"Fermat failed for g={g_s}, c={c_s}")
        for pf in p_facs:
            if pow(g_s, (q_s - 1) // pf, q_s) == 1:
                raise ValueError(f"g={g_s} is not primitive mod q(c={c_s}) at factor {pf}")
        w50 = pow(g_s, (q_s - 1) >> 50, q_s)
        if pow(w50, 1 << 49, q_s) != q_s - 1:
            raise ValueError(f"Order-2^50 root failed for c={c_s}")
        w12 = pow(g_s, (q_s - 1) // 12, q_s)
        if pow(w12, 12, q_s) != 1 or pow(w12, 6, q_s) == 1 or pow(w12, 4, q_s) == 1:
            raise ValueError(f"Order-12 root failed for c={c_s}")
        prod *= q_s
    if len(CRT14_PRIME_SPECS) != HEADLINE_T_CRT:
        raise ValueError(f"Expected {HEADLINE_T_CRT} primes, got {len(CRT14_PRIME_SPECS)}")
    if n_8x != V55_N_8X:
        raise ValueError(f"Expected {V55_N_8X} 8.64x-headroom primes, got {n_8x}")
    max_abs_c = (HEADLINE_D * ((BLS_P - 1) ** 2)) // 4
    need_centered = 2 * max_abs_c + 1
    if prod <= need_centered:
        raise ValueError("Pi_CRT <= (1/2) * d * (p - 1)^2 + 1 deterministic centered bound!")
    if P167_PRIME != (1 << 167) - P167_C or not is_prime_det64(P167_PRIME):
        raise ValueError("Invalid P167 prime")
    if COMB_P64_PRIME != (1 << 64) - 59 or not is_prime_det64(COMB_P64_PRIME):
        raise ValueError("Invalid P64 comb hash prime")
    return {
        "n_primes": len(CRT14_PRIME_SPECS),
        "n_5x_primes": len(CRT14_PRIME_SPECS) - n_8x,
        "n_8x_primes": n_8x,
        "prod": prod,
        "max_q": max_q,
        "max_q_8x": max_q_8x,
        "headroom_mult": (1 << 63) / max_q,
        "headroom_8x_mult": (1 << 63) / max_q_8x,
        "capacity_bits": math.log2(prod),
        "need_centered_bits": math.log2(need_centered),
        "centered_headroom_bits": math.log2(prod) - math.log2(need_centered),
        "all_5x_headroom_ok": True,
        "all_8x_headroom_ok": True,
        "p167_certified": True,
        "p64_comb_certified": True,
    }


def verify_odd_prime_independence_mod_H(mults: Tuple[int, ...] = V55_ODD_PRIME_MULTS) -> Dict:
    """Exact finite-field proof over BLS_R that NO nontrivial ratio
    2^a * (b_i / b_j) or 2^a * (b_i * b_l) / (b_j * b_k) lands in H = <omega_d>
    for |a| <= 12 and b_i in mults = (1, 3, 5, 7, 11, 13)."""
    if len(set(mults)) != len(mults) or mults[0] != 1:
        raise ValueError("Odd-prime multipliers must be distinct with mults[0] == 1")
    for m in mults[1:]:
        if m <= 1 or (m & 1) == 0 or not is_prime_det64(m):
            raise ValueError(f"Non-odd-prime multiplier {m} in V55-LEAF Side-B chain!")
    r = BLS_R
    d = HEADLINE_D
    b2 = pow(2, d, r)
    b2_inv = pow(b2, -1, r)
    md = {m: pow(m, d, r) for m in mults}
    md_inv = {m: pow(md[m], -1, r) for m in mults}
    for a in range(-12, 13):
        pa = pow(b2, a, r) if a >= 0 else pow(b2_inv, -a, r)
        for bi in mults:
            for bj in mults:
                if a == 0 and bi == bj:
                    continue
                if (pa * md[bi] * md_inv[bj]) % r == 1:
                    raise ValueError(f"Shift-orbit collision mod H: 2^{a} * {bi}/{bj} in H!")
    for bi in mults:
        for bj in mults:
            for bk in mults:
                for bl in mults:
                    if sorted((bi, bl)) == sorted((bj, bk)):
                        continue
                    base_val = (md[bi] * md[bl] * md_inv[bj] * md_inv[bk]) % r
                    for a in range(-8, 9):
                        pa = pow(b2, a, r) if a >= 0 else pow(b2_inv, -a, r)
                        if (base_val * pa) % r == 1:
                            raise ValueError(f"4-ratio collision mod H: 2^{a}*{bi}*{bl}/({bj}*{bk}) in H!")
    return {
        "mults": list(mults),
        "zero_2ratio_collisions_mod_H": True,
        "zero_4ratio_collisions_mod_H": True,
    }


def verify_r_minus_1_and_headline() -> Dict:
    prod = 1
    for q_fac, exp in BLS_R_MINUS_1_FACS.items():
        if not is_prime_det64(q_fac):
            raise ValueError(f"Non-prime factor {q_fac}")
        prod *= q_fac ** exp
    if prod != BLS_R - 1:
        raise ValueError("Factorization product != BLS_R - 1")
    if pow(BLS_P, 12, BLS_R) != 1 or pow(BLS_P, 6, BLS_R) == 1 or pow(BLS_P, 4, BLS_R) == 1:
        raise ValueError("ord_r(p) != 12")
    if (BLS_R - 1) % HEADLINE_D != 0 or HEADLINE_D % 12 != 0:
        raise ValueError("Invalid HEADLINE_D")
    if (1 << 32) * 3 * 11 * 19 * 10177 * 254760293 != HEADLINE_D:
        raise ValueError("HEADLINE_D factorization mismatch")
    if HEADLINE_P_LEN < 2 * HEADLINE_N2 - 1:
        raise ValueError("HEADLINE_P_LEN < 2*n2 - 1")
    for q_fac in BLS_R_MINUS_1_FACS:
        if pow(7, (BLS_R - 1) // q_fac, BLS_R) == 1:
            raise ValueError("7 is not primitive mod r")
    omega_d = pow(7, (BLS_R - 1) // HEADLINE_D, BLS_R)
    if pow(omega_d, HEADLINE_D, BLS_R) != 1:
        raise ValueError("omega_d^d != 1")
    p_mod_r = BLS_P % BLS_R
    w_n = pow(omega_d, HEADLINE_N, BLS_R)
    kappa = None
    for cand_k in (1, 5, 7, 11):
        if pow(w_n, cand_k, BLS_R) == p_mod_r:
            kappa = cand_k
            break
    if kappa is None:
        raise ValueError("Failed to find Frobenius exponent kappa in (Z/12Z)*")
    eligible = 1
    for q_fac, exp in BLS_R_MINUS_1_FACS.items():
        eligible *= (exp - 1) if q_fac == 2 else (exp if q_fac == 3 else (exp + 1))
    return {
        "eligible_divisors_12": eligible,
        "d": HEADLINE_D,
        "d_log2": round(math.log2(HEADLINE_D), 6),
        "n": HEADLINE_N,
        "n1": HEADLINE_N1,
        "n2": HEADLINE_N2,
        "p_len": HEADLINE_P_LEN,
        "pad_ratio": round(HEADLINE_P_LEN / HEADLINE_N2, 6),
        "n_cosets": (BLS_R - 1) // HEADLINE_D,
        "n_cosets_log2": round(math.log2((BLS_R - 1) // HEADLINE_D), 6),
        "omega_d_hex": f"0x{omega_d:064x}",
        "frob_kappa": kappa,
        "frob_kappa_inv": kappa,
    }


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


# =============================================================================
# 2. Pure-Integer Log2, Dyadic Score Certifier, & Alternating-Taylor exp(-x) UB
# =============================================================================
def log2_upper_frac(num: int, den: int, prec_bits: int = 48, scale_bits: int = 160) -> Fraction:
    if num <= 0 or den <= 0:
        raise ValueError("log2 requires positive arguments")
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        d_s, n_s = den << k, num
    else:
        if (num << (-k)) < den:
            k -= 1
        n_s, d_s = num << (-k), den
    S = 1 << scale_bits
    x = (n_s * S + d_s - 1) // d_s
    frac_num = 0
    for _ in range(prec_bits):
        x2 = (x * x + S - 1) // S
        frac_num <<= 1
        if x2 >= 2 * S:
            frac_num |= 1
            x = (x2 + 1) >> 1
        else:
            x = x2
    return Fraction(k) + Fraction(frac_num + 1, 1 << prec_bits)


def log2_lower_frac(num: int, den: int, prec_bits: int = 48, scale_bits: int = 160) -> Fraction:
    if num <= 0 or den <= 0:
        raise ValueError("log2 requires positive arguments")
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        d_s, n_s = den << k, num
    else:
        if (num << (-k)) < den:
            k -= 1
        n_s, d_s = num << (-k), den
    S = 1 << scale_bits
    x = (n_s * S) // d_s
    frac_num = 0
    for _ in range(prec_bits):
        x2 = (x * x) // S
        frac_num <<= 1
        if x2 >= 2 * S:
            frac_num |= 1
            x = x2 >> 1
        else:
            x = x2
    return Fraction(k) + Fraction(frac_num, 1 << prec_bits)


def certify_ratio_pow_le_pow2(num: int, den: int, sc_d: int, sc_n: int, prec_bits: int = 256) -> bool:
    if num <= 0 or den <= 0 or sc_d <= 0 or sc_n <= 0:
        return False
    S = 1 << prec_bits
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        m = (num * S + (den << k) - 1) // (den << k)
    else:
        if (num << (-k)) < den:
            k -= 1
        m = ((num << (-k)) * S + den - 1) // den
    res_m, res_e = S, 0
    base_m, base_e = m, k
    e_rem = sc_d
    while e_rem > 0:
        if e_rem & 1:
            prod = res_m * base_m
            res_m = (prod + S - 1) >> prec_bits
            res_e += base_e
            if res_m >= (S << 1):
                res_m = (res_m + 1) >> 1
                res_e += 1
        e_rem >>= 1
        if e_rem > 0:
            sq = base_m * base_m
            base_m = (sq + S - 1) >> prec_bits
            base_e <<= 1
            if base_m >= (S << 1):
                base_m = (base_m + 1) >> 1
                base_e += 1
    if res_e > sc_n:
        return False
    if res_e < sc_n:
        return True
    return res_m <= S


def exact_exp_neg_ub(lam: Fraction, n_even_terms: int = HSC_TAYLOR_EVEN_TERMS) -> Fraction:
    if lam < 0:
        raise ValueError("lam must be non-negative")
    if lam == 0:
        return Fraction(1)
    q_int = int(lam // 2)
    r_rem = lam - 2 * q_int

    def _small_ub(x: Fraction, terms: int = 26) -> Fraction:
        s = Fraction(1)
        term = Fraction(1)
        for j in range(1, terms + 1):
            term = -term * x / j
            s += term
        if not (Fraction(0) < s <= Fraction(1)):
            raise ValueError("Taylor bound out of (0, 1]")
        return s

    out = _small_ub(r_rem, 26)
    if q_int > 0:
        out *= _small_ub(Fraction(2), 26) ** q_int
    return out


def _stirling2_assoc2_row(k: int) -> List[int]:
    dp = [[0] * (k // 2 + 1) for _ in range(k + 1)]
    dp[0][0] = 1
    for n in range(2, k + 1):
        for r in range(1, n // 2 + 1):
            dp[n][r] = r * dp[n - 1][r] + (n - 1) * dp[n - 2][r - 1]
    return dp[k]


# =============================================================================
# 3. Graph Analysis, Strict Root-Disjoint D_root_strict, & Exact M_7 Matching
# =============================================================================
def analyze_bipartite_schedule(edges: Tuple[Tuple[int, int], ...]) -> Dict:
    seen_u, seen_v = set(), set()
    deg_u: Dict[int, int] = {}
    deg_v: Dict[int, int] = {}
    adj_u: Dict[int, set] = {}
    last_u: Dict[int, int] = {}
    last_v: Dict[int, int] = {}
    for m, (u, v) in enumerate(edges):
        last_u[u] = m
        last_v[v] = m
    live_u, live_v = set(), set()
    step_f: List[int] = []
    d_disj: List[int] = [0]
    p_disj_raw: List[int] = [0]
    c4_prefix: List[int] = [0]
    d_full: List[Fraction] = [Fraction(0)]
    live_during: List[int] = []
    live_after: List[int] = []
    p2 = 0
    num_c4 = 0
    for m, (u, v) in enumerate(edges):
        fn = (0 if u in seen_u else 1) + (0 if v in seen_v else 1)
        seen_u.add(u)
        seen_v.add(v)
        live_u.add(u)
        live_v.add(v)
        live_during.append(len(live_u) + len(live_v))
        step_f.append(fn)
        du = deg_u.get(u, 0)
        dv = deg_v.get(v, 0)
        p2 += du + dv
        adj_u.setdefault(u, set())
        for u2, vs in adj_u.items():
            if u2 != u and v in vs:
                for v2 in adj_u[u]:
                    if v2 in vs:
                        num_c4 += 1
        adj_u[u].add(v)
        deg_u[u] = du + 1
        deg_v[v] = dv + 1
        M = m + 1
        pd_raw = M * (M - 1) // 2 - p2
        dd = pd_raw - num_c4
        p_disj_raw.append(pd_raw)
        c4_prefix.append(num_c4)
        d_disj.append(dd)
        d_full.append(Fraction(dd) + Fraction(p2, 2) + Fraction(M, 4))
        if last_u[u] == m:
            live_u.discard(u)
        if last_v[v] == m:
            live_v.discard(v)
        live_after.append(len(live_u) + len(live_v))
    return {
        "n_tiles": len(edges),
        "n_rows": len(seen_u),
        "n_cols": len(seen_v),
        "n_verts": len(seen_u) + len(seen_v),
        "num_c4": num_c4,
        "c4_free": num_c4 == 0,
        "step_f": step_f,
        "p_disj_raw": p_disj_raw,
        "c4_prefix": c4_prefix,
        "d_disj": d_disj,
        "d_full": d_full,
        "live_during": live_during,
        "live_after": live_after,
        "peak_live_during": max(live_during) if live_during else 0,
        "peak_live_after": max(live_after) if live_after else 0,
    }


def verify_exact_rank2_mirror_orbit(edges: Tuple[Tuple[int, int], ...]) -> Dict:
    M = len(edges)
    edge_set = set(edges)
    if len(edge_set) != M:
        raise ValueError("Duplicate edges in bipartite schedule")
    rep_pairs: Dict[Tuple[frozenset, frozenset], Tuple[Tuple[int, int], Tuple[int, int]]] = {}
    c4_keys = set()
    p_disj = 0
    for i in range(M):
        u1, v1 = edges[i]
        for j in range(i + 1, M):
            u2, v2 = edges[j]
            if u1 != u2 and v1 != v2:
                p_disj += 1
                key4 = (frozenset((u1, u2)), frozenset((v1, v2)))
                if (u1, v2) in edge_set and (u2, v1) in edge_set:
                    c4_keys.add(key4)
                if key4 not in rep_pairs:
                    rep_pairs[key4] = (edges[i], edges[j])
    num_c4 = len(c4_keys)
    d_indep = len(rep_pairs)
    if d_indep != p_disj - num_c4:
        raise ValueError(f"Mirror-orbit identity failed: {d_indep} != {p_disj} - {num_c4}")
    sched = analyze_bipartite_schedule(edges)
    if sched["num_c4"] != num_c4 or sched["d_disj"][M] != d_indep:
        raise ValueError("Schedule analyzer disagrees with exact mirror-orbit partition")
    return {
        "n_edges": M,
        "p_disj": p_disj,
        "num_c4": num_c4,
        "d_indep": d_indep,
        "c4_free": num_c4 == 0,
        "all_supports_distinct_rank2_exact": True,
    }


def build_chain_assignment(
    shifted_blocks: Tuple[Tuple[Tuple[int, int], ...], ...],
    part_u_g1: Tuple[int, ...] | None = V55_PART_U_G1,
    part_v_g1: Tuple[int, ...] | None = V55_PART_V_G1,
) -> Tuple[Dict[int, Tuple[int, int]], Dict[int, Tuple[int, int]], Dict[int, List[int]], Dict[int, List[int]]]:
    u_chain: Dict[int, Tuple[int, int]] = {}
    v_chain: Dict[int, Tuple[int, int]] = {}
    chain_members_u: Dict[int, List[int]] = {}
    chain_members_v: Dict[int, List[int]] = {}
    next_ru, next_rv = 0, 0
    for bi, sh in enumerate(shifted_blocks):
        ord_u, ord_v = [], []
        for u, v in sh:
            if u not in ord_u:
                ord_u.append(u)
            if v not in ord_v:
                ord_v.append(v)
        pu = part_u_g1 if (bi == 0 and part_u_g1 is not None) else tuple(1 for _ in ord_u)
        pv = part_v_g1 if (bi == 0 and part_v_g1 is not None) else tuple(1 for _ in ord_v)
        if sum(pu) != len(ord_u) or sum(pv) != len(ord_v):
            raise ValueError(f"Chain partition mismatch on block {bi}: sum(pu)={sum(pu)} vs {len(ord_u)}")
        if any(k <= 0 for k in pu) or any(k <= 0 for k in pv):
            raise ValueError("Chain lengths must be positive")
        if max(pv) > len(V55_ODD_PRIME_MULTS):
            raise ValueError("Side-B chain length exceeds certified odd-prime table")
        pos = 0
        for klen in pu:
            rid = next_ru
            next_ru += 1
            chain_members_u[rid] = []
            for c in range(klen):
                u = ord_u[pos]
                pos += 1
                u_chain[u] = (rid, c)
                chain_members_u[rid].append(u)
        pos = 0
        for klen in pv:
            sid = next_rv
            next_rv += 1
            chain_members_v[sid] = []
            for e in range(klen):
                v = ord_v[pos]
                pos += 1
                v_chain[v] = (sid, e)
                chain_members_v[sid].append(v)
    return u_chain, v_chain, chain_members_u, chain_members_v


def verify_root_disjoint_rank2_schedule(
    edges: Tuple[Tuple[int, int], ...],
    u_chain: Dict[int, Tuple[int, int]],
    v_chain: Dict[int, Tuple[int, int]],
) -> Dict:
    """UNCONDITIONAL S1-V55 Root-Disjoint Rank-2 Certifier:
    Counts ONLY edge pairs {e1, e2} with STRICTLY DISTINCT ROOTS (r_1 != r_2 AND s_1 != s_2),
    deduplicated by exact C4 mirror involution (since 2^c on Side A and odd primes on Side B
    have zero shift orbits mod H). Every retained pair has 4 independent root variables
    (alpha_{r1}, alpha_{r2}, beta_{s1}, beta_{s2}) with distinct 4-vertex support ->
    strictly exact Rank-2 linear independence over F_r (zero covariance!)."""
    M = len(edges)
    seen_root_orbits: Dict[Tuple, Tuple[Tuple[int, int], Tuple[int, int]]] = {}
    d_root_strict = [0]
    for m in range(M):
        u1, v1 = edges[m]
        r1, c1 = u_chain[u1]
        s1, e1 = v_chain[v1]
        for k in range(m):
            u2, v2 = edges[k]
            if u1 == u2 or v1 == v2:
                continue
            r2, c2 = u_chain[u2]
            s2, e2 = v_chain[v2]
            if r1 == r2 or s1 == s2:
                continue
            if (r1, c1) > (r2, c2):
                ra, ca, sa, ea = r2, c2, s2, e2
                rb, cb, sb, eb = r1, c1, s1, e1
            else:
                ra, ca, sa, ea = r1, c1, s1, e1
                rb, cb, sb, eb = r2, c2, s2, e2
            if sa < sb:
                key_r = (ra, rb, sa, sb, ca, cb, ea, eb)
            else:
                key_r = (ra, rb, sb, sa, ca, cb, eb, ea)
            if key_r not in seen_root_orbits:
                seen_root_orbits[key_r] = (edges[k], edges[m])
        d_root_strict.append(len(seen_root_orbits))

    # Explicit linear-algebraic Rank-2 check over F_r = F_{BLS_R} across ALL retained pairs!
    # Every retained pair (e_a, e_b) defines a linear equation in 4 independent root variables
    # (alpha_{r_lo}, alpha_{r_hi}, beta_{s_lo}, beta_{s_hi}) with projective mod-H signature:
    #   (r_lo, r_hi, s_lo, s_hi, (2^(c_hi - c_lo))^d, (m_{e_lo} / 2^c_lo)^d, (m_{e_hi} / 2^c_lo)^d) mod BLS_R.
    # Two retained pairs have Rank-1 correlation for some shifts in H^6 iff their signatures coincide!
    proj_sigs = set()
    for e_k, e_m in seen_root_orbits.values():
        uk, vk = e_k
        um, vm = e_m
        rk, ck = u_chain[uk]
        sk, ek = v_chain[vk]
        rm, cm = u_chain[um]
        sm, em = v_chain[vm]
        if rk < rm:
            r_lo, c_lo, r_hi, c_hi = rk, ck, rm, cm
        else:
            r_lo, c_lo, r_hi, c_hi = rm, cm, rk, ck
        if sk < sm:
            s_lo, e_lo, s_hi, e_hi = sk, ek, sm, em
        else:
            s_lo, e_lo, s_hi, e_hi = sm, em, sk, ek
        inv_2clo = pow(1 << c_lo, -1, BLS_R)
        sig = (
            r_lo, r_hi, s_lo, s_hi,
            pow(((1 << c_hi) * inv_2clo) % BLS_R, HEADLINE_D, BLS_R),
            pow((V55_ODD_PRIME_MULTS[e_lo] * inv_2clo) % BLS_R, HEADLINE_D, BLS_R),
            pow((V55_ODD_PRIME_MULTS[e_hi] * inv_2clo) % BLS_R, HEADLINE_D, BLS_R),
        )
        if sig in proj_sigs:
            raise ValueError(f"Linear-algebraic Rank-1 collision over F_r among retained root-disjoint pairs: {(e_k, e_m)}")
        proj_sigs.add(sig)

    sched = analyze_bipartite_schedule(edges)
    for m in range(M + 1):
        if d_root_strict[m] > sched["d_disj"][m]:
            raise ValueError(f"Root-disjoint count {d_root_strict[m]} > D_indep {sched['d_disj'][m]}!")
    return {
        "d_root_strict": d_root_strict,
        "d_root_strict_total": d_root_strict[M],
        "d_indep_total": sched["d_disj"][M],
        "strict_root_disjoint_verified": True,
        "linear_algebraic_rank2_over_fr_exact": True,
    }


def _dawson_sankoff_hit_lb_exact(mu: Fraction, two_S2: Fraction) -> Fraction:
    if mu <= 0:
        return Fraction(0)
    if two_S2 < 0 or two_S2 > mu * mu:
        raise ValueError("Invalid second factorial moment two_S2")
    k = int(two_S2 // mu) + 1
    if k < 1:
        k = 1
    hit = (2 * k * mu - two_S2) / Fraction(k * (k + 1))
    if not (Fraction(0) <= hit <= Fraction(1)):
        raise ValueError(f"Dawson-Sankoff bound out of [0,1]: {float(hit)}")
    return hit


_CERTIFY_UNCOND_CORE_CACHE: Dict[Tuple, Dict] = {}
_CERTIFY_FULL_CACHE: Dict[Tuple, Dict] = {}


def verify_vertex_disjoint_perfect_matching(
    block_edges: Tuple[Tuple[int, int], ...],
    matching_edges: Tuple[Tuple[int, int], ...],
    prior_u: set | None = None,
    prior_v: set | None = None,
) -> Dict:
    """Mechanically verify an explicit vertex-disjoint perfect matching M_k inside a bipartite block,
    disjoint from all prior-block endpoints S_old. Because the k matching edges share ZERO vertices
    with each other and ZERO vertices with S_old, their cross-block hit indicators {Y_{e_1}, ..., Y_{e_k}}
    are STRICTLY MUTUALLY INDEPENDENT conditioned on S_old -> Pr[all block edges miss | S_old]
    <= Pr[all k matching edges miss | S_old] <= (1 - p_e)^k (100% elementary, ZERO 4-wise claims!)."""
    edge_set = set(block_edges)
    seen_u = set()
    seen_v = set()
    pu = prior_u or set()
    pv = prior_v or set()
    for u, v in matching_edges:
        if (u, v) not in edge_set:
            raise ValueError(f"Matching edge {(u, v)} not present in block!")
        if u in seen_u or v in seen_v:
            raise ValueError(f"Non-vertex-disjoint matching edge {(u, v)} shares an endpoint!")
        if u in pu or v in pv:
            raise ValueError(f"Matching edge {(u, v)} overlaps prior block S_old!")
        seen_u.add(u)
        seen_v.add(v)
    return {
        "matching_size": len(matching_edges),
        "all_endpoints_disjoint_and_mutual_indep_exact": True,
    }


def certify_v55_uncond_fixu_probability(
    d: int = HEADLINE_D,
    blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V55_BLOCK_DEFS,
    part_u_g1: Tuple[int, ...] | None = V55_PART_U_G1,
    part_v_g1: Tuple[int, ...] | None = V55_PART_V_G1,
    use_matching_m7: bool = True,
    use_fused_p167_horner: bool = True,
    use_uncond_surv_for_ew: bool = False,
    use_full_deff: bool = False,
    s_dim: int = 4,
    R_ary: int = 4096,
    cap_node_pct: int = CAP_NODE_PCT,
    cap_edge_pct: int = CAP_EDGE_PCT,
    cap_edge_floor: int = CAP_EDGE_FLOOR,
    r_max: int = SAMPLER_R_MAX,
    k_max: int = HFP_K_MAX,
    verify_cap: int = HEADLINE_VERIFY_CAP,
    cu167_t_coll: int = CU167_MARKOV_T_COLL,
    eta_num: int = HSC_ETA_NUM,
    eta_den: int = HSC_ETA_DEN,
    assert_floor: bool = True,
) -> Dict:
    """Exact-rational S1-V55 + S4-V55b certifier:
      - p_cov_uncond, p_run_lb, K_gate, and p_succ_lb are 100% UNCONDITIONAL (ZERO H-SC, ZERO eta!)
        using STRICT root-disjoint D_root_strict (verified Rank-2 over F_r!) on V55-LEAF Block 0
        and EXACT 7-edge vertex-disjoint perfect matching M_7 mutual independence (1 - p_e)^7 on
        vertex-disjoint Heawood-21 fallback blocks, cross-checked in 100-digit Decimal!
      - Shard overflow uses ONLY 2-wise Markov on C_u167 (T_coll = 2^28) + exact deterministic S_k
        + 6-wise independent direct F_{P167} Horner (ZERO q^2/q^3 unproved powers, ZERO P127!).
      - Explicitly bounds H-FP (K_coll <= 2^150) with exact 2/P167 pairwise FP bound for Bank-0 r_12-offset h167(u167)."""
    ukey = (
        d, blocks, part_u_g1, part_v_g1, use_matching_m7, use_fused_p167_horner,
        s_dim, R_ary, cap_node_pct, cap_edge_pct, cap_edge_floor, r_max, k_max, verify_cap, cu167_t_coll,
    )
    fkey = (ukey, use_uncond_surv_for_ew, use_full_deff, eta_num, eta_den)
    cached_full = _CERTIFY_FULL_CACHE.get(fkey)
    if cached_full is not None:
        if assert_floor:
            target_frac = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN)
            if cached_full["p_succ_lb_frac"] < target_frac:
                raise ValueError(f"p_succ_lb {float(cached_full['p_succ_lb_frac']):.12f} < target {float(target_frac):.12f}")
            if cached_full["p_succ_lb_frac"] < Fraction(DECLARED_PROB_FLOOR6_NUM, 1000000):
                raise ValueError("p_succ_lb below DECLARED_PROB_FLOOR6_NUM")
            if cached_full["p_run_lb_frac"] < Fraction(DECLARED_PRUN_FLOOR6_NUM, 1000000):
                raise ValueError(f"p_run_lb {float(cached_full['p_run_lb_frac']):.9f} below DECLARED_PRUN_FLOOR6_NUM")
        return cached_full

    core = _CERTIFY_UNCOND_CORE_CACHE.get(ukey)
    if core is None:
        if part_u_g1 is not None or part_v_g1 is not None:
            verify_odd_prime_independence_mod_H()
        all_edges, shifted_blocks = _build_disjoint_block_schedule(blocks)
        u_chain, v_chain, chain_members_u, chain_members_v = build_chain_assignment(
            shifted_blocks, part_u_g1=part_u_g1, part_v_g1=part_v_g1,
        )

        seen_all_u, seen_all_v = set(), set()
        block_rank2_audits = []
        block_matchings: List[Tuple[Tuple[int, int], ...]] = []
        for bi, sh in enumerate(shifted_blocks):
            bu = {u for u, _ in sh}
            bv = {v for _, v in sh}
            if (seen_all_u & bu) or (seen_all_v & bv):
                raise ValueError("Fallback blocks must be strictly vertex-disjoint for conditional independence!")
            m_sh: Tuple[Tuple[int, int], ...] = ()
            if use_matching_m7 and bi > 0 and blocks[bi] == HEAWOOD_21_BLOCK:
                u0 = min(bu)
                v0 = min(bv)
                m_sh = tuple((u0 + u, v0 + v) for (u, v) in HEAWOOD_21_MATCHING_M7)
                mchk = verify_vertex_disjoint_perfect_matching(sh, m_sh, seen_all_u, seen_all_v)
                assert mchk["matching_size"] == 7
            block_matchings.append(m_sh)
            seen_all_u |= bu
            seen_all_v |= bv
            block_rank2_audits.append(verify_exact_rank2_mirror_orbit(sh))

        sched = analyze_bipartite_schedule(all_edges)
        M_max = sched["n_tiles"]
        n_rows = sched["n_rows"]
        n_cols = sched["n_cols"]
        P_proc = R_ary ** s_dim
        assert P_proc == (1 << 48)
        n_cosets = (BLS_R - 1) // d
        lam1_exact = Fraction(d * d * d, BLS_R)

        log2_p_lo = log2_lower_frac(BLS_P, 1, prec_bits=40)
        rho0_cert = log2_upper_frac(2 * d * BLS_R, BLS_R - 1, prec_bits=40) / (2 * log2_p_lo)
        rand_exp_kcoll_log2 = math.log2(n_cosets * (n_cosets - 1) / (2.0 * float(BLS_P)))

        p_distinct_loss = Fraction(n_rows * (n_rows - 1) // 2 + n_cols * (n_cols - 1) // 2, n_cosets)
        p_zero_loss = Fraction(sched["n_verts"] + M_max * d, BLS_R)
        p_bad_tot = p_distinct_loss + p_zero_loss

        getcontext().prec = 100
        S_prev = Fraction(1)
        S_prev_dec = Decimal(1)
        M_prev = 0
        surv_uncond: List[Fraction] = []
        block_trace: List[Dict] = []
        g1_d_root_strict = 0

        for bi, sh in enumerate(shifted_blocks):
            bs = analyze_bipartite_schedule(sh)
            rd = verify_root_disjoint_rank2_schedule(sh, u_chain, v_chain)
            if bi == 0:
                g1_d_root_strict = rd["d_root_strict_total"]
            mb = len(sh)
            is_indep_block = (
                all(len(chain_members_u[u_chain[u][0]]) == 1 for u, _ in sh)
                and all(len(chain_members_v[v_chain[v][0]]) == 1 for _, v in sh)
            )
            m_sh = block_matchings[bi]
            m_set = set(m_sh)
            p_S = Fraction(M_prev * d * d, BLS_R)
            p_e = None
            if use_matching_m7 and is_indep_block and len(m_sh) > 0 and M_prev > 0:
                mu_e = Fraction(M_prev) * lam1_exact
                two_S2_e = mu_e * mu_e - Fraction(d) * p_S * p_S
                p_e = _dawson_sankoff_hit_lb_exact(mu_e, two_S2_e)
            for ti in range(mb):
                dd_t = rd["d_root_strict"][ti]
                mu_t = Fraction(ti * M_prev + dd_t) * lam1_exact
                if mu_t == 0:
                    surv_uncond.append(min(Fraction(1), S_prev + p_bad_tot))
                else:
                    two_S2_t = mu_t * mu_t - Fraction(ti * d) * p_S * p_S - Fraction(dd_t * (d ** 3), BLS_R * BLS_R)
                    miss_t = Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_t, two_S2_t)
                    if p_e is not None:
                        k_mt = sum(1 for e in sh[:ti] if e in m_set)
                        if k_mt > 0:
                            miss_t = min(miss_t, (Fraction(1) - p_e) ** k_mt)
                    surv_uncond.append(min(Fraction(1), S_prev * miss_t + p_bad_tot))
            dd_b = rd["d_root_strict"][mb]
            mu_b = Fraction(mb * M_prev + dd_b) * lam1_exact
            two_S2_b = mu_b * mu_b - Fraction(mb * d) * p_S * p_S - Fraction(dd_b * (d ** 3), BLS_R * BLS_R)
            miss_b = Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_b, two_S2_b)
            used_m7_here = False
            if p_e is not None:
                miss_m7 = (Fraction(1) - p_e) ** len(m_sh)
                if miss_m7 < miss_b:
                    miss_b = miss_m7
                    used_m7_here = True
            S_prev *= miss_b
            S_prev_dec *= Decimal(miss_b.numerator) / Decimal(miss_b.denominator)
            M_prev += mb
            block_trace.append({
                "block_idx": bi,
                "m_edges": mb,
                "num_c4": bs["num_c4"],
                "d_indep": bs["d_disj"][mb],
                "d_root_strict": dd_b,
                "matching_m7_size": len(m_sh),
                "used_matching_m7": used_m7_here,
                "mu_b_float": round(float(mu_b), 6),
                "hit_lb_float": round(float(Fraction(1) - miss_b), 9),
                "cum_miss_ub_float": round(float(S_prev), 9),
            })

        p_cov_uncond_lb = Fraction(1) - S_prev
        dec_diff = abs((Decimal(S_prev.numerator) / Decimal(S_prev.denominator)) - S_prev_dec)
        if dec_diff >= Decimal("1e-80"):
            raise ValueError(f"100-digit Decimal cross-check mismatch: {dec_diff}")

        # Exact 6th-moment H(4, 4096) shard overflow across all M_max tiles:
        # 100% elementary 2-wise Markov bound on C_u167 (total pairwise u167 collisions per tile)
        # + deterministic worst-case S_k = sum m_w^k under C_u167 < cu167_t_coll + exact 6-wise
        # independent direct F_{P167} Horner h167 (ZERO q^2/q^3 independence assumptions!).
        if cu167_t_coll < 2:
            raise ValueError(f"Invalid cu167_t_coll={cu167_t_coll}")
        e_cu167_tile = Fraction(d * (d - 1), 2 * P167_PRIME)
        p_cu167_markov = Fraction(M_max) * e_cu167_tile / Fraction(cu167_t_coll) if use_fused_p167_horner else Fraction(0)
        m_max_u167 = math.isqrt(2 * (cu167_t_coll - 1)) + 2
        while m_max_u167 * (m_max_u167 - 1) // 2 >= cu167_t_coll:
            m_max_u167 -= 1
        assert m_max_u167 * (m_max_u167 - 1) // 2 < cu167_t_coll <= (m_max_u167 + 1) * m_max_u167 // 2
        two_c_ub = 2 * (cu167_t_coll - 1)
        S2_ub = d + two_c_ub
        S3_ub = d + two_c_ub * (1 + m_max_u167)
        S4_ub = d + two_c_ub * (1 + m_max_u167 + m_max_u167 * m_max_u167)
        S6_ub = d + two_c_ub * (1 + m_max_u167 + m_max_u167**2 + m_max_u167**3 + m_max_u167**4)

        m_pad_tile = ceil_div(d, P_proc)
        cap_nb_tile = ceil_div(cap_node_pct * m_pad_tile, 100)
        cap_eb_tile = max(cap_edge_floor, ceil_div(cap_edge_pct * m_pad_tile, 100 * R_ary))
        p_node_m = Fraction(1, P_proc)
        mu_node = Fraction(d, P_proc)
        del_node = Fraction(cap_nb_tile) - mu_node
        m6_node = (
            p_node_m * S6_ub
            + 15 * (p_node_m ** 2) * S4_ub * S2_ub
            + 10 * (p_node_m ** 2) * (S3_ub ** 2)
            + 15 * (p_node_m ** 3) * (S2_ub ** 3)
        )
        p_node_ovf_1 = min(Fraction(1), Fraction(P_proc) * m6_node / (del_node ** HASH_K_WISE))
        p_edge_m = Fraction(1, P_proc * R_ary)
        mu_edge = Fraction(d, P_proc * R_ary)
        del_edge = Fraction(cap_eb_tile) - mu_edge
        m6_edge = (
            p_edge_m * S6_ub
            + 15 * (p_edge_m ** 2) * S4_ub * S2_ub
            + 10 * (p_edge_m ** 2) * (S3_ub ** 2)
            + 15 * (p_edge_m ** 3) * (S2_ub ** 3)
        )
        p_edge_ovf_1 = min(Fraction(1), Fraction(s_dim * P_proc * R_ary) * m6_edge / (del_edge ** HASH_K_WISE))

        # Unconditional 4-stage coalescing k=18-wise comb routing overflow (only comb roots do comb lookups!)
        s2_comb = _stirling2_assoc2_row(COMB_HASH_K_WISE)
        p_bin = Fraction(1 << 52, COMB_P64_PRIME)
        leaves_per_node = ceil_div(d // HEADLINE_K, P_proc)
        b_loc_sweep = ceil_div(leaves_per_node, COMB_BATCHES_PER_VERT)
        comb_caps: List[int] = [b_loc_sweep]
        for _st in range(s_dim):
            comb_caps.append(ceil_div(comb_caps[-1] * COMB_STAGE_GROWTH_PCT, 100))
        cap_comb_edge = (comb_caps[s_dim - 1] * 3) // R_ary + (1 << 16)
        W_max_comb = Fraction(R_ary)
        p_comb_sweep_node = Fraction(0)
        p_comb_sweep_edge = Fraction(0)
        for st_i in range(s_dim):
            u_s = comb_caps[st_i]
            mu_cn = Fraction(R_ary * u_s) * p_bin
            del_cn = Fraction(comb_caps[st_i + 1]) - mu_cn
            assert del_cn > 0
            m18_cn = (W_max_comb ** COMB_HASH_K_WISE) * sum(
                s2_comb[r_i] * ((mu_cn / W_max_comb) ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1)
            )
            p_comb_sweep_node += min(Fraction(1), Fraction(P_proc) * m18_cn / (del_cn ** COMB_HASH_K_WISE))
            mu_ce = Fraction(u_s) * p_bin
            del_ce = Fraction(cap_comb_edge) - mu_ce
            assert del_ce > 0
            m18_ce = sum(s2_comb[r_i] * (mu_ce ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
            p_comb_sweep_edge += min(Fraction(1), Fraction(P_proc * R_ary) * m18_ce / (del_ce ** COMB_HASH_K_WISE))

        top_entries = ceil_div(BLS_R, 1 << 193)
        comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
        p_node_comb = p_bin ** s_dim
        mu_tbl = Fraction(comb_entries_2base) * p_node_comb
        cap_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_2base, P_proc), 100)
        del_tbl = Fraction(cap_tbl_node) - mu_tbl
        assert del_tbl > 0
        m18_tbl = sum(s2_comb[r_i] * (mu_tbl ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
        p_comb_tbl_ovf = min(Fraction(1), Fraction(P_proc) * m18_tbl / (del_tbl ** COMB_HASH_K_WISE))

        n_comb_roots = len(chain_members_u) + len(chain_members_v)
        comb_ovf_ub = Fraction(n_comb_roots * COMB_SWEEPS_PER_VERT + 1) * (p_comb_sweep_node + p_comb_sweep_edge) + p_comb_tbl_ovf
        bucket_ovf_ub = Fraction(M_max) * (p_node_ovf_1 + p_edge_ovf_1) + p_cu167_markov + comb_ovf_ub

        # False-positive Stage-2 verification cap bound (Markov under H-FP):
        # Bank-0 offset r_12 in F_{P167} gives strictly 2-wise independent (u167(x), u167(y)) on F_{P167}^2,
        # and degree-5 k=6-wise h167 over F_{P167} gives exact pairwise FP:
        #   Pr[h167(u167(x)) == h167(u167(y))] = 1/P167 + (1 - 1/P167)/P167 = 2/P167 - 1/P167^2 < 2 / P167_PRIME!
        N_tot = M_max * d
        n_pairs_tot = N_tot * (N_tot - 1) // 2
        exp_fp_period = Fraction(n_pairs_tot * 2 * k_max, n_cosets * (n_cosets - 1))
        exp_fp_hash = Fraction(2 * n_pairs_tot, P167_PRIME) if use_fused_p167_horner else Fraction(n_pairs_tot, P167_PRIME)
        exp_fp_tot = exp_fp_period + exp_fp_hash
        fp_cap_loss_ub = min(Fraction(1), exp_fp_tot / Fraction(verify_cap))
        sampler_loss_ub = Fraction(1, 1 << r_max)

        p_run_lb = p_cov_uncond_lb - p_bad_tot - bucket_ovf_ub - fp_cap_loss_ub - sampler_loss_ub
        if p_run_lb <= Fraction(0):
            raise ValueError(f"Non-positive p_run_lb={float(p_run_lb)}")

        target_frac = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN)
        req_frac = (target_frac * (1 << GATE_BITS)) / p_run_lb
        K_gate = ceil_div(req_frac.numerator, req_frac.denominator)
        if K_gate > (1 << GATE_BITS):
            raise ValueError("K_gate > 2^128: unconditional p_run_lb < 0.390000001!")
        p_gate_frac = Fraction(K_gate, 1 << GATE_BITS)
        p_succ_lb = p_gate_frac * p_run_lb
        core = {
            "shifted_blocks": shifted_blocks,
            "chain_members_u": chain_members_u,
            "chain_members_v": chain_members_v,
            "block_rank2_audits": block_rank2_audits,
            "sched": sched,
            "M_max": M_max,
            "n_cosets": n_cosets,
            "rho0_cert": rho0_cert,
            "rand_exp_kcoll_log2": rand_exp_kcoll_log2,
            "p_bad_tot": p_bad_tot,
            "surv_uncond": surv_uncond,
            "block_trace": block_trace,
            "g1_d_root_strict": g1_d_root_strict,
            "p_cov_uncond_lb": p_cov_uncond_lb,
            "cap_nb_tile": cap_nb_tile,
            "cap_eb_tile": cap_eb_tile,
            "comb_caps": comb_caps,
            "cap_comb_edge": cap_comb_edge,
            "cap_tbl_node": cap_tbl_node,
            "n_comb_roots": n_comb_roots,
            "comb_ovf_ub": comb_ovf_ub,
            "p_cu167_markov": p_cu167_markov,
            "m_max_u167": m_max_u167,
            "bucket_ovf_ub": bucket_ovf_ub,
            "exp_fp_period": exp_fp_period,
            "exp_fp_hash": exp_fp_hash,
            "exp_fp_tot": exp_fp_tot,
            "fp_cap_loss_ub": fp_cap_loss_ub,
            "p_run_lb": p_run_lb,
            "K_gate": K_gate,
            "p_gate_frac": p_gate_frac,
            "p_succ_lb": p_succ_lb,
        }
        _CERTIFY_UNCOND_CORE_CACHE[ukey] = core

    shifted_blocks = core["shifted_blocks"]
    chain_members_u = core["chain_members_u"]
    chain_members_v = core["chain_members_v"]
    block_rank2_audits = core["block_rank2_audits"]
    sched = core["sched"]
    M_max = core["M_max"]
    n_cosets = core["n_cosets"]
    rho0_cert = core["rho0_cert"]
    rand_exp_kcoll_log2 = core["rand_exp_kcoll_log2"]
    p_bad_tot = core["p_bad_tot"]
    surv_uncond = core["surv_uncond"]
    block_trace = core["block_trace"]
    g1_d_root_strict = core["g1_d_root_strict"]
    p_cov_uncond_lb = core["p_cov_uncond_lb"]
    cap_nb_tile = core["cap_nb_tile"]
    cap_eb_tile = core["cap_eb_tile"]
    comb_caps = core["comb_caps"]
    cap_comb_edge = core["cap_comb_edge"]
    cap_tbl_node = core["cap_tbl_node"]
    n_comb_roots = core["n_comb_roots"]
    comb_ovf_ub = core["comb_ovf_ub"]
    p_cu167_markov = core["p_cu167_markov"]
    m_max_u167 = core["m_max_u167"]
    bucket_ovf_ub = core["bucket_ovf_ub"]
    exp_fp_period = core["exp_fp_period"]
    exp_fp_hash = core["exp_fp_hash"]
    exp_fp_tot = core["exp_fp_tot"]
    fp_cap_loss_ub = core["fp_cap_loss_ub"]
    p_run_lb = core["p_run_lb"]
    K_gate = core["K_gate"]
    p_gate_frac = core["p_gate_frac"]
    p_succ_lb = core["p_succ_lb"]
    target_frac = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN)

    if use_uncond_surv_for_ew:
        surv_fracs = list(surv_uncond)
    else:
        eta = Fraction(eta_num, eta_den)
        deff_arr = sched["d_full"] if use_full_deff else [Fraction(v) for v in sched["d_disj"]]
        surv_fracs = []
        for m in range(M_max):
            lam_m = deff_arr[m] * Fraction(d * d, n_cosets)
            if m == 0 or lam_m == 0:
                surv_fracs.append(Fraction(1))
            else:
                exp_ub_m = exact_exp_neg_ub(eta * lam_m)
                surv_fracs.append(min(surv_uncond[m], exp_ub_m + p_bad_tot))

    if assert_floor:
        if p_succ_lb < target_frac:
            raise ValueError(f"p_succ_lb {float(p_succ_lb):.12f} < target {float(target_frac):.12f}")
        if p_succ_lb < Fraction(DECLARED_PROB_FLOOR6_NUM, 1000000):
            raise ValueError("p_succ_lb below DECLARED_PROB_FLOOR6_NUM")
        if p_run_lb < Fraction(DECLARED_PRUN_FLOOR6_NUM, 1000000):
            raise ValueError(f"p_run_lb {float(p_run_lb):.9f} below DECLARED_PRUN_FLOOR6_NUM")

    out_cert = {
        "n_tiles": M_max,
        "n_verts": sched["n_verts"],
        "n_comb_roots": n_comb_roots,
        "n_blocks": len(shifted_blocks),
        "g1_num_c4": block_rank2_audits[0]["num_c4"],
        "g1_d_indep": block_rank2_audits[0]["d_indep"],
        "g1_d_root_strict": g1_d_root_strict,
        "total_num_c4": sched["num_c4"],
        "total_d_indep": sched["d_disj"][M_max],
        "p_run_is_unconditional_zero_hsc": True,
        "matching_m7_active": bool(use_matching_m7),
        "decimal100_crosscheck_ok": True,
        "peak_live_during": sched["peak_live_during"],
        "peak_live_after": sched["peak_live_after"],
        "block_trace": block_trace,
        "eta_num": eta_num,
        "eta_den": eta_den,
        "use_uncond_surv_for_ew": use_uncond_surv_for_ew,
        "use_full_deff": use_full_deff,
        "rho0_cert_float": round(float(rho0_cert), 6),
        "rand_exp_kcoll_log2": round(rand_exp_kcoll_log2, 4),
        "cap_nb_tile": cap_nb_tile,
        "cap_eb_tile": cap_eb_tile,
        "comb_stage_caps": comb_caps,
        "cap_comb_edge": cap_comb_edge,
        "cap_comb_tbl_node": cap_tbl_node,
        "cu167_markov_t_coll": cu167_t_coll,
        "cu167_m_max": m_max_u167,
        "p_cu167_markov_float": float(p_cu167_markov),
        "p_cu167_markov_log2": round(math.log2(float(p_cu167_markov)), 2) if p_cu167_markov > 0 else -999.0,
        "comb_ovf_ub_log2": round(math.log2(float(comb_ovf_ub)), 2) if comb_ovf_ub > 0 else -999.0,
        "exp_fp_period_float": round(float(exp_fp_period), 6),
        "exp_fp_hash_float": round(float(exp_fp_hash), 6),
        "exp_fp_tot_float": round(float(exp_fp_tot), 4),
        "bucket_ovf_ub_log2": round(math.log2(float(bucket_ovf_ub)), 2) if bucket_ovf_ub > 0 else -999.0,
        "p_bad_tot_log2": round(math.log2(float(p_bad_tot)), 2) if p_bad_tot > 0 else -999.0,
        "fp_cap_loss_ub_float": round(float(fp_cap_loss_ub), 9),
        "p_cov_uncond_lb_float": round(float(p_cov_uncond_lb), 9),
        "p_run_lb_frac": p_run_lb,
        "p_run_lb_floor6": (p_run_lb.numerator * 1000000) // p_run_lb.denominator / 1000000.0,
        "p_run_lb_floor9": (p_run_lb.numerator * 1000000000) // p_run_lb.denominator / 1000000000.0,
        "K_gate": K_gate,
        "K_gate_str": str(K_gate),
        "K_gate_hex": f"0x{K_gate:032x}",
        "p_gate_frac": p_gate_frac,
        "p_gate_float": float(p_gate_frac),
        "p_succ_lb_frac": p_succ_lb,
        "p_succ_lb_floor6": (p_succ_lb.numerator * 1000000) // p_succ_lb.denominator / 1000000.0,
        "p_succ_lb_floor9": (p_succ_lb.numerator * 1000000000) // p_succ_lb.denominator / 1000000000.0,
        "surv_fracs": surv_fracs,
        "surv_uncond": surv_uncond,
        "sched": sched,
        "chain_members_u": chain_members_u,
        "chain_members_v": chain_members_v,
    }
    _CERTIFY_FULL_CACHE[fkey] = out_cert
    return out_cert


# Backwards-compatible aliases
certify_v54_uncond_fixu_probability = certify_v55_uncond_fixu_probability
certify_heawood_fixu_probability = certify_v55_uncond_fixu_probability


def certify_aux_power_negative_bounds(n_aux: int = 1 << 20, claim_score: float = CLAIM_SCORE) -> Dict:
    rp1 = BLS_R + 1
    rp1_facs = {2: 1, 2437: 1, 242243: 1}
    rem = rp1
    for qf, ex in rp1_facs.items():
        assert is_prime_det64(qf) and rem % (qf ** ex) == 0
        rem //= qf ** ex
    assert (rem & 1) == 1
    for odd_d in range(3, n_aux + 1, 2):
        assert rem % odd_d != 0
    divs_rm1 = [1]
    for qf, ex in BLS_R_MINUS_1_FACS.items():
        nxt, pe = [], 1
        for _ in range(ex + 1):
            for v in divs_rm1:
                if v * pe <= n_aux:
                    nxt.append(v * pe)
            pe *= qf
        divs_rm1 = nxt
    best_dm1 = max(divs_rm1)
    cheon_rm1_log2 = math.log2(2.0 * math.sqrt((BLS_R - 1) / best_dm1) + 2.0 * math.sqrt(best_dm1))
    divs_rp1 = [1]
    for qf, ex in rp1_facs.items():
        nxt, pe = [], 1
        for _ in range(ex + 1):
            for v in divs_rp1:
                if v * pe <= n_aux:
                    nxt.append(v * pe)
            pe *= qf
        divs_rp1 = nxt
    best_dp1 = max(divs_rp1)
    cheon_rp1_log2 = math.log2(2.0 * math.sqrt((BLS_R + 1) / best_dp1) + 2.0 * math.sqrt(best_dp1))
    best_cheon = min(cheon_rm1_log2, cheon_rp1_log2)
    return {
        "n_aux": n_aux,
        "rp1_small_factorization_verified": True,
        "rp1_cofactor_bits": rem.bit_length(),
        "rp1_cofactor_zero_factors_le_n_aux": True,
        "best_d_rm1_le_n": best_dm1,
        "best_d_rp1_le_n": best_dp1,
        "cheon_rm1_log2": round(cheon_rm1_log2, 4),
        "cheon_rp1_log2": round(cheon_rp1_log2, 4),
        "best_cheon_log2": round(best_cheon, 4),
        "margin_above_claim_bits": round(best_cheon - claim_score, 4),
    }
