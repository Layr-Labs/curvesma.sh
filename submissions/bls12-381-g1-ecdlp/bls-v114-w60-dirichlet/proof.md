# BLS12-381 `bls-v114-w60-dirichlet` Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`, required success `>= 0.39`, zero nonuniform advice)
- **Lineage (declared dependencies; all claims below are self-contained):** derived from `bls-v112-w58` (`b1a9ec7d-c912-4ac2-a298-45cbc1a6c9aa`), importing the W57 backward `mp6_sub_row_b` fallback (`1356aed3-78f9-4e14-a172-7125a4072a0d`), upstream `bls-v110-w56` (`18203347-06b3-44d1-8d83-fd93c42df2b4`), and adding **W60 online Dirichlet-1024 strided-sub** in `aux_v109_tracka_ls64.s`.
- **Declared Claim:** **`<= 2^86.819344`** units (`86819344/1000000`, reduced `5426209/62500`, `CLAIM_RESERVE_NUM = 0`, exact ledger `total_ir = 273059027719084676468672106981` Ir, `log2(total_ir / 2000) = 86.819343322218`). `-0.310000 mbit` below `b1a9ec7d` (`86.819654`) and `-0.309529 mbit` below live comparator `0b75fe6e` (`86.819653529056`). Package `total_bytes=995370`.
- **RAM & Preproc:** `P = 2^31` nodes, peak node RAM `18,343,285,243,846,983,392 B = 15.9103 EiB < 16.0 EiB` (`2^63.991886 B`), global RAM `2^94.991886 B <= 2^100 B`, preprocessing `2^78.201100 units` (fully charged without amortization).
- **Unconditional Gate (`FIX-U`):** `VERIFY_CAP = 133*2^24 = 2,231,369,728`, `p_run_lb >= 0.999272288`, `p_gate_lb >= 0.390284014`, `p_succ_lb >= 0.390000001 > 0.39`, `K_gate = 0x63e9a7387f3acde0904e5e9ba35cc3d0` (`H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. W60 Delta: Online Dirichlet-1024 Strided-Sub `_tbld_modp6_fill_v108_ls64_asm`

In `aux_v109_tracka_ls64.s` (`44,065 B -> 51,909 B`, SHA-256 `c8a878402397e6a7...`, `8,091 B` under the `60,000 B` per-file cap), `_tbld_modp6_fill_v108_ls64_asm(out, n, x0_ptr, step_ptr, p_ptr)` writes the exact 381-bit arithmetic progression `out[i] = (x0 + i*step) mod BLS_P` (`i = 0..n-1`, 64-byte aligned rows, limbs `6..7 = 0`) and updates `*x0_ptr = (x0 + n*step) mod BLS_P` bit-exact. All 16 other `.s` files and `arm64_emu.py` are byte-identical to `b1a9ec7d`.

Prior `b1a9ec7d` billed `ir_tbld_modp6 = Fraction(823, 64) = 12.859375 Ir/row` (`s = 1` forward). This submission restores the W57 backward `mp6_sub_row_b` fallback (`Fraction(193, 16) = 12.0625 Ir/row`, worst case at `step = p/2`) for all `n < 65536`, and activates **online Dirichlet-1024 strided-sub** for all `n >= 65536` (covering both production table builders `L5_V65_ROWS_NODE = 6,755,399,441,055,744` and `RED384_V81_MAIN_ROWS_NODE = 8,444,249,301,319,680`):

1. **Unconditional Pigeonhole Step Reduction (`s = 1..1024`):** Scan `cur = (cur + step) mod p` for `s = 1..1024` (pure `adds/adcs/subs/sbcs/csel`, zero tables, zero step assumptions), picking `(best_s, delta, best_neg)` minimizing `delta = min(cur, p - cur)`. By Dirichlet's pigeonhole principle on `1025` residues in `[0, p)`, **`0 <= delta <= floor(p / 1025)` unconditionally**. Since `p < 2^381`, `delta << 10 < 2^381` never overflows 384 bits.
2. **Exact Residue-Class Lane Decomposition:** Partition `[0, n)` into `best_s` residue classes mod `best_s`: forward with stride `+best_s * 64` when `best_neg == 1`, backward from `x_end - step - t*step` with stride `-best_s * 64` when `best_neg == 0`. `x_end = (x0 + n*step) mod p` uses `O(log n)` binary double-and-add; `q_div`, `r_mod`, and `inv_d = floor(2^64 / (d5 + 1))` use 64-bit shift-subtract binary long division (zero hardware divides).
3. **Branchless `8 Ir/row` Safe Bursts:** While `rem > 0`, test `x >= (delta << 10)`. When true (guaranteed after every wrap since `p - delta >= 1024*delta`), emit `m_safe = 1024` branchless rows via `8x` `mp6_nb_u128` (`st64b`, `add`, `subs`/`sbcs` x 6 = **8 Ir/row**). Else compute `m_safe = umulh(x5, inv_d)` (or `delta << 6` / `x5` for `d5 == 0`, or `rem` for `delta == 0`), run `u128/u64/u16/u1` bursts, and execute `Ldir_wrap1` (conditional `+p`) only when `m_safe == 0`.
4. **Honest Billing & Per-Table Prologues:** Every wrap period covers `>= 1025` rows with `<= 2` residual `Ldir_wrap1` steps (steady-state `< 8.2144 Ir/row`). `ledger.py` bills `ir_tbld_modp6 = Fraction(33, 4) = 8.25 Ir/row` (worst measured slope `8.153244 Ir/row` at `k = 1040`), `red_top_rows_node = 32,768` separately at `Fraction(193, 16) = 12.0625 Ir/row`, and per-table prologues at **`+ P_proc * 24 * 262144`** Ir on `ir_l5_build` and **`+ P_proc * 16 * 262144`** Ir on `ir_red384_build` (max measured prologue `133,298` insns).
5. **Audit Coverage:** `v110_audit.py` audits `p//2 - 1` and `p//2 + 1` directly on the `< 65536` fallback and live-emulates Dirichlet-1024 at `n = 65536` and `131072` (`quick=True`: `zero`, `half_p1`, `wc_1040`, `phi` at `65536` and `wc_1040`, `phi` at `131072`; `quick=False`: all 9 regimes at `65536` and 6 at `131072`).

## 1. End-to-End Algorithm & Challenge Reduction (`bls12-381-g1-ecdlp`)

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM; reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs). Transfer via optimal Ate pairings `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs `C_ref = 20,000`). For the complete W60 attack core `K = 273059027719084676447700586981` Ir, **`W(n) = (K + 20,000*n)/2,000`** for `1 <= n < r`, giving `log2(W(2^20)) = 86.819343322218 <= 86.819344`. The auxiliary-powers scan is charged even though the collision attack needs no secret sampling coins.

- **Two-Stage `G_T` Collision Search:** (1) `L24` collision DAG (`M_g1 = 33`, `M_max = 47`, roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`, `m_blocks = 256`, zero `scaled_4set_dups`/`scaled_3set_dups`, exact `55` trivial `mu_6` collisions billed); (2) Kummer `WSD6` 6-fold Frobenius folding (`cmq10_v108_ls64.s`) + 3D partial-wrap CRT-NTT convolution across 10 primes `q_j = c_j * HEADLINE_CRT_STEP + 1` (`c = [238,226,222,220,187,180,177,166,165,163]`); (3) `CRT10-FRAC256` approximate CRT (`crt10_tab5_v109_ls64.s`, `960 B` constants) + Hinge-Q2 `156`-bit LSH routing via `TAB3_B156` (`33/32` record emission); (4) 2-universal linked-list chain-hash duplicate detection (`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`, `897/16 Ir/4e`, `0` extra RAM) + bounded BSGS candidate recovery up to `VERIFY_CAP = 133*2^24 = 2,231,369,728` checking `[s] G_1 == T`.

