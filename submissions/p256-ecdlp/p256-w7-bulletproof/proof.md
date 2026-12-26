# NIST P-256 Banked Flat-64 Equal-Sum Octad Algorithm (`p256-w7-bulletproof`)

- **Track:** `p256-ecdlp` (SEC 2 v2.0 Section 2.4.2)
- **Regime:** `classical-group-work-v2` (`MSG = 256`, `< 2^64 B` per node/bank, `< 2^142 B` total cluster RAM)
- **Author:** `odinfree`
- **Certified Upper Bound (`+ls64`, `ARMv8.7-A`, incl. `+0.0005` mbit cushion):**
  - Exact reduced rational: `123979500206711843 / 1000000000000000`
  - Exact decimal: **`123.979500206711843`** (`least_grid_up(E_TOTAL/1000, 10^15) + 5e-7`)
  - Improvement vs baseline `p256-krasnov-bwd` (`124.228622298747497`): **`-249.122 mbit`**
- **Disclosed `no-LS64` Sensitivity (pure `ARMv8.0-A`, 4x `ldp`/`stp` per `ld64b`/`st64b`):**
  - Exact decimal: **`124.323451338900196`** (`+95.25` insns/incidence, disclosed transparently)
- **Gating & Success Probability:**
  - `K_GATE = 132710938933894488146417192865995361380`, `p_gate = K_GATE / 2^128 = 0.390002397522786`
  - `lo_run = 0.999993852543468`
  - `p_gate * lo_run >= 39/100` and `(K_GATE - 1) / 2^128 * lo_run < 39/100` (exact rational checks PASS)
- **Memory Footprint:**
  - `PEAK_BYTES = 2627735435734062893467822756457528354932800 <= 2^140.914801 B < 2^142 B`
  - `G_bytes = 8,405,452,046,213,843,008 B < 2^64 B` (includes `BATCH_TREE_BUF = 17,179,869,184 B` for `R_POOL * (448+64) * CH`!)
  - `H_bytes = 8,455,244,444,864,512 B < 2^64 B`, `B_bytes = 9,223,372,039,059,931,136 B < 2^64 B`
  - `FABRIC_BYTES = 405,715,857,271,623,001,644,258,559,262,720 B` (explicit 90-bit PULP `axi_mux`/`axi_demux` interconnect inside `PEAK_BYTES`)
  - `N_T = 50,442,705,065,316,712,710,144` passive table banks (`N_T_X3B = 81,064,793,292,668,928`, `N_T_K8_01 = 73,786,976,294,838,468,608`, `K8_01 = 48 cols`, `K8_15 = 8 octad cols`)
- **Assembly & Verification Scope:**
  - `7` dual-target `.s` files (`kernels_leaf.s`, `kernels_octad.s`, `kernels_fwd.s`, `kernels_batch.s`, `kernels_yround.s`, `kernels_tbld.s`, `kernels_fabric.s`)
  - `38 / 38` global functions (`5,202` expanded scalar instructions)
  - Dual-target `clang -Wall -Wextra -Werror` (`arm64-apple-macos14` and `aarch64-unknown-linux-gnu`), `0 B` stderr
  - Full E2E verification: real Montgomery batch inversion (`K=8`), leaf-dependent distinct `s1_p != s1_m` overflow -> `HH_OVF` bucket proof, `p256_expand_k8_powers` (std-domain `x_Y^1..x_Y^8`) -> `k8_gather_octad_p256` -> `fwd64_one_p256` -> `k8_prep_qs_p256` -> composed `bwd_octad_p256` over `256` real NIST P-256 EC leaves
  - `19 / 19` genuinely non-tautological hostile tamper mutants killed fail-closed

---

## 1. Self-Containment Scope

No external submission, unbundled artifact, other benchmark track, or prior score serves as a mathematical premise of this proof. Every parameter, address map, fabric component, table dimension, failure bound, and instruction count is defined inside this package, verified from the 7 bundled `.s` files and pure Python standard library scripts (`certificate.py`, `evidence.py`, `p256_ref.py`, `a64_sim.py`).

## 2. Analytical Machine Model, Premises, and Complete 64-Bit Flat Maps

