# ADAPTIVE.md: Pure k=1 Boole + Wald Zero-Abort Zero-`H-EB2` `B[0]`-Only 3-Gate Boot (`C_LLL_EB=1.56B` under `H-EB3`, `BOOT_ALPHA_G=0.0`, `BA=4.0`, `[175,91,13,1]`), `0.25`-Bit `L_top=175` `plan59` & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. Zero-Abort `B[0]`-Only 3-Gate Boot, `0.25`-Bit `L_top=175` `plan59` & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only** 3-gate boot (Wald, **conservative `BA=4.0`**, **zero boot Murphy-alpha credit `BOOT_ALPHA_G=0.0`**), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,13,1], ea=[2,1320]` (`x_EA=61.4167`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=501.00>=500`, `p0_max<=0.003977<=0.005`), Band-D1 `6D+6D` (`R>=20`, `11.1594` Ir/cell at `R=103`, `exact_levels.py`), pre/post-norm gates, `tdiv20`:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** gated candidates `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Exact `0.1`-Bit Partition):** `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()`: 6 exhaustive smooth regimes `obs/pred_g1<=0.9861`; 500 live peeled descents `799->707`, `92` purged rows: `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`part_err=0.00e+00`, `R_f,R_g in [58..69]` inside `cells[2..117]`, `bot_mu_min>=1835.98`, `bot_p0_max<=0.001089`).
   - Boole + Wald: `Phi_tree<=0.523327<=0.60`, **`E[runs/log]<=2.097871<=2.50`**. **H-ECM/H-SEP:** `536` targets / `550,764` intervals (`min_iv_ratio=1.005293`).
