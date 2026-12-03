# Global `W = 115` Polarized 3-Table Squaring `SQ_TBL` + Direct Lock-Free `G -> H` Flat 64-Bit Three-Window Eisenstein Stored-Leaf Birthday Search on secp256k1 (122.897053444563165)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and fresh
algorithm coins, this cold classical algorithm recovers `x` with probability at
least `0.39` (`Q = O => x = 0`) at expected classical work at most
`2^122.897053444563165` reference units (`C = 1,000` scalar AArch64 instructions per
unit), exact rational `time_log2 = 24579410688912633/200000000000000` (`122.897053444563165`).
This is `0.016268865062614` bits (`16.27 mbit`) below `122.913322309625779`, the board's current
best (`4ba1c1a0`, `soispoke`, in review; `116.37 mbit` below `9eedf288`, `123.013427197172411`,
and `139.02 mbit` below `d3525e89`, `aburan28`, `123.036075999253819`). Every claim here rests
on the files of this package.

The gain over `4ba1c1a0` comes from adding global `W = 115` polarized 3-table squaring `SQ_TBL`
on top of the five mechanisms inherited from `4ba1c1a0`, all implemented in the shipped AArch64
kernels and priced in `certificate.py`:
0. **Global `W = 115` polarized 3-table squaring `SQ_TBL` (`leaf.s:144-193`, `route.s:tbld_sq01/tbld_sq2`, `fabric.md` Section 2.3):**
   replaces `4ba1c1a0`'s 54-instruction `SQ13` + 4-instruction `F5` (`58` insns/inc) inside
   `P1_3WIN` with a 48-instruction scalar macro `SQ_TBL` (`-10.00` insns/inc = `-60.00` insns/Y,
   `-480` insns per 8x-unrolled `bwd` iteration: `BWD_INC = 32051/48`, `16,052` insns over 24
   incidences vs `16,292` in `4ba1c1a0`). Splitting 256-bit `z = c + 2^26*a + 2^141*b` (`c < 2^26`,
   `a, b < 2^115`, `s = a + b < 2^116`) gives the exact polarization identity
   `z^2 == T_0[a] + T_1[b] + T_2[a+b] + 2*c*z + (car_tot + 2^20)*C0 - c^2 (mod p)`, where
   `K_0 = (2^52 - 2^167) mod p`, `K_1 = (2^282 - 2^167) mod p`, `K_2 = 2^167 mod p`,
   `BIAS = (2^20 * C0) mod p`, `T_0[x] = (K_0*x^2 - BIAS) mod p`, `T_1[x] = K_1*x^2 mod p`, and
   `T_2[s] = K_2*s^2 mod p`. Two global pool-independent read-only apertures back these tables:
   `SQ_T01` at `[0x8000_0000_0000_0000, 0x8200_0000_0000_0000)` (`2^64` banks x `128 PiB/bank`,
   `2^51` 64-B rows `(T_0[x], T_1[x])`, indexed by bank `x[63:0]` via `latch_sq01` and row `x[114:64]`,
   built by branchless 8x-unrolled 2nd-order finite-difference `tbld_sq01` at `33 + (153/4)*n` insns)
   and `SQ_T2` at `[0xa000_0000_0000_0000, 0xa400_0000_0000_0000)` (`2^64` banks x `256 PiB/bank`,
   `2^52` 64-B rows `(T_2[s], 0)`, indexed by bank `s[63:0]` via `latch_sq2` and row `s[115:64]`,
   built by `tbld_sq2` at `23 + (81/4)*n` insns). Baking `-BIAS` into `T_0[a]` ensures
   `delta = (car_tot + 2^20)*C0 - c^2` (computed via base-A64 `add #0x100000; mul; msub`) lies
   unconditionally in `(0, 2^60)` even on defective inputs. The three `madd` carry drops shift `z^2`
   by `{-2^128, -2^192, -2^256}` with elementary exact bound `SQ_MADD_BAD = 36*2^219/(r - 1) < 2^-31.83`
   (`gcd(2c, 2^64) | 2^27` => exact count `2^27` per limb), and the final `adc x2` carry drop shifts
   `z^2` by `-2^128` with `SQ_ADC_BAD < 2^-63.41`, matching `SQ13 + F5`'s exact shift set so Lemma V's
   `D_M = 3,732` and `DSY` are unchanged while tightening `D_WLT` from `2^-24.3489` to `2^-24.4754`
   (`success.md` Section 7.4). Total global `SQ_01 + SQ_2` build work is `2^121.2993` insns (`0.013%`
   of `E_run`) and memory is `2^122.5850 B` (`0.001%` of `PEAK_BYTES`).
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
   `fwd` and `bwd` are 8x-unrolled (`FWD_INC = 2585/48`, `BWD_INC = 32051/48` with `SQ_TBL`), keeping
   **`ROWSG` 100% checked** (`RW = 8`, `FIX_BATCH = 54*CH`, `D_M = 3,732`, exact `P1_3WIN` `c3 = 3`/`bc = 4`
   and `SQ_TBL` `SQ_MADD_BAD`/`SQ_ADC_BAD` giving `D_WLT <= 2^-24.4754`). Together with direct `G -> H`
   and `SQ_TBL`, full-horizon expected work drops to `38.9702` insns/leaf (`39.4121` in `4ba1c1a0`).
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
5. **32 per-`FAM` 64-bit table route latches `latch[0..31]` + `latch_sq01`/`latch_sq2` (`fabric.md` Section 2.3):**
   each sub-aperture `FAM in 0..31` owns its own 64-bit route latch (`256 B` per `G`), and `SQ_T01`/`SQ_T2`
   own two dedicated 64-bit latches (`16 B` per `G`, all counted in `FABRIC_BYTES`). Over 24 incidences,
   the apertures serve `256` route stores and `384` `LD64B` (`184`/`312` on `T_APERTURE` + `72`/`72` on
   `SQ_T01`/`SQ_T2`). With `SQ_TBL`, `fwd` is `1,310` (`FWD_INC = 2585/48`) and `bwd` drops `16,292 -> 16,052`
   (`BWD_INC = 32051/48`) over 24 incidences (`-10.00` insns/inc steady-state vs `4ba1c1a0`).

