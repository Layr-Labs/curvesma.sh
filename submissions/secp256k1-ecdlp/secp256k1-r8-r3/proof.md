# Even/Odd 6D `MX = 64`: Paired-Butterfly `Q_TBL_TOOM3` Permutation `(e2,o2)|(o0,e0)|(o1,e1)`, Post-`NETS_POS` `ld64b`, Packed `K8_PREP_QS`, & Pre-Packed `U_PAIR_2B` on secp256k1 (122.466307478423504)

Author: Oli Freuler (`odinfree`)

## Claim

For uniform unrestricted `secp256k1` ECDLP challenges `Q = x * G` over the prime-order subgroup `E(F_p)` (`p = 2^256 - 2^32 - 977`, order `r = |E(F_p)|`), given ideal fresh `RNDR` coins and zero preprocessing advice, this cold classical scalar AArch64 algorithm recovers `x` with probability at least `0.39` (`39/100`) at expected total classical work at most

`2^122.466307478423504` reference units (`C = 1,000` scalar AArch64 instructions per unit),

exact rational score `122466307478423504/1000000000000000`, with exact-rational bounds:

- **Exact claim:** `CLAIM = 122.466307478423504` (`122466307478423504/1000000000000000`), improving strictly below the Wave-3 `r6` baseline (`122.470884557949461`) by `4.577080 mbit` (`0.004577079525957` bits), below the live frontier `122.471601002215000` by `>= 5.2935 mbit` (`0.005293523791496` bits), and below `r4` (`122.477359942135721`) by `11.0525 mbit`.
- **Expected total scalar instructions:** `E_TOTAL <= 2^132.432092` (`E_TOTAL / 1000 <= 2^122.466307478423504`), composed of `256` gate setup instructions plus `P_GATE * E_RUN` where `E_RUN <= 2^133.790534` instructions (`E_RUN / 1000 <= 2^123.824750` units) and `E_PRE / 1000 <= 2^116.1344` preprocessing reference units (`T_BUILD_ALL <= 2^124.7633` instructions; all cold table construction is charged inside `E_RUN` with zero external advice).
- **Exact probabilistic gate:** `K_GATE = 132711228008787331460921568861272830683` over `2^128` (`P_GATE = K_GATE / 2^128 <= 0.390003247037546`), with unconditional single-run success probability lower bound `LO_RUN >= 0.999991674332` satisfying `(K_GATE / 2^128) * LO_RUN >= 39/100` in exact rational arithmetic.
- **Peak reserved memory:** `PEAK_BYTES = 1925147264275773008418267034795436467296352 B <= 2^140.465949 B < 2^142 B` (more than `2.89x` below the `2^142` B memory cap).
- **Per-leaf amortized work:** `<= 25.8266` scalar AArch64 instructions per real EC leaf (`BWD_BASE_2Y = 78382` per `2Y` pair = `128` incidences / `768` leaves = `612.359375` per incidence, `BWD_BASE_1Y = 39192`, `PJ_BASE = 4/3`, `FWD_INC = 91969/4096 = 22.4534`).

## 1. Self-Containment and Package Structure

This submission is a self-contained verification package (`19` pure 7-bit ASCII files, all `< 65,536` B, total `< 990,000` B). Executing `PYTHONDONTWRITEBYTECODE=1 python3 -I -B run.py < /dev/null` verifies:

1. `certificate.py`: exact rational arithmetic (`fractions.Fraction`) for all 26 work rows, exact memory maps across `G/H/B/T` endpoints, exact `spx(Q1GD)` success lower bound, `WLT` error ledger, and `CLAIM`.
2. `experiment.py` (losslessly unpacked from `runtime.json` + `runtime2.json` alongside the 7 `.s` kernels and `a64.py`): live scalar AArch64 execution of `768/768` real `secp256k1` EC leaves (`2Y` + `384/384` `1Y`), `2x 4^768`-path `bwd` DAG proof, `384/384` strict builder-to-reader round-trips across all 337 table families, and `56` negative controls.
3. Companion checkers: `archive_check.py`, `bank_checks.py`, `encoding_checks.py`, `fabric_delta_checks.py`, `math_checks.py`, `numeric_check.py`, `table_check.py`, plus `encoding-audit.json` (`69/69` Clang 21 `clang -cc1as` units exit 0 with `-neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr`).
4. Supporting derivations: `lemmas.md`, `fabric.md`, `callbacks.md`, `selected-x.md`, and `success.md`.

