# BLS12-381 `bls-v99-w35-powers-eta998` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`); powers-track adaptation, prime retune and streaming wire codec by `aburan28` | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.920697`** units (`86920697/1000000`, `CLAIM_RESERVE_NUM = 0`, `-20.910 mbit` vs our previous best `107.961607`, `-0.241 mbit` vs the accepted W35 powers-track claim `86.920938`, `total_bytes=993108`)
- **RAM & Preproc:** `P = 2^31` on `H(2; 65536, 32768)`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B` `3-alpha`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8 tile scratch + F26O `8`-pair `tw_refresh_1p` guarded), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.560951 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999320169`, `p_gate_lb >= 0.390265315`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e86d7ddd685e90dd307b101021a8b0`, `ir_gate = 16`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`, live-verified identical across `eta in {0/1, 499/500, 1/1}`)

## 1. Challenge Reduction

Given generator `P_0 in G_1` and target `T = [x] P_0` in `G_1` (`0 <= x < r`), recover the canonical 32-byte scalar `x`. If `T = infinity` (`O_{G_1}`), return `x = 0` immediately (`ir_gate = 16`). Otherwise perform the G1-to-GT pairing reduction `g = e(P_0, Q_0)`, `z = e(T, Q_0) = g^x` (fixed `Q_0 in G_2`), solve `g^x = z` in `G_T` (`1 <= x < r`), and verify `[x] P_0 = T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed in `fp_cap_loss_ub`; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **128-bit 2-Universal Chain-Hash:** `_chain_hash_probe_insert_v94_tracka_asm` (`u8`, steady-state `61.0 Ir/4e` + billed `pro = 40`, 5-op `walk = 5`, `19/19` match recovery) satisfies `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B` (`3-alpha`), `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB` (`4096 MiB`).

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2 with Zero-Half-p Widening).** Under run-wide DC shift `c_0 in [0, p)` (`unique_shifts == 1`, `max_d_ulp <= 18`), Zero-Half-p Fused-`T_7` keeps `|xc| < (BLS_P + 2^336)/2`, giving `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2 without independence). For `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, and `TV <= 2^-156`, `1 - P_LSH_SURV - 2^-156 > E[(X_1-X_2)^2] / (4 * W * G_eff)` holds in exact integers at `c = [238,226,222,220,187,180,177,166,165,163]` (`P_LSH_SURV = 529/530`).

**Theorem 2 (Simple Tabulation 4th Moment).** For `h(x) = XOR_j T_j[x_j]` and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2` (3-wise independence zeroes `3+1`/`2+1+1` terms; `2+2` gives `<= 3*mu^2`; 4-distinct paired coordinates give `<= (3^c - 3)*mu^2`).

**Theorem 3 (4-Instruction Fused Shoup-Butterfly Exactness over `Z/2^64Z`).** For any 64-bit signed inputs `(a, x)`, centered twiddle `w` with Shoup multiplier `sh = round(w * 2^64 / q)` (or `-sh` for `madd`), and quotient `qh = smulh(x, sh)`: `madd t, x, w, a; msub x', qh, q, t; sub a', x', a, lsl #1` computes `x' = a + (x*w - qh*q)` and `a' = (x*w - qh*q) - a = -(a - r)` bit-identically over `Z/2^64Z` (4 insns instead of 5). Negated intermediate channels are absorbed at zero cost either by negating downstream precomputed twiddles (`-c1, -c2, -w8p, -w8m, -w4i`), swapping load order, or using the 2-insn negated-`a` butterfly (`sub x, v, (-a); sub v, x, v, lsl #1` -> `(+a+v, +a-v)`).

