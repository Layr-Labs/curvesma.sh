# ADAPTIVE.md: Pure k=1 Boole + Wald Zero-`H-EB2` 1-Candidate-Per-Lattice Deterministic-Cap 3-Gate Boot (`C_LLL_CAP=1.50B`, `BOOT_ALPHA_G=0.0`, `BA=4.0`, `[175,91,13,1]`), `0.25`-Bit `L_top=175` `plan59` & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. 1-Candidate-Per-Lattice 3-Gate Boot, `0.25`-Bit `L_top=175` `plan59` & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 1-candidate-per-lattice deterministic-cap 3-gate boot (Wald, **conservative `BA=4.0`** — 2x stricter than `bn254-c6-v84` and `4089395a`, **zero boot Murphy-alpha credit `BOOT_ALPHA_G=0.0`**), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,13,1], ea=[2,1320]` (`x_EA=61.4167`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=500.51>=500`, `p0_max<=0.003981<=0.005`), pre/post-norm gates, `tdiv20`:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** gated candidates `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Exact `0.1`-Bit Partition):** `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()`: 6 exhaustive smooth regimes `obs/pred_g1<=0.9861`; 500 live peeled descents `799->707`, `92` purged rows: `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`part_err=0.00e+00`, `R_f,R_g in [58..67]` inside `cells[2..117]`, `bot_mu_min>=1559.55`, `bot_p0_max<=0.001281`), cutting bottom-band work `~3.3x`.
   - Boole + Wald: `Phi_tree<=0.532624<=0.60`, **`E[runs/log]<=2.139602<=2.50`**. **H-ECM/H-SEP:** `536` targets / `550,764` intervals (`min_iv_ratio=1.005293`).