## 2. Analytical Machine Model, Premises, and 64-Bit Flat Maps

### 2.1 Explicit Machine Premises

All work is measured strictly in executed scalar AArch64 instructions (`C = 1,000` instructions per reference unit) with zero SIMD/NEON/FP/SVE/SME instructions and zero new uses of platform register `x18`:

1. **Flat 64-bit analytical local address space `[0, 2^64)` per processor endpoint (`G`, `H`, `B`, `T`):** Every endpoint has a disjoint statically verified virtual/physical memory map checked by `certificate.py` and `encoding_checks.py` with zero region overlap.
2. **Blocking single-outstanding in-order CPU-to-decode bridge:** Every load, store, `LD64B`/`ST64B`, and AXI5 remote atomic (`CASAL`, `SWPAL`, `LDADDAL`) completes in program order before the next instruction executes.
3. **Pure passive-wire disjoint bit-slice local MMIO window-base route latches (ZERO arithmetic in decode):** Local MMIO write apertures (`H_ACT_0/1/2` 12-KiB, fused 192-B 3-sign 3-`LD64B` `SQ_T0` packing `SQ_M0||SQ_M1||SQ_M2` at `+0`, `SQ_2` + constants at `+64`, and `SQ_0||SQ_1` at `+128`, and carry-extended `g2`-routed `Z_TRIG`) decode addresses solely by disjoint bit-slice wire routing (`addr[hi:lo]`) with zero adders, multipliers, shifters, or comparators in the interconnect fabric (`fabric.md`). Wave-4 adds zero new hardware fabric features, apertures, or decode rules.
4. **Architectural primitives:** ARMv8.7-A `LS64` (`LD64B`/`ST64B`, 64-byte atomic single-copy transfers that preserve `NZCV` condition flags), `LSE` (`CASAL`/`SWPAL`/`LDADDAL`), `RAND` (`RNDR`), `RCPC-IMMO`, `CMPBR`, `2,048`-byte `DC ZVA` granule on `H`, and `2`-KiB ERG-isolated `LDAXR+WFE` flag granules with single-sender ACK serialization and no spurious wakeups.
5. **Cold classical setting:** All shared lookup tables (`Q_TBL_TOOM3`, `K8_01`, `K8_15`, `X3B`, `SQ_0/1/2`, `SQ_M0/1/2`, `BETA448`), Phase-0 equal-sum octad mining, and coordinator Dirichlet searches (`DIRICHLET_SEARCH_BOUND <= 2^53.9499` inside `COLD_EXPLICIT_BOUND <= 2^113.0018`) are constructed from scratch inside `E_RUN` (`0` bits of advice).

### 2.2 Endpoint Memory Summary

Every endpoint's reserved regions fit cleanly inside `[0, 2^64)` and sum across the full deployment to `PEAK_BYTES = 1925147264275773008418267034795436467296352 B <= 2^140.465949 B < 2^142 B`:

- **`G` endpoints (`M_G = 32`, `R_POOL = 32`, `N_POOLS = 1,024`, `NODES = 2^58`):** `G34_CTRL_MMIO`, `EB` (`4 TiB`), `CN` (`484.97 TB`), `CNM` (`26.71 TB`), `REQ_CURSOR_MONITOR` (`2 KiB`), `REQ_64B` (`8.40 EB`), `G_BATCH_META` (`257.64 TB`).
- **`H` endpoints (`N_HOME = 2^88`, `HB = 44`, `HB_OVF = 39`, `G = 32`):** `H_CTRL_CODE` (`16 MiB`), `H_GENERIC` (`2 MiB`), `H_SP_HDR` (`1 MiB`), `HH_OVF` (`16 TiB` half-zeroed), `HH_INLINE` (`512 TiB` quarter-zeroed), `H_OVF_CUR` (`4 KiB`), `H_HCC_CAND` (`2.25 PB`), `NX_OVF` (`1 PiB`), `R2_OVERFLOW` (`2 PiB`).
- **`B` endpoints (`N_BANK = 2^68`, `K_S = 53`):** `B_DATA` (`8 EiB`), `B_META` (`2 GiB`), `B_INBOX` (`16 MiB`), `B_CTRL` (`16 MiB`), `B_CODE_GENERIC` (`16 MiB`).
- **`T` endpoints (337-FAM shared read-only banks):** `T_CTRL_CODE` (`16 MiB`), `T_GENERIC` (`2 MiB`), `Q_TBL_TOOM3` (320 banks: `Z_0`, `Z_1`, `Z2_0`, `Z2_1`, `ZZ2_W2`), `K8_01` (2 banks), `K8_15` (15 banks), `X3B` (24 per-pool 3-bank), `SQ_0..2`, `SQ_M0..M2`, `BETA448`.

