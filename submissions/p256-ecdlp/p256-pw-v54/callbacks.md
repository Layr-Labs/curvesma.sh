# Kernel ABIs, Register Maps, and Exact Instruction Counts (`p256-pw-v54`)

All 7 scalar AArch64 assembly files strictly preserve `SP = 0 mod 64` across every static stack-pointer modification (`63` instructions checked, `0` violations) and assemble with zero warnings under Apple `clang 21.0.0 -target aarch64-none-elf -march=armv9.6-a+ls64+lse+rng+cmpbr -Wall -Wextra -Werror`.

---

## 1. `pointer_init.s` (`109` static / `1,429` dynamic insns <= `1,450`)

- **`xframe_init(x0 = G34_SCRATCH_K6)`:** Zero stack usage (`SP` untouched). Populates `[x0 - 9728 .. +4159]`:
  - `[x0 - 9728 .. -3585]`: `AP[0..95]` (`[SQ_T0, SQ_T2, Z_TRIG(j), Z_ACT+256..1024, SQ_T1]`).
  - `[x0 - 3584 .. -513]`: `PAIR_DESC[0..47]` aperture pointers (`+40 = &AP(2m+1)`, `+48 = 0`, `+56 = &AP(2m)`, directly addressable via 1-insn `sub x3, x29, #imm` so `ld64b x12, [x3]` places `&AP(2m)` directly into `x19` and `&AP(2m+1)` into `x17`).
  - `[x0 - 128 .. -65]`: `EM_NL_consts` (`w2|1`, `w3`, `0`, `0`, `H_LATCH`, `HH_MASK = 0x7101_ffff_ffff_f7f0`, `H_OVF_CUR`, `#32`).
  - `[x0 - 64 .. -49]`: `[H_OVF_CUR, #32]` for cold `P256_HH_M`/`P256_HH_P` handlers.
  - `[x0 - 48 .. -17]`: `[SQ_T0_BASE, SQ_T2_BASE, SQ_T1_BASE, x0]`.
  - `[x0 + 0 .. +2047]`: Unified `P256_FOLD[0..17, 27..31]` (`0..17` positive $c \cdot C_0$ with `w4 = 0`; `27..31` negative $c \in \{-5, \dots, -1\}$ storing $(c \cdot C_0) \bmod p$ with `w4 = -1`). The unused interior slots `18..26` host `inv_Q_h[0..15]` at `[x0 + 1152 .. +1663]` (`[x30 - 512 .. -1]` with `x30 = x29 + 1664`) and the 64-B aligned `BWD_PAIR_TAIL` in-place scratch line at `[x0 + 1664 .. +1727]` (`[x30]`).
  - `[x0 + 2048 .. +2111]`: 64-B aligned `R_{2k+1}` + carry + `(SQ_T0, SQ_T2)` spill slot.
  - `[x0 + 2560 .. +4095]`: `R_q_bar[0..47]` per-sub-slice quartic constants.
  - `[x0 + 4096 .. +4159]`: `K448[0..6]` ($\lfloor 2^{704}/p \rfloor - 2^{448}$ for `p256_ffast_448`).

---

## 2. `p256_fe.s` (`1,908` static insns)

