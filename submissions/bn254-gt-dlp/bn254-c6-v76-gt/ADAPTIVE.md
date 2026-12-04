# ADAPTIVE.md: 100% Zero-`0.6` Exact Stage-3 2-Core, Zero-Independence Adaptive-Radius Ladder (`mu_min>=2001.51`, `p0=0.001`), Zero `H-EB0-3G`, `O(k)`-Cached `O_48` L2-LLL & `seg_desc_sieve_hit8`

## 1. Zero-`0.6` Exact Stage-3 2-Core & Zero-Independence Adaptive-Radius Ladder

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0=0.001` across all 66 nodes: 62-row 16-col `plan59` over exact `cells[2..150]` + 2-band bottom `Bot L [46.5,54.0)` `m=0` & `Bot H [54.0,59.0)` `m<=1`, `mu_min>=2001.51`, `p0_max=0.001`, `t_run=2^{112}` u) wrapped in i.i.d. fresh-`e` `O_48` boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[165,76,12,1]`, `ea=[2,1115]` (`x_EA=61.2083`).

### 1.1 Exact Stage-3 2-Core (`ZERO_0P6_2CORE_ON=True`, `b_coll=65.5`) & Monotone-Coupling `Aq2`

1. **Zero `0.6` Multiplier:** Using exact `b_coll=65.5` (`exc=0.0592`, `1-h_peel=0.003089`), every prime $p\in[2^{30},2^{59})$ has exact 2-core arrival rate $\lambda(p)=2^{\log_2(\text{rels})-\log_2 p}E_0\kappa_\rho(u_{\text{main}},\log_2 p/65.5)(1-h_{\text{peel}})$ and survival probability $p_{\text{in}}(p)=1-(1+\lambda(p))e^{-\lambda(p)}$. On `[2^{30},2^{46.5})`, Stage-3 checks $O_{\text{lo}}\le\text{EPS\_LO\_DET}=2\times 10^{-4}$ (`stage3_lo_markov_fail_ub=1.8184e-10<=5e-8` in `FIX-U`).
2. **Strictly-Conservative Monotone-Coupling `Aq2` (`exact_levels.py::mk_2core_base`, `STEP=0.125`):** On `[2^{46.5},2^{59})`, in-FB (`wi`) and omitted (`wo`) weights convolve over `STEP=0.125` bins (`d_base=46.5`) using the **lower bin endpoint** `idx*STEP` (smaller subtracted exponent $\implies$ larger remaining exponent $\implies$ strictly smaller Dickman $\rho$, verified `bf_f(m)[-1]<=EH(m/59)`).
3. **Deterministic Offspring Caps (`fractional_offspring_terms=0`, `v70_det_offspring_ok=True`):**
   - **2-Band Bottom (`exact_levels.py::eval_bot_lad`, `d_base=46.5, sp=54.0`):** Band L `[46.5,54.0)` `m=0` (`lo=[32,38,44,51,58,65,72,81,91,102,117]`, `mu_top>=2059.95`, `p0=0.001`); Band H `[54.0,59.0)` `m<=1 (<54.0)` (`hi=[33,38,44,50,56,63,70,79,88,99,111]`, `mu_top>=2106.5`, `bot_p0=0.002`).
   - **DAG (`62` rows of `plan59`):** LP children `>=2^{59}` bounded by `(i,j,i_g,j_g)`; omitted primes in `[2^{46.5},2^{59})` capped at `(k_f,k_g)` (`k_f+k_g in [2,9]`).
   - **Boot (`K_boot=6`, `KNAP-2G`):** Gate-1 `<=1115`, post-ECM Gate-2 `<=575` above `b_mid=124.1458`; omitted primes `<=K_boot=6` (`bbc=6, bbp=0.012, bbw<=4.7106e+24`).
   - **`g===1.0` & `r<=5` `H-FM`:** `5/5` moments verified live on `188,801` `64`-smooth ints in `(2^{27},2^{28}]` (`emp/ub={0.7901,0.6673,0.6083,0.6213,0.7146}<1.0`).

### 1.2 Zero-Independence Adaptive-Radius Ladder & Matched First-Usable Policy

