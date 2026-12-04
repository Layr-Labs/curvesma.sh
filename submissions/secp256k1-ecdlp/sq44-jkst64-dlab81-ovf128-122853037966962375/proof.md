# 44-insn `SQ_TBL`, `JK12` `ST64B` Multi-Latch, Exact Real-Error 81-Pair `D_LAB_SYM`, Tight `PHIN_OVF`, and Branch-on-Carry `P1_3WIN`/`FS` on secp256k1 (122.853037966962375)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and fresh
algorithm coins, this cold classical algorithm recovers `x` with probability at
least `0.39` (`Q = O => x = 0`) at expected classical work at most
`2^122.853037966962375` reference units (`C = 1,000` scalar AArch64 instructions per
unit), exact rational `time_log2 = 982824303735699/8000000000000` (`122.853037966962375`).
This is `0.006669235693348` bits (`6.67 mbit`) below `122.859707202655723`, the board's current
best (`f539a346`, `soispoke`, accepted; `13.56 mbit` below `17d21b9b`, `122.866599048255750`,
`15.45 mbit` below `e748b237`, `122.868483523093331`, `16.90 mbit` below `cc40df81`, `122.869935918200991`,
`21.25 mbit` below `1cb4e426`, `122.874281431042152`, `32.29 mbit` below `e52fb5f3`, `122.885319192516393`,
`44.02 mbit` below `8f3df51a`, `122.897053444563165`, `60.29 mbit` below `4ba1c1a0`, `122.913322309625779`,
and `160.39 mbit` below `9eedf288`, `123.013427197172411`). Every claim here rests on the files of this package.

Building directly on `f539a346` (45-insn `SQ_TBL`, `BHR` `BLK3F_FUSED`, exact 9-pair `D_LAB_SYM`, `G_EXP = 56`
schedule, `MX = 12` shared-latch `JK12`, 3x `LKP6_PAIR` `FWD12_ONE`, 12x 1-EiB zero-latch `P1_W2`,
36-`FAM` `T_LATCH` + 48-B `H_LATCH` `STP`, single-pool global Phase-0 mining with per-chain independent
`b_(g,b)`, `N_POOLS = 2^15`, `E = (C, B, B, B)`, `hh_cold` `ldp [sp]` reload, `PHIN_OVF` `DEFWLT`, 4-strip
L2/Schmidt `HH_INLINE` `HB = 43`, `BT1` word-4 `ROWSG`, `(101, 101, 54)` `P1_3WIN`, and direct lock-free
`G -> H` `CASP`), the `-6.67 mbit` gain over `f539a346` comes from seven coordinated scalar AArch64 kernel
and algebraic improvements, all implemented in the shipped kernels and priced in exact rationals in `certificate.py`:
- **44-insn `SQ_TBL` via split `SQ_0`/`SQ_1` + `ST64B` 3-latch fusion (`-1.0000` insn/inc = `-1.69 mbit`, `leaf.s`, `route.s:tbld_sq`, `fabric.md` Section 3.4):**
  splitting global `SQ_01` into global `SQ_0` (`[0x3800..., 0x3a00...)`, words `0..3` = `T_0[a]`, word `4` = `SQ_T1_BASE = 0x3a00_0000_0000_0000`) and global `SQ_1` (`[0x3a00..., 0x3c00...)`, words `0..3` = `T_1[b]`, word `4` = `0`) with three 64-bit route latches `(latch_sq0, latch_sq1, latch_sq2)`. Changing `adds x28,x12,x14` to `adds x16,x12,x14` allows a single `st64b x12,[x1]` at `SQ_T0_BASE` to latch `(x12, x14, x16) = (a_lo, b_lo, s_lo)` atomically, deleting `str x14,[x15]`, while `ld64b x16,[x13]` loads `T_0[a]` into `x16..x19` and `SQ_T1_BASE` into `x20` for `orr x15,x20,x15,lsl #6; ld64b x20,[x15]`. All three global squaring tables `SQ_0`, `SQ_1`, `SQ_2` share one unified deterministic branch-on-carry builder `tbld_sq` (`<= 36 + (57/4)*n` insns, `x4 = word4_const`).
- **`JK12` `ST64B` multi-latch fusion (`-5/12` insn/inc = `-0.71 mbit`, `leaf.s`, `fabric.md` Section 3.4):**
  replacing the 8 scalar `str` latch stores per `Y` in `KLKA3E`/`KLKA3F`/`KLKA3` with 3 `FEAT_LS64` `st64b x22,[x25]/[x26]` writes to `T_APERTURE` `FAM in {24, 27, 30}` (consuming words `(2, 6, 7) = (x24, x28, x29)` for `E`/`G` and words `(6, 7) = (x28, x29)` for `F`, issued before `ld64b x16,[x25]` in `KLKA3F`), with zero extra RAM or build cost.
- **Branch-on-carry `P1_3WIN` `W +- V` via exact `Y <-> -Y` involution (`-1.0000` expected insn/inc = `-1.69 mbit`, `leaf.s`, `success.md` Section 7.6):**
  replacing `csel/sub` + `csel/add` (4 insns) with `b.hs 7f; sub x28,x28,x4; 7:` and `b.lo 8f; add x0,x0,x4; 8:`
  (2 min / 4 max insns; 0 static code growth). Outside `E_wv` (`P_EWV = 2*D_WLT + 36*C0/(r-1) <= 2^-23.4754`),
  `W(-Y) = W(Y) = w in [0, p)` and `V(-Y) = p - V(Y) = p - v in (0, p)` satisfy `1[w < v] + 1[w - v >= C0] <= 1`
  and `1[w + v >= 2^256] + 1[w + v < p] <= 1` identically, proving expected `<= 3 + P_EWV` insns/inc by marginal
  uniformity of `Y` (with worst-case `4` kept in `W_DET_MAX` and Row 21 `DEFJ`).
- **Branch-on-borrow `C1BSPLIT_BDAY` `FS` + Phase-0 `A(X) < 2^250` (`k = 6`) filter (`-1.64 mbit` net, `leaf.s`, `route.s:xemit_ovf`, `success.md` Section 7.6, `selected-x.md`):**
  replacing `csel; subs; b.hs 9f` (3 insns) in `FS` with `b.hs 9f; subs \a,\a,x4; b.hs 9f` executes `1` insn
  whenever `A(Y) >= A_(2q+1)` (`-2` insns/pair = `-1` insn/inc) and `3` insns otherwise. In Phase 0,
  `xemit_ovf` filters `A[255:250] == 0` (`tst x12, #0xfc00000000000000; b.ne 2f`, `7` skip / `+11` emit insns,
  emitting 171 contiguous bits `A[249:79]`) at 8x `NBATCH_MINE = 235,600,000 * 256` (`CNM = 5.79 TB/G`,
  `E_MINE <= 2^118.385504`). Exact Weil/Jacobi/Polya-Vinogradov bounds on `E: y^2 = x^3 + 7` establish
  `|N([0, 2^250)) - 2^250| <= 7*SQRT_P_UP*B_1 + 2`, proving both the Phase-0 Cauchy-Schwarz lower bound
  (`P_FAIL_ALL_POOLS <= 2^-44.1894`, `P_MINE_CAPS <= 2^-45.4834`) and `P(A(Y) < A_(2q+1)) <= P_A_SMALL_HI <= 2^-6 + 2^-115`,
  while `P_BAD_X` (`<= 2^-148.1773`) and `P_X_ORBIT_ALL_POOLS` (`<= 2^-203.0037`) apply the unfiltered factor
  `LAM_UNFILT = S_MINE_TOT^2 * P_BUCKET_MAX` to the final relation-constrained pair (`selected-x.md`).
  Combined expected `BWD_INC = BWD_INC_MAX - 2 + P_EWV + P_A_SMALL_HI = 655.7135` insns/inc (down from `659.1146`;
  `BWD_INC_MIN = 62851/96`, `BWD_INC_MAX = 63139/96`).
- **Non-canonical `[0, 2^256)` 16x-unrolled branch-on-carry `tbld_p1` (`-0.26 mbit`, `route.s:tbld_p1`, `success.md` Section 7.6):**
  stepping `s, t in [0, 2^256)` by `ds, dt < p` without `+ C0` (signed stride `±64` enforcing `ds + dt <= p`,
  guaranteeing `k_s + k_t <= n_inner + 2` wraps per segment with zero double-wrap) and using the 2-insn fast
  reduction `adds x8, x8, x7; b.lo` lowers `TBLDP1_ROW` from `131/8 = 16.375` to **`7247/512 = 14.1543`**
  (`TBLDP1_FIX = 24`; `P1_3WIN` accepts `[0, 2^256)` rows identically with unchanged `x2 <= 2`, `x0 <= 3` carry
  bounds). Rare word-0 carry propagations (`+3` insns) are bounded unconditionally via Phase-0 pair linearity
  in Row 8 (`E_P1_CARRY <= 2^104.3756`, plus worst-case `+ 3*P1_ROWS_TOT` in `W_DET_MAX`).