- **`fe_red_ct(x0 = dst, x1 = src)` / `fe_add_ct(x0 = dst, x1 = a, x2 = b)` / `fe_sub_ct(x0 = dst, x1 = a, x2 = b)`:** Zero-stack callable branchless canonical $[0, p)$ routines (`15`, `23`, and `23` insns, all preserving callee-saved `x19..x30`, `sp`). `P256_SUB_CAN_BL` saves the subtraction borrow flag into `t4` via `sbc t4, xzr, xzr` (`0` if $a \ge b$, $-1$ if $a < b$) before forming $d + p$, then restores `Z` via `tst t4, t4` before `csel ..., eq`. Live-verified in `bank_checks.py` across 220 corner/random canonical pairs (including $(p - 1, 0)$ and $(0, p - 1)$) and 209 reduction inputs.
- **`fe_sqr_bar_f(x0 = dst, x1 = src)`:** Canonical $2^{-114} x^2 \bmod p$ via 31-insn non-overlapping `P256_SQ_TBL_RAW_H` + `P256_SQ_SQR_NC_H` (`ld64b x0, [x14]`) + `P256_RED_CAN`. Saves and restores `x19, x20` at `[sp, #48]` (strict AAPCS64 callee-saved preservation of `x19..x28`, live-verified in `bank_checks.py`; `64`-B stack frame).
- **`fe_mul_bar_f(x0 = dst, x1 = a, x2 = b)`:** Canonical $2^{-114} ab \bmod p$ (`128`-B frame).
- **`fe_inv_bar(x0 = dst, x1 = src)`:** Exact $R_{\text{SQ}}$-scaled inverse $([x1]/2^{114})^{-1} \cdot 2^{114} \bmod p$ via NIST P-256 addition chain (255 squarings + 13 muls, `320`-B frame). Measured `13,111` insns hot; deterministic worst-case bound including all cold folds `13,111 + 268 * 9 = 15,523 <= 15,600 = INV`.
- **`p256_ffast_448(x0 = dst, x1 = src, x2 = &K448)`:** Computes 7-limb $\lfloor 2^{448} v / p \rfloor$ within $[0, 1]$ ULP and writes `&EM_NL_consts` at `[x0, #56]` (`128`-B frame).
- **`p256_mine_scale(x0 = dst, x1 = src)`:** Exact $2^{-50} x \bmod p$ via 1-word P-256 MontRed of $x \ll 14$ (`33` insns, 0 stack).
- **`p256_words_emit` + `expand_k6_p256` + `YALLOC_B_P256`:** Allocates 4,096-B direct-B `Y_VIEW` slot via atomic `LDADD #1` on `B_META_AP` (clamping bit-63 saturation to `G_YDROP`), writes `F_fast(2 y_Y)`, `x_Y`, `x_Y^4_bar`, `x_Y^6_bar`, `w3`, 128-B `K6` `T_LATCH`, 8 `FWD` blocks, and 24 `R_PAIR` blocks (`192`-B frame).
- **`yround` (`yfwd_chain`, `ybwd_chain`, `ybwd_chain_m`):** 33-point batch affine elliptic curve step ($C + d S$, $d \in \{-16..+16\}$, advancing $C \gets C + [33]S$). Mining mode writes all 33 `m(X)` frames sequentially via cursor `[x29, #2288]`. Measured `YR_BLK = 77,432 <= 84,000` (ordinary, deterministic worst-case with all cold folds `<= 81,284 <= 84,000`), `YR_BLK_MINE = 17,398 <= 20,000` (mining; all 33 `m(X)` outputs live-verified in `bank_checks.py`).

---

## 3. `leaf.s` (`31,902` static insns)

