# Even/Odd 6D Sub-Banked `K_S = 54` (`N_BANK = 2^70`) + Zero-`b` Cold-Continuation `EM_NL*` (`2137/432`) + `K6`/`A0`/`T3#5` Tail-Inlined `PJ_BASE = 1283/2592` + Hoisted `K6_PREP`/`WORDS` + 62x `ovf_scan` + `B = 96` Dirichlet on secp256k1 (122.677679150694368)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh
algorithm coins (every `RNDR` read succeeds with an independent uniform 64-bit value), **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO route latches, 2,048-byte
`DC ZVA` granule on `H`, and ARMv8 `LDAXR`+`WFE` monitor-clear wakeups on 2-KiB ERG-isolated Normal Outer-Shareable flag granules with single-sender `ACK` serialization and no unrelated spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.677679150694368` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 3833677473459199/31250000000000`
(`122.677679150694368`). Every claim here rests exclusively on the self-contained proofs, kernels,
and exact-rational certificate in the files of this package.

The concrete scalar AArch64 construction combines the **Even/Odd 6D coordinate ring with `c & 1023`-invariant GF(64) `0x43` pools (`M_G = 64`, `R_POOL = 16`, `N_POOLS = 1,024`, `MAX_POOL_GEN = 2^48`, invariant under `sigma = (s_hi << 10) | (c' & 1023)`), sub-banked 12-FAM slice-independent joint `K = 6` tables (`7`-bank `512-B` `K6_16` `WK6_7 = (102,)*7` `R = 47`, `5`-bank `128-B` `K6_4` `(103x2, 102x3)` `R = 49`, `K_S = 54`, `SUB_BITS = 12`, `N_SUB = 4,096`, `N_BANK = 2^70`, `2-MiB` `sub_fwd_const`, `FWD_CONST_INIT = 2,097,152`, `XTBLD_PRIV = 0`), asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`, `132`-`FAM`, `T_LATCH`), global 3-window `(86, 85, 85)` 448-bit `BETA_TBL` (`N_T_BETA = 2^41`, `tbld_beta448 = 15 + (73/8)*n`, build `<= 2^90.1899`, 30-insn `ld64b` `BETA_TBL_LOOKUP`) + 448-bit `FFAST_STORE_NEG`/`FFAST_STORE_NEG_S7` + `SQ_TBL` canonical & wrap-free non-canonical squaring (`fe_sqr_r = 58`, `fe_sqr_f = 62`, `SQR_TBL_NC_BODY_H = 51`, `REDC_NC_OUT = 26`) + hoisted `fe_inv` (`INV = 14,516`) + hoisted non-canonical `WORDS`/`yfwd_chain`/`ybwd_chain` (`fe_mul_f = 99`, `fe_mul_r = 95`, `fe_mul_r_nc = 92`, `14`-insn `FADD_CAN`, `YR_WORDS_NEW = 1,160` incl. 24-insn `YALLOC_B_BODY` + dup `A^6` + `st64b` `EXPAND_K6_INPLACE`, `YR_FIX = 14,526`, `YR_BLK = 53,371`, `YR_BLK_MINE = 16,956`), deterministic 4-limb carry-only guarded and 2-limb Dirichlet-stride builders (`tbld_p1_dir_pp/pm` `B = 96` `487/48`, `16x` slow, fix `78`, `K_Z = 4,096`, `K_K6 = 32,768`; 128x 6-insn `tbld_fe1` `B = 128` `389/64`, fix `64`, `K_FE1 = 4,096`; 10-insn `tbld_o2_fe1_dir` `B_o2 = 32`, `B_ab = 16`, `341/32`, fix `76`, `K_O2 = 2,048`, `K_O2AB = 128`, `E_Z_CARRY = 0`, `COLD_EXPLICIT_BOUND <= 2^113.0053` covering `DIRICHLET_SEARCH_BOUND <= 2^53.1849`), direct lock-free `G -> B` archive (`B_LATCH`/`B_META_AP` `LDADD #1`, wrap-free `<= 2^42 * 2,096,160 < 2^63`, bit-63 `G_YDROP` clamp) + single-`fe_inv` 4,096-sub-slice direct `B -> YVIEW` (`38 TiB`) consumption (`EB = 8 TiB`, `#chunks <= 31`, `CHK = 2`, `SUB_OVERHEAD = 216`, `CHUNK_FIXED = 14,827`, `card54_y = 64`/ch, `Y_TRANSPORT = 0`), strict 18-ERG `2-KiB`-spaced `generic.s`, fused `bwd+EM_NL` (4x `PAIR7C`/`PAIR7C_I` w/ hoisted `K6`-latch `K6_PREP_HI_LATCH` + `R_PAIR_YID` + `FDX_U`, `RA`+`st64b` `SPLIT3_BODY` w/ cold `shx_fix_*` `FIX_EXTRA[SHX] = 7`, `y_Y`-hoisted 8-insn `FS_TAIL_EXIT` + deferred `ldp`, `48/48` `T3#5` `M`-fast-path-inlined `NETK_P*` + `6` `K6` Leaf-6/`A0` `T3#5`/`FS`/`B0` tail-inlined `NETK_M*` + zero-`b` direct-continuation `.text.cold` `EM_NL*` w/ `6` inline `bwd_done` epilogues, zero per-leaf `EB` writes), packed 48-B `F_fast` + 22-insn `MUL_F128`, 43-insn `SQ_TBL` (`W_SQ = (30, 113, 113)`), `k_madd = 5` unchecked `EO_INC` folds (8-regime Lemma V `D_M = 259,200`, `D_M_MAX = 311,040`, `D_WLT <= 2^-22.4902`, 4Q `WLT_PAIR_COEF <= 2^-6.0268`, `DEFWLT <= 2^120.1635`), 169-bit direct-`s` zero-danger Zero-`HH_OVF` chaining (`HB = HB_OVF = 43`, `_SIBS = 0`, `_OVF_GROUPS = 1`, `P_DANGER_P0 = P_DANGER_X8 = 0`, `OVF_FA_GUARD = 0`, `CAP_H = 2^46 - 1` + 32-B sink, 62x 6-insn `OVF_REC` `OVF_SCAN_REC = 187/31`, `OVF_INL_HIT = 7`, `OVF_CHAIN_VISIT = 6`, `OVF_VER = 0`, `OVF_LS1 = 8`, `KB_169`), uniform linear stopping (`G_GROUPS = 91,179`, `G_EXP = 32`, `q_g = 85,914,519/85,914,520`, `2` active banks of `64`, `NBAR_ALLOW = 833,620`, stopping-weighted `BARRIER`), and swap-free same-pool `j_1 < j_2` pairs on `MX = 24` `X`/pool** (`K_MINE_FILT = 8`, `NBATCH_MINE = 35.84B`, `K_NEED_MINE = 12,288`, `Q1GD = 7.8336T`, `Q2 = 50,307,840`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256*933*2^39`), **4x `fwd` (`FWD24_ONE = 657`, `FWD_INC = 2629/96`, `FWD_FIX = 23`, `fwd(0) = 19`)**, **2x fused `bwd` (`BWD_BASE_2Y = 34,182`, `BWD_INC_BASE = 5697/8` incl. `EMIT_INC = 30`, `BWD_INC <= 712.1303`, `BWD_FIX = 31`, `FB_FIX = 56`, iterative 3-color DFS `2 x 4^288 + 2 x 4^144`-path miss + `864/432`-handler cold single-leaf hit DAG `PJ_BASE = 1283/2592` with Bombieri-Weil 2D `(L_2, L_3)`/`(L_5, L_6)` bound `D_2D_STAR <= 2^-90.2777`, purely-1D-safe `H_HIT_DELTA_CROSS = 2137/432`, nominal `bwd + 6*PJ_BASE = 308921/432 + (4/3)*P_A_SMALL_HI`)**, **direct `CASP` (`EMIT = 5`, `H_HIT_DELTA = 6` / `2137/432` + `H_HIT_CROSS_BND <= 2^111.8515`, `PAIRM_L2 < 1.013946 * 2^-131`, `D_LAB_SYM <= 2^-11.8270`, `CAND_CAP = 2^36`, `K_CORR = 16`, `K_DEF = 2^31`, exact `PHIN_OVF`, `_OVF_R_EXTRA <= 2^-13.1241`)**, and **`Z4096` `zero16384`**, priced in exact rationals (`N_T <= 2^80.9072`, `T_BUILD_ALL <= 2^124.4779`, `T_LOADS_INC = 83/4`, `E_MINE <= 2^117.3351`, `PSEL_POOL = PSEL_STATIC_CEILING`, `d_f <= 2^-50.2182`, `d_p2 <= 2^-22.8998`).

