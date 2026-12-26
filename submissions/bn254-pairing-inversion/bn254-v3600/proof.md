# BN254 Pairing Inversion Special-exTNFS Classical Work Proof (bn254-v3600)

## 1. Track, Cost Model, and Architecture
- **Track:** `bn254-pairing-inversion` (BN254 Ate pairing inversion via $G_T$-DLP + $2^{11.7619}$ u `output` step; exact score parity with `bn254-gt-dlp`).
- **Declared Claim:** $\le 2^{70.986985525}$ u (`score_numerator = 70986985525`, `denominator = 1000000000`; exact `70.986985523` u, outward-rounded up; `-33.137 mbit` vs `v3420`).
- **Unaborted Run Work (`exp_run`):** $2^{72.345436610}$ u (`computed = 72.345436609`), `success = 0.999998`, randomized early-abort gate `gate_K = 7194244577235879602`.
- **Cost Model (`classical-group-work-v2`):** Expected scalar instructions / $C_{\mathrm{ref}}=20000$ ($\log_2 20000=14.2877123795$), **0 nonuniform advice** (all cold setup, FB, tables, kernel prep billed on-ledger), uniform scalar ARMv8.7-A+LS64+LSE (`-mgeneral-regs-only`, 0 SIMD/FP/SVE/x18/ADRP), flat-64 RAM $<2^{64}$ B/node (`max_node=2^63.9510 B`, `63.951`), total RAM $<2^{100}$ B (`2^95.4927 B`).
- **Verification:** `PYTHONDONTWRITEBYTECODE=1 python3 -I -B audit_bn_cm.py < /dev/null` reproduces the ledger, live `stor_bound.Em` kernels, unconditional `thm_a1_lb()`, exact `JB1024`, 2-seed slab+PolX witnesses+spot checks, RAM caps, and FIX-U (`<125 MiB` VmHWM, `0 os.fork()`, `0 B` stderr).

## 2. Complete (6,2) C_6 Special-exTNFS Specification for BN254

### 2.1 Parameters, Tower Field, and MONIC_M1 Polynomial Pair
BN254 seed $u=4965661367192848881=\mathrm{0x44e992b44a6909f1}$ (63 bits) gives 254-bit primes
$$p(u)=36u^4+36u^3+24u^2+6u+1,\qquad r(u)=36u^4+36u^3+18u^2+6u+1,$$
$k=12=\eta\kappa$ ($\eta=6,\kappa=2,\log_2 p^{12}\approx 3048$). We lift $\mathbb{F}_{p^{12}}$ via the totally complex cyclic Galois sextic $K_h=\mathbb{Q}[t]/(h(t))$,
$$h(t)=t^6-2t^5+t^4+2t^3-4t+3\quad(\mathrm{disc}=-2^9\cdot 19^2=-184832,\text{ sig }(0,3),\ \mathrm{Gal}\cong C_6,\ \mathrm{rank}(\mathcal{O}_h^\times)=2).$$
`audit_bn_cm.py` (`algebra_sigma_w_and_crt_ok`, `exhaustive_fd_pure_int_bijection_ok`) verifies $h$ irreducible mod $p$, $\mathbb{F}_{p^6}\cong\mathcal{O}_h/p\mathcal{O}_h$, pure-integer Dedekind maximal-order proof at $2,19$, 55-digit outward `Decimal` unit index-1 proof, and exact $\sigma\in C_6$ over $\mathbb{Z}$.

Over $K_h[x]$, `(6,2)` `MONIC_M1` (`model_bn254_v6.py`) sets $\ell(t)=-t^5+t^4-t^2-2t$, $J_g(t)=(u+1)\ell(t)+2$, $g(x,t)=J_g(t)x^2+1$ (deg 2 in $x$, 12 over $\mathbb{Q}$, height $O(u)\approx 2^{62.1}$), and monic even deg-8 $f(x,t)=x^8+c_6x^6+c_4x^4+c_2x^2+c_0$ (`_y`, deg 48 over $\mathbb{Q}$, tiny coefficients) sharing a root mod $p$ in $\mathbb{F}_{p^{12}}$. Pairs $(a(t),b(t))\in\mathcal{O}_h^2$ ($\deg_t\le 5$) define $a-bx$ in $K_f=K_h[x]/(f)$ and $K_g=K_h[x]/(g)$ with norms $N_f=|N_{K_h/\mathbb{Q}}(\mathrm{Res}_x(a-bx,f))|$, $N_g=|N_{K_h/\mathbb{Q}}(\mathrm{Res}_x(a-bx,g))|$.

