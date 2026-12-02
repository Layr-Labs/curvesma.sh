# Direct Lock-Free `G -> H` Flat 64-Bit Three-Window Eisenstein Stored-Leaf Birthday Search on secp256k1 (122.913322309625779)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and fresh
algorithm coins, this cold classical algorithm recovers `x` with probability at
least `0.39` (`Q = O => x = 0`) at expected classical work at most
`2^122.913322309625779` reference units (`C = 1,000` scalar AArch64 instructions per
unit), exact rational `time_log2 = 122913322309625779/1000000000000000` (`122.913322309625779`).
This is `0.100104887546632` bits (`100.10 mbit`) below `123.013427197172411`, the board's current
best (`9eedf288`, `soispoke`, in review; `122.75 mbit` below `d3525e89`, `aburan28`,
`123.036075999253819`). Every claim here rests on the files of this package.

The gain comes from five mechanisms implemented in the shipped AArch64 kernels and priced in
`certificate.py`:
1. **Direct lock-free `G -> H` remote atomics (`CASP` + `H_LATCH_NORM`/`H_LATCH_INV` + 2-strip `HH_INLINE` + 16x-unrolled `ovf_scan`, `fabric.md` Section 2.1):**
   eliminates the entire relay tier (`N_REL = 0`, `d_rl = 0`) and every hop-1/hop-2 block flush
   (`h2s`, `dlvh`, `fin1`, `fin`, `H1`, `H2U`, `LC1`, `LC2`, `RC2`, `DPW_RCB`). Each generator `G`
   latches `(d1 = L(v)[63:20], d2 = L(u)[63:20])` (44 + 44 = 88 bits, `N_HOME = 2^88`) via
   per-initiator `H_LATCH_NORM` / `H_LATCH_INV` (`H_LATCH_INV` eliminates `mvn` on `SLH`) and issues
   a `FEAT_LSE` 128-bit `CASP` (`EMIT = 6` insns/leaf, **bit 0** of `w2` forced to `1` so
   `(w2, w3) != (0, 0)` even at `g = 0, k = 1` while preserving bit 63 = bit 35 of `k - 1`) into
   home `H`'s `HH_INLINE[~p[62:19]]` (`HB = 44`, `512 TiB/H`, 2 horizontal strips separated by `p/2`
   -> `KB_C132 <= 0.416667 * KB_BUCKET`, `lemmas.md` Section 3.2), storing `(q, p)` on win and
   spilling via `LDADD #32` at `H_OVF_CUR` into `R2_OVERFLOW` (`CAP_H = 2^45`, `cbhs`-clamped with
   `STADD #-32` bounce-back preventing 64-bit wrap and zero OOB write, `H_HIT_DELTA = 9`) on
   collision. Normal Non-Cacheable PoC serialization plus `dsb sy` at the end of `keys` and the
   group-end `BARRIER` make every winning inline payload and overflow record visible to `H`'s
   **16x-unrolled** `ovf_scan` using `FEAT_CMPBR` `cbhi x20, x12` (`OVF_SCAN_REC = 65/8 = 8.125`,
   `OVF_SCAN_GRP = 180`, `HH_OVF` `HB_OVF = 41` = `16 TiB/H`, 171-bit `(26, 19, 20, 20)` keys,
   slice-isolated conditional stopping weights `PHIN_OVF` and 8-sibling mixed-defect `OVF_CHAIN_VISITS`
   proof in `lemmas.md` Section 4.3). In Phase 0, `xemit_ovf` writes directly to `R2_OVERFLOW`
   (never touching `HH_INLINE`, with identical `STADD #-32` bounce-back), `ovf_scan_p0` uses `HH_OVF`
   only, and `hh_ovf_clr` zeroes only touched `HH_OVF` buckets so `ZERO_INIT` (`528 TiB/H`) runs
   only once at startup. Generic messages use a pure-AArch64 `SWP` `INBOX_LOCK` + `LDAXR`/`WFE`
   monitored waits (`generic.s`) with serialized `GO`/`DONE` wave tokens (`EXCH_ROW += 2*ALLN*MSG`,
   `GENERIC_WAVE_MINE = 4*N_HOME*MSG + 2*NODES*MSG + 2*N_POOLS*MSG`).
2. **`576`-B `EB` + `sp = Y_VIEW` in `keys` + `PHP1..5` + 8x-unrolled `fwd`/`bwd` (with 100% checked `ROWSG`):**
   `EB` entries (`576` B, seeded by `pointer_init.s:card44_init`) store a static `KFC` copy at
   `+544..575` alongside `G_-`, and `keys` borrows `sp = Y_VIEW` (deleting `KPH1`/`MHB1`, `str x29`
   in `fwd`, and two `ldp`s in `bwd:BHE`/`BWDPK10`, saving `-4` insns/Y). Hoisting `T3`'s two `add`s
   into `NETS` shrinks `NETK` static code size by 8 insns so `SLH e_m0..m4` inline `PHP1..5` within
   `cbhi` reach (`<= 253 <= 255` insns), dropping `PJ_MEAN` from `22/27` to `83/108` (`-5/3` insns/Y)
   and `KEY_INC + 6*PJ_MEAN` from `1310/9` (`9eedf288`) to `1237/9` (`KEY_INC = 797/6`, `KEY_FIX = 25`).
   `fwd` and `bwd` are 8x-unrolled (`FWD_INC = 2585/48`, `BWD_INC = 32531/48`), keeping **`ROWSG` 100%
   checked** (`RW = 8`, `FIX_BATCH = 54*CH`, `D_M = 3,732`, exact `P1_3WIN` `c3 = 3`/`bc = 4` and
   `SQ13` `NW[1..3]` giving `D_WLT <= 2^-24.3489`). Together with direct `G -> H`, routing +
   home-join + key work drops from `13.43%` of `E_run` to `5.21%` (`39.4121` insns/leaf).