- **`fwd(x0 = n_Y, x1 = YVIEW, x3 = Q_ACC_start, x28 = G_SUB_CONST + 2048*sub, x24..27 = acc_bar)`:** 8 `FWD_BLK_P256` blocks (16 hexads/Y, `128`-B frame, `16` `FWD_FP` + `16` `FWD_FS` cold fold sites). Keeps `acc_bar` live in `x20..x23`, `Q_ACC` cursor live in `x25` (advanced via post-indexed `ldp x0, x1, [x25], #64`), `SQ_T0/T2` live in `x26..x27`, and `Y_VIEW` cursor live in `x30` across all 8 blocks and iterations. Returns cold fold count in `x0`. Exact hot counts: `fwd(0) = 10`, `fwd(n) = 26 + 2814*n` (`FWD_INC = 2814/96 = 469/16 = 29.3125` insns/$X$).
- **`bwd(x0 = n_Y, sp = YVIEW + ((off+n_Y-1)<<12), x6 = Q_ACC_anchor, x3 = w2_base, x24..27 = inv_acc_bar)`:** Zero-fold backward kernel borrowing `sp` as 4,096-B aligned `Y_VIEW` cursor (`sp = 0 mod 64`):
  - 16$\times$-unrolled `BWD_QSTEP` (`170` insns each: keeps `Q_ACC` cursor live in `x30` with pre-indexed `ldp x0, x1, [x30, #-64]!`, unfolded `inv_acc` carry $c \in \{-5, \dots, +4\}$, storing `inv_Q_h[0..15]` in `[x29 + 1152 .. +1663]`, `16` `QLOOP_FS` + `1` `BWD_END_FS` cold fold sites);
  - 24 zero-fold `BWD_RPAIR` (`99` insns each: accumulates $R_{2k}$ directly into `(x20..x23, x25)` with zero register moves and spills `(R_{2k+1}, c, SQ_T0, SQ_T2)` in one `st64b x0, [x28]` to `[x29 + 2048]`);
  - 48 zero-fold `BWD_PAIR_LIVE` (`81` insns) / `BWD_PAIR_SPILL` (`82` insns, reading `R_{2k+1}` and `SQ_T0/T2` in one `ld64b x20, [x3]`, and reading `inv_Q_h[h]` directly at `[x30, #-512..-16]` with zero `add` instructions) + `BWD_PAIR_TAIL` (`363` insns: `ld64b x12, [x3]` places `&AP(2m+1)` in `x17` and `&AP(2m)` in `x19`, signed-carry 1-word `MontMul1` preserves `x17` and `x19`, single in-place 64-B scratch `[x30]` via `st64b x12, [x30]`, `ld64b x12, [x30]`, `st64b x20, [x30]`, and `2 x P256_INC_BODY` [`120` insns each] passing $(c_z, x_7)$ via `stp x28, x7, [x22, #64]` to `Z_TRIG(j)`).
  - Each leaf packs single-word 3-in-1 `q_60 = (L_0[19:0] << 44) | (L_2[43:40] << 40) | (L_1[19:0] << 20) | L_2[19:0]` via two `bfi` instructions and executes `casp` on `HH_INLINE` followed by one `str q_60, [s, #2048]` on CASP win or `P256_HH_M` (`+6` net) / `P256_HH_P` (`+5` net) storing `[t0, t1, q_60, s]` into `R2_OVERFLOW` on CASP loss.
  - Exact hot counts: `bwd(n) = 30 + 26454*n` (`BWD_INC = 26454/96 = 4409/16 = 275.5625` insns/$X$, `FWD + BWD = 304.875` insns/$X$ = **`152.4375` insns/leaf**, `H_HIT_DELTA = 6`, `H_HIT_DELTA_CROSS = 11/2`, `bwd_casp_hit_delta_1Y = 1,056`).

---

## 4. `ystage.s` & `ytransport.s` (`1,101` static insns combined)

- **`ycoin_one` (`ystage.s`) & `ycoin` (`ytransport.s`):** 8-attempt `RNDR` rejection sampler over $[1, r)$ (`P_COIN_FAIL = ((2^{256} - r + 1)/2^{256})^8 < 2^{-255.99}`, expected attempts $1 + 2^{-32}$, bounded by `COIN_SCALAR = 64`).
- **`ybank_begin(x0 = first_k, x1 = n_slots)` / `ybank_seal`:** Initializes `B_META[slot] = (2^{63} - 2^{25}, (1 << 63) | k)` and seals bank read-only.
- **`yalloc_b(x14 = y_tag, x29 = CB)`:** Standalone 25-insn `B_LATCH` + `LDADD #1` allocator with branchless bit-63 clamp to `G_YDROP`.
- **`yconsume(x0 = owner_sub_base, x1 = bank_slot, x2 = done_flag, x3 = k)` / `ychunk`:** Sweeps all `N_SUB = 1,024` sub-slices (`CH = 2^{20}` chunk limit), runs `ycoin`, calls `fwd` per non-empty sub-slice, executes one shared `fe_inv_bar`, reloads 48 quartic `R_q_bar` constants via 6$\times$-unrolled `yc_rel_r` (`24 x ld64b/st64b` from `G_SUB_CONST + 2048*sub + 512` to `G34_SCRATCH_K6 + 2560`, verified `48 + 241 = 289 <= 306 = FB_FIX + 250 = SUB_OVERHEAD` per non-empty sub-slice in `bank_checks.py`), calls `bwd` in LIFO order, and accumulates cold fold counts into the 128-bit lifetime meter `YS[192..207]`. Traps `yc_fatal` (`udf #1`) on stale `B_META` round tag.

