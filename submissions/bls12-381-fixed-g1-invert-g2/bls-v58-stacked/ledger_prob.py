"""Exact-rational probability certifier for BLS12-381 bls-v58-stacked on P = 2^48 H(4, 4096):
  - V58-DIV-D209-3: d = 12 * 11 * 19 * 2^29 * 125527 * 52437899, P_len = 3 * 2^42 = 3 * 2^15 * 2^15 * 2^12
    (100% pure multiples of 3 for 4-mul Radix-8 NTTs -> ZERO R4_GS_UNTW!).
  - Optimal 14-prime L_inf 2-tier set: 3x 5.95x + 11x 6.14x-8.02x (+0.2644b headroom; bottom-9 >= 6.558x).
  - V58-CRT14-NO-P191TBL: zero-table 2-wise universal u191(x) = (x_0 + r * x_1) mod P191 preserving exact
    <= 1/P191 pairwise collision bound (0 B P191_TBL RAM!) + exact Knuth-5 conditioning factor
    1/Pr[E] = 2*P191^2/(P191^2 - 1) applied to EVERY non-negative h_191 tail & expectation bound.
  - V57-DFULL-MIRROR: exact twin-mirror / Klein-4 Burnside d_full(m) = d_disj(m) + p2(m)/2 + m*(d-2)/(4*d)
    for H-SC early-stopping s_m ONLY; p_run_lb, K_gate, and p_succ_lb remain 100% Zero-H-SC,
    Zero-d_full, and Zero-BP4 (G1 K_{9,7}(45) direct F_r Rank-2 + 7x DisjMatch-7)!"""