### 2.2 Fundamental Domain, Sieve Region, and Special-q Regimes
Because $\mathrm{rank}(\mathcal{O}_h^\times)=2$, $(a,b)\mapsto(\varepsilon a,\varepsilon b)$ acts on a 2D log-unit plane. `fd_bounds.py` constructs a pure-integer rational hexagonal fundamental domain (`zero_float_geom=True`, `global_hexagon_proof_ok=True`, `G_sym_rel_err=7.17e-6`, `eps_G_hi=2.588e-5`). On the 12D lattice ($G_2=\mathrm{diag}(1764G_a,1000G_b)$), $R_a=309.13<R_{a,\mathrm{slab}}=310.0$ ($R_a\ge 309.0$ strictly conservative over `w27_slab8d` `Ra_live=309.0`), $R_{b,\mathrm{GA}}=410.57$, $\log_2 V=84.332461503$ (`sup_nf_bits<448`, `sup_ng_bits<=512`, `log2_Na_shell<47`).

Degree-1 special-$q$ ideals on the $g$-side span $\log_2 q\in[40.5,66.25]$:
1. **[40.5, 44.5] (W31 Split-Queue Direct-Pointer SLAB8D):** $\det(U)=-1$ 8D-o4 slab, 10 shells $W_s=[16,16,16,24,40,64,104,184,152,120]$, 4D-PolX 620.89 GB $<2^{42}$ B, refocused 16-mode basis family billed **16*490k Ir/prime** (`Gc`). `_w27_o4_strip_dispatch_asm` splits interior (`x6`) vs crossing (`x14`) queues (`disp_int=12`, dropping `tbnz x9,#63` from interior fast path; `disp_cr_hdr=20`, `21.0` billed). Unified macro `W27_DIRECT_SLAB` forges `_w27_slab_direct_int_{ls64,nols64,v80}_asm` (`F_int=1.0` via non-destructive 64B stack sentinel + inlined tail, **`int_b: 24.0 -> 13.65`**) and `_w27_slab_direct_t7_{ls64,nols64,v80}_asm` (`cr_b: 26.6 -> 21.0`, `sx_b: 3.2 -> 2.10`), cutting `W27_CLAT_LO` from `2.8851` to **`2.7418` Ir/hit**.
2. **[44.5, 52.0] (W30-POLX-COAL + Hoisted DL3):** Deg-7/8 PolX coalescing, 6-basis LLL billed **6*490k+250k=3.19M Ir/prime** (`W30_COAL_LLL_IR`), with `x12/x13` mask hoist in `w5_dl3` (`kernels_w23.s`) and `W22_DL3_FAST` (`kernels_w11_dmr.s`) lowering `w25_a_dl3` to **`23.2312` Ir/q** (`HT=23.2313`, `Gl=26.3813`).
3. **[52.0, 66.25]:** Single-LLL (490k Ir/prime, **zero DeepLLL**) with W28-B2, W27-PKT (1,520 stubs), hoisted W25-DL3, W28-LUT22 (`17.9445` Ir LS64), certifying `W27_CLAT_HI=4.3684` Ir/hit.

Small-prime valuation classes ($p\in\{2,3,7,19\}$) use exact certified `Fraction` grid (`v32_verify.py::JB()`, **JB1024**: `1/1024` floor, caps `r=10, cap3=24, v7=5, v19=6`, cutoffs `1e-8`/`1e-9`, **15,881 classes**, `h==1`, `tr_f=8.03326/8.03358`, `tr_g=5.41042/5.41069`). Scan-zero cap tightened to live-emulated `W24_SZ_LT=0.1792` (`w24_sz_billed=0.1791`). Cofactorization: W27-S4-CY-GBATCH (`leaf_k=225`, `L<=24`, peak $2^{61.1113}<2^{63}$ B), P51 CRT14/Pack14 (`450.15`/`15.075` Ir), W26-CRT.

