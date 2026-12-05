# ADAPTIVE.md: Pure `k=1` Boole + Wald 3-Gate Boot (`R=72, Ct=54.4`), Cauchy-Binet Gram L-LA (`(65.0,65.0), exc=0.0320, W=14`) & Proved `DESCBK`

## 1. Pure `k=1` Boole + Wald 3-Gate `12D` Boot (`G_HI_ONE_ON=True`)

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, 250 nodes: 248-row 1-bit `plan59` over `cells[2..117]` + `2` `(54.4,59.0)` `R=72` bottom nodes, `t_run=2^{112}` u) wrapped in i.i.d. fresh-`e` 3-gate boot (Wald), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]` (`x_EA=61.3958`):
1. **Descent Premises (`H5, H5-W, H5-C, H-ECM, H-SEP`):**
   - `H5`: `Pr[empty]<=max(0.001,(1+0.5*mu)^{-1})`, `mu_min>=504.60>=500`, `p0_max<=0.003948<=0.005`, `p_node_abort=p_repeat_loss=p_descent_fail=0.0`, shared-prime `<=3.9989e-10` in `FIX-U`. `H5-W`: `2.0*psurv512_hi` (`D2=2.0`).
   - `H5-C`: `G_HI_ONE_ON=True` sets `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` (zero `peel_h` dependence). `verify_h5c_omitted_incidence()` benchmarks `f_{G=1}` on 6 exhaustive smooth regimes (`B in {128,256}, N=2^{16}..2^{20}`, `<=65,587` ints: `obs/pred_g1<=0.9861<1.0`) & 500 live special-`q` descents after peeling (`799->707` rels, `92` purged: `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`, `obs_all=0.1720`, ratio `0.6755<1.0`).
   - Boole/Wald: `Phi_tree<=0.514187<=0.52` (`c_det_one<=442.17`); **`E[runs/log]<=2.058404<=2.10`**.
2. **Wald 3-Gate `12D` Boot (`boot=[174,87,13,1], ea=[2,1340]`):** Uniform `e in [0,r-1]`, 12D Bareiss LLL (`11/40->9/10`, `40,692,920,651<=41B=FIX_LLL`), `O_K`-primitive distinct-`|N_g|` vectors (`86.012` mean, `K_min=62`, `256` lattices, `CV_E=0.0875, CV_W=0.0727`), 3-gate EA (`1340`, `88.9479/1090`, `130.875/620`, `n_A=163.21875`, `n_B=174.0`). DF root `<=2^{58.9246}` B (peak `<=2^{61.9246}` B); Step B `<=2^{58.073}` Ir (charged `2^{59}` Ir). `H-EB0..3G`: `BA=2.0`, pair loss `1.160e-4`, `boot_mini5a/5b.b94` (`14,784` lattices, `0` mismatches: `6/6` point `>=0.6307>>0.50`, `5/6` 95% CI LB `>=0.5260>=0.50`, 29-event `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`), `boot_prob>=8.8518e-15` (`BA=4.0`->`75.962868`, `4x`-surv->`76.036221`), `KNAP-3G` (`boot_gate_knapsack_ok=True`).

## 2. Diagnostics (`part="diagnostics"`, `7/7` PASS, `<300 MB` RSS)

1. `MONIC_M1` mini (`u=5, p=27631, r=27481`): 100 matched-`q` ideals (`q>1024`) + 6 live replays.
2. 24 special-`q` + 24 boot 12D lattices: Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. Quadratic towers (`u=13, 2`): `0/224` zeros (`u=13`), 64 strict-`k=1` + 9,870-root set (`u=2`, `strict_k1_zero_retry_protocol=True`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA (`(65.0,65.0), exc=0.0320, W=14`) & Plan Summary

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (calibration means `nf=365.05, ng=460.18`; operating ledger means `nf_rel=364.25, ng_rel=459.99`; **50/50** zero-loss, `min_ncols_28=78>=50`, `beta=2.853`, `rel_fit_err=0.1075<0.15`, `exc_crit=0.029771<0.0320`, `NU_SW_CAP=NU_L_CAP=2.70e-6` [`2^{28}` max `2.3320e-6`, margin `1.158`], `K5_CAP=10.80` [max `9.4235`], `W_ROW=20.5`, `TAB_R_CAP=0.80` [max `0.761`], `w_mid_prod=0.852683<1.0`, `c_M/U'<=NC_CAP=3.80e-7` [`78..89` cols, max `3.316e-7`, `cap_over_max_pred=5.957`]). `M_gram=M_prod^T D_alpha M_prod` (`c_live<=2^{36.6270}`), single-draw abort `main_matrix<=2.8766e-8` (`FIX-U`), `bw=(384,24)` (`bw_declared_ok=True`, 24-vec `C_UNIT_5=5.90>=5.8917`), `mem_1own<=2^{59.4181}` B, `LA_MONT4_IR=167>=162`.

250-node `plan59` (`KNAP-3G`, `bot_mu>=(1999.32,1843.41)`, `bot_p0<=(0.001001,0.001084)`): `bbw<=5.0087e24, bbp<=0.012584, bbc<=11.612, w_dag_one<=2.3004e26, c_det_one<=442.17`, **`two_logs<=75.525049075`**, claim **`<=75.908262605`**.

## 4. DESCBK (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.57|`desc_sieve_hit8` (`42/8=5.25`) + `C_LAT_APPLY` (`1.26`) + amortized flush (`(38.5+16)/2048<=0.03`) = `6.54<=6.57` (`verify_v43_descent` emulates prefix through `.Lds_fl` & post-reset suffix across `AH in -1..7`, paired w/ `lat_apply_e2e`); `C_LAT_LEAF+PT_FB_EXC=6.569<=6.57`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`PAIR_SETUP`|7.7088e7|11,850,000|`univ_pair_setup_p59_ir_int=11,813,512` (`3/8->3/4` 12D Bareiss LLL, `208`-Ir swap)|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^{40}|41,000,000,000|`univ_boot_wc_ir_int=40,692,920,651` (12D `boot_p6` Bareiss LLL)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
