# Even/Odd 6D `PAIR7C` `FDX_U` + `a0` Tail-Inlining + Direct-`B` Archive + 18-ERG `generic.s` + Asym-`Z` 2-Limb Dirichlet (`M_G = 64`, `N_POOLS = 2^10`, `132`-`FAM`, `MX = 24`) on secp256k1 (122.679050658023968)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh
algorithm coins (every `RNDR` read succeeds with an independent uniform 64-bit value), **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO route latches, 2,048-byte
`DC ZVA` granule on `H`, and ARMv8 `LDAXR`+`WFE` monitor-clear wakeups on 2-KiB ERG-isolated Normal Outer-Shareable flag granules with single-sender `ACK` serialization and no unrelated spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.679050658023968` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 3833720333063249/31250000000000`
(`122.679050658023968`). Every claim here rests exclusively on the self-contained proofs, kernels,
and exact-rational certificate in the files of this package.

The concrete scalar AArch64 construction combines the **Even/Odd 6D coordinate ring with a 12-FAM joint-packed slice-independent `K = 6` table decomposition (`7`-bank `512-B` `K6_16` `WK6_7 = (104x5, 103x2)` at `R = 47`, `5`-bank `128-B` `K6_4` `WK6_5 = (103x2, 102x3)` at `R = 49`, `K_S = 42`, `M_G = 64`, `N_POOLS = 2^10`, `R_POOL = 16`, `512-B` `G_FWD_CONST[0..15]`, `FWD_CONST_INIT = 4,096`, `XTBLD_PRIV = 0`), an asymmetric 5-bank joint `ZZ2_W2` decomposition (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`, `132`-`FAM`, `T_LATCH`), global 3-window `(86, 85, 85)` 448-bit direct-torus `BETA_TBL` (`N_T_BETA = 2^41` x `4-PiB`, `tbld_beta448 = 15 + (73/8)*n`, build `<= 2^90.1899`; 30-insn `ld64b` `BETA_TBL_LOOKUP`) + 448-bit `FFAST_STORE_NEG` + `SQ_TBL` canonical squaring (`fe_sqr_r = 58`, `fe_sqr_f = 62`) + zero-mov `REDC_CAN_OUT` + direct-`B` lock-free `WORDS` (`fe_mul_f = 99`, `fe_mul_r = 95`, `INV = 17,871`, `YR_WORDS_NEW = 1,211` with the `yalloc_b` body and all nine `fe_sqr_r`/`fe_mul_r` call sites inlined (no `bl`/`ret` pair) + dup `A^6` + `EXPAND_K6_INPLACE`, `YR_FIX = 17,881`, `YR_BLK = 55,834`, `YR_BLK_MINE = 17,770`), deterministic exact 4-limb carry-only guarded and 2-limb Dirichlet-stride builders (`tbld_p1_dir_pp/pm` `B = 64` `327/32` fast-row, fix `78`, `K_Z = 4,096`, `K_K6 = 16,384`; 128x 6-insn 2-limb 2D-Dirichlet `st64b` `tbld_fe1` `B = 128` `389/64` fast-row, fix `64`, `K_FE1 = 4,096`; 10-insn 2-limb 3D-Dirichlet `tbld_o2_fe1_dir` `B_o2 = 32`, `B_ab = 16`, `341/32` fast-row, fix `76`, `K_O2 = 1,024`, `K_O2AB = 256`, `E_Z_CARRY = 0`, `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0053` covering `DIRICHLET_SEARCH_BOUND <= 2^51.6725`), direct lock-free `G -> B` archive allocation via `16-B` `B_LATCH` (`0x0c00...0480`) + `16-B` `B_META_AP` (`0x0c00...04c0`) AXI5 `LDADD #1` with unconditional wrap-free proof (`<= 2^42 * 2,096,160 < 2^63`) and branchless bit-63 `G_YDROP` (`2,048 B`) clamp + direct read-only `B -> YVIEW` (`38 TiB`) consumption by `yowner_round`/`yaccept_scalar` over 4-page `16-KiB` per-flag `2-KiB` ERG-isolated control blocks (`card54_y = 64`/chain, `Y_TRANSPORT = 0`), strict 18-ERG `2-KiB`-spaced `generic.s` control layout (`PE 0..15` in ERGs `0..15` at `2048*p`, `INBOX_LOCK` in ERG 16 `+32768`, `READY` in ERG 17 `+34816` inside `64-KiB` `generic_control`), fused `bwd+EM_NL` emission (`ZZ2_W2` latch, `st64b x14,[x29]`, `x3`/`x27` `-Y` retention, `x20`/`x21` `bE_E + bE_O` in `[x29,#448..511]`, `RA`+`st64b` `SPLIT3_BODY`, 4x `PAIR7C`/`PAIR7C_I` w/ 64-B `ld64b` `K6_PREP_HI_LATCH` and unchecked `inv(Q_h)` `FDX_U`, `FS`/`a0`/`b0` tail-inlined `NETK_P/M` + `EM_NL*` w/ zero per-leaf `EB` writes), packed 48-B `F_fast` (error `<= 1 + 7/2^19`) + 22-insn `MUL_F128`, 43-insn `SQ_TBL` (`W_SQ = (30, 113, 113)`), `k_madd = 5` unchecked `EO_INC` folds (8-regime Lemma V `D_M = 259,200`, `D_M_MAX = 311,040`, `D_WLT <= 2^-22.4902`, linear + 4Q First-Drop Symmetry `WLT_PAIR_COEF <= 2^-6.0268`, `DEFWLT <= 2^120.1643`), 169-bit direct-`s` zero-danger Zero-`HH_OVF` chaining (`HB = HB_OVF = 43`, `_SIBS = 0`, `_OVF_GROUPS = 1`, `str q,[s,#16]` keeps `[s,#24] = 0` so `P_DANGER_P0 = P_DANGER_X8 = 0`, `OVF_FA_GUARD = 0`; `stp q,s,[x16,#16]` into `R2_OVERFLOW = [0xfff8..., 2^64)` w/ `CAP_H = 2^46 - 1` + 32-B sink; 32x 6-insn `OVF_REC` `OVF_SCAN_REC = 97/16`, `OVF_INL_HIT = 7`, `NX_OVF_BASE - 8` `OVF_CHAIN_VISIT = 6`, `OVF_VER = 0`, `OVF_LS1 = 8`, universal `KB_169` domination), stopping-weighted `BARRIER` (`(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`), and swap-free same-pool `j_1 < j_2` pairs (`SAME_M_SAME_POOL * (MX - 1) / (2 * MX)` in `GOOD_NODE_PAIRS`) on `MX = 24` selected `X` points per pool** (`H = 4` sextics, `12` quartics, `2,048-B` `Y_VIEW`, `BANK_SLOT_BITS = 26`, `K_MINE_FILT = 8`, `NBATCH_MINE = 35,840,000,000`, `K_NEED_MINE = 12,288`, `Q1GD = 8.2944T`, `Q2 = 50,307,840`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`), **4x `fwd` (`FWD24_ONE = 657`, `FWD_INC = 2629/96`, `FWD_FIX = 26`, `fwd(0) = 22`)**, **2x fused `bwd` (`BWD_BASE_2Y = 34,186`, `BWD_INC_BASE = 17093/24` incl. `EMIT_INC = 30`, `BWD_INC <= 712.2136`, `BWD_FIX = 32`, `2 x 4^288 + 2 x 4^144`-path DAG `PJ_BASE = 14/27`, `H_HIT_DELTA_CROSS = 305/54`, nominal `bwd + 6*PJ_BASE = 51503/72 + (4/3)*P_A_SMALL_HI`)**, **direct lock-free `G -> H` `CASP` (`EMIT = 5`, `H_HIT_DELTA = 6` / `H_HIT_DELTA_CROSS = 305/54` + `H_HIT_CROSS_BND <= 2^110.2704`, `PAIRM_L2 < 1.013946 * 2^-131`, `D_LAB_SYM <= 2^-11.8270`, `CAND_CAP = 2^36`, `K_CORR = 16`, `K_DEF = 2^31`, exact `PHIN_OVF`, `_OVF_R_EXTRA <= 2^-12.8919`)**, and **`Z4096` `zero16384`**, all priced in exact rationals in `certificate.py` (`N_T <= 2^80.9076`, `T_BUILD_ALL <= 2^124.8040`, `T_LOADS_INC = 83/4`, `E_MINE <= 2^117.4170`, `PSEL_POOL = PSEL_STATIC_CEILING`, `d_f <= 2^-50.1357`, `d_p2 <= 2^-22.8173`).

All work across every processor is charged: cold initialization (including coordinator Dirichlet stride search `DIRICHLET_SEARCH_BOUND <= 2^51.6725`), Phase-0 `X`-pair mining (`A(X) < 2^248`), table construction across all `N_T` shared banks (global `SQ_0`, `SQ_1`, `SQ_2`, global `BETA_0`, `BETA_1`, `BETA_2`, and per-pool asymmetric 5-bank `Z`/`Z2`/`ZZ2_W2` and `K6_16`/`K6_4`, `XTBLD_PRIV = 0`), explicit two-stage table-build completion barriers (`T_SQ_BARRIER <= 2^77.5084` for pre-Phase-0 global `SQ_0..2`/`BETA_0..2` + `N_T`-wide `T_BUILD_BARRIER` for post-Phase-0 `FAM 0..131`), coins, arithmetic, direct `CASP` emissions, group-end `ovf_scan`, candidate verification, explicit scalar memory-fabric services (`MSG = 256`, `GEN_MUL = 912,688`), serialized generic wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^116.5598` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,394,436,370,102,923,923,674,216,435,076,819,830,967,904` bytes (`<= 2^140.000663 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132711649466122332593834144027231002343`,
  `p_gate = K_GATE / 2^128 <= 0.390004485589337`.
- Opened-run success lower bound: `lo_run >= 0.999988498621`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.003273` instructions (`<= 2^124.037489`
  units, `<= 30.2478` insns per full-horizon leaf at `Q1GD = 8,294,400,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.644835` instructions
  (`<= 2^122.679050658023968` units).

## 0. Implementation-only change in this package (rung 38)

This package is the `13808c43` package (`122.679087283189944`) with call/return
overhead removed from the hot ordinary-Y producer and chain loops. No algorithm,
table, schedule, probability bound, memory bound, kernel body or gate constant was
changed. The edited `kernels/secp_fe.s` replaces each `bl fe_sqr_r`, `bl fe_mul_r`
or `bl fe_mul_f` inside `WORDS`, `WORDSM`, `POINT`, `POINTX`, `DEN`, `ybwd_chain`
and `ybwd_chain_m` by the callee body without the trailing `ret`, and replaces the
`bl yalloc_b` in `WORDS` by the `yalloc_b` body without its `ret`. Every inlined
body is the identical instruction sequence of the existing subroutine and preserves
the same registers (`fe_sqr_r`/`fe_mul_r` preserve `x4,x8,x29,x30,sp`; `fe_mul_f`
preserves `x4,x8,x29,x30,sp`; `yalloc_b` preserves `x4,x10..x13,x19..x30,sp`).
Removing the `bl`+`ret` pair saves exactly two instructions per inlined call,
executed once per call on the hot path. The measured ordinary-Y counts become
`YR_WORDS_NEW = 1,211` (was `1,231`), `YR_BLK = 55,834` (was `56,794`), and mining
`YR_BLK_MINE = 17,770` (was `18,138`); `YR_FIX = 17,881` is unchanged. The assembled
source grows from `362,152 B` to `381,008 B`, still `381,008 + 262,144 = 643,152 B
<= 1,048,576 B`; peak reserved memory is unchanged. The resulting exact certificate
is `122.679050658023968` (`3833720333063249/31250000000000`). `bank_checks.py`
measures the new counts directly from the executed expanded sources, and
`certificate.py` re-derives every row from those counts; the success gate and all
probability bounds are unchanged.

## 1. Lineage and Credits

This submission builds directly on **`19b2f935`** (`soispoke`, `122.679348038728220`, direct-`B` `LDADD #1` archive, 18-ERG `generic.s`, asymmetric 5-bank `Z`/`Z2`/`ZZ2_W2`, exact 4-limb guarded 2-limb Dirichlet builders, unconditional forward-only `tbld_sq`, 6-insn `ovf_scan`, `K6_PREP_HI_LATCH`, `SQ_TBL` canonical squaring, and 4Q `DEFWLT`), **`e44b778e`** (`soispoke`, `122.681506510314345`), **`342520d4`** (`soispoke`, `122.682293969484236`), **`a30428c0`** (`soispoke`, `122.683603040145668`), **`dc3e9705`** (`aburan28`, `122.687664329278`, exact `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND` and `PSEL_POOL = PSEL_STATIC_CEILING`), **`be108102`** (`soispoke`, `122.687665009068704`), **`efcfd246`**, **`bad9c0c2`**, **`1eb18b32`**, **`a69d9c21`**, **`404801bd`**, **`389625eb`**, **`02e8c0ca`**, **`17d5fb5a`**, **`336d24bb`**, **`9ca6d6c4`**, **`891917a4`**, **`f5a8d9e9`**, **`4e9b681e`**, **`3c95b24e`**, **`895a2a99`**, **`66d877c4`**, **`b339c3de`**, **`f539a346`**, **`17d21b9b`**, **`e748b237`**, **`cc40df81`**, **`1cb4e426`**, **`e52fb5f3`**, **`8f3df51a`**, **`4ba1c1a0`**, and **`9eedf288`**. Public status and earlier scores do not serve as mathematical premises.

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
   `[0x0c00...0480, 0x0c00...0490)` (`B_LATCH`, `16 B/G`) latches `(bank_route, slot)` to target `B_DATA[slot]` at `YVIEW` (`38 TiB`) and `B_META[slot]` at `B_META_AP` (`[0x0c00...04c0, 0x0c00...04d0)`, `16 B/G`, AXI5 `LDADD #1` + `LDP`);
   `[0x7400..., 0x7480...)` (`SQ_T0`), `[0x7600..., 0x7680...)` (`SQ_T1`), and `[0x7800..., 0x7900...)` (`SQ_T2`) hold dedicated latches
   `latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`, updated atomically by `st64b x12,[x20]` at `SQ_T0_BASE`);
   and `[0x7a00..., 0x7a10...)` (`BETA_T0`), `[0x7a20..., 0x7a30...)` (`BETA_T1`), and `[0x7a40..., 0x7a50...)` (`BETA_T2`) hold dedicated latches
   `latch_beta0`, `latch_beta1`, `latch_beta2` (`24 B/G`, updated atomically by `st64b x14,[x1]` at `BETA_T0_BASE`, all in `FABRIC_BYTES`).
   There are `N_T = 2,267,741,259,331,645,896,392,704` (`<= 2^80.9076`) passive table banks (`N_T_Z128 = 48 * 2^74` 128-TiB `Z_0`/`Z_1`, `N_T_Z64 = 72 * 2^74` 64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`, `N_T_64P = 950,007,319,796,041,908,224` 64-PiB `K6_16`/`K6_4`, `N_T_SQ0 = 2^64` 32-PiB `SQ_0`, `N_T_SQ1 = 2^64` 32-PiB `SQ_1`, `N_T_SQ2 = 2^64` 64-PiB `SQ_2`, and `N_T_BETA = 2^40 + 2^39 + 2^39 = 2^41` 4-PiB `BETA_0`/`BETA_1`/`BETA_2`),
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

**G**: 8,404,529,438,675,701,344 charged bytes per endpoint (`<= 2^62.8659 B`; zero private generator lookup tables and zero local `Y`-staging RAM, `7` backed regions).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x2a2000000000` | 137,438,953,472 |
| `CN` | `0x540000000000` | `0x236cc31000000` | 530,841,600,000,000 |
| `CNM` | `0x8000000000000` | `0x8032116200000` | 3,440,640,000,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf500f8f189440620` | 273,716,273,743,392 |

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

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^58`
archive banks `B`, `N_T_Z128 = 48 * 2^74` (128-TiB `Z_0`/`Z_1`), `N_T_Z64 = 72 * 2^74` (64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2`),
`N_T_64P = 950,007,319,796,041,908,224` (64-PiB `K6_16`/`K6_4`), `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`
(`N_T = 2,267,741,259,331,645,896,392,704`).
Total peak memory is `1,394,436,370,102,923,923,674,216,435,076,819,830,967,904` bytes (`<= 2^140.000663 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^140.0004 B`; total `T` memory is `<= 2^127.7912 B`, `FABRIC_BYTES <= 2^108.3325 B`).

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
   - **Carry folds (`k_madd = 5`, `top <= 4`):** each of `E_0, E_2, O_0, O_1` sums 5 non-canonical 5-bank terms (`top <= 4`, `w = 5`, while `O_2` sums 3 terms `top <= 2`, `w = 3`) folded in 1 unchecked `madd` instruction each (and `E_1` sums 5 128-bit torus pairs built from 2-limb Dirichlet torus recurrences with zero modular fold, giving `_FE1_DRIFT = 1/4 + 5/2^26`, `_FE1_L_ERR = 11/4 + 5/2^26`, and exact unchanged `ERRH18`/`ERRL18`, `WH = 96, WL = 97`), yielding `10` `WLT` drop sites (including `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_U`) + `SQ_MADD_BAD` + `SQ_ADC_BAD`, 8-regime `384`-mode Lemma V (average `D_M = 259,200`, max `D_M_MAX = 311,040`, `D_WLT <= 2^-22.4902`).
2. **Packed 48-B `F_fast` + split partial-product 22-instruction `MUL_F128` (`kernels/leaf.s`), `[x29,#0..63]` `st64b x14,[x29]` scratch reuse, `(x3, x27)` `-Y` retention, `(x20, x21)` `(bE_E + bE_O)` hoisting, & inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS`, `NETK_P_A0`/`NETK_M_A0`, `NETK_P_B0`/`NETK_M_B0`) emission:**
   given a 4-limb (256-bit) folded residue `v = (v_0..v_3) in [0, 2^256)` (`E_0, E_2, O_0, O_1, O_2`) and 10 6-limb (384-bit) precomputed `F_fast(c)` (`0 <= 2^384*c/p - F_fast(c) <= _EPS_FFAST = 1 + 7/2^19` across `FFAST_STORE`, `FFAST_STORE_NEG`, `BETA_TBL_STORE`, and Slot-6 subtraction `F_448(-y) - B_448(y) - 6*2^45`, since `7` is QNR mod `p` and `-7` is non-cube mod `p` so `b, y_Y != 0` on all affine points of secp256k1) constants (`b, beta*b, b^2, beta*b^2, -b*y_Y, beta*b*y_Y, beta^2*y_Y, -y_Y, -b^2*y_Y, beta*b^2*y_Y`) packed at 48-B stride across the first nine slots with 16-B alignment padding before the tenth (`constant-start offsets 128, 176, 224, 272, 320, 368, 416, 464, 512, 576`) and read via `3 + 3 + 2 = 8` 64-B-aligned `ld64b` loads from `Y_VIEW` (`load offsets 128, 192, 256, 320, 384, 448, 512, 576`), split partial-product `MUL_F128` (`MUL_F128`, `MUL_F128_LH/AT8/LO2/HI4/LO4/HI2`) computes the 22-instruction bounded-error 128-bit torus approximation `(oH, oL)` to `2^128 * frac(c * v / p)` (11 insns for `oH`, 11 insns for `oL`; exact truncation residuals `0 <= R_H - oH <= MUL_RH_MAX < 8` and `0 <= R_L - oL <= MUL_RL_MAX < 8 + 2^-16`, proved in `lemmas.md` Section 4.1 and verified in `math_checks.py`, preserving exact `WH = 96, WL = 97, NWIN = 1,200, D_LAB_SYM <= 2^-11.8270`). Each `EO_INC`/`EO_INC_FS` spills Pass 1 `(F_E, bF_E)` into `[x29, #0..31]` via a single `st64b x14, [x29]`, combines the even and odd torus products with the pre-summed `F_E1` pair, retains `-Y`'s `(E_E - E_O)` directly in `(x3, x27)` and stores `(bE_E + bE_O)` at `[x29, #496..#511]`, loads all 8 words `[w2|1, w3, 0, 0, H_LATCH, HH_MASK, bE_E+bE_O_lo, bE_E+bE_O_hi]` into `x14..x21` via `add x0, x29, #448; ld64b x14, [x0]`, and emits all 6 leaves directly via inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS` + `EM_NL_LAST_FS`, `NETK_P_A0`/`NETK_M_A0` + `EM_NL_LAST_A0`, `NETK_P_B0`/`NETK_M_B0` + `EM_NL_LAST_B0`) + `EM_NL` (`EM_NL_LAST` on Leaf 6, direct inline emission with zero per-leaf `EB` writes).
3. **12-FAM joint-packed `K = 6` sextic/quartic `K6_16`/`K6_4` (`FWD24_ONE`, 4x-merged `K6_PREP_HI_LATCH`/`LO`, `RA`+`st64b` `SPLIT3_BODY`), direct-`B` lock-free `WORDS` (`yalloc_b` + `EXPAND_K6_INPLACE`), & direct `B -> YVIEW` archive (`card54_y = 64`/chain):**
   12 compact 64-PiB `K = 6` families (`FAM 120..131`): `7` slice-independent `512-B` 16-col `K6_16` banks (`FAM 120..126`, `WK6_7 = (104, 104, 104, 104, 104, 103, 103)` at `R = 47`, `57/56`-bit latches, packing `B_lo = b^3 mod 2^214`, `A^2`, and `A^3` with cross-power tails in `FAM 122` and `FAM 124`, built by `8x tbld_p1_dir_pp/pm` at exact deterministic `<= 624 + (83987/1024)*n` insns/bank, paired with `512-B` `G_FWD_CONST[0..15]`, `FWD_CONST_INIT = 4,096`, `XTBLD_PRIV = 0`) and `5` `128-B` 4-col `K6_4` banks (`FAM 127..131`, `WK6_5 = (103, 103, 102, 102, 102)` at `R = 49`, `54/53`-bit latches, packing `A^4` and `A^5` with cross-power tail in `FAM 129`, built by `2x tbld_p1_dir_pp/pm` at exact deterministic `<= 156 + (335909/16384)*n` insns/bank). `FWD24_ONE` (`657` hot insns/`Y`) issues 2 `ST64B` writes to `T_LATCH + 8*120` and `T_LATCH + 8*128` and evaluates `Q_0..Q_3` via `4 * LKFOLD4`. `K6_PREP_HI_LATCH` loads `(inv_acc[0..3], fwd_acc_ptr, T_LATCH+1024)` from `[x29, #192..239]` via one `ld64b x8, [x0]` + `sub x1, x12, #64`, runs `PAIR7C_I, PAIR7C, PAIR7C_I, PAIR7C` (with unchecked `inv(Q_h)` `FDX_U` and checked `inv_acc` `FDX`), reads 12 monic quartic cofactors `R_0..R_11` via `G_FWD_CONST` + `R_PAIR_CORE`, and feeds `SPLIT3_BODY`/`SPLIT3_BODY_M64` and `C1BSPLIT_BDAY`/`C1BSPLIT_BDAY_POSTFS` to produce `inv(P_0)..inv(P_11)` and the 24 slopes `z_0..z_23`.
   `secp_fe.s` uses branchless `SQ_TBL` canonical `[0, p)` squaring `SQR_TBL_CAN_BODY` (`fe_sqr_r = 58`, `fe_sqr_f = 62`), branchless zero-mov canonical `REDC_CAN`/`REDC_CAN_OUT` (`x4 = C0` live, `fe_mul_f = 99`, `fe_mul_r = 95`, `fe_inv = 17,871`), non-destructive `FFAST_STORE` (`19` insns), 448-bit `FFAST_STORE_NEG` (`28` insns), and 3-window `(86, 85, 85)` 448-bit direct-torus `BETA_TBL_LOOKUP` (`30` insns via `ld64b`, Slot 6 `F_448(-y_Y) - B_448(y_Y) - 6*2^45`). In `WORDS`, `A = y_Y^2` and `b^3 = A - 7` are computed first, then the inlined `yalloc_b` body (`26` insns, no call/return pair) executes `dsb sy`, latches `(bank_route = ((sigma << 6) | bank), slot)` into `16-B` `B_LATCH` (`0x0c00...0480`), performs a lock-free AXI5 `LDADD #1` on `B_META[slot].cur` via `16-B` `B_META_AP` (`0x0c00...04c0`), branchlessly clamps bit-63 overflow saturation (`cur >= 2^63`) to `G_YDROP` (`G34_CTRL_MMIO + 0x7210000`, `2,048 B`), stamps `w3` at `[x8, #1248]`, and increments `u`. `ybank_begin` (`4*n + 11` insns) initializes `B_META[slot].cur = 2^63 - 2^26 = 0x7fff_ffff_fc00_0000` and `tag = valid | k`; because at most `2^42` clusters share `c' & 0x3ff`, total concurrent `LDADD #1` increments to any slot satisfy `<= 2^42 * 2,096,160 = 9.219e18 < 2^63 = 9.223e18`, proving unconditionally that `cur` never wraps `2^64` and bit 63 remains `1` on every post-cap increment. `WORDS` then writes all 21 live `Y_VIEW` lines directly into `[x8]` (either `B_DATA[slot]` via `YVIEW` or `G_YDROP`), including `dup A^6` at `+896..+927` and inline `EXPAND_K6_INPLACE` (`K6_16`/`K6_4` col 1 at `+928..+1023` and `K6_16` cols `2..7` at `+1280..+1663`), executing exact input-independent counts `WORDS = 1,208` insns/`Y` (`YR_WORDS_NEW = 1,211` incl. the 3-insn `t_words` wrapper), `YR_FIX = 17,881`, `YR_BLK = 55,834` (ordinary), and `YR_BLK_MINE = 17,770` (mining; `bank_checks.py` verifies `fe_sqr_r`, `fe_sqr_f`, `fe_inv`, `WORDS`, and 1-chain/2-chain ordinary & mining `yround` directly against `SQ_TBL`, `BETA_TBL`, and `B_LATCH`/`B_META_AP`). After `yproduce_group` runs `dsb sy` and signals completion, `yowner_round` (`37` insns prefix) latches `B_LATCH`, loads `(cur, tag)` from `B_META_AP`, verifies `tag == valid | k`, clamps bit-63 count to `2^26`, consumes directly from sealed read-only `YVIEW` (`38 TiB`) with zero per-`Y` copies, and offers `(count, k, bank_route, slot)` to the 63 cluster members via `yoffer_scalar` over 4-page `16-KiB` per-flag `2-KiB` ERG-isolated control blocks; `yaccept_scalar` (`28` pre-signaled / `30` with `wfe; b` prefix) latches the member's `B_LATCH` and consumes `YVIEW` directly (`card54_y = 64 * cd(q, M_G)`, `Y_TRANSPORT = 0`, verified by interleaved receiver-sleeps-first `LDAXR`/`WFE` + concurrent `yalloc_b` `LDADD #1`/`G_YDROP` clamp + stale-tag rejection tests in `archive_check.py`). One-time `pointer_init.s:xframe_init` (`314` dynamic insns once per `G` node, `38` static insns) populates `G34_SCRATCH_K6[+352..+367]`, `G34_SCRATCH_K6[+464..+495]`, and the 24 x 64-B per-`X_j` aperture lines at `G34_SCRATCH_K6[+512..+2047]`.

### 3.2 Direct Lock-Free `G -> H` `CASP`, Direct-`s` 6-Insn Zero-Danger `ovf_scan`, and Direct `H <-> G` Protocol

- **169-bit `(26, 19, 20, 20)` bucket-resolved labels (`p43`) and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `bkt = ~p[61:19] = ~H_hat(u)[61:19]` (43b `HH_INLINE` slot index merging four horizontal strips `p[63:62] in {0, 1, 2, 3}`, `HB = HB_OVF = 43`, zero separate `HH_OVF`), `q[63:26] = H_hat(v)[63:26]` (38b). Fused `bwd` sets **bit 0** of `w2` (`orr x3, x3, #1; str x3, [x29, #448]`)
  so `(w2, w3)` is strictly nonzero even at `g = 0, k = 1` while holding all 45 bits of `k - 1` (bit 63 = bit 44 of `k - 1`);
  `reqh` extracts `c, m` via `ubfx` and packs `[1, H_lo, H_hi, w2, w3, reply_va]` (advancing `reply_va` by
  `6,144 = 24 * 256` bytes via `REQPUT_P4` `add #4096; add #2048`) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
  `REQ_64B` (`[0x8000..., 0xf4a0...)`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`) and `sendh` reads `(H_lo, H_hi, reply_va)` exclusively from `REQ_64B` to return
  all `192` 32-byte messages (`6,144` B) for the `MX = 24` `X_j` values.
- **48-byte `H_LATCH` `STP` + `EM_NL`/`EM_NL_B`/`EM_NL_LAST`/`EM_NL_LAST_B`/`EM_NL_LAST_FS`/`EM_NL_LAST_A0`/`EM_NL_LAST_B0` (`leaf.s`) and 32x-unrolled 6-insn zero-danger `ovf_scan` (`route.s`):**
  hot `CASP` emission takes `EMIT = 5` insns/leaf (`stp` into 48-B `H_LATCH` at `0x0c00...` + `bic/casp/cbnz` + `str \q, [\s, #16]`, leaving `[s, #24] == 0` deterministically across all `2^43` buckets!).
  Cold `CASP` hit writes `stp \q, \s, [x16, #16]` (storing the exact 32-B-aligned `HH_INLINE` bucket VA `\s` in word 3 of `R2_OVERFLOW`) and takes `+H_HIT_DELTA = 6` insns worst-case (`EM_NL`, `+7` saturated), `+5` insns on `EM_NL_B` (direct-target `hh\@` jumping to `re\k`/`rem\k` skipping the trailing `b`) and `EM_NL_LAST` (Leaf 6 omitting dead zero-reload), and `+4` insns on `EM_NL_LAST_B`, while `EM_NL_LAST_FS`, `EM_NL_LAST_A0`, and `EM_NL_LAST_B0` inline `FS_TAIL_EXIT`, `A0_TAIL_PREFIX`, and `BWD_LOOP_TAIL` directly into `.text.cold` (`hhlf\@`/`hhla0\@`/`hhlb0\@`), giving exact `2 x 4^288 + 2 x 4^144`-path miss+hit DAG-verified cross-group max `H_HIT_DELTA_CROSS = 305/54` (`2Y_loop: 4877/864`, `2Y_exit: 271/48`, `1Y_exit: 305/54`, plus explicit boundary-strip term `H_HIT_CROSS_BND = _WMAIN_CROSS * (19/54) * (3*D_WJ + D_LAB_SYM) * KB_C131 <= 2^110.2704` in Row 16, while retaining conservative `H_HIT_DELTA = 6` on same-group pairs and `W_DET_MAX`). End-of-group 32x-unrolled `ovf_scan` reads `(q, s)` directly in 1 `ldp x6, x8, [x24], #32` into a 6-insn `OVF_REC` (`OVF_SCAN_REC = 97/16 = 6.0625` insns/rec marginal, `OVF_SCAN_GRP = 192`): `ldp x12, x11, [x8, #16]; eor x12, x12, x6; cbhi x20, x12, ovf_ih_\idx; str x24, [x8, #24]; cbnz x11, ovf_chain_\idx`. Because every fresh inline bucket has `[x8, #24] == 0` deterministically, there is **zero danger zone** (`P_DANGER_P0 = P_DANGER_X8 = 0`, `OVF_FA_GUARD = 0`), `OVF_INL_HIT = 7` (via 1-insn `OVF_IHTRAMP` to cold `OVF_IH`), and initializing `nx_cur` to `NX_OVF_BASE - 8 = 0xfff3_ffff_ffff_fff8` with pre-indexed `stp x11, x24, [x13, #16]!; str x13, [x8, #24]` + `ldp x11, x19, [x11]` in `ovf_firsttag`/`ovf_middle` achieves exact `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6` across all `2^43` buckets via `NX_OVF = [0xfff4..., 0xfff8...)` (`L = 1: 6`, `L = 2: 12`), `OVF_VER = 0`, and `OVF_LS1 = 8` (`_SIBS = 0`, `_OVF_GROUPS = 1`, zero `HH_OVF`, universal `KB_169` domination).
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^248` (`K_MINE_FILT = 8`, `tst x12, #0xff00000000000000`, `XEMIT_SKIP = 7` insns/pt, `NBATCH_MINE = 8 * 17,500,000 * 256 = 35,840,000,000`) and emits 171 contiguous bits `A[247:77]` (`XEMIT_EMIT_EXTRA = 11`) into `R2_OVERFLOW` (`HH_INLINE` untouched), keeping `P_FS_BORROW = (4/3)*P_A_SMALL_HI <= 0.00520834`;
  `ovf_scan_p0` (`OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 7` via `NX_OVF_BASE - 8` pre-indexing, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`) chains directly in zeroed `HH_INLINE[~p[61:19]].p` (`HB_OVF = 43`); `pfilt` (`<= 49` insns), callback-safe `ptick`
  (`PF_CAND = 287`), and single-collector `psel_global` (`PSEL_POOL = PSEL_STATIC_CEILING = 19,792,870,244,352`) select `K_NEED_MINE = 12,288`
  globally chain-disjoint, distinct-`A` pairs (`MU_POOL_LO >= 17,791.296560`, `E_MINE <= 2^117.416960`, 256-bit outward-ceiled `POIS_LT_K <= 2^-256` and `P_TKT_TAIL <= 2^-256`, `P_FAIL_ALL_POOLS <= 2^-50.4411`, `P_MINE_CAPS <= 2^-55.4579`, `P_BAD_X <= 2^-160.1845`);
  `hh_ovf_clr` (`HH_OVF_CLR_FIX = 14`, `HH_OVF_CLR_REC = 6`) zeroes the touched `[x8, #24]` words and `yhome_reset` (`H_RESET_INIT = 20`) restores clean `HH_INLINE` and cursors (`0xfff8...`, `0xfff4...`) before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 96*CH`
  (`K = 6`, `MX = 24`, `FIX_SITES_Y = (SHX=72, FDX=8, FS=12, BLK=4)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.1357`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 48 inc, 0 fixups; 4x unroll + 12-FAM `K6_16`/`K6_4` + `G_FWD_CONST` dual-`A^6` `FWD24_ONE` `4*LKFOLD4`) | `1,340` | `1,340` (`FWD_INC = 2629/96`, `FWD_FIX = 26`, `fwd(0) = 22`) | `0` |
| Fused `bwd` (2 Ys = 48 inc, 288 leaves, 0 hits, 0 fixups; `MX = 24`, `PAIR7C` `inv(Q_h)` `FDX_U` + `ld64b` `K6_PREP_HI_LATCH`, `563`/`562`-base `EO_INC`/`EO_INC_FS`, `a0`/`b0` tail-inlined, 43-insn `SQ_TBL`, split `MUL_F128`, inline `NETK_P/M` + `EM_NL*`, `2 x 4^288 + 2 x 4^144`-path DAG proved) | `[34,217, 34,521]` | `BWD_INC_BASE = 17093/24` (incl. `EMIT_INC = 30`), expected `BWD_INC <= 712.2136` + `6*PJ_MEAN` (`PJ_BASE = 14/27`), `BWD_FIX = 32`, `KEY_INC = 0` | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_NL`/`EM_NL_B`/`EM_NL_LAST`/`EM_NL_LAST_B`/`EM_NL_LAST_FS`/`EM_NL_LAST_A0`/`EM_NL_LAST_B0` hot `CASP` emission (`str \q, [\s, #16]`) | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` `CASP`-hit overflow delta (`EM_NL` / `EM_NL_B` / `EM_NL_LAST` / `EM_NL_LAST_B` / `EM_NL_LAST_FS` / `EM_NL_LAST_A0` / `EM_NL_LAST_B0`, normal/sat) | `6,5,5,4` + cold tail (norm) / `+1` (sat) | `H_HIT_DELTA = 6` (worst-case & same-group), `H_HIT_DELTA_CROSS = 305/54` + `H_HIT_CROSS_BND`, `+1` sat in `W_DET_MAX` | `>= 0` |
| `ovf_scan` marginal (64 vs 128 recs, 32x 6-insn direct-`s` `OVF_REC`) | `97/16` (`6.0625`) | `OVF_SCAN_REC = 97/16` (`OVF_SCAN_GRP = 192`) | `0` |
| `ovf_chain` visit / FA guard / `p`-check / emit / `OVF_IH` (zero danger zone, `NX_OVF_BASE - 8` pre-indexed) | `6 / 0 / 0 / 8 / 7` | `OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6`, `OVF_FA_GUARD = 0`, `OVF_VER = 0`, `OVF_LS1 = 8`, `OVF_INL_HIT = 7` | `0` |
| Phase-0 `A(X)<2^248` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` (rec / visit / ver / emit) & `hh_ovf_clr` (per rec) | `7 / 7 / 3 / 7` & `6` | `OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`, `HH_OVF_CLR_REC = 6` (`HH_OVF_CLR_FIX = 14`) | `0` |
| `zero16384` pass (`Z4096`: 4,096 `DC ZVA`, 8 MiB) | `8,194` | `ZERO_PASS = 8,194` (`ZW = 1,048,576`) | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^22`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^23`) | `<= 19,792,870,244,352` (static) | `PSEL_POOL = PSEL_STATIC_CEILING = 19,792,870,244,352` | `0` |
| `secp_fe.s` (`fe_sqr_r` / `fe_sqr_f` / `fe_inv` / direct-`B` `WORDS` incl. inlined `yalloc_b` + inlined `fe_sqr_r`/`fe_mul_r` + `EXPAND_K6_INPLACE` / ordinary `yround` / mining `yround`) | `58` / `62` / `17,871` / `1,211` / `17,881 + 55,834*c` / `17,881 + 17,770*c` | `INV = 17,871`, `YR_WORDS_NEW = 1,211`, `YR_FIX = 17,881`, `YR_BLK = 55,834`, `YR_BLK_MINE = 17,770` | `0` |
| `ystage.s` direct-`B` lock-free `yalloc_b` (inlined `26`-insn body inside `WORDS`) + direct `B -> YVIEW` `yowner_round` (`37` prefix) + `yaccept_scalar` (`28`/`30` prefix) over 4-page `16-KiB` ERG-isolated `LDAXR` blocks | `64` / chain (0 per `Y` copy) | `card54_y = 64` / chain (`Y_TRANSPORT = 0`) | `0` |
| `pointer_init.s:xframe_init` (one-time per `G` node into `G34_SCRATCH_K6[+352..+367, +464..+495, +512..+2047]`, plus `G_FWD_CONST` boot init) | `314` | `XFRAME_INIT = 314`, `FWD_CONST_INIT = 4,096` | `>= 0` |
| `Z_0`/`Z_1` (`2x tbld_p1_dir + 128x 2-limb tbld_fe1`) & `Z2_0`/`Z2_1`/`ZZ2_W2` (`2x tbld_p1_dir + 2-limb tbld_o2_fe1_dir`, `E_Z_CARRY = 0`) | `<= 220 + (440381/16384)n` (`Z_0`/`Z_1`); `<= 232 + (65337/2048)n` (`Z2_0`/`Z2_1`/`ZZ2_W2`) | Exact deterministic bounds in `T_SPEC`, `E_Z_CARRY = 0` | `>= 0` |
| `8x tbld_p1_dir` (`K6_16`, `K = 16,384`) & `2x tbld_p1_dir` (`K6_4`, `K = 16,384`) | `<= 624 + (83987/1024) n`; `<= 156 + (335909/16384) n` | `624 + (83987/1024) n`; `156 + (335909/16384) n` | `>= 0` |
| `tbld_sq` unconditional forward-only 8x (`SQ_0`/`SQ_1`/`SQ_2`) & `tbld_beta448` 16x 448-bit torus (`BETA_0`/`BETA_1`/`BETA_2`) | `<= 24 + (81/4) n`; `15 + (73/8) n` | `24 + (81/4) n`; `15 + (73/8) n` | `>= 0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `381,008 + 262,144 = 624,296 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+424,280 B` |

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
| `Z_0` (24 x `X_j`, `FAM 2*j` in `0..46`) | per-pool (`2^10`) | `103` (`R = 39`, 1D) | 256 | 128 TiB | `2*tbld_p1_dir + 128x tbld_fe1`: `440381/16384` | `24 * 2^74` |
| `Z_1` (24 x `X_j`, `FAM 2*j+1` in `1..47`) | per-pool (`2^10`) | `103` (`R = 39`, 1D `~row`) | 256 | 128 TiB | `2*tbld_p1_dir + 128x tbld_fe1`: `440381/16384` | `24 * 2^74` |
| `Z2_0` (24 x `X_j`, `FAM 48+2*j` in `48..94`) | per-pool (`2^10`) | `102` (`R = 38`, 1D) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `65337/2048` | `24 * 2^74` |
| `Z2_1` (24 x `X_j`, `FAM 48+2*j+1` in `49..95`) | per-pool (`2^10`) | `102` (`R = 38`, 1D `~row`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `65337/2048` | `24 * 2^74` |
| `ZZ2_W2` (24 x `X_j`, `FAM 96+j` in `96..119`) | per-pool (`2^10`) | `102` (`50+52`, `R = 38`, 1D in `z^2[153:116]`) | 256 | 64 TiB | `2*tbld_p1_dir + tbld_o2_fe1_dir`: `65337/2048` | `24 * 2^74` |
| `K6_16` (`FAM 120..126`, 16-col joint `B_lo/A^2/A^3`) | per-pool (`2^10`) | `104x5, 103x2` (`R = 47`, `57/56b` latch) | 512 | 64 PiB | `8*tbld_p1_dir` (`K=16384`): `83987/1024` | `6 * 2^67` |
| `K6_4` (`FAM 127..131`, 4-col joint `A^4/A^5`) | per-pool (`2^10`) | `103x2, 102x3` (`R = 49`, `54/53b` latch) | 128 | 64 PiB | `2*tbld_p1_dir` (`K=16384`): `335909/16384` | `7 * 2^63` |

Total endpoints: `N_T_Z128 = 48 * 2^74`, `N_T_Z64 = 72 * 2^74`, `N_T_64P = 950,007,319,796,041,908,224`,
`N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`, `N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`,
`N_T = 2,267,741,259,331,645,896,392,704` (`<= 2^80.9076`). All 132 `FAM` ids plus global `SQ_0`/`SQ_1`/`SQ_2` and `BETA_0`/`BETA_1`/`BETA_2`
map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md` Section 1).

**Frame words.** One-time `pointer_init.s:xframe_init` (`314` dynamic insns once per `G` node, Row 7) writes `[H_OVF_CUR, #32]` at `G34_SCRATCH_K6 + 352..367`, writes `EM_NL_consts[2..5] = [0, 0, H_LATCH, HH_MASK]` at `G34_SCRATCH_K6 + 464..495`, and populates the 24 x 64-B per-`X_j` aperture lines at `G34_SCRATCH_K6 + 512 + 64*j` (`[SQ_T0_BASE, SQ_T2_BASE, Z_0(j), Z_1(j)|mask39, ZZ2_W2(j), Z2_0(j), Z2_1(j)|mask38, 0]`). Ordinary generators use only the top `1 GiB` of `EB` for `FWD_ACC` (while the sole controller `g = 2^58` retains the base `1.91 GiB` of its `128 GiB` `EB` for Phase-0 collector arrays). `secp_fe.s:WORDS` (`1,211` insns/`Y` incl. `t_words` wrapper) runs the inlined `yalloc_b` body (`26` insns) to obtain a lock-free `B_DATA` frame pointer via `B_LATCH`/`B_META_AP` `LDADD #1` (or `G_YDROP` on bit-63 saturation) and writes all 21 live `Y_VIEW` lines directly into `[x8]` including `dup A^6` and inline `EXPAND_K6_INPLACE`, verified end-to-end across all 33 `yround` frames in `bank_checks.py`.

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
`2^130.8746` `LD64B` (`2^128.8254` stopping-weighted). Remainder tables `FWD_REM = (0, 657, 1314, 1971)` (4x unroll) and
`BWD_FIX = 32`, `BWD_BASE_2Y = 34,186`, `BWD_REM = (0, 17094)` (2x unroll) match all executed 0- through 5-`Y`
forward runs to the exact instruction and bracket all executed 1- through 4-`Y` fused backward runs (`bank_checks.py` proving exact `2 x 4^288 + 2 x 4^144`-path DAG bounds). A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.0398` bit per unit of `k`.

**Exact deterministic 4-limb carry-only guarded and 2-limb Dirichlet-stride build and barrier.** `tbld_p1_dir_pp`/`tbld_p1_dir_pm`, 128x 2-limb 2D-Dirichlet `tbld_fe1`, 2-limb 3D-Dirichlet `tbld_o2_fe1_dir`, `tbld_sq`, and `tbld_beta448` build `Z_0/1`, `Z2_0/1`, `ZZ2_W2`, `K = 6`, `SQ`, and `BETA` deterministically with `E_Z_CARRY = 0` (`success.md` Section 7.6):
- For every 2D linear pair `(ds, dt)` in `Z_0/1`, `Z2_0/1`, `ZZ2_W2` (`K_Z = 4,096`) and `K6_16`/`K6_4` (`K_K6 = 16,384`), the sole controller finds once per pool-table-pair a Pigeonhole Dirichlet stride `s in [1, K^2]` and sign `sgn in {+1, -1}` with `0 <= ds_eff < p/K` and `|dt_eff| < p/K`. Partitioning `n = 2^R` rows into `<= 2` uniform-length coset calls (`39` fixed insns/call -> `78` fixed total) to `tbld_p1_dir_pp` or `tbld_p1_dir_pm`, each 64-row block (`B = 64`) checks exact 4-limb carry-only wrap guards (`G_s = 2^256 - 1 - 64*ds_eff`, `G_t = 2^256 - 1 - 64*dt_eff` for `pp` or `64*|dt_eff|` for `pm`, zero false positives for every `ds_eff, dt_eff in [0, p)`): fast blocks run `654` insns (`327/32 = 10.21875`/row), slow blocks guarantee `>= 1` true wrap (`<= +262`/wrap, `W_s + W_t <= 2*n/K + 2*s`), giving exact deterministic `<= 78 + (327/32 + 524/K + 832*K^2/n)*n` insns/pass (`192 B` stack): `10621/1024` (`R = 39`), `10647/1024` (`R = 38`), `83987/8192` (`R = 47`, `8x` = `624 + (83987/1024)*n`), and `335909/32768` (`R = 49`, `2x` = `156 + (335909/16384)*n`).
- For `Z_0`/`Z_1` slice 2 (`R = 39`), 2D Dirichlet Pigeonhole (`K_FE1 = 4,096`) finds stride `s in [1, K_FE1^2]` and sign `sgn` making both 128-bit torus steps `(da_eff, db_eff)` satisfy `|da_eff|, |db_eff| < 2^128/K_FE1`; 128x-unrolled 6-insn 2-limb `st64b` `tbld_fe1` advances 2-limb accumulators across `B = 128`-row blocks (`|drift| <= 127/4096 + 1/2^64 < 1/32` ULP per bank) at `389/64` fast-row insns (`32` fixed insns/call -> `64` total), giving exact deterministic `<= 64 + (389/64 + 1850*K_FE1^2/2^39)*n = 64 + (100509/16384)*n` insns/bank (`Z_0`/`Z_1` totals `<= 220 + (440381/16384)*n`).
- For `Z2_0`/`Z2_1`/`ZZ2_W2` slice 2 (`R = 38`, `O_2` + 128-bit `F_E1`), weighted 3D Dirichlet Pigeonhole (`K_O2 = 1,024`, `K_O2AB = 256`) finds stride `s in [1, K_O2*K_O2AB^2]` and sign `sgn` with `0 <= d_O2_eff < p/K_O2` and `|da_eff|, |db_eff| < 2^128/K_O2AB`; 10-insn 2-limb `tbld_o2_fe1_dir` (`B_ab = 16`, `B_o2 = 32`, exact 4-limb carry-only guard `G_o2 = 2^256 - 1 - 32*d_O2_eff` with zero false positives, `|drift| <= 15/256 + 15/2^64 < 1/16` ULP per bank) runs `341/32` fast-row insns (`38` fixed insns/call -> `76` total, non-final slow-block excess `295`), giving exact deterministic `<= 76 + (341/32 + 295/K_O2 + 670*K_O2*K_O2AB^2/2^38)*n = 76 + (22749/2048)*n` insns/bank (`Z2_0`/`Z2_1`/`ZZ2_W2` totals `<= 232 + (65337/2048)*n`, `E_Z_CARRY = 0`). Combined 5-bank `E_1` torus drift is `<= 2*(1/32) + 3*(1/16) + 5/2^26 = 1/4 + 5/2^26 = _FE1_DRIFT` (`_FE1_L_ERR = 11/4 + 5/2^26`), keeping `ERRH18` and `ERRL18` bit-for-bit identical (`lemmas.md` Section 4.1). Total coordinator Dirichlet search work is `DIRICHLET_SEARCH_BOUND = 3,588,806,008,897,536 <= 2^51.6725` insns inside `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0053`.
- For unified forward-only `tbld_sq` (`SQ_0`/`SQ_1`/`SQ_2`, `x3 = +64`, zero direction selector), every `SQ_ROW` statically contains 20 instructions plus 2 loop instructions per 8 rows and 24 prologue/epilogue instructions, yielding the unconditional static upper bound `<= 24 + (81/4)*n` insns for all inputs (`SQ_0 + SQ_1 + SQ_2 <= 2^119.3399`); for global `BETA_0`/`BETA_1`/`BETA_2`, 16x-unrolled 448-bit torus `tbld_beta448` runs exact `15 + (73/8)*n` insns (`<= 2^90.1899` total).
- `table_check.py` verifies `tbld`, multi-coset exact 4-limb carry-only guarded `tbld_p1_dir_pp`/`tbld_p1_dir_pm`, 128x 2-limb 2D-Dirichlet `tbld_fe1`, exact 4-limb guarded 2-limb 3D-Dirichlet `tbld_o2_fe1_dir` (including adversarial small-step `d in {0, 1}` near `p-1`/`2^190` and multi-wrap tests), unconditional forward-only `tbld_sq` (including `SQ_2` bank 0 `v0 = 0, d0 = 2^45*C0, step2 = 2^46*C0` and a 20-insn/row worst case), and 16x `tbld_beta448` inside bounded bank intervals on `T`'s 64-KiB `builder_stack` and asserts every builder constant against `certificate.py`. `bank_checks.py` runs an integrated strict-provenance 132-FAM builder-to-reader sparse-memory round-trip (`144/144` exact EC leaves, with `+128..+159` padding of `Z_0`/`Z_1` poisoned with `0xdeadbeefcafebabe`). Row 8 charges all builds (`<= 2^124.8040` total, `~0.1701%` of `E_run`, including `K6_16` `<= 2^122.9429` `~0.0468%`, `K6_4` `<= 2^119.1651` `~0.0034%`, `Z_0/1`/`Z2_0/1`/`ZZ2_W2` `<= 2^124.2519` `~0.1160%` with `E_Z_CARRY = 0`, global `SQ_0 + SQ_1 + SQ_2 <= 2^119.3399`, global `BETA_0 + BETA_1 + BETA_2 <= 2^90.1899`, `N_T * T_NODE <= 2^105.5531`, `T_SQ_BARRIER <= 2^77.5084`, `T_BUILD_BARRIER <= 2^92.8235`, and `XTBLD_PRIV = 0`).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(56/32))`, `Q1GD = 8,294,400,000,000`, `MX = 24`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 24 `RESOLVE_RESERVE = 2^21`, 24 `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 154,418,037,544,018,865,775,977,047` (all `log2` columns rounded outward/upward; `Share of E_run` rounded to nearest 0.0001%):

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0053`, incl. `DIRICHLET_SEARCH_BOUND <= 2^51.6725`) | `113.7581` | `~0.0001%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `~0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `112.4577` | `~0.0000%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 24`, `A(X)<2^248` filter `K_MINE_FILT = 8`, `NBATCH_MINE = 35,840,000,000`, `SQ_TBL` canonical `YR_BLK_MINE = 17,770`, `K_NEED_MINE = 12,288`, `TKT_CAP = 2^23`, per-chain `b_(g,b)`, 96-B `CNM`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = PSEL_STATIC_CEILING`, `OVF_P0_REC = 7`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 7`, `HH_OVF_CLR_REC = 6`) | `117.4170` | `~0.0010%` |
| 5 | Phase 1-3 coin scalars | `102.5003` | `~0.0000%` |
| 6 | Selected `X` setup (`MX = 24`) | `79.5850` | `~0.0000%` |
| 7 | One-time `xframe_init` (`314` insns), `G_FWD_CONST` boot init (`4,096` insns), & headers (`HEADER = 80`) | `70.1325` | `~0.0000%` |
| 8 | Table construction: slice-independent 12-FAM joint-packed `K6_16` (`8x tbld_p1_dir`, `XTBLD_PRIV = 0`) + `K6_4` (`2x tbld_p1_dir` 128-B), shared asymmetric 5-bank `Z_0/1`/`Z2_0/1`/`ZZ2_W2` (`E_Z_CARRY = 0`)/`SQ_0`/`SQ_1`/`SQ_2` (`tbld_sq`)/`BETA_0`/`BETA_1`/`BETA_2` (`tbld_beta448`), `N_T * T_NODE`, `T_SQ_BARRIER`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `124.8040` | `~0.1701%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `~0.0000%` |
| 10 | Single startup home zeroing: `HH_INLINE` (`256 TiB/H`, Zero-`HH_OVF`, `Z4096` `DC ZVA`) | `126.0004` | `~0.3898%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `~0.0000%` |
| 12 | Leaf generation + direct-`B` `yalloc_b` `LDADD #1` + direct `B -> YVIEW` archive + batch msg extra (`FWD_INC=2629/96`, fused `BWD_INC<=712.2136` incl. `EMIT_INC=30`, `KEY_INC=0`, `card54_y=64`/ch, `Y_TRANSPORT=0`, `SQ_TBL`+`ld64b` `BETA_TBL`+direct-`B` `WORDS` `YR_BLK=55,834`, `YR_FIX=17,881`, `INV=17,871`) | `133.9235` | `~94.6168%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(SHX=72, FDX=8, FS=12, BLK=4)`, `FIX_EXTRA["FS"]=7`) | `108.2793` | `~0.0000%` |
| 14 | Key canonicalization branch paths (`PJ_BASE = 14/27 + ...`, exact `2 x 4^288 + 2 x 4^144`-path DAG linear expectation) | `126.0878` | `~0.4142%` |
| 15 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3573` | `~3.9938%` |
| 16 | Direct-home 32x 6-insn direct-`s` Zero-`HH_OVF` `ovf_scan` + `hh_cold` overflows (`5059/432` cross-group via `EM_NL_B`/`EM_NL_LAST_B`/`EM_NL_LAST_FS`/`EM_NL_LAST_A0`/`EM_NL_LAST_B0` + `H_HIT_CROSS_BND <= 2^110.2704`, `193/16` same-group, `PAIRM_L2` w/ exact per-group `PHIN_OVF`) + `OVF_CHAIN_VISITS * 6` (`_SIBS = 0`, zero danger zone) + `WGG_FIX` | `126.0528` | `~0.4042%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`292*(C0+1)*L_CHAIN/(r-1)`) | `86.9970` | `~0.0000%` |
| 18 | `ovf_inl_hit` checks (`4*ELIST*7`, `OVF_VER = 0`, `_SIBS = 0`, universal `KB_169`) | `96.5635` | `~0.0000%` |
| 19 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1) = ELIST * 8`, universal `KB_169`) | `94.7561` | `~0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT` w/ linear overflow records + 4-quadrant First-Drop Symmetry `WLT_PAIR_COEF <= 2^-6.0268`, exact per-group `PHIN_OVF` `1*_WMAIN`, `_OVF_GROUPS = 1`, `OVF_CHAIN_VISIT = 6`, `OVF_VER = 0`, `OVF_LS1 = 8`, `D_WLT <= 2^-22.4902`, `KB_169`) | `120.1643` | `~0.0068%` |
| 21 | Candidate resolution (`RESOLVE`: 24 pool `X`s, 24 `2^21` reserves, universal `KB_169`) | `118.2428` | `~0.0018%` |
| 22 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 24*REQ_RESERVE`, direct `H <-> G`, 192-msg 6,144-B reply, universal `KB_169`) | `113.6505` | `~0.0001%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`, 18-ERG `generic.s`) | `114.4038` | `~0.0001%` |
| 24 | Global barriers (stopping-weighted `(NBAR_ALLOW + 5 - 9*G_GROUPS + 9*sum(PHIN)/2^256) * BARRIER`: `<= 9` `F_{g-1}`-gated barriers per entered group and `<= 13,014` unweighted startup/teardown barriers; `9*G_GROUPS*BARRIER` also in `W_DET_MAX`) | `117.5082` | `~0.0011%` |
| 25 | Phase control | `112.1257` | `~0.0000%` |
| 26 | Final discrete-log output | `20.0000` | `~0.0000%` |
| **Sum** | **`E_run`** | **`134.003273`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.644835`** | **`time_log2 <= 122.679050658023968`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for `F_fast` (`_EPS_FFAST = 1 + 7/2^19`), `MUL_F128` (`MUL_RH_MAX < 8`, `MUL_RL_MAX < 8 + 2^-16`), `F_E1` (5 banks of 2-limb Dirichlet torus recurrences, `_FE1_DRIFT = 1/4 + 5/2^26`, `_FE1_L_ERR = 11/4 + 5/2^26`), `_table18()`, `324`-pair `(s_1, i_1, s_2, i_2)` averaged `D_LAB_SYM`, 4-strip `KB_C131`, and exact L2 + Stepanov-Schmidt `PAIRM_L2` directly on the executed Even/Odd 6D pipeline (169-bit `(26, 19, 20, 20)` bucket-resolved labels `p43`, dropping `p[63:62]` on ordinary Phases 1-4; Phase 0 uses 171-bit):
- `ERRH = [[-60, 35], [-26, 39], [-34, 43]]` (`WH = 96`, `ELO = -60`, `EHI = 39`; per-`(s, i)` `ERRH18`),
- `ERRL = [[-59, 37], [-27, 42], [-34, 46]]` (`WL = 97`; per-`(s, i)` `ERRL18`),
- `NWIN = 1,200`, `D_WJ <= 2^-52.7711`, `D_LAB_SYM <= 2^-11.8270` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(s) <= 2^-12.0855 <= D_LAB_SYM`, `success.md` Section 7.7), `KB_C131 / KB_BUCKET <= 0.375601` (`c19c_c131`, coarse 131-bit same-`u` `c9_kb_131: <= 48 * KB_BUCKET < 96 * KB_BUCKET`, 3-shift `c_sib7_coarse`), and exact L2 + Schmidt `PAIRM_L2 < 1.013946 * 2^-131` (`F4_L2 = 1037/1024`, `_L2_TERM23 < 2^-149.3`, `c19c_l2`),
- Lemma V (`success.md` Section 7.4): all unchecked drop sites (`10` in `WLT`: `PAIR7C`/`PAIR7C_I` `inv(Q_h)` `FDX_U` `(36, 2^66, 2)`, `R_PAIR` `madd` `(24, 9, 1)`, `SPLIT3_BODY` `FDX_U` `(12, 2^66, 2)`, all five unchecked `EO_INC` `madd` folds `E_0, E_2, O_0, O_1` with `w = 5` and `O_2` with `w = 3`, `k_madd = 5`, plus `SQ_TBL` `W_SQ = (30, 113, 113)` 3 `madd` lines `SQ_MADD_BAD < 2^-27.83` and final `adc x17` wrap `SQ_ADC_BAD < 2^-59.41`), `384` distinct modes and 8-regime pole degrees `(9, 21, 60, 72, 69, 69, 120, 120)`, with even `X_{2q}` (`12/24` incidences) running `C1BSPLIT` fold 1 only (`kappa in {0, -2^128}`, `2` modes) vs odd `X_{2q+1}` (`kappa in {0, -2^128, -2^129}`, `3` modes), giving **`D_WLT <= 2^-22.4902`**, average **`D_M = 259,200`**, and worst-case **`D_M_MAX = 311,040`**,
- Cap and defect tails at `Q1GD = 8,294,400,000,000` (`MX = 24`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `M_G = 64`, `N_POOLS = 2^10`, `K_S = 42`, `G = 45,000`, `G_EXP = 56`, `CAP_H = 2^46 - 1`, `CAND_CAP = 2^36`, `REQ_BASE = 8 EiB`, `REQ_CAP = 256 * 933 * 2^39`):
  `d_f <= 2^-50.1357`, `d_p2 <= 2^-22.8173`, `d_cl <= 2^-29.6328`, `d_rq <= 2^-22.0877`,
  `d_rl = 0`, `glob <= 2^-23.4553`, giving `lo_run >= 0.999988498621` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md`, `selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all 69 LLVM 23.1.3 audit units (`encoding-audit.json`), `bank_checks.py` (`SQ_TBL` canonical `fe_sqr_r/f`, `fe_inv`, ordinary/mining `yround` + 33 direct-`B` `Y_VIEW` frames + `yalloc_b` `LDADD`/`G_YDROP` clamp, exhaustive `2 x 4^288 + 2 x 4^144`-path miss+hit DAG proof), `xframe_init`/4x `fwd`/2x fused `bwd` (`288/288` exact EC leaves, 10 dead `Y_VIEW` lines poisoned), 43-insn `SQ_TBL` carry drops, strict-provenance 132-FAM + `SQ_0..2` builder-to-reader round-trip (`144/144` exact EC leaves) + `tbld_beta448`, 32x 6-insn direct-`s` Zero-`HH_OVF` `ovf_scan` (`OVF_CHAIN_VISIT = 6`, zero-danger & saturation clamp), Phase-0 `A < 2^248` `xemit_ovf -> ovf_scan_p0 -> hh_ovf_clr -> yhome_reset`, direct `reqh`/`dlvq`/`sendh`, 18-ERG `generic.s` concurrent-PE isolation + `SWP` `INBOX_LOCK`, `yworker_once`, `pfilt`/`psel_global`/`ptick`, 4x `fwd` (`n = 0..5`), 2x `bwd` (`n = 1..4`), 7 adversarial tests, `Z4096` `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`, `ybank_sweep`, 5,000 bit-extraction vectors, `table_check.py`, `archive_check.py` (interleaved receiver-sleeps-first ARMv8 `LDAXR`/`WFE` monitor-clear + concurrent-PE ERG-isolation + `yalloc_b` `LDADD #1`/`G_YDROP` clamp + `yowner_round`/`yaccept_scalar`), `math_checks.py`, `numeric_check.py`, and 51 negative controls.

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(56/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^41`);
the maximum group has `322,557,312` chains, fitting 5 of 64 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`381,008` LLVM-assembled bytes + `262,144` analytic bytes
= `624,296 B <= 1,048,576 B`). The exact cold protocol allowance equals
`COLD_EXPLICIT_BOUND = 10,422,640,151,575,532,939,719,884,905,119,744 <= 2^113.0053`.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies with
`-triple=aarch64-none-elf -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 68,720 insns; `secp_fe.s`: 3,096 insns; `pointer_init.s`: 38 insns;
`ystage.s + ytransport.s`: 954 insns including direct-`B` `yalloc_b` + `yowner_round` + `yaccept_scalar` over 4-page ERG-isolated `LDAXR` blocks (zero `B_DATA` pre-zeroing helper); `generic.s + route.s`: 14,715 insns including 18-ERG `generic.s`, 32x 6-insn direct-`s` Zero-`HH_OVF` `ovf_scan`, exact 4-limb carry-only guarded `tbld_p1_dir`, 128x 2-limb `tbld_fe1`, exact 4-limb guarded 2-limb `tbld_o2_fe1_dir`, and `tbld_beta448`; template subtotal `87,523` insns = `350,092 B`) plus all 64 generic role/PE bindings (201 insns = 804 B each; 15 additional generic role/PE bindings = `12,060 B` beyond the base template): 69/69
exit 0, source-hash and executable-byte-count match `381,008 B` per endpoint, zero unassembled deltas. The default Python experiment
verifies all 7 input kernel SHA-256 digests, all 5 expanded template SHA-256 digests, and all 64
materialized generic role/PE binding SHA-256 digests and counts against `encoding-audit.json` without
invoking LLVM inside the credential-free container.
