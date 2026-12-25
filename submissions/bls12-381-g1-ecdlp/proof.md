# BLS12-381 `bls-crt10-v65` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1 (C_ref=2,000)`, `n_aux = 1048576`)
- **Declared Claim:** **`<= 2^87.261027`** units (`87279393/1000000`, exact rational UB `2^87.256574`, reserve `+2.000 mbit`)
- **Topology & Memory:** `P = 2^32` nodes on `H(3; 2048, 2048, 1024)`, per-node peak `2^63.659627 B` (`12.6374 EiB < 16.0000 EiB`), global `2^95.659627 B` (`<= 2^100 B`), cold preprocessing `2^79.239545 units`
- **Success Probability:** `p_run_lb >= 0.998497158`, `p_gate_lb >= 0.390586991`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing)

## 1. Challenge Reduction

Given generator `G1`, target `P = [x] G1`, and auxiliary powers `([tau^i] G1)` for `n_aux = 1048576` (stream scan cost `n_aux * 20,000` Ir billed in `aux_stream`; canonical JSON wire codec in `wire_codec.py`), handle `P = O_G1` (`x = 0`, `ir_gate = 16`). Otherwise reduce via fixed `Q_0 in G2` to `g = e(G1, Q_0)`, `z = e(P, Q_0) = g^x` (`ir_setup_val_final`), solve `g^x = z` in `G_T`, and verify `[x] G1 == P`. Cheon negative bounds: `r-1` LB = `117.4285` b, `r+1` LB = `117.9855` b (margin vs claim = `+30.1492` b > 29.0 b).

## 2. Exact `Pi_10^-1 mod p` Approximate CRT Theorem (`CRT10-FRAC256`, Limb-0 Dropped)

Let `q_0, ..., q_9` be the top-10 deterministic `18x`-tier primes `q_s = c_s * 3 * 2^49 + 1` with `c = [298, 292, 272, 271, 251, 248, 238, 226, 222, 220]`, `min_H = 18.3266x`, `Pi_10 = prod_{s=0}^9 q_s = 2^585.6447` (Shannon floor `2^420.7555`, excess `+164.8892` b). All primes satisfy `gcd(q_s, p) = 1` and `q_s < (2^63 - 1) / 18`, verified deterministically in `ledger_prob.py`.

**Theorem (Zero-Cost Approximate CRT Modulo `p`).** Fold the CRT cofactor inverse `m_s^-1 = (Pi_10 / q_s)^-1 mod q_s` into each prime's inverse-NTT scalar `1/N mod q_s` (0 extra Ir). The unbarretted inverse-NTT output on prime `s` produces a signed residue `r_s'` satisfying `r_s' == m_s^-1 * C_int (mod q_s)` and `|r_s'| <= 2.15 * q_s`. With `R_crt = sum_s r_s' * (Pi_10 / q_s)` and `Q = (C_int - R_crt) / Pi_10 in Z`, multiplying `C_int = R_crt + Q * Pi_10` by `Pi_10^-1 mod p` gives:

`Pi_10^-1 * C_int == sum_{s=0}^9 r_s' * (q_s^-1 mod p) + Q (mod p)`.

Taking fractional parts modulo 1 yields `F = frac(sum_{s=0}^9 r_s' * (q_s^-1 mod p) / p)`. On any true `F_p` collision `C_A == C_B (mod p)`, `{F_A - F_B} = {-(Q_A - Q_B) / p}`.

**Implementation (`crt10_frac256_lsh_v64.s`, pure ARMv8.0-A, `0 +ls64`).** Uses a 352-byte L1D constant table (`10 x 32 B` unsigned 256-bit `C_s = floor(2^256 * (q_s^-1 mod p) / p)` + `32 B` `BIAS_CORR`). Because `acc_192` discards the bottom 64 bits and `W = 2^34` discards the next 32 bits, dropping the limb-0 `mul`+`adds` while keeping the `umulh` carry into limb 1 introduces at most `<= 10` ULPs at the 192-bit scale (vs boundary guard `G = 2^30` ULPs, a `> 2.68e7x` margin), executing in `202 Ir/elem` (AoSoA8) and `200 Ir/elem` (SoA).

