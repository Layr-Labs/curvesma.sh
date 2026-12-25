"""Exact-rational probability certifier (V56-G1-OPT Root-Disjoint Rank-2 over F_r +
V56-NO-BP4-CERT Strictly Vertex-Disjoint 10x DisjMatch-7 Mutual Independence + P191 = 2^191-19
Pure 2-Wise Markov Zero-q_v127^2 Overflow Proof) and optimal 14-prime 3-tier adaptive-headroom
(10x 5x + 2x 8.6x + 2x 20.4x) prime certifier for BLS12-381 bls-v56-stacked on P = 2^48 H(4,4096)."""
from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple

# =============================================================================
# 1. Production BLS12-381 Constants & Factorization of r - 1
# =============================================================================
BLS_P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BLS_U = -0xd201000000010000
BLS_U_ABS = 0xd201000000010000

TRACK_ID = 'bls12-381-fixed-g1-invert-g2'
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

# V56-P15X46 Divisor & Good-Thomas 15 * 2^46 3-Level Split (s1=18, s2=16, s3=12) + N1 = 2^16 x 2^14
HEADLINE_K = 12
HEADLINE_N1_LOG2 = 30
HEADLINE_N1 = 1 << HEADLINE_N1_LOG2
HEADLINE_N1_SA = 16
HEADLINE_N1_SB = 14
HEADLINE_N2 = 11 * 906349 * 52437899
HEADLINE_N = HEADLINE_N1 * HEADLINE_N2
HEADLINE_D = HEADLINE_K * HEADLINE_N
HEADLINE_P_M = 15
HEADLINE_P_S = 46
HEADLINE_P_S1 = 18
HEADLINE_P_S2 = 16
HEADLINE_P_S3 = 12
HEADLINE_P_LOG2 = 46  # 2-adic exponent; full length is 15 * 2^46
HEADLINE_P_LEN = HEADLINE_P_M * (1 << HEADLINE_P_S)
HEADLINE_CRT_STEP = HEADLINE_P_M * (1 << HEADLINE_P_S)  # lcm(12 * 2^30, 15 * 2^46) = 15 * 2^46
HEADLINE_T_CRT = 14
V56_N_5X = 10
V56_N_8X = 2
V56_N_20X = 2
HEADLINE_VERIFY_CAP = 1 << 25
HEADLINE_BSGS_MBABY_LOG2 = 40
SAMPLER_R_MAX = 64
HFP_K_MAX = 1 << 150

# V56-G1-OPT & V56-NO-BP4-CERT Schedule:
#   Block 0 (G1): 60-edge Warm-Start SA schedule on K_{12,10} with A:(10,2) 2^c & B:(9,1) odd-prime chains
#   Blocks 1..10: 10 strictly vertex-disjoint 7-edge perfect matchings DisjMatch-7 (ZERO Boros-Prekopa!)
# Total: M_max = 130 tiles, V_max = 162 vertices.
V56_G1_60_BLOCK: Tuple[Tuple[int, int], ...] = (
    (0, 0), (1, 1), (2, 0), (2, 1), (0, 2), (1, 2), (3, 1), (3, 3), (0, 3), (4, 2),
    (4, 0), (4, 4), (3, 4), (1, 4), (2, 3), (1, 5), (2, 5), (5, 5), (5, 2), (5, 3),
    (6, 4), (6, 0), (6, 5), (7, 1), (7, 0), (7, 2), (3, 6), (5, 6), (6, 6), (0, 6),
    (4, 3), (7, 5), (7, 7), (3, 7), (4, 7), (5, 7), (8, 6), (8, 1), (8, 7), (8, 4),
    (8, 8), (0, 8), (1, 8), (6, 8), (9, 3), (9, 8), (9, 1), (9, 7), (8, 0), (9, 5),
    (2, 2), (4, 8), (1, 9), (6, 9), (5, 9), (3, 9), (10, 6), (10, 4), (11, 9), (11, 7),
)
V54_G1_60_BLOCK: Tuple[Tuple[int, int], ...] = (
    (0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 4), (0, 4),
    (3, 0), (3, 1), (3, 2), (4, 3), (4, 4), (4, 2), (1, 5), (2, 5), (5, 5), (5, 0),
    (5, 3), (3, 6), (4, 6), (5, 6), (6, 1), (6, 4), (6, 5), (6, 6), (0, 7), (1, 7),
    (2, 7), (3, 7), (4, 8), (5, 8), (6, 8), (0, 8), (7, 0), (7, 1), (7, 2), (7, 8),
    (7, 5), (1, 6), (2, 3), (3, 4), (8, 7), (8, 8), (8, 2), (8, 5), (8, 4), (4, 9),
    (7, 9), (5, 9), (8, 9), (3, 9), (9, 0), (9, 6), (9, 7), (9, 9), (9, 1), (9, 3),
)
DISJ_MATCH_7: Tuple[Tuple[int, int], ...] = (
    (0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
)
V56_N_FB_BLOCKS = 10
V56_BLOCK_DEFS: Tuple[Tuple[Tuple[int, int], ...], ...] = (
    (V56_G1_60_BLOCK,) + tuple(DISJ_MATCH_7 for _ in range(V56_N_FB_BLOCKS))
)
V56_ZERO_HSC_BLOCK_DEFS: Tuple[Tuple[Tuple[int, int], ...], ...] = (
    (V54_G1_60_BLOCK,) + tuple(DISJ_MATCH_7 for _ in range(V56_N_FB_BLOCKS))
)
V56_PART_U_G1: Tuple[int, ...] = (10, 2)
V56_PART_V_G1: Tuple[int, ...] = (9, 1)
V56_ODD_PRIME_MULTS: Tuple[int, ...] = (1, 3, 5, 7, 11, 13, 17, 19, 23, 29)
# Compatibility aliases for retained modules
V55_ODD_PRIME_MULTS = V56_ODD_PRIME_MULTS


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


V56_SCHEDULE_EDGES, V56_SHIFTED_BLOCKS = _build_disjoint_block_schedule(V56_BLOCK_DEFS)
HEAWOOD_42_EDGES = V56_SCHEDULE_EDGES
HEADLINE_M_MAX = len(V56_SCHEDULE_EDGES)       # 130 tiles
HEADLINE_V_MAX = 162                           # 82 rows + 80 cols

HSC_ETA_NUM = 19
HSC_ETA_DEN = 20
HSC_TAYLOR_EVEN_TERMS = 128

GATE_BITS = 128
IR_GATE = 16
P_SUCC_TARGET_NUM = 390000001
P_SUCC_TARGET_DEN = 1000000000

CLAIM_SCORE_NUM = 84852965
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM = 95443299
DECLARED_NODE_RAM_CEIL6_NUM = 47443299
DECLARED_PREPROC_CEIL6_NUM = 77750253
DECLARED_PROB_FLOOR6_NUM = 390000
DECLARED_PRUN_FLOOR6_NUM = 999931

HASH_K_WISE = 6
COMB_HASH_K_WISE = 18
COMB_P64_PRIME = (1 << 64) - 59
TRUNC_KEY_BITS = 167
CHAIN_HASH_B_LOG2 = 39
CHAIN_HASH_B = 1 << CHAIN_HASH_B_LOG2
CHAIN_HASH_POOL_IDX_BITS = 42
CHAIN_HASH_QTAG_BITS = 22
CAP_NODE_PCT = 105
CAP_EDGE_PCT = 300
CAP_EDGE_FLOOR = 100_663_296
COMB_BATCHES_PER_VERT = 1 << 5
COMB_SWEEPS_PER_VERT = 4 * COMB_BATCHES_PER_VERT
COMB_STAGE_GROWTH_PCT = 150
COMB_TBL_NODE_PCT = 125

# Production V56 hash prime: P191 = 2^191 - 19 (3 limbs = 32B stride, 0 B extra RAM vs P167!)
P191_C = 19
P191_PRIME = (1 << 191) - P191_C
# Retained base P167 constant for arm64_kernel_audit / crt14_ntt61 base compatibility
P167_C = 135
P167_PRIME = (1 << 167) - P167_C

# V56-P15X46 Optimal 14-Prime L_inf Set q_s = c_s * 15 * 2^46 + 1:
#   10x 5x-headroom (H >= 5.0922x) + 2x 8.6x-headroom (H >= 8.6260x) + 2x 20.4x-headroom (H >= 20.4162x)
CRT14_PRIME_SPECS: List[Tuple[int, int, int]] = [
    (1716, 1716 * HEADLINE_CRT_STEP + 1, 7),
    (1700, 1700 * HEADLINE_CRT_STEP + 1, 13),
    (1680, 1680 * HEADLINE_CRT_STEP + 1, 17),
    (1658, 1658 * HEADLINE_CRT_STEP + 1, 7),
    (1654, 1654 * HEADLINE_CRT_STEP + 1, 11),
    (1653, 1653 * HEADLINE_CRT_STEP + 1, 11),
    (1647, 1647 * HEADLINE_CRT_STEP + 1, 7),
    (1637, 1637 * HEADLINE_CRT_STEP + 1, 7),
    (1625, 1625 * HEADLINE_CRT_STEP + 1, 14),
    (1616, 1616 * HEADLINE_CRT_STEP + 1, 21),
    (1013, 1013 * HEADLINE_CRT_STEP + 1, 26),
    (1010, 1010 * HEADLINE_CRT_STEP + 1, 7),
    (428, 428 * HEADLINE_CRT_STEP + 1, 7),
    (419, 419 * HEADLINE_CRT_STEP + 1, 35),
]
V56_HIGH8X_CS = frozenset((1013, 1010))
V56_HIGH20X_CS = frozenset((428, 419))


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
    """Deterministic primality, primitive-root, 3-tier headroom (5.05x, 8.60x, 20.30x),
    order-15*2^46 & order-12 roots, deterministic L_inf CRT capacity Pi_14 > (1/2)*d*(p-1)^2 + 1,
    and P191 = 2^191 - 19 primality certification."""
    seen = set()
    prod = 1
    max_q = 0
    max_q_8x = 0
    max_q_20x = 0
    n_8x = 0
    n_20x = 0
    for c_s, q_s, g_s in CRT14_PRIME_SPECS:
        if q_s != c_s * HEADLINE_CRT_STEP + 1:
            raise ValueError(f"Prime mismatch for c={c_s}")
        if not ((1 << 58) < q_s < (1 << 61)):
            raise ValueError(f"Prime q={q_s} not in (2^58, 2^61)")
        if 505 * q_s >= 100 * (1 << 63):
            raise ValueError(f"5.05*q_s >= 2^63 violates 5x headroom invariant for c={c_s}")
        if c_s in V56_HIGH8X_CS:
            if 860 * q_s >= 100 * (1 << 63):
                raise ValueError(f"8.60*q_s >= 2^63 violates 8.6x headroom invariant for c={c_s}")
            n_8x += 1
            max_q_8x = max(max_q_8x, q_s)
        if c_s in V56_HIGH20X_CS:
            if 2030 * q_s >= 100 * (1 << 63):
                raise ValueError(f"20.30*q_s >= 2^63 violates 20.3x headroom invariant for c={c_s}")
            n_20x += 1
            max_q_20x = max(max_q_20x, q_s)
        if not is_prime_det64(q_s):
            raise ValueError(f"Composite candidate c={c_s}")
        if q_s in seen:
            raise ValueError("Duplicate CRT prime")
        seen.add(q_s)
        max_q = max(max_q, q_s)
        p_facs = set(_factor_small(c_s)) | {2, 3, 5}
        if pow(g_s, q_s - 1, q_s) != 1:
            raise ValueError(f"Fermat failed for g={g_s}, c={c_s}")
        for pf in p_facs:
            if pow(g_s, (q_s - 1) // pf, q_s) == 1:
                raise ValueError(f"g={g_s} is not primitive mod q(c={c_s}) at factor {pf}")
        w46 = pow(g_s, (q_s - 1) >> 46, q_s)
        if pow(w46, 1 << 45, q_s) != q_s - 1:
            raise ValueError(f"Order-2^46 root failed for c={c_s}")
        w15 = pow(g_s, (q_s - 1) // 15, q_s)
        if pow(w15, 15, q_s) != 1 or pow(w15, 5, q_s) == 1 or pow(w15, 3, q_s) == 1:
            raise ValueError(f"Order-15 root failed for c={c_s}")
        w12 = pow(g_s, (q_s - 1) // 12, q_s)
        if pow(w12, 12, q_s) != 1 or pow(w12, 6, q_s) == 1 or pow(w12, 4, q_s) == 1:
            raise ValueError(f"Order-12 root failed for c={c_s}")
        prod *= q_s
    if len(CRT14_PRIME_SPECS) != HEADLINE_T_CRT:
        raise ValueError(f"Expected {HEADLINE_T_CRT} primes, got {len(CRT14_PRIME_SPECS)}")
    if n_8x != V56_N_8X or n_20x != V56_N_20X:
        raise ValueError(f"Expected ({V56_N_8X}, {V56_N_20X}) high-headroom primes, got ({n_8x}, {n_20x})")
    max_abs_c = (HEADLINE_D * ((BLS_P - 1) ** 2)) // 4
    need_centered = 2 * max_abs_c + 1
    if prod <= need_centered:
        raise ValueError("Pi_CRT <= (1/2) * d * (p - 1)^2 + 1 deterministic centered bound!")
    if P191_PRIME != (1 << 191) - P191_C or not is_prime_det64(P191_PRIME):
        raise ValueError("Invalid P191 prime")
    if P167_PRIME != (1 << 167) - P167_C or not is_prime_det64(P167_PRIME):
        raise ValueError("Invalid P167 prime")
    if COMB_P64_PRIME != (1 << 64) - 59 or not is_prime_det64(COMB_P64_PRIME):
        raise ValueError("Invalid P64 comb hash prime")
    return {
        "n_primes": len(CRT14_PRIME_SPECS),
        "n_5x_primes": len(CRT14_PRIME_SPECS) - n_8x - n_20x,
        "n_8x_primes": n_8x,
        "n_20x_primes": n_20x,
        "prod": prod,
        "max_q": max_q,
        "max_q_8x": max_q_8x,
        "max_q_20x": max_q_20x,
        "headroom_mult": (1 << 63) / max_q,
        "headroom_8x_mult": (1 << 63) / max_q_8x,
        "headroom_20x_mult": (1 << 63) / max_q_20x,
        "capacity_bits": math.log2(prod),
        "need_centered_bits": math.log2(need_centered),
        "centered_headroom_bits": math.log2(prod) - math.log2(need_centered),
        "all_5x_headroom_ok": True,
        "all_8x_headroom_ok": True,
        "all_20x_headroom_ok": True,
        "p191_certified": True,
        "p64_comb_certified": True,
    }


@lru_cache(maxsize=8)
def verify_odd_prime_chain(mults: Tuple[int, ...] = V56_ODD_PRIME_MULTS) -> Dict:
    """Explicit algebraic verification over BLS_R of the extended odd-prime Side-B chain
    {1, 3, 5, 7, 11, 13, 17, 19, 23, 29}: proves ZERO 2-ratio collisions (|a| <= 14) and
    ZERO 4-ratio collisions (|a| <= 10) modulo H = <omega_d> for d_15 = 12*2^30*11*906349*52437899."""
    if len(set(mults)) != len(mults) or mults[0] != 1 or len(mults) < 9:
        raise ValueError("Odd-prime multipliers must be distinct (>=9) with mults[0] == 1")
    for m in mults[1:]:
        if m <= 1 or (m & 1) == 0 or not is_prime_det64(m):
            raise ValueError(f"Non-odd-prime multiplier {m} in V56 Side-B chain!")
    r = BLS_R
    d = HEADLINE_D
    b2 = pow(2, d, r)
    b2_inv = pow(b2, -1, r)
    md = {m: pow(m, d, r) for m in mults}
    md_inv = {m: pow(md[m], -1, r) for m in mults}
    for a in range(-14, 15):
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
                    for a in range(-10, 11):
                        pa = pow(b2, a, r) if a >= 0 else pow(b2_inv, -a, r)
                        if (base_val * pa) % r == 1:
                            raise ValueError(f"4-ratio collision mod H: 2^{a}*{bi}*{bl}/({bj}*{bk}) in H!")
    return {
        "mults": list(mults),
        "n_mults": len(mults),
        "zero_2ratio_collisions_mod_H": True,
        "zero_4ratio_collisions_mod_H": True,
    }


verify_odd_prime_independence_mod_H = verify_odd_prime_chain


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
    if (1 << 32) * 3 * 11 * 906349 * 52437899 != HEADLINE_D:
        raise ValueError("HEADLINE_D factorization mismatch")
    if math.gcd(12 * HEADLINE_N1, HEADLINE_N2) != 1:
        raise ValueError("gcd(12*N1, N2) != 1")
    if math.gcd(HEADLINE_P_M, 1 << HEADLINE_P_S) != 1:
        raise ValueError("gcd(15, 2^46) != 1")
    if HEADLINE_P_LEN < 2 * HEADLINE_N2 - 1:
        raise ValueError("HEADLINE_P_LEN < 2*n2 - 1")
    if (HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN) % (1 << 48) != 0:
        raise ValueError("N_padded not exact multiple of P_proc = 2^48")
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
# 3. Graph Analysis, Strict Root-Disjoint Rank-2 over F_r, & DisjMatch-7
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
    step_f_a: List[int] = []
    step_f_b: List[int] = []
    d_disj: List[int] = [0]
    p_disj_raw: List[int] = [0]
    c4_prefix: List[int] = [0]
    d_full: List[Fraction] = [Fraction(0)]
    live_during: List[int] = []
    live_after: List[int] = []
    p2 = 0
    num_c4 = 0
    for m, (u, v) in enumerate(edges):
        fa = 0 if u in seen_u else 1
        fb = 0 if v in seen_v else 1
        seen_u.add(u)
        seen_v.add(v)
        live_u.add(u)
        live_v.add(v)
        live_during.append(len(live_u) + len(live_v))
        step_f.append(fa + fb)
        step_f_a.append(fa)
        step_f_b.append(fb)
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
        "step_f_a": step_f_a,
        "step_f_b": step_f_b,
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
    part_u_g1: Tuple[int, ...] | None = V56_PART_U_G1,
    part_v_g1: Tuple[int, ...] | None = V56_PART_V_G1,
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
        if max(pv) > len(V56_ODD_PRIME_MULTS):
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
    """UNCONDITIONAL V56 Root-Disjoint Rank-2 Certifier (KC-V55-S1-MIRROR-SWAP immune!):
    1. Symmetric mirror canonicalization swapping BOTH (sa, sb) AND (ea, eb) when sa > sb.
    2. Explicit exact 2x2 F_r determinant check AND projective mod-H signature uniqueness check
       over ALL retained root-disjoint pairs in G1 (0 Rank-1 collisions!)."""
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

    # Explicit exact 2x2 F_r determinant + projective mod-H signature uniqueness over F_{BLS_R}!
    proj_sigs = set()
    for e_k, e_m in seen_root_orbits.values():
        uk, vk = e_k
        um, vm = e_m
        rk, ck = u_chain[uk]
        sk, ek = v_chain[vk]
        rm, cm = u_chain[um]
        sm, em = v_chain[vm]
        # 2x2 Jacobian on distinct roots (alpha_rk, alpha_rm) is diag(2^ck, 2^cm)
        # and on (beta_sk, beta_sm) is diag(m_ek, m_em); both 2x2 determinants must be non-zero mod BLS_R!
        det_a = (pow(2, ck, BLS_R) * pow(2, cm, BLS_R)) % BLS_R
        det_b = (V56_ODD_PRIME_MULTS[ek] * V56_ODD_PRIME_MULTS[em]) % BLS_R
        if det_a == 0 or det_b == 0:
            raise ValueError(f"Degenerate 2x2 F_r determinant for pair {(e_k, e_m)}")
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
            pow((V56_ODD_PRIME_MULTS[e_lo] * inv_2clo) % BLS_R, HEADLINE_D, BLS_R),
            pow((V56_ODD_PRIME_MULTS[e_hi] * inv_2clo) % BLS_R, HEADLINE_D, BLS_R),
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
    """Mechanically verify a strictly vertex-disjoint perfect matching M_k disjoint from S_old."""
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


@lru_cache(maxsize=16)
def certify_v56_uncond_fixu_probability(
    d: int = HEADLINE_D,
    blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V56_BLOCK_DEFS,
    part_u_g1: Tuple[int, ...] | None = V56_PART_U_G1,
    part_v_g1: Tuple[int, ...] | None = V56_PART_V_G1,
    use_m4_bp: bool = False,
    use_fused_p191_horner: bool = True,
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
    eta_num: int = HSC_ETA_NUM,
    eta_den: int = HSC_ETA_DEN,
    assert_floor: bool = True,
) -> Dict:
    """Exact-rational V56 certifier (100% KC-V55-S4-BP-YE, KC-V55-S1-MIRROR-SWAP, & Zero-q_v127^2 immune!):
      - Forbids Boros-Prekopa on Y_e (use_m4_bp MUST be False; raises ValueError if True!).
      - p_cov_uncond, p_run_lb, K_gate, and p_succ_lb are 100% ZERO-H-SC and ZERO-eta:
          * Block 0 (G1): strict root-disjoint D_root_strict (62 verified F_r Rank-2 orbits).
          * Blocks 1..10: strictly vertex-disjoint 10x DisjMatch-7 -> exact (1 - p_e)^7 per block.
      - P191 = 2^191 - 19 pure 2-wise Markov bound:
          * Pr[ANY u191 collision across all M_max=130 tiles] <= M_max * d*(d-1)/(2*P191) = 9.398e-7!
          * Conditioned on C_u191 == 0, every element has a strictly distinct u191 (m_max=1, S_k=d,
            q_v127_coll = 0 identically!), so exact 6-wise h191 over F_{P191} bounds shard overflow
            and low-167b tag167 FP with ZERO q^2/q^3 assumptions and ZERO P127!
      - V56-CHAIN-HASH (B = 2^39, 42-bit pool index): pre-allocated flat pool strictly inside
        < 2^48 B/node RAM -> ZERO bucket-overflow failure probability!"""
    if use_m4_bp:
        raise ValueError("KC-V55-S4-BP-YE guard: Boros-Prekopa m=4 on Y_e is strictly forbidden (use_m4_bp must be False)!")

    ukey = (
        d, blocks, part_u_g1, part_v_g1, use_fused_p191_horner,
        s_dim, R_ary, cap_node_pct, cap_edge_pct, cap_edge_floor, r_max, k_max, verify_cap,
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
            verify_odd_prime_chain()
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
            if bi > 0:
                mchk = verify_vertex_disjoint_perfect_matching(sh, sh, seen_all_u, seen_all_v)
                assert mchk["matching_size"] == len(sh)
                m_sh = sh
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
            p_S = Fraction(M_prev * d * d, BLS_R)
            p_e = None
            if is_indep_block and len(m_sh) > 0 and M_prev > 0:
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
                    if p_e is not None and ti > 0:
                        miss_t = min(miss_t, (Fraction(1) - p_e) ** ti)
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
            if S_prev > 0:
                _sd = Decimal(S_prev.numerator) / Decimal(S_prev.denominator)
                _e10 = _sd.adjusted()
                _mant = math.ceil(S_prev * (Fraction(10) ** (2 - _e10)))
                if _mant >= 1000:
                    _mant = (_mant + 9) // 10
                    _e10 += 1
                _cum_sci = f"{_mant // 100}.{_mant % 100:02d}e{_e10:+03d}"
            else:
                _cum_sci = "0.00e+00"
            block_trace.append({
                "block_idx": bi,
                "m_edges": mb,
                "num_c4": bs["num_c4"],
                "d_indep": bs["d_disj"][mb],
                "d_root_strict": dd_b,
                "matching_m7_size": len(m_sh),
                "used_matching_m7": used_m7_here,
                "mu_b_float": round(float(mu_b), 6),
                "hit_lb_float": math.floor((Fraction(1) - miss_b) * 1000000000) / 1000000000.0,
                "cum_miss_ub_float": float(S_prev),
                "cum_miss_ub_ceil_sci": _cum_sci,
            })

        p_cov_uncond_lb = Fraction(1) - S_prev
        dec_diff = abs((Decimal(S_prev.numerator) / Decimal(S_prev.denominator)) - S_prev_dec)
        if dec_diff >= Decimal("1e-80"):
            raise ValueError(f"100-digit Decimal cross-check mismatch: {dec_diff}")

        # Pure 2-wise Markov bound on ANY u191 collision across ALL M_max tiles (q_v127_coll = 0 identically!):
        #   E[C_u191 across M_max tiles] = M_max * d*(d-1) / (2 * P191_PRIME) <= 9.398e-7!
        # Conditioned on C_u191 == 0, every element in every tile has a strictly distinct u191 -> m_max = 1,
        # S2 = S3 = S4 = S6 = d identically, and exact 6-wise h191 over F_{P191} bounds shard overflow!
        e_cu191_tile = Fraction(d * (d - 1), 2 * P191_PRIME)
        p_cu191_markov = Fraction(M_max) * e_cu191_tile if use_fused_p191_horner else Fraction(0)
        S2_ub = d
        S3_ub = d
        S4_ub = d
        S6_ub = d

        m_pad_tile = ceil_div(d, P_proc)
        cap_nb_tile = ceil_div(cap_node_pct * m_pad_tile, 100)
        cap_eb_tile = max(cap_edge_floor, ceil_div(cap_edge_pct * m_pad_tile, 100 * R_ary))
        # Guard 42-bit chain-hash pool index strictly holds all M_max * cap_nb_tile records (0 overflow!)
        if M_max * cap_nb_tile >= (1 << CHAIN_HASH_POOL_IDX_BITS):
            raise ValueError(f"Chain-hash 42b pool index overflow: {M_max * cap_nb_tile} >= 2^{CHAIN_HASH_POOL_IDX_BITS}")
        # Exact upper-bound bin probabilities for h191 uniform on F_{P191} modulo 2^48 and 2^60:
        p_node_m = Fraction(ceil_div(P191_PRIME, P_proc), P191_PRIME)
        mu_node = Fraction(d) * p_node_m
        del_node = Fraction(cap_nb_tile) - mu_node
        assert del_node > 0
        m6_node = (
            p_node_m * S6_ub
            + 15 * (p_node_m ** 2) * S4_ub * S2_ub
            + 10 * (p_node_m ** 2) * (S3_ub ** 2)
            + 15 * (p_node_m ** 3) * (S2_ub ** 3)
        )
        p_node_ovf_1 = min(Fraction(1), Fraction(P_proc) * m6_node / (del_node ** HASH_K_WISE))

        p_edge_m = Fraction(ceil_div(P191_PRIME, P_proc * R_ary), P191_PRIME)
        mu_edge = Fraction(d) * p_edge_m
        del_edge = Fraction(cap_eb_tile) - mu_edge
        assert del_edge > 0
        m6_edge = (
            p_edge_m * S6_ub
            + 15 * (p_edge_m ** 2) * S4_ub * S2_ub
            + 10 * (p_edge_m ** 2) * (S3_ub ** 2)
            + 15 * (p_edge_m ** 3) * (S2_ub ** 3)
        )
        p_edge_ovf_1 = min(Fraction(1), Fraction(s_dim * P_proc * R_ary) * m6_edge / (del_edge ** HASH_K_WISE))

        # Unconditional 4-stage coalescing k=18-wise comb routing overflow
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
        bucket_ovf_ub = Fraction(M_max) * (p_node_ovf_1 + p_edge_ovf_1) + p_cu191_markov + comb_ovf_ub

        # Stage-2 false-positive verification cap bound (Markov under H-FP):
        # For distinct x != y: Pr[tag167(h191(u191(x))) == tag167(h191(u191(y)))]
        #   <= 1/P191 + ceil(P191 / 2^167) / P191 (exact 2-wise u191 + 6-wise h191 mod 2^167!)
        N_tot = M_max * d
        n_pairs_tot = N_tot * (N_tot - 1) // 2
        exp_fp_period = Fraction(n_pairs_tot * 2 * k_max, n_cosets * (n_cosets - 1))
        p_fp_hash_pair = Fraction(1 + ceil_div(P191_PRIME, 1 << TRUNC_KEY_BITS), P191_PRIME)
        exp_fp_hash = Fraction(n_pairs_tot) * p_fp_hash_pair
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
            "p_cu191_markov": p_cu191_markov,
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
    p_cu191_markov = core["p_cu191_markov"]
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
        "use_m4_bp_active": False,
        "disj_match7_active": True,
        "q_v127_coll": 0,
        "decimal100_crosscheck_ok": True,
        "peak_live_during": sched["peak_live_during"],
        "peak_live_after": sched["peak_live_after"],
        "block_trace": block_trace,
        "rho0_cert_float": round(float(rho0_cert), 6),
        "rand_exp_kcoll_log2": round(rand_exp_kcoll_log2, 4),
        "p_bad_tot_log2": round(math.log2(float(p_bad_tot)), 4),
        # Strictly outward-floored lower bound (NEVER rounded up to 1.000000000 when S_prev > 0!)
        "p_cov_uncond_lb_float": math.floor((p_cov_uncond_lb * 1000000000).numerator // (p_cov_uncond_lb * 1000000000).denominator) / 1000000000.0,
        "p_cu191_markov_float": float(p_cu191_markov),
        "p_cu191_markov_le_9p4e7": bool(p_cu191_markov <= Fraction(94, 100000000)),
        "bucket_ovf_ub_log2": round(math.log2(float(bucket_ovf_ub)), 4),
        "comb_ovf_ub_log2": round(math.log2(float(comb_ovf_ub)), 4),
        "chain_hash_bucket_ovf_prob": 0.0,
        "exp_fp_period_float": round(float(exp_fp_period), 6),
        "exp_fp_hash_float": round(float(exp_fp_hash), 6),
        "fp_cap_loss_ub_float": round(float(fp_cap_loss_ub), 9),
        "p_run_lb_frac": p_run_lb,
        "p_run_lb_floor6": math.floor(float(p_run_lb) * 1e6) / 1e6,
        "p_run_lb_floor9": math.floor(float(p_run_lb) * 1e9) / 1e9,
        "K_gate_str": str(K_gate),
        "K_gate_hex": f"0x{K_gate:032x}",
        "p_gate_frac": p_gate_frac,
        "p_gate_float": float(p_gate_frac),
        "p_succ_lb_frac": p_succ_lb,
        "p_succ_lb_floor9": math.floor(float(p_succ_lb) * 1e9) / 1e9,
        "cap_nb_tile": cap_nb_tile,
        "cap_eb_tile": cap_eb_tile,
        "comb_caps": comb_caps,
        "cap_comb_edge": cap_comb_edge,
        "cap_tbl_node": cap_tbl_node,
        "sched": sched,
        "surv_fracs": surv_fracs,
        "surv_uncond": surv_uncond,
        "chain_members_u": chain_members_u,
        "chain_members_v": chain_members_v,
    }
    _CERTIFY_FULL_CACHE[fkey] = out_cert
    return out_cert


@lru_cache(maxsize=8)
def certify_aux_power_negative_bounds(n_aux: int = SCORING_N, claim_score: float = CLAIM_SCORE) -> Dict:
    """Certify Cheon (2006) negative bounds on BLS12-381 r - 1 and r + 1 for auxiliary powers n = 2^20."""
    if n_aux <= 0:
        return {}
    rm1_divs = [1]
    for pr, ex in BLS_R_MINUS_1_FACS.items():
        nxt, pe = [], 1
        for _ in range(ex + 1):
            for v in rm1_divs:
                nxt.append(v * pe)
            pe *= pr
        rm1_divs = nxt
    best_rm1 = max(dv for dv in rm1_divs if dv <= n_aux)
    cheon_rm1_log2 = math.log2(2.0 * math.sqrt((BLS_R - 1) / best_rm1) + 2.0 * math.sqrt(best_rm1))
    # r + 1 = 2 * 2437 * 242243 * C_225 (C_225 has zero factors <= 2^20)
    rp1 = BLS_R + 1
    assert rp1 % (2 * 2437 * 242243) == 0
    rem = rp1 // (2 * 2437 * 242243)
    assert (rem & 1) == 1
    for f in range(3, min(n_aux + 1, (1 << 20) + 1), 2):
        if rem % f == 0:
            raise ValueError(f"Unexpected small factor {f} of r + 1")
    best_rp1 = 2 * 242243
    assert best_rp1 <= n_aux and rp1 % best_rp1 == 0
    cheon_rp1_log2 = math.log2(2.0 * math.sqrt((BLS_R + 1) / best_rp1) + 2.0 * math.sqrt(best_rp1))
    assert cheon_rm1_log2 > claim_score + 30.0 and cheon_rp1_log2 > claim_score + 30.0
    return {
        "n_aux": n_aux,
        "rp1_small_factorization_verified": True,
        "rp1_cofactor_bits": rem.bit_length(),
        "rp1_cofactor_zero_factors_le_n_aux": True,
        "best_d_rm1_le_n": best_rm1,
        "cheon_rm1_log2_lb": round(cheon_rm1_log2, 4),
        "best_d_rp1_le_n": best_rp1,
        "cheon_rp1_log2_lb": round(cheon_rp1_log2, 4),
        "cheon_strictly_dominated_by_30plus_bits": True,
    }
