# ADAPTIVE.md: k=1 Boole + Wald Zero-Abort `B[0]`-Only 7-Gate Boot (`C_LLL_EB=1.56B`, `BA=4.0`, `ea=[2,1350]`), `plan59` & `DESCBK`

## 1. Zero-Retry `k=1` Boole + Wald Zero-Abort `B[0]`-Only 7-Gate Boot, `plan59` & 46-Bin Bottom Band

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, `1,036` nodes: 944-row `0.25`-bit `L_top=175` `plan59` + 92 `0.1`-bit bottom leaves `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` zero-abort `B[0]`-only 7-gate boot (`BA=4.0`, `BOOT_ALPHA_G=0.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,13,1], ea=[2,1350]` (`x_EA=61.4167`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** `1,036` nodes (`mu_min>=500.51`, `p0_max<=0.003981`), pre/post-norm gates, `tdiv20`. **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`. **`H5-W`:** gated cands `<=2.0*psurv512_hi`. **`H5-C`:** `G_HI_ONE_ON` (`6` exhaustive regimes `obs/pred<=0.9861`; 500 peeled descents `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`) + 46 `0.1`-bit sub-bins `[54.4,59.0]` (`part_err=0`, `bot_mu_min>=1559.55`, `bot_p0_max<=0.001281`). Boole+Wald: `Phi_tree<=0.518546`, `E[runs/log]<=2.077041`. **H-ECM/H-SEP:** `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`).
2. **Zero-Abort `B[0]`-Only 7-Gate Progressive Boot (`[175,91,13,1]`, `KNAP-7G`, `sc=2`, Zero `H-EB2`):**
   - **Uncapped Bareiss LLL (`P(Abort)===0`) & Empirical Mean Premise (`C_LLL_EB=1.56B`, `H-EB3`):** Uniform `e in [1,r-1]` runs uncapped `11/40->9/10` Bareiss LLL (`WC<=40,692,920,651<=41B=FIX_LLL`, `P(Abort)===0`). Wald needs only `E[W_1]`; we declare `E[lll_ir]<=1.56B` inside `H-EB3` (`4,096` MT19937 runs: `mean=1,056,116,551.3`, `std=14,242,570.7`, `max=1,108,732,594`; `[0,41B]` i.i.d.-surrogate diagnostic envelope `1,557,899,463.3<=1.56B`).
   - **Zero Post-Selection & Zero `H-EB2` (`v=B[0]` only):** Exclusively `v=B[0]` (`4,028/4,096=98.3398%` prim; `68` skipped; zero `B[1..11]` scan) -> `kept_pairs===0`, `pair_loss===0.0`, `CS=1,762,375,232<=1.763B` (`E[W_trial]<=2^{32.08}` Ir).
   - **7-Gate Cascade (`BOOT_SG_ON=True`, `ea=[2,1350]`):** Gate-1 (`<=1350` at `x_EA=61.4167`) + 6 1-rung T2 ECM gates `((12,1290),(18,1215),(30,1085),(46,880),(62,630),(74,500))` + final ECM to `n_A=168.9583` (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), Step B (`2^{59}` Ir) deferred past Gate-7.
   - **Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` eliminated):**
     - **`H-EB0`:** `2.0*psurv512_hi` + `joint_u2`/`df_sg` (`boot_2gate_mono=True`, `surv_exact_nl=1.0727+-0.0150`, `surv_margin=2.7454>=1.0`).
     - **`H-EB1` (Declared Stage-4 Count-Restricted 7-Gate Premise on `E_use(N)`, Extension of `H1`, `BA=4.0`, `BOOT_ALPHA_G=0.0`):** `E_use(N):={P_1(N)<=2^{175}, N_{>61.42}<=2^{1350}, N_{>73.5}<=2^{1290}, N_{>80.75}<=2^{1215}, N_{>95.25}<=2^{1085}, N_{>114.58}<=2^{880}, N_{>133.92}<=2^{630}, N_{>148.42}<=2^{500}, #A<=13, #B<=1}`. Declared `P(E_use)>=(1/BA)*P_df_sg(E_use;m)` (`BA=4.0`, `BOOT_ALPHA_G=0.0` discarding `+1.296` b excess smoothness, `~1.9x` conservative `df96` -> `~8.2x` combined cushion; exploratory premise, not a production-transfer proof).
     - **`H-EB3` & Corroboration (`boot_dp/s16/mini5a/5b`, `part="boot_evidence"`):**
       1. *4,096 prod `B[0]` lats:* `mean_s16=16.4681+-0.1817` (`alpha_emp=-1.2960`), `fm=1.0801+-0.0176` (`3SE LB=1.0273`), `exact_nl=1.0753+-0.0160` (`LB=1.0273`), `boot_prob>=1.2141e-16` (`1.41x` vs 3-gate), `BA=8.0->75.703399`, `4x`-surv `->75.750520`; `prod_lll_eb_replay`: `0` errs, `abort_prob=0.0`, `1.5579B<=1.56B`.
       2. *512 prod `1711`-b `s20` audit (`prod_s20_512_audit`, `498` prim, `0` errs):* `s(16,20]` ratio `0.9783`, tail `1.017..1.667x` (`t=15..55`, `p<=2^{20}` scope).
       3. *Miniature corroboration (`boot_mini5a/5b` `14,784` lats `0` errs, `6/6>=0.6307`; `matched_3g_accept_audit`):* `u=-3` (`300` lats): `17/16.31=1.0425`, CI95 `[0.5947,1.5407]`, gates `obs/ctrl in [0.784,1.217]`; `u=+5` (`600` lats): `13/18.21=0.7137`, CI95 `[0.3835,1.1467]`, gates `[0.684,0.891]`; **`#B=1`-active `u=+5`** (`LB=12.5, L_top=37.1, nA=34.03, tau_last=37.41, cap_A=5, 600 lats`): `20` obs (`6` `#B=1`) vs `25` ctrl (`4` `#B=1`), `mod=29.07`, `obs/mod=0.6881`, CI95 `[0.4157,0.9991]`, gates `[0.697,1.011]`. Structural miniature corroboration only; `dp_quadrature_check` (`df96/df192=0.6978..0.7193`, `cont_mc/df96=1.883..2.008`) verifies quadrature only.
   - **Exact `sc=2` 1D Nested-Suffix `KNAP-7G` (`boot_gate_knapsack_sg`):** Exact argmax + brute-force verified (`boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5`):** 100 ideals + 6 replays: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Prod Special-q + 24 Boot 12D Lats:** Bareiss `9/10` reduced live, `3,456` boot cands gated (`0` fails).
3. **Quadratic Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live roots + 9,870-root set (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

9-scale `2^{20}..2^{28}` `H3` ladder, canonical 50-run seeds `201..206`/`201..204` (`50/50` zero-loss, `min_ncols_all50=4`, `min_ncols_28=76`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram` (`main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-7G` (`proof.md` §§4, 9)

`lam=(4.0e26,4.5e26)`, `1,036` nodes, `BA=4.0, D2=2.0, BOOT_ALPHA_G=0.0`: `mu_min>=500.51`, `p0_max<=0.003981`, `Phi_tree<=0.518546`, `E[runs/log]<=2.077041`, `boot_prob>=1.2141e-16`, `boot_root_bytes<=2^{61.9455}` B, `bbw<=1.2710e24, bbp<=0.012184, bbc<=11.612`, **`two_logs<=2^{74.748580757}`**, claim **`<=2^{75.630372876}`**.

## 5. DESCBK: Six Proved Descent Constants (`part="descbk"`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64` `desc_sieve_hit8` (`5.51<=5.983<=5.99`, `tbnz x0,#14,.Lds_fl`, `9/9` `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (matching 8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<2^{24}`|
|`FIX_LLL`|2^40|41B WC / 1.56B mean|`univ_boot_wc_ir_int=40,692,920,651<=41B`; `E[lll_ir]<=1.56B` under `H-EB3` (`4,096` runs `mean=1.0561B, max=1.1087B`, envelope `1.5579B<=1.56B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `525` ECM targets)|
