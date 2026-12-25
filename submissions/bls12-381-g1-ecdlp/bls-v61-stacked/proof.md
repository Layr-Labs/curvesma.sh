# Wave-9 Six-Lever Zero-Shim Engine (`bls-v61-stacked`) on BLS12-381 (`bls12-381-g1-ecdlp`)

## 1. Executive Summary & Certified Headline Claim

We promote **`TRACK_B_V61_LINF_PRIMARY`** on a `P = 2^48`-processor `H(4, 4096)` flat-64 scalar ARMv8.7-A (`+ls64`) engine for **`bls12-381-g1-ecdlp`** (G1 ECDLP with n = 2^20 Auxiliary Powers (Exact W(n) = T_exp + 20,000*n Ir) -- **SUB-`87.89` G1-ECDLP**), with official **`C = 2,000`** Ir/unit, **zero nonuniform advice**, **zero passive-wire lookup triggers**, **zero `>64-bit` shared ROMs**, **zero Boros-Prekopa (`use_m4_bp = False`)**, **zero `L2` assumptions on the primary claim (100% deterministic `L_inf`)**, **100% honest `t10s`/`t10g` call-inclusive billing** (`B-01` unconditional `kcm`+ckpt-read, `B-02` zero unbilled shims, `M-01` `4*hop(N)` + `_v59_conj_rev_copy_v80_asm`, `M-02` `3*hop(d)+2*hop(N)` + zero-pad fill, `B-03` `1/12+11/12` `bo1/io1`, `R8 grp=10`), and **115 live-audited scalar symbols across 14 consolidated `.s` files** (every file `<= 62,857 B <= 65,536 B`):

