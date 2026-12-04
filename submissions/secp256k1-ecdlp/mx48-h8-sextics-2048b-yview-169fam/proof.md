# `MX = 48` (`H = 8` Sextics, `2,048`-B `Y_VIEW`, `169`-`FAM` Decode Map, `BANK_SLOT_BITS = 26`), `W_BT = (96, 96, 64)` 14-insn `BLK3F_FUSED` `ST64B` Tri-Latch, `W_P1 = (96, 96, 64)`, `W_SQ = (30, 113, 113)`, 4x `fwd`, 2x `bwd`, and `4^288`-Path DAG `keys` on secp256k1 (122.817729460723055)

## Claim

For uniform unrestricted production secp256k1 ECDLP challenges `Q = [x]P` and fresh
algorithm coins, **under the analytical scalar AArch64 machine model disclosed in Section 2.1**
(flat 64-bit analytical local address space `[0, 2^64)` per processor, blocking single-outstanding
in-order CPU-to-decode bridge with AXI5 remote atomics and local MMIO route latches, 2,048-byte
`DC ZVA` granule on `H`, and `WFE` event-wake semantics without unrelated spurious wakeups), this
cold classical algorithm recovers `x` with probability at least `0.39` (`Q = O => x = 0`) at expected
classical work at most `2^122.817729460723055` reference units (`C = 1,000` scalar AArch64
instructions per unit), exact rational `time_log2 = 24563545892144611/200000000000000`
(`122.817729460723055`). Every claim here rests exclusively on the self-contained proofs, kernels,
and exact-rational certificate in the files of this package.

The concrete scalar AArch64 construction combines **`MX = 48` (`H = 8` sextic products `Q_0..Q_7`, `24` monic quartic cofactors `R_0..R_23`, `2,048-B` `Y_VIEW`, `BANK_SLOT_BITS = 26`, and `169`-`FAM` decode map)**, **`W_BT = (96, 96, 64)` 14-insn `BLK3F_FUSED` `ST64B` tri-latch with 64-B single-row `BT2` (`FAM 168`) and direct `P1_W0` `ST64B` tri-latch**, **`W_P1 = (96, 96, 64)` with `SQ_TBL` `(x16..x19)` output rename and 48 x 64-B single-row `P1_W2` (`FAM 120..167`)**, **`W_SQ = (30, 113, 113)`**, **`Y_VIEW+1984` `KEL` `ld64b` 48-incidence `keys` (`KEY_INC = 6053/48`, `PJ_BASE = 671/864`, nominal `2/3`-marginal `4^288`-path DAG mean `9415/72`, upper bound `+ 6*JPATH*(2*D_WJ + 1/(r - 1))`)**, **4x `fwd` (`FWD_INC = 5605/192`)**, **2x `bwd` (`BWD_INC_MAX = 63607/96 = 662.5729`, expected `BWD_INC = 660.5885`)**, **32x `ovf_scan` (`OVF_SCAN_REC = 129/16`)**, **`Z4096` `zero16384`**, and **`CAP_H = 2^46`**, all implemented in the shipped kernels and priced in exact rationals in `certificate.py`:
- **`MX = 48` (`H = 8` sextics, `2,048-B` `Y_VIEW`, `BANK_SLOT_BITS = 26`, `169`-`FAM` decode map) + `W_BT = (96, 96, 64)` 14-insn `BLK3F_FUSED` `ST64B` tri-latch:**
  scaling each pool's selected `X` set to `MX = 48` (`H = 8` hexads `{0..5}, ..., {42..47}`, `K_NEED_MINE = 24*N_POOLS = 786,432` pairs, `Q1GD = 256*15,500,000,000 = 3.968T`, `Q2 = 100,615,680`, `BANK_SLOT_BITS = 26`, max group `154,309,826` fitting `3` of `1,024` archive banks at `2^26` slots x `2^37 B/chain`) amortizes `Y` staging/transport, `JK48` `3x ST64B` multi-latch (even-UP/odd-DOWN `F` tour `PERM_F` + UP `G` tour over `2,048-B` `E`/`G`/`F` rows at `R = 45`, `F_W0_PRIV` `64 PiB` at `1 EiB`), `K = 6` `FWD48_ONE` `8*LKFOLD4` (`1,024-B` 32-col `FWD`/`A2`/`A3` at `R = 46`, `FWD_W0_PRIV` `32 PiB` at `544 PiB`, `256-B` 8-col `A4`/`A5` at `R = 48`), 4x-unrolled `fwd` (`FWD_INC = 5605/192 = 29.1927`, `FWD_FIX = 20`), 2x-unrolled `bwd` (`BWD_INC_MAX = 63607/96 = 662.5729`, `BWD_INC_MIN = 63319/96`, expected `BWD_INC = 660.5885`, `BWD_FIX = 27`), and 48-incidence `keys` (`2,048-B` `Y_VIEW`, `KEL` at `Y_VIEW+1984`, `KEY_INC = 6053/48`, `PJ_BASE = 671/864`, `KEY_FIX = 25`). Global `BT` on `W_BT = (96, 96, 64)` places `BT0` (`FAM 118`, `[0xfc00..., +256 GiB)`, word 4 = `BT1_MASKED`), bit-inverted `BT1` (`FAM 119`, `[0xffff_ffc0..., 2^64)`, word 4 = `BT2_BASE`), and 1-row `64-B` `BT2` (`FAM 168`, `[0xfd00..., +64 B)`, word 4 = exact `umulh(d, C0)`, `E0R = [0, 1 + 2^-31]`) in shared global `T` banks built by unified `tbldf_bt1` (`10 + 40*n` insns, `T_BUILD_BT = 2^102.3219`), latched atomically by `st64b x0, [x24]` (`BG` at `BT0_BASE + 0`; `BHR` at `BT0_BASE + 64`) in 14 hot insns (`T_LOADS_INC = 41/2`).
- **`W_P1 = (96, 96, 64)`, `W_SQ = (30, 113, 113)`, `Y_VIEW+1984` `KEL` `keys`, 4x `fwd`, 32x `ovf_scan`, `Z4096` `zero16384`, and `CAP_H = 2^46`:**
  `SQ_TBL` (`44` insns) outputs `z^2` into `(x16..x19)` feeding `P1_3WIN`'s direct `st64b x16, [x25]` at `P1_W0(j)` (`j in 0..47`) to latch `(W2 = x16, W0 = x17, W1 = x19)` atomically over 96 x 256-GiB 1D `P1_W0`/`P1_W1` (`FAM 0..95`, `24 TiB` at `0x0900...`, `R = 32`, `c[31:0]` and `~c[63:32]`, 16x `tbld_p1` at `7247/512` insns/row + `E_P1_CARRY <= 2^101.4044`) and 48 x 64-B single-row `P1_W2` (`FAM 120..167` at `[0x0900_1800_0000_0000, +3,072 B)`, `tbld(x4=2, nrows=1)` at `26 + 40` insns/bank, total `T` memory `2^123.8196 B`, `P1` build `2^121.4081`). Global `SQ` on `W_SQ = (30, 113, 113)` places `SQ_0`/`SQ_1`/`SQ_2` at `32/32/64 PiB` (`SQ_BIAS = 2^28*C0`, `SQ_MADD_BAD < 2^-27.83`, `SQ_ADC_BAD < 2^-59.41`, `D_WLT <= 2^-23.0663`). The `2,048-B` `Y_VIEW` frame (`WORDS = 1,506` insns/`Y`, `242/248` populated payload words including `201/201` ptr/latch words verified bit-exact) packs `w3` at `Y_VIEW+1984`, `neg_t(b)` at `+2000..2015`, `neg_t(BETA*b)` at `+2016..2031`, and zeroed `(0, 0)` at `+2032..2047` (`yboot_yzero_n` zeroes `[+2032..+2047]` across all `2^26` slots, so `hh_cold` reloads `ldp x18, x19, [sp, #48]`), letting `KEL` run in 3 insns (`ld64b x12, [sp]; mov x3, x12; add sp, sp, #2048`) inside 48-incidence `keys` (using `tbnz x30, #37, 2f; b 1b` for >32 KiB loop reach). Exhaustive bottom-up DAG induction across all `4^288` leaf-state paths in `bank_checks.py` proves `insns_keys(Y) = 6148 + sum_{k in S_193} 1[argmin_k != 0]` (delta `+1` on `|S_193| = 193` leaves and `0` on `|S_95| = 95` leaves) with zero cross-leaf interaction, giving nominal `2/3`-marginal mean `6148 + 193*(2/3) = 18830/3` insns/`Y` = `9415/72` insns/inc and total upper bound `9415/72 + 6*JPATH*(2*D_WJ + 1/(r - 1))` insns/inc (`KEY_INC = 6053/48`, `PJ_BASE = 671/864`, `KEY_FIX = 25`). 4x-unrolled `fwd` gives `FWD_INC = 5605/192` (`FWD_FIX = 20`, `fwd(0) = 15`); 32x `ovf_scan` gives `OVF_SCAN_REC = 129/16 = 8.0625` (`OVF_SCAN_GRP = 192`); `Z4096` `zero16384` clears `8 MiB`/pass (`ZW = 1,048,576`, `ZERO_PASS = 8,194`); and `CAP_H = 2^46` places `R2_OVERFLOW` at `[0x7ff8_0000_0000_0000, 0x8000_0000_0000_0000)` (`2 PiB`, bit-63 exact saturation sentinel on `LDADD #32` + `STADD #-32` rollback in `Z / 2^64 Z`) and `NX_OVF` at `[0xffa0..., 0xffa4...)` (`1 PiB`, `d_p2 <= 2^-23.4134`).
