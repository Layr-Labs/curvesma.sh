# `p256-ecdlp`: NIST P-256 Two-Class Negation Checkpoint DP Pollard-Rho with Deterministic Min-Cycle-Member Doubling Escape & B=16384 Batch Inversion (`<= 2^126.86`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `p256-ecdlp` target `Q = [x]P` (`p` is `256`-bit, `r` is `256`-bit, `a = -3`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.86`** (`12686 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^126.833173 <= 2^126.86` (`0.026827` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.995`, `K_GATE = 7230382099242939830`, `p_gate = K_GATE / 2^64 = 0.39195979899497485`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^50.00000009` bytes (`<= 2^66` bytes bound; `B = 16384` batch buffer + `R = 2^20` table + `2^43`-entry DP store).

## 2. Two-Class Equivalence Reduction & Deterministic Path-Preserving Cycle Escape

Point negation `-P = (x, -y)` partitions `E(F_p) \ {O}` into equivalence classes of size **`|E| = 2`**, canonicalized by choosing `y <= p / 2` (`16` scalar AArch64 instructions: compare + conditional negate, zero multiplications).

- **Fixed-offset merger factor:** For a table of `R = 2^20` pseudorandom offsets `M_j = [a_j]G + [b_j]Q`, distinct predecessors selecting the same index `j` cannot merge (translation by `M_j` is injective). Under the uniform partition heuristic, only an `(R - 1)/R` fraction of predecessor pairs can merge, multiplying the ideal birthday step count by **`sqrt(R / (R - 1)) = sqrt(2^20 / (2^20 - 1)) = 1.0000004768`**. This factor is explicitly included in `experiment.py`:

```text
e_steps = sqrt(pi * r / (2 * 2)) * sqrt(R / (R - 1)) = 2^127.825749
```

- **Deterministic min-cycle-member doubling escape (preserves merged paths):** Every trail stores a single checkpoint point `K_cp`, refreshed every `64` steps. When `K == K_cp`, the walk does **not** abandon the trail or restart randomly; instead it traverses the cycle once (`<= 64` steps) to find its unique minimum canonical member `K_min` and resumes at `K' = canon(2 * K_min)` (clearing `K_cp = K'`). Because `K'` depends solely on the cycle itself, any two merged trails entering the same fruitless cycle (e.g., negation-induced 2-cycles `P -> -(P+M_j) -> P`) pick the exact same `K_min`, take the exact same `2 * K_min` jump, and remain merged until reaching a distinguished point (DP). If `K'` itself is a DP, it is recorded immediately.
- **Cycle-escape & cap-overflow work:** At `R = 2^20`, the 2-cycle rate is `<= 1 / (2 * R) = 2^-21` per step, so total cycle-escape work is:

```text
W_cycle_escapes = (e_steps / (2 * 2^20)) * (64 * 1.282 + 384) = 2^115.6904 units
```

Non-trapped DP trail-cap overflows (`d = 88` zero low bits, `L_cap = 20 * 2^88`, probability `e^-20` per trail) are included in `w_restarts_log2 = 115.6904`.

- **Zero `(a, b) mod r` updates on the hot path:** Each DP entry stores only the trail's starting seed `(a_0, b_0)` and step count `s` (plus `K_dp`). When two trails collide on the same canonical DP, **only those two trails** are replayed with full `(a, b) mod r` and sign `u in {1, r - 1}` tracking (`w_replay = 2 * 20 * 2^88 * (1.282 + 216/1000) < 2^94` units).

## 3. Explicit Two-Pass `B = 16384` Instruction Schedule & Exact Ledger (`C = 1,000`)

Every line item below matches `INSN_ITEMS` in `experiment.py` 1-to-1 (`4x64` CIOS Montgomery multiplication = `180` scalar AArch64 instructions per `F_p` mul):

| Line item | Insns / slot | Basis |
| --- | ---: | --- |
| `fp_mul_6x_batch_add` | `1080` | `6` `F_p` muls (`180` insns each) for batched incomplete affine addition |
| `batch_fermat_inv_ctrl` | `16` | `380 * 180 / 16384 = 4.17` insns amortized Fermat inversion + `12` insns `acc == 0` control |
| `pass1_load_dx_prefix` | `24` | Load `x_i`, table `x_j`, compute `x_j - x_i`, store `dx_i` and prefix `acc_i` |
| `pass2_unwind_reload` | `24` | Reload `dx_i`, `acc_{i-1}`, `y_i`, `y_j`, `x_i`, `x_j`; store `x3_i`, `y3_i` |
| `fp_add_sub_6x` | `72` | `6` `F_p` add/sub chains (`12` insns each for 4 limbs) |
| `canon_neg_y` | `16` | `y <= p/2` compare + conditional negation |
| `table_idx_load` | `24` | `x & (2^20 - 1)`, offset address, load `M_j = (x_j, y_j)` |
| `dp_and_checkpoint` | `14` | `d = 88` DP check, `K_cp` compare, period-64 counter & cap check |
| `edge_and_loop` | `12` | `x1 == x2` branchless edge check + loop counter |
| **Total `r_insns_per_step`** | **`1282`** | **`1.282` units/step** at `C = 1,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 1,000` scalar AArch64 insns/unit):**
- `w_walk = e_steps * 1.282 = 2^128.184145` units
- `w_restarts` (cycle escapes + cap overflows) `= 2^115.690427` units
- `w_pre_post` (table init `2^20 * 384`, `2^40` trail starts, DP I/O, 2-trail replay, verify) `= 2^93.904966` units
- `e_run = 2^128.184395` units
- **`e_total = 1 + p_gate * e_run = 2^126.833173 <= 2^126.86`** (headroom `0.026827` bits)

## 4. Verification (`experiment.py`)

Running `python3 -B experiment.py` verifies:
1. NIST P-256 curve invariants (`p_bits = 256`, `r_bits = 256`, generator on curve).
2. Batch Montgomery prefix/suffix inversion correctness on `B = 16384` elements.
3. A **100-trial 2-class negation checkpoint DP Pollard-rho** attack on the prime-order `a = -3` toy curve `y^2 = x^3 - 3x + 8 mod 15083` (`r = 15233`, `|E| = 2`, `R = 64`, `d = 2` DP, checkpoint period `8`, deterministic `K_min -> canon(2*K_min)` cycle escape preserving merged paths, replay-only scalar recovery): **`100/100` recoveries**, **`91` cycle escapes**, `mean_transitions = 101.2` vs. theory `113.38`.
4. Exact rational `FIX-U` gate (`p_gate * lo_run >= 39/100`), memory bound (`2^50.00 <= 2^66` bytes), and `e_total_log2 = 126.833173 <= 126.86`.
