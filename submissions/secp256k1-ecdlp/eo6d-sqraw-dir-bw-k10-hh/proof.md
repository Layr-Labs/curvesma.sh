# Even/Odd 6D `MX = 60`: Conjugated `SQ_RAW` + `2^58*y`, Unrolled Branchless `fe_inv`, 6-Insn `HH_H_R`, `K_MINE_FILT=10` (`2^64-5`), Upgraded 5-Builder Dirichlet, & `P^1` Bombieri WLT/Row-14 on secp256k1 (122.572275006567576)

## Claim

For uniform unrestricted secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh `RNDR` coins, **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO window-base route latches (incl. 12-KiB passive-wire `H_ACT_0/1/2` `ST64B`/`CAS`/`STP`/`LDR` aperture at `0x7100...` and 256-B `SQ_T0` with `SQ_M2` `LD64B`, `SQ_M0`/`SQ_M1` 16-B `LDP`, and `SQ_0` `LD64B` sub-windows), 2,048-byte
`DC ZVA` granule on `H`, and ARMv8 `LDAXR`+`WFE` wakeups on 2-KiB ERG-isolated flag granules with single-sender `ACK` serialization and no spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.572275006567576` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 15321534375820947/125000000000000`
(`122.572275006567576`). All claims rest on the self-contained proofs, kernels, and exact-rational certificate in this package.

The concrete scalar AArch64 construction combines the **Even/Odd 6D ring with GF(32) `0x25` pools (`M_G = 32`, `R_POOL = 16`, `N_POOLS = 512`, `sigma = (s_hi << 9) | (c' & 511)`), sub-banked 12-FAM `K = 6` tables (`K6_32`/`K6_8`, `K_S = 54`, `N_SUB = 1,024`, `N_BANK = 2^68`, `XTBLD_PRIV = 0`), asymmetric 5-bank `ZZ2_W2` (`312`-`FAM`, `Z_TRIG`/`Z_ACT`, `2^116`-scaled `E_2`, `2^-58`-scaled `O_0/O_1`, `2^58`-scaled `O_2`), global `BETA_TBL` + `w1[51]`-split `64-PiB` `SQ_TBL` + strictly branchless single-path conjugated `SQ_RAW` + `2^58*y` `secp_fe.s` (`0` data-dependent branches across all `56,002` insns; `SQ_RAW_BODY_H = 38`, `fe_sqr_r = 56`, `fe_sqr_f = 60`, unrolled `fe_inv = 11,286`, `YR_WORDS_NEW = 1,165` w/ positive `FFAST_STORE`/`FFAST_STORE_S7` & `emreg_odd` at `[Y_frame,#624]`, `YR_FIX = 11,296`, `YR_BLK = 52,463`, `YR_BLK_MINE = 16,461`, `CHAIN_SET = 2*GEN_MUL + 17*CHAIN_ADD + 18*95`), upgraded 5-builder deterministic `UDIV` Dirichlet builders + 256x `clz` `tbld_sq_m2` (`E_Z_CARRY = 0`), direct lock-free `G -> B -> YVIEW` archive with 5-insn `yconsume` `s_hi >= 2^34` slice filter (`CHK = 2`, `CHUNK_FIXED = 11,639`, `NODES_ACT = (1023/1024)*NODES`, `Y_TRANSPORT = 0`), 18-ERG `generic.s`, `2x E60` zero-`b` fused `bwd` (zero-spill `SPLIT3_BODY`, borrow-free `C1BSPLIT_BDAY` (`P_FS_BORROW = 0`, `K_MINE_FILT = 10`, `1 <= delta <= 2^64 - 5`), own-call `inv(Q_h)` `FDX_UB` with 2-branch `M_env` + checked `inv_acc` `FDX_B` + exact `20` checked `FDX` sites/`Y` + two-branch `SHX` `mult = 72`, 6-insn `HH_H_R` via `x19`/`x21 = H_OVF_CUR` & `emreg_odd` at `G34_SCRATCH_K6 + 3840`, `H_HIT_DELTA = 6`, `H_HIT_DELTA_CROSS = 11137/2160`, 8-regime exact-cancellation `(9,21,60,72,69,69,120,120)` 128-mode separate-branch `P^1(F_p)` Bombieri 2-drop + 14-tail-pair Lemma V `D_M = 86,400`, `D_M_MAX = 103,680`, `DEFWLT <= 2^115.0949`), Row-14 Bombieri slice-survival `PJ_MEAN_SURV <= 1.332031250001`, contiguous 4-strip quarter-zeroed `HH_INLINE` (`HB = 44`, `MH_B = 18`, `h_bkt = ~p[61:18]`, exact `KB_173`, `EMIT = 4`) + 7-insn `SWP` `HH_OVF` (`HB_OVF = 38`, `G = 64`), power-law stopping (`G_GROUPS = 155,000`, `G_EXP = 24`), and swap-free same-pool `j_1 < j_2` pairs on `MX = 60` `X`/pool** (`Q1GD = 13.312T`, `BWD_BASE_2Y = 78,831`, `BWD_INC_BASE = BWD_INC = 78831/120`, `PJ_BASE = 4/3`, `T_BUILD_ALL <= 2^124.7953`, `E_MINE <= 2^117.7544`, `PROGRAM_BYTES = 5.25 MiB`).

