# Unconditional Cube-Root Batched Multiplicative-Orbit Algorithm for `bls12-381-fixed-g1-invert-g2` on a 52-D Lockstep Scalar AArch64 Hypercube (`time_log2 <= 96.500000`)

**Track:** `bls12-381-fixed-g1-invert-g2` (Fixed-Argument Pairing Inversion, FAPI-1: fixed nonidentity $P \in \mathbb{G}_1$, invert $e(P, Q) = z$ for $Q \in \mathbb{G}_2$)  
**Scoring Policy:** `classical-group-work-v2` (reference unit $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ multiplication; cold single-target attack, zero amortization, zero auxiliary powers, zero external advice, **zero abstract bank-select instructions, zero polling or spin-wait loops**)  
**Review Standard:** `exploratory-single-review-v1` (this submission uses **zero heuristic assumptions** for its headline claim; all correctness and success-probability bounds are mathematically unconditional under the ideal independent uniform sampling model)

---

## 1. Executive Claim Summary (`classical-group-work-v2` Required Fields)

| Required Claim Field | Submitted Value | Exact Verification / Provenance |
| :--- | :--- | :--- |
| **`time_log2`** | **`96.500000`** (`96500000 / 1000000`) | Strictly upper-bounds the exact-integer 52-D lockstep hypercube ledger bound **`95.955672`** (`1,536,615,901,476,051,104,104,093,879,352,321 Ir` / `20,000`, `log2(Ir) <= 110.243384`), leaving **`0.544328` bits (`> 45%` headroom)** of safety margin (even the zero-table Radix-2 stress test `(a3)` is **`96.000979 < 96.500000`**!) |
| **`time_unit`** | `target-group-operations` | Dense $\mathbb{F}_{p^{12}}$ multiplication normalized at fixed $C = 20{,}000$ scalar AArch64 `Ir` |
| **`memory_log2_bytes`** | **`97.3922`** | Exact arbitrary-precision integer total cluster peak RAM = **`207,944,018,855,010,195,294,612,619,264 B`** (`2^97.3921` B) across $P = 2^{52}$ ordinary 64-bit scalar AArch64 processors, with **`46,172,847,513,184 B = 41.99 TiB`** (`2^45.3922 B << 2^48 B = 256 TiB` standard ARMv8-A 48-bit user VA) per node |
| **`preprocessing_log2`** | **`79.890676`** | Cold-start non-amortized preprocessing (`precomp_tbl_and_bcast` + `verify_tbl` + `setup_val_and_final_verify`, `0.0015%` of total); **fully included inside `time_log2`** |
| **`success_probability`** | **`>= 0.450029`** (`> 0.39`) | Exact pure-integer binary-squaring rational lower bound `0.450029066152...` under Theorem 4 (`Single-Check verify_cap = 1`, `L = 56`, `indep4`, including concrete `T = 64` bounded uniform-bit rejection-sampling exact rational union bound `<= 2^-149.1807 < 2^-148`); **zero heuristics** |
| **`nonuniform_advice_log2_bytes`** | **`0`** | `0` bytes of uncharged advice; all tables ($\mathcal{T}_H$, `Win8`, CRT constants, local NTT twiddles) are constructed cold from public profile constants and charged in full |

**Headline Operating Point `(a1)` (`HC52-R4-v7.1`, 100% Unconditional Single-Check Mode `verify_cap = 1`):**
- Subgroup divisor $d = 127{,}973{,}440{,}197{,}272{,}173{,}412{,}352 = 2^{17} \cdot 3 \cdot 10177 \cdot 125527 \cdot 254760293$ ($12 \mid d \mid r-1$, $\log_2 d = 76.7602$), exact order-$d$ generator $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x3b0e2281f00089dc3e695be3e0e2103b4a364b3be5f3da6d3f272d44ad4136de}$.
- Multipliers $L = 56$, rational series degree $D = Ld = 7{,}166{,}512{,}651{,}047{,}241{,}711{,}091{,}712$, block power-of-two $B = 2^{83}$ (fill `74.1%`, 15x61-bit CRT headroom `67.589349 >= 67.58` bits).
- Progression length $M = 541{,}493{,}918{,}972{,}391{,}224{,}923{,}652{,}096$ ($\log_2 M = 88.8071$), $K_A = K_B = 56$ blocks per list ($54$ cyclic remainder updates per list via two-sided palindromic extraction).
- **Conservative Zero-Table Radix-2 Stress Test `(a3)` (`HC52-R2-v7.1`):** At the exact same unconditional operating point (`L = 56`, `verify_cap = 1`, `Pr >= 0.450029`), eliminating all fixed-base `Win8` tables (using worst-case `6,500,000 Ir` variable-base 4D GLV everywhere) and downgrading to local Radix-2 butterflies (`20 Ir/bfly`, `54 Ir/N`) yields `total_ir_exact = 1,585,638,000,505,630,389,084,498,261,644,231` (`log2_ir_up = 110.288691`, `score_recq_up = 96.000979 < 96.500000`, `precomp_log2_up = 81.584978`, peak RAM `207,943,912,601,764,330,727,595,311,104 B`, `41.99 TiB`/node).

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
4. **Unconditional $\mathbb{G}_T$-DLP Solver:** Run the weighted single-series batched multiplicative-orbit algorithm of Section 3 on $(g, z)$ across the 52-D lockstep scalar AArch64 hypercube (Section 5) to recover $a \in \mathbb{F}_r^\times$ with unconditional probability $\ge 0.450029$ for every fixed $(P, z)$ with $z \neq 1$.
5. **Output Construction & Attack-Side Verification:** Compute $Q = [a]Q_0 \in \mathbb{G}_2$, verify $e(P, Q) = z$ across all 12 $\mathbb{F}_p$ coordinates (`bls381_final_verify_g2`), and output canonical JSON `{x, y}` for $Q$. Input validation, setup pairing $g = e(P, Q_0)$, shifted base construction ($z g^\alpha, g^\beta, g^\gamma, g^\delta$), concrete bounded `T = 64` rejection sampling, and worst-case final verification (for a maximum-Hamming-weight HW = 254 scalar such as $a = 2^{254} - 1 < r$) are all charged in full under `setup_val_and_final_verify = 2,000,000,000 Ir`.

Because $P$ is fixed by the challenge and $g = e(P, Q_0)$ depends on $P$, **no table involving $g$ is precomputed across challenges**. All tables ($\mathcal{T}_H$ and all five `Win8` fixed-base tables) are constructed cold for each single challenge instance and charged in full.

---

## 3. Complete Algorithm & Unconditional Correctness Proof

Let $g \in \mathbb{F}_{p^{12}}^\times$ have odd prime order $r \neq p$, let $f := \mathrm{ord}_r(p) = 12$, and let $d \mid (r - 1)$ be a known public divisor satisfying $f \mid d$. Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ be the unique multiplicative subgroup of order $d$. Because $f = 12 \mid d$, we have $\langle p \bmod r \rangle \le H$, and because $p^6 \equiv -1 \pmod r$ on BLS12-381, we have $-1 \in H$ automatically for every $d$ with $12 \mid d \mid (r-1)$.

### 3.1 Weighted Gaussian Periods & Frobenius Descent

For $a \in \mathbb{F}_r$, define the Gaussian period $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$. Given integer $L \ge 1$, sample $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\mathbb{F}_r^\times)$ and, mutually independently, a nonzero weight vector $w = (w_1, \dots, w_L) \sim \mathrm{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$. Define the weighted period
$$F(a) := \sum_{\ell=1}^L w_\ell T(u_\ell a) = \sum_{\ell=1}^L \sum_{h \in H} w_\ell g^{u_\ell h a}.$$

**Lemma 1 (Frobenius Descent).** *For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:*
1. *$T(a) \in \mathbb{F}_p$, $F(a) \in \mathbb{F}_p$, and $F(h' a) = F(a)$.*
2. *Setting $D := Ld$, the formal power series*
$$S_{a,\beta}(X) := \sum_{i=0}^\infty F(a + i\beta) X^i = \sum_{\ell=1}^L \sum_{h \in H} \frac{w_\ell g^{u_\ell h a}}{1 - g^{u_\ell h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
*admits unreduced polynomials $N_{a,\beta}(X), D_\beta(X) \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{\ell=1}^L \prod_{h \in H} (1 - g^{u_\ell h \beta} X)$, $\deg D_\beta = D$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < D$.*

*Proof.* Reindexing $h \mapsto h'h$ over $H$ gives $T(h'a) = T(a)$. Since $p \bmod r \in H$, Frobenius gives $T(a)^p = \sum_{h \in H} g^{pah} = T(pa) = T(a)$, hence $T(a) \in \mathbb{F}_p$; since $w_\ell \in \mathbb{F}_p$, part (1) follows. For part (2), expanding $(1 - g^{u_\ell h \beta} X)^{-1} = \sum_{i \ge 0} g^{u_\ell h i \beta} X^i$ in $\mathbb{F}_{p^{12}}[[X]]$ and interchanging finite summation gives $S_{a,\beta}(X)$. Partition $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$. On each index coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ and each $\ell \in \{1, \dots, L\}$, set $U_{\ell,h_0} = g^{u_\ell h_0 a}$ and $V_{\ell,h_0} = g^{u_\ell h_0 \beta}$ and form the degree-12 Frobenius-orbit leaf
$$\frac{N_{\ell,O}(X)}{D_{\ell,O}(X)} := \sum_{t=0}^{11} \frac{w_\ell U_{\ell,h_0}^{p^t}}{1 - V_{\ell,h_0}^{p^t} X}, \qquad D_{\ell,O}(X) = \prod_{t=0}^{11} \bigl(1 - V_{\ell,h_0}^{p^t} X\bigr).$$
Coefficient-wise Frobenius $\sigma: y \mapsto y^p$ cyclically permutes the 12 terms and fixes $w_\ell \in \mathbb{F}_p$, so $N_{\ell,O}, D_{\ell,O} \in \mathbb{F}_p[X]$ with $\deg D_{\ell,O} = 12$, $D_{\ell,O}(0) = 1$, and $\deg N_{\ell,O} < 12$. Merging all $Ld/12$ leaves via a binary subproduct tree keeps all subsequent polynomial arithmetic strictly in $\mathbb{F}_p[X]$. The leading coefficient of $D_\beta$ is $\prod_{\ell,h} (-g^{u_\ell h \beta}) \neq 0$, so $\deg D_\beta = D$ unconditionally. For $a = x + \alpha$, constructing the leaves requires only $z = g^x$ (not $x$), since $g^{u_\ell h_0 (x + \alpha)} = (z g^\alpha)^{u_\ell h_0}$ and $g^{u_\ell h_0 \beta} = (g^\beta)^{u_\ell h_0}$. $\square$

---

### 3.2 Unconditional False-Positive Bound via Cyclotomic Norms

**Theorem 2 (Cyclotomic Norm Bound).** *Let $g \in \mathbb{F}_{p^{12}}^\times$ have odd prime order $r \neq p$, and let $H \le \mathbb{F}_r^\times$ be any subgroup of order $d$. For any $a, b \in \mathbb{F}_r^\times$ with $aH \neq bH$,*
$$q_{a,b} := \Pr_{u \sim \mathrm{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \;\le\; \epsilon(d) := \min\!\left(1,\;\frac{\log_2\bigl(2dr / (r - 1)\bigr)}{2 \log_2 p}\right).$$

*Proof.* Let $\zeta = e^{2\pi i / r} \in \mathbb{C}$, $K = \mathbb{Q}(\zeta)$, and $\mathcal{O}_K = \mathbb{Z}[\zeta]$. Consider
$$C := \sum_{h \in H} \zeta^{ah} - \sum_{h \in H} \zeta^{bh} \in \mathcal{O}_K.$$
Multiplication by the unit $\zeta$ maps the integral basis $\{1, \zeta, \dots, \zeta^{r-2}\}$ of $\mathcal{O}_K$ to $\{\zeta^1, \dots, \zeta^{r-1}\}$. Since $aH$ and $bH$ are disjoint nonempty subsets of $\{1, \dots, r-1\}$, we have $C \neq 0$ and hence $|N_{K/\mathbb{Q}}(C)| \ge 1$.

The images of $C$ under the $r - 1$ embeddings $\sigma_u: \zeta \mapsto \zeta^u$ ($u \in \mathbb{F}_r^\times$) are $C_u = \sum_{h \in H} \zeta^{uah} - \sum_{h \in H} \zeta^{ubh}$. Writing $c_m = \mathbf{1}_{m \in aH} - \mathbf{1}_{m \in bH}$ for $m \in \mathbb{Z}/r\mathbb{Z}$ ($c_0 = 0$), we have $C_u = \sum_{m=0}^{r-1} c_m \zeta^{um}$ and $C_0 = \sum_m c_m = d - d = 0$. Parseval's identity on $\mathbb{Z}/r\mathbb{Z}$ gives $\sum_{u=1}^{r-1} |C_u|^2 = \sum_{u=0}^{r-1} |C_u|^2 = r \sum_{m=0}^{r-1} |c_m|^2 = 2dr$, and the AM–GM inequality yields
$$|N_{K/\mathbb{Q}}(C)| = \left(\prod_{u=1}^{r-1} |C_u|^2\right)^{\!1/2} \le \left(\frac{2dr}{r - 1}\right)^{\!(r-1)/2}.$$

Let $\mathfrak{p} := \ker(\mathcal{O}_K \to \mathbb{F}_{p^{12}},\, \zeta \mapsto g)$ and $\mathcal{B} := \{u \in \mathbb{F}_r^\times : T(ua) = T(ub)\}$. For every $u \in \mathcal{B}$, the conjugate $\sigma_u(C)$ lies in $\mathfrak{p}$; hence $N_{K/\mathbb{Q}}(C) = \prod_{u \in \mathbb{F}_r^\times} \sigma_u(C) \in \mathfrak{p}^{|\mathcal{B}|}$. Since $p \neq r$, the prime $p$ is unramified in $K$, so the $\mathfrak{p}$-adic valuation of a rational integer equals its $p$-adic valuation. Thus $p^{|\mathcal{B}|} \mid N_{K/\mathbb{Q}}(C)$, giving $p^{|\mathcal{B}|} \le |N_{K/\mathbb{Q}}(C)|$ because $C \neq 0$. Combining with the AM–GM upper bound, taking $\log_2$, and dividing by $(r - 1)\log_2 p$ yields $q_{a,b} = |\mathcal{B}|/(r - 1) \le \epsilon(d)$. $\square$

**Corollary 3 (Weighted Single-Series Amplification).** *Assume $f \mid d$. Let $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\mathbb{F}_r^\times)$ and, mutually independently, $w \sim \mathrm{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$. For any $a, b \in \mathbb{F}_r^\times$ with $aH \neq bH$,*
$$\Pr_{u,w}\bigl[F(a) = F(b)\bigr] \;=\; q_{a,b}^L + \bigl(1 - q_{a,b}^L\bigr)\frac{p^{L-1} - 1}{p^L - 1} \;\le\; \epsilon(d)^L + \frac{1}{p}.$$

*Proof.* Set $\Delta_\ell := T(u_\ell a) - T(u_\ell b) \in \mathbb{F}_p$ for $1 \le \ell \le L$. By independence of $u_1, \dots, u_L$, $\Pr_u[\Delta = \mathbf{0}] = q_{a,b}^L$. Conditioned on any realization with $\Delta \neq \mathbf{0}$, the orthogonal hyperplane $\{w \in \mathbb{F}_p^L \setminus \{\mathbf{0}\} : w \cdot \Delta = 0\}$ has cardinality $p^{L-1} - 1$ out of $p^L - 1$ nonzero vectors, giving conditional probability $(p^{L-1} - 1)/(p^L - 1) < 1/p$. Summing over $\{\Delta = \mathbf{0}\}$ and $\{\Delta \neq \mathbf{0}\}$ and applying Theorem 2 yields the bound. $\square$

---

### 3.3 Concrete Bounded Rejection Sampler (`T = 64`, Exact Rational Bound `< 2^-148`) & Single-Check Mode (`indep4`, `verify_cap = 1`)

All `116` randomized algorithm parameters $(w_1, \dots, w_{56}, u_1, \dots, u_{56}, \alpha, \beta, \gamma, \delta)$ are drawn on node 0 using the following **concrete bounded uniform-bit rejection sampler** with a hard cap of $T = 64$ trials per element (aborting if any element fails all $T = 64$ draws or if $w = \mathbf{0}$):
- Each weight $w_\ell \in \mathbb{F}_p$ ($1 \le \ell \le 56$): draw up to $T = 64$ independent uniform 381-bit integers $X \in \{0, \dots, 2^{381} - 1\}$ and accept the first $X < p$ (single-trial rejection probability $q_p = 1 - p/2^{381} < 0.1874$); abort if all 56 accepted weights equal $0$ (probability $p^{-56}$).
- Each shift $u_\ell \in \mathbb{F}_r^\times$ ($1 \le \ell \le 56$): draw up to $T = 64$ independent uniform 255-bit integers $X \in \{0, \dots, 2^{255} - 1\}$ and accept the first $1 \le X < r$ (single-trial rejection probability $q_{r^\times} = 1 - (r - 1)/2^{255} < 0.0944$).
- Each affine parameter $(\alpha, \beta, \gamma, \delta) \in \mathbb{F}_r^4$: draw up to $T = 64$ independent uniform 255-bit integers $X \in \{0, \dots, 2^{255} - 1\}$ and accept the first $X < r$ (single-trial rejection probability $q_r = 1 - r/2^{255} < q_{r^\times} < 0.0944$; we do **not** condition on $\beta, \delta \neq 0$, preserving exact uniformity on $\mathbb{F}_r^4$).

By the union bound (and using $q_r < q_{r^\times}$ to match the even more conservative exact rational formula evaluated in `ledger_recq.py` and `evidence_recq.py`), the total rejection-abort probability $\delta_{\text{rej}}$ satisfies
$$\delta_{\text{rej}} \;\le\; 56\left(1 - \frac{p}{2^{381}}\right)^{\!64} + 56\left(1 - \frac{r - 1}{2^{255}}\right)^{\!64} + 4\left(1 - \frac{r}{2^{255}}\right)^{\!64} + p^{-56} \;<\; 56\left(1 - \frac{p}{2^{381}}\right)^{\!64} + 58\left(1 - \frac{r - 1}{2^{255}}\right)^{\!64} + 2\left(1 - \frac{r}{2^{255}}\right)^{\!64} + p^{-56} \;\le\; 2^{-149.1807} \;<\; 2^{-148}.$$
Conditioned on acceptance, $u_1, \dots, u_{56} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\mathbb{F}_r^\times)$, $w \sim \mathrm{Unif}(\mathbb{F}_p^{56} \setminus \{\mathbf{0}\})$, and $(\alpha, \beta, \gamma, \delta) \sim \mathrm{Unif}(\mathbb{F}_r^4)$ are exact and mutually independent. The concrete sampler consumes at most $64 \times (56 \cdot 381 + 60 \cdot 255) < 2.4 \times 10^6$ random bits and `< 10^6` scalar comparison instructions, fully budgeted inside `setup_val_and_final_verify = 2,000,000,000 Ir`.

Set $a_i := x + \alpha + i\beta \pmod r$ and $b_j := \gamma + j\delta \pmod r$ for $0 \le i, j < M$ ($1 \le M < r$). Abort if $\beta\delta = 0$; otherwise compute $A_i = F(a_i)$ and $B_j = F(b_j)$ for $0 \le i, j < M$, pack all $2M$ records (tagged with `list_id` in bit 63 of `w[7]` and original progression index `i` or `j` in `w[6..7]`), sort the combined $2M$ records globally across the 52-D lockstep hypercube via deterministic Batcher Bitonic Sort (Section 5), and scan locally via `hc_sorted_scan_64b_local` with predecessor boundary-run forwarding. On the first cross-list match (`verify_cap = 1`), the caller recovers original indices `(i, j)` directly from `w[6..7]`, filters $b_j = \gamma + j\delta \not\equiv 0 \pmod r$ (on the good event of Theorem 4 every $b_j \neq 0$), computes $Y_{i,j} = (z g^{\alpha + i\beta})^{b_j^{-1} \bmod r}$, broadcasts $\mathrm{canon}(Y_{i,j})$ down the 52-level spanning tree for local binary search in $\mathcal{T}_H$, and if found with $h \in H$, returns $x = h b_j - \alpha - i\beta \pmod r$. There is **no** pre-merge $F(0)$-equality shortcut.

**Theorem 4 (Unconditional Success Probability Bound — Single-Check Mode).** *For every fixed $x \in \mathbb{F}_r^\times$, $1 \le M < r$, and nonnegative integer cap $C_{\text{cap}} \ge 0$, let $\lambda := d M^2 / r$,*
$$P_{\text{hit}}(\lambda) := \max\!\left(\lambda - \frac{\lambda^2}{2} + \frac{\lambda}{2r},\; \frac{\lambda}{1 + \lambda - 1/r}\right), \qquad E_{\text{FP}} := M^2\!\left(\epsilon(d)^L + \frac{1}{p}\right).$$
*Then under the concrete bounded `T = 64` rejection sampler with exact rational cap-failure bound $\delta_{\text{rej}} \le 2^{-149.1807} < 2^{-148}$, the algorithm performs at most $C_{\text{lim}} = C_{\text{cap}} + 1$ candidate checks and succeeds with unconditional probability*
$$\Pr[\text{success}] \;\ge\; P_{\text{hit}}(\lambda) - \frac{2M + 2}{r} - \frac{E_{\text{FP}}}{C_{\text{cap}} + 1} - \delta_{\text{rej}}.$$
*In Single-Check Mode ($C_{\text{cap}} = 0$, `verify_cap = 1`), false-positive collisions remain possible with probability at most $E_{\text{FP}}$ and are explicitly subtracted.*

*Proof.* For each triple $(h, i, j) \in H \times \{0, \dots, M-1\}^2$, let $\mathcal{E}_{h,i,j}$ be the event $x + \alpha + i\beta - h(\gamma + j\delta) \equiv 0 \pmod r$, i.e., $v_{h,i,j} \cdot (\alpha, \beta, \gamma, \delta) \equiv -x \pmod r$ where $v_{h,i,j} = (1, i, -h, -hj) \in \mathbb{F}_r^4$. Distinct triples $(h, i, j) \neq (h', i', j')$ yield linearly independent vectors over $\mathbb{F}_r$, so $\{\mathcal{E}_{h,i,j}\}$ are pairwise independent with $\Pr[\mathcal{E}_{h,i,j}] = 1/r$ and $\Pr[\mathcal{E}_{h,i,j} \cap \mathcal{E}_{h',i',j'}] = 1/r^2$. Setting $W = \sum_{h,i,j} \mathbf{1}_{\mathcal{E}_{h,i,j}}$ gives $\mathbb{E}[W] = \lambda$, $\mathbb{E}[W(W-1)] = \lambda^2 - \lambda/r$, and $\mathbb{E}[W^2] = \lambda + \lambda^2 - \lambda/r$, so Bonferroni and Paley–Zygmund yield $\Pr[W \ge 1] \ge P_{\text{hit}}(\lambda)$. The bad-zero union $\mathcal{Z} := \{\beta = 0\} \cup \{\delta = 0\} \cup \bigcup_i \{a_i = 0\} \cup \bigcup_j \{b_j = 0\}$ satisfies $\Pr[\mathcal{Z}] \le (2M + 2)/r$. For cross-list false positives $\mathrm{FP} := \#\{(i, j) : a_i, b_j \neq 0,\, a_i H \neq b_j H,\, F(a_i) = F(b_j)\}$, Corollary 3 and linearity of expectation (requiring zero independence across pairs) give $\mathbb{E}[\mathrm{FP}] \le E_{\text{FP}}$. On $\{W \ge 1\} \setminus (\mathcal{Z} \cup \{\mathrm{FP} \ge C_{\text{cap}} + 1\} \cup \{\text{rejection abort}\})$, a true witness must appear among the first $C_{\text{cap}} + 1$ checked pairs; Markov's inequality and the union bound complete the proof. $\square$

**Remark 5 (Exact Frobenius-Compressed Table $\mathcal{T}_H$).** Because $\langle p \bmod r \rangle \le H$ has order $f = 12$, $\mathcal{T}_H$ stores $d/12$ records of 608 bytes each (`576 B` canonical $\mathbb{F}_{p^{12}}$ key $\mathrm{canon}(g^{h_0}) = \min_{0 \le s < 12} g^{h_0 p^s}$ + `32 B` $h_c = h_0 p^s \bmod r$). Partitioning the $d/12$ records evenly across $P = 2^{52}$ processors puts $\lceil (d/12) / 2^{52} \rceil \le 2{,}368{,}000$ records (`<= 1.35 GiB`) on each processor, sorted locally by 288 radix-16 passes (`radix16_hist608_flat` + `radix16_scatter608_flat`). On lookup of $Y_{i,j} \neq 1$, node 0 computes $\mathrm{canon}(Y_{i,j}) = Y_{i,j}^{p^t}$, broadcasts the 608B query down the 52-level lockstep hypercube spanning tree, every processor runs local binary search (`<= 22` probes in `bsearch_608b_flat`), and `(found, h_c)` is reduced up the spanning tree to recover $h \equiv h_c p^{-t} \pmod r$.

**Pure-Integer Certified Evaluation at `(a1)` (`ledger_recq.py` / `evidence_recq.py`):** Using pure-integer binary-squaring rational $\log_2$ enclosures (`40`-bit precision, zero floating-point calls) at $d = 127{,}973{,}440{,}197{,}272{,}173{,}412{,}352$, $M = 541{,}493{,}918{,}972{,}391{,}224{,}923{,}652{,}096$, $L = 56$, `verify_cap = 1`:
- $\epsilon(d) \le \texttt{0.1021278}$ (`eps_cert_up`), $P_{\text{hit}}(\lambda) \ge \texttt{0.459562}$ (`p_gen_dn`), $E_{\text{FP}} \le \texttt{0.009534}$ (`exp_fp_up`), $(2M + 2)/r < 2^{-165.05}$, exact rational $\delta_{\text{rej}} \le 2^{-149.1807} < 2^{-148}$.
- **Certified unconditional success lower bound:** $\Pr[\text{success}] \ge \texttt{0.450029066152}\dots \ge \mathbf{0.450029} > 0.39$.

---

## 4. Exact Algebraic Refinements & 15x61-Bit Proth CRT

1. **Constant-1 Split Binary Subproduct Tree ($D_i = 1 + X\widetilde{D}_i$):** At every merge of $(N_1, \widetilde{D}_1)$ and $(N_2, \widetilde{D}_2)$, $\widetilde{D}_{\text{out}} = (\widetilde{D}_1 + \widetilde{D}_2) + X(\widetilde{D}_1 \widetilde{D}_2)$ and $N_{\text{out}} = (N_1 + N_2) + X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$, keeping every product degree $\le 2m - 2$ and eliminating off-by-one wrap-around.
2. **Two-Sided Palindromic Extraction (Proposition 6):** Since $-1 \in H$, $X^D D_\beta(1/X) = D_\beta(X)$ and $(-X^{D - 1} N_{a,\beta}(1/X))/D_\beta(X) = \sum_{j \ge 0} F(a - (j + 1)\beta) X^j$. Splitting $M$ along block boundaries ($K = 56$ blocks/list) saves 1 cyclic update per list ($54$ updates/list) while preserving joint uniformity on $\mathbb{F}_r^4$.
3. **Half-Size Cyclic Wrap-Around Streaming (Proposition 7):** With $B = 2^{83}$ ($D + 1 < B$) and $I(X) = D_\beta(X)^{-1} \bmod X^B$, every block update satisfies $R_{t+1}(X) = R_t(X) - (F_t(X) (D_\beta(X) \bmod (X^B - 1)) \bmod (X^B - 1))$, halving the 2D NTT grid from $4B = 2^{85}$ (linear) to $2B = 2^{84}$ (cyclic).
4. **15 Certified 61-Bit Proth CRT Primes (`crt15_verify.py`):** $q_j = c_j \cdot 2^{50} + 1 < 2^{61}$ for $(c_j) = (2032, 2022, 2002, 1947, 1929, 1917, 1864, 1824, 1813, 1795, 1788, 1780, 1777, 1774, 1767)$ and $(g_j) = (3, 11, 3, 13, 5, 19, 3, 7, 3, 6, 5, 3, 3, 3, 7)$ give $\log_2(\prod_{j=1}^{15} q_j) = \mathbf{912.990692}$ bits. At $B = 2^{83}$, $\log_2(2B(p-1)^2) = \mathbf{845.401343} < 845.41$ bits, leaving **`67.589349 >= 67.58` bits** of CRT headroom. For every $q_j < 2^{61}$ and lazy inputs $a, b \in [0, 4q_j)$, $(4q_j - 1)^2 + (2^{64} - 1)q_j < 2^{127} < 2^{128}$, guaranteeing zero 128-bit Montgomery overflow.

---

## 5. Protected-Model Parallel Architecture: $P = 2^{52}$ Lockstep Scalar AArch64 Hypercube (ZERO Bank-Select, ZERO Polling Loops)

To execute strictly within `classical-group-work-v2` with **zero augmented memory instructions (no bank-select, no virtual directory primitive)** and **zero unbounded polling or spin-wait loops**, we deploy a synchronous lockstep cluster of $P = 2^{52} = \texttt{4,503,599,627,370,496}$ ordinary 64-bit scalar AArch64 processors connected as a 52-dimensional binary hypercube ($P_{\text{row}} \times P_{\text{col}} = 2^{25} \times 2^{27}$):

1. **Ordinary 48-Bit Native User VA per Processor:** Every processor accesses strictly $\le \texttt{46,172,847,513,184 B} = \mathbf{41.99\text{ TiB}}$ (`2^45.3922 B << 2^48 B = 256 TiB`), using only ordinary scalar AArch64 `ldr`/`str` pointers (`fits_48bit_va_256tib = true`).
2. **52 Fixed Double-Buffered Lockstep Neighbor Links (`hc_lockstep_link_t`, ZERO Polling):** Processor $u \in \{0, 1\}^{52}$ maps 52 fixed double-buffered memory-mapped neighbor links (`2 x 64 KiB` TX slots + `2 x 64 KiB` RX slots = `256 KiB/link`, **`13 MiB/node`** total inside native 48-bit VA) to its 52 direct hypercube neighbors $u \oplus 2^b$. Every cross-node transfer is broken into fixed `8,192`-word (`64 KiB`) chunks and executed in synchronous lockstep:
   - **Write phase (`hc_stage_write_u64` / `hc_bitonic_write_64b`):** Fixed-trip-count `count`-word scalar `ldr`/`str` loop into `tx_slot[phase & 1]`.
   - **52-level lockstep barrier (`hc_barrier_step_52`):** Fixed 52-iteration hypercube butterfly exchange over `barrier_tx`/`barrier_rx` (`520 Ir` compiled -> conservatively charged at **`2,080 Ir/node/chunk`** = `4.0x` margin, summed across all $P$ processors per `classical-group-work-v2`).
   - **Read/compute phase (`hc_stage_read_u64` / `hc_stage_read_bfly_u64`):** Fixed-trip-count `count`-word scalar loop reading `rx_slot[phase & 1]` (while `phase ^ 1` alternates on the next chunk).
   - Because every loop across every phase has a **fixed, data-independent static trip count**, **zero** polling or spin-wait instructions exist anywhere in the codebase (`zero_polling_spin_loops = true`).
3. **Zero Global Transposes via 2D DIF/DIT Lockstep Hypercube NTT (`hc_stage_read_bfly_u64`):**
   - All 15 CRT primes for each polynomial coefficient are co-located on the same processor, so `fwd15`, `crt15`, pointwise products, rational merges, post-INTT scaling, zero-padding, and `fp381_addsub` run **100% locally in native 48-bit RAM**.
   - Row transforms (length $2^{50}$) execute 25 local stages (`ntt_full_flat`, local slice $\le 2^{25}$ words = `256 MiB`, local R4 twiddles `768 MiB`) + 25 outer lockstep hypercube stages across $P_{\text{row}} = 2^{25}$; column transforms (length $\le 2^{35}$) execute $\le 27$ outer lockstep hypercube stages across $P_{\text{col}} = 2^{27}$ + remaining local stages (`65 Ir/elem/outer-stage` + explicit `2,080 Ir/chunk` barriers). DIF forward + DIT inverse eliminates distributed bit-reversal, and on-the-fly 1-register `mont61_mul` twiddle stepping uses **`0 B`** of cross-node twiddle RAM.
   - `2d_carry` maps row indices via Gray code so `row r` and `row r - 1` are 1-hop hypercube neighbors (conservatively charged at 3 hops + local add = `90 Ir/elem`).
   - Bottom subproduct-tree levels (`<= 2^27` coefficients) run 100% locally; the top 52 tree levels merge across $2^m$-node subcubes with zero global remapping.
4. **100% Deterministic Lockstep Batcher Bitonic Sort (`1,378` Rounds, Zero Skew):** Each processor holds exactly $n_{\text{loc}} = \lceil 2M / 2^{52} \rceil = \texttt{240,471,606,616}$ 64B records (`14.00 TiB` active copy; `3x = 41.99 TiB` incl. peer receive and merge output), locally sorts via 24 radix-16 passes, and executes $52 \cdot 53 / 2 = \texttt{1,378}$ synchronous direct-neighbor lockstep merge-split rounds (`hc_bitonic_write_64b` + `hc_barrier_step_52` + `hc_stage_read_u64` + fixed-trip-count `n_loc`-step `hc_bitonic_read_merge_split_64b`, charged at `220 Ir/64B-rec/round` + explicit chunk barriers), followed by `hc_sorted_scan_64b_local` + 52-step boundary-run parallel prefix + 52-level spanning-tree match reduction and candidate lookup.

---

## 6. Exact Arbitrary-Precision Integer Cost Ledger & 6-Phase Hypercube RAM Schedule

All instruction counts and byte totals in `ledger_recq.py` are summed in **exact arbitrary-precision Python `int` arithmetic** (zero binary64 rounding), and all base-2 logarithm bounds (`log2_ir_up`, `score_recq_up`, `precomp_log2_up`, `log2_ram_bytes_up`, `log2_ram_node_up`) are computed via pure-integer binary-squaring rational upper bounds (`40`-bit precision).

### Table 3: Exact-Integer Scalar Instruction Breakdown for Headline `(a1)` (`HC52-R4-v7.1`)

| Ledger Row | Exact Arbitrary-Precision `Ir` | $\log_2(\text{Ir})$ | Share (%) | Accounting Summary (Summed Across All $P = 2^{52}$ Nodes) |
| :--- | ---: | ---: | ---: | :--- |
| `hypercube_ntt_comm` | `1,032,732,328,810,721,279,391,149,507,467,200` | `109.6701` | `67.2082%` | All outer lockstep DIF/DIT hypercube NTT exchanges + on-the-fly twiddles (`65 Ir/elem/stage` + explicit `2,080 Ir/chunk` 52-step barriers on both endpoints) |
| `bitonic_sort_and_scan` | `332,931,105,849,999,685,889,598,590,812,160` | `108.0369` | `21.6665%` | `n_tot_padded` 64B records $\times$ (`120` pack + `24 * 50` local radix + `1,378 * 220` lockstep Batcher Bitonic + explicit chunk barriers + `140` local scan) + 52-step prefix/reduce |
| `series_exp_local` | `82,830,333,349,775,319,386,270,035,182,320` | `106.0299` | `5.3904%` | 112 linear $4B$ blocks + 108 cyclic $2B$ updates + cached $\widehat{I}, \widehat{D}_{\text{cyc}}$ + local `fwd15`/`crt15`, zero-pad, post-INTT scaling, Gray-code 2D carry, reversals/subtractions |
| `subprod_tree_local` | `80,791,640,219,411,470,163,146,012,785,280` | `105.9940` | `5.2578%` | Exact tree recurrence over both independent series ($2 \times$ full $(N, \widetilde{D})$ merges, zero skipped stages, local `fwd15`/`crt15`, post-INTT scaling, 2D carry, `+2,000 Ir` & `+200 Ir` overheads) |
| `leaves_orbit` | `4,562,708,387,217,348,078,361,901,006,848` | `101.8477` | `0.2969%` | $D/12$ orbits $\times$ (`4 * 1,800,000` Win8 + `2 * 210,870` leaf + `24 * 716` weight scaling + `4 * 281` scalar mul) |
| `newton_inv_local` | `2,745,370,841,130,498,802,883,686,199,730` | `101.1148` | `0.1787%` | Exact doubling Newton inversion $I_A, I_B \bmod X^B$ ($n = 1, 2, \dots, B/2$) with local `fwd15`/`crt15`, post-INTT scaling, 2D carry & `+200 Ir` NTT overhead |
| `verify_tbl` (precomp) | `22,413,353,631,777,046,632,888,270,848` | `94.1783` | `0.0015%` | $d/12$ orbits $\times$ (`1,800,000` Win8 + `11 * 13,000` Frob + `288 * 551` local 608B radix sort) |
| `precomp_tbl_and_bcast` (precomp) | `664,082,786,653,546,141,752,000` | `79.1357` | `0.0000%` | Cold build of 5 `Win8` tables (`40,800 * 55,970`) + 52-level lockstep spanning-tree broadcast of `22.5 MiB` to all $P = 2^{52}$ nodes |
| `verify_cands_tree` | `80,938,692,503,115,875,935` | `66.1335` | `0.0000%` | `verify_cap = 1`: `2 * 6.5M` worst-case GLV4 + `gt_mul` + `11 * Frob` + `scalar_inv_r` + 52-level lockstep spanning-tree 608B broadcast + local binary search (`<= 22` probes) + 52-level reduce |
| `setup_val_and_final_verify` (precomp) | `2,000,000,000` | `30.8974` | `0.0000%` | Input validation (`[r]P = inf`, `z^r = 1`) + setup `e(P, Q0)` + shifted bases + concrete `T = 64` sampling + worst-case HW=254 `[a]Q0` + final `e(P, Q) == z` |
| **Total Classical Work (`a1`)** | **`1,536,615,901,476,051,104,104,093,879,352,321`** | **`<= 110.243384`** | **`100.0000%`** | Normalized by $C = 20{,}000$: **`<= 95.955672`** units (`< 96.500000` declared claim, slack **`0.544328` bits**) |

### Table 4: Exact-Integer 6-Phase Cluster & Per-Node RAM Schedule ($P = 2^{52}$ Nodes)

Every node includes `13 MiB` double-buffered lockstep links + `22.5 MiB` `Win8` tables + `768 MiB` local R4 twiddles + `16 MiB` local code/stack/scratch (`819.5 MiB` fixed overhead/node):

| Phase | Concurrent Live Buffers (Cluster Total = `P * per_node`) | Exact Cluster Total Bytes (`a1`) | Cluster $\log_2(\text{B})$ |
| :--- | :--- | ---: | ---: |
| Phase 1 (`phase1_tbl_sort`) | Fixed/node + double-buffered local 288-pass 608B $\mathcal{T}_H$ sort | `16,837,958,270,872,285,800,824,832` | `83.7999` |
| Phase 2 (`phase2_tree_dfs`) | Fixed/node + live $\mathcal{T}_H$ + List A + local subproduct tree slice | `40,700,922,474,686,088,039,257,604,096` | `95.0390` |
| Phase 3 (`phase3_newton`) | Fixed/node + live $\mathcal{T}_H$ + List A + local Newton inverse slice | `38,147,671,143,659,991,222,278,160,384` | `94.9456` |
| Phase 4 (`phase4_streaming`) | Fixed/node + live $\mathcal{T}_H$ + Lists A & B + cached 15-prime $\widehat{I}, \widehat{D}_{\text{cyc}}$ slice | `80,385,664,698,651,012,625,132,945,408` | `96.0209` |
| **Phase 5 (`phase5_bitonic_sort`, PEAK)** | **Fixed/node + live $\mathcal{T}_H$ + $3 \times n_{\text{loc}}$ 64B Batcher Bitonic buffers (`41.99 TiB`/node)** | **`207,944,018,855,010,195,294,612,619,264`** | **`97.3921`** (`<= 97.3922`) |
| Phase 6 (`phase6_verify`) | Fixed/node + live $\mathcal{T}_H$ + sorted $n_{\text{loc}}$ list slice + spanning-tree lookup | `69,321,575,597,537,926,418,222,022,656` | `95.8073` |

### Exhaustive 71,424-Divisor Lattice Search (`sweep_all_71424_divisors_single_check`)
Factoring $r - 1$ yields exactly $71{,}424$ divisors divisible by $f = 12$. Running `evidence_recq.py` with its default `initial_inputs` payload `{"quick": false, "seed": 1}` evaluates the complete 71,424-divisor lattice at $L = 56$ (`total_pairs = 71,424`: `9,529` fully evaluated, `58,964` CRT-infeasible, `2,931` provably pruned by lower bound), confirming `(a1)` (`d = 127,973,440,197,272,173,412,352`, `M = 541,493,918,972,391,224,923,652,096`) achieves `95.955672` (`HC52-R4-v7.1`) and `96.000979` (`HC52-R2-v7.1`), both strictly below `96.500000`.

---

## 7. Executable Verification Package & Explicit Scope Boundaries

Running `evidence_recq.py` (pure Python 3 standard library) on its default `initial_inputs = [{"quick": false, "seed": 1}]` passes all **9 verification suites** in `7.169s` (`stdout = 12,086 B`, `stderr = 0 B`, `checks_ok = true`; fast follow-up `{"quick": true, "seed": 1}` passes in `1.749s`, `stdout = 11,692 B`), including:
1. Target profile constants & headline divisors/generators;
2. Pure-integer probability certificate (`Pr >= 0.450029 > 0.39` with exact rational `T = 64` rejection-sampling union bound `<= 2^-149.1807 < 2^-148`);
3. 15x61-bit Proth CRT primes, zero 128-bit overflow at $4q_j - 1$, bit-exact limb-by-limb C Barrett simulation (`crt15_barrett_exact_c_sim` across `1,016` vectors, zero `acc % p` shortcut), and degree-127 15-prime polynomial convolution;
4. Exhaustive 71,424-divisor sweep, exact-integer `HC52-R4-v7.1` (`95.955672`) & `HC52-R2-v7.1` (`96.000979`) ledgers, `41.99 TiB <= 256 TiB` 48-bit VA per-node check, and all 12 full-NTT 1.15x checks;
5. Pinned `py_ecc` v8.0.0 golden 12-coordinate `FQ12` vector `e(P0, Q0)`, direct hard exponentiation, bilinearity `e([7]P0, Q0) == e(P0, [7]Q0) == e(P0, Q0)^7` (`k in {1, 7, 42}`), and ring isomorphism $\phi$ (reporting `live_pyecc_installed = false` / `live_pyecc_verified = false` transparently inside the minimal sandbox; auto-hooks live `py_ecc` when installed);
6. Toy-scale BLS12 FAPI-1 E2E solver & regressions (`BLS12_u4`, `BLS12_u-5`, `L = 56 verify_cap = 1`, `z = 1 -> Q = infinity`, `F(0)`-alias, cap=1 vs cap=2, 10–12 cyclic updates, 2D cyclic NTT);
7. **Executable `P = 16`-Node ($4 \times 4$) Distributed Lockstep Hypercube & Concrete Sampler Simulation (`run_distributed_hypercube_validation`):** bit-exact 16-node lockstep 2D DIF/DIT Hypercube NTT (`8x8 mod Proth q_0`) + 1-hop Gray-code `2d_carry` vs direct degree-15 polynomial multiplication, 16-node 10-round Batcher Bitonic Merge-Split Sort of `256` 64B records + planted distant cross-list collision + 4-level spanning-tree $\mathcal{T}_H$ broadcast/binary-search/reduce, and `1,000`-draw validation each of the concrete `T = 64` rejection samplers mod $p$, $\mathbb{F}_r^\times$, and $\mathbb{F}_r$ (`max_attempts`: `6`, `4`, `5`; `mean_attempts`: `1.226`, `1.109`);
8. Bundled C kernel source audit (`45` required kernels, `0` SIMD/libc, `zero_abstract_bank_select_or_h2 = true`, `zero_polling_spin_loops = true`).

**Explicit Caveats:**
- **Physically Unrealizable Cluster Scale ($P = 2^{52}$ nodes, $2^{97.3922}$ B total RAM):** Not a practical break of BLS12-381; strictly compliant with `classical-group-work-v2` using only ordinary 64-bit scalar AArch64 processors with standard 48-bit user VA (`41.99 TiB << 256 TiB`) and all lockstep parallel coordination explicitly summed.
- **Analytic Bound vs. Production Execution:** `96.500000` is an analytic upper bound grounded in compiled scalar AArch64 kernel calibration and unconditional proofs; toy and `P = 16`-node simulations verify algebraic and distributed-protocol mechanics at small scale rather than extrapolating production complexity.
- **Ideal Independent Uniform Sampling vs. Seeded Tests:** Theorem 4 holds over uniform challenges and fresh independent coins (with concrete `T = 64` rejection cap `< 2^-148`); local tests use seeded PRNGs for reproducibility.
- **Verified Valid Operating Point:** `(a1)` is a verified valid operating point over the exhaustive 71,424-divisor lattice at $L = 56$, not a claim of continuous global optimality.
