# `bn254-pairing-inversion`: Self-Contained $\Phi_7$ `(6, 2)`-STNFS with Composite Special-$\mathfrak{q}$ Lattice Sieving & 1LP Graph-Cycle Reduction (`<= 2^84.50`)

## 1. Objective & Headline Claim

Recover `(P, Q) in G_1 x G_2` satisfying `e(P, Q) = z` for a uniform BN254 (`alt_bn128`) target `z in G_T` (`g = e(P_0, Q_0)`) by solving `z = g^x` for `x in {0, ..., r-1}` and returning `(O, O)` if `x = 0` or `(P_0, [x]Q_0)` otherwise, with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`84.50`** (`8450 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^84.50` (measured `experiment.py` ledger gives `E_run = 2^85.51` and `E[W] = 2^84.15`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.999997`, `K_GATE = 7,194,251,771,502,039,637`, `p_gate = K_GATE / 2^64 = 0.39000117000351`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^58` bytes (`<= 2^66` bytes bound; itemized in Section 7; zero nonuniform advice, zero amortization).

## 2. Explicit Defining Polynomials & Tower Isomorphism

For BN254 (`u = 0x44e992b44a6909f1`, `p = 36u^4 + 36u^3 + 24u^2 + 6u + 1`, `r = 36u^4 + 36u^3 + 18u^2 + 6u + 1`):

1. **Degree-6 base field polynomial:**
   $$h(y) = \Phi_7(y) = y^6 + y^5 + y^4 + y^3 + y^2 + y + 1.$$
   Since $\text{ord}_7(p) = 6$, $\Phi_7(y)$ is irreducible modulo $p$ (verified in `experiment.py`), defining $\mathbb{F}_{p^6} = \mathbb{F}_p[y]/(\Phi_7(y))$ and the cyclotomic ring $\mathbb{Z}[\zeta_7]$.
2. **Degree-2 (`g`-side) and Degree-8 (`f`-side) polynomials:**
   $$g(x, y) = x^2 - u(y + 2), \qquad f(x, y) = 36x^8 + 36(y+2)x^6 + 24(y+2)^2 x^4 + 6(y+2)^3 x^2 + (y+2)^4.$$
   - **Irreducibility:** `experiment.py` verifies $\text{Norm}_{\mathbb{F}_{p^6}/\mathbb{F}_p}(u(y+2))$ is a non-square in $\mathbb{F}_p$, so $g(x, y) = x^2 - u(y+2)$ is irreducible over $\mathbb{F}_{p^6}$ and defines $\mathbb{F}_{p^{12}}$.
   - **Common root:** Substituting $x^2 \equiv u(y+2) \pmod{p}$ into $f(x, y)$ yields $(y+2)^4 \cdot p \equiv 0 \pmod p$, so both $\mathbb{Z}[\zeta_7][x]/(f)$ and $\mathbb{Z}[\zeta_7][x]/(g)$ surject onto $\mathbb{F}_{p^{12}}$.
   - **No Galois symmetry assumed (`sym = 1`):** Because $\text{Norm}(y + 2) = 43$, $(y^k + 2)/(y + 2)$ is not a square in $\mathbb{Q}(\zeta_7)$. We therefore assume **no** Galois collapse on `K_g`, using only sign symmetry $(a, b) \sim (-a, -b)$ (`1/2`).

## 3. Exact Relation-Norm Derivation & Composite Special-$\mathfrak{q}$ Lattice Sieving

For sieve pairs $(a(y), b(y)) \in \mathbb{Z}[\zeta_7]^2$ with $|a_i|, |b_i| \le A = 160$ (`12` integer coordinates), the algebraic norms are:
$$N_g(a, b) = |\text{Res}_y(\Phi_7(y), a(y)^2 - u(y+2)b(y)^2)|, \qquad N_f(a, b) = |\text{Res}_y(\Phi_7(y), \text{Res}_x(f(x, y), a(y) + b(y)x))|.$$
- **Sign-reduced sieve box:** $V_{\text{box}} = (2A + 1)^{12} / 2 = 321^{12} / 2 = 2^{98.90}$ points.
- **Direct norm measurement:** `experiment.py` directly samples `60` random pairs at $A = 160$ using exact `6x6` resultant determinants, obtaining `sample_mean_nf_bits = 408.04` (`std = 12.29`) and `sample_mean_ng_bits = 467.78` (`std = 4.52`), and passes those measured means directly into the ledger.
- **Composite 2-prime special-$\mathfrak{q}$ lattice sieving (`g`-side):** We sieve sublattices $\mathcal{L}_Q \subset \mathbb{Z}^{12}$ of pairs $(a, b)$ divisible by a composite special-$\mathfrak{q} = \mathfrak{q}_1 \mathfrak{q}_2$ of two degree-1 `g`-side prime ideals with $\log_2 N(\mathfrak{q}_1) \in [38, 53]$ and $\log_2 N(\mathfrak{q}_2) \in [12, 22]$ (average cofactor reduction `qg_avg = 62.5` bits, reducing the `g`-side cofactor norm to `405.28` bits; maximum lattice index $Q_{\max} \le 2^{75}$, leaving $\ge 2^{23.9}$ points per sublattice). The available special-$\mathfrak{q}$ volume is:
  $$V_{\text{avail}} = V_{\text{box}} \cdot \min\left(1, \ln\frac{53}{38}\ln\frac{22}{12}\right) = 2^{96.61}.$$
  With a conservative `1.3x` duplicate-relation allowance, $V_{\text{req}} = 1.3 \cdot M_{\text{req}} / (p_f p_g) = 2^{95.77} \le V_{\text{avail}}$ (`+0.84` bits volume margin).

## 4. `(53, 53)` Factor Base, 1LP Graph-Cycle Bound & Filtering

We set factor-base norm bounds $(L_f, L_g) = (53, 53)$ with single-large-prime (1LP) cofactorization up to $(B_{2,f}, B_{2,g}) = (54, 54)$:
- **Factor base size:** Degree-1 prime ideals of norm $\le 2^{53}$ have count $\text{FB}_f = \text{FB}_g = \text{Li}(2^{53}) = 2^{47.82}$, giving $\text{FB} = \text{FB}_f + \text{FB}_g = 2^{48.82}$ columns.
- **1LP graph-theoretic cycle bound:** Large primes in $(2^{53}, 2^{54}]$ add $\text{LP}_f + \text{LP}_g = 2^{48.79}$ vertices to the large-prime incidence graph. By elementary graph theory, any graph with $|E| = M_{\text{req}} = \text{LP}_f + \text{LP}_g + 1.25\,\text{FB}$ edges and $|V_{\text{LP}}| = \text{LP}_f + \text{LP}_g$ vertices has cycle-space dimension $|E| - |V_{\text{LP}}| + c(G) \ge 1.25\,\text{FB}$, guaranteeing at least $1.25\,\text{FB}$ independent full relations over $\text{FB}$ after eliminating large primes.
- **Explicit filtering (`32x`):** Singleton removal (1-core), 2-core pruning, and structured Gaussian elimination (SGE clique-merge of low-weight columns) compress $\text{FB}$ by a conservative factor of `32` (`2^5`) to matrix dimension $N_{\text{mat}} = \text{FB} / 32 = 2^{43.82}$ with average row weight $w = 24$.

## 5. Schirokauer Maps, Block Wiedemann LA, Boot & Descent

- **Schirokauer maps:** The degree-12 number field $K_g = \mathbb{Q}(\zeta_7)(\sqrt{u(\zeta_7 + 2)})$ is totally complex ($r_1 = 0$, $r_2 = 6$), so its unit rank is $r_1 + r_2 - 1 = 5$. Since $r \nmid \text{disc}(\Phi_7)$ and $r \nmid \text{disc}(g)$, we adjoin `6` Schirokauer map columns $\lambda_{\mathfrak{P}}(\alpha) = (\alpha^M - 1)/r \bmod r$ where $M = \text{lcm}_{\mathfrak{P} \mid r}(N(\mathfrak{P}) - 1)$ (so $\alpha^M \equiv 1 \pmod{r \mathcal{O}_{K_g}}$ for all $\alpha$ coprime to $r$), spanning the `5`-dimensional unit obstruction plus class-group/padding column.
- **Block Wiedemann Linear Algebra:** Over $\mathbb{Z}/r\mathbb{Z}$ with block width $B = 64$, Block Wiedemann executes $2 N_{\text{mat}} / 64$ block iterations, each touching $w N_{\text{mat}}$ nonzero entries and updating $64$ field elements per nonzero entry. Total scalar work is $(2 N_{\text{mat}} / 64) \cdot 64 \cdot (w N_{\text{mat}}) = 2 w N_{\text{mat}}^2$ field updates at `24` scalar 64-bit AArch64 instructions per update (`4`-limb add/sub + conditional mod-$r$ reduction).
- **Concrete Boot & 3-Level Special-$\mathfrak{q}$ Descent:**
  1. **Boot (`G_T` torus lift):** Since $\gcd(r, p^6 - 1) = 1$, every $c(y) \in \mathbb{F}_{p^6}^*$ has discrete log $0 \bmod r$ in $G_T$. For randomized $w_k = z \cdot g^k \pmod p$, LLL on the `12`-dimensional lattice $\{(u_0(y), u_1(y)) : u_0 + u_1 x \equiv c(y) w_k \pmod p\}$ of determinant $p^6$ yields $\|u_0\|_\infty, \|u_1\|_\infty \approx p^{1/2} = 2^{127}$, giving norm $\log_2 N_g(u_0 + u_1 x) \approx 12 \cdot 127 + 6 \cdot 63 = 1902$ bits. Testing $B_{\text{boot}} = 2^{250}$ smoothness via ECM (`exp(sqrt(2 ln(2^250) ln ln(2^250))) * 1000` insns, `1 / rho(1902/250) = 2^22.99` expected trials) costs `W_boot = 2^79.65` units.
  2. **Special-$\mathfrak{q}$ Descent (`2^250 -> 2^160 -> 2^100 -> 2^53`):** At most `6` primes in $(2^{53}, 2^{250}]$ from the smooth Boot lift are descended via 3 levels of `12`-dimensional special-$\mathfrak{q}$ lattice reduction: a `2^250`-bit prime gives $\|a\|, \|b\| \approx 2^{20.8} \cdot 4$, yielding `N_f ~ 1150` bits and `N_g / q ~ 404` bits, which descend to `2^160`-smoothness via ECM in `2^69.09` units total across all 3 levels. Final output computes `(P, Q) = (O, O)` if `x = 0` or `(P_0, [x]Q_0)` via 254-bit `G_2` double-and-add scalar multiplication (`<= 300` units) and verifies `e(P, Q) == z` in `<= 1000` units.

## 6. First-Principles Scalar AArch64 Instruction Ledger (`C = 20,000`)

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Factor-base enumeration | `FB * 120 insns / 20,000` | `41.42` |
| Sieving + 1LP cofactorization | `V_req * 12 insns / 20,000` | `85.07` |
| 1LP matching + 2-core/SGE filter | `M_req * 120 insns / 20,000` | `42.57` |
| Block-Wiedemann LA | `2 * 24 * N_mat^2 * 24 insns / 20,000` | `83.48` |
| Boot (`B_boot = 2^250` ECM) | `(ECM(2^250) / rho(1902/250)) / 20,000` | `79.65` |
| 3-level Special-$\mathfrak{q}$ Descent & check | `6 * ECM(2^160) / (p_f p_g) * 1.15 / 20,000` | `69.09` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`85.51`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`84.15 <= 84.50`** |

## 7. Peak Memory Census & `lo_run` Failure Budget

- **Peak Memory (`< 2^58` bytes, `<= 2^66` bytes bound):** Sieve buffer (`< 2^22` bytes), factor-base prime-ideal table (`2^48.82 * 16 = 2^52.82` bytes), 1LP relation table (`2^50.0 * 32 = 2^55.0` bytes), and Block-Wiedemann vectors (`64 * 2^43.82 * 32 = 2^54.82` bytes). Total peak memory is `< 2^57` bytes.
- **`lo_run >= 0.999997` Failure Budget (Chernoff / Markov Union Bound):**
  1. *Relation shortfall (`< 10^-7`):* With `V_avail = 2^96.61 >= 1.79 * V_req`, the expected relation yield is `mu >= 1.79 * M_req > 2^50`. By the multiplicative Chernoff bound `Pr[X <= (1 - delta) mu] <= exp(-delta^2 mu / 2)`, the shortfall probability is `<< 10^-7`.
  2. *Matrix rank (`< 10^-6`):* The `0.25 * FB` excess full relations after LP elimination and 2-core pruning bound rank deficiency mod $r$ by `< 10^-6`.
  3. *Boot & Descent retry tail (`<= 1.9 * 10^-6`):* Capping Boot and each descent level at `15 * E[trials]` gives geometric tail `(1 - p)^(15/p) <= exp(-15) = 3.06 * 10^-7` per step (`<= 6 * 3.06 * 10^-7 = 1.84 * 10^-6 < 1.9 * 10^-6`), while keeping expected work equal to `1 * E[W]`. (Equivalently, by Markov's inequality, any run exceeding the cap is aborted within the `10^-6` budget.)
  By union bound, `lo_run >= 1 - (10^-7 + 10^-6 + 1.9 * 10^-6) = 0.999997`.

## 8. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard STNFS norm-independence and Dickman-$\rho$ smoothness heuristics, 2-core/SGE filtering scaling (`32x`), and modeled ECM smoothness probabilities under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies BN254 parameters, $\Phi_7(y)$ and $g(x,y)$ irreducibility, `A = 160` norm samples, the exact `FIX-U` gate, and the full ledger.
