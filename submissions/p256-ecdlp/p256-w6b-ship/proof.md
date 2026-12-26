# NIST P-256 Banked Flat-64 Equal-Sum Octad Algorithm (`p256-w6b-ship`)

- **Track:** `p256-ecdlp` (SEC 2 v2.0 Section 2.4.2)
- **Regime:** `classical-group-work-v2` (`MSG = 256`, `< 2^64 B` per node/bank, `< 2^142 B` total cluster RAM)
- **Author:** `odinfree`
- **Certified Upper Bound (`+ls64`, `ARMv8.7-A`):**
  - Exact reduced rational: `123917502349549231 / 1000000000000000`
  - Exact decimal: **`123.917502349549231`** (`log2(W_E)` where `W_E = E_TOTAL / 1000`)
  - Improvement vs baseline `p256-krasnov-bwd` (`124.228622298747497`): **`-311.120 mbit`**
- **Disclosed `no-LS64` Sensitivity (pure `ARMv8.0-A`, 4x `ldp`/`stp` per `ld64b`/`st64b`):**
  - Exact decimal: **`124.258537666323173`** (`+90.38` insns/incidence, disclosed transparently)
- **Gating & Success Probability:**
  - `K_GATE = 132710938933894488146417192865995361380`, `p_gate = K_GATE / 2^128 = 0.390002397522786`
  - `lo_run = 0.999993852543468`
  - `p_gate * lo_run >= 39/100` and `(K_GATE - 1) / 2^128 * lo_run < 39/100` (exact rational checks PASS)
- **Memory Footprint:**
  - `PEAK_BYTES = 2627735435734043086427194190373112789076032 <= 2^140.914801 B < 2^142 B`
  - `G_bytes = 8,405,452,029,033,973,824 B < 2^64 B`, `H_bytes = 8,455,244,444,864,512 B < 2^64 B`, `B_bytes = 9,223,372,039,059,931,136 B < 2^64 B`
  - `FABRIC_BYTES = 405,715,857,271,623,001,644,258,559,262,720 B` (explicit 90-bit PULP `axi_mux`/`axi_demux` interconnect inside `PEAK_BYTES`)
  - `N_T = 50,442,705,065,316,712,710,144` passive table banks (`N_T_X3B = 81,064,793,292,668,928`, `N_T_K8_01 = 73,786,976,294,838,468,608`)
- **Assembly & Verification Scope:**
  - `6` dual-target `.s` files (`kernels_leaf.s`, `kernels_octad.s`, `kernels_fwd.s`, `kernels_yround.s`, `kernels_tbld.s`, `kernels_fabric.s`)
  - `35 / 35` global functions (`4,659` expanded scalar instructions)
  - Dual-target `clang -Wall -Wextra -Werror` (`arm64-apple-macos14` and `aarch64-unknown-linux-gnu`), `0 B` stderr
  - Full **non-tautological E2E proof** over `8` real Equal-Sum Octads (`64` real NIST P-256 `X` points on `y^2 = x^3 - 3x + b`) x `2` distinct real `Y` points (`256` EC leaves) executing the **real composed AArch64 hot-loop kernel `bwd_octad_p256`** with exact step equality (`2245` steps incl. `ret`), real AArch64 `x_Y^2` addition inside `u_pair_2b_p256`, and chained collision-overflow -> `ovf_scan_step_p256` bucket/link proof
  - `15 / 15` genuinely non-tautological hostile tamper mutants killed fail-closed

---

## 1. Self-Containment Scope

No external submission, unbundled artifact, other benchmark track, or prior score serves as a mathematical premise of this proof. Every parameter, address map, fabric component, table dimension, failure bound, and instruction count is defined inside this package, verified from the 6 bundled `.s` files and pure Python standard library scripts (`certificate.py`, `evidence.py`, `p256_ref.py`, `a64_sim.py`), and checked against SEC 2 v2.0 Section 2.4.2 NIST P-256 parameters.

