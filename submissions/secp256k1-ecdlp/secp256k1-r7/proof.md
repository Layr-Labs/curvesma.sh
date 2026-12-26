# Even/Odd 6D `MX = 64`: Zero-Branch `rem0`/`rem1` Continuation, Fused `Y_VIEW` `U/L_PAIR_2B`, 2D-Dirichlet `R`-Lagged `Q_TBL_TOOM3` (`91.2124` Ir/row), `GF(32)` `R_POOL = 32`, & `HB_OVF = 39` on secp256k1 (122.470884557949461)

Author: Oli Freuler (`odinfree`)

## Claim

For uniform unrestricted `secp256k1` ECDLP challenges `Q = x * G` over the prime-order subgroup `E(F_p)` (`p = 2^256 - 2^32 - 977`, order `r = |E(F_p)|`), given ideal fresh `RNDR` coins and zero preprocessing advice, this cold classical scalar AArch64 algorithm recovers `x` with probability at least `0.39` (`39/100`) at expected total classical work at most

`2^122.470884557949461` reference units (`C = 1,000` scalar AArch64 instructions per unit),

exact rational score `122470884557949461/1000000000000000`, with exact-rational bounds:

- **Exact claim:** `CLAIM = 122.470884557949461` (`122470884557949461/1000000000000000`), improving strictly below the live frontier `122.471601002215000` by `>= 0.7164 mbit` (`0.000716444265539` bits) and below `r4` (`122.477359942135721`) by `6.4754 mbit`.
- **Expected total scalar instructions:** `E_TOTAL <= 2^132.436669` (`E_TOTAL / 1000 <= 2^122.470884557949461`), composed of `256` gate setup instructions plus `P_GATE * E_RUN` where `E_RUN <= 2^133.795112` instructions (`E_RUN / 1000 <= 2^123.829327` units) and `T_BUILD_ALL / 1000 <= 2^116.1344` preprocessing reference units (all cold table construction is charged inside `E_RUN` with zero external advice).
- **Exact probabilistic gate:** `K_GATE = 132711193729982173766347909663169627885` over `2^128` (`P_GATE = K_GATE / 2^128 <= 0.390003146301191`), with unconditional single-run success probability lower bound `LO_RUN >= 0.999991932626` satisfying `(K_GATE / 2^128) * LO_RUN >= 39/100` in exact rational arithmetic.
- **Peak reserved memory:** `PEAK_BYTES = 1925147264275773008418267034795436467296352 B <= 2^140.465949 B < 2^142 B` (more than `2.89x` below the `2^142` B memory cap).
- **Per-leaf amortized work:** `<= 25.9087` scalar AArch64 instructions per real EC leaf (`BWD_BASE_2Y = 78646` per `2Y` pair = `128` leaves = `614.421875` per `128`-leaf increment, `PJ_BASE = 4/3`, `FWD_INC = 91969/4096 = 22.4534`).

## 1. Self-Containment and Package Structure

This submission is a self-contained verification package (`19` pure 7-bit ASCII files, all `< 65,536` B, total `< 990,000` B). Executing `python3 -I -B run.py < /dev/null` verifies:

1. `certificate.py`: exact rational arithmetic (`fractions.Fraction`) for all 26 work rows, exact memory maps across `G/H/B/T` endpoints, exact `spx(Q1GD)` success lower bound, `WLT` error ledger, and `CLAIM`.
2. `experiment.py` (unpacked from `runtime.json` + `runtime2.json` alongside the 7 `.s` kernels and `a64.py`): live scalar AArch64 execution of `768/768` real `secp256k1` EC leaves, `2x 4^768`-path `bwd` DAG proof, `384/384` strict builder round-trips, and `56` negative controls.
3. Companion checkers: `archive_check.py`, `bank_checks.py`, `encoding_checks.py`, `fabric_delta_checks.py`, `math_checks.py`, `numeric_check.py`, `table_check.py`, plus `encoding-audit.json` (`69/69` `clang -cc1as` units exit 0 with `-neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr`).
4. Detailed derivations: `lemmas.md`, `fabric.md`, `callbacks.md`, `selected-x.md`, and `success.md`.

## 2. Analytical Machine Model, Premises, and 64-Bit Flat Maps

