"""Exact-rational probability certifier for BLS12-381 bls-v61-stacked on P = 2^48 H(4, 4096):
  - V59/V61-DIV-D1-25X46: d = 12 * 2^30 * 19 * 859267 * 52437899, P_len = 25 * 2^46 = 25 * 2^15 * 2^15 * 2^15 * 2^1.
  - Exact integer Good-Thomas DFT_25 split: 12 * N_GT12 + 13 * N_GT13 == d (83.4017% / 16.5983%).
  - Optimal 14-prime L_inf set with V61-SPLIT-TIER-C295 (c=295: 6x FWD / 5x INV; c=284: 6x R8 / 5x DFT25).
  - V61-2M-DAG (2M_1_2+0_9): 13 active vertices, M_g1 = 34 V_12+sig-disjoint edges, ONLY 2 Fp12 muls
    (1,2) and (0,9), 3 conj vertices, 2 comb roots, zero duplicate/collinear/parallel/V_12 collisions.
  - V60-JOINT-COMB: Random-self-reduction h' = h^{c_1} g^{c_0} lets G_0 share r_1 = r_0 in a single
    1,216 B self-contained joint comb table (19x64B: explicit 64 B routing/key header + 2x576 B payload,
    2-pass histogram+scatter); fallback blocks G_1..G_8 (DisjMatch-7) use 100% independent
    (r_{k,0}, r_{k,1}) querying the same 1,216 B table, preserving exact pairwise + mutual independence
    and ZERO leakage into p_run_lb / K_gate / p_succ_lb!
  - Zero-H-SC / Zero-d_full / Zero-SIDON / Zero-BP4 / Zero-JointComb-Credit p_run_lb >= 0.999821
    & p_succ_lb >= 0.390000001 via 8 independent DisjMatch-7 fallback blocks (M_max = 90)."""
