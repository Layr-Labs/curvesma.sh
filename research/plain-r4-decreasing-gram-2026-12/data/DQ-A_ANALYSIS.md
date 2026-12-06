# Decreasing-descent (PLAN16-rule) Gram-ellipsoid cohorts: observed vs independent per-slot model yield

Law `[lb, nA, n, kA, kB] = [18, 24, 28, 3, 1]` at `q in [2^29, 2^30)` (`b0 = 29`): FB primes `<= 2^18` free, `<= 3` primes in `(2^18, 2^24]`, `<= 1` prime in `(2^24, 2^28]`; every child prime `< 2^28 < 2^29 <= q` (PLAN16 decreasing rule `nA < b0`, `n < b0`).

Production-shape ratios of the miniature (PLAN16 ranges computed from the shipped `_PLAN` table in brackets): `LX/b0 = 0.621` [0.268..1.000], `n/b0 = 0.966` [0.615..1.000], `nA/n = 0.857` [0.665..0.999], `nA/LX = 1.333` [1.167..2.117], `n/LX = 1.556` [1.099..2.637], `(kA, kB) = (3, 1)` (the most common PLAN16 pair, 29 of 76 bin-side entries); `S/b0 = log2(C_R)/29` per cohort below [0.370..1.235].
NOT reproduced: the absolute rarity.  The special-side smoothness ratio `u = (N_special/q)/LX` of the miniature is about 8 on the f side (dq_norms.py, enumerated slots) against [9.39..19.63] (median 11.33) in PLAN16, so a miniature cell is vastly more likely to be a relation than a production cell (PLAN16 draws its `mu` from 2^84..2^96 cells at per-cell probabilities 2^-72..2^-84).
## Cohort `dqA_c13_q2e29.json` (C_R = 2^13, seed 20261221, 1500 primes, 2037 slots, wall 3022.3 s)

`yield_lb` is the independent per-slot lower bound: the exact 95% lower confidence factor on the pooled observed/model ratio, times the slot's model mean (min / median / max over the side).

| side | slots | surv (coprime) | observed S | model M | S/M | 95% CL of S/M | P(X <= S) | nonempty obs / exp (P) | yield_lb min/med/max | max slot m |
|---|---:|---:|---:|---:|---:|---|---:|---|---|---:|
| f | 976 | 4522955 (4486331) | 39 | 38.1723 | 1.0217 | [0.7265, 1.3967] | 0.5951 | 37 / 37.37 (0.5197) | 0.019936/0.027336/0.183489 | 2 |
| g | 1061 | 4911373 (4871546) | 1 | 4.3004 | 0.2325 | [0.0059, 1.2956] | 0.0719 | 1 / 4.28 (0.0729) | 1.4e-05/2.1e-05/0.000525 | 1 |
| pooled | 2037 | 9434328 (9357877) | 40 | 42.4727 | 0.9418 | [0.6728, 1.2824] | 0.39 | 38 / 41.65 (0.3199) | 0.001582/0.004484/0.169928 | 2 |

Per-slot model yield deciles: f side [0.02744, 0.03001, 0.03161, 0.03313, 0.03558, 0.03757, 0.03938, 0.04145, 0.04415, 0.04718]; g side [0.00235, 0.00269, 0.00292, 0.00311, 0.00332, 0.00354, 0.0038, 0.00417, 0.00448, 0.00505].

## Cohort `dqB_c16_q2e29.json` (C_R = 2^16, seed 20261231, 300 primes, 426 slots, wall 3768.0 s)

`yield_lb` is the independent per-slot lower bound: the exact 95% lower confidence factor on the pooled observed/model ratio, times the slot's model mean (min / median / max over the side).

| side | slots | surv (coprime) | observed S | model M | S/M | 95% CL of S/M | P(X <= S) | nonempty obs / exp (P) | yield_lb min/med/max | max slot m |
|---|---:|---:|---:|---:|---:|---|---:|---|---|---:|
| f | 219 | 8122647 (8057286) | 10 | 10.4245 | 0.9593 | [0.46, 1.7641] | 0.5301 | 10 / 10.17 (0.5621) | 0.01558/0.021544/0.069983 | 1 |
| g | 207 | 7677422 (7615066) | 0 | 0.9156 | 0.0 | [0.0, 4.0289] | 0.4003 | 0 / 0.91 (0.4013) | 0.0/0.0/0.0 | 0 |
| pooled | 426 | 15800069 (15672352) | 10 | 11.3401 | 0.8818 | [0.4229, 1.6217] | 0.42 | 10 / 11.08 (0.4503) | 0.001139/0.015099/0.064333 | 1 |