1. **`V61-2M-DAG` (`2M_1_2+0_9`):** 13 active vertices (`M_g1 = 34`, **only 2 `Fp12` muls** `(1,2)` and `(0,9)`, `3` conj vertices, `2` comb roots, `eF = 6.8217`, `eConj = 2.0660`, `eM = 9.9966`, `peak_buf_units = 10`) over the orthogonal Self-Dual `V_+ + V_-` basis of BLS12-381 `Fp12/Fp`, certified free of duplicate, collinear, parallel-shift, and cyclotomic `V_12` collisions (`4,000/4,000` live `F_r` exact secret-`a` recovery with `eM_emp <= model(eta=0.95)`).
2. **`V61-GT-PRUNED-DFT25-FWD`:** Good-Thomas `25 x 2^46` pruned 12/13-input forward `DFT_25` (`12 * N_GT12 + 13 * N_GT13 == d`, `83.4017% / 16.5983%`) absorbing `w25^{(14r+r_j)*f_r}` in Step 1 and `w5^{r_j*f_q}` via a free cyclic store index `(r - r_j) mod 5` (`3507/3598 Ir/200e` on `6x_hi`, `3603/3702 Ir/200e` on `5x/c284`, `pro = 41`, keeping `bp1` 100% untwisted!).
3. **`V61-CRT14-P191-FAST` (`662 Ir` LS64 / `791 Ir` v8.0-A):** Zero-bias signed `asr` L3a indexing (midpoint-shifted `hi` base) + group-of-8 top-limb carry flush + `12x32b` `P191_TBL64` (`2.781 TiB/node`, built at `24 Ir/row`, 100% billed in RAM & cold `preproc`) + trimmed `B-01` 6-wise Knuth-5 (`2*P191^2/(P191^2-1)` applied to ALL `h_191` bounds), plus `B-02` wrap-safe `L3a_v61` builder (`44 Ir/row`).
4. **`V61-DFT25-INV-6X` + `V61-SPLIT-TIER-C295` + `V61-CMQ14-32B`:** Drops `sub 2q` on `sp` in `DFT_25_INV` on `H >= 6.26x` (`3,933 Ir/200e`, `+0.0913q` strict margin), splits `c = 295` (`H = 5.9242x`) to `6x` FWD / `5x` INV (`+0.1421q` strict margin, zero new `.s` files), and eliminates 26 pointer stack spills in `CMQ14` (`328 Ir` `L_inf` / `322 Ir` `L2_CS` + live-audited `11 Ir/e` `_v61_l2_norm_cert_asm`). Strict 24-stage interval proof passes **16/16 primes (`min_margin = +0.0913q`, `VP-06a..g` proved)**.
5. **100% Zero-`H-SC` / Zero-`d_full` / Zero-`SIDON` / Zero-`JointComb` / Zero-BP4 `p_run_lb`:** `G_0` takes zero credit (`S_0 = 1`); all unconditional coverage comes strictly from `8x DisjMatch-7` independent fallback blocks (`M_max = 90`, `p_run_lb >= 0.999821337`, `p_succ_lb >= 0.390000001 > 0.39`).

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-g1-ecdlp` | G1 scalar-arithmetic units (C = 2,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`87.880218`** (`87880218/1000000`) | Exact UB `87.878218` + `2.00e-3` b reserve (`-23.616` mbit vs `v60 R2` `87.903834`; `-59.483` mbit vs honest `v59 R2` `87.939701`; `-100.053` mbit vs `v58` `87.980271`; `-294.675` mbit vs `v56` `88.174893`) |
| **Total gated expected instructions `E[W]`** | `568,865,300,099,968,304,413,980,383,142` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `568,865,300,099,968,304,393,008,863,142` | `Equals E[W] - 20,000*n Ir` |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` (**Zero-`H-SC`/Zero-`d_full`/Zero-`SIDON`/Zero-`JointComb`/Zero-BP4**, qualified by `H-FP`) |
| **Ungated run success probability `p_run`** | `>= 0.999821337` | `8x DisjMatch-7` independent fallback blocks + `P191` Markov + `2x` Knuth-5 cond |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390069692` | `K_gate = 0x63db9b7918ae6a5ebe69b87fe3ff118d` |
| **Peak global RAM (`P = 2^48` nodes)** | **`<= 2^95.686477 B`** | Includes `17.552 TiB/node` private tables (`5.625` L2c + `2.031` L5 + `4.302` L3a + `2.781` P191_TBL64) + `chain_hash` + checkpoints |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`205.997 TiB/node` (`<= 2^47.686477 B`)** | `Phase 3 (Inverse tile)` at tile `89` (`50.003 TiB/node` headroom below `256 TiB`) |
| **Cold preprocessing (full ungated build)** | **`<= 2^80.555603` units** | Includes 100% of `2^91.4971 Ir` private builds (`L3a_v61` @ `44`, `P191_TBL64` @ `24` Ir/row) |
| **Nonuniform advice** | **`0 B`** | Online construction from public `(p, r, u_bls)` |
| **Track A (`V61`, `use_full_deff = False`)** | **`88.057551`** | Exact UB (`205.997 TiB/node`) |
| **Ablation `ABL_V60_DAG_ON_V61_STACK`** | **`87.890393`** | Exact UB (`+12.175` mbit vs `V61-2M-DAG`) |
| **Ablation `ABL_NO_V61_DFT25_GT`** | **`87.883412`** | Exact UB (`+5.194` mbit vs `V61-GT-PRUNED-DFT25-FWD`) |
| **Ablation `ABL_NO_V61_CRT_FAST` (`0 B P191_TBL`)** | **`87.883887`** | Exact UB (`203.216 TiB/node`, `+5.669` mbit) |
| **Ablation `ABL_NO_V61_DFT25_INV6X`** | **`87.879114`** | Exact UB (`+0.896` mbit vs `V61-DFT25-INV-6X`) |
| **Ablation `ABL_NO_V61_SPLIT_C295`** | **`87.879016`** | Exact UB (`+0.798` mbit vs `V61-SPLIT-TIER-C295`) |
| **Ablation `ABL_NO_V61_CMQ_FAST`** | **`87.878813`** | Exact UB (`+0.595` mbit vs `V61-CMQ14-32B`) |
| **Ultra-conservative `eta = 0.90` (`+ls64`)** | **`87.904294`** | Exact UB on `TRACK_B_V61_LINF_PRIMARY` |
| **Pure ARMv8.0-A (`no-LS64`) audited `v61`** | **`88.144524`** | Sub-`88.25` pure ARMv8.0-A (`791 Ir` v8.0-A CRT14-V61) |
| **100% Zero-`H-SC` Unconditional (`H-FP` only)** | **`89.519797`** | Exact UB (`205.997 TiB/node`) |
| **Online-certified `L2_CS` note (not primary)** | **`87.874390`** | `1x split + 13x 6x` + `V61-CMQ14-L2CS` (`322 Ir`) + `_v61_l2_norm_cert_asm` (`11 Ir/e`); primary remains strict `L_inf` |

### 1.1 Track-Specific Reduction: G1 ECDLP with Auxiliary Powers & Exact `W(n)` Accounting

Given streaming canonical JSON `(n, [A_1, ..., A_n], T)` with `A_k = [s^k]P_0` and `T = [s]P_0` (`n = 2^20`):
1. Stream-validate all `n` auxiliary powers in O(1) heap (`wire_codec.py`), billing exact `20,000 * n` Ir before the `FIX-U` gate (`W(n) = T_exp + 20,000 * n`).
2. Certify Cheon (2006) negative bounds (`r + 1 = 2 * 2437 * 242243 * C_225` has zero factors `<= 2^20`; Cheon requires `>= 118.4285` bits on `r - 1` and `>= 118.9855` bits on `r + 1`, > 30 bits slower).
3. Compute `g = e(P_0, Q_0)`, `z = e(T, Q_0) = g^s`, random-self-reduce `h' = z^{c_1} * g^{c_0}`, recover `s`, verify `[s]P_0 == T`, and emit canonical JSON.

