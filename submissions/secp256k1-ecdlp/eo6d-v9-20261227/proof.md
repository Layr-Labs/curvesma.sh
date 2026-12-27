# Even/Odd 6D `MX = 64`: 5.0-op `EO_INC` + Merged `EM_NL`, Lag-Pair `Q_TBL_TOOM3` + Wire-Only Dead-Quadrant Skip, Exact Lemma V `_BLK_FOLD_BAD = 912` & `WLT_Q5_B0` on secp256k1 (122.463178921749416)

## Claim

For uniform unrestricted secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh `RNDR` coins, **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO window-base route latches (incl. 12-KiB passive-wire `H_ACT_0/1/2` `ST64B`/`CAS`/`STP`/`LDR` aperture at `0x7100...` and single fused 192-B 3-sign 3-`LD64B` `SQ_T0` aperture at `0x7400...` packing `SQ_M0||SQ_M1||SQ_M2` at `+0`, `SQ_2+constants` at `+64`, and `SQ_0||SQ_1` at `+128`), 2,048-byte
`DC ZVA` granule on `H`, and ARMv8 `LDAXR`+`WFE` wakeups on 2-KiB ERG-isolated flag granules with single-sender `ACK` serialization and no spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.463178921749416` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 15307897365218677/125000000000000` (`122.463178921749416`). All claims rest on the self-contained proofs, kernels, and exact-rational certificate in this package.

The concrete scalar AArch64 construction combines the **Even/Odd 6D ring with GF(32) `0x25` pools (`M_G = 32`, `R_POOL = 32`, `N_POOLS = 1,024`, `sigma = (s_hi << 10) | (c' & 1023)`), `r = 4` Equal-Sum Octad Newton (`MX = 64` `X`/pool = `8` octads/pool), sub-banked 17-FAM `K = 8` tables (`K8_01`/`K8_15`, `K_S = 53`, `N_SUB = 1,024`, `N_BANK = 2^68`, `XTBLD_PRIV = 0`), 320-FAM `g2`-Routed Carry-Extended `Q_TBL_TOOM3 (96+96+64)` (`337`-`FAM` total, `W_QT = (96, 100, s100, 100, s68)`, `15`-insn `-v3 = z0 - 2*(v1 + z2)` `Z_TRIG`/`Z_ACT`, scaled by `d_q * K_SQ^-3`, `0` `SQ_TBL` reads in `EO_INC`), 24 per-pool 3-bank `X3B` tables (`86/85/85`, scaled `(2,2,2,0)` encoding with direct `X3B_TRIG` on `_om in {0, 1, 2}` and zero `P_3`/`U_2`/`U_1`/`Ip_3_s` spills), global `BETA_TBL` + fused 192-B 3-sign (`sgn in {-1, 0, +1}`) `w1[51]`-split `64-PiB` `SQ_TBL` served through 3 `LD64B` reads on `SQ_T0` (`+0` = `SQ_M0||SQ_M1||SQ_M2`, `+64` = `SQ_2+constants`, `+128` = `SQ_0||SQ_1`; `SQ_T1`/`SQ_T2` apertures deleted) powering 4-register-preserving (`x24..x27`) 69-insn `QS_MUL_69` in fused `L_PAIR_2B_P1`/`C1BSPLIT_L2_P1` (`-16`/2Y, zero reload), 70-insn `QS_MUL_70` in `x30`-held `OCTAD_R4` / fused `U_PAIR_2B` (`-14`/2Y) / packed `FWD64_ONE` (`1,434`/Y, `-8`/2Y) / depth-first `K8_PREP_QS` pair & leaf nodes (`P01..P67`, `inv_P01..inv_P67`, `J_4[h]`), checked-fold `QS_MUL_73_BR` (`72` fast / `85` cold) across the 6 intra-`Y` upper-tree nodes (`P03, P47, Q_ALL, inv_QALL, inv_P03, inv_P47`), and exact zero-defect `QS_MUL_75_BR` (`74` fast / `87` cold, using `SQ_2` words `[+32..+56]`) on both cross-`Y` chaining nodes (`rho_new`, `inv_acc_prev`, ensuring zero cross-`Y` error propagation; `SITES = []`, `D_SITES = 0`) + strictly branchless single-path exact mod-`p` `secp_fe.s` with 3-`LD64B` `K`-domain `QS_SQR_NC` power chain and fully unrolled `EXPAND_K8_INPLACE` (`0` data-dependent branches and only `7` fixed branches across all `59,301` insns; `fe_sqr_r = 53`, `fe_sqr_f = 57`, `fe_mul_r_nc = 92`, `fe_mul_r = 95`, `INV = 13,470`, `YR_WORDS_NEW = 1,308`, `YR_FIX = 13,480`, `YR_BLK = 57,443`, `YR_BLK_MINE = 16,625`), deterministic Duff's-device computed-entry `UDIV` Dirichlet builders + signed 2's-complement 16x-unrolled `tbld_qt_lag_pair`/`tbld_qt_lag_single` + chunked `tbld_qt_fe1_192` (`<= 292 + 101*n` + wire-only dead-quadrant skip) + 256x `clz` `tbld_sq_m2` (`E_Z_CARRY = 0`), direct lock-free `G -> B -> YVIEW` archive with unfiltered `K_MINE_FILT = 0` (`NODES_ACT = NODES`, `EPS_SLICE_HI = 0`, `SLICE_SURV_HI = 1`, `Q_ACC_REC = 512`, `CHK = 2`, `SUB_OVERHEAD = 362`, `CHUNK_FIXED = 13,927`, `Y_TRANSPORT = 0`), 18-ERG `generic.s`, zero-branch `rem0`/`rem1` inline `2x E64` fused `bwd` (`leaf.s = 601,299` insns; `BWD_BASE_2Y = 78,238`, `BWD_BASE_1Y = 39,120`, `BWD_INC = 39119/64`, pure 1D `PJ_BASE = 4/3`, `H_HIT_DELTA_CROSS = 14381/2304`, `H_HIT_DELTA = 7`, `8` exact `QSF` cold sites verified), contiguous 4-strip quarter-zeroed `HH_INLINE` (`HB = 44`, `MH_B = 18`, `h_bkt = ~p[61:18]`, exact `KB_173` at `KBF = 1794`, `EMIT = 4`) + 7-insn `SWP` `HH_OVF` (`HB_OVF = 39`, `G = 32`, `16 TiB` VA / `8 TiB` zeroed), power-law stopping (`G_GROUPS = 155,000`, `G_EXP = 24`, `Q1GD = 256 * 30.22B = 7.73632T`), and swap-free same-pool `j_1 < j_2` pairs on `MX = 64` `X`/pool** (`FWD64_ONE = 1,434`, `FWD_INC = 91777/4096`, `T_BUILD_ALL <= 2^124.4019`, `E_MINE <= 2^122.9606`, `PROGRAM_BYTES = 5 MiB`).

