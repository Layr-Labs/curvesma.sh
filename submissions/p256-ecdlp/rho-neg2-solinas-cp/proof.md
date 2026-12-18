# `p256-ecdlp`: NIST P-256 Two-Class Negation Checkpoint DP Pollard-Rho with Packed 4x64 FIPS 186-4 Solinas Reduction & B=16384 Batch Inversion (`<= 2^126.70`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `p256-ecdlp` target `Q = [x]P` (`p = 2^256 - 2^224 + 2^192 + 2^96 - 1`, `r` is `256`-bit, `a = -3`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.70`** (`12670 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^126.688756 <= 2^126.70` (`0.011244` bits of headroom; **`0.333` bits below `127.032615`**).
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.996325`, conservatively floored to `lo_run = 0.9963`, `K_GATE = 7220947695219035562`, `p_gate = K_GATE / 2^64 = 0.3914483589280337`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^58.00000000` bytes (`<= 2^66` bytes bound; `B = 16384` batch buffer + `R = 2^20` table + `DP_CAP_ENTRIES = 2^51` entries at `128` B each).

## 2. Counted Strictly 64-Bit Carry-Safe P-256 Solinas `F_p` Multiplication (`160` Insns)

Rather than asserting an unverified Montgomery multiplication price, `experiment.py` implements and verifies **both** parts of `F_p` multiplication with constant-time static instruction counting:

1. **`mul4x4_full_counted` (`65` insns):** `16` `MUL` + `16` `UMULH` (`32` insns) followed by `6` strictly 64-bit carry-safe `ADDS`/`ADCS`/`ADC` chains (`33` insns) producing exact 8×64-bit limbs `z[0..7]` equal to `a * b`.
2. **`solinas_reduce_64bit_counted` (`95` insns):** Packed `4x64`-bit FIPS 186-4 reduction of `z[0..7]` (`c[0..15]`) exploiting direct register reuse of `z4..z7`:
   - Vector packing of `s1, s2, s3, s4, d1, d2, d3, d4`: `22` insns (`LSL`, `LSR`, `EXTR`, `BFI`, `AND`).
   - Signed 5-limb accumulation `t + 2*s1 + 2*s2 + s3 + s4 - (d1 + d2 + d3 + d4)`: `50` insns (explicit 5-limb doubling shifts for `2*s1`, `2*s2`, plus `ADDS`/`ADCS`/`ADC` and `SUBS`/`SBCS`/`SBC` chains; high limb `q = acc[4]` guaranteed in `[-4, 6]`).
   - Final fold `val2 = val - q * P` (`-2P < val2 < 2P`) + constant-time conditional add/sub of `P`: `23` insns (`14` for `q * P` subtraction + `9` for conditional fold).
- **Total per `F_p` mul:** `65 + 95 = ` **`160` scalar AArch64 instructions** (down `57` insns/mul from a carry-safe `4x64` CIOS Montgomery kernel at `217` insns).
- **Verification:** `verify_solinas_kernel` asserts exact agreement for all `8` FIPS 186-4 basis words `2^(32*k) mod P` (`k = 8..15`) and **`506/506`** boundary and random 256-bit pairs against `(a * b) % P`, with constant static instruction counts `{65}` and `{95}`.

## 3. Two-Class Negation Walk, Deterministic Escape & Derived `lo_run = 0.9963`

Point negation `-P = (x, -y)` partitions `E(F_p) \ {O}` into equivalence classes of size **`|E| = 2`**, canonicalized by `y <= p / 2` (`16` insns, zero multiplications).

- **Merger factor & Rayleigh cap (`H-MIX-ESC`):** Under the uniform-partition heuristic for the deterministic escaped quotient walk (`R = 2^20` offsets), canonicalization collisions `canon(A + M_j) = canon(B + M_j)` can only *increase* mergers relative to `(R - 1)/R`, so `merger_factor = sqrt(R / (R - 1)) = 1.0000004768` is a conservative upper bound:
  - `sigma_eff = sqrt(r / 2) * merger_factor`
  - `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^129.292482` (`TAU_CAP = 6.0`)
  - `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^127.824981`
