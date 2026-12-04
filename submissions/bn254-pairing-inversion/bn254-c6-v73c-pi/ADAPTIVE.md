# ADAPTIVE.md: k=1 Boole+Wald 4-Stage `48D O_48` Boot (`mu_min>=2122.29`), 64b `_desc_bound_q2_line8` & Zero-`w_mid` `H3` (`W=48`)

## 1. k=1 Boole+Wald 4-Stage Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node DP DAG `cells[2..117]` (`plan59`+2 `[54.4,59.0]`, `R_bot=74, LB=59.0, p0_floor=0.001, bound_cell_ir(R)=4.5+30/(0.70*R)` via 64b `_desc_bound_q2_line8` [`BOUND_KEEP===1.0`], `b_main=63.75, jc=54.4, t_run=2^{112}`), `MONIC_M1` (`-0.995,-0.946,3.05`), 1-rung T2 ECM (`12,0.05,0.60,110`, `223` targets), `D2=2, mesh=512, SURV_DM=10, BOOT_KM=52/720, BOOT_KM2=57/600, BOOT_KM3=70/320, boot=[170,78,12,1], ea=[2,1090]` (`x_EA=61.3125`), Step-B `Aw=2^{59}`:

1. **Zero-Independence Boole + Fresh-`e` Renewal/Wald (`p_node_abort=p_repeat_loss=p_descent_fail=0`):**
   Each reached slot runs `k=1` (0 retries), exact gates, `tdiv20`+`strip_price`, first usable rel. Boole `Phi_tree<=sum_v P(M_v=0|reached)` needs **zero sibling independence** given `H5`. Fresh `e` makes attempts i.i.d. -> exact renewal/Wald `E[runs/log]<=1.652180<=1.66`, `two_logs<=2^{75.611913390}` (separate survivor/fallback budgets).
   - **H5 (Exploratory-v1 Conditional Premise):** `P(M=0|slot reached)<=max(0.001,(1+0.5*mu)^{-1})` at **`mu_min>=2122.29>=2000, p0_max<=0.0010`** (`bot_mu=2338.23/2135.79`) -> **`Phi_tree<=0.394739<<0.48`**. Motivation (not a theorem): (a) actual `MONIC_M1` (`u=5`: `Fano<=1.318` on `100` matched-`q`, `0/18` vs `3.21` Boole; higher-mean `u=-3` `verify_monic_m1_himean_u3`: `198` slots [`99` sel (`85` d1+`14` d2)+`99` ctrl, `q>1024`], `f_sel=42.17` [`res_fano=1.716`], `f_d2=52.89`, `g_sel=20.00` [`res_fano=0.977`], **`0/198` zeros vs `13.03` Boole**, `pgf_ok=True`; quad `0/224`); (b) 12D LLL (`1.2917<2.0, 0/24`); (c) 24 prod lattices (`min>=2.27x, med>=5.50x`).
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`223` targets).
2. **Wald `48D O_48 subset O_{K_f}` 4-Stage Boot (`BA=2, D2=2`):** Pure-int `48D L^2` (`prec=96`, caps `(26000,220000,52000)`, limbs `[6,10,10,7,5]`, `0/256` cap hits, `wc_ir=76,860,773,573<=77e9=FIX_LLL`, billed `86,948,889,152`), `det=p^6`, `[O_48:Z[y,x]/(h,f)]=2^{12}3^{35}`, `disc=2^{144}3^{36}19^{16}`.
   - **Exact `Fraction` Rouché + Bareiss:** `6` disjoint `D(y_m,2^{-43})`, `48` disjoint `D(x_{m,l},2^{-34})`; `48/48` minors positive (`min_piv>=85.42`); AM-GM gives `|N_{K_f}|<2^{1691}<<2^{1770}=crt_half` (`+79`b). Keeps `2 nmid N`, `BAD3`-free, sqfree `[5,2^{16}]`, distinct `|N_f|` (`95.137/144, K_min=77`), stripped `<=2^{61.3125}` (DF `<=2^{58.8413}` B, peak `<=2^{61.8413}` B, Step B `<=2^{57.935}` charged `2^{59}`).
   - **H-EB0 (`D2=2`, 4-Stage Post-ECM Knapsack):** Gate-1 `2.0*psurv512_hi(m-10)` (`surv=2.0917e-6`, `smallprime<=0.9055`, nl `0.8726+-0.0064`, `+3SE<=0.8918<=1.8160=surv_margin/2`). Full Stage-2+3+4 ECM billed on **100% of Gate-1 survivors** (`At4===At3===At2===At`, `boot_2gate_mono=True`, **zero extra survivor heuristic**), caps `<=720/600/320` at `BOOT_KM=52/57/70`. `boot_evidence` (`a`): `71/89.60=0.7924<=2.0`.
   - **H-EB1..3 (`BA=2`):** `E[usable]>=(1/2)E[sum ea_mass0]` at `ALPHA_F_BOOT=3.05` (`1.9717`). `256`-lat `F-3SE>=1.0052, nl-3SE>=1.0089`; `boot_mini`: `u=-3` `1.1575` (`CI95>=0.7692`), `u=5` `0.8714` (`CI95>=0.5431>=0.50`); `boot_evidence`: `20/32.71=0.6114>=0.50` (`0/20` bad); (`b`): `alpha_med=0.9485, moment_008=0.88`; `pair_loss<=6.0872e-5<0.001`; `3-SE` MC.

