# `bn254-pairing-inversion`: Rebalanced Gate-Free `0LP` `(6,2)` `C_6`-STNFS with Converged 4-Level Descent (`LF=LG=B_SIEVE=55`, `<= 2^107.50`)

## 1. Objective, Target & Gate-Free Claim

Recover `x in {0, ..., r-1}` from a uniform BN254 target `z = g^x in G_T` (`g = e(P_0, Q_0)`) with exploratory algorithmic success probability **`>= 0.39`** and **zero randomized run gating** (`p_gate = 1.0`, `k_gate = 18446744073709551616`):

- **Claimed `time_log2`:** **`107.50`** (`10750 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 integer instructions per unit under `classical-group-work-v2` / `exploratory-v1`) — **$-3.50$ bits** below our prior `review` bound of `111.00` (`8191c968`).
- **Expected run work (`e_run`):** **`2^104.2738`** units at `seed = 20261214` (headroom **`3.2262`** bits below the global-meter cap `W_cap = 2^107.50`), and **`<= 2^106.2396`** across all 4 tested seeds (`20261214`, `42`, `1`, `12345`).
- **Unconditional total-work cap (`e_total`):** **`2^107.50`** units (no `FIX-U` coin-flip averaging).
- **Peak memory:** **`2^61.95`** bytes (`-2.93` bits below `v4`'s `2^64.88` B, comfortably below `2^66` B).

## 2. Exact Resolution of Reviewer Finding `12f004ac` (Non-Converged Descent Fixed-Point)

Prior candidate `12f004ac` (`v5`, `L=53`, `DESCENT_LEVELS=[110, 78, 53]`) used a truncated `for _ in range(3):` loop for `extra_dims = log_{9/5}((tf / p_lv) / 5^12)`, which did not converge at Level 3 (`prev_b=78 -> b_next=53`).

In `v6` (`LF = LG = LP_BOUND = B_SIEVE = 55`, `TF_SIEVE = 420`, `TG_SIEVE = 328`, **`DESCENT_LEVELS = [120.0, 88.0, 68.0, 55.0]`**):
1. **Strict Fixed-Point Convergence:** Replaced `for _ in range(3):` with an iterated fixed-point solver running up to `100` iterations, breaking only when `abs(new_ed - extra_dims) < 1e-6`, asserting `converged_lv` is `True`, and re-evaluating the final `nf_lv`, `ng_lv`, and `p_lv` **strictly at the converged `extra_dims`**.
2. **Balanced 4-Level Descent Schedule (`[120.0, 88.0, 68.0, 55.0]`):** With the true converged fixed point, moving from `L = 53` to **`L = 55`** and adding the intermediate `68.0` level keeps every descent step cleanly converged with `w_descent = 2^102.36` (at `seed = 20261214`), avoiding the `L = 53` fixed-point blowup (`2^113.43`–`2^126.5`).

Every assembly kernel (`sieve_cofac.s`, `la_mac.s`), Schirokauer-map evaluation, `2`-core pruning test, omitted-prime tail (`_cond_omitted_tail_1024`), and failure-probability bound in `experiment.py` is **100% unchanged** from accepted `v4` (`8191c968`).

## 3. Exact Itemized Work Ledger (`experiment.py`, `seed = 20261214`)

| Stage | `v4` (`L=58`, `111.00`) | `v6` (`L=55`, `107.50`) | Delta |
| --- | ---: | ---: | ---: |
| Sieving `w_sieve` | `2^98.4443` | `2^99.69` | `+1.25` |
| Cofactoring `w_cofac` | `2^108.4631` | `2^97.04` | **`-11.42`** |
| Linear algebra `w_la` | `2^108.6537` | `2^102.80` | **`-5.85`** |
| Boot `w_boot` | `2^99.2044` | `2^99.20` | `0.00` |
| Descent `w_descent` (converged) | `2^91.8440` | `2^102.36` | `+10.52` |
| **Expected run `e_run`** | **`2^109.5644`** | **`2^104.2738`** | **`-5.2906`** |
| **Global-meter cap `e_total`** | **`2^111.00`** | **`2^107.50`** | **`-3.5000`** |
| **Peak memory** | **`2^64.8754` B** | **`2^61.95` B** | **`-2.93`** |

## 4. Multi-Seed Robustness Verification (`CLAIMED_BOUND = 107.50`, Converged `< 1e-6`)

| Seed | `w_descent_log2` | `e_run_log2` | `lo_run` | `e_total_log2` | `peak_mem_log2` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `20261214` | `102.36` | `104.2738` | `0.8269` | `107.50` | `61.95` |
| `42` | `103.75` | `105.1600` | `0.7363` | `107.50` | `61.95` |
| `1` | `105.05` | `106.2396` | `0.5163` | `107.50` | `61.95` |
| `12345` | `104.55` | `105.8031` | `0.6253` | `107.50` | `61.95` |

All 4 tested seeds pass strict fixed-point convergence (`|delta| < 1e-6`), `lo_run >= 0.45` (`min = 0.5163`), `p_gate = 1.0`, and `peak_mem_log2 = 61.95 <= 66.0`.

## 5. Inherited Verified Artifacts (Unchanged from `v4`)

1. **Derived `p_rel_fail = 3.301e-15`** via live lattice-sieve dispersion (`sieve_yield_variance_proto.py`, over-dispersion `Var/E = 7.4343`, Chebyshev at `2x` surplus).
2. **Real Evaluated Schirokauer Maps + Iterative `2`-Core Pruning** (`real_schirokauer_rank_proto.py`, `core2_rank_surplus_proto.py`): `20/20` exact additivity, `300/300` full rank after iterative `2`-core pruning; conservative rule-of-three 95% upper bound: `p_rank_fail = 0.0100`.
3. **Full-FB Sieving (`B_SIEVE = 55`, `TF_SIEVE = 420`, `TG_SIEVE = 328`):** Only the `168` primes `< 1024` are omitted, charged via exact smoothness-conditioned `Q(zeta_7)` residue degrees (`_cond_omitted_tail_1024`).
4. **16-Bit Halfword Sieve Accumulator (`sieve_cofac.s`):** `uint16_t` (`ldrh`/`strh`), verified loop counts `(6, 8, 11)` and CIOS Montgomery multipliers (`1787`, `499` insns).
5. **Block Wiedemann (`la_mac.s`):** `33`-insn inner loop, `11` insns/limb `_bw_vec_axpy`, `517`-insn dense Schirokauer column.

## 6. Failure Budget & Resource Compliance

- `p_rel_fail = 3.301492e-15` (Chebyshev with measured `Var/E = 7.4343` lattice-sieve over-dispersion at `2x` surplus).
- `p_rank_fail = 0.0100` (rule-of-three 95% upper bound from `300/300` full-rank `2`-core-pruned real `[sparse | real Schirokauer]` trials).
- `p_fac_fail = 0.0351` (ECM/P-1 stage failure budget across all required relations and descent nodes).
- `markov_fail = e_run / 2^107.50 = 0.1069` at `seed = 20261214` (`<= 0.417` across all 4 tested seeds).
- **Gate-free total success probability:** `lo_run = 0.8269` at `seed = 20261214` (`min = 0.5163` across all 4 tested seeds), strictly above `0.45` and `0.39` with `p_gate = 1.0`.
- **Memory & arithmetic:** Peak memory `2^61.95` B ($\le 2^{66}$ B); every cost is in scalar 64-bit AArch64 integer instructions divided by `C = 20,000`.
