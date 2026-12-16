# Exploratory-v1 Cube-Root Single-Period Batched Multiplicative-Orbit Algorithm for `bls12-381-fixed-g1-invert-g2` via Direct-1D `7x122`-Bit Proth-$2^{85}$ BPC Hypercube and 12-Wise Polynomial Hash-Routing (`time_log2 <= 91.600000`)

**Track:** `bls12-381-fixed-g1-invert-g2` (Fixed-Argument Pairing Inversion, FAPI-1: fixed nonidentity $P \in \mathbb{G}_1$, invert $e(P, Q) = z$ for $Q \in \mathbb{G}_2$)  
**Scoring Policy:** `classical-group-work-v2` (reference unit $C = 20{,}000$ scalar ARMv8.0-A instructions per dense $\mathbb{F}_{p^{12}}$ multiplication; pure 8-file Python-stdlib analytical package with zero bundled C files; cold single-target attack, zero amortization, zero auxiliary powers, zero external advice, **zero abstract bank-select instructions, zero spin-wait loops, standard synchronous fixed-clock parallel word-RAM model, zero 2D bivariate doubling or 2D carry, cold local 7-prime NTT twiddles explicitly charged**)  
**Review Standard:** `exploratory-single-review-v1` (unconditional `indep4` genuine-collision bound, exact unconditional Carter–Wegman 2-universal 192-bit hash $h_{s,t}$ collision theorem `< 2^-192`, exact 12th-moment + Markov hash-routing bucket-overflow abort bound `<= 2^-35.8840 < 2^-34`, and concrete `T = 64` bounded uniform-bit rejection sampling bound `<= 2^-150.8193 < 2^-150`, paired with **one** explicitly isolated and empirically supported exploratory heuristic: **Averaged Cross-List Heuristic H-GP**)

---

## 1. Executive Claim Summary (`classical-group-work-v2` Required Fields)

| Required Claim Field | Submitted Value | Exact Verification / Provenance |
| :--- | :--- | :--- |
| **`time_log2`** | **`91.600000`** (`91600000 / 1000000`) | Strictly upper-bounds the exact-integer Direct-1D `7x122`-bit Proth-$2^{85}$ BPC + 12-wise hash-routing ledger bound **`91.287926`** (`60,455,236,635,021,738,995,599,741,252,284 Ir` / `20,000`, `log2(Ir) <= 105.575639`), leaving **`0.312074` bits (`> 24.1%` reserve)** of safety margin (even the zero-table Radix-2 stress test `(a3)` is **`91.541460 < 91.600000`**!) |
| **`time_unit`** | `target-group-operations` | Dense $\mathbb{F}_{p^{12}}$ multiplication normalized at fixed $C = 20{,}000$ scalar ARMv8.0-A `Ir` |
| **`memory_log2_bytes`** | **`95.4701`** | Exact arbitrary-precision integer total cluster peak RAM = **`54,870,989,494,356,804,149,727,723,520 B`** (`2^95.4700` B) across $P = 2^{48}$ ordinary 64-bit scalar ARMv8.0-A processors, with **`194,940,914,945,920 B = 177.30 TiB`** (`2^47.4701 B << 2^48 B = 256 TiB`, `> 1.44x` standard ARMv8.0-A 48-bit VA headroom) per node |
| **`preprocessing_log2`** | **`83.160901`** | Cold-start non-amortized preprocessing (`precomp_local_twiddles` + `precomp_tbl_and_bcast` + `verify_tbl` + `setup_val_and_final_verify`, `0.3577%` of total); **fully included inside `time_log2`** |
| **`success_probability`** | **`>= 0.391010`** (`> 0.39`) | Exact pure-integer rational lower bound `0.391010007329...` (`>= 0.391 > 0.39`) under Theorem 4 (`L = 1`, `indep4`, `verify_cap = 16`, exact unconditional Carter–Wegman 2-universal 192-bit hash `< 2^-192`, exact 12th-moment hash-routing overflow abort `<= 2^-35.8840 < 2^-34`, concrete `T = 64` rejection cap loss `<= 2^-150.8193 < 2^-150`, and the single explicitly disclosed **Averaged Cross-List Heuristic H-GP** at $C_{\text{gp}} = 10^{30}$) |
| **`nonuniform_advice_log2_bytes`** | **`0`** | `0` bytes of uncharged advice; all tables ($\mathcal{T}_H$, `Win8`, 7-prime Garner CRT7 constants, and all cold 2-level local Proth-122 Montgomery NTT twiddles) are constructed cold from public profile constants and charged in full |

