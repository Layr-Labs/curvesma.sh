# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot (DF Root, Asymmetric `(f,g)` Descent, 1-Rung T2 ECM under H-SEP & psurv512_hi) and Live MONIC_M1 C6 Diagnostics

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Fresh-e Kept-Candidate Boot (`pure_k1_boole_wald_iid_dp_boot`)

*(Numeric summaries in §§1–2 are superseded by §§4–6; arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.5.)*

Production BN254 C6 preserves the pure `k=1` zero-retry Boole descent framework (`LB=59.0`, `p0_floor=0.001`, exact dense theta-series `cells[2..117]`, 64-node DP DAG: 62-row asymmetric `(f,g)` `plan59` `R in [8,98]` + 2 peel-aligned bottom `[54.4,59.0]` nodes at `R=72`, `b_main=64.0`, `jc=54.4`, `sym (64,64), exc=0.220`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`) with assembled arithmetic (`KERNELS.md` §4), 1-rung T2 Suyama-12 ECM (`TORSION=12, PAD=0.05, SEP=0.60, W<=B1, MR=110`) + Kronecker-NTT3/BLS MPE Stage 2, outward-rounded `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[185,80,11,1]`, `ea=[3,1225]` (`x_EA=62.9375`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<=2^{20}` via `tdiv20` (`<=2^{59}` rough residuals via `strip_price`, `<=2^{32}` in boot Steps A–D), and takes its first usable relation (`k=1`; `M=0` aborts). On `g`-side special-q nodes `[59..185]`, `median_ng` stays `459..464` b while `median_nf` grows to `1,082` b; asymmetric 13-tuple `plan59` rows decouple `(Q_g,AS_g,W_g,Z_g)` from `(Q_f,AS_f,W_f,Z_f)`, avoiding redundant `g`-side large primes with zero new premises. Under **H5** (`P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`), Boole bounds `Phi_tree<=0.60` (§4: `0.555526` over `462.55` slots). **H5-W** bounds gated survivors via `2.0*psurv512_hi` at `QBINS_LO`. **H-ECM** & **H-SEP (`>=0.60`)** give `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`158` targets / `182,273` intervals, `min_iv_ratio=1.005406`; Suyama-12 isolation `51/53, 61/63, 43/45`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot=[185,80,11,1], ea=[3,1225]`):**
 - **Rule & DF root:** Uniform `e in [0,r-1]`, Bareiss LLL (`<=2^{40}` Ir), keeps `O_K`-primitive distinct-`|N_g|` vectors in `{b_k} U {b_i+-b_j}` (`|a_k|<2^{127}, |b_k|<2^{159}`, `86.012/144` mean kept, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.9375}` (early abort `>2^{1225}`, 2-gate ECM, `STORAGE.md` §3.5). DF root `P` (`|P|<=2^{60.4664}` B, peak `<2^{64}` B); Step B (`<=2^{58.273}` Ir, charged `2^{59}` Ir) deferred past Gate-2. `W_l=fix_b+K_l*(sb_b+IDEAL+BOOT_KEEP_IR)+S_l*g1_ecm+S_{2,l}*g2_ecm`.
 - **H-EB0:** `E[surviving kept]<=E[S_l]` via `2.0*psurv512_hi(m-10)` (`smallprime=1.1142`, exact nonlinear `1.0818`, `SE=0.0079`, `+3SE=1.1055<=1.4650`).
 - **H-EB0-2G (joint 2-gate survival heuristic):** For `b_mid=137.75, tau_2=840.0`, `E[Gate-2 survivors]<=E[S_{2,l}]` via `At2(m)=min(At(m),2.0*sum_u w(u)*psurv512(m-min(1225,u+8)-10,min(1225-u,840)))` (exploratory joint heuristic, not implied by marginal `H-EB0`). Live `part='boot_evidence'` (`tau_2/tau_1=0.6875`, with `use_obs` enforcing `N2<=2^{tau_2}` jointly with Gate 1): `u=-3` (`40` lat, `3,416` kept, `230` vs `308.5`, `0.7455`, `D2` `0.3728`, `ctrl=199`, `use=10/12.0=0.8329`) & `u=5` (`20` lat, `1,707` kept, `28` vs `48.7`, `0.5754`, `D2` `0.2877`, `ctrl=30`).
 - **H-EB1:** `E[usable kept]>=(1/2)E[sum ea_mass0(m)]` (`ALPHA_G=-0.946`; 256-lat `mean_s16=16.3632` vs `15.1721`, linear `1.0301` [`-3SE=1.0078`], exact nonlinear `1.0306` [`-3SE=1.0054>=1.0>>0.50`]; `u=-3,5` CI95 `>=0.976`; `joint_ea_mini_audit(-3,40)` enforces `N2<=2^{tau_2}` on `use_obs`: `10/12.0=0.8329>>0.50`).
 - **H-EB2 & H-EB3:** `8/944,091` kept pairs share a prime `>2^{16}` (`max_shared=20` b, corr `0.9980`, `SE 0.0181`; miniature `kappa_hat=1.9008` [`u=-3`], `1.4831` [`u=5`] `<<2^{30}`). H-EB3 asserts production means lie within 3-SE of 256-lat sample means.
3. **Naive-PGF Counterexample (`verify_threshold_counterexample`):** Pure `k=1` Boole avoids `G(psi)` and `psi^k`.

## 2. Scoped Multi-Regime Empirical Diagnostics (`part="diagnostics"`, `~3.0s`, `6/6` PASS; exploratory, not unconditional proofs)

1. **Authentic `MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals (`25` each `f/g` ctrl/d1, `q>1024`) + 6 live replays incl. 2 depth-2 chains: `0/100` zeros vs `19.80` bounds, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318`), all 4 Fano `<=1.50`; H5-W `surv_d1/ctrl=741.64/759.64=0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands gated (`0` fails), `cf`/`cg` sextiles below `QBINS` (`R=4` min `1.49`, `R=16..128` min `1.03>=1.0`), size headroom `min=2.74x, med=5.61x`.
3. **Scaled Quadratic-Tower Structural Analogues (`u=13, p=79` and `u=2, p=13`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`) and 64 live strict-`k=1` roots + 9,870-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: H-trim and H3-left

v43b prices LA on the ladder's final matrix (`N_l<=0.0000455 U'`), trimming to `texc=max(2,floor(3.5e-5 U'))` and stopping at `N_sw-ncols` = `0.9583..1.0000x texc` (`1.0000x` across `2^{24}..2^{29}`). L-LA runs the same peel/trim/merge pipeline with `texc=6` (`verify_live_filtsim_z6`, `hx_z6.py`): `N_l^sim` rows, `N_l=N_l^sim-6` cols (`D=N_l+5`), pricing `la`/`gen` at `N_l^sim<=c+6`.
**H-trim:** `c<=c_old` (`texc=floor(3.5e-5 U')`); uncollapsed (`>=100`-col, `W>=20`) merges keep `TAB_R_CAP`, `W<=22.5`, `K5<=1.15 K5_CAP`, reaching surplus `6` in `<=2^{12}` passes (`<=16,551.6<=2^{16}` Ir/rel + `8,192` Ir/drop -> `4096` passes `<=2^{26.02}`, `485` predicted `<=2^{22.94}` vs `2^{28}` in `misc`). Evidence: `31` finite-scale `2^{17} exc=0.415 W=22` `trim_pairs` (`texc_old=32` vs `6`, `0` lost cols/back-sub errs), `2^{14}` `live_trim_pair` (`20` vs `6`), and live `part='filtsim'` at `exc=0.220` (`log2U=15, texc=6`: `ncols=24, avg_w=22.10, k5=8.3056, tab_r=0.6834`; `log2U=17, seed=901, texc=6`: `ncols=47`, `0` lost cols). On `29` uncollapsed `trim_pairs` (`2` collapsed `41, 80`), `cols` drop `0.257..0.784x`, `tab_r<=0.703`, `W<=22.12<=22.5`, `K5` ratio `<=1.0678<=1.15`, passes `<=14.50 ln S0` (`S0<=0.0023 U'`, max `80`, `<=485<=2^{12}` at `2^{56.978}`). Transferring merge-stability from `2^{17} exc=0.415` to `2^{56.98} exc=0.220` is explicitly part of `H-trim`.
**H3-left:** `c_old/U'<=NC27=2.8e-6` (`2^{27}` mean `2.63e-6`, `1.24x` `2^{28}` `2.27e-6`, `1.365x` `2^{29}` `2.05e-6`). `h3_scale` lists all 10 scales `2^{20}..2^{29}` (`2.432e-5..2.05e-6`, all 10 strictly decreasing in `N_sw/U, N_l/U, ncols/U`, doubling ratio `<=0.9051`, `min_ncols_25=100, 27=345, 28=595, 29=1,077`, `inv_log_beta_ncols=6.724`, `max_rel_fit_err=0.0992`) and 3 extrapolations at `2^{56.978}` (`1.680e-8`, `7.166e-10`, `5.143e-7`; `NC27>=5.444x` largest). `K5<=1.15 K5_CAP=9.315`; `TAB_R_CAP=1.00`.

## 4. Plan-Dependent Numbers in this Package

Exact dense `cells[2..117]` (`116/116` exact) + DP asymmetric `(f,g)` `plan59` (`62` rows `R in [8,98]`) + 2 peel-aligned bottom `[54.4,59.0]` nodes (`R_bot=72`, `64` nodes, `b_main=64.0, jc=54.4`, `(64,64), exc=0.220`, `BA=D2=2.0`, `two_logs<=78.207049`): `boot_cfg=[185,80,11,1]`, `mu_min=513.077>=500`, `p0_max=3.883e-3<=0.005`, `bot_mu={'f':1999.3,'g':1843.4}`, `Phi_tree=0.555526<=0.60`, `E[runs/log]=2.249852<=2.50`, `boot_prob=6.258e-15`, `min_iv_ratio=1.005406`, `boot_root_bytes<=2^{63.4663}` B `<2^{64}` B.

## 5. KNAP: Boot-Root Gate Knapsack (`proof.md` §9)

**Values** (default run, incl. boot bottom `[54.4,59.0)` Boole `bbw=1.3132e25`, `bbp=0.010022`, `bbc=9.248`; worst row in brackets): `w_dag_one=1.3187e27` (`2.1130e27`), `Phi_tree=0.555526` (`0.857253`), `c_det_one=462.55` (`702.71`), `E[runs/log]=2.249852` (`7.005413`), `two_logs<=78.207049` (`80.4424`), claim `79.508848361` (`KNAP_off` `80.174875`). Argmax rows (`w`, `phi`: `4x(59,65), 1x(85,90), 6x(160,165); B (180,185)`; `c_det`: `4x(59,65), 1x(90,95), 6x(160,165); B (175,180)`), maximizing over all admissible multisets under `cof<=2^{1225}` (unchanged `v56` 1-gate knapsack, `boot_gate_knapsack_ok=True`).

## 6. DESCBK: Three Descent Constants at Proved Values

|Constant|Typed|Now|Value proved (default run, block `descbk`)|
|---|---:|---:|---|
|`PAIR_SETUP`|7.7088e7 Ir|65,888,196 Ir|`univ_pair_setup_p59_ir_int` (`live_bareiss_12d_lll`): worst-case 12D Bareiss LLL (`9/10`) for Gram minors `<=(2^{59}-1)^2` + setup|
|`FIX_LLL`|1,099,511,627,776 Ir|960,960,331,872 Ir|`univ_boot_wc_ir_int`: worst-case boot 12D Bareiss LLL across all `e`|
|`OMEGA_BITS`|16|20|`tdiv20` strips all primes `<=2^{20}` (`pi(2^{20})=82,025`), so `nb`-bit composite has `<=nb//20` factors|

DESCBK (`part='descbk'`, `which='a'/'b'`): toggling `PAIR_SETUP`, `FIX_LLL`, `OMEGA_BITS` lowers the claim; all other constants keep typed values (`descbk_constants_ok=True`, `shipped_equals_declared=True`).