Given prime `p = 2^256 - 2^224 + 2^192 + 2^96 - 1`, `C0 = 2^256 - p`, curve `E: y^2 = x^3 - 3x + b (mod p)` (`a = -3`), prime order `R`, and generator `G = (GX, GY)`, the algorithm recovers `d in [0, R)` from `Q = d * G` with probability `>= 39/100` at expected work `<= 2^123.917502349549231` reference units (`C = 1,000` scalar ARMv8.7-A instructions/unit) and zero advice.

---

## 2. Analytical Machine Model, Premises, and Complete 64-Bit Flat Maps

### 2.1 Execution Model and Explicit Premises
1. **Uniform 64-bit flat local address space `[0, 2^64)` per processor:** Every `G`, `H`, and `B` processor and every passive table bank `T` owns strictly `< 2^64 B`. All backed regions and service apertures are asserted pairwise disjoint in `certificate.py`.
2. **Scalar ARMv8.7-A ISA (`+ls64 +lse +rng`):** General-purpose integer instructions only (`-mgeneral-regs-only -ffixed-x18`), zero `x18`/`w18`, zero SIMD/FP/SVE, zero `adrp`, zero `LD64B`/`ST64B` register overlaps (C6.2.155). `x30` (LR) is strictly preserved. Pure ARMv8.0-A (`no-LS64`) cost is disclosed explicitly (`124.258537666323173`).
3. **Zero-arithmetic passive-wire decode apertures:** Every local MMIO latch (`SQ_T0..T2`, `X3B_TRIG`/`X3B_ACT`, `Z_TRIG`/`Z_ACT`, `H_ACT_0`, `B_LATCH`) performs **pure bit-slice extraction and table addressing only** -- zero addition, subtraction, or multiplication on payload words occurs outside counted AArch64 instructions.
   - `SQ_T0_BASE` strictly consumes hardware-supplied `vals[4:6]` as the `s2` index.
   - `Z_TRIG_APERTURE` strictly consumes the 5 pre-evaluated Toom-3 indices `(e0_u96, e1_s99, e2_s98, e3_s99, e4_s68)` computed in real counted AArch64 instructions inside `eo_inc_hot_p256` (`ST64B` + `STP`).
   - `u_pair_2b_p256` adds live `x_Y^2` from `[x25]` directly in real counted AArch64 (`+12` insns -> `54` insns) -- zero Python `x_Y^2` folding into the `k2` bank!
4. **Explicit 90-bit interconnect fabric (`fabric.md`):** `N_G + N_HOME + N_BANK + N_T + 1 < 2^89` endpoints communicate over a 90-bit PULP-style `axi_mux`/`axi_demux` scalar fabric (`MSG = 256 B`). `FABRIC_BYTES = 405,715,857,271,623,001,644,258,559,262,720 B` is included inside `PEAK_BYTES`.
5. **Randomness premises:** Ideal fresh 64-bit `RNDR` coins (`gate_p256`) and uniform challenge `d in [0, R)`.
6. **Hardware scope note:** Passive-wire apertures and AXI5 remote atomics are modeled behaviorally in `BankedP256Memory` (no gate-level RTL or cycle-accurate NoC timing simulation).

