# ADAPTIVE.md: Exact 6D+6D Band-1 Stage-4 Descent, Pure k=1 Boole + Wald Zero-Abort `B[0]`-Only 3-Gate Boot (`BA=6.0`, `C_LLL_EB=1.56B`, `BOOT_ALPHA_G=0.0`), `0.25`-Bit `plan59` & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. Zero-Abort `B[0]`-Only 3-Gate Boot, `DESC_B1_6D6D`, `plan59` & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaves** `[54.4,59.0]->54.4`, `t_run=2^{112}` u) with **exact 6D+6D `K=16` Band-1 Stage-4 sieving (`DESC_B1_6D6D_ON=True`)**, wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only** 3-gate boot (Wald, **conservative `BA=6.0`** — `3x` stricter than `BA=2.0` and `1.5x` stricter than `BA=4.0`, **zero boot Murphy-alpha credit `BOOT_ALPHA_G=0.0`**), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,13,1], ea=[2,1320]` (`x_EA=61.4167`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`) & Exact 6D+6D `K=16` Band-1 Sieve (`DESC_B1_6D6D_ON=True`):** 1,036 nodes (`mu_min>=500.51>=500`, `p0_max<=0.003981<=0.005`), pre/post-norm gates, `tdiv20`:
   - **6D+6D Stage-4 Band-1 Sieve (`fd_bounds.py::desc_b1_6d6d_cost`, `verify_desc_b1_6d6d`):** Splits Euclidean `B_{12}^+(R)` into `x=(a,b) in Z^6 x Z^6` (`||a||^2+||b||^2<=R^2`, `U[R]=(sum dp6[m]*P6[R^2-m]-1)/2` verified exact across all 116 radii `R in [2..117]`, `0` errs) over `K=16` unbroken 6D balls `B_6(r_k)` (`ov<=1.2081`, `|B_6(r_k)|<=2^{43.59}` B `<<2^{64}` B). Reuses live-emulated `list_p1`/`list_b1_p2` (`5.78`), `b1c_row` (`21.15+16` tail), and `256x b1_apply` (`1.251`) on `[2^8,2^{P_1}]` (`P_1 in [24..35]`, storage `<=2^{78.06}` B `<<2^{94}` B, `<=1,092,189<<2^{27}` existing list nodes), explicitly charging line starts, bucket prefix/zero, TTBR/node attach, `+0.01` Mertens slack, `ov*(SCAN+ZERO)`, Citardauq bound, and full `Ed*PAIR_SETUP`; live brute-force parity verified across `25,880` hits (`0` errs, `0` OOB).
   - **`H5`/`H5-W`/`H5-C`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, gated candidates `<=2.0*psurv512_hi`, `G_HI_ONE_ON=True` (`obs/pred_g1<=0.9861`, `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`), `BOT_SUBBINS_ON=True` (`46` exact `0.1`-bit sub-bins, `part_err=0.00e+00`, `bot_mu_min>=1559.55`, `bot_p0_max<=0.001281`). Boole + Wald: `Phi_tree<=0.532624<=0.60`, **`E[runs/log]<=2.139602<=2.50`**. **H-ECM/H-SEP:** `536` targets / `550,764` intervals (`min_iv_ratio=1.005293`).
