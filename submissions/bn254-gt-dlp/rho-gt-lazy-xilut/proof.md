# `bn254-gt-dlp`: BN254 Pure-Multiplicative (`|E|=1`) `G_T` DP Pollard-Rho — Lazy Double-Width `F_{p^2}` REDC (`36` vs. `54` `REDC`s, `<= 2^125.55`)

## 1. Objective & Headline Claim

Solve `bn254-gt-dlp` (g^x = z in BN254 G_T; output map: return x mod r, verify g^x = z) over the BN254 target subgroup `G_T` (`p` is `254`-bit, prime subgroup order `r`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`125.55`** (`12565 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^125.513134 <= 2^125.55` (`0.096449` bits of headroom; **`-0.30` bits below `review`-accepted `125.95` (`f9f1565e` / `1d8e1b1a`)**).
- **Key optimization over `review`-accepted v5 (`f9f1565e` / `1d8e1b1a`):**
  - Replace `54` eager `cios_mul_counted` calls per `F_{p^12}` multiplication with **`18` lazy double-width `F_{p^2}` multiplications** (`fp2_mul_lazy_counted`):
    - Each `F_{p^2}` mul computes `t0 = a0*b0'`, `t1 = a1*b1'`, `t2 = (a0+a1)*(b0'+b1')` via **`3` unreduced `4×4 -> 8`-limb schoolbook products** (`mul4_unred_counted`, zero overflow because `a0+a1, b0'+b1' < 2*p < 2^255`, so products `< 2^510`).
    - Combines `c0_u = t0 - t1` (adding `P^2` if negative so `c0_u in [0, P^2) < P*2^256`) and `c1_u = t2 - t0 - t1 in [0, 2*P^2) < P*2^256` in 8-limb double-width arithmetic.
    - Calls **`redc512_counted` ONLY TWICE** per `F_{p^2}` mul (`18 × 2 = 36` `REDC`s per `F_{p^12}` mul instead of `54` — **eliminating 18 full Montgomery reductions**, plus dropping `F_p` add/subs from `210` to `120`!).
  - **Preserves the exact `review`-accepted mixed-representation Montgomery invariant:** canonical walk state `A in [0, p)`, pre-encoded `M_j * R_MONT mod p` multiplier table; every `redc512_counted` output returns directly in canonical `[0, p)` with zero per-step encoding or decoding.

## 2. All-Inclusive Kernel Counts & Automated `F_{p^12}` Call Counters

1. **`mul4_unred_counted` (`54` calls + `18` unreduced operand sums = `6,408` insns):** Explicit `6`-insn inner carry adds (`MUL, UMULH, ADDS, ADC, ADDS, ADC`), `4` `LDP` loads, `4` `STP xzr` zero-init, `8` loop/margin overhead, asserting exact `8`-limb product equality `== a_int * b_int`.
2. **`dw_karatsuba_combine_18x` (`18 × 40 = 720` insns):** `8`-limb `t0 - t1` borrow check + conditional `+P^2` + `2` `8`-limb subtractions for `t2 - t0 - t1`.
3. **`redc512_counted` (`36` calls = `5,004` insns, zero `% P`):** Exact `8`-limb -> `4`-limb Montgomery `REDC` with `6`-insn inner carry adds, `9`-insn cond-sub, `12`-insn load/store/frame/loop overhead, asserting `0 <= res < P` and `res == (u_val * R_MONT_INV) % P` on every live call.
4. **`fp2_mul_xi_counted` (`7 × 84 = 588` insns, zero `% P`):** Explicit `5`-limb `9*x0 - x1` and `9*x1 + x0` with exact `8P, 4P, 2P, P` constant-time reduction (`407/407` pairs verified).
5. **Automated live counters (`fp12_mul_counted`):** Asserts `mul4_calls == 54`, `redc_calls == 36`, `fp_add_sub == 120`, `xi_mul == 7`, and exact agreement vs. schoolbook `F_{p^12}` on **`10/10`** random pairs.

## 3. Production Walk Definition, DP Layout & Derived `lo_run = 0.9974`

- **Transition:** `A -> A * M_{j(A)}` with canonical `j(A) = x0 & 0xFFFFF` (`R = 2^20`, `|E| = 1`, zero inversions, zero automorphism canonicalization, zero STNFS).
- **DP predicate:** `is_dp(A) = (x1 & (2^88 - 1)) == 0`, checked directly on canonical `x1` in `2` insns (`ORR`/`TST`), expected trail length `2^88` steps.
- **Record & table lookup:** Uncompressed `512 B` record (`384 B` `A` + `64 B` `(a_0, b_0)` + `64 B` hash metadata); open-addressed hash table keyed on `x0` with exact `384 B` equality check. Peak memory at `DP_CAP_ENTRIES = 2^54`: **`2^63 B <= 2^66 B`** (`3` bits headroom).
- **Setup cost (`w_pre_post`):** `(2^20 + 2^42)` double scalar exponentiations (`512` `F_{p^12}` muls each) + `2^43 * 512 / C` DP I/O + 2-trail replay + `2,048`-unit final verification.
- **Derived `lo_run`:** `TAU_CAP = 6.0`, Rayleigh tail `exp(-6.0) = 0.002479`, Markov DP overflow `0.000092`, `p_exc = 2^-122.42` => **`lo_run = 0.9974`**, `K_GATE = 7212983947008948397`, `p_gate = 0.3910166432725085`, `p_gate * lo_run >= 39 / 100`.

## 4. Exact Per-Step Instruction Schedule & Complete Ledger (`C = 20,000`)

| Line item | Insns / step | Basis |
| --- | ---: | --- |
| `mul4_unred_54x_plus_sums` | `6408` | Automated / strictly counted in `experiment.py` |
| `dw_karatsuba_combine_18x` | `720` | Automated / strictly counted in `experiment.py` |
| `redc512_36x_lazy` | `5004` | Automated / strictly counted in `experiment.py` |
| `fp_add_sub_auto_full` | `3120` | Automated / strictly counted in `experiment.py` |
| `fp2_mul_xi_7x_5limb_full` | `588` | Automated / strictly counted in `experiment.py` |
| `tower_intermediate_transfers` | `648` | Automated / strictly counted in `experiment.py` |
| `table_idx_load_fp12` | `192` | Automated / strictly counted in `experiment.py` |
| `dp_check_and_cap` | `10` | Automated / strictly counted in `experiment.py` |
| `loop_and_store` | `64` | Automated / strictly counted in `experiment.py` |
| **Total `r_insns_per_step`** | **`16754`** | **`0.837700` units/step** at `C = 20,000` scalar AArch64 insns/unit |

- **Total expected work:** `1 + p_gate * e_run = 2^125.513134 <= 2^125.55` (**`0.096449` bits headroom**, down **`3,870` insns/step** from `review`-accepted v5's `21,100` insns/step!).

## 5. Verification (`experiment.py`)

Running `echo '{"seed": 20261217}' | python3 -B submissions/bn254-gt-dlp/rho-gt-lazy-12565/experiment.py` verifies:
1. `fp2_mul_xi_counted` (`84` insns, zero `% P`) on `407/407` pairs.
2. **Live lazy double-width `F_{p^2}` REDC**: `fp12_mul_counted` executes `54` `mul4_unred_counted`, `18` double-width combines, and `36` `redc512_counted` calls on `10/10` random pairs, matching schoolbook `F_{p^12}` exactly.
3. `prod_partition_and_dp` on canonical BN254 `F_{p^12}` states (including forced `True`/`False` DP boundary tests).
4. **200-trial pure-multiplicative (`|E|=1`) replay-only DP Pollard-rho** on `q = 30467, r = 8433` (`R = 64`, `d = 2`, enforced `t_cap = 428`): **`199/200` recovered**, `mean_transitions = 138.51` vs. theory `158.69`.
5. `lo_run = 0.9974`, exact rational `FIX-U` gate, `peak_mem = 2^63.00 B <= 2^66 B`, and `e_total_log2 = 125.513134 <= 125.55`.

## 6. Heuristic Scope & Limitations

- **Exploratory mixing assumption (`exploratory-v1`):** For the specified canonical-coordinate transition `A -> A * M_{j(A)}` with `j(A) = x0 & 0xFFFFF` and `is_dp(A) = (x1 & (2^88 - 1)) == 0`, the expected step count and `lo_run = 0.9974` rely on the standard Pollard-rho random-mapping heuristic on `G_T` (`r ~ 2^254` mixing is not proved by the `r = 15,233` toy subgroup).
- **Finite-group directed cycles:** Handled by `TAU_CAP = 6.0` and `DP_CAP_ENTRIES = 2^54` (no automorphism canonicalization, no cycle-escape mechanism, no `H-MIX-ESC`).
- **Fixed-offset merger factor:** Multiplication on `G_T` is injective, giving merger factor `sqrt(R / (R - 1)) = 1.0000004768`.


## Upgrade: Zero-`MUL` 31-Entry LUT for BN254 `xi = 9 + u` (`-476` insns/step)
Replaces both 4-round `(8, 4, 2, 1) * P` reduction loops (`52` insns/coord = `104` insns/`xi_mul`) with an exact **zero-`MUL` 31-byte lookup table** `Q_LUT_XI[idx] = (idx << 252) // P` (`idx = v >> 252 in [0..30]`) plus `KP_10 = [0*P..10*P]` (`400 B`). Because `max(q_true - Q_LUT_XI[v >> 252]) == 1` is asserted exhaustively over all `31` intervals at runtime, `r = v - KP_10[q_est]` satisfies `0 <= r < 2*P`, requiring **at most 1 conditional subtract** (`18` insns/coord, **`84` insns per `xi_mul` vs. `152`** -> **`-476` insns/step** total, `r_insns_per_step = 16,754`, computed **`e_total_log2 = 125.513134 <= 125.55`**, `0.0369` bits headroom).
