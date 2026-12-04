# ADAPTIVE.md: Certified `48D` Integral-Order `O_48` Hard-Capped Pure-Integer `L^2` Boot, Pure `k=1` Boole Descent & Live `MONIC_M1` C6 Diagnostics

## 1. Certified `48D` Integral-Order `O_48` Boot & Pure `k=1` Boole Descent (`pure_k1_boole_wald_iid_dp_boot`)

*(Numeric summaries in §§1–2 are superseded by §§4–6; arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.)*

Production BN254 C6 runs pure `k=1` zero-retry Boole descent (`LB=59.0, p0_floor=0.001`, dense `cells[2..117]`, 64-node DP DAG: 62-row asymmetric `(f,g)` `plan59` `R in [8,98]` + 2 bottom `[54.2,59.0]` nodes `R_bot=75`, `b_main=64, jc=54.2, (64,64), exc=0.190, t_run=2^{112}` u) inside unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_BOOT=+8.8`), 1-rung T2 Suyama-12 ECM (`TORSION=12, PAD=0.05, SEP=0.60, W<=B1, MR=110`) + Kronecker-NTT3/BLS MPE Stage 2 (`NTT3_R4_IR=31.50`, `4x`-CIOS `mul_L<=15L^2+64L+30`), outward-rounded `2.0*psurv512_hi` (`mesh=512, SURV_DM=10`), `boot=[165,80,12,1], ea=[3,1200]` (`x_EA=62.3125`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node scans once, strips `<=2^{20}` (`tdiv20`), and takes its first usable relation (`k=1`; `M=0` aborts). **H5 (exploratory conditional per-node heuristic, not circular):** Conditioned on ancestor ideals already chosen along a `k=1` DAG branch, each newly queried node ideal `q` has its first usable relation's child bit-size intensities dominated by the worst-case upper-quintile `QBINS_LO` norm-shift shell (`1.20x` smoothness/alpha margin) and zero-relation abort probability `<=max(p0_floor,exp(-0.6*M(q)))`, with independent fresh-`e` boot retries. From `H5`, Boole's union bound over the 64-node DAG and Wald's identity **deterministically derive** `Phi_tree<=0.432519<=0.60` (over `359.446` slots) and `E[runs/log]<=1.762172<=2.50` (§4). **H5-W** bounds node survivors via `2.0*psurv512_hi` at `QBINS_LO`. **H-ECM/H-SEP (`>=0.60`)** give `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`158` targets/`181,928` intervals, `min_iv_ratio=1.005406`).
2. **Certified `48D` `O_48 subset O_{K_f}` Boot & Hard-Capped Pure-Int `P=192` `L^2` (`boot=[165,80,12,1], ea=[3,1200]`):** Uniform `e in [1,r-1]` defines `ker(phi_f-I_e)` in `O_48` (`proof.md` §4 for full `verify_o48_order_and_l2()` / `rouche_cert()` proofs: `0/56,448` closure errs, Bareiss `|disc(O_48)|=2^{144}*3^{36}*19^{16}` -> `[O_{K_f}:O_48]|2^{72}*3^{18}*19^8` without assuming maximality, `gcd(2*3*19,p*r)=1`; hard-capped pure-int `P=192` `l2_48d` `PASS_CAP=200,000`, limbs `[6,11,14,9,6]` -> unconditional `<=599.45e9` Ir `<=2^{40}=FIX_LLL`, `0/256` aborts; exact `Fraction` Rouché 48-disk bound `|N_f|<2^{48*cb}*P_tri<=2^{2,113}` + `<=40`-prime CRT `floor(log2(Pl40//2))=2,159`, `2*2^{48*38}*P_tri<Pl40`; filtered to `gcd(N_f,2*3*19)==1` & no deg-`>=2` ideal `<=2^{16}`). Across `256` BN254 lattices (`19,857` kept in `boot_dp.b85`, mean `77.566`, `K_min=53`, med `log2|N_f|=1604.19`), batch-stripped `<=2^{62.3125}` (EA `>2^{1200}`, 2-gate ECM `b_mid=125.25, tau_2=860`): DF root `P` (`|P|<=2^{59.8414}` B retained, `boot_root_bytes<=2^{62.8414}` B `<2^{64}` B); Step B (`<=2^{59}` Ir) deferred past Gate-2. **H-EB0** (`margin=4.1939, surv_exact_nl=0.6700`), **H-EB0-2G** (`boot_evidence`: `u=-3` `surv=0.2874, g2=0.1436`; `u=5` `surv=0.2779, g2=0.2574`), **H-EB1** (`mean_s16=8.0406`, `alpha_emp=7.1315`, `+3se=7.3474<=8.8=ALPHA_BOOT`, `prod_rough_16_20` `alpha_med=-0.3164, moment_008=0.9899`, `fm-3se>=1.0138, nl-3se>=1.0215`; exhaustive `boot_mini` `1-LP (20,82)/(22,84)`: `u=-3` `1,044` lat `0.7608/0.8796`, `u=5` `13,740` lat `0.7510/0.8719`, all `CI95_lo in [0.642,0.889]>>0.50`), **H-EB2/3** (`16/769,302` pairs share prime `>2^{16}`, `pair_loss=0.000703`, `pair_moment=0.9994+-0.0136`, 3-SE means).
3. **Naive-PGF Counterexample (`verify_threshold_counterexample`):** Pure `k=1` Boole avoids `G(psi)` and `psi^k`.

