# BLS12-381 `bls-v116-vcap` Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Dependencies:** direct parent `bls-v115-eval22-comb` (`ba92e992-737a-4efb-b677-f4c5feb544bf`, `odinfree`, declared sole dependency), ancestor `bls-v114-w60-dirichlet` (`64888182-3946-4b4c-9801-1228d94f9a75`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.816116855266`** units (`86816116855266/1000000000000`, reduced `43408058427633/500000000000`, `CLAIM_RESERVE_NUM = 0`), exact total `272449036363410781489590608964` Ir (`-14,075,659,594,600,458,007,087` Ir vs direct parent `bls-v115-eval22-comb` total `272449050439070376090048616051` Ir, claim `86.816116929801`; exact log2 delta `-7.453461e-08` bits, claim delta `-7.4535e-08` bits). Micro-ceiling: `86.816117`. Package `total_bytes=1005572`.
- **RAM & Preproc:** `P = 2^31`, node `2^63.992359 B` (`18,349,295,190,455,451,744 B = 15.9155 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch, `2,560 B` `eval22` comb entries), global `2^94.992359 B` (`<= 2^100 B`), preproc `2^78.225078 units` (`+0.023978` vs `78.201100`).
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999266600`, `p_gate_lb >= 0.390286236`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e9cc7eda5749433fd0d6b0fa7da4fb`, `VERIFY_CAP = 2211301204`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. Exact Verify-Cap Retune (sole change vs `bls-v115-eval22-comb`)

This candidate is the complete parent package by `odinfree` with one algorithmic parameter change: the deterministic false-positive verification stopping cap `VERIFY_CAP` moves from `133*2^24 = 2,231,369,728` to the integer `2,211,301,204` (`-20,068,524`). Candidates above the cap are discarded under exactly the parent rule. All 17 `.s` files, `encoding_audit.json`, `arm64_emu.py`, `curves_bls12.py`, `wire_codec.py` and every audit module are byte-identical to the parent; only `ledger_prob.py`, `w56_manifest.py`, `evidence.py`, `ledger.py` (docstring), `proof.md` and `submission.json` differ.

The cap trades three exact ledger terms, all charged in the unchanged `evaluate_core`: (i) the worst-case BSGS term `ceil(VERIFY_CAP * 2^41 * bsgs_step)` falls linearly with the cap; (ii) the Markov false-positive cap-loss bound `fp_cap_loss_ub = (exp_fp_period + exp_fp_lsh + 55) / VERIFY_CAP` rises, from `0.0006268046398358102` to `0.0006324931656391256`, lowering `p_run_lb` and raising `K_gate = ceil(2^128 * (390000001/10^9) / p_run_lb)`; (iii) the five fourth-moment overflow margins `del_gs, del_hn, del_h0, del_h1, del_fn` each gain `20,068,524`, so `bucket_ovf_ub` falls from `1.899202299017162e-07` to `1.8987601760245055e-07`. No success, overflow, RAM or preprocessing target is relaxed: `p_run_lb >= 0.999266600 >= 0.999`, `p_succ_lb >= 0.390000001 > 0.39`, node/global RAM and preprocessing ceilings are unchanged, and `eta=399/400` remains excluded from `p_run_lb`, `p_succ_lb` and `K_gate` (invariance asserted in `evidence.py` across `eta in {0/1, 399/400, 1/1}`).

The cap was selected by exact evaluation of the parent ledger itself (`evaluate_core` with `verify_cap` replaced, pure `Fraction` arithmetic, no floating-point objective): a coarse scan over caps from `1.6e9` to `2.6e9` is unimodal with the minimum bracketed below the parent cap, ternary refinement on the integer cap gives `2,211,301,204`, and the neighbouring caps are strictly worse (`2,211,301,203` is `+30,338,091` Ir, `2,211,301,205` is `+40,195,173` Ir; caps `1000` and `1000000` away on either side are also strictly worse). The parent cap is retained as the live ablation `abl_no_v116_vcap_parent_cap`. Exact totals: parent `272449050439070376090048616051` Ir, candidate `272449036363410781489590608964` Ir, difference `-14,075,659,594,600,458,007,087` Ir. The 12-decimal claim is the outward ceiling of `log2(total/2000)` at denominator `10^12` with `CLAIM_RESERVE_NUM = 0`, certified by the package's independent 256-bit rational-power enclosure (`within_claim_exact`); no rounding-down is introduced.

## 0b. Inherited Wave-2 Delta (parent `bls-v115-eval22-comb`): Zero-Pack `2,560 B` `eval22` Comb Pre-Evaluation + Zero-`conja` `plan_v115`

Every 4-root chain in `joint_2roots_step_orb` and `bsgs_step` multiplies four comb `Fp12` operands (`3` `eval11` muls/base, `6` per 2-root step). Replacing the `1,152 B` packed layout with a zero-pack, zero-unpack **`2,560 B` (`40` cache lines = `2 * 1,280 B`) `eval22` layout** modified only 2 of 17 `.s` files (`fp381_eval11_v110_ls64.s` and `aux_v109_tracka_ls64.s`; `15/17` were byte-identical to `64888182`, and all 17 are byte-identical to the direct parent `ba92e992`):
1. **Per-root `1,280 B` (`20` lines):** bytes `0..383` (`48 B` stride, `ldp` x 3) hold unflagged `(u0, c0, c1, c5)`; bytes `384..767` (`64 B` stride) hold `u1..u3`; bytes `768..1279` (`64 B` stride) hold `s0..s3`. `e11_eval_l23` writes directly to `dst + 256`; `n_loc_win` replaces `ir_comb_loc_1152b = 127` with `4 Ir` offset arithmetic.
2. **5 new audited `.globl` kernels (inherits exact `163/326` Farkas LP certificate):**
   - `_fp381_eval22_build_v115_ls64_asm`: `1,280 B` entry in `<= 526 Ir` (`eval22_build_ir = 526`).
   - `_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm`: `768 B` x `1,280 B` in `9,806 + w_ab` Ir (max **`10,132 Ir`**, `-426` vs `10,558`).
   - `_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm`: `1,280 B` x `1,280 B` in `9,371 + w_ab` Ir (max **`9,697 Ir`**, `-861` vs `10,558`).
   - `_part_comb_resp2560_v115_ls64_asm`: `40 * 64 B` copy, `ss = 164.0`, `pro = 19.0` (`164.59375 <= 165 Ir/resp`, billed `Fraction(165, 1)`).
   - `_fp381_root4_conj1_plan_v115_asm`: reads stride-24 signs `[x5, #16/#40/#64/#88]` directly (zero shim), orders `preab(r0,r1) -> preb(t0,r2) -> preb(t1,r3)` with `conj_mask in {0,2,4,8,12}` (`<= 2` `fp12_conj_lazy`, zero `conja`; `popcount=1` uses `conj_mask=12`). Live 16/16 hits `> p` on stages `{2,4,8}`, `max_plan = 15`, `max_total = 209 <= 217 Ir`.
3. **Exact accounting:** `comb_elem_bytes: 1,152 -> 2,560` across `loc_comb_bytes_node`, `comb_bytes_node`, `comb_batch_buf`, and `2*cap_comb_edge*comb_elem_bytes` (`+0.0052 EiB`, peak `15.9155 EiB < 16.0 EiB`). `ir_eval22_build = 526` billed on both `ir_dist_comb_build` and `ir_loc_comb_build`; `hop_ir_words(320) = 342` and `ir_part_comb_resp2560 = 165` on lookup and `comb_scatter`.
4. **Wave-1 cleanup:** per-table Dirichlet-1024 prologues `+P_proc * 24 * 262144` (`ir_l5_build`) and `+P_proc * 16 * 262144` (`ir_red384_build`); exact `RED384_V65_MAIN_ROWS_NODE = 7*2^50 + 2^49 = 8,444,249,301,319,680` label; `quick=True` Dirichlet-1024 `131,072`-row sweep trimmed to `("wc_1025", "wc_1040")` (`quick=False` keeps all 6).
5. **Scoped Kill Certificates (T1/T2/T4):** T1 (`191`-bit `3x3` Karatsuba in `eval11`/`cyclo_sqr`): `1,105` vs `1,011 Ir` (`+94 Ir` worse; `/2`, `/5` in `e11_l36` block commutation). T2 (non-bot fused `r8x8` tile): max 4 saves (`434` vs `438`), stride `>= 8` breaks locality, scalar transpose `>= 128 Ir >> 19.09/64e`. T4 (non-Chebyshev `Hinge-Q2`): `miss_cheb = 1/530.9818` vs `1/530`, unreachable `P_LSH_SURV=1` ceiling `-0.9152 mbit < 1.0 mbit`.

## 1. Challenge Reduction & `W(n)` (`bls12-381-g1-ecdlp`)

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan via `wire_codec.py`, `< 64 KiB` RAM; reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs). Transfer via optimal Ate pairings `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs `C_ref = 20,000`). For core `K = 272449036363410781468619088964` Ir, `W(n) = (K + 20,000*n)/2,000` for `1 <= n < r`, giving `log2(W(2^20)) <= 86.816116855266`.

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.306`.
- **Chain-Hash:** `_chain_hash_probe_insert_v108_tracka_asm` (`897/16 = 56.0625 Ir/4e`, `u128`, `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9155 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB` (`24` subtables), `RED384-7x50+T49 = 0.4688 EiB` (`RED384_V65_MAIN_ROWS_NODE = 7*2^50 + 2^49 = 8,444,249,301,319,680`, plus `32,768` top rows), `Pure-R8 = 4 GiB`, `loc_comb = 0.000610 EiB` (`2,560 B` x `2^38`). (incl. `aux_stream = 20,971,520,000 Ir` via `wire_codec.py`)

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (Dirichlet-1024 + Seam B Locks).** `_tbld_modp6_fill_v108_ls64_asm` runs online Dirichlet-1024 strided-sub (`delta <= floor(p/1025)`) for `n >= 65536` at `Fraction(33, 4) = 8.25 Ir/row` (worst steady-state `8.153244`), while `red_top_rows_node = 32,768` stays billed at `193/16 = 12.0625 Ir/row`. Seam B 64B-aligned `S_R8_12BF` at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified; `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.95e-12` relative). Hybrid DP: `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- **Definition & Scope:** `H-SC(eta)` hypothesizes `eta = E[M_iid] / E[M_L24_DAG] >= 399/400 = 0.9975` across `m_blocks = 256` sequential `L24` blocks on BLS12-381 (`d ~ 2^83.3`). It enters ONLY expected early-stopping work `E[M]` and is excluded from `p_run_lb >= 0.999266600`, `p_gate_lb >= 0.390286236`, `p_succ_lb >= 0.390000001`, and `K_gate = 0x63e9cc7eda5749433fd0d6b0fa7da4fb` (invariant across `eta in {0/1, 399/400, 1/1}`).
- **WLS Regression (`L24_HSC_CAL_88CURVES`):** 88 BLS12-family curves (`24` disjoint held-out, `N = 25,887,180` trials, `d <= 26,220`, `triv_55_ok=60/60`). Inverse-variance WLS `eta(d) = eta_inf + b/d` gives `eta_inf = 0.999821`, `slope_b = -10.5962`, `se_raw = 0.000205`, `chi2/dof = 1.1821`, Birge `se_birge = 0.000222` (`birge = 1.0873`, `10.44 sigma` above `0.9975`).
- **Limitations & Extrapolation Risk:** `L24_HSC_CAL_88CURVES` is a hardcoded summary table (raw trial generator omitted from `< 1 MiB` bundle); extrapolating `d <= 26,220 -> 2^83.3` is an unproven heuristic. Unconditional `eta = 0` bound: **`zero_hsc_uncond=88.415756`**.
- **Sensitivities (micro-ceiling):** `eta=0.90` (`86.866036`), `eta=0.95` (`86.839723`), `eta=0.98` (`86.824666`), `eta=0.99` (`86.819761`), `eta=0.995` (`86.817328`), `eta=0.996` (`86.816844`), `eta=0.9975` (`86.816117`), `eta=1.000` (`86.814910`), `no_ls64=87.367186`, `zero_hsc_uncond=88.415756`. Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`, `43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`) is unchanged.

