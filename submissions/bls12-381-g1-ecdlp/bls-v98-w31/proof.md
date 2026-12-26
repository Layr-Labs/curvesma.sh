# BLS12-381 `bls-v98-w31` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.039608`** units (`87039608/1000000`, `CLAIM_RESERVE_NUM = 0`, `-7.295 mbit` vs direct base `bls-v93-ultra` `87.046903`, `-10.474 mbit` vs R2-PASS W30 `87.050082`, `total_bytes=990579`)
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

## 4. `H-SC(399/400 = 0.9975)` 88-Curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- **Strict Separation:** `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, and `K_gate` are invariant across `eta in {0/1, 399/400, 1/1}`.
- **88-curve Pool (`64` base prefix `13,304,268` + `24` disjoint `bls-v96-w23-x17r8-eta09975` curves `12,582,912`, compact `0`/`1`, `88/88` prime/divisor/margin verified):** `WLS ALL(88)` `0.999821 +/- 0.000222` (`+10.44s`), `WLS HAZARD(74)` `0.999833 +/- 0.000275` (`+8.50s`), `IVW d>=5412(65)` `0.998904 +/- 0.000228` (`+6.15s`), `IVW d>=10500(49)` `0.999109 +/- 0.000256` (`+6.29s`), `NEW 24(24)` `0.999107 +/- 0.000291` (`+5.51s`).
- **Sensitivities:** `eta=0.995` (`87.040825`), `eta=0.996` (`87.040338`), `eta=0.9975` (`87.039608`), `eta=1.000` (`87.038393`), `no_ls64 = 87.347543`, `zero_hsc_uncond = 88.639441`.

## 5. Track W31 (`bls-v98-w31`) Orthogonal Stack & Pure-Silicon ARM64 `+ls64` Cuts

- **Live `#1` `bls-v93-ultra` Base (`F26O`, `m_blocks = 256`):** 8-pair pre-fused F26O radix-8 NTT (eliminating `r8_ct_nobar_m`, `tr8`, and `gs` `.s` files), `Fp12_eval11` (`11,174 / 11,830 Ir` with exact worst-vertex proof), `u4`-unrolled `crt10_tab3` (`601.67 Ir/4e`), `u32` `part31` (`48.5 Ir/8e`), and `3-alpha` zero-`lsl` `inv12_crt10`.
- **Orthogonal W30/W28 Kernel + Calibration Stack:** 88-curve `H-SC(399/400)` calibration; `cmq10_48b` (`2,292 Ir`); `x17-sp576` `fwd12` (`691 Ir`, `pro=30`); `Cyclo_sqr` (`4,881 / 5,529 Ir`); `x17-ld64b` zero-`lsl` fused-fold `idft6_tw8` (`819 / 785 Ir`, `6/10` nobar primes, all 6 modes `0/12/13/5/4/2`); `dft6_4in_bar0` (`324 Ir`), `bp2b_u16` (`540.5 / 525 Ir`); `untw_u4` (`709.5 Ir`, `pro=56`) & `untw_bar5/7` (`1748.1 / 1876.1 Ir`, `pro=47`, distinct `n_grp=2`); 5-op chain-hash (`walk=5`, `ch_base=61.0`, `pro=40`); `5p/16` `b.eq` `tbld_modp6` (`<= 13.625 Ir/row`, all 5 slots `0..4` `<p`/`==p`/`>p` audited).
- **W31 Pure-Silicon `x17/x22` Cuts (`-1.698 mbit`):** F26O `r8_ct_nobar` in-place Shoup + `L0f` twiddle copy + permanent `(x17,x22)=W^4` (`r1 = 2111.113`, `m32 = 2114.0`, `nv8 = 2123.531`, `pro <= 58`); F26O `r8_ct_bar` in-place Shoup + permanent `x17=mu` (`r1 = 2179.092`, `m32 = 2180.75`, `nv8 = 2186.516`, `pro <= 47`); `dft6_3in` permanent `x17=mu` (`610 -> 605 Ir/144e`, `pro <= 30`); `inv12_crt10` permanent `x17=sp+#896` (`972 -> 966 Ir/96e`, `pro <= 32`).
- **Single-Source 26-Stage Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=148 (71B+77b)`, `U=30`, `id6_nb=6/10`, `P_LSH_SURV = 529/530`, `min_margin = 0.5094q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.322%` | `163255544354591052048220470884` |
| `fwd_ntt` | `31.840%` | `101281688543114997173561293290` |
| `fwd_leaf` | `13.588%` | `43222059954818787402105789584` |
| `crt10_tab5` | `1.994%` | `6342113884735119099171859680` |
| `shard_route` | `0.218%` | `694808833832740420428133078` |
| `bpc_route` | `0.599%` | `1904790393296848035629325966` |
| `chain_hash` | `0.239%` | `761690523920997786639510141` |
| `preproc` | `0.171%` | `544072707455118070544507257` |
| `prologues` | `0.029%` | `92415842376946630210129368` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `87.040338` | `+0.730` |
| `v81_eta100_ideal` | `87.038393` | `-1.215` |
| `v81_no_ls64_armv80_0ls64` | `87.347543` | `+307.935` |
| `v81_zero_hsc_uncond` | `88.639441` | `+1599.833` |
| `abl_no_w31_pure_silicon_cuts` | `87.041306` | `+1.698` |
| `abl_no_v93_eval11_crt10_inv12` | `87.045593` | `+5.985` |
| `abl_no_w28_x17_idft6_ld64b` | `87.040021` | `+0.413` |
| `abl_no_w28_x17_untw_d6_i12` | `87.040859` | `+1.251` |
| `abl_no_v95_x17_r8_regalloc` | `87.044983` | `+5.375` |
| `abl_no_v93_allct_ip2b_gs_fallback` | `87.046328` | `+6.720` |

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v98_tracka_ls64.s` | `36188` | `armv8.7-a+ls64` | `211208e26a791a7c...` |
| `cmq10_v97_w30_ls64.s` | `39502` | `armv8.7-a+ls64` | `076dfd10b984e370...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v97_w30_ls64.s` | `50129` | `armv8.7-a+ls64` | `c6bd7cf5ed1641a9...` |
| `dft6_fold36_v98_w31_ls64.s` | `29064` | `armv8.7-a+ls64` | `31e73c10146c9777...` |
| `fp381_eval11_v91_ls64.s` | `64001` | `armv8.7-a+ls64` | `41f7cadb0799a7ab...` |
| `fp381_v94_red_kum_ls64.s` | `56267` | `armv8.7-a+ls64` | `7e941ed170a91496...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `idft6_v96_w28_nobar_x0_ls64.s` | `22031` | `armv8.7-a+ls64` | `d88269f6745dd559...` |
| `inv12_v98_w31_ls64.s` | `55944` | `armv8.7-a+ls64` | `57779da1372a8a3a...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v96_w28_pw_idft6_bar2_ls64.s` | `49934` | `armv8.7-a+ls64` | `efaf222a459307c8...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v97_18x_untw_bar_u1_ls64.s` | `18138` | `armv8.7-a+ls64` | `d4ae3e77f661db61...` |
| `r8_v97_18x_untw_u4_ls64.s` | `31801` | `armv8.7-a+ls64` | `3e4ff10fafb6299c...` |
| `r8_v98_18x_ct_bar_u4_ls64.s` | `48829` | `armv8.7-a+ls64` | `44d1575aca5b0987...` |
| `r8_v98_18x_ct_nobar_u4_ls64.s` | `47471` | `armv8.7-a+ls64` | `44cdc55f254c6d4c...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