---

## 2. Architecture: Audited Scalar ARMv8.7-A (`+ls64`) Kernels & Private-RAM Billing

### 2.1 Audited V61 Kernel Suite (11 Wave-9 V61 + 9 V60 + 58 V54-V59 + 3 V52 + 35 Base - 1 Shared = 115 Active Symbols across 14 `.s` Files, Every File `<= 62,857 B`)

| Lever | Symbol | Dynamic `Ir` (LS64) | `ls64` | Pure v8.0-A | Notes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| V61-GT-D25 | `_ntt60_v61_dft25_fwd_gt_{6x,5x}_soa8_ls64_asm` | `3507/3598` (`6x`), `3603/3702` (`5x`) | `208/217` | `4131/4249` (`6x`), `4227/4353` (`5x`) | Good-Thomas pruned 12/13-in `DFT_25_FWD` + absorbed `w25^{r_j*f}` (`pro=41`) |
| V61-INV-6X | `_ntt60_v61_dft25_inv_6x_soa8_ls64_asm` | `3,933/200e` | `250` | `4,683` | `H >= 6.26x` `DFT_25_INV` dropping `sub 2q` on `sp` (`pro=27`, `+0.0913q` margin) |
| V61-CRT14 | `_explicit_crt14_p191_v61_fast_ls64_asm` | `662` | `43` | `791` | Zero-bias signed `asr` L3a + grp-8 flush + `12x32b` `P191_TBL64` + trimmed 6-wise Knuth-5 |
| V61-TBLD | `_tbld_l3a_packq_v61_step_asm`, `_tbld_p191_v61_64b_step_asm` | `44`, `24/row` | `0` | same | `B-02` multi-wrap-safe `L3a_v61` (`<= 1 ULP`) + exact 191-bit `P191_TBL64` row builder |
| V61-CMQ14 | `_fp381_cmq14_v61_{linf,l2cs}_ls64_asm` | `328` / `322` | `25` | `403` / `397` | Zero-spill dual-accumulator `CMQ14` (`3x 5x` primary / `1x split` `L2_CS` note) |
| V61-L2CERT | `_v61_l2_norm_cert_asm` | `11/elem` | `0` | `11` | Deterministic online upper bound `sum |a_j|^2 <= acc*2^704` (`ub_ratio = 1.000000019`, secondary note) |
| V61-JCOMB | `_part_comb_resp1216_v61_ls64_asm` | `92/rec` (ci) | `38` | `206` | Self-contained 2-pass (`hist`+`scatter`) `1,216 B` (`19x64B`: 64B header + `2x576B` payload) |
| V60-NTT | `_ntt60_v60_pw_mont{,_neg}_gs_twl_tr8_ls64_asm` + inline-bar `bo2/R2/bp2b` | `984/64e`, `776`, `64`, `89` | `40/32/4/4` | `1104/872/76/101` | Reused verbatim Wave-8 V60 zero-shim fused NTT suite (closes `t10s B-02`) |