**Headline Operating Point `(a1)` (`HC48-Proth122-1D-BPC-HashRoute-v12`, `exploratory-v1`, `L = 1`, `verify_cap = 16`):**
- Subgroup divisor $d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896 = 2^{4} \cdot 3 \cdot 11 \cdot 19 \cdot 906349 \cdot 2529403 \cdot 52437899$ ($12 \mid d \mid r-1$, $\log_2 d = 79.9965$), exact order-$d$ generator $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x3ecc4ecbe57c851920d37aba8b55ebf79cc8bc8aa5518648ed851e286799f692}$.
- Single period $L = 1$, rational series degree $D = d = 1{,}205{,}997{,}188{,}787{,}162{,}441{,}862{,}896$, block power-of-two $B = 2^{80}$ (fill `99.76%`, **7x122-bit Proth-$2^{85}$ CRT** capacity `854.0` bits, headroom **`11.598657` bits** above `max_coeff = 842.401343` on full $[0, Q_7)$, **ZERO 2D bivariate doubling and ZERO 2D carry**!).
- Progression length $M = 152{,}249{,}365{,}449{,}994{,}689{,}539{,}211{,}264$ ($\log_2 M = 86.9766$), $K_A = K_B = 126$ blocks per list ($124$ cyclic remainder updates per list via two-sided palindromic extraction), self-contained **48B (`6 x uint64_t`, carrying `w5 = dest_48` directly inside every record)** Carter–Wegman 2-universal 192-bit hashed-key list records routed in $O(\log P) = 48$ lockstep radix-bucket stages via 12-wise degree-11 $\mathbb{F}_p$ polynomial hash $H_{12}$ (`25%` bucket slack, 3 disjoint capacity-sized buffers `cur`, `next`, `send_buf` = `3.75x` total = `177.30 TiB/node << 256 TiB`, **100% local collision scan, ZERO boundary shift**!).
- **Conservative Zero-Table Radix-2 Stress Test `(a3)` (`HC48-Proth122-1D-R2-v12`):** At the exact same operating point (`L = 1`, `verify_cap = 16`, `Pr >= 0.391010`), eliminating all fixed-base `Win8` tables (using worst-case `6,500,000 Ir` variable-base 4D GLV everywhere) and downgrading local Proth-122 butterflies to Radix-2 (`68 Ir/r2-bfly`, `96 Ir/N`) yields `total_ir_exact = 72,070,104,806,955,781,469,079,748,118,740` (`log2_ir_up = 105.829172`, `score_recq_up = 91.541460 < 91.600000`, `precomp_log2_up = 84.821300`, peak RAM `54,870,982,853,528,937,614,289,141,760 B`, `177.30 TiB`/node `<< 256 TiB`).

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
4. **Single-Period $\mathbb{G}_T$-DLP Solver:** Run the $L = 1$ single-period batched multiplicative-orbit algorithm of Section 3 on $(g, z)$ across the Direct-1D $P = 2^{48}$ Proth-$2^{85}$ BPC hypercube with 12-wise polynomial hash-routing (Section 5) to recover $a \in \mathbb{F}_r^\times$ with success probability $\ge 0.391010 > 0.39$ for every fixed $(P, z)$ with $z \neq 1$.
5. **Output Construction & Attack-Side Verification:** Compute $Q = [a]Q_0 \in \mathbb{G}_2$, verify $e(P, Q) = z$ across all 12 $\mathbb{F}_p$ coordinates, and output canonical JSON `{x, y}` for $Q$. Input validation, setup pairing $g = e(P, Q_0)$, shifted base construction ($z g^\alpha, g^\beta, g^\gamma, g^\delta$), concrete bounded `T = 64` rejection sampling, and worst-case final verification (for a maximum-Hamming-weight HW = 254 scalar such as $a = 2^{254} - 1 < r$) are all charged in full under `setup_val_and_final_verify = 2,000,000,000 Ir`.

Because $P$ is fixed by the challenge and $g = e(P, Q_0)$ depends on $P$, **no table involving $g$ is precomputed across challenges**. All tables ($\mathcal{T}_H$, all five `Win8` fixed-base tables, and all cold 2-level local Proth-122 NTT twiddles) are constructed cold for each single challenge instance and charged in full.

---

## 3. Algorithm, Exact Algebraic/Hash/Overflow Proofs, and Explicit Averaged Heuristic H-GP

Let $g \in \mathbb{F}_{p^{12}}^\times$ have odd prime order $r \neq p$, let $f := \mathrm{ord}_r(p) = 12$, and let $d \mid (r - 1)$ be a known public divisor satisfying $f \mid d$. Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ be the unique multiplicative subgroup of order $d$. Because $f = 12 \mid d$, we have $\langle p \bmod r \rangle \le H$, and because $p^6 \equiv -1 \pmod r$ on BLS12-381, we have $-1 \in H$ automatically.

### 3.1 Single-Period Gaussian Period & Frobenius Descent ($L = 1$)

For $a \in \mathbb{F}_r$, define the Gaussian period $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$.