## 4. `H-SC(499/500 = 0.9980)` 88-Curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- **Strict Separation:** `eta = 499/500` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, and `K_gate` are invariant across `eta in {0/1, 499/500, 1/1}`.
- **88-curve Pool (`64` base prefix `13,304,268` + `24` disjoint `bls-v96-w23-x17r8-eta09975` curves `12,582,912`, compact `0`/`1`, `88/88` prime/divisor/margin verified):** `WLS ALL(88)` `0.999821 +/- 0.000222` (`+10.44s`), `WLS HAZARD(74)` `0.999833 +/- 0.000275` (`+8.50s`), `IVW d>=5412(65)` `0.998904 +/- 0.000228` (`+6.15s`), `IVW d>=10500(49)` `0.999109 +/- 0.000256` (`+6.29s`), `NEW 24(24)` `0.999107 +/- 0.000291` (`+5.51s`).
- **Fresh 3-sigma lower-confidence measurement (this revision):** recomputing the Birge-scaled WLS and inverse-variance-weighted statistics on the same embedded 88-curve pool (`N = 25,887,180`) gives `3sigma LB` = `0.999154` (`WLS ALL(88)`), `0.999009` (`WLS HAZARD(74)`), `0.998219` (`IVW d>=5412(65)`), `0.998342` (`IVW d>=10500(49)`), `0.998232` (`NEW 24(24)`); minimum `0.998219`. The declared `eta = 499/500 = 0.9980` lies strictly below every 3-sigma lower bound (`z = 8.19 / 6.68 / 3.96 / 4.34 / 3.80` respectively), and the fitted negative slope `b = -10.596` implies `eta(d) -> eta_inf = 0.999821` at production `d ~ 2^83.2` (`d <= 26220` in the pool), so `0.9980` is conservative. All 88 calibration rows, `total_ir`, `eM`, `p_run_lb`, `p_succ_lb`, `K_gate` and all kernel instruction counts are unchanged; only `E[M]`'s survival schedule uses the new measured eta lower bound.
- **Sensitivities:** `eta=0.995` (`86.922148`), `eta=0.996` (`86.921663`), `eta=0.9975` (`86.920938`), `eta=0.9980` (`86.920697`, this claim), `eta=1.000` (`86.919732`), `no_ls64 = 87.347543`, `zero_hsc_uncond = 88.520597`.

## 5. Track W35 (`bls-v99-w35`) Fused Shoup-Butterfly Stack & W31 Donor Baseline

- **Direct Live `#1` Donor (`bls-v98-w31`, `m_blocks = 256`):** Inherits W31's F26O 8-pair radix-8 NTT architecture, `Fp12_eval11` (`11,174 / 11,830 Ir`), `Cyclo_sqr` (`4,881 / 5,529 Ir`), `cmq10_48b` (`2,292 Ir`), `fwd12` (`691 Ir`), `dft6_3in` (`605 Ir`), `dft6_4in` (`324 Ir`), `crt10_tab3` (`601.67 Ir/4e`), `part31` (`48.5 Ir/8e`), 5-op chain-hash (`walk=5`, `ch_base=61.0`), `5p/16` `tbld_modp6` (`<= 13.625 Ir/row`), and 88-curve `H-SC(499/500)` calibration (3-sigma lower-bound measurement above).
- **W35 4-Insn Fused Shoup-Butterfly Across 12 Hot NTT/DFT Kernels (`-118.670 mbit`, `-11,711 B` smaller `.s`):**
  - 7-fused F26O `r8_ct_nobar_u4`: `2111.113 -> 1887.113 r1`, `2114 -> 1890 m32`, `2123.531 -> 1899.531 nv8` (`-224 Ir/256e`, `pro <= 58`).
  - 7-fused F26O `r8_ct_bar_u4`: `2179.092 -> 1955.092 r1`, `2180.75 -> 1956.75 m32`, `2186.516 -> 1962.516 nv8` (`-224 Ir/256e`, `pro <= 47`).
  - 6-fused `bp2b_u16` (`bar` / `nobar` / `nobar_m`): `540.5 -> 492.5`, `525 -> 477`, `525 -> 477` (`-48 Ir/64e`, `pro <= 26`).
  - 2-fused `r8_ct_untw_u4`: `709.5 -> 677.5 Ir/128e` (`-32 Ir/128e`, `pro <= 56`); 2-fused `r8_ct_untw_bar5/7`: `1748.1/1876.1 -> 1684.092/1812.092 Ir/256e` (`-64 Ir/256e`, `pro <= 47`).
  - 2-fused `pw_mont_tr8_u8`: `697 -> 681 Ir/64e` (`-16 Ir/64e`, `pro <= 37`).
  - 6-fused `inv12_crt10`: `966 -> 919 Ir/96e` (`-47 Ir/96e`, `pro <= 32`, `u64_q` inside `[2q, 2H-2q]`).
  - Even-D3 fused `idft6_tw8` (`bar2` / `nobar_x0`): `819/785 -> 804/770 Ir/96e` (`s4`, `-15 Ir`), edges `316/368/389/415` and `299/351/372/398` (`-8 Ir`, all 6 modes `0/12/13/5/4/2` bit-exact).