### 2.3 Filtering, LA, Deep-Stack Descent, and 3-op/hit Slab Sieving
- **Filtering/SGE (`lists`, `split`, `gtree`):** 11-scale H3 (174 runs, 4.096B HT pool, `peel_ok=True`).
- **LA (`la`, `gen`, `sm`, `canon`):** Block-Wiedemann over $\mathbb{F}_r$ (5-limb Z6 kernels), 5 Schirokauer maps (`hx_unplanted_5sm_bw`).
- **Descent (`two_logs=67.734039`, `log_reconstruct`):** 1,026-node `pure_k1_boole_wald_iid_dp_boot` DAG (`rmax=117`, `p_node_abort=0`, `p_descent_fail<1e-10`) + 6-gate bootstrap DP (4,096 lattices). Four upgrades cut `two_logs` from `68.229847` to **`67.734039`** (`-21.3 mbit`, zero extra RAM):
  1. Full-split `(sf, sg, K, R, Ps, sm, sl1)` Causal DP on all 936 `W20_CA` + 468 `W20_CB` rows (`R<=80`, SHA-256 `c6573c99...efea1b`).
  2. Optimized 90 bottom subbins `DW.bk` (45) + `DW.bj` (45) on `[55.5, 60.0]` (`mu_min>=700, p0_max<=0.003`).
  3. Jointly optimized 6-gate `boot_dp` knapsack (`I5=(185, 706/8, 13)`, `IU=(0, 1290.0)`, `IP=((129/8,1173.5),(245/8,996.5),(387/8,776.0),(537/8,510.0),(705/8,185.0))`) passing all `boot_kept_rule_ledger_ok`, `boot_1cand_cap_ok`, `boot_gate_knapsack_ok`, `boot_2gate_mono` checks.
  4. 3-op/hit `seg_desc_sieve_hit8` (`kernels_v32.s`, `26` ops / 8 hits = `3.25 Ir/hit`, live-emulated in `v32_verify.py::JJ`), dropping the per-hit overflow branch via a `128 KiB` slab (`cap=16384`, `flush_mu=2048`, `delta=7`) with exact `deg(f)=48` rescaled Chernoff bound over `flushes_ub=2^81`:
     $$\log_2 P_{\mathrm{ovf}}\le\frac{2048}{48}\left(\frac{7}{\ln 2}-8\log_2 8\right)+81=-512.115\le -50,$$
     billing `+2^84 B` RAM (`stor_bound.py`) and certifying `3.25*1.05+1.26=4.6725<=4.6925=DW._aj` Ir/hit.
- **Verification/Wrapper:** $G_T$ check ($2^{11.000001}$ u), cert ($2^{50.000001}$ u), FIX-U wrapper ($2^{53.712288}$ u).

## 3. Complete 16-Row Ledger, Zero Advice, and Exact FIX-U Gate
All stages run cold with **0 nonuniform advice**; every declared row is $\ge$ computed exact value:

|Row|Computed|Declared|Share|Source|
|---|---:|---:|---:|---|
|collection|72.252479801|72.252479802|93.76%|Special-q sieve, LLL, scan, cof|
|two_logs|67.734038888|67.734038888|4.09%|2x descent (W20 DP+6-gate+3-op) + boot|
|lists|66.453461774|66.453461775|1.68%|Lists, E8 drain, H3 SGE|
|split|63.671603783|63.671603784|0.24%|Split-prime CRT norms & roots|
|la|61.932018944|61.932018944|0.07%|Block-Wiedemann over F_r|
|misc|61.768721330|61.768721331|0.07%|Cold setup, CRT14/Pack14/W26|
|fb|61.018961780|61.018961780|0.04%|Factor-base gen & roots|
|sm|60.248586039|60.248586040|0.02%|5 Schirokauer maps|
|gtree|59.931720687|59.931720687|0.02%|Product/remainder tree|
|gen|55.795462947|55.795462948|<0.01%|Krylov gen / finalization|
|wrapper|53.712288000|53.712288000|<0.01%|Outer FIX-U gate|
|cert|50.000001000|50.000001000|<0.01%|Relation/transcript checks|
|canon|49.868773569|49.868773569|<0.01%|Canonicalization & dup hash|
|log_reconstruct|45.960873660|45.960873660|<0.01%|Log back-substitution|
|chi_setup|35.712287620|35.712287621|<0.01%|Character setup|
|verify|11.000001000|11.000001000|<0.01%|Final g^x ?= h in G_T|

Declared sum: $\log_2(\sum 2^{r_i})=72.34543660970\le 72.345436610=\mathrm{exp\_run}_{\mathrm{decl}}$. Per-cell collection: **4.619481 Ir/cell** (`lat_b2=3.031950`, `rep_lo=0.899304`, `cof=0.435053`, `scan_zero=0.189905`, `lat_lll=0.063269`).

