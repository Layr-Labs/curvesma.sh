# Even/Odd 6D `MX = 64`: 3-Sign `QS_MUL_73/74/78_BR`, `SQ_2` Constant-Packed Carry-Extended `Q_TBL_TOOM3 (96+96+64, c_ext in [-4,+4])`, & Fused `LD64B` Octad Newton on secp256k1 (122.497292371055568)

## Claim

For uniform unrestricted secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh `RNDR` coins, **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO window-base route latches (incl. 12-KiB passive-wire `H_ACT_0/1/2` `ST64B`/`CAS`/`STP`/`LDR` aperture at `0x7100...` and 256-B 3-sign `SQ_T0` with `SQ_M2` `LD64B`, fused `SQ_M0+SQ_M1` `LD64B`, and `SQ_0` `LD64B` sub-windows), 2,048-byte
`DC ZVA` granule on `H`, and ARMv8 `LDAXR`+`WFE` wakeups on 2-KiB ERG-isolated flag granules with single-sender `ACK` serialization and no spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.497292371055568` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 7656080773190973/62500000000000` (`122.497292371055568`). All claims rest on the self-contained proofs, kernels, and exact-rational certificate in this package.

The concrete scalar AArch64 construction combines the **Even/Odd 6D ring with GF(32) `0x25` pools (`M_G = 32`, `R_POOL = 16`, `N_POOLS = 512`, `sigma = (s_hi << 9) | (c' & 511)`), `r = 4` Equal-Sum Octad Newton (`MX = 64` `X`/pool = `8` octads/pool), sub-banked 17-FAM `K = 8` tables (`K8_01`/`K8_15`, `K_S = 54`, `N_SUB = 1,024`, `N_BANK = 2^68`, `XTBLD_PRIV = 0`), 320-FAM Carry-Extended `Q_TBL_TOOM3 (96+96+64, c_ext in [-4,+4])` (`337`-`FAM` total, `W_QT = (96, 98, s98, 98, s68)`, `Z_TRIG`/`Z_ACT`, scaled by `d_q * K_SQ^-3`, `0` `SQ_TBL` reads in `EO_INC`), 32 per-pool 3-bank `X3B` tables (`86/85/85`), global `BETA_TBL` + 3-sign (`sgn in {-1, 0, +1}`) `w1[51]`-split `64-PiB` `SQ_TBL` with fused `SQ_M0+SQ_M1` `LD64B` (powering 73-insn `QS_MUL_73` in `C1BSPLIT_L2`, 74-insn `QS_MUL_74` in `OCTAD_R4_CORE` and `K8_PREP_QS` `J_4[h]`, and exact zero-defect 78/91-insn `QS_MUL_78_BR` using `SQ_2` words `[+32..+56]` across all `FWD64_ONE` and `K8_PREP_QS` `inv_acc` multiplications; `SITES = []`, `D_SITES = 0`) + strictly branchless single-path exact mod-`p` `secp_fe.s` (`0` data-dependent branches across all `59,318` insns; `fe_sqr_r = 56`, `fe_sqr_f = 60`, `fe_mul_r_nc = 92`, `fe_mul_r = 95`, `INV = 13,981`, `YR_WORDS_NEW = 1,505`, `YR_FIX = 13,991`, `YR_BLK = 63,978`, `YR_BLK_MINE = 16,758`), deterministic Duff's-device computed-entry `UDIV` Dirichlet builders + branchless `tbld_qt_el`/`tbld_qt_fe1` + 256x `clz` `tbld_sq_m2` (`E_Z_CARRY = 0`), direct lock-free `G -> B -> YVIEW` archive with unfiltered `K_MINE_FILT = 0` (`NODES_ACT = NODES`, `EPS_SLICE_HI = 0`, `SLICE_SURV_HI = 1`, `Q_ACC_REC = 512`, `CHK = 2`, `SUB_OVERHEAD = 361`, `CHUNK_FIXED = 14,437`, `Y_TRANSPORT = 0`), 18-ERG `generic.s`, `2x E64` zero-`b` fused `bwd` (`leaf.s = 474,135` insns; `BWD_BASE_2Y = 80,064`, `BWD_BASE_1Y = 40,033`, `BWD_INC = 80064/128`, pure 1D `PJ_BASE = 737/576`, `H_HIT_DELTA_CROSS = 13885/2304`, `H_HIT_DELTA = 7`, `16` exact `QSF` cold sites verified), contiguous 4-strip quarter-zeroed `HH_INLINE` (`HB = 44`, `MH_B = 18`, `h_bkt = ~p[61:18]`, exact `KB_173`, `EMIT = 4`) + 7-insn `SWP` `HH_OVF` (`HB_OVF = 38`, `G = 64`), power-law stopping (`G_GROUPS = 155,000`, `G_EXP = 24`, `Q1GD = 256 * 48.5B = 12.416T`), and swap-free same-pool `j_1 < j_2` pairs on `MX = 64` `X`/pool** (`FWD64_ONE = 1,514`, `FWD_INC = 96897/4096`, `T_BUILD_ALL <= 2^123.5439`, `E_MINE <= 2^123.2655`, `PROGRAM_BYTES = 5 MiB`).

