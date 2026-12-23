# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 Six-Class (GLV + Negation) Checkpoint-Only DP Pollard-Rho with 1-Mul Canonicalization & B=16384 Montgomery Batch Inversion (`<= 2^125.56`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit, `a = 0`, `b = 4`, no auxiliary powers) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`125.56`** (`12556 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Derived from:** `rho-add64-mont-12660` (`f91c6044`, `review`, `126.62`). This submission replaces the pure-additive `|E| = 1` walk (`R = 64`) with a **six-class (`|E| = 6`) GLV + negation checkpoint-only DP walk (`R = 2^20`)** using **one-multiplication canonicalization** (`beta^2 * x = -(x + beta * x) mod p`) and **zero `(a, b) mod r` scalar updates on the hot path** (replaying only the single colliding pair of trails).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^125.5313 <= 2^125.56` (`0.0287` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.995`, `K_GATE = 7230382099242939830`, `p_gate = K_GATE / 2^64 = 0.39195979899497485`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^50.00000013` bytes (`<= 2^66` bytes bound; `B = 16384` batch buffer + `R = 2^20` table + `2^43`-entry DP store).

## 2. Six-Class Equivalence Reduction & One-Multiplication Canonicalization

Because BLS12-381 `G_1` has `j`-invariant `0` (`y^2 = x^3 + 4`), it admits the efficient cubic endomorphism `phi(x, y) = (beta * x, y)` satisfying `phi(P) = [lambda]P`, where:

- `beta = 0x5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe` (`319` bits, `beta^2 + beta + 1 = 0 mod p`),
- `lambda = 0x73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001` (`lambda^2 + lambda + 1 = 0 mod r`).

Combining `phi` with point negation `-P = (x, -y)` partitions `G_1 \ {O}` into equivalence classes of size **`|E| = 6`**: `{(x, +-y), (beta*x, +-y), (beta^2*x, +-y)}`.

**1-mul canonicalization:** Since `beta^2 + beta + 1 = 0 mod p`, we have:

```text
beta^2 * x == -(x + beta * x)  (mod p)
```

For any walk point `P = (x, y)`, canonicalization computes only **one** `F_p` multiplication `x1 = beta * x mod p` (`383` insns) and **one** `F_p` add/negate `x2 = -(x + x1) mod p` (`18` insns), selects `xc = min(x, x1, x2)`, and normalizes `yc = y` if `y <= p/2` else `p - y`. No second `F_p` multiplication is ever needed. (`experiment.py` verifies `beta^2 + beta + 1 = 0 mod p`, `lambda^2 + lambda + 1 = 0 mod r`, `phi(G) = [lambda]G`, and `x2 == beta^2 * x mod p` directly on the production BLS12-381 generator.)

## 3. Large Table (`R = 2^20`), Fixed-Offset Merger Factor & Checkpoint-Only Cycle Escape

- **Fixed-offset merger factor:** For a fixed table of `R = 2^20` pseudorandom offsets `M_j = [a_j]G + [b_j]Q`, distinct predecessors selecting the same index `j` cannot merge (translation by `M_j` is injective). Under the uniform partition heuristic, only a `(R - 1)/R` fraction of predecessor pairs can merge, multiplying the ideal birthday step count by **`sqrt(R / (R - 1)) = sqrt(2^20 / (2^20 - 1)) = 1.0000004768`**. This factor is explicitly included in `experiment.py`:

```text
e_steps = sqrt(pi * r / (2 * 6)) * sqrt(R / (R - 1)) = 2^126.461812
```

- **Checkpoint-only cycle detection (no history ring buffer):** Every trail stores a single checkpoint point `K_cp`, refreshed every `64` steps. If `K == K_cp`, the walk has entered a fruitless cycle (e.g., 2-cycle, 4-cycle, or 6-cycle induced by negation/GLV) and performs a **deterministic min-cycle-member doubling escape that preserves merged paths**: it traverses the cycle once (`<= 64` steps) to identify its unique minimum canonical member `K_min` and resumes at `K' = canon(2 * K_min)` (charging `<= 64` traversal steps plus `1` doubling = `384` units, clearing `K_cp = K'`). Because `K'` depends solely on the cycle itself, any two merged trails that enter the same cycle select the exact same `K_min`, perform the exact same `2 * K_min` jump, and remain merged until reaching a distinguished point (DP). Note that if `K'` itself happens to be a DP, it is recorded immediately.. At `R = 2^20`, the cycle rate is `<= 1 / (6 * R) = 2^-22.58` per step, so total cycle-escape work is:

