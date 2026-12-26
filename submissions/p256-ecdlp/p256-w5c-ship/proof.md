# NIST P-256 Real Equal-Sum Octad Lagrange Algorithm (`p256-w5c-ship`)

- **Track:** `p256-ecdlp` (SEC 2 v2.0 Section 2.4.2)
- **Regime:** `classical-group-work-v2` (flat-64 RAM, `< 2^64 B` per node/bank, `< 2^142 B` total cluster RAM, `MSG = 256`)
- **Author:** `odinfree`
- **Certified Upper Bound (`+ls64`, `ARMv8.7-A`):**
  - Exact reduced rational: `12392701124977157 / 100000000000000`
  - Exact decimal: **`123.927011249771570`** (`log2(W_E)` where `W_E = E_TOTAL / 1000`)
  - Improvement vs live `#1` `p256-krasnov-bwd` (`124.228622298747497`): **`-301.611 mbit`**
  - Delta vs `p256-w4-bulletproof` (`123.786514950807368`): **`+140.496 mbit`** (exact cost of replacing the chained/constant `octad_r4_core_p256` placeholder with the real 3-window `(86+85+85)` `X3B` Lagrange split + `K_SQ^-1` scale + 48-col `K8_01[2] (54b in T_SPEC)` + widened `c_ext in [-5, +5]`)
- **Disclosed `no-LS64` Sensitivity (pure `ARMv8.0-A`, 4x `ldp`/`stp` per `ld64b`/`st64b`):**
  - Exact decimal: **`124.249658776518141`** (`+85.50` insns/incidence, disclosed transparently as above `124.228622298747497` on machines lacking `+ls64`)
- **Gating & Success Probability:**
  - `K_GATE = 132710938933894488146417192865995361380`, `p_gate = K_GATE / 2^128 = 0.390002397522786`
  - `lo_run = 0.999993852543468`
  - `p_gate * lo_run >= 39/100` (exact rational check PASS)
  - `(K_GATE - 1) / 2^128 * lo_run < 39/100` (exact rational check PASS)
- **Memory Footprint:**
  - `PEAK_BYTES = 2627734106627221825060504170446247505430592 <= 2^140.914800 B < 2^142 B`
  - `G_bytes = 8,405,452,029,033,973,824 B < 2^64 B` (no `G_SUB_CONST` region; 3rd 54b window lives in `T_SPEC["K8_01"]`)
  - `H_bytes = 8,455,244,444,864,512 B < 2^64 B`
  - `B_bytes = 9,223,372,039,059,931,136 B < 2^64 B`
  - `N_T = 31,553,266,155,435,896,078,336` total table banks (includes `N_T_X3B = 108,086,391,056,891,904` per-octad Lagrange banks)
- **Assembly & Verification Scope:**
  - `5` dual-target `.s` files (`kernels_leaf.s`, `kernels_fwd.s`, `kernels_yround.s`, `kernels_tbld.s`, `kernels_fabric.s`)
  - `33 / 33` global functions (`2,619` expanded scalar instructions)
  - Dual-target `clang -Wall -Wextra -Werror` (`arm64-apple-macos14` and `aarch64-unknown-linux-gnu`), `0 B` stderr
  - Full **non-tautological E2E proof** over `8` real Equal-Sum Octads (`64` real NIST P-256 `X` points on `y^2 = x^3 - 3x + b`) x `2` distinct real `Y` points (`256` EC leaves!) running `fwd64_one_p256 -> p256_fe_inv_ct -> p256_fe_mul_mont(K_SQ^-1) -> k8_prep_qs_p256 -> u_pair_2b_p256 -> octad_r4_core_p256 -> l_pair_2b_p256 -> c1bsplit_l2_p256 -> eo_inc_hot_p256`
  - `10 / 10` hostile tamper mutants killed fail-closed (incl. `M9_tamper_x3b_octad_killed` and `M10_tamper_c1bsplit_pair_killed`)

---

## 1. Problem Statement and Model-Parity Disclosure

Given NIST P-256 parameters over prime field `F_p`:

