# `640`-B `EB` `BWDLM` `LD64B` Fusion, Bit-63 `H_HIT_DELTA = 5` VA Swap, and Aligned `SPLIT3_BODY` on secp256k1 (122.835737440402634)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and fresh
algorithm coins, this cold classical algorithm recovers `x` with probability at
least `0.39` (`Q = O => x = 0`) at expected classical work at most
`2^122.835737440402634` reference units (`C = 1,000` scalar AArch64 instructions per
unit), exact rational `time_log2 = 61417868720201317/500000000000000` (`122.835737440402634`).
Every claim here rests exclusively on the self-contained proofs, kernels, and exact-rational
certificate in the files of this package.

The concrete scalar AArch64 construction combines **`SQ_TBL` + `P1_3WIN` `LD64B` fusion (`-1` insn/inc)** with **`K = 6` sextic/quartic polynomial batch inversion (`2` sextic products `Q_0, Q_1` per `Y`)**, lazy split `K6_PREP_HI`/`K6_PREP_LO`, unchecked `R_PAIR` `madd`, `LD64B`-fused `SPLIT3_BODY` with unchecked 5-insn `FDX_U`, and direct-offset `C1BSPLIT_BDAY` (`FWD_INC = 2833/96 = 29.5104`,
`BWD_INC_MAX = 64427/96 = 671.1146`, expected `BWD_INC = 669.1302`), all implemented in the shipped kernels and priced in exact rationals in `certificate.py`:
- **`640`-B `EB` `BWDLM` `LD64B` fusion, bit-63 `H_HIT_DELTA = 5` slot `0x3`/`0x7` VA layout, and `x29 = 0x2200_0701_0000` `SPLIT3_BODY` base alignment:**
  each `EB` frame is `640` B (`30.00 GiB << 128 GiB`, `sb = 0x2a18_8000_0000`), placing `z_{2q}` at `[e_even+576..607]` (`[x3, #-256]` unchanged) and pre-seeding `e_even + 632 = e_even + 320`, so `BWDLM` (`6x/Y`) executes in 2 insns (`add x29, x3, #384; ld64b x8, [x29]`) and feeds `x15 = e_even + 320` directly into `SQ_TBL` (`ld64b x20, [x15]`, LS64-disjoint). Placing `P1_W2_AP[5]` at `0x3000...` and the `H` / `SQ_T0..2` slot at `0x7000...` (`HH_INLINE` at `0x7000...`, `H_OVF_CUR` at `0x7200...`, `SQ_T0/1/2` at `0x7400/7600/7800...`, and `R2_OVERFLOW` at `[0x7ffc_0000_0000_0000, 0x8000_0000_0000_0000)`) makes bit 63 an exact saturation sentinel on every returned `LDADD #32` cursor (`fabric.md` Section 2.1: at most `NODES - 1 = 2^58 - 1` other generators hold un-rolled-back overshoots on any `LDADD #32`, so every overshooting return `x18` satisfies `2^63 <= x18 <= 2^64 - 32` with bit 63 = `1`, followed by mandatory `STADD #-32` rollback in `Z / 2^64 Z`), with `x21 = #32` held live in `keys` so `EM_NL` `hh_cold` issues `ldadd x21, x18, [x1]; tbnz x18, #63, hdrop` (`6` insns normal vs `1` `stp` -> `H_HIT_DELTA = 5`, `_OVF_PER_REC_MAX = 13.125`). Aligning `K6_PREP` scratch at `x29 = 0x2200_0701_0000` (`[x29, #0..63] = (SHX1, SHX2)`, `[x29, #192] = T_LATCH + 256`, `[x29, #200..231] = EFGK6` save, `BWD_FIX = 30`) allows `SPLIT3_BODY` (`2x/Y`) to load `(SHX1, SHX2)` via a single `ld64b x8, [x29]`.
- **`SQ_TBL` + `P1_3WIN` `LD64B` fusion (`leaf.s`, `experiment.py:xframe_words`, `bank_checks.py:t_entry`):**
  reordering the 64-B `xframe` line at `[x29+0..56]` (`e+320..376`) to `[SQ_T0_BASE, SQ_T2_BASE, T_LATCH_BT0, -64, T_LATCH_P1(j), P1_W0, P1_W1|mask, P1_W2_AP_LO[j]]`, `SQ_TBL` replaces `ldp x1, x0, [x29, #48]` with `ld64b x20, [x29]` (still `44` insns, LS64-disjoint base registers `x29, x20, x1, x30`), keeping `x24 = T_LATCH_P1(j)` and `x25..x27 = (P1_W0, P1_W1|mask, P1_W2)` live across `SQ_TBL` into `P1_3WIN`. This deletes `ld64b x12, [x29]` from `P1_3WIN` (`166 -> 165` insns, saving `1` insn/inc = `12` insns/`Y`), while preserving `x24 = T_LATCH_P1(j)` across `P1_3WIN` into `BLK3F_FUSED` `stp \q, \c, [x24, #\o]` (`\o = 368 - 16*j` in `[192, 368]` for `j = 0..11`, addressing `T_LATCH_BT0` directly; `BHR` uses `ldp x24, x7, [x3, #144]` with `\o = 0`).
- **`K = 6` sextic forward pass `FWD12_ONE` (`leaf.s`, `secp_fe.s:WORDS`, `route.s:tbld`):**
  partitioning each pool's `MX = 12` selected `X_0..X_11` into two hexads `{0..5}` and `{6..11}`, precomputing the two monic
  sextic polynomials `Q_0(A) = prod_{i=0}^5 (A - A_i)` and `Q_1(A) = prod_{i=6}^{11} (A - A_i)` and six monic quartic
  cofactors `R_q(A) = Q_{floor(q/3)}(A) / P_q(A)` (`q = 0..5`, `P_q(A) = (A - A_{2q})(A - A_{2q+1})`) in 8-column
  256-B `FWD` (`(45, 89, 89)` windows of `A(Y)`, `W0` private `8 PiB`, `W1`/`W2` 64-PiB `FAM 32..33`, `tbld(x4=8)` = `92 + 160*n` insns),
  8-column 256-B `A2`, `A3` (`(86, 85, 85)` windows of `A(Y)^2, A(Y)^3`, `FAM 34..39`, `tbld(x4=8)`), and 2-column 64-B
  `A4`, `A5` (`(86, 85, 85)` windows of `A(Y)^4, A(Y)^5`, `FAM 40..45`, `tbld(x4=2)` = `26 + 40*n` insns). `FWD12_ONE` evaluates
  `Q_0(A(Y))` and `Q_1(A(Y))` via `2 * LKFOLD4` (exact 256-bit modular fold of `A^6` + 15 window terms, carry `<= 15 < 21 = FIX_LK7`)
  and performs only **2** Montgomery chain multiplications per `Y` (`354` insns/`Y` = `FWD_INC = 2833/96 = 29.5104`
  insns/inc, `FWD_FIX = 20`, `fwd(0) = 16`), storing `1,024-B` `Y_VIEW` frames (`130 GiB` `YQ_YVIEW`, archive
  `B_DATA`/`B_META` at `2^63` B = `8 EiB`).
- **48-`FAM` `T_LATCH` `64-B` `ST64B` multi-latch (`leaf.s`, `fabric.md` Section 2.3 & 3.4):**
  direct-home `T_APERTURE` map with **48** `FAM`s (`FAM 0..23` `P1_W01`, `FAM 24..33` `E/G/F/FWD`,
  `FAM 34..45` `A2/A3/A4/A5` in 12 disjoint 64-PiB apertures `K6_AP_A`/`K6_AP_B`/`K6_AP_C`, and `FAM 46..47` `BT0`/`BT1` at
  `[0xfc00..., 2^64)`), `384-B` `T_LATCH` (`0x0c00_0000_0000_0040 .. 0x01c0`), and
  64-byte-aligned `ST64B` writes to `T_LATCH + 8*fam` (`fam in {32, 40}`) that atomically write 8 contiguous 64-bit bank
  latches per instruction (`2` `ST64B` stores per `Y` in `FWD12_ONE` latching `FAM 32..45` and `1` `ST64B` store per `Y` in `K6_PREP_HI` latching `FAM 32..39`, retained across `K6_PREP_LO`).
