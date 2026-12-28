# BLS12-381 `bls-v109-w54` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.822120`** units (`86822120/1000000`, `CLAIM_RESERVE_NUM = 0`, `-2.172 mbit` vs direct parent W52 `86.824292`, `-4.219 mbit` vs W50 `86.826339`, `total_bytes=951861`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.484394 units`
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

**Theorem 3 (W54 `eval11_v109` + Root 4-Sign 1-Conjugation Theorem + `crt10_v109` `cmp-lsl28`/hoisted `L_u16` + `cyclo_sqr_red8_v109` + Carried W52/W50 Seam B).** (1) **`fp381_eval11_v109_ls64.s` (`55,670 B`, `-84 Ir` -> `10,579 / 11,664 Ir`, `-1.255 mbit`):** Separates `_fp381_fp12_eval11_red7x50_v109_ls64_asm` (`base7 = 10,253`, `max = 10,579`) and `_fp381_fp12_eval11_red12_v109_ls64_asm` (`base12 = 11,338`, `max = 11,664`) via parameterized `e11_core_body` + shared `e11_s_cbf_head`/`e11_l41_head` macros (`>= 9.8 KB` Retro #23 headroom under `64 KiB`). Unifies `e11_eval_l23` (keeping `re/im` sums in registers), fuses `s1`/`s3` Karatsuba combines directly into the 12-limb butterflies, fuses `u3` into the `im` butterfly and reorders `u1,u2,u3,u0` so `u0.im` feeds `e11_l36` live in registers, removes dead `asr`, compacts stack frame to `sp+3072`, and fuses `e11_l41_r7_fused` directly into `e11_l44_re_sw_inreg` (zero `r0.re` reload), preserving exact Farkas `163/326` (`sf = 0001`). (2) **`aux_v109_tracka_ls64.s` (`44,065 B`, 23 syms, `-0.344 mbit`):** **Root 4-Sign 1-Conjugation Theorem (Zero-Shim Lazy-Safe):** For any 4 signed cyclotomic factors `p_0, p_1, p_2, p_3 in G_T` with arbitrary sign mask `m in {0..15}` (`k` negative bits), `prod_i p_i^{s_i}` requires **at most 1** lazy-safe `Fp12` conjugation (`_fp381_fp12_conj_lazy_v109_ls64_asm`, `84 Ir` worst-case over ALL `v in [0, lz_hi]` with outputs strictly in `[0, p + p_lo] < lz_hi` via `p - v` when `v[5] < p[5]` and `2*p - v` when `v[5] >= p[5]`, zero borrow/underflow) instead of `4` (`224 Ir`). `_fp381_root4_conj1_plan_v109_asm` reads the 4 separate 64-bit sign slots directly from `_v65_leaf_exp_recode_asm`'s output (`15 Ir` constant on all `16/16` masks), and `_fp381_root4_conj1_dispatch_v109_asm` executes the real ARM64 4-stage caller dispatch (`34 Ir` worst-case overhead, tail-branching to `Lclz_body` on the single triggered stage), for `84 + 49 = 133 Ir` vs `224 Ir/root` (`-91 Ir`, zero hardcoded constants, zero-shim `eval11 -> dispatch(+conj_lazy) -> eval11` live-verified across all `16/16` masks including forced `v in (p, lz_hi]` on stages `2, 4, 8`). (3) **`crt10_tab5_v109_ls64.s` (`33,645 B`, `-5.9375 Ir/4e` -> `9467/16 = 591.6875 Ir/4e`, `-0.328 mbit`):** Replaces `ubfx x25,r,#31,#5` + `cmp x25,#31` + `b.ne` with `orr x23,xzr,#0xf800000000000000` (6 sites) + `cmp x23,r,lsl #28` + `b.hi` (24 sites, `-3.0 Ir/4e`, bit-exact 5-bit top-of-guard predicate locked by `evidence.py`), and hoists the `2^28`-boundary check out of `L_u16` (`add x4,x16,#128; eor x4,x4,x16; tbnz x4,#28,L_u16_wrap`) so steady-state `crt_step8_fast` runs wrap-free (`-2.9375 Ir/4e`) while `L_u16_wrap` + `L_t1` handle exact `2^28`/`2^64` wraps. (4) **`fp381_v109_red_kum_ls64.s` (`43,616 B`, `-46 Ir` -> `4,723 Ir`, `-0.246 mbit`):** Separates `_fp381_cyclo_sqr_red8_v109_ls64_asm`, fusing Fp pre-adds (`cs_l26_one_sum`), Karatsuba combines, and Block 2 `xi`-twist directly into register-input `cs_r8_reg_sub`/`cs_r8_reg_add` (`4,769 -> 4,723 Ir`), while retaining `_fp381_cyclo_sqr_red12_v108_ls64_asm` (`5,800 Ir`) and Kummer WSD6 kernels. (5) **Carried Byte-Identical NTT & V80 Files (Retro #25) + W50 Seam B:** All 9 W52 NTT/cmq10 `_ls64.s` files and all 4 `_v80.s` files are carried byte-identical from `bls-v108-w52`. Seam B 64B-aligned `S_R8_12BF` propagation at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified end-to-end on contiguous buffers at BOTH `off_e = 11` (`88 B`) AND `off_e = 19` (`152 B`) with `mode = 0` and zero manual sign synthesis; `conj_1v` boundary sign fixup is billed programmatically at `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.93e-12` relative). W52 MINOR-1 is closed (`0` dead top-level helpers across all 5 audit modules).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.823327`), `eta=0.996` (`86.822844`), `eta=0.9975` (`86.822120`), `eta=1.000` (`86.820915`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.421538`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367197`; `0.000` primary impact).

## 5. Track W54 (`bls-v109-w54`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W54 Cuts (`-2.172 mbit` vs W52, `-4.219 mbit` vs W50, 0 extra RAM, 0 underbill):** `eval11_v109` (`-84 Ir` -> `10,579/11,664`, `-1.255 mbit`), `aux_v109` Root 4-Sign 1-Conjugation + lazy-safe `conj_lazy_v109` + live-emulated dispatch (`133` vs `224 Ir/root`, `-0.344 mbit`), `crt10_tab5_v109` `cmp-lsl28` + hoisted `L_u16` (`9467/16 = 591.6875 Ir/4e`, `-0.328 mbit`), `cyclo_sqr_red8_v109` (`-46 Ir` -> `4,723 Ir`, `-0.246 mbit`).
- **Hybrid Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=146`, `U=30`, `id6_nb=10/10`, `min_margin = 0.4546q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.289%` | `137582249834969127551474762562` |
| `fwd_ntt` | `30.961%` | `84705008454835724243122700406` |
| `fwd_leaf` | `15.047%` | `41167092792315167002842265156` |
| `crt10_tab5` | `2.280%` | `6238778718786799728386179707` |
| `shard_route` | `0.253%` | `692443239554127004599827177` |
| `bpc_route` | `0.696%` | `1904790394713376364583931085` |
| `chain_hash` | `0.252%` | `689081713125188822397805643` |
| `preproc` | `0.189%` | `516623599986506836862931801` |
| `prologues` | `0.032%` | `88848341393318649484228575` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.822844` | `+0.724` |
| `v81_eta100_ideal` | `86.820915` | `-1.205` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+545.077` |
| `v81_zero_hsc_uncond` | `88.421538` | `+1599.418` |
| `abl_no_w54_all_v109_w52_ref` | `86.824292` | `+2.172` |
| `abl_no_w54_eval11_v109` | `86.823375` | `+1.255` |
| `abl_no_w54_root_conj1_v109` | `86.822464` | `+0.344` |
| `abl_no_w54_crt10_v109` | `86.822448` | `+0.328` |
| `abl_no_w54_cyclo_v109` | `86.822365` | `+0.245` |
| `abl_no_w52_all_v108_w50_ref` | `86.826339` | `+4.219` |
| `abl_no_w50_all_v107_w48_ref` | `86.829411` | `+7.291` |
| `abl_no_w50_seam_b_ip1_pos` | `86.824426` | `+2.306` |
| `abl_no_w48_all_v106_w45_ref` | `86.833499` | `+11.379` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v109_tracka_ls64.s` | `44065` | `armv8.7-a+ls64` | `c34d19c6d7fa19c3...` |
| `cmq10_v108_ls64.s` | `15692` | `armv8.7-a+ls64` | `c688793a2ac981f9...` |
| `crt10_tab5_v109_ls64.s` | `33645` | `armv8.7-a+ls64` | `43d65d644a80256f...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v108_ls64.s` | `12861` | `armv8.7-a+ls64` | `db94f7711b8c8a23...` |
| `dft6_fold36_v108_ls64.s` | `31019` | `armv8.7-a+ls64` | `94a448953365ffb9...` |
| `fp381_eval11_v109_ls64.s` | `55670` | `armv8.7-a+ls64` | `0f0ca4738a4ae9d5...` |
| `fp381_v109_red_kum_ls64.s` | `43616` | `armv8.7-a+ls64` | `de0d3a54bbd36f24...` |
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