3. **Bit-inverted `BT` at `FAM = (30, 31)` + `BT2_26_PRIV` at `[0, 4 GiB)` (`BLK3F`, `leaf.s:383-399`):**
   moving global `BT` to `FAM = (30, 31)` lets `BLK3F` form `FAM = 31`'s inverted row address in one
   `bic` from `0x7fffffffffffffc0` and toggle to `FAM = 30` with `eor`, while placing private 4-GiB
   `BT2_26_PRIV` at `[0, 2^32)` replaces `bfi` with base-A64 `ubfiz` (`18` insns/call, `-4.00`
   insns/inc, eliminating `BLK3F1`).
4. **Per-pool `P1_3WIN` `(103, 102, 51)` + branchless 8x-unrolled `tbld_p1` (`leaf.s:323-373`, `route.s:100-175`):**
   reshaping `P1` to `(103, 102, 51)` makes W0 (`R = 39`, `32 TiB/bank`, 2D rows) and bit-inverted
   W1 (`R = 38`, `16 TiB/bank`, `bic` row addressing) use 64-bit latches while W2 (`51` bits, `R = 51`)
   fits in a **single 128-PiB bank** per `(pool, X_j)` with zero latch stores, saving `-2.00` insns/inc;
   branchless 8x-unrolled `st64b` `tbld_p1` (`<= 46 + (163/8)*n` insns for `outer == 1` or
   `inner8 >= 34`, exact canonical `< p` for all inputs including `v + step == p`) keeps total `P1`
   build cost at `2^124.5187` (`0.12%` of `E_run`).
5. **32 per-`FAM` 64-bit table route latches `latch[0..31]` (`fabric.md` Section 2.3):**
   each sub-aperture `FAM in 0..31` owns its own 64-bit route latch (`256 B` per `G`, counted in
   `FABRIC_BYTES`), eliminating 6 redundant `str` latches per `Y` across `fwd` and `bwd` (`184` route
   stores and `312` `LD64B` over 24 incidences, down from `232` stores in `9eedf288`). Together with
   Levers 2-4, `fwd` drops `1,318 -> 1,310` (`FWD_INC = 2585/48`) and `bwd` drops `16,463 -> 16,292`
   (`BWD_INC = 32531/48`) over 24 incidences (`-7.50` insns/inc steady-state vs `9eedf288`).