## 2. Exact RAM, Preprocessing & Communication Accounting

- **Per-node RAM (`18,343,285,243,846,983,392 B = 15.9103 EiB < 16.0 EiB = 2^64 B`, `2^63.991886 B`; global `2^94.991886 B <= 2^100 B`):** `L2C-48b-Fused-T7 = 0.2500 EiB`, `48b-L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `TAB3_B156 = 4,644,337,115,987,968 B`, `TAB5 = 1,343,225,856 B` (`tab5_gib = 4,325,376.0002 GiB` incl. `TAB3`), `CRT10 = 960 B`, `loc_comb = 0.000275 EiB`, `twid = 0.00049 TiB`, `Pure-R8 = 4 GiB`, `ch_head = 1.0 EiB` (`2^57 * 8 B`), private/routing buffers (`priv_eib = 1.0981 EiB`).
- **Preprocessing (`443,269,926,466,805,593,927,601,508 Ir = 2^78.201100` units, `0.162%` of total):** sums `ir_dist_comb_build + ir_loc_comb_build + ir_twid_build + ir_tab5_build + ir_barriers + ir_bsgs_wc + ir_l2c_build + ir_l5_build (incl. 24*262144*P) + ir_red384_build (incl. 32768*193/16*P + 16*262144*P) + ir_fused_tw_build + ir_ch_zero_build`. Zero amortization.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & Scalar Kernels

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` gives `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `P_LSH_SURV = 529/530`.
**Theorem 2 (Simple Tabulation 4th Moment).** For 3-way simple tabulation `TAB3_B156`, `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`, bounding `bucket_ovf_ub` via 4th-moment Markov.
**Theorem 3 (Complete Scalar ARMv8.7-A `+ls64` Kernel Suite & Seam B Locks).** All 17 `.s` files are GPR-only scalar (zero NEON/SVE, zero `x18`, zero hardware divide, `0` LS64 in all 4 `_v80.s` files): `inv12_v110` (zero-`i12_neg0`, `3bar_srow16`/`1bar10`/`1bar16`/`0bar12`), `dft6_fold36_v110` (`bar0`/`nobar`), `dft12_v110` (`fwd12_bar_r0`) + `r8_v110_untw` (`b2`/`b3`/`b4s1`), `fp381_eval11_v110` (`10,558 / 11,662 Ir`, Farkas `163/326`), `r8x8_v110` (`bp_perm`/`pb_perm`) + `ntt_v110_pw_mont` (`PERM=[5,1,3,7,2,6,4,0]`) + `idft6_v110`, carried W54/W52/`_v80.s` files, `j0_modes[ip2b][1]=0`, Hybrid DP `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`. Seam B: `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)`, `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.94e-12` relative).

## 4. Explicit Heuristic Disclosure: `H-SC(399/400)` & `+ls64`

- **Definition:** `H-SC(eta)` (short-circuit hazard efficiency) states `eta = E[M_iid] / E[M_L24_DAG] >= 399/400 = 0.9975` across `m_blocks = 256` sequential `L24` blocks on production BLS12-381 (`d ~ 2^83.3`). It enters **only** expected early-stopping work `E[M]` and is **excluded** from `p_run_lb`, `p_gate_lb`, `p_succ_lb`, and `K_gate` (identical for `eta in {0, 399/400, 1}`).
- **Empirical Support (`88-curve` Calibration):** `L24_HSC_CAL_88CURVES` in `v108_audit_leaf.py` (`88` curves, `24` disjoint held-out, `N = 25,887,180`, `d <= 26,220`, `triv_55_ok=60/60`) gives inverse-variance WLS `eta(d) = eta_inf + b/d` with `eta_inf = 0.999821`, `slope_b = -10.5962`, `se_raw = 0.000205`, `chi2/dof = 1.1821`, Birge `se_birge = 0.000222` (`10.44 sigma` above `0.9975`).
- **Limitations & Extrapolation Risk:** `L24_HSC_CAL_88CURVES` is a hardcoded summary table (raw trial generator omitted from `< 1 MiB` bundle), and extrapolating `d <= 26,220 -> 2^83.3` is an unproven heuristic. Unconditional `eta = 0` bound: **`zero_hsc_uncond=88.419109`** (`+1.599765` bits).
- **Sensitivities (micro-ceiling):** `eta=0.995` (`86.820552`), `eta=0.996` (`86.820068`), `eta=0.9975` (`86.819344`), `eta=1.000` (`86.818139`), `no_ls64=87.367187` (`+547.843 mbit`, pure ARMv8.0-A 0-LS64 fallback), `zero_hsc_uncond=88.419109`. External dual-target `clang -Werror -ffixed-x18` + `ld -r` checks recorded in `encoding_audit.json`; all 17 `.s` files are live-parsed and emulated in `v110_audit.py`.

## 5. Success-Probability Gate Derivation (`FIX-U`)

Union-bounding LSH loss (`1/530`), `TAB3_B156` overflow tail (Theorem 2), false-positive cap loss (`VERIFY_CAP = 133*2^24`), `TV <= 2^-156` (Theorem 1), and trivial `mu_6` collisions (`55`) in pure `Fraction` arithmetic yields **`p_run_lb >= 0.999272288`**. Startup gate `K_gate = ceil(target * 2^128 / p_run_lb) = 0x63e9a7387f3acde0904e5e9ba35cc3d0` yields `p_gate_lb = 0.390284014`, so **`p_succ_lb >= p_gate_lb * p_run_lb >= 0.390000001 > 0.39`**.

## 6. Breakdown (`m_blocks = 256`)

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.323%` | `137410824364296480407523144535` |
| `fwd_ntt` | `30.946%` | `84499624608698415493219234747` |
| `fwd_leaf` | `15.055%` | `41109967720914948666294968620` |
| `crt10_tab5` | `2.285%` | `6239077652185629909648112673` |
| `shard_route` | `0.254%` | `692476418229061182898473505` |
| `bpc_route` | `0.698%` | `1904881663452406345660948660` |
| `chain_hash` | `0.252%` | `689114730731335990507174648` |
| `preproc` | `0.162%` | `443269926466805593927601508` |
| `prologues` | `0.026%` | `69790634109592857898984893` |
| `aux_stream` | `0.000%` | `20971520000` |

## 7. Assembly Manifest (`17` `.s` Files) & Verification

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

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
