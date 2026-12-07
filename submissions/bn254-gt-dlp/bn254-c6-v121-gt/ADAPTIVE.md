# ADAPTIVE.md: Pure k=1 Boole + Wald Zero-Abort Uncapped `B[0]`-Only 3-Gate Boot (`C_LLL_EB=0.82B`, `BA=8.0`) & Proved `DESCBK`

## 1. Pure k=1 Boole + Wald i.i.d. Zero-Abort Uncapped `B[0]`-Only 3-Gate Boot & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + 92 `0.1`-bit bottom leaves `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` zero-abort uncapped fixed-threshold `B[0]`-only 3-gate boot (single-trial Wald, **`BA=8.0`**, `BOOT_ALPHA_G=0.0`, `MONIC_M1` `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`, `D2=2.0`, `boot=[175,96,22,0], ea=[0,1340]`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=501.00>=500`, `p0_max<=0.003977<=0.005`), `tdiv20`, `DESC_B1_6D6D_ON` (`116/116` radii, `414` live hits `0` errs, `max_stor_log2=78.06`, `max_lnodes=1,092,189<2^{27}`). `H5`: `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`; `H5-W`: `<=2.0*psurv512_hi`; `H5-C`: `G_HI_ONE_ON=True` on `[54.4,59.0]`, 46 exact `0.1`-bit sub-bins (`part_err=0.00`, `bot_mu_min>=1857.82`, `bot_p0_max<=0.001076`). Boole + Wald: **`Phi_tree<=0.522592<=0.60`**, **`E[runs/log]<=2.094641<=2.50`**. `H-ECM`/`H-SEP`: `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`).
2. **Zero-Abort Uncapped Fixed-Threshold `B[0]`-Only 3-Gate Boot (`[175,96,22,0]`, `sc=2` `KNAP-SG`, Zero `H-EB2`):**
   - **Uncapped `+ls64` 2x8 Hensel Bareiss LLL (`P(Abort)===0`) & `H-EB3` (`E[lll_ir]<=0.82B`):** Uncapped `11/40->9/10` `+ls64` Bareiss LLL using verified `bareiss_addmul2x8_ls64` (`85/16`) + 2-limb Hensel exact division `_exdv8` (`WC FIX_LLL=31.2B>=31,174,551,370`). Single-trial Wald requires only an upper bound on `E[W_1]`; `E[lll_ir]<=0.82B=C_LLL_EB` is declared inside `H-EB3`, backed by **`N=12,288` production runs** stored as conservative `uint8` `500,000`-Ir ceilings (`ir_ub>=ir_exact`, `0` replay errs on `[0,8192]`; `mean_ub=690,711,688.1`, `std_ub=9,015,660.9`, `max_ub=724,378,843`; `[0,31.2B]` `delta=1e-9` surrogate envelope `818,135,393.6<=0.82B`). Exclusively `v=B[0]` (`4,028/4,096` primitive) eliminates `H-EB2` (`pair_loss===0.0`), giving `CS=1,022,375,232<=1.023B` Ir and `E[W_trial]<=2^{31.6433}` Ir.
   - **Uncapped Fixed-Threshold 3-Gate Cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`, Zero Quota Truncation):** Each i.i.d. fresh-`e` trial runs Gate-1 (`<=1340` at `x_EA=59.0` => `#A<=22,#B==0`), forwarding **every** survivor (`100%` retention, no batch quota) through Gate-2 `(24,1100.0)` (`88.0`b), Gate-3 `(60,640.0)` (`131.5`b), final ECM (`175`b), and deferred Step B (`<=2^{57.989}`, charged `2^{59}`). Single-trial Wald (`E[sum W_t]=E[T]*E[W_1]`) matches `evaluate_descent` and `matched_3g_accept_audit` verbatim: cascade ECM cost is bounded by `sum_g (2.0*surv_g)*C_ECM_g` under `H-EB0` (`D2=2.0`), with zero selection loss on `E[T]=1/P(E_use)`.
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` Eliminated):**
     - **`H-EB0`/`H-EB0-3G` (`D2=2.0`):** `P(cof_g<=tau_g)<=2.0*surv_g` (`2.0*psurv512_hi` + `joint_u2`/`df_sg`, `boot_2gate_mono=True`, `boot_dp_surv_exact_nl=1.0754+-0.0159`, `boot_dp_surv_margin=2.7963>=1.0`, `u1_gate1_tails<=1.75`, `mini_3g` `gate_surv<=1.263<2.0`; `claim_if_boot_survivors_x4=75.979715`).
     - **`H-EB1` (`BA=8.0`, `BOOT_ALPHA_G=0.0`):** `E_use(N):={P_1(N)<=2^{175}, N_{>59.0}<=2^{1340}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}}`. Declared heuristic `P(E_use(N))>=(1/8)*P_df_sg(E_use;m)` (`exploratory-v1`, not an analytic theorem; discarding `+1.296`b local excess adds `~2.46x` -> `~19.7x` effective cushion; `claim_if_boot_charge_16=75.820337`). `part="boot_evidence"` (`6/6` PASS in `6.1s`, zero hard-coded counts) corroborates three live axes:
       1. **`prod_p59_p88_80_witness_audit` (`0` errs):** Reconstructs all `80` `1711`-bit `B[0]` vectors (`76` prim) live via `H_{e_j}`, checks live LLL on `[0]` and `boot_s16.b85` on all `80`, and verifies **`68` `(2^{24},2^{59}]` primes** vs Mertens `68.36` (**`0.9947x`**, bands `33/30.82=1.071x`, `22/21.86=1.006x`, `13/15.68=0.829x`, bits `2,544.0/2,660.0=0.9564x`, `corr=-0.0288`) **+ `7` Gate-2 `(2^{59},2^{88}]` primes to `76.49`b** (`[59.41,59.44,62.23,62.25,66.31,66.44,76.49]`, **`3/3` `>2^{64}` Pocklington-proved** `a=2, F^2>p`, all `q<2^{64}`).
       2. **`prod_s24_4096_audit` (`0` errs):** ALL `4,028/4,096` `1711`-bit `B[0]` norms `p<=2^{24}`: `s16=1.0543x`, `s(16,20]=1.0166x`, `s(20,24]=0.9603x`, `s(0,24]=1.0321x`; `|corr|<=0.0134`; quartiles `0.0745..0.0814`; `u1_gate1_tails` to `4.5*LB`; conditional `E[s(16,24]|s16>=t]=0.9546..1.1719x`, `P(>=16|s16>=t)=0.9909..1.0693x` (`boot_prob>=3.7074e-17`).
       3. **Exact-Ratio Miniatures & Quadrature (`boot_mini5a/5b` `14,784` lats; `mini_3g_iid_m3/p5`; `dp_quadrature_check`):** `u=-3` (`300` lats: `11/8.86=1.2417`, `obs/ctrl=1.000`, CI `[0.5708,2.0320]`, conditional `11/46=0.2391` vs `11/42=0.2619`, `0.9130x`); `u=+5` (`400` lats: `8/11.55=0.6927`, `obs/ctrl=1.000`, CI `[0.2597,1.2066]`), both `>1/8=0.125` (`4.6x`/`2.1x` CI margin, miniature regime only); `df96/df192=0.70268..0.72175`, `cont_mc/df96=1.789..1.897` (quadrature only).

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS) & Stage-3 L-LA

- `MONIC_M1` `u=5`: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`; 24 sq + 24 boot 12D lattices reduced live; quadratic towers `u=13, 2` (`0/224` zeros, `pooled_oe_fail=0.7935<0.85`).
- Zero-skip `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387`, `50/50` zero-loss, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, peel `exc_crit=0.037352<0.0387`) feeds unmodified `M` to `M_gram` (`main_matrix<=1.04163e-8`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3274}` B).

## 3. Plan-Dependent Numbers & Proved `DESCBK` (`part='descbk'`)

`1,036` nodes (`BA=8.0`, `BOOT_ALPHA_G=0.0`): `mu_min>=501.00`, `p0_max<=0.003977`, `Phi_tree<=0.522592`, `E[runs/log]<=2.094641`, `boot_prob>=3.7074e-17`, `boot_root_bytes<=2^{59.5289}` B, `bbw<=7.720e23, bbp<=0.011735, bbc<=11.612`, **`two_logs<=2^{74.886103448}`**, claim **`<=2^{75.649721515}`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64` `desc_sieve_hit8` (`5.51<=5.99`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|`desc_scan8_u8`, `desc_zero16`, Citardauq `_desc_bound_q2_line8`|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (8-stage Bareiss)|
|`IDEAL`|2^26|2^24|`16,602,300<16,777,216`|
|`FIX_LLL`|2^40|31.2B (WC) / `C_LLL_EB=0.82B`|`+ls64` 2x8 Hensel `_exdv8`: WC `31,174,551,370<=31.2B`; `12,288`-run envelope `818.14M<=0.82B`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `525` ECM targets)|