All work across every processor is charged: cold initialization, Phase-0 `X`-pair mining, table
construction across all `N_T` shared banks and private tables, explicit `N_T`-wide table-build
completion barrier, coins, arithmetic, direct `CASP` emissions, group-end `ovf_scan`, candidate
verification, explicit scalar memory-fabric services (`MSG = 256`, `GEN_MUL = 912,688`), serialized
generic wave tokens, exception ceilings, barriers, phase control, and output. Preprocessing is at
most `2^117.4167` units (included in `E_run`), advice is zero, and peak reserved memory across all
nodes, archive banks, shared table banks, and fabric switches is
`735,283,041,377,753,901,210,509,128,410,827,405,732,384` bytes (`<= 2^139.077352 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132713403359649417591811038939546936595`,
  `p_gate = K_GATE / 2^128 <= 0.390009639819169`.
- Opened-run success lower bound: `lo_run >= 0.999975283125`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.237525` instructions (`<= 2^124.271741`
  units, `<= 39.4121` insns per full-horizon leaf).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.879107` instructions
  (`<= 2^122.913322309625779` units).

## 1. Lineage and Credits

This submission builds directly on **`9eedf288`** (`soispoke`, `123.013427197172411`, `FAM`-in-address
sub-apertures, global `BT` `(115,115,26)`, per-pool `P1`, 3-window two-class Eisenstein `B`/`C`,
and integrated zero-synthesis builder-to-reader round-trip verification), which built on
**`d3525e89`** (`aburan28`, `123.036075999253819`), **`33d00789`** (`soispoke`, `123.037576339062319`),
**`a8c8101e`** (`trgarrett`, `123.133907809987990`), **`8cc64cb7`** (`bradcush`, `123.138763687151084`),
**`8fff60c5`** (`GoForceX`, `123.148512898914260`), **`838b03f3`** (`soispoke`, `123.149554`),
**`283cdacf`** (`soispoke`, `123.186563709484764`, PULP AXI fabric, scalar services, owner-shared `Y`
transport, `selected-x.md`, `PAIR_INVERSE_EXC_WORK`), and **`4e2d5241`** (`DeanMojo`, uniform 64-bit
flat analytical address space `[0, 2^64)` per processor). Additional inherited credits: `4ce2d07e`,
`d719e7cb`, `c4291c3b`, `a4bddac1`, `4d4e224b`, `7f03684c`, `94ae0ccc`, `e831f89f`, `eed62949`, and
`5f726b85`. Public status and earlier scores do not serve as mathematical premises.

## 2. Analytical Machine Model, Premises, and Complete 64-Bit Flat Maps

### 2.1 Explicit Machine Premises

This is an **analytical machine entry** under `tracks/docs/COST_MODEL.md` ("work in scalar AArch64
instruction equivalents, including arithmetic, loads/stores, addressing and control... Count other
work on the same scalar 64-bit instruction basis... memory has no scalar contribution or
tie-break"). We do **not** claim Armv9.6-A 56-bit physical hardware addressing on `G` or `H`.

Disclosed premises:
1. **Uniform 64-bit flat local address space `[0, 2^64)` per processor** (disclosed convention of
   `4e2d5241`/`9eedf288`): only explicitly backed regions below count toward `PEAK_BYTES`; every
   scalar load/store/atomic targeting a backed address or decode aperture in `[0, 2^64)` counts as
   1 instruction. No VMSAv9-128 MMU, page tables, or stage-1 permission faults are used.
2. **AArch64 ISA extensions** (verified by `kernels/a64.py` and independently assembled by LLVM 23.1.3
   `llvm-mc` across all 69 expanded units): base AArch64 scalar integer instructions (including `UBFIZ`
   and `ADR`), `FEAT_LSE` (`CASP`, `LDADD`, `STADD`, `STADDL`, `SWP`), `FEAT_LRCPC2` (`STLUR`),
   `FEAT_LS64` (`LD64B`/`ST64B`, restricted to 64-byte-aligned backed addresses and even base registers
   `<= 22`), `DC ZVA` (2,048-byte zeroing granule on `H`), `FEAT_RNG` (`RNDR`), `FEAT_CMPBR`
   (`CBHS`/`CBHI`/`CBEQ`), `DSB SY`, and `WFE`/event wake semantics without spurious unrelated wakeups.
3. **Explicit 90-bit scalar memory fabric with AXI5 remote atomics (`fabric.md`):** 22 full 16-ary
   levels plus a 4-port root (`ID_WIDTH <= 94`) of PULP `axi_mux`/`axi_demux` (`AtopSupport = 1`,
   `MaxTrans = 1`, `MaxWTrans = 1`) fronted by a blocking single-outstanding CPU-to-decode bridge,
   carrying 90-bit tags `(role[1:0], index[87:0])` (`G = 0`, `H = 2`, `B = 3`), supporting AXI5
   `AtomicCompare` (128-bit `CASP` into `HH_INLINE`) and `AtomicLoad`/`AtomicStore` (64-bit
   `LDADD #32` / `STADD #-32` into `H_OVF_CUR`), with Normal Non-Cacheable PoC serialization at `H`
   plus `DSB SY` and the global group-end `BARRIER` (`fabric.md` Section 2.1). Generic messages use
   a pure-AArch64 `SWP` `INBOX_LOCK` (`generic.s`) and serialized `GO`/`DONE` wave tokens.
4. **Heuristic / randomness premises:** uniform secp256k1 challenge `Q = [x]P` and independent fresh
   `RNDR` coins; finite experiments in `experiment.py` check assembly, LLVM digests, three-window
   arithmetic, exact EC labels, direct-home `CASP`/`ovf_scan`, all 6 adversarial boundary tests
   (including sequential `G1 -> G2` `CASP` winner/loser + `ovf_scan` resolution, `H_OVF_CUR`
   bounce-back, and `k = 1` vs `k = 2^35 + 1` bit-0 tag round-trips), interleaved 2-sender `generic.s`
   `INBOX_LOCK` mutual exclusion, table builds, and map disjointness, never production runtime or RTL.
5. **Shared read-only table banks and 32 per-`FAM` route latches (`fabric.md` Section 2.3, Section 3.4):**
   `[2^62, 2^63)` on `G` is partitioned by `FAM = a[61:57]` into 32 sub-apertures of 128 PiB with
   32 private 64-bit route latches `latch[0..31]` (`256 B/G` in `FABRIC_BYTES`). There are
   `N_T = 3,626,814,415,382,429,726,507,008` (`2^81.5850`) passive table banks (`N_T_LARGE` 128-PiB
   banks, `N_T_W0 = 6 * 2^78` 32-TiB `P1` W0 banks, `N_T_W1 = 6 * 2^78` 16-TiB `P1` W1 banks), all
   disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`tbldk`/`tbld_p1`/`tbld`/`tbldf`) on `T`'s 64-KiB `builder_stack` followed by `DSB SY` and
   `T_BUILD_BARRIER`. As in `9eedf288`/`d3525e89`, reads are priced as counted scalar loads and latch
   stores with no timing, bandwidth, or contention modeled beyond the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; non-RAM decode aliases `POOLREG`,
`YVIEW`, `H_LATCH_NORM`, `H_LATCH_INV`, `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`, `H_OVF_BUF_APERTURE`,
and `T_APERTURE` are checked disjoint from every backed region by `c_service_decode`). Each role
also carries a conservative `PROGRAM_BYTES + 2 MiB` reserve beyond its interval sum. There is no
relay role `R` (`N_REL = 0`).

