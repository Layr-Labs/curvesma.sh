# Scalar ARMv8.0-A (`-mgeneral-regs-only`) Kernel Architecture, Outer Loop & Verification (v15)

All seven performance-critical arithmetic, conjugation, and control-plane kernels are emitted as strict scalar ARMv8.0-A assembly targeting standard Linux AAPCS64 ([asm_core.py](asm_core.py) + [kernels.py](kernels.py)):
- **General-purpose scalar registers only:** Zero NEON/ASIMD (`v0..v31`, `q0..q31`, `d0..d31`, `s0..s31`) or floating-point instructions ([experiment.py](experiment.py) statically asserts every register operand belongs to `x0..x30, xzr, sp`). Standard Linux AAPCS64 caller-saved registers `x0..x18` (including `x18` as an ordinary GPR in `mul6x6`) are used freely, and all callee-saved registers `x19..x29` and `sp` are preserved and verified bit-exact by the NZCV emulator on every call.
- **Verification Scope Distinction:**
  1. **Container-verified (reproduced inside [experiment.py](experiment.py)):**
     - **Exact static Control-Flow-Graph (CFG) longest-path proof (`verify_all_7_kernels_cfg_bounds`)** directly over all 7 emitted `AsmBuilder` instruction streams — proving exact mathematical maxima over ALL inputs (not just sampled vectors): `root_key_kernel` (`2,377` fast / **`2,760`** full DAG max), `lazy_step_kernel` (`3,330` fast / **`3,713`** full DAG max), `flush_toom6_kernel` (`16,144`), `cyclotomic_sqr_kernel` (`7,656`), `fp12_conj_kernel` (`194`), `hex_step_glue_kernel` (**`595`** hot no-`K[0]`-hit CFG max / **`1,074`** full deterministic CFG max with loop caps `8, 12, 6`), and `exp_update_kernel` (**`970`** at $L_1 \le 26$).
     - **Full instruction-by-instruction NZCV emulation** of all **7** kernels on real BLS12-381 $G_T$ elements (matching reference Python `fp12_mul` / `fp12_conj` / `ref_min_key` bit-exact), BOTH early (`2,673` Ir) AND exact late-branch `slow_min` (`2,760` Ir on `root_key_kernel` and `3,713` Ir on `lazy_step_kernel`!), 4 instruction-level negative-control mutants, 192-bit `CAP_ABORT` across $2^{132}\cdot 20{,}000$ Ir (`16` Ir), exact 6-limb `K mod 3` + `K mod 2^107 == 0` DP tests (incl. multi-carry edge cases), `TRAIL_TIMEOUT`, direct ARM64 **in-kernel 381-bit false-positive rejection & exact detection** on `8-ring L=8` (+ `out_ring_lag` at `[x0, #624]`), exact `s_det = P_0 = 16` Tier-0 overwrite-boundary interaction, `T0 L=16`, `T2 L=256`, and `T5 (P_5 = 2^{17}) L=16,385`, global flat-table `out_byte_off = ShellByteOff[L] + out_rank * stride` verified across all `29,070` states of shells $L=1..4$ plus explicit cross-shell `rank=0` (`L=1` vs `L=2`) ARM64 fetch test, and a **zero-Python-snapshot** end-to-end emulated BLS12-381 walk fetching entries directly from write-once production addresses `lazy_tbl_base + out_byte_off` and `flush_tbl_base + out_byte_off` and verified bit-exact step-by-step against memoryless `ref_F1` across normal steps, mid-block 2-cycle rollback, `flip=1` flush-boundary 2-cycle rollback, mid-block norm-13 materialization, genuine real BLS12-381 8-ring cycle escape, and **zero-pre-materialization `TIER_HIT` (`L_tv_loop`) + full ARM64 1-revolution lazy scan + universal 4-observable symmetric $E_{\text{sym}}(C)$ materialization + `cyclotomic_sqr_kernel` escape** (with live $k \in \{1, 2, 3\}$ cyclic-invariance and exact $x_0$-multiplier $= 2$ checks in [bls12_math.py](bls12_math.py)).
  2. **Local compiler audit (optional inside container if `clang` is present):** All 7 emitted `.s` files compile cleanly with `clang -O3 -arch arm64 -mgeneral-regs-only -Wall -Wextra -Werror -c` (`rc = 0`, zero warnings). If `clang` is not installed in a minimal Python runtime container, [experiment.py](experiment.py) reports `clang_available_in_container: false` accurately without failing.

