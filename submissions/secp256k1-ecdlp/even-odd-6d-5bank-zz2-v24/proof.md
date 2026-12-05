# Even/Odd 6D 5-Bank Joint `ZZ2_W2` (`W_Z = (103, 102, 51)`, `134`-`FAM` Map, `x3`/`x27` Register Retention, Fused `bwd+EM_NL`, `HB_OVF = 42`, `MX = 24`) on secp256k1 (122.716438470214400)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and ideal fresh
algorithm coins (every `RNDR` read succeeds with an independent uniform 64-bit value), **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO route latches, 2,048-byte
`DC ZVA` granule on `H`, and `WFE` event-wake semantics without unrelated spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.716438470214400` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 19174443510971/156250000000`
(`122.716438470214400`). Every claim here rests exclusively on the self-contained proofs, kernels,
and exact-rational certificate in the files of this package.

The concrete scalar AArch64 construction combines the **Even/Odd 6D coordinate ring with a 5-bank joint `ZZ2_W2` decomposition (`W_Z = (103, 102, 51)`, `134`-`FAM` decode map at `N_POOLS = 2^13`, `K_S = 35`), fused `bwd+EM_NL` emission (`x3`/`x27` `-Y` register retention, `[x29,#0..63]` scratch-line reuse, `RA`+`st64b` `SPLIT3_BODY`, 4x merged `PAIR7C`/`PAIR7C_I`, `FS`-tail-inlined `NETK_P_FS`/`NETK_M_FS`, eliminating the separate `keys` pass and per-leaf `EB` writes), packed 48-B-stride `F_fast` with split partial-product `MUL_F128`, 43-insn pre-loaded `SQ_TBL`, `k_madd = 5` unchecked `EO_INC` folds, and `HB_OVF = 42` (`32 TiB/H` `HH_OVF`) on `MX = 24` selected `X` points per pool** (`H = 4` sextic products `Q_0..Q_3`, `12` monic quartic cofactors `R_0..R_11`, `2,048-B` `Y_VIEW`, `BANK_SLOT_BITS = 26` — eliminating `BT0`/`BT1`/`BT2`, `P1`, `E`/`G`/`F`/`JK`, `F_W0_PRIV`, `EIS`, `KSEL`, and `keys`), **4x `fwd` (`FWD_INC = 2821/96`)**, **2x fused `bwd` (`BWD_BASE_2Y = 34,473`, `BWD_INC_BASE = 11491/16 = 718.1875` incl. `EMIT_INC = 30`, expected `BWD_INC <= 718.2084`, correlation-free `2 x 4^144`-path DAG `PJ_BASE = 14/27`, i.e., `6 * 14/27 = 28/9` insns/inc)**, **32x `ovf_scan` (`OVF_SCAN_REC = 129/16`)**, **`Z4096` `zero16384`**, and **`CAP_H = 2^46`**, all implemented in the shipped kernels and priced in exact rationals in `certificate.py`:
- **Even/Odd 6D coordinate ring, 5-bank joint `ZZ2_W2` (`W_Z = (103, 102, 51)`), `x3`/`x27` retention, fused `EO_INC`/`EO_INC_FS` + `NETK_P`/`NETK_M`, packed `F_fast` + split `MUL_F128`, 43-insn pre-loaded `SQ_TBL`, and `k_madd = 5` (`leaf.s:EO_INC`/`EO_INC_FS`, `secp_fe.s:WORDS`, `route.s:tbld_p1`/`tbld_fe1`/`tbld_o2_fe1`):**
  for every incidence `(X_j, Y)` (`X_j = (a, y_X)`, `A = y_X^2 = a^3 + 7`; `Y = (b, y_Y)`, `B = y_Y^2 = b^3 + 7`) with inverse denominator `z = 1 / (B - A)` and `omega = beta^m` (`m in {0, 1, 2}`), the six orbit-sum coordinates satisfy
  `x(omega*X_j +- Y) = [b*E_0 + omega*E_1 + omega^2*b^2*E_2] -+ [(b*y_Y)*O_0 + omega*y_Y*O_1 + omega^2*(b^2*y_Y)*O_2] (mod p)`,
  where `E_0 = (3*a^3 + 2*A)*z + (6*a^3*A)*z^2`, `E_1 = a + (3*a^4 + 4*a*A)*z + (6*a^4*A)*z^2`, `E_2 = (3*a^2)*z + (6*a^2*A)*z^2`, `O_0 = (2*y_X)*z + (6*a^3*y_X)*z^2`, `O_1 = (4*a*y_X)*z + (6*a^4*y_X)*z^2`, and `O_2 = (6*a^2*y_X)*z^2` (`z^2`-only; `experiment.py:_make_coeffs`). Packing all `512` bits of `(z, z^2)` into **5** direct 1D linear banks per `(pool, X_j)` (`W_Z = (103, 102, 51)`): `Z_0(j)` (`FAM 2*j`, `103`b = `64`b latch `z[63:0]` + `39`b row `z[102:64]`, `128 TiB`), `Z_1(j)` (`FAM 2*j+1`, `102`b = `64`b latch `z[255:192]` + `38`b `~row` `~z[191:154]`, `64 TiB`), `Z2_0(j)` (`FAM 48+2*j`, `103`b, `128 TiB`), `Z2_1(j)` (`FAM 48+2*j+1`, `102`b, `64 TiB`), and joint middle bank `ZZ2_W2(j)` (`FAM 96+j`, `102`b = `64`b latch `(z2[115:103] << 51) | z[153:103]` + `38`b linear row `z2[153:116]`, `64 TiB`, built by the exact same 1D `2x tbld_p1 + tbld_o2_fe1` kernels with constant `z`-window offset and step `cZ2 * 2^116`) whose 256-B rows store `(E_0, E_2)` at `+0..+63`, `(O_0, O_1)` at `+64..+127`, `O_2` at `+128..+159` on `Z2`/`ZZ2_W2` (unused padding on `Z`), and 128-bit torus `round_fe1(-BETA2*e1), round_fe1(-e1)` at `+160..+191` (`E1_0 = a` in `Z2_0`). Each `566`-hot-base-instruction (`565` on the `8/24` `EO_INC_FS` incidences) fused incidence pre-loads `[SQ_T0_BASE, SQ_T2_BASE, Z_0(j), Z_1(j)|mask, ZZ2_W2(j), Z2_0(j), Z2_1(j)|mask, 0]` into `x20..x27` before `43`-insn `W_SQ = (30, 113, 113)` `SQ_TBL` (preserving `x22..x26` and `x29`), executes the 11-insn 5-bank latch/addressing block (`st64b x8,[x22]` tri-latching `Z_0, Z_1, ZZ2_W2` + `st64b x16,[x25]` bi-latching `Z2_0, Z2_1`), folds all five 4-limb coordinates with 1-insn unchecked `madd` (`k_madd = 5`, WLT carry width `w = 5` with `top <= 4` on `E_0,E_2,O_0,O_1` and `w = 3` with `top <= 2` on `O_2`, `9` `WLT` sites + `SQ_MADD_BAD` + `SQ_ADC_BAD`, `384`-mode Lemma V with pole degrees `(9, 21, 60, 72)`, `D_M = 93,312`, `D_WLT <= 2^-22.7497`), multiplies against 10 6-limb `F_fast` constants packed at 48-B stride (constant-start offsets `128, 176, ..., 576`, read by `8` aligned `ld64b` loads) via split 22-insn `MUL_F128` (`< 8` ULPs), reuses `[x29, #0..63]` for Pass 1–2 temps, retains `-Y` `(E_E - E_O)` across `EO_INC_BODY` and `NETK_P` in freed `(x3, x27)` (replacing `x3`-relative accesses with `[x29,#456]`/`[x29,#464]` and passing unused `(x1, x2)` as `t2, t3` in `NETK_P`, deleting `stp/ldp [x29,#64]`), and emits all 6 leaves directly via inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS`) + `EM_NL` (`H_HIT_DELTA = 5`).
- **`MX = 24`, `N_POOLS = 2^13` (`K_S = 35`, `R_POOL = 8`), `H = 4` sextics, `2,048-B` `Y_VIEW`, `BANK_SLOT_BITS = 26`, `134`-`FAM` decode map + exact `tbld` accounting:**
  each pool uses `MX = 24` selected `X` points (`H = 4` hexads, `12` quartic cofactors `R_0..R_11`, `K_NEED_MINE = 12*N_POOLS = 98,304` pairs, `Q1GD = 256*31,000,000,000 = 7.936T`, `Q2 = 50,307,840`, `BANK_SLOT_BITS = 26`, max group `308,619,651` fitting `5` of `1,024` archive banks at `2^26` slots x `2^37 B/chain`). The `134`-`FAM` decode map places `120` 5-bank `Z`/`Z2`/`ZZ2_W2` apertures at uniform `128-TiB` stride (`[0x0900_0000_0000_0000, 0x093c_0000_0000_0000)` = `15 PiB`: `48` x `128-TiB` `Z_0`/`Z2_0` at `R = 39` + `72` x `64-TiB` `Z_1`/`Z2_1`/`ZZ2_W2` at `R = 38`, built by `2x tbld_p1 + tbld_fe1` at `63 + (10095/256)*n` for `Z_0`/`Z_1` and `2x tbld_p1 + tbld_o2_fe1` at `<= 77 + (12399/256)*n` for `Z2_0`/`Z2_1`/`ZZ2_W2` + `E_Z_CARRY <= 2^107.3084`) and `14` x `64-PiB` compact `K = 6` `FWD` (`FAM 120..121`, `WF = (43, 89, 89)`, `FWD_W0_PRIV` `4 PiB` at `544 PiB`), `A2`/`A3` (`FAM 122..127`, `512-B` 16-col rows at `R = 47`, `tbld(v=16) = 180 + 320*n`), and `A4`/`A5` (`FAM 128..133`, `128-B` 4-col rows at `R = 49`, `tbld(v=4) = 48 + 80*n`) behind `1,088-B` `T_LATCH` (`0x0c00...0040..0480`), plus global `SQ_0`/`SQ_1`/`SQ_2` (`32/32/64 PiB`, `tbld_sq <= 36 + (57/4)*n`), giving `N_T = 2^83.9069 < 2^88`, total `T` memory `2^130.3945 B`, `T_BUILD_ALL = 2^127.8733` (`1.3914%` of `E_run`), and `T_LOADS_INC = 127/6 = 21.1667`.
- **`FWD24_ONE` 4x `fwd` and 2x fused `bwd` with 4x merged `PAIR7C`, `RA`+`st64b` `SPLIT3_BODY`, `FS`-tail-inlined `EO_INC_FS`, and `2 x 4^144`-path DAG proof:**
  `FWD24_ONE` evaluates `Q_0..Q_3` via `4 * LKFOLD4` in `705` hot insns/`Y` (`FWD_INC = 2821/96 = 29.3854`, `FWD_FIX = 19`, `fwd(0) = 15`). `2x`-unrolled fused `bwd` (`E24A` + `E24B`) runs all four `PAIR7C`/`PAIR7C_I` steps back-to-back at the top of each `Y` (storing `inv(Q_3..Q_0)` at `[x29,#64]`, `[x29,#128]`, `[x29,#384]`, and `[x29,#-64]` inside `G34_CTRL_MMIO`, saving 6 insns/`Y`), pairs `R_PAIR` (unchecked `madd`) with `RA`+`st64b x16,[x1]` `SPLIT3_BODY`/`SPLIT3_BODY_M64` (`-2` insns/hexad, `FDX_U` + `LD64B`), and drives direct-offset `C1BSPLIT_BDAY`/`C1BSPLIT_BDAY_POSTFS` and `24 x` fused `EO_INC`/`EO_INC_FS` (`P_FS_BORROW = (4/3)*P_A_SMALL_HI`, `FIX_EXTRA["FS"] = 7`, 16 statically verified cold `fs_bor_*` blocks). Exhaustive bottom-up DAG induction across all `4^144` leaf-state paths of BOTH `E24A` (`17,235` base insns) and `E24B` (`17,237` base insns) in `bank_checks.py` proves `BWD_BASE_2Y = 1 + 17235 + 17237 = 34,473` (`BWD_INC_BASE = 11491/16 = 718.1875` incl. `EMIT_INC = 30`, expected `BWD_INC = BWD_INC_BASE + (4/3)*P_A_SMALL_HI <= 718.2084`, `BWD_FIX = 32`, `BWD_REM = (0, 17237)`, `FIX_SITES_Y = (SHX=72, FDX=12, FS=12, BLK=4)`, `D_PAIR_INVERSE_CHAIN = 292*(C0 + 1)*L_CHAIN/(r - 1)`) and exact per-leaf `JPATH` deltas (`104` leaves with `(0,1,1,1)` mean `2/3`, `16` with `(0,1,0,0)` mean `1/3`, `24` with `(0,0,0,0)` mean `0`) with zero cross-leaf interaction, giving `PJ_BASE = 14/27` (`6 * 14/27 = 28/9 <= 3.1112` insns/inc, total nominal `bwd + JPATH = 103867/144 + (4/3)*P_A_SMALL_HI` insns/inc).
- **Exact 18-slot error bounds (`324`-pair `D_LAB_SYM`), 4-strip L2/Schmidt `HH_INLINE` (`HB = 43`) + `HB_OVF = 42` (`32 TiB/H` `HH_OVF`), direct `G -> H` `CASP`, `32x` `ovf_scan`, `Z4096` `zero16384`, and `CAP_H = 2^46`:**
  exact first-principles interval analysis of `F_fast` + `MUL_F128` (`< 8` ULPs) + 5-bank `F_E1` (`_FE1_L_ERR = 5/2 + 5/2^90`) gives `ERRH18`/`ERRL18` with `WH = 96`, `WL = 96`, `ELO = -60`, `EHI = 39`, `NWIN = 1,200`, `D_WJ <= 2^-52.7711`, `324`-pair `D_LAB_SYM <= 2^-11.8361` (`D_LAB_HW_ERR < 2^-97.35`), `KB_C131 / KB_BUCKET <= 0.375601`, and `PAIRM_L2 < 1.013938 * 2^-131` (`F4_L2 = 1037/1024`, `_L2_TERM23 < 2^-149.3`, `HH_INLINE` `HB = 43` `256 TiB/H`, `HH_OVF` `HB_OVF = 42` `32 TiB/H` indexed by `~p[61:20]` with `_OVF_GROUPS = 2` and `_SIBS = 1`, `OVF_IH = 10`). Lock-free `G -> H` `CASP` (`EMIT = 5`, `H_HIT_DELTA = 5` at `CAP_H = 2^46` + `NX_OVF` `1 PiB`, `d_p2 <= 2^-23.1240`), 32x `ovf_scan` (`OVF_SCAN_REC = 129/16`), `Z4096` `zero16384` (`ZERO_PASS = 8,194`), `CAND_CAP = 2^36` with `K_CORR = 192`/`K_DEF = 2^28` `PHIN_OVF` (`_OVF_R_EXTRA <= 2^-13.2128`), and single-pool Phase-0 `A(X) < 2^250` mining (`NBATCH_MINE = 4*43,500,000*256`, `K_NEED_MINE = 98,304`, `TKT_CAP = 2^23`, `PSEL_POOL = 2^50`, `E_MINE <= 2^117.9483`) complete the pipeline.

All work across every processor is charged: cold initialization, Phase-0 `X`-pair mining, table construction across all `N_T` shared banks (global `SQ_0`, `SQ_1`, `SQ_2`, and per-pool 5-bank `Z`/`Z2`/`ZZ2_W2 (103, 102, 51)` and `FWD`/`A2`/`A3`/`A4`/`A5`) and private `FWD_W0_PRIV`, explicit `N_T`-wide table-build completion barrier, coins, arithmetic, direct `CASP` emissions, group-end `ovf_scan`, candidate verification, explicit scalar memory-fabric services (`MSG = 256`, `GEN_MUL = 912,688`), serialized generic wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^118.2952` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,406,818,017,932,391,314,790,595,104,736,434,309,525,152` bytes (`<= 2^140.013416 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132712465913818842718448913943837084189`,
  `p_gate = K_GATE / 2^128 <= 0.390006884913474`.
- Opened-run success lower bound: `lo_run >= 0.999982346687`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.040652` instructions (`<= 2^124.074867`
  units, `<= 32.4436` insns per full-horizon leaf at `Q1GD = 7,936,000,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.682223` instructions
  (`<= 2^122.716438470214400` units).

## 1. Lineage and Credits

This submission builds directly on **`02e8c0ca`** (`soispoke`, `122.738364231253645`, `[x29,#0..63]` scratch reuse, `RA`+`st64b` `SPLIT3_BODY`, 4x merged `PAIR7C`, `FS`-tail-inlined `NETK_P_FS`/`NETK_M_FS`, `HB_OVF = 42` `32-TiB` `HH_OVF`), **`17d5fb5a`** (`soispoke`, `122.741794043917533`, fused `bwd+EM_NL` emission, packed 48-B `F_fast` + split `MUL_F128`, 43-insn pre-loaded `SQ_TBL`, `k_madd = 5` unchecked `O_1`), **`336d24bb`** (`soispoke`, `122.764549669000291`, Even/Odd 6D coordinate ring, direct 3-window `Z`/`Z2` tables, 22-insn `MUL_F128`, `MX = 24` with `2,048-B` `Y_VIEW`), **`9ca6d6c4`** (`soispoke`, `122.819443364730025`, direct `ST64B` tri-latching), **`891917a4`** (`soispoke`, `122.830143488227591`, `W_SQ = (30, 113, 113)`, exhaustive DAG proof, 32x `ovf_scan`, `Z4096 zero16384`, `CAP_H = 2^46`), **`f5a8d9e9`** (`soispoke`, `122.835737440402634`), **`4e9b681e`**, **`3c95b24e`**, **`895a2a99`**, **`66d877c4`** (`K = 6` sextic/quartic polynomial batch inversion), **`b339c3de`**, **`f539a346`**, **`17d21b9b`**, **`e748b237`** (single-pool global Phase-0 mining, deterministic branch-on-carry builders), **`cc40df81`**, **`1cb4e426`**, **`e52fb5f3`** (4-strip L2/Schmidt `HH_INLINE`), **`8f3df51a`** (`SQ_TBL`), **`4ba1c1a0`** (direct lock-free `G -> H` `CASP` + `ovf_scan`), and **`9eedf288`**, which built on **`d3525e89`**, **`33d00789`**, **`a8c8101e`**, **`8cc64cb7`**, **`8fff60c5`**, **`838b03f3`**, **`283cdacf`**, and **`4e2d5241`**. Public status and earlier scores do not serve as mathematical premises.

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
   (`CBHS`/`CBHI`/`CBEQ`), `DSB SY`, and `WFE`/event wake semantics without spurious unrelated wakeups.
3. **Explicit 90-bit scalar memory fabric with AXI5 remote atomics (`fabric.md`):** 22 full 16-ary
   levels plus a 4-port root (`ID_WIDTH <= 94`) of PULP `axi_mux`/`axi_demux` (`AtopSupport = 1`,
   `MaxTrans = 1`, `MaxWTrans = 1`) fronted by a blocking single-outstanding CPU-to-decode bridge,
   carrying 90-bit tags `(role[1:0], index[87:0])` (`G = 0`, `H = 2`, `B = 3`), supporting AXI5
   `AtomicCompare` (128-bit `CASP` into `HH_INLINE`) and `AtomicLoad`/`AtomicStore` (64-bit
   `LDADD #32` / `STADD #-32` into `H_OVF_CUR`), with Normal Non-Cacheable PoC serialization at `H`
   plus `DSB SY` and the global group-end `BARRIER` (`fabric.md` Section 2.1). Generic messages use
   a pure-AArch64 `SWP` `INBOX_LOCK` (`generic.s`) and serialized `GO`/`DONE` wave tokens.
4. **Heuristic / randomness premises:** uniform secp256k1 challenge `Q = [x]P` and ideal independent fresh
   `RNDR` coins (under this analytical machine model, every `RNDR` read succeeds with an independent uniform
   64-bit value, so the `2^-254` `P_COIN_FAIL` bound in `success.md` covers 2-try `[0, r)`/`[1, r)` range
   rejection); finite experiments in `experiment.py` check assembly, LLVM digests, three-window
   and `MUL_F128` arithmetic, exact EC labels, direct-home `CASP`/`ovf_scan`, all 6 adversarial boundary tests
   (including sequential `G1 -> G2` `CASP` winner/loser + `ovf_scan` resolution, `H_OVF_CUR`
   bounce-back, and `k = 1` vs `k = 2^37 + 1` bit-0 tag round-trips), interleaved 2-sender `generic.s`
   `INBOX_LOCK` mutual exclusion, table builds, and map disjointness, never production runtime or RTL.
5. **Shared read-only table banks (`Z_APERTURE`, `T_FWD_APERTURE`, `K6_AP_A/B/C`, `SQ_T0`, `SQ_T1`, `SQ_T2`) and 134 per-`FAM` / `SQ` route latches (`fabric.md` Section 2.3):**
   `Z_APERTURE` (`[0x0900_0000_0000_0000, 0x093c_0000_0000_0000)`, `120 * 128 TiB = 15 PiB`, `FAM 0..119`, combining 48 128-TiB `Z_0`/`Z2_0` sub-apertures and 72 64-TiB `Z_1`/`Z2_1`/`ZZ2_W2` sub-apertures at uniform `128-TiB` slot stride), `T_FWD_APERTURE` (`[0xf800..., 0xfa00...)`, `FAM 120..121` 64-PiB), and the twelve 64-PiB `K = 6` apertures `K6_AP_A` (`[0x0100..., 0x0800...)`, `FAM 122..127, 131`), `K6_AP_B` (`[0x0a00..., 0x0c00...)`, `FAM 132..133`), and `K6_AP_C` (`[0x0d00..., 0x1000...)`, `FAM 128..130`)
   hold 134 private 64-bit route latches `latch[0..133]` (`1,072 B/G` inside `1,088-B` `T_LATCH` `[0x0c00...0040, 0x0c00...0480)`, with `ST64B` multi-latch updates at `Z_0(j)` base for `(2*j, 2*j+1, 96+j)` from words `(0, 3, 4)`, at `Z2_0(j)` base for `(48+2*j, 48+2*j+1)` from words `(0, 3)`, and at `T_LATCH + 8*fam` for `fam in {120, 128}`);
   `[0x7400..., 0x7480...)` (`SQ_T0`), `[0x7600..., 0x7680...)` (`SQ_T1`), and `[0x7800..., 0x7900...)` (`SQ_T2`) hold dedicated latches
   `latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`, updated atomically by `st64b x12,[x20]` at `SQ_T0_BASE`, all in `FABRIC_BYTES`).
   There are `N_T = 18,133,942,729,027,250,924,027,904` (`2^83.9069`) passive table banks (`N_T_Z128 = 48 * 2^77` 128-TiB `Z_0`/`Z2_0`, `N_T_Z64 = 72 * 2^77` 64-TiB `Z_1`/`Z2_1`/`ZZ2_W2`, `N_T_64P = 94,575,592,174,780,416` 64-PiB `FWD`/`A2`/`A3`/`A4`/`A5`, `N_T_SQ0 = 2^64` 32-PiB `SQ_0`, `N_T_SQ1 = 2^64` 32-PiB `SQ_1`, and `N_T_SQ2 = 2^64` 64-PiB `SQ_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`tbld_p1`/`tbld_fe1`/`tbld_o2_fe1`/`tbld_sq`/`tbld(v=16,4)`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and `T_BUILD_BARRIER`. Reads are priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; 15 non-RAM decode aliases `POOLREG`,
`YVIEW`, `K6_AP_A`, `Z_APERTURE`, `K6_AP_B`, `H_LATCH` (48 B), `T_LATCH` (1,088 B), `K6_AP_C`, `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_FWD_APERTURE`, `SQ_T0_APERTURE`, `SQ_T1_APERTURE`, and `SQ_T2_APERTURE` are checked
pairwise disjoint and disjoint from all 10 backed regions on `G` by `c_service_decode`, 25/25 intervals on `G`). Each role
also carries a conservative `PROGRAM_BYTES + 2 MiB` reserve beyond its interval sum. There is no
relay role `R` (`N_REL = 0`).

**B**: 9,223,372,039,055,736,832 charged bytes per endpoint (`2^63.0000 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x8000000000000000` | 9,223,372,036,854,775,808 |
| `B_META` | `0x8000000000000000` | `0x8000000080000000` | 2,147,483,648 |
| `B_INBOX` | `0x8000000100000000` | `0x8000000101000000` | 16,777,216 |
| `B_CTRL` | `0x8000000200000000` | `0x8000000201000000` | 16,777,216 |
| `B_CODE_GENERIC` | `0x8000000400000000` | `0x8000000401000000` | 16,777,216 |

**G**: 1,077,132,714,825,969,312 charged bytes per endpoint (`2^59.9019 B`; `FWD_W0_PRIV = 4 PiB`, `F_W0_PRIV` deleted).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `YR` | `0x200000000000` | `0x210000000000` | 1,099,511,627,776 |
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `YQ_YVIEW` | `0x27ffffffffc0` | `0x282080000000` | 139,586,437,184 |
| `EB` | `0x2a0000000000` | `0x2a2000000000` | 137,438,953,472 |
| `CN` | `0x540000000000` | `0x221ef9d800000` | 507,904,000,000,000 |
| `CNM` | `0x8000000000000` | `0x803e3a2d00000` | 4,276,224,000,000 |
| `FWD_W0_PRIV` | `0x880000000000000` | `0x890000000000000` | 4,503,599,627,370,496 |
| `G_BATCH_META` | `0xd000000000000000` | `0xd000e76b8aa76620` | 254,449,073,743,392 |
| `REQ_CURSOR_MONITOR` | `0xd0fffffffffff800` | `0xd100000000000000` | 2,048 |
| `REQ_64B` | `0xd100000000000000` | `0xdfe0000000000040` | 1,071,856,711,314,178,112 |

**H**: 4,539,883,535,228,928 charged bytes per endpoint (`2^52.0116 B`; `CAND_CAP = 2^36`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_INLINE` | `0x7000000000000000` | `0x7001000000000000` | 281,474,976,710,656 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `R2_OVERFLOW` | `0x7ff8000000000000` | `0x8000000000000000` | 2,251,799,813,685,248 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4003010000105000` | 845,524,442,828,800 |
| `HH_OVF` | `0x4200000000000000` | `0x4200200000000000` | 35,184,372,088,832 |
| `NX_OVF` | `0xffa0000000000000` | `0xffa4000000000000` | 1,125,899,906,842,624 |

**T**: `Z_0`/`Z2_0` 128-TiB bank (`FAM in 0..95` even): `140,737,510,375,424 B` (`T_BYTES`);
`Z_1`/`Z2_1`/`ZZ2_W2` 64-TiB bank (`FAM in 0..95` odd + `FAM 96..119`): `70,368,766,197,760 B` (`T_64T_BYTES`);
compact 64-PiB `FWD`/`A2`/`A3`/`A4`/`A5` bank (`FAM in 120..133`): `72,057,594,059,948,032 B` (`T_64P_BYTES`);
global `SQ_0` 32-PiB bank (`[0x7400..., 0x7480...)`): `36,028,797,040,984,064 B` (`T_SQ0_BYTES`);
global `SQ_1` 32-PiB bank (`[0x7600..., 0x7680...)`): `36,028,797,040,984,064 B` (`T_SQ1_BYTES`);
global `SQ_2` 64-PiB bank (`[0x7800..., 0x7900...)`): `72,057,594,059,948,032 B` (`T_SQ2_BYTES`).
All 134 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0_MEM_REGIONS`, `T_SQ1_MEM_REGIONS`, `T_SQ2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^58`
archive banks `B`, `N_T_Z128 = 48 * 2^77` (128-TiB `Z_0`/`Z2_0`), `N_T_Z64 = 72 * 2^77` (64-TiB `Z_1`/`Z2_1`/`ZZ2_W2`),
`N_T_64P = 94,575,592,174,780,416` (64-PiB `FWD`/`A2..A5`), `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`
(`N_T = 18,133,942,729,027,250,924,027,904`).
Total peak memory is `1,406,818,017,932,391,314,790,595,104,736,434,309,525,152` bytes (`<= 2^140.013416 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^140.0116 B`; total `T` memory is `2^130.3945 B`, `FABRIC_BYTES = 2^108.4041 B`).

## 3. Even/Odd 6D Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Coordinate Ring, `SQ_TBL`, 5-Bank Joint `ZZ2_W2` `(103, 102, 51)`, `MUL_F128`, and `K = 6` `FWD`/`A2..A5`

All decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 288 real secp256k1 leaves (`2 Y x 24 X x 6` leaves):
0. **`SQ_TBL` (`kernels/leaf.s`, 43 instructions; runs once per incidence in `EO_INC` while preserving `x22..x26` and `x29`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` into `z = c + 2^30*a + 2^143*b` (`c = z[29:0] < 2^30`,
   `a = z[142:30] < 2^113`, `b = z[255:143] < 2^113`, `s = a + b < 2^114`), using `(SQ_T0_BASE, SQ_T2_BASE)` already pre-loaded in `(x20, x21)` by `EO_INC`'s per-`X_j` `ld64b x20, [x0]`:
   - Computes `adds x16, x12, x14; adc x30, x13, x28`, issues one `st64b x12, [x20]` at `SQ_T0_BASE` to update `(latch_sq0, latch_sq1, latch_sq2) = (x12, x14, x16)` atomically, loads `T_0[a]` via `ld64b x12, [x1]` (word 4 = `SQ_T1_BASE`), interleaves `2*c*z + T_0` into `(x0, x2, x5, x6, x7)`, and loads `T_1[b]` and `T_2[s]` (word 4 = `#0x10000000`) via `ld64b x12` (never touching `x22..x26` or `x29`), folds `delta = x7*C0 - c^2` (`0 < delta < 2^64`), and outputs `z^2 = (x16, x17, x18, x19)`.
1. **5-bank joint `ZZ2_W2` `(103, 102, 51)` tables, `-Y` register retention (`x3, x27`), & fused `EO_INC`/`EO_INC_FS` (`kernels/leaf.s:EO_INC`, `566` hot base insns/inc; `EO_INC_FS`, `565` hot base insns/inc on the 8 `EO_PAIR_P4/P3`-preceding incidences/Y):**
   entering `EO_INC`, `add x0, x29, #\qoff; ld64b x20, [x0]` loads the per-`X_j` 64-B aperture line `[SQ_T0_BASE, SQ_T2_BASE, Z_0(j), Z_1(j)|mask38, ZZ2_W2(j), Z2_0(j), Z2_1(j)|mask38, 0]` from `G34_SCRATCH_K6 + 512 + 64*j` into `x20..x27` before 43-insn `SQ_TBL` (freeing `x27` after the load, while `[x29, #448..#463]`/`[x29, #464..#479]` eliminate the permanent `x3` base pointer so `(x3, x27)` hold `-Y`'s `E_E - E_O` torus pair directly across `NETK_P` -> `NETK_M`, deleting `stp/ldp [x29, #64]`):
   - **`Z_0`/`Z_1` (`FAM 0..47`, `103` + `102` = `205` outer bits `z[102:0] U z[255:154]`):** `Z_0(j)` (`FAM 2*j`, `128 TiB`, `64b` latch `x8 = z[63:0]` + `39b` row `x9[38:0]`), `Z_1(j)` (`FAM 2*j+1`, `64 TiB`, `64b` latch `x11 = z[255:192]` + `38b` bit-inverted row `~x10[63:26]`, covering `z[255:154]`), tri-latched together with `ZZ2_W2(j)` by one `st64b x8, [x22]` at `Z_0(j)` base updating `(latch[2*j], latch[2*j+1], latch[96+j]) = (x8, x11, x12)` atomically! Each 256-B row stores `+0..+31` `E_0(z)`, `+32..+63` `E_2(z)`, `+64..+95` `O_0(z)`, `+96..+127` `O_1(z)`, `+128..+159` unused padding (ignored by `EO_INC`), and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z)), round_fe1(-E_1(z)))` (built by `2x tbld_p1 + tbld_fe1`).
   - **`Z2_0`/`Z2_1` (`FAM 48..95`, `103` + `102` = `205` outer bits `z^2[102:0] U z^2[255:154]`):** `Z2_0(j)` (`FAM 48+2*j`, `128 TiB`, `64b` latch `x16 = z^2[63:0]` + `39b` row `x17[38:0]`), `Z2_1(j)` (`FAM 48+2*j+1`, `64 TiB`, `64b` latch `x19 = z^2[255:192]` + `38b` bit-inverted row `~x18[63:26]`), bi-latched by one `st64b x16, [x25]` at `Z2_0(j)` base updating `(latch[48+2*j], latch[48+2*j+1]) = (x16, x19)` atomically! Each 256-B row stores `+0..+31` `E_0(z^2)`, `+32..+63` `E_2(z^2)`, `+64..+95` `O_0(z^2)`, `+96..+127` `O_1(z^2)`, `+128..+159` `O_2(z^2)`, and `+160..+191` 128-bit torus pair `(round_fe1(-BETA2*E_1(z^2)), round_fe1(-E_1(z^2)))` (with constant term `E1_0 = a` folded into `Z2_0`, built by `2x tbld_p1 + tbld_o2_fe1`).
   - **Joint `ZZ2_W2` (`FAM 96..119`, `102` joint middle bits = `51` bits `z[153:103]` + `51` bits `z^2[153:103]`):** `ZZ2_W2(j)` (`FAM 96+j`, `64 TiB`) packs all 102 residual bits of `(z, z^2)` into a single bank with `64b` latch `x12 = (z^2[115:103] << 51) | (z[153:128] << 25) | z[127:103]` (set by `st64b x8, [x22]` word 4!) and `38b` linear row `r = z^2[153:116] = extr(x18, x17, #52)[37:0]`. Because `z[153:103]` sits entirely inside the bank index `x12`, the 51-bit `z` contribution is constant across every row of a bank, so `ZZ2_W2(j)` is **1D linear in `r`** with step `cZ2 * 2^116` and builds directly via the existing `2x tbld_p1 + tbld_o2_fe1` builders.
   - **Carry folds (`k_madd = 5`, `top <= 4`):** each of `E_0, E_2, O_0, O_1` sums 5 non-canonical 5-bank terms (`top <= 4`, `w = 5`, while `O_2` sums 3 terms `top <= 2`, `w = 3`) folded in 1 unchecked `madd` instruction each (and `E_1` sums 5 128-bit torus pairs with zero modular fold, giving `_FE1_L_ERR = 5/2 + 5/2^90` and `WL = 96`), yielding `9` `WLT` drop sites + `SQ_MADD_BAD` + `SQ_ADC_BAD`, `384` modes in Lemma V (`D_M = 93,312`, `D_WLT <= 2^-22.7497`).
2. **Packed 48-B `F_fast` + split partial-product 22-instruction `MUL_F128` (`kernels/leaf.s`, `< 8` ULPs), `[x29,#0..63]` scratch reuse, `(x3, x27)` `-Y` retention, & inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS`) emission:**
   given a 4-limb (256-bit) folded residue `v = (v_0..v_3) in [0, 2^256)` (`E_0, E_2, O_0, O_1, O_2`) and 10 6-limb (384-bit) precomputed `F_fast(c) = c*2^128 + floor(c*C0/2^128)` (`0 <= 2^384*c/p - F_fast(c) <= _EPS_FFAST = 1 + C0^2/2^128`) constants (`b, beta*b, b^2, beta*b^2, -b*y_Y, beta*b*y_Y, beta^2*y_Y, -y_Y, -b^2*y_Y, beta*b^2*y_Y`) packed at 48-B stride across the first nine slots with 16-B alignment padding before the tenth (`constant-start offsets 128, 176, 224, 272, 320, 368, 416, 464, 512, 576`) and read via `3 + 3 + 2 = 8` 64-B-aligned `ld64b` loads from `Y_VIEW` (`load offsets 128, 192, 256, 320, 384, 448, 512, 576`), split partial-product `MUL_F128` (`MUL_F128`, `MUL_F128_LH/AT8/LO2/HI4/LO4/HI2`) computes the exact same 22-instruction bounded-error 128-bit torus approximation `(oH, oL)` to `2^128 * frac(c * v / p)` (11 insns for `oH`, 11 insns for `oL`; exact truncation residuals `0 <= R_H - oH <= MUL_RH_MAX = 8 - 4.337e-19 < 8` and `0 <= R_L - oL <= MUL_RL_MAX = 8 - 3.795e-19 < 8`, proved in `lemmas.md` Section 4.1 and verified in `math_checks.py`). Each `EO_INC`/`EO_INC_FS` spills Pass 1–2 intermediates into `[x29, #0..63]` (reloading via `ld64b x18, [x29]` with no address `add`, freeing `[x29, #384..447]`), combines the even and odd torus products with the pre-summed `F_E1` pair, retains `-Y`'s `(E_E - E_O)` directly in `(x3, x27)` (storing only the remaining 4 words into `[x29, #0..63]` and saving `stp/ldp [x29, #64]`), loads the 8 `EM_NL` constants via `add x0, x29, #448; ld64b x14, [x0]` (deleting the permanent `x3` base pointer), and emits all 6 leaves directly via inline `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS` with 11-insn `FS`-tail inlining on the 8 `EO_PAIR_P4/P3`-preceding incidences per `Y`) + `EM_NL` (eliminating `keys` and per-leaf `EB` writes).
3. **`K = 6` sextic/quartic `FWD`/`A2`/`A3`/`A4`/`A5` (`FWD24_ONE`, 4x-merged `K6_PREP_HI`/`LO`, `RA`+`st64b` `SPLIT3_BODY`, `WORDS`):**
   14 compact 64-PiB `K = 6` families (`FAM 120..133`: `FWD` `FAM 120..121` + `A2`/`A3` `FAM 122..127` with 512-B 16-col rows at `R = 47`, `tbld(v=16) = 180 + 320*n`; `A4`/`A5` `FAM 128..133` with 128-B 4-col rows at `R = 49`, `tbld(v=4) = 48 + 80*n`, plus `FWD_W0_PRIV` `4 PiB` at `544 PiB` on `WF = (43, 89, 89)` with `K_S = 35` slice bits). `FWD24_ONE` (`705` hot insns/`Y`) issues 2 `ST64B` writes to `T_LATCH + 8*120` (`0x0c00...0400`) and `T_LATCH + 8*128` (`0x0c00...0440`) and evaluates `Q_0..Q_3` via `4 * LKFOLD4`. `K6_PREP_HI_LATCH` runs all four `PAIR7C`/`PAIR7C_I` steps back-to-back at the top of each `Y` (storing `inv(Q_3..Q_0)` at `[x29,#64]`, `[x29,#128]`, `[x29,#384]`, and `[x29,#-64]` inside `G34_CTRL_MMIO`, saving 6 insns/`Y`), issues 1 `ST64B` write to `T_LATCH + 8*120` (retained across all 4 hexads), reads 12 monic quartic cofactors `R_0..R_11` (`12` unchecked `madd` folds), and feeds `R_PAIR` directly into `RA`+`st64b x16,[x1]` `SPLIT3_BODY`/`SPLIT3_BODY_M64` (`-2` insns/hexad, `12` unchecked 5-insn `FDX_U` folds) and `C1BSPLIT_BDAY`/`C1BSPLIT_BDAY_POSTFS` (`ld64b x20, [x18]` preserving `x29`) to produce `inv(P_0)..inv(P_11)` and the 24 slopes `z_0..z_23`.
   `secp_fe.s:WORDS` (`OFFS3_FWD_24` on `b^3` before `+7` with `WF = (43, 89, 89)` and `lsr x14, x13, #29`, `OFFS3_A2_24..A5_24`, packed `19`-insn `FFAST_STORE`, `2,148` insns/`Y` = `YR_WORDS_NEW`, `YR_BLK = 111,716`) writes all populated words of the `2,048-B` `Y_VIEW` frame (`bank_checks.py` verifies exact framing). One-time `pointer_init.s:xframe_init` (`313` dynamic insns once per `G` node, `37` static insns) populates `G34_SCRATCH_K6[+464..+2047]` (replacing `card44_init_n`).

### 3.2 Direct Lock-Free `G -> H` `CASP`, `ovf_scan`, and Direct `H <-> G` Protocol

- **171-bit `(26, 19, 20, 20)` labels and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `p[63:19] = H_hat(u)[63:19]` (45b; `~p[61:19]` indexes 43-bit
  `HH_INLINE` merging four horizontal strips `p[63:62] in {0, 1, 2, 3}`, and `~p[61:20]` indexes 42-bit
  `HH_OVF`), `q[63:26] = H_hat(v)[63:26]` (38b). Fused `bwd` sets **bit 0** of `w2` (`orr x3, x3, #1; str x3, [x29, #448]`)
  so `(w2, w3)` is strictly nonzero even at `g = 0, k = 1` while preserving bit 63 = bit 37 of `k - 1`;
  `reqh` extracts `c, m` via `ubfx` and packs `[1, H_lo, H_hi, w2, w3, reply_va]` (advancing `reply_va` by
  `6,144 = 24 * 256` bytes via `REQPUT_P4` `add #4096; add #2048`) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
  `REQ_64B` (`0xd100...`) and `sendh` reads `(H_lo, H_hi, reply_va)` exclusively from `REQ_64B` to return
  all `192` 32-byte messages (`6,144` B) for the `MX = 24` `X_j` values.
- **48-byte `H_LATCH` `STP` + `EM_NL` (`leaf.s`) and 32x-unrolled `ovf_scan` (`route.s`):**
  hot `CASP` emission takes `EMIT = 5` insns/leaf (`stp` into 48-B `H_LATCH` at `0x0c00...` + `bic/casp/cbnz/stp`);
  hoisted cold `CASP` hit takes `+H_HIT_DELTA = 5` insns normal (`6` insns vs `1` `stp`, `+6` saturated, using hoisted `x20 = H_OVF_CUR`, `x21 = #32`, `ldadd x21, x16, [x20]; tbnz x16, #63, hdrop`, `movn x0, #31; stadd x0, [x20]` rollback in `Z / 2^64 Z`, and `ldp x16, x17, [x29, #464]` zero-reload backed by one-time `xframe_init` zeroing `[x29 + 464..479]`, `fabric.md` Section 2.1). End-of-group 32x-unrolled `ovf_scan` uses `FEAT_CMPBR` `cbhi x20, x12` (`x20 = 1 << 26`)
  at `OVF_SCAN_REC = 129/16 = 8.0625` insns/rec marginal (`OVF_SCAN_GRP = 192`), checking `HH_INLINE[~p[61:19]]`
  (`OVF_IH = 10` verifies both top bits `p[63:62]` via `tst x12, #0xc000000000000000; b.ne`) and chaining
  into `HH_OVF[~p[61:20]]` (`HB_OVF = 42`, `32 TiB/H`, `OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`).
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^250` (`tst x12, #0xfc00000000000000; b.ne 2f`, `XEMIT_SKIP = 7` insns/pt) and emits 171 contiguous bits `A[249:79]` (`+10` hot / `+11` sat = `XEMIT_EMIT_EXTRA = 11` insns on `S_MINE_EMIT = ceil(S_MINE_TOT * P_A_SMALL_HI)` surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead) into `R2_OVERFLOW` (`HH_INLINE` untouched);
  `ovf_scan_p0` (`OVF_P0_REC = 6`) scans `HH_OVF` only; `pfilt` (`<= 49` insns), callback-safe `ptick`
  (`PF_CAND = 287`), and single-collector `psel_global` (open-addressed `2^22`-slot `CH_TBL` & `A_TBL` hash tables in controller `EB`, clamp `mov x7, #0x800000` for `TKT_CAP = 2^23`,
  deterministic worst-case ceiling `PSEL_STATIC_CEILING = 158,331,335,344,128 <= PSEL_POOL = 2^50`) select `K_NEED_MINE = 12 * N_POOLS = 98,304` (`N_POOLS = 2^13 = 8,192`)
  globally chain-disjoint, distinct-`A` pairs from `<= TKT_CAP = 2^23` tickets (`NBATCH_MINE = 4 * 43,500,000 * 256 = 44,544,000,000`,
  `E_MINE <= 2^117.948261`, `POIS_LT_K < 2^-913.55`, `P_FAIL_ALL_POOLS <= 2^-45.5012`, `P_MINE_CAPS <= 2^-47.2325`, `P_BAD_X <= 2^-151.6753`);
  `hh_ovf_clr` (`HH_OVF_CLR_REC = 6`) + `yhome_reset` (`H_RESET_INIT = 20`) restore clean state before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 100*CH`
  (`K = 6`, `MX = 24`, `FIX_SITES_Y = (SHX=72, FDX=12, FS=12, BLK=4)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.3886`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 48 inc, 0 fixups; 4x unroll + `K = 6` `FWD24_ONE` `4*LKFOLD4`) | `1,429` | `1,429` (`FWD_INC = 2821/96`, `FWD_FIX = 19`, `fwd(0) = 15`) | `0` |
| Fused `bwd` (2 Ys = 48 inc, 288 leaves, 0 hits, 0 fixups; `MX = 24` + 4x merged `PAIR7C` + `RA`/`st64b` `SPLIT3_BODY` + `566`/`565`-base-insn fused `EO_INC`/`EO_INC_FS` w/ 5-bank joint `ZZ2_W2`, `(x3, x27)` `-Y` retention, `[x29,#0..63]` reuse, 43-insn `SQ_TBL`, packed `F_fast` + split `MUL_F128`, `k_madd=5`, inline `NETK_P`/`NETK_M` + `NETK_P_FS`/`NETK_M_FS` + `EM_NL`, `2 x 4^144`-path DAG proved) | `[34,503, 34,807]` | `BWD_INC_BASE = 11491/16` (incl. `EMIT_INC = 30`), expected `BWD_INC <= 718.2084` + `6*PJ_MEAN` (`PJ_BASE = 14/27`), `BWD_FIX = 32`, `KEY_INC = 0` | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_NL` hot `CASP` emission | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` hoisted `CASP`-hit overflow delta (`ldp [x29, #464]` + `tbnz #63`, normal / sat) | `5` / `6` | `H_HIT_DELTA = 5` (`+1` sat in `W_DET_MAX`) | `0` |
| `ovf_scan` marginal (64 vs 128 recs, 32x `cbhi`) | `129/16` (`8.0625`) | `OVF_SCAN_REC = 129/16` (`OVF_SCAN_GRP = 192`) | `0` |
| `ovf_chain` visit / `p`-check / emit / `OVF_IH` | `<= 8 / 3 / 7 / 10` | `OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`, `OVF_INL_HIT = 10` | `0` |
| Phase-0 `A(X)<2^250` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` / `hh_ovf_clr` (per rec) | `6 / 6` | `OVF_P0_REC = 6` / `HH_OVF_CLR_REC = 6` | `0` |
| `zero16384` pass (`Z4096`: 4,096 `DC ZVA`, 8 MiB) | `8,194` | `ZERO_PASS = 8,194` (`ZW = 1,048,576`) | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^22`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^23`) | `<= 158,331,335,344,128` (static) | `PSEL_POOL = 2^50` (`1,125,899,906,842,624`) | `+967,568,571,498,496` |
| `secp_fe.s:WORDS` (`2,048-B` `Y_VIEW` frame, packed `19`-insn `FFAST_STORE`, `OFFS3_FWD_24..A5_24`) | `2,148` | `YR_WORDS_NEW = 2,148` (`YR_BLK = 111,716`) | `0` |
| `pointer_init.s:xframe_init` (one-time per `G` node into `G34_SCRATCH_K6[+464..+2047]`) | `313` | `XFRAME_INIT = 313` | `0` |
| `Z_0`/`Z_1` (`2x tbld_p1 + tbld_fe1`) & `Z2_0`/`Z2_1`/`ZZ2_W2` (`2x tbld_p1 + tbld_o2_fe1`) | `<= 63 + (10095/256) n`; `<= 77 + (12399/256) n` | `63 + (10095/256) n`; `77 + (12399/256) n` + `E_Z_CARRY` | `>= 0` |
| `tbld` exact `4 + 11*v + 20*v*n` (`v=16` `FWD`/`A2`/`A3`; `v=4` `A4`/`A5`) | `180 + 320 n`; `48 + 80 n` | `180 + 320 n`; `48 + 80 n` | `0` |
| `tbld_sq` 8x branch-on-carry 2nd-order finite-diff (`SQ_0`/`SQ_1`/`SQ_2`) | `<= 36 + (57/4) n` | `36 + (57/4) n` | `0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `350,292 + 262,144 = 612,436 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+436,140 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py` and cross-checked in `table_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `SQ_0` (`SQ_T0` `[0x7400..., 0x7480...)`, word 4 = `SQ_T1_BASE`) | global (1 copy) | `113` (`R = 49`, bank `a[63:0]`) | 64 | 32 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_1` (`SQ_T1` `[0x7600..., 0x7680...)`, word 4 = `0`) | global (1 copy) | `113` (`R = 49`, bank `b[63:0]`) | 64 | 32 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_2` (`SQ_T2` `[0x7800..., 0x7900...)`, word 4 = `#0x10000000`) | global (1 copy) | `114` (`R = 50`, bank `s[63:0]`) | 64 | 64 PiB | `tbld_sq`: `57/4` | `2^64` |
| `Z_0` (24 x `X_j`, `FAM 2*j` in `0..46`) | per-pool (`2^13`) | `103` (`R = 39`, 1D) | 256 | 128 TiB | `2*tbld_p1 + tbld_fe1`: `10095/256` | `24 * 2^77` |
| `Z_1` (24 x `X_j`, `FAM 2*j+1` in `1..47`) | per-pool (`2^13`) | `102` (`R = 38`, 1D `~row`) | 256 | 64 TiB | `2*tbld_p1 + tbld_fe1`: `10095/256` | `24 * 2^77` |
| `Z2_0` (24 x `X_j`, `FAM 48+2*j` in `48..94`) | per-pool (`2^13`) | `103` (`R = 39`, 1D) | 256 | 128 TiB | `2*tbld_p1 + tbld_o2_fe1`: `12399/256` | `24 * 2^77` |
| `Z2_1` (24 x `X_j`, `FAM 48+2*j+1` in `49..95`) | per-pool (`2^13`) | `102` (`R = 38`, 1D `~row`) | 256 | 64 TiB | `2*tbld_p1 + tbld_o2_fe1`: `12399/256` | `24 * 2^77` |
| `ZZ2_W2` (24 x `X_j`, `FAM 96+j` in `96..119`) | per-pool (`2^13`) | `102` (`51+51`, `R = 38`, 1D in `z^2[153:116]`) | 256 | 64 TiB | `2*tbld_p1 + tbld_o2_fe1`: `12399/256` | `24 * 2^77` |
| `FWD` W1, W2 (`FAM 120..121`, 16-col `Q_0..Q_3`) | per-pool (`2^13`) | `89, 89` (`R = 47`; W0 4-PiB priv `43b`) | 512 | 64 PiB | `tbld(v=16)`: `320` | `2^56` |
| `A2`, `A3` (`FAM 122..127`, 16-col quartic `R_0..11`) | per-pool (`2^13`) | `86, 85, 85` (`R = 47`) | 512 | 64 PiB | `tbld(v=16)`: `320` | `2 * 2^53` |
| `A4`, `A5` (`FAM 128..133`, 4-col quartic `R_0..11`) | per-pool (`2^13`) | `86, 85, 85` (`R = 49`) | 128 | 64 PiB | `tbld(v=4)`: `80` | `2 * 2^51` |

Total endpoints: `N_T_Z128 = 48 * 2^77`, `N_T_Z64 = 72 * 2^77`, `N_T_64P = 94,575,592,174,780,416`,
`N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`,
`N_T = 18,133,942,729,027,250,924,027,904` (`2^83.9069`). All 134 `FAM` ids plus global `SQ_0`/`SQ_1`/`SQ_2`
map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md` Section 1).

**Frame words.** One-time `pointer_init.s:xframe_init` (`313` dynamic insns once per `G` node, Row 7) writes `EM_NL_consts[2..7] = [0, 0, H_LATCH, HH_MASK, H_OVF_CUR, #32]` at `G34_SCRATCH_K6 + 464..511` (`[x29, #464..#511]`, completing the 64-B `EM_NL_consts` line loaded by `add x0, x29, #448; ld64b x14, [x0]` alongside `[w2|1, w3]` at `[x29, #448..#463]`) and populates the 24 x 64-B per-`X_j` aperture lines at `G34_SCRATCH_K6 + 512 + 64*j` (`[SQ_T0_BASE, SQ_T2_BASE, Z_0(j), Z_1(j)|mask38, ZZ2_W2(j), Z2_0(j), Z2_1(j)|mask38, 0]`, pre-loaded by `EO_INC` via `add x0, x29, #\qoff; ld64b x20, [x0]` before 43-insn `SQ_TBL`). Because fused `bwd` emits directly to `H` without a separate `keys` pass, ordinary generators use only the top `1 GiB` of `EB` (`[0x2a1fc0000000, 0x2a2000000000)`) for `FWD_ACC` (while the sole controller `g = 2^58` retains the base `1.91 GiB` of its `128 GiB` `EB` for Phase-0 collector arrays). `secp_fe.s:WORDS` (`OFFS3_FWD_24` `43/89/89`, `OFFS3_A2_24..A5_24`, packed `FFAST_STORE` at 48-B stride across slots 0..8 with 16-B alignment padding before slot 9: offsets `128, 176, 224, 272, 320, 368, 416, 464, 512, 576`, `2,148` insns/`Y`) writes the complete `2,048-B` `Y_VIEW` frame (verified bit-exact in `bank_checks.py`).

**Aperture traffic (48 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `Z` (`Z_0/Z_1`) | 48 | 288 |
| `Z2` (`Z2_0/Z2_1`) | 48 | 288 |
| `ZZ2_W2` (joint `W2`) | 0 | 144 |
| `SQ_0`/`SQ_1`/`SQ_2` | 48 | 144 |
| `K=6` (`FWD`, `A2..A5`) | 6 | 152 |
| all | 150 | 1016 |

That is `127/6 = 21.1667` aperture `LD64B` and `150` `ST64B` multi-latch store instructions
(`48` `Z_0` tri-latch `ST64B` + `48` `Z2_0` bi-latch `ST64B` + `48` `SQ` `ST64B` + `6` `K = 6` `T_LATCH` `ST64B`
over 48 inc = `3.125`/inc). Over the full horizon the apertures serve at most
`2^130.8396` `LD64B` (`2^128.8580` stopping-weighted). Remainder tables `FWD_REM = (0, 705, 1410, 2115)` (4x unroll) and
`BWD_FIX = 32`, `BWD_BASE_2Y = 34,473`, `BWD_REM = (0, 17237)` (2x unroll) match all executed 0- through 5-`Y`
forward runs to the exact instruction and bracket all executed 1- through 4-`Y` fused backward runs (`bwd_count_min <= c_bwd <= bwd_count_max`, with `bank_checks.py` proving exact `2 x 4^144`-path DAG bounds). A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.0392` bit per unit of `k`.

**Exact branch-on-carry build and barrier.** `tbld_p1`, `tbld_fe1`, `tbld_o2_fe1`, `tbld(v=16,4)`, and `tbld_sq` build `Z_0/1`, `Z2_0/1`, `ZZ2_W2`, `K = 6`, and `SQ`:
- For `Z_0`/`Z_1` (`R = 39` `128 TiB/bank` and `R = 38` `64 TiB/bank`, `256`-B rows): two non-canonical `[0, 2^256)` 16x-unrolled signed-stride `tbld_p1` passes (stride `+-256`, `<= 24 + (7247/512)*n` each + `E_Z_CARRY <= 2^107.3084`) plus one 16x-unrolled 256-bit torus `tbld_fe1` pass (`15 + (89/8)*n`), totaling `<= 63 + (10095/256)*n` insns/bank.
- For `Z2_0`/`Z2_1`/`ZZ2_W2` (`R = 39` `128 TiB/bank` for `Z2_0`, `R = 38` `64 TiB/bank` for `Z2_1` and joint `ZZ2_W2`, `256`-B rows): two `tbld_p1` passes plus one unconditional worst-case 16x-unrolled `tbld_o2_fe1` pass (`<= 29 + (161/8)*n` covering signed stride `+-256` carry + double-wrap), totaling `<= 77 + (12399/256)*n` insns/bank.
- For `FWD`/`A2`/`A3` (`512-B` 16-col rows) and `A4`/`A5` (`128-B` 4-col rows): exact `tbld(v=16, n) = 180 + 320*n` and `tbld(v=4, n) = 48 + 80*n` (`4 + 11*v + 20*v*n`).
- For unified `tbld_sq` (`SQ_0` with `x4 = SQ_T1_BASE`, `SQ_1` with `x4 = 0`, `SQ_2` with `x4 = #0x10000000`): exact second differences `step2_i = 2*K_i*2^128 mod p` (preserved under reversal) satisfy `n * step2_i << p` so `d_r + step2_i` wraps at most once per bank; choosing forward (`+64`, `(v_0, d_0, step2_i)`) when `2 * sum_{r=0}^{n-1} d_r >= (n - 1)*p` and reverse (`-64`, `(v_{n-1}, -d_{n-2} mod p, step2_i)`) otherwise (`table_check.py`) guarantees `>= (n - 1)/2` fast-path value wraps, yielding `<= 36 + (57/4)*n` insns deterministically.
- `table_check.py` verifies `tbld` (`v in {4, 16}`), `tbld_p1` (`+-256` stride), `tbld_fe1`, `tbld_o2_fe1`, and `tbld_sq` inside bounded bank intervals on `T`'s 64-KiB `builder_stack` and directly asserts every builder constant against `certificate.py`. `bank_checks.py` runs an integrated strict-provenance 134-FAM builder-to-reader sparse-memory round-trip (`144/144` exact EC leaves) where every consumed table word is written strictly by the executed AArch64 builders (and the 4 unconsumed `+128..+159` padding words of `Z_0`/`Z_1` slice 2 not written by `tbld_fe1` are populated with non-zero poison `0xdeadbeefcafebabe` to prove `EO_INC` ignores them), with explicit write-provenance and negative controls. Row 8 charges all builds (`2^127.8733` total = `1.3914%` of `E_run`, including `Z_0/1`/`Z2_0/1`/`ZZ2_W2` at `2^127.8705` = `1.3887%` plus `E_Z_CARRY <= 2^107.3084`, global `SQ_0 + SQ_1 + SQ_2` at `2^118.8329`, `FWD`/`A2..A5` at `2^111.7142`, `NODES * XTBLD_PRIV` at `2^109.3219`, `N_T * T_NODE` at `2^108.5524`, and `T_BUILD_BARRIER = 2^95.8228`).

## 4. Complete 26-Row Expected Work Accounting

All 26 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(56/32))`, `Q1GD = 7,936,000,000,000`, `MX = 24`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 24 `RESOLVE_RESERVE = 2^21`, 24 `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 181,750,605,034,358,096,325,552,000`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`, `COLD_PROTOCOL_ALLOWANCE = 2^114`) | `114.4263` | `0.0001%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `112.4577` | `0.0000%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 24`, `A(X)<2^250` filter, `K_NEED_MINE = 98,304`, `TKT_CAP = 2^23`, per-chain `b_(g,b)`, 96-B `CNM`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = 2^50`) | `117.9483` | `0.0014%` |
| 5 | Phase 1-3 coin scalars | `98.4366` | `0.0000%` |
| 6 | Selected `X` setup (`MX = 24`) | `79.5850` | `0.0000%` |
| 7 | One-time `xframe_init` (`313` insns) & headers (`HEADER = 80`) | `66.6184` | `0.0000%` |
| 8 | Table construction: private `FWD_W0_PRIV` (`4 PiB`, `XTBLD_PRIV`), shared 5-bank `Z_0/1`/`Z2_0/1`/`ZZ2_W2` `(103, 102, 51)` (`tbld_p1` + `tbld_fe1`/`tbld_o2_fe1` + `E_Z_CARRY`)/`FWD`/`A2`/`A3` (`tbld(v=16)` 512-B)/`A4`/`A5` (`tbld(v=4)` 128-B)/`SQ_0`/`SQ_1`/`SQ_2` (`W_SQ=(30,113,113)` `tbld_sq`), `N_T * T_NODE`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `127.8733` | `1.3914%` |
| 9 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `0.0000%` |
| 10 | Single startup home zeroing: `HH_INLINE` (`256 TiB`) + `HH_OVF` (`32 TiB`) = `288 TiB/H` (`Z4096` `DC ZVA`) | `126.1703` | `0.4273%` |
| 11 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `0.0000%` |
| 12 | Leaf generation + Y staging/transport + batch msg extra (`FWD_INC=2821/96`, fused `BWD_INC<=718.2084` incl. `EMIT_INC=30`, `KEY_INC=0`, `Y_TRANSPORT=353`, `YR_BLK=111,716`) | `133.9417` | `93.3733%` |
| 13 | Fixup extra work (`FIX_SITES_Y=(SHX=72, FDX=12, FS=12, BLK=4)`, `FIX_EXTRA["FS"]=7`) | `108.0264` | `0.0000%` |
| 14 | Key canonicalization branch paths (`PJ_BASE = 14/27 + ...`, exact `2 x 4^144`-path DAG linear expectation) | `126.0917` | `0.4047%` |
| 15 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3612` | `3.9025%` |
| 16 | Direct-home 32x `ovf_scan` + hoisted `hh_cold` overflows (`209/16 = 13.0625`/rec, `PAIRM_L2` w/ tight `PHIN_OVF`) + `OVF_CHAIN_VISITS * 8` (`HB_OVF = 42`, `_SIBS = 1`) + `WGG_FIX` | `126.2563` | `0.4536%` |
| 17 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`292*(C0+1)*L_CHAIN/(r-1)`) | `87.2321` | `0.0000%` |
| 18 | `ovf_chain` `p[63:19]` checks (`OVF_VER = 3`, `HB_OVF = 42`) + `ovf_inl_hit` `p[63:62]` checks (`4*ELIST*10`) | `120.5266` | `0.0085%` |
| 19 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1)`) | `92.9506` | `0.0000%` |
| 20 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT` w/ `PHIN_OVF` `1*_WMAIN`, 2-sibling + `4*OVF_INL_HIT`, `D_M = 93,312`, `D_WLT <= 2^-22.7497`) | `122.5208` | `0.0341%` |
| 21 | Candidate resolution (`RESOLVE`: 24 pool `X`s, 24 `2^21` reserves) | `116.1153` | `0.0004%` |
| 22 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 24*REQ_RESERVE`, direct `H <-> G`, 192-msg 6,144-B reply) | `111.5231` | `0.0000%` |
| 23 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`) | `114.4424` | `0.0001%` |
| 24 | Global barriers (`MSG = 256`, `N_HOME = 2^88`) | `118.6732` | `0.0024%` |
| 25 | Phase control | `112.1257` | `0.0000%` |
| 26 | Final discrete-log output | `20.0000` | `0.0000%` |
| **Sum** | **`E_run`** | **`134.040652`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.682223`** | **`time_log2 <= 122.716438470214400`** |

## 5. Exact 18-Slot Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates first-principles error bounds for `F_fast`, `MUL_F128` (`MUL_RH_MAX < 8`, `MUL_RL_MAX < 8`), `F_E1` (5 banks, `_FE1_L_ERR = 5/2 + 5/2^90`), `_table18()`, `324`-pair `(s_1, i_1, s_2, i_2)` averaged `D_LAB_SYM`, 4-strip `KB_C131`, and exact L2 + Stepanov-Schmidt `PAIRM_L2` directly on the executed Even/Odd 6D pipeline (171-bit `(26, 19, 20, 20)` labels):
- `ERRH = [[-60, 35], [-26, 39], [-34, 43]]` (`WH = 96`, `ELO = -60`, `EHI = 39`; per-`(s, i)` `ERRH18`),
- `ERRL = [[-59, 36], [-27, 42], [-34, 45]]` (`WL = 96`; per-`(s, i)` `ERRL18`),
- `NWIN = 1,200`, `D_WJ <= 2^-52.7711`, `D_LAB_SYM <= 2^-11.8361` (`D_LAB_HW_ERR < 2^-97.35`, dominating every single-leaf `D_LAB_SINGLE(s) <= 2^-12.0934 <= D_LAB_SYM`, `success.md` Section 7.7), `KB_C131 / KB_BUCKET <= 0.375601` (`c19c_c131`, coarse 131-bit same-`u` `c9_kb_131: <= 48 * KB_BUCKET < 96 * KB_BUCKET`, 3-shift `c_sib7_coarse`), and exact L2 + Schmidt `PAIRM_L2 < 1.013938 * 2^-131` (`F4_L2 = 1037/1024`, `_L2_TERM23 < 2^-149.3`, `c19c_l2`),
- Lemma V (`success.md` Section 7.4): all unchecked drop sites (`9` in `WLT`: `R_PAIR` `madd` `(24, 10, 1)`, `SPLIT3_BODY` `FDX_U` `(12, 2^66, 2)`, all five unchecked `EO_INC` `madd` folds `E_0, E_2, O_0, O_1` with `w = 5` and `O_2` with `w = 3`, `k_madd = 5`, plus `SQ_TBL` `W_SQ = (30, 113, 113)` 3 `madd` lines `SQ_MADD_BAD < 2^-27.83` and final `adc x17` wrap `SQ_ADC_BAD < 2^-59.41`), `384` distinct modes and unchanged 4-regime pole degrees `(9, 21, 60, 72)` (`O_1` additive error `-s*delta_{O_1}*omega*y_Y` has pole order `3 < 7 < 19` at `O` and `0` finite poles), giving **`D_WLT <= 2^-22.7497`** and **`D_M = 93,312`**,
- Cap and defect tails at `Q1GD = 7,936,000,000,000` (`MX = 24`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `N_POOLS = 2^13`, `K_S = 35`, `G = 45,000`, `G_EXP = 56`, `CAP_H = 2^46`, `CAND_CAP = 2^36`):
  `d_f <= 2^-50.3886`, `d_p2 <= 2^-23.1240`, `d_cl <= 2^-31.7308`, `d_rq <= 2^-21.2472`,
  `d_rl = 0`, `glob <= 2^-23.3935`, giving `lo_run >= 0.999982346687` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md` (`D_SITES`,
`E_FIX`, `D_YGEN`, 256-chain `yround` slack, `D_BATCH`, `d_f`, Lattice Lemma, Lemma R, `NWIN`,
4-strip `KB_C131`, coarse 131-bit `c9_kb_131`, `F_fast` + `MUL_F128` + `F_E1` 18-slot error bounds, exact correlation-free `2 x 4^144`-path fused `bwd` CFG `103867/144`,
`OVF_CHAIN_VISITS` and `DEFWLT` with `PHIN_OVF`, and Section 5 Hasse-Weil/Schmidt `D_LAB_SYM/2` + `PAIRM_L2`),
`selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all
69 LLVM 23.1.3 audit units (`encoding-audit.json`), exhaustive `2 x 4^144`-path bottom-up DAG proof of fused `bwd` in `bank_checks.py`, `xframe_init`/4x `fwd`/2x fused `bwd` on 2 real
secp256k1 `Y`s x 24 mined `X`s (`288/288` exact EC leaf matches through 48-B `H_LATCH` `STP`), 43-insn pre-loaded `SQ_TBL` `W_SQ = (30, 113, 113)` carry drops (`c1..c4`) and `x22..x26`/`x29` preservation,
the integrated strict-provenance 134-FAM builder-to-reader round-trip (`144/144` exact EC leaves, including
512-B `tbld(v=16)`, 128-B `tbld(v=4)`, `16x tbld_p1` + `tbld_fe1` + `tbld_o2_fe1` for 5-bank `Z_0/1`, `Z2_0/1`, and joint `ZZ2_W2` `FAM 0..119`, and `tbld_sq`, with non-zero poison in the 4 unconsumed `+128..+159` padding words of `Z_0`/`Z_1` slice 2), 32x `ovf_scan` rejecting all three `p[63:62]`
mismatch patterns, single-pool Phase-0 171-bit `xemit_ovf -> ovf_scan_p0 -> hh_ovf_clr -> yhome_reset`, direct
`reqh`/`reqh0 -> dlvq -> sendh_from_req`/`sendh` (192-message 6,144-B Phase-4 reply), interleaved 2-sender `generic.s` `SWP` `INBOX_LOCK`
+ `LDAXR`/`WFE` monitor-wakeup verification, `yworker_once`, `pfilt`/`psel_global`/`ptick` (128-ticket stress/uniqueness test plus static inspection of the `0x800000` clamp instruction), 4x `fwd` across all residues (`n = 0..5`)
and 2x fused `bwd` (`n = 1..4`), 6 adversarial boundary tests, `Z4096` `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`,
`ybank_sweep`, 5,000 bit-extraction vectors, 200 `OFFS3_FWD_24`/`A2_24`/`A3_24`/`A4_24`/`A5_24` vectors plus 1 full `WORDS` `2,048-B` `Y_VIEW` packed `F_fast` frame (175 checked words), `table_check.py`,
`archive_check.py`, `math_checks.py` (incl. 600 random+corner exact 18-slot error checks vs `ERRH18`/`ERRL18`, `MUL_F128` bound, rank-3 GF(1024) `& 7` fiber partition, `p_0 = 1009`, `p_s = 1039`, and `p_1 = 61` checks),
`numeric_check.py`, and 43 negative controls (incl. illegal `ST64B` multi-latch/`T_LATCH`/`Z_0`/`Z2_0` target rejection, `xemit_ovf` `A >= 2^250` filter rejection, `H_LATCH`/`T_LATCH`/`SQ_T0`/`SQ_T1`/`SQ_T2` OOB rejection, `yboot_yzero` header-only zeroing `[+2032..+2047]` at `2,048-B` stride, and `hh_cold` `[x29, #464]` poison rejection).

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(56/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^41`);
the maximum group has `308,619,651` chains, fitting 5 of 1,024 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`350,292` LLVM-assembled bytes + `262,144` analytic bytes
= `612,436 B <= 1,048,576 B`). The explicit `2^114` cold protocol allowance dominates
`COLD_EXPLICIT_BOUND` (covering all `2^88` homes, `N_T` table banks, `NODES` generators, one-time
owner `yboot_yzero` of `2^26` Buffer-A headers across `2^48` owners = `2^76 + 2^51` insns, and
`COLD_SCHEDULE`).

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies with
`-triple=aarch64-none-elf -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 66,266 insns; `secp_fe.s`: 3,826 including `WORDS` `MX = 24` `2,048-B` framing, `FFAST_STORE`, and `OFFS3_FWD_24..A5_24` on `WF = (43, 89, 89)`;
`pointer_init.s`: 37 for `xframe_init`; `ystage.s + ytransport.s`: 1,478 including `yboot_yzero` at `2,048-B` stride `[+2032..+2047]`; `generic.s + route.s`: 12,981 including 16x `tbld_p1`, `tbld_fe1`, `tbld_o2_fe1`, unified `tbld_sq`, `Z4096` `zero16384`, 32x `ovf_scan` (`HB_OVF = 42`),
`A(X)<2^250`-filtered 171-bit `xemit_ovf`, `psel_global` w/ `0x800000` clamp, `REQPUT_P4` `+6144`, and 4-strip `OVF_IH`; template subtotal `84,588` insns = `338,352 B`) plus all 64 generic role/PE bindings (199 insns = 796 B each; 15 additional generic role/PE bindings = `11,940 B` beyond the base template): 69/69
exit 0, exact byte match `350,292 B` per endpoint, zero unassembled deltas. The default Python experiment
verifies all 7 input kernel SHA-256 digests, all 5 expanded template SHA-256 digests, and all 64
materialized generic role/PE binding SHA-256 digests and counts against `encoding-audit.json` without
invoking LLVM inside the credential-free container.
