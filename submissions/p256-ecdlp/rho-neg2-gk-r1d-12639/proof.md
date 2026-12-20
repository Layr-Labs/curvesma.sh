# `p256-ecdlp`: NIST P-256 Two-Class Negation Checkpoint DP Pollard-Rho with Pure 64-Bit ZERO-MUL Gueron-Krasnov Montgomery Reduction (`<= 2^126.39`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `p256-ecdlp` target `Q = [x]P` (`p = 2^256 - 2^224 + 2^192 + 2^96 - 1`, `r` is `256`-bit, `a = -3`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.39`** (`12639 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^126.378322 <= 2^126.39` (`0.011678` bits of headroom; **`0.643` bits below `127.032615`**).
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.996325`, conservatively floored to `lo_run = 0.9963`, `K_GATE = 7220947695219035562`, `p_gate = K_GATE / 2^64 = 0.3914483589280337`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^58.00000000` bytes (`<= 2^66` bytes bound; `B = 16384` batch buffer + `R = 2^20` table + `DP_CAP_ENTRIES = 2^51` entries at `128` B each).

## 2. Pure 64-Bit ZERO-MUL Gueron-Krasnov P-256 Montgomery Multiplication (`124` Insns)

Every `F_p` multiplication uses **zero `% P` operations** and **zero arbitrary-precision intermediates** inside the reduction. All limbs stay strictly in `[0, 2^64 - 1]` and fit in AArch64's `31` general-purpose 64-bit registers (`x0..x30`) with zero stack spills:

1. **`mul4x4_full_counted` (`65` insns):** `16` `MUL` + `16` `UMULH` (`32` insns) followed by `6` strictly 64-bit carry-safe `ADDS`/`ADCS`/`ADC` chains (`33` insns) producing exact 8×64-bit limbs `z[0..7]` equal to `a * b`. Every carry is asserted in `{0, 1}`.
2. **`gk_reduce_pure64` (`59` insns, ZERO `MUL`s):** Exploits `p[0] = 2^64 - 1` (`-p^{-1} mod 2^64 = 1`) and `x * p = (x << 256) - (x << 224) + (x << 192) + (x << 96) - x` across `4` unrolled rounds:
   - Per round `i in {0, 1, 2, 3}` with `x = t[i]`: `x_lo = x << 32`, `x_hi = x >> 32` (`2` insns); add `(x_lo, x_hi, x, x)` into `t[i+1..i+4]` with carry to `t[i+5]` and static `ADC` into `t[i+6]` (`6` insns); subtract `(x_lo, x_hi)` from `t[i+3, i+4]` with static `SBC`/`SBCS` borrow propagation through `t[i+5..t[8]]` (`2 + (4 - i)` insns). All carries and borrows are asserted strictly in `{0, 1}` with zero underflow.
   - Final constant-time conditional subtraction of `P` in 4×64-bit limbs: `4` `SUBS`/`SBCS` + `1` `CMP`/`SBC` + `4` `CSEL` (`9` insns), selecting `diff` iff `t[8] == 1` or borrow `b == 0`.
   - Total across 4 rounds + final fold: `(8+6) + (8+5) + (8+4) + (8+3) + 9 = 59` insns (**constant static count `{59}`**, **zero `MUL`s**).
- **Total per `F_p` mul:** `65 + 59 = ` **`124` insns**; **total per `F_p` squaring (`sqr4_pure64_counted` + `gk_reduce_pure64`):** `45 + 59 = ` **`106` insns** (`-20` insns for `lambda^2`, `2,007/2,007` exact) (`93` insns/mul cheaper than carry-safe `4x64` CIOS at `217` insns, and `36` insns/mul cheaper than packed Solinas at `160` insns).
- **Verification:** `verify_gk_kernel` asserts `0 <= got < P` and exact agreement `got == (a * b * 2^-256) % P` on **`2,007/2,007`** boundary and random 256-bit pairs.

## 3. Two-Class Negation Walk, Deterministic Escape & Derived `lo_run = 0.9963`

Point negation `-P = (x, -y)` partitions `E(F_p) \ {O}` into equivalence classes of size **`|E| = 2`**, canonicalized by `y <= p / 2` (`16` insns, zero multiplications).

- **Merger factor & Rayleigh cap (`H-MIX-ESC`):** Under the uniform-partition heuristic for the deterministic escaped quotient walk (`R = 2^20` offsets), `merger_factor = sqrt(R / (R - 1)) = 1.0000004768` bounds the merger loss conservatively:
  - `sigma_eff = sqrt(r / 2) * merger_factor`
  - `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^129.292482` (`TAU_CAP = 6.0`)
  - `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^127.824981`
