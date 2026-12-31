# BLS12-381 `bls-v113-sparse-cap` Proof & Audit Certificate (bls12-381-fixed-g1-invert-g2)

- **Dependencies:** direct parent `bls-v112-w58-j0` (`c543a859-d6a6-4b9f-b9c9-63ca5e55520c`), whose declared parent is `bls-v111-w57` by `Oli Freuler` (`odinfree`, `1356aed3-78f9-4e14-a172-7125a4072a0d`) | **Track:** `bls12-381-fixed-g1-invert-g2` (`C_ref = 20000`, `scoring_n = 0`)
- **Declared Claim:** **`<= 2^83.497671809123`** units (`83497671809123/1000000000000`, `CLAIM_RESERVE_NUM = 0`), exact total `273107595297976559742148393962` Ir; the former six-decimal enclosure is `83.497672`. Exact `VERIFY_CAP` retuning saves `4,868,995,284,723,404,605,143` Ir versus `bls-v112-w58-j0`, and the tighter certified rational enclosure strictly undercuts its `83497672/1000000` claim. All 17 assembly kernels and `encoding_audit.json` are byte-identical to the direct parent; its locked historical `release_name: bls-v111-w57` field is provenance, not active V113 metadata. Package `total_bytes=965973`.
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R8x8 scratch; `0` extra RAM), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^75.116843 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999270894`, `p_gate_lb >= 0.390284559`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e9b05b4c3847ec2e1540905e6a3bbd`, `VERIFY_CAP = 2226417352`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`).

## 0. V113 delta and exact enclosure

The attack, kernels, schedule and probability model are inherited from V112. This revision makes three narrow changes. First, exact integer-cap retuning replaces the inherited `2214592512` with `2226417352`; this accounts for both the linear BSGS preprocessing charge and the exact `2^-128`-quantized gate, rather than optimizing only a coarse six-decimal score. The retune changes no table capacity and no algorithmic success condition. Second, `log2_upper_frac` with 48 certified fraction bits is enclosed at scale `10^12`, followed independently by the 256-bit `certify_ratio_pow_le_pow2` check. Thus `2^CLAIM_SCORE >= total_ir/C_ref` as an exact rational inequality; the remaining six-decimal sensitivity tables are explicitly micro-ceiling comparisons. Third, the evidence-only Python parser retains complete fast decode records and sparse raw triples solely for slow-path instructions. Every instruction is still macro-expanded, statically audited and dynamically executed by the same rules; sparse storage does not alter any attack-side work or RAM claim.

## 1. Challenge Reduction

Given fixed `P in G_1` and target `z in G_T`, return `Q in G_2` with `e(P, Q) = z`. If `z = 1`, return `Q = O_{G_2}` immediately (`ir_gate = 16`). Otherwise set `g = e(P, G_2)`, solve `g^s = z` in `G_T` (`1 <= s < r`), compute `Q = [s] G_2`, and verify `e(P, Q) == z` (`ir_setup_val_final = 200,000,000 Ir`, `> 40x` margin).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v108_tracka_asm` (`897/16 = 56.0625 Ir/4e`, `u128`, 64-bit node-pointer linked list, 2-unrolled ping-pong walk `walk = 4` exact, `0` extra RAM): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (Inherited W57 Backward `mp6_sub_row_b` + V113 Exact-Cap Lock + Carried W56 Locks).** (1) **`aux_v109_tracka_ls64.s` (`45,365 B`, `-0.053 mbit`):** In `_tbld_modp6_fill_v108_ls64_asm`, forward `mp6_add_row` executes `11 + 6*(step/p)` instructions/row (paying `cmp x5,x24; b.lo; b.eq` on every row plus 6-limb subtract on carry, billed at `823/64 = 12.859375 Ir/row`). Track W57 replaces the unrolled `Ltmp6_au128` loop for all `step <= p/2` and `n >= 128` with backward **`mp6_sub_row_b`** (`9 + 6*(step/p)` instructions/row, single `b.hs` check, zero `cmp`/`b.eq`), jumping to `x_end = (acc + 128*q*step) mod p` via constant-time 1-`umulh` `(step<<7) mod BLS_P` reduction plus an `O(log q)` binary double-and-add prologue (leaving `[x27] = (acc + n*step) mod p` bit-exact and handling any tail `n & 127` forward via `Ltmp6_at`), while raising the forward-`mp6_sub_row` branch threshold from `23p/64` to `p/2` (`cmp x13,x24,lsr #1; b.hi`). Every `step in [0, p)` therefore runs in `<= 9 + 6*0.50 = 12.00` steady-state loop instructions/row (plus `2/128` loop control). Billing **`193/16 = 12.0625 Ir/row`** (`-0.796875 Ir/row`) conservatively bounds even `n = 512 -> 1024` at `step = p/2 - 1` (`12.052734 Ir/row`), `p/2_hi_low` (`12.037109`), and `p/2 + 1` (`12.037109`), while `23p/64 - 1` measures `11.3203 Ir/row` (`n128 = 1580 <= 1592`) and random `(va, vb)` measures `10.8828 Ir/row` (`-2.0 Ir/row`). (2) **V113 exact `VERIFY_CAP` (`2214592512 -> 2226417352`):** Changes only the explicitly priced worst-case BSGS verification allowance and its exact success-gate probability. The resulting unconditional bounds are `p_run_lb >= 0.999270894`, `p_gate_lb >= 0.390284559`, `p_succ_lb >= 0.390000001 > 0.39`, with `K_gate = 0x63e9b05b4c3847ec2e1540905e6a3bbd`. The exact total falls by `4,868,995,284,723,404,605,143` Ir. (3) **Carried Byte-Identical W56 `.s` Files (16/17):** `inv12_v110` zero-`i12_neg0` + 4 tiers (`853/831/829/813 Ir/96e`), `dft6_fold36_v110` `3in_bar0/nobar` (`502/454 Ir/144e`), `dft12_v110` `fwd12_bar_r0` (`607 Ir/96e`), `r8_v110_untw` `b2/b3/b4s1` (`1420/1484/1548 Ir/256e`), `eval11_v110` E13+E16+E17+E19 (`10,558 / 11,662 Ir`), `r8x8_v110` `bp_perm/pb_perm` + `pw_mont_tr8_perm` (`0` extra Ir, `PERM=[5,1,3,7,2,6,4,0]`), `idft6_v110` (`49923/64`, `47619/64`), plus carried `cmq10_v108`, `crt10_tab5_v109`, `fp381_v109_red_kum`, `r8_v108_18x_12bf`, all 4 `_v80.s` files, and `arm64_emu.py` (Retro #29a). Seam B 64B-aligned `S_R8_12BF` propagation at `HEADLINE_N2 - 3*2^48 = 11,680,036,908,659 === 3 (mod 8)` is live-verified end-to-end at `off_e = 11` and `off_e = 19` (`mode = 0`); `conj_1v` boundary sign fixup is billed programmatically at `conj_bndry_neg_1v = 1,621,295,865,853,379,280 Ir` (`5.94e-12` relative).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999270894`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`83.498880`), `eta=0.996` (`83.498397`), `eta=0.9975` micro-ceiling (`83.497672`), `eta=1.000` (`83.496468`), `no_ls64 = 84.045258`, `zero_hsc_uncond = 85.097267`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 84.045258`; `0.000` primary impact).

## 5. Track W57 (`bls-v111-w57`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **Inherited W57 cuts and V113 cap:** `aux_v109` backward `mp6_sub_row_b` retains the `p/2` threshold and `823/64 -> 193/16` Ir/row bound. V113 independently reprices the complete exact ledger at `VERIFY_CAP = 2226417352`; this does not use the parent's coarse cap optimum or borrow any parent probability constant.
- **Hybrid Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=149`, `U=10`, `id6_nb=10/10`, `min_margin = 0.4331q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.314%` | `137411016086999294919379125607` |
| `fwd_ntt` | `30.940%` | `84499742506953460098581853599` |
| `fwd_leaf` | `15.053%` | `41110025079672241145369076918` |
| `crt10_tab5` | `2.284%` | `6239086357270080719842387188` |
| `shard_route` | `0.254%` | `692477384408044187995034101` |
| `bpc_route` | `0.697%` | `1904884321242014613167532853` |
| `chain_hash` | `0.252%` | `689115692219918395335661519` |
| `preproc` | `0.180%` | `491457137726403527572969914` |
| `prologues` | `0.026%` | `69790731485102134782809180` |
| `aux_stream` | `0.000%` | `0` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `83.498397` | `+0.725` |
| `v81_eta100_ideal` | `83.496468` | `-1.204` |
| `v81_no_ls64_armv80_0ls64` | `84.045258` | `+547.586` |
| `v81_zero_hsc_uncond` | `85.097267` | `+1599.595` |
| `abl_no_w57_all_v111_w56_ref` | `83.497732` | `+0.060` |
| `abl_no_w57_modp6_bwd_v111` | `83.497726` | `+0.054` |
| `abl_no_w57_vcap33_v111` | `83.497678` | `+0.006` |
| `abl_no_w56_all_v110_w54_ref` | `83.500192` | `+2.520` |
| `abl_no_w56_eval11_v110` | `83.497987` | `+0.315` |
| `abl_no_w56_bp2b_perm_v110` | `83.497765` | `+0.093` |
| `abl_no_w56_idft6_v110` | `83.497761` | `+0.089` |
| `abl_no_w54_all_v109_w52_ref` | `83.502304` | `+4.632` |
| `abl_no_w52_all_v108_w50_ref` | `83.504404` | `+6.732` |
| `abl_no_w50_all_v107_w48_ref` | `83.507475` | `+9.803` |
| `abl_no_w48_all_v106_w45_ref` | `83.511564` | `+13.892` |

## 7. Assembly Manifest (`17` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v109_tracka_ls64.s` | `45365` | `armv8.7-a+ls64` | `2691186e9af7bc74...` |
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

## 8. Sparse evidence storage and verification

`SparseAsmInsns` retains the exact compiled stream for all `7,603,152` expanded instructions: `7,393,158` instructions have fast decode records and only the `209,994` slow-path instructions retain raw mnemonic/operand triples. Their sum is checked at runtime, as is the static `667,633`-instruction LS64 census and the four-file zero-LS64 V80 check. Labels, indices, spans, operand validation, SP/alignment checks, callee-saved canaries, instruction counts and all dynamic test vectors are unchanged. Raw source strings are not execution inputs. The parser is explicitly an internal indexed-program interface (`len`, `.fast`, LS64 census and slow-pc access), not a general sequence API; no caller relies on fast-pc indexing, iteration or slicing. This is an evidence-host memory optimization only, not an algorithmic cost reduction. Independently measured Docker `memory.peak` values were `222773248` bytes for quick/default and `222396416` bytes for full/verify, both below `240 MB` and the `256 MiB` cap; both exited zero with `all_ok=true` and `checks_ok=true`.

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