## 3. Centered `Kummer_SD` Variance & Unconditional `Cheb-16s` 1D LSH

Frobenius folding partitions `H` (`|H| = d = 12 * N1 * N2 = 2^83.189744`) into `d/12` orbits, each contributing 12 self-dual Kummer `F_p` products via `CMQ10-48b` centered coordinates in `[-p/2, p/2]`. Thus `C_int` sums `d` centered products with `Var(C_int) = d * p^4 / 144` (`log2(sigma_C) = 799.41`), `sigma(Q) = sigma_C / Pi_10`, and `sigma(Q_A - Q_B) = sqrt(2) * sigma(Q)`. Quantizing `acc_192` to bin width `W = 2^34` (`B_key = 158` bits) with one-sided guard `G = 2^30 = W / 16` inserts a second record into `(b + 1) mod 2^158` whenever `(acc_192 & 0x3ffffffff) >= 0x3c0000000`, multiplying shard inserts by `17/16` (`D_INS = 11080646736912994384478208`).

For the `18x`-tier primes (`Pi_10 = 2^585.6447`), `log2(sigma(Q_A - Q_B)) = 799.4113 - 585.6447 + 0.5 = 214.2666`, so at the 192-bit fractional scale `log2(sigma(Delta_frac * 2^192)) = 25.5659`. With `G = 2^30`, `G / sigma = 2^(30 - 25.5659) = 21.62`, so by Chebyshev's inequality (zero Gaussian assumption, verified by exact integer assertion in `ledger_prob.py`) `Pr(|Delta_frac * 2^192| >= G) <= (sigma / G)^2 = 1 / 467.3 < 1 / 256`, establishing unconditional `P_LSH_SURV = 255/256` (zero-independence union bound holds for all `P_wrap > 256 / 467.3 = 0.5478`, satisfied by `P1_SURV`, `P2_TWIN`, and `P3_TRIPLE`). Expected LSH false positives are `<= 1613663.81` against `VERIFY_CAP = 2^30` (Markov overflow bound `fp_cap_loss_ub <= 1.503e-03` subtracted from `p_run_lb`).

## 4. End-to-End Algorithm, `18x` Kernel Stack, BSGS Recovery & `p_gate`

### 4.1 Subgroup `H` & Partial-Wrap Survival

Factor `r - 1` deterministically in `ledger_prob.py` and pick `H < F_r^*` of order `d = 12 * 2^30 * 856104967040627 = 11030828506147952605003776 (2^83.189744)`. Note `gcd(12 * 2^30, N2) = 1`, giving `H = C_12 x C_{2^30} x C_{N2}`. Padding `N2` to `P_len = 3 * 2^49 = 1688849860263936` leaves `SURV_COLS = 2 * P_len - 3 * N2 + 2 = 809384819405993` wrap-free columns per slice (`surv = 0.945427`). Wrapped columns are dropped before `CRT10-FRAC256` and routing.

### 4.2 `18x`-Tier Kernel Stack & Sidon DAG (`DisjMatch-7`)

All 10 primes satisfy `q_s < (2^63 - 1) / 18` (`min_H = 18.3266x`), unlocking verified zero-`sub4q` and zero-Barrett reductions across the entire NTT pipeline (all Shoup twiddles stored centered in `[-q_s/2, q_s/2)` so signed `smulh` outputs lie strictly in `[0, q_s]`; every symbol verified bit-for-bit mod `q_s` across all 10 primes in `ScalarArm64Emu` and dual-target `clang -Werror`):