### 2.2 Private-RAM Table Geometry & 100% Charged Cold Build (`< 2^48 B/node`)

| Table | Rows / Pairs per Node | Bytes / Node | Cold Builder Ir / Node |
| --- | ---: | ---: | ---: |
| **L2c (`12x32b` centered `cmq14-32b`)** | **`48,318,382,080`** | **`6,184,752,906,240` (`5.625 TiB`)** | **`4,686,883,061,760`** |
| **L3a_v61 (zero-bias signed `[-2.40q,+2.40q]` + `frac_q`)** | **`73,912,287,260`** | **`4,730,386,384,640` (`4.302 TiB`)** | **`3,252,140,639,440`** |
| **L5 (`10` `Kummer_SD` constants, `28b`)** | **`34,897,674,420`** | **`2,233,451,162,880` (`2.031 TiB`)** | **`1,395,906,976,800`** |
| **V61 `P191_TBL64` (`11*2^32 + 2^29` x 64B)** | **`47,781,511,168`** | **`3,058,016,714,752` (`2.781 TiB`)** | **`1,146,756,268,032`** |
| S5 (`RED384`) | `48,308,238,209` | `3,091,727,245,376` | `1,932,329,528,360` |
| V61 (`V61_FUSED_TW` `d_1_25x46`) | `24,772,608` | `396,361,728` | `792,723,456` |
| **Total Private RAM** | - | **`19,298,730,775,616` (`17.552 TiB`)** | **`12,414,809,197,848`** |

---

## 3. Exact Mathematical Proofs: `V61_2M_1_2_0_9`, `V61-GT-PRUNED-DFT25`, `d_1_25x46` Primes, & 24-Stage Interval Proof

### 3.1 `V61_2M_1_2_0_9` (Only 2 `Fp12` Muls) + `V60-JOINT-COMB` Random-Self-Reduction Proof

Over BLS12-381 `Fp12 = V_+ + V_-` (shift-3 self-dual `theta_+` + orthonormal negacyclic `theta_-`), `V61_2M_1_2_0_9` activates 13 vertices (`(1,0),(0,1),(2,0),(4,0),(8,0),(0,4),(0,8),(1,2),(2,4),(8,16),(0,9),(0,18),(0,72)`, requiring **only 2 `Fp12` muls** `(1,2)` and `(0,9)`) across `M_g1 = 34` edges (`3` conj vertices, `peak_buf_units = 10`) with pairwise-disjoint `V_12` orbits and ratio signatures. Random-self-reduction `h' = h^{c_1} g^{c_0}` (`c_1 in F_r^*`, `c_0 in F_r` uniform) lets `G_0` use a single shared exponent `r_1 = r_0` and query one self-contained `1,216 B` (`19x64 B`: explicit `64 B` routing/key header + `2x576 B` `(g^{d_k}, (h')^{d_k})` payload, 2-pass histogram+scatter) joint comb table. Verified `4,000/4,000` (`100.00%`, `0` degenerate) live `F_r` exact secret-`a` recovery with `eM_emp <= model(eta=0.95)`, and `120/120` bit-exact live ARM64 `Fp12` E2E traces into `_explicit_crt14_p191_v61_fast_ls64_asm`.

### 3.2 `B-01/B-02` `V61-CRT14-P191-FAST` & 24-Stage 16-Prime Asymmetric `smulh`-Floor Proof

