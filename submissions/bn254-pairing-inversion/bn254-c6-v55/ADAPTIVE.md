# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Kept-Candidate Boot, L-LA (`H-trim`, `H3-left`) and Proved `DESCBK` Constants

## 1. Pure k = 1 Zero-Retry Boole + Exact Wald i.i.d. Fresh-e Kept-Candidate Boot (`pure_k1_boole_wald_iid_dp_boot`)

*(Arithmetic/RAM in `KERNELS.md` §4, `STORAGE.md` §3.5; current plan values in §4–§6.)*

Production BN254 C6 preserves the pure `k = 1` zero-retry Boole descent framework (`LB = 59.0`, `p0_floor = 0.001`, 66-node DP-optimized DAG = `62`-row `plan59` + `4` two-step bottom special-q nodes `[55.0, 57.0, 59.0]` at `R=(72,62)`, `t_run = 2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` kept-candidate boot retries (Wald's identity), evaluated on `MONIC_M1` (`ALPHA_F = -0.995, ALPHA_G = -0.946`) with executable assembled arithmetic (`KERNELS.md` §4), 1-rung T2 Suyama-12 ECM (`TORSION = 12, ECM_T2_PAD = 0.05, SEPARATION = 0.60, W <= B1, MR_ROUNDS = 110`) + Kronecker-NTT3/BLS MPE Stage 2 (`c6_adaptive.py`), outward-rounded `2.0 * psurv512_hi` (`mesh = 512, SURV_DM = 10.0`), `boot = [180, 80, 12, 1]`, `ea = [1, 1250]` (`x_EA = 60.2604, cap = 1.0`), and Dickman tail (`kmax = 42, nt = 280, prec = 220`):

1. **Zero-Retry `k = 1` DAG (`p_node_abort = p_repeat_loss = p_descent_fail = 0`):** Each of the 62 `plan59` rows plus 4 two-step bottom `[55.0, 57.0, 59.0]` nodes (`R=(72,62)`, `W=Z=0`, `bo_bot=0.0002`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<= 2^{20}` via `tdiv20` (`<= 2^{59}` via `strip_price`), and takes its first usable relation (`k = 1`). Under **H5** (`P(M = 0|slot) <= p_0(b) = max(0.001, (1 + 0.5*mu(b))^{-1})`), Boole bounds `Phi_tree <= 0.50` (§4: `0.386387` over `955.2` slots). **H5-W** bounds expected gated survivors via `2.0 * psurv512_hi` at `QBINS_LO`. **H-ECM** & **H-SEP (`>= 0.60`)** give `curves = ceil(log(0.001)/log(1 - 0.60*p_1))` (failure `<= 0.001`/target; verified across `164` targets / `191,721` intervals `min_iv_ratio = 1.005406`).
2. **Wald i.i.d. Fresh-`e` Kept-Candidate Boot (`boot = [180, 80, 12, 1], ea = [1, 1250]`):**
 - **Rule & DF root:** Each attempt draws fresh uniform `e in [0, r-1]`, runs 3-stage unconditional Bareiss LLL (`<= 401.23B <= 402B = FIX_LLL`), keeps `O_K`-primitive distinct-`|N_g|` vectors in `{b_k} U {b_i +- b_j}` (`86.012/144` mean kept, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<= 2^{60.2604}` (early abort `>2^{1250}`, 2-gate 1-rung T2 ECM, `STORAGE.md` §3.5). Only DF root `P` (`<=2^{57.7892}` B, peak `<=2^{60.7892}` B) is retained; Step B (`<=2^{58.034}` Ir, charged `2^{59}` Ir) is deferred past Gate-2.
 - **H-EB0 (survivors):** `E[surviving kept vectors] <= E[S_l]` via `2.0 * psurv512_hi(m - 10)` (`boot_dp_surv_smallprime_factor = 1.1236`, exact nonlinear `1.0863 +- 0.0087`, `+3 SE = 1.1124 <= 0.5*2.9575 = 1.4788`).
 - **H-EB0-2G (joint 2-gate survival heuristic):** For 2-gate boot ECM (`b_mid=134.625, tau_2=840.0`), `E[Gate-2 survivors]<=E[S_{2,l}]` via Buchstab/Poisson-weighted `At2(m)`. Supported live in `boot_dp.py::joint_ea_mini_audit` (`part='boot_evidence'`): `u=-3` (`40` lat, `3,416` kept, `230` vs `308.5`, `0.7455`, `D2` ratio `0.3728`) & `u=5` (`20` lat, `1,707` kept, `28` vs `48.7`, `0.5754`, `D2` ratio `0.2877`).
 - **H-EB1 (first moment):** `E[usable kept vectors] >= (1/2) E[sum ea_mass0(m)]` (`ALPHA_G = -0.946` b; linear `F = 1.0382 +- 0.0101` [`-3 SE = 1.0078`], exact nonlinear `1.0319 +- 0.0088` [`-3 SE = 1.0055 >= 1.0 >> 0.50`]; `boot_evidence` & `u = -3, 5` censuses all CI95 `>= 0.976`).
 - **H-EB2 (pairs) & H-EB3 (3-SE):** Only `8/944,091` kept pairs share a prime `> 2^{16}` (`max_shared_rough_bits = 20`, `pair_loss = 3.96e-5`; miniature `kappa_hat = 1.9008` [`u=-3`], `1.4831` [`u=5`] `<< 2^{30}`). H-EB3 asserts production means lie within 3-SE of the 256-lattice sample means.
3. **Naive-PGF Counterexample (`verify_threshold_counterexample`):** Pure `k = 1` Boole avoids `G(psi)` and `psi^k`.

## 2. Scoped Multi-Regime Empirical Diagnostics (`{"part": "diagnostics"}`, `5/5` PASS)

1. **Authentic `MONIC_M1` Miniature Campaign at `u = 5` (`p = 27631, r = 27481`):** 100 matched-`q` ideals (`q > 1024`) + 6 live replays incl. 2 two-hop depth-2 chains: `0/100` zeros vs `19.80` summed bounds, `f_d1/ctrl = 0.9380` (`fano = 0.628`), `g_d1/ctrl = 1.0316` (`fano = 1.318`), all Fano `<= 1.50`; H5-W scaled EA survivors `741.64 / 759.64 = 0.9763 < 1.00`.
2. **24 Real `MONIC_M1` Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65}, 2^{212}]`), `3,456` boot candidates gated (`0` fails), `cf`/`cg` sextiles below padded `QBINS` (`R=4` min ratio `1.49`, `R=16..128` min ratio `1.03 >= 1.0`), model size headroom `min = 2.72x, med = 5.51x`.
3. **Scaled Quadratic-Tower Structural Analogues (`u = 13, p = 79` and `u = 2, p = 13`):** Scoped structural analogues of strict-`k=1` Boole-union behavior (not `MONIC_M1` measurements): `0/224` zeros (`u = 13`, `obs/env = 0.1961`) and 64 live strict-`k=1` roots + 9,870-root dataset (`u = 2`, `pooled_oe_fail = 0.7935 < 0.85`).

## 3. L-LA: H-trim and H3-left at Asymmetric `(Lf, Lg) = (62.10, 61.50)`, `exc = 0.508`

The 9-scale `2^{20}..2^{28}` `W=100` H3 ladder at `(Lf, Lg) = (62.10, 61.50), exc = 0.508` (`nf=388.08, ng=465.95`, `36/36` zero-loss runs, `min_ncols=1,529>=1,000`, `avg_w=100.00..100.09`) trims to `texc=floor(1.15e-4 U')` (`surplus/texc=0.9989..1.0003`) with `NU_SW_CAP=NU_L_CAP=0.000160` (`1.317x` above `2^{28}` mean `1.215e-4`), `K5_CAP=8.00` (at `C_UNIT_5=5.87`: `2^{28}` mean `7.9110`), and `TAB_R_CAP=1.00`. On the pre-collapse scales `2^{20}..2^{25}`, `N_sw/U'` fits `A (log2 U')^{-beta}` with `beta=6.762`, `max_rel_fit_err=0.0907<0.15`, while all three post-collapse scales `2^{26}` (`0.638x`), `2^{27}` (`0.505x`), and `2^{28}` (`0.580x`) decay strictly below the power-law envelope. L-LA trims to target surplus `6` (`N_l^sim=c+6-nrec<=c+6`, `D=N_l+5=N_l^sim-1`, `RANK-BRIDGE.md`).
- **H-trim:** `c<=c_old`; uncollapsed (`>=100` cols, `W>=90`) merges keep `TAB_R_CAP=1.00`, `W<=100.5`, `K5<=1.31 K5_CAP=10.48` (`K5_LLA=1.31`), reaching surplus `6` in `<=2^{12}` passes (`<=13,812` Ir/pass/rel + `8,192` Ir/dropped row vs `2^{28}` Ir/rel charged in `misc`). Evidence: `31/31` paired runs at `2^{18}..2^{22}` (`exc=0.508`, `texc_old=max(25,floor(1.15e-4 U'))` vs `6`, `trim_pairs`; `0` lost columns): `tab_r<=0.797`, `W<=100.33`, `K5` ratio `<=1.3061<=1.31`, `passes_at_prod=158<=4096`; plus live `2^{13}` `live_trim_pair` (`seed=20261184`) and `part='filtsim'`.
- **H3-left:** `c_old/U'<=NC_CAP=1.5e-5` at `U'=2^{54.859}` (`N_l^sim/U'<=1.5e-5+6/U'<=2^{38.8340}`), which is **`2.319x`** the top-scale `2^{28}` mean `ncols/U'=6.47e-6` and **`6.396x`** the largest of 3 extrapolated laws at `U'=2^{54.859}` (`pred_ypow=4.77e-10`, `pred_exp=2.21e-13`, `pred_invlin=2.35e-6`; all 9 doubling ratios `<=0.7886<1.0`).

## 4. Plan-Dependent Numbers & KNAP (`proof.md` §§4, 9–10)

`MONIC_M1` `plan59` + `4` two-step bottom `[55.0,57.0,59.0]` special-q nodes (`Lf=62.10, Lg=61.50, exc=0.508`, `LB=59.0`, `J_cut=55.0`, `J_mid=57.0`, `R=(72,62)`, `bo_bot=0.0002`, `p0_floor=0.001` on all 62 main DAG nodes, `66` nodes total, `BA=2.0, D2=2.0`): `boot=[180,80,12,1]`, `ea=[1,1250]`, `mu_min=609.598>=500`, `p0_max=0.003270<=0.005`, `Phi_tree=0.386387<=0.50`, `E[runs/log]=1.62969<=2.00`, `boot_prob=2.047e-15`, `boot_root_bytes<=2^{60.7892}` B `<2^{64}` B.
- **KNAP values** (default run, incl. 2-step bottom `[55.0,59.0)` Boole terms `bbw=9.3578e24`, `bbp=0.003293`, `bbc=12.230`; worst row in brackets): `w_dag_one=9.5533e26` (`1.4508e27`), `Phi_tree=0.386387` (`0.583273`), `c_det_one=955.2`, `E[runs/log]=1.62969`, **`two_logs=77.457665`**, claim `80.735332686`.

## 5. DESCBK: All Six Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof (`kernels_v32.s` / `descent_bn254_v6.py` / `audit_bn_cm.py`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|10.6|`desc_sieve_hit` (`9` ops) + `C_LAT_APPLY` (`1.26`) `=10.26<=10.6`, unaccel `5.149<=10.6`|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8` (`ld64b+orr`, `13/64=0.203125`), `desc_zero16` (`st64b`, `10/256=0.0390625`)|
|`PAIR_SETUP`|7.7088e7|46,000,000|`univ_pair_setup_p59_ir_int=45,792,244` (3-stage unconditional Bareiss LLL, strict v54 ops + `2x` restart)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 16,602,300 < 16,777,216`|
|`FIX_LLL`|2^{40}|402,000,000,000|`univ_boot_wc_ir_int=401,227,095,552` (3-stage unconditional Bareiss LLL + primal-dual Jacobi bound, strict v54 ops + `2x` restart)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (checked across all 164 ECM targets)|

`part='descbk'` (`which='a'` & `'b'`) verifies `shipped_equals_declared=True` and `each_item_off_raises_the_claim=True` for all 6 switches.