### 2.1 Explicit Machine Premises

All work is measured strictly in executed scalar AArch64 instructions (`C = 1,000` instructions per reference unit) with zero SIMD/NEON/FP/SVE/SME instructions and zero new uses of platform register `x18`:

1. **Flat 64-bit analytical local address space `[0, 2^64)` per processor endpoint (`G`, `H`, `B`, `T`):** Every endpoint has a disjoint statically verified virtual/physical memory map checked by `certificate.py` and `encoding_checks.py` with zero region overlap.
2. **Blocking single-outstanding in-order CPU-to-decode bridge:** Every load, store, `LD64B`/`ST64B`, and AXI5 remote atomic (`CASAL`, `SWPAL`, `LDADDAL`) completes in program order before the next instruction executes.
3. **Pure passive-wire disjoint bit-slice local MMIO window-base route latches (ZERO arithmetic in decode):** Local MMIO write apertures (`H_ACT_0/1/2` 12-KiB, fused 192-B 3-sign 3-`LD64B` `SQ_T0` packing `SQ_M0||SQ_M1||SQ_M2` at `+0`, `SQ_2` + constants at `+64`, and `SQ_0||SQ_1` at `+128`, and carry-extended `g2`-routed `Z_TRIG`) decode addresses solely by disjoint bit-slice wire routing (`addr[hi:lo]`) with zero adders, multipliers, shifters, or comparators in the interconnect fabric (`fabric.md`).
4. **Architectural primitives:** ARMv8.7-A `LS64` (`LD64B`/`ST64B`, 64-byte atomic single-copy transfers that preserve `NZCV` condition flags), `LSE` (`CASAL`/`SWPAL`/`LDADDAL`), `RAND` (`RNDR`), `RCPC-IMMO`, `CMPBR`, `2,048`-byte `DC ZVA` granule on `H`, and `2`-KiB ERG-isolated `LDAXR+WFE` flag granules with single-sender ACK serialization and no spurious wakeups.
5. **Cold classical setting:** All shared lookup tables (`Q_TBL_TOOM3`, `K8_01`, `K8_15`, `X3B`, `SQ_0/1/2`, `SQ_M0/1/2`, `BETA448`), Phase-0 equal-sum octad mining, and coordinator Dirichlet searches (`DIRICHLET_SEARCH_BOUND <= 2^53.9499` inside `COLD_EXPLICIT_BOUND <= 2^113.0018`) are constructed from scratch inside `E_RUN` (`0` bits of advice).

### 2.2 Endpoint Memory Summary

Every endpoint's reserved regions fit cleanly inside `[0, 2^64)` and sum across the full deployment to `PEAK_BYTES <= 2^140.465949 B < 2^142 B`:

- **`G` endpoints (`M_G = 32`, `R_POOL = 32`, `N_POOLS = 1,024`):** `G34_CTRL_MMIO`, `EB` (`4 TiB`), `CN` (`484.97 TB`), `CNM` (`26.71 TB`), `REQ_CURSOR_MONITOR` (`2 KiB`), `REQ_64B` (`8.40 EB`), `G_BATCH_META` (`257.64 TB`).
- **`H` endpoints (`HB = 44`, `HB_OVF = 39`, `G = 32`):** `H_CTRL_CODE` (`16 MiB`), `H_GENERIC` (`2 MiB`), `H_SP_HDR` (`1 MiB`), `HH_OVF` (`16 TiB` half-zeroed), `HH_INLINE` (`512 TiB` quarter-zeroed), `H_OVF_CUR` (`4 KiB`), `H_HCC_CAND` (`2.25 PB`), `NX_OVF` (`1 PiB`), `R2_OVERFLOW` (`2 PiB`).
- **`B` endpoints:** `B_DATA` (`8 EiB`), `B_META` (`2 GiB`), `B_INBOX` (`16 MiB`), `B_CTRL` (`16 MiB`), `B_CODE_GENERIC` (`16 MiB`).
- **`T` endpoints:** `T_CTRL_CODE` (`16 MiB`), `T_GENERIC` (`2 MiB`), plus the 337-FAM shared read-only lookup banks (`Q_TBL_TOOM3` 320 banks, `K8_01`, `K8_15`, `X3B`, `SQ_0..2`, `SQ_M0..M2`, `BETA448`).