All work across every processor is charged: cold initialization, Phase-0 `X`-pair mining, table
construction across all `N_T` shared banks (including global `SQ_01` and `SQ_2`) and private tables,
explicit `N_T`-wide table-build completion barrier, coins, arithmetic, direct `CASP` emissions,
group-end `ovf_scan`, candidate verification, explicit scalar memory-fabric services (`MSG = 256`,
`GEN_MUL = 912,688`), serialized generic wave tokens, exception ceilings, barriers, phase control,
and output. Preprocessing is at most `2^117.4378` units (included in `E_run`), advice is zero, and
peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is
`735,291,016,745,729,471,460,930,116,869,161,478,597,152` bytes (`<= 2^139.077368 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132713386853626352742368709206199326492`,
  `p_gate = K_GATE / 2^128 <= 0.390009591312327`.
- Opened-run success lower bound: `lo_run >= 0.999975407496`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.221257` instructions (`<= 2^124.255472`
  units, `<= 38.9702` insns per full-horizon leaf).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.862838` instructions
  (`<= 2^122.897053444563165` units).

## 1. Lineage and Credits

This submission builds directly on **`4ba1c1a0`** (`soispoke`, `122.913322309625779`, direct lock-free
`G -> H` `CASP` + `H_LATCH_NORM`/`H_LATCH_INV` + 2-strip `HH_INLINE` + 16x `ovf_scan` + 32 per-`FAM`
latches + `P1_3WIN (103,102,51)` + `BT FAM=(30,31)` + checked `ROWSG` + 8x `fwd`/`bwd`), which built on
**`9eedf288`** (`soispoke`, `123.013427197172411`, `FAM`-in-address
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
5. **Shared read-only table banks (`T_APERTURE`, `SQ_T01`, `SQ_T2`) and per-`FAM` / `SQ` route latches (`fabric.md` Section 2.3, Section 3.4):**
   `[2^62, 2^63)` on `G` is partitioned by `FAM = a[61:57]` into 32 sub-apertures of 128 PiB with
   32 private 64-bit route latches `latch[0..31]` (`256 B/G`), and `[0x8000..., 0x8200...)` (`SQ_T01`)
   and `[0xa000..., 0xa400...)` (`SQ_T2`) hold dedicated latches `latch_sq01`, `latch_sq2` (`16 B/G`,
   all in `FABRIC_BYTES`). There are `N_T = 3,626,851,308,870,577,145,610,240` (`2^81.5850`) passive
   table banks (`N_T_LARGE` 128-PiB banks, `N_T_W0 = 6 * 2^78` 32-TiB `P1` W0 banks, `N_T_W1 = 6 * 2^78`
   16-TiB `P1` W1 banks, `N_T_SQ01 = 2^64` 128-PiB `SQ_01` banks, and `N_T_SQ2 = 2^64` 256-PiB `SQ_2`
   banks), all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted
   builders (`tbldk`/`tbld_p1`/`tbld_sq01`/`tbld_sq2`/`tbld`/`tbldf`) on `T`'s 64-KiB `builder_stack`
   followed by `DSB SY` and `T_BUILD_BARRIER`. As in `4ba1c1a0`/`9eedf288`/`d3525e89`, reads are priced
   as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond the
   instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; non-RAM decode aliases `POOLREG`,
`YVIEW`, `H_LATCH_NORM`, `H_LATCH_INV`, `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`, `H_OVF_BUF_APERTURE`,
`T_APERTURE`, `SQ_T01_APERTURE`, and `SQ_T2_APERTURE` are checked disjoint from every backed region by
`c_service_decode`). Each role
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
`P1` W1 16-TiB bank (`FAM in {3,6,9,12,15,18}`): `17,592,208,064,512 B` (`T_W1_BYTES`);
global `SQ_01` 128-PiB bank (`[0x8000..., 0x8200...)`): `144,115,188,097,875,968 B` (`T_SQ01_BYTES`);
global `SQ_2` 256-PiB bank (`[0xa000..., 0xa400...)`): `288,230,376,173,731,840 B` (`T_SQ2_BYTES`).
All 30 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ01_MEM_REGIONS`, `T_SQ2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^58`
archive banks `B`, `N_T_LARGE = 36,956,538,542,202,388,480`, `N_T_W0 = 6 * 2^78`, `N_T_W1 = 6 * 2^78`,
`N_T_SQ01 = 2^64`, `N_T_SQ2 = 2^64` (`N_T = 3,626,851,308,870,577,145,610,240`). Total peak memory is
`735,291,016,745,729,471,460,930,116,869,161,478,597,152` bytes (`<= 2^139.077368 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^139.0771 B`; total `T` memory is `2^126.3577 B`, `FABRIC_BYTES = 2^108.3387 B`).

## 3. Three-Window Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Three-Window Decompositions (`SQ_TBL`, `BT`, `P1`, `E`/`G`, `F`/`fwd`)

All five decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 144 real secp256k1 leaves:
0. **`SQ_TBL` (`kernels/leaf.s:144-193`, 48 instructions; runs once per incidence in `P1_3WIN`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` into `z = c + 2^26*a + 2^141*b` (`c = z[25:0] < 2^26`,
   `a = z[140:26] < 2^115`, `b = z[255:141] < 2^115`, `s = a + b < 2^116`):
   - `T_0[a]` and `T_1[b]` via two 64-B `LD64B` reads from `SQ_T01 [0x8000..., 0x8200...)` (bank =
     `a[63:0]` / `b[63:0]` via `latch_sq01`, row = `a[114:64]` / `b[114:64]`), keeping `T_0[a]` in
     `x16..x19` and `T_1[b]` in `x24..x27` and accumulating `T_0[a] + T_1[b]` before loading `T_2[s]`.
   - `T_2[s]` via one 64-B `LD64B` read from `SQ_T2 [0xa000..., 0xa400...)` (bank = `s[63:0]` via
     `latch_sq2`, row = `s[115:64]`).
   - Adds `2*c*z` (`mul`/`umulh` + 3 `madd`s) into `(x20, x6, x5, x2, x0)` (`x20 <= 2^27 + 2`), then
     folds `delta = (x20 + 2^20)*C0 - c^2` (`add x20, x20, #0x100000; mul x20, x20, x4; msub x20, x12, x12, x20`,
     unconditionally `0 < delta < 2^60`) into `(x2, x0)` via `adds/adc`.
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
  (checked `ROWSG`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.8902`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (4 Ys = 24 inc, 0 fixups; 8x unroll) | `1,310` | `1,310` (`FWD_INC = 2585/48`; `9eedf288`: `1,318`) | `0` |
| `bwd` (4 Ys = 24 inc, 0 fixups; 8x unroll, `SQ_TBL`, checked `ROWSG`) | `16,052` | `16,052` (`BWD_INC = 32051/48`; `4ba1c1a0`: `16,292`) | `0` |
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
| `tbld_sq01` / `tbld_sq2` 8x-unrolled 2nd-order finite-diff | `33 + (153/4) n`; `23 + (81/4) n` | `33 + (153/4) n`; `23 + (81/4) n` | `0` |
| `tbld` (`fwd`, 4v) / `tbldf` (`BT`, 1v) | `48 + 80 n`; `4 + 52 n` | `52 + 400 n`; `4 + 52 n` | `+4 + 320 n`; `0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `220,356 + 262,144 = 482,500 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+566,076 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `BT` W0, W1 (`FAM = 30, 31`) | global (1 copy) | `115, 115` (`R = 51`; W1 inv) | 64 | 128 PiB | `tbldf`: 52 | `2^65` |
| `BT` W2 (`BT2_26_PRIV`) | private `[0, 4 GiB)` | `26` (`2^13` x `2^13`) | 64 | 4 GiB | `tbldf`: 52 | private |
| `SQ_01` (`SQ_T01` `[0x8000..., 0x8200...)`) | global (1 copy) | `115` (`R = 51`, bank `x[63:0]`) | 64 | 128 PiB | `tbld_sq01`: `153/4` | `2^64` |
| `SQ_2` (`SQ_T2` `[0xa000..., 0xa400...)`) | global (1 copy) | `116` (`R = 52`, bank `s[63:0]`) | 64 | 256 PiB | `tbld_sq2`: `81/4` | `2^64` |
| `P1` W0 (6 x `X_j`) | per-pool (`2^14`) | `103` (`R = 39`, 2D rows) | 64 | 32 TiB | `tbld_p1`: `163/8` | `6 * 2^78` |
| `P1` W1 (6 x `X_j`) | per-pool (`2^14`) | `102` (`R = 38`, inv rows) | 64 | 16 TiB | `tbld_p1`: `163/8` | `6 * 2^78` |
| `P1` W2 (6 x `X_j`) | per-pool (`2^14`) | `51` (`R = 51`, 0-latch) | 64 | 128 PiB | `tbld_p1`: `163/8` | `6 * 2^14` |
| `E`, `G` | per-pool (`2^14`) | `86, 85, 85` (`R = 49`) | 256 | 128 PiB | `tbldk`: 745 | `2 * 2^52` |
| `F` W1, W2 | per-pool (`2^14`) | `89, 89` (`R = 49`; W0 priv) | 256 | 128 PiB | `tbldk`: 745 | `2^55` |
| `fwd` W1, W2 | per-pool (`2^14`) | `89, 89` (`R = 50`; W0 priv) | 128 | 128 PiB | `tbld` (4v): 80 (chg 400) | `2^54` |

Total endpoints: `N_T_LARGE = 36,956,538,542,202,388,480` (`2^65.0025`), `N_T_W0 = 6 * 2^78`,
`N_T_W1 = 6 * 2^78`, `N_T_SQ01 = 2^64`, `N_T_SQ2 = 2^64`, `N_T = 3,626,851,308,870,577,145,610,240`
(`2^81.5850`). All 30 `FAM` ids plus `SQ_01` and `SQ_2` map to pairwise-disjoint 88-bit role-`B`
indices (`< 2^88`, `fabric.md` Section 1).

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
| `SQ_01` | 48 | 48 |
| `SQ_2` | 24 | 24 |
| `E`, `G`, `F` (in `JK`) | 32 | 128 |
| `fwd` | 8 | 16 |
| all | 256 | 384 |

That is `16` aperture `LD64B` and `10.67` route stores per incidence (`1,024` aperture payload bytes/inc,
plus 2 private `BT2_26_PRIV` loads/inc). Over the full horizon the apertures serve at most
`2^130.3520` `LD64B`. Remainder tables `FWD_REM = (0, 323, 647, 969, 1293, 1615, 1939, 2261)` and
`BWD_REM = (0, 4009, 8015, 12021, 16027, 20033, 24039, 28045)` match the executed 1- through 9-`Y`
runs to the exact instruction. A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.025` bit per unit of `k`.

**Build and barrier.** `table_check.py` verifies `tbldk`, `tbld_p1`, `tbld_sq01`, `tbld_sq2` (including
exact wraparound `v + d == p` and `d + step2 == p`, edge-max inputs, and high bank `2^64 - 1`), `tbld`,
and `tbldf` inside bounded bank intervals on `T`'s 64-KiB `builder_stack`. `bank_checks.py` runs an
integrated zero-synthesis builder-to-reader sparse-memory round-trip (`1 Y x 6 X = 36` leaves) with a
strict `P1` W2 zero-latch assertion: every shared aperture row (including `SQ_01` and `SQ_2`) and
private row accessed by `fwd`/`bwd`/`keys` is populated solely by executing
`tbldk`/`tbld_p1`/`tbld_sq01`/`tbld_sq2`/`tbld`/`tbldf` with explicit write-provenance checks, all
`36/36` EC labels match, and negative controls confirm immediate `KeyError` on omitted zero stores,
stripped-`FAM` seed pointers, missing `BT`/`SQ_01` banks, and missing private words. Rows 8 and 9 charge
all builds (`2^124.8407` total, including `P1` at `2^124.5187`, global `SQ_01 + SQ_2` at `2^121.2993`,
global `BT` at `2^121.7005`, `BT2_PRIV_BUILD` at `2^89.8074`, `NODES * XTBLD_PRIV` at `2^113.1612`,
`N_T * T_NODE` at `2^106.0935`, and `T_BUILD_BARRIER = 2^93.5009`).

## 4. Complete 27-Row Expected Work Accounting

All 27 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(18/32))`, `Q1GD = 29,952,000,000,000`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, six `RESOLVE_RESERVE = 2^21`, six `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 39,898,251,413,368,610,612,923,005`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`), `ksel` derivation (`KSEL_BUILD = 1,044,480`) | `114.4263` | `0.0001%` |
| 2 | Initial `R_g` (`GEN_MUL = 912,688`) | `77.7998` | `0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `112.4577` | `0.0000%` |
| 4 | Phase-0 `X`-pair mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `GENERIC_WAVE_MINE`, `PF_CAND = 287`, `PSEL_POOL = 295,168`) | `123.0657` | `0.0438%` |
| 5 | Phase 1-3 coin scalars | `100.3527` | `0.0000%` |
| 6 | Selected `X` setup (`MX = 6`) | `77.5850` | `0.0000%` |
| 7 | `EB` entry `X` & headers (`576`-B `EB`, `ENTRY_X = 38`) | `87.8329` | `0.0000%` |
| 8 | Table construction: private `F`/`fwd` W0, shared `E`/`G`/`F`/`P1`/`fwd`/`SQ_01`/`SQ_2`, `N_T * T_NODE`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `124.6675` | `0.1330%` |
| 9 | Global `BT` W0/W1 banks + private `BT2_26_PRIV` (`T_BUILD_BT`) | `121.7005` | `0.0170%` |
| 10 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `0.0000%` |
| 11 | Single startup home zeroing: `HH_INLINE` (`512 TiB`) + `HH_OVF` (`16 TiB`) = `528 TiB/H` (`DC ZVA`) | `127.0473` | `0.6925%` |
| 12 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `0.0000%` |
| 13 | Leaf generation + Y staging/transport + batch msg extra (`FWD_INC=2585/48`, `BWD_INC=32051/48`, `KEY_INC=797/6`) | `134.1292` | `93.8164%` |
| 14 | Fixup extra work (100% checked `ROWSG`, `RW = 8`) | `107.5248` | `0.0000%` |
| 15 | Key canonicalization branch paths (`PJ_MEAN = 83/108 + ...`) | `126.6569` | `0.5283%` |
| 16 | Direct `CASP` leaf emissions (`EMIT = 6` insns/leaf, `EMIT_INC = 36`; zero relay work) | `129.6217` | `4.1246%` |
| 17 | Direct-home 16x `ovf_scan` + `hh_cold` overflows (`17.125`/rec) + `OVF_CHAIN_VISITS * 8` (slice-isolated `PHIN_OVF`) + `WGG_FIX` | `126.8913` | `0.6215%` |
| 18 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` | `85.0446` | `0.0000%` |
| 19 | `ovf_chain` `p[63:19]` checks (`OVF_VER = 3`) + `ovf_inl_hit` `p[63]`-mismatch checks (`2*ELIST*9`) | `120.5247` | `0.0075%` |
| 20 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1)`) | `92.6309` | `0.0000%` |
| 21 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`, 8-sibling + `2*OVF_INL_HIT`, `D_M = 3,732`, `D_WLT <= 2^-24.4754`) | `121.3050` | `0.0129%` |
| 22 | Candidate resolution (`RESOLVE`: six pool `X`s, six `2^21` reserves) | `113.8421` | `0.0001%` |
| 23 | Phase-4 generator requests (`REQ_SERVE`, direct `H <-> G`) | `110.3007` | `0.0000%` |
| 24 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`) | `112.4972` | `0.0000%` |
| 25 | Global barriers (`MSG = 256`, `N_HOME = 2^88`) | `118.6732` | `0.0021%` |
| 26 | Phase control | `112.1257` | `0.0000%` |
| 27 | Final discrete-log output | `20.0000` | `0.0000%` |
| **Sum** | **`E_run`** | **`134.221257`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.862838`** | **`time_log2 <= 122.897053444563165`** |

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
- Lemma V (`success.md` Section 7.4): all 11 unchecked drop sites (`7` in `WLT`, including exact
  `P1_3WIN` `c3: w = 3`, `bc: w = 4`, plus `SQ_TBL`'s 3 `madd` lines `SQ_MADD_BAD < 2^-31.83` and
  final `adc x2` wrap `SQ_ADC_BAD < 2^-63.41`; `ROWSG` is 100% checked), giving
  **`D_WLT <= 2^-24.4754`** and **`D_M = 3,732`**,