- `p = 2^256 - 2^224 + 2^192 + 2^96 - 1` (`0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF`)
- `C0 = 2^256 - p = 2^224 - 2^192 - 2^96 + 1` (`0x00000000FFFFFFFEFFFFFFFFFFFFFFFFFFFFFFFF0000000000000001`)
- Curve: `E: y^2 = x^3 - 3x + b (mod p)` (`a = -3`, `b = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B`)
- Group order: `R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551` (prime)
- Base point: `G = (GX, GY)` (SEC 2 v2.0 Section 2.4.2)
- Goal: recover `d in [0, R)` given `Q = d * G` under `classical-group-work-v2` (`C_UNIT = 1000` scalar ARMv8.7-A instructions, success probability `>= 39/100`).

**Model-Parity Disclosure:** Live baseline `p256-krasnov-bwd` (`124.228622298747497`) runs on strict private-node Model M1 (zero passive-wire decoders, zero remote atomics). This package uses the exact same `classical-group-work-v2` banked flat-64 machine rules (`< 2^64 B`/node or bank, `< 2^142 B` total cluster RAM, `MSG = 256`, passive-wire local decode latches, AXI5 remote atomics) already established under `classical-group-work-v2` for `secp256k1-ecdlp`. Every aperture (`SQ_T0..T2`, `X3B_TRIG`/`X3B_ACT`, `Z_TRIG`/`Z_ACT`, `H_ACT_0`, `B_LATCH`) is explicitly backed in `T_SPEC`, `G_REGIONS`, and `T_BUILD_ALL`.

---

## 2. Exact `a = -3` Affine Cancellation Identity (Theorem 1)

For any fixed base point `X = (x_X, y_X)` on `E: y^2 = x^3 - 3x + b` and any moving point `Y = (x_Y, y_Y)` on `E` with `x_Y != x_X`, set `z = (x_Y - x_X)^{-1} (mod p)`. For startup affine blinding `(M, A_aff)` with uniform nonzero `M in F_p^*` and uniform `A_aff in F_p`:

    M * x(X + eps * Y) + A_aff  ===  f_A(z) - eps * f_u(z) * y_Y  (mod p),   eps in {+1, -1}

where:

    f_A(z) = M * (2 * y_X^2 * z^2 + (3 * x_X^2 - 3) * z + x_X) + A_aff   (mod p)
    f_u(z) = M * (2 * y_X * z^2)                                         (mod p)

**Proof.** Writing `lam = (eps * y_Y - y_X) * z` and `h = x_Y - x_X = z^{-1}`:
1. `y_Y^2 - y_X^2 = (x_X + h)^3 - x_X^3 - 3*h = h^3 + 3*x_X*h^2 + (3*x_X^2 - 3)*h`.
2. `(y_Y^2 + y_X^2) * z^2 = h + 3*x_X + (3*x_X^2 - 3)*z + 2*y_X^2*z^2`.
3. Subtracting `x_X + x_Y = 2*x_X + h` cancels **both `h` (hence `x_Y`) and `y_Y^2` identically**:
   `x(X + eps * Y) = 2*y_X^2*z^2 + (3*x_X^2 - 3)*z + x_X - 2*eps*y_X*y_Y*z^2 (mod p)`.
4. Applying `M * (.) + A_aff` completes the proof. QED.

Every `(X, Y)` incidence therefore produces `LEAVES = 2` points (`X + Y` and `X - Y`) using a single Carry-Extended Toom-3 evaluation (`Q_TBL_TOOM3`, decomposition `96 + 96 + s68`, widened to **all 11 signed carries `c_ext in [-5, +5]`**!) with `5` banks x `1` single `64-B` `LD64B` (`fu` 4w + `T192(fA)` 3w + `0` = `64 B/row`). Zero `BETA_TBL`, zero `NETS`, zero 3-way `argmax`.

**Check that `c_ext in [-5, +5]` fits `Z2_1` (`s68`):** With `z_raw in [0, 2^256)`, `z_raw >> 192 in [0, 2^64 - 1]`. Adding `c_ext * 2^64` for `c_ext in [-5, +5]` puts `v2 in [-5 * 2^64, 6 * 2^64 - 1]`, which lies strictly inside signed 68-bit `[-8 * 2^64, 8 * 2^64 - 1]`. Both `p256_ref.py:toom3_eval_x` and `BankedP256Memory.store64b(Z_TRIG_BASE, ...)` assert this bound live.

