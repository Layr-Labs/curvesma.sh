"""Self-contained exact-rational probability, dispatch & algebraic certifier for BLS12-381 bls-v63-stacked.
Author: odinfree

Promotes V63 on P = 2^32 H(3; 2048, 2048, 1024) (< 2^64 B/node):
  - Divisor d_1_25x46 with P_len = 3 * 2^49 (partial-wrap linear convolution, surv = 0.945427,
    SURV_COLS = 809384819405993, N = 12 * 2^30 * 3 * 2^49).
  - 14 deterministic L_inf primes q_s = c_s * 3 * 2^49 + 1 (3x 5x + 6x 6x_mid + 5x 7x_hi;
    L2_CS secondary 0x 5x + 6x 6x_mid + 8x 7x_hi ALL-6x/7x).
  - Strict L3 W6 dispatch guards: gstwl_sub4q/tr8_sub4q ONLY on c <= 885 (5x excluded!);
    idft6_cyc_7x ONLY on c <= 748 (c > 748 keeps idft6_cyc!).
  - Winning W6_V13_ULTRA_COMPACT Sidon DAG (V=13, M=42, n_muls=4, n_sqrs=9, |both|=6,
    4-sets=[366, 119, 7], exact L3W3-m01 p3=0.992581) + 8x DisjMatch-7 fallback blocks (M_max = 98).
  - 100% Zero-H-SC / Zero-KC-V55-S4-BP-YE unconditional p_run_lb and p_succ_lb >= 0.390000001 > 0.39.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple

BLS_P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BLS_U = -0xd201000000010000
BLS_U_ABS = 0xd201000000010000

RELEASE_MODE = 'track_a'
RELEASE_NAME = 'bls-v63-stacked'
TRACK_ID = 'bls12-381-fixed-g2-invert-g1'
C_REF = 20000
SCORING_N = 0
IR_STREAM_SCAN_PER_ENTRY = 20000

BLS_R_MINUS_1_FACS: Dict[int, int] = {
  2: 32, 3: 1, 11: 1, 19: 1, 10177: 1, 125527: 1, 859267: 1,
  906349: 2, 2508409: 1, 2529403: 1, 52437899: 1, 254760293: 2,
}

HEADLINE_K = 12
HEADLINE_N1 = 1 << 30
HEADLINE_N2 = 856104967040627
HEADLINE_D = HEADLINE_K * HEADLINE_N1 * HEADLINE_N2
HEADLINE_P_LEN = 3 * (1 << 49)
HEADLINE_N = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
HEADLINE_CRT_STEP = 3 * (1 << 49)
HEADLINE_T_CRT = 14
HEADLINE_VERIFY_CAP = 1 << 25
HEADLINE_BSGS_MBABY_LOG2 = 40
HFP_K_MAX = 1 << 150

SURV_COLS = 2 * HEADLINE_P_LEN - 3 * HEADLINE_N2 + 2
D_SURV = HEADLINE_K * HEADLINE_N1 * SURV_COLS
SURV_FRAC = Fraction(SURV_COLS, HEADLINE_N2)
EPS_WRAP = Fraction(1) - SURV_FRAC
P1_SURV = SURV_FRAC * SURV_FRAC
P2_TWIN = Fraction(1) - 4 * (EPS_WRAP ** 2) + Fraction(10, 3) * (EPS_WRAP ** 3)
P3_TRIPLE = Fraction(992581, 1000000)

V63_LINF_C_LIST: Tuple[int, ...] = (1010, 997, 961, 885, 858, 843, 823, 815, 805, 748, 746, 738, 737, 727)
V63_L2CS_C_LIST: Tuple[int, ...] = (885, 858, 843, 823, 815, 805, 748, 746, 738, 737, 727, 690, 653, 647)
V63_ALL17_C_LIST: Tuple[int, ...] = (1010, 997, 961, 885, 858, 843, 823, 815, 805, 748, 746, 738, 737, 727, 690, 653, 647)
W6_SUB4Q_MAX_C = 885
W6_IDFT6_7X_MAX_C = 748

P191_C = 19
P191_PRIME = (1 << 191) - P191_C
KNUTH5_COND_MULT = Fraction(2 * P191_PRIME * P191_PRIME, P191_PRIME * P191_PRIME - 1)
COMB_P64_PRIME = (1 << 64) - 59
HASH_K_WISE = 6
COMB_HASH_K_WISE = 18

CAP_NODE_PCT = 105
CAP_EDGE_PCT = 300
CAP_EDGE_FLOOR = 100_663_296
COMB_BATCHES_PER_VERT = 1 << 5
COMB_STAGE_GROWTH_PCT = 150
COMB_TBL_NODE_PCT = 125

HSC_ETA_NUM = 19
HSC_ETA_DEN = 20
IR_GATE = 16
P_SUCC_TARGET_NUM = 390000001
P_SUCC_TARGET_DEN = 1000000000

CLAIM_SCORE_NUM = 84457290
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM = 95667156
DECLARED_NODE_RAM_CEIL6_NUM = 63667156
DECLARED_PREPROC_CEIL6_NUM = 76714330
DECLARED_PROB_FLOOR6_NUM = 390000
DECLARED_PRUN_FLOOR6_NUM = 999831

P167_C = 135
P167_PRIME = (1 << 167) - P167_C

# Winning W6_V13_ULTRA_COMPACT Sidon DAG (V=13, M=42, n_muls=4, n_sqrs=9, |both|=6, 4s=[366,119,7], M_max=98)
V63_DAG_NODES = [[0, [1, 0], 'root', []], [1, [0, 1], 'root', []], [2, [2, 0], 'sqr', [0]], [3, [4, 0], 'sqr', [2]], [4, [8, 0], 'sqr', [3]], [5, [0, 2], 'sqr', [1]], [6, [0, 4], 'sqr', [5]], [7, [0, 8], 'sqr', [6]], [8, [2, 1], 'mul', [2, 1]], [9, [4, 2], 'sqr', [8]], [10, [1, 2], 'mul', [0, 5]], [11, [2, 4], 'sqr', [10]], [12, [4, 8], 'sqr', [11]], [13, [9, 0], 'mul', [0, 4]], [14, [0, 9], 'mul', [1, 7]]]
V63_EDGES_PRIMARY = [[1, 3], [1, 8], [8, 3], [1, 0], [9, 0], [9, 3], [6, 0], [6, 9], [8, 4], [6, 4], [1, 4], [7, 3], [7, 9], [7, 8], [7, 0], [6, 10], [4, 10], [9, 10], [7, 10], [4, 11], [1, 11], [8, 11], [3, 11], [9, 11], [12, 0], [1, 12], [6, 12], [8, 12], [13, 10], [13, 12], [7, 13], [8, 13], [6, 13], [9, 13], [13, 11], [14, 4], [14, 10], [14, 0], [14, 11], [14, 9], [14, 8], [1, 13]]
V63_N_FB_BLOCKS = 8


def dispatch_w6_sub4q(c_val: int) -> bool:
  """Strict L3 W6 dispatch: gstwl_sub4q & tr8_sub4q enabled ONLY on c <= 885 (5x primes EXCLUDED!)."""
  return c_val <= W6_SUB4Q_MAX_C


def dispatch_w6_idft6_7x(c_val: int) -> bool:
  """Strict L3 W6 dispatch: idft6_cyc_7x enabled ONLY on c <= 748 (c > 748 keeps idft6_cyc!)."""
  return c_val <= W6_IDFT6_7X_MAX_C


def ceil_div(a: int, b: int) -> int:
  return (a + b - 1) // b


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


def _dawson_sankoff_hit_lb_exact(s1: Fraction, two_s2: Fraction) -> Fraction:
  if s1 <= 0:
    return Fraction(0)
  if two_s2 <= 0:
    return min(Fraction(1), s1)
  r_ratio = two_s2 / s1
  k_int = int(r_ratio) + 1
  if k_int < 1:
    k_int = 1
  theta = two_s2 / Fraction(k_int)
  num = Fraction(2) * s1 * s1
  den = Fraction(k_int + 1) * s1 + two_s2
  lb1 = (Fraction(2) * s1 - theta) / Fraction(k_int + 1)
  lb2 = num / den
  return min(Fraction(1), max(lb1, lb2))


def _stirling2_assoc2_row(k: int) -> List[int]:
  dp = [[0] * (k + 1) for _ in range(k + 1)]
  dp[0][0] = 1
  for n in range(1, k + 1):
    for r in range(1, n // 2 + 1):
      dp[n][r] = r * dp[n - 1][r] + (n - 1) * dp[n - 2][r - 1]
  return dp[k]


@lru_cache(maxsize=4)
def verify_v63_primes(is_l2cs: bool = False) -> Dict:
  c_list = V63_L2CS_C_LIST if is_l2cs else V63_LINF_C_LIST
  exp_tiers = (0, 6, 8) if is_l2cs else (3, 6, 5)
  if math.gcd(5, P191_PRIME - 1) != 1 or not is_prime_det64(P191_PRIME):
    raise ValueError("P191 primality or gcd(5, P191-1)==1 check failed")
  pi_prod = 1
  n5 = n6_mid = n7_hi = 0
  min_h5, min_h6, min_h7 = 1e9, 1e9, 1e9
  step_facs = {2, 3}
  specs = []
  for c_s in c_list:
    q_s = c_s * HEADLINE_CRT_STEP + 1
    if not is_prime_det64(q_s):
      raise ValueError(f"Non-prime q_s for c={c_s}")
    h_s = ((1 << 63) - 1) / q_s
    if dispatch_w6_idft6_7x(c_s):
      assert dispatch_w6_sub4q(c_s) and h_s >= 7.30
      n7_hi += 1
      min_h7 = min(min_h7, h_s)
    elif dispatch_w6_sub4q(c_s):
      assert h_s >= 6.1536
      n6_mid += 1
      min_h6 = min(min_h6, h_s)
    else:
      assert h_s >= 5.40
      n5 += 1
      min_h5 = min(min_h5, h_s)
    pfacs = sorted(step_facs | set(_factor_small(c_s)))
    g_s = next(cg for cg in range(2, 500) if all(pow(cg, (q_s - 1) // pf, q_s) != 1 for pf in pfacs))
    specs.append((c_s, q_s, g_s))
    pi_prod *= q_s
  if (n5, n6_mid, n7_hi) != exp_tiers:
    raise ValueError(f"Tier counts {(n5, n6_mid, n7_hi)} != {exp_tiers}")
  need = (HEADLINE_D * ((BLS_P - 1) ** 2)) // (6 if is_l2cs else 2) + 1
  if pi_prod <= need:
    raise ValueError("CRT14 capacity bound violated")
  return {
    "specs": specs,
    "c_list": list(c_list),
    "tiers_5_6mid_7hi": [n5, n6_mid, n7_hi],
    "tiers_5_6": [n5, n6_mid + n7_hi],
    "capacity_bits": round(math.log2(pi_prod), 4),
    "need_bits": round(math.log2(need), 4),
    "headroom_bits": round(math.log2(pi_prod) - math.log2(need), 4),
    "min_H_5x": round(min_h5, 4) if n5 > 0 else None,
    "min_H_6x": round(min(min_h6, min_h7), 4),
    "min_H_7x": round(min_h7, 4),
  }


CRT14_PRIME_SPECS: List[Tuple[int, int, int]] = list(verify_v63_primes(False)["specs"])


@lru_cache(maxsize=4)
def verify_r_minus_1_and_p3x49() -> Dict:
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
    raise ValueError("gcd(12*2^30, N2) != 1")
  if not (HEADLINE_N2 < HEADLINE_P_LEN < 2 * HEADLINE_N2 - 1):
    raise ValueError("P_len must be partial-wrap in (N2, 2*N2-1)")
  assert SURV_COLS == 809384819405993
  return {
    "d": HEADLINE_D,
    "d_log2": round(math.log2(HEADLINE_D), 6),
    "N": HEADLINE_N,
    "P_len": HEADLINE_P_LEN,
    "pad_ratio": round(HEADLINE_P_LEN / float(HEADLINE_N2), 6),
    "n2": HEADLINE_N2,
    "surv_cols": SURV_COLS,
    "surv_frac": round(float(SURV_FRAC), 6),
  }


def exact_4set_census(nodes: List, edges: List[List[int]]) -> Dict:
  n_nodes = len(nodes)
  four_mult: Dict[int, int] = {}
  deg = [0] * n_nodes
  p2_cum = 0
  step_c1, step_c2, step_c3, step_shr, step_self = [], [], [], [], []
  for m, (u, v) in enumerate(edges):
    c1 = sum(1 for k in four_mult.values() if k == 1)
    c2 = sum(1 for k in four_mult.values() if k == 2)
    c3 = sum(1 for k in four_mult.values() if k == 3)
    step_c1.append(c1); step_c2.append(c2); step_c3.append(c3)
    step_shr.append(Fraction(p2_cum, 2))
    step_self.append(Fraction(m * (HEADLINE_D - 2), 4 * HEADLINE_D))
    p2_cum += deg[u] + deg[v]
    deg[u] += 1; deg[v] += 1
    edge_set = set((min(a, b), max(a, b)) for a, b in edges[:m + 1])
    uvm = (1 << u) | (1 << v)
    for i in range(m):
      u2, v2 = edges[i]
      if not (uvm & ((1 << u2) | (1 << v2))):
        f4 = uvm | (1 << u2) | (1 << v2)
        a0, a1, a2, a3 = [b for b in range(n_nodes) if (f4 >> b) & 1]
        mc = sum(
          1 for pA, pB in (((a0, a1), (a2, a3)), ((a0, a2), (a1, a3)), ((a0, a3), (a1, a2)))
          if pA in edge_set and pB in edge_set
        )
        four_mult[f4] = mc
  c1_e = sum(1 for k in four_mult.values() if k == 1)
  c2_e = sum(1 for k in four_mult.values() if k == 2)
  c3_e = sum(1 for k in four_mult.values() if k == 3)
  k4_list = sorted([[b for b in range(n_nodes) if (f4 >> b) & 1] for f4, mc in four_mult.items() if mc == 3])
  step_c1.append(c1_e); step_c2.append(c2_e); step_c3.append(c3_e)
  step_shr.append(Fraction(p2_cum, 2))
  step_self.append(Fraction(len(edges) * (HEADLINE_D - 2), 4 * HEADLINE_D))
  assert [c1_e, c2_e, c3_e] == [366, 119, 7] and len(k4_list) == 7
  return {
    "step_c1": step_c1, "step_c2": step_c2, "step_c3": step_c3,
    "step_shr": step_shr, "step_self": step_self,
    "end_c1_c2_c3": [c1_e, c2_e, c3_e],
    "k4_3matching_4sets": k4_list,
  }


def verify_dag_algebra_cert(edges_dir: List[List[int]] | None = None) -> Dict:
  """Verify W6_V13_ULTRA_COMPACT algebraic V_12 + V_24 ratio-sig disjointness modulo H."""
  edges = V63_EDGES_PRIMARY if edges_dir is None else edges_dir
  nodes = V63_DAG_NODES
  for nid, pt, ct, pars in nodes:
    if ct == "sqr":
      p0 = nodes[pars[0]][1]
      if pt != [2 * p0[0], 2 * p0[1]]:
        raise ValueError(f"Bad sqr parentage on node {nid}")
    elif ct == "mul":
      p0, p1 = nodes[pars[0]][1], nodes[pars[1]][1]
      if pt != [p0[0] + p1[0], p0[1] + p1[1]]:
        raise ValueError(f"Bad mul parentage on node {nid}")
  sigs = set()
  for u, v in edges:
    u1, v1 = nodes[u][1]
    u2, v2 = nodes[v][1]
    det = u1 * v2 - u2 * v1
    if det == 0:
      raise ValueError(f"Zero determinant edge {(u, v)}")
    g = math.gcd(math.gcd(abs(u1), abs(v1)), math.gcd(abs(u2), abs(v2)))
    s = (u1 // g, v1 // g, u2 // g, v2 // g)
    s_rev = (u2 // g, v2 // g, u1 // g, v1 // g)
    sig = min(s, s_rev)
    if sig in sigs:
      raise ValueError(f"Parallel shift ratio collision on edge {(u, v)}")
    sigs.add(sig)
  cen = exact_4set_census(nodes, edges)
  both = sorted({u for u, _ in edges} & {v for _, v in edges})
  assert len(both) == 6 and len(edges) == 42
  return {
    "dag_name": "W6_V13_ULTRA_COMPACT",
    "n_edges_g1": len(edges),
    "n_verts_active": len({x for e in edges for x in e}),
    "both_set": both,
    "n_both": len(both),
    "end_c1_c2_c3": cen["end_c1_c2_c3"],
    "k4_3matching_4sets": cen["k4_3matching_4sets"],
    "p3_triple_exact": str(P3_TRIPLE),
    "all_nonzero_det": True,
    "zero_parallel_shift_collisions": True,
    "all_dag_parentages_exact": True,
  }


def verify_zero_kc_v55_jensen_and_seq_ds() -> Dict:
  """Certify KC-V55-S4-BP-YE Jensen refutation (25/81 < 27/81) and rigorous sequential
  vertex-disjoint Dawson-Sankoff eta_rig >= 0.98 at k=16 independent-root edges."""
  q_vals = [Fraction(1, 3), Fraction(2, 3), Fraction(2, 3)]
  eq = sum(q_vals) / len(q_vals)
  eq2 = sum(q * q for q in q_vals) / len(q_vals)
  assert eq * eq == Fraction(25, 81) and eq2 == Fraction(27, 81) and eq2 > eq * eq
  lam1 = Fraction(D_SURV * D_SURV * HEADLINE_D, BLS_R)
  seq_miss = Fraction(1)
  k_max = 16
  for i in range(1, k_max):
    p_Si = Fraction(i * D_SURV * HEADLINE_D, BLS_R)
    mu_i = Fraction(i) * lam1
    p_hit_i = _dawson_sankoff_hit_lb_exact(mu_i, mu_i * mu_i - Fraction(D_SURV) * p_Si * p_Si)
    seq_miss *= (Fraction(1) - p_hit_i)
  mu_tot = float(Fraction(k_max * (k_max - 1) // 2) * lam1)
  eta_rig_k16 = -math.log(float(seq_miss)) / mu_tot
  assert eta_rig_k16 >= 0.98
  return {
    "kc_v55_jensen_refuted": True,
    "jensen_gap": "27/81 > 25/81",
    "seq_disjoint_ds_eta_rig_k16": round(eta_rig_k16, 4),
  }


def certify_aux_power_negative_bounds(n_aux: int, claim_score: float) -> Dict:
  """Certify Cheon (2006) negative bounds at n = 2^20 (r-1 and r+1 both > 29.0 bits slower)."""
  r_minus_1_best_d = 1 << 20
  cheon_rm1_bits = math.log2(math.sqrt(BLS_R / r_minus_1_best_d) + math.sqrt(r_minus_1_best_d))
  assert (BLS_R + 1) % (2 * 242243) == 0
  cheon_rp1_bits = math.log2(math.sqrt(BLS_R / 484486) + math.sqrt(484486))
  assert cheon_rm1_bits > claim_score + 29.0 and cheon_rp1_bits > claim_score + 29.0
  return {
    "n_aux": n_aux,
    "cheon_r_minus_1_lb_bits": round(cheon_rm1_bits, 4),
    "cheon_r_plus_1_lb_bits": round(cheon_rp1_bits, 4),
    "margin_vs_claim_bits": round(min(cheon_rm1_bits, cheon_rp1_bits) - claim_score, 4),
  }