2. **Zero-Abort `B[0]`-Only 3-Gate Boot (`[175,91,13,1]`, `KNAP-SG`, `sc=2`, Zero `H-EB2`, Zero LLL Abort, `BA=6.0`):**
   - **Uncapped Bareiss LLL (`P(Abort)===0`) & `C_LLL_EB=1.56B` (`H-EB3`):** Uncapped `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40,692,920,651`). Wald's identity needs only an upper bound on mean trial work `E[W_1]` (no independence of work and success); `E[lll_ir]<=1.56B` is declared inside `H-EB3`, backed by `4,096` MT19937 runs (`mean=1,056,116,551.3`, `std=14,242,570.7`, `max=1,108,732,594`; Maurer-Pontil `delta=1e-9` `[0,41B]` i.i.d.-surrogate diagnostic envelope `1,557,899,463.3<=1.56B`).
   - **Zero Post-Selection & Elimination of `H-EB2` (`v=B[0]` Only):** Inspects exclusively `v=B[0]` (`4,028/4,096=98.3398%` primitive; skips `68` non-primitive lattices), eliminating `H-EB2` (`kept_pairs===0`, `boot_dp_pair_loss===0.0`), `CS=1,762,375,232<=1.763B`, `E[W_trial]<=2^{32.02}` Ir.
   - **3-Gate Cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`):** Gate-1 (`<=1320` at `x_EA=61.4167`), 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` (`88.0`b) and `(60,640.0)` (`131.5`b), final ECM to `n_A=168.9583` (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), Step B (`<=2^{58.074}` Ir, charged `2^{59}` Ir) deferred past Gate-3.
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` Eliminated):**
     - **`H-EB0`/`H-EB0-3G`:** `2.0*psurv512_hi` + `fd_bounds.py::joint_u2`/`df_sg` (`boot_2gate_mono=True`, `boot_dp_surv_exact_nl=1.0727+-0.0150`, `boot_dp_surv_margin=2.7912>=1.0`).
     - **`H-EB1` (`BA=6.0`, `BOOT_ALPHA_G=0.0`):** On exact `E_use(N):={P_1(N)<=2^{175}, N_{>61.4167}<=2^{1320}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}, #A(N)<=13, #B(N)<=1}`, declares `P(E_use(N))>=(1/BA)*P_df_sg(E_use;m)` at conservative `BA=6.0` (`BOOT_ALPHA_G=0.0`, discarding `+1.296`b small-prime excess; `H-SM` governs rank only; declared exploratory heuristic, not a production-transfer proof).
     - **`H-EB3` & Multi-Regime Corroboration (`part='boot_evidence'`):**
       1. *4,096 production `B[0]` lattices:* `mean_s16=16.4681+-0.1817` (`alpha_emp=-1.2960`), `fm=1.0815+-0.0182` (`3SE LB=1.0270`), `fm_nl=1.0768+-0.0165` (`3SE LB=1.0273`), `boot_prob>=5.7494e-17` (`+-3SE`), `2x` stress (`BA=12.0`)->`75.770232`, `4x`-surv->`75.850248`; `prod_lll_eb_replay` `0` errs.
       2. *Direct `1711`-bit `s(16,20]` audit (`prod_s20_512_audit`, `498/512` primitive, `0` errs):* `s(16,20]: 4.4929+-0.4221` vs `4.5926+-0.3816` (`ratio=0.9783`), smooth-tail survival `1.017..1.667x` (`t=15..55`), corroborating `p<=2^{20}` only.
       3. *Enlarged miniature corroboration (`boot_mini5a/5b` `14,784` lats `0` errs; `matched_3g_accept_audit` zero-abort `B[0]`-only exact `E_use`):* `boot_mini5a/5b` `6/6` ratios `>=0.6307`. Matched `E_use` (`R_<=13,S_<=1`): `u=-3` (`900` lats: `obs=40, ctrl=43, mod=45.27, obs/mod=0.8837`, 95% CI `[0.6265,1.1557]`, gate `[1.185,0.880,0.930]`, `cap_A<=2` `0.725` vs `0.721`); `u=+5` (`1,500` lats: `obs=38, ctrl=41, mod=42.12, obs/mod=0.9022`, 95% CI `[0.6338,1.1940]`, gate `[0.777,0.888,0.927]`, `cap_A<=2` `0.474` vs `0.463`), both 95% CI LBs `>3.7x` above `1/BA=0.1667` (miniature regime only; `dp_quadrature_check`: `df96/df192=0.7125..0.7316`, `cont_mc/df96=1.928..2.116`, quadrature only).
   - **Exact `0.5`-Bit (`sc=2`) `KNAP-SG`:** `verify_boot_gate_knapsack_sg`, `boot_gate_knapsack_ok=True`.

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (50/50 zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 8)

2-zone Lagrangian DP + exact `sc=2` `KNAP-SG` `0.25`-bit `L_top=175` `plan59` (`944` rows) + `92` `0.1`-bit bottom leaves (`1,036` nodes, `p0_floor=0.001`, **`DESC_B1_6D6D_ON=True, BA=6.0, D2=2.0, BOOT_ALPHA_G=0.0`**): `mu_min>=500.51`, `p0_max<=0.003981`, `Phi_tree<=0.532624`, `E[runs/log]<=2.139602`, `boot_prob>=5.7494e-17`, `boot_root_bytes<=2^{61.9455}` B `<2^{64}` B, `bbw<=7.1443e23, bbp<=0.012184, bbc<=11.612`, **`two_logs<=2^{74.726569337}`**, claim **`<=2^{75.623368374}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`desc_sieve_hit8` (`5.51<=5.983<=5.99`, Band-2 `[2^{P_1},2^J]`); Band-1 `[2^8,2^{P_1}]` uses 6D+6D `b1_apply` (`1.251`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`, 12D chord `>=0.70871*R`)|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC) / `1.56B` (`H-EB3`)|`univ_boot_wc_ir_int=40,692,920,651<=41B`; 4,096 runs `mean=1.0561B`, `[0,41B]` envelope `1.5579B<=1.56B`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `536` ECM targets)|
