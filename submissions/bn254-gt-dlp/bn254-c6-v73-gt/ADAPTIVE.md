# ADAPTIVE.md: Hardened Pure `k=1` Boole Descent (`mu_min>=2009`, `p0=0.001`), Zero `H-EB0-3G`, `r<=5` `H-FM` (`g===1.0`), Enforced 48D `O_48` Boot & Proved `DESCBK`

## 1. Hardened Pure `k=1` Zero-Retry Boole + Zero `H-EB0-3G` + `r<=5` `H-FM`

Pure `k=1` zero-retry Boole descent (`LB=59.0`, uniform `p0=0.001` across all 64 nodes: 62-row 15-col `plan59` over exact `cells[1..117]` + `2` zero-child `(54.4,59.0)` bottom leaves at `R=73`, `mu_min>=2009.29>=2000`, `p0_max=0.001000`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 48D `O_48` boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[170,74,12,1]`, `ea=[3,1115]` (`x_EA=62.4688`), Dickman tail (`kmax=42, nt=280, prec=220`).

### 1.1 Deterministic Offspring Caps & `r<=5` Factorial-Moment Markov (`H-FM`, `v70_det_offspring_ok=True`)

**Every child count in the descent recurrence is deterministically enforced (`fractional_offspring_terms=0`):**
1. **Zero-Child Bottom Leaves (`(54.4,59.0)` at `R=73`):** `2^{54.4}`-smooth with `0` omitted FB primes `<2^{54.4}` -> `0` children (`bot_mu>=(2116.66, 2012.96)`, `bot_p0=(0.001, 0.001)`).
2. **DAG Nodes (`62` rows of 15-col `plan59`, `[v,B_Q,side,A_u,A_v,i,j,R,1,A_ug,A_vg,i_g,j_g,k_f,k_g]`):** LP children `>=2^{59}` bounded by `(i,j,i_g,j_g)`; missing-FB children `<2^{59}` bounded by rejecting any omitted prime `<2^{54.4}` and `>k_f` (`f`-side) or `>k_g` (`g`-side) primes in `[2^{54.4},2^{59.0})` (`k_f+k_g in [6,19]`, worst-case `0.001` & `max(bot_W)`/child).
3. **48D `O_48` Boot Root (`K_boot=22`, `KNAP-2G`):** LP children `>=2^{59}` bounded by `boot_gate_knapsack` (Gate-1 `<=1115`, post-ECM Gate-2 `<=570` above `b_mid=123.75`); missing-FB children `<2^{59}` bounded by `<=K_boot=22` primes in `[2^{54.4},2^{59.0})` (`bbc=22, bbp=0.022, bbw=1.7542e+25`).
4. **Preprocessing-Independent `g===1.0`, Declared `H-FM` (`r<=5`) & Stage-3 Lower-Band Gate:**
   - On `[2^{54.4},2^{59.0})`, `g===1.0` counts 100% of primes against `(k_f,k_g)`/`K_boot` (zero preprocessing dependence). Using `C(omega,r)=sum_{|S|=r} 1[prod_{p in S} p|N]` and Markov, `Pr[omega>=k+1]<=min_{1<=r<=5} E[C(omega,r)]/C(k+1,r)` via `CONVS[1..5]` + upper-endpoint `rho(max(0,u-(r*545+s)/590))/rho(u)` and 2-term union bound `tail(u_f,k_f)+tail(u_g,k_g)`. Replacing integer smooth-count ratios by Dickman ratios is explicitly declared as exploratory smoothness premise **`H-FM`** (not premise-free); **all `5/5` moments `r=1..5` are exhaustively verified live** in `verify_v70_det_offspring` over all `188,801` `64`-smooth integers in `(2^{27},2^{28}]`: `emp/ub={1:0.7901, 2:0.6673, 3:0.6083, 4:0.6213, 5:0.7146}<1.0`, plus live `kappa_rho` monotonicity in `u`.
   - On `[2^{30},2^{54.4})`, Stage-3 deterministically checks `sum_{p in O_lo} kappa_rho(u_max,log2(p)/59)/p<=EPS_LO_DET=2e-4` (Markov abort `<=2.0998e-8` in `FIX-U`).

### 1.2 Explicit `H5` & `H5-W` Framing (Zero Unmodeled Survivor/Child Discarding)

- **Zero Unmodeled Yield Loss:** Every DAG node scans 100% of `W[R]` (no early stopping, no `S_cap`, no child-rejection gate) and selects one usable relation **uniformly at random** among all usable relations in `W[R]`.
- **Explicit `H5-W`:** Expected per-node survivor processing bounded by `2.0*psurv512_hi` (`DAG_SURV_X=1.0`; `part="dag_survivors"` `x2` = `4x` true mean gives `77.631439 < 77.649275888`).
- **Explicit `H5`:** Uniform `p0=0.001` at `mu_min>=2009.29` is an exploratory reached-node moment premise motivated by Cantelli (`Var(M)<=2*mu => (1+0.5*mu)^{-1}<=0.001` for `mu>=2000`), NOT an unconditional proof (`Phi_tree<=0.5650<=0.60`, `E[runs/log]<=2.298851<=2.50`).

### 1.3 Zero `H-EB0-3G` & Enforced 48D `O_48` Boot (`ea=[3,1115]`, `FIX_LLL=170e9`)

- 48D integer `l2_48d` on certified `O_48` (`verify_o48_order_and_l2`, `ok=True`, `disc_log2=269.02549`, Rouche `ng_hi=2,113` b covered by 40-prime CRT `2,159` b) with **enforced `PC=160,000, SRC=360,000`, limbs `(5,9,12,7,4)`** (`univ_boot_o48_wc_ir_int=165,792,560,000<=170e9=FIX_LLL`, `0` aborts).
- **Zero `H-EB0-3G` (`At2===At`):** `BOOT_3GATE_ON=False`. **100% of Gate-1 survivors (`C<=2^{1115}`, `3.4945e-6`/lattice) are billed for full Stage-1 (`x_EA->123.75`) + Stage-2 (`123.75->144.5625`) ECM**; post-ECM Gate-2 (`C_2<=2^{570}`) is used purely deterministically in `KNAP-2G`.
- **`H-EB0..H-EB3` (`ALPHA_BOOT=8.8, BA=2.0, D2=2.0`):** `H-EB0`: `surv_smallprime_factor=0.6987`, `surv_exact_nl=0.6474+-0.0051`, `margin=4.606`; `H-EB1`: `first_moment_factor=1.0384+-0.0098` (`-3SE=1.0090`), exact NL `1.0416+-0.0088`, `boot_mini` `u=-3,5` 95% CI LBs `>=0.50`, `boot_evidence` matched 2-gate check; `H-EB2/3`: `pair_loss=2.785e-5<<1`, 256 i.i.d. `O_48` lattices (`CV_E=0.2566, CV_W=0.1185`) -> `p_boot>=1.6815e-15` (`BA=4.0`: `77.751085`, `4x`-surv: `77.802365`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **100 Live Production `g`-Side Special-q 12D Lattices (`verify_100_prod_sq_qbins`, `2,400` Ball Points):** 100 fresh split primes (`62..165` b, `xg^2=-1/lambda mod q`), live Bareiss LLL: `exact_q_div_checks=3600` (`1,200` basis + `2,400` points), **`exact_q_div_errs=0`** (`(lambda*a^2+b^2)%q==0`), `orth_defect_12th_max=1.3246<1.6`, `cf_sextiles_1_5=[-2.15,6.46,12.91,19.33,26.86]<=QBINS[0..4]`, `cf_p99=41.49<=50.5` (`cf_max=52.26`), `cg_sextiles_1_6=[-4.07,-0.14,2.71,5.35,8.09,17.78]<=QBINS[0..5]`, `cf_lo_6`/`cg_lo_6` `6/6`, Dickman yield/`QBINS` `mean=2.51x, med=2.19x, min=1.08x>=1.00`.
2. **`MONIC_M1` Miniature (`u=5`) + 24 SQ / 24 Boot + Quadratic Analogues (`u=13,2`):** `0/100` zeros vs `19.80` (`u=5`, Fano `<=1.50`); `3,456` boot gated (`0` fails), `0/224` zeros (`u=13`), `pooled_oe_fail=0.7935<0.85` (`u=2`).

## 3. L-LA via Unconditional Cauchy-Binet Gram (`exc=0.075`, `W=20`, `_seg_mont4_cios=162<=167` Ir)

50-run 9-scale `2^{20}..2^{28}` `W=20` `H3` ladder (`exc=0.075, TEXC_REL=6.0e-6`, 50/50 zero-loss, `min_ncols_28=67>=50`, `max avg_w<=20.00`, `max N_sw_U_28<=6.266e-6<8.0e-6`, `exc_crit=0.070328<0.075`, `h=0.997327`) feeds unmodified `M_gram = M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167`, `bw=(640,40)`, `mem_1own<=2^{59.5664}` B) -> **`la<=2^{72.021648105}`, `gen<=2^{66.652564711}`**.

## 4. Plan-Dependent Numbers & `KNAP-2G`

62-row `plan59` + `2` `(54.4,59.0)` leaves (`R=73`, `bot_mu>=(2116.66,2012.96)`, `DAG_SURV_X=1.0`, `FACT_R_MAX=5`, `EPS_LO_DET=2e-4`, `K_boot=22`, `boot=[170,74,12,1], ea=[3,1115], b_mid=123.75, tau2=570.0`, `At2===At`): `mu_min>=2009.29`, `p0_max=0.001000`, `Phi_tree<=0.5650`, `E[runs/log]<=2.298851`, `boot_prob>=1.6815e-15`, `boot_root_bytes<=2^{62.9976}` B, `bbw<=1.7542e+25, bbp=0.022, bbc=22`, `w_dag_one<=7.3878e+26`, `c_det_one=565.0`, **`two_logs<=77.608641968`**, claim **`<=77.610459016`**.

## 5. DESCBK & Line-Bound Kernel (`verify_descbk_constants`, `verify_v70_bound_and_mont4`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|`desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`BOUND_CELL`|24.0|`4.5+30/(0.70*sqrt(R))`|`_desc_bound_q2_line8` (`4.375<=4.5`, `max_ov=26.5<=30`, 64b proof `0<=q(x),thr<2^{63}` prod max `238`, `theta_3^{11}/theta_3^{12}>=0.70958`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (2-stage `1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^{40}|170e9|`univ_boot_o48_wc_ir_int=165,792,560,000` (`PC=160k, SRC=360k`, limbs `(5,9,12,7,4)`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
