# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot (DF Root, Asymmetric `(f,g)` Descent, 1-Rung T2 ECM) and Live MONIC_M1 C6 Diagnostics

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Fresh-e Kept-Candidate Boot (`pure_k1_boole_wald_iid_dp_boot`)

*(Numeric summaries in §§1–2 are superseded by §§4–6; arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.)*

Production BN254 C6 runs pure `k=1` zero-retry Boole descent (`LB=59.0, p0_floor=0.001`, dense `cells[2..117]`, 64-node DP DAG: 62-row asymmetric `(f,g)` `plan59` `R in [8,98]` + 2 bottom `[54.2,59.0]` nodes `R_bot=75`, `b_main=64, jc=54.2, (64,64), exc=0.190, t_run=2^{112}` u) inside unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`TORSION=12, PAD=0.05, SEP=0.60, W<=B1, MR=110`) + Kronecker-NTT3/BLS MPE Stage 2 (`NTT3_R4_IR=31.50`, `4x`-CIOS `mul_L<=15L^2+64L+30`), outward-rounded `2.0*psurv512_hi` (`mesh=512, SURV_DM=10`), `boot=[185,80,11,1], ea=[3,1225]` (`x_EA=62.9375`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node scans once, strips `<=2^{20}` (`tdiv20`), and takes its first usable relation (`k=1`; `M=0` aborts). **H5** gives `Phi_tree<=0.60` (§4: `<=0.584551` over `492.593` slots). **H5-W** bounds survivors via `2.0*psurv512_hi` at `QBINS_LO`. **H-ECM/H-SEP (`>=0.60`)** give `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`158` targets/`182,273` intervals, `min_iv_ratio=1.005406`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot=[185,80,11,1], ea=[3,1225]`):** Uniform `e in [0,r-1]`, Bareiss LLL (`<=2^{40}` Ir), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean kept, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.9375}` (early abort `>2^{1225}`, 2-gate ECM `b_mid=137.75, tau_2=840`). DF root `P` (`|P|<=2^{60.4664}` B, peak `<2^{64}` B); Step B (`<=2^{59}` Ir) deferred past Gate-2. **H-EB0** (`margin=2.9299`), **H-EB0-2G** (`u=-3:0.7455, u=5:0.5754`), **H-EB1** (`mean_s16=16.3632` vs `15.1721`, `use_obs=10/12.0=0.8329>>0.50`), **H-EB2/3** (`8/944,091` pairs share prime `>2^{16}`, 3-SE means).
3. **Naive-PGF Counterexample (`verify_threshold_counterexample`):** Pure `k=1` Boole avoids `G(psi)` and `psi^k`.

## 2. Scoped Diagnostics (`part="diagnostics"`, `~3.0s`, `6/6` PASS; exploratory)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, `f_d1/ctrl=0.9380, g_d1/ctrl=1.0316`, all Fano `<=1.50`, `surv_d1/ctrl=0.9763<1`.
2. **24 Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails), size headroom `min=2.74x, med=5.61x`.
3. **Quadratic-Tower Analogues (`u=13,p=79`; `u=2,p=13`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`), 64 live `k=1` roots + 9,870-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. Direct `t_dense=0.45` 10-Scale H3 Ladder & Rectangular Normal-Equation BW (Zero `H-trim` / Zero `L-LA`)

Stage-3 trims directly to `TEXC_REL=1.0e-5`, merges to `W=50` (`W_ROW=50.5`), and feeds rectangular live Schur `A_rect=[M_prod|S_prod]` (`R_live<=1.30e-5 U', C_live<=1.35e-6 U'`) into `A'=Lambda_2 A_rect^T Lambda_1 A_rect` directly (`RANK-BRIDGE.md`, Thms. 1–4).

