# Multiplicative-Shift Cyclic Cross-Correlation Wave-5 Engine (`bls-v57-stacked`) on BLS12-381 (`bls12-381-g1-ecdlp`)

## 1. Executive Summary & Certified Headline Claim

We promote **`TRACK_B_D11_LINF_PRIMARY`** on a `P = 2^48`-processor `H(4, 4096)` flat-64 scalar ARMv8.7-A (`+ls64`) engine for **`bls12-381-g1-ecdlp`** (G1 ECDLP with n = 2^20 Auxiliary Powers (Exact W(n) = T_exp + 20,000*n Ir)), with **zero nonuniform advice**, **zero passive-wire lookup triggers**, **zero `>64-bit` shared ROMs**, **zero Boros-Prekopa (`use_m4_bp = False`)**, **zero `L2` assumptions (100% deterministic `L_inf`)**, and **82 live-audited scalar symbols across 15 consolidated `.s` files** (every file `<= 59,807 B <= 65,536 B`):

1. **`V57-CRT14-P191-KNUTH5-NOBAR` (`712 Ir` LS64 / `805 Ir` v8.0-A):** Unbarretted `L3a_v57` (`[-2.80q, +2.80q]`, `4.802 TiB/node`, cold builder `38 Ir/row`, `0 ls64`), zero-byte packed `frac_q` in unused `ld64b` word 6 (`x14`), 1-LUT `T_red[top8]` mod `BLS_P`, and Knuth-5 depressed quintic evaluation over `F_{P191}` (`1 sqr + 2 muls = 3` nonlinear ops; `gcd(5, P191-1) = 1`; exact conditioning factor `1/Pr[E] = 2*P191^2/(P191^2-1)` applied to EVERY `h_191` bound!).
2. **`V57-DIV-D11-15` + R2 `smulh`-Floor-Safe `V57-RADER-DFT11`:** `d = 12 * 11 * 2^29 * 2508409 * 52437899` (`log2(d) = 82.946842`), `P_len = 15 * 2^44 = 15 * 2^16 * 2^16 * 2^12` (**pure multiples of 4 -> ZERO `R4_GS_UNTW` and ZERO `R2_TOP_GS` -> structurally immune to R1 `F-02`!**), optimal 14-prime `L_inf` set (`11x 5x + 2x 8.6x + 1x 20.4x`), Barretted `base DFT_12` (`128 Ir/12e + 23 pro`, exits `[-2.01q, +2.02q] <= 2.80q` `L3a_v57`), and R2 `smulh`-floor-centered negacyclic-twisted Rader `2x5` `DFT_11` (`2,311 Ir/88e + 27 pro` LS64; `335 Ir/11e + 21 pro`, `0 ls64` v8.0-A; exits strictly in `[-1.01q, +1.01q]` across all 14 primes).
3. **`V57-DFULL-MIRROR`:** Exact algebraic shared-vertex multiplicity-2 involution (`d^3/2` orbits) + self-tile Klein-4 Burnside involution (`d^2*(d-2)/4` orbits) on `H-SC` early-stopping `s_m` ONLY (`K_{9,7}(45)` + `7x DisjMatch-7`); `p_run_lb`, `K_gate`, and `p_succ_lb` remain **100% Zero-`H-SC`, Zero-`d_full`, and Zero-BP4**.
4. **`V57-5X-R16-CT-4BAR` + Asymmetric `smulh`-Floor Pipeline Hardening:** Stage-0 `5x` `R16_CT` (`1,559 Ir` on `n1_sa = 17` fed directly by `DFT_11 [-1.01q, +1.01q]`, `max_mid <= 4.03q < 5.05q`), Pass-1 Barretted `DFT_15` (`1,793 Ir/120e` LS64 / `241 Ir/15e` v8.0-A) across all 14 primes, `5x_r16_ct_tw_loc` (`<= 4.02q` exit) across all 3 tiers, and Side-B `shoup_scale` before `pw_mul_nobar` (`[-0.90q, +0.90q]` guaranteed!).
5. **All R2 `F-01..F-09` Immunity Gates Preserved:** `extr [48..86]` node-disjoint `chain_hash` + 42b shard idx + `18 Ir` `tag167_cmp` + cross+intra-tile walks; `576B/1472B` LS64 ckpt copies + `4,096 B/orb` Side-B frontier; 100% outward rounding (`p_cov_uncond < 1.0`); Side-A `2^c` & `2^c/p_e` coset distinctness verified mod `H`.

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-g1-ecdlp` | G1 scalar-arithmetic units (C = 2,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`88.032947`** (`88032947/1000000`) | Exact UB `88.030947` + `2.00e-3` b reserve (`-141.946` mbit vs `v56` `88.174893`; `-270.495` mbit vs `v55b` `88.303442`) |
| **Total gated expected instructions `E[W]`** | `632,390,627,820,297,799,288,666,757,084` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `632,390,627,820,297,799,267,695,237,084` | `Equals E[W] - 20,000*n Ir` |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` (**Zero-`H-SC` / Zero-`d_full` / Zero-BP4**, qualified by `H-FP`) |
| **Ungated run success probability `p_run`** | `>= 0.999864027` | **Zero-`H-SC` / Zero-`d_full` / Zero-BP4**: `G1` `D_root_strict = 40` + `7x DisjMatch-7` + `P191` Markov + `2x` Knuth-5 cond |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390053037` | `K_gate = 0x63da840ef9efe8e494ed9afdf91e7b1a` |
| **Peak global RAM (`P = 2^48` nodes)** | **`<= 2^95.485180 B`** | Includes `13.585 TiB/node` private tables (incl. `4.802 TiB` `L3a_v57` + `1.500 TiB` `P191`) + `chain_hash` + checkpoints |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`179.170 TiB/node` (`<= 2^47.485180 B`)** | `Phase 3 (Inverse tile)` at tile `93` (`> 76.8 TiB/node` headroom below `256 TiB`) |
| **Cold preprocessing (full ungated build)** | **`<= 2^80.688036` units** | Includes 100% of `2^91.6316 Ir` private builds (incl. `L3a_v57` @ `38 Ir/row` & `P191` @ `22 Ir/row`) |
| **Nonuniform advice** | **`0 B`** | Online construction from public `(p, r, u_bls)` |
| **Track A (`d_15`, `use_full_deff = False`, zero-`d_full`)** | **`88.155463`** | Exact UB (`176.604 TiB/node`), zero probability-model change vs `v56` |
| **Ultra-conservative `eta = 0.90` (`+ls64`)** | **`88.058466`** | Exact UB on `TRACK_B_D11_LINF_PRIMARY` |
| **Pure ARMv8.0-A (`no-LS64`) audited `v57`** | **`88.253017`** | **First sub-`88.33` pure ARMv8.0-A** (`0-ls64` Rader `DFT_11` + `805 Ir` Knuth-5!) |
| **100% Zero-`H-SC` Unconditional (`H-FP` only, `d_15`)** | **`88.657903`** | Exact UB (`176.604 TiB/node`) |

### 1.1 Track-Specific Reduction: G1 ECDLP with Auxiliary Powers & Exact `W(n)` Accounting

Given streaming canonical JSON `(n, [A_1, ..., A_n], T)` with `A_k = [s^k]P_0` and `T = [s]P_0` (`n = 2^20`):
1. Stream-validate all `n` auxiliary powers in O(1) heap (`wire_codec.py`), billing exact `20,000 * n` Ir before the `FIX-U` gate (`W(n) = T_exp + 20,000 * n`).
2. Certify Cheon (2006) negative bounds (`r + 1 = 2 * 2437 * 242243 * C_225` has zero factors `<= 2^20`; Cheon requires `>= 118.4285` bits on `r - 1` and `>= 118.9855` bits on `r + 1`, > 30 bits slower).
3. Compute `g = e(P_0, Q_0)`, `z = e(T, Q_0) = g^s`, recover `s`, verify `[s]P_0 == T`, and emit canonical JSON.

---

## 2. Architecture: Audited Scalar ARMv8.7-A (`+ls64`) Kernels & Private-RAM Billing

### 2.1 Audited V57 Kernel Suite (39 V54-V57 + 7 V52 + 36 Base = 82 Active Symbols across 15 `.s` Files, Every File `<= 59,807 B`)

| Lever | Symbol | Dynamic `Ir` (LS64) | `ls64` | Pure v8.0-A | Notes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| V57-KNUTH5 | `_explicit_crt14_p191_knuth_nobar_v57_ls64_asm` | `712` | `31` | `805` | Unbarretted `L3a_v57` (`[-2.80q,+2.80q]`) + packed `frac_q` word 6 (`x14`) + `T_red[top8]` + Knuth-5 (`1 sqr + 2 mul`) |
| V57-KNUTH5 | `_tbld_l3a_packq_v57_step_asm` | `38/row` | `0` | `38/row` | Cold builder for `4.802 TiB/node` `L3a_v57` packing `round(chunk*2^56/q_s)` in word 6 |
| V57-DFT11 | `_ntt60_v57_dft11_soa8_5x_ls64_asm` | `2,311` per 88 `+ 27` | `198` | *(uses 0-ls64)* | R2 `smulh`-floor-centered 8-lane SoA8 Rader `2x5` `DFT_11` (all 14 primes, exits `[-1.01q,+1.01q]`) |
| V57-DFT11 | `_ntt60_v57_dft11_rader_5x_asm` | `335` per 11 `+ 21` | `0` | `335` | R2 `smulh`-floor-centered zero-spill Rader `DFT_11` (all 14 primes, exits `[-1.01q,+1.01q]`) |
| BASE-DFT12 | `_ntt61_dft12_ls64_asm` | `128` per 12 `+ 23` | `0` | `128` | Pass-1 Barretted Good-Thomas `4x3` `DFT_12` across all 14 primes (exits `[-2.01q,+2.02q] <= 2.80q` `L3a_v57`) |
| V57-CT-ST0 | `_ntt60_v57_5x_r16_ct_4bar_ls64_asm` | `1,559 + 10/grp + 32` | `112` | `1,895` | Stage-0 4-Barrett `5x` `R16_CT` on `n1_sa=17` after `DFT_11 [-1.01q,+1.01q]` (`max_mid <= 4.03q < 5.05q`) |
| V56-R16/R4 | `_ntt60_v56_{5x,8x,20x}_r16_{ct,gs}_ls64_asm`, `r4_*` | `1623/1559/1491`, `1614/1598/1550` | `112` | `+3/ls64` | Safe Pass-2 exit Barretts + `5x_r16_ct_tw_loc` (`<= 4.02q` exit) across all 3 tiers |
| V56-DFT15 | `_ntt60_v56_dft15_soa8_5x_ls64_asm`, `_ntt60_dft15_gt_v56_asm` | `1793` per 120, `241` per 15 | `115, 0` | `241` | Pass-1 Barretted `s12-2q`+`m0-2q` centered `DFT_15` across all 14 primes (`smulh`-floor exact) |
| V56-CH/CKPT | `_chain_hash_{probe_insert,tag167_cmp,zero_heads}_v56*`, `_v56_{ckpt_576b,preeval_1472b}_copy` | `19+8/w`, `18`, `2.50`, `35/102` | `0,0,1,18,46` | `19+8/w`, `18`, `5.50`, `89/240` | `extr [48..86]` node-disjoint bucket + 42b shard idx + `18 Ir` 167b cmp + audited `576B/1472B` ckpt copies |

### 2.2 Private-RAM Table Geometry & 100% Charged Cold Build (`< 2^48 B/node`)

| Table | Rows / Pairs per Node | Bytes / Node | Cold Builder Ir / Node |
| --- | ---: | ---: | ---: |
| L2c (`cmq14`) | `12,889,096,192` | `1,649,804,312,576` | `1,250,242,330,624` |
| **L3a_v57 (`[-2.80q,+2.80q]` + packed `frac_q`)** | **`82,498,060,296`** | **`5,279,875,858,944` (`4.802 TiB`)** | **`3,134,926,291,248`** |
| L5 (`Kummer14`) | `4,053,799,200` | `259,443,148,800` | `162,151,968,000` |
| S5 (`RED384`) | `48,308,238,209` | `3,091,727,245,376` | `1,932,329,528,360` |
| V57 (`V57_FUSED_TW` `d_11_15`) | `187,950,235,648` | `3,007,203,770,368` | `6,014,407,540,736` |
| V56 (`P191` `12x32b`, Knuth-5 scaled + Bank-0 `r_12'`) | `51,539,607,552` | `1,649,267,441,664` (`1.500 TiB`) | `1,133,871,366,144` |
| **Total Private RAM** | - | **`14,937,321,777,728` (`13.585 TiB`)** | **`13,627,929,025,112`** |