All work across processors is charged: cold init (`DIRICHLET_SEARCH_BOUND <= 2^53.0889`), Phase-0 mining (`K_MINE_FILT = 10`, `M_MINE_BUCKETS = 1025*2^172`), all `N_T` table builds (`SQ_0..2`, `SQ_M0..M2`, `BETA_0..2`, `Z`/`Z2`/`ZZ2_W2`, `K6_32`/`K6_8`, `XTBLD_PRIV = 0`) + barriers (`T_SQ_BARRIER <= 2^79.9173`, `T_BUILD_BARRIER <= 2^93.1452`), coins, arithmetic, `CAS`, `ovf_scan`, verification, fabric (`MSG = 256`, `GEN_MUL = 912,688`), waves, exceptions, barriers, control, and output.
Preprocessing is at most `2^115.9652` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,922,604,451,170,872,376,662,294,257,157,511,847,614,304` bytes (`<= 2^140.464042 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132710616322092753224252184511240408057`,
  `p_gate = K_GATE / 2^128 <= 0.390001449451911`.
- Opened-run success lower bound: `lo_run >= 0.999996283470`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^133.896508` instructions (`<= 2^123.930724`
  units, `<= 27.9914` insns per full-horizon leaf at `Q1GD = 13,312,000,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.538060` instructions
  (`<= 2^122.572275006567576` units).

## 1. Lineage and Credits

This submission builds directly on **`7d94a435`** (`122.572609798745962`, direct code parent) and credits **`c750553a`** (public note idea of exact `e_R = 0` finite-pole degree `2` cancellation `(9,21,60,72,69,69,120,120)` / `128` modes and separate-branch `P^1(F_p)` Bombieri `WLT_SYM_4Q`, which we independently derive, verify, and extend to the 14 tail pairs via `c_eo_lin_indep`), along with **`deb7f171`** (`122.572894386935901`), **`fe09d033`**, **`2f80cf42`**, **`76b5e9d6`**, **`e49f856f`**, **`8ab6e35a`**, **`155ab0bb`**, **`5b9b9c24`**, **`5d33b042`**, **`32c9b4f0`**, **`f829139c`**, **`6a6bc418`**, **`ce3a21ca`**, **`d6deed45`**, **`c6cf7033`**, **`0d7e19c3`**, and the full lineage in `dependencies.json` (`9849af69` back to `9eedf288`). Public status and earlier scores do not serve as mathematical premises.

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
2. **AArch64 ISA extensions** (verified by `kernels/a64.py` and independently assembled by Homebrew LLVM 23.1.8 `clang -cc1as -triple aarch64-none-elf -target-feature -neon -target-feature -fp-armv8 -target-feature -sve -target-feature -sve2 -target-feature -sme -target-feature +lse -target-feature +rand -target-feature +ls64 -target-feature +rcpc-immo -target-feature +cmpbr -filetype obj` across all 69 expanded units): base AArch64 scalar integer instructions (including `UBFIZ`
   and `ADR`), `FEAT_LSE` (`CAS`, `LDADD`, `STADD`, `STADDL`, `SWP`), `FEAT_LRCPC2` (`STLUR`),
   `FEAT_LS64` (`LD64B`/`ST64B`, restricted to 64-byte-aligned backed addresses and even transfer-start registers `Rt`
   `<= 22`), `DC ZVA` (2,048-byte zeroing granule on `H`), `FEAT_RNG` (`RNDR`), `FEAT_CMPBR`
   (`CBHS`/`CBHI`/`CBEQ`), `DSB SY`, and ARMv8 `LDAXR`/`STLR`/`WFE` monitor-clear wait semantics on Normal Outer-Shareable flag granules (with single-sender `ACK` serialization and no unrelated spurious wakeups, matching `generic.s`, bounding every wait loop to at most 2 `WFE` passes: at most 1 stale `ev0=1` pass + 1 monitor-clear pass upon remote bridge write to the Normal flag granule; `fabric.md` Section 2.1, `callbacks.md` Section 1).
3. **Explicit 90-bit scalar memory fabric with AXI5 remote atomics (`fabric.md`):** 22 full 16-ary
   levels plus a 4-port root (`ID_WIDTH <= 94`) of PULP `axi_mux`/`axi_demux` (`AtopSupport = 1`,
   `MaxTrans = 1`, `MaxWTrans = 1`) fronted by a blocking single-outstanding CPU-to-decode bridge,
   carrying 90-bit tags `(role[1:0], index[87:0])` (`G = 0`, `H = 2`, `B = 3`), supporting AXI5
   `AtomicCompare` (64-bit `CAS` into `HH_INLINE`) and `AtomicLoad`/`AtomicStore` (64-bit
   `LDADD #32` / `STADD #-32` into `H_OVF_CUR` on `H`, and 64-bit `LDADD #1` via `B_LATCH`/`B_META_AP` into `B_META[slot].cur` on `B`), with Normal Non-Cacheable PoC serialization at `H`/`B`
   plus `DSB SY` and the global group-end `BARRIER` (`fabric.md` Section 2.1). Generic messages use
   a strict 18-ERG `2-KiB`-spaced pure-AArch64 `SWP` `INBOX_LOCK` (`generic.s`: `PE 0..15` control records in ERGs `0..15` at `GENERIC_BASE + 2048*p`, `INBOX_LOCK` in ERG `16` at `+32768`, `READY` in ERG `17` at `+34816` inside `64-KiB` `generic_control`) and serialized `GO`/`DONE` wave tokens.
4. **Heuristic / randomness premises:** uniform secp256k1 challenge `Q = [x]P` and ideal independent fresh
   `RNDR` coins (under this analytical machine model, every `RNDR` read succeeds with an independent uniform
   64-bit value, so the `2^-254` `P_COIN_FAIL` bound in `success.md` covers 2-try `[0, r)`/`[1, r)` range
   rejection); finite experiments in `experiment.py` check assembly, LLVM digests, three-window
   and `MUL_F128` arithmetic, exact EC labels, direct-home `CAS`/`ovf_scan`, all 7 adversarial boundary tests
   (including sequential `G1 -> G2` `CAS` winner/loser + `ovf_scan` resolution, `H_OVF_CUR`
   bounce-back, and `k = 1` vs `k = 2^44 + 1` bit-0 tag round-trips), interleaved 2-sender `generic.s`
   `INBOX_LOCK` mutual exclusion, table builds, and map disjointness, never production runtime or RTL.
5. **Shared read-only table banks (`Z_TRIG`, `Z_ACT`, `T_FWD_APERTURE`, `K6_AP_A/C`, `SQ_T0/1/2`, `BETA_T0/1/2`) and passive-wire `(bank, row)` window-base latches (`fabric.md` Section 2.3):**
   Using the same passive-wire base-window concatenation primitive as `B_LATCH -> YVIEW` (zero ALU, zero adders, zero auto-increment), `G` maps compact local windows `Z_TRIG` (`[0x0900..., 0x0900...3c00)`, `15 KiB`, `60 x 256 B`), `Z_ACT` (`[0x0900...4000, 0x0900...4500)`, `1,280 B`, `5 x 256 B`), `H_ACT_APERTURE` (`12 KiB` = `3 x 4 KiB` sub-windows `H_ACT_0/1/2` at `0x7100...0000/+0x1000/+0x2000`), `SQ_T0` (`256 B` at `0x7400...`: `+0..+63` `SQ_M2` `LD64B`, `+64..+79` `SQ_M0` `16-B` `LDP`, `+80..+95` `SQ_M1` `16-B` `LDP`, `+192..+255` `SQ_0` `LD64B`), `SQ_T1/2` (`64 B` each at `0x7600...`/`0x7800...`), and `BETA_T0/1/2` (`64 B` each at `0x7a00...`/`0x7a20...`/`0x7a40...`), alongside `128-B` `K6` `T_LATCH` (`[0x0c00...09c0, 0x0c00...0a40)` for `FAM 300..311` + 4 zero-pad tail words) and the 12 64-PiB `K = 6` apertures `T_FWD_APERTURE` (`[0xf800..., 0xfa00...)`), `K6_AP_A` (`[0x0100..., 0x0800...)`), and `K6_AP_C` (`[0x0d00..., 0x1000...)`). One `ST64B` at `Z_TRIG(j)` passively wires `(w0..w7)` into the `65-B` active 5-bank latch; one `ST64B` at `H_ACT_{0,1,2}` passively wires `(w0..w5)` into the `132-bit = 17-B` `(h_d1, h_d2, h_bkt)` latch (`CAS` at `H_ACT_0` -> `s_0`, `STP` at `H_ACT_0+16` -> `s_1` / `s_1+8`, cold local `LDR` at `H_ACT_0+8` -> `s_1`); one `ST64B` at `SQ_T0_BASE` latches the `372-bit = 47-B` `(z[255:0], s_raw[115:0])` key register feeding all 6 `SQ` windows (incl. `117-bit` `w1[51]`-split `SQ_2`); one `ST64B` at `BETA_T0_BASE` wires `v` into `32-B` `BETA_0..2`. Combined with `96-B` `K6` `T_LATCH`, `12-B` `B_LATCH`, and `2-B` `POOLREG`, `G`'s total active local latch state is `271 B` (all counted in `FABRIC_BYTES`).
   `[0x0c00...0a40, 0x0c00...0a50)` (`B_LATCH`, `16 B/G`) latches `(owner_sub, bank_slot)` (decoding uniquely to 68-bit role-`B` bank `(owner_sub << 5) | bank in [0, 2^68)` and slot `slot in [0, 2^26)`) to target `B_DATA[slot]` at `YVIEW` (`38 TiB`) and `B_META[slot]` at `B_META_AP` (`[0x0c00...0a80, 0x0c00...0a90)`, `16 B/G`, AXI5 `LDADD #1` + `LDP`).
   There are `N_T = 2,834,360,675,993,913,896,468,480` (`<= 2^81.2293`) passive table banks (`N_T_Z128 = 120 * 2^73` 128-TiB `Z_0`/`Z_1`, `N_T_Z64 = 180 * 2^73` 64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`, `N_T_64P = 645,636,042,579,834,306,560` 64-PiB `K6_32`/`K6_8`, `N_T_SQ0 = 2^65` 64-PiB `SQ_0`, `N_T_SQ1 = 2^65` 64-PiB `SQ_1`, `N_T_SQ2 = 2^67` 64-PiB `SQ_2`, `N_T_SQM0 = 2^46` 64-PiB `SQ_M0`, `N_T_SQM1 = 2^51` 128-TiB `SQ_M1`, `N_T_SQM2 = 2^66` 64-PiB `SQ_M2`, and `N_T_BETA = 2^40 + 2^39 + 2^39 = 2^41` 4-PiB `BETA_0`/`BETA_1`/`BETA_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`tbld_p1_dir_pp`/`tbld_p1_dir_pm`/`tbld_fe1`/`tbld_o2_fe1_dir`/`tbld_sq_dir`/`tbld_sq2_dir`/`tbld_sq_m0`/`tbld_sq_m2`/`tbld_beta448`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and two-stage barriers (`T_SQ_BARRIER` for pre-Phase-0 global `SQ_0..2`/`SQ_M0..M2`/`BETA_0..2`, `T_BUILD_BARRIER` for post-Phase-0 `FAM 0..311`). Reads are priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; 20 non-RAM decode aliases `POOLREG`,
`YVIEW`, `K6_AP_A`, `Z_TRIG_APERTURE` (`15 KiB`), `Z_ACT_APERTURE` (`1,280 B`), `H_LATCH` (16 B), `T_LATCH` (128 B), `B_LATCH` (16 B), `B_META_AP` (16 B), `K6_AP_C`, `H_ACT_APERTURE` (12 KiB), `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_FWD_APERTURE`, `SQ_T0_APERTURE` (`256 B`), `SQ_T1/2_APERTURE` (`64 B` each), and `BETA_T0/1/2_APERTURE` (`64 B` each) are checked
pairwise disjoint and disjoint from all 7 backed regions on `G` by `c_service_decode`, 27/27 intervals on `G`). Each role
also carries a conservative `PROGRAM_BYTES + 2 MiB` reserve beyond its interval sum. There is no
relay role `R` (`N_REL = 0`).

**B**: 9,223,372,039,060,193,280 charged bytes per endpoint (`<= 2^63.0001 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x8000000000000000` | 9,223,372,036,854,775,808 |
| `B_META` | `0x8000000000000000` | `0x8000000080000000` | 2,147,483,648 |
| `B_INBOX` | `0x8000000100000000` | `0x8000000101000000` | 16,777,216 |
| `B_CTRL` | `0x8000000200000000` | `0x8000000201000000` | 16,777,216 |
| `B_CODE_GENERIC` | `0x8000000400000000` | `0x8000000401000000` | 16,777,216 |

**G**: 8,405,034,996,439,717,728 charged bytes per endpoint (`<= 2^62.8660 B`; zero private generator lookup tables and zero local `Y`-staging RAM, `7` backed regions).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x2e0000000000` | 4,398,046,511,104 |
| `CN` | `0x540000000000` | `0x35adc42000000` | 851,968,000,000,000 |
| `CNM` | `0x8000000000000` | `0x8044aa2000000` | 4,718,592,000,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf5019ba543100f20` | 452,609,073,745,696 |

**H**: 6,202,345,120,882,688 charged bytes per endpoint (`<= 2^52.4618 B`; `CAND_CAP = 2^36`, quarter-zeroed `512-TiB` `HH_INLINE` + half-zeroed `8-TiB` `HH_OVF`).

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

**T**: `Z_0`/`Z_1` 128-TiB bank (`FAM in 0..119`): `140,737,514,831,872 B` (`T_BYTES`);
`Z2_0`/`Z2_1`/`ZZ2_W2` 64-TiB bank (`FAM in 120..299`): `70,368,770,654,208 B` (`T_64T_BYTES`);
compact 64-PiB `K6_32`/`K6_8` bank (`FAM in 300..311`): `72,057,594,064,404,480 B` (`T_64P_BYTES`);
global `SQ_0` 64-PiB bank (`[0x7400..., 0x7500...)`): `72,057,594,064,404,480 B` (`T_SQ0_BYTES`);
global `SQ_1` 64-PiB bank (`[0x7600..., 0x7700...)`): `72,057,594,064,404,480 B` (`T_SQ1_BYTES`);
global `SQ_2` 64-PiB bank (`[0x7800..., 0x7900...)`): `72,057,594,064,404,480 B` (`T_SQ2_BYTES`);
global `SQ_M0` 64-PiB bank (`[0x7c00..., 0x7d00...)`): `72,057,594,064,404,480 B` (`T_SQM0_BYTES`);
global `SQ_M1` 128-TiB bank (`[0x7d00..., +2^47)`): `140,737,514,831,872 B` (`T_SQM1_BYTES`);
global `SQ_M2` 64-PiB bank (`[0x7e00..., 0x7f00...)`): `72,057,594,064,404,480 B` (`T_SQM2_BYTES`);
global `BETA_0`/`BETA_1`/`BETA_2` 4-PiB banks (`[0x7a00..., 0x7a10...)`, `[0x7a20..., 0x7a30...)`, `[0x7a40..., 0x7a50...)`): `4,503,599,653,847,040 B` (`T_BETA0_BYTES`).
All 312 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0..2_MEM_REGIONS`, `T_SQM0..M2_MEM_REGIONS`, `T_BETA0..2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^68`
sub-banked archive banks `B`, `N_T_Z128 = 120 * 2^73` (128-TiB `Z_0`/`Z_1`), `N_T_Z64 = 180 * 2^73` (64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`),
`N_T_64P = 645,636,042,579,834,306,560` (64-PiB `K6_32`/`K6_8`), `N_T_SQ0 = 2^65`, `N_T_SQ1 = 2^65`, `N_T_SQ2 = 2^67`, `N_T_SQM0 = 2^46`, `N_T_SQM1 = 2^51`, `N_T_SQM2 = 2^66`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`
(`N_T = 2,834,360,675,993,913,896,468,480`).
Total peak memory is `1,922,604,451,170,872,376,662,294,257,157,511,847,614,304` bytes (`<= 2^140.464042 < 2^142`,
dominated by `N_HOME * H_BYTES <= 2^140.4618 B`; `N_BANK * B_BYTES <= 2^131.0001 B` `~0.1416%`, total `T` memory is `<= 2^128.0280 B` `~0.0180%`, `FABRIC_BYTES <= 2^108.3351 B`).

## 3. Even/Odd 6D Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Coordinate Ring, `SQ_TBL`, Asymmetric 5-Bank Joint `ZZ2_W2`, `MUL_F128`, and 12-FAM Joint-Packed `K = 6` (`K6_32`/`K6_8`)

All decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 720 real secp256k1 leaves (`2 Y x 60 X x 6` leaves):
0. **Zero-Multiply `w1[51]`-Split Middle-`m` `SQ_TBL` (`kernels/leaf.s`, 31 instructions w/ global `SQ_0..2` & `SQ_M0..M2`; runs once per incidence in `EO_INC` while preserving `x22..x27` and `x29`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` as `z = a + 2^115*m + 2^141*b = P_0 + 2^72*P_1 + 2^166*P_2` (`a = z[114:0] < 2^115`, `m = z[140:115] < 2^26`, `b = z[255:141] < 2^115`, `s = a + b < 2^116`; `P_0 = z[71:0]`, `P_1 = z[165:72]`, `P_2 = z[255:166]`), using `(SQ_T0_BASE, SQ_T2_BASE, SQ_T1_BASE)` pre-loaded in `(x20, x21, x27)` by `EO_INC`:
   - Computes raw `s_raw = {w5[51:0], w4}` via `extr/lsr/adds/adc` directly on unmasked `w1` (zero `and` mask; `w5[51] = w1[51] ^ s[115]`), issues one `st64b x8, [x20]` at `SQ_T0_BASE` to passively latch `(z, s_raw)` (`47 B`, feeding `117-bit` `bank_sq2 = {w1[51], w5[51:0], w4[63:50]}` to `2^67`-bank `SQ_2` with zero decoder ALU), loads `SQ_M2[m, P_2]` (`ld64b x12, [x20]`: `w0 = SQ_T0_BASE+192`, `w1 = H*C0`, `w2..3 = L_2[255:128]`), reads `SQ_M0[m, P_0]` (`ldp x1, x18, [x20, #64]`) and `SQ_M1[P_1]` (`ldp x19, x28, [x20, #80]`), sums into `(x4, x2, x5, x6)` (`SQ_M2_ADD_BAD < 2^-59.41`), loads `SQ_0[a]` (`ld64b x14, [x12]`, `w4 = SQ_T1_BASE`, `w7 = SQ_T2_BASE`), `SQ_1[b]` (`ld64b x12, [x27]`), and `SQ_2[w1[51], s_raw]` (`ld64b x12, [x21]`, `w6..7 = G34_SCRATCH_K6+384/+3712` into `x18, x19`), folding with `madd x15, x7, x0, x20` (`SQ_FOLD_BAD < 2^-26.41`) to output `2^-116*z^2 mod p` in `(x15, x12, x13, x14)`.
1. **Asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`) w/ passive-wire `(bank, row)` `Z_TRIG`/`Z_ACT` `st64b x8, [x22]`, 3-block ping-pong `EO_INC_BODY_CORE`, `C1BSPLIT` 3-word packing, `K6_PREP_TAIL` `[sp-128]` 1-`ld64b` cache, `-Y` retention `(x12, x13)`, live `(x1, x30)` `(bE0 + bO0)` + `MUL_F128_O2_IP`, single-line `EM_NL` (`[x29,#448]` w/ `x19 = sp - 64`) + uniform `Rt={x2,x6,x22}` `NETS_POS/NEG` + `H_ACT_0/1/2` (`EMIT=4`), & fused zero-`b` `cbz`-exit `EO_INC` (`kernels/leaf.s`, `511.5` mean hot base insns/inc — `511` odd, `512` even — under 3-insn 2-torus `argmax`):**
   once per `Y` inside `K6_PREP_TAIL`, `sub x4, sp, #128; ld64b x6, [x4]` loads all 7 `sp`-pointers (`sp+64..sp+384`, `sp-64`) pre-written by `WORDS_LIVE` in 1 load, storing `(sp+64, sp+128)` at `[x29, #384..#399]`, `sp+192` at `[x29, #440]`, `sp-64` at `[x29, #488]` (`EM_NL` word 5 -> `x19`, freed by 64-bit `CAS`), `(sp+256, sp+320)` into Slice-1 `[x29, #3752..#3767]`, and `sp+384` into Slice-2 `[x29, #3824]`. Entering `EO_INC`, even-aligned `C1BSPLIT` 3-word packing loads the per-`X_j` aperture line directly via `ld64b x20, [x19]` (odd `j`) or `x21 = x29 + 320` `ld64b x8, [x21]; ld64b x20, [x14]` (even `j`) before 31-insn `w1[51]`-split `SQ_TBL` (whose `SQ_2` read places `x18 = x29+384`, `x19 = x29+3712`). One `st64b x8, [x22]` at `Z_TRIG(j)` passively wires all 512 bits of `(z, 2^-116*z^2)` into the active 5-bank latch; Slice 0 reads `[x22]..[x26]`, then 1 `ld64b x20, [x18]`, Slice-1 `ld64b x10, [x19]` (`x17 = x29+3776`), and Slice-2 `ld64b x22, [x17]` (`w7 -> x29`), keeping `(bE0 + bO0)` live in `(x1, x30)` across Slice 2 via in-place `MUL_F128_O2_IP` and leaving `(x12, x13)` holding `-Y`'s `E_E - E_O` torus pair across `+Y` `NETK_Z`/`NETK_B0_Z`:
   - **`Z_0`/`Z_1` (`FAM 0..119`, `103` + `103` = `206` bits of `z`):** `Z_0(j)` (`FAM 2*j`, `128 TiB`, `64b` bank `w3 = z[255:192]` + `39b` row `w0[38:0] = z[38:0]`, step `1`), `Z_1(j)` (`FAM 2*j+1`, `128 TiB`, `64b` bank `{w2[51:38], w1[63:39], w0[63:39]}` + `39b` row `w1[38:0] = z[102:64]`, step `2^64`). Each 256-B row stores `+0..+127` `(E_0, E_2, O_0, O_1)(z)`, `+128..+159` zeroed padding (ignored), and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z)), round_fe1(-E_1(z)))` (built by `2x 4096x tbld_p1_dir_pp/pm + 4096x tbld_fe1`).
   - **`Z2_0`/`Z2_1` (`FAM 120..239`, `102` + `102` = `204` bits of `z^2`):** `Z2_0(j)` (`FAM 120+2*j`, `64 TiB`, `64b` bank `w6 = z^2[255:192]` + `38b` row `w4[37:0] = z^2[101:64]`, step `2^64`), `Z2_1(j)` (`FAM 120+2*j+1`, `64 TiB`, `64b` bank `w7 = z^2[63:0]` + `38b` row `w5[37:0] = z^2[165:128]`, step `2^128`). Each 256-B row stores `+0..+159` `(E_0, E_2, O_0, O_1, O_2)(z^2)` and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z^2)), round_fe1(-E_1(z^2)))` (`E1_0 = a` folded into `Z2_0`, built by `2x 4096x tbld_p1_dir_pp/pm + 2048x tbld_o2_fe1_dir`).
   - **Joint `ZZ2_W2` (`FAM 240..299`, `102` residual bits = `50` bits `z[191:180] U z[165:128]` + `52` bits `z^2[191:166] U z^2[127:102]`):** `ZZ2_W2(j)` (`FAM 240+j`, `64 TiB`) takes `64b` bank `{w5[63:38], w4[63:38], w2[63:52]}` and `38b` linear row `w2[37:0] = z[165:128]`. Because all 52 `z^2` bits sit inside the bank latch, `z^2` (and `O_2`) is constant across every row of a bank (`o2_d = 0`), so `ZZ2_W2(j)` is **1D linear in `r`** with step `cZ * 2^128` and builds via unified `2x 4096x tbld_p1_dir_pp/pm + 4096x tbld_fe1` (loading constant 4-word `o2_0` from `desc + 192` into `x8..x11` with `fa, fb` in `x2, x3`, `TBLDFE1_FIX = 74`).
   - **Carry folds (`k_madd = 5`, `top <= 4`) & own-call `FDX_UB` on `inv(Q_h)`:** each of `E_0, E_2, O_0, O_1` sums 5 non-canonical 5-bank terms (`top <= 4`, `w = 5`, while `O_2` sums 3 terms `top <= 2`, `w = 3`) folded in 1 unchecked `madd` instruction each (and `E_1` sums 5 128-bit torus pairs with zero modular fold, keeping `WL = 118`). `PAIR7C`/`PAIR7C_I` uses own-call `FDX_UB` on `inv(Q_h)` (`WLT[9] = (36, 2^66 + 1, 2)`) while keeping checked `FDX_B` on `inv_acc` (`20` checked `FDX` sites/`Y`); every `SHX_B` fixup is metered and every `SHX` overflow on both branches `{r, r_drop}` is excluded in `D_SITES` (`mult = 72`). On `G_0`, `r = 1/Q_h in [C0, p)` gives the schedule-independent two-branch envelope `M_env` (`E_bad_Q(Y) := {r mod 2^128 < (2^66 + 1)*C0}`: false => deterministic `r`; true => fixed `{r, r_drop}` with `r_drop == r - 2^128 mod p`), so `M_actual(U) subseteq M_env(U)` pointwise under every schedule. Across `12` unchecked sites (`10` `WLT` w/ `WLT[1] = (6, 2^64 - 3, 2)` + `SQ_M2_ADD_BAD` + `SQ_FOLD_BAD`), exact `e_R = 0` finite-pole degree `2` cancellation yields 8-regime pole degrees `(9, 21, 60, 72, 69, 69, 120, 120)` (`sum = 540`) and `4*32 = 128` modes, giving `D_M = 86,400`, `D_M_MAX = 103,680`, `D_WLT <= 2^-22.4263`, and separate-branch `P^1(F_p)` Bombieri 2-drop + 14-tail-pair 4Q splitting yields `_WLT_P_2UP <= 2^-50.9835`, `WLT_SYM_4Q <= 2^-16.0113`, `WLT_PAIR_COEF <= 2^-15.9779`.
