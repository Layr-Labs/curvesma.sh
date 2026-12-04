# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot, L-LA (`H-trim`, `H3-left`) at `(64,64)` `exc=0.230` `W=20` & Proved `DESCBK` Constants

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

## 3. L-LA: H-trim and H3-left at `(Lf, Lg) = (64.0, 64.0)`, `exc = 0.230`, `W = 20`

The 9-scale `2^{20}..2^{28}` `W = 20` H3 ladder at `(Lf, Lg) = (64.0, 64.0), exc = 0.230` (`nf = 380.75, ng = 464.13`, `36/36` zero-loss runs, `min_ncols_28 = 1,425 >= 1,000`, `min_ncols_all44 = 26`, `avg_w = 20.00..20.28 <= 24.0`, exact Poisson 2-core peel `exc_crit = 0.22774 < 0.230`, `surplus_u = 4.654e-4`, `h = 0.992174`, `stalls = False`) trims to `texc = floor(4.5e-5 U')` (`surplus/texc = 0.9254..1.0005`) with `NU_SW_CAP = NU_L_CAP = 6.2e-5` (`1.228x` above `2^{28}` mean `5.048e-5`), `K5_CAP = 8.05` (`2^{28}` mean `7.9693`, max `8.0076`), and `TAB_R_CAP = 1.00`. Because `N_sw/U' = ncols/U' + 4.5e-5` approaches the constant `TEXC_REL = 4.5e-5` surplus floor by `2^{26}..2^{28}`, `N_sw/U'`, `N_l/U'`, and `ncols/U'` all decrease strictly monotonically across all 9 scales (`2^{20}..2^{28}`, `all4_monotone_20_28 = True`, `max_ratio(ncols/U') = 0.9523 < 1.0`). L-LA trims to target surplus `6` (`N_l^sim = c + 6 - nrec <= c + 6`, `D = N_l + 5 = N_l^sim - 1`, `RANK-BRIDGE.md`).
- **H-trim (`verify_trim_pairs()`, `unconditional_all_pairs = True`):** `c <= c_old`; **unconditionally across all 43/43 supercritical paired runs spanning `2^{21}..2^{27}`** (`exc = 0.230, W = 20, W_row = 24.0`, `texc_old = max(25, floor(4.5e-5 U'))` vs `6`, zero `ncols >= 100` exemption, `0` lost cols across all 43 pairs): `tab_r <= 0.899 < 1.00`, `W <= 23.96 <= 24.0`, global max `K5` ratio **`3.1605 <= 3.20 = K5_LLA`** (`K5 <= 3.20 * 8.05 = 25.7600`), **`passes_at_prod = 1,684 <= 4,096`** (`16,369` Ir/pass/rel + `8,192` Ir/dropped row vs `2^{26}` Ir/rel charged in `misc`), including 6 post-collapse `2^{26}, 2^{27}` pairs reaching `surp/old_c = 7.22x` (exceeding production's `6.4x`); plus live `2^{18}` `live_trim_pair` (`seed = 901`, `11 -> 6`) and `part='filtsim'`.
- **H3-left:** `c_old/U' <= NC_CAP = 6.6e-6` at `U' = 2^{56.9774}` (`N_l^sim/U' <= 6.6e-6 + 6/U' <= 2^{39.7683}`), which is **`1.206x`** the `2^{28}` mean `ncols/U' = 5.47e-6` and **`5.18x`** the largest of 3 extrapolated laws at `U' = 2^{56.9774}` (`pred_ypow = 6.44e-8`, `pred_exp = 3.12e-9`, `pred_invlin = 1.274e-6`).

## 4. Plan-Dependent Numbers & KNAP-2G (`proof.md` §§4, 9)

`MONIC_M1` bottom-up Lagrangian DP-optimized 62-row `plan59` over exact dense theta-series `cells[2..117]` + `4` two-step bottom `[55.0, 57.0, 59.0]` nodes (`R=(72,62)`, `bo_bot=0.0002`, `p0_floor=0.001`, `66` nodes total, `BA=2.0, D2=2.0`, `KNAP-2G`): `boot=[180,80,12,1]`, `ea=[1,1250]`, `mu_min=507.37>=500`, `p0_max=0.003927<=0.005`, `Phi_tree=0.346149<=0.50`, `E[runs/log]=1.529400<=2.00`, `boot_prob=1.655e-15`, `boot_root_bytes<=2^{60.7893}` B `<2^{64}` B, bottom Boole terms `bbw=9.3537e24, bbp=0.003957, bbc=13.794`, `w_dag_one=7.2428e26`, `c_det_one=796.8`, **`two_logs=77.169810374`**, claim **`79.358891946`**.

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
