# ADAPTIVE.md: Pure k = 1 Boole + Wald 3-Gate Boot, `R=72` `Ct=54.4`, Cauchy-Binet Gram L-LA (`(62,62)`, `exc=0.055`, `W=14`) & Proved `DESCBK`

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate 3-Gate Boot

*(Arithmetic/RAM: `KERNELS.md` §4, `STORAGE.md` §3.5; plan numbers: §§4–5.)*

Production BN254 C6 uses pure `k=1` zero-retry Boole descent (`LB=59.0`, uniform `p0_floor=0.001` on all 250 nodes: 1-bit 248-row DP `plan59` over exact dense `cells[2..117]` + `2` `(54.4,59.0)` bottom nodes at `R=72` aligned with `E>=544`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[174,86,13,1]`, `ea=[3,1300]` (`x_EA=62.5938`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 250 nodes (uniform `p0_floor=0.001`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), and takes its first usable relation. Under **H5** (across reached-child slots conditional on fixed preprocessing, every slot satisfies `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, tested in §2/`diagnostics`), Boole gives `P(tree fail)<=Phi_tree<=0.533397<=0.60` (`<=449.33` slots), so Wald's identity gives **`E[runs/log]<=1/(1-Phi_tree)<=2.143149<=2.50`**. **H5-W** bounds gated survivors via `2.0*psurv512_hi`; **H-ECM** & **H-SEP (`>=0.60`)** verify `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate 3-Gate Boot (`boot=[174,86,13,1], ea=[3,1300]`):**
   - Each attempt draws uniform `e in [0,r-1]`, runs verbatim 2-stage `11/40->9/10` Bareiss LLL (`boot_dp.py::lattice_e`; `<=397.93B<=402B=FIX_LLL`; `part="boot_dp"` passes live), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.5938}` (Gate-1 early abort `>2^{1300}`, Gate-1.5 1-rung T2 ECM to `b_mid1=98.53125` abort `>2^{1060}`, Gate-2 1-rung T2 ECM to `b_mid2=129.6771` abort `>2^{610}`, then full ECM to `n_A=162.0208`). Only DF root `P` (`<=2^{60.1226}` B, peak `<=2^{63.1226}` B `<2^{64}` B) is retained; Step B (`<=2^{58.092}` Ir, charged `2^{59}` Ir) is deferred past Gate-2.
   - **Explicit Population-Space Boot Premises (`H-EB0`, `H-EB0-3G`, `H-EB1`, `H-EB2`, `H-EB3`):** All expectations are over uniform fresh `e ~ Unif([0, r-1])` and independent ECM coins. Let `m_i(e)=ceil(log2|N_g(v_i(e))|)`, `U(e)=sum_i 1{v_i(e) usable}`, `p_use(m)=A_1(m)`, `E(e)=sum_i p_use(m_i)`, `Q(e)=sum_{i<j} p_use(m_i)p_use(m_j)`, `BA=2.0`, `W_att(e)` = attempt work:
     - **`H-EB0`:** `E_e[sum_i 1{Gate-1 pass(v_i)}] <= E_e[sum_i 2.0*psurv512_hi(m_i-10)]` (backed by small-prime factor `1.0752+-0.0068`, `+3SE=1.0956<=1.1062<2.0` on `22,019` norms).
     - **`H-EB0-3G`:** `E_{e,ECM}[sum_i 1{Gate-1 & Gate-1.5 pass(v_i)}] <= E_e[sum_i At15(m_i)]` (`b_mid1=98.53125, tau_15=1060.0`, `2.510e-6`/lattice) and `E_{e,ECM}[sum_i 1{Gates 1, 1.5, 2 pass(v_i)}] <= E_e[sum_i At2(m_i)]` (`b_mid2=129.6771, tau_2=610.0`, `1.754e-9`/lattice), computed via exact joint Dickman-band convolution `fd_bounds.py::joint_u2` (`boot_2gate_mono=True`, `part='boot_evidence'`: `u=-3: 0.7455`, `u=5: 0.5754`, plus `H-ECM`/`H-SEP>=0.60`).
     - **`H-EB1`:** `E_{e,ECM}[U(e)] >= c_st_min * E_e[E(e)] / BA` (`BA=2.0`; small-prime factor `1.0263+-0.0064`, `-3SE=1.0072>=1.0>>0.50` on 256 lattices; exhaustive `boot_mini` `u=-3,5` 95% CI LBs `>=0.50`).
     - **`H-EB2`:** `E_{e,ECM}[C(U(e),2)] <= c_st_min * 2^{30} * E_e[Q(e)]`. Since `1{U>=1} >= U - C(U,2)` deterministically, `p_boot >= c_st_min*(E_e[E]/BA - 2^{30}*E_e[Q])`, with relative pair loss `C_a = 8.366e-5 << 1`.
     - **`H-EB3`:** Over `256` i.i.d. lattices (`boot_dp.b85`, `CV_E=0.0875, skew_E=-0.559`, `CV_W=0.0408, skew_W=-0.559`), `E_e[E]>=E_bar-3SE_E`, `E_e[Q]<=Q_bar+3SE_Q`, `E_e[W_att]<=W_bar+3SE_W`, `E_e[K]>=K_bar-3SE_K`, giving `p_boot>=6.3757e-15` and `E[boot/run] <= W_hi/boot_prob + W_overshoot + W_dag + 2^{59}` (`BA=4.0` -> `76.755548`, `4x`-surv -> `76.714691`).
   - **KNAP-3G (`fd_bounds.py::boot_gate_knapsack`):** Exact 3-gate band-split integer knapsack DP enforcing Gate-1 (`<=1300`), Gate-1.5 (`<=1060` above `98.53125`), and Gate-2 (`<=610` above `129.6771`) on accepted boot roots (cross-checked live against brute-force 3-gate enumeration, zero new premises, `boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `6/6` PASS, `< 300 MB` RSS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals (`q>1024`) + 6 live replays (2 two-hop depth-2 chains): `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`, `true=1.70>=1.5`, `med=2.92`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails), `cf`/`cg` sextiles below `QBINS`.
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Unconditional Cauchy-Binet Gram Operator (`(62,62)`, `exc=0.055`, `W=14`, Zero `H-trim`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(62,62), exc=0.055, TEXC_REL=2.0e-6` (`nf=367.51, ng=460.80`, **50/50** zero-loss across consecutive unfiltered seeds `201..206` at `2^{20}..2^{26}` and `201..204` at `2^{27}..2^{28}`, `min_ncols_all50=4>=3`, `min_ncols_28=92>=50`, `max_rel_fit_err=0.1165<0.15`, peel `exc_crit=0.048677<0.055`, `surplus_u>=2.464e-5`, `h=0.998624`) yields unmodified `M` (`0` dropped rows) with `NU_SW_CAP=NU_L_CAP=3.5e-6` (`2^{28}` mean `2.3758e-6`, max `2.4140e-6`), `K5_CAP=11.20` (`2^{28}` max `9.199`), `W_ROW=20.5` (`2^{28}` max `avg_w<=14.5`), `TAB_R_CAP=1.00` (50-run max `0.7526`), strictly monotone decreasing `N_sw/U', N_l/U'`.
- **H3-left:** `c_M/U'<=NC_CAP=5.0e-7` (`2^{28}` `min_ncols_28=92`, `ncols/U'=3.790e-7`; no lower bound on `c_M`).
- **Unconditional Cauchy-Binet Gram Operator (`RANK-BRIDGE.md` §1):** BW runs directly on `M_gram = M_prod^T D_alpha M_prod in F_r^{c_live x c_live}` (`c_live<=2^{34.0928}`, uniform 64-bit `alpha_i`). By Cauchy-Binet + Schwartz-Zippel, `P(det(M_gram)=0)<=c_live/2^{64}` (`main_matrix<=4.96582e-9`). Solving `M_gram V = -S_gram U` (5 cols in 1 pass) and `R'=M_prod V + S_prod U` gives deterministic `rank(R')=4` and `(w_true,c_true)=(V c_tilde, U c_tilde)`. Cost (`MONT5=286` for `D_alpha`, `TAB_R_CAP=1.00` on `M` & `M^T`, setup `<2^{55.93}<2^{57}` Ir in `misc`, `bw=(256,24)`, `mem_1own<=2^{59.2858}` B) is strictly increasing in `c_M`. Verified live in `verify_trim_pairs()` (`50x`), `hx_z6.py` (`68/68` + `63/63`), and `diagnostics` (`verify_live_trim_pair(seed=902)`).

## 4. Plan-Dependent Numbers & KNAP-3G (`proof.md` §§4, 9)

Bottom-up Lagrangian DP 1-bit `plan59` (`248` rows over `cells[2..117]` + `2` `(54.4,59.0)` bottom nodes at `R=72`, `250` nodes, uniform `p0_floor=0.001`, `bot_mu>=(1996.05,1840.10)`, `bot_p0<=(0.001001,0.001086)`, `BA=2.0, D2=2.0`, `KNAP-3G`): `boot=[174,86,13,1]`, `ea=[3,1300]`, `mu_min>=502.76>=500`, `p0_max<=0.003963<=0.005`, `Phi_tree<=0.533397<=0.60`, `E[runs/log]<=2.143149<=2.50`, `boot_prob>=6.3757e-15`, `boot_root_bytes<=2^{63.1226}` B `<2^{64}` B, `bbw<=9.8361e24, bbp<=0.012554, bbc<=11.563`, `w_dag_one<=4.4361e26`, `c_det_one<=449.33`, **`two_logs<=76.675498689`**, claim **`<=76.638094730`**.

## 5. DESCBK: All Six Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.26|Verbatim `v65`/`v68`/`v69` 9-op `tbnz` `desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.26`, unaccel `6.039<=10.26`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (2-stage `1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|402,000,000,000|`univ_boot_wc_ir_int=397,926,092,368` (verbatim `11/40->9/10` Bareiss LLL matching `boot_dp.py`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (`525` ECM targets)|

`part='descbk'` (`which='a'` & `'b'`) verifies `shipped_equals_declared=True` and `each_item_off_raises_the_claim=True` for all 6 switches.
