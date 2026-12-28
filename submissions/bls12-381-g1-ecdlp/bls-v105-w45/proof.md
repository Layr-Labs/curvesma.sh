# BLS12-381 `bls-v105-w45` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.833161`** units (`86833161/1000000`, `CLAIM_RESERVE_NUM = 0`, `-6.315 mbit` vs direct parent W43 `86.839476`, `-19.508 mbit` vs W42 `86.852669`, `total_bytes=803194`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R4x4x4 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.552367 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999320169`, `p_gate_lb >= 0.390265315`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e86d7ddd685e90dd307b101021a8b0`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`)

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v94_tracka_asm` (`61.0 Ir/4e`, `pro = 40`, `walk = 5`): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (W45 Zero-`r8_ex` `bo2`/`io1` Sign Absorption, `NEW12BF` Untwisted/Pointwise Family, Upgraded `R4x4x4`/`idft6`/`fwd12`/`inv12` & `eval11_v105`).** (1) Eliminating `r8_12bf_exit` (`+32 Ir/64e`) on BOTH `bo2` and `io1`: `inv12_v105_ls64.s` adds `_ntt60_v105_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u16_ls64_asm` (`887.125 Ir/96e`, 0 extra insns) absorbing `-X` rows from `io1` via `-8q` on `k3=1,2` and swapped `c4` negation while maintaining unsigned output strictly inside `[+5.1560q, 26.8687q] subset [+2q, 2H-2q]`; on `bo2`, `-1` rows pass through linear `dft6` into `bp1_t` (`r8_12bf_neg1`) and `bp1_u` (`NEW12BF_untw` -> `r8_12bf_nr8bf` `#0x0F0F` + `NEW12BF_B5_neg`, honestly billed at `1/2` row share). (2) `r8_v105_18x_untw_12bf_ls64.s` (`16,391 B`) replaces 3-fused untwisted/bar5/bar7 with `NEW12BF_untw` (`644.375 Ir/128e`, `-16 Ir/128e`), `NEW12BF_B4` (`1548.75 Ir/256e`), `NEW12BF_B5` (`1612.75 Ir/256e`), and `_neg` counterparts (`1584.75/1648.75`), outputting `S_R8_12BF` natively with ZERO `bar7` across all 10 primes. (3) `ntt_v105_pw_mont_12bf_ls64.s` (`3,456 B`) upgrades `pw_mont_tr8` to a 34-insn `NEW12BF` 8-pt DFT (`665.25 Ir/64e`, `-7.75 Ir/64e`, refuting W40 Kill Cert #17). (4) `r4x4x4_v105_18x_bot_ls64.s` (`26,749 B`, `u16` + `bar_pos` eliminating `neg x30` + `x30` counter on `ppp`, `863.125..927.25 Ir/64e`), `r8_v105_18x_12bf_ls64.s` (`21,454 B`, `u64`/`m32`/`nv8` `tbnz`), `idft6_v105_ls64.s` (`26,598 B`, offset-from-`x19` + `x30=tw_ptr` + `u8`, `728.75/764.75 Ir/96e`, all 5 edge modes bit-exact), `dft12_v105_ls64.s` (`641.25 Ir/96e`), `dft6_fold36_v105_ls64.s` (`598.75 Ir/144e`). (5) `fp381_eval11_v105_ls64.s` (`51,855 B`) eliminates redundant sign checks on non-negative forms 0/1, simplifies form 21, merges `L32` shifts into `extr` in `L36/L39/L41`, and eliminates loop overhead (`10,819/11,881 Ir`, `-116/-110 Ir`), backed by a freshly re-proved exact integer Farkas LP certificate (`exact_global_1op_max = 171`, `exact_global_2op_max = 342`, `1,109` pruned leaves, `0` uncertified, live witnessed by `v_174`). `fp381_v105_red_kum_ls64.s` cuts `cyclo_sqr` to `4,773/5,800 Ir` (`-16 Ir`). `cmq10_v105_ls64.s` (`15,692 B`, `-23.2 KB` via GAS `.macro`) preserves `2,250 Ir` and the canonical `m5 = 7.998378*p` vector.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.834367`), `eta=0.996` (`86.833884`), `eta=0.9975` (`86.833161`), `eta=1.000` (`86.831958`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.432915`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367197`; `0.000` primary impact).

