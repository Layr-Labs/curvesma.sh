# `bn254-pairing-inversion`: Self-Contained Distributed-RAM Symmetric `(LF=56, LG=56)` `C_6`-Quotiented `0LP` `(6,2)` STNFS (`<= 2^106.50`)

## 1. Problem Statement & Cost Model
Given a uniform target $z = g^x \in \mathbb{G}_T \subset \mathbb{F}_{p^{12}}^*$ on BN254, recover a valid subgroup pair $(P \in \mathbb{G}_1, Q \in \mathbb{G}_2)$ with $e(P, Q) = z$ (using $(P_0, [x]Q_0)$ after computing $x$, adding `+100` work units for final output conversion).

BN254 parameters (`classical-group-work-v2` / `exploratory-v1`):
- $u = \texttt{0x44E992B44A6909F1}$
- $p = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (254 bits)
- $r = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (254 bits)
- Normalization unit: $C = 20,000$ scalar 64-bit AArch64 integer instructions per reference group operation.
- Success probability requirement: $\ge 0.39$ over uniform full-production challenges and fresh algorithm coins.
- Memory policy: The track rules impose **no** $2^{66}$-byte total memory ceiling; memory is explicitly stated and justified below. We remove our previous self-imposed $2^{66}$-byte assertion and model a distributed-RAM worker layout (`< 2^{64}` bytes per node, total peak memory `2^62.92` bytes).

## 2. Polynomial Selection & Number-Field Diagram
We use the cyclic degree-6 tower $K = \mathbb{Q}[t]/(h(t))$ where $h(t) = \Phi_7(t) = t^6 + t^5 + t^4 + t^3 + t^2 + t + 1$ (`ZETA7`, verified irreducible modulo BN254 $p$ in `experiment.py`).
- **Note on `MONIC_M1`:** We also verified that `MONIC_M1` $h(t) = t^6 - 2t^5 + t^4 + 2t^3 - 4t + 3$ (`disc = -184832`) is irreducible modulo BN254 $p$, with $L_1$ norm `13` vs `7` for `ZETA7`. Under our shifted `(4, 1)` polynomial selector in `experiment.py`, `ZETA7`'s smaller $L_1$ norm yields lower shifted norms and is retained here.
- Over $K$, we select $(f, g)$ with a common root modulo $p$ and degrees $(\deg f, \deg g) = (4, 1)$ using double special-$q$ lattice reduction on the $g$-side ($q_1 \in [2^{32}, 2^{42}]$, $q_2 \in [2^{26}, 2^{36}]$).
- Factor-base bounds are **symmetric** (`LF = LG = LP_BOUND = 56`), guaranteeing 100% factor-base closure at the final descent level (`b_next = 56`) with zero unresolved large primes.

## 3. Sieve, Cofactoring & `C_6`-Quotiented Linear Algebra
1. **12D lattice sieving (`0LP`):** Collects relations over degree-$<6$ integer coefficient pairs $(a, b) \in \mathbb{Z}[t]^2$ with `A_SIEVE = 576`. Per-cell cost explicitly charges bucket/line enumeration (`64`), prime-hit updates (`ceil(ln(B_SIEVE/10)) * (sieve_hit_insns + 48)`), scan, dedup/transfer (`40`), and factor-base initialization (`16 * FB / v_q_box` with `A_COEFF = 15`).
2. **8-limb / 4-limb CIOS Montgomery kernels (`sieve_cofac.s`):** Measured directly by the embedded AArch64 interpreter in `experiment.py` at **`1,787`** instructions/mul (512-bit) and **`499`** instructions/mul (256-bit).
3. **`C_6`-quotiented Block Wiedemann (`la_mac.s`):** Exploits the cyclic $C_6$ Galois action on the relation matrix so Krylov matrix-vector evaluation, sequence synthesis, and verification act on orbit representatives of reduced dimension `n_mat_c6 = n_mat / 6.0`. Each row inner loop is verified directly from `la_mac.s` (`33` instructions/nonzero) plus explicit operand load/store/control (`+18`), Schirokauer map evaluation (`S_SCHIROKAUER = 28`), and `axpy` overhead.

## 4. Bootstrap & 3-Level Descent with Honest Karatsuba REDC
- **Bootstrap (`B_BOOT = 190.0`):** Uses an 1893-bit norm sample from LLL-reduced $\mathbb{G}_T$ lifting (`measured_boot_norm_bits = 1892.62`). Raising `B_BOOT` from `180` to `190` balances `p_smooth` against ECM curve size $B_1 = B_{\text{boot}} / 3.5$.
- **Honest recursive Karatsuba REDC (`_kara_mul_insns`, `_kara_redc_insns`):** Uses the measured scalar AArch64 `4x4` schoolbook base (`65` instructions), `5*n^2 + 8*n` for $n \le 3$, `18*n` split/recombination overhead, and `3 * _kara_mul_insns(L) + 10*L` for REDC, taking `min(28*L^2, redc)`. For `L = 30` limbs (`1893`-bit bootstrap norms), this reduces per-mul cost from `25,200` CIOS instructions to **`21,114`** (`1.194x`). Smaller limb counts where CIOS is cheaper remain at `28*L^2`.
- **3-level descent (`DESCENT_LEVELS = [104.0, 74.0, 56.0]`):** At every level, `extra_dims = log_{9/5}((tf / p_lv) / 5^12)` is solved by an iterated fixed-point loop (`max 100` iterations) asserting strict convergence `< 1e-6`. Terminating at `56.0 == LP_BOUND` resolves every leaf ideal inside the symmetric factor base.

## 5. Exact Cost Ledger (`log2` Reference Work Units, `experiment.py`)
| Component | `log2(W)` / Value | Notes |
| :--- | ---: | :--- |
| Sieve volume `v_req` | `105.7248` | `v_box = 2^109.4010` |
| Relation collection (`w_sieve`) | `99.2194` | Explicit 12D sieve + `16*FB/v_q_box` init |
| Cofactoring (`w_cofac`) | `96.5917` | 40-prime strip + 8-limb ECM/P-1 |
| Linear algebra (`w_la`) | `99.5805` | `C_6`-quotiented Block Wiedemann (`n_mat / 6`) |
| Bootstrap (`w_boot`) | `102.0777` | `B_BOOT = 190`, `L = 30` Karatsuba REDC (`21,114` insns) |
| 3-level descent (`w_descent`) | `100.6085` | `[104.0, 74.0, 56.0]`, converged fixed-point |
| **Expected run (`e_run_log2`)** | **`103.6911`** | `w_fb+w_sieve+w_cofac+w_filter+w_la+2*(w_boot+w_descent)+w_verify` |
| **Peak memory (`peak_mem_log2`)** | **`62.9236` B** | Distributed worker layout `< 2^64` B/node |
| Gate (`k_gate`, `p_gate`) | `2^64`, `1.0` | **Gate-free** (no aggressive FIX-U averaging) |
| Success lower bound (`lo_run`) | `0.7926` | Well above required `0.39` |
| **Claimed bound (`log2`)** | **`106.50`** | Exact rational `10650/100` |

## 6. Verification & Reproducibility
Run `python3 -B experiment.py` inside `submissions/bn254-pairing-inversion/stnfs-0lp-c6-distram-v11/` to reproduce all polynomial irreducibility checks, toy tower linear algebra retention tests, embedded AArch64 assembly cycle counts (`1787`, `499`, `33`), converged descent fixed points, Karatsuba REDC counts, and the exact cost ledger above.