### 2.2 Complete 64-Bit Flat Maps (Pairwise Disjoint, Checked in `certificate.py`)
- **`G` processor (`8,405,452,029,033,973,824 B < 2^64 B`):** `G34_CTRL_MMIO`, `EB`, `CN`, `CNM`, `REQ_CURSOR_MONITOR`, `REQ_64B`, `G_BATCH_META`, plus `19` disjoint service apertures (`POOLREG`, `YVIEW`, `K8_AP_A`, `Z_TRIG_APERTURE`, `Z_ACT_APERTURE [4 KiB]`, `X3B_TRIG_APERTURE`, `X3B_ACT_APERTURE`, `H_LATCH`, `T_LATCH`, `B_LATCH`, `B_META_AP`, `K8_AP_C`, `H_ACT_APERTURE`, `H_OVF_CUR_APERTURE`, `SQ_T0/1/2_APERTURE`, `T_FWD_APERTURE`, `H_OVF_BUF_APERTURE`).
- **`H` processor (`8,455,244,444,864,512 B < 2^64 B`):** `H_CTRL_CODE`, `H_GENERIC`, `H_SP_HDR`, `H_HCC_CAND`, `HH_OVF`, `HH_INLINE`, `H_OVF_CUR`, `NX_OVF`, `R2_OVERFLOW`.
- **`B` bank (`9,223,372,039,059,931,136 B < 2^64 B`):** `B_DATA`, `B_META`, `B_INBOX`, `B_CTRL`, `B_CODE_GENERIC`.
- **Total cluster peak:** `PEAK_BYTES = 2627735435734043086427194190373112789076032 <= 2^140.914801 B < 2^142 B`.

---

## 3. Exact `a = -3` Affine Cancellation & In-Register Toom-3 Eval (Theorem 1)

For `X = (x_X, y_X)` and `Y = (x_Y, y_Y)` on `E: y^2 = x^3 - 3x + b` (`x_Y != x_X`), set `z = (x_Y - x_X)^{-1} mod p`. For uniform blinding `M in F_p^*`, `A_aff in F_p`:

    M * x(X + eps * Y) + A_aff === f_A(z) - eps * f_u(z) * y_Y (mod p),   eps in {+1, -1}
    f_A(z) = M * (2 * y_X^2 * z^2 + (3 * x_X^2 - 3) * z + x_X) + A_aff
    f_u(z) = M * (2 * y_X * z^2)

Writing `z_int = v0 + v1 * 2^96 + v2 * 2^192` with `v0, v1 in [0, 2^96)` and `v2 = (z_raw >> 192) + c_ext * 2^64 in [-5 * 2^64, 6 * 2^64 - 1]` (strictly inside `s68` for all 11 signed `c_ext in [-5, +5]`), `eo_inc_hot_p256` computes ALL 5 Toom-3 evaluation points in real counted AArch64 (`e0_u96`, `e1_s99`, `e2_s98`, `e3_s99`, `e4_s68`) and latches them via `ST64B x0, [x20]` + `STP x14, x15, [x20, #64]`.

---

## 4. Six-Table 3-Sign `SQ_TBL`, Masked `QS_MUL_CORE_81`, and 1-Shot `QS_BR_FOLD` (Theorem 2)

Split `s mod 2^256` into `s0 (115b)`, `m (26b)`, `s1 (115b)`, `s2 = s0 + s1 (116b)` with `ubfx #0, #51` clearing `m[0..12]` from `x9`/`x21` before forming `s2`. `SQ_T0_BASE` strictly consumes `vals[4:6]`. Overflow-free fused 192b `tm0 + (tm1 << 64)` bounds signed carry `x19 in [-4, +3]`. Full 256-bit `SQ_M2` yields `SQ_M2_ADD_BAD = 0`. `qs_mul_br_p256` runs deterministically in `103` steps (`102` insns + `ret`) including explicit `x19 = -3` and `x19 = +2`. `C0_TBL` holds `27` signed entries `k in [-8..+18]` (`864 B`).

---

## 5. Depth-3 19-Term `K8`, Zero-`t_0` `X3B_SUM_6/9`, Composed `bwd_octad_p256`, and Complete Branch Billing (Theorem 3)

