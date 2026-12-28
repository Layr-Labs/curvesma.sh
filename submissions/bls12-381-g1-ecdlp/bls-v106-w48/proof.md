# BLS12-381 `bls-v106-w48` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.829411`** units (`86829411/1000000`, `CLAIM_RESERVE_NUM = 0`, `-3.750 mbit` vs direct parent W45 `86.833161`, `-10.065 mbit` vs W43 `86.839476`, `total_bytes=827293`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.510224 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999320169`, `p_gate_lb >= 0.390265315`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e86d7ddd685e90dd307b101021a8b0`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`)

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v106_tracka_asm` (`56.25 Ir/4e`, 64-bit node-pointer linked list, 2-unrolled ping-pong walk `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (W48 Fused 6-bit 64e `R8x8_bot` + `R8_12BF` Straight-Line `m64`/`m32_4g`/`nv8_4g` + Specialized `idft6` Edge `u8` + `inv12_v106` Ptr-Cache + `aux_v106` + `crt10_tab5_v106` + `eval11_v106`).** (1) `r8x8_v106_18x_bot_ls64.s` (`26,929 B`) replaces W45's 3-pass `R4x4x4_bot` (192 BFs, 863.125..927.25 Ir/64e) with a 2-pass fused 6-bit in-register `R8x8_bot` (`u32`, `x30=x17+256` & `x19=x17+128` ptr caching, `6889/8 = 861.125`, `7025/8 = 878.125`, `7049/8 = 881.125`, `7145/8 = 893.125`, `7281/8 = 910.125`, `7305/8 = 913.125 Ir/64e`, `-14..-17 Ir/64e` on Barretted bottoms, outputting `S_R8_12BF` natively across all 4 bottoms with `1024 B` tile twiddle footprint). (2) `r8_v106_18x_12bf_ls64.s` (`25,211 B`, 16 symbols) upgrades `m64` to straight-line unrolled execution (`1753.3125/1821.3125`), adds 4-group `m32_4g` (`1753.875/1821.875`) and `nv8_4g` (`1759.5/1827.5`), and preserves `u64` (`1753.0625/1821.0625`). (3) `idft6_v106_ls64.s` (`40,416 B`) upgrades `s4` to `u32` (`728.1875/764.1875 Ir/96e`) and specializes ALL 4 edge modes `s1(13), s2(5), s3(4), s5(2)` into offset-from-`x19` `u8` loops (`-30..-52 Ir/48e`, `-0.568 mbit`). (4) `inv12_v106_ls64.s` (`10,861 B`) caches `x27=sp+256` + `x19` stage bases + `u32` (`7017/8 = 877.125 Ir/96e`, `-10.0 Ir/96e` on both `+` and `-` zero-`r8_ex` variants, `pro = 38`); `ntt_v106_pw_mont_12bf_ls64.s` folds `add x27,#448` into 4th `stp` + `u128` (`664.0625 Ir/64e`); `r8_v106_18x_untw_12bf_ls64.s` (`u64`, `644.09375/128e`); `dft12_v106_ls64.s` (`u32`, `641.0625/96e`); `dft6_fold36_v106_ls64.s` (`u16`, `598.1875/144e`). (5) `aux_v106_tracka_ls64.s` (`33,347 B`, `-2.8 KB` vs W45) delivers 64-bit node-pointer ping-pong `chain_hash` (`56.25 Ir/4e`, `walk = 4` exact), 4-way shift-dispatched `radix16` `u32` (`36.50 Ir/4e`, `-9.5 Ir`), `part31` `u64` (`48.25 Ir/8e`), `resp1152` `u8` (`75.75 Ir/item`), `tbld_modp6` `u32` (`13.1875 Ir/row`), `tbld_cmq10` `u16` (`36.125 Ir/row`), and `ch_zero64` `u128` (`16.125 Ir/8b`); `crt10_tab5_v106_ls64.s` (`21,946 B`, `-10.8 KB`) hoists `extr x3` + `u4` (`600.75 Ir/4e`, honest `emit2_extra = 26`). (6) `fp381_eval11_v106_ls64.s` (`53,576 B`) cuts `-22/-20 Ir` (`10,797/11,861 Ir`, exact Farkas LP `171/342`, `1,109` pruned leaves, `0` uncertified), `fp381_v106_red_kum_ls64.s` cuts `cyclo_sqr_red8` to `4,769 Ir` (`-4 Ir`), and `cmq10_v106_ls64.s` preserves `2,250 Ir` + canonical `m5 = 7.998378*p`. (7) **W48 `s_bo2(k1)` Linear Sign Propagation & `conj_1v` Boundary Sign Fixup:** Because `bo2` uses `r8x8` (outputting `S_R8_12BF = (+,+,+,+,-,-,-,-)` with sign `s_bo2(k1) in {+1,-1}`), W48 propagates `s_bo2(k1)` linearly through `dft6 -> bp1 -> bp2a -> bp2b -> pw_mont` using plain `NEW12BF_B4/B5` and plain `r8_12bf_r8bf/pos` (`_bp1_nf = 0`, live-verified in Corner Seam E), so `s_bo2(k1)^2 = +1` cancels identically at `pw_mont`. On conjugated vertices (`conj_1v`, mapping `k1 -> (-k1) mod 2^30` and `k48 -> (-k48) mod 2^48`), `s_bo2(k1) * s_bo2((-k1) mod 2^30) = -1` on `2^30 - 2` slices and `+1` on the 2 self-conjugate boundary slices `k1 in {0, 2^29}` (`2^-29` fraction) and `k48 in {0, 2^47}`; negating those boundary elements is explicitly billed in `ledger.py` (`conj_bndry_neg_1v = t_cnt * (ceil_div(N, 2^29) * 4 + 72) = 125,829,840 Ir` per conjugated vertex, `~10^-21` relative, zero score shift), unifying the conjugated spectrum to uniform sign `-1` (absorbed at `0` Ir into the paired `pw_mont`/`inv12` sign).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.830617`), `eta=0.996` (`86.830134`), `eta=0.9975` (`86.829411`), `eta=1.000` (`86.828208`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.428926`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367197`; `0.000` primary impact).