2. **Zero-Abort `B[0]`-Only 3-Gate Boot (`[175,91,13,1]`, `KNAP-SG`, `sc=2`, Zero `H-EB2`, Zero LLL Abort):**
   - **Uncapped Bareiss LLL (`P(Abort)===0`) & `H-EB3` (`E[lll_ir]<=1.56B`):** Each i.i.d. trial draws uniform `e in [1,r-1]` and runs uncapped deterministic `11/40->9/10` Bareiss LLL (`boot_dp.py::bareiss_lll_12d_counted`) to completion (`P(Abort)===0`, universal WC `FIX_LLL=41B>=40,692,920,651`). Wald (`E[sum W_i]=E[T]*E[W_1]`) requires only an upper bound on mean trial work; we declare `E[lll_ir]<=1.56B=C_LLL_EB` Ir under `H-EB3`, backed by `N=4,096` `MT19937` (`20261123+j`) runs (`mean=1,056,116,551.3`, `std=14,242,570.7`, `min=1,004,611,405`, `max=1,108,732,594`; `+35.4` SD above mean; Maurer-Pontil `delta=1e-9` `[0,41B]` exploratory i.i.d. surrogate envelope `1,557,899,463.3<=1.56B`).
   - **Zero Post-Selection & Elimination of `H-EB2` (`v=B[0]` Only):** Inspects exclusively `v=B[0]` (zero `144`-vec scan, zero `|N_g|` selection). If `B[0]` is `O_h`-primitive and in `128/160`b bounds (`4,028/4,096=98.3398%`), evaluates `N=|N_{K_h/Q}(g_{M1}(B[0]))|`; else skips (`68/4,096`). Thus `kept_pairs===0`, `boot_dp_pair_loss===0.0` (`H-EB2` eliminated), pre-strip overhead `CS=1,762,375,232<=1.763B` Ir, `E[W_trial]<=2^{32.02}` Ir `~4.33B` Ir.
   - **3-Gate Cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`):** Gate-1 (`<=1320` at `x_EA=61.4167`), 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` (`88.0`b) & `(60,640.0)` (`131.5`b), final ECM to `n_A=168.9583` (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), deferred Step B (`<=2^{58.074}`, charged `2^{59}`).
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` Eliminated):**
     - **`H-EB0`/`H-EB0-3G`:** `2.0*psurv512_hi` + `fd_bounds.py::joint_u2`/`df_sg` (`boot_2gate_mono=True`, `surv_exact_nl=1.0727+-0.0150`, `surv_margin=2.7912>=1.0`).
     - **`H-EB1` (Declared Exploratory Stage-4 Premise on Exact `E_use(N)`, `BA=4.0`, `BOOT_ALPHA_G=0.0`):** Define `E_use(N):={P_1(N)<=2^{175}, N_{>61.4167}<=2^{1320}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}, #A(N)<=13, #B(N)<=1}`. Under `exploratory-v1`, we declare `H-EB1` directly as the Stage-4 Pomerance extension of `H1`: conditioned on `B[0]` primitivity and bit-length `m`, `P(E_use(N))>=(1/BA)*P_df_sg(E_use;m)` at `BA=4.0` (`BOOT_ALPHA_G=0.0`, discarding `+1.296`b measured small-prime excess). Under `H1` at `m=1711`, `#A<=13,#B<=1` retains `~87.7%` of unrestricted mass (`df96` `~1.9x` conservative). Declared exploratory heuristic, not an analytic proof.
     - **`H-EB3` & Corroboration (`boot_dp.b85`, `boot_s16.b85`, `boot_mini5a/5b`, `part='boot_evidence'`):**
       1. *4,096 prod `B[0]` lattices:* `4,028/4,096` prim (`mean_k=0.9834`), `mean_s16=16.4681+-0.1817` vs `15.1721` (`alpha_emp=-1.2960`), `fm=1.0815+-0.0182`, `fm_nl=1.0768+-0.0165`, `boot_prob>=8.6241e-17` (`+-3SE`), stress `BA=8.0`->`75.627424`, `4x`-surv->`75.685691`. `prod_lll_eb_replay`: `0` errs, `abort_prob=0.0`, `wc=41B>=40,692,920,651`, envelope `1,557,899,463.3<=1.56B`.
       2. *Prod `s(16,20]` audit (`prod_s20_512_audit`, `498/512` prim, `0` errs):* `s16: 16.8484+-0.5358` vs `14.8828+-0.5049`; `s(16,20]: 4.4929+-0.4221` vs `4.5926+-0.3816` (`ratio=0.9783`, `0.17 SE`); survival ratios `1.017..1.667` (`t=15..55`), corroborating `p<=2^{20}` only.
       3. *Miniature corroboration (`boot_mini5a/5b` `14,784` lats `0` errs; `matched_3g_accept_audit` `E_use`):* `6/6` ratios `>=0.6307`, `5/6` 95% CI LB `>=0.5260`. Matched `E_use`: `u=-3` (`300` lats, `15/14.59=1.0280`, CI `[0.5560,1.5305]`, gates `[1.207,0.703,0.938]`); `u=+5` (`600` lats, `12/17.10=0.7019`, CI `[0.3529,1.1523]`, gates `[0.762,0.806,0.750]`). Miniature-scoped (`dp_quadrature_check`: `df96/df192=0.7125..0.7316`, `cont_mc/df96=1.928..2.116`); production transfer rests on `H-EB1`.
   - **Exact `0.5`-Bit (`sc=2`) `KNAP-SG`:** `floor(2*I)` / `floor(2*tau)` (`boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (canonical 50-run seeds `201..206`/`201..204`, `50/50` zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 9)

Lagrangian DP (`lam=1.50e26`) + Band-D1 `6D+6D` (`exact_levels.py`) + exact `sc=2` `KNAP-SG` `0.25`-bit `L_top=175` `plan59` (`944` rows) + `92` `0.1`-bit bottom leaves (`1,036` nodes, `p0_floor=0.001`, **`BA=4.0, D2=2.0, BOOT_ALPHA_G=0.0`**): `mu_min>=501.00`, `p0_max<=0.003977`, `Phi_tree<=0.523327`, `E[runs/log]<=2.097871`, `boot_prob>=8.6241e-17`, `boot_root_bytes<=2^{61.9455}` B `<2^{64}` B, `bbw<=6.1215e23, bbp<=0.011837, bbc<=11.612`, `two_dag<=73.468455`, `two_boot_exp<=73.148660`, **`two_logs<=2^{74.317399970}`**, claim **`<=2^{75.522959055}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64 ld64b` `desc_sieve_hit8` (`34/8+1.26=5.51<=5.983=C_LAT_LEAF+PT_FB_EXC<=5.99`, `tbnz x0,#14,.Lds_fl`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`, live `134.609<=140.0`, exact 12D half-ball chord `>=0.70871*R`)|
|`PAIR_SETUP`|7.7088e7|8,323,000|`univ_pair_setup_p59_ir_int=8,322,133` (`+ls64` `_bareiss_vec_sub2x2_{1..12}`, Möller-Granlund `_bareiss_div_u3d2_inv<=48`, `_bareiss_div_u2d1_inv<=20`, `_bareiss_swap_u2d1/u3d1g2/u3d2f1/u3d2/u4d2=80/126/154/177/228`, `_bareiss_chk_sr_d1/d2=9/12`, 8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC) / `C_LLL_EB=1.56B` (`H-EB3`)|`univ_boot_wc_ir_int=40,692,920,651<=41B`; `H-EB3` `E[lll_ir]<=1.56B` (`4,096` runs `mean=1.0561B, max=1.1087B`; `[0,41B]` envelope `1.5579B<=1.56B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `536` ECM targets)|