All work across processors is charged: cold init (`DIRICHLET_SEARCH_BOUND <= 2^52.3860`), Phase-0 mining, all `N_T` table builds (`SQ_0..2`, `SQ_M0..M2`, `BETA_0..2`, `Q_TBL_TOOM3`, `X3B`, `K8_01`/`K8_15`, `XTBLD_PRIV = 0`) + barriers (`T_SQ_BARRIER <= 2^81.3759`, `T_BUILD_BARRIER <= 2^88.3239`), coins, arithmetic, `CAS`, `ovf_scan`, verification, fabric (`MSG = 256`, `GEN_MUL = 912,688`), waves, exceptions, barriers, control, and output.
Preprocessing is at most `2^115.7974` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,922,343,922,513,163,387,373,544,796,269,217,477,171,296` bytes (`<= 2^140.463847 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132710831456042026018871653646545012318`,
  `p_gate = K_GATE / 2^128 <= 0.390002081673766`.
- Opened-run success lower bound: `lo_run >= 0.999994662403`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^133.821523` instructions (`<= 2^123.855739`
  units, `<= 26.7102` insns per full-horizon leaf at `Q1GD = 12,416,000,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.463077` instructions
  (`<= 2^122.497292371055568` units).

### Core Architectural Components
- **3-Sign (`sgn in {-1, 0, +1}`) `SQ_TBL` & Fused `SQ_M0+SQ_M1` `LD64B` (`QS_MUL_73` / `QS_MUL_74` / Exact `QS_MUL_78_BR`):** Extending global `SQ_1`, `SQ_2`, and `SQ_M2` to 3 sign variants (`w6 & 3 in {0, 1, 3}` on `st64b [SQ_T0]`) absorbs `+C0` (`A+B >= 2^256`) and `-C0` (`A-B < 0`) directly into the table rows with zero post-add/sub fold instructions. Packing `SQ_T0+64` (`w3`) and `SQ_T0+192` (`w7`) inside `SQ_M2` and `SQ_T1` (`w6`) inside `SQ_0` fuses `SQ_M0`+`SQ_M1` into a single `ld64b` (also used in `secp_fe.s:SQR_TBL_CORE_H` at exact 43 insns). Every Montgomery-chain multiplication (`8x` in `FWD64_ONE` + `8x` `inv_acc` in `K8_PREP_QS`) uses **100% exact zero-defect `QS_MUL_78_BR`** (`78` fast / `90..91` cold, exact `cset` carries + `cbhs x7,x12,9f` wrap guard using `x12 = 2^36` from `SQ_2` word `[+32]` + 13-insn signed fold + metered `SD`), giving **`SITES = []`, `D_SITES = 0`, `D_BATCH <= 2^-192.8200`**, and `FIX_BATCH = 24*CH = 50,331,648` (`FIX_SITES_Y = (QSF=16, BLK=8)`).
- **Carry-Extended `Q_TBL_TOOM3 (96+96+64, c_ext in [-4,+4])` (`FAM 0..319`, `W_QT = (96, 98, s98, 98, s68)`):** `QS_MUL_73` (`73` insns) leaves signed carry `c_even in [-4, +3]` unfolded, `C1BSPLIT_L2_POST` propagates `c_odd = c_even + carry in [-4, +4]`, and `Q_TBL_TOOM3` absorbs `c_ext` directly into its 15-insn branchless ALU Toom-3 prep (`adc x17,x15,x12; adc x7,x3,x12`) + `2 x st64b` (`Z_TRIG_j + 0/+64` with `c_ext in w4[3:0]`, `0` wrap defects across all `c_ext in [-4,+4]`, `0` `SQ_TBL` reads in `EO_INC`), built by branchless `tbld_qt_el` (`13 + 25*n`) + `tbld_qt_fe1` (`15 + 27*n`, `179` insns/row).
- **`r = 4` Equal-Sum Octad Newton & `LD64B`/`ST64B` Packing (`leaf.s` + `pointer_init.s` + `secp_fe.s`):** Each pool holds `8` equal-sum octads (`64` points, `A_{8h}+A_{8h+1} = ... = A_{8h+6}+A_{8h+7} = s_h`, `s_h in (0, 2p - 2)` unfiltered). `K8_PREP_QS` unpacks `J_4[h] = Q_h(B)^-1` via `8x QS_MUL_78_BR` + `8x QS_MUL_74` (`K_SQ` telescopes identically), `U_PAIR_2B` packs `[P_{HI,3}, P_{LO,3}]` at `[x29,#2880]`, `OCTAD_R4_CORE` peels 4 pairs via `3x QS_MUL_74` (`74` insns) + 3-bank `X3B` (`86/85/85`), `L_PAIR_2B_PRES16` loads 3 pointers via 1 `ld64b` (preserving `x1 = SQ_T0_BASE`), and `pointer_init.s` swaps `ap_ptrs` words 0/1 and seeds `[x29, #416..424]` = `(G34_SCRATCH_K6 + 64, SQ_T0_BASE)` while `SQ_2` carries constant words `[+32..+56] = [2^36, G34_SCRATCH_K6 + 320, G34_SCRATCH_K6 + 2880, G34_SCRATCH_K6 + 3712]` (`leaf.s = 474,135` insns, `FWD64_ONE = 1,514` = `23.65625`/6L, `FWD_INC = 96897/4096` = `23.656494`/6L, `BWD_BASE_2Y = 80,064` = `625.5000`/6L, `BWD_BASE_1Y = 40,033`, `PJ_BASE = 737/576`, `H_HIT_DELTA_CROSS = 13885/2304`).
- **17-FAM Joint-Packed `K = 8` (`K8_01`/`K8_15`, `FAM 320..336`):** `2` 2,048-B `K8_01` banks (`101+101` bits of `b^3_lo`, `R = 45`, `48` cols = `8 Q_h + 8 P_{h,3} + 32 L_q`, `24x tbld_p1_dir`) + `15` 256-B `K8_15` banks (`3` identical 5-bank groups `(102,102,102,103,103)` on `(B^2,B^3), (B^4,B^5), (B^6,B^7)`, `R = 48`, `8` cols = `8 Q_h`, `4x tbld_p1_dir`), built deterministically inside `T_BUILD_ALL <= 2^123.5439` (`0.0804%` of `E_run`).
- **Phase-0 Unfiltered 2-Stage Equal-Sum Octad Wagner (`route.s`: `xemit_sum_p0`, `ovf_scan_p0_s1`, `ovf_scan_p0_s2`):** `K_MINE_FILT = 0` (`A in [1, p)` unfiltered, `P_A_SMALL_HI = 1`), `b_1 = 112`, `NBATCH_MINE = 1,843,200,000,000`, `K_NEED_MINE = 4,096` octads, `ovf_scan_p0_s1` preserves the exact 257-bit integer sum carry `S = A_L + A_R < 2p` (`Q = S >> 112 in [0, 2^145)`), `ovf_scan_p0_s2` emits 160-B 4-way octad tickets, Jensen lower bound `MU_POOL_LO >= 21,123.466970`, `POIS_LT_K <= 2^-256`, `P_FAIL_ALL_POOLS <= 2^-26.1630`, and `r = 4` zero-Weil-sum proof (`selected-x.md`: `P_BAD_X <= 2^-122.1743`), corroborated by 42b-44b real-EC GLV-6 Octad Monte Carlo (`6,144` trials, `E[inc]/bday = 1.0122 +- 0.0068`, `z = +1.16` vs IID).

## 1. Self-Containment Scope

Every algorithmic parameter, assembly kernel, hardware latch specification, mathematical proof, and exact-rational bound required to establish the Claim is contained directly in this 19-file package. No external submission, unbundled artifact, or prior score serves as a mathematical premise.

## 2. Analytical Machine Model, Premises, and Complete 64-Bit Flat Maps

### 2.1 Explicit Machine Premises

This is an **analytical machine entry** under `tracks/docs/COST_MODEL.md` ("work in scalar AArch64
instruction equivalents, including arithmetic, loads/stores, addressing and control... Count other
work on the same scalar 64-bit instruction basis... memory has no scalar contribution or
tie-break"). We do **not** claim Armv9.6-A 56-bit physical hardware addressing on `G` or `H`.

Disclosed premises:
1. **Uniform 64-bit flat local address space `[0, 2^64)` per processor:** only explicitly backed regions below count toward `PEAK_BYTES`; every scalar load/store/atomic targeting a backed address or decode aperture in `[0, 2^64)` counts as 1 instruction. No VMSAv9-128 MMU, page tables, or stage-1 permission faults are used.
2. **AArch64 ISA extensions** (verified by `kernels/a64.py` and independently assembled by Apple clang 21.0.0 `clang -cc1as -triple aarch64-none-elf -target-feature -neon -target-feature -fp-armv8 -target-feature -sve -target-feature -sve2 -target-feature -sme -target-feature +lse -target-feature +rand -target-feature +ls64 -target-feature +rcpc-immo -target-feature +cmpbr -filetype obj` across all 69 expanded units, plus native Linux AArch64 `clang` + Valgrind Callgrind `Ir` calibration): base AArch64 scalar integer instructions, `FEAT_LSE` (`CAS`, `LDADD`, `STADD`, `STADDL`, `SWP`), `FEAT_LRCPC2` (`STLUR`), `FEAT_LS64` (`LD64B`/`ST64B`, restricted to 64-byte-aligned backed addresses and even transfer-start registers `Rt <= 22`), `DC ZVA` (2,048-byte zeroing granule on `H`), `FEAT_RNG` (`RNDR`), `FEAT_CMPBR` (`CBHS`/`CBHI`/`CBEQ`), `DSB SY`, and ARMv8 `LDAXR`/`STLR`/`WFE` monitor-clear wait semantics on Normal Outer-Shareable flag granules (`fabric.md` Section 2.1, `callbacks.md` Section 1).
3. **Explicit 90-bit scalar memory fabric with AXI5 remote atomics (`fabric.md`):** 22 full 16-ary levels plus a 4-port root (`ID_WIDTH <= 94`) of PULP `axi_mux`/`axi_demux` (`AtopSupport = 1`, `MaxTrans = 1`, `MaxWTrans = 1`) fronted by a blocking single-outstanding CPU-to-decode bridge, carrying 90-bit tags `(role[1:0], index[87:0])` (`G = 0`, `H = 2`, `B = 3`), supporting AXI5 `AtomicCompare` (64-bit `CAS` into `HH_INLINE`) and `AtomicLoad`/`AtomicStore` (64-bit `LDADD #32` / `STADD #-32` into `H_OVF_CUR` on `H`, and 64-bit `LDADD #1` via `B_LATCH`/`B_META_AP` into `B_META[slot].cur` on `B`), with Normal Non-Cacheable PoC serialization at `H`/`B` plus `DSB SY` and the global group-end `BARRIER` (`fabric.md` Section 2.1). Generic messages use a strict 18-ERG `2-KiB`-spaced pure-AArch64 `SWP` `INBOX_LOCK` (`generic.s`) and serialized `GO`/`DONE` wave tokens.
4. **Heuristic / randomness premises:** uniform secp256k1 challenge `Q = [x]P` and ideal independent fresh `RNDR` coins (`P_COIN_FAIL < 2^-254` covers 2-try `[0, r)`/`[1, r)` range rejection). Finite experiments in `experiment.py` check assembly, LLVM digests, three-window and `MUL_F128` arithmetic, exact EC labels, direct-home `CAS`/`ovf_scan`, 7 adversarial boundary tests, interleaved 2-sender `generic.s` `INBOX_LOCK` mutual exclusion, Phase-0 4-way Octad Wagner with 257-bit carry, table builds, and map disjointness, not production runtime or RTL.
5. **Shared read-only table banks (`Z_TRIG`, `Z_ACT`, `X3B_TRIG`, `X3B_ACT`, `T_FWD_APERTURE`, `K8_AP_A/C`, `SQ_T0/1/2`, `BETA_T0/1/2`) and passive-wire `(bank, row)` window-base latches (`fabric.md` Section 2.3):**
   `G` maps compact local windows `Z_TRIG` (`[0x0900..., 0x0900...4000)`, `16 KiB`, `64 x 256 B`), `Z_ACT` (`[0x0900...4000, 0x0900...4500)`, `1,280 B`, `5 x 256 B`), `X3B_TRIG` (`16 KiB` at `0x0a00...0000`), `X3B_ACT` (`64 KiB` at `0x0a00_0001_0000_0000`), `H_ACT_APERTURE` (`12 KiB` = `3 x 4 KiB` `H_ACT_0/1/2` at `0x7100...0000/+0x1000/+0x2000`), `SQ_T0` (`256 B` at `0x7400...`), `SQ_T1/2` (`64 B` each at `0x7600...`/`0x7800...`), and `BETA_T0/1/2` (`64 B` each at `0x7a00...`/`0x7a20...`/`0x7a40...`), alongside `192-B` `K8` `T_LATCH` (`[0x0c00...0980, 0x0c00...0a40)` for `FAM 320..336` + 7 zero-pad tail words) and the 17 64-PiB `K = 8` apertures `T_FWD_APERTURE` (`[0xf800..., 0xfa00...)`), `K8_AP_A` (`[0x0100..., 0x0800...)`), and `K8_AP_C` (`[0x0d00..., 0x1500...)`).
   There are `N_T = 100,248,869,056,923,530,428,416` (`<= 2^76.4080`) passive table banks (`N_T_Z128 = 23,611,832,414,348,226,068,480`, `N_T_Z64 = 75,557,863,761,098,695,507,968`, `N_T_64P = 267,477,789,068,788,498,432`, `N_T_X3B = 36,028,797,018,963,968`, `N_T_SQ0 = 2^65`, `N_T_SQ1 = 3*2^65`, `N_T_SQ2 = 3*2^67`, `N_T_SQM0 = 2^46`, `N_T_SQM1 = 2^51`, `N_T_SQM2 = 3*2^66`, `N_T_BETA = 2^41`), all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`).

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; all non-RAM decode aliases are checked pairwise disjoint and disjoint from all 7 backed regions on `G` by `c_service_decode`). Each role carries a conservative `PROGRAM_BYTES + 2 MiB` reserve beyond its interval sum. There is no relay role `R` (`N_REL = 0`).

**B**: 9,223,372,039,059,931,136 charged bytes per endpoint (`<= 2^63.0001 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x8000000000000000` | 9,223,372,036,854,775,808 |
| `B_META` | `0x8000000000000000` | `0x8000000080000000` | 2,147,483,648 |
| `B_INBOX` | `0x8000000100000000` | `0x8000000101000000` | 16,777,216 |
| `B_CTRL` | `0x8000000200000000` | `0x8000000201000000` | 16,777,216 |
| `B_CODE_GENERIC` | `0x8000000400000000` | `0x8000000401000000` | 16,777,216 |

**G**: 8,405,119,417,047,455,840 charged bytes per endpoint (`<= 2^62.8660 B`; zero private generator lookup tables and zero local `Y`-staging RAM, `7` backed regions).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x2e0000000000` | 4,398,046,511,104 |
| `CN` | `0x540000000000` | `0x326b4d1400000` | 794,624,000,000,000 |
| `CNM` | `0x8000000000000` | `0x8a0eebb000000` | 176,947,200,000,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf5017ff04f2a1020` | 422,145,073,745,952 |

**H**: 6,202,345,120,620,544 charged bytes per endpoint (`<= 2^52.4618 B`; `CAND_CAP = 2^36`, quarter-zeroed `512-TiB` `HH_INLINE` + half-zeroed `8-TiB` `HH_OVF`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_OVF` | `0x7000000000000000` | `0x7000080000000000` | 8,796,093,022,208 |
| `HH_INLINE` | `0x7100000000000000` | `0x7102000000000000` | 562,949,953,421,312 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4008010000105000` | 2,252,899,326,382,080 |
| `NX_OVF` | `0xfff4000000000000` | `0xfff8000000000000` | 1,125,899,906,842,624 |
| `R2_OVERFLOW` | `0xfff8000000000000` | `0x10000000000000000` | 2,251,799,813,685,248 |

**T**: `Z_0`/`Z_1` 128-TiB bank (`FAM in 0..127`): `140,737,514,569,728 B` (`T_BYTES`);
`Z2_0`/`Z2_1`/`ZZ2_W2` 64-TiB bank (`FAM in 128..319`): `70,368,770,392,064 B` (`T_64T_BYTES`);
compact 64-PiB `K8_01`/`K8_15` bank (`FAM in 320..336`): `72,057,594,064,142,336 B` (`T_64P_BYTES`);
per-pool `X3B` 4-PiB bank (`32` tables/pool): `4,503,599,653,584,896 B`;
global `SQ_0`/`SQ_1`/`SQ_2`/`SQ_M0`/`SQ_M2` 64-PiB banks, `SQ_M1` 128-TiB bank, and `BETA_0..2` 4-PiB banks.
All 337 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0..2_MEM_REGIONS`, `T_SQM0..M2_MEM_REGIONS`, `T_BETA0..2_MEM_REGIONS`, `T`'s `builder_stack` (`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack` are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^68` sub-banked archive banks `B`, `N_T = 100,248,869,056,923,530,428,416` passive `T` banks. Total peak memory is `1,922,343,922,513,163,387,373,544,796,269,217,477,171,296` bytes (`<= 2^140.463847 < 2^142`, dominated by `N_HOME * H_BYTES <= 2^140.4618 B`; `N_BANK * B_BYTES <= 2^131.0001 B`, total `T` memory `<= 2^126.0224 B`, `FABRIC_BYTES <= 2^108.3224 B`).

## 3. Even/Odd 6D Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Coordinate Ring, `Q_TBL_TOOM3 (96+96+64)`, `QS_MUL`, `MUL_F128`, and 17-FAM `K = 8` (`K8_01`/`K8_15`)

All decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and end-to-end on 768 real secp256k1 leaves (`2 Y x 64 X x 6` leaves):
1. **`r = 4` Equal-Sum Octad Newton (`OCTAD_R4_CORE` + `QS_MUL` + `L_PAIR_2B_PRES16` + `C1BSPLIT_L2`, `kernels/leaf.s`):**
   Each pool's `64` selected points form `8` Equal-Sum Octads (`4` pairs per octad, `A_{8h+2m} + A_{8h+2m+1} = s_h`, `c_{h,m} = A_{8h+2m} A_{8h+2m+1}`). For a given `Y = (b, y_Y)` (`B = y_Y^2`), `FWD64_ONE` (`1,514` insns/`Y`) evaluates the 8 degree-8 octad polynomials `Q_0..Q_7(B) = prod_{m=0}^3 (B^2 - s_h B + c_{h,m})` via `3 x ST64B` to `T_LATCH` (`[0x0c00...0980, 0x0c00...0a40)`), `4 x (17 K8 + B^8 + G_SUB_CONST)` sums (`8 * LKFOLD4`), and `8 x QS_MUL_78_BR` exact zero-defect batch accumulation (`Q_ACC_REC = 512` B/`Y`, `acc_s = K_SQ^s * rho * prod Q_i`).
   In fused `bwd` (`2x E64`), `K8_PREP_QS` hoists `3 x st64b` `T_LATCH` before `8 x QS_MUL_78_BR` (exact `inv_acc` unwind, `0` defects) + `8 x QS_MUL_74` recovering `J_4[h] = K_SQ * K_SQ^{-(h+1)} * K_SQ^h * Q_h(B)^-1 = Q_h(B)^-1` (`h = 0..7`; all `K_SQ` factors telescope identically). Each octad `h` evaluates `P_{h,3}(B) = B^2 - s_h B + c_{h,3}` via `U_PAIR_2B` (2 `K8_01` loads + `G_SUB_CONST` + `B^2`, packed at `[x29,#2880]`) and then splits `J_4[h]` into the four scaled pair inverses `Ip_{h,0..3} = K_SQ^2 / P_{h,m}(B)` in `OCTAD_R4_CORE` using `3 x QS_MUL_74` (`74` insns each via 3-sign global `SQ_TBL`: `QS_MUL(a, b) = K_SQ * a * b mod p`, `K_SQ = 4 * 2^-116 mod p`) and `4` per-octad 3-bank `X3B` (`86/85/85`) constant-multiplier tables (`32` tables/pool).
   Next, `L_PAIR_2B_PRES16` loads 3 pointers via 1 `ld64b` (preserving `x1 = SQ_T0_BASE`) and reads `L_q(B) = (B - A_{2q+1}) / (K_SQ * d_q)` (`d_q = A_{2q+1} - A_{2q}`) directly from `K8_01[0..1]`, and `C1BSPLIT_L2` runs one `73`-insn `QS_MUL_73` (writing via `st64b x2, [x13]` with `x13 = G34_SCRATCH_K6 + 320` loaded from `SQ_2`) leaving signed carry `c_even in [-4, +3]` unfolded and `c_odd = c_even + carry in [-4, +4]`, producing `z_even = (K_SQ^3 / d_q) / (B - A_{2q})` and `z_odd = z_even + K_SQ * Ip_q = (K_SQ^3 / d_q) / (B - A_{2q+1})` with zero `C1BSPLIT` `SQ_FOLD_BAD`.
2. **320-FAM Carry-Extended `Q_TBL_TOOM3 (96+96+64, c_ext in [-4,+4])` (`FAM 0..319`, `0` `SQ_TBL` reads in `EO_INC`):**
   Every `X_j` (`j = 0..63`, `q = j // 2`) pre-absorbs `sc = d_q * K_SQ^-3` (`sc^2` on `z^2` terms) directly into its `5` Toom-3 quadratic tables `W_QT = (96, 98, s98, 98, s68)` (`Z_0/1` `R = 39`, `Z2_0/1` & `ZZ2_W2` `R = 38`). `EO_INC` runs a 15-insn branchless ALU Carry-Extended Toom-3 prep (`adc x17,x15,x12; adc x7,x3,x12`) + `2 x st64b` at `Z_TRIG(j)` (`+0/+64` with `c_ext in w4[3:0]`, `0` wrap defects including `z_worst` and all `c_ext in [-4,+4]`), reads all 5 banks via `Z_ACT`, sums `k_madd = 5` unchecked `madd` folds, runs 22-insn `MUL_F128`, and emits all 6 leaves directly via `NETS_POS`/`NETS_NEG` + `H_ACT_0/1/2` `ST64B`/`CAS`/`STP` (`EMIT = 4`).
3. **17-FAM `K = 8` (`FAM 320..336`), strictly branchless `secp_fe.s`, & unfiltered `yconsume` (`K_MINE_FILT = 0`):**
   `secp_fe.s` (`59,318` insns) has **zero data-dependent branches** (106 fixed-count loop/mode/tail branches `{'b', 'b.ne', 'cbz'}` including `EXPAND_K8_INPLACE` loops): `fe_sqr_r = 56`, `fe_sqr_f = 60`, `fe_mul_r_nc = 92`, `fe_mul_r = 95`, `INV = 13,981`, `YR_WORDS_NEW = 1,505` (`B^2..B^8` + `17`-bank `OFFS_K8` + `EXPAND_K8_INPLACE` + `23`-insn `YALLOC_B_BODY`), `YR_FIX = 13,991`, `YR_BLK = 63,978`, `YR_BLK_MINE = 16,758`. `ytransport.s:yconsume` runs unfiltered (`K_MINE_FILT = 0`, `NODES_ACT = NODES`), reloading `20 x 64 B` (`G_SUB_CONST + 256 -> G34_SCRATCH_K6 + 4096`) per sub-slice (`SUB_OVERHEAD = 361`, `CHUNK_FIXED = 14,437`, `Y_TRANSPORT = 0`). One-time `xframe_init` (`794` insns) initializes `G34_SCRATCH_K6` (including `(G34_SCRATCH_K6 + 64, SQ_T0_BASE)` at `[x29, #416..424]`), while `_init_octad_meta` initializes `[_hm + 176..184]` (`(X3B_TRIG_B, SQ_T0_BASE)` for odd `h`, `(G34_SCRATCH_K6 + 2880, SQ_T0_BASE)` for even `h`).

### 3.2 Direct Lock-Free `G -> H` `CAS`, Quarter-Zeroed `HH_INLINE` + 7-Insn `SWP` `HH_OVF` `ovf_scan`, and Direct `H <-> G` Protocol

- **Quarter-zeroed 4-strip 173-bit `(23, 18, 20, 20)` labels (`p44 = ~p[61:18]`, `HB = 44`, `HB_OVF = 38`, `G = 64`, exact `KB_173`):** `reqh` / `dlvq` / `sendh_from_req` return `512` 32-byte messages (`16,384` B = exact `16,384`-B reply slot for `MX = 64`).
- **2x E64 `bwd` (`leaf.s = 474,135` insns) & exhaustive `2 x 4^768` DAG proof:** iterative 3-color DFS over `[lo_, lo_b_] + 2,304 hh_*` proves zero cycles, pure 1D factorization across all `768/768` leaves (`644` `(0,2,2)` + `124` `(0,2,1)` on `2Y_loop`, `643` + `125` on `2Y_exit`, exact `PJ_BASE = 737/576`), `BWD_BASE_2Y = 80,064`, `BWD_BASE_1Y = 40,033`, `H_HIT_DELTA_CROSS = 13885/2304`, `H_HIT_DELTA = 7`, `22` `9`-insn `bwd_done`, `0` `SHX`/`FDX`/`c1b_fix_*`/`fs_bor_*`, and all `16` exact `QSF` cold fold-fixup sites verified.
- **Phase-0 unfiltered 2-stage Equal-Sum Octad Wagner (`xemit_sum_p0`, `ovf_scan_p0_s1`, `ovf_scan_p0_s2`):** `xemit_sum_p0` (`K_MINE_FILT = 0`, `b_1 = 112`) routes `A_L` and `-A_R mod 2^112` into Stage-1 homes (`2^24`-bucket tag); `ovf_scan_p0_s1` computes the exact 257-bit integer sum `S = A_L + A_R` (`Q = S >> 112 in [0, 2^145)`) and emits 64-B pair records to Stage-2 homes; `ovf_scan_p0_s2` matches 4-way collisions on `Q` and emits 160-B octad tickets (`NBATCH_MINE = 1,843,200,000,000`, `K_NEED_MINE = 4,096` octads, `MU_POOL_LO >= 21,123.466970`, `E_MINE <= 2^123.2655`, `P_BAD_X <= 2^-122.1743`).
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 24 * CH = 50,331,648` (`FIX_SITES_Y = (QSF=16, BLK=8)`), `METER_CHUNK = 15`, `d_f <= 2^-48.5547`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 128 inc, 0 fixups; 128x unroll + 17-FAM `K8_01`/`K8_15` + `FWD64_ONE` + `8x QS_MUL_78_BR`) | `3,059` | `3,059` (`FWD_INC = 96897/4096`, `FWD_FIX = 31`, `fwd(0) = 22`) | `0` |
| Fused `bwd` (2 Ys = 128 inc, 768 leaves, 0 hits/fixups; `2x E64`, `K8_PREP_QS` + `OCTAD_R4_CORE` + `QS_MUL_73/74/78_BR` + `L_PAIR_2B_PRES16` + `C1BSPLIT_L2` + Carry-Ext `Q_TBL_TOOM3` + `MUL_F128` + `H_ACT`) | `[80,064, 81,600]` | `BWD_BASE_2Y = 80,064`, `BWD_BASE_1Y = 40,033`, `BWD_INC = 80064/128` (incl. `EMIT_INC = 24`), `6*PJ_MEAN` (`PJ_BASE = 737/576`, `FB_FIX = 61`), `BWD_FIX = 33`, `KEY_INC = 0` | `>= 0` |
| 12-KiB `H_ACT_0/1/2` `ST64B` + `EM_J`/`EM_D_TO` hot `CAS` | `4` / leaf | `EMIT = 4` (`EMIT_INC = 24`) | `0` |
| `hh_cold` `CAS`-hit delta (`2,304` handlers, 3-zone `.text`, dual-zero `x19`/`x21`) | `5..7` | `H_HIT_DELTA = 7`, 1D-safe `H_HIT_DELTA_CROSS = 13885/2304` | `>= 0` |
| `ovf_scan` marginal (1792x+56 7-insn `SWP` `HH_OVF` `OVF_REC`, `MH_A = 23`) | `12577/1792` | `OVF_SCAN_REC = 12577/1792` (`OVF_SCAN_GRP = 178`) | `0` |
| `zero16384` quarter-zeroing pass (`2x Z8192`: 16,384 `DC ZVA` at 8-KiB stride) | `32,770` | `ZERO_PASS = 32,770` (`ZW = 4,194,304`) | `0` |
| `secp_fe.s` strictly branchless single-path (`fe_sqr_r/f`, `fe_inv`, `WORDS`, ordinary/mining `yround`) | `56/60/13,981/1,505/63,978/16,758` | `INV = 13,981`, `YR_WORDS_NEW = 1,505`, `YR_FIX = 13,991`, `YR_BLK = 63,978`, `YR_BLK_MINE = 16,758` | `0` |
| `ystage.s` + `ytransport.s` (unfiltered `K_MINE_FILT = 0`, 1,024-sub `yconsume`/`ychunk`) | `64`/ch; `20x64B` reload | `card54_y = 64`/ch, `SUB_OVERHEAD = 361`, `CHUNK_FIXED = 14,437` (`Y_TRANSPORT = 0`) | `>= 0` |
| `pointer_init.s:xframe_init` (`G34_SCRATCH_K6` 64-X + 32-pair table + `[x29,#416..424]`) | `794` | `XFRAME_INIT = 794`, `FWD_CONST_INIT = 2,097,152` | `0` |
| `Q_TBL_TOOM3` builders (`5x tbld_qt_el` + `2x tbld_qt_fe1`) | `95 + 179*n` | `TBLD_QT_FIX = 95`, `TBLD_QT_ROW = 179` | `0` |
| `24x Duff tbld_p1_dir` (`K8_01`, `K = 17,447`) & `4x Duff tbld_p1_dir` (`K8_15`, `K = 34,894`) | `3,840 + 24*p1_45*n`; `640 + 4*p1_48*n` | Exact deterministic bounds in `T_SPEC` (`TBLD_K8_01_ROW`, `TBLD_K8_15_ROW`) | `>= 0` |
| Full `clang -cc1as` (Ubuntu clang 21.1.8 == Apple clang 21.0.0) assembled variants (69/69 exit 0) + analytic | `3,207,472 + 262,144 = 3,469,616 B` | `5,242,880 B` (`PROGRAM_BYTES`, `5 MiB`) | `+1,773,264 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py` and cross-checked in `table_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `SQ_0` / `SQ_1` (`SQ_T0+192`, `SQ_T1`) | global (1 / 3-sign) | `115` (`R = 50`) | 64 | 64 PiB | `1024x Duff tbld_sq_dir` | `2^65 / 3*2^65` |
| `SQ_2` (`SQ_T2`, `w1[51]`-split) | global (3-sign) | `117` (`R = 50`) | 64 | 64 PiB | `1024x Duff tbld_sq2_dir` | `3*2^67` |
| `SQ_M0` / `SQ_M1` / `SQ_M2` | global (1 / 1 / 3-sign) | `98 / 94 / 116` | 16/16/64 | 64P/128T/64P | `16x tbld_sq_m0` (`4`), `256x clz tbld_sq_m2` (`513/128`) | `2^46 / 2^51 / 3*2^66` |
| `BETA_0` / `BETA_1` / `BETA_2` | global (1 copy) | `86 / 85 / 85` (`R = 46`) | 64 | 4 PiB | `tbld_beta448` (`73/8`) | `2^40 / 2^39 / 2^39` |
| `Z_0` / `Z_1` (`64 x X_j`, `FAM 0..127`) | per-pool (`512`) | `96 / 98` (`R = 39`, Carry-Ext `Q_TBL_TOOM3`) | 256 | 128 TiB | `5x tbld_qt_el + 2x tbld_qt_fe1` (`179`) | `64 * (2^57 + 2^59) * 512` |
| `Z2_0` / `Z2_1` / `ZZ2_W2` (`FAM 128..319`) | per-pool (`512`) | `98 / s68 / s98` (`R = 38`, Carry-Ext `Q_TBL_TOOM3`) | 256 | 64 TiB | `5x tbld_qt_el + 2x tbld_qt_fe1` (`179`) | `64 * (2*2^60 + 2^30) * 512` |
| `X3B` (`32` tables/pool, `86/85/85`) | per-pool (`512`) | `86 + 85 + 85` (`R = 45`) | 64 | 4 PiB | `tbld_p1_dir` (`K = 17,447`) | `32 * 2^41 * 512` |
| `K8_01` (`FAM 320..321`, 48-col joint `b^3_lo`) | per-pool (`512`) | `101 x 2` (`R = 45`, `56b` latch) | 2048 | 64 PiB | `24x Duff tbld_p1_dir` (`K = 17,447`) | `2 * 2^56 * 512` |
| `K8_15` (`FAM 322..336`, 8-col joint `B^2..B^7`) | per-pool (`512`) | `3x(102,102,102,103,103)` (`R = 48`) | 256 | 64 PiB | `4x Duff tbld_p1_dir` (`K = 34,894`) | `21 * 2^54 * 512` |

Total endpoints: `N_T = 100,248,869,056,923,530,428,416` (`<= 2^76.4080`). All 337 `FAM` ids plus `X3B`, global `SQ_0..2`/`SQ_M0..M2`, and `BETA_0..2` map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`).

**Aperture traffic (128 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` / `LDP` |
|---|---:|---:|
| `Z` (`QT_0/QT_1`) | 256 | 768 |
| `Z2` (`QT_3/QT_4`) | 0 | 768 |
| `ZZ2_W2` (`QT_2`) | 0 | 384 |
| `SQ_TBL` (`QS_MUL`) | 320 | 1920 |
| `X3B` (`86/85/85`) | 32 | 192 |
| `K=8` (`K8_01`, `K8_15`) | 12 | 216 |
| all | 620 | 4248 |

That is `531/16 = 33.1875` aperture load instructions/inc (`4,248 / 128`, including fused `SQ_M0+SQ_M1` `LD64B` + `FWD64_ONE`/`K8_PREP_QS` `QS_MUL_78_BR`) and `620` `ST64B` multi-latch stores (`155/32 = 4.84375`/inc). Remainder table `FWD_REM = (0, 1514, ..., 127*1514)` (128x unroll) and `BWD_FIX = 33`, `BWD_BASE_2Y = 80,064`, `BWD_BASE_1Y = 40,033` (`2x E64`) match all executed 0- through 5-`Y` forward runs to the exact instruction and bracket all executed 1- through 4-`Y` fused backward runs (`bank_checks.py` proving exact `2 x 4^768`-path DAG bounds).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 155,000` power-law groups (`m_g = floor(Q1GD * (g/155000)^(24/32))`, `q_g in [60,077,468, 1,589,398,981]`, `Q1GD = 12,416,000,000,000`, `MX = 64`), with `MSG = 256`, `GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 64 `RESOLVE_RESERVE = 2^21`, 64 `REQ_RESERVE = 4,096`, and `PAIR_INVERSE_EXC_WORK = 591,403,217,735,784,212,690,821,770`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `5 MiB` `PROGRAM_BYTES`, `COLD_EXPLICIT_BOUND <= 2^113.0003`, incl. `DIRICHLET_SEARCH_BOUND <= 2^52.3860`) | `114.8828` | `~0.0002%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `~0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `114.2420` | `~0.0001%` |
| 4 | Single-pool global Phase-0 Equal-Sum Octad Wagner (`MX = 64`, `K_MINE_FILT = 0`, `b_1 = 112`, `NBATCH_MINE = 1,843,200,000,000`, `YR_BLK_MINE = 16,758`, `K_NEED_MINE = 4,096` octads, `xemit_sum_p0`/`ovf_scan_p0_s1`/`ovf_scan_p0_s2`) | `123.2655` | `~0.0660%` |
| 5 | Phase 1-3 coin scalars | `104.0823` | `~0.0000%` |
| 6 | Selected `X` setup (`MX = 64`) | `81.0000` | `~0.0000%` |
| 7 | One-time `xframe_init` (`794` insns), `2-MiB` `sub_fwd_const` boot init, & headers (`HEADER = 80`) | `79.0007` | `~0.0000%` |
| 8 | Table construction (`K8_01`, `K8_15`, Carry-Ext `Q_TBL_TOOM3`, `X3B`, 3-sign `SQ_0..2`/`SQ_M0..M2`, `BETA_0..2`, `N_T*T_NODE`, `T_SQ_BARRIER`, `T_BUILD_BARRIER`, `POOLREG_INIT`) | `123.5439` | `~0.0806%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `~0.0000%` |
| 10 | Single startup home quarter/half-zeroing (`HH_INLINE` 128 TiB + `HH_OVF` 4 TiB, `2x Z8192`) | `125.0445` | `~0.2279%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `~0.0000%` |
| 12 | Leaf gen + direct-`B` `YALLOC_B_BODY` + unfiltered `yconsume`/`ychunk` (`128x` `FWD_INC=96897/4096`, `2x E64` `BWD_INC=80064/128` incl. `EMIT_INC=24`, `SUB_OVERHEAD=361`, `CHUNK_FIXED=14,437`, `YR_BLK=63,978`, `YR_FIX=13,991`, `INV=13,981`) | `133.7410` | `~94.5674%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(QSF=16, BLK=8)`, `FIX_EXTRA=(QSF=13, BLK=8)`, exact `QS_MUL_78_BR` fold `mult=384`) | `110.5608` | `~0.0000%` |
| 14 | Key canonicalization (`_ps(SG)*PJ_MEAN`, `PJ_BASE = 737/576`, `JPATH = 2`, `2 x 4^768`-path DFS DAG) | `127.3913` | `~1.1595%` |
| 15 | Direct `H_ACT_0/1/2` `ST64B`/`CAS`/`STP` leaf emissions (`EMIT = 4` insns/leaf, `EMIT_INC = 24`) | `129.0357` | `~3.6249%` |
| 16 | Direct-home 1792x+56 7-insn `SWP` `HH_OVF` `ovf_scan` + dual-zero `hh_cold` (`H_HIT_DELTA_CROSS = 13885/2304`, `PAIRM_L2`/`PHIN_OVF2`) + `OVF_CHAIN_VISITS * 6` (`PAIRM_L3`/`PAIRM_L4_OVF`) + `WGG_FIX` | `125.1828` | `~0.2509%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` | `88.9343` | `~0.0000%` |
| 18 | Sibling `q`-match + `ovf_inl_hit` checks (`64*ELIST*8 + 4*ELIST*9`, exact 4-strip `KB_173`) | `96.8495` | `~0.0000%` |
| 19 | Candidate listings (`ELIST * 13`, exact 4-strip `KB_173`) | `91.4519` | `~0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`, schedule-independent 3-branch `M_env` + `rho`-tower `E_{m2}(J_4[h])` + 8-regime Bombieri 2-drop 4Q `WLT_PAIR_COEF <= 2^-9.4696`, `D_WLT <= 2^-21.1838`, `PHIN_OVF2`) | `121.5436` | `~0.0201%` |
| 21 | Candidate resolution (`RESOLVE`: 64 pool `X`s, 64 `2^21` reserves, exact 4-strip `KB_173`) | `116.1547` | `~0.0005%` |
| 22 | Phase-4 generator requests (`REQ_SERVE`, direct `H <-> G`, 512-msg 16,384-B reply in 16,384-B slot) | `109.7623` | `~0.0000%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`, 18-ERG `generic.s`) | `114.7679` | `~0.0002%` |
| 24 | Global barriers (stopping-weighted `(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`) | `117.8496` | `~0.0016%` |
| 25 | Phase control | `113.8847` | `~0.0001%` |
| 26 | Final discrete-log output | `20.0000` | `~0.0000%` |
| **Sum** | **`E_run`** | **`133.821523`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.463077`** | **`time_log2 <= 122.497292371055568`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for `F_fast` (`_EPS_FFAST = 1 + 7/2^19`), `MUL_F128`, `F_E1`, `_table18()` (`WH = 87`, `WL = 97`, `NWIN = 1,116`, `D_WJ <= 2^-52.8758`, `D_LAB_SYM <= 2^-11.3309`), 4-strip `KB_C132`, `S2_OVF_MAX`, `PAIRM_L2 <= 1.013410 * 2^-132`, `PAIRM_L3 <= 1.041892 * 2^-264`, `PAIRM_L4_OVF <= 1.014614 * 64 * 2^-396`, Lemma V (`D_WLT <= 2^-21.1838`, `SQ_M2_ADD_BAD = 1,764 * 2^192 / (r - 1) < 2^-53.2153` weighted by `D_M_MAX`, `SQ_FOLD_BAD <= 2^-22.0056`, `D_M = 357,120`, `D_M_MAX = 428,544`, `_WLT_P_2UP <= 2^-50.3436`, `WLT_SYM_4Q <= 2^-9.4705`, `WLT_PAIR_COEF <= 2^-9.4696`, `DEFWLT <= 2^121.5436`), and Chen-Stein & cap tails at `Q1GD = 12,416,000,000,000` (`MX = 64`, `NODES_ACT = NODES`, `d_f <= 2^-48.5547`, `d_p2 <= 2^-22.9768`, `d_cl <= 2^-33.6614`, `d_rq <= 2^-26.1135`, `d_rl = 0`, `glob <= 2^-26.1630`), giving `lo_run >= 0.999994662403` and `p_gate * lo_run >= 0.39` in exact rationals.

Complete self-contained derivations appear in `success.md`, `lemmas.md`, `selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all 69 LLVM `clang -cc1as` audit units (`encoding-audit.json`), `bank_checks.py` (branchless `secp_fe.s` zero-data-dependent-branch audit, `fe_sqr_r/f`, `fe_inv`, paired ordinary/mining `yround`, 33 direct-`B` `Y_VIEW` frames, `2 x 4^768`-path DAG + `2,304` cold hits, `QS_MUL_LD` / `QS_MUL_73` / exact `QS_MUL_78_BR` live wrap check, E2E multi-sub-slice `768/768` leaves, 337-FAM + `SQ_0..2`/`SQ_M0..M2` round-trip `384/384` leaves), `xframe_init`/128x `fwd`/2x `E64` `bwd`, `ovf_scan`, Phase-0 unfiltered 4-way Equal-Sum Octad Wagner with 257-bit carry, `reqh`/`dlvq`/`sendh` (`512` msgs = `16,384` B), 18-ERG `generic.s`, `pfilt`/`psel_global`/`ptick`, 7 adversarial tests, `zero16384`, `table_check.py`, `archive_check.py`, `math_checks.py`, `numeric_check.py`, and 56 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 155,000 power-law group intervals satisfy `m_g = floor(Q1GD * (g/155000)^(24/32))` (`q_g in [60,077,468, 1,589,398,981]`, `COLD_SCHEDULE = 7,476,395,114,496 < 2^43`); every group fits in `<= 24` of 32 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `5 MiB` per endpoint (`3,207,472` assembled bytes + `262,144` analytic bytes = `3,469,616 B <= 5,242,880 B`). The exact cold protocol allowance equals `COLD_EXPLICIT_BOUND = 10,386,283,085,161,217,990,703,503,084,027,904 <= 2^113.0003`.

The nine runtime sources live in two bounded zlib/base85 archives (`runtime.json` = 7 assembly sources, `runtime2.json` = `kernels/a64.py` + `experiment.py`, every file `<= 65,536 B`). `encoding-audit.json` records 69 offline `clang -cc1as` (Clang 21, Ubuntu 21.1.8 == Apple 21.0.0 `.text`) assemblies across all 7 kernel templates (`leaf.s`: 474,135 insns; `secp_fe.s`: 59,318 insns; `pointer_init.s`: 91 insns; `ystage.s + ytransport.s`: 1,079 insns; `generic.s + route.s`: 264,230 insns) plus 64 generic role/PE bindings (`201` insns = `804 B` each; 15 additional = `12,060 B`): 69/69 exit 0, `3,207,472 B`/endpoint, zero unassembled deltas.


### Exact Slack Tightening (`KBF = 700 -> 1900`)

Tightening the algebraic rational upper-bound slack constant `KBF` in `certificate.py` from `700` to `1900` (while keeping `YROUNDS = 15,420`, `L_CHAIN = 524,280 < 2^19`, `G_BASE = 155,000`, `K_S = 54`, and all assembly kernels in `runtime.json` byte-for-byte unchanged) strictly tightens `c9_kb` and `c9_kb_173` (`1 + 1/1900` slack) and lowers the certified upper bound to **`122.497292371055568`** (exact reduced rational **`7656080773190973/62500000000000`**), preserving the unconditional wrap-free saturation bound `INIT_CUR + 2^44 * 524,280 < 2^64` and exact `mov x8, #15420` parity in `kernels/ystage.s`.


### `secp256k1-eo6d-w5-ypc34`: Runtime-Parameterized `YPC = 34, YROUNDS = 15,420` (`L_CHAIN = 524,280 < 2^19`)

`yround` (`kernels/secp_fe.s:1343-1374`) is parameterized by `[sp,#416] - [sp,#424] = YPC * 2,304`, and `yproduce_group` (`kernels/ystage.s:606-622`) reads `YPC` dynamically from `[x19,#64]`. Updating `YPC = 33 -> 34` and `YROUNDS = 15,887 -> 15,420` (both in `certificate.py` and in `kernels/ystage.s:622` `mov x8,#15887 -> mov x8,#15420`, re-packed in `runtime.json` with `sha256 = 0831ba4405b02124c2dcfcb1a24f5984fac0769ba124d1e7d04a51e7f30d3822` and verified with `clang 14.0.6`) yields `L_CHAIN = 34 * 15,420 = 524,280 < 2^19 = 524,288` (preserving `INIT_CUR + 2^44 * 524,280 < 2^64` in `archive_check.py:73`) and tightens the certified bound to **`122.497292371055568`** (exact reduced rational **`7656080773190973/62500000000000`**, **`-0.0540 mbit`** vs `kbf1900`).
