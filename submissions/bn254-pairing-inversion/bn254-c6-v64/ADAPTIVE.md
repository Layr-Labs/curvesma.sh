# ADAPTIVE.md: Pure k = 1 Boole + Wald Boot, Cauchy-Binet Gram L-LA (`exc=0.175`, `W=20`) & Proved `DESCBK`

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate Boot

*(Arithmetic/RAM: `KERNELS.md` §4, `STORAGE.md` §3.5; plan numbers: §§4–5.)*

Production BN254 C6 uses pure `k=1` zero-retry Boole descent (`LB=59.0`, uniform `p0_floor=0.001` on all 64 nodes: 62-row DP `plan59` over exact dense `cells[2..117]` + `2` `(55,59)` bottom nodes at `R=69`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[180,84,13,1]`, `ea=[3,1250]` (`x_EA=62.7812`), Dickman tail (`kmax=42, nt=280, prec=220`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 64 nodes (uniform `p0_floor=0.001`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), and takes its first usable relation. Under **H5** (across reached-child slots conditional on fixed preprocessing, every slot satisfies `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, tested in §2/`diagnostics`), Boole gives `P(tree fail)<=Phi_tree<=0.580855<=0.60` (`494.70` slots), so Wald's identity gives **`E[runs/log]<=1/(1-Phi_tree)<=2.385805<=2.50`**. **H5-W** bounds gated survivors via `2.0*psurv512_hi`; **H-ECM** & **H-SEP (`>=0.60`)** verify `164` targets / `191,721` intervals (`min_iv_ratio=1.005406`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot=[180,84,13,1], ea=[3,1250]`):**
   - Each attempt draws uniform `e in [0,r-1]`, runs verbatim 2-stage `11/40->9/10` Bareiss LLL (`boot_dp.py::lattice_e`; `<=397.93B<=402B=FIX_LLL`; `part="boot_dp"` passes live), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.7812}` (early abort `>2^{1250}`, 2-gate 1-rung T2 ECM `b_mid=134.625, tau_2=780.0`). Only DF root `P` (`<=2^{60.3102}` B, peak `<=2^{63.3102}` B `<2^{64}` B) is retained; Step B (`<=2^{58.092}` Ir, charged `2^{59}` Ir) is deferred past Gate-2.
   - **Explicit Population-Space Boot Premises (`H-EB0`, `H-EB0-2G`, `H-EB1`, `H-EB2`, `H-EB3`):** All expectations are over uniform fresh `e ~ Unif([0, r-1])` and independent ECM coins (not fixed `e` or fixed `v_i`). Let `m_i(e)=ceil(log2|N_g(v_i(e))|)`, `U(e)=sum_i 1{v_i(e) usable}`, `p_use(m)=A_1(m)`, `E(e)=sum_i p_use(m_i)`, `Q(e)=sum_{i<j} p_use(m_i)p_use(m_j)`, `BA=2.0`, `W_att(e)` = attempt work:
     - **`H-EB0`:** `E_e[sum_i 1{Gate-1 pass(v_i)}] <= E_e[sum_i 2.0*psurv512_hi(m_i-10)]` (backed by small-prime factor `1.0798+-0.0075`, `+3SE=1.1023<=1.4512<2.0` on `22,019` norms).
     - **`H-EB0-2G`:** `E_{e,ECM}[sum_i 1{Gate-1 & Gate-2 pass(v_i)}] <= E_e[sum_i At2(m_i)]` at `b_mid=134.625, tau_2=780.0` (`part='boot_evidence'`: `u=-3: 0.7455`, `u=5: 0.5754`, plus `H-ECM`/`H-SEP>=0.60`).
     - **`H-EB1`:** `E_{e,ECM}[U(e)] >= c_st_min * E_e[E(e)] / BA` (`BA=2.0`; small-prime factor `1.0286+-0.0077`, `-3SE=1.0055>=1.0>>0.50` on 256 lattices; exhaustive `boot_mini` `u=-3,5` 95% CI LBs `>=0.50`).
     - **`H-EB2`:** `E_{e,ECM}[C(U(e),2)] <= c_st_min * 2^{30} * E_e[Q(e)]`. Since `1{U>=1} >= U - C(U,2)` deterministically, `p_boot >= c_st_min*(E_e[E]/BA - 2^{30}*E_e[Q])`, with relative pair loss `C_a = 1.489e-4 << 1`.
     - **`H-EB3`:** Over `256` i.i.d. lattices (`boot_dp.b85`, `CV_E=0.0874, skew_E=-0.558`, `CV_W=0.0569, skew_W=-0.563`), `E_e[E]>=E_bar-3SE_E`, `E_e[Q]<=Q_bar+3SE_Q`, `E_e[W_att]<=W_bar+3SE_W`, `E_e[K]>=K_bar-3SE_K`, giving `p_boot >= 3.0600e-15` and `E[boot/run] <= W_hi/boot_prob + W_overshoot + W_dag + 2^{59}` (`BA=4.0` -> `78.996934`, `4x`-surv -> `79.036048`).
   - **KNAP-2G (`fd_bounds.py::boot_gate_knapsack`):** Exact 2-gate integer knapsack DP enforcing Gate-1 (`<=1250`) and Gate-2 (`<=780` above `134.625`) on accepted boot roots (zero new premises, `boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `6/6` PASS, `< 300 MB` RSS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals (`q>1024`) + 6 live replays (2 two-hop depth-2 chains): `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=2.78>=1.5`, `true=2.8>=2.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails), `cf`/`cg` sextiles below `QBINS`.
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Unconditional Cauchy-Binet Gram Operator (`exc=0.175`, `W=20`, Zero `H-trim`)

9-scale `2^{20}..2^{28}` `W=20` `H3` ladder at `(64,64), exc=0.175, TEXC_REL=1.0e-5` (`nf=378.37, ng=463.53`, 66/66 zero-loss: 8 seeds `201..208` at `2^{20}..2^{26}`, 6 at `2^{27}`, 4 at `2^{28}`, `min_ncols_28=68>=50`, `max avg_w=20.490<=20.5`, `2^{28}` max `20.049`, peel `exc_crit=0.100000<<0.175`, `surplus_u=2.776e-4`, `h=0.994331`) yields unmodified `M` (`0` dropped rows) with `NU_SW_CAP=NU_L_CAP=1.25e-5` (`1.216x` `2^{28}` mean `1.0278e-5`, `1.213x` max `1.0308e-5`), `K5_CAP=11.20` (`2^{28}` max `10.580`), `TAB_R_CAP=1.00` (66-run max `0.7827`), strictly monotone decreasing `N_sw/U', N_l/U', ncols/U'` (`max_ratio=0.8415`).
- **H3-left:** `c_M/U'<=NC_CAP=1.0e-6` (`3.579x` `2^{28}` mean `2.794e-7`, `3.234x` max `3.092e-7`, `15.653x` max extrapolator `6.389e-8`; no lower bound on `c_M`).
- **Unconditional Cauchy-Binet Gram Operator (`RANK-BRIDGE.md` §1):** BW runs directly on `M_gram = M_prod^T D_alpha M_prod in F_r^{c_live x c_live}` (`c_live<=2^{37.0459}`, uniform 64-bit `alpha_i`). By Cauchy-Binet + Schwartz-Zippel, `P(det(M_gram)=0)<=c_live/2^{64}` (`main_matrix<=3.84553e-8`). Solving `M_gram V = -S_gram U` (5 cols in 1 pass) and `R'=M_prod V + S_prod U` gives deterministic `rank(R')=4` and `(w_true,c_true)=(V c_tilde, U c_tilde)`. Cost (`MONT5=286` for `D_alpha`, `TAB_R_CAP=1.00` on `M` & `M^T`, setup `<2^{55.93}<2^{57}` Ir in `misc`, `bw=(640,40)`, `mem_1own<=2^{59.6989}` B) is strictly increasing in `c_M`. Verified live in `verify_trim_pairs()` (`50x`), `hx_z6.py` (`68/68` `F_{1187}^*` 5-SM DLP + `u15` `Z[omega]` `63/63`), and `diagnostics`.

