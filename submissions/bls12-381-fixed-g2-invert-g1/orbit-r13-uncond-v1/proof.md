# Unconditional Cube-Root-Scale Batched Multiplicative-Orbit Collisions for `bls12-381-fixed-g2-invert-g1` (`recover-P`)

## 1. Claim Summary (`classical-group-work-v2`)

This submission presents an unconditional classical algorithm at a concrete verified operating point for the production `bls12-381-fixed-g2-invert-g1` (`recover-P`, FAPI-2) target. It uses zero STNFS or smoothness heuristics, zero auxiliary powers, and zero uncharged advice. Every probability bound is certified in pure integer / rational arithmetic (including the abort probability of bounded exact rejection sampling, so the work bound is a strict worst-case bound), and every work bound is an analytical scalar AArch64 instruction upper bound normalized by the fixed dense-$\mathbb{F}_{p^{12}}$ reference unit $C = 20{,}000$.

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `95.500000` | Strict upper bound over computed `95.294541` (`+0.205459` bits / `+15.3%` global reserve) |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ mul |
| `memory_log2_bytes` | `96.857340` | Upward-rounded supplementary exact-integer 6-phase peak RAM (`Phase 5`); physically unrealizable |
| `preprocessing_log2` | `82.328805` | Upward-rounded upper bound included inside `time_log2` (canonical `{g^h}` table + online setup) |
| `success_probability` | `0.450029` | Exact rational lower bound `0.45002901... >= 0.39` over uniform $(Q, z)$ and fresh coins |
| `nonuniform_advice_log2_bytes` | `0.000000` | Zero uncharged advice (`log2(max(1, 0)) = 0`); all parameters constructed online from $(p, r)$ |

All work is single-target and cold-start (no amortization across targets).

---

## 2. Exact FAPI-2 (`recover-P`) Reduction and Edge-Case Handling

Let $(p, r, u_{\mathrm{bls}}, P_0, Q_0)$ be the public BLS12-381 parameters from `target-profile.json`:
- $p = \texttt{0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab}$ (381-bit prime),
- $r = \texttt{0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001}$ (255-bit prime),
- $u_{\mathrm{bls}} = -\texttt{0xd201000000010000}$,
- $\mathbb{F}_{p^2} = \mathbb{F}_p[i]/(i^2 + 1)$ and $E_2: y^2 = x^3 + 4(1 + i)$,
- $e(P, Q) := \texttt{py\_ecc.optimized\_bls12\_381.pairing}(Q, P, \texttt{final\_exponentiate=True})$ (pinned `py_ecc` v8.0.0, taking $\mathbb{G}_2$ first, using positive loop count $|u_{\mathrm{bls}}| = \texttt{0xd201000000010000}$ without an extra sign inversion).

Given challenge $(Q, z)$:
1. **Input validation:** Canonically decode $Q \in \mathbb{G}_2$ and $z \in \mathbb{F}_{p^{12}}$. Verify $Q \neq \infty$, $Q$ lies on $E_2$, $[r]Q = \infty$, $z \neq 0$, and $z^r = 1$.
2. **Identity target ($z = 1$):** Return $P = \infty$ (`null`) immediately; $e(\infty, Q) = 1 = z$ holds with probability $1$ and $O(1)$ work.
3. **Reduction to $\mathbb{G}_T$-DLP:** Since $Q \in \mathbb{G}_2 \setminus \{\infty\}$ and $r$ is prime, $Q = [b]Q_0$ for a unique $b \in \{1, \dots, r-1\}$. By bilinearity and non-degeneracy of the optimal Ate pairing, $g := e(P_0, Q) = e(P_0, Q_0)^b$ is a primitive $r$-th root of unity in $\mathbb{G}_T = \mu_r \subset \mathbb{F}_{p^{12}}^\times$ for every valid challenge $Q$. Hence for any $z \in \mathbb{G}_T \setminus \{1\}$, there exists a unique $a \in \{1, \dots, r-1\}$ such that $g^a = z$.
4. **Recovery and verification:** Solve $g^a = z$ in $\mathbb{G}_T$ using the unconditional algorithm below (which depends only on $(g, z)$ and never on $b$), compute $P := [a]P_0 \in \mathbb{G}_1$, verify $e(P, Q) = z$ directly, and canonically encode $P$. By bilinearity, $e([a]P_0, Q) = e(P_0, Q)^a = g^a = z$ for the exact supplied $Q$.

---

## 3. Algorithm Specification

### 3.1 Multiplicative Subgroup $H$ and Frobenius Descent (Lemma 1)