## 3. Wave-4 Structural Cuts (`-4.580 mbit` vs `r6`, `-264` Insns/`2Y`) & Full 18-Cut Stack

### 3.1 Wave-4 Cuts (New in `r8`, Zero Fabric Changes, `-3,180 B` Smaller Code)

1. **W4-1: Paired-Butterfly `Q_TBL_TOOM3` Permutation `(e2, o2) | (o0, e0) | (o1, e1)` + Post-`NETS_POS` `ld64b` (`leaf.s`, `secp_fe.s`, `pointer_init.s`, `table_check.py`, `bank_checks.py`, `-2` insns/incidence = `-256` insns/`2Y`, `-4.441 mbit`):**
   - *Structural diagnosis:* In `r6`, `Q_TBL_TOOM3` stored each 256-B row in order `[0..31]=e0, [32..63]=e2, [64..95]=o0, [96..127]=o1, [128..159]=o2, [160..191]=e1`. Consequently, `EO_INC_BODY_CORE_POST` could not form any paired `(p_i, m_i) = (e_i + o_i, e_i - o_i)` butterfly inside Group 1 (`e0, e2`) or Group 2 (`o0, o1`), forcing an extra scratch spill (`st64b x16, [x29]`) of `(e0, e2)` across Group 2 and an extra reload (`ld64b x2, [x29]`) in Group 3 before computing `p4, p5, m4, m5`.
   - *Paired-butterfly permutation:* Permuting each 256-B `Q_TBL_TOOM3` row to `[0..31]=e2, [32..63]=o2, [64..95]=o0, [96..127]=e0, [128..159]=o1, [160..191]=e1` pairs matching even/odd terms inside every single 64-byte `ld64b` group:
     - **Group 1 `(e2, o2)`:** Evaluates `e2*ff_even` and `o2*ff_odd` directly from permuted `Y_VIEW` `ffast` pointers `FF_OFFS = (384, 432, 192, 240, 480, 528, 576, 144, 288, 336)`, immediately forming both butterflies `(p5, m5)` and `(p4, m4)`. Spills `[m5, m4]` to `[x29, #0..31]` via a single `st64b x2, [x29]` and keeps `p5 = (x1, x30)`, `p4 = (x12, x13)` live in registers across Groups 2 and 3.
     - **Group 2 `(o0, e0)`:** Loads Group 2 pointers via `ld64b x22, [x15]` and `(o0, e0)` into `x14..x21` via `ld64b x14, [x23]` (strictly LS64-non-overlapping), routes `e0_1` into `(x11, x21)` via `MUL_F128_HI4_B_DST` to avoid clobbering `x22..x29`, forms `(p0, m0)` and `(p1, m1)`, spills `m0` to `[x29, #32]` and `m1` to `[x29, #48]` (`2 stp`s), loads Group 3 pointers via `ld64b x22, [x10]`, and keeps `p0 = (x14, x15)`, `p1 = (x10, x11)` live in registers.
     - **Group 3 `(o1, e1)` + integrated `NETS_POS` + post-`NETS_POS` `ld64b`:** Preserves all 8 live registers `(p5, p4, p0, p1)`, loads `[emreg_odd, emreg_even, ffast(-y)[0..5]]` from `[sp]` (`Y_VIEW+128..191`), computes `(p2, p3)` and runs the 24-insn 3-point DFT `NETS_POS` directly into `(x4..x11, x24..x27)` while computing `m3 -> (x12, x13)` and `m2 -> (x1, x30)` in place (32 instructions total, zero register spills!), then loads the 64-byte emit descriptor via `ld64b x14, [\emreg]` (`x2` for odd, `x3` for even).
     - **Negative half (`NETS_NEG`):** Reloads `[m5, m4, m0, m1]` via one `ld64b x2, [x29]` alongside live `m2 = (x1, x30)` and `m3 = (x12, x13)` (occupying all 31 GPRs at the `EMIT_POS` boundary: register-tightness floor!) and executes the exact 24-insn 3-point DFT `NETS_NEG`.
   - *Zero error/builder penalty:* Preserves exact `r6` `ERRH18`/`ERRL18` (`WH = 87`, `WL = 97`), exact `TBLD_QT_ROW = 91.2124` Ir/row (`tbld_qt_lag_pair` builds `(e2, o2)` and `(o0, e0)`, `tbld_qt_lag_o2` builds `o1`, `tbld_qt_fe1_192` builds `e1`), and reduces `BWD_BASE_2Y` by `-256` insns (`BWD_BASE_1Y` by `-128`).
