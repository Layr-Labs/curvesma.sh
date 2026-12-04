# ADAPTIVE.md: k=1 Boole+Wald 2-Stage `48D O_48` Boot (`mu_min>=2007.54`), Unconditional `_desc_bound_q2_line8`, Zero-`w_mid` `H3` (`exc=0.090`) & `DESCBK` 6/6

## 1. k=1 Boole+Wald Fresh-`e` 2-Stage `48D O_48` Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node Bottom-Up DP DAG on `cells[2..117]` (62-row asym `plan59` + 2 `[54.4,59.0]` bottom nodes, `R_bot=73, LB=59.0, p0_floor=0.001`, per-radius unconditional `bound_cell_ir(R)=4.5+30/(0.70*R)` via self-contained `_desc_bound_q2_line8` [zero fast-path/fallback, `BOUND_KEEP===1.0`], `b_main=63.25, jc=54.4, t_run=2^{112}` u), `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_F_BOOT=3.05`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=5%, SEP=0.60, MR=110`), `D2=2.0, mesh=512, SURV_DM=10, BOOT_KM=60, b_mid=127.75, tau2=640.0`, `boot=[169,74,11,1], ea=[3,1080]` (`x_EA=62.4375, n_A=143.792, n_B=169.0`), disjoint `[30.0,54.4) U [54.4,59.0)` partition (`BP(544)` + `_Eb`; Step-B `Aw=2^{59}` once/win):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single scan, gates, `tdiv20` + `strip_price`, first usable rel.
   - **H5 (Declared Exploratory-v1 Conditional Heuristic Premise):** We explicitly declare as an unproved `exploratory-v1` STNFS heuristic that conditional on reached descent slots, `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` at **`mu_min>=2007.54>=2000, p0_max<=0.0010`** (`bot_mu=2117.08/2013.36, bot_p0=0.001/0.001`), giving 2-stage Boole **`Phi_tree<=0.376865<=0.38<<0.48`** and **`E[runs/log]<=1.604789<=1.61`**. Exact coprimality (`gcd(q,prod_{p<=1000}p)=1`, `local_coprime_ok=True`) rules out fixed small-prime local splitting obstructions on all 24 production special-$q$ ideals and 12D Bareiss-LLL checks (`orth_defect_12th_max=1.2917<2.0`, `0/24` outliers) rule out basis skew on those lattices, but neither lattice reduction nor fixed small-prime splitting proves the production zero-yield law; §2 diagnostics (`MONIC_M1` `0/18`, `0/100` Fano `<=1.318`, `24` prod lattices `min>=2.27x, med>=5.50x`, `0/224` quad-tower) are finite-scale consistency checks only.
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`243` targets).
2. **Wald `48D O_48 subset O_{K_f}` 2-Stage Boot (`boot_dp.py`, `boot_mini.py`, `BA=2.0, D2=2.0`):** Pure-int 3-stage `48D L^2` (`l2_int_48d`, `prec=96`, caps `(40000,320000,85000)`, limbs `[8,12,12,8,6]`, `8/8` guards, `0/256` aborts, `wc_ir=162,597,555,778<=165e9=FIX_LLL`; `boot_dp_fix_ir=174,948,889,152` Ir billed), `det=p^6`, certified full-rank order `O_48 subset O_{K_f}` (`[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}`, `disc(O_48)=2^{144} 3^{36} 19^{16}`).
   - **Exact `Fraction` Rouché + Bareiss Sylvester (`verify_l2_48d_wc_bound`, zero fp trust):** `6` disjoint `D(y_m,2^{-43})` & `48` disjoint `D(x_{m,l},2^{-34})`; `48/48` minors of `1020*G48-T2_m-1660*I` positive (`min_piv>=85.42`); AM-GM proves `quad_norm_int(v)<2^{84}=>|N_{K_f}|<2^{1691}<<2^{1770}=crt_half` (`+79` b). Keeps `2 nmid N`, `BAD3`-free, sqfree `[5,2^{16}]`, distinct `|N_f|` (`95.137/144, K_min=77`), stripped `<=2^{62.4375}` (DF `<=2^{59.9663}` B, peak `<=2^{62.9663}` B, Step B `<=2^{57.935}` charged `2^{59}` Ir).
   - **H-EB0 (`D2=2.0`, 2-Stage Post-ECM Knapsack):** Gate-1 `2.0*psurv512_hi(m-10)` (`surv=1.9465e-6`, `smallprime<=0.9083`, nl `0.8753+-0.0062`, `+3SE<=0.8939<=1.7869=surv_margin/2`). Full Stage-2 ECM (`Ay2=BF(127.75,143.792,640)`) is billed on **100% of Gate-1 survivors** (`At2(m)===At(m)`, `boot_2gate_mono=True`, **zero extra survivor heuristic**), followed by deterministic post-ECM cofactor cap `<=640` bits at `b_mid=127.75`. `boot_evidence` (`a`): `u=-3` `48/58.96=0.8141`, `u=5` `23/30.64=0.7506`, pooled `71/89.60=0.7924<=2.0`. `4x` surv `->77.473935`.
   - **H-EB1 (`BA=2.0`):** `E[usable]>=(1/2)E[sum ea_mass0]` at `ALPHA_F_BOOT=3.05` (`alpha_emp+3se=1.9717`). `256`-lat `F-3SE>=1.0057`, nl `-3SE>=1.0094`; `boot_mini`: `u=-3` `1.1575` (`CI95>=0.7692`), `u=5` `0.8714` (`CI95>=0.5431>=0.50`); `boot_evidence`: pooled `20/32.71=0.6114>=0.50` (`bad_hi_16=0/20`); (`b`): `alpha_med=0.9485, moment_008=0.88`. `BA=4.0->77.473781`.
   - **H-EB2/3:** `boot_dp_pair_loss<=5.3569e-5<0.001`; `3-SE` MC.