1. **Uniform 64-bit flat local address space `[0, 2^64)` per processor:** Every `G`, `H`, `B`, and `T` owns strictly `< 2^64 B`. All backed regions and service apertures are asserted pairwise disjoint in `certificate.py`.
2. **Scalar ARMv8.7-A ISA (`+ls64 +lse +rng`):** General-purpose integer only (`-mgeneral-regs-only -ffixed-x18`), zero `x18`/`w18`, zero SIMD/FP/SVE, zero `adrp`, zero C6.2.155 overlaps, `x30` strictly preserved.
3. **Zero-arithmetic passive-wire decode apertures:** Every MMIO latch (`SQ_T0..T2`, `X3B_TRIG`/`X3B_ACT`, `Z_TRIG`/`Z_ACT`, `K8_AP_A`/`K8_AP_C`, `H_ACT_0`, `B_LATCH`) performs pure bit-slice extraction and table lookup only.
   - `SQ_T0_BASE` strictly consumes hardware `vals[4:6]` (`s2` w/ `ubfx #0,#51` mask).
   - `Z_TRIG_APERTURE` strictly consumes the 5 AArch64-evaluated Toom-3 indices `(e0_u96, e1_s99, e2_s98, e3_s99, e4_s68)`.
   - `K8_AP_A` strictly consumes standard-domain `x_Y^1..x_Y^7` produced by `p256_expand_k8_powers` and latched by `k8_gather_octad_p256`.
   - `u_pair_2b_p256` adds live `x_Y^2` from `[x25]` in real counted AArch64 (`54` insns).
4. **Explicit 90-bit PULP `axi_mux`/`axi_demux` interconnect (`fabric.md`):** `FABRIC_BYTES = 405,715,857,271,623,001,644,258,559,262,720 B` included inside `PEAK_BYTES`.
5. **Hardware scope note:** Passive-wire apertures and AXI5 atomics are modeled behaviorally in `BankedP256Memory` (no gate-level RTL or cycle-accurate NoC timing simulation).

## 3. Exact `a = -3` Cancellation, Masked `QS_MUL_CORE_81`, and Real Batch Inversion

- **Affine Cancellation:** `M*x(X + eps*Y) + A_aff === f_A(z) - eps*f_u(z)*y_Y (mod p)` for `z = (x_Y - x_X)^{-1}`, `c_ext in [-5, +5]`, 50-insn carry-propagated `MUL_F192` (`diff192 in [-5, +11]`), `G_GUARD = 24` (`KEYBITS = 36`, `TAG_BITS = 168`).
- **`QS_MUL_CORE_81`:** Fused 192b `tm0+(tm1<<64)` + `ubfx #0, #51` clearing `m[0..12]` on both `+` and `-` halves (`x19 in [-4,+3]`; `qs_mul_br_p256` deterministic `103` steps).
- **Real Montgomery Batch Inversion (`kernels_batch.s`):**
  - `batch_inv_fwd_step_p256` (`98` insns/Y): `prefix[k] = K_SQ * prefix[k-1] * Q_ALL[k]`, stored into per-G `BATCH_TREE_BUF` (`17,179,869,184 B` = `R_POOL * (448+64) * CH`, explicitly in `G_REGIONS` and `PEAK_BYTES`!).
  - Single `p256_fe_inv_ct` (`77,834` insns) + `qs_mul_br_p256(K_SQ^{-2} * R^{-1})` (`102` insns) per `CH * MX = 2^21 * 64` incidences.
  - `batch_inv_bwd_step_p256` (`198` insns/Y): 2 `QS_MUL_B81` muls unwinding `inv_QALL_scaled[k] = K_SQ^{-1} * Q_ALL[k]^{-1}` and `acc_next = K_SQ * acc * Q_ALL[k]`.
  - Live-verified against individual `pow(q, P-2, P)` across `K = 8` real values.

## 4. Standard-Domain `K8` Gather, Depth-3 Tree, Zero-`t_0` `X3B`, and Leaf-Dependent `s1`

1. **`p256_expand_k8_powers` (`1,751` insns):** Computes and converts ALL 8 powers `x_Y^1..x_Y^8` to standard domain mod `p` (`YR_WORDS = 1,815`).
2. **`k8_gather_octad_p256` (`691` dynamic insns / 64 inc):** Latches `x_Y^1..x_Y^7` into `K8_AP_A` (`4x ST64B`), writes `x_Y^8` to all 8 octads, reads all `18` banks from `K8_AP_C` (`72x ld64b`), and writes all `8 * 19` contiguous octad-major 32-B terms into `[x6]` (640-B stride, **zero Python assembly of `[x7]`**!).
3. **`fwd64_one_p256` (`1753` insns) -> `batch_inv` (`296` insns) -> `k8_prep_qs_p256` (`1415` insns):** Writes `Q_0..Q_7` directly to `tree_buf`; unwinds with `7 + 3 + 14 = 24` `QS_MUL` calls total per 64 incidences.
4. **`u_pair_2b_p256` (`54` insns, `4/64 = 1/16`) & `bwd_octad_p256` (`2244` dynamic insns / 8 inc):** `octad_r4_core_p256` (`528` insns, `X3B_SUM_6` x3 + `X3B_SUM_9`, `72` tables/pool), `2x l_pair_2b_p256` (`42` insns), `4x c1bsplit_l2_p256` (`94` insns), `8x eo_inc_hot_p256` (`133` hot insns).
5. **Leaf-Dependent `s1` in Collision Handlers (Row 16):** `L_eoh_ovf_p` (`8` insns) and `L_eoh_ovf_m` (`7` insns) execute `ubfx x1, x4/x12, #20, #44; orr x1, x23, x1, lsl #5; stp x4/x12, x1, [x19, #16]`, routing distinct colliding leaves to distinct `HH_OVF` buckets. `EO_OVF_MAX = 8` is conservatively billed on every colliding leaf in Row 16.
6. **Exact `T_SPEC` Column Billing:** `K8_01` billed at **`48`** columns; `K8_15` billed at **`8`** octad columns.

