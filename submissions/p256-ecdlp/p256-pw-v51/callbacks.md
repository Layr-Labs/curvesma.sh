# Kernel ABIs, Register Maps, and Exact Instruction Counts (`p256-pw-v51`)

All 7 scalar AArch64 assembly files strictly preserve `SP = 0 mod 64` across every static stack-pointer modification (`63` instructions checked, `0` violations) and assemble with zero warnings under Apple `clang 21.0.0 -target aarch64-none-elf -march=armv9.6-a+ls64+lse+rng+cmpbr -Wall -Wextra -Werror`.

---

## 1. `pointer_init.s` (`109` static / `1,429` dynamic insns <= `1,450`)

- **`xframe_init(x0 = G34_SCRATCH_K6)`:** Zero stack usage (`SP` untouched). Populates `[x0 - 9728 .. +4159]`:
  - `[x0 - 9728 .. -3585]`: `AP[0..95]` (`[SQ_T0, SQ_T2, Z_TRIG(j), Z_ACT+256..1024, SQ_T1]`).
  - `[x0 - 3584 .. -513]`: `PAIR_DESC[0..47]` aperture pointers (`+40 = &AP(2m)`, `+48 = &AP(2m+1)`, directly addressable via 1-insn `sub x3, x29, #imm`).
  - `[x0 - 128 .. -65]`: `EM_NL_consts` (`w2|1`, `w3`, `0`, `0`, `H_LATCH`, `HH_MASK = 0x7101_ffff_ffff_f7f0`, `H_OVF_CUR`, `#32`).
  - `[x0 - 64 .. -49]`: `[H_OVF_CUR, #32]` for cold `P256_HH_M`/`P256_HH_P` handlers.
  - `[x0 - 48 .. -17]`: `[SQ_T0, SQ_T2, SQ_T1, G34_SCRATCH_K6]`.
  - `[x0 + 0 .. +2047]`: Unified `P256_FOLD[0..31]` (`0..17` positive $c \cdot C_0$ with `w4 = 0`; `27..31` negative $c \in \{-5, \dots, -1\}$ storing $(c \cdot C_0) \bmod p$ with `w4 = -1`).
  - `[x0 + 2048 .. +2559]`: `inv_Q_h[0..15]` scratch.
  - `[x0 + 2560 .. +4095]`: `R_q_bar[0..47]` per-sub-slice quartic constants.
  - `[x0 + 4096 .. +4159]`: `K448[0..6]` ($\lfloor 2^{704}/p \rfloor - 2^{448}$ for `p256_ffast_448`).

---

## 2. `p256_fe.s` (`1,847` static insns)

- **`fe_sqr_bar_f(x0 = dst, x1 = src)`:** Canonical $2^{-114} x^2 \bmod p$ via 31-insn non-overlapping `P256_SQ_TBL_RAW_H` + `P256_SQ_SQR_NC_H` (`ld64b x0, [x14]`) + `P256_RED_CAN`. Saves and restores `x19, x20` at `[sp, #48]` (strict AAPCS64 callee-saved preservation of `x19..x28`, live-verified in `bank_checks.py`; `64`-B stack frame).
- **`fe_mul_bar_f(x0 = dst, x1 = a, x2 = b)`:** Canonical $2^{-114} ab \bmod p$ (`128`-B frame).
- **`fe_inv_bar(x0 = dst, x1 = src)`:** Exact $R_{\text{SQ}}$-scaled inverse $([x1]/2^{114})^{-1} \cdot 2^{114} \bmod p$ via NIST P-256 addition chain (255 squarings + 13 muls, `320`-B frame). Measured `13,111` insns; certificate bound `INV = 15,600`.
- **`p256_ffast_448(x0 = dst, x1 = src, x2 = &K448)`:** Computes 7-limb $\lfloor 2^{448} v / p \rfloor$ within $[0, 1]$ ULP and writes `&EM_NL_consts` at `[x0, #56]` (`128`-B frame).
- **`p256_mine_scale(x0 = dst, x1 = src)`:** Exact $2^{-50} x \bmod p$ via 1-word P-256 MontRed of $x \ll 14$ (`33` insns, 0 stack).
- **`p256_words_emit` + `expand_k6_p256` + `YALLOC_B_P256`:** Allocates 4,096-B direct-B `Y_VIEW` slot via atomic `LDADD #1` on `B_META_AP` (clamping bit-63 saturation to `G_YDROP`), writes `F_fast(2 y_Y)`, `x_Y`, `x_Y^4_bar`, `x_Y^6_bar`, `w3`, 128-B `K6` `T_LATCH`, 8 `FWD` blocks, and 24 `R_PAIR` blocks (`192`-B frame).
- **`yround` (`yfwd_chain`, `ybwd_chain`, `ybwd_chain_m`):** 33-point batch affine EC step ($C + d S$, $d \in \{-16..+16\}$, advancing $C \gets C + [33]S$). Mining mode writes all 33 `m(X)` frames sequentially via cursor `[x29, #2288]`. Measured `YR_BLK = 77,432 <= 84,000` (ordinary), `YR_BLK_MINE = 17,398 <= 20,000` (mining; all 33 `m(X)` outputs live-verified in `bank_checks.py`).