All work across processors is charged: cold init (`DIRICHLET_SEARCH_BOUND <= 2^53.3860`), Phase-0 mining, all `N_T` table builds (`SQ_0..2`, `SQ_M0..M2`, `BETA_0..2`, `Q_TBL_TOOM3`, `X3B`, `K8_01`/`K8_15`, `XTBLD_PRIV = 0`) + barriers (`T_SQ_BARRIER <= 2^81.3759`, `T_BUILD_BARRIER <= 2^91.2585`), coins, arithmetic, `CAS`, `ovf_scan`, verification, fabric (`MSG = 256`, `GEN_MUL = 912,688`), waves, exceptions, barriers, control, and output.
Preprocessing is at most `2^116.0105` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,925,147,264,283,890,166,106,509,596,240,290,227,296,352` bytes (`<= 2^140.465949 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132711272541837401745709362480362394521`,
  `p_gate = K_GATE / 2^128 <= 0.390003377908418`.
- Opened-run success lower bound: `lo_run >= 0.9999913387713840` (`>= 0.999991338771`); exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^133.787405` instructions (`<= 2^123.821621`
  units, `<= 26.0825` insns per full-horizon leaf at `Q1GD = 7,736,320,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.428964` instructions
  (`<= 2^122.463178921749416` units).

### Core Architectural Components
- **Fused 192-B 3-`LD64B` 3-Sign (`sgn in {-1, 0, +1}`) `SQ_T0` & 4-Reg-Preserving `QS_MUL_69` / `QS_MUL_70` / Checked-Fold `QS_MUL_73_BR` / Exact `QS_MUL_75_BR`:** All 6 global squaring tables (`SQ_M0` 16 B, `SQ_M1` 16 B, `SQ_M2` 32 B, `SQ_2` 32 B + 4 constant words, `SQ_0` 32 B, `SQ_1` 32 B) sit in a single `192-B` `SQ_T0` aperture (`0x7400... +0/+64/+128`; `SQ_T1` and `SQ_T2` apertures deleted), cutting every `SQ_TBL` lookup from `5` `LD64B`s to **`3` `LD64B`s** (reducing `QS_MUL_BODY_APPROX` to `59` insns, `QS_SQR_NC_RAW_H` to `36` insns, and `SQR_TBL_CORE_H` to `45` insns) while freeing `4` registers (`x24..x27`) preserved across every `QS_MUL_69`/`QS_MUL_70`/`QS_MUL_73_BR`/`QS_MUL_75_BR` call. Extending global `SQ_1`, `SQ_2`, and `SQ_M2` to 3 sign variants (`w6 & 3 in {0, 1, 3}` on `st64b [SQ_T0]`) absorbs `+C0` (`A+B >= 2^256`) and `-C0` (`A-B < 0`) directly into table rows with zero post-add/sub fold instructions. Both cross-`Y` chaining products (`rho_new` in `FWD64_ONE` and `inv_acc_prev` in `K8_PREP_QS`) use **100% exact zero-defect `QS_MUL_75_BR`** (`74` fast / `87` cold, exact `cset` carries + `cbhs` wrap guard using `x17 = G34+3904 (< 2^46)` from `SQ_2` word `[+8]` + 13-insn signed fold + metered `SD`), guaranteeing `Q_ALL_stored` cancels identically across `Y`s; the 6 intra-`Y` upper-tree products (`P03, P47, Q_ALL, inv_QALL, inv_P03, inv_P47`) use checked-fold **`QS_MUL_73_BR`** (`72` fast / `85` cold, `0` `SQ_FOLD_BAD`, `SQ_M2` bounded in Lemma V via `SQ_M2_ADD_BAD = 7,524 * 2^192 / (r - 1) < 2^-51.1227`), while depth-3 pair-level products `P01..P67`, `inv_P01..inv_P67` (degree `d = 96`, pole mult `1,152`), and leaves `J_4[h]` (`d = 48`, pole mult `576`) use `QS_MUL_70` with `K_SQ^0` telescoping, giving **`SITES = []`, `D_SITES = 0`, `D_BATCH <= 2^-192.8199`**, and `FIX_BATCH = 8*CH = 16,777,216` (`FIX_SITES_Y = (QSF=8, BLK=0 (Lemma V `_BLK_FOLD_BAD=912`))`).
- **`15`-Insn `-v3` `g2`-Routed Carry-Extended `Q_TBL_TOOM3 (96+96+64)` (`FAM 0..319`, `W_QT = (96, 100, s100, 100, s68)`) & Signed 2's-Complement Builders (`<= 101` Ir/row):** `QS_MUL_69` (`69` insns) leaves signed carry `c_even in [-4, +3]` unfolded, `C1BSPLIT_L2_POST` (`7` insns, zero reload) propagates `c_odd = c_even + carry in [-4, +4]`, and `EO_INC_BODY_CORE_POST` computes **`-v3 = z0 - 2*(v1 + z2)`** in `15` insns via `extr x15, x7, x6, #63; subs x6, x8, x6, lsl #1; sbc x7, x9, x15` (`-128` insns/2Y vs `+v3 = 2*(v1 + z2) - z0` with sign-negated `Z2_0` lookup `idx` at `bi == 3`, zero passive-wire arithmetic) while routing the 2 carry-overflow bits `g2 in {0..3}` of `w3` directly into `Z_TRIG_j` (`0` wrap defects, `0` `SQ_TBL` reads in `EO_INC`). The 5 Toom-3 banks are built by strictly AAPCS64 (`x18`-free, `SP%64==0`) 16x-unrolled worst-case-bounded lag builders `2x tbld_qt_lag_pair` (`<= 96 + (546/16)*n` = `34.125*n`, 4 sign-dispatched loops verified exact static `546`/16 rows) + `tbld_qt_lag_single` (`<= 44 + (290/16)*n` = `18.125*n`, exact static `290`/16 rows) + branchless-body chunked 192-bit `tbld_qt_fe1_192` (`<= 56 + (226/16)*n` = `14.125*n`, `27 + (226/16)*n` for `16|n`), cutting build cost to **`<= 101` insns/row** (`TBLD_QT_ROW = 101`, `TBLD_QT_FIX = 292`) plus exact wire-only dead-quadrant skip (`QT_DQ_Z1 = (2^60 + 9*2^27)/2^61`, `QT_DQ_ZZ2 = (2^61 + 9*2^28)/2^62`, `QT_DQ_Z20 = (3*2^60 + 36*2^28 + 4)/2^62`).
- **`r = 4` Zero-Spill Equal-Sum Octad Newton, Depth-First `K8_PREP_QS` Unwind, `x30`-Held `OCTAD_R4`, Zero-Branch `rem0`/`rem1` Inline `bwd`, & Fused `Y_VIEW` Lines (`leaf.s` + `pointer_init.s` + `secp_fe.s`):** Each pool holds `8` equal-sum octads (`64` points, `A_{8h}+A_{8h+1} = ... = A_{8h+6}+A_{8h+7} = s_h`, `s_h in (0, 2p - 2)` unfiltered). `FWD64_ONE` (`1,434` insns/`Y`) packs `[P01, P23]`, `[P45, P67]`, `[P03, P47]`, `[rho_old, Q_ALL]` via `ld64b`/`st64b` (`-4`/Y = `-8`/2Y) with `2x ld64b` for `K8[4..16]` + `ldr+str` for `FAM 336`, `4x QS_MUL_70` (`P01..P67`) + `3x QS_MUL_73_BR` (`P03, P47, Q_ALL`) + `1x QS_MUL_75_BR` (`rho_new`, `Q_ACC_REC = 512` B/`Y`). In fused `bwd` (`2x E64`), `K8_PREP_QS` unwinds the depth-3 binary tree in depth-first order (`1 -> 2 -> 4 -> 5 -> 6 -> 3 -> 7 -> 8`), keeping `4` live intermediates (`inv_QALL, inv_P47, inv_P67, inv_P23`) in `x24..x27`, storing `J_4[0..7]` via `x23 = G34+320` loaded from `SQ_2`, spilling `inv_P03` to `G34+64` via `st64b x2, [x23]` and `inv_P45`/`inv_P01` via `[x29]`, and loading packed `(FWD_ACC_ptr, T_LATCH_BASE, H_OVF_CUR, #32, inv_acc)` from `[x29, #192..255]` in 2 insns (`1x QS_MUL_75_BR` + `3x QS_MUL_73_BR` + `12x QS_MUL_70`, exact `K_SQ^0` telescoping). Fused `Y_VIEW` pointer lines (`U_PAIR_2B` packing `[C0, SQ_T0, const, p0, p1, G34+2880]`, `-14`/2Y; even `L_PAIR_2B_P1`/`C1BSPLIT_L2_P1` packing `[C0, SQ_T0, p0, p1, const, G34+128]`, `-16`/2Y) eliminate hot pointer materialization across all 8 octads and 16 pairs. On all 124 non-exit incidences (`e63a..e2a`, `e63b..e2b`), `rem0`/`rem1` inline the paired-leaf continuation via `NETK_POS_ONLY` + `COLD_PAIR_*` (`-124` `b` branches on `BWD_BASE_2Y`, pure 1D `PJ_BASE = 4/3`). Each `OCTAD_R4` holds `x30 = x29 + j4blk` across all `3x QS_MUL_70` calls (`ld64b x6, [x30]; cset x30, hs`, using NZCV preservation of `ld64b`) and uses scaled `(2,2,2,0)` 3-table `X3B` (`24` tables/pool, direct `X3B_TRIG` on `_om in {0, 1, 2}`, `48` `X3B` stores/2Y, `144` loads, `T_LOADS_INC = 525/16`, zero `P_3`/`U_2`/`U_1`/`Ip_3_s` spills, `U_0` stored via `st64b x2, [x23]`). `L_PAIR_2B_PRES24`/`L_PAIR_2B_P1` preserve `x24..x27`, and `pointer_init.s` (`93` insns, `XFRAME_INIT = 796`) seeds `[x29, #128..143]` = `(x29 + 64, SQ_T0_BASE)`, `[x29, #208]` = `H_OVF_CUR`, and `[x29, #400..431]` = `(x29 + 128, SQ_T0_BASE, x29 + 256, x29 + 3712)` (`leaf.s = 601,299` insns, `FWD64_ONE = 1,434` = `22.40625`/6L, `FWD_INC = 91777/4096` = `22.406494`/6L, `BWD_BASE_2Y = 78,238` = `611.234375`/6L, `BWD_BASE_1Y = 39,120`, `BWD_INC = 39119/64`, `PJ_BASE = 4/3`, `H_HIT_DELTA_CROSS = 14381/2304`).
- **Strictly Branchless 3-`LD64B` `K`-Domain `QS_SQR_NC` Power Chain & Unrolled `EXPAND_K8_INPLACE` (`secp_fe.s`):** `secp_fe.s` (`59,301` insns, only `7` fixed branches, `0` data-dependent branches) computes `(S_2, S_4, S_8, S_3, S_6, S_5, S_7)` in the `K`-domain (`K = 2^-116 mod p`) via 36-insn 3-`LD64B` branchless `QS_SQR_NC_RAW_H` and `45`-insn `SQR_TBL_CORE_H` and fully unrolls `EXPAND_K8_INPLACE` (`EXPAND_U_LINE` + `EXPAND_L_EVEN`, 0 branches), giving `fe_sqr_r/f = 53/57`, `INV = 13,470`, `YR_WORDS_NEW = 1,308`, `YR_FIX = 13,480`, `YR_BLK = 57,443`, and `YR_BLK_MINE = 16,625`.
- **17-FAM Joint-Packed `K = 8` (`K8_01`/`K8_15`, `FAM 320..336`):** `2` 2,048-B `K8_01` banks (`101+102` bits of `b^3_lo`, `R = 45`, `48` cols = `8 Q_h + 8 P_{h,3} + 32 L_q`, `24x tbld_p1_dir`) + `15` 256-B `K8_15` banks (`3` identical 5-bank groups `(102,102,102,103,103)` on `(B^2,B^3), (B^4,B^5), (B^6,B^7)`, `R = 48`, `8` cols = `8 Q_h`, `4x tbld_p1_dir`), built deterministically inside `T_BUILD_ALL <= 2^124.4019` (`0.1495%` of `E_run`).
- **Phase-0 Unfiltered 2-Stage Equal-Sum Octad Wagner (`route.s`: `xemit_sum_p0`, `ovf_scan_p0_s1`, `ovf_scan_p0_s2`):** `K_MINE_FILT = 0` (`A in [1, p)` unfiltered, `P_A_SMALL_HI = 1`), `b_1 = 112`, `NBATCH_MINE = 409,600,000,000` (`1,600,000,000 * 256`), `K_NEED_MINE = 8,192` octads, `ovf_scan_p0_s1` preserves the exact 257-bit integer sum carry `S = A_L + A_R < 2p` (`Q = S >> 112 in [0, 2^145)`), `ovf_scan_p0_s2` emits 160-B 4-way octad tickets, exact triangular `k`-th moment factors `2^k/(k+1)` (`16/5, 16/3, 64/7, 16` for `k = 4, 5, 6, 7`) in `MU_POOL_HI` and `_DEL_OCT`, Jensen lower bound `MU_POOL_LO >= 10,613.320917`, `POIS_LT_K <= 2^-256`, `P_FAIL_ALL_POOLS <= 2^-25.7604`, and `r = 4` zero-Weil-sum proof (`selected-x.md`: `P_BAD_X <= 2^-126.1462`), corroborated by 42b-44b real-EC GLV-6 Octad Monte Carlo (`6,144` trials, `E[inc]/bday = 1.0122 +- 0.0068`, `z = +1.16` vs IID).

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
2. **AArch64 ISA extensions** (verified by `kernels/a64.py` and independently assembled by Apple clang 21.0.0 `clang -cc1as -triple aarch64-none-elf -target-feature -neon -target-feature -fp-armv8 -target-feature -sve -target-feature -sve2 -target-feature -sme -target-feature +lse -target-feature +rand -target-feature +ls64 -target-feature +rcpc-immo -target-feature +cmpbr -filetype obj` across all 69 expanded units, plus dual-target `-Werror` assembly for `aarch64-unknown-linux-gnu` and `arm64-apple-macos14`): base AArch64 scalar integer instructions, `FEAT_LSE` (`CAS`, `LDADD`, `STADD`, `STADDL`, `SWP`), `FEAT_LRCPC2` (`STLUR`), `FEAT_LS64` (`LD64B`/`ST64B`, restricted to 64-byte-aligned backed addresses and even transfer-start registers `Rt <= 22`), `DC ZVA` (2,048-byte zeroing granule on `H`), `FEAT_RNG` (`RNDR`), `FEAT_CMPBR` (`CBHS`/`CBHI`/`CBEQ`), `DSB SY`, and ARMv8 `LDAXR`/`STLR`/`WFE` monitor-clear wait semantics on Normal Outer-Shareable flag granules (`fabric.md` Section 2.1, `callbacks.md` Section 1).
3. **Explicit 90-bit scalar memory fabric with AXI5 remote atomics (`fabric.md`):** 22 full 16-ary levels plus a 4-port root (`ID_WIDTH <= 94`) of PULP `axi_mux`/`axi_demux` (`AtopSupport = 1`, `MaxTrans = 1`, `MaxWTrans = 1`) fronted by a blocking single-outstanding CPU-to-decode bridge, carrying 90-bit tags `(role[1:0], index[87:0])` (`G = 0`, `H = 2`, `B = 3`), supporting AXI5 `AtomicCompare` (64-bit `CAS` into `HH_INLINE`) and `AtomicLoad`/`AtomicStore` (64-bit `LDADD #32` / `STADD #-32` into `H_OVF_CUR` on `H`, and 64-bit `LDADD #1` via `B_LATCH`/`B_META_AP` into `B_META[slot].cur` on `B`), with Normal Non-Cacheable PoC serialization at `H`/`B` plus `DSB SY` and the global group-end `BARRIER` (`fabric.md` Section 2.1). Generic messages use a strict 18-ERG `2-KiB`-spaced pure-AArch64 `SWP` `INBOX_LOCK` (`generic.s`) and serialized `GO`/`DONE` wave tokens.
4. **Heuristic / randomness premises:** uniform secp256k1 challenge `Q = [x]P` and ideal independent fresh `RNDR` coins (`P_COIN_FAIL < 2^-254` covers 2-try `[0, r)`/`[1, r)` range rejection). Finite experiments in `experiment.py` check assembly, LLVM digests, three-window and `MUL_F128` arithmetic, exact EC labels, direct-home `CAS`/`ovf_scan`, 7 adversarial boundary tests, interleaved 2-sender `generic.s` `INBOX_LOCK` mutual exclusion, Phase-0 4-way Octad Wagner with 257-bit carry, table builds, and map disjointness, not production runtime or RTL.
5. **Shared read-only table banks (`Z_TRIG`, `Z_ACT`, `X3B_TRIG`, `X3B_ACT`, `T_FWD_APERTURE`, `K8_AP_A/C`, `SQ_T0`, `BETA_T0/1/2`) and passive-wire `(bank, row)` window-base latches (`fabric.md` Section 2.3):**
   `G` maps compact local windows `Z_TRIG` (`[0x0900..., 0x0900...4000)`, `16 KiB`, `64 x 256 B`), `Z_ACT` (`[0x0900...4000, 0x0900...4500)`, `1,280 B`, `5 x 256 B`), `X3B_TRIG` (`16 KiB` at `0x0a00...0000`), `X3B_ACT` (`64 KiB` at `0x0a00_0001_0000_0000`), `H_ACT_APERTURE` (`12 KiB` = `3 x 4 KiB` `H_ACT_0/1/2` at `0x7100...0000/+0x1000/+0x2000`), single fused 3-`LD64B` `SQ_T0` (`192 B` at `0x7400...`, packing `SQ_M0||SQ_M1||SQ_M2` at `+0`, `SQ_2+constants` at `+64`, and `SQ_0||SQ_1` at `+128`; `SQ_T1`/`SQ_T2` deleted), and `BETA_T0/1/2` (`64 B` each at `0x7a00...`/`0x7a20...`/`0x7a40...`), alongside `192-B` `K8` `T_LATCH` (`[0x0c00...0980, 0x0c00...0a40)` for `FAM 320..336` + 7 zero-pad tail words) and the 17 64-PiB `K = 8` apertures `T_FWD_APERTURE` (`[0xf800..., 0xfa00...)`), `K8_AP_A` (`[0x0100..., 0x0800...)`), and `K8_AP_C` (`[0x0d00..., 0x1500...)`).
   There are `N_T = 766,443,825,956,490,013,835,264` (`<= 2^79.3426`) passive table banks (`N_T_Z128 = 160,560,460,417,567,937,265,664`, `N_T_Z64 = 604,462,909,877,683,331,530,752`, `N_T_64P = 608,742,554,432,415,203,328`, `N_T_X3B = 54,043,195,528,445,952`, `N_T_SQ0 = 2^65`, `N_T_SQ1 = 3*2^65`, `N_T_SQ2 = 3*2^67`, `N_T_SQM0 = 2^46`, `N_T_SQM1 = 2^51`, `N_T_SQM2 = 3*2^66`, `N_T_BETA = 2^41`), all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`).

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

**G**: 8,405,092,383,447,455,840 charged bytes per endpoint (`<= 2^62.8660 B`; zero private generator lookup tables and zero local `Y`-staging RAM, `7` backed regions).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x2e0000000000` | 4,398,046,511,104 |
| `CN` | `0x540000000000` | `0x326b4d1400000` | 794,624,000,000,000 |
| `CNM` | `0x8000000000000` | `0x823c346000000` | 39,321,600,000,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf5017ff04f2a1020` | 422,145,073,745,952 |

**H**: 6,211,141,213,642,752 charged bytes per endpoint (`<= 2^52.4638 B`; `CAND_CAP = 2^36`, quarter-zeroed `512-TiB` `HH_INLINE` + half-zeroed `16-TiB` `HH_OVF`).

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

**T**: `Z_0`/`Z_1` 128-TiB bank (`FAM in 0..127`): `140,737,514,569,728 B` (`T_BYTES`);
`Z2_0`/`Z2_1`/`ZZ2_W2` 64-TiB bank (`FAM in 128..319`): `70,368,770,392,064 B` (`T_64T_BYTES`);
compact 64-PiB `K8_01`/`K8_15` bank (`FAM in 320..336`): `72,057,594,064,142,336 B` (`T_64P_BYTES`);
per-pool `X3B` 4-PiB bank (`24` tables/pool): `4,503,599,653,584,896 B`;
global `SQ_0`/`SQ_1`/`SQ_2`/`SQ_M0`/`SQ_M2` 64-PiB banks, `SQ_M1` 128-TiB bank, and `BETA_0..2` 4-PiB banks.
All 337 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0..2_MEM_REGIONS`, `T_SQM0..M2_MEM_REGIONS`, `T_BETA0..2_MEM_REGIONS`, `T`'s `builder_stack` (`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack` are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^68` sub-banked archive banks `B`, `N_T = 766,443,825,956,490,013,835,264` passive `T` banks. Total peak memory is `1,925,147,264,283,890,166,106,509,596,240,290,227,296,352` bytes (`<= 2^140.465949 < 2^142`, dominated by `N_HOME * H_BYTES <= 2^140.4638 B`; `N_BANK * B_BYTES <= 2^131.0001 B`, total `T` memory `<= 2^126.9773 B`, `FABRIC_BYTES <= 2^108.3255 B`).

## 3. Even/Odd 6D Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Coordinate Ring, `g2`-Routed `Q_TBL_TOOM3`, Depth-3 `K8` Tree, 3-Table `X3B`, and `K`-Domain `secp_fe`

All decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and end-to-end on 768 real secp256k1 leaves (`2 Y x 64 X x 6` leaves):
1. **`r = 4` Zero-Spill Equal-Sum Octad Newton & Depth-First `K8_PREP_QS` Montgomery Unwind (`x30`-held `OCTAD_R4` + 4-Reg-Preserving `QS_MUL_69/70/73_BR/75_BR` + `L_PAIR_2B_PRES24` + `C1BSPLIT_L2`, `kernels/leaf.s`):**
   Each pool's `64` selected points form `8` Equal-Sum Octads (`4` pairs per octad, `A_{8h+2m} + A_{8h+2m+1} = s_h`, `c_{h,m} = A_{8h+2m} A_{8h+2m+1}`). For a given `Y = (b, y_Y)` (`B = y_Y^2`), `FWD64_ONE` (`1,434` insns/`Y`) evaluates the 8 degree-8 octad polynomials `Q_0..Q_7(B) = prod_{m=0}^3 (B^2 - s_h B + c_{h,m})` via `2 x ST64B` + `ldr+str` (`FAM 336`) to `T_LATCH`, `2 x LD64B` for `K8[4..16]`, packed `ld64b`/`st64b` for `[P01,P23]`, `[P45,P67]`, `[P03,P47]`, `[rho_old,Q_ALL]`, `4 x QS_MUL_70` pair products `P01..P67` (degree `d = 96`), `3 x QS_MUL_73_BR` checked-fold intra-`Y` upper-tree products (`P03, P47, Q_ALL`), and `1 x QS_MUL_75_BR` exact zero-defect cross-`Y` chaining product (`rho_new`; `Q_ACC_REC = 512` B/`Y`).
   In fused `bwd` (`2x E64`), `K8_PREP_QS` unwinds the depth-3 binary tree in depth-first order (`1 -> 2 -> 4 -> 5 -> 6 -> 3 -> 7 -> 8`, dropping dead `T_LATCH` stores and `add x30, x29, #512`, holding 4 live intermediates in `x24..x27`, storing `J_4[0..7]` via `x23 = G34+320`, `inv_P03` via `st64b x2, [x23]` at `G34+64`, `inv_P45`/`inv_P01` via `[x29]`, and loading packed `(FWD_ACC_ptr, T_LATCH_BASE, H_OVF_CUR, #32, inv_acc)` from `[x29, #192..255]` in 2 insns) via `1 x QS_MUL_75_BR` (`inv_acc_prev`, exact) + `3 x QS_MUL_73_BR` (`inv_QALL, inv_P03, inv_P47`, checked fold) + `4 x QS_MUL_70` (`inv_P01..inv_P67`, `d = 96`) + `8 x QS_MUL_70` recovering `J_4[h] = Q_h(B)^-1` (`h = 0..7`, `d = 48`; all `K_SQ` factors telescope identically). Each octad `h` evaluates `P_{h,3}(B) = B^2 - s_h B + c_{h,3}` via fused `U_PAIR_2B` (2 `K8_01` loads + `G_SUB_CONST` + `B^2`, packed at `[x29,#2880]` via `Y_VIEW[1792+64*k]`) and splits `J_4[h]` into the four scaled pair inverses `Ip_{h,0..3} = K_SQ^2 / P_{h,m}(B)` in `OCTAD_R4_TAIL`/`HI_LIVE`/`HI`/`LO` (holding `x30 = x29 + j4blk` across all `3x QS_MUL_70` calls) using `3 x QS_MUL_70` (`70` insns each via fused 3-`LD64B` 3-sign global `SQ_T0`: `QS_MUL(a, b) = K_SQ * a * b mod p`, `K_SQ = 4 * 2^-116 mod p`) and `3` per-octad 3-bank `X3B` (`86/85/85`) scaled `(2,2,2,0)` constant-multiplier tables (`24` tables/pool, triggering `X3B_TRIG` directly on `_om in {0, 1, 2}` with zero `P_3`/`U_2`/`U_1`/`Ip_3_s` spills and storing `U_0` via `st64b x2, [x23]` with `w7 = G34+64` from `SQ_2`).
   Next, `L_PAIR_2B_PRES24`/`L_PAIR_2B_P1` preserve `x24..x27` and read `L_q(B) = (B - A_{2q+1}) / (K_SQ * d_q)` (`d_q = A_{2q+1} - A_{2q}`) directly from `K8_01[0..1]` (with even `k` `Y_VIEW` lines packing `[C0, SQ_T0, p0, p1, const, G34+128]`), and `C1BSPLIT_L2`/`C1BSPLIT_L2_P1` run one `69`-insn `QS_MUL_69` (writing via `st64b x2, [x13]` with `x13 = G34_SCRATCH_K6 + 320` loaded from `SQ_2`, followed by 7-insn zero-reload `C1BSPLIT_L2_POST`) leaving signed carry `c_even in [-4, +3]` unfolded and `c_odd = c_even + carry in [-4, +4]`, producing `z_even = (K_SQ^3 / d_q) / (B - A_{2q})` and `z_odd = z_even + K_SQ * Ip_q = (K_SQ^3 / d_q) / (B - A_{2q+1})` with zero `C1BSPLIT` `SQ_FOLD_BAD`.
2. **320-FAM `15`-Insn `-v3` `g2`-Routed Carry-Extended `Q_TBL_TOOM3 (96+96+64)` (`FAM 0..319`, `0` `SQ_TBL` reads in `EO_INC`):**
   Every `X_j` (`j = 0..63`, `q = j // 2`) pre-absorbs `sc = d_q * K_SQ^-3` (`sc^2` on `z^2` terms) directly into its `5` Toom-3 quadratic tables `W_QT = (96, 100, s100, 100, s68)` (`Z_0/1` `R = 39`, `Z2_0/1` & `ZZ2_W2` `R = 38`). `EO_INC` computes **`-v3 = z0 - 2*(v1 + z2)`** in 15 insns (`extr x15, x7, x6, #63; subs x6, x8, x6, lsl #1; sbc x7, x9, x15`, saving `-128` insns/2Y with sign-negated `Z2_0` lookup at `bi == 3`), passes the 2-bit `g2` carry directly to `Z_TRIG(j)` alongside `c_ext` (`0` wrap defects, `0` `SQ_TBL` reads in `EO_INC`), reads all 5 banks via `Z_ACT`, sums `k_madd = 5` unchecked `madd` folds, runs 22-insn `MUL_F128`, and emits all 6 leaves directly via `NETS_POS`/`NETS_NEG` + `H_ACT_0/1/2` `ST64B`/`CAS`/`STP` (`EMIT = 4`).
3. **17-FAM `K = 8` (`FAM 320..336`), strictly branchless 3-`LD64B` `K`-domain `secp_fe.s`, & unfiltered `yconsume` (`K_MINE_FILT = 0`):**
   `secp_fe.s` (`59,301` insns) has **zero data-dependent branches** (only `7` fixed branches total, with `EXPAND_K8_INPLACE` fully unrolled and 3-`LD64B` `K`-domain `QS_SQR_NC_RAW_H` computing `(S_2, S_4, S_8, S_3, S_6, S_5, S_7)`): `fe_sqr_r = 53`, `fe_sqr_f = 57`, `fe_mul_r_nc = 92`, `fe_mul_r = 95`, `INV = 13,470`, `YR_WORDS_NEW = 1,308` (`B^2..B^8` + `17`-bank `OFFS_K8` + unrolled `EXPAND_K8_INPLACE` packing `U_PAIR_2B` and even `L_PAIR_2B` `Y_VIEW` lines + `23`-insn `YALLOC_B_BODY`), `YR_FIX = 13,480`, `YR_BLK = 57,443`, `YR_BLK_MINE = 16,625`. `ytransport.s:yconsume` runs unfiltered (`K_MINE_FILT = 0`, `NODES_ACT = NODES`), reloading `20 x 64 B` (`G_SUB_CONST + 256 -> G34_SCRATCH_K6 + 4096`) per sub-slice (`SUB_OVERHEAD = 362`, `CHUNK_FIXED = 13,927`, `Y_TRANSPORT = 0`). One-time `xframe_init` (`796` insns) initializes `G34_SCRATCH_K6` (including `(G34_SCRATCH_K6 + 64, SQ_T0_BASE)` at `[x29, #128..143]`, `H_OVF_CUR` at `[x29, #208]`, and `(G34_SCRATCH_K6 + 128, SQ_T0_BASE, G34_SCRATCH_K6 + 256, G34_SCRATCH_K6 + 3712)` at `[x29, #400..431]`), while `_init_octad_meta` initializes `[_hm + 176..184]` (`(X3B_TRIG_B, SQ_T0_BASE)` for odd `h`, `(G34_SCRATCH_K6 + 2880, SQ_T0_BASE)` for even `h`).

### 3.2 Direct Lock-Free `G -> H` `CAS`, Quarter-Zeroed `HH_INLINE` + 7-Insn `SWP` `HH_OVF` `ovf_scan`, and Direct `H <-> G` Protocol

- **Quarter-zeroed 4-strip 173-bit `(23, 18, 20, 20)` labels (`p44 = ~p[61:18]`, `HB = 44`, `HB_OVF = 39`, `G = 32`, exact `KB_173` at `KBF = 1794`):** `reqh` / `dlvq` / `sendh_from_req` return `512` 32-byte messages (`16,384` B = exact `16,384`-B reply slot for `MX = 64`).
- **Zero-branch `rem0`/`rem1` inline `2x E64` `bwd` (`leaf.s = 601,299` insns) & exhaustive `2 x 4^768` DAG proof:** iterative 3-color DFS over `[lo_, lo_b_] + 2,304 hh_*` proves zero cycles, pure 1D factorization across all `768/768` leaves (`768` `(0,2,2)` on `2Y_loop`, `767` `(0,2,2)` + `1` `(0,2,1)` on `2Y_exit`, exact `PJ_BASE = 4/3`), `BWD_BASE_2Y = 78,238`, `BWD_BASE_1Y = 39,120`, `H_HIT_DELTA_CROSS = 14381/2304`, `H_HIT_DELTA = 7`, `22` `9`-insn `bwd_done`, `0` `SHX`/`FDX`/`c1b_fix_*`/`fs_bor_*`, and all `8` exact `QSF` cold fold-fixup sites verified (`2x QS_MUL_75_BR` + `6x QS_MUL_73_BR`).
- **Phase-0 unfiltered 2-stage Equal-Sum Octad Wagner (`xemit_sum_p0`, `ovf_scan_p0_s1`, `ovf_scan_p0_s2`):** `xemit_sum_p0` (`K_MINE_FILT = 0`, `b_1 = 112`) routes `A_L` and `-A_R mod 2^112` into Stage-1 homes (`2^24`-bucket tag); `ovf_scan_p0_s1` computes the exact 257-bit integer sum `S = A_L + A_R` (`Q = S >> 112 in [0, 2^145)`) and emits 64-B pair records to Stage-2 homes; `ovf_scan_p0_s2` matches 4-way collisions on `Q` and emits 160-B octad tickets (`NBATCH_MINE = 409,600,000,000`, `K_NEED_MINE = 8,192` octads, `MU_POOL_LO >= 10,613.320917`, `E_MINE <= 2^122.9606`, `P_BAD_X <= 2^-126.1462`).
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 8 * CH = 16,777,216` (`FIX_SITES_Y = (QSF=8, BLK=0 (Lemma V `_BLK_FOLD_BAD=912`))`), `METER_CHUNK = 15`, `d_f <= 2^-40.3260`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 128 inc, 0 fixups; 128x unroll + 17-FAM `K8_01`/`K8_15` + packed `FWD64_ONE` + `4x QS_MUL_70` + `3x QS_MUL_73_BR` + `1x QS_MUL_75_BR`) | `2,899` | `2,899` (`FWD_INC = 91777/4096`, `FWD_FIX = 31`, `fwd(0) = 22`) | `0` |
| Fused `bwd` (2 Ys = 128 inc, 768 leaves, 0 hits/fixups; zero-branch `rem0`/`rem1` `2x E64`, depth-first `K8_PREP_QS` + `x30`-held `OCTAD_R4` + fused `U_PAIR_2B`/`L_PAIR_2B_P1` + 3-table `X3B` + `15`-insn `-v3` `Q_TBL_TOOM3` + `MUL_F128` + `H_ACT`) | `[78,266, 79,962]` | `BWD_BASE_2Y = 78,238`, `BWD_BASE_1Y = 39,120`, `BWD_INC = 39119/64` (incl. `EMIT_INC = 24`), `6*PJ_MEAN` (`PJ_BASE = 4/3`, `FB_FIX = 62`), `BWD_FIX = 31`, `KEY_INC = 0` | `>= 0` |
| 12-KiB `H_ACT_0/1/2` `ST64B` + `EM_J`/`EM_D_TO` hot `CAS` | `4` / leaf | `EMIT = 4` (`EMIT_INC = 24`) | `0` |
| `hh_cold` `CAS`-hit delta (`2,304` handlers, 3-zone `.text`, dual-zero `x19`/`x21`) | `5..7` | `H_HIT_DELTA = 7`, 1D-safe `H_HIT_DELTA_CROSS = 14381/2304` | `>= 0` |
| `ovf_scan` marginal (1792x+56 7-insn `SWP` `HH_OVF` `OVF_REC`, `MH_A = 23`) | `12577/1792` | `OVF_SCAN_REC = 12577/1792` (`OVF_SCAN_GRP = 178`) | `0` |
| `zero16384` quarter-zeroing pass (`2x Z8192`: 16,384 `DC ZVA` at 8-KiB stride) | `32,770` | `ZERO_PASS = 32,770` (`ZW = 4,194,304`) | `0` |
| `secp_fe.s` strictly branchless single-path (`fe_sqr_r/f`, `fe_inv`, `WORDS`, ordinary/mining `yround`) | `53/57/13,470/1,308/57,443/16,625` | `INV = 13,470`, `YR_WORDS_NEW = 1,308`, `YR_FIX = 13,480`, `YR_BLK = 57,443`, `YR_BLK_MINE = 16,625` | `0` |
| `ystage.s` + `ytransport.s` (unfiltered `K_MINE_FILT = 0`, 1,024-sub `yconsume`/`ychunk`) | `64`/ch; `20x64B` reload | `card54_y = 64`/ch, `SUB_OVERHEAD = 362`, `CHUNK_FIXED = 13,927` (`Y_TRANSPORT = 0`) | `>= 0` |
| `pointer_init.s:xframe_init` (`G34_SCRATCH_K6` 64-X + 32-pair table + `[x29,#128..143]`, `[x29,#208]`, `[x29,#400..431]`) | `796` | `XFRAME_INIT = 796`, `FWD_CONST_INIT = 2,097,152` | `0` |
| `Q_TBL_TOOM3` builders (AAPCS64 `2x tbld_qt_lag_pair` + `tbld_qt_lag_single` + chunked `tbld_qt_fe1_192`) | `<= 292 + 101 * n` | `TBLD_QT_FIX = 292`, `TBLD_QT_ROW = 101` | `>= 0` |
| `24x Duff tbld_p1_dir` (`K8_01`, `K = 17,447`) & `4x Duff tbld_p1_dir` (`K8_15`, `K = 34,894`) | `3,840 + 24*p1_45*n`; `640 + 4*p1_48*n` | Exact deterministic bounds in `T_SPEC` (`TBLD_K8_01_ROW`, `TBLD_K8_15_ROW`) | `>= 0` |
| Full `clang -cc1as` (Apple clang 21.0.0) assembled variants (69/69 exit 0) + analytic | `3,730,544 + 262,144 = 3,992,688 B` | `5,242,880 B` (`PROGRAM_BYTES`, `5 MiB`) | `+1,250,192 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py` and cross-checked in `table_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `SQ_0` / `SQ_1` (`SQ_T0+128`, fused) | global (1 / 3-sign) | `115` (`R = 50`) | 64 | 64 PiB | `1024x Duff tbld_sq_dir` | `2^65 / 3*2^65` |
| `SQ_2` (`SQ_T0+64`, `w1[51]`-split) | global (3-sign) | `117` (`R = 50`) | 64 | 64 PiB | `1024x Duff tbld_sq2_dir` | `3*2^67` |
| `SQ_M0` / `SQ_M1` / `SQ_M2` (`SQ_T0+0`, fused) | global (1 / 1 / 3-sign) | `98 / 94 / 116` | 16/16/64 | 64P/128T/64P | `16x tbld_sq_m0` (`4`), `256x clz tbld_sq_m2` (`513/128`) | `2^46 / 2^51 / 3*2^66` |
| `BETA_0` / `BETA_1` / `BETA_2` | global (1 copy) | `86 / 85 / 85` (`R = 46`) | 64 | 4 PiB | `tbld_beta448` (`73/8`) | `2^40 / 2^39 / 2^39` |
| `Z_0` / `Z_1` (`64 x X_j`, `FAM 0..127`) | per-pool (`1,024`) | `96 / 100` (`R = 39`, `g2`-Routed `Q_TBL_TOOM3`) | 256 | 128 TiB | `tbld_qt_lag_pair`/`lag_single`/`fe1_192` (`<= 101`) | `64 * (2^57 + 2^61) * 1,024` |
| `Z2_0` / `Z2_1` / `ZZ2_W2` (`FAM 128..319`) | per-pool (`1,024`) | `100 / s68 / s100` (`R = 38`, `g2`-Routed `Q_TBL_TOOM3`) | 256 | 64 TiB | `tbld_qt_lag_pair`/`lag_single`/`fe1_192` (`<= 101`) | `64 * (2*2^62 + 2^30) * 1,024` |
| `X3B` (`24` tables/pool, `86/85/85`) | per-pool (`1,024`) | `86 + 85 + 85` (`R = 46`) | 64 | 4 PiB | `tbld_p1_dir` (`K = 17,447`) | `24 * 2^41 * 1,024` |
| `K8_01` (`FAM 320..321`, 48-col joint `b^3_lo`) | per-pool (`1,024`) | `101 + 102` (`R = 45`, `56b/57b` latch) | 2048 | 64 PiB | `24x Duff tbld_p1_dir` (`K = 17,447`) | `3 * 2^56 * 1,024` |
| `K8_15` (`FAM 322..336`, 8-col joint `B^2..B^7`) | per-pool (`1,024`) | `3x(102,102,102,103,103)` (`R = 48`) | 256 | 64 PiB | `4x Duff tbld_p1_dir` (`K = 34,894`) | `21 * 2^54 * 1,024` |

Total endpoints: `N_T = 766,443,825,956,490,013,835,264` (`<= 2^79.3426`). All 337 `FAM` ids plus `X3B`, global `SQ_0..2`/`SQ_M0..M2`, and `BETA_0..2` map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`).

**Aperture traffic (128 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` / `LDP` |
|---|---:|---:|
| `Z` (`QT_0/QT_1`) | 256 | 768 |
| `Z2` (`QT_3/QT_4`) | 0 | 768 |
| `ZZ2_W2` (`QT_2`) | 0 | 384 |
| `SQ_TBL` (`QS_MUL`) | 320 | 1920 |
| `X3B` (`86/85/85`) | 48 | 144 |
| `K=8` (`K8_01`, `K8_15`) | 8 | 216 |
| all | 632 | 4200 |

That is `525/16 = 32.8125` logical bank reads/inc (`4,200 / 128`, executed with only **`3` physical `LD64B` instructions per `SQ_T0` trigger** = `960` physical `SQ_TBL` `LD64B`s instead of `1,600`, plus `1,920` `Q_TBL_TOOM3` + `144` `X3B` + `216` `K8` = `3,240` physical `LD64B`s) and `632` route stores (`79/16 = 4.9375`/inc). Remainder table `FWD_REM = (0, 1434, ..., 127*1434)` (128x unroll) and `BWD_FIX = 31`, `BWD_BASE_2Y = 78,238`, `BWD_BASE_1Y = 39,120` (`2x E64`) match all executed 0- through 5-`Y` forward runs to the exact instruction and bracket all executed 1- through 4-`Y` fused backward runs (`bank_checks.py` proving exact `2 x 4^768`-path DAG bounds).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 155,000` power-law groups (`m_g = floor(Q1GD * (g/155000)^(24/32))`, `q_g in [37,433,837, 990,343,035]`, `Q1GD = 7,736,320,000,000`, `MX = 64`), with `MSG = 256`, `GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 64 `RESOLVE_RESERVE = 2^21`, 64 `REQ_RESERVE = 4,096`, and `PAIR_INVERSE_EXC_WORK = 368,536,031,972,184,880,393,739,438`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `5 MiB` `PROGRAM_BYTES`, `COLD_EXPLICIT_BOUND <= 2^113.0018`, incl. `DIRICHLET_SEARCH_BOUND <= 2^53.3860`) | `114.8832` | `~0.0002%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `~0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `114.2420` | `~0.0001%` |
| 4 | Single-pool global Phase-0 Equal-Sum Octad Wagner (`MX = 64`, `K_MINE_FILT = 0`, `b_1 = 112`, `NBATCH_MINE = 409,600,000,000`, `YR_BLK_MINE = 16,625`, `K_NEED_MINE = 8,192` octads, `xemit_sum_p0`/`ovf_scan_p0_s1`/`ovf_scan_p0_s2`) | `122.9606` | `~0.0551%` |
| 5 | Phase 1-3 coin scalars | `103.3998` | `~0.0000%` |
| 6 | Selected `X` setup (`MX = 64`) | `81.0000` | `~0.0000%` |
| 7 | One-time `xframe_init` (`796` insns), `2-MiB` `sub_fwd_const` boot init, & headers (`HEADER = 80`) | `79.0007` | `~0.0000%` |
| 8 | Table construction (`K8_01`, `K8_15`, `g2`-Routed `Q_TBL_TOOM3` at `<= 101`/row, 3-table `X3B`, 3-sign `SQ_0..2`/`SQ_M0..M2`, `BETA_0..2`, `N_T*T_NODE`, `T_SQ_BARRIER`, `T_BUILD_BARRIER`, `POOLREG_INIT`) | `124.4019` | `~0.1495%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `~0.0000%` |
| 10 | Single startup home quarter/half-zeroing (`HH_INLINE` 128 TiB + `HH_OVF` 8 TiB, `2x Z8192`) | `125.0876` | `~0.2405%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `~0.0000%` |
| 12 | Leaf gen + direct-`B` `YALLOC_B_BODY` + unfiltered `yconsume`/`ychunk` (`128x` `FWD_INC=91777/4096`, `2x E64` `BWD_INC=39119/64` incl. `EMIT_INC=24`, `SUB_OVERHEAD=362`, `CHUNK_FIXED=13,927`, `YR_BLK=57,443`, `YR_FIX=13,480`, `INV=13,470`) | `133.7032` | `~94.3286%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(QSF=8)`, `FIX_EXTRA=(QSF=13)`, exact `QS_MUL_75_BR` & checked-fold `QS_MUL_73_BR` `mult=384`) | `118.7895` | `~0.0031%` |
| 14 | Key canonicalization (`_ps(SG)*PJ_MEAN`, `PJ_BASE = 4/3`, `JPATH = 2`, `2 x 4^768`-path DFS DAG) | `127.4494` | `~1.2361%` |
| 15 | Direct `H_ACT_0/1/2` `ST64B`/`CAS`/`STP` leaf emissions (`EMIT = 4` insns/leaf, `EMIT_INC = 24`) | `129.0343` | `~3.7082%` |
| 16 | Direct-home 1792x+56 7-insn `SWP` `HH_OVF` `ovf_scan` + dual-zero `hh_cold` (`H_HIT_DELTA_CROSS = 14381/2304`, `PAIRM_L2`/`PHIN_OVF2`) + `OVF_CHAIN_VISITS * 6` (`PAIRM_L3`/`PAIRM_L4_OVF`) + `WGG_FIX` | `125.1895` | `~0.2581%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` | `88.2520` | `~0.0000%` |
| 18 | Sibling `q`-match + `ovf_inl_hit` checks (`32*ELIST*8 + 4*ELIST*9`, exact 4-strip `KB_173`) | `95.9403` | `~0.0000%` |
| 19 | Candidate listings (`ELIST * 13`, exact 4-strip `KB_173`) | `91.4510` | `~0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT`, schedule-independent 3-branch `M_env` + `rho`-tower `E_{m2}(P01..P67, inv_P01..inv_P67, J_4[h], P03, P47, Q_ALL, inv_QALL, inv_P03, inv_P47)` + 8-regime Bombieri 2-drop 4Q `WLT_PAIR_COEF <= 2^-8.6536`, `D_WLT <= 2^-20.1718`, `PHIN_OVF2`) | `121.3630` | `~0.0182%` |
| 21 | Candidate resolution (`RESOLVE`: 64 pool `X`s, 64 `2^21` reserves, exact 4-strip `KB_173`) | `116.1538` | `~0.0005%` |
| 22 | Phase-4 generator requests (`REQ_SERVE`, direct `H <-> G`, 512-msg 16,384-B reply in 16,384-B slot) | `109.7614` | `~0.0000%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`, 18-ERG `generic.s`) | `114.7659` | `~0.0002%` |
| 24 | Global barriers (stopping-weighted `(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`) | `117.8477` | `~0.0016%` |
| 25 | Phase control | `113.8847` | `~0.0001%` |
| 26 | Final discrete-log output | `20.0000` | `~0.0000%` |
| **Sum** | **`E_run`** | **`133.787405`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.428964`** | **`time_log2 <= 122.463178921749416`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for `F_fast` (`_EPS_FFAST = 1 + 7/2^19`), `MUL_F128`, `F_E1`, `_table18()` (`WH = 91`, `WL = 105`, `NWIN = 1,092`, `D_WJ <= 2^-52.9072`, `D_LAB_SYM <= 2^-11.3250`), 4-strip `KB_C132`, `S2_OVF_MAX`, `PAIRM_L2 <= 1.013410 * 2^-132`, `PAIRM_L3 <= 1.041892 * 2^-264`, `PAIRM_L4_OVF <= 0.997917 * 32 * 2^-396`, Lemma V (`WLT = [(12, 6, 1)] * 5` with zero dead legacy slack, `D_WLT <= 2^-20.1718`, `SQ_M2_ADD_BAD = 7,524 * 2^192 / (r - 1) < 2^-51.1227` weighted by `D_M_MAX`, `SQ_FOLD_BAD <= 2^-20.3222`, `D_M = 357,120`, `D_M_MAX = 428,544`, `_WLT_P_2UP <= 2^-51.2090`, `WLT_SYM_4Q <= 2^-8.6546`, `WLT_PAIR_COEF <= 2^-8.6536`, `DEFWLT <= 2^121.3630`), and Chen-Stein & cap tails at `Q1GD = 7,736,320,000,000` (`MX = 64`, `NODES_ACT = NODES`, `d_f <= 2^-40.3260`, `d_p2 <= 2^-21.9955`, `d_cl <= 2^-33.6590`, `d_rq <= 2^-26.1116`, `d_rl = 0`, `glob <= 2^-25.7604`), giving `lo_run >= 0.9999913387713840` and `p_gate * lo_run >= 0.39` in exact rationals.

Complete self-contained derivations appear in `success.md`, `lemmas.md`, `selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all 69 LLVM `clang -cc1as` audit units (`encoding-audit.json`), `bank_checks.py` (branchless `secp_fe.s` zero-data-dependent-branch audit, `fe_sqr_r/f`, `fe_inv`, paired ordinary/mining `yround`, 33 direct-`B` `Y_VIEW` frames, `2 x 4^768`-path DAG + `2,304` cold hits, `QS_MUL_LD` / `QS_MUL_69` / checked-fold `QS_MUL_73_BR` / exact `QS_MUL_75_BR` live wrap checks, E2E multi-sub-slice `768/768` leaves, 337-FAM + `SQ_0..2`/`SQ_M0..M2` round-trip `384/384` leaves), `xframe_init`/128x `fwd`/2x `E64` `bwd`, `ovf_scan`, Phase-0 unfiltered 4-way Equal-Sum Octad Wagner with 257-bit carry, `reqh`/`dlvq`/`sendh` (`512` msgs = `16,384` B), 18-ERG `generic.s`, `pfilt`/`psel_global`/`ptick`, 7 adversarial tests, `zero16384`, `table_check.py`, `archive_check.py`, `math_checks.py`, `numeric_check.py`, and 56 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 155,000 power-law group intervals satisfy `m_g = floor(Q1GD * (g/155000)^(24/32))` (`q_g in [37,433,837, 990,343,035]`, `COLD_SCHEDULE = 7,476,395,114,496 < 2^43`); every group fits in `<= 24` of 32 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `5 MiB` per endpoint (`3,730,544` assembled bytes + `262,144` analytic bytes = `3,992,688 B <= 5,242,880 B`). The exact cold protocol allowance equals `COLD_EXPLICIT_BOUND = 10,397,459,981,851,232,713,786,939,572,355,072 <= 2^113.0018`.

The nine runtime sources live in two bounded zlib/base85 archives (`runtime.json` = 7 assembly sources, `runtime2.json` = `kernels/a64.py` + `experiment.py`, every file `<= 65,536 B`). `encoding-audit.json` records 69 offline `clang -cc1as` (Apple clang 21.0.0) assemblies across all 7 kernel templates (`leaf.s`: 601,299 insns; `secp_fe.s`: 59,301 insns; `pointer_init.s`: 93 insns; `ystage.s + ytransport.s`: 1,079 insns; `generic.s + route.s`: 267,849 insns) plus 64 generic role/PE bindings (`201` insns = `804 B` each; 15 additional = `12,060 B`): 69/69 exit 0, `3,730,544 B`/endpoint, zero unassembled deltas.