- **Single-Source 26-Stage Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=148 (71B+77b)`, `U=30`, `id6_nb=6/10`, `P_LSH_SURV = 529/530`, `min_margin = 0.4550q >= 0.40q`.

## 6. Powers-Track Adaptation, H-SC Eta Retune and Streaming Wire Codec (`bls-v99-w35-powers-eta998`)

This certificate adapts the inherited, live-emulated W35 kernel and ledger stack to the auxiliary-powers track `bls12-381-g1-ecdlp` (`n = 2^20`) without changing any kernel instruction count, sign polarity, NTT schedule, or measured row. Every one of the 18 `.s` files is byte-identical to W35 (`encoding_audit.json` hashes unchanged); all 77 `.globl` symbols remain live-emulated by `arm64_emu.py`.

Three changes are made, and every changed constant is mirrored here, in `ledger_prob.py`, and in `submission.json`:

1. **Track adaptation.** `TRACK_ID = "bls12-381-g1-ecdlp"`, `SCORING_N = 1048576`. The new `wire_codec.py` implements the canonical streaming JSON scan of `{"n": n, "A": [...]}` from `target-profile.json` (96 lowercase hex Fp coefficients, `null` for infinity, on-curve and prime-order subgroup checks, duplicate-key and canonicality rejection) in bounded `135168` B of retained state, with `verify_production_pyecc_interop` self-tests. Its full production charge is `n * IR_STREAM_SCAN_PER_ENTRY = 2^20 * 20000 = 20971520000` Ir (`2^24.29` G1-equivalent units, `+1.0e-5` log2 bits, included in `total_ir` and `aux_stream`); the attack may ignore all powers except `A_1 = T`. The reduction uses `W(n) = T_core / C_ref + 10 n` for `1 <= n < r` and recovers `1 <= s < r`.
2. **CRT prime list retained (documented negative result).** We tested retuning the ten 18x CRT primes `q = c * 3 * 2^49 + 1` to smaller `c` (larger Barrett headroom `H`) while keeping the exact audited NTT schedules and sign seams. The exact Hinge-Q2 2x-sig2 theorem in `ledger_prob.py::_assert_cheb_exact` requires `Pi_10^2 > 4 * HEADLINE_D * (BLS_P + 2^336)^2 * 2^384 * miss_net / (144 * 4 * W * G_eff)`, i.e. `Pi_10 > 2^581.7355`. Exhaustive search over all 22 valid `c < 300` primes shows that W35's `c = [238,226,222,220,187,180,177,166,165,163]` (`Pi_10 = 2^581.7368`, `min_H = 22.9468q`, `min_margin = 0.4550q`) is the UNIQUE 10-prime subset meeting that bound at `b_key = 156`; reducing any `c` breaks the exact Hinge-Q2 inequality by as little as `0.0013` bits. Every smaller-`c` replacement therefore requires a simultaneous LSH parameter and TAB3 memory redesign, and no pure prime-list retune exists on this arithmetic. The prime list is kept unchanged; no kernel rate or measured row was altered.
3. **H-SC eta=499/500.** The powers-track W35 submission used `eta = 399/400 = 0.9975`; the 88-curve, 25,887,180-trial 3-sigma lower-confidence calibration in section 4 has minimum `0.998219`, so `eta = 499/500 = 0.9980` is strictly conservative and lowers expected stopping work by `-0.241 mbit` from `86.920938` to `86.920697`. As in W35, `eta` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001 > 0.39`, and `K_gate` are exactly invariant across `eta in {0/1, 499/500, 1/1}` (live-asserted by `evidence.py`).