For `P191 = 2^191 - 19` (`gcd(5, P191 - 1) = 1`), `X in [0, BLS_P) < 2^381` splits into 12 32-bit chunks (`c_11 < 2^29`) whose private-RAM sum equals `w = s_0 x_0 + s_1 x_1 + delta (mod P191)` bit-exactly into trimmed Knuth-5 (`1/Pr[E] = 2*P191^2/(P191^2 - 1)` applied to ALL `h_191` bounds). With `d = 12 * 2^30 * 19 * 859267 * 52437899` and Good-Thomas `P_len = 25 * 2^46 = 25 * 2^15 * 2^15 * 2^15 * 2^1` (`12 * N_GT12 + 13 * N_GT13 == d`), all 14 `L_inf` primes `q_s = c_s * 75 * 2^46 + 1` satisfy `Pi_14 = 2^843.7874 > (1/2) * d * (p - 1)^2 + 1 = 2^843.5911` (`+0.1963` b headroom) and ALL 16 (`14 L_inf + 2 L2_CS`) primes are strictly interval-proven across all 24 NTT stages including `c = 295` split-tier (`+0.1421q` margin), `V61-DFT25-INV-6X` (`min_margin = +0.0913q`), and Stage-24 `INV12_GT` amplitude (`<= 2.3527q < 2.40q` `L3a_v61` table span, `VP-06a..g` self-falsifiers proved in `v61_bounds.py` + `16 GiB` unmapped guard gaps between all `L3a` spans + peak-register monitor on `dft25_5x`/`gt_5x` `-1q` shifts in `v61_audit.py`).

| `s` | `c_s` | `q_s = c_s * 75 * 2^46 + 1` | Prim. Root `g_s` | `log2(q_s)` | `2^63 / q_s` | Tier |
| ---: | ---: | :--- | ---: | ---: | ---: | :--- |
| 0 | `325` | `1,715,238,139,330,560,001` | `14` | `60.5731` | `5.3773x` | 5x (`5x` R8 FWD/INV + `dft25_5x` + mid-Barrett `cmq14`) |
| 1 | `307` | `1,620,240,334,690,713,601` | `14` | `60.4909` | `5.6926x` | 5x (`5x` R8 FWD/INV + `dft25_5x` + mid-Barrett `cmq14`) |
| 2 | `295` | `1,556,908,464,930,816,001` | `17` | `60.4334` | `5.9242x` | split (`6x` R8 FWD / `5x` R8 INV + `dft25_5x`, `+0.1421q` margin) |
| 3 | `284` | `1,498,854,250,984,243,201` | `17` | `60.3786` | `6.1536x` | 6x_c284 (`6x` R8 FWD/INV + `dft25_5x`, `+0.2276q` margin) |
| 4 | `279` | `1,472,465,971,917,619,201` | `7` | `60.3529` | `6.2639x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 5 | `278` | `1,467,188,316,104,294,401` | `11` | `60.3478` | `6.2864x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 6 | `274` | `1,446,077,692,850,995,201` | `11` | `60.3269` | `6.3782x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 7 | `267` | `1,409,134,102,157,721,601` | `17` | `60.2895` | `6.5454x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 8 | `262` | `1,382,745,823,091,097,601` | `7` | `60.2622` | `6.6703x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 9 | `251` | `1,324,691,609,144,524,801` | `7` | `60.2004` | `6.9627x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 10 | `236` | `1,245,526,771,944,652,801` | `11` | `60.1115` | `7.4052x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 11 | `227` | `1,198,027,869,624,729,601` | `11` | `60.0554` | `7.6988x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 12 | `225` | `1,187,472,557,998,080,001` | `11` | `60.0426` | `7.7672x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |
| 13 | `207` | `1,092,474,753,358,233,601` | `7` | `59.9223` | `8.4426x` | 6x_hi (`6x` R8 + `gt_dft25_6x` + `dft25_inv_6x`, `+0.0913q..+2.648q`) |

---

## 4. Zero-`H-SC` / Zero-`d_full` / Zero-`SIDON` / Zero-`JointComb` / Zero-BP4 Proof of `p_run >= 0.999821337`

`p_run_lb`, `K_gate`, and `p_succ_lb` take **ZERO credit** from `V61_2M_1_2_0_9`, `V60-JOINT-COMB`, `V57-DFULL-MIRROR`, or `H-SC` (`S_0 = 1` on `G_0`; `use_m4_bp = False`). All 8 fallback blocks (`G_1..G_8`, `DisjMatch-7`, `M_max = 90`) draw **2 independent random exponents `(r_{k,0}, r_{k,1})` per edge** (exact pairwise + mutual independence) and comb overflow is conservatively bounded using exact sliced-`F_{P64}` conditional stage probabilities (`p_cov_uncond >= 0.999999999 < 1.0`). Subtracting `p_bad_tot`, pure 2-wise Markov `p_cu191 <= 1.744615e-06`, `2x`-conditioned bucket overflow, `H-FP` cap loss (`<= 0.000157016`), and sampler loss yields **`p_run >= 0.999821337`** and **`p_succ = p_gate * p_run >= 0.390000001 > 0.39`**.

| Block `b` | Edges `M_b` | Bound | `mu_b` | Uncond `hit_lb` | Cum. Uncond `miss_ub` (ceil) |
| ---: | ---: | :--- | ---: | ---: | ---: |
| 0 | `34` | G0 (`S_0 = 1`, zero `p_run` credit!) | `0.0000` | `0.000000` | `1.00e+00` |
| 1 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `6.0922` | `0.991220` | `8.79e-03` |
| 2 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `7.3465` | `0.993786` | `5.46e-05` |
| 3 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `8.6007` | `0.997170` | `1.55e-07` |
| 4 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `9.8550` | `0.998583` | `2.19e-10` |
| 5 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `11.1093` | `0.999189` | `1.78e-13` |
| 6 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `12.3635` | `0.999448` | `9.80e-17` |
| 7 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `13.6178` | `0.999538` | `4.53e-20` |
| 8 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` (indep. `(r_{k,0}, r_{k,1})`) | `14.8721` | `0.999700` | `1.36e-23` |

