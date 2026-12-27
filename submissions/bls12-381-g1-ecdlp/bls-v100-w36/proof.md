# BLS12-381 `bls-v100-w36` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.889487`** units (`86889487/1000000`, `CLAIM_RESERVE_NUM = 0`, `-31.451 mbit` vs direct live `#1` base `bls-v99-w35` `86.920938`, `total_bytes=1003152`)
- **RAM & Preproc:** `P = 2^31` on `H(2; 65536, 32768)`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B` `3-alpha`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8 tile scratch + F26O `8`-pair `tw_refresh_1p` guarded), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.560951 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999320169`, `p_gate_lb >= 0.390265315`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e86d7ddd685e90dd307b101021a8b0`, `ir_gate = 16`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`, live-verified identical across `eta in {0/1, 399/400, 1/1}`)

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed in `fp_cap_loss_ub`; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **128-bit 2-Universal Chain-Hash:** `_chain_hash_probe_insert_v94_tracka_asm` (`u8`, steady-state `61.0 Ir/4e` + billed `pro = 40`, 5-op `walk = 5`, `19/19` match recovery) satisfies `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B` (`3-alpha`), `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB` (`4096 MiB`).

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2 with Zero-Half-p Widening).** Under run-wide DC shift `c_0 in [0, p)` (`unique_shifts == 1`, `max_d_ulp <= 18`), Zero-Half-p Fused-`T_7` keeps `|xc| < (BLS_P + 2^336)/2`, giving `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2 without independence). For `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, and `TV <= 2^-156`, `1 - P_LSH_SURV - 2^-156 > E[(X_1-X_2)^2] / (4 * W * G_eff)` holds in exact integers at `c = [238,226,222,220,187,180,177,166,165,163]` (`P_LSH_SURV = 529/530`).

**Theorem 2 (Simple Tabulation 4th Moment).** For `h(x) = XOR_j T_j[x_j]` and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2` (3-wise independence zeroes `3+1`/`2+1+1` terms; `2+2` gives `<= 3*mu^2`; 4-distinct paired coordinates give `<= (3^c - 3)*mu^2`).

**Theorem 3 (Sign-Absorbed Maximum Shoup-Butterfly Fusion & Exact-Symmetry `bar_neg`).** Fusing `BF8 (+u0, v0p*W1) -> (+y0, -y4)` and `BF9 (-u1, v1p*jW1) -> (+y2, -y6)` reaches `9/11` fused Shoup muls in F26O `r8_ct` (the remaining 2 unfused muls share butterflies with another Shoup mul). In top-down radix-8 CT, Stage `s-1` chunk `k in 0..7` becomes Stage `s` group `gi` with `gi & 7 == k`, so group `gi` has all 8 inputs negated iff `(gi & 5) == 4` (`gi % 8 in {4, 6}`, tested via 2-insn `tbz reg, #2; tbz reg, #0`). For `neg` groups, negating `W1, jW1` in `tw[gi]`, keeping `-c1, -c2`, using `bar_neg(-x)` (`neg x17, x17; smulh; madd -> [-q, 0]`) on `r8_ct_bar`, and flipping Shoup polarity masks `m_neg = (1-m0, 1-m1, 1-m2, 1-m3, m4, m5, 1-m6, 1-m7)` produces bit-exact interval symmetry (`min_margin = 0.4550q`) and emits the exact same `S_OUT = (+1,+1,+1,+1,-1,+1,-1,+1)` with zero sign accumulation across stages. Stage exits (`bp2b`, `r8_ct_nobar_exit`, `r8_ct_bar_exit`) absorb `S_OUT` and output `100% +1` into `pw_mont`, `dft6`, `idft6`, and `inv12`.

