# BLS12-381 `bls-v116-resp2560-exact` Proof & Audit Certificate (`bls12-381-fixed-g1-invert-g2`)

- **Dependencies:** direct parent `bls-v115-eval22-comb` (`c0c559d3-59ee-4d4e-a8fc-e59ed89c9cad`, `odinfree`) | **Author:** `Phoenix0075` (resp2560 exact-billing shave) | **Track:** `bls12-381-fixed-g1-invert-g2` (`C_ref = 20000`, `scoring_n = 0`)
- **Declared Claim:** **`<= 2^83.494184925294`** units (`83494184925294/1000000000000`, reduced `41747092462647/500000000000`, `CLAIM_RESERVE_NUM = 0`), exact total `272448312119007869646448982471` Ir (`-0.003877 mbit` vs direct parent `bls-v115-eval22-comb` `83.494188802760`, delta `-732248009395445727298570` Ir). Micro-ceiling: `83.494185`. Package `total_bytes=983425`.
- **RAM & Preproc:** `P = 2^31`, node `2^63.992359 B` (`18,349,295,190,455,451,744 B = 15.9155 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch, `2,560 B` `eval22` comb entries), global `2^94.992359 B` (`<= 2^100 B`), preproc `2^74.903138 units`.
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999270894`, `p_gate_lb >= 0.390284559`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e9b05b4c3847ec2e1540905e6a3bbd`, `VERIFY_CAP = 2226417352`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. Delta: Exact `resp2560` Billing on Parent `bls-v115-eval22-comb`

Sole functional change vs direct parent: `ir_part_comb_resp2560` in `ledger.py` is billed at its exact audited value `Fraction(5267, 32) = 164.59375 Ir/resp` (`ss = 164.0`, `pro = 19.0`, `164 + 19/32`) instead of the parent's rounded-up `Fraction(165, 1)`. The parent proof itself states this exact value and the audit assert `ss + pro/32 <= ir_part_comb_resp2560` now holds with equality, the same `ss + pro/32` convention already used for `ir_part_comb_resp1152 = Fraction(1209, 16)`. All 17 `.s` kernels and every audit module are byte-identical to the parent; only `ledger.py`, `ledger_prob.py`, `w56_manifest.py`, `proof.md` and `submission.json` differ in the package. Probability gates, RAM and schedule are unchanged (`p_succ_lb >= 0.390000001`, `p_run_lb >= 0.999270894`, `K_gate` unchanged); preprocessing micro-ceiling moves `74.903150 -> 74.903138` because `comb_scatter` charges the same field. Everything below is the parent's method, credited to `odinfree`.

### Parent Wave-2 Delta: Zero-Pack `2,560 B` `eval22` Comb Pre-Evaluation + Zero-`conja` `plan_v115`

In `joint_2roots_step_orb` (and `bsgs_step`), every 4-root chain multiplies four comb-table `Fp12` operands (`3` `eval11` multiplies per base, `6` per 2-root step). Previously each comb entry stored packed `(V_0, V_1)` in `1,152 B` and every multiply re-evaluated `e11_eval_l23` (`u1..u3, s0..s3`) on both `a` and `b`.

**This release stores each comb pair directly in a zero-pack, zero-unpack `2,560 B` layout (`40` cache lines = `2 * 1,280 B`)** across only 2 changed `.s` files (`fp381_eval11_v110_ls64.s` and `aux_v109_tracka_ls64.s`; `15/17` `.s` files byte-identical to `3d73e0fe`):
1. **Per-root `1,280 B` (`20` cache lines) `eval22` layout:**
   - Bytes `0..383` (`6` lines, `48 B` stride, 8 unflagged 6-limb slots): `u0.re, u0.im, c0.re, c0.im, c1.re, c1.im, c5.re, c5.im` (read via `ldp` x 3).
   - Bytes `384..767` (`6` lines, `64 B` stride): `u1..u3` written directly by `e11_eval_l23` into `dst + 256`.
   - Bytes `768..1279` (`8` lines, `64 B` stride): `s0..s3` written directly by `e11_eval_l23` into `dst + 256`.
   - Zero pack/unpack kernels are needed; `n_loc_win` replaces `ir_comb_loc_1152b = 127` with `4 Ir` offset arithmetic (`lsl/lsl/add/add`).
2. **5 new audited `.globl` kernels (zero new Farkas LP required; inherits exact `163/326` baseline certificate):**
   - `_fp381_eval22_build_v115_ls64_asm` (`fp381_eval11_v110_ls64.s`): builds one `1,280 B` slot in `<= 526 Ir` (`eval22_build_ir = 526`).
   - `_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm`: `768 B` `a` x `1,280 B` `b` in exact `9,806 + w_ab` Ir (global max **`10,132 Ir`**, `-426` vs `10,558`).
   - `_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm`: `1,280 B` `a` x `1,280 B` `b` in exact `9,371 + w_ab` Ir (global max **`9,697 Ir`**, `-861` vs `10,558`).
   - `_part_comb_resp2560_v115_ls64_asm` (`aux_v109_tracka_ls64.s`): `40 * 64 B` copy per response, measured `ss = 164.0 Ir/resp`, `pro = 19.0 Ir` (`164 + 19/32 = 164.59375 Ir/resp` billed exactly at `Fraction(5267, 32)`; parent rounded this up to `165`).
   - `_fp381_root4_conj1_plan_v115_asm`: reads stride-24 recode signs at `[x5, #16/#40/#64/#88]` directly (zero caller shim) and orders every 4-root chain as `preab(r0, r1) -> preb(t0, r2) -> preb(t1, r3)` with `conj_mask in {0, 2, 4, 8, 12}` (`<= 2` `fp12_conj_lazy` calls, zero `conja` kernel). For `popcount(m4) == 1`, `conj_mask = 12` executes `conj(conj(p1*p2*p3) * c0) = p1*p2*p3*conj(c0)`. Live 16/16 zero-shim audit hits `> p` before conjugation on all deferred stages `{2, 4, 8}` with `max_plan = 15 Ir` and `max_total = 209 Ir <= 2*84 + 49 = 217 Ir`.
3. **Exact accounting:** `comb_elem_bytes` increases `1,152 -> 2,560` across `loc_comb_bytes_node`, `comb_bytes_node`, `comb_batch_buf`, and `2*cap_comb_edge*comb_elem_bytes` (`+0.0052 EiB`, peak `15.9155 EiB < 16.0 EiB`). `ir_dist_comb_build` and `ir_loc_comb_build` both charge `ir_eval22_build = 526` per `1,280 B` entry (`preproc: 74.879172 -> 74.903138`). `hop_ir_words(2560 // 8 = 320) = 342` and `ir_part_comb_resp2560 = 5267/32` are billed on both lookup and `comb_scatter`.
4. **Wave-1 minor-note cleanup:**
   - Exact per-table Dirichlet-1024 prologues in `ledger.py`: `+P_proc * 24 * 262144` on `ir_l5_build` (`24` subtables) and `+P_proc * 16 * 262144` on `ir_red384_build` (`15` main + `1` top subtable), delta `+8,349,005,635,035,318 Ir` vs `bls-v114-w60-dirichlet` (`0.000000 mbit`).
   - Exact `RED384_V65_MAIN_ROWS_NODE = 7*2^50 + 2^49 = 8,444,249,301,319,680` label below (fixing prior stale prose).
   - `quick=True` Dirichlet-1024 `131,072`-row sweep trimmed to `("wc_1025", "wc_1040")` (`quick=False` keeps all 6).
5. **Scoped Kill Certificates (Targets 1, 2, 4 -- do not re-open):**
   - **T1 (`191`-bit `3x3` Karatsuba in `eval11`/`cyclo_sqr`):** Live bit-exact `c1a + c1b` prototype passed 20/20 at `1,105 Ir` vs baseline `1,011 Ir` (`+94 Ir` worse). Exact `/2` (`114` `extr #1`) and `/5` (`4` divisions) inside `e11_l36` prevent `(z0, z1, z2)` commutation past `l36`; `cyclo_sqr_red8` ratio `18 -> 12` (`1.5:1`) is strictly worse.
   - **T2 (non-bot fused `r8x8` tile):** DP proves max 4 saves (`20 ld64b + 20 st64b` minimal) on 12-bf radix-8 (`s12_nb_p = 438`, `r88_up1..4 = 434`, `r88_lo = 412`). Stride `>= 8` destroys cache-line locality; scalar 8x8 transpose costs `>= 128 Ir >> 19.09 Ir/64e`.
   - **T4 (non-Chebyshev `Hinge-Q2`):** `miss_cheb = 1/530.9818` vs `1 - P_LSH_SURV = 1/530`; even the unreachable `P_LSH_SURV = 1` ceiling is `-0.9152 mbit < 1.0 mbit`, and orbit terms lack an independence proof.

## 1. Challenge Reduction

Given fixed `P in G_1` and target `z in G_T`, return `Q in G_2` with `e(P, Q) = z`. If `z = 1`, return `Q = O_{G_2}` (`ir_gate = 16`). Otherwise set `g = e(P, G_2)`, solve `g^s = z` in `G_T` (`1 <= s < r`), compute `Q = [s] G_2`, and verify `e(P, Q) == z` (`ir_setup_val_final = 200,000,000 Ir`).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v108_tracka_asm` (`897/16 = 56.0625 Ir/4e`, `u128`, 64-bit pointer list, `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9155 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB` (`24` subtables), `RED384-7x50+T49 = 0.4688 EiB` (`RED384_V65_MAIN_ROWS_NODE = 7*2^50 + 2^49 = 8,444,249,301,319,680`, plus `32,768` top rows), `Pure-R8 = 4 GiB`, `loc_comb = 0.000610 EiB` (`2,560 B` x `2^38`).

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (Dirichlet-1024 + Carried Seam B Locks).** `_tbld_modp6_fill_v108_ls64_asm` runs online Dirichlet-1024 strided-sub (`delta <= floor(p/1025)`) for `n >= 65536` at `Fraction(33, 4) = 8.25 Ir/row` (worst steady-state `8.153244`), while `red_top_rows_node = 32,768` stays billed at `193/16 = 12.0625 Ir/row`. Seam B 64B-aligned `S_R8_12BF` propagation at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified; `conj_1v` boundary sign fixup is billed programmatically at `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.95e-12` relative). Hybrid DP: `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- **WLS / `H-SC` disclosure:** `eta = 399/400` is calibrated empirically from the 88-curve `L24` campaign (`N = 25,887,180` trials, `triv_55_ok=60/60`) and enters ONLY `E[M]`; `p_run_lb >= 0.999270894`, `p_succ_lb >= 0.390000001`, and `K_gate` are invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities (micro-ceiling):** `eta=0.995` (`83.495396`), `eta=0.996` (`83.494912`), `eta=0.9975` (`83.494185`), `eta=1.000` (`83.492978`), `no_ls64 = 84.045258`, `zero_hsc_uncond = 85.093820`. Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 84.045258`).

## 5. Breakdown & Key Ablations (`m_blocks = 256`)

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.436%` | `137411016086999294919379125607` |
| `fwd_ntt` | `31.015%` | `84499742506953460098581853599` |
| `fwd_leaf` | `14.863%` | `40492844262157820121510005019` |
| `crt10_tab5` | `2.290%` | `6239086357270080719842387188` |
| `shard_route` | `0.254%` | `692477384408044187995034101` |
| `bpc_route` | `0.699%` | `1904884321242014613167532853` |
| `chain_hash` | `0.253%` | `689115692219918395335661519` |
| `preproc` | `0.165%` | `449354776272134455732630322` |
| `prologues` | `0.026%` | `69790731485102134782809180` |
| `aux_stream` | `0.000%` | `0` |

| Key Variant / Ablation | Micro-Ceil | Delta (mbit) |
| --- | ---: | ---: |
| `abl_no_w61_eval22_comb_v114` | `83.497416` | `+3.231` |
| `abl_no_w60_dirichlet_tbld_v113` | `83.494443` | `+0.258` |
| `abl_no_w57_all_v111_w56_ref` | `83.497732` | `+3.547` |
| `abl_no_w57_modp6_bwd_v111` | `83.494496` | `+0.311` |
| `abl_no_w57_vcap33_v111` | `83.494193` | `+0.008` |
| `abl_no_w56_all_v110_w54_ref` | `83.500192` | `+6.007` |
| `abl_no_w56_eval11_v110` | `83.494260` | `+0.075` |
| `abl_no_w56_bp2b_perm_v110` | `83.494278` | `+0.093` |
| `abl_no_w56_idft6_v110` | `83.494278` | `+0.089` |
| `abl_no_w54_all_v109_w52_ref` | `83.502048` | `+7.863` |
| `abl_no_w52_all_v108_w50_ref` | `83.504404` | `+10.219` |
| `abl_no_w50_all_v107_w48_ref` | `83.507475` | `+13.290` |
| `abl_no_w48_all_v106_w45_ref` | `83.511564` | `+17.379` |
| `v81_no_ls64_armv80_0ls64` | `84.045258` | `+551.073` |
| `v81_zero_hsc_uncond` | `85.093820` | `+1599.635` |

## 6. Sparse Evidence Storage & Assembly Census

`SparseAsmInsns` covers all `7,627,146` expanded instructions (`7,408,972` fast decode records + `218,174` slow raw records; `669,171` LS64 instructions; `0` LS64 in all 4 `_v80.s` files). All 17 `.s` files pass dual-target `clang -Werror -ffixed-x18` (`arm64-apple-macos14` + `aarch64-unknown-linux-gnu`) and `ld -r`.

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v109_tracka_ls64.s` | `55092` | `armv8.7-a+ls64` | `d5100edfa1e94af8...` |
| `cmq10_v108_ls64.s` | `15692` | `armv8.7-a+ls64` | `c688793a2ac981f9...` |
| `crt10_tab5_v109_ls64.s` | `33645` | `armv8.7-a+ls64` | `43d65d644a80256f...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v110_ls64.s` | `12361` | `armv8.7-a+ls64` | `3b4e6941754aaea5...` |
| `dft6_fold36_v110_ls64.s` | `30080` | `armv8.7-a+ls64` | `c16acc3032a62746...` |
| `fp381_eval11_v110_ls64.s` | `50513` | `armv8.7-a+ls64` | `937d3ab83ae0b398...` |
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
