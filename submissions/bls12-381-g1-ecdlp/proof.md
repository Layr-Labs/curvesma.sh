# BLS12-381 `bls-v63-crt10-stacked` -- Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1048576`)
- **Declared Claim:** **`<= 2^87.294753`** units (`87294753/1000000`, exact rational UB `2^87.292753`, reserve `+2.000 mbit`)
- **Topology & Memory:** `P = 2^32` nodes on `H(3; 2048, 2048, 1024)`, per-node peak `2^63.659627 B` (`12.6374 EiB < 16.0000 EiB`), global `2^95.659627 B` (`<= 2^100 B`), cold preprocessing `2^79.239545 units`
- **Success Probability:** `p_run_lb >= 0.999977466`, `p_gate_lb >= 0.390008789`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing)

## 1. Challenge Reduction

Given generator `G1`, target `P = [x] G1`, and auxiliary powers `([tau^i] G1)` for `n_aux = 1048576` (stream scan cost `n_aux * 20,000` Ir billed in `aux_stream`, `wire_codec.py` included and verified). If `P = O_G1`, return `x = 0` (`ir_gate = 16`). Otherwise reduce via fixed `Q_0 in G2` to `g = e(G1, Q_0)`, `z = e(P, Q_0) = g^x` (billed in `ir_setup_val_final`), solve `g^x = z` in `G_T`, and verify `[x] G1 == P`. Cheon negative bounds: `r-1` LB = `117.4285` b, `r+1` LB = `117.9855` b (margin vs claim = `+30.1338` b > 29.0 b).

## 2. Exact `Pi_10^-1 mod p` Approximate CRT Theorem (`CRT10-FRAC256`)

Let `q_0, ..., q_9` be the top-10 deterministic `16x`-tier primes `q_s = c_s * 3 * 2^49 + 1` with `c = [335, 326, 318, 310, 298, 292, 272, 271, 251, 248]`, `min_H = 16.3025x`, `Pi_10 = prod_{s=0}^9 q_s = 2^587.6797` (Shannon floor `2^420.7555`, excess `+166.9242` b). Note `gcd(q_s, p) = 1` for all `s`, verified deterministically in `ledger_prob.py`.

**Theorem (Zero-Cost Approximate CRT Modulo `p`).** Fold the CRT cofactor inverse `m_s^-1 = (Pi_10 / q_s)^-1 mod q_s` into each prime's inverse-NTT scalar `1/N mod q_s` (0 extra Ir). The unbarretted inverse-NTT output on prime `s` produces a signed residue `r_s'` satisfying `r_s' == m_s^-1 * C_int (mod q_s)` and `|r_s'| <= 2.15 * q_s`. Define:

- `R_crt = sum_{s=0}^9 r_s' * (Pi_10 / q_s) == C_int (mod Pi_10)` with `|R_crt| <= 21.5 * Pi_10`,
- `Q = (C_int - R_crt) / Pi_10 in Z` (exact integer quotient).

Multiplying `C_int = R_crt + Q * Pi_10` by `Pi_10^-1 mod p` yields:

`Pi_10^-1 * C_int == sum_{s=0}^9 r_s' * (q_s^-1 mod p) + Q (mod p)`.

Dividing by `p` and taking fractional parts modulo 1 defines the exact normalized fingerprint `F = frac(sum_{s=0}^9 r_s' * (q_s^-1 mod p) / p)`. Whenever two tiles satisfy a true collision `C_A == C_B (mod p)` (same coset-shifted Gaussian period trace in `F_p`), the `Pi_10^-1 * C` terms cancel identically modulo 1, leaving:

`{F_A - F_B} = {-(Q_A - Q_B) / p}`.

**Implementation (`crt10_frac256_lsh_v63.s`, pure ARMv8.0-A, `0 +ls64`).** Pre-bake the 352-byte L1D-resident constant table containing 10 x 32 B unsigned 256-bit constants `C_s = floor(2^256 * (q_s^-1 mod p) / p)` plus 32 B `BIAS_CORR = (-sum_{s=0}^9 2^62 * C_s) mod 2^256` (so adding `2^62` converts signed `r_s'` to unsigned `[0, 2^63)` with exact carry cancellation). This completely eliminates `L3a` (`0.1719 EiB`), `P191` (`0.1104 EiB`), and Knuth-5 LUTs, executing in `222 Ir/elem` (AoSoA8) / `220 Ir/elem` (SoA).