- **Lazy split `K6_PREP_HI`/`K6_PREP_LO` with unchecked `R_PAIR` `madd`, `LD64B` `SPLIT3_BODY` `FDX_U`, and direct-offset `C1BSPLIT_BDAY` (`leaf.s`, `lemmas.md` Section 1.2, `success.md` Section 7.4):**
  unpacking `inv(Q_0)` and `inv(Q_1)` into the six quadratic pair inverses `inv(P_0)..inv(P_5)` via `inv(P_q) = inv(Q_{floor(q/3)}) * R_q(A(Y))`:
  `K6_PREP_HI` evaluates `(R_2, R_5)` and `(R_3, R_4)` using unchecked single-instruction `madd` folds (`c <= 9`, `-2^64` algebraic carry drop, `WLT[7] = (24, 10, 1)`), hands `(R_3, R_4)` directly in scalar registers into `SPLIT3_BODY` (which keeps `x29 = G34_SCRATCH` persistent across `PAIR7C_I`/`R_PAIR`/`SPLIT3_BODY`, loads paired `(inv(Q_h), R_c)` and `(SHX1, SHX2)` via single `LD64B` instructions, and folds all three `inv(P_q)` via 5-insn unchecked `FDX_U`, `-2^128` algebraic carry drop, `WLT[8] = (12, 2^66, 2)`), writes `inv(P_3), inv(P_4)` into private `EB` via `ST_P34`, hoists `x29 = G34_SCRATCH` across `LS` (`ldp x4, x29, [x3, #-64]`), `PAIR7C` (`x29 -> x7`), and `EFGK6` (`-2` insns/`Y`), loads `T_LATCH + 256` (`0x0c00_0000_0000_0140`, `FAM 32`) via `ldr x1, [x29, #192]` initialized once in `bwd` prologue (`-1` insn/`Y`), reuses `x1 = sp + 512` across `R_PAIR` -> `R_PAIR_REUSE` (`-1` insn/`Y`), and hands `inv(P_5)` in registers directly into `BWDPK01_P5`; after `P_5..P_3`, `K6_PREP_LO` loads `x29` from pre-seeded `e_5+128` (`ldr x29, [x3, #-64]`, `-1` insn/`Y`), evaluates `(R_0, R_1)` and `SPLIT3_BODY` (reusing `ST_P34` at `x3_P2` in private `EB` for `P_0, P_1` and handing `inv(P_2)` in registers directly into `BWDPK01_P5`). Inside `JK`, `KLKA3E` hoists `add x24, sp, #192` once across all four `E` groups so `KEB` issues `ld64b x0, [x24]` (`-3` insns/`Y`), and storing `E` in group order `(3, 2, 1, 0)` and `G` in group order `(2, 0, 1, 3)` in `tbldk` gives single-instruction `JK` entry (`sub x30, x3, #1088`), `E -> F` (`add x30, x30, #64`), and `F -> G` (`sub x30, x30, #2176`) transitions while leaving `x3 = e_11 + 192` intact. Each `C1BSPLIT_BDAY` spills `z_{2q}` directly at `[x3, #-256]` (`e_{2q}+576..607`, read together with `e_{2q}+632 = e_{2q}+320` by 2-insn `BWDLM` `add x29, x3, #384; ld64b x8, [x29]`). Total `BWD_INC_MAX = 64427/96 = 671.1146`
  insns/inc, `BWD_INC_MIN = 64139/96 = 668.1146`, `BWD_FIX = 30`, expected `BWD_INC = BWD_INC_MAX - 2 + P_EWV + P_A_SMALL_HI = 669.1302` insns/inc,
  `FIX_SITES_Y = (SHX=36, FDX=6, FS=6, BLK=2, RW=24)` (`FIX_BATCH = 74 * CH`), and exact divisor fiber bound `<= 36` on
  sextics `Q_h`, `<= 24` on quartics `R_q`, `<= 12` on quadratics `P_q` (`D_PAIR_INVERSE_CHAIN = 146*(C0 + 1)*L_CHAIN/(r - 1)`).
- **13-site first-drop Lemma V (`144`-mode `P1_3WIN`, `D_M = 38,007`, `D_WLT <= 2^-23.1169`) and exact unordered `1 * _WMAIN` `DEFWLT` (`success.md` Section 7.4, `lemmas.md` Section 4.3):**
  exact 3-value collapse of `c_bc*(-2^64) + c_FS/FA*(+-2^64)` yields `144` distinct `P1` modes per `(kappa, e_R, e_P)`; exact curve pole-order bounds `deg <= 13/25/63/75` across the four `(e_R, e_P)` regimes and unconditional same-`Y` non-constancy across all `X`-pair cases on `G_X` yield `D_M = 38,007`; and exact unordered defective-pair majorants `max(0, N_k + D_k - 1) - max(0, N_k - 1) <= D_k*N_k + C(D_k, 2)` and `C(O_B^tot, 2) - C(O_B^clean, 2) <= D_B*N_B + C(D_B, 2)` match `1 * _WMAIN` in `DEFWLT` directly.

Additional core components (all verified in full by this package's proofs, certificate, and kernels):
- **44-insn `SQ_TBL`, `JK12` `ST64B` multi-latch, real-error 81-pair `D_LAB_SYM`, tight `K_CORR = 128` `PHIN_OVF`, `Y <-> -Y` `P1_3WIN`, `A(X) < 2^250` `FS`, and 16x `tbld_p1`:**
  split global `SQ_0`/`SQ_1`/`SQ_2` with `ST64B` 3-latch fusion at `SQ_T0_BASE` (`<= 36 + (57/4)*n` unified `tbld_sq`),
  `JK12` 3x `ST64B` multi-latch fusion on `FAM in {24, 27, 30}`, branch-on-carry `P1_3WIN` `W +- V` (`<= 3 + P_EWV`, `P_EWV <= 2^-22.1169`),
  branch-on-borrow `C1BSPLIT_BDAY` `FS` + Phase-0 `A(X) < 2^250` filter (`P_A_SMALL_HI <= 2^-6 + 2^-115`, `P_BAD_X <= 2^-148.1773`,
  `P_X_ORBIT_ALL_POOLS <= 2^-203.0037`), non-canonical `[0, 2^256)` 16x `tbld_p1` (`7247/512` insns/row + `E_P1_CARRY <= 2^104.3756`),
  exact real-error cancellation `_kt_r`/`_table9` + 81-pair `D_LAB_SYM <= 2^-11.3237` (`NWIN = 1,116`, `PAIRM_L2 < 1.01447 * 2^-131`),
  and tight `K_CORR = 128`, `K_DEF = 2^27` `PHIN_OVF` reserve (`_OVF_R_EXTRA <= 2^-14.1006`).
- **`BHR` `BLK3F_FUSED`, `G_EXP = 56` schedule, `MX = 12` `JK12` & 12x 1-EiB `P1_W2`, single-pool Phase-0 mining, `E = (C, B, B, B)`, `hh_cold` `[sp]` reload:**
  `SQ_2` word-4 `#0x100000`, `xframe` fused `SQ_TBL`+`P1_3WIN` load with `LS` `(C0, G34_SCRATCH)` at `e_11+128..136`, `BHR` `BLK3F_FUSED` (`-64` at `e+344`),
  `G_EXP = 56`, `Q1GD = 15.872T` (`max(Q1G) = 617,239,301` in 5 active archive banks of `1,024`),
  `512`-B `E/G/F` rows (`64-PiB`, `R = 47`, `3` `ST64B` multi-latches/`Y` + `_NL` reuse),
  `24 x 8-TiB` `P1_W01` (`0x0900...`, `FAM 0..23`), `12 x 1-EiB` zero-latch `P1_W2` at `{1,2,4,5,6,3,8,9,a,b,c,e} << 60`,
  `12`-entry `keys` (`KEY_INC = 1517/12 = 126.4167`, `PJ_MEAN = 167/216`, CFG mean `2359/18`), `96`-msg `3,072`-B Phase-4 replies,
  single-pool global Phase-0 mining (`NBATCH_MINE = 235,600,000 * 256`, `CNM = 5.79 TB/G`, `E_MINE <= 2^118.385504`, `N_POOLS = 2^15`,
  `psel_global` `PSEL_STATIC_CEILING <= 2^48`, `K_NEED_MINE = 196,608`), `yboot_yzero` (`1,024-B` stride headers) backing `hh_cold`
  (`H_HIT_DELTA = 5`, `_OVF_PER_REC_MAX = 13.125`), and 48-B `H_LATCH` `STP` (`EMIT = 5`).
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
     uniform slice-isolated `PHIN_OVF` with `_OVF_R_EXTRA <= 2^-14.1006` pulls out of both Row 17 `_WMAIN` and `OVF_CHAIN_VISITS`).
   - `HH_INLINE` uses **`HB = 43` (`256 TiB/H`, 4-strip `~p[61:19]` via `x4 = 0x7000_ffff_ffff_ffe0`)**,
     keeping `ZERO_INIT` at `272 TiB/H`, `OVF_IH = 10` checking both top bits `p[63:62]`
     (`tst x12, #0xc000000000000000; b.ne`, Row 19 charges `4 * ELIST * 10`), and `HH_OVF` at
     `~p[61:21]` (`lsr #18`, `HB_OVF = 41`, 4 siblings).