## 4. `H-SC(399/400 = 0.9975)` 88-Curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- **Strict Separation:** `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, and `K_gate` are invariant across `eta in {0/1, 399/400, 1/1}`.
- **88-curve Pool (`64` base prefix `13,304,268` + `24` disjoint `bls-v96-w23-x17r8-eta09975` curves `12,582,912`, compact `0`/`1`, `88/88` prime/divisor/margin verified):** `WLS ALL(88)` `0.999821 +/- 0.000222` (`+10.44s`), `WLS HAZARD(74)` `0.999833 +/- 0.000275` (`+8.50s`), `IVW d>=5412(65)` `0.998904 +/- 0.000228` (`+6.15s`), `IVW d>=10500(49)` `0.999109 +/- 0.000256` (`+6.29s`), `NEW 24(24)` `0.999107 +/- 0.000291` (`+5.51s`).
- **Sensitivities:** `eta=0.995` (`86.890694`), `eta=0.996` (`86.890211`), `eta=0.9975` (`86.889487`), `eta=1.000` (`86.888283`), `no_ls64 = 87.347543`, `zero_hsc_uncond = 88.489297`.

## 5. Track W36 (`bls-v100-w36`) Sign-Absorbed 9-Fused Stack & W35 Donor Baseline

- **Direct Live `#1` Donor (`bls-v99-w35`, `m_blocks = 256`):** Inherits W35's 4-insn Fused Shoup-Butterfly foundation, 6-fused `inv12_crt10` (`919 Ir/96e`), `Fp12_eval11` (`11,174 / 11,830 Ir`), `Cyclo_sqr` (`4,881 / 5,529 Ir`), `cmq10_48b` (`2,292 Ir`), `dft6_3in` (`605 Ir`), `dft6_4in` (`324 Ir`), `crt10_tab3` (`601.67 Ir/4e`), `part31` (`48.5 Ir/8e`), 5-op chain-hash (`walk=5`, `ch_base=61.0`), `5p/16` `tbld_modp6` (`<= 13.625 Ir/row`), and 88-curve `H-SC(399/400)` calibration.
- **W36 Sign-Absorbed Maximum Shoup-Butterfly Fusion (`-31.451 mbit`, `-4,803 B` smaller `.s`):**
  - 9-fused F26O Sign-Absorbed `r8_ct_nobar_u4` (+ `_start1_` `gi=1..7`, `_neg1_`): `1887.113 -> 1825.377 r1`, `1890 -> 1828.969 m32`, `1899.531 -> 1840.703 nv8`, `1832.137 neg1` (`-61.736 Ir/256e`, `pro <= 65/70`, conservative `bo1_t 4/9` & `j0_modes 2/7` polarity mix billed).
  - 9-fused F26O Sign-Absorbed `r8_ct_bar_u4` (+ `_start1_` `gi=1..7`, `_neg1_`, exact-symmetry `bar_neg`): `1955.092 -> 1895.605 r1`, `1956.75 -> 1898.031 m32`, `1962.516 -> 1906.188 nv8`, `1900.119 neg1` (`-59.486 Ir/256e`, `pro <= 54/61`).
  - 7-fused `+1`-output exits `r8_ct_nobar_exit_u1` (`1900.111 r1`, `pro <= 57`) & `r8_ct_bar_exit_u1` (`1964.115 r1`, `pro <= 59`) for `bo2_bot` / `io1_bot`.
  - 3-fused sign-matched `r8_ct_untw_u4` (`677.5 -> 663.0 Ir/128e`, `-14.5 Ir`, `pro <= 56`), `untw_bar5/7` (`1684.09/1812.09 -> 1652.09/1780.09 Ir/256e`, `-32 Ir`, `pro <= 47`), and `pw_mont_tr8_u8` (`681 -> 673 Ir/64e`, `-8 Ir`, `pro <= 37`).
  - Both-D3 fused `idft6_tw8` (`bar2` / `nobar_x0`): `804/770 -> 784/750 Ir/96e` (`s4`, `-20 Ir`), edges `306/358/379/405` and `289/341/362/388` (`-10 Ir`, `-D3` in `spec` + monotonic `[w_l, w_l*D3]` `tw8`, drops `s_o` spill/reload).
  - 6-fused `fwd12` (`691 -> 643 Ir/96e`, `-48 Ir`, `pro <= 30`, slots `0,4,8` `+1` for `bo1_u`, negated `bo1_t` slots absorbed by Stage 0 `_neg1_`) + sign-absorbing `bp2b` (`497 bar / 480 nobar / 480 nobar_m`, `pro <= 26`, `100% +1` out).