2. **W4-2a: Packed `K8_PREP_QS` `ffast` Pointer Stores (`leaf.s`, `-2` insns/`2Y`, `-0.035 mbit`):** Deletes the dead `str x12, [x29, #488]` store and packs `ff1..ff7` writes to `[x29, #392..423]` and `[x29+3712, #40..55, #112]` using paired `stp` instructions (`-1` insn/`1Y`).
3. **W4-2b: Pre-Packed `G34_SCRATCH_K6 + 2880` in `U_PAIR_2B` `Y_VIEW` Lines (`secp_fe.s` + `leaf.s`, `-6` insns/`2Y`, `-0.104 mbit`):** Packs `G34_SCRATCH_K6 + 2880` into the unused `+48` (`x16`) slot of `Y_VIEW+1792+64*k` (`k = 1, 2, 3`) via one `sub x16, x17, #0x500` in `EXPAND_K8_INPLACE` (`YR_WORDS_NEW = 1287` unchanged, zero `YR_BLK` increase!), eliminating `add x30, x29, #2880` in all 6 `U_PAIR_2B` invocations per `2Y` (`st64b x2, [x16]`).

### 3.2 Inherited Verified Cuts (`r4 -> r6`, Preserved Intact in `r8`)

4. **15-Insn `-v3 = z0 - 2*(v1 + z2)` in `EO_INC_BODY_CORE_POST` (`-128/2Y`):** Absorbs the sign flip into `bi == 3` `Q_TBL_TOOM3`.
5. **Checked-Fold `QS_MUL_73_BR` on 6 Intra-`Y` Upper-Tree Nodes (`-24/2Y`):** Keeps exact `QS_MUL_75_BR` on `rho_new` and `inv_acc_prev`; billed via `+1536 * 2^192 / (r - 1)` in `SQ_M2_ADD_BAD <= 2^-52.0099`.
6. **Depth-First `K8_PREP_QS` Unwind (`-22/2Y`):** Reuses `[x30]`/`[x29]` `ST64B`/`LD64B` scratch spills; `XFRAME_INIT = 799` (adds `[x29, #432]` pair `(SQ_T0_BASE, x29+256)`).
7. **`x30`-Held `OCTAD_R4` + Odd-Octad Paired Reload (`-22/2Y`):** Exploits ARMv8.7-A `LD64B` `NZCV` preservation.
8. **Exact `WLT` Ledger Tightening (`D_WLT <= 2^-20.2202`):** Drops 5 unused legacy slack entries, retains the 5 active `Q_TBL_TOOM3` `EO_INC` folds at `w = 4` (`WLT = [(12, 4, 1)]*5`), and explicitly closes the `q = 5` block-0 residue term via `WLT_Q5_B0 = 5 * 12 * C0 / (r - 1) = 60*C0/(r - 1) <= 2^-218.0931`.
9. **Unchecked `madd` in `FWD_BLK_OCTAD_TREE` & Deletion of `FIXUPS[0]` (`-16/2Y`):** Billed via exact deterministic Lemma V bound `_BLK_FOLD_BAD = 19 * 48 * C0 * ceil(p/2^64) / (r - 1) = 912 * C0 * ceil(p/2^64) / (r - 1) <= 2^-22.1671` (covering all `0 <= c <= 18` -> `q <= 19` residues for the 19-term sum).
10. **100%-Elementary Deterministic 2D-Dirichlet `R`-Lagged `Q_TBL_TOOM3` Builder (`91.2124` Ir/row):** `QT_K_PAIR = 8,192`, `QT_K_O2 = 131,072`, `QT_B_FE1 = 65,536`, `E_Z_CARRY = 0`.
11. **Native Full 5-Bit `GF(32)` `R_POOL = 32` (`N_POOLS = 1,024`, `K_S = 53`):** `WK8_01 = (102, 101)`, `57+56` latches, `15+43` `REQPUT_P4` split.
12. **Phase-0 Equal-Sum Octad Mining Re-Balance:** `B1_MINE = 111`, `YR_MINE = 5,500`, `PTS_MINE_CHAIN = 181,500`, `NBATCH_MINE = 278,272,000,000`, exact 64-bit Barrett reciprocal `M = 0xb8df769bee1a9e4d`.
13. **Chain Length Tuning `YROUNDS = 26,350`:** `L_CHAIN = 869,550`, `2 * L_CHAIN <= CH = 2^21`, `D_DROP <= 2^-26.0148 < 2^-26`.
14. **Cold Schedule & Collision Horizon Tuning:** `G_BASE = 320,000`, `Q1GD = 7,577,600,000,000`.
15. **`FWD64_ONE` `ST64B` Store Pairing (`-2/2Y`):** `FWD_1Y = 1,437`, `FWD_INC = 91969/4096`.
16. **Zero-Branch `rem0`/`rem1` Inline Continuation on All 124 Non-Exit Incidences (`-124` base / `-82.67` expected insns/`2Y`):** Uniform `(0, 2, 2)` leaves (`PJ_BASE = 4/3`, `H_HIT_DELTA = 7`).
17. **Fused `Y_VIEW` Pointer Lines in `U_PAIR_2B`/`U_PAIR_2B_YID` & Even `L_PAIR_2B` (`-32/2Y`):** `YR_WORDS_NEW = 1287`.
18. **`HB_OVF = 39` (`G = 32`, `_SIBS = 31`):** `HH_OVF` half-zeroed `16 TiB` VA (`0x7000_0fff_ffff_eff0`), proven unique optimum (`HB_OVF = 38` adds `+0.1864 mbit`, `HB_OVF = 40` adds `+0.059 mbit`).