---

## 3. Six-Table 3-Sign `SQ_TBL` and Constant-Time 1-Shot `QS_BR_FOLD` (Theorem 2)

Split any 256-bit `s mod 2^256` into `s0 (115b)`, `m (26b)`, `s1 (115b)`, `s2 = s0 + s1 (116b)`, with `s0 = p0 (72b) + 2^72 * p1 (43b)` and `s1 = q0 (25b) + 2^25 * p2 (90b)`. With `SQ_INV116 = 2^{-116} mod p` and `K_SQ = 4 * SQ_INV116 mod p`:

| Table | Index Bits | Sign Copies | Row Bytes | Stored Value |
|-------|------------|-------------|-----------|--------------|
| `SQ_0` | `115` | `1` | `64` | `SQ_K0 * s0^2 mod p` |
| `SQ_1` | `115` | `3` | `64` | `SQ_K1*s1^2 + SQ_INV116*(2*sgn*C0*(2^141-1)*s1 + sgn^2*C0^2) mod p` |
| `SQ_2` | `116` | `3` | `64` | `SQ_K2*s2^2 + SQ_INV116*2*sgn*C0*s2 mod p` |
| `SQ_M0` | `98` | `1` | `16` | exact integer `m * p0` (`< 2^98`) |
| `SQ_M1` | `94` | `1` | `16` | exact integer `(m*p1<<8) + (m*q0<<77) + (m^2<<50)` (`< 2^128`) |
| `SQ_M2` | `116` | `3` | `64` | full 256-bit `(((m*p2)<<166) + sgn*m*C0) mod p` |

- `SQ_M2` stores full 256-bit words `w[0..3]`, so `SQ_M2_ADD_BAD = 0` identically.
- `QS_MUL_CORE_83` (`83` insns verbatim) computes `x2..x5 + x19 * 2^256 === K_SQ * A * B (mod p)` with `x19 in [-5, +4]`.
- `C0_TBL[idx]` (`idx in 0..25`, `832 B` total) stores signed 256-bit two's-complement `(idx - 8) * C0 mod 2^256`. Adding `C0_TBL[x19 + 8]` with `x7 = asr(x19, 63)` and `adc x19, x7, xzr` exits in **1 single pass** whenever `0 <= R + x19 * C0 < 2^256` (failure probability `<= 5*C0/2^256 < 1.17e-9` for `QS_MUL`, `<= 9*C0/2^256 < 2.10e-9` for `X3B_SUM_PAIR`, `<= 17*C0/2^256 < 3.96e-9` for `Q_h`).
- `qs_mul_br_p256` measures identically **`105` steps (`104` insns + `ret`)** across every test pair, including explicit `x19 = -3` and `x19 = +2` edge cases. Rare 2nd-pass folds are billed in Row 13.

---

## 4. Real Equal-Sum Octad Lagrange Split + 48-Col `K8_01` + `K8_01[2] (54b in T_SPEC)` (Theorem 3)

Each X-pool holds `MX = 64` real NIST P-256 base points partitioned into `8` Equal-Sum Octads `h in 0..7`. Each octad holds `4` pairs `(X_{8h+2m}, X_{8h+2m+1})` (`m = 0..3`) sharing a common sum `s_h = x_{8h+2m} + x_{8h+2m+1} mod p`, with pair products `c_{h,m} = x_{8h+2m} * x_{8h+2m+1} mod p`, pair differences `d_{h,m} = x_{8h+2m+1} - x_{8h+2m} mod p` (`!= 0`), and relative shifts `Delta_{h,m} = c_{h,m} - c_{h,3} mod p` (`Delta_{h,3} = 0`).

Define:
- `U_h(x_Y) = P_{h,3}(x_Y) = x_Y^2 - s_h * x_Y + c_{h,3} mod p`
- `P_{h,m}(x_Y) = (x_Y - x_{8h+2m})(x_Y - x_{8h+2m+1}) = U_h(x_Y) + Delta_{h,m} mod p`
- `Q_h(x_Y) = prod_{m=0}^3 P_{h,m}(x_Y) = prod_{m=0}^3 (U_h(x_Y) + Delta_{h,m}) mod p`
- `L_{h,m}(x_Y) = l_slope * x_Y + l_const = (x_Y - x_{8h+2m+1}) / (K_SQ * d_{h,m}) mod p`

