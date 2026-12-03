# Scalar ARMv8.0-A (`-mgeneral-regs-only`) Kernel Architecture, Outer Loop & Verification (v7)

All seven performance-critical arithmetic, conjugation, and control-plane kernels are emitted as strict scalar ARMv8.0-A assembly targeting standard Linux AAPCS64 ([asm_core.py](asm_core.py) + [kernels.py](kernels.py)):
- **General-purpose scalar registers only:** Zero NEON/ASIMD (`v0..v31`, `q0..q31`, `d0..d31`, `s0..s31`) or floating-point instructions ([experiment.py](experiment.py) statically asserts every register operand belongs to `x0..x30, xzr, sp`). Standard Linux AAPCS64 caller-saved registers `x0..x18` (including `x18` as an ordinary GPR in `mul6x6`) are used freely, and all callee-saved registers `x19..x29` and `sp` are preserved and verified bit-exact by the NZCV emulator on every call.
- **Verification Scope Distinction:**
  1. **Container-verified (reproduced inside [experiment.py](experiment.py)):** Full instruction-by-instruction NZCV emulation of all **7** kernels on real BLS12-381 $G_T$ elements (matching reference Python `fp12_mul` / `fp12_conj` / `ref_min_key` bit-exact), forced `slow_min` tie execution, 4 instruction-level negative-control mutants (dropped carries & corrupted constants), 192-bit `CAP_ABORT` across $2^{132}\cdot 20{,}000$ Ir (`16` Ir), disjoint DP bit-slice tests (`K[1]` + low 43 bits of `K[2]`), `TRAIL_TIMEOUT`, direct ARM64 **in-kernel 381-bit false-positive rejection & exact detection** on `8-ring L=8` (+ `out_ring_lag` at `[x0, #624]`), **exact `s_det = P_0 = 16` Tier-0 overwrite-boundary interaction** (verifying `L_tv_loop` rejects 64-bit `K[0]` false positives and detects exact 381-bit matches strictly *before* `L_tier_upd` overwrites `tier_full[0]`), `T0 L=16`, `T2 L=256`, and `T5 (P_5 = 2^{17}) L=16,385`, **shell-disambiguated global flat-table `out_byte_off = ShellByteOff[L] + out_rank * stride` verified across all `29,070` states of shells $L=1..4$ plus explicit cross-shell `rank=0` (`L=1` vs `L=2`) ARM64 fetch test**, hot-path worst-case `hex_step_glue_kernel` Ir (`583` Ir $\le 590$ charged) and forced all-20-`K[0..4]`-collision deterministic worst-case Ir (`1,058` Ir $\le 1,100$ charged), worst-case `exp_update_kernel` Ir (`970` Ir), constant-time `fp12_conj_kernel` (`194` Ir), and a **zero-Python-snapshot** end-to-end emulated BLS12-381 walk fetching entries directly from production addresses `lazy_tbl_base + out_byte_off` and `flush_tbl_base + out_byte_off` (with write-once slot ownership checks) and verified bit-exact step-by-step against the memoryless `ref_F1` oracle across normal steps, mid-block 2-cycle rollback, `flip=1` flush-boundary 2-cycle rollback, mid-block norm-13 materialization, a genuine real BLS12-381 8-ring cycle escape, **and a genuine real BLS12-381 `TIER_HIT` (`L_tv_loop`) + full ARM64 1-revolution scan + `argmin K_ord` materialization + `cyclotomic_sqr_kernel` escape**.
  2. **Local compiler audit (optional inside container if `clang` is present):** All 7 emitted `.s` files compile cleanly with `clang -O3 -arch arm64 -mgeneral-regs-only -Wall -Wextra -Werror -c` (`rc = 0`, zero warnings). If `clang` is not installed in a minimal Python runtime container, [experiment.py](experiment.py) reports `clang_available_in_container: false` accurately without failing.

---

## Kernel & Wrapper Inventory (Exact Scalar ARMv8.0-A Instruction Counts)

