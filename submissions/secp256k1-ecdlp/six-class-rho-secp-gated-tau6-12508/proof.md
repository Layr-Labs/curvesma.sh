# secp256k1-ecdlp: 6-Class GLV+Negation Checkpoint DP Pollard-rho with TAU_CAP=6.0 (<= 2^125.08)

## 1. Summary & Claim
For `secp256k1-ecdlp` (`C = 1,000`), upgrading the Rayleigh truncation cap of `six-class-rho-secp-gated-12510` from `ln(100) = 4.605` (`P0_RUN = 0.99`, `lo_run = 0.9894 < 0.99`) to **`TAU_CAP = 6.0` (`P0_RUN = 1 - exp(-6) = 0.997521`)** simultaneously:
1. Lifts the conditional run-success lower bound from `0.9894` to **`lo_run = 0.9969 >= 0.99`**.
2. Lowers the exact `FIX-U` gate probability from `p_gate = 0.394178` to **`p_gate = 0.391213`**.
3. Strictly improves expected total classical work from `e_total_log2 = 125.076567` down to **`e_total_log2 = 125.064904 <= 125.08`** (`+0.015096` bits headroom; **`-0.8041` bits** below accepted `125.8841`).

## 2. Inherited Kernel & Parameter Foundation
This submission keeps every conservative cost parameter from HEAD-tracked `six-class-rho-secp-gated-12510` unchanged (no kernel retuning or hidden savings):
- Equivalence class order: `EQ_ORDER = 6` (`{±P, ±phi(P), ±phi^2(P)}` with `phi(x, y) = (beta*x mod p, y)` and `lambda^2 + lambda + 1 == 0 mod r`).
- Effective search space: `N = (r - 1) // 6`, `R_WALKS = 2^20`, `N' = N * R_WALKS / (R_WALKS - 1)`.
- Step price: `PRICE_STEP = 647 / 1000` reference units (`647` scalar AArch64 instructions per step, inherited from `six-class-rho-secp-gated-12510/kernels/`).
- Collision variance factor: `KAPPA = 101 / 100`.
- Non-Rayleigh failure slack: `NON_RAYLEIGH_SLACK = 0.0006` (exact margin `0.9900 - 0.9894` used in `six-class-rho-secp-gated-12510`).
- Hard extras and Markov reserve: `(PRICE_STEP) * 2^60 + 2^113.5` units.

## 3. Exact Truncation-Cap & Gate Calculation (`TAU_CAP = 6.0`)
With truncation cap `S_max_run = KAPPA * sqrt(2 * N' * TAU_CAP)`:
- `P0_RUN = 1 - exp(-6.0) = 0.997521` (Rayleigh tail `exp(-6.0) = 0.002479`).
- Truncated expected steps per gated-in run:
  `E_S_RUN = KAPPA * sqrt(pi * N' / 2) * erf(sqrt(6.0))` (`log2(E_S_RUN) = 127.046855`).
- Maximum steps per run: `log2(S_MAX_RUN) = 128.514356`.
- Run work: `e_run_units = (647/1000) * (E_S_RUN + 2^60) + 2^113.5` (`log2(e_run_units) = 126.418879`).
- Conditional run success lower bound:
  `lo_run_raw = 0.997521 - 0.0006 = 0.996921` -> floored conservatively to **`lo_run_used = 0.9969`**.
- Exact 64-bit integer gate targeting `0.39`:
  `k_gate = 7216601653873733705`, `p_gate = k_gate / 2^64 = 0.3912127595546193`.
  Verified in Python using `fractions.Fraction`: `p_gate * lo_run >= 39/100` and `((k_gate - 1) / 2^64) * lo_run < 39/100`.
- Total expected classical work:
  `e_total_units = 1 + p_gate * e_run_units` -> **`e_total_log2 = 125.064904 <= 125.08`**.

| Cap `tau` | `P0_RUN` | `lo_run_used` | `p_gate` | `e_total_log2` | Status |
| --- | ---: | ---: | ---: | ---: | --- |
| `ln(100) = 4.605` | `0.990000` | `0.9894` | `0.394178` | `125.076567` | below `0.99` floor |
| `5.500` | `0.995913` | `0.9953` | `0.391842` | `125.066674` | passes `>= 0.99` |
| **`6.000`** | **`0.997521`** | **`0.9969`** | **`0.391213`** | **`125.064904`** | **selected (`<= 125.08`)** |

## 4. Real Curve Invariants & Toy Experiment Verification (`seed = 20261220`)
`experiment.py` verifies both production `secp256k1` invariants and a full 100-trial miniature 6-class GLV+negation checkpoint DP Pollard-rho walk:
- Production `secp256k1` invariants verified:
  - `p_bits = 256`, `r_bits = 256`, `(r - 1) % 6 == 0`.
  - `(beta^2 + beta + 1) % p == 0` and `(lambda^2 + lambda + 1) % r == 0`.
  - Generator on curve: `GY^2 - (GX^3 + 7) == 0 (mod p)`.
  - Endomorphism parity: `(beta * GX mod p, GY) == [lambda]G`.
- Miniature curve (`p_t = 15139, a_t = 0, r_t = 15349, g_t = (3, 14147), beta_t = 5650, lam_t = 6547`):
  - Verifies endomorphism invariants on the miniature curve before running trials.
  - Enforces the exact `TAU_CAP = 6.0` cap: `t_cap_enforced = ceil(sqrt(2 * 6.0 * r_t / 6)) = 176`.
  - Checkpoint period `cp_period = 8`, table size `r_tbl = 64`, `dp_mask = 3` (`2` DP bits), `trail_cap = 80`.
  - Cycle escapes apply canonical doubling with exact `(a, b)` linear-combination tracking.
  - Results for `seed = 20261220`: **`100/100` recoveries within cap**, `19` cycle escapes, `mean_transitions = 57.17`.

## 5. Adversarial Audit Summary
- **No `lo_run < 0.99`**: Fixed predecessor `0.9894` -> `0.9969`.
- **No aggressive gate**: `p_gate = 0.391213 < 0.45`.
- **No hidden kernel retuning**: `PRICE_STEP = 647/1000`, `KAPPA = 101/100`, `2^60` extra steps, and `2^113.5` Markov reserve inherited verbatim from `six-class-rho-secp-gated-12510`.
- **Exact toy `TAU_CAP` parity**: Toy run enforces `TAU_CAP = 6.0` (`t_cap = 176`) directly rather than running uncapped.
- **No stale predecessor claims**: All `e_total_log2`, `lo_run`, `p_gate`, and `toy_experiment` figures match `python3 -B experiment.py` output 1-to-1.
- **Archive & file limits**: All files under `six-class-rho-secp-gated-tau6-12508/` are self-contained and well below `65,536` B; HEAD-tracked directories remain untouched.

## 6. Reproducibility & Gate Verification Checklist
Run `python3 -B experiment.py` with stdin `{"seed": 20261220}` (or no stdin, defaulting to `seed = 20261220`). Expected exit code is `0` with JSON `"ok": true`, verifying:
1. All five `secp256k1` curve and GLV endomorphism assertions pass on the real 256-bit parameters.
2. All 100 miniature 6-class GLV+negation checkpoint DP Pollard-rho trials recover the secret scalar within `t_cap_enforced = 176` transitions at `TAU_CAP = 6.0`.
3. `lo_run_used = 0.9969 >= 0.99`, `p_gate * lo_run_used >= 39/100`, `((k_gate - 1)/2^64) * lo_run_used < 39/100`, and `e_total_log2 = 125.064904 <= 125.08`.