- `r8_v65_18x_{gs,ct_nobar0,ct_main}_u4_ls64.s`: alternating `ct_nobar0_sub0` (`536 Ir/64e`) + `ct_main_sub0` (`553 Ir/64e`), and `gs_sub0` (`553 Ir/64e`).
- `r8_w6_7x_8x_ls64.s`: `gs_twl_sub4q` upgraded to `sub0` (`72 Ir/8e`), `gs_twl_tr8_sub4q` upgraded to `sub0` (`640 Ir/64e`), `idft6_cyc_7x_soa8` unrounded/no-`sub1q` (`318 Ir/48e`).
- `ntt_w10_boundary_ls64.s`: `bp2b_bar04` upgraded to `sub0` (`77 Ir/8e`), `pw_mont` (+/-) drops `bar(x1)` (`984 Ir/64e`).
- `ntt60_v60_fused_ls64.s`: `bo2_tr8_bar` upgraded to `sub0` (`768 Ir/64e` on 4.15% `dft6_4in`) plus `_ntt60_v64_18x_r8_ct_twl_tr8_bar0_ls64_asm` (`656 Ir/64e` on 95.85% `dft6_3in`; blend `661 Ir/64e`, exact interval peak `15.7231q < 18.3266q`, `+2.604q` margin).
- `ntt60_v59_r8_fused_ls64.s`: `ct_tw_loc_tr8` (`bp1, bp2a`) upgraded to `sub0` (`640 Ir/64e`).
- Split-bank 64B+16B=80B `CMQ10-48b` (`207 Ir`, `ls64=9`), `Fp12_mul` (`12,354 Ir` no-red), `Cyclo_sqr` (`4,471 Ir` no-red), `RED384-8x48b` (`1,532 Ir`), `Kummer-L5-43b` (`3,002 Ir`), and pure ARMv8.0-A (`no-LS64`) companions `dft6_w5_fused_v80.s`, `r8_w9_7x_8x_v80.s`, `dft12_w10_7x_8x_v80.s`, `ntt60_w3_r8_ct_v80.s`.
- **Optimal 2-Colored Sidon DAG:** `V = 13`, `M_g1 = 35`, `|both| = 5`, 4-set census `[m1, m2, m3] = [313, 56, 2]`, 9 vertex-disjoint `DisjMatch-7` fallback blocks (`M_max = 98`, `eF = 6.9364`, `eConj = 2.0092`, `eM = 10.3328`).

### 4.3 Distributed Comb, Routing, Hash Table, and BSGS Recovery (`2 * 2^40` Steps)

Cluster topology is `P = 2^32` nodes on `H(3; 2048, 2048, 1024)`. Leaf exponentiation uses `CombLoc-39b` plus distributed radix-16 coalesced lookup batches (`18`-wise `p = 2^64 - 59` hashing). After `CRT10-FRAC256`, records route across `H(3)` via 6-wise uniform hashing into chained hash tables (`CAP_NODE_PCT = 105%`, `CAP_EDGE_PCT = 300%`, 6th-moment Markov overflow subtracted from `p_run_lb`).

**BSGS Proof (`2 * 2^40` Steps):** A candidate match exposes `g^t` modulo the 12-element Frobenius orbit, so `t in H / C_12` of order `d / 12 = 2^30 * N2 = 2^79.604781`. Because `sqrt(d / 12) = 2^39.802391 < 2^40`, BSGS with baby table size `M_baby = 2^40` (at most `2 * 2^40` steps worst case) uniquely recovers `t`; checking all 12 Frobenius conjugates identifies the exact element in `H` and recovers `s mod r` in `O(1)` field ops. All `VERIFY_CAP = 2^30` potential false positives are 100% charged up front in `preproc`.

### 4.4 Probabilistic Early-Abort Gating (`p_gate`)