**Exact FIX-U Gate:** Under `classical-group-work-v2`, success $\ge 0.39$ suffices and score is $\mathbb{E}[W]/20000$. Drawing $U\in[0,2^{64})$, the wrapper aborts in $\le 1$ u if $U\ge K$, else runs the full attack (`succ_decl=0.999998`). Minimal `gate_K=7194244577235879602` satisfies $K\cdot 999998>390000\cdot 2^{64}$ and $(K-1)\cdot 999998<390000\cdot 2^{64}$ (`fix_u_gate_ok=True`), giving
$$\mathbb{E}[W]\le 1+\frac{K}{2^{64}}\cdot 2^{72.345436610}\le 2^{70.9869855246}<2^{70.986985525}\text{ u}\quad(\log_2(0.39/0.999998)=-1.358451).$$

## 4. Unconditional Mathematical Proof of `thm_a1_lb()` (`fd_bounds.py`)
`fd_bounds.py::thm_a1_lb()` proves unconditional lower bounds on integer $\Psi(x,y)/x$ at $y\in\{2^{66.0},2^{66.25}\}$ (`P0=10.54M`, `M=12000`, `nb=4`, `blk=4`, `fex=0.21`, `um=6.25/7.15`) using 50-digit outward `Decimal` intervals (`ROUND_FLOOR`/`ROUND_CEILING`), Hildebrand-Tenenbaum / Buchstab identities, and explicit prime-counting bounds of Buthe (2018) and Dusart (2018):
1. **Exact Small-Prime Sum ($p\le P_0=10.54\mathrm{M}$):** `bytearray` sieve sums every $p\le P_0$ in 50-digit outward `Decimal`.
2. **Unconditional Constants (`1423`, `1.95`, `10^19`, `151.3`):** Buthe (2018, Math. Comp. 87, Thm. 2) $0.05\sqrt{t}<t-\theta(t)\le 1.95\sqrt{t}$ on $[1423,10^{19}]$; Dusart (2018, Ramanujan J. 45, Thm. 4.2) $|\theta(t)-t|\le 151.3\,t/(\ln t)^4$ for $t>10^{19}$.
3. **Stieltjes Integration:** $\sum_{P_0<p\le y}\phi(p)=\int_{P_0}^y(\phi(t)/\log t)\,d\theta(t)$ integrated by parts over $M=12000$ subintervals with monotonic outward bounds.

## 5. End-to-End Emulated Kernels, Honest LLL Billing, and Flat-64 RAM
- **Honest LLL Billing:** Every 12D LLL (`s2_prered_lll_w13`) is billed at 490,000 Ir: `16*490k` on `[40.5,44.5]` (`Gc`), `6*490k+250k=3.19M` on `[44.5,52.0]` (`W30_COAL_LLL_IR`), single-LLL (490k, zero DeepLLL) on `[52.0,66.25]`.
- **End-to-End Emulation:** `kernels_w11_dmr.s` (`_w27_o4_strip_dispatch_asm`, `_w27_slab_direct_int_*`, `_w27_slab_direct_t7_*`, hoisted `W22_DL3_FAST`), `kernels_w23.s` (hoisted `w5_dl3`), `kernels_w27.s` (`_w30_polx_coal_run_*`, `_w30_c7_*`, `_w30_c8_p2_*`, `w27_scanzero_*`), and `kernels_v32.s` (`seg_desc_sieve_hit8`) are live-emulated end-to-end in `stor_bound.Em` (`part=kernels` `all_ok=True`). All 9 `.s` files pass 3-target `clang -Werror -Wa,--fatal-warnings` (27/27) and 0 `cs_asm_audit.py` findings.
- **Flat-64 RAM (`STORAGE.md`):** `score_node=2^63.9510` (`63.951`), `list=2^63.9189`, `emit=2^63.5493`, `f_node=2^63.3942`, `bcoord=2^51.4507`, `s4_gbatch=2^61.1113<2^63`, total `2^95.4927<2^100` B.