## 2. Diagnostics (`part="diagnostics"`, `6/6` PASS) & Zero-`w_mid` `H3` (`exc=0.090, W=48`, Zero Schur)

- **`MONIC_M1` `u=5`:** `0/18` zeros (`3.21`), `100` matched-`q` `0/100` (Fano `<=1.318`, `surv=0.9763<1.0`); `24` sq + `24` boot 12D Bareiss `9/10` (`local_coprime_ok=True`, `orth_defect_12th_max=1.2917<2.0`, `0/24` outliers, `min>=2.27x, med>=5.50x`); quad-tower `0/224` (`pooled_oe_fail=0.7935<0.85`).
- **Zero-`w_mid` `H3` (`LLA_ON=False`, zero Schur):** DZ `exc=0.090>0.069812 (+28.9%), surplus_u=7.7687e-5>10*TEXC_REL`; `TEXC_REL=5.0e-6`, `W=48, W_ROW=48.5, AE=24`; synthetic-incidence `verify_live_filtsim_z6` (`w_mid===0.0`, 6 scales `2^{23}..2^{28}`, `28/28` zero-loss, strictly monotone on all 4 metrics, `min_ncols_27=232, min_ncols_28=375`, `u=28`: `N_sw/U=6.6748e-6 [max 6.8061e-6]<7.70e-6, N_l/U=5.7900e-6 [max 5.8524e-6]<6.70e-6, ncols/U=1.6754e-6 [max 1.8068e-6]<1.95e-6, k5_exp=7.2919 [max 7.3476<7.80], tab_r_max=0.6512<1.00, avgw_max=43.28<=48.5`), wheel bound `5.3918e-8<=5.420e-8`, small-prime row-weight `<=3.3`/side.

## 3. Plan, Exact 2-Stage Knapsack & `DESCBK` 6/6 + Unconditional `_desc_bound_q2_line8`

`64`-node `plan59` (`R_bot=73, BA=2, D2=2`, `bound_cell_ir(R)=4.5+30/(0.70*R)`, `two_logs<=76.409142451`): `mu_min>=2007.54>=2000, p0_max<=0.0010, Phi_tree<=0.376865<=0.38, E[runs/log]<=1.604789<=1.61, boot_prob=3.8146e-15`. `boot_gate_knapsack_2g` (brute-force verified in `fd_bounds.py`): `w_dag_one<=5.2141e26` (`wc<=7.2050e26`), `phi_dag_one<=0.376865` (`wc<=0.633239`), `c_det_one<=376.87` (`bbw=4.1451e24, bbp=0.009497, bbc=9.497`) -> `two_dag<=76.147206, two_boot_exp<=73.818683`, claim `77.428447654`.

|Const|Typed|Now|Verified Count / Bound (`descbk` / `v70_la_and_bound_kernels`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.47|`desc_sieve_hit` (4) + `C_LAT_APPLY` (1.257) + flush (0.21) = `5.467<=5.47`|
|`SCAN`/`ZERO`|2.0/0.25|22/64, 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|WC ideal conv `16,602,300<=2^{24}`|
|`PAIR_SETUP`|7.7088e7|24,237,444|`3/4` Bareiss `p<2^{59}`|
|`FIX_LLL`|2^{40}|165e9|`univ_boot_wc_ir_int=162,597,555,778` (`48D O_48 L^2`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes), `243` targets|
|`bound_cell_ir(R)`|24.0|`4.5+30/(0.70*R)`|Self-contained unconditional `_desc_bound_q2_line8` (`ops+4<=4.5L+30`, max overhead `29.5<=30` over `L=1..128`) + exact `theta_3^{11}/theta_3^{12}` (`min N12/(N11*R)=0.7087>=0.70`: `9.262` at `R=9`, `5.087` at `R=73`, `4.866` at `R=117`)|

All 6 `DESCBK` switches active (`descbk_constants_ok=True`) & `_desc_bound_q2_line8` live-emulated (`v70_la_and_bound_kernels_ok=True`).