- **`640`-B `EB` `BWDLM` `LD64B` fusion, bit-63 `H_HIT_DELTA = 5` slot `0x7` VA layout, and `x29 = 0x2200_0701_0000` `SPLIT3_BODY` base alignment:**
  each `EB` frame is `640` B (`48 * 640 = 30,720 B/Y`, `CH * 30,720 = 120.00 GiB < 128 GiB`, `sb = 0x2a02_0000_0000`), placing `z_{2q}` at `[e_even+576..607]` (`[x3, #-256]` unchanged) and pre-seeding `e_even + 632 = e_even + 320`, so `BWDLM` (`24x/Y`) executes in 2 insns (`add x29, x3, #384; ld64b x8, [x29]`) and feeds `x15 = e_even + 320` directly into `SQ_TBL` (`ld64b x20, [x15]`, LS64-disjoint). Placing the `H` / `SQ_T0..2` slot at `0x7000...` (`HH_INLINE` at `0x7000...`, `H_OVF_CUR` at `0x7200...`, `SQ_T0/1/2` at `0x7400/7600/7800...`, and `R2_OVERFLOW` at `[0x7ff8_0000_0000_0000, 0x8000_0000_0000_0000)`) makes bit 63 an exact saturation sentinel on every returned `LDADD #32` cursor (`fabric.md` Section 2.1), with `x21 = #32` held live in `keys` so `EM_NL` `hh_cold` issues `ldadd x21, x18, [x1]; tbnz x18, #63, hdrop` (`6` insns normal vs `1` `stp` -> `H_HIT_DELTA = 5`, `_OVF_PER_REC_MAX = 209/16 = 13.0625`). Aligning `K6_PREP` scratch at `x29 = 0x2200_0701_0000` (`[x29, #0..63] = (SHX1, SHX2)`, `[x29, #192] = T_LATCH + 832` (`FAM 104`), `[x29, #200..231] = EFGK6` save, `BWD_FIX = 27`) allows `SPLIT3_BODY` (`8x/Y`) to load `(SHX1, SHX2)` via a single `ld64b x8, [x29]`.
- **`SQ_TBL` + `P1_3WIN` `LD64B` fusion (`leaf.s`, `experiment.py:xframe_words`, `bank_checks.py:t_entry`):**
  the 64-B `xframe` line at `[x29+0..56]` (`e+320..376`) holds `[SQ_T0_BASE, SQ_T2_BASE, BT0_BASE+64, 0, BT0_BASE, P1_W0, P1_W1|mask, P1_W2_AP_LO[j]]`; `SQ_TBL` uses `ld64b x20, [x29]` (`44` insns, outputting `z^2` into `(x16..x19)`), keeping `x24 = BT0_BASE` and `x25..x27 = (P1_W0, P1_W1|mask, P1_W2)` live across `SQ_TBL` into zero-`ld64b` `P1_3WIN` (`st64b x16, [x25]`) and keeping `x24 = BT0_BASE` live across `P1_3WIN` directly into `BG` `BLK3F_FUSED` (`st64b x0, [x24]`; `BHR` uses `ldr x24, [x3, #144]` for `BT0_BASE + 64`).
- **`K = 6` sextic forward pass `FWD48_ONE` (`leaf.s`, `secp_fe.s:WORDS`, `route.s:tbld`):**
  partitioning each pool's `MX = 48` selected `X_0..X_47` into `H = 8` hexads `{0..5}, ..., {42..47}`, precomputing `Q_0..Q_7` and 24 monic quartic cofactors `R_0..R_23` in 32-col 1,024-B `FWD`/`A2`/`A3` (`FAM 104..111`, `R = 46`, `tbld(x4=32)`) and 8-col 256-B `A4`/`A5` (`FAM 112..117`, `R = 48`, `tbld(x4=8)`). `FWD48_ONE` evaluates `Q_0..Q_7` via `8 * LKFOLD4` (8 Montgomery chain multiplications/`Y`, `1,401` hot insns/`Y` = `FWD_INC = 5605/192 = 29.1927`, `FWD_FIX = 20`, `fwd(0) = 15`), storing `2,048-B` `Y_VIEW` frames (`130 GiB` `YQ_YVIEW`, archive `B_DATA`/`B_META` at `2^63` B = `8 EiB`).
- **169-`FAM` `T_LATCH` + direct `BT0`/`P1_W0` `ST64B` multi-latch (`leaf.s`, `fabric.md` Section 2.3):**
  direct-home table map with **169** `FAM`s (`FAM 0..95` 256-GiB `P1_W01`, `FAM 96..117` 64-PiB `E/G/F/FWD/A2/A3/A4/A5`, `FAM 118..119` 256-GiB `BT0`/`BT1`, `FAM 120..167` 64-B single-row `P1_W2`, and `FAM 168` 64-B single-row `BT2`) and `1,352-B` `T_LATCH` (`0x0c00...0040..0588`).
- **Lazy split `K6_PREP_HI`/`K6_PREP_LO` with unchecked `R_PAIR` `madd`, `LD64B` `SPLIT3_BODY` `FDX_U`, and direct-offset `C1BSPLIT_BDAY` (`leaf.s`, `lemmas.md` Section 1.2, `success.md` Section 7.4):**
  unpacking `inv(Q_0)..inv(Q_7)` into `inv(P_0)..inv(P_23)` (`WLT[7] = (24, 10, 1)`, `WLT[8] = (12, 2^66, 2)`), `JK48` `KLKA3E` `x24` hoist and descending `E` / even-UP-odd-DOWN `F` (`PERM_F`) / ascending `G` ordering (leaving `x3 = e_47 + 192` with 0 extra insns), direct `[x3, #-256]` `C1BSPLIT_BDAY` spill. Total `BWD_INC_MAX = 63607/96 = 662.5729` insns/inc, `BWD_INC_MIN = 63319/96 = 659.5729`, `BWD_FIX = 27`, expected `BWD_INC = BWD_INC_MAX - 2 + P_EWV + P_A_SMALL_HI = 660.5885` insns/inc, `FIX_SITES_Y = (SHX=144, FDX=24, FS=24, BLK=8, RW=96)`, `D_PAIR_INVERSE_CHAIN = 584*(C0 + 1)*L_CHAIN/(r - 1)`.
- **13-site first-drop Lemma V (`144`-mode `P1_3WIN`, `D_M = 38,007`, `D_WLT <= 2^-23.0663`) and exact unordered `1 * _WMAIN` `DEFWLT` (`success.md` Section 7.4, `lemmas.md` Section 4.3):**
  exact 3-value collapse of `c_bc*(-2^64) + c_FS/FA*(+-2^64)` yields `144` distinct `P1` modes per `(kappa, e_R, e_P)`; exact curve pole-order bounds `<= 13/25/63/75` yield `D_M = 38,007`; and exact unordered defective-pair majorants match `1 * _WMAIN` in `DEFWLT` directly.