## 5. Track W45 (`bls-v105-w45`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W45 Cuts (`-6.315 mbit` vs W43, `-19.508 mbit` vs W42, 0 extra RAM, 0 underbill):** zero-`r8_ex` `bo2`/`io1` absorption (`inv12_r4fuse_neg` + `nr8bf` + `NEW12BF_B5_neg`), `eval11_v105` (`10,819/11,881`) & `cyclo_sqr_v105` (`4,773/5,800`), `NEW12BF_pw_mont` (`2661/4 = 665.25/64e`, refutes W40 #17), `NEW12BF_untw` (`5155/8 = 644.375/128e`) + `NEW12BF_B4/B5` (`6195/4`, `6451/4`, zero `bar7`), `R4x4x4_bot` `u16` `bar_pos` (`6905/8`, `3581/4`, `3709/4`), `R8_12BF` `u64`/`nv8` (`56099/32`, `58275/32`, `3523/2`, `3659/2`), `idft6_u8` (`2915/4`, `3059/4`), `fwd12_u8` (`2565/4`), `dft6_3in_u4` (`2395/4`), `inv12_u16` (`7097/8`).
- **W45 Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=143`, `U=30`, `id6_nb=10/10`, `min_margin = 0.4658q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.187%` | `138359416815359394692847607173` |
| `fwd_ntt` | `30.829%` | `84990219394783206185848434956` |
| `fwd_leaf` | `15.240%` | `42014406705461739167942062082` |
| `crt10_tab5` | `2.300%` | `6342113884735119099171859680` |
| `shard_route` | `0.252%` | `694808833832740420428133078` |
| `bpc_route` | `0.691%` | `1904790393296848035629325966` |
| `chain_hash` | `0.276%` | `761690523920997786639510141` |
| `preproc` | `0.195%` | `536855807579357307640273296` |
| `prologues` | `0.030%` | `82379306223045116881937009` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.833884` | `+0.723` |
| `v81_eta100_ideal` | `86.831958` | `-1.203` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+534.036` |
| `v81_zero_hsc_uncond` | `88.432915` | `+1599.754` |
| `abl_no_w45_all_v105_w43_ref` | `86.839476` | `+6.315` |
| `abl_no_w45_leaf_eval11_cyclo` | `86.834965` | `+1.804` |
| `abl_no_w45_pw_mont_new12bf` | `86.833715` | `+0.554` |
| `abl_no_w45_idft6_u8` | `86.833568` | `+0.407` |
| `abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref` | `86.852580` | `+19.419` |
| `abl_no_w42_hybrid_r4_w40_r8` | `86.884190` | `+51.029` |
| `abl_no_w36_sign_absorbed_9f` | `86.913713` | `+80.552` |
| `abl_no_w35_fused_shoup_bf` | `87.021972` | `+188.811` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v98_tracka_ls64.s` | `36188` | `armv8.7-a+ls64` | `211208e26a791a7c...` |
| `cmq10_v105_ls64.s` | `15692` | `armv8.7-a+ls64` | `9c5fba090df7a7c4...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v105_ls64.s` | `12685` | `armv8.7-a+ls64` | `22e10eea81ef7763...` |
| `dft6_fold36_v105_ls64.s` | `29293` | `armv8.7-a+ls64` | `2214a1e67a03e8cf...` |
| `fp381_eval11_v105_ls64.s` | `51855` | `armv8.7-a+ls64` | `4c363096c22a5061...` |
| `fp381_v105_red_kum_ls64.s` | `35683` | `armv8.7-a+ls64` | `59bf991405e35c67...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v105_ls64.s` | `26598` | `armv8.7-a+ls64` | `a59cde288d8f2615...` |
| `inv12_v105_ls64.s` | `11021` | `armv8.7-a+ls64` | `25d5f91e2a1723e2...` |
| `ntt_v105_pw_mont_12bf_ls64.s` | `3456` | `armv8.7-a+ls64` | `912d61a8460ac0f1...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r4x4x4_v105_18x_bot_ls64.s` | `26749` | `armv8.7-a+ls64` | `5f5a2298ee5a9eec...` |
| `r8_v105_18x_12bf_ls64.s` | `21454` | `armv8.7-a+ls64` | `849ffe614a222084...` |
| `r8_v105_18x_untw_12bf_ls64.s` | `16391` | `armv8.7-a+ls64` | `4a5e57e42658397b...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