---

## 3. Exact Mathematical Proofs: Knuth-5 Conditioning, `d_11_15` Primes, & `V57-DFULL-MIRROR`

### 3.1 Knuth-5 Depressed Quintic Exact Conditioning Proof (`V57-CRT14-P191-KNUTH5-NOBAR`)

For `P191 = 2^191 - 19`, `P191 - 1 = 4 * (2^189 - 5) == 3 (mod 5)`, so **`gcd(5, P191 - 1) = 1`** and `u |-> u^5` is an exact bijection on `F_{P191}^*`. Draw `(c_0, ..., c_5) in F_{P191}^6` uniformly at random (`k = 6`-wise universal family). On event `E = {c_5 != 0 and Delta = b_3^2 - 4*b_1 in QR u {0}}`, set `s = c_5^{1/5}`, `delta = a_4 / 5`, `w = s * u + delta` (absorbed linearly into the `12x32b` `P191` table at zero extra instructions!), and evaluate the exact degree-5 polynomial via Knuth's identity in **1 squaring + 2 multiplications**:
`w2 = w^2; q1 = (w2 + alpha_1) * w + alpha_2; h(u) = (w2 + alpha_3) * q1 + alpha_4 (mod P191)`.

For fixed `c_5 != 0, c_4, c_2`, `(c_3, c_1) |-> (b_3, b_1)` is an upper-triangular bijection on `F_{P191}^2` with Jacobian determinant `s^{-4} != 0`, so `Delta = b_3^2 - 4*b_1` is uniform on `F_{P191}` with `(P191 + 1)/2` quadratic residues (including `0`). Thus **`Pr[E] = ((P191 - 1)/P191) * ((P191 + 1)/(2*P191)) = (P191^2 - 1) / (2 * P191^2)` EXACTLY** (verified exhaustively in `v57_audit.py` over `p in {19, 29, 59, 79}`, including full `19^4 = 130,321` 4D enumeration). By rejection sampling from `E`, every non-negative tail or expectation bound on `h_191` is strictly upper-bounded by multiplying the unconditioned `k=6`-wise bound by **`1 / Pr[E] = 2 * P191^2 / (P191^2 - 1)`** (`p_node_ovf_1`, `p_edge_ovf_1`, `exp_fp_hash`, and `scan_per_prior_frac`).

