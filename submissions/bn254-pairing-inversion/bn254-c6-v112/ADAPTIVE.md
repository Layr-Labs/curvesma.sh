# ADAPTIVE.md: Band-D1 `6D+6D` Descent, Pure k=1 Boole + Wald Zero-Count-Cap `B[0]`-Only 3-Gate Boot (`C_LLL_EB=1.37B`, `BA=4.0`, `D2=4.0`, `[175,96,22,0]`) & `DESCBK`

## 1. Band-D1 `6D+6D` Prefix-Slice Descent, Pure k=1 Boole DAG & Zero-Count-Cap `B[0]`-Only 3-Gate Boot

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` + **92 `0.1`-bit bottom leaves** `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort, zero-count-cap `B[0]`-only** 3-gate boot (Wald, `BA=4.0`, `D2=4.0`, `BOOT_ALPHA_G=0.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `boot=[175,96,22,0], ea=[0,1320]` (`x_EA=59.0`, `n_A=n_B=175.0`, zero `#A`/`#B` caps):

1. **Band-D1 `6D+6D` Prefix-Slice Radial Direct-Apply (`R>=20`, `exact_levels.py::banded_cell_ir`, `verify_band_d1`):**
   - Split `|a|^2+|b|^2<=R^2` (exact half-ball `U[R]` via 5D/6D theta) into `K in {16,24,32,48,64}` shells `S_m=floor(m*R^2/K)` with shell-ordered `b`-list (`E_b=P_6[R^2]`) and `K+1` prefix cursors mod `p` (`1` `b1c_row`/a-vector, covering factor `ak=sum_j Az[j]*P_6[S_{K-j}]/U[R]`).
   - Reuses Band-1 kernels (`list_p1`/`list_b1_p2`/`b1_line`/`b1c_row`/`b1c_apply`/`b1c_big`) on `(2^8,2^{P_1}]` (`P_1 in [22..37]`, RAM `<=2^{62}/16` B) and Band-D2 (`SIEVE_HIT=5.99`) on `(2^{P_1},2^J]`. Includes Rosser-Schoenfeld Mertens remainders (`+0.02/+0.002`, `mertens_16_8=0.68418<=ln(2)+0.02`), full `ak` accounting on `h_1`/`scan`/`zero`/Stage-1 survivors (`Ba=U[n]*(ak*Ai+A9)`), plus `16`-Ir `|a|^2+|b|^2<=R^2` filter before Stage-2 cofactorization (`B0`). `1/p` density declared under **`H5`**, corroborated on 20 real BN254 special-q `(L_q,P)` pairs (mean `1.00016`, `[0.99241,1.00702]`, `0.052s`). Yields **`11.1594` Ir/cell** at `R=103` (`K=48,P_1=34,ak=1.064423,ram=2^{45.6732}` B) and **`11.2270` Ir/cell** at `R=72`.
2. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=502.06>=500`, `p0_max<=0.003968<=0.005`), `tdiv20`:
   - **`H5`/`H5-W`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` + `1/p` incidence on Band-D1 & Band-D2; gated candidates `<=4.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Partition):** `verify_h5c_omitted_incidence()` (`obs/pred_g1<=0.9861`, 500 peeled descents `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). 46 exact `0.1`-bit sub-bins (`part_err=0.0`, `R_f,R_g in [58..70]`, `bot_mu_min>=1897.10`, `bot_p0_max<=0.001054`).
   - Boole + Wald: `Phi_tree<=0.525432<=0.60`, **`E[runs/log]<=2.107176<=2.50`**. **H-ECM/H-SEP:** `min_iv_ratio>=1.0052`.
