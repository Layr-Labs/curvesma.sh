# ADAPTIVE.md: `K=64` 6D+6D `B_1` Descent, Exact `peel_h` `R_1` Low-Band & Exact Zero-Cap `BA=6` 3-Gate Boot

## 1. Pure `k=1` Multi-LB `[54.4..62.0]` 6D+6D `B_1` DAG, Exact `peel_h` Low-Band & Exact Zero-Cap Boot

Pure `k=1` Boole descent (`534` Multi-LB nodes on `[59.0,215.0]` + `92` exact `0.1`-bit bottom leaves `[54.4,59.0]->54.4` + `16` exact `R_1` low-band leaves `[47.0,54.4)`, `p0_floor=0.001`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort, unconditionally zero-count-cap `BA=6.0` `B[0]`-only 3-gate bootstrap** (`BOOT_1CAND_CAP_ON=True`, `BOOT_3GATE_ON=True`, `BOOT_SG_ON=False`, `BA=6.0`, `BOOT_ALPHA_G=0.0`, `boot=[175,96,22,0]`, `ea=[0,1340]`):

1. **Deterministic `K=64` Incremental 6D+6D `B_1` Descent Sieving (`DESC_B1_6D6D_ON=True`, `fd_bounds.py::verify_desc_b1_6d6d`):** Splits each 12D half-ball `||a||^2+||b||^2<=R^2` (`R in [2..117]`) into `K=64` prefix-bucket 6D+6D slices reusing Band-1 kernels (`C_LIST_B1=5.78`, `C_B1C_ROW=15.15`, `C_HIT_LO=1.251`) on `[2^8,2^{p_1}]` and `desc_sieve_hit8` (`SIEVE_HIT=6.01>=5.51` & `>=6.005=C_LAT_LEAF+PT_FB_EXC`) above `2^{p_1}`. Verified live in `default`: `116/116` radii identity exact, `25,880` live hits `0` errs, `max_stor<=2^{78.06}` B, `max_lnodes=1,092,189<2^{27}` (`R=58: 16.316`, `R=80: 14.415`, `R=103: 13.194`, `R=117: 12.650` Ir/cell). `mu_min>=501.57`, `p0_max<=0.003972`, `bot_mu_min>=1745.28`, `bot_p0_max<=0.001145`.
2. **Exact `peel_h` Lower-Band `[47.0,54.4)` (`eval_low_band_r1`, ZERO hardcoded `0.4`) & Live `H5` Adaptive-Child Audit:**
   - Uses exact `peel_h=0.998443` everywhere (`no_hardcoded_04=True`). Below `47.0`: strict Boole `1-u_f-u_g>=0.995`. On `[47.0,54.4)` (`16` leaves): 1-hop `R_1`-weighted exact `k`-prime Dickman convolution, exact outward-conservative `R_1`-only `PAIR_SETUP` (`F0_r1<=2^{47.219}`), and 6-step escalating `L_{q*p_j}` (`p_j in {1,19,41,59,97,131}`, real BN254 `g`-side split primes `<2^{7.04}` in `R_1`), with `10x` correlation margin (`LOW_BAND_CORR_PEN=10.0`) and `2x` work margin -> `pfail_max<=9.16e-5`, `w_max<=2^{62.1465}` u, `mu0_min>=10.91`.
   - **`verify_h5_qaux_and_adaptive` (live in `default` & `boot_evidence`):** Verifies `72` `L_{q*p_j}` pairs (`0` div errs, `4.86%` short-basis overlap, `r=0.0522`), PLUS `39` real BN254 `40..69`-bit 2-hop adaptive-descent child ideals `q'` vs `39` matched uniform primes (`312` fresh short vectors each, `0` parent collisions, `0` div errs, `s18_ratio=1.0021`, `b0_diff=-0.0095`, `gs_diff=-0.0187`, `ng_diff=+0.232`, `12` pairs live-replayed).
3. **Zero-Abort, Unconditionally Zero-Count-Cap `BA=6.0` `B[0]`-Only 3-Gate Boot (`H-EB0/H-EB1/H-EB3`, `H-EB2` Eliminated):**
   - Uncapped `11/40->9/10` Bareiss LLL (`P(Abort)===0`, WC `40.69B<=41B`, `H-EB3` `C_LLL_EB=1.56B`, `4,096` `MT19937` prod runs: `mean=1,056.1M`, `max=1,108.7M`, Maurer-Pontil `delta=1e-9` `1,557.9M<=1.56B`). `v=B[0]` only (`4,028/4,096` primitive) eliminates `H-EB2` (`pair_loss===0.0`).
   - **Unconditionally zero active `#A/#B` count caps:** `boot=[175,96,22,0]`, `ea=[0,1340]` (`x_ea=59.0=LB` with ZERO `(59,x_ea]` strip; `nA=96 => #B===0`; and `23*59.0=1357.0>1340=tau1 => #A<=22` is unconditionally implied by Gate 1 `N_{>59}<=2^{1340}` for every `N>=1`, asserted live by `zero_count_cap_exact_ok=True`). Pure 3-gate bit-sum `E_use(N)`, `BOOT_ALPHA_G=0.0`, **`BA=6.0`** (`1/BA=0.1667`), exact `sc=2` `KNAP-SG`, deferred Step B `<=2^{57.997}` Ir charged `2^{59}`.
   - **`boot_evidence` (`~4.3s` local):** `prod_s28` (`995` 1,711b `B[0]` norms vs `995` ctrl to `2^{28}`: `27.863 vs 27.534`, `1.0120x`), `prod_s59` (`249` 1,711b `B[0]` norms vs `249` rand to `2^{85}`: `(20,59]` `236 vs 234` `1.0085x`, bits `1.0304x`, `(20,61.42]` `238 vs 241`, `(59,85]` `8 vs 14`, `0` primality errs, `4` live-replayed norms `0` div errs), `mini_6regime` (`429` real 3-gate successes across `6` regimes & `4` towers, `35,651` kept lats, `m/LB=5.67..9.58`, `m/L_top=1.91..3.99`, EVERY 95% CI LB `>=0.2175>0.1667=1/BA`, `18/18` live-replayed `0` errs), plus `prod_lll_eb_replay`, `prod_s20_512_audit`, `dp_quadrature_check`.

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays (`0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`).
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. Plan-Dependent Numbers & DESCBK (`part='descbk'`)

`Phi_tree<=0.347423`, `E[runs/log]<=1.532386`, `two_boot_exp<=73.4443`, `two_dag<=73.6943`, **`two_logs<=2^{74.574691004}`**, claim **`<=2^{75.505778714}`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.01|`desc_sieve_hit8` (`34/8+1.26=5.51<=6.01`) & `C_LAT_LEAF+PT_FB_EXC=5.931+0.074=6.005<=6.01`|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`)|
|`PAIR_SETUP`|7.7088e7|7.766M..10.602M (`8.343M` @59b)|8-stage `9/32->3/4` Bareiss LLL WC `q(nb)` + `20,000` Ir GS setup|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC)|`univ_boot_wc_ir_int=39,973,153,212<=41B` (`P(Abort)===0`; `H-EB3` `C_LLL_EB=1.56B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`)|