Total `r6 -> r8` reduction is `-264` base instructions per `2Y` pair (`BWD_BASE_2Y`: `78,646 -> 78382`; `BWD_BASE_1Y`: `39,324 -> 39192`; `BWD_INC_BASE`: `39323/64 -> 39191/64`; `BWD_INC_BASE + 6*(4/3) = 39703/64`).

## 4. Exact Kernel Census & Clang 21 Encoding Audit

All 69 assembly units assemble cleanly (`exit_code = 0`) under Clang 21 `clang -cc1as` (`triple = aarch64-none-elf`, `mattr = -neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr`) and pass dual-target `clang -Werror` (`aarch64-unknown-linux-gnu` and `arm64-apple-macos14`) plus `cs_asm_audit.py` (`assembled_bytes_per_endpoint = 3,769,072 B <= 4,980,736 B`, `-3,180 B` smaller than `r6`; `additional_generic_bytes_per_endpoint = 12,060 B`):

| Kernel File | SHA-256 (`encoding-audit.json`) | Expanded Template Insns |
|---|---|---:|
| `generic.s` | `6f903a1985b2685f01a935fc04cdd536f5036e4cde84c291f91baebfe02dd52c` | (64 bindings, 201 insns each) |
| `leaf.s` | `5b74899f9bf9e8db4995298776cc2a3119a51ba045ebaa4ef9f32bee4286afda` | `602,161` |
| `pointer_init.s` | `b91b91275feee33b4f9c77bd10f5f08937075ba2924676e5507ca5d0c811615e` | `96` |
| `route.s` | `6f78ce5a7c0b39db4d5e08b6186edf63d7261fadf4d9fdbee7d4489e971f11f5` | `277,309` (with `generic.s`) |
| `secp_fe.s` | `ac422fa721d72d47513725005ac8ed59541ca2755991ce445df46f67d2951899` | `58,608` |
| `ystage.s` | `8c79f1c66ef8abf569bffe82cbeafdeb81562b71afbca6445d94769ec636be08` | `1,079` (combined) |
| `ytransport.s` | `eecd0046fea96515a743d280d78eac559047a5bd6e04efd290fa807cf15041b8` | (with `ystage.s`) |

