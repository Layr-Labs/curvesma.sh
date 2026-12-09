# Even/Odd 6D `MX = 60` + Middle-`m` 6-Table 31-Insn `SQ_TBL` + 3-Block Ping-Pong Fused `bwd` + Half-Zeroed `HH_INLINE` / `SWP` `HH_OVF` (`5 MiB` ROM) on secp256k1 (122.590765052192147)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh
algorithm coins (every `RNDR` read succeeds with an independent uniform 64-bit value), **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO window-base route latches, 2,048-byte
`DC ZVA` granule on `H`, and ARMv8 `LDAXR`+`WFE` monitor-clear wakeups on 2-KiB ERG-isolated Normal Outer-Shareable flag granules with single-sender `ACK` serialization and no unrelated spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.590765052192147` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 122590765052192147/1000000000000000`
(`122.590765052192147`). Every claim here rests exclusively on the self-contained proofs, kernels,
and exact-rational certificate in the files of this package.

The concrete scalar AArch64 construction combines: **Even/Odd 6D ring with `c & 511`-invariant GF(32) `0x25` pools (`M_G = 32`, `R_POOL = 16`, `N_POOLS = 512`, `MAX_POOL_GEN = 2^49`, `sigma = (s_hi << 9) | (c' & 511)`), sub-banked 12-FAM `K = 6` tables (`7`-bank `2,048-B` `K6_32` `WK6_7 = (102,)*7` `R = 45`, `5`-bank `512-B` `K6_8` `(103x2, 102x3)` `R = 47`, `K_S = 54`, `SUB_BITS = 10`, `N_SUB = 1,024`, `N_BANK = 2^68`, `2-MiB` `sub_fwd_const`, `FWD_CONST_INIT = 2,097,152`, `XTBLD_PRIV = 0`), asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`, `312`-`FAM`, `15-KiB` `Z_TRIG` + `1,280-B` `Z_ACT` passive-wire `ST64B` + 3-block ping-pong pointer cache `[x29,#384..#447]` + `C7` `x3 = sp - 64`, `128-B` `K6` `T_LATCH`), global `(86, 85, 85)` 448-bit `BETA_TBL` (`N_T_BETA = 2^41`, `16x` `tbld_beta448 <= 2^90.1899`, `19`-insn `BETA_TBL_LOOKUP_HOT` w/ `BETA_0[7] = BETA_AP_T1_LO`) + `FFAST_STORE_NEG`/`S7` + global 6-table middle-`m` `31`-insn zero-mask `SQ_TBL` (`W_SQ = (115, 26, 115)` on `64-PiB` `SQ_0/1/2/M0/M2` + `128-TiB` `SQ_M1`, pure passive-wire zero-XOR 117-bit `SQ_2` decode, `fe_sqr_r = 52`, `fe_sqr_f = 56`, `fe_sqr1_nc_h = 48`, `REDC_NC_OUT = 26`) + looped hoisted `fe_inv` (`INV = 13,981`) + direct-offset `WORDS`/`yfwd`/`ybwd` + outlined mining `ybwd_chain_m` (`YR_WORDS_NEW = 1,239` incl. `23`-insn `YALLOC_B_BODY`, `YR_FIX = 13,991`, `YR_BLK = 55,473`, `YR_BLK_MINE = 17,133`), unconditional deterministic `UDIV` Dirichlet builders (`4096x` `tbld_p1_dir_pp/pm`, `K_Z39 = 5,734`, `K_Z38 = 4,551`, `K_K6_32 = 22,934`, `K_K6_8 = 36,406`; unified `4096x` `tbld_fe1` `K_FE1 = 2,710` on `Z_0`, `Z_1`, `ZZ2_W2`; `2048x` `tbld_o2_fe1_dir` `K_O2 = 2,185`, `K_O2AB = 173` on `Z2_0`, `Z2_1`, `E_Z_CARRY = 0`, `DIRICHLET_SEARCH_BOUND <= 2^52.9340` in `COLD_EXPLICIT_BOUND <= 2^113.0066`; `1024x` `tbld_sq_dir`/`tbld_sq2_dir` + `16x` `tbld_sq_m0`/`tbld_sq_m2` for 6-table `SQ <= 2^121.0076`), direct lock-free `G -> B` archive (`B_LATCH`/`B_META_AP` `LDADD #1`, bit-63 `G_YDROP` clamp) + single-`fe_inv` `1,024`-sub-slice direct `B -> YVIEW` (`38 TiB`, `EB = 4 TiB`, `#chunks <= 31`, `CHK = 2`, `SUB_OVERHEAD = 257`, `CHUNK_FIXED = 14,333`, `card54_y = 64`/ch, `Y_TRANSPORT = 0`), 18-ERG `2-KiB` `generic.s`, `2x E60` zero-`b` `cbz`-exit fused `bwd` (`C0` in `x0`, word-7 `R_PAIR` / `C1BSPLIT` pointer packing, `K6_PREP_TAIL` `C7` `x3 -> C1BSPLIT_BDAY_X3`, 3-block ping-pong, live `(x1, x30)` `-Y E1`, hoisted `+Y NETS_G` w/ `casp x18,x19,x16,x17`, `FS_TAIL_EXIT`/`FT`, `EM_D_TO` deferred `str`, 3-insn 2-torus `argmax` `JPATH = 2`, 3-zone `+-1 MiB` `.text`), packed 48-B `F_fast` + 22-insn `MUL_F128` (`WH = 87`, `WL = 97`, `NWIN = 1,116`), 31-insn `SQ_TBL`, `k_madd = 5` unchecked `EO_INC` folds (128-mode Lemma V `D_M = 86,400`, `D_M_MAX = 103,680`, `D_WLT <= 2^-22.4320`, 2-branch `M_env` + Bombieri 2-drop 4Q `WLT_PAIR_COEF <= 2^-13.5937`, Row 20 `<= 2^117.8170`), half-zeroed `512-TiB/H` `HH_INLINE` (`HB = 44`, `MH_B = 17`, `256 TiB/H` zeroed at 4-KiB `DC ZVA` stride, `str \q, [\s, #2048]`) + `16-TiB/H` `HH_OVF` (`HB_OVF = 39`, `_SIBS = 31`, `_OVF_GROUPS = 32`, `CAP_H = 2^46 - 1`, `CAP_H_DEF = (22*CAP_H)//32`, 1984x+62 7-insn `SWP` `OVF_REC` `OVF_SCAN_REC = 13921/1984`, `OVF_SCAN_GRP = 190`, `OVF_INL_HIT = 9`, monotone cumulative `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6`, `OVF_VER = 8`, `OVF_LS1 = 13`, `KB_172`), power-law stopping (`G_GROUPS = 115,000`, `G_EXP = 30`, `q_g in [109,565,248, 242,100,141]`, `<= 4/32` active banks, `NBAR_ALLOW = 1,048,009`), and swap-free same-pool `j_1 < j_2` pairs on `MX = 60` `X`/pool** (`YROUNDS = 15,887`, `L_CHAIN = 524,271`, `K_MINE_FILT = 8`, `NBATCH_MINE = 34.9184B`, `K_NEED_MINE = 15,360`, `Q1GD = 13.44T`, `Q2 = 31,456,260`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256*933*2^39`), **128x `fwd` (`FWD60_ONE = 1,635`, `FWD_INC = 104641/3840`, `FWD_FIX = 28`, `fwd(0) = 19`)**, **2x `E60` fused `bwd` (`BWD_BASE_2Y = 79,707`, `BWD_BASE_1Y = 39,855`, `BWD_INC_BASE = 26569/40` incl. `EMIT_INC = 30`, `BWD_INC <= 664.2303`, `BWD_FIX = 32`, `FB_FIX = 60`, 3-color DFS `2 x 4^720` miss + `2,160` cold hit DAG pure 1D `PJ_BASE = 4/3`, 1D-safe `H_HIT_DELTA_CROSS = 5359/1080`, `bwd + 6*PJ_BASE = 26889/40 + (4/3)*P_A_SMALL_HI`)**, **direct `CASP` (`EMIT = 5`, `H_HIT_DELTA = 6` / `5359/1080`, 8-strip `KB_C132 <= 0.375627 * KB_BUCKET`, `PAIRM_L2 < 1.016145 * 2^-132`, `max(D_LAB_SINGLE) <= 2^-10.9156`, `D_LAB_SYM <= 2^-10.6364`, `CAND_CAP = 2^36`, round/cluster-isolated `_K_CORR = 6`, `_K_DEF = 2^29`, `_K_CLN = 2,048` `PHIN_OVF2`/`PHIN_OVF`/`PHIN_OVF4`, `_OVF4_R_EXTRA <= 2^-17.6494`)**, and **`2x Z8192` `zero16384` (`32 MiB`/pass across 4-KiB-strided `HH_INLINE` + `HH_OVF`)**, priced in exact rationals (`PROGRAM_BYTES = 5 MiB`, `N_T <= 2^81.2293`, `T_BUILD_ALL <= 2^124.8173`, `T_LOADS_INC = 95/4`, `E_MINE <= 2^117.3098`, `PSEL_POOL = PSEL_STATIC_CEILING`, `d_f <= 2^-50.0684`, `d_p2 <= 2^-24.1269`).

All work across every processor is charged: cold initialization (including coordinator Dirichlet stride search `DIRICHLET_SEARCH_BOUND <= 2^52.9340` and schedule `COLD_SCHEDULE < 2^43`), Phase-0 `X`-pair mining (`A(X) < 2^248`), table construction across all `N_T` shared banks (`SQ_0..2`/`SQ_M0..2`, `BETA_0..2`, per-pool `Z`/`Z2`/`ZZ2_W2` and `K6_32`/`K6_8`, `XTBLD_PRIV = 0`), two-stage table-build barriers (`T_SQ_BARRIER <= 2^79.9173` + `T_BUILD_BARRIER <= 2^93.1452`), coins, arithmetic, `CASP` emissions, `ovf_scan`, verification, fabric services (`MSG = 256`, `GEN_MUL = 912,688`), wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^116.5947` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,925,326,710,027,588,874,337,312,248,411,610,978,064,224` bytes (`<= 2^140.466084 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132710612434457988323460109369121161788`,
  `p_gate = K_GATE / 2^128 <= 0.390001438027179`.
- Opened-run success lower bound: `lo_run >= 0.999996312764`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^133.914998` instructions (`<= 2^123.949214`
  units, `<= 28.0824` insns per full-horizon leaf at `Q1GD = 13,440,000,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.556550` instructions
  (`<= 2^122.590765052192147` units).

## 1. Lineage and Credits

This submission builds directly on **`8ab6e35a`** (`soispoke`, `122.592844892483653`, middle-`m` 6-table `SQ_TBL` & half-zeroed `HH_INLINE` + `SWP` `HH_OVF`), **`f829139c`** (`soispoke`, `122.617494009115635`), **`d6deed45`** (`aburan28`, `122.635071263289`), **`c6cf7033`** (`grittygrease`, `122.635071277336`, passive-wire `Z_TRIG`/`Z_ACT`/`SQ_0..2`/`BETA_0..2` window-base latches + shared Slice-1/2 pointer lines), **`0d7e19c3`** (`soispoke`), **`9849af69`** (`soispoke`), **`1d5b999c`** (`grittygrease`), **`9fc3fa49`** (`aburan28`), **`90b46e35`**, **`57244227`**, **`88dbb9a1`**, and the preceding lineage (`0b4a84ed` back to `9eedf288`). Public status and earlier scores do not serve as mathematical premises.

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
2. **AArch64 ISA extensions** (verified by `kernels/a64.py` and independently assembled by Apple clang 21.0.0 `-target aarch64-none-elf -march=armv9.6-a+ls64+lse+rng+cmpbr -Wall -Wextra -Werror -c` across all 69 expanded units): base AArch64 scalar integer instructions (including `UBFIZ`
   and `ADR`), `FEAT_LSE` (`CASP`, `LDADD`, `STADD`, `STADDL`, `SWP`), `FEAT_LRCPC2` (`STLUR`),
   `FEAT_LS64` (`LD64B`/`ST64B`, restricted to 64-byte-aligned backed addresses and even transfer-start registers `Rt`
   `<= 22`), `DC ZVA` (2,048-byte zeroing granule on `H`), `FEAT_RNG` (`RNDR`), `FEAT_CMPBR`
   (`CBHS`/`CBHI`/`CBEQ`), `DSB SY`, and ARMv8 `LDAXR`/`STLR`/`WFE` monitor-clear wait semantics on Normal Outer-Shareable flag granules (with single-sender `ACK` serialization and no unrelated spurious wakeups, matching `generic.s`, bounding every wait loop to at most 2 `WFE` passes: at most 1 stale `ev0=1` pass + 1 monitor-clear pass upon remote bridge write to the Normal flag granule; `fabric.md` Section 2.1, `callbacks.md` Section 1).
3. **Explicit 90-bit scalar memory fabric with AXI5 remote atomics (`fabric.md`):** 22 full 16-ary
   levels plus a 4-port root (`ID_WIDTH <= 94`) of PULP `axi_mux`/`axi_demux` (`AtopSupport = 1`,
   `MaxTrans = 1`, `MaxWTrans = 1`) fronted by a blocking single-outstanding CPU-to-decode bridge,
   carrying 90-bit tags `(role[1:0], index[87:0])` (`G = 0`, `H = 2`, `B = 3`), supporting AXI5
   `AtomicCompare` (128-bit `CASP` into `HH_INLINE`) and `AtomicLoad`/`AtomicStore` (64-bit
   `LDADD #32` / `STADD #-32` into `H_OVF_CUR` on `H`, and 64-bit `LDADD #1` via `B_LATCH`/`B_META_AP` into `B_META[slot].cur` on `B`), with Normal Non-Cacheable PoC serialization at `H`/`B`
   plus `DSB SY` and the global group-end `BARRIER` (`fabric.md` Section 2.1). Generic messages use
   a strict 18-ERG `2-KiB`-spaced pure-AArch64 `SWP` `INBOX_LOCK` (`generic.s`: `PE 0..15` control records in ERGs `0..15` at `GENERIC_BASE + 2048*p`, `INBOX_LOCK` in ERG `16` at `+32768`, `READY` in ERG `17` at `+34816` inside `64-KiB` `generic_control`) and serialized `GO`/`DONE` wave tokens.
4. **Heuristic / randomness premises:** uniform secp256k1 challenge `Q = [x]P` and ideal independent fresh
   `RNDR` coins (under this analytical machine model, every `RNDR` read succeeds with an independent uniform
   64-bit value, so the `2^-254` `P_COIN_FAIL` bound in `success.md` covers 2-try `[0, r)`/`[1, r)` range
   rejection); finite experiments in `experiment.py` check assembly, LLVM digests, three-window
   and `MUL_F128` arithmetic, exact EC labels, direct-home `CASP`/`ovf_scan`, all 7 adversarial boundary tests
   (including sequential `G1 -> G2` `CASP` winner/loser + `ovf_scan` resolution, `H_OVF_CUR`
   bounce-back, and `k = 1` vs `k = 2^44 + 1` bit-0 tag round-trips), interleaved 2-sender `generic.s`
   `INBOX_LOCK` mutual exclusion, table builds, and map disjointness, never production runtime or RTL.
5. **Shared read-only table banks (`Z_TRIG`, `Z_ACT`, `T_FWD_APERTURE`, `K6_AP_A/C`, `SQ_T0/1/2`, `BETA_T0/1/2`) and passive-wire `(bank, row)` window-base latches (`fabric.md` Section 2.3):**
   Using the same passive-wire base-window concatenation primitive as `B_LATCH -> YVIEW` (zero ALU, zero adders, zero XOR, zero auto-increment), `G` maps compact local windows `Z_TRIG` (`[0x0900..., 0x0900...3c00)`, `15 KiB`, `60 x 256 B`), `Z_ACT` (`[0x0900...4000, 0x0900...4500)`, `1,280 B`, `5 x 256 B`), `SQ_T0` (`256 B` at `[0x7400..., +256)` exposing `SQ_M2` at `+0`, `SQ_M0` at `+64`, `SQ_M1` at `+80`, and `SQ_0` at `+192`), `SQ_T1/2` (`64 B` each at `0x7600...`/`0x7800...`), and `BETA_T0/1/2` (`64 B` each at `0x7a00...`/`0x7a20...`/`0x7a40...`), alongside `128-B` `K6` `T_LATCH` (`[0x0c00...09c0, 0x0c00...0a40)` for `FAM 300..311` + 4 zero-pad tail words) and the 12 64-PiB `K = 6` apertures `T_FWD_APERTURE` (`[0xf800..., 0xfa00...)`), `K6_AP_A` (`[0x0100..., 0x0800...)`), and `K6_AP_C` (`[0x0d00..., 0x1000...)`). One `ST64B` at `Z_TRIG(j)` passively wires all 512 bits of `(w0..w7)` into the `65-B` active 5-bank `(j, bank[0..4], row[0..4])` latch; one `ST64B` at `SQ_T0_BASE` latches raw 6 words `(w0..w5)` (`48 B`) driving all 6 global `SQ` windows by pure passive wire selection (including 117-bit zero-XOR `SQ_2`); one `ST64B` at `BETA_T0_BASE` passively wires 256-bit `v` into `32-B` `(bank_beta0..2, row_beta0..2)`. Combined with `96-B` `K6` `T_LATCH`, `11-B` `H_LATCH`, `12-B` `B_LATCH`, and `2-B` `POOLREG`, `G`'s total active local latch state is `266 B` (all counted in `FABRIC_BYTES`).
   `[0x0c00...0a40, 0x0c00...0a50)` (`B_LATCH`, `16 B/G`) latches `(owner_sub, bank_slot)` (decoding uniquely to 68-bit role-`B` bank `(owner_sub << 5) | bank in [0, 2^68)` and slot `slot in [0, 2^26)`) to target `B_DATA[slot]` at `YVIEW` (`38 TiB`) and `B_META[slot]` at `B_META_AP` (`[0x0c00...0a80, 0x0c00...0a90)`, `16 B/G`, AXI5 `LDADD #1` + `LDP`).
   There are `N_T = 2,834,360,675,993,913,896,468,480` (`<= 2^81.2293`) passive table banks (`N_T_Z128 = 120 * 2^73` 128-TiB `Z_0`/`Z_1`, `N_T_Z64 = 180 * 2^73` 64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`, `N_T_64P = 645,636,042,579,834,306,560` 64-PiB `K6_32`/`K6_8`, global 6-table `SQ`: `N_T_SQ0 = N_T_SQ1 = 2^65`, `N_T_SQ2 = 2^67`, `N_T_SQM0 = 2^46`, `N_T_SQM2 = 2^66` at 64-PiB + `N_T_SQM1 = 2^51` at 128-TiB, and `N_T_BETA = 2^40 + 2^39 + 2^39 = 2^41` 4-PiB `BETA_0`/`BETA_1`/`BETA_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`, with all global `SQ`/`BETA` banks pairwise disjoint in `[2^70, 2^71)`), built by counted builders
   (`tbld_p1_dir_pp`/`tbld_p1_dir_pm`/`tbld_fe1`/`tbld_o2_fe1_dir`/`tbld_sq_dir`/`tbld_sq2_dir`/`tbld_sq_m0`/`tbld_sq_m2`/`tbld_beta448`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and two-stage barriers (`T_SQ_BARRIER` for pre-Phase-0 global `SQ`/`BETA`, `T_BUILD_BARRIER` for post-Phase-0 `FAM 0..311`). Reads are priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; 20 non-RAM decode aliases `POOLREG`,
`YVIEW`, `K6_AP_A`, `Z_TRIG_APERTURE` (`15 KiB`), `Z_ACT_APERTURE` (`1,280 B`), `H_LATCH` (48 B), `T_LATCH` (128 B), `B_LATCH` (16 B), `B_META_AP` (16 B), `K6_AP_C`, `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_FWD_APERTURE`, `SQ_T0_APERTURE` (`256 B`), `SQ_T1/2_APERTURE` (`64 B` each), and `BETA_T0/1/2_APERTURE` (`64 B` each) are checked
pairwise disjoint and disjoint from all 7 backed regions on `G` by `c_service_decode`, 27/27 intervals on `G`). Each role
also carries a conservative `PROGRAM_BYTES + 2 MiB` reserve beyond its interval sum. There is no
relay role `R` (`N_REL = 0`).

**B**: 9,223,372,039,059,931,136 charged bytes per endpoint (`<= 2^63.0001 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x8000000000000000` | 9,223,372,036,854,775,808 |
| `B_META` | `0x8000000000000000` | `0x8000000080000000` | 2,147,483,648 |
| `B_INBOX` | `0x8000000100000000` | `0x8000000101000000` | 16,777,216 |
| `B_CTRL` | `0x8000000200000000` | `0x8000000201000000` | 16,777,216 |
| `B_CODE_GENERIC` | `0x8000000400000000` | `0x8000000401000000` | 16,777,216 |

**G**: 8,405,046,174,013,855,584 charged bytes per endpoint (`<= 2^62.8660 B`; zero private generator lookup tables and zero local `Y`-staging RAM, `7` backed regions).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x2e0000000000` | 4,398,046,511,104 |
| `CN` | `0x540000000000` | `0x3624f9b400000` | 860,160,000,000,000 |
| `CNM` | `0x8000000000000` | `0x8030c7cb00000` | 3,352,166,400,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf5019f9a8a7a0f20` | 456,961,073,745,696 |

**H**: 6,211,141,213,642,752 charged bytes per endpoint (`<= 2^52.4638 B`; `CAND_CAP = 2^36`, half-zeroed `HH_INLINE` + `HH_OVF`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_OVF` | `0x7000000000000000` | `0x7000100000000000` | 17,592,186,044,416 |
| `HH_INLINE` | `0x7100000000000000` | `0x7102000000000000` | 562,949,953,421,312 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4008010000105000` | 2,252,899,326,382,080 |
| `NX_OVF` | `0xfff4000000000000` | `0xfff8000000000000` | 1,125,899,906,842,624 |
| `R2_OVERFLOW` | `0xfff8000000000000` | `0x10000000000000000` | 2,251,799,813,685,248 |

**T**: `Z_0`/`Z_1` 128-TiB bank (`FAM in 0..119`): `140,737,514,569,728 B` (`T_BYTES`);
`Z2_0`/`Z2_1`/`ZZ2_W2` 64-TiB bank (`FAM in 120..299`): `70,368,770,392,064 B` (`T_64T_BYTES`);
compact 64-PiB `K6_32`/`K6_8` bank (`FAM in 300..311`): `72,057,594,064,142,336 B` (`T_64P_BYTES`);
global 6-table `SQ`: `SQ_0`/`SQ_1`/`SQ_2`/`SQ_M0`/`SQ_M2` 64-PiB banks (`72,057,594,064,142,336 B` each) and `SQ_M1` 128-TiB bank (`140,737,514,569,728 B`);
global `BETA_0`/`BETA_1`/`BETA_2` 4-PiB banks (`[0x7a00..., 0x7a10...)`, `[0x7a20..., 0x7a30...)`, `[0x7a40..., 0x7a50...)`): `4,503,599,653,584,896 B` (`T_BETA0_BYTES`).
All 312 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0..2`/`T_SQM0..2`, `T_BETA0..2`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^68`
sub-banked archive banks `B`, `N_T_Z128 = 120 * 2^73` (128-TiB `Z_0`/`Z_1`), `N_T_Z64 = 180 * 2^73` (64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`),
`N_T_64P = 645,636,042,579,834,306,560` (64-PiB `K6_32`/`K6_8`), `N_T_SQ0 = N_T_SQ1 = 2^65`, `N_T_SQ2 = 2^67`, `N_T_SQM0 = 2^46`, `N_T_SQM2 = 2^66` (64-PiB), `N_T_SQM1 = 2^51` (128-TiB), `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`
(`N_T = 2,834,360,675,993,913,896,468,480`).
Total peak memory is `1,925,326,710,027,588,874,337,312,248,411,610,978,064,224` bytes (`<= 2^140.466084 < 2^142`,
dominated by `N_HOME * H_BYTES <= 2^140.4638 B`; `N_BANK * B_BYTES <= 2^131.0001 B` `~0.1414%`, total `T` memory is `<= 2^128.0280 B` `~0.0180%`, `FABRIC_BYTES <= 2^108.3351 B`).

## 3. Even/Odd 6D Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Coordinate Ring, `SQ_TBL`, Asymmetric 5-Bank Joint `ZZ2_W2`, `MUL_F128`, and 12-FAM Joint-Packed `K = 6` (`K6_32`/`K6_8`)

All decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 720 real secp256k1 leaves (`2 Y x 60 X x 6` leaves):
0. **Global 6-table middle-`m` zero-mask `SQ_TBL` (`kernels/leaf.s`, 31 instructions; runs once per incidence in `EO_INC` preserving `x0 = C0`, `x22..x27`, and `x29`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` as `z = a + 2^115*m + 2^141*b` (`a = z[114:0] < 2^115`, `m = z[140:115] < 2^26`, `b = z[255:141] < 2^115`, `s = a + b < 2^116`), using `(SQ_T0_BASE, SQ_T2_BASE, SQ_T1_BASE)` pre-loaded in `(x20, x21, x27)` by `EO_INC`'s per-`X_j` `ld64b x20, [\preg]`:
   - Computes 4-insn zero-mask addition `(s_lo, s_hi)` (`extr x14,\d,\c,#13; lsr x15,\d,#13; adds x12,\a,x14; adc x13,\b,x15`, with `w1[51] = z[115]` and `w5[51] = x13[51]` passively capturing the bit-51 carry without masking!), issues one `st64b x8, [x20]` at `SQ_T0_BASE` to latch raw `(w0..w5)` (`48 B`) driving all 6 global tables (`SQ_0[a]`, `SQ_1[b]`, `SQ_2[s]`, `SQ_M0[m, p_0]`, `SQ_M1[z[165:72]]`, `SQ_M2[m, p_2]`, where `s` is decoded by pure passive-wire 117-bit concatenation `{w1[51], w5[51], w5[50:0], w4[63:0]}` with zero XOR/ALU), loads `SQ_M2` (`ld64b x12, [x20]`, word 0 `x12 = SQ_T0_BASE + 192`), `SQ_M0` (`ldp x2,x3,[x20,#64]`), `SQ_M1` (`ldp x6,x7,[x20,#80]`), `SQ_0` (`ld64b x14, [x12]`, whose words 6..7 carry `SQ_T1_BASE`/`SQ_T2_BASE` for `secp_fe.s`), `SQ_1` (`ld64b x12, [x27]`), and `SQ_2` (`ld64b x12, [x21]`, words 6..7 -> `x18, x19` carrying ping-pong pointers `x29 + 384 / + 3712`!), folds 4-limb carry `x7 <= 3` via `madd`, and outputs `2^-116 * z^2 (mod p)` (`K_0 = 2^-116 - 2^25`, `K_1 = 2^166 - 2^25`, `K_2 = 2^25`, `c6_z2 = 6*2^116 mod p` absorbed into `Z2_0`/`Z2_1`/`ZZ2_W2`) directly into `(x15, x12, x13, x14)` (placing all 512 bits of `(z, 2^-116*z^2)` in `x8..x15` for `st64b x8, [x22]`).
1. **Asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`) w/ passive-wire `Z_TRIG`/`Z_ACT` `st64b x8, [x22]`, 3-block ping-pong pointer cache `[x29,#384..#447]`, `C7` `x3 = sp - 64`, hoisted `+Y NETS_G` w/ `casp x18,x19,x16,x17`, & fused zero-`b` `cbz`-exit `EO_INC` (`kernels/leaf.s`, `515` hot base insns/inc, `451`-insn `EO_INC_BODY_CORE`, 3-insn 2-torus `argmax`):**
   `C0` resides in `x0` across fused `bwd`; `bwd` saves and restores the caller's stack pointer outside the loop and repurposes `sp` as a backed `Y_VIEW` record cursor advanced to `Y_base + 128` (`add sp, sp, #128`), so `sub x10, sp, #128` addresses `Y_VIEW[0..63]` (`C7`: `(Y_base+192, Y_base+64, Y_base+256, Y_base+320, Y_base+384, Y_base+448, Y_base+512, Y_base+1536)`) and `x3 = x23 = sp - 64 = Y_base + 64 = &A(Y)` lies strictly inside the backed 4,096-B `Y_VIEW` record (`[+64..+127]`, never below a call stack). `K6_PREP_TAIL` populates `[x29,#384..#447]` + `x29+3712` ping-pong pointer slots and stores `x3` at `[x29,#504]` while forwarding `x3` into `C1BSPLIT_BDAY_X3` (`e59a`/`e59b`). Entering `EO_INC`, `ld64b x20, [\preg]` loads `[SQ_T0_BASE, SQ_T2_BASE, Z_TRIG(j), Z_ACT+256..1024, SQ_T1_BASE]` (pre-packed in `[x29+512..2431]` / word 7 of `R_PAIR` and `C1BSPLIT` unused words) before 31-insn `SQ_TBL`. `st64b x8, [x22]` latches all 5 banks; 3-block ping-pong uses `SQ_2` words 6..7 (`x29+384`, `x29+3712`) to stream Slice-0/1/2 `Z_ACT` + `Y_VIEW` `F_fast` lines with zero address arithmetic, keeps `-Y E1` live in `(x1, x30)`, hoists `+Y NETS_G` before `ld64b x16, [x11]` (`casp x18, x19, x16, x17` preserving `x22 = x29 + 320` and `x23 = sp - 64 = Y_base + 64` across all `+Y`/`-Y` `NETK` and 18 cold `HH_H` handlers), and exits via `FS_TAIL_EXIT`/`FS_TAIL_EXIT_FT` (`ld64b x4, [x23]`):
   - **`Z_0`/`Z_1` (`FAM 0..119`, `103 + 103 = 206` bits of `z`):** `Z_0(j)` (`FAM 2*j`, `128 TiB`, `64b` bank `w3 = z[255:192]` + `39b` row `w0[38:0] = z[38:0]`, step `1`), `Z_1(j)` (`FAM 2*j+1`, `128 TiB`, `64b` bank `{w2[51:38], w1[63:39], w0[63:39]}` + `39b` row `w1[38:0] = z[102:64]`, step `2^64`). Each 256-B row stores `+0..+127` `(E_0, E_2, O_0, O_1)(z)`, `+128..+159` padding, and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z)), round_fe1(-E_1(z)))` (`2x 4096x tbld_p1_dir_pp/pm + 4096x tbld_fe1`).
   - **`Z2_0`/`Z2_1` (`FAM 120..239`, `102 + 102 = 204` bits of `z^2 * 2^-116`):** `Z2_0(j)` (`FAM 120+2*j`, `64 TiB`, `64b` bank `w6` + `38b` row `w4[37:0]`, step `2^64`), `Z2_1(j)` (`FAM 120+2*j+1`, `64 TiB`, `64b` bank `w7` + `38b` row `w5[37:0]`, step `2^128`), absorbing factor `c6_z2 = 6*2^116 mod p` (`E1_0 = a` in `Z2_0`, built by `2x 4096x tbld_p1_dir_pp/pm + 2048x tbld_o2_fe1_dir`).
   - **Joint `ZZ2_W2` (`FAM 240..299`, `102` residual bits = `50` bits `z` + `52` bits `z^2 * 2^-116`):** `ZZ2_W2(j)` (`FAM 240+j`, `64 TiB`) takes `64b` bank `{w5[63:38], w4[63:38], w2[63:52]}` and `38b` linear row `w2[37:0] = z[165:128]`. Because all 52 `z^2`-scaled bits sit inside the bank latch, `O_2` is constant across every row of a bank (`o2_d = 0`), so `ZZ2_W2(j)` builds via **unified `2x 4096x tbld_p1_dir_pp/pm + 4096x tbld_fe1`** (`K_FE1 = 2,710`).
   - **Carry folds (`k_madd = 5`, `top <= 4`):** `E_0, E_2, O_0, O_1` sum 5 non-canonical terms (`top <= 4`, `w = 5`, `O_2` sums 3 `top <= 2`, `w = 3`) folded in 1 unchecked `madd` each (`E_1` sums 5 128-bit torus pairs with `_FE1_DRIFT = 511/1024 + 5/2^26`, `_FE1_L_ERR = 3071/1024 + 5/2^26`, `WL = 97`), yielding `10` `WLT` drop sites + `SQ_M2_ADD_BAD` + `SQ_FOLD_BAD` (`12` total), 8-regime `128`-mode Lemma V (`D_M = 86,400`, `D_M_MAX = 103,680`, `D_WLT <= 2^-22.4320`).
2. **Packed 48-B `F_fast` + split partial-product 22-instruction `MUL_F128` (`kernels/leaf.s`), `[x29,#0..63]` `st64b x16,[x29]` scratch reuse, `(x1, x30)` `-Y` retention, hoisted `+Y NETS_G` (`casp x18,x19,x16,x17`), & inline zero-`b` `NETK_Z`/`NETK_FS_Z`/`NETK_B0_Z` emission:**
   given 4-limb folded `v in [0, 2^256)` (`E_0, E_2, O_0, O_1, O_2`) and 10 6-limb `F_fast(c)` (`0 <= 2^384*c/p - F_fast(c) <= _EPS_FFAST = 1 + 7/2^19`, slots `128..576` read via 8 64-B `ld64b`s), 22-insn `MUL_F128` computes the 128-bit torus approximation `(oH, oL)` (`c_L <= 7`, `_MUL_RH128 = 7 + MUL_RL_MAX/2^64`, `MUL_RL_MAX < 8 + 2^-16`, `WH = 87, WL = 97, NWIN = 1,116, D_LAB_SYM <= 2^-10.6364`). Each `EO_INC_BODY` spills Pass 1 `(F_E, bF_E)` into `[x29, #0..31]` via `st64b x16, [x29]`, retains `-Y`'s `E_1` pair in `(x1, x30)`, hoists `+Y NETS_G` before `ld64b x16, [x11]` (`[x29, #448..#511]`) and emits all 6 leaves directly via inline `NETK_Z`/`NETK_FS_Z`/`NETK_B0_Z` + `EM_J`/`EM_D_TO` (`casp x18, x19, x16, x17`, zero per-leaf `EB` writes).
3. **Sub-banked `K_S = 54` (`N_BANK = 2^68`, `WK6_7 = (102,)*7`) 12-FAM joint-packed `K = 6` sextic/quartic `K6_32`/`K6_8` (`FWD60_ONE`, 10x/Y `K6_PREP_HI_LATCH_60`, `RA`+`st64b` `SPLIT3_BODY`), inlined direct-`B` lock-free `WORDS` (`YALLOC_B_BODY` + hoisted `SQ_TBL` bases + `EXPAND_K6_INPLACE`), & single-`fe_inv` 1,024-sub-slice direct `B -> YVIEW` archive (`card54_y = 64`/chain):**
   12 compact 64-PiB `K = 6` families (`FAM 300..311`): `7` slice-independent `2,048-B` 40-col `K6_32` banks (`FAM 300..306`, uniform `WK6_7 = (102,)*7` at `R = 45`, `57`-bit latches, `20x tbld_p1_dir_pp/pm` `K = 22,934`, `<= 3,200 + (2533617603770901555/12608099835707392)*n` insns/bank, paired with `2-MiB` `sub_fwd_const` at `G34 + 0x8000000`, `FWD_CONST_INIT = 2,097,152`, `XTBLD_PRIV = 0`) and `5` `512-B` 10-col `K6_8` banks (`FAM 307..311`, `(103x2, 102x3)` at `R = 47`, `5x tbld_p1_dir_pp/pm` `K = 36,406`, `<= 800 + (16059808693937057955/320230562566504448)*n` insns/bank). `FWD60_ONE` (`1,635` insns/`Y`) evaluates `Q_0..Q_9` via `10 * LKFOLD4`. `K6_PREP_HI_LATCH_60` loads `(inv_acc[0..3], fwd_acc_ptr, T_LATCH+2432)` from `[x29, #192..239]`, hoists the `K6` `st64b x16, [x13]` latch before 10x `PAIR7C_I`/`PAIR7C` (`FDX_U` on `inv(Q_0..Q_9)`), piggybacks `Y_id` (`x20`) from `R_PAIR_YID` into `[x29, #456]`, reads `R_0..R_29` via `G34_SCRATCH_K6 + 2432` + `R_PAIR_CORE`, and feeds `SPLIT3_BODY` + `C1BSPLIT_BDAY_POSTFS`/`C1BSPLIT_BDAY_X3` to produce `z_0..z_59`.
   `secp_fe.s` uses branchless middle-`m` 6-table `SQ_TBL` canonical squaring `SQR_TBL_CAN_BODY_H` (`49` insns, `st64b x10, [\sq0]` + `SQ_M2/M0/M1/SQ_0/1/2` loads, scaling `2^-116*z^2` by `2^116` mod `p`: `fe_sqr_r = 52`, `fe_sqr_f = 56`) and wrap-free non-canonical `[0, 2^256)` squaring `SQR_TBL_NC_BODY_H` (`47` insns -> `fe_sqr1_nc_h = 48`) + `REDC_NC_OUT` (`26` insns), hoisting `SQ_T0_BASE` across register-in/out `fe_inv` (`INV = 13,981`, saving/restoring callee registers) and `ybwd_chain` (plus outlined mining `ybwd_chain_m`; `14`-insn `FADD_CAN`, `fe_mul_f = 99`, `fe_mul_r = 95`, `fe_mul_r_nc = 92`, `19`-insn `BETA_TBL_LOOKUP_HOT`). In `WORDS`, inlined `YALLOC_B_BODY` (`23` insns/`Y`) runs `dsb sy`, latches `B_LATCH`, performs lock-free AXI5 `LDADD #1` on `B_META_AP`, branchlessly clamps bit-63 saturation (`<= 2^44 * 524,271 < 2^63`, unconditionally wrap-free) to `G_YDROP`, stamps `w3`, and writes all 38 live `64-B` lines of the `4,096-B` `Y_VIEW` record (`[0..639]` and `[768..2559]`, incl. `[0..63]` `C7` ptrs, `[64..127]` `A(Y)` + `G34_SCRATCH_K6+256`, `[128..639]` `F_fast` + `Y_VIEW+576` + `G34_SCRATCH_K6+448`, `5x` `A^6`, and `EXPAND_K6_INPLACE`) directly into `[x8]`, executing exact input-independent counts `WORDS_LIVE = 1,230` (`YR_WORDS_NEW = 1,239` incl. `t_words` wrapper), `YR_FIX = 13,991`, `YR_BLK = 55,473` (ordinary), and `YR_BLK_MINE = 17,133` (mining). After `yproduce_group` runs `dsb sy`, `yowner_round` and `yaccept_scalar` forward `(owner_sub_base, bank_slot, k)` over 4-page `16-KiB` ERG-isolated blocks to `yconsume`/`ychunk`, which sweeps all `N_SUB = 1,024` sub-banks through sealed `YVIEW` (`38 TiB`), caps arrivals at `B_CAP = 2^25 - 1`, closes chunks before `CH = 2^21` (`#chunks <= 31`, `E[#chunks] < 2 = CHK`), stores `Q_ACC[sub]` inside disjoint `4-GiB` slots of `4-TiB` `EB`, runs ONE `fe_inv` per chunk, reloads 30 quartic `R_q` constants (`960 B`) into `G34_SCRATCH_K6 + 2432`, and unwinds `bwd` in LIFO order (`card54_y = 64`/ch, `Y_TRANSPORT = 0`, `SUB_OVERHEAD = 257`, `CHUNK_FIXED = 14,333`). One-time `pointer_init.s:xframe_init` (`731` dynamic insns once per `G`, `85` static insns) populates `G34_SCRATCH_K6[+240..+255, +464..+503]`, the 60 per-`X_j` aperture lines, the 30 `C1BSPLIT` pointer lines at `+512..+2431`, and the ping-pong `Z_ACT` pointer lines at `+3712..+3839`.

### 3.2 Direct Lock-Free `G -> H` `CASP`, Half-Zeroed `HH_INLINE` + 7-Insn `SWP` `HH_OVF` `ovf_scan`, and Direct `H <-> G` Protocol

- **172-bit `(23, 17, 20, 20)` bucket-resolved labels (`p44`, `MH_A = 23`, `MH_B = 17`, `KEYBITS = 86`) and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `bkt = (~p[61:25], ~p[23:17])` via `bic \s, x21, \p, lsr #13` (`x21 = 0x7101_ffff_ffff_f7f0`, bit 11 = `0`, skipping `p[24]`, 44b `HH_INLINE` slot index merging 4 macro-strips `p[63:62]` x 2 micro-strips `p[24]` inside `512-TiB/H` half-zeroed `HH_INLINE` at `0x7100...` where even 2-KiB granules hold `128` 16-B `(w2, w3)` `CASP` slots and odd 2-KiB granules at `+2048` hold `q`, `HB = 44`), `q[63:23] = H_hat(v)[63:23]` (41b, `x20 = 1 << 23` in `ovf_scan0`), with 39-bit `HH_OVF` (`[0x7000..., 0x7000_1000...)`, `16 TiB/H` total / `8 TiB/H` zeroed, `HB_OVF = 39`, `_OVF_GROUPS = 32`, `_SIBS = 31`). Fused `bwd` sets **bit 0** of `w2` (`orr x3, x3, #1`)
  so `(w2, w3)` is strictly nonzero even at `g = 0, k = 1` while holding all 45 bits of `k - 1` (`w2[61:17]`);
  `reqh` extracts `c, m` via `ubfx`/`bfi` (`G_id = (w3[43:0] << 14) | w2[16:3]`) and packs `[1, H_lo, H_hi, w2, w3, reply_va]` (advancing `reply_va` by `16,384` B) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into `REQ_64B` (`REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`) and `sendh` returns all `480` 32-B messages (`15,360` B) for `MX = 60` `X_j` values.
- **48-byte `H_LATCH` `STP` + 3-zone `+-1 MiB` `.text` `EM_J`/`EM_D_TO`/`HH_H`/`HH_HL` (`leaf.s`) and 1984x+62 compacted 7-insn `SWP` `HH_OVF` `ovf_scan` (`route.s`):**
  hot `CASP` emission takes `EMIT = 5` insns/leaf (`stp` into 48-B `H_LATCH` at `[x20]` + `bic \s, x21, \p, lsr #13` with `x21 = 0x7101_ffff_ffff_f7f0` / `casp x18, x19, x16, x17, [\s]` / `cbnz x18, \zlbl` + `str \q, [\s, #2048]` for `EM_J`, or `stp` + `bic/casp/cbz x18, \tgt` with deferred `str \q, [\s, #2048]` at `\tgt` for `EM_D_TO`). Because `str \q, [\s, #2048]` writes into the unzeroed odd 2-KiB half while `HH_OVF` is completely disjoint and zero-initialized, `P_DANGER_P0 = P_DANGER_X8 = 0`, `OVF_FA_GUARD = 0`.
  Cold `CASP` hit writes `stp x16, x17, [x18]; stp \q, \s, [x18, #16]` (loading `[H_OVF_CUR, #32]` from `[x29, #240]`) via 18 cold handlers/inc (`HH_H` `6`, `HH_HL` `5`; `+4/+5/+6` delta across `2,160` handlers: `202` at `4`, `1,838` at `5`, `120` at `6`, `+1` sat) in 3-zone `+-1 MiB` `.text` (`22` `9`-insn `bwd_done`, `40` `fs_bor_*`, `18` `shx_fix_*`, `k6prep_r2_fix`). Exhaustive 3-color DFS across `2Y_loop`/`2Y_exit`/`1Y_b_loop`/`1Y_b_exit` + `2,160 hh_*` certifies acyclicity, pure 1D `PJ_BASE = 4/3` across `720/720` leaves, and 1D-safe `H_HIT_DELTA_CROSS = 5359/1080` (`H_HIT_DELTA = 6` on same-group & `W_DET_MAX`). End-of-group 1984x+62 `ovf_scan` (`OVF_SCAN_REC = 13921/1984`, `OVF_SCAN_GRP = 190`, `x20 = 1 << 23` checking 41-bit `q[63:23]`) reads `(q, s)`, compares against `[s, #2048]` (`OVF_INL_HIT = 9`), masks `and x10, x8, x16` into 39-bit `HH_OVF`, and runs `swp x24, x11, [x10]` + `cbnz x11, ovf_chain_\idx`, giving exact arrival chain work `w_chain(1) = 0`, `w_chain(2) = 6`, `w_chain(k) = 5*(k - 1) + 2` (`k >= 3`), whose cumulative potential `h_2(m) = 6*C(m, 2) - W_tot(m)` is non-decreasing (`c1_ovf_chain_cum`) with `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6`, `OVF_VER = 8`, `OVF_LS1 = 13`, universal `KB_172`, and sibling-pair Abel expansion `C(sum_j O(m_j), 2) <= sum_j C(m_j, 3) + sum_{i<j} C(m_i, 2)*C(m_j, 2)` (`lemmas.md` Section 4.3).
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^248` (`K_MINE_FILT = 8`, `XEMIT_SKIP = 7`, `NBATCH_MINE = 34,918,400,000`) and emits 171 bits `A[247:77]` (`XEMIT_EMIT_EXTRA = 11`) into `R2_OVERFLOW` (`P_FS_BORROW = (4/3)*P_A_SMALL_HI <= 0.00520834`); `ovf_scan_p0` (`6 / 7 / 3 / 8`) chains in zeroed `HH_OVF` (`HB_OVF = 39`); `pfilt`/`ptick` (`PF_CAND = 287`) and `psel_global` (`PSEL_POOL = PSEL_STATIC_CEILING = 24,740,672,569,344`) select `K_NEED_MINE = 15,360` pairs (`MU_POOL_LO >= 16,888.079635`, `E_MINE <= 2^117.309724`, `POIS_LT_K <= 2^-102.5218`, `P_TKT_TAIL <= 2^-256`, `P_FAIL_ALL_POOLS <= 2^-50.5538`, `P_MINE_CAPS <= 2^-55.6083`, `P_BAD_X <= 2^-160.4852`); `hh_ovf_clr` (`16`, `6`) and `yhome_reset` (`20`) restore clean `HH_OVF` before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 240*CH = 503,316,480`
  (`K = 6`, `MX = 60`, `FIX_SITES_Y = (SHX=180, FDX=20, FS=30, BLK=10)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.0684`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 120 inc, 0 fixups; 128x unroll + 12-FAM `K6_32`/`K6_8` + `sub_fwd_const` 5x-`A^6` `FWD60_ONE` `10*LKFOLD4`) | `3,298` | `3,298` (`FWD_INC = 104641/3840`, `FWD_FIX = 28`, `fwd(0) = 19`) | `0` |
| Fused `bwd` (2 Ys = 120 inc, 720 leaves, 0 hits, 0 fixups; `2x E60` zero-`b` `cbz`-exit, `MX = 60`, `C0` in `x0`, 3-block ping-pong + `C7` `x3`, `515`-base `EO_INC` w/ middle-`m` 6-table 31-insn `SQ_TBL` + hoisted `+Y NETS_G` + `casp x18,x19,x16,x17`, `2 x 4^720`-path DFS DAG proved) | `[79,736, 81,336]` | `BWD_INC_BASE = 26569/40` (`79707/120`, incl. `EMIT_INC = 30`), `BWD_INC <= 664.2303` + `6*PJ_MEAN` (pure 1D `PJ_BASE = 4/3`, `JPATH = 2`, `FB_FIX = 60`), `BWD_FIX = 32`, `KEY_INC = 0` | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_J`/`EM_D_TO` hot `CASP` emission (`str \q, [\s, #2048]`) | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` `CASP`-hit overflow delta (3-zone `.text` `COLD_Z_CORE`/`HH_H`/`HH_HL` across `2,160` handlers + `22` `9`-insn `bwd_done`, normal/sat) | `4,5,6` (norm) / `+1` (sat) | `H_HIT_DELTA = 6` (worst-case & same-group), 1D-safe `H_HIT_DELTA_CROSS = 5359/1080` + `H_HIT_CROSS_BND`, `+1` sat in `W_DET_MAX` | `>= 0` |
| `ovf_scan` marginal (1984 vs 3968 recs, 1984x 32-chunk + 62-rec tail compacted 7-insn `SWP` `HH_OVF` `OVF_REC`, `x20 = 1 << 23`) | `13921/1984` (`7.016633`) | `OVF_SCAN_REC = 13921/1984` (`OVF_SCAN_GRP = 190`) | `0` |
| `ovf_chain` visit / FA guard / `p`-check / emit / `OVF_IH` (`SWP` `HH_OVF`, `NX_OVF_BASE - 8`, `L=1..3: 6/18/35`) | `6 (+12,+17) / 0 / <=8 / <=13 / 9` | `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6` (monotone cumulative), `OVF_FA_GUARD = 0`, `OVF_VER = 8`, `OVF_LS1 = 13`, `OVF_INL_HIT = 9` | `>= 0` |
| Phase-0 `A(X)<2^248` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` (rec / visit / ver / emit) & `hh_ovf_clr` (per rec) | `6 / 7 / 3 / 8` & `6` | `OVF_P0_REC = 6`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 8`, `HH_OVF_CLR_REC = 6` (`HH_OVF_CLR_FIX = 16`) | `0` |
| `zero16384` pass (`2x Z8192`: 16,384 `DC ZVA` at 4-KiB stride, 32 MiB zeroed / 64 MiB span) | `32,770` | `ZERO_PASS = 32,770` (`ZW = 4,194,304`) | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^22`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^23`) | `<= 24,740,672,569,344` (static) | `PSEL_POOL = PSEL_STATIC_CEILING = 24,740,672,569,344` | `0` |
| `secp_fe.s` (`fe_sqr_r` / `fe_sqr_f` / `fe_sqr1_nc_h` / looped `fe_inv` / direct-`B` `WORDS` / ordinary `yround` / outlined mining `yround`) | `52` / `56` / `48` / `13,981` / `1,239` / `13,991 + 55,473*c` / `13,991 + 17,133*c` | `INV = 13,981`, `YR_WORDS_NEW = 1,239`, `YR_FIX = 13,991`, `YR_BLK = 55,473`, `YR_BLK_MINE = 17,133` | `0` |
| `ystage.s` + `ytransport.s` direct-`B` `YALLOC_B_BODY` (`23` inlined) + 1,024-sub-slice `yconsume`/`ychunk` (15-pair quartic reload/sub, `192` drv/sub, `<= 292` drv/extra chunk) | `64`/ch; `192`/sub; `292`/chunk | `card54_y = 64`/ch, `SUB_OVERHEAD = FB_FIX + 197 = 257`, `CHUNK_FIXED = 14,333` (`Y_TRANSPORT = 0`) | `>= 0` |
| `pointer_init.s:xframe_init` (one-time per `G`, `85` static insns) + `2-MiB` `sub_fwd_const` boot init | `731` | `XFRAME_INIT = 731`, `FWD_CONST_INIT = 2,097,152` | `>= 0` |
| `Z_0`/`Z_1` & `ZZ2_W2` (`2x 4096x tbld_p1_dir + unified 4096x tbld_fe1`) & `Z2_0`/`Z2_1` (`2x 4096x tbld_p1_dir + 2048x tbld_o2_fe1_dir`, `E_Z_CARRY = 0`) | `<= 394 + 26.4412*n` (`Z_0/1`); `<= 394 + 26.5548*n` (`ZZ2_W2`); `<= 500 + 30.9021*n` (`Z2_0/1`) | Exact deterministic rationals in `T_SPEC`, `E_Z_CARRY = 0` | `>= 0` |
| `20x 4096x tbld_p1_dir` (`K6_32`, `K = 22,934`) & `5x 4096x tbld_p1_dir` (`K6_8`, `K = 36,406`) | `<= 3,200 + 200.9516*n`; `<= 800 + 50.1508*n` | `3,200 + (2533617603770901555/12608099835707392)*n`; `800 + (16059808693937057955/320230562566504448)*n` | `>= 0` |
| `tbld_sq_dir`/`tbld_sq2_dir` 1024x (`SQ_0..2`), `tbld_sq_m0`/`tbld_sq_m2` 16x (`SQ_M0..2`), & `tbld_beta448` 16x (`BETA_0..2`) | `<= 10.0134/10.0134/8.0146`; `16+(25/8)n`, `20+(49/8)n`; `15+(73/8)n` | Exact deterministic bounds in `T_SPEC` | `>= 0` |
| Full clang-assembled variants (69/69 exit 0) + analytic | `4,911,916 + 262,144 = 5,174,060 B` | `5,242,880 B` (`PROGRAM_BYTES`, `5 MiB`) | `+68,820 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py` and cross-checked in `table_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `SQ_0` (`SQ_T0 + 192`, words 6..7 = `SQ_T1/T2_BASE`) | global (1 copy) | `115` (`R = 50`, `a = z[114:0]`) | 64 | 64 PiB | `1024x tbld_sq_dir`: `671989761/67108864` | `2^65` |
| `SQ_1` (`SQ_T1`, words 4..7 = `0`) | global (1 copy) | `115` (`R = 50`, `b = z[255:141]`) | 64 | 64 PiB | `1024x tbld_sq_dir`: `671989761/67108864` | `2^65` |
| `SQ_2` (`SQ_T2`, pure passive-wire 117b, w6..7 ping-pong) | global (1 copy) | `117` (`R = 50`, `{w1[51], w5[51], s}`) | 64 | 64 PiB | `1024x tbld_sq2_dir`: `17623861256191/2198956146688` | `2^67` |
| `SQ_M0` (`SQ_T0 + 64`, 16-B `m*p_0`) | global (1 copy) | `98` (`R = 52`, `(m, p_0)`) | 16 | 64 PiB | `16x tbld_sq_m0`: `25/8` (`fix 16`) | `2^46` |
| `SQ_M1` (`SQ_T0 + 80`, 16-B `m*p_1`) | global (1 copy) | `94` (`R = 43`, `z[165:72]`) | 16 | 128 TiB | `16x tbld_sq_m0`: `25/8` (`fix 16`) | `2^51` |
| `SQ_M2` (`SQ_T0 + 0`, w0 = `SQ_T0_BASE+192`) | global (1 copy) | `116` (`R = 50`, `(m, p_2)`) | 64 | 64 PiB | `16x tbld_sq_m2`: `49/8` (`fix 20`) | `2^66` |
| `BETA_0` (`BETA_T0`, pre-biased `-3*2^45`, w7=`BETA_T1`) | global (1 copy) | `86` (`R = 46`, bank `v[85:46]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^40` |
| `BETA_1` (`BETA_T1` `[0x7a20..., 0x7a30...)`) | global (1 copy) | `85` (`R = 46`, bank `v[170:132]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `BETA_2` (`BETA_T2` `[0x7a40..., 0x7a50...)`) | global (1 copy) | `85` (`R = 46`, bank `v[255:217]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `Z_0` (60 x `X_j`, `FAM 2*j` in `0..118`) | per-pool (`512`) | `103` (`R = 39`, 1D `z[38:0]`) | 256 | 128 TiB | `2*tbld_p1_dir + 4096x tbld_fe1`: `5209408826490257/197018739802112` | `60 * 2^73` |
| `Z_1` (60 x `X_j`, `FAM 2*j+1` in `1..119`) | per-pool (`512`) | `103` (`R = 39`, 1D `z[102:64]`) | 256 | 128 TiB | `2*tbld_p1_dir + 4096x tbld_fe1`: `5209408826490257/197018739802112` | `60 * 2^73` |
| `Z2_0` (60 x `X_j`, `FAM 120+2*j` in `120..238`) | per-pool (`512`) | `102` (`R = 38`, 1D `z^2 * 2^-116`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `703888836967544709/22778066996559872` | `60 * 2^73` |
| `Z2_1` (60 x `X_j`, `FAM 120+2*j+1` in `121..239`) | per-pool (`512`) | `102` (`R = 38`, 1D `z^2 * 2^-116`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `703888836967544709/22778066996559872` | `60 * 2^73` |
| `ZZ2_W2` (60 x `X_j`, `FAM 240+j` in `240..299`) | per-pool (`512`) | `102` (`50+52`, `R = 38`, `o2_d = 0`) | 256 | 64 TiB | `2*tbld_p1_dir + unified 4096x tbld_fe1`: `2768263136827667/104247446208512` | `60 * 2^73` |
| `K6_32` (`FAM 300..306`, 40-col joint `B_lo/A^2/A^3`) | per-pool (`512`) | `102x7` (`R = 45`, `57b` latch) | 2048 | 64 PiB | `20*tbld_p1_dir` (`K=22934`): `2533617603770901555/12608099835707392` | `7 * 2^66` |
| `K6_8` (`FAM 307..311`, 10-col joint `A^4/A^5`) | per-pool (`512`) | `103x2, 102x3` (`R = 47`, `56/55b` latch) | 512 | 64 PiB | `5*tbld_p1_dir` (`K=36406`): `16059808693937057955/320230562566504448` | `7 * 2^64` |

Total endpoints: `N_T_Z128 = 120 * 2^73`, `N_T_Z64 = 180 * 2^73`, `N_T_64P = 645,636,042,579,834,306,560`,
`N_T_SQ_ALL = 2^65 + 2^65 + 2^67 + 2^46 + 2^51 + 2^66 = 295,150,227,347,910,688,768`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`,
`N_T = 2,834,360,675,993,913,896,468,480` (`<= 2^81.2293`). All 312 `FAM` ids plus global `SQ_0..2`/`SQ_M0..2` and `BETA_0..2`
map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md` Section 1).

**Frame words.** One-time `pointer_init.s:xframe_init` (`731` dynamic insns once per `G`, Row 7) writes `[H_OVF_CUR, #32]` at `+240..+255`, `EM_NL_consts[2..6] = [0, 0, H_LATCH, HH_MASK, x29+320]` at `+464..+503`, the 60 x 64-B per-`X_j` aperture lines (`[SQ_T0_BASE, SQ_T2_BASE, Z_TRIG(j), Z_ACT+256..1024, SQ_T1_BASE]`), the 30 `C1BSPLIT` pointer lines at `+512..+2431`, and the ping-pong `Z_ACT` Slice-1/2 pointer lines at `+3712` and `+3776`. Ordinary generators use `4-TiB` `EB = [42 TiB, 46 TiB)` for `1,024` disjoint `4-GiB` `Q_ACC[sub]` slots (controller `g = 2^58` retains base `1,797.625 MiB` for Phase-0 collector arrays). `secp_fe.s:WORDS` (`1,239` insns/`Y` incl. `t_words`) runs inlined `YALLOC_B_BODY` (`23` insns) and writes all 38 live `64-B` lines (`[0..639]` and `[768..2559]`) of the `4,096-B` `Y_VIEW` record directly into `[x8]` (verified across all 33 `yround` frames in `bank_checks.py`).

**Aperture traffic (120 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `Z` (`Z_0/Z_1`) | 120 | 720 |
| `Z2` (`Z2_0/Z2_1`) | 0 | 720 |
| `ZZ2_W2` (joint `W2`) | 0 | 360 |
| `SQ_0..2`/`SQ_M0..2` | 120 | 720 |
| `K=6` (`K6_32`, `K6_8`) | 6 | 330 |
| all | 246 | 2850 |

That is `95/4 = 23.75` aperture loads (`LD64B` / `LDP`) and `246` `ST64B` multi-latch stores (`41/20 = 2.05`/inc). Over the full horizon the apertures serve at most `2^131.0883` loads (avg/endpoint `<= 2^49.8591`). Remainder table `FWD_REM` (128x) and `BWD_FIX = 32`, `BWD_BASE_2Y = 79,707`, `BWD_BASE_1Y = 39,855` (`2x E60`) match all executed 0-..5-`Y` forward runs and bracket all executed 1-..4-`Y` fused backward runs (`bank_checks.py` proving exact `2 x 4^720`-path DAG bounds). A premium of `k` extra insns per aperture load would raise the bound by ~`0.047` bit per unit of `k`.

**Exact deterministic unconditional `UDIV` exact-run-length Dirichlet-stride build and barrier.** `4096x` `tbld_p1_dir_pp`/`pm`, unified `4096x` (`32x128`) `tbld_fe1` (on `Z_0`, `Z_1`, AND `ZZ2_W2`), `2048x` (`16x128`) `tbld_o2_fe1_dir` (on `Z2_0`, `Z2_1`), 1D-Dirichlet `1024x` `tbld_sq_dir`/`tbld_sq2_dir`, `16x` `tbld_sq_m0`/`tbld_sq_m2`, and `16x` `tbld_beta448` build all tables deterministically with `E_Z_CARRY = 0` (`success.md` Section 7.6):
- For every 2D linear pair `(ds, dt)` in `Z_0/1` (`K_Z39 = 5,734`), `Z2_0/1`/`ZZ2_W2` (`K_Z38 = 4,551`), `K6_32` (`K_K6_32 = 22,934`), and `K6_8` (`K_K6_8 = 36,406`), Pigeonhole yields `s in [1, K^2]` with `0 <= ds_eff < p/K` and `|dt_eff| < p/K`. `4096x` (`64x64`) `tbld_p1_dir_pp/pm` (`TBLDP1_DIR_FIX = 160`) obeys the unconditional ceiling `<= 160 + (20481/2048 + 720/K + 1050*K^2/n)*n` insns/pass (`2007394680593199/197018739802112` at `R = 39`, `2134531313976633/208494892417024` at `R = 38`, `20x` `K6_32`, `5x` `K6_8`).
- For `Z_0`/`Z_1` (`R = 39`) AND `ZZ2_W2` (`R = 38`, where `o2_d = 0`), unified `4096x` (`32x128`) 6-insn 2-limb `st64b` `tbld_fe1` (`K_FE1 = 2,710`, `B = 128`, `TBLDFE1_FIX = 74`) gives `<= 74 + (6193/1024 + 1170*K_FE1^2/n)*n` (`416679269377/68719476736` at `R = 39`, `208876672001/34359738368` at `R = 38`), yielding `Z_0`/`Z_1` `<= 394 + (5209408826490257/197018739802112)*n` and `ZZ2_W2` `<= 394 + (2768263136827667/104247446208512)*n`.
- For `Z2_0`/`Z2_1` slice 2 (`R = 38`), `2048x` (`16x128`) `UDIV` `tbld_o2_fe1_dir` (`K_O2 = 2,185`, `K_O2AB = 173`, `B_ab = 32`, `TBLDO2FE1_FIX = 180`) obeys `<= 180 + (10433/1024 + 260/K_O2 + 500*K_O2*K_O2AB^2/2^38)*n = 180 + (313109749325841/30030411333632)*n` (`Z2_0`/`Z2_1` total `<= 500 + (703888836967544709/22778066996559872)*n`). Combined 5-bank drift `3*(127/2710) + 2*(31/173) = 233933/468830 < 511/1024`, preserving `WL = 97`. Coordinator searches cost `DIRICHLET_SEARCH_BOUND = 8,604,017,715,118,080 <= 2^52.9340` inside `COLD_EXPLICIT_BOUND <= 2^113.0066`.
- For global 6-table `SQ` (`SQ_0`/`SQ_1`/`SQ_2` at `R = 50` 64-PiB, `SQ_M0`/`SQ_M1`/`SQ_M2`), 1D-Dirichlet negative-`step2` `1024x` `tbld_sq_dir` (`SQ_0`/`SQ_1`: `B=1, K=K_eff=32768`, `<= 10.0134`/row) and `tbld_sq2_dir` (`SQ_2`: `B=1, K=32768, K_eff=32767`, `m_d >= 2^18`, `<= 8.0146`/row, writing ping-pong pointers in words 6..7) plus `16x` `tbld_sq_m0` (`16 + (25/8)*n`) and `tbld_sq_m2` (`20 + (49/8)*n`, handling H-carries via `csetm`) build exact rows (`SQ_BUILD_TOT <= 2^121.0076`, `c_sq_dir`); `BETA_0/1/2` use `16x` `tbld_beta448` (`<= 2^90.1899`). Row 8 charges all builds (`T_BUILD_ALL <= 2^124.8173`, `~0.1825%` of `E_run`, `E_Z_CARRY = 0`, `XTBLD_PRIV = 0`).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 115,000` power-law groups
(`m_g = floor(Q1GD * (g/115000)^(30/32))`, `q_g in [109,565,248, 242,100,141]`, `Q1GD = 13,440,000,000,000`, `MX = 60`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 60 `RESOLVE_RESERVE = 2^21`, 60 `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 611,144,309,649,021,598,457,516,402` (`log2` rounded upward; `Share` to 0.0001%):

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `5 MiB` `PROGRAM_BYTES`, `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0066`, incl. `DIRICHLET_SEARCH_BOUND <= 2^52.9340` & `COLD_SCHEDULE < 2^43`) | `114.8845` | `~0.0002%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `~0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `113.8113` | `~0.0001%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 60`, `A(X)<2^248` filter `K_MINE_FILT = 8`, `NBATCH_MINE = 34,918,400,000`, outlined `SQ_TBL` `YR_BLK_MINE = 17,133`, `K_NEED_MINE = 15,360`, `TKT_CAP = 2^23`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = PSEL_STATIC_CEILING`, `OVF_P0_REC = 6`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 8`, `HH_OVF_CLR_REC = 6`) | `117.3098` | `~0.0010%` |
| 5 | Phase 1-3 coin scalars | `104.1966` | `~0.0000%` |
| 6 | Selected `X` setup (`MX = 60`) | `80.9069` | `~0.0000%` |
| 7 | One-time `xframe_init` (`731` insns), `2-MiB` `sub_fwd_const` boot init (`FWD_CONST_INIT = 2,097,152`), & headers (`HEADER = 80`) | `79.0006` | `~0.0000%` |
| 8 | Table construction (`K6_32` `K=22934`, `K6_8` `K=36406`, `Z_0/1`/`ZZ2_W2` unified `tbld_fe1` `K=2710`, `Z2_0/1` `tbld_o2_fe1_dir`, 6-table `SQ_0..2`/`SQ_M0..2`, `BETA_0..2`, `N_T*T_NODE`, `T_SQ_BARRIER`, `T_BUILD_BARRIER`, `POOLREG_INIT`) | `124.8173` | `~0.1825%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `~0.0000%` |
| 10 | Single startup home zeroing: half-zeroed `HH_INLINE` (`256 TiB/H` zeroed) + `HH_OVF` (`8 TiB/H` zeroed, `2x Z8192` 4-KiB-stride `DC ZVA`, `32 MiB`/pass) | `126.0445` | `~0.4273%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `~0.0000%` |
| 12 | Leaf gen + direct-`B` `YALLOC_B_BODY` + 1,024-sub-slice `yconsume`/`ychunk` (`128x` `FWD_INC=104641/3840`, `2x E60` zero-`b` `BWD_INC<=664.2303` incl. `EMIT_INC=30`, `SUB_OVERHEAD=257`, `CHUNK_FIXED=14,333`, `card54_y=64`, `YR_BLK=55,473`, `YR_FIX=13,991`, `INV=13,981`) | `133.8224` | `~93.7810%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(180, 20, 30, 10)`, `FIX_EXTRA=(7, 5, 7, 8)`) | `108.3466` | `~0.0000%` |
| 14 | Key canonicalization (pure 1D `PJ_BASE = 4/3`, `JPATH = 2`, zero 2D/4D/5D coupling across all `720/720` leaves, `2 x 4^720`-path DFS DAG) | `127.4509` | `~1.1327%` |
| 15 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3578` | `~4.2475%` |
| 16 | Direct-home 1984x+62 7-insn `SWP` `HH_OVF` `ovf_scan` + `hh_cold` (`3208367/267840` cross + `H_HIT_CROSS_BND`, `25825/1984` same, `PAIRM_L2`/`PHIN_OVF2`/`PHIN_OVF`/`PHIN_OVF4`) + `OVF_CHAIN_VISITS * 6` + `WGG_FIX` | `125.1105` | `~0.2237%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`730*(C0+1)*L_CHAIN/(r-1)`) | `88.9817` | `~0.0000%` |
| 18 | `ovf_inl_hit` + sibling `OVF_VER` checks (`32*ELIST*8 + 4*ELIST*9`, `_OVF_GROUPS = 32`, universal `KB_172`) | `96.9837` | `~0.0000%` |
| 19 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1) = ELIST * 13`, universal `KB_172`) | `92.4943` | `~0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`, schedule-independent 2-branch `M_env` + Bombieri 2-drop 4Q `WLT_PAIR_COEF <= 2^-13.5937`, `PHIN_OVF2`, `D_WLT <= 2^-22.4320`, `KB_172`) | `117.8170` | `~0.0014%` |
| 21 | Candidate resolution (`RESOLVE`: 60 pool `X`s, 60 `2^21` reserves, universal `KB_172`) | `117.0595` | `~0.0008%` |
| 22 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 60*REQ_RESERVE`, direct `H <-> G`, 480-msg 15,360-B reply in 16,384-B slot, universal `KB_172`) | `110.7935` | `~0.0000%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`, 18-ERG `generic.s`) | `114.7900` | `~0.0002%` |
| 24 | Global barriers (stopping-weighted `(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`: `<= 9` `F_{g-1}`-gated barriers per entered group and `<= 13,014` unweighted startup/teardown barriers; `9*G_GROUPS*BARRIER` also in `W_DET_MAX`) | `117.8705` | `~0.0015%` |
| 25 | Phase control | `113.4587` | `~0.0001%` |
| 26 | Final discrete-log output | `20.0000` | `~0.0000%` |
| **Sum** | **`E_run`** | **`133.914998`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.556550`** | **`time_log2 <= 122.590765052192147`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for `F_fast` (`_EPS_FFAST = 1 + 7/2^19`), `MUL_F128` (`c_L <= 7`, `_MUL_RH128 = 7 + MUL_RL_MAX/2^64`, `MUL_RL_MAX < 8 + 2^-16`), `F_E1` (5 banks: 3 unified `tbld_fe1` + 2 `tbld_o2_fe1_dir`, `_FE1_DRIFT = 511/1024 + 5/2^26`, `_FE1_L_ERR = 3071/1024 + 5/2^26`), `_table18()` (exact non-integer `floor(ih[0])` for `i < 2`), `324`-pair averaged `D_LAB_SYM`, 8-strip `KB_C132`, and exact L2 + Stepanov-Schmidt `PAIRM_L2` directly on the executed Even/Odd 6D pipeline (172-bit `(23, 17, 20, 20)` bucket-resolved labels `p44`, `MH_A = 23`, `MH_B = 17`, `KEYBITS = 86`; Phase 0 uses 171-bit):
- `ERRH = [[-55, 31], [-23, 37], [-32, 39]]` (`WH = 87`, `ELO = -55`, `EHI = 37`; per-`(s, i)` `ERRH18`),
- `ERRL = [[-59, 37], [-27, 42], [-34, 46]]` (`WL = 97`; per-`(s, i)` `ERRL18`),
- `NWIN = 1,116`, `D_WJ <= 2^-52.8758`, `D_LAB_SYM <= 2^-10.6364` (`D_LAB_HW_ERR <= 2^-97.3545`, dominating every single-leaf `D_LAB_SINGLE(s) <= 2^-10.9156 <= D_LAB_SYM`, `success.md` Section 7.7), direct 4x2-strip `KB_C132 / KB_BUCKET <= 0.375627` (`c19c_c132`, `S2_OVF_MAX < 0.8162 * 31 * KB_C132^2`, coarse 132-bit same-`u` `c9_kb_132: <= 72 * KB_BUCKET`), and exact L2 + Schmidt `PAIRM_L2 < 1.016145 * 2^-132` (`F4_L2 = 1037/1024`, 4-coordinate `36*B_1^8` `_L2_TERM23 <= 2^-141.8184`, `_L2_BND = 2*(3*D_WJ + max(D_LAB_SINGLE))*KB_C132`, `c19c_l2`),
- Lemma V (`success.md` Section 7.4): all 12 unchecked drop sites (`10` in `WLT` + middle-`m` `SQ_TBL` `W_SQ = (115, 26, 115)` `SQ_M2_ADD_BAD <= 2^-58.8300` and final 4-limb fold `SQ_FOLD_BAD <= 2^-26.4150`), `128` distinct modes (`4 * 32`) and 8-regime pole degrees `(9, 21, 60, 72, 69, 69, 120, 120)`, giving **`D_WLT <= 2^-22.4320`**, **`D_M = 86,400`**, **`D_M_MAX = 103,680`**, and Bombieri 2-drop separation (`_WLT_P_2UP <= 2^-52.9013`) yielding **`WLT_PAIR_COEF <= 2^-13.5937`** and Row 20 **`<= 2^117.8170`**,
- Cap and defect tails at `Q1GD = 13,440,000,000,000` (`MX = 60`, `YROUNDS = 15,887`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `M_G = 32`, `N_POOLS = 512`, `R_POOL = 16`, `K_S = 54`, `SUB_BITS = 10`, `N_SUB = 1,024`, `N_BANK = 2^68`, `G = 115,000`, `G_EXP = 30`, `CAP_H = 2^46 - 1`, `CAP_H_DEF = (22*CAP_H)//32`, `CAND_CAP = 2^36`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`):
  `d_f <= 2^-50.0684`, `d_p2 <= 2^-24.1269`, `d_cl <= 2^-32.6183`, `d_rq <= 2^-25.0717`,
  `d_rl = 0`, `glob <= 2^-22.4371`, giving `lo_run >= 0.999996312764` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md`, `selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all 69 Apple clang 21.0.0 audit units (`encoding-audit.json`), `bank_checks.py` (`fe_sqr_r/f`, `fe_sqr1_nc_h`, looped `fe_inv`, hoisted ordinary + outlined mining `yround`, 33 direct-`B` `Y_VIEW` frames + `YALLOC_B_BODY`, `2 x 4^720`-path DAG + 2,160 cold hit handlers, E2E multi-sub-slice `yconsume -> ychunk -> fwd -> fe_inv -> quartic reload -> bwd` giving `720/720` exact EC leaves, 312-FAM + 6-table `SQ_0..2`/`SQ_M0..2` builder-to-reader `360/360` leaves), `xframe_init`/128x `fwd`/2x `E60` `bwd`, `SQ_TBL` carry drops, 1984x+62 compacted 7-insn `SWP` `HH_OVF` `ovf_scan` (`OVF_CHAIN_VISIT = 6`, `OVF_VER = 8`, `OVF_INL_HIT = 9`, `OVF_LS1 = 13`, sibling rejection), Phase-0 `A < 2^248` kernels, direct `reqh`/`dlvq`/`sendh`, 18-ERG `generic.s`, `pfilt`/`psel_global`/`ptick`, 7 adversarial tests, `2x Z8192` `zero16384`, `table_check.py`, `archive_check.py`, `math_checks.py`, `numeric_check.py`, and 53 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 115,000 power-law group intervals satisfy `m_g = floor(Q1GD * (g/115000)^(30/32))` (`q_g in [109,565,248, 242,100,141]`, `COLD_SCHEDULE = 5,547,015,274,496 < 2^43`);
every group fits in `<= 4` of 32 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `5 MiB` per endpoint (`4,911,916` clang-assembled bytes + `262,144` analytic bytes
= `5,174,060 B <= 5,242,880 B`). The exact cold protocol allowance equals
`COLD_EXPLICIT_BOUND = 10,432,153,869,514,350,179,181,605,254,135,808 <= 2^113.0066`.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources) and `runtime2.json` (`kernels/a64.py` + `experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 offline clang (`Apple clang version 21.0.0`, `-target aarch64-none-elf -march=armv9.6-a+ls64+lse+rng+cmpbr -Wall -Wextra -Werror -c`) assemblies across all 7 kernel templates (`leaf.s`: 874,166 insns; `secp_fe.s`: 56,299 insns; `pointer_init.s`: 85 insns; `ystage.s + ytransport.s`: 1,132 insns; `generic.s + route.s`: 293,282 insns; subtotal `1,224,964` insns = `4,899,856 B`) plus 64 generic role/PE bindings (`201` insns = `804 B` each; 15 additional = `12,060 B`): 69/69 exit 0, `4,911,916 B`/endpoint, zero unassembled deltas. The Python experiment verifies all 7 input, 5 expanded-template, and 64 generic-binding SHA-256 digests and counts against `encoding-audit.json` without invoking clang inside the container.
