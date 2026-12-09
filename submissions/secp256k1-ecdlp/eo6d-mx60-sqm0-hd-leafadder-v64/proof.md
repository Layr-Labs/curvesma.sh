# Even/Odd 6D `MX = 60` + Quarter-Scaled `28`-Insn `SQ_TBL` plus Decoder Adder + `SQ_M0`/`SQ_D` + Bombieri `DEFWLT` & Round-Isolated `PHIN_OVF` (`5 MiB` ROM) on secp256k1 (122.599337201229036)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh
algorithm coins (every `RNDR` read succeeds with an independent uniform 64-bit value), **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO window-base route latches, 2,048-byte
`DC ZVA` granule on `H`, and ARMv8 `LDAXR`+`WFE` monitor-clear wakeups on 2-KiB ERG-isolated Normal Outer-Shareable flag granules with single-sender `ACK` serialization and no unrelated spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.599337201229036` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 30649834300307259/250000000000000`
(`122.599337201229036`). Every claim here rests exclusively on the self-contained proofs, kernels,
and exact-rational certificate in the files of this package.

The concrete scalar AArch64 construction combines the **Even/Odd 6D ring with `c & 511`-invariant GF(32) `0x25` pools (`M_G = 32`, `R_POOL = 16`, `N_POOLS = 512`, `MAX_POOL_GEN = 2^49`, `sigma = (s_hi << 9) | (c' & 511)`), sub-banked 12-FAM slice-independent joint `K = 6` tables (`7`-bank `2,048-B` `K6_32` `WK6_7 = (102,)*7` `R = 45`, `5`-bank `512-B` `K6_8` `(103x2, 102x3)` `R = 47`, `K_S = 54`, `SUB_BITS = 10`, `N_SUB = 1,024`, `N_BANK = 2^68`, `2-MiB` `sub_fwd_const`, `FWD_CONST_INIT = 2,097,152`, `XTBLD_PRIV = 0`), asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`, `312`-`FAM`, `4x`-scaled `z^2` coeffs, `15-KiB` `Z_TRIG` + `1,280-B` `Z_ACT` passive-wire window-base `ST64B` routing + shared Slice-1/2 pointer lines at `[x29,#3712..#3839]` + per-`Y` `K6_PREP_TAIL` pointer cache at `[x29,#384..#447]`, `128-B` `K6` `T_LATCH`), global `(86, 85, 85)` 448-bit `BETA_TBL` (`N_T_BETA = 2^41`, `tbld_beta448 = 15 + (73/8)*n`, `21`-insn `BETA_TBL_LOOKUP`) + `FFAST_STORE_NEG`/`S7` + `64-B` window-base quarter-scaled `SQ_TBL` `W_SQ = (32, 112, 112)` (`fe_sqr_r = 69`, `fe_sqr_f = 73`, `SQR_TBL_NC_BODY_H = 58`, `REDC_NC_OUT = 26`) + looped hoisted `fe_inv` (`INV = 16,786`) + non-canonical `WORDS`/`yfwd`/`ybwd` & outlined mining `ybwd_chain_m` (`YR_WORDS_NEW = 1,288` incl. `23`-insn `YALLOC_B_BODY` + word-7 `R_PAIR` `EXPAND_K6_INPLACE`, `YR_FIX = 16,796`, `YR_BLK = 57,651`, `YR_BLK_MINE = 18,057`), deterministic `UDIV` Dirichlet builders (`4096x` `tbld_p1_dir_pp/pm` `20481/2048` fix `160`, `K_Z39 = 5,734`, `K_Z38 = 4,551`, `K_K6_32 = 22,934`, `K_K6_8 = 36,406`; unified `4096x` `tbld_fe1` `6193/1024` fix `74` `K_FE1 = 2,710` w/ constant `o2_0` in `x8..x11` on `Z_0/1` & `ZZ2_W2`; `2048x` `tbld_o2_fe1_dir` `10433/1024` fix `180` `K_O2 = 2,185`, `K_O2AB = 173` on `Z2_0/1`; `E_Z_CARRY = 0`, `DIRICHLET_SEARCH_BOUND <= 2^52.9340`; 1D-Dirichlet `1024x` `tbld_sq_dir`/`tbld_sq2_dir` on 32-PiB `SQ_0/1/2 <= 2^117.8235`), direct lock-free `G -> B` archive (`B_LATCH`/`B_META_AP` `LDADD #1`, bit-63 `G_YDROP` clamp) + single-`fe_inv` `1,024`-sub-slice direct `B -> YVIEW` (`38 TiB`, `EB = 4 TiB`, `#chunks <= 31`, `CHK = 2`, `SUB_OVERHEAD = 257`, `CHUNK_FIXED = 17,138`, `card54_y = 64`/ch, `Y_TRANSPORT = 0`), 18-ERG `2-KiB` `generic.s`, `2x E60` zero-`b` `cbz`-exit fused `bwd` (20x `PAIR7C`/`I` + `K6_PREP_HI_LATCH_60` + `BWD_R2_PREFIX` + word-7 `R_PAIR` `ld64b x8,[x27]` + `x1`-reusing `SPLIT3_BODY` + even-aligned `C1BSPLIT` 3-word packing + even-aligned `x6,x14,x20` ping-pong `EO_INC_BODY_CORE` w/ `(x3,x1)` `-Y` + `EM_D_TO` deferred `str` inside `NETK_Z`/`FS_Z`/`B0_Z` + 3-insn 2-torus `argmax` `JPATH = 2` + 3-zone `+-1 MiB` `.text` `COLD_Z_CORE`/`HH_H`/`HH_HL` + `22` `9`-insn `bwd_done`, zero per-leaf `EB` writes), packed 48-B `F_fast` + 22-insn `MUL_F128` (`WH = 87`, `WL = 97`, `NWIN = 1,116`), 28-insn quarter-scaled `SQ_TBL` plus two decoder additions (`W_SQ = (32, 112, 112)`, output `z^2/4 mod p`), `k_madd = 5` unchecked `EO_INC` folds (Lemma V `D_M = 259,200`, `D_M_MAX = 311,040`, `D_WLT <= 2^-22.4902`, schedule-independent 2-branch `M_env` + Bombieri 2-drop 4Q `WLT_PAIR_COEF <= 2^-12.5640`, Abel-summed `OVF_CHAIN_VISIT = 5` `DEFWLT <= 2^113.5030`), 172-bit `(23, 19, 20, 20)` direct-`s` Zero-`HH_OVF` chaining (`HB = HB_OVF = 43`, `MH_A = 23`, `KEYBITS = 86`, `CAP_H = 2^46 - 1` + 32-B sink, `CAP_H_DEF = floor(23*CAP_H/32)`, 1984x+62 6-insn `OVF_REC` `OVF_SCAN_REC = 11937/1984`, `OVF_SCAN_GRP = 186`, `OVF_INL_HIT = 9`, `OVF_CHAIN_VISIT = 5`, `OVF_CHAIN_VISIT_DANGER = 6`, `OVF_VER = 0`, `OVF_LS1 = 10`, `KB_172`), power-law stopping (`G_GROUPS = 91,179`, `G_EXP = 29`, `q_g in [128,112,899, 412,415,287]`, `<= 7/32` active banks, `NBAR_ALLOW = 833,620`), and swap-free same-pool `j_1 < j_2` pairs on `MX = 60` `X`/pool** (`YROUNDS = 15,887`, `L_CHAIN = 524,271`, `K_MINE_FILT = 8`, `NBATCH_MINE = 34.9184B`, `K_NEED_MINE = 15,360`, `Q1GD = 12.8896T`, `Q2 = 31,456,260`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256*933*2^39`), **128x `fwd` (`FWD60_ONE = 1,635`, `FWD_INC = 104641/3840`, `FWD_FIX = 28`, `fwd(0) = 19`)**, **2x `E60` fused `bwd` (`BWD_BASE_2Y = 79,857`, `BWD_BASE_1Y = 39,930`, `BWD_INC_BASE = 26619/40` incl. `EMIT_INC = 30`, `BWD_INC <= 667.4803`, `BWD_FIX = 32`, `FB_FIX = 60`, 3-color DFS `2 x 4^720` miss + `2,160` cold hit DAG pure 1D `PJ_BASE = 4/3` across `720/720` leaves, 1D-safe `H_HIT_DELTA_CROSS = 5359/1080`, `bwd + 6*PJ_BASE = 27019/40 + (4/3)*P_A_SMALL_HI`)**, **direct `CASP` (`EMIT = 5`, `H_HIT_DELTA = 6` / `5359/1080` + `H_HIT_CROSS_BND <= 2^111.7803`, 4-strip `KB_C131 <= 0.374809 * KB_BUCKET`, `PAIRM_L2 < 1.013703 * 2^-131` w/ `D_LAB_SYM <= 2^-11.8644`, `CAND_CAP = 2^36`, `K_CORR = 6`, `K_DEF = 2^33`, `K_CLN = 2,048`, `K_aff <= 256*k_sl` round-isolated `PHIN_OVF2` & `PHIN_OVF` `_OVF2_R_EXTRA <= 2^-17.8262`, `_OVF_R_EXTRA <= 2^-17.8262`)**, and **`2x Z8192` `zero16384` (`32 MiB`/pass)**, priced in exact rationals (`PROGRAM_BYTES = 5 MiB`, `N_T <= 2^81.2292`, `T_BUILD_ALL <= 2^124.7227`, `T_LOADS_INC = 91/4`, `E_MINE <= 2^117.3737`, `PSEL_POOL = PSEL_STATIC_CEILING`, `d_f <= 2^-50.1772`, `d_p2 <= 2^-24.2586`).

All work across every processor is charged: cold initialization (including coordinator Dirichlet stride search `DIRICHLET_SEARCH_BOUND <= 2^52.9340`), Phase-0 `X`-pair mining (`A(X) < 2^248`), table construction across all `N_T` shared banks (`SQ_0..2`, `SQ_M0`, `SQ_D`, `BETA_0..2`, per-pool `Z`/`Z2`/`ZZ2_W2` and `K6_32`/`K6_8`, `XTBLD_PRIV = 0`), two-stage table-build barriers (`T_SQ_BARRIER <= 2^78.242309` + `T_BUILD_BARRIER <= 2^93.1451`), coins, arithmetic, `CASP` emissions, `ovf_scan`, verification, fabric services (`MSG = 256`, `GEN_MUL = 912,688`), wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^116.5357` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,832,750,632,398,214,206,989,145,032,920,306,155,722,592` bytes (`<= 2^140.394991 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132710832092864653400148938538515501006`,
  `p_gate = K_GATE / 2^128 <= 0.390002083545219`.
- Opened-run success lower bound: `lo_run >= 0.999994657604`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^133.923568` instructions (`<= 2^123.957784`
  units, `<= 29.4975` insns per full-horizon leaf at `Q1GD = 12,889,600,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.565122` instructions
  (`<= 2^122.599337201229036` units).

## 1. Lineage and Credits

This submission builds directly on **`6a6bc418`** (`soispoke`, `122.619910629312268`), **`ce3a21ca`** (`grittygrease`, `122.627459195697085`), **`d6deed45`** (`aburan28`, `122.635071263289`), **`c6cf7033`** (`grittygrease`, `122.635071277336`), **`0d7e19c3`** (`soispoke`, `122.664535263989`), **`9849af69`** (`soispoke`, `122.670345016933`), **`1d5b999c`** (`grittygrease`, `122.670593984305`), and the full lineage in `dependencies.json` (`9fc3fa49` back to `9eedf288`). Public status and earlier scores do not serve as mathematical premises.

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
2. **AArch64 ISA extensions** (verified by `kernels/a64.py` with all 69 current AArch64 templates and generic bindings independently assembled by Apple Clang and the inherited LLVM audit used for source lineage): base AArch64 scalar integer instructions (including `UBFIZ`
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
   Using the same passive-wire base-window concatenation primitive as `B_LATCH -> YVIEW` (zero address ALU and zero auto-increment; the leaf-only 113-bit adder is charged separately), `G` maps compact local windows `Z_TRIG` (`[0x0900..., 0x0900...3c00)`, `15 KiB`, `60 x 256 B`), `Z_ACT` (`[0x0900...4000, 0x0900...4500)`, `1,280 B`, `5 x 256 B`), `SQ_T0/1/2` (`64 B` each at `0x7400...`/`0x7600...`/`0x7800...`), and `BETA_T0/1/2` (`64 B` each at `0x7a00...`/`0x7a20...`/`0x7a40...`), alongside `128-B` `K6` `T_LATCH` (`[0x0c00...09c0, 0x0c00...0a40)` for `FAM 300..311` + 4 zero-pad tail words) and the 12 64-PiB `K = 6` apertures `T_FWD_APERTURE` (`[0xf800..., 0xfa00...)`), `K6_AP_A` (`[0x0100..., 0x0800...)`), and `K6_AP_C` (`[0x0d00..., 0x1000...)`). One `ST64B` at `Z_TRIG(j)` passively wires all 512 bits of `(w0..w7)` into the `65-B` active 5-bank `(j, bank[0..4], row[0..4])` latch; one `ST64B` at `SQ_T0_BASE` or its leaf-only alias latches `43-B` `(bank_sq0..2, row_sq0..2)`; one `ST64B` at `BETA_T0_BASE` passively wires 256-bit `v` into `32-B` `(bank_beta0..2, row_beta0..2)`. Combined with `96-B` `K6` `T_LATCH`, `8-B` `SQ_M0`, `8-B` `z3`, `11-B` `H_LATCH`, `12-B` `B_LATCH`, and `2-B` `POOLREG`, `G`'s total active local latch state is `277 B` (all counted in `FABRIC_BYTES`).
   `[0x0c00...0a40, 0x0c00...0a50)` (`B_LATCH`, `16 B/G`) latches `(owner_sub, bank_slot)` (decoding uniquely to 68-bit role-`B` bank `(owner_sub << 5) | bank in [0, 2^68)` and slot `slot in [0, 2^26)`) to target `B_DATA[slot]` at `YVIEW` (`38 TiB`) and `B_META[slot]` at `B_META_AP` (`[0x0c00...0a80, 0x0c00...0a90)`, `16 B/G`, AXI5 `LDADD #1` + `LDP`).
   There are `N_T = 2,834,157,759,486,934,533,537,792` (`<= 2^81.2292`) passive table banks (`N_T_Z128 = 120 * 2^73` 128-TiB `Z_0`/`Z_1`, `N_T_Z64 = 180 * 2^73` 64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`, `N_T_64P = 645,636,042,579,834,306,560` 64-PiB `K6_32`/`K6_8`, `N_T_SQ0 = 2^64` 32-PiB `SQ_0`, `N_T_SQ1 = 2^64` 32-PiB `SQ_1`, `N_T_SQ2 = 2^64` 32-PiB `SQ_2`, `N_T_SQM0 = 2^64` singleton `SQ_M0`, `N_T_SQD = 2^64` 64-GiB `SQ_D`, and `N_T_BETA = 2^40 + 2^39 + 2^39 = 2^41` 4-PiB `BETA_0`/`BETA_1`/`BETA_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`tbld_p1_dir_pp`/`tbld_p1_dir_pm`/`tbld_fe1`/`tbld_o2_fe1_dir`/`tbld_sq_dir`/`tbld_sq2_dir`/`tbld_beta448`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and two-stage barriers (`T_SQ_BARRIER` for pre-Phase-0 global `SQ_0..2`/`SQ_M0`/`SQ_D`/`BETA_0..2`, `T_BUILD_BARRIER` for post-Phase-0 `FAM 0..311`). Reads are priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; 20 non-RAM decode aliases `POOLREG`,
`YVIEW`, `K6_AP_A`, `Z_TRIG_APERTURE` (`15 KiB`), `Z_ACT_APERTURE` (`1,280 B`), `H_LATCH` (48 B), `T_LATCH` (128 B), `B_LATCH` (16 B), `B_META_AP` (16 B), `K6_AP_C`, `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_FWD_APERTURE`, `SQ_T0/1/2_APERTURE` (`64 B` each), and `BETA_T0/1/2_APERTURE` (`64 B` each) are checked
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

**G**: 8,404,992,234,813,855,584 charged bytes per endpoint (`<= 2^62.8660 B`; zero private generator lookup tables and zero local `Y`-staging RAM, `7` backed regions).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x2e0000000000` | 4,398,046,511,104 |
| `CN` | `0x540000000000` | `0x3424601e00000` | 824,934,400,000,000 |
| `CNM` | `0x8000000000000` | `0x8030c7cb00000` | 3,352,166,400,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf5018e9570ff0f20` | 438,247,473,745,696 |

**H**: 5,912,074,050,887,680 charged bytes per endpoint (`<= 2^52.3926 B`; `CAND_CAP = 2^36`, Zero-`HH_OVF`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_INLINE` | `0x7000000000000000` | `0x7001000000000000` | 281,474,976,710,656 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4008010000105000` | 2,252,899,326,382,080 |
| `NX_OVF` | `0xfff4000000000000` | `0xfff8000000000000` | 1,125,899,906,842,624 |
| `R2_OVERFLOW` | `0xfff8000000000000` | `0x10000000000000000` | 2,251,799,813,685,248 |

**T**: `Z_0`/`Z_1` 128-TiB bank (`FAM in 0..119`): `140,737,514,569,728 B` (`T_BYTES`);
`Z2_0`/`Z2_1`/`ZZ2_W2` 64-TiB bank (`FAM in 120..299`): `70,368,770,392,064 B` (`T_64T_BYTES`);
compact 64-PiB `K6_32`/`K6_8` bank (`FAM in 300..311`): `72,057,594,064,142,336 B` (`T_64P_BYTES`);
global `SQ_0` 32-PiB bank (`[0x7400..., 0x7480...)`): `36,028,797,045,178,368 B` (`T_SQ0_BYTES`);
global `SQ_1` 32-PiB bank (`[0x7600..., 0x7680...)`): `36,028,797,045,178,368 B` (`T_SQ1_BYTES`);
global `SQ_2` 32-PiB bank (`[0x7800..., 0x7880...)`): `36,028,797,045,178,368 B` (`T_SQ2_BYTES`);
global `SQ_M0` singleton 16-B bank (`[0x7c00..., +16)`): `26,214,416 B` (`T_SQM0_BYTES`, including control and generic memory);
global `SQ_D` 64-GiB bank (`[0x7d00..., +2^36)`): `68,745,691,136 B` (`T_SQD_BYTES`, including control and generic memory);
global `BETA_0`/`BETA_1`/`BETA_2` 4-PiB banks (`[0x7a00..., 0x7a10...)`, `[0x7a20..., 0x7a30...)`, `[0x7a40..., 0x7a50...)`): `4,503,599,653,584,896 B` (`T_BETA0_BYTES`).
All 312 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0_MEM_REGIONS`, `T_SQ1_MEM_REGIONS`, `T_SQ2_MEM_REGIONS`, `T_SQM0_MEM_REGIONS`, `T_SQD_MEM_REGIONS`, `T_BETA0_MEM_REGIONS`, `T_BETA1_MEM_REGIONS`, `T_BETA2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^68`
sub-banked archive banks `B`, `N_T_Z128 = 120 * 2^73` (128-TiB `Z_0`/`Z_1`), `N_T_Z64 = 180 * 2^73` (64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`),
`N_T_64P = 645,636,042,579,834,306,560` (64-PiB `K6_32`/`K6_8`), `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`, `N_T_SQM0 = 2^64`, `N_T_SQD = 2^64`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`
(`N_T = 2,834,157,759,486,934,533,537,792`).
Total peak memory is `1,832,750,632,398,214,206,989,145,032,920,306,155,722,592` bytes (`<= 2^140.394991 < 2^142`,
dominated by `N_HOME * H_BYTES <= 2^140.3926 B`; `N_BANK * B_BYTES <= 2^131.0001 B` `~0.1485%`, total `T` memory is `<= 2^127.9455 B` `~0.0178%`, `FABRIC_BYTES <= 2^108.3351 B`).

## 3. Even/Odd 6D Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Coordinate Ring, `SQ_TBL`, Asymmetric 5-Bank Joint `ZZ2_W2`, `MUL_F128`, and 12-FAM Joint-Packed `K = 6` (`K6_32`/`K6_8`)

All decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 720 real secp256k1 leaves (`2 Y x 60 X x 6` leaves):
0. **Quarter-Scaled `SQ_TBL` (`kernels/leaf.s`, 28 CPU instructions plus two charged decoder additions; runs once per incidence in `EO_INC` while preserving `x22..x27` and `x29`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` into `z = b_0 + 2*m + 2^32*a + 2^144*b` (`b_0 = z[0] in {0, 1}`, `m = z[31:1] < 2^31`, `a = z[143:32] < 2^112`, `b = z[255:144] < 2^112`, `s = a + b < 2^113`), using `(SQ_T0_LEAF_ALIAS, SQ_T2_BASE, SQ_T1_BASE)` pre-loaded in `(x20, x21, x27)` by `EO_INC`:
   - Issues one `st64b x8,[x20]` at the leaf-only alias. The decoder takes `a=z[143:32]`, `b=z[255:144]` from raw words0..3, forms `s=a+b` with a 113-bit two-limb carry chain, and latches the three `(bank,row)` windows and `SQ_M0` key `z0=w0`. This is charged as two scalar AArch64 additions per incidence (`SQ_LEAF_ROUTE_ADD_COST=2`). The physical 64-B `SQ_0` read remains one packet; its response word4 (`x16`) is passively wired `m=z0[31:1]`, replacing `UBFX`. The normal `SQ_T0_BASE` route retains precomputed `s` in words4/5 and its physical SQ0 word4 for `secp_fe.s`. A separate `ldp x1,x17,[x20,#64]` at the leaf alias fetches the two immutable words of `m*z0`, replacing one `mul` and one `umulh`; both transfers are charged, and either architectural load order gives the same row. The three original `LD64B` reads then load `T_0[a,b_0]`, `T_1[b,b_0]`, and `T_2[s]`. After the three `LD64B` reads, the three carry bits give `c = c_1+c_2+c_3 in [0,3]`; `x7 = 2^30+c`. The decoder also latches raw `z3=w3` from the existing `ST64B`, adding 8 B of route state. The final `ldr x7,[x21,x7,lsl #3]` retains the same single physical 8-B read, now from `H_D`: bank key `(m << 33)|(z3 >> 31)`, row `(z3[30:0] << 2)|c`, value `(C0*(2^30+UMULH(m,z3)+c)-m*m) mod 2^64`, with `C0=2^32+977`. This moves the one exact `UMULH(m,z3)` to full precomputation, removing its hot instruction. The low-word fold still outputs `z^2/4 mod p` in `(x15,x12,x13,x14)`. The alias +64/+72 `LDP` still transfers two physical `SQ_M0` words; the `H_D` lookup transfers one physical word. The G-local aperture `[SQ_T2_BASE+2^33,SQ_T2_BASE+2^35)` stays disjoint from the zero-offset `SQ_T2` read; the physical T-local row is `SQ_D_DATA_LO+8*((z3[30:0]<<2)|c)`.
1. **Asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`) w/ passive-wire `(bank, row)` `Z_TRIG`/`Z_ACT` `st64b x8, [x22]`, even-aligned `x6,x14,x20` ping-pong `EO_INC_BODY_CORE`, even-aligned `C1BSPLIT` 3-unused-word packing, `K6_PREP_TAIL` `[x29,#384..#447]` pointer cache, `-Y` retention `(x3, x1)`, `x20`/`x21` `(bE_E + bE_O)` hoisting, & fused zero-`b` `cbz`-exit `EO_INC` (`kernels/leaf.s`, `517` CPU hot base insns/inc plus two decoder additions across all `120/120` incidences under 3-insn 2-torus `argmax`):**
   once per `Y` inside `K6_PREP_TAIL`, `12` instructions populate `[x29, #384..#447]` with `[sp+64, sp+128, x29+3712, sp+192, sp+320, x29+448, sp+384, sp+448]` (and write `sp+256` into word 7 of Slice-1 `[x29, #3712]` and `(sp+384, sp+448)` into words 0..1 of Slice-2 `[x29, #3776]`). Entering `EO_INC`, even-aligned `C1BSPLIT` 3-unused-word packing (`xframe_init` seeds `[x29 + 512 + 64*q + 0/8/56] = (ptr_even, ptr_odd, x29+320)`; `C1BSPLIT_BDAY_POSTFS` spills via `st64b x12, [x25]`) loads the per-`X_j` aperture line directly via `ld64b x20, [x19]` (odd `j`) or `add x0, x29, #320; ld64b x8, [x0]; ld64b x20, [x14]` (even `j`) before 28-insn quarter-scaled `SQ_TBL` plus two decoder additions. One `st64b x8, [x22]` at `Z_TRIG(j)` passively wires all 512 bits of `(z, z^2/4)` into the active 5-bank `(j, bank[0..4], row[0..4])` latch; Slice 0 reads `[x22]..[x26]`, then 3 `ldp`s from `[x29, #384..#431]`, Slice-1 `ld64b x20, [x0]`, and Slice-2 `ld64b x14, [x27]`, leaving `(x3, x1)` holding `-Y`'s `E_E - E_O` torus pair across `+Y` `NETK_Z`/`FS_Z`/`B0_Z` and storing `(bE_E + bE_O)` at `[x29, #496..#511]`:
   - **`Z_0`/`Z_1` (`FAM 0..119`, `103` + `103` = `206` bits of `z`):** `Z_0(j)` (`FAM 2*j`, `128 TiB`, `64b` bank `w3 = z[255:192]` + `39b` row `w0[38:0] = z[38:0]`, step `1`), `Z_1(j)` (`FAM 2*j+1`, `128 TiB`, `64b` bank `{w2[51:38], w1[63:39], w0[63:39]}` + `39b` row `w1[38:0] = z[102:64]`, step `2^64`). Each 256-B row stores `+0..+127` `(E_0, E_2, O_0, O_1)(z)`, `+128..+159` zeroed padding (ignored), and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z)), round_fe1(-E_1(z)))` (built by `2x 4096x tbld_p1_dir_pp/pm + 4096x tbld_fe1`).
   - **`Z2_0`/`Z2_1` (`FAM 120..239`, `102` + `102` = `204` bits of `z^2`):** `Z2_0(j)` (`FAM 120+2*j`, `64 TiB`, `64b` bank `w6 = z^2[255:192]` + `38b` row `w4[37:0] = z^2[101:64]`, step `2^64`), `Z2_1(j)` (`FAM 120+2*j+1`, `64 TiB`, `64b` bank `w7 = z^2[63:0]` + `38b` row `w5[37:0] = z^2[165:128]`, step `2^128`). Each 256-B row stores `+0..+159` `(E_0, E_2, O_0, O_1, O_2)(z^2)` and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z^2)), round_fe1(-E_1(z^2)))` (`E1_0 = a` folded into `Z2_0`, built by `2x 4096x tbld_p1_dir_pp/pm + 2048x tbld_o2_fe1_dir`).
   - **Joint `ZZ2_W2` (`FAM 240..299`, `102` residual bits = `50` bits `z[191:180] U z[165:128]` + `52` bits `z^2[191:166] U z^2[127:102]`):** `ZZ2_W2(j)` (`FAM 240+j`, `64 TiB`) takes `64b` bank `{w5[63:38], w4[63:38], w2[63:52]}` and `38b` linear row `w2[37:0] = z[165:128]`. Because all 52 `z^2` bits sit inside the bank latch, `z^2` (and `O_2`) is constant across every row of a bank (`o2_d = 0`), so `ZZ2_W2(j)` is **1D linear in `r`** with step `cZ * 2^128` and builds via unified `2x 4096x tbld_p1_dir_pp/pm + 4096x tbld_fe1` (loading constant 4-word `o2_0` from `desc + 192` into `x8..x11` with `fa, fb` in `x2, x3`, `TBLDFE1_FIX = 74`).
   - **Carry folds (`k_madd = 5`, `top <= 4`):** each of `E_0, E_2, O_0, O_1` sums 5 non-canonical 5-bank terms (`top <= 4`, `w = 5`, while `O_2` sums 3 terms `top <= 2`, `w = 3`) folded in 1 unchecked `madd` instruction each (and `E_1` sums 5 128-bit torus pairs built from 2-limb Dirichlet torus recurrences with zero modular fold, giving `_FE1_DRIFT = 511/1024 + 5/2^26`, `_FE1_L_ERR = 3071/1024 + 5/2^26`, `WL = 97`), yielding `10` `WLT` drop sites (including `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_U`) + `SQ_MADD_BAD` + `SQ_ADC_BAD`, 8-regime `384`-mode Lemma V (average `D_M = 259,200`, max `D_M_MAX = 311,040`, `D_WLT <= 2^-22.4902`).
2. **Packed 48-B `F_fast` + split partial-product 22-instruction `MUL_F128` (`kernels/leaf.s`), `[x29,#0..63]` `st64b x14,[x29]` scratch reuse, `(x3, x1)` `-Y` retention, `(x20, x21)` `(bE_E + bE_O)` hoisting, & inline zero-`b` `NETK_Z`/`NETK_FS_Z`/`NETK_B0_Z` emission:**
   given a 4-limb (256-bit) folded residue `v = (v_0..v_3) in [0, 2^256)` (`E_0, E_2, O_0, O_1, O_2`) and 10 6-limb (384-bit) precomputed `F_fast(c)` (`0 <= 2^384*c/p - F_fast(c) <= _EPS_FFAST = 1 + 7/2^19` across `FFAST_STORE`, `FFAST_STORE_NEG`, `BETA_TBL_STORE`, and biased `FFAST_STORE_NEG_S7` Slot-6 subtraction `F_448_s7(-y) - B_448(y)` on `[1, 2^256) \ {p}`, since `7` is QNR mod `p` and `-7` is non-cube mod `p` so `b, y_Y != 0` on all affine points of secp256k1) constants (`b, beta*b, b^2, beta*b^2, -b*y_Y, beta*b*y_Y, beta^2*y_Y, -y_Y, -b^2*y_Y, beta*b^2*y_Y`) packed at 48-B stride across the first nine slots with 16-B alignment padding before the tenth (`constant-start offsets 128, 176, 224, 272, 320, 368, 416, 464, 512, 576`) and read via `3 + 3 + 2 = 8` 64-B-aligned `ld64b` loads from `Y_VIEW` (`load offsets 128, 192, 256, 320, 384, 448, 512, 576`), split partial-product `MUL_F128` (`MUL_F128`, `MUL_F128_LH/AT8/LO2/HI4/LO4/HI2`) computes the 22-instruction bounded-error 128-bit torus approximation `(oH, oL)` to `2^128 * frac(c * v / p)` (11 insns for `oH`, 11 insns for `oL`; exact 128-bit carry `c_L <= 7` from 8 unsigned 64-bit low summands giving `_MUL_RH128 = 7 + MUL_RL_MAX/2^64` and `0 <= R_L - oL <= MUL_RL_MAX < 8 + 2^-16`, plus exact non-integer `floor(ih[0])` for `i < 2` in `_table18`, proved in `lemmas.md` Section 4.1 and verified in `math_checks.py`, yielding `WH = 87, WL = 97, NWIN = 1,116, D_LAB_SYM <= 2^-11.8644`). Each `EO_INC_BODY` spills Pass 1 `(F_E, bF_E)` into `[x29, #0..31]` via a single `st64b x14, [x29]`, combines the even and odd torus products with the pre-summed `F_E1` pair, retains `-Y`'s `(E_E - E_O)` directly in `(x3, x1)` and stores `(bE_E + bE_O)` at `[x29, #496..#511]`, loads all 8 words `[w2|1, w3, 0, 0, H_LATCH, HH_MASK, bE_E+bE_O_lo, bE_E+bE_O_hi]` into `x14..x21` via `ld64b x14, [x5]` (`x5 = x29 + 448` pre-loaded at `[x29, #424]`), and emits all 6 leaves directly via inline `NETK_Z`/`NETK_FS_Z`/`NETK_B0_Z` + `EM_J`/`EM_D_TO` (direct inline emission with zero per-leaf `EB` writes).
3. **Sub-banked `K_S = 54` (`N_BANK = 2^68`, `WK6_7 = (102,)*7`) 12-FAM joint-packed `K = 6` sextic/quartic `K6_32`/`K6_8` (`FWD60_ONE`, 10x/Y `K6_PREP_HI_LATCH_60`, `RA`+`st64b` `SPLIT3_BODY`), inlined direct-`B` lock-free `WORDS` (`YALLOC_B_BODY` + hoisted `SQ_TBL` bases + `EXPAND_K6_INPLACE`), & single-`fe_inv` 1,024-sub-slice direct `B -> YVIEW` archive (`card54_y = 64`/chain):**
   12 compact 64-PiB `K = 6` families (`FAM 300..311`): `7` slice-independent `2,048-B` 40-col `K6_32` banks (`FAM 300..306`, uniform `WK6_7 = (102,)*7` at `R = 45`, `57`-bit latches, packing `B_lo = b^3 mod 2^202`, `A^2`, and `A^3` with cross-power tails in `FAM 301` and `FAM 304`, built by `20x tbld_p1_dir_pp/pm` `K = 22,934`, `4096x` UDIV exact-run-length at exact deterministic `<= 3,200 + (2533617603770901555/12608099835707392)*n` insns/bank, paired with `2-MiB` `sub_fwd_const` `1,024 x 2,048 B` at `G34 + 0x8000000` (`+0..+319` 10 sextic `Q_0..Q_9` + `+320..+1279` 30 quartic `R_0..R_29` constants per sub-slice), `FWD_CONST_INIT = 2,097,152`, `XTBLD_PRIV = 0`) and `5` `512-B` 10-col `K6_8` banks (`FAM 307..311`, `WK6_5 = (103, 103, 102, 102, 102)` at `R = 47`, `56/55`-bit latches, packing `A^4` and `A^5` with cross-power tail in `FAM 309`, built by `5x tbld_p1_dir_pp/pm` `K = 36,406`, `4096x` at exact deterministic `<= 800 + (16059808693937057955/320230562566504448)*n` insns/bank). `FWD60_ONE` (`1,635` hot insns/`Y`) issues 2 `ST64B` writes to `T_LATCH + 8*304` (`0x0c00...09c0`) and `T_LATCH + 8*312` and evaluates `Q_0..Q_9` via `10 * LKFOLD4`. `K6_PREP_HI_LATCH_60` loads `(inv_acc[0..3], fwd_acc_ptr, T_LATCH+2432)` from `[x29, #192..239]` via `ld64b x8, [x0]`, hoists the `K6` `st64b x16, [x13]` latch before 10x `PAIR7C_I`/`PAIR7C` (`FDX_U` on `inv(Q_0..Q_9)`), piggybacks `Y_id` (`x20`) from the first `R_PAIR_YID` `ld64b x16, [x1]` into `[x29, #456]`, reads 30 monic quartic cofactors `R_0..R_29` via word-7 `G34_SCRATCH_K6 + 2432 + 64*c_` packed into `Y_VIEW` `R_PAIR` pointer lines (`R_PAIR_CORE_BODY` executing `ld64b x8, [x27]` directly), and feeds `SPLIT3_BODY`/`SPLIT3_BODY_POS_SUFFIX`/`SPLIT3_BODY_NEG_SUFFIX` and `C1BSPLIT_BDAY_POSTFS` to produce `inv(P_0)..inv(P_29)` and the 60 slopes `z_0..z_59`.
   `secp_fe.s` uses branchless quarter-scaled `SQ_TBL` canonical `[0, p)` squaring `SQR_TBL_CAN_BODY`/`SQR_TBL_CAN_BODY_H` (`fe_sqr_r = 69`, `fe_sqr_f = 73`) and wrap-free non-canonical `[0, 2^256)` squaring/reduction `SQR_TBL_NC_BODY_H` (`58` insns: `2^30 <= c_hi <= 3*2^30 + 2`, `0 < x9 = c_hi*C0 - m^2 < 0.7501*2^64`, `4*x9 + T_hi2*C0 < 3.0005*2^64`, so on `2^256` wrap `x12 = x13 = 0, x11 <= 3` and adding `C0` leaves `x11 <= 4` with zero carry into `x12`) and `REDC_NC_OUT` (`26` insns), hoisting `(SQ_T0_BASE, SQ_T2_BASE)` in `(x26, x27)` across register-in/out `fe_inv` (`fe_sqr1_nc_h = 59` + looped `fe_sqr_k_nc_h`, `fe_mul_r_nc = 92`, final `RED`, `INV = 16,786`, saving/restoring `x26..x27`) and across `ybwd_chain` (plus outlined mining-only `ybwd_chain_m`), non-canonical `A^2, A^3, A^5, b^2, b*y_Y, b^2*y_Y` in `WORDS_LIVE` (`A, A^4, A^6 < p`), `OFFS_K6_*` + `st64b` `EXPAND_K6_INPLACE`, `FFAST_STORE` (`19`), `FFAST_STORE_NEG` (`27`), `FFAST_STORE_NEG_S7` (`29`), and `BETA_TBL_LOOKUP` (`21`). In `WORDS`, `A = y_Y^2` and `b^3 = A - 7` are computed first, then inlined `YALLOC_B_BODY` (`23` insns/`Y`) executes `dsb sy`, latches `(owner_sub, bank_slot)` into `B_LATCH`, performs lock-free AXI5 `LDADD #1` on `B_META_AP`, branchlessly clamps bit-63 overflow to `G_YDROP`, stamps `w3` at `[x8, #1568]`, and increments `u` (`<= 2^44 * 524,271 < 2^63`, wrap-proof). `WORDS` writes all 36 live `Y_VIEW` lines directly into `[x8]` with exact input-independent counts `WORDS_LIVE = 1,279` insns/`Y` (`YR_WORDS_NEW = 1,288` incl. standalone load/hoist + 3-insn `t_words` wrapper), `YR_FIX = 16,796`, `YR_BLK = 57,651` (ordinary), and `YR_BLK_MINE = 18,057` (mining; `bank_checks.py` verifies `fe_sqr_r`, `fe_sqr_f`, `fe_mul_r_nc`, `fe_sqr1_nc_h`, `fe_inv`, `WORDS`, and 1/2-chain ordinary & mining `yround`). After `yproduce_group` runs `dsb sy` and signals completion, `yowner_round` and `yaccept_scalar` forward `(owner_sub_base, bank_slot, k)` over 4-page `16-KiB` ERG-isolated blocks to `yconsume`/`ychunk`, which sweeps all `N_SUB = 1,024` sub-banks directly through sealed `YVIEW` (`38 TiB`), caps at `B_CAP = 2^25 - 1`, closes chunks before overflowing `CH = 2^21` (`#chunks <= 31`, `CHK = 2`), stores `Q_ACC[sub]` downward from odd `2-GiB` anchors in `4-TiB` `EB`, uses ONE `fe_inv` per chunk, reloads each populated sub-slice's 30 quartic `R_q` constants (`960 B`) into `G34_SCRATCH_K6 + 2432`, and unwinds `bwd` in LIFO order (`card54_y = 64 * cd(q, M_G)`, `Y_TRANSPORT = 0`, `SUB_OVERHEAD = 257`, `CHUNK_FIXED = 17,138`). One-time `pointer_init.s:xframe_init` (`732` dynamic insns once per `G`, `86` static) populates `G34_SCRATCH_K6`.

### 3.2 Direct Lock-Free `G -> H` `CASP`, Direct-`s` 6-Insn Zero-Danger `ovf_scan`, and Direct `H <-> G` Protocol

- **172-bit `(23, 19, 20, 20)` bucket-resolved labels (`p43`) and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `bkt = ~p[61:19] = ~H_hat(u)[61:19]` (43b `HH_INLINE` slot index merging four horizontal strips `p[63:62] in {0, 1, 2, 3}`, `HB = HB_OVF = 43`, zero separate `HH_OVF`), `q[63:23] = H_hat(v)[63:23]` (41b, `MH_A = 23`, `KEYBITS = 86`). Fused `bwd` sets **bit 0** of `w2` (`orr x3, x3, #1; str x3, [x29, #448]`)
  so `(w2, w3)` is strictly nonzero even at `g = 0, k = 1` while holding all 45 bits of `k - 1` (`w2[61:17]`);
  `reqh` extracts `c, m` via `ubfx`/`bfi` (`G_id = (w3[43:0] << 14) | w2[16:3]`) and packs `[1, H_lo, H_hi, w2, w3, reply_va]` (advancing `reply_va` by
  `16,384` bytes via `REQPUT_P4` `add x13, x13, #0x4000`, holding all `15,360 = 60 * 256` bytes per `G`) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
  `REQ_64B` (`[0x8000..., 0xf4a0...)`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`) and `sendh` reads `(H_lo, H_hi, reply_va)` exclusively from `REQ_64B` to return
  all `480` 32-byte messages (`15,360` B) for the `MX = 60` `X_j` values.
- **48-byte `H_LATCH` `STP` + 3-zone `+-1 MiB` `.text` `EM_J`/`EM_D_TO`/`HH_H`/`HH_HL` (`leaf.s`) and 1984x+62 compacted 6-insn zero-danger `ovf_scan` (`route.s`):**
  hot `CASP` emission takes `EMIT = 5` insns/leaf (`stp` into 48-B `H_LATCH` at `0x0c00...` + `bic/casp/cbnz` + `str \q, [\s, #16]` for `EM_J`, or `stp` + `bic/casp/cbz x16, \tgt` with deferred `str \q, [\s, #16]` at `\tgt` (`rep0_*`, `rem0_*`, `rem1_*`) for `EM_D_TO`, leaving `[s, #24] == 0` deterministically across all `2^43` buckets and eliminating every trailing `b rep`/`b rem`!).
  Cold `CASP` hit writes `stp \q, \s, [x16, #16]` (storing the exact 32-B-aligned `HH_INLINE` bucket VA `\s` in word 3 of `R2_OVERFLOW`) via 18 named cold handlers per incidence (`HH_H` `6` insns, `HH_HL` `5` insns; `+4/+5/+6` delta across `2,160` handlers: `202` at `4`, `1,838` at `5`, `120` `hhep0_*` at `6`, `+1` saturated) arranged in a 3-zone `.text` layout (`COLD_A1` / `HOT_A` / `COLD_MID` / `HOT_B` / `COLD_B2`, unifying `COLD_Z_CORE` so all `cbz`/`cbnz`/`b.hs`/`b.lo`/`b.ne 1b` stay inside `+-1 MiB` with zero `.text.cold` linker inflation, `22` `9`-insn `bwd_done` epilogues (`21` inline + `1` shared), `40` `fs_bor_*`, `18` `shx_fix_*`, and `k6prep_r2_fix`). Exhaustive iterative 3-color DFS topological DP across both passes (`2Y_loop`/`2Y_exit` + odd-entry `1Y_b_loop`/`1Y_b_exit`) over `[lo_, lo_b_] + 2,160 hh_*` proves zero cycles, pure 1D factorization `(0, 2, 2)` across all `720/720` leaves (`719` `(0, 2, 2)` + `1` `(0, 2, 1)` on exit, exact `PJ_BASE = 4/3`, zero 2D/4D/5D coupling!), exact factor equality `dp[hh][1] == dp[miss][1]` at every `cbnz`/`cbz` callsite, and purely-1D-safe cross-group max `H_HIT_DELTA_CROSS = 5359/1080` (identical on `2Y_loop` and `2Y_exit`, max single delta `6 == H_HIT_DELTA`, zero 2D conditioning on bucket `B`, plus explicit 1D boundary-strip term `H_HIT_CROSS_BND = _WMAIN_CROSS * (1121/1080) * (3*D_WJ + D_LAB_SYM) * KB_C131 <= 2^111.7803` in Row 16, retaining `H_HIT_DELTA = 6` on same-group pairs and `W_DET_MAX`). End-of-group 1984x (`32 x 62`) + `62`-rec single-chunk tail compacted `ovf_scan` reads `(q, s)` directly via `ldp x6, x8, [x24], #32` into a 6-insn `OVF_REC` (`OVF_SCAN_REC = 11937/1984`, `OVF_SCAN_GRP = 186`): `ldp x12, x11, [x8, #16]; eor x12, x12, x6; cbhi x20, x12, ovf_ih_\idx; cbnz x11, ovf_chain_\idx; str x24, [x8, #24]` with `x20 = 1 << 23` (`MH_A = 23`, 41-bit `q[63:23]` match). Because `cbnz` precedes `str`, existing chains skip the dead store (`[x8, #24]` is immediately overwritten by `str x13, [x8, #24]` in `ovf_chain`/`ovf_firsttag`), reducing chain arrival cost at bucket occupancy `k` (`L = k - 2` prior overflows) to `w_chain(3) = 5` (`L=1`) and `w_chain(k) = 5*(k-2) + 1` (`k >= 4`), which satisfies both `w_chain(k) <= 5 * C(k-1, 2)` for every single arrival `k >= 3` (`c1_ovf_chain_step`) and the cumulative pointwise domination `W_tot(n + d) - W_tot(n) <= 5 * (d * n + C(d, 2))` for all `n, d >= 0` (`c1_ovf_chain_cum`, `math_checks.py`), proving `OVF_CHAIN_VISIT = 5` on all group-weighted triple increments and Abel-summed `DEFWLT` while keeping the exact marginal supremum `max_{k>=2} (w_chain(k+1) - w_chain(k)) = 6 = OVF_CHAIN_VISIT_DANGER` on `W_DET_MAX`/`SXV`/`DEFV`/`OVF_DANGER_VIS_EXTRA`; zero danger zone (`P_DANGER_P0 = P_DANGER_X8 = 0`, `OVF_FA_GUARD = 0`), `OVF_INL_HIT = 9`, `OVF_VER = 0`, `OVF_LS1 = 10`, `_SIBS = 0`, `_OVF_GROUPS = 1`, zero `HH_OVF`, universal `KB_172`.
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^248` (`K_MINE_FILT = 8`, `tst x12, #0xff00000000000000`, `XEMIT_SKIP = 7` insns/pt, `NBATCH_MINE = 8 * 17,050,000 * 256 = 34,918,400,000`) and emits 171 contiguous bits `A[247:77]` (`XEMIT_EMIT_EXTRA = 11`) into `R2_OVERFLOW` (`HH_INLINE` untouched), keeping `P_FS_BORROW = (4/3)*P_A_SMALL_HI <= 0.00520834`;
  `ovf_scan_p0` (`OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 6` via `cbnz`-before-`str` + `NX_OVF_BASE - 8`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`) chains directly in zeroed `HH_INLINE[~p[61:19]].p` (`HB_OVF = 43`); `pfilt` (`<= 49` insns), callback-safe `ptick`
  (`PF_CAND = 287`), and single-collector `psel_global` (`PSEL_POOL = PSEL_STATIC_CEILING = 24,740,672,569,344`) select `K_NEED_MINE = 15,360`
  globally chain-disjoint, distinct-`A` pairs (`MU_POOL_LO >= 16,888.079635`, `E_MINE <= 2^117.373686`, 256-bit outward-ceiled `POIS_LT_K <= 2^-102.5218` and `P_TKT_TAIL <= 2^-256`, `P_FAIL_ALL_POOLS <= 2^-50.5538`, `P_MINE_CAPS <= 2^-55.6083`, `P_BAD_X <= 2^-160.4852`);
  `hh_ovf_clr` (`HH_OVF_CLR_FIX = 14`, `HH_OVF_CLR_REC = 6`) zeroes the touched `[x8, #24]` words and `yhome_reset` (`H_RESET_INIT = 20`) restores clean `HH_INLINE` and cursors (`0xfff8...`, `0xfff4...`) before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 240*CH = 503,316,480`
  (`K = 6`, `MX = 60`, `FIX_SITES_Y = (SHX=180, FDX=20, FS=30, BLK=10)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.1772`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 120 inc, 0 fixups; 128x unroll + 12-FAM `K6_32`/`K6_8` + `sub_fwd_const` 5x-`A^6` `FWD60_ONE`) | `3,298` | `3,298` (`FWD_INC = 104641/3840`, `FWD_FIX = 28`, `fwd(0) = 19`) | `0` |
| Fused `bwd` (2 Ys = 120 inc, 720 leaves, finite sample; `2x E60` zero-`b` `cbz`-exit, `K6_PREP_TAIL` + word-7 `R_PAIR` + `x1`-reusing `SPLIT3_BODY` + `C1BSPLIT` 3-word packing + `518` CPU base insns plus two decoder additions; even-aligned `x6,x14,x20` ping-pong `EO_INC` + `Z_TRIG`/`Z_ACT` + 28-insn quarter-scaled `SQ_TBL` plus two decoder additions + `MUL_F128` + `EM_D_TO` + `2 x 4^720` DFS DAG) | `81,045` CPU + `240` decoder additions | `BWD_INC_BASE = 26619/40`, `SQ_LEAF_ROUTE_ADD_COST = 2` (incl. `EMIT_INC = 30`), `BWD_INC <= 667.4803` + `6*PJ_MEAN` (1D `PJ_BASE = 4/3`, `JPATH = 2`, `FB_FIX = 60`), `BWD_FIX = 32`, `KEY_INC = 0` | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_J`/`EM_D_TO` hot `CASP` (`str \q, [\s, #16]`) | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` `CASP`-hit delta (`2,160` handlers, 3-zone `.text`, norm/sat) | `4,5,6` / `+1` sat | `H_HIT_DELTA = 6`, 1D-safe `H_HIT_DELTA_CROSS = 5359/1080` + `H_HIT_CROSS_BND`, `+1` sat in `W_DET_MAX` | `>= 0` |
| `ovf_scan` marginal (1984x+62 6-insn direct-`s` `OVF_REC`, `MH_A = 23`) | `11937/1984` (`6.016633`) | `OVF_SCAN_REC = 11937/1984` (`OVF_SCAN_GRP = 186`) | `0` |
| `ovf_chain` visit / FA / `p` / emit / `OVF_IH` (`cbnz`-before-`str`, `L=1..3: 5/16/32`) | `5 (+11,+16) / 0 / 0 / 10 / 9` | `OVF_CHAIN_VISIT = 5` (step-wise & Abel `DEFWLT`), `OVF_CHAIN_VISIT_DANGER = 6`, `OVF_FA_GUARD = 0`, `OVF_VER = 0`, `OVF_LS1 = 10`, `OVF_INL_HIT = 9` | `0` |
| Phase-0 `A(X)<2^248` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` (rec / visit / ver / emit) & `hh_ovf_clr` | `7 / 6 / 3 / 7` & `6` | `OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 6`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`, `HH_OVF_CLR_REC = 6` (`FIX = 14`) | `0` |
| `zero16384` pass (`2x Z8192`: 16,384 `DC ZVA`, 32 MiB) | `32,770` | `ZERO_PASS = 32,770` (`ZW = 4,194,304`) | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^22`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^23`) | `<= 24,740,672,569,344` | `PSEL_POOL = PSEL_STATIC_CEILING = 24,740,672,569,344` | `0` |
| `secp_fe.s` (`fe_sqr_r/f`, looped `fe_inv`, direct-`B` `WORDS` w/ word-7 `R_PAIR`, ordinary/mining `yround`) | `69`/`73`/`16,786`/`1,288`/`57,651`/`18,057` | `INV = 16,786`, `YR_WORDS_NEW = 1,288`, `YR_FIX = 16,796`, `YR_BLK = 57,651`, `YR_BLK_MINE = 18,057` | `0` |
| `ystage.s` + `ytransport.s` (`YALLOC_B_BODY` + 1,024-sub-slice `yconsume`/`ychunk`, 15-pair `R_q` reload, 4-page ERG blocks) | `64`/ch; `192`/sub; `292`/chunk | `card54_y = 64`/ch, `SUB_OVERHEAD = 257`, `CHUNK_FIXED = 17,138` (`Y_TRANSPORT = 0`) | `>= 0` |
| `pointer_init.s:xframe_init` (`G34_SCRATCH_K6` setup + `2-MiB` `sub_fwd_const` boot init) | `732` | `XFRAME_INIT = 732`, `FWD_CONST_INIT = 2,097,152` | `>= 0` |
| `Z_0/1` & `ZZ2_W2` (`2x tbld_p1_dir + unified tbld_fe1`) & `Z2_0/1` (`2x tbld_p1_dir + tbld_o2_fe1_dir`, `E_Z_CARRY = 0`) | `394+(5209408826490257/197018739802112)n` (`Z_0/1`), `394+(2768263136827667/104247446208512)n` (`ZZ2`), `500+(703888836967544709/22778066996559872)n` (`Z2_0/1`) | Exact deterministic bounds in `T_SPEC`, `E_Z_CARRY = 0` | `>= 0` |
| `20x tbld_p1_dir` (`K6_32`, `K = 22,934`) & `5x tbld_p1_dir` (`K6_8`, `K = 36,406`) | `3,200+(2533617603770901555/12608099835707392)n`; `800+(16059808693937057955/320230562566504448)n` | Exact deterministic bounds in `T_SPEC` | `>= 0` |
| `tbld_sq_dir`/`tbld_sq2_dir` (`SQ_0/1/2`) & `tbld_beta448` (`BETA_0/1/2`) | `<= 10.1495/10.1495/8.0152`/row; `15 + (73/8)n` | Exact deterministic bounds in `T_SPEC`; `15 + (73/8)n` | `>= 0` |
| A64 expanded-source recount (all 69 units assembled) + analytic | `4,838,452 + 262,144 = 5,100,596 B` | `5,242,880 B` (`PROGRAM_BYTES`, `5 MiB`) | `+140,404 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py` and cross-checked in `table_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `SQ_0` (`SQ_T0` `[0x7400..., 0x7480...)`, word 4 = `SQ_T1_BASE`) | global (1 copy) | `113` (`R = 49`, bank `{b_0, a[62:0]}`) | 64 | 32 PiB | `1024x tbld_sq_dir`: `1936928859/190840832` | `2^64` |
| `SQ_1` (`SQ_T1` `[0x7600..., 0x7680...)`, word 4 = `0`) | global (1 copy) | `113` (`R = 49`, bank `{b_0, b[62:0]}`) | 64 | 32 PiB | `1024x tbld_sq_dir`: `1936928859/190840832` | `2^64` |
| `SQ_2` (`SQ_T2` `[0x7800..., 0x7880...)`, word 4 = `#0x40000000`) | global (1 copy) | `113` (`R = 49`, bank `s[63:0]`) | 64 | 32 PiB | `1024x tbld_sq2_dir`: `8812467499007/1099478073344` | `2^64` |
| `SQ_M0` (leaf alias +64/+72) | global | `64` (bank `z0`) | 16 | 16 B | `tbld_sq_m0`: `5` | `2^64` |
| `SQ_D` (indexed 8-B `H_D` correction) | global | `97` (bank `(m,z3_hi33)`, row `(z3_lo31,carry2)`) | 8 | 64 GiB | `tbld_sq_delta`: charged `64`/row | `2^64` |
| `BETA_0` (`BETA_T0` `[0x7a00..., 0x7a10...)`, pre-biased `-3*2^45`) | global (1 copy) | `86` (`R = 46`, bank `v[85:46]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^40` |
| `BETA_1` (`BETA_T1` `[0x7a20..., 0x7a30...)`) | global (1 copy) | `85` (`R = 46`, bank `v[170:132]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `BETA_2` (`BETA_T2` `[0x7a40..., 0x7a50...)`) | global (1 copy) | `85` (`R = 46`, bank `v[255:217]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `Z_0` (60 x `X_j`, `FAM 2*j` in `0..118`) | per-pool (`512`) | `103` (`R = 39`, 1D `z[38:0]`) | 256 | 128 TiB | `2*tbld_p1_dir + 4096x tbld_fe1`: `5209408826490257/197018739802112` | `60 * 2^73` |
| `Z_1` (60 x `X_j`, `FAM 2*j+1` in `1..119`) | per-pool (`512`) | `103` (`R = 39`, 1D `z[102:64]`) | 256 | 128 TiB | `2*tbld_p1_dir + 4096x tbld_fe1`: `5209408826490257/197018739802112` | `60 * 2^73` |
| `Z2_0` (60 x `X_j`, `FAM 120+2*j` in `120..238`) | per-pool (`512`) | `102` (`R = 38`, 1D `z^2[101:64]`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `703888836967544709/22778066996559872` | `60 * 2^73` |
| `Z2_1` (60 x `X_j`, `FAM 120+2*j+1` in `121..239`) | per-pool (`512`) | `102` (`R = 38`, 1D `z^2[165:128]`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `703888836967544709/22778066996559872` | `60 * 2^73` |
| `ZZ2_W2` (60 x `X_j`, `FAM 240+j` in `240..299`) | per-pool (`512`) | `102` (`50+52`, `R = 38`, 1D `z[165:128]`, `o2_d = 0`) | 256 | 64 TiB | `2*tbld_p1_dir + unified 4096x tbld_fe1`: `2768263136827667/104247446208512` | `60 * 2^73` |
| `K6_32` (`FAM 300..306`, 40-col joint `B_lo/A^2/A^3`) | per-pool (`512`) | `102x7` (`R = 45`, `57b` latch) | 2048 | 64 PiB | `20*tbld_p1_dir` (`K=22934`): `2533617603770901555/12608099835707392` | `7 * 2^66` |
| `K6_8` (`FAM 307..311`, 10-col joint `A^4/A^5`) | per-pool (`512`) | `103x2, 102x3` (`R = 47`, `56/55b` latch) | 512 | 64 PiB | `5*tbld_p1_dir` (`K=36406`): `16059808693937057955/320230562566504448` | `7 * 2^64` |

Total endpoints: `N_T_Z128 = 120 * 2^73`, `N_T_Z64 = 180 * 2^73`, `N_T_64P = 645,636,042,579,834,306,560`,
`N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`, `N_T_SQM0 = 2^64`, `N_T_SQD = 2^64`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`,
`N_T = 2,834,157,759,486,934,533,537,792` (`<= 2^81.2292`). All 312 `FAM` ids plus global `SQ_0`/`SQ_1`/`SQ_2`/`SQ_M0`/`SQ_D` and `BETA_0`/`BETA_1`/`BETA_2`
map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md` Section 1).

**Frame words.** One-time `pointer_init.s:xframe_init` (`732` dynamic insns once per `G`, Row 7) writes `[H_OVF_CUR, #32]` at `+240`, `EM_NL_consts[2..5]` at `+464..+495`, 30 `C1BSPLIT` lines `[+512+64*q+0/8/56]`, 60 per-`X_j` aperture lines at `-576..-4032` (`j=0..54`) and `+3392..+3648` (`j=55..59`), and shared Slice-1/2 pointer lines at `+3712/+3776`. Ordinary `G` nodes use `4-TiB` `EB` for `1,024` `4-GiB` `Q_ACC[sub]` slots anchored at odd `2-GiB` midpoints (`<= 1.25 GiB < 2 GiB`, `tbnz x3,#31` exit), while controller `g = 2^58` uses base `1.7555 GiB` for Phase-0 arrays. `secp_fe.s:WORDS` (`1,288` insns/`Y`) runs inlined `YALLOC_B_BODY` (`23` insns) and writes all 36 live `Y_VIEW` lines including `5x A^6` and `EXPAND_K6_INPLACE` (with word-7 `R_PAIR` pointers), verified across 33 `yround` frames in `bank_checks.py`.

**Aperture traffic (120 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `Z` (`Z_0/Z_1`) | 120 | 720 |
| `Z2` (`Z2_0/Z2_1`) | 0 | 720 |
| `ZZ2_W2` (joint `W2`) | 0 | 360 |
| `SQ_0`/`SQ_1`/`SQ_2` | 120 | 360 |
| `SQ_M0` (two 64-bit transfers per `LDP`) | 0 | 120 |
| `SQ_D` (indexed 64-bit correction load) | 0 | 120 |
| `K=6` (`K6_32`, `K6_8`) | 6 | 330 |
| all | 246 | 2730 |

That is `2,490` aperture `LD64B` plus `120` `SQ_M0` `LDP` and `120` `SQ_D` indexed `LDR`, or `91/4 = 22.75` table-load instructions per incidence; `LDP` fetches both 64-bit words. There are `246` `ST64B` multi-latch store instructions
(`41/20 = 2.05`/inc). Over the full horizon the apertures serve at most
`2^130.9011` table-load instructions (`2^128.8936` stopping-weighted). Remainder table `FWD_REM = (0, 1635, ..., 127*1635)` (128x unroll) and
`BWD_FIX = 32`, `BWD_BASE_2Y = 79,857`, `BWD_BASE_1Y = 39,930` (`2x E60`) match all executed 0- through 5-`Y`
forward runs to the exact instruction and bracket all executed 1- through 4-`Y` fused backward runs (`bank_checks.py` proving exact `2 x 4^720`-path DAG bounds). A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.0407` bit per unit of `k`.

**Exact deterministic normalized 32-bit `UDIV` exact-run-length Dirichlet-stride build and barrier.** `4096x` `tbld_p1_dir_pp`/`pm`, unified `4096x` (`32x128`) 2-limb 2D-Dirichlet `tbld_fe1`, `2048x` (`16x128`) `UDIV` 2-limb 3D-Dirichlet `tbld_o2_fe1_dir`, 1D-Dirichlet `1024x` `tbld_sq_dir`/`tbld_sq2_dir`, and `16x` `tbld_beta448` build `Z_0/1`, `Z2_0/1`, `ZZ2_W2`, `K = 6`, `SQ`, and `BETA` deterministically with `E_Z_CARRY = 0` (`success.md` Section 7.6):
- For every 2D linear pair `(ds, dt)` in `Z_0/1` (`K_Z39 = 5,734`), `Z2_0/1`/`ZZ2_W2` (`K_Z38 = 4,551`), `K6_32` (`K_K6_32 = 22,934`), and `K6_8` (`K_K6_8 = 36,406`), the controller finds a Pigeonhole Dirichlet stride `s in [1, K^2]` and `sgn` with `0 <= ds_eff < p/K` and `|dt_eff| < p/K`. `4096x` (`64x64`) `tbld_p1_dir_pp/pm` (`TBLDP1_DIR_FIX = 160`, `208 B` stack) executes `m_s, m_t` guard-free rows in `20481/2048` insns/row + `64/16/4/1` remainder + `<= 720/K` wraps + `<= 1,050` coset/boundary overhead, giving `<= 160 + (20481/2048 + 720/K + 1050*K^2/n)*n` insns/pass: `2007394680593199/197018739802112` (`R = 39`), `2134531313976633/208494892417024` (`R = 38`), `20x` `K6_32` (`3,200 + (2533617603770901555/12608099835707392)*n`), and `5x` `K6_8` (`800 + (16059808693937057955/320230562566504448)*n`).
- For `Z_0`/`Z_1` (`R = 39`) and `ZZ2_W2` (`R = 38`, `o2_d = 0`) slice 2, unified `4096x` (`32x128`) 6-insn 2-limb `st64b` `tbld_fe1` (`K_FE1 = 2,710`, `B = 128`, `TBLDFE1_FIX = 74`, loading constant 4-word `o2_0` from `desc + 192` into `x8..x11` with `fa, fb` in `x2, x3`, exact max remainder+switch `1188913/1024 <= 1,170`/coset) gives `<= 74 + (6193/1024 + 1170*K_FE1^2/2^R)*n` insns/bank: `416679269377/68719476736` (`R = 39`, `Z_0`/`Z_1` total `<= 394 + (5209408826490257/197018739802112)*n`) and `208876672001/34359738368` (`R = 38`, `ZZ2_W2` total `<= 394 + (2768263136827667/104247446208512)*n`).
- For `Z2_0`/`Z2_1` slice 2 (`R = 38`), `2048x` (`16x128`) `UDIV` `tbld_o2_fe1_dir` (`K_O2 = 2,185`, `K_O2AB = 173`, `B_ab = 32`, `mul/umulh` fractional resync, `TBLDO2FE1_FIX = 180`, `272 B` stack) runs `10433/1024` fast-row insns + `16/4/1` remainder + 1 slow wrap (`<= 260/K_O2`, coset/boundary `<= 500`), giving `<= 180 + (10433/1024 + 260/K_O2 + 500*K_O2*K_O2AB^2/2^38)*n = 180 + (313109749325841/30030411333632)*n` (`Z2_0`/`Z2_1` total `<= 500 + (703888836967544709/22778066996559872)*n`, `E_Z_CARRY = 0`). Combined drift `3*(127/2710) + 2*(31/173) = 233933/468830 < 511/1024`, preserving `WL = 97`. Coordinator searches cost `DIRICHLET_SEARCH_BOUND = 8,604,017,715,118,080 <= 2^52.9340` inside `COLD_EXPLICIT_BOUND <= 2^113.0066`.
- For global 32-PiB `SQ_0`/`SQ_1`/`SQ_2`, 1D-Dirichlet vertex-split `1024x` dynamic-`U` (`U = d_t + 8192*step2_s`) `tbld_sq_dir` (`SQ_0`/`SQ_1`: `B=128, K=4096, K_eff=2730`) and 2-limb-`step2_s` `tbld_sq2_dir` (`SQ_2`: `B=1, K=32768, K_eff=32767`, `m_d = 524,287 >= 2^18`) produce exact mod-`p` `[0, 2^256)` rows (`SQ_0 + SQ_1 + SQ_2 <= 2^117.8235`, checked by `c_sq_dir`); global `BETA_0/1/2` use 16x `tbld_beta448` (`15 + (73/8)*n`, `<= 2^90.1899`).
- `table_check.py` verifies `tbld`, `4096x` `tbld_p1_dir_pp`/`pm` (incl. `L = 4095` remainder & staggered-wrap stress tests), unified `4096x` `tbld_fe1` (incl. `L = 4095`), `2048x` `tbld_o2_fe1_dir` (incl. `L = 2047`), `1024x` `tbld_sq_dir`/`tbld_sq2_dir`, and `16x` `tbld_beta448` on `T`'s 64-KiB `builder_stack`; `bank_checks.py` runs the 312-FAM + `SQ_0..2`/`SQ_M0`/`SQ_D` builder-to-reader round-trip (`360/360` exact EC leaves). Row 8 charges all builds (`<= 2^124.7227` total, `T_BUILD_ALL <= 2^124.7227`, `~0.1678%` of `E_run`, `E_Z_CARRY = 0`, `XTBLD_PRIV = 0`).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 91,179` power-law groups
(`m_g = floor(Q1GD * (g/91179)^(29/32))`, `q_g in [128,112,899, 412,415,287]`, `Q1GD = 12,889,600,000,000`, `MX = 60`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 60 `RESOLVE_RESERVE = 2^21`, 60 `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 333,104,374,051,568,028,499,375,131` (all `log2` columns rounded outward/upward; `Share of E_run` rounded to nearest 0.0001%):

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `5 MiB` `PROGRAM_BYTES`, `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0066`, incl. `DIRICHLET_SEARCH_BOUND <= 2^52.9340`) | `114.8845` | `~0.0002%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `~0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `113.4765` | `~0.0001%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 60`, `A(X)<2^248` filter `K_MINE_FILT = 8`, `NBATCH_MINE = 34,918,400,000`, outlined `SQ_TBL` `YR_BLK_MINE = 18,057`, `K_NEED_MINE = 15,360`, `TKT_CAP = 2^23`, per-chain `b_(g,b)`, 96-B `CNM`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = PSEL_STATIC_CEILING`, `OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 6`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`, `HH_OVF_CLR_REC = 6`) | `117.3737` | `~0.0010%` |
| 5 | Phase 1-3 coin scalars | `104.1363` | `~0.0000%` |
| 6 | Selected `X` setup (`MX = 60`) | `80.9069` | `~0.0000%` |
| 7 | One-time `xframe_init` (`732` insns), `2-MiB` `sub_fwd_const` boot init (`FWD_CONST_INIT = 2,097,152`), & headers (`HEADER = 80`) | `79.0006` | `~0.0000%` |
| 8 | Table construction (`K6_32` `20x 4096x UDIV K=22934`, `K6_8` `5x 4096x K=36406`, `Z_0/1`/`ZZ2_W2` unified `tbld_fe1`, `Z2_0/1`, 1D-Dirichlet `1024x` 32-PiB `SQ_0..2`, singleton `SQ_M0`, 64-GiB `SQ_D`, `BETA_0..2`, `N_T*T_NODE`, `T_SQ_BARRIER`, `T_BUILD_BARRIER`, `POOLREG_INIT`) | `124.7227` | `~0.1697%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `~0.0000%` |
| 10 | Single startup home zeroing: `HH_INLINE` (`256 TiB/H`, Zero-`HH_OVF`, `2x Z8192` `DC ZVA`, `32 MiB`/pass) | `126.0001` | `~0.4113%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `~0.0000%` |
| 12 | Leaf gen + direct-`B` `YALLOC_B_BODY` + 1,024-sub-slice `yconsume`/`ychunk` (`128x` `FWD_INC=104641/3840`, `2x E60` zero-`b` `BWD_INC<=667.4803` incl. `EMIT_INC=30`, `SUB_OVERHEAD=257`, `CHUNK_FIXED=17,138`, `card54_y=64`, `YR_BLK=57,651`, `YR_FIX=16,796`, `INV=16,786`) | `133.8315` | `~93.6803%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(180, 20, 30, 10)`, `FIX_EXTRA=(7, 5, 7, 8)`) | `108.2379` | `~0.0000%` |
| 14 | Key canonicalization (pure 1D `PJ_BASE = 4/3`, `JPATH = 2`, zero 2D/4D/5D coupling across all `720/720` leaves, `2 x 4^720`-path DFS DAG) | `127.4507` | `~1.1242%` |
| 15 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3576` | `~4.2157%` |
| 16 | Direct-home 1984x+62 6-insn Zero-`HH_OVF` `ovf_scan` + `hh_cold` (`2940527/267840` cross + `H_HIT_CROSS_BND <= 2^111.7803`, `23841/1984` same, `PAIRM_L2`/`PHIN_OVF2`) + `OVF_CHAIN_VISITS * 5` (`PHIN_OVF`) + `OVF_DANGER_VIS_EXTRA` + `WGG_FIX` | `125.9428` | `~0.3953%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`730*(C0+1)*L_CHAIN/(r-1)`) | `88.1062` | `~0.0000%` |
| 18 | `ovf_inl_hit` checks (`4*ELIST*9`, `OVF_VER = 0`, `_SIBS = 0`, universal `KB_172`) | `93.8432` | `~0.0000%` |
| 19 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1) = ELIST * 10`, universal `KB_172`) | `91.9952` | `~0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`, schedule-independent 2-branch `M_env` + Bombieri 2-drop 4Q `WLT_PAIR_COEF <= 2^-12.5640`, Abel `OVF_CHAIN_VISIT = 5`, `PHIN_OVF2`, `D_WLT <= 2^-22.4902`, `KB_172`) | `113.5030` | `~0.0001%` |
| 21 | Candidate resolution (`RESOLVE`: 60 pool `X`s, 60 `2^21` reserves, universal `KB_172`) | `116.9388` | `~0.0008%` |
| 22 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 60*REQ_RESERVE`, direct `H <-> G`, 480-msg 15,360-B reply in 16,384-B slot, universal `KB_172`) | `110.6729` | `~0.0000%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`, 18-ERG `generic.s`) | `114.4537` | `~0.0001%` |
| 24 | Global barriers (stopping-weighted `(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`: `<= 9` `F_{g-1}`-gated barriers per entered group and `<= 13,014` unweighted startup/teardown barriers; `9*G_GROUPS*BARRIER` also in `W_DET_MAX`) | `117.5547` | `~0.0012%` |
| 25 | Phase control | `113.1285` | `~0.0001%` |
| 26 | Final discrete-log output | `20.0000` | `~0.0000%` |
| **Sum** | **`E_run`** | **`133.923568`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.565122`** | **`time_log2 <= 122.599337201229036`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for `F_fast` (`_EPS_FFAST = 1 + 7/2^19`), `MUL_F128` (exact 128-bit carry `c_L <= 7`, `_MUL_RH128 = 7 + MUL_RL_MAX/2^64`, `MUL_RL_MAX < 8 + 2^-16`), `F_E1` (5 banks of 2-limb Dirichlet torus recurrences, `_FE1_DRIFT = 511/1024 + 5/2^26`, `_FE1_L_ERR = 3071/1024 + 5/2^26`), `_table18()` (exact non-integer `floor(ih[0])` for `i < 2`), `324`-pair `(s_1, i_1, s_2, i_2)` averaged `D_LAB_SYM`, 4-strip `KB_C131`, and exact L2 + Stepanov-Schmidt `PAIRM_L2` directly on the executed Even/Odd 6D pipeline (172-bit `(23, 19, 20, 20)` bucket-resolved labels `p43`, dropping `p[63:62]` on ordinary Phases 1-4; Phase 0 uses 171-bit):
- `ERRH = [[-55, 31], [-23, 37], [-32, 39]]` (`WH = 87`, `ELO = -55`, `EHI = 37`; per-`(s, i)` `ERRH18`),
- `ERRL = [[-59, 37], [-27, 42], [-34, 46]]` (`WL = 97`; per-`(s, i)` `ERRL18`),
- `NWIN = 1,116`, `D_WJ <= 2^-52.8758`, `D_LAB_SYM <= 2^-11.8644` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(s) <= 2^-12.1369 <= D_LAB_SYM`, `success.md` Section 7.7), direct 4-strip `KB_C131 / KB_BUCKET <= 0.374809` (`c19c_c131`, coarse 131-bit same-`u` `c9_kb_131: <= 48 * KB_BUCKET < 96 * KB_BUCKET`, 3-shift `c_sib7_coarse`), and exact L2 + Schmidt `PAIRM_L2 < 1.013703 * 2^-131` (`F4_L2 = 1037/1024`, `_L2_TERM23 < 2^-149.3`, `_L2_BND = 2*(3*D_WJ + max(D_LAB_SINGLE))*KB_C131`, `c19c_l2`),
- Lemma V (`success.md` Section 7.4): all unchecked drop sites (`10` in `WLT`: `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_U` `(36, 2^66 + 1, 2)` with schedule-independent 2-branch envelope `M_env`, `R_PAIR` `madd` `(24, 9, 1)`, `SPLIT3_BODY` `FDX_U` `(12, 2^66, 2)`, all five unchecked `EO_INC` `madd` folds `E_0, E_2, O_0, O_1` with `w = 5` and `O_2` with `w = 3`, `k_madd = 5`, plus quarter-scaled `SQ_TBL` `W_SQ = (32, 112, 112)` 3 `madd` lines `SQ_MADD_BAD < 2^-27.83` and final `adc x12` wrap `SQ_ADC_BAD < 2^-59.41`), `384` distinct modes and 8-regime pole degrees `(9, 21, 60, 72, 69, 69, 120, 120)`, giving **`D_WLT <= 2^-22.4902`**, average **`D_M = 259,200`**, worst-case **`D_M_MAX = 311,040`**, and Bombieri 2-drop upstream split **`_WLT_P_2UP <= 2^-51.3961`**, **`WLT_PAIR_COEF <= 2^-12.5640`**, **`DEFWLT <= 2^113.5030`**,
- Cap and defect tails at `Q1GD = 12,889,600,000,000` (`MX = 60`, `YROUNDS = 15,887`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `M_G = 32`, `N_POOLS = 2^9 = 512`, `R_POOL = 16`, `K_S = 54`, `SUB_BITS = 10`, `N_SUB = 1,024`, `N_BANK = 2^68`, `G = 91,179`, `G_EXP = 29`, `CAP_H = 2^46 - 1`, `CAP_H_DEF = floor(23*CAP_H/32)`, `CAND_CAP = 2^36`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`):
  `d_f <= 2^-50.1772`, `d_p2 <= 2^-24.2586`, `d_cl <= 2^-32.7388`, `d_rq <= 2^-25.1923`,
  `d_rl = 0`, `glob <= 2^-22.4974`, giving `lo_run >= 0.999994657604` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md`, `selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, 69 source-lineage LLVM audit units (`encoding-audit.json`); the changed `SQ_TBL`, leaf alias, and `tbld_sq_delta` are checked by the AArch64 interpreter and finite builder tests, `bank_checks.py` (`fe_sqr_r/f`, looped `fe_inv`, hoisted ordinary + outlined mining `yround`, 33 direct-`B` `Y_VIEW` frames + `YALLOC_B_BODY`, `2 x 4^720`-path DAG + 2,160 cold hit handlers, E2E multi-sub-slice `yconsume -> ychunk -> fwd -> fe_inv -> quartic reload -> bwd` giving `720/720` exact EC leaves, 312-FAM + `SQ_0..2`/`SQ_M0`/`SQ_D` builder-to-reader `360/360` leaves), `xframe_init`/128x `fwd`/2x `E60` `bwd`, `SQ_TBL` carry drops, 1984x+62 compacted `ovf_scan` (`MH_A = 23`, `OVF_CHAIN_VISIT = 5`, `OVF_CHAIN_VISIT_DANGER = 6`, `OVF_INL_HIT = 9`, `OVF_LS1 = 10`), Phase-0 `A < 2^248` kernels, direct `reqh`/`dlvq`/`sendh`, 18-ERG `generic.s`, `pfilt`/`psel_global`/`ptick`, 7 adversarial tests, `2x Z8192` `zero16384`, `table_check.py`, `archive_check.py`, `math_checks.py`, `numeric_check.py`, and 53 recorded negative controls plus the missing-`SQ_D`-word strict control.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 91,179 power-law group intervals satisfy `m_g = floor(Q1GD * (g/91179)^(29/32))` (`q_g in [128,112,899, 412,415,287]`, `COLD_SCHEDULE = 4,398,021,345,280 < 2^42`);
every group fits in `<= 7` of 32 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `5 MiB` per endpoint (`4,838,452` independently assembled AArch64 code bytes + `262,144` analytic bytes
= `5,100,596 B <= 5,242,880 B`). The exact cold protocol allowance equals
`COLD_EXPLICIT_BOUND = 10,432,149,846,170,262,978,210,888,290,205,696 <= 2^113.0066`.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources) and `runtime2.json` (`kernels/a64.py` + `experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive. `run.py` defaults to the bounded `fast_experiment.py` initial screen; `mode=full` runs the archived `experiment.py` suite. Both verify the restored source hashes and codec failure controls.

`encoding-audit.json` inherits the published 69-unit LLVM 23.1.3 audit for unchanged source. `kernels/a64.py` counts five expanded templates and 64 generic bindings: `1,207,068` template instructions = `4,828,272 B`, plus `12,060 B` of extra bindings. `assembly_audit.py` then independently assembled every expanded template and binding with Apple Clang integrated assembler 21 for AArch64 (`lse`, `rand`, `ls64`, `rcpc-immo`, `cmpbr`), with zero assembler errors and exactly `4,838,452 B` of executable sections per endpoint (`assembly_report.json`). This verifies encodings and section sizes, not custom fabric behavior or link-time branch placement. `review-response.md` maps the chain-independence repair to its scored uses.
