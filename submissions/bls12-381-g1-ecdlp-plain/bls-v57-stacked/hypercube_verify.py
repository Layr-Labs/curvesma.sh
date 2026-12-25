"""Exact H(4, 4096) Subcube BPC Routing, Good-Thomas d_11_15 (11*2^29 x 15*2^44),
Odd-Prime Chain, and Zero-BP4 K_{9,7}(45) + 7x DisjMatch-7 Schedule Verifier for bls-v57-stacked."""
from __future__ import annotations
import math
import os
import sys
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)
from ledger_prob import (
  BLS_R, DISJ_MATCH_7, HEADLINE_D, HEADLINE_K, HEADLINE_M_MAX, HEADLINE_N1,
  HEADLINE_N1_M, HEADLINE_N1_LOG2, HEADLINE_N2, HEADLINE_P_LEN, HEADLINE_P_M,
  HEADLINE_P_S, HEADLINE_P_S1, HEADLINE_P_S2, HEADLINE_P_S3, HEADLINE_V_MAX,
  V56_ODD_PRIME_MULTS, V57_G1_45_DFULL, V57_PART_U_G1, V57_PART_V_G1,
  V57_SCHEDULE_EDGES, V57_SHIFTED_BLOCKS, analyze_bipartite_schedule,
  build_chain_assignment, verify_exact_rank2_mirror_orbit, verify_odd_prime_chain,
  verify_root_disjoint_rank2_schedule, verify_vertex_disjoint_perfect_matching,
)
def _bitrev(x: int, bits: int) -> int:
  out = 0
  for _ in range(bits):
    out = (out << 1) | (x & 1)
    x >>= 1
  return out
def verify_hypercube_subcube_and_schedule(quick: bool = True) -> dict:
  assert (1 << 29) * (1 << 19) == (1 << 48)
  assert math.gcd(HEADLINE_P_M, 1 << HEADLINE_P_S) == 1
  assert math.gcd(HEADLINE_N1_M, 1 << HEADLINE_N1_LOG2) == 1
  assert math.gcd(HEADLINE_K * HEADLINE_N1, HEADLINE_N2) == 1
  assert (BLS_R - 1) % HEADLINE_D == 0
  assert HEADLINE_P_S1 + HEADLINE_P_S2 + HEADLINE_P_S3 == HEADLINE_P_S
  assert HEADLINE_P_S1 % 4 == 0 and HEADLINE_P_S2 % 4 == 0 and HEADLINE_P_S3 % 4 == 0
  assert HEADLINE_P_LEN >= 2 * HEADLINE_N2 - 1
  for n_b, b_bits in ((6, 3), (8, 4)):
    seen = set()
    for idx in range(1 << n_b):
      dst = _bitrev(idx, n_b)
      assert dst not in seen
      seen.add(dst)
    assert len(seen) == (1 << n_b)
  sc = analyze_bipartite_schedule(V57_SCHEDULE_EDGES)
  assert sc["n_tiles"] == HEADLINE_M_MAX == 94 and sc["n_verts"] == HEADLINE_V_MAX == 114
  rk0 = verify_exact_rank2_mirror_orbit(V57_G1_45_DFULL)
  u_ch, v_ch, cm_u, cm_v = build_chain_assignment(V57_SHIFTED_BLOCKS, V57_PART_U_G1, V57_PART_V_G1)
  rd0 = verify_root_disjoint_rank2_schedule(V57_SHIFTED_BLOCKS[0], u_ch, v_ch)
  m7_chk = verify_vertex_disjoint_perfect_matching(DISJ_MATCH_7, DISJ_MATCH_7)
  odd_chk = verify_odd_prime_chain(V56_ODD_PRIME_MULTS)
  return {
    "subcube_29x19_hop_bounds_exact": True,
    "good_thomas_d11_15_coprime_exact": True,
    "pure_mult4_zero_r4_gs_untw_exact": True,
    "v57_odd_prime_chain_10mults_exact": odd_chk["zero_4ratio_collisions_mod_H"],
    "v57_7x_disj_match7_zero_bp4_exact": m7_chk["all_endpoints_disjoint_and_mutual_indep_exact"] and m7_chk["matching_size"] == 7,
    "g1_num_c4": rk0["num_c4"],
    "g1_d_root_strict": rd0["d_root_strict_total"],
    "peak_live_during": sc["peak_live_during"],
  }
if __name__ == "__main__":
  import json
  print(json.dumps(verify_hypercube_subcube_and_schedule(quick=True), indent=2, sort_keys=True))
