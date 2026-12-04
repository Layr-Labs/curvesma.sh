# ADAPTIVE.md: Hardened Pure `k=1` Boole Descent (`mu_min>=2001.20`, `p0=0.001`), Zero `H-EB0-3G`, Bit-Exact `O(k)`-Cached 48D `O_48` L2-LLL (`FIX_LLL=32e9`), `r<=5` `H-FM` & Exact `R`-Radius `DESCBK`

## 1. Hardened Pure `k=1` Zero-Retry Boole + Zero `H-EB0-3G` + `r<=5` `H-FM`

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0=0.001` across all 64 nodes: DP-tuned 62-row 15-col `plan59` over exact half-ball counts `cells[1..117]` + `2` zero-child `(54.4,59.0)` leaves at `R=73`, `mu_min>=2001.20`, `p0_max=0.001000`, `t_run=2^{112}` u) wrapped in i.i.d. fresh-`e` 48D `O_48` boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[165,76,12,1]`, `ea=[2,1115]` (`x_EA=61.2083`), Dickman tail (`kmax=42, nt=280, prec=220`).

### 1.1 Deterministic Offspring Caps & `r<=5` Factorial-Moment Markov (`H-FM`, `v70_det_offspring_ok=True`)

**Every child count is deterministically enforced (`fractional_offspring_terms=0`):**
1. **Bottom Leaves (`(54.4,59.0)` at `R=73`):** `2^{54.4}`-smooth, `0` omitted FB primes `<2^{54.4}` -> `0` children (`bot_mu>=(2116.65, 2012.95)`, `bot_p0=(0.001, 0.001)`).
2. **DAG Nodes (`62` rows of 15-col `plan59`):** LP children `>=2^{59}` bounded by `(i,j,i_g,j_g)`; missing-FB children `<2^{59}` bounded by rejecting any omitted prime `<2^{54.4}` and `>k_f`/`>k_g` primes in `[2^{54.4},2^{59.0})` (`k_f+k_g in [6,18]`).
3. **48D `O_48` Boot Root (`K_boot=23`, `KNAP-2G`):** LP children bounded by `boot_gate_knapsack` (Gate-1 `<=1115`, post-ECM Gate-2 `<=560` above `b_mid=123.0417`); missing-FB children bounded by `<=K_boot=23` in `[2^{54.4},2^{59.0})` (`bbc=23, bbp=0.023, bbw<=1.6782e+25`).
4. **Preprocessing-Independent `g===1.0`, Declared `H-FM` (`r<=5`) & Stage-3 Lower-Band Gate:**
   - On `[2^{54.4},2^{59.0})`, `g===1.0` counts 100% of primes against `(k_f,k_g)`/`K_boot`. Using `C(omega,r)` and Markov, `Pr[omega>=k+1]<=min_{1<=r<=5} E[C(omega,r)]/C(k+1,r)` via `CONVS[1..5]` + upper-endpoint `rho(max(0,u-(r*545+s)/590))/rho(u)` and 2-term union bound `tail(u_f,k_f)+tail(u_g,k_g)`. Replacing integer smooth-count ratios by Dickman ratios is explicitly declared as exploratory premise **`H-FM`** (not premise-free); **all `5/5` moments `r=1..5` are exhaustively verified live** in `verify_v70_det_offspring` over all `188,801` `64`-smooth ints in `(2^{27},2^{28}]`: `emp/ub={1:0.7901, 2:0.6673, 3:0.6083, 4:0.6213, 5:0.7146}<1.0`, plus live `kappa_rho` monotonicity.
   - On `[2^{30},2^{54.4})`, Stage-3 deterministically checks `sum_{p in O_lo} kappa_rho(u_max,log2(p)/59)/p<=EPS_LO_DET=2e-4` (Markov fail `<=2.09984e-8` in `FIX-U`).

### 1.2 Matched First-Usable Selection Policy & Explicit `H5` / `H5-W` Disclosure