### 4.1 Multi-Scale `d-scaling` Empirical Calibration (`H-SC` / `H-FP`)

Both `H-SC` (`eta = 0.95` on early-stopping `s_m` only; zero credit in `p_run_lb`) and `H-FP` (`K_coll <= 2^150` vs random-map expectation `2^-38.37`) are calibrated across 4 increasing subgroup scales in `v61_bounds.py` (`prove_dfull_and_v61_2m_joint_comb_zero_leakage`): exact exhaustive orbit counts on `(r=97, d=8)` (`sv=256, st=96`), `(r=193, d=12)` (`sv=864, st=360`), and `(r=241, d=16)` (`sv=2048, st=896`), plus live `F_r` Monte Carlo calibration at `(r=540054721, d=240)` (`N=4,000` trials, `4,000/4,000` exact secret-`a` recovery, `0` degenerate, empirical `eM_emp = 9.8135 <= model(eta=0.95) = 9.9965`).

---

## 5. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 5.1 Exact Gated Expected Work Breakdown (`E[F] = 6.821722`, `E[Conj] = 2.066033`, `E[M] = 9.996567`, `E[Leaf_equiv] = 3.537392`)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Forward leaves (`V61_2M_1_2_0_9` only 2 `Fp12` muls + `V60-JOINT-COMB` `1,216 B` 2-pass `92 Ir` + `cyclo_sqr` `7,053` Ir + `fp12_lazy_mul` `16,932` Ir + `Kummer_SD` `3,717` Ir + `12x` `328` Ir `V61-CMQ14` + unconditional `B-01` `kcm`+ckpt-read) | `79,950,337,658,004,418,123,964,740,641` | `14.054%` |
| Forward `V61-GT-PRUNED-DFT25-FWD` + `V61-SPLIT-TIER-C295` zero-shim NTTs (`FWD12_SD_BAR` + `bo1` [`1/12` `CT_UNTW` + `11/12` `CT_CLEAN`] + `bo2_bar` + `zpad` + Good-Thomas pruned `DFT_25_FWD` `3507/3598` [`6x_hi`], `3603/3702` [`5x/c284`] + `bp1` + `R2_BAR` + `bp2a` + `bp2b_bar`) | `175,974,362,954,149,206,311,793,507,590` | `30.934%` |
| Inverse `V61-DFT25-INV-6X` + `V60-NTT-FUSED` NTTs (unified Zero-Barrett `PW_MONT(+NEG)_GS_TWL_TR8` `984 Ir/64e` + `R8_GS` + `FUSED_GS_TWL_TR8` + `V61-DFT25-INV-6X` `3,933` / `V60-5X` `4,093` + `R2_UNTW` + `FOLD_CYC` + `io1` [`1/12` `GS_UNTW_BAR` + `11/12` `GS_MAIN`] + `INV12_GT`) | `267,068,370,322,198,956,385,675,109,801` | `46.948%` |
| Batched NTT per-call prologues & multi-group overheads (`R8` `grp=10`, `pro=37`, `PW_TR8 pro=31`, `GT-DFT25 50*41`, `DFT25_INV pro=27`, `R2_BAR pro=18`, `FWD12`/`INV12`/`FOLD_CYC`) | `1,520,885,800,682,032,069,408,731,449` | `0.267%` |
| `V61-CRT14-P191-FAST` zero-bias signed `L3a_v61` + grp-8 flush + `12x32b` `P191_TBL64` (`2.781 TiB/node`) + trimmed `B-01` 6-wise Knuth-5 (`662` Ir LS64 / `791` Ir v8.0-A) | `28,474,702,245,122,315,198,133,479,701` | `5.006%` |
| NTT network routing (`H(4, 4096)` proven `3*hop(d)+2*hop(N)` + `eConj` `4*hop(N)` + audited `_v59_conj_rev_copy_v80_asm`) | `9,539,571,836,680,568,544,588,002,447` | `1.677%` |
| `V56-CHAIN-HASH` O(1) dedup (`B=2^39`, `extr [48..86]`, 42b shard idx, `19+8/walk`, `18 Ir` 167b cmp, cross+intra-tile walk * `2*P191^2/(P191^2-1)`) | `1,161,632,333,542,768,119,145,965,523` | `0.204%` |
| 4-stage `ubfx` `H(4, 4096)` 32B shard routing | `3,785,156,793,913,540,388,875,749,568` | `0.665%` |
| Cold preproc + gate/abort/setup (`L2c 12x32b` + `L5 28b` + `L3a_v61` @ `44 Ir/row` + `P191_TBL64` @ `24 Ir/row` + `RED384` + `fused_tw` + `ch_zero` + joint comb + barriers + BSGS) | `1,390,280,155,674,499,251,423,576,422` | `0.244%` |
| Pre-gate streaming decode of `n = 2^20` auxiliary powers (`20,000 * n` Ir) | `20,971,520,000` | `0.000%` |
| **Total Gated Expected `E[W]`** | **`568,865,300,099,968,304,413,980,383,142`** | **`100.000%`** |

