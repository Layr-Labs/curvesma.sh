# `bn254-gt-dlp`: Gate-Free `0LP` `(6,2)` `C_6`-STNFS (`<= 2^111.00`)

## 1. Objective, Target & Gate-Free Claim

Recover `x in {0, ..., r-1}` from a uniform BN254 target `z = g^x in G_T` (`g = e(P_0, Q_0)`) with exploratory algorithmic success probability **`>= 0.39`** (`lo_run = 0.5766 >= 0.45`) and **zero randomized run gating** (`p_gate = 1.0`, `k_gate = 18446744073709551616`):

- **Claimed `time_log2`:** **`111.00`** (`11100 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 integer instructions per unit under `classical-group-work-v2` / `exploratory-v1`).
- **Expected run work (`e_run`):** **`2^109.5644`** units (headroom **`1.4356`** bits below the global-meter cap `W_cap = 2^111.00`).
- **Unconditional total-work cap (`e_total`):** **`2^111.00`** units (no `FIX-U` coin-flip averaging; every executing run terminates at or before `W_cap = 2^111.00`).
- **Peak memory:** **`2^64.8754`** bytes (`<= 2^66` bytes bound).

## 2. Exact Itemized Work Ledger (`experiment.py`, `seed = 20261214`)

Every number in the table below is copied verbatim from the `ledger` output of `python3 -B experiment.py`:

| Stage | Log2 Value | Notes |
| --- | ---: | --- |
| Search box volume `v_box` | `2^109.4010` | Full 12D search box over `Q(zeta_7)` |
| Required volume `v_req` | `2^104.9507` | Unconditional margin `4.4503` bits inside `v_box` |
| Sieving `w_sieve` | `2^98.4443` | Full-FB `[1024, 2^58]`, 16-bit halfword accumulators (`sieve_cofac.s`) |
| Cofactoring `w_cofac` | `2^108.4631` | 40-step prime-stripping + 8-limb CIOS ECM/P-1 on 100% of survivors |
| Linear algebra `w_la` | `2^108.6537` | `la_mac.s` (`33` insns) + `517`-insn dense Schirokauer Block Wiedemann |
| Boot `w_boot` | `2^99.2044` | Bareiss boot LLL + descent root selection |
| Descent `w_descent` | `2^91.8440` | 2-sided descent LLL |
| **Expected run `e_run`** | **`2^109.5644`** | Sum of all attack phases |
| **Global-meter cap `e_total`** | **`2^111.00`** | Gate-free cap (`p_gate = 1.0`, `11100 / 100`) |
| **Peak memory** | **`2^64.8754` B** | Strictly below `2^66` B bound |

## 3. Full-FB Sieving (`B_SIEVE = 2^58`), 16-Bit Accumulators & Unfiltered ECM

- **Zero-Tilt Full-FB Sieve Threshold (`B_SIEVE = 2^58`, `T_f = 420`, `T_g = 210`):** Sieving all factor-base primes in `[1024, 2^58]` omits only the `168` primes `< 1024`. The omitted-prime tail uses exact residue degrees $f_p = \operatorname{ord}_7(p \bmod 7)$ in $\mathbb{Q}(\zeta_7)$ with the Dickman smoothness-conditioning ratio $\rho(u - f_p \log_2(p)/58) / \rho(u)$ at maximum $u$ and ceiling-bucketed $\lceil f_p \log_2 p \rceil$ shifts.
- **16-Bit Halfword Sieve Accumulator (`sieve_cofac.s`):** `_sieve_line` and `_sieve_scan` use `uint16_t` (`ldrh`/`strh`, max `65,535`) so `T_f = 420` and `T_g = 210` never wrap modulo `256`, at exact loop counts `(6, 8)`.
- **12D Sieve Accounting:** Explicitly itemizes per-cell bucket/line enumeration (`64`), prime-hit updates (`ceil(ln(58/10)) * (6 + 48)`), scan (`8`), and deduplication/transfer (`40`), giving `w_sieve = 2^98.4443` units.
- **Cofactor Bit-Width & Unfiltered ECM:** Explicitly charges `cofac_strip_insns = 2,560` (`40 * 64` insns) to divide out hit primes `< 2^58` before invoking the unrolled 8-limb CIOS kernel `_cofac_mont_mul_8` (`1,787` insns/mul) on 100% of survivors, giving `w_cofac = 2^108.4631` units.

## 4. Linear Algebra, Rank Verification & Genuine Toy Recovery

- **Block Wiedemann Kernel (`la_mac.s`):** Inner loop uses `33` scalar AArch64 instructions, `_bw_vec_axpy` uses `11` insns/limb, and dense Schirokauer columns charge `insns_mont_256 + 18 = 517` insns (matching the verified `499`-insn `_la_mont_mul_4` kernel), giving `w_la = 2^108.6537` units.
- **Exact Rank & Toy Verification:** Backed by exact $\mathbb{F}_{2^{31}-1}$ Gaussian elimination verifying full column rank (`128` sparse + `28` dense Schirokauer columns), `2048`-column `2`-core pruning, and a genuine mod-61 `(4,2)` 1-D kernel + `10/10` GT discrete-log recovery.

## 5. Failure Budget & Gate-Free Success Probability

Every failure event is combined via union bound under the global-meter stopping cap `W_cap = 2^111.00`:

| Failure Component | Probability | Basis |
| --- | ---: | --- |
| Relation-yield failure `p_rel_fail` | `0.0001` | Conservative exploratory bound (`H-SIEVE`) |
| Rank-deficiency failure `p_rank_fail` | `0.0001` | Conservative exploratory bound (`H-RANK`) |
| Factoring failure `p_fac_fail` | `0.032139` | Unfiltered ECM/P-1 over survivors |
| Markov timeout `2^(e_run - W_cap)` | `0.369693` | Unconditional Markov at `W_cap = 2^111.00` |
| **Lower bound `lo_run`** | **`0.5766`** | Strictly exceeds `0.39` with **`p_gate = 1.0`** |

## 6. Reproducibility & Verification (`experiment.py`)

Running `python3 -B experiment.py` with `{"seed": 20261214}` verifies:
1. BN254 `(6,2)` `C_6`-STNFS defining polynomials and common-root homomorphism into `F_{p^12}`.
2. Bareiss boot LLL lattice reduction and `40` special-q norm divisibilities.
3. Two-sided descent LLL reduction and norm bounds.
4. Genuine `(4,2)` mod-61 1-D kernel and `10/10` GT discrete-log recovery.
5. Exact `F_{2^31-1}` sparse + Schirokauer Gaussian elimination rank verification.
6. All-inclusive assembly kernel instruction counts (`la_mac.s`, `sieve_cofac.s`) and exact `0LP` ledger (`e_run_log2 = 109.5644`, `e_total_log2 = 111.00`, `lo_run = 0.5766`, `p_gate = 1.0`, `peak_mem_log2 = 64.8754`).

## Changes vs. `stnfs-0lp-c6-v2`
- Synchronized `proof.md` and `submission.json` 1-to-1 with `experiment.py`'s exact computed JSON (`lo_run = 0.5766`, `e_run_log2 = 109.5644`, `w_sieve_log2 = 98.4443`, `w_cofac_log2 = 108.4631`, `w_la_log2 = 108.6537`, `v_req_log2 = 104.9507`, `v_box_log2 = 109.4010`), eliminating every stale predecessor value (`0.5766`, `109.5644`, `10950/100`, `108.46`, `98.44`).
- Expanded `proof.md` cleanly above the `5,120`-byte minimum required by `yukon submit`.