| Component | Fast / Typical Executed Ir | Worst-Case Executed Ir | Ledger Charge (Ir) | Function |
|---|---:|---:|---:|---|
| `root_key_kernel` | **2,377** | 2,673 (`slow_min`, prob $< 2^{-55}$) | 2,377 (exp) / 2,673 (wc) | Precompute `base[0], base[1]=pi^6(base[0])` + 12-key + folded min |
| `lazy_step_kernel` | **3,330** | 3,626 (`slow_min`, prob $< 2^{-55}$) | 3,330 (exp) / 3,626 (wc) | Norm-paired cyclotomic Winograd 9-mul + 2 `REDC6` + 3-limb H90 12-key |
| `flush_toom6_kernel` | **16,144** | **16,144** (constant-time) | **16,144** | 33-mul signed 13-limb Toom-6 + branchless $+2^{448}p$ fix + 12 `REDC7` |
| `cyclotomic_sqr_kernel` | **7,656** | **7,656** (constant-time) | **7,656** | 18-mul Granger–Scott cyclotomic squaring in $G_T$ |
| `hex_step_glue_kernel` | ~418.9 (walk avg) | **583** hot wc (`s_det=2^{35}` + 12 `tier_full` + 210b tie + `flip=1`) / **1,058** det all-20-FP wc | **590** (exp) / **1,100** (det wc) | 192b meter, disjoint `K[0]`/`DP`/`K_ord`, in-kernel RB, pre-overwrite 381b ring/tier verify, rank, global `out_byte_off` |
| `exp_update_kernel` | ~660 (avg) | **970** (max $L_1=26$, all 12 nonzero, flip=1) | **1,060** (+90 Ir headroom) | Exact 4-limb $(a, b) \bmod r$ update + conditional $\pi^6$ negation |
| `fp12_conj_kernel` | **194** | **194** (constant-time) | Inside `+300` flush wrapper | Constant-time $\pi^6$ conjugation into scratch `y_conj_tmp` on `flip=1` flush |
| **Outer walk loop (fast path)** | **23** (listed below) | **23** (in-block normal / redir / RB) | **40** (+17 Ir headroom) | Kernel dispatch, cold-flag check, ping-pong `base[slot][flip]` & `lazy_tbl[off]` |
| **Flush cold-dispatch wrapper** | ~60 (`flip=0`) / **254** (`flip=1`) | **254** (`fp12_conj` 194 + undo save 18 + zero 9 + `ab` copy 8 + slot/args 25) | **300** (+46 Ir headroom) | Ping-pong slot swap, `flush_undo_vec_hv` save, `fp12_conj_kernel`, reset |
| **Escape cold-dispatch wrapper** | ~320 | $\le 850$ (in-kernel 381b verify delta $\le 510$ + `argmin` + decomp + `2*(a,b) mod r` + reset) | **900** (+50 Ir headroom) | Verified `RING8_HIT`/`TIER_HIT` escape, `argmin K_ord` materialization, squaring reset |

---

## Explicit Scalar ARMv8.0-A Outer Walk Loop (23 Ir Fast Path; Charged 40 Ir/Step)

Persistent callee-saved registers across the walk loop: `x19 = state_ptr`, `x20 = key_ptr`, `x21 = tbl_ptr`, `x22 = consts_ptr`, `x23 = base_slots_ptr` (`2 * 1,152 B`), `x24 = lazy_tbl_base`, `x25 = flush_tbl_base`, `x26 = y_slots_ptr` (`2 * 576 B`), `x27 = ab_slots_ptr` (`2 * 64 B`), `x28 = 4766` (absolute deterministic worst-case normal-step meter increment = `3,626 + 1,100 + 40`). Zero host-side state snapshots are taken anywhere in the loop:

```asm
L_walk_loop:
    mov  x0, x19              //  1: state_ptr
    mov  x1, x20              //  2: key_ptr
    mov  x2, x21              //  3: tbl_ptr
    mov  x3, x28              //  4: ir_step_charge (= 4766 deterministic worst-case)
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

### 1. Three 100% Disjoint Bit-Slices of the 381-bit Canonical Key `K[0..5]`
- **Partition selector `r_0` (`bits 0..63`):** `r_0 = UMULH(K[0], 3)` $\in \{0, 1, 2\}$.
- **107-bit DP predicate (`bits 64..170`):** `(K[1] == 0) && ((K[2] & ((1 << 43) - 1)) == 0)` ($\theta = 2^{-107}$). Completely disjoint from `K[0]` so `DP_HIT` and `r_0` share zero bits!
- **210-bit key-order rank `K_ord` (`bits 171..380`):** `(K[5], K[4], K[3], K[2] >> 43)`, used for strict-$F_1$ 2-cycle tie-breaking (`K_ord(u) < K_ord(v)`) and cycle-escape `argmin`. Completely disjoint from both `r_0` and `DP`!

### 2. Zero-6-Limb Hilbert-90 + $(u + 1)/C_3$ 12-Key Engine (`root_key_kernel`: `2,377` Ir & `lazy_step_kernel`: `3,330` Ir)
On BLS12-381, $\gamma_1 = \xi^{(p-1)/6}$ satisfies $N_{\mathbb{F}_{p^2}/\mathbb{F}_p}(\gamma_1) = \zeta_6 \in \mathbb{F}_p$ with $(u + 1)\zeta_6 \equiv C_3 \pmod p$ (`X1 = -(u+1)` = 1 limb, `C3` = 3 limbs = 192 bits). Using Cornacchia's $A_0^2 + A_1^2 \equiv 16\zeta_6 \pmod p$ (`A0, A1` = 191 bits) and Hilbert's Theorem 90, $\theta_{\text{H90}} = 1 + \frac{A_0 + A_1 u}{4}\gamma_1^{-1}$ computes all 12 Frobenius keys $K_j = 4(u+1)\operatorname{Re}(\theta_{\text{H90}} c_1(\pi^j(y))) \bmod p$ with zero 6-limb multiplies (`REDC3` only). `lazy_step_kernel` evaluates $\theta_{\text{H90}} c_1(y_{\text{root}} M(\vec{h}))$ via norm-paired Winograd (`9` 6×6 muls + `2` `REDC6` + 12-key = **3,330 Ir**; `slow_min` tie fallback `+296` Ir, prob $< 2^{-55}$).

### 3. 33-Mul Signed 13-Limb Toom-6 Flush (`16,144` Ir), Cyclotomic Squaring (`7,656` Ir), & `fp12_conj_kernel` (`194` Ir)
- `flush_toom6_kernel` evaluates at 11 points over $\mathbb{F}_{p^2}$ (`33` 6×6 muls), interpolates in signed 13-limb 2's complement (`50` bits headroom), applies branchless $+2^{448}p$ sign-fix, and performs 12 `REDC7` reductions (**16,144 Ir**, constant-time).
- `cyclotomic_sqr_kernel` uses 18-mul Granger–Scott squaring in $G_T$ (**7,656 Ir**, constant-time).
- `fp12_conj_kernel` copies `c0, c2, c4` and branchlessly negates `c1, c3, c5` mod $p$ into `y_conj_tmp` (**194 Ir**, constant-time) so `y_root[old_slot]` is never clobbered on a `flip=1` flush.

### 4. Upgraded v7 Control Plane (`hex_step_glue_kernel`: `<= 583` Ir hot wc charged `590` Ir; `<= 1,058` Ir det all-20-FP wc charged `1,100` Ir)
State struct (`3,912` bytes, `< 4 KiB` in L1d cache); LUT table (`34,640` bytes = `33.83 KiB` including 14-entry `ShellByteOff[0..13]` at `tbl_ptr + 34528`):
- **192-bit pointwise scalar instruction meter** (`offsets 360..407`, `CAP_ABORT` bit 6 = 64 in `16` Ir).
- **Disjoint strict-$F_1$ 2-cycle check & in-kernel 1-step rollback** (`offsets 528..591` `undo_rec`, `592` `was_flush`, `632..775` `flush_undo_vec_hv`): saves 8-word `undo_rec = (h, old_a, old_b, old_hv, old_norm, old_flip, r_sel, j_canon)` before every hex update; on `ROLLBACK_2C` (`L_2c_rb`), restores `vec`, `hv`, `norm`, `prev_flip` (and restores `flush_undo_vec_hv` + sets `RB_FLUSH_SLOT` bit 8 = 256 if the rolled-back step crossed a norm-13 flush!), reads restored vertex $v$'s own `(undo_r_sel, undo_j_canon)`, computes `(undo_r_sel + 1) % 3`, sets `was_redir = 1`, and branches directly into `L_hex_apply` to rank and compute `out_byte_off`.
- **Full 381-bit `ring16_full` (`offsets 776..3335`, 16 slots $\times$ 160 B) + in-kernel pre-write verification (`L_rv_loop`, `out_ring_lag` at `offset 624`):** Hot-path checks `K[0]` against the last 8 keys (`2` Ir `AND + CBZ` when no match). On any `K[0]` match, strictly *before* writing the current vertex into `ring16_full`, `L_rv_loop` clears bit 1, scans lags $1\dots\min(8, s_{\text{det}})$ against all 6 limbs `K[0..5]` in `ring16_full`, and re-sets bit 1 + stores the verified lag at `[x0, #624]` iff all 381 bits match.
- **12-tier geometric ladder + full 381-bit `tier_full[0..11]` (`offsets 3336..3911`, 12 $\times$ 48 B) + in-kernel pre-overwrite verification (`L_tv_loop`):** Periods $P_k \in \{2^4, 2^6, 2^8, 2^{11}, \dots, 2^{35}\}$ (ratio $\le 8\times \implies$ overhead $\le 10L$). Hot-path compares `K[0]` against all 12 slots (`2` Ir `AND + CBZ` when no match). On any `K[0]` match, strictly *before* `L_tier_upd` can overwrite `tier_K0[ti]`/`tier_full[ti]`, `L_tv_loop` clears bit 4, compares all 6 limbs `K[0..5]` against all 12 pre-overwrite entries of `tier_full[0..11]`, and re-sets bit 4 iff a full 381-bit match exists! Zero 64-bit false positives can ever escape `hex_step_glue_kernel`, even on exact checkpoint-overwrite steps $s_{\text{det}} = P_k$.
- **Shell-disambiguated global `out_byte_off` (`offset 616`):** loads `L = total_norm` (`[x0, #144]`) and adds `ShellByteOff[L]` (`tbl_ptr + 34528 + 8*L`, where `ShellByteOff[L] = sum_{m=1}^{L-1} (W[6][m] // 2) * 672` for $L \in \{1..12\}$ and `0` for $L \in \{0, 13\}$) to `out_rank * stride` (`672` for $L \in \{1..12\}$, `1584` for $L = 13$). Every canonical state across shells $L = 1..12$ maps bijectively into `[0, 687,404,128,320)` with zero cross-shell aliasing.
- **Measured worst-case Ir:**
  - **Hot-path worst case** (`s_det = 2^{35}` overwriting all 12 `tier_full` entries + full 210-bit `K_ord` tie redirect + `ring16_full` write + all 6 hexagons nonzero + `norm 12 -> 13` `flip = 1` flush + `ShellByteOff[13]`, no `K[0]` match): **`583` Ir** (charged **`590` Ir**, `+7` Ir headroom).
  - **Absolute deterministic worst case** (same worst-case path PLUS all 8 `ring16_full` and all 12 `tier_full` slots forced to match `K[0..4]` and differ on `K[5]`, running all 20 cold verification iterations): **`1,058` Ir** (charged **`1,100` Ir** in `ir_normal_det_wc` and the 192-bit meter step charge `4,766` Ir, `+42` Ir headroom).