- **Exact real-error cancellation in `_kt`/`_table9` + 81-pair `(t_1, i_1, t_2, i_2)` `D_LAB_SYM` (`-0.48 mbit`, `success.md` Section 7.7):**
  tracking real errors `R - approx (mod 2^64)` before flooring once at the end cancels `c_1*e_0` identically in `B = P_3 - P_1`, couples `t_3 = t_1 - b` (`b in {0, 1}`) in `H`, cancels `P_1` and `c_2*e_1` identically in `C = -(P_2 + P_3)`, and gives exact `+1` shift on `i = 2` (`mvn`). Averaging over all `81` colliding `(t_1, i_1, t_2, i_2)` pairs yields **`D_LAB_SYM <= 2^-11.3237`** (dominating every single-leaf `D_LAB_SINGLE(t) <= 2^-11.4369` by `c_dlab81_ge_single`), shrinks `NWIN` from `2,532` to `1,116` (`D_WJ <= 2^-52.8758`), and tightens `PAIRM_L2` to `1.014464 * 2^-131`.
- **Tight `K_CORR = 128` `PHIN_OVF` reserve with same-slice + outside-slice bounds (`-0.18 mbit`, `success.md` Section 7.7):**
  replacing the 1-record exclusion `LA*KB(88)*_OVF_CORRUPT = 2^-9.03` in `_OVF_R_EXTRA` with a `K_CORR = 128`-slot per-home tolerance (reserving `K_CORR` slots in `CAP_H` and `_OVF_CRES = C(K_CORR, 2) + K_CORR*(K_CLN - 1 + K_DEF) + CAND_CAP // 32` slots in `CAND_CAP` with `K_CLN = 64`, `K_DEF = 2^26`, `g_def`, and explicit bounds on all five `R_corrupt`-involving pair categories including untouched same-slice records `U_slice_clean U U_slice_def` and `U_out`) shrinks `_OVF_R_EXTRA` from `2^-9.0315` to **`2^-14.1925`** without modifying `spx` or `LO_RUN`.

Inherited pillars (all verified in full by this package's proofs, certificate, and kernels):
- **`BHR` `BLK3F_FUSED` and `G_EXP = 56` schedule (`f539a346`):**
  `SQ_2` word-4 `#0x100000`, `xframe` dual `SQ` base load with `LS` `C0` at `e_11+128`, `BHR` `BLK3F_FUSED` (`-64` at `e+328`),
  and `G_EXP = 56`, `Q1GD = 15.872T` (`max(Q1G) = 617,239,301` in 5 active archive banks of `1,024`).
- **`MX = 12` shared-latch `JK12`, 3x `LKP6_PAIR` `FWD12_ONE`, 12x 1-EiB zero-latch `P1_W2`, 36-`FAM` `T_LATCH` `STP`, 12-entry `keys` (`17d21b9b`):**
  `512`-B `E/G/F` rows (`64-PiB` banks, `R = 47`, `3` `ST64B` multi-latches/`Y` + `_NL` reuse),
  `256`-B `FWD` rows (`64-PiB`, `R = 48`, `FWD_INC = 5089/96 = 53.0104`, `T_LOADS_INC = 95/6 = 15.8333`),
  `36`-`FAM` decode map with `288-B` `T_LATCH` + `48-B` `H_LATCH` at `0x0c00...`, `24 x 8-TiB` `P1_W01` at
  `0x0900...`, `12 x 1-EiB` zero-latch `P1_W2` at `{1,2,4,5,6,7,8,9,a,b,c,e} << 60`, `12`-entry `keys`
  (`KEY_INC = 1517/12 = 126.4167`, `PJ_MEAN = 167/216`, CFG mean `2359/18`), and `96`-msg `3,072`-B Phase-4 replies.
- **Single-pool global Phase-0 mining with per-chain independent `b_(g,b)`, `N_POOLS = 2^15`, branch-on-carry builders, and `E = (C, B, B, B)` (from `e748b237`):**
  all `NODES = 2^58` generators mine into one global pool (`NBATCH_MINE = 235,600,000 * 256` chains/G, fresh
  i.i.d. `b_(g,b) in [0, r)` in 96-B `CNM` slots at `2048 TiB + 96*b`, `E_MINE <= 2^118.385504`) via `A(X) < 2^250`-filtered 171-bit
  contiguous `xemit_ovf` (`7` skip / `+11` emit insns/pt) and single-collector open-addressed
  `psel_global` (`2^21`-slot `CH_TBL` & `A_TBL` in controller `EB`, `PSEL_STATIC_CEILING <= PSEL_POOL = 2^48`,
  `TKT_CAP = 2^22`, `K_NEED_MINE = 196,608`, `MU_POOL_LO = 201,540.39`, `POIS_LT_K < 2^-87.80`,
  `P_FAIL_ALL_POOLS <= 2^-44.1894`, `P_MINE_CAPS <= 2^-45.4834`, `P_BAD_X <= 2^-148.1773`); rank-5 `GF(1024)`
  fiber partition (`R_POOL = 32`, `N_POOLS = 2^15`); signed-stride (`±64`) branch-on-carry
  builders `tbld_p1` (`24 + (7247/512)*n` + `E_P1_CARRY`) and unified `tbld_sq` (`<= 36 + (57/4)*n` for `SQ_0`/`SQ_1`/`SQ_2`);
  and `E = (C, B, B, B)` (`WH = 93`, `WL = 140`, `NWIN = 1,116`, `D_LAB_SYM <= 2^-11.3237`).
- **Local MMIO `T_LATCH` + `H_LATCH` `STP`, `BWDPK10` cleanup, and `hh_cold` `[sp]` reload (from `cc40df81` & `1cb4e426`):**
  `T_LATCH` fuses adjacent `FAM` latch pairs via `STP` in `P1_3WIN`, `BG`/`BHR`'s `BLK3F_FUSED`, and `FWD12_ONE`;
  one-time owner boot `yboot_yzero` (`2^76 + 2^51` insns inside `COLD_EXPLICIT_BOUND << 2^114`) backs
  `hh_cold`'s `ldp x18, x19, [sp]` (`H_HIT_DELTA = 6`, `_OVF_PER_REC_MAX = 14.125`); 48-byte `H_LATCH`
  gives `EMIT = 5`; Row 21 `DEFWLT` uses `PHIN_OVF`.
0. **Exact L2 + Stepanov-Schmidt character-sum bounds (`D_LAB_SYM`, `PAIRM_L2`) & 4-strip `HH_INLINE` (`HB = 43`, `256 TiB/H`, `lemmas.md` Section 5):**
   on secp256k1, `p == 1 (mod 3)` and `(-7)^((p-1)/3) != 1 (mod p)` (`c_no_root_x3p7`), so
   `x^3 + 7 = 0` has zero roots in `F_p`, giving `m(v) = 1 + chi(v^3 + 7)` identically on `F_p` and
   guaranteeing that `F_delta(v) = (v^3 + 7)((v + delta)^3 + 7)` is squarefree of degree 6 in
   `F_p_bar[v]` for every `delta != 0`. Partitioning `R_M` into three integer-slope triangles gives
   the elementary 2D Fourier L1-norm bound `||1_{R_M}^hat||_1 <= 6 * B_1^2` (`B_1 = 180 > ln p + 2`).
   Together with Schmidt's elementary mixed character-sum bound (Schmidt 1976, Springer LNM 536,
   Ch. II Thms 2C/2G):
   - Each Lemma R boundary strip is a single cyclic interval in `M*x mod p`; averaging over all 81 exact
     `(t_1, i_1, t_2, i_2)` union widths yields `D_LAB_SYM = (1/(27*(r-1))) * sum sum b_i + D_LAB_HW_ERR <= 2^-11.3237` (`D_LAB_HW_ERR < 2^-97.3`, dominating every single-leaf `D_LAB_SINGLE(t) <= 2^-11.4369`).
   - Independent distinct-batch 131-bit bucket collisions satisfy `PAIRM_L2 < 1.01447 * 2^-131`
     (`F_4 = 1037/1024`, Term II+III `< 2^-149.3`, boundary split `2*(3*D_WJ + D_LAB_SYM)*KB_C131`;
     uniform slice-isolated `PHIN_OVF` with `_OVF_R_EXTRA <= 2^-14.1925` pulls out of both Row 17 `_WMAIN` and `OVF_CHAIN_VISITS`).
   - `HH_INLINE` uses **`HB = 43` (`256 TiB/H`, 4-strip `~p[61:19]` via `x4 = 0x3000_ffff_ffff_ffe0`)**,
     keeping `ZERO_INIT` at `272 TiB/H`, `OVF_IH = 10` checking both top bits `p[63:62]`
     (`tst x12, #0xc000000000000000; b.ne`, Row 19 charges `4 * ELIST * 10`), and `HH_OVF` at
     `~p[61:21]` (`lsr #18`, `HB_OVF = 41`, 4 siblings).