**48-Column 3-Window `K8_01[0..2]` (Full 256-bit `x_Y = x_0 + 2^{101} x_1 + 2^{202} x_2`):**
- `K8_01[0]` (`101b`, `2,048 B` row = `48 x 32 B <= 2,048 B`): `col * x_0 mod p`
- `K8_01[1]` (`101b`, `2,048 B` row): `col * (x_1 << 101) mod p`
- `K8_01[2]` (`54b`, third window of `T_SPEC["K8_01"]`, built in Row 8, `2,048 B` row): `const + col * (x_2 << 202) mod p`
- Columns `0..7`: `Q_0..Q_7` linear terms (higher degrees 2..7 in `K8_15`, `B^8` added in `fwd64_one_p256`)
- Columns `8..15`: `U_0..U_7` linear terms (`x_Y^2` added from `Y` frame)
- Columns `16..47`: all `32` distinct per-pair `L_q(x_Y)` linear polynomials (`q = 4h + m`).

**Exact `K_SQ` Exponent Chain (ONLY 3 `QS_MUL`s/octad + 1 `QS_MUL`/pair!):**
1. **`fwd64_one_p256`** (`1837` insns / 64 inc): starts from `acc_0 = K_SQ`, sums 18 terms (`B^8` + 17 `K8` banks) via `9` unrolled `ld64b` loads, produces `acc_8 = K_SQ^9 * prod_{h=0}^7 Q_h(x_Y)`.
2. **`p256_fe_inv_ct` + `p256_fe_mul_mont(K_SQ^{-1})`**: computes `inv_acc_8 = K_SQ^{-1} * acc_8^{-1}` (the `138`-insn `K_SQ^{-1}` scale is explicitly billed in Row 12!).
3. **`k8_prep_qs_p256`** (`1696` insns / 64 inc): unwinds downward through `h = 7..0`, telescoping all `Q_j` factors to emit `J_4[h] = K_SQ^{-1} * Q_h(x_Y)^{-1} mod p`.
4. **`octad_r4_core_p256`** (`599` insns / 8 inc):
   - Computes `t_0 = J_4[h]`, `t_1 = K_SQ*U*t_0`, `t_2 = K_SQ*U*t_1`, `t_3 = K_SQ*U*t_2` using **only 3 `QS_MUL`s**.
   - Latches `(t_0, t_1, t_2)` to `X3B_TRIG_BASE + {0, 64, 128}` (pure passive-wire slicing into live `(86, 85, 85)`-bit window indices!).
   - For each pair `m in 0..3`, sums the `9` raw stored `X3B` rows `(C_{m,k} * (w_i << sh_i)) mod p` (`5 x ld64b` from `X3B_ACT_BASE + 320*m`, where `C_{m,0} = a_{m,0}*K_SQ^3`, `C_{m,1} = a_{m,1}*K_SQ^2`, `C_{m,2} = a_{m,2}*K_SQ`) plus `t_3`, folding carry `x19 in [0..9]` via 1-shot `C0_TBL`:
     `Ip_{h,m} === K_SQ^2 / P_{h,m}(x_Y) (mod p)`.
   - All `96 = 8 * 4 * 3` per-octad-pair-term `X3B` tables (`108,086,391,056,891,904` banks total) are explicitly backed and billed in `T_SPEC`, `T_BUILD_ALL`, and `PEAK_BYTES`.
5. **`l_pair_2b_p256`** (`73` insns ceiling / 4 inc): reads pair `q`'s own column `16 + q` from `K8_01[0]`, `K8_01[1]`, and `K8_01[2] (54b in T_SPEC)`, producing exact `L_q(x_Y)`.
6. **`c1bsplit_l2_p256`** (`98` insns / 2 inc):
   - `z_even = K_SQ * Ip_q * L_q = (K_SQ^2 / d_q) / (x_Y - x_{2q})` (`c_even in [-5, +4]`)
   - `z_odd  = z_even + Ip_q = (K_SQ^2 / d_q) / (x_Y - x_{2q+1})` (`c_odd in [-5, +5]`)
   - Both share exact Toom-3 scale factor `sc_q = K_SQ^2 / d_q mod p` and feed **directly** into `eo_inc_hot_p256` with **zero** intermediate fold!