### 3.2 `V57-DIV-D11-15`: Optimal 14-Prime `L_inf` Set & Zero-`R4_GS_UNTW` Structural `F-02` Immunity

All 14 primes `q_s = c_s * 165 * 2^44 + 1` satisfy `Pi_14 = 2^843.4618 > (1/2) * d * (p - 1)^2 + 1 = 2^843.3482` (`+0.1136` b headroom; `11x 5x + 2x 8.6x + 1x 20.4x`). Because `P_len = 15 * 2^44 = 15 * 2^16 * 2^16 * 2^12` has `s1=16, s2=16, s3=12` (pure multiples of 4), the inverse transform contains ZERO `R4_GS_UNTW` and ZERO `R2_TOP_GS`, making `d_11_15` structurally immune to R1 `F-02`. True asymmetric ARM64 `smulh`-floor (`[0, +1.0005q]`) interval propagation in `v57_audit.py` certifies every stage end-to-end (`5x_r16_ct_4bar` on `n1_sa` after `DFT_11 [-1.01q,+1.01q]` -> `<= 4.03q < 5.05q`, Pass-1 Barretted `DFT_15`, `5x_r16_ct_tw_loc` `<= 4.02q`, Side-B Shoup before `pw_mul_nobar` `<= 0.90q`, and final `base IDFT_12 <= 2.02q < 2.80q` `L3a_v57`).