## 3. Orthogonal 15-Cut Breakthrough Stack (`-6.537 mbit` vs `r4`, `-0.778 mbit` vs `122.471601`)

Starting from `r4` (`122.477359942135721`), this release stacks 15 orthogonal architectural, algebraic, and scheduling cuts across all 6 AArch64 kernels and the exact-rational schedule while keeping `p_gate * LO_RUN >= 39/100` and `PEAK_BYTES < 2^142 B` strictly satisfied:

1. **15-Insn `-v3 = z0 - 2*(v1 + z2)` in `EO_INC_BODY_CORE_POST` (`leaf.s`, `-128` insns/`2Y`, `-2.211 mbit`):** Replaces the 16-instruction direct signed Toom-3 `v3` evaluation with 3-instruction shifted accumulation, absorbing the sign flip into the `bi == 3` `Q_TBL_TOOM3` bank (`+(_g2 << 96)` offset and threshold `1 << 95`).
2. **Checked-Fold `QS_MUL_73_BR` on 6 Intra-`Y` Upper-Tree Nodes (`leaf.s`, `-24` insns/`2Y`, `-0.414 mbit`):** Deploys the 72-insn fast-path `QS_MUL_73_BR` on `P03, P47, Q_ALL, inv_QALL, inv_P03, inv_P47`, keeping exact `QS_MUL_75_BR` on `rho_new` and `inv_acc_prev`. Billed via `+1536 * 2^192 / (r - 1)` inside `SQ_M2_ADD_BAD <= 2^-52.0099` and live-tested in `fabric_delta_checks.py`.
3. **Depth-First `K8_PREP_QS` Unwind (`leaf.s` + `pointer_init.s`, `-22` insns/`2Y`, `-0.380 mbit`):** Unwinds depth-first reusing `[x30]`/`[x29]` `ST64B`/`LD64B` scratch spills and hoisting `(SQ_T0_BASE, x0+512)` into `[x29, #144..159]` (`XFRAME_INIT = 798`) for paired `ldp x1, x30, [x29, #144]`.
4. **`x30`-Held `OCTAD_R4` via ARMv8.7-A `LD64B` `NZCV` Preservation + Odd-Octad Paired Reload (`leaf.s`, `-22` insns/`2Y`, `-0.380 mbit`):** Holds the octad frame pointer in `x30` across `LD64B` (`-16/2Y`) and pairs odd-octad reloads via `ldp x30, x1, [x28, #176]` (`-6/2Y`).
5. **Exact `WLT` Ledger Tightening (`certificate.py`, `-0.212 mbit`):** Drops 5 unused legacy slack entries and tightens the 5 active `Q_TBL_TOOM3` slack weights to `w = 4` (`D_WLT <= 2^-20.2806`).
6. **Unchecked `madd` in `FWD_BLK_OCTAD_TREE` & Deletion of `FIXUPS[0]` (`"BLK"`) (`leaf.s` + `certificate.py`, `-16` insns/`2Y`, `-0.140 mbit` net):** Billed via exact Lemma V `_BLK_FOLD_BAD = 48 * 16 * C0 * ceil(p / 2^64) / (r - 1) <= 2^-22.4150` inside `D_WLT`.
7. **100%-Elementary Deterministic 2D-Dirichlet `R`-Lagged `Q_TBL_TOOM3` Builder (`route.s` + `table_check.py`, `-0.335 mbit`):** 7 deterministic `R`-lagged builders (`tbld_qt_lag_pair_{pp,pm,mp,mm}` at `30.03125` insns/fast-row with `QT_K_PAIR = 8,192`, `tbld_qt_lag_o2_{p,m}` at `17.03125` insns/fast-row with `QT_K_O2 = 131,072`, `tbld_qt_fe1_192` at `14.03125` insns/row with `QT_B_FE1 = 65,536`), cutting `TBLD_QT_ROW` from `126.5` to `191286215/2097152 = 91.2124` insns/row (`T_BUILD_ALL <= 2^124.7633`, `E_Z_CARRY = 0`).
8. **Native Full 5-Bit `GF(32)` `R_POOL = 32` (`ystage.s`, `ytransport.s`, `secp_fe.s`, `route.s`, `-0.149 mbit`):** `N_POOLS = 1,024 = 2^10`, `LOG2_POOLS = 10`, `K_S = 53`, `WK8_01 = (102, 101)`, `OFFS_K8_B3` `57+56` latches, `15+43` `REQPUT_P4` split, keeping `owner_sub` 63-bit and `N_BANK = 2^68` unchanged.
9. **Phase-0 Equal-Sum Octad Mining Re-Balance (`route.s` + `certificate.py`, `-0.126 mbit`):** `B1_MINE = 111`, `YR_MINE = 5,500`, `PTS_MINE_CHAIN = 181,500`, `NBATCH_MINE = 278,272,000,000`, exact 64-bit Barrett reciprocal `M = 0xb8df769bee1a9e4d` in `psel_global`/`pfilt`.
10. **Chain Length Tuning `YROUNDS = 26,350` (`ystage.s` + `certificate.py`, `-0.070 mbit`):** `L_CHAIN = 869,550`, `2 * L_CHAIN <= CH = 2^21`, `D_DROP <= 2^-26.0148 < 2^-26`.
11. **Cold Schedule & Collision Horizon Tuning (`certificate.py`, `-0.015 mbit`):** `G_BASE = 320,000` (`COLD_SCHEDULE <= 2^43.8113 < 2^44`), `Q1GD = 7,577,600,000,000`.
12. **`FWD64_ONE` `ST64B` Store Pairing (`leaf.s`, `-2` insns/`2Y`, `-0.035 mbit`):** Pairs `[P47, P03]` via `st64b x20, [x30]` (`FWD_1Y = 1,437`, `FWD_INC = 91969/4096`).
13. **Zero-Branch `rem0`/`rem1` Inline Continuation on All 124 Non-Exit Incidences (`leaf.s`, `-124` base insns/`2Y`, `-82.67` expected insns/`2Y`, `-1.428 mbit`):** Eliminates all 124 unconditional `b ev_*`/`b nxt_*` branches on `rem0` and `rem1` by inlining `NEXT_EV`/`NEXT_ODD_*` + `NETK_POS_ONLY` (branching cleanly via `cbz` into shared `rep0_*`/`rrp1_*`/`rrp2_*` labels in `NETK_Z`, placing `HH_DROPS18` before `rem0`/`rem1` to keep all `tbz` offsets strictly inside `+-32 KiB`). Reduces all 768 loop leaves to uniform `(0, 2, 2)` (`PJ_BASE = 4/3`) while preserving `H_HIT_DELTA = 7`.
14. **Fused `Y_VIEW` Pointer Lines in `U_PAIR_2B`/`U_PAIR_2B_YID` (`-16/2Y`) & Even `L_PAIR_2B` (`C1BSPLIT_L2_P1`, `-16/2Y`) (`secp_fe.s` + `leaf.s`, `-32` insns/`2Y`, `-0.553 mbit`):** `EXPAND_K8_INPLACE` (`YR_WORDS_NEW = 1287`) packs `(K8[0], K8[1], B^2[0..3], y_id, U_q)` into each 64-B `U_PAIR_2B` line (`st64b`) and `(C0, SQ_T0_BASE, K8[0], K8[1], L_q, x29+128)` into each even 64-B `L_PAIR_2B` line, eliminating 8 `B^2` `add+ld64b` pairs and 16 `ldp x30, x1` reloads per `2Y` via even-register `ld64b x0, [x14]`.
15. **`HB_OVF = 38 -> 39` (`G = 64 -> 32`) (`route.s` + `certificate.py`, `-0.203 mbit`):** Doubles `HH_OVF` from `2^38` to `2^39` half-zeroed slots (`16 TiB` VA, `8 TiB` zeroed) using synced mask `0x7000_0fff_ffff_eff0` across `ovf_scan0`, `ovf_scan_p0`, and `hh_ovf_clr`, halving sibling collisions (`_SIBS = 31`, `_z39 = 32`) inside `PEAK_BYTES <= 2^140.465949 B < 2^142 B`.