---

## 5. Carry-Propagated 50-Instruction `MUL_F192` and `G_GUARD = 24` (Lemma V-192)

Both `mul_f192_p256` and the inlined block inside `eo_inc_hot_p256` execute a true 192-bit carry-propagated `4 x 7 -> top 192b` torus multiplication (`50` insns):
- Group A (`4` `umulh` terms at weight `2^256`) -> carries into limb 1 (`x8`).
- Group B (`4` `mul`/`umulh` pairs at weight `(2^256, 2^320)`) -> `adds`/`adcs`/`adc` into `(x7, x8, x9)`.
- Group C (`4` `mul`/`umulh` pairs at weight `(2^320, 2^384)`) -> `adds`/`adc` into `(x8, x9)`.
- Group D (`4` `madd` terms at weight `2^384`) -> mod `2^64` into `x9`.

**Single-192-Bit Error Envelope:** `ERR_T192_LO = -5`, `ERR_T192_HI = 11` ULPs (5x `T192(fA_k)` rounding `[0, 5)`, `T192(c_u*C0*yY)` `[0, 1)`, `F448*fu` `[0, 1)`, `MUL_F192` truncation `[0, 4)`). Live-verified `[-4, +8]` ULPs across both `64` standalone real P-256 pairs AND all `256` real-octad E2E EC leaves.

**Guarded Comparison (`G_GUARD = 24`, `KEYBITS = 36`, `TAG_BITS = 168`):**
`ovf_scan_inl_check_p256` compares `(w_inl ^ q_incoming) >> 24 == 0`, giving:
- True-collision boundary-crossing probability: `p_guard_cross <= 11 / 2^24 <= 6.557e-07` (absorbed into `mu_eff = 12 * (1 - p_guard_cross)`).
- Bucket-boundary crossing (`bits 60..191`): `p_bucket_cross <= 22 / 2^60 <= 1.908e-17` per leaf.
- `eo_inc_hot_p256` uses `ld64b x0, [x21]` + preloaded pointers `x28, x27, x16, x17` (zero `mov`s, zero `add`s), `50`-insn `MUL_F192`, `7`-insn `c_u * T192(C0 * y_Y)` fold, `6`-insn `(+, -)` emission, and `2` direct `G -> H` `EM_J` `CAS` operations (`121` verbatim hot insns/inc).

---

## 6. Verbatim `yround`, `fe_inv`, and Table Builders

- `p256_fe_add_ct` (`18` insns), `p256_fe_sub_ct` (`17` insns), `p256_mont_red_exact` (`76` insns), `p256_fe_mul_mont` (`139` insns).
- `p256_fe_inv_ct`: fixed 256-iteration branchless Montgomery inversion (`77,834` exact insns, live `77,835` steps incl. `ret`).
- `p256_yround_step`: `138` exact insns (`YR_BLK = (YB - 1) * 3 * 138 = 105,570` exact insns for `YB = 256`).
- `p256_yprep_f448_cu`: `44` exact insns (live `45` steps incl. `ret`).
- `tbld_sq_p256`, `tbld_sq_m01_p256`, `tbld_qt_p256`, `tbld_x3b_p256`, `tbld_k8_p256`: all row-build costs in `T_SPEC` parsed directly via `_count_loop_body()`.

---

## 7. Exact Memory Map, Disjointness, and Capacity Tails

- `N_G = 2^60` (+1 control), `N_HOME = 2^88` (`N_REL = 0`), `N_BANK = 2^70`, `N_T = 31,553,266,155,435,896,078,336`, `N_T_X3B = 108,086,391,056,891,904`.
- All `G`, `H`, `B` regions strictly pairwise-disjoint and `< 2^64 B`. All `19` `SERVICE_ALIASES` pairwise-disjoint and disjoint from backed `G_REGIONS`.
- `PEAK_BYTES = 2627734106627221825060504170446247505430592 <= 2^140.914800 B < 2^142 B`.
- Exact Bernstein / Abel-summation / Janson failure budget:
  - `p_no_coll <= 6.144e-06`
  - `p_phase0_fail <= 3.100e-21`
  - `p_d_p2 <= 3.029e-28`
  - `p_d_cl <= 6.245e-17`
  - `p_d_rq <= 3.029e-28`
  - `p_d_f <= 3.196e-09`
  - `SQ_M2_ADD_BAD = 0`
  - `lo_run = 0.999993852543468`