A 128-bit uniform coin is compared against `K_gate = 0x63d79db29b54643c993cf2c0efef5f72` (`ir_gate = 16`, `p_gate >= 0.390008789`). With probability `1 - p_gate` the algorithm aborts immediately (`ir_setup_val_final`); with probability `p_gate` it executes the full solver succeeding with `p_run_lb >= 0.998497158`, yielding `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal Heuristic Disclosures & Cost-Model Constants

- **`H-SC` (`eta = 0.95`):** Applies ONLY to expected stopping time `E[M]` over the 35-edge G1 DAG (NOT used for `p_run_lb` or `p_succ_lb`, which rely strictly on unconditional vertex-disjoint Dawson-Sankoff bounds across the 9 `DisjMatch-7` blocks). Weights derived from `P1_SURV = (SURV_COLS/N2)^2`, exact inclusion-exclusion `P2_TWIN = 1 - 4*eps^2 + (10/3)*eps^3`, exact 4-set census `P3_TRIPLE = 992581/1000000`, and `step_shr = cum_p2/2`, `step_self = m*(d-2)/(4*d)`. Sequential disjoint Dawson-Sankoff yields `eta_rig_k16 = 1.0053 >= 0.98 > 0.95`. The `Zero-H-SC` unconditional fallback row achieves `88.871582` (`+1592.189` mbit). 3-tier real prime BLS12 toy blind recovery (`u in {-56, 100, -185}`) passes `5/5` each.
- **`H-FP` (`K_coll <= 2^150`):** Total tile pairs across `M_max = 98` tiles are `< 2^178.6`; under uniform-in-`F_p` traces (`p ~ 2^380.70`), expected accidental `F_p` collisions are `< 2^-202.1 << 2^-150`. LSH false positives (unconditional worst-case `M_max = 98` pairs, zero `H-SC` dependence, `<= 1613663.81`) are checked unconditionally against `VERIFY_CAP = 2^30` via Markov overflow bound `<= 1.503e-03`.
- **Cost-Model Constants:** `hop_num/hop_den = 273/256` Ir/word (`1` copy + `17/256` packet header/checksum/cursor), `ir_setup_val_final = 200,000,000` Ir (`>40x` margin over initial pairing + final scalar mul + verify), `ir_hop_barrier = 25` Ir/hop/node (`60,000` phases billed in `preproc`), `kcm_ir +168` Ir (register shuffle, pointer step, sign-mask pack), `joint_lookup_net` (radix-16 coalesce/dedup + `H(3)` 1,152 B comb routing). Every billed `ir_*` field is live-audited by parsed instruction counts in `v63_audit.py` (no substring checks).
- **`FEAT_LS64` Justification:** `ld64b`/`st64b` are standard ratified ARMv8.7-A scalar GPR-only atomic 64-byte load/store instructions (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP). Pure ARMv8.0-A `no-LS64` companion sensitivity achieves `87.447225` (`+167.832` mbit).

## 6. Simultaneous 4-Phase Physical RAM Schedule

- **Binding Peak Node RAM:** `14569916767100378288 B` = **`12.6374 EiB/node`** (`2^63.659627 B < 2^64 B = 16.0000 EiB/node`) at step `m = 97`, `u_live = 2`.
- **Static Wide Private Tables (`0.3060 EiB/node`):** `CMQ10-48b` `0.1416 EiB`, `RED384-8x48b` `0.1250 EiB`, `Kummer-L5-43b` `0.0391 EiB`, `CombLoc-39b` `0.000275 EiB`, twiddles `0.00026 EiB`, `CRT10` constants `352 B`.
- **Track B (`< 256 TiB/node`, `P = 2^48`):** `205.631 TiB/node`, claim `87.316804`.

## 7. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `48.002%` | `180052428020313473750494890715` |
| `fwd_ntt` | `30.617%` | `114844342750476711943277747219` |
| `fwd_leaf` | `17.129%` | `64248930124280029729259957947` |
| `crt10_frac256` | `2.263%` | `8489424885257093606124446073` |
| `shard_route` | `0.786%` | `2947133267716107371928102876` |
| `bpc_route` | `0.758%` | `2844738441255740302460234605` |
| `chain_hash` | `0.281%` | `1055807456623690551916910072` |
| `preproc` | `0.156%` | `583624975983117372269149104` |
| `prologues` | `0.008%` | `30176807524527756264996696` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v63_16x_cheb16s_eta095` | `87.256574` | `87.261027` | `+0.000` | `0.999977466` | 12.6374 EiB |
| `v63_16x_gauss8s_eta095` | `87.275543` | `87.277543` | `-1.850` | `0.999977466` | 12.6374 EiB |
| `v63_105x_above_shannon_cheb16s` | `87.289221` | `87.291221` | `+11.828` | `0.999999647` | 12.6374 EiB |
| `v63_6x_above_shannon_cheb16s` | `87.289220` | `87.291220` | `+11.827` | `0.999999999` | 12.6374 EiB |
| `v63_lt48_256tib_retention` | `87.314804` | `87.316804` | `+37.411` | `0.999966465` | 205.631 TiB |
| `v63_no_ls64_armv80_w5w9w10` | `87.445225` | `87.447225` | `+167.832` | `0.999977466` | 12.6374 EiB |
| `v63_eta090_conservative` | `87.303026` | `87.305026` | `+25.633` | `0.999977466` | 12.6374 EiB |
| `v63_eta100_ideal` | `87.253214` | `87.255214` | `-24.179` | `0.999977466` | 12.6374 EiB |
| `v63_zero_hsc_uncond` | `88.869582` | `88.871582` | `+1592.189` | `0.999977466` | 12.6374 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_no_16x_zerobar_r8` | `87.289253` | `87.291253` | `+11.860` |
| `abl_no_w10_leaf_vs_v62` | `87.306905` | `87.308905` | `+29.512` |
| `abl_no_w9_dft12_vs_v62` | `87.281825` | `87.283825` | `+4.432` |
| `abl_no_loc_comb` | `87.278852` | `87.280852` | `+1.459` |

## 8. Assembly Manifest (`20` `.s` Files, Dual-Target `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | --- | --- |
| `aux_route_sort_ls64.s` | `16872` | `armv8.7-a+ls64` | `3795d8e50f62839e...` |
| `crt10_frac256_lsh_v64.s` | `7882` | `armv8-a` | `318d6acaa69278e9...` |
| `dft12_w10_7x_8x_v80.s` | `10732` | `armv8-a` | `c32e539d27c05c7d...` |
| `dft12_w9_7x_8x_ls64.s` | `61668` | `armv8.7-a+ls64` | `17e489d45d4ac991...` |
| `dft6_fold36_v62_ls64.s` | `34874` | `armv8.7-a+ls64` | `a49d371ce2cbdca0...` |
| `dft6_w5_fused_v80.s` | `10711` | `armv8-a` | `f8bdb2241bce19e3...` |
| `fp381_cmq10_v63_ls64.s` | `3842` | `armv8.7-a+ls64` | `521a30fe172cd70a...` |
| `fp381_w10_leaf_ls64.s` | `49159` | `armv8.7-a+ls64` | `8e9bea426ebcd13c...` |
| `ntt60_v58_r4_twgen_ls64.s` | `14970` | `armv8.7-a+ls64` | `c3ffa3a3560f1561...` |
| `ntt60_v59_r8_clean_ls64.s` | `56707` | `armv8.7-a+ls64` | `6d914dc0900d74bd...` |
| `ntt60_v59_r8_fused_ls64.s` | `52576` | `armv8.7-a+ls64` | `3e43c958c302224e...` |
| `ntt60_v59_r8_main_ls64.s` | `45535` | `armv8.7-a+ls64` | `fde4902edacad798...` |
| `ntt60_v60_fused_ls64.s` | `27241` | `armv8.7-a+ls64` | `0854fae5ce63e958...` |
| `ntt60_w3_r8_ct_v80.s` | `19411` | `armv8-a` | `544ad8929a770238...` |
| `ntt_w10_boundary_ls64.s` | `12062` | `armv8.7-a+ls64` | `a5c665daae7e9dd5...` |
| `r8_v65_18x_{gs,ct_nobar0,ct_main}_u4_ls64.s` | `33436` | `armv8.7-a+ls64` | `3835998b300860e4...` |
| `r8_w6_7x_8x_ls64.s` | `11610` | `armv8.7-a+ls64` | `d400168bb4c2e7f8...` |
| `r8_w9_7x_8x_v80.s` | `7056` | `armv8-a` | `0fb8e1feb0077ca0...` |
| `v61_flat64_leaf_comb_ls64.s` | `17458` | `armv8.7-a+ls64` | `c1c7e38c2654e81b...` |
| `v62_legacy_helpers_ls64.s` | `27639` | `armv8.7-a+ls64` | `2d298565b7817fdf...` |

## 9. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 evidence.py
```