---

## Kernel & Wrapper Inventory (Exact Static CFG-Proved Scalar ARMv8.0-A Instruction Counts)

| Component | Static CFG Fast / Hot Max (Ir) | Static CFG Full Worst-Case Max (Ir) | Expected / Meter Charge (Ir) | Function |
|---|---:|---:|---:|---|
| `root_key_kernel` | **2,377** (exact DAG) | **2,760** (exact DAG; late `slow_min` hit) | **2,377** (exp) / **2,760** (meter) | Precompute `base[0], base[1]=pi^6(base[0])` + 12-key + folded min |
| `lazy_step_kernel` | **3,330** (exact DAG) | **3,713** (exact DAG; late `slow_min` hit) | **3,330** (exp) / **3,713** (meter) | Norm-paired cyclotomic Winograd 9-mul + 2 `REDC6` + 3-limb H90 12-key |
| `flush_toom6_kernel` | **16,144** (exact DAG) | **16,144** (constant-time) | **16,144** (exp & meter) | 33-mul signed 13-limb Toom-6 + branchless $+2^{448}p$ fix + 12 `REDC7` |
| `cyclotomic_sqr_kernel` | **7,656** (exact DAG) | **7,656** (constant-time) | **7,656** (exp & meter) | 18-mul Granger–Scott cyclotomic squaring in $G_T$ |
| `hex_step_glue_kernel` | **595** (exact CFG no-`K[0]`-hit; meas `583`, walk avg `~436`) | **1,074** (exact CFG loop caps `8,12,6`; meas all-20-FP `1,058`) | **595** (exp) / **1,100** (meter) | 192b meter, exact `K mod 3`/`2^107\|K`/`K[5]>>36`, in-kernel RB, pre-overwrite 381b ring/tier verify, rank, global `out_byte_off` |
| `exp_update_kernel` | ~660 (avg) | **970** (exact CFG $L_1 \le 26$) | **1,060** (exp & meter, `+90`) | Exact 4-limb $(a, b) \bmod r$ update + conditional $\pi^6$ negation |
| `fp12_conj_kernel` | **194** (exact DAG) | **194** (constant-time) | Inside `+300` flush wrapper | Constant-time $\pi^6$ conjugation into scratch `y_conj_tmp` on `flip=1` flush |
| **Outer walk loop (fast path)** | **23** (listed below) | **23** (in-block normal / redir / RB) | **40** (exp & meter, `+17`) | Kernel dispatch, cold-flag check, ping-pong `base[slot][flip]` & `lazy_tbl[off]` |
| **Flush cold-dispatch wrapper** | ~60 (`flip=0`) / **254** (`flip=1`) | **254** (`fp12_conj` 194 + undo save 18 + zero 9 + `ab` copy 8 + slot/args 25) | **300** (exp & meter, `+46`) | Ping-pong slot swap, `flush_undo_vec_hv` save, `fp12_conj_kernel`, reset |
| **Escape cold-dispatch wrapper** | ~320 | $\le 850$ (in-kernel 381b verify delta $\le 505$ + $E_{\text{sym}}$ select + decomp + `2*(a,b) mod r` + reset) | **900** (exp & meter, `+50`; rare $E_{\text{sym}}$ tie-break exp `0.0031` Ir/step) | Verified `RING8_HIT`/zero-pre-mat `TIER_HIT` escape, universal 4-observable $E_{\text{sym}}(C)$ materialization, squaring reset |

---

## Explicit Scalar ARMv8.0-A Outer Walk Loop (23 Ir Fast Path; Charged 40 Ir/Step)