## 6. Heuristics, Empirical Support, Limitations & Extrapolations
1. **Layer-1 vs Layer-2 Smoothness:** `thm_a1_lb()` is unconditional for integers (Layer-1); applying it to $(N_f,N_g)$ uses standard NFS heuristics (Layer-2: Murphy $\alpha$, `alpha_emp=-1.4614` on 4,096 lattices, conditional $f/g$ independence, exact `JB1024` `{2,3,7,19}` valuations). Sensitivity: `plain_dickman_rho` +94.4 mbit, `cz_minus_gamma` +246.6 mbit.
2. **H3 Filtering/SGE (`U<=2^35 -> 2^57`):** Extrapolated from 11 scales ($U\le 2^{35}$, 174 runs, 4.096B HT pool, `peel_ok=True`).
3. **H5 Descent PGF / Boole-Wald:** 1,026-node branching DAG (`rmax=117`, `p_descent_fail<1e-10`) assumes per-node smoothness independence.
4. **H1/H_EB1 Bootstrap DP:** 6-gate knapsack (`tau1=1290.0`, 4,096 lattices, `boot_dp.b85`) transfers empirical survival to the descent root.
5. **Strict 2-Seed Quantized Witnesses (`c6_witnesses.b85`) & 3rd Fresh-Seed Audit:** `w27_slab8d` (`ds=260`, 1,040 lat, `grand_miss=0`, `pct_8d=97.4%`, `sha16=a85d21a7361ec150`) and `w23_clat` (`nd=160`, 4,160 lat, `grand_miss=0`, `live_drain_fn=0`, `sha16=c65f20861e03f385`) enforce `seed_sel!=seed_eval` (`no_sel=36/48`, `no_eval=36/48`), outward quantized H-EB3 `sd_ub=sd+Q/2` (`Q=0.015/0.010`), +3 SE caps (`W27_CLAT_LO=2.7418>=2.74167`, `W27_CLAT_HI=4.3684>=4.36826`, `Fy=3.2828>=3.28269`, `H9=4.9616>=4.96149`, `Gb=5.0174>=5.01726`, `HD=7.5218>=7.52162`), and live spot checks (8 slab, 26 PolX). Re-evaluation on a 3rd untouched seed gives `w27_slab8d` `eval_mu=2.71254` vs `fresh_mu=2.70876` (`-0.00378`, `fresh_u3=2.73229<2.74167`) and `w23_clat` `[44.5,66.25]` `eval_mu=4.35604` vs `fresh_mu=4.34909` (`-0.00695`, `fresh_u3=4.35888<4.36826`), confirming zero winner's curse.

## 7. Sensitivity, Ablation, and Assembly SHA-256 Manifest

|Mode|claim|exp_run|Delta|
|---|---:|---:|---:|
|shipped_all_on|70.986985525|72.345436610|0.000 mbit|
|ablation:W30_COAL_off|71.001788957|72.360240043|+14.803 mbit|
|ablation:W28_B2_off|71.010028850|72.368479935|+23.043 mbit|
|ablation:W27_SLAB8D_off|71.020902679|72.379353764|+33.917 mbit|
|sensitivity:plain_dickman_rho|71.081379|72.439830|+94.393 mbit|
|sensitivity:no_ls64_scalar|71.148479|72.506930|+161.493 mbit|
|sensitivity:cz_minus_gamma|71.233550|72.592002|+246.564 mbit|
|sensitivity:no_lse_scalar|71.724342|73.082794|+737.356 mbit|

|Kernel|Bytes|SHA-256|
|---|---:|---|
|kernels_desc.s|51528|cfa5bff8b5bd8e3a1b07d95acf34f2e6da10485f2f43454c5ec81065f32a0f58|
|kernels_pt.s|35645|b86ad46b6d0897c8bb562961358cf1aecf09317d87202c3f0fd95de9f275cb68|
|kernels_v32.s|39060|cf49bf71aa5728bbbc288d889d242af1390b75e0680903a52c7f2d8429218a3a|
|kernels_w11_boot_ecm.s|58056|52eb3bc65e20853039c941cc03910d893228604f11c274af850aa36bf3b7cade|
|kernels_w11_cof_b15.s|12382|8d67b78ac6270b4dd129d99accf7c6d3e2e2705869681cf26e066ea9a72a6a2c|
|kernels_w11_dmr.s|44536|b363cb0ac09a3522e1799dae04c4795d352b5349fa58dfb68c9c6df469eaebf9|
|kernels_w11_s4.s|55557|b7bd2dbd223d54c80a1ab21d459deadf252f3b477ca84bcc578a923b86ce22d8|
|kernels_w23.s|30350|006ab0981f99e2763163fbeb3d6d014ac16ecfd92bd75e1e855b279c24b6f83e|
|kernels_w27.s|25576|cb7cc940339d36387dc68a09bfa35f3a56050182c47770ccbaa06ca241bbe9b3|
