# ADAPTIVE.md: Pure k = 1 Boole + Wald 3-Gate Boot, Pure-Int `l2_12d`, `R=72` `Ct=54.4`, Cauchy-Binet Gram L-LA & Proved `DESCBK`

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate 3-Gate Boot

Pure `k=1` Boole descent (`LB=59`, `p0_floor=0.001`, 250 nodes: 248-row `plan59` + `2` `(54.4,59)` `R=72` bottom nodes, `t_run=2^{112}`) in i.i.d. Wald 3-gate boot (`boot=[175,86,13,1], ea=[2,1305]`, `x_EA=61.4167`, `ALPHA=-0.995/-0.946`, `SEPARATION=0.60`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of 250 nodes scans once, applies pre/post-norm gates, strips `<=2^{20}` (`tdiv20`) & `<=2^{59}` (`strip_price`), and takes its first usable relation:
   - **`H5`:** Across reached-child slots, `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`).
   - **`H5-W`:** Expected gated candidates per node `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & Live Incidence Audit):** `G_HI_ONE_ON=True` sets `G===1.0` unconditionally across `[2^{54.4},2^{59.0}]` (zero preprocessing-omission dependence on bottom-node spawns). `c6_adaptive.py::verify_h5c_omitted_incidence()` (live in `default` & `diagnostics`) benchmarks `f_{G=1}` against: (a) 6 exhaustive `B`-smooth regimes (`B in {128,256}, N=2^{16}..2^{20}`, up to `65,587` smooth ints: `obs/pred_g1<=0.9861<1.0`), and (b) 200 live special-`q` first-usable descents after real singleton-purge peeling (`25/35` `f`-hi & `20/32` `g`-hi genuinely omitted): `obs_omit=0.0850` (`3SE ub=0.1443<=0.1559=pred_peel<0.2361=pred_g1`, ratio `0.3601`), `obs_all=0.1700` (`ratio=0.7201<1.0`).
   Under `H5`/`H5-W`/`H5-C`, Boole gives `Phi_tree<=0.498239<=0.60` (`<=429.04` slots), so Wald gives **`E[runs/log]<=1/(1-Phi_tree)<=1.992980<=2.50`**. **H-ECM** & **H-SEP (`>=0.60`)**: `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`).
2. **Wald i.i.d. Fresh-`e` 3-Gate Boot (`boot=[175,86,13,1], ea=[2,1305]`):**
   - Each attempt draws uniform `e in [0,r-1]`, runs pure-int 2-stage `l2_12d` (`11/40,P=448 -> 9/10,P=128`) with exact integer Lovász/SR post-check + exact Bareiss fallback (`<=2.360B<=2.60B=FIX_LLL` incl. 99.9% CP fallback across `2,048/2,048` zero-fallback lattices; `boot_dp.py` `part="boot_dp"` passes live), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms), batch-stripped `<=2^{61.4167}` (Gate-1 `>2^{1305}`, Gate-1.5 ECM to `b_mid1=86.7917` abort `>2^{1065}`, Gate-2 ECM to `b_mid2=127.875` abort `>2^{615}`, final ECM to `n_A=162.9167`). DF root `<=2^{58.9455}` B (peak `<=2^{61.9455}` B); Step B (`<=2^{58.092}` Ir, charged `2^{59}` Ir) deferred past Gate-2.
   - **Population Boot Premises (`H-EB0`, `H-EB0-3G`, `H-EB1..3`, `e ~ Unif([0,r-1])`, `BA=2.0`):**
     - **`H-EB0`:** `E_e[sum 1{Gate-1 pass}]<=E_e[sum 2.0*psurv512_hi(m_i-10)]` (small-prime factor `1.0774+-0.0071`, `+3SE=1.0987<2.0`).
     - **`H-EB0-3G`:** `At15` (`86.7917/1065`, `5.280e-7`/lat) & `At2` (`127.875/615`, `1.234e-9`/lat) via `fd_bounds.py::joint_u2` (`boot_2gate_mono=True`, `boot_evidence`: `u=-3: 0.7455`, `u=5: 0.5754`).
     - **`H-EB1`/`H-EB2`/`H-EB3`:** `E[U]>=c_st_min*E[E]/BA` (small-prime `1.0278+-0.0068`, `-3SE=1.0075>=1.0>>0.50`; `boot_mini` 95% CI LBs `>=0.50`); `E[C(U,2)]<=c_st_min*2^{30}*E[Q]` (pair loss `3.127e-5<<1`); 256-lattice `3SE` bounds (`boot_dp.b85`) give `p_boot>=2.3858e-15`, `W_mean<=2^{35.9410}` Ir (`46.4%` ECM, `FIX=12.55B` Ir), `BA=4` -> `76.090889`, `4x`-surv -> `76.106315`.
   - **KNAP-3G (`fd_bounds.py::boot_gate_knapsack`):** Exact 3-gate band-split integer knapsack DP (`<=1305`, `<=1065` above `86.7917`, `<=615` above `127.875`), `boot_gate_knapsack_ok=True`.

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS, `< 300 MB` RSS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays (2 depth-2 chains): `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`, `true=1.70>=1.5`, `med=2.90`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails), `cf`/`cg` sextiles below `QBINS`.
3. **Quadratic Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Unconditional Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0394`, `W=14`)

Zero-skip `2^{20}..2^{28}` `W=14` `H3` ladder (`exc=0.0394`, 50/50 zero-loss, `min_ncols_all50=3`, `min_ncols_28=83`, `rel_err=0.0944`, `exc_crit=0.037349`, `h=0.998490`) feeds unmodified `M` (`3.5e-6/11.2/20.5/1.0`, `c_M/U'<=5e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md`, `_seg_mont4_cios=162<=167`, `bw=(384,32)`, `mem_1own<=2^{59.4014}` B; live `verify_trim_pairs`, `hx_z6`, `verify_live_trim_pair(901)` `11x10` & `18x11` `N_sw>ncols`).

## 4. Plan-Dependent Numbers & `DESCBK` (`verify_descbk_constants`, `part='descbk'`)

`plan59` (`248` rows + `2` `R=72` `(54.4,59.0)` bottom nodes, `boot=[175,86,13,1], ea=[2,1305]`): `mu_min>=504.59`, `p0_max<=0.003948`, `Phi_tree<=0.498239`, `E[runs/log]<=1.992980`, `boot_prob>=2.3858e-15`, `bbw<=7.442e24, bbp<=0.012584, bbc<=11.612`, `w_dag_one<=2.9864e26`, `c_det_one<=429.04`, **`two_logs<=75.785231750`**, **`claim<=76.051298577`**.

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.26|9-op `tbnz` `desc_sieve_hit` (`9`)+`1.26=10.26`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`PAIR_SETUP`|7.7088e7|3,000,000|2D-Gauss + pure-int `l2_12d` (`_l2_mac2_sh96`/`_l2_div2_sh96`) + exact Bareiss fallback (`20.30M`): `2,937,110<=3.0M` (`8,192/8,192` 0 fb)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|2,600,000,000|2-stage pure-int `l2_12d` (`11/40,P=448 -> 9/10,P=128`) + exact Bareiss fallback (`402B`): `2.360B<=2.60B` (`2,048/2,048` 0 fb)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (`535` ECM targets)|