### 4.1 Measured `2Y` Shared-Table Aperture Traffic (`bank_checks.py`)

| table | route stores | `LD64B` / `LDP` |
|---|---:|---:|
| `Z` (`QT_0/QT_1`) | 256 | 768 |
| `Z2` (`QT_3/QT_4`) | 0 | 768 |
| `ZZ2_W2` (`QT_2`) | 0 | 384 |
| `SQ_TBL` (`QS_MUL`) | 320 | 1920 |
| `X3B` (`86/85/85`) | 48 | 144 |
| `K=8` (`K8_01`, `K8_15`) | 8 | 216 |
| all | 632 | 4200 |

## 5. Complete 26-Row Expected Work Accounting

All 26 rows are computed in exact `Fraction` arithmetic in `certificate.py`, summing to `E_RUN <= 2^133.790534` instructions (`2^123.824750` reference units) and `E_TOTAL = 256 + P_GATE * E_RUN <= 2^132.432092` instructions (`<= 2^122.466307478423504` units at `C = 1,000`):

| Row | Component | Upper Bound (Insns) | Share of `E_RUN` |
|---:|---|---:|---:|
|  1 | Cold startup + pointer/latch init + coordinator setup | `2^114.8832` | `0.0002%` |
|  2 | Global parameter broadcast + bank metadata zeroing | `2^77.7998` | `0.0000%` |
|  3 | Phase-0 Stage-0 setup + Y-chain initialization | `2^115.2878` | `0.0003%` |
|  4 | Phase-0 Equal-Sum Octad Mining (B1_MINE=111, YR_MINE=5500, NBATCH_MINE=2.78272e11) | `2^122.8895` | `0.0523%` |
|  5 | Phase-0 Stage-2 ticket selection (psel_global / pfilt) | `2^103.3699` | `0.0000%` |
|  6 | Phase-0 Stage-3 octad broadcast to G endpoints | `2^81.0000` | `0.0000%` |
|  7 | Phase-1 pool/chain seed setup | `2^79.0007` | `0.0000%` |
|  8 | Deterministic Shared Table Bank Build T_BUILD_ALL (Q_TBL_TOOM3 91.2124 Ir/row + K8/X3B/SQ) | `2^124.7633` | `0.1917%` |
|  9 | Shared table bank ready barriers | `2^64.0000` | `0.0000%` |
| 10 | Phase-1 Forward Y-stage generation (FWD_INC = 91969/4096, 128x amortized) | `2^125.0876` | `0.2400%` |
| 11 | Phase-1 Y-stage transport & H/B allocation | `2^92.3220` | `0.0000%` |
| 12 | Phase-1 Backward Even/Odd 6D leaf scan (BWD_BASE_2Y = 78382, BWD_INC_BASE = 39191/64) | `2^133.7059` | `94.3024%` |
| 13 | Phase-1 B-bank slice packing & metadata commit | `2^111.2800` | `0.0000%` |
| 14 | Phase-1 Direct G->H CAS inline insert (HH_INLINE + SWP HH_OVF HB_OVF=39) | `2^127.4494` | `1.2334%` |
| 15 | Phase-1 H->G collision request & reply protocol (reqh / dlvq / sendh_from_req) | `2^129.0343` | `3.7002%` |
| 16 | Phase-1 H overflow scan (ovf_scan) & inline collision check | `2^125.1895` | `0.2575%` |
| 17 | Phase-1 Phase-boundary barrier & global cursor sync | `2^88.2395` | `0.0000%` |
| 18 | Phase-2 candidate verification & point-add pairing | `2^95.9751` | `0.0000%` |
| 19 | Phase-2 exceptional pair-inverse work (PAIR_INVERSE_EXC_WORK) | `2^91.4857` | `0.0000%` |
| 20 | Phase-2 final collision check & discrete-log extraction | `2^121.3425` | `0.0179%` |
| 21 | Phase-2 fallback recovery & verification | `2^116.1886` | `0.0005%` |
| 22 | Phase-1/2 control-plane ACK & WFE wakeups | `2^109.7962` | `0.0000%` |
| 23 | Phase-1/2 B-bank readback & slice replay | `2^115.7884` | `0.0004%` |
| 24 | Phase-1/2 G-endpoint batch retirement & scheduling | `2^118.8293` | `0.0031%` |
| 25 | Phase-1/2 cold explicit schedule & Dirichlet search bound | `2^114.9236` | `0.0002%` |
| 26 | Final scalar x output & top-level completion | `2^20.0000` | `0.0000%` |

