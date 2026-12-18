# `bn254-pairing-inversion`: BN254 Pure-Multiplicative (`|E|=1`) `G_T` DP Pollard-Rho with Counted `4x4` CIOS 54M Karatsuba `F_{p^12}` (`<= 2^125.00`)

## 1. Objective & Headline Claim

Solve `bn254-pairing-inversion` (e(P, Q) = z via g = e(P_0, Q_0) and G_T DLP) over the BN254 target subgroup `G_T` (`p` is `254`-bit, prime subgroup order `r`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`125.00`** (`12500 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^124.861377 <= 2^125.00` (`0.138623` bits of headroom).
- **Zero-STNFS, Zero-Inversion Architecture:** Because `G_T` is a multiplicative subgroup of `F_{p^12}^*`, each Pollard-rho transition `A -> A * M_j` requires **one** dense `F_{p^12}` multiplication with **zero** field inversions, **zero** Montgomery batching, **zero** point-at-infinity or `x1 == x2` exceptions, **zero** STNFS descent steps, and **zero** `H-MIX-ESC` cycle-escape assumptions.
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.997429`, conservatively floored to `lo_run = 0.9974`, `K_GATE = 7212983947008948397`, `p_gate = K_GATE / 2^64 = 0.3910166432725085`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^62.00000000` bytes (`<= 2^66` bytes bound; `R = 2^20` table at `576` B/entry + `DP_CAP_ENTRIES = 2^54` entries at `256` B/entry).

## 2. Counted `4x4` CIOS Montgomery `F_p` Kernel & 54-Mul Karatsuba `F_{p^12}`

1. **`cios_mul_counted` (`157` insns, zero `% P` in loop, peak `<= 24` GPRs `<= 31`):** Standard word-by-word CIOS Montgomery multiplication using `4` 64-bit limbs. Because BN254 `p` has spare top bits (`2` spare bits for BN254 `254 < 256`; `3` spare bits for BLS12-381 `381 < 384`), the intermediate top carry stays strictly in `t[N_LIMBS]`, fitting in AArch64 general-purpose registers with zero stack spills. Final branchless conditional subtraction adds `2 * 4 + 1` instructions. Verified across `407/407` adversarial and random pairs against `(a * b * R^-1) mod p` with constant instruction count `157`.
2. **`verify_fp12_karatsuba_54m` (`54` `F_p` muls per `F_{p^12}` mul):** Tower `F_p -> F_{p^2} = F_p[u]/(u^2+1) -> F_{p^6} = F_{p^2}[v]/(v^3-xi) -> F_{p^12} = F_{p^6}[w]/(w^2-v)` with Karatsuba factor `3 * 6 * 3 = 54` `F_p` multiplications, verified bit-exact against schoolbook tower multiplication on `10/10` random pairs.

## 3. Pure-Multiplicative Walk & Derived `lo_run = 0.9974`

- `sigma_eff = sqrt(r) * sqrt(R / (R - 1))` (`merger_factor = 1.0000004768` for `R = 2^20`)
- `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^128.590828` (`TAU_CAP = 6.0`)
- `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^127.123327`
- **Global termination & storage policy (deriving `lo_run = 0.9974`):**
  1. Rayleigh tail at `s_cap`: `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^54` (`256` B/entry = `2^62` B `<= 2^66` B): `n_trails_cap = s_cap / 2^88`, Markov overflow bound `n_trails_cap / 2^54 = 0.000092`.
  3. Subgroup-order exception term: `p_exc = 6 * s_cap / r = 2^-122.42`.
  4. Subtracting all failure events gives **`lo_run_raw = 0.997429 >= 0.9974`**.

## 4. Exact Per-Step Instruction Schedule & Complete Ledger (`C = 20,000`)

Every line item below matches `insn_items` in `experiment.py` 1-to-1:

| Line item | Insns / step | Basis |
| --- | ---: | --- |
| `fp_mul_54x_fp12_karatsuba` | `8478` | Derived from counted kernel / tower structure |
| `fp_add_sub_96x_tower` | `1920` | Derived from counted kernel / tower structure |
| `table_idx_load_fp12` | `192` | Derived from counted kernel / tower structure |
| `dp_check_and_cap` | `10` | Derived from counted kernel / tower structure |
| `loop_and_store` | `64` | Derived from counted kernel / tower structure |
| **Total `r_insns_per_step`** | **`10664`** | **`0.533200` units/step** at `C = 20,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 20,000`):**
- `w_walk = e_steps * 0.533200 = 2^126.216075` units
- `w_cap_overflows = 2^103.151604` units (matching `trail_cap = 20 * 2^88`)
- `w_pre_post = 2^92.414677` units (pairing setup `g = e(P, Q_0)`, `2^20`-entry table build, `2^42` trail starts, DP I/O, 2-trail replay, final pairing check)
- `e_run = 2^126.216076` units
- **`e_total = 1 + p_gate * e_run = 2^124.861377 <= 2^125.00`** (headroom **`0.138623` bits**)

## 5. Verification (`experiment.py`)

Running `python3 -B submissions/bn254-pairing-inversion/rho-gt-cios-12480/experiment.py` verifies:
1. Counted `4x4` CIOS Montgomery `F_p` multiplication (`157` insns) on `407/407` adversarial + random pairs.
2. Exact 54-mul Karatsuba `F_{p^12}` tower multiplication on `10/10` random pairs against schoolbook multiplication.
3. **200-trial pure-multiplicative (`|E|=1`) replay-only DP Pollard-rho** on safe-prime subgroup `q = 30467, r = 15233` (`R = 64`, `d = 2`, enforced `t_cap_enforced = 428`): **`199/200` recovered within cap**, `mean_transitions = 138.51` vs. theory `158.69`.
4. Derived `lo_run_used = 0.9974 <= 0.997429`, exact rational `FIX-U` gate, memory bound (`2^62.00 <= 2^66` bytes), and `e_total_log2 = 124.861377 <= 125.00`.

## 6. Limitations, Assumptions & Provenance

- **Heuristic scope (`exploratory-v1`):** The expected step count relies on the standard Pollard-rho random-mapping heuristic on the pure-multiplicative walk over `G_T` with `R = 2^20` pseudorandom offsets `M_j = g^{a_j} z^{b_j}`. Production mixing for `lo_run = 0.9974` is an explicit exploratory premise rather than an extrapolation from the toy `r = 15,233` subgroup.
- **Finite-group directed cycles:** Any deterministic map on finite `G_T` necessarily contains directed cycles, which are handled by the global termination cap `TAU_CAP = 6.0` and DP storage cap `DP_CAP_ENTRIES = 2^54` (no negation canonicalization, no checkpointing, no deterministic cycle-escape mechanism, and no `H-MIX-ESC`).
- **Fixed-offset merger factor:** Distinct predecessors choosing the same offset `j` satisfy `A * M_j != B * M_j` (multiplication is injective on `G_T`), so only `(R - 1)/R` of predecessor pairs can produce a new merger, multiplying ideal birthday steps by `sqrt(R / (R - 1)) = 1.0000004768`.
- **Reproduce locally:** `echo '{"seed": 20261217}' | python3 -B submissions/bn254-pairing-inversion/rho-gt-cios-12480/experiment.py`.