1. **`BT1` word-4 `ROWSG` fusion (`leaf.s`, `secp_fe.s:tbldf_bt1`):**
   `BT1` (`FAM = 47`, built by `tbldf_bt1` at `10 + 42*n` insns) stores
   `word 4 = umulh((d[63:13] << 13), C0)` in `+32..39 B` alongside words `0..3` = `frac_e`.
   `BLK3F_FUSED` (used in both `BG` and `BHR`, `14` hot insns, zero `LD64B` register overlap)
   reads `BT0 -> BT2 -> BT1` so `x16 = word 4` survives untouched through `A4` directly into 100%-checked `ROWSG`
   (`E0R = [0, 1 + 2^-18]`, `lemmas.md` Section 4.1).
2. **Per-pool `P1_3WIN` `(101, 101, 54)` with twelve 1-EiB zero-latch `P1_W2` apertures (`leaf.s`, `fabric.md` Section 2.3):**
   `P1_W0` (`R = 37`, 2D `2^27 x 2^10`) and bit-inverted `P1_W1` (`R = 37`, `bic x26, x26, x5, lsr #21`)
   are `8 TiB/bank` inside `P1_W01_APERTURE` (`0x0900...`, `FAM 0..23`), while the twelve `54`-bit
   zero-latch `P1_W2` banks (`1 EiB` each, `bfi x27, x0, #6, #54`) sit at twelve disjoint 1-EiB
   apertures `{0x1, 0x2, 0x4, 0x5, 0x6, 0x3, 0x8, 0x9, 0xa, 0xb, 0xc, 0xe} << 60`, with `SQ_T0`/`SQ_T1`/`SQ_T2`
   at `0x7400...` / `0x7600...` / `0x7800...` (`SQ_T0_BASE`, `SQ_T2_BASE` loaded with `P1` bases via fused `ld64b x20, [x29]`, `SQ_T1_BASE` in `SQ_0` word 4) and `REQ_64B` at
   `0xd100_0000_0000_0000` (`< 15 EiB`).
3. **Global `W = 115` `SQ_TBL` & direct lock-free `G -> H` `CASP`:**
   global `W = 115` polarized 3-table squaring `SQ_TBL` (`44` insns using base-A64 `MSUB`, split `SQ_0`/`SQ_1`/`SQ_2` with `SQ_0` word-4 `SQ_T1_BASE`, `SQ_2` word-4 `#0x100000`, `ST64B` 3-latch fusion at `SQ_T0_BASE`, and `xframe` dual base load;
   `SQ_MADD_BAD < 2^-31.83`, `SQ_ADC_BAD < 2^-63.41`, `D_WLT <= 2^-23.1169`, `D_M = 38,007`),
   direct lock-free `G -> H` `CASP` (`EMIT = 5`, 48-byte `H_LATCH` `STP`, bit-0 ordinary `w2` tag,
   `LDADD #32`/`STADD #-32` bounce-back, 16x-unrolled `ovf_scan` at `OVF_SCAN_REC = 65/8`, Phase-0
   `xemit_ovf`/`ovf_scan_p0`/`hh_ovf_clr` leaving `HH_INLINE` untouched), 48 per-`FAM` table latches +
   `latch_sq0`/`latch_sq1`/`latch_sq2`, `640`-B `EB` + `sp = Y_VIEW` in `keys` + `PHP1..11` (`KEY_INC = 1517/12`,
   `PJ_MEAN = 167/216`), and 8x-unrolled `fwd`/`bwd` (`FWD_INC = 2833/96`, expected `BWD_INC = 669.1302`, `BWD_INC_MAX = 64427/96`).