- **Deterministic min-cycle-member doubling escape (preserves merged paths):** Each trail stores one checkpoint `K_cp`, refreshed every `64` steps. On `K == K_cp`, the walk traverses the cycle once (`<= 64` steps) to find its unique minimum canonical member `K_min` and resumes at `K' = canon(2 * K_min)` (clearing `K_cp = K'`). Because `K'` depends solely on the cycle itself, merged trails stay merged across detected cycles. If `K'` itself is a DP, it is recorded immediately.
- **Global termination & storage policy (deriving `lo_run = 0.9963`):**
  1. Rayleigh tail at `s_cap` (`TAU_CAP = 6.0`): `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^51` (`128` B/entry = `2^58` B `<= 2^66` B): with `d = 88` zero low bits, `n_trails_cap = s_cap / 2^88`, so by Markov's inequality `P(DP count >= 2^51) <= n_trails_cap / 2^51 = 0.001196`.
  3. Exceptional affine additions: `p_exc = 6 * s_cap / P`.
  4. Subtracting all failure events yields **`lo_run_raw = 0.996325 >= 0.9963`**.

## 4. Explicit Two-Pass `B = 16384` Instruction Schedule & Exact Ledger (`C = 1,000`)

Every line item below matches `insn_items` in `experiment.py` 1-to-1:

| Line item | Insns / slot | Basis |
| --- | ---: | --- |
| `fp_mul_6x_batch_add` | `960` | `6` counted Solinas `F_p` muls (`160` insns each) |
| `batch_fermat_inv_ctrl` | `16` | `ceil(380 * 160 / 16384) = 4` + `12` `acc == 0`/control |
| `pass1_load_dx_prefix` | `24` | Load `x_i`, table `x_j`, compute `dx_i = x_j - x_i`, store `dx_i` & `acc_i` |
| `pass2_unwind_reload` | `24` | Reload `dx_i`, `acc_{i-1}`, `y_i`, `y_j`, `x_i`, `x_j`; store `x3_i`, `y3_i` |
| `fp_add_sub_6x` | `72` | `6` `F_p` add/sub chains (`12` insns each for 4 limbs) |
| `canon_neg_y` | `16` | `y <= p/2` compare + conditional negate |
| `table_idx_load` | `24` | `x & (2^20 - 1)`, offset addr, load `M_j` |
| `dp_and_checkpoint` | `14` | `d = 88` DP check, `K_cp` compare, period-64 & cap check |
| `edge_and_loop` | `12` | `x1 == x2` branchless edge check + loop counter |
| **Total `r_insns_per_step`** | **`1162`** | **`1.162` units/step** at `C = 1,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 1,000`):**
- `w_walk = e_steps * 1.162 = 2^128.041591` units
- `w_restarts` (cycle escapes + cap overflows) `= 2^115.666218` units
- `w_pre_post` (table init, `2^42` trail starts, DP I/O, 2-trail replay, verify) `= 2^93.582556` units
- `e_run = 2^128.041863` units
- **`e_total = 1 + p_gate * e_run = 2^126.688756 <= 2^126.70`** (headroom `0.011244` bits)

## 5. Verification (`experiment.py`)

Running `python3 -B experiment.py` verifies:
1. NIST P-256 curve invariants (`p_bits = 256`, `r_bits = 256`, generator on curve).
2. Packed `4x64` Solinas kernel on all `8` FIPS 186-4 basis words and `506/506` random/boundary pairs (`mul4x4_insns = 65`, `solinas_red_insns = 95`, `total_fp_mul_insns = 160`).
3. Batch Montgomery inversion on `B = 16384` elements.
4. **100-trial 2-class negation deterministic-escape checkpoint DP Pollard-rho** on `y^2 = x^3 - 3x + 8 mod 15083` (`r = 15233`, `R = 64`, `d = 2`, checkpoint period `8`, **enforced Rayleigh cap `t_cap_enforced = 303 = ceil(sqrt(2 * 6.0 * r / 2))`**): **`100/100` recovered within cap**, **`91` cycle escapes**, **`24` direct DP hits on escape steps** (all verified step-for-step by `replay_until_dp` matching `p1 == pt`, `p2 == pt`, and `s2 == s`), `mean_transitions = 101.2` vs. theory `113.38`.
5. Derived `lo_run_used = 0.9963 <= 0.996325`, exact rational `FIX-U` gate (`p_gate * lo_run >= 39/100`), memory bound (`2^58.00 <= 2^66` bytes), and `e_total_log2 = 126.688756 <= 126.70`.