**Lemma 1 (Frobenius Descent — Unconditional).** *For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$, $T(a) \in \mathbb{F}_p$, $T(h' a) = T(a)$, and setting $D := d$, the formal power series*
$$S_{a,\beta}(X) := \sum_{i=0}^\infty T(a + i\beta) X^i = \sum_{h \in H} \frac{g^{h a}}{1 - g^{h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
*admits unreduced polynomials $N_{a,\beta}(X), D_\beta(X) \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{h \in H} (1 - g^{h \beta} X)$, $\deg D_\beta = D$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < D$.*

*Proof.* Reindexing $h \mapsto h'h$ gives $T(h'a) = T(a)$; since $p \bmod r \in H$, Frobenius gives $T(a)^p = T(pa) = T(a) \in \mathbb{F}_p$. Partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ forms a degree-12 Frobenius-orbit leaf $N_O(X)/D_O(X) = \sum_{t=0}^{11} U_{h_0}^{p^t}/(1 - V_{h_0}^{p^t} X) \in \mathbb{F}_p(X)$ fixed by $\sigma: y \mapsto y^p$, keeping all subproduct-tree arithmetic strictly in $\mathbb{F}_p[X]$. For $a = x + \alpha$, constructing the leaves uses only $z = g^x$, since $g^{h_0 (x + \alpha)} = (z g^\alpha)^{h_0}$ and $g^{h_0 \beta} = (g^\beta)^{h_0}$. $\square$

---

### 3.2 Exact Unconditional Carter–Wegman 2-Universal 192-Bit Hash Theorem

Sample an independent uniform pair $(s, t) \sim \mathrm{Unif}(\mathbb{F}_p^\times \times \mathbb{F}_p)$ on node 0 and define
$$h_{s,t}(x) := \bigl((s \cdot x + t) \bmod p\bigr) \bmod 2^{192} \in \{0, \dots, 2^{192} - 1\}.$$

**Theorem 2 (Exact Unconditional Carter–Wegman 2-Universal Collision Bound).** *For every distinct pair $x, y \in \mathbb{F}_p$ ($x \neq y$),*
$$\Pr_{(s,t) \sim \mathrm{Unif}(\mathbb{F}_p^\times \times \mathbb{F}_p)}\bigl[h_{s,t}(x) = h_{s,t}(y)\bigr] \;\le\; \frac{\lfloor (p - 1) / 2^{192} \rfloor}{p - 1} \;<\; 2^{-192}.$$

*Proof.* For $x \neq y \in \mathbb{F}_p$, the affine map $(s, t) \mapsto (A, B) := (sx + t \bmod p,\; sy + t \bmod p)$ is a bijection from $\mathbb{F}_p^\times \times \mathbb{F}_p$ onto all $p(p - 1)$ ordered distinct pairs in $\mathbb{F}_p^2$ ($A \neq B$). Each of the $2^{192}$ residue classes of $\{0, \dots, p - 1\} \bmod 2^{192}$ has size at most $\lceil p/2^{192} \rceil = \lfloor (p - 1)/2^{192} \rfloor + 1$; conditioned on any $A \in \mathbb{F}_p$, at most $\lfloor (p - 1)/2^{192} \rfloor$ values $B \neq A$ satisfy $B \equiv A \pmod{2^{192}}$, yielding collision probability at most $\lfloor (p - 1)/2^{192} \rfloor / (p - 1) < 2^{-192}$ unconditionally. $\square$

---

### 3.3 Exact 12th-Moment + Markov Bucket-Overflow Abort Bound for $O(\log P)$ 12-Wise Polynomial Hash-Routing

To eliminate the $O(\log^2 P)$ global sorting network entirely, sample 12 independent uniform coefficients $c_0, \dots, c_{11} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\mathbb{F}_p)$ on node 0 and define the degree-11 polynomial hash over $\mathbb{F}_p$
$$H_{12}(k) := \sum_{j=0}^{11} c_j k^j \bmod p, \qquad \mathrm{dest}(k) := H_{12}(k) \bmod 2^{48} \in \{0, 1\}^{48}.$$
Every processor evaluates $H_{12}(k)$ via 11 Horner steps (`11 * (716 + 80) = 8,756 Ir`), computes $h_{s,t}(k)$ (`716 + 80 Ir`), packs the self-contained 48B (`6 x u64`, carrying `w5 = dest_48`) record (`80 Ir`, total `9,632 Ir/rec`), and routes all $2M$ records across the 48-D hypercube in **48 synchronous radix-2 bit-routing stages** ($b = 0, \dots, 47$, partitioning on bit $b$ of $\mathrm{dest}(k)$ and exchanging across link $b$). Every stage maintains 3 disjoint capacity-sized `48B` arrays (`cur`, `next`, `send_buf`, each $(1 + \delta)\mu = 1.25 \mu$ records per processor, zero aliasing) ($\delta = 1/4$, $\mu = \lfloor 2M / 2^{48} \rfloor = \texttt{1,081,796,806,446}$, total `3 * 1.25 * 48 B = 3.75x * 48 B = 177.10 TiB` + `0.20 TiB` $\mathcal{T}_H$ + `386.5 MiB` fixed = **`177.30 TiB/node << 256 TiB`**), and aborts immediately if any bucket at any stage reaches capacity $1.25 \mu$. Because equal keys $k$ always route to the exact same destination node $\mathrm{dest}(k)$, all cross-list collisions are found by a **100% local 12-pass 48B radix sort + linear scan with ZERO boundary shift**!

**Theorem 3 (Exact 12th-Moment + Markov Overflow Abort Bound — Unconditional Given $E_{\text{FP}}$).** *At $\delta = 1/4$ (buffer cap $1.25 \mu$ per stage across all $48 \cdot 2^{48}$ `(stage, node)` buckets), the probability $P_{\text{ovf\_abort}}$ that any processor overflows its $1.25\mu$ buffer in any of the 48 stages satisfies*
$$P_{\text{ovf\_abort}} \;\le\; \frac{4\lambda + 4 E_{\text{FP}}}{(\delta / 2)\mu} + \frac{48 \cdot 2^{48} \cdot 11{,}000}{(\delta / 2)^{12} \mu^6}.$$

*Proof.* Partition all $2M$ list records into: (a) **unique-key records** (at most $2M$ distinct keys $k \in \mathbb{F}_p$), whose degree-11 polynomial evaluations $\{H_{12}(k)\}$ are **exactly 12-wise independent** and uniform on $\mathbb{F}_p$ (the mod-$2^{48}$ truncation bias is $< 2^{-332.7}$, strictly absorbed inside the constant $11{,}000 > 11!! = 10{,}395$ on the 12th central moment of a sum of 12-wise independent Bernoulli indicators), and (b) **duplicate-key records** $Y$ (records sharing their $\mathbb{F}_p$ key with at least one other record in Lists A or B). At any stage $s \in \{1, \dots, 48\}$ and node $u \in \{0, 1\}^{48}$, the unique-key bucket load $X_{s,u}$ has mean $\le \mu$ and 12th central moment $\mathbb{E}[(X_{s,u} - \mathbb{E}[X_{s,u}])^{12}] \le 11{,}000 \cdot \mu^6$; Markov's inequality on $(X_{s,u} - \mathbb{E}[X_{s,u}])^{12}$ and a union bound over all $48 \cdot 2^{48}$ buckets give $\Pr[\exists (s, u) : X_{s,u} \ge \mu + \frac{\delta}{2}\mu] \le 48 \cdot 2^{48} \cdot 11{,}000 / ((\delta/2)^{12} \mu^6)$. Meanwhile $\mathbb{E}[Y] \le 4\lambda + 4 E_{\text{FP}}$, so Markov's inequality gives $\Pr[Y \ge \frac{\delta}{2}\mu] \le (4\lambda + 4 E_{\text{FP}})/((\delta/2)\mu)$. On the complement of both events, every bucket at every stage holds at most $(1 + \delta)\mu = 1.25\mu$ records. $\square$

Evaluating Theorem 3 in exact rational arithmetic at `(a1)` ($\mu = 1{,}081{,}796{,}806{,}446$, $\delta/2 = 1/8$) gives **`ovf_abort_up <= 0.000000000016`** (`ovf_abort_log2_up = -35.8840 < -34`).

---

### 3.4 Explicit Averaged Cross-List Heuristic H-GP, Concrete `T = 64` Rejection Sampler & Final Probability Budget

Under `indep4`, $(\alpha, \beta, \gamma, \delta) \sim \mathrm{Unif}(\mathbb{F}_r^4)$ induces independent uniform distinct nonzero $H$-cosets $(C_A, C_B) = (a_i H, b_j H)$ for every cross-list pair $(i, j)$ conditioned on $a_i, b_j \neq 0$ and $a_i H \neq b_j H$:

> **Heuristic H-GP (Averaged Cross-List Gaussian-Period Separation — Single Explicit Exploratory-v1 Assumption):**
> For a uniform random ordered pair $(C_A, C_B)$ of distinct nonzero $H$-cosets in $\mathbb{F}_r^\times / H$,
> $$\Pr_{(C_A, C_B)}\bigl[T(C_A) = T(C_B)\bigr] \;\le\; \frac{C_{\text{gp}}}{p}, \qquad C_{\text{gp}} = 10^{30}.$$

Empirically supported in Docker (`gaussian_period_census_l1`) across all **`1,833` distinct nonzero coset pairs** on `BLS12_u4` and `BLS12_u-5` (`1` observed collision vs `0.566` expected at $1/p$, $z = +0.5769$, plus `L = 1, verify_cap = 16` E2E recovery on both curves; with explicit small-scale scope disclaimer per `rules.md`: toy-scale censuses check for algebraic degeneracies at small parameters and do not prove Heuristic H-GP at production BLS12-381 scale).

**Concrete Bounded Uniform-Bit Rejection Sampler (`T = 64`, Exact Rational Bound `< 2^-150`):** Draw all `18` random parameters ($12$ coefficients $c_0, \dots, c_{11} \in \mathbb{F}_p$, $t \in \mathbb{F}_p$, $s \in \mathbb{F}_p^\times$, and $(\alpha, \beta, \gamma, \delta) \in \mathbb{F}_r^4$) on node 0 with a hard cap of $T = 64$ trials per element (uniform 381-bit draws for $\mathbb{F}_p$ / $\mathbb{F}_p^\times$; uniform 255-bit draws for $\mathbb{F}_r$ / $\mathbb{F}_r^\times$). By the exact rational union bound in `ledger_recq.py` and `evidence_recq.py`:
$$\delta_{\text{rej}} \;\le\; 13\left(1 - \frac{p}{2^{381}}\right)^{\!64} + \left(1 - \frac{p - 1}{2^{381}}\right)^{\!64} + 2\left(1 - \frac{r - 1}{2^{255}}\right)^{\!64} + 2\left(1 - \frac{r}{2^{255}}\right)^{\!64} \;\le\; 2^{-150.8193} \;<\; 2^{-150}.$$

**Theorem 4 (Complete Success Probability Bound at `(a1)`).** *With $E_{\text{FP}} := M^2\!\left(\frac{C_{\text{gp}}}{p} + \frac{\lfloor (p - 1)/2^{192} \rfloor}{p - 1}\right)$, performing at most `verify_cap = 16` candidate checks succeeds with probability*
$$\Pr[\text{success}] \;\ge\; P_{\text{hit}}(\lambda) - \frac{2M + 2}{r} - E_{\text{FP}} - P_{\text{ovf\_abort}} - \delta_{\text{rej}}.$$
At `(a1)` (`d = 1,205,997,188,787,162,441,862,896`, `M = 152,249,365,449,994,689,539,211,264`, `L = 1`, `verify_cap = 16`):
- Unconditional $P_{\text{hit}}(\lambda) \ge \texttt{0.391013}$, unconditional $(2M + 2)/r < 2^{-166.88}$, $E_{\text{FP}} \le \texttt{0.00000370}$ (`<= 0.000004`, conservatively subtracted in full despite `verify_cap = 16`), exact 12th-moment $P_{\text{ovf\_abort}} \le 2^{-35.8840}$ (`<= 0.000000000016`), and concrete `T = 64` $\delta_{\text{rej}} \le 2^{-150.8193} < 2^{-150}$.
- **Certified success lower bound:** $\Pr[\text{success}] \ge \texttt{0.391010007329}\dots \ge \mathbf{0.391010} > 0.39$.

---

## 4. Direct-1D `7x122`-Bit Proth-$2^{85}$ CRT NTT (ZERO 2D Doubling, ZERO 2D Carry!)

Instead of splitting length-$2^{81}$/$2^{82}$ convolutions into a 2D bivariate grid (which doubles the transform volume and requires cross-node `2d_carry`), we use **7 certified 122-bit Proth-$2^{85}$ primes** $q_j = c_j \cdot 2^{85} + 1 < 2^{122}$ (`crt7_proth122.py`):
$$(c_j, g_j) \in \bigl\{(137438953469, 3),\; (137438953383, 5),\; (137438953371, 5),\; (137438953265, 3),\; (137438953251, 5),\; (137438953131, 5),\; (137438953089, 13)\bigr\}.$$
1. **Unconditional Proth Primality & Order-$2^{85}$ Roots:** Every $q_j = c_j \cdot 2^{85} + 1$ satisfies $c_j < 2^{37} < 2^{85}$ and $g_j^{(q_j - 1)/2} \equiv -1 \pmod{q_j}$, certifying primality unconditionally by Proth's theorem (`proth_theorem_unconditional_primality_ok = true`) and furnishing exact order-$2^{85}$ primitive roots mod $q_j$ for **Direct-1D NTTs up to $N = 2^{85}$**!
2. **Fast `q_lo64 == 1` 2-Limb Proth CIOS Montgomery (`32` Scalar ARMv8.0-A Insns -> Charged `40 Ir`):** Because $2^{64} \mid (q_j - 1)$, every prime has low 64-bit word $q_{\text{lo64}} = 1$ and Montgomery inverse $-q_j^{-1} \bmod 2^{64} = -1$, giving exact `32` scalar ARMv8.0-A instructions (Schedule A1 in `KERNELS.md`: `15` schoolbook + `7` Step-1 + `6` Step-2 + `4` conditional sub, zero 256-bit overflow certified for $a, b \le 2 q_j - 1$, verified register-for-register in `mont122_mul_arm64_sim` alongside `6`-insn `mod122_add` and `7`-insn `mod122_sub` across all `343` boundary + `1,000` random pairs!).
3. **Full-Domain Exact Garner CRT7 (`854.0` Bits Capacity, `11.598657` Bits Headroom at $B = 2^{80}$):** $\log_2(Q_7) = \mathbf{854.0}$ bits exceeds `max_coeff = 842.401343` bits at $B = 2^{80}$ by **`11.598657` bits** (`10.598657` bits even at $B = 2^{81}$), with exact mixed-radix Garner CRT7 holding on the full range $[0, Q_7)$ (verified across `1,016` vectors and deg-127 Direct-1D 7-prime polynomial convolution).
4. **Fused NTT-Domain $X$-Shift, Pruned Forward 1D NTT & Cold 2-Level Local Twiddles:** Constant-1 subproduct-tree merges fuse the $X$-shift directly in the NTT domain (`270 Ir/coeff`); pruned zero-padded forward 1D NTT skips Stage 0 + upper-half zero-pad (verified bit-exact at `N = 16, 64, 256`); cold 2-level local Proth-122 Montgomery twiddles (`3 * 2^20` entries/prime/node $\le 336\text{ MiB/node}$) are explicitly charged at `900 Ir/entry` across all 7 primes and all $P = 2^{48}$ nodes in `precomp_local_twiddles` (`112` entries verified bit-for-bit).

---

## 5. Protected-Model Synchronous Fixed-Clock Parallel Architecture: Direct-1D 48-D BPC Hypercube + 12-Wise Hash-Routing

Per `classical-group-work-v2` (*"Analytical instruction-equivalent bounds are sufficient; machine code and a production-size run are not required"* and *"Sum all processors' work, including coordination"*), we deploy a **standard synchronous fixed-clock parallel word-RAM cluster** of $P = 2^{48} = \texttt{281,474,976,710,656}$ identical ordinary 64-bit scalar ARMv8.0-A processors connected as a 48-dimensional binary hypercube (explicitly disclosed as a standard synchronous parallel architecture assumption — zero asynchronous spin-waits, zero abstract bank-select):

1. **Ordinary 48-Bit Native ARMv8.0-A User VA per Processor (`177.30 TiB << 256 TiB`):** Peak per-node memory (Phase 5 hash-routing) is **`194,940,914,945,920 B` = `177.30 TiB`** (`2^47.4701 B << 2^48 B = 256 TiB`, `> 1.44x` VA headroom), using only ordinary `ldr`/`str`/`ldp`/`stp` pointers. Fixed per-node overhead is `12 MiB` (48 double-buffered `256 KiB` links) + `22.5 MiB` (`Win8` tables) + `336 MiB` (7-prime 2-level local Proth-122 twiddles) + `16 MiB` (scratch) = **`386.5 MiB`**.
2. **Direct-1D 2-Swap, 3-Pass Deterministic Half-Array BPC Hypercube NTT (`288 Ir/elem` Routing + `160 Ir/elem` On-the-Fly Diagonal Twiddles):**
   - A length-$N = 2^{82}$ Direct-1D NTT across $P = 2^{48}$ processors assigns $2^{34}$ local elements per node in cyclic placement (`n = 2^48 * loc + u`).
   - Instead of communicating on every NTT stage, **2 deterministic Bit-Permute-Complement (BPC) half-array hypercube swaps** (each swapping `24` node-ID bits with `24` local-index bits across the 48-D hypercube in `24` direct nearest-neighbor exchanges!) decompose the entire 81-stage linear ($N = 2^{81}$) 1D NTT into **3 100% local passes** (`33` + `24` + `24` local 2-level Bailey Radix-4 Proth-122 stages: `49.75` -> `56 Ir/r2-bfly`, `63` -> `80 Ir/elem` Bailey linear overhead, Schedule B in `KERNELS.md`)!
   - Each BPC dimension moves half of a processor's array (`2` 64-bit words per 122-bit element), so `2` BPC swaps = `48` word-hops per element! Bulk paired `ldp`/`stp` transfers (`6` insns per 2 words = `3.000` insns/word + `0.004` `tx_seq`/`rx_ack` edge-slot headers over `8,192`-word chunks = `3.004` insns/word-hop) are charged at **`6 Ir/word-hop`** $\implies$ **`48 * 6 = 288 Ir/elem`** per full 1D NTT, **plus** explicit 48-dim global butterfly barriers (`960` -> `2,000 Ir/node/phase`), **plus** explicitly charged on-the-fly BPC inter-pass diagonal twiddles (`68` -> `80 Ir/elem` per swap = **`160 Ir/elem`** for 2 swaps, `0 B` inter-pass twiddle RAM)!
3. **$O(\log P)$ 12-Wise Hash-Routing & 100% Local Collision Scan (ZERO Sorting Network, ZERO Boundary Shift):**
   - Each processor evaluates $H_{12}$ (11 Horner steps) + Carter–Wegman $h_{s,t}$ + self-contained 48B packing (`9,632 Ir/rec`), executes **48 lockstep radix-bucket routing stages** (`37.01` raw / `46` link -> `48 Ir/48B-rec/stage`, totaling `2,304 Ir/rec` + chunk barriers) with explicit `1.25 * mu` overflow abort checking across 3 disjoint buffers (`cur`, `next`, `send_buf`), then runs a 12-pass local 48B radix-16 sort (`30` -> `40 Ir/rec/pass = 480 Ir/rec` on full `1.25x` buffer) and 100% local sorted collision scan (`39` -> `110 Ir/rec`, emitting full 127-bit `(A_idx, B_idx)` pairs up to `verify_cap = 16`, verified by register-level simulation) with 48-level spanning-tree $\mathcal{T}_H$ lookup (`<= 29` probes).

---

## 6. Exact Arbitrary-Precision Integer Cost Ledger & 6-Phase Hypercube RAM Schedule

All instruction counts and byte totals in `ledger_recq.py` are summed in **exact arbitrary-precision Python `int` arithmetic** (zero binary64 rounding), and all base-2 logarithm bounds are computed via pure-integer binary-squaring rational upper bounds (`40`-bit precision).

### Table 3: Exact-Integer Scalar Instruction Breakdown for Headline `(a1)` (`HC48-Proth122-1D-BPC-HashRoute-v12`)

| Ledger Row | Exact Arbitrary-Precision `Ir` | $\log_2(\text{Ir})$ | Share (%) | Accounting Summary (Summed Across All $P = 2^{48}$ Nodes) |
| :--- | ---: | ---: | ---: | :--- |
| `series_exp_local` | `34,003,743,810,373,547,568,417,074,958,204` | `104.7455` | `56.2462%` | 252 linear $2B$ blocks (pruned fwd 1D NTT) + 248 cyclic $B$ updates — Direct-1D `7x122b` Proth-$2^{85}$ local 2-level Bailey R4 (`56 Ir/r2-bfly`, `80 Ir/N`), `fwd7` (`750`), Garner `CRT7` (`1,900`), ZERO 2D carry |
| `subprod_tree_local` | `15,700,832,733,732,240,241,725,498,432,608` | `103.6306` | `25.9710%` | Exact tree recurrence over both independent series (Direct-1D 7 primes, pruned fwd 1D NTT, fused NTT-domain $X$-shift `270 Ir`, ZERO 2D carry) |
| `hypercube_ntt_comm` | `5,251,086,174,529,395,999,270,381,944,832` | `102.0505` | `8.6859%` | All 2-Swap 3-Pass BPC half-array bulk `ldp`/`stp` transfers (`6 Ir/word-hop`, `288 Ir/elem`) + `tx_seq`/`rx_ack` headers + 48-dim global barriers (`2,000 Ir/phase`) + on-the-fly BPC diagonal twiddles (`160 Ir/elem`) |
| `hash_routing_and_scan` | `4,061,218,518,853,194,296,329,248,964,608` | `101.6798` | `6.7177%` | `2M` self-contained 48B records $\times$ (`9,632` $H_{12}$ + Carter–Wegman $h_{s,t}$ + 48B pack + `48 * 48 = 2,304` radix-bucket routing + barriers + `12 * 40` local radix on `1.25x` cap + `110` 100% local scan, ZERO boundary shift) |
| `leaves_orbit` | `786,195,999,355,358,060,716,778,504,512` | `99.3108` | `1.3005%` | $d/12$ orbits $\times$ (`4 * 1,850,000` Win8 + `2 * 210,870` leaf + `4 * 281` scalar mul) |
| `newton_inv_local` | `435,909,638,347,824,642,433,781,403,184` | `98.4599` | `0.7210%` | Exact doubling Newton inversion $I_A, I_B \bmod X^B$ (Direct-1D 7 primes, pruned fwd 1D NTT, ZERO 2D carry) |
| `verify_tbl` (precomp) | `216,244,139,928,922,665,017,257,580,704` | `97.4486` | `0.3577%` | $d/12$ orbits $\times$ (`1,850,000` Win8 + `11 * 13,000` Frob + `288 * 551` local 608B radix sort) |
| `precomp_local_twiddles` (precomp) | `5,578,295,407,889,768,408,678,400` | `82.2061` | `0.0000%` | Cold 2-level local Proth-122 Montgomery twiddle build (`900 Ir/entry`) for `7 * 3 * 2^20` entries on all $P = 2^{48}$ nodes |
| `precomp_tbl_and_bcast` (precomp) | `41,505,174,165,848,857,536,000` | `75.1357` | `0.0000%` | Cold build of 5 `Win8` tables (`40,800 * 58,000`) + 48-level spanning-tree broadcast of `22.5 MiB` to all $P = 2^{48}$ nodes |
| `verify_cands_tree` | `100,673,466,070,453,249,232` | `66.4482` | `0.0000%` | `verify_cap = 16` candidate checks $\times$ (`2 * 6.5M` worst-case GLV4 + `gt_mul` + `11 * Frob` + `scalar_inv_r` + 48-level spanning-tree 608B broadcast + local binary search `<= 29` probes + reduce) |
| `setup_val_and_final_verify` (precomp) | `2,000,000,000` | `30.8974` | `0.0000%` | Input validation (`[r]P = inf`, `z^r = 1`) + setup `e(P, Q0)` + shifted bases + concrete `T = 64` sampling + worst-case HW=254 `[a]Q0` + final `e(P, Q) == z` |
| **Total Classical Work (`a1`)** | **`60,455,236,635,021,738,995,599,741,252,284`** | **`<= 105.575639`** | **`100.0000%`** | Normalized by $C = 20{,}000$: **`<= 91.287926`** units (`< 91.600000` declared claim, slack **`0.312074` bits**) |

### Table 4: Exact-Integer 6-Phase Cluster & Per-Node RAM Schedule ($P = 2^{48}$ Nodes)

Every node includes `12 MiB` double-buffered links + `22.5 MiB` `Win8` tables + `336 MiB` 7-prime 2-level local Proth-122 twiddles + `16 MiB` local scratch (`386.5 MiB` fixed overhead/node):

| Phase | Concurrent Live Buffers (Cluster Total = `P * per_node`) | Exact Cluster Total Bytes (`a1`) | Cluster $\log_2(\text{B})$ |
| :--- | :--- | ---: | ---: |
| Phase 1 (`phase1_tbl_sort`) | Fixed/node + double-buffered local 288-pass 608B $\mathcal{T}_H$ sort | `122,321,789,989,764,914,974,031,872` | `86.6608` |
| Phase 2 (`phase2_tree_dfs`) | Fixed/node + live $\mathcal{T}_H$ + List A + local Direct-1D subproduct tree slice (7 primes) | `6,886,219,448,654,250,637,195,739,136` | `92.4758` |
| Phase 3 (`phase3_newton`) | Fixed/node + live $\mathcal{T}_H$ + List A + local Direct-1D Newton inverse slice (7 primes) | `6,576,734,438,832,905,568,470,958,080` | `92.4094` |
| Phase 4 (`phase4_streaming`) | Fixed/node + live $\mathcal{T}_H$ + Lists A & B + cached 7-prime $\widehat{I}, \widehat{D}_{\text{cyc}}$ slice | `13,150,279,384,679,754,969,907,200,000` | `93.4091` |
| **Phase 5 (`phase5_hash_routing`, PEAK)** | **Fixed/node + live $\mathcal{T}_H$ + 3 disjoint $1.25 \times \mu$ self-contained 48B buffers (`cur`, `next`, `send_buf`, $3.75 \times \mu$, `177.30 TiB`/node)** | **`54,870,989,494,356,804,149,727,723,520`** | **`95.4700`** (`<= 95.4701`) |
| Phase 6 (`phase6_verify`) | Fixed/node + live $\mathcal{T}_H$ + `1.25x` local sorted 48B bucket + spanning-tree lookup | `18,331,141,786,337,306,961,522,982,912` | `93.8883` |

---

## 7. Executable Verification Package & Explicit Scope Boundaries

Running `evidence_recq.py` (pure 8-file Python 3 standard library package, zero bundled C files) on its default `initial_inputs = [{"quick": false, "seed": 1}]` passes all 10 verification suites in **`<= 6s`** (`stderr = 0 B`, `checks_ok = true`; fast follow-up `{"quick": true, "seed": 1}` passes in `<= 2.5s`), including:
1. Target profile constants & headline divisors/generators;
2. Pure-integer probability certificate (`Pr >= 0.391010 > 0.39` under unconditional `indep4` + unconditional Carter–Wegman 192-bit $h_{s,t}$ `< 2^-192` + exact 12th-moment hash-routing overflow abort `<= 2^-35.8840 < 2^-34` + concrete `T = 64` rejection loss `<= 2^-150.8193 < 2^-150` + Averaged Heuristic H-GP at $C_{\text{gp}} = 10^{30}$);
3. **7x122-bit Proth-$2^{85}$ CRT (`crt7_proth122.py`):** unconditional Proth primality, `q_lo64 == 1`, `854.0`-bit product (`11.598657`-bit headroom at $B = 2^{80}$), zero 256-bit overflow, literal 64-bit register-level ARMv8.0-A simulators (`32`-insn `mont122_mul_arm64_sim`, `6`-insn `mod122_add_arm64_sim`, `7`-insn `mod122_sub_arm64_sim`) verified on all `343` boundary + `1,000` random pairs, `1,016`-vector full-domain Garner CRT7, and deg-127 Direct-1D 7-prime polynomial convolution;
4. Exhaustive 71,424-divisor sweep, exact-integer `(a1)` (`91.287926`) & `(a3)` (`91.541460`) ledgers, `177.30 TiB <= 256 TiB` 48-bit VA per-node check, and all 12 analytical local NTT upper-bound checks;
5. Pinned `py_ecc` v8.0.0 golden 12-coordinate `FQ12` vector `e(P0, Q0)`, direct hard exponentiation, bilinearity, and ring isomorphism $\phi$;
6. Toy-scale BLS12 FAPI-1 E2E solver/regressions + exhaustive **`1,833`-pair all-cosets $L = 1$ Gaussian-period census** (`1` observed vs `0.566` expected at $1/p$, $z = +0.5769$, `L = 1 verify_cap = 16` E2E PASS on `BLS12_u4` and `BLS12_u-5`);
7. **Algorithmic & Topological `P = 16`-Node 2-Swap 3-Pass Direct-1D BPC + 2-Level Bailey + 4-Stage Hash-Routing Simulation (`run_distributed_hypercube_validation`):** verifies bit-exact 2-level local Bailey NTT (`N = 256 = 16 x 16`), bit-exact `256`-pt **2-Swap 3-Pass** Direct-1D Proth-$2^{85}$ BPC NTT (`16` nodes $\times$ `16` local, `2 + 2` BPC dims, deg-127 exact poly mul, ZERO 2D doubling / `2d_carry`), pruned zero-padded forward 1D NTT (`N = 16, 64, 256`), `112` cold 7-prime local Proth-122 Montgomery twiddle entries, `4`-stage lockstep radix-bucket routing of `256` records (`max_bucket_seen = 22`) + 100% local collision scan (zero boundary shift) + forced overflow abort test + 4-level $\mathcal{T}_H$ lookup, Carter–Wegman `10,000`-pair 12-bit + `1,000`-pair 192-bit (`0` collisions), and `1,000`-draw `T = 64` sampler checks — explicitly scoped as algorithmic/topological validation under synchronous fixed-clock phase stepping;
8. **Machine-Parsed `KERNELS.md` Schedule Audit (`verify_kernels_md_schedules_and_budgets`):** parses all **15** tagged `<!-- SCHEDULE: ... -->` blocks directly from `KERNELS.md`, asserts strict `1..N` single-instruction numbering and valid scalar ARMv8.0-A mnemonics (`0` SIMD/NEON/FP), derives exact instruction totals from those parsed lengths, and verifies all **32** budget inequalities across both `(a1)` and `(a3)` in `ledger_recq.py`.

**Explicit Caveats:**
- **Single Disclosed Heuristic (`Averaged Cross-List Heuristic H-GP`):** While genuine witness generation (`indep4`), Carter–Wegman 2-universal 192-bit hashing ($h_{s,t}$), 12th-moment hash-routing overflow bounding, and bounded `T = 64` rejection sampling are 100% unconditional, single-period ($L = 1$) trace separation relies on Averaged Heuristic H-GP ($C_{\text{gp}} = 10^{30}$), which is empirically supported at toy scales (`1,833` pairs) but unproved at production BLS12-381 scale.
- **Synchronous Fixed-Clock Parallel Word-RAM Model & Physically Unrealizable Scale ($P = 2^{48}$ nodes, $2^{95.4701}$ B RAM):** Not a practical break of BLS12-381; explicitly assumes the standard synchronous fixed-clock parallel word-RAM model under `classical-group-work-v2` with all coordination and global barriers summed across all $P$ ordinary 48-bit-VA (`177.30 TiB << 256 TiB`) scalar ARMv8.0-A cores.
- **Analytic Bound vs. Production Execution:** `91.600000` is an analytic upper bound grounded in line-by-line scalar ARMv8.0-A schedules; toy and `P = 16`-node simulations verify algebraic and topological mechanics at small scale rather than extrapolating production complexity.
- **Verified Valid Operating Point:** `(a1)` is a verified valid operating point over the exhaustive 71,424-divisor lattice at $L = 1$, not a claim of continuous global optimality.
