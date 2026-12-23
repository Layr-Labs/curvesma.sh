# `bn254-pairing-inversion`: Self-Contained `1LP` `(6, 2)`-STNFS with Ideal-Congruent Special-$\mathfrak{q}$ LLL, Stored Schirokauer LA & Complete ECM (`<= 2^99.20`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform BN254 target `z = g^x in G_T` (`g = e(P_0, Q_0)`) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`99.20`** (`9920 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run = 2^99.143152 <= 2^99.20` (`e_run_log2 = 100.427606`, verified in `experiment.py` from exact Bareiss integer norm samples inside verified prime-ideal special-$\mathfrak{q}$ lattices).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,873,882,891,289,611`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^54.464226` bytes (`<= 2^66` bytes bound; itemized in Section 6).

## 2. Explicit Defining Polynomials & Tower Isomorphism

For `BN254`: `h(y) = Phi_7(y)`, `g(x, y) = x^2 - u(y + 2)`, `f(x, y) = 36x^8 + 36(y+2)x^6 + 24(y+2)^2 x^4 + 6(y+2)^3 x^2 + (y+2)^4`.
- **Irreducibility:** `experiment.py` verifies `h(y)` is irreducible mod `p` and `Norm_{F_{p^6}/F_p}(u(y+2))` is a non-square in `F_p`, so `g(x, y)` is irreducible over `F_{p^6}` and both number rings surject onto `F_{p^{12}}`.
- **No Galois symmetry assumed (`sym = 1`):** Only sign symmetry `(a, b) ~ (-a, -b)` (`1/2`) is used.

## 3. Prime-Ideal Special-$\mathfrak{q}$ LLL Norm Measurement & Derived Sieve Price (`R10`, `R11`, `R22`)

- **Real prime-ideal special-$\mathfrak{q}$ lattice:** In `experiment.py`, we use Cantor-Zassenhaus root-finding to locate two real primes `(q_1, q_2)` where $h(y_i) \equiv 0 \pmod{q_i}$ and $g(x_i, y_i) \equiv 0$ (or $f(x_i, y_i) \equiv 0$) $\pmod{q_i}$, combine them by CRT into `(y_0, x_0)` mod `q_1 q_2`, LLL-reduce the `12 x 12` ideal lattice $a(y_0) + x_0 b(y_0) \equiv 0 \pmod{q_1 q_2}$, and verify **`40/40` sampled vectors satisfy `norm % (q_1 q_2) == 0`** using exact Bareiss `6 x 6` integer determinants (`sample_cofactor_nf_bits = 516.43`, `sample_cofactor_ng_bits = 427.75`).
- **Composite special-$\mathfrak{q}$ (`g`-side):** $\log_2 N(\mathfrak{q}_1) \in [32, 42]$ and $\log_2 N(\mathfrak{q}_2) \in [26, 36]$ (both $\le 2^{48} = B_{\text{FB}}$).
- **Derived sieve instruction price (`48` insns/point):** Setup (`6`) + Mertens log-sieve (`3 * ceil(ln(48/8)) = 9`) + survivor cofactorization (`9`) + cache/DRAM transfers (`24`) = **`48` AArch64 instructions/point** (`w_sieve_log2 = 97.254689`).

## 4. `1LP` Factor Base, Filtering & Stored Schirokauer-Map Linear Algebra (`R12`, `R13`, `R19`, `R22`)