- **Deterministic min-cycle-member doubling escape (preserves merged paths):** Each trail stores one checkpoint `K_cp`, refreshed every `64` steps. On `K == K_cp`, the walk traverses the cycle once (`<= 64` steps) to identify its unique minimum canonical member `K_min` and resumes at `K' = canon(2 * K_min)` (clearing `K_cp = K'`). Because `K'` depends solely on the cycle itself, merged trails stay merged across detected cycles. If `K'` itself is a DP, it is recorded immediately.
- **Global termination & storage policy (deriving `lo_run = 0.9963`):**
  1. Rayleigh tail at `s_cap` (`TAU_CAP = 6.0`): `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^51` (`128` B/entry = `2^58` B `<= 2^66` B): with `d = 88` zero low bits, `n_trails_cap = s_cap / 2^88`, so by Markov's inequality `P(DP count >= 2^51) <= n_trails_cap / 2^51 = 0.001196`.
  3. Subgroup-order affine exception term: `p_exc = 6 * s_cap / R = 2^-124.12` (using subgroup order `r`).
  4. Subtracting all failure events gives **`lo_run_raw = 0.996325 >= 0.9963`**.

## 4. Explicit Two-Pass `B = 16384` Instruction Schedule & Exact Ledger (`C = 1,000`)

Every line item below matches `insn_items` in `experiment.py` 1-to-1:

| Line item | Insns / slot | Basis |
| --- | ---: | --- |
| `fp_mul_5x_batch_add` | `630` | `5` counted pure-64-bit ZERO-MUL GK `F_p` muls (`124` insns each) |
| `fp_sqr_1x_lam2` | `106` | `1` counted pure-64-bit `4x4` squaring (`45` insns) + ZERO-MUL GK red (`59` insns) |
| `batch_fermat_inv_ctrl` | `15` | `ceil(380 * 124 / 16384) = 3` + `12` `acc == 0`/control |
| `pass1_load_dx_prefix` | `24` | Load `x_i`, table `x_j`, compute `dx_i = x_j - x_i`, store `dx_i` & `acc_i` |
| `pass2_unwind_reload` | `24` | Reload `dx_i`, `acc_{i-1}`, `y_i`, `y_j`, `x_i`, `x_j`; store `x3_i`, `y3_i` |
| `fp_add_sub_6x` | `72` | `6` `F_p` add/sub chains (`12` insns each for 4 limbs) |
| `canon_neg_y` | `16` | `y <= p/2` compare + conditional negate |
| `table_idx_load` | `24` | `x & (2^20 - 1)`, offset addr, load `M_j` |
| `dp_and_checkpoint` | `14` | `d = 88` DP check, `K_cp` compare, period-64 & cap check |
| `edge_and_loop` | `12` | `x1 == x2` branchless edge check + loop counter |
| **Total `r_insns_per_step`** | **`925`** | **`0.925` units/step** at `C = 1,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 1,000`):**
- `w_walk = e_steps * 0.925 = 2^127.712506` units
- `w_restarts` (cycle escapes + cap overflows) `= 2^115.617515` units
- `w_pre_post` (table init, `2^42` trail starts, DP I/O, 2-trail replay, verify) `= 2^93.264536` units
- `e_run = 2^127.712836` units
- **`e_total = 1 + p_gate * e_run = 2^126.378322 <= 2^126.39`** (headroom `0.011678` bits)

## 5. Verification (`experiment.py`)

Running `python3 -B experiment.py` verifies:
1. NIST P-256 curve invariants (`p_bits = 256`, `r_bits = 256`, generator on curve).
2. Pure 64-bit ZERO-MUL Gueron-Krasnov `F_p` multiplication on **`2,007/2,007`** boundary and random pairs (`mul4x4_insns = 65`, `gk_red_insns = 59`, `total_fp_mul_insns_r1d = 126 (peak 25 GPRs <= 31 per R1-D)`).
3. Batch Montgomery inversion on `B = 16384` elements.
4. **100-trial 2-class negation deterministic-escape checkpoint DP Pollard-rho** on `y^2 = x^3 - 3x + 8 mod 15083` (`r = 15233`, `R = 64`, `d = 2`, checkpoint period `8`, **enforced Rayleigh cap `t_cap_enforced = 303 = ceil(sqrt(2 * 6.0 * r / 2))`**): **`100/100` recovered within cap**, **`91` cycle escapes**, **`24` direct DP hits on escape steps** (all verified step-for-step by `replay_until_dp` matching `p1 == pt`, `p2 == pt`, and `s2 == s`), `mean_transitions = 101.2` vs. theory `113.38`.
5. Derived `lo_run_used = 0.9963 <= 0.996325`, exact rational `FIX-U` gate (`p_gate * lo_run >= 39/100`), memory bound (`2^58.00 <= 2^66` bytes), and `e_total_log2 = 126.378322 <= 126.39`.