**B**: 4,611,686,020,628,348,928 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x4000000000000000` | 4,611,686,018,427,387,904 |
| `B_META` | `0x4000000000000000` | `0x4000000080000000` | 2,147,483,648 |
| `B_INBOX` | `0x4000000100000000` | `0x4000000101000000` | 16,777,216 |
| `B_CTRL` | `0x4000000200000000` | `0x4000000201000000` | 16,777,216 |
| `B_CODE_GENERIC` | `0x4000000400000000` | `0x4000000401000000` | 16,777,216 |

**G**: 2,151,199,612,211,636,768 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `BT2_26_PRIV` | `0x0` | `0x100000000` | 4,294,967,296 |
| `YR` | `0x200000000000` | `0x210000000000` | 1,099,511,627,776 |
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `YQ_YVIEW` | `0x27ffffffffc0` | `0x281080000000` | 70,866,960,448 |
| `EB` | `0x2a0000000000` | `0x2a2000000000` | 137,438,953,472 |
| `CN` | `0x540000000000` | `0x7236f94800000` | 1,916,928,000,000,000 |
| `CNM` | `0x8000000000000` | `0x85a995c000000` | 99,614,720,000,000 |
| `F_W0_PRIV` | `0x800000000000000` | `0x820000000000000` | 9,007,199,254,740,992 |
| `FWD_W0_LINE0` | `0x880000000000000` | `0x888000000000000` | 2,251,799,813,685,248 |
| `FWD_W0_LINE1` | `0x8a0000000000000` | `0x8a8000000000000` | 2,251,799,813,685,248 |
| `G_BATCH_META` | `0xd000000000000000` | `0xd003696be62521a0` | 960,337,073,742,240 |
| `REQ_CURSOR_MONITOR` | `0xd7fffffffffff800` | `0xd800000000000000` | 2,048 |
| `REQ_64B` | `0xd800000000000000` | `0xf5a0000000000040` | 2,134,706,223,373,615,168 |

**H**: 2,375,494,895,951,872 charged bytes per endpoint (`2^51.0771 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_INLINE` | `0x3000000000000000` | `0x3002000000000000` | 562,949,953,421,312 |
| `H_OVF_CUR` | `0x3200000000000000` | `0x3200000000001000` | 4,096 |
| `R2_OVERFLOW` | `0x3400000000000000` | `0x3404000000000000` | 1,125,899,906,842,624 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4000608000105000` | 106,102,873,149,440 |
| `HH_OVF` | `0x4200000000000000` | `0x4200100000000000` | 17,592,186,044,416 |
| `NX_OVF` | `0xffa0000000000000` | `0xffa2000000000000` | 562,949,953,421,312 |

**T**: Large 128-PiB bank (`FAM = 30` exemplar): `144,115,188,097,875,968 B` (`T_BYTES`);
`P1` W0 32-TiB bank (`FAM in {2,5,8,11,14,17}`): `35,184,394,108,928 B` (`T_W0_BYTES`);
`P1` W1 16-TiB bank (`FAM in {3,6,9,12,15,18}`): `17,592,208,064,512 B` (`T_W1_BYTES`).
All 30 family maps (`T_BANK_REGIONS(FAM)`), `T`'s `builder_stack` (`[0x800000, 0x810000)`) and
`builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack` are checked backed and
disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^58`
archive banks `B`, `N_T_LARGE = 36,956,538,542,202,388,480`, `N_T_W0 = 6 * 2^78`, `N_T_W1 = 6 * 2^78`
(`N_T = 3,626,814,415,382,429,726,507,008`). Total peak memory is
`735,283,041,377,753,901,210,509,128,410,827,405,732,384` bytes (`<= 2^139.077352 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^139.0771 B`; total `T` memory is `2^126.2481 B`, `FABRIC_BYTES = 2^108.3387 B`).

## 3. Three-Window Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Three-Window Decompositions (`BT`, `P1`, `E`/`G`, `F`/`fwd`)

All four decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 144 real secp256k1 leaves:
1. **`BLK3F` (`kernels/leaf.s:383-399`, 18 instructions: 14 direct + 4-insn `A4`; runs twice per incidence):**
   decomposes `w = (a, q, c, d)` into `(115, 115, 26)`:
   - Window 1 (`FAM = 31`, bit-inverted physical rows `~d[63:13]`): `bic x10, x7, \d, lsr #7`
     (`x7 = 0x7fffffffffffffc0`), raw latch `\c` (`str \c, [x10]; ld64b x20, [x10]`).
   - Window 0 (`FAM = 30`, toggled via `eor x10, x10, #0x0200000000000000`): `bfi x10, \a, #6, #51`,
     raw latch `\q` (`str \q, [x10]; ld64b x12, [x10]`).
   - Window 2 (private 4-GiB `BT2_26_PRIV` at `[0, 2^32)`): `extr x10, \d, \a, #51; ubfiz x8, x10, #6, #26; ld64b x12, [x8]`.
2. **`P1_3WIN` (`kernels/leaf.s:323-373`):**
   loads three sub-aperture bases from `e+344..360` (`W1` pre-masked with `(2^38 - 1) << 6`) and
   decomposes `z^2 = (x0, x2, x5, x6)` into `(103, 102, 51)`:
   - Window 0 (`R = 39` 2D rows, `32 TiB/bank`): `extr x1, x5, x0, #51; bfi x15, x1, #6, #39; str x2, [x15]; ld64b x22, [x15]`.
   - Window 1 (`R = 38` bit-inverted physical rows `~x5[63:26]`, `16 TiB/bank`): `bic x16, x16, x5, lsr #20; str x6, [x16]; ld64b x18, [x16]`.
   - Window 2 (`51`-bit single `128 PiB` bank, `latch = 0`, zero latch store): `bfi x17, x0, #6, #51; ld64b x18, [x17]`.
   Carry counters `x2 <= 2` (`c3`: `w = 3`) and `x0 <= 3` (`bc`: `w = 4`) are verified in `bank_checks.py`.