- **Matched First-Usable Selection:** Every DAG node selects the **first usable relation** found in `W[R]` (matching `c6_adaptive.py`'s miniature reached-child campaigns; zero survivor/child discarding), while conservatively billing 100% of full-ball work as an upper bound.
- **Explicit `H5-W`:** Expected DAG survivor processing bounded by `2.0*psurv512_hi` (`DAG_SURV_X=1.0`; `dag_survivors x2` = `77.521017 < 77.649276`).
- **Explicit `H5`:** Uniform reached-node empty-ball bound `Pr[M=0]<=0.001` at `mu_min>=2001.20` is declared explicitly as an exploratory premise (not unconditional), supported empirically by matched first-usable miniature campaigns (`c6_adaptive.py`, `u=5`, `u=13`), the 24-lattice audit, and the 100-lattice exact-divisibility `QBINS` norm diagnostic (`Phi_tree<=0.5510<=0.60`, `E[runs/log]<=2.227172<=2.50`).

### 1.3 Zero `H-EB0-3G` & Bit-Exact `O(k)`-Cached 48D `O_48` Boot (`ea=[2,1115]`, `FIX_LLL=32e9`)

- 48D integer `l2_48d` on certified `O_48` (`verify_o48_order_and_l2`, `ok=True`, `disc_log2=269.02549`, Rouche `ng_hi=2,113` b covered by 40-prime CRT `2,159` b) uses **bit-exact `O(k)` swap-prefix GSO caching** (on swap `(k-1,k)`, rows `k-1,k` preserve exact GSO prefixes `0..k-2`, producing bit-identical bases in `boot_dp` replay) with **enforced `PC=160k, SRC=360k, GSO_J_CAP=1.3M, GSO_DOT_CAP=22M`, limbs `(5,9,12,7,4)`** and conservative `544/6000/26000/8000` Ir/op (`univ_boot_o48_wc_ir_int=30,483,760,000<=32e9=FIX_LLL`, `0` aborts).
- **Zero `H-EB0-3G` (`At2===At`):** `BOOT_3GATE_ON=False`. **100% of Gate-1 survivors (`C<=2^{1115}`, `2.0779e-6`/lattice) are billed for full Stage-1 (`61.2083->123.0417`) + Stage-2 (`123.0417->142.9167`) ECM**; Gate-2 (`C_2<=2^{560}`) is used deterministically in `KNAP-2G`.
- **`H-EB0..H-EB3` (`ALPHA_BOOT=8.8, BA=2.0, D2=2.0`):** `H-EB0`: `surv_smallprime_factor=0.6908`, `exact_nl=0.6387+-0.0053`, `margin=4.725`; `H-EB1`: `first_moment_factor=1.0377+-0.0103` (`-3SE>=1.0068`), `exact_nl=1.0411+-0.0092` (`-3SE>=1.0135`), `boot_mini` `u=-3,5` 95% CI LBs `>=0.50`, `boot_evidence` matched 2-gate check; `H-EB2/3`: `pair_loss=1.1095e-5<<1`, 256 `O_48` lattices (`CV_E=0.2611, CV_W=0.1604`) -> `p_boot>=6.7507e-16` (`BA=4.0`: `77.647099`, `4x`-surv: `77.755139`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **100 Live Production `g`-Side Special-q 12D Lattices (`verify_100_prod_sq_qbins`, `2,400` Pts):** 100 split primes (`62..165` b, `xg^2=-1/lambda mod q`), Bareiss LLL: `exact_q_div_checks=3600`, **`exact_q_div_errs=0`** (`(lambda*a^2+b^2)%q==0`), `od_max=1.3246<1.6`, `cf_sextiles_1_5=[-2.15,6.46,12.91,19.33,26.86]<=QBINS[0..4]`, `cf_p99=41.49<=50.5` (`cf_max=52.26`), `cg_sextiles_1_6=[-4.07,-0.14,2.71,5.35,8.09,17.78]<=QBINS[0..5]`, `cf_lo_6`/`cg_lo_6` `6/6`, Dickman yield/`QBINS` `mean=2.51x, med=2.19x, min=1.08x>=1.00`.
2. **`MONIC_M1` Miniature (`u=5`) + 24 SQ / 24 Boot + Quadratic Analogues (`u=13,2`, Matched First-Usable):** `0/100` zeros (`u=5`, Fano `<=1.50`); `3,456` boot gated (`0` fails), `0/224` zeros (`u=13`), `1,856` reached-child replays `pooled_oe_fail=0.7935<0.85` (`u=2`).

## 3. L-LA via Unconditional Cauchy-Binet Gram (`exc=0.075`, `W=20`, `_seg_mont4_cios=162<=167` Ir)

50-run 9-scale `2^{20}..2^{28}` `W=20` `H3` ladder (`exc=0.075, TEXC_REL=6.0e-6`, 50/50 zero-loss, `min_ncols_28=67>=50`, `max avg_w<=20.00`, `max N_sw_U_28<=6.266e-6<8.0e-6`, `exc_crit=0.070328<0.075`, `h=0.997327`) feeds unmodified `M_gram = M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167`, `bw=(640,40)`, `mem_1own<=2^{59.5664}` B) -> **`la<=2^{72.021648105}`, `gen<=2^{66.652564711}`**.

## 4. Plan-Dependent Numbers & `KNAP-2G`

DP-tuned 62-row `plan59` + `2` `(54.4,59.0)` leaves (`R=73`, `bot_mu>=(2116.65,2012.95)`, `DAG_SURV_X=1.0`, `FACT_R_MAX=5`, `EPS_LO_DET=2e-4`, `K_boot=23`, `boot=[165,76,12,1], ea=[2,1115], b_mid=123.0417, tau2=560.0`, `At2===At`): `mu_min>=2001.20`, `p0_max=0.001000`, `Phi_tree<=0.5510`, `E[runs/log]<=2.227172`, `boot_prob>=6.7507e-16`, `boot_root_bytes<=2^{61.7372}` B, `bbw<=1.6782e+25, bbp=0.023, bbc=23`, `w_dag_one<=6.0971e+26`, `c_det_one=551.0`, **`two_logs<=77.335811067`**, claim **`<=77.510230230`**.

## 5. DESCBK & Line-Bound Kernel (`verify_descbk_constants`, `verify_v70_bound_and_mont4`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|`desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`BOUND_CELL`|24.0|`4.5+30/(0.70*R)`|`_desc_bound_q2_line8` (`4.375<=4.5`, `max_ov=26.5<=30`, exact `R=20..117` (`R^2<=13,689`) Kronecker-poly half-ball ratio `>=0.70870>=0.70`, 64b range `0<=q(x)<=27,613<<2^{63}`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (`1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^{40}|32e9|`univ_boot_o48_wc_ir_int=30,483,760,000` (`O(k)`-cached `l2_48d`, `PC=160k, SRC=360k, GSO_J=1.3M, GSO_DOT=22M`, limbs `(5,9,12,7,4)`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
