# Flat 64-Bit FAM-in-Address Three-Window Eisenstein Stored-Leaf Birthday Search on secp256k1 (123.013427197172411)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and fresh
algorithm coins, this cold classical algorithm recovers `x` with probability at
least `0.39` (`Q = O => x = 0`) at expected classical work at most
`2^123.013427197172411` reference units (`C = 1,000` scalar AArch64 instructions per
unit), exact rational `time_log2 = 123013427197172411/1000000000000000` (`123.013427197172411`).
This is `0.022648802081408` bits (`22.65 mbit`) below `123.036075999253819`, the board's current
best (`d3525e89`, `aburan28`, in review; `24.15 mbit` below `33d00789`, `soispoke`,
`123.037576339062319`). Every claim here rests on the files of this package.

The gain comes from five mechanisms implemented in the shipped AArch64 kernels and priced in
`certificate.py`:
1. **`FAM`-in-address `[61:57]` sub-apertures + raw 64-bit route latch `L` (Section 3.4, `fabric.md` Section 2.4):**
   moving the 5-bit table/window id `FAM` from `L[41:36]` into aperture address bits `[61:57]`
   (32 sub-apertures of 128 PiB inside `[2^62, 2^63)`) frees all 64 bits of `L` for a raw bank limb,
   cutting `Y`-frame table-word generation (`OFFS3_86`/`OFF3FF`) from 94 to 71 instructions/Y,
   enabling Win-2-first latch reuse across `JK`/`fwd` passes (`-16` route stores per 4 `Y`s), and
   removing `BT` and `P1` tag words from the `X` frame (`39` vs `54` setup instructions per 6 entries).
2. **Global pool-independent `BT` `(115, 115, 26)` + private 4-GiB `BT2_26_PRIV` (`BLK3F`/`BLK3F1`):**
   two 115-bit global shared windows (`R = 51`, `2^64` 128-PiB banks each, `FAM = 0, 1`) store `q` and `c`
   directly into `L` with zero shift/mask, while the remaining 26 bits sit in a private 4-GiB `G` table
   at `0x0600_0000_0000_0000`, saving 60 instructions per `Y` (`-10.00` insns/inc).
3. **Per-pool `P1` `(96, 96, 64)` (`P1_3WIN`):**
   windows 0 and 1 (`R = 32`, `2^64` 256-GiB banks each) store `x2` and `x5` directly into `L`, and
   window 2 (`64` bits via `extr x1, x6, x0, #32`, `R = 51`, `2^13` 128-PiB banks) takes a single
   `lsr x12, x1, #51`, saving 18 instructions per `Y` (`-3.00` insns/inc). Together with Win-2-first
   latch reuse, `fwd` drops `1,322 -> 1,318` and `bwd` drops `16,787 -> 16,463` over 24 incidences
   (`-328` insns = `-13.67` insns/inc vs `d3525e89`, `-83.33` insns/inc vs `8cc64cb7`).
4. **Enlarged blocks (`K1 = 4,096`, `K2B = 16,384`) + 1-record-direct `HCHGI` + chain-disjoint `pfilt`/`psel`:**
   adopting `a8c8101e`'s `K1 = 4,096` / `K2B = 16,384` transport (`h2big`, 2,176 ADR trampolines),
   balanced `(21, 21, 24, 22)` emitted labels, and chain-disjoint Phase-0 `pfilt`/`psel`/`ptick`
   (`PF_CAND = 278`, `PSEL_POOL = 295,168`), and upgrading `dlvh` to per-record post-increment
   `ldp x16, x17, [x24], #32` with 1-record-direct `HCHGI` (`MAIN_VISIT = UNWEIGHTED_VISIT = 7`, down
   from `10`/`12`; `HCHG_LS1 = 7`, `DLVHB = 16,458`, zero `x24 == 0` backup path, and an empty-intersection
   `subs`/`csel` guard on the segmented slow path).
5. **Exact 3-window two-class Eisenstein reduction (`B` and `C`) and `Q1GD` retune:**
   evaluating Lemmas E, F, K (including explicit fractional-part carries on `A = P1 + P2` and
   `B = P3 - P1`, `lemmas.md` Section 4.1), R and `KB_C132` directly on the 3-window sums using
   class `B` (4 terms for `E + b^4`, eliminating class `EB`) and class `C` (3 terms for `F`, `G`)
   cuts `WH: 640 -> 315`, `WL: 964 -> 353`, `NWIN: 5,100 -> 2,604`, `KSEL_BUILD: 2,403,328 -> 1,044,480`,
   and `D_LAB_SYM: 2^-8.846 -> 2^-10.2707`, paired with `G_GROUPS = 45,000` (`G_EXP = 18`),
   `Q1GD = 256 * 117,000,000,000`, and exact `keys` accounting (`KFC = 10`, `KEY_INC = 416/3`,
   `KEY_INC + 6*PJ_MEAN` matching the exact `1310/9` CFG expectation of `kernels/leaf.s:keys`).