All work across every processor is charged: cold initialization (including coordinator Dirichlet stride search `DIRICHLET_SEARCH_BOUND <= 2^53.1849`), Phase-0 `X`-pair mining (`A(X) < 2^248`), table construction across all `N_T` shared banks (`SQ_0..2`, `BETA_0..2`, per-pool `Z`/`Z2`/`ZZ2_W2` and `K6_16`/`K6_4`, `XTBLD_PRIV = 0`), two-stage table-build barriers (`T_SQ_BARRIER <= 2^77.5084` + `T_BUILD_BARRIER <= 2^92.8231`), coins, arithmetic, `CASP` emissions, `ovf_scan`, verification, fabric services (`MSG = 256`, `GEN_MUL = 912,688`), wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^116.4684` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,405,277,553,628,742,894,559,515,804,254,604,807,769,696` bytes (`<= 2^140.011836 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132712027910334558621034370248012265394`,
  `p_gate = K_GATE / 2^128 <= 0.390005597736921`.
- Opened-run success lower bound: `lo_run >= 0.999985647034`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.001897` instructions (`<= 2^124.036113`
  units, `<= 31.9965` insns per full-horizon leaf at `Q1GD = 7,833,600,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.643464` instructions
  (`<= 2^122.677679150694368` units).

## 1. Lineage and Credits

This submission is a **direct descendant of `6f3d9394`** (`soispoke`, `122.677679274726`): its kernel archive, certificate, experiment and proofs are the base, including the zero-`b` `.text.cold` `EM_NL*` handlers, `H_HIT_DELTA_CROSS = 2137/432`, `PJ_BASE = 1283/2592` and `FB_FIX = 56`. Only the **schedule constant** `G_BASE` (`90,000 -> 91,179`) and the exact integer split `m_g = floor(Q1GD*g/G_BASE)` differ; that form comes from **`fa460b15`** (`aburan28`, `122.678100131870`). It also builds on **`1cee2cc2`** (`soispoke`, `122.678100256399`, `48/48` `T3#5` `M`-fast-path inlining and 2D Bombieri-Weil `D_2D_STAR`), **`6884e8a3`** (`soispoke`, `122.678287128636`, hoisted `K6_PREP_HI_LATCH`/`R_PAIR_YID` and non-canonical `WORDS`/`yfwd`/`ybwd`), **`2ceae4e5`** (`soispoke`, `122.678505980987`, wrap-free non-canonical `fe_inv`/`yround` and uniform `G = 90,000`), **`a4b740c6`** (`soispoke`, `122.67854647133`, sub-banked `K_S = 54` with `2-MiB` `sub_fwd_const` and quartic reload, 62x `ovf_scan`, `B = 96` `tbld_p1_dir`), **`5374f84a`** (`aburan28`, `122.679050658024`), **`13808c43`**, **`19b2f935`**, **`e44b778e`**, **`342520d4`**, **`a30428c0`**, **`dc3e9705`** (`aburan28`), **`be108102`**, **`efcfd246`**, **`bad9c0c2`**, **`1eb18b32`**, **`a69d9c21`**, **`404801bd`**, **`389625eb`**, **`02e8c0ca`**, **`17d5fb5a`**, **`336d24bb`**, **`9ca6d6c4`**, **`891917a4`**, **`f5a8d9e9`**, **`4e9b681e`**, **`3c95b24e`**, **`895a2a99`**, **`66d877c4`**, **`b339c3de`**, **`f539a346`**, **`17d21b9b`**, **`e748b237`**, **`cc40df81`**, **`1cb4e426`**, **`e52fb5f3`**, **`8f3df51a`**, **`4ba1c1a0`**, and **`9eedf288`**. Public status and earlier scores do not serve as mathematical premises.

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
5. **Shared read-only table banks (`Z_APERTURE`, `T_FWD_APERTURE`, `K6_AP_A/C`, `SQ_T0/1/2`, `BETA_T0/1/2`) and 132 per-`FAM` / `SQ` / `BETA` route latches (`fabric.md` Section 2.3):**
   `Z_APERTURE` (`[0x0900_0000_0000_0000, 0x093c_0000_0000_0000)`, `120 * 128 TiB = 15 PiB`, `FAM 0..119`, combining 48 128-TiB `Z_0`/`Z_1` sub-apertures and 72 64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2` sub-apertures at uniform `128-TiB` slot stride), `T_FWD_APERTURE` (`[0xf800..., 0xfa00...)`, `FAM 120..121` 64-PiB `K6_16`), and the ten 64-PiB `K = 6` apertures `K6_AP_A` (`[0x0100..., 0x0800...)`, `FAM 122..126` `K6_16` and `FAM 127, 131` `K6_4`) and `K6_AP_C` (`[0x0d00..., 0x1000...)`, `FAM 128..130` `K6_4`)
   hold 132 private 64-bit route latches `latch[0..131]` (`1,056 B/G` inside `1,088-B` `T_LATCH` `[0x0c00...0040, 0x0c00...0480)`, with 4 zero-padded tail words `132..135` asserted `0`, and `ST64B` multi-latch updates at `Z_0(j)` base for `(2*j, 2*j+1, 96+j)` from words `(0, 3, 4)`, at `Z2_0(j)` base for `(48+2*j, 48+2*j+1)` from words `(0, 3)`, and at `T_LATCH + 8*fam` for `fam in {120, 128}`);
   `[0x0c00...0480, 0x0c00...0490)` (`B_LATCH`, `16 B/G`) latches `(owner_sub, bank_slot)` (decoding uniquely to 70-bit role-`B` bank `(owner_sub << 6) | bank in [0, 2^70)` and slot `slot in [0, 2^26)`) to target `B_DATA[slot]` at `YVIEW` (`38 TiB`) and `B_META[slot]` at `B_META_AP` (`[0x0c00...04c0, 0x0c00...04d0)`, `16 B/G`, AXI5 `LDADD #1` + `LDP`);
   `[0x7400..., 0x7480...)` (`SQ_T0`), `[0x7600..., 0x7680...)` (`SQ_T1`), and `[0x7800..., 0x7900...)` (`SQ_T2`) hold dedicated latches
   `latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`, updated atomically by `st64b x12,[x20]` at `SQ_T0_BASE`);
   and `[0x7a00..., 0x7a10...)` (`BETA_T0`), `[0x7a20..., 0x7a30...)` (`BETA_T1`), and `[0x7a40..., 0x7a50...)` (`BETA_T2`) hold dedicated latches
   `latch_beta0`, `latch_beta1`, `latch_beta2` (`24 B/G`, updated atomically by `st64b x14,[x1]` at `BETA_T0_BASE`, all in `FABRIC_BYTES`).
   There are `N_T = 2,267,114,070,033,139,771,637,760` (`<= 2^80.9072`) passive table banks (`N_T_Z128 = 48 * 2^74` 128-TiB `Z_0`/`Z_1`, `N_T_Z64 = 72 * 2^74` 64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`, `N_T_64P = 322,818,021,289,917,153,280` 64-PiB `K6_16`/`K6_4`, `N_T_SQ0 = 2^64` 32-PiB `SQ_0`, `N_T_SQ1 = 2^64` 32-PiB `SQ_1`, `N_T_SQ2 = 2^64` 64-PiB `SQ_2`, and `N_T_BETA = 2^40 + 2^39 + 2^39 = 2^41` 4-PiB `BETA_0`/`BETA_1`/`BETA_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`tbld_p1_dir_pp`/`tbld_p1_dir_pm`/`tbld_fe1`/`tbld_o2_fe1_dir`/`tbld_sq`/`tbld_beta448`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and two-stage barriers (`T_SQ_BARRIER` for pre-Phase-0 global `SQ_0..2`/`BETA_0..2`, `T_BUILD_BARRIER` for post-Phase-0 `FAM 0..131`). Reads are priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; 19 non-RAM decode aliases `POOLREG`,
`YVIEW`, `K6_AP_A`, `Z_5BANK_APERTURE`, `H_LATCH` (48 B), `T_LATCH` (1,088 B), `B_LATCH` (16 B), `B_META_AP` (16 B), `K6_AP_C`, `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_FWD_APERTURE`, `SQ_T0_APERTURE`, `SQ_T1_APERTURE`, `SQ_T2_APERTURE`, `BETA_T0_APERTURE`, `BETA_T1_APERTURE`, and `BETA_T2_APERTURE` are checked
pairwise disjoint and disjoint from all 7 backed regions on `G` by `c_service_decode`, 26/26 intervals on `G`). Each role
also carries a conservative `PROGRAM_BYTES + 2 MiB` reserve beyond its interval sum. There is no
relay role `R` (`N_REL = 0`).

**B**: 9,223,372,039,055,736,832 charged bytes per endpoint (`<= 2^63.0001 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x8000000000000000` | 9,223,372,036,854,775,808 |
| `B_META` | `0x8000000000000000` | `0x8000000080000000` | 2,147,483,648 |
| `B_INBOX` | `0x8000000100000000` | `0x8000000101000000` | 16,777,216 |
| `B_CTRL` | `0x8000000200000000` | `0x8000000201000000` | 16,777,216 |
| `B_CODE_GENERIC` | `0x8000000400000000` | `0x8000000401000000` | 16,777,216 |

**G**: 8,404,493,399,729,770,080 charged bytes per endpoint (`<= 2^62.8659 B`; zero private generator lookup tables and zero local `Y`-staging RAM, `7` backed regions).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x320000000000` | 8,796,093,022,208 |
| `CN` | `0x540000000000` | `0x21bf9bc800000` | 501,350,400,000,000 |
| `CNM` | `0x8000000000000` | `0x8032116200000` | 3,440,640,000,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf500eb1d05320620` | 258,509,873,743,392 |

**H**: 4,504,699,163,140,096 charged bytes per endpoint (`2^52.0004 B`; `CAND_CAP = 2^36`, Zero-`HH_OVF`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_INLINE` | `0x7000000000000000` | `0x7001000000000000` | 281,474,976,710,656 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4003010000105000` | 845,524,442,828,800 |
| `NX_OVF` | `0xfff4000000000000` | `0xfff8000000000000` | 1,125,899,906,842,624 |
| `R2_OVERFLOW` | `0xfff8000000000000` | `0x10000000000000000` | 2,251,799,813,685,248 |

**T**: `Z_0`/`Z_1` 128-TiB bank (`FAM in 0..47`): `140,737,510,375,424 B` (`T_BYTES`);
`Z2_0`/`Z2_1`/`ZZ2_W2` 64-TiB bank (`FAM in 48..119`): `70,368,766,197,760 B` (`T_64T_BYTES`);
compact 64-PiB `K6_16`/`K6_4` bank (`FAM in 120..131`): `72,057,594,059,948,032 B` (`T_64P_BYTES`);
global `SQ_0` 32-PiB bank (`[0x7400..., 0x7480...)`): `36,028,797,040,984,064 B` (`T_SQ0_BYTES`);
global `SQ_1` 32-PiB bank (`[0x7600..., 0x7680...)`): `36,028,797,040,984,064 B` (`T_SQ1_BYTES`);
global `SQ_2` 64-PiB bank (`[0x7800..., 0x7900...)`): `72,057,594,059,948,032 B` (`T_SQ2_BYTES`);
global `BETA_0`/`BETA_1`/`BETA_2` 4-PiB banks (`[0x7a00..., 0x7a10...)`, `[0x7a20..., 0x7a30...)`, `[0x7a40..., 0x7a50...)`): `4,503,599,649,390,592 B` (`T_BETA0_BYTES`).
All 132 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0_MEM_REGIONS`, `T_SQ1_MEM_REGIONS`, `T_SQ2_MEM_REGIONS`, `T_BETA0_MEM_REGIONS`, `T_BETA1_MEM_REGIONS`, `T_BETA2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^70`
sub-banked archive banks `B`, `N_T_Z128 = 48 * 2^74` (128-TiB `Z_0`/`Z_1`), `N_T_Z64 = 72 * 2^74` (64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`),
`N_T_64P = 322,818,021,289,917,153,280` (64-PiB `K6_16`/`K6_4`), `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`
(`N_T = 2,267,114,070,033,139,771,637,760`).
Total peak memory is `1,405,277,553,628,742,894,559,515,804,254,604,807,769,696` bytes (`<= 2^140.011836 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^140.0004 B`; `N_BANK * B_BYTES <= 2^133.0001 B` `~0.7749%`, total `T` memory is `<= 2^127.5508 B` `~0.0177%`, `FABRIC_BYTES <= 2^108.3325 B`).

## 3. Even/Odd 6D Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Coordinate Ring, `SQ_TBL`, Asymmetric 5-Bank Joint `ZZ2_W2`, `MUL_F128`, and 12-FAM Joint-Packed `K = 6` (`K6_16`/`K6_4`)

All decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 288 real secp256k1 leaves (`2 Y x 24 X x 6` leaves):
0. **`SQ_TBL` (`kernels/leaf.s`, 43 instructions; runs once per incidence in `EO_INC` while preserving `x22..x26` and `x29`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` into `z = c + 2^30*a + 2^143*b` (`c = z[29:0] < 2^30`,
   `a = z[142:30] < 2^113`, `b = z[255:143] < 2^113`, `s = a + b < 2^114`), using `(SQ_T0_BASE, SQ_T2_BASE)` already pre-loaded in `(x20, x21)` by `EO_INC`'s per-`X_j` `ld64b x20, [x0]`:
   - Computes `adds x16, x12, x14; adc x30, x13, x28`, issues one `st64b x12, [x20]` at `SQ_T0_BASE` to update `(latch_sq0, latch_sq1, latch_sq2) = (x12, x14, x16)` atomically, loads `T_0[a]` via `ld64b x12, [x1]` (word 4 = `SQ_T1_BASE`), interleaves `2*c*z + T_0` into `(x0, x2, x5, x6, x7)`, and loads `T_1[b]` and `T_2[s]` (word 4 = `#0x10000000`) via `ld64b x12` (never touching `x22..x26` or `x29`), folds `delta = x7*C0 - c^2` (`0 < delta < 2^64`), and outputs `z^2 = (x16, x17, x18, x19)`.
1. **Asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`), `-Y` register retention (`x3, x27`), `x20`/`x21` `(bE_E + bE_O)` hoisting, & fused `EO_INC`/`EO_INC_FS` (`kernels/leaf.s:EO_INC`, `563` hot base insns/inc; `EO_INC_FS`, `562` hot base insns/inc on the 8 `EO_PAIR_P4/P3`-preceding incidences/Y):**
   entering `EO_INC`, `add x0, x29, #\qoff; ld64b x20, [x0]` loads the per-`X_j` 64-B aperture line `[SQ_T0_BASE, SQ_T2_BASE, Z_0(j), Z_1(j)|mask39, ZZ2_W2(j), Z2_0(j), Z2_1(j)|mask38, 0]` from `G34_SCRATCH_K6 + 512 + 64*j` into `x20..x27` before 43-insn `SQ_TBL` (leaving `(x3, x27)` holding `-Y`'s `E_E - E_O` torus pair directly across `NETK_P` -> `NETK_M`, and storing `(bE_E + bE_O)` at `[x29, #496..#511]` inside the 64-B `EM_NL_consts` line so `add x0, x29, #448; ld64b x14, [x0]` loads `(bE_E + bE_O)` into `(x20, x21)` while `[H_OVF_CUR, #32]` sits at `[x29, #352..#367]`):
   - **`Z_0`/`Z_1` (`FAM 0..47`, `103` + `103` = `206` outer bits `z[102:0] U z[255:153]`):** `Z_0(j)` (`FAM 2*j`, `128 TiB`, `64b` latch `x8 = z[63:0]` + `39b` row `x9[38:0]`), `Z_1(j)` (`FAM 2*j+1`, `128 TiB`, `64b` latch `x11 = z[255:192]` + `39b` bit-inverted row `~x10[63:25]`, covering `z[255:153]`), tri-latched together with `ZZ2_W2(j)` by one `st64b x8, [x22]` at `Z_0(j)` base updating `(latch[2*j], latch[2*j+1], latch[96+j]) = (x8, x11, x12)` atomically. Each 256-B row stores `+0..+31` `E_0(z)`, `+32..+63` `E_2(z)`, `+64..+95` `O_0(z)`, `+96..+127` `O_1(z)`, `+128..+159` unused padding (ignored by `EO_INC`), and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z)), round_fe1(-E_1(z)))` (built by `2x tbld_p1_dir_pp/pm + 128x 2-limb 2D-Dirichlet tbld_fe1`).
   - **`Z2_0`/`Z2_1` (`FAM 48..95`, `102` + `102` = `204` outer bits `z^2[101:0] U z^2[255:154]`):** `Z2_0(j)` (`FAM 48+2*j`, `64 TiB`, `64b` latch `x16 = z^2[63:0]` + `38b` row `x17[37:0]`), `Z2_1(j)` (`FAM 48+2*j+1`, `64 TiB`, `64b` latch `x19 = z^2[255:192]` + `38b` bit-inverted row `~x18[63:26]`), bi-latched by one `st64b x16, [x25]` at `Z2_0(j)` base updating `(latch[48+2*j], latch[48+2*j+1]) = (x16, x19)` atomically. Each 256-B row stores `+0..+31` `E_0(z^2)`, `+32..+63` `E_2(z^2)`, `+64..+95` `O_0(z^2)`, `+96..+127` `O_1(z^2)`, `+128..+159` `O_2(z^2)`, and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z^2)), round_fe1(-E_1(z^2)))` (with constant term `E1_0 = a` folded into `Z2_0`, built by `2x tbld_p1_dir_pp/pm + 2-limb 3D-Dirichlet tbld_o2_fe1_dir`).
   - **Joint `ZZ2_W2` (`FAM 96..119`, `102` joint middle bits = `50` bits `z[152:103]` + `52` bits `z^2[153:102]`):** `ZZ2_W2(j)` (`FAM 96+j`, `64 TiB`) packs all 102 residual bits of `(z, z^2)` into a single bank with `64b` latch `x12 = (z[152:103] << 14) | z^2[115:102]` built in 2 instructions (`extr x12,x10,x9,#25; bfxil x12,x17,#38,#14`, set by `st64b x8, [x22]` word 4) and `38b` linear row `r = z^2[153:116] = extr(x18, x17, #52)[37:0]`. Because `z[152:103]` sits inside `x12`, the 50-bit `z` contribution is constant across every row of a bank, so `ZZ2_W2(j)` is **1D linear in `r`** with step `cZ2 * 2^116` and builds via `2x tbld_p1_dir_pp/pm + tbld_o2_fe1_dir`.
   - **Carry folds (`k_madd = 5`, `top <= 4`):** each of `E_0, E_2, O_0, O_1` sums 5 non-canonical 5-bank terms (`top <= 4`, `w = 5`, while `O_2` sums 3 terms `top <= 2`, `w = 3`) folded in 1 unchecked `madd` instruction each (and `E_1` sums 5 128-bit torus pairs built from 2-limb Dirichlet torus recurrences with zero modular fold, giving `_FE1_DRIFT = 53/128 + 5/2^26`, `_FE1_L_ERR = 373/128 + 5/2^26`, and exact unchanged `ERRH18`/`ERRL18`, `WH = 96, WL = 97`), yielding `10` `WLT` drop sites (including `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_U`) + `SQ_MADD_BAD` + `SQ_ADC_BAD`, 8-regime `384`-mode Lemma V (average `D_M = 259,200`, max `D_M_MAX = 311,040`, `D_WLT <= 2^-22.4902`).