Additional core components (all verified in full by this package's proofs, certificate, and kernels):
- **44-insn `SQ_TBL`, `JK48` `ST64B` multi-latch, real-error 81-pair `D_LAB_SYM`, tight `K_CORR = 256` `PHIN_OVF`, `Y <-> -Y` `P1_3WIN`, `A(X) < 2^250` `FS`, and 16x `tbld_p1`:**
  split global `SQ_0`/`SQ_1`/`SQ_2` with `ST64B` 3-latch fusion at `SQ_T0_BASE` (`<= 36 + (57/4)*n` unified `tbld_sq`), `JK48` 3x `ST64B` multi-latch fusion on `FAM in {96, 99, 102}`, branch-on-carry `P1_3WIN` `W +- V` (`<= 3 + P_EWV`, `P_EWV <= 2^-22.0663`), branch-on-borrow `C1BSPLIT_BDAY` `FS` + Phase-0 `A(X) < 2^250` filter (`P_A_SMALL_HI <= 2^-6 + 2^-115`, `P_BAD_X <= 2^-140.0624`, `P_X_ORBIT_ALL_POOLS <= 2^-198.9462`), 16x `tbld_p1` on 1D `P1_W0`/`P1_W1` (`7247/512` insns/row + `E_P1_CARRY <= 2^101.4044`), exact real-error cancellation `_kt_r`/`_table9` + 81-pair `D_LAB_SYM <= 2^-11.3237` (`NWIN = 1,116`, `PAIRM_L2 < 1.01447 * 2^-131`), tight `K_CORR = 256`, `K_DEF = 2^26` `PHIN_OVF` reserve (`_OVF_R_EXTRA <= 2^-13.1067`), `G_EXP = 56` (`Q1GD = 3.968T`, 3 of 1,024 archive banks), single-pool Phase-0 mining (`E_MINE <= 2^119.399846`, `N_POOLS = 2^15`, `K_NEED_MINE = 786,432`), and lock-free `G -> H` `CASP` (`EMIT = 5`, `H_HIT_DELTA = 5`).
0. **Exact L2 + Stepanov-Schmidt character-sum bounds (`D_LAB_SYM`, `PAIRM_L2`) & 4-strip `HH_INLINE` (`HB = 43`, `256 TiB/H`, `lemmas.md` Section 5):**
   on secp256k1, `p == 1 (mod 3)` and `(-7)^((p-1)/3) != 1 (mod p)` (`c_no_root_x3p7`), giving `m(v) = 1 + chi(v^3 + 7)`, `||1_{R_M}^hat||_1 <= 6 * B_1^2` (`B_1 = 180 > ln p + 2`), `D_LAB_SYM <= 2^-11.3237` (`D_LAB_HW_ERR < 2^-97.3`), `PAIRM_L2 < 1.01447 * 2^-131` (`F_4 = 1037/1024`), `HH_INLINE` `HB = 43` (`256 TiB/H`, `~p[61:19]`), `OVF_IH = 10` checking `p[63:62]`, and `HH_OVF` `HB_OVF = 41` (`16 TiB/H`, `~p[61:21]`).
1. **`BT` `(96, 96, 64)` word-4 base chaining and `BT2` exact `umulh(d, C0)` `ROWSG` fusion (`leaf.s`, `secp_fe.s:tbldf_bt1`):**
   all three global `BT` windows (`BT0` `FAM 118` word 4 = `BT1_MASKED`, `BT1` `FAM 119` bit-inverted word 4 = `BT2_BASE`, and 1-row `64-B` `BT2` `FAM 168` word 4 = exact `umulh(d, C0)`) are built by unified `tbldf_bt1` (`10 + 40*n` insns). `BLK3F_FUSED` (used in both `BG` and `BHR`, `14` hot insns, zero `LD64B` register overlap) reads `BT0 -> BT1 -> BT2` so `x16 = exact umulh(d, C0)` feeds checked `ROWSG` directly (`E0R = [0, 1 + 2^-31]`, `lemmas.md` Section 4.1).
2. **Per-pool `P1_3WIN` `(96, 96, 64)` with direct `P1_W0` `ST64B` tri-latch and 48 x 64-B single-row `P1_W2` (`leaf.s`, `fabric.md` Section 2.3):**
   `P1_W0` (`R = 32`, 1D `c[31:0]`) and bit-inverted `P1_W1` (`R = 32`, `bic x26, x26, x18, lsr #26`) are `256 GiB/bank` inside `P1_W01_APERTURE` (`[0x0900_0000_0000_0000, +24 TiB)`, `FAM 0..95`), while the 48 `64`-bit single-row `P1_W2` banks (`64 B` each, `FAM 120..167`) sit at `[0x0900_1800_0000_0000, +3,072 B)`, latched atomically with `W0` and `W1` by one `st64b x16, [x25]` at `P1_W0(j)`.
3. **Global `W = 113` `SQ_TBL` & direct lock-free `G -> H` `CASP`:**
   global `W_SQ = (30, 113, 113)` polarized 3-table squaring `SQ_TBL` (`44` insns, outputting `(x16..x19)`, `SQ_0`/`SQ_1`/`SQ_2` at `32/32/64 PiB`, `D_WLT <= 2^-23.0663`, `D_M = 38,007`), direct lock-free `G -> H` `CASP` (`EMIT = 5`, `H_HIT_DELTA = 5`, 32x `ovf_scan` `OVF_SCAN_REC = 129/16`), 169 per-`FAM` table latches + `latch_sq0/1/2`, `640`-B `EB` + 48-incidence `keys` with `sp = Y_VIEW+1984` (`KEY_INC = 6053/48`, `PJ_BASE = 671/864`, exhaustive `4^288`-path DAG proof), 4x `fwd` (`FWD_INC = 5605/192`), and 2x `bwd` (expected `BWD_INC = 660.5885`, `BWD_INC_MAX = 63607/96`).

All work across every processor is charged: cold initialization, Phase-0 `X`-pair mining, table construction across all `N_T` shared banks (including global `SQ_0`, `SQ_1`, `SQ_2`, `BT0`, `BT1`, `BT2`, and per-pool `P1 (96, 96, 64)` / `E` / `G` / `F` / `FWD` / `A2` / `A3` / `A4` / `A5`) and private tables, explicit `N_T`-wide table-build completion barrier, coins, arithmetic, direct `CASP` emissions, group-end `ovf_scan`, candidate verification, explicit scalar memory-fabric services (`MSG = 256`, `GEN_MUL = 912,688`), serialized generic wave tokens, exception ceilings, barriers, phase control, and output.
Preprocessing is at most `2^116.2062` units (included in `E_run`), advice is zero, and peak reserved memory across all nodes, archive banks, shared table banks, and fabric switches is `1,399,433,010,103,796,199,720,306,157,971,250,361,648,288` bytes (`<= 2^140.005823 B < 2^142 B`).

Summary figures (all produced directly by `certificate.py` and verified by `experiment.py`):
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132712348104824871027508687789326191702`,
  `p_gate = K_GATE / 2^128 <= 0.390006538703957`.
- Opened-run success lower bound: `lo_run >= 0.999983234373`; exact rational check
  `p_gate * lo_run >= 39/100` (and `(K_GATE - 1)/2^128 * lo_run < 39/100`).
- Opened-run expected work: `E_run <= 2^134.141944` instructions (`<= 2^124.176160`
  units, `<= 34.8033` insns per full-horizon leaf at `Q1GD = 3,968,000,000,000`).
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^132.783514` instructions
  (`<= 2^122.817729460723055` units).

## 1. Lineage and Credits

This submission builds directly on **`9ca6d6c4`** (`soispoke`, `122.819443364730025`, `W_BT = (96, 96, 64)` 14-insn `BLK3F_FUSED` `ST64B` tri-latch, 64-B single-row `BT2` `FAM 60`, and direct `P1_W0` `ST64B` tri-latch), **`891917a4`** (`soispoke`, `122.830143488227591`, `W_P1 = (96, 96, 64)` `P1_LATCH` `ST64B` tri-latch + 64-B single-row `P1_W2` `FAM 48..59`, `W_BT = (109, 109, 38)`, `W_SQ = (30, 113, 113)`, `KEL` `Y_VIEW+960` 1x `keys` with exhaustive `4^72`-path DAG proof, 16x `fwd`, 32x `ovf_scan`, `Z4096 zero16384`, and `CAP_H = 2^46`), **`f5a8d9e9`** (`soispoke`, `122.835737440402634`, `640`-B `EB` `BWDLM` `LD64B` fusion, bit-63 `H_HIT_DELTA = 5` slot `0x3`/`0x7` VA swap, and `x29 = 0x2200_0701_0000` `SPLIT3_BODY` base alignment), **`4e9b681e`** (`soispoke`, `122.837317300177611`, `JK` `KEB` `x24` hoist + `E`(3,2,1,0)/`G`(2,0,1,3) traversal compaction and `K = 6` prep compaction), **`3c95b24e`** (`soispoke`, `122.838892723570985`, `SQ_TBL` + `P1_3WIN` `LD64B` fusion on reordered 64-B `xframe` preserving `x24 = T_LATCH_P1(j)` into `BLK3F_FUSED`), **`895a2a99`** (`soispoke`, `122.840609407922206`, unchecked `R_PAIR` `madd`, 5-insn `SPLIT3_BODY` `FDX_U`, 13-site 144-mode Lemma V, unordered `1 * _WMAIN` `DEFWLT`, and `K_DEF = 2^27` `PHIN_OVF`), **`66d877c4`** (`soispoke`, `122.842103033618066`, `K = 6` sextic/quartic polynomial batch inversion with 48-`FAM` `ST64B` `T_LATCH`, `1,024-B` `Y_VIEW`, lazy split `K6_PREP_HI`/`K6_PREP_LO`, `LD64B` `SPLIT3_BODY`, persistent `x29`, and direct-offset `C1BSPLIT_BDAY`), **`b339c3de`** (`soispoke`, `122.853037966962375`, 44-insn `SQ_TBL` with split `SQ_0`/`SQ_1` + `ST64B` 3-latch fusion, `JK12` `ST64B` multi-latch fusion, real-error 81-pair `D_LAB_SYM`, tight `K_CORR = 128` `PHIN_OVF`, `Y <-> -Y` `P1_3WIN`, `A(X) < 2^250` `FS`, and non-canonical 16x `tbld_p1`), **`f539a346`** (`soispoke`, `122.859707202655723`, 45-insn `SQ_TBL`,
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
5. **Shared read-only table banks (`P1_W01_APERTURE`, `P1_W2_AP_0..47`, `T_APERTURE`, `K6_AP_A/B/C`, `SQ_T0`, `SQ_T1`, `SQ_T2`) and 169 per-`FAM` / `SQ` route latches (`fabric.md` Section 2.3, Section 3.4):**
   `P1_W01_APERTURE` (`[0x0900_0000_0000_0000, +24 TiB)`, `FAM 0..95`), `P1_W2_AP_0..47` (`[0x0900_1800_0000_0000, +3,072 B)`, `FAM 120..167`), `T_APERTURE` (`[0xf000..., 0xfa00...)` `FAM 96..105` 64-PiB +
   `[0xfc00..., +256 GiB)` `FAM 118` `BT0` + `[0xfd00..., +64 B)` `FAM 168` `BT2` + `[0xffff_ffc0..., 2^64)` `FAM 119` `BT1`), and the twelve 64-PiB `K = 6` apertures `K6_AP_A` (`[0x0100..., 0x0800...)`, `FAM 106..111, 115`), `K6_AP_B` (`[0x0a00..., 0x0c00...)`, `FAM 116..117`), and `K6_AP_C` (`[0x0d00..., 0x1000...)`, `FAM 112..114`)
   hold 169 private 64-bit route latches `latch[0..168]` (`1,352 B/G`, addressable at `T_LATCH` `0x0c00...0040..0588`, with `ST64B` multi-latch updates at `T_APERTURE` `FAM in {96, 99, 102}`, at `BT0_BASE` `+0/+64` for `(118, 119, 168)`, at `P1_W0(j)` base for `(120+j, 2*j, 2*j+1)`, and at `T_LATCH + 8*fam` for `fam in {104, 112}`);
   `[0x7400..., 0x7480...)` (`SQ_T0`), `[0x7600..., 0x7680...)` (`SQ_T1`), and `[0x7800..., 0x7900...)` (`SQ_T2`) hold dedicated latches
   `latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`, updated atomically by `st64b x12,[x20]` at `SQ_T0_BASE`, all in `FABRIC_BYTES`).
   There are `N_T = 87,042,771,890,474,360,992,956,416` (`2^86.1699`) passive table banks (`N_T_BT = 3 * 2^64`:
   `2^65` 256-GiB `BT0`/`BT1` + `2^64` 64-B single-row `BT2`; `N_T_64P = 2,197,756,618,156,802,048` 64-PiB `E/G/F/FWD/A2/A3/A4/A5`, `N_T_W0 = N_T_W1 = 48 * 2^79` 256-GiB `P1`,
   `N_T_W2 = 48 * 2^79` 64-B single-row `P1_W2`, `N_T_SQ0 = 2^64` 32-PiB `SQ_0`, `N_T_SQ1 = 2^64` 32-PiB `SQ_1`, and `N_T_SQ2 = 2^64` 64-PiB `SQ_2`),
   all disjoint from `B` inside the 88-bit role-`B` index space (`< 2^88`), built by counted builders
   (`8*tbldk`/`tbld_p1`/`tbld_sq`/`tbld(x4=32,8,2)`/`tbldf_bt1`) on `T`'s 64-KiB
   `builder_stack` followed by `DSB SY` and `T_BUILD_BARRIER`. As in `b339c3de`/`e748b237`, reads are
   priced as counted scalar loads and latch stores with no timing, bandwidth, or contention modeled beyond
   the instruction count.

### 2.2 Backed Data and Service Maps

Exact intervals from `certificate.py` (every end exclusive; non-RAM decode aliases `POOLREG`,
`YVIEW`, `P1_W01_APERTURE`, `H_LATCH` (48 B), `T_LATCH` (1,352 B), `H_HH_APERTURE`, `H_OVF_CUR_APERTURE`,
`H_OVF_BUF_APERTURE`, `T_APERTURE`, `K6_AP_A`, `K6_AP_B`, `K6_AP_C`, `SQ_T0_APERTURE`, `SQ_T1_APERTURE`, `SQ_T2_APERTURE`, and `P1_W2_AP_0..47` are checked
pairwise disjoint and disjoint from every backed region by `c_service_decode`, 74/74 intervals on `G`). Each role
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

**G**: 1,180,341,750,044,804,256 charged bytes per endpoint.

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `YR` | `0x200000000000` | `0x210000000000` | 1,099,511,627,776 |
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `YQ_YVIEW` | `0x27ffffffffc0` | `0x282080000000` | 139,586,437,184 |
| `EB` | `0x2a0000000000` | `0x2a2000000000` | 137,438,953,472 |
| `CN` | `0x540000000000` | `0x13af7cec00000` | 253,952,000,000,000 |
| `CNM` | `0x8000000000000` | `0x80aa330b80000` | 11,696,013,312,000 |
| `FWD_W0_PRIV` | `0x880000000000000` | `0x900000000000000` | 36,028,797,018,963,968 |
| `F_W0_PRIV` | `0x1000000000000000` | `0x1100000000000000` | 72,057,594,037,927,936 |
| `G_BATCH_META` | `0xd000000000000000` | `0xd00073b5e553bc20` | 127,225,073,744,928 |
| `REQ_CURSOR_MONITOR` | `0xd0fffffffffff800` | `0xd100000000000000` | 2,048 |
| `REQ_64B` | `0xd100000000000000` | `0xdfe0000000000040` | 1,071,856,711,314,178,112 |

**H**: 4,521,741,593,370,624 charged bytes per endpoint (`2^52.0058 B`).

| Region | Begin | End | Backed bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_INLINE` | `0x7000000000000000` | `0x7001000000000000` | 281,474,976,710,656 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `R2_OVERFLOW` | `0x7ff8000000000000` | `0x8000000000000000` | 2,251,799,813,685,248 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4003008000105000` | 844,974,687,014,912 |
| `HH_OVF` | `0x4200000000000000` | `0x4200100000000000` | 17,592,186,044,416 |
| `NX_OVF` | `0xffa0000000000000` | `0xffa4000000000000` | 1,125,899,906,842,624 |

**T**: Global 256-GiB `BT0`/`BT1` bank (`FAM in {118, 119}`): `274,899,927,040 B` (`T_BYTES`);
global 64-B single-row `BT2` bank (`FAM = 168`): `22,020,160 B` (`T_W2_BYTES`);
compact 64-PiB `E`/`G`/`F`/`FWD`/`A2`/`A3`/`A4`/`A5` bank (`FAM in 96..117`): `72,057,594,059,948,032 B` (`T_64P_BYTES`);
`P1` W0 & W1 256-GiB bank (`FAM in 0..95`): `274,899,927,040 B` (`T_W0_BYTES = T_W1_BYTES`);
`P1` W2 64-B single-row bank (`FAM in 120..167`): `22,020,160 B` (`T_W2_BYTES`);
global `SQ_0` 32-PiB bank (`[0x7400..., 0x7480...)`): `36,028,797,040,984,064 B` (`T_SQ0_BYTES`);
global `SQ_1` 32-PiB bank (`[0x7600..., 0x7680...)`): `36,028,797,040,984,064 B` (`T_SQ1_BYTES`);
global `SQ_2` 64-PiB bank (`[0x7800..., 0x7900...)`): `72,057,594,059,948,032 B` (`T_SQ2_BYTES`).
All 169 `FAM` maps (`T_BANK_REGIONS(FAM)`), `T_SQ0_MEM_REGIONS`, `T_SQ1_MEM_REGIONS`, `T_SQ2_MEM_REGIONS`, `T`'s `builder_stack`
(`[0x800000, 0x810000)`) and `builder_scratch` (`[0x810000, 0x820000)`), and `G`'s `builder_stack`
are checked backed and disjoint by `certificate.py`.

Population: `2^58` arithmetic `G` + 1 controller, `N_REL = 0`, `N_HOME = 2^88` homes, `2^58`
archive banks `B`, `N_T_BT = 3 * 2^64` (`2^65` `BT0`/`BT1` + `2^64` `BT2`), `N_T_64P = 2,197,756,618,156,802,048`, `N_T_W0 = 48 * 2^79`,
`N_T_W1 = 48 * 2^79`, `N_T_W2 = 48 * 2^79`, `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`
(`N_T = 87,042,771,890,474,360,992,956,416`).
Total peak memory is `1,399,433,010,103,796,199,720,306,157,971,250,361,648,288` bytes (`<= 2^140.005823 < 2^142`,
dominated by `N_HOME * H_BYTES = 2^140.0058 B`; total `T` memory is `2^123.8196 B`, `FABRIC_BYTES = 2^108.6795 B`).

## 3. Three-Window Kernels, Direct-Home Atomics, and Measured Instruction Counts

### 3.1 Three-Window Decompositions (`SQ_TBL`, `BT`, `P1`, `E`/`G`, `F`/`FWD`/`A2..A5`)

All five decompositions are verified across 5,000 random 256-bit vectors in `experiment.py` and
end-to-end on 576 real secp256k1 leaves (`2 Y x 48 X x 6` leaves):
0. **`SQ_TBL` (`kernels/leaf.s`, 44 instructions; runs once per incidence in `P1_3WIN`):**
   decomposes 256-bit `z = (z_0, z_1, z_2, z_3)` into `z = c + 2^30*a + 2^143*b` (`c = z[29:0] < 2^30`,
   `a = z[142:30] < 2^113`, `b = z[255:143] < 2^113`, `s = a + b < 2^114`):
   - Computes `adds x16, x12, x14; adc x30, x13, x28`, loads the entire 64-B `xframe` line at `[x29+0..56]` (`e+320..376`) via one `ld64b x20, [\q]` (`\q = x29` on odd `j`, `\q = x15` loaded by `BWDLM` on even `j`) (`x20 = SQ_T0_BASE`, `x21 = SQ_T2_BASE`, `x22 = BT0_BASE+64`, `x23 = 0`, `x24 = BT0_BASE`, `x25..x27 = (P1_W0, P1_W1|mask, P1_W2_AP_LO[j])`), and issues one `st64b x12, [x20]` at `SQ_T0_BASE` to update `(latch_sq0, latch_sq1, latch_sq2) = (x12, x14, x16)` atomically while keeping `x24..x27` intact across `SQ_TBL`.
   - Reads `T_0[a]` via `orr x1, x20, x13, lsl #6; ld64b x12, [x1]` from `SQ_T0 [0x7400..., 0x7480...)`, loading `T_0[a]` into `x12..x15` and word `4` = `SQ_T1_BASE = 0x7600_0000_0000_0000` into `x16`; forms `orr x1, x16, x28, lsl #6` and reads `T_1[b]` into `x16..x19` via `ld64b x16, [x1]` from `SQ_T1 [0x7600..., 0x7680...)`, accumulating `T_0[a] + T_1[b]` into `(x0, x2, x5, x6)` with carry in `x20`.
   - Reads `T_2[s]` via `orr x30, x21, x30, lsl #6; ld64b x12, [x30]` from `SQ_T2 [0x7800..., 0x7900...)` (loading `T_2[s]` into `x12..x15` and word 4 = `#0x10000000`, written by `tbld_sq` `x4 = #0x10000000`, into `x16`), and accumulates into `(x0, x2, x5, x6)` with `adc x20, x20, x16`.
   - Adds `2*c*z` (`mul`/`umulh` + 3 `madd`s) with `(x0, x2, x5, x6)` directly into `(x16, x17, x18, x19)` and high carry `x20` (`x20 <= 2^31 + 2 + 2^28`), then
     folds `delta = x20*C0 - c^2` (`mul x20, x20, x4; msub x20, x12, x12, x20`, unconditionally `0 < delta < 2^64`)
     into `(x17, x16)` via `adds/adc`, leaving `z^2 = (x16, x17, x18, x19)` ready for `P1_3WIN`'s `st64b x16, [x25]`.
1. **`BLK3F_FUSED` (`kernels/leaf.s`, 14 hot insns) + `ROWSG` (`6` hot insns):**
   decomposes `w = (a, q, c, d)` into `(96, 96, 64)` in chained order `BT0 -> BT1 -> BT2`:
   - `P1_3WIN` places `w_- = (x1, x28, x2, x7)` and `w_+ = (x0, x30, x5, x6)` so all 6 latched limbs `(a, c, d)` of both `w_-` and `w_+` sit inside `x0..x7`.
   - `BG` enters with `x24 = BT0_BASE` (`0xfc00_0000_0000_0000`) already live from `SQ_TBL`/`P1_3WIN`; `BHR` enters with `ldr x24, [x3, #144]` loading `BT0_BASE + 64`.
   - `st64b x0, [x24]` atomically latches `(latch[118], latch[119], latch[168])` from `(x1, x2, x7)` at `BT0_BASE + 0` (`BG`) or `(x0, x5, x6)` at `BT0_BASE + 64` (`BHR`); `bfi x24, \q, #6, #32; ld64b x12, [x24]` reads `BT0` (overwriting bit 6 of `+64` in `BHR`!) with word 4 (`x16`) = `BT1_MASKED = 0xffff_ffff_ffff_ffc0`; `bic x29, x16, \q, lsr #26; ld64b x20, [x29]` reads bit-inverted `BT1` with word 4 (`x24`) = `BT2_BASE = 0xfd00_0000_0000_0000`; `adds/adcs/adcs/adc` accumulates `BT0 + BT1`; `ld64b x12, [x24]` reads 1-row `64-B` `BT2` (`FAM 168`) with word 4 (`x16`) = **exact `umulh(d, C0)`**; and `adds/adcs/adcs/adc` accumulates `+ BT2` into `x24..x27` (`y1`), leaving `x16 = exact umulh(d, C0)` untouched for checked `ROWSG` (`adds \a, \a, x16; b.lo 9f; ...`, `E0R = [0, 1 + 2^-31]`).
2. **`P1_3WIN` (`kernels/leaf.s`, `W_P1 = (96, 96, 64)`):**
   consumes `z^2 = (x16..x19)`, `x24 = BT0_BASE`, and the three bases `x25..x27` (`P1_W0`, `P1_W1` pre-masked with `(2^32 - 1) << 6`, `P1_W2 = P1_W2_AP_LO[j]`) directly from `SQ_TBL` (zero second `ld64b` on `xframe`), fuses all three `P1` route latches `(W2=x16, W0=x17, W1=x19)` via one `st64b x16, [x25]` directly at `P1_W0(j)` base, and keeps `x24 = BT0_BASE` live across `P1_3WIN` into `BG` `BLK3F_FUSED`:
   - Window 0 (`R = 32` 1D rows, `256 GiB/bank`, `P1_W01_APERTURE`): `st64b x16, [x25]; bfi x25, x18, #6, #32; ld64b x16, [x25]`.
   - Window 1 (`R = 32` bit-inverted physical rows `~x18[63:32]`, `256 GiB/bank`, `P1_W01_APERTURE`): `bic x26, x26, x18, lsr #26; ld64b x12, [x26]`.
   - Window 2 (`64`-bit single-row `64-B` bank at `P1_W2_AP_LO[j]`, `FAM 120..167`, `0` row bits): `ld64b x12, [x27]`.
   Carry counters `x2 <= 2` (`c3`: `w = 3`) and `x0 <= 3` (`bc`: `w = 4`) are verified in `bank_checks.py`.
3. **`E`, `G` `(86, 85, 85)`, `F`/`FWD` `(45, 89, 89)`, and `K = 6` `A2`/`A3`/`A4`/`A5` `(86, 85, 85)` (`JK48`, `FWD48_ONE`, `K6_PREP_HI`/`K6_PREP_LO`, `WORDS`):**
   169 per-`FAM` route latches `latch[0..168]` keep every `Y`-dependent bank latched across interleaved
   table passes. `JK48` latches `E`/`G`/`F` (`FAM 96..103`, 64-PiB, `R = 45`, `2,048-B` rows) once per `Y`
   via 3 `ST64B` multi-latches on chunk 0 (`+0..255`) and reuses those latched banks across chunks 1..7 (`+256..2047`) via zero-latch
   `KLKA3E_NL`/`KLKA3F_NL`/`KLKA3_NL` (descending triples `15..0` for `E`, even-UP/odd-DOWN tour `PERM_F = (0,2,4,6,8,10,12,14,15,13,11,9,7,5,3,1)` for `F` with stride `<= 3,840 B`, and ascending triples `0..15` for `G` leaving `x3 = e_47 + 192` with 0 extra insns). `FWD48_ONE` (`1,401` hot insns/`Y`) issues 2 `ST64B` writes
   to `T_LATCH + 8*104` and `T_LATCH + 8*112` (latching `FAM 104..117` for `FWD`/`A2`/`A3`/`A4`/`A5`) and evaluates `Q_0..Q_7` via `8 * LKFOLD4` (1,024-B 32-col `FWD`/`A2`/`A3` and 256-B 8-col `A4`/`A5` rows, 8 Montgomery products/`Y`, `2,048-B` `Y_VIEW` frames). Four `K6_PREP_HI` + `K6_PREP_LO` pairs issue 1 `ST64B` write to `T_LATCH + 8*104` (latching `FAM 104..111`, retained across all 8 hexads), read 3-window quartic cofactors `R_0..R_23` (`24` unchecked `madd` folds plus monic `A^4`), and feed `R_PAIR`'s register outputs directly into `LD64B`-fused `SPLIT3_BODY` (`24` unchecked 5-insn `FDX_U` folds) to produce `inv(P_0)..inv(P_23)`.
   `secp_fe.s:WORDS` (`OFFS3_86`, `OFF3FF`, `OFFS3_A2_48`/`A3_48`/`A4_48`/`A5_48`, `1,506` insns/`Y` = `YR_WORDS_NEW`,
   `YR_BLK = 90,530`) writes all 242 populated payload words of the `2,048-B` `Y_VIEW` frame (`201/201` ptr/latch words bit-exact in `bank_checks.py`).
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
  `12,288 = 48 * 256` bytes via `REQPUT_P4`) so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
  `REQ_64B` (`0xd100...`) and `sendh` reads `(H_lo, H_hi, reply_va)` exclusively from `REQ_64B` to return
  all `384` 32-byte messages (`12,288` B) for the `MX = 48` `X_j` values.