**Explicit Column Band (`t_dense=0.45, p>2^{28.8}`) & Exact Elementary Ideal Ceiling (`p<=2^{28.8}`):** 60-run 10-scale `2^{20}..2^{29}` H3 ladder (`901..904` on `20,22,23,24,29`, `901..908` on `21,25..28`; `exc=0.190, W=50, TEXC_REL=1.0e-5`, `w_mid(56.98)==0.0`). Elementary wheel+degree bound: `X=467,373,275` (`X^5>=2^{144}` exact), `M=30,030`, `phi(M)=5,760` -> `pi(X)<=89,648,646` (zero PNT), `<=48+12=60` ideals/prime -> **`<=5,378,918,760` prime ideals (`<=3.7914e-8 U'`)**. All 10 scales strictly decrease (`N_sw/U`: `1.907e-5..1.108e-5`, `R_live/U`: `1.574e-5..1.051e-5`, `ncols/U`: `1.121e-5..1.163e-6`, `C_live/U` at `2^{29}`: `5.90e-7`, `min_ncols_25..29=36,66,153,272,512`, `k5_max=7.4485<8.50`, `tab_r_max=0.6297<1.00`): `1.1628e-6+3.7914e-8<=1.201e-6<=1.35e-6=NC27` (`4.969x` max extrap `2.717e-7`). Live `part="filtsim"` runs directly at `exc=0.190, W=50, t_dense=0.45` (`0` col loss).

## 4. Plan-Dependent Numbers in this Package

Exact dense `cells[2..117]` + asymmetric `(f,g)` `plan59` (`62` rows `R in [8,98]`) + 2 peel-aligned `[54.2,59.0]` nodes (`R_bot=75`, `64` nodes, `b_main=64, jc=54.2, (64,64), exc=0.190, BA=D2=2.0`, `two_logs<=78.580241`): `boot_cfg=[185,80,11,1], mu_min>=505.973>=500, p0_max<=0.003938<=0.005, bot_mu={'f':1988.76,'g':1830.78}, Phi_tree<=0.584551<=0.60, E[runs/log]<=2.407034<=2.50, boot_prob=6.258e-15, min_iv_ratio=1.005406, boot_root_bytes<=2^{63.4664}` B `<2^{64}` B.

## 5. KNAP: Boot-Root Gate Knapsack (`proof.md` §9)

Default run (incl. boot bottom `[54.2,59.0)` Boole `bbw=2.2106e25, bbp=0.010911, bbc=9.999`; worst row in brackets): `w_dag_one=1.6578e27` (`2.6269e27`), `Phi_tree<=0.584551` (`0.901400`), `c_det_one=492.593` (`748.338`), `E[runs/log]<=2.407034` (`10.141919`), `two_logs<=78.580241` (`81.2558`), claim `79.333891500` (`KNAP_off` `80.501536`). Argmax rows (`w,phi`: `4x(59,65), 1x(85,90), 6x(160,165); B (180,185)`; `c_det`: `4x(59,65), 1x(90,95), 6x(160,165); B (175,180)`), `boot_gate_knapsack_ok=True`.

## 6. DESCBK: Five Descent Constants at Proved Values

|Constant|Typed|Now|Value proved (default run, block `descbk`)|
|---|---:|---:|---|
|`SCAN`/`ZERO`|`2.0`/`0.25`|`0.35`/`0.08`|`desc_scan8_u8` (`22/64=0.34375<=0.35`), `desc_zero16` (`18/256=0.0703125<=0.08`)|
|`IDEAL`|`2^{26}`|`16,650,000 Ir`|`6*h_max*45*mul_L(ceil(h_max/64))` (`16,602,300<=16,650,000` Ir)|
|`PAIR_SETUP`|`7.7088e7 Ir`|`65,888,196 Ir`|`univ_pair_setup_p59_ir_int` (`live_bareiss_12d_lll`): worst-case 12D Bareiss LLL (`9/10`) + setup|
|`FIX_LLL`|`1.0995e12 Ir`|`960,960,331,872 Ir`|`univ_boot_wc_ir_int`: worst-case boot 12D Bareiss LLL across all `e`|
|`OMEGA_BITS`|`16`|`20`|`tdiv20` strips all primes `<=2^{20}` (`pi(2^{20})=82,025`), so `nb`-bit composite has `<=nb//20` factors|

DESCBK (`part='descbk'`, `which='a'/'b'`): toggling `PAIR_SETUP, FIX_LLL, OMEGA_BITS, SCAN/ZERO, IDEAL` strictly raises the claim; `SIEVE_HIT` stays at conservative typed `20.0` (`descbk_constants_ok=True, shipped_equals_declared=True`).