Persistent callee-saved registers across the walk loop: `x19 = state_ptr`, `x20 = key_ptr`, `x21 = tbl_ptr`, `x22 = consts_ptr`, `x23 = base_slots_ptr` (`2 * 1,152 B`), `x24 = lazy_tbl_base`, `x25 = flush_tbl_base`, `x26 = y_slots_ptr` (`2 * 576 B`), `x27 = ab_slots_ptr` (`2 * 64 B`), `x28 = 4853` (static CFG-dominating conservative meter step debit `M_step = 3,713 + 1,100 + 40`). Zero host-side state snapshots are taken anywhere in the loop:

```asm
L_walk_loop:
    mov  x0, x19              //  1: state_ptr
    mov  x1, x20              //  2: key_ptr
    mov  x2, x21              //  3: tbl_ptr
    mov  x3, x28              //  4: M_step conservative meter debit (= 4853 >= 3713 + 1074 + 40)
    bl   _hex_step_glue_kernel // 5: 192b meter, 2c/in-kernel RB, DP, TO, pre-overwrite 381b ring/tier verify, rank, out_byte_off
    ldr  x9,  [x19, #320]     //  6: out_flags
    movz x10, #0x1f3          //  7: cold mask = DP(1)|RING8(2)|TIER(16)|FLUSH(32)|CAP(64)|TO(128)|RB_SLOT(256)
    and  x10, x9, x10         //  8: REDIR(4) and in-block ROLLBACK(8) stay on the fast path!
    cbnz x10, L_cold_dispatch //  9: branch only on flush / DP / ring / tier / cap / timeout / flush-RB
    ldr  x10, [x19, #144]     // 10: total_norm
    cbz  x10, L_norm_zero     // 11: rare cancel back to norm == 0 -> call root_key_kernel
L_do_lazy:
    ldr  x11, [x19, #600]     // 12: cur_slot (0 or 1)
    movz x12, #1152           // 13: sizeof(base_slot)
    madd x0,  x11, x12, x23   // 14: &base_slots[cur_slot][0]
    ldr  x13, [x19, #312]     // 15: out_flip (0 or 1)
    movz x12, #576            // 16: sizeof(base[0])
    madd x0,  x13, x12, x0    // 17: &base_slots[cur_slot][out_flip]
    ldr  x14, [x19, #616]     // 18: out_byte_off (= ShellByteOff[L] + out_rank * 672, global flat-table offset!)
    add  x1,  x24, x14        // 19: &lazy_tbl[ShellByteOff[L]/672 + out_rank] (globally unique across shells L=1..12!)
    mov  x2,  x22             // 20: consts_ptr
    mov  x3,  x20             // 21: key_ptr
    bl   _lazy_step_kernel    // 22: next canonical (K[0..5], j_raw)
    b    L_walk_loop          // 23: repeat
```

---

## Key Arithmetic & Control-Plane Architecture

### 1. Exact 2D-Frobenius Coprime Lattice Observables Extracted from `K[0..5]`
- **Exact 3-way partition selector `r_0` (`K mod 3`):** Computed across all 6 limbs in `hex_step_glue_kernel` via a 7-instruction `ADDS`/`ADCS`/`ADC` carry-fold modulo $2^{64}-1$ (since $2^{64} \equiv 1 \pmod 3$) followed by `UMULH(s, 0xaaaaaaaaaaaaaaab) >> 1` and `s - 3q` $\in \{0, 1, 2\}$ (zero `UMULH` rounding bias!).
- **Exact 107-bit DP predicate (`K mod 2^{107} == 0`):** `(K[0] == 0) && ((K[1] & ((1 << 43) - 1)) == 0)` ($\theta = 2^{-107}$). Coprime to 3 ($\gcd(3, 2^{107}) = 1$), forming exact 2D CRT lattices $\Lambda_3$ and $\Lambda_{3\cdot 2^{107}}$ with zero extra register loads (`x4 = K[0], x5 = K[1]` are already live).
- **25-bit order key `K_ord` (`L = 356`, `bits 356..380`):** `K[5] >> 36` $\in \{0, \dots, 9{,}089{,}119\}$ (`1` `LSR_I #36` + single-register `CMP`), used BOTH for strict-$F_1$ 2-cycle tie-breaking (`K_ord(u) < K_ord(v)`) AND for universal 4-observable symmetric `RING8_HIT` / `TIER_HIT` cycle escapes $E_{\text{sym}}(C)$ (minimizing cyclic `(K_ord, r_0, j_1)` signature in $O(1)$ RAM, with zero inspection of any lower 356 bits of $K$ and zero dependence on trail start $x_0$!). Substituting single-register `K_ord` (`-15` Ir on the longest 2-cycle path) and live-register `DP` (`-1` Ir) offsets `K mod 3` (`+16` Ir) to **zero net change** in `hex_step_glue_kernel` worst-case static CFG lengths (**`595` Ir hot / `1,074` Ir det unchanged!**).