- **48-byte `H_LATCH` `STP` + `EM_NL` (`leaf.s`) and 32x-unrolled `ovf_scan` (`route.s`):**
  hot `CASP` emission takes `EMIT = 5` insns/leaf (`stp` into 48-B `H_LATCH` at `0x0c00...` + `bic/casp/cbnz/stp`);
  hoisted cold `CASP` hit takes `+H_HIT_DELTA = 5` insns normal (`6` insns vs `1` `stp`, `+6` saturated, using hoisted `x1 = H_OVF_CUR`, `x21 = #32`, `ldadd x21, x18, [x1]; tbnz x18, #63, hdrop`, `movn x0, #31; stadd x0, [x1]` rollback in `Z / 2^64 Z`, and `ldp x18, x19, [sp, #48]` zero-reload backed by one-time `yboot_yzero` zeroing `[+2032..+2047]`, `fabric.md` Section 2.1). End-of-group 32x-unrolled `ovf_scan` uses `FEAT_CMPBR` `cbhi x20, x12` (`x20 = 1 << 26`)
  at `OVF_SCAN_REC = 129/16 = 8.0625` insns/rec marginal (`OVF_SCAN_GRP = 192`), checking `HH_INLINE[~p[61:19]]`
  (`OVF_IH = 10` verifies both top bits `p[63:62]` via `tst x12, #0xc000000000000000; b.ne`) and chaining
  into `HH_OVF[~p[61:21]]` (`OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`).