## 2. Scoped Diagnostics (`part="diagnostics"`, `~3.0s`, `6/6` PASS; exploratory)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, `f_d1/ctrl=0.9380, g_d1/ctrl=1.0316`, all Fano `<=1.50`, `surv_d1/ctrl=0.9763<1`.
2. **24 Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails), size headroom `min=2.74x, med=5.61x`.
3. **Quadratic-Tower Analogues (`u=13,p=79`; `u=2,p=13`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`), 64 live `k=1` roots + 9,870-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. Direct `t_dense=0.45` 10-Scale H3 Ladder & Rectangular Normal-Equation BW (Zero `H-trim` / Zero `L-LA`)

Stage-3 trims directly to `TEXC_REL=1.0e-5`, merges to `W=50` (`W_ROW=50.5`), and feeds rectangular live Schur `A_rect=[M_prod|S_prod]` (`R_live<=1.30e-5 U', C_live<=1.35e-6 U'`) into `A'=Lambda_2 A_rect^T Lambda_1 A_rect` directly (`RANK-BRIDGE.md`, Thms. 1–4).

**Explicit Column Band (`t_dense=0.45, p>2^{28.8}`) & Exact Elementary Ideal Ceiling (`p<=2^{28.8}`):** 60-run 10-scale `2^{20}..2^{29}` H3 ladder (`901..904` on `20,22,23,24,29`, `901..908` on `21,25..28`; `exc=0.190, W=50, TEXC_REL=1.0e-5`, `w_mid(56.98)==0.0`). Elementary wheel+degree bound: `X=467,373,275` (`X^5>=2^{144}` exact), `M=30,030`, `phi(M)=5,760` -> `pi(X)<=89,648,646` (zero PNT), `<=48+12=60` ideals/prime -> **`<=5,378,918,760` prime ideals (`<=3.7914e-8 U'`)**. At production scale these small-prime ideals are dense (`deg>>W=50`), so standard Cavallar/structured-Gaussian merge ordering holds them out of active sparse large-prime merges directly into the dense Schur block (`<=3.7914e-8 U'` columns, already added into `1.1628e-6+3.7914e-8<=1.201e-6<=1.35e-6=NC27`); absence of pathological small-prime/large-prime merge interaction or coefficient blowup across `2^{29}->2^{56.98}` is an explicit exploratory premise of `H3` (independent of `H-R`), supported by all 10 scales strictly decreasing (`N_sw/U`: `1.907e-5..1.108e-5`, `R_live/U`: `1.574e-5..1.051e-5`, `ncols/U`: `1.121e-5..1.163e-6`, `C_live/U` at `2^{29}`: `5.90e-7`, `min_ncols_25..29=36,66,153,272,512`, `k5_max=7.4485<8.50`, `tab_r_max=0.6297<1.00`, `4.969x` cap margin) and `verify_live_genuine_c6_relation_filter` genuine miniature C6 relations (which include all explicit small primes). Live `part="filtsim"` runs directly at `exc=0.190, W=50, t_dense=0.45` (`0` col loss).

## 4. Plan-Dependent Numbers in this Package

Exact dense `cells[2..117]` + asymmetric `(f,g)` `plan59` (`62` rows `R in [8,98]`) + 2 peel-aligned `[54.2,59.0]` nodes (`R_bot=75`, `64` nodes, `b_main=64, jc=54.2, (64,64), exc=0.190, BA=D2=2.0`, `two_logs<=77.365353`): `boot_cfg=[165,80,12,1], mu_min>=505.973>=500, p0_max<=0.003938<=0.005, bot_mu={'f':1988.76,'g':1830.78}, Phi_tree<=0.432519<=0.60, E[runs/log]<=1.762172<=2.50, boot_prob=4.559e-14, min_iv_ratio=1.005406, boot_root_bytes<=2^{62.8414}` B `<2^{64}` B.

## 5. KNAP: Boot-Root Gate Knapsack (`proof.md` §9)

Default run (incl. boot bottom `[54.2,59.0)` Boole `bbw<=2.5020e25, bbp<=0.011369, bbc<=11.317`; worst row in brackets): `w_dag_one<=9.7406e26` (`1.4579e27`), `Phi_tree<=0.432519` (`0.644997`), `c_det_one<=359.446` (`533.039`), `E[runs/log]<=1.762172` (`2.816878`), `two_logs<=77.365353` (`78.566055`), claim `79.130223534` (`KNAP_off` `79.330623`). Argmax rows (`w,phi,c_det`: `5x(59,65), 7x(145,150); B (160,165)`), `boot_gate_knapsack_ok=True`.

## 6. DESCBK: Five Descent Constants at Proved Values

|Constant|Typed|Now|Value proved (default run, block `descbk`)|
|---|---:|---:|---|
|`SCAN`/`ZERO`|`2.0`/`0.25`|`0.35`/`0.08`|`desc_scan8_u8` (`22/64=0.34375<=0.35`), `desc_zero16` (`18/256=0.0703125<=0.08`)|
|`IDEAL`|`2^{26}`|`16,650,000 Ir`|`6*h_max*45*mul_L(ceil(h_max/64))` (`16,602,300<=16,650,000` Ir)|
|`PAIR_SETUP`|`7.7088e7 Ir`|`65,888,196 Ir`|`univ_pair_setup_p59_ir_int` (`live_bareiss_12d_lll`): worst-case 12D Bareiss LLL (`9/10`) + setup|
|`FIX_LLL`|`2^{42}` Ir|`2^{40}` Ir|`univ_boot_o48_wc_ir_int=599,446,800,000` (`2^{39.1248}`): hard-capped pure-int `48D O_48 L^2`|
|`OMEGA_BITS`|`16`|`20`|`tdiv20` strips all primes `<=2^{20}` (`pi(2^{20})=82,025`), so `nb`-bit composite has `<=nb//20` factors|

DESCBK (`part='descbk'`, `which='a'/'b'`): toggling `PAIR_SETUP, FIX_LLL, OMEGA_BITS, SCAN/ZERO, IDEAL` strictly raises the claim; `SIEVE_HIT` stays at conservative typed `20.0` (`descbk_constants_ok=True, shipped_equals_declared=True`).
