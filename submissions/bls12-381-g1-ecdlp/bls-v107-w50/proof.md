# BLS12-381 `bls-v107-w50` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.826339`** units (`86826339/1000000`, `CLAIM_RESERVE_NUM = 0`, `-3.072 mbit` vs direct parent W48 `86.829411`, `-6.822 mbit` vs W45 `86.833161`, `total_bytes=894600`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.507838 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999320169`, `p_gate_lb >= 0.390265315`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e86d7ddd685e90dd307b101021a8b0`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`)

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v107_tracka_asm` (`56.125 Ir/4e`, `u64`, 64-bit node-pointer linked list, 2-unrolled ping-pong walk `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (W50 Seam B 64B-Aligned `S_R8_12BF` Propagation + `R8x8_bot` 17-Add DP Ptrs + `R8_12BF` `u128`/`nv8_8g` + `eval11_v107` + `inv12_v107`/`idft6_v107`/`fwd12_v107`/`crt10_v107`/`aux_v107`).** (1) **Seam B 64B-Aligned `S_R8_12BF` Propagation (net `-1.496 mbit`, refuting W40 Kill Cert #23 and W45 Kill Cert #37):** Replacing `r8x8_bot_pos` on `ip1` with plain `r8x8_bot` saves `32 Ir/64e` (`-2.300 mbit`) with `0` interval regression (`min_margin = 0.4546q >= 0.40q`, `B = 146`, `id6_nb = 10/10`). Every column `t` after `ip1` carries periodic sign `s(t) = S_R8_12BF[t % 8] = (+,+,+,+,-,-,-,-)`. Because the cyclic fold offset `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` gives `8*off === 24 (mod 64)`, every folded target `x19 - 8*off` straddles two 64B-aligned cache lines (`x17_lo = x19 - (off_b + 40)` words `5..7` and `x17_hi = x17_lo + 64` words `0..4`). In `idft6_off3_u64` (`-off`, relative sign `sigma_-3(l) = s(l)*s((l-3)&7) = (-,-,-,+,-,-,-,+)`), splitting each folded slice into two legal 64B-aligned `ld64b`/`st64b` pairs (`+3 Ir/slice`, `+18 Ir/96e` on `s4`, `+6/+6/+9` on `s2/s3/s5`) flips `sub <-> add` on lanes `l in {0,1,2,4,5,6}` (`{0,1,2}` into `x17_lo` words `5..7`; `{3,4,5,6,7}` into `x17_hi` words `0..4`, keeping `{3,7}` and flipping `{4,5,6}`). In `fold_mask_surv_off3_u16` and `fold_sub2_surv_off3_u16` (`+off`, `src % 64 == 24`, relative sign `sigma_+3(l) = s(l)*s((l+3)&7) = (+,-,-,-,+,-,-,-)`), a legal 64B-aligned sliding-window `ld64b` starting at `src - 24` (`0` extra steady-state Ir) flips lanes `l in {1,2,3,5,6,7}` (`fold_mask_surv_off3`: `233/2 = 116.5 Ir/32e`, `0` extra Ir; `fold_sub2_off3`: `281/8 = 35.125 Ir/8e`, honest `+6` lane `neg`s), preserving `s(t)` identically on every surviving column `t`. Linear `io2 -> io1` (along `k1` at fixed `t`) commutes with `s(t)`, and `inv12_r4fuse_{s8,ns8}_u64` absorbs `s(t)` per lane inside `inv12` with `4+4+4+4 = 16` negations (`== 8+8+0+0`, `0` extra instructions, `877.0625 Ir/96e` exact), live-verified end-to-end on a contiguous buffer at true `off_e = 11` (`off_b = 88 === 24 mod 64`, `mode = 0`, zero manual `t`-axis sign synthesis) across all 5 stages (`r8x8_bot_pb -> idft6_off3 -> fold_off3 -> io2 -> io1 -> inv12_s8/ns8`). (2) `r8x8_v107_18x_bot_ls64.s` (`26,424 B`) cuts `4` pointer adds per tile via 17-add DP register-cached `x17/x19/x30` + `u64` (`13713/16 = 857.0625`, `13985/16 = 874.0625`, `14033/16 = 877.0625`, `14225/16..14545/16 Ir/64e`, `-4.0625 Ir/64e` vs W48). (3) `r8_v107_18x_12bf_ls64.s` (`31,497 B`, 16 symbols) folds `add x20,x21,#64` into `r8_12bf` (`-0.5 Ir/256e`) and upgrades to `u128`/`m128`/`m64_4g`/`m32_4g`/`nv8_8g` (`56081/32 = 1752.53125`..`14609/8 = 1826.125 Ir/256e`). (4) `idft6_v107_ls64.s` (`64,928 B`, 4 syms incl. 64B-aligned split `off3_u64`) upgrades `s4` to `u64` (`23875/32 = 746.09375`, `25027/32 = 782.09375`) and `s1..s5` to `u32` (`7363/32..12483/32`, `pro = 53`); `inv12_v107_ls64.s` (`20,676 B`, 4 syms `+/-/s8/ns8`) upgrades to `u64` (`14033/16 = 877.0625`, `pro = 38`); `dft12_v107_ls64.s` (`12,817 B`) caches `x27 = sp+#448` (`-2 Ir/96e`) + `u64` (`10225/16 = 639.0625`); `dft6_fold36_v107_ls64.s` upgrades `dft6_3in` to `u32` (`19139/32 = 598.09375`), `fold_sub2` to `u16` (`233/8 = 29.125`), and sliding-window 64B-aligned `fold_sub2_off3` (`281/8 = 35.125`, `pro = 19`) / `fold_mask_surv_off3` (`233/2 = 116.5/32e`, `pro = 24`). (5) `fp381_eval11_v107_ls64.s` (`54,011 B`) cuts `-27/-11 Ir` via L31 `[sp]` swap removal (`-8`), L32 `C+D` reorder (`-16`) + `+512` bake (`-2`), L44 reuse (`-2`), and cold `L49_tbl` (`10,770/11,850 Ir`, exact Farkas LP `171/342`, `1,109` pruned leaves, `0` uncertified); `crt10_tab5_v107_ls64.s` (`22,054 B`) upgrades to `u8` (`4805/8 = 600.625 Ir/4e`, `emit2_extra = 26`); `aux_v107_tracka_ls64.s` (`35,423 B`) upgrades `chain_hash` `u64` (`449/8 = 56.125`, `walk=4`), `radix16` `u64` (`145/4 = 36.25`), `part31` `u128` (`385/8 = 48.125`), and `tbld_modp6` `u64` (`421/32 = 13.15625`). (6) **W48/W50 `s_bo2(k1)` Linear Propagation & Exact `conj_1v` Boundary Sign Fixup:** `s_bo2(k1)` propagates linearly through `dft6 -> bp1 -> bp2a -> bp2b -> pw_mont` (`s_bo2^2 = +1`, live-verified in Corner Seam E); on conjugated vertices (`conj_1v`), the `2^-29`-fraction boundary sign fixup on `k1 in {0, 2^29}` and `k48 in {0, 2^47}` is explicitly billed in `ledger.py` at `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.91e-12` relative) (zero score shift).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.827545`), `eta=0.996` (`86.827062`), `eta=0.9975` (`86.826339`), `eta=1.000` (`86.825136`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.425671`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367197`; `0.000` primary impact).

## 5. Track W50 (`bls-v107-w50`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W50 Cuts (`-3.072 mbit` vs W48, `-6.822 mbit` vs W45, 0 extra RAM, 0 underbill):** Seam B plain `r8x8_bot` on `ip1` + 64B-aligned split `idft6_off3` (`+3 Ir/slice`) / sliding-window `fold_off3` (`+0 Ir`) + `inv12_{s8,ns8}` (net `-1.496 mbit`), `R8x8_bot` `u64` + 17-add DP ptrs (`13713/16..14545/16`, `-4.0625 Ir/64e`), `R8_12BF` `u128`/`m128`/`m64_4g`/`m32_4g`/`nv8_8g` (`56081/32..14609/8`, `pro=46/48`), `idft6_v107` `u64` `s4` (`23875/32`, `25027/32`) + `u32` `s1..s5` (`7363/32..12483/32`) + `off3_u64`, `inv12_v107` `u64` (`14033/16`, `+/-/s8/ns8`), `fwd12_v107` `x27`+`u64` (`10225/16`), `dft6_3in` `u32` (`19139/32`), `fold_sub2_off3` `u16` (`281/8`), `eval11_v107` (`10,770/11,850`), `crt10_tab5_v107` `u8` (`4805/8`, `emit2=26`), `aux_v107` (`ch=449/8`, `r16=145/4`, `p31=385/8`, `modp6=421/32`).
- **W50 Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=146`, `U=30`, `id6_nb=10/10`, `min_margin = 0.4546q >= 0.40q` (proving BOTH `sigma=+1` and `sigma=-1` `off3` fold intervals).

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.149%` | `137601958404628587312954700738` |
| `fwd_ntt` | `30.876%` | `84718296435588659383029241912` |
| `fwd_leaf` | `15.247%` | `41836584632468391831292251494` |
| `crt10_tab5` | `2.308%` | `6332501311158531250726680148` |
| `shard_route` | `0.252%` | `692781181593928921146728020` |
| `bpc_route` | `0.694%` | `1904790394713376364583931085` |
| `chain_hash` | `0.251%` | `689757597204792655491607329` |
| `preproc` | `0.191%` | `525070361097618440864338405` |
| `prologues` | `0.031%` | `84452666914453608038504448` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.827062` | `+0.723` |
| `v81_eta100_ideal` | `86.825136` | `-1.203` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+540.858` |
| `v81_zero_hsc_uncond` | `88.425671` | `+1599.332` |
| `abl_no_w50_all_v107_w48_ref` | `86.829411` | `+3.072` |
| `abl_no_w50_seam_b_ip1_pos` | `86.828638` | `+2.299` |
| `abl_no_w48_all_v106_w45_ref` | `86.833183` | `+6.844` |
| `abl_no_w48_idft6_edge_u8` | `86.826113` | `-0.226` |
| `abl_no_w45_all_v105_w43_ref` | `86.839499` | `+13.160` |
| `abl_no_w45_leaf_eval11_cyclo` | `86.828902` | `+2.563` |
| `abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref` | `86.851986` | `+25.647` |
| `abl_no_w42_hybrid_r4_w40_r8` | `86.883638` | `+57.299` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v107_tracka_ls64.s` | `35423` | `armv8.7-a+ls64` | `f8c37190fb2c3b21...` |
| `cmq10_v107_ls64.s` | `15692` | `armv8.7-a+ls64` | `d5da9e0957122898...` |
| `crt10_tab5_v107_ls64.s` | `22054` | `armv8.7-a+ls64` | `811401fc9cefd4d8...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v107_ls64.s` | `12817` | `armv8.7-a+ls64` | `e6fe9f85e89feac0...` |
| `dft6_fold36_v107_ls64.s` | `30728` | `armv8.7-a+ls64` | `6e4a0883ef382d84...` |
| `fp381_eval11_v107_ls64.s` | `54011` | `armv8.7-a+ls64` | `03e6d2b1627f829b...` |
| `fp381_v107_red_kum_ls64.s` | `35714` | `armv8.7-a+ls64` | `4f62ee8b7bbc2b58...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v107_ls64.s` | `64928` | `armv8.7-a+ls64` | `3a79c4a94e2918cc...` |
| `inv12_v107_ls64.s` | `20676` | `armv8.7-a+ls64` | `305ab208684cc9ce...` |
| `ntt_v107_pw_mont_12bf_ls64.s` | `3466` | `armv8.7-a+ls64` | `5ad68b58a84df128...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v107_18x_12bf_ls64.s` | `31497` | `armv8.7-a+ls64` | `19ac366b7731a50f...` |
| `r8_v107_18x_untw_12bf_ls64.s` | `17237` | `armv8.7-a+ls64` | `f8a83208a130482a...` |
| `r8x8_v107_18x_bot_ls64.s` | `26424` | `armv8.7-a+ls64` | `664b449b84b55405...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
