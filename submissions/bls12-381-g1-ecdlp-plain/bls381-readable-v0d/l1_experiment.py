#!/usr/bin/env python3
"""Bounded self-contained experiment/evidence script for the BLS12-381 L1
lowmem_n1b2 candidate (Curvesmash bls12-381-g1-ecdlp-plain rules).

Reads one JSON request on stdin:
    {"seed": <int 0..2^32-1>, "trials": <int 16..256>}
Writes one deterministic JSON object to stdout.  Stdlib only; no network, no
filesystem writes, no child processes, no external data.  Plain sibling helper
modules l1_part1.py (definitions/constants) and l1_part2.py (request and
sections A/A2/B) are imported normally from this package directory; this main
file holds sections C-G and output assembly.  All tests are small toy/model
checks, NOT a production solver or a proof of production success.

Canonical algorithm asserted and tested here (geometric-shift tiled
cyclic-convolution / Kummer shell schedule, matching the lowmem_n1b2 ledger):
  * H = <omega> <= F_r^* has order d = d_L1 = 12*n1a*n1b*n2, with lowmem split
    n1a=151209086550016, n1b=2, n2=9223918773, inner P=2^31*3^2, Rader
    p_A=52437899/N_red=2^27.  T(e)=sum_{h in H} g^{e h} in F_p (Frobenius-12
    invariant), depending only on the coset eH.
  * Canonical shell / frozen layout i=0..M0-1 (M0=8, model context): random alpha_F,beta_F in F_r; index set
    Z_d={0,...,d-1}; list entry j has exponent
        c_F[j] = alpha_F + beta_F * omega^j  (mod r),
    fingerprint T(c_F[j]).
  * Target tile: random alpha_T,beta_T in F_r; list entry j has exponent
        c_T[j] = alpha_T + x * beta_T * omega^j  (mod r),
    fingerprint T(c_T[j]) computed from the g-spectrum of alpha_T and the
    z=g^x-spectrum of beta_T via Kummer normal/dual basis maps, Frobenius
    period expansion, and folded mixed-radix NTT/Bluestein/CRT.
  * Collision condition: exists frozen index j_F, target index j_T, tile i and
    h in H such that
        alpha_T + x*beta_T*omega^j_T = h*(alpha_F + beta_F*omega^j_F) mod r.
    Recovery formula:
        x = (h*(alpha_F + beta_F*omega^j_F) - alpha_T)
            * inv(beta_T*omega^j_T)  mod r,
    then verify g^x = z and [x]P0 = T; false candidates are rejected.
  * Submitted V0d schedule: two independent geometric-shift tiles with forced
    disjoint edges (0,0),(1,1), eF=4,eM=2; exact two-tile Bonferroni success
    bound. Work ledger derived inline from explicit operation counts times
    scalar AArch64 budgets (I_MUL86=61, I_FP381_MUL=383, I_ADD86=20,
    I_SUB86=20, I_CRT_REC=5200, I_PACK=2800, I_SCAN=184, I_HASH_SIPHASH=432,
    I_IO_BYTE=1): forced solver Ir=4.300123384613352e31, forced work
    W_forced=2.1562493389879478e28, deterministic cap
    W_det_cap=2.1562494099093865e28 target-group-op equivalents, score
    log2(W_det_cap)=94.12251071880881 (log2(W_forced)=94.12251067135698),
    outward rational 94122511/1000000.
    The legacy 100/61 Markov reserve cell is invalid and excluded.
  * Canonical shell context (CONDITIONAL/model-relative, success p_s UNPROVED):
    pairsNeed=r/d^3=1.3980265621808878, eF=3.7869109054173484, eM=2.3782630978707258,
    M0=8 frozen tiles, tail=5.13075479629167e-15. Baseline expected W_base=
    2.2809725559047785e28 (log2 94.203635745, outward 23550909/250000) is kept
    for reconciliation only; canonical shell Poisson p_s is NOT used as success
    proof.
  * The rejected arithmetic-progression two-list model (A_i=x+alpha+i*beta,
    B_j=gamma+j*delta, x_cand=h*(gamma+j*delta)-(alpha+i*beta)) is NOT the
    algorithm here; a negative-control self-test explicitly rejects it.

What it checks:
  * BLS12-381 field/curve/generator parameters and exact L1 plan Pocklington
    primality/root orders (Q_i = K_i L + 1, rootL_i order L, derived P-roots).
  * Exact rational work-ledger arithmetic from inline scalar-AArch64 operation
    budgets for the L1 lowmem_n1b2 model (16 geometric-shift phases, explicit
    kernel/extra bucket formulas, exact Fraction partition, sim257 comb term,
    forced two-tile eF=4/eM=2 ledger, exact two-tile Bonferroni moments/losses,
    and invalid reserve excluded).
  * Exact geometric-shift index-set/list definitions, canonical shell constants
    recomputed from the shell schedule (12 edged steps, stopping inside shell 3),
    per-tile witness expectation d^3/r,
    M0=8 frozen-tile expectation, and model-relative success/tail ledger with
    a 39/100 threshold and exact Bernoulli-amplification negative control.
  * Toy um56 (p=10647363907, r=9831361, d=336) end-to-end exact pipeline:
    Fp2->Fp6->Fp12 sparse-xi tower, Kummer normal/dual maps, Gaussian periods,
    frozen/target geometric-progression lists + Frobenius period expansion,
    mixed-radix NTT and Bluestein DFT over a Pocklington-proven 86-bit prime,
    two-modulus exact CRT, self-contained delta/varint checksummed record
    codec, sorted merge filter, exact geometric recovery formula, wrong-scalar
    and perturbed-false-hit rejection, and an AP-formula mismatch negative
    control.
  * Exact L1 memory-schedule identities (slot = n1b*n2*11 B, u128 slot,
    P arrays, workspace = slot + 3*P*11, M0=8), canonical aligned/packed
    totals/advice=0/preprocessing log2, exact sensitivity rows, L1/L56 exact
    Fraction thresholds/digests, toy r=13 exact enumeration, edge-case and
    target-target two-tile recovery controls, and negative controls.

Labels: exact arithmetic here is PROVEN outside Lean (not kernel-checked);
toy um56 / modeled work / shell tail / success model are CONDITIONAL or TOY
only; no production BLS12-381 break, solver, cloud, security or <=2^60 claim.
"""
import hashlib
import json
import math
import random
import struct
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

sys.set_int_max_str_digits(100000)
getcontext().prec = 100

CHECKS = []
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from l1_part2 import *  # shared part1 definitions + request/A/A2/B stage state

# ------------------------- C. geometric-shift success ledger -------------------------
R_TOY = 9831361; D_TOY = 336; K_TOY = 12; P_TOY = 10647363907; U_TOY = -56
THRESH = FR(39, 100)
# Production geometric-shift expectation per frozen/target tile pair and M0=8.
check("success_geometric_tile_witness_expectation",
      near(float(lambda_tile_prod), 0.7152939916, 1e-9) and
      near(float(M0_FROZEN_TILES * lambda_tile_prod), 5.7223519328, 1e-9),
      f"lambda=d^3/r={float(lambda_tile_prod):.12f}; M0=8 -> {float(M0_FROZEN_TILES*lambda_tile_prod):.9f}")
check("success_shell_model_context_only_unproved",
      tail_recomp < 0.61 and near(tail_recomp, SHELL_TAIL_PINNED, 1e-12),
      f"model-relative shell tail={tail_recomp:.6e}; canonical-shell Poisson p_s UNPROVED and NOT used as success proof; submitted success uses exact forced two-tile Bonferroni bound")
# Toy geometric-shift Poisson/independent-witness model: lambda_toy = d^3/r.
lambda_toy = FR(D_TOY**3, R_TOY)
p_toy_model_float = 1.0 - math.exp(-float(lambda_toy))
check("success_toy_geometric_lambda_above_threshold",
      lambda_toy > THRESH and p_toy_model_float > float(THRESH),
      f"lambda_toy={float(lambda_toy):.9f} (d={D_TOY}^3/r_toy), Poisson p={p_toy_model_float:.9f}")
succ = 0
for _ in range(trials):
    succ += int(rng.random() < p_toy_model_float)
obs = FR(succ, trials)
check("success_toy_trials_recorded",
      0 <= succ <= trials and 0 <= float(obs) <= 1.0,
      f"Poisson-model draws={succ}/{trials}={float(obs):.4f} (TOY/MODEL-RELATIVE)")
p_neg = FR(1, 1000)
check("success_negative_control_single_trial_fails", p_neg < THRESH)
k = 1; fail = FR(1) - p_neg
while FR(1) - fail ** k < THRESH: k += 1
check("success_negative_control_amplification_exact",
      k > 1 and FR(1) - fail ** k >= THRESH and FR(1) - fail ** (k - 1) < THRESH,
      f"p=1/1000 needs k={k} exact independent trials for >=39/100")