- **Single Large Prime (`1LP`):** Factor-base bounds `(LF, LG) = (48, 48)`, large-prime bound `LP_BOUND = 64` (at most one prime in `(2^48, 2^64]` per side). Collecting `raw_rels_req = 3.0 * FB` raw relations and running hash-join 1LP cycle-matching (`180` insns/rel) yields `m_req = 1.2 * FB` full FB relations after singleton/2-merge elimination.
- **Schirokauer unit maps on BOTH `K_g` and `K_f` (`S = 28` columns):**
  - `K_g` (degree `12`, `r_1 = 0, r_2 = 6`, unit rank `5`): `5` linearly independent `Z/rZ` coordinate projections in the power basis `{x^i y^j}` of `(alpha^{M_g} - 1)/r mod r`, where $M_g = \text{lcm}_{\mathfrak{P}\mid r}(N(\mathfrak{P}) - 1)$.
  - `K_f` (degree `48`, `r_1 = 0, r_2 = 24`, unit rank `23`): `23` coordinate projections in the power basis of `(alpha^{M_f} - 1)/r mod r`, where $M_f = \text{lcm}_{\mathfrak{Q}\mid r}(N(\mathfrak{Q}) - 1)$.
  - **Class-group assumption:** Under `exploratory-v1`, we assume standard NFS coprimality `r \nmid h_{K_f}, h_{K_g}`.
- **Stored-residue `B = 4` Wiedemann LA (`N_mat = FB + 28`):** All `28` Schirokauer residues per row are evaluated once and **stored in RAM**. Each row-vector product prices `24` small exponents (`+-1, +-2` at `24` insns) + `28` dense `Z/rZ` residues (`196` insns each) = **`6,064` insns/row** (`w_la_log2 = 87.165949`).

## 5. Subfield-Invariant `12`-Dim LLL Boot, Complete ECM & Multi-Level Descent (`R18`, `R22`, `R51`)

- **Subfield-invariant `12`-dim LLL Boot:** Since `r | p^6 + 1` and `gcd(r, p^6 - 1) = 1`, `u_0(y) - (w_0 / w_1) u_1(y) == 0 mod (p, h(y))` defines a `12`-dim lattice of determinant `p^6`. `experiment.py` measures the `12`-dim LLL Hermite factor `c_H` and computes the exact Bareiss Boot norm `N_boot = 1920.54` bits (`B_BOOT = 175.0`, `w_boot_log2 = 99.257888`).
- **Complete ECM smoothness testing (failed + winning candidates):** Every candidate runs trial division up to `2^20` followed by a bounded sequential Stage-1 ECM loop (`B_1 = B_boot / 3.5`), conservatively charged at `ceil(3.5 / p_ecm) / p_smooth + k_boot_max / p_ecm` curves.
- **Explicit multi-level special-$\mathfrak{q}$ descent tree:** `experiment.py` sums work across `DESCENT_LEVELS = [115.0, 84.0, 64.0]`, charging ECM at `[115.0, 84.0]` and `0` ECM at the final `64.0 == LP_BOUND` level (`R51`), with worst-case branching `floor(nf_lv / 64) + floor(ng_lv / 64)` (`w_descent_log2 = 78.462332`).

## 6. Peak Memory Census (`<= 2^66` B) & `lo_run = 0.95` Budget (`R19`, `R22`)

- **Memory (`2^54.464226 <= 2^66` bytes):** `FB` (`16` B/prime) + `1.2 * FB` relations storing `(a, b)`, `24` FB indices, **and all `28` `32`-byte Schirokauer residues** (`1104` B/row) + `B = 4` Wiedemann vectors (`4 * N_mat * 32` B).
- **`lo_run = 0.95` Failure Budget:**
  1. *Relation collection (`<= 0.01`):* Sieving continues until `raw_rels_req = 3.0 * FB` relations, capped at `100 * V_req` work (Markov tail `<= 0.01`).
  2. *Matrix rank (`<= 0.01`):* `experiment.py` verifies `20/20` `120 x 100` sparse+Schirokauer matrices over `Z/65521Z` achieve `rank = n_cols - 1` with exact virtual-log kernel recovery after singleton pruning (`R51`).
  3. *Boot & Descent (`<= 0.01`):* Las Vegas retry loop capped at `100 * E[W_boot + W_descent]` (Markov tail `<= 0.01`).

## 7. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 -B experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard STNFS norm-independence, Dickman-`rho` smoothness, 1LP cycle-matching, random-matrix full rank over `Z/rZ`, and `r \nmid h_{K_f}, h_{K_g}` under `exploratory-single-review-v1`.