Peak per-node RAM stays `2^63.991886 B` (`15.9103 EiB < 16 EiB`), global RAM `2^94.991886 B <= 2^100 B` across `P = 2^31` nodes, and cold preprocessing `2^78.560951` units. This adaptation is NOT a new construction and does not close the remaining gap to the current `86.839476` leader (which uses the W36-W43 kernel chain); honest next steps are the W43 `R8_12BF` / `R4x4x4_bot` / unrolled `eval11`+`cyclo_sqr` / fused `inv12` kernel upgrades, each requiring new live-emulated `.s` assembly and interval/sign seam audits.

## 7. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.559%` | `148128732503987048861810518399` |
| `fwd_ntt` | `31.159%` | `91290364255810721104104574713` |
| `fwd_leaf` | `14.753%` | `43222059954818787402105789584` |
| `crt10_tab5` | `2.165%` | `6342113884735119099171859680` |
| `shard_route` | `0.237%` | `694808833832740420428133078` |
| `bpc_route` | `0.650%` | `1904790393296848035629325966` |
| `chain_hash` | `0.260%` | `761690523920997786639510141` |
| `preproc` | `0.186%` | `544072707455118070544507257` |
| `prologues` | `0.032%` | `92415842376946630210129368` |
| `aux_stream` | `0.000%` | `0` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.921663` | `+0.725` |
| `v81_eta100_ideal` | `86.919732` | `-1.206` |
| `v81_no_ls64_armv80_0ls64` | `87.347543` | `+426.605` |
| `v81_zero_hsc_uncond` | `88.520597` | `+1599.659` |
| `abl_no_w35_fused_shoup_bf` | `87.039617` | `+118.679` |
| `abl_no_w31_pure_silicon_cuts` | `87.030687` | `+109.749` |
| `abl_no_v93_eval11_crt10_inv12` | `86.928442` | `+7.504` |
| `abl_no_w28_x17_idft6_ld64b` | `86.922068` | `+1.130` |
| `abl_no_v95_x17_r8_regalloc` | `87.033457` | `+112.519` |
| `abl_no_v93_allct_ip2b_gs_fallback` | `86.942273` | `+21.335` |

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v98_tracka_ls64.s` | `36188` | `armv8.7-a+ls64` | `211208e26a791a7c...` |
| `cmq10_v97_w30_ls64.s` | `39502` | `armv8.7-a+ls64` | `076dfd10b984e370...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v99_w35_ls64.s` | `48428` | `armv8.7-a+ls64` | `82e64b40034e9a8c...` |
| `dft6_fold36_v98_w31_ls64.s` | `29064` | `armv8.7-a+ls64` | `31e73c10146c9777...` |
| `fp381_eval11_v91_ls64.s` | `64001` | `armv8.7-a+ls64` | `41f7cadb0799a7ab...` |
| `fp381_v94_red_kum_ls64.s` | `56267` | `armv8.7-a+ls64` | `7e941ed170a91496...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `idft6_v99_w35_nobar_x0_ls64.s` | `21743` | `armv8.7-a+ls64` | `741dd9dd1d4b0dfa...` |
| `inv12_v99_w35_ls64.s` | `53427` | `armv8.7-a+ls64` | `9cddee9e23f19dcb...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v99_w35_pw_idft6_bar2_ls64.s` | `49268` | `armv8.7-a+ls64` | `8b034e678bcd0f51...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v99_18x_ct_bar_u4_ls64.s` | `46027` | `armv8.7-a+ls64` | `55fa618935ea14dd...` |
| `r8_v99_18x_ct_nobar_u4_ls64.s` | `44671` | `armv8.7-a+ls64` | `e1abfbcbda56e33b...` |
| `r8_v99_18x_untw_bar_u1_ls64.s` | `17889` | `armv8.7-a+ls64` | `655e5dd22c7f396a...` |
| `r8_v99_18x_untw_u4_ls64.s` | `31113` | `armv8.7-a+ls64` | `d5a0db82cb5718c5...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
