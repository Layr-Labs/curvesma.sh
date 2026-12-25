"""Stage A/B checks and input handling for the BLS12-381 L1 lowmem_n1b2 evidence split.

Readable helper module for l1_experiment.py (part 2 of 3): parses the stdin
request and executes sections A (BLS12-381 parameters/curve), A2 (canonical
geometric-shift proof equations), and B (inline scalar-AArch64 work ledger).
Imports the shared pure definitions from l1_part1.py.
"""
from l1_part1 import *

# ------------------------- request / start -------------------------
raw = sys.stdin.read()
if raw.strip():
    try:
        req = json.loads(raw)
    except Exception as e:
        print(json.dumps({"error": "invalid JSON", "detail": repr(e)})); sys.exit(2)
else:
    req = {"seed": 20261234, "trials": 64}
if not isinstance(req, dict) or set(req) - {"seed", "trials"}:
    print(json.dumps({"error": "schema", "detail": "object with seed,trials only"})); sys.exit(2)
seed = req.get("seed"); trials = req.get("trials")
if (isinstance(seed, bool) or not isinstance(seed, int) or not (0 <= seed <= 4294967295) or
        isinstance(trials, bool) or not isinstance(trials, int) or not (16 <= trials <= 256)):
    print(json.dumps({"error": "input bounds", "detail": "seed 0..2^32-1, trials 16..256"})); sys.exit(2)

rng = random.Random(seed)
result = {"version": 1, "scope": "TOY/MODEL-RELATIVE self-contained checks; not a production solver or production success proof"}