3. **`E`, `G` `(86, 85, 85)` and `F`, `fwd` `(45, 89, 89)` (`JK`, `LKP6_PAIR`, `LK1`, `OFFS3_86`, `OFF3FF`):**
   32 per-`FAM` route latches `latch[0..31]` keep every `Y`-dependent bank latched across interleaved
   table passes, removing 6 redundant latch stores per `Y`. `OFFS3_86` (19 insns) and `OFF3FF` (33 insns)
   keep `YR_WORDS_NEW = 71` insns/Y.
4. **Two-class Eisenstein `K'` pick (`eisr3`, 43 insns):**
   classes `B` (54 cells) and `C` (48 cells), `KSEL_BUILD = 1,044,480`, verified cell-by-cell in
   `certificate.py` and `table_check.py`.

### 3.2 Direct Lock-Free `G -> H` `CASP`, `ovf_scan`, and Direct `H <-> G` Protocol

- **171-bit `(26, 19, 20, 20)` labels and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `p[63:19] = H_hat(u)[63:19]` (45b; `~p[62:19]` indexes 44-bit
  `HH_INLINE` merging two horizontal strips `p[63] in {0, 1}`, and `~p[62:22]` indexes 41-bit
  `HH_OVF`), `q[63:26] = H_hat(v)[63:26]` (38b). `keys` sets **bit 0** of `x2` (`orr x2, x2, #1`)
  so `(w2, w3)` is strictly nonzero even at `g = 0, k = 1` while preserving bit 63 = bit 35 of `k - 1`;
  `reqh` extracts `c, m` via `ubfx` and packs `[1, H_lo, H_hi, w2, w3, reply_va]` so `dlvq` stores
  `[H_lo, H_hi, w2, w3, reply_va]` into `REQ_64B` and `sendh` reads `(H_lo, H_hi, reply_va)`
  exclusively from `REQ_64B`.
- **`EM` / `EM_NL` (`leaf.s:817-845`) and 16x-unrolled `ovf_scan` (`route.s:192-366`):**
  hot `CASP` emission takes `EMIT = 6` insns/leaf; cold `CASP` hit takes `+H_HIT_DELTA = 9` insns
  normal (`+10` saturated, using `LDADD #32` at `H_OVF_CUR` with `cbhs` cap guard at `H_OVF_BUF_END`
  and `movn x0, #31; stadd x0, [x19]` bounce-back preventing 64-bit wrap). End-of-group 16x-unrolled
  `ovf_scan` uses `FEAT_CMPBR` `cbhi x20, x12` (`x20 = 1 << 26`) at `OVF_SCAN_REC = 65/8 = 8.125`
  insns/rec marginal (`OVF_SCAN_GRP = 180`), checking `HH_INLINE[~p[62:19]]` (`OVF_IH = 9` verifies
  `p[63]`) and chaining into `HH_OVF[~p[62:22]]` (`OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`).
- **Phase-0 isolation (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel`/`ptick`:**
  `xemit_ovf` (`8 + 17n` hot / `<= 8 + 18n` with `STADD #-32` bounce-back `<= 19n` for `n = 32,736`,
  plus `NBATCH_MINE * 8` fixed call overhead) writes only to `R2_OVERFLOW` (`HH_INLINE` untouched);
  `ovf_scan_p0` (`OVF_P0_REC = 6`) scans `HH_OVF` only; `pfilt` (`<= 49` insns), callback-safe `ptick`
  (loop state in `x19..x29` with `x20` as output cursor, preserving full 88-bit home IDs -> 90-bit return routes `(H_lo, (2 << 24) | H_hi)`,
  `PF_CAND = 287`), and `psel` (`PSEL_STATIC_CEILING = 260,281 <= PSEL_POOL = 295,168`) select the pools; `hh_ovf_clr`
  (`HH_OVF_CLR_REC = 6`) + `yhome_reset` (`H_RESET_INIT = 20`) restore clean state before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 54*CH`
  (checked `ROWSG`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.8487`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (4 Ys = 24 inc, 0 fixups; 8x unroll) | `1,310` | `1,310` (`FWD_INC = 2585/48`; `9eedf288`: `1,318`) | `0` |
