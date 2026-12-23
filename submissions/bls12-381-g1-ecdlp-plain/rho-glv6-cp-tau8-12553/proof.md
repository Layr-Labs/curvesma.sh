# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 Six-Class (GLV + Negation) Deterministic-Escape Checkpoint DP Pollard-Rho with 1-Mul Canonicalization & B=16384 Batch Inversion (`<= 2^125.53`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit, `a = 0`, `b = 4`, no auxiliary powers) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`125.53`** (`12556 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Derived from:** `rho-add64-mont-12660` (`f91c6044`, `review`, `126.62`). Replaces the pure-additive `|E| = 1` walk (`R = 64`) with a **six-class (`|E| = 6`) GLV + negation checkpoint DP walk (`R = 2^20`)** using **1-mul canonicalization** (`beta^2 * x == -(x + beta * x) mod p`), **deterministic min-cycle-member doubling escape** preserving merged paths, and **zero `(a, b) mod r` scalar updates on the hot path** (replay on collision only).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^125.525841 <= 2^125.53` (`0.031653` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.998792`, floored conservatively to `lo_run = 0.9987`, `K_GATE = 7219498433263146142`, `p_gate = K_GATE / 2^64 = 0.3913697942799799`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^57.00000000` bytes (`<= 2^66` bytes bound; `B = 16384` batch buffer + `R = 2^20` table + `DP_CAP_ENTRIES = 2^50` entries at `128` B each).

## 2. Six-Class Equivalence Reduction & One-Multiplication Canonicalization

Because BLS12-381 `G_1` has `j`-invariant `0` (`y^2 = x^3 + 4`), it admits the cubic endomorphism `phi(x, y) = (beta * x, y)` satisfying `phi(P) = [lambda]P`, where:

- `beta = 0x5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe` (`319` bits, `beta^2 + beta + 1 = 0 mod p`),
- `lambda = 0x73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001` (`lambda^2 + lambda + 1 = 0 mod r`).

Combining `phi` with negation `-P = (x, -y)` partitions `G_1 \ {O}` into equivalence classes of size **`|E| = 6`**: `{(x, +-y), (beta*x, +-y), (beta^2*x, +-y)}`. Since `beta^2 + beta + 1 = 0 mod p`, `beta^2 * x == -(x + beta * x) (mod p)`. Thus canonicalization computes **one** `F_p` multiplication `x1 = beta * x mod p` (`383` insns, `COST_MODEL.md`) and **one** `F_p` add/negate `x2 = -(x + x1) mod p` (`18` insns), selects `xc = min(x, x1, x2)`, and normalizes `yc = y` if `y <= p/2` else `p - y`. (`experiment.py` verifies all production identities on the BLS12-381 generator.)

## 3. Large Table (`R = 2^20`), Deterministic Escape, Merger Factor & Termination Policy

- **Exploratory random-walk assumption (`H-MIX-ESC`) & conservative merger factor:** Under the uniform-partition heuristic for the deterministic escaped quotient walk on `G_1 / ~_6` (`R = 2^20` pseudorandom offsets `M_j = [a_j]G + [b_j]Q`), distinct canonical predecessors `A, B` selecting the same offset `j` satisfy `A + M_j != B + M_j` before canonicalization; after canonicalization, `canon(A + M_j) = canon(B + M_j)` can only *increase* mergers relative to `(R - 1)/R`. Hence `merger_factor = sqrt(R / (R - 1)) = 1.0000004768` is a conservative upper bound on the merger-loss multiplier:

```text
sigma_eff = sqrt(r / 6) * sqrt(R / (R - 1))
s_cap     = sqrt(2 * TAU_CAP) * sigma_eff = 2^127.928545   (TAU_CAP = 8.0)
e_steps   = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^126.461044
```

