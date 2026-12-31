# BLS12-381 `bls-v114-w60-dirichlet` Proof & Audit Certificate (bls12-381-fixed-g1-invert-g2)

- **Dependencies:** direct parent `bls-v113-sparse-cap` (`2f365aaa-3cbd-48c6-8d73-047aefd5681a`), inheriting `bls-v112-w58-j0` (`c543a859-d6a6-4b9f-b9c9-63ca5e55520c`) and `bls-v111-w57` (`1356aed3-78f9-4e14-a172-7125a4072a0d`, `odinfree`) | **Track:** `bls12-381-fixed-g1-invert-g2` (`C_ref = 20000`, `scoring_n = 0`)
- **Declared Claim:** **`<= 2^83.497415222495`** units (`83497415222495/1000000000000`, `CLAIM_RESERVE_NUM = 0`), exact total `273059026803700752480590625896` Ir (`-0.256587 mbit` vs direct parent `83.497671809123`). Micro-ceiling: `83.497416`. Package `total_bytes=973373`.
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^74.879172 units` (down from `75.116843`).
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999270894`, `p_gate_lb >= 0.390284559`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e9b05b4c3847ec2e1540905e6a3bbd`, `VERIFY_CAP = 2226417352`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. W60 Delta: Dirichlet-1024 Strided-Sub `_tbld_modp6_fill_v108_ls64_asm`

In `aux_v109_tracka_ls64.s` (`51909 B`, SHA-256 prefix `c8a878402397e6a7...`), the arithmetic progression builder `out[i] = (acc + i*step) mod BLS_P` (leaving `[x27] = (acc + n*step) mod BLS_P` bit-exact) previously ran backward `mp6_sub_row_b` with `s = 1`, paying `9 + 6*(step/p) <= 12.0625 Ir/row` (`193/16`, worst-case at `step = p/2`).

For all `n >= 65536` (`L5_V65_ROWS_NODE = 6,755,399,441,055,744`, `RED384_V81_MAIN_ROWS_NODE = 8,444,249,301,319,680`), **Track W60 applies Dirichlet's Pigeonhole Theorem online in the assembly prologue**:
1. Scan `s = 1..1024` computing `(s * step) mod BLS_P` and choose `(best_s, delta, best_neg)` minimizing `delta = min((s*step)%p, p - (s*step)%p)`. By pigeonhole on 1025 points in `[0, p)`, **`0 <= delta <= floor(p / 1025)` unconditionally for every `step in [0, p)`**.
2. Partition `[0, n)` into `best_s` exact residue classes mod `best_s` (forward with stride `+best_s*64` if `best_neg == 1`, backward from `x_end - step` with stride `-best_s*64` if `best_neg == 0`), stepping each lane by `-delta mod p` and computing `x_end = (acc + n*step) mod p` via `O(log n)` binary double-and-add (zero division hardware instructions; 64-bit binary long division computes `q_div = (n-1)//best_s`, `r_mod = (n-1)%best_s`, and `inv_d = floor(2^64 / (d5+1))` once per call).
3. Inside each lane, verify `x >= (delta << 10)` (emitting `m_safe = 1024` completely branchless rows via `8x` `mp6_nb_u128` at **`8 Ir/row`**: `st64b`, `add x25,x25,x26`, `subs`/`sbcs` x 6), else compute `m_safe = umulh(x5, inv_d)` (or `delta << 6` / `x5` when `d5 == 0`, and `rem` when `delta == 0`). Every wrap period covers `>= 1025` rows, bounding the residual tail + `<= 2` single-row wraps conservatively below `8.2144 Ir/row`.
4. **Honest accounting:** `ir_tbld_modp6` is billed at **`Fraction(33, 4) = 8.25 Ir/row`** (`-3.8125 Ir/row`, `-0.256587 mbit` vs V113), while `red_top_rows_node = 32,768` (`n < 65536`, taking the W57 `mp6_sub_row_b` fallback) is billed separately at `Fraction(193, 16) = 12.0625 Ir/row`. Fixed call-once prologues are raised honestly to **`+ P_proc * 262144`** on both `ir_l5_build` and `ir_red384_build` (worst measured prologue across `s = 987` adversarial `phi`/`p1025p1` steps is `133,298` insns). Worst measured steady-state across `k = 1025..2047` is **`8.153244 Ir/row`** (at `k = 1040`), well under `8.25`.

All 16 other `.s` files are byte-identical to `bls-v113-sparse-cap`. `v110_audit.py` now also directly audits `p//2 - 1` and `p//2 + 1` on the `< 65536` fallback and runs live `n = 65536`/`131072` Dirichlet-1024 checks on a 20 MiB `ScalarArm64Emu` across `zero`, `one`, `p-1`, `p//2 - 1`, `p//2 + 1`, `p - p//1025`, `p - p//1040`, `p - p//1500`, and golden-ratio `phi`.

