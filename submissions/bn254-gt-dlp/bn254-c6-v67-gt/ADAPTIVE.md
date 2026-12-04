# ADAPTIVE.md: Certified `48D` `O_48` Pure-Int `L^2` (`600B`) Boot, `9/10` Bareiss + Live `desc_sieve_hit` (`11.0`) DESCBK, `W=36` H3 & Pure `k=1` Boole Descent

## 1. Certified `48D` `O_48` Boot & Pure `k=1` Boole Descent (`pure_k1_boole_wald_iid_dp_boot`)

Production BN254 C6 runs pure `k=1` zero-retry Boole descent (`LB=59.0, p0_floor=0.001`, dense `cells[2..117]`, 64-node DP DAG: 62-row asymmetric `(f,g)` `plan59` `R in [8,98]` + 2 bottom `[54.2,59.0]` nodes `R_bot=75`, `b_main=63.5, jc=54.2, (63.5,63.5), exc=0.118, t_run=2^{112}` u) inside unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=+8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, PAD=0.05, SEP=0.60, W<=B1, MR=110`) + Kronecker-NTT3/BLS MPE Stage 2 (`NTT3_R4_IR=31.50`, `4x`-CIOS `mul_L<=15L^2+64L+30`), outward-rounded `2.0*psurv512_hi` (`mesh=512, SURV_DM=10`), `boot=[170,74,12,1], ea=[3,1200]` (`x_EA=62.46875`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node scans once, strips `<=2^{20}` (`tdiv20`), and takes its first usable relation (`k=1`; `M=0` aborts). **H5 (conditional per-node heuristic, not circular):** Conditioned on ancestor ideals along a `k=1` branch, each newly queried node ideal `q` has its first usable relation's child bit-size intensities dominated by worst-case upper-quintile `QBINS_LO` (`1.20x` margin) and abort prob `<=max(p0_floor,exp(-0.6*M(q)))`, with independent fresh-`e` boot retries. From `H5`, Boole + exact 2-gate boot knapsack (§5) + Wald derive `Phi_tree<=0.377336<=0.60` and `E[runs/log]<=1.606001<=2.50` (§4). **H5-W** bounds node survivors via `2.0*psurv512_hi` at `QBINS_LO`. **H-ECM/H-SEP (`>=0.60`)** give `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`158` targets/`181,928` intervals, `min_iv_ratio=1.005406`).
2. **Certified `48D` `O_48 subset O_{K_f}` Boot & Pure-Int `P=192` `L^2` (`boot=[170,74,12,1], ea=[3,1200]`):** Uniform `e in [1,r-1]` defines `ker(phi_f-I_e)` in `O_48` (`0/56,448` closure errs, `|disc(O_48)|=2^{144}*3^{36}*19^{16}`, `gcd(2*3*19,p*r)=1`; hard-capped `PASS_CAP=200,000` `[6,11,14,9,6]` -> unconditional `599,446,800,000<=600,000,000,000=FIX_LLL`, `0/256` aborts; exact `Fraction` Rouché 48-disk bound `<=2^{2,113}` + `<=40`-prime CRT `>=2^{2,159}`). Across `256` BN254 lattices (`19,857` kept, mean `77.566`, `K_min=53`, med `1604.19`, `alpha_emp+3se=7.3474<=8.8`, `fm-3se>=1.0135, nl-3se>=1.0211`, `pair_loss=0.000342`), exhaustive `boot_mini` `CI95_lo in [0.642,0.889]>>0.50`, `boot_root_bytes<=2^{62.9977}` B `<2^{64}` B.
3. **Naive-PGF Counterexample (`verify_threshold_counterexample`):** Pure `k=1` Boole avoids `G(psi)` and `psi^k`.

## 2. Scoped Diagnostics (`part="diagnostics"`, `6/6` PASS; exploratory)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros, `f_d1/ctrl=0.9380, g_d1/ctrl=1.0316`, `surv_d1/ctrl=0.9763<1`.
2. **24 Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails), headroom `min=2.74x, med=5.61x`.
3. **Quadratic-Tower Analogues (`u=13,p=79`; `u=2,p=13`, NOT `MONIC_M1`):** `0/224` zeros, 64 live `k=1` roots + 9,870-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. Direct `t_dense=0.45` `2^{23}..2^{28}` `W=36` H3 Ladder & Exact `C_l=ncols-N_rec` Schur Dimension (Zero `H-trim`)

Stage-3 trims directly to `TEXC_REL=6.0e-6`, merges to `W=36` (`W_ROW=36.5`), extracts sparse unit-lower-triangular Boudot pivots `L_rec` (`N_rec=N_sw-R_live`), and feeds exact rectangular `A_rect=[M_prod|S_prod] in F_r^{R_live x (C_l+5)}` (`R_live<=7.25e-6 U'`, `C_l=ncols-N_rec<=5.50e-7 U'`) into `A'=Lambda_2 A_rect^T Lambda_1 A_rect` directly (`RANK-BRIDGE.md`, Thms. 1–4; every forward/transpose SpMV charges all `N_sw<=1.05e-5 U'` rows at `2,332.3` Ir/row).