Each DAG node / bottom leaf runs a fixed increasing ball ladder $r_0<r_1<\dots<r_s=R_{\max}$ (`r_i in [2,150]`, exact `cells[r_i]`) and **stops at the first usable relation** (zero survivor/child discarding, matching `c6_adaptive.py`). Let $A_i=\{\text{ball }r_i\text{ empty}\}$. Because $A_0\supseteq\dots\supseteq A_s$ and every rung $i\ge 1$ conservatively bills **full-ball work** $W(r_i)$ (zero incremental-shell reuse assumed), expected work satisfies with **zero shell-independence**:
$$\mathbb{E}[W_{\text{ladder}}]\le\text{setup}+W(r_0)+\sum_{i=1}^s\Pr[A_{i-1}]W(r_i)\le\text{setup}+W(r_0)+\sum_{i=1}^s p_0(r_{i-1})W(r_i),$$
where under **`H5`** (`NB r=1, alpha=0.5`), $p_0(r_i)=\max(0.001,(1+0.5\,\mu(r_i))^{-1})$ (`mu(R_max)>=2001.51`, `p0=0.001`), and under **`H5-W`**, survivors are bounded by `2.0*psurv512_hi` (`dag_survivors x2=77.646552`). Disabling the ladder (`ADAPT_LAD_off`) raises `two_logs` to `83.6186` (`claim=82.307958`).

### 1.3 Zero `H-EB0-3G` & Bit-Exact `O(k)`-Cached 48D `O_48` Boot (`FIX_LLL=32e9`)

- 48D integer `l2_48d` on certified `O_48` (`disc_log2=269.02549`, Rouche `ng_hi=2,113` b covered by 40-prime CRT `2,159` b) caches GSO prefixes `0..k-2` on swaps (`boot_dp` bit-identical, `0` aborts); enforced `PC=160k, SRC=360k, GSO_J=1.3M, GSO_DOT=22M`, limbs `(5,9,12,7,4)` -> `30,483,760,000<=32e9=FIX_LLL` (`boot_o48_ok=True`).
- **Zero `H-EB0-3G` (`At2===At`):** `BOOT_3GATE_ON=False`; 100% of Gate-1 survivors (`2.0779e-6`/lattice) pay full Stage-1 (`61.2083->124.1458`) + Stage-2 (`124.1458->142.9167`) ECM; Gate-2 (`C_2<=2^{575}`) enters `KNAP-2G` deterministically.
- **`H-EB0..H-EB3` (`ALPHA_BOOT=8.8, BA=2.0, D2=2.0`):** `surv_smallprime=0.6908` (`exact_nl=0.6387+-0.0053`, `margin=4.725`), `first_moment=1.0374+-0.0104` (`exact_nl=1.0410+-0.0093`), `pair_loss=1.3111e-5`, 256 `O_48` lattices (`CV_E=0.2618, CV_W=0.1628`) -> `p_boot>=8.3518e-16` (`BA=4`: `77.740912`, `4x`-surv: `77.820869`).

## 2. Diagnostics (`7/7` PASS), Plan & DESCBK (`verify_descbk_constants`)

- **100 `g`-Side Special-q 12D Lattices (`2,400` Pts, `62..165` b):** `exact_q_div_checks=3600, errs=0`, `od_max=1.3246<1.6`, `cf_sextiles_1_5<=QBINS[0..4]`, `cf_p99=41.49<=50.5`, `cg_sextiles_1_6<=QBINS[0..5]`, yield/`QBINS` `mean=2.51x, med=2.19x, min=1.08x>=1.00`. Miniature `u=5,13,2`: `0/100` & `0/224` zeros, `pooled_oe_fail=0.7935<0.85`.
- **Plan Summary:** `nodes=66`, `mu_min>=2001.51`, `p0=0.001`, `Phi_tree<=0.5060`, `E[runs/log]<=2.024292`, `w_dag_one<=3.1912e+26`, `c_det_one=283.0`, **`two_logs<=76.489380674`**, **`claim<=77.645443773`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|7.015|`seg_desc_sieve_hit8` (`46/8=5.75`, `0` errs) + `1.26` `=7.01<=7.015`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`BOUND_CELL`|24.0|`4.5+30/(0.70*R)`|`_desc_bound_q2_line8` (`4.375<=4.5`, `max_ov=26.5<=30`, `R=2..150` ratio `>=0.7087>=0.70`, `q<=45,301<<2^{63}`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (`1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^{40}|32e9|`univ_boot_o48_wc_ir_int=30,483,760,000` (`O(k)`-cached `l2_48d`, limbs `(5,9,12,7,4)`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