## 5. Complete 26-Row Exact-`Fraction` Cost Ledger (Live-Generated)

All values below are emitted directly from `certificate.compute_certificate()` (`e_factor_ub = 0.257832`, `E_RUN <= 2^135.303730`, `E_TOTAL <= 2^133.945284`, `leaf_hot_per_inc = 350.7344`, `per_y_per_inc = 1.1544`):

| Row | Component | `log2` Upper | Share (%) |
|-----|-----------|--------------|-----------|
| 1 | Cold init + program load | `114.8827` | `0.0001` |
| 2 | Retained generator setup | `79.7998` | `0.0000` |
| 3 | Group messages (`MSG=256`) | `114.2420` | `0.0000` |
| 4 | Phase-0 `mu_2` Octad Wagner | `120.0514` | `0.0026` |
| 5 | Coin scalars | `106.3775` | `0.0000` |
| 6 | `X` setup | `83.0000` | `0.0000` |
| 7 | `xframe` + `fwd_const` | `81.0007` | `0.0000` |
| 8 | `T_BUILD_ALL` + barriers (`48`-col `K8_01`, `8`-col `K8_15`, `72`t `X3B`) | `124.8369` | `0.0707` |
| 9 | `G` local init | `66.0000` | `0.0000` |
| 10 | `DC ZVA` zeroing (`zero_zva_2048`) | `126.0445` | `0.1632` |
| 11 | `H` cursor init | `92.3220` | `0.0000` |
| 12 | `leaf_hot` (`k8_gather` + `fwd64` + `batch_inv` + `k8_prep` + `u_pair` + `bwd_octad`) + `PER_Y_COST` | `135.2960` | `99.4628` |
| 13 | Cold 2nd-pass `C0_TBL` / `X3B` / `Q_h` / carry fold fixups | `101.7883` | `0.0000` |
| 14 | Key canonicalization (`0`, 1D `x`) | `-inf` | `0.0000` |
| 15 | Emit (`EM_J` fast path in Row 12; leaf-dependent `s1` collision handlers in Row 16) | `-inf` | `0.0000` |
| 16 | `ovf_scan` (`SWP` + `G_GUARD=24` + `EO_OVF_MAX=8` leaf-dependent `s1`!) | `126.9219` | `0.2998` |
| 17 | Same-`X` exception reserve | `88.0000` | `0.0000` |
| 18 | Sibling `q`-match | `95.6740` | `0.0000` |
| 19 | Candidate listings | `90.3745` | `0.0000` |
| 20 | Bucket-boundary defect rows (`22/2^60`) | `79.2965` | `0.0000` |
| 21 | Candidate resolution (`E_CANDS_FP <= 2^90.5850`) | `114.1564` | `0.0000` |
| 22 | Phase-4 request serve | `108.6849` | `0.0000` |
| 23 | Generic wave exchange (`18-ERG`) | `98.2145` | `0.0000` |
| 24 | Global barriers | `118.4564` | `0.0008` |
| 25 | Phase control | `113.8847` | `0.0000` |
| 26 | Final output | `20.0000` | `0.0000` |

Exact rational claim (incl. `+0.0005` mbit cushion): `CLAIM = 123979500206711843 / 1000000000000000 = 123.979500206711843`.

## 6. Disclosed `no-LS64` Sensitivity & Verification Summary

- **Static ISA Audit:** `0` `x18`/`w18`, `0` SIMD/FP/SVE, `0` `adrp`, `0` `LD64B`/`ST64B` violations, `x30` strictly preserved across `38` global functions (`5,202` insns).
- **Disclosed `no-LS64` Sensitivity:** `124.323451338900196` (`+95.25` insns/inc).
- **PR #7675 Defects Closed:** Real Montgomery batch inversion (`M16`), leaf-dependent `s1` (`M17`), exact `K8_01=48` / `K8_15=8` `T_SPEC` columns (`M18`), std-domain `p256_expand_k8_powers` + real `k8_gather_octad_p256` (`M19`).