All work across every processor is charged: cold initialization, Phase-0 `X`-pair mining, table
construction across all `N_T` shared banks (including global `SQ_0`, `SQ_1`, `SQ_2`, `BT0`, `BT1`, and
per-pool `P1 (101, 101, 54)` / `E` / `G` / `F` / `FWD` / `A2` / `A3` / `A4` / `A5`) and private tables, explicit `N_T`-wide
table-build completion barrier, coins, arithmetic, direct `CASP` emissions, group-end `ovf_scan`,
candidate verification, explicit scalar memory-fabric services (`MSG = 256`, `GEN_MUL = 912,688`),
serialized generic wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^116.5966` units (included in `E_run`), advice is zero, and peak reserved
memory across all nodes, archive banks, shared table banks, and fabric switches is
`680,881,455,084,692,844,706,260,648,911,596,951,882,656` bytes (`<= 2^138.966456 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132712623840994457672791057044395313282`,
  `p_gate = K_GATE / 2^128 <= 0.390007349019731`.
- Opened-run success lower bound: `lo_run >= 0.999981156714`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.159949` instructions (`<= 2^124.194165`
  units, `<= 35.2404` insns per full-horizon leaf at `Q1GD = 15,872,000,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.801522` instructions
  (`<= 2^122.835737440402634` units).

## 1. Lineage and Credits

This submission builds directly on **`4e9b681e`** (`soispoke`, `122.837317300177611`, `JK` `KEB` `x24` hoist + `E`(3,2,1,0)/`G`(2,0,1,3) traversal compaction and `K = 6` prep compaction), **`3c95b24e`** (`soispoke`, `122.838892723570985`, `SQ_TBL` + `P1_3WIN` `LD64B` fusion on reordered 64-B `xframe` preserving `x24 = T_LATCH_P1(j)` into `BLK3F_FUSED`), **`895a2a99`** (`soispoke`, `122.840609407922206`, unchecked `R_PAIR` `madd`, 5-insn `SPLIT3_BODY` `FDX_U`, 13-site 144-mode Lemma V, unordered `1 * _WMAIN` `DEFWLT`, and `K_DEF = 2^27` `PHIN_OVF`), **`66d877c4`** (`soispoke`, `122.842103033618066`, `K = 6` sextic/quartic polynomial batch inversion with 48-`FAM` `ST64B` `T_LATCH`, `1,024-B` `Y_VIEW`, lazy split `K6_PREP_HI`/`K6_PREP_LO`, `LD64B` `SPLIT3_BODY`, persistent `x29`, and direct-offset `C1BSPLIT_BDAY`), **`b339c3de`** (`soispoke`, `122.853037966962375`, 44-insn `SQ_TBL` with split `SQ_0`/`SQ_1` + `ST64B` 3-latch fusion, `JK12` `ST64B` multi-latch fusion, real-error 81-pair `D_LAB_SYM`, tight `K_CORR = 128` `PHIN_OVF`, `Y <-> -Y` `P1_3WIN`, `A(X) < 2^250` `FS`, and non-canonical 16x `tbld_p1`), **`f539a346`** (`soispoke`, `122.859707202655723`, 45-insn `SQ_TBL`,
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
4. **Heuristic / randomness premises:** uniform secp256k1 challenge `Q = [x]P` and independent fresh
   `RNDR` coins; finite experiments in `experiment.py` check assembly, LLVM digests, three-window
   arithmetic, exact EC labels, direct-home `CASP`/`ovf_scan`, all 6 adversarial boundary tests
   (including sequential `G1 -> G2` `CASP` winner/loser + `ovf_scan` resolution, `H_OVF_CUR`
   bounce-back, and `k = 1` vs `k = 2^35 + 1` bit-0 tag round-trips), interleaved 2-sender `generic.s`
   `INBOX_LOCK` mutual exclusion, table builds, and map disjointness, never production runtime or RTL.
5. **Shared read-only table banks (`P1_W01_APERTURE`, `T_APERTURE`, `K6_AP_A/B/C`, `SQ_T0`, `SQ_T1`, `SQ_T2`, `P1_W2_AP_0..11`) and 48 per-`FAM` / `SQ` route latches (`fabric.md` Section 2.3, Section 3.4):**
   `P1_W01_APERTURE` (`[0x0900..., 0x0900_c000...)`, `FAM 0..23`), `T_APERTURE` (`[0xf000..., 0xfa00...)` `FAM 24..33` 64-PiB +
   `[0xfc00..., 2^64)` `FAM 46..47` 128-PiB `BT0`/`BT1`), and the twelve 64-PiB `K = 6` apertures `K6_AP_A` (`[0x0100..., 0x0800...)`, `FAM 34..39, 43` `A2`/`A3`/`A5` W0),
   `K6_AP_B` (`[0x0a00..., 0x0c00...)`, `FAM 44..45` `A5` W1/W2), and `K6_AP_C` (`[0x0d00..., 0x1000...)`, `FAM 40..42` `A4`)
   hold 48 private 64-bit route latches `latch[0..47]` (`384 B/G`, also addressable at `T_LATCH` `0x0c00...0040..01c0`, with
   single-copy-atomic `ST64B` multi-latch updates at `T_APERTURE` `FAM in {24, 27, 30}` and at `T_LATCH + 8*fam` for `fam in {32, 40}`);
   `[0x7400..., 0x7600...)` (`SQ_T0`), `[0x7600..., 0x7800...)` (`SQ_T1`), and `[0x7800..., 0x7c00...)` (`SQ_T2`) hold dedicated latches
   `latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`, updated atomically by `st64b x12,[x20]` at `SQ_T0_BASE`, all in `FABRIC_BYTES`); and the twelve zero-latch `P1_W2` banks
   (`1 EiB` each) map directly to 1-EiB slots `{0x1, 0x2, 0x4, 0x5, 0x6, 0x3, 0x8, 0x9, 0xa, 0xb, 0xc, 0xe} << 60`.
   There are `N_T = 14,507,202,618,535,073,183,825,920` (`2^83.5850`) passive table banks (`N_T_BT = 2^65`
   128-PiB `BT`, `N_T_64P = 549,439,154,539,200,512` 64-PiB `E/G/F/FWD/A2/A3/A4/A5`, `N_T_W0 = N_T_W1 = 12 * 2^79` 8-TiB `P1`,
   `N_T_W2 = 393,216` 1-EiB `P1_W2`, `N_T_SQ0 = 2^64` 128-PiB `SQ_0`, `N_T_SQ1 = 2^64` 128-PiB `SQ_1`, and `N_T_SQ2 = 2^64` 256-PiB `SQ_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`2*tbldk`/`tbld_p1`/`tbld_sq`/`tbld(x4=8)`/`tbld(x4=2)`/`tbldf`/`tbldf_bt1`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and `T_BUILD_BARRIER`. As in `b339c3de`/`e748b237`, reads are
   priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond
   the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; non-RAM decode aliases `POOLREG`,
`YVIEW`, `P1_W01_APERTURE`, `H_LATCH` (48 B), `T_LATCH` (384 B), `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_APERTURE`, `K6_AP_A`, `K6_AP_B`, `K6_AP_C`, `SQ_T0_APERTURE`, `SQ_T1_APERTURE`, `SQ_T2_APERTURE`, and `P1_W2_AP_0..11` are checked
pairwise disjoint and disjoint from every backed region by `c_service_decode`, 39/39 intervals on `G`). Each role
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

**G**: 1,100,414,583,139,388,320 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `BT2_26_PRIV` | `0x0` | `0x100000000` | 4,294,967,296 |
| `YR` | `0x200000000000` | `0x210000000000` | 1,099,511,627,776 |
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `YQ_YVIEW` | `0x27ffffffffc0` | `0x282080000000` | 139,586,437,184 |
| `EB` | `0x2a0000000000` | `0x2a2000000000` | 137,438,953,472 |
| `CN` | `0x540000000000` | `0x3efdf3b000000` | 1,015,808,000,000,000 |
| `CNM` | `0x8000000000000` | `0x805441d300000` | 5,790,105,600,000 |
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
| `HH_INLINE` | `0x7000000000000000` | `0x7001000000000000` | 281,474,976,710,656 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `R2_OVERFLOW` | `0x7ffc000000000000` | `0x8000000000000000` | 1,125,899,906,842,624 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4000c08000105000` | 211,655,989,415,936 |
| `HH_OVF` | `0x4200000000000000` | `0x4200100000000000` | 17,592,186,044,416 |
| `NX_OVF` | `0xffa0000000000000` | `0xffa2000000000000` | 562,949,953,421,312 |

**T**: Global 128-PiB `BT` bank (`FAM in {46, 47}`): `144,115,188,097,875,968 B` (`T_BYTES`);
compact 64-PiB `E`/`G`/`F`/`FWD`/`A2`/`A3`/`A4`/`A5` bank (`FAM in 24..45`): `72,057,594,059,948,032 B` (`T_64P_BYTES`);
`P1` W0 & W1 8-TiB bank (`FAM in 0..23`): `8,796,115,042,304 B` (`T_W0_BYTES = T_W1_BYTES`);
`P1` W2 1-EiB bank (`P1_W2_AP_0..11`): `1,152,921,504,628,867,072 B` (`T_W2_BYTES`);
global `SQ_0` 128-PiB bank (`[0x7400..., 0x7600...)`): `144,115,188,097,875,968 B` (`T_SQ0_BYTES`);
global `SQ_1` 128-PiB bank (`[0x7600..., 0x7800...)`): `144,115,188,097,875,968 B` (`T_SQ1_BYTES`);
global `SQ_2` 256-PiB bank (`[0x7800..., 0x7c00...)`): `288,230,376,173,731,840 B` (`T_SQ2_BYTES`).
All 48 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0_MEM_REGIONS`, `T_SQ1_MEM_REGIONS`, `T_SQ2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^58`
archive banks `B`, `N_T_BT = 2^65`, `N_T_64P = 549,439,154,539,200,512`, `N_T_W0 = 12 * 2^79`,
`N_T_W1 = 12 * 2^79`, `N_T_W2 = 393,216`, `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`
(`N_T = 14,507,202,618,535,073,183,825,920`).
Total peak memory is `680,881,455,084,692,844,706,260,648,911,596,951,882,656` bytes (`<= 2^138.966456 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^138.9661 B`; total `T` memory is `2^126.7553 B`, `FABRIC_BYTES = 2^108.3881 B`).

## 3. Three-Window Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Three-Window Decompositions (`SQ_TBL`, `BT`, `P1`, `E`/`G`, `F`/`FWD`/`A2..A5`)

All five decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 288 real secp256k1 leaves (`4 Y x 12 X x 6` leaves):
0. **`SQ_TBL` (`kernels/leaf.s`, 44 instructions; runs once per incidence in `P1_3WIN`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` into `z = c + 2^26*a + 2^141*b` (`c = z[25:0] < 2^26`,
   `a = z[140:26] < 2^115`, `b = z[255:141] < 2^115`, `s = a + b < 2^116`):
   - Computes `adds x16, x12, x14; adc x30, x13, x28`, loads the entire 64-B `xframe` line at `[x29+0..56]` (`e+320..376`) via one `ld64b x20, [\q]` (`\q = x29` on odd `j`, `\q = x15` loaded by `BWDLM` on even `j`) (`x20 = SQ_T0_BASE`, `x21 = SQ_T2_BASE`, `x22 = T_LATCH + 8*46`, `x23 = -64`, `x24 = T_LATCH + 8*fam_p1(j,0)`, `x25..x27 = (P1_W0, P1_W1|mask, P1_W2_AP_LO[j])`), and issues one `st64b x12, [x20]` at `SQ_T0_BASE` to update `(latch_sq0, latch_sq1, latch_sq2) = (x12, x14, x16)` atomically while keeping `x24..x27` intact across `SQ_TBL`.
   - Reads `T_0[a]` via `orr x1, x20, x13, lsl #6; ld64b x12, [x1]` from `SQ_T0 [0x7400..., 0x7600...)`, loading `T_0[a]` into `x12..x15` and word `4` = `SQ_T1_BASE = 0x7600_0000_0000_0000` into `x16`; forms `orr x1, x16, x28, lsl #6` and reads `T_1[b]` into `x16..x19` via `ld64b x16, [x1]` from `SQ_T1 [0x7600..., 0x7800...)`, accumulating `T_0[a] + T_1[b]` into `(x0, x2, x5, x6, x20)`.
   - Reads `T_2[s]` via `orr x30, x21, x30, lsl #6; ld64b x12, [x30]` from `SQ_T2 [0x7800..., 0x7c00...)`, loading word 4 = `#0x100000`
     (written by `tbld_sq` `x4 = #0x100000`) into `x16`, and accumulates `adc x20, x20, x16`.
   - Adds `2*c*z` (`mul`/`umulh` + 3 `madd`s) into `(x20, x6, x5, x2, x0)` (`x20 <= 2^27 + 2 + 2^20`), then
     folds `delta = x20*C0 - c^2` (`mul x20, x20, x4; msub x20, x12, x12, x20`, unconditionally `0 < delta < 2^60`)
     into `(x2, x0)` via `adds/adc`.
1. **`BLK3F_FUSED` (`kernels/leaf.s`, 14 hot insns) + `ROWSG` (`6` hot insns):**
   decomposes `w = (a, q, c, d)` into `(115, 115, 26)` in order `BT0 -> BT2 -> BT1`:
   - Computes `BT1` address `bic x10, x7, \d, lsr #7` (`FAM = 47`, `x7 = 0xffffffffffffffc0`),
     toggles `eor x8, x10, #0x0200000000000000` (`FAM = 46`), fuses both `BT0/BT1` latch writes via
     `stp \q, \c, [x24, #\o]` (`x24 = T_LATCH + 8*fam_p1(j,0)` live from `SQ_TBL`/`P1_3WIN` in `BG` with
     immediate offset `\o = 368 - 16*j` in `[192, 368]` addressing `T_LATCH + 8*46 = T_LATCH + 8*fam_p1(j,0) + (368 - 16*j)`,
     and loaded together with `x7 = -64` via `ldp x24, x7, [x3, #144]` with `\o = 0` in `BHR`), and reads `BT0 -> BT2 -> BT1`, leaving
     `x16 = BT1` word 4 = `umulh((d[63:13] << 13), C0)` untouched for checked `ROWSG` (`adds \a, \a, x16; b.lo 9f; ...`).
2. **`P1_3WIN` (`kernels/leaf.s`):**
   consumes `x24 = T_LATCH + 8*fam_p1(j,0)` and the three bases `x25..x27` (`P1_W0`, `P1_W1` pre-masked with `(2^37 - 1) << 6`, `P1_W2 = P1_W2_AP_LO[j]`) directly from `SQ_TBL`'s `ld64b x20, [x29]` (zero second `ld64b` on `xframe`), fuses both `P1` W0/W1 route latches via `stp x2, x6, [x24]`, and keeps `x24` live across `P1_3WIN` (using `x5` as high carry in `QJ`/`RA4` and `x25..x27, x20, x29, x5` as accumulator) into `BLK3F_FUSED`:
   - Window 0 (`R = 37` 2D rows `2^27 x 2^10`, `8 TiB/bank`, `P1_W01_APERTURE`): `extr x1, x5, x0, #54; bfi x25, x1, #6, #37; stp x2, x6, [x24]; ld64b x16, [x25]`.
   - Window 1 (`R = 37` bit-inverted physical rows `~x5[63:27]`, `8 TiB/bank`, `P1_W01_APERTURE`): `bic x26, x26, x5, lsr #21; ld64b x12, [x26]`.
   - Window 2 (`54`-bit single `1-EiB` bank at `P1_W2_AP_LO[j]`, zero latch store): `bfi x27, x0, #6, #54; ld64b x12, [x27]`.
   Carry counters `x2 <= 2` (`c3`: `w = 3`) and `x0 <= 3` (`bc`: `w = 4`) are verified in `bank_checks.py`.
3. **`E`, `G` `(86, 85, 85)`, `F`/`FWD` `(45, 89, 89)`, and `K = 6` `A2`/`A3`/`A4`/`A5` `(86, 85, 85)` (`JK12`, `FWD12_ONE`, `K6_PREP_HI`/`K6_PREP_LO`, `WORDS`):**
   48 per-`FAM` route latches `latch[0..47]` keep every `Y`-dependent bank latched across interleaved
   table passes. `JK12` latches `E`/`G`/`F` (`FAM 24..31`, 64-PiB, `R = 47`, `512-B` rows) once per `Y`
   via 3 `ST64B` multi-latches for the `+0..255` half—`E` `(X_9..11, X_6..8)`, `F` `(X_0..5)`, `G` `(X_6..8, X_0..2)`—and reuses those latched banks at `+256` bytes via zero-latch
   `KLKA3E_NL`/`KLKA3F_NL`/`KLKA3_NL` for the second half (`+256..511`). `FWD12_ONE` (`354` insns/`Y`) issues 2 `ST64B` writes
   to `T_LATCH + 8*32` and `T_LATCH + 8*40` (latching `FAM 32..45` for `FWD`/`A2`/`A3`/`A4`/`A5`) and evaluates `Q_0, Q_1` via `2 * LKFOLD4` (256-B 8-col `FWD` rows
   holding `(A^2..A^6)` window terms, 2 Montgomery products/`Y`, `1,024-B` `Y_VIEW` frames). Split `K6_PREP_HI` + `K6_PREP_LO`
   (`781 + 347 = 1,128` non-fixup insns/`Y`) issues 1 `ST64B` write to `T_LATCH + 8*32` (latching `FAM 32..39` for `FWD`/`A2`/`A3`, retained across `P_5..P_3` into `K6_PREP_LO`), reads 3-window quartic cofactors `R_0..R_5` (`6` unchecked `madd` folds from `FWD`/`A2`/`A3` 256-B plus monic `A^4` from `Y_VIEW`), and feeds `R_PAIR`'s register outputs directly into `LD64B`-fused `SPLIT3_BODY` (with `6` unchecked 5-insn `FDX_U` folds) to produce `inv(P_0)..inv(P_5)` (handing both `inv(P_5)` and `inv(P_2)` in registers directly into `BWDPK01_P5`).
   `secp_fe.s:WORDS` (`OFFS3_86`, `OFF3FF`, `OFFS3_256_K6`, `OFFS3_64_K6`, `1,250` insns/`Y` = `YR_WORDS_NEW`,
   `YR_BLK = 82,082`) writes all 108 populated words of the `1,024-B` `Y_VIEW` frame (`108/108` bit-exact in `bank_checks.py`).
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
  hoisted cold `CASP` hit takes `+H_HIT_DELTA = 5` insns normal (`6` insns vs `1` `stp`, `+6` saturated, using hoisted `x1 = H_OVF_CUR`, `x21 = #32`, `ldadd x21, x18, [x1]; tbnz x18, #63, hdrop`, `movn x0, #31; stadd x0, [x1]` rollback in `Z / 2^64 Z`, and `ldp x18, x19, [sp]` zero-reload backed by one-time `yboot_yzero`, `fabric.md` Section 2.1). End-of-group 16x-unrolled `ovf_scan` uses `FEAT_CMPBR` `cbhi x20, x12` (`x20 = 1 << 26`)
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
  `E_MINE <= 2^118.385504`, `POIS_LT_K < 2^-87.80`, `P_FAIL_ALL_POOLS <= 2^-44.1894`, `P_MINE_CAPS <= 2^-45.4834`, `P_BAD_X <= 2^-148.1773`);
  `hh_ovf_clr` (`HH_OVF_CLR_REC = 6`) + `yhome_reset` (`H_RESET_INIT = 20`) restore clean state before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 74*CH`
  (`K = 6`, `MX = 12`, checked `ROWSG`, `FIX_SITES_Y = (SHX=36, FDX=6, FS=6, BLK=2, RW=24)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.6569`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (4 Ys = 48 inc, 0 fixups; 8x unroll + `K = 6` `FWD12_ONE` `2*LKFOLD4`) | `1,437` | `1,437` (`FWD_INC = 2833/96`) | `0` |
| `bwd` (4 Ys = 48 inc, 0 fixups; `SQ_TBL`+`P1_3WIN` `ld64b` fusion + lazy `K6_PREP_HI`/`K6_PREP_LO` + unchecked `R_PAIR` `madd` + `LD64B` `SPLIT3_BODY` `FDX_U` + `JK12` `ST64B` + `Y<->-Y` `P1_3WIN` + `FS`) | `[32,101, 32,245]` | `BWD_INC_EXP = 669.1302` (`BWD_INC_MAX = 64427/96`) | `>= 0` |
| `keys` (4 Ys = 48 inc, 288 leaves, 0 hits) | `<= 6,957` | `<= 6,957` (worst-case `JPATH`; exact CFG mean `2359/18`/inc = `KEY_INC(1517/12) + 6*167/216`, `KEY_FIX = 25`) | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_NL` hot `CASP` emission | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` hoisted `CASP`-hit overflow delta (`ldp [sp]` + `tbnz #63`, normal / sat) | `5` / `6` | `H_HIT_DELTA = 5` (`+1` sat in `W_DET_MAX`) | `0` |
| `ovf_scan` marginal (64 vs 128 recs, 16x `cbhi`) | `65/8` (`8.125`) | `OVF_SCAN_REC = 65/8` (`OVF_SCAN_GRP = 180`) | `0` |
| `ovf_chain` visit / `p`-check / emit / `OVF_IH` | `<= 8 / 3 / 7 / 10` | `OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`, `OVF_INL_HIT = 10` | `0` |
| Phase-0 `A(X)<2^250` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` / `hh_ovf_clr` (per rec) | `6 / 6` | `OVF_P0_REC = 6` / `HH_OVF_CLR_REC = 6` | `0` |
| `zero16384` pass (512 `DC ZVA`, 1 MiB) | `1,026` | `ZERO_PASS = 1,026` | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^21`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^22`) | `<= 158,330,504,871,936` (static) | `PSEL_POOL = 2^48` (`281,474,976,710,656`) | `+123,144,471,838,720` |
| `secp_fe.s:WORDS` (`1,024-B` `Y_VIEW` frame, `108` populated words) | `1,250` | `YR_WORDS_NEW = 1,250` (`YR_BLK = 82,082`) | `0` |
| `2 * tbldk` bank of `n` 512-B rows (`E`, `G`, `F`, stride `#512`) | `8,536 + 1,490 n` | `8,536 + 1,490 n` | `0` |
| `tbld_p1` 16x non-canonical `[0, 2^256)` (`±64` stride, `ds+dt<=p`) | `<= 24 + (7247/512) n + 3*w0c` | `24 + (7247/512) n` + `E_P1_CARRY` | `>= 0` |
| `tbld_sq` 8x branch-on-carry 2nd-order finite-diff (`SQ_0`/`SQ_1`/`SQ_2`) | `<= 36 + (57/4) n` | `36 + (57/4) n` | `0` |
| `tbld` (8v `FWD`/`A2`/`A3` 256-B; 2v `A4`/`A5` 64-B) / `tbldf` / `tbldf_bt1` | `92 + 160 n`; `26 + 40 n`; `4 + 52 n`; `10 + 42 n` | `92 + 160 n`; `26 + 40 n`; `4 + 52 n`; `10 + 42 n` | `0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `372,952 + 262,144 = 635,096 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+413,480 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `BT0` (`FAM = 46`) | global (1 copy) | `115` (`R = 51`) | 64 | 128 PiB | `tbldf`: 52 | `2^64` |
| `BT1` (`FAM = 47`, inv + word 4) | global (1 copy) | `115` (`R = 51`, inv) | 64 | 128 PiB | `tbldf_bt1`: 42 | `2^64` |
| `BT` W2 (`BT2_26_PRIV`) | private `[0, 4 GiB)` | `26` (`2^13` x `2^13`) | 64 | 4 GiB | `tbldf`: 52 | private |
| `SQ_0` (`SQ_T0` `[0x7400..., 0x7600...)`, word 4 = `SQ_T1_BASE`) | global (1 copy) | `115` (`R = 51`, bank `a[63:0]`) | 64 | 128 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_1` (`SQ_T1` `[0x7600..., 0x7800...)`, word 4 = `0`) | global (1 copy) | `115` (`R = 51`, bank `b[63:0]`) | 64 | 128 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_2` (`SQ_T2` `[0x7800..., 0x7c00...)`, word 4 = `#0x100000`) | global (1 copy) | `116` (`R = 52`, bank `s[63:0]`) | 64 | 256 PiB | `tbld_sq`: `57/4` | `2^64` |
| `P1` W0 (12 x `X_j`, `FAM 0,2..22`) | per-pool (`2^15`) | `101` (`R = 37`, 2D `2^27 x 2^10`) | 64 | 8 TiB | `tbld_p1`: `7247/512` | `12 * 2^79` |
| `P1` W1 (12 x `X_j`, `FAM 1,3..23`) | per-pool (`2^15`) | `101` (`R = 37`, inv rows) | 64 | 8 TiB | `tbld_p1`: `7247/512` | `12 * 2^79` |
| `P1` W2 (12 x `X_j`, `P1_W2_AP_0..11`) | per-pool (`2^15`) | `54` (`R = 54`, 0-latch) | 64 | 1 EiB | `tbld_p1`: `7247/512` | `12 * 2^15` |
| `E`, `G` (`FAM 24..29`) | per-pool (`2^15`) | `86, 85, 85` (`R = 47`) | 512 | 64 PiB | `2 * tbldk`: 1,490 | `2 * 2^55` |
| `F` W1, W2 (`FAM 30..31`) | per-pool (`2^15`) | `89, 89` (`R = 47`; W0 16-PiB priv) | 512 | 64 PiB | `2 * tbldk`: 1,490 | `2^58` |
| `FWD` W1, W2 (`FAM 32..33`, 8-col `Q_0`/`Q_1`) | per-pool (`2^15`) | `89, 89` (`R = 48`; W0 8-PiB priv) | 256 | 64 PiB | `tbld` (8v): 160 | `2^57` |
| `A2`, `A3` (`FAM 34..39`, 8-col quartic `R_0..5`) | per-pool (`2^15`) | `86, 85, 85` (`R = 48`) | 256 | 64 PiB | `tbld` (8v): 160 | `2 * 2^54` |
| `A4`, `A5` (`FAM 40..45`, 2-col quartic `R_0..5`) | per-pool (`2^15`) | `86, 85, 85` (`R = 50`) | 64 | 64 PiB | `tbld` (2v): 40 | `2 * 2^52` |

Total endpoints: `N_T_BT = 2^65`, `N_T_64P = 549,439,154,539,200,512`, `N_T_W0 = 12 * 2^79`,
`N_T_W1 = 12 * 2^79`, `N_T_W2 = 393,216`, `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`,
`N_T = 14,507,202,618,535,073,183,825,920` (`2^83.5850`). All 48 `FAM` ids plus the 12 zero-latch
`P1_W2` banks and global `SQ_0`/`SQ_1`/`SQ_2` map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`,
`fabric.md` Section 1).

**Frame words.** `ENTRY_X = 18 + 14 + 8 = 40` (Row 7) covers the per-`X_j` reordered 64-B `xframe` line at `e+320..376`
(`e+320 = SQ_T0_BASE`, `e+328 = SQ_T2_BASE`, `e+336 = T_LATCH + 8*46`, `e+344 = -64`, `e+352 = T_LATCH + 8*fam_p1(j,0)`,
`e+360 = P1_W0`, `e+368 = P1_W1` with bit-invert mask `(2^37 - 1) << 6`, `e+376 = P1_W2_AP_LO[j]`), `C0` at
`e+128..136` (`C0, G34_SCRATCH_K6 = 0x2200_0701_0000` for `j = 11`), `e+128` (`G34_SCRATCH_K6` for `j = 5`), even-`j` `e+632 = e+320`, plus the static `KFC` copy at `e+544..575` of each `640`-B `EB` entry (`t_entry` writes
all frame/pointer words and the 4-word `KFC` copy in AArch64 assembly in `207` insns per 12 entries `<= 264` charged).
`secp_fe.s:WORDS` (`OFFS3_86`, `OFF3FF`, `OFFS3_256_K6`, `OFFS3_64_K6`) writes all 108 populated words of the `1,024-B` `Y_VIEW` frame (`108/108` verified bit-exact in `bank_checks.py`).

**Aperture traffic (48 incidences = 4 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `BT` | 192 | 192 |
| `P1` | 96 | 144 |
| `SQ_0`/`SQ_1`/`SQ_2` | 48 | 144 |
| `E`, `G`, `F` (in `JK`) | 12 | 256 |
| `K=6` (`FWD`, `A2..A5`) | 12 | 152 |
| all | 360 | 888 |

That is `37/2 = 18.5000` aperture `LD64B` and `360` route-latch store events (`216` scalar/LS64 store
instructions: `96` `BT` `STP` + `48` `P1` `STP` + `48` `SQ` `ST64B` + `12` `JK` `ST64B` + `12` `K=6` `T_LATCH` `ST64B`
over 48 inc, plus 2 private `BT2_26_PRIV` loads/inc). Over the full horizon the apertures serve at most
`2^130.6453` `LD64B`. Remainder tables `FWD_REM = (0, 354, 709, 1062, 1417, 1770, 2125, 2478)` and
`BWD_FIX = 30`, `BWD_REM = (0, 8056, 16109, 24162, 32215, 40268, 48321, 56374)` match the executed 1- through 9-`Y`
forward runs to the exact instruction and bracket all executed 1- through 9-`Y` backward runs (`bwd_count_min <= c_bwd <= bwd_count`, matching the static maximum). A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.029` bit per unit of `k`.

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
  edge-max inputs, and high bank `2^64 - 1`), `tbld` (`92 + 160*n` exact for `x4 = 8` 256-B `FWD`/`A2`/`A3` rows, `26 + 40*n` exact for `x4 = 2` 64-B `A4`/`A5` rows),
  `tbldf`, and `tbldf_bt1` (verifying words `0..4` including `word 4 = umulh(d_hi, C0)` at `10 + 42*n` insns)
  inside bounded bank intervals on `T`'s 64-KiB `builder_stack`. `bank_checks.py` runs an integrated
  zero-synthesis 48-FAM builder-to-reader sparse-memory round-trip (`1 Y x 12 X = 72` leaves) with strict `P1_W2`
  1-EiB zero-latch isolation: every shared aperture row (including `BT1` word 4 via `tbldf_bt1`, 512-B `E/G/F`
  via `2*tbldk`, 256-B `FWD`/`A2`/`A3` via `tbld(x4=8)`, 64-B `A4`/`A5` via `tbld(x4=2)`, `P1_W2` via `tbld_p1`, and `SQ_0`/`SQ_1`/`SQ_2` via `tbld_sq`) and private row
  accessed by `fwd`/`bwd`/`keys` is populated solely by executing the AArch64 builders with explicit
  write-provenance checks, all `72/72` EC labels match, and negative controls confirm immediate rejection
  on perturbed `BT1` word 4, omitted zero stores, stripped-`FAM` seed pointers, missing `BT`/`SQ_0` banks,
  illegal `ST64B` multi-latch/`T_LATCH` targets, and missing private words. Rows 8 and 9 charge all builds (`2^124.7012` total, including `P1` at `2^124.4081`
  = `0.1153%` of `E_run` plus `E_P1_CARRY <= 2^104.3756`, global `SQ_0 + SQ_1 + SQ_2` at `2^120.8329`, `E/G/F/FWD/A2..A5` at `2^116.0172`, global `BT` at
  `2^121.5546`, `BT2_PRIV_BUILD` at `2^89.8074`, `NODES * XTBLD_PRIV` at `2^113.6883`, `N_T * T_NODE` at
  `2^108.1406`, and `T_BUILD_BARRIER = 2^95.5009`).