| `s` | `c_s` | `q_s = c_s * 165 * 2^44 + 1` | Prim. Root `g_s` | `log2(q_s)` | `2^63 / q_s` | Tier |
| ---: | ---: | :--- | ---: | ---: | ---: | :--- |
| 0 | `624` | `1,811,291,475,133,071,361` | `7` | `60.6517` | `5.0922x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 1 | `621` | `1,802,583,343,041,085,441` | `13` | `60.6448` | `5.1168x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 2 | `599` | `1,738,723,707,699,855,361` | `19` | `60.5927` | `5.3047x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 3 | `573` | `1,663,253,229,569,310,721` | `14` | `60.5287` | `5.5454x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 4 | `567` | `1,645,836,965,385,338,881` | `41` | `60.5135` | `5.6041x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 5 | `534` | `1,550,047,512,373,493,761` | `14` | `60.4270` | `5.9504x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 6 | `532` | `1,544,242,090,978,836,481` | `13` | `60.4216` | `5.9728x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 7 | `522` | `1,515,214,984,005,550,081` | `17` | `60.3942` | `6.0872x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 8 | `510` | `1,480,382,455,637,606,401` | `7` | `60.3607` | `6.2304x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 9 | `499` | `1,448,452,637,966,991,361` | `7` | `60.3292` | `6.3677x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 10 | `467` | `1,355,565,895,652,474,881` | `13` | `60.2336` | `6.8041x` | 5.05x (`5x` R16/R4/DFT_15/DFT_11) |
| 11 | `365` | `1,059,489,404,524,953,601` | `7` | `59.8781` | `8.7055x` | 8.6x (`8x` R16/R4 + safe `5x` `tw_loc`) |
| 12 | `361` | `1,047,878,561,735,639,041` | `13` | `59.8622` | `8.8019x` | 8.6x (`8x` R16/R4 + safe `5x` `tw_loc`) |
| 13 | `153` | `444,114,736,691,281,921` | `7` | `58.6237` | `20.7680x` | 20.4x (`20x` R16 CT/GS + safe `5x` `tw_loc`/`DFT_15`/`DFT_11`/`DFT_12`) |