| `bwd` (4 Ys = 24 inc, 0 fixups; 8x unroll, checked `ROWSG`) | `16,292` | `16,292` (`BWD_INC = 32531/48`; `9eedf288`: `16,463`) | `0` |
| `keys` (4 Ys = 24 inc, 144 leaves, 0 hits) | `3,324` | `<= 3,645` (worst-case `JPATH`; exact CFG mean `1237/9`/inc = `KEY_INC(797/6) + 6*83/108`, `KEY_FIX = 25`) | `+321` |
| `EM` / `EM_NL` hot `CASP` emission | `6` / leaf | `EMIT = 6` (`EMIT_INC = 36`) | `0` |
| `hh_cold` `CASP`-hit overflow delta (normal / sat) | `9` / `10` | `H_HIT_DELTA = 9` (`+1` sat in `W_DET_MAX`) | `0` |
| `ovf_scan` marginal (64 vs 128 recs, 16x `cbhi`) | `65/8` (`8.125`) | `OVF_SCAN_REC = 65/8` (`OVF_SCAN_GRP = 180`) | `0` |
| `ovf_chain` visit / `p`-check / emit / `OVF_IH` | `<= 8 / 3 / 7 / 9` | `OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`, `OVF_INL_HIT = 9` | `0` |
| Phase-0 `xemit_ovf` (per point, hot / sat) | `17` / `18` | `XEMIT_HOT = 19` (+ `NBATCH_MINE * 8` fixed) | `>= +1` |
| Phase-0 `ovf_scan_p0` / `hh_ovf_clr` (per rec) | `6 / 6` | `OVF_P0_REC = 6` / `HH_OVF_CLR_REC = 6` | `0` |
| `zero16384` pass (512 `DC ZVA`, 1 MiB) | `1,026` | `ZERO_PASS = 1,026` | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel` 1,024 reports (static ceiling / fixture) | `<= 260,281` / `199,541` | `PSEL_POOL = 295,168` | `+34,887` |
| `OFFS3_86` / `OFF3FF` / `OFFS3_86` (`Y` table words) | `19 / 33 / 19` | `YR_WORDS_NEW = 71` (`YR_BLK = 62,381`) | `0` |
| `tbldk` bank of `n` rows (`E`, `G`, `F`) | `4,268 + 745 n` | `4,268 + 745 n` | `0` |
| `tbld_p1` 8x-unrolled branchless (`outer==1` or `inner8>=34`) | `<= 46 + (163/8) n` | `46 + (163/8) n` | `0` |
| `tbld` (`fwd`, 4v) / `tbldf` (`BT`, 1v) | `48 + 80 n`; `4 + 52 n` | `52 + 400 n`; `4 + 52 n` | `+4 + 320 n`; `0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `220,180 + 262,144 = 482,324 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+566,252 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `BT` W0, W1 (`FAM = 30, 31`) | global (1 copy) | `115, 115` (`R = 51`; W1 inv) | 64 | 128 PiB | `tbldf`: 52 | `2^65` |
| `BT` W2 (`BT2_26_PRIV`) | private `[0, 4 GiB)` | `26` (`2^13` x `2^13`) | 64 | 4 GiB | `tbldf`: 52 | private |
| `P1` W0 (6 x `X_j`) | per-pool (`2^14`) | `103` (`R = 39`, 2D rows) | 64 | 32 TiB | `tbld_p1`: `163/8` | `6 * 2^78` |
| `P1` W1 (6 x `X_j`) | per-pool (`2^14`) | `102` (`R = 38`, inv rows) | 64 | 16 TiB | `tbld_p1`: `163/8` | `6 * 2^78` |
| `P1` W2 (6 x `X_j`) | per-pool (`2^14`) | `51` (`R = 51`, 0-latch) | 64 | 128 PiB | `tbld_p1`: `163/8` | `6 * 2^14` |
| `E`, `G` | per-pool (`2^14`) | `86, 85, 85` (`R = 49`) | 256 | 128 PiB | `tbldk`: 745 | `2 * 2^52` |
| `F` W1, W2 | per-pool (`2^14`) | `89, 89` (`R = 49`; W0 priv) | 256 | 128 PiB | `tbldk`: 745 | `2^55` |
| `fwd` W1, W2 | per-pool (`2^14`) | `89, 89` (`R = 50`; W0 priv) | 128 | 128 PiB | `tbld` (4v): 80 (chg 400) | `2^54` |

Total endpoints: `N_T_LARGE = 36,956,538,542,202,388,480` (`2^65.0025`), `N_T_W0 = 6 * 2^78`,
`N_T_W1 = 6 * 2^78`, `N_T = 3,626,814,415,382,429,726,507,008` (`2^81.5850`). All 30 `FAM` ids
fit in `[61:57]` (`< 32`) and map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md`
Section 1).

**Frame words.** `ENTRY_X = 18 + 12 + 8 = 38` (Row 7) covers the per-`X_j` sub-aperture bases
(`e+344, +352` with bit-invert mask `(2^38 - 1) << 6`, `+360`), `C0` at `e+376` (`j = 0`), plus the
static `KFC` copy at `e+544..575` of each `576`-B `EB` entry (`t_entry` writes both the table pointers and
the 4-word `KFC` copy in AArch64 assembly in 69 insns per 6 entries `<= 120` charged). `OFFS3_86` and `OFF3FF` write the exact 22 `Y`-frame words
(`YFRAME_DOC`) verified over 200 random vectors.