- **Single-Source 26-Stage Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=148 (71B+77b)`, `U=30`, `id6_nb=6/10`, `P_LSH_SURV = 529/530`, `min_margin = 0.4550q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.387%` | `144441586999149510451051654516` |
| `fwd_ntt` | `30.923%` | `88645629535197650682935126867` |
| `fwd_leaf` | `15.078%` | `43222059954818787402105789584` |
| `crt10_tab5` | `2.212%` | `6342113884735119099171859680` |
| `shard_route` | `0.242%` | `694808833832740420428133078` |
| `bpc_route` | `0.664%` | `1904790393296848035629325966` |
| `chain_hash` | `0.266%` | `761690523920997786639510141` |
| `preproc` | `0.190%` | `544072707455118070544507257` |
| `prologues` | `0.037%` | `106304599651176275960792533` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.890211` | `+0.724` |
| `v81_eta100_ideal` | `86.888283` | `-1.204` |
| `v81_no_ls64_armv80_0ls64` | `87.347543` | `+458.056` |
| `v81_zero_hsc_uncond` | `88.489297` | `+1599.810` |
| `abl_no_w36_sign_absorbed_9f` | `86.921007` | `+31.520` |
| `abl_no_w35_fused_shoup_bf` | `87.039680` | `+150.193` |
| `abl_no_w31_pure_silicon_cuts` | `87.022091` | `+132.604` |
| `abl_no_v93_eval11_crt10_inv12` | `86.897156` | `+7.669` |
| `abl_no_w28_x17_idft6_ld64b` | `86.891558` | `+2.071` |
| `abl_no_v95_x17_r8_regalloc` | `87.024658` | `+135.171` |

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v98_tracka_ls64.s` | `36188` | `armv8.7-a+ls64` | `211208e26a791a7c...` |
| `cmq10_v97_w30_ls64.s` | `39502` | `armv8.7-a+ls64` | `076dfd10b984e370...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v100_w36_ls64.s` | `32447` | `armv8.7-a+ls64` | `b55e99f1ac1cfe10...` |
| `dft6_fold36_v98_w31_ls64.s` | `29064` | `armv8.7-a+ls64` | `31e73c10146c9777...` |
| `fp381_eval11_v91_ls64.s` | `64001` | `armv8.7-a+ls64` | `41f7cadb0799a7ab...` |
| `fp381_v94_red_kum_ls64.s` | `56267` | `armv8.7-a+ls64` | `7e941ed170a91496...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `idft6_v100_w36_nobar_x0_ls64.s` | `21609` | `armv8.7-a+ls64` | `90fc1d7a51b2d674...` |
| `inv12_v100_w36_ls64.s` | `39632` | `armv8.7-a+ls64` | `8ce17580c458a552...` |
| `ntt_v100_w36_pw_idft6_bar2_ls64.s` | `49022` | `armv8.7-a+ls64` | `bc5910c3fb280fd2...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v100_18x_ct_bar_u4_ls64.s` | `56407` | `armv8.7-a+ls64` | `bdea6962206ba937...` |
| `r8_v100_18x_ct_nobar_u4_ls64.s` | `53236` | `armv8.7-a+ls64` | `fcbc27a18d4d5324...` |
| `r8_v100_18x_untw_bar_u1_ls64.s` | `36339` | `armv8.7-a+ls64` | `700bf0ed873cb9d0...` |
| `r8_v100_18x_untw_u4_ls64.s` | `19071` | `armv8.7-a+ls64` | `2bf7fab152d8f3b5...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