---

## 4. `V57-DFULL-MIRROR`, Zero-BP4 `7x DisjMatch-7`, & Pure 2-Wise Markov `P191` Proof

### 4.1 Exact Zero-`H-SC`, Zero-`d_full`, Zero-BP4 Proof of `p_run >= 0.999864027`

Let `G = G_0 u ... u G_7` be `K_{9,7}(45)` (`A:(8,1)`/`B:(6,1)`) + `7x DisjMatch-7` (`M_max = 94`, `V_max = 114`, `use_m4_bp = False`). `p_run_lb`, `K_gate`, and `p_succ_lb` use **ZERO `H-SC` and ZERO `d_full`**:
1. **Direct `F_r` Rank-2 (`G_0`):** Retaining ONLY root-disjoint pairs (`r_1 != r_2`, `s_1 != s_2`) gives `D_root_strict(G_0) = 40` orbits, all `40` verified Rank-2 linearly independent over `F_r`.
2. **Zero-BP4 `7x DisjMatch-7` (`G_1..G_7`):** Exact mutual independence `(1 - p_e)^7` in `Fraction` + 100-digit `Decimal` proves **`p_cov_uncond >= 0.999999999`** (strictly outward-floored `< 1.0`; `cum_miss_ub <= 1.08e-16`).

