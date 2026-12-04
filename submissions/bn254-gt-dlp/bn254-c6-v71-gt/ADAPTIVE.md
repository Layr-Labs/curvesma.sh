# ADAPTIVE.md: Hardened Pure `k=1` Boole Descent (`mu_min>=2000`, `p0=0.001`), Exact `r<=12` Factorial-Moment Markov (`g===1.0`), Zero `H-EB0-3G`/`H5-W`, Enforced 48D `O_48` Boot & Proved `DESCBK`

## 1. Hardened Pure `k=1` Zero-Retry Boole + Exact Factorial-Moment Markov + Zero `H-EB0-3G` / Zero `H5-W`

Production BN254 C6 uses pure `k=1` zero-retry Boole descent (`LB=59.0`, uniform `p0=0.001` across all 64 nodes: 62-row 15-column asymmetric `plan59` over exact `cells[1..117]` + `2` zero-child `(54.4,59.0)` leaf bottom nodes at `R=73`, `mu_min>=2000.17>=2000`, `p0_max=0.001000`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate 48D `O_48` boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[170,74,12,1]`, `ea=[3,1115]` (`x_EA=62.4688`), Dickman tail (`kmax=42, nt=280, prec=220`).

### 1.1 Deterministic Offspring Caps & Exact `r<=12` Factorial-Moment Markov (`fractional_offspring_terms=0`, `v70_det_offspring_ok=True`)

**Every child count in the entire descent recurrence is enforced deterministically by the relation acceptance predicate:**
1. **Zero-Child Bottom Leaves (`(54.4, 59.0)` at `R=73`):** Accepted bottom relations are `2^{54.4}`-smooth with `0` omitted FB primes `<2^{54.4}` -> deterministically `0` children (`bot_mu>=(2116.66, 2012.96)`, `bot_p0=(0.001, 0.001)`).
2. **DAG Nodes (`62` rows of 15-col `plan59`, `[v, B_Q, side, A_u, A_v, i, j, R, 1, A_ug, A_vg, i_g, j_g, k_f, k_g]`):** LP children `>=2^{59}` are bounded deterministically by `(i, j, i_g, j_g)`; missing-FB children `<2^{59}` are bounded deterministically by rejecting any omitted prime `<2^{54.4}` and rejecting `> k_f` primes on `f`-side or `> k_g` primes on `g`-side in `[2^{54.4}, 2^{59.0})` (`k_f+k_g in [6, 19]`, worst-case `0.001` & `max(bot_W)` per child).
3. **48D `O_48` Boot Root (`K_boot=20`, Deterministic `KNAP-2G`):** LP children `>=2^{59}` are bounded deterministically by `fd_bounds.py::boot_gate_knapsack` (`KNAP-2G` enforcing Gate-1 `<=1115` and post-ECM Gate-2 `<=560` above `b_mid=123.75`); missing-FB children `<2^{59}` are bounded deterministically by `<= K_boot = 20` primes in `[2^{54.4}, 2^{59.0})` (`bbc=20, bbp=0.020, bbw=1.5948e+25`).
4. **Preprocessing-Independent `g===1.0`, Exact `r<=12` Factorial-Moment Markov & Deterministic Stage-3 Lower-Band Gate:**
   - On `[2^{54.4}, 2^{59.0})`, `g===1.0` counts 100% of primes against `(k_f, k_g)` / `K_boot` (zero preprocessing dependence). Using the exact combinatorial identity `C(omega, r) = sum_{|S|=r} 1[prod_{p in S} p | N]` for distinct primes and Markov's inequality, `Pr[omega >= k+1] <= min_{1<=r<=12} E[C(omega, r)] / C(k+1, r)` via exact `r`-fold discrete convolution `CONVS[1..12]` with upper-endpoint `rho(max(0, u - (r*545+s)/590))/rho(u)` and a 2-term per-side union bound `Pr[M_f >= k_f+1 or M_g >= k_g+1] <= tail(u_f, k_f) + tail(u_g, k_g)` — **zero Poisson, zero independence, zero cross-side independence, zero conditional offspring law**. Exhaustively verified live in `fd_bounds.py::verify_v70_det_offspring` over all `77,973` `128`-smooth integers in `(2^{21}, 2^{22}]`: empirical `E[C(omega, r)] / Dickman_upper = {1: 0.9366, 2: 0.9229, 3: 0.9679} < 1.0`, plus live `kappa_rho(u, t)` monotonicity in `u`.
   - On `[2^{30}, 2^{54.4})`, Stage-3 deterministically checks `sum_{p in O_lo} kappa_rho(u_max, log2(p)/59)/p <= EPS_LO_DET = 2e-4` before descent begins (Markov abort `<= 2.0998e-8` explicitly charged in `FIX-U`), eliminating all preprocessing-dependent lower-band estimates from descent.

### 1.2 Zero `H5-W`, Uniform-Random Selection & Deterministic Child `QBINS`+$\alpha$ Gate (Cantelli `H5` Framing)

- **Zero `H5-W` (100% Deterministic Node Work):** Every DAG node scans 100% of `W[R]` (zero early stopping) and enforces a deterministic survivor processing cap `S_cap = ceil(2.0 * BS_0)` (`DAG_SURV_X = 2.0`, `>= 4x` true mean survivors since `A4` already includes `2.0 * psurv512_hi`), making every node's work deterministically `<= Eg_det` and eliminating `H5-W` completely.
- **No First-Hit Bias & No Exceptional Lattice Classes:** From all usable relations collected in the full ball `W[R]`, the algorithm selects one **uniformly at random** among those whose children pass a deterministic 12D Bareiss-LLL `QBINS`+$\alpha$ lattice-quality gate (`orth_defect_12th < 1.6`, 6 norm-sextile ceilings `<= QBINS`, small-prime `alpha <= ALPHA_F/G`). Every reached descent node is deterministically `QBINS`-certified (`100/100` live production special-$q$ 12D lattices pass across `62..165` bits in `part="diagnostics"`, `orth_defect_12th_max = 1.3289 < 1.6`).
- **Explicit Cantelli Framing (`H5`):** On any `QBINS`+$\alpha$-certified 12D lattice with standard NFS single-norm mean `E[M] >= mu >= 2000.17` (`H1-desc`) and bounded pairwise dispersion `Var(M) <= 2*mu` plus residual floor `0.001`, unconditional Cantelli's inequality yields `Pr[M=0] <= max(0.001, (1 + 0.5*mu)^{-1}) = 0.001` uniformly across all 64 nodes (`Phi_tree <= 0.5480 <= 0.60`, `E[runs/log] <= 2.212389 <= 2.50`).

### 1.3 Zero `H-EB0-3G` & Enforced 48D `O_48` Boot (`ea=[3,1115]`, `FIX_LLL=170e9`)

- Each fresh-`e` attempt runs 48D pure-integer `l2_48d` on the certified `O_48` integral order (`boot_dp.py::verify_o48_order_and_l2`, `ok=True`, `disc_log2=269.02549`, Rouche `ng_hi=2,113` b covered by 40-prime CRT `2,159` b) with **enforced deterministic caps `PC=160,000` passes, `SRC=360,000` total size-reductions, and `(5,9,12,7,4)` limbs** (`univ_boot_o48_wc_ir_int = 165,792,560,000 <= 170e9 = FIX_LLL`; `0` aborts on live replay).
- **Zero `H-EB0-3G` (`At2(m) === At(m)`):** `BOOT_3GATE_ON = False`. **100% of Gate-1 survivors (`C <= 2^{1115}`, `3.4945e-6`/lattice) are billed for full Stage-1 (`x_EA -> 123.75`) + Stage-2 (`123.75 -> 144.5625`) ECM**, completely eliminating all intermediate-gate survivor heuristics. Post-ECM Gate-2 (`C_2 <= 2^{560}`) is used purely deterministically inside `KNAP-2G` to bound child counts.
- **Population-Space Boot Premises (`H-EB0`, `H-EB1`, `H-EB2`, `H-EB3`, `ALPHA_BOOT=8.8, BA=2.0, D2=2.0`):**
  - `H-EB0`: Gate-1 survival `<= 2.0*psurv512_hi(m-10)` (`surv_smallprime_factor = 0.6987`, `surv_exact_nl = 0.6474 +- 0.0051`, `margin = 4.606`).
  - `H-EB1`: `E[U(e)] >= c_st_min * E[E(e)] / 2.0` (`first_moment_factor = 1.0383 +- 0.0098`, `-3SE = 1.0089 >= 1.0`; exact NL `1.0416 +- 0.0088`, `-3SE = 1.0152 >= 1.0`; exhaustive `boot_mini` `u=-3,5` 95% CI LBs `>= 0.50`, plus matched 2-gate + `K_mini=4` check in `part="boot_evidence"`).
  - `H-EB2` & `H-EB3`: `pair_loss = 2.390e-5 << 1`; 256 i.i.d. 48D `O_48` lattices (`CV_E=0.2568, skew_E=+0.112, CV_W=0.1184, skew_W=+0.106`) give `p_boot >= 1.5135e-15` (`BA=4.0` -> `77.769437`, `4x`-surv -> `77.823146`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **100 Live Production Special-q 12D Lattices (`verify_100_prod_sq_qbins`):** 100 fresh split primes across `62..165` bits, live 2-stage Bareiss LLL reduced: **`100/100` pass `QBINS` gate**, **`orth_defect_12th_max = 1.3289 < 1.6`**.
2. **`MONIC_M1` Miniature (`u=5`):** 100 matched-`q` ideals + 6 live replays (2 two-hop chains): `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`.
3. **24 Production Special-q + 24 Boot 12D Lattices + Quadratic-Tower Analogues (`u=13, 2`):** `3,456` boot candidates gated (`0` fails), `0/224` zeros (`u=13`), `pooled_oe_fail=0.7935<0.85` (`u=2`).

## 3. L-LA via Unconditional Cauchy-Binet Gram Operator (`exc=0.075`, `W=20`, `_seg_mont4_cios=162<=167` Ir)

50-run 9-scale `2^{20}..2^{28}` `W=20` `H3` ladder (`exc=0.075, TEXC_REL=6.0e-6`, 50/50 zero-loss, `min_ncols_28=67>=50`, `max avg_w<=20.00`, `max N_sw_U_28<=6.266e-6<8.0e-6`, `exc_crit=0.070328<0.075`, `h=0.997327`) feeds unmodified `M_gram = M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167`, `bw=(640,40)`, `mem_1own<=2^{59.5664}` B) -> **`la<=2^{72.021648105}`, `gen<=2^{66.652564711}`**.

## 4. Plan-Dependent Numbers & `KNAP-2G`

62-row 15-col `plan59` + `2` zero-child `(54.4,59.0)` bottom leaves (`R=73`, `bot_mu>=(2116.66, 2012.96)`, `bot_p0=(0.001, 0.001)`, `DAG_SURV_X=2.0`, `FACT_R_MAX=12`, `EPS_LO_DET=2e-4`, `K_boot=20`, `boot=[170,74,12,1], ea=[3,1115], b_mid=123.75, tau2=560.0`, `At2===At`): `mu_min>=2000.17`, `p0_max=0.001000`, `Phi_tree<=0.5480`, `E[runs/log]<=2.212389`, `boot_prob>=1.5135e-15`, `boot_root_bytes<=2^{62.9976}` B, `bbw<=1.5948e+25, bbp=0.020, bbc=20`, `w_dag_one<=7.6827e+26`, `c_det_one=548.0`, **`two_logs<=77.634962961`**, claim **`<=77.620768474`**.

## 5. DESCBK & Line-Bound Kernel (`verify_descbk_constants`, `verify_v70_bound_and_mont4`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|Verbatim 9-op `tbnz` `desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`BOUND_CELL`|24.0|`4.5+30/(0.70*sqrt(R))`|Live-emulated `_desc_bound_q2_line8` (`4.375<=4.5`, `max_ov=26.5<=30`, exact 64b non-wrapping proof `0<=q(x),thr<2^{63}` prod max `238`, `theta_3^{11}/theta_3^{12}>=0.70958`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (2-stage `1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|170,000,000,000|`univ_boot_o48_wc_ir_int=165,792,560,000` (enforced `PC=160k, SRC=360k`, limbs `(5,9,12,7,4)`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
