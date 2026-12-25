# bls-v63-stacked -- bls12-381-fixed-g2-invert-g1 Proof & Audit Certificate

- **Author:** `odinfree`
- **Track:** `bls12-381-fixed-g2-invert-g1` (`FAPI-2 (Fixed-G2 Pairing Inversion into G1)`, `C = 20,000`, `n_aux = 0`)
- **Declared Claim:** `<= 2^84.457290` units (`84457290/1000000`, exact outward pure-`Fraction` UB `2^84.455290`, reserve `+2.000 mbit`)
- **Topology & Memory:** `P = 2^32` nodes on `H(3; 2048, 2048, 1024)`, global RAM `<= 2^95.667156 B <= 2^100 B`, cold preprocessing `<= 2^76.714330` units.
- **Unconditional Zero-H-SC / Zero-KC-V55-S4-BP-YE Probability:** `p_run_lb >= 0.999831897`, `p_succ_lb = p_gate * p_run_lb >= 0.390000001 > 0.39`.

## 1. V63 L5-Verified Upgrades Stacked on V62

1. **Winning Sidon DAG `W6_V13_ULTRA_COMPACT` (`L4_w6_r1` PASS):**
   - `V = 13` active vertices (`15`-node minimal tree: `2` roots, `9` sqrs, `4` muls), `M = 42` optimal directed `L/R` edges (`|both| = 6`, causal `eConj = 1.8129`, `eF = 6.8327`, `eM = 10.4115`), exact `[m1, m2, m3] = [366, 119, 7]` 4-set census with `L3W3-m01` `p3 = 0.992581`, and `8` strictly vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 98`).
   - Explicit Jensen refutation of `KC-V55-S4-BP-YE` (`25/81 < 27/81`) + rigorous sequential vertex-disjoint Dawson-Sankoff `eta_rig >= 0.98`.
2. **L3 W6 `bar8`-Elimination Kernels with Strict Dispatch Guards (`L3_w6_r1` Task A PASS):**
   - Shipped in `dft6_fold36_w6_v63_ls64.s` alongside hybrid `DFT_6_pruned + IDFT_6_cyc + L1 36/10 Ir/8e fold_mask_surv_v62` (superseded 64-Ir/38-Ir folds absent).
   - `gstwl_sub4q` (`73 Ir/8e`) & `tr8_sub4q` (`648 Ir/64e`) strictly dispatched on **`c <= 885` (`5x` primes `(1010, 997, 961)` EXCLUDED!)**.
   - `idft6_cyc_7x` (`350 Ir/48e`) strictly dispatched on **`c <= 748`** (`c > 748` keeps `idft6_cyc` `366 Ir/48e`).
   - Safe zero-new-kernel split-tier `bo1_0` (`clean`) & `io_0` (post-`fold_mask_surv_v62`) `6x` on `5x` primes; strict 25-stage interval proof passes **`17/17`** primes (`min_margin >= +0.2530q`) and contiguous zero-shim `chained_ntt.py` passes with `B-03 < 2.15q`.
3. **Real Compiled ARMv8.0-A (`no-LS64`, `0 ls64`, `0` Spills) Companion (`L3_w5_r1` + `L2_w3_r1` PASS, Closes `L1V62-m01` / `L1V62B-m01`):**
   - Shipped in `ntt60_dft6_v63_v80.s` (`-march=armv8-a -Werror` on macOS & Linux): real compiled `L2 W3` `R8` (`620/632/444 Ir/64e`) + real compiled `L3 W5` `DFT_6_pruned` (`138/36e` = `552/144e`, `90/12e` = `360/48e`), `IDFT_6_cyc` (`100/12e` = `400/48e`), and `fold_cyc_mask_surv` (`29/4e` = `58/8e` surv, `7/4e` = `14/8e` skip), plus honest `L1V61-m03` `inv12_v80 = 144 Ir/12e`.
4. **Closure of `L1V62-m02` & `L1V62-m03` / `L1V62B-m02`:**
   - Exact integer private-table RAM accounting (`0.6742 EiB/node` on Track A) and explicit runtime invariant `assert (not is_l2cs) or (l2_cert_1v == d * 10)` in `ledger.py`.

## 2. Exact Simultaneous 4-Phase RAM Accounting

- **Exact 4-Phase Physical Peak Node RAM (`L1V62-m02` exact integer match):** `12.7035 EiB/node` (`2^63.667156 B < 2^64 B = 16.000 EiB/node`, `+20.6%` headroom), binding at step `m = 97` (`M_max = 98`, `u_live = 2`).
- **Private Tables (`0.6742 EiB/node` exact sum from `ledger.py` bytes):** `CMQ14-48b = 0.2266 EiB`, `Kummer-43b = 0.0391 EiB`, `RED384-48b = 0.1250 EiB`, `L3a-47b = 0.1719 EiB`, `P191-48b = 0.1113 EiB`, `CombLoc-39b = 0.0003 EiB`, plus `12.0293 EiB/node` live state/stored tiles.


## 3. Cost Breakdown & Sensitivity Matrix

| Bucket | Share |
| --- | ---: |
| `aux_stream` | `0.000%` |
| `bpc_route` | `0.736%` |
| `chain_hash` | `0.215%` |
| `crt_p191` | `4.424%` |
| `fwd_leaf` | `13.584%` |
| `fwd_ntt` | `31.307%` |
| `inv_ntt` | `49.016%` |
| `preproc` | `0.183%` |
| `prologues` | `0.008%` |
| `shard_route` | `0.527%` |

| Sensitivity Row | Claim (`log2` units) | Delta vs Primary | Peak Node RAM |
| --- | ---: | ---: | ---: |
| `primary_v63_linf_eta095` | `84.457290` | `+0.000 mbit` | `12.7035 EiB` / `13320601.4 TiB` |
| `v63_cons_s2_zero_twin` | `84.479388` | `+22.098 mbit` | `12.7035 EiB` / `13320601.4 TiB` |
| `v63_l2cs_all6x_eta095` | `84.451616` | `-5.674 mbit` | `12.7035 EiB` / `13320601.4 TiB` |
| `v63_lt48_256tib_retention` | `84.503030` | `+45.740 mbit` | `0.0002 EiB` / `209.7 TiB` |
| `v63_no_ls64_armv80_compiled` | `84.608031` | `+150.741 mbit` | `12.7035 EiB` / `13320601.4 TiB` |
| `v63_track_a_zero_dfull` | `84.680956` | `+223.666 mbit` | `12.7035 EiB` / `13320601.4 TiB` |
| `v63_uncompacted_inv_route` | `84.467069` | `+9.779 mbit` | `12.7035 EiB` / `13320601.4 TiB` |
| `v63_w2a_lcb99_eta09879` | `84.438263` | `-19.027 mbit` | `12.7035 EiB` / `13320601.4 TiB` |
| `v63_zero_hsc_uncond` | `86.207835` | `+1750.545 mbit` | `12.7035 EiB` / `13320601.4 TiB` |

## 4. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | --- | --- |
| `aux_route_sort_ls64.s` | `16872` | `armv8.7-a+ls64` | `3795d8e50f62839e...` |
| `crt14_p191_v59_fast_ls64.s` | `12858` | `armv8.7-a+ls64` | `2cd5d660fc1bf067...` |
| `dft12_v59_selfdual_ls64.s` | `56320` | `armv8.7-a+ls64` | `a3552c97dda9b739...` |
| `dft6_fold36_w6_v63_ls64.s` | `47154` | `armv8.7-a+ls64` | `9377ee4087c10fe4...` |
| `fp381_kummer_ls64.s` | `32644` | `armv8.7-a+ls64` | `493217bc615bf2e8...` |
| `fp381_v58_karat_leaf_asm.s` | `30379` | `armv8.7-a+ls64` | `ea8220a75587f9ec...` |
| `fp381_v58_leaf_fast_ls64.s` | `43632` | `armv8.7-a+ls64` | `64539dda04ecbc4c...` |
| `fp381_v59_kummer_sd_cmq14_ls64.s` | `21379` | `armv8.7-a+ls64` | `4dcf01280594ca9f...` |
| `ntt60_dft6_v63_v80.s` | `30175` | `armv8-a` | `24052b183b8ac27b...` |
| `ntt60_v58_r4_twgen_ls64.s` | `14970` | `armv8.7-a+ls64` | `c3ffa3a3560f1561...` |
| `ntt60_v59_r8_clean_ls64.s` | `56707` | `armv8.7-a+ls64` | `6d914dc0900d74bd...` |
| `ntt60_v59_r8_fused_ls64.s` | `52608` | `armv8.7-a+ls64` | `ce0b1d97d0725fb1...` |
| `ntt60_v59_r8_main_ls64.s` | `45535` | `armv8.7-a+ls64` | `fde4902edacad798...` |
| `ntt60_v60_fused_ls64.s` | `23810` | `armv8.7-a+ls64` | `25bc8a4b2d6e7b1b...` |
| `v61_flat64_leaf_comb_ls64.s` | `17458` | `armv8.7-a+ls64` | `c1c7e38c2654e81b...` |
| `v62_flat64_crt_aosoa8_ls64.s` | `52381` | `armv8.7-a+ls64` | `af1916becc4298c3...` |
| `v62_legacy_helpers_ls64.s` | `27128` | `armv8.7-a+ls64` | `7d8b942d37259999...` |