## 4. Complete 27-Row Expected Work Accounting

All 27 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(56/32))`, `Q1GD = 15,872,000,000,000`, `MX = 12`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, twelve `RESOLVE_RESERVE = 2^21`, twelve `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 90,875,302,403,888,087,243,043,726`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`), `ksel` derivation (`KSEL_BUILD = 1,044,480`) | `114.4263` | `0.0001%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `112.4577` | `0.0000%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 12`, `A(X)<2^250` filter, `K_NEED_MINE = 196,608`, `TKT_CAP = 2^22`, per-chain `b_(g,b)`, 96-B `CNM`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = 2^48`) | `118.3856` | `0.0018%` |
| 5 | Phase 1-3 coin scalars | `99.4366` | `0.0000%` |
| 6 | Selected `X` setup (`MX = 12`) | `78.5850` | `0.0000%` |
| 7 | `EB` entry `X` & headers (`640`-B `EB`, 12/Y, `ENTRY_X = 40`) | `88.9069` | `0.0000%` |
| 8 | Table construction: private `F`/`FWD` W0 (`XTBLD_PRIV`), shared `E`/`G`/`F` (512-B)/`P1 (101,101,54)` (`tbld_p1` 16x + `E_P1_CARRY`)/`FWD`/`A2`/`A3` (256-B)/`A4`/`A5` (64-B)/`SQ_0`/`SQ_1`/`SQ_2` (`tbld_sq`), `N_T * T_NODE`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `124.5292` | `0.1259%` |
| 9 | Global `BT0` (`tbldf`) + `BT1` (`tbldf_bt1`) banks + private `BT2_26_PRIV` (`T_BUILD_BT`) | `121.5546` | `0.0160%` |
| 10 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `0.0000%` |
| 11 | Single startup home zeroing: `HH_INLINE` (`256 TiB`) + `HH_OVF` (`16 TiB`) = `272 TiB/H` (`DC ZVA`) | `126.0903` | `0.3714%` |
| 12 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `0.0000%` |
| 13 | Leaf generation + Y staging/transport + batch msg extra (`FWD_INC=2833/96`, `BWD_INC=669.1302`, `KEY_INC=1517/12`) | `134.0845` | `94.9050%` |
| 14 | Fixup extra work (100% checked `ROWSG`, `FIX_SITES_Y=(36,6,6,2,24)`) | `107.7581` | `0.0000%` |
| 15 | Key canonicalization branch paths (`PJ_MEAN = 167/216 + ...`) | `126.6629` | `0.5523%` |
| 16 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3560` | `3.5719%` |
| 17 | Direct-home 16x `ovf_scan` + hoisted `hh_cold` overflows (`13.125`/rec, `PAIRM_L2` w/ tight `PHIN_OVF`) + `OVF_CHAIN_VISITS * 8` + `WGG_FIX` | `126.2546` | `0.4171%` |
| 18 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`146*(C0+1)*L_CHAIN/(r-1)`) | `86.2321` | `0.0000%` |
| 19 | `ovf_chain` `p[63:19]` checks (`OVF_VER = 3`) + `ovf_inl_hit` `p[63:62]` checks (`4*ELIST*10`) | `120.8756` | `0.0100%` |
| 20 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1)`) | `92.9506` | `0.0000%` |
| 21 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT` w/ `PHIN_OVF` `1*_WMAIN`, 4-sibling + `4*OVF_INL_HIT`, `D_M = 38,007`, `D_WLT <= 2^-23.1169`) | `121.5566` | `0.0160%` |
| 22 | Candidate resolution (`RESOLVE`: twelve pool `X`s, twelve `2^21` reserves) | `114.9815` | `0.0002%` |
| 23 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 12*REQ_RESERVE`, direct `H <-> G`, 96-msg 3,072-B reply) | `111.4863` | `0.0000%` |
| 24 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`) | `114.4395` | `0.0001%` |
| 25 | Global barriers (`MSG = 256`, `N_HOME = 2^88`) | `118.6732` | `0.0022%` |
| 26 | Phase control | `112.1257` | `0.0000%` |
| 27 | Final discrete-log output | `20.0000` | `0.0000%` |
| **Sum** | **`E_run`** | **`134.159949`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.801522`** | **`time_log2 <= 122.835737440402634`** |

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
- Lemma V (`success.md` Section 7.4): all 13 unchecked drop sites (`9` in `WLT`, including `R_PAIR` `madd`
  `(24, 10, 1)`, `SPLIT3_BODY` `FDX_U` `(12, 2^66, 2)`, exact `P1_3WIN` `c3: w = 3`, `bc: w = 4`, plus `SQ_TBL`'s 3 `madd` lines `SQ_MADD_BAD < 2^-31.83` and
  final `adc x2` wrap `SQ_ADC_BAD < 2^-63.41`; `ROWSG` is 100% checked), 144-mode `P1_3WIN` collapse and 4-regime pole degrees `<= 13/25/63/75`, giving
  **`D_WLT <= 2^-23.1169`** and **`D_M = 38,007`**,
