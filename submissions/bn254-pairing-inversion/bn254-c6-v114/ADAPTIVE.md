# ADAPTIVE.md: Band-D1 `6D+6D` Descent, Pure k=1 Boole + Wald Zero-Count-Cap `B[0]`-Only 3-Gate Boot (`C_LLL_EB=1.37B`, `BA=4.0`, `D2=4.0`, `[175,96,22,0]`) & `DESCBK`

## 1. Band-D1 `6D+6D` Descent, Pure k=1 Boole DAG & Zero-Count-Cap `B[0]`-Only 3-Gate Boot

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` + **92 `0.1`-bit bottom leaves** `[54.4,59.0]->54.4`, `t_run=2^{112}` u) in unbounded i.i.d. fresh-`e` **zero-abort, zero-count-cap `B[0]`-only** 3-gate boot (Wald, `BA=4.0`, `D2=4.0`, `BOOT_ALPHA_G=0.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `boot=[175,96,22,0], ea=[0,1320]` (`x_EA=59.0`, `n_A=n_B=175.0`, zero `#A`/`#B` caps):

1. **Band-D1 `6D+6D` Prefix-Slice (`R>=20`, `exact_levels.py::banded_cell_ir`, `verify_band_d1`):** Partition `|a|^2+|b|^2<=R^2` (5D/6D theta) into `K in {16..64}` shells `S_m=floor(m*R^2/K)` with shell-ordered `b`-list (`E_b=P_6[R^2]`) and `K+1` prefix cursors (`ak=sum_j Az[j]*P_6[S_{K-j}]/U[R]`). Band-D1 (`(2^8,2^{P_1}]`, `P_1 in [22..37]`, RAM `<=2^{62}/16` B) reuses Band-1 kernels (`list_p1/list_b1_p2/b1_line/b1c_row/b1c_apply/b1c_big`); Band-D2 (`(2^{P_1},2^J]`) uses `SIEVE_HIT=5.99`. Includes Rosser-Schoenfeld Mertens (`+0.02/+0.002`, `mertens_16_8=0.68418<=ln(2)+0.02`), full `ak` accounting (`Ba=U[n]*(ak*Ai+A9)`), + `16`-Ir `|a|^2+|b|^2<=R^2` filter. `1/p` density under **`H5`**, corroborated on 20 real special-q `(L_q,P)` pairs (`mean=1.00016`, `[0.99241,1.00702]`). **`11.1594` Ir/cell** at `R=103` (`K=48,P_1=34,ak=1.064423,ram=2^{45.6732}` B), **`11.2270`** at `R=72`.
2. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=502.06`, `p0_max<=0.003968`), `tdiv20`:
   - **`H5`/`H5-W`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` + `1/p` incidence; gated candidates `<=4.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Partition):** `verify_h5c_omitted_incidence()` (`obs/pred_g1<=0.9861`, 500 descents `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). 46 `0.1`-bit sub-bins (`part_err=0.0`, `R_f,R_g in [58..70]`, `bot_mu_min>=1897.10`, `bot_p0_max<=0.001054`).
   - Boole+Wald: `Phi_tree<=0.525432<=0.60`, **`E[runs/log]<=2.107176<=2.50`**. **H-ECM/H-SEP:** `min_iv_ratio>=1.0052`.
