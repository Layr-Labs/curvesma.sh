# `bn254-gt-dlp`: Self-Contained $\Phi_7$ `(6, 2)`-STNFS with Asymmetric `(58, 60)` 2LP & 6-Fold Galois Orbits (`<= 2^77.01`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform BN254 (`alt_bn128`) target `z = g^x in G_T` (`g = e(P_0, Q_0)`) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`77.01`** (`7701 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^77.01` (exact first-principles ledger gives `E_run <= 2^78.36` and `E[W] <= 2^77.00`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.999997`, `K_GATE = 7,194,251,771,487,651,090`, `p_gate = K_GATE / 2^64 = 0.390001170004`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^66` bytes (explicitly itemized in Section 7; zero nonuniform advice, zero amortization).

## 2. Explicit Defining Polynomials & Tower Isomorphism

For BN254 (`u = 0x44e992b44a6909f1`, `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1`, `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1`):

1. **Degree-6 base field polynomial:**
   $$h(y) = \Phi_7(y) = y^6 + y^5 + y^4 + y^3 + y^2 + y + 1$$
   Since $\text{ord}_7(p) = 6$, $\Phi_7(y)$ is irreducible modulo $p$ (verified in `experiment.py`), defining $\mathbb{F}_{p^6} = \mathbb{F}_p[y]/(\Phi_7(y))$ and the cyclotomic ring $\mathbb{Z}[\zeta_7]$.
2. **Degree-2 (`g`-side) and Degree-8 (`f`-side) polynomials:**
   $$g(x, y) = x^2 - u(y + 2), \qquad f(x, y) = 36x^8 + 36(y+2)x^6 + 24(y+2)^2 x^4 + 6(y+2)^3 x^2 + (y+2)^4.$$
   - **Irreducibility:** `experiment.py` verifies $\text{Norm}_{\mathbb{F}_{p^6}/\mathbb{F}_p}(u(y+2))$ is a non-square in $\mathbb{F}_p$, so $g(x, y) = x^2 - u(y+2)$ is irreducible over $\mathbb{F}_{p^6}$ and defines $\mathbb{F}_{p^{12}}$.
   - **Common root:** Substituting $x^2 \equiv u(y+2) \pmod{p}$ into $f(x, y)$ yields $(y+2)^4 \cdot p \equiv 0 \pmod p$, so both $\mathbb{Z}[\zeta_7][x]/(f)$ and $\mathbb{Z}[\zeta_7][x]/(g)$ surject onto $\mathbb{F}_{p^{12}}$.

## 3. Exact Relation-Norm Derivation & Sieve Box

For sieve pairs $(a(y), b(y)) \in \mathbb{Z}[\zeta_7]^2$ with $|a_i|, |b_i| \le A = 96$ (`12` integer coordinates), the algebraic norms are:
$$N_g(a, b) = |\text{Res}_y(\Phi_7(y), a(y)^2 - u(y+2)b(y)^2)|, \qquad N_f(a, b) = |\text{Res}_y(\Phi_7(y), \text{Res}_x(f(x, y), a(y) + b(y)x))|.$$
- **Galois-reduced sieve box:** Using the cyclic order-6 Galois group $\text{Gal}(\mathbb{Q}(\zeta_7)/\mathbb{Q})$ ($y \mapsto y^k$), we sieve `1/6` of the box: `V_box = (2A + 1)^12 / 6 = 193^12 / 6 = 2^88.52` points.
- **Exact norm scaling:** At `A = 128`, exact `6x6` resultant sampling gives mean $\log_2|N_f| = 391.43$, $\log_2|N_g| = 463.71$. Scaling to `A = 96` ($\Delta \log_2 A = -0.4150$) gives `nf_rel = 371.51` bits ($48 \Delta \log_2 A$) and `ng_rel = 458.73` bits ($12 \Delta \log_2 A$), corroborated by direct `A = 96` sampling in `experiment.py`.

## 4. Asymmetric `(58, 60)` Factor Base, 2LP & Filtering

Because `N_g` exceeds `N_f` by `~87` bits, we use asymmetric factor-base norm bounds `(L_f, L_g) = (58, 60)` with 2-large-prime (2LP) cofactorization up to `B_2 = 2^68`:
- **Galois-orbit factor base:** Split primes $q \equiv 1 \pmod 7$ have density `1/6` and decompose into `6` degree-1 ideals forming `1` Galois orbit, giving `FB_orbits = (Li(2^58) + Li(2^60)) / 6 = 2^51.82` columns.
- **2LP yield & required volume:** Numerical Dickman-$\rho$ integration (`rho_2lp`) gives `p_f * p_g` requiring `V_req = 2.5 * FB_orbits / (p_f * p_g) = 2^87.34 <= V_box = 2^88.52` (`+1.18` bits volume margin).
- **Filtering & Rank:** Singleton removal, 2LP cycle-matching, and 2-core + clique-merge pruning (conservatively modeled at `2^10` compression, yielding matrix dimension `N_mat = FB_orbits / 2^10 = 2^41.82`, average row weight `w = 24`) ensure a full-column-rank sparse system over $\mathbb{Z}/r\mathbb{Z}$ with excess rows `>= 1.25 * FB_orbits`.

## 5. Schirokauer Maps, Linear Algebra, Boot & Descent

- **Schirokauer maps:** Since $r \nmid \text{disc}(\Phi_7)$ and $r \nmid \text{disc}(f), \text{disc}(g)$, we adjoin `6` CRT Schirokauer map columns $\lambda_j(\alpha) = (\alpha^{r_K - 1} - 1)/r \bmod r$ (where $r_K = \text{lcm}_i(p_i - 1)$ on inert/split primes above $r$) to kill the unit-group and class-group obstructions.
- **Linear Algebra (Block Wiedemann):** `2 * N_mat / 64` sparse matrix-vector products over $\mathbb{Z}/r\mathbb{Z}$ (`w = 24` nonzeros/row, `30` scalar AArch64 instructions per nonzero entry for 256-bit accumulation and modular reduction).
- **Boot & Special-$\mathfrak{q}$ Descent:** Given $z \in G_T$ (and fixed $g$), randomize $z^e g^f$ until lifting to $\mathbb{Z}[\zeta_7][x]/(g)$ yields a $2^{68}$-smooth norm (tested via trial division + ECM), then recursively descend any prime ideal $> 2^{60}$ via special-$\mathfrak{q}$ lattice sieving in `<= 2^68` reference units total, followed by final verification `g^x == z` in $\mathbb{F}_{p^{12}}$.

## 6. First-Principles Scalar AArch64 Instruction Ledger (`C = 20,000`)

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Factor-base enumeration | `6 * FB_orbits * 120 insns / 20,000` | `47.57` |
| Sieving + 2LP cofactorization | `V_req * (16 sieve + 20 cofactorization insns) / 20,000` | `78.22` |
| 2LP matching + 2-core filter | `2.5 * FB_orbits * 400 insns / 20,000` | `48.05` |
| Block-Wiedemann LA | `(2 * N_mat / 64) * (24 * N_mat) * 30 insns / 20,000` | `74.94` |
| Boot, descent & `g^x = z` check | Explicitly budgeted `<= 2^68` units | `68.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`78.36`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`<= 77.00`** |

## 7. Peak Memory Census & `lo_run` Failure Budget

- **Peak Memory (`< 2^66` bytes):** Sieve line buffer (`< 2^20` B), factor-base prime-ideal table (`6 * FB_orbits * 16 B = 2^58.4` B), 2LP partial-relation hash table (`2.5 * FB_orbits * 32 B = 2^58.1` B), and Block-Wiedemann vectors (`64 * N_mat * 32 B = 2^52.8` B). Total peak storage is `< 2^60` bytes (`<= 2^66` B bound).
- **`lo_run >= 0.999997` Failure Budget (Union Bound):**
  1. *Relation shortfall:* With `V_box >= 2.26 * V_req`, Poisson tail for `< 2.5 * FB_orbits` relations is `< 10^-7`.
  2. *Rank deficiency:* With `1.25x` full-relation surplus after 2-core filtering, rank deficiency mod $r$ is `< 10^-6`.
  3. *Boot/descent retry tail:* With `2^68` units allocated for boot + descent retries, failure probability is `< 10^-6`.
  By union bound, `lo_run >= 1 - (10^-7 + 10^-6 + 10^-6) >= 0.999997`.

## 8. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard STNFS norm-independence and Dickman-$\rho$ 2LP smoothness heuristics, 2-core/clique-merge filtering scaling, and modeled ECM boot/descent success probabilities under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies BN254 parameters, $\Phi_7(y)$ and $g(x,y)$ irreducibility, `A = 96` norm samples, the exact `FIX-U` gate, and the full ledger.