---

## 3. `leaf.s` (`32,592` static insns)

- **`fwd(x0 = n_Y, x1 = YVIEW, x3 = Q_ACC_start, x28 = G_SUB_CONST + 2048*sub, x24..27 = acc_bar)`:** 8 `FWD_BLK_P256` blocks (16 hexads/Y, `128`-B frame, `16` `FWD_FP` + `16` `FWD_FS` cold fold sites). Returns cold fold count in `x0`. Exact hot counts: `fwd(0) = 10`, `fwd(n) = 20 + 2921*n` (`FWD_INC = 2921/96 = 30.4271` insns/$X$).
- **`bwd(x0 = n_Y, sp = YVIEW + ((off+n_Y-1)<<12), x6 = Q_ACC_anchor, x3 = w2_base, x24..27 = inv_acc_bar)`:** Zero-fold backward kernel borrowing `sp` as 4,096-B aligned `Y_VIEW` cursor (`sp = 0 mod 64`):
  - 16$\times$-unrolled `BWD_QSTEP` (unfolded `inv_acc` carry $c \in \{-5, \dots, +4\}$ across the loop, `16` `QLOOP_FS` + `1` `BWD_END_FS` cold fold sites);
  - 24 zero-fold `BWD_RPAIR` (`99` insns each, keeping $R_{2m}$ live with zero fold);
  - 48 zero-fold `BWD_PAIR_EVAL_LO/HI` (77-insn unfolded `LF_SQ_MUL_UF` with $c_{\text{out}} \in \{-5, \dots, +4\}$, signed-carry 1-word `MontMul1` via `mul`/`smulh`/`adds`/`adc` producing $c_{\text{out}} \in \{-3, \dots, +3\}$, zero-fold $z_{2m+1}$ [$c \in \{-5..+4\}$] and $z_{2m}$ [$c_z \in \{-9..+7\}$], and `2 x P256_INC_BODY` [`122` insns each] passing $(c_z, x_7)$ via `stp x28, x7, [x22, #64]` to `Z_TRIG(j)`).
  - Each leaf packs single-word 3-in-1 `q_60 = (L_0[19:0] << 44) | (L_2[43:40] << 40) | (L_1[19:0] << 20) | L_2[19:0]` via two `bfi` instructions and executes `casp` on `HH_INLINE` followed by one `str q_60, [s, #2048]` on CASP win or `P256_HH_M` (`+6` net) / `P256_HH_P` (`+5` net) storing `[t0, t1, q_60, s]` into `R2_OVERFLOW` on CASP loss.
  - Exact hot counts: `bwd(n) = 30 + 27043*n` (`BWD_INC = 27043/96 = 281.6979` insns/$X$, `FWD + BWD = 312.125` insns/$X$ = **`156.0625` insns/leaf**, `H_HIT_DELTA = 6`, `H_HIT_DELTA_CROSS = 11/2`, `bwd_casp_hit_delta_1Y = 1,056`).

---

## 4. `ystage.s` & `ytransport.s` (`1,101` static insns combined)