- **Deterministic min-cycle-member doubling escape (preserves merged paths):** Each trail stores a single checkpoint `K_cp`, refreshed every `CP_PERIOD = 64` steps. When `K == K_cp`, the walk traverses the cycle once (`<= 64` steps) to identify its unique minimum canonical member `K_min` and resumes at `K' = canon(2 * K_min)` (clearing `K_cp = K'`). Because `K'` depends solely on the cycle itself, any two merged trails entering the same fruitless cycle (e.g., 2-cycles `P -> -(P+M_j) -> P`) pick the exact same `K_min`, jump to the exact same `K'`, and remain merged until reaching a DP. If `K'` itself is a DP, it is recorded immediately.
- **Cycle-escape & trail-cap overflow work:** At `R = 2^20`, the cycle rate is `<= 1 / (6 * R) = 2^-22.58` per step, costing `(e_steps / (6 * 2^20)) * (64 * 1.3385 + 384) = 2^112.754513` units (including non-trapped `L_cap = 20 * 2^88` overflows at probability `exp(-20)` per trail across `n_trails_cap = s_cap / 2^88 = 2^39.93`).
- **Global termination & storage policy (deriving `lo_run = 0.9987`):**
  1. Global walk cap `s_cap = 2^127.928545` (`TAU_CAP = 8.0`): Rayleigh collision tail `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^50` (`128` B/entry = `2^57` B `<= 2^66` B): with `d = 88` zero low bits, expected DP count is `<= n_trails_cap = 2^39.93`, so by Markov's inequality `P(DP count >= 2^50) <= n_trails_cap / 2^50 = 0.000929`.
  3. Exceptional affine additions: `p_exc = 6 * s_cap / P = 2^-250.19`.
  4. Subtracting all failure events gives **`lo_run_raw = 1 - 0.002479 - 0.000929 - 2^-250.19 = 0.998792 >= 0.9987`**.
- **Zero `(a, b) mod r` updates on the hot path & exact replay parity:** Each DP entry stores only `(a_0, b_0)`. On collision, `replay_until_dp` replays both trails identically to the hot loop (checking DP hit *and* cycle escape, including direct DP hits on an escape step), tracking `(a, b) mod r` at `396` insns/step (`2 * 180` for `F_r` muls + `36` adds).

## 4. Explicit Two-Pass `B = 16384` Instruction Schedule & Exact Ledger (`C = 2,000`)

Every line item below matches `INSN_ITEMS` in `experiment.py` 1-to-1:

| Line item | Insns / slot | Basis |
| --- | ---: | --- |
| `batch_fermat_inv_0_04M` | `16` | `430 * 383 / 16384 = 10.05` insns amortized Fermat inversion + `6` insns `acc == 0`/control |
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
- `w_walk = e_steps * 1.3385 = 2^126.881662` units
- `w_restarts` (cycle escapes + cap overflows) `= 2^112.754513` units
- `w_pre_post` (table init `2^20 * 384`, `2^40` trail starts, DP I/O, 2-trail replay at `396` insns/step, verify) `= 2^93.941576` units
- `e_run = 2^126.881742` units
- **`e_total = 1 + p_gate * e_run = 2^125.525841 <= 2^125.53`** (headroom `0.031653` bits)

## 5. Verification (`experiment.py`)

Running `python3 -B experiment.py` verifies:
1. Production BLS12-381 invariants: `p_bits = 381`, `r_bits = 255`, `beta^2 + beta + 1 = 0 mod p`, `lambda^2 + lambda + 1 = 0 mod r`, `phi(G) = [lambda]G`, and `-(x + beta*x) == beta^2*x mod p`.
2. Batch Montgomery prefix/suffix inversion correctness on `B = 16384` elements.
3. A **100-trial 6-class GLV+negation deterministic-escape checkpoint DP Pollard-rho** on `y^2 = x^3 + 2 mod 15139` (`r = 15349`, `|E| = 6`, `R = 64`, `d = 2` DP, checkpoint period `8`, **enforced Rayleigh cap `t_cap_enforced = 176 = ceil(sqrt(2 * 6.0 * r / 6))`**): **`99/100` recovered within cap**, **`24` cycle escapes**, **`9` direct DP hits on escape steps** (all verified step-for-step by `replay_until_dp` matching `p1 == pt`, `p2 == pt`, and `s2 == s`), `mean_transitions = 62.5` vs. theory `67.39`.
4. Derived `lo_run_used = 0.9987 <= 0.998792`, exact rational `FIX-U` gate (`p_gate * lo_run >= 39/100`), memory bound (`2^57.00 <= 2^66` bytes), and `e_total_log2 = 125.525841 <= 125.53`.