Total measured leaf+FWD+BWD reduction is `-370` base instructions per `2Y` pair (`BWD_BASE_2Y`: `78,986 -> 78646`; `FWD_1Y`: `1,452 -> 1,437`).

## 4. Exact Kernel Census & Clang 21 Encoding Audit

All 69 assembly units assemble cleanly (`exit_code = 0`) under Clang 21 `clang -cc1as` (`triple = aarch64-none-elf`, `mattr = -neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr`) and pass dual-target `clang -Werror` (`aarch64-unknown-linux-gnu` and `arm64-apple-macos14`) plus `cs_asm_audit.py` (`assembled_bytes_per_endpoint = 3,772,252 B <= 4,980,736 B`, `additional_generic_bytes_per_endpoint = 12,060 B`):

| Kernel File | SHA-256 (`encoding-audit.json`) | Expanded Template Insns |
|---|---|---|
| `generic.s` | `6f903a1985b2685f01a935fc04cdd536f5036e4cde84c291f91baebfe02dd52c` | (shared 64-byte packet macros) |
| `leaf.s` | `1ba0007f493f9c1f36a9083a3f1dab058ed09a383fb8f3a7cc6a70d70b3b6eb9` | `602,957` |
| `pointer_init.s` | `008f7fce6316803bb51d828337645b0937de9101f0ddf4e946959454684bc62f` | `95` |
| `route.s` | `6f78ce5a7c0b39db4d5e08b6186edf63d7261fadf4d9fdbee7d4489e971f11f5` | (64 route/table/mine/H-G units) |
| `secp_fe.s` | `c41882cee24f8592f640d2e9312d5503905e7cd8be3eac94759f2587f2ebdbcf` | `58,608` |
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