## 1. Challenge Reduction

Given fixed `P in G_1` and target `z in G_T`, return `Q in G_2` with `e(P, Q) = z`. If `z = 1`, return `Q = O_{G_2}` immediately (`ir_gate = 16`). Otherwise set `g = e(P, G_2)`, solve `g^s = z` in `G_T` (`1 <= s < r`), compute `Q = [s] G_2`, and verify `e(P, Q) == z` (`ir_setup_val_final = 200,000,000 Ir`, `> 40x` margin).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v108_tracka_asm` (`897/16 = 56.0625 Ir/4e`, `u128`, 64-bit node-pointer linked list, 2-unrolled ping-pong walk `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (Carried W56/W57/W58 Locks + Seam B).** Inherited 16/17 byte-identical `.s` files (`inv12_v110`, `dft6_fold36_v110`, `dft12_v110`, `r8_v110_untw`, `eval11_v110`, `r8x8_v110`, `idft6_v110`, `cmq10_v108`, `crt10_tab5_v109`, `fp381_v109_red_kum`, `r8_v108_18x_12bf`, 4 `_v80.s` files) and `arm64_emu.py` (`SparseAsmInsns`). Seam B 64B-aligned `S_R8_12BF` propagation at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified end-to-end at `off_e = 11` and `off_e = 19` (`mode = 0`); `conj_1v` boundary sign fixup is billed programmatically at `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.94e-12` relative). Hybrid DP: `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999270894`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities (micro-ceiling):** `eta=0.995` (`83.498624`), `eta=0.996` (`83.498140`), `eta=0.9975` (`83.497416`), `eta=1.000` (`83.496211`), `no_ls64 = 84.045258`, `zero_hsc_uncond = 85.097182`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 84.045258`; `0.000` primary impact).

## 5. Breakdown & Key Ablations (`m_blocks = 256`)

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.323%` | `137411016086999294919379125607` |
| `fwd_ntt` | `30.946%` | `84499742506953460098581853599` |
| `fwd_leaf` | `15.055%` | `41110025079672241145369076918` |
| `crt10_tab5` | `2.285%` | `6239086357270080719842387188` |
| `shard_route` | `0.254%` | `692477384408044187995034101` |
| `bpc_route` | `0.698%` | `1904884321242014613167532853` |
| `chain_hash` | `0.252%` | `689115692219918395335661519` |
| `preproc` | `0.162%` | `442888643450596266015201848` |
| `prologues` | `0.026%` | `69790731485102134782809180` |
| `aux_stream` | `0.000%` | `0` |

| Key Variant / Ablation | Micro-Ceil | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `83.498140` | `+0.724` |
| `v81_eta100_ideal` | `83.496211` | `-1.205` |
| `v81_no_ls64_armv80_0ls64` | `84.045258` | `+547.842` |
| `v81_zero_hsc_uncond` | `85.097182` | `+1599.766` |
| `abl_no_w60_dirichlet_tbld_v113` | `83.497672` | `+0.256` |
| `abl_no_w57_all_v111_w56_ref` | `83.497732` | `+0.316` |
| `abl_no_w57_modp6_bwd_v111` | `83.497726` | `+0.310` |
| `abl_no_w57_vcap33_v111` | `83.497422` | `+0.006` |
| `abl_no_w56_all_v110_w54_ref` | `83.500192` | `+2.776` |
| `abl_no_w56_eval11_v110` | `83.497730` | `+0.314` |
| `abl_no_w56_bp2b_perm_v110` | `83.497508` | `+0.092` |
| `abl_no_w56_idft6_v110` | `83.497504` | `+0.088` |
| `abl_no_w54_all_v109_w52_ref` | `83.502048` | `+4.632` |
| `abl_no_w52_all_v108_w50_ref` | `83.504404` | `+6.988` |
| `abl_no_w50_all_v107_w48_ref` | `83.507475` | `+10.059` |
| `abl_no_w48_all_v106_w45_ref` | `83.511564` | `+14.148` |

## 6. Sparse Evidence Storage & Assembly Census

`SparseAsmInsns` covers all `7,605,202` expanded instructions (`7,393,653` fast decode records + `211,549` slow raw records; `667,844` LS64 instructions; `0` LS64 in all 4 `_v80.s` files). All 17 `.s` files pass dual-target `clang -Werror -ffixed-x18` (`arm64-apple-macos14` + `aarch64-unknown-linux-gnu`) and `ld -r`.

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```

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
