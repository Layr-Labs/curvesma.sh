# ADAPTIVE.md: Deterministic Per-Rung Hard Work Caps (`C_i^{det}`), Explicit `H-2CORE` Zero-`0.6`, Zero `H-EB0-3G`, `O(k)`-Cached `O_48` L2-LLL & `seg_desc_sieve_hit8`

## 1. Deterministic Full-Ball Per-Rung Hard Work Caps & Explicit `H-2CORE`

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `66` nodes: 62-row 17-col `plan59` over exact `cells[2..150]` + 2-band bottom `Bot L [46.7,54.0)` `m=0` & `Bot H [54.0,59.0)` `m<=1`, `mu_min=2005.66>=2000`, `p0_h5_max=0.001`, `p0_max=0.011`, `t_run=2^{112}` u) wrapped in i.i.d. fresh-`e` `O_48` boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`, 8-bit outward-rounded `nbits`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[165,76,12,1]`, `ea=[2,1115]` (`x_EA=61.2083`).

### 1.1 Explicit `H-2CORE` Premise (`ZERO_0P6_2CORE_ON=True`, `b_coll=65.5`) & `Aq2`

1. **Declared Exploratory Premise `H-2CORE` (Zero `0.6` Multiplier):** Rather than claiming unconditional Stage-3 2-core equivalence, we explicitly declare **`H-2CORE`**: the Poisson/density-evolution Stage-3 2-core retention model with arrival rate $\lambda(p)=2^{\log_2(\text{rels})-\log_2 p}E_0\kappa_\rho(u_{\text{main}},\log_2 p/65.5)(1-h_{\text{peel}})$ (`b_coll=65.5, exc=0.0592, 1-h_peel=0.003089`), marginal retention $p_{\text{in}}(p)=1-(1+\lambda(p))e^{-\lambda(p)}$, and independent retention across prime factors of a descent candidate. On `[2^{30},2^{46.7})`, Stage-3 enforces $O_{\text{lo}}\le\text{EPS\_LO\_DET}=2\times 10^{-4}$ (`stage3_lo_markov_fail_ub=9.0341e-9<=5e-8` in `FIX-U`). Live empirical validation (`exact_levels.py::verify_h2core_empirical`, `N=8,192, f=14,000`): `alive_frac=0.9400` vs `q_de=0.9384`, `max_abs_err=0.0093`, `emp>=H2CORE_pred` on all 5 bands, `min_pair_ratio=0.9876`.
2. **Lower-Endpoint `Aq2` (`exact_levels.py::mk_2core_base`, `STEP=0.125`):** Conditional on `H-2CORE` + Dickman smoothness, convolving in-FB (`wi`) and omitted (`wo`) weights over `STEP=0.125` bins (`d_base=46.7`) at the **lower bin endpoint** `idx*STEP` is strictly conservative (`bf_f(m)[-1]<=EH(m/59)`).
3. **Deterministic Offspring Caps (`fractional_offspring_terms=0`, `v70_det_offspring_ok=True`):**
   - **2-Band Bottom (`exact_levels.py::eval_bot_lad`, `d_base=46.7, sp=54.0, kt_bot=20000`):** Band L `[46.7,54.0)` `m=0` (`lo=[30..117]`, `mu_top>=2102.55`, `p0_h5=0.001`, `p_tilde=0.00105`); Band H `[54.0,59.0)` `m<=1 (<54.0)` (`hi=[31..112]`, `mu_top>=2102.55`, `bot_p0=0.0021`).
   - **DAG (`62` rows of 17-col `plan59`):** LP children `>=2^{59}` bounded by `(i,j,i_g,j_g)`; omitted primes in `[2^{46.7},2^{59})` capped at `(k_f,k_g)` (`k_f+k_g in [2,10]`); col 17 gives final-rung cap `K_s in [100,10000]`.
   - **Boot (`K_boot=6`, `KNAP-2G`):** Gate-1 `<=1115`, post-ECM Gate-2 `<=574` above `b_mid=124.1458`; omitted primes `<=K_boot=6` (`bbc=6, bbp=0.0126, bbw<=7.813e+24`).
   - **`g===1.0` & `r<=5` `H-FM`:** `5/5` moments verified live on `188,801` `64`-smooth ints in `(2^{27},2^{28}]` (`emp/ub={0.7901,0.6673,0.6083,0.6213,0.7146}<1.0`).

### 1.2 Zero-Gap Deterministic Per-Rung Hard Work Caps (`DET_RUNG_CAP_ON=True`, `opt_det_ladder`)