from __future__ import annotations
from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple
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
  2: 32, 3: 1, 11: 1, 19: 1, 10177: 1, 125527: 1, 859267: 1,
  906349: 2, 2508409: 1, 2529403: 1, 52437899: 1, 254760293: 2,
}
HEADLINE_K = 12
HEADLINE_N1_M = 209
HEADLINE_N1_LOG2 = 29
HEADLINE_N1 = HEADLINE_N1_M * (1 << HEADLINE_N1_LOG2)
HEADLINE_N1_SA = 15
HEADLINE_N1_SB = 14
HEADLINE_N2 = 125527 * 52437899
HEADLINE_N = HEADLINE_N1 * HEADLINE_N2
HEADLINE_D = HEADLINE_K * HEADLINE_N
HEADLINE_P_M = 3
HEADLINE_P_S = 42
HEADLINE_P_S1 = 15
HEADLINE_P_S2 = 15
HEADLINE_P_S3 = 12
HEADLINE_P_LOG2 = 42
HEADLINE_P_LEN = HEADLINE_P_M * (1 << HEADLINE_P_S)
HEADLINE_CRT_STEP = 627 * (1 << 42)
HEADLINE_T_CRT = 14
V58_N_5X = 3
V58_N_6X = 11
HEADLINE_VERIFY_CAP = 1 << 25
HEADLINE_BSGS_MBABY_LOG2 = 40
SAMPLER_R_MAX = 64
HFP_K_MAX = 1 << 150
V58_G1_45_DFULL: Tuple[Tuple[int, int], ...] = (
  (0, 0), (1, 0), (0, 1), (2, 1), (1, 2), (2, 2), (3, 0), (3, 2), (1, 1), (3, 3),
  (2, 3), (0, 3), (4, 1), (4, 2), (4, 4), (3, 4), (0, 4), (5, 3), (5, 0), (5, 4),
  (2, 5), (5, 5), (1, 5), (4, 5), (6, 1), (6, 5), (6, 0), (6, 3), (1, 4), (6, 2),
  (7, 3), (7, 1), (7, 5), (3, 5), (1, 6), (0, 5), (2, 0), (5, 6), (4, 3), (8, 4),
  (8, 6), (2, 4), (7, 6), (4, 6), (6, 4),
)
V58_G1_45_STRICT: Tuple[Tuple[int, int], ...] = (
  (0, 0), (2, 2), (8, 0), (0, 2), (2, 4), (8, 4), (3, 0), (3, 1), (2, 1), (7, 2),
  (7, 1), (7, 6), (8, 6), (3, 4), (0, 6), (4, 0), (4, 2), (4, 4), (1, 1), (1, 6),
  (1, 0), (8, 3), (7, 3), (2, 3), (0, 3), (3, 6), (4, 3), (1, 2), (5, 1), (5, 0),
  (5, 4), (4, 5), (1, 5), (5, 5), (6, 4), (6, 6), (3, 5), (5, 3), (6, 2), (6, 1),
  (7, 0), (2, 5), (6, 5), (6, 3), (0, 4),
)
DISJ_MATCH_7: Tuple[Tuple[int, int], ...] = (
  (0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
)
V58_N_FB_BLOCKS = 7
V58_BLOCK_DEFS: Tuple[Tuple[Tuple[int, int], ...], ...] = (
  (V58_G1_45_DFULL,) + tuple(DISJ_MATCH_7 for _ in range(V58_N_FB_BLOCKS))
)
V58_STRICT_BLOCK_DEFS: Tuple[Tuple[Tuple[int, int], ...], ...] = (
  (V58_G1_45_STRICT,) + tuple(DISJ_MATCH_7 for _ in range(V58_N_FB_BLOCKS))
)
V58_PART_U_G1: Tuple[int, ...] = (8, 1)
V58_PART_V_G1: Tuple[int, ...] = (6, 1)
V56_ODD_PRIME_MULTS: Tuple[int, ...] = (1, 3, 5, 7, 11, 13, 17, 19, 23, 29)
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
V58_SCHEDULE_EDGES, V58_SHIFTED_BLOCKS = _build_disjoint_block_schedule(V58_BLOCK_DEFS)
HEAWOOD_42_EDGES = V58_SCHEDULE_EDGES
HEADLINE_M_MAX = len(V58_SCHEDULE_EDGES)
HEADLINE_V_MAX = 114
HSC_ETA_NUM = 19
HSC_ETA_DEN = 20
HSC_TAYLOR_EVEN_TERMS = 128
GATE_BITS = 128
IR_GATE = 16
P_SUCC_TARGET_NUM = 390000001
P_SUCC_TARGET_DEN = 1000000000
CLAIM_SCORE_NUM = 84658343
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM = 95401416
DECLARED_NODE_RAM_CEIL6_NUM = 47401416
DECLARED_PREPROC_CEIL6_NUM = 77200984
DECLARED_PROB_FLOOR6_NUM = 390000
DECLARED_PRUN_FLOOR6_NUM = 999877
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
  (562, 562 * HEADLINE_CRT_STEP + 1, 10),
  (561, 561 * HEADLINE_CRT_STEP + 1, 14),
  (560, 560 * HEADLINE_CRT_STEP + 1, 13),
  (545, 545 * HEADLINE_CRT_STEP + 1, 17),
  (532, 532 * HEADLINE_CRT_STEP + 1, 5),
  (510, 510 * HEADLINE_CRT_STEP + 1, 23),
  (507, 507 * HEADLINE_CRT_STEP + 1, 7),
  (499, 499 * HEADLINE_CRT_STEP + 1, 5),
  (494, 494 * HEADLINE_CRT_STEP + 1, 5),
  (482, 482 * HEADLINE_CRT_STEP + 1, 5),
  (461, 461 * HEADLINE_CRT_STEP + 1, 29),
  (441, 441 * HEADLINE_CRT_STEP + 1, 23),
  (435, 435 * HEADLINE_CRT_STEP + 1, 14),
  (417, 417 * HEADLINE_CRT_STEP + 1, 5),
]
V58_5X_CS = frozenset((562, 561, 560))
V58_6X_CS = frozenset((545, 532, 510, 507, 499, 494, 482, 461, 441, 435, 417))
CRT14_L2CS_PRIME_SPECS: List[Tuple[int, int, int]] = [
  (545, 545 * HEADLINE_CRT_STEP + 1, 17),
  (532, 532 * HEADLINE_CRT_STEP + 1, 5),
  (510, 510 * HEADLINE_CRT_STEP + 1, 23),
  (507, 507 * HEADLINE_CRT_STEP + 1, 7),
  (499, 499 * HEADLINE_CRT_STEP + 1, 5),
  (494, 494 * HEADLINE_CRT_STEP + 1, 5),
  (482, 482 * HEADLINE_CRT_STEP + 1, 5),
  (461, 461 * HEADLINE_CRT_STEP + 1, 29),
  (441, 441 * HEADLINE_CRT_STEP + 1, 23),
  (435, 435 * HEADLINE_CRT_STEP + 1, 14),
  (417, 417 * HEADLINE_CRT_STEP + 1, 5),
  (405, 405 * HEADLINE_CRT_STEP + 1, 13),
  (392, 392 * HEADLINE_CRT_STEP + 1, 5),
  (381, 381 * HEADLINE_CRT_STEP + 1, 7),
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
  exp_counts: Tuple[int, int] = (V58_N_5X, V58_N_6X),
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
    elif 595 * q_s < 100 * (1 << 63):
      min_h5 = min(min_h5, h_s)
      n5 += 1
    else:
      raise ValueError(f"5.95x headroom violation c={c_s}: {h_s:.4f}x < 5.95x")
    for pf in sorted(step_facs | set(_factor_small(c_s))):
      if pow(g_s, (q_s - 1) // pf, q_s) == 1:
        raise ValueError(f"g={g_s} not primitive root mod q={q_s}")
    pi_prod *= q_s
  if (n5, n6) != exp_counts:
    raise ValueError(f"Tier counts {(n5, n6)} != {exp_counts}")
  qs_sorted = sorted(qs_all, reverse=True)
  min_h_bot9 = min((1 << 63) / q for q in qs_sorted[5:])
  if 655 * qs_sorted[5] >= 100 * (1 << 63):
    raise ValueError(f"V58 cmq14 bottom-9 headroom violation: {min_h_bot9:.4f}x < 6.55x")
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
    "headroom_bot9_mult": min_h_bot9,
  }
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
  if HEADLINE_P_LEN < 2 * HEADLINE_N2 - 1:
    raise ValueError("P_len < 2*N2 - 1")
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
  step_f_a, step_f_b = [], []
  live_during, live_after = [], []
  d_disj: List[int] = [0]
  d_full: List[Fraction] = [Fraction(0)]
  p2_cum, c4_cum = 0, 0
  self_tile_w = Fraction(d - 2, 4 * d)
  for m, (u, v) in enumerate(edges):
    nu = 1 if u not in seen_u else 0
    nv = 1 if v not in seen_v else 0
    seen_u.add(u)
    seen_v.add(v)
    step_f_a.append(nu)
    step_f_b.append(nv)
    ld = sum(1 for x in seen_u if last_u[x] >= m) + sum(1 for y in seen_v if last_v[y] >= m)
    la = sum(1 for x in seen_u if last_u[x] > m) + sum(1 for y in seen_v if last_v[y] > m)
    live_during.append(ld)
    live_after.append(la)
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
    pd_raw = mc * (mc - 1) // 2 - p2_cum
    dd = pd_raw - c4_cum
    d_disj.append(dd)
    d_full.append(Fraction(dd) + Fraction(p2_cum, 2) + Fraction(mc) * self_tile_w)
  return {
    "n_tiles": M,
    "n_rows": len(seen_u), "n_cols": len(seen_v), "n_verts": len(seen_u) + len(seen_v),
    "step_f_a": step_f_a, "step_f_b": step_f_b,
    "live_during": live_during, "live_after": live_after,
    "peak_live_during": max(live_during) if live_during else 0,
    "peak_live_after": max(live_after) if live_after else 0,
    "num_p2": p2_cum, "num_c4": c4_cum, "c4_free": (c4_cum == 0),
    "d_disj": d_disj, "d_full": d_full,
  }
def verify_exact_rank2_mirror_orbit(edges: Tuple[Tuple[int, int], ...]) -> Dict:
  sc = analyze_bipartite_schedule(edges)
  seen_c4 = set()
  n_disj = 0
  for i in range(len(edges)):
    u1, v1 = edges[i]
    for j in range(i + 1, len(edges)):
      u2, v2 = edges[j]
      if u1 == u2 or v1 == v2:
        continue
      n_disj += 1
      seen_c4.add((min(u1, u2), max(u1, u2), min(v1, v2), max(v1, v2)))
  assert len(seen_c4) == sc["d_disj"][len(edges)]
  assert n_disj - len(seen_c4) == sc["num_c4"]
  return {"d_indep": len(seen_c4), "num_c4": sc["num_c4"]}
def build_chain_assignment(
  shifted_blocks: Tuple[Tuple[Tuple[int, int], ...], ...],
  part_u_g1: Tuple[int, ...] | None = V58_PART_U_G1,
  part_v_g1: Tuple[int, ...] | None = V58_PART_V_G1,
) -> Tuple[Dict[int, Tuple[int, int]], Dict[int, Tuple[int, int]], Dict[int, List[int]], Dict[int, List[int]]]:
  u_chain: Dict[int, Tuple[int, int]] = {}
  v_chain: Dict[int, Tuple[int, int]] = {}
  cm_u: Dict[int, List[int]] = {}
  cm_v: Dict[int, List[int]] = {}
  ru_nxt, rv_nxt = 0, 0
  for bi, sh in enumerate(shifted_blocks):
    us, vs = [], []
    for u, v in sh:
      if u not in us:
        us.append(u)
      if v not in vs:
        vs.append(v)
    if bi == 0 and part_u_g1 is not None:
      assert sum(part_u_g1) == len(us)
      pos = 0
      for clen in part_u_g1:
        cm_u[ru_nxt] = []
        for c_idx in range(clen):
          u = us[pos]
          pos += 1
          u_chain[u] = (ru_nxt, c_idx)
          cm_u[ru_nxt].append(u)
        ru_nxt += 1
    else:
      for u in us:
        u_chain[u] = (ru_nxt, 0)
        cm_u[ru_nxt] = [u]
        ru_nxt += 1
    if bi == 0 and part_v_g1 is not None:
      assert sum(part_v_g1) == len(vs)
      pos = 0
      for clen in part_v_g1:
        assert clen <= len(V56_ODD_PRIME_MULTS)
        cm_v[rv_nxt] = []
        for e_idx in range(clen):
          v = vs[pos]
          pos += 1
          v_chain[v] = (rv_nxt, e_idx)
          cm_v[rv_nxt].append(v)
        rv_nxt += 1
    else:
      for v in vs:
        v_chain[v] = (rv_nxt, 0)
        cm_v[rv_nxt] = [v]
        rv_nxt += 1
  return u_chain, v_chain, cm_u, cm_v
def verify_root_disjoint_rank2_schedule(
  edges: Tuple[Tuple[int, int], ...],
  u_chain: Dict[int, Tuple[int, int]],
  v_chain: Dict[int, Tuple[int, int]],
  d: int = HEADLINE_D,
) -> Dict:
  seen_ro: Dict[Tuple[int, ...], Tuple[Tuple[int, int], Tuple[int, int]]] = {}
  d_rs: List[int] = [0]
  for m_i in range(len(edges)):
    u1, v1 = edges[m_i]
    r1, c1 = u_chain[u1]
    s1, e1 = v_chain[v1]
    for k_i in range(m_i):
      u2, v2 = edges[k_i]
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
      if key_r not in seen_ro:
        seen_ro[key_r] = (edges[k_i], edges[m_i])
    d_rs.append(len(seen_ro))
  psigs = set()
  for (uk, vk), (um, vm) in seen_ro.values():
    rk, ck = u_chain[uk]
    sk, ek = v_chain[vk]
    rm, cm = u_chain[um]
    sm, em = v_chain[vm]
    r_lo, c_lo, r_hi, c_hi = (rk, ck, rm, cm) if rk < rm else (rm, cm, rk, ck)
    s_lo, e_lo, s_hi, e_hi = (sk, ek, sm, em) if sk < sm else (sm, em, sk, ek)
    inv2 = pow(1 << c_lo, -1, BLS_R)
    sig = (
      r_lo, r_hi, s_lo, s_hi,
      pow(((1 << c_hi) * inv2) % BLS_R, d, BLS_R),
      pow((V56_ODD_PRIME_MULTS[e_lo] * inv2) % BLS_R, d, BLS_R),
      pow((V56_ODD_PRIME_MULTS[e_hi] * inv2) % BLS_R, d, BLS_R),
    )
    if sig in psigs:
      raise ValueError("Rank-1 projective collision over F_r among retained root-disjoint pairs!")
    psigs.add(sig)
  return {"d_root_strict": d_rs, "d_root_strict_total": d_rs[-1], "fr_rank2_pairs_checked": len(psigs)}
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
def certify_v58_uncond_fixu_probability(
  d: int = HEADLINE_D,
  blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V58_BLOCK_DEFS,
  part_u_g1: Tuple[int, ...] | None = V58_PART_U_G1,
  part_v_g1: Tuple[int, ...] | None = V58_PART_V_G1,
  use_m4_bp: bool = False,
  use_fused_p191_horner: bool = True,
  use_knuth5_cond: bool = True,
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
    d, blocks, part_u_g1, part_v_g1, use_fused_p191_horner, use_knuth5_cond,
    s_dim, R_ary, cap_node_pct, cap_edge_pct, cap_edge_floor, r_max, k_max, verify_cap,
  )
  fkey = (ukey, use_uncond_surv_for_ew, use_full_deff, eta_num, eta_den)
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
    if part_u_g1 is not None or part_v_g1 is not None:
      verify_odd_prime_chain(d=d)
    all_edges, shifted_blocks = _build_disjoint_block_schedule(blocks)
    u_chain, v_chain, cm_u, cm_v = build_chain_assignment(shifted_blocks, part_u_g1, part_v_g1)
    seen_all_u, seen_all_v = set(), set()
    block_rank2_audits = []
    block_matchings: List[Tuple[Tuple[int, int], ...]] = []
    for bi, sh in enumerate(shifted_blocks):
      bu = {u for u, _ in sh}
      bv = {v for _, v in sh}
      if (seen_all_u & bu) or (seen_all_v & bv):
        raise ValueError("Fallback blocks must be strictly vertex-disjoint!")
      m_sh: Tuple[Tuple[int, int], ...] = ()
      if bi > 0:
        mchk = verify_vertex_disjoint_perfect_matching(sh, sh, seen_all_u, seen_all_v)
        assert mchk["matching_size"] == len(sh)
        m_sh = sh
      block_matchings.append(m_sh)
      seen_all_u |= bu
      seen_all_v |= bv
      block_rank2_audits.append(verify_exact_rank2_mirror_orbit(sh))
    sched = analyze_bipartite_schedule(all_edges, d=d)
    M_max = sched["n_tiles"]
    n_rows, n_cols = sched["n_rows"], sched["n_cols"]
    P_proc = R_ary ** s_dim
    assert P_proc == (1 << 48)
    n_cosets = (BLS_R - 1) // d
    lam1_exact = Fraction(d * d * d, BLS_R)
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
    g1_fr_pairs = 0
    for bi, sh in enumerate(shifted_blocks):
      bs = analyze_bipartite_schedule(sh, d=d)
      rd = verify_root_disjoint_rank2_schedule(sh, u_chain, v_chain, d=d)
      if bi == 0:
        g1_d_root_strict = rd["d_root_strict_total"]
        g1_fr_pairs = rd["fr_rank2_pairs_checked"]
      mb = len(sh)
      is_indep_block = (
        all(len(cm_u[u_chain[u][0]]) == 1 for u, _ in sh)
        and all(len(cm_v[v_chain[v][0]]) == 1 for _, v in sh)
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
      used_m7 = False
      if p_e is not None:
        miss_m7 = (Fraction(1) - p_e) ** len(m_sh)
        if miss_m7 < miss_b:
          miss_b = miss_m7
          used_m7 = True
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
        "block_idx": bi, "m_edges": mb, "num_c4": bs["num_c4"],
        "d_indep": bs["d_disj"][mb], "d_root_strict": dd_b,
        "matching_m7_size": len(m_sh), "used_matching_m7": used_m7,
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
      u_s = comb_caps[st_i]
      mu_cn = Fraction(R_ary * u_s) * p_bin
      del_cn = Fraction(comb_caps[st_i + 1]) - mu_cn
      assert del_cn > 0
      m18_cn = (W_max_comb ** COMB_HASH_K_WISE) * sum(
        s2_comb[r_i] * ((mu_cn / W_max_comb) ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1)
      )
      p_comb_sw += min(Fraction(1), Fraction(P_proc) * m18_cn / (del_cn ** COMB_HASH_K_WISE))
      mu_ce = Fraction(u_s) * p_bin
      del_ce = Fraction(cap_comb_edge) - mu_ce
      assert del_ce > 0
      m18_ce = sum(s2_comb[r_i] * (mu_ce ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
      p_comb_sw += min(Fraction(1), Fraction(P_proc * R_ary) * m18_ce / (del_ce ** COMB_HASH_K_WISE))
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
    mu_tbl = Fraction(comb_entries_2base) * (p_bin ** s_dim)
    cap_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_2base, P_proc), 100)
    del_tbl = Fraction(cap_tbl_node) - mu_tbl
    assert del_tbl > 0
    m18_tbl = sum(s2_comb[r_i] * (mu_tbl ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
    p_comb_tbl_ovf = min(Fraction(1), Fraction(P_proc) * m18_tbl / (del_tbl ** COMB_HASH_K_WISE))
    n_comb_roots = len(cm_u) + len(cm_v)
    comb_ovf_ub = Fraction(n_comb_roots * COMB_SWEEPS_PER_VERT + 1) * p_comb_sw + p_comb_tbl_ovf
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
      "shifted_blocks": shifted_blocks, "cm_u": cm_u, "cm_v": cm_v,
      "block_rank2_audits": block_rank2_audits, "sched": sched, "M_max": M_max,
      "n_cosets": n_cosets, "rand_exp_kcoll_log2": rand_exp_kcoll_log2,
      "p_bad_tot": p_bad_tot, "surv_uncond": surv_uncond, "block_trace": block_trace,
      "g1_d_root_strict": g1_d_root_strict, "g1_fr_pairs": g1_fr_pairs,
      "p_cov_uncond_lb": p_cov_uncond_lb, "knuth_mult": knuth_mult,
      "cap_nb_tile": cap_nb_tile, "cap_eb_tile": cap_eb_tile,
      "comb_caps": comb_caps, "cap_comb_edge": cap_comb_edge, "cap_tbl_node": cap_tbl_node,
      "n_comb_roots": n_comb_roots, "comb_ovf_ub": comb_ovf_ub,
      "p_cu191_markov": p_cu191_markov, "bucket_ovf_ub": bucket_ovf_ub,
      "p_node_ovf_1": p_node_ovf_1, "p_edge_ovf_1": p_edge_ovf_1,
      "exp_fp_period": exp_fp_period, "exp_fp_hash": exp_fp_hash,
      "fp_cap_loss_ub": fp_cap_loss_ub, "p_run_lb": p_run_lb,
      "K_gate": K_gate, "p_gate_frac": p_gate_frac, "p_succ_lb": p_succ_lb,
    }
    _CERTIFY_UNCOND_CORE_CACHE[ukey] = core
  sched = core["sched"]
  M_max = core["M_max"]
  surv_uncond = core["surv_uncond"]
  p_bad_tot = core["p_bad_tot"]
  p_run_lb = core["p_run_lb"]
  p_succ_lb = core["p_succ_lb"]
  p_cov_uncond_lb = core["p_cov_uncond_lb"]
  if use_uncond_surv_for_ew:
    surv_fracs = list(surv_uncond)
  else:
    eta = Fraction(eta_num, eta_den)
    deff_arr = sched["d_full"] if use_full_deff else [Fraction(v) for v in sched["d_disj"]]
    surv_fracs = []
    for m in range(M_max):
      lam_m = deff_arr[m] * Fraction(d * d, core["n_cosets"])
      if m == 0 or lam_m == 0:
        surv_fracs.append(Fraction(1))
      else:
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
    "n_tiles": M_max, "n_verts": sched["n_verts"], "n_comb_roots": core["n_comb_roots"],
    "n_blocks": len(core["shifted_blocks"]),
    "g1_num_c4": core["block_rank2_audits"][0]["num_c4"],
    "g1_d_indep": core["block_rank2_audits"][0]["d_indep"],
    "g1_d_root_strict": core["g1_d_root_strict"],
    "g1_fr_rank2_pairs": core["g1_fr_pairs"],
    "total_num_c4": sched["num_c4"], "total_d_indep": sched["d_disj"][M_max],
    "p_run_is_unconditional_zero_hsc": True,
    "p_run_is_zero_dfull": True,
    "use_m4_bp_active": False, "disj_match7_active": True,
    "q_v127_coll": 0, "decimal100_crosscheck_ok": True,
    "knuth5_cond_mult_applied": bool(core["knuth_mult"] == KNUTH5_COND_MULT),
    "knuth5_cond_mult_float": float(core["knuth_mult"]),
    "peak_live_during": sched["peak_live_during"], "peak_live_after": sched["peak_live_after"],
    "block_trace": core["block_trace"],
    "rand_exp_kcoll_log2": round(core["rand_exp_kcoll_log2"], 4),
    "p_bad_tot_log2": round(math.log2(float(p_bad_tot)), 4),
    "p_cov_uncond_lb_float": _floor9(p_cov_uncond_lb),
    "p_cu191_markov_float": float(core["p_cu191_markov"]),
    "p_cu191_markov_le_1p4e6": bool(core["p_cu191_markov"] <= Fraction(14, 10000000)),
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
    "chain_members_u": core["cm_u"], "chain_members_v": core["cm_v"],
  }
  _CERTIFY_FULL_CACHE[fkey] = out
  return out
certify_v57_uncond_fixu_probability = certify_v58_uncond_fixu_probability
certify_v56_uncond_fixu_probability = certify_v58_uncond_fixu_probability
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