```text
W_cycle_escapes = (e_steps / (6 * 2^20)) * (64 * 1.3385 + 384) = 2^112.7534 units
```

- **DP trail-cap overflow:** Distinguished points use `d = 88` zero low bits on `x` (`theta = 2^-88`), with `L_cap = 20 * 2^88` steps. Non-trapped trails hit `L_cap` with probability `e^-20`, costing `n_trails * e^-20 * 20 * 2^88 * 1.3385` (included in `w_restarts_log2 = 112.7534`).
- **Zero `(a, b) mod r` updates on the hot path:** Each DP entry stores only the trail's starting seed `(a_0, b_0)` and step count `s` (plus `K_dp`). When two trails collide on the same canonical DP, **only those two trails** are replayed with full `(a, b) mod r` and twist factor `u in {+-1, +-lambda, +-lambda^2}` tracking (`w_replay = 2 * 20 * 2^88 * (1.3385 + 216/2000) < 2^94` units).

## 4. Explicit Two-Pass `B = 16384` Instruction Schedule & Exact Ledger (`C = 2,000`)

Every line item below matches `INSN_ITEMS` in `experiment.py` 1-to-1:

| Line item | Insns / slot | Basis |
| --- | ---: | --- |
| `batch_fermat_inv_0_04M` | `16` | `430 * 383 / 16384 = 10.05` insns amortized Fermat inversion + `6` insns `acc == 0` control |
| `pass1_load_dx_prefix` | `24` | Load `x_i`, table `x_j`, compute `x_j - x_i`, store `dx_i` and prefix `acc_i` |
| `pass2_unwind_reload` | `24` | Reload `dx_i`, `acc_{i-1}`, `y_i`, `y_j`, `x_i`, `x_j`; store `x3_i`, `y3_i` |
| `fp_add_sub_6x` | `108` | `6` `F_p` add/sub chains (`18` insns each) |
| `canon_beta_mul` | `383` | `1` full `F_p` multiplication `x1 = beta * x mod p` (`COST_MODEL.md`: `383` insns) |
| `canon_beta2_neg_add` | `18` | `1` `F_p` add/negate `x2 = -(x + x1) mod p` |
| `canon_cmp_select_y` | `54` | 3-way min selection over `(x, x1, x2)` + conditional negation `y <= p/2` |
| `table_idx_load` | `24` | `x & (2^20 - 1)`, offset address, load `M_j = (x_j, y_j)` |
| `dp_and_checkpoint` | `14` | `d = 88` DP check, `K_cp` compare, period-64 counter & cap check |
| `edge_and_loop` | `12` | `x1 == x2` branchless edge check + loop counter |
| **Total `r_insns_per_step`** | **`677`** | **`0.3385` units** (`+ 1.0` `H`-unit for `6M` batched add = **`1.3385` units/step**) |

**Complete work ledger (`C = 2,000` scalar AArch64 insns/unit):**
- `w_walk = e_steps * 1.3385 = 2^126.882429` units
- `w_restarts` (cycle escapes + cap overflows) `= 2^112.753401` units
- `w_pre_post` (table init `2^20 * 384`, `2^40` trail starts, DP I/O, 2-trail replay, verify) `= 2^93.854494` units
- `e_run = 2^126.882510` units
- **`e_total = 1 + p_gate * e_run = 2^125.531287 <= 2^125.56`** (headroom `0.028713` bits)

## 5. Verification (`experiment.py`)

Running `python3 -B experiment.py` verifies:
1. Production BLS12-381 invariants: `p_bits = 381`, `r_bits = 255`, `beta^2 + beta + 1 = 0 mod p`, `lambda^2 + lambda + 1 = 0 mod r`, `phi(G) = [lambda]G`, and `-(x + beta*x) == beta^2*x mod p`.
2. Batch Montgomery prefix/suffix inversion correctness on `B = 16384` elements.
3. A **100-trial 6-class GLV+negation checkpoint-only DP Pollard-rho** attack on the prime-order `a = 0` toy curve `y^2 = x^3 + 2 mod 15139` (`r = 15349`, `|E| = 6`, `R = 64`, `d = 2` DP, checkpoint period `8`, zero `(a, b)` on the hot path, replay-only scalar recovery): **`100/100` recoveries**, **`23` cycle escapes**, `mean_transitions = 61.49` vs. theory `67.39`.
4. Exact rational `FIX-U` gate (`p_gate * lo_run >= 39/100`), memory bound (`2^50.00 <= 2^66` bytes), and `e_total_log2 = 125.531287 <= 125.56`.