## 3. Exact Centered `Kummer_SD` Variance & Unconditional `Cheb-16s` 1D LSH

Frobenius folding partitions `H` (`|H| = d = 12 * N1 * N2 = 2^83.189744`) into `d/12` orbits, each contributing 12 self-dual Kummer `F_p` products via `CMQ10-48b` centered coordinates in `[-p/2, p/2]` (sign comparison against `half_p` folded into high bank index bit 45). Hence `C_int` is a sum of `12 * (d/12) = d` centered products with variance:

- `Var(C_int) = d * p^4 / 144`, so `log2(sigma_C) = 799.41` (independent of prime count).
- `sigma(Q) = sigma_C / Pi_10 = 2^211.73` (the `|R_crt|/Pi_10 <= 21.5` term is `< 2^-207 * sigma(Q)`).
- For an independent tile pair `(A, B)`, `sigma(Q_A - Q_B) = sqrt(2) * sigma(Q) = 2^212.23`.
- In 192-bit fixed-point units (`acc_192` = top 192 bits of 256-bit accumulator, `log2(p) = 380.700672`), `sigma(Delta_frac * 2^192) = 2^(212.23 + 192 - 380.70) = 2^23.53`.

We quantize to word-aligned bin width `W = 2^32` (`B_key = 160` bits, `b = acc_192 >> 32`) with one-sided boundary guard `G = 2^28 = W / 16 = 22.15 * sigma`. Any record with `(acc_192 & 0xffffffff) >= 0xf0000000` inserts a second record into `(b + 1) mod 2^160` (handling `0 == 1 mod 1` wrap-around unconditionally), multiplying shard inserts by `17/16` (`+6.25%`, `D_INS = 11080646736912994384478208`).

**Unconditional Chebyshev Bound & Zero-Independence Dominance.** Without assuming Gaussianity, Chebyshev's inequality bounds the miss event on any colliding pair by:

`Pr(|Delta_frac * 2^192| >= G) <= 1 / 22.15^2 = 1 / 490.6 < 1 / 488`,

so survival is `>= 1 - 1/488 = 0.99795 > 255/256 = 0.99609` (including wrap-around at `0 == 1`). Moreover, even without assuming independence between partial-wrap survival `P_wrap` and LSH survival, union bound gives `P_wrap - 1/488 > P_wrap * (255/256)` for all `P_wrap > 256 / 488 = 0.5246` (satisfied with wide margin by `P1_SURV`, `P2_TWIN`, and `P3_TRIPLE`). In `ledger_prob.py`, `P_LSH_SURV = 255/256` is conservatively multiplied into `lam1_surv`, `p_run_lb`, and `eM`.

**False Positives & Markov Overflow Bound.** Expected FPs are `<= 6048.72` against `VERIFY_CAP = 2^28` (100% worst-case BSGS verification billed in preprocessing). By Markov's inequality, overflow probability `fp_cap_loss_ub <= 2.253e-05` is explicitly subtracted from `p_run_lb` (`p_run_lb >= 0.999977466`).

## 4. `16x`-Tier Kernel Stack & Sidon DAG

