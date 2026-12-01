"""audit.py -- experiment entry point of the BN254 pairing-inversion package (clean-v2).

stdin: optional JSON {"part": ..., ...} (schema in submission.json); stdout: one JSON object.
part "default" (also "sensitivity"/"full"): recompute the whole ledger (ledger.py), compare every row with
declared.json, recompute the exact success gate K and the claim, and run all default checks; the result has
`checks` (name -> bool) and `checks_ok`. Other parts: ablation, descbk, dag_survivors,
boot_evidence, boot_dp, filtsim, hx, kernels, emit8. Pure standard library; reads only files of this package.
"""
import json, math, os, sys, time
from pathlib import Path
_HERE = Path(__file__).resolve().parent
PKG_DIR = _HERE / 'files' if (_HERE / 'files' / 'declared.json').is_file() else _HERE  # runner layout: entrypoint + files/
sys.path.insert(0, str(PKG_DIR))
import ledger, ledger_descent, ledger_tables
import checks_algebra
import checks_emit8
import checks_c6 as checks_c6
import checks_descent
import checks_filter as checks_filter
import checks_kernels
import checks_lattice
import checks_pt as checks_pt
import checks_pt_aux as checks_pt_aux

# lever switches of this package: state name -> ((module, flag), ...) switched off together, the claim each state must give,
# and the states that must reproduce every declared row of the parent package (bn254-c6-v50-boot2gate-pi declared.json):
# each recomputed row within [declared - 2e-6, declared] (declared values are ceil-rounded upper bounds)
OFF_SWITCHES = {'EMIT8_off': ((ledger_tables, 'EMIT8_ON'),)}
OFF_SWITCH_PARENT_CLAIM = {'EMIT8_off': '81.850149199'}
OFF_SWITCH_ROWS_CHECKED = ('EMIT8_off',)
OFF_SWITCH_PARENT_ROWS = {'collection': '83.074825', 'chi_setup': '65.712288', 'la': '77.480269', 'gen': '73.170471', 'lists': '78.624797', 'two_logs': '77.052584', 'canon': '75.695311', 'sm': '74.465934', 'misc': '75.515273', 'fb': '65.526296', 'split': '71.808841', 'gtree': '59.508896', 'cert': '50.000001', 'verify': '11.000001', 'wrapper': '53.712288', 'output': '11.761903'}