| Block `b` | Edges `M_b` | `num_c4` | `D_root_strict` | Bound | `mu_b` | Uncond `hit_lb` | Cum. Uncond `miss_ub` (ceil) |
| ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: |
| 0 | `45` | `196` | `40` | DS `m=2` (Direct `F_r` Rank-2) | `0.6179` | `0.426987` | `5.74e-01` |
| 1 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `5.1901` | `0.985444` | `8.35e-03` |
| 2 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `5.9470` | `0.989807` | `8.51e-05` |
| 3 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `6.7038` | `0.991747` | `7.02e-07` |
| 4 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `7.4607` | `0.992864` | `5.01e-09` |
| 5 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `8.2176` | `0.995630` | `2.19e-11` |
| 6 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `8.9745` | `0.997251` | `6.02e-14` |
| 7 | `7` | `0` | `21` | Exact `DisjMatch-7` `(1-p_e)^7` | `9.7314` | `0.998210` | `1.08e-16` |

3. **Pure 2-Wise Markov `P191` + Knuth-5 `2x` Conditioning:** `Pr[any u191 coll in 94 tiles] <= 1.301199e-06` (`q_v127_coll = 0`). Multiplying `p_node_ovf_1`, `p_edge_ovf_1`, and `exp_fp_hash` by `2*P191^2/(P191^2-1)` yields **`p_run >= 0.999864027`** and **`p_succ = p_gate * p_run >= 0.390000001 > 0.39`** (qualified solely by `H-FP` budget `K_coll <= 2^150`, `fp_cap_loss_ub <= 0.000122313`).

### 4.2 Exact `V57-DFULL-MIRROR` Involution Theorem (`H-SC` on `s_m` Only)

Because `12 | d`, `-1 = w^{d/2} in H`. In `v57_audit.py` we prove algebraically and verify exhaustively on `(r, d) in {(97, 8), (193, 12), (241, 16)}`:
- **Shared-vertex multiplicity-2 involution:** For `{(u, v_1), (u, v_2)}` with `beta_{v_1}/beta_{v_2} not in H`, `delta != 0` strictly (`d^2*(d-1)` triples). Multiplying `alpha_u(1 - w^delta) = a(beta_{v_2} w^{j_2+delta} - beta_{v_1} w^{j_1})` by `(-w^{-delta})` yields the exact involution `tau(j_1, j_2, delta) = (j_1 - delta + d/2, j_2 + delta + d/2, -delta)` preserving `a` identically, with sole fixed-point locus `delta = d/2` (`d^2` triples, fraction `1/(d-1)`). Total distinct orbits: `d^2 + d^2*(d-2)/2 = d^3 / 2` **exact** (`p2(m)/2`).
- **Self-tile Klein-4 involution:** On regular set `X_reg` (`j_1 != j_2`, `delta != 0, j_1 - j_2`, `2*delta != j_1 - j_2`, excluding the `d` zero-root values bounded by `p_zero_loss`; `|X_reg| = d*(d-2)^2`), `V_4 = {id, sigma, tau, sigma o tau}` preserves `a` with `|Fix(sigma)| = 0` and `|Fix(tau)| = |Fix(sigma o tau)| = d*(d-2)`. By Burnside's Lemma, total regular orbits equal **`d^2 * (d - 2) / 4`** (`m * (d - 2) / (4 * d)`).
- Combining both gives exact `d_full(m) = d_disj(m) + p2(m)/2 + m*(d-2)/(4*d)` used ONLY in `H-SC` (`eta = 0.95`, capped by `surv_uncond[m]`). Removing `d_full` gives Track A **`88.155463`**; removing `H-SC` gives **`88.657903`**.

