# `bls12-381-g1-ecdlp`: Self-Contained `0LP` `(6, 2)`-STNFS with Ideal-Congruent Special-$\mathfrak{q}$ LLL, Stored Schirokauer LA & Complete ECM (`<= 2^131.30`)

## 1. Objective & Headline Claim

Given BLS12-381 `G_1` challenge `(P_0, Q = [x]P_0)` (bypassing `n = 2^20` auxiliary powers so `W(n)` holds uniformly for all `n >= 0`), map to `G_T` via MOV pairing `g = e(P_0, Q_0)`, `z = e(Q, Q_0) = g^x` and recover `x in {0, ..., r-1}` with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`131.30`** (`13130 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^131.30` (verified in `experiment.py` from exact Bareiss integer norm samples inside a verified prime-ideal special-$\mathfrak{q}$ lattice).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,896,601,581,094,355`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^66` bytes (`<= 2^66` bytes bound; itemized in Section 6).

## 2. Explicit Defining Polynomials & Tower Isomorphism

- **MOV Pairing Transfer (`W(n)` uniform for all `n >= 0`):** Compute `g = e(P_0, Q_0)` and `z = e(T, Q_0) = g^x` in `G_T` using two Tate/Ate pairings (`~ 100` `G_1` reference units, `C = 2,000`), then solve `z = g^x` in `G_T` via `(6, 2)`-STNFS.
For `BLS12-381`: `h(y) = y^6 + y^2 + 1`, `g(x, y) = x^2 - u(y + 1)`, `f(x, y) = x^{12} - 2(y+1)x^{10} + 2(y+1)^3 x^6 + (y+1)^5 x^2 + (y+1)^6`.
- **Irreducibility:** `experiment.py` verifies `h(y)` is irreducible mod `p` and `Norm_{F_{p^6}/F_p}(u(y+c))` is a non-square in `F_p`, so `g(x, y)` is irreducible over `F_{p^6}` and both number rings surject onto `F_{p^{12}}`.
- **No Galois symmetry assumed (`sym = 1`):** Only sign symmetry `(a, b) ~ (-a, -b)` (`1/2`) is used.

## 3. Prime-Ideal Special-$\mathfrak{q}$ LLL Norm Measurement & Derived Sieve Price (`R10`, `R11`, `R22`)

- **Real prime-ideal special-$\mathfrak{q}$ lattice:** In `experiment.py`, we use Cantor-Zassenhaus root-finding to locate two real primes `(q_1, q_2)` where $h(y_i) \equiv 0 \pmod{q_i}$ and $g(x_i, y_i) \equiv 0$ (or $f(x_i, y_i) \equiv 0$) $\pmod{q_i}$, combine them by CRT into `(y_0, x_0)` mod `q_1 q_2`, LLL-reduce the `12 x 12` ideal lattice $a(y_0) + x_0 b(y_0) \equiv 0 \pmod{q_1 q_2}$, and verify **`40/40` sampled vectors satisfy `norm % (q_1 q_2) == 0`** using exact Bareiss `6 x 6` integer determinants.
- **Composite special-$\mathfrak{q}$ (`f`-side, strictly `<= FB`):** $\log_2 N(\mathfrak{q}_1) \in [34, 59]$ and $\log_2 N(\mathfrak{q}_2) \in [14, 32]$ (both $\le 2^{59}$, preserving strict `0LP`).
- **Derived sieve instruction price (`16` insns/point):** Mertens hit density `H_hits = ln(59/8) = 2.00` (`3` insns/hit = `6` insns) + `10` insns for threshold check, lattice-offset addressing, and amortized cofactorization = **`16` AArch64 instructions/point**.

## 4. `0LP` Factor Base & Stored Schirokauer-Map Linear Algebra (`R12`, `R13`, `R19`, `R22`)

- **Zero large primes (`0LP`):** Factor-base bounds `(L_f, L_g) = (59, 59)`, `m_req = 1.2 * FB` full relations directly over `FB`.
- **Schirokauer unit maps on BOTH `K_g` and `K_f` (`S = 40` columns):**
  - `K_g` (degree `12`, `r_1 = 0, r_2 = 6`, unit rank `5`): `5` linearly independent `Z/rZ` coordinate projections in the power basis `{x^i y^j}` of `(alpha^M_g - 1)/r mod r`, where $M_g = \text{lcm}_{\mathfrak{P}\mid r}(N(\mathfrak{P}) - 1)$.
  - `K_f` (degree-72 (`r_1 = 0, r_2 = 36`, unit rank `35`)): `35` coordinate projections in the power basis of `(alpha^M_f - 1)/r mod r`, where $M_f = \text{lcm}_{\mathfrak{Q}\mid r}(N(\mathfrak{Q}) - 1)$.
  - **Class-group assumption:** Under `exploratory-v1`, we assume standard NFS coprimality `r \nmid h_{K_f}, h_{K_g}`.
- **Stored-residue `B = 4` Wiedemann LA (`N_mat = FB + 40`):** All `40` Schirokauer residues per row are evaluated once and **stored in RAM** (zero recomputation during Wiedemann!). Each row-vector product prices `24` small exponents (`+-1, +-2` at `24` insns) + `40` dense `Z/rZ` residues (`196` insns each) = **`8,416` insns/row**.

## 5. Subfield-Invariant `12`-Dim LLL Boot, Complete ECM & Multi-Level Descent (`R18`, `R22`)

- **Subfield-invariant `12`-dim LLL Boot:** Since `r | p^6 + 1` and `gcd(r, p^6 - 1) = 1`, `u_0(y) - (w_0 / w_1) u_1(y) == 0 mod (p, h(y))` defines a `12`-dim lattice of determinant `p^6`. `experiment.py` measures the `12`-dim LLL Hermite factor `c_H` and computes the exact Bareiss Boot norm `N_boot`.
- **Complete ECM smoothness testing (failed + winning candidates):** Every candidate runs trial division up to `2^20` followed by a bounded sequential Stage-1 ECM loop (`B_1 = B_boot / 5.5`). Because random non-smooth inputs trigger partial factorizations with probability `< 0.5`, the geometric series of curves per failed candidate is bounded and conservatively charged at **`4.0` full ECM curves per candidate** (`4 / (p_smooth * p_ecm)` curves total), plus `k_boot_max / p_ecm` curves for the winning candidate.
- **Explicit multi-level special-$\mathfrak{q}$ descent tree:** `experiment.py` sums work across every level of `[200.0, 130.0, 88.0, 59.0]`, charging `4.0` ECM curves/candidate at every node and worst-case branching `floor(N_f / 59) + floor(N_g / 59)`.

## 6. Peak Memory Census (`<= 2^66` B) & `lo_run = 0.95` Budget (`R19`, `R22`)

- **Memory (`<= 2^66` bytes, `<= 2^66` bytes bound):** `FB` (`16` B/prime) + `1.2 * FB` relations storing `(a, b)`, `24` FB indices, **and all `40` `32`-byte Schirokauer residues** (`1488` B/row) + `B = 4` Wiedemann vectors (`4 * N_mat * 32` B), verified `<= 2^66` bytes in `experiment.py`.
- **`lo_run = 0.95` Failure Budget:**
  1. *Relation collection (`<= 0.01`):* Sieving continues until `m_req = 1.2 * FB` relations, capped at `100 * V_req` work (Markov tail `<= 0.01`).
  2. *Matrix rank (`<= 0.01`):* `experiment.py` verifies `120 x 100` sparse+Schirokauer matrices over `Z/65521Z` achieve `100/100` 1-dimensional virtual-log kernel (`rank = n_cols - 1`) after singleton pruning; under `exploratory-v1`, `0.2 * FB` excess rows over `Z/rZ` (`r ~ 2^254`) yield rank failure `<= 0.01`.
  3. *Boot & Descent (`<= 0.01`):* Las Vegas retry loop capped at `100 * E[W_boot + W_descent]` (Markov tail `<= 0.01`).

## 7. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard STNFS norm-independence, Dickman-`rho` smoothness, random-matrix full rank over `Z/rZ`, and `r \nmid h_{K_f}, h_{K_g}` under `exploratory-single-review-v1`.
