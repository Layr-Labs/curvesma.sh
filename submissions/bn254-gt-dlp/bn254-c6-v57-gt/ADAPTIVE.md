# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot (DF Root, Asymmetric `(f,g)` Descent, 1-Rung T2 ECM) and Live MONIC_M1 C6 Diagnostics

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Fresh-e Kept-Candidate Boot (`pure_k1_boole_wald_iid_dp_boot`)

*(Numeric summaries in §§1–2 are superseded by §§4–6; arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.)*

Production BN254 C6 runs pure `k=1` zero-retry Boole descent (`LB=59.0, p0_floor=0.001`, dense `cells[2..117]`, 64-node DP DAG: 62-row asymmetric `(f,g)` `plan59` `R in [8,98]` + 2 bottom `[54.4,59.0]` nodes `R=72`, `b_main=64, jc=54.4, (64,64), exc=0.220, t_run=2^{112}` u) inside unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`TORSION=12, PAD=0.05, SEP=0.60, W<=B1, MR=110`) + Kronecker-NTT3/BLS MPE Stage 2, outward-rounded `2.0*psurv512_hi` (`mesh=512, SURV_DM=10`), `boot=[185,80,11,1], ea=[3,1225]` (`x_EA=62.9375`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node scans once, enforces pre-norm (`|a_k|,|b_k|<2^{48}, ncrt=44`) and post-norm gates, strips `<=2^{20}` (`tdiv20`, `<=2^{59}` rough residuals via `strip_price`, `<=2^{32}` in boot Steps A–D), and takes its first usable relation (`k=1`; `M=0` aborts). On `g`-side `[59..185]`, `median_ng=459..464` b vs `median_nf<=1,082` b; asymmetric 13-tuple `plan59` decouples `(Q_g,AS_g,W_g,Z_g)` from `(Q_f,AS_f,W_f,Z_f)` with zero new premises. **H5** (`P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`) gives `Phi_tree<=0.60` (§4: `<=0.555527` over `462.55` slots). **H5-W** bounds survivors via `2.0*psurv512_hi` at `QBINS_LO`. **H-ECM/H-SEP (`>=0.60`)** give `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`158` targets/`182,273` intervals, `min_iv_ratio=1.005406`; Suyama-12 isolation `51/53, 61/63, 43/45`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot=[185,80,11,1], ea=[3,1225]`):**
 - **Rule & DF root:** Uniform `e in [0,r-1]`, Bareiss LLL (`<=2^{40}` Ir), keeps `O_K`-primitive distinct-`|N_g|` vectors in `{b_k} U {b_i+-b_j}` (`|a_k|<2^{127}, |b_k|<2^{159}`, `86.012/144` mean kept, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.9375}` (early abort `>2^{1225}`, 2-gate ECM). DF root `P` (`|P|<=2^{60.4664}` B, peak `<2^{64}` B); Step B (`<=2^{58.273}` Ir, charged `2^{59}` Ir) deferred past Gate-2. `W_l=fix_b+K_l*(sb_b+IDEAL+BOOT_KEEP_IR)+S_l*g1_ecm+S_{2,l}*g2_ecm`.
 - **H-EB0:** `E[surviving kept]<=E[S_l]` via `2.0*psurv512_hi(m-10)` (`smallprime=1.1142`, nonlinear `1.0818, SE=0.0079, +3SE=1.1055<=1.4650`).
 - **H-EB0-2G (joint 2-gate survival):** `b_mid=137.75, tau_2=840`, `E[Gate-2 survivors]<=E[S_{2,l}]` via `At2(m)=min(At(m),2.0*sum_u w(u)*psurv512(m-min(1225,u+8)-10,min(1225-u,840)))`. Live `part='boot_evidence'` (`tau_2/tau_1=0.6875`, `use_obs` enforcing `N2<=2^{tau_2}` jointly with Gate 1): `u=-3` (`40` lat, `3,416` kept, `230/308.5=0.7455, D2=0.3728, ctrl=199, use=10/12.0=0.8329`) & `u=5` (`20` lat, `1,707` kept, `28/48.7=0.5754, D2=0.2877, ctrl=30`).
 - **H-EB1:** `E[usable kept]>=(1/2)E[sum ea_mass0(m)]` (`ALPHA_G=-0.946`; 256-lat `mean_s16=16.3632` vs `15.1721`, linear `1.0301 [-3SE=1.0078]`, nonlinear `1.0306 [-3SE=1.0054>=1.0>>0.50]`; `u=-3,5` CI95 `>=0.976`; `joint_ea_mini_audit(-3,40)` `use_obs=10/12.0=0.8329>>0.50`).
 - **H-EB2/H-EB3:** `8/944,091` kept pairs share a prime `>2^{16}` (`max_shared=20` b, corr `0.9980, SE 0.0181`; miniature `kappa_hat=1.9008 [u=-3], 1.4831 [u=5] << 2^{30}`). H-EB3 asserts production means lie within 3-SE of 256-lat sample means.
3. **Naive-PGF Counterexample (`verify_threshold_counterexample`):** Pure `k=1` Boole avoids `G(psi)` and `psi^k`.

## 2. Scoped Diagnostics (`part="diagnostics"`, `~3.0s`, `6/6` PASS; exploratory)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals (`q>1024`) + 6 live replays: `0/100` zeros vs `19.80` bounds, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318`), all Fano `<=1.50`; H5-W `surv_d1/ctrl=0.9763<1`.
2. **24 Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails), sextiles below `QBINS` (`R=4` min `1.49`, `R=16..128` min `1.03>=1`), size headroom `min=2.74x, med=5.61x`.
3. **Quadratic-Tower Analogues (`u=13,p=79`; `u=2,p=13`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`), 64 live `k=1` roots + 9,870-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. Direct `t_dense=0.45` 10-Scale H3 Ladder & Rectangular Normal-Equation BW (Zero `H-trim` / Zero `L-LA`)

Stage-3 runs singleton/clique purge, degree-preserving trim directly to `TEXC_REL=1.0e-5`, zero-column-loss `_dc`-guarded Markowitz merge to `W=50` (`W_ROW=50.5`), and Boudot pivots `L_rec`. No target-surplus-6 (`L-LA`/`H-trim`) trimming: rectangular live Schur `A_rect=[M_prod|S_prod]` (`R_live<=N_sw<=1.30e-5 U', C_live<=ncols<=1.35e-6 U', D=C_live+5`) enters `A'=Lambda_2 A_rect^T Lambda_1 A_rect` directly (`RANK-BRIDGE.md`, Thms. 1–4), so Krylov depth scales with `C_live`, not `N_sw`.

**Explicit Column Band (`t_dense=0.45, p>2^{28.8}`) & Exact Elementary Ideal Ceiling for `p<=2^{28.8}`:** In `verify_live_filtsim_z6` and the 10-scale `2^{20}..2^{29}` H3 ladder (`56` runs: consecutive seeds `901..904` on `20..24,29`, `901..908` on `25..28`; `exc=0.220, W=50, TEXC_REL=1.0e-5`, exact `li(x)` normalization, 2-core cutoff `Av=min(28.8, max(8.0, log2(1.6067e-3*U/25)+log2(3)))`), every prime in `(2^{28.8},2^{64}]` is modeled explicitly (`w_mid(56.98)=0.0000`). For ALL rational primes `p<=2^{28.8}`, set `X=467,373,275` (exact integer check `X^5>=2^{144}`), wheel `M=2*3*5*7*11*13=30,030`, `phi(M)=5,760` (enumerated live in `c6_adaptive.py` and `verify_bn254_v6.py`). Every rational prime `p<=X` is in `{2..13}` or coprime to `M`, so `pi(X)<=6+ceil(X/M)*phi(M)=89,648,646` unconditionally (zero PNT). Since every rational prime splits into `<=48` prime ideals in `O_{K_f}` and `<=12` in `O_{K_g}` (`sum e_i f_i=[K:Q]`), ALL prime ideals (hence ALL prime-ideal orbits, with zero `/6` orbit-size division and zero splitting/ramification assumptions) above `p<=2^{28.8}` total deterministically **`<=60*89,648,646=5,378,918,760`** (`<=3.7914e-8 U'` at `U'=2^{56.977397}`).

**H3 10-Scale Evidence (`2^{20}..2^{29}`, `56/56` zero-loss):** All 10 scale means strictly decrease across `N_sw/U` (`1.884e-5..1.084e-5`), `R_live/U` (`1.621e-5..1.041e-5`), `ncols/U` (`1.216e-5..9.062e-7`), and `C_live/U` (`9.534e-6..4.762e-7`), with `min_ncols_25..29=37,61,111,230,432`, `inv_log_beta_ncols=6.624`, `max_rel_fit_err<0.65`, `2^{29}` `k5_mean=7.434` (`max=7.523<8.50=K5_CAP`), `tab_r_mean=0.6025<1.00`. Adding the exact elementary ceiling `<=3.7914e-8 U'` to `2^{29}` `ncols/U` gives `<=9.4410e-7<=1.35e-6=NC27` (`1.430x` margin; `2.835x` above `2^{29}` `C_live/U`, `6.031x` above max extrap `2.239e-7`); `NU_SW_CAP=1.30e-5` (`1.200x`), `NU_L_CAP=1.25e-5` (`1.201x`). Trimming + CSR-transpose build (`<=2^{26.02}` Ir/rel at `4,096` passes) fits inside `2^{28}` Ir/rel in `misc`. Live Python checks run directly at `exc=0.220, W=50, t_dense=0.45` (`u16->u17`, `0` col loss, `0` kernel errs), alongside genuine zero-aggregation algebraic `C_6` STNFS relations (`verify_live_genuine_c6_relation_filter`: post-purge `rank(M)=32/32`, `nullity=1`, live normal-equation BW recovery).

## 4. Plan-Dependent Numbers in this Package

Exact dense `cells[2..117]` (`116/116` exact) + DP asymmetric `(f,g)` `plan59` (`62` rows `R in [8,98]`) + 2 bottom `[54.4,59.0]` nodes (`R_bot=72`, `64` nodes, `b_main=64, jc=54.4, (64,64), exc=0.220, BA=D2=2.0`, `two_logs<=78.207049`): `boot_cfg=[185,80,11,1], mu_min>=513.076>=500, p0_max<=3.883e-3<=0.005, bot_mu={'f':1999.3,'g':1843.4}, Phi_tree<=0.555527<=0.60, E[runs/log]<=2.249853<=2.50, boot_prob=6.258e-15, min_iv_ratio=1.005406, boot_root_bytes<=2^{63.4664}` B `<2^{64}` B.

## 5. KNAP: Boot-Root Gate Knapsack (`proof.md` §9)

Default run (incl. boot bottom `[54.4,59.0)` Boole `bbw=1.3132e25, bbp=0.010022, bbc=9.248`; worst row in brackets): `w_dag_one=1.3187e27` (`2.1130e27`), `Phi_tree<=0.555527` (`0.857253`), `c_det_one=462.55` (`702.71`), `E[runs/log]<=2.249853` (`7.005413`), `two_logs<=78.207049` (`80.4424`), claim `79.557781062` (`KNAP_off` `80.205908`). Argmax rows (`w,phi`: `4x(59,65), 1x(85,90), 6x(160,165); B (180,185)`; `c_det`: `4x(59,65), 1x(90,95), 6x(160,165); B (175,180)`), maximizing over all admissible multisets under `cof<=2^{1225}` (`boot_gate_knapsack_ok=True`).

## 6. DESCBK: Three Descent Constants at Proved Values

|Constant|Typed|Now|Value proved (default run, block `descbk`)|
|---|---:|---:|---|
|`PAIR_SETUP`|7.7088e7 Ir|65,888,196 Ir|`univ_pair_setup_p59_ir_int` (`live_bareiss_12d_lll`): worst-case 12D Bareiss LLL (`9/10`) for minors `<=(2^{59}-1)^2` + setup|
|`FIX_LLL`|1,099,511,627,776 Ir|960,960,331,872 Ir|`univ_boot_wc_ir_int`: worst-case boot 12D Bareiss LLL across all `e`|
|`OMEGA_BITS`|16|20|`tdiv20` strips all primes `<=2^{20}` (`pi(2^{20})=82,025`), so `nb`-bit composite has `<=nb//20` factors|

DESCBK (`part='descbk'`, `which='a'/'b'`): toggling `PAIR_SETUP, FIX_LLL, OMEGA_BITS` lowers claim; others keep typed values (`descbk_constants_ok=True, shipped_equals_declared=True`).