For BLS12-381, the prime factorization of $r - 1$ is
$$r - 1 = 2^{32} \cdot 3 \cdot 11 \cdot 19 \cdot 10177 \cdot 125527 \cdot 859267 \cdot 906349^2 \cdot 2508409 \cdot 2529403 \cdot 52437899 \cdot 254760293^2,$$
which admits `71,424` distinct divisors $d \mid (r-1)$ divisible by $f := \operatorname{ord}_r(p) = 12$. We fix the concrete verified operating point (single-check rule `verify_cap = 1`):
- $L = 56$,
- $d = 119353644363605221676832 = 2^5 \cdot 3 \cdot 11 \cdot 859267 \cdot 2508409 \cdot 52437899$ ($\log_2 d = 76.659589$),
- $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x03e3b8109436533cac9200b52058a0dd25e4a94483869e91c8816822371b19b6}$ (exact order $d$),
- $D_{\mathrm{eff}} = L d = 6683804084361892413902592$ ($\log_2 D_{\mathrm{eff}} = 82.466944$), block size $B = 2^{83}$,
- $M = 560668485724669434082099200$ ($\log_2 M = 88.857278$), split into $M_+ = M_- = M/2$ ($M/B = 57.9718$, conservatively charging $K_+ = K_- = 29$ full blocks of size $B$, $K = 58$ blocks per list),
- bounded rejection retry cap $R_{\max} = 64$ per sample, stopping limit `verify_cap = 1`.

Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ have order $d$. Because $12 \mid d$ and $\operatorname{ord}_r(p) = 12$, the unique order-12 subgroup $\langle p \bmod r \rangle$ lies inside $H$. For any $a \in \mathbb{F}_r$, define the Gaussian period
$$T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}.$$
Using bounded exact rejection sampling (Section 4), sample $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \operatorname{Unif}(\mathbb{F}_r^\times)$ and, mutually independently, $w = (w_1, \dots, w_L) \sim \operatorname{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$. Define the weighted period
$$F(a) := \sum_{s=1}^L w_s T(u_s a) = \sum_{s=1}^L \sum_{h \in H} w_s g^{u_s h a}.$$

**Lemma 1 (Frobenius Descent).** For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:
1. $T(a) \in \mathbb{F}_p$, $F(a) \in \mathbb{F}_p$, and $F(h' a) = F(a)$.
2. Setting $D_{\mathrm{eff}} = Ld$, the formal power series
   $$S_{a,\beta}(X) := \sum_{i \ge 0} F(a + i\beta) X^i = \sum_{s=1}^L \sum_{h \in H} \frac{w_s g^{u_s h a}}{1 - g^{u_s h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
   has unreduced polynomials $N_{a,\beta}, D_\beta \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{s=1}^L \prod_{h \in H}(1 - g^{u_s h \beta} X)$, $\deg D_\beta = D_{\mathrm{eff}}$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < D_{\mathrm{eff}}$.

*Proof.* Reindexing $h \mapsto h'h$ gives $T(h'a) = T(a)$. Since $p \bmod r \in H$, Frobenius gives $T(a)^p = \sum_{h \in H} g^{pah} = T(pa) = T(a)$, so $T(a) \in \mathbb{F}_p$ and $F(a) \in \mathbb{F}_p$. Partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ and each $s \in \{1, \dots, L\}$ yields a degree-12 orbit leaf
$$D_{s,O}(X) = \prod_{t=0}^{11}\bigl(1 - V_{s,h_0}^{p^t} X\bigr), \qquad N_{s,O}(X) = w_s \sum_{t=0}^{11} U_{s,h_0}^{p^t} \prod_{m \neq t}\bigl(1 - V_{s,h_0}^{p^m} X\bigr),$$
where $U_{s,h_0} = g^{u_s h_0 a}$ and $V_{s,h_0} = g^{u_s h_0 \beta}$. Coefficient-wise Frobenius permutes the 12 terms cyclically and fixes $w_s \in \mathbb{F}_p$, so $N_{s,O}, D_{s,O} \in \mathbb{F}_p[X]$ with $D_{s,O}(0) = 1$ and $\deg N_{s,O} < 12$. Merging all $D_{\mathrm{eff}}/12$ leaves keeps all subsequent polynomial arithmetic strictly in $\mathbb{F}_p[X]$. For $a = x + \alpha$, we compute $U_{s,h_0} = (z g^\alpha)^{u_s h_0}$ directly from $z = g^x$ without knowing $x$. $\square$

### 3.2 Fast Batch Evaluation via Constant-1 Split, Newton Inversion, and Cyclic Streaming

Sample $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ independently of $(u, w)$ (`indep4`). If any bounded sampler aborts or $\beta\delta = 0$, abort and return $\bot$. Otherwise evaluate two lists of length $M = M_+ + M_-$ over signed indices $i, j \in \{-M_-, \dots, M_+ - 1\}$ (independent conditional on $(u, w)$ and $(Q, z)$):
$$A_i = F(x + \alpha + i\beta), \qquad B_j = F(\gamma + j\delta).$$
Both lists are computed via four algebraic steps in $\mathbb{F}_p[X]$:
1. **Constant-1 Split Subproduct Tree:** Represent every node denominator as $D(X) = 1 + X \widetilde{D}(X)$ ($\deg \widetilde{D} = m - 1$, length $m$). Merging $(N_1, \widetilde{D}_1)$ and $(N_2, \widetilde{D}_2)$ of length $\le m$ requires products $\widetilde{D}_1 \widetilde{D}_2$ and $N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1$ of length $\le 2m - 1 < 2 \cdot 2^{\lceil \log_2 m \rceil}$ (zero NTT boundary wrap), followed by $\widetilde{D}_{\mathrm{out}} = (\widetilde{D}_1 + \widetilde{D}_2) + X \widetilde{D}_1 \widetilde{D}_2$ and $N_{\mathrm{out}} = (N_1 + N_2) + X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$.
2. **Newton Inversion $I_B(X) = D(X)^{-1} \bmod X^B$:** Doubling $n \to 2n$ computes $I_{2n} = I_n + X^n \cdot (-I_n H_1 \bmod X^n)$, where $D_{2n} I_n = 1 + X^n H_1 + X^{2n} H_2$ ($\deg H_1, \deg H_2 < n$). Because $\deg(D_{2n} I_n) \le 3n - 2$, reducing $D_{2n} I_n \bmod (X^{2n} - 1)$ wraps $X^{2n} H_2$ exclusively into indices $[0, n-2]$, leaving indices $[n, 2n-1]$ equal to $H_1$ with zero wrap contamination.
3. **Two-Sided Palindromic Extraction:** Since $d$ is even, $-1 \in H$, so the roots of $D(X)$ occur in reciprocal pairs $\{V, V^{-1}\}$, making $D(X)$ palindromic ($X^{D_{\mathrm{eff}}} D(1/X) = D(X)$). Reversing the numerator yields
   $$\frac{-\operatorname{rev}_{D_{\mathrm{eff}}-1}(N_{a,\beta})(X)}{D_\beta(X)} = \sum_{k \ge 1} F(a - k\beta) X^{k-1},$$
   extracting the $M_-$ negative-step values $i = -1, \dots, -M_-$ using the same $D(X)$ and $I_B(X)$.
4. **Half-Size Cyclic Block Streaming:** Starting from $R_0 = N$ (or $-\operatorname{rev}(N)$), each block $t = 0, \dots, K_\pm - 1$ computes $F_t = R_t I_B \bmod X^B$ (linear NTT of length $2B$ with cached $\widehat{I}_B$). For $t + 1 < K_\pm$, since $F_t D = R_t + X^B Q_t$ with $\deg Q_t < D_{\mathrm{eff}} < B$, the cyclic product $C_t = (F_t D) \bmod (X^B - 1) = R_t + Q_t$ (cyclic NTT of length $B$ with cached $\widehat{D}$) gives $R_{t+1} = (R_t - C_t) \bmod p = -Q_t$ with $\deg R_{t+1} < D_{\mathrm{eff}}$ and zero wrap leakage.

### 3.3 Canonical `{g^h}` Table, List Sorting, and Recovery

1. **Canonical `{g^h}` Table:** Generate the $d/12$ Frobenius-orbit representatives directly via consecutive powers $\omega_d^0, \omega_d^1, \dots, \omega_d^{d/12 - 1} \bmod r$ (valid since $\langle p \bmod r \rangle = \langle \omega_d^{d/12} \rangle$ has index $d/12$ in $H$). For each $h_0$, compute $g^{h_0}$ and its 11 Frobenius conjugates $g^{h_0 p^s}$ ($s = 1, \dots, 11$), pick the lexicographically smallest 72-word little-endian encoding $\operatorname{canon}(g^{h_0}) = g^{h_0 p^{s^*}}$ (word 71 most significant, 576 bytes), compute $h_c = h_0 p^{s^*} \bmod r$ (32 bytes), and store the 608-byte record $(\operatorname{canon}(g^{h_0}),\, h_c)$. Sort all $d/12$ records via 288 passes of 16-bit LSD radix sort ($288 \times 16 = 4{,}608 \ge 12 \times 381 = 4{,}572$ bits; word 71 MSB). Precompute the 12-entry table $\{p^{-t} \bmod r : 0 \le t < 12\}$.
2. **Record Packing, Zero-Denominator Filter, and List Sorting:** Pack streamed coefficients into 64-byte records (48-byte $\mathbb{F}_p$ key + 16-byte signed 128-bit index). On List $B$, compute $b_j = (\gamma + j\delta) \bmod r$ incrementally ($b_{j+1} = b_j + \delta \bmod r$) during packing and omit the at most one index $j$ with $b_j = 0$, ensuring zero-denominator records never enter the sorted merge. Sort Lists $A$ and $B$ via 24 passes of 16-bit LSD radix sort ($24 \times 16 = 384 \ge 381$ bits).
3. **Lazy Merge and Candidate Verification (`verify_cap = 1`):** Merge-scan sorted Lists $A$ and $B$ lazily, enumerating Cartesian pairs on equal-key runs in deterministic sorted-key order with **no pre-merge $F(0)$ shortcut**. Stop immediately after checking at most `verify_cap = 1` cross-list matching pair $(i, j)$: compute $W = (z g^{\alpha + i\beta})^{b_j^{-1} \bmod r}$. If $W = 1$, reject (since $0 \notin H$). Otherwise compute all 12 Frobenius conjugates of $W$, find $t_W \in \{0, \dots, 11\}$ minimizing the 72-word key $\operatorname{canon}(W) = W^{p^{t_W}}$ (word 71 MSB), and binary-search the sorted 608-byte table comparing word 71 down to word 0 (at most $\lfloor \log_2(d/12) \rfloor + 1 = 74$ probes). If found with stored $h_c$, recover $h = h_c p^{-t_W} \bmod r$, set $a = (h b_j - \alpha - i\beta) \bmod r$, compute $P = [a]P_0 \in \mathbb{G}_1$, verify $e(P, Q) = z$, and return $P$.

---

## 4. Unconditional Success Probability Proof (Zero Heuristics)

**Theorem 2 (Cyclotomic Norm Bound).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right).$$

*Proof.* Let $\zeta = e^{2\pi i / r}$, $K = \mathbb{Q}(\zeta)$, and $\mathcal{O}_K = \mathbb{Z}[\zeta]$. Set $C := \sum_{h \in H} \zeta^{ah} - \sum_{h \in H} \zeta^{bh} \in \mathcal{O}_K$. Since $\{\zeta^1, \dots, \zeta^{r-1}\}$ is a $\mathbb{Z}$-basis of $\mathcal{O}_K$ and $aH, bH \subset \{1, \dots, r-1\}$ are disjoint nonempty sets, $C \neq 0$, so $|\operatorname{N}_{K/\mathbb{Q}}(C)| \ge 1$. Under the $r - 1$ embeddings $\sigma_u: \zeta \mapsto \zeta^u$ ($u \in \mathbb{F}_r^\times$), write $C_u = \sum_{m=0}^{r-1} c_m \zeta^{um}$ with $c_m = \mathbf{1}_{m \in aH} - \mathbf{1}_{m \in bH}$ and $C_0 = d - d = 0$. Parseval's identity gives $\sum_{u=1}^{r-1} |C_u|^2 = r \sum_{m=0}^{r-1} c_m^2 = 2dr$, so AM-GM yields $|\operatorname{N}_{K/\mathbb{Q}}(C)| = (\prod_{u=1}^{r-1} |C_u|^2)^{1/2} \le (2dr/(r-1))^{(r-1)/2}$. Let $\mathfrak{p} = \ker(\mathcal{O}_K \to \mathbb{F}_{p^{12}},\, \zeta \mapsto g)$ and $\mathcal{B} = \{u \in \mathbb{F}_r^\times : T(ua) = T(ub)\}$. Every $u \in \mathcal{B}$ satisfies $\sigma_u(C) \in \mathfrak{p}$, so $\operatorname{N}_{K/\mathbb{Q}}(C) \in \mathfrak{p}^{|\mathcal{B}|}$. Since $p \neq r$ is unramified in $K$, $p^{|\mathcal{B}|} \mid \operatorname{N}_{K/\mathbb{Q}}(C)$, hence $p^{|\mathcal{B}|} \le (2dr/(r-1))^{(r-1)/2}$. Taking $\log_2$ and dividing by $(r-1)\log_2 p$ yields $q_{a,b} = |\mathcal{B}|/(r-1) \le \epsilon(d)$. $\square$

**Corollary 3 (Weighted Single-Series Amplification).** For $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \operatorname{Unif}(\mathbb{F}_r^\times)$ and independent $w \sim \operatorname{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$, any $a, b \in \mathbb{F}_r^\times$ with $aH \neq bH$ satisfy
$$\Pr_{u, w}\bigl[F(a) = F(b)\bigr] = q_{a,b}^L + (1 - q_{a,b}^L)\frac{p^{L-1} - 1}{p^L - 1} \le \epsilon(d)^L + \frac{1}{p}.$$

*Proof.* Let $\Delta_s = T(u_s a) - T(u_s b) \in \mathbb{F}_p$. By independence of $u_1, \dots, u_L$, $\Pr[\Delta = \mathbf{0}] = q_{a,b}^L \le \epsilon(d)^L$. Conditioned on $\Delta \neq \mathbf{0}$, the hyperplane $\{w \in \mathbb{F}_p^L \setminus \{\mathbf{0}\} : w \cdot \Delta = 0\}$ has exact cardinality $p^{L-1} - 1$ out of $p^L - 1$, giving $(p^{L-1} - 1)/(p^L - 1) < 1/p$. $\square$

**Bounded Exact Rejection Sampling (Strict Worst-Case Time):**
To sample uniformly from $\mathbb{F}_r^\times$ ($L = 56$ draws), $\mathbb{F}_r$ ($4$ draws), and $\mathbb{F}_p$ ($L = 56$ draws), each of the $2L + 4 = 116$ samples makes at most $R_{\max} = 64$ independent uniform bit-string draws from $[0, 2^{255})$ (accepting $1 \le x < r$ or $0 \le x < r$) or $[0, 2^{381})$ (accepting $0 \le x < p$). If any sample fails all $R_{\max}$ draws, or if the resulting $w = \mathbf{0}$, the algorithm aborts immediately. Conditioned on not aborting, $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \operatorname{Unif}(\mathbb{F}_r^\times)$, $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$, and $w \sim \operatorname{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$ are exact uniform on their respective domains and mutually independent across the three groups $(u, (\alpha, \beta, \gamma, \delta), w)$. The per-draw rejection probabilities are $\rho_u = (2^{255} - (r - 1))/2^{255} < 0.095$, $\rho_r = (2^{255} - r)/2^{255} < 0.095$, and $\rho_p = (2^{381} - p)/2^{381} < 0.1874$. By union bound, the total sampler abort probability is
$$P_{\mathrm{samp}} \le L \rho_u^{64} + 4 \rho_r^{64} + L \rho_p^{64} + p^{-L} < 1.59 \times 10^{-45},$$
while worst-case sampling work is bounded by $116 \times 64 = 7{,}424$ 6-limb comparisons.

**Theorem 4 (Unconditional Success Probability).** Fix any challenge $(Q, z)$ with $z = g^a \neq 1$ (and probability $1$ when $z = 1$, Section 2). Let $M < r$, $\lambda = dM^2/r$, $\Phi(\lambda) = \max\bigl(\lambda - \lambda^2/2 + \lambda/(2r),\, \lambda/(1 + \lambda - 1/r)\bigr)$, and $E_{\mathrm{FP}} = M^2(\epsilon(d)^L + 1/p)$. With bounded exact rejection sampling ($R_{\max} = 64$) and `verify_cap = 1`, the algorithm succeeds with unconditional probability
$$\Pr[\mathrm{success}] \ge \Phi(\lambda) - \frac{2M + 2}{r} - E_{\mathrm{FP}} - P_{\mathrm{samp}}.$$

*Proof.* Conditioned on the bounded sampler not aborting (probability $1 - P_{\mathrm{samp}}$), $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ independently of $(u, w)$. For each triple $(h, i, j) \in H \times \{-M_-, \dots, M_+ - 1\}^2$, let $\mathcal{E}_{h,i,j}$ be the event $v_{h,i,j} \cdot (\alpha, \beta, \gamma, \delta) \equiv -a \pmod r$ where $v_{h,i,j} = (1, i \bmod r, -h, -h(j \bmod r)) \in \mathbb{F}_r^4$. Since $M < r$, the $M$ signed indices are pairwise distinct modulo $r$, so distinct triples yield **pairwise linearly independent** vectors over $\mathbb{F}_r$ (both have first entry 1, so proportionality forces equality). Hence the events $\{\mathcal{E}_{h,i,j}\}$ are pairwise independent with probability $1/r$ each and $1/r^2$ per distinct pair. For $W = \sum_{h,i,j} \mathbf{1}_{\mathcal{E}_{h,i,j}}$, $\mathbb{E}[W] = \lambda$, $\mathbb{E}[W(W-1)] = \lambda^2 - \lambda/r$, and $\mathbb{E}[W^2] = \lambda + \lambda^2 - \lambda/r$, giving $\Pr[W \ge 1] \ge \Phi(\lambda)$ by Bonferroni and Paley-Zygmund. The exceptional event $\mathcal{Z} = \{\beta=0\} \cup \{\delta=0\} \cup \bigcup_i \{a + \alpha + i\beta = 0\} \cup \bigcup_j \{\gamma + j\delta = 0\}$ satisfies $\Pr[\mathcal{Z}] \le (2M + 2)/r$. Linearity of expectation over all $M^2$ cross-list pairs with Corollary 3 yields $\Pr[\mathrm{FP} \ge 1] \le \mathbb{E}[\mathrm{FP}] \le E_{\mathrm{FP}}$. Subtracting $P_{\mathrm{samp}}$ by union bound completes the proof. $\square$

**Pure-Integer Certified Evaluation at Headline $(d, M, L=56)$ (`ledger_recp.py`):**
Using arbitrary-precision integer binary-squaring brackets (`log2_upper_frac`, `log2_lower_frac`, 40-bit precision, 128-bit scale; zero floating-point logarithms):
- $\lambda = 0.715516$, $\Phi(\lambda) \ge 0.459534$,
- $\epsilon_{\mathrm{cert}}(d) \le 0.101996$, $E_{\mathrm{FP}} \le 0.009506$ (exact rational $\approx 0.00950547$),
- $(2M+2)/r \le 2.139 \times 10^{-50}$, $P_{\mathrm{samp}} \le 1.59 \times 10^{-45}$,
- $\Pr[\mathrm{success}] \ge \mathbf{0.45002901} > \mathbf{0.450029} > 0.39$.

---

## 5. Exact 15×61-Bit Zero-Overflow CRT and Unfused 4-Factor Bailey 2D NTT

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{83}$ have integer products bounded by $2 B (p - 1)^2 < 2^{845.401344}$ (which also covers the sum of two numerator products $N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1$ in a rational tree merge). We use 15 distinct 61-bit Proth primes $q_j = c_j \cdot 2^{50} + 1 < 2^{61}$ (extracting any powers of 2 from even $c_j = c_{\mathrm{odd}} 2^v$ puts every prime in standard Proth form $c_{\mathrm{odd}} 2^{50+v} + 1$ with odd $c_{\mathrm{odd}} < 2^{50+v}$) with primitive roots $g_j$:
- $c_j \in \{2032, 2022, 2002, 1947, 1929, 1917, 1864, 1824, 1813, 1795, 1788, 1780, 1777, 1774, 1767\}$,
- $g_j \in \{3, 11, 3, 13, 5, 19, 3, 7, 3, 6, 5, 3, 3, 3, 7\}$.

The CRT modulus $\prod_{j=1}^{15} q_j$ has capacity `912.990692` bits, providing **`> 67.589348` bits of headroom** over $2 B (p - 1)^2$.

**Zero-Overflow 128-Bit Montgomery Proof:** For lazy Harvey inputs $a, b \in [0, 4q_j)$ and $q_j < 2^{61}$,
$$a b + m q_j \le (4q_j - 1)^2 + (2^{64} - 1) q_j < 2^{126} + 2^{125} < 2^{127} < 2^{128},$$
so the 128-bit sum never overflows and $t = (ab + mq_j)/2^{64} < 16 q_j^2 / 2^{64} + q_j < 3q_j$. One conditional subtraction of $2q_j$ maps $t \in [0, 2q_j)$, preserving $[0, 4q_j)$ across all Radix-2 stages.

**Literal Unfused 4-Factor Bailey 2D Schedule (1-to-1 with `crt15_bailey.py`):**
Since $2^{50} \mid (q_j - 1)$, 1D NTTs execute natively up to length $2^{50}$. For $m = B = 2^{83} > 2^{49}$, write $X \mapsto (X, Y)$ with $Y = X^{N_1}$, $N_1 = 2^{49}$, $N_2 = 2^{34}$:
- **Linear product** (grid $4m = 2^{85}$): axis 1 has length $2N_1 = 2^{50} = 2^{25} \times 2^{25}$, axis 2 has length $2N_2 = 2^{35} = 2^{18} \times 2^{17}$.
- **Cyclic product mod $(X^B - 1)$** (grid $2B = 2^{84}$): axis 1 has length $2^{50} = 2^{25} \times 2^{25}$, axis 2 has length $2^{34} = 2^{17} \times 2^{17}$.

Every local Radix-2 sub-transform has length $\le 2^{28}$ words (`2 GiB`) and reads its precomputed twiddle array ($\le 2^{27}$ words = `1 GiB`) from a **separate** `15 GiB` twiddle scratch allocation (counted explicitly in `fixed_scratch` in Section 7; data and twiddles do not share a 2-GiB bank).
Each 2-factor Bailey axis executes **3 explicit data rearrangements** (matching `ntt_bailey_2factor` in `crt15_bailey.py` literally, with zero unproved layout-fusion discounts):
1. Initial transpose to expose contiguous stride-$n_1$ columns of length $n_2$ (`trans_only_h2`),
2. Transpose + on-the-fly twiddle multiply $\omega^{k_1 j_1}$ with row-step recurrence $\text{step} \leftarrow \text{step} \cdot \omega \bmod q$ (`trans_twid_h2`),
3. Final transpose back to natural order (`trans_only_h2`).

A 2D 4-factor transform executes axis 1 (3 rearrangements), an explicit inter-axis column gather (`trans_only_h2`), and axis 2 (3 rearrangements): **`2 * trans_twid_h2 + 5 * trans_only_h2 = 940` Ir/grid element** (identical for forward and inverse, zero fusion assumed). Within each 2-factor axis, elements remain in Montgomery form across both local Radix-2 sub-transforms and read the precomputed `15 GiB` twiddle scratch, so `120` Ir/element per axis covers Montgomery-in (`20`), both local bit-reversals (`2 * 30 = 60`), inverse $N^{-1}$ scaling (`20`), and Montgomery-out (`20`). Every NTT charges **full $\log_2 N$ stages** plus this explicit per-element overhead.

---

## 6. Analytical Scalar AArch64 Cost Model & Complete Ledger

Under `classical-group-work-v2` and `COST_MODEL.md`, analytical scalar AArch64 instruction bounds are sufficient, normalized by $C = 20{,}000$ scalar instructions per dense $\mathbb{F}_{p^{12}}$ multiplication (calibrated from pinned `blst_fp12_mul = 22,996` Ir).

### 6.1 Concrete Abstract Banked Scalar AArch64 Addressing Model
Because peak storage ($\sim 2^{96.86}$ B) exceeds a flat 64-bit address space, we adopt an explicit **abstract banked scalar AArch64 word-RAM model**:
- Storage is partitioned into independently addressed **2-GiB memory banks** ($2^{28}$ 64-bit words per bank). Every logical array (List $A$, List $B$, Table $H$, NTT/CRT scratch buffers) has its own `array_id` and per-array 2-level bank descriptor table (`L0 -> L1 -> bank_handle`, where each `L1` table holds $2^{28}$ 8-byte bank handles = 2 GiB). Because bank selection takes `(array_id, bank_handle)`, Phase 5's four separate list buffers never share a 64-bit bank-ID namespace; each individual list uses `16,709,222,964,187,545,600 < 0.906 * 2^64` banks, needing `62,246,706,204` L1 tables ($\approx 464$ GiB for its L0 table, included via `ceil_div` in exact RAM).
- To eliminate bank-boundary straddling, every $\mathbb{F}_p$ polynomial coefficient is stored padded to **64 bytes** (8 words, evenly dividing 2 GiB banks), List $A$/$B$ records are **64 bytes**, and `{g^h}` table records (608 bytes) use $2^{21}$-record banks (`1.1875 GiB <= 2 GiB`, zero straddling).
- **Banked Word Access Primitive (`20` Ir per 64-bit read or write):** Given a 128-bit logical word index in two 64-bit registers `(xHi, xLo)`:
  1. Split into 64-bit `bank_id = (xHi << 36) | (xLo >> 28)` and `word_off = xLo & ((1 << 28) - 1)` (3 scalar shift/orr/and insns).
  2. Split `bank_id` into `(l0 = bank_id >> 28, l1 = bank_id & ((1 << 28) - 1))` (2 insns).
  3. Fetch `l1_handle = L0[l0]` and `bank_handle = l1_handle[l1]` (2 loads + 2 index shifts), issue 1 abstract bank-select move on `(array_id, bank_handle)`, and perform 1 indexed `ldr`/`str` at `word_off` (total $\le 11$ scalar insns; conservatively charged at **`20` Ir** per banked word access, and **`16` insns** for one contiguous 6-limb $\mathbb{F}_p$ read/write inside one bank — 10 bank-select + 6 `ldr`/`str`, budgeted up to `60` Ir when padded).

### 6.2 Analytical Scalar AArch64 Kernel Bounds (Line-by-Line Derived)

| Operation | Charged `Ir` | First-Principles Scalar AArch64 Derivation |
| --- | ---: | --- |
| `bfly_r2` (Radix-2 butterfly) | `36` | 21 exact scalar insns (`3 ldr`, `3 mul`, `2 umulh`, `adds/adc`, `2x subs/csel`, `2 add`, `1 sub`, `2 str`, `subs/b.ne`) + 15 Ir outer-loop & pointer-advance margin |
| `ntt_elem_oh` (per elem/axis) | `120` | Per-element overhead on EVERY NTT (down to $N=2$; Montgomery-persistent across 2-factor axes using precomputed 15 GiB twiddles): Mont-in (`20`) + 2× bitrev (`60`) + $N^{-1}$ scale (`20`) + Mont-out (`20`) |
| `trans_only_h2` | `120` | 1 banked rd (`20`) + 1 banked wr (`20`) + 128-bit bit-field index swap (`40`) + loop/control (`40`) |
| `trans_twid_h2` | `170` | `trans_only_h2` (`120`) + 2× `mont61_mul` (`40`, twiddle step + element mul) + row-step update (`10`) |
| `2d_carry_h2` | `100` | 2 banked rds (`40`) + 1 banked wr (`20`) + mod-$q$ add/csel (`10`) + 128-bit `(r, x)` index math (`30`) |
| `pw_mul_h2` | `100` | 2 banked rds (`40`) + 1 banked wr (`20`) + `mont61_mul` (`20`) + loop (`20`) |
| `pw_ratmerge_h2` | `220` | 4 banked rds (`80`) + 2 banked wrs (`40`) + 3× `mont61_mul` (`60`) + 2 adds + loop (`40`) |
| `fwd_modq_h2` | `2,100` | 1 banked 6-limb rd (`60`) + 15 primes × 5-step Horner reduction (`15 * 110 = 1,650`) + 15 banked wrs (`300`) + ctrl (`90`) |
| `crt_modp_h2` | `4,500` | 15 banked rds (`300`) + 15 inv-muls (`375`) + 15×14-limb MAC (`~6 insns/limb * 210 = 1,260 <= 1,500`) + 4-step mod $Q$ sub `8Q,4Q,2Q,Q` (`~180 <= 400`) + 3-block $A_0 + A_1 2^{384} + A_2 2^{768} \bmod p$ (`2 fp_mul + adds <= 1,725`) + banked wr/ctrl (`200`) |
| `fp_addsub_h2` | `180` | 3 banked 6-limb accesses (`3 * 16 = 48` insns) + 6-limb add/sub & cond $\pm p$ (`25` insns) + loop/margin (`107` Ir) = `180` Ir |
| `pack_rec64_h2` | `120` | Pack 6-limb $\mathbb{F}_p$ key + 128-bit signed index + incremental $b_j = b_{j-1} + \delta \bmod r$ check omitting unique $b_j = 0$ |
| `fp_mul` | `750` | 6-limb $\mathbb{F}_p$ mul ($\approx 2\times$ pinned `blst_fp_mul = 383` Ir in `COST_MODEL.md`) |
| `scalar_mul_r` / `scalar_inv_r` | `350` / `180,000` | 4-limb mul mod $r$ (`16 mul/umulh` + CIOS $\approx 250$ Ir $\le 350$); Fermat $b^{r-2} \bmod r \le 510 \times 350 = 178{,}500$ Ir |
| `gt_mul` / `frob` | `23,000` / `15,000` | Pinned `blst_fp12_mul = 22,996` Ir rounded up; Frobenius = 10 $\mathbb{F}_p$ muls by cached constants + sign flips |
| `gt_exp` (plain 255-bit) | `11,750,000` | Plain binary square-and-multiply: $\le 510 \times 23{,}000 + 20{,}000$ loop/bit-test overhead (zero Win8/GLV) |
| `orbit_leaf` (naive deg-12) | `8,910,000` | Literal naive $\mathbb{F}_{p^{12}}[X]$ count: $22$ Frobenius + $360 \ge 354$ dense $\mathbb{F}_{p^{12}}$ muls ($78 + 132 + 144$) + $500$ $\mathbb{F}_{p^{12}}$ adds at `600` Ir |
| `radix64_h2` / `radix608_h2` | `200` / `1,000` | 16-bit LSD radix pass (count + 65,536-bin prefix sum + banked scatter) on 64B (8-word) / 608B (76-word) records |
| `merge_64b_h2` / `bsearch_608b_h2` | `150` / `750` | Banked sorted 64B merge scan / banked worst-case 72-word comparison probe (word 71..0) |
| `tbl_rec_build` | `500` | Initial banked 608B record write + $h_c = h_0 p^{s^*} \bmod r$ + consecutive $\omega_d$ power step (`+ 3 * scalar_mul_r`) |

**Itemized Cold-Start Setup, Online Parameter Construction & Final Verification (`350,000,000` Ir):**
- Online construction from $(p, r)$ (justifying `0` bytes uncharged advice): factoring the fixed public integer $r - 1$ (largest prime factor $254{,}760{,}293 < 2^{28}$) via trial division $< 1{,}000$ followed by deterministic Brent Pollard-$\rho$ ($x \mapsto x^2 + 1$, $y_0 = 2$, $m = 128$), integer square root, and deterministic Miller-Rabin (terminates deterministically in `23,792` walk steps, $< 3 \times 10^7$ Ir), finding primitive root $7 \bmod r$ and $\omega_d = 7^{(r-1)/d} \bmod r$ ($< 2 \times 10^6$ Ir), scanning $c = 2047 \dots 1767$ (281 candidates) to construct all 15 Proth primes, primitive roots, and Montgomery/CRT constants ($< 5 \times 10^6$ Ir) — conservatively budgeted **`100,000,000` Ir**.
- Input decoding and subgroup validation ($Q \in E_2 \setminus \{\infty\}$, $[r]Q = \infty$, $z^r = 1$): **`25,000,000` Ir**.
- Setup pairing $g = e(P_0, Q)$ (64-bit Miller loop + easy FE + 1,901-mul binary hard FE $\le 2{,}100 \times 23{,}000 = 48.3\text{M}$ Ir): **`60,000,000` Ir**.
- Bounded exact rejection sampling ($116 \times 64 = 7{,}424$ worst-case 6-limb draws/compares $< 5 \times 10^5$ Ir): **`5,000,000` Ir**.
- Four initial $\mathbb{G}_T$ base exponentiations ($g^\alpha, g^\beta, g^\gamma, g^\delta$) + $z \cdot g^\alpha$: $4 \times 11{,}750{,}000 + 23{,}000 =$ **`47,023,000` Ir**.
- Final output $P = [a]P_0 \in \mathbb{G}_1$ ($\le 5 \times 10^6$ Ir) + final pairing verification $e(P, Q) = z$ (`60,000,000` Ir) + canonical JSON encoding (`1,000,000` Ir): **`66,000,000` Ir**.
- **Subtotal:** `303,023,000` Ir, conservatively rounded up to **`350,000,000` Ir** (`17,500` dense $\mathbb{F}_{p^{12}}$ units).

### 6.3 Total Computation Breakdown at Headline $(d, M, L=56)$

| Component | $\log_2(\text{Ir})$ | Share of Total |
| --- | ---: | ---: |
| `series_exp` (2-sided streaming, full-stage Radix-2 + elem OH + CRT15) | `108.2380` | `39.386%` |
| `bailey_route` (literal unfused 4-factor `2*170 + 5*120 = 940` Ir/elem) | `107.9360` | `31.947%` |
| `subprod_tree` (2 independent constant-1 split trees) | `107.4642` | `23.036%` |
| `leaves_orbit` ($2 D_{\mathrm{eff}}/12$ naive leaves + plain 255b `gt_exp`) | `104.8323` | `3.717%` |
| `newton_inv` (2 independent inversions mod $X^{2^{83}}$) | `103.3363` | `1.318%` |
| `radix_sort` (record packing + 24-pass 64B `h2` sort + merge scan) | `102.1650` | `0.585%` |
| `verify_tbl` (288-pass 608B `h2` canonical `{g^h}` table) | `96.6165` | `0.013%` |
| `setup_final` (itemized cold-start construction, validation, pairings, output) | `28.3828` | `< 0.001%` |
| `verify_cands` (`verify_cap = 1`, word-71..0 `h2` binary search) | `24.5125` | `< 0.001%` |
| **Total scalar AArch64 instructions** | **`109.582253`** | **`100.000%`** |
| **Normalized score $\log_2(\text{Ir} / 20{,}000)$** | **`95.294541`** | **Claimed bound: `95.500000` (`+0.205459` bits / `+15.3%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 971728908769243717220242928964790$ satisfies $T^2 \le 20000^2 \cdot 2^{191}$ ($T / 20{,}000 < 2^{95.5}$).

---

## 7. Exact-Integer 6-Phase Peak Memory Schedule and Limitations

Using exact Python integer ceiling arithmetic (`ledger_recp.py`) with `2 GiB` word/64B banks ($2^{28}$ words), `1.1875 GiB` 608B GT banks ($2^{21}$ records), `2 GiB` L1 handle tables ($2^{28}$ handles), padded 64B $\mathbb{F}_p$ coefficients (zero bank straddling), separate Phase-1 double buffers, plus `15 GiB` precomputed shard-local twiddle arrays and `2 MiB` radix/code scratch:

| Phase | Concurrent Live Buffers (Explicit Allocation) | $\log_2(\text{bytes})$ (ceil) |
| --- | --- | ---: |
| Phase 1 (`tbl_sort`) | Two separate 608B canonical `{g^h}` buffers ($2 \cdot \mathrm{tbl}_{\mathrm{live}}$) + fixed scratch | `83.3226` |
| Phase 2 (`tree_dfs`) | Live `{g^h}` + List A ($64M$ B) + DFS stack ($6B \cdot 64$ B) + active 15-prime linear NTT scratch ($(64 + 240 + 32)B$ B) + scratch | `95.1134` |
| Phase 3 (`newton`) | Live `{g^h}` + List A + Newton polys ($3B \cdot 64$ B) + active NTT/CRT scratch ($(64 + 120 + 32)B$ B) + scratch | `95.0081` |
| Phase 4 (`streaming`) | Live `{g^h}` + Lists A & B ($128M$ B) + streaming polys ($5B \cdot 64$ B) + cached 15-prime $\widehat{I}, \widehat{D}$ ($720B$ B) + active scratch ($184B$ B) + scratch | `96.0777` |
| **Phase 5 (`list_sort`)** | **Live `{g^h}` + 4 separate 64B list buffers ($256M$ B + bank descriptors) — PEAK** | **`96.8574`** |
| Phase 6 (`verify`) | Live `{g^h}` + sorted Lists A & B ($128M$ B) + scratch | `95.8575` |

Exact integer peak storage (Phase 5): `143537180131562876153460998672` bytes ($\le 2^{96.857340}$ bytes).

**Limitations:**
1. **Physically unrealizable memory:** Peak storage is $\le 2^{96.857340}$ bytes ($\approx 1.435 \times 10^{29}$ bytes), which cannot be constructed physically and would incur large area-time costs outside the unit-cost word-RAM metric of `classical-group-work-v2`. It is disclosed explicitly as supplementary `memory_log2_bytes` with all banked addressing, routing, and sorting work charged in scalar AArch64 instructions.
2. **Scope of executable experiments:** Per `rules.md`, the Python tests in `evidence_recp.py` verify algebraic identities, `py_ecc` v8.0.0 FAPI-2 compatibility, 4-factor Bailey CRT convolution, shared 72-word GT canonicalization / sort / binary-search / lazy-merge alignment, and end-to-end recovery at toy scale using deterministic seeded PRNGs. The production success probability and work bounds rest on the unconditional analytic proofs (Sections 4–6) and exact-integer ledger, not toy-to-production extrapolation.

---

## 8. Executable Verification (`evidence_recp.py`)

The declared experiment `verify_recp` (`evidence_recp.py`, stdlib-only inside the bounded Docker runner) independently checks all seven suites:
1. BLS12-381 `target-profile.json` constants, prime factorization of $r-1$, all `71,424` admissible divisors, headline $d$, exact order-$d$ generator $\omega_d$, and $p \bmod r \in \langle \omega_d \rangle$.
2. Pure-integer binary-squaring rational proof of $\epsilon_{\mathrm{cert}}(d)$, $E_{\mathrm{FP}}$, bounded-sampler abort loss $P_{\mathrm{samp}}$, and $\Pr[\mathrm{success}] \ge 0.450029 > 0.39$.
3. All 15×61-bit Proth primes, order-$2^{50}$ roots, zero-overflow Montgomery bound (`127` bits), `> 67.589348`-bit CRT headroom, executable 15-prime 4-factor Bailey 2D linear and cyclic polynomial-ring NTTs (with row-step twiddle recurrence) vs exact mod-$p$ multiplication, and the Newton cyclic-wrap non-contamination identity.
4. Full analytical scalar AArch64 ledger (exact integer inequality $T^2 \le 20000^2 \cdot 2^{191}$) and exact-integer `log2_upper_frac` certification of the 6-phase RAM schedule ($\le 2^{96.857340}$ B) and preprocessing ($\le 2^{82.328805}$ units).
5. Production BLS12-381 FAPI-2 `py_ecc` v8.0.0 pairing sign and `FQ12` basis isomorphism interop on a non-basepoint challenge $Q = [7]Q_0 \neq Q_0$ (plus optional live `py_ecc` check when installed).
6. Toy BLS12 FAPI-2 (`recover-P`) end-to-end solver on `BLS12_u4` and `BLS12_u-5` with non-basepoint $Q = [b]Q_0 \neq Q_0$: multi-block cyclic streaming ($\ge 10$ live cyclic updates + $1 + X\widetilde{D}$ split check), $L = 56$ single-trial `verify_cap = 1`, negative control period-alias separation, edge cases ($z = 1 \implies P = \infty$, $\beta = 0$, $\delta = 0$), forced zero-denominator skip (`skipped_zero_denom >= 1`), forced `F(0)`-alias regression (`verify_cap = 1`), and forced cross-list alias cap-exhaustion (`verify_cap = 1` aborts; `verify_cap = 2` recovers exact $P$).
7. Shared 72-word MSB GT serialization, 24-pass 64B LSD radix sort + lazy Cartesian equal-key merge, and 288-pass 608B LSD radix sort + word-71-to-0 binary search alignment.