2. **Packed 48-B all-positive `F_fast` + split partial-product 22-instruction `MUL_F128` (`kernels/leaf.s`), `[x29,#0..63]` `st64b x8/x16,[x29]` scratch reuse, `(x12, x13)` `-Y` retention, live `(x1, x30)` `(bE0 + bO0)` + `MUL_F128_O2_IP`, `emreg_odd` at `G34_SCRATCH_K6 + 3840`, & uniform-`Rt` `NETS_POS/NEG` + `H_ACT_0/1/2` emission:**
   given a 4-limb folded residue `v in [0, 2^256)` (`E_0, 2^116*E_2, 2^-58*O_0, 2^-58*O_1, 2^58*O_2`) and 10 6-limb `F_fast(c)` (`0 <= 2^384*c/p - F_fast(c) <= _EPS_FFAST = 1 + 7/2^19` across all-positive `FFAST_STORE`, `BETA_TBL_STORE`, and Slot-6 `F_448(+U0) + B_448(+U0) -> -beta^2*U0` via `FFAST_STORE_S7` with `U0 = 2^58*y_Y`) constants (`b, beta*b, 2^-116*b^2, 2^-116*beta*b^2, b*U0, beta*b*U0, -beta^2*U0, +U0, 2^-116*b^2*U0, 2^-116*beta*b^2*U0`) packed at 48-B stride with `sp+448` at `[512]`, `G34_SCRATCH_K6 + 3840` (`emreg_odd`, `[H_ACT_1, H_ACT_0, w2|1, w3, 0, H_OVF_CUR, H_ACT_2, x29+320]`) at `[624]`, and `x29+448` (`emreg_even`, `[..., sp-64, H_ACT_2, H_OVF_CUR]`) at `[632]`, `MUL_F128` computes the 22-instruction bounded-error 128-bit torus approximation `(oH, oL)` to `2^128 * frac(c * v / p)` (`c_L <= 7`, `_MUL_RH128 = 7 + MUL_RL_MAX/2^64`, `MUL_RL_MAX < 8 + 2^-16`, `WH = 105, WL = 118, NWIN = 1,284, D_LAB_SYM <= 2^-11.3051`). Odd `EO_INC` loads `emreg_odd` via `ld64b x14, [x10]` (`x19 = H_OVF_CUR`), even `EO_INC` loads `emreg_even` via `ld64b x14, [x11]` (`x19 = sp - 64`, `x21 = H_OVF_CUR`), eliminating `H_OVF_CUR` materialization from every cold `CAS` hit handler (`6`-insn `HH_H_R` reading `[#32, 0]` from `[x29, #240]`, `H_HIT_DELTA = 6`, `H_HIT_DELTA_CROSS = 11137/2160`).