- **Single-pool global Phase-0 mining (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`) and `pfilt`/`psel_global`/`ptick`:**
  `xemit_ovf` filters `A(X) < 2^250` (`tst x12, #0xfc00000000000000; b.ne 2f`, `XEMIT_SKIP = 7` insns/pt) and emits 171 contiguous bits `A[249:79]` (`+10` hot / `+11` sat = `XEMIT_EMIT_EXTRA = 11` insns on `S_MINE_EMIT = ceil(S_MINE_TOT * P_A_SMALL_HI)` surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead) into `R2_OVERFLOW` (`HH_INLINE` untouched);
  `ovf_scan_p0` (`OVF_P0_REC = 6`) scans `HH_OVF` only; `pfilt` (`<= 49` insns), callback-safe `ptick`
  (loop state in `x19..x29` with `x20` as output cursor, preserving full 88-bit home IDs -> 90-bit return routes `(H_lo, (2 << 24) | H_hi)`,
  `PF_CAND = 287`), and single-collector `psel_global` (open-addressed `2^23`-slot `CH_TBL` & `A_TBL` hash tables in controller `EB`,
  deterministic worst-case ceiling `PSEL_STATIC_CEILING = 2,533,278,112,284,672 <= PSEL_POOL = 2^52`) select `K_NEED_MINE = 24 * N_POOLS = 786,432`
  globally chain-disjoint, distinct-`A` pairs from `<= TKT_CAP = 2^24` tickets (`NBATCH_MINE = 475,912,000 * 256 = 121,833,472,000`,
  `E_MINE <= 2^119.399846`, `POIS_LT_K < 2^-1148`, `P_FAIL_ALL_POOLS <= 2^-41.1463`, `P_MINE_CAPS <= 2^-41.4260`, `P_BAD_X <= 2^-140.0624`);
  `hh_ovf_clr` (`HH_OVF_CLR_REC = 6`) + `yhome_reset` (`H_RESET_INIT = 20`) restore clean state before Phase 1.
- **128-bit cumulative fixup meter (`ytransport.s:ychunk`):** `DELTA_F = 2^100`, `FIX_BATCH = 296*CH`
  (`K = 6`, `MX = 48`, checked `ROWSG`, `FIX_SITES_Y = (SHX=144, FDX=24, FS=24, BLK=8, RW=96)`), stop guard `DELTA_F - 2*FIX_BATCH`, `METER_CHUNK = 15`, `d_f <= 2^-50.6194`.

### 3.3 Exact Measured vs. Charged Kernel Counts (`experiment.py`)

| Kernel / Operation | Measured (AArch64 sim) | Charged in `certificate.py` | Slack |
| --- | ---: | ---: | ---: |
| `fwd` (2 Ys = 96 inc, 0 fixups; 4x unroll + `K = 6` `FWD48_ONE` `8*LKFOLD4`) | `2,822` | `2,822` (`FWD_INC = 5605/192`, `FWD_FIX = 20`) | `0` |
| `bwd` (2 Ys = 96 inc, 0 fixups; `MX = 48` + `W_BT=(96,96,64)` 14-insn `BLK3F_FUSED` `st64b` + `W_P1=(96,96,64)` direct `P1_W0` `st64b` + `SQ_TBL`+`P1_3WIN` `ld64b` fusion + lazy `K6_PREP_HI`/`K6_PREP_LO` + `JK48` `ST64B` + `Y<->-Y` `P1_3WIN` + `FS`) | `[63,346, 63,634]` | `BWD_INC_EXP = 660.5885` (`BWD_INC_MAX = 63607/96`) | `>= 0` |
| `keys` (2 Ys = 96 inc, 576 leaves, 0 hits; `KEL` `Y_VIEW+1984`, `4^288`-path DAG proved) | `<= 13,283` | `<= 13,283` (worst-case `JPATH`; nominal `2/3`-marginal mean `9415/72`/inc = `KEY_INC(6053/48) + 6*(671/864)`, upper bound `+ 6*JPATH*(2*D_WJ + 1/(r-1))`, `KEY_FIX = 25`) | `>= 0` |
| 48-B `H_LATCH` `STP` + `EM_NL` hot `CASP` emission | `5` / leaf | `EMIT = 5` (`EMIT_INC = 30`) | `0` |
| `hh_cold` hoisted `CASP`-hit overflow delta (`ldp [sp, #48]` + `tbnz #63`, normal / sat) | `5` / `6` | `H_HIT_DELTA = 5` (`+1` sat in `W_DET_MAX`) | `0` |
| `ovf_scan` marginal (64 vs 128 recs, 32x `cbhi`) | `129/16` (`8.0625`) | `OVF_SCAN_REC = 129/16` (`OVF_SCAN_GRP = 192`) | `0` |
| `ovf_chain` visit / `p`-check / emit / `OVF_IH` | `<= 8 / 3 / 7 / 10` | `OVF_CHAIN_VISIT = 8`, `OVF_VER = 3`, `OVF_LS1 = 7`, `OVF_INL_HIT = 10` | `0` |
| Phase-0 `A(X)<2^250` 171-bit `xemit_ovf` (skip / +emit / +sat) | `7` / `+10` / `+11` | `XEMIT_SKIP = 7`, `XEMIT_EMIT_EXTRA = 11` | `>= 0` |
| Phase-0 `ovf_scan_p0` / `hh_ovf_clr` (per rec) | `6 / 6` | `OVF_P0_REC = 6` / `HH_OVF_CLR_REC = 6` | `0` |
| `zero16384` pass (`Z4096`: 4,096 `DC ZVA`, 8 MiB) | `8,194` | `ZERO_PASS = 8,194` (`ZW = 1,048,576`) | `0` |
| `ychunk` 128-bit meter inline overhead | `15` | `15` (`METER_CHUNK`) | `0` |
| `pfilt` + `ptick` (mining candidate, passing, AAPCS64-safe) | `<= 49 + 17 + 13` | `PF_CAND = 79 + 2*104 = 287` | `0` |
| `psel_global` (`2^23`-slot `CH_TBL`/`A_TBL`, `TKT_CAP = 2^24`) | `<= 2,533,278,112,284,672` (static) | `PSEL_POOL = 2^52` (`4,503,599,627,370,496`) | `+1,970,321,515,085,824` |
| `secp_fe.s:WORDS` (`2,048-B` `Y_VIEW` frame, `242` payload / `201` ptr/latch words) | `1,506` | `YR_WORDS_NEW = 1,506` (`YR_BLK = 90,530`) | `0` |
| `8 * tbldk` bank of `n` 2,048-B rows (`E`, `G`, `F`, stride `#2048`) | `34,144 + 5,960 n` | `34,144 + 5,960 n` | `0` |
| `tbld_p1` 16x (1D `P1` W0/W1) & `tbld(x4=2, nrows=1)` (`P1` W2 single-row) | `<= 24 + (7247/512) n`; `26 + 40` | `24 + (7247/512) n` + `E_P1_CARRY`; `26 + 40` | `>= 0` |
| `tbld_sq` 8x branch-on-carry 2nd-order finite-diff (`SQ_0`/`SQ_1`/`SQ_2`) | `<= 36 + (57/4) n` | `36 + (57/4) n` | `0` |
| `tbld` (32v `FWD`/`A2`/`A3` 1,024-B; 8v `A4`/`A5` 256-B) / unified `tbldf_bt1` (`BT0`/`BT1`/`BT2`) | `92 + 640 n`; `26 + 160 n`; `10 + 40 n` | `92 + 640 n`; `26 + 160 n`; `10 + 40 n` | `0` |
| Full LLVM-assembled variants (69/69 exit 0) + analytic | `541,340 + 262,144 = 803,484 B` | `1,048,576 B` (`PROGRAM_BYTES`) | `+245,092 B` |

### 3.4 Shared Table Banks (`T` endpoints): Inventory, Traffic, Build and Memory

**Inventory** (`certificate.py: T_SPEC`, independently verified in `numeric_check.py`):

| table | scope | windows (bits) | row B | bank size | builder, cost/row | total banks |
|---|---|---|---:|---:|---|---:|
| `BT0` (`FAM = 118`, word 4 = `BT1_MASKED`) | global (1 copy) | `96` (`R = 32`) | 64 | 256 GiB | `tbldf_bt1`: 40 | `2^64` |
| `BT1` (`FAM = 119`, inv, word 4 = `BT2_BASE`) | global (1 copy) | `96` (`R = 32`, inv) | 64 | 256 GiB | `tbldf_bt1`: 40 | `2^64` |
| `BT2` (`FAM = 168`, word 4 = exact `umulh(d, C0)`) | global (1 copy) | `64` (`R = 0`, 1-row) | 64 | 64 B | `tbldf_bt1`: 40 | `2^64` |
| `SQ_0` (`SQ_T0` `[0x7400..., 0x7480...)`, word 4 = `SQ_T1_BASE`) | global (1 copy) | `113` (`R = 49`, bank `a[63:0]`) | 64 | 32 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_1` (`SQ_T1` `[0x7600..., 0x7680...)`, word 4 = `0`) | global (1 copy) | `113` (`R = 49`, bank `b[63:0]`) | 64 | 32 PiB | `tbld_sq`: `57/4` | `2^64` |
| `SQ_2` (`SQ_T2` `[0x7800..., 0x7900...)`, word 4 = `#0x10000000`) | global (1 copy) | `114` (`R = 50`, bank `s[63:0]`) | 64 | 64 PiB | `tbld_sq`: `57/4` | `2^64` |
| `P1` W0 (48 x `X_j`, `FAM 0,2..94`) | per-pool (`2^15`) | `96` (`R = 32`, 1D) | 64 | 256 GiB | `tbld_p1`: `7247/512` | `48 * 2^79` |
| `P1` W1 (48 x `X_j`, `FAM 1,3..95`) | per-pool (`2^15`) | `96` (`R = 32`, 1D inv) | 64 | 256 GiB | `tbld_p1`: `7247/512` | `48 * 2^79` |
| `P1` W2 (48 x `X_j`, `FAM 120..167`) | per-pool (`2^15`) | `64` (`R = 0`, 1-row) | 64 | 64 B | `tbld` (2v): 40 | `48 * 2^79` |
| `E`, `G` (`FAM 96..101`) | per-pool (`2^15`) | `86, 85, 85` (`R = 45`) | 2,048 | 64 PiB | `8 * tbldk`: 5,960 | `2 * 2^57` |
| `F` W1, W2 (`FAM 102..103`) | per-pool (`2^15`) | `89, 89` (`R = 45`; W0 64-PiB priv) | 2,048 | 64 PiB | `8 * tbldk`: 5,960 | `2^60` |
| `FWD` W1, W2 (`FAM 104..105`, 32-col `Q_0..Q_7`) | per-pool (`2^15`) | `89, 89` (`R = 46`; W0 32-PiB priv) | 1,024 | 64 PiB | `tbld` (32v): 640 | `2^59` |
| `A2`, `A3` (`FAM 106..111`, 32-col quartic `R_0..23`) | per-pool (`2^15`) | `86, 85, 85` (`R = 46`) | 1,024 | 64 PiB | `tbld` (32v): 640 | `2 * 2^56` |
| `A4`, `A5` (`FAM 112..117`, 8-col quartic `R_0..23`) | per-pool (`2^15`) | `86, 85, 85` (`R = 48`) | 256 | 64 PiB | `tbld` (8v): 160 | `2 * 2^54` |

Total endpoints: `N_T_BT = 3 * 2^64` (`2^65` `BT0`/`BT1` + `2^64` `BT2`), `N_T_64P = 2,197,756,618,156,802,048`, `N_T_W0 = 48 * 2^79`,
`N_T_W1 = 48 * 2^79`, `N_T_W2 = 48 * 2^79`, `N_T_SQ0 = 2^64`, `N_T_SQ1 = 2^64`, `N_T_SQ2 = 2^64`,
`N_T = 87,042,771,890,474,360,992,956,416` (`2^86.1699`). All 169 `FAM` ids plus global `SQ_0`/`SQ_1`/`SQ_2`
map to pairwise-disjoint 88-bit role-`B` indices (`< 2^88`, `fabric.md` Section 1).

**Frame words.** `ENTRY_X = 18 + 14 + 8 = 40` (Row 7) covers the per-`X_j` reordered 64-B `xframe` line at `e+320..376`
(`e+320 = SQ_T0_BASE`, `e+328 = SQ_T2_BASE`, `e+336 = BT0_BASE + 64`, `e+344 = 0`, `e+352 = BT0_BASE`,
`e+360 = P1_W0`, `e+368 = P1_W1` with bit-invert mask `(2^32 - 1) << 6`, `e+376 = P1_W2_AP_LO[j]`), `C0` at
`e+128..136` (`C0, G34_SCRATCH_K6 = 0x2200_0701_0000` for `j = 47`), `e+128` (`G34_SCRATCH_K6` for `j in {5, 11, ..., 41}`), even-`j` `e+632 = e+320`, plus the static `KFC` copy at `e+544..575` of each `640`-B `EB` entry (`t_entry` writes
all frame/pointer words and the 4-word `KFC` copy in AArch64 assembly in `<= 1,056` insns per 48 entries charged).
`secp_fe.s:WORDS` (`OFFS3_86`, `OFF3FF`, `OFFS3_A2_48`/`A3_48`/`A4_48`/`A5_48`) writes all 242 populated payload words of the `2,048-B` `Y_VIEW` frame (`201/201` ptr/latch words verified bit-exact in `bank_checks.py`).

**Aperture traffic (96 incidences = 2 `Y`s, executed by `experiment.py`):**

| table | route stores | `LD64B` |
|---|---:|---:|
| `BT` | 192 | 576 |
| `P1` | 96 | 288 |
| `SQ_0`/`SQ_1`/`SQ_2` | 96 | 288 |
| `E`, `G`, `F` (in `JK48`) | 6 | 512 |
| `K=6` (`FWD`, `A2..A5`) | 6 | 304 |
| all | 396 | 1968 |

That is `41/2 = 20.5000` aperture `LD64B` and `396` `ST64B` multi-latch store instructions
(`192` `BT` `ST64B` + `96` `P1` `ST64B` + `96` `SQ` `ST64B` + `6` `JK48` `ST64B` + `6` `K=6` `T_LATCH` `ST64B`
over 96 inc = `4.125`/inc; zero private `BT2` loads). Over the full horizon the apertures serve at most
`2^130.7934` `LD64B`. Remainder tables `FWD_REM = (0, 1401, 2802, 4203)` (4x unroll) and
`BWD_FIX = 27`, `BWD_REM = (0, 31806)` (2x unroll) match all executed 0- through 5-`Y`
forward runs to the exact instruction and bracket all executed 1- through 3-`Y` backward runs (`bwd_count_min <= c_bwd <= bwd_count`, matching the static maximum). A premium of `k` extra instructions per aperture `LD64B` would raise
the bound by about `0.032` bit per unit of `k`.

**Branch-on-carry build and barrier.** `tbld_p1`, `tbld(x4=2)`, `tbldf_bt1`, and `tbld_sq` build `P1`, `BT`, and `SQ`:
- For `P1` W0 & W1 (`R = 32`, pure 1D `256 GiB/bank`): non-canonical `[0, 2^256)` 16x-unrolled signed-stride `tbld_p1` runs at `<= 24 + (7247/512)*n` + `E_P1_CARRY <= 2^101.4044` (`+ 3*P1_ROWS_TOT` in `W_DET_MAX`, `success.md` Section 7.6). For `P1` W2 (`FAM 120..167`, `1` single 64-B row per bank), `tbld(x4=2, nrows=1)` runs at `26 + 40 = 66` insns/bank.
- For unified `tbld_sq` (`SQ_0` with `x4 = SQ_T1_BASE`, `SQ_1` with `x4 = 0`, `SQ_2` with `x4 = #0x10000000`): exact second differences `step2_i = 2*K_i*2^128 mod p` satisfy `n * step2_i << p`, so each first difference wraps at most once per bank, yielding `<= 36 + (57/4)*n` insns deterministically.
- `table_check.py` verifies `tbldk` (stride `#2048`), `tbld_p1`, `tbld_sq` (both `+64` and `-64` strides across `SQ_0`/`SQ_1`/`SQ_2`, exact wraparound, and high bank `2^64 - 1`), `tbld`, and unified `tbldf_bt1` (verifying words `0..4` across `BT0` word 4 = `BT1_MASKED`, `BT1` word 4 = `BT2_BASE`, and 1-row `BT2` word 4 = exact `umulh(d, C0)` at `10 + 40*n` insns) inside bounded bank intervals on `T`'s 64-KiB `builder_stack`. `bank_checks.py` runs an integrated zero-synthesis 169-FAM builder-to-reader sparse-memory round-trip (`288/288` exact EC leaves) with explicit write-provenance and negative controls. Rows 8 and 9 charge all builds (`2^121.7452` total, including `P1` at `2^121.4081` = `0.0147%` of `E_run` plus `E_P1_CARRY <= 2^101.4044`, global `SQ_0 + SQ_1 + SQ_2` at `2^118.8329`, `E/G/F/FWD/A2..A5` at `2^118.0172`, global `BT` at `2^102.3219`, `BT2_PRIV_BUILD = 0`, `NODES * XTBLD_PRIV` at `2^115.6883`, `N_T * T_NODE` at `2^110.9799`, and `T_BUILD_BARRIER = 2^98.0858`).

## 4. Complete 27-Row Expected Work Accounting

All 27 rows of `E_run` are summed in exact rationals by `certificate.py` over `G = 45,000` groups
(`m_g = floor(Q1GD * (g/45000)^(56/32))`, `Q1GD = 3,968,000,000,000`, `MX = 48`), with `MSG = 256`,
`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, 48 `RESOLVE_RESERVE = 2^21`, 48 `REQ_RESERVE = 4,096`,
and `PAIR_INVERSE_EXC_WORK = 181,750,605,128,105,288,361,208,390`:

| Row | Component | `log2(insns)` upper | Share of `E_run` |
| --- | --- | ---: | ---: |
| 1 | Cold node init + program delivery (`MSG = 256`), `ksel` derivation (`KSEL_BUILD = 1,044,480`) | `114.4263` | `0.0001%` |
| 2 | Retained per-generator setup reserve (`GEN_MUL = 912,688`) | `77.7998` | `0.0000%` |
| 3 | Group & setup messages (`MSG = 256`) | `112.4577` | `0.0000%` |
| 4 | Single-pool global Phase-0 `X`-pair mining (`MX = 48`, `A(X)<2^250` filter, `K_NEED_MINE = 786,432`, `TKT_CAP = 2^24`, per-chain `b_(g,b)`, 96-B `CNM`, `171`-bit `xemit_ovf`, `psel_global`, `PSEL_POOL = 2^52`) | `119.3999` | `0.0036%` |
| 5 | Phase 1-3 coin scalars | `97.4366` | `0.0000%` |
| 6 | Selected `X` setup (`MX = 48`) | `80.5850` | `0.0000%` |
| 7 | `EB` entry `X` & headers (`640`-B `EB`, 48/Y, `ENTRY_X = 40`) | `90.9069` | `0.0000%` |
| 8 | Table construction: private `F`/`FWD` W0 (`XTBLD_PRIV`), shared `E`/`G`/`F` (2,048-B)/`P1 (96,96,64)` (16x `tbld_p1` + `E_P1_CARRY` + `tbld(x4=2)` W2)/`FWD`/`A2`/`A3` (1,024-B)/`A4`/`A5` (256-B)/`SQ_0`/`SQ_1`/`SQ_2` (`W_SQ=(30,113,113)` `tbld_sq`), `N_T * T_NODE`, `T_BUILD_BARRIER`, `POOLREG_INIT` | `121.7676` | `0.0188%` |
| 9 | Global `BT0` + `BT1` + `BT2` `W_BT=(96,96,64)` banks via unified `tbldf_bt1` (`T_BUILD_BT`, zero private `BT2`) | `102.3220` | `0.0000%` |
| 10 | Generator local state init (`NODES * 64`; no relay tables) | `64.0000` | `0.0000%` |
| 11 | Single startup home zeroing: `HH_INLINE` (`256 TiB`) + `HH_OVF` (`16 TiB`) = `272 TiB/H` (`Z4096` `DC ZVA`) | `126.0879` | `0.3762%` |
| 12 | Home cursor/header reset (`HR_INIT = N_HOME * 20`) | `92.3220` | `0.0000%` |
| 13 | Leaf generation + Y staging/transport + batch msg extra (`FWD_INC=5605/192`, `BWD_INC=660.5885`, `KEY_INC=6053/48`, `Y_TRANSPORT=353`) | `134.0675` | `94.9619%` |
| 14 | Fixup extra work (100% checked `ROWSG`, `FIX_SITES_Y=(144,24,24,8,96)`) | `107.7957` | `0.0000%` |
| 15 | Key canonicalization branch paths (`PJ_BASE = 671/864 + ...`, exact `4^288`-path DAG linear expectation) | `126.6694` | `0.5630%` |
| 16 | Direct `CASP` leaf emissions (`EMIT = 5` insns/leaf via 48-B `H_LATCH` `STP`, `EMIT_INC = 30`) | `129.3560` | `3.6246%` |
| 17 | Direct-home 32x `ovf_scan` + hoisted `hh_cold` overflows (`209/16 = 13.0625`/rec, `PAIRM_L2` w/ tight `PHIN_OVF`) + `OVF_CHAIN_VISITS * 8` + `WGG_FIX` | `126.2513` | `0.4214%` |
| 18 | Same-`X` overflow/visits + `EXC_WORK` + `PAIR_INVERSE_EXC_WORK` (`584*(C0+1)*L_CHAIN/(r-1)`) | `87.2322` | `0.0000%` |
| 19 | `ovf_chain` `p[63:19]` checks (`OVF_VER = 3`) + `ovf_inl_hit` `p[63:62]` checks (`4*ELIST*10`) | `120.9090` | `0.0104%` |
| 20 | Candidate listings (`ELIST * max(OVF_INL_HIT, OVF_LS1)`) | `92.9506` | `0.0000%` |
| 21 | Defect rows (`DEFV + DEFK2 + DEFL + DEFJ + DEFWLT` w/ `PHIN_OVF` `1*_WMAIN`, 4-sibling + `4*OVF_INL_HIT`, `D_M = 38,007`, `D_WLT <= 2^-23.0663`) | `121.5817` | `0.0166%` |
| 22 | Candidate resolution (`RESOLVE`: 48 pool `X`s, 48 `2^21` reserves) | `117.4318` | `0.0009%` |
| 23 | Phase-4 generator requests (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 48*REQ_RESERVE`, direct `H <-> G`, 384-msg 12,288-B reply) | `111.5941` | `0.0000%` |
| 24 | Group exchanges + serialized `GO`/`DONE` generic wave tokens (`2*ALLN*MSG`) | `114.4395` | `0.0001%` |
| 25 | Global barriers (`MSG = 256`, `N_HOME = 2^88`) | `118.6733` | `0.0022%` |
| 26 | Phase control | `112.1258` | `0.0000%` |
| 27 | Final discrete-log output | `20.0000` | `0.0000%` |
| **Sum** | **`E_run`** | **`134.141944`** | **`100.0000%`** |
| **Gated** | **`E_total = 256 + p_gate * E_run` (`W = E_total / 1000`)** | **`132.783514`** | **`time_log2 <= 122.817729460723055`** |