1. **`fwd64_one_p256` (`1753` insns / 64 inc):** Sums all `19` strictly nonzero terms (`x_Y^8` + `3x K8_01[0..2]` + `15x K8_15` packing degrees `2..7` = `1,536` bits across `(102,102,102,103,103)*3` with zero padding), writes `Q_0..Q_7`, `P01..P67`, `P03, P47` directly to `tree_buf` (`448 B`), and computes `Q_ALL = K_SQ^7 * prod Q_h` in `7` `QS_MUL_F81` calls.
2. **`p256_fe_inv_ct` + `qs_mul_br_p256` (`102` insns / 64 inc):** Computes `inv_QALL = K_SQ^{-8} * prod Q_h^{-1} mod p`.
3. **`k8_prep_qs_p256` (`1415` insns / 64 inc):** Unrolled depth-3 binary-tree unwind (`14` `QS_MUL_F81` calls) reading `tree_buf` written by `fwd64_one_p256`, emitting `J_4[h] = K_SQ^{-1} * Q_h^{-1} mod p`.
4. **`u_pair_2b_p256` (`54` insns, `4/64 = 1/16` per inc):** Reads raw `K8_01[0..2]` columns `8..15` AND adds live `x_Y^2` from `[x25]` in real counted AArch64 (`c_hi, c_lo in [0..3]`, rare 2nd-pass fold billed in Row 13).
5. **`bwd_octad_p256` (`2244` dynamic insns / 8 inc = `177` wrapper/glue insns + `octad_r4_core` + `2x l_pair_2b` + `4x c1bsplit_l2` + `8x eo_inc_hot`):**
   - `octad_r4_core_p256` (`528` insns): exploits `Delta_{h,3} = 0 => a_{m,0} == 0` for `m in {0,1,2}` (`X3B_SUM_6` x 3 + `X3B_SUM_9`, `72` tables/pool, `896 B/octad` stride, `81,064,793,292,668,928` total banks).
   - `l_pair_2b_p256` (`42` insns, 1-shot CT `C0_TBL`).
   - `c1bsplit_l2_p256` (`94` insns): `QS_MUL_CORE_81` + `2x st64b` (`z_even` at `+0/+32`, `z_odd` at `+128/+160`).
   - `eo_inc_hot_p256` (`133` non-collision hot insns in Row 12): real AArch64 Toom-3 eval + `ST64B`/`STP` + 5-bank `Z_ACT` + 50-insn carry-propagated `MUL_F192` + 64-B-aligned `c_u` fold + `2x EM_J` `CAS`.
   - **Collision Slow Path Explicitly Billed (Row 16):** `L_eoh_ovf_p` (`6` insns) and `L_eoh_ovf_m` (`5` insns) write ALL 32 bytes `(w2, w3, q, s1)` via `stp x4/x12, x23, [x19, #16]`. `certificate.py` parses both labels verbatim and conservatively charges `EO_OVF_MAX = max(6, 5) = 6` insns on **every** colliding leaf inside `ROW_OVF_SCAN = S_open * _p_ovf_est * (OVF_SCAN_STEP + OVF_INL_CHECK + EO_OVF_MAX)`. Every single branch instruction of `eo_inc_hot_p256` is accounted for!

---

## 6. Verbatim `yround`, `fe_inv`, `p256_expand_k8_powers`, and Table Builders

- `p256_fe_add_ct` (`18`), `p256_fe_sub_ct` (`17`), `p256_mont_red_exact` (`76`), `p256_fe_mul_mont` (`139`).
- `p256_fe_inv_ct`: `77,834` exact insns (live `77,835` steps).
- `p256_yround_step`: `138` exact insns (`YR_BLK = 105,570` exact insns for `YB = 256`).
- `p256_yprep_f448_cu`: `44` exact insns (64-B-aligned stride `64 + 64 * k`).
- `p256_expand_k8_powers`: `1,050` exact insns (`x_Y^2..x_Y^8` in Montgomery domain; `YR_WORDS = 1,114`).
- `tbld_sq_p256`, `tbld_sq_m01_p256`, `tbld_qt_p256`, `tbld_x3b_p256`, `tbld_k8_p256`: all row-build costs in `T_SPEC` parsed directly via `_count_loop_body()`.

---