- Cap and defect tails at `Q1GD = 29,952,000,000,000` (`NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `G = 45,000`):
  `d_f <= 2^-50.8902`, `d_p2 <= 2^-23.8899`, `d_cl <= 2^-30.9419`, `d_rq <= 2^-22.4275`,
  `d_rl = 0`, `glob <= 2^-19.4184`, giving `lo_run >= 0.999975407496` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md` (`D_SITES`,
`E_FIX`, `D_YGEN`, 256-chain `yround` slack, `D_BATCH`, `d_f`, Lattice Lemma, Lemma R, `NWIN`,
2-strip `KB_C132`, coarse 132-bit `c9_kb_132`, Lemma K, exact `keys` CFG `1237/9`, and
`OVF_CHAIN_VISITS` with `PHIN_OVF` and mixed-defect siblings), `selected-x.md` (denominator-cleared
selected-`X` fiber bound `<= 30`), `fabric.md`, and `callbacks.md`. Running `run.py` verifies
`certificate.py`, expands and checks all 7 kernel files and all 69 LLVM 23.1.3 audit units
(`encoding-audit.json`), simulates `card44_init_n`/`fwd`/`bwd`/`keys` on 4 real secp256k1 `Y`s x 6
mined `X`s (`144/144` exact EC leaf matches), checks `SQ_TBL` carry drops across all 4 sites (`c1..c4`),
runs the integrated zero-synthesis builder-to-reader round-trip (`36/36` exact EC leaves, including
`tbld_sq01`/`tbld_sq2` and strict W2 zero-latch assertion), tests 16x-unrolled `ovf_scan`,
`xemit_ovf -> ovf_scan_p0 -> hh_ovf_clr -> yhome_reset`, direct `reqh`/`reqh0 -> dlvq -> sendh_from_req`/`sendh`,
interleaved 2-sender `generic.s` `SWP` `INBOX_LOCK` + `LDAXR`/`WFE` monitor-granule wakeup verification,
`yworker_once` Phase-0/fin, `pfilt`/`psel`/AAPCS64-safe `ptick`, `fwd` on `n = 0..9` and `bwd` on `n = 1..9`,
all 6 adversarial boundary tests, `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`, `ybank_sweep`, 5,000
bit-extraction vectors (including `SQ_TBL`), 200 `OFFS3_86`/`OFF3FF` vectors, `table_check.py`,
`archive_check.py`, `math_checks.py`, `numeric_check.py`, and 37 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(18/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^41`);
the maximum group has `72,275,946,552` chains, fitting 539 of 1,024 archive banks (`2^27` slots each).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`220,356` LLVM-assembled bytes + `262,144` analytic bytes
= `482,500 B <= 1,048,576 B`). The explicit `2^114` cold protocol allowance dominates
`COLD_EXPLICIT_BOUND` (covering all `2^88` homes, `N_T` table banks, `NODES` generators, and
`COLD_SCHEDULE`), with `KSEL_BUILD = 1,044,480` charged on top.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies with
`-triple=aarch64 -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 43,083 insns including 213 `CASP`, 96 `UBFIZ`, and 48 `MSUB`;
`secp_fe.s`: 3,683; `pointer_init.s`: 51; `ystage.s + ytransport.s`: 1,288; `generic.s + route.s`:
3,999 including `tbld_sq01`, `tbld_sq2`, 1 `UBFIZ`, and 4 `LDAXR`) plus all 64 generic role/PE bindings
(199 insns = 796 B each): 69/69 exit 0, exact byte match `220,356 B` per endpoint, zero unassembled
deltas. The default Python experiment verifies all 7 input kernel SHA-256 digests, all 5 expanded
template SHA-256 digests, and all 64 materialized generic role/PE binding SHA-256 digests and counts
against `encoding-audit.json` without invoking LLVM inside the credential-free container.