### 5.2 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^48 B/node`)
- Phase 1 (Static setup): `17.552 TiB/node` private tables (`5.625 TiB L2c` + `2.031 TiB L5` + `4.302 TiB L3a_v61` + `2.781 TiB P191_TBL64` + `RED384` + `V61 fused twiddles`) + `4.000 TiB/node` `chain_hash` `B=2^39` heads + `1,216 B` joint comb + twiddles.
- Phase 2 (Forward build incl. `640 B/orb` checkpoints tracked over complete ancestor `first_built` DAG): **`205.580 TiB/node`**.
- Phase 3 (Peak, `Phase 3 (Inverse tile)` at tile `89` incl. `90`-tile stored shards + `16 B/rec` `chain_hash` pool + `10` live frequency buffers): **`205.997 TiB/node` (`<= 2^47.686477 B/node`, global `<= 2^95.686477 B`)**, strictly `< 256.000 TiB/node = 2^48 B` (`50.003 TiB/node` headroom).

---

## 6. Complete Sensitivity Matrix (`bls12-381-g1-ecdlp`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB | Peak RAM / Node |
| :--- | ---: | ---: | ---: | ---: |
| **Primary `TRACK_B_V61_LINF_PRIMARY` (`+ls64`, `d_1_25x46`, `2M_1_2+0_9`, `GT-DFT25`, `CRT14-V61`, `DFT25-INV-6X`, `c295-split`, `CMQ14-V61`, `L_inf`, `eta=0.95`)** | **`87.878218`** | `0.000000` | `0.999821` | `205.997 TiB` |
| Ultra-conservative `eta = 0.90` on `s_m` (`+ls64`, `d_1_25x46`, pure `L_inf`) | `87.904294` | `+0.026076` | `0.999821` | `205.997 TiB` |
| Unadjusted Poisson `eta = 1.00` on `s_m` (`+ls64`, `d_1_25x46`, pure `L_inf`) | `87.853633` | `-0.024585` | `0.999821` | `205.997 TiB` |
| Online-certified `L2_CS` 14-prime note (`1x split + 13x 6x` + `V61-CMQ14-L2CS` `322` + `_v61_l2_norm_cert_asm` `11 Ir/e`, not primary) | `87.874390` | `-0.003828` | `0.999821` | `205.842 TiB` |
| Track A `V61` strict (`use_full_deff = False`, zero-`d_full`, `+ls64`, `eta=0.95`) | `88.057551` | `+0.179333` | `0.999821` | `205.997 TiB` |
| Ablation `ABL_V60_DAG_ON_V61_STACK` (V60 `ALLSQR_12_M32` on V61 kernels) | `87.890393` | `+0.012175` | `0.999835` | `198.812 TiB` |
| Ablation `ABL_NO_V61_DFT25_GT` (unpruned V60 `DFT_25_FWD` instead of Good-Thomas pruned) | `87.883412` | `+0.005194` | `0.999821` | `205.997 TiB` |
| Ablation `ABL_NO_V61_CRT_FAST` (`0 B P191_TBL`, V59 `717 Ir` CRT14-fast) | `87.883887` | `+0.005669` | `0.999821` | `203.216 TiB` |
| Ablation `ABL_NO_V61_DFT25_INV6X` (V60 `4,013 Ir` `DFT_25_INV` instead of V61 `3,933 Ir`) | `87.879114` | `+0.000896` | `0.999821` | `205.997 TiB` |
| Ablation `ABL_NO_V61_SPLIT_C295` (`c=295` kept on full `5x` FWD/INV) | `87.879016` | `+0.000798` | `0.999821` | `205.997 TiB` |
| Ablation `ABL_NO_V61_CMQ_FAST` (V59 `336 Ir` CMQ14 instead of V61 `328 Ir`) | `87.878813` | `+0.000595` | `0.999821` | `205.997 TiB` |
| Ablation `ABL_NO_JOINT_COMB` (2 separate `640 B` comb tables instead of `V60-JOINT-COMB`) | `87.887005` | `+0.008787` | `0.999821` | `205.997 TiB` |
| Ablation `ABL_NO_V60_NTT_FUSED` (V59 `PW_MONT` + standalone `tr8` + `bp2b` shrink + `dft25_5x`) | `87.893431` | `+0.015213` | `0.999821` | `205.997 TiB` |
| Ablation `ABL_NO_NONBIPARTITE` (bipartite `K_{8,6}` on `d_1_25x46`, `+ls64`, `eta=0.95`) | `87.958301` | `+0.080083` | `0.999790` | `220.368 TiB` |
| Pure ARMv8.0-A (`no-LS64`) audited `v61` (`791 Ir` CRT14-V61, `eta=0.95`) | `88.144524` | `+0.266306` | `0.999821` | `205.997 TiB` |
| 100% Zero-`H-SC` Unconditional on `d_1_25x46` (`H-FP` only, `+ls64`) | `89.519797` | `+1.641579` | `0.999821` | `205.997 TiB` |