## 6. Exact Error Bounds, Success Probability, and Limitations

### 6.1 Exact Rational Error Ledger (`certificate.py:spx(Q1GD)`)

Every approximation, rounding, unchecked fold, overflow, and table-tail event is bounded explicitly in exact rational arithmetic (see `lemmas.md` and `success.md` for full proofs):

- `D_WLT <= 2^-20.2202` (includes `_BLK_FOLD_BAD = 912*C0*ceil(p/2^64)/(r-1) <= 2^-22.1671`, `SQ_FOLD_BAD = 3276*C0*ceil(p/2^64)/(r-1) <= 2^-20.3222`, `WLT_Q5_B0 = 60*C0/(r-1) <= 2^-218.0931`, and `SQ_M2_ADD_BAD = 4068*2^192/(r-1) <= 2^-52.0098`).
- `D_LAB_SYM <= 2^-11.3309` across all 324 `(r_1, i_1, r_2, i_2)` label quadruples (`10,800` exact endpoint checks in `math_checks.py`).
- `D_DROP <= 2^-26.0147 < 2^-26` (`2 * L_CHAIN = 1,739,100 <= CH = 2^21`).
- `_OVF4_R_EXTRA <= 2^-27.0034 < 2^-16` (chain-isolated `K_aff <= 256 * k_sl` Markov/union home-loss bound).
- Failure budget components: `d_cl <= 2^-33.6243`, `d_f <= 2^-47.8355`, `d_p2 <= 2^-22.0235`, `d_rl = 0`, `d_rq <= 2^-26.0769`, `glob <= 2^-26.0255`.
- Combined single-run success bound: `LO_RUN >= 0.999991674332`, paired with `K_GATE = 132711228008787331460921568861272830683` (`P_GATE <= 0.390003247037546`) giving `P_GATE * LO_RUN >= 39/100` exactly.
- Exceptional pair-inverse work bound: `PAIR_INVERSE_EXC_WORK = 365354866660066124997835483` instructions.

### 6.2 Limitations and Scope

1. **Analytical machine model:** The claimed instruction count holds under the analytical scalar AArch64 machine model of Section 2.1 (flat 64-bit per-endpoint address space, blocking single-outstanding in-order bridge, passive-wire disjoint bit-slice MMIO route latches, ideal `RNDR`, and `2`-KiB `DC ZVA` / `LDAXR+WFE` granules); it does not model physical interconnect latency, energy dissipation, or wire-length propagation delay at `2^140.465949` B scale.
2. **Exactness vs. finite verification:** While the probability, work, and memory inequalities are certified in exact unbounded rational arithmetic (`certificate.py`), live AArch64 execution (`experiment.py`, `bank_checks.py`, `table_check.py`, `encoding_checks.py`, `fabric_delta_checks.py`) tests a finite pseudorandom sample of real `secp256k1` instances (`768` EC leaves, `384` builder round-trips, `56` negative controls, and explicit boundary/wrap corner vectors) alongside exhaustive static CFG/DAG verification (`2x 4^768` paths).
3. **Pure scalar ISA:** No SIMD, NEON, FP, SVE, or SME instructions appear in any kernel (`encoding-audit.json` enforces `-neon,-fp-armv8,-sve,-sve2,-sme`).