## 5. Exact Three-Window Error Bounds, Success Proof, and Verification Scope

`certificate.py` evaluates Lemmas E, F (`E0R = [0, 1 + 2^-31]` for `BT2` word-4 exact `umulh(d, C0)` `ROWSG` on `W_BT = (96, 96, 64)`), K (exact real-error cancellation `_kt_r`/`_table9`), R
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
  `(24, 10, 1)`, `SPLIT3_BODY` `FDX_U` `(12, 2^66, 2)`, exact `P1_3WIN` `c3: w = 3`, `bc: w = 4`, plus `SQ_TBL` `W_SQ = (30, 113, 113)` 3 `madd` lines `SQ_MADD_BAD < 2^-27.83` and
  final `adc x17` wrap `SQ_ADC_BAD < 2^-59.41`; `ROWSG` is 100% checked), 144-mode `P1_3WIN` collapse and 4-regime pole degrees `<= 13/25/63/75`, giving
  **`D_WLT <= 2^-23.0663`** and **`D_M = 38,007`**,
- Cap and defect tails at `Q1GD = 3,968,000,000,000` (`MX = 48`, `NODES = 2^58`, `N_HOME = 2^88`, `N_REL = 0`, `N_POOLS = 2^15`, `G = 45,000`, `G_EXP = 56`, `CAP_H = 2^46`):
  `d_f <= 2^-50.6194`, `d_p2 <= 2^-23.4134`, `d_cl <= 2^-30.7111`, `d_rq <= 2^-21.2599`,
  `d_rl = 0`, `glob <= 2^-23.3935`, giving `lo_run >= 0.999983234373` and `p_gate * lo_run >= 0.39`
  in exact rationals.