## 7. Reproducible Verification Entrypoint
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py <<< '{"quick": true, "mode": "default"}'` (all 6 modes `verify|default|diagnostics|kernels|sensitivity|ablation` exit `rc=0`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B chained_ntt.py` (true contiguous zero-shim `>=16` vectors/tier across all 4 tiers incl. `c=295` split-tier: `bo2_bar -> V61-GT-PRUNED-DFT25-FWD`, `R8_CT_TWL_BAR -> Zero-Bar PW_MONT(+NEG)_GS_TWL_TR8`, `200-pt GT-DFT25 -> V61-DFT25-INV-6X`, `B-03` Stage-0 -> `INV12_GT`, and `120/120` live ARM64 BLS12-381 `Fp12` Self-Dual E2E -> `V61-CRT14-P191-FAST`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B v61_audit.py` (all 78 V54-V61 symbols, Self-Dual `V_+/V_-` + `V61_2M_1_2_0_9` + `V60-JOINT-COMB` `1,216 B` 2-pass + `F_r` MC + zero-leakage proof, `B-01` 6-wise `P191_TBL64` + `B-02` wrap-safe L3a/P191 builders + guard gaps + `dft25_5x`/`gt_5x` peak-register monitor, strict 24-stage 16-prime interval proof + `VP-06a..g`).