### 2. Zero-6-Limb Hilbert-90 + $(u + 1)/C_3$ 12-Key Engine (`root_key_kernel`: `2,377` Ir & `lazy_step_kernel`: `3,330` Ir)
On BLS12-381, $\gamma_1 = \xi^{(p-1)/6}$ satisfies $N_{\mathbb{F}_{p^2}/\mathbb{F}_p}(\gamma_1) = \zeta_6 \in \mathbb{F}_p$ with $(u + 1)\zeta_6 \equiv C_3 \pmod p$ (`X1 = -(u+1)` = 1 limb, `C3` = 3 limbs = 192 bits). Using Cornacchia's $A_0^2 + A_1^2 \equiv 16\zeta_6 \pmod p$ (`A0, A1` = 191 bits) and Hilbert's Theorem 90, $\theta_{\text{H90}} = 1 + \frac{A_0 + A_1 u}{4}\gamma_1^{-1}$ computes all 12 Frobenius keys $K_j = 4(u+1)\operatorname{Re}(\theta_{\text{H90}} c_1(\pi^j(y))) \bmod p$ with zero 6-limb multiplies (`REDC3` only). `lazy_step_kernel` evaluates $\theta_{\text{H90}} c_1(y_{\text{root}} M(\vec{h}))$ via norm-paired Winograd (`9` 6×6 muls + `2` `REDC6` + 12-key = **3,330 Ir**; `slow_min` tie fallback `+296` Ir, prob $< 2^{-55}$).

### 3. 33-Mul Signed 13-Limb Toom-6 Flush (`16,144` Ir), Cyclotomic Squaring (`7,656` Ir), & `fp12_conj_kernel` (`194` Ir)
- `flush_toom6_kernel` evaluates at 11 points over $\mathbb{F}_{p^2}$ (`33` 6×6 muls), interpolates in signed 13-limb 2's complement (`50` bits headroom), applies branchless $+2^{448}p$ sign-fix, and performs 12 `REDC7` reductions (**16,144 Ir**, constant-time).
- `cyclotomic_sqr_kernel` uses 18-mul Granger–Scott squaring in $G_T$ (**7,656 Ir**, constant-time).
- `fp12_conj_kernel` copies `c0, c2, c4` and branchlessly negates `c1, c3, c5` mod $p$ into `y_conj_tmp` (**194 Ir**, constant-time) so `y_root[old_slot]` is never clobbered on a `flip=1` flush.