---

## 5. `generic.s` & `route.s` (`123,949` static insns combined)

- **`generic_send` / `generic_receive`:** 18-ERG 2-KiB isolated control transport (`SP = 0 mod 64`: `256`-B frame in `generic_send`, `64`-B frame in `generic_receive`).
- **`gate`:** 4-insn constant-time 128-bit unsigned comparison against `K_GATE`.
- **`zero16384`:** 2$\times$8,192 unrolled 4-KiB-stride `DC ZVA` (`ZERO_PASS = 32,770` insns/pass + 1 `ret`).
- **`reqh` / `reqh0` / `dlvq` / `sendh_from_req`:** Direct `H <-> G` candidate resolution preserving 46-bit $k - 1$ in `w2[62:17]` and 58-bit `G_id = (w3[43:0] << 14) | w2[16:3]`.
- **`ovf_scan0` / `ovf_scan`:** `1920x+48` (`40 x 48`) compacted **8-insn** `SWP HH_OVF` scanner (`OVF_SCAN_REC = 15401/1920 = 8.021354`, `OVF_CHAIN_VISIT = 7`). Fast path reads `[q_60, s]` and checks `((q_60_A - q_60_B + (37 << 44)) mod 2^64) < (74 << 44)` (since $D_1$ matches within $H$, `L_2[43:40]` cancels identically, giving zero false negatives). Shared cold verifiers `ovf_ih_shared` (`OVF_INL_HIT = 29`) and `ovf_emit11_shared`/`ovf_emit19_shared` (`OVF_VER = 26`, `OVF_LS1 = 32`) verify exact 44-bit `s` (`x8`) equality on `HH_OVF` hits, non-wrapping $|L_2[19:0]| \le 26$, non-wrapping $|L_1[19:0]| \le 26$, and mod-$2^{20}$ $|L_0[19:0]| \le 36$ before enqueueing to `CAND_BUF`.
- **Phase-0 kernels:** `xemit_ovf` (exact 171-bit contiguous $m[247:77]$ read from `[x1, #392..#415]`), `ovf_scan_p0` (self-contained prologue initializing `x9, x13, x14, x15, x16 = 0x7000_0fff_ffff_f7f0, x20 = 1 << 26` inside `OVF_SCAN_GRP = 190`), `hh_ovf_clr`, `pfilt`, `ptick`, `psel_global`.
- **6 exact branchless P-256 builders:** `tbld_p256_lin` (`137/8`), `tbld_p256_z_torus` (`57/8`), `tbld_p256_z2_u_torus` (`169/8`), `tbld_p256_sq_quad` (`241/8`), `tbld_sq_m0` (`25/8`), `tbld_p256_sq_m2` (`129/8`).

---

## 6. Self-Contained Specifications and Scalar AArch64 Bounds for `GEN_MUL`, `CHAIN_ADD`, `CHAIN_SET`, Phase-0 Mining, and Phase-4 Resolution

All cold/control-plane callbacks priced in `certificate.py` (`GEN_MUL = 912,688`, `CHAIN_ADD = 24,485`, `CHAIN_SET = 2*GEN_MUL + 17*CHAIN_ADD`, Phase-0 mining driver, and Phase-4 resolution) fit inside `PROGRAM_ANALYTIC_BYTES = 262,144 B` (`65,536` scalar instructions, leaving `> 4.1 MiB` of unused `PROGRAM_BYTES = 5 MiB` headroom) and have complete, self-contained NIST P-256 arithmetic specifications and deterministic scalar AArch64 instruction bounds below.

