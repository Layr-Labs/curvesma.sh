# BLS12-381 `bls-v115-eval22-comb` Proof & Audit Certificate (`bls12-381-fixed-g2-invert-g1`)

- **Dependencies:** direct parent `bls-v114-w60-dirichlet` (`c9c00aa8-31b6-4cb6-84d1-1379c73d620d`, `odinfree`), ancestor `bls-v113-w59-vcap` (`f30db928-156f-472d-9925-faa3ca2f2cb5`) | **Track:** `bls12-381-fixed-g2-invert-g1` (`C_ref = 20000`, `scoring_n = 0`)
- **Declared Claim:** **`<= 2^83.494188802760`** units (`83494188802760/1000000000000`, reduced `2087354720069/25000000000`, `CLAIM_RESERVE_NUM = 0`), exact total `272449044367017265092176281041` Ir (`-609,982,436,683,487,388,414,344,855` Ir, `-3.226420 mbit` vs direct parent `83.497415222495`). Micro-ceiling: `83.494189`. Package `total_bytes=985570`.
- **RAM & Preproc:** `P = 2^31`, node `2^63.992359 B` (`18,349,295,190,455,451,744 B = 15.9155 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch, `2,560 B` `eval22` comb entries), global `2^94.992359 B` (`<= 2^100 B`), preproc `2^74.903150 units` (`+0.023978` vs `74.879172`).
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999270894`, `p_gate_lb >= 0.390284559`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e9b05b4c3847ec2e1540905e6a3bbd`, `VERIFY_CAP = 2226417352`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. Wave-2 Delta: Zero-Pack `2,560 B` `eval22` Comb Pre-Evaluation + Zero-`conja` `plan_v115`

Every 4-root chain in `joint_2roots_step_orb` and `bsgs_step` multiplies four comb `Fp12` operands (`3` `eval11` muls/base, `6` per 2-root step). Replacing the `1,152 B` packed layout with a zero-pack, zero-unpack **`2,560 B` (`40` cache lines = `2 * 1,280 B`) `eval22` layout** modifies only 2 of 17 `.s` files (`fp381_eval11_v110_ls64.s` and `aux_v109_tracka_ls64.s`; `15/17` byte-identical to `c9c00aa8`):
1. **Per-root `1,280 B` (`20` lines):** bytes `0..383` (`48 B` stride, `ldp` x 3) hold unflagged `(u0, c0, c1, c5)`; bytes `384..767` (`64 B` stride) hold `u1..u3`; bytes `768..1279` (`64 B` stride) hold `s0..s3`. `e11_eval_l23` writes directly to `dst + 256`; `n_loc_win` replaces `ir_comb_loc_1152b = 127` with `4 Ir` offset arithmetic.
2. **5 new audited `.globl` kernels (inherits exact `163/326` Farkas LP certificate):**
   - `_fp381_eval22_build_v115_ls64_asm`: `1,280 B` entry in `<= 526 Ir` (`eval22_build_ir = 526`).
   - `_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm`: `768 B` x `1,280 B` in `9,806 + w_ab` Ir (max **`10,132 Ir`**, `-426` vs `10,558`).
   - `_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm`: `1,280 B` x `1,280 B` in `9,371 + w_ab` Ir (max **`9,697 Ir`**, `-861` vs `10,558`).
   - `_part_comb_resp2560_v115_ls64_asm`: `40 * 64 B` copy, `ss = 164.0`, `pro = 19.0` (`164.59375 <= 165 Ir/resp`, billed `Fraction(165, 1)`).
   - `_fp381_root4_conj1_plan_v115_asm`: reads stride-24 signs `[x5, #16/#40/#64/#88]` directly (zero shim), orders `preab(r0,r1) -> preb(t0,r2) -> preb(t1,r3)` with `conj_mask in {0,2,4,8,12}` (`<= 2` `fp12_conj_lazy`, zero `conja`; `popcount=1` uses `conj_mask=12`). Live 16/16 hits `> p` on stages `{2,4,8}`, `max_plan = 15`, `max_total = 209 <= 217 Ir`.
3. **Exact accounting:** `comb_elem_bytes: 1,152 -> 2,560` across `loc_comb_bytes_node`, `comb_bytes_node`, `comb_batch_buf`, and `2*cap_comb_edge*comb_elem_bytes` (`+0.0052 EiB`, peak `15.9155 EiB < 16.0 EiB`). `ir_eval22_build = 526` billed on both `ir_dist_comb_build` and `ir_loc_comb_build`; `hop_ir_words(320) = 342` and `ir_part_comb_resp2560 = 165` on lookup and `comb_scatter`.
4. **Wave-1 cleanup:** per-table Dirichlet-1024 prologues `+P_proc * 24 * 262144` (`ir_l5_build`) and `+P_proc * 16 * 262144` (`ir_red384_build`); exact `RED384_V65_MAIN_ROWS_NODE = 7*2^50 + 2^49 = 8,444,249,301,319,680` label; `quick=True` Dirichlet-1024 `131,072`-row sweep trimmed to `("wc_1025", "wc_1040")` (`quick=False` keeps all 6).
5. **Scoped Kill Certificates (T1/T2/T4):** T1 (`191`-bit `3x3` Karatsuba in `eval11`/`cyclo_sqr`): `1,105` vs `1,011 Ir` (`+94 Ir` worse; `/2`, `/5` in `e11_l36` block commutation). T2 (non-bot fused `r8x8` tile): max 4 saves (`434` vs `438`), stride `>= 8` breaks locality, scalar transpose `>= 128 Ir >> 19.09/64e`. T4 (non-Chebyshev `Hinge-Q2`): `miss_cheb = 1/530.9818` vs `1/530`, unreachable `P_LSH_SURV=1` ceiling `-0.9152 mbit < 1.0 mbit`.

## 1. End-to-End Algorithm & Challenge Reduction (`bls12-381-fixed-g2-invert-g1`)

Given fixed `Q in G_2` and target `z in G_T`, return `P in G_1` with `e(P, Q) = z`. If `z = 1`, return `P = O_{G_1}` immediately (`ir_gate = 16`). Otherwise compute `g = e(G_1, Q)` (fixed generator `G_1`), solve `g^s = z` in `G_T subset F_{p^{12}}^*` (`1 <= s < r`), recover `P = [s] G_1`, and verify `e(P, Q) == z`. Optimal Ate pairing (`~2*10^6` Ir) + scalar multiplication (`~3*10^6` Ir) + input/output validation fit inside `ir_setup_val_final = 200,000,000 Ir` (`> 40x` conservative margin, pure `C_ref = 20,000` normalization).

**Complete `G_T` discrete-log pipeline (self-contained, zero parent prose imported):**
1. **Roots & `L24` Collision DAG (`M_g1 = 33`, `M_max = 47`):** Across `m_blocks = 256` sequential blocks, sample public shifts `(a_0, b_0), (a_1, b_1)` and evaluate roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}` using distributed (`n_dist_win`) and local (`n_loc_win`) `2,560 B` `eval22` comb tables built in preprocessing, ordered by `_fp381_root4_conj1_plan_v115_asm` (`<= 2` `fp12_conj_lazy` per 4-root chain) and multiplied via `preab`/`preb` `eval11` (`fp381_eval11_v110_ls64.s`). The `L24` DAG emits `n_orb` orbit-structured leaves per root with zero `scaled_4set_dups`/`scaled_3set_dups` and exact `55` trivial `mu_6` collisions removed/billed.
2. **Kummer `WSD6` Encoding & 10-Prime 3D Partial-Wrap CRT-NTT:** Map each leaf through the 6-fold Frobenius/conjugation Kummer `WSD6` basis (`cmq10_v108_ls64.s`) into `Z/pZ` (via `L2C`, `48b-L5`, `RED384-7x50+T49` lookup tables) and onto `10` 31-bit NTT primes `q_j = c_j * HEADLINE_CRT_STEP + 1` (`c = [238,226,222,220,187,180,177,166,165,163]`). Run forward `dft6 -> dft12 -> r8_untw -> eval11`, pointwise Montgomery multiplication (`ntt_v110_pw_mont_12bf_ls64.s`), and inverse `r8x8_bot -> idft6 -> r8 -> inv12` across `P = 2^31` nodes on a `h_dim = 2` 2D torus/hypercube (`hop_num/hop_den = 273/256` charges `+6.64%` network framing, alignment, and routing overhead over 1-hop word count, plus `60,000 * h_dim * 10 * P` barrier Ir).
3. **`CRT10-FRAC256` Approximate CRT & Hinge-Q2 LSH:** Reconstruct signed differences via `Pi_10^{-1} mod p` approximate CRT (`crt10_tab5_v109_ls64.s`, `960 B` constants, `256`-bit `alpha_j = round(2^256 * q_j^{-1} mod p / p)`), extract a `156`-bit LSH key (`b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`), and route via 3-way simple tabulation `TAB3_B156` (`33/32` record emission).
4. **Chain-Hash & Bounded BSGS Recovery:** Insert routed records into each node's 2-universal linked-list chain hash (`_chain_hash_probe_insert_v108_tracka_asm`, `897/16 Ir/4e`, `2^57` buckets, `0` extra RAM, `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`). Every collision candidate `(u, v)` is verified via bounded baby-step giant-step up to `VERIFY_CAP = 2,226,417,352` (`ir_bsgs_wc = VERIFY_CAP * 2 * 2^40 * bsgs_step`, fully charged in `preproc` with zero amortization). On valid hit, return `P = [s] G_1` after checking `e(P, Q) == z`.

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.306`.
- **Chain-Hash:** `_chain_hash_probe_insert_v108_tracka_asm` (`897/16 = 56.0625 Ir/4e`, `u128`, `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9155 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB` (`24` subtables), `RED384-7x50+T49 = 0.4688 EiB` (`RED384_V65_MAIN_ROWS_NODE = 7*2^50 + 2^49 = 8,444,249,301,319,680`, plus `32,768` top rows), `Pure-R8 = 4 GiB`, `loc_comb = 0.000610 EiB` (`2,560 B` x `2^38`). (`0` extra bytes, `aux_stream = 0`)

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` gives `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2): each approximate CRT term adds `<= 1/2` rounding error (`10` terms) and `2^-256` alpha truncation (`max_d_ulp <= 18 <= G`), so Chebyshev's inequality at `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18` yields `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** For 3-way simple tabulation `TAB3_B156`, independent chunk lookups yield the Patrascu-Thorup 4th-moment bound `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`, bounding `bucket_ovf_ub` via Markov's inequality on the 4th central moment.

**Theorem 3 (Dirichlet-1024, Kernel Suite & Seam B Locks).** `_tbld_modp6_fill_v108_ls64_asm` scans `s = 1..1024` mod `p`: by Dirichlet's pigeonhole principle on `1025` residues in `[0, p)`, `0 <= delta <= floor(p/1025)` holds unconditionally (`delta << 10 < 2^381`, zero overflow). Partitioning `[0, n)` into `best_s` residue-class lanes emits `m_safe = 1024` branchless `8 Ir/row` bursts (`st64b`, `add`, `subs`/`sbcs` x 6) after every wrap (`p - delta >= 1024*delta`), with `umulh` tails and `<= 2` wraps per `>= 1025` rows (`< 8.2144 <= 33/4 = 8.25 Ir/row`, worst measured `8.153244`), while `red_top_rows_node = 32,768` (`n < 65536`) is billed separately at `193/16 = 12.0625 Ir/row` and prologues at `24*262144` (L5) + `16*262144` (RED384) Ir/node (`max` measured `133,298` insns). All 17 `.s` files are GPR-only scalar (`0` NEON/SVE/`x18`, `0` LS64 in all 4 `_v80.s` files). Seam B `S_R8_12BF` at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified; `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.95e-12` relative). Hybrid DP: `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`.

**Unconditional Gate Derivation (`FIX-U`).** Union-bounding LSH miss (`1/530`), `TAB3_B156` overflow tail (Theorem 2), false-positive cap loss (`VERIFY_CAP = 2,226,417,352`), `TV <= 2^-156` (Theorem 1), and trivial `mu_6` collisions (`55`) in pure `Fraction` arithmetic yields `p_run_lb >= 0.999270894`. Startup gate `K_gate = ceil(target * 2^128 / p_run_lb) = 0x63e9b05b4c3847ec2e1540905e6a3bbd` yields `p_gate_lb = 0.390284559`, so `p_succ_lb >= p_gate_lb * p_run_lb >= 0.390000001 > 0.39`.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- **Definition & Scope:** `H-SC(eta)` hypothesizes `eta = E[M_iid] / E[M_L24_DAG] >= 399/400 = 0.9975` across `m_blocks = 256` sequential `L24` blocks on BLS12-381 (`d ~ 2^83.3`). It enters ONLY expected early-stopping work `E[M]` and is excluded from `p_run_lb >= 0.999270894`, `p_gate_lb >= 0.390284559`, `p_succ_lb >= 0.390000001`, and `K_gate = 0x63e9b05b4c3847ec2e1540905e6a3bbd` (invariant across `eta in {0/1, 399/400, 1/1}`).
- **WLS Regression (`L24_HSC_CAL_88CURVES`):** 88 BLS12-family curves (`24` disjoint held-out, `N = 25,887,180` trials, `d <= 26,220`, `triv_55_ok=60/60`). Inverse-variance WLS `eta(d) = eta_inf + b/d` gives `eta_inf = 0.999821`, `slope_b = -10.5962`, `se_raw = 0.000205`, `chi2/dof = 1.1821`, Birge `se_birge = 0.000222` (`birge = 1.0873`, `10.44 sigma` above `0.9975`).
- **Limitations & Extrapolation Risk:** `L24_HSC_CAL_88CURVES` is a hardcoded summary table (raw trial generator omitted from `< 1 MiB` bundle); extrapolating `d <= 26,220 -> 2^83.3` is an unproven heuristic. Unconditional `eta = 0` bound: **`zero_hsc_uncond=85.093824`**.
- **Sensitivities (micro-ceiling):** `eta=0.90` (`83.544108`), `eta=0.95` (`83.517795`), `eta=0.98` (`83.502738`), `eta=0.99` (`83.497832`), `eta=0.995` (`83.495400`), `eta=0.996` (`83.494915`), `eta=0.9975` (`83.494189`), `eta=1.000` (`83.492982`), `no_ls64=84.045258`, `zero_hsc_uncond=85.093824`. Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`, `43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`) is unchanged.

## 5. Breakdown & Key Ablations (`m_blocks = 256`)

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.435%` | `137411016086999294919379125607` |
| `fwd_ntt` | `31.015%` | `84499742506953460098581853599` |
| `fwd_leaf` | `14.863%` | `40493561914271208983165655102` |
| `crt10_tab5` | `2.290%` | `6239086357270080719842387188` |
| `shard_route` | `0.254%` | `692477384408044187995034101` |
| `bpc_route` | `0.699%` | `1904884321242014613167532853` |
| `chain_hash` | `0.253%` | `689115692219918395335661519` |
| `preproc` | `0.165%` | `449369372168141039804278808` |
| `prologues` | `0.026%` | `69790731485102134782809180` |
| `aux_stream` | `0.000%` | `0` |

| Key Variant / Ablation | Micro-Ceil | Delta (mbit) |
| --- | ---: | ---: |
| `abl_no_w61_eval22_comb_v114` | `83.497416` | `+3.227` |
| `abl_no_w60_dirichlet_tbld_v113` | `83.494446` | `+0.257` |
| `abl_no_w57_all_v111_w56_ref` | `83.497732` | `+3.543` |
| `abl_no_w57_modp6_bwd_v111` | `83.494500` | `+0.311` |
| `abl_no_w57_vcap33_v111` | `83.494196` | `+0.007` |
| `abl_no_w56_all_v110_w54_ref` | `83.500192` | `+6.003` |
| `abl_no_w56_eval11_v110` | `83.494264` | `+0.075` |
| `abl_no_w56_bp2b_perm_v110` | `83.494282` | `+0.093` |
| `abl_no_w56_idft6_v110` | `83.494278` | `+0.089` |
| `abl_no_w54_all_v109_w52_ref` | `83.502048` | `+7.859` |
| `abl_no_w52_all_v108_w50_ref` | `83.504404` | `+10.215` |
| `abl_no_w50_all_v107_w48_ref` | `83.507475` | `+13.286` |
| `abl_no_w48_all_v106_w45_ref` | `83.511564` | `+17.375` |
| `v81_no_ls64_armv80_0ls64` | `84.045258` | `+551.069` |
| `v81_zero_hsc_uncond` | `85.093824` | `+1599.635` |

## 6. Sparse Evidence Storage & Assembly Census

`SparseAsmInsns` covers all `7,627,146` expanded instructions (`7,408,972` fast + `218,174` slow raw; `669,171` LS64; `0` LS64 in all 4 `_v80.s` files). All 17 `.s` files pass dual-target `clang -Werror -ffixed-x18` (`arm64-apple-macos14` + `aarch64-unknown-linux-gnu`) and `ld -r`.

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
