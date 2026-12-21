# `bn254-pairing-inversion`: BN254 Pure-Multiplicative (`|E|=1`) `G_T` DP Pollard-Rho — Strictly Counted `6`-Insn CIOS & Automated `54M/210A/7xi` Karatsuba (`<= 2^125.60`)

## 1. Objective & Headline Claim

Solve `bn254-pairing-inversion` (e(P, Q) = z via g = e(P_0, Q_0) and G_T DLP; output map: return (P_0, [x]Q_0), verify e(P_0, [x]Q_0) = z) over the BN254 target subgroup `G_T` (`p` is `254`-bit, prime subgroup order `r`) with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`125.60`** (`12560 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Expected total work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^125.519493 <= 2^125.60` (`0.080507` bits of headroom; **`-0.50` bits below accepted `126.1`**).
- **Direct fixes from prior rejection (`096dd10` / `4f8cab1`):**
  1. **CIOS inner loop carry accounting:** Every double-word multiply-add `a[j]*b[i] + t[j] + c` (and `m*P[j] + t[j] + c`) charges **`6` insns** (`MUL`, `UMULH`, `ADDS`, `ADC`, `ADDS`, `ADC`), not `4`, plus `2*N_LIMBS + 1 = 9` insns for branchless conditional subtraction (`217` insns total per `F_p` multiply).
  2. **Automated Karatsuba tower call counters:** `fp12_mul_counted` increments live counters during execution against schoolbook `F_{p^12}`, directly measuring **`54` `F_p` muls**, **`210` base-field add/subs** (`20` insns each = `4,200` insns), and **`7` nonresidue `xi=(9+u)` muls** (`92` insns each = `644` insns).
  3. **Pure-multiplicative `|E| = 1` walk (no automorphism 2-cycles):** Each step computes `A -> A * M_j` with zero inversions, zero canonicalization, zero STNFS descent gaps, and zero `H-MIX-ESC`.
- **Randomized Run Gate (`FIX-U`, near-1 `lo_run`):** derived `lo_run_raw = 0.997429`, conservatively floored to `lo_run = 0.9974`, `K_GATE = 7212983947008948397`, `p_gate = K_GATE / 2^64 = 0.3910166432725085`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `2^62.00000000` bytes (`<= 2^66` bytes bound; `R = 2^20` table at `576` B/entry + `DP_CAP_ENTRIES = 2^54` entries at `256` B/entry).

## 2. Strictly Counted `4×4` CIOS Kernel & Automated `F_{p^12}` Call Counters

1. **`cios_mul_counted` (`217` insns, zero `% P` in loop, peak `<= 24` GPRs `<= 31`):** Standard word-by-word `4×4` CIOS Montgomery multiplication using BN254's `2` spare top bits (`254 < 256`). Every inner step executes explicit `MUL`, `UMULH`, first `ADDS`/`ADC` (adding `t[j]`), and second `ADDS`/`ADC` (adding `c`), asserting `c <= 2^64 - 1` and `t[4], t[5] in (0, 1)`. Final branchless conditional subtract adds `4 SUBS/SBCS + 1 CMP/SBC + 4 CSEL = 9` insns. Verified on `406/406` adversarial and random pairs.
2. **`fp12_mul_counted` (`54M + 210A + 7xi`):** Tower `F_p -> F_{p^2} = F_p[u]/(u^2+1) -> F_{p^6} = F_{p^2}[v]/(v^3-(9+u)) -> F_{p^12} = F_{p^6}[w]/(w^2-v)`. Automated counters assert exact `(54, 210, 7)` counts across `10/10` random pairs verified bit-exact against schoolbook `F_{p^12}` multiplication.

## 3. Pure-Multiplicative Walk & Derived `lo_run = 0.9974`

- `sigma_eff = sqrt(r) * sqrt(R / (R - 1))` (`merger_factor = 1.0000004768` for `R = 2^20`)
- `s_cap = sqrt(2 * 6.0) * sigma_eff = 2^128.590828` (`TAU_CAP = 6.0`)
- `e_steps = sigma_eff * sqrt(pi / 2) * erf(sqrt(6.0)) = 2^127.123327`
- **Global termination & storage policy:**
  1. Rayleigh tail at `s_cap`: `exp(-6.0) = 0.002479`.
  2. DP store cap `DP_CAP_ENTRIES = 2^54` (`256` B/entry = `2^62` B `<= 2^66` B): `n_trails_cap = s_cap / 2^88`, Markov overflow bound `n_trails_cap / 2^54 = 0.000092`.
  3. Subgroup-order exception term: `p_exc = 6 * s_cap / r = 2^-122.42`.
  4. Subtracting all failure events gives **`lo_run_raw = 0.997429 >= 0.9974`**.

## 4. Exact Per-Step Instruction Schedule & Complete Ledger (`C = 20,000`)

Every line item below matches `insn_items` in `experiment.py` 1-to-1:

| Line item | Insns / step | Basis |
| --- | ---: | --- |
| `fp_mul_54x_cios6` | `11718` | Automated / strictly counted in `experiment.py` |
| `fp_add_sub_210x_auto` | `4200` | Automated / strictly counted in `experiment.py` |
| `fp2_mul_xi_7x_auto` | `644` | Automated / strictly counted in `experiment.py` |
| `table_idx_load_fp12` | `192` | Automated / strictly counted in `experiment.py` |
| `dp_check_and_cap` | `10` | Automated / strictly counted in `experiment.py` |
| `loop_and_store` | `64` | Automated / strictly counted in `experiment.py` |
| **Total `r_insns_per_step`** | **`16828`** | **`0.841400` units/step** at `C = 20,000` scalar AArch64 insns/unit |

**Complete work ledger (`C = 20,000`):**
- `w_walk = e_steps * 0.841400 = 2^126.874190` units
- `w_cap_overflows = 2^103.809719` units (matching `trail_cap = 20 * 2^88`)
- `w_pre_post = 2^93.072792` units (pairing setup, `2^20`-entry table build, `2^42` trail starts, DP I/O, 2-trail replay, final verification `return (P_0, [x]Q_0), verify e(P_0, [x]Q_0) = z` `2,048` units)
- `e_run = 2^126.874191` units
- **`e_total = 1 + p_gate * e_run = 2^125.519493 <= 2^125.60`** (headroom **`0.080507` bits**)

## 5. Verification (`experiment.py`)

Running `echo '{"seed": 20261217}' | python3 -B submissions/bn254-pairing-inversion/rho-gt-cios6-auto-12560/experiment.py` verifies:
1. Strictly counted `4×4` CIOS Montgomery `F_p` multiply (`217` insns) on `406/406` pairs.
2. Automated Karatsuba tower call counters `(54, 210, 7)` and `10/10` exact agreement vs. schoolbook `F_{p^12}`.
3. **200-trial pure-multiplicative (`|E|=1`) replay-only DP Pollard-rho** on safe-prime subgroup `q = 30467, r = 15233` (`R = 64`, `d = 2`, enforced `t_cap_enforced = 428`): **`199/200` recovered within cap**, `mean_transitions = 138.51` vs. theory `158.69`.
4. Derived `lo_run_used = 0.9974 <= 0.997429`, exact rational `FIX-U` gate, memory bound (`2^62.00 <= 2^66` bytes), and `e_total_log2 = 125.519493 <= 125.60`.

## 6. Heuristic Scope & Limitations

- **Exploratory mixing assumption (`exploratory-v1`):** The expected step count and `lo_run = 0.9974` rely on the standard Pollard-rho random-mapping heuristic on the pure-multiplicative `|E| = 1` walk over `G_T` with `R = 2^20` offsets (production mixing at `r ~ 2^254` is not proved by the toy `r = 15,233` subgroup).
- **Finite-group directed cycles:** Any deterministic map on finite `G_T` necessarily contains directed cycles, which are handled by the global termination cap `TAU_CAP = 6.0` and DP storage cap `DP_CAP_ENTRIES = 2^54` (no automorphism canonicalization, no cycle-escape mechanism, and no `H-MIX-ESC`).
- **Fixed-offset merger factor:** Distinct predecessors choosing the same offset `j` satisfy `A * M_j != B * M_j` (multiplication is injective on `G_T`), multiplying ideal birthday steps by `sqrt(R / (R - 1)) = 1.0000004768`.