Each DAG node and bottom leaf runs a fixed increasing ball ladder $r_0<r_1<\dots<r_s=R_{\max}$ (`r_i in [2,150]`, exact `cells[r_i]`), stopping at the first usable relation. On EVERY rung $i\in\{0,\dots,s\}$, the machine splits rung work into deterministic per-cell work $\text{det}_i$ (sieve+scan+zero+bound, or brute-force per-cell work) and random survivor cofactoring work $\text{RC}_i\ge 0$ (`H5-W` gives $\mathbb{E}[\text{RC}_i]\le\text{rc}_i$), and enforces an **explicit deterministic integer hard cap** $K_i\ge 2$ on $\text{RC}_i$ via the runtime instruction counter: if $\text{RC}_i>K_i\text{rc}_i$, rung $i$ aborts immediately at $C_i^{\text{det}}:=\text{det}_i+K_i\text{rc}_i$ and advances to rung $i+1$.
- **Pointwise Sample-Path Bound (Zero Conditional-Work Gap):** On EVERY sample path, conditional on ANY prior empty balls $A_0\cap\dots\cap A_{i-1}$ and ANY prior descent history, realized rung-$i$ work satisfies $W_i\le C_i^{\text{det}}$ deterministically.
- **Unconditional Markov + Boole Failure Bound:** Let $E_i=A_i\cup\{\text{RC}_i>K_i\text{rc}_i\}$. By `H5` ($\Pr[A_i]\le p_0(r_i)=\max(0.001,(1+0.5\mu(r_i))^{-1})$), unconditional Markov ($\Pr[\text{RC}_i>K_i\text{rc}_i]\le 1/K_i$), and Boole's union bound (zero independence required): $\Pr[E_i]\le\tilde{p}_i:=\min(1,p_0(r_i)+1/K_i)$.
- **Exact Ladder Expectation Bound:** Since $E_0\cap\dots\cap E_{i-1}\subseteq E_{i-1}$ and $W_i\le C_i^{\text{det}}$ deterministically:
$$\mathbb{E}[W_{\text{ladder}}]\le\text{setup}+C_0^{\text{det}}+\sum_{i=1}^s\mathbb{E}[\mathbf{1}_{E_{i-1}}W_i]\le\text{setup}+C_0^{\text{det}}+\sum_{i=1}^s\tilde{p}_{i-1}C_i^{\text{det}},$$
and node failure probability is $\Pr[E_0\cap\dots\cap E_s]\le\tilde{p}_s=p_0(r_s)+1/K_s$ (which enters `Phi_tree=0.5268<=0.60` directly!). Coordinate descent `exact_levels.py::opt_det_ladder` chooses integer $K_i\ge 2$ (`det_rung_cap_k_min=2`, `dag_survivors x2=77.723796`, `ADAPT_LAD_off=83.127173`).

### 1.3 Zero `H-EB0-3G` & Bit-Exact `O(k)`-Cached 48D `O_48` Boot (`FIX_LLL=32e9`)

- 48D integer `l2_48d` on certified `O_48` (`disc_log2=269.02549`, Rouche `ng_hi=2,113` b covered by 40-prime CRT `2,159` b) caches GSO prefixes `0..k-2` on swaps (`boot_dp` bit-identical, `0` aborts); enforced `PC=160k, SRC=360k, GSO_J=1.3M, GSO_DOT=22M`, limbs `(5,9,12,7,4)` -> `30,483,760,000<=32e9=FIX_LLL` (`boot_o48_ok=True`).
- **Zero `H-EB0-3G` (`At2===At`):** `BOOT_3GATE_ON=False`; 100% of Gate-1 survivors pay full Stage-1 + Stage-2 ECM; post-ECM Gate-2 (`C_2<=2^{574}`) enters `KNAP-2G` deterministically.
- **`H-EB0..H-EB3` (`ALPHA_BOOT=8.8, BA=2.0, D2=2.0`):** `surv_smallprime=0.6908` (`exact_nl=0.6387+-0.0053`, `margin=4.725`), `first_moment=1.0374+-0.0104` (`exact_nl=1.0410+-0.0093`), `pair_loss=1.3111e-5`, 256 `O_48` lattices (`CV_E=0.2618, CV_W=0.1628`) -> `BA=4: 77.739035`, `4x`-surv: `77.824134`.

## 2. Diagnostics (`7/7` PASS), Plan & DESCBK (`verify_descbk_constants`)

- **100 `g`-Side Special-q 12D Lattices (`2,400` Pts, `62..165` b):** `exact_q_div_checks=3600, errs=0`, `od_max=1.3246<1.6`, `cf_sextiles_1_5<=QBINS[0..4]`, `cf_p99=41.49<=50.5`, `cg_sextiles_1_6<=QBINS[0..5]`, yield/`QBINS` `mean=2.51x, med=2.19x, min=1.08x>=1.00`. Miniature `u=5,13,2`: `0/100` & `0/224` zeros, `pooled_oe_fail=0.7935<0.85`.
- **Plan Summary:** `nodes=66`, `mu_min=2005.66>=2000`, `p0_h5_max=0.001`, `p0_max=0.011`, `Phi_tree=0.5268<=0.60`, `E[runs/log]=2.113271`, `c_det_one=271.0`, **`two_logs<=77.211704050`**, **`claim<=77.637235291`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|7.015|`seg_desc_sieve_hit8` (`46/8=5.75`, `0` errs) + `1.26` `=7.01<=7.015`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`BOUND_CELL`|24.0|`4.5+30/(0.70*R)`|`_desc_bound_q2_line8` (`4.375<=4.5`, `max_ov=26.5<=30`, `R=2..150` ratio `>=0.7087>=0.70`, `q<=45,301<<2^{63}`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (`1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^{40}|32e9|`univ_boot_o48_wc_ir_int=30,483,760,000` (`O(k)`-cached `l2_48d`, limbs `(5,9,12,7,4)`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