---

## 8. Complete 26-Row Exact-`Fraction` Cost Ledger (Live-Generated)

All values below are emitted directly from `certificate.compute_certificate()` (`e_factor_ub = 0.257832`, `E_RUN <= 2^135.251241`, `E_TOTAL <= 2^133.892796`, `leaf_hot_per_inc = 338.7344`, `per_y_per_inc = 1.0031`):

| Row | Component | `log2` Upper | Share (%) |
|-----|-----------|--------------|-----------|
| 1 | Cold init + program load | `114.8827` | `0.0001` |
| 2 | Retained generator setup | `79.7998` | `0.0000` |
| 3 | Group messages (`MSG=256`) | `114.2420` | `0.0000` |
| 4 | Phase-0 `mu_2` Octad Wagner | `120.0514` | `0.0027` |
| 5 | Coin scalars | `106.3775` | `0.0000` |
| 6 | `X` setup | `83.0000` | `0.0000` |
| 7 | `xframe` + `fwd_const` | `81.0007` | `0.0000` |
| 8 | `T_BUILD_ALL` + barriers (`kernels_tbld.s`, incl. 96t `X3B` + 3-win `K8_01`) | `124.5690` | `0.0609` |
| 9 | `G` local init | `66.0000` | `0.0000` |
| 10 | `DC ZVA` zeroing (`zero_zva_2048`) | `126.0445` | `0.1692` |
| 11 | `H` cursor init | `92.3220` | `0.0000` |
| 12 | `leaf_hot` + `PER_Y_COST` (incl. `2x EM_J`, `K_SQ^-1`, real `X3B`) | `135.2453` | `99.5862` |
| 13 | Cold 2nd-pass `C0_TBL` / `X3B` / `Q_h` / carry fold fixups | `101.7454` | `0.0000` |
| 14 | Key canonicalization (`0`, 1D `x`) | `-inf` | `0.0000` |
| 15 | Emit (`EM_J` counted verbatim in Row 12) | `-inf` | `0.0000` |
| 16 | `ovf_scan` (`SWP` + guarded `G_GUARD=24` check) | `126.1334` | `0.1800` |
| 17 | Same-`X` exception reserve | `88.0000` | `0.0000` |
| 18 | Sibling `q`-match | `95.6740` | `0.0000` |
| 19 | Candidate listings | `90.3745` | `0.0000` |
| 20 | Bucket-boundary defect rows (`22/2^60`) | `79.2965` | `0.0000` |
| 21 | Candidate resolution (`E_CANDS_FP <= 2^90.5850`) | `114.1564` | `0.0000` |
| 22 | Phase-4 request serve | `108.6849` | `0.0000` |
| 23 | Generic wave exchange (`18-ERG`) | `98.2145` | `0.0000` |
| 24 | Global barriers | `118.4564` | `0.0009` |
| 25 | Phase control | `113.8847` | `0.0000` |
| 26 | Final output | `20.0000` | `0.0000` |

Exact rational claim: `CLAIM = least_grid_up(E_TOTAL / 1000, 10^15) = 12392701124977157 / 100000000000000 = 123.927011249771570`.

---

## 9. Static ISA Audit, `no-LS64` Disclosure, and Remaining Scope Notes

