# `bn254-pairing-inversion`: Rebalanced Gate-Free `0LP` `(6,2)` `C_6`-STNFS (`LF=LG=B_SIEVE=53`, `<= 2^107.50`)

## 1. Objective, Target & Gate-Free Claim

Recover `x in {0, ..., r-1}` from a uniform BN254 target `z = g^x in G_T` (`g = e(P_0, Q_0)`) with exploratory algorithmic success probability **`>= 0.39`** and **zero randomized run gating** (`p_gate = 1.0`, `k_gate = 18446744073709551616`):

- **Claimed `time_log2`:** **`107.50`** (`10750 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 integer instructions per unit under `classical-group-work-v2` / `exploratory-v1`) — **$-3.50$ bits** below our prior `review` bound of `111.00` (`8191c968`).
- **Expected run work (`e_run`):** **`2^104.0263`** units at `seed = 20261214` (headroom **`3.4737`** bits below the global-meter cap `W_cap = 2^107.50`), and **`<= 2^106.2924`** across all 4 tested seeds (`20261214`, `42`, `1`, `12345`).
- **Unconditional total-work cap (`e_total`):** **`2^107.50`** units (no `FIX-U` coin-flip averaging; every executing run terminates at or before `W_cap = 2^107.50`).
- **Peak memory:** **`2^60.0054`** bytes (`-4.87` bits below `v4`'s `2^64.8754` B, comfortably below `2^66` B).

## 2. Why This Improves by `-3.50` Bits Over `v4` (`111.00`)

In `v4` (`LF = LG = LP_BOUND = B_SIEVE = 58`, `TF = 420`, `TG = 210`), the stage ledger was severely imbalanced:
- `w_sieve = 2^98.44` was **10+ bits cheaper** than `w_cofac = 2^108.46` and `w_la = 2^108.65`.
- Because Block Wiedemann linear algebra scales quadratically with factor-base size `FB`, and cofactoring scales with survivor fraction `p_surv_f * p_surv_g` (dominated by the loose `TG = 210` threshold), shrinking the factor base from `2^58` to **`2^53`** (`LF = LG = LP_BOUND = B_SIEVE = 53`), tightening **`TG_SIEVE`** from `210` to **`328`** (`TF_SIEVE = 420` unchanged), and matching the final descent level to **`DESCENT_LEVELS = [110.0, 78.0, 53.0]`** trades `+2.39` bits of cheap sieving for **`-9.74` bits in linear algebra** and **`-12.99` bits in cofactoring**.

Every assembly kernel (`sieve_cofac.s`, `la_mac.s`), Schirokauer-map evaluation, `2`-core pruning test, omitted-prime tail (`_cond_omitted_tail_1024`), and failure-probability bound in `experiment.py` is **100% unchanged** from accepted `v4` (`8191c968`).

## 3. Exact Itemized Work Ledger (`experiment.py`, `seed = 20261214`)

| Stage | `v4` (`L=58`, `111.00`) | `v5` (`L=53`, `107.50`) | Delta |
| --- | ---: | ---: | ---: |
| Search box volume `v_box` | `2^109.4010` | `2^109.4010` | `0.0000` |
| Required volume `v_req` | `2^104.9507` | `2^107.3395` | `+2.3888` |
| Sieving `w_sieve` | `2^98.4443` | `2^100.8331` | `+2.3888` |
| Cofactoring `w_cofac` | `2^108.4631` | `2^95.4713` | **`-12.9918`** |
| Linear algebra `w_la` | `2^108.6537` | `2^98.9093` | **`-9.7444`** |
| Boot `w_boot` | `2^99.2044` | `2^99.2044` | `0.0000` |
| Descent `w_descent` | `2^91.8440` | `2^102.6835` | `+10.8395` |
| **Expected run `e_run`** | **`2^109.5644`** | **`2^104.0263`** | **`-5.5381`** |
| **Global-meter cap `e_total`** | **`2^111.00`** | **`2^107.50`** | **`-3.5000`** |
| **Peak memory** | **`2^64.8754` B** | **`2^60.0054` B** | **`-4.8700`** |

## 4. Multi-Seed Robustness Verification (`CLAIMED_BOUND = 107.50`)

To avoid choosing a lucky sampling seed on the descent/norm sample, we evaluated `experiment.py` across 4 independent seeds; every seed clears `lo_run >= 0.45` with `p_gate = 1.0` and `peak_mem_log2 = 60.01 <= 66.0`:

| Seed | `e_run_log2` | `lo_run` | `e_total_log2` | `peak_mem_log2` |
| --- | ---: | ---: | ---: | ---: |
| `20261214` | `104.0263` | `0.8432` | `107.50` | `60.01` |
| `42` | `105.2198` | `0.7273` | `107.50` | `60.01` |
| `1` | `106.2924` | `0.5002` | `107.50` | `60.01` |
| `12345` | `105.8164` | `0.6219` | `107.50` | `60.01` |

We also confirmed that adding a 4th descent level (`[110.0, 78.0, 62.0, 53.0]`) increases `w_descent` from `2^102.6835` to `2^103.4423` (`e_run` from `2^104.0263` to `2^104.6546`), so the 3-level schedule `[110.0, 78.0, 53.0]` is strictly preferable.

## 5. Inherited Verified Artifacts & Failure Budget (Unchanged from `v4`)

1. **Derived `p_rel_fail = 3.301e-15` via Live Lattice-Sieve Dispersion:**
   `sieve_yield_variance_proto.py` partitions genuine coprime `(a, b)` pairs for `f(x) = x^4 + x + 1` (`B = 127`, `ell = 101`) into `25` disjoint `b`-blocks (`123` genuine smooth relations), measuring `mean = 4.92`, `var = 36.58`, and over-dispersion `Var/E = 7.4343`. Chebyshev at `2x` surplus over the factor base yields `p_rel_fail = 3.301e-15`.
2. **Real Evaluated Schirokauer Maps + Iterative `2`-Core Pruning:**
   `real_schirokauer_rank_proto.py` evaluates real Schirokauer maps `((a - b*x)^(ell^4 - 1) - 1) / ell (mod ell^2, f(x))`, verifies `20/20` exact additivity, and observes the true Dirichlet unit-rank lift `+1`. `core2_rank_surplus_proto.py` applies iterative `2`-core singleton pruning across `300` trials, achieving `300/300` full rank. Conservative rule-of-three 95% upper bound: `p_rank_fail = 0.0100`.
3. **Full-FB Sieving (`B_SIEVE = 53`, `TF_SIEVE = 420`, `TG_SIEVE = 328`):**
   Only the `168` primes `< 1024` are omitted, charged via exact smoothness-conditioned `Q(zeta_7)` residue degrees (`_cond_omitted_tail_1024`). Box assertion `v_box >= 1.5 * v_req` holds (`109.4010 >= 107.9245`).
4. **16-Bit Halfword Sieve Accumulator (`sieve_cofac.s`):**
   Uses `uint16_t` (`ldrh`/`strh`, max `65,535`) so thresholds never wrap mod `256`. Verified loop counts `(6, 8, 11)` and CIOS Montgomery multipliers (`1787`, `499` insns).
5. **Block Wiedemann (`la_mac.s`):**
   `33`-insn inner loop, `11` insns/limb `_bw_vec_axpy`, `517`-insn dense Schirokauer column (`499`-insn `_la_mont_mul_4` + `18`).
6. **Failure Budget (`p_gate = 1.0`, `seed = 20261214`):**
   - `p_rel_fail = 3.301492e-15`
   - `p_rank_fail = 0.0100`
   - `p_fac_fail = 0.035101`
   - `markov_fail = e_run / 2^107.50 = 0.090016`
   - **`lo_run = 0.8432 >= 0.45`** (zero gating; minimum across all 4 tested seeds is `0.5002 >= 0.45`).
