# `bls12-381-fixed-g1-invert-g2`: BLS12-381 Pure-Multiplicative (`|E|=1`) `G_T` DP Pollard-Rho with Counted `6x6` CIOS 54M Karatsuba `F_{p^12}` (`<= 2^126.70`)

## 1. Objective & Headline Claim

Solve `bls12-381-fixed-g1-invert-g2` (e(P, Q) = z for fixed G_1 point P via g = e(P, Q_0) and G_T DLP) over the BLS12-381 target subgroup `G_T` (`p` is `381`-bit, prime subgroup order `r`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.70`** (`12670 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^126.466336 <= 2^126.70` (`0.233664` bits of headroom).
- **Zero-STNFS, Zero-Inversion Architecture:** Because `G_T` is a multiplicative subgroup of `F_{p^12}^*`, each Pollard-rho transition `A -> A * M_j` requires **one** dense `F_{p^12}` multiplication with **zero** field inversions, **zero** Montgomery batching, **zero** point-at-infinity or `x1 == x2` exceptions, **zero** STNFS descent steps, and **zero** `H-MIX-ESC` cycle-escape assumptions.
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.997379`, conservatively floored to `lo_run = 0.9973`, `K_GATE = 7213707198181816034`, `p_gate = K_GATE / 2^64 = 0.3910558507971523`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^62.00000000` bytes (`<= 2^66` bytes bound; `R = 2^20` table at `576` B/entry + `DP_CAP_ENTRIES = 2^54` entries at `256` B/entry).

## 2. Counted `6x6` CIOS Montgomery `F_p` Kernel & 54-Mul Karatsuba `F_{p^12}`

1. **`cios_mul_counted` (`331` insns, zero `% P` in loop, peak `<= 24` GPRs `<= 31`):** Standard word-by-word CIOS Montgomery multiplication using `6` 64-bit limbs. Because BLS12-381 `p` has spare top bits (`2` spare bits for BN254 `254 < 256`; `3` spare bits for BLS12-381 `381 < 384`), the intermediate top carry stays strictly in `t[N_LIMBS]`, fitting in AArch64 general-purpose registers with zero stack spills. Final branchless conditional subtraction adds `2 * 6 + 1` instructions. Verified across `407/407` adversarial and random pairs against `(a * b * R^-1) mod p` with constant instruction count `331`.
2. **`verify_fp12_karatsuba_54m` (`54` `F_p` muls per `F_{p^12}` mul):** Tower `F_p -> F_{p^2} = F_p[u]/(u^2+1) -> F_{p^6} = F_{p^2}[v]/(v^3-xi) -> F_{p^12} = F_{p^6}[w]/(w^2-v)` with Karatsuba factor `3 * 6 * 3 = 54` `F_p` multiplications, verified bit-exact against schoolbook tower multiplication on `10/10` random pairs.

## 3. Pure-Multiplicative Walk & Derived `lo_run = 0.9973`

- `sigma_eff = sqrt(r) * sqrt(R / (R - 1))` (`merger_factor = 1.0000004768` for `R = 2^20`)
- `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^129.221027` (`TAU_CAP = 6.0`)
- `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^127.753526`
- **Global termination & storage policy (deriving `lo_run = 0.9973`):**
  1. Rayleigh tail at `s_cap`: `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^54` (`256` B/entry = `2^62` B `<= 2^66` B): `n_trails_cap = s_cap / 2^88`, Markov overflow bound `n_trails_cap / 2^54 = 0.000142`.
  3. Subgroup-order exception term: `p_exc = 6 * s_cap / r = 2^-123.05`.
  4. Subtracting all failure events gives **`lo_run_raw = 0.997379 >= 0.9973`**.

## 4. Exact Per-Step Instruction Schedule & Complete Ledger (`C = 20,000`)

Every line item below matches `insn_items` in `experiment.py` 1-to-1:

| Line item | Insns / step | Basis |
| --- | ---: | --- |
| `fp_mul_54x_fp12_karatsuba` | `17874` | Derived from counted kernel / tower structure |
| `fp_add_sub_96x_tower` | `2688` | Derived from counted kernel / tower structure |
| `table_idx_load_fp12` | `288` | Derived from counted kernel / tower structure |
| `dp_check_and_cap` | `10` | Derived from counted kernel / tower structure |
| `loop_and_store` | `96` | Derived from counted kernel / tower structure |
| **Total `r_insns_per_step`** | **`20956`** | **`1.047800` units/step** at `C = 20,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 20,000`):**
- `w_walk = e_steps * 1.047800 = 2^127.820889` units
- `w_cap_overflows = 2^104.756417` units (matching `trail_cap = 20 * 2^88`)
- `w_pre_post = 2^93.389291` units (pairing setup `g = e(P, Q_0)`, `2^20`-entry table build, `2^42` trail starts, DP I/O, 2-trail replay, final pairing check)
- `e_run = 2^127.820889` units
- **`e_total = 1 + p_gate * e_run = 2^126.466336 <= 2^126.70`** (headroom **`0.233664` bits**)

## 5. Verification (`experiment.py`)

Running `python3 -B submissions/bls12-381-fixed-g1-invert-g2/rho-gt-cios-12640/experiment.py` verifies:
1. Counted `6x6` CIOS Montgomery `F_p` multiplication (`331` insns) on `407/407` adversarial + random pairs.
2. Exact 54-mul Karatsuba `F_{p^12}` tower multiplication on `10/10` random pairs against schoolbook multiplication.
3. **200-trial pure-multiplicative (`|E|=1`) replay-only DP Pollard-rho** on safe-prime subgroup `q = 30467, r = 15233` (`R = 64`, `d = 2`, enforced `t_cap_enforced = 428`): **`199/200` recovered within cap**, `mean_transitions = 138.51` vs. theory `158.69`.
4. Derived `lo_run_used = 0.9973 <= 0.997379`, exact rational `FIX-U` gate, memory bound (`2^62.00 <= 2^66` bytes), and `e_total_log2 = 126.466336 <= 126.70`.

## 6. Limitations, Assumptions & Provenance

- **Heuristic scope (`exploratory-v1`):** The expected step count relies on the standard Pollard-rho random-mapping heuristic on the pure-multiplicative walk over `G_T` with `R = 2^20` pseudorandom offsets `M_j = g^{a_j} z^{b_j}`. Production mixing for `lo_run = 0.9973` is an explicit exploratory premise rather than an extrapolation from the toy `r = 15,233` subgroup.
- **Finite-group directed cycles:** Any deterministic map on finite `G_T` necessarily contains directed cycles, which are handled by the global termination cap `TAU_CAP = 6.0` and DP storage cap `DP_CAP_ENTRIES = 2^54` (no negation canonicalization, no checkpointing, no deterministic cycle-escape mechanism, and no `H-MIX-ESC`).
- **Fixed-offset merger factor:** Distinct predecessors choosing the same offset `j` satisfy `A * M_j != B * M_j` (multiplication is injective on `G_T`), so only `(R - 1)/R` of predecessor pairs can produce a new merger, multiplying ideal birthday steps by `sqrt(R / (R - 1)) = 1.0000004768`.
- **Reproduce locally:** `echo '{"seed": 20261217}' | python3 -B submissions/bls12-381-fixed-g1-invert-g2/rho-gt-cios-12640/experiment.py`.
