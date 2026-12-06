# ADAPTIVE.md: Pure k = 1 Boole + Wald 6-Gate Progressive Boot (`KNAP-6G`), `R=72` `Ct=54.4`, Cauchy-Binet Gram L-LA (`(63.5,63.5)`, `exc=0.0394`, `W=14`) & Proved `DESCBK`

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate 6-Gate Boot

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, 250 nodes: 1-bit 248-row `plan59` + `2` `(54.4,59.0)` `R=72` bottom nodes, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 6-gate progressive early-abort boot (Wald's identity), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 250 nodes (`p0_floor=0.001`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), and takes its first usable relation. Three exploratory-v1 premises are separated:
   - **`H5`:** Across reached-child slots, `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`).
   - **`H5-W`:** Expected gated candidates entering cofactorization per node are `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]`):** `G_HI_ONE_ON=True` sets `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` (zero dependence on `peel_h`). `verify_h5c_omitted_incidence()` benchmarks `f_{G=1}` against 6 exhaustive `B`-smooth regimes (`obs/pred_g1<=0.9861<1.0`) and 500 live conjugate-prime-ideal descents after real singleton-purge peeling (`799->707` rels, `92` purged rows): `obs_omit=0.0940` (`3SE ub=0.1332<=0.1614=pred_peel<0.2546=pred_g1`, ratio `0.3692`), `obs_all=0.1720` (`ratio=0.6755<1.0`).
   Under `H5`, `H5-W`, `H5-C`, Boole gives `P(tree fail)<=Phi_tree<=0.478620<=0.60`, so Wald gives **`E[runs/log]<=1/(1-Phi_tree)<=1.917985<=2.50`**. **H-ECM** & **H-SEP (`>=0.60`)** verify all `481` targets (incl. all 6 boot ECM targets) / `504,366` intervals (`min_iv_ratio=1.005293`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate 6-Gate Progressive Boot (`boot=[174,87,13,1], ea=[2,1340]`):**
   - Each attempt draws uniform `e in [0,r-1]`, runs exact `11/40->9/10` Bareiss LLL (`boot_dp.py::lattice_e`; `<=40.70B<=41B=FIX_LLL`; `part="boot_dp"` passes live), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{61.3958}`, and applies 6 progressive early-abort gates `BOOT_SG_GATES=((11,1278),(17,1203),(30,1058),(43,855),(59,615))` (replacing `v84`'s 3-gate schedule whose Gate-1->1.5 jump `61.40->86.55` cost `1.141e11` Ir/lat): `(k, b, tau, surv/lat, ECM Ir/lat)` = `(2, 61.3958, 1340, 6.296e-4, 2.559e10)`, `(11, 72.1771, 1278, 1.899e-4, 1.122e10)`, `(17, 79.3646, 1203, 3.535e-5, 1.469e10)`, `(30, 94.9375, 1058, 2.619e-6, 6.201e9)`, `(43, 110.5104, 855, 9.095e-8, 1.360e9)`, `(59, 129.6771, 615, 4.201e-9, 1.717e9 -> 163.2188)`. Total boot ECM drops `2.43x` (`1.479e11 -> 6.078e10` Ir/lat; `boot_dp_ecm_share_of_W=0.4518`). Only DF root `P` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B `<2^{64}` B) is retained; Step B (`<=2^{58.092}` Ir, charged `2^{59}` Ir) is deferred past Gate-6.
   - **Population-Space Boot Premises (`H-EB0`, `H-EB0-6G`, `H-EB1`, `H-EB2`, `H-EB3`):** Over uniform `e ~ Unif([0,r-1])` and independent ECM coins, let `m_i(e)=ceil(log2|N_g(v_i(e))|)`, `U(e)=sum_i 1{v_i(e) usable}`, `p_use(m)=A_1(m)` (`fd_bounds.py::df_sg`, verified `<1e-15` vs `df_3g` at `s=3`), `E(e)=sum_i p_use(m_i)`, `Q(e)=sum_{i<j} p_use(m_i)p_use(m_j)`, `BA=2.0`:
     - **`H-EB0`:** `E_e[sum_i 1{Gate-1 pass(v_i)}] <= E_e[sum_i 2.0*psurv512_hi(m_i-10)]` (small-prime factor `1.0735+-0.0065`, `+3SE=1.0930<=1.1021<2.0` on `22,019` norms).
     - **`H-EB0-6G`:** For each gate `r=2..6`, `E_{e,ECM}[sum_i 1{Gates 1..r pass(v_i)}] <= E_e[sum_i S_r(m_i)]` via exact `joint_u2(k_0,k_r)` convolution with `D2=2.0` and nested monotone cap `S_r<=S_{r-1}` (`boot_6gate_mono=True`), audited on a scaled 6-gate cascade in `part='boot_evidence'` (`u=-3` 40 lat: `obs/mod in [0.5461,0.7934]<=1.0`; `u=+5` 20 lat: `obs/mod in [0.4932,0.6118]<=1.0`).
     - **`H-EB1`:** `E_{e,ECM}[U(e)] >= c_st_min*E_e[E(e)]/BA` (`BA=2.0`; small-prime factor `1.0261+-0.0063`, `-3SE=1.0072>=1.0>>0.50`; `boot_mini` `u=-3,5` `14,784` lat, `0` mismatches: `6/6` point `>=0.6307`, `5/6` 95% CI LB `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`).
     - **`H-EB2`:** `E_{e,ECM}[C(U(e),2)] <= c_st_min*2^{30}*E_e[Q(e)]` => `p_boot >= c_st_min*(E_e[E]/BA - 2^{30}*E_e[Q])`, pair loss `C_a=6.3206e-5<<1`.
     - **`H-EB3`:** Over `256` i.i.d. lattices (`boot_dp.b85`, `CV_E=0.0875`, `CV_W=0.0550`), `3SE` bounds give `p_boot>=4.8227e-15` and `E[boot/run]<=W_hi/boot_prob+W_overshoot+W_dag+2^{59}` (`BA=4.0` -> `75.918838`, `4x`-all-6-gates-surv -> `75.934288`).
   - **KNAP-6G (`fd_bounds.py::boot_gate_knapsack_sg`):** Exact 6-gate integer Pareto DP enforcing all 6 cofactor bit-sum caps simultaneously (`<=1340/1278/1203/1058/855/615`), with exact argmax certificates verified against exhaustive brute force on reduced + 16 random 6-gate instances (`boot_gate_knapsack_ok=True`, zero new premises).

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS, `<300 MB` RSS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals (`q>1024`) + 6 live replays (2 depth-2 chains): `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`, `true=1.70`, `med=2.90`.
2. **24 Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails), `cf`/`cg` below `QBINS`.
3. **Quadratic Analogues (`u=13, 2`):** `0/224` zeros (`u=13`); 64 live strict-`k=1` roots + 9,870-root set (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Unconditional Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0394`, `W=14`)