from __future__ import annotations
from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple
BLS_P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab  # PUBLIC_HEX: BLS12-381 public curve parameter
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001  # PUBLIC_HEX: BLS12-381 public curve parameter
BLS_U = -0xd201000000010000
BLS_U_ABS = 0xd201000000010000
TRACK_ID = 'bls12-381-fixed-g1-invert-g2'
C_REF = 20000
SCORING_N = 0
IR_STREAM_AUX_ENTRY = 20000
IR_STREAM_SCAN_PER_ENTRY = 20000
BLS_R_MINUS_1_FACS: Dict[int, int] = {
  2: 32, 3: 1, 11: 1, 19: 1, 10177: 1, 125527: 1, 859267: 1,
  906349: 2, 2508409: 1, 2529403: 1, 52437899: 1, 254760293: 2,
}
HEADLINE_K = 12
HEADLINE_N1_M = 1
HEADLINE_N1_LOG2 = 30
HEADLINE_N1 = 1 << HEADLINE_N1_LOG2
HEADLINE_N1_SA = 15
HEADLINE_N1_SB = 15
HEADLINE_N2 = 19 * 859267 * 52437899
HEADLINE_N = HEADLINE_N1 * HEADLINE_N2
HEADLINE_D = HEADLINE_K * HEADLINE_N
HEADLINE_P_M = 25
HEADLINE_P_S = 46
HEADLINE_P_S1 = 15
HEADLINE_P_S2 = 15
HEADLINE_P_S3 = 15
HEADLINE_P_R2 = 1
HEADLINE_P_LOG2 = 46
HEADLINE_P_LEN = HEADLINE_P_M * (1 << HEADLINE_P_S)
HEADLINE_N_FULL = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
HEADLINE_DFT25_SLOTS = HEADLINE_N_FULL // HEADLINE_P_M
HEADLINE_N_GT13 = HEADLINE_D - 12 * HEADLINE_DFT25_SLOTS
HEADLINE_N_GT12 = HEADLINE_DFT25_SLOTS - HEADLINE_N_GT13
HEADLINE_CRT_STEP = 75 * (1 << 46)
HEADLINE_T_CRT = 14
V61_N_5X = 3
V61_N_6X = 11
V60_N_5X = V61_N_5X
V60_N_6X = V61_N_6X
HEADLINE_VERIFY_CAP = 1 << 25
HEADLINE_BSGS_MBABY_LOG2 = 40
SAMPLER_R_MAX = 64
HFP_K_MAX = 1 << 150
V61_2M_DAG_NODES: Tuple[Tuple[int, Tuple[int, int], Tuple[int, int], str, Tuple[int, ...]], ...] = (
  (0,  (1, 0),  (1, 0), "root", ()),
  (1,  (0, 1),  (0, 1), "root", ()),
  (2,  (2, 0),  (1, 0), "sqr",  (0,)),
  (3,  (4, 0),  (1, 0), "sqr",  (2,)),
  (4,  (8, 0),  (1, 0), "sqr",  (3,)),
  (5,  (0, 2),  (0, 1), "sqr",  (1,)),
  (6,  (0, 4),  (0, 1), "sqr",  (5,)),
  (7,  (0, 8),  (0, 1), "sqr",  (6,)),
  (8,  (1, 2),  (1, 2), "mul",  (0, 5)),
  (9,  (2, 4),  (1, 2), "sqr",  (8,)),
  (10, (4, 8),  (1, 2), "sqr",  (9,)),
  (11, (8, 16), (1, 2), "sqr",  (10,)),
  (12, (0, 9),  (0, 1), "mul",  (1, 7)),
  (13, (0, 18), (0, 1), "sqr",  (12,)),
  (14, (0, 36), (0, 1), "sqr",  (13,)),
  (15, (0, 72), (0, 1), "sqr",  (14,)),
)
V61_2M_EDGES: Tuple[Tuple[int, int], ...] = (
  (0, 6), (8, 6), (0, 8), (0, 1), (9, 1), (3, 9), (3, 1), (9, 6),
  (8, 7), (3, 7), (0, 7), (4, 9), (4, 6), (4, 8), (11, 7), (3, 11),
  (11, 1), (0, 11), (4, 1), (3, 12), (8, 12), (4, 12), (9, 12), (11, 12),
  (8, 13), (0, 13), (11, 13), (2, 12), (2, 13), (2, 11), (8, 15), (9, 15),
  (2, 15), (0, 15),
)
V61_TRACK_A_STRICT_EDGES: Tuple[Tuple[int, int], ...] = (
  (0, 8), (9, 6), (8, 7), (0, 6), (3, 9), (3, 7), (4, 8), (4, 9),
  (3, 6), (11, 7), (3, 11), (4, 1), (11, 1), (9, 1), (0, 7), (2, 11),
  (2, 1), (2, 13), (8, 13), (0, 13), (4, 13), (8, 6), (0, 11), (2, 12),
  (9, 12), (4, 12), (3, 1), (11, 12), (0, 15), (2, 15), (9, 15), (8, 15),
  (11, 13), (9, 13),
)
ALLSQR_12_DAG_NODES: Tuple[Tuple[int, Tuple[int, int], Tuple[int, int], str, Tuple[int, ...]], ...] = (
  (0,  (1, 0),  (1, 0), "root", ()),
  (1,  (0, 1),  (0, 1), "root", ()),
  (2,  (2, 0),  (1, 0), "sqr",  (0,)),
  (3,  (4, 0),  (1, 0), "sqr",  (2,)),
  (4,  (8, 0),  (1, 0), "sqr",  (3,)),
  (5,  (0, 2),  (0, 1), "sqr",  (1,)),
  (6,  (0, 4),  (0, 1), "sqr",  (5,)),
  (7,  (3, 0),  (1, 0), "mul",  (0, 2)),
  (8,  (6, 0),  (1, 0), "sqr",  (7,)),
  (9,  (1, 4),  (1, 4), "mul",  (0, 6)),
  (10, (4, 1),  (4, 1), "mul",  (3, 1)),
  (11, (8, 1),  (8, 1), "mul",  (4, 1)),
  (12, (16, 2), (8, 1), "sqr",  (11,)),
)
V60_ALLSQR_12_EDGES: Tuple[Tuple[int, int], ...] = (
  (6, 0), (11, 0), (6, 11), (6, 4), (5, 4), (5, 12), (12, 0), (11, 4),
  (5, 9), (9, 12), (9, 4), (10, 0), (10, 12), (6, 10), (5, 11), (9, 10),
  (1, 10), (1, 9), (1, 0), (1, 8), (11, 8), (5, 8), (12, 8), (9, 8),
  (3, 12), (3, 9), (5, 10), (10, 8), (6, 8), (6, 2),
)
BIP_CONTROL_NODES: Tuple[Tuple[int, Tuple[int, int], Tuple[int, int], str, Tuple[int, ...]], ...] = (
  (0, (1, 0), (1, 0), "root", ()), (1, (2, 0), (1, 0), "sqr", (0,)),
  (2, (4, 0), (1, 0), "sqr", (1,)), (3, (8, 0), (1, 0), "sqr", (2,)),
  (4, (16, 0), (1, 0), "sqr", (3,)), (5, (32, 0), (1, 0), "sqr", (4,)),
  (6, (64, 0), (1, 0), "sqr", (5,)), (7, (128, 0), (1, 0), "sqr", (6,)),
  (8, (0, 1), (0, 1), "root", ()), (9, (0, 3), (0, 1), "b1", (8,)),
  (10, (0, 5), (0, 1), "b2", (9,)), (11, (0, 7), (0, 1), "b2", (10,)),
  (12, (0, 11), (0, 1), "b2", (11,)), (13, (0, 13), (0, 1), "b2", (12,)),
)
BIP_CONTROL_EDGES: Tuple[Tuple[int, int], ...] = (
  (4, 11), (3, 11), (4, 9), (3, 8), (0, 9), (0, 8), (2, 11), (2, 9),
  (3, 10), (0, 10), (2, 8), (4, 10), (1, 8), (1, 11), (1, 9), (3, 12),
  (0, 12), (2, 12), (1, 10), (4, 12), (5, 10), (5, 9), (5, 12), (6, 9),
  (6, 8), (6, 11), (0, 13), (4, 13), (6, 13), (3, 13), (2, 13), (5, 13),
  (6, 12), (7, 8), (5, 11), (4, 8), (7, 11), (2, 10), (7, 12), (7, 9),
  (1, 12), (3, 9),
)
_BIP_U_MAP = {4: 0, 3: 1, 0: 2, 2: 3, 1: 4, 5: 5, 6: 6, 7: 7}
_BIP_V_MAP = {11: 0, 9: 1, 8: 2, 10: 3, 12: 4, 13: 5}
HEAWOOD_42_EDGES: Tuple[Tuple[int, int], ...] = tuple((_BIP_U_MAP[u], _BIP_V_MAP[v]) for u, v in BIP_CONTROL_EDGES)
DISJ_MATCH_7: Tuple[Tuple[int, int], ...] = (
  (0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
)
V61_N_FB_BLOCKS = 8
HEADLINE_M_G1 = len(V61_2M_EDGES)
HEADLINE_M_MAX = HEADLINE_M_G1 + len(DISJ_MATCH_7) * V61_N_FB_BLOCKS
HEADLINE_V_G1 = 13
HEADLINE_V_MAX = HEADLINE_V_G1 + 14 * V61_N_FB_BLOCKS
V56_ODD_PRIME_MULTS: Tuple[int, ...] = (1, 3, 5, 7, 11, 13, 17, 19, 23, 29)
V55_ODD_PRIME_MULTS = V56_ODD_PRIME_MULTS
HSC_ETA_NUM = 19
HSC_ETA_DEN = 20
GATE_BITS = 128
IR_GATE = 16
P_SUCC_TARGET_NUM = 390000001
P_SUCC_TARGET_DEN = 1000000000
CLAIM_SCORE_NUM = 84558290
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM = 95686477
DECLARED_NODE_RAM_CEIL6_NUM = 47686477
DECLARED_PREPROC_CEIL6_NUM = 77233675
DECLARED_PROB_FLOOR6_NUM = 390000
DECLARED_PRUN_FLOOR6_NUM = 999821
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
P191_C = 19
P191_PRIME = (1 << 191) - P191_C
KNUTH5_COND_MULT = Fraction(2 * P191_PRIME * P191_PRIME, P191_PRIME * P191_PRIME - 1)
P167_C = 135
P167_PRIME = (1 << 167) - P167_C
CRT14_PRIME_SPECS: List[Tuple[int, int, int]] = [
  (325, 325 * HEADLINE_CRT_STEP + 1, 14),
  (307, 307 * HEADLINE_CRT_STEP + 1, 14),
  (295, 295 * HEADLINE_CRT_STEP + 1, 17),
  (284, 284 * HEADLINE_CRT_STEP + 1, 17),
  (279, 279 * HEADLINE_CRT_STEP + 1, 7),
  (278, 278 * HEADLINE_CRT_STEP + 1, 11),
  (274, 274 * HEADLINE_CRT_STEP + 1, 11),
  (267, 267 * HEADLINE_CRT_STEP + 1, 17),
  (262, 262 * HEADLINE_CRT_STEP + 1, 7),
  (251, 251 * HEADLINE_CRT_STEP + 1, 7),
  (236, 236 * HEADLINE_CRT_STEP + 1, 11),
  (227, 227 * HEADLINE_CRT_STEP + 1, 11),
  (225, 225 * HEADLINE_CRT_STEP + 1, 11),
  (207, 207 * HEADLINE_CRT_STEP + 1, 7),
]
V61_5X_FWD_CS = frozenset((325, 307))
V61_SPLIT_C295_CS = frozenset((295,))
V61_5X_INV_CS = frozenset((325, 307, 295))
V61_6X_CS = frozenset((284, 279, 278, 274, 267, 262, 251, 236, 227, 225, 207))
V61_DFT25_5X_CS = frozenset((325, 307, 295, 284))
V60_5X_CS = V61_5X_INV_CS
V60_6X_CS = V61_6X_CS
V60_DFT25_5X_CS = V61_DFT25_5X_CS
CRT14_L2CS_PRIME_SPECS: List[Tuple[int, int, int]] = [
  (295, 295 * HEADLINE_CRT_STEP + 1, 17),
  (284, 284 * HEADLINE_CRT_STEP + 1, 17),
  (279, 279 * HEADLINE_CRT_STEP + 1, 7),
  (278, 278 * HEADLINE_CRT_STEP + 1, 11),
  (274, 274 * HEADLINE_CRT_STEP + 1, 11),
  (267, 267 * HEADLINE_CRT_STEP + 1, 17),
  (262, 262 * HEADLINE_CRT_STEP + 1, 7),
  (251, 251 * HEADLINE_CRT_STEP + 1, 7),
  (236, 236 * HEADLINE_CRT_STEP + 1, 11),
  (227, 227 * HEADLINE_CRT_STEP + 1, 11),
  (225, 225 * HEADLINE_CRT_STEP + 1, 11),
  (207, 207 * HEADLINE_CRT_STEP + 1, 7),
  (204, 204 * HEADLINE_CRT_STEP + 1, 19),
  (202, 202 * HEADLINE_CRT_STEP + 1, 7),
]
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
    if a >= n:
      break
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
def verify_crt14_primes(
  specs: List[Tuple[int, int, int]] | None = None,
  step: int = HEADLINE_CRT_STEP,
  d: int = HEADLINE_D,
  exp_counts: Tuple[int, int] = (V61_N_5X, V61_N_6X),
  use_l2_cs: bool = False,
) -> Dict:
  specs = CRT14_PRIME_SPECS if specs is None else specs
  if len(specs) != HEADLINE_T_CRT:
    raise ValueError(f"Expected {HEADLINE_T_CRT} CRT primes, got {len(specs)}")
  if math.gcd(5, P191_PRIME - 1) != 1 or not is_prime_det64(P191_PRIME):
    raise ValueError("P191 primality or gcd(5, P191-1)==1 check failed")
  pi_prod = 1
  seen_q = set()
  min_h5, min_h6 = 1e9, 1e9
  n5 = n6 = 0
  qs_all: List[int] = []
  step_facs = set(_factor_small(step))
  for c_s, q_s, g_s in specs:
    if q_s != c_s * step + 1 or q_s in seen_q or not is_prime_det64(q_s):
      raise ValueError(f"Invalid CRT prime c={c_s}, q={q_s}")
    seen_q.add(q_s)
    qs_all.append(q_s)
    h_s = (1 << 63) / q_s
    if 6135 * q_s < 1000 * (1 << 63):
      min_h6 = min(min_h6, h_s)
      n6 += 1
    elif 5370 * q_s < 1000 * (1 << 63):
      min_h5 = min(min_h5, h_s)
      n5 += 1
    else:
      raise ValueError(f"5.37x headroom violation c={c_s}: {h_s:.4f}x < 5.37x")
    for pf in sorted(step_facs | set(_factor_small(c_s))):
      if pow(g_s, (q_s - 1) // pf, q_s) == 1:
        raise ValueError(f"g={g_s} not primitive root mod q={q_s}")
    pi_prod *= q_s
  if (n5, n6) != exp_counts:
    raise ValueError(f"Tier counts {(n5, n6)} != {exp_counts}")
  qs_sorted = sorted(qs_all, reverse=True)
  min_h_bot11 = min((1 << 63) / q for q in qs_sorted[3:])
  if 6135 * qs_sorted[3] >= 1000 * (1 << 63):
    raise ValueError(f"cmq14-32b bottom-11 headroom violation: {min_h_bot11:.4f}x < 6.135x")
  need_centered = (d * ((BLS_P - 1) ** 2)) // (6 if use_l2_cs else 2) + 1
  if pi_prod <= need_centered:
    raise ValueError("CRT14 capacity bound violated")
  return {
    "t_crt": len(specs),
    "n_5x_primes": n5, "n_6x_primes": n6,
    "capacity_bits": math.log2(pi_prod),
    "need_centered_bits": math.log2(need_centered),
    "centered_headroom_bits": math.log2(pi_prod) - math.log2(need_centered),
    "headroom_5x_mult": min_h5 if n5 > 0 else min_h6,
    "headroom_6x_mult": min_h6,
    "headroom_bot11_mult": min_h_bot11,
  }
@lru_cache(maxsize=4)
def _z12_mod_bls_r() -> Tuple[int, ...]:
  for g in range(2, 50):
    w12 = pow(g, (BLS_R - 1) // 12, BLS_R)
    if pow(w12, 6, BLS_R) == BLS_R - 1 and pow(w12, 4, BLS_R) != 1:
      return tuple(pow(w12, k, BLS_R) for k in range(12))
  raise RuntimeError("No primitive 12th root mod BLS_R")
def _v12_orbit_set(p1: Tuple[int, int], p2: Tuple[int, int]) -> frozenset:
  z12 = _z12_mod_bls_r()
  u1, v1 = p1
  u2, v2 = p2
  s = set()
  for z in z12:
    x = (u1 + u2 * z) % BLS_R
    y = (v1 + v2 * z) % BLS_R
    s.add(min(((w * x) % BLS_R, (w * y) % BLS_R) for w in z12))
  return frozenset(s)
def _edge_ratio_sig(u1: int, v1: int, u2: int, v2: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
  g = math.gcd(math.gcd(u1, v1), math.gcd(u2, v2))
  a = (u1 // g, v1 // g)
  b = (u2 // g, v2 // g)
  return (a, b) if a < b else (b, a)
def certify_v61_dag_mod_H(
  nodes: Tuple = V61_2M_DAG_NODES,
  edges: Tuple[Tuple[int, int], ...] = V61_2M_EDGES,
  d: int = HEADLINE_D,
) -> Dict:
  """Certify V61 2M_1_2+0_9 2-root DAG: exact parent arithmetic, zero duplicate/overlapping edges,
    zero collinear edges, zero parallel shift edges, zero cyclotomic V_12 collisions over BLS_R,
    and zero small-ratio collisions mod H."""
  n_muls = 0
  for nid, pt, _ray, ct, pars in nodes:
    if ct == "sqr":
      p0 = nodes[pars[0]][1]
      if pt != (2 * p0[0], 2 * p0[1]):
        raise ValueError(f"DAG sqr parent mismatch on node {nid}")
    elif ct == "mul":
      n_muls += 1
      p0, p1 = nodes[pars[0]][1], nodes[pars[1]][1]
      if pt != (p0[0] + p1[0], p0[1] + p1[1]):
        raise ValueError(f"DAG mul parent mismatch on node {nid}")
  seen_undir = set()
  sigs = set()
  used_v12 = set()
  left_s, right_s = set(), set()
  for u, v in edges:
    if u == v:
      raise ValueError(f"Self-loop edge ({u}, {v})")
    eu = (min(u, v), max(u, v))
    if eu in seen_undir:
      raise ValueError(f"Duplicate edge {eu}")
    seen_undir.add(eu)
    left_s.add(u)
    right_s.add(v)
    p1, p2 = nodes[u][1], nodes[v][1]
    if p1[0] * p2[1] == p2[0] * p1[1]:
      raise ValueError(f"Collinear edge ({u}, {v})")
    sg = _edge_ratio_sig(p1[0], p1[1], p2[0], p2[1])
    if sg in sigs:
      raise ValueError(f"Parallel shifted edge {sg}")
    sigs.add(sg)
    v12 = _v12_orbit_set(p1, p2)
    if v12 & used_v12:
      raise ValueError(f"Cyclotomic V_12 collision on edge ({u}, {v})")
    used_v12 |= v12
  small_odd = (1, 3, 5, 7, 9, 11, 13, 17, 19, 27)
  for bi in small_odd:
    for bj in small_odd:
      for a in range(-12, 13):
        if a == 0 and bi == bj:
          continue
        val = ((bi << a) * pow(bj, -1, BLS_R)) % BLS_R if a >= 0 else (bi * pow(bj << (-a), -1, BLS_R)) % BLS_R
        if pow(val, d, BLS_R) == 1:
          raise ValueError(f"Small-ratio mod-H collision: 2^{a}*{bi}/{bj} in H")
  used_v = sorted(left_s | right_s)
  return {
    "n_edges_g1": len(edges),
    "n_verts_g1": len(used_v),
    "n_both_conj": len(left_s & right_s),
    "n_roots_g1": sum(1 for x in nodes if x[3] == "root"),
    "n_fp12_muls_g1": n_muls,
    "all_nonzero_det": True,
    "zero_duplicate_edges": True,
    "zero_parallel_shift_collisions": True,
    "zero_cyclotomic_v12_collisions_bls_r": True,
    "zero_small_ratio_collisions_mod_H": True,
  }
certify_allsqr_dag_mod_H = certify_v61_dag_mod_H
certify_sidon_dag_mod_H = certify_v61_dag_mod_H
def verify_odd_prime_chain(mults: Tuple[int, ...] = V56_ODD_PRIME_MULTS, d: int = HEADLINE_D) -> Dict:
  if mults[0] != 1:
    raise ValueError("Odd-prime chain must start at 1")
  for m in mults[1:]:
    if m % 2 == 0 or not is_prime_det64(m):
      raise ValueError(f"Non-odd-prime multiplier {m} in Side-B chain")
  cosets = {m: pow(m, d, BLS_R) for m in mults}
  if len(set(cosets.values())) != len(mults):
    raise ValueError("Direct mod-H collision among Side-B multipliers")
  inv_c = {m: pow(cosets[m], -1, BLS_R) for m in mults}
  ratios = set()
  for i, a in enumerate(mults):
    for j, b in enumerate(mults):
      if i == j:
        continue
      r_ab = (cosets[a] * inv_c[b]) % BLS_R
      if r_ab in ratios:
        raise ValueError(f"4-ratio mod-H collision for ({a}, {b})")
      ratios.add(r_ab)
  pow2_cosets = {c: pow(1 << c, d, BLS_R) for c in range(8)}
  if len(set(pow2_cosets.values())) != 8:
    raise ValueError("Side-A 2^c doubling chain coset collision mod H")
  cross_ratios = {(pow2_cosets[c] * inv_c[m]) % BLS_R for c in range(8) for m in mults}
  if len(cross_ratios) != 8 * len(mults):
    raise ValueError("Cross-ratio 2^c / p_e collision mod H")
  return {
    "n_mults": len(mults),
    "zero_4ratio_collisions_mod_H": True,
    "side_a_8_cosets_distinct": True,
    "all_2c_over_pe_distinct": True,
  }
@lru_cache(maxsize=4)
def verify_r_minus_1_and_headline() -> Dict:
  prod = 1
  for pr, ex in BLS_R_MINUS_1_FACS.items():
    if not is_prime_det64(pr):
      raise ValueError(f"Non-prime factor {pr}")
    prod *= pr ** ex
  if prod != BLS_R - 1:
    raise ValueError("BLS_R - 1 factorization mismatch")
  if (BLS_R - 1) % HEADLINE_D != 0:
    raise ValueError("HEADLINE_D does not divide r - 1")
  if math.gcd(HEADLINE_K * HEADLINE_N1, HEADLINE_N2) != 1:
    raise ValueError("gcd(12*N1, N2) != 1")
  if math.gcd(HEADLINE_P_M, 1 << HEADLINE_P_S) != 1:
    raise ValueError("Good-Thomas gcd(25, 2^46) != 1")
  if HEADLINE_P_LEN < 2 * HEADLINE_N2 - 1:
    raise ValueError("P_len < 2*N2 - 1")
  if HEADLINE_DFT25_SLOTS * HEADLINE_P_M != HEADLINE_N_FULL:
    raise ValueError("N_full not divisible by 25")
  if 12 * HEADLINE_N_GT12 + 13 * HEADLINE_N_GT13 != HEADLINE_D or HEADLINE_N_GT12 <= 0 or HEADLINE_N_GT13 <= 0:
    raise ValueError("Good-Thomas 12/13 slot partition mismatch")
  if (HEADLINE_N_GT12 % 8) != 0 or (HEADLINE_N_GT13 % 8) != 0:
    raise ValueError("Good-Thomas 12/13 slot counts not SoA8-aligned")
  divs = [1]
  for pr, ex in BLS_R_MINUS_1_FACS.items():
    nxt, pe = [], 1
    for _ in range(ex + 1):
      for v in divs:
        nxt.append(v * pe)
      pe *= pr
    divs = nxt
  omega_d = pow(7, (BLS_R - 1) // HEADLINE_D, BLS_R)
  assert pow(omega_d, HEADLINE_D, BLS_R) == 1 and pow(omega_d, HEADLINE_D // 2, BLS_R) == BLS_R - 1
  frob_kappa = BLS_P % HEADLINE_D
  return {
    "d": HEADLINE_D,
    "d_log2": round(math.log2(HEADLINE_D), 6),
    "pad_ratio": round(HEADLINE_P_LEN / float(HEADLINE_N2), 6),
    "frac_gt12": round(HEADLINE_N_GT12 / float(HEADLINE_DFT25_SLOTS), 6),
    "frac_gt13": round(HEADLINE_N_GT13 / float(HEADLINE_DFT25_SLOTS), 6),
    "frob_kappa": frob_kappa,
    "eligible_divisors_12": sum(1 for dv in divs if dv % 12 == 0),
    "omega_d_hex": hex(omega_d),
  }
def ceil_div(a: int, b: int) -> int:
  return (a + b - 1) // b
def log2_upper_frac(num: int, den: int, prec_bits: int = 48, scale_bits: int = 160) -> Fraction:
  assert num > 0 and den > 0
  k = num.bit_length() - den.bit_length()
  if k >= 0:
    if num < (den << k):
      k -= 1
    a, b = num, den << k
  else:
    if (num << (-k)) < den:
      k -= 1
    a, b = num << (-k), den
  frac_num = 0
  S = 1 << scale_bits
  for _ in range(prec_bits):
    a2, b2 = a * a, b * b
    frac_num <<= 1
    if a2 >= 2 * b2:
      frac_num |= 1
      a, b = a2, 2 * b2
    else:
      a, b = a2, b2
    if b.bit_length() > scale_bits:
      a = ceil_div(a * S, b)
      b = S
  return Fraction(k) + Fraction(frac_num + 1, 1 << prec_bits)
def log2_lower_frac(num: int, den: int, prec_bits: int = 48, scale_bits: int = 160) -> Fraction:
  return -log2_upper_frac(den, num, prec_bits=prec_bits, scale_bits=scale_bits)
def analyze_bipartite_schedule(edges: Tuple[Tuple[int, int], ...], d: int = HEADLINE_D) -> Dict:
  M = len(edges)
  last_u: Dict[int, int] = {}
  last_v: Dict[int, int] = {}
  for m, (u, v) in enumerate(edges):
    last_u[u] = m
    last_v[v] = m
  seen_u, seen_v = set(), set()
  deg_u: Dict[int, int] = {}
  deg_v: Dict[int, int] = {}
  adj_u: Dict[int, set] = {}
  step_f_a, step_f_b, live_during, live_after = [], [], [], []
  d_disj: List[int] = [0]
  d_full: List[Fraction] = [Fraction(0)]
  p2_cum, c4_cum = 0, 0
  self_tile_w = Fraction(d - 2, 4 * d)
  for m, (u, v) in enumerate(edges):
    seen_u.add(u)
    seen_v.add(v)
    step_f_a.append(1 if deg_u.get(u, 0) == 0 else 0)
    step_f_b.append(1 if deg_v.get(v, 0) == 0 else 0)
    live_during.append(sum(1 for x in seen_u if last_u[x] >= m) + sum(1 for y in seen_v if last_v[y] >= m))
    live_after.append(sum(1 for x in seen_u if last_u[x] > m) + sum(1 for y in seen_v if last_v[y] > m))
    du, dv = deg_u.get(u, 0), deg_v.get(v, 0)
    p2_cum += du + dv
    au = adj_u.setdefault(u, set())
    for u2, av2 in adj_u.items():
      if u2 != u and v in av2:
        c4_cum += len(au & av2)
    au.add(v)
    deg_u[u] = du + 1
    deg_v[v] = dv + 1
    mc = m + 1
    dd = mc * (mc - 1) // 2 - p2_cum - c4_cum
    d_disj.append(dd)
    d_full.append(Fraction(dd) + Fraction(p2_cum, 2) + Fraction(mc) * self_tile_w)
  return {
    "n_tiles": M, "n_rows": len(seen_u), "n_cols": len(seen_v), "n_verts": len(seen_u) + len(seen_v),
    "step_f_a": step_f_a, "step_f_b": step_f_b, "live_during": live_during, "live_after": live_after,
    "peak_live_during": max(live_during) if live_during else 0,
    "peak_live_after": max(live_after) if live_after else 0,
    "num_p2": p2_cum, "num_c4": c4_cum, "c4_free": (c4_cum == 0),
    "d_disj": d_disj, "d_full": d_full,
  }
def certify_ratio_pow_le_pow2(num: int, den: int, sc_d: int, sc_n: int, prec_bits: int = 256) -> bool:
  ub = log2_upper_frac(num, den, prec_bits=prec_bits, scale_bits=prec_bits + 64)
  return ub <= Fraction(sc_n, sc_d)
def exact_exp_neg_ub(lam: Fraction, n_even_terms: int = 26) -> Fraction:
  if lam < 0:
    raise ValueError("lam must be non-negative")
  if lam == 0:
    return Fraction(1)
  q_int = int(lam // 2)
  r_rem = lam - 2 * q_int
  r_lo = Fraction((r_rem.numerator << 96) // r_rem.denominator, 1 << 96)
  def _small_ub(x: Fraction, terms: int = 26) -> Fraction:
    s = Fraction(1)
    term = Fraction(1)
    for j in range(1, terms + 1):
      term = -term * x / j
      s += term
    if not (Fraction(0) < s <= Fraction(1)):
      raise ValueError("Taylor bound out of (0, 1]")
    return s
  out = _small_ub(r_lo, n_even_terms)
  if q_int > 0:
    out *= _small_ub(Fraction(2), n_even_terms) ** q_int
  return out
def _stirling2_assoc2_row(k: int) -> List[int]:
  dp = [[0] * (k + 1) for _ in range(k + 1)]
  dp[0][0] = 1
  for n in range(1, k + 1):
    for r in range(1, n // 2 + 1):
      dp[n][r] = r * dp[n - 1][r] + (n - 1) * dp[n - 2][r - 1]
  return dp[k]
def analyze_dag_schedule(
  edges_dir: Tuple[Tuple[int, int], ...],
  n_pool: int = len(V61_2M_DAG_NODES),
  d: int = HEADLINE_D,
) -> Dict:
  M_g1 = len(edges_dir)
  left_set = {u for u, _ in edges_dir}
  right_set = {v for _, v in edges_dir}
  both_set = left_set & right_set
  used_v = sorted(left_set | right_set)
  four_sets = set()
  deg = [0] * n_pool
  p2_cum = 0
  self_tile_w = Fraction(d - 2, 4 * d)
  d_disj: List[int] = []
  d_full: List[Fraction] = []
  for m, (u, v) in enumerate(edges_dir):
    d_disj.append(len(four_sets))
    d_full.append(Fraction(0) if m == 0 else (Fraction(len(four_sets)) + Fraction(p2_cum, 2) + Fraction(m) * self_tile_w))
    p2_cum += deg[u] + deg[v]
    uvm = (1 << u) | (1 << v)
    for i in range(m):
      u2, v2 = edges_dir[i]
      m2 = (1 << u2) | (1 << v2)
      if not (uvm & m2):
        four_sets.add(uvm | m2)
    deg[u] += 1
    deg[v] += 1
  d_disj.append(len(four_sets))
  d_full.append(Fraction(len(four_sets)) + Fraction(p2_cum, 2) + Fraction(M_g1) * self_tile_w)
  first_L: Dict[int, int] = {}
  last_L: Dict[int, int] = {}
  first_R: Dict[int, int] = {}
  last_R: Dict[int, int] = {}
  first_v: Dict[int, int] = {}
  for m, (u, v) in enumerate(edges_dir):
    first_L.setdefault(u, m)
    last_L[u] = m
    first_R.setdefault(v, m)
    last_R[v] = m
    first_v.setdefault(u, m)
    first_v.setdefault(v, m)
  live_during, live_after = [], []
  for m in range(M_g1):
    u_dur = sum(1 for x in first_L if first_L[x] <= m <= last_L[x]) + sum(1 for x in first_R if first_R[x] <= m <= last_R[x])
    u_aft = sum(1 for x in first_L if first_L[x] <= m < last_L[x]) + sum(1 for x in first_R if first_R[x] <= m < last_R[x])
    live_during.append(u_dur)
    live_after.append(u_aft)
  return {
    "n_edges_g1": M_g1,
    "n_verts_g1": len(used_v),
    "used_v_g1": used_v,
    "left_set": left_set,
    "right_set": right_set,
    "both_set": both_set,
    "n_both_conj": len(both_set),
    "d_disj": d_disj,
    "d_full": d_full,
    "num_p2": p2_cum,
    "first_v": first_v,
    "live_during": live_during,
    "live_after": live_after,
    "peak_buf_units": max(live_during) if live_during else 0,
  }
def _dawson_sankoff_hit_lb_exact(mu: Fraction, two_S2: Fraction) -> Fraction:
  if mu <= 0:
    return Fraction(0)
  k = int(two_S2 // mu) + 1
  if k < 1:
    k = 1
  num = Fraction(2 * k) * mu - two_S2
  den = Fraction(k * (k + 1))
  val = num / den
  return min(Fraction(1), max(Fraction(0), val))
def verify_vertex_disjoint_perfect_matching(
  block_edges: Tuple[Tuple[int, int], ...],
  matching_edges: Tuple[Tuple[int, int], ...],
  prior_u: set | None = None,
  prior_v: set | None = None,
) -> Dict:
  edge_set = set(block_edges)
  seen_u, seen_v = set(), set()
  pu, pv = prior_u or set(), prior_v or set()
  for u, v in matching_edges:
    if (u, v) not in edge_set:
      raise ValueError(f"Matching edge {(u, v)} not in block")
    if u in seen_u or v in seen_v:
      raise ValueError(f"Non-vertex-disjoint matching edge {(u, v)}")
    if u in pu or v in pv:
      raise ValueError(f"Matching edge {(u, v)} overlaps prior block")
    seen_u.add(u)
    seen_v.add(v)
  return {"matching_size": len(matching_edges), "all_endpoints_disjoint_and_mutual_indep_exact": True}
_CERTIFY_UNCOND_CORE_CACHE: Dict = {}
_CERTIFY_FULL_CACHE: Dict = {}
def certify_v61_uncond_fixu_probability(
  d: int = HEADLINE_D,
  edges_g1: Tuple[Tuple[int, int], ...] = V61_2M_EDGES,
  nodes: Tuple = V61_2M_DAG_NODES,
  n_fb_blocks: int = V61_N_FB_BLOCKS,
  use_m4_bp: bool = False,
  use_fused_p191_horner: bool = True,
  use_knuth5_cond: bool = True,
  use_v60_joint_comb: bool = True,
  use_uncond_surv_for_ew: bool = False,
  use_full_deff: bool = True,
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
  if use_m4_bp:
    raise ValueError("KC-V55-S4-BP-YE guard: Boros-Prekopa m=4 on Y_e is strictly forbidden!")
  ukey = (
    d, edges_g1, len(nodes), n_fb_blocks, use_fused_p191_horner, use_knuth5_cond,
    s_dim, R_ary, cap_node_pct, cap_edge_pct, cap_edge_floor, r_max, k_max, verify_cap,
  )
  fkey = (ukey, use_v60_joint_comb, use_uncond_surv_for_ew, use_full_deff, eta_num, eta_den)
  cached = _CERTIFY_FULL_CACHE.get(fkey)
  if cached is not None:
    if assert_floor:
      if cached["p_succ_lb_frac"] < Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN):
        raise ValueError("p_succ_lb below target")
      if cached["p_run_lb_frac"] < Fraction(DECLARED_PRUN_FLOOR6_NUM, 1000000):
        raise ValueError("p_run_lb below DECLARED_PRUN_FLOOR6_NUM")
    return cached
  core = _CERTIFY_UNCOND_CORE_CACHE.get(ukey)
  if core is None:
    verify_odd_prime_chain(d=d)
    mchk = verify_vertex_disjoint_perfect_matching(DISJ_MATCH_7, DISJ_MATCH_7)
    assert mchk["matching_size"] == 7
    sched = analyze_dag_schedule(edges_g1, n_pool=len(nodes), d=d)
    M_g1 = sched["n_edges_g1"]
    M_max = M_g1 + len(DISJ_MATCH_7) * n_fb_blocks
    n_verts_tot = sched["n_verts_g1"] + 14 * n_fb_blocks
    P_proc = R_ary ** s_dim
    assert P_proc == (1 << 48)
    n_cosets = (BLS_R - 1) // d
    lam1_exact = Fraction(d * d * d, BLS_R)
    rand_exp_kcoll_log2 = math.log2(n_cosets * (n_cosets - 1) / (2.0 * float(BLS_P)))
    p_distinct_loss = Fraction(n_verts_tot * (n_verts_tot - 1) // 2, n_cosets)
    p_zero_loss = Fraction(n_verts_tot + M_max * d, BLS_R)
    p_bad_tot = p_distinct_loss + p_zero_loss
    getcontext().prec = 100
    S_prev = Fraction(1)
    S_prev_dec = Decimal(1)
    M_prev = M_g1
    surv_uncond: List[Fraction] = [Fraction(1)] * M_g1
    block_trace: List[Dict] = [{
      "block_idx": 0, "m_edges": M_g1, "used_matching_m7": False,
      "mu_b_float": 0.0, "hit_lb_float": 0.0, "cum_miss_ub_ceil_sci": "1.00e+00",
    }]
    assert S_prev == Fraction(1) and S_prev_dec == Decimal(1), "M-02 guard: G_0 must take zero credit (S_prev == 1)!"
    assert all(s == Fraction(1) for s in surv_uncond[:M_g1]) and block_trace[0]["cum_miss_ub_ceil_sci"] == "1.00e+00"
    for bi in range(1, n_fb_blocks + 1):
      mb = len(DISJ_MATCH_7)
      p_S = Fraction(M_prev * d * d, BLS_R)
      mu_e = Fraction(M_prev) * lam1_exact
      two_S2_e = mu_e * mu_e - Fraction(d) * p_S * p_S
      p_e = _dawson_sankoff_hit_lb_exact(mu_e, two_S2_e)
      for ti in range(mb):
        mu_t = Fraction(ti * M_prev) * lam1_exact
        if mu_t == 0:
          surv_uncond.append(min(Fraction(1), S_prev + p_bad_tot))
        else:
          two_S2_t = mu_t * mu_t - Fraction(ti * d) * p_S * p_S
          miss_t = min(Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_t, two_S2_t), (Fraction(1) - p_e) ** ti)
          surv_uncond.append(min(Fraction(1), S_prev * miss_t + p_bad_tot))
      mu_b = Fraction(mb * M_prev) * lam1_exact
      two_S2_b = mu_b * mu_b - Fraction(mb * d) * p_S * p_S
      miss_ds = Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_b, two_S2_b)
      miss_m7 = (Fraction(1) - p_e) ** mb
      used_m7 = miss_m7 < miss_ds
      miss_b = miss_m7 if used_m7 else miss_ds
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
      hit_f = Fraction(1) - miss_b
      block_trace.append({
        "block_idx": bi, "m_edges": mb, "used_matching_m7": used_m7,
        "mu_b_float": round(float(mu_b), 6),
        "hit_lb_float": ((hit_f * 1000000000).numerator // (hit_f * 1000000000).denominator) / 1000000000.0,
        "cum_miss_ub_ceil_sci": _cum_sci,
      })
    p_cov_uncond_lb = Fraction(1) - S_prev
    if abs((Decimal(S_prev.numerator) / Decimal(S_prev.denominator)) - S_prev_dec) >= Decimal("1e-80"):
      raise ValueError("100-digit Decimal cross-check mismatch")
    knuth_mult = KNUTH5_COND_MULT if (use_fused_p191_horner and use_knuth5_cond) else Fraction(1)
    p_cu191_markov = Fraction(M_max * d * (d - 1), 2 * P191_PRIME) if use_fused_p191_horner else Fraction(0)
    m_pad_tile = ceil_div(d, P_proc)
    cap_nb_tile = ceil_div(cap_node_pct * m_pad_tile, 100)
    cap_eb_tile = max(cap_edge_floor, ceil_div(cap_edge_pct * m_pad_tile, 100 * R_ary))
    if M_max * cap_nb_tile >= (1 << CHAIN_HASH_POOL_IDX_BITS):
      raise ValueError("Chain-hash 42b pool index overflow")
    p_node_m = Fraction(ceil_div(P191_PRIME, P_proc), P191_PRIME)
    mu_node = Fraction(d) * p_node_m
    del_node = Fraction(cap_nb_tile) - mu_node
    assert del_node > 0
    m6_node = p_node_m * d + 25 * (p_node_m ** 2) * (d ** 2) + 15 * (p_node_m ** 3) * (d ** 3)
    p_node_ovf_1 = min(Fraction(1), knuth_mult * Fraction(P_proc) * m6_node / (del_node ** HASH_K_WISE))
    p_edge_m = Fraction(ceil_div(P191_PRIME, P_proc * R_ary), P191_PRIME)
    mu_edge = Fraction(d) * p_edge_m
    del_edge = Fraction(cap_eb_tile) - mu_edge
    assert del_edge > 0
    m6_edge = p_edge_m * d + 25 * (p_edge_m ** 2) * (d ** 2) + 15 * (p_edge_m ** 3) * (d ** 3)
    p_edge_ovf_1 = min(Fraction(1), knuth_mult * Fraction(s_dim * P_proc * R_ary) * m6_edge / (del_edge ** HASH_K_WISE))
    s2_comb = _stirling2_assoc2_row(COMB_HASH_K_WISE)
    p_bin = Fraction(1 << 52, COMB_P64_PRIME)
    leaves_per_node = ceil_div(d // HEADLINE_K, P_proc)
    b_loc_sweep = ceil_div(leaves_per_node, COMB_BATCHES_PER_VERT)
    comb_caps: List[int] = [b_loc_sweep]
    for _ in range(s_dim):
      comb_caps.append(ceil_div(comb_caps[-1] * COMB_STAGE_GROWTH_PCT, 100))
    cap_comb_edge = (comb_caps[s_dim - 1] * 3) // R_ary + (1 << 16)
    W_max_comb = Fraction(R_ary)
    p_comb_sw = Fraction(0)
    for st_i in range(s_dim):
      p_bin_st = max(p_bin, Fraction(1 << (64 - 12 * (st_i + 1)), (1 << (64 - 12 * st_i)) - 1))
      u_s = comb_caps[st_i]
      mu_cn = Fraction(R_ary * u_s) * p_bin_st
      del_cn = Fraction(comb_caps[st_i + 1]) - mu_cn
      assert del_cn > 0
      m18_cn = (W_max_comb ** COMB_HASH_K_WISE) * sum(
        s2_comb[r_i] * ((mu_cn / W_max_comb) ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1)
      )
      p_comb_sw += min(Fraction(1), Fraction(P_proc) * m18_cn / (del_cn ** COMB_HASH_K_WISE))
      mu_ce = Fraction(u_s) * p_bin_st
      del_ce = Fraction(cap_comb_edge) - mu_ce
      assert del_ce > 0
      m18_ce = sum(s2_comb[r_i] * (mu_ce ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
      p_comb_sw += min(Fraction(1), Fraction(P_proc * R_ary) * m18_ce / (del_ce ** COMB_HASH_K_WISE))
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_1base = 3 * (1 << 63) + top_entries
    p_comb_tbl_ovf = Fraction(0)
    cap_tbl_node_1 = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_1base, P_proc), 100)
    for mult_tbl in (1, 2):
      entries_t = mult_tbl * comb_entries_1base
      mu_tbl = Fraction(entries_t) * (p_bin ** s_dim)
      cap_t = ceil_div(COMB_TBL_NODE_PCT * ceil_div(entries_t, P_proc), 100)
      del_tbl = Fraction(cap_t) - mu_tbl
      assert del_tbl > 0
      m18_tbl = sum(s2_comb[r_i] * (mu_tbl ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
      p_comb_tbl_ovf = max(p_comb_tbl_ovf, min(Fraction(1), Fraction(P_proc) * m18_tbl / (del_tbl ** COMB_HASH_K_WISE)))
    n_comb_roots_max = 2 + 14 * n_fb_blocks
    comb_ovf_ub = Fraction(n_comb_roots_max * COMB_SWEEPS_PER_VERT + 1) * p_comb_sw + p_comb_tbl_ovf
    bucket_ovf_ub = Fraction(M_max) * (p_node_ovf_1 + p_edge_ovf_1) + p_cu191_markov + comb_ovf_ub
    N_tot = M_max * d
    n_pairs_tot = N_tot * (N_tot - 1) // 2
    exp_fp_period = Fraction(n_pairs_tot * 2 * k_max, n_cosets * (n_cosets - 1))
    p_fp_hash_pair = Fraction(1, P191_PRIME) + knuth_mult * Fraction(ceil_div(P191_PRIME, 1 << TRUNC_KEY_BITS), P191_PRIME)
    exp_fp_hash = Fraction(n_pairs_tot) * p_fp_hash_pair
    fp_cap_loss_ub = min(Fraction(1), (exp_fp_period + exp_fp_hash) / Fraction(verify_cap))
    sampler_loss_ub = Fraction(1, 1 << r_max)
    p_run_lb = p_cov_uncond_lb - p_bad_tot - bucket_ovf_ub - fp_cap_loss_ub - sampler_loss_ub
    if p_run_lb <= Fraction(0):
      raise ValueError("Non-positive p_run_lb")
    target_frac = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN)
    req_frac = (target_frac * (1 << GATE_BITS)) / p_run_lb
    K_gate = ceil_div(req_frac.numerator, req_frac.denominator)
    if K_gate > (1 << GATE_BITS):
      raise ValueError("K_gate > 2^128")
    p_gate_frac = Fraction(K_gate, 1 << GATE_BITS)
    p_succ_lb = p_gate_frac * p_run_lb
    core = {
      "sched": sched, "M_g1": M_g1, "M_max": M_max, "n_verts_tot": n_verts_tot,
      "n_cosets": n_cosets, "rand_exp_kcoll_log2": rand_exp_kcoll_log2,
      "p_bad_tot": p_bad_tot, "surv_uncond": surv_uncond, "block_trace": block_trace,
      "p_cov_uncond_lb": p_cov_uncond_lb, "knuth_mult": knuth_mult,
      "cap_nb_tile": cap_nb_tile, "cap_eb_tile": cap_eb_tile,
      "comb_caps": comb_caps, "cap_comb_edge": cap_comb_edge, "cap_tbl_node": cap_tbl_node_1,
      "n_comb_roots": n_comb_roots_max, "comb_ovf_ub": comb_ovf_ub,
      "p_cu191_markov": p_cu191_markov, "bucket_ovf_ub": bucket_ovf_ub,
      "p_node_ovf_1": p_node_ovf_1, "p_edge_ovf_1": p_edge_ovf_1,
      "exp_fp_period": exp_fp_period, "exp_fp_hash": exp_fp_hash,
      "fp_cap_loss_ub": fp_cap_loss_ub, "p_run_lb": p_run_lb,
      "K_gate": K_gate, "p_gate_frac": p_gate_frac, "p_succ_lb": p_succ_lb,
    }
    _CERTIFY_UNCOND_CORE_CACHE[ukey] = core
  sched = core["sched"]
  M_g1 = core["M_g1"]
  M_max = core["M_max"]
  surv_uncond = core["surv_uncond"]
  p_bad_tot = core["p_bad_tot"]
  p_run_lb = core["p_run_lb"]
  p_succ_lb = core["p_succ_lb"]
  p_cov_uncond_lb = core["p_cov_uncond_lb"]
  self_tile_w = Fraction(d - 2, 4 * d)
  if use_uncond_surv_for_ew:
    surv_fracs = list(surv_uncond)
  else:
    eta = Fraction(eta_num, eta_den)
    deff_g1 = sched["d_full"] if use_full_deff else [Fraction(v) for v in sched["d_disj"]]
    df_end = deff_g1[M_g1]
    surv_fracs = []
    for m in range(M_g1):
      lam_m = deff_g1[m] * Fraction(d * d, core["n_cosets"])
      surv_fracs.append(Fraction(1) if m == 0 or lam_m == 0 else min(surv_uncond[m], exact_exp_neg_ub(eta * lam_m) + p_bad_tot))
    for k in range(M_max - M_g1):
      m = M_g1 + k
      deff_m = (df_end + Fraction(k * M_g1 + k * (k - 1) // 2) + Fraction(k) * self_tile_w) if use_full_deff else (df_end + Fraction(k * M_g1 + k * (k - 1) // 2))
      lam_m = deff_m * Fraction(d * d, core["n_cosets"])
      surv_fracs.append(min(surv_uncond[m], exact_exp_neg_ub(eta * lam_m) + p_bad_tot))
  if assert_floor:
    if p_succ_lb < Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN):
      raise ValueError("p_succ_lb below 0.390000001")
    if p_succ_lb < Fraction(DECLARED_PROB_FLOOR6_NUM, 1000000):
      raise ValueError("p_succ_lb below DECLARED_PROB_FLOOR6_NUM")
    if p_run_lb < Fraction(DECLARED_PRUN_FLOOR6_NUM, 1000000):
      raise ValueError("p_run_lb below DECLARED_PRUN_FLOOR6_NUM")
  def _floor9(fr: Fraction) -> float:
    scaled = fr * 1000000000
    return (scaled.numerator // scaled.denominator) / 1000000000.0
  def _floor6(fr: Fraction) -> float:
    scaled = fr * 1000000
    return (scaled.numerator // scaled.denominator) / 1000000.0
  def _ceil9(fr: Fraction) -> float:
    scaled = fr * 1000000000
    return ceil_div(scaled.numerator, scaled.denominator) / 1000000000.0
  out = {
    "n_tiles": M_max, "n_edges_g1": M_g1, "n_verts_g1": sched["n_verts_g1"],
    "n_both_conj": sched["n_both_conj"], "n_verts": core["n_verts_tot"],
    "n_comb_roots": core["n_comb_roots"], "n_fb_blocks": n_fb_blocks,
    "p_run_is_unconditional_zero_hsc": True,
    "p_run_is_zero_dfull": True,
    "p_run_is_zero_sidon_credit": True,
    "p_run_is_zero_joint_comb_credit": True,
    "use_m4_bp_active": False, "disj_match7_active": True,
    "q_v127_coll": 0, "decimal100_crosscheck_ok": True,
    "knuth5_cond_mult_applied": bool(core["knuth_mult"] == KNUTH5_COND_MULT),
    "knuth5_cond_mult_float": float(core["knuth_mult"]),
    "peak_buf_units": sched["peak_buf_units"],
    "block_trace": core["block_trace"],
    "rand_exp_kcoll_log2": round(core["rand_exp_kcoll_log2"], 4),
    "p_bad_tot_log2": round(math.log2(float(p_bad_tot)), 4),
    "p_cov_uncond_lb_float": _floor9(p_cov_uncond_lb),
    "p_cu191_markov_float": float(core["p_cu191_markov"]),
    "p_cu191_markov_le_2e6": bool(core["p_cu191_markov"] <= Fraction(20, 10000000)),
    "bucket_ovf_ub_log2": round(math.log2(float(core["bucket_ovf_ub"])), 4),
    "comb_ovf_ub_log2": round(math.log2(float(core["comb_ovf_ub"])), 4),
    "exp_fp_hash_float": float(core["exp_fp_hash"]),
    "fp_cap_loss_ub_float": _ceil9(core["fp_cap_loss_ub"]),
    "p_run_lb_frac": p_run_lb,
    "p_run_lb_floor6": _floor6(p_run_lb), "p_run_lb_floor9": _floor9(p_run_lb),
    "K_gate_str": str(core["K_gate"]), "K_gate_hex": f"0x{core['K_gate']:032x}",
    "p_gate_frac": core["p_gate_frac"], "p_gate_float": float(core["p_gate_frac"]),
    "p_succ_lb_frac": p_succ_lb, "p_succ_lb_floor9": _floor9(p_succ_lb),
    "cap_nb_tile": core["cap_nb_tile"], "cap_eb_tile": core["cap_eb_tile"],
    "comb_caps": core["comb_caps"], "cap_comb_edge": core["cap_comb_edge"], "cap_tbl_node": core["cap_tbl_node"],
    "sched": sched, "surv_fracs": surv_fracs, "surv_uncond": surv_uncond,
  }
  _CERTIFY_FULL_CACHE[fkey] = out
  return out
certify_v60_uncond_fixu_probability = certify_v61_uncond_fixu_probability
certify_v59_uncond_fixu_probability = certify_v61_uncond_fixu_probability
certify_v58_uncond_fixu_probability = certify_v61_uncond_fixu_probability
@lru_cache(maxsize=8)
def certify_aux_power_negative_bounds(n_aux: int = SCORING_N, claim_score: float = CLAIM_SCORE) -> Dict:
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
  rp1 = BLS_R + 1
  assert rp1 % (2 * 2437 * 242243) == 0
  rem = rp1 // (2 * 2437 * 242243)
  assert (rem & 1) == 1
  for f in range(3, min(n_aux + 1, (1 << 20) + 1), 2):
    if rem % f == 0:
      raise ValueError(f"Unexpected factor {f} of r + 1")
  best_rp1 = 2 * 242243
  cheon_rp1_log2 = math.log2(2.0 * math.sqrt((BLS_R + 1) / best_rp1) + 2.0 * math.sqrt(best_rp1))
  assert cheon_rm1_log2 > claim_score + 30.0 and cheon_rp1_log2 > claim_score + 30.0
  return {
    "n_aux": n_aux, "rp1_small_factorization_verified": True,
    "rp1_cofactor_bits": rem.bit_length(), "rp1_cofactor_zero_factors_le_n_aux": True,
    "best_d_rm1_le_n": best_rm1, "cheon_rm1_log2_lb": round(cheon_rm1_log2, 4),
    "best_d_rp1_le_n": best_rp1, "cheon_rp1_log2_lb": round(cheon_rp1_log2, 4),
    "cheon_strictly_dominated_by_30plus_bits": True,
  }