## 4. Plan-Dependent Numbers & KNAP-2G (`proof.md` §§4, 9)

Bottom-up Lagrangian DP `plan59` (`62` rows over `cells[2..117]` + `2` `(55,59)` bottom nodes, `R=69`, uniform `p0_floor=0.001`, `bot_mu=(2103.7,1941.6)`, `bot_p0=(0.001000,0.001029)`, `BA=2.0, D2=2.0`, `KNAP-2G`): `boot=[180,84,13,1]`, `ea=[3,1250]`, `mu_min=500.48>=500`, `p0_max=0.003981<=0.005`, `Phi_tree<=0.580855<=0.60`, `E[runs/log]<=2.385805<=2.50`, `boot_prob=3.0600e-15`, `boot_root_bytes<=2^{63.3102}` B `<2^{64}` B, `bbw=4.8006e24, bbp=0.009045, bbc=8.790`, `w_dag_one<=7.0991e26`, `c_det_one<=494.70`, **`two_logs<=77.786100375`**, claim **`<=78.909270895`**.

## 5. DESCBK: All Six Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|Complete 9-op `desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`, unaccel `5.716<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (2-stage `1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|402,000,000,000|`univ_boot_wc_ir_int=397,926,092,368` (verbatim `11/40->9/10` Bareiss LLL matching `boot_dp.py`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (all 216 ECM targets)|

`part='descbk'` (`which='a'` & `'b'`) verifies `shipped_equals_declared=True` and `each_item_off_raises_the_claim=True` for all 6 switches.
