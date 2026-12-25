# Multiplicative-Shift Cyclic Cross-Correlation Wave-6 Engine (`bls-v58-stacked`) on BLS12-381 (`bls12-381-g1-ecdlp`)

## 1. Executive Summary & Certified Headline Claim

We promote **`TRACK_B_D209_LINF_PRIMARY`** on a `P = 2^48`-processor `H(4, 4096)` flat-64 scalar ARMv8.7-A (`+ls64`) engine for **`bls12-381-g1-ecdlp`** (G1 ECDLP with n = 2^20 Auxiliary Powers (Exact W(n) = T_exp + 20,000*n Ir) -- **FIRST SUB-`88.00` G1-ECDLP**), with **zero nonuniform advice**, **zero passive-wire lookup triggers**, **zero `>64-bit` shared ROMs**, **zero Boros-Prekopa (`use_m4_bp = False`)**, **zero `L2` assumptions on the primary claim (100% deterministic `L_inf`)**, and **84 live-audited scalar symbols across 15 consolidated `.s` files** (every file `<= 46,754 B <= 65,536 B`):

1. **`V58-DIV-D209-3` + `R8` Main/Special/Fused + `DFT_19/11/12/3`:** `d = 12 * 19 * 11 * 2^29 * 125527 * 52437899` (`log2(d) = 82.874066`), `P_len = 3 * 2^42 = 3 * 2^15 * 2^15 * 2^12` (`14` deterministic `L_inf` primes `q_s = c_s * 627 * 2^42 + 1` with `2^63/q_s >= 5.9515x`; `11x 6x`-tier + `3x 5x`-tier `c in {562, 561, 560}`). SoA8 `R8` (`6x`/`5x` CT/GS/UNTW with exact `1/12 untw + 11/12 tw` Frobenius Stage-0 `bo1`/`io1` billing + `PW_R8_GS_TW_LOC` `119 Ir/8e` + `R8_CT_PRUNED` `344 Ir/64e` + `DFT_3_safe` `167 Ir/24e` + `DFT_12` `1,006 Ir/96e` + Karatsuba `DFT_11` `2,282 Ir/88e` + SoA8 `DFT_19` `4,697 Ir/152e`) cut NTT work while preserving true asymmetric `smulh`-floor + exact Shoup rounding error (`+-|iv|/(4H)`) margins (`min_margin_all14_q >= +0.2034q` on `c=545`, `pw_lim <= 0.9482q` on `c=532`; Side-B runs `shoup_scale` after `DFT_3_safe` before `PW_R8_GS_TW_LOC`).
2. **`V58-CRT14-P191-NOTBL` (`725 Ir` LS64 / `818 Ir` v8.0-A, `0 B P191_TBL`!):** Eliminates the entire `1.500 TiB/node` `P191_TBL` via inline `u = (x_0 + r * x_1) mod P191` and full affine `w = (s * u + delta) mod P191` inside `crt14_p191_v58_notbl_ls64.s` (genuinely 6-wise independent!), backed by unbarretted linear `L3a_v58` (`inv_pi[s]` folded into NTT prescale; `[-2.35q, +2.35q]`, `4.211 TiB/node`, strictly covering `2.3222q` worst-case `IDFT_12` exit on all 14 primes; 128-bit Q64.64 cold builder `40 Ir/row`), packed `frac_q` in word 6, `T_red[top8]`, and exact Knuth-5 depressed quintic (`1/Pr[E] = 2*P191^2/(P191^2-1)` applied to ALL `h_191` bounds!).
3. **`V58-KARAT-LEAF` (`7,053 Ir` `cyclo_sqr`, `16,932 Ir` `fp12_lazy_mul`, `4,774 Ir` `Kummer14`, `368 Ir` `cmq14`):** Fully scalar flat-64 Karatsuba `Fp2/Fp6` (`646 Ir` `fp2_mul_lazy`, `91/569 Ir` `fp6_karat`) + `v58` `cmq14` (`368 Ir`) + audited `576B/1728B` LS64 ckpt copies (`70/120 Ir`) and `4,096 B/orb` Side-B frontier, with 100% call-inclusive billing (`em.run(pc=0)/n`).
4. **`V57-DFULL-MIRROR` + Zero-`H-SC`/Zero-`d_full`/Zero-BP4 `p_run`:** Exact shared-vertex `d^3/2` and Klein-4 Burnside `d^2*(d-2)/4` involutions apply ONLY to `H-SC` early-stopping `s_m`; `p_run_lb`, `K_gate`, and `p_succ_lb` remain **100% Zero-`H-SC`, Zero-`d_full`, and Zero-BP4** via `K_{9,7}(45)` direct `F_r` Rank-2 + `7x DisjMatch-7`.
5. **All `t10c`/`t10g`/`t10k` Immunity Gates Enforced:** True asymmetric `smulh`-floor + `delta_mu` proof across all 14 primes, contiguous zero-shim `19 x 11 x 12` & `FWD->PW->INV->SHRINK->L3a_v58->notbl-P191` chaining, `extr [48..86]` node-disjoint `chain_hash`, 100% live-wired `ir_*` check, strictly outward-floored `p_cov_uncond < 1.0`, Side-A `2^c` & `2^c/p_e` coset distinctness, and `C_REF`-parameterized wording.

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-g1-ecdlp` | G1 scalar-arithmetic units (C = 2,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`87.980271`** (`87980271/1000000`) | Exact UB `87.978271` + `2.00e-3` b reserve (`-52.676` mbit vs `v57` `88.032947`; `-194.622` mbit vs `v56` `88.174893`) |
| **Total gated expected instructions `E[W]`** | `609,717,317,517,136,184,523,774,550,512` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `609,717,317,517,136,184,502,803,030,512` | `Equals E[W] - 20,000*n Ir` |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` (**Zero-`H-SC` / Zero-`d_full` / Zero-BP4**, qualified by `H-FP`) |
| **Ungated run success probability `p_run`** | `>= 0.999877409` | **Zero-`H-SC` / Zero-`d_full` / Zero-BP4**: `G1` `D_root_strict = 40` + `7x DisjMatch-7` + `P191` Markov + `2x` Knuth-5 cond |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390047817` | `K_gate = 0x63da2c7a96e167004b9eee6766b8fc68` |
| **Peak global RAM (`P = 2^48` nodes)** | **`<= 2^95.401416 B`** | Includes `11.439 TiB/node` private tables (`4.211 TiB` `L3a_v58` + **`0 B` `P191_TBL`**) + `chain_hash` + checkpoints |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`169.063 TiB/node` (`<= 2^47.401416 B`)** | `Phase 3 (Inverse tile)` at tile `93` (`> 86.9 TiB/node` headroom below `256 TiB`) |
| **Cold preprocessing (full ungated build)** | **`<= 2^80.522912` units** | Includes 100% of `2^91.4638 Ir` private builds (`L3a_v58` @ `40 Ir/row`; `P191_TBL` build = `0 Ir`) |
| **Nonuniform advice** | **`0 B`** | Online construction from public `(p, r, u_bls)` |
| **Track A (`d_209_3`, `use_full_deff = False`, zero-`d_full`)** | **`88.112234`** | Exact UB (`169.063 TiB/node`), zero probability-model change vs `v56` |
| **Ultra-conservative `eta = 0.90` (`+ls64`)** | **`88.006287`** | Exact UB on `TRACK_B_D209_LINF_PRIMARY` |
| **Pure ARMv8.0-A (`no-LS64`) audited `v58`** | **`88.245091`** | Sub-`88.33` pure ARMv8.0-A (`818 Ir` notbl-P191 + audited v8.0-A kernels) |
| **100% Zero-`H-SC` Unconditional (`H-FP` only, `d_209_3`)** | **`88.628741`** | Exact UB (`169.063 TiB/node`) |
| **Deterministic Cauchy-Schwarz `L2_CS` note (not primary)** | **`87.974162`** | All-`6x` 14-prime `L2_CS` variant (`168.886 TiB/node`); primary remains strict `L_inf` |

### 1.1 Track-Specific Reduction: G1 ECDLP with Auxiliary Powers & Exact `W(n)` Accounting

Given streaming canonical JSON `(n, [A_1, ..., A_n], T)` with `A_k = [s^k]P_0` and `T = [s]P_0` (`n = 2^20`):
1. Stream-validate all `n` auxiliary powers in O(1) heap (`wire_codec.py`), billing exact `20,000 * n` Ir before the `FIX-U` gate (`W(n) = T_exp + 20,000 * n`).
2. Certify Cheon (2006) negative bounds (`r + 1 = 2 * 2437 * 242243 * C_225` has zero factors `<= 2^20`; Cheon requires `>= 118.4285` bits on `r - 1` and `>= 118.9855` bits on `r + 1`, > 30 bits slower).
3. Compute `g = e(P_0, Q_0)`, `z = e(T, Q_0) = g^s`, recover `s`, verify `[s]P_0 == T`, and emit canonical JSON.

---

## 2. Architecture: Audited Scalar ARMv8.7-A (`+ls64`) Kernels & Private-RAM Billing

### 2.1 Audited V58 Kernel Suite (46 V54-V58 + 3 V52 + 35 Base = 84 Active Symbols across 15 `.s` Files, Every File `<= 46,754 B`)

| Lever | Symbol | Dynamic `Ir` (LS64) | `ls64` | Pure v8.0-A | Notes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| V58-NOTBL | `_explicit_crt14_p191_v58_notbl_ls64_asm` | `725` | `31` | `818` | Unbarretted linear `L3a_v58` (`[-2.35q,+2.35q]`) + `0 B P191_TBL` inline `u=x0+r*x1` + affine `w=s*u+delta` + Knuth-5 (`1 sqr + 2 mul`) |
| V58-NOTBL | `_tbld_l3a_packq_v58_step_asm` | `40/row` | `0` | `40/row` | 128-bit Q64.64 cold builder for `4.211 TiB/node` linear `L3a_v58` (`inv_pi` folded in NTT prescale) |
| V58-R8-MAIN | `_ntt60_v58_{6x,5x}_r8_{ct,gs}_ls64_asm` | `573/590`, `571/588` | `40` | `+120` | SoA8 `6x/5x` radix-8 CT/GS per 64e (`grp=10`, `pro=37`; `3x 5x` + `11x 6x`) |
| V58-R8-SPEC | `_ntt60_v58_r8_ct_pruned_ls64_asm`, `_ntt60_v58_{6x,5x}_r8_{ct,gs}_untw_ls64_asm` | `344`, `379/396` | `33, 40` | `443, +120` | Pruned Stage-0 R8 CT (explicit entry Barrett `<= 1.00q`) + untwisted R8 CT/GS (`grp=10`, `pro=37`) |
| V58-R8-FUSED | `_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm`, `_ntt60_v58_{6x,5x}_r8_{ct,gs}_tw_loc_ls64_asm` | `119/8e +26`, `73-75/8e` | `5, 4` | `134, +12` | Fused `PW + R8_GS + TW_LOC` (Side-B `shoup_scale` with true `+-|iv|/(4H)` error -> `pw_lim <= 0.9482q`) |
| V58-DFT3/12 | `_ntt60_v58_dft3_soa8_safe_ls64_asm`, `_ntt60_v58_dft12_soa8_6x_ls64_asm` | `167/24e +25`, `1,006/96e +28` | `8, 32` | `191/24e, 128/12e` | Safe `DFT_3` (all 14 primes) + fast Good-Thomas `DFT_12` (worst exit `2.3222q < 2.35q` `L3a_v58`) |
| V58-DFT11/19 | `_ntt60_v58_dft11_soa8_karat_ls64_asm`, `_ntt60_v58_dft19_soa8_ls64_asm` | `2,282/88e`, `4,697/152e` | `150, 260` | `332/11e, 823/19e` | Karatsuba `2x5` `DFT_11` (`exits <= 1.01q`) + Rader `DFT_19` (`exits <= 1.01q`, `0-ls64` v8.0-A variants) |
| V58-LEAF | `_v58_fp2_sqr_9x_lazy12_asm`, `_fp381_fp2_mul_lazy_v58_asm`, `_v58_kummer_mul_const_ls64_asm`, `_fp381_cmq14_v58_fast_ls64_asm` | `7,053`, `16,932`, `4,774`, `368` | `0, 0, 18, 27` | `same, same, +54/mul, 449` | Karatsuba `Fp2/Fp6` (`646`/`91`/`569`) + `v58` `cmq14` + Kummer14, 100% call-inclusive |
| V58-CH/CKPT | `_chain_hash_{probe_insert,tag167_cmp,zero_heads}_v56*`, `_v56_ckpt_576b_copy_ls64_asm`, `_v58_preeval_1728b_copy_ls64_asm`, `_part_comb_resp640_s0` | `19+8/w`, `18`, `2.50`, `35/120`, `57/el` | `0,0,1,18,54,20` | `19+8/w`, `18`, `5.50`, `89/282`, `117/el` | `extr [48..86]` node-disjoint bucket + 42b shard idx + `18 Ir` 167b cmp + audited `576B/1728B` copies |

### 2.2 Private-RAM Table Geometry & 100% Charged Cold Build (`< 2^48 B/node`, `0 B P191_TBL`!)

| Table | Rows / Pairs per Node | Bytes / Node | Cold Builder Ir / Node |
| --- | ---: | ---: | ---: |
| L2c (`cmq14`) | `12,889,096,192` | `1,649,804,312,576` | `1,250,242,330,624` |
| **L3a_v58 (`[-2.35q,+2.35q]` + packed `frac_q`)** | **`72,347,741,000`** | **`4,630,255,424,000` (`4.211 TiB`)** | **`2,893,909,640,000`** |
| L5 (`Kummer14`) | `4,053,799,200` | `259,443,148,800` | `162,151,968,000` |
| S5 (`RED384`) | `48,308,238,209` | `3,091,727,245,376` | `1,932,329,528,360` |
| V58 (`V58_FUSED_TW` `d_209_3`) | `184,159,109,120` | `2,946,545,745,920` | `5,893,091,491,840` |
| **V58 (`P191_TBL` eliminated!)** | **`0`** | **`0` (`0.000 TiB`)** | **`0`** |
| **Total Private RAM** | - | **`12,577,775,876,672` (`11.439 TiB`)** | **`12,131,724,958,824`** |

---

## 3. Exact Mathematical Proofs: Zero-Table `u191` Knuth-5 Conditioning, `d_209_3` Primes, & `V57-DFULL-MIRROR`

### 3.1 Zero-Table `u191` + Knuth-5 Depressed Quintic Exact Conditioning Proof (`V58-CRT14-P191-NOTBL`)

For `P191 = 2^191 - 19`, `P191 - 1 = 4 * (2^189 - 5) == 3 (mod 5)`, so **`gcd(5, P191 - 1) = 1`** and `u |-> u^5` is an exact bijection on `F_{P191}^*`. Eliminating `P191_TBL` (`1.500 TiB/node` -> `0 B`), `crt14_p191_v58_notbl_ls64.s` splits the canonical 381-bit residue `X = x_0 + 2^190 * x_1` (`x_0 < 2^190`, `x_1 < 2^191`), computes the 2-wise universal projection `u = (x_0 + r * x_1) mod P191` (random `r in F_{P191}^*`), applies the full affine map **`w = (s * u + delta) mod P191`** directly in ASM (making `h(u) = sum_{j=0}^5 c_j u^j mod P191` genuinely 6-wise independent!), and evaluates Knuth's depressed quintic in **1 squaring + 2 multiplications**:
`w2 = w^2; q1 = (w2 + alpha_1) * w + alpha_2; h(u) = (w2 + alpha_3) * q1 + alpha_4 (mod P191)`.

For fixed `c_5 != 0, c_4, c_2`, `(c_3, c_1) |-> (b_3, b_1)` is an upper-triangular bijection on `F_{P191}^2` with Jacobian determinant `s^{-4} != 0`, so `Delta = b_3^2 - 4*b_1` is uniform on `F_{P191}` with `(P191 + 1)/2` quadratic residues (including `0`). Thus **`Pr[E] = (P191^2 - 1) / (2 * P191^2)` EXACTLY** (verified exhaustively in `v58_audit.py` over `p in {19, 29, 59, 79}`, including full `19^4 = 130,321` 4D enumeration). By rejection sampling from `E`, every non-negative tail or expectation bound on `h_191` is strictly upper-bounded by multiplying the unconditioned `k=6`-wise bound by **`1 / Pr[E] = 2 * P191^2 / (P191^2 - 1)`** (`p_node_ovf_1`, `p_edge_ovf_1`, `exp_fp_hash`, and `scan_per_prior_frac`).

### 3.2 `V58-DIV-D209-3`: Optimal 14-Prime `L_inf` Set & Asymmetric `smulh`-Floor + `delta_mu` Proof

All 14 primes `q_s = c_s * 627 * 2^42 + 1` satisfy `Pi_14 = 2^843.5398 > (1/2) * d * (p - 1)^2 + 1 = 2^843.2754` (`+0.2644` b headroom; `11x 6x`-tier + `3x 5x`-tier `c in {562, 561, 560}`). True asymmetric ARM64 `smulh`-floor (`[0, +1.0005q]`) + exact `delta_mu = mu * q / 2^64 - 1` + exact Shoup rounding error (`+-|iv|/(4H)`) interval propagation in `v58_audit.py` certifies every stage across ALL 14 primes (`min_margin_all14_q >= +0.2034q` on `c=545`, `pw_lim <= 0.9482q` on `c=532`; final `IDFT_12` exit `<= 2.3222q < 2.35q` `L3a_v58` on all 14 primes).

| `s` | `c_s` | `q_s = c_s * 627 * 2^42 + 1` | Prim. Root `g_s` | `log2(q_s)` | `2^63 / q_s` | Tier |
| ---: | ---: | :--- | ---: | ---: | ---: | :--- |
| 0 | `562` | `1,549,757,241,303,760,897` | `10` | `60.4267` | `5.9515x` | 5.95x (`5x` R8) |
| 1 | `561` | `1,546,999,666,141,298,689` | `14` | `60.4242` | `5.9621x` | 5.95x (`5x` R8) |
| 2 | `560` | `1,544,242,090,978,836,481` | `13` | `60.4216` | `5.9728x` | 5.95x (`5x` R8) |
| 3 | `545` | `1,502,878,463,541,903,361` | `17` | `60.3824` | `6.1371x` | 6.14x (`6x` R8) |
| 4 | `532` | `1,467,029,986,429,894,657` | `5` | `60.3476` | `6.2871x` | 6.14x (`6x` R8) |
| 5 | `510` | `1,406,363,332,855,726,081` | `23` | `60.2867` | `6.5583x` | 6.56x (`6x` R8) |
| 6 | `507` | `1,398,090,607,368,339,457` | `7` | `60.2782` | `6.5971x` | 6.56x (`6x` R8) |
| 7 | `499` | `1,376,030,006,068,641,793` | `5` | `60.2552` | `6.7029x` | 6.56x (`6x` R8) |
| 8 | `494` | `1,362,242,130,256,330,753` | `5` | `60.2407` | `6.7707x` | 6.56x (`6x` R8) |
| 9 | `482` | `1,329,151,228,306,784,257` | `5` | `60.2052` | `6.9393x` | 6.56x (`6x` R8) |
| 10 | `461` | `1,271,242,149,895,077,889` | `29` | `60.1409` | `7.2554x` | 6.56x (`6x` R8) |
| 11 | `441` | `1,216,090,646,645,833,729` | `23` | `60.0770` | `7.5844x` | 8.02x (`6x` R8 + `8x` R4) |
| 12 | `435` | `1,199,545,195,671,060,481` | `14` | `60.0572` | `7.6891x` | 8.02x (`6x` R8 + `8x` R4) |
| 13 | `417` | `1,149,908,842,746,740,737` | `5` | `59.9962` | `8.0210x` | 8.02x (`6x` R8 + `8x` R4) |

---

## 4. `V57-DFULL-MIRROR`, Zero-BP4 `7x DisjMatch-7`, & Pure 2-Wise Markov `P191` Proof

### 4.1 Exact Zero-`H-SC`, Zero-`d_full`, Zero-BP4 Proof of `p_run >= 0.999877409`

Let `G = G_0 u ... u G_7` be `K_{9,7}(45)` (`A:(8,1)`/`B:(6,1)`) + `7x DisjMatch-7` (`M_max = 94`, `V_max = 114`, `use_m4_bp = False`). `p_run_lb`, `K_gate`, and `p_succ_lb` use **ZERO `H-SC` and ZERO `d_full`**:
1. **Direct `F_r` Rank-2 (`G_0`):** Retaining ONLY root-disjoint pairs (`r_1 != r_2`, `s_1 != s_2`) gives `D_root_strict(G_0) = 40` orbits, all `40` verified Rank-2 linearly independent over `F_r`.
2. **Zero-BP4 `7x DisjMatch-7` (`G_1..G_7`):** Exact mutual independence `(1 - p_e)^7` in `Fraction` + 100-digit `Decimal` proves **`p_cov_uncond >= 0.999999999`** (strictly outward-floored `< 1.0`; `cum_miss_ub <= 3.38e-15`).

| Block `b` | Edges `M_b` | `num_c4` | `D_root_strict` | Bound | `mu_b` | Uncond `hit_lb` | Cum. Uncond `miss_ub` (ceil) |
| ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: |
| 0 | `45` | `196` | `40` | DS `m=2` (Direct `F_r` Rank-2) | `0.5311` | `0.390063` | `6.10e-01` |
| 1 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `4.4612` | `0.977649` | `1.37e-02` |
| 2 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `5.1118` | `0.985174` | `2.03e-04` |
| 3 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `5.7624` | `0.989230` | `2.18e-06` |
| 4 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `6.4130` | `0.991311` | `1.90e-08` |
| 5 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `7.0635` | `0.992136` | `1.49e-10` |
| 6 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `7.7141` | `0.994137` | `8.73e-13` |
| 7 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `8.3647` | `0.996127` | `3.38e-15` |

3. **Pure 2-Wise Markov `P191` + Knuth-5 `2x` Conditioning:** `Pr[any u191 coll in 94 tiles] <= 1.176328e-06` (`q_v127_coll = 0`). Multiplying `p_node_ovf_1`, `p_edge_ovf_1`, and `exp_fp_hash` by `2*P191^2/(P191^2-1)` yields **`p_run >= 0.999877409`** and **`p_succ = p_gate * p_run >= 0.390000001 > 0.39`** (qualified solely by `H-FP` budget `K_coll <= 2^150`, `fp_cap_loss_ub <= 0.000110575`).

### 4.2 Exact `V57-DFULL-MIRROR` Involution Theorem (`H-SC` on `s_m` Only)

Because `12 | d`, `-1 = w^{d/2} in H`. In `v58_audit.py` we prove algebraically and verify exhaustively on `(r, d) in {(97, 8), (193, 12), (241, 16)}`:
- **Shared-vertex multiplicity-2 involution:** For `{(u, v_1), (u, v_2)}` with `beta_{v_1}/beta_{v_2} not in H`, `tau(j_1, j_2, delta) = (j_1 - delta + d/2, j_2 + delta + d/2, -delta)` preserves `a` identically with sole fixed-point locus `delta = d/2`, yielding **`d^3 / 2`** exact distinct orbits (`p2(m)/2`).
- **Self-tile Klein-4 involution:** On regular set `X_reg` (`|X_reg| = d*(d-2)^2`), `V_4 = {id, sigma, tau, sigma o tau}` preserves `a` with `|Fix(sigma)| = 0` and `|Fix(tau)| = |Fix(sigma o tau)| = d*(d-2)`, yielding **`d^2 * (d - 2) / 4`** regular orbits (`m * (d - 2) / (4 * d)`).
- Combining both gives exact `d_full(m) = d_disj(m) + p2(m)/2 + m*(d-2)/(4*d)` used ONLY in `H-SC` (`eta = 0.95`, capped by `surv_uncond[m]`). Removing `d_full` gives Track A **`88.112234`**; removing `H-SC` gives **`88.628741`**.

---

## 5. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 5.1 Exact Gated Expected Work Breakdown (`E[F] = 8.861005`, `E[M] = 13.469675`, `E[Leaf_equiv] = 4.228855`)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Forward leaves (`V58-KARAT-LEAF`: `A:(8,1)` cyclo sqr `7,053` Ir + `B:(6,1)` lazy mul `16,932` Ir + `1024B` comb + Kummer14 `4,774` Ir + `368 Ir` `cmq14` + `70/120 Ir` `576B/1728B` ckpt I/O) | `84,481,307,869,691,753,408,755,148,399` | `13.856%` |
| Forward `V58-DIV-D209-3` NTTs (`14` primes `q_s = c_s * 627 * 2^42 + 1`: `DFT_12` `1,006 Ir/96` + `DFT_11` `2,282 Ir/88` + `DFT_19` `4,697 Ir/152` + `R8` `6x/5x` CT/pruned [exact `1/12 untw + 11/12 tw` Frobenius `bo1`] + `R4` + `DFT_3_safe` + Side-B Shoup) | `184,562,113,493,275,656,534,703,030,368` | `30.270%` |
| Inverse `V58-DIV-D209-3` NTTs (`PW_R8_GS_TW_LOC` `119 Ir/8` + `R8` `6x/5x` GS [exact `1/12 untw + 11/12 tw` Frobenius `io1`] + `DFT_3_safe` + `fold_mod_root` + `R4` + `IDFT_19/11/12`) | `290,435,389,592,164,938,459,710,187,045` | `47.634%` |
| Batched NTT per-call prologues & multi-group overheads (`R8` `grp=10`, `R4`, `DFT_19/11/12/3`, `PW_R8`, `fold_mod_root`, Shoup) | `1,655,446,740,019,123,543,413,881,102` | `0.272%` |
| `V58-CRT14-P191-NOTBL` unbarretted linear `L3a_v58` (`[-2.35q,+2.35q]`, `0 B P191_TBL`!) + `T_red[top8]` + full affine `w=s*u+delta` Knuth-5 depressed quintic `P191` (`725` Ir/elem) | `33,759,251,558,404,848,589,490,834,799` | `5.537%` |
| NTT network routing (`H(4, 4096)` 3-hop outer + 2-hop inner BPC + `stp` 8x8 transpose) | `8,077,968,583,645,410,983,068,714,605` | `1.325%` |
| `V56-CHAIN-HASH` O(1) dedup (`B=2^39`, `extr [48..86]`, 42b shard idx, `19+8/walk`, `18 Ir` 167b cmp, cross+intra-tile walk * `2*P191^2/(P191^2-1)`) | `1,288,954,104,716,701,764,252,591,085` | `0.211%` |
| 4-stage `ubfx` `H(4, 4096)` 32B shard routing | `4,097,674,671,916,726,449,483,025,466` | `0.672%` |
| Cold preproc + gate/abort/setup (`L3a_v58` @ `40 Ir/row` + `L2c/L5/RED384` + `0 B P191_TBL` + `fused_tw` + `ch_zero` + comb 5-pt pre-eval + barriers + BSGS) | `1,359,210,903,301,024,769,925,617,643` | `0.223%` |
| Pre-gate streaming decode of `n = 2^20` auxiliary powers (`20,000 * n` Ir) | `20,971,520,000` | `0.000%` |
| **Total Gated Expected `E[W]`** | **`609,717,317,517,136,184,523,774,550,512`** | **`100.000%`** |

### 5.2 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^48 B/node`, `0 B P191_TBL`)
- Phase 1 (Static setup): `11.439 TiB/node` private tables (`L2c + 4.211 TiB L3a_v58 + L5 + RED384 + V58 fused twiddles + 0 B P191_TBL`) + `4.000 TiB/node` `chain_hash` `B=2^39` heads + `2.44 GiB/node` comb/twiddles.
- Phase 2 (Forward build incl. `576B/4096B` checkpoints): **`168.305 TiB/node`**.
- Phase 3 (Peak, `Phase 3 (Inverse tile)` at tile `93` incl. `94`-tile stored shards + `16 B/rec` `chain_hash` pool + checkpoints): **`169.063 TiB/node` (`<= 2^47.401416 B/node`, global `<= 2^95.401416 B`)**, strictly `< 256.000 TiB/node = 2^48 B` (`> 86.9 TiB/node` headroom).

