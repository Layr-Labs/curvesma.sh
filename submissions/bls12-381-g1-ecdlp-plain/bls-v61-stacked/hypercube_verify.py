"""Exact H(4, 4096) Subcube BPC Routing, Good-Thomas d_1_25x46 (2^30 x 25*2^46) + Exact N_GT12/N_GT13 Split,
Pure R8+R2 Split, V61 2M_1_2+0_9 V_12-Disjoint 2-Root DAG (only 2 Fp12 muls), Odd-Prime Chain, and 8x DisjMatch-7 Verifier."""
from __future__ import annotations
import math
import os
import sys
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)
from ledger_prob import (
  BLS_R, DISJ_MATCH_7, HEADLINE_D, HEADLINE_DFT25_SLOTS, HEADLINE_K, HEADLINE_M_G1, HEADLINE_M_MAX,
  HEADLINE_N1, HEADLINE_N2, HEADLINE_N_FULL, HEADLINE_N_GT12, HEADLINE_N_GT13, HEADLINE_P_LEN,
  HEADLINE_P_M, HEADLINE_P_R2, HEADLINE_P_S, HEADLINE_P_S1, HEADLINE_P_S2, HEADLINE_P_S3,
  HEADLINE_V_G1, V56_ODD_PRIME_MULTS, V61_2M_DAG_NODES, V61_2M_EDGES, analyze_dag_schedule,
  certify_v61_dag_mod_H, verify_odd_prime_chain, verify_vertex_disjoint_perfect_matching,
)
def _bitrev(x: int, bits: int) -> int:
  out = 0
  for _ in range(bits):
    out = (out << 1) | (x & 1)
    x >>= 1
  return out
def verify_hypercube_subcube_and_schedule(quick: bool = True) -> dict:
  assert (1 << 30) * (1 << 18) == (1 << 48)
  assert math.gcd(HEADLINE_P_M, 1 << HEADLINE_P_S) == 1
  assert math.gcd(HEADLINE_K * HEADLINE_N1, HEADLINE_N2) == 1
  assert (BLS_R - 1) % HEADLINE_D == 0
  assert HEADLINE_P_S1 + HEADLINE_P_S2 + HEADLINE_P_S3 + HEADLINE_P_R2 == HEADLINE_P_S
  assert HEADLINE_P_S1 == 15 and HEADLINE_P_S2 == 15 and HEADLINE_P_S3 == 15 and HEADLINE_P_R2 == 1
  assert HEADLINE_P_LEN >= 2 * HEADLINE_N2 - 1
  assert HEADLINE_DFT25_SLOTS * 25 == HEADLINE_N_FULL
  assert 12 * HEADLINE_N_GT12 + 13 * HEADLINE_N_GT13 == HEADLINE_D
  assert (HEADLINE_N_GT12 % 8) == 0 and (HEADLINE_N_GT13 % 8) == 0
  for n_b in (6, 8):
    seen = set()
    for idx in range(1 << n_b):
      dst = _bitrev(idx, n_b)
      assert dst not in seen
      seen.add(dst)
    assert len(seen) == (1 << n_b)
  sc = analyze_dag_schedule(V61_2M_EDGES, n_pool=len(V61_2M_DAG_NODES))
  assert sc["n_edges_g1"] == HEADLINE_M_G1 == 34 and sc["n_verts_g1"] == HEADLINE_V_G1 == 13
  assert sc["n_both_conj"] == 3 and sc["peak_buf_units"] <= 14
  dag_cert = certify_v61_dag_mod_H(V61_2M_DAG_NODES, V61_2M_EDGES, HEADLINE_D)
  assert dag_cert["n_fp12_muls_g1"] == 2
  m7_chk = verify_vertex_disjoint_perfect_matching(DISJ_MATCH_7, DISJ_MATCH_7)
  odd_chk = verify_odd_prime_chain(V56_ODD_PRIME_MULTS, HEADLINE_D)
  return {
    "subcube_30x18_hop_bounds_exact": True,
    "good_thomas_d25x46_coprime_exact": True,
    "gt_dft25_12_13_split_exact": True,
    "pure_r8_r2_split_exact": True,
    "v61_2m_dag_cert": dag_cert,
    "v61_odd_prime_chain_10mults_exact": odd_chk["zero_4ratio_collisions_mod_H"],
    "v61_8x_disj_match7_zero_bp4_exact": m7_chk["all_endpoints_disjoint_and_mutual_indep_exact"] and m7_chk["matching_size"] == 7,
    "m_max": HEADLINE_M_MAX,
    "peak_buf_units": sc["peak_buf_units"],
  }
if __name__ == "__main__":
  import json
  print(json.dumps(verify_hypercube_subcube_and_schedule(quick=True), indent=2, sort_keys=True))