## 2. Diagnostics (`7/7`) & Zero-`w_mid` `H3` (`W=48`)

- **`MONIC_M1`:** `u=5` `0/18`, `0/100` (`Fano<=1.318`, `surv=0.9763<1.0`); `u=-3` (`verify_monic_m1_himean_u3`, `198` slots `q>1024`, `5`-ideal replay incl. d2 2-hop) `0/198` vs `13.03` Boole (`f_sel=42.17, f_d2=52.89, g_sel=20.00, pgf_ok=True`); `24` sq+`24` boot 12D Bareiss (`1.2917<2.0, 0/24, min>=2.27x, med>=5.50x`); quad `0/224` (`0.7935<0.85`).
- **Zero-`w_mid` `H3` (`LLA_ON=False`):** DZ `exc=0.075>0.050001>=exc_crit, surplus_u=6.1636e-5>24.6*TEXC_REL`; `TEXC_REL=2.5e-6, W=48, W_ROW=48.5, AE=24`. `verify_live_filtsim_z6` (`w_mid===0.0, htot===1.0`, `2^{24}..2^{28}`, `22/22` zero-loss, strict monotone, `min_ncols_27=116, min_ncols_28=205`, `u=28`: `N_sw/U=3.4012e-6<3.95e-6, N_l/U=2.9448e-6<3.40e-6, ncols/U=9.0152e-7<1.08e-6, k5=7.5750 [max 7.6600<8.10], tab_r<=0.6563<1.0`), wheel `3.8435e-8<=3.90e-8`, genuine-`C_6` filter.

## 3. Plan, 4-Stage Knapsack & `DESCBK` 6/6

`plan59` (`R_bot=74, BA=2, D2=2`, `two_logs<=75.611913390`): `mu_min>=2122.29>=2000, p0_max<=0.0010, Phi_tree<=0.394739<<0.48, E[runs/log]<=1.652180<=1.66, boot_prob=4.3206e-15`. `boot_gate_knapsack_2g` (`knap_4gate=True`, brute-force+48-rand): `w_dag_one<=2.8567e26` (`wc<=6.1564e26`), `phi_dag_one<=0.394739` (`wc<=0.893617`), `c_det_one<=394.74` (`bbw=4.8249e24, bbp=0.009495, bbc=9.495`) -> `two_dag<=75.321101, two_boot_exp<=73.158348`, claim `77.084909597`.

|Const|Typed|Now|Verified Count / Bound (`descbk` / `v70_la_and_bound_kernels`)|
|---|---:|---:|---|
|`SIEVE_HIT`/`SCAN`/`ZERO`|20/2/0.25|5.47, 22/64, 18/256|`desc_sieve_hit` (`4`)+`C_LAT_APPLY` (`1.257`)+flush (`0.21`) = `5.467<=5.47`; `0.34375`/`0.0703125`|
|`IDEAL`/`PAIR`/`LLL`/`OMEGA`|2^{26}/7.71e7/2^{40}/16|2^{24}/24,237,444/77e9/20|`16.60M<=2^{24}`; `3/4` Bareiss `24,237,444`; `76,860,773,573<=77e9`; `tdiv20` (`223` targets)|
|`bound_cell_ir(R)`|24.0|`4.5+30/(0.70*R)`|64b `_desc_bound_q2_line8` (`plan59`: `0<=Q<=27,378<<2^{63}`; gen `1<=A<=2^{45},|B|<=2^{53},0<=C<=2^{62},|x|<=117,Q>=0=>0<=Q<2^{63}<2^{64}`; `ops+4<=4.5L+30`, ov `29.5<=30`)+`theta_3^{11}/theta_3^{12}` (`min=0.7087>=0.70`)|