- **Static ISA Audit:** `0` `x18`/`w18`, `0` SIMD/FP/SVE, `0` `adrp`, `0` `LD64B`/`ST64B` violations, `x30` (LR) strictly preserved across all `33` global functions (`2,619` expanded scalar instructions).
- **Disclosed `no-LS64` Sensitivity:** Pure ARMv8.0-A expands every `ld64b`/`st64b` to 4 `ldp`/`stp` (`+85.50` insns/inc verbatim), giving `124.249658776518141` (above live M1 `124.228622298747497`, disclosed honestly).
- **Remaining Honest Scope Notes:**
  1. Passive-wire apertures (`SQ_T0..T2`, `X3B_TRIG`/`X3B_ACT`, `Z_TRIG`/`Z_ACT`, `H_ACT_0`, `B_LATCH`) are modeled behaviorally in `BankedP256Memory` (no cycle-accurate RTL/NoC simulation).
  2. `YR_WORDS = 1505` is the per-Y shared `YVIEW` frame write count; `p256_fe_inv_ct`, `p256_yround_step`, and `p256_yprep_f448_cu` are verbatim `.s`.
  3. `l_pair_2b_p256` and `u_pair_2b_p256` carry loops are charged at a conservative 2-iteration ceiling per half, and the rare 3rd carry iteration is explicitly billed in Row 13.
  4. `GEN_MUL = 912,688`, `T_BANK_OVERHEAD = 25 MiB`, `CAND_RES`, and `REQ_SERVE` match the exact `classical-group-work-v2` banked accounting parameters.

---

## 10. Cold-Read Refutation Resolution (`p256-w4-bulletproof` -> `p256-w5c-ship`)

| Refutation Item | Severity | Resolution in `p256-w5c-ship` |
|-----------------|----------|------------------------------------|
| `octad_r4_core_p256` chained `1/(P1P2P3)` + unbacked constant `X3B` | **BLOCKER** | Replaced with exact Equal-Sum Octad Lagrange split (3 `QS_MUL`s -> `t_0..t_3`) + real 3-window `(86+85+85)` `X3B_TRIG`/`X3B_ACT` passive-wire aperture (`96` tables/pool, `108,086,391,056,891,904` banks explicitly billed in `T_SPEC`, `T_BUILD_ALL`, `PEAK_BYTES`). |
| `c1bsplit_l2_p256` / `K8_01` single-column sharing & 202-bit coverage | **BLOCKER** | Implemented exact 48-col `2,048-B` 3-window `K8_01[0..2]` (`101+101+54b`, all three windows in `T_SPEC["K8_01"]`, built in Row 8; no `G_SUB_CONST` region in `G_REGIONS` or Row 7) giving per-pair `L_q(x_Y)` (col `16+q`) and exact 1-mul `c1bsplit_l2_p256` with `sc_q = K_SQ^2 / d_q`. |
| `c_ext` could reach `+5` in `c1bsplit_l2_p256` while `Z2_1` asserted `[-5,+4]` | **MAJOR** | Widened `Q_TBL_TOOM3` / `Z2_1` and `BankedP256Memory` assertion to `[-5, +5]` (11 values, verified inside signed 68-bit `[-8*2^64, 8*2^64)`) and explicitly tested both `c_ext = -5` and `c_ext = +5`. |
| Tautological `octad_r4_core_p256` / `c1bsplit_l2_p256` tests | **MINOR** | Added full non-tautological E2E test over 8 real Equal-Sum Octads (64 real NIST P-256 `X` points on curve) x 2 distinct real `Y` points (`256` EC leaves). |
| Stale Section 8 numbers in `proof.md` | **MINOR** | Regenerated live from `certificate.compute_certificate()`; headline scalars (`exact_claim_decimal`, exact rational, `e_run_log2_hi`, `e_total_log2_hi`) are asserted verbatim inside `evidence.py:_check_submission_and_proof()`. |
| `YR_BLK` comment `105,846` vs `105,570`; Block D `6-insn` vs `7-insn` | **MINOR** | Both comments corrected to match exact parsed values (`105,570` and `7-insn`). |
| `qs_mul_br_p256` edge carries `x19 = -3, +2` not individually exercised | **MINOR** | `test_core_primitives()` searches and asserts both `x19 = -3` and `x19 = +2` explicitly (105 steps identical on all pairs). |
| `submission.json` schema & stdin `{"seed": ...}` | **SCHEMA** | Matched `curvesmash` `llm-verifier` schema (`version, title, claims, experiments` + sorted `evidence` + `seed` `input_schema`); `evidence.py` accepts optional JSON `{"seed": ...}` on stdin. |