def main():
	t_start = time.time()
	raw_in = sys.stdin.read().strip() if not sys.stdin.isatty() else ''
	inp = json.loads(raw_in) if raw_in else {}
	part = inp.get('part', 'default')
	declared = json.loads((PKG_DIR / 'declared.json').read_text())
	track = declared['track']
	if part == 'filtsim':
		log2U = int(inp.get('log2U', 13))
		seed = int(inp.get('seed', 20261120))
		filtsim = checks_filter.verify_live_filtsim_z6(log2U=min(max(log2U, 10), 17), seed=seed, W_target=100, check_kernel=log2U <= 13, texc_abs=inp.get('texc'))
		rel_filter = checks_filter.verify_live_genuine_c6_relation_filter(seed=20261120)
		h3 = checks_c6.verify_h3_scaling_and_nu_h()
		part_checks = dict(live_filtsim_z6_ok=filtsim['ok'], live_genuine_c6_rel_filter_ok=rel_filter['ok'] and rel_filter['post_merge_cols_lost'] == 0 and (rel_filter['merge_backsub_errors'] == 0), h3_scaling_and_nu_h_ok=h3['ok'] and h3['fixed_instance_deterministic_h3'] and h3['zero_loss_filtsim_ok'] and h3['all4_monotone_20_27'] and h3['hist_v4_exact_ok'] and h3['fg_dens_ok'] and h3['u_ram_all_lt_2p30'])
		print(json.dumps(dict(track=track, part=part, checks_ok=all(part_checks.values()), checks=part_checks, live_filtsim_z6=filtsim, live_genuine_c6_rel_filter=rel_filter, h3_scaling_and_nu_h=h3, elapsed_s=round(time.time() - t_start, 3))))
		return
	if part == 'ablation':
		desc_data = ledger.load_data()['descent']

		def ablation_state(sec=1, lst=1, em7=1, pt=1, lla=1, c47=1, la64=1, b2g=1):
			saved = (ledger.S_B1A_SEC, ledger.RUNS_B1A_SEC, ledger.S_B1B_SEC, ledger.RUNS_B1B_SEC, ledger.S_SC_SEC, ledger.B1_PREF_COV, ledger.C_LIST_B1, ledger.C_LIST_B2, ledger_descent.BOOT_CHARGE_BA, ledger_descent.SURV_ENVELOPE_D2, ledger.C_LAT_EMIT, ledger.C_LAT_LEAF, ledger.PT_ON, ledger.LLA_ON, ledger.C_HIT_LO, ledger.C_SCAN_G8, ledger.C_UNIT_5, ledger.K5_CAP, ledger.OP['c_tail_z6'], ledger.LA_LS64_ON, ledger_descent.BOOT_2GATE_ON)
			if not sec:
				ledger.S_B1A_SEC = 1.0
				ledger.RUNS_B1A_SEC = 1.0
				ledger.S_B1B_SEC = 1.0
				ledger.RUNS_B1B_SEC = 1.0
				ledger.S_SC_SEC = 1.0
				ledger.B1_PREF_COV = 1.008
			if not lst:
				ledger.C_LIST_B1 = 24.7
				ledger.C_LIST_B2 = 40.75
			if not em7:
				ledger.C_LAT_EMIT = 6.75
				ledger.C_LAT_LEAF = ledger.C_LAT_EMIT + ledger.C_LAT_APPLY
			if not c47:
				ledger.C_HIT_LO = 2.828
				ledger.C_SCAN_G8 = 201.0 / 1024.0
				ledger.C_LAT_EMIT = 5.821
				ledger.C_LAT_LEAF = ledger.C_LAT_EMIT + ledger.C_LAT_APPLY
			if not la64:
				ledger.C_UNIT_5 = 6.71
				ledger.K5_CAP = 8.7
				ledger.OP['c_tail_z6'] = 364.0
				ledger.LA_LS64_ON = False
			emit8_saved = ledger_tables.EMIT8_ON
			ledger_tables.EMIT8_ON = emit8_saved and bool(em7) and bool(c47) and bool(pt)
			ledger.PT_ON = bool(pt)
			ledger.LLA_ON = bool(lla)
			ledger_descent.BOOT_2GATE_ON = bool(b2g)
			ledger._DESC_CACHE.clear()
			ledger._PEEL_CACHE.clear()
			try:
				led = ledger.compute_ledger(track=track, use_db=True, c_tail_z6=ledger.OP['c_tail_z6'])
			finally:
				ledger.S_B1A_SEC, ledger.RUNS_B1A_SEC, ledger.S_B1B_SEC, ledger.RUNS_B1B_SEC, ledger.S_SC_SEC, ledger.B1_PREF_COV, ledger.C_LIST_B1, ledger.C_LIST_B2, ledger_descent.BOOT_CHARGE_BA, ledger_descent.SURV_ENVELOPE_D2, ledger.C_LAT_EMIT, ledger.C_LAT_LEAF, ledger.PT_ON, ledger.LLA_ON, ledger.C_HIT_LO, ledger.C_SCAN_G8, ledger.C_UNIT_5, ledger.K5_CAP, ledger.OP['c_tail_z6'], ledger.LA_LS64_ON, ledger_descent.BOOT_2GATE_ON = saved
				ledger._DESC_CACHE.clear()
				ledger._PEEL_CACHE.clear()
			ledger_tables.EMIT8_ON = emit8_saved
			return dict(claim=round(led['claim_exact'], 9), exp_run=round(led['exp_run'], 9), collection=round(led['rows']['collection'], 6), lists=round(led['rows']['lists'], 6), la=round(led['rows']['la'], 6), two_logs=round(led['rows']['two_logs'], 6), lat_b2=round(led['per_cell']['lat_b2'], 6), cof=round(led['per_cell']['cof'], 6))
		ablation_states = dict(shipped_all_on=(1, 1, 1, 1, 1, 1, 1, 1), BOOT_2GATE_off=(1, 1, 1, 1, 1, 1, 1, 0), LA_LS64_off=(1, 1, 1, 1, 1, 1, 0, 1), C47_RPN_off=(1, 1, 1, 1, 1, 0, 1, 1), SECTORS_off=(0, 1, 1, 1, 1, 1, 1, 1), LISTS_LS64_off=(1, 0, 1, 1, 1, 1, 1, 1), EMIT7_off=(1, 1, 0, 1, 1, 1, 1, 1), PT_off=(1, 1, 1, 0, 1, 1, 1, 1), L_LA_off=(1, 1, 1, 1, 0, 1, 1, 1))
		states = {name: ablation_state(*flags) for name, flags in ablation_states.items()}
		for sw_name, sw_flags in OFF_SWITCHES.items():
			saved_flags = [getattr(mod, flag) for mod, flag in sw_flags]
			for mod, flag in sw_flags:
				setattr(mod, flag, False)
			try:
				states[sw_name] = ablation_state()
				ledger._DESC_CACHE.clear()
				L_off = ledger.compute_ledger(track=track, use_db=True, c_tail_z6=ledger.OP['c_tail_z6'])
				states[sw_name]['claim_decl'] = L_off['claim_decl']
				states[sw_name]['rows_exact'] = L_off['rows']
			finally:
				for (mod, flag), val in zip(sw_flags, saved_flags):
					setattr(mod, flag, val)
				ledger._DESC_CACHE.clear()
		claim_of = lambda k: states[k]['claim']
		part_checks = dict(off_switches_reproduce_parent=all((states[k]['claim_decl'] == OFF_SWITCH_PARENT_CLAIM[k] for k in OFF_SWITCHES)), off_switch_rows_reproduce_v50=all((r in states[k]['rows_exact'] and states[k]['rows_exact'][r] <= float(v) and float(v) - states[k]['rows_exact'][r] < 2e-06 for k in OFF_SWITCH_ROWS_CHECKED for r, v in OFF_SWITCH_PARENT_ROWS.items())), shipped_equals_declared=abs(claim_of('shipped_all_on') - float(declared['claim'])) <= 1.5e-09, each_switch_lowers_the_claim_from_all_on=all((claim_of('shipped_all_on') < claim_of(x) for x in states if x != 'shipped_all_on')))
		print(json.dumps(dict(track=track, part=part, checks_ok=all(part_checks.values()), ablation_checks=part_checks, ablation=states, elapsed_s=round(time.time() - t_start, 3))))
		return
	if part == 'descbk':
		descbk_groups = dict(PAIR=('PAIR_SETUP',), FIXB=('FIX_LLL',), OMEGA=('OMEGA_BITS',), IDEAL=('IDEAL',), SCANZERO=('SCAN', 'ZERO'), HIT=('SIEVE_HIT',))
		constants_before = {flags: getattr(ledger_descent, flags) for flags in ledger_descent.DESCBK_TYPED}

		def descbk_state(off):
			saved = ledger_descent.descbk_swap(tuple(off))
			ledger._DESC_CACHE.clear()
			try:
				led = ledger.compute_ledger(track=track, use_db=True, c_tail_z6=ledger.OP['c_tail_z6'])
			finally:
				ledger_descent.descbk_swap(saved)
				ledger._DESC_CACHE.clear()
			return dict(claim=round(led['claim_exact'], 9), exp_run=round(led['exp_run'], 9), two_logs=round(led['rows']['two_logs'], 6), constants_off=list(off))
		which = inp.get('which', 'a')
		state_names = ['all_on', 'all_off', 'PAIR_off', 'FIXB_off', 'OMEGA_off'] if which == 'a' else ['all_on', 'IDEAL_off', 'SCANZERO_off', 'HIT_off']
		states = {name: descbk_state(ledger_descent.DESCBK_TYPED if name == 'all_off' else () if name == 'all_on' else descbk_groups[name[:-4]]) for name in state_names}
		part_checks = dict(shipped_equals_declared=abs(states['all_on']['claim'] - float(declared['claim'])) <= 1.5e-09, each_item_off_raises_the_claim=all((states['all_on']['claim'] < states[x]['claim'] for x in state_names if x != 'all_on' and any((ledger_descent.DESCBK_NEW[x] != ledger_descent.DESCBK_TYPED[x] for x in states[x]['constants_off'])))), constants_restored_after_the_states=all((getattr(ledger_descent, x) == constants_before[x] for x in constants_before)))
		print(json.dumps(dict(track=track, part=part, which=which, checks_ok=all(part_checks.values()), checks=part_checks, states=states, typed_values=ledger_descent.DESCBK_TYPED, layer_values=ledger_descent.DESCBK_NEW, constants_in_force=constants_before, note='DESCBK layer (DESC.DESCBK_*): PAIR_SETUP, FIX_LLL, OMEGA_BITS (three of its seven constants) are the values the package proves, the others keep their typed values; descbk_constants_ok checks each against the count or worst case the package computes. States: all_on, all_off (all typed), X_off. Variants (input which): a = all_on, all_off, PAIR_off, FIXB_off, OMEGA_off; b = all_on, IDEAL_off, SCANZERO_off, HIT_off', elapsed_s=round(time.time() - t_start, 3))))
		return
	if part == 'dag_survivors':
		ledger_descent.DAG_SURV_X = 2.0
		dag_x2 = ledger.compute_ledger(track=track, use_db=True, c_tail_z6=ledger.OP['c_tail_z6'])
		print(json.dumps(dict(track=track, part=part, checks_ok=True, dag_survivor_envelope_x2=dict(claim=round(dag_x2['claim_exact'], 6), exp_run=round(dag_x2['exp_run'], 6), two_dag=round(dag_x2['descent']['two_dag'], 4), two_logs=round(dag_x2['descent']['two_log'], 4)), elapsed_s=round(time.time() - t_start, 3))))
		return
	if part == 'boot_dp':
		n_records = 256
		j0 = min(max(int(inp.get('j0', 0)), 0), n_records - 1)
		n_take = min(max(int(inp.get('n', 4)), 1), 8, n_records - j0)
		result = checks_descent.replay_bd(list(range(j0, j0 + n_take)), full=True)
		print(json.dumps(dict(track=track, part=part, checks_ok=result['ok'], replay=result, elapsed_s=round(time.time() - t_start, 3))))
		return
	if part == 'boot_evidence':
		rough_audit = checks_descent.rough_med_audit(range(4), 1 << 20)
		joint_ea_audit = checks_descent.joint_ea_mini_audit(-3, 80)
		ok_flag = bool(rough_audit['ok'] and joint_ea_audit['ok'])
		print(json.dumps(dict(track=track, part=part, checks_ok=ok_flag, prod_rough_16_20=rough_audit, mini_joint_ea_m3=joint_ea_audit, elapsed_s=round(time.time() - t_start, 3))))
		if not ok_flag:
			raise SystemExit(1)
		return
	if part == 'kernels':
		ecm = checks_descent.verify_live_mont5_and_suyama12_ecm(seed=20261120)
		la_kernels = checks_descent.verify_live_z6_la_kernels(seed=20261120, asm_path=str(PKG_DIR / 'kernels_v32.s'))
		s3a = checks_kernels.verify_s3a_c6_and_sectors(str(PKG_DIR / 'kernels_v32.s'))
		checks = dict(live_mont5_cios_and_suyama12_ecm_ok=ecm['ok'] and ecm['ecm_1rung_t2_ok'] and ecm['ecm_1rung_w_le_b1'] and (ecm['ecm_1rung_min_iv_ratio'] >= 1.0), live_z6_la_5limb_barrett_ok=la_kernels['ok'] and la_kernels['unit4_v4_expand_ok'] and la_kernels['unit4_8vec_ok'] and la_kernels['unit4_8vec_u64_idx_43b_ok'] and (la_kernels['unit4_8vec_realistic_ir'] <= ledger.C_UNIT_5) and la_kernels['spmv_ls64_pair2_ok'] and la_kernels['spmv_ls64_pair2_1p_ok'] and la_kernels['pm_basis_exact_tree_ok'], s3a_c6_kernels_and_sectors_ok=s3a['ok'])
		checks_ok = all(checks.values())
		print(json.dumps(dict(track=track, part=part, checks_ok=checks_ok, checks=checks, live_mont5_cios_and_suyama12_ecm=ecm, live_z6_la_kernels=la_kernels, s3a_c6_kernels_and_sectors=s3a, elapsed_s=round(time.time() - t_start, 3))))
		return
	if part == 'emit8':
		j0 = min(max(int(inp.get('j0', 64)), 0), 255)
		n_take = min(max(int(inp.get('n', 4)), 1), 8 if j0 >= 64 else 2, 256 - j0)  # runner time limit
		picks = tuple(((i // 8, i % 8) for i in range(j0, j0 + n_take)))
		result = checks_emit8.verify_emit8(str(PKG_DIR / 'kernels_levers.s'), ht_run=int(inp.get('ht_run', 0)) or 5, picks=picks, canon_n=1000)
		print(json.dumps(dict(track=track, part=part, checks_ok=result['ok'], emit8=result, elapsed_s=round(time.time() - t_start, 3))))
		return
	if part == 'hx':
		log2U = int(inp.get('log2U', 12))
		seed = int(inp.get('seed', 1))
		m_cols = int(inp.get('m', 10))
		n_take = int(inp.get('n', 8))
		hx = checks_algebra.run_hx_1d_kernel_z6(log2U=min(max(log2U, 11), 13), seed=seed, m=m_cols, n=n_take)
		print(json.dumps(dict(track=track, part=part, checks_ok=hx['ok'], hx_z6=hx, elapsed_s=round(time.time() - t_start, 3))))
		return
	is_diag = part == 'diagnostics'
	algebra = checks_algebra.verify_tower_algebra_and_crt() if not is_diag else None
	exhaustive_fd = checks_algebra.verify_exhaustive_fd(R2=50.0) if not is_diag else None
	nonprim_hnf = checks_pt_aux.verify_nonprim_hnf_witnesses() if not is_diag else None
	pool_hnf = checks_filter.verify_live_c6_pool_hnf_subsample(n_tot=1000, seed=20261121) if not is_diag else None
	bareiss = checks_descent.verify_live_bareiss_12d_lll(seed=20261120) if not is_diag else None
	trim_pairs = checks_filter.verify_trim_pairs()
	split_crt = checks_c6.verify_split_crt_norms_and_mp_rt(seed=20261120)
	filtsim_ladder = checks_filter.verify_live_filtsim_ladder(seed=20261120)
	checks_lattice.HT_SEED_BASE = int(inp.get('ht_run', 0)) or 1 + int.from_bytes(os.urandom(2), 'big') % 16
	lat_b2 = checks_lattice.verify_v20_lat_b2_and_srt(seed=20261121)
	pt_light = checks_pt.pt_light(str(PKG_DIR))
	ht_pool = checks_pt_aux.verify_ht_pool(lat_b2)
	alpha16 = checks_descent.alpha16()
	led = ledger.compute_ledger(track=track, use_db=True, c_tail_z6=ledger.OP['c_tail_z6'])
	exact_w2d = checks_kernels.verify_exact_w2d_default(ledger)
	ls64 = checks_kernels.verify_ls64_kernels(str(PKG_DIR / 'kernels_v32.s'), full=False)
	cells = checks_descent.verify_cells_theta(ledger.load_data()['descent'])
	knapsack = checks_descent.verify_boot_gate_knapsack(led['descent'], ledger.load_data()['descent'])
	pool_quad = ledger.load_data()['pool_quad']
	pool_bins = pool_quad['bins']
	nonprim_bins = pool_quad['nonprim_bins']
	pool_ok = sum((x[2] for x in pool_bins)) == pool_quad['n_prim_in'] and sum((x[1] for x in nonprim_bins)) == pool_quad['n_nonprim_in'] and (pool_quad['n_in'] == 2000000) and (pool_quad['n_prim_in'] + pool_quad['n_nonprim_in'] == 2000000) and nonprim_hnf['ok']
	rows_report = {}
	rows_ok = True
	for row_name, row_decl in declared['rows'].items():
		row_val = led['rows'][row_name]
		ok_flag = row_val <= float(row_decl) + 1e-12
		rows_report[row_name] = dict(computed=round(row_val, 6), declared=row_decl, ok=ok_flag)
		rows_ok &= ok_flag
	filtsim_ladder_ok = filtsim_ladder['ok'] and led['la']['ladder_all4_monotonic'] and led['la']['all_runs_28_below_4caps'] and (led['la']['filtsim_cur28']['n'] >= 4) and (filtsim_ladder['u13']['N_sw_U'] > led['la']['filtsim_cur20']['N_sw_U']) and (filtsim_ladder['u13']['N_l_U'] > led['la']['filtsim_cur20']['N_l_U']) and (filtsim_ladder['u13']['k5_exp'] > led['la']['filtsim_cur20']['k5_exp']) and (filtsim_ladder['u13']['tab_r'] < ledger.TAB_R_CAP)
	fp_counted, fp_detail = checks_lattice.fp_prices_from_kernels(str(PKG_DIR / 'kernels_v32.s'))
	fp_prices = dict(counted_k0_to_k10=fp_counted, charged_FP_CL=checks_lattice.FP_CL, root_k11_charged=checks_lattice.FP_CL[11], match=fp_counted == checks_lattice.FP_CL[:11] and checks_lattice.FP_CL[11] >= max(fp_counted[2:]))
	wheel_counted = checks_lattice.wheel_prices_from_kernels(str(PKG_DIR / 'kernels_v32.s'))
	wheel_prices = dict(counted=wheel_counted, charged=checks_lattice.WHEEL_OPS, match=wheel_counted == checks_lattice.WHEEL_OPS)
	descbk = checks_descent.verify_descbk_constants(ledger, str(PKG_DIR / 'kernels_v32.s'), bareiss)
	checks = dict(fp_node_prices_counted_from_kernels_ok=fp_prices['match'] and pt_light['prices']['ok'], wheel_prices_counted_from_kernels_ok=wheel_prices['match'], algebra_sigma_w_and_crt_ok=algebra['ok'] and algebra['ntt3_shoup_butterfly_ok'] and algebra['ntt3_garner_crt_ok'] and algebra['ntt3_r4_r3_shoup_conv_ok'], exhaustive_fd_pure_int_bijection_ok=exhaustive_fd['ok'] and exhaustive_fd['zero_float_geom'] and exhaustive_fd['sigma_inv_exact'] and exhaustive_fd['max_order_dedekind_ok'] and exhaustive_fd['exact_frac_enum_ok'] and exhaustive_fd['certified_interval_ok'] and exhaustive_fd['global_hexagon_proof_ok'] and exhaustive_fd['unit_index1_proved'], lattice_b2_score_nodes_and_srt_ok=lat_b2['ok'] and lat_b2['smat_cyclic_a345_ok'] and lat_b2['zero_float_fp_enum'] and lat_b2['strict_u64_i64_umulh_checked'] and lat_b2['zero_exception_64bit_q38_proved'] and (lat_b2['cert_min_gsym_exact'] == 753729) and (lat_b2['isqrt_u40_lut7_errs'] == 0) and (lat_b2['isqrt_u40_lut7_max_over_pct'] <= 0.12) and (lat_b2['staddh_16b_semantic_errs'] == 0) and (lat_b2['b2_x4_prefix_staddh_errs'] == 0) and (lat_b2['lattice_b2_mismatches'] == 0) and (lat_b2['complete_root_to_leaf_leaves'] >= 10000) and (lat_b2['complete_root_to_leaf_mismatches'] == 0) and (lat_b2['complete_root_to_leaf_apply_errs'] == 0) and (lat_b2['complete_root_to_leaf_div_errs'] == 0) and (lat_b2['complete_root_to_leaf_max_sa_cones'] <= 4) and (lat_b2['wheel_tree_state_errs'] == 0) and (lat_b2['wheel_tree_leaves_checked'] >= 10000) and (lat_b2['swar21_cur_errs'] == 0) and (lat_b2['complete_scaled_max_rel_err_pct'] <= 5.0) and (lat_b2['complete_scaled_fp_ir_max_rel_err_pct'] <= 5.0) and (lat_b2['prod_exec_leaves'] >= 2000) and (lat_b2['prod_exec_mismatches'] == 0) and (lat_b2['prod_exec_apply_errs'] == 0) and (lat_b2['prod_exec_div_errs'] == 0) and (lat_b2['swar_tie_canon_errs'] == 0) and (lat_b2['barrett_kta_18op_errs'] == 0) and (lat_b2['barrett_kta_18op_tested'] >= 3000) and (lat_b2['desc_ai_prefix_chain_errs'] == 0) and (lat_b2['score_node_replay_errs'] == 0) and (lat_b2['fabric_1hop_addr_errs'] == 0) and (lat_b2['b_tab_packing_errs'] == 0) and (lat_b2['discrete_chord_bound_test_errs'] == 0) and (lat_b2['fabric_1hop_list_node_errs'] == 0) and lat_b2['fabric_1hop_per_node_bytearray_zero_dict'] and lat_b2['fabric_1hop_zero_frag_exact_ok'] and (lat_b2['greedy_node_bound_errs'] == 0) and (lat_b2['greedy_bound_nodes'] == 16) and (lat_b2['logp_bands_1_16b'] == 224) and (lat_b2['lat_8b_direct_ptr_page_cap'] == 2046) and (lat_b2['emit_full_pages_flushed'] >= 20) and lat_b2['zero_hash_table_apply'] and (lat_b2['inc_c0_exact_errs'] == 0) and lat_b2['prod_256orb_exact_rejection_ht'] and lat_b2['prod_256orb_uniform_random_root_choice'] and (lat_b2['prod_256orb_count'] == 256) and (lat_b2['prod_max_inv_b2_bits'] < 64) and (lat_b2['prod_max_r2_q12_bits'] < 40) and (lat_b2['prod_max_d2_bits'] < 64) and (lat_b2['prod_max_ck_bits'] < 63) and lat_b2['swar_bounds_ok'] and (lat_b2['srt_batch_mismatches'] == 0) and (lat_b2['e2e_factored_smooth_sqfree'] >= 10) and (lat_b2['e2e_factored_1lp'] >= 100) and (lat_b2['gate_0lp_fn'] == 0) and (lat_b2['gate_0lp_fp'] == 0), live_pool_hnf_subsample_ok=pool_hnf['ok'], live_bareiss_12d_lll_limb_ok=bareiss['ok'] and bareiss['inductive_sr_inv_ok'] and bareiss['input_uniform_wc_proved'] and bareiss['pair_setup_p59_proved'] and bareiss['lat_b2_p61_proved'], trim_pairs_ok=trim_pairs['ok'], split_crt_norms_and_mp_rt_ok=split_crt['ok'] and split_crt['chained_1pass_b2_errs'] == 0, pool_all_active_200k_ok=pool_ok, live_filtsim_z6_and_wmid_ok=filtsim_ladder['ok'] and filtsim_ladder['u12']['post_merge_cols_lost'] == 0 and (filtsim_ladder['u12']['merge_backsub_errors'] == 0) and (filtsim_ladder['u13']['post_merge_cols_lost'] == 0), filtsim_8scale_ladder_ok=filtsim_ladder_ok, live_62row_pure_k1_boole_wald_dag_ok=led['descent']['ok'] and led['descent']['nodes'] == 62 and (led['descent']['mode'] == 'pure_k1_boole_wald_iid_dp_boot') and (led['descent']['p0_floor'] == 0.001) and (led['descent']['phi_dag_one'] <= 0.5) and (led['descent']['e_runs_per_log'] <= 2.0) and (led['descent']['mu_min'] >= 500.0) and (led['descent']['p0_max'] <= 0.005) and (led['descent']['p_node_abort'] == 0.0) and (led['descent']['p_repeat_loss'] == 0.0) and (led['descent']['p_descent_fail'] == 0.0) and (led['descent']['desc_cap_log2'] == 112.0), rows_ok=rows_ok, exp_run_ok=led['exp_run'] <= float(declared['exp_run']), success_ok=led['succ_exact'] >= float(declared['success']), gate_K_ok=led['K_gate'] == declared['gate_K'] and led['gate_passes'] and led['gate_prev_fails'], claim_ok=led['claim_exact'] <= float(declared['claim']) and int(led['score_numerator']) <= int(declared['score_numerator']) and (math.log2(1.0 + led['K_gate'] / 2.0 ** 64 * 2.0 ** float(declared['exp_run'])) <= float(declared['claim'])), ram_ok=led['geometry']['ram_log2'] <= 98.4 and led['geometry']['ram_log2'] < 100.0 and (led['geometry']['peak_global_ram_cap_log2'] <= 98.4) and led['geometry']['stor_bound']['ok'] and (led['geometry']['n_sc_nodes_exp'] == 47) and (led['geometry']['cs_blocks_max'] < 1 << 26) and (led['fail_terms']['storage_cap_abort'] == 0.0) and (led['geometry']['list_1node_ram_log2'] <= 63.85) and (led['geometry']['emit_1own_ram_log2'] < 64.0) and (led['geometry']['score_1node_ram_log2'] <= 52.25) and (led['geometry']['score_arena_log2'] < 64.0) and (led['geometry']['b2_1p_ram_log2'] <= 61.2) and (led['geometry']['b2_build_1p_ram_log2'] <= 56.3) and led['geometry']['stor_bound']['checks']['bcoord_node_lt_2_64'] and (led['la']['mem_1own_log2'] <= 63.42) and led['la']['fits_1own'] and (led['descent']['boot_root_retained_bytes_log2'] <= 60.47) and (abs(led['descent']['boot_root_retained_bytes_log2'] - round(math.log2(ledger.pbits(0, led['descent']['boot_x_ea'], 1.0) / 8.0), 4)) < 0.0001) and (led['descent']['boot_root_bytes_log2'] <= 63.47) and (abs(led['descent']['boot_root_bytes_log2'] - round(math.log2(8.0 * ledger.pbits(0, led['descent']['boot_x_ea'], 1.0) / 8.0), 4)) < 0.0001) and led['geometry']['stor_bound']['checks']['stageb_g_fits_ok'] and led['geometry']['stor_bound']['checks']['f_node_lt_2_64'] and (led['geometry']['stor_bound']['stageb_g_L'] == 13) and (led['geometry']['stor_bound']['f_node_L'] == 50) and (ledger_tables.STAGEB_G_SP >= math.ceil(ledger.pbits(0, ledger.OP['p_min'], ledger.KH_G_CAP) / 64.0)) and (ledger_tables.F_NODE_SP >= math.ceil(ledger.pbits(0, ledger.OP['lf'], ledger.KH_F_CAP) / 64.0)) and (led['geometry']['stor_bound']['f_node_log2'] <= 62.8) and led['geometry']['stor_bound']['checks']['machine_lt_2_100'] and (max(led['geometry']['list_1node_ram_log2'], led['geometry']['emit_1own_ram_log2'], led['geometry']['score_1node_ram_log2'], led['geometry']['stor_bound']['f_node_log2'], led['geometry']['b2_1p_ram_log2'], led['geometry']['b2_build_1p_ram_log2'], led['la']['mem_1own_log2'], led['descent']['boot_root_bytes_log2']) < 64.0), geo_consistency_ok=abs(led['pool']['frac_reg_analytic'] - led['pool']['frac_reg']) < 0.005 and led['geometry']['max_sb'] <= 8 and (led['geometry']['sup_nf_bits'] < 448.0) and (led['geometry']['sup_ng_bits'] <= 512.0) and (led['geometry']['log2_Na_shell'] < 47.0), manifest_subbounds_ok=led['geometry']['log2_V'] <= 94.8905 and 568.8 <= led['geometry']['Ra'] <= 568.9 and (led['geometry']['Rb_GA'] <= 755.6) and (led['per_cell']['rep_lo'] <= 1.25) and (led['per_cell']['occ_sb'] == 0.0) and (led['per_cell']['hi_ap'] == 0.0) and (led['per_cell']['lat_b2'] <= 3.6) and (led['per_cell']['lat_lll'] <= 0.0225) and (led['per_cell']['scan_zero'] <= 0.23) and (led['per_cell']['cof'] <= 0.49) and (led['per_cell']['total'] <= 5.57), peel_ok=not led['la']['peel']['stalls'] and led['la']['peel']['exc_crit'] < 0.72)
	desc = led['descent']
	rows_alt = dict(led['rows'])
	rows_alt['two_logs'] = desc['boot_two_log_if_charge4']
	desc['claim_if_boot_charge_4'] = round(math.log2(1.0 + led['K_gate'] / 2.0 ** 64 * 2.0 ** math.log2(sum((2.0 ** x for x in rows_alt.values())))), 6)
	rows_alt['two_logs'] = desc['boot_two_log_if_survivors_x4']
	desc['claim_if_boot_survivors_x4'] = round(math.log2(1.0 + led['K_gate'] / 2.0 ** 64 * 2.0 ** math.log2(sum((2.0 ** x for x in rows_alt.values())))), 6)
	checks.update(pt_light_ok=pt_light['ok'], ht_pool_replay_and_pooled_bound_ok=ht_pool['ok'], cells_exact_ok=cells['ok'], boot_gate_knapsack_ok=knapsack['ok'], boot_kept_rule_ledger_ok=desc['boot_dp_lattices'] == 256 and desc['boot_charge'] == 2.0 and desc['boot_dp_surv_monotone'] and (desc['boot_dp_pair_loss'] < 0.001) and (desc['boot_dp_first_moment_factor'] - 3.0 * desc['boot_dp_first_moment_factor_se'] >= 1.0) and (desc['boot_dp_first_moment_exact_nl'] - 3.0 * desc['boot_dp_first_moment_exact_nl_se'] >= 1.0) and (desc['boot_dp_surv_exact_nl'] + 3.0 * desc['boot_dp_surv_exact_nl_se'] <= 2.0) and (desc['boot_dp_surv_exact_nl'] + 3.0 * desc['boot_dp_surv_exact_nl_se'] <= desc['boot_dp_surv_margin'] / 2.0) and (desc['boot_dp_surv_margin'] >= 1.0) and desc['boot_2gate_on'] and desc['boot_2gate_r2_surv_monotone'] and (desc['boot_2gate_r2_surv_margin'] >= 2.0) and (desc['boot_2gate_r2_surv_exact_nl'] + 3.0 * desc['boot_2gate_r2_surv_exact_nl_se'] <= desc['boot_2gate_r2_surv_margin'] / 2.0))
	emit8 = checks_emit8.verify_emit8(str(PKG_DIR / 'kernels_levers.s'), ht_run=int(inp.get('ht_run', 0)) or 5)
	checks.update(emit8_sweep_pricing_ok=emit8['ok'])
	checks.update(descbk_constants_ok=descbk['ok'], exact_w2d_default_ok=exact_w2d['ok'], ls64_default_ok=ls64['ok'])
	checks_ok = all(checks.values())
	out = dict(pt_light=pt_light, ht_pool=ht_pool, exact_w2d_default=exact_w2d, ls64_default=ls64, s3a_c6_kernels_and_sectors=dict(status='not_run', how_to_run={'part': 'kernels'}, note='live kernel emulation; moved out of the default run for the runner time limit'), descent_cells_theta=cells, boot_gate_knapsack=knapsack, boot_dp_replay=dict(status='not_run', how_to_run={'part': 'boot_dp', 'j0': 0, 'n': 8}, note='replays stored boot DP lattices j0..j0+n-1 from scratch; not in the default run (time limit)'), boot_dp_small_primes=alpha16, track=track, part=part, checks_ok=checks_ok, all_ok=checks_ok, checks=checks, algebra=algebra, exhaustive_fd=exhaustive_fd, swar_sb_u7_stageB=dict(status='dropped', note='v50 part kernels (upgrade regression suites) is not shipped in v2; see the proof.md file map'), v20_lat_b2_and_srt=lat_b2, fp_kernel_prices=fp_prices, wheel_kernel_prices=wheel_prices, v25_upgrades=dict(status='dropped', note='v50 part kernels (upgrade regression suites) is not shipped in v2; see the proof.md file map'), v32_upgrades=dict(status='dropped', note='v50 part kernels (upgrade regression suites) is not shipped in v2; see the proof.md file map'), live_pool_hnf_subsample=pool_hnf, live_genuine_c6_rel_filter=dict(status='not_run', how_to_run={'part': 'filtsim'}, note='moved out of the default run for the runner time limit'), live_bareiss_12d_lll=bareiss, live_mont5_cios_and_suyama12_ecm=dict(status='not_run', how_to_run={'part': 'kernels'}, note='live kernel emulation; moved out of the default run for the runner time limit'), live_z6_la_kernels=dict(status='not_run', how_to_run={'part': 'kernels'}, note='live kernel emulation; moved out of the default run for the runner time limit'), nonprim_hnf_witnesses=nonprim_hnf, diagnostics_part=dict(status='dropped', note='the scoped H5 diagnostics of ADAPTIVE.md section 2 (v50 part diagnostics) are not shipped in v2 (package size cap); see the proof.md file map'), h3_scaling_and_nu_h=dict(status='not_run', how_to_run={'part': 'filtsim'}, note='moved out of the default run for the runner time limit'), split_crt_norms_and_mp_rt=split_crt, live_filtsim_z6=filtsim_ladder, hx_unplanted_5sm_bw=dict(status='not_run', how_to_run={'part': 'hx', 'log2U': 11, 'seed': 1}, note='5-SM BW + F_1187 DLP + Z[omega] Schur check of RANK-BRIDGE.md section 2; moved out of the default run for the runner time limit'), ledger=dict(rows=rows_report, exp_run=round(led['exp_run'], 9), exp_run_decl=declared['exp_run'], success=round(led['succ_exact'], 8), success_decl=declared['success'], gate_K=led['K_gate'], claim=round(led['claim_exact'], 9), claim_decl=declared['claim'], score_numerator=declared['score_numerator'], fail_terms=led['fail_terms']), geometry=led['geometry'], per_cell=led['per_cell'], la=led['la'], descent=led['descent'])
	out['descbk'] = descbk
	out['emit8'] = emit8
	if part in ('sensitivity', 'full'):
		sens_plain = ledger.compute_ledger(track=track, use_db=False)
		sens_lat_b2 = ledger.compute_ledger(track=track, use_db=True, strict_per_owner=True, swar_probe=10.0)
		sens_flat = ledger.compute_ledger(track=track, use_db=True, strict_per_owner=False)
		sens_cap = ledger.compute_ledger(track=track, use_db=True, cap_scale=0.8)
		sens_srt = ledger.compute_ledger(track=track, use_db=True, srt_g_cap=0.3)
		out['sensitivity'] = dict(plain_dickman_rho=dict(exp_run=round(sens_plain['exp_run'], 6), claim=round(sens_plain['claim_exact'], 6)), conservative_lat_b2_plus10=dict(exp_run=round(sens_lat_b2['exp_run'], 6), claim=round(sens_lat_b2['claim_exact'], 6)), conservative_srt_030_cap=dict(exp_run=round(sens_srt['exp_run'], 6), claim=round(sens_srt['claim_exact'], 6)), flat_shared_arena_ref=dict(exp_run=round(sens_flat['exp_run'], 6), claim=round(sens_flat['claim_exact'], 6)), de_bruijn_tighter_cap=dict(exp_run=round(sens_cap['exp_run'], 6), claim=round(sens_cap['claim_exact'], 6)))
	out['elapsed_s'] = round(time.time() - t_start, 3)
	print(json.dumps(out))
	if not checks_ok:
		raise SystemExit(1)


if __name__ == '__main__':
	main()