1. **`BT1` word-4 `ROWSG` fusion (`leaf.s`, `secp_fe.s:tbldf_bt1`):**
   `BT1` (`FAM = 35`, built by `tbldf_bt1` at `10 + 42*n` insns) stores
   `word 4 = umulh((d[63:13] << 13), C0)` in `+32..39 B` alongside words `0..3` = `frac_e`.
   `BLK3F_FUSED` (used in both `BG` and `BHR`, `14` hot insns, zero `LD64B` register overlap)
   reads `BT0 -> BT2 -> BT1` so `x16 = word 4` survives untouched through `A4` directly into 100%-checked `ROWSG`
   (`E0R = [0, 1 + 2^-18]`, `lemmas.md` Section 4.1).
2. **Per-pool `P1_3WIN` `(101, 101, 54)` with twelve 1-EiB zero-latch `P1_W2` apertures (`leaf.s`, `fabric.md` Section 2.3):**
   `P1_W0` (`R = 37`, 2D `2^27 x 2^10`) and bit-inverted `P1_W1` (`R = 37`, `bic x16, x16, x5, lsr #21`)
   are `8 TiB/bank` inside `P1_W01_APERTURE` (`0x0900...`, `FAM 0..23`), while the twelve `54`-bit
   zero-latch `P1_W2` banks (`1 EiB` each, `bfi x17, x0, #6, #54`) sit at twelve disjoint 1-EiB
   apertures `{0x1, 0x2, 0x4, 0x5, 0x6, 0x7, 0x8, 0x9, 0xa, 0xb, 0xc, 0xe} << 60`, with `SQ_T0`/`SQ_T1`/`SQ_T2`
   at `0x3800...` / `0x3a00...` / `0x3c00...` (`SQ_T0_BASE`, `SQ_T2_BASE` loaded via `ldp x1, x0, [x29, #48]`, `SQ_T1_BASE` in `SQ_0` word 4) and `REQ_64B` at
   `0xd100_0000_0000_0000` (`< 15 EiB`).
3. **Global `W = 115` `SQ_TBL` & direct lock-free `G -> H` `CASP` (`8f3df51a`, `4ba1c1a0`):**
   global `W = 115` polarized 3-table squaring `SQ_TBL` (`44` insns using base-A64 `MSUB`, split `SQ_0`/`SQ_1`/`SQ_2` with `SQ_0` word-4 `SQ_T1_BASE`, `SQ_2` word-4 `#0x100000`, `ST64B` 3-latch fusion at `SQ_T0_BASE`, and `xframe` dual base load;
   `SQ_MADD_BAD < 2^-31.83`, `SQ_ADC_BAD < 2^-63.41`, `D_WLT <= 2^-24.4754`, `D_M = 3,732`),
   direct lock-free `G -> H` `CASP` (`EMIT = 5`, 48-byte `H_LATCH` `STP`, bit-0 ordinary `w2` tag,
   `LDADD #32`/`STADD #-32` bounce-back, 16x-unrolled `ovf_scan` at `OVF_SCAN_REC = 65/8`, Phase-0
   `xemit_ovf`/`ovf_scan_p0`/`hh_ovf_clr` leaving `HH_INLINE` untouched), 36 per-`FAM` table latches +
   `latch_sq0`/`latch_sq1`/`latch_sq2`, `576`-B `EB` + `sp = Y_VIEW` in `keys` + `PHP1..11` (`KEY_INC = 1517/12`,
   `PJ_MEAN = 167/216`), and 8x-unrolled `fwd`/`bwd` (`FWD_INC = 5089/96`, expected `BWD_INC = 655.7135`, `BWD_INC_MAX = 63139/96`).