Per-slot model yield deciles: f side [0.03387, 0.03644, 0.0382, 0.04061, 0.04311, 0.04628, 0.04843, 0.05091, 0.05388, 0.05633]; g side [0.00269, 0.00308, 0.00333, 0.00363, 0.00393, 0.00414, 0.0044, 0.00467, 0.00493, 0.00531].

## Pooled over cohorts

| C_R | side | slots | observed S | model M | S/M | 95% CL | P(X <= S) |
|---|---|---:|---:|---:|---:|---|---:|
| 2^13 | f | 976 | 39 | 38.1723 | 1.0217 | [0.7265, 1.3967] | 0.5951 |
| 2^13 | g | 1061 | 1 | 4.3004 | 0.2325 | [0.0059, 1.2956] | 0.0719 |
| 2^16 | f | 219 | 10 | 10.4245 | 0.9593 | [0.46, 1.7641] | 0.5301 |
| 2^16 | g | 207 | 0 | 0.9156 | 0.0 | [0.0, 4.0289] | 0.4003 |

All cohorts pooled: f side {"n_slots": 1195, "sum_m": 49, "sum_mu_model": 48.59681892655176, "obs_over_model": 1.0083, "ratio_ci95": [0.7459, 1.333], "p_obs_le_model": 0.5608, "nonempty_slots": 47, "expected_nonempty_slots": 47.5323, "p_nonempty_le": 0.5078, "z_nonempty": -0.079, "empty_yield_lb": 0.030993, "empty_yield_lb_over_model": 0.7621, "yield_lb_factor": 0.7459, "per_slot_yield_lb": [0.020469, 0.028835, 0.188396], "max_slot_m": 2, "n_surv_total": 12645602, "n_coprime_total": 12543617}; g side {"n_slots": 1268, "sum_m": 1, "sum_mu_model": 5.2160168180093205, "obs_over_model": 0.1917, "ratio_ci95": [0.0049, 1.0682], "p_obs_le_model": 0.0337, "nonempty_slots": 1, "expected_nonempty_slots": 5.1966, "p_nonempty_le": 0.0343, "z_nonempty": -1.848, "empty_yield_lb": 4e-05, "empty_yield_lb_over_model": 0.0098, "yield_lb_factor": 0.0049, "per_slot_yield_lb": [1.1e-05, 1.8e-05, 0.000433], "max_slot_m": 1, "n_surv_total": 12588795, "n_coprime_total": 12486612}.

Distribution-free pooled lower bound (empty-slot fraction, exact Clopper-Pearson one-sided 95%): 2463 slots, 2415 empty; `lambda_lb = -ln(q_up) = 0.01525` per slot against the model mean 0.021848 (ratio 0.698).  This bound does not assume the counts are Poisson; for a Poisson slot `P(empty) = e^-lambda`.

## FB-ideal structure of the 50 usable relations (factor-base conditioning)

A relation is F-sensitive on a side iff it hits at least one degree-1 FB ideal (norm `<= 2^18`) on that side. Observed: no FB ideal on the f side 0 (0.0%), on the g side 2 (4.0%), on neither side 0 (0.0%); mean FB ideals per relation f 4.44, g 2.46.

Under a uniform per-ideal missing rate m on both sides: exact survival E[(1-m)^(n_f+n_g)] vs the linear union bound E[max(0, 1 - m (n_f+n_g))] used by the ledger (`lin_keep`):

| m | exact survival | union-bound keep | ratio | immune share (survive any F) |
|---|---:|---:|---:|---:|
| 0.01 | 0.9333 | 0.9310 | 0.998 | 0.0% |
| 0.05 | 0.7074 | 0.6550 | 0.926 | 0.0% |
| 0.10 | 0.4994 | 0.3180 | 0.637 | 0.0% |
| 0.20 | 0.2473 | 0.0560 | 0.226 | 0.0% |

A-band primes per relation (both sides): mean 2.88, max 5 (law allows 3 per side); B-band primes used: mean 1.16.

