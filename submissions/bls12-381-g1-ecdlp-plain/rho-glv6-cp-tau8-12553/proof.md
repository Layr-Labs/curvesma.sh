# BLS12-381 $G_1$ Plain ECDLP: 6-Class GLV + Negation Deterministic-Escape Checkpoint DP Pollard-Rho (`TAU_CAP = 8.0`, $\le 2^{125.53}$)

**Track**: `bls12-381-g1-ecdlp-plain`  
**Candidate**: `rho-glv6-cp-tau8-12553`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 2{,}000$ scalar AArch64 insns/unit)  
**Claimed Bound**: $\log_2(\text{expected total work}) \le \mathbf{125.53}$ (`12553 / 100`)  
**Verified `e_total_log2`**: **`125.526130`** (headroom `0.003870` bits)

## 1. Exact Expected-Work Ledger (`TAU_CAP = 8.0`, Generated from `experiment.py`)

| Quantity | Exact Value |
| :--- | :--- |
| `table_size` ($R$) | `1048576` ($2^{20}$) |
| `merger_factor` | `1.0000004768` |
| `tau_cap` | `8.0` |
| `s_cap_log2` | `128.136064` |
| `e_steps_log2` | `126.461721` |
| `r_insns_per_step` | `677` |
| `units_per_step` | `1.3385` |
| `w_walk_log2` | `126.882338` |
| `w_restarts_log2` | `112.755643` |
| `w_pre_post_log2` | `93.941576` |
| `e_run_log2` | `126.882419` |
| `peak_mem_log2` | `57.000000` |
| `p_rayleigh_tail` ($e^{-8.0}$) | `0.000335` |
| `p_dp_overflow_markov` ($s_{\text{cap}} / 2^{88+50}$) | `0.001073` |
| `p_exc_log2` | `-249.98` |
| `lo_run_derived` | **`0.998591`** |
| `lo_run_used` (floored to 4 decimals) | **`0.9985`** ($\ge 0.99$) |
| `k_gate` | `7205037745364772289` |
| `p_gate` (`k_gate / 2^64`) | **`0.390586`** ($< 0.45$) |
| `p_gate * lo_run_used` | `0.390000` ($\ge 0.39$) |
| **`e_total_log2`** | **`125.526130`** |
| **`claimed_bound`** | **`125.53`** (headroom `0.003870` bits) |

## 2. Toy Experiment Parity (`experiment.py`, seed `20261217`)

- `toy_p = 15139`, `toy_r = 15349`, `eq_order = 6`, `r_tbl = 64`, `dp_bits = 2`, `cp_period = 8`
- `tau_cap = 8.0`, `t_cap_enforced = 203`
- `recovered_within_cap = 100 / 100`
- `cycle_escapes = 24`, `escape_direct_dp_hits = 9`
- `mean_transitions = 62.13` (theory `67.39`)

## 3. Core Algorithm, Kernel, & Cycle Escape Details (Inherited Without Modification)

- **6-class GLV + negation quotient**: On BLS12-381 $G_1$ ($y^2 = x^3 + 4$ over 381-bit prime $p$, subgroup order 255-bit $r$), the GLV endomorphism $\phi(x, y) = (\beta x, y)$ satisfies $\beta^2 + \beta + 1 \equiv 0 \pmod p$ and $\phi(P) = [\lambda]P$ with $\lambda^2 + \lambda + 1 \equiv 0 \pmod r$. Together with negation $-(x, y) = (x, -y)$, each equivalence class has size $|E| = 6$ and $x_2 = \beta^2 x = -(x + \beta x)$ requires only **one** field multiplication for 3-way canonicalization.
- **Per-step AArch64 instruction count (`677` insns/step at $C = 2{,}000$)**: Montgomery batch inversion with $B = 16{,}384$ lanes amortizes inversion to 3 `fp_mul` per step; combined with 2 `fp_mul` + 1 `fp_sqr` for affine point addition, 1 `fp_mul` for $\beta x$, branchless `y` canonicalization, table indexing, DP check, and checkpointing overhead, total step cost is `677` scalar AArch64 instructions (`units_per_step = 1.3385`). Note: the exact step arithmetic and batch-inversion checks are executed directly by `experiment.py`.
- **Deterministic min-cycle-member doubling escape**: When a checkpoint match identifies a short cycle, the walk deterministically selects the minimum-coordinate cycle member and doubles it, preserving merged paths between colliding walks and tracking escape parity during replay-only scalar recovery.
- **Gate soundness**: `p_rayleigh_tail = exp(-8.0) = 0.000335`, `p_dp_overflow_markov = s_cap / 2^(88+50) = 0.001073`, and `p_exc = 2^-249.98`. Subtracting all three gives `lo_run_derived = 0.998591`, floored conservatively to `lo_run_used = 0.9985 >= 0.99`. Setting `k_gate = 7205037745364772289` gives `p_gate = 0.390586 < 0.45` with exact rational verification `p_gate * lo_run_used >= 0.39`.

## 4. Reproducibility & Provenance

Run:
```bash
python3 -B submissions/bls12-381-g1-ecdlp-plain/rho-glv6-cp-tau8-12553/experiment.py
```
This verifies: (1) real BLS12-381 GLV invariants and 1-mul $\beta^2 x = -(x + \beta x)$ identity, (2) $B = 16{,}384$ Montgomery batch inversion, (3) 100-trial toy 6-class deterministic-escape checkpoint DP Pollard-rho enforcing `t_cap = 203` (`TAU_CAP = 8.0`) with strict replay/DP parity (`100/100` recoveries), and (4) the exact itemized expected-work ledger matching `submission.json` (`e_total_log2 = 125.526130 <= 125.53`).

## 5. Limitations & Relation to Prior Work

- This submission strictly refines our `review`-accepted `8ab3b33d` (`125.5600`) by raising `TAU_CAP` from `6.0` to `8.0`, lifting `lo_run_used` from `0.9965` to `0.9985` and lowering `p_gate` from `0.391370` to `0.390586`.
- All numbers in this note and in `submission.json` are generated directly from `experiment.py`'s live output with zero stale predecessor constants.
- The bound is an analytic heuristic expected-work bound under `classical-group-work-v2` / `exploratory-single-review-v1`, not a practical break of BLS12-381.
- Headroom is `0.003870` bits below `125.53`; the core step cost (`677` insns) is unchanged from `8ab3b33d`.

## 6. Parameter Sensitivity: `TAU_CAP = 6.0` vs. `8.0`

| Setting | `TAU_CAP` | `p_rayleigh_tail` | `p_dp_overflow_markov` | `lo_run_used` | `p_gate` | `e_total_log2` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Prior (`8ab3b33d`) | `6.0` | `0.002479` | `0.000929` | `0.9965` | `0.391370` | `125.528347` |
| This run (`rho-glv6-cp-tau8-12553`) | `8.0` | `0.000335` | `0.001073` | **`0.9985`** | **`0.390586`** | **`125.526130`** |

Raising `TAU_CAP` from `6.0` to `8.0` reduces the Rayleigh tail by `7.4x` while raising the Markov DP-overflow bound by only `0.000144` (since `s_cap` grows by $\sqrt{8/6} \approx 1.155$), lifting `lo_run_used` by `+0.0020` and cutting `p_gate` to `0.390586`. Because `e_steps` saturates exponentially fast ($\operatorname{erf}(\sqrt{8}) = 0.999937$ vs. $\operatorname{erf}(\sqrt{6}) = 0.999464$), the net expected total work strictly drops from `125.528347` to **`125.526130`** (`<= 125.53`).
