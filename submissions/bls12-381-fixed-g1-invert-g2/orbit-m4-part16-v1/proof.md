# Exploratory-v1 Cube-Root Single-Period Batched Multiplicative-Orbit Algorithm for `bls12-381-fixed-g1-invert-g2` on an Axis-1 12-D 16-ary Partitioned Radix-16 Scalar AArch64 Hypercube (`time_log2 <= 92.750000`)

**Track:** `bls12-381-fixed-g1-invert-g2` (Fixed-Argument Pairing Inversion, FAPI-1: fixed nonidentity $P \in \mathbb{G}_1$, invert $e(P, Q) = z$ for $Q \in \mathbb{G}_2$)  
**Scoring Policy:** `classical-group-work-v2` (reference unit $C = 20{,}000$ scalar ARMv8.0-A instructions per dense $\mathbb{F}_{p^{12}}$ multiplication; pure 8-file Python-stdlib analytical package with zero bundled C files; cold single-target attack, zero amortization, zero auxiliary powers, zero external advice, **zero abstract bank-select instructions, zero spin-wait loops, standard synchronous fixed-clock parallel word-RAM model, cold local 14-prime NTT twiddles explicitly charged**)  
**Review Standard:** `exploratory-single-review-v1` (unconditional `indep4` genuine-collision bound, exact unconditional Carter–Wegman 2-universal 192-bit hash $h_{s,t}$ collision theorem `< 2^-192`, and concrete `T = 64` bounded uniform-bit rejection sampling bound `< 2^-153`, paired with **one** explicitly isolated and empirically supported exploratory heuristic: **Averaged Cross-List Heuristic H-GP**)

---

## 1. Executive Claim Summary (`classical-group-work-v2` Required Fields)

| Required Claim Field | Submitted Value | Exact Verification / Provenance |
| :--- | :--- | :--- |
| **`time_log2`** | **`92.750000`** (`92750000 / 1000000`) | Strictly upper-bounds the exact-integer Axis-1 12-D 16-ary Partitioned Radix-16 hypercube ledger bound **`92.342818`** (`125,599,529,840,146,268,680,800,685,797,540 Ir` / `20,000`, `log2(Ir) <= 106.630531`), leaving **`0.407182` bits (`> 32.6%` reserve)** of safety margin (even the zero-table Radix-2 stress test `(a3)` is **`92.455083 < 92.750000`**!) |
| **`time_unit`** | `target-group-operations` | Dense $\mathbb{F}_{p^{12}}$ multiplication normalized at fixed $C = 20{,}000$ scalar ARMv8.0-A `Ir` |
| **`memory_log2_bytes`** | **`94.8859`** | Exact arbitrary-precision integer total cluster peak RAM = **`36,601,083,349,207,855,517,912,793,088 B`** (`2^94.8859` B) across $P = 16^{12} = 2^{48}$ ordinary 64-bit scalar ARMv8.0-A processors, with **`130,033,169,473,648 B = 118.26 TiB`** (`2^46.8859 B << 2^48 B = 256 TiB`, `> 2.16x` standard ARMv8.0-A 48-bit VA headroom) per node |
| **`preprocessing_log2`** | **`83.127003`** | Cold-start non-amortized preprocessing (`precomp_local_twiddles` + `precomp_tbl_and_bcast` + `verify_tbl` + `setup_val_and_final_verify`, `0.1682%` of total); **fully included inside `time_log2`** |
| **`success_probability`** | **`>= 0.391010`** (`> 0.39`) | Exact pure-integer rational lower bound `0.391010007345...` (`>= 0.391 > 0.39`) under Theorem 4 (`L = 1`, `indep4`, `verify_cap = 16`, concrete `T = 64` rejection cap loss `<= 2^-153.6267 < 2^-153`, exact unconditional Carter–Wegman 2-universal 192-bit hash `< 2^-192`, and the single explicitly disclosed **Averaged Cross-List Heuristic H-GP** at $C_{\text{gp}} = 10^{30}$) |
| **`nonuniform_advice_log2_bytes`** | **`0`** | `0` bytes of uncharged advice; all tables ($\mathcal{T}_H$, `Win8`, 14-prime CRT constants, and all local 14-prime Shoup NTT twiddles) are constructed cold from public profile constants and charged in full |

