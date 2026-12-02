# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot (DF Root, 1-Rung T2 ECM under H-SEP & psurv512_hi) and Live MONIC_M1 C6 Diagnostics

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Fresh-e Kept-Candidate Boot (`pure_k1_boole_wald_iid_dp_boot`)

*(Numeric summaries in §§1–2 are superseded by §§4–6; arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.5.)*

Production BN254 C6 preserves the pure `k=1` zero-retry Boole descent framework (`LB=59.0`, `p0_floor=0.001`, exact dense theta-series `cells[2..117]`, 64-node DP DAG: 62-row `plan59` `R in [8,105]` + 2 bottom `[55.0,59.0]` nodes at `R=68`, `b_main=64.0`, `jc=55.0`, `sym (64,64), exc=0.290`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`) with assembled arithmetic (`KERNELS.md` §4), 1-rung T2 Suyama-12 ECM (`TORSION=12, PAD=0.05, SEP=0.60, W<=B1, MR=110`) + Kronecker-NTT3/BLS MPE Stage 2, outward-rounded `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[185,80,11,1]`, `ea=[3,1225]` (`x_EA=62.9375`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<=2^{20}` via `tdiv20` (`<=2^{59}` rough residuals via `strip_price`, `<=2^{32}` in boot Steps A–D), and takes its first usable relation (`k=1`; `M=0` aborts). Under **H5** (`P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`), Boole bounds `Phi_tree<=0.60` (§4: `0.549185` over `487.56` slots). **H5-W** bounds gated survivors via `2.0*psurv512_hi` at `QBINS_LO`. **H-ECM** & **H-SEP (`>=0.60`)** give `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`164` targets / `191,721` intervals, `min_iv_ratio=1.005406`; Suyama-12 isolation `51/53, 61/63, 43/45`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot=[185,80,11,1], ea=[3,1225]`):**
 - **Rule & DF root:** Uniform `e in [0,r-1]`, Bareiss LLL (`<=2^{40}` Ir), keeps `O_K`-primitive distinct-`|N_g|` vectors in `{b_k} U {b_i+-b_j}` (`|a_k|<2^{127}, |b_k|<2^{159}`, `86.012/144` mean kept, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.9375}` (early abort `>2^{1225}`, 2-gate ECM, `STORAGE.md` §3.5). DF root `P` (`|P|<=2^{60.4664}` B, peak `<2^{64}` B); Step B (`<=2^{58.273}` Ir, charged `2^{59}` Ir) deferred past Gate-2. `W_l=fix_b+K_l*(sb_b+IDEAL+BOOT_KEEP_IR)+S_l*g1_ecm+S_{2,l}*g2_ecm`.
 - **H-EB0:** `E[surviving kept]<=E[S_l]` via `2.0*psurv512_hi(m-10)` (`smallprime=1.1142`, exact nonlinear `1.0818`, `SE=0.0079`, `+3SE=1.1055<=1.4650`).
 - **H-EB0-2G (joint 2-gate survival heuristic):** For `b_mid=137.75, tau_2=840.0`, `E[Gate-2 survivors]<=E[S_{2,l}]` via `At2(m)=min(At(m),2.0*sum_u w(u)*psurv512(m-min(1225,u+8)-10,min(1225-u,840)))` (exploratory joint heuristic, not implied by marginal `H-EB0`). Live `part='boot_evidence'` (`tau_2/tau_1=0.6875`): `u=-3` (`40` lat, `3,416` kept, `230` vs `308.5`, `0.7455`, `D2` `0.3728`, `ctrl=199`) & `u=5` (`20` lat, `1,707` kept, `28` vs `48.7`, `0.5754`, `D2` `0.2877`, `ctrl=30`).
 - **H-EB1:** `E[usable kept]>=(1/2)E[sum ea_mass0(m)]` (`ALPHA_G=-0.946`; 256-lat `mean_s16=16.3632` vs `15.1721`, linear `1.0301` [`-3SE=1.0078`], exact nonlinear `1.0306` [`-3SE=1.0054>=1.0>>0.50`]; `u=-3,5` CI95 `>=0.976`).
 - **H-EB2 & H-EB3:** `8/944,091` kept pairs share a prime `>2^{16}` (`max_shared=20` b, corr `0.9980`, `SE 0.0181`; miniature `kappa_hat=1.9008` [`u=-3`], `1.4831` [`u=5`] `<<2^{30}`). H-EB3 asserts production means lie within 3-SE of 256-lat sample means.
3. **Naive-PGF Counterexample (`verify_threshold_counterexample`):** Pure `k=1` Boole avoids `G(psi)` and `psi^k`.

## 2. Scoped Multi-Regime Empirical Diagnostics (`part="diagnostics"`, `~3.0s`, `6/6` PASS; exploratory, not unconditional proofs)

1. **Authentic `MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals (`25` each `f/g` ctrl/d1, `q>1024`) + 6 live replays incl. 2 depth-2 chains: `0/100` zeros vs `19.80` bounds, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318`), all 4 Fano `<=1.50`; H5-W `surv_d1/ctrl=741.64/759.64=0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands gated (`0` fails), `cf`/`cg` sextiles below `QBINS` (`R=4` min `1.49`, `R=16..128` min `1.03>=1.0`), size headroom `min=2.72x, med=5.51x`.
3. **Scaled Quadratic-Tower Structural Analogues (`u=13, p=79` and `u=2, p=13`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`) and 64 live strict-`k=1` roots + 9,870-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: H-trim and H3-left

v43b prices LA on the ladder's final matrix (`N_l<=0.000078 U'`), trimming to `texc=max(250,floor(6.0e-5 U'))` and stopping at surplus `N_sw-ncols` = `0.9955..1.1383x texc` (`1.003x` at `2^{27}`, `0.9955x` at `2^{28}`), so `N_l^sim>=surplus` (`5.973e-5` at `2^{28}`). L-LA runs the same peel/trim/merge pipeline with `texc=6` (`verify_live_filtsim_z6`, `hx_z6.py`): `N_l^sim` rows, `N_l=N_l^sim-6` ideal cols (`D=N_l+5=N_l^sim-1` with 5 SM cols). LA (`RANK-BRIDGE.md`) keeps `D` unscreened rows and prices `la`/`gen` at `N_l^sim<=c+6`.
**H-trim:** `c<=c_old` (`ncols` at `texc=floor(6.0e-5 U')`); uncollapsed (`>=100`-col, `W>=20`) merges keep `TAB_R_CAP`, `W<=22.5`, `K5<=1.15 K5_CAP`, reaching surplus `6` in `<=2^{12}` passes of `<=2^{16}` Ir/rel (`verify_trim_pairs`: `8+3,196.6+468+3,648+468+7,746=15,534.6<=2^{16}` Ir + `8,192` Ir/dropped row -> `4096` passes `<=2^{25.93}` and `479` predicted `<=2^{22.83}` vs `2^{28}` charged in `misc`). Evidence: `31` consecutive-seed finite-scale pairs at `2^{17}` (`(64,64), exc=0.415, W=22`, `texc_old=32` vs `6`, `0` lost cols/back-sub errs), `2^{14}` `live_trim_pair` (`20` vs `6`), and parameterized `part='filtsim'` (live `exc=0.290` up to `2^{17}`, e.g. `log2U=15, exc=0.290, texc=6`: `<0.4s` in `256 MiB`, `0` lost cols, `ncols=57`, `avg_w=22.44`, `k5=7.414`, `tab_r=0.6821`): cols drop in every pair (`0.181..0.750x`), `N_sw` drops by `>texc_old-6`; on `25` uncollapsed pairs (`>=100` cols; `6` collapsed `22..92`), `tab_r<=0.703`, `W<=22.13<=22.5`, `K5` ratio `<=1.0581<=1.15`, passes `<=14.38 ln S0` (`S0<=0.002 U'`, max `80`, `<=479<=2^{12}` at `2^{56.978}`). Because `exc=0.290` collapses `<100` cols at `2^{17}..2^{26}` when trimmed to `texc=6`, transferring merge-stability from `2^{17} exc=0.415` `trim_pairs` to production `2^{56.98} exc=0.290` is explicitly part of `H-trim`.
**H3-left:** `c_old/U'<=NC27=7.2e-6` at `U'=2^{56.978}` (`N_l^sim/U'<=7.2e-6+6/U'`), rounding up the `2^{27}` mean `6.82e-6` (`1.148x` `2^{28}` mean `6.27e-6`). `h3_scale` lists all 9 scales at `(64,64), exc=0.290, W=22` (`1.2708e-4..6.27e-6`, all 9 scale means strictly decreasing, doubling ratio `<=0.9335`, `min_ncols_all44=64>=60`, `min_ncols_27=893>=800`, `min_ncols_28=1,660>=1,600`, `inv_log_beta=2.962>2.5`, `max_rel_fit_err=0.3427<0.65`) and 3 extrapolations at `2^{56.978}` (`A(log2 U')^{-beta}<=7.25e-9`, power `<=8.53e-11`, `1/N` linear `<=1.356e-6`; `NC27>=5.311x` largest). `K5<=1.15 K5_CAP=8.7975`; `TAB_R_CAP=1.00`.

## 4. Plan-Dependent Numbers in this Package

Exact dense `cells[2..117]` (`116/116` exact) + DP `plan59` (`R in [8,105]`) + 2 bottom `[55.0,59.0]` nodes (`R_bot=68`, `64` nodes, `b_main=64.0, jc=55.0`, `(64,64), exc=0.290`, `BA=D2=2.0`, `two_logs<=78.270750`): `boot_cfg=[185,80,11,1]`, `mu_min=601.823>=500`, `p0_max=3.313e-3<=0.005`, `bot_mu={'f':2166.8,'g':2002.2}`, `Phi_tree=0.549185<=0.60`, `E[runs/log]=2.218205<=2.50`, `boot_prob=4.063e-15`, `min_iv_ratio=1.005406`, `boot_root_bytes<=2^{63.4664}` B `<2^{64}` B.

## 5. KNAP: Boot-Root Gate Knapsack (`proof.md` §9)

**Values** (default run, incl. boot bottom `[55.0,59.0)` Boole `bbw=5.9056e24`, `bbp=0.007354`, `bbc=7.354`; worst row in brackets): `w_dag_one=1.2867e27` (`1.9787e27`), `Phi_tree=0.549185` (`0.859214`), `c_det_one=487.56` (`751.31`), `E[runs/log]=2.218205` (`7.102954`), `two_logs<=78.270750` (`80.4567`), claim `79.977388762` (`KNAP_off` `80.487517204`). Argmax rows (`w`, `phi`, `c_det`): 4x(59,65), 1x(85,90), 6x(160,165); B (180,185), maximizing over all admissible multisets under `cof<=2^{1225}`.

## 6. DESCBK: Three Descent Constants at Proved Values

|Constant|Typed|Now|Value proved (default run, block `descbk`)|
|---|---:|---:|---|
|`PAIR_SETUP`|7.7088e7 Ir|65,888,196 Ir|`univ_pair_setup_p59_ir_int` (`live_bareiss_12d_lll`): worst-case 12D Bareiss LLL (`9/10`) for Gram minors `<=(2^{59}-1)^2` + setup|
|`FIX_LLL`|1,099,511,627,776 Ir|960,960,331,872 Ir|`univ_boot_wc_ir_int`: worst-case boot 12D Bareiss LLL across all `e`|
|`OMEGA_BITS`|16|20|`tdiv20` strips all primes `<=2^{20}` (`pi(2^{20})=82,025`), so `nb`-bit composite has `<=nb//20` factors|

DESCBK (`part='descbk'`, `which='a'/'b'`): toggling `PAIR_SETUP`, `FIX_LLL`, `OMEGA_BITS` lowers the claim; all other constants keep typed values (`descbk_constants_ok=True`, `shipped_equals_declared=True`).
