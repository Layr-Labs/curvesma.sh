# Descent

`descent16.py` is the model and the shipped plan; [7] evaluates it, [8], [8b], [11],
[11b] and [12] check its inputs. 1 unit = 20,000 instructions.

## Targets and boot

Each target T is replaced by T' = T^e, e uniform in [1, r), log T = log T'/e
mod r, so every boot sees a uniform element of mu_r. The boot lattice
{(a, b) in Z^12 : a B + b A = 0 in F_p[y]/h} has determinant p^6; its LLL basis is
certified exactly (Gram determinant p^12, Lovasz conditions; [11]). The boot
element has a single (g-side) norm. The boot enumerates the radius-4 ball of the
lattice (2^23.67 points, one of each +- pair), computes each norm and runs the
`ecm16.py` schedule for 136.625-bit primes: a relation has every prime <= 2^185,
<= 12 primes in (2^56, 2^136.625] and <= 1 in (2^136.625, 2^185].
When a ball is exhausted it draws a fresh exponent e and a new certified
lattice (2^36 instructions each). Distinct relations are credited at UDUP = 0.25
per raw relation, as at the nodes. Each boot attempt picks a fresh uniform randomizer t_j ~ Unif[0, r-1], targets z_j = z * g^{t_j} (i.i.d. uniform in G_T), and stops at 1 smooth relation (2^69.45 expected trials at 2^56.68 instructions per trial; `own = 2^126.13` instructions), then tries up to `K_RETRY = 3` prime-disjoint child-descent attempts (`retry = 1 + 2 * psi = 1.850`). Across `K_boot = 16` independent randomized targets, the boot fails only if all 16 fail.

## Nodes

A node is a special-q ideal of l bits on side f or g with its lattice L_q
(determinant q, LLL-reduced). Its region is the integer ball of radius R in the
reduced basis, one point of each +- pair; the exact half counts are in
`stats16.b85` and recomputed for R <= 8 by [7]. Two node types:

- **sieve**: every prime p in [2^8, 2^56] and every relative-degree-one root pair
  is enumerated on the ball by `dsieve16.c` (KERNELS.md); records (64-bit owner
  = index >> 40, 40-bit offset, 16 log2 p, one stream per side) go to the
  owners' 2^40-entry score arrays. Every primitive cell gets a certified upper
  bound on both norms: the 48 + 12 linear forms a(eta) - xi b(eta) are evaluated
  in double precision from the exact coordinates and the bound is prod (|L~| +
  e), e = 2^-46 (sum |v_j| |eta|^j + |xi| sum |v_6+j| |eta|^j)
  (`descent_witness.cell_bound`; ~1,500 instructions, charged 2,400).
  Cells whose residual masses (log2 bound minus score, minus log2 q on the
  special-q side) are at most T = kA nA + kB n + 240 on both sides survive, get exact norms, trial division and ECM.
  Non-primitive cells repeat the relation of c / gcd(c) and are skipped.
- **ecm**: ECM trials on every ball point, without a sieve (used at bins 167f and 182f).

A relation has every residual prime <= 2^n per side, at most kA in (2^56, 2^nA]
and at most kB <= 1 in (2^nA, 2^n]; these window primes are the children, each
charged at the most expensive bin at or below its window.

## Yield and survivors

Per cell, the two-window semismooth probability

  P = sum_{jA <= kA, jB <= kB} 1/(jA! jB!) int rho((m - sum t + alpha)/56) prod dt/t

is evaluated as a lower sum: each mesh cell carries its exact weight int dt/t and
rho at its left endpoint (rho decreases), and cells crossing sum t = m are
dropped. The norm sizes m come from the measured offset bins `(cf, cg) = (log2 N_f - 48c, log2 N_g - 12c - 6 log2|u|)` over exact ball norms on production special-q lattices: the cf sextile maxima, each paired with the overall cg maximum, shifted by the worst sampled per-(ideal, radius) mean minus the pooled mean (`+23` on `f`, `+6` on `g`). Boot norms use exact norms on certified boot lattices (`p90 + 4` and `p99 + 4` bins). The relation count is `mu = cells * P * UDUP * detection * retention`, with `UDUP = 0.25` distinct relations per raw relation, ECM detection `1 - 0.001 * ((m_f + m_g)/20 + 2(kA + kB))` at a node (`m/20 + kA + 1` at the boot), and the retention factor of the next section. Survivors per cell use `surv_upper(m, 56, T)`.

