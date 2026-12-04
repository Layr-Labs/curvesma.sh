# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot, Deterministic Post-Merge Pigeonhole Drop (`H3`, `H3-left`, Zero `H-trim`) at `(64,64)` `exc=0.230` `W=20` & Proved `DESCBK` Constants

## 1. Pure k = 1 Zero-Retry Boole + Exact Wald i.i.d. Fresh-e Kept-Candidate Boot (`pure_k1_boole_wald_iid_dp_boot`)

*(Arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.5; current plan values in §4–§5.)*

Production BN254 C6 preserves the pure `k = 1` zero-retry Boole descent framework (`LB = 59.0`, `p0_floor = 0.001`, 66-node bottom-up Lagrangian DP-optimized DAG = `62`-row `plan59` over exact dense theta-series `cells[2..117]` + `4` two-step bottom `[55.0, 57.0, 59.0]` nodes at `R=(72,62)`, `t_run = 2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), evaluated on `MONIC_M1` (`ALPHA_F = -0.995, ALPHA_G = -0.946`) with executable assembled arithmetic (`KERNELS.md` §4), 1-rung T2 Suyama-12 ECM (`TORSION = 12, ECM_T2_PAD = 0.05, SEPARATION = 0.60, MR_ROUNDS = 110`) + Kronecker-NTT3/BLS MPE Stage 2, outward-rounded `2.0 * psurv512_hi` (`mesh = 512, SURV_DM = 10.0`), `boot = [180, 80, 12, 1]`, `ea = [1, 1250]` (`x_EA = 60.2604`), and Dickman tail (`kmax = 42, nt = 280, prec = 220`):

1. **Zero-Retry `k = 1` DAG (`p_node_abort = p_repeat_loss = p_descent_fail = 0`):** Each of the 62 `plan59` rows plus 4 bottom nodes (`bo_bot=0.0002`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<= 2^{20}` via `tdiv20` (`<= 2^{59}` via `strip_price`), and takes its first usable relation (`k = 1`). Under **H5** (explicit exploratory premise asserting that across the adaptive reached-child distribution conditional on fixed preprocessing, each slot satisfies `P(M = 0 | slot) <= max(0.001, (1 + 0.5*mu)^{-1})`, empirically tested in §2 / `part="diagnostics"`), Boole bounds `Phi_tree <= 0.50` (`0.346149` over `796.8` slots). **H5-W** bounds gated survivors on reached children via `2.0 * psurv512_hi`. **H-ECM** & **H-SEP (`>= 0.60`)** verify `164` targets / `191,721` intervals (`min_iv_ratio = 1.005406`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot = [180, 80, 12, 1], ea = [1, 1250]`):**
   - Each attempt draws uniform `e in [0, r-1]` (making attempts independent conditional on fixed preprocessing), runs the exact 2-stage `11/40 -> 9/10` Bareiss LLL (`boot_dp.py::lattice_e`; Sylvester-inertia bound `<= 397,926,092,368 <= 402B = FIX_LLL`; `part="boot_dp"` passes live), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean kept, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<= 2^{60.2604}` (early abort `> 2^{1250}`, 2-gate 1-rung T2 ECM `b_mid = 134.625, tau_2 = 840.0`, `STORAGE.md` §3.5). Only DF root `P` (`<= 2^{57.7893}` B, peak `<= 2^{60.7893}` B) is retained; Step B (`<= 2^{58.092}` Ir, charged `2^{59}` Ir) is deferred past Gate-2.
   - **H-EB0 / H-EB0-2G / H-EB1 / H-EB2 / H-EB3:** Exploratory boot survival/yield premises on kept candidates and accepted roots: Gate-1 survivors `<= 2.0 * psurv512_hi(m - 10)` (`1.0863 +- 0.0087`, `+3 SE = 1.1124 <= 1.4788`); **`H-EB0-2G`** joint 2-gate survival backed live in `part='boot_evidence'` (`u=-3`: `0.7455`, `u=5`: `0.5754`); first moment `1.0319 +- 0.0088` (`-3 SE = 1.0055 >= 1.0 >> 0.50`); pair loss `3.96e-5`; 3-SE population means.
   - **KNAP-2G (`fd_bounds.py::boot_gate_knapsack`):** Exact 2-gate integer knapsack DP jointly enforcing both Gate-1 (`sum_{>= 60.2604} <= 1250`) and Gate-2 (`sum_{>= 134.625} <= 840`) on accepted boot roots (zero monotonicity/independence premises, `boot_gate_knapsack_ok=True`).

## 2. Scoped Multi-Regime Empirical Diagnostics (`{"part": "diagnostics"}`, `6/6` PASS, `< 300 MB` RSS)

1. **`MONIC_M1` Miniature Campaign (`u = 5, p = 27631, r = 27481`):** 100 matched-`q` ideals (`q > 1024`) + 6 live replays incl. 2 two-hop depth-2 chains: `0/100` zeros vs `19.80` summed bounds, all Fano `<= 1.50`, H5-W survivors `0.9763 < 1.00`, `prod_mu_cons_over_mod_min = 2.68 >= 1.5`, `prod_mu_true_over_mod_min = 2.7 >= 2.5`.
2. **24 Real `MONIC_M1` Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65}, 2^{212}]`), `3,456` boot candidates gated (`0` fails), `cf`/`cg` sextiles below `QBINS`.
3. **Scaled Quadratic-Tower Structural Analogues (`u = 13, u = 2`):** `0/224` zeros (`u = 13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u = 2`, `pooled_oe_fail = 0.7935 < 0.85`).

## 3. L-LA via Deterministic 1-Pass Post-Merge Pigeonhole Drop (`H3`, `H3-left`; Zero `H-trim`) at `(64,64)`, `exc=0.230`, `W=20`

9-scale `2^{20}..2^{28}` `W=20` `H3` ladder at `(64.0,64.0), exc=0.230, TEXC_REL=3.0e-5` (`nf=380.75, ng=464.13`, `36/36` zero-loss runs, `min_ncols_28=572>=500`, `min_ncols_all44=9`, `avg_w=20.00..20.481<=20.5=W_ROW`, exact Poisson 2-core peel `exc_crit=0.18587<<0.230`, `surplus_u=4.654e-4`, `h=0.992174`, `stalls=False`) produces post-merge matrix `M` with `NU_SW_CAP=NU_L_CAP=3.9e-5` (`1.211x` `2^{28}` mean `3.2208e-5`, `1.209x` max `3.2257e-5`), `K5_CAP=8.50` (`2^{28}` mean `8.3591`, max `8.3807`, decreasing `2^{21}..2^{28}`), conservative `TAB_R_CAP=1.00` (`2^{28}` max `0.7081`, 36-run max `0.7241<<1.00`), and strictly monotone decreasing `N_sw/U'`, `N_l/U'`, `ncols/U'` (`all4_monotone_20_28=True`, `max_ratio=0.9336<1.0`).
- **H3-left:** `c_M/U' <= NC_CAP = 2.8e-6` at `U'=2^{56.9774}` (`1.268x` `2^{28}` mean `2.2082e-6`, `1.240x` max `2.2575e-6`, `5.490x` max extrapolator: `pred_ypow=2.103e-8`, `pred_exp=9.001e-10`, `pred_invlin=5.100e-7`). **No lower bound on `c_M` is assumed or needed.**
- **Deterministic 1-Pass Post-Merge Pigeonhole Drop (`H-trim` & `K5_LLA` Eliminated):** After the standard `H3` merge yields `M` (`N_M<=3.9e-5 U'` rows, `c_M<=2.8e-6 U'` cols, `0` lost cols), sort rows of `M` by descending SpMV cost (sparsity-only, zero rank screening) and scan once, deleting row `r` whenever `n_alive > c_M + 6` and every active column in `r` has `deg >= 2` (ZERO merges/edits after `M`):
  1. *Termination & 0 lost cols:* While `n_alive > c_M + 6`, at most `c_M` rows contain a degree-1 column; by pigeonhole `>= n_alive - c_M > 6` rows are safe. Any skipped row pins its degree-1 column forever, so **one scan** terminates at `N_sw_final = c_M + 6` with **0 lost cols**.
  2. *Exact deterministic joint SpMV & RAM bound (all `0 <= c_M <= NC_CAP * U'`):* Every surviving row of `M_final` (partitioned disjointly into `M_live` and Boudot-recorded `L_rec`) is an unmodified row of `M` with `c_grp(r) >= 0`, so `sum_{r in M_final} c_grp(r) <= sum_{r in M} c_grp(r) <= (NU_SW_CAP * U') * W_ROW * K5_CAP * TAB_R_CAP` (and entries `<= (NU_SW_CAP * U') * W_ROW`), while `D = c_live + 5 <= c_M + 5 < N_cap = NC_CAP * U' + 6 <= 2^{38.5313}`. Since `D * (sum c_grp + D * (c_tail + DS))` increases strictly in `c_M`, evaluating at `c_M = NC_CAP * U'` strictly bounds every `0 <= c_M <= NC_CAP * U'`.
  3. *Cost & live checks:* One sort + scan over `N_M <= 2^{42.3312}` rows costs `<= 2^{54.1337} < 2^{56}` Ir (charged in `misc`). Verified live in `verify_trim_pairs()` (monotonicity on `c_M/U' in [1e-12, 2.8e-6]`, `u16` `Z[omega]` filter, and `50x`-ratio `1,020 x 20` adversarial `Z[omega]` kernel-checked drop), `hx_z6.py::z6_schur_operator_check`, and `part='diagnostics'` (`u18` seeds `901, 906`, `< 300 MB` RSS).