All work across every processor is charged: cold initialization, Phase-0 `X`-pair mining, table
construction across all `N_T` shared banks and private tables, explicit `N_T`-wide table-build
completion barrier, coins, arithmetic, routing, home joins, candidate verification, explicit scalar
memory-fabric services (`MSG = 256`, `GEN_MUL = 912,688`), exception ceilings, barriers, phase
control, and output. Preprocessing is at most `2^115.4998` units (included in `E_run`), advice is
zero, and peak reserved memory across all nodes, archive banks, shared table banks (both 128-PiB
and 256-GiB), and fabric switches is `336,729,316,590,703,568,022,677,962,718,387,097,905,696` bytes
(`<= 2^137.950642 B < 2^138 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132717855411963068208867419373744783840`,
  `p_gate = K_GATE / 2^128 <= 0.390022723225030`.
- Opened-run success lower bound: `lo_run >= 0.999941738715`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.337582` instructions (`<= 2^124.371798`
  units, `<= 42.2425` insns per full-horizon leaf).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.979212` instructions
  (`<= 2^123.013427197172411` units).

## 1. Lineage and Credits

This submission builds on **`d3525e89`** (`aburan28`, `123.036075999253819`, `KFC = 9`),
**`33d00789`** (`soispoke`, `123.037576339062319`, shared table banks and 3-window `(86,85,85)`
pipeline), and **`a8c8101e`** (`trgarrett`, `123.133907809987990`, `K1 = 4,096`, `K2B = 16,384`,
balanced `(21,21,24,22)` labels, `h2big`, and chain-disjoint `pfilt`/`psel`). Those packages build
on **`8cc64cb7`** (`bradcush`, `123.138763687151084`), **`8fff60c5`** (`GoForceX`,
`123.148512898914260`), **`838b03f3`** (`soispoke`, `123.149554`), and **`283cdacf`** (`soispoke`,
`123.186563709484764`):
1. **`283cdacf`** introduced the explicit PULP AXI memory-fabric construction (`fabric.md`), counted
   scalar generic (`MSG = 256`) and callback services (`callbacks.md`), owner-shared `Y` transport
   (`Y_TRANSPORT = 129`, `OFFER = 576`), direct-`R2`-pointer home hashing (`NEW_INSERT = 3`),
   direct-push `R -> H` delivery into `R2`, dedicated `SP` source-pointer tables on `R`, `JK` word-7
   seed linking, `EB` static pointer pairs, the pointwise joint-label derivation, global
   `PAIR_INVERSE_EXC_WORK` charging, and the denominator-cleared selected-`X` fiber bound
   (`selected-x.md`), building on `4ce2d07e` (`bradcush`) and `d719e7cb` (`Jaydearcadian`), and
   `c4291c3b` (`aburan28`).
2. **`4e2d5241`** (`DeanMojo`, `db1d7ca7`, `123.324660124`) supplied the concrete uniform 64-bit
   flat analytical address space `[0, 2^64)` per processor with explicit `TBZ`/`TBNZ` block ends
   (building on `4d4e224b` by `GoJackzi`, `7f03684c` by `hosein-ul`, and `94ae0ccc` by `kaankolcu`).

## 2. Analytical Machine Model, Premises, and Complete 64-Bit Flat Maps

### 2.1 Explicit Machine Premises

This is an **analytical machine entry** under `tracks/docs/COST_MODEL.md` ("work in scalar AArch64
instruction equivalents, including arithmetic, loads/stores, addressing and control... Count other
work on the same scalar 64-bit instruction basis... memory has no scalar contribution or
tie-break"). We do **not** claim Armv9.6-A 56-bit physical hardware addressing on `G` or `R`.

Disclosed premises:
1. **Uniform 64-bit flat local address space `[0, 2^64)` per processor** (disclosed convention of
   `4e2d5241`): only explicitly backed regions below count toward `PEAK_BYTES`; every scalar
   load/store targeting a backed address in `[0, 2^64)` counts as 1 instruction. No VMSAv9-128 MMU,
   page tables, `FEAT_D128`, `FEAT_LVA3`, `FEAT_S1PIE`, or stage-1 permission faults are used.
2. **AArch64 ISA extensions** (verified by `kernels/a64.py` and independently assembled by LLVM 23.1.3
   `llvm-mc` across all 69 expanded units): base AArch64 scalar integer instructions (including `ADR`),
   `FEAT_LSE` (`LDADD`, `STADD`, `STADDL`, `SWP`), `FEAT_LRCPC2` (`STLUR`), `FEAT_LS64`
   (`LD64B`/`ST64B`, restricted to 64-byte-aligned backed addresses and even base registers `<= 22`),
   `DC ZVA` (2,048-byte zeroing granule on `H`), `FEAT_RNG` (`RNDR`), `FEAT_CMPBR`
   (`CBHS`/`CBHI`/`CBEQ`), and `WFE`/event wake semantics without spurious unrelated wakeups.
3. **Explicit scalar memory fabric (`fabric.md`)**: every cross-node transfer is a counted scalar
   store/load/ACK over the 64-bit-address, 84-bit-tag PULP AXI tree.
4. **Heuristic / randomness premises**: uniform secp256k1 challenge `Q = [x]P` and independent fresh
   `RNDR` coins; finite experiments in `experiment.py` check assembly, three-window arithmetic
   through the aperture model, exact EC labels on finite samples, hop-1/hop-2 delivery, routing
   flushes, per-record `dlvh`, meter behavior, and map disjointness, never production runtime or RTL.
5. **Shared read-only table banks and `FAM`-in-address `T` aperture (`fabric.md` Section 2.4, Section 3.4):**
   Extending `33d00789`/`d3525e89`'s shared-bank aperture `[2^62, 2^63)` on `G`, address bits `[61:57]`
   partition the aperture into 32 fixed 128-PiB sub-apertures (`FAM in 0..31`; 30 used), and a store
   to the aperture sets the raw 64-bit route latch `L` (no `FAM` bits in `L`). Each table bank of
   family `FAM` backs its own sub-aperture interval `[2^62 + (FAM << 57), 2^62 + (FAM << 57) + B_size)`
   (`B_size = 2^57` for the 18 large families, `2^38` for the 12 small `P1` W0/W1 families). A subsequent
   `LD64B` from `a in [2^62, 2^63)` captures `(FAM = a[61:57], POOLREG, L)` and forwards the unmodified
   64-bit address `a` to the unique role-`B` table bank named by that triple (ignoring `POOLREG` for
   global `BT` `FAM in {0, 1}`), reading 64 bytes from the bank's backed sub-aperture interval.
   There are `N_T = 3,626,814,415,382,430,531,715,072` (`2^81.5850`) passive table banks:
   `N_T_LARGE = 36,956,538,543,007,596,544` 128-PiB banks and `N_T_SMALL = 12 * 2^78` 256-GiB
   banks (`P1` windows 0 and 1). Every bank index is disjoint from archive banks `B` inside the 82-bit
   role-`B` index space (`< 2^82`). Every bank row is built by counted instructions with unchanged
   builders running on `T`'s dedicated 64-KiB `builder_stack` `[0x800000, 0x810000)` (Rows 8 and 9,
   nothing amortized; `tbldk` writes `FAM`-bearing addresses directly to `+120`/`+248`), followed by an
   explicit `N_T`-wide completion barrier (`T_BUILD_BARRIER`), and every bank byte and switch reserve
   counts in `PEAK_BYTES < 2^138 B`. As in `33d00789`/`d3525e89`, reads are priced as counted scalar
   loads and latch stores with no timing, bandwidth, or contention modeled beyond the instruction count.

### 2.2 Backed data and service maps

Exact intervals generated from `certificate.py` (every end exclusive; `T_APERTURE = [2^62, 2^63)` and
`POOLREG = 20 TiB` are non-RAM decode aliases checked disjoint from every backed region by
`c_service_decode`). Each role also carries a conservative `PROGRAM_BYTES + 2 MiB` reserve beyond its
interval sum.

**B**: 4611686020628348928 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x4000000000000000` | 4611686018427387904 |
| `B_META` | `0x4000000000000000` | `0x4000000080000000` | 2147483648 |
| `B_INBOX` | `0x4000000100000000` | `0x4000000101000000` | 16777216 |
| `B_CTRL` | `0x4000000200000000` | `0x4000000201000000` | 16777216 |
| `B_CODE_GENERIC` | `0x4000000400000000` | `0x4000000401000000` | 16777216 |

**G**: 2439438784456370720 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `LC1` | `0x0` | `0x80000000000` | 8796093022208 |
| `YR` | `0x200000000000` | `0x210000000000` | 1099511627776 |
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4398046511104 |
| `YQ_YVIEW` | `0x27ffffffffc0` | `0x281080000000` | 70866960448 |
| `EB` | `0x2a0000000000` | `0x2a2000000000` | 137438953472 |
| `CN` | `0x540000000000` | `0x7236f94800000` | 1916928000000000 |
| `CNM` | `0x8000000000000` | `0x85a995c000000` | 99614720000000 |
| `H1_CONTIG` | `0x100000000000000` | `0x500000000000000` | 288230376151711744 |
| `BT2_26_PRIV` | `0x600000000000000` | `0x600000100000000` | 4294967296 |
| `F_W0_PRIV` | `0x800000000000000` | `0x820000000000000` | 9007199254740992 |
| `FWD_W0_LINE0` | `0x880000000000000` | `0x888000000000000` | 2251799813685248 |
| `FWD_W0_LINE1` | `0x8a0000000000000` | `0x8a8000000000000` | 2251799813685248 |
| `G_BATCH_META` | `0xd000000000000000` | `0xd003696be62521a0` | 960337073742240 |
| `REQ_CURSOR_MONITOR` | `0xd7fffffffffff800` | `0xd800000000000000` | 2048 |
| `REQ_64B` | `0xd800000000000000` | `0xf5a0000000000040` | 2134706223373615168 |

**H**: 69632262740725760 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16777216 |
| `H_WIN_BUF` | `0x7fff0000000000` | `0x7fff0001000000` | 16777216 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1048576 |
| `H_BULK_CTRL` | `0x7ffffffc000000` | `0x7ffffffc010000` | 65536 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2097152 |
| `R2_32767T` | `0x80000000000000` | `0xffff0000000000` | 36027697507336192 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x401763ac8b305000` | 6583517185069056 |
| `HH_2p50` | `0xff80000000000000` | `0xffa0000000000000` | 9007199254740992 |
| `NX_16383T512G` | `0xffa0000000000000` | `0xffdfff8000000000` | 18013848753668096 |

**R**: 9169469579124129792 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `RCS_CTRL` | `0x8000` | `0x114000` | 1097728 |
| `R_SLOTS_1024x256K` | `0xc40000000000` | `0xc40010000000` | 268435456 |
| `R_SLOT_TABLES` | `0xc00002000000` | `0xc00004000000` | 33554432 |
| `R_GENERIC` | `0xc00001400000` | `0xc00001600000` | 2097152 |
| `LC2` | `0x200000000000` | `0x400000000000` | 35184372088832 |
| `RC2` | `0x600000000000` | `0x800000000000` | 35184372088832 |
| `E2P` | `0x800000000000` | `0xc00000000000` | 70368744177664 |
| `R_SP_TBL` | `0xfffffff00000` | `0x1000000000000` | 1048576 |
| `DPW_RCB` | `0x1000000000000` | `0x3f41000000010000` | 4557642822899007488 |
| `H2U_CONTIG` | `0x8000000000000000` | `0xc000000000000000` | 4611686018427387904 |

**T (large 128-PiB bank, family `FAM`, exemplar `FAM = 0`)**: 144115188097875968 charged bytes per endpoint (`T_BYTES`); **T (small 256-GiB `P1` bank, family `FAM in {2,3,5,6,8,9,11,12,14,15,17,18}`, exemplar `FAM = 2`)**: 274899927040 charged bytes per endpoint (`T_SMALL_BYTES`, backing `[2^62 + (FAM << 57), 2^62 + (FAM << 57) + 2^38)`). All 30 family maps (`T_BANK_REGIONS(FAM)`), `T`'s 64-KiB `builder_stack` (`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`) inside `T_CTRL_CODE`, and `G`'s 64-KiB `builder_stack` (`[34 TiB + 0x7c00000, 34 TiB + 0x7c10000)`) inside `G34_CTRL_MMIO` are checked backed and disjoint by `certificate.py`.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `T_CTRL_CODE` | `0x10000` | `0x1010000` | 16777216 |
| `T_GENERIC` | `0xc00001400000` | `0xc00001600000` | 2097152 |
| `T_BANK_128P` (`FAM = 0`) | `0x4000000000000000` | `0x4200000000000000` | 144115188075855872 |

The population is `2^58` arithmetic `G` plus one controller, `2^40` relays, `2^82` homes, `2^58`
archive banks `B`, `N_T_LARGE = 36,956,538,543,007,596,544` large table banks, and
`N_T_SMALL = 12 * 2^78` small table banks (`N_T = 3,626,814,415,382,430,531,715,072`).
Total peak memory is `336,729,316,590,703,568,022,677,962,718,387,097,905,696` bytes, at most
`2^137.950642 < 2^138`.

## 3. Three-Window Kernels, Record Packing, and Measured Instruction Counts

### 3.1 Three-Window Decompositions (`BT`, `P1`, `E`/`G`, `F`/`fwd`)

All four decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 144 real secp256k1 leaves:
1. **`BLK3F` / `BLK3F1` (`kernels/leaf.s`, 20 instructions each: 16 direct + 4-insn `A4`; runs twice per incidence):**
   decomposes `w = (a, q, c, d)` into `(115, 115, 26)`:
   - Window 0 (`FAM = 0`, `0x4000<<48`, global): row `a[50:0]` (`bfi x7, \a, #6, #51`), raw latch
     `\q` (`str \q, [x7]; ld64b x20, [x7]`), covering `(q << 64) + a[50:0]`.
   - Window 1 (`FAM = 1`, toggled via `eor x7, x7, #0x0200000000000000`, global): row `d[63:13]`
     (`lsr x10, \d, #13; bfi x7, x10, #6, #51`), raw latch `\c` (`str \c, [x7]; ld64b x12, [x7]`),
     covering `(c << 128) + (d[63:13] << 205)`.
   - Window 2 (private 4-GiB `BT2_26_PRIV` at `0x0600_0000_0000_0000`): 26-bit index
     `extr x10, \d, \a, #51; bfi x8, x10, #6, #26; ld64b x12, [x8]`, covering
     `(d[12:0] << 192) + (a[63:51] << 51)`.
   `BLK3F1` enters with `x7` already at `FAM = 1` from the prior call (reusing `x7` on the five
   `w_-` incidences per `Y` and eliminating `BTBO`/`BTBE` entirely).
2. **`P1_3WIN` (`kernels/leaf.s`):**
   one `ld64b x12, [x29]` loads the three sub-aperture bases `sub_base(2 + 3*j + k)` into `x15..x17`
   from `e+344..360` and decomposes `z^2 = (x0, x2, x5, x6)` into `(96, 96, 64)`:
   - Window 0 (`R = 32`, 256-GiB banks): `bfi x15, x0, #6, #32; str x2, [x15]; ld64b x22, [x15]`.
   - Window 1 (`R = 32`, 256-GiB banks): `lsr x12, x6, #32; bfi x16, x12, #6, #32; str x5, [x16]; ld64b x18, [x16]`.
   - Window 2 (`64` bits via `extr x1, x6, x0, #32`, `R = 51`, 128-PiB banks):
     `bfi x17, x1, #6, #51; lsr x12, x1, #51; str x12, [x17]; ld64b x18, [x17]`.
   Carry counters (`x0 <= 3`, `x2 <= 2`) and final `madd`s keep `P1_5WIN`'s exact structure.
3. **`E`, `G` `(86, 85, 85)` and `F`, `fwd` `(45, 89, 89)` (`JK`, `LKP6_PAIR`, `LK1`, `OFFS3_86`, `OFF3FF`):**
   `OFFS3_86` (19 insns) and `OFF3FF` (33 insns) embed sub-aperture bases (`FAM = 20..29`) in each
   `Y`-frame row pointer (`R = 49` for 256-B `E`/`G`/`F` rows, `R = 50` for 128-B `fwd` rows) and
   store raw unshifted bank latches (`71` insns/Y total, down from `94`). Window 0 of `F` and `fwd`
   stays private on `G` (`2^45` rows carrying `S_HIGH`). On the second pass of `JK` (`KLKB3`,
   `KLKB3F`, `KLKB3E`) and `fwd` (`LK1`), reading window 2 first reuses the already-latched value
   of `L`, eliminating 4 route-latch stores per `Y` (`-3` insns/Y in `bwd`, `-1` insn/Y in `fwd`).
4. **Two-class Eisenstein `K'` pick (`eisr3`, 43 insns):**
   using exact 3-window classes `B` (54 `ksel` cells, 6 candidates) and `C` (48 cells, 6 candidates)
   eliminates class `A` and class `EB`. `certificate.py` (`c10k`) verifies every cell and
   `table_check.py` executes `eisr3` at both corners of every cell.

### 3.2 Record Packing, `K1 = 4,096` / `K2B = 16,384` Transport, and 1-Record `HCHGI`

- **Balanced `(21, 21, 24, 22)` labels and `w2, w3`:** `EM` packs `d1 = I >> 24` (40 bits),
  `d2 = lb >> 22` (42 bits), `k2 = (o >> 42) << 42 | (lb >> 22)` (64 bits: 22 top bits of `o` + `d2`),
  and `k3 = (J >> 21) << 21 | ((o >> 21) & (2^21 - 1))` (64 bits: 43 top bits of `J` + 21 middle bits
  of `o`). `w2, w3` remain 127-bit `j`-free records (`Q1GD = 29,952,000,000,000 < 2^45`, `KEY_INC = 416/3`, `KFC = 10`).
- **Explicit `TBZ`/`TBNZ` block ends (`EXC_ENTRY = 0`), `K1 = 4,096`, `K2B = 16,384`:**
  `EM` and `xemit` test bit 17 (`131,072` B, 256-KiB `H1` stride); `H2B` tests bit 19 (`524,288` B,
  1-MiB `H2U` stride) through 2,176 two-instruction `ADR` trampolines into `hfshared` (farthest
  `TBZ`/`TBNZ` in `route.s` `< 32 KiB`). `h2s` handles 4,096-record full blocks (`H2S_BLK = 23,069`)
  and partial blocks via `h2big` + binary chunks (`H2S_PFIX = 84`).
- **1-record-direct `HCHGI` (`kernels/route.s`):** `dlvh` loads each record via post-increment
  `ldp x16, x17, [x24], #32` and swaps `x24 = rec_addr + 32` directly into `HH[u & (2^50 - 1)]`.
  Because `x24` is always `>= 32` and 32-byte aligned (bit 3 = 0, disjoint from 16-byte+8 chain tags
  with bit 3 = 1), `HCHGI` reads a single record at `[x11, #-32]` with no self-pair branch and no
  second-record check, cutting `MAIN_VISIT` and `UNWEIGHTED_VISIT` from `10`/`12` to `7` (`HCHG_VER = 5`,
  `HCHG_LS1 = 7`, `DLVHB = 16,458`) and eliminating `r2 == 0` backup copies.
- **Chain-disjoint Phase-0 filter (`pfilt`/`psel`/`ptick`):** `pfilt` (`<= 49` insns) and `psel`
  (static loop-bound ceiling `PSEL_STATIC_CEILING = 260,281 <= PSEL_POOL = 295,168` across at most
  3 previously selected reports, computed from decoded `psel` instructions in `encoding_checks.py` and
  emitted by `certificate.py` and `experiment.py`) compute exact chain identity `(g, floor(idx / 32736))`
  via `umulh(w3 >> 7, 0x8020080200802009) >> 9`. On each passing candidate, `ptick` writes the 6-word
  command-2 `dlvq` message `[2, H_lo, H_hi, cand_slot, rec_ptr_u, rec_ptr_v, 0, 0]` (preserving all 82
  bits of the originating home identity `H_id = H_lo | (H_hi << 64)`) into `H`'s `resolve_scratch` and
  invokes `blr x22` (`PF_CAND = 278` charges the full passing-candidate loop and call overhead plus two
  canonical squares; command-2 send is charged in `RESOLVE`, and unchanged `dlvq` queues the 5 payload
  words `[H_lo, H_hi, cand_slot, rec_ptr_u, rec_ptr_v]` so the collector reconstructs the exact 84-bit
  return route `(H_lo, (2 << 18) | H_hi)`).
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** unchanged (`DELTA_F = 2^100`,
  `METER_CHUNK = 15`, `d_f <= 2^-50.6967`).

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (4 Ys = 24 inc, 0 fixups) | `1,318` | `1,318` (`FWD_INC = 1301/24`; `d3525e89`: `1,322`) | `0` |
| `bwd` (4 Ys = 24 inc, 0 fixups) | `16,463` | `16,463` (`BWD_INC = 16439/24`; `d3525e89`: `16,787`) | `0` |
| `keys` (4 Ys = 24 inc, 144 leaves) | `3,507` | `<= 3,768` (worst-case `JPATH`; exact CFG mean `1310/9`/inc = `KEY_INC(416/3) + 6*62/54`, `KFC = 10`) | `+261` |
| `EM` block end (`FLUSH`, straight / wait bound) | `18 / 26` | `FLUSH + DONE_C1 = 18 + 8` | `0` |
| relay `bulk_r_receive` a block | `15 / 23` | `R_RECV = 23` | `0` |
| `h2s` full 4,096-record block (`H2S_BLK`) | `23,069` | `23,069` | `0` |
| `h2s` partial path, `n < 4,096` records | `<= 84 + 6n` | `H2S_PFIX = 84`, `6` a record | `0` |
| hop-2 block end (`FLUSH2`, trampoline) | `21 / 29` | `FLUSH2 + DONE_C = 21 + 8` | `0` |
| `dlvh` 16,384-rec non-`HCHGI` (`DLVHB`) | `16,458` | `16,458` | `0` |
| `dlvh` 1-bucket collision (`MAIN_VISIT`) | `7` | `7` (unweighted: `7`) | `0` |
| `bulk_h_receive` a block | `25 / 33` | `BULK_H = 33` | `0` |
| `fin1` a relay (group final, straight) | `22` | `FIN1 = 22` in `FINAL = 1,595` (`PDEF = 1,458`) | `0` |
| Phase-0 `xemit` block-full flush | `17` | `FLUSH = 18` | `+1` |
| relay member tables (1,024 members) | `2 + 1024*8,203` | `RTBL_INIT = 8,399,874` | `0` |
| `zero16384` pass (512 `DC ZVA`) | `1,026` | `ZERO_PASS = 1,026` | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (a mining candidate, passing path) | `<= 49 + 16 + 5` | `PF_CAND = 70 + 2*104 = 278` | `0` |
| `psel` 1,024 reports (static ceiling / high-half-tie fixture) | `<= 260,281` / `199,541` | `PSEL_POOL = 295,168` | `+34,887` |
| `h2s`, relay's last final + `h2sd` | `<= 90 + 6n` | `H2S_PFIX + H2S_LAST + H2S_DONE = 84 + 2 + 4` | `0` |
| `dlvh` segmented path (15 shapes incl. `frontier > end`) | `<= 32,784` | `DLVHS = 49,195` | `+16,411` |
| `init3` / `tinit` a word | `4 / 3` | `INIT3_BKT / TINIT_ENTRY = 4 / 3` | `0` |
| `OFFS3_86` / `OFF3FF` / `OFFS3_86` (`Y` table words) | `19 / 33 / 19` | `YR_WORDS_NEW = 71` (`YR_BLK = 62,381`) | `0` |
| `tbldk` bank of `n` rows (`E`, `G`, `F`) | `4,268 + 745 n` | `4,268 + 745 n` | `0` |
| `tbld` bank (`P1`: 2 variants; `fwd`: 4 variants) | `26 + 40 n`; `48 + 80 n` | `26 + 40 n`; `52 + 400 n` | `0`; `+4 + 320 n` |
| `tbldf` bank (`BT`) | `4 + 52 n` | `4 + 52 n` | `0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `351,412 + 262,144 = 613,556 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+435,020 B` |

### 3.4 Shared Table Banks (`T` endpoints): inventory, tags, traffic, build and memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `BT` W0, W1 | global (1 copy) | `115, 115` (`R = 51`) | 64 | 128 PiB | `tbldf`: 52 | `2^65` |
| `BT` W2 (`BT2_26_PRIV`) | private on `G` | `26` (`2^13` x `2^13`) | 64 | 4 GiB | `tbldf`: 52 | private |
| `P1` W0, W1 (6 x `X_j`) | per-pool (`2^14`) | `96, 96` (`R = 32`) | 64 | 256 GiB | `tbld` (2v): 40 | `12 * 2^78` |
| `P1` W2 (6 x `X_j`) | per-pool (`2^14`) | `64` (`R = 51`, `2^19` sub-blks) | 64 | 128 PiB | `tbld` (2v): 40 | `6 * 2^27` |
| `E`, `G` | per-pool (`2^14`) | `86, 85, 85` (`R = 49`) | 256 | 128 PiB | `tbldk`: 745 | `2 * 2^52` |
| `F` W1, W2 | per-pool (`2^14`) | `89, 89` (`R = 49`; W0 45b priv) | 256 | 128 PiB | `tbldk`: 745 | `2^55` |
| `fwd` W1, W2 | per-pool (`2^14`) | `89, 89` (`R = 50`; W0 45b priv) | 128 | 128 PiB | `tbld` (4v): 80 (chg 400) | `2^54` |

Total endpoints: `N_T_LARGE = 36,956,538,543,007,596,544` (`2^65.0025`), `N_T_SMALL = 12 * 2^78`
(`2^81.5850`), `N_T = 3,626,814,415,382,430,531,715,072` (`2^81.5850`). All 30 `FAM` ids (`0..29`)
fit inside aperture address bits `[61:57]` (`< 32`) and map to pairwise-disjoint 82-bit role-`B`
indices (`< 2^82`, `fabric.md` Section 1).

**Frame words.** `ENTRY_X = 18 + 12 = 30` (Row 7) covers the per-`X_j` sub-aperture bases
(`e+344, +352, +360` holding `sub_base(2 + 3*j + k)`) plus `C0` at `e+376` (`j = 0`). No `P1` or
`BT` tag words are needed in the `X` frame; `t_entry` (`bank_checks.py`) writes them in
39 instructions for six entries (`6.5` insns/entry `<= 12` charged). `OFFS3_86` and `OFF3FF` write
the exact 22 `Y`-frame pointer and raw-latch offsets (`YFRAME_DOC`) verified over 200 random vectors.

**Aperture traffic (24 incidences = 4 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `BT` | 96 | 96 |
| `P1` | 72 | 72 |
| `E`, `G`, `F` (in `JK`) | 52 | 128 |
| `fwd` | 12 | 16 |
| all | 232 | 312 |

That is `13` aperture `LD64B` and `9.67` route stores per incidence (`832` aperture payload bytes/inc,
plus 2 private `BT2_26_PRIV` loads/inc). Over the full horizon the aperture serves at most
`2^130.0525` `LD64B`. Remainder tables `FWD_REM = (8, 333, 657, 984)` and
`BWD_REM = (0, 4112, 8221, 12329)` match the executed 1-, 2-, and 3-`Y` runs exactly. A premium of
`k` extra instructions per aperture `LD64B` would raise the bound by about `0.020` bit per unit of `k`.

**Build and barrier.** Unchanged builders (`tbldk`/`tbld`/`tbldf`) construct every shared bank and
private table on `T`/`G`'s dedicated 64-KiB `builder_stack` (`table_check.py` verifies 444 rows across
222 bank and sub-block builds up to bank index `2^64 - 1` inside bounded per-`FAM` intervals, checks
stack low-water depth `<= 65,536 B`, dereferences both `tbldk`-written seed pointers `+120`/`+248`,
and rejects stripped-`FAM` reads and bank starts without offset). In addition, `bank_checks.py` runs an
integrated zero-synthesis builder-to-reader sparse-memory round-trip (`1 Y x 6 X = 36` leaves): every
shared aperture row and private table row (`BT2_26_PRIV`, `F_W0_PRIV`, `FWD_W0`) accessed by `fwd`/`bwd`/`keys`
is populated solely by executing `tbldk`/`tbld`/`tbldf` into bounded per-`(FAM, bank)` memory with explicit
builder-write provenance tracking (`out_m.written` checked before copying every expected word, including
zero-valued `FWD` variant 2), every table payload word and embedded `tbldk` seed pointer is read strictly
from those builder-populated dicts (`KeyError` on any missing bank, missing row, or absent payload word;
intentional poison is supplied only on the unused upper 32 bytes of verified existing `BT` rows, while
generator local RAM `LC1`/`EB`/`Y_VIEW`/stack uses `G`'s local dict), all 36/36 EC labels match, and
negative controls confirm immediate `KeyError` on an omitted zero-valued builder store at the copy boundary,
a stripped-`FAM` seed pointer, a removed `BT` bank's upper-half padding read, and a removed `F_W0_PRIV` word. Rows 8 and 9 charge all bank builds (`2^121.9027` total across
rows and bank starts, including global `BT` at `2^121.7005`, `P1` at `2^118.9069`, `BT2_PRIV_BUILD` at
`2^89.8074`, `NODES * XTBLD_PRIV` at `2^113.1612`, `N_T * T_NODE` at `2^106.0935`, and the explicit
7-level completion barrier `T_BUILD_BARRIER = 2^93.5009`). Unused upper halves of `BT` rows are poisoned
with random nonzero words (`POISON`) and all 36 EC labels (`1 Y x 6 X`) still match.

## 4. Complete 27-Row Expected Work Accounting

All 27 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(18/32))`, `Q1GD = 256 * 117,000,000,000`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, six `RESOLVE_RESERVE = 2^21`, six `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 1,347,633,141,406,275,955,894,857,053`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`), `ksel` derivation (`KSEL_BUILD = 1,044,480`) | `112.0307` | `0.0000%` |
| 2 | Initial `R_g` (`GEN_MUL = 912,688`) | `77.7998` | `0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `106.4577` | `0.0000%` |
| 4 | Phase-0 `X`-pair mining (`xemit` 4,096-rec blocks, `PF_CAND = 278`, `PSEL_POOL = 295,168`) | `123.0658` | `0.0404%` |
| 5 | Phase 1-3 coin scalars | `100.3527` | `0.0000%` |
| 6 | Selected `X` setup (`MX = 6`) | `77.5850` | `0.0000%` |
| 7 | `EB` entry `X` & headers (`ENTRY_X = 30`) | `87.4919` | `0.0000%` |
| 8 | Table construction: private `F`/`fwd` W0, shared `E`/`G`/`F`/`P1`/`fwd` banks, `N_T * T_NODE`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `118.9939` | `0.0024%` |
| 9 | Global `BT` W0/W1 banks + private `BT2_26_PRIV` (`T_BUILD_BT`) | `121.7005` | `0.0157%` |
| 10 | `LC1`/`LC2`/`RC2` init + relay member tables (`RTBL_INIT = 8,399,874`) | `100.0001` | `0.0000%` |
| 11 | Home `HH` zeroing (`HB = 50`, `DC ZVA`, 512 a pass) | `125.0029` | `0.1549%` |
| 12 | Home `R2`/`dlvh0` init | `86.3220` | `0.0000%` |
| 13 | Leaf generation + Y staging/transport + batch msg extra (`KFC = 10`, `KEY_INC = 416/3`) | `134.1584` | `88.3150%` |
| 14 | Fixup extra work | `107.7184` | `0.0000%` |
| 15 | Key canonicalization branch paths (`PJ_MEAN`) | `127.2348` | `0.7275%` |
| 16 | Routing + finals (`EMIT=7`, `K1=4096`: `H2S_BLK=23069`, `FINAL=1595`; `BLOCKH=16520` at `K2B=16384`) | `130.8082` | `8.6605%` |
| 17 | Home joins (`NEW_INSERT=3`, `MAIN_VISIT=7`, `STOP_CHECK`) | `128.7518` | `2.0820%` |
| 18 | Same-`X` visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` | `90.1225` | `0.0000%` |
| 19 | `K2`/`d4` verification checks (`HCHG_VER = 5`) | `112.3472` | `0.0000%` |
| 20 | Candidate listings (`HCHG_LS1 = 7`) | `95.2683` | `0.0000%` |
| 21 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`) | `117.6113` | `0.0009%` |
| 22 | Candidate resolution (`RESOLVE`: six pool `X`s, six `2^21` reserves) | `116.8421` | `0.0005%` |
| 23 | Phase-4 generator requests (`REQ_SERVE`) | `113.3007` | `0.0000%` |
| 24 | Group exchanges | `106.3252` | `0.0000%` |
| 25 | Global barriers (`MSG = 256`) | `112.6732` | `0.0000%` |
| 26 | Phase control | `106.1257` | `0.0000%` |
| 27 | Final discrete-log output | `20.0000` | `0.0000%` |
| **Sum** | **`E_run`** | **`134.337582`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.979212`** | **`time_log2 <= 123.013427197172411`** |

## 5. Exact Three-Window Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates Lemmas E, F, K (with explicit `(0, 1)`/`(-1, 0)` fractional-part carries on `A = P1 + P2` and `B = P3 - P1`), R and `KB_C132` directly on the executed three-window
pipeline (two Eisenstein classes `B` and `C`, three `BT` roundings `<= 3/2 + 2^-180`, balanced
`(21, 21, 24, 22)` labels):
- `ERRH = [[-110, 106], [-60, 61], [-158, 156]]` (`WH = 315`),
- `ERRL = [[-121, 122], [-72, 66], [-178, 174]]` (`WL = 353`),
- `NWIN = 2,604`, `D_WJ <= 2^-51.6534`, `D_LAB_SYM <= 2^-10.2707`, `KB_C132 / KB_BUCKET = 0.3333 < 0.34`,
- `P1_3WIN` carry counts `x2 <= 2` (`c3`) and `x0 <= 3` (`bc`) lie strictly inside `P1_5WIN`'s `4` and `5`,
  and `success.md` Section 7.4 derives all 11 unchecked drop sites (`WLT` and `SQ13` columns `NW[1..3]`,
  verified by `certificate.py:c_wlt_nw`), giving `D_WLT <= 2^-23.9393` (`bank_checks.py` verifies both
  fold outcomes of `P1_3WIN` on 36 exact integer cases including boundary drops),
- Cap and defect tails at `Q1GD = 29,952,000,000,000` (`NODES = 2^58`, `G = 45,000`):
  `d_f <= 2^-50.6967`, `d_p2 <= 2^-22.2276`, `d_cl <= 2^-27.9068`, `d_rq <= 2^-19.4274`,
  `d_rl <= 2^-22.5275`, `glob <= 2^-19.4150`, giving `lo_run >= 0.999941738715` and
  `p_gate * lo_run >= 0.39` in exact rationals.

Complete mathematical derivations appear in `success.md` (Section 7), `lemmas.md` (complete first-principles derivations of `D_SITES`, `E_FIX`, `D_YGEN`, 256-chain `yround` slack, `D_BATCH`, `d_f`, the Lattice Lemma, quantitative Lemma R/`D_LAB_SYM`, `NWIN`/`D_WJ`, `KB_C132`, Lemma K, exact `keys` CFG accounting `1310/9`, and all-overlap `_VAR_R_OUT`), `selected-x.md` (denominator-cleared
selected-`X` fiber bound `<= 30`), `fabric.md`, and `callbacks.md`. Running `run.py` verifies the
exact-rational `certificate.py`, expands and checks all 7 AArch64 kernel files and all 5 expanded
template SHA-256 digests plus `generic_bindings` counts/sizes against the 69-unit LLVM 23.1.3
`encoding-audit.json`, simulates `fwd`/`bwd`/`keys` on 4 real secp256k1 `Y`s x 6 mined `X`s (`144/144`
exact EC leaf matches) plus an integrated zero-synthesis builder-to-reader sparse-memory round-trip
(`36/36` exact EC leaves), delivers those 144 records through `K1 = 4,096` hop-1 blocks and `h2s` into
`K2B = 16,384` hop-2 windows, exercises all 2,176 `ADR` trampolines and cap-clamp return, tests 1-record
`dlvh` (0/1/2/3-hit, candidate, `r2 = 0`, 15 segmented shapes including `frontier > end`), `bulk_h_receive`,
`fin`, `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`, `ybank_sweep`, `fwdq1`, reply handles, chain-disjoint
`pfilt`/`psel`/`ptick` (with 82-bit home-identity `ptick -> dlvq` queue preservation across homes `0`, `2^64`, `2^82-1`, and `A(P)` plus the checked 84-bit return-route formula, and opposite pass/fail order checks), 3-record same-key `HCHGI` first-match-only termination witness, 5,000
bit-extraction vectors, 200 `OFFS3_86`/`OFF3FF` vectors, 444 bank-builder rows across 222 bounded builds
with stack low-water checks (`table_check.py`), `archive_check.py`, `math_checks.py`, `numeric_check.py`,
and 28 negative controls.

## 6. Full-Horizon Archive, Cold Census, and Additional Credits

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(18/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^42`);
the maximum group has `72,275,946,552` chains, fitting 539 of 1,024 archive banks (`2^27` slots each).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`351,412` LLVM-assembled bytes + `262,144` analytic bytes
= `613,556 B <= 1,048,576 B`). The explicit `2^112` protocol allowance dominates `COLD_EXPLICIT_BOUND`
(including `N_T * 2^24` cold bookkeeping and `COLD_SCHEDULE`), with `RTBL_INIT` and `KSEL_BUILD = 1,044,480`
charged on top.

Additional inherited credits: `a4bddac1` (`soispoke`, rejected submission whose beta-window idea was
independently rederived), `4d4e224b` (`GoJackzi`), `7f03684c` (`hosein-ul`), `94ae0ccc` (`kaankolcu`),
`e831f89f` (`kaankolcu`), `eed62949`, and `5f726b85` (`aburan28`). Public status and earlier scores
do not serve as mathematical premises.

## 7. In-Package Source Storage and Full LLVM Audit

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent LLVM (`llvm-mc`, LLVM version 23.1.3) assemblies with
`-triple=aarch64 -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 26,173 insns; `secp_fe.s`: 3,683; `pointer_init.s`: 50;
`ystage.s + ytransport.s`: 1,330; `generic.s + route.s`: 53,842 including all 2,176 `ADR`s) plus all
64 generic role/PE bindings (185 insns each): 69/69 exit 0, exact byte match `351,412 B` per endpoint,
zero unassembled deltas. The default Python experiment verifies all 7 input kernel SHA-256 digests,
all 5 expanded template SHA-256 digests, and the 64 generic role/PE binding counts and byte totals
against `encoding-audit.json` without invoking LLVM inside the credential-free container.
