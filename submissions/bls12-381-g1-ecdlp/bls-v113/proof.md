# BLS12-381 `bls-v113` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** W59 declared-derivative revision on direct parent `bls-v112-w58` (submission `b1a9ec7d-c912-4ac2-a298-45cbc1a6c9aa`), on W57 by `Phoenix0075` and W56 by `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.819653529056`** units (`2713114172783/31250000000`, `CLAIM_RESERVE_NUM = 0`, exact delta `14717/31250000000` = `0.000000470944` bits = `0.000470944 mbit` below direct parent W58 `86.819654`; `total_bytes=984832`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.483860 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999270906`, `p_gate_lb >= 0.390284554`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e9b047c37fc016edab7d5ac197a62b`, `VERIFY_CAP = 2226458624`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`)

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI). For the complete fixed W59 attack core `K = 273117746909425838865965605753` Ir, the applicability formula is `W(n) = (K + 20,000*n)/2,000` target-group-operation equivalents for `1 <= n < r`; the published exact-rational upper bound is `log2(W(2^20)) = 86.81965352905584... <= 2713114172783/31250000000 = 86.819653529056`. The auxiliary-powers scan is charged even though the collision attack itself needs no secret sampling coins.

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v108_tracka_asm` (`897/16 = 56.0625 Ir/4e`, `u128`, 64-bit node-pointer linked list, 2-unrolled ping-pong walk `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (Track W57 `bls-v111-w57` on W56 8-File Pure-Scalar ARMv8.7-A +ls64 Upgrades + Carried W54/W52/V80 Locks).** (1) **`inv12_v110_ls64.s` (`20,554 B`, 16 syms):** Introduces the **Zero-`i12_neg0` Butterfly Identity** (`sub x8,x0,x8; sub x0,x8,x0,lsl #1` -> `x0 = -(a+b), x8 = a-b`, swapping final `y1/y2` stores when `x8` flips sign) eliminating BOTH `i12_neg0` blocks (`-16.0 Ir/96e` across ALL 10/10 primes and ALL 4 sign variants `+/-/s8/ns8`), combined with 4 exact Barrett/bias tiers: `3bar_srow16` (`27297/32 = 853.03125 Ir/96e`, `p1..p3`), `1bar10` (`26593/32 = 831.03125 Ir/96e`, `p0`, 1 `bar8` on Row 0 + `+10q/+10q`), `1bar16` (`26529/32 = 829.03125 Ir/96e`, `p9`, 1 `bar8` on Row 0 + `+16q/+16q`, eliminating 1 `B` stage in `io`!), and `0bar12` (`26017/32 = 813.03125 Ir/96e`, `p4..p8`, 0 `bar8` + `+12q/+12q` via freed `x24 = 12*q`). (2) **`dft6_fold36_v110_ls64.s` (`30,080 B`):** Replaces 3-bar `dft6_3in_bar024` with `dft6_3in_bar0` (`32131/64 = 502.046875 Ir/144e`, `-96 Ir/144e`, `p0..p3`) and `dft6_3in_nobar` (`14529/32 = 454.03125 Ir/144e`, `-144.015625 Ir/144e`, `p4..p9`), absorbed downstream by `r8_v110_untw` Stage-0 `b5`. (3) **`dft12_v110_ls64.s` (`12,361 B`) + `r8_v110_18x_untw_12bf_ls64.s` (`23,121 B`):** Moves the 3 output Barretts on slices `0, 4, 8` of `fwd12` to 1 input Barrett on `c0_r` (`fwd12_bar_r0`: `19425/32 = 607.03125 Ir/96e`, `-32.0 Ir/96e`), paired with 3 new positive untwisted R8 Barrett tiers `b2` (`45443/32 = 1420.09375`), `b3` (`47491/32 = 1484.09375`), and `b4s1` (`49539/32 = 1548.09375 Ir/256e`) enabling a 10-prime Pareto-optimal `eF/eM`-weighted hybrid schedule (`B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`). (4) **`fp381_eval11_v110_ls64.s` (`56,165 B`, `-21 Ir` -> `10,558 / 11,662 Ir`, `-0.315 mbit`):** Applies E13 (`A0_sum`/`B0_sum` reuse across `c0 -> c1a -> c1b`, `-8 Ir`), E16 (`c10` relocated to dead `sp+1024`, `-3 Ir`), E17 (live `T = X-Y` in `e11_s_cbf_head`, `-8 Ir`), and E19 (keeping `x13 = 5` live across the 2nd sum in `e11_l36`, `-2 Ir`), preserving exact Farkas `163/326` (`base7 = 10,232`, `base12 = 11,336`). (5) **`r8x8_v110_18x_bot_ls64.s` (`36,232 B`) + `ntt_v110_pw_mont_12bf_ls64.s` (`3,551 B`) + `idft6_v110_ls64.s` (`40,147 B`):** Zero-temp `bp_perm` (`27905/32 = 872.03125 Ir/64e`, `-2.0`) and `pb_perm` (`28001/32 = 875.03125 Ir/64e`, `-2.0`) feed `pw_mont_tr8_perm` (`21249/32 = 664.03125 Ir/64e`, `0` extra Ir, `PERM=[5,1,3,7,2,6,4,0]`, zero-shim 512e bit-exact); `idft6_v110` drops `-2 Ir/96e` on `s4` (`49923/64`, `47619/64`) and `-1 Ir/48e` on `s3/s5`. (6) **Carried Byte-Identical Files (Retro #25) & Seam B Locks:** All 5 carried W54/W52 `_ls64.s` files (`aux_v109`, `cmq10_v108`, `crt10_tab5_v109`, `fp381_v109_red_kum`, `r8_v108_18x_12bf`), all 4 `_v80.s` files, and `arm64_emu.py` (Retro #29a) are carried byte-identical. Seam B 64B-aligned `S_R8_12BF` propagation at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified end-to-end at `off_e = 11` and `off_e = 19` (`mode = 0`); `conj_1v` boundary sign fixup is billed programmatically at `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.94e-12` relative).
 (7) **W57 j0-ip2b schedule shave retained from the direct parent (Phoenix0075, on `bls-v110-w56` by `odinfree`):** in `_V110_18X_HYBRID_ROWS`, set `j0_modes[ip2b][1]=0` for primes p1,p4,p5,p6,p7,p8,p9 (p0,p2,p3 already 0), so the ip2b stage-1 j0 sub-row (1/64 of elements) runs through the plain `r8_nv8` nobar kernel already used for the other 63/64 instead of a separate untwisted b3/b4/b5 kernel call. Body Ir rises (untw is cheaper per element) but the separate call's prologue (`pro_r8_ct_untw_bar + pro_r8_ct_nobar` per 4096-element transform) is eliminated, net `-0.046 mbit`. The exact 10-prime interval proof is unchanged (`min_margin = 0.4331q >= 0.40q`, `B=149`, inv12 lo/hi margins unchanged) because the plain-stage interval already dominates the j0 untw side interval on these primes; no kernel file changes, all 17 `.s` files byte-identical to parent.

**Theorem 4 (W59 exact `VERIFY_CAP` and rational-ceiling retune).** The only new algorithmic choice relative to direct parent W58 is the deterministic false-positive verification stopping cap: `133*2^24 = 2,231,369,728` becomes `2,226,458,624`. Candidates above the cap are discarded exactly as in W58. The Markov false-positive cap-loss bound therefore becomes `0.0006281872403210534`; it is charged before `K_gate = ceil(2^128 * (390000001/10^9) / p_run_lb)`, yielding `p_run_lb >= 0.999270906`, `p_gate_lb >= 0.390284554`, and `p_succ_lb >= 0.390000001`. Every probabilistic gate term is retained, while the cap-proportional worst-case BSGS term `ir_bsgs_wc = ceil(VERIFY_CAP * 2^41 * bsgs_step)` falls. The new cap is the first integer of its exact `K_gate` plateau; the mechanically checked negative control at cap `2,226,458,623` has strictly higher total work. The independently recomputed W58 negative control has total `273117747742931495919208411092` Ir; W59 has `273117746909425838886937125753` Ir, an exact reduction of `833505657032271285339` Ir. The exact log2 upper-enclosure is emitted at the submitted rational denominator rather than rounded first to six decimals; `log2(total/2000) = 86.81965352905584... <= 86.819653529056`. The declared rational improvement over W58 is exactly `14717/31250000000` bits. All five fourth-moment overflow margins (`del_gs`, `del_hn`, `del_h0`, `del_h1`, `del_fn`) remain positive. The neighboring-bin dual-emission rule and its necessary `33/32` provisioning are unchanged: no guard-band record is dropped. All NTT schedules, `B=149`, `U=10`, transform intervals, RAM, preprocessing-excluding-BSGS, all 17 assembly files, the encoding audit, and ABI certificates are unchanged. The retained W58 cap theorem changed W57 `18*2^27` to `133*2^24` and charged its cap-loss before gating; that premise and every failure term remain in the live ledger.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999270906`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.820862`), `eta=0.996` (`86.820378`), `eta=0.9975` (`86.819654`), `eta=1.000` (`86.818449`), `no_ls64 = 87.367187`, `zero_hsc_uncond = 88.419213`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367187`; `0.000` primary impact).

## 5. Track W59 (`bls-v113`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W59 Cut (`-0.000470944 mbit` declared score vs direct W58 parent `86.819654`, 0 extra RAM, no kernel changes):** exact integer `VERIFY_CAP = 2226458624` stops excess false-positive verification earlier, the gate is recomputed exactly, and the log2 enclosure is submitted as `2713114172783/31250000000`. Exact total work falls by `833505657032271285339` Ir against W58; the cap-minus-one and full-W58 negative controls are independent exact-ledger checks. **Retained W58 Cut:** `VERIFY_CAP = 133*2^24` with exact cap-loss and gate accounting; an independently reproduced W57 parent comparison is `86.819660`. **Retained W57 Cut (`-0.046 mbit` vs W56 `86.819706`):** `j0_modes[ip2b][1]=0` on p1,p4,p5,p6,p7,p8,p9 (plain `r8_nv8` nobar covers the j0 sub-row; separate untw call prologue eliminated). W56 cuts retained (`-2.414 mbit` vs W54): `inv12_v110` zero-`i12_neg0` + 4 tiers + `dft6_3in` bar0/nobar + `fwd12_bar_r0` + `r8_untw` `b2/b3/b4s1` Pareto schedule, `eval11_v110` E13+E16+E17+E19, `bp2b_perm + pw_mont_perm`, `idft6_v110`.
- **Hybrid Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.312%` | `137411014485698334521420531659` |
| `fwd_ntt` | `30.939%` | `84499741522246973799870467623` |
| `fwd_leaf` | `15.052%` | `41110024600602043451870073948` |
| `crt10_tab5` | `2.284%` | `6239086284563719465829251116` |
| `shard_route` | `0.254%` | `692477376338351289396497257` |
| `bpc_route` | `0.697%` | `1904884299043699078402738751` |
| `chain_hash` | `0.252%` | `689115684189400528570088828` |
| `preproc` | `0.184%` | `501611926071511582627011121` |
| `prologues` | `0.026%` | `69790730671805147857002365` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.820378` | `+0.724` |
| `v81_eta100_ideal` | `86.818449` | `-1.205` |
| `v81_no_ls64_armv80_0ls64` | `87.367187` | `+547.533` |
| `v81_zero_hsc_uncond` | `88.419213` | `+1599.559` |
| W58 direct parent (independent exact-ledger re-evaluation) | `86.819654` | `+0.000` |
| `abl_no_w56_all_v110_w54_ref` | `86.822114` | `+2.460` |
| `abl_no_w56_eval11_v110` | `86.819968` | `+0.314` |
| `abl_no_w56_bp2b_perm_v110` | `86.819746` | `+0.092` |
| `abl_no_w56_idft6_v110` | `86.819742` | `+0.088` |
| `abl_no_w54_all_v109_w52_ref` | `86.824286` | `+4.632` |
| `abl_no_w52_all_v108_w50_ref` | `86.826332` | `+6.678` |
| `abl_no_w50_all_v107_w48_ref` | `86.829404` | `+9.750` |
| `abl_no_w48_all_v106_w45_ref` | `86.833492` | `+13.838` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v109_tracka_ls64.s` | `44065` | `armv8.7-a+ls64` | `c34d19c6d7fa19c3...` |
| `cmq10_v108_ls64.s` | `15692` | `armv8.7-a+ls64` | `c688793a2ac981f9...` |
| `crt10_tab5_v109_ls64.s` | `33645` | `armv8.7-a+ls64` | `43d65d644a80256f...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v110_ls64.s` | `12361` | `armv8.7-a+ls64` | `3b4e6941754aaea5...` |
| `dft6_fold36_v110_ls64.s` | `30080` | `armv8.7-a+ls64` | `c16acc3032a62746...` |
| `fp381_eval11_v110_ls64.s` | `56165` | `armv8.7-a+ls64` | `d5a32fad2c54cf90...` |
| `fp381_v109_red_kum_ls64.s` | `43616` | `armv8.7-a+ls64` | `de0d3a54bbd36f24...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v110_ls64.s` | `40147` | `armv8.7-a+ls64` | `b5fcb6fa09d36bed...` |
| `inv12_v110_ls64.s` | `20554` | `armv8.7-a+ls64` | `187e0a09463a81ff...` |
| `ntt_v110_pw_mont_12bf_ls64.s` | `3551` | `armv8.7-a+ls64` | `63db38444ae77f52...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v108_18x_12bf_ls64.s` | `38615` | `armv8.7-a+ls64` | `3fe51deb9c2ccded...` |
| `r8_v110_18x_untw_12bf_ls64.s` | `23121` | `armv8.7-a+ls64` | `e38270d1ac0e000f...` |
| `r8x8_v110_18x_bot_ls64.s` | `36232` | `armv8.7-a+ls64` | `5975d21828cdc3e7...` |

## 8. Verification

The historical `release_name` inside `encoding_audit.json` is inherited audit metadata, not a new compiler attestation; the JSON and every one of the 17 assembly files are deliberately kept byte-identical to direct parent W58 (and retain the inherited W57 audit artifacts), as are their recorded hashes and dual-target results.

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
