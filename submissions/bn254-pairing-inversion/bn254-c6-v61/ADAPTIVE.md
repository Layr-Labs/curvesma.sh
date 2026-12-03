# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot, L-LA (`H-trim`, `H3-left`) at `(64,64)` `W=19` & Proved `DESCBK` Constants

## 1. Pure k = 1 Zero-Retry Boole + Exact Wald i.i.d. Fresh-e Kept-Candidate Boot (`pure_k1_boole_wald_iid_dp_boot`)

*(Arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.5; current plan values in §4–§5.)*

Production BN254 C6 preserves the pure `k = 1` zero-retry Boole descent framework (`LB = 59.0`, `p0_floor = 0.001`, 66-node DP-optimized DAG = `62`-row `plan59` over exact dense theta-series `cells[2..117]` + `4` two-step bottom `[55.0, 57.0, 59.0]` nodes at `R=(72,62)`, `t_run = 2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), evaluated on `MONIC_M1` (`ALPHA_F = -0.995, ALPHA_G = -0.946`) with executable assembled arithmetic (`KERNELS.md` §4), 1-rung T2 Suyama-12 ECM (`TORSION = 12, ECM_T2_PAD = 0.05, SEPARATION = 0.60, MR_ROUNDS = 110`) + Kronecker-NTT3/BLS MPE Stage 2, outward-rounded `2.0 * psurv512_hi` (`mesh = 512, SURV_DM = 10.0`), `boot = [180, 80, 12, 1]`, `ea = [1, 1250]` (`x_EA = 60.2604`), and Dickman tail (`kmax = 42, nt = 280, prec = 220`):

1. **Zero-Retry `k = 1` DAG (`p_node_abort = p_repeat_loss = p_descent_fail = 0`):** Each of the 62 `plan59` rows plus 4 bottom nodes (`bo_bot=0.0002`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<= 2^{20}` via `tdiv20` (`<= 2^{59}` via `strip_price`), and takes its first usable relation (`k = 1`). Under **H5** (`P(M = 0|slot) <= max(0.001, (1 + 0.5*mu)^{-1})`), Boole bounds `Phi_tree <= 0.50` (`0.376772` over `949.0` slots). **H5-W** bounds gated survivors via `2.0 * psurv512_hi`. **H-ECM** & **H-SEP (`>= 0.60`)** verify `164` targets / `191,721` intervals (`min_iv_ratio = 1.005406`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot = [180, 80, 12, 1], ea = [1, 1250]`):**
   - Each attempt draws uniform `e in [0, r-1]`, runs the exact 2-stage `11/40 -> 9/10` Bareiss LLL (`boot_dp.py::lattice_e`; Sylvester-inertia bound `<= 397,926,092,368 <= 402B = FIX_LLL`), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean kept, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<= 2^{60.2604}` (early abort `> 2^{1250}`, 2-gate 1-rung T2 ECM `b_mid = 134.625, tau_2 = 840.0`, `STORAGE.md` §3.5). Only DF root `P` (`<= 2^{57.7892}` B, peak `<= 2^{60.7892}` B) is retained; Step B (`<= 2^{58.034}` Ir, charged `2^{59}` Ir) is deferred past Gate-2.
   - **H-EB0 / H-EB0-2G / H-EB1 / H-EB2 / H-EB3:** Gate-1 survivors `<= 2.0 * psurv512_hi(m - 10)` (`1.0863 +- 0.0087`, `+3 SE = 1.1124 <= 1.4788`); **`H-EB0-2G`** joint 2-gate survival backed live in `part='boot_evidence'` (`u=-3`: `0.7455`, `u=5`: `0.5754`); first moment `1.0319 +- 0.0088` (`-3 SE = 1.0055 >= 1.0 >> 0.50`); pair loss `3.96e-5`; 3-SE population means.
   - **KNAP-2G (`v61_verify.py::boot_gate_knapsack`):** Exact 2-gate integer knapsack DP jointly enforcing both Gate-1 (`sum_{>= 60.2604} <= 1250`) and Gate-2 (`sum_{>= 134.625} <= 840`) on accepted boot roots (zero monotonicity/independence premises, `boot_gate_knapsack_ok=True`).

## 2. Scoped Multi-Regime Empirical Diagnostics (`{"part": "diagnostics"}`, `5/5` PASS)

1. **`MONIC_M1` Miniature Campaign (`u = 5, p = 27631, r = 27481`):** 100 matched-`q` ideals (`q > 1024`) + 6 live replays incl. 2 two-hop depth-2 chains: `0/100` zeros vs `19.80` summed bounds, all Fano `<= 1.50`, H5-W survivors `0.9763 < 1.00`.
2. **24 Real `MONIC_M1` Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65}, 2^{212}]`), `3,456` boot candidates gated (`0` fails), `cf`/`cg` sextiles below `QBINS`.
3. **Scaled Quadratic-Tower Structural Analogues (`u = 13, u = 2`):** `0/224` zeros (`u = 13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u = 2`, `pooled_oe_fail = 0.7935 < 0.85`).

## 3. L-LA: H-trim and H3-left at `(Lf, Lg) = (64.0, 64.0)`, `exc = 0.250`, `W = 19`

The 9-scale `2^{20}..2^{28}` `W = 19` H3 ladder at `(Lf, Lg) = (64.0, 64.0), exc = 0.250` (`nf = 381.48, ng = 464.31`, `36/36` zero-loss runs, `min_ncols_28 = 1,491 >= 1,000`, `min_ncols_all = 28`, `avg_w = 19.00..19.14 <= 22.5`) trims to `texc = floor(4.5e-5 U')` (`surplus/texc = 0.9813..1.0007`) with `NU_SW_CAP = NU_L_CAP = 6.2e-5` (`1.220x` above `2^{28}` mean `5.080e-5`), `K5_CAP = 8.05` (`2^{28}` mean `8.0009`, max `8.0386`), and `TAB_R_CAP = 1.00`. Because `N_sw/U' = ncols/U' + 4.5e-5` approaches the constant `TEXC_REL = 4.5e-5` surplus floor by `2^{26}..2^{28}`, `N_sw/U'`, `N_l/U'`, and `ncols/U'` all decrease strictly monotonically across all 9 scales (`2^{20}..2^{28}`, `all4_monotone_20_28 = True`, `max_ratio(ncols/U') = 0.9383 < 1.0`). L-LA trims to target surplus `6` (`N_l^sim = c + 6 - nrec <= c + 6`, `D = N_l + 5 = N_l^sim - 1`, `RANK-BRIDGE.md`).
- **H-trim (`verify_trim_pairs()`, `unconditional_all_pairs = True`):** `c <= c_old`; **unconditionally across all 43/43 supercritical paired runs spanning `2^{21}..2^{27}`** (`exc = 0.250, W = 19, W_row = 22.5`, `texc_old = max(25, floor(4.5e-5 U'))` vs `6`, zero `ncols >= 100` exemption, `0` lost cols across all 43 pairs): `tab_r <= 0.931 < 1.00`, `W <= 22.45 <= 22.5`, global max `K5` ratio **`2.7752 <= 2.85 = K5_LLA`** (`K5 <= 2.85 * 8.05 = 22.9425`), **`passes_at_prod = 1,732 <= 4,096`** (`16,046` Ir/pass/rel + `8,192` Ir/dropped row vs `2^{28}` Ir/rel charged in `misc`), including 6 post-collapse `2^{26}, 2^{27}` pairs reaching `surp/old_c = 7.01x` (exceeding production's `6.4x`); plus live `2^{19}` `live_trim_pair` (`seed = 901`, `16 -> 6`) and `part='filtsim'`.
- **H3-left:** `c_old/U' <= NC_CAP = 7.0e-6` at `U' = 2^{56.9774}` (`N_l^sim/U' <= 7.0e-6 + 6/U' <= 2^{39.8532}`), which is **`1.206x`** the `2^{28}` mean `ncols/U' = 5.803e-6` and **`5.175x`** the largest of 3 extrapolated laws at `U' = 2^{56.9774}` (`pred_ypow = 4.11e-8`, `pred_exp = 1.52e-9`, `pred_invlin = 1.353e-6`).

## 4. Plan-Dependent Numbers & KNAP-2G (`proof.md` §§4, 9)

`MONIC_M1` re-optimized 62-row `plan59` over exact dense theta-series `cells[2..117]` + `4` two-step bottom `[55.0, 57.0, 59.0]` nodes (`R=(72,62)`, `bo_bot=0.0002`, `p0_floor=0.001`, `66` nodes total, `BA=2.0, D2=2.0`, `KNAP-2G`): `boot=[180,80,12,1]`, `ea=[1,1250]`, `mu_min=548.62>=500`, `p0_max=0.003632<=0.005`, `Phi_tree=0.376772<=0.50`, `E[runs/log]=1.60455<=2.00`, `boot_prob=1.913e-15`, `boot_root_bytes<=2^{60.7892}` B `<2^{64}` B, bottom Boole terms `bbw=1.0879e25, bbp=0.003528, bbc=12.812`, `w_dag_one=1.0381e27`, `c_det_one=949.0`, **`two_logs=77.545276630`**, claim **`79.567569030`**.

## 5. DESCBK: All Six Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|`desc_sieve_hit` (`9`) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`, unaccel `5.149<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`13/64`), `desc_zero16` (`10/256`)|
|`PAIR_SETUP`|7.7088e7|65,888,196|`univ_pair_setup_p59_ir_int=65,812,932` (single-stage `9/10` Bareiss LLL)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|402,000,000,000|`univ_boot_wc_ir_int=397,926,092,368` (Sylvester-inertia 2-stage `11/40->9/10` Bareiss LLL)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (all 164 ECM targets)|

`part='descbk'` (`which='a'` & `'b'`) verifies `shipped_equals_declared=True` and `each_item_off_raises_the_claim=True` for all 6 switches.