Complete self-contained derivations appear in `success.md` (Sections 6-7), `lemmas.md` (`D_SITES`,
`E_FIX`, `D_YGEN`, 256-chain `yround` slack, `D_BATCH`, `d_f`, Lattice Lemma, Lemma R, `NWIN`,
4-strip `KB_C131`, coarse 131-bit `c9_kb_131`, Lemma K w/ `BT2` word 4 exact `umulh(d, C0)`, 48-inc `keys` CFG nominal `2/3`-marginal mean `9415/72` + upper bound,
`OVF_CHAIN_VISITS` and `DEFWLT` with `PHIN_OVF`, and Section 5 Hasse-Weil/Schmidt `D_LAB_SYM/2` + `PAIRM_L2`),
`selected-x.md`, `fabric.md`, and `callbacks.md`. Running `run.py` verifies `certificate.py`, all
69 LLVM 23.1.3 audit units (`encoding-audit.json`), exhaustive `4^288`-path bottom-up DAG proof of `keys` in `bank_checks.py`, `card44_init_n`/4x `fwd`/2x `bwd`/`keys` on 2 real
secp256k1 `Y`s x 48 mined `X`s (`576/576` exact EC leaf matches through 48-B `H_LATCH` `STP`), `SQ_TBL` `W_SQ = (30, 113, 113)` carry drops (`c1..c4`),
the integrated zero-synthesis 169-FAM builder-to-reader round-trip (`288/288` exact EC leaves, including
2,048-B `8*tbldk`, 1,024-B `tbld(x4=32)`, 256-B `tbld(x4=8)`, 64-B `tbld(x4=2)` for single-row `P1_W2` `FAM 120..167`, unified `tbldf_bt1` for `BT0`/`BT1`/`BT2`, 16x `tbld_p1`, and `tbld_sq`), 32x `ovf_scan` rejecting all three `p[63:62]`
mismatch patterns, single-pool Phase-0 171-bit `xemit_ovf -> ovf_scan_p0 -> hh_ovf_clr -> yhome_reset`, direct
`reqh`/`reqh0 -> dlvq -> sendh_from_req`/`sendh` (384-message 12,288-B Phase-4 reply), interleaved 2-sender `generic.s` `SWP` `INBOX_LOCK`
+ `LDAXR`/`WFE` monitor-wakeup verification, `yworker_once`, `pfilt`/`psel_global`/`ptick`, 4x `fwd` across all residues (`n = 0..5`)
and 2x `bwd` (`n = 1..3`), 6 adversarial boundary tests, `Z4096` `zero16384`, `ychunk`, `ycmd_gen`, `yboot_*`,
`ybank_sweep`, 5,000 bit-extraction vectors, 200 `OFFS3_A2_48`/`A3_48`/`A4_48`/`A5_48` + 201/201-word `WORDS` `2,048-B` `Y_VIEW` vectors, `table_check.py`,
`archive_check.py`, `math_checks.py` (incl. 600 random+corner exact `QG+KEC+KFC+NETS+LJ0C` vs `ERRH9`/`ERRL9`, rank-5 GF(1024) `& 31` fiber partition, `p_0 = 1009`, `p_s = 1039`, and `p_1 = 61` checks),
`numeric_check.py`, and 44 negative controls (incl. illegal `ST64B` multi-latch/`T_LATCH`/`BT0`/`P1_W0` target rejection, `xemit_ovf` `A >= 2^250` filter rejection, `H_LATCH`/`T_LATCH`/`SQ_T0`/`SQ_T1`/`SQ_T2` OOB rejection, `yboot_yzero` header-only zeroing `[+2032..+2047]` at `2,048-B` stride, and `hh_cold` `[sp, #48]` poison rejection).

