# BLS12-381 `bls-v108-w52` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.824292`** units (`86824292/1000000`, `CLAIM_RESERVE_NUM = 0`, `-2.047 mbit` vs direct parent W50 `86.826339`, `-5.119 mbit` vs W48 `86.829411`, `total_bytes=920801`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.486528 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999320169`, `p_gate_lb >= 0.390265315`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e86d7ddd685e90dd307b101021a8b0`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`)

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v108_tracka_asm` (`897/16 = 56.0625 Ir/4e`, `u128`, 64-bit node-pointer linked list, 2-unrolled ping-pong walk `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (W52 `eval11_v108` Single-Scratch `x17` `mul6x6` + Exact Farkas `163/326` + `crt10_v108` Live `x16`/`u16` + `aux_v108` + `NTT v108` + Preserved W50 Seam B).** (1) **`fp381_eval11_v108_ls64.s` (`54,407 B`, `-107 Ir` -> `10,663 / 11,743 Ir`, `-1.596 mbit`):** Replacing the dual-scratch `e11_mul6x6` with a single-scratch `x17` NZCV-safe 6x6 schoolbook (`143` insns) preserves `x16,x19,x26,x27,x30` live across every multiplication, eliminating all 22 `stp` + 22 `ldp` limb-6 spills/reloads (`-44 Ir`), keeping `A_ptr`/`B_ptr` walking live across all 4 signed + 4 `u12` Karatsuba blocks (`-32 Ir`), eliminating `[sp,#432]` spills in `l20_3m`, fusing `c1b` `m0_a+m0_b`, adding `st64b x10,[x20]` in `e11_signed_combine` (`-8 Ir`), and using `st64b x8,[x17]` + initial `ld64b x8,[x16]` in `L32` (`-9 Ir`) for exact `base7 = 10,337` and `base12 = 11,417`. Negating signed point 0 (`sf = 0001`: `s0 - s1` on form 14) and deploying per-form OOL `Lpos` stubs on forms `{12..18, 22, 23}` (`op1`: `-1:8, 0:2, +1:10`; `op2`: `-2:16, -1:9, 0:2, +1:10`) with standard inline on `{19, 20}` and `neg2` on `{21}` lowers the exact integer Farkas LP global maximum from `171/342` to **`163/326`** (`-16 Ir`, 0 uncertified leaves, attained by witness `v163`). (2) **`crt10_tab5_v108_ls64.s` (`22,470 B`, `-3.000 Ir/4e` -> `4781/8 = 597.625 Ir/4e`, `-0.165 mbit`):** Keeps `idx_lo` live in `x16` and caches `x3 = extr(idx_hi,idx_lo,#28)` at `[sp,#120]`, upgrading to `L_u16` by placing `crt_wrap u4..u11` mid-loop (refuting W50 Kill Cert `w50_crt10_tab5_u16_tbnz_32kib_limit`; all `tbnz` `< 22 KiB`, all 16 `ubfx x25,...,#31,#5` + `cmp x25,#31` lock sites preserved). (3) **`aux_v108_tracka_ls64.s` (`40,488 B`, 21 syms):** `_coalesce_req16_dedup_v108_ls64_asm` uses `ld64b` ping-pong (`x8..x15 <-> x20..x27`) `u64` (`177/32 = 5.53125 Ir/e`, down from `10`, `-0.170 mbit`, retaining V80 `_coalesce_req16_dedup_asm` at `10 Ir/e`); `_fp381_fp12_conj_v108_ls64_asm` walks `x16` directly (`56 Ir`, `-1 Ir`, `-0.038 mbit`); `_tbld_modp6_fill_v108_ls64_asm` uses OOL `Lmp_aeq` + `23/64` minimax threshold + `u128` (`823/64 = 12.859375 Ir/row`, `-0.020 mbit`); `_hash_p64_k18_asm` uses a 2nd `ld64b` (`166 Ir`, `-2 Ir`); plus `u128`/`u256`/`u64`/`u32` upgrades on `part_comb_req16` (`289/8`), `radix16` (`289/8`), `chain_hash` (`897/16`, `walk=4`), `part31` (`769/16`), `ch_zero64` (`257/16`), `resp1152` (`1209/16`), `tbld_cmq10` (`1153/32`), `tbld_tab3` (`149/2`). (4) **NTT `v108` & Preserved W50 Seam B:** `r8_v108_18x_12bf_ls64.s` (`38,615 B`, 16 syms) adds maskless `m256`/`u256` and `sp`-sliding `tw_copy4_sp`/`tw_copy8_sp` on `nobar` `m64`/`m32`/`nv8` (`112143/64 = 1752.234375`..`14609/8 = 1826.125 Ir/256e`, `pro = 50/51`, refuting `w50_r8_12bf_m32_8g_cond_branch_1mib_limit` on `nobar`); `r8x8_v108_18x_bot_ls64.s` (`27425/32..29089/32`), `inv12_v108_ls64.s` (`28065/32`), `dft12_v108_ls64.s` (`20449/32`), `r8_v108_18x_untw_12bf_ls64.s` (`41219/64`, `49539/32`, `51587/32`), and `idft6_v108_ls64.s` (`47747/64`, `50051/64`, compacted to `40,213 B` via parameterized GAS macros) upgrade to `u128`; `ntt_v108_pw_mont_12bf_ls64.s` upgrades to `u256` (`21249/32`); `dft6_fold36_v108_ls64.s` upgrades `dft6_3in` (`38275/64`), `fold_sub2_off3` (`1121/32`), and `fold_mask_surv_off3` (`233/2`) to `u64`. W50 Seam B 64B-aligned `S_R8_12BF` propagation at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is preserved and live-verified end-to-end on contiguous buffers at BOTH `off_e = 11` (`88 B`) AND `off_e = 19` (`152 B`) with `mode = 0` and zero manual sign synthesis; `conj_1v` boundary sign fixup is billed programmatically at `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.92e-12` relative).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.825499`), `eta=0.996` (`86.825016`), `eta=0.9975` (`86.824292`), `eta=1.000` (`86.823089`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.423690`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367197`; `0.000` primary impact).

## 5. Track W52 (`bls-v108-w52`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W52 Cuts (`-2.047 mbit` vs W50, `-5.119 mbit` vs W48, 0 extra RAM, 0 underbill):** `eval11_v108` (`-107 Ir` -> `10,663/11,743`, Farkas `163/326`, `-1.596 mbit`), `crt10_tab5_v108` live `x16`+`u16` (`4781/8`, `-0.165 mbit`), `coalesce_req16_dedup_v108` ls64 ping-pong (`177/32`, `-0.170 mbit`), `fp12_conj_v108` (`56`, `-0.038 mbit`), `tbld_modp6_v108` (`823/64`, `-0.020 mbit`), `hash_p64_k18` (`166`, `-0.012 mbit`), `NTT v108` (`u128`/`u256`/`u64` + `r8_12bf` `tw_copy_sp` & `m256`/`u256`).
- **Hybrid Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=146`, `U=30`, `id6_nb=10/10`, `min_margin = 0.4546q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.213%` | `137582249834969127551474762562` |
| `fwd_ntt` | `30.915%` | `84705008454835724243122700406` |
| `fwd_leaf` | `15.152%` | `41515389408219861306095771827` |
| `crt10_tab5` | `2.300%` | `6301041979453334655815183496` |
| `shard_route` | `0.253%` | `692443239554127004599827177` |
| `bpc_route` | `0.695%` | `1904790394713376364583931085` |
| `chain_hash` | `0.251%` | `689081713125188822397805643` |
| `preproc` | `0.189%` | `518331260802179806113511104` |
| `prologues` | `0.032%` | `88848341393318649484228575` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.825016` | `+0.724` |
| `v81_eta100_ideal` | `86.823089` | `-1.203` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+542.905` |
| `v81_zero_hsc_uncond` | `88.423690` | `+1599.398` |
| `abl_no_w52_all_v108_w50_ref` | `86.826339` | `+2.047` |
| `abl_no_w52_eval11_v108` | `86.825888` | `+1.596` |
| `abl_no_w52_crt10_aux_v108` | `86.824581` | `+0.289` |
| `abl_no_w50_all_v107_w48_ref` | `86.829411` | `+5.119` |
| `abl_no_w50_seam_b_ip1_pos` | `86.826594` | `+2.302` |
| `abl_no_w48_all_v106_w45_ref` | `86.833079` | `+8.787` |
| `abl_no_w45_all_v105_w43_ref` | `86.839395` | `+15.103` |
| `abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref` | `86.851853` | `+27.561` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v108_tracka_ls64.s` | `40488` | `armv8.7-a+ls64` | `06191809d9c370d6...` |
| `cmq10_v108_ls64.s` | `15692` | `armv8.7-a+ls64` | `c688793a2ac981f9...` |
| `crt10_tab5_v108_ls64.s` | `22470` | `armv8.7-a+ls64` | `63633db9670548ef...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v108_ls64.s` | `12861` | `armv8.7-a+ls64` | `db94f7711b8c8a23...` |
| `dft6_fold36_v108_ls64.s` | `31019` | `armv8.7-a+ls64` | `94a448953365ffb9...` |
| `fp381_eval11_v108_ls64.s` | `54407` | `armv8.7-a+ls64` | `286a0683ed9a0db0...` |
| `fp381_v108_red_kum_ls64.s` | `35714` | `armv8.7-a+ls64` | `b7bb720a96218da1...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v108_ls64.s` | `40213` | `armv8.7-a+ls64` | `f560ba36dd7a1c19...` |
| `inv12_v108_ls64.s` | `20885` | `armv8.7-a+ls64` | `98ca24bcfeefc82c...` |
| `ntt_v108_pw_mont_12bf_ls64.s` | `3503` | `armv8.7-a+ls64` | `0348c804e0e70b97...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v108_18x_12bf_ls64.s` | `38615` | `armv8.7-a+ls64` | `3fe51deb9c2ccded...` |
| `r8_v108_18x_untw_12bf_ls64.s` | `18123` | `armv8.7-a+ls64` | `280f467f93719065...` |
| `r8x8_v108_18x_bot_ls64.s` | `26850` | `armv8.7-a+ls64` | `ec7702d75d6fe072...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