## 5. Breakdown & Key Ablations (`m_blocks = 256`)

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.436%` | `137411606596930312523939889383` |
| `fwd_ntt` | `31.015%` | `84500105636042667869674010574` |
| `fwd_leaf` | `14.863%` | `40493735931254225206814542090` |
| `crt10_tab5` | `2.290%` | `6239113169112095713907625242` |
| `shard_route` | `0.254%` | `692480360259501680663823498` |
| `bpc_route` | `0.699%` | `1904892507289546791797023721` |
| `chain_hash` | `0.253%` | `689118653624844025844696046` |
| `preproc` | `0.165%` | `448192477493882133094594627` |
| `prologues` | `0.026%` | `69791031403705522760941034` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Micro-Ceil | Delta (mbit) |
| --- | ---: | ---: |
| `abl_no_v116_vcap_parent_cap` | `86.816117` | `+0.000` |
| `abl_no_w61_eval22_comb_v114` | `86.819344` | `+3.227` |
| `abl_no_w60_dirichlet_tbld_v113` | `86.816375` | `+0.258` |
| `abl_no_w57_all_v111_w56_ref` | `86.819660` | `+3.543` |
| `abl_no_w57_modp6_bwd_v111` | `86.816428` | `+0.311` |
| `abl_no_w57_vcap33_v111` | `86.816125` | `+0.008` |
| `abl_no_w56_all_v110_w54_ref` | `86.822120` | `+6.003` |
| `abl_no_w56_eval11_v110` | `86.816192` | `+0.075` |
| `abl_no_w56_bp2b_perm_v110` | `86.816210` | `+0.093` |
| `abl_no_w56_idft6_v110` | `86.816206` | `+0.089` |
| `abl_no_w54_all_v109_w52_ref` | `86.823976` | `+7.859` |
| `abl_no_w52_all_v108_w50_ref` | `86.826332` | `+10.215` |
| `abl_no_w50_all_v107_w48_ref` | `86.829404` | `+13.287` |
| `abl_no_w48_all_v106_w45_ref` | `86.833492` | `+17.375` |
| `v81_no_ls64_armv80_0ls64` | `87.367186` | `+551.069` |
| `v81_zero_hsc_uncond` | `88.415756` | `+1599.639` |

## 6. Sparse Evidence Storage & Assembly Census

`SparseAsmInsns` covers all `7,627,146` expanded instructions (`7,408,972` fast + `218,174` slow raw; `669,171` LS64; `0` LS64 in all 4 `_v80.s` files). All 17 `.s` files pass dual-target `clang -Werror -ffixed-x18` (`arm64-apple-macos14` + `aarch64-unknown-linux-gnu`) and `ld -r`.

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v109_tracka_ls64.s` | `55092` | `armv8.7-a+ls64` | `d5100edfa1e94af8...` |
| `cmq10_v108_ls64.s` | `15692` | `armv8.7-a+ls64` | `c688793a2ac981f9...` |
| `crt10_tab5_v109_ls64.s` | `33645` | `armv8.7-a+ls64` | `43d65d644a80256f...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v110_ls64.s` | `12361` | `armv8.7-a+ls64` | `3b4e6941754aaea5...` |
| `dft6_fold36_v110_ls64.s` | `30080` | `armv8.7-a+ls64` | `c16acc3032a62746...` |
| `fp381_eval11_v110_ls64.s` | `50513` | `armv8.7-a+ls64` | `937d3ab83ae0b398...` |
| `fp381_v109_red_kum_ls64.s` | `43616` | `armv8.7-a+ls64` | `de0d3a54bbd36f24...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v110_ls64.s` | `40147` | `armv8.7-a+ls64` | `b5fcb6fa09d36bed...` |
| `inv12_v110_ls64.s` | `20554` | `armv8.7-a+ls64` | `187e0a09463a81ff...` |
| `ntt_v110_pw_mont_12bf_ls64.s` | `3551` | `armv8.7-a+ls64` | `63db38444ae77f52...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v108_18x_12bf_ls64.s` | `38615` | `armv8.7-a+ls64` | `3fe51deb9c2ccded...` |
| `r8_v110_18x_untw_12bf_ls64.s` | `23121` | `armv8.7-a+ls64` | `e38270d1ac0e000f...` |
| `r8x8_v110_18x_bot_ls64.s` | `36232` | `armv8.7-a+ls64` | `5975d21828cdc3e7...` |