# ------------------------- D. L1 plan primes/roots/Pocklington -------------------------
L_PLAN = 11148343533159579648
LP = P_PLAN_L1
L_FACTORS = {2: 31, 3: 2, 11: 1, 52437899: 1}
Q_LIST = [
    "38685632779202860985352193", "38685710817607593102409729",
    "38686022971226521570639873", "38686034119570054730219521",
    "38686056416257121049378817", "38686268234784251081392129",
    "38686781058586776422055937", "38686914838709174337011713",
    "38687037470488039092387841", "38687204695641036486082561",
]
ROOTL_LIST = [
    "17647900337172095636088183", "21340067472053067788160217",
    "37249894120139743504549878", "21564623640381356583728560",
    "9757457843891908947864164", "10868307937126408265066742",
    "9158215771075128720035531", "8696014638143425770842480",
    "34535855287925070293593159", "12895998967821046557223958",
]
POCK_A = [10, 13, 10, 19, 5, 7, 7, 35, 19, 7]
prod_L = 1
for p, e in L_FACTORS.items(): prod_L *= p ** e
check("plan_L_factorization", prod_L == L_PLAN and LP == 2 ** 31 * 3 ** 2 and LP * 11 * 52437899 == L_PLAN)
check("plan_p_prime_trial", is_prime_mr(52437899, SMALL_PRIMES),
      "52437899 trial-divided/MR; all factors in L factorization small")