## 6. Full-Horizon Archive, Cold Census, and In-Package Source Storage

The 45,000 group intervals satisfy `m_g = floor(Q1GD * (g/45000)^(56/32))` (`COLD_SCHEDULE = 2,170,600,554,496 < 2^41`);
the maximum group has `154,309,826` chains, fitting 3 of 1,024 archive banks (`2^26` slots each x `2^37 B/chain`).
`PROGRAM_BYTES` reserves `1 MiB` per endpoint (`541,340` LLVM-assembled bytes + `262,144` analytic bytes
= `803,484 B <= 1,048,576 B`). The explicit `2^114` cold protocol allowance dominates
`COLD_EXPLICIT_BOUND` (covering all `2^88` homes, `N_T` table banks, `NODES` generators, one-time
owner `yboot_yzero` of `2^26` Buffer-A headers across `2^48` owners = `2^76 + 2^51` insns, and
`COLD_SCHEDULE`), with `KSEL_BUILD = 1,044,480` charged on top.

The nine runtime sources live in two bounded zlib/base85 archives so every file stays below 65,536 bytes:
`runtime.json` (7 assembly sources + `kernels/a64.py`) and `runtime2.json` (`experiment.py`). `run.py`
restores them in the isolated runner, verifies all SHA-256 hashes and four codec failure controls per
archive, and runs `experiment.py`.

`encoding-audit.json` records 69 independent offline LLVM (`llvm-mc`, Homebrew LLVM 23.1.3) assemblies with
`-triple=aarch64-none-elf -mattr=+lse,+rand,+ls64,+rcpc-immo,+cmpbr -filetype=obj` covering every expanded
instruction of all 7 kernel templates (`leaf.s`: 112,965 insns; `secp_fe.s`: 5,107 including `WORDS` `MX = 48` `2,048-B` framing, unified `tbldf_bt1`, and stride-2048 `tbldk`;
`pointer_init.s`: 353; `ystage.s + ytransport.s`: 1,490 including `yboot_yzero` at `2,048-B` stride `[+2032..+2047]`; `generic.s + route.s`: 12,435 including 16x `tbld_p1`, unified `tbld_sq`, `Z4096` `zero16384`, 32x `ovf_scan`,
`A(X)<2^250`-filtered 171-bit `xemit_ovf`, `psel_global`, `REQPUT_P4` `+12288`, and 4-strip `OVF_IH`) plus all 64 generic role/PE bindings (199 insns = 796 B each): 69/69
exit 0, exact byte match `541,340 B` per endpoint, zero unassembled deltas. The default Python experiment
verifies all 7 input kernel SHA-256 digests, all 5 expanded template SHA-256 digests, and all 64
materialized generic role/PE binding SHA-256 digests and counts against `encoding-audit.json` without
invoking LLVM inside the credential-free container.