### 6.1 Standalone Constant-Time Field Primitives (Zero `SQ_TBL` Dependency)
Because `GEN_MUL` executes both at generator startup (before `SQ_TBL` exists) and in Phase 0–4, its field layer uses standalone 4-limb Montgomery arithmetic ($R_{256} = 2^{256} \bmod p$, exploiting $p \equiv -1 \pmod{2^{64}}$ so Montgomery quotient digit $m_i = t_0$ with zero multiply and $m_i(p + 1)/2^{64} = m_i(2^{192} - 2^{160} + 2^{128} + 2^{32})$) with zero data-dependent branches or addresses:
- **`fe_add_ct` (`23` insns + `1` `bl` = `24 <= 28` insns):** assembled callable routine in `p256_fe.s:302-311` (`P256_ADD_CAN` `p256_fe.s:25-42`, `16` branchless insns + `4 ldp + 2 stp + ret` = `23` insns; live-verified in `bank_checks.py`).
- **`fe_sub_ct` (`23` insns + `1` `bl` = `24 <= 28` insns):** assembled callable routine in `p256_fe.s:314-323` (`P256_SUB_CAN_BL` `p256_fe.s:62-79`, `16` branchless insns saving borrow via `sbc t4, xzr, xzr` and restoring `Z` via `tst t4, t4` before `csel ..., eq` + `4 ldp + 2 stp + ret` = `23` insns; live-verified in `bank_checks.py` on 220 corner/random canonical pairs including `(p - 1, 0)`).
- **`fe_mul_ct` (`<= 136` insns):** 4-round CIOS Montgomery multiplication interleaving each 4-limb partial product with 1-word P-256 reduction (`(12 + 10) + 3 * (18 + 10) = 106` insns, exploiting $p \equiv -1 \pmod{2^{64}}$ so $m_i = t_0$ with zero multiply) + 5-limb branchless `[0, 2p) -> [0, p)` canonical reduction (`12` insns) + call/frame (`<= 18` insns).
- **`fe_sqr_ct` (`<= 116` insns):** symmetric 4-limb squaring (`42` insns: 6 off-diagonal products doubled + 4 diagonal squares with carry propagation) + 4-round SOS P-256 Montgomery reduction with unsigned carry propagation (`49` insns) + 5-limb branchless `[0, 2p) -> [0, p)` reduction (`12` insns) + call/frame (`<= 13` insns).
- **`fe_inv_ct` (`<= 31,648` insns):** constant-time Fermat inversion $a^{p-2} \bmod p$ using the identical NIST P-256 addition chain as `p256_fe.s:fe_inv_bar` (`255` `fe_sqr_ct` + `13` `fe_mul_ct` + loop/frame `<= 300` = `255*116 + 13*136 + 300 = 31,648` insns). Note $0^{p-2} = 0$, handling $Z = 0$ identically without branching.

### 6.2 Renes–Costello–Batina (2016) Complete Projective `GEN_MUL`, `CHAIN_ADD`, and `CHAIN_SET`
On NIST P-256 ($y^2 z = x^3 - 3 x z^2 + b z^3$, odd prime order $r$, point at infinity $\mathcal{O} = (0 : 1 : 0)$), Renes–Costello–Batina (2016, EUROCRYPT, Algorithms 7 and 9 for $a = -3$) give completely exception-free projective addition and doubling valid identically for $P + Q$, $P + P$, $P + \mathcal{O}$, $\mathcal{O} + Q$, $\mathcal{O} + \mathcal{O}$, and $P + (-P) = \mathcal{O}$ with zero branches (live-verified on all edge cases and random NIST P-256 points in `math_checks.py`):
- **`ec_add_rcb(P1, P2)` (RCB-2016 Algorithm 7, `a = -3`, constant `b`):** `14` `fe_mul_ct` (12 general + 2 multiplications by `b`) + `29` `fe_add_ct`/`fe_sub_ct` + frame/load/store `<= 128` = `14*136 + 29*28 + 128 = 2,844` insns.
- **`ec_dbl_rcb(P1)` (RCB-2016 Algorithm 9, `a = -3`, constant `b`):** `10` `fe_mul_ct` (8 general + 2 multiplications by `b`) + `3` `fe_sqr_ct` + `21` `fe_add_ct`/`fe_sub_ct` + frame `<= 112` = `10*136 + 3*116 + 21*28 + 112 = 2,408` insns.
- **Constant-time 4-bit fixed-window `GEN_MUL(k, P)` (`<= 886,048 < 912,688`):**
  1. Precompute projective table $T[0] = (0:1:0)$, $T[1] = (P_x:P_y:1)$ (selecting $(0:1:0)$ via `csel` if $P = \mathcal{O}$), and $T[w] = \texttt{ec\_add\_rcb}(T[w - 1], T[1])$ for $w = 2, \dots, 15$: `14 * 2,844 = 39,816` insns.
  2. Set $R = (0:1:0)$ and sweep all `64` 4-bit nibbles $w_i = (k \gg 4i) \mathbin{\&} 15$ ($i = 63, \dots, 0$):
     - For $i < 63$: `4` calls to `ec_dbl_rcb` (`63 * 4 * 2,408 = 606,816` insns);
     - Constant-time linear scan over all 16 entries $T[0..15]$ (`12` limbs/entry, `20` insns/entry = `320` insns/window $\implies$ `64 * 320 = 20,480` insns, zero secret-dependent addresses or branches);
     - `1` call to `ec_add_rcb(R, T_{sel})` (`64 * 2,844 = 182,016` insns).
  3. Final constant-time affine conversion `(X * Z^{-1}, Y * Z^{-1})` via `fe_inv_ct` (`31,648`) + `2 fe_mul_ct` (`272`) + loop/frame (`<= 5,000`) = `36,920` insns.
  - **Deterministic total:** `39,816 + 606,816 + 20,480 + 182,016 + 36,920 = 886,048 < 912,688 = GEN_MUL`. Because every instruction, branch, and address depends only on loop counters and never on $k$, `GEN_MUL` preserves exact constant-time scalar hiding (`success.md` Section 1.4).
