# ADAPTIVE.md: `v149` Pure `k=1` Boole DAG, Dual-Certified Rank-6 Tail Reserve & Charged `P_EXC_SQ=0.00014` Special-`q` Gate

## 1. Stage-4 `plan59` DAG & `H5-B2` Dual-Certified Short-Sublattice Tail Reserve
1,036-node pure `k=1` Boole DAG (`LB=59.0`, `p0_floor=0.001`, 944-row `0.25`-bit `L_top=175` `plan59` [`R in [35..94]`] + 92 `0.1`-bit bottom leaves on `[54.4,59.0]->54.4` [`R in [58..69]`], `G_HI_ONE_ON=True`, `BOT_SUBBINS_ON=True`, `mu_min>=500.56`, `bot_mu_min>=1822.12`, `p0_min>=0.001139`, `p0_max<=0.004119`, **`Phi_tree<=0.581333`**, **`E[runs/log]<=2.388530`**, both rounded **UP**).
- **Exact Dual-Certified Rank-6 Tail Reserve (`exact_levels.py::_rank6_tail_tab`, charged in `fd_bounds.py::desc_b1_6d6d_cost`):**
  - Splits at `eta = 0.185` (`lambda_1 <= 0.185 * p^{1/12}`): **100%** of the discrete sub-`0.185` DFS work tail is bounded via `1,197` live-verified exact integer dual LP certificates (`max_D=20, max_v=35`, `9,937` B b85, `(-A_{ts,m}^T) y == D_lcm * c_vec`) on 168 canonical Fubini subsets with unconditional `1960*ex + 4*FP + 18/128` node weights (LLL `d_0 <= 0.67^{-5.5}*sqrt(S)` excludes `oo[0]` for `R > 9.04875*sqrt(S)`), exact primitive 12D half-ball counts `H_{12}^{prim}(S)`, exact `G_6 >= 125,620*T_2`, **`c_w(B_q) := (6*125,620/L)*q^{1/6} >= 0.080`** (no sqrt; live `>= 0.1657` `default`, `>= 0.1389` on 24 stored, `>= 0.1350` on 42 fresh BN254 `special_q`), **`M_A(B_q) <= 8.60`** (live `<= 6.6759` on 24 stored, `<= 7.7488` on 42 fresh), runtime `special_q` gate with explicitly charged skip fallback **`P_EXC_SQ=0.00014`** (`p_0 -> P_EXC_SQ + (1-P_EXC_SQ)*p_0` on every DAG and leaf node in `evaluate_descent`, `0/66` failures across 24 stored + 42 fresh bases; ultra-skewed planted 109b ideal `c_w=0.000118` triggers skip), and `7+6>12` dual dimension-count inequalities across `t* in {0..6}` (`C_up=14.66`).
  - Sub-`0.185` witness `gs=0.1766` (`R=46, b=51, S=11`): `62,354,754 <= 2,395,858,998,310` Ir (`38,423x` headroom!). Reserve adds `211.85` Ir/eh at `R=46`, `41.72` at `R=58`.
  - Bulk (`lambda_1 > 0.185*p^{1/12}`): uncapped Q32/Q38 FP DFS (`0%` hit truncation) charged at **`SIEVE_HIT=43.0` Ir/hit** (`H5-B2`), corroborated by `1/N(P)` sampling (`ub3 <= 41.18`, Mertens `33.87`, `28/28` seeds), 6 near-cutoff bulk `(0.22,0.686]` BN254 pullback ideals (all `marg/eh <= 42.57`, `tot/hit <= 31.15 <= 43.0`), 2-sided `u=+5` `live_d2` + 3-gate boot, and five `[65..171]`b BN254 1-sided + `109`b skewed ideals (`ub3=15.75<=43.0`).
- **Monge-DP `K=24` D1 (`part="d1"`):** `_D1_ROW_IR=92` (`lhs/rhs<=0.8115`, `max_stor<=2^{79.99}` B).
- **Zero-Abort `B[0]`-Only 3-Gate Boot (`[175,91,13,1]`, `BA=4.0`, `sc=2 KNAP-SG`):** `FIX_LLL=29B`, `H-EB3 E[lll_ir]<=1.42B` (`4,096` runs `mean=1.0561B`, env `1.4115B`), `600`-lat `boot_evidence` CIs `>=0.3529>0.25`.

## 2. DESCBK Constants (`part="descbk"`)
|Constant|Typed|Proved|Note|
|---|---:|---:|---|
|`SIEVE_HIT`|64.0|43.0|Bulk `lambda_1>0.185*p^{1/12}`; sub-`0.185` dual-cert Rank-6 tail charged separately in `desc_b1_6d6d_cost`|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`, Citardauq `_desc_bound_q2_line8`|
|`PAIR_SETUP`|7.7088e7|25,350,000|`15,344,534` (14-stage `5/19->23/25` Bareiss LLL) + `10.0M` `DFS_FIXED`|
|`IDEAL`|2^26|2^24|`16,602,300<16,777,216`|
|`FIX_LLL`|2^40|29B / `1.42B`|Uncapped `11/40->9/10` (`P(Abort)===0`), `H-EB3`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`)|

## 3. Plan Summary
`two_logs<=2^{76.038382801}`, `two_dag<=2^{75.801728}`, `two_boot_exp<=2^{73.313764}`, `boot_prob>=8.4715e-17`, `claim<=2^{74.966419441}`.
