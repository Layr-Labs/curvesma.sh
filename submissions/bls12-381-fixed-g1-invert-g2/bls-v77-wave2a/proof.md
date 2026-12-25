# BLS12-381 `bls-v77-wave2a-r2` -- Self-Contained Proof & Audit Certificate (`bls12-381-fixed-g1-invert-g2`)

- **Author:** `odinfree`
- **Track:** `bls12-381-fixed-g1-invert-g2` (`FAPI (C_ref=20,000)`, `n_aux = 0`)
- **Declared Claim:** **`<= 2^83.847675`** units (`83847675/1000000`, exact rational UB `2^83.847375`, reserve `+0.300 mbit`; `-5.625 mbit` vs donor `30d60547` `83.853300`, `-22.265 mbit` vs `bls-v75-ultra` `83.869940`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.485693 B` (`11.2021 EiB < 16.0000 EiB`), global `2^95.485693 B` (`<= 2^100 B`), cold preprocessing `2^75.893831 units`
- **Success Probability:** `p_run_lb >= 0.999464072`, `p_gate_lb >= 0.390209124`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing)

## 1. Wave 2A-r2 Upgrades Over Donor `30d60547` (`bls-v76-ultra`)

1. **Zero-Shim Multi-Stage `k_2 = 0` `bp2b_u(GS) -> pw_mont_ct_untw -> ip2b_ct(CT)`:**
   - Donor `30d60547` paired `bp2b_u` CT with `ip2b` GS (`pw_mont_tr8 = 956 Ir/64e`). Wave 2A-r2 switches `k_2 = 0` forward `bp2b_u` to GS/DIF (`_ntt60_v77_18x_r8_gs_bar8_u1_ls64_asm`, live-audited **`2724 Ir/256e`** across all 10 `18x` primes and `+/-18.0q` extremal inputs, + `3x r8_gs` + `gs_tr8`) and pairs it directly with `ip2b_ct` CT/DIT (`_ntt60_v77_18x_pw_mont_ct_untw_tr8_u1_ls64_asm`, **`736 Ir/64e`**, `-220 Ir/64e`, natural-order output).
   - Verified zero-shim end-to-end cyclic convolution in `v76_audit_ntt.py` on both **`M = 64 = 8^2`** (all 64 indices) and **`M = 4096 = 8^4`** (16 sampled indices), plus `768 = 12 * 8 * 8` and `3072 = 6 * 8 * 8 * 8`.
   - `k_2 = 1` remains CT-fwd (`bp2b_t`) -> GS-inv (`ip2b_gs_1p`).
2. **Untwiddled `s = 0` `bar8` Entry (`_ntt60_v77_18x_r8_ct_untw_bar8_u1_ls64_asm`):** Live-audited **`972 Ir/128e`** (`1944 Ir/256e`), reducing all 8 lanes to `[0, 1]q` at `bo1_t` (`3/4*d`) and `bp1_t` (`N/2`).
3. **Interval-Proved `idft6_no_sub2q` (`_ntt60_v76_18x_idft6_1mul_hybrid_u2_ls64_asm`):** All 24 redundant `sub x8..x15, x8..x15, x28, lsl #1` centering lines removed from `k_2 = 1` (`286 -> 278 Ir/48e`), live-audited across all 10 `18x` primes over the full worst-case GS hull **`[-0.10q, +1.10q]`** (matches `iv_gs`).
4. **Live-Wired 26-Stage Exact ARM64 `smulh`-Floor Interval Proof (All 10/10 `18x` Primes, Zero Bypasses):**
   - `worst_peak_q_ceil4 = 23.3861q` (vs `min_H = 18.3266q`), **`min_margin_q_floor4 = +0.6757q`**
   - `fwd12_1mul_peak_q_ceil4 = 12.5333q`, `dft6_odd_hull_peak_q_ceil4 = 14.9894q`, `pw_mont_peak_q_ceil4 = 21.4837q`
   - `idft6_1mul_hybrid_peak_q_ceil4 = 11.6391q`, `fold_mask_prebar_peak_q_ceil4 = 17.9376q`
   - `inv12_1mul_u64` unsigned range: **`[2.1665q, 34.0608q]`**, high margin **`+3.7193q`** below `2^64`.

## 2. Core Primitives, `H-SC`, `FEAT_LS64` & Physical RAM

- **18x-Tier `CRT10-FRAC256` + 5-Char Bijective Simple Tabulation (`b_lsh = 157`, `G = W/16`):** `c = [298, 292, 272, 271, 251, 248, 238, 226, 222, 220]`, `Pi_10 = 2^585.6447`, `P_LSH_SURV = 1868/1869`, `17/16` insert rate, `bucket_ovf_ub = 4.250e-05`, `fp_cap_loss_ub = 4.907e-04` (`exp_fp_lsh = 1053821.26` vs `VERIFY_CAP = 2^31`). Self-contained 4-line Cauchy-Schwarz/PSD-trace 4th-moment bound `E[X^4] <= mu + 3^c * mu^2`.
- **30/30-GPR Zero-Shift `fp6_eval5` Leaf:** `Fp12_mul = 12,064 Ir` (`pre_sums 266 + 3*eval5 3379 + glue 429 + RED384-8x48b 1232`), `Cyclo_sqr = 5,492 Ir`, exact 4,096-vertex + 8,192-class mod-2 parity proof.
- **Sidon DAG:** Fix root vertices `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `V65_CRT10_DEEP_V15` (`M_g1 = 42`, `M_max = 56`, `eF = 6.8335`, `eConj = 1.8130`, `eM = 10.4141`).
- **`H-SC` (`eta = 19/20 = 0.95` unchanged vs donor):** Applies only to `E[M]`; `p_run_lb` and `p_succ_lb` use strictly unconditional vertex-disjoint Dawson-Sankoff bounds. Zero-`H-SC` unconditional row: `85.603623`.
- **`FEAT_LS64` & Companion ARMv8.0-A (`0 ls64`):** **`89/89`** exported `.globl` symbols live-audited in `v76_audit*.py` (`58/58` primary `ir_*` fields, `37` `v80` diff fields, zero dummy stubs, zero unused `.s` files). `V80_PROF` sets unused stratified LS64-only fields (`ir_r8_ct_untw_bar8_128e`, `ir_pw_mont_ct_untw_tr8_64e`, `ir_r8_gs_bar8_256e`) equal to primary since `use_18x_stratified_r8=False`.
- **Peak Node RAM:** `12915101705899100592 B` = **`11.2021 EiB/node`** (`step = 28`, `u_live = 12`). Static tables: `CMQ10-48b` `0.2266 EiB`, `RED384-8x48b` `0.1250 EiB`, `Kummer-L5-43b` `0.0391 EiB`, `CombLoc` `0.000275 EiB`, `Tab5` `1.251 GiB`.

## 3. Live Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.095%` | `170861032630260246475881103606` |
| `fwd_ntt` | `31.163%` | `108452670262078455744058252142` |
| `fwd_leaf` | `15.831%` | `55096486114241929058736907762` |
| `crt10_tab5` | `2.148%` | `7474677419665077465454091143` |
| `shard_route` | `0.750%` | `2611634279160087307206851123` |
| `bpc_route` | `0.534%` | `1859552536097673452369198503` |
| `chain_hash` | `0.258%` | `896840120502702725001854063` |
| `preproc` | `0.212%` | `736421541681340364458633986` |
| `prologues` | `0.009%` | `31206920647707210376875261` |
| `aux_stream` | `0.000%` | `0` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v76_18x_eval5` | `83.847375` | `83.847675` | `+0.000` | `0.999464072` | 11.2021 EiB |
| `v76_10p5x_b164_above_bday` | `83.874592` | `83.874892` | `+27.217` | `0.999950963` | 11.2021 EiB |
| `v76_6x_b172_above_bday` | `83.873648` | `83.873948` | `+26.273` | `0.999950657` | 11.0545 EiB |
| `v76_track_b_lt256tib_p48` | `83.940549` | `83.940849` | `+93.174` | `0.999506226` | 187.991 TiB |
| `v76_no_ls64_armv80_0ls64` | `84.047204` | `84.047504` | `+199.829` | `0.999464072` | 11.2021 EiB |
| `v76_eta090_conservative` | `83.873260` | `83.873560` | `+25.885` | `0.999464072` | 11.2021 EiB |
| `v76_eta100_ideal` | `83.822949` | `83.823249` | `-24.426` | `0.999464072` | 11.2021 EiB |
| `v76_zero_hsc_uncond` | `85.603323` | `85.603623` | `+1755.948` | `0.999464072` | 11.2021 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v75_baseline` | `83.869640` | `83.869940` | `+22.265` |
| `abl_no_v76_fp6_eval5_leaf` | `83.857872` | `83.858172` | `+10.497` |
| `abl_no_v76_18x_stratified_debar` | `83.853480` | `83.853780` | `+6.105` |
| `abl_no_v76_idft6_1mul` | `83.849665` | `83.849965` | `+2.290` |
| `abl_no_v76_inv12_1mul` | `83.848765` | `83.849065` | `+1.390` |
| `abl_no_v76_fwd12_fold_tab5` | `83.849486` | `83.849786` | `+2.111` |

## 4. Assembly Manifest (`19` `.s` Files, `29` Files Total, `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `27246` | `armv8.7-a+ls64` | `235904d05ca7eed1...` |
| `cmq10_v69_leaf_ls64.s` | `6875` | `armv8.7-a+ls64` | `cb9099af420c2e22...` |
| `crt10_tab5_v76_ls64.s` | `31219` | `armv8.7-a+ls64` | `57761856a5299888...` |
| `crt10_tab5_v76_v80.s` | `15984` | `armv8-a` | `bff8b2c066c2ecfa...` |
| `dft12_v76_18x_1mul_ls64.s` | `28681` | `armv8.7-a+ls64` | `69adbeafb5d152ea...` |
| `dft6_fold36_v76_ls64.s` | `21811` | `armv8.7-a+ls64` | `11aa718ef63a4ee8...` |
| `fp381_v69_red_kum_ls64.s` | `23858` | `armv8.7-a+ls64` | `f11e1f32306445ff...` |
| `fp381_v76_eval5_leaf_ls64.s` | `47769` | `armv8.7-a+ls64` | `8ef81119f8712e4e...` |
| `fp381_w11_leaf_v80.s` | `59905` | `armv8-a` | `b68008b3b47c1b88...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29127` | `armv8.7-a+ls64` | `6f2895020bf50965...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `49504` | `armv8.7-a+ls64` | `0819fad7c10e606a...` |
| `ntt_v65_16x_v80.s` | `34151` | `armv8-a` | `c13b95a4c91af6bb...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `57772` | `armv8.7-a+ls64` | `f54a9bc906ecd384...` |
| `ntt_w13_madd_v80.s` | `16006` | `armv8-a` | `77f6452bbd74e72f...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `49649` | `armv8.7-a+ls64` | `953970942577006f...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48125` | `armv8.7-a+ls64` | `d21d589a566a7682...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49527` | `armv8.7-a+ls64` | `23864a9f1e15add9...` |
| `r8_v65_16x_untw_u2_ls64.s` | `56687` | `armv8.7-a+ls64` | `b963364ecbe9758b...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48124` | `armv8.7-a+ls64` | `137bf7200fb0fdfa...` |