3. **Sub-banked `K_S = 54` (`N_BANK = 2^68`, `WK6_7 = (102,)*7`) 12-FAM `K = 6` (`FWD60_ONE`, `K6_PREP_HI_LATCH_60`, zero-spill `SPLIT3_BODY`, borrow-free `C1BSPLIT_BDAY`), strictly branchless conjugated `SQ_RAW` + `2^58*y` `secp_fe.s` (`WORDS`, `yround`, unrolled `fe_inv`), & 5-insn `s_hi >= 2^34` slice-filtered `B -> YVIEW` (`yconsume`):**
   12 compact 64-PiB `K = 6` families (`FAM 300..311`): `7` `K6_32` (`FAM 300..306`, `R = 45`, `20x tbld_p1_dir`, `2-MiB` `sub_fwd_const`, `XTBLD_PRIV = 0`) and `5` `K6_8` (`FAM 307..311`, `R = 47`, `5x tbld_p1_dir`). `FWD60_ONE` (`1,635` insns/`Y`) issues 2 `ST64B` writes to `T_LATCH` and evaluates `Q_0..Q_9` via `10 * LKFOLD4`. `K6_PREP_HI_LATCH_60` hoists `K6` `st64b` before 5x (`PAIR7C_I` + `PAIR7C`) using own-call `FDX_UB` on `inv(Q_0..Q_9)` inside `M_env` and checked `FDX_B` on `inv_acc`, reads `R_0..R_29` via `R_PAIR_CORE_BODY`, executes zero-spill `SPLIT3_BODY`, and runs borrow-free `C1BSPLIT_BDAY` + `C1B_FS_NB_PRE` + `NETK_Z` + `C1BSPLIT_BDAY_TAIL_{HI,LO}` (`40` `c1b_fix_*`, `0` `fs_bor_*`, `P_FS_BORROW = 0`) guaranteed borrow-free by `A_X < 2^246` (`K_MINE_FILT = 10`) and `yconsume`'s 5-insn entry filter skipping `s_hi < 2^34` (`A_Y = b^3 + 7 >= 2^246 > A_X` outside `6` wrap points `x^3 in [p-7, p)`, `D_WRAP_CHAIN = 6*L_CHAIN/(r-1)`).
   `secp_fe.s` is **strictly branchless and single-path** across all `56,002` instructions (`0` data-dependent branches; only `6` fixed-count loop/mode/tail branches total, verified statically and on adversarial witnesses in `bank_checks.py`): conjugated `SQ_RAW` (`SQ_RAW_BODY_H = 38`, `SQ_RAW_CAN_BODY_H = 46`, `fe_sqr1_nc_h = 48`, callable wrappers `fe_sqr_r = 56`, `fe_sqr_f = 60`; `SQ_TBL` returns `2^-116*v^2` directly, and fully unrolled `fe_inv = 11,286` conjugates `2^116` across all 255 squarings and 15 multiplications), `2^58*y` affine-chain invariant (chain `y` stored scaled by `2^58`, saving `2^58` rescale on every `yround` step via `18*95` setup in `CHAIN_SET = 2*GEN_MUL + 17*CHAIN_ADD + 18*95`), all-positive `FFAST_STORE`/`FFAST_STORE_S7` (eliminating `SUB_P` negations on odd slots), `YR_WORDS_NEW = 1,165` (incl. `23`-insn `YALLOC_B_BODY`, `EXPAND_K6_INPLACE`, and `emreg_odd` at `[Y_frame, #624]`), giving exact input-independent single-path counts `INV = INV_FAST = INV_MAX = 11,286`, `YR_FIX = YR_FIX_FAST = YR_FIX_MAX = 11,296`, `YR_BLK = YR_BLK_FAST = YR_BLK_MAX = 52,463`, and `YR_BLK_MINE = YR_BLK_MINE_FAST = YR_BLK_MINE_MAX = 16,461` (`c_cold_deterministic`, zero cold-branch expectation). In `ytransport.s:yconsume`, a 5-insn prefix (`lsr x4, x0, #53`) skips `s_hi < 2^34` (`NODES_SKIP = NODES/1024`, `NODES_ACT = (1023/1024)*NODES`, `EPS_SLICE_HI <= 2^-10 + 2^-114`, `SLICE_SURV_HI = 1 - EPS_SLICE_LO`); active clusters sweep `N_SUB = 1,024` sub-banks (`CHK = 2`, `SUB_OVERHEAD = 258`, `CHUNK_FIXED = 11,639`, `card54_y = 64`/ch, `Y_TRANSPORT = 0`). One-time `xframe_init` (`735` insns) populates `G34_SCRATCH_K6` (including `emreg_odd` at `+3840..+3903`).

### 3.2 Direct Lock-Free `G -> H` `CAS`, Quarter-Zeroed `HH_INLINE` + 7-Insn `SWP` `HH_OVF` `ovf_scan`, and Direct `H <-> G` Protocol