9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`exc=0.0394, TEXC_REL=2.0e-6`, `50/50` zero-loss, `min_ncols_28=83>=50`, `max_rel_fit_err=0.0944<0.15`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW_CAP=NU_L_CAP=3.5e-6`, `K5_CAP=11.20`, `W_ROW=20.5`, `TAB_R_CAP=1.00`, `c_M/U'<=NC_CAP=5.0e-7`). BW runs on `M_gram=M_prod^T D_alpha M_prod` (`c_live<=2^{35.5575}`, `P(det=0)<=c_live/2^{64}<=1.37057e-8`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B; verified in `verify_trim_pairs()`, `hx_z6.py`, `diagnostics`).

## 4. Plan-Dependent Numbers & KNAP-6G (`proof.md` §§4, 9)

250-node 1-bit `plan59` (`p0_floor=0.001`, `bot_mu>=(1999.30,1843.39)`, `bot_p0<=(0.001001,0.001084)`, `BA=D2=2.0`, `boot=[174,87,13,1], ea=[2,1340]`): `mu_min>=500.50`, `p0_max<=0.003981`, `Phi_tree<=0.478620`, `E[runs/log]<=1.917985`, `boot_prob>=4.8227e-15`, `boot_root_bytes<=2^{61.9246}` B, `bbw<=4.9042e24, bbp<=0.012584, bbc<=11.612`, **`two_logs<=75.276948164`** (`two_dag<=75.099792`, `two_boot_exp<=72.163600`), claim **`<=75.874699775`**.

## 5. DESCBK: All Six Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|8x-unrolled `desc_sieve_hit8` (`41/8`)+`1.26=6.385<=6.39` (`9/9` live emu `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`PAIR_SETUP`|7.7088e7|11,800,000|`univ_pair_setup_p59_ir_int=11,798,286` (live `3/8->3/4` + scalar Bareiss)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|41,000,000,000|`univ_boot_wc_ir_int=40,692,920,651` (`11/40->9/10` + `_bareiss_div_knuth`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (`481` ECM targets incl. 6 boot gates)|

`part='descbk'` (`a`/`b`) verifies all 6 switches.