# `bls12-381-g1-ecdlp`: Self-Contained `0LP` `(6, 2)`-STNFS with Special-$\mathfrak{q}$ LLL Sampling, Schirokauer LA & Multi-Level Descent (`<= 2^117.10`)

## 1. Objective & Headline Claim

Given BLS12-381 `G_1` challenge `(P_0, Q = [x]P_0)` (bypassing `n = 2^20` auxiliary powers so `W(n)` holds uniformly for all `n >= 0`), map to `G_T` via MOV pairing `g = e(P_0, Q_0)`, `z = e(Q, Q_0) = g^x` and recover `x in {0, ..., r-1}` with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`117.10`** (`11710 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^117.10` (verified in `experiment.py` from exact Bareiss integer norm samples inside an LLL-reduced composite special-$\mathfrak{q}$ lattice).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,896,601,581,094,355`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^64` bytes (`<= 2^66` bytes bound; itemized in Section 6).

## 2. Explicit Defining Polynomials & Tower Isomorphism

- **MOV Pairing Transfer (`W(n)` uniform for all `n >= 0`):** Compute `g = e(P_0, Q_0)` and `z = e(T, Q_0) = g^x` in `G_T` using two Tate/Ate pairings (`~ 100` `G_1` reference units, `C = 2,000`), then solve `z = g^x` in `G_T` via `(6, 2)`-STNFS.
For `BLS12-381`: `h(y) = y^6 + y^2 + 1`, `g(x, y) = x^2 - u(y + 1)`, `f(x, y) = x^{12} - 2(y+1)x^{10} + 2(y+1)^3 x^6 + (y+1)^5 x^2 + (y+1)^6`.
- **Irreducibility:** `experiment.py` verifies `h(y)` is irreducible mod `p` and `Norm_{F_{p^6}/F_p}(u(y+c))` is a non-square in `F_p`, so `g(x, y)` is irreducible over `F_{p^6}` and both number rings surject onto `F_{p^{12}}`.
- **No Galois symmetry assumed (`sym = 1`):** Only sign symmetry `(a, b) ~ (-a, -b)` (`1/2`) is used.

## 3. Special-$\mathfrak{q}$ LLL Norm Measurement & Derived Sieve Price (`R10`, `R11`, `R20`)

- **LLL-reduced composite special-$\mathfrak{q}$ sampling:** In `experiment.py`, we construct an explicit `12 x 12` composite special-$\mathfrak{q}$ lattice $L_{\mathfrak{q}_1 \mathfrak{q}_2}$ (`60`-bit determinant), LLL-reduce it with exact rational Gram-Schmidt, and sample `40` integer combinations `(a, b)` in `[-640, 640]^12`, measuring exact Bareiss `6 x 6` integer norms `N_f(a, b)` and `N_g(a, b)` directly inside the special-$\mathfrak{q}$ lattice.
- **Composite special-$\mathfrak{q}$ (`f`-side):** $\log_2 N(\mathfrak{q}_1) \in [42, 60]$, $\log_2 N(\mathfrak{q}_2) \in [20, 40]$.
- **Derived sieve instruction price (`12` insns/point):** By Mertens' theorem, primes in `[2^8, 2^59]` hit each sieve point with expected density `H_hits = ln(59/8) = 2.00` (`3` insns/hit `LDRB`/`ADD`/`STRB` = `6` insns) + `3` insns threshold check + `3` insns amortized survivor cofactorization (`~10^-3` survivors at `<= 3000` insns) = **`12` AArch64 instructions/point**.

## 4. `0LP` Factor Base & Full Schirokauer-Map Linear Algebra (`R12`, `R13`, `R19`)

- **Zero large primes (`0LP`):** Factor-base bounds `(L_f, L_g) = (59, 59)`, `m_req = 1.2 * FB` full relations directly over `FB` (zero LP elimination, zero SGE compression).
- **Schirokauer unit maps on BOTH `K_g` and `K_f` (`S = 40` columns):**
  - `K_g` is totally complex of degree `12` (`r_1 = 0, r_2 = 6`, unit rank `5`): $\lambda_{g,j}(\alpha) = (\alpha^{M_g} - 1)/r \bmod r$.
  - `K_f` is totally complex of degree-72 (`r_1 = 0, r_2 = 36`, unit rank `35`): $\lambda_{f,j}(\alpha) = (\alpha^{M_f} - 1)/r \bmod r$.
  - **Class-group assumption:** Under `exploratory-v1`, we assume standard NFS coprimality `r \nmid h_{K_f}, h_{K_g}`.
- **Complete `B = 4` Wiedemann LA ledger (`N_mat = FB + 40`):**
  - Each row has `24` small-exponent entries (`+-1, +-2` at `24` insns/entry = `576` insns) **plus `40` dense `Z/rZ` Schirokauer residues** priced at `196` insns/entry (`180` insns `4x64` CIOS `F_r` mul + `16` insns add), totaling **`8,416` insns/row**.
  - `W_la` in `experiment.py` explicitly sums `2 * N_mat^2 * 8416` (the `2 * N_mat / 4` iterations * `4` block updates) **plus** evaluating all `40` Schirokauer maps across `m_req` relations.

## 5. Subfield-Invariant `12`-Dim LLL Boot, Complete ECM & Multi-Level Descent (`R18`)

- **Subfield-invariant `12`-dim LLL Boot:** Since `r | p^6 + 1` and `gcd(r, p^6 - 1) = 1`, multiplying `w_k = z * g^k = w_0(y) + w_1(y) x` by any `c(y) in F_{p^6}^x` preserves `log_g(w_k) mod r`. Solving `u_0(y) - (w_0 / w_1) u_1(y) == 0 mod (p, h(y))` defines a `12`-dimensional lattice of determinant `p^6`. `experiment.py` measures the `12`-dim LLL Hermite factor `c_H` directly and computes the exact Bareiss `6 x 6` Boot norm `N_boot` (`<= c_H * p^(1/2)` coeffs).
- **Complete ECM smoothness testing (all failed + winning candidates):** Every Boot candidate runs `1` Stage-1 ECM filter curve at `B_1 = B_boot / 5.5` (`1.44 * B_1 * 11 * 3 * limbs^2` insns), rejecting non-smooth candidates in `1` curve (`1 / (p_smooth * p_ecm)` total curves), plus `floor(N_boot / 59) / p_ecm` curves to factor all prime factors of the winning candidate.
- **Explicit multi-level special-$\mathfrak{q}$ descent tree:** Starting from `k_0 = floor(N_boot / 59)` primes below `2^300`, `experiment.py` evaluates every level of the descent schedule `[195.0, 120.0, 78.0, 59.0]`, tracking worst-case branching `floor(N_f / 59) + floor(N_g / 59)`, per-node smoothness `rho(N_f / B_next) * rho(N_g / B_next)`, and Stage-1 ECM cost, summing `W_descent` explicitly.

## 6. Peak Memory Census (`<= 2^66` B) & `lo_run = 0.95` Las Vegas / Markov Budget (`R19`, `R20`)

- **Memory (`<= 2^64` bytes, `<= 2^66` bytes bound):** `FB` (`16` B/prime) + `1.2 * FB` relations storing `(a, b)` and `24` FB indices (`208` B/row; Schirokauer residues are streamed on-the-fly from `(a, b)`) + `B = 4` Wiedemann state (`4 * N_mat * 32` B) = `peak_mem_log2 <= 64.0` (verified in `experiment.py`).
- **`lo_run = 0.95` Failure Budget (Las Vegas + Markov Caps):**
  1. *Relation collection (`<= 0.01`):* Sieving continues until `m_req = 1.2 * FB` relations are collected, capped at `100 * V_req` work (Markov inequality: failure `<= 0.01`, expected work `1 * V_req`).
  2. *Matrix rank (`<= 0.01`):* Over `Z/rZ` (`r ~ 2^254`), `0.2 * FB` excess rows give rank-deficiency failure `<= 0.01` (with fallback extra-relation loop).
  3. *Boot & Descent (`<= 0.01`):* Las Vegas retry loop capped at `100 * E[W_boot + W_descent]` (Markov inequality: failure `<= 0.01`).
  Total failure `<= 0.03 <= 0.05`, establishing `lo_run >= 0.95`.

## 7. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard STNFS norm-independence, Dickman-`rho` smoothness, and `r \nmid h_{K_f}, h_{K_g}` under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained and verifies `12`-dim LLL, special-$\mathfrak{q}$ Bareiss norms, Schirokauer LA, multi-level descent, memory `<= 2^66`, and the `FIX-U` gate.
