# BLS12-381 `bls-v114-w60-dirichlet` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Dependencies:** direct parent `bls-v112-w58` (`b1a9ec7d-c912-4ac2-a298-45cbc1a6c9aa`), inheriting `bls-v111-w57` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.819344`** units (`86819344/1000000`, reduced `5426209/62500`, exact 12-dec ceiling `86.819343322219`, `CLAIM_RESERVE_NUM = 0`). Package `total_bytes=988519`.
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.201100 units`.
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999272288`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e9a7387f3acde0904e5e9ba35cc3d0`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. W60 Delta: Dirichlet-1024 Strided-Sub `_tbld_modp6_fill_v108_ls64_asm`

In `aux_v109_tracka_ls64.s` (`51909 B`, SHA-256 prefix `c8a878402397e6a7...`), `_tbld_modp6_fill_v108_ls64_asm` applies Dirichlet's Pigeonhole Theorem online for all `n >= 65536` (`L5_V65_ROWS_NODE = 6,755,399,441,055,744`, `RED384_V81_MAIN_ROWS_NODE = 8,444,249,301,319,680`), scanning `s = 1..1024` to guarantee `0 <= delta <= floor(p/1025)` and running branchless `8 Ir/row` (`st64b`, `add`, `subs`/`sbcs` x 6) safe bursts of `1024` rows (`x >= delta << 10`), `umulh` residual bursts, and `<= 2` single-row wraps per `>= 1025`-row period. Honest billing: `ir_tbld_modp6 = Fraction(33, 4) = 8.25 Ir/row` (worst measured slope `8.153244 Ir/row` at `k = 1040`; `red_top_rows_node = 32,768` billed separately at `Fraction(193, 16) = 12.0625 Ir/row`; call-once prologues raised to `+ P_proc * 262144` Ir/call, covering max measured `133,298` insns). `v110_audit.py` audits `p//2 - 1` and `p//2 + 1` directly on the `< 65536` fallback and live-executes the Dirichlet-1024 path at `n = 65536`/`131072`. On `g1-ecdlp`/`g1-ecdlp-plain`, this also imports the W57 backward `mp6_sub_row_b` fallback (`823/64 -> 193/16` before Dirichlet `33/4`). All 16 other `.s` files are byte-identical to the parent.

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI). For the complete fixed W57/W58 attack core `K = 273117747742931495898236891092` Ir, the applicability formula is `W(n) = (K + 20,000*n)/2,000` target-group-operation equivalents for `1 <= n < r`; the published bound is exactly `log2(W(2^20)) = 86.81965353345867... <= 86.819654`. The auxiliary-powers scan is charged even though the collision attack itself needs no secret sampling coins.

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed.
- **Chain-Hash:** `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** `|xc| < (BLS_P + 2^336)/2`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.
**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.
**Theorem 3 (Seam B & Hybrid DP).** `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)`, `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.94e-12` relative), `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- **Sensitivities (micro-ceiling):** `eta=0.995` (`86.820552`), `eta=0.996` (`86.820068`), `eta=1.000` (`86.818139`), `no_ls64=87.367187`, `zero_hsc_uncond=88.419109`.

## 5. Breakdown (`m_blocks = 256`)

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.323%` | `137410824364296480407523144535` |
| `fwd_ntt` | `30.946%` | `84499624608698415493219234747` |
| `fwd_leaf` | `15.055%` | `41109967720914948666294968620` |
| `crt10_tab5` | `2.285%` | `6239077652185629909648112673` |
| `shard_route` | `0.254%` | `692476418229061182898473505` |
| `bpc_route` | `0.698%` | `1904881663452406345660948660` |
| `chain_hash` | `0.252%` | `689114730731335990507174648` |
| `preproc` | `0.162%` | `443269926458456599941515247` |
| `prologues` | `0.026%` | `69790634109592857898984893` |
| `aux_stream` | `0.000%` | `20971520000` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v109_tracka_ls64.s` | `51909` | `armv8.7-a+ls64` | `c8a878402397e6a7...` |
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