---

## 5. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 5.1 Exact Gated Expected Work Breakdown (`E[F] = 8.545528`, `E[M] = 12.543670`, `E[Leaf_equiv] = 4.248467`)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Forward leaves (`V56-LAZY-STEP-CHAIN` `A:(8,1)` cyclo sqr `7,811` Ir + `B:(6,1)` odd-prime + `1024B` comb + L5 Kummer14 + `423 Ir` `cmq14` + `70/102 Ir` ckpt I/O) | `92,403,789,102,643,437,728,101,885,297` | `14.612%` |
| Forward `V57-DIV-D11-15` NTTs (`11x 5x + 2x 8.6x + 1x 20.4x`: Barretted `DFT_12` `128 Ir/12` + R2 centered `DFT_11` `2,311 Ir/88` + Stage-0 `5x_r16_ct_4bar` `1,559 Ir` on `n1_sa` + `15x2^44` inner + Side-B Shoup) | `196,173,929,359,825,874,629,350,249,065` | `31.021%` |
| Inverse `V57-DIV-D11-15` NTTs (`pw_mul_nobar` + `15x2^44` pure-mult-4 GS [ZERO `R4_GS_UNTW`!] + centered `DFT_15` + `fold_mod_root` `56 Ir/8` + `17+12` outer + R2 centered `IDFT_11` + Barretted `IDFT_12`) | `296,083,862,455,669,665,264,330,758,916` | `46.820%` |
| Batched NTT per-call prologues & group overheads (`R16`, `R4`, `DFT_15`, `DFT_11`, `fold_mod_root` `pro<=22`, Shoup, `tw_loc`) | `437,296,495,556,525,279,993,433,225` | `0.069%` |
| `V57-CRT14-P191-KNUTH5-NOBAR` unbarretted `L3a_v57` (`[-2.80q,+2.80q]`, packed `frac_q` word 6) + `T_red[top8]` + Knuth-5 depressed quintic `P191` (`712` Ir/elem) | `32,472,498,483,051,269,686,404,190,991` | `5.135%` |
| NTT network routing (`H(4, 4096)` 3-hop outer + 2-hop inner BPC + `stp` 8x8 transpose) | `8,027,580,648,800,034,634,283,232,877` | `1.269%` |
| `V56-CHAIN-HASH` O(1) dedup (`B=2^39`, `extr [48..86]`, 42b shard idx, `19+8/walk`, `18 Ir` 167b cmp, cross+intra-tile walk * `2*P191^2/(P191^2-1)`) | `1,254,526,386,825,034,803,884,386,816` | `0.198%` |
| 4-stage `ubfx` `H(4, 4096)` 32B shard routing | `4,013,454,868,691,729,961,240,967,426` | `0.635%` |
| Cold preproc + gate/abort/setup (`L3a_v57` @ `38 Ir/row` + `L2c/L5/RED384/P191` + `fused_tw` + `ch_zero` + comb 5-pt pre-eval + barriers + BSGS) | `1,523,690,019,234,227,280,106,132,471` | `0.241%` |
| Pre-gate streaming decode of `n = 2^20` auxiliary powers (`20,000 * n` Ir) | `20,971,520,000` | `0.000%` |
| **Total Gated Expected `E[W]`** | **`632,390,627,820,297,799,288,666,757,084`** | **`100.000%`** |

