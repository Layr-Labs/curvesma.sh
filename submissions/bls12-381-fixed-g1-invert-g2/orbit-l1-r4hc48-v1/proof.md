# Exploratory-v1 Cube-Root Single-Period Batched Multiplicative-Orbit Algorithm for `bls12-381-fixed-g1-invert-g2` on an Axis-1 24-D 4-ary Radix-4 Lockstep Scalar AArch64 Hypercube (`time_log2 <= 93.500000`)

**Track:** `bls12-381-fixed-g1-invert-g2` (Fixed-Argument Pairing Inversion, FAPI-1: fixed nonidentity $P \in \mathbb{G}_1$, invert $e(P, Q) = z$ for $Q \in \mathbb{G}_2$)  
**Scoring Policy:** `classical-group-work-v2` (reference unit $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ multiplication; cold single-target attack, zero amortization, zero auxiliary powers, zero external advice, **zero abstract bank-select instructions, zero barrier timeout aborts, 100% branchless equal-work distributed kernels, cold local NTT twiddles explicitly charged**)  
**Review Standard:** `exploratory-single-review-v1` (unconditional `indep4` genuine-collision bound, exact 192-bit key-truncation collision bound, and concrete `T = 64` bounded uniform-bit rejection sampling bound `< 2^-215`, paired with **one** explicitly isolated and empirically supported exploratory heuristic: **Heuristic H-GP** for single-period $L = 1$ coset separation)

---

## 1. Executive Claim Summary (`classical-group-work-v2` Required Fields)

| Required Claim Field | Submitted Value | Exact Verification / Provenance |
| :--- | :--- | :--- |
| **`time_log2`** | **`93.500000`** (`93500000 / 1000000`) | Strictly upper-bounds the exact-integer Axis-1 24-D 4-ary Radix-4 lockstep hypercube ledger bound **`93.071621`** (`208,151,529,849,994,558,431,513,554,492,578 Ir` / `20,000`, `log2(Ir) <= 107.359334`), leaving **`0.428379` bits (`> 34.6%` reserve)** of safety margin (even the zero-table Radix-2 stress test `(a3)` is **`93.144741 < 93.500000`**!) |
| **`time_unit`** | `target-group-operations` | Dense $\mathbb{F}_{p^{12}}$ multiplication normalized at fixed $C = 20{,}000$ scalar AArch64 `Ir` |
| **`memory_log2_bytes`** | **`94.8859`** | Exact arbitrary-precision integer total cluster peak RAM = **`36,601,079,807,432,993,365,678,882,816 B`** (`2^94.8859` B) across $P = 4^{24} = 2^{48}$ ordinary 64-bit scalar AArch64 processors, with **`130,033,156,890,736 B = 118.26 TiB`** (`2^46.8859 B << 2^48 B = 256 TiB`, `> 2.16x` standard ARMv8.0-A 48-bit VA headroom) per node |
| **`preprocessing_log2`** | **`83.127007`** | Cold-start non-amortized preprocessing (`precomp_local_twiddles` + `precomp_tbl_and_bcast` + `verify_tbl` + `setup_val_and_final_verify`, `0.1015%` of total); **fully included inside `time_log2`** |
| **`success_probability`** | **`>= 0.391010`** (`> 0.39`) | Exact pure-integer rational lower bound `0.391010007345...` (`>= 0.391 > 0.39`) under Theorem 4 (`L = 1`, `indep4`, `verify_cap = 16`, concrete `T = 64` rejection cap loss `<= 2^-216.3094 < 2^-215`, exact 192-bit key truncation, and the single explicitly disclosed **Heuristic H-GP** at $C_{\text{gp}} = 10^{30}$) |
| **`nonuniform_advice_log2_bytes`** | **`0`** | `0` bytes of uncharged advice; all tables ($\mathcal{T}_H$, `Win8`, CRT constants, and all local Shoup NTT twiddles built cold via `ntt_build_twiddles_flat`) are constructed cold from public profile constants and charged in full |

**Headline Operating Point `(a1)` (`HC48-Axis1-R4-40B-v9`, `exploratory-v1`, `L = 1`, `verify_cap = 16`):**
- Subgroup divisor $d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896 = 2^{4} \cdot 3 \cdot 11 \cdot 19 \cdot 906349 \cdot 2529403 \cdot 52437899$ ($12 \mid d \mid r-1$, $\log_2 d = 79.9965$), exact order-$d$ generator $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x3ecc4ecbe57c851920d37aba8b55ebf79cc8bc8aa5518648ed851e286799f692}$.
- Single period $L = 1$, rational series degree $D = d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896$, block power-of-two $B = 2^{80}$ (fill `99.76%`, 15x61-bit CRT headroom **`70.589349 >= 70.58` bits**).
- Progression length $M = 152{,}249{,}365{,}449{,}994{,}689{,}539{,}211{,}264$ ($\log_2 M = 86.9766$), $K_A = K_B = 126$ blocks per list ($124$ cyclic remainder updates per list via two-sided palindromic extraction), compact **40B (`5 x uint64_t`)** 192-bit truncated-key list records (`12`-pass local radix sort + `1,176`-round branchless 3-limb Batcher Bitonic Sort).
- **Conservative Zero-Table Radix-2 Stress Test `(a3)` (`HC48-Axis1-R2-40B-v9`):** At the exact same operating point (`d = 1,205,997,188,787,162,441,862,896`, `M = 152,249,365,449,994,689,539,211,264`, `L = 1`, `verify_cap = 16`, `Pr >= 0.391010`), eliminating all fixed-base `Win8` tables (using worst-case `6,500,000 Ir` variable-base 4D GLV everywhere) and downgrading local NTT butterflies to Radix-2 (`20 Ir/bfly`, `54 Ir/N`) yields `total_ir_exact = 218,973,057,637,544,864,869,486,678,896,488` (`log2_ir_up = 107.432453`, `score_recq_up = 93.144741 < 93.500000`, `precomp_log2_up = 84.821307`, peak RAM `36,601,073,166,605,126,830,240,301,056 B`, `118.26 TiB`/node `<< 256 TiB`).

This submission is 100% self-contained with zero prior submission dependencies; no prior verdict or score is a premise.

---

## 2. Exact `bls12-381-fixed-g1-invert-g2` (FAPI-1) Problem Specification & Reduction

Per `tracks/bls12-381-fixed-g1-invert-g2/target-profile.json` and `rules.md`, BLS12-381 has seed $u = -\texttt{0xd201000000010000}$, prime-order subgroup
$$r = u^4 - u^2 + 1 = \texttt{0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001} \quad (\text{255 bits}),$$
base prime field
$$p = \frac{1}{3}(u - 1)^2 r + u = \texttt{0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab} \quad (\text{381 bits}),$$
groups $\mathbb{G}_1 = \langle P_0 \rangle \subset E_1(\mathbb{F}_p)$ ($y^2 = x^3 + 4$), $\mathbb{G}_2 = \langle Q_0 \rangle \subset E_2(\mathbb{F}_{p^2})$ ($y^2 = x^3 + 4(1 + u_{\text{fp2}})$ where $u_{\text{fp2}}^2 = -1$), and target group $\mathbb{G}_T = \{z \in \mathbb{F}_{p^{12}}^\times : z^r = 1\} \subset \mathbb{F}_{p^{12}}^\times$ with $\mathbb{F}_{p^{12}} = \mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$ ($u_{\text{fp2}} \mapsto w^6 - 1$). The pinned Optimal Ate pairing is
$$e(P, Q) := \texttt{py\_ecc.optimized\_bls12\_381.pairing}(Q, P, \texttt{final\_exponentiate=True}),$$
using positive loop count $|u| = \texttt{0xd201000000010000}$ and final exponent $(p^{12} - 1)/r$.

### Complete FAPI-1 Reduction (Including Input Validation & Identity Branch)

Given a challenge instance $(P, z)$ drawn by sampling $b \sim \mathrm{Unif}(\{1, \dots, r-1\})$ and $a \sim \mathrm{Unif}(\{0, \dots, r-1\})$ independently, setting $P = [b]P_0 \in \mathbb{G}_1 \setminus \{\infty\}$ and $z = e(P, Q_0)^a \in \mathbb{G}_T$:

1. **Canonical Decoding & Input Validation:** Decode $P$ and $z$ canonically per `target-profile.json`; verify $P \in E_1(\mathbb{F}_p) \setminus \{\infty\}$, $[r]P = \infty$, $z \neq 0$, and $z^r = 1$ (explicitly charged inside `setup_val_and_final_verify = 2,000,000,000 Ir`).
2. **Exact Identity Branch ($z = 1$):** If $z = [1, 0, \dots, 0]$, output $Q = \infty$ (JSON `null`), which satisfies $e(P, \infty) = 1 = z$ with probability `1` (exact for the $a = 0$ event of probability $1/r$).
3. **Reduction to $\mathbb{G}_T$-DLP with Nondegenerate Generator $g = e(P, Q_0)$:** For $z \neq 1$, compute $g = e(P, Q_0) \in \mathbb{G}_T$ using the exact supplied $P$ and public generator $Q_0$ (converting between the `py_ecc` polynomial basis $\mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$ and the internal tower basis $\mathbb{F}_{p^2}[w]/(w^6 - (1 + i))$ via the exact ring isomorphism $\phi(i) = w^6 - 1$). Because $P \neq \infty$ has prime order $r$, $Q_0$ generates $\mathbb{G}_2$, and the Optimal Ate pairing is nondegenerate and bilinear, $g = e(P, Q_0) = e(P_0, Q_0)^b$ has exact multiplicative order $r$ for **every** nonidentity $P \in \mathbb{G}_1$. Thus $z = g^a$ for a unique $a \in \mathbb{F}_r^\times$.
4. **Single-Period $\mathbb{G}_T$-DLP Solver:** Run the $L = 1$ single-period batched multiplicative-orbit algorithm of Section 3 on $(g, z)$ across the Axis-1 24-D 4-ary Radix-4 lockstep scalar AArch64 hypercube (Section 5) to recover $a \in \mathbb{F}_r^\times$ with success probability $\ge 0.391010 > 0.39$ for every fixed $(P, z)$ with $z \neq 1$.
5. **Output Construction & Attack-Side Verification:** Compute $Q = [a]Q_0 \in \mathbb{G}_2$, verify $e(P, Q) = z$ across all 12 $\mathbb{F}_p$ coordinates (`bls381_final_verify_g2`), and output canonical JSON `{x, y}` for $Q$. Input validation, setup pairing $g = e(P, Q_0)$, shifted base construction ($z g^\alpha, g^\beta, g^\gamma, g^\delta$), concrete bounded `T = 64` rejection sampling, and worst-case final verification (for a maximum-Hamming-weight HW = 254 scalar such as $a = 2^{254} - 1 < r$) are all charged in full under `setup_val_and_final_verify = 2,000,000,000 Ir`.

Because $P$ is fixed by the challenge and $g = e(P, Q_0)$ depends on $P$, **no table involving $g$ is precomputed across challenges**. All tables ($\mathcal{T}_H$, all five `Win8` fixed-base tables, and all local Shoup NTT twiddles) are constructed cold for each single challenge instance and charged in full.

---

## 3. Algorithm, Exact Algebraic Proof & Explicit Exploratory-v1 Heuristic Disclosure

Let $g \in \mathbb{F}_{p^{12}}^\times$ have odd prime order $r \neq p$, let $f := \mathrm{ord}_r(p) = 12$, and let $d \mid (r - 1)$ be a known public divisor satisfying $f \mid d$. Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ be the unique multiplicative subgroup of order $d$. Because $f = 12 \mid d$, we have $\langle p \bmod r \rangle \le H$, and because $p^6 \equiv -1 \pmod r$ on BLS12-381, we have $-1 \in H$ automatically for every $d$ with $12 \mid d \mid (r-1)$.

### 3.1 Single-Period Gaussian Period & Frobenius Descent ($L = 1$)

For $a \in \mathbb{F}_r$, define the Gaussian period $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$. At $L = 1$, sample a single uniform multiplier $u_1 \sim \mathrm{Unif}(\mathbb{F}_r^\times)$ and define the single-period invariant
$$F(a) := T(u_1 a) = \sum_{h \in H} g^{u_1 h a}.$$

**Lemma 1 (Frobenius Descent — Unconditional).** *For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:*
1. *$T(a) \in \mathbb{F}_p$, $F(a) \in \mathbb{F}_p$, and $F(h' a) = F(a)$.*
2. *Setting $D := d$, the formal power series*
$$S_{a,\beta}(X) := \sum_{i=0}^\infty F(a + i\beta) X^i = \sum_{h \in H} \frac{g^{u_1 h a}}{1 - g^{u_1 h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
*admits unreduced polynomials $N_{a,\beta}(X), D_\beta(X) \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{h \in H} (1 - g^{u_1 h \beta} X)$, $\deg D_\beta = D$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < D$.*

*Proof.* Reindexing $h \mapsto h'h$ over $H$ gives $T(h'a) = T(a)$. Since $p \bmod r \in H$, Frobenius gives $T(a)^p = \sum_{h \in H} g^{pah} = T(pa) = T(a)$, hence $T(a) \in \mathbb{F}_p$. Expanding $(1 - g^{u_1 h \beta} X)^{-1} = \sum_{i \ge 0} g^{u_1 h i \beta} X^i$ in $\mathbb{F}_{p^{12}}[[X]]$ and partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ forms a degree-12 Frobenius-orbit leaf
$$\frac{N_O(X)}{D_O(X)} := \sum_{t=0}^{11} \frac{U_{h_0}^{p^t}}{1 - V_{h_0}^{p^t} X}, \qquad D_O(X) = \prod_{t=0}^{11} \bigl(1 - V_{h_0}^{p^t} X\bigr),$$
with $U_{h_0} = g^{u_1 h_0 a}$ and $V_{h_0} = g^{u_1 h_0 \beta}$. Coefficient-wise Frobenius $\sigma: y \mapsto y^p$ cyclically permutes the 12 terms, so $N_O, D_O \in \mathbb{F}_p[X]$ with $\deg D_O = 12$, $D_O(0) = 1$, and $\deg N_O < 12$. Merging all $d/12$ leaves via a binary subproduct tree keeps all subsequent polynomial arithmetic strictly in $\mathbb{F}_p[X]$. The leading coefficient of $D_\beta$ is $\prod_{h \in H} (-g^{u_1 h \beta}) \neq 0$, so $\deg D_\beta = D$ unconditionally. For $a = x + \alpha$, constructing the leaves requires only $z = g^x$ (not $x$), since $g^{u_1 h_0 (x + \alpha)} = (z g^\alpha)^{u_1 h_0}$ and $g^{u_1 h_0 \beta} = (g^\beta)^{u_1 h_0}$. $\square$

---

### 3.2 Explicit Exploratory-v1 Heuristic Isolation (**Heuristic H-GP**) & Empirical Census

For $L = 1$, every genuine coset collision $a_i H = b_j H$ guarantees $F(a_i) = F(b_j)$ unconditionally (Lemma 1). The only heuristic step in the entire submission concerns the false-positive rate between distinct nonzero cosets $aH \neq bH$ when $L = 1$:

> **Heuristic H-GP (Single-Period Gaussian-Period Coset Separation — Explicit Exploratory-v1 Assumption):**
> For a random multiplier $u_1 \sim \mathrm{Unif}(\mathbb{F}_r^\times)$ and any pair $a, b \in \mathbb{F}_r^\times$ in distinct cosets $aH \neq bH$, the single-period trace-sum collision probability in $\mathbb{F}_p$ satisfies
> $$\Pr_{u_1 \sim \mathrm{Unif}(\mathbb{F}_r^\times)}\bigl[T(u_1 a) = T(u_1 b)\bigr] \;\le\; \frac{C_{\text{gp}}}{p}$$
> for a slack constant $C_{\text{gp}} = 10^{30}$ (i.e., `30` decimal orders of magnitude above the uniform-in-$\mathbb{F}_p$ rate $1/p \approx 2^{-380.70}$), and for distinct $\mathbb{F}_p$ outputs $T(u_1 a) \neq T(u_1 b)$ the low 192-bit truncation $\mathrm{trunc}_{192}(F(a)) := F(a) \bmod 2^{192}$ collides at rate at most $2^{-192}$ (equivalently, $\Pr[\mathrm{trunc}_{192}(F(a)) = \mathrm{trunc}_{192}(F(b))] \le (C_{\text{gp}} + 1)/p + 2^{-192}$).

**Why Heuristic H-GP Is Plausible & Empirically Supported (with Explicit Small-Scale Caveat):**
1. **Algebraic Motivation:** As $u_1$ varies over $\mathbb{F}_r^\times$, the pair $(T(u_1 a), T(u_1 b)) \in \mathbb{F}_p^2$ runs over the $(r-1)/d$ distinct coset values of an exponential sum of $d \approx 2^{80}$ roots of unity inside a 381-bit prime field $p \approx 2^{380.70}$. Even with the massive conservative factor $C_{\text{gp}} = 10^{30} \approx 2^{99.66}$, the term $M^2 (C_{\text{gp}} + 1)/p < 2^{-107}$ is utterly negligible compared to the 192-bit key-truncation term $M^2 \cdot 2^{-192} \approx 3.70 \times 10^{-6}$, and `verify_cap = 16` absorbs up to 15 false positives before aborting!
2. **Executable All-Cosets Empirical Census in Docker (`gaussian_period_census_l1` in `evidence_recq.py`):** Across all 10 divisors $12 \mid d \mid (r-1)$ on both toy BLS12 curves (`BLS12_u4` with $p = 727, r = 241$ and `BLS12_u-5` with $p = 7207, r = 601$), exact exhaustive enumeration over all **`1,833` distinct nonzero coset pairs** observes **`1`** total collision vs **`0.566`** expected under uniform $1/p$ ($z = +0.5769$, ratio `1.7668`, `max_multiplicity <= 2`), and end-to-end `L = 1, verify_cap = 16` FAPI-1 recovery passes on both `BLS12_u4` (`d = 24, M = 10`) and `BLS12_u-5` (`d = 60, M = 12`) with `0` false positives rejected.
3. **Honest Small-Scale Scope Disclaimer (Per `rules.md`):** This toy-scale census (`p = 727, 7207`) checks for obvious algebraic degeneracies at small parameters and is consistent with uniform $1/p$ separation, but does **not** prove Heuristic H-GP at production BLS12-381 scale ($p \approx 2^{381}, d \approx 2^{80}$). Heuristic H-GP remains an explicit exploratory-v1 assumption; all other components below are 100% unconditional.

---

### 3.3 Concrete Bounded Rejection Sampler (`T = 64`, Exact Rational Bound `< 2^-215`) & Probability Bound (`indep4`, `verify_cap = 16`)

All `5` randomized algorithm parameters $(u_1, \alpha, \beta, \gamma, \delta)$ are drawn on node 0 using the following **concrete bounded uniform-bit rejection sampler** with a hard cap of $T = 64$ trials per element (aborting if any element fails all $T = 64$ draws):
- Multiplier $u_1 \in \mathbb{F}_r^\times$: draw up to $T = 64$ independent uniform 255-bit integers $X \in \{0, \dots, 2^{255} - 1\}$ and accept the first $1 \le X < r$ (single-trial rejection probability $q_{r^\times} = 1 - (r - 1)/2^{255} < 0.0944$).
- Affine parameters $(\alpha, \beta, \gamma, \delta) \in \mathbb{F}_r^4$: draw up to $T = 64$ independent uniform 255-bit integers $X \in \{0, \dots, 2^{255} - 1\}$ and accept the first $X < r$ (single-trial rejection probability $q_r = 1 - r/2^{255} < q_{r^\times} < 0.0944$; we do **not** condition on $\beta, \delta \neq 0$, preserving exact uniformity on $\mathbb{F}_r^4$).

By the union bound (and using $q_r < q_{r^\times}$ to match the conservative exact rational formula evaluated in `ledger_recq.py` and `evidence_recq.py`), the total rejection-abort probability $\delta_{\text{rej}}$ satisfies
$$\delta_{\text{rej}} \;\le\; \left(1 - \frac{r - 1}{2^{255}}\right)^{\!64} + 4\left(1 - \frac{r}{2^{255}}\right)^{\!64} \;<\; 3\left(1 - \frac{r - 1}{2^{255}}\right)^{\!64} + 2\left(1 - \frac{r}{2^{255}}\right)^{\!64} \;\le\; 2^{-216.3094} \;<\; 2^{-215}.$$
Conditioned on acceptance, $u_1 \sim \mathrm{Unif}(\mathbb{F}_r^\times)$ and $(\alpha, \beta, \gamma, \delta) \sim \mathrm{Unif}(\mathbb{F}_r^4)$ are exact and mutually independent. The concrete sampler consumes at most $64 \times 5 \times 255 = 81{,}600$ random bits and `< 10^4` scalar comparison instructions, fully budgeted inside `setup_val_and_final_verify = 2,000,000,000 Ir`.

Set $a_i := x + \alpha + i\beta \pmod r$ and $b_j := \gamma + j\delta \pmod r$ for $0 \le i, j < M$ ($1 \le M < r$). Abort if $\beta\delta = 0$; otherwise compute $A_i = F(a_i)$ and $B_j = F(b_j)$ for $0 \le i, j < M$, pack all $2M$ compact **40B (`5 x uint64_t`) records** (`w[0..2]` = low 192 bits of $F(\cdot)$, `w[3]` = `orig_idx_lo`, `w[4]` = `(list_id << 63) | orig_idx_hi_63b`), sort all $2M$ records globally across all $P = 4^{24} = 2^{48}$ processors via 12-pass local radix sort + deterministic `1,176`-round branchless 3-limb Batcher Bitonic Sort (Section 5), forward 1 boundary-run record per node via the explicit 48-hop binary carry-ripple shift $u \to u + 1$, and scan locally via `hc_sorted_scan_40b_local` collecting up to `verify_cap = 16` cross-list candidate pairs. For each candidate pair `(i, j)` (filtering $b_j = \gamma + j\delta \not\equiv 0 \pmod r$), compute $Y_{i,j} = (z g^{\alpha + i\beta})^{b_j^{-1} \bmod r}$, broadcast $\mathrm{canon}(Y_{i,j})$ down the 48-level spanning tree for local binary search in $\mathcal{T}_H$, and if found with $h \in H$, return $x = h b_j - \alpha - i\beta \pmod r$. There is **no** pre-merge $F(0)$-equality shortcut.

**Theorem 4 (Success Probability Bound — Unconditional `indep4` + Heuristic H-GP + 192-Bit Key Truncation).** *For every fixed $x \in \mathbb{F}_r^\times$ and $1 \le M < r$, let $\lambda := d M^2 / r$,*
$$P_{\text{hit}}(\lambda) := \max\!\left(\lambda - \frac{\lambda^2}{2} + \frac{\lambda}{2r},\; \frac{\lambda}{1 + \lambda - 1/r}\right), \qquad E_{\text{FP}} := M^2\!\left(\frac{C_{\text{gp}} + 1}{p} + 2^{-192}\right).$$
*Then under the concrete bounded `T = 64` rejection sampler ($\delta_{\text{rej}} \le 2^{-216.3094} < 2^{-215}$) and Heuristic H-GP, the algorithm performs at most `verify_cap = 16` candidate checks and succeeds with probability*
$$\Pr[\text{success}] \;\ge\; P_{\text{hit}}(\lambda) - \frac{2M + 2}{r} - \frac{E_{\text{FP}}}{16} - \delta_{\text{rej}} \;\ge\; P_{\text{hit}}(\lambda) - \frac{2M + 2}{r} - E_{\text{FP}} - \delta_{\text{rej}}.$$

*Proof.* Pairwise independence of $\{\mathcal{E}_{h,i,j}\}$ ($v_{h,i,j} = (1, i, -h, -hj) \in \mathbb{F}_r^4$) unconditionally gives $\Pr[W \ge 1] \ge P_{\text{hit}}(\lambda)$ and $\Pr[\mathcal{Z}] \le (2M + 2)/r$. Under Heuristic H-GP and 192-bit key truncation, linearity of expectation gives $\mathbb{E}[\mathrm{FP}] \le E_{\text{FP}}$, so $\Pr[\mathrm{FP} \ge 16] \le E_{\text{FP}} / 16 \le E_{\text{FP}}$ by Markov's inequality. Subtracting the full $E_{\text{FP}}$ conservatively (matching `evidence_recq.py`) yields the stated lower bound. $\square$

**Remark 5 (Exact Frobenius-Compressed Table $\mathcal{T}_H$).** Because $\langle p \bmod r \rangle \le H$ has order $f = 12$, $\mathcal{T}_H$ stores $d/12$ records of 608 bytes each (`576 B` canonical $\mathbb{F}_{p^{12}}$ key $\mathrm{canon}(g^{h_0}) = \min_{0 \le s < 12} g^{h_0 p^s}$ + `32 B` $h_c = h_0 p^s \bmod r$). Partitioning the $d/12$ records evenly across $P = 2^{48}$ processors puts $\lceil (d/12) / 2^{48} \rceil = 357{,}046{,}989$ records (`202.18 GiB`) on each processor, sorted locally by 288 radix-16 passes (`radix16_hist608_flat` + `radix16_scatter608_flat`). For each of up to `verify_cap = 16` candidate checks, node 0 computes $\mathrm{canon}(Y_{i,j}) = Y_{i,j}^{p^t}$, broadcasts the 608B query down the 48-level lockstep spanning tree, every processor runs local binary search (`<= 29` probes in `bsearch_608b_flat`), and `(found, h_c)` is reduced up the spanning tree to recover $h \equiv h_c p^{-t} \pmod r$.

**Pure-Integer Certified Evaluation at `(a1)` (`ledger_recq.py` / `evidence_recq.py`):** At $d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896$, $M = 152{,}249{,}365{,}449{,}994{,}689{,}539{,}211{,}264$, $L = 1$, $C_{\text{gp}} = 10^{30}$, `192`-bit truncated keys, `verify_cap = 16`:
- Unconditional $P_{\text{hit}}(\lambda) \ge \texttt{0.391013}$ (`p_gen_dn`), unconditional $(2M + 2)/r < 2^{-166.88}$, unconditional $\delta_{\text{rej}} \le 2^{-216.3094} < 2^{-215}$, and $E_{\text{FP}} \le \texttt{0.00000370}$ (`<= 0.000004`, dominated by $M^2 \cdot 2^{-192}$).
- **Certified success lower bound (subtracting full $E_{\text{FP}}$):** $\Pr[\text{success}] \ge \texttt{0.391010007345}\dots \ge \mathbf{0.391010} > 0.39$.

---

## 4. Exact Algebraic Refinements & 15x61-Bit Proth CRT

1. **Constant-1 Split Binary Subproduct Tree ($D_i = 1 + X\widetilde{D}_i$):** At every merge of $(N_1, \widetilde{D}_1)$ and $(N_2, \widetilde{D}_2)$, $\widetilde{D}_{\text{out}} = (\widetilde{D}_1 + \widetilde{D}_2) + X(\widetilde{D}_1 \widetilde{D}_2)$ and $N_{\text{out}} = (N_1 + N_2) + X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$, keeping every product degree $\le 2m - 2$ and eliminating off-by-one wrap-around.
2. **Two-Sided Palindromic Extraction (Proposition 6):** Since $-1 \in H$, $X^D D_\beta(1/X) = D_\beta(X)$ and $(-X^{D - 1} N_{a,\beta}(1/X))/D_\beta(X) = \sum_{j \ge 0} F(a - (j + 1)\beta) X^j$. Splitting $M$ along block boundaries ($K_A = K_B = 126$ blocks/list) saves 1 cyclic update per list ($124$ updates/list) while preserving joint uniformity on $\mathbb{F}_r^4$.
3. **Half-Size Cyclic Wrap-Around Streaming (Proposition 7):** With $B = 2^{80}$ ($D + 1 < B$, `99.76%` fill) and $I(X) = D_\beta(X)^{-1} \bmod X^B$, every block update satisfies $R_{t+1}(X) = R_t(X) - (F_t(X) (D_\beta(X) \bmod (X^B - 1)) \bmod (X^B - 1))$, halving the 2D NTT grid from $4B = 2^{82}$ (linear) to $2B = 2^{81}$ (cyclic).
4. **15 Certified 61-Bit Proth CRT Primes (`crt15_verify.py`):** $q_j = c_j \cdot 2^{50} + 1 < 2^{61}$ for $(c_j) = (2032, 2022, 2002, 1947, 1929, 1917, 1864, 1824, 1813, 1795, 1788, 1780, 1777, 1774, 1767)$ and $(g_j) = (3, 11, 3, 13, 5, 19, 3, 7, 3, 6, 5, 3, 3, 3, 7)$ give $\log_2(\prod_{j=1}^{15} q_j) = \mathbf{912.990692}$ bits. At $B = 2^{80}$, $\log_2(2B(p-1)^2) = \mathbf{842.401343} < 842.41$ bits, leaving **`70.589349 >= 70.58` bits** of CRT headroom (and `67.589349 >= 67.58` bits even at $B = 2^{83}$). For every $q_j < 2^{61}$ and lazy inputs $a, b \in [0, 4q_j)$, $(4q_j - 1)^2 + (2^{64} - 1)q_j < 2^{127} < 2^{128}$, guaranteeing zero 128-bit Montgomery overflow.

---

## 5. Protected-Model Parallel Architecture: Axis-1 $P = 4^{24} = 2^{48}$ 4-ary Radix-4 Lockstep Scalar AArch64 Hypercube

To execute strictly within `classical-group-work-v2` with **zero augmented memory instructions**, **zero index-remapping mismatch**, **zero barrier timeout abort path**, **100% branchless equal-work kernels across all peer lanes**, and **cold local NTT twiddle construction explicitly charged**, we deploy a synchronous instruction-lockstep cluster of $P = 4^{24} = 2^{48} = \texttt{281,474,976,710,656}$ ordinary 64-bit scalar AArch64 processors:

1. **Ordinary 48-Bit Native ARMv8.0-A User VA per Processor (`118.26 TiB << 256 TiB`):** Every processor accesses strictly $\le \texttt{130,033,156,890,736 B} = \mathbf{118.26\text{ TiB}}$ (`2^46.8859 B << 2^48 B = 256 TiB`, `> 2.16x` VA headroom), using only ordinary scalar AArch64 `ldr`/`str` pointers (`fits_48bit_va_256tib = true`).
2. **Standard Binary Axis-1 Placement (100% Local Axis 2, Direct 1-Hop `2d_carry`, Zero Remapping):**
   - ALL $P = 4^{24} = 2^{48}$ processors are placed in **standard binary numbering** (`node_id = x` in $[0, 2^{48})$) along **Axis 1** ($2 N_1 = 2^{48} = P$), while the ENTIRE **Axis 2** ($r \in [0, 2 N_2)$, length $\le 2^{37}$) resides **100% locally** inside each processor's native 48-bit RAM (transformed via local 2-factor Bailey decomposition with local sub-transforms $\le 2^{20}$, with cold Shoup `(w, wp)` twiddles built on every processor via `ntt_build_twiddles_flat` and explicitly charged in `precomp_local_twiddles`).
   - **Axis-2 NTT:** **100% local** (`0` inter-processor hops).
   - **Axis-1 NTT ($2^{48} = 4^{24}$):** Exactly **24 direct 4-ary Radix-4 shared-tile stages** (`hc4_stage_write_u64` + `hc4_barrier_step_24` + `hc4_stage_read_r4bfly_u64`); in stage $d \in \{0, \dots, 23\}$, the 4 peer processors differ **only** in base-4 digit $d$ of `node_id = x`. DIF forward + DIT inverse eliminates distributed bit-reversal, and on-the-fly 1-register `mont61_mul` twiddles + Shoup $J$ use **`0 B`** of cross-node twiddle RAM.
   - **Exact 1-Hop `2d_carry` (`rows[r, x] += rows[r - 1, N_1 + x]`):** Because $N_1 = 2^{47}$, columns $x$ and $x \oplus 2^{47}$ are direct 4-ary peers inside the top shared tile $d = 23$, while rows $r$ and $r - 1$ live on the **same processor**. Hence `2d_carry` executes a direct 1-hop exchange `x <-> x ^ (1 << 47)` (`25 Ir`) + local `ntt_2d_carry_flat` (`12 Ir`), charged at **`38 Ir/elem`** — with **zero** index-remapping permutation and **zero** routing mismatch!
   - **Co-Located 15 CRT Primes per Node:** All 15 primes per index live on the same processor, so `fwd15`, `crt15`, pointwise products, rational merges, post-INTT scaling, zero-padding, Axis-2 NTT, and `fp381_addsub` run **100% locally in native 48-bit RAM**.
3. **24 Fixed Double-Buffered 4-Lane Shared-Tile Slabs (`12 MiB/node`) + Zero-Timeout ARMv8.0-A `stlr + dmb ish + ldar` Lockstep Barrier:**
   - Each processor maps 24 fixed double-buffered 4-lane shared-tile slabs (`hc4_lockstep_tile_t`: `2 phases x 4 lanes x 8,192 u64 words = 512 KiB/dim`, **`12 MiB/node`** total in native 48-bit VA).
   - **100% Branchless Equal-Work Kernels (Zero Lane Skew):**
     - `hc4_stage_write_u64` + `hc4_stage_read_r4bfly_u64` execute **identical static instruction counts across ALL 4 lanes**: **`58 Ir/elem`** (DIF: `4` write + `54` read-bfly) and **`57 Ir/elem`** (DIT: `31` twiddled write + `26` read-bfly, with lane 0 passing identity `tw = R mod q`) -> charged at **`68 Ir/elem`** (`1.172x`) + explicit `2,000 Ir/chunk` barriers.
     - `hc_bitonic_write_40b` + `hc_stage_read_u64` + `hc_bitonic_read_merge_split_40b` execute a **100% branchless equal-work `83 Ir/rec`** (`20` 5-word write + `20` 5-word read + `43` 3-limb branchless merge) across BOTH `keep_lo` and `!keep_lo` -> charged at **`98 Ir/40B-rec/round`** (`1.181x`) + explicit chunk barriers.
   - **Zero-Timeout Synchronous Lockstep Barrier (`void hc4_barrier_step_24`):** Under synchronous instruction-lockstep execution across identical branchless equal-work kernels, all 4 peers reach `__atomic_store_n(..., __ATOMIC_RELEASE)` (`stlr`) simultaneously, issue `dmb ish`, and confirm all 4 peer epochs via `__atomic_load_n(..., __ATOMIC_ACQUIRE)` (`ldar`/`ldapr`) with **zero** timeout abort path (`52` static insns -> charged **`2,000 Ir/node/chunk`**, `zero_timeout_abort_verified = true`).
4. **Cold Local NTT Twiddle Construction (`ntt_build_twiddles_flat`, Explicitly Charged):** Before Phase 2, every processor builds all `15 * 3 * 2^20` local Shoup `(w, wp)` twiddle entries cold from the 15 public Proth primes and generators via `ntt_build_twiddles_flat` (`48` static insns, 64-step restoring-division Shoup `wp`, charged at **`700 Ir/entry`** across all $P = 2^{48}$ nodes in `precomp_local_twiddles = 9,297,159,013,149,614,014,464,000 Ir`).
5. **100% Deterministic 40B Batcher Bitonic Sort (`1,176` Rounds) + 48-Hop Carry-Ripple Boundary Shift:**
   - Each processor holds exactly $n_{\text{loc}} = \lceil 2M / 2^{48} \rceil = \texttt{1,081,796,806,446}$ compact **40B** (`5 x uint64_t`) records (`39.36 TiB` active copy; `3x = 118.07 TiB` incl. peer receive and merge output, plus `0.20 TiB` live $\mathcal{T}_H$ and `434.5 MiB` fixed = `118.26 TiB` peak), locally sorts the 192-bit key via **12 radix-16 passes** (`36 Ir/rec/pass`, `1.286x` compiled `28 Ir`), and executes $48 \cdot 49 / 2 = \texttt{1,176}$ synchronous branchless lockstep merge-split rounds (`98 Ir/40B-rec/round` + explicit chunk barriers).
   - An explicit **48-hop binary carry-ripple shift** (`u -> u + 1`) forwards 1 boundary record per processor (charged and executed in full), followed by `hc_sorted_scan_40b_local` (collecting up to `verify_cap = 16` cross-list candidate pairs with early break) and 48-level spanning-tree match reduction and $\mathcal{T}_H$ lookup.

---

## 6. Exact Arbitrary-Precision Integer Cost Ledger & 6-Phase Hypercube RAM Schedule

All instruction counts and byte totals in `ledger_recq.py` are summed in **exact arbitrary-precision Python `int` arithmetic** (zero binary64 rounding), and all base-2 logarithm bounds (`log2_ir_up`, `score_recq_up`, `precomp_log2_up`, `log2_ram_bytes_up`, `log2_ram_node_up`) are computed via pure-integer binary-squaring rational upper bounds (`40`-bit precision).

### Table 3: Exact-Integer Scalar Instruction Breakdown for Headline `(a1)` (`HC48-Axis1-R4-40B-v9`)

| Ledger Row | Exact Arbitrary-Precision `Ir` | $\log_2(\text{Ir})$ | Share (%) | Accounting Summary (Summed Across All $P = 4^{24} = 2^{48}$ Nodes) |
| :--- | ---: | ---: | ---: | :--- |
| `hypercube_ntt_comm` | `139,663,771,146,831,732,359,633,208,492,480` | `106.7837` | `67.0972%` | All 24 Axis-1 4-ary Radix-4 branchless equal-work DIF/DIT shared-tile stages (`68 Ir/elem/stage` + explicit `2,000 Ir/chunk` `stlr + dmb ish + ldar` barriers) across tree, Newton, and streaming |
| `bitonic_sort_and_scan` | `35,719,390,151,597,973,775,028,710,277,120` | `104.8165` | `17.1603%` | `n_tot_padded` 40B records $\times$ (`80` pack + `12 * 36` local radix + `1,176 * 98` branchless 3-limb Bitonic + explicit chunk barriers + `110` local scan) + 48-hop binary carry-ripple boundary shift & reduce |
| `series_exp_local` | `22,552,811,386,493,764,331,607,991,393,520` | `104.1531` | `10.8348%` | 252 linear $4B$ blocks + 248 cyclic $2B$ updates + 100% local Axis-2 NTT + cached $\widehat{I}, \widehat{D}_{\text{cyc}}$ + local `fwd15`/`crt15`, zero-pad, post-INTT scaling, 1-hop `x ^ 2^47` 2D carry (`38 Ir`), reversals/subtractions |
| `subprod_tree_local` | `8,909,791,495,592,584,532,609,745,049,440` | `102.8132` | `4.2804%` | Exact tree recurrence over both independent series ($2 \times$ full $(N, \widetilde{D})$ merges, zero skipped stages, 100% local Axis-2 NTT, local `fwd15`/`crt15`, post-INTT scaling, 1-hop 2D carry, `+2,000 Ir` & `+200 Ir` overheads) |
| `leaves_orbit` | `766,096,046,208,905,353,352,396,904,512` | `99.2734` | `0.3680%` | $d/12$ orbits $\times$ (`4 * 1,800,000` Win8 + `2 * 210,870` leaf + `24 * 716` weight scaling + `4 * 281` scalar mul) |
| `newton_inv_local` | `328,441,132,862,427,809,570,097,802,050` | `98.0515` | `0.1578%` | Exact doubling Newton inversion $I_A, I_B \bmod X^B$ ($n = 1, 2, \dots, B/2$) with local `fwd15`/`crt15`, post-INTT scaling, 1-hop 2D carry & `+200 Ir` NTT overhead |
| `verify_tbl` (precomp) | `211,219,151,642,309,488,176,162,180,704` | `97.4147` | `0.1015%` | $d/12$ orbits $\times$ (`1,800,000` Win8 + `11 * 13,000` Frob + `288 * 551` local 608B radix sort) |
| `precomp_local_twiddles` (precomp) | `9,297,159,013,149,614,014,464,000` | `82.9431` | `0.0000%` | Cold `ntt_build_twiddles_flat` (`700 Ir/entry`) for `15 * 3 * 2^20` local Shoup `(w, wp)` entries on all $P = 2^{48}$ nodes |
| `precomp_tbl_and_bcast` (precomp) | `41,505,174,165,848,774,712,000` | `75.1357` | `0.0000%` | Cold build of 5 `Win8` tables (`40,800 * 55,970`) + 48-level lockstep spanning-tree broadcast of `22.5 MiB` to all $P = 2^{48}$ nodes |
| `verify_cands_tree` | `100,673,466,070,453,216,752` | `66.4482` | `0.0000%` | `verify_cap = 16` candidate checks $\times$ (`2 * 6.5M` worst-case GLV4 + `gt_mul` + `11 * Frob` + `scalar_inv_r` + 48-level spanning-tree 608B broadcast + local binary search `<= 29` probes + 48-level reduce) |
| `setup_val_and_final_verify` (precomp) | `2,000,000,000` | `30.8974` | `0.0000%` | Input validation (`[r]P = inf`, `z^r = 1`) + setup `e(P, Q0)` + shifted bases + concrete `T = 64` sampling + worst-case HW=254 `[a]Q0` + final `e(P, Q) == z` |
| **Total Classical Work (`a1`)** | **`208,151,529,849,994,558,431,513,554,492,578`** | **`<= 107.359334`** | **`100.0000%`** | Normalized by $C = 20{,}000$: **`<= 93.071621`** units (`< 93.500000` declared claim, slack **`0.428379` bits**) |

### Table 4: Exact-Integer 6-Phase Cluster & Per-Node RAM Schedule ($P = 4^{24} = 2^{48}$ Nodes)

Every node includes `12 MiB` double-buffered 4-lane shared-tile slabs + `22.5 MiB` `Win8` tables + `384 MiB` local R4 twiddles (`<= 2^24`) + `16 MiB` local code/stack/scratch (`434.5 MiB` fixed overhead/node):

| Phase | Concurrent Live Buffers (Cluster Total = `P * per_node`) | Exact Cluster Total Bytes (`a1`) | Cluster $\log_2(\text{B})$ |
| :--- | :--- | ---: | ---: |
| Phase 1 (`phase1_tbl_sort`) | Fixed/node + double-buffered local 288-pass 608B $\mathcal{T}_H$ sort | `122,335,957,089,213,523,909,672,960` | `86.6610` |
| Phase 2 (`phase2_tree_dfs`) | Fixed/node + live $\mathcal{T}_H$ + List A + local subproduct tree slice | `6,905,576,428,867,533,312,926,679,040` | `92.4798` |
| Phase 3 (`phase3_newton`) | Fixed/node + live $\mathcal{T}_H$ + List A + local Newton inverse slice | `6,586,420,012,489,271,210,804,248,576` | `92.4116` |
| Phase 4 (`phase4_streaming`) | Fixed/node + live $\mathcal{T}_H$ + Lists A & B + cached 15-prime $\widehat{I}, \widehat{D}_{\text{cyc}}$ slice | `13,624,192,473,068,138,215,327,662,080` | `93.4602` |
| **Phase 5 (`phase5_bitonic_sort`, PEAK)** | **Fixed/node + live $\mathcal{T}_H$ + $3 \times n_{\text{loc}}$ 40B Batcher Bitonic buffers (`118.26 TiB`/node)** | **`36,601,079,807,432,993,365,678,882,816`** | **`94.8859`** |
| Phase 6 (`phase6_verify`) | Fixed/node + live $\mathcal{T}_H$ + sorted $n_{\text{loc}}$ list slice + spanning-tree lookup | `12,241,181,335,429,002,439,463,796,736` | `93.3057` |

### Exhaustive 71,424-Divisor Lattice Search (`sweep_all_71424_divisors_single_check`)
Factoring $r - 1$ yields exactly $71{,}424$ divisors divisible by $f = 12$. Running `evidence_recq.py` with its default `initial_inputs` payload `{"quick": false, "seed": 1}` evaluates the complete 71,424-divisor lattice at $L = 1$ (`total_pairs = 71,424`: `7,327` fully evaluated, `55,987` CRT-infeasible, `3,442` FP-infeasible, `4,668` provably pruned by lower bound), confirming `(a1)` (`d = 1,205,997,188,787,162,441,862,896`, `M = 152,249,365,449,994,689,539,211,264`) achieves `93.071621` (`HC48-Axis1-R4-40B-v9`) and `93.144741` (`HC48-Axis1-R2-40B-v9`), both strictly below `93.500000`.

---

## 7. Executable Verification Package & Explicit Scope Boundaries

Running `evidence_recq.py` (pure Python 3 standard library) on its default `initial_inputs = [{"quick": false, "seed": 1}]` passes all **10 verification suites** in `6.249s` (`stdout = 15,815 B`, `stderr = 0 B`, `checks_ok = true`; fast follow-up `{"quick": true, "seed": 1}` passes in `1.987s`, `stdout = 15,419 B`), including:
1. Target profile constants & headline divisors/generators;
2. Pure-integer probability certificate (`Pr >= 0.391010 > 0.39` under unconditional `indep4` + exact 192-bit key truncation + exact rational `T = 64` rejection-sampling union bound `<= 2^-216.3094 < 2^-215` + Heuristic H-GP at $C_{\text{gp}} = 10^{30}$);
3. 15x61-bit Proth CRT primes, zero 128-bit overflow at $4q_j - 1$, bit-exact limb-by-limb C Barrett simulation (`crt15_barrett_exact_c_sim` across `1,016` vectors, zero `acc % p` shortcut), and degree-127 15-prime polynomial convolution;
4. Exhaustive 71,424-divisor sweep, exact-integer `HC48-Axis1-R4-40B-v9` (`93.071621`) & `HC48-Axis1-R2-40B-v9` (`93.144741`) ledgers, `118.26 TiB <= 256 TiB` 48-bit VA per-node check, and all 12 full-NTT 1.15x checks;
5. Pinned `py_ecc` v8.0.0 golden 12-coordinate `FQ12` vector `e(P0, Q0)`, direct hard exponentiation, bilinearity `e([7]P0, Q0) == e(P0, [7]Q0) == e(P0, Q0)^7` (`k in {1, 7, 42}`), and ring isomorphism $\phi$ (reporting `live_pyecc_installed = false` / `live_pyecc_verified = false` transparently inside the minimal sandbox; auto-hooks live `py_ecc` when installed);
6. Toy-scale BLS12 FAPI-1 E2E solver & regressions (`BLS12_u4`, `BLS12_u-5`, `L = 1 verify_cap = 16`, `L = 56 verify_cap = 1`, `z = 1 -> Q = infinity`, `F(0)`-alias, cap=1 vs cap=2, 10–12 cyclic updates, 2D cyclic NTT);
7. **All-Cosets Single-Period ($L = 1$) Gaussian-Period Census (`gaussian_period_census_l1`):** exact exhaustive enumeration of all `1,833` distinct nonzero coset pairs across 10 divisors on `BLS12_u4` and `BLS12_u-5` (`1` observed collision vs `0.566` expected at $1/p$, $z = +0.5769$), plus `L = 1, verify_cap = 16` E2E recovery on both curves;
8. **Algorithmic & Topological `P = 16`-Node ($4^2 = 16$, Axis-1 = `x`, Axis-2 = `r` local) Distributed Simulation & Cold Twiddle Check (`run_distributed_hypercube_validation`):** verifies `168` synchronous phase checks (explicitly scoped as algorithmic/topological verification under synchronous phase stepping, **not** an ARM hardware-atomic test), exact `4x16 mod Proth q_0` Axis-1 Radix-4 2D NTT + direct 1-hop `x ^ 8` `2d_carry`, 10-round Batcher Bitonic Sort of `256` records + explicit 4-hop binary carry-ripple `u -> u + 1` boundary shift + planted cross-list collision scan + 4-level $\mathcal{T}_H$ lookup, bit-exact verification of `240` cold Shoup NTT twiddle entries across all 15 Proth primes (`cold_ntt_twiddle_builder_15primes_exact_ok = true`), and `1,000`-draw validation each of the concrete `T = 64` rejection samplers;
9. Bundled C kernel source audit (`48` required kernels, `0` SIMD/libc, `cold_ntt_twiddle_builder_present = true`, `zero_abstract_bank_select_or_h2 = true`, `zero_barrier_timeout_abort_or_ring_poll = true`).

**Explicit Caveats:**
- **Single Disclosed Heuristic (`Heuristic H-GP`):** While genuine witness generation (`indep4`), 192-bit key truncation, and bounded `T = 64` rejection sampling are unconditional, single-period ($L = 1$) false-positive separation relies on Heuristic H-GP ($C_{\text{gp}} = 10^{30}$), which is empirically supported at small toy scales (`1,833` pairs) but unproved at production BLS12-381 scale.
- **Physically Unrealizable Cluster Scale ($P = 4^{24} = 2^{48}$ nodes, $2^{94.8859}$ B total RAM):** Not a practical break of BLS12-381; strictly compliant with `classical-group-work-v2` using only ordinary 64-bit scalar AArch64 processors with standard ARMv8.0-A 48-bit user VA (`118.26 TiB << 256 TiB`) and all lockstep parallel coordination explicitly summed.
- **Analytic Bound vs. Production Execution:** `93.500000` is an analytic upper bound grounded in compiled scalar AArch64 kernel calibration; toy and `P = 16`-node Python simulations verify algebraic and distributed-protocol mechanics at small scale (not ARM hardware atomics and not extrapolating production complexity).
- **Ideal Independent Uniform Sampling vs. Seeded Tests:** Theorem 4 holds over uniform challenges and fresh independent coins (with concrete `T = 64` rejection cap `< 2^-215`); local tests use seeded PRNGs for reproducibility.
- **Verified Valid Operating Point:** `(a1)` is a verified valid operating point over the exhaustive 71,424-divisor lattice at $L = 1$, not a claim of continuous global optimality.