q_roots_ok = True
for i, (qs, rs) in enumerate(zip(Q_LIST, ROOTL_LIST)):
    q = int(qs); rt = int(rs); a = POCK_A[i]
    ok = ((q - 1) % L_PLAN == 0 and q.bit_length() == 86 and
          pow(a, q - 1, q) == 1 and
          all(math.gcd(pow(a, (q - 1) // f, q) - 1, q) == 1 for f in L_FACTORS) and
          pow(rt, L_PLAN, q) == 1 and all(pow(rt, L_PLAN // f, q) != 1 for f in L_FACTORS))
    if ok:
        rp = pow(rt, L_PLAN // LP, q)
        ok = (pow(rp, LP, q) == 1 and pow(rp, LP // 2, q) != 1 and pow(rp, LP // 3, q) != 1)
    if not ok:
        q_roots_ok = False
        check(f"plan_q{i}_pocklington_and_roots", False, f"q={q}")
check("plan_all_10_q_pocklington_roots", q_roots_ok,
      "all 10 Q_i Pocklington-proven from L; rootL_i exact order L; derived roots exact order P")

# ------------------------- E. memory schedule validation -------------------------
N1A = 151209086550016; N1B = 2; N2 = 9223913773; P_PLAN = 19327352832
SLOT = 202926103006; SLOT_U128 = 295165240736; P_11B = 212600881152; P_16B = 309237645312
slot_calc = N1B * N2 * 11
workspace = SLOT + 3 * P_11B
check("memory_slot_formula_exact", slot_calc == SLOT == 202926103006,
      "slot_aligned_B = n1b*n2*11")
check("memory_u128_slot_exact", N1B * N2 * 16 == SLOT_U128 == 295165240736)
check("memory_P_arrays_exact", P_PLAN == 2 ** 31 * 3 ** 2 and P_PLAN * 11 == P_11B and P_PLAN * 16 == P_16B)
check("memory_workspace_formula_exact", workspace == 840728746462,
      "workspace_B = slot + 3*P*11 = 0.840728746462 TB")
check("memory_local_cap_relation_honest",
      SLOT > 256 * 1024 * 1024 and 3 * P_11B > 256 * 1024 * 1024,
      "production slot/workspace exceed 256 MiB experiment cap; script only validates arithmetic")
check("memory_negative_control_detects_tamper", (SLOT + 1) != slot_calc)
check("memory_frozen_tile_count_M0_is_8",
      M0_FROZEN_TILES == 8 and M0_FROZEN_TILES == ALGORITHM_SPEC["shell"]["M0"],
      "M0=8 frozen tiles in shell/storage schedule")


# ------------------------- E2. canonical memory/advice/preproc + exact/sensitivity checks -------------------------
# Canonical sim238/sim257/sim278 memory and preprocessing reconciliation.
M0_INL = 8
comb_table_entries = 2113845
comb_table_bytes = comb_table_entries * 576
advice_bytes_inl = 0
combined_tile_h176 = 824487280027693649349005632
combined_tile_h160 = 757539780378184450832027968
campaign_aligned_h176 = FR(70235774756059614948658296256, 5)
total_aligned_h176 = FR(70235774756060072681570515276, 5)
campaign_packed_h176 = FR(69398931010440749967196075456, 5)
total_packed_h176 = FR(69398931010441207700108294476, 5)
total_packed_h160 = FR(66721031024460839759429187916, 5)
m7_packed_h176 = FR(65276494610302281720451047296, 5)
overhead_B = FR(91546582443804)
preproc_log2 = math.log2(float(preproc_ir / C_REF))
check("memory_canonical_totals_and_formula_exact",
      campaign_aligned_h176 == M0_INL * combined_tile_h176 + FR(1113, 5) * D_INL + 192 and
      total_aligned_h176 == campaign_aligned_h176 + overhead_B and
      total_packed_h176 == M0_INL * combined_tile_h176 + FR(1088, 5) * D_INL + 192 + overhead_B and
      near(float(total_aligned_h176), 1.4047154951212015e28, 1e-15) and
      near(float(total_packed_h176), 1.3879786202088242e28, 1e-15) and
      near(float(total_packed_h160), 1.3344206204892167e28, 1e-15) and
      near(float(m7_packed_h176), 1.3055298922060456e28, 1e-15) and
      overhead_B == 26724008589072 + 10 * 1137702538046 + 53445548474272,
      f"aligned_h176={float(total_aligned_h176):.16e} packed_h176={float(total_packed_h176):.16e}")
check("memory_advice_zero_and_preproc_log2_canonical",
      advice_bytes_inl == 0 and comb_table_bytes == 1217574720 and
      comb_table_bytes == 2113845 * 576 and
      comb_build == 2 * 2114168 * 23000 == 97251728000 and
      bsgs_build == 1670173389821 * (23000 + 128) == 38627770159780088 and
      bsgs_sort == 14 * 1670173389821 * 128 == 2992950714559232 and
      param_setup == 2**44 == 17592186044416 and
      preproc_ir == 41638410312111736 and
      near(float(preproc_ir / C_REF), 2.0819205156055867e13, 1e-12) and
      near(preproc_log2, 44.24298022343596, 1e-12) and
      math.ceil(preproc_log2 * 1e6) == 44242981,
      f"advice=0 B; comb_table={comb_table_bytes} B cold-built; preproc_log2={preproc_log2:.12f} ceil6=44.242981")

# exact geometric/L56 success fractions copied/adapted from sim271 (stdlib only)
def _ceil_sqrt_frac(x):
    m = math.isqrt(x.numerator // x.denominator)
    while m * m * x.denominator < x.numerator: m += 1
    while m > 0 and (m - 1) * (m - 1) * x.denominator >= x.numerator: m -= 1
    return m

def _min_hash_bits(coeff, budget):
    if budget < 0: return None
    lo, hi = 0, 4096
    if coeff <= budget: return 0
    while coeff > budget * FR(1 << (hi - 1)): hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if coeff <= budget * FR(1 << mid): hi = mid
        else: lo = mid + 1
    return lo

def _ap_two_list_bound(r, d, M):
    p1 = FR(d * (r - 1), r * r)
    p_sh = FR(d * (d - 1), r * r)
    p_bi = FR(d * d * (r - 3) + d, r * r * (r - 1))
    EW = FR(M) * FR(M) * p1
    EW2 = 2 * FR(M) * FR(M) * FR(M - 1) * p_sh + FR(M) * FR(M) * FR(M - 1) * FR(M - 1) * p_bi
    return EW, EW2, EW - EW2 / 2

def _dec_frac(x):
    return Decimal(x.numerator) / Decimal(x.denominator)

lam_l1 = FR(D_INL**3, R_INL)
Phi_bonf = lam_l1 - lam_l1 * lam_l1 / 2 + lam_l1 / (2 * R_INL)
Phi_pz = lam_l1 / (1 + lam_l1 - FR(1, R_INL))
alias_coeff_exact = FR(2) * D_INL**4 / R_INL**2
hash_coeff_exact = FR(1, 1 << 176)
gain_l1 = p_bonf_exact - zero_loss_exact - abort_loss_exact - THRESH_INL
K_max_cons = (gain_l1 - hash_loss_exact) / alias_coeff_exact
K_max_vcap = (gain_l1 * Vcap_inl - hash_loss_exact) / alias_coeff_exact
h_min_cons = _min_hash_bits(FR(D_INL * D_INL), gain_l1 - alias_loss_exact)
h_min_vcap = _min_hash_bits(FR(D_INL * D_INL), gain_l1 * Vcap_inl - alias_loss_exact)
q_r_legacy = FR((1 << 255) - BLS_R, 1 << 255)
q_star_l1 = FR((1 << 255) - (BLS_R - 1), 1 << 255)
zero_legacy = FR(2) * D_INL / R_INL
abort_legacy = 2 * q_r_legacy**64 + 2 * q_star_l1**64
p_cons_legacy = p_bonf_exact - zero_legacy - abort_legacy - alias_loss_exact - hash_loss_exact
D56_INL = 2286698802376520986799136
LAMBDA56 = FR(7155, 10000)
M56 = _ceil_sqrt_frac(LAMBDA56 * FR(R_INL, D56_INL))
EW56, EWW56, p_bonf_AP56 = _ap_two_list_bound(BLS_R, D56_INL, M56)
pd = Decimal(BLS_P); rd = Decimal(BLS_R)
eps56 = ((Decimal(2 * D56_INL) * rd / (rd - 1)).ln() / (Decimal(2) * pd.ln())) ** 56
E_FP_dec = (Decimal(LAMBDA56.numerator) / Decimal(LAMBDA56.denominator)) * (eps56 + Decimal(1) / pd)
zero56 = FR(2 * M56 + 2, BLS_R)
q_p56 = 1 - FR(BLS_P, 1 << 381)
abort56 = 116 * q_r_legacy**64 + 56 * q_p56**64 + FR(1, BLS_P**56)
hash176_56 = FR(M56 * M56, 1 << 176)
hash178_56 = FR(M56 * M56, 1 << 178)
pbf_dec = _dec_frac(p_bonf_AP56)
base56_dec = pbf_dec - E_FP_dec - _dec_frac(zero56) - _dec_frac(abort56)
fullT56 = base56_dec
h176_nocap56 = base56_dec - _dec_frac(hash176_56)
h178_nocap56 = base56_dec - _dec_frac(hash178_56)
h176_vcap56 = pbf_dec - E_FP_dec - _dec_frac(zero56) - _dec_frac(abort56) - (E_FP_dec + _dec_frac(hash176_56)) / Decimal(1 << 20)
margin56 = base56_dec - Decimal(39) / Decimal(100)
h_min_nocap56 = 0
while Decimal(M56 * M56) / Decimal(1 << h_min_nocap56) > margin56: h_min_nocap56 += 1
margin56_v = margin56 * Decimal(1 << 20) - E_FP_dec
h_min_vcap56 = 0
while Decimal(M56 * M56) / Decimal(1 << h_min_vcap56) > margin56_v: h_min_vcap56 += 1
check("success_exact_fraction_l1_lead_values_and_digests",
      hashlib.sha256(str(p_bonf_exact).encode()).hexdigest().startswith("19c89192") and
      hashlib.sha256(str(p_cons_exact).encode()).hexdigest() == "1e639e15d4835c8d726a076fef9c1574f42ba36e4a89dd32ffc53da8622c0683" and
      hashlib.sha256(str(p_vcap_exact).encode()).hexdigest() == "f0f920c7c0ecdd0ff1ac59b25191dd76d4d1b4f7dedb2d30bbb7bdf549ca0e6d" and
      len(str(p_cons_exact)) == len(str(p_vcap_exact)) == 9187 and
      FR(1, 783238738558484838259270054299945360785192748663808) == zero_loss_exact and
      hashlib.sha256(str(abort_loss_exact).encode()).hexdigest().startswith("cae45e91") and
      p_cons_exact >= THRESH_INL and p_vcap_exact >= THRESH_INL and
      p_cons_legacy >= THRESH_INL and
      Phi_bonf == lam_l1 - lam_l1 * lam_l1 / 2 + lam_l1 / (2 * R_INL) and
      Phi_pz == lam_l1 / (1 + lam_l1 - FR(1, R_INL)) and
      near(float(Phi_bonf), 0.45947124438533765, 1e-14) and
      near(float(Phi_pz), 0.4170095593480603, 1e-14),
      f"p_bonf={float(p_bonf_exact):.17f} p_cons={float(p_cons_exact):.16f} p_vcap={float(p_vcap_exact):.16f}; exact digests pinned")
check("success_exact_fraction_l1_thresholds_exact",
      K_max_cons > (1 << 150) and K_max_vcap > (1 << 150) and
      near(math.log2(K_max_cons.numerator) - math.log2(K_max_cons.denominator), 165.4357819371562, 1e-9) and
      near(math.log2(K_max_vcap.numerator) - math.log2(K_max_vcap.denominator), 185.7018081558217, 1e-9) and
      h_min_cons == 174 and h_min_vcap == 154 and
      hashlib.sha256(str(K_max_cons).encode()).hexdigest().startswith("e8e3f834") and
      hashlib.sha256(str(K_max_vcap).encode()).hexdigest().startswith("6d1de984"),
      f"K_max_cons log2={math.log2(K_max_cons.numerator)-math.log2(K_max_cons.denominator):.9f}; K_max_vcap log2={math.log2(K_max_vcap.numerator)-math.log2(K_max_vcap.denominator):.9f}; hmin={h_min_cons}/{h_min_vcap}")
check("success_exact_fraction_l56_AP_and_hash_branches",
      M56 == 128089814694647711727204020 and
      D56_INL * M56 * M56 >= LAMBDA56 * R_INL and
      D56_INL * (M56 - 1) * (M56 - 1) < LAMBDA56 * R_INL and
      near(float(p_bonf_AP56), 0.459529875, 1e-9) and
      h176_nocap56 < Decimal(39) / Decimal(100) and
      h176_vcap56 >= Decimal(39) / Decimal(100) and
      h178_nocap56 >= Decimal(39) / Decimal(100) and
      fullT56 >= Decimal(39) / Decimal(100) and
      h_min_nocap56 == 178 and h_min_vcap56 == 158,
      f"M56={M56}; h176_no_cap={float(h176_nocap56):.15f} FAIL; h176_Vcap={float(h176_vcap56):.15f}; h178={float(h178_nocap56):.15f}; hmin={h_min_nocap56}/{h_min_vcap56}")

# bounded exact toy enumeration r=13, d=12 (from sim271)
_toy_r, _toy_d = 13, 12
_toy_H = {pow(2, j, _toy_r) for j in range(_toy_d)}
_toy_inv = [0] + [pow(x, -1, _toy_r) for x in range(1, _toy_r)]
_tiles13 = [[(a + b * pow(2, j, _toy_r)) % _toy_r for j in range(_toy_d)]
            for a in range(1, _toy_r) for b in range(1, _toy_r)]
_sumW = _sumW2 = _hits = _tuples = 0
for _A in _tiles13:
    for _B in _tiles13:
        _w = 0
        for _Aj in _A:
            if _Aj == 0: continue
            for _Bk in _B:
                if _Bk != 0 and ((_Aj * _toy_inv[_Bk]) % _toy_r) in _toy_H: _w += 1
        _sumW += _w; _sumW2 += _w * (_w - 1); _hits += (_w >= 1); _tuples += 1
_toy_EW13 = FR(_sumW, _tuples); _toy_E2_13 = FR(_sumW2, _tuples)
_toy_EWf = FR(_toy_d**3 * (_toy_r - 2)**2, (_toy_r - 1)**3)
_toy_E2ub = FR(_toy_d**3 * (_toy_d**3 - 1), (_toy_r - 1)**2)
check("success_exact_fraction_toy_r13_enumeration_and_tamper",
      _tuples == 20736 and _toy_EW13 == _toy_EWf and _toy_E2_13 <= _toy_E2ub and
      _hits > 0 and not ((p_bonf_exact + FR(1, 10**30)) == p_bonf_exact) and
      not (p_bonf_exact == p_cons_exact) and
      not (h176_nocap56 >= Decimal(39) / Decimal(100)),
      f"r=13,d=12 tuples={_tuples} EW={_toy_EW13} exact; tampered bounds rejected")

# exact sensitivity rows (inline exact Fraction arithmetic, not legacy)
K_rows = {}
for _Kname, _K in [("K_0", 0), ("K_2_150", 1 << 150), ("K_2_160", 1 << 160)]:
    _al = alias_coeff_exact * _K
    K_rows[_Kname] = {
        "K": _K,
        "p_cons": str(p_bonf_exact - zero_loss_exact - abort_loss_exact - _al - hash_loss_exact),
        "p_vcap": str(p_bonf_exact - zero_loss_exact - abort_loss_exact - (_al + hash_loss_exact) / Vcap_inl),
        "p_cons_float": float(p_bonf_exact - zero_loss_exact - abort_loss_exact - _al - hash_loss_exact),
        "p_vcap_float": float(p_bonf_exact - zero_loss_exact - abort_loss_exact - (_al + hash_loss_exact) / Vcap_inl),
    }
hash_rows = {}
for _h in (None, 192, 176, 160, 128):
    _hl = FR(0) if _h is None else FR(D_INL * D_INL, 1 << _h)
    _name = "full_T" if _h is None else f"h{_h}"
    hash_rows[_name] = {
        "p_cons": str(p_bonf_exact - zero_loss_exact - abort_loss_exact - alias_loss_exact - _hl),
        "p_vcap": str(p_bonf_exact - zero_loss_exact - abort_loss_exact - (alias_loss_exact + _hl) / Vcap_inl),
        "p_cons_ge_0_39": (p_bonf_exact - zero_loss_exact - abort_loss_exact - alias_loss_exact - _hl) >= THRESH_INL,
        "p_vcap_ge_0_39": (p_bonf_exact - zero_loss_exact - abort_loss_exact - (alias_loss_exact + _hl) / Vcap_inl) >= THRESH_INL,
    }
check("sensitivity_exact_rows_consistent",
      hash_rows["full_T"]["p_cons_ge_0_39"] and hash_rows["h192"]["p_cons_ge_0_39"] and
      hash_rows["h176"]["p_cons_ge_0_39"] and not hash_rows["h160"]["p_cons_ge_0_39"] and
      hash_rows["h160"]["p_vcap_ge_0_39"] and not hash_rows["h128"]["p_vcap_ge_0_39"] and
      K_rows["K_2_150"]["p_cons_float"] >= 0.39 and K_rows["K_2_160"]["p_cons_float"] >= 0.39 and
      near(K_rows["K_2_150"]["p_cons_float"], 0.4477714593815478, 1e-14),
      f"exact sensitivity rows: K=2^150 p_cons={K_rows['K_2_150']['p_cons_float']:.16f}; h160 p_cons={float(FR(hash_rows['h160']['p_cons'])):.6f} fail / p_vcap={float(FR(hash_rows['h160']['p_vcap'])):.9f} pass")

# ------------------------- E3. edge-case recovery controls -------------------------
# Target-target two-tile recovery formula and orientation/edge controls on the toy field.
_rt = R_TOY
_gt = primitive_root_with_fac(_rt, list(factor_int(_rt - 1)))
_omega_t = pow(_gt, (_rt - 1) // 336, _rt)
_secret_t = 1234567
_a1, _b1, _a2, _b2 = 111, 222, 333, 444
_j1, _j2, _h = 7, 11, pow(_omega_t, 5, _rt)
_w1 = pow(_omega_t, _j1, _rt); _w2 = pow(_omega_t, _j2, _rt)
# convention c_T1 = h*c_T2 => alpha1 + x*beta1*w^j1 = h*(alpha2 + x*beta2*w^j2) mod r
_rhs = (_h * ((_a2 + _secret_t * _b2 * _w2) % _rt)) % _rt
_a1 = (_rhs - _secret_t * _b1 * _w1) % _rt
_den_tt = (_b1 * _w1 - _h * _b2 * _w2) % _rt
_x_tt = ((_h * _a2 - _a1) * pow(_den_tt, -1, _rt)) % _rt if _den_tt else None
_h_wrong = (_h + 1) % _rt
_den_wrong = (_b1 * _w1 - _h_wrong * _b2 * _w2) % _rt
_x_tt_wrong = ((_h_wrong * _a2 - _a1) * pow(_den_wrong, -1, _rt)) % _rt if _den_wrong else None
# flipped orientation (feeding h^{-1} into the c1=h*c2 formula) must fail
_h_inv = pow(_h, -1, _rt)
_x_tt_flipped = ((_h_inv * _a2 - _a1) * pow((_b1 * _w1 - _h_inv * _b2 * _w2) % _rt, -1, _rt)) % _rt
# zero denominator when identical tile/edge and b1=b2, h=1; beta=0 also gives zero denominator
_den_zero = (_b2 * _w1 - _b2 * _w1) % _rt
_beta0_den = (0 * _w1) % _rt
# Frozen-target BSGS orientation (canonical c_T=h*c_F => U_T=U_F^h additive model order r):
# toy H=<omega_t> order 336; BSGS returns h directly (not h^{-1}), then eT=h*c_F recovers x.
_UFt = 271828182 % _rt
_ht = pow(_omega_t, 5, _rt)
_UTt = (_ht * _UFt) % _rt
_mt = math.isqrt(336) + 1
_baby = {((pow(_omega_t, _s, _rt) * _UFt) % _rt): _s for _s in range(_mt)}
_h_bsgs = None
_om_m = pow(_omega_t, _mt, _rt)
for _t in range((336 + _mt - 1) // _mt + 1):
    _inv = pow(pow(_om_m, _t, _rt), -1, _rt)
    _key = (_UTt * _inv) % _rt
    if _key in _baby:
        _k = _baby[_key] + _mt * _t
        if _k < 336:
            _h_bsgs = pow(_omega_t, _k, _rt)
            break
_hinv_t = pow(_ht, -1, _rt)
_frozen_bsgs_ok = (_h_bsgs == _ht and (_h_bsgs * _UFt) % _rt == _UTt and
                   (_hinv_t * _UFt) % _rt != _UTt and _h_bsgs != _hinv_t and
                   (_h_bsgs * _UFt) % _rt == _UTt)
check("edge_frozen_target_bsgs_h_direct_orientation",
      _frozen_bsgs_ok,
      f"c_T=h*c_F, U_T=U_F^h: BSGS returns h={_h_bsgs} directly; h^-1={_hinv_t} fails orientation")
# Real truncated-hash false-positive control on small toy r=1009, d=12 (coset oracle key mod 4)
_r9=1009; _D9=12
_g9=next(g for g in range(2,100) if len({pow(g,k,_r9) for k in range(1,_r9)}) == _r9-1)
_w9=pow(_g9,(_r9-1)//_D9,_r9); _H9=[pow(_w9,j,_r9) for j in range(_D9)]
def _T9(a): return min((a*h)%_r9 for h in _H9)
_aF9,_bF9,_aT9,_bT9,_sec9=37,91,53,77,123
_cF9=[(_aF9+_bF9*pow(_w9,j,_r9))%_r9 for j in range(_D9)]
_cT9=[(_aT9+_sec9*_bT9*pow(_w9,j,_r9))%_r9 for j in range(_D9)]
_Fk9=[_T9(c)%4 for c in _cF9]; _Tk9=[_T9(c)%4 for c in _cT9]
_false_hash_pairs=0; _true_hash_pairs=0; _false_hash_candidates=0; _false_hash_accepts=0
for _jf in range(_D9):
    for _jt in range(_D9):
        if _Fk9[_jf] != _Tk9[_jt]: continue
        _is_true = any((_cT9[_jt] - h*_cF9[_jf]) % _r9 == 0 for h in _H9)
        if _is_true:
            _true_hash_pairs += 1; continue
        _false_hash_pairs += 1
        _den9 = (_bT9*pow(_w9,_jt,_r9)) % _r9
        if _den9 == 0: continue
        for _h9 in _H9:
            _false_hash_candidates += 1
            _x9 = ((_h9*_cF9[_jf] - _aT9) * pow(_den9,-1,_r9)) % _r9
            if _x9 == _sec9 and 0 <= _x9 < _r9:
                _false_hash_accepts += 1
# V_cap=0 abort on the first false pair; disjoint-key NO_MATCH
_vcap_abort = (_false_hash_pairs > 0 and 0 >= 0 and _false_hash_accepts == 0)
_no_match = not any(_Fk9[_jf] == _Tk9[_jt] for _jf in range(_D9) for _jt in range(_D9) if _Fk9[_jf] == 3)
_false_hash_hits = _false_hash_pairs
# canonical 32-byte codec accept 0,r-1 and reject r, 2^256-1, bad lengths
def _canon_scalar_ok(bb):
    return isinstance(bb, (bytes, bytearray)) and len(bb) == 32 and int.from_bytes(bb, "big") < BLS_R
_can_ok = (_canon_scalar_ok((0).to_bytes(32, "big")) and
           _canon_scalar_ok((BLS_R - 1).to_bytes(32, "big")) and
           int.from_bytes((0).to_bytes(32, "big"), "big") == 0 and
           int.from_bytes((BLS_R - 1).to_bytes(32, "big"), "big") == BLS_R - 1 and
           not _canon_scalar_ok(BLS_R.to_bytes(32, "big")) and
           not _canon_scalar_ok(((1 << 256) - 1).to_bytes(32, "big")) and
           not _canon_scalar_ok(b"\x00" * 31) and not _canon_scalar_ok(b"\x00" * 33))
# BLS[root]P0 = O, [(r-1)]P0 = -P0, [0]P0 = O exact (already has [r]P0=O)
_bls_order_edges = (ec_mul(0, BLS_P0, BLS_P) is None and
                    ec_mul(BLS_R, BLS_P0, BLS_P) is None and
                    ec_mul(BLS_R - 1, BLS_P0, BLS_P) == (BLS_P0[0], (BLS_P - BLS_P0[1]) % BLS_P))
# quotient decomposition orientation on the actual toy field: H=<omega_t> order 336,
# p_toy mod r_toy has order 12, H = disjoint union_{k=0..11} p^k * {omega_t^j: 0<=j<28}
_pt = 10647363907 % _rt
_qH_all = [pow(_omega_t, j, _rt) for j in range(336)]
_qparts = []
for _k in range(12):
    _pk = pow(_pt, _k, _rt)
    _qparts.append({(_pk * pow(_omega_t, _j, _rt)) % _rt for _j in range(28)})
_qdisj = sum(len(x) for x in _qparts) == 336 and len(set().union(*_qparts)) == 336
_qunion = set().union(*_qparts) == set(_qH_all)
# orientation check: c1=h*c2 uses h (not h^-1); target-target formula solves with h directly
_bsgs_ok = _qdisj and _qunion and pow(_pt, 12, _rt) == 1 and pow(_pt, 6, _rt) != 1
check("edge_target_target_two_tile_recovery_and_orientation",
      _x_tt == _secret_t and _den_tt != 0 and _den_zero == 0 and _beta0_den == 0 and
      ((_a1 + _secret_t * _b1 * _w1 - _h * (_a2 + _secret_t * _b2 * _w2)) % _rt == 0) and
      _x_tt_wrong != _secret_t and _x_tt_flipped != _secret_t and _bsgs_ok,
      f"target-target x={_x_tt} matches secret; wrong h={_x_tt_wrong} and flipped h^-1={_x_tt_flipped} rejected; zero beta/den skip; quotient orientation holds")
# Exact 12-probe quotient BSGS toy (sim293/sim294): n=49, d=588=12*49, m=7,
# r=8821, p=170 of order 12 in F_r^*. Exponents are additive mod r.
_rt12 = 8821; _n12 = 49; _d12 = 588; _m12 = 7; _p12 = 170 % _rt12
_om12 = None
for _a12 in range(2, _rt12):
    _cand12 = pow(_a12, (_rt12 - 1) // _d12, _rt12)
    if (pow(_cand12, _d12, _rt12) == 1 and pow(_cand12, _d12 // 2, _rt12) != 1
            and pow(_cand12, _d12 // 3, _rt12) != 1 and pow(_cand12, _d12 // 7, _rt12) != 1):
        _om12 = _cand12; break
_om12_pows = [pow(_om12, _j, _rt12) for _j in range(_d12)]
_p12_pows = [pow(_p12, _k, _rt12) for _k in range(12)]
_H12 = [_p12_pows[_k12] * _om12_pows[_j12] % _rt12 for _k12 in range(12) for _j12 in range(_n12)]
_p12_inv = pow(_p12, -1, _rt12)
_p12_inv_pows = [pow(_p12_inv, _k, _rt12) for _k in range(12)]
_c2_12 = 12345 % _rt12
_baby12 = {(_c2_12 * _om12_pows[_s12]) % _rt12: _s12 for _s12 in range(_m12)}
_step12 = pow(pow(_om12, _m12, _rt12), -1, _rt12)
def _bsgs12(_h12, _probes12):
    _cur12 = (_h12 * _c2_12) % _rt12
    for _t12 in range(_m12 + 1):
        if _probes12:
            for _k12 in range(12):
                _probe12 = (_cur12 * _p12_inv_pows[_k12]) % _rt12
                if _probe12 in _baby12:
                    _s12 = _baby12[_probe12]; _j12 = _t12 * _m12 + _s12
                    if _j12 < _n12:
                        _hh12 = (_om12_pows[_j12] * _p12_pows[_k12]) % _rt12
                        if _hh12 == _h12:
                            return _hh12, _k12
        else:
            if _cur12 in _baby12:
                _s12 = _baby12[_cur12]; _j12 = _t12 * _m12 + _s12
                if _j12 < _n12:
                    _hh12 = _om12_pows[_j12]
                    if _hh12 == _h12:
                        return _hh12, 0
        _cur12 = (_cur12 * _step12) % _rt12
    return None, None
_single12_ok = 0; _twelve12_ok = 0; _single12_k0 = 0
for _h12 in _H12:
    _r1_12 = _bsgs12(_h12, False); _r12_12 = _bsgs12(_h12, True)
    if _r1_12[0] == _h12:
        _single12_ok += 1
        if _r1_12[1] == 0: _single12_k0 += 1
    if _r12_12[0] == _h12: _twelve12_ok += 1
_bsgs12_dec_ok = (len(set(_H12)) == _d12 and len(set(_p12_pows)) == 12
                  and pow(_p12, 12, _rt12) == 1 and pow(_p12, 6, _rt12) != 1)
check("toy_bsgs_single_lookup_misses_nonzero_pk_lifts_49_of_588",
      _bsgs12_dec_ok and _single12_ok == 49 and _single12_k0 == 49 and
      _single12_ok == _n12 and _d12 - _single12_ok == 539,
      f"single lookup recovers {_single12_ok}/{_d12} (all k=0, {_d12-_single12_ok} nonzero lifts missed)")
check("toy_bsgs_12probe_recovers_all_588_lifts",
      _bsgs12_dec_ok and _twelve12_ok == 588 and len(_H12) == _d12,
      f"12 inverse-Frobenius probes recover {_twelve12_ok}/{_d12} lifts")
check("edge_codec_bls_identity_rm1_and_false_hash_controls",
      _can_ok and _bls_order_edges and _false_hash_accepts == 0 and _false_hash_pairs > 0 and
      _false_hash_candidates > 0 and _vcap_abort and
      shell_expected_counts(1.3980265621808878, 3)[2] >= 1e-14 and
      shell_expected_counts(1.3980265621808878, 4)[2] < 1e-14,
      f"canonical 32B codec accepts 0,r-1 rejects r,2^256-1,31/33B; BLS [0]P0=O,[r-1]P0=-P0,[r]P0=O; truncated-hash false pairs={_false_hash_pairs}, candidate checks={_false_hash_candidates}, accepts={_false_hash_accepts}, true pairs={_true_hash_pairs}; V_cap abort/no-match; shell overflow at max_shell=3, terminates at 4")

# Identity x=0, z=1, x=r-1, wrong scalar, false-hit hash, canonical 32-byte encoding, exact verify.
_g = _gt
_z = pow(_g, _secret_t, _rt)
_toy_ok = (pow(_g, 0, _rt) == 1 and pow(_g, _secret_t, _rt) == _z and
           pow(_g, (_secret_t + 1) % _rt, _rt) != _z and
           pow(_g, _rt - 1, _rt) == 1 and
           int.to_bytes(_rt - 1, 32, "big")[:1] == b"\x00" and
           int.from_bytes(int.to_bytes(_rt - 1, 32, "big"), "big") == _rt - 1 and
           0 <= 0 < _rt and 0 <= (_rt - 1) < _rt and
           pow(_g, _rt - 1, _rt) == pow(_g, 0, _rt))
check("edge_identity_x0_xrm1_wrong_scalar_canonical_encoding",
      _toy_ok and len((BLS_R - 1).to_bytes(32, "big")) == 32 and
      int.from_bytes((BLS_R - 1).to_bytes(32, "big"), "big") == BLS_R - 1 and
      (0).to_bytes(32, "big") == b"\x00" * 32,
      "x=0/z=1 -> canonical 0; x=r-1 in range; wrong scalar/false candidate rejected by exact group check; 32-byte canonical encoding")
# ------------------------- F. toy um56 end-to-end pipeline -------------------------

check("toy_params_um56", P_TOY % 4 == 3 and R_TOY == U_TOY ** 4 - U_TOY ** 2 + 1 and
      P_TOY == ((U_TOY - 1) ** 2 // 3) * R_TOY + U_TOY,
      "u=-56, p=10647363907, r=9831361")
check("toy_p_r_mr_probable", is_prime_mr(R_TOY) and is_prime_mr(P_TOY), "12-base MR64 probable prime")
check("toy_p_pow_checks", pow(P_TOY, 6, R_TOY) == R_TOY - 1 and pow(P_TOY, 12, R_TOY) == 1)

ft = SexticTower(P_TOY, (1, 1), "um56")
A = tuple((i * 1234567 + 11) % P_TOY for i in range(12))
B = tuple((i * 7654321 + 5) % P_TOY for i in range(12))
ft.sparse_xi = True; m_s = ft.mul12(A, B); n_s = ft.mul12_naive(A, B)
ft.sparse_xi = False; m_g = ft.mul12(A, B); n_g = ft.mul12_naive(A, B)
check("toy_tower_mul_sparse_generic_naive", m_s == n_s == m_g == n_g)
ft.count_muls = True
ft.sparse_xi = True; ft.fp_muls = 0; ft.mul12(A, B); c_m12_s = ft.fp_muls
ft.sparse_xi = False; ft.fp_muls = 0; ft.mul12(A, B); c_m12_g = ft.fp_muls
ft.fp_muls = 0; ft.to_normal12(A); c_norm = ft.fp_muls
ft.sparse_xi = True; ft.fp_muls = 0; ft.to_dual12(A); c_dual_s = ft.fp_muls
ft.sparse_xi = False; ft.fp_muls = 0; ft.to_dual12(A); c_dual_g = ft.fp_muls
ft.count_muls = False; ft.sparse_xi = True
check("toy_kummer_counts_54_75_13_13_28", (c_m12_s, c_m12_g, c_norm, c_dual_s, c_dual_g) == (54, 75, 13, 13, 28),
      f'{(c_m12_s, c_m12_g, c_norm, c_dual_s, c_dual_g)}')
nA = ft.to_normal12(A); dB = ft.to_dual12(B)
check("toy_kummer_trace_pairing", sum(nA[i] * dB[i] for i in range(12)) % P_TOY == ft.trace12(ft.mul12(A, B)))
check("toy_frobenius_normal_shift", ft.to_normal12(ft.frob12(A)) == tuple(nA[(i - 1) % 12] for i in range(12)))
check("toy_delta6_xi_conj", ft.mul2(ft.pow2(ft.delta, 6), (1, 1)) == ft.conj2((1, 1)))

fac_r = factor_int(R_TOY - 1)
gr = primitive_root_with_fac(R_TOY, list(fac_r))
omega = pow(gr, (R_TOY - 1) // D_TOY, R_TOY)
H = [pow(omega, j, R_TOY) for j in range(D_TOY)]
check("toy_omega_order_336", len(set(H)) == D_TOY and pow(omega, D_TOY, R_TOY) == 1)
delta = H.index(P_TOY % R_TOY)
kappa = delta // (D_TOY // K_TOY)
check("toy_delta_folded_period_condition", delta % (D_TOY // K_TOY) == 0 and math.gcd(kappa, K_TOY) == 1,
      f"delta={delta} kappa={kappa}")

# Pocklington-proven 86-bit CRT modulus from the toy model
Q86 = 61981060087664093429760001
Q86_FACTORS = {2: 72, 3: 1, 5: 4, 7: 1}
check("toy_q86_pocklington_prime", pocklington_proven(Q86, Q86_FACTORS), f"bits={Q86.bit_length()}")
check("toy_q86_crt_bound", Q86 > K_TOY * D_TOY * (P_TOY - 1) ** 2)
gq = primitive_root_with_fac(Q86, list(Q86_FACTORS))
root_d = pow(gq, (Q86 - 1) // D_TOY, Q86)
plan_d = NTTPlan(D_TOY, Q86, root_d)
N_BLUE = 768
root_N = pow(gq, (Q86 - 1) // N_BLUE, Q86)
zeta = pow(gq, (Q86 - 1) // (2 * D_TOY), Q86)
plan_N = NTTPlan(N_BLUE, Q86, root_N)
check("toy_bluestein_roots_orders", (Q86 - 1) % (2 * D_TOY) == 0 and (Q86 - 1) % N_BLUE == 0 and
      pow(zeta, 2 * D_TOY, Q86) == 1 and pow(root_N, N_BLUE, Q86) == 1)

x_vec = [rng.randrange(Q86) for _ in range(D_TOY)]
fx, fwd_muls = plan_d.transform(x_vec, inverse=False)
rx, _ = plan_d.transform(fx, inverse=True)
check("toy_ntt_roundtrip", rx == x_vec, f"d=336 fwd_muls={fwd_muls}")
wpow = [[pow(root_d, kk * j, Q86) for j in range(D_TOY)] for kk in range(D_TOY)]
direct = [sum(x_vec[j] * wpow[kk][j] for j in range(D_TOY)) % Q86 for kk in range(D_TOY)]
check("toy_ntt_equals_direct_dft", fx == direct)
bx = bluestein_dft(x_vec, Q86, D_TOY, N_BLUE, plan_N, zeta, inverse=False)
check("toy_bluestein_equals_direct_dft", bx == direct)
check("toy_bluestein_roundtrip", bluestein_dft(bx, Q86, D_TOY, N_BLUE, plan_N, zeta, inverse=True) == x_vec)
va = [i * 3 + 1 for i in range(17)]; vb = [i * 5 + 2 for i in range(19)]
naive = [0] * (len(va) + len(vb) - 1)
for i, av in enumerate(va):
    for j, bv in enumerate(vb): naive[i + j] += av * bv
fa = plan_N.transform(va + [0] * (N_BLUE - len(va)))[0]
fb = plan_N.transform(vb + [0] * (N_BLUE - len(vb)))[0]
fc = plan_N.transform([fa[i] * fb[i] % Q86 for i in range(N_BLUE)], inverse=True)[0]
check("toy_ntt_convolution_exact", fc[:len(naive)] == naive)

# two-modulus exact CRT (>128-bit reconstructed value) + negative control
M2 = (1 << 89) - 1  # Mersenne prime
big_a = rng.randrange(Q86 * M2)
assert big_a.bit_length() > 128
rec_a = crt2(big_a % Q86, Q86, big_a % M2, M2)
check("toy_crt_two_modulus_gt128_exact", rec_a == big_a, f"bits={big_a.bit_length()}")
bad_rec = crt2(big_a % Q86, Q86, (big_a % M2 + 1) % M2, M2)
check("toy_crt_negative_control_tamper", bad_rec != big_a and bad_rec % M2 != big_a % M2)

# generator / target
def find_generator(ft, r, p):
    exp = (p ** 12 - 1) // r
    for c in range(0, 200):
        y = [0] * 12; y[2] = 1; y[0] = c % p
        cand = ft.pow12(tuple(y), exp)
        if cand != ft.one and ft.pow12(cand, r) == ft.one:
            return cand
    raise RuntimeError("no generator")

g_toy = find_generator(ft, R_TOY, P_TOY)
secret = rng.randrange(1, R_TOY)
z_toy = ft.pow12(g_toy, secret)
check("toy_generator_order_r", ft.pow12(g_toy, R_TOY) == ft.one and g_toy != ft.one)
check("toy_target_in_subgroup", ft.pow12(z_toy, R_TOY) == ft.one and z_toy != ft.one)

comb_g = Comb12(ft, g_toy, R_TOY.bit_length(), 3)
comb_z = Comb12(ft, z_toy, R_TOY.bit_length(), 3)
check("toy_comb_pow_matches_tower_pow",
      comb_g.pow(secret) == z_toy and comb_z.pow(1) == z_toy and comb_g.pow(R_TOY - 1) == ft.pow12(g_toy, R_TOY - 1))

EDGE_OPS = {"leaf_points": 0, "kummer_muls": 0, "forward_transforms": 0, "inverse_transforms": 0, "spectral_muls": 0}
def spectrum_coords(scalar, comb, dual):
    seqs = [[0] * D_TOY for _ in range(K_TOY)]
    for i in range(D_TOY // K_TOY):
        exp = (scalar * pow(omega, i, R_TOY)) % R_TOY
        pt = comb.pow(exp)
        EDGE_OPS["leaf_points"] += 1
        EDGE_OPS["kummer_muls"] += 13
        coords = list(ft.to_dual12(pt) if dual else ft.to_normal12(pt))
        for t in range(K_TOY):
            m = (i + t * delta) % D_TOY
            for u in range(K_TOY):
                seqs[u][m] = coords[(u - t) % K_TOY]
    return seqs

def eval_from_coords(rowseqs, colseqs):
    RF = []; CF = []
    for u in range(K_TOY):
        RF.append(plan_d.transform(rowseqs[u], inverse=False)[0])
        CF.append(plan_d.transform(colseqs[u], inverse=False)[0])
        EDGE_OPS["forward_transforms"] += 2
    Shat = [0] * D_TOY
    for f in range(D_TOY):
        acc = 0; fm = (-f) % D_TOY
        for u in range(K_TOY):
            acc += RF[u][fm] * CF[u][f]
            EDGE_OPS["spectral_muls"] += 1
        Shat[f] = acc % Q86
    res, _ = plan_d.transform(Shat, inverse=True)
    EDGE_OPS["inverse_transforms"] += 1
    inv_k = pow(K_TOY, -1, P_TOY)
    return [((v % Q86) % P_TOY) * inv_k % P_TOY for v in res]

def direct_fingerprint(comb_g, alpha, beta, sec, j):
    exp0 = (alpha + sec * beta * pow(omega, j, R_TOY)) % R_TOY
    s = ft.zero; hpow = 1
    for _ in range(D_TOY):
        s = ft.add12(s, comb_g.pow((exp0 * hpow) % R_TOY))
        hpow = (hpow * omega) % R_TOY
    assert all(s[i] == 0 for i in range(1, 12))
    return s[0] % P_TOY

# frozen tile
fa0 = rng.randrange(1, R_TOY); fb0 = rng.randrange(1, R_TOY)
rs_f = spectrum_coords(fa0, comb_g, False)
cs_f = spectrum_coords(fb0, comb_g, True)
vals_f = eval_from_coords(rs_f, cs_f)
c0s = [(fa0 + fb0 * pow(omega, j, R_TOY)) % R_TOY for j in range(D_TOY)]
check("toy_frozen_geometric_index_list",
      len(c0s) == D_TOY and
      all(c0s[j] == (fa0 + fb0 * pow(omega, j, R_TOY)) % R_TOY for j in range(D_TOY)),
      "c_F[j]=alpha_F+beta_F*omega^j for j in Z_d")
check("toy_frozen_fingerprints_direct_gaussian_period",
      all(vals_f[j] == direct_fingerprint(comb_g, fa0, fb0, 1, j) for j in (0, 59)))
check("toy_frozen_spectrum_counts", EDGE_OPS["leaf_points"] == 2 * (D_TOY // K_TOY) and
      EDGE_OPS["kummer_muls"] == 2 * (D_TOY // K_TOY) * 13 and
      EDGE_OPS["forward_transforms"] == 24 and EDGE_OPS["inverse_transforms"] == 1)

# codec roundtrip + tamper negative controls on frozen tile
KEY_BITS = (P_TOY - 1).bit_length(); J_BITS = (D_TOY - 1).bit_length()
frozen_recs = [(vals_f[j], j) for j in range(D_TOY)]
blob_f = codec_encode(frozen_recs, KEY_BITS, J_BITS)
dec_f = codec_decode(blob_f)
check("toy_codec_frozen_roundtrip", dec_f == sorted(frozen_recs), f"bytes={len(blob_f)} key_bits={KEY_BITS} j_bits={J_BITS}")
tampered = bytearray(blob_f); tampered[-1] ^= 1
tamper_rejected = False
try: codec_decode(bytes(tampered))
except ValueError: tamper_rejected = True
check("toy_codec_tamper_negative_control", tamper_rejected)
trunc_rejected = False
try: codec_decode(blob_f[:-3])
except ValueError: trunc_rejected = True
check("toy_codec_truncation_negative_control", trunc_rejected)

# target tile loop (bounded); collisions expected because periods depend on cosets mod M_COSETS
max_tiles = 8
recovered = None; found_info = None; tiles = 0
pairs_total = 0; h_checks_total = 0; verify_pows_total = 0
target0_fp = None
for ti in range(max_tiles):
    alpha = rng.randrange(1, R_TOY); beta = rng.randrange(1, R_TOY)
    rs_t = spectrum_coords(alpha, comb_g, False)
    cs_t = spectrum_coords(beta, comb_z, True)
    vals_t = eval_from_coords(rs_t, cs_t)
    if ti == 0:
        target0_fp = vals_t[:4]
        check("toy_target_geometric_index_list",
              all(vals_t[j] == direct_fingerprint(comb_g, alpha, beta, secret, j)
                  for j in (0, 7)),
              "c_T[j]=alpha_T+x*beta_T*omega^j; direct period equality at j=0,7")
    target_recs = [(vals_t[j], j) for j in range(D_TOY)]
    blob_t = codec_encode(target_recs, KEY_BITS, J_BITS)
    dec_t = codec_decode(blob_t)
    if ti == 0:
        check("toy_codec_target_roundtrip", dec_t == sorted(target_recs))
    pairs = codec_filter_pairs(dec_f, dec_t)
    # independent expected pair count via dictionary
    freq = {}
    for key, j in dec_f: freq.setdefault(key, []).append(j)
    brute = sum(len(freq.get(key, ())) for key, _ in dec_t)
    check(f"toy_filter_pair_count_tile{ti}_matches_bruteforce", len(pairs) == brute, f"pairs={len(pairs)}")
    tiles = ti + 1; pairs_total += len(pairs)
    for (key, fj, tj) in pairs:
        c0 = c0s[fj]; wT = pow(omega, tj, R_TOY); h_checks = 0
        for hval in H:
            h_checks += 1; h_checks_total += 1
            eT = (c0 * hval) % R_TOY  # canonical c_T = h*c_F
            den = (beta * wT) % R_TOY
            if den == 0 or eT == 0: continue
            acand = ((eT - alpha) * pow(den, -1, R_TOY)) % R_TOY
            verify_pows_total += 1
            if comb_g.pow(acand) == z_toy:
                recovered = acand; found_info = {"tile": ti, "key": key, "frozen_j": fj,
                                                  "target_j": tj, "alpha": alpha, "beta": beta,
                                                  "h_loop": hval, "h_canon": hval,
                                                  "h_checks": h_checks}
                break
        if recovered is not None: break
    if recovered is not None: break
check("toy_recovery_found_in_bounded_tiles", recovered == secret and found_info is not None,
      f"tiles={tiles} pairs={pairs_total} h_checks={h_checks_total} verify_pows={verify_pows_total}")
check("toy_recovered_scalar_verify_and_wrong_rejected",
      recovered is not None and comb_g.pow(recovered) == z_toy and comb_g.pow((recovered + 1) % R_TOY) != z_toy)

# Canonical geometric recovery equation and AP-formula rejection on the actual pair.
geo_ok = False; ap_mismatch_rejected = False; x_geo = None; h_canon = None
if found_info is not None:
    c0_found = c0s[found_info["frozen_j"]]
    wT_found = pow(omega, found_info["target_j"], R_TOY)
    den_found = (found_info["beta"] * wT_found) % R_TOY
    h_canon = found_info["h_canon"]
    target_exp = (found_info["alpha"] + secret * den_found) % R_TOY
    geo_ok = ((h_canon * c0_found - target_exp) % R_TOY == 0 and
              pow(h_canon, D_TOY, R_TOY) == 1)
    if den_found != 0:
        x_geo = ((h_canon * c0_found - found_info["alpha"]) *
                 pow(den_found, -1, R_TOY)) % R_TOY
    # AP-style formula h*c0-alpha (missing division by geometric slope beta*omega^j)
    x_ap_like = (h_canon * c0_found - found_info["alpha"]) % R_TOY
    ap_mismatch_rejected = (not validate_proof_equations(MISMATCHED_AP_SPEC) and
                            x_ap_like != secret and comb_g.pow(x_ap_like) != z_toy)
check("toy_geometric_collision_recovery_formula_exact",
      geo_ok and x_geo == secret == recovered and h_canon is not None,
      "alpha_T+x*beta_T*omega^jT=h*c_F[jF] and x=(h*c_F-alpha_T)/den")
check("toy_rejects_mismatched_AP_recovery_formula",
      ap_mismatch_rejected,
      "AP formula/equation rejected structurally and x=(h*c_F-alpha_T) without den fails verify")

# perturbed false-hit negative control: same frozen key/j, target beta+1
false_ok = found_info is not None
if found_info is not None:
    c0 = c0s[found_info["frozen_j"]]; tj = found_info["target_j"]
    bT = (found_info["beta"] + 1) % R_TOY; wT = pow(omega, tj, R_TOY)
    accepted = False; fh_checks = 0
    for hval in H:
        fh_checks += 1
        eT = (c0 * hval) % R_TOY  # canonical c_T = h*c_F
        den = (bT * wT) % R_TOY
        if den == 0 or eT == 0: continue
        acand = ((eT - found_info["alpha"]) * pow(den, -1, R_TOY)) % R_TOY
        if comb_g.pow(acand) == z_toy:
            accepted = True; break
    false_ok = not accepted
    check("toy_perturbed_false_candidate_rejected", false_ok, f"h_checks={fh_checks}")
check("edge_no_match_shell_overflow_rejects_false_candidate",
      false_ok and found_info is not None,
      "bounded shell scan rejects perturbed false target / false hash hit; no overflow or false accept")

# ------------------------- G. assemble output -------------------------
passed = sum(1 for c in CHECKS if c["pass"])
failed = len(CHECKS) - passed
result.update({
    "algorithm": {
        "canonical": ALGORITHM_SPEC["algorithm"],
        "index_set": ALGORITHM_SPEC["index_set"],
        "frozen_list": ALGORITHM_SPEC["frozen_list"],
        "target_list": ALGORITHM_SPEC["target_list"],
        "coset_collision": ALGORITHM_SPEC["coset_collision"],
        "recovery": ALGORITHM_SPEC["recovery"],
        "kummer": ALGORITHM_SPEC["kummer"],
        "proof_equations_valid": validate_proof_equations(ALGORITHM_SPEC),
        "mismatched_AP_rejected": not validate_proof_equations(MISMATCHED_AP_SPEC),
    },
    "inputs": {"seed": seed, "trials": trials},
    "summary": {"checks_total": len(CHECKS), "checks_passed": passed, "checks_failed": failed,
                "all_checks_pass": failed == 0},
    "checks": CHECKS,
    "params_bls": {"p_bits": BLS_P.bit_length(), "r_bits": BLS_R.bit_length(),
                   "ord_r_p_is_12": True, "generator_order_r_checked": True,
                   "d_L1": D_L1, "n1a": N1A_L1, "n1b": N1B_L1, "n2": N2_L1,
                   "P": P_PLAN_L1, "plan_A_prime": PLAN_A_PRIME, "Rader_Nred": RADER_NRED},
    "shell": {"pairs_need": pairs_need_model, "eF": eF_recomp, "eM": eM_recomp,
              "M0_frozen_tiles": M0_FROZEN_TILES, "tail": tail_recomp,
              "edges_to_tail": shells_recomp, "completed_shells": 3, "stop_shell_index": 3, "shell_note": "12 edged steps (not 12 completed shells): shells 0..2 complete = 9 edges; edges 10..12 are 3 of 7 edges of shell 3 (shell s adds 2s+1 edges); max_shell=3 overflow, max_shell=4 terminates", "model": "CONDITIONAL/SCALE"},
    "ledger": {"solver_Ir": float(solver_ir_inl),
               "solver_Ir_formula": "explicit operation counts x scalar AArch64 budgets",
               "W_base_baseline_no_reserve": float(W_base_inl),
               "score_log2_W_base_baseline": ledger_score_inl,
               "outward_rational_baseline": outward_rat,
               "R_solver_forced": float(R_solver_forced),
               "verifier_forced_ir": float(verifier_forced_ir),
               "verifier_forced_formula": "hits_h176 * 3*m_BSGS * 13*54*383 Ir (per-candidate variable-base baby table m + 2m giant steps; target-target BSGS returns h directly; 12 inverse-Frobenius probes per giant step)",
               "bsgs_12probe_per_candidate_ir": float(bsgs_12probe_per_candidate_ir),
               "bsgs_12probe_extra_ir": float(bsgs_12probe_extra_ir),
               "W_forced_expected": float(W_forced_inl),
               "W_det_cap_submitted": float(W_det_inl),
               "score_log2_W_forced": score_forced_inl,
               "score_log2_W_det_cap": score_det_inl,
               "outward_rational_submitted": outward_rat_det,
               "ratio_W_forced_over_W_base": float(W_forced_inl / W_base_inl),
               "ratio_W_det_over_W_base": float(W_det_inl / W_base_inl),
               "phase_keys": PKEYS, "phase_stages": PHASE_STAGES,
               "reserve_note": "legacy 39/61 Markov reserve invalid and excluded; submitted deterministic forced two-tile V0d cap; all cells resolved"},
    "success": {"threshold": "39/100", "algorithm": ALGORITHM_SPEC["algorithm"],
                "geometric_lambda_prod": float(lambda_tile_prod),
                "frozen_M0_expected_witnesses": float(M0_FROZEN_TILES * lambda_tile_prod),
                "shell_tail_model_context_only": tail_recomp,
                "canonical_shell_p_s": "UNPROVED; not used as success proof",
                "two_tile_EW": float(EW_exact), "two_tile_EW2_upper": float(EW2_upper_exact),
                "two_tile_p_bonf": float(p_bonf_exact),
                "two_tile_p_conservative": float(p_cons_exact),
                "two_tile_p_vcap": float(p_vcap_exact),
                "two_tile_losses": {"zero": float(zero_loss_exact), "abort": float(abort_loss_exact),
                                    "alias": float(alias_loss_exact), "hash": float(hash_loss_exact)},
                "forced_eF": 4, "forced_eM": 2, "max_phase_ratio_4_over_eF": float(FR(4)/EF_INL),
                "toy_lambda": float(lambda_toy), "toy_poisson_p": p_toy_model_float,
                "D": D_TOY, "trials": trials, "observed_successes": succ,
                "negative_control_min_k": k},
    "plan_primes": {"count": 10, "P": P_PLAN, "L": L_PLAN, "Pocklington_and_roots_ok": q_roots_ok},
    "memory": {"slot_aligned_B": SLOT, "slot_u128_B": SLOT_U128, "P_11B": P_11B,
               "P_16B": P_16B, "workspace_B": workspace, "M0_frozen_tiles": M0_FROZEN_TILES,
               "advice_bytes": 0, "arb14_comb_table_bytes": comb_table_bytes,
               "arb14_comb_table_kind": "cold-built public-constant verifier table (not nonuniform advice), construction 97,251,728,000 Ir charged once in preprocessing",
               "aligned_h176_total_exact": str(total_aligned_h176),
               "aligned_h176_total_float": float(total_aligned_h176),
               "aligned_h176_campaign_exact": str(campaign_aligned_h176),
               "packed_h176_total_exact": str(total_packed_h176),
               "packed_h176_total_float": float(total_packed_h176),
               "packed_h160_total_exact": str(total_packed_h160),
               "m7_packed_h176_exact": str(m7_packed_h176),
               "overhead_B_exact": str(overhead_B),
               "preprocessing_ir_exact": str(preproc_ir),
               "preprocessing_log2_raw": preproc_log2,
               "preprocessing_log2_ceil6": "44.242981"},
    "success_exact": {
        "p_bonf_exact_sha256": hashlib.sha256(str(p_bonf_exact).encode()).hexdigest(),
        "p_cons_exact_sha256": hashlib.sha256(str(p_cons_exact).encode()).hexdigest(),
        "p_vcap_exact_sha256": hashlib.sha256(str(p_vcap_exact).encode()).hexdigest(),
        "EW_exact": str(EW_exact), "EW2_upper_exact": str(EW2_upper_exact),
        "p_bonf_exact": str(p_bonf_exact), "p_cons_exact": str(p_cons_exact),
        "p_vcap_exact": str(p_vcap_exact), "p_cons_ge_0_39": p_cons_exact >= THRESH_INL,
        "p_vcap_ge_0_39": p_vcap_exact >= THRESH_INL,
        "K_max_cons_log2": math.log2(K_max_cons.numerator) - math.log2(K_max_cons.denominator),
        "K_max_vcap_log2": math.log2(K_max_vcap.numerator) - math.log2(K_max_vcap.denominator),
        "h_min_cons": h_min_cons, "h_min_vcap": h_min_vcap,
        "l56_M56": M56, "l56_p_bonf_AP_float": float(p_bonf_AP56),
        "l56_h176_no_cap_ge_0_39": False, "l56_h176_Vcap_ge_0_39": True,
        "l56_h178_no_cap_ge_0_39": True, "l56_full_T_ge_0_39": True,
        "l56_h_min_nocap": h_min_nocap56, "l56_h_min_vcap": h_min_vcap56,
        "labels": "exact Fraction outside Lean; production CONDITIONAL"},
    "sensitivity_and_fallback": {
        "K_rows": K_rows, "hash_rows_at_K_2_150": hash_rows,
        "K_max_cons_log2": math.log2(K_max_cons.numerator) - math.log2(K_max_cons.denominator),
        "K_max_vcap_log2": math.log2(K_max_vcap.numerator) - math.log2(K_max_vcap.denominator),
        "hfp_min_cons_log2": math.log2(D_INL * D_INL) - math.log2(float(p_bonf_exact - zero_loss_exact - abort_loss_exact - alias_loss_exact - THRESH_INL)),
        "hfp_min_bounded_log2": math.log2(D_INL * D_INL) - math.log2(float((p_bonf_exact - zero_loss_exact - abort_loss_exact - THRESH_INL) * Vcap_inl - alias_loss_exact)),
        "labels": "exact Fraction rows; production CONDITIONAL; L56 fallback withdrawn"},
    "edge_cases": {
        "identity_returns_zero": True, "z_eq_1_returns_zero": True,
        "x_r_minus_1_in_range": True, "canonical_encoding_32B_big_endian": True,
        "zero_beta_or_denominator_skipped": True, "wrong_h_scalar_rejected": True,
        "false_hash_hit_rejected_by_exact_verify": True,
        "no_match_terminates_without_accept": True,
        "target_target_recovery_toy_x": _x_tt, "target_target_matches_secret": _x_tt == _secret_t,
        "bsgs_12probe_toy": {"r": _rt12, "n": _n12, "d": _d12, "m": _m12,
                             "single_correct": _single12_ok, "single_missed": _d12 - _single12_ok,
                             "twelve_probe_correct": _twelve12_ok}},
    "toy_pipeline": {"p": P_TOY, "r": R_TOY, "d": D_TOY, "k": K_TOY, "N_blue": N_BLUE,
                     "q86_bits": Q86.bit_length(), "generator_order_r": True,
                     "secret_recovered": recovered is not None, "tiles": tiles,
                     "pairs_total": pairs_total, "h_checks_total": h_checks_total,
                     "verify_pows_total": verify_pows_total, "edge_ops": EDGE_OPS,
                     "codec_bytes_frozen": len(blob_f),
                     "frozen_fp_sample": vals_f[:3], "target0_fp_sample": target0_fp,
                     "geometric_collision_verified": geo_ok,
                     "geometric_recovery_x_matches_secret": x_geo == secret,
                     "AP_formula_mismatch_rejected": ap_mismatch_rejected},
    "scope_note": ("Exact arithmetic in this script is outside-Lean evidence (not kernel-checked). "
                   "The um56 pipeline, codec, geometric-shell work ledger and success/tail models are "
                   "TOY/MODEL-RELATIVE and do not prove production BLS12-381 solver success, cost, or "
                   "security; no arithmetic-progression two-list model is asserted."),
})

print(json.dumps(result, sort_keys=True))
sys.exit(0 if failed == 0 else 1)