### 4. Control Plane & Cold-Dispatch Priority (`hex_step_glue_kernel`: CFG hot max `595` Ir, CFG det max `1,074` Ir charged `1,100` Ir)
State struct (`3,912` bytes, `< 4 KiB` in L1d cache); LUT table (`34,640` bytes = `33.83 KiB` including 14-entry `ShellByteOff[0..13]` at `tbl_ptr + 34528`). In `L_cold_dispatch`, flags are dispatched in strict priority order: **`CAP_ABORT` (bit 6)** $\to$ **`DP_HIT` (bit 0)** (materializes from `ring16_full[(ring_wr_idx-1)&15]`, probes open-addressing DP table with exact-orbit 12-shift verification on any 128-bit tag match, continuing linear probing on false tag collisions!) $\to$ **`TRAIL_TIMEOUT` (bit 7)** (**immediately aborts the entire run and outputs failure**, guaranteeing $\mathcal{U}_{\text{to}} = \emptyset$ identically!) $\to$ **`RING8_HIT` (bit 1) / `TIER_HIT` (bit 4)** $\to$ **`FLUSH_13` (bit 5) / `RB_FLUSH_SLOT` (bit 8)**:
- **192-bit pointwise scalar instruction meter** (`offsets 360..407`, `CAP_ABORT` bit 6 = 64 in `16` Ir; `x3 = M_step = 4,853` Ir).
- **Exact `K mod 3` + 25-bit `K_ord` strict-$F_1$ 2-cycle check & in-kernel 1-step rollback** (`offsets 528..591` `undo_rec`, `592` `was_flush`, `632..775` `flush_undo_vec_hv`): saves 8-word `undo_rec = (h, old_a, old_b, old_hv, old_norm, old_flip, r_sel, j_canon)` before every hex update; on `ROLLBACK_2C` (`L_2c_rb`), restores `vec`, `hv`, `norm`, `prev_flip` (and restores `flush_undo_vec_hv` + sets `RB_FLUSH_SLOT` bit 8 = 256 if the rolled-back step crossed a norm-13 flush!), reads restored vertex $v$'s own `(undo_r_sel, undo_j_canon)`, computes `(undo_r_sel + 1) % 3`, sets `was_redir = 1`, and branches directly into `L_hex_apply` to rank and compute `out_byte_off`.
- **Full 381-bit `ring16_full` (`offsets 776..3335`, 16 slots $\times$ 160 B) + in-kernel pre-write verification (`L_rv_loop`, `out_ring_lag` at `offset 624`):** Hot-path checks `K[0]` against the last 8 keys (`2` Ir `AND + CBZ` when no match). On any `K[0]` match, strictly *before* writing the current vertex into `ring16_full`, `L_rv_loop` clears bit 1, scans lags $1\dots\min(8, s_{\text{det}})$ against all 6 limbs `K[0..5]` in `ring16_full`, and re-sets bit 1 + stores the verified lag at `[x0, #624]` iff all 381 bits match.
- **12-tier geometric ladder + full 381-bit `tier_full[0..11]` (`offsets 3336..3911`, 12 $\times$ 48 B) + in-kernel pre-overwrite verification (`L_tv_loop`):** Periods $P_k \in \{2^4, 2^6, 2^8, 2^{11}, \dots, 2^{35}\}$ (ratio $\le 8\times \implies$ overhead $\le 10L$). Hot-path compares `K[0]` against all 12 slots (`2` Ir `AND + CBZ` when no match). On any `K[0]` match, strictly *before* `L_tier_upd` can overwrite `tier_K0[ti]`/`tier_full[ti]`, `L_tv_loop` clears bit 4, compares all 6 limbs `K[0..5]` against all 12 pre-overwrite entries of `tier_full[0..11]`, and re-sets bit 4 iff a full 381-bit match exists! Zero 64-bit false positives can ever escape `hex_step_glue_kernel`, even on exact checkpoint-overwrite steps $s_{\text{det}} = P_k$.
- **Shell-disambiguated global `out_byte_off` (`offset 616`):** loads `L = total_norm` (`[x0, #144]`) and adds `ShellByteOff[L]` (`tbl_ptr + 34528 + 8*L`, where `ShellByteOff[L] = sum_{m=1}^{L-1} (W[6][m] // 2) * 672` for $L \in \{1..12\}$ and `0` for $L \in \{0, 13\}$) to `out_rank * stride` (`672` for $L \in \{1..12\}$, `1584` for $L = 13$). Every canonical state across shells $L = 1..12$ maps bijectively into `[0, 687,404,128,320)` with zero cross-shell aliasing.
- **Statically CFG-proved worst-case Ir (`verify_all_7_kernels_cfg_bounds`):**
  - **Hot-path (no `K[0]` match) exact CFG max:** **`595` Ir** (measured worst vector `583` Ir; charged **`595` Ir** in `W_exec`!).
  - **Full deterministic (all loops at trip caps `8, 12, 6`) exact CFG max:** **`1,074` Ir** (measured forced all-20-`K[0..4]`-collision vector `1,058` Ir; charged **`1,100` Ir** in conservative meter debit `M_step = 4,853` Ir!).