**Explicit Column Band (`t_dense=0.45, p>2^{28.575}`) & Exact Elementary Ceiling (`p<=2^{28.575}`, Zero Schur Fill-In):** 44-run 6-scale `2^{23}..2^{28}` `W=36` H3 ladder (`901..908` on `23..27`, `901..904` on `28`; `(63.5,63.5), exc=0.118, W=36, TEXC_REL=6.0e-6`, `0` col loss across all 44 runs, `w_mid(56.49)==0.0`). Elementary wheel+degree bound: `X=400,000,000` (`X^8>=2^{228}` exact), `M=30,030`, `phi(M)=5,760` -> `<=4,603,737,960` ideals (`<=4.5523e-8 U'`), retained unpivoted in `A_rect` (zero Schur fill-in; `2.75e-7+4.5523e-8<=3.21e-7<=5.50e-7=NC27`). Both the `2^{28}->2^{56.49}` extrapolation and `w_mid(U)->0` convergence are explicit exploratory premises of `H3` (independent of `H-R`), supported by: (i) strict monotone decrease of `R_live/U` (`7.585e-6..6.270e-6`), `C_l/U` (`1.624e-6..2.75e-7`), and `k5_exp` (`8.007..7.022<7.50`) across all 6 scales `2^{23}..2^{28}` (`N_sw/U`: `1.316e-5..9.067e-6`, `min_ncols_24..28=63,93,188,380,673`, `tab_r_max=0.6129<0.68`, `11.751x` max-extrap / `2.003x` over `2^{28}`), (ii) exact elementary ceiling with zero Schur fill-in, and (iii) all-explicit (`w_mid===0`) genuine miniature C6 relations (`0` col loss).

## 4. Plan-Dependent Numbers & 2-Gate Knapsack (`proof.md` §7)

Exact dense `cells[2..117]` + asymmetric `(f,g)` `plan59` (`62` rows `R in [8,98]`) + 2 peel-aligned `[54.2,59.0]` nodes (`R_bot=75`, `64` nodes, `b_main=63.5, jc=54.2, (63.5,63.5), exc=0.118, BA=D2=2.0`, `two_logs<=76.467500`): `boot_cfg=[170,74,12,1], mu_min>=505.973>=500, p0_max<=0.003938<=0.005, Phi_tree<=0.377336<=0.60, E[runs/log]<=1.606001<=2.50, min_iv_ratio=1.005406, boot_root_bytes<=2^{62.9977}` B `<2^{64}` B. Exact 2D Pareto-pruned integer DP `boot_gate_knapsack` (`boot_gate_knapsack_ok=True`) enforces Gate-1 (`<=1200`) and Gate-2 (`<=820`, `b_mid=879/8`).

## 5. DESCBK: Six Descent Constants at Proved Values (`BOUND_CELL=24.0` Unchanged)

|Constant|Typed|Now|Value proved (default run, block `descbk`)|
|---|---:|---:|---|
|`SCAN`/`ZERO`|`2.0`/`0.25`|`0.35`/`0.08`|`desc_scan8_u8` (`22/64=0.34375<=0.35`), `desc_zero16` (`18/256=0.0703125<=0.08`)|
|`SIEVE_HIT`|`20.0`|`11.0`|Live-emulated `desc_sieve_hit` (`9` Ir emit, `0` errs, memory read-back in `v25_verify.py`) + `C_LAT_APPLY=1.26` `=10.26<=10.56<=11.0` Ir|
|`IDEAL`|`2^{26}`|`16,650,000 Ir`|`6*h_max*45*mul_L(ceil(h_max/64))` (`16,602,300<=16,650,000` Ir)|
|`PAIR_SETUP`|`7.7088e7 Ir`|`48,600,000 Ir`|`univ_pair_setup_p59_ir_int=48,596,256` Ir: 12D Bareiss LLL at unchanged `delta=9/10` (`C=8,540` swaps) using live-emulated `bareiss2_recip` (`<=44` Ir) + `bareiss2_div32_rec` (`<=140` Ir static worst-case)|
|`FIX_LLL`|`2^{42}` Ir|`600,000,000,000 Ir`|`univ_boot_o48_wc_ir_int=599,446,800,000` (`2^{39.1248}`): hard-capped pure-int `48D O_48 L^2`|
|`OMEGA_BITS`|`16`|`20`|`tdiv20` strips all primes `<=2^{20}` (`pi(2^{20})=82,025`), so `nb`-bit composite has `<=nb//20` factors|

DESCBK (`part='descbk'`, `which='a'/'b'`): toggling each of the 6 constants strictly raises the claim; `BOUND_CELL` stays at `24.0` (`BOUND_KEEP=1.0`, zero FN; `descbk_constants_ok=True, shipped_equals_declared=True`).