2. **Deterministic-Cap 1-Candidate-Per-Lattice (`first-prim-B0`) 3-Gate Boot (`[175,91,13,1]`, `KNAP-SG`, `sc=2`, Zero `H-EB2`):**
   - **Deterministic Per-Trial Cap (`C_LLL_CAP=1.50B` Ir, `K_TRY_CAP=4`):** Each i.i.d. trial draws uniform `e in [1,r-1]`, runs exact `11/40->9/10` Bareiss LLL (`boot_dp.py::bareiss_lll_12d_capped`) while accumulating exact conservative kernel-proved instruction bounds (`kernels_pt.s` static WC bounds for `_bareiss_div_knuth`, `_bareiss_vec_sub2x2`, `_bareiss_swap_u3d1/u3d2`, Gram-Schmidt `max(gs_ir, 6188*D12^2)`, and `20` Ir/iter loop check), and deterministically aborts returning `0` if `ir > C_LLL_CAP = 1.50B` Ir. Otherwise it scans basis vectors `B[0], B[1], B[2], B[3]` in order (zero `144`-vector search, zero selection on `|N_g|`) and tests **exclusively the single first `O_h`-primitive vector `v*(e)`** (aborting at `0` if none of `B[0..3]` passes). Every trial therefore spends deterministically `<= CS = 1.50B + EN + 4*(NORMS+EO) + EQ = 1,906,847,552` Ir (`<= 1.907B` Ir) on pre-strip/pre-ECM setup, LLL, and primitivity screening regardless of `e` (while full expected trial work including stripping and gate-dependent ECM is `E[W_trial] <= 2^{32.08}` Ir = `~4.51B` Ir), and tests at most 1 candidate.
   - **Elimination of `H-EB2`:** Because each independent trial evaluates at most **1** candidate `v*(e)`, there are zero within-lattice candidate pairs (`kept_pairs===0`, `boot_dp_pair_loss===0.0` identically), no Bonferroni correction, and no `2^{30}` pair-loss multiplier. All `4,096` consecutive i.i.d. production lattices (`seed0=20261123`, `j=0..4095`, `boot_dp.b85` + `boot_s16.b85`) complete strictly below `C_LLL_CAP` (`min=1.0046B, med=1.0560B, p99=1.0884B, max=1.108733B<=1.1088B`, `1.35x` safety margin) and yield an `O_h`-primitive vector within `B[0..3]` (`4,028` on `B[0]`, `47` on `B[1]`, `20` on `B[2]`, `1` on `B[3]`).
   - **3-Gate Cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`):** Gate-1 (`<=1320` at `x_EA=61.4167`), followed by only **2 intermediate 1-rung T2 ECM gates** `(24,1100.0)` (`88.0` b) and `(60,640.0)` (`131.5` b) — the exact 3-gate structure already accepted in `bn254-c6-v84` (`e1e4ae08`) and live `#1` `4089395a` — then final ECM to `n_A=168.9583` (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), with Step B (`<=2^{58.074}` Ir, charged `2^{59}` Ir) deferred past Gate-3.
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` Eliminated):**
     - **`H-EB0` / `H-EB0-3G`:** `2.0*psurv512_hi` + `fd_bounds.py::joint_u2` / `df_sg` (`boot_2gate_mono=True`, `boot_dp_surv_exact_nl=1.0711+-0.0148`, `boot_dp_surv_margin=2.7972>=1.0`).
     - **`H-EB1` (Conservative `BA=4.0`, Zero Boot Murphy-Alpha `BOOT_ALPHA_G=0.0`):** Standard 3-gate exploratory smoothness premise at `BA=4.0` (`2x` stricter than `4089395a` and `bn254-c6-v84`), with **zero** Murphy-alpha smoothness bonus credited to the boot norm (`BOOT_ALPHA_G=0.0`, plain Dickman `rho`). Exact production-ratio discretization/MC check (`prod_df_sg_bridge_audit` in `part='boot_evidence'` at `LB=59, L_top=175, r_mid=91, cap_A=13, tau1=1320, 3 gates, boot_alpha_g=0.0, m=1800..1900`): `df96/df192 = 0.71253..0.73163 < 1`, `cont_mc / df96 = 1.928..2.116 >= 1.75`.
     - **`H-EB3` & Empirical Corroboration (`boot_dp.b85`, `boot_mini5a/5b`, `part='boot_evidence'`):**
       1. *4,096 i.i.d. production `first-prim-B0` lattices (`boot_dp.b85` + `boot_s16.b85`):* `mean_s16=16.4523+-0.1799` (`alpha_emp=-1.2803`, 3SE upper `-0.7406`), `boot_dp_first_moment_factor=1.0796+-0.0179` (`3SE LB=1.0258>=1.0`), `boot_dp_first_moment_exact_nl=1.0750+-0.0163` (`3SE LB=1.0261>=1.0`), `boot_prob>=8.7676e-17` (`+-3SE`), `2x` stress `BA=8.0` -> `75.829643`, `4x`-surv -> `75.880934`. Live replay `prod_lll_cap_replay` confirms `0` mismatches and `max_ir=1.0478B<=1.50B`.
       2. *Exhaustive miniature towers (`boot_mini5a/5b`, `14,784` lattices, `0` errs):* `6/6` ratios `>=0.6307`, `5/6` 95% CI LB `>=0.5260` (vs `1/BA=0.25`).
       3. *i.i.d. uniform-`e` 1-cand/lat matched 3-gate miniature corroboration with paired-lattice ratio bootstrap (`matched_3g_accept_audit` in `part='boot_evidence'`):* `u=-3` (`350` i.i.d. lats, `obs=18`, `ctrl=21`, `mod=17.55`, `obs/mod=1.0256`, paired 95% CI `[0.5742, 1.5125]`, `ret_3g/1g=0.3396` vs mod `0.3145`); `u=+5` (`450` i.i.d. lats, `obs=10`, `ctrl=8`, `mod=13.10`, `obs/mod=0.7636`, paired 95% CI `[0.3170, 1.2347]`, `obs/ctrl=1.2500`, `ret_3g/1g=0.3030` vs mod `0.3022`). Scoped explicitly as miniature-regime corroboration (`tau1/LB=4.42..4.63`), while production transfer rests on declared premise `H-EB1`.
   - **Exact `0.5`-Bit (`sc=2`) 1D Nested-Suffix `KNAP-SG` (`fd_bounds.py::boot_gate_knapsack_sg`):** Integer DP weights `floor(2*I)` and gate caps `floor(2*tau)` (`verify_boot_gate_knapsack_sg` exact argmax + brute-force checks, `boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder using canonical 50-run seeds `201..206`/`201..204` (`50/50` zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 9)

2-zone Lagrangian DP (`lam=(4.0e26,4.5e26)`) + exact `sc=2` `KNAP-SG` `0.25`-bit `L_top=175` `plan59` (`944` rows) + `92` `0.1`-bit bottom leaves (`1,036` nodes, `p0_floor=0.001`, **conservative `BA=4.0`, `D2=2.0`, `BOOT_ALPHA_G=0.0`**): `mu_min>=500.51`, `p0_max<=0.003981`, `Phi_tree<=0.532624`, `E[runs/log]<=2.139602`, `boot_prob>=8.7676e-17`, `boot_root_bytes<=2^{61.9455}` B `<2^{64}` B, `bbw<=1.3797e24, bbp<=0.012184, bbc<=11.612`, **`two_logs<=2^{75.043748271}`**, claim **`<=2^{75.733918110}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|`desc_sieve_hit8` (`41/8+1.26=6.385<=6.39`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|`desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|11,640,000|`univ_pair_setup_p59_ir_int=11,630,688` (8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41,000,000,000 (uncapped) / `C_LLL_CAP=1.50B` (capped)|`univ_boot_wc_ir_int=40,692,920,651`; hard deterministic op-counter cap `1.50B` (`4,096/4,096 <= 1.1088B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `536` ECM targets)|