2. **Packed 48-B `F_fast` + split partial-product 22-instruction `MUL_F128` (`kernels/leaf.s`), `[x29,#0..63]` `st64b x14,[x29]` scratch reuse, `(x3, x27)` `-Y` retention, `(x20, x21)` `(bE_E + bE_O)` hoisting, & inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS`, `NETK_P_A0`/`NETK_M_A0`, `NETK_P_B0`/`NETK_M_B0`) emission:**
   given a 4-limb (256-bit) folded residue `v = (v_0..v_3) in [0, 2^256)` (`E_0, E_2, O_0, O_1, O_2`) and 10 6-limb (384-bit) precomputed `F_fast(c)` (`0 <= 2^384*c/p - F_fast(c) <= _EPS_FFAST = 1 + 7/2^19` across `FFAST_STORE`, `FFAST_STORE_NEG`, `BETA_TBL_STORE`, and biased `FFAST_STORE_NEG_S7` Slot-6 subtraction `F_448_s7(-y) - B_448(y)` on `[1, 2^256) \ {p}`, since `7` is QNR mod `p` and `-7` is non-cube mod `p` so `b, y_Y != 0` on all affine points of secp256k1) constants (`b, beta*b, b^2, beta*b^2, -b*y_Y, beta*b*y_Y, beta^2*y_Y, -y_Y, -b^2*y_Y, beta*b^2*y_Y`) packed at 48-B stride across the first nine slots with 16-B alignment padding before the tenth (`constant-start offsets 128, 176, 224, 272, 320, 368, 416, 464, 512, 576`) and read via `3 + 3 + 2 = 8` 64-B-aligned `ld64b` loads from `Y_VIEW` (`load offsets 128, 192, 256, 320, 384, 448, 512, 576`), split partial-product `MUL_F128` (`MUL_F128`, `MUL_F128_LH/AT8/LO2/HI4/LO4/HI2`) computes the 22-instruction bounded-error 128-bit torus approximation `(oH, oL)` to `2^128 * frac(c * v / p)` (11 insns for `oH`, 11 insns for `oL`; exact truncation residuals `0 <= R_H - oH <= MUL_RH_MAX < 8` and `0 <= R_L - oL <= MUL_RL_MAX < 8 + 2^-16`, proved in `lemmas.md` Section 4.1 and verified in `math_checks.py`, preserving exact `WH = 96, WL = 97, NWIN = 1,200, D_LAB_SYM <= 2^-11.8270`). Each `EO_INC`/`EO_INC_FS` spills Pass 1 `(F_E, bF_E)` into `[x29, #0..31]` via a single `st64b x14, [x29]`, combines the even and odd torus products with the pre-summed `F_E1` pair, retains `-Y`'s `(E_E - E_O)` directly in `(x3, x27)` and stores `(bE_E + bE_O)` at `[x29, #496..#511]`, loads all 8 words `[w2|1, w3, 0, 0, H_LATCH, HH_MASK, bE_E+bE_O_lo, bE_E+bE_O_hi]` into `x14..x21` via `add x0, x29, #448; ld64b x14, [x0]`, and emits all 6 leaves directly via inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS` + `EM_NL_LAST_FS`, `NETK_P_A0`/`NETK_M_A0` + `EM_NL_LAST_A0`, `NETK_P_B0`/`NETK_M_B0` + `EM_NL_LAST_B0`) + `EM_NL` (`EM_NL_LAST` on Leaf 6, direct inline emission with zero per-leaf `EB` writes).
3. **Sub-banked `K_S = 54` (`N_BANK = 2^70`, `WK6_7 = (102,)*7`) 12-FAM joint-packed `K = 6` sextic/quartic `K6_16`/`K6_4` (`FWD24_ONE`, 4x-merged `K6_PREP_HI_LATCH`/`LO`, `RA`+`st64b` `SPLIT3_BODY`), inlined direct-`B` lock-free `WORDS` (`YALLOC_B_BODY` + hoisted `SQ_TBL` bases + `EXPAND_K6_INPLACE`), & single-`fe_inv` 4,096-sub-slice direct `B -> YVIEW` archive (`card54_y = 64`/chain):**
   12 compact 64-PiB `K = 6` families (`FAM 120..131`): `7` slice-independent `512-B` 16-col `K6_16` banks (`FAM 120..126`, uniform `WK6_7 = (102,)*7` at `R = 47`, `55`-bit latches, packing `B_lo = b^3 mod 2^202`, `A^2`, and `A^3` with cross-power tails in `FAM 121` and `FAM 124`, built by `8x tbld_p1_dir_pp/pm` `K = 32,768`, `B = 96` at exact deterministic `<= 624 + (249845/3072)*n` insns/bank, paired with `2-MiB` `sub_fwd_const` `4,096 x 512 B` at `G34 + 0x8000000` (`+0..+127` 4 sextic `Q_0..Q_3` + `+128..+511` 12 quartic `R_0..R_11` constants per sub-slice), `FWD_CONST_INIT = 2,097,152`, `XTBLD_PRIV = 0`) and `5` `128-B` 4-col `K6_4` banks (`FAM 127..131`, `WK6_5 = (103, 103, 102, 102, 102)` at `R = 49`, `54/53`-bit latches, packing `A^4` and `A^5` with cross-power tail in `FAM 129`, built by `2x tbld_p1_dir_pp/pm` `K = 32,768`, `B = 96` at exact deterministic `<= 156 + (124855/6144)*n` insns/bank). `FWD24_ONE` (`657` hot insns/`Y`) issues 2 `ST64B` writes to `T_LATCH + 8*120` and `T_LATCH + 8*128` and evaluates `Q_0..Q_3` via `4 * LKFOLD4`. `K6_PREP_HI_LATCH` loads `(inv_acc[0..3], fwd_acc_ptr, T_LATCH+1024)` from `[x29, #192..239]` via `ld64b x8, [x0]`, hoists the `K6` `st64b x16, [x13]` latch before `PAIR7C_I`/`PAIR7C` (`FDX_U` on `inv(Q_h)`), piggybacks `Y_id` (`x20`) from the first `R_PAIR_YID` `ld64b x16, [x1]` into `[x29, #456]`, reads 12 monic quartic cofactors `R_0..R_11` via `sub_fwd_const` + `R_PAIR_CORE`, and feeds `SPLIT3_BODY`/`SPLIT3_BODY_M64` and `C1BSPLIT_BDAY`/`C1BSPLIT_BDAY_POSTFS` to produce `inv(P_0)..inv(P_11)` and the 24 slopes `z_0..z_23`.
   `secp_fe.s` uses branchless `SQ_TBL` canonical `[0, p)` squaring `SQR_TBL_CAN_BODY`/`SQR_TBL_CAN_BODY_H` (`fe_sqr_r = 58`, `fe_sqr_f = 62`) and wrap-free non-canonical `[0, 2^256)` squaring/reduction `SQR_TBL_NC_BODY_H` (`51` insns: `2^28 <= c_hi <= 2^31 + 2^28`, `0 < x9 = c_hi*C0 - a_0^2 < (2^31 + 2^28)*C0 < 2^64 - C0`, so on `2^256` wrap `x11..x13 = 0` and `x10 + C0 < (2^31 + 2^28 + 1)*C0 < 2^64` with zero carry) and `REDC_NC_OUT` (`26` insns: `t7*C0 < 2^65`, so on `2^256` wrap `o2 = o3 = 0, o1 <= 1` and adding `C0` never carries into `o2`), hoisting `(SQ_T0_BASE, SQ_T2_BASE)` in `(x26, x27)` across register-in/out `fe_inv` (`fe_sqr1/2/3/11_nc_h`, `fe_mul_r_nc = 92`, final `RED`, `INV = 14,516`, saving/restoring `x26..x27`) and across `ybwd_chain`/`ybwd_chain_m` (`14`-insn `FADD_CAN` in `SUMS`, `POINT_CORE_NC` on the 32 `YOUT` points, hoisted `x26` loop end in `yfwd_chain`), non-canonical `A^2, A^3, A^5, b^2, b*y_Y, b^2*y_Y` in `WORDS_LIVE` (`A, A^4, A^6` remain `< p`; single `sub x10,x10,x5` for `b^3 = A - 7`), `stp`-paired `OFFS_K6_*` (`x22, x25` live across `A^2`) + `st64b` `EXPAND_K6_INPLACE`, `FFAST_STORE` (`19` insns), 448-bit `FFAST_STORE_NEG` (`27` insns), biased `FFAST_STORE_NEG_S7` (`29` insns, zero-bias Slot 6 `F_448_s7(-y_Y) - B_448(y_Y)`), and 3-window `(86, 85, 85)` 448-bit `BETA_TBL_LOOKUP` (`30` insns via `ld64b`). In `WORDS`, `A = y_Y^2` and `b^3 = A - 7` are computed first, then inlined `YALLOC_B_BODY` (exact `24` insns/`Y`) executes `dsb sy`, latches `(owner_sub = (y_tag << 10) | (c & 0x3ff), bank_slot = (bank << 26) | slot)` (`y_tag = b^3[255:202]`, 70-bit role-`B` bank `(owner_sub << 6) | bank`) into `16-B` `B_LATCH` (`0x0c00...0480`), performs a lock-free AXI5 `LDADD #1` on `B_META[slot].cur` via `16-B` `B_META_AP` (`0x0c00...04c0`), branchlessly clamps bit-63 overflow saturation (`cur >= 2^63`) to `G_YDROP` (`G34_CTRL_MMIO + 0x7210000`, `2,048 B`), stamps `w3` at `[x8, #1248]`, and increments `u`. `ybank_begin` (`4*n + 11` insns) initializes `B_META[slot].cur = 2^63 - 2^26 = 0x7fff_ffff_fc00_0000` and `tag = valid | k`; because at most `2^42` clusters share `c' & 0x3ff`, total concurrent `LDADD #1` increments to any slot satisfy `<= 2^42 * 2,096,160 = 9.219e18 < 2^63 = 9.223e18`, proving unconditionally that `cur` never wraps `2^64` and bit 63 remains `1` on every post-cap increment. `WORDS` then writes all 21 live `Y_VIEW` lines directly into `[x8]` (either `B_DATA[slot]` via `YVIEW` or `G_YDROP`), including `dup A^6` at `+896..+927` and inline `EXPAND_K6_INPLACE`, executing exact input-independent counts `WORDS_LIVE = 1,153` insns/`Y` (`YR_WORDS_NEW = 1,160` incl. standalone load/hoist + 3-insn `t_words` wrapper), `YR_FIX = 14,526`, `YR_BLK = 53,371` (ordinary), and `YR_BLK_MINE = 16,956` (mining; `bank_checks.py` verifies `fe_sqr_r`, `fe_sqr_f`, `fe_mul_r_nc`, `fe_sqr1_nc_h`, `fe_inv`, `WORDS`, and 1-chain/2-chain ordinary & mining `yround` directly against `SQ_TBL`, `BETA_TBL`, and `B_LATCH`/`B_META_AP`). After `yproduce_group` runs `dsb sy` and signals completion, `yowner_round` and `yaccept_scalar` forward `(owner_sub_base, bank_slot, k)` over 4-page `16-KiB` per-flag `2-KiB` ERG-isolated control blocks to `yconsume`/`ychunk`, which sweeps all `N_SUB = 4,096` sub-banks directly through sealed read-only `YVIEW` (`38 TiB`) with zero per-`Y` copies, verifies `tag == valid | k`, caps total round arrivals at `B_CAP = 2^26 - 1`, closes chunks before overflowing `CH = 2^22` (`#chunks <= 1 + 2*floor(T/(CH+1)) <= 31`, `E[#chunks] <= 1.999527 < 2 = CHK`), stores per-sub-slice `Q_ACC[sub]` at `42 TiB + (2*sub + 1)*1 GiB` inside `8-TiB` `EB`, uses ONE `fe_inv` per chunk, reloads each populated sub-slice's 12 quartic `R_q` constants (`384 B`) from `sub_fwd_const + 512*sub + 128` into `G34_SCRATCH_K6 + 2816` via 6 `ld64b`/`st64b` pairs before calling `bwd`, and unwinds `bwd` in LIFO order (`card54_y = 64 * cd(q, M_G)`, `Y_TRANSPORT = 0`, `SUB_OVERHEAD = 216`, `CHUNK_FIXED = 14,827`, verified end-to-end across two distinct populated sub-slices in a single `fe_inv` chunk in `bank_checks.py`, `archive_check.py`, and `experiment.py`). One-time `pointer_init.s:xframe_init` (`314` dynamic insns once per `G` node, `38` static insns) populates `G34_SCRATCH_K6[+352..+367]`, `G34_SCRATCH_K6[+464..+495]`, and the 24 x 64-B per-`X_j` aperture lines at `G34_SCRATCH_K6[+512..+2047]`.

### 3.2 Direct Lock-Free `G -> H` `CASP`, Direct-`s` 6-Insn Zero-Danger `ovf_scan`, and Direct `H <-> G` Protocol

- **169-bit `(26, 19, 20, 20)` bucket-resolved labels (`p43`) and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `bkt = ~p[61:19] = ~H_hat(u)[61:19]` (43b `HH_INLINE` slot index merging four horizontal strips `p[63:62] in {0, 1, 2, 3}`, `HB = HB_OVF = 43`, zero separate `HH_OVF`), `q[63:26] = H_hat(v)[63:26]` (38b). Fused `bwd` sets **bit 0** of `w2` (`orr x3, x3, #1; str x3, [x29, #448]`)
  so `(w2, w3)` is strictly nonzero even at `g = 0, k = 1` while holding all 45 bits of `k - 1` (bit 63 = bit 44 of `k - 1`);
  `reqh` extracts `c, m` via `ubfx` and packs `[1, H_lo, H_hi, w2, w3, reply_va]` (advancing `reply_va` by
  `6,144 = 24 * 256` bytes via `REQPUT_P4` `add #4096; add #2048`) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
  `REQ_64B` (`[0x8000..., 0xf4a0...)`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`) and `sendh` reads `(H_lo, H_hi, reply_va)` exclusively from `REQ_64B` to return
  all `192` 32-byte messages (`6,144` B) for the `MX = 24` `X_j` values.
- **48-byte `H_LATCH` `STP` + zero-`b` direct-continuation `.text.cold` `EM_J`/`HH_H`/`HH_HL` (`leaf.s`) and 62x-unrolled 6-insn zero-danger `ovf_scan` (`route.s`):**
  hot `CASP` emission takes `EMIT = 5` insns/leaf (`stp` into 48-B `H_LATCH` at `0x0c00...` + `bic/casp/cbnz` + `str \q, [\s, #16]`, leaving `[s, #24] == 0` deterministically across all `2^43` buckets!).
  Cold `CASP` hit writes `stp \q, \s, [x16, #16]` (storing the exact 32-B-aligned `HH_INLINE` bucket VA `\s` in word 3 of `R2_OVERFLOW`) via 18 named `.text.cold` handlers per incidence (`HH_H` `6` insns -> `+5` delta, `HH_HL` `5` insns -> `+4` delta or `+3` when replacing a hot `b rem\k`, and `+6` worst-case on uncovered fallback `b hd*` sites, `+7` saturated) that fall directly into isomorphic `.text.cold` continuations of the remaining incidence leaves (all `18/18` on `16` `FS` and `a0`, `17/18` on `6` `K6` and `b0`, and `2`-zone `4.0`-leaf continuations across the `24` odd incidences, plus `6` inline `10`-insn `bwd_done` epilogues in `COLD_B0`/`b1`), merging into `.text` at long-range `b.hs`/`b.lo`/`b.ne`. Exhaustive iterative 3-color DFS topological DP across all 4 passes (`2Y_loop`, `2Y_exit`, `1Y_loop`, `1Y_exit`) over `[lo_] + 864/432 hh_*` proves zero cycles, exact factor equality `dp[hh][1] == dp[u+1][1]` at every hot callsite `u` (`0` mismatches), and purely-1D-safe cross-group max `H_HIT_DELTA_CROSS = 2137/432` (`4273/864` on `2Y`, `2137/432` on `1Y`, max single delta `6 == H_HIT_DELTA`, zero 2D conditioning on bucket `B`, plus explicit 1D boundary-strip term `H_HIT_CROSS_BND = _WMAIN_CROSS * (455/432) * (3*D_WJ + D_LAB_SYM) * KB_C131 <= 2^111.8515` in Row 16, retaining `H_HIT_DELTA = 6` on same-group pairs and `W_DET_MAX`). End-of-group 62x-unrolled `ovf_scan` reads `(q, s)` directly via `ldp x6, x8, [x24], #32` into a 6-insn `OVF_REC` (`OVF_SCAN_REC = 187/31`, `OVF_SCAN_GRP = 192`): `ldp x12, x11, [x8, #16]; eor x12, x12, x6; cbhi x20, x12, ovf_ih_\idx; str x24, [x8, #24]; cbnz x11, ovf_chain_\idx`. Because every fresh inline bucket has `[x8, #24] == 0` deterministically, there is zero danger zone (`P_DANGER_P0 = P_DANGER_X8 = 0`, `OVF_FA_GUARD = 0`), `OVF_INL_HIT = 7` (`OVF_IHTRAMP`), and `nx_cur = NX_OVF_BASE - 8` gives exact `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6` (`L = 1: 6`, `L = 2: 12`), `OVF_VER = 0`, and `OVF_LS1 = 8` (`_SIBS = 0`, `_OVF_GROUPS = 1`, zero `HH_OVF`, universal `KB_169`).
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^248` (`K_MINE_FILT = 8`, `tst x12, #0xff00000000000000`, `XEMIT_SKIP = 7` insns/pt, `NBATCH_MINE = 8 * 17,500,000 * 256 = 35,840,000,000`) and emits 171 contiguous bits `A[247:77]` (`XEMIT_EMIT_EXTRA = 11`) into `R2_OVERFLOW` (`HH_INLINE` untouched), keeping `P_FS_BORROW = (4/3)*P_A_SMALL_HI <= 0.00520834`;
  `ovf_scan_p0` (`OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 7` via `NX_OVF_BASE - 8` pre-indexing, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`) chains directly in zeroed `HH_INLINE[~p[61:19]].p` (`HB_OVF = 43`); `pfilt` (`<= 49` insns), callback-safe `ptick`
  (`PF_CAND = 287`), and single-collector `psel_global` (`PSEL_POOL = PSEL_STATIC_CEILING = 19,792,870,244,352`) select `K_NEED_MINE = 12,288`
  globally chain-disjoint, distinct-`A` pairs (`MU_POOL_LO >= 17,791.296560`, `E_MINE <= 2^117.335029`, 256-bit outward-ceiled `POIS_LT_K <= 2^-256` and `P_TKT_TAIL <= 2^-256`, `P_FAIL_ALL_POOLS <= 2^-50.4411`, `P_MINE_CAPS <= 2^-55.4579`, `P_BAD_X <= 2^-160.1845`);
  `hh_ovf_clr` (`HH_OVF_CLR_FIX = 14`, `HH_OVF_CLR_REC = 6`) zeroes the touched `[x8, #24]` words and `yhome_reset` (`H_RESET_INIT = 20`) restores clean `HH_INLINE` and cursors (`0xfff8...`, `0xfff4...`) before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 96*CH`
  (`K = 6`, `MX = 24`, `FIX_SITES_Y = (SHX=72, FDX=8, FS=12, BLK=4)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.2182`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 48 inc, 0 fixups; 4x unroll + 12-FAM `K6_16`/`K6_4` + `sub_fwd_const` dual-`A^6` `FWD24_ONE` `4*LKFOLD4`) | `1,337` | `1,337` (`FWD_INC = 2629/96`, `FWD_FIX = 23`, `fwd(0) = 19`) | `0` |
| Fused `bwd` (2 Ys = 48 inc, 288 leaves, 0 hits, 0 fixups; `MX = 24`, `PAIR7C` `inv(Q_h)` `FDX_U` + hoisted `K6_PREP_HI_LATCH`/`R_PAIR_YID`, `563`/`562`-base `EO_INC`/`EO_INC_FS`, `48/48` `T3#5` `M`-inlined + `6` `K6` Leaf-6/`A0` `T3#5` + `y_Y`-hoisted 8-insn `FS_TAIL_EXIT` + `B0` tail-inlined, 43-insn `SQ_TBL`, split `MUL_F128`, inline `NETK_*` + `EM_J`, `2 x 4^288 + 2 x 4^144`-path DFS DAG proved) | `[34,212, 34,516]` | `BWD_INC_BASE = 5697/8` (incl. `EMIT_INC = 30`), expected `BWD_INC <= 712.1303` + `6*PJ_MEAN` (`PJ_BASE = 1283/2592`, `D_2D_STAR <= 2^-90.2777`, `FB_FIX = 56`), `BWD_FIX = 31`, `KEY_INC = 0` | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_J` hot `CASP` emission (`str \q, [\s, #16]`) | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` `CASP`-hit overflow delta (zero-`b` direct-continuation `HH_H`/`HH_HL` across `864/432` handlers + `6` inline `bwd_done` epilogues, normal/sat) | `3,4,5,6` (norm) / `+1` (sat) | `H_HIT_DELTA = 6` (worst-case & same-group), 1D-safe `H_HIT_DELTA_CROSS = 2137/432` + `H_HIT_CROSS_BND`, `+1` sat in `W_DET_MAX` | `>= 0` |
| `ovf_scan` marginal (62 vs 124 recs, 62x 6-insn direct-`s` `OVF_REC`) | `187/31` (`6.032258`) | `OVF_SCAN_REC = 187/31` (`OVF_SCAN_GRP = 192`) | `0` |
| `ovf_chain` visit / FA guard / `p`-check / emit / `OVF_IH` (zero danger zone, `NX_OVF_BASE - 8` pre-indexed) | `6 / 0 / 0 / 8 / 7` | `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6`, `OVF_FA_GUARD = 0`, `OVF_VER = 0`, `OVF_LS1 = 8`, `OVF_INL_HIT = 7` | `0` |
| Phase-0 `A(X)<2^248` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` (rec / visit / ver / emit) & `hh_ovf_clr` (per rec) | `7 / 7 / 3 / 7` & `6` | `OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`, `HH_OVF_CLR_REC = 6` (`HH_OVF_CLR_FIX = 14`) | `0` |
| `zero16384` pass (`Z4096`: 4,096 `DC ZVA`, 8 MiB) | `8,194` | `ZERO_PASS = 8,194` (`ZW = 1,048,576`) | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^22`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^23`) | `<= 19,792,870,244,352` (static) | `PSEL_POOL = PSEL_STATIC_CEILING = 19,792,870,244,352` | `0` |
| `secp_fe.s` (`fe_sqr_r` / `fe_sqr_f` / `fe_inv` / direct-`B` `WORDS` incl. `YALLOC_B_BODY` + non-canonical `SQ_TBL`/`FFAST_NEG_S7` + `st64b` `EXPAND_K6` / ordinary `yround` / mining `yround`) | `58` / `62` / `14,516` / `1,160` / `14,526 + 53,371*c` / `14,526 + 16,956*c` | `INV = 14,516`, `YR_WORDS_NEW = 1,160`, `YR_FIX = 14,526`, `YR_BLK = 53,371`, `YR_BLK_MINE = 16,956` | `0` |
| `ystage.s` + `ytransport.s` direct-`B` lock-free `YALLOC_B_BODY` (`24` inlined in `WORDS`) + 4,096-sub-slice `yconsume`/`ychunk` (incl. 29-insn `ld64b`/`st64b` quartic `R_q` reload/sub, `155` drv/sub, `<= 226+22` drv/extra chunk) over 4-page `16-KiB` ERG-isolated `LDAXR` blocks | `64`/ch; `155`/sub; `248`/chunk | `card54_y = 64`/ch, `SUB_OVERHEAD = FB_FIX + 160 = 216`, `CHUNK_FIXED = 14,827` (`Y_TRANSPORT = 0`) | `>= 0` |
| `pointer_init.s:xframe_init` (one-time per `G` node into `G34_SCRATCH_K6[+352..+367, +464..+495, +512..+2047]`, plus `2-MiB` `sub_fwd_const` boot init) | `314` | `XFRAME_INIT = 314`, `FWD_CONST_INIT = 2,097,152` | `>= 0` |
| `Z_0`/`Z_1` (`2x tbld_p1_dir B=96 + 128x 2-limb tbld_fe1`) & `Z2_0`/`Z2_1`/`ZZ2_W2` (`2x tbld_p1_dir B=96 + 2-limb tbld_o2_fe1_dir K_O2=2048, K_AB=128`, `E_Z_CARRY = 0`) | `<= 220 + (1312055/49152)n` (`Z_0`/`Z_1`); `<= 232 + (387071/12288)n` (`Z2_0`/`Z2_1`/`ZZ2_W2`) | Exact deterministic bounds in `T_SPEC`, `E_Z_CARRY = 0` | `>= 0` |
| `8x tbld_p1_dir` (`K6_16`, `K = 32,768`, `B = 96`) & `2x tbld_p1_dir` (`K6_4`, `K = 32,768`, `B = 96`) | `<= 624 + (249845/3072) n`; `<= 156 + (124855/6144) n` | `624 + (249845/3072) n`; `156 + (124855/6144) n` | `>= 0` |
| `tbld_sq` unconditional forward-only 8x (`SQ_0`/`SQ_1`/`SQ_2`) & `tbld_beta448` 16x 448-bit torus (`BETA_0`/`BETA_1`/`BETA_2`) | `<= 24 + (81/4) n`; `15 + (73/8) n` | `24 + (81/4) n`; `15 + (73/8) n` | `>= 0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `786,368 + 262,144 = 1,048,512 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+64 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py` and cross-checked in `table_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `SQ_0` (`SQ_T0` `[0x7400..., 0x7480...)`, word 4 = `SQ_T1_BASE`) | global (1 copy) | `113` (`R = 49`, bank `a[63:0]`) | 64 | 32 PiB | `tbld_sq`: `81/4` | `2^64` |
| `SQ_1` (`SQ_T1` `[0x7600..., 0x7680...)`, word 4 = `0`) | global (1 copy) | `113` (`R = 49`, bank `b[63:0]`) | 64 | 32 PiB | `tbld_sq`: `81/4` | `2^64` |
| `SQ_2` (`SQ_T2` `[0x7800..., 0x7900...)`, word 4 = `#0x10000000`) | global (1 copy) | `114` (`R = 50`, bank `s[63:0]`) | 64 | 64 PiB | `tbld_sq`: `81/4` | `2^64` |
| `BETA_0` (`BETA_T0` `[0x7a00..., 0x7a10...)`, pre-biased `-3*2^45`) | global (1 copy) | `86` (`R = 46`, bank `v[85:46]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^40` |
| `BETA_1` (`BETA_T1` `[0x7a20..., 0x7a30...)`) | global (1 copy) | `85` (`R = 46`, bank `v[170:132]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `BETA_2` (`BETA_T2` `[0x7a40..., 0x7a50...)`) | global (1 copy) | `85` (`R = 46`, bank `v[255:217]`) | 64 | 4 PiB | `tbld_beta448`: `73/8` | `2^39` |
| `Z_0` (24 x `X_j`, `FAM 2*j` in `0..46`) | per-pool (`1,024`) | `103` (`R = 39`, 1D) | 256 | 128 TiB | `2*tbld_p1_dir + 128x tbld_fe1`: `1312055/49152` | `24 * 2^74` |
| `Z_1` (24 x `X_j`, `FAM 2*j+1` in `1..47`) | per-pool (`1,024`) | `103` (`R = 39`, 1D `~row`) | 256 | 128 TiB | `2*tbld_p1_dir + 128x tbld_fe1`: `1312055/49152` | `24 * 2^74` |
| `Z2_0` (24 x `X_j`, `FAM 48+2*j` in `48..94`) | per-pool (`1,024`) | `102` (`R = 38`, 1D) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `387071/12288` | `24 * 2^74` |
| `Z2_1` (24 x `X_j`, `FAM 48+2*j+1` in `49..95`) | per-pool (`1,024`) | `102` (`R = 38`, 1D `~row`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `387071/12288` | `24 * 2^74` |
| `ZZ2_W2` (24 x `X_j`, `FAM 96+j` in `96..119`) | per-pool (`1,024`) | `102` (`50+52`, `R = 38`, 1D in `z^2[153:116]`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `387071/12288` | `24 * 2^74` |
| `K6_16` (`FAM 120..126`, 16-col joint `B_lo/A^2/A^3`) | per-pool (`1,024`) | `102x7` (`R = 47`, `55b` latch) | 512 | 64 PiB | `8*tbld_p1_dir` (`K=32768`): `249845/3072` | `7 * 2^65` |
| `K6_4` (`FAM 127..131`, 4-col joint `A^4/A^5`) | per-pool (`1,024`) | `103x2, 102x3` (`R = 49`, `54/53b` latch) | 128 | 64 PiB | `2*tbld_p1_dir` (`K=32768`): `124855/6144` | `7 * 2^63` |

Total endpoints: `N_T_Z128 = 48 * 2^74`, `N_T_Z64 = 72 * 2^74`, `N_T_64P = 322,818,021,289,917,153,280`,
`N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`,
`N_T = 2,267,114,070,033,139,771,637,760` (`<= 2^80.9072`). All 132 `FAM` ids plus global `SQ_0`/`SQ_1`/`SQ_2` and `BETA_0`/`BETA_1`/`BETA_2`
map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md` Section 1).

**Frame words.** One-time `pointer_init.s:xframe_init` (`314` dynamic insns once per `G` node, Row 7) writes `[H_OVF_CUR, #32]` at `G34_SCRATCH_K6 + 352..367`, writes `EM_NL_consts[2..5] = [0, 0, H_LATCH, HH_MASK]` at `G34_SCRATCH_K6 + 464..495`, and populates the 24 x 64-B per-`X_j` aperture lines at `G34_SCRATCH_K6 + 512 + 64*j` (`[SQ_T0_BASE, SQ_T2_BASE, Z_0(j), Z_1(j)|mask39, ZZ2_W2(j), Z2_0(j), Z2_1(j)|mask38, 0]`). Ordinary generators use `8-TiB` `EB = [42 TiB, 50 TiB)` to hold `4,096` per-sub-slice `1-GiB` `Q_ACC[sub]` buffers at `42 TiB + (2*sub + 1)*1 GiB` (while the sole controller `g = 2^58` retains the base `1,796.5 MiB` (`1.7544 GiB`) for Phase-0 collector arrays). `secp_fe.s:WORDS` (`1,160` insns/`Y` incl. `t_words` wrapper) executes inlined `YALLOC_B_BODY` (`24` insns) to obtain a lock-free `B_DATA` frame pointer via `B_LATCH`/`B_META_AP` `LDADD #1` (or `G_YDROP` on bit-63 saturation) and writes all 21 live `Y_VIEW` lines directly into `[x8]` including `dup A^6` and inline `EXPAND_K6_INPLACE`, verified end-to-end across all 33 `yround` frames in `bank_checks.py`.

**Aperture traffic (48 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `Z` (`Z_0/Z_1`) | 48 | 288 |
| `Z2` (`Z2_0/Z2_1`) | 48 | 288 |
| `ZZ2_W2` (joint `W2`) | 0 | 144 |
| `SQ_0`/`SQ_1`/`SQ_2` | 48 | 144 |
| `K=6` (`K6_16`, `K6_4`) | 6 | 132 |
| all | 150 | 996 |

That is `83/4 = 20.75` aperture `LD64B` and `150` `ST64B` multi-latch store instructions
(`3.125`/inc). Over the full horizon the apertures serve at most
`2^130.7922` `LD64B` (`2^128.8254` stopping-weighted). Remainder tables `FWD_REM = (0, 657, 1314, 1971)` (4x unroll) and
`BWD_FIX = 31`, `BWD_BASE_2Y = 34,182`, `BWD_REM = (0, 17092)` (2x unroll) match all executed 0- through 5-`Y`
forward runs to the exact instruction and bracket all executed 1- through 4-`Y` fused backward runs (`bank_checks.py` proving exact `2 x 4^288 + 2 x 4^144`-path DAG bounds). A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.0399` bit per unit of `k`.

**Exact deterministic 4-limb carry-only guarded and 2-limb Dirichlet-stride build and barrier.** `tbld_p1_dir_pp`/`tbld_p1_dir_pm`, 128x 2-limb 2D-Dirichlet `tbld_fe1`, 2-limb 3D-Dirichlet `tbld_o2_fe1_dir`, `tbld_sq`, and `tbld_beta448` build `Z_0/1`, `Z2_0/1`, `ZZ2_W2`, `K = 6`, `SQ`, and `BETA` deterministically with `E_Z_CARRY = 0` (`success.md` Section 7.6):
- For every 2D linear pair `(ds, dt)` in `Z_0/1`, `Z2_0/1`, `ZZ2_W2` (`K_Z = 4,096`) and `K6_16`/`K6_4` (`K_K6 = 32,768`), the sole controller finds once per pool-table-pair a Pigeonhole Dirichlet stride `s in [1, K^2]` and sign `sgn in {+1, -1}` with `0 <= ds_eff < p/K` and `|dt_eff| < p/K`. Partitioning `n = 2^R` rows into `<= 2` uniform-length coset calls (`39` fixed insns/call -> `78` fixed total) to `tbld_p1_dir_pp` or `tbld_p1_dir_pm`, each 96-row block (`B = 96`, with `16x`-unrolled slow loop) checks exact 4-limb carry-only wrap guards (`G_s = 2^256 - 1 - 96*ds_eff`, `G_t = 2^256 - 1 - 96*dt_eff` for `pp` or `96*|dt_eff|` for `pm`, zero false positives for every `ds_eff, dt_eff in [0, p)`): fast blocks run `974` insns (`487/48 = 10.145833`/row), slow blocks guarantee `>= 1` true wrap (`<= +214`/wrap, `W_s + W_t <= 2*n/K + 2*s`), giving exact deterministic `<= 78 + (487/48 + 428/K + 960*K^2/n)*n` insns/pass (`192 B` stack): `31579/3072` (`R = 39`), `31669/3072` (`R = 38`), `249845/24576` (`R = 47`, `8x` = `624 + (249845/3072)*n`), and `124855/12288` (`R = 49`, `2x` = `156 + (124855/6144)*n`).
- For `Z_0`/`Z_1` slice 2 (`R = 39`), 2D Dirichlet Pigeonhole (`K_FE1 = 4,096`) finds stride `s in [1, K_FE1^2]` and sign `sgn` making both 128-bit torus steps `(da_eff, db_eff)` satisfy `|da_eff|, |db_eff| < 2^128/K_FE1`; 128x-unrolled 6-insn 2-limb `st64b` `tbld_fe1` advances 2-limb accumulators across `B = 128`-row blocks (`|drift| <= 127/4096 + 1/2^64 < 1/32` ULP per bank) at `389/64` fast-row insns (`32` fixed insns/call -> `64` total), giving exact deterministic `<= 64 + (389/64 + 1850*K_FE1^2/2^39)*n = 64 + (100509/16384)*n` insns/bank (`Z_0`/`Z_1` totals `<= 220 + (1312055/49152)*n`).
- For `Z2_0`/`Z2_1`/`ZZ2_W2` slice 2 (`R = 38`, `O_2` + 128-bit `F_E1`), weighted 3D Dirichlet Pigeonhole (`K_O2 = 2,048`, `K_O2AB = 128`) finds stride `s in [1, K_O2*K_O2AB^2]` and sign `sgn` with `0 <= d_O2_eff < p/K_O2` and `|da_eff|, |db_eff| < 2^128/K_O2AB`; 10-insn 2-limb `tbld_o2_fe1_dir` (`B_ab = 16`, `B_o2 = 32`, exact 4-limb carry-only guard `G_o2 = 2^256 - 1 - 32*d_O2_eff` with zero false positives, `|drift| <= 15/128 + 15/2^64 < 1/8` ULP per bank) runs `341/32` fast-row insns (`38` fixed insns/call -> `76` total, non-final slow-block excess `295`), giving exact deterministic `<= 76 + (341/32 + 295/K_O2 + 670*K_O2*K_O2AB^2/2^38)*n = 76 + (44573/4096)*n` insns/bank (`Z2_0`/`Z2_1`/`ZZ2_W2` totals `<= 232 + (387071/12288)*n`, `E_Z_CARRY = 0`). Combined 5-bank `E_1` torus drift is `<= 2*(1/32) + 3*(1/8) + 5/2^26 = 53/128 + 5/2^26 = _FE1_DRIFT` (`_FE1_L_ERR = 373/128 + 5/2^26`), keeping `ERRH18` and `ERRL18` bit-for-bit identical (`lemmas.md` Section 4.1). Total coordinator Dirichlet search work is `DIRICHLET_SEARCH_BOUND = 10,238,652,333,686,784 <= 2^53.1849` insns inside `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0053`.
- For unified forward-only `tbld_sq` (`SQ_0`/`SQ_1`/`SQ_2`, `x3 = +64`, zero direction selector), every `SQ_ROW` statically contains 20 instructions plus 2 loop instructions per 8 rows and 24 prologue/epilogue instructions, yielding the unconditional static upper bound `<= 24 + (81/4)*n` insns for all inputs (`SQ_0 + SQ_1 + SQ_2 <= 2^119.3399`); for global `BETA_0`/`BETA_1`/`BETA_2`, 16x-unrolled 448-bit torus `tbld_beta448` runs exact `15 + (73/8)*n` insns (`<= 2^90.1899` total).
- `table_check.py` verifies `tbld`, multi-coset exact 4-limb carry-only guarded `tbld_p1_dir_pp`/`tbld_p1_dir_pm`, 128x 2-limb 2D-Dirichlet `tbld_fe1`, exact 4-limb guarded 2-limb 3D-Dirichlet `tbld_o2_fe1_dir` (including adversarial small-step `d in {0, 1}` near `p-1`/`2^190` and multi-wrap tests), unconditional forward-only `tbld_sq` (including `SQ_2` bank 0 `v0 = 0, d0 = 2^45*C0, step2 = 2^46*C0` and a 20-insn/row worst case), and 16x `tbld_beta448` inside bounded bank intervals on `T`'s 64-KiB `builder_stack` and asserts every builder constant against `certificate.py`. `bank_checks.py` runs an integrated strict-provenance 132-FAM builder-to-reader sparse-memory round-trip (`144/144` exact EC leaves, with `+128..+159` padding of `Z_0`/`Z_1` poisoned with `0xdeadbeefcafebabe`). Row 8 charges all builds (`<= 2^124.4779` total, `~0.1358%` of `E_run`, including `K6_16` `<= 2^121.1531` `~0.0135%`, `K6_4` `<= 2^119.1523` `~0.0034%`, `Z_0/1`/`Z2_0/1`/`ZZ2_W2` `<= 2^124.2380` `~0.1149%` with `E_Z_CARRY = 0`, global `SQ_0 + SQ_1 + SQ_2 <= 2^119.3399`, global `BETA_0 + BETA_1 + BETA_2 <= 2^90.1899`, `N_T * T_NODE <= 2^105.5527`, `T_SQ_BARRIER <= 2^77.5084`, `T_BUILD_BARRIER <= 2^92.8231`, and `XTBLD_PRIV = 0`).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 91,179` uniform groups
(`m_g = floor(Q1GD * g/91179)`, `Q1GD = 7,833,600,000,000`, `MX = 24`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 24 `RESOLVE_RESERVE = 2^21`, 24 `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 137,737,076,721,973,999,137,303,022` (all `log2` columns rounded outward/upward; `Share of E_run` rounded to nearest 0.0001%):

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0053`, incl. `DIRICHLET_SEARCH_BOUND <= 2^53.1849`) | `113.7581` | `~0.0001%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `~0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `113.4577` | `~0.0001%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 24`, `A(X)<2^248` filter `K_MINE_FILT = 8`, `NBATCH_MINE = 35,840,000,000`, `SQ_TBL` hoisted `YR_BLK_MINE = 16,956`, `K_NEED_MINE = 12,288`, `TKT_CAP = 2^23`, per-chain `b_(g,b)`, 96-B `CNM`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = PSEL_STATIC_CEILING`, `OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`, `HH_OVF_CLR_REC = 6`) | `117.3351` | `~0.0010%` |
| 5 | Phase 1-3 coin scalars | `102.4178` | `~0.0000%` |
| 6 | Selected `X` setup (`MX = 24`) | `79.5850` | `~0.0000%` |
| 7 | One-time `xframe_init` (`314` insns), `2-MiB` `sub_fwd_const` boot init (`FWD_CONST_INIT = 2,097,152`), & headers (`HEADER = 80`) | `79.0003` | `~0.0000%` |
| 8 | Table construction: slice-independent 12-FAM joint-packed `K6_16` (`102x7`, `8x tbld_p1_dir B=96, K=32768`, `XTBLD_PRIV = 0`) + `K6_4` (`2x tbld_p1_dir B=96, K=32768` 128-B), shared asymmetric 5-bank `Z_0/1`/`Z2_0/1`/`ZZ2_W2` (`E_Z_CARRY = 0`)/`SQ_0`/`SQ_1`/`SQ_2` (`tbld_sq`)/`BETA_0`/`BETA_1`/`BETA_2` (`tbld_beta448`), `N_T * T_NODE`, `T_SQ_BARRIER`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `124.4779` | `~0.1358%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `~0.0000%` |
| 10 | Single startup home zeroing: `HH_INLINE` (`256 TiB/H`, Zero-`HH_OVF`, `Z4096` `DC ZVA`) | `126.0004` | `~0.3902%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `~0.0000%` |
| 12 | Leaf generation + sub-banked `K_S = 54` direct-`B` `YALLOC_B_BODY` `LDADD #1` + single-`fe_inv` 4,096-sub-slice `yconsume`/`ychunk` (`FWD_INC=2629/96`, fused `BWD_INC<=712.1303` incl. `EMIT_INC=30`, `KEY_INC=0`, `SUB_OVERHEAD=216` incl. quartic `R_q` reload, `CHUNK_FIXED=14,827`, `card54_y=64`/ch, `Y_TRANSPORT=0`, hoisted `SQ_TBL`+`ld64b` `BETA_TBL`+direct-`B` `WORDS` `YR_BLK=53,371`, `YR_FIX=14,526`, `INV=14,516`) | `133.9232` | `~94.6894%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(SHX=72, FDX=8, FS=12, BLK=4)`, `FIX_EXTRA=(SHX=7, FDX=5, FS=7, BLK=8)`) | `108.1969` | `~0.0000%` |
| 14 | Key canonicalization branch paths (`PJ_BASE = 1283/2592 + ...`, iterative 3-color DFS `2 x 4^288 + 2 x 4^144`-path DAG + 2D Bombieri-Weil `D_2D_STAR <= 2^-90.2777`) | `126.0208` | `~0.3958%` |
| 15 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3572` | `~3.9976%` |
| 16 | Direct-home 62x 6-insn direct-`s` Zero-`HH_OVF` `ovf_scan` + `hh_cold` overflows (`147031/13392` 1D-safe cross-group via zero-`b` `.text.cold` continuations + `H_HIT_CROSS_BND <= 2^111.8515`, `373/31` same-group, `PAIRM_L2` w/ exact per-group `PHIN_OVF`) + `OVF_CHAIN_VISITS * 6` (`_SIBS = 0`, zero danger zone) + `WGG_FIX` | `125.9624` | `~0.3801%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`292*(C0+1)*L_CHAIN/(r-1)`) | `86.8321` | `~0.0000%` |
| 18 | `ovf_inl_hit` checks (`4*ELIST*7`, `OVF_VER = 0`, `_SIBS = 0`, universal `KB_169`) | `96.3985` | `~0.0000%` |
| 19 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1) = ELIST * 8`, universal `KB_169`) | `94.5912` | `~0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT` w/ linear overflow records + 4-quadrant First-Drop Symmetry `WLT_PAIR_COEF <= 2^-6.0268`, exact per-group `PHIN_OVF` `1*_WMAIN`, `_OVF_GROUPS = 1`, `OVF_CHAIN_VISIT = 6`, `OVF_VER = 0`, `OVF_LS1 = 8`, `D_WLT <= 2^-22.4902`, `KB_169`) | `120.1635` | `~0.0068%` |
| 21 | Candidate resolution (`RESOLVE`: 24 pool `X`s, 24 `2^21` reserves, universal `KB_169`) | `118.0779` | `~0.0016%` |
| 22 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 24*REQ_RESERVE`, direct `H <-> G`, 192-msg 6,144-B reply, universal `KB_169`) | `113.4856` | `~0.0001%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`, 18-ERG `generic.s`) | `114.6608` | `~0.0002%` |
| 24 | Global barriers (stopping-weighted `(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`: `<= 9` `F_{g-1}`-gated barriers per entered group and `<= 13,014` unweighted startup/teardown barriers; `9*G_GROUPS*BARRIER` also in `W_DET_MAX`) | `117.7487` | `~0.0013%` |
| 25 | Phase control | `113.1100` | `~0.0001%` |
| 26 | Final discrete-log output | `20.0000` | `~0.0000%` |
| **Sum** | **`E_run`** | **`134.001897`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.643464`** | **`time_log2 <= 122.677679150694368`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for `F_fast` (`_EPS_FFAST = 1 + 7/2^19`), `MUL_F128` (`MUL_RH_MAX < 8`, `MUL_RL_MAX < 8 + 2^-16`), `F_E1` (5 banks of 2-limb Dirichlet torus recurrences, `_FE1_DRIFT = 53/128 + 5/2^26`, `_FE1_L_ERR = 373/128 + 5/2^26`), `_table18()`, `324`-pair `(s_1, i_1, s_2, i_2)` averaged `D_LAB_SYM`, 4-strip `KB_C131`, and exact L2 + Stepanov-Schmidt `PAIRM_L2` directly on the executed Even/Odd 6D pipeline (169-bit `(26, 19, 20, 20)` bucket-resolved labels `p43`, dropping `p[63:62]` on ordinary Phases 1-4; Phase 0 uses 171-bit):
- `ERRH = [[-60, 35], [-26, 39], [-34, 43]]` (`WH = 96`, `ELO = -60`, `EHI = 39`; per-`(s, i)` `ERRH18`),
- `ERRL = [[-59, 37], [-27, 42], [-34, 46]]` (`WL = 97`; per-`(s, i)` `ERRL18`),
- `NWIN = 1,200`, `D_WJ <= 2^-52.7711`, `D_LAB_SYM <= 2^-11.8270` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(s) <= 2^-12.0855 <= D_LAB_SYM`, `success.md` Section 7.7), `KB_C131 / KB_BUCKET <= 0.375601` (`c19c_c131`, coarse 131-bit same-`u` `c9_kb_131: <= 48 * KB_BUCKET < 96 * KB_BUCKET`, 3-shift `c_sib7_coarse`), and exact L2 + Schmidt `PAIRM_L2 < 1.013946 * 2^-131` (`F4_L2 = 1037/1024`, `_L2_TERM23 < 2^-149.3`, `c19c_l2`),
- Lemma V (`success.md` Section 7.4): all unchecked drop sites (`10` in `WLT`: `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_U` `(36, 2^66, 2)`, `R_PAIR` `madd` `(24, 9, 1)`, `SPLIT3_BODY` `FDX_U` `(12, 2^66, 2)`, all five unchecked `EO_INC` `madd` folds `E_0, E_2, O_0, O_1` with `w = 5` and `O_2` with `w = 3`, `k_madd = 5`, plus `SQ_TBL` `W_SQ = (30, 113, 113)` 3 `madd` lines `SQ_MADD_BAD < 2^-27.83` and final `adc x17` wrap `SQ_ADC_BAD < 2^-59.41`), `384` distinct modes and 8-regime pole degrees `(9, 21, 60, 72, 69, 69, 120, 120)`, with even `X_{2q}` (`12/24` incidences) running `C1BSPLIT` fold 1 only (`kappa in {0, -2^128}`, `2` modes) vs odd `X_{2q+1}` (`kappa in {0, -2^128, -2^129}`, `3` modes), giving **`D_WLT <= 2^-22.4902`**, average **`D_M = 259,200`**, and worst-case **`D_M_MAX = 311,040`**,
- Cap and defect tails at `Q1GD = 7,833,600,000,000` (`MX = 24`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `M_G = 64`, `N_POOLS = 2^10 = 1,024`, `R_POOL = 16`, `K_S = 54`, `SUB_BITS = 12`, `N_SUB = 4,096`, `N_BANK = 2^70`, `G = 91,179`, `G_EXP = 32`, `CAP_H = 2^46 - 1`, `CAND_CAP = 2^36`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`):
  `d_f <= 2^-50.2182`, `d_p2 <= 2^-22.8998`, `d_cl <= 2^-29.7976`, `d_rq <= 2^-22.2526`,
  `d_rl = 0`, `glob <= 2^-23.5378`, giving `lo_run >= 0.999985647034` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md`, `selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all 69 LLVM 23.1.3 audit units (`encoding-audit.json`), `bank_checks.py` (`SQ_TBL` `fe_sqr_r/f`, `fe_inv`, inlined `yround` + 33 direct-`B` `Y_VIEW` frames + `YALLOC_B_BODY` `LDADD`/`G_YDROP` clamp, exhaustive `2 x 4^288 + 2 x 4^144`-path DAG proof, end-to-end multi-sub-slice `yconsume -> ychunk -> fwd -> fe_inv -> quartic reload -> bwd` integration across two populated sub-slices in one `fe_inv` chunk from poisoned `G34_SCRATCH_K6[+2816..+3199]` giving `288/288` exact EC leaves), `xframe_init`/4x `fwd`/2x fused `bwd` (`288/288` exact EC leaves, 10 dead `Y_VIEW` lines poisoned), 43-insn `SQ_TBL` carry drops, strict-provenance 132-FAM + `SQ_0..2` builder-to-reader round-trip (`144/144` leaves) + `tbld_beta448`, 62x 6-insn `ovf_scan` (`OVF_CHAIN_VISIT = 6`), Phase-0 `A < 2^248` `xemit_ovf`/`ovf_scan_p0`/`hh_ovf_clr`/`yhome_reset`, direct `reqh`/`dlvq`/`sendh`, 18-ERG `generic.s`, `yworker_once`, `pfilt`/`psel_global`/`ptick`, 7 adversarial tests, `Z4096` `zero16384`, `ychunk`/`ycmd_gen`/`yboot_*`/`ybank_sweep`, `table_check.py`, `archive_check.py`, `math_checks.py` (including GF(64) `sigma = (s_hi << 10) | (c' & 1023)` pool-invariance verification), `numeric_check.py`, and 53 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 91,179 uniform group intervals satisfy `m_g = floor(Q1GD * g/91179)` (`COLD_SCHEDULE = 4,398,021,345,280 < 2^42`);
every group has `85,914,519` or `85,914,520` chains, fitting 2 of 64 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`786,368` LLVM-assembled bytes + `262,144` analytic bytes
= `1,048,512 B <= 1,048,576 B`). The exact cold protocol allowance equals
`COLD_EXPLICIT_BOUND = 10,422,654,381,841,503,168,095,738,377,011,200 <= 2^113.0053`.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies (`-triple=aarch64-none-elf -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj`) across all 7 kernel templates (`leaf.s`: 166,579 insns; `secp_fe.s`: 8,001 insns; `pointer_init.s`: 38 insns; `ystage.s + ytransport.s`: 1,095 insns; `generic.s + route.s`: 17,864 insns; subtotal `193,577` insns = `774,308 B`) plus 64 generic role/PE bindings (`201` insns = `804 B` each; 15 additional = `12,060 B`): 69/69 exit 0, `786,368 B`/endpoint, zero unassembled deltas. The Python experiment verifies all 7 input, 5 expanded-template, and 64 generic-binding SHA-256 digests and counts against `encoding-audit.json` without invoking LLVM inside the container.