- Cap and defect tails at `Q1GD = 15,872,000,000,000` (`MX = 12`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `N_POOLS = 2^15`, `G = 45,000`, `G_EXP = 56`):
  `d_f <= 2^-50.6569`, `d_p2 <= 2^-22.4565`, `d_cl <= 2^-30.7613`, `d_rq <= 2^-21.2601`,
  `d_rl = 0`, `glob <= 2^-23.3935`, giving `lo_run >= 0.999981156714` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md` (`D_SITES`,
`E_FIX`, `D_YGEN`, 256-chain `yround` slack, `D_BATCH`, `d_f`, Lattice Lemma, Lemma R, `NWIN`,
4-strip `KB_C131`, coarse 131-bit `c9_kb_131`, Lemma K w/ `BT1` word 4, exact `keys` CFG `2359/18`,
`OVF_CHAIN_VISITS` and `DEFWLT` with `PHIN_OVF`, and Section 5 Hasse-Weil/Schmidt `D_LAB_SYM/2` + `PAIRM_L2`),
`selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all
69 LLVM 23.1.3 audit units (`encoding-audit.json`), `card44_init_n`/`fwd`/`bwd`/`keys` on 4 real
secp256k1 `Y`s x 12 mined `X`s (`288/288` exact EC leaf matches through 48-B `H_LATCH` `STP`), `SQ_TBL` carry drops (`c1..c4`),
the integrated zero-synthesis 48-FAM builder-to-reader round-trip (`72/72` exact EC leaves, including
512-B `2*tbldk`, 256-B `tbld(x4=8)`, 64-B `tbld(x4=2)`, `tbldf_bt1`, 12x 1-EiB `P1_W2`, and deterministic branch-on-carry `tbld_p1`/`tbld_sq`), 16x `ovf_scan` rejecting all three `p[63:62]`
mismatch patterns, single-pool Phase-0 171-bit `xemit_ovf -> ovf_scan_p0 -> hh_ovf_clr -> yhome_reset`, direct
`reqh`/`reqh0 -> dlvq -> sendh_from_req`/`sendh` (96-message 3,072-B Phase-4 reply), interleaved 2-sender `generic.s` `SWP` `INBOX_LOCK`
+ `LDAXR`/`WFE` monitor-wakeup verification, `yworker_once`, `pfilt`/`psel_global`/`ptick`, `fwd` (`n = 0..9`)
and `bwd` (`n = 1..9`), 6 adversarial boundary tests, `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`,
`ybank_sweep`, 5,000 bit-extraction vectors, 200 `OFFS3_256_K6`/`OFFS3_64_K6` + 108/108-word `WORDS` `Y_VIEW` vectors, `table_check.py` (forward & backward strides),
`archive_check.py`, `math_checks.py` (incl. 600 random+corner exact `QG+KEC+KFC+NETS+LJ0C` vs `ERRH9`/`ERRL9`, rank-5 GF(1024) `& 31` fiber partition, `p_0 = 1009`, `p_s = 1039`, and `p_1 = 61` checks),
`numeric_check.py`, and 44 negative controls (incl. illegal `ST64B` multi-latch/`T_LATCH` target rejection, `xemit_ovf` `A >= 2^250` filter rejection, `H_LATCH`/`T_LATCH`/`SQ_T0`/`SQ_T1`/`SQ_T2` OOB & zero-latch-`P1_W2` rejection, `yboot_yzero` header-only zeroing at `1,024-B` stride, and `hh_cold` `[sp]` poison rejection).

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(56/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^41`);
the maximum group has `617,239,301` chains, fitting 5 of 1,024 archive banks (`2^27` slots each).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`372,952` LLVM-assembled bytes + `262,144` analytic bytes
= `635,096 B <= 1,048,576 B`). The explicit `2^114` cold protocol allowance dominates
`COLD_EXPLICIT_BOUND` (covering all `2^88` homes, `N_T` table banks, `NODES` generators, one-time
owner `yboot_yzero` of `2^26` Buffer-A headers across `2^48` owners = `2^76 + 2^51` insns, and
`COLD_SCHEDULE`), with `KSEL_BUILD = 1,044,480` charged on top.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies with
`-triple=aarch64 -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 80,546 insns; `secp_fe.s`: 4,341 including `WORDS` `K = 6` `1,024-B` framing, `tbldf_bt1`, and stride-512 `tbldk`;
`pointer_init.s`: 99; `ystage.s + ytransport.s`: 1,361 including `yboot_yzero` at `1,024-B` stride; `generic.s + route.s`: 3,906 including non-canonical 16x `tbld_p1`, unified `tbld_sq` (`SQ_0`/`SQ_1`/`SQ_2`),
`A(X)<2^250`-filtered 171-bit `xemit_ovf`, `psel_global`, `REQPUT_P4` `+3072`, and 4-strip `OVF_IH`) plus all 64 generic role/PE bindings (199 insns = 796 B each): 69/69
exit 0, exact byte match `372,952 B` per endpoint, zero unassembled deltas. The default Python experiment
verifies all 7 input kernel SHA-256 digests, all 5 expanded template SHA-256 digests, and all 64
materialized generic role/PE binding SHA-256 digests and counts against `encoding-audit.json` without
invoking LLVM inside the credential-free container.