**Aperture traffic (24 incidences = 4 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `BT` | 96 | 96 |
| `P1` | 48 | 72 |
| `E`, `G`, `F` (in `JK`) | 32 | 128 |
| `fwd` | 8 | 16 |
| all | 184 | 312 |

That is `13` aperture `LD64B` and `7.67` route stores per incidence (`832` aperture payload bytes/inc,
plus 2 private `BT2_26_PRIV` loads/inc). Over the full horizon the aperture serves at most
`2^130.0525` `LD64B`. Remainder tables `FWD_REM = (0, 323, 647, 969, 1293, 1615, 1939, 2261)` and
`BWD_REM = (0, 4069, 8135, 12201, 16267, 20333, 24399, 28465)` match the executed 1- through 9-`Y`
runs to the exact instruction. A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.020` bit per unit of `k`.

**Build and barrier.** `table_check.py` verifies `tbldk`, `tbld_p1` (including boundary `v + step == p`,
shape `(34, 3)` ceiling, and bit-inverted `P1` W1), `tbld`, and `tbldf` (including bit-inverted `BT`
`FAM = 31`) up to bank index `2^64 - 1` inside bounded per-`FAM` intervals on `T`'s 64-KiB
`builder_stack`. `bank_checks.py` runs an integrated zero-synthesis builder-to-reader sparse-memory
round-trip (`1 Y x 6 X = 36` leaves) with a strict `P1` W2 zero-latch assertion (initial latch `0`,
never written to, asserted `== 0` on every read without masking): every shared aperture row and
private row accessed by `fwd`/`bwd`/`keys` is populated solely by executing
`tbldk`/`tbld_p1`/`tbld`/`tbldf` with explicit write-provenance checks, all `36/36` EC labels match,
and negative controls confirm immediate `KeyError` on omitted zero stores, stripped-`FAM` seed
pointers, missing `BT` banks, and missing private words. Rows 8 and 9 charge all builds (`2^124.7111`
total, including `P1` at `2^124.5187`, global `BT` at `2^121.7005`, `BT2_PRIV_BUILD` at `2^89.8074`,
`NODES * XTBLD_PRIV` at `2^113.1612`, `N_T * T_NODE` at `2^106.0935`, and `T_BUILD_BARRIER = 2^93.5009`).

## 4. Complete 27-Row Expected Work Accounting

All 27 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(18/32))`, `Q1GD = 29,952,000,000,000`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, six `RESOLVE_RESERVE = 2^21`, six `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 39,898,251,413,368,715,610,747,797`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`), `ksel` derivation (`KSEL_BUILD = 1,044,480`) | `114.4263` | `0.0001%` |
| 2 | Initial `R_g` (`GEN_MUL = 912,688`) | `77.7998` | `0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `112.4577` | `0.0000%` |
| 4 | Phase-0 `X`-pair mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `GENERIC_WAVE_MINE`, `PF_CAND = 287`, `PSEL_POOL = 295,168`) | `123.0657` | `0.0433%` |
| 5 | Phase 1-3 coin scalars | `100.3527` | `0.0000%` |
| 6 | Selected `X` setup (`MX = 6`) | `77.5850` | `0.0000%` |
| 7 | `EB` entry `X` & headers (`576`-B `EB`, `ENTRY_X = 38`) | `87.8329` | `0.0000%` |
| 8 | Table construction: private `F`/`fwd` W0, shared `E`/`G`/`F`/`P1`/`fwd` (`tbld_p1`), `N_T * T_NODE`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `124.5205` | `0.1188%` |
| 9 | Global `BT` W0/W1 banks + private `BT2_26_PRIV` (`T_BUILD_BT`) | `121.7005` | `0.0168%` |
| 10 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `0.0000%` |
| 11 | Single startup home zeroing: `HH_INLINE` (`512 TiB`) + `HH_OVF` (`16 TiB`) = `528 TiB/H` (`DC ZVA`) | `127.0473` | `0.6847%` |
| 12 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `0.0000%` |
| 13 | Leaf generation + Y staging/transport + batch msg extra (`FWD_INC=2585/48`, `BWD_INC=32531/48`, `KEY_INC=797/6`) | `134.1467` | `93.8973%` |
| 14 | Fixup extra work (100% checked `ROWSG`, `RW = 8`) | `107.5664` | `0.0000%` |
| 15 | Key canonicalization branch paths (`PJ_MEAN = 83/108 + ...`) | `126.6569` | `0.5224%` |
| 16 | Direct `CASP` leaf emissions (`EMIT = 6` insns/leaf, `EMIT_INC = 36`; zero relay work) | `129.6217` | `4.0784%` |
| 17 | Direct-home 16x `ovf_scan` + `hh_cold` overflows (`17.125`/rec) + `OVF_CHAIN_VISITS * 8` (slice-isolated `PHIN_OVF`) + `WGG_FIX` | `126.8913` | `0.6145%` |
| 18 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` | `85.0446` | `0.0000%` |
| 19 | `ovf_chain` `p[63:19]` checks (`OVF_VER = 3`) + `ovf_inl_hit` `p[63]`-mismatch checks (`2*ELIST*9`) | `120.5247` | `0.0074%` |
| 20 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1)`) | `92.6309` | `0.0000%` |
| 21 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`, 8-sibling + `2*OVF_INL_HIT`, `D_M = 3,732`, `D_WLT <= 2^-24.3489`) | `121.4315` | `0.0140%` |
| 22 | Candidate resolution (`RESOLVE`: six pool `X`s, six `2^21` reserves) | `113.8421` | `0.0001%` |
| 23 | Phase-4 generator requests (`REQ_SERVE`, direct `H <-> G`) | `110.3007` | `0.0000%` |
| 24 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`) | `112.4972` | `0.0000%` |
| 25 | Global barriers (`MSG = 256`, `N_HOME = 2^88`) | `118.6732` | `0.0021%` |
| 26 | Phase control | `112.1257` | `0.0000%` |
| 27 | Final discrete-log output | `20.0000` | `0.0000%` |
| **Sum** | **`E_run`** | **`134.237525`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.879107`** | **`time_log2 <= 122.913322309625779`** |

## 5. Exact Three-Window Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates Lemmas E, F, K (with explicit `(0, 1)`/`(-1, 0)` fractional-part carries
on `A = P1 + P2` and `B = P3 - P1`), R, and 2-strip `KB_C132` directly on the executed three-window
pipeline (classes `B` and `C`, three `BT` roundings `<= 3/2 + 2^-180`, 171-bit `(26, 19, 20, 20)` labels):
- `ERRH = [[-110, 106], [-60, 61], [-158, 156]]` (`WH = 315`),
- `ERRL = [[-121, 122], [-72, 66], [-178, 174]]` (`WL = 353`),
- `NWIN = 2,604`, `D_WJ <= 2^-51.6534`, `D_LAB_SYM <= 2^-8.6127`,
  `KB_C132 / KB_BUCKET = 0.416667` (proved directly from the Lattice Lemma in `lemmas.md` Section 3.2
  and verified in exact rationals by `c19c_c132`, plus the coarse 132-bit same-`u` difference-set
  check `c9_kb_132: <= 48 * KB_BUCKET < 96 * KB_BUCKET`),
- Lemma V (`success.md` Section 7.4): all 11 unchecked drop sites (`8` in `WLT`, including exact
  `P1_3WIN` `c3: w = 3`, `bc: w = 4`, plus `3` exact `SQ13` columns `NW[1..3]`; `ROWSG` is 100%
  checked), giving **`D_WLT <= 2^-24.3489`** and **`D_M = 3,732`**,
- Cap and defect tails at `Q1GD = 29,952,000,000,000` (`NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `G = 45,000`):
  `d_f <= 2^-50.8487`, `d_p2 <= 2^-23.7682`, `d_cl <= 2^-30.9419`, `d_rq <= 2^-22.4275`,
  `d_rl = 0`, `glob <= 2^-19.4184`, giving `lo_run >= 0.999975283125` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md` (`D_SITES`,
`E_FIX`, `D_YGEN`, 256-chain `yround` slack, `D_BATCH`, `d_f`, Lattice Lemma, Lemma R, `NWIN`,
2-strip `KB_C132`, coarse 132-bit `c9_kb_132`, Lemma K, exact `keys` CFG `1237/9`, and
`OVF_CHAIN_VISITS` with `PHIN_OVF` and mixed-defect siblings), `selected-x.md` (denominator-cleared
selected-`X` fiber bound `<= 30`), `fabric.md`, and `callbacks.md`. Running `run.py` verifies
`certificate.py`, expands and checks all 7 kernel files and all 69 LLVM 23.1.3 audit units
(`encoding-audit.json`), simulates `card44_init_n`/`fwd`/`bwd`/`keys` on 4 real secp256k1 `Y`s x 6
mined `X`s (`144/144` exact EC leaf matches), runs the integrated zero-synthesis builder-to-reader
round-trip (`36/36` exact EC leaves, strict W2 zero-latch assertion), tests 16x-unrolled `ovf_scan`
(0-hit, inline-hit, 3-way collision + `p[63]` mismatch rejection, marginal `65/8` insns/rec),
`xemit_ovf -> ovf_scan_p0 -> hh_ovf_clr -> yhome_reset` (with zero `HH_INLINE` reads/writes/CASPs and post-reset atomic allocation verified), direct `reqh`/`reqh0 -> dlvq -> sendh_from_req`/`sendh`
(loading `H_lo, H_hi, reply_va` directly from queued `REQ_64B` in AArch64 assembly), interleaved 2-sender `generic.s`
`SWP` `INBOX_LOCK` + `LDAXR`/`WFE` monitor-granule wakeup verification (including receiver-sleeps-first), `yworker_once` Phase-0/fin with dead callback reads/calls removed (`STATE+112 == 0, STATE+168 == 0`),
`pfilt`/`psel`/AAPCS64-safe `ptick` (preserving full 88-bit home IDs through `dlvq`, tested against a caller-saved-clobbering sink), `fwd` on `n = 0..9` and `bwd` on `n = 1..9`, all 6 adversarial boundary
tests (sequential `G1 -> G2` `CASP` winner/loser + `ovf_scan` resolution, missing-payload corruption
detection, `H_OVF_CUR` saturation + `STADD #-32` bounce-back on both `leaf.s` and `xemit_ovf`,
per-`FAM` latch isolation, Phase-0 zero `HH_INLINE` touches, and `g == 0` bit-0 tag round-trip
preserving both `k == 1` and `k == 2^35 + 1`), `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`,
`ybank_sweep`, 5,000 bit-extraction vectors, 200 `OFFS3_86`/`OFF3FF` vectors, `table_check.py`,
`archive_check.py`, `math_checks.py`, `numeric_check.py`, and 32 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(18/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^41`);
the maximum group has `72,275,946,552` chains, fitting 539 of 1,024 archive banks (`2^27` slots each).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`220,180` LLVM-assembled bytes + `262,144` analytic bytes
= `482,324 B <= 1,048,576 B`). The explicit `2^114` cold protocol allowance dominates
`COLD_EXPLICIT_BOUND` (covering all `2^88` homes, `N_T` table banks, `NODES` generators, and
`COLD_SCHEDULE`), with `KSEL_BUILD = 1,044,480` charged on top.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies with
`-triple=aarch64 -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 43,563 insns including 213 `CASP` and 96 `UBFIZ`;
`secp_fe.s`: 3,683; `pointer_init.s`: 51; `ystage.s + ytransport.s`: 1,288; `generic.s + route.s`:
3,475 including 1 `UBFIZ` and 4 `LDAXR`) plus all 64 generic role/PE bindings (199 insns = 796 B each):
69/69 exit 0, exact byte match `220,180 B` per endpoint, zero unassembled deltas. The default Python
experiment verifies all 7 input kernel SHA-256 digests, all 5 expanded template SHA-256 digests, and
all 64 materialized generic role/PE binding SHA-256 digests and counts against `encoding-audit.json`
without invoking LLVM inside the credential-free container.
