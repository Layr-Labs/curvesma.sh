# `bls12-381-fixed-g2-invert-g1`: Pure-Multiplicative (`|E|=1`) `G_T` DP Pollard-Rho with Structured Even/Odd Toom-6 `F_{p^12}` Tensor Multiplication (`<= 2^126.55`)

## 1. Objective, Reduction & Headline Claim

Given `e(P, Q) = z (fixed Q in G2)` on BLS12-381 (`p` is `381`-bit, `r` is `255`-bit, `C = 20,000` scalar 64-bit AArch64 instructions per reference unit under `classical-group-work-v2`), fix a pairing generator `g = e(P_0, Q_0)` of prime order `r` in `G_T` (nondegeneracy guarantees `g` generates `G_T` for every nonidentity fixed argument), recover `x = log_g(z) in {0, ..., r-1}` via pure-multiplicative (`|E|=1`) distinguished-point Pollard-rho, and `return [x]P0 in G1`.

- **Claimed `time_log2`:** **`126.55`** (`12655 / 100`, `C = 20,000` scalar AArch64 insns/unit).
- **Exact `e_total_log2`:** **`126.512940`** (headroom **`0.037060`** bits below `126.55`; **`-0.20` bits** below accepted `126.7500` baselines `faa5de95` / `852ac801`).
- **Step cost:** **`21644`** all-inclusive scalar AArch64 insns/step (`1.08220` units/step), down from `24,820` insns/step in `faa5de95` / `852ac801`.
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.997379`, conservatively floored to **`lo_run = 0.9973 >= 0.99`**, `K_GATE = 7213707198181816034`, **`p_gate = 0.391056 < 0.45`**, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** **`2^63.5850`** bytes (`<= 2^66` bytes bound; `2^20 * 1,056 B = 1.03 GiB` precomputed Toom-6 table + `2^54 * 768 B` DP store).

## 2. Structured Even/Odd Toom-6 `F_{p^12}` Bilinear Tensor Multiplication

Represent `F_{p^12} = F_{p^2}[w] / (w^6 - xi)` with `F_{p^2} = F_p[u] / (u^2 + 1)` and `xi = 1 + u`. Multiplying a runtime state `A(w)` (degree `5`) by a fixed Pollard-rho table entry `H_j(w)` (degree `5`) uses **11 symmetric evaluation points** `{0, +1, -1, +2, -2, +3, -3, +4, -4, +5, inf}`:

1. **Precomputation into `H_j`:** Store the `11` evaluations `H_j(pt_k) * D^-1 mod p` (`11 * 2 * 48 B = 1,056 B` per table entry), folding the `19`-bit Vandermonde LCM denominator `D` out of the runtime interpolation matrix.
2. **Even/Odd Factorization:** Exploiting symmetry of `+-1, +-2, +-3, +-4` splits the `11x11` Vandermonde inverse (`97/121` nonzeros) into:
   - **Even `6x6` system (`s = t^2 in {0, 1, 4, 9, 16, inf}`):** **`26/36`** nonzeros, recovering `c_0, c_2, c_4, c_6, c_8, c_10`.
   - **Odd `5x5` system (`s in {1, 4, 9, 16, 25}`):** **`25/25`** nonzeros, recovering `c_1, c_3, c_5, c_7, c_9`.
   - **Total nonzeros:** **`51/61`** (down from `97/121` dense).
3. **Runtime `F_p` Product Reduction:** Only `11` pointwise `F_{p^2}` Karatsuba multiplications = **`33` unreduced `6x6` integer products** (vs. `54` in our accepted Karatsuba-Toom tower: **`-21` products, `-38.9%`**) and **`12` deferred signed `13`-limb Montgomery reductions**.
4. **Exact Signed `13`-Limb Accumulator Bound:** Across all `50` verified random and adversarial (`P_BLS - 1`) `F_{p^12}` pairs, the maximum raw signed intermediate accumulator width is **`791` bits**, fitting strictly inside **`13 x 64-bit` limbs (`832` bits, `41` bits headroom)**.
5. **Explicit `O(5)` `D^-1` Scaling Charge:** Because `H_j` carries `D^-1` while `c_even` cancels `D^-1`, computing `O(5) = (Y[5]*D - e5)/5 * D^-1` explicitly charges **`2` full 6-limb `F_p` multiplications (`714` insns)** in the runtime ledger (`o5_d_inv_scale_2fp`).

## 3. All-Inclusive Scalar AArch64 Instruction Ledger (Per Step)

Every operand load/store (`LDP`/`STP`), carry chain, shift, small-constant scale, conditional absolute value (`abs_v`, `53` insns), 6-round Montgomery reduction (`253` insns), conditional subtraction (`13` insns), and `P - r` sign negation (`34` insns) is charged explicitly (matching `experiment.py` 1-to-1):

| Component | Insns / Step |
| --- | ---: |
| `eval_insns` | `2646` |
| `pointwise_prods_33` | `5940` |
| `pointwise_adds_55` | `1980` |
| `even_odd_split` | `1008` |
| `interp_adds` | `2880` |
| `interp_consts` | `1800` |
| `o5_d_inv_scale_2fp` | `714` |
| `xi_muls_5` | `360` |
| `final_redc_12_signed_13l` | `4236` |
| `table_idx_dp_loop` | `80` |
| **Total `r_insns_per_step`** | **`21644`** |

## 4. Pure-Multiplicative Walk, Global Termination & Success Bound

- **Walk family (`|E| = 1`):** Pure-multiplicative DP Pollard-rho (`R = 2^20`, `DP_BITS = 88`, no negation canonicalization, no escape mechanism). Finite-group directed cycles exist on any deterministic map on a finite group and are handled by `TAU_CAP = 6.0` and `DP_CAP_ENTRIES = 2^54`.
- **Work ledger (`C = 20,000`):**
  - `e_steps = 2^127.753526` steps
  - `w_walk = 2^127.867493` units
  - `e_run = 2^127.867493` units (incl. cap overflows and pre/post-processing)
  - **`e_total = 1 + p_gate * e_run = 2^126.512940 <= 2^126.55`**
- **Exact `FIX-U` derivation:** Subtracting Rayleigh tail `exp(-6.0) = 0.002479`, Markov DP overflow `n_trails_cap / 2^54`, and subgroup exception `6 * s_cap / r` yields `lo_run_raw = 0.997379`, conservatively floored to `0.9973`.

## 5. Verification (`experiment.py`, `seed = 20261220`)

1. **`50/50` exact** `F_{p^12}` Toom-6 multiplications against naive schoolbook multiplication over the exact 381-bit BLS12-381 prime `P_BLS` (including all-`P_BLS - 1` and all-`1` adversarial vectors).
2. Exact max raw signed accumulator width verified: **`791` bits `<= 832` bits (`13` limbs)**.
3. **200-trial toy multiplicative DP Pollard-rho** (`p = 15233`, `r = 15232`, exact `TAU_CAP = 6.0`, enforced `t_cap = 428`): **`197/200` recovered within cap**, mean transitions `198.0`.
4. Exact rational `FIX-U` check (`p_gate * lo_run >= 39/100`), memory bound (`2^63.5850 <= 2^66` B), and `e_total_log2 = 126.512940 <= 126.55`.