3. **Zero-Abort Zero-Count-Cap `B[0]`-Only 3-Gate Boot (`[175,96,22,0]`, `ea=[0,1320]`, `D2=4.0`, `sc=2` `KNAP-SG`):**
   - **Uncapped `+ls64` Bareiss LLL (`P(Abort)===0`) & `H-EB3` (`E[lll_ir]<=1.37B`):** Uniform `e in [1,r-1]` runs uncapped `11/40->9/10` Bareiss LLL (`boot_dp.py::bareiss_lll_12d_counted`, WC `39,973,153,212<=40B=C_LLL_WC`). Wald needs only `E[W_1]`; `E[lll_ir]<=1.37B` under `H-EB3` (`4,096` prod runs: `mean=879.95M, std=11.82M, max=923.40M`; Maurer-Pontil `delta=1e-9` `[0,40B]` envelope `1.3693B<=1.37B`).
   - **Elimination of `H-EB2` (`v=B[0]` Only):** Inspects only `v=B[0]` (`4,028/4,096=98.3398%` primitive; `kept_pairs===0`, `pair_loss===0.0`, `CS<=1.573B` Ir).
   - **Zero `#A`/`#B` Count Caps & `4x` Smaller Root RAM:** `kx=0` (`x_EA=59.0`, retained root `<=2^{56.5288}` B, peak `<=2^{59.5288}` B), `iA=96` (`n_A=n_B=175.0`, `B=None`), `k_A=22`: every Gate-1 survivor `C_1<=2^{1320}` has all factors `>2^{59}`, and `23*59=1,357>1,320` proves **deterministically** `#(p>2^{59})<=22`. Thus `E_use(N)={P_1(N)<=2^{175}, N_{>59}<=2^{1320}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}}` has **ZERO count caps**. Step B (`<=2^{57.997}` Ir, charged `2^{59}`) runs after Gate-3.
   - **Extrapolation Basis for `H-EB0` (`D2=4.0`) & `H-EB1` (`BA=4.0`, `BOOT_ALPHA_G=0.0`) (`part='boot_evidence'`, `9/9` PASS, `<8s`):**
     1. *Prod `m/LB=29.0` `1711`b `B[0]` prime/MGF/independence audit:* `249` `1711`b `B[0]` norms vs `249` controls through `2^{75}` (`div_errs=primality_errs=0`): `(2^{20},2^{59}]` count `236/234=1.0085`, bit-sum `32.673/31.711=1.0304`, Gate-1 `(48,59]` `31/22=1.409x`, saddle-point MGF `E[exp(theta*S_(20,59])]` `prod/rand=0.9922/0.9376/0.8607` (`theta=0.01/0.02/0.03`), inter-band `Corr(S_[2,20],S_(20,59])=+0.0279`, `Corr(S_(20,40],S_(40,59])=-0.0622` (rand `+0.0256`), `Corr(S_(20,59],S_(59,75])=+0.1083` (rand `-0.0641`). `4,028` prod `B[0]` norms: `S_{<=16}>=30b/40b` `1.085x/1.189x`, MGF `theta=0.03/0.05/0.08` `1.0217/1.0269/1.0058`; `512`-lat `s(16,20]=0.9783`.
     2. *3-tower `E_use` (`u=-3,+5,-15`, `m/LB=5.69..7.95`) & 5-tower `H-EB0` G1–G3 gate-survival (`u=-3,+5,-15,-31,-127`, `m/LB=5.69..13.94`, `L_top/LB=2.97`):* Complete factorization verified by deterministic 7-base MR `<2^{64}` & 24-base strong PRP `>=2^{64}` (`unresolved_composites=0`, `prod_errs=0`, `mr24_errs=0`, `G_lo==G_hi`): `u=-3` (`150, m/LB=5.69`, full mode): `E_use=11/8.42=1.3057` CI `[0.5985,1.9830]`, `G1..3/psurv512=[0.984,0.552,0.344]`; `u=+5` (`160, 6.17`, full): `8/8.54=0.9364` CI `[0.3532,1.5067]`, `[0.686,0.456,0.278]`; `u=-15` (`250, 7.95`, full): `6/5.66=1.0606` CI `[0.3506,1.9975]`, `[0.986,0.729,0.398]`; rare-regime gate-survival-only (`audit_mode='gate_survival_only_rare_regime'`, null `E_use` CIs): `u=-31` (`120, 10.50`, `E_use=0/0.13`): `G1..3=[10,2,0]` (`ctrl=[8,1,0]`), `[1.017,0.616,0.0]`; `u=-127` (`120, 13.94`, `E_use=0/0.01`): `[5,1,0]` (`ctrl=[6,0,0]`), `[0.808,1.019,0.0]`. Zero degradation across `m/LB=5.69..13.94`; all `obs/psurv512_raw<=1.019 << 4.0=D2`.
     3. *Cushions:* `dp_quadrature_check` (`df96/df192=0.7060..0.7238`, `cont_mc/df96=1.679..1.750`) + `BOOT_ALPHA_G=0.0` place **`BA=4.0` `>=7.2x` below continuous `H1`** (`boot_prob>=4.7721e-17`); `psurv512_hi` + `10`b margin (`>=2.826x`) places **`D2=4.0` `>=11.3x` above continuous `H1`** (`surv_exact_nl=1.0773+-0.0167`, `surv=[3.58e-6, 5.10e-8, 1.08e-10]`). Stress: `BA=8.0` -> `75.765833`, `4x`-surv -> `75.881715`. Production transfer remains explicitly declared under exploratory heuristics `H-EB0`/`H-EB1`.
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