# ------------------------- A. BLS12-381 params/curve -------------------------
check("bls_p_formula", ((BLS_X - 1) ** 2 // 3) * BLS_R + BLS_X == BLS_P,
      "p = ((u-1)^2/3)r + u, u=-0xd201000000010000")
check("bls_r_formula", BLS_X ** 4 - BLS_X ** 2 + 1 == BLS_R, "r = u^4-u^2+1")
check("bls_bitlengths", BLS_P.bit_length() == 381 and BLS_R.bit_length() == 255)
check("bls_p_mod4", BLS_P % 4 == 3)
check("bls_p_mr_probable", is_prime_mr(BLS_P, SMALL_PRIMES + (41, 43, 47, 53)),
      "16-base Miller-Rabin probable prime (not a primality proof here)")
check("bls_r_mr_probable", is_prime_mr(BLS_R, SMALL_PRIMES + (41, 43, 47, 53)),
      "16-base Miller-Rabin probable prime (not a primality proof here)")
check("bls_ord_r_p_is_12", pow(BLS_P, 12, BLS_R) == 1 and pow(BLS_P, 6, BLS_R) != 1 and pow(BLS_P, 4, BLS_R) != 1)
x0, y0 = BLS_P0
check("bls_generator_on_curve", (y0 * y0 - (x0 * x0 * x0 + 4)) % BLS_P == 0)
check("bls_generator_order_r", ec_mul(BLS_R, BLS_P0, BLS_P) is None)
hprod = BLS_H1 * BLS_R
check("bls_cofactor_hasse_bracket", BLS_P + 1 - 2 * math.isqrt(BLS_P) <= hprod <= BLS_P + 1 + 2 * math.isqrt(BLS_P),
      "necessary cofactor*r Hasse interval check only; full curve order not proved here")

# ------------ A2. canonical geometric-shift/shell proof equations ------------
check("proof_equations_validate_geometric_shift",
      validate_proof_equations(ALGORITHM_SPEC),
      "canonical frozen/target geometric lists, coset collision, recovery, Kummer, shell")
check("proof_equations_reject_mismatched_AP_formula",
      not validate_proof_equations(MISMATCHED_AP_SPEC) and
      validate_proof_equations(dict(ALGORITHM_SPEC, recovery=MISMATCHED_AP_SPEC["recovery"])) is False,
      "arithmetic-progression two-list recovery/list model is rejected as mismatched")
check("plan_lowmem_split_exact",
      D_L1 == 12 * N1A_L1 * N1B_L1 * N2_L1 ==
      2**21 * 3 * 11 * 10177 * 906349 * 52437899 and
      N1A_L1 == 2**18 * 11 * PLAN_A_PRIME and N2_L1 == 10177 * 906349 and
      PLAN_A_M == 2**18 * 11 and RADER_NRED == 2**27 and
      P_PLAN_L1 == 2**31 * 3**2 == 19327352832 and P_PLAN_L1 >= 2 * N2_L1 - 1,
      f"d_L1={D_L1} n1a={N1A_L1} n1b={N1B_L1} n2={N2_L1} P={P_PLAN_L1}")
lambda_tile_prod = Fraction(D_L1**3, BLS_R)
pairs_need_exact = Fraction(BLS_R, D_L1**3)
pairs_need_model = 2.0 ** (math.log2(BLS_R) - 3.0 * math.log2(D_L1))
eF_recomp, eM_recomp, tail_recomp, shells_recomp = shell_expected_counts(pairs_need_model)
check("shell_pairs_need_and_lambda_exact",
      near(float(pairs_need_exact), PAIRS_NEED_PINNED, 1e-11) and
      near(pairs_need_model, PAIRS_NEED_PINNED, 1e-13) and
      near(float(lambda_tile_prod), 0.7152939916, 1e-9) and
      near(float(Fraction(1) / lambda_tile_prod), float(pairs_need_exact), 1e-12),
      f"d_L1^3/r={float(lambda_tile_prod):.12f} pairsNeed={pairs_need_model:.16f}")
check("shell_schedule_constants_recompute",
      near(eF_recomp, EF_PINNED, 1e-12) and near(eM_recomp, EM_PINNED, 1e-12) and
      near(tail_recomp, SHELL_TAIL_PINNED, 1e-12) and M0_FROZEN_TILES == 8 and shells_recomp == 12 and
      shell_expected_counts(pairs_need_model, 3)[2] >= 1e-14 and shell_expected_counts(pairs_need_model, 4)[2] < 1e-14,
      f"eF={eF_recomp:.16f} eM={eM_recomp:.16f} tail={tail_recomp:.6e} M0={M0_FROZEN_TILES}")

# ------------------------- B. inline scalar-AArch64 work ledger -------------------------
FR = Fraction
C_REF = FR(2000)
D_INL = FR(D_L1); N_INL = D_INL / 12
N1A_INL = FR(N1A_L1); N1B_INL = FR(N1B_L1); N2_INL = FR(N2_L1)
P_INL = FR(P_PLAN_L1); PA_INL = FR(PLAN_A_PRIME); M_INL = N1A_INL / PA_INL
NRED_INL = FR(RADER_NRED); KA_INL = D_INL / N1A_INL; KB_INL = D_INL / N1B_INL
KP_INL = D_INL / N2_INL; KPA_INL = D_INL / PA_INL; RADIX_M_CALLS = KA_INL * PA_INL
NPR_INL = FR(10); EF_INL = FR('3.7869109054173484'); EM_INL = FR('2.3782630978707258')
BUD = {
    'I_FP381_MUL': FR(383), 'I_FP381_ADD': FR(24), 'I_MUL86': FR(61),
    'I_ADD86': FR(20), 'I_SUB86': FR(20), 'I_MEM128': FR(2), 'I_LOOP_BFLY': FR(8),
    'I_LIMB_MUL': FR(383, 78), 'I_HASH_SIPHASH': FR(432), 'I_SCAN': FR(184),
    'I_PACK': FR(2800), 'I_CRT_REC': FR(5200), 'I_IO_BYTE': FR(1),
    'I_VERIFY_COMB12': FR(54) * FR(383), 'I_VERIFY_STEP_MULS': FR(13),
}
def ntt23_cost(N, n3, n2s, inv=False, twiddle_build=True):
    factors = [3] * int(n3) + [2] * int(n2s)
    N = FR(N); stages = []
    if not inv:
        L = N
        for r in factors:
            M = L / r; stages.append((r, L, M, N / L)); L = M
    else:
        curM = FR(1)
        for r in reversed(factors):
            L = curM * r; stages.append((r, L, curM, N / L)); curM = L
    mul = add = sub = mem = loop = tw_mul = tw_mem = FR(0)
    for r, L, M, blocks in stages:
        bfly = N / r; notj0 = bfly - blocks
        if r == 2:
            add += bfly; sub += bfly; mul += notj0; mem += bfly * 4; loop += bfly
            if twiddle_build:
                tw_mul += M; tw_mem += M
        else:
            add += bfly * 4; sub += bfly * 3; mul += bfly + notj0 * 2
            mem += bfly * 6; loop += bfly
            if twiddle_build:
                tw_mul += 2 * M; tw_mem += 2 * M
    if inv:
        mul += N; mem += 2 * N; loop += N
    return dict(mul=mul, add=add, sub=sub, mem=mem, loop=loop, tw_mul=tw_mul, tw_mem=tw_mem)
def ntt_cost_ir(c):
    return (c['mul'] * BUD['I_MUL86'] + (c['add'] + c['sub']) * BUD['I_ADD86']
            + c['mem'] * BUD['I_MEM128'] + c['loop'] * BUD['I_LOOP_BFLY']
            + c['tw_mul'] * BUD['I_MUL86'] + c['tw_mem'] * BUD['I_MEM128'])
def ext_mixed_cost(N, n2s, r, inv=False):
    factors = [r] + [2] * n2s; N = FR(N)
    if inv:
        factors = factors[::-1]; stages = []; curM = FR(1)
        for rr in factors:
            L = curM * rr; stages.append((rr, L, curM, N / L)); curM = L
    else:
        stages = []; L = N
        for rr in factors:
            M = L / rr; stages.append((rr, L, M, N / L)); L = M
    mul = add = sub = mem = loop = FR(0)
    for rr, L, M, blocks in stages:
        bfly = N / rr; notj0 = bfly - blocks
        if rr == 2:
            add += bfly; sub += bfly; mul += notj0; mem += bfly * 4; loop += bfly
        else:
            mul += bfly * (rr * rr); add += bfly * (rr * (rr - 1))
            mul += notj0 * 2 * (rr - 1); mem += bfly * 2 * rr; loop += bfly
    if inv:
        mul += N; mem += 2 * N; loop += N
    c = dict(mul=mul, add=add, sub=sub, mem=mem, loop=loop, tw_mul=FR(0), tw_mem=FR(0))
    return c, ntt_cost_ir(c)
# Explicit kernel budgets (scalar AArch64 Ir).
c_P_fwd = ntt23_cost(P_INL, 2, 31, False, True); c_P_inv = ntt23_cost(P_INL, 2, 31, True, True)
I_P_fwd = ntt_cost_ir(c_P_fwd); I_P_inv = ntt_cost_ir(c_P_inv)
I_P_point = P_INL * BUD['I_MUL86'] + P_INL * 4 * BUD['I_MEM128']
I_innerP = 2 * I_P_fwd + I_P_inv + I_P_point
c_R_fwd = ntt23_cost(NRED_INL, 0, 27, False, True); c_R_inv = ntt23_cost(NRED_INL, 0, 27, True, True)
I_R_fwd = ntt_cost_ir(c_R_fwd); I_R_inv = ntt_cost_ir(c_R_inv)
I_rader_prepost = 4 * PA_INL * BUD['I_MUL86'] + 2 * PA_INL * BUD['I_ADD86'] + 6 * PA_INL * BUD['I_MEM128']
I_Rader = 2 * I_R_fwd + I_R_inv + NRED_INL * BUD['I_MUL86'] + NRED_INL * 4 * BUD['I_MEM128'] + I_rader_prepost
d_mf, I_m_fwd = ext_mixed_cost(M_INL, 18, 11, False)
d_mi, I_m_inv = ext_mixed_cost(M_INL, 18, 11, True)
c_12_fwd = ntt23_cost(12, 1, 2, False, True); c_12_inv = ntt23_cost(12, 1, 2, True, True)
I_12_fwd = ntt_cost_ir(c_12_fwd); I_12_inv = ntt_cost_ir(c_12_inv)
I_direct2_fwd = BUD['I_ADD86'] + BUD['I_SUB86'] + 4 * BUD['I_MEM128'] + FR(16)
I_direct2_inv = 2 * BUD['I_MUL86'] + BUD['I_ADD86'] + BUD['I_SUB86'] + 4 * BUD['I_MEM128'] + FR(16)
I_leaf_core = (FR(3 * 54 + 20) * BUD['I_FP381_MUL'] + FR(640) * BUD['I_FP381_ADD'] + FR(1200))
I_lift_per_prime = FR(12) * (2 * FR(400) + 6 * FR(40))
I_dft12_prime = FR(88) * FR(64) + FR(56) * FR(8)
I_crt_hash_leaf = FR(10) * FR(700) + FR(16) * (BUD['I_FP381_MUL'] + BUD['I_FP381_ADD']) + FR(200)
I_leaf = I_leaf_core + NPR_INL * (I_lift_per_prime + I_dft12_prime) + I_crt_hash_leaf
phases = {}
phases['phase1_leaf'] = EF_INL * N_INL * I_leaf
phases['phase1_plan12_fwd'] = EF_INL * N_INL * NPR_INL * I_12_fwd
phases['phase1_planA_smallradix_fwd'] = EF_INL * RADIX_M_CALLS * NPR_INL * I_m_fwd
phases['phase1_planA_rader_fwd'] = EF_INL * KPA_INL * NPR_INL * I_Rader
phases['phase2_inner_P_conv'] = EM_INL * KP_INL * NPR_INL * I_innerP
phases['phase2_outer_blue_fwd'] = EM_INL * (2 * KB_INL) * NPR_INL * I_direct2_fwd
phases['phase2_outer_blue_inv'] = EM_INL * KB_INL * NPR_INL * I_direct2_inv
phases['phase34_planA_rader_inv'] = EM_INL * KPA_INL * NPR_INL * I_Rader
phases['phase34_planA_smallradix_inv'] = EM_INL * RADIX_M_CALLS * NPR_INL * I_m_inv
phases['phase34_plan12_inv'] = EM_INL * N_INL * NPR_INL * I_12_inv
phases['phase34_crt'] = EM_INL * D_INL * BUD['I_CRT_REC']
pad_inl = P_INL / N2_INL; tCRT_INL = FR(14)
phases['phase34_fold_paper'] = EM_INL * pad_inl * D_INL * tCRT_INL * 2 * BUD['I_LIMB_MUL']
phases['phase34_modfold_paper'] = EM_INL * D_INL * tCRT_INL * 2 * BUD['I_LIMB_MUL']
twist_factor = FR(str(2.0 + math.log2(12.0)))
phases['phase34_fold_twist_proxy'] = (EF_INL + EM_INL) * D_INL * twist_factor * tCRT_INL * BUD['I_LIMB_MUL']
phases['phase34_pack'] = EM_INL * D_INL * BUD['I_PACK']
phases['scan_stream'] = EM_INL * D_INL * BUD['I_SCAN']
PKEYS = list(phases.keys())
solver_ir_inl = sum(phases.values(), FR(0))
# Extra buckets (explicit, self-contained; no unshipped pins/files).
m_BSGS_INL = FR(1670173389821)
comb_build = FR(2) * FR(2114168) * FR(23000)  # sim257 canonical comb term = 97,251,728,000 Ir
bsgs_build = m_BSGS_INL * FR(23000 + 128)
bsgs_sort = FR(14) * m_BSGS_INL * FR(128)
extra_probe_ir = FR(12) * m_BSGS_INL * FR(128)  # 12 inverse-Frobenius hash probes per giant step
bsgs_12probe_per_candidate_ir = bsgs_sort + comb_build + extra_probe_ir
param_setup = FR(2**44)
preproc_ir = comb_build + bsgs_build + bsgs_sort + param_setup
hash_ir = EM_INL * D_INL * BUD['I_HASH_SIPHASH']
V_io = FR(110); F_io = FR('24.63086102824269')
avgK_frozen = FR('0.9181419330874556'); freeze_frac = FR('0.9999987077332385')
io_bytes = (EF_INL * V_io * D_INL
            + EM_INL * FR(9) * V_io * D_INL
            + EM_INL * (V_io + F_io) * D_INL
            + EM_INL * F_io * D_INL
            + EM_INL * avgK_frozen * F_io * D_INL
            + EM_INL * freeze_frac * F_io * D_INL)
io_ir = io_bytes * BUD['I_IO_BYTE']
hits_h176 = FR('0.0139110335066994')
verifier_ir = hits_h176 * (FR(2) * m_BSGS_INL) * BUD['I_VERIFY_STEP_MULS'] * BUD['I_VERIFY_COMB12']
verifier_forced_ir = hits_h176 * (FR(3) * m_BSGS_INL) * BUD['I_VERIFY_STEP_MULS'] * BUD['I_VERIFY_COMB12']  # target-target variable-base: m baby table + 2m giant
failures_ir = hits_h176 * FR('42038595.059146985') * BUD['I_VERIFY_COMB12']
output_H = FR(1024); output_R = FR(256)
buckets = {}
def add_bucket_inl(name, R_ir, H_ops=FR(0), detail=''):
    buckets[name] = dict(H=H_ops, R_ir=R_ir, W=H_ops + R_ir / C_REF, detail=detail)
POSTPROC = ('phase34_crt', 'phase34_fold_paper', 'phase34_modfold_paper', 'phase34_fold_twist_proxy')
ntt_excl = ('phase1_leaf', 'phase34_pack', 'scan_stream') + POSTPROC
ntt_ir = sum((phases[k] for k in PKEYS if k not in ntt_excl), FR(0))
codec_ir = phases['phase34_pack'] + phases['scan_stream'] + hash_ir + io_ir
add_bucket_inl('preprocessing_setup_advice', preproc_ir, detail='comb build 2*2,114,168*23,000 = 97,251,728,000 Ir + BSGS table build m*(23000+128) + 14-pass sort + 2^44 setup/pairing reserve')
add_bucket_inl('leaf_period_evaluation', phases['phase1_leaf'], detail='eF*n*I_leaf explicit W4/Kummer leaf + 10-prime lift/DFT12/CRT/hash')
add_bucket_inl('ntt_bluestein_rader', ntt_ir, detail='plan12/planA/Rader/inner-P/outer-direct2/inverse butterfly budgets')
add_bucket_inl('crt_postprocess', sum((phases[k] for k in POSTPROC), FR(0)), detail='CRT + fold/modfold/twist limb-mul budgets')
add_bucket_inl('codecs_hash_sort_io_transfers', codec_ir, detail='pack+scan+SipHash24-x2+M8 aligned IO bytes at 1 Ir/B')
add_bucket_inl('verifier_bsgs_comb_online', verifier_ir, detail='hits_h176*2*m_BSGS*13 mul12*54 Fp*383 Ir')
add_bucket_inl('failures_amplification', failures_ir, detail='hits_h176*42,038,595.059 mul12*54 Fp*383 Ir')
add_bucket_inl('output_verification', output_R, output_H, detail='H=1024 G1 ref ops (final [x]P0=T) + 256 Ir encode/decode')
W_base_inl = sum((v['W'] for v in buckets.values()), FR(0))
reserve_W_legacy = FR(39, 61) * W_base_inl
W_total_legacy = W_base_inl + reserve_W_legacy
ledger_score_inl = math.log2(float(W_base_inl))
reserve_score_legacy = math.log2(float(W_total_legacy))
outward_num = math.ceil(ledger_score_inl * 1_000_000)
outward_rat = f"{outward_num}/1000000"

# ---- forced two-tile V0d accounting (exact Fraction; sim259/sim260/sim257) ----
EF_KEYS = ('phase1_leaf','phase1_plan12_fwd','phase1_planA_rader_fwd','phase1_planA_smallradix_fwd')
TWIST_KEYS = ('phase34_fold_twist_proxy',)
forced_scale = {}
forced_phases = {}
for k, v in phases.items():
    if k in EF_KEYS: sc = FR(4) / EF_INL
    elif k in TWIST_KEYS: sc = FR(6) / (EF_INL + EM_INL)
    else: sc = FR(2) / EM_INL
    forced_scale[k] = sc
    forced_phases[k] = v * sc
R_solver_forced = sum(forced_phases.values(), FR(0))
POSTPROC_F = ('phase34_crt','phase34_fold_paper','phase34_modfold_paper','phase34_fold_twist_proxy')
ntt_excl_f = ('phase1_leaf','phase34_pack','scan_stream') + POSTPROC_F
io_eF_f = EF_INL * V_io * D_INL
io_eM_f = (EM_INL * FR(9) * V_io * D_INL + EM_INL * (V_io + F_io) * D_INL
           + EM_INL * F_io * D_INL + EM_INL * avgK_frozen * F_io * D_INL
           + EM_INL * freeze_frac * F_io * D_INL)
forced_buckets = {
    'preprocessing_setup_advice': preproc_ir,
    'leaf_period_evaluation': forced_phases['phase1_leaf'],
    'ntt_bluestein_rader': sum((forced_phases[k] for k in PKEYS if k not in ntt_excl_f), FR(0)),
    'crt_postprocess': sum((forced_phases[k] for k in POSTPROC_F), FR(0)),
    'codecs_hash_sort_io_transfers': (forced_phases['phase34_pack'] + forced_phases['scan_stream']
        + hash_ir * FR(2) / EM_INL + io_eF_f * FR(4) / EF_INL + io_eM_f * FR(2) / EM_INL),
    'verifier_bsgs_comb_online': verifier_forced_ir,
    'failures_amplification': failures_ir,
    'output_verification': output_R,
}
R_total_forced = sum(forced_buckets.values(), FR(0))
W_forced_inl = output_H + R_total_forced / C_REF
per_hit_ir = (verifier_forced_ir + failures_ir) / hits_h176
Vcap_inl = FR(2**20)
bsgs_12probe_extra_ir = (FR(Vcap_inl + 1) - hits_h176) * bsgs_12probe_per_candidate_ir
cap_extra_ir = (FR(Vcap_inl + 1) - hits_h176) * per_hit_ir + bsgs_12probe_extra_ir
R_total_det = R_total_forced + cap_extra_ir
W_det_inl = output_H + R_total_det / C_REF
score_forced_inl = math.log2(float(W_forced_inl))
score_det_inl = math.log2(float(W_det_inl))
outward_num_det = math.ceil(score_det_inl * 1_000_000)
outward_rat_det = f"{outward_num_det}/1000000"
# exact geometric two-tile success moments/losses (sim242b/sim260)
R_INL = FR(BLS_R)
N_events = D_INL ** 3
EW_exact = N_events * (R_INL - 2) ** 2 / (R_INL - 1) ** 3
EW2_upper_exact = N_events * (N_events - 1) / (R_INL - 1) ** 2
p_bonf_exact = EW_exact - EW2_upper_exact / 2
zero_loss_exact = FR(2) * D_INL / (R_INL - 1)
q_star_inl = FR((1 << 255) - (BLS_R - 1), 1 << 255)
abort_loss_exact = FR(4) * q_star_inl ** 64
K_alias_inl = 1 << 150
alias_loss_exact = FR(2) * D_INL ** 4 * FR(K_alias_inl) / R_INL ** 2
hash_loss_exact = D_INL ** 2 / FR(1 << 176)
E_false_exact = alias_loss_exact + hash_loss_exact
V_loss_exact = E_false_exact / Vcap_inl
p_cons_exact = p_bonf_exact - zero_loss_exact - abort_loss_exact - alias_loss_exact - hash_loss_exact
p_vcap_exact = p_bonf_exact - zero_loss_exact - abort_loss_exact - V_loss_exact
THRESH_INL = FR(39, 100)
W_BASE_NUM_SIM257 = 1413948212946039185593554404627878618701303009165915477355506465864428553
PHASE_STAGES = {
    "phase1_leaf": "vertex frozen/target leaf period T(c[j]) via sparse-xi Kummer chain",
    "phase1_plan12_fwd": "vertex plan12 forward DFT over 12 Frobenius channels",
    "phase1_planA_rader_fwd": "planA prime-52437899 Rader sub-DFT forward (eF)",
    "phase1_planA_smallradix_fwd": "planA radix-m smooth sub-DFT forward",
    "phase2_inner_P_conv": "edge inner length-P folded cyclic convolution (eM)",
    "phase2_outer_blue_fwd": "edge outer direct2/Bluestein forward transform (eM)",
    "phase2_outer_blue_inv": "edge outer direct2/Bluestein inverse transform (eM)",
    "phase34_crt": "edge 10-prime 86-bit CRT reconstruction",
    "phase34_fold_paper": "edge folded period fold proxy",
    "phase34_modfold_paper": "edge modular fold mod x^n2-beta proxy",
    "phase34_fold_twist_proxy": "vertex/edge twist multiplications",
    "phase34_pack": "edge IMSH/SHD1 pack",
    "phase34_plan12_inv": "edge plan12 inverse DFT",
    "phase34_planA_smallradix_inv": "planA radix-m smooth sub-DFT inverse",
    "phase34_planA_rader_inv": "planA prime Rader sub-DFT inverse (eM)",
    "scan_stream": "streaming sorted-merge filter/scan over frozen/target records",
}
# inline ledger checks.
check("inline_ledger_parameter_identities",
      D_INL == 12 * N1A_INL * N1B_INL * N2_INL and M_INL == FR(2**18 * 11) and
      KA_INL * PA_INL == D_INL / M_INL and P_INL >= 2 * N2_INL - 1 and NPR_INL == 10 and C_REF == 2000)
check("inline_ledger_budgets_exact",
      BUD['I_MUL86'] == 61 and BUD['I_FP381_MUL'] == 383 and BUD['I_ADD86'] == 20 and
      BUD['I_LIMB_MUL'] == FR(383, 78) and BUD['I_CRT_REC'] == 5200 and BUD['I_PACK'] == 2800 and
      BUD['I_SCAN'] == 184 and BUD['I_HASH_SIPHASH'] == 432 and BUD['I_IO_BYTE'] == 1)
check("inline_ledger_kernel_costs_explicit",
      I_leaf == 285578 and I_innerP == 121269475344378 and I_Rader == 671376545970 and
      I_m_fwd == 5705563611 and I_m_inv == 5916065243 and I_12_fwd == 2798 and
      I_12_inv == 3674 and I_direct2_fwd == 64 and I_direct2_inv == 186,
      f"I_leaf={I_leaf} I_innerP={I_innerP} I_Rader={I_Rader}")
check("inline_ledger_16_phases_nonnegative_partition",
      len(PKEYS) == 16 and set(PHASE_STAGES) == set(PKEYS) and all(phases[k] >= 0 for k in PKEYS) and
      sum((phases[k] for k in PKEYS), FR(0)) == solver_ir_inl,
      "exact Fraction sum of 16 disjoint scalar-budget phase entries")
check("inline_ledger_solver_ir_explicit",
      near(float(solver_ir_inl), 4.547586283301029e31, 1e-12),
      f"solver_ir={float(solver_ir_inl):.12e} Ir from operation counts x budgets (no global core_h conversion)")
check("inline_ledger_phase_shares_partition",
      sum((v / solver_ir_inl for v in phases.values()), FR(0)) == 1)
check("inline_ledger_rader_phase_explicit",
      near(float(phases['phase1_planA_rader_fwd']), 1.6229694176186332e31, 1e-11) and
      near(float(phases['phase34_planA_rader_inv']), 1.0192603869748955e31, 1e-11),
      "eF/eM*Kpa*10*I_Rader")
check("inline_ledger_innerP_phase_explicit",
      near(float(phases['phase2_inner_P_conv']), 1.0466477096783658e31, 1e-11),
      "eM*Kp*10*I_innerP")
check("inline_ledger_buckets_exact_partition",
      len(buckets) == 8 and
      sum((v['W'] for v in buckets.values()), FR(0)) == W_base_inl and
      all(v['W'] == v['H'] + v['R_ir'] / C_REF for v in buckets.values()),
      f"W_base={float(W_base_inl):.12e}")
check("inline_ledger_leaf_bucket_exact",
      buckets['leaf_period_evaluation']['R_ir'] == phases['phase1_leaf'])
check("inline_ledger_ntt_bucket_exact",
      buckets['ntt_bluestein_rader']['R_ir'] == ntt_ir and
      near(float(ntt_ir), 4.169452210162744e31, 1e-11))
check("inline_ledger_preproc_setup_exact",
      buckets['preprocessing_setup_advice']['R_ir'] == preproc_ir and
      preproc_ir == comb_build + bsgs_build + bsgs_sort + param_setup and
      near(float(buckets['preprocessing_setup_advice']['W']), 2.0819205156055867e13, 1e-12) and
      comb_build == 2 * 2114168 * 23000 == 97251728000 and preproc_ir == 41638410312111736,
      "sim257 comb 2*2,114,168*23,000 + BSGS table build + 14-pass sort + 2^44 setup/pairing reserve")
check("inline_ledger_io_bytes_exact",
      near(float(io_bytes), 1.091970312164257e29, 1e-12) and io_ir == io_bytes and
      buckets['codecs_hash_sort_io_transfers']['R_ir'] == codec_ir,
      f"io_bytes={float(io_bytes):.12e} at 1 Ir/B")
check("inline_ledger_verifier_failures_output_exact",
      near(float(buckets['verifier_bsgs_comb_online']['W']), 6.246789084427203e12, 1e-11) and
      near(float(buckets['failures_amplification']['W']), 6047419.948238461, 1e-11) and
      buckets['output_verification']['W'] == FR(1024) + FR(256) / C_REF)
check("inline_ledger_score_outward_rational",
      near(float(W_base_inl), 2.2809725559047785e28, 1e-12) and
      near(ledger_score_inl, 94.20363574545225, 1e-12) and
      outward_num == 94203636 and FR(outward_num, 1_000_000) >= FR(23550909, 250000) and
      W_base_inl.numerator == W_BASE_NUM_SIM257 and W_base_inl.denominator == 61988830566406250000000000000000000000000000,
      f"W_base={float(W_base_inl):.12e} score={ledger_score_inl:.12f} outward={outward_rat}")
check("inline_ledger_invalid_reserve_excluded",
      W_total_legacy == FR(100, 61) * W_base_inl and
      near(reserve_score_legacy, 94.91675459766408, 1e-12) and
      FR('7.60376442409703e31') != solver_ir_inl and
      near(float(solver_ir_inl / FR('7.60376442409703e31')), 0.598165, 1e-4),
      "legacy 100/61 Markov reserve invalid and excluded; submitted accounting is deterministic forced two-tile V0d; solver Ir distinct from old budget literal")
check("forced_two_tile_eF4_eM2_scaling",
      FR(4) / EF_INL <= FR('1.05627') and
      near(float(FR(4) / EF_INL), 1.056269899109012, 1e-12) and
      near(float(FR(2) / EM_INL), 0.8409498519279103, 1e-12) and
      near(float(FR(6) / (EF_INL + EM_INL)), 0.9732085415269737, 1e-12) and
      sum(forced_buckets.values(), FR(0)) == R_total_forced and
      near(float(R_solver_forced), 4.300123384613352e31, 1e-12),
      f"4/eF={float(FR(4)/EF_INL):.12f} <= 1.05627; eM 2/eM={float(FR(2)/EM_INL):.12f}; twist={float(FR(6)/(EF_INL+EM_INL)):.12f}")
check("forced_two_tile_work_and_score_exact",
      near(float(W_forced_inl), 2.1562493389879478e28, 1e-12) and
      near(math.log2(float(W_forced_inl)), 94.12251067135698, 1e-12) and
      near(float(W_det_inl), 2.1562494099093865e28, 1e-12) and
      near(score_det_inl, 94.12251071880881, 1e-13) and
      outward_num_det == 94122511 and FR(outward_num_det, 1_000_000) >= FR(94122511, 1000000) and
      near(float(W_forced_inl / W_base_inl), 0.9453201588971519, 1e-11) and
      near(float(W_det_inl / W_base_inl), 0.9453201899897832, 1e-11) and
      W_forced_inl < W_base_inl and W_det_inl < W_base_inl and
      W_det_inl <= FR(4) / EF_INL * W_base_inl and
      verifier_forced_ir == 3 * hits_h176 * m_BSGS_INL * BUD['I_VERIFY_STEP_MULS'] * BUD['I_VERIFY_COMB12'] and
      verifier_forced_ir == FR(46850918133204021452871460788063, 2500000000000000) and
      bsgs_12probe_per_candidate_ir == 5558434293052288 and
      extra_probe_ir == 12 * 1670173389821 * 128 == 2565386326765056 and
      bsgs_12probe_extra_ir == FR(227673682749309503856977721776464913, 39062500000000) and
      near(float(bsgs_12probe_extra_ir), 5.828446278382323e21, 1e-12) and
      near(score_det_inl, 94.12251071880881, 1e-13) and
      cap_extra_ir == FR(709214387162000240916973008061266867903524253631, 500000000000000000000000) and
      W_det_inl == FR(133663379329786422074567290753703018790188053994898077357, 6198883056640625000000000000),
      f"W_forced={float(W_forced_inl):.16e} W_det={float(W_det_inl):.16e} score={score_det_inl:.14f} outward={outward_rat_det}; target-target verifier=3*m_BSGS per hit; 12-probe BSGS extra={float(bsgs_12probe_extra_ir):.12e} Ir")
check("success_two_tile_exact_moments",
      near(float(EW_exact), 0.7152939915819746, 1e-14) and
      near(float(EW2_upper_exact), 0.511645494393274, 1e-14) and
      near(float(p_bonf_exact), 0.45947124438533765, 1e-14) and
      p_bonf_exact == EW_exact - EW2_upper_exact / 2 and
      p_bonf_exact > THRESH_INL,
      f"EW={float(EW_exact):.16f} EW2_upper={float(EW2_upper_exact):.16f} p_bonf={float(p_bonf_exact):.17f}")
check("success_two_tile_exact_losses_and_bounds",
      near(float(zero_loss_exact), 1.2767499240914135e-51, 1e-12) and
      near(float(abort_loss_exact), 9.412878424184626e-66, 1e-12) and
      near(float(alias_loss_exact), 1.3034361668202629e-06, 1e-9) and
      near(float(hash_loss_exact), 0.011698481567623063, 1e-12) and
      E_false_exact == alias_loss_exact + hash_loss_exact and
      near(float(p_cons_exact), 0.4477714593815478, 1e-14) and
      near(float(p_vcap_exact), 0.4594712332275532, 1e-14) and
      p_cons_exact > THRESH_INL and p_vcap_exact > THRESH_INL,
      f"p_cons={float(p_cons_exact):.16f} p_vcap={float(p_vcap_exact):.16f} threshold=39/100")