### 5.2 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^48 B/node`)
- Phase 1 (Static setup): `13.585 TiB/node` private tables (`L2c + 4.802 TiB L3a_v57 + L5 + RED384 + V57 fused twiddles + 1.500 TiB P191`) + `4.000 TiB/node` `chain_hash` `B=2^39` heads + `2.44 GiB/node` comb/twiddles.
- Phase 2 (Forward build incl. `576B/4096B` checkpoints): **`178.677 TiB/node`**.
- Phase 3 (Peak, `Phase 3 (Inverse tile)` at tile `93` incl. `94`-tile stored shards + `16 B/rec` `chain_hash` pool + checkpoints): **`179.170 TiB/node` (`<= 2^47.485180 B/node`, global `<= 2^95.485180 B`)**, strictly `< 256.000 TiB/node = 2^48 B`.

---

## 6. Complete Sensitivity Matrix (`bls12-381-g1-ecdlp`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB | Peak RAM / Node |
| :--- | ---: | ---: | ---: | ---: |
| **Primary `TRACK_B_D11_LINF_PRIMARY` (`+ls64`, `d_11_15`, Knuth-5, Rader `DFT_11`, `DFULL-MIRROR`, `eta=0.95`)** | **`88.030947`** | `0.000000` | `0.999864` | `179.170 TiB` |
| Ultra-conservative `eta = 0.90` on `s_m` (`+ls64`, `d_11_15`) | `88.058466` | `+0.027519` | `0.999864` | `179.170 TiB` |
| Unadjusted Poisson `eta = 1.00` on `s_m` (`+ls64`, `d_11_15`) | `88.004970` | `-0.025977` | `0.999864` | `179.170 TiB` |
| Track A `d_15` strict (`use_full_deff = False`, zero-`d_full`, `+ls64`, `eta=0.95`) | `88.155463` | `+0.124516` | `0.999865` | `176.604 TiB` |
| Track A `d_11_15` strict (`use_full_deff = False`, zero-`d_full`, `+ls64`, `eta=0.95`) | `88.171251` | `+0.140304` | `0.999864` | `179.170 TiB` |
| Pure ARMv8.0-A (`no-LS64`) audited `v57` (`0-ls64` Rader `DFT_11`, `805 Ir` Knuth-5, `eta=0.95`) | `88.253017` | `+0.222070` | `0.999864` | `179.170 TiB` |
| Pure ARMv8.0-A (`no-LS64`) audited `v57` (`eta=0.90`) | `88.280642` | `+0.249695` | `0.999864` | `179.170 TiB` |
| No-`chain_hash` classic 3-pass radix + merge-scan fallback (`+ls64`) | `88.053343` | `+0.022396` | `0.999864` | `139.304 TiB` |
| Zero-extra-RAM fallback (`0 B` extra private RAM, `+ls64`) | `88.265222` | `+0.234275` | `0.999932` | `165.584 TiB` |
| 100% Zero-`H-SC` Unconditional on `d_11_15` (`H-FP` only, `+ls64`) | `88.686390` | `+0.655443` | `0.999864` | `179.170 TiB` |
| 100% Zero-`H-SC` Unconditional on `d_15` (`H-FP` only, `+ls64`) | `88.657903` | `+0.626956` | `0.999865` | `176.604 TiB` |

## 7. Reproducible Verification Entrypoint
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py <<< '{"quick": true, "mode": "default"}'` (all 6 modes `verify|default|diagnostics|kernels|sensitivity|ablation` exit `rc=0`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B chained_ntt.py` (true contiguous zero-shim `(12 x 11 x 16 = 2,112)` E2E + 1D/2D + `DFT_11` + `DFT_15` + Stage-0 `5x_r16_ct_4bar` + raw `L3a_v57` + Knuth-5 `P191` across all 14 `d_11_15` primes + live DC-dominated `F-02` guard).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B v57_audit.py` (all 39 V54-V57 symbols, Knuth-5 exhaustive `p in {19,29,59,79}` proof, `V57-DFULL-MIRROR` exhaustive small-field proof, true asymmetric `smulh`-floor exact-interval proof across all 3 tiers, R2 `F-01..F-09` audits).