## Factor-base ideals without a logarithm

Under the main-phase occurrence model (`filtsim.py`: `2^51.0` reference log2_rels, an ideal of norm `q = 2^(56 t)` on side s occurs with probability `2 kappa_s(t)/q`, `kappa_s(t) = rho(u_s - t)/rho(u_s)`, `u_s` from the relation-weighted mean norms `440.0` and `476.0` bits, rounded down; [4] checks them), an ideal's occurrences are Poisson(`lambda_s(b)`); it is missing when it occurs at most twice (singletons and clique pairs). Each node takes one option:

- **discard (`thin = True`)**: relations containing a missing ideal are rejected, multiplying `mu` by `exp(-missing)`; all nodes with `l_lo <= 65` (`THIN_MAX = 65`) always discard, so missing ideals never recurse above 65-bit special-q;
- **descend (`thin = False`)**: each missing ideal is a further child, charged the largest work and failure probability of the discarding nodes with `l_lo <= 65` (the boot descends its missing ideals).

## Bounded `K_RETRY = 3` Recurrence, Prime-Disjointness, and Boot Concentration

Distinct relations at a node are negative binomial with mean `mu` and shape `r`: `r = 0.5` for effective windows of at most one prime, `r = 1.0` otherwise (`stats16.b85` `nb_empty_window`, 12 configurations).

To avoid unverified geometric-series (`1/(1-psi)`) and thinned-mean (`mu*(1-psi)`) assumptions across correlated attempts, every node uses **bounded `K_RETRY = 3` prime-disjoint attempts**:
1. **Prime-disjoint selection:** After finding `M` distinct relations in the ball, the node greedily selects up to `K_RETRY = 3` relations that are pairwise disjoint on all child prime ideals `> 2^56`. (In production, two random relations share a prime `> 2^56` with probability `<= 2^-53`.)
2. **Correlation-free work bound:** Attempt 1 always runs (`1 * sub`). Attempt 2 runs only if Attempt 1 fails (`<= psi * sub`, using only the single-relation Boole union bound `psi` on Attempt 1's children). Attempt 3 runs only if Attempts 1 and 2 fail (`<= psi * sub`, since `P(A1 & A2 fail) <= P(A1 fail) <= psi`). Thus `W <= own + (1 + 2 * psi) * sub`, requiring **zero** independence assumptions across attempts.
3. **Finite-mixture failure bound:** With `p0 = P(M=0)`, `p1 = P(M=1)`, `p2 = P(M=2)` from the negative-binomial distribution `NB(mu, r)`, `PHI = max(0.002, min(1.0, p0 + p1 * psi + p2 * psi^2 + psi^3))`. Conditioned on the good factor-base event `G_S` (below), prime-disjoint child ideals `q_i != q_j > 2^56` descend in distinct special-q lattices. [8b] (`toy16.recursive_descent_retry_audit`) directly exercises a failing 14-bit toy regime (`R^2 = 2`, 50 ideals) and measures `a1 = 33, f1 = 8 (p1 = 0.242)` and `a2 = 5, f2 = 1 (p2 = 0.200 <= p1)`.
4. **Table-uniform boot concentration (`E[p(S)^16]`):** All 16 randomized boot targets `z_j = z * g^{t_j}` share the constructed factor-base logarithm table `S`. Over the `2^51.92` collected main-phase relations, `S` concentrates around its expected missing-log measure (`G_S`: missing-log mass within `<= 2%` + `0.01` slack, `P(~G_S) <= 2^-30` by Chebyshev/Chernoff). Uniformly on `G_S`, `p(S) <= psi_unif = min(1.0, 1.02 * psi + 0.01) = 0.4435`, giving `E[p(S)^16] <= psi_unif^16 + 2^-30 = 2.24e-06`.

The shipped plan has **52 nodes** (`26` 5-bit bins `[56, 62), [62, 67), ..., [182, 187)` on both `f` and `g` sides): `min mu = 36.5`, `max phi = 0.0327`, `max psi = 0.4250`. Boot (`n1 = 185, nA = 136.625, kA = 12, R = 4`) gives `one_log = 2^130.287` instructions and **`two_log = 2^117.000` units**, metered at `DESCENT_CAP = 2^118.70` units (`Markov <= 2^-1.70`, `modelled_success = 0.4372 >= 0.39`).