- **`ycoin_one` (`ystage.s`) & `ycoin` (`ytransport.s`):** 8-attempt `RNDR` rejection sampler over $[1, r)$ (`P_COIN_FAIL = ((2^{256} - r + 1)/2^{256})^8 < 2^{-255.99}`, expected attempts $1 + 2^{-32}$, bounded by `COIN_SCALAR = 64`).
- **`ybank_begin(x0 = first_k, x1 = n_slots)` / `ybank_seal`:** Initializes `B_META[slot] = (2^{63} - 2^{25}, (1 << 63) | k)` and seals bank read-only.
- **`yalloc_b(x14 = y_tag, x29 = CB)`:** Standalone 25-insn `B_LATCH` + `LDADD #1` allocator with branchless bit-63 clamp to `G_YDROP`.
- **`yconsume(x0 = owner_sub_base, x1 = bank_slot, x2 = done_flag, x3 = k)` / `ychunk`:** Sweeps all `N_SUB = 1,024` sub-slices (`CH = 2^{20}` chunk limit), runs `ycoin`, calls `fwd` per non-empty sub-slice, executes one shared `fe_inv_bar`, reloads 48 quartic `R_q_bar` constants via 6$\times$-unrolled `yc_rel_r` (`24 x ld64b/st64b` from `G_SUB_CONST + 2048*sub + 512` to `G34_SCRATCH_K6 + 2560`, verified `<= SUB_OVERHEAD = 300 = FB_FIX + 250` per non-empty sub-slice in `bank_checks.py`), calls `bwd` in LIFO order, and accumulates cold fold counts into the 128-bit lifetime meter `YS[192..207]`. Traps `yc_fatal` (`udf #1`) on stale `B_META` round tag.

---

## 5. `generic.s` & `route.s` (`123,949` static insns combined)

- **`generic_send` / `generic_receive`:** 18-ERG 2-KiB isolated control transport (`SP = 0 mod 64`: `256`-B frame in `generic_send`, `64`-B frame in `generic_receive`).
- **`gate`:** 4-insn constant-time 128-bit unsigned comparison against `K_GATE`.
- **`zero16384`:** 2$\times$8,192 unrolled 4-KiB-stride `DC ZVA` (`ZERO_PASS = 32,770` insns/pass + 1 `ret`).
- **`reqh` / `reqh0` / `dlvq` / `sendh_from_req`:** Direct `H <-> G` candidate resolution preserving 46-bit $k - 1$ in `w2[62:17]` and 58-bit `G_id = (w3[43:0] << 14) | w2[16:3]`.
- **`ovf_scan0` / `ovf_scan`:** `1920x+48` (`40 x 48`) compacted **8-insn** `SWP HH_OVF` scanner (`OVF_SCAN_REC = 15401/1920 = 8.021354`, `OVF_CHAIN_VISIT = 7`). Fast path reads `[q_60, s]` and checks `((q_60_A - q_60_B + (37 << 44)) mod 2^64) < (74 << 44)` (since $D_1$ matches within $H$, `L_2[43:40]` cancels identically, giving zero false negatives). Shared cold verifiers `ovf_ih_shared` (`OVF_INL_HIT = 29`) and `ovf_emit11_shared`/`ovf_emit19_shared` (`OVF_VER = 26`, `OVF_LS1 = 32`) verify exact 44-bit `s` (`x8`) equality on `HH_OVF` hits, non-wrapping $|L_2[19:0]| \le 26$, non-wrapping $|L_1[19:0]| \le 26$, and mod-$2^{20}$ $|L_0[19:0]| \le 36$ before enqueueing to `CAND_BUF`.
- **Phase-0 kernels:** `xemit_ovf` (exact 171-bit contiguous $m[247:77]$ read from `[x1, #392..#415]`), `ovf_scan_p0` (self-contained prologue initializing `x9, x13, x14, x15, x16 = 0x7000_0fff_ffff_f7f0, x20 = 1 << 26` inside `OVF_SCAN_GRP = 190`), `hh_ovf_clr`, `pfilt`, `ptick`, `psel_global`.
- **6 exact branchless P-256 builders:** `tbld_p256_lin` (`137/8`), `tbld_p256_z_torus` (`57/8`), `tbld_p256_z2_u_torus` (`169/8`), `tbld_p256_sq_quad` (`241/8`), `tbld_sq_m0` (`25/8`), `tbld_p256_sq_m2` (`129/8`).
