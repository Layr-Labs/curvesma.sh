# `bn254-pairing-inversion`: BN254 Pure-Multiplicative (`|E|=1`) `G_T` DP Pollard-Rho — Live Mixed-Montgomery CIOS Invariant (`<= 2^125.95`)

## 1. Objective & Headline Claim

Solve `bn254-pairing-inversion` (e(P, Q) = z via g = e(P_0, Q_0) and G_T DLP; output map: return (P_0, [x]Q_0), verify e(P_0, [x]Q_0) = z) over the BN254 target subgroup `G_T` (`p` is `254`-bit, prime subgroup order `r`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`125.95`** (`12595 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^125.845872 <= 2^125.95` (`0.104128` bits of headroom; **`-0.15` bits below accepted `126.1`**).
- **Direct fix for `49084fd8` / `4a36674b` (mixed-representation Montgomery invariant):**
  - **Walk state `A` is stored in canonical form `[0, p)`** across all 12 `F_p` coordinates.
  - **Every multiplier-table entry `M_j` (`R = 2^20` entries) is pre-encoded in Montgomery form** `M_j' = M_j * R_MONT mod p` (`R_MONT = 2^256`) once during setup (`w_pre_post`).
  - Therefore, every hot-path `F_p` multiplication computes:
    $$\mathrm{CIOS}(a_{\text{canon}}, b_{\text{mont}}) = a_{\text{canon}} \cdot (b_{\text{canon}} \cdot R_{\text{MONT}}) \cdot R_{\text{MONT}}^-1 \equiv a_{\text{canon}} \cdot b_{\text{canon}} \pmod{p}$$
    **directly in canonical form `[0, p)` with zero per-step encoding and zero per-step decoding.**
  - **`fp_mul_hook` in `experiment.py` now invokes the live `cios_mul_counted(a_canon, to_mont(b_canon))` kernel** on every single one of the `54` `F_p` multiplications in `fp12_mul_counted`, verified **`10/10` end-to-end exact** against schoolbook `F_{p^12}` while asserting `fp_mul_insns_sum == 54 * 253 = 13,662`!
  - Note on Karatsuba sums inside `fp12_mul_counted`: because `A` is canonical and `M_j'` is Montgomery-encoded, linear combinations of `A`-coordinates remain canonical and linear combinations of `M_j'`-coordinates remain Montgomery-encoded (`(x + y) * R_MONT = x*R_MONT + y*R_MONT mod p`). Thus **every single `fp_mul_hook(a_lin, b_lin')` preserves the invariant automatically**.

## 2. All-Inclusive Kernel Counts & Automated `F_{p^12}` Call Counters

1. **`cios_mul_counted` (`253` insns = `217` arith + `36` overhead):** `6`-insn inner carry adds (`MUL, UMULH, ADDS, ADC, ADDS, ADC`), `9`-insn branchless conditional subtraction, plus `36` insns (`6` `LDP` loads, `3` `STP xzr` zero-init, `2` `STP` stores, `8` frame/call, `8` loop control, `9` transfer margin). Verified on `407/407` pairs with zero `% P`, **and invoked live across all `54 × 10 = 540` multiplications** inside `fp12_mul_counted`.
2. **`fp2_mul_xi_counted` (`152` insns, zero `% P`):** `8` load/store + `10 + 10` for 5-limb `9*x0`/`9*x1` + `15` for `9*x0 - x1` borrow fixup + `5` for `9*x1 + x0` + `104` for unrolled `8P, 4P, 2P, P` constant-time reduction (`8 + 10 + 10 + 15 + 5 + 104 = 152` insns). Verified on `407/407` pairs.
3. **`fp12_mul_counted` (`54M + 210A + 7xi`):** Automated counters assert exact `(54, 210, 7)` counts, `fp_mul_insns_sum == 13,662`, and `total_xi_insns == 1,064` across `10/10` random pairs verified bit-exact against schoolbook `F_{p^12}`.

## 3. Production Walk Definition, DP Layout & Derived `lo_run = 0.9974`

- **Transition:** `A -> A * M_{j(A)}` with canonical `j(A) = x0 & 0xFFFFF` (`R = 2^20`, `|E| = 1`, zero inversions, zero automorphism canonicalization, zero STNFS).
- **DP predicate:** `is_dp(A) = (x1 & (2^88 - 1)) == 0`, checked directly on canonical `x1` in `2` insns (`ORR`/`TST`), expected trail length `2^88` steps.
- **Record & table lookup:** Uncompressed `512 B` record (`384 B` `A` + `64 B` `(a_0, b_0)` + `64 B` metadata); open-addressed hash table keyed on `x0` with exact `384 B` equality check. Peak memory at `DP_CAP_ENTRIES = 2^54`: **`2^63 B <= 2^66 B`** (`3` bits headroom).
- **Setup cost (`w_pre_post`):** `(2^20 + 2^42)` double scalar exponentiations (`512` `F_{p^12}` muls = `540.160` units each; one-time Montgomery encoding of `M_j` costs `12` `F_p` muls per table entry, negligible vs. `512` `F_{p^12}` muls) + `2^43 * 512 / C` DP I/O + 2-trail replay + `2,048`-unit final verification.
- **Derived `lo_run`:** `sigma_eff = sqrt(r) * sqrt(R / (R - 1))` (`merger_factor = 1.0000004768`), `s_cap = 2^128.590828` (`TAU_CAP = 6.0`), Rayleigh tail `0.002479`, Markov DP overflow `0.000092`, `p_exc = 2^-122.42` => **`lo_run_raw = 0.997429 >= 0.9974`**, `p_gate = 0.3910166432725085`, `p_gate * lo_run >= 39 / 100`.

## 4. Exact Per-Step Instruction Schedule & Complete Ledger (`C = 20,000`)

| Line item | Insns / step | Basis |
| --- | ---: | --- |
| `fp_mul_54x_cios6_full` | `13662` | Automated / strictly counted in `experiment.py` |
| `fp_add_sub_210x_auto_full` | `5460` | Automated / strictly counted in `experiment.py` |
| `fp2_mul_xi_7x_5limb_full` | `1064` | Automated / strictly counted in `experiment.py` |
| `tower_intermediate_transfers` | `648` | Automated / strictly counted in `experiment.py` |
| `table_idx_load_fp12` | `192` | Automated / strictly counted in `experiment.py` |
| `dp_check_and_cap` | `10` | Automated / strictly counted in `experiment.py` |
| `loop_and_store` | `64` | Automated / strictly counted in `experiment.py` |
| **Total `r_insns_per_step`** | **`21100`** | **`1.055000` units/step** at `C = 20,000` scalar AArch64 insns/unit |

- `w_walk = e_steps * 1.055000 = 2^127.200570` units
- `w_cap_overflows = 2^104.136098` units (matching `trail_cap = 20 * 2^88`)
- `w_pre_post = 2^93.399171` units
- `e_run = 2^127.200570` units
- **`e_total = 1 + p_gate * e_run = 2^125.845872 <= 2^125.95`** (headroom **`0.104128` bits**)

## 5. Verification (`experiment.py`)

Running `echo '{"seed": 20261217}' | python3 -B submissions/bn254-pairing-inversion/rho-gt-cios6-mixed-12595/experiment.py` verifies:
1. All-inclusive `4×4` CIOS mul (`253` insns) and explicit `5`-limb `fp2_mul_xi_counted` (`152` insns, zero `% P`) on `407/407` pairs.
2. **Live mixed-representation Montgomery invariant**: `fp12_mul_counted` calls `cios_mul_counted(a_canon, to_mont(b_canon))` on all `54` multiplications across `10/10` random pairs, matching schoolbook `F_{p^12}` exactly and asserting `fp_mul_insns_sum == 13,662`.
3. `prod_partition_and_dp` on canonical BN254 `F_{p^12}` states (including forced `True`/`False` DP boundary tests).
4. **200-trial pure-multiplicative (`|E|=1`) replay-only DP Pollard-rho** on `q = 30467, r = 15233` (`R = 64`, `d = 2`, enforced `t_cap = 428`): **`199/200` recovered**, `mean_transitions = 138.51` vs. theory `158.69`.
5. `lo_run_used = 0.9974 <= 0.997429`, exact rational `FIX-U` gate, `peak_mem = 2^63.00 B <= 2^66 B`, and `e_total_log2 = 125.845872 <= 125.95`.

## 6. Heuristic Scope & Limitations

- **Exploratory mixing assumption (`exploratory-v1`):** For the specified canonical-coordinate transition `A -> A * M_{j(A)}` with `j(A) = x0 & 0xFFFFF` and `is_dp(A) = (x1 & (2^88 - 1)) == 0`, the expected step count and `lo_run = 0.9974` rely on the standard Pollard-rho random-mapping heuristic on `G_T` (`r ~ 2^254` mixing is not proved by the `r = 15,233` toy subgroup).
- **Finite-group directed cycles:** Handled by `TAU_CAP = 6.0` and `DP_CAP_ENTRIES = 2^54` (no automorphism canonicalization, no cycle-escape mechanism, no `H-MIX-ESC`).
- **Fixed-offset merger factor:** Multiplication on `G_T` is injective, giving merger factor `sqrt(R / (R - 1)) = 1.0000004768`.