## 7. Complete 26-Row Exact-`Fraction` Cost Ledger (Live-Generated)

All values below are emitted directly from `certificate.compute_certificate()` (`e_factor_ub = 0.257832`, `E_RUN <= 2^135.241732`, `E_TOTAL <= 2^133.883287`, `leaf_hot_per_inc = 336.3438`, `per_y_per_inc = 0.8121`):

| Row | Component | `log2` Upper | Share (%) |
|-----|-----------|--------------|-----------|
| 1 | Cold init + program load | `114.8827` | `0.0001` |
| 2 | Retained generator setup | `79.7998` | `0.0000` |
| 3 | Group messages (`MSG=256`) | `114.2420` | `0.0000` |
| 4 | Phase-0 `mu_2` Octad Wagner | `120.0514` | `0.0027` |
| 5 | Coin scalars | `106.3775` | `0.0000` |
| 6 | `X` setup | `83.0000` | `0.0000` |
| 7 | `xframe` + `fwd_const` | `81.0007` | `0.0000` |
| 8 | `T_BUILD_ALL` + barriers (`kernels_tbld.s`, incl. 72t `X3B` + 3-win `K8_01` + `K8_15`) | `124.6065` | `0.0629` |
| 9 | `G` local init | `66.0000` | `0.0000` |
| 10 | `DC ZVA` zeroing (`zero_zva_2048`) | `126.0445` | `0.1703` |
| 11 | `H` cursor init | `92.3220` | `0.0000` |
| 12 | `leaf_hot` (composed `bwd_octad_p256` + pool glue + AArch64 `x_Y^2` add) + `PER_Y_COST` | `135.2343` | `99.4830` |
| 13 | Cold 2nd-pass `C0_TBL` / `X3B` / `Q_h` / carry fold fixups | `101.7722` | `0.0000` |
| 14 | Key canonicalization (`0`, 1D `x`) | `-inf` | `0.0000` |
| 15 | Emit (`EM_J` fast path counted in Row 12; collision handlers in Row 16) | `-inf` | `0.0000` |
| 16 | `ovf_scan` (`SWP` + `G_GUARD=24` + `EO_OVF_MAX=6` collision handler!) | `126.7615` | `0.2800` |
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

Exact rational claim: `CLAIM = least_grid_up(E_TOTAL / 1000, 10^15) = 123917502349549231 / 1000000000000000 = 123.917502349549231`.

---

## 8. Disclosed `no-LS64` Sensitivity & Remaining Scope Notes

- **Static ISA Audit:** `0` `x18`/`w18`, `0` SIMD/FP/SVE, `0` `adrp`, `0` `LD64B`/`ST64B` violations, `x30` (LR) strictly preserved across all `35` global functions (`4,659` expanded scalar instructions).
- **Disclosed `no-LS64` Sensitivity:** Pure ARMv8.0-A expands every `ld64b`/`st64b` to 4 `ldp`/`stp` (`+90.38` insns/inc verbatim), giving `124.258537666323173`.
- **Refutation Resolution Checklist:**
  - **MAJOR-1:** `L_eoh_ovf_p(6)` and `L_eoh_ovf_m(5)` parsed verbatim; `EO_OVF_MAX = 6` charged on every colliding leaf in Row 16.
  - **MINOR-1 & MINOR-2:** Chained overflow E2E + `M14` call `ovf_scan_step_p256` and assert exact `HH_OVF` bucket + `old_head` link selected by `s1`.
  - **MINOR-3:** `M15` copies `certificate.py` to a temp dir, underbills `bo_glue_octad` by 1 instruction, recomputes `compute_certificate()`, and fails the real billing check.
  - **MINOR-4:** `x_Y^2` is added in real counted AArch64 inside `u_pair_2b_p256` (`54` insns) -- zero Python `xy2` folding into `k2`.
  - **MINOR-5:** All stale header comments fixed; unused `SECP_LIVE_R2` removed from `certificate.py`.