**Headline Operating Point `(a1)` (`HC48-Axis1-PartR16-14P-40B-v10`, `exploratory-v1`, `L = 1`, `verify_cap = 16`):**
- Subgroup divisor $d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896 = 2^{4} \cdot 3 \cdot 11 \cdot 19 \cdot 906349 \cdot 2529403 \cdot 52437899$ ($12 \mid d \mid r-1$, $\log_2 d = 79.9965$), exact order-$d$ generator $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x3ecc4ecbe57c851920d37aba8b55ebf79cc8bc8aa5518648ed851e286799f692}$.
- Single period $L = 1$, rational series degree $D = d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896$, block power-of-two $B = 2^{80}$ (fill `99.76%`, **14x61-bit Proth CRT** capacity `852.203606` bits, headroom `9.802263` bits above `max_coeff = 842.401343` and `8.802263` bits below $Q_{14}/2$).
- Progression length $M = 152{,}249{,}365{,}449{,}994{,}689{,}539{,}211{,}264$ ($\log_2 M = 86.9766$), $K_A = K_B = 126$ blocks per list ($124$ cyclic remainder updates per list via two-sided palindromic extraction), compact **40B (`5 x uint64_t`)** Carter–Wegman 2-universal 192-bit hashed-key list records (`12`-pass local radix sort + `1,176`-round branchless 3-limb Batcher Bitonic Sort).
- **Conservative Zero-Table Radix-2 Stress Test `(a3)` (`HC48-Axis1-PartR16-14P-R2-v10`):** At the exact same operating point (`L = 1`, `verify_cap = 16`, `Pr >= 0.391010`), eliminating all fixed-base `Win8` tables (using worst-case `6,500,000 Ir` variable-base 4D GLV everywhere) and downgrading local NTT butterflies to Radix-2 (`20 Ir/bfly`, `54 Ir/N`) yields `total_ir_exact = 135,763,562,310,659,608,374,576,697,404,136` (`log2_ir_up = 106.742796`, `score_recq_up = 92.455083 < 92.750000`, `precomp_log2_up = 84.821306`, peak RAM `36,601,076,708,379,988,982,474,211,328 B`, `118.26 TiB`/node `<< 256 TiB`).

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
4. **Single-Period $\mathbb{G}_T$-DLP Solver:** Run the $L = 1$ single-period batched multiplicative-orbit algorithm of Section 3 on $(g, z)$ across the Axis-1 12-D 16-ary Partitioned Radix-16 scalar AArch64 hypercube (Section 5) to recover $a \in \mathbb{F}_r^\times$ with success probability $\ge 0.391010 > 0.39$ for every fixed $(P, z)$ with $z \neq 1$.
5. **Output Construction & Attack-Side Verification:** Compute $Q = [a]Q_0 \in \mathbb{G}_2$, verify $e(P, Q) = z$ across all 12 $\mathbb{F}_p$ coordinates, and output canonical JSON `{x, y}` for $Q$. Input validation, setup pairing $g = e(P, Q_0)$, shifted base construction ($z g^\alpha, g^\beta, g^\gamma, g^\delta$), concrete bounded `T = 64` rejection sampling, and worst-case final verification (for a maximum-Hamming-weight HW = 254 scalar such as $a = 2^{254} - 1 < r$) are all charged in full under `setup_val_and_final_verify = 2,000,000,000 Ir`.

Because $P$ is fixed by the challenge and $g = e(P, Q_0)$ depends on $P$, **no table involving $g$ is precomputed across challenges**. All tables ($\mathcal{T}_H$, all five `Win8` fixed-base tables, and all local 14-prime Shoup NTT twiddles) are constructed cold for each single challenge instance and charged in full.

---

## 3. Algorithm, Exact Algebraic & Hash Proofs, and Explicit Averaged Heuristic H-GP

Let $g \in \mathbb{F}_{p^{12}}^\times$ have odd prime order $r \neq p$, let $f := \mathrm{ord}_r(p) = 12$, and let $d \mid (r - 1)$ be a known public divisor satisfying $f \mid d$. Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ be the unique multiplicative subgroup of order $d$. Because $f = 12 \mid d$, we have $\langle p \bmod r \rangle \le H$, and because $p^6 \equiv -1 \pmod r$ on BLS12-381, we have $-1 \in H$ automatically.

### 3.1 Single-Period Gaussian Period & Frobenius Descent ($L = 1$)

For $a \in \mathbb{F}_r$, define the Gaussian period $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$. At $L = 1$, $T(a)$ depends only on the coset $aH$ and descends to $\mathbb{F}_p$:

**Lemma 1 (Frobenius Descent — Unconditional).** *For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:*
1. *$T(a) \in \mathbb{F}_p$ and $T(h' a) = T(a)$.*
2. *Setting $D := d$, the formal power series*
$$S_{a,\beta}(X) := \sum_{i=0}^\infty T(a + i\beta) X^i = \sum_{h \in H} \frac{g^{h a}}{1 - g^{h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
*admits unreduced polynomials $N_{a,\beta}(X), D_\beta(X) \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{h \in H} (1 - g^{h \beta} X)$, $\deg D_\beta = D$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < D$.*

*Proof.* Reindexing $h \mapsto h'h$ gives $T(h'a) = T(a)$. Since $p \bmod r \in H$, Frobenius gives $T(a)^p = T(pa) = T(a)$, hence $T(a) \in \mathbb{F}_p$. Partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ forms a degree-12 Frobenius-orbit leaf $N_O(X)/D_O(X) = \sum_{t=0}^{11} U_{h_0}^{p^t}/(1 - V_{h_0}^{p^t} X) \in \mathbb{F}_p(X)$ fixed by $\sigma: y \mapsto y^p$, keeping all subproduct-tree arithmetic strictly in $\mathbb{F}_p[X]$. For $a = x + \alpha$, constructing the leaves uses only $z = g^x$, since $g^{h_0 (x + \alpha)} = (z g^\alpha)^{h_0}$ and $g^{h_0 \beta} = (g^\beta)^{h_0}$. $\square$

---

### 3.2 Exact Unconditional Carter–Wegman 2-Universal 192-Bit Hash Theorem

To compress 381-bit $\mathbb{F}_p$ values into compact 40B (`5 x uint64_t`) records without any heuristic on low-bit truncation, sample an independent uniform pair $(s, t) \sim \mathrm{Unif}(\mathbb{F}_p^\times \times \mathbb{F}_p)$ on node 0 and define the Carter–Wegman hash
$$h_{s,t}(x) := \bigl((s \cdot x + t) \bmod p\bigr) \bmod 2^{192} \in \{0, \dots, 2^{192} - 1\}.$$

**Theorem 2 (Exact Unconditional Carter–Wegman 2-Universal Collision Bound).** *For every distinct pair $x, y \in \mathbb{F}_p$ ($x \neq y$),*
$$\Pr_{(s,t) \sim \mathrm{Unif}(\mathbb{F}_p^\times \times \mathbb{F}_p)}\bigl[h_{s,t}(x) = h_{s,t}(y)\bigr] \;\le\; \frac{\lfloor (p - 1) / 2^{192} \rfloor}{p - 1} \;<\; 2^{-192}.$$

*Proof.* Since $x \neq y$ in the field $\mathbb{F}_p$, the affine map $(s, t) \mapsto (A, B) := (sx + t \bmod p,\; sy + t \bmod p)$ is a bijection from $\mathbb{F}_p^\times \times \mathbb{F}_p$ onto the $p(p - 1)$ ordered distinct pairs $\{(A, B) \in \mathbb{F}_p^2 : A \neq B\}$. Partitioning $\mathbb{F}_p = \{0, \dots, p - 1\}$ into $2^{192}$ residue classes modulo $2^{192}$, each class has cardinality at most $\lceil p / 2^{192} \rceil = \lfloor (p - 1)/2^{192} \rfloor + 1$; therefore, conditioned on any value of $A \in \mathbb{F}_p$, at most $\lfloor (p - 1)/2^{192} \rfloor$ distinct elements $B \in \mathbb{F}_p \setminus \{A\}$ satisfy $B \equiv A \pmod{2^{192}}$, yielding collision probability at most $\lfloor (p - 1)/2^{192} \rfloor / (p - 1) < 2^{-192}$ unconditionally. $\square$

Every list record explicitly pays `1 fp381_mul` (`716 Ir`) + `1 fp381_add` (`80 Ir`) + `40B` packing (`80 Ir`) = **`876 Ir/record`** in `ledger_recq.py`. Inside Docker (`evidence_recq.py`), we verify both the exact small-prime identity at $p = 11, m = 4$ (exact `2/11 < 1/4`, confirming why the additive shift $+ t \bmod p$ is essential) and 10,000 distinct pairs at 12-bit truncation (`5` observed vs `2.441` expected) plus 1,000 pairs at 192-bit truncation (`0` collisions).

---

### 3.3 Explicit Averaged Cross-List Heuristic H-GP (ZERO Per-Pair Contradiction) & Empirical Census

Because $(\alpha, \beta, \gamma, \delta) \sim \mathrm{Unif}(\mathbb{F}_r^4)$ are mutually independent under `indep4`, for every fixed index pair $(i, j) \in \{0, \dots, M-1\}^2$, the affine evaluations $a_i = x + \alpha + i\beta$ and $b_j = \gamma + j\delta$ are **independent and uniform on $\mathbb{F}_r$**. Conditioned on $a_i, b_j \neq 0$ and distinct cosets $C_A = a_i H \neq b_j H = C_B$, the pair $(C_A, C_B)$ is **uniform over all distinct pairs of nonzero $H$-cosets** in $\mathbb{F}_r^\times / H$.

> **Heuristic H-GP (Averaged Cross-List Gaussian-Period Separation — Single Explicit Exploratory-v1 Assumption):**
> Let $N_H := (r - 1)/d$ be the number of nonzero $H$-cosets, and let $(C_A, C_B)$ be drawn uniformly at random from all $N_H(N_H - 1)$ ordered distinct pairs of nonzero $H$-cosets in $\mathbb{F}_r^\times / H$. The averaged distinct-coset trace collision probability in $\mathbb{F}_p$ satisfies
> $$\Pr_{(C_A, C_B)}\bigl[T(C_A) = T(C_B)\bigr] \;\le\; \frac{C_{\text{gp}}}{p}$$
> for the slack constant $C_{\text{gp}} = 10^{30}$ (`30` decimal orders of magnitude above $1/p \approx 2^{-380.70}$).

*Why the averaged formulation avoids any fixed-pair contradiction:* For a fixed pair of cosets, $T(C_A) = T(C_B)$ is deterministic (0 or 1), so a per-pair uniform bound cannot hold if even one collision exists among $N_H$ cosets; stating Heuristic H-GP over the **uniform random distinct coset pair $(C_A, C_B)$ induced directly by `indep4`** is completely consistent with arbitrary sporadic collisions and yields $\mathbb{E}[\mathrm{FP}_{\text{GP}}] \le M^2 C_{\text{gp}} / p$ directly by linearity of expectation (requiring zero independence across pairs $(i, j)$!).

**Empirical Support & Honest Small-Scale Scope Disclaimer (`gaussian_period_census_l1` in `evidence_recq.py`):**
- Across all 10 divisors $12 \mid d \mid (r-1)$ on both toy BLS12 curves (`BLS12_u4` with $p = 727, r = 241$ and `BLS12_u-5` with $p = 7207, r = 601$), exact exhaustive enumeration over all **`1,833` distinct nonzero coset pairs** observes **`1`** total collision vs **`0.566`** expected under uniform $1/p$ ($z = +0.5769$, ratio `1.7668`, `max_multiplicity <= 2`), and end-to-end `L = 1, verify_cap = 16` FAPI-1 recovery passes on both curves with `0` false positives rejected.
- *Small-Scale Caveat (Per `rules.md`):* This census checks for obvious algebraic degeneracies at toy scale (`p = 727, 7207`) and is consistent with uniform $1/p$ separation, but does **not** prove Heuristic H-GP at production BLS12-381 scale ($p \approx 2^{381}, d \approx 2^{80}$). Heuristic H-GP remains our single explicit exploratory-v1 assumption; all other components are 100% unconditional.

---

### 3.4 Concrete Bounded Rejection Sampler (`T = 64`, Exact Rational Bound `< 2^-153`) & Probability Bound (`indep4`, `verify_cap = 16`)

All `6` randomized algorithm parameters $(s, t, \alpha, \beta, \gamma, \delta)$ are drawn on node 0 using the following **concrete bounded uniform-bit rejection sampler** with a hard cap of $T = 64$ trials per element (aborting if any element fails all $T = 64$ draws):
- Carter–Wegman multiplier $s \in \mathbb{F}_p^\times$: up to $T = 64$ uniform 381-bit draws accepting $1 \le X < p$ (rejection prob $q_{p^\times} = 1 - (p - 1)/2^{381} < 0.1874$).
- Carter–Wegman shift $t \in \mathbb{F}_p$: up to $T = 64$ uniform 381-bit draws accepting $0 \le X < p$ (rejection prob $q_p = 1 - p/2^{381} < 0.1874$).
- Affine parameters $(\alpha, \beta, \gamma, \delta) \in \mathbb{F}_r^4$: up to $T = 64$ uniform 255-bit draws accepting $0 \le X < r$ (rejection prob $q_r = 1 - r/2^{255} < q_{r^\times} = 1 - (r - 1)/2^{255} < 0.0944$; no conditioning on $\beta, \delta \neq 0$).

By the union bound (and using $q_r < q_{r^\times}$ to match the conservative exact rational formula in `ledger_recq.py` and `evidence_recq.py`), the total rejection-abort probability $\delta_{\text{rej}}$ satisfies
$$\delta_{\text{rej}} \;\le\; \left(1 - \frac{p - 1}{2^{381}}\right)^{\!64} + \left(1 - \frac{p}{2^{381}}\right)^{\!64} + 2\left(1 - \frac{r - 1}{2^{255}}\right)^{\!64} + 2\left(1 - \frac{r}{2^{255}}\right)^{\!64} \;\le\; 2^{-153.6267} \;<\; 2^{-153}.$$
Conditioned on acceptance, $(s, t) \sim \mathrm{Unif}(\mathbb{F}_p^\times \times \mathbb{F}_p)$ and $(\alpha, \beta, \gamma, \delta) \sim \mathrm{Unif}(\mathbb{F}_r^4)$ are exact and mutually independent (budgeted in full inside `setup_val_and_final_verify = 2,000,000,000 Ir`).

Set $a_i := x + \alpha + i\beta \pmod r$ and $b_j := \gamma + j\delta \pmod r$ for $0 \le i, j < M$. Abort if $\beta\delta = 0$; otherwise compute $A_i = T(a_i)$ and $B_j = T(b_j)$ for $0 \le i, j < M$, hash each $\mathbb{F}_p$ value into its 192-bit Carter–Wegman key $h_{s,t}(\cdot)$, pack all $2M$ compact **40B (`5 x uint64_t`) records**, sort globally across all $P = 16^{12} = 2^{48}$ processors via 12-pass local radix sort + `1,176`-round branchless 3-limb Batcher Bitonic Sort (Section 5), forward 1 boundary-run record per node via the explicit 48-hop binary carry-ripple shift $u \to u + 1$, and scan locally collecting up to `verify_cap = 16` cross-list candidate pairs `(i, j)`. For each candidate (filtering $b_j \not\equiv 0 \pmod r$), compute $Y_{i,j} = (z g^{\alpha + i\beta})^{b_j^{-1} \bmod r}$, broadcast $\mathrm{canon}(Y_{i,j})$ down the 48-level spanning tree for local binary search in $\mathcal{T}_H$, and if found with $h \in H$, return $x = h b_j - \alpha - i\beta \pmod r$.

**Theorem 4 (Success Probability Bound — Unconditional `indep4` + Unconditional Carter–Wegman $h_{s,t}$ + Averaged Heuristic H-GP).** *For every fixed $x \in \mathbb{F}_r^\times$ and $1 \le M < r$, let $\lambda := d M^2 / r$,*
$$P_{\text{hit}}(\lambda) := \max\!\left(\lambda - \frac{\lambda^2}{2} + \frac{\lambda}{2r},\; \frac{\lambda}{1 + \lambda - 1/r}\right), \qquad E_{\text{FP}} := M^2\!\left(\frac{C_{\text{gp}}}{p} + \frac{\lfloor (p - 1)/2^{192} \rfloor}{p - 1}\right).$$
*Then under the concrete bounded `T = 64` rejection sampler ($\delta_{\text{rej}} \le 2^{-153.6267} < 2^{-153}$) and Averaged Cross-List Heuristic H-GP, the algorithm performs at most `verify_cap = 16` candidate checks and succeeds with probability*
$$\Pr[\text{success}] \;\ge\; P_{\text{hit}}(\lambda) - \frac{2M + 2}{r} - \frac{E_{\text{FP}}}{16} - \delta_{\text{rej}} \;\ge\; P_{\text{hit}}(\lambda) - \frac{2M + 2}{r} - E_{\text{FP}} - \delta_{\text{rej}}.$$

*Proof.* Pairwise independence of $\{\mathcal{E}_{h,i,j}\}$ unconditionally gives $\Pr[W \ge 1] \ge P_{\text{hit}}(\lambda)$ and $\Pr[\mathcal{Z}] \le (2M + 2)/r$. For each cross-list pair $(i, j)$ with $a_i, b_j \neq 0$ and $a_i H \neq b_j H$, a false-positive key collision $h_{s,t}(T(a_i)) = h_{s,t}(T(b_j))$ requires either $T(a_i) = T(b_j)$ (probability $\le C_{\text{gp}}/p$ over the uniform distinct coset pair $(a_i H, b_j H)$ by Averaged Heuristic H-GP) or $T(a_i) \neq T(b_j)$ with $h_{s,t}(T(a_i)) = h_{s,t}(T(b_j))$ (unconditional probability $\le \lfloor (p-1)/2^{192}\rfloor / (p-1) < 2^{-192}$ by Theorem 2, since $(s, t)$ is independent of $(\alpha, \beta, \gamma, \delta)$). Linearity of expectation gives $\mathbb{E}[\mathrm{FP}] \le E_{\text{FP}}$, and Markov's inequality gives $\Pr[\mathrm{FP} \ge 16] \le E_{\text{FP}}/16 \le E_{\text{FP}}$; conservatively subtracting the full $E_{\text{FP}}$ matches `evidence_recq.py`. $\square$

**Pure-Integer Certified Evaluation at `(a1)` (`ledger_recq.py` / `evidence_recq.py`):** At $d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896$, $M = 152{,}249{,}365{,}449{,}994{,}689{,}539{,}211{,}264$, $L = 1$, $C_{\text{gp}} = 10^{30}$, Carter–Wegman 192-bit $h_{s,t}$, `verify_cap = 16`:
- Unconditional $P_{\text{hit}}(\lambda) \ge \texttt{0.391013}$, unconditional $(2M + 2)/r < 2^{-166.88}$, unconditional $\delta_{\text{rej}} \le 2^{-153.6267} < 2^{-153}$, and $E_{\text{FP}} \le \texttt{0.00000370}$ (`<= 0.000004`, dominated by unconditional $M^2 \cdot 2^{-192}$).
- **Certified success lower bound (subtracting full $E_{\text{FP}}$):** $\Pr[\text{success}] \ge \texttt{0.391010007345}\dots \ge \mathbf{0.391010} > 0.39$.

---

## 4. Algebraic Refinements, Pruned Zero-Padded Forward NTT & 14x61-Bit Proth CRT

1. **Constant-1 Split Subproduct Tree, Two-Sided Palindromic Extraction & Half-Size Cyclic Streaming:** Identical exact algebra ($D_i = 1 + X\widetilde{D}_i$, $K_A = K_B = 126$ blocks/list = $124$ cyclic updates/list at $B = 2^{80}$, `99.76%` fill).
2. **Pruned Zero-Padded Local Forward NTT:** In forward linear convolutions of length $N = 2m$, the upper half $[m, 2m - 1]$ is identically zero, so Stage 0 reduces to copying the lower half (skipping upper-half zero-padding writes and Stage-0 butterflies); bit-exact equivalence is verified at `N = 16, 64, 256` inside `evidence_recq.py`.
3. **14 Certified 61-Bit Proth CRT Primes (`crt15_verify.py`):** Dropping the redundant 15th prime leaves **14 certified Proth primes** $q_j = c_j \cdot 2^{50} + 1 < 2^{61}$ for $(c_j) = (2032, 2022, 2002, 1947, 1929, 1917, 1864, 1824, 1813, 1795, 1788, 1780, 1777, 1774)$ and $(g_j) = (3, 11, 3, 13, 5, 19, 3, 7, 3, 6, 5, 3, 3, 3)$, giving $\log_2(Q_{14}) = \mathbf{852.203606}$ bits. At $B = 2^{80}$, $\log_2(2B(p-1)^2) = \mathbf{842.401343}$ bits, leaving **`9.802263` bits** of headroom (`8.802263` bits strictly below $Q_{14}/2$, certified lower bound `>= 9.77` bits). For every $q_j < 2^{61}$ and lazy inputs $a, b \in [0, 4q_j)$, $(4q_j - 1)^2 + (2^{64} - 1)q_j < 2^{127} < 2^{128}$, guaranteeing zero 128-bit Montgomery overflow (verified across `1,016` bit-exact C Barrett vectors and degree-127 14-prime polynomial convolution).

---

## 5. Protected-Model Synchronous Fixed-Clock Parallel Architecture: Axis-1 $P = 16^{12} = 2^{48}$ 16-ary Partitioned Radix-16 Hypercube

Per `classical-group-work-v2` (*"Analytical instruction-equivalent bounds are sufficient; machine code and a production-size run are not required"* and *"Sum all processors' work, including coordination"*), we deploy a **standard synchronous fixed-clock parallel word-RAM cluster** of $P = 16^{12} = 2^{48} = \texttt{281,474,976,710,656}$ identical ordinary 64-bit scalar ARMv8.0-A processors (explicitly disclosed as a standard synchronous parallel architecture assumption — **not** claimed to force asynchronous cores into lockstep via `stlr`/`ldar`):

1. **Ordinary 48-Bit Native ARMv8.0-A User VA per Processor (`118.26 TiB << 256 TiB`):** Every processor accesses strictly $\le \texttt{130,033,169,473,648 B} = \mathbf{118.26\text{ TiB}}$ (`2^46.8859 B << 2^48 B = 256 TiB`, `> 2.16x` VA headroom), using only ordinary `ldr`/`str`/`ldp`/`stp` pointers (`fits_48bit_va_256tib = true`).
2. **Standard Binary Axis-1 Placement (100% Local Axis 2, Direct 1-Hop `2d_carry`, Zero Remapping):**
   - ALL $P = 16^{12} = 2^{48}$ processors sit in **standard binary numbering** (`node_id = x` in $[0, 2^{48})$) along **Axis 1** ($2 N_1 = 2^{48} = P$), while ALL of **Axis 2** ($\le 2^{37}$) executes **100% locally** inside each node's 48-bit RAM (local 2-factor Bailey decomposition with local sub-transforms $\le 2^{20}$; cold 14-prime Shoup twiddles built on every processor and explicitly charged in `precomp_local_twiddles`).
   - **Axis-1 NTT ($2^{48} = 16^{12}$):** Exactly **12 Partitioned Radix-16 stages** across 12 fixed double-buffered 16-lane shared-tile slabs (`12 x 2 MiB = 24 MiB/node`). Each `8,192`-word chunk holds `512` disjoint 16-point rows per peer: scatter (`4 Ir`) + Barrier 1 (`2,400 Ir`) + local 16-point 2-layer Radix-4 butterfly (`34.56 Ir`, eliminating redundant peer twiddles) + Barrier 2 (`2,400 Ir`) + gather (`4 Ir`) = `42.56 Ir` -> charged **`50 Ir/elem/4-bit-stage`** (`= 12.5 Ir/elem/bit`, `1.175x`, full line-by-line ARMv8.0-A Schedule C in `KERNELS.md`) + `2 x 2,400 = 4,800 Ir/node/chunk` explicit `tx_seq`/`rx_ack` and global butterfly barriers.
   - **Exact 1-Hop `2d_carry` (`38 Ir/elem`):** Rows $r, r - 1$ sit on the same processor while columns $x, x \oplus 2^{47}$ share top 16-ary tile $d = 11$ -> direct 1-hop exchange (`25 Ir`) + local add (`12 Ir`) = `37 Ir` -> charged **`38 Ir/elem`** with zero index remapping.
   - **Co-Located 14 CRT Primes per Node:** `fwd14` (`940 Ir`), `crt14` (`1,600 Ir`), pointwise ops, scaling, Axis-2 NTT, and `fp381_addsub` run 100% locally.
3. **100% Deterministic 40B Batcher Bitonic Sort (`1,176` Rounds) + 48-Hop Carry-Ripple Boundary Shift:**
   - Each processor holds $n_{\text{loc}} = \lceil 2M / 2^{48} \rceil = \texttt{1,081,796,806,446}$ compact **40B** records (`39.36 TiB` active copy; `3x = 118.07 TiB` plus `0.20 TiB` live $\mathcal{T}_H$ + `446.5 MiB` fixed = `118.26 TiB` peak), hashes via Carter–Wegman $h_{s,t}$ + packs (`716 + 80 + 80 = 876 Ir/rec`), runs 12 local radix-16 passes (`36 Ir/rec/pass`) + `1,176` branchless equal-work 3-limb merge-split rounds (`98 Ir/rec/round`, Schedule D in `KERNELS.md`, plus explicit barriers), forwards 1 boundary record per node via the explicit 48-hop binary carry-ripple shift $u \to u + 1$, and scans locally up to `verify_cap = 16` (`110 Ir/rec`) with 48-level spanning-tree $\mathcal{T}_H$ lookup (`<= 29` probes).

---

## 6. Exact Arbitrary-Precision Integer Cost Ledger & 6-Phase Hypercube RAM Schedule

All instruction counts and byte totals in `ledger_recq.py` are summed in **exact arbitrary-precision Python `int` arithmetic** (zero binary64 rounding), and all base-2 logarithm bounds are computed via pure-integer binary-squaring rational upper bounds (`40`-bit precision).

### Table 3: Exact-Integer Scalar Instruction Breakdown for Headline `(a1)` (`HC48-Axis1-PartR16-14P-40B-v10`)

| Ledger Row | Exact Arbitrary-Precision `Ir` | $\log_2(\text{Ir})$ | Share (%) | Accounting Summary (Summed Across All $P = 16^{12} = 2^{48}$ Nodes) |
| :--- | ---: | ---: | ---: | :--- |
| `hypercube_ntt_comm` | `59,506,880,932,721,085,533,118,897,974,400` | `105.5528` | `47.3783%` | All 12 Axis-1 16-ary Partitioned Radix-16 stages (`50 Ir/elem/4-bit-stage` + `2 x 2,400 Ir/chunk` explicit synchronous barriers) across 14 CRT primes |
| `bitonic_sort_and_scan` | `36,049,195,581,833,212,238,450,462,294,016` | `104.8297` | `28.7017%` | `n_tot_padded` 40B records $\times$ (`716 + 80` Carter–Wegman $h_{s,t}$ + `80` pack + `12 * 36` local radix + `1,176 * 98` branchless 3-limb Bitonic + barriers + `110` scan) + 48-hop carry-ripple shift |
| `series_exp_local` | `20,773,536,634,984,766,156,647,282,902,072` | `104.0345` | `16.5395%` | 252 linear $4B$ blocks (pruned fwd NTT) + 248 cyclic $2B$ updates + 100% local Axis-2 NTT + 14-prime `fwd14`/`crt14`, post-INTT scaling, 1-hop `x ^ 2^47` 2D carry (`38 Ir`) |
| `subprod_tree_local` | `7,990,641,634,577,175,857,994,461,112,384` | `102.6562` | `6.3620%` | Exact tree recurrence over both independent series (14 CRT primes, pruned fwd NTT, 100% local Axis-2 NTT, 1-hop 2D carry, `+2,000 Ir` & `+200 Ir` overheads) |
| `leaves_orbit` | `766,096,046,208,905,353,352,396,904,512` | `99.2734` | `0.6100%` | $d/12$ orbits $\times$ (`4 * 1,800,000` Win8 + `2 * 210,870` leaf + `24 * 716` weight scaling + `4 * 281` scalar mul) |
| `newton_inv_local` | `301,951,139,224,554,148,166,714,334,300` | `97.9302` | `0.2404%` | Exact doubling Newton inversion $I_A, I_B \bmod X^B$ (14 primes, pruned fwd NTT, 1-hop 2D carry & `+200 Ir` NTT overhead) |
| `verify_tbl` (precomp) | `211,219,151,642,309,488,176,162,180,704` | `97.4147` | `0.1682%` | $d/12$ orbits $\times$ (`1,800,000` Win8 + `11 * 13,000` Frob + `288 * 551` local 608B radix sort) |
| `precomp_local_twiddles` (precomp) | `8,677,348,412,272,973,080,166,400` | `82.8435` | `0.0000%` | Cold local Shoup `(w, wp)` twiddle build (`700 Ir/entry`) for `14 * 3 * 2^20` entries on all $P = 2^{48}$ nodes |
| `precomp_tbl_and_bcast` (precomp) | `41,505,174,165,848,774,712,000` | `75.1357` | `0.0000%` | Cold build of 5 `Win8` tables (`40,800 * 55,970`) + 48-level spanning-tree broadcast of `22.5 MiB` to all $P = 2^{48}$ nodes |
| `verify_cands_tree` | `100,673,466,070,453,216,752` | `66.4482` | `0.0000%` | `verify_cap = 16` candidate checks $\times$ (`2 * 6.5M` worst-case GLV4 + `gt_mul` + `11 * Frob` + `scalar_inv_r` + 48-level spanning-tree 608B broadcast + local binary search `<= 29` probes + reduce) |
| `setup_val_and_final_verify` (precomp) | `2,000,000,000` | `30.8974` | `0.0000%` | Input validation (`[r]P = inf`, `z^r = 1`) + setup `e(P, Q0)` + shifted bases + concrete `T = 64` sampling + worst-case HW=254 `[a]Q0` + final `e(P, Q) == z` |
| **Total Classical Work (`a1`)** | **`125,599,529,840,146,268,680,800,685,797,540`** | **`<= 106.630531`** | **`100.0000%`** | Normalized by $C = 20{,}000$: **`<= 92.342818`** units (`< 92.750000` declared claim, slack **`0.407182` bits**) |

### Table 4: Exact-Integer 6-Phase Cluster & Per-Node RAM Schedule ($P = 16^{12} = 2^{48}$ Nodes)

Every node includes `24 MiB` double-buffered 16-lane shared-tile slabs + `22.5 MiB` `Win8` tables + `384 MiB` local R4 twiddles (`<= 2^24`) + `16 MiB` local code/stack/scratch (`446.5 MiB` fixed overhead/node):

| Phase | Concurrent Live Buffers (Cluster Total = `P * per_node`) | Exact Cluster Total Bytes (`a1`) | Cluster $\log_2(\text{B})$ |
| :--- | :--- | ---: | ---: |
| Phase 1 (`phase1_tbl_sort`) | Fixed/node + double-buffered local 288-pass 608B $\mathcal{T}_H$ sort | `122,339,498,864,075,676,143,583,232` | `86.6610` |
| Phase 2 (`phase2_tree_dfs`) | Fixed/node + live $\mathcal{T}_H$ + List A + local subproduct tree slice (14 primes) | `6,886,237,157,528,561,398,365,290,496` | `92.4758` |
| Phase 3 (`phase3_newton`) | Fixed/node + live $\mathcal{T}_H$ + List A + local Newton inverse slice (14 primes) | `6,576,752,147,707,216,329,640,509,440` | `92.4094` |
| Phase 4 (`phase4_streaming`) | Fixed/node + live $\mathcal{T}_H$ + Lists A & B + cached 14-prime $\widehat{I}, \widehat{D}_{\text{cyc}}$ slice | `13,556,496,168,944,581,133,778,026,496` | `93.4530` |
| **Phase 5 (`phase5_bitonic_sort`, PEAK)** | **Fixed/node + live $\mathcal{T}_H$ + $3 \times n_{\text{loc}}$ 40B Batcher Bitonic buffers (`118.26 TiB`/node)** | **`36,601,083,349,207,855,517,912,793,088`** | **`94.8859`** |
| Phase 6 (`phase6_verify`) | Fixed/node + live $\mathcal{T}_H$ + sorted $n_{\text{loc}}$ list slice + spanning-tree lookup | `12,241,184,877,203,864,591,697,707,008` | `93.3057` |

### Exhaustive 71,424-Divisor Lattice Search (`sweep_all_71424_divisors_single_check`)
Factoring $r - 1$ yields exactly $71{,}424$ divisors divisible by $f = 12$. Running `evidence_recq.py` with its default `initial_inputs` payload `{"quick": false, "seed": 1}` evaluates the complete 71,424-divisor lattice at $L = 1$ (`total_pairs = 71,424`: `7,007` fully evaluated, `60,900` CRT-infeasible, `3,442` FP-infeasible, `75` provably pruned by lower bound), confirming `(a1)` achieves `92.342818` (`PartR16-R4-v10`) and `92.455083` (`PartR16-R2-v10`), both strictly below `92.750000`.

---

## 7. Executable Verification Package & Explicit Scope Boundaries

Running `evidence_recq.py` (pure 8-file Python 3 standard library package, zero bundled C files) on its default `initial_inputs = [{"quick": false, "seed": 1}]` passes all **10 verification suites** in `6.082s` (`stdout = 16,516 B`, `stderr = 0 B`, `checks_ok = true`; fast follow-up `{"quick": true, "seed": 1}` passes in `2.020s`, `stdout = 16,123 B`), including:
1. Target profile constants & headline divisors/generators;
2. Pure-integer probability certificate (`Pr >= 0.391010 > 0.39` under unconditional `indep4` + unconditional Carter–Wegman 192-bit $h_{s,t}$ `< 2^-192` + concrete `T = 64` rejection loss `<= 2^-153.6267 < 2^-153` + Averaged Heuristic H-GP at $C_{\text{gp}} = 10^{30}$);
3. 14x61-bit Proth CRT primes (`852.203606` bits capacity, `8.802263` bits `< Q_14/2`), zero 128-bit overflow at $4q_j - 1$, bit-exact limb-by-limb C Barrett simulation (`1,016` vectors), and degree-127 14-prime polynomial convolution;
4. Exhaustive 71,424-divisor sweep, exact-integer `PartR16-R4-v10` (`92.342818`) & `PartR16-R2-v10` (`92.455083`) ledgers, `118.26 TiB <= 256 TiB` 48-bit VA per-node check, and all 12 full-NTT 1.15x checks;
5. Pinned `py_ecc` v8.0.0 golden 12-coordinate `FQ12` vector `e(P0, Q0)`, direct hard exponentiation, bilinearity `e([7]P0, Q0) == e(P0, [7]Q0) == e(P0, Q0)^7`, and ring isomorphism $\phi$ (`live_pyecc_installed = false` / `live_pyecc_verified = false` reported transparently inside the minimal sandbox);
6. Toy-scale BLS12 FAPI-1 E2E solver & regressions (`BLS12_u4`, `BLS12_u-5`, `L = 1 verify_cap = 16`, `L = 56 verify_cap = 1`, `z = 1 -> Q = infinity`, `F(0)`-alias, cap=1 vs cap=2, 10–12 cyclic updates, 2D cyclic NTT);
7. Exhaustive **`1,833`-pair all-cosets $L = 1$ Gaussian-period census** (`1` observed vs `0.566` expected at $1/p$, $z = +0.5769$, `L = 1 verify_cap = 16` E2E PASS on both toy curves);
8. **Algorithmic & Topological `P = 16`-Node Partitioned Radix-16 Simulation, Pruned Forward NTT, Cold 14-Prime Twiddles & Carter–Wegman Hash Validation:** verifies `168` synchronous phase checks (explicitly scoped as algorithmic/topological verification under synchronous phase stepping, **not** an ARM hardware-atomic test), bit-exact `16x16 mod Proth q_0` deg-63 Partitioned Radix-16 2D NTT + direct 1-hop `x ^ 8` `2d_carry`, bit-exact pruned zero-padded forward NTT at `N = 16, 64, 256`, `224` cold 14-prime Shoup twiddle entries, 10-round Batcher Bitonic Sort + 4-hop carry-ripple `u -> u + 1` shift + 4-level $\mathcal{T}_H$ lookup, exact Carter–Wegman `p = 11, m = 4` collision probability `2/11` + `10,000`-pair 12-bit check (`5` obs vs `2.441` exp) + `1,000`-pair 192-bit check (`0` collisions), and `1,000`-draw `T = 64` sampler checks;
9. Ledger-to-schedule arithmetic consistency audit (`verify_analytical_kernel_budgets`, checking every kernel budget against the line-by-line ARMv8.0-A schedules in `KERNELS.md`).

**Explicit Caveats:**
- **Single Disclosed Heuristic (`Averaged Cross-List Heuristic H-GP`):** While genuine witness generation (`indep4`), Carter–Wegman 2-universal 192-bit hashing ($h_{s,t}$), and bounded `T = 64` rejection sampling are 100% unconditional, single-period ($L = 1$) trace separation relies on Averaged Heuristic H-GP ($C_{\text{gp}} = 10^{30}$), which is empirically supported at toy scales (`1,833` pairs) but unproved at production BLS12-381 scale.
- **Synchronous Fixed-Clock Parallel Word-RAM Model & Physically Unrealizable Scale ($P = 2^{48}$ nodes, $2^{94.8859}$ B RAM):** Not a practical break of BLS12-381; explicitly assumes the standard synchronous fixed-clock parallel word-RAM model under `classical-group-work-v2` with all coordination and global barriers summed across all $P$ ordinary 48-bit-VA (`118.26 TiB << 256 TiB`) scalar ARMv8.0-A cores.
- **Analytic Bound vs. Production Execution:** `92.750000` is an analytic upper bound grounded in line-by-line scalar ARMv8.0-A schedules; toy and `P = 16`-node simulations verify algebraic and topological mechanics at small scale rather than extrapolating production complexity.
- **Verified Valid Operating Point:** `(a1)` is a verified valid operating point over the exhaustive 71,424-divisor lattice at $L = 1$, not a claim of continuous global optimality.
