# ADAPTIVE.md: Pure k=1 Boole + Wald Zero-Abort `B[0]`-Only Count-Cap-Free 3-Gate Boot (`C_LLL_EB=0.85B`, `BA=6.0`) & Proved `DESCBK`

## 1. Pure k=1 Boole + Wald i.i.d. Zero-Abort `B[0]`-Only 3-Gate Boot & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + 92 `0.1`-bit bottom leaves `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` zero-abort `B[0]`-only 3-gate boot (Wald, `BA=6.0`, `BOOT_ALPHA_G=0.0`, `MONIC_M1` `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`, `2.0*psurv512_hi`, `boot=[175,96,22,0], ea=[0,1340]`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=500.67>=500`, `p0_max<=0.003979<=0.005`), `tdiv20`, `DESC_B1_6D6D_ON` (`116/116` radii, `414` live hits `0` errs, `max_stor_log2=78.06`, `max_lnodes=1,092,189<2^{27}`). `H5`: `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`; `H5-W`: `<=2.0*psurv512_hi`; `H5-C`: `G_HI_ONE_ON=True` on `[54.4,59.0]`, 46 exact `0.1`-bit sub-bins (`part_err=0.00`, `bot_mu_min>=1782.79`, `bot_p0_max<=0.001121`). Boole + Wald: `Phi_tree<=0.550742<=0.60`, **`E[runs/log]<=2.225888<=2.50`**. `H-ECM`/`H-SEP`: `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`).
2. **Zero-Abort `B[0]`-Only Zero-Count-Cap 3-Gate Boot (`[175,96,22,0]`, `sc=2` `KNAP-SG`, Zero `H-EB2`):**
   - **Uncapped `+ls64` 2x8 Bareiss LLL (`P(Abort)===0`) & `H-EB3` (`E[lll_ir]<=0.85B`):** Uncapped `11/40->9/10` `+ls64` Bareiss LLL (`85/16+47/8+17/8`; WC `FIX_LLL=31.9B>=31,891,722,879`). Wald requires only an upper bound on `E[W_1]`; `E[lll_ir]<=0.85B=C_LLL_EB` is declared inside `H-EB3`, backed by **`N=12,288` production runs** stored as conservative `uint8` `500,000`-Ir ceilings (`ir_ub>=ir_exact`, `0` replay errs on `[0,8192]`; `mean_ub=714,653,293.8`, `std_ub=9,344,704.2`, `max_ub=749,907,200`; `[0,31.9B]` `delta=1e-9` surrogate envelope `844,943,348.9<=0.85B`). Exclusively `v=B[0]` (`4,028/4,096` primitive) eliminates `H-EB2` (`pair_loss===0.0`), giving `CS=1,052,375,232<=1.053B` Ir and `E[W_trial]<=2^{31.6562}` Ir.
   - **3-Gate Cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`):** Gate-1 (`<=1340` at `x_EA=59.0` => `#A<=22, #B==0`), 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` (`88.0`b) and `(60,640.0)` (`131.5`b), final ECM to `175`b, deferred Step B (`<=2^{57.997}`, charged `2^{59}`).
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` Eliminated):**
     - `H-EB0`/`H-EB0-3G`: `2.0*psurv512_hi` + `joint_u2`/`df_sg` (`boot_2gate_mono=True`, `boot_dp_surv_exact_nl=1.0727+-0.0150`, `boot_dp_surv_margin=2.7912>=1.0`).
     - **`H-EB1` (`BA=6.0`, `BOOT_ALPHA_G=0.0`):** `E_use(N):={P_1(N)<=2^{175}, N_{>59.0}<=2^{1340}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}}`. Declared exploratory heuristic `P(E_use(N))>=(1/6)*P_df_sg(E_use;m)` (not an analytic theorem). Structurally, `B[0]` is chosen solely by Archimedean Gram norm on `Lambda_e` (`det=p^6~2^{1522} > 2^{1340}`), with zero `p`-adic post-selection. `part="boot_evidence"` (`6/6` PASS in `6.0s`, zero hard-coded counts) corroborates three live axes:
       1. **`prod_p59_48_witness_audit` (`0.21s`, `0` errs):** Reconstructs all `48` production `B[0]` vectors (`45` primitive) live from `a[:6]` via `H_{e_j}`, checks live LLL match on `[0]` and `boot_s16.b85` on all `48`, and verifies `M._isp(p)` and `N_j % p == 0` for **`37` prime divisors in `(2^{24},2^{59}]`** up to `58.77`b (unforgeable lower bound vs exact Mertens `40.48`): `(2^{24},2^{36}]=17/18.25=0.932x`, `(2^{36},2^{48}]=11/12.95=0.850x`, `(2^{48},2^{59}]=9/9.29=0.969x`, total `37/40.48=0.9141x`, bits `1,422.5/1,575.0=0.9032x`, `corr(s24,s(24,59])=+0.0466`.
       2. **`prod_s24_4096_audit` (`0` replay errs):** ALL `4,028/4,096` production `1711`-bit `B[0]` norms up to `2^{24}`: `s16=1.0543x`, `s(16,20]=1.0166x`, `s(20,24]=0.9603x`, `s(0,24]=1.0321x`; `|corr|<=0.0134`; 4-quartile decoupling (`0.0745..0.0814`); live conditional `E[s(16,24]|s16>=t]=0.9546..1.1719x`, `P(s(16,24]>=16|s16>=t)=0.9909..1.0693x` (`fm_lb=1.0270`, `nl_lb=1.0273`, `boot_prob>=4.9433e-17`).
       3. **Exact-Ratio Live Miniatures & Quadrature (`boot_mini5a/5b` `14,784` lats; `mini_3g_iid_m3/p5`; `dp_quadrature_check`):** `u=-3` (`300` lats: `11/8.86=1.2417`, `obs/ctrl=1.000`, 95% CI `[0.5708,2.0320]`, live conditional `P(3g|P_1<=2^{L_top})=11/46=0.2391` vs ctrl `11/42=0.2619`, ratio `0.9130`); `u=+5` (`400` lats: `8/11.55=0.6927`, `obs/ctrl=1.000`, 95% CI `[0.2597,1.2066]`), both `>1/6=0.1667` (miniature regime only); `df96/df192=0.70268..0.72175`, `cont_mc/df96=1.789..1.897` (quadrature only).

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS) & Stage-3 L-LA

- `MONIC_M1` `u=5`: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`; 24 sq + 24 boot 12D lattices reduced live; quadratic towers `u=13, 2` (`0/224` zeros, `pooled_oe_fail=0.7935<0.85`).
- Zero-skip `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387`, `50/50` zero-loss, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, peel `exc_crit=0.037352<0.0387`) feeds unmodified `M` to `M_gram` (`main_matrix<=1.04163e-8`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3274}` B).

## 3. Plan-Dependent Numbers & Proved `DESCBK` (`part='descbk'`)

`1,036` nodes (`lam=1.9e26`, `BA=6.0`, `BOOT_ALPHA_G=0.0`): `mu_min>=500.67`, `p0_max<=0.003979`, `Phi_tree<=0.550742`, `E[runs/log]<=2.225888`, `boot_prob>=4.9433e-17`, `boot_root_bytes<=2^{59.5289}` B, `bbw<=7.410e23, bbp<=0.011891, bbc<=11.612`, **`two_logs<=2^{74.695898025}`**, claim **`<=2^{75.608193832}`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64` `desc_sieve_hit8` (`5.51<=5.99`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|`desc_scan8_u8`, `desc_zero16`, Citardauq `_desc_bound_q2_line8`|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (8-stage Bareiss)|
|`IDEAL`|2^26|2^24|`16,602,300<16,777,216`|
|`FIX_LLL`|2^40|31.9B (WC) / `C_LLL_EB=0.85B`|`+ls64` `85/16+47/8+17/8`: WC `31,891,722,879<=31.9B`; `12,288`-run envelope `844.94M<=0.85B`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `525` ECM targets)|