- **`CHAIN_ADD(P1, P2)` (`<= 18,841 < 24,485`):** Invoked only after `T_SQ_BARRIER` builds global `SQ_TBL`: runs `ec_add_rcb` (`2,844` insns) followed by `fe_inv_bar` (`<= 15,600` insns deterministic worst case) + `2 fe_mul_ct` (`272`) + frame (`125`) = `18,841 < 24,485 = CHAIN_ADD`.
- **`CHAIN_SET(x0 = CB, x1 = CN64)` (`<= 2*GEN_MUL + 17*CHAIN_ADD`):** Reads 64-B coin pair `(c, s)` from `[x1]` (or `(b, c, s)` in Phase-0), computes affine base point $C = [c]P$ (or $[c]P + [b]Q$ using an additional `GEN_MUL + CHAIN_ADD`, billed explicitly in `GEN_MINE_Y`) and step $S = [s]P$ via `2 * GEN_MUL`, then constructs the `17` affine offsets $[2]S, \dots, [16]S, [33]S$ stored in the chain block `CB` via `17 * CHAIN_ADD` (or even faster with 1 single Montgomery batch inversion of all 17 $Z$-coordinates, costing `91,148 << 17 * 24,485 = 416,245`).

### 6.3 Phase-0 Mining Callback (`yworker_once` Kind 5, `GEN_MINE_NODE`, `ROUTE_MINE`)
Dispatched by `ystage.s:yworker_once` (kind `5`), each generator `G` runs `NBATCH_MINE = 44,646,400,000` mining batches grouped into blocks of `YB = 256` chains:
1. For each chain in the block: executes `3` calls to 8-attempt `ycoin_one` (`3 * COIN_SCALAR`) for `(b, c, s)`, archives `(b, c, s)` to `CNM`, and initializes `C = [c]P + [b]Q`, `S = [s]P`, and `[2]S..[16]S, [33]S` via `CHAIN_SET + GEN_MUL + CHAIN_ADD` (`96` control insns).
2. Runs `YR_MINE = 992` iterations of `p256_fe.s:yround` in mining mode (`YR_FIX` per 256-chain block + `YR_BLK_MINE = 20,000 >= 17,398` measured per chain), producing `33` scaled values $m(X) = 2^{-50} x(X) \bmod p$ per round (`32,736` points/chain).
3. For each point, runs `route.s:xemit_ovf` (`XEMIT_SKIP = 7` on filter miss $m \ge 2^{248}$, `+ XEMIT_EMIT_EXTRA = 11` on hit writing 32-B record `[t0, t1, q, p]` to Home `R2_OVERFLOW` via `H_LATCH` and `H_OVF_CUR`).
4. After a global `BARRIER`, Homes run `ovf_scan_p0` (`OVF_SCAN_GRP = 190`, `OVF_P0_REC = 6`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 8`), `pfilt`, `RESOLVE + 2*REQ_SERVE + PF_CAND`, and `ptick` to stream valid mined pairs ($0 < m(X_2) - m(X_1) < 2^{63}$, distinct chains) into the root collector `psel_global` (`PSEL_STATIC_CEILING`), which deduplicates chain IDs and $x$-coordinates across all `512` GF(32) pools (`K_NEED_MINE = 24,576` pairs), broadcasts selected $X$-tables (`NODES * MX * 4 * MSG`), and clears `HH_OVF` via `hh_ovf_clr` and `HR_INIT`. Every step is summed explicitly in `certificate.py:GEN_MINE_NODE` and `ROUTE_MINE`.

### 6.4 Phase-4 `H-final`, Candidate Resolution (`REQ_SERVE`, `RESOLVE`), and Whole-Group Stop
After `ystage.s:ygroup_run` returns `0` for group $g$:
1. **Home scan (`WGG_FIX`, Row 16–19):** Each Home `H` executes `route.s:ovf_scan0` / `ovf_scan` across all `R2_OVERFLOW` records accumulated in group $g$, enqueueing every 3-channel match (`+-26, +-26, +-36`, matching 44-bit `s`) into `H_HCC_CAND` (`CAND_CAP = 2^{36}`).
2. **Direct `H -> G` request (`reqh`/`dlvq`) & generator service (`REQ_SERVE = 2^{10} + 2*GEN_MUL + CHAIN_ADD + MX*4096`):** For each candidate pair `(w2_A, w3_A, w2_B, w3_B)`, Home forwards 64-B requests directly to the two source generators `G_A, G_B`. Each generator looks up `(c, s)` in `CN` at round $k - 1 = w_2[62:17]$, reconstructs $Y_u = C + \delta(u) S = [c + \delta(u) s]P$ via `2 * GEN_MUL + CHAIN_ADD` (plus constant-time scalar linear algebra `<= MX * 4096`), and returns the affine point $Y_u$ and scalar coefficients `(a_Y, b_Y = 0)` together with its `MX = 96` selected $X$-point coefficients `(a_{X_j}, b_{X_j})` (already hidden by constant-time `GEN_MUL` in Phase-0) via `sendh_from_req`.
3. **Candidate resolution & both-sign extraction (`RESOLVE = 2*CAND_ITEM + 1 + MX*2^{21}`):** Home evaluates the $2 M_X = 192$ candidate leaves $Z = X_j \pm Y_u$ for both records (`2 * MX * CAND_LEAVES`, `CAND_LEAVES = 2 * CHAIN_ADD + 4 * MULX`), scans all $(2 M_X)^2$ leaf pairs (`(MX * LEAVES)^2 * 600`) for exact $x(Z_A) = x(Z_B)$, and on any match evaluates **both signs** $\varepsilon \in \{+1, -1\}$:
   $$x = (a_A - \varepsilon a_B)(\varepsilon b_B - b_A)^{-1} \bmod r \qquad (\varepsilon b_B \not\equiv b_A \pmod r),$$
   via `mod r` inversion (`192 * 200` insns) followed by constant-time verification $[x]P \stackrel{?}{=} Q$ via `GEN_MUL` (`2 * (192 * 200 + GEN_MUL)`).
4. **Whole-group stop & output (`EXCH_ROW`, `BARRIER`, `OUTPUT = 2^{20}`):** Homes aggregate the 1-bit `found` flag and winning 256-bit scalar $x$ up the `EXCH_ROW` reduction tree to the root controller, followed by `BARRIER` synchronization (`9` barriers/group). If `found == 1`, the root controller outputs $x$ (`OUTPUT = 2^{20}`) and halts immediately without generating coins or archive entries for any subsequent group $g' > g$.