- **Quarter-zeroed 4-strip 173-bit `(23, 18, 20, 20)` bucket-resolved labels (`p44`) and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `bkt = ~p[61:18]` (44b contiguous quarter-zeroed `HH_INLINE` slot index passively wired by `ST64B` to `H_ACT_{0,1,2}` into two 8-KiB-block addresses: `s_0 = {16'h7100, 3'b0, h_bkt[43:8], 2'b00, h_bkt[7:0], 3'b000}` in the zeroed `[0, 2048)` quarter for 8-B `CAS` `w2`, and `s_1 = {16'h7100, 3'b0, h_bkt[43:8], 1'b1, h_bkt[7:0], 4'b0000}` in the unzeroed `[4096, 8192)` half for 16-B `STP` `(w3, q)`, merging only `4` contiguous top strips `p[63:62] in {0..3}`; `HB = 44`, `HB_OVF = 38`, `G = 64`), `q[63:23] = H_hat(v)[63:23]` (41b, `MH_A = 23`, `KEYBITS = 85`, exact `KB_173 = KB(173)` certified by `c9_kb` and Factor-96 `c9_kb_173`). Fused `bwd` sets **bit 0** of `w2` (`orr x3, x3, #1; str x3, [x29, #464]`)
  so `w2` is strictly nonzero even at `g = 0, k = 1` while holding all 45 bits of `k - 1` (`w2[61:17]`);
  `reqh` tests `tbz x14/x15, #63` to distinguish inline `s_1` (`ldr x3, [s_1]`, `s_0 = (s_1 & ~0x1ff0) + ((s_1 & 0xff0) >> 1)`, `ldr x2, [s_0]`) from `R2_OVERFLOW` (`ldp x2, x3, [rec]`), extracts `c, m` via `ubfx`/`bfi` (`G_id = (w3[43:0] << 14) | w2[16:3]`), and packs `[1, H_lo, H_hi, w2, w3, reply_va]` (advancing `reply_va` by
  `16,384` bytes via `REQPUT_P4` `add x13, x13, #0x4000`, holding all `15,360 = 60 * 256` bytes per `G`) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
  `REQ_64B` (`[0x8000..., 0xf4a0...)`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`) and `sendh` reads `(H_lo, H_hi, reply_va)` exclusively from `REQ_64B` to return
  all `480` 32-byte messages (`15,360` B) for the `MX = 60` `X_j` values.
- **12-KiB passive-wire `H_ACT_0/1/2` `ST64B`/`CAS`/`STP` + 3-zone `+-1 MiB` `.text` `EM_J`/`EM_D_TO`/`HH_H_R`/`HH_S` (`leaf.s`) and 1792x+56 compacted 7-insn `SWP` half-zeroed `HH_OVF` `ovf_scan` (`route.s`):**
  hot `CAS` emission takes `EMIT = 4` insns/leaf (`st64b \rt, [\trg]` at `H_ACT_{0,1,2}` passively wiring `(h_d1, h_d2, h_bkt)` + `cas x18, x16, [x15]` + `cbnz x18, \zlbl` + `stp x17, \q, [x15, #16]` for `EM_J`, or `st64b/cas/cbz x18, \tgt` with deferred `stp x17, \q, [x15, #16]` at `\tgt` (`rep0_*`, `rem0_*`, `rem1_*`, `rem2c_*`) for `EM_D_TO`, storing `(w3, q)` at `(s_1, s_1 + 8)` in the unzeroed `[4096, 8192)` half strictly write-before-read across all `2^44` buckets).
  Cold `CAS` hit (`6`-insn `HH_H_R` via `HH_S` wrapper, live `\cr = H_OVF_CUR` in `x19` odd via `emreg_odd` / `x21` even via `emreg_even`) executes `ldp \t2, x18, [x29, #240]` (simultaneously loading `\t2 = #32` and restoring `x18 = 0`), `ldadd \t2, x28, [\cr]`, `tbz x28, #63, \dlbl`, reads the locally latched `s_1` via `ldr \t2, [x15, #8]` (zero fabric traffic), and writes `stp x16, x17, [x28]; stp \q, \t2, [x28, #16]` (exact 16-B-aligned `HH_INLINE` payload VA `s_1` in word 3 of `R2_OVERFLOW`), giving net delta `+5` (`6 - 1`, skipping `EM_J`'s hot `stp`) across `1,823` `EM_J` handlers and `+6` (`6 + 1 - 1`, taking `EM_D_TO`'s `b` jump) across `337` `EM_D_TO` handlers (`2,160` handlers total, with `NETK_Z_FS`/`NETK_Z_E0A` inlining `EM_J` + `C1B_FS_NB_PRE`/`BWD_R2_PREFIX` on `81` `em0`/`em1` handlers) arranged in a 3-zone `.text` layout (`COLD_A1` / `HOT_A` / `COLD_MID` / `HOT_B` / `COLD_B2`, all `cbz`/`cbnz`/`b.hs`/`b.lo`/`b.ne 1b` inside `+-1 MiB`). Exhaustive iterative 3-color DFS topological DP across both passes (`2Y_loop`/`2Y_exit` + odd-entry `1Y_b_loop`/`1Y_b_exit`) over `[lo_, lo_b_] + 2,160 hh_*` proves zero cycles, pure 1D factorization `(0, 2, 2)` across all `720/720` leaves (`719` `(0, 2, 2)` + `1` `(0, 2, 1)` on exit, exact `PJ_BASE = 4/3`), exact factor equality `dp[hh][1] == dp[miss][1]` at every `cbnz`/`cbz` callsite (including all cold hit handlers), and purely-1D-safe cross-group max `H_HIT_DELTA_CROSS = 11137/2160` (identical on `2Y_loop` and `2Y_exit`, max single delta `6 == H_HIT_DELTA`, plus explicit 1D boundary-strip term `H_HIT_CROSS_BND <= 2^111.0458` in Row 16). End-of-group 1792x (`32 x 56`) + `56`-rec tail compacted `ovf_scan` runs 7-insn `SWP` `OVF_REC` (`OVF_SCAN_REC = 12577/1792`, `OVF_SCAN_GRP = 178`, `HB_OVF = 38`, `G = 64`, `x16 = 0x7000_07ff_ffff_eff0`, `x20 = 1 << 23`, `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6`, `OVF_INL_HIT = 9`, `OVF_VER = OVF_VER_FALSE = 8`, `OVF_LS1 = 13`, exact 4-strip `KB_173`).
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^246` (`K_MINE_FILT = 10`, `tst x12, #0xffc0000000000000`, `XEMIT_SKIP = 7` insns/pt, `NBATCH_MINE = 8 * 24,000,000 * 256 = 49,152,000,000`) and emits 172 contiguous bits `A[245:74]` (`XEMIT_EMIT_EXTRA = 11`) into `R2_OVERFLOW` (`HH_INLINE` untouched), making `FS` strictly borrow-free (`P_FS_BORROW = 0`) on all active slices `s_hi >= 2^34` outside `6` wrap points (`D_WRAP_CHAIN = 6*L_CHAIN/(r-1)`);
  `ovf_scan_p0` (`OVF_P0_REC = 6`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 8`), `pfilt` (`<= 50`, `1 <= delta <= 2^64 - 5`, `M_MINE_BUCKETS = 1025 * 2^172` partitioning each `2^74`-cell into `1024` width-`(2^64 - 4)` + `1` width-`4096` buckets with zero cell straddling), `ptick` (`PF_CAND = 288`), and `psel_global` (`PSEL_POOL = PSEL_STATIC_CEILING = 24,740,672,569,344`) select `K_NEED_MINE = 15,360` globally chain-disjoint, distinct-`A` pairs (`MU_POOL_LO >= 16,714.7575`, `E_MINE <= 2^117.7544`, `POIS_LT_K <= 2^-81.2466`, `P_TKT_TAIL <= 2^-256`, `P_FAIL_ALL_POOLS <= 2^-52.5693`, `P_MINE_CAPS <= 2^-57.6352`, `P_BAD_X <= 2^-158.5391`);
  `hh_ovf_clr` (`HH_OVF_CLR_FIX = 15`, `HH_OVF_CLR_REC = 6`) and `yhome_reset` (`H_RESET_INIT = 20`) restore clean home state before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 210*CH = 440,401,920`
  (`K = 6`, `MX = 60`, `FIX_SITES_Y = (SHX=180, FDX=20, FS=0, BLK=10)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.0080`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 120 inc, 0 fixups; 128x unroll + 12-FAM `K6_32`/`K6_8` + `sub_fwd_const` 5x-`A^6` `FWD60_ONE`) | `3,298` | `3,298` (`FWD_INC = 104641/3840`, `FWD_FIX = 28`, `fwd(0) = 19`) | `0` |
| Fused `bwd` (2 Ys = 120 inc, 720 leaves, 0 hits/fixups; `2x E60`, zero-spill `SPLIT3`, borrow-free `C1BSPLIT`+`NETK_Z`, own-call `FDX_UB` + checked `inv_acc` `FDX_B` in `PAIR7C`, `31`-insn `SQ_TBL`, `MUL_F128`, `H_ACT` `EM_D_TO`) | `[78,861, 80,461]` | `BWD_BASE_2Y = 78,831`, `BWD_INC_BASE = BWD_INC = 78831/120` (incl. `EMIT_INC = 24`), `6*PJ_MEAN_SURV` (`PJ_BASE = 4/3`, `FB_FIX = 61`), `BWD_FIX = 33`, `KEY_INC = 0` | `>= 0` |
| 12-KiB `H_ACT_0/1/2` `ST64B` + `EM_J`/`EM_D_TO` hot `CAS` (`stp x17, \q, [x15, #16]`) | `4` / leaf | `EMIT = 4` (`EMIT_INC = 24`) | `0` |
| `hh_cold` `CAS`-hit delta (`2,160` handlers, `6`-insn `HH_H_R` via `x19`/`x21=H_OVF_CUR`, `[x29,#240]` `[#32,0]`, local `[x15,#8]`, norm/sat) | `5,6` / `+1` sat | `H_HIT_DELTA = 6`, 1D-safe `H_HIT_DELTA_CROSS = 11137/2160` + `H_HIT_CROSS_BND`, `+1` sat in `W_DET_MAX` | `>= 0` |
| `ovf_scan` marginal (1792x+56 7-insn `SWP` `HH_OVF` `OVF_REC`, `MH_A = 23`) | `12577/1792` (`7.018415`) | `OVF_SCAN_REC = 12577/1792` (`OVF_SCAN_GRP = 178`) | `0` |
| `ovf_chain` visit / FA / sib-rej / emit / `OVF_IH` (`L=1..3: 6/18/35`) | `6 (+12,+17) / 0 / 7..8 / 13 / 9` | `OVF_CHAIN_VISIT = 6`, `OVF_FA_GUARD = 0`, `OVF_VER = OVF_VER_FALSE = 8`, `OVF_LS1 = 13`, `OVF_INL_HIT = 9` | `>= 0` |
| Phase-0 `A(X)<2^246` 172-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` (rec / visit / ver / emit) & `hh_ovf_clr` | `6 / 7 / 3 / 8` & `6` | `OVF_P0_REC = 6`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 8`, `HH_OVF_CLR_REC = 6` (`FIX = 15`) | `0` |
| `zero16384` quarter-zeroing pass (`2x Z8192`: 16,384 `DC ZVA` at 8-KiB stride, 32 MiB zeroed / 128 MiB VA) | `32,770` | `ZERO_PASS = 32,770` (`ZW = 4,194,304`) | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, `1 <= delta <= 2^64 - 5`, AAPCS64-safe) | `<= 50 + 17 + 13` | `PF_CAND = 80 + 2*104 = 288` | `0` |
| `psel_global` (`2^22`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^23`) | `<= 24,740,672,569,344` | `PSEL_POOL = PSEL_STATIC_CEILING = 24,740,672,569,344` | `0` |
| `secp_fe.s` strictly branchless single-path conjugated `SQ_RAW` + `2^58*y` (`fe_sqr_r/f`, unrolled `fe_inv`, `WORDS`, ordinary/mining `yround`) | `56/60/11,286/1,165/52,463/16,461` | `INV = 11,286`, `YR_WORDS_NEW = 1,165`, `YR_FIX = 11,296`, `YR_BLK = 52,463`, `YR_BLK_MINE = 16,461` (exact single-path, `c_cold_deterministic`) | `0` |
| `ystage.s` + `ytransport.s` (`YALLOC_B_BODY`, 5-insn `s_hi < 2^34` skip, 1,024-sub `yconsume`/`ychunk`) | `5` skip; `64`/ch; `192`/sub; `286`/chunk | `card54_y = 64`/ch, `SUB_OVERHEAD = 258`, `CHUNK_FIXED = 11,639` (`Y_TRANSPORT = 0`) | `>= 0` |
| `pointer_init.s:xframe_init` (`G34_SCRATCH_K6` setup incl. `emreg_odd` + `2-MiB` `sub_fwd_const` boot init) | `735` | `XFRAME_INIT = 735`, `FWD_CONST_INIT = 2,097,152` | `>= 0` |
| `Z_0/1` & `ZZ2_W2` (`2x tbld_p1_dir + unified tbld_fe1`) & `Z2_0/1` (`2x tbld_p1_dir + tbld_o2_fe1_dir`, `E_Z_CARRY = 0`) | `394+(1747183219729271/66383014526976)n` (`Z_0/1`), `394+(208594985613383/7902739824640)n` (`ZZ2`), `500+(165938121147822809/5397571300229120)n` (`Z2_0/1`) | Exact statically proven bounds in `T_SPEC`, `E_Z_CARRY = 0` | `>= 0` |
| `20x tbld_p1_dir` (`K6_32`, `K = 23,184`) & `5x tbld_p1_dir` (`K6_8`, `K = 36,802`) | `3,200+(208141564054835/1037234601984)n`; `800+(2027515757478383745/40464226925412352)n` | Exact statically proven bounds in `T_SPEC` | `>= 0` |
| `tbld_sq_dir`/`tbld_sq2_dir` (`SQ_0/1/2`), `tbld_sq_m0`/`256x clz tbld_sq_m2` (`SQ_M0..M2`), & `tbld_beta448` (`BETA_0/1/2`) | `<= 9.0897/9.0897/7.0646`, `<= 3.125/(513/128+8192/n)`, `15+(73/8)n` | Exact statically proven bounds in `T_SPEC` (`4`/`513/128` + `8,192` for `SQ_M0..M2`); `15 + (73/8)n` | `>= 0` |
| Full `clang -cc1as` (Homebrew LLVM 23.1.8) assembled variants (69/69 exit 0) + analytic | `5,118,896 + 262,144 = 5,381,040 B` | `5,505,024 B` (`PROGRAM_BYTES`, `5.25 MiB`) | `+123,984 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py` and cross-checked in `table_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `SQ_0` (`SQ_T0+192`, local `[0x7400..., 0x7500...)`, w4/w7 = `SQ_T1/T2_BASE`) | global (1 copy) | `115` (`R = 50`, bank `a[64:0]`) | 64 | 64 PiB | `1024x 9-insn tbld_sq_dir`: `<= 9.089685` | `2^65` |
| `SQ_1` (`SQ_T1`, local `[0x7600..., 0x7700...)`, w4..7 = `0`) | global (1 copy) | `115` (`R = 50`, bank `b[64:0]`) | 64 | 64 PiB | `1024x 9-insn tbld_sq_dir`: `<= 9.089685` | `2^65` |
| `SQ_2` (`SQ_T2`, local `[0x7800..., 0x7900...)`, w4..5 = `0`, w6..7 = `G34_SCRATCH_K6+384/+3712`) | global (1 copy) | `117` (`R = 50`, bank `{w1[51], w5[51:0], w4[63:50]}`) | 64 | 64 PiB | `1024x 7-insn tbld_sq2_dir`: `10014292309022699/1417545366110208` | `2^67` |
| `SQ_M0` (`SQ_T0+64` 16-B `LDP`, local `[0x7c00..., 0x7d00...)`) | global (1 copy) | `98` (`R = 52`, bank `{m, P_0[71:52]}`) | 16 | 64 PiB | `16x tbld_sq_m0`: `4` | `2^46` |
| `SQ_M1` (`SQ_T0+80` 16-B `LDP`, local `[0x7d00..., +2^47)`) | global (1 copy) | `94` (`R = 43`, bank `P_1[93:43]`) | 16 | 128 TiB | `16x tbld_sq_m0`: `4` | `2^51` |
| `SQ_M2` (`SQ_T0+0` 64-B `LD64B`, local `[0x7e00..., 0x7f00...)`, w0 = `SQ_T0+192`) | global (1 copy) | `116` (`R = 50`, bank `{m, P_2[89:50]}`) | 64 | 64 PiB | `256x clz tbld_sq_m2`: `513/128` (+ `8,192`/bank) | `2^66` |
| `BETA_0` (`BETA_T0` `[0x7a00..., 0x7a10...)`, pre-biased `-3*2^45`) | global (1 copy) | `86` (`R = 46`, bank `v[85:46]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^40` |
| `BETA_1` (`BETA_T1` `[0x7a20..., 0x7a30...)`) | global (1 copy) | `85` (`R = 46`, bank `v[170:132]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `BETA_2` (`BETA_T2` `[0x7a40..., 0x7a50...)`) | global (1 copy) | `85` (`R = 46`, bank `v[255:217]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `Z_0` (60 x `X_j`, `FAM 2*j` in `0..118`) | per-pool (`512`) | `103` (`R = 39`, 1D `z[38:0]`) | 256 | 128 TiB | `2*tbld_p1_dir + 4096x tbld_fe1`: `1747183219729271/66383014526976` | `60 * 2^73` |
| `Z_1` (60 x `X_j`, `FAM 2*j+1` in `1..119`) | per-pool (`512`) | `103` (`R = 39`, 1D `z[102:64]`) | 256 | 128 TiB | `2*tbld_p1_dir + 4096x tbld_fe1`: `1747183219729271/66383014526976` | `60 * 2^73` |
| `Z2_0` (60 x `X_j`, `FAM 120+2*j` in `120..238`) | per-pool (`512`) | `102` (`R = 38`, 1D `z^2[101:64]`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `165938121147822809/5397571300229120` | `60 * 2^73` |
| `Z2_1` (60 x `X_j`, `FAM 120+2*j+1` in `121..239`) | per-pool (`512`) | `102` (`R = 38`, 1D `z^2[165:128]`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `165938121147822809/5397571300229120` | `60 * 2^73` |
| `ZZ2_W2` (60 x `X_j`, `FAM 240+j` in `240..299`) | per-pool (`512`) | `102` (`50+52`, `R = 38`, 1D `z[165:128]`, `o2_d = 0`) | 256 | 64 TiB | `2*tbld_p1_dir + unified 4096x tbld_fe1`: `208594985613383/7902739824640` | `60 * 2^73` |
| `K6_32` (`FAM 300..306`, 40-col joint `B_lo/A^2/A^3`) | per-pool (`512`) | `102x7` (`R = 45`, `57b` latch) | 2048 | 64 PiB | `20*tbld_p1_dir` (`K=23184`): `208141564054835/1037234601984` | `7 * 2^66` |
| `K6_8` (`FAM 307..311`, 10-col joint `A^4/A^5`) | per-pool (`512`) | `103x2, 102x3` (`R = 47`, `56/55b` latch) | 512 | 64 PiB | `5*tbld_p1_dir` (`K=36802`): `2027515757478383745/40464226925412352` | `7 * 2^64` |

Total endpoints: `N_T_Z128 = 120 * 2^73`, `N_T_Z64 = 180 * 2^73`, `N_T_64P = 645,636,042,579,834,306,560`,
`N_T_SQ0 = 2^65`, `N_T_SQ1 = 2^65`, `N_T_SQ2 = 2^67`, `N_T_SQM0 = 2^46`, `N_T_SQM1 = 2^51`, `N_T_SQM2 = 2^66`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`,
`N_T = 2,834,360,675,993,913,896,468,480` (`<= 2^81.2293`). All 312 `FAM` ids plus global `SQ_0..2`/`SQ_M0..M2` and `BETA_0..2`
map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md` Section 1).

**Frame words.** One-time `pointer_init.s:xframe_init` (`735` dynamic insns once per `G`, Row 7) writes `[#32, 0]` at `+240`, single-line `EM_NL` (`emreg_even`) at `+448..+511` (`[H_ACT_1, H_ACT_0, _, _, 0, sp-64, H_ACT_2, H_OVF_CUR]`), `emreg_odd` at `+3840..+3903` (`[H_ACT_1, H_ACT_0, _, _, 0, H_OVF_CUR, H_ACT_2, x29+320]`), 30 `C1BSPLIT` lines `[+512+64*q+0/8/56]`, 60 per-`X_j` aperture lines at `-576..-4032` (`j=0..54`) and `+3392..+3648` (`j=55..59`), and shared Slice-1/2 pointer lines at `+3712/+3776` (`w7 = x29`). Ordinary `G` nodes use `4-TiB` `EB` for `1,024` `4-GiB` `Q_ACC[sub]` slots anchored at odd `2-GiB` midpoints (`<= 1.25 GiB < 2 GiB`, `tbnz x3,#31` exit), while controller `g = 2^58` uses base `1.7555 GiB` for Phase-0 arrays. `secp_fe.s:WORDS` (`1,165` insns/`Y` exact single-path) runs `YALLOC_B_BODY` (`23` insns) and writes all 38 live `Y_VIEW` lines including `[0..63]` `sp`-pointers, `[64..127]` `A(Y)`+`x29+256`, `[512]`/`[624]`/`[632]` self-pointers, `5x A^6`, and `EXPAND_K6_INPLACE`, verified across 33 `yround` frames in `bank_checks.py`.

**Aperture traffic (120 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` / `LDP` |
|---|---:|---:|
| `Z` (`Z_0/Z_1`) | 120 | 720 |
| `Z2` (`Z2_0/Z2_1`) | 0 | 720 |
| `ZZ2_W2` (joint `W2`) | 0 | 360 |
| `SQ_0..2`/`SQ_M0..M2` | 120 | 720 |
| `K=6` (`K6_32`, `K6_8`) | 6 | 330 |
| all | 246 | 2850 |

That is `95/4 = 23.75` aperture load instructions (`21.75` `LD64B` + `2` `LDP`: `480` `LD64B` for `SQ_0/1/2/M2` + `240` `LDP` for `SQ_M0/M1`) and `246` `ST64B` multi-latch stores (`41/20 = 2.05`/inc). Remainder table `FWD_REM = (0, 1635, ..., 127*1635)` (128x unroll) and `BWD_FIX = 33`, `BWD_BASE_2Y = 78,831`, `BWD_BASE_1Y = 39,417` (`2x E60`) match all executed 0- through 5-`Y`
forward runs to the exact instruction and bracket all executed 1- through 4-`Y` fused backward runs (`bank_checks.py` proving exact `2 x 4^720`-path DAG bounds). A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.0442` bit per unit of `k`.

**Exact deterministic normalized 32-bit `UDIV` exact-run-length Dirichlet-stride build and barrier.** Upgraded `4096x` `tbld_p1_dir_pp`/`pm` (w/ `512x` remainder ladder), unified `4096x` (`32x128`) 2-limb 2D-Dirichlet `tbld_fe1` (w/ `512/128/16/4/1` remainder ladder), `2048x` (`16x128`) `UDIV` 2-limb 3D-Dirichlet `tbld_o2_fe1_dir` (`B_ab = 64` + `512x` remainder + 128-bit resync), 1D-Dirichlet `1024x` 9-insn `tbld_sq_dir` & 7-insn `tbld_sq2_dir`, and `16x` `tbld_beta448` build `Z_0/1`, `Z2_0/1`, `ZZ2_W2`, `K = 6`, `SQ`, and `BETA` deterministically with `E_Z_CARRY = 0` (`success.md` Section 7.6, statically proven CFG block counts across all 5 builders):
- For every 2D linear pair `(ds, dt)` in `Z_0/1` (`K_Z39 = 5,796`), `Z2_0/1`/`ZZ2_W2` (`K_Z38 = 4,600`), `K6_32` (`K_K6_32 = 23,184`), and `K6_8` (`K_K6_8 = 36,802`), the controller finds a Pigeonhole Dirichlet stride `s in [1, K^2]` and `sgn` with `0 <= ds_eff < p/K` and `|dt_eff| < p/K`. `4096x` (`64x64`) `tbld_p1_dir_pp/pm` (`TBLDP1_DIR_FIX = 160`, `208 B` stack) executes `m_s, m_t` guard-free rows in `20481/2048` insns/row + `512/64/16/4/1` remainder + `<= 252`/wrap (`<= 504 <= 510` across both coords) + `<= 704 <= 720` coset/boundary overhead, giving `<= 160 + (20481/2048 + 510/K + 720*K^2/n)*n` insns/pass: `10509755364823/1037234601984` (`R = 39`), `313849384119/30870077440` (`R = 38`), `20x` `K6_32` (`3,200 + (208141564054835/1037234601984)*n`), and `5x` `K6_8` (`800 + (2027515757478383745/40464226925412352)*n`).
- For `Z_0`/`Z_1` (`R = 39`) and `ZZ2_W2` (`R = 38`, `o2_d = 0`) slice 2, unified `4096x` (`32x128`) 6-insn 2-limb `st64b` `tbld_fe1` (`K_FE1 = 6,694`, `B = 128`, `TBLDFE1_FIX = 74`, `512/128/16/4/1` remainder ladder: exact max remainder+switch `78.05 <= 85`/coset) gives `<= 74 + (6193/1024 + 85*K_FE1^2/2^R)*n` insns/bank: `832162594269/137438953472` (`R = 39`, `Z_0`/`Z_1` total `<= 394 + (1747183219729271/66383014526976)*n`) and `416557399517/68719476736` (`R = 38`, `ZZ2_W2` total `<= 394 + (208594985613383/7902739824640)*n`).
- For `Z2_0`/`Z2_1` slice 2 (`R = 38`), `2048x` (`16x128`) `UDIV` `tbld_o2_fe1_dir` (`K_O2 = 1,366`, `K_O2AB = 285`, `B_ab = 64`, 128-bit `mul/umulh` fractional resync, `TBLDO2FE1_FIX = 180`, `272 B` stack) runs `10337/1024` fast-row insns + `512/16/4/1` remainder + 1 slow wrap (`<= 210 <= 215/K_O2` on fast `d >= 2^224`, and `< 2^-32`/row rare slow-path wraps; coset/boundary `<= 381.1 <= 390`), giving `<= 180 + (10337/1024 + 215/K_O2 + 390*K_O2*K_O2AB^2/2^38)*n = 180 + (488576060164739/46935402610688)*n` (`Z2_0`/`Z2_1` total `<= 500 + (165938121147822809/5397571300229120)*n`, `E_Z_CARRY = 0`). Combined drift `3*(127/6694) + 2*(63/285) = 317343/635930 < 511/1024`. Coordinator searches cost `DIRICHLET_SEARCH_BOUND = 9,579,369,943,859,200 <= 2^53.0889` inside `COLD_EXPLICIT_BOUND <= 2^113.0066`.
- For global 64-PiB `SQ_0`/`SQ_1` (`R = 50`, `B = 1, K = 3,251, K_eff = 3,250`) and `SQ_2` (`B = 1, K = 5,158, K_eff = 5,157`), 1D-Dirichlet vertex-split `1024x` 9-insn `tbld_sq_dir` (`4609/512 + 190/K_eff + 190*K^2*s2/2^192 + vhead`, `<= 140 <= 190`/fast-wrap; slow `d < 2^224` `v`-wraps `< 2^-32`/row) and 7-insn `tbld_sq2_dir` (`3585/512 + 215/K_eff + 215*K^2*s2/2^64 + vhead`, `<= 119 <= 215`/fast-wrap) produce exact mod-`p` `[0, 2^256)` rows (`SQ_0 + SQ_1 + SQ_2 <= 2^120.5373`, checked by `c_sq_dir`); global `SQ_M0`/`SQ_M1` use 16x linear `tbld_sq_m0` (`4`/row), global `SQ_M2` uses 256x `clz` `tbld_sq_m2` (`513/128` + `8,192`/bank, `SQ_M0..M2 <= 2^118.0029`), and global `BETA_0/1/2` use 16x `tbld_beta448` (`15 + (73/8)*n`).
- `table_check.py` verifies all 5 upgraded builders (including `L = 4095`, `L = 2047`, `_safe_steps_256`, `sq0_dborrow`, `sq2_dcarry`, and staggered-wrap stress tests) on `T`'s 64-KiB `builder_stack`; `bank_checks.py` + `fabric_delta_checks.py` run the 312-FAM + `SQ_0..2`/`SQ_M0..M2` builder-to-reader round-trip (`360/360` exact EC leaves) and `tbld_sq_m2` wrap/count tests. Row 8 charges all builds (`<= 2^124.7953` total, `~0.1821%` of `E_run`, `E_Z_CARRY = 0`, `XTBLD_PRIV = 0`).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 155,000` power-law groups
(`m_g = floor(Q1GD * (g/155000)^(24/32))`, `q_g in [64,412,956, 1,704,097,876]`, `Q1GD = 13,312,000,000,000`, `MX = 60`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 60 `RESOLVE_RESERVE = 2^21`, 60 `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 599,558,898,275,204,806,164,993,058` (all `log2` columns rounded outward/upward; `Share of E_run` rounded to nearest 0.0001%):

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `5.25 MiB` `PROGRAM_BYTES`, `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0066`, incl. `DIRICHLET_SEARCH_BOUND <= 2^53.0889`) | `114.9325` | `~0.0002%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `~0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `114.2420` | `~0.0001%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 60`, `A(X)<2^246` `K_MINE_FILT = 10`, `1<=delta<=2^64-5`, `M_MINE_BUCKETS=1025*2^172`, `NBATCH_MINE = 49,152,000,000`, branchless `YR_BLK_MINE = 16,461`, `K_NEED_MINE = 15,360`, `TKT_CAP = 2^23`, `172`-bit `xemit_ovf`, `psel_global`, `OVF_P0_REC = 6`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 8`, `HH_OVF_CLR_REC = 6`) | `117.7544` | `~0.0014%` |
| 5 | Phase 1-3 coin scalars | `104.1828` | `~0.0000%` |
| 6 | Selected `X` setup (`MX = 60`) | `80.9069` | `~0.0000%` |
| 7 | One-time `xframe_init` (`735` insns), `2-MiB` `sub_fwd_const` boot init (`FWD_CONST_INIT = 2,097,152`), & headers (`HEADER = 80`) | `79.0006` | `~0.0000%` |
| 8 | Table construction (`K6_32`, `K6_8`, `Z_0/1`/`ZZ2_W2`, `Z2_0/1`, `SQ_0..2`/`SQ_M0..M2`, `BETA_0..2`, `N_T*T_NODE`, `T_SQ_BARRIER`, `T_BUILD_BARRIER`, `POOLREG_INIT`) | `124.7953` | `~0.1821%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `~0.0000%` |
| 10 | Single startup home quarter/half-zeroing: `HH_INLINE` (`128 TiB` `[0, 2048)` zeroed) + `HH_OVF` (`4 TiB` `[0, 4096)` zeroed) (`2x Z8192` `DC ZVA` at 8-KiB stride, `32 MiB`/pass) | `125.0445` | `~0.2164%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `~0.0000%` |
| 12 | Leaf gen + direct-`B` `YALLOC_B_BODY` + 5-insn `s_hi>=2^34` slice-filtered `yconsume`/`ychunk` (`128x` `FWD_INC=104641/3840`, `2x E60` `BWD_INC=78831/120` incl. `EMIT_INC=24`, `SUB_OVERHEAD=258`, `CHUNK_FIXED=11,639`, `card54_y=64`, branchless `SQ_RAW` `YR_BLK=52,463`, `YR_FIX=11,296`, `INV=11,286`) | `133.8193` | `~94.7857%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(180, 20, 0, 10)`, `FIX_EXTRA=(18, 5, 0, 8)`, two-branch `SHX` `mult=72`) | `109.5770` | `~0.0000%` |
| 14 | Key canonicalization (Bombieri slice-survival `_ps(SG)*PJ_MEAN_SURV`, `PJ_MEAN_SURV <= 1.332031250001`, pure 1D `PJ_BASE = 4/3`, `JPATH = 2`, `2 x 4^720`-path DFS DAG) | `127.4508` | `~1.1471%` |
| 15 | Direct `H_ACT_0/1/2` `ST64B`/`CAS`/`STP` leaf emissions (`SLICE_SURV_HI`, `EMIT = 4` insns/leaf, `EMIT_INC = 24`) | `129.0357` | `~3.4414%` |
| 16 | Direct-home 1792x+56 7-insn `SWP` `HH_OVF` `ovf_scan` + `6`-insn `HH_H_R` (`2945239/241920` cross + `H_HIT_CROSS_BND <= 2^111.0458`, `23329/1792` same, `PAIRM_L2`/`PHIN_OVF2`) + `OVF_CHAIN_VISITS * 6` (`PAIRM_L3`/`PHIN_OVF` + `B_1 != B_2` `PAIRM_L4_OVF`/`PHIN_OVF4`) + `WGG_FIX` | `125.0890` | `~0.2232%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`730*(C0+1)*L_CHAIN/(r-1)`) | `88.9541` | `~0.0000%` |
| 18 | Sibling `q`-match + `ovf_inl_hit` checks (`64*ELIST*8 + 4*ELIST*9`, `OVF_VER_FALSE = 8`, `_SIBS = 63`, exact 4-strip `KB_173`) | `96.8643` | `~0.0000%` |
| 19 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1) = ELIST * 13`, exact 4-strip `KB_173`) | `91.4667` | `~0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`, schedule-independent 2-branch `M_env` + 8-regime `(9,21,60,72,69,69,120,120)` 128-mode `P^1` Bombieri 2-drop + 14-tail-pair 4Q `WLT_PAIR_COEF <= 2^-15.9779`, `D_WLT <= 2^-22.4263`, `PHIN_OVF2`, exact 4-strip `KB_173`) | `115.0949` | `~0.0002%` |
| 21 | Candidate resolution (`RESOLVE`: 60 pool `X`s, 60 `2^21` reserves, exact 4-strip `KB_173`) | `116.0319` | `~0.0004%` |
| 22 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 60*REQ_RESERVE`, direct `H <-> G`, 480-msg 15,360-B reply in 16,384-B slot, exact 4-strip `KB_173`) | `109.7659` | `~0.0000%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`, 18-ERG `generic.s`) | `114.7599` | `~0.0002%` |
| 24 | Global barriers (stopping-weighted `(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`) | `117.8421` | `~0.0015%` |
| 25 | Phase control | `113.8847` | `~0.0001%` |
| 26 | Final discrete-log output | `20.0000` | `~0.0000%` |
| **Sum** | **`E_run`** | **`133.896508`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.538060`** | **`time_log2 <= 122.572275006567576`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for all-positive `F_fast` (`_EPS_FFAST = 1 + 7/2^19`), `MUL_F128` (exact 128-bit carry `c_L <= 7`, `_MUL_RH128 = 7 + MUL_RL_MAX/2^64`, `MUL_RL_MAX < 8 + 2^-16`), `F_E1` (5 banks of 2-limb Dirichlet torus recurrences, `_FE1_DRIFT = 511/1024 + 5/2^26`, `_FE1_L_ERR = 3071/1024 + 5/2^26`), `_table18()` (exact non-integer `floor(ih[0])` for `i < 2`), `324`-pair `(s_1, i_1, s_2, i_2)` averaged `D_LAB_SYM`, 4-strip `KB_C132`, monotone `S2_OVF_MAX`, and exact L2 + Stepanov-Schmidt `PAIRM_L2` directly on the executed Even/Odd 6D pipeline (quarter-zeroed 4-strip 173-bit `(23, 18, 20, 20)` labels `p44 = ~p[61:18]`, dropping only `p[63:62]` on Phases 1-4; Phase 0 uses 172-bit `A[245:74]`):
- `ERRH = [[-69, 35], [-23, 37], [-32, 39]]` (`WH = 105`, `ELO = -69`, `EHI = 37`; per-`(s, i)` `ERRH18`),
- `ERRL = [[-75, 42], [-27, 42], [-34, 46]]` (`WL = 118`; per-`(s, i)` `ERRL18`),
- `NWIN = 1,284`, `D_WJ <= 2^-52.6735`, `D_LAB_SYM <= 2^-11.3051` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(s) <= 2^-11.6070 <= D_LAB_SYM`, `success.md` Section 7.7), direct 4-strip `KB_C132 / KB_BUCKET <= 0.375229` & `S2_OVF_MAX < 0.804722 * 64 * KB_C132^2` (`c19c_c131`, exact 4-strip Factor-96 `c9_kb_173`, coarse 132-bit same-`u` `c9_kb_131: <= 48 * KB_BUCKET < 96 * KB_BUCKET`, `c_sib7_coarse`), and complete approximate `X`-dependent L2/L3/L4 telescoping + Stepanov-Schmidt bounds (`lemmas.md` Section 5.2, Steps 1-6): **`PAIRM_L2 <= 1.013411 * 2^-132`** (`F4_L2 = 1037/1024`, `_DELTA_132_UB < 2^127.33`, `_L2_TERM23 < 2^-184`, Cauchy-Schwarz positive-part bound `_L2_BND` via `_L2_CS_UB = 2^-165` on `D_LAB_132_MAX <= 2^-11.6350` & `KB_BND_132 / KB_C132 <= 0.004071`, `c_l2_cs`, `c19c_l2`), **`PAIRM_L3 <= 1.041896 * 2^-264`** (`F4_L3 = 67967/65536`, `_L3_SCHMIDT < 2^-318`), and strictly `B_1 != B_2` **`PAIRM_L4_OVF <= 1.014624 * 64 * 2^-396`** (`F4_L4 = 5623281/5242880`, `_L4_SCHMIDT < 2^-427`, `c19c_l3_l4`),
- Lemma V (`success.md` Section 7.4): all **12** unchecked drop sites (`10` in `WLT`: own-call `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_UB` `(36, 2^66 + 1, 2)` with schedule-independent two-branch envelope `M_env`; `R_PAIR` `madd`; `SPLIT3_BODY` `FDX_U`; `C1BSPLIT` folds 1 & 2 (`WLT[1] = (6, 2^64 - 3, 2)`); five `EO_INC` `madd` folds; plus `SQ_M2_ADD_BAD` and `SQ_FOLD_BAD`; checked `FDX_B` retained on `inv_acc` (`20` checked `FDX` sites/`Y`); all `SHX` overflows on both branches `{r, r_drop}` globally excluded by charged `mult = 72` in `D_SITES`/`FIXUPS`, `D_SITES <= 2^-126.1862`, `D_BATCH <= 2^-124.1862`), exact-cancellation 8-regime pole degrees `(9, 21, 60, 72, 69, 69, 120, 120)` (`sum = 540`) and `128` modes, giving **`D_WLT <= 2^-22.4263`**, average **`D_M = 86,400`**, worst-case **`D_M_MAX = 103,680`**, separate-branch `P^1(F_p)` Bombieri 2-drop + 14-tail-pair **`_WLT_P_2UP <= 2^-50.9835`**, **`WLT_SYM_4Q <= 2^-16.0113`**, **`WLT_PAIR_COEF <= 2^-15.9779`**, **`DEFWLT <= 2^115.0949`**,
- Chen-Stein & cap/defect tails at `Q1GD = 13,312,000,000,000` (`MX = 60`, `YROUNDS = 15,887`, `NODES = 2^58`, `NODES_ACT = (1023/1024)*NODES`, `N_HOME = 2^88`, `N_REL = 0`, `M_G = 32`, `N_POOLS = 512`, `K_S = 54`, `N_SUB = 1,024`, `N_BANK = 2^68`, `G = 155,000`, `G_EXP = 24`, `CAP_H = 2^46 - 1`, `CAND_CAP = 2^36`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`):
  complete `2x2` rank/degeneracy proof of `P(J_alpha = 1, J_beta = 1 | X) <= 36/(r - 1)^2` across all overlapping `beta in B_alpha \ {alpha}` (`success.md` §6.2, `d5 = P1^2 + 36/(r - 1)^2`, `cs < 2^-79`), `d_f <= 2^-50.0080`, `d_p2 <= 2^-24.1321`, `d_cl <= 2^-33.6460`, `d_rq <= 2^-26.0994`,
  `d_rl = 0`, `glob <= 2^-21.5884`, giving `lo_run >= 0.999996283470` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md`, `selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all 69 LLVM 23.1.8 `clang -cc1as` audit units (`encoding-audit.json`), `bank_checks.py` (strictly branchless conjugated `SQ_RAW` `secp_fe.s` zero-data-dependent-branch audit, `fe_sqr_r/f`, unrolled `fe_inv`, paired `2^58*y` ordinary/mining `yround`, `33` direct-`B` `Y_VIEW` frames, `2 x 4^720`-path miss + `2,160` cold-hit DAG, `SPLIT3`/`C1B` carry slow paths, `yconsume` `s_hi < 2^34` 5-insn skip, E2E multi-sub-slice `720/720` leaves, 312-FAM + `SQ_0..2`/`SQ_M0..M2` round-trip `360/360` leaves), `xframe_init`/128x `fwd`/2x `E60` `bwd`, `SQ_TBL` drops, `ovf_scan`, Phase-0 `A < 2^246` kernels, `reqh`/`dlvq`/`sendh`, 18-ERG `generic.s`, `pfilt`/`psel_global`/`ptick`, 7 adversarial tests, `zero16384`, `table_check.py`, `archive_check.py`, `math_checks.py`, `numeric_check.py`, and 56 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 155,000 power-law group intervals satisfy `m_g = floor(Q1GD * (g/155000)^(24/32))` (`q_g in [64,412,956, 1,704,097,876]`, `COLD_SCHEDULE = 7,476,395,114,496 < 2^43`);
every group fits in `<= 26` of 32 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `5.25 MiB` (`5,505,024 B`) per endpoint (`5,118,896` assembled bytes + `262,144` analytic bytes
= `5,381,040 B <= 5,505,024 B`). The exact cold protocol allowance equals
`COLD_EXPLICIT_BOUND = 10,432,153,869,514,350,180,158,886,862,716,928 <= 2^113.0066`.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources) and `runtime2.json` (`kernels/a64.py` + `experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 offline `clang -cc1as` (Homebrew LLVM 23.1.8, `-triple aarch64-none-elf -target-feature -neon -target-feature -fp-armv8 -target-feature -sve -target-feature -sve2 -target-feature -sme -target-feature +lse -target-feature +rand -target-feature +ls64 -target-feature +rcpc-immo -target-feature +cmpbr -filetype obj`) assemblies across all 7 kernel templates (`leaf.s`: 934,676 insns; `secp_fe.s`: 56,002 insns, strictly branchless single-path with 0 data-dependent branches incl. `fe_mul_ct`/`fe_mul_nc_ct`/`fadd_ct`/`fsub_ct`/`red_ct` for `GEN_MUL`; `pointer_init.s`: 89 insns; `ystage.s + ytransport.s`: 1,137 insns; `generic.s + route.s`: 284,805 insns; subtotal `1,276,709` insns = `5,106,836 B`) plus 64 generic role/PE bindings (`201` insns = `804 B` each; 15 additional = `12,060 B`): 69/69 exit 0, `5,118,896 B`/endpoint, zero unassembled deltas. The Python experiment verifies all 7 input, 5 expanded-template, and 64 generic-binding SHA-256 digests and counts against `encoding-audit.json` without invoking the assembler inside the container.