## 5. Track W48 (`bls-v106-w48`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W48 Cuts (`-3.750 mbit` vs W45, `-10.065 mbit` vs W43, 0 extra RAM, 0 underbill):** `R8x8_bot` `u32` (`6889/8`, `7025/8`, `7049/8`, `7145/8`, `7281/8`, `7305/8`), `R8_12BF` `m64`/`m32_4g`/`nv8_4g` (`28049/16..3655/2`), `idft6_v106` `u32` `s4` (`11651/16`, `12227/16`) + specialized `u8` edge modes `s1..s5` (`1843/8..3051/8`), `inv12_v106` `u32` (`7017/8`), `pw_mont` `u128` (`10625/16`), `untw_12bf` `u64` (`20611/32`), `fwd12` `u32` (`10257/16`), `dft6_3in` `u16` (`9571/16`), `aux_v106` (`chain_hash` `225/4` `walk=4`, `radix16` `73/2`, `part31` `193/4`, `resp1152` `303/4`, `modp6` `211/16`, `cmq10_fill` `289/8`, `zero64` `129/8`), `crt10_tab5_v106` `u4` (`2403/4`, `emit2=26`), `eval11_v106` (`10,797/11,861`) & `cyclo_sqr_v106` (`4,769/5,800`).
- **W48 Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=146`, `U=30`, `id6_nb=10/10`, `min_margin = 0.4546q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.197%` | `138026557668445723829320164694` |
| `fwd_ntt` | `30.839%` | `84798695644379320739823611555` |
| `fwd_leaf` | `15.243%` | `41913281247409972699655776565` |
| `crt10_tab5` | `2.303%` | `6333812116646247775514659175` |
| `shard_route` | `0.252%` | `693457065673532754240529706` |
| `bpc_route` | `0.693%` | `1904790394713376364583931085` |
| `chain_hash` | `0.251%` | `691109365364000321679210701` |
| `preproc` | `0.191%` | `526029774943398178405387931` |
| `prologues` | `0.030%` | `83309851583200140196366118` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.830134` | `+0.723` |
| `v81_eta100_ideal` | `86.828208` | `-1.203` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+537.786` |
| `v81_zero_hsc_uncond` | `88.428926` | `+1599.515` |
| `abl_no_w48_all_v106_w45_ref` | `86.833161` | `+3.750` |
| `abl_no_w48_idft6_edge_u8` | `86.829979` | `+0.568` |
| `abl_no_w45_all_v105_w43_ref` | `86.839476` | `+10.065` |
| `abl_no_w45_leaf_eval11_cyclo` | `86.831568` | `+2.157` |
| `abl_no_w45_pw_mont_new12bf` | `86.830052` | `+0.641` |
| `abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref` | `86.851980` | `+22.569` |
| `abl_no_w42_hybrid_r4_w40_r8` | `86.883626` | `+54.215` |
| `abl_no_w36_sign_absorbed_9f` | `86.912821` | `+83.410` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v106_tracka_ls64.s` | `33347` | `armv8.7-a+ls64` | `a1276c5277e21dce...` |
| `cmq10_v106_ls64.s` | `15692` | `armv8.7-a+ls64` | `b0c7fa2bad8c0616...` |
| `crt10_tab5_v106_ls64.s` | `21946` | `armv8.7-a+ls64` | `090348fda33e70f4...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v106_ls64.s` | `12718` | `armv8.7-a+ls64` | `798c6a87ef4a3892...` |
| `dft6_fold36_v106_ls64.s` | `29344` | `armv8.7-a+ls64` | `c953ef3b1c83a838...` |
| `fp381_eval11_v106_ls64.s` | `53576` | `armv8.7-a+ls64` | `6ff50a42df3f177b...` |
| `fp381_v106_red_kum_ls64.s` | `35714` | `armv8.7-a+ls64` | `1a6cb1123eb39b0c...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v106_ls64.s` | `40416` | `armv8.7-a+ls64` | `8192ba5ea647dd0d...` |
| `inv12_v106_ls64.s` | `10861` | `armv8.7-a+ls64` | `5dd7fb6afb0fb3ed...` |
| `ntt_v106_pw_mont_12bf_ls64.s` | `3466` | `armv8.7-a+ls64` | `c3405ac4dd0bec03...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v106_18x_12bf_ls64.s` | `25211` | `armv8.7-a+ls64` | `4c3aee32c271b829...` |
| `r8_v106_18x_untw_12bf_ls64.s` | `17237` | `armv8.7-a+ls64` | `2de4d5898d34cc34...` |
| `r8x8_v106_18x_bot_ls64.s` | `26929` | `armv8.7-a+ls64` | `0f7bd57e8ce375db...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