---

## 6. Complete Sensitivity Matrix (`bls12-381-g1-ecdlp`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB | Peak RAM / Node |
| :--- | ---: | ---: | ---: | ---: |
| **Primary `TRACK_B_D209_LINF_PRIMARY` (`+ls64`, `d_209_3`, R8+PW_R8+DFT19/11/12/3+Karat+notbl-P191, `DFULL-MIRROR`, `eta=0.95`)** | **`87.978271`** | `0.000000` | `0.999877` | `169.063 TiB` |
| Ultra-conservative `eta = 0.90` on `s_m` (`+ls64`, `d_209_3`, pure `L_inf`) | `88.006287` | `+0.028016` | `0.999877` | `169.063 TiB` |
| Unadjusted Poisson `eta = 1.00` on `s_m` (`+ls64`, `d_209_3`, pure `L_inf`) | `87.951846` | `-0.026425` | `0.999877` | `169.063 TiB` |
| Deterministic Cauchy-Schwarz `L2_CS` 14-prime note (`100% 6x` R8, not primary claim) | `87.974162` | `-0.004109` | `0.999877` | `168.886 TiB` |
| Track A `d_209_3` strict (`use_full_deff = False`, zero-`d_full`, `+ls64`, `eta=0.95`) | `88.112234` | `+0.133963` | `0.999877` | `169.063 TiB` |
| Pure ARMv8.0-A (`no-LS64`) audited `v58` (`0-ls64` DFT/R8/leaf + `818 Ir` notbl-P191, `eta=0.95`) | `88.245091` | `+0.266820` | `0.999877` | `169.063 TiB` |
| Pure ARMv8.0-A (`no-LS64`) audited `v58` (`eta=0.90`) | `88.273281` | `+0.295010` | `0.999877` | `169.063 TiB` |
| No-`chain_hash` classic 3-pass radix + merge-scan fallback (`+ls64`) | `88.003500` | `+0.025229` | `0.999877` | `130.901 TiB` |
| Zero-extra-RAM fallback (`0 B` extra private RAM, `+ls64`) | `88.218130` | `+0.239859` | `0.999939` | `157.624 TiB` |
| 100% Zero-`H-SC` Unconditional on `d_209_3` (`H-FP` only, `+ls64`) | `88.628741` | `+0.650470` | `0.999877` | `169.063 TiB` |

## 7. Reproducible Verification Entrypoint
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py <<< '{"quick": true, "mode": "default"}'` (all 6 modes `verify|default|diagnostics|kernels|sensitivity|ablation` exit `rc=0`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B chained_ntt.py` (true contiguous zero-shim `R8`, `R4+R8`, 2D Bailey, 3D `19 x 11 x 12`, `FWD->PW->INV->SHRINK`, and `11 x 12 -> L3a_v58 -> notbl-P191` across all 14 `d_209_3` primes + adversarial `dc_qm1/dc_pos/dc_neg` corners).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B v58_audit.py` (all 46 V54-V58 symbols, zero-table `u191` Knuth-5 exhaustive `p in {19,29,59,79}` proof, `V57-DFULL-MIRROR` exhaustive small-field proof, true asymmetric `smulh`-floor + `delta_mu` proof across all 14 primes, R2 `F-01..F-09` audits).