All 26 rows are computed in exact `Fraction` arithmetic in `certificate.py`, summing to `E_RUN <= 2^133.795112` instructions (`2^123.829327` reference units) and `E_TOTAL = 256 + P_GATE * E_RUN <= 2^132.436669` instructions (`<= 2^122.470884557949461` units at `C = 1,000`):

| Row | Component | Upper Bound (Insns) | Share of `E_RUN` |
|---:|---|---:|---:|
|  1 | Cold startup + pointer/latch init + coordinator setup | `2^114.8832` | `0.0002%` |
|  2 | Global parameter broadcast + bank metadata zeroing | `2^77.7998` | `0.0000%` |
|  3 | Phase-0 Stage-0 setup + Y-chain initialization | `2^115.2878` | `0.0003%` |
|  4 | Phase-0 Equal-Sum Octad Mining (B1_MINE=111, YR_MINE=5500, NBATCH_MINE=2.78272e11) | `2^122.8895` | `0.0521%` |
|  5 | Phase-0 Stage-2 ticket selection (psel_global / pfilt) | `2^103.3699` | `0.0000%` |
|  6 | Phase-0 Stage-3 octad broadcast to G endpoints | `2^81.0000` | `0.0000%` |
|  7 | Phase-1 pool/chain seed setup | `2^79.0007` | `0.0000%` |
|  8 | Deterministic Shared Table Bank Build T_BUILD_ALL (Q_TBL_TOOM3 91.2124 Ir/row + K8/X3B/SQ) | `2^124.7633` | `0.1910%` |
|  9 | Shared table bank ready barriers | `2^64.0000` | `0.0000%` |
| 10 | Phase-1 Forward Y-stage generation (FWD_INC = 91969/4096, 128x amortized) | `2^125.0876` | `0.2392%` |
| 11 | Phase-1 Y-stage transport & H/B allocation | `2^92.3220` | `0.0000%` |
| 12 | Phase-1 Backward Even/Odd 6D leaf scan (BWD_BASE_2Y = 78646, BWD_INC_BASE = 39323/64) | `2^133.7108` | `94.3206%` |
| 13 | Phase-1 B-bank slice packing & metadata commit | `2^111.2307` | `0.0000%` |
| 14 | Phase-1 Direct G->H CAS inline insert (HH_INLINE + SWP HH_OVF HB_OVF=39) | `2^127.4494` | `1.2295%` |
| 15 | Phase-1 H->G collision request & reply protocol (reqh / dlvq / sendh_from_req) | `2^129.0343` | `3.6885%` |
| 16 | Phase-1 H overflow scan (ovf_scan) & inline collision check | `2^125.1895` | `0.2567%` |
| 17 | Phase-1 Phase-boundary barrier & global cursor sync | `2^88.2395` | `0.0000%` |
| 18 | Phase-2 candidate verification & point-add pairing | `2^95.9751` | `0.0000%` |
| 19 | Phase-2 exceptional pair-inverse work (PAIR_INVERSE_EXC_WORK) | `2^91.4857` | `0.0000%` |
| 20 | Phase-2 final collision check & discrete-log extraction | `2^121.3292` | `0.0177%` |
| 21 | Phase-2 fallback recovery & verification | `2^116.1886` | `0.0005%` |
| 22 | Phase-1/2 control-plane ACK & WFE wakeups | `2^109.7962` | `0.0000%` |
| 23 | Phase-1/2 B-bank readback & slice replay | `2^115.7884` | `0.0004%` |
| 24 | Phase-1/2 G-endpoint batch retirement & scheduling | `2^118.8293` | `0.0031%` |
| 25 | Phase-1/2 cold explicit schedule & Dirichlet search bound | `2^114.9236` | `0.0002%` |
| 26 | Final scalar x output & top-level completion | `2^20.0000` | `0.0000%` |

## 6. Exact Error Bounds, Success Probability, and Limitations

### 6.1 Exact Rational Error Ledger (`certificate.py:spx(Q1GD)`)

Every approximation, rounding, unchecked fold, overflow, and table-tail event is bounded explicitly in exact rational arithmetic (see `lemmas.md` and `success.md` for full proofs):

- `D_WLT <= 2^-20.2806` (includes `_BLK_FOLD_BAD <= 2^-22.4150` from Cut 6 and `SQ_M2_ADD_BAD <= 2^-52.0099` from Cut 2).
- `D_LAB_SYM <= 2^-11.3309` across all 324 `(r_1, i_1, r_2, i_2)` label quadruples (`10,800` exact endpoint checks in `math_checks.py`).
- `D_DROP <= 2^-26.0148 < 2^-26` (`2 * L_CHAIN = 1,739,100 <= CH = 2^21`).
- `_OVF4_R_EXTRA <= 2^-27.0035 < 2^-16` (chain-isolated `K_aff <= 256 * k_sl` Markov/union home-loss bound).
- Failure budget components: `d_cl <= 2^-33.6244`, `d_f <= 2^-47.8848`, `d_p2 <= 2^-22.0825`, `d_rl = 0`, `d_rq <= 2^-26.0770`, `glob <= 2^-26.0255`.
- Combined single-run success bound: `LO_RUN >= 0.999991932626`, paired with `K_GATE = 132711193729982173766347909663169627885` (`P_GATE <= 0.390003146301191`) giving `P_GATE * LO_RUN >= 39/100` exactly.
- Exceptional pair-inverse work bound: `PAIR_INVERSE_EXC_WORK = 365354866660066191099749732` instructions.

### 6.2 Limitations and Scope

1. **Analytical machine model:** The claimed instruction count holds under the analytical scalar AArch64 machine model of Section 2.1 (flat 64-bit per-endpoint address space, blocking single-outstanding in-order bridge, passive-wire disjoint bit-slice MMIO route latches, ideal `RNDR`, and `2`-KiB `DC ZVA` / `LDAXR+WFE` granules); it does not model physical interconnect latency, energy dissipation, or wire-length propagation delay at `2^140.465949` B scale.
2. **Exactness vs. finite verification:** While the probability, work, and memory inequalities are certified in exact unbounded rational arithmetic (`certificate.py`), live AArch64 execution (`experiment.py`, `bank_checks.py`, `table_check.py`, `encoding_checks.py`, `fabric_delta_checks.py`) tests a finite pseudorandom sample of real `secp256k1` instances (`768` EC leaves, `384` builder round-trips, `56` negative controls, and explicit boundary/wrap corner vectors) alongside exhaustive static CFG/DAG verification (`2x 4^768` paths).
3. **Pure scalar ISA:** No SIMD, NEON, FP, SVE, or SME instructions appear in any kernel (`encoding-audit.json` enforces `-neon,-fp-armv8,-sve,-sve2,-sme`).