- **Divisor & Convolution:** `d = 12 * 2^30 * 856104967040627` (`P_len = 3 * 2^49`, pad ratio `1.972714`, surviving columns `809384819405993`, `surv = 0.945427`).
- **`r8_v63_16x_zerobar_ls64.s`:** Alternating `R8_CT_NOBAR0` (`554 Ir/64e`, `-17 Ir/64e`) + `R8_CT_MAIN` (`571 Ir/64e`) and `R8_GS_SUB0` (`563 Ir/64e`, `-8 Ir/64e`). Worst-case 25-stage interval proof passes `10/10` primes with peak `9.700q < 16.3025q` (`+6.60q` margin).
- **`fp381_cmq10_v63_ls64.s`:** Split 64B-aligned (`lanes 0..7`, `ld64b`) + 16B-aligned (`lanes 8..9`, `ldp`) `80 B/row` layout (`207 Ir`, `ls64 = 9`, `-37.5%` `L2C` RAM, zero unaligned `ld64b` faults).
- **Stacked Audited Donor Kernels:** `fp381_w10_leaf_ls64.s` (`Fp12_mul` `12,354 Ir` no-red, `Cyclo_sqr` `4,471 Ir` no-red), `r8_w6_7x_8x_ls64.s`, `dft12_w9_7x_8x_ls64.s`, `ntt_w10_boundary_ls64.s`, `dft6_fold36_v62_ls64.s`, and pure ARMv8.0-A (`no-LS64`) companions `dft6_w5_fused_v80.s`, `r8_w9_7x_8x_v80.s`, `dft12_w10_7x_8x_v80.s`.
- **Optimal 2-Colored Sidon DAG (`best_dag_v61_k2`):** `V = 13`, `M_g1 = 35`, `|both| = 5` (`[47, 48, 49, 72, 73]`), 4-set census `[313, 56, 2]` (`K_4 = [[1, 3, 48, 72], [1, 4, 48, 72]]`), exact `p3 = 992581/1000000`, 9 vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 98`, `eF = 6.9364`, `eConj = 2.0092`, `eM = 10.3328`).

## 5. Formal Heuristic Disclosures & Zero-KC-V55 Refutation

- **`H-SC` (G1 early-stopping efficiency `eta = 0.95`):** Disclosed heuristic on `s_m` only; unconditional `Zero-H-SC` sensitivity row (`v63_zero_hsc_uncond`) is `88.886648` (`+1591.895` mbit). Explicit Jensen refutation of `KC-V55-S4-BP-YE` (`27/81 > 25/81`) and sequential vertex-disjoint Dawson-Sankoff bound `eta_rig_k16 = 1.0053 >= 0.98`.
- **`H-FP` (`K_max = 2^150`):** Bounded-collision assumption supplemented by exact Markov overflow subtraction against `VERIFY_CAP = 2^28` billed in preprocessing.
- **3-Tier Real Prime BLS12 Calibration:** Blind end-to-end scalar recovery verified on real prime BLS12 toy curves (`u in {-56, 100, -185}`, `5/5` each) plus `250/250` (`quick`) and `550/550` (`full`) independent-`(Q1, Q2)` 381-bit BLS12-381 pairs with `max_quant_err = 1 ULP` and 50 adversarial `0 == p` wrap tests.

## 6. Exact Simultaneous 4-Phase Physical RAM Schedule

- **Binding Peak Node RAM:** `14569916767100378288 B` = **`12.6374 EiB/node`** (`2^63.659627 B < 2^64 B = 16.0000 EiB/node`) at step `m = 97`, `u_live = 2` (`M_max = 98`).
- **Static Wide Private Tables (`0.3060 EiB/node`, `-54.6%` vs V62 `0.6737 EiB/node`, 100% cold-build billed):**
  - `CMQ10-48b` (split 64B+16B=80B rows): `0.1416 EiB` (`163,255,486,492,180,480 B`)
  - `RED384-8x48b`: `0.1250 EiB` (`144,115,188,075,855,872 B`)
  - `Kummer-L5-43b`: `0.0391 EiB` (`45,123,957,203,927,040 B`)
  - `CombLoc-39b`: `0.000275 EiB` (`316,659,348,799,488 B`)
  - `Fused twiddles`: `283,115,520 B` (`0.00026 EiB`)
  - `CRT10-FRAC256 constants`: **`352 B`** (`L3a = 0 B`, `P191 = 0 B`)
- **Dynamic Live State + Stored Tiles + Scratch:** `12.3314 EiB/node`.
- **Track B (`< 256 TiB/node`, `P = 2^48`):** `205.631 TiB/node`, claim `87.331773` (`+37.020` mbit).

## 7. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `47.791%` | `181180575355589251898941218140` |
| `fwd_ntt` | `30.833%` | `116890527302742272983641576684` |
| `fwd_leaf` | `16.947%` | `64248930124280029729259957947` |
| `crt10_frac256` | `2.461%` | `9329962002609281091879341724` |
| `shard_route` | `0.777%` | `2947133267716107371928102876` |
| `bpc_route` | `0.750%` | `2844738441255740302460234605` |
| `chain_hash` | `0.278%` | `1055807456623690551916910072` |
| `preproc` | `0.154%` | `583624975983117372269149104` |
| `prologues` | `0.008%` | `30176807524527756264996696` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v63_16x_cheb16s_eta095` | `87.292753` | `87.294753` | `+0.000` | `0.999977466` | 12.6374 EiB |
| `v63_16x_gauss8s_eta095` | `87.290903` | `87.292903` | `-1.850` | `0.999977466` | 12.6374 EiB |
| `v63_105x_above_shannon_cheb16s` | `87.304456` | `87.306456` | `+11.703` | `0.999999647` | 12.6374 EiB |
| `v63_6x_above_shannon_cheb16s` | `87.304455` | `87.306455` | `+11.702` | `0.999999999` | 12.6374 EiB |
| `v63_lt48_256tib_retention` | `87.329773` | `87.331773` | `+37.020` | `0.999966465` | 205.631 TiB |
| `v63_no_ls64_armv80_w5w9w10` | `87.448100` | `87.450100` | `+155.347` | `0.999977466` | 12.6374 EiB |
| `v63_eta090_conservative` | `87.318395` | `87.320395` | `+25.642` | `0.999977466` | 12.6374 EiB |
| `v63_eta100_ideal` | `87.268565` | `87.270565` | `-24.188` | `0.999977466` | 12.6374 EiB |
| `v63_zero_hsc_uncond` | `88.884648` | `88.886648` | `+1591.895` | `0.999977466` | 12.6374 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_no_16x_zerobar_r8` | `87.304488` | `87.306488` | `+11.735` |
| `abl_no_w10_leaf_vs_v62` | `87.321956` | `87.323956` | `+29.203` |
| `abl_no_w9_dft12_vs_v62` | `87.297138` | `87.299138` | `+4.385` |
| `abl_no_loc_comb` | `87.294197` | `87.296197` | `+1.444` |

## 8. Assembly Manifest (`20` `.s` Files, Dual-Target `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | --- | --- |
| `aux_route_sort_ls64.s` | `16872` | `armv8.7-a+ls64` | `3795d8e50f62839e...` |
| `crt10_frac256_lsh_v63.s` | `8668` | `armv8-a` | `0beb4517148fc11f...` |
| `dft12_w10_7x_8x_v80.s` | `10732` | `armv8-a` | `c32e539d27c05c7d...` |
| `dft12_w9_7x_8x_ls64.s` | `61668` | `armv8.7-a+ls64` | `17e489d45d4ac991...` |
| `dft6_fold36_v62_ls64.s` | `34874` | `armv8.7-a+ls64` | `a49d371ce2cbdca0...` |
| `dft6_w5_fused_v80.s` | `10711` | `armv8-a` | `f8bdb2241bce19e3...` |
| `fp381_cmq10_v63_ls64.s` | `3842` | `armv8.7-a+ls64` | `521a30fe172cd70a...` |
| `fp381_w10_leaf_ls64.s` | `49159` | `armv8.7-a+ls64` | `8e9bea426ebcd13c...` |
| `ntt60_v58_r4_twgen_ls64.s` | `14970` | `armv8.7-a+ls64` | `c3ffa3a3560f1561...` |
| `ntt60_v59_r8_clean_ls64.s` | `56707` | `armv8.7-a+ls64` | `6d914dc0900d74bd...` |
| `ntt60_v59_r8_fused_ls64.s` | `52608` | `armv8.7-a+ls64` | `ce0b1d97d0725fb1...` |
| `ntt60_v59_r8_main_ls64.s` | `45535` | `armv8.7-a+ls64` | `fde4902edacad798...` |
| `ntt60_v60_fused_ls64.s` | `23810` | `armv8.7-a+ls64` | `25bc8a4b2d6e7b1b...` |
| `ntt60_w3_r8_ct_v80.s` | `19411` | `armv8-a` | `544ad8929a770238...` |
| `ntt_w10_boundary_ls64.s` | `12222` | `armv8.7-a+ls64` | `27dabf889612a0bf...` |
| `r8_v63_16x_zerobar_ls64.s` | `22311` | `armv8.7-a+ls64` | `8b0780cd8aa2bd9f...` |
| `r8_w6_7x_8x_ls64.s` | `12250` | `armv8.7-a+ls64` | `432797ff235d541d...` |
| `r8_w9_7x_8x_v80.s` | `7056` | `armv8-a` | `0fb8e1feb0077ca0...` |
| `v61_flat64_leaf_comb_ls64.s` | `17458` | `armv8.7-a+ls64` | `c1c7e38c2654e81b...` |
| `v62_legacy_helpers_ls64.s` | `27639` | `armv8.7-a+ls64` | `2d298565b7817fdf...` |

## 9. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
```
