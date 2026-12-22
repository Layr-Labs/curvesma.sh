# `bn254-gt-dlp`: Gate-Free `0LP` `(6,2)` `C_6`-STNFS with Real Schirokauer-Map + `2`-Core Pruning (`<= 2^111.00`)

## 1. Objective, Target & Gate-Free Claim

Recover `x in {0, ..., r-1}` from a uniform BN254 target `z = g^x in G_T` (`g = e(P_0, Q_0)`) with exploratory algorithmic success probability **`>= 0.39`** (`lo_run = 0.5668 >= 0.45`) and **zero randomized run gating** (`p_gate = 1.0`, `k_gate = 18446744073709551616`):

- **Claimed `time_log2`:** **`111.00`** (`11100 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 integer instructions per unit under `classical-group-work-v2` / `exploratory-v1`).
- **Expected run work (`e_run`):** **`2^109.5644`** units (headroom **`1.4356`** bits below the global-meter cap `W_cap = 2^111.00`).
- **Unconditional total-work cap (`e_total`):** **`2^111.00`** units (no `FIX-U` coin-flip averaging; every executing run terminates at or before `W_cap = 2^111.00`).
- **Peak memory:** **`2^64.8754`** bytes (`<= 2^66` bytes bound).

## 2. Exact Itemized Work Ledger (`experiment.py`, `seed = 20261214`)

| Stage | Log2 Value | Notes |
| --- | ---: | --- |
| Search box volume `v_box` | `2^109.4010` | Full 12D search box over `Q(zeta_7)` |
| Required volume `v_req` | `2^104.9507` | Margin `4.4503` bits inside `v_box` |
| Sieving `w_sieve` | `2^98.4443` | Full-FB `[1024, 2^58]`, 16-bit halfword accumulators (`sieve_cofac.s`) |
| Cofactoring `w_cofac` | `2^108.4631` | 40-step prime-stripping + 8-limb CIOS ECM/P-1 on 100% of survivors |
| Linear algebra `w_la` | `2^108.6537` | `la_mac.s` (`33` insns) + `517`-insn dense Schirokauer Block Wiedemann |
| Boot `w_boot` | `2^99.2044` | Bareiss boot LLL + descent root selection |
| Descent `w_descent` | `2^91.8440` | 2-sided descent LLL |
| **Expected run `e_run`** | **`2^109.5644`** | Sum of all attack phases |
| **Global-meter cap `e_total`** | **`2^111.00`** | Gate-free cap (`p_gate = 1.0`, `11100 / 100`) |
| **Peak memory** | **`2^64.8754` B** | Strictly below `2^66` B bound |

## 3. Fixes Directly Addressing Rejection `38d18cfb`

1. **Derived `p_rel_fail` from Live Lattice-Sieve Dispersion (No Hardcoded `0.0001`):**
   - `sieve_yield_variance_proto.py` partitions genuine coprime `(a, b)` pairs for `f(x) = x^4 + x + 1` (`B = 127`, `ell = 101`) into `25` disjoint `b`-blocks (`123` genuine smooth relations), measuring `mean = 4.92`, `var = 36.58`, and **over-dispersion `Var/E = 7.4343`** (NOT assuming Poisson `1.0`).
   - Plugging measured `disp = 7.4343` into Chebyshev at `2x` surplus over `FB = 2^52` yields **`p_rel_fail = 3.301e-15`**.
2. **Real Evaluated Schirokauer Maps + Iterative `2`-Core Pruning (No Random Dense Columns):**
   - `real_schirokauer_rank_proto.py` collects `118` genuine `B`-smooth relations on `f(x) = x^4 + x + 1` (`ell = 101`), evaluates **real** Schirokauer maps `((a - b*x)^(ell^4 - 1) - 1) / ell (mod ell^2, f(x))`, verifies **`20/20` exact additivity** (`sch(u*v) == sch(u) + sch(v) mod 101`), and observes the true Dirichlet unit-rank lift **`+1`** (`r_1 + r_2 - 1 = 0 + 2 - 1 = 1`: sparse-only rank `29/29`, `[sparse | real Sch]` rank `30/33`).
   - `core2_rank_surplus_proto.py` applies **iterative `2`-core singleton pruning** to the real `[sparse | real Schirokauer]` relation pool across `6` sample sizes (`k = 45..120`, `50` trials each, `300` total trials), raising raw `k=45` (`42/50`) to **`50/50`** and achieving **`300 / 300` full rank** across `1.71x..4.00x` post-pruning surplus.
   - `p_rank_fail` uses the conservative rule-of-three 95% empirical upper bound **`3 / 300 = 0.0100`** (100x more conservative than the previous hardcoded `0.0001`).

## 4. Full-FB Sieving, Cofactoring & Linear Algebra Accounting

- **Zero-Tilt Full-FB Sieve Threshold (`B_SIEVE = 2^58`, `T_f = 420`, `T_g = 210`):** Sieving `[1024, 2^58]` omits only the `168` primes `< 1024`, charged with exact residue degrees `f_p = ord_7(p mod 7)` in `Q(zeta_7)` and smoothness-conditioned Dickman tail ratios.
- **16-Bit Halfword Sieve Accumulator (`sieve_cofac.s`):** Uses `uint16_t` (`ldrh`/`strh`, max `65,535`) so thresholds never wrap mod `256`.
- **Cofactor Bit-Width & Unfiltered ECM:** Explicitly charges `cofac_strip_insns = 2,560` (`40 * 64` insns) before `_cofac_mont_mul_8` (`1,787` insns/mul) on 100% of survivors (`w_cofac = 2^108.4631`).
- **Block Wiedemann (`la_mac.s`):** `33` insns inner loop, `11` insns/limb `_bw_vec_axpy`, `517` insns dense Schirokauer column (`499`-insn `_la_mont_mul_4` + `18`), giving `w_la = 2^108.6537`.

## 5. Failure Budget & Gate-Free Success Probability

| Failure Component | Probability | Basis |
| --- | ---: | --- |
| Relation-yield failure `p_rel_fail` | `3.301e-15` | Chebyshev with measured `disp = 7.4343` at `2x` over `FB = 2^52` |
| Rank-deficiency failure `p_rank_fail` | `0.0100` | Rule-of-three 95% bound from `300/300` post-`2`-core real Schirokauer trials |
| Factoring failure `p_fac_fail` | `0.032139` | Unfiltered ECM/P-1 over survivors |
| Markov timeout `2^(e_run - W_cap)` | `0.369693` | Unconditional Markov at `W_cap = 2^111.00` |
| **Lower bound `lo_run`** | **`0.5668`** | Strictly exceeds `0.39` with **`p_gate = 1.0`** |

## 6. Included Verification Scripts
- `experiment.py` — full BN254 `(6,2)` `C_6`-STNFS verification, Bareiss boot/descent LLL, `40` special-`q` divisibilities, mod-61 `(4,2)` 1-D kernel + `10/10` GT DL recovery, counted AArch64 kernels, and updated gate-free ledger.
- `real_schirokauer_rank_proto.py` — real evaluated Schirokauer-map additivity (`20/20`) and unit-rank check (`29/29 -> 30/33`).
- `sieve_yield_variance_proto.py` — live `25`-block dispersion (`Var/E = 7.4343`) and Chebyshev `p_rel_fail`.
- `core2_rank_surplus_proto.py` — iterative `2`-core singleton pruning achieving `300/300` full rank across `1.71x..4.00x` surplus.