All work across every processor is charged: cold initialization, Phase-0 `X`-pair mining, table
construction across all `N_T` shared banks (including global `SQ_0`, `SQ_1`, `SQ_2`, `BT0`, `BT1`, and
per-pool `P1 (101, 101, 54)` / `E` / `G` / `F` / `FWD`) and private tables, explicit `N_T`-wide
table-build completion barrier, coins, arithmetic, direct `CASP` emissions, group-end `ovf_scan`,
candidate verification, explicit scalar memory-fabric services (`MSG = 256`, `GEN_MUL = 912,688`),
serialized generic wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^116.5966` units (included in `E_run`), advice is zero, and peak reserved
memory across all nodes, archive banks, shared table banks, and fabric switches is
`680,880,122,611,491,715,114,765,368,750,013,300,263,840` bytes (`<= 2^138.966453 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132712294188578665751352417350016840932`,
  `p_gate = K_GATE / 2^128 <= 0.390006380258350`.
- Opened-run success lower bound: `lo_run >= 0.999983640630`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.177253` instructions (`<= 2^124.211469`
  units, `<= 35.6656` insns per full-horizon leaf at `Q1GD = 15,872,000,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.818823` instructions
  (`<= 2^122.853037966962375` units).

## 1. Lineage and Credits

This submission builds directly on **`f539a346`** (`soispoke`, `122.859707202655723`, 45-insn `SQ_TBL`,
`BHR` `BLK3F_FUSED`, exact 9-pair `D_LAB_SYM`, and `G_EXP = 56` schedule), **`17d21b9b`** (`soispoke`, `122.866599048255750`, `MX = 12`
shared-latch `JK12`, 3x `LKP6_PAIR` `FWD12_ONE`, 12x 1-EiB `P1_W2`, and 36-`FAM` `T_LATCH` `STP`),
**`e748b237`** (`soispoke`, `122.868483523093331`, single-pool
global Phase-0 mining with per-chain fresh `b_(g,b)`, `N_POOLS = 2^15`, deterministic branch-on-carry
builders, and `E = (C, B, B, B)`), **`cc40df81`** (`soispoke`, `122.869935918200991`, `T_LATCH` +
`H_LATCH` local MMIO `STP`, `BWDPK10` cleanup, and `hh_cold` `[sp]` reload), **`1cb4e426`** (`soispoke`,
`122.874281431042152`, 48-byte `H_LATCH` `STP` + `PHIN_OVF` `DEFWLT`), **`e52fb5f3`** (`soispoke`,
`122.885319192516393`, 4-strip L2/Schmidt `HH_INLINE` `HB = 43` + `BT1` word-4 `ROWSG` + `(101, 101, 54)`
`P1_3WIN` 1-EiB zero-latch), **`8f3df51a`** (`soispoke`, `122.897053444563165`, global `W = 115`
polarized 3-table squaring `SQ_TBL` + `tbld_sq01`/`tbld_sq2`), **`4ba1c1a0`** (`soispoke`,
`122.913322309625779`, direct lock-free `G -> H` `CASP` + 16x `ovf_scan` + 32 per-`FAM` latches +
`BT FAM=(30,31)` + checked `ROWSG` + 8x `fwd`/`bwd`), and **`9eedf288`** (`soispoke`, `123.013427197172411`,
`FAM`-in-address sub-apertures, global `BT`, per-pool `P1`, 3-window two-class Eisenstein `B`/`C`, and
integrated zero-synthesis builder-to-reader round-trip), which built on **`d3525e89`** (`aburan28`,
`123.036075999253819`), **`33d00789`** (`soispoke`, `123.037576339062319`), **`a8c8101e`** (`trgarrett`,
`123.133907809987990`), **`8cc64cb7`** (`bradcush`, `123.138763687151084`), **`8fff60c5`** (`GoForceX`,
`123.148512898914260`), **`838b03f3`** (`soispoke`, `123.149554`), **`283cdacf`** (`soispoke`,
`123.186563709484764`), and **`4e2d5241`** (`DeanMojo`, uniform 64-bit flat analytical address space
`[0, 2^64)` per processor). Public status and earlier scores do not serve as mathematical premises.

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
5. **Shared read-only table banks (`P1_W01_APERTURE`, `T_APERTURE`, `SQ_T0`, `SQ_T1`, `SQ_T2`, `P1_W2_AP_0..11`) and 36 per-`FAM` / `SQ` route latches (`fabric.md` Section 2.3, Section 3.4):**
   `P1_W01_APERTURE` (`[0x0900..., 0x0900_c000...)`, `FAM 0..23`) and `T_APERTURE`
   (`[0xf000..., 0xfa00...)` `FAM 24..33` 64-PiB + `[0xfc00..., 2^64)` `FAM 34..35` 128-PiB) hold 36
   private 64-bit route latches `latch[0..35]` (`288 B/G`, also addressable at `T_LATCH` `0x0c00...0040`, with
   single-copy-atomic `ST64B` multi-latch updates at `T_APERTURE` `FAM in {24, 27, 30}`);
   `[0x3800..., 0x3a00...)` (`SQ_T0`), `[0x3a00..., 0x3c00...)` (`SQ_T1`), and `[0x3c00..., 0x4000...)` (`SQ_T2`) hold dedicated latches
   `latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`, updated atomically by `st64b x12,[x1]` at `SQ_T0_BASE`, all in `FABRIC_BYTES`); and the twelve zero-latch `P1_W2` banks
   (`1 EiB` each) map directly to 1-EiB slots `{0x1, 0x2, 0x4, 0x5, 0x6, 0x7, 0x8, 0x9, 0xa, 0xb, 0xc, 0xe} << 60`.
   There are `N_T = 14,507,202,573,499,076,910,120,960` (`2^83.5850`) passive table banks (`N_T_BT = 2^65`
   128-PiB `BT`, `N_T_64P = 7 * 2^56` 64-PiB `E/G/F/FWD`, `N_T_W0 = N_T_W1 = 12 * 2^79` 8-TiB `P1`,
   `N_T_W2 = 393,216` 1-EiB `P1_W2`, `N_T_SQ0 = 2^64` 128-PiB `SQ_0`, `N_T_SQ1 = 2^64` 128-PiB `SQ_1`, and `N_T_SQ2 = 2^64` 256-PiB `SQ_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`2*tbldk`/`tbld_p1`/`tbld_sq`/`tbld(x4=6)`/`tbldf`/`tbldf_bt1`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and `T_BUILD_BARRIER`. As in `e748b237`/`cc40df81`, reads are
   priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond
   the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; non-RAM decode aliases `POOLREG`,
`YVIEW`, `P1_W01_APERTURE`, `H_LATCH` (48 B), `T_LATCH` (288 B), `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_APERTURE`, `SQ_T0_APERTURE`, `SQ_T1_APERTURE`, `SQ_T2_APERTURE`, and `P1_W2_AP_0..11` are checked
pairwise disjoint and disjoint from every backed region by `c_service_decode`). Each role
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

**G**: 1,100,409,448,077,511,584 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `BT2_26_PRIV` | `0x0` | `0x100000000` | 4,294,967,296 |
| `YR` | `0x200000000000` | `0x210000000000` | 1,099,511,627,776 |
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `YQ_YVIEW` | `0x27ffffffffc0` | `0x281080000000` | 70,866,960,448 |
| `EB` | `0x2a0000000000` | `0x2a2000000000` | 137,438,953,472 |
| `CN` | `0x540000000000` | `0x3efdf3b000000` | 1,015,808,000,000,000 |
| `CNM` | `0x8000000000000` | `0x800a883a60000` | 723,763,200,000 |
| `F_W0_PRIV` | `0x800000000000000` | `0x840000000000000` | 18,014,398,509,481,984 |
| `FWD_W0_PRIV` | `0x880000000000000` | `0x8a0000000000000` | 9,007,199,254,740,992 |
| `G_BATCH_META` | `0xd000000000000000` | `0xd001ced6d54ec320` | 508,897,073,742,624 |
| `REQ_CURSOR_MONITOR` | `0xd0fffffffffff800` | `0xd100000000000000` | 2,048 |
| `REQ_64B` | `0xd100000000000000` | `0xdfe0000000000040` | 1,071,856,711,314,178,112 |

**H**: 2,199,573,035,507,712 charged bytes per endpoint (`2^50.9661 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_INLINE` | `0x3000000000000000` | `0x3001000000000000` | 281,474,976,710,656 |
| `H_OVF_CUR` | `0x3200000000000000` | `0x3200000000001000` | 4,096 |
| `R2_OVERFLOW` | `0x3400000000000000` | `0x3404000000000000` | 1,125,899,906,842,624 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4000c08000105000` | 211,655,989,415,936 |
| `HH_OVF` | `0x4200000000000000` | `0x4200100000000000` | 17,592,186,044,416 |
| `NX_OVF` | `0xffa0000000000000` | `0xffa2000000000000` | 562,949,953,421,312 |

**T**: Global 128-PiB `BT` bank (`FAM in {34, 35}`): `144,115,188,097,875,968 B` (`T_BYTES`);
compact 64-PiB `E`/`G`/`F`/`FWD` bank (`FAM in 24..33`): `72,057,594,059,948,032 B` (`T_64P_BYTES`);
`P1` W0 & W1 8-TiB bank (`FAM in 0..23`): `8,796,115,042,304 B` (`T_W0_BYTES = T_W1_BYTES`);
`P1` W2 1-EiB bank (`P1_W2_AP_0..11`): `1,152,921,504,628,867,072 B` (`T_W2_BYTES`);
global `SQ_0` 128-PiB bank (`[0x3800..., 0x3a00...)`): `144,115,188,097,875,968 B` (`T_SQ0_BYTES`);
global `SQ_1` 128-PiB bank (`[0x3a00..., 0x3c00...)`): `144,115,188,097,875,968 B` (`T_SQ1_BYTES`);
global `SQ_2` 256-PiB bank (`[0x3c00..., 0x4000...)`): `288,230,376,173,731,840 B` (`T_SQ2_BYTES`).
All 36 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0_MEM_REGIONS`, `T_SQ1_MEM_REGIONS`, `T_SQ2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^58`
archive banks `B`, `N_T_BT = 2^65`, `N_T_64P = 504,403,158,265,495,552`, `N_T_W0 = 12 * 2^79`,
`N_T_W1 = 12 * 2^79`, `N_T_W2 = 393,216`, `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`
(`N_T = 14,507,202,573,499,076,910,120,960`).
Total peak memory is `680,880,122,611,491,715,114,765,368,750,013,300,263,840` bytes (`<= 2^138.966453 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^138.9661 B`; total `T` memory is `2^126.7553 B`, `FABRIC_BYTES = 2^108.3881 B`).

## 3. Three-Window Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Three-Window Decompositions (`SQ_TBL`, `BT`, `P1`, `E`/`G`, `F`/`fwd`)

All five decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 288 real secp256k1 leaves (`4 Y x 12 X x 6` leaves):
0. **`SQ_TBL` (`kernels/leaf.s`, 44 instructions; runs once per incidence in `P1_3WIN`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` into `z = c + 2^26*a + 2^141*b` (`c = z[25:0] < 2^26`,
   `a = z[140:26] < 2^115`, `b = z[255:141] < 2^115`, `s = a + b < 2^116`):
   - Computes `adds x16, x12, x14; adc x30, x13, x15`, loads `(SQ_T0_BASE, SQ_T2_BASE)` via `ldp x1, x0, [x29, #48]` from `xframe` (`e+368..376`), and issues one `st64b x12, [x1]` at `SQ_T0_BASE` to update `(latch_sq0, latch_sq1, latch_sq2) = (x12, x14, x16)` atomically.
   - Reads `T_0[a]` via `ld64b x16, [x13]` from `SQ_T0 [0x3800..., 0x3a00...)`, loading `T_0[a]` into `x16..x19` and word `4` = `SQ_T1_BASE = 0x3a00_0000_0000_0000` into `x20`; forms `orr x15, x20, x15, lsl #6` and reads `T_1[b]` into `x20..x23` via `ld64b x20, [x15]` from `SQ_T1 [0x3a00..., 0x3c00...)`, accumulating `T_0[a] + T_1[b]` into `(x0, x2, x5, x6, x20)`.
   - Reads `T_2[s]` via one 64-B `LD64B` from `SQ_T2 [0x3c00..., 0x4000...)`, loading word 4 = `#0x100000`
     (written by `tbld_sq` `x4 = #0x100000`) into `x16`, and accumulates `adc x20, x20, x16`.
   - Adds `2*c*z` (`mul`/`umulh` + 3 `madd`s) into `(x20, x6, x5, x2, x0)` (`x20 <= 2^27 + 2 + 2^20`), then
     folds `delta = x20*C0 - c^2` (`mul x20, x20, x4; msub x20, x12, x12, x20`, unconditionally `0 < delta < 2^60`)
     into `(x2, x0)` via `adds/adc`.
1. **`BLK3F_FUSED` (`kernels/leaf.s`, 14 hot insns) + `ROWSG` (`6` hot insns):**
   decomposes `w = (a, q, c, d)` into `(115, 115, 26)` in order `BT0 -> BT2 -> BT1`:
   - Computes `BT1` address `bic x10, x7, \d, lsr #7` (`FAM = 35`, `x7 = 0xffffffffffffffc0`),
     toggles `eor x8, x10, #0x0200000000000000` (`FAM = 34`), fuses both `BT0/BT1` latch writes via
     `stp \q, \c, [x12]` (`x12 = T_LATCH + 8*34`, live from `P1_3WIN` in `BG` and loaded together with
     `x7 = -64` via `ldp x12, x7, [x3, #128]` in `BHR`), and reads `BT0 -> BT2 -> BT1`, leaving
     `x16 = BT1` word 4 = `umulh((d[63:13] << 13), C0)` untouched for checked `ROWSG` (`adds \a, \a, x16; b.lo 9f; ...`).
2. **`P1_3WIN` (`kernels/leaf.s`):**
   loads `T_LATCH + 8*34` (`x12`), `-64` (`x13`), `T_LATCH + 8*fam_p1(j, 0)` (`x14`), and three bases (`x15..x17`,
   `W1` pre-masked with `(2^37 - 1) << 6`, `W2 = P1_W2_AP_LO[j]`) via one `ld64b x12, [x29]` from
   `e+320..376`, fuses both `P1` W0/W1 route latches via `stp x2, x6, [x14]`, and keeps `x12` live
   across `P1_3WIN` (using dead `x26` as high carry in `QJ`/`RA4`) into `BLK3F_FUSED`:
   - Window 0 (`R = 37` 2D rows `2^27 x 2^10`, `8 TiB/bank`, `P1_W01_APERTURE`): `extr x1, x5, x0, #54; bfi x15, x1, #6, #37; stp x2, x6, [x14]; ld64b x22, [x15]`.
   - Window 1 (`R = 37` bit-inverted physical rows `~x5[63:27]`, `8 TiB/bank`, `P1_W01_APERTURE`): `bic x16, x16, x5, lsr #21; ld64b x18, [x16]`.
   - Window 2 (`54`-bit single `1-EiB` bank at `P1_W2_AP_LO[j]`, zero latch store): `bfi x17, x0, #6, #54; ld64b x18, [x17]`.
   Carry counters `x2 <= 2` (`c3`: `w = 3`) and `x0 <= 3` (`bc`: `w = 4`) are verified in `bank_checks.py`.
3. **`E`, `G` `(86, 85, 85)` and `F`, `fwd` `(45, 89, 89)` (`JK12`, `FWD12_ONE`, `OFFS3_86`, `OFF3FF`):**
   36 per-`FAM` route latches `latch[0..35]` keep every `Y`-dependent bank latched across interleaved
   table passes. `JK12` latches `E`/`G`/`F` (`FAM 24..31`, 64-PiB, `R = 47`, `512-B` rows) once per `Y`
   for `X_0..5` and reuses those latched banks at `+256` bytes via zero-latch `KLKA3E_NL`/`KLKA3F_NL`/`KLKA3_NL`
   for `X_6..11`. `FWD12_ONE` fuses `FAM_FWD = (32, 33)` (`64-PiB`, `R = 48`, `256-B` rows) via
   `stp x23, x28, [x29, #320]` (`x29 = 0x0c00_0000_0000_0000` hoisted in `fwd`) and executes three
   `LKP6_PAIR` / `LKP6_PAIR_OFF 64/128` blocks (zero `LK1` calls, zero X-base adds, shared 2-bit jump
   pointers at `[e_0+128]`, `[e_4+144]`, `[e_8+128]`). `OFFS3_86` (19 insns) and `OFF3FF` (31 insns,
   sharing `extr` between `F` and `FWD`) reduce `YR_WORDS_NEW` from `71` to **`69`** insns/Y.
4. **Two-class Eisenstein `K'` pick (`eisr3`, 43 insns):**
   classes `B` (54 cells) and `C` (48 cells), `KSEL_BUILD = 1,044,480`, verified cell-by-cell in
   `certificate.py` and `table_check.py`.

### 3.2 Direct Lock-Free `G -> H` `CASP`, `ovf_scan`, and Direct `H <-> G` Protocol

- **171-bit `(26, 19, 20, 20)` labels and bit-0 ordinary `w2` tag:** `d1 = L_hat(v)[63:20]` (44b),
  `d2 = L_hat(u)[63:20]` (44b), `p[63:19] = H_hat(u)[63:19]` (45b; `~p[61:19]` indexes 43-bit
  `HH_INLINE` merging four horizontal strips `p[63:62] in {0, 1, 2, 3}`, and `~p[61:21]` indexes 41-bit
  `HH_OVF`), `q[63:26] = H_hat(v)[63:26]` (38b). `keys` sets **bit 0** of `x2` (`orr x2, x2, #1`)
  so `(w2, w3)` is strictly nonzero even at `g = 0, k = 1` while preserving bit 63 = bit 35 of `k - 1`;
  `reqh` extracts `c, m` via `ubfx` and packs `[1, H_lo, H_hi, w2, w3, reply_va]` (advancing `reply_va` by
  `3,072 = 12 * 256` bytes via `REQPUT_P4`) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
  `REQ_64B` (`0xd100...`) and `sendh` reads `(H_lo, H_hi, reply_va)` exclusively from `REQ_64B` to return
  all `96` 32-byte messages (`3,072` B) for the `MX = 12` `X_j` values.
- **48-byte `H_LATCH` `STP` + `EM_NL` (`leaf.s`) and 16x-unrolled `ovf_scan` (`route.s`):**
  hot `CASP` emission takes `EMIT = 5` insns/leaf (`stp` into 48-B `H_LATCH` at `0x0c00...` + `bic/casp/cbnz/stp`);
  hoisted cold `CASP` hit takes `+H_HIT_DELTA = 6` insns normal (`+7` saturated, using hoisted
  `x1 = H_OVF_CUR`, `x21 = H_OVF_BUF_END`, and `ldp x18, x19, [sp]` zero-reload backed by one-time
  `yboot_yzero` with `LDADD #32`, `cbhs`, and `movn x0, #31; stadd x0, [x1]` bounce-back preventing
  64-bit wrap). End-of-group 16x-unrolled `ovf_scan` uses `FEAT_CMPBR` `cbhi x20, x12` (`x20 = 1 << 26`)
  at `OVF_SCAN_REC = 65/8 = 8.125` insns/rec marginal (`OVF_SCAN_GRP = 180`), checking `HH_INLINE[~p[61:19]]`
  (`OVF_IH = 10` verifies both top bits `p[63:62]` via `tst x12, #0xc000000000000000; b.ne`) and chaining
  into `HH_OVF[~p[61:21]]` (`OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`).
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^250` (`tst x12, #0xfc00000000000000; b.ne 2f`, `XEMIT_SKIP = 7` insns/pt) and emits 171 contiguous bits `A[249:79]` (`+10` hot / `+11` sat = `XEMIT_EMIT_EXTRA = 11` insns on `S_MINE_EMIT = ceil(S_MINE_TOT * P_A_SMALL_HI)` surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead) into `R2_OVERFLOW` (`HH_INLINE` untouched);
  `ovf_scan_p0` (`OVF_P0_REC = 6`) scans `HH_OVF` only; `pfilt` (`<= 49` insns), callback-safe `ptick`
  (loop state in `x19..x29` with `x20` as output cursor, preserving full 88-bit home IDs -> 90-bit return routes `(H_lo, (2 << 24) | H_hi)`,
  `PF_CAND = 287`), and single-collector `psel_global` (open-addressed `2^21`-slot `CH_TBL` & `A_TBL` hash tables in controller `EB`,
  deterministic worst-case ceiling `PSEL_STATIC_CEILING = 158,330,504,871,936 <= PSEL_POOL = 2^48`) select `K_NEED_MINE = 6 * N_POOLS = 196,608`
  globally chain-disjoint, distinct-`A` pairs from `<= TKT_CAP = 2^22` tickets (`NBATCH_MINE = 235,600,000 * 256 = 60,313,600,000`,
  `E_MINE <= 2^118.385504`, `POIS_LT_K < 2^-87.80`, `P_FAIL_ALL_POOLS <= 2^-44.1894`, `P_MINE_CAPS <= 2^-45.4834`, `P_BAD_X <= 2^-154.1772`);
  `hh_ovf_clr` (`HH_OVF_CLR_REC = 6`) + `yhome_reset` (`H_RESET_INIT = 20`) restore clean state before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 108*CH`
  (`MX = 12`, checked `ROWSG`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.8064`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (4 Ys = 48 inc, 0 fixups; 8x unroll + `FWD12_ONE` 3x `LKP6_PAIR`) | `2,563` | `2,563` (`FWD_INC = 5089/96`) | `0` |
| `bwd` (4 Ys = 48 inc, 0 fixups; 44-insn `SQ_TBL`, `JK12` `ST64B`, `Y <-> -Y` `P1_3WIN`, `FS`) | `[31,452, 31,596]` | `BWD_INC_EXP = 655.7135` (`BWD_INC_MAX = 63139/96`) | `>= 0` |
| `keys` (4 Ys = 48 inc, 288 leaves, 0 hits) | `<= 6,957` | `<= 6,957` (worst-case `JPATH`; exact CFG mean `2359/18`/inc = `KEY_INC(1517/12) + 6*167/216`, `KEY_FIX = 25`) | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_NL` hot `CASP` emission | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` hoisted `CASP`-hit overflow delta (`ldp [sp]`, normal / sat) | `6` / `7` | `H_HIT_DELTA = 6` (`+1` sat in `W_DET_MAX`) | `0` |
| `ovf_scan` marginal (64 vs 128 recs, 16x `cbhi`) | `65/8` (`8.125`) | `OVF_SCAN_REC = 65/8` (`OVF_SCAN_GRP = 180`) | `0` |
| `ovf_chain` visit / `p`-check / emit / `OVF_IH` | `<= 8 / 3 / 7 / 10` | `OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`, `OVF_INL_HIT = 10` | `0` |
| Phase-0 `A(X)<2^250` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` / `hh_ovf_clr` (per rec) | `6 / 6` | `OVF_P0_REC = 6` / `HH_OVF_CLR_REC = 6` | `0` |
| `zero16384` pass (512 `DC ZVA`, 1 MiB) | `1,026` | `ZERO_PASS = 1,026` | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^21`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^22`) | `<= 158,330,504,871,936` (static) | `PSEL_POOL = 2^48` (`281,474,976,710,656`) | `+123,144,471,838,720` |
| `OFFS3_86` / `OFF3FF` / `OFFS3_86` (`Y` table words) | `19 / 31 / 19` | `YR_WORDS_NEW = 69` (`YR_BLK = 62,315`) | `0` |
| `2 * tbldk` bank of `n` 512-B rows (`E`, `G`, `F`, stride `#512`) | `8,536 + 1,490 n` | `8,536 + 1,490 n` | `0` |
| `tbld_p1` 16x non-canonical `[0, 2^256)` (`±64` stride, `ds+dt<=p`) | `<= 24 + (7247/512) n + 3*w0c` | `24 + (7247/512) n` + `E_P1_CARRY` | `>= 0` |
| `tbld_sq` 8x branch-on-carry 2nd-order finite-diff (`SQ_0`/`SQ_1`/`SQ_2`) | `<= 36 + (57/4) n` | `36 + (57/4) n` | `0` |
| `tbld` (`fwd`, 6v, 256-B) / `tbldf` (`BT0`/`BT2`) / `tbldf_bt1` (`BT1`) | `72 + 120 n`; `4 + 52 n`; `10 + 42 n` | `72 + 120 n`; `4 + 52 n`; `10 + 42 n` | `0`; `0`; `0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `381,656 + 262,144 = 643,800 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+404,776 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `BT0` (`FAM = 34`) | global (1 copy) | `115` (`R = 51`) | 64 | 128 PiB | `tbldf`: 52 | `2^64` |
| `BT1` (`FAM = 35`, inv + word 4) | global (1 copy) | `115` (`R = 51`, inv) | 64 | 128 PiB | `tbldf_bt1`: 42 | `2^64` |
| `BT` W2 (`BT2_26_PRIV`) | private `[0, 4 GiB)` | `26` (`2^13` x `2^13`) | 64 | 4 GiB | `tbldf`: 52 | private |
| `SQ_0` (`SQ_T0` `[0x3800..., 0x3a00...)`, word 4 = `SQ_T1_BASE`) | global (1 copy) | `115` (`R = 51`, bank `a[63:0]`) | 64 | 128 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_1` (`SQ_T1` `[0x3a00..., 0x3c00...)`, word 4 = `0`) | global (1 copy) | `115` (`R = 51`, bank `b[63:0]`) | 64 | 128 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_2` (`SQ_T2` `[0x3c00..., 0x4000...)`, word 4 = `#0x100000`) | global (1 copy) | `116` (`R = 52`, bank `s[63:0]`) | 64 | 256 PiB | `tbld_sq`: `57/4` | `2^64` |
| `P1` W0 (12 x `X_j`, `FAM 0,2..22`) | per-pool (`2^15`) | `101` (`R = 37`, 2D `2^27 x 2^10`) | 64 | 8 TiB | `tbld_p1`: `7247/512` | `12 * 2^79` |
| `P1` W1 (12 x `X_j`, `FAM 1,3..23`) | per-pool (`2^15`) | `101` (`R = 37`, inv rows) | 64 | 8 TiB | `tbld_p1`: `7247/512` | `12 * 2^79` |
| `P1` W2 (12 x `X_j`, `P1_W2_AP_0..11`) | per-pool (`2^15`) | `54` (`R = 54`, 0-latch) | 64 | 1 EiB | `tbld_p1`: `7247/512` | `12 * 2^15` |
| `E`, `G` (`FAM 24..29`) | per-pool (`2^15`) | `86, 85, 85` (`R = 47`) | 512 | 64 PiB | `2 * tbldk`: 1,490 | `2 * 2^55` |
| `F` W1, W2 (`FAM 30..31`) | per-pool (`2^15`) | `89, 89` (`R = 47`; W0 16-PiB priv) | 512 | 64 PiB | `2 * tbldk`: 1,490 | `2^58` |
| `fwd` W1, W2 (`FAM 32..33`) | per-pool (`2^15`) | `89, 89` (`R = 48`; W0 8-PiB priv) | 256 | 64 PiB | `tbld` (6v): 120 | `2^57` |

Total endpoints: `N_T_BT = 2^65`, `N_T_64P = 504,403,158,265,495,552` (`7 * 2^56`), `N_T_W0 = 12 * 2^79`,
`N_T_W1 = 12 * 2^79`, `N_T_W2 = 393,216`, `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`,
`N_T = 14,507,202,573,499,076,910,120,960` (`2^83.5850`). All 36 `FAM` ids plus the 12 zero-latch
`P1_W2` banks and global `SQ_0`/`SQ_1`/`SQ_2` map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`,
`fabric.md` Section 1).

**Frame words.** `ENTRY_X = 18 + 14 + 8 = 40` (Row 7) covers the per-`X_j` `T_LATCH` pointers
(`e+320 = T_LATCH + 8*34`, `e+336 = T_LATCH + 8*fam_p1(j,0)`), `-64` at `e+328`, bases (`e+344`, `+352` with
bit-invert mask `(2^37 - 1) << 6`, `+360 = P1_W2_AP_LO[j]`, `+368 = SQ_T0_BASE`, `+376 = SQ_T2_BASE`), `C0` at
`e+128` (`j = 11`), plus the static `KFC` copy at `e+544..575` of each `576`-B `EB` entry (`t_entry` writes
both the table/latch words and the 4-word `KFC` copy in AArch64 assembly in `194` insns per 12 entries `<= 264` charged).
`OFFS3_86` and `OFF3FF` write the exact `Y`-frame words (`YFRAME_DOC`) verified over 200 random vectors.

**Aperture traffic (48 incidences = 4 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `BT` | 192 | 192 |
| `P1` | 96 | 144 |
| `SQ_0`/`SQ_1`/`SQ_2` | 48 | 144 |
| `E`, `G`, `F` (in `JK`) | 12 | 256 |
| `fwd` | 8 | 24 |
| all | 356 | 760 |

That is `95/6 = 15.8333` aperture `LD64B` and `356` route-latch store events (`208` scalar/LS64 store
instructions: `96` `BT` `STP` + `48` `P1` `STP` + `48` `SQ` `ST64B` + `12` `JK` `ST64B` + `4` `fwd` `STP`
over 48 inc, plus 2 private `BT2_26_PRIV` loads/inc). Over the full horizon the apertures serve at most
`2^130.4208` `LD64B`. Remainder tables `FWD_REM = (0, 636, 1273, 1908, 2545, 3180, 3817, 4452)` and
`BWD_REM = (0, 7895, 15787, 23679, 31571, 39463, 47355, 55247)` match the executed 1- through 9-`Y`
runs to the exact instruction. A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.025` bit per unit of `k`.

**Branch-on-carry build and barrier.** `tbld_p1` and `tbld_sq` use
signed-stride (`x4`/`x3 in {+64, -64}`) branch-on-carry loops:
- For `tbld_p1` (non-canonical `[0, 2^256)` 16x-unrolled): each inner segment of length `L = 16*inner16` (`L = 1,024` for 2D `P1` W0 with `outer = 2^27`;
  `L = n`, `outer = 1` for 1D `P1` W1/W2) advances `v_{t+1} = v_t + d` (adding `C0` on 256-bit wrap, keeping `v_t in [0, 2^256)` with zero double-wrap).
  Choosing forward (`+64`) if `d0 + d1 <= p` else backward (`-64`, replacing `(d0, d1)` by `(p - d0, p - d1)`)
  guarantees `d0 + d1 <= p`, so `(k_s + k_t)*p <= 2*(2^256 - 1) + L*p < (L + 3)*p => k_s + k_t <= L + 2` wraps per segment,
  each wrap taking the 2-insn fast path `adds x8, x8, x7; b.lo` (`I_base <= 24 + (7247/512)*n` for every production
  shape `outer == 1` or `inner16 == 64`), plus rare `+3`-insn word-0 carry propagations bounded unconditionally across
  all Phase-0 birthday pairs by `E_P1_CARRY <= 2^104.3756` in Row 8 (`+ 3*P1_ROWS_TOT` in `W_DET_MAX`, `success.md` Section 7.6).
- For unified `tbld_sq` (`SQ_0` with `x4 = SQ_T1_BASE`, `SQ_1` with `x4 = 0`, `SQ_2` with `x4 = #0x100000`): the exact second differences `step2_i = 2*K_i*2^128 mod p` (`i in {0, 1, 2}`,
  bit lengths `181`, `188`, `73`) satisfy `n * step2_i < 2^239 << p`, so each first difference `d_t` wraps at
  most **once** across an entire bank (`<= 1` cold `b.lo` branch). Choosing forward (`+64`) if `2 * sum d_t >= (n - 1)*p` else backward (`-64`) guarantees
  `>= floor((n - 1)/2)` value wraps (`<= floor(n/2) + 1` non-wraps, plus `<= 1` difference wrap), yielding
  `<= 36 + (57/4)*n` insns deterministically for all `SQ_0`, `SQ_1`, and `SQ_2` banks.
- `table_check.py` verifies `tbldk` (stride `#512` filling both halves of 512-B rows), `tbld_p1`, and `tbld_sq`
  (both forward `+64` and backward `-64` strides across `SQ_0`/`SQ_1`/`SQ_2`, exact wraparound `v + d == p` and `d + step2 == p`,
  edge-max inputs, and high bank `2^64 - 1`), `tbld` (`72 + 120*n` exact for `x4 = 6`, 256-B `FWD` rows),
  `tbldf`, and `tbldf_bt1` (verifying words `0..4` including `word 4 = umulh(d_hi, C0)` at `10 + 42*n` insns)
  inside bounded bank intervals on `T`'s 64-KiB `builder_stack`. `bank_checks.py` runs an integrated
  zero-synthesis builder-to-reader sparse-memory round-trip (`1 Y x 12 X = 72` leaves) with strict `P1_W2`
  1-EiB zero-latch isolation: every shared aperture row (including `BT1` word 4 via `tbldf_bt1`, 512-B `E/G/F`
  via `2*tbldk`, 256-B `FWD` via `tbld(x4=6)`, `P1_W2` via `tbld_p1`, and `SQ_0`/`SQ_1`/`SQ_2` via `tbld_sq`) and private row
  accessed by `fwd`/`bwd`/`keys` is populated solely by executing the AArch64 builders with explicit
  write-provenance checks, all `72/72` EC labels match, and negative controls confirm immediate rejection
  on perturbed `BT1` word 4, omitted zero stores, stripped-`FAM` seed pointers, missing `BT`/`SQ_0` banks,
  illegal `ST64B` multi-latch targets, and missing private words. Rows 8 and 9 charge all builds (`2^124.7011` total, including `P1` at `2^124.4081`
  = `0.1146%` of `E_run` plus `E_P1_CARRY <= 2^104.3756`, global `SQ_0 + SQ_1 + SQ_2` at `2^120.8329`, `E/G/F/FWD` at `2^115.9531`, global `BT` at
  `2^121.5546`, `BT2_PRIV_BUILD` at `2^89.8074`, `NODES * XTBLD_PRIV` at `2^113.6529`, `N_T * T_NODE` at
  `2^108.1406`, and `T_BUILD_BARRIER = 2^95.5008`).

## 4. Complete 27-Row Expected Work Accounting

All 27 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(56/32))`, `Q1GD = 15,872,000,000,000`, `MX = 12`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, twelve `RESOLVE_RESERVE = 2^21`, twelve `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 44,815,217,623,843,968,110,191,930`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`), `ksel` derivation (`KSEL_BUILD = 1,044,480`) | `114.4263` | `0.0001%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `112.4577` | `0.0000%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 12`, `A(X)<2^250` filter, `K_NEED_MINE = 196,608`, `TKT_CAP = 2^22`, per-chain `b_(g,b)`, 96-B `CNM`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = 2^48`) | `118.3856` | `0.0018%` |
| 5 | Phase 1-3 coin scalars | `99.4366` | `0.0000%` |
| 6 | Selected `X` setup (`MX = 12`) | `78.5850` | `0.0000%` |
| 7 | `EB` entry `X` & headers (`576`-B `EB`, 12/Y, `ENTRY_X = 40`) | `88.9069` | `0.0000%` |
| 8 | Table construction: private `F`/`fwd` W0 (`XTBLD_PRIV`), shared `E`/`G`/`F` (512-B)/`P1 (101,101,54)` (`tbld_p1` 16x + `E_P1_CARRY`)/`fwd` (256-B)/`SQ_0`/`SQ_1`/`SQ_2` (`tbld_sq`), `N_T * T_NODE`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `124.5290` | `0.1246%` |
| 9 | Global `BT0` (`tbldf`) + `BT1` (`tbldf_bt1`) banks + private `BT2_26_PRIV` (`T_BUILD_BT`) | `121.5546` | `0.0159%` |
| 10 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `0.0000%` |
| 11 | Single startup home zeroing: `HH_INLINE` (`256 TiB`) + `HH_OVF` (`16 TiB`) = `272 TiB/H` (`DC ZVA`) | `126.0903` | `0.3678%` |
| 12 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `0.0000%` |
| 13 | Leaf generation + Y staging/transport + batch msg extra (`FWD_INC=5089/96`, `BWD_INC=655.7135`, `KEY_INC=1517/12`) | `134.1026` | `94.9509%` |
| 14 | Fixup extra work (100% checked `ROWSG`, `RW = 8`) | `107.6086` | `0.0000%` |
| 15 | Key canonicalization branch paths (`PJ_MEAN = 167/216 + ...`) | `126.6629` | `0.5469%` |
| 16 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3560` | `3.5370%` |
| 17 | Direct-home 16x `ovf_scan` + hoisted `hh_cold` overflows (`14.125`/rec, `PAIRM_L2` w/ tight `PHIN_OVF`) + `OVF_CHAIN_VISITS * 8` + `WGG_FIX` | `126.3539` | `0.4415%` |
| 18 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` | `85.2122` | `0.0000%` |
| 19 | `ovf_chain` `p[63:19]` checks (`OVF_VER = 3`) + `ovf_inl_hit` `p[63:62]` checks (`4*ELIST*10`) | `120.8752` | `0.0099%` |
| 20 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1)`) | `92.9506` | `0.0000%` |
| 21 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT` w/ `PHIN_OVF` `2*_WMAIN`, 4-sibling + `4*OVF_INL_HIT`, `D_M = 3,732`, `D_WLT <= 2^-24.4754`) | `117.8505` | `0.0012%` |
| 22 | Candidate resolution (`RESOLVE`: twelve pool `X`s, twelve `2^21` reserves) | `114.9815` | `0.0002%` |
| 23 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 12*REQ_RESERVE`, direct `H <-> G`, 96-msg 3,072-B reply) | `111.4863` | `0.0000%` |
| 24 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`) | `114.4395` | `0.0001%` |
| 25 | Global barriers (`MSG = 256`, `N_HOME = 2^88`) | `118.6732` | `0.0022%` |
| 26 | Phase control | `112.1257` | `0.0000%` |
| 27 | Final discrete-log output | `20.0000` | `0.0000%` |
| **Sum** | **`E_run`** | **`134.177253`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.818823`** | **`time_log2 <= 122.853037966962375`** |

## 5. Exact Three-Window Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates Lemmas E, F (`E0R = [0, 1 + 2^-18]` for `BT1` word-4 `ROWSG`), K (exact real-error cancellation `_kt_r`/`_table9`), R
(81-pair `(t_1, i_1, t_2, i_2)` averaged `D_LAB_SYM`), 4-strip `KB_C131`, and exact L2 + Stepanov-Schmidt `PAIRM_L2` directly on the
executed three-window pipeline (`E = (C, B, B, B)` using class `C` for `eisr(x_Y^4)` since
`3*(X2B - 1) + (X2C - 1) = 0.8917*2^128 < 2^128`, three `BT` roundings `<= 3/2 + 2^-180`, 171-bit
`(26, 19, 20, 20)` labels):
- `ERRH = [[-48, 44], [-40, 44], [-43, 43]]` (`WH = 93`; per-`(t, i)` `ERRH9`),
- `ERRL = [[-71, 68], [-47, 48], [-63, 61]]` (`WL = 140`; per-`(t, i)` `ERRL9`),
- `NWIN = 1,116`, `D_WJ <= 2^-52.8758`, `D_LAB_SYM <= 2^-11.3237` (`D_LAB_HW_ERR < 2^-97.3`, dominating every single-leaf `D_LAB_SINGLE(t) <= 2^-11.4369`,
  `success.md` Section 7.7), `KB_C131 / KB_BUCKET = 0.3756` (`c19c_c131`, coarse 131-bit same-`u`
  `c9_kb_131: <= 48 * KB_BUCKET < 96 * KB_BUCKET`, 7-shift `c_sib7_coarse`), and exact L2 + Schmidt
  `PAIRM_L2 < 1.01447 * 2^-131` (`F_4 = 1037/1024`, `_L2_TERM23 < 2^-149.3`, `c19c_l2`),
- Lemma V (`success.md` Section 7.4): all 11 unchecked drop sites (`7` in `WLT`, including exact
  `P1_3WIN` `c3: w = 3`, `bc: w = 4`, plus `SQ_TBL`'s 3 `madd` lines `SQ_MADD_BAD < 2^-31.83` and
  final `adc x2` wrap `SQ_ADC_BAD < 2^-63.41`; `ROWSG` is 100% checked), giving
  **`D_WLT <= 2^-24.4754`** and **`D_M = 3,732`**,
- Cap and defect tails at `Q1GD = 15,872,000,000,000` (`MX = 12`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `N_POOLS = 2^15`, `G = 45,000`, `G_EXP = 56`):
  `d_f <= 2^-50.8064`, `d_p2 <= 2^-23.7372`, `d_cl <= 2^-30.7672`, `d_rq <= 2^-21.2659`,
  `d_rl = 0`, `glob <= 2^-22.4866`, giving `lo_run >= 0.999983640630` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md` (`D_SITES`,
`E_FIX`, `D_YGEN`, 256-chain `yround` slack, `D_BATCH`, `d_f`, Lattice Lemma, Lemma R, `NWIN`,
4-strip `KB_C131`, coarse 131-bit `c9_kb_131`, Lemma K w/ `BT1` word 4, exact `keys` CFG `2359/18`,
`OVF_CHAIN_VISITS` and `DEFWLT` with `PHIN_OVF`, and Section 5 Hasse-Weil/Schmidt `D_LAB_SYM/2` + `PAIRM_L2`),
`selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all
69 LLVM 23.1.3 audit units (`encoding-audit.json`), `card44_init_n`/`fwd`/`bwd`/`keys` on 4 real
secp256k1 `Y`s x 12 mined `X`s (`288/288` exact EC leaf matches through 48-B `H_LATCH` `STP`), `SQ_TBL` carry drops (`c1..c4`),
the integrated zero-synthesis builder-to-reader round-trip (`72/72` exact EC leaves, including
512-B `2*tbldk`, 256-B `tbld(x4=6)`, `tbldf_bt1`, 12x 1-EiB `P1_W2`, and deterministic branch-on-carry `tbld_p1`/`tbld_sq`), 16x `ovf_scan` rejecting all three `p[63:62]`
mismatch patterns, single-pool Phase-0 171-bit `xemit_ovf -> ovf_scan_p0 -> hh_ovf_clr -> yhome_reset`, direct
`reqh`/`reqh0 -> dlvq -> sendh_from_req`/`sendh` (96-message 3,072-B Phase-4 reply), interleaved 2-sender `generic.s` `SWP` `INBOX_LOCK`
+ `LDAXR`/`WFE` monitor-wakeup verification, `yworker_once`, `pfilt`/`psel_global`/`ptick`, `fwd` (`n = 0..9`)
and `bwd` (`n = 1..9`), 6 adversarial boundary tests, `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`,
`ybank_sweep`, 5,000 bit-extraction vectors, 200 `OFFS3_86`/`OFF3FF` vectors, `table_check.py` (forward & backward strides),
`archive_check.py`, `math_checks.py` (incl. 600 random+corner exact `QG+KEC+KFC+NETS+LJ0C` vs `ERRH9`/`ERRL9`, rank-5 GF(1024) `& 31` fiber partition, `p_0 = 1009`, `p_s = 1039`, and `p_1 = 61` checks),
`numeric_check.py`, and 44 negative controls (incl. illegal `ST64B` multi-latch target rejection, `xemit_ovf` `A >= 2^250` filter rejection, `H_LATCH`/`T_LATCH`/`SQ_T0`/`SQ_T1`/`SQ_T2` OOB & zero-latch-`P1_W2` rejection, `yboot_yzero` header-only zeroing, and `hh_cold` `[sp]` poison rejection).

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(56/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^41`);
the maximum group has `617,239,301` chains, fitting 5 of 1,024 archive banks (`2^27` slots each).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`381,656` LLVM-assembled bytes + `262,144` analytic bytes
= `643,800 B <= 1,048,576 B`). The explicit `2^114` cold protocol allowance dominates
`COLD_EXPLICIT_BOUND` (covering all `2^88` homes, `N_T` table banks, `NODES` generators, one-time
owner `yboot_yzero` of `2^26` Buffer-A headers across `2^48` owners = `2^76 + 2^51` insns, and
`COLD_SCHEDULE`), with `KSEL_BUILD = 1,044,480` charged on top.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies with
`-triple=aarch64 -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 83,398 insns; `secp_fe.s`: 3,729 including `tbldf_bt1` and stride-512 `tbldk`;
`pointer_init.s`: 99; `ystage.s + ytransport.s`: 1,297 including `yboot_yzero`; `generic.s + route.s`: 3,906 including non-canonical 16x `tbld_p1`, unified `tbld_sq` (`SQ_0`/`SQ_1`/`SQ_2`),
`A(X)<2^250`-filtered 171-bit `xemit_ovf`, `psel_global`, `REQPUT_P4` `+3072`, and 4-strip `OVF_IH`) plus all 64 generic role/PE bindings (199 insns = 796 B each): 69/69
exit 0, exact byte match `381,656 B` per endpoint, zero unassembled deltas. The default Python experiment
verifies all 7 input kernel SHA-256 digests, all 5 expanded template SHA-256 digests, and all 64
materialized generic role/PE binding SHA-256 digests and counts against `encoding-audit.json` without
invoking LLVM inside the credential-free container.