3. **Zero-Abort Zero-Count-Cap `B[0]`-Only 3-Gate Boot (`[175,96,22,0]`, `ea=[0,1320]`, `D2=4.0`, `sc=2` `KNAP-SG`):**
   - **Uncapped `+ls64` Bareiss LLL (`P(Abort)===0`) & `H-EB3` (`E[lll_ir]<=1.37B`):** Uniform `e in [1,r-1]` runs uncapped `11/40->9/10` Bareiss LLL charging live `+ls64` kernels (`boot_dp.py::bareiss_lll_12d_counted`, WC `39,973,153,212<=40B=C_LLL_WC`). Wald requires only `E[W_1]`; `E[lll_ir]<=1.37B` is declared under `H-EB3` (`4,096` `MT19937` prod runs: `mean=879.95M, std=11.82M, max=923.40M`; Maurer-Pontil `delta=1e-9` `[0,40B]` envelope `1.3693B<=1.37B`).
   - **Zero Post-Selection & Elimination of `H-EB2` (`v=B[0]` Only):** Inspects only `v=B[0]` (`4,028/4,096=98.3398%` primitive; `kept_pairs===0`, `pair_loss===0.0`, `CS<=1.573B` Ir).
   - **Zero `#A`/`#B` Count Restrictions & `4x` Smaller Root RAM:** With `kx=0` (`x_EA=59.0`, retained root `<=2^{56.5288}` B, peak `<=2^{59.5288}` B), `iA=96` (`n_A=n_B=175.0`, `B=None`), and `k_A=22`, any Gate-1 survivor `C_1<=2^{1320}` has all prime factors `>2^{59}`, so `23*59=1,357>1,320` proves **deterministically** `#(p>2^{59})<=22`. Thus `E_use(N)={P_1(N)<=2^{175}, N_{>59}<=2^{1320}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}}` has **ZERO count caps**. Step B (`<=2^{57.997}` Ir, charged `2^{59}`) runs after Gate-3.
   - **Quantitative Extrapolation Basis for `H-EB0` (`D2=4.0`) & `H-EB1` (`BA=4.0`, `BOOT_ALPHA_G=0.0`) (`part='boot_evidence'`, `7/7` PASS):**
     1. *Production `1711`b `B[0]` prime audit through `2^{75}` (`prod_s59_249_audit` + `prod_s20_512_audit` + `4,096` `B[0]` norms):* `249` real `1711`b `B[0]` norms vs `249` random controls factored through `2^{75}` (`div_errs=0, primality_errs=0`): `(2^{20},2^{59}]` count `236` vs `234` (**ratio `1.0085`**), bit-sum `32.673`b vs `31.711`b (**ratio `1.0304`**), bands `(20,28]: 77/81`, `(28,36]: 52/70`, `(36,48]: 76/61`, **`(48,59]` at Gate-1: `31/22` (`1.409x`)**, `(59,75]: 6/14`; `S_(20,59]` tails `>=30b: 1.092x`, `>=50b: 1.211x`, `>=75b: 0.933x`. Plus `prod_s20_512_audit` (`s(16,20]` `0.9783`, tails `1.017..1.667x`) and `4,096` `B[0]` norms (`alpha_emp=-1.2960`, `fm_lb=1.0270`, `fm_nl=1.0806+-0.0180`): zero prime deficit across `(1,2^{59}]`.
     2. *Multi-tower zero-count-cap `m/LB` scaling & direct `H-EB0` G1/G2/G3 survival audit (`u=-3,+5,-15`, `m/LB=5.68 -> 6.18 -> 7.95`, `L_top/LB=2.97`):* Tests exact `E_use` AND exact G1/G2/G3 survival (never dropping non-`L_top` survivors!) vs `psurv512_raw`: `u=-3` (`250` lats, `m/LB=5.68`): `E_use` `16/14.07=1.1371` CI `[0.6187,1.6672]`, `obs/psurv512_raw=[1.025, 0.622, 0.300]`; `u=+5` (`250` lats, `m/LB=6.18`): `11/13.09=0.8403` CI `[0.3906,1.3424]`, `[0.785, 0.410, 0.249]`; `u=-15` (`350` lats, `m/LB=7.95`): `7/7.90=0.8856` CI `[0.2586,1.5526]`, `[0.935, 0.667, 0.285]`. Zero degradation across `m/LB=5.68..7.95`; `obs/psurv512_raw` stays `3.9x..16x` below `D2=4.0`.
     3. *Conservative cushions:* `dp_quadrature_check` (`df96/df192=0.7060..0.7238`, `cont_mc/df96=1.679..1.750`) + `BOOT_ALPHA_G=0.0` (`~1.08x` omitted) place **`BA=4.0` `>=7.2x` below continuous `H1`** (`boot_prob>=4.7721e-17`); `psurv512_hi` + `10`b margin (`>=2.826x`) places **`D2=4.0` `>=11.3x` above continuous `H1`** (`surv_exact_nl=1.0773+-0.0167`, `surv=[3.58e-6, 5.10e-8, 1.08e-10]`). Stress: `BA=8.0` -> `75.765833`, `4x`-surv -> `75.881715`. Production transfer remains explicitly declared under exploratory heuristics `H-EB0`/`H-EB1`.
   - **Exact `0.5`-Bit (`sc=2`) `KNAP-SG`:** Integer DP `floor(2*I)`, `floor(2*tau)`, `B=None` (`boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 ideals + 6 live replays: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Prod Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live, `3,456` candidates gated (`0` fails).
3. **Quadratic Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`50/50` zero-loss, `min_ncols_all50=4`, `min_ncols_28=76`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.37057e-8`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 9)

Band-D1-optimal DP (`lam=2.80e26`) + `sc=2` `KNAP-SG` `0.25`-bit `L_top=175` `plan59` (`944` rows) + `92` bottom leaves (`1,036` nodes, `BA=4.0, D2=4.0, BOOT_ALPHA_G=0.0`, `boot=[175,96,22,0]`, `ea=[0,1320]`): `mu_min>=502.06`, `p0_max<=0.003968`, `bot_mu_min>=1897.10`, `bot_p0_max<=0.001054`, `Phi_tree<=0.525432`, `E[runs/log]<=2.107176`, `boot_prob>=4.7721e-17`, `boot_root_bytes<=2^{59.5288}` B (retained `<=2^{56.5288}` B), `bbw<=6.4413e23, bbp<=0.011667, bbc<=11.612`, `two_dag<=73.543411`, `two_boot_exp<=73.902442`, **`two_logs<=2^{74.734066191}`**, claim **`<=2^{75.602419732}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64 ld64b` `desc_sieve_hit8` (`5.51<=5.983<=5.99`, `9/9` live); Band-D1 (`R>=20`) reuses Band-1 `b1c_row`/`b1c_apply`|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x Citardauq (`0.171875+140/(0.7087*R)` for `R<20`)|
|`PAIR_SETUP`|7.7088e7|8,323,000|`univ_pair_setup_p59_ir_int=8,322,133` (`+ls64` Bareiss 8-stage `9/32->3/4`)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC) / `C_LLL_EB=1.37B` (`H-EB3`)|`univ_boot_wc_ir_int=39,973,153,212<=40B=C_LLL_WC<=41B`; `H-EB3` `E[lll_ir]<=1.37B` (`4,096` `+ls64` runs `mean=879.95M, max=923.40M`; `[0,40B]` envelope `1.3693B<=1.37B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`)|
