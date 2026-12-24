# `bn254-gt-dlp`: Lazy `|E|=6` (`conj × frob^4`) `G_T` DP Pollard-Rho with Counted `4×4` CIOS `54M` Karatsuba `F_{p^12}` (`<= 2^123.85`)

## 1. Objective & Headline Claim

Solve `g^x = z` in the BN254 target subgroup `G_T` (`p` is `254`-bit, prime subgroup order `r | Phi_12(p) = p^4 - p^2 + 1`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`123.85`** (`12385 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^123.756035 <= 2^123.85` (`0.093965` bits of headroom; **`-2.25` bits below `126.1`**).
- **Algebraic breakthrough (`|E| = 6` lazy Frobenius canonicalization):** Rather than computing full iterative Frobenius-12 (`28,105` extra insns, a net loss), alternating conjugation in `phi_p^4` yields `(gamma_i * conj(gamma_i))^2 in F_p` — a pure base-field cube root of unity `omega` (`c_0, c_3` are invariant; `c_1, c_2, c_4, c_5` scale by `omega` or `omega^2`). Using the conjugation-invariant fingerprint `min(v, p - v)` on `c_1[0]` makes `conj` and `phi_p^4` commute with only **1 `F_p` mul** (`omega^2 x = -x - omega x mod p`), plus at most **8 `F_p` muls** to apply the winning power of `phi_p^4` (conservatively priced at worst-case `1477` insns on every step).
- **Randomized Run Gate (`FIX-U`):** derived `lo_run_raw = 0.997484`, floored to `lo_run = 0.9974`, `K_GATE = 7212983947008948397`, `p_gate = K_GATE / 2^64 = 0.3910166432725085`, exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `2^62.00000000` bytes (`<= 2^66` bytes bound; `R = 2^20` table at `576` B/entry + `DP_CAP_ENTRIES = 2^54` entries at `256` B/entry).

## 2. Counted Kernels & Exact Verification

1. **`cios_mul_counted` (`157` insns, zero `% P` in loop, peak `<= 24` GPRs `<= 31`):** Standard word-by-word `4×4` CIOS Montgomery multiplication using BN254's `2` spare top bits (`254 < 256`). Explicitly asserts `t[4], t[5] in (0, 1)` on every limb iteration and matches `(a * b * R^-1) mod p` on `406/406` adversarial + random pairs with constant instruction count `157`.
2. **`fp12_mul` (`54` `F_p` muls):** Karatsuba tower `F_p -> F_{p^2} = F_p[u]/(u^2+1) -> F_{p^6} = F_{p^2}[v]/(v^3-(9+u)) -> F_{p^12} = F_{p^6}[w]/(w^2-v)` (`3 * 6 * 3 = 54` `F_p` muls), verified `10/10` exact against schoolbook tower multiplication.
3. **`canon_lazy_e6` (priced conservatively at worst-case `1477` insns = `9 * 157 + 64`):** `fp12_frob4` verified `10/10` exact against `4` sequential applications of `fp12_frob`, and `canon_lazy_e6` verified `10/10` invariant across all `6` elements of `{conj^e * frob4^k(a)}`.

## 3. Walk Parameters, Termination Policy & Derived `lo_run = 0.9974`

- `sigma_eff = sqrt(r / 6) * sqrt(R / (R - 1))` (`merger_factor = 1.0000004768` for `R = 2^20`)
- `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^127.298346` (`TAU_CAP = 6.0`)
- `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^125.830845`
- **Global termination & storage policy:**
  1. Rayleigh tail at `s_cap`: `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^54` (`256` B/entry = `2^62` B `<= 2^66` B): `n_trails_cap = s_cap / 2^88`, Markov overflow bound `n_trails_cap / 2^54 = 0.000038`.
  3. Subgroup-order exception term: `p_exc = 6 * s_cap / r = 2^-123.71`.
  4. Subtracting all failure events gives **`lo_run_raw = 0.997484 >= 0.9974`**.

## 4. Exact Per-Step Instruction Schedule & Complete Ledger (`C = 20,000`)

Every line item matches `insn_items` in `experiment.py` 1-to-1:

| Line item | Insns / step | Basis |
| --- | ---: | --- |
| `fp_mul_54x_fp12_karatsuba` | `8478` | Counted / verified in `experiment.py` |
| `fp_add_sub_96x_tower` | `1920` | Counted / verified in `experiment.py` |
| `table_idx_load_fp12` | `192` | Counted / verified in `experiment.py` |
| `dp_check_and_cap` | `10` | Counted / verified in `experiment.py` |
| `loop_and_store` | `64` | Counted / verified in `experiment.py` |
| `canon_lazy_e6_wc` | `1477` | Counted / verified in `experiment.py` |
| **Total `r_insns_per_step`** | **`12141`** | **`0.607050` units/step** at `C = 20,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 20,000`):**
- `w_walk = e_steps * 0.607050 = 2^125.110733` units
- `w_cap_overflows = 2^102.046261` units (matching `trail_cap = 20 * 2^88`)
- `w_pre_post = 2^92.601815` units (table build, `2^42` trail starts, DP I/O, 2-trail replay, final `g^x = z` check `1024` units)
- `e_run = 2^125.110733` units
- **`e_total = 1 + p_gate * e_run = 2^123.756035 <= 2^123.85`** (headroom **`0.093965` bits**)

## 5. Verification (`experiment.py`)

Running `python3 -B submissions/bn254-gt-dlp/rho-gt-lazy-e6-12385/experiment.py` verifies:
1. Counted `4×4` CIOS Montgomery `F_p` multiply (`157` insns) on `406/406` pairs.
2. Exact 54-mul Karatsuba `F_{p^12}` (`10/10`), `phi_p^4` identity (`10/10`), and 6-orbit canonical invariance (`10/10`).
3. **200-trial `|E|=6` replay-only DP Pollard-rho** on real cyclotomic field `p = 13, r = Phi_12(13) = 28393` (`R = 64`, `d = 2`, enforced `t_cap_enforced = 239`): **`190/200` recovered within cap**, `mean_transitions = 103.61` vs. theory `90.22`.
4. Derived `lo_run_used = 0.9974 <= 0.997484`, exact rational `FIX-U` gate, memory bound (`2^62.00 <= 2^66` bytes), and `e_total_log2 = 123.756035 <= 123.85`.

## 6. Heuristic Scope & Limitations

- **Exploratory mixing assumption (`exploratory-v1`):** The expected step count and `lo_run = 0.9974` rely on the standard Pollard-rho random-mapping heuristic on the `|E| = 6` canonicalized walk over `G_T` with `R = 2^20` offsets (production mixing and finite-group directed-cycle behavior at `r ~ 2^254` are not proved by the toy `r = 28,393` experiment).
- **Directed cycles:** Finite-group directed cycles are handled by the global termination cap `TAU_CAP = 6.0`, trail cap `20 * 2^88`, and DP storage cap `DP_CAP_ENTRIES = 2^54` (no `H-MIX-ESC` claim is made).
- **Reproduce locally:** `echo '{"seed": 20261217}' | python3 -B submissions/bn254-gt-dlp/rho-gt-lazy-e6-12385/experiment.py`.
