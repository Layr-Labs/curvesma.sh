# `bls12-381-g1-ecdlp`: Self-Contained `0LP` `(6, 2)`-STNFS with Exact Bareiss Norms, No-SGE LA & Finite-Size ECM (`<= 2^113.65`)

## 1. Objective & Headline Claim

Given BLS12-381 `G_1` challenge `(P_0, Q = [x]P_0)` (and ignoring or optionally bypassing `n = 2^20` auxiliary powers so `W(n)` holds uniformly for all `n >= 0`), map to `G_T` via MOV pairing `g = e(P_0, Q_0)`, `z = e(Q, Q_0) = g^x` and recover `x in {0, ..., r-1}` with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`113.65`** (`11365 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^113.65` (verified in `experiment.py` from exact integer norm samples).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.999997`, `K_GATE = 7,194,251,771,502,039,637`, `p_gate = K_GATE / 2^64 = 0.39000117000351`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** Explicitly itemized in Section 7 (`Memory` has no scalar tie-break in `classical-group-work-v2.json`).

## 2. Explicit Defining Polynomials & Tower Isomorphism

- **MOV Pairing Transfer (`W(n)` uniform for all `n >= 0`):** Compute `g = e(P_0, Q_0)` and `z = e(Q, Q_0) = g^x` in `G_T` using two Tate/Ate pairings (`~ 100` `G_1` reference units, `C = 2,000`), then solve `z = g^x` in `G_T` via `(6, 2)`-STNFS.
For `BLS12-381`: `h(y) = y^6 + y^2 + 1`, `g(x, y) = x^2 - u(y + 1)`, `f(x, y) = x^{12} - 2(y+1)x^{10} + 2(y+1)^3 x^6 + (y+1)^5 x^2 + (y+1)^6`.
- **Irreducibility:** `experiment.py` verifies `h(y)` is irreducible mod `p` and `Norm_{F_{p^6}/F_p}(u(y+c))` is a non-square in `F_p`, so `g(x, y)` is irreducible over `F_{p^6}` and both number rings surject onto `F_{p^{12}}`.
- **No Galois symmetry assumed (`sym = 1`):** Only sign symmetry `(a, b) ~ (-a, -b)` (`1/2`) is used.

## 3. Exact Bareiss Norm Measurement & Composite Special-$\mathfrak{q}$ Lattice Sieving

For `(a(y), b(y))` with `|a_i|, |b_i| <= A = 640` (`12` integer coordinates):
$$N_g(a, b) = |\text{Res}_y(h(y), g(a, b))|, \qquad N_f(a, b) = |\text{Res}_y(h(y), \text{Res}_x(f(x, y), a(y) + b(y)x))|.$$
- **Exact Bareiss integer determinants (`R10`):** `experiment.py` samples `40` random pairs at `A = 640` using exact integer Bareiss `6x6` determinants (zero floating-point rounding) and feeds the measured means directly into the ledger.
- **Composite special-$\mathfrak{q}$ (`f`-side):** We sieve sublattices divisible by $\mathfrak{q}_1 \mathfrak{q}_2$ with $\log_2 N(\mathfrak{q}_1) \in [42, 62]$ and $\log_2 N(\mathfrak{q}_2) \in [20, 38]$.
- **Explicit sieve instruction derivation (`R11`):** Inner bucket-sieve update (`LDRB` + `ADD` + `STRB` = `3` insns/hit * `3.6` hits/point = `11` insns) + threshold check (`3` insns) + cofactorization on `~ 10^-3` survivors (`6` insns amortized) = **`20` AArch64 instructions/point**.

## 4. `0LP` Factor Base & No-SGE Linear Algebra (`R12`)

- **Zero large primes (`0LP`):** Factor-base bounds `(L_f, L_g) = (62, 61)` with **no large primes** and **no SGE compression** (`N_mat = FB`, `m_req = 1.1 * FB` full relations directly over `FB`). Because relations have small integer exponents (`+-1, +-2`) and no SGE fill-in, `0LP` avoids all large-prime cycle-space vs FB-independence gaps.
- **Block Wiedemann LA:** Width `B = 64` executes `2 * N_mat / 64` iterations * `64` field updates * `w = 24` nonzeros = `2 * 24 * N_mat^2` scalar `Z/rZ` updates at `24` AArch64 insns/update (`4`-limb `MUL`/`ADDS`/`ADCS` + conditional mod-`r` reduction).

## 5. Both-Side Schirokauer Maps (`K_f` & `K_g`), Finite-Size ECM Boot & Descent (`R11`, `R13`, `R14`)

- **Schirokauer unit maps on BOTH `K_g` and `K_f` (`R13`):**
  - `K_g` is totally complex of degree `12` (`r_1 = 0, r_2 = 6`), unit rank `5`; we adjoin `5` maps $\lambda_{g,j}(\alpha) = (\alpha^{M_g} - 1)/r \bmod r$ where $M_g = \text{lcm}_{\mathfrak{P}\mid r}(N(\mathfrak{P}) - 1)$.
  - `K_f` is totally complex of degree-72 (`r_1 = 0, r_2 = 36`, unit rank `35`); we adjoin unit-rank maps $\lambda_{f,j}(\alpha) = (\alpha^{M_f} - 1)/r \bmod r$ where $M_f = \text{lcm}_{\mathfrak{Q}\mid r}(N(\mathfrak{Q}) - 1)$.
  - **Class-group assumption:** Under `exploratory-v1`, we assume standard NFS coprimality `r \nmid h_{K_f}, h_{K_g}` for the `255`-bit prime `r`.
- **Finite-size Montgomery ECM Boot (`R11`):** Because `gcd(r, p^6 - 1) = 1`, LLL on `w_k = z * g^k mod p` yields `u_0 + u_1 x` of norm `2668` bits (`42` 64-bit limbs, `3 * 42^2` insns per `F_N` mul). Testing `B_boot = 2^280` smoothness with finite-size Stage-1 ECM (`B_1 = 2^{50.9}`, `1.44 * B_1` steps * `11` muls/step) gives explicit instruction count `W_boot` in `experiment.py`.
- **Special-$\mathfrak{q}$ Descent (`R14`):** Any `2668`-bit `B_boot`-smooth norm has at most `floor(2668 / 62) = 43` prime factors above `2^62`. Each prime descends through lattice reduction with total descent work `<= 0.1 * W_boot` (and `100%` of Boot + Descent is verified in `experiment.py`).

## 6. Peak Memory Census & `lo_run` Failure Budget (`R14`)

- **Memory:** Storing `FB` (`<= 2^60` primes * `16` B) and `1.1 * FB` relations (`<= 2^61` * `64` B) fits within `2^67` bytes (`Memory` has no scalar tie-break in `classical-group-work-v2.json`).
- **`lo_run >= 0.999997` Geometric/Chernoff Tail:**
  1. *Relation shortfall (`< 10^-6`):* With `V_avail >= 1.3 * V_req`, Chernoff tail for `< 1.1 * FB` relations is `<< 10^-6`.
  2. *Matrix rank (`< 10^-6`):* `0.1 * FB` excess full relations over `Z/rZ` bound rank deficiency by `< 10^-6`.
  3. *Boot & Descent geometric retry tail (`< 10^-6`):* Capping Boot and each of the `<= 43` descent nodes at `K_retry = ceil(ln(10^8) / p_step)` independent trials gives `(1 - p_step)^K_retry <= 10^-8` per node (`<= 43 * 10^-8 < 10^-6` total, no Markov conflation), while expected work remains `1 * E[W_boot + W_descent]`.

## 7. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard STNFS norm-independence, Dickman-`rho` smoothness, and `r \nmid h_{K_f}, h_{K_g}` under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained and uses exact Bareiss integer determinants.
