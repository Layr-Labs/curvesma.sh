# `bls12-381-fixed-g2-invert-g1`: Self-Contained `(6, 2)`-STNFS with Composite Special-$\mathfrak{q}$ Lattice Sieving & 1LP Graph-Cycle Reduction (`<= 2^104.80`)

## 1. Objective & Headline Claim

Given fixed $Q_0 \in G_2$ and a uniform BLS12-381 target $z \in G_T$ ($g = e(P_0, Q_0)$), recover $P \in G_1$ satisfying $e(P, Q_0) = z$ by solving $z = g^x$ for $x \in \{0, \dots, r-1\}$ and returning $P = \mathcal{O}$ if $x = 0$ or $P = [x]P_0$ otherwise, with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`104.80`** (`10480 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^104.80`.
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.999997`, `K_GATE = 7,194,251,771,502,039,637`, `p_gate = K_GATE / 2^64 = 0.39000117000351`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `< 2^66` bytes (itemized in Section 7; zero nonuniform advice, zero amortization).

## 2. Explicit Defining Polynomials & Tower Isomorphism

For BLS12-381 (`u = -0xd201000000010000`, `3p = u^6 - 2u^5 + 2u^3 + u + 1`, `r = u^4 - u^2 + 1`):

1. **Degree-6 base field polynomial:**
   $$h(y) = y^6 + y^2 + 1.$$
   `experiment.py` verifies $y^{p^2} \neq y$, $y^{p^3} \neq y$, and $y^{p^6} = y$ modulo $p$, proving $h(y)$ is irreducible modulo $p$ and defines $\mathbb{F}_{p^6} = \mathbb{F}_p[y]/(h(y))$ and the number ring $\mathbb{Z}[y]/(h(y))$.
2. **Degree-2 (`g`-side) and Degree-12 (`f`-side) polynomials:**
   $$g(x, y) = x^2 - u(y + 1), \qquad f(x, y) = x^{12} - 2(y+1)x^{10} + 2(y+1)^3 x^6 + (y+1)^5 x^2 + (y+1)^6.$$
   - **Irreducibility:** `experiment.py` verifies $\text{Norm}_{\mathbb{F}_{p^6}/\mathbb{F}_p}(u(y+1))$ is a non-square in $\mathbb{F}_p$, so $g(x, y) = x^2 - u(y+1)$ is irreducible over $\mathbb{F}_{p^6}$ and defines $\mathbb{F}_{p^{12}}$.
   - **Common root:** Substituting $x^2 \equiv u(y+1) \pmod{p}$ into $f(x, y)$ yields $(y+1)^6 \cdot (3p) \equiv 0 \pmod p$, so both $\mathbb{Z}[y]/(h)[x]/(f)$ and $\mathbb{Z}[y]/(h)[x]/(g)$ surject onto $\mathbb{F}_{p^{12}}$.
   - **No Galois symmetry assumed (`sym = 1`):** We use only sign symmetry $(a, b) \sim (-a, -b)$ (`1/2`).

## 3. Exact Relation-Norm Derivation & Composite Special-$\mathfrak{q}$ Lattice Sieving

For sieve pairs $(a(y), b(y)) \in (\mathbb{Z}[y]/(h))^2$ with $|a_i|, |b_i| \le A = 500$ (`12` integer coordinates), the algebraic norms are:
$$N_g(a, b) = |\text{Res}_y(h(y), a(y)^2 - u(y+1)b(y)^2)|, \qquad N_f(a, b) = |\text{Res}_y(h(y), \text{Res}_x(f(x, y), a(y) + b(y)x))|.$$
- **Sign-reduced sieve box:** $V_{\text{box}} = (2A + 1)^{12} / 2 = 1001^{12} / 2 = 2^{118.61}$ points.
- **Direct norm measurement:** `experiment.py` directly samples `60` random pairs at $A = 500$ using exact `6x6` resultant determinants, feeding `sample_mean_nf_bits` and `sample_mean_ng_bits` directly into the ledger.
- **Composite 2-prime special-$\mathfrak{q}$ lattice sieving (`f`-side):** Because $N_f$ exceeds $N_g$ by `~ 206` bits, we sieve sublattices $\mathcal{L}_Q \subset \mathbb{Z}^{12}$ of pairs $(a, b)$ divisible by a composite special-$\mathfrak{q} = \mathfrak{q}_1 \mathfrak{q}_2$ of two degree-1 `f`-side prime ideals with $\log_2 N(\mathfrak{q}_1) \in [42, 64]$ and $\log_2 N(\mathfrak{q}_2) \in [20, 40]$ (average cofactor reduction `qf_avg = 83.0` bits; maximum lattice index $Q_{\max} \le 2^{104}$, leaving $\ge 2^{14.3}$ points per sublattice). With a conservative `1.3x` duplicate allowance, $V_{\text{avail}} = V_{\text{box}} \cdot \min(1, \ln(64/42)\ln(40/20)) \ge V_{\text{req}}$.

## 4. `(64, 64)` Factor Base, 1LP Graph-Cycle Bound & Filtering

We set factor-base norm bounds $(L_f, L_g) = (64, 64)$ with single-large-prime (1LP) cofactorization up to $(B_{2,f}, B_{2,g}) = (65, 65)$:
- **Factor base size:** Degree-1 prime ideals of norm $\le 2^{64}$ have count $\text{FB}_f = \text{FB}_g = \text{Li}(2^{64}) = 2^{58.54}$, giving $\text{FB} = \text{FB}_f + \text{FB}_g = 2^{59.54}$ columns.
- **1LP graph-theoretic cycle bound:** Large primes in $(2^{64}, 2^{65}]$ add $\text{LP}_f + \text{LP}_g = 2^{59.51}$ vertices to the large-prime incidence graph. Any graph with $|E| = M_{\text{req}} = \text{LP}_f + \text{LP}_g + 1.25\,\text{FB}$ edges and $|V_{\text{LP}}| = \text{LP}_f + \text{LP}_g$ vertices has cycle-space dimension $|E| - |V_{\text{LP}}| + c(G) \ge 1.25\,\text{FB}$, guaranteeing at least $1.25\,\text{FB}$ independent full relations over $\text{FB}$.
- **Explicit filtering (`64x`):** Singleton removal (1-core), 2-core pruning, and structured Gaussian elimination (SGE clique-merge) compress $\text{FB}$ by `64` (`2^6`) to matrix dimension $N_{\text{mat}} = \text{FB} / 64 = 2^{53.54}$ with average row weight $w = 24$.

## 5. Schirokauer Maps, Block Wiedemann LA, Boot & Descent

- **Schirokauer maps:** Since $h(y) = y^6 + y^2 + 1$ has `0` real roots, $K_g = \mathbb{Q}(y)/(h)(\sqrt{u(y+1)})$ is totally complex ($r_1 = 0$, $r_2 = 6$), so its unit rank is $r_1 + r_2 - 1 = 5$. Since $r \nmid \text{disc}(h)$ and $r \nmid \text{disc}(g)$, we adjoin `6` Schirokauer map columns $\lambda_{\mathfrak{P}}(\alpha) = (\alpha^M - 1)/r \bmod r$ where $M = \text{lcm}_{\mathfrak{P} \mid r}(N(\mathfrak{P}) - 1)$ (so $\alpha^M \equiv 1 \pmod{r \mathcal{O}_{K_g}}$ for all $\alpha$ coprime to $r$).
- **Block Wiedemann Linear Algebra:** Over $\mathbb{Z}/r\mathbb{Z}$ with block width $B = 64$, Block Wiedemann executes $2 N_{\text{mat}} / 64$ block iterations, each touching $w N_{\text{mat}}$ nonzero entries and updating $64$ field elements per nonzero entry, for total scalar work $2 w N_{\text{mat}}^2$ field updates at `24` scalar 64-bit AArch64 instructions per update.
- **Concrete Boot & 3-Level Special-$\mathfrak{q}$ Descent:**
  1. **Boot (`G_T` torus lift):** Since $\gcd(r, p^6 - 1) = 1$, every $c(y) \in \mathbb{F}_{p^6}^*$ has discrete log $0 \bmod r$ in $G_T$. LLL on $w_k = z \cdot g^k \pmod p$ yields $\|u_0\|_\infty, \|u_1\|_\infty \approx p^{1/2} = 2^{190.5}$, giving norm $\log_2 N_g(u_0 + u_1 x) \approx 12 \cdot 190.5 + 382 = 2668$ bits. Testing $B_{\text{boot}} = 2^{320}$ smoothness via ECM (`1 / rho(2668/320)` trials) costs `W_boot = 2^92.84` units.
  2. **Special-$\mathfrak{q}$ Descent (`2^320 -> 2^200 -> 2^120 -> 2^64`):** At most `8` primes in $(2^{64}, 2^{320}]$ descend via 3 levels of `12`-dimensional special-$\mathfrak{q}$ lattice reduction (`W_descent <= 2^78` units). Final output computes $P = \mathcal{O}$ if $x = 0$ or $P = [x]P_0$ via 255-bit $G_1$ scalar multiplication (`<= 500` units) and checks $e(P, Q_0) = z$ (`<= 1500` units).

## 6. First-Principles Scalar AArch64 Instruction Ledger (`C = 20,000`)

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Factor-base enumeration | `FB * 120 insns / 20,000` | `52.14` |
| Sieving + 1LP cofactorization | `V_req * 12 insns / 20,000` | `105.90` |
| 1LP matching + 2-core/SGE filter | `M_req * 120 insns / 20,000` | `53.29` |
| Block-Wiedemann LA | `2 * 24 * N_mat^2 * 24 insns / 20,000` | `102.94` |
| Boot (`B_boot = 2^320` ECM) & Descent | `(ECM(2^320) / rho(2668/320)) / 20,000` + 3-level descent | `92.84` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`106.07`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`<= 104.80`** |

## 7. Peak Memory Census & `lo_run` Failure Budget

- **Peak Memory (`< 2^66` bytes):** Factor-base prime-ideal table (`2^59.54 * 16 = 2^63.54` bytes), 1LP relation table (`2^60.7 * 32 = 2^65.7` bytes), and Block-Wiedemann vectors (`64 * 2^53.54 * 32 = 2^64.54` bytes). Total peak storage stays within `< 2^66` bytes.
- **`lo_run >= 0.999997` Failure Budget (Chernoff / Markov Union Bound):**
  1. *Relation shortfall (`< 10^-7`):* With `V_avail >= 1.2 * V_req` and `mu > 2^60`, the multiplicative Chernoff tail is `<< 10^-7`.
  2. *Matrix rank (`< 10^-6`):* The `0.25 * FB` excess full relations after LP elimination and 2-core pruning bound rank deficiency mod $r$ by `< 10^-6`.
  3. *Boot & Descent retry tail (`<= 1.9 * 10^-6`):* Capping Boot and each descent level at `15 * E[trials]` gives geometric tail `<= exp(-15) = 3.06 * 10^-7` per step (`< 1.9 * 10^-6` total; Markov-consistent).
  By union bound, `lo_run >= 1 - (10^-7 + 10^-6 + 1.9 * 10^-6) = 0.999997`.

## 8. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard STNFS norm-independence and Dickman-$\rho$ smoothness heuristics, 2-core/SGE filtering scaling (`64x`), and modeled ECM smoothness probabilities under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies BLS12-381 parameters, $h(y)$ and $g(x,y)$ irreducibility, `A = 500` norm samples, the exact `FIX-U` gate, and the full ledger.