## 4. Plan-Dependent Numbers & KNAP-2G (`proof.md` §§4, 9)

`MONIC_M1` bottom-up Lagrangian DP-optimized 62-row `plan59` over exact dense theta-series `cells[2..117]` + `4` two-step bottom `[55.0, 57.0, 59.0]` nodes (`R=(72,62)`, `bo_bot=0.0002`, `p0_floor=0.001`, `66` nodes total, `BA=2.0, D2=2.0`, `KNAP-2G`): `boot=[180,80,12,1]`, `ea=[1,1250]`, `mu_min=507.37>=500`, `p0_max=0.003927<=0.005`, `Phi_tree=0.346149<=0.50`, `E[runs/log]=1.529400<=2.00`, `boot_prob=1.655e-15`, `boot_root_bytes<=2^{60.7893}` B `<2^{64}` B, bottom Boole terms `bbw=9.3537e24, bbp=0.003957, bbc=13.794`, `w_dag_one=7.2428e26`, `c_det_one=796.8`, **`two_logs=77.169810374`**, claim **`79.334948373`**.

## 5. DESCBK: All Six Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|Complete 9-op `desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`, unaccel `5.593<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`PAIR_SETUP`|7.7088e7|20,300,000|`univ_pair_setup_p59_ir_int=20,297,092` (2-stage `1/2->3/4` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|402,000,000,000|`univ_boot_wc_ir_int=397,926,092,368` (verbatim `11/40->9/10` Bareiss LLL matching `boot_dp.py`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (all 216 ECM targets)|

`part='descbk'` (`which='a'` & `'b'`) verifies `shipped_equals_declared=True` and `each_item_off_raises_the_claim=True` for all 6 switches.
