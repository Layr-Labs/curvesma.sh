# Unconditional Cube-Root-Scale Batched Multiplicative-Orbit Collisions on a 50D ARMv8.0-A Hypercube for `bls12-381-fixed-g2-invert-g1` (`recover-P`)

## 1. Claim Summary (`classical-group-work-v2`)

This submission presents an unconditional classical algorithm at a concrete verified operating point for the production `bls12-381-fixed-g2-invert-g1` (`recover-P`, FAPI-2) target. It uses zero STNFS or smoothness heuristics, zero auxiliary powers, zero uncharged advice, and **zero non-native or augmented machine instructions**: the entire attack executes on a literal synchronous parallel machine of $P = 2^{50}$ identical standard scalar ARMv8.0-A 64-bit processors connected as a 50-dimensional binary hypercube, where every processor uses strictly $< 2^{48}$ bytes (`256 TiB`, standard ARMv8.0-A 48-bit user virtual address space) and every memory access, neighbor transfer, and synchronization step uses only literal scalar ARMv8.0-A instructions (`ldr`, `str`, `stlr`, `ldar`, `dmb ish`, integer ALU/branchless `csel`), summed over all $P = 2^{50}$ processors per `classical-group-work-v2.json` (`"parallel_computation": "Sum all processors' work, including coordination; elapsed time does not define the score"`).

Every probability bound is certified in pure integer / rational arithmetic (including the abort probability of bounded exact rejection sampling, so the work bound is a strict worst-case bound), and total scalar AArch64 work across all processors is normalized by the fixed dense-$\mathbb{F}_{p^{12}}$ reference unit $C = 20{,}000$.

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `96.500000` | Strict upper bound over computed `96.022821` (`+0.477179` bits / `+39.2%` global reserve) |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ mul |
| `memory_log2_bytes` | `96.880483` | Upward-rounded supplementary exact-integer 6-phase total peak RAM (`<= 2^46.880483` B/node `< 2^48` B); physically unrealizable |
| `preprocessing_log2` | `82.760356` | Upward-rounded upper bound included inside `time_log2` (canonical `{g^h}` table + coordination/twiddles + setup) |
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

Given challenge $(Q, z)$ on Processor `0`:
1. **Input validation:** Canonically decode $Q \in \mathbb{G}_2$ and $z \in \mathbb{F}_{p^{12}}$. Verify $Q \neq \infty$, $Q$ lies on $E_2$, $[r]Q = \infty$, $z \neq 0$, and $z^r = 1$.
2. **Identity target ($z = 1$):** Return $P = \infty$ (`null`) immediately; $e(\infty, Q) = 1 = z$ holds with probability $1$ and $O(1)$ work.
3. **Reduction to $\mathbb{G}_T$-DLP:** Since $Q \in \mathbb{G}_2 \setminus \{\infty\}$ and $r$ is prime, $Q = [b]Q_0$ for a unique $b \in \{1, \dots, r-1\}$. By bilinearity and non-degeneracy of the optimal Ate pairing, $g := e(P_0, Q) = e(P_0, Q_0)^b$ is a primitive $r$-th root of unity in $\mathbb{G}_T = \mu_r \subset \mathbb{F}_{p^{12}}^\times$ for every valid challenge $Q$. Hence for any $z \in \mathbb{G}_T \setminus \{1\}$, there exists a unique $a \in \{1, \dots, r-1\}$ such that $g^a = z$.
4. **Recovery and verification:** Broadcast setup parameters from Processor `0` across all $P = 2^{50}$ processors via a 50-stage hypercube broadcast tree, solve $g^a = z$ in $\mathbb{G}_T$ using the unconditional distributed algorithm below (which depends only on $(g, z)$ and never on $b$), compute $P := [a]P_0 \in \mathbb{G}_1$ on Processor `0`, verify $e(P, Q) = z$ directly, and canonically encode $P$. By bilinearity, $e([a]P_0, Q) = e(P_0, Q)^a = g^a = z$ for the exact supplied $Q$.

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

Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ have order $d$. Because $12 \mid d$ and $\operatorname{ord}_r(p) = 12$, the unique order-12 subgroup $\langle p \bmod r \rangle$ lies inside $H$. For any $a \in \mathbb{F}_r$, define the Gaussian period $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$. Using bounded exact rejection sampling (Section 4), sample $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \operatorname{Unif}(\mathbb{F}_r^\times)$ and, mutually independently, $w = (w_1, \dots, w_L) \sim \operatorname{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$. Define the weighted period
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
   extracting the $M_-$ negative-step values $i = -1, \dots, -M_-$ using the same $D(X)$ and $I_B(X)$. On the 50D hypercube, reversing index $i = r \cdot 2^{50} + u$ to $(D_{\mathrm{eff}} - 1) - i$ maps node $u \mapsto (U_0 - u) \bmod 2^{50}$ (where $U_0 = (D_{\mathrm{eff}} - 1) \bmod 2^{50}$), executed congestion-free in $50$ bit-flip hops ($u \mapsto u \oplus (2^{50}-1)$) followed by $50$ bijective cyclic-shift hops ($v \mapsto (v + U_0 + 1) \bmod 2^{50}$), charged in full.
4. **Half-Size Cyclic Block Streaming:** Starting from $R_0 = N$ (or $-\operatorname{rev}(N)$), each block $t = 0, \dots, K_\pm - 1$ computes $F_t = R_t I_B \bmod X^B$ (linear NTT of length $2B$ with cached $\widehat{I}_B$). For $t + 1 < K_\pm$, since $F_t D = R_t + X^B Q_t$ with $\deg Q_t < D_{\mathrm{eff}} < B$, the cyclic product $C_t = (F_t D) \bmod (X^B - 1) = R_t + Q_t$ (cyclic NTT of length $B$ with cached $\widehat{D}$) gives $R_{t+1} = (R_t - C_t) \bmod p = -Q_t$ with $\deg R_{t+1} < D_{\mathrm{eff}}$ and zero wrap leakage.

### 3.3 Distributed Canonical `{g^h}` Table, Batcher Bitonic Sort/Merge, and Recovery

1. **Canonical `{g^h}` Table (Phase 1):** Partition the $d/12$ Frobenius-orbit representatives $\omega_d^0, \dots, \omega_d^{d/12 - 1} \bmod r$ evenly across all $P = 2^{50}$ processors ($n_{\mathrm{tbl}, u} = \lceil (d/12)/2^{50} \rceil = 8{,}833{,}945$ records/node, padded with $\le 1$ sentinel `KEY_MAX` record). Each processor computes its starting power $\omega_d^{h_{\mathrm{start}}}$ (`<= 255` scalar muls mod $r$), steps through consecutive powers, forms the 608-byte canonical record $(\operatorname{canon}(g^{h_0}),\, h_c)$ (word 71 MSB), sorts its local array via 288 passes of local 16-bit LSD radix sort, and merges globally across all $P = 2^{50}$ nodes via deterministic **`1,275`-stage 50D Hypercube Batcher Bitonic Merge-Split** (Section 6.1).
2. **Record Packing, Zero-Denominator Filter, and List Sorting (Phases 4–5):** Each streamed block $F_t$ of length $B = 2^{83}$ is cyclically striped ($i = r \cdot 2^{50} + u$, $2^{33}$ local coefficients per processor). Processor $u$ packs its local $\mathbb{F}_p$ outputs into 64-byte tagged records (48B $\mathbb{F}_p$ key + 16B signed index with `list_id` in bit 127: `0` for List $A$, `1` for List $B$). On List $B$, processor $u$ tracks $b_{r, u} = (\gamma + (r \cdot 2^{50} + u)\delta) \bmod r$ incrementally locally (`+ (2^50 * delta mod r)`) and replaces the unique index with $b_j = 0$ (if any) by a sentinel `KEY_MAX = 2^384 - 1 > p`, ensuring zero-denominator records never match. Because both signed streaming halves ($M_+ = M_- = M/2$) start at node `0`, node `0` receives at most $\lceil M_+ / 2^{50} \rceil + \lceil M_- / 2^{50} \rceil = 497{,}973{,}649{,}628$ records; every processor allocates this exact uniform capacity $m_{\mathrm{pad}} = \lceil M_+ / 2^{50} \rceil + \lceil M_- / 2^{50} \rceil = 497{,}973{,}649{,}628$ (`28.99 TiB`, padding the remaining $\le 2$ slots with unique sentinel `KEY_MAX` records — zero overflow and zero redistribution!), sorts locally via 24-pass 16-bit LSD radix sort, and sorts globally via deterministic **`1,275`-stage 50D Hypercube Batcher Bitonic Merge-Split** using the strict total order on the full 64B record `(key, list_id, idx)` (zero tie-breaking loss).
3. **Deterministic Distributed Merge & E-Cube Binary Search (`verify_cap = 1`, Phase 6):** Reverse sorted List $B$ across processors ($u \mapsto u \oplus (2^{50} - 1)$, $50$ single-hop stages) so `(List A[0..P-1], rev_blocks(List B))` is a bitonic sequence of $2P$ sorted blocks. Each processor $u$ runs Stage-0 local merge-split of `(List A[u], List B[u ^ (2^50 - 1)])` into `(L[u], H[u])`, then all $2^{50}$ processors run **50-stage Batcher Bitonic Merge** on `L` and on `H`, producing the exact globally sorted sequence `L[0..P-1] || H[0..P-1]` ordered by `(key, list_id, idx)` (so within every equal-key run, all List $A$ records appear immediately before all List $B$ records). To detect equal-key transitions even when a run spans processor boundaries, every processor $u$ receives the first 64B record of the next block (50-hop congestion-free cyclic shift `-1 mod 2^50` for `L` and `H`, plus 50 hops from `H[0]` to `L[P-1]`), scans locally for its earliest adjacent `(key, 0) -> (key, 1)` pair with `key < p`, and a 50-stage hypercube min-reduction tree delivers the unique globally first cross-list match `(i*, j*)` to Processor `0` (with **no pre-merge $F(0)$ shortcut**). Processor `0` computes $W = (z g^{\alpha + i^*\beta})^{b_{j^*}^{-1} \bmod r}$, rejects if $W = 1$, canonicalizes $\operatorname{canon}(W)$, and executes a **$\le 51$-probe top-down binary search** across the globally sorted `{g^h}` table via congestion-free E-cube routing (1 query message of 608B routed bit-by-bit in $\le 50$ hops to `mid`, checking both `min_key` and `max_key` at `mid`, and returning in $\le 50$ hops) followed by $\le 24$ local binary-search probes on the owning node. If found, Processor `0` recovers $h = h_c p^{-t_W} \bmod r$, sets $a = (h b_{j^*} - \alpha - i^*\beta) \bmod r$, computes $P = [a]P_0 \in \mathbb{G}_1$, verifies $e(P, Q) = z$, and returns $P$.

---

## 4. Unconditional Success Probability Proof (Zero Heuristics)

**Theorem 2 (Cyclotomic Norm Bound).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right).$$

*Proof.* Let $\zeta = e^{2\pi i / r}$, $K = \mathbb{Q}(\zeta)$, and $\mathcal{O}_K = \mathbb{Z}[\zeta]$. Set $C := \sum_{h \in H} \zeta^{ah} - \sum_{h \in H} \zeta^{bh} \in \mathcal{O}_K$. Since $\{\zeta^1, \dots, \zeta^{r-1}\}$ is a $\mathbb{Z}$-basis of $\mathcal{O}_K$ and $aH, bH \subset \{1, \dots, r-1\}$ are disjoint nonempty sets, $C \neq 0$, so $|\operatorname{N}_{K/\mathbb{Q}}(C)| \ge 1$. Under the $r - 1$ embeddings $\sigma_u: \zeta \mapsto \zeta^u$ ($u \in \mathbb{F}_r^\times$), write $C_u = \sum_{m=0}^{r-1} c_m \zeta^{um}$ with $c_m = \mathbf{1}_{m \in aH} - \mathbf{1}_{m \in bH}$ and $C_0 = d - d = 0$. Parseval's identity gives $\sum_{u=1}^{r-1} |C_u|^2 = r \sum_{m=0}^{r-1} c_m^2 = 2dr$, so AM-GM yields $|\operatorname{N}_{K/\mathbb{Q}}(C)| = (\prod_{u=1}^{r-1} |C_u|^2)^{1/2} \le (2dr/(r-1))^{(r-1)/2}$. Let $\mathfrak{p} = \ker(\mathcal{O}_K \to \mathbb{F}_{p^{12}},\, \zeta \mapsto g)$ and $\mathcal{B} = \{u \in \mathbb{F}_r^\times : T(ua) = T(ub)\}$. Every $u \in \mathcal{B}$ satisfies $\sigma_u(C) \in \mathfrak{p}$, so $\operatorname{N}_{K/\mathbb{Q}}(C) \in \mathfrak{p}^{|\mathcal{B}|}$. Since $p \neq r$ is unramified in $K$, $p^{|\mathcal{B}|} \mid \operatorname{N}_{K/\mathbb{Q}}(C)$, hence $p^{|\mathcal{B}|} \le (2dr/(r-1))^{(r-1)/2}$. Taking $\log_2$ and dividing by $(r-1)\log_2 p$ yields $q_{a,b} = |\mathcal{B}|/(r-1) \le \epsilon(d)$. $\square$

**Corollary 3 (Weighted Single-Series Amplification).** For $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \operatorname{Unif}(\mathbb{F}_r^\times)$ and independent $w \sim \operatorname{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$, any $a, b \in \mathbb{F}_r^\times$ with $aH \neq bH$ satisfy
$$\Pr_{u, w}\bigl[F(a) = F(b)\bigr] = q_{a,b}^L + (1 - q_{a,b}^L)\frac{p^{L-1} - 1}{p^L - 1} \le \epsilon(d)^L + \frac{1}{p}.$$

*Proof.* Let $\Delta_s = T(u_s a) - T(u_s b) \in \mathbb{F}_p$. By independence of $u_1, \dots, u_L$, $\Pr[\Delta = \mathbf{0}] = q_{a,b}^L \le \epsilon(d)^L$. Conditioned on $\Delta \neq \mathbf{0}$, the hyperplane $\{w \in \mathbb{F}_p^L \setminus \{\mathbf{0}\} : w \cdot \Delta = 0\}$ has exact cardinality $p^{L-1} - 1$ out of $p^L - 1$, giving $(p^{L-1} - 1)/(p^L - 1) < 1/p$. $\square$

**Bounded Exact Rejection Sampling (Strict Worst-Case Time):**
To sample uniformly from $\mathbb{F}_r^\times$ ($L = 56$ draws), $\mathbb{F}_r$ ($4$ draws), and $\mathbb{F}_p$ ($L = 56$ draws), each of the $2L + 4 = 116$ samples makes at most $R_{\max} = 64$ independent uniform bit-string draws from $[0, 2^{255})$ (accepting $1 \le x < r$ or $0 \le x < r$) or $[0, 2^{381})$ (accepting $0 \le x < p$). If any sample fails all $R_{\max}$ draws, or if the resulting $w = \mathbf{0}$, the algorithm aborts immediately. Conditioned on not aborting, $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \operatorname{Unif}(\mathbb{F}_r^\times)$, $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$, and $w \sim \operatorname{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$ are exact uniform on their respective domains and mutually independent. With per-draw rejection rates $\rho_u = (2^{255} - (r - 1))/2^{255} < 0.095$, $\rho_r = (2^{255} - r)/2^{255} < 0.095$, and $\rho_p = (2^{381} - p)/2^{381} < 0.1874$, union bound gives
$$P_{\mathrm{samp}} \le L \rho_u^{64} + 4 \rho_r^{64} + L \rho_p^{64} + p^{-L} < 1.59 \times 10^{-45},$$
while worst-case sampling work is bounded by $116 \times 64 = 7{,}424$ 6-limb comparisons.

**Theorem 4 (Unconditional Success Probability).** Fix any challenge $(Q, z)$ with $z = g^a \neq 1$ (and probability $1$ when $z = 1$, Section 2). Let $M < r$, $\lambda = dM^2/r$, $\Phi(\lambda) = \max\bigl(\lambda - \lambda^2/2 + \lambda/(2r),\, \lambda/(1 + \lambda - 1/r)\bigr)$, and $E_{\mathrm{FP}} = M^2(\epsilon(d)^L + 1/p)$. With bounded exact rejection sampling ($R_{\max} = 64$) and `verify_cap = 1`, the algorithm succeeds with unconditional probability
$$\Pr[\mathrm{success}] \ge \Phi(\lambda) - \frac{2M + 2}{r} - E_{\mathrm{FP}} - P_{\mathrm{samp}}.$$

*Proof.* Conditioned on the bounded sampler not aborting (probability $1 - P_{\mathrm{samp}}$), $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ independently of $(u, w)$. For each triple $(h, i, j) \in H \times \{-M_-, \dots, M_+ - 1\}^2$, let $\mathcal{E}_{h,i,j}$ be the event $v_{h,i,j} \cdot (\alpha, \beta, \gamma, \delta) \equiv -a \pmod r$ where $v_{h,i,j} = (1, i \bmod r, -h, -h(j \bmod r)) \in \mathbb{F}_r^4$. Since $M < r$, distinct triples yield pairwise linearly independent vectors over $\mathbb{F}_r$, so $\{\mathcal{E}_{h,i,j}\}$ are pairwise independent with probability $1/r$ each and $1/r^2$ per distinct pair. For $W = \sum_{h,i,j} \mathbf{1}_{\mathcal{E}_{h,i,j}}$, $\mathbb{E}[W] = \lambda$, $\mathbb{E}[W^2] = \lambda + \lambda^2 - \lambda/r$, giving $\Pr[W \ge 1] \ge \Phi(\lambda)$ by Bonferroni and Paley-Zygmund. The exceptional zero event $\mathcal{Z} = \{\beta=0\} \cup \{\delta=0\} \cup \bigcup_i \{a + \alpha + i\beta = 0\} \cup \bigcup_j \{\gamma + j\delta = 0\}$ satisfies $\Pr[\mathcal{Z}] \le (2M + 2)/r$. Linearity of expectation over all $M^2$ cross-list pairs with Corollary 3 yields $\Pr[\mathrm{FP} \ge 1] \le E_{\mathrm{FP}}$. When $W \ge 1$, $\mathcal{Z}$ does not occur, and $\mathrm{FP} = 0$, every cross-list matching pair $(i, j)$ is genuine and produces an adjacent `(key, 0) -> (key, 1)` transition in Phase 6's sorted merged sequence, so `verify_cap = 1` succeeds regardless of which matching pair occurs first. Subtracting $P_{\mathrm{samp}}$ by union bound completes the proof. $\square$

**Pure-Integer Certified Evaluation at Headline $(d, M, L=56)$ (`ledger_recp.py`):**
Using arbitrary-precision integer binary-squaring brackets (`log2_upper_frac`, `log2_lower_frac`, 40-bit precision, 128-bit scale; zero floating-point logarithms):
- $\lambda = 0.715516$, $\Phi(\lambda) \ge 0.459534$,
- $\epsilon_{\mathrm{cert}}(d) \le 0.101996$, $E_{\mathrm{FP}} \le 0.009506$ (exact rational $\approx 0.00950547$),
- $(2M+2)/r \le 2.139 \times 10^{-50}$, $P_{\mathrm{samp}} \le 1.59 \times 10^{-45}$,
- $\Pr[\mathrm{success}] \ge \mathbf{0.45002901} > \mathbf{0.450029} > 0.39$.

---

## 5. Exact 15×61-Bit Zero-Overflow CRT and Distributed 50D Hypercube 2D DIF/DIT NTT

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{83}$ have integer products bounded by $2 B (p - 1)^2 < 2^{845.401344}$ (covering $N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1$ in a rational tree merge). We use 15 distinct 61-bit Proth primes $q_j = c_j \cdot 2^{50} + 1 < 2^{61}$ with primitive roots $g_j$:
- $c_j \in \{2032, 2022, 2002, 1947, 1929, 1917, 1864, 1824, 1813, 1795, 1788, 1780, 1777, 1774, 1767\}$,
- $g_j \in \{3, 11, 3, 13, 5, 19, 3, 7, 3, 6, 5, 3, 3, 3, 7\}$.

The CRT modulus $\prod_{j=1}^{15} q_j$ has capacity `912.990692` bits, providing **`> 67.589348` bits of headroom** over $2 B (p - 1)^2$.

**Zero-Overflow 128-Bit Montgomery Proof:** For lazy Harvey inputs $a, b \in [0, 4q_j)$ and $q_j < 2^{61}$,
$$a b + m q_j \le (4q_j - 1)^2 + (2^{64} - 1) q_j < 2^{126} + 2^{125} < 2^{127} < 2^{128},$$
so the 128-bit sum never overflows and $t = (ab + mq_j)/2^{64} < 3q_j$. One conditional subtraction of $2q_j$ maps $t \in [0, 2q_j)$, preserving $[0, 4q_j)$ across all Radix-2 stages.

**Distributed 50D Hypercube 2D DIF/DIT Schedule (1-to-1 with `hypercube_verify.py`):**
Since $2^{50} \mid (q_j - 1)$ and $P = 2^{50}$ processors form a 50D binary hypercube ($u \in \{0, 1\}^{50}$), for any polynomial length $m \le B = 2^{83}$:
- **Small 1D transforms (`out_len` $\le 2^{34}$ words = `128 GiB`):** Fit **100% locally** inside a single processor's native 48-bit VA (`0` network hops). This covers all $D_{\mathrm{eff}}/12$ orbit leaves and all bottom subproduct-tree merges up to degree $2^{33}$ per processor!
- **Intermediate 1D transforms (`2^{34} < out_len <= 2^{50}`):** Distributed across a subcube of dimension $\le 50$. Direct hypercube DIF (forward) and DIT (inverse) execute at most `log2(out_len)` direct 1-hop hypercube butterfly stages plus 1 sibling-align hop (conservatively charging `(log2(out_len) + 1)` hops per element).
- **Large 2D polynomial-ring transforms ($m = N_1 N_2$ with $N_1 = 2^{49}, N_2 \le 2^{34}$):**
  - **Linear 2D grid ($4m \le 2^{85}$):** Axis 1 has length $2 N_1 = 2^{50} = P$ (1 column per processor $u$); Axis 2 has length $2 N_2 \le 2^{35}$ words (`<= 256 GiB` per processor $\ll 256\text{ TiB}$!).
  - **Cyclic 2D grid mod $(X^B - 1)$ ($2B = 2^{84}$):** Axis 1 has length $2 N_1 = 2^{50} = P$; Axis 2 has length $N_2 = 2^{34}$ words (`128 GiB` per processor).
  - **Forward 2D NTT:**
    1. *Unpack (1 hop along dim 49):* Processors with $u_{49} = 1$ send their odd-row coefficients to direct neighbor $u \oplus 2^{49}$ and zero-pad their column.
    2. *Axis 1 Forward DIF NTT (50 direct 1-hop hypercube stages, dims $k = 49, \dots, 0$):* In stage $k$, processor $u$ exchanges its local column with direct hypercube neighbor $u \oplus 2^k$. Nodes with $u_k = 0$ compute $a + b_{\mathrm{nbr}}$; nodes with $u_k = 1$ compute $(b_{\mathrm{nbr}} - a) \cdot \omega_k^{u \bmod 2^k}$ (one scalar twiddle per processor per stage shared across all $\le 2^{35}$ rows — zero Axis-1 twiddle table!). Output is in bit-reversed processor order across Axis 1.
    3. *Axis 2 Forward NTT (0 hops — 100% LOCAL!):* Each processor executes a standard local 1D Radix-2 NTT of length $\le 2^{35}$ in its native 48-bit VA using its resident `1.875 TiB` 15-prime twiddle table.
  - **Pointwise multiplication / rational merge (0 hops — 100% LOCAL!):** Both operands share identical bit-reversed processor coordinates `(u, r)`.
  - **Inverse 2D NTT:**
    1. *Axis 2 Inverse NTT (0 hops — 100% LOCAL!).*
    2. *Axis 1 Inverse DIT NTT (50 direct 1-hop hypercube stages, dims $k = 0, \dots, 49$):* Nodes with $u_k = 1$ pre-multiply locally by $\omega_k^{-(u \bmod 2^k)}$, exchange with $u \oplus 2^k$, compute $a \pm b_{\mathrm{nbr}}$, and scale by $2^{-50} \bmod q$. Because DIT takes DIF's bit-reversed output, **zero bit-reversal permutation is required** and the output is in exact natural order!
    3. *Cross-row carry & re-stripe (`ir_2d_carry = 100` Ir):* Processors with $u_{49} = 1$ transfer `rows[r-1][2^49 + x]` across 1 single hop (dim 49) to $u \oplus 2^{49}$ for local carry addition, then scatter odd rows back across dim 49 (1 hop).
  - Even for subproduct-tree levels $k \in \{17, \dots, 49\}$ (on a $(k+1)$-dim subcube of $2^{k+1}$ processors with $k + 1 \le 50$ Axis-1 node-bits and $(49 - k) + (k - 15) = 34$ constant local bits per node), charging **all `50 + 2 = 52` hops/grid element** (50 DIF/DIT stages + 2 unpack/bit-promotion hops) is a strict upper bound!

---

## 6. Literal $P = 2^{50}$-Processor ARMv8.0-A 48-Bit-VA Hypercube Cost Model & Complete Ledger

Under `classical-group-work-v2.json` and `COST_MODEL.md`, analytical scalar AArch64 instruction bounds are summed across all processors (including all transfers, sorting, and coordination) and normalized by $C = 20{,}000$ scalar instructions per dense $\mathbb{F}_{p^{12}}$ multiplication (calibrated from pinned `blst_fp12_mul = 22,996` Ir).

### 6.1 Native ARMv8.0-A 48-Bit-VA Machine & Shared-RAM Neighbor Interconnect (Zero Augmented Instructions)

- **Processors & Local Addressing:** $P = 2^{50}$ identical standard scalar ARMv8.0-A 64-bit processors indexed $u \in \{0, 1\}^{50}$. Every processor's entire concurrent memory footprint across all 6 phases is strictly $\le 129{,}548{,}217{,}116{,}512\text{ B} < 2^{46.880483}\text{ B} \approx 117.823\text{ TiB} < 256\text{ TiB} = 2^{48}\text{ B}$ (standard ARMv8.0-A 48-bit user virtual address space). **Zero `bank-select`, zero non-native instructions, zero pointer aliasing:** every local array access is a literal native ARMv8.0-A `ldr`/`str` from a standard 64-bit pointer!
- **50D Hypercube Shared-RAM Neighbor Windows & Synchronous Lockstep Execution:** Each hypercube edge $\{u, u \oplus 2^k\}$ ($k = 0, \dots, 49$) is a `64 KiB` shared-memory double-buffered window mapped at fixed offsets inside both endpoints' native 48-bit VA spaces (`50 * 64 KiB = 3.125 MiB` per processor, explicitly included in per-node and total RAM). Each `64 KiB` window splits into two `32 KiB` directional halves (`u -> v` and `v -> u`), and each `32 KiB` directional half splits into two `16 KiB` ping-pong slots (`slot s in {0, 1}`), where each `16 KiB` slot holds **`2,040` data words (`16,320` bytes) + `8` control words (`64` bytes, 1 cache line) storing per-slot `tx_seq[s]` and `rx_ack[s]`** (`2 * (16,320 + 64) = 32,768 B = 32 KiB` exact!).
- **Literal ARMv8.0-A 1-Hop Word Exchange Derivation (`25` Ir per 64-bit word hop per node):**
  All $P = 2^{50}$ identical scalar ARMv8.0-A cores execute **synchronous instruction-lockstep** fixed-iteration, constant-instruction-count branchless kernels (every Radix-2 butterfly, cyclic shift, and branchless `subs/sbcs/csel/cinc` Bitonic merge-split iteration executes an identical instruction count regardless of data, so no processor waits or busy-spins and there is **zero reliance on `WFE`/`SEV` architectural hint behavior**). In each synchronous batch `b` (using slot `s = b & 1`) of $B_{\mathrm{msg}} = 2{,}040$ 64-bit words:
  1. Check prior slot acknowledgment `ldar x_tmp, [x_rx_ack_s]; cmp x_tmp, x_prev_seq` (`2` insns, immediately satisfied at lockstep boundary) so slot `s` is never overwritten before the neighbor has finished reading batch `b - 2`.
  2. Copy `2,040` words from local buffer into edge-$k$ TX slot `s`: `ldr`, `str`, `add`, `cmp`, `b.lt` (`5` insns/word).
  3. Publish per-slot sequence counter: `stlr x_seq, [x_tx_seq_s]; dmb ish` (`2` insns per batch).
  4. Read peer's matching slot sequence counter at the lockstep boundary: `ldar x_tmp, [x_rx_seq_s]; cmp x_tmp, x_seq` (`2` insns per batch, immediately satisfied on first check).
  5. Copy `2,040` words from peer's RX slot `s` into local buffer (`5` insns/word), then acknowledge consumption via `stlr x_seq, [x_tx_ack_s]; dmb ish` (`2` insns per batch).
  Total executed instructions per 64-bit word per node (covering both sending 1 word AND receiving 1 word at that node): $\approx 10.004$ scalar AArch64 instructions, conservatively charged at **`25` Ir per 64-bit word hop** (`2.5x` margin). Consistently:
  - **1-hop 64B (8-word) record exchange:** `8 * 25 = 200` Ir per node per hop.
  - **1-hop 608B (76-word) record exchange:** `76 * 25 = 1,900` Ir per node per hop.
- **Branchless Constant-Instruction Merge-Split Verification:** Each iteration of local 64B merge-split executes a branchless 6-word `subs/sbcs` compare (`18` insns) + 2-word `(list_id, idx)` tie-break (`6` insns) + bounds/select `csel` (`8` insns) + 8-word load/store (`16` insns) + `2 cinc`/loop (`5` insns) = `53` exact constant instructions (`<= 150` Ir charged, `2.8x` margin). Each iteration of 608B merge-split executes a branchless 72-word `subs/sbcs` compare (`216` insns) + tie-break/bounds (`16` insns) + 76-word copy (`152` insns) + loop (`5` insns) = `389` exact constant instructions (`<= 800` Ir charged, `2.05x` margin).
- **Global Synchronization Barriers (`20,000` barriers charged):** Each 50D hypercube butterfly barrier executes 50 synchronous 1-hop 1-word exchanges (`50 * 25 = 1,250` Ir/node/barrier, summed across all $2^{50}$ nodes = $1{,}250 \cdot 2^{50}$ Ir/barrier). We conservatively charge `20,000` global barriers (`> 1.5x` the actual ~12,000 phase/stage boundaries) plus the 50-stage `4 KiB` setup broadcast and 15-prime local twiddle table construction (`15 * 2^34 * 30` Ir/node) in `coord_barriers_twid`.

### 6.2 Analytical Scalar AArch64 Kernel Bounds (Line-by-Line Derived, Native 48-Bit VA)

| Operation | Charged `Ir` | First-Principles Scalar ARMv8.0-A Derivation |
| --- | ---: | --- |
| `hop_word` / `hop_64b` / `hop_608b` | `25` / `200` / `1,900` | Lockstep native `ldr`/`str` TX+RX copy + per-slot `stlr`/`ldar`/`dmb ish` seq/ack (`~10` Ir/word $\le 25$; $\times 8$ for 64B, $\times 76$ for 608B) |
| `bfly_r2` (Radix-2 butterfly) | `36` | 21 exact scalar insns (`3 ldr`, `3 mul`, `2 umulh`, `adds/adc`, `2x subs/csel`, `2 add`, `1 sub`, `2 str`, `subs/b.ne`) + 15 Ir margin |
| `ntt_elem_oh` (per elem/axis) | `120` | Per-element Mont-in (`20`) + local bitrev (`40`) + $N^{-1}$ scale (`20`) + Mont-out (`20`) + stage twiddle / pad margin (`20`) |
| `2d_carry` | `100` | 1-hop dim-49 carry transfer (`25`) + local mod-$q$ add/csel (`10`) + 1-hop dim-49 re-stripe (`25`) + loop/margin (`40`) |
| `pw_mul` | `40` | Native 48b VA: `2 ldr` (`2`) + `mont61_mul` (`20`) + `1 str` (`1`) + loop/margin (`17`) |
| `pw_ratmerge` | `100` | Native 48b VA: `4 ldr` (`4`) + 3× `mont61_mul` (`60`) + 2 adds (`4`) + `2 str` (`2`) + loop/margin (`30`) |
| `fwd_modq` | `1,800` | Native 48b VA: 6-limb `ldr` (`12`) + 15 primes × 5-step Horner (`1,650`) + 15 `str` (`30`) + ctrl (`108`) |
| `crt_modp` | `4,200` | Native 48b VA: 15 `ldr` (`30`) + 15 inv-muls (`375`) + 15×14-limb MAC (`1,500`) + mod $Q$ (`400`) + mod $p$ (`1,725`) + `str`/ctrl (`170`) |
| `fp_addsub` | `60` | Native 48b VA: 12 `ldr` + 6-limb add/sub & cond $\pm p$ (`25`) + 6 `str` + loop/margin (`17`) |
| `pack_rec64` | `80` | Native 48b VA: pack 6-limb $\mathbb{F}_p$ key + 128b tagged index + local incremental $b_{r,u} \bmod r$ zero-denom sentinel check |
| `fp_mul` | `750` | 6-limb $\mathbb{F}_p$ mul ($\approx 2\times$ pinned `blst_fp_mul = 383` Ir in `COST_MODEL.md`) |
| `scalar_mul_r` / `scalar_inv_r` | `350` / `180,000` | 4-limb mul mod $r$ ($\approx 250 \le 350$ Ir); Fermat $b^{r-2} \bmod r \le 510 \times 350 = 178{,}500$ Ir |
| `gt_mul` / `frob` | `23,000` / `15,000` | Pinned `blst_fp12_mul = 22,996` Ir rounded up; Frobenius = 10 $\mathbb{F}_p$ muls by cached constants + sign flips |
| `gt_exp` (plain 255-bit) | `11,750,000` | Plain binary square-and-multiply: $\le 510 \times 23{,}000 + 20{,}000$ loop/bit-test overhead (zero Win8/GLV) |
| `orbit_leaf` (naive deg-12) | `8,910,000` | Literal naive $\mathbb{F}_{p^{12}}[X]$ count: $22$ Frobenius + $360 \ge 354$ dense $\mathbb{F}_{p^{12}}$ muls + $500$ $\mathbb{F}_{p^{12}}$ adds at `600` Ir |
| `radix64_local` / `radix608_local` | `120` / `800` | Native 48b VA 16-bit LSD radix pass (count + 65,536-bin prefix sum + scatter) on 64B (8-word) / 608B (76-word) records |
| `bitonic_merge64` / `bitonic_merge608` | `150` / `800` | Native 48b VA branchless two-pointer merge-split (strict `(key,tag,idx)` order: `53 <= 150` Ir for 64B; `389 <= 800` Ir for 608B) |
| `merge_scan64` / `bsearch_608b` | `80` / `600` | Native 48b VA adjacent `(key, 0)->(key, 1)` scan / worst-case 72-word comparison probe (word 71..0) |
| `tbl_rec_build` | `500` | Native 48b VA 608B record write + $h_c = h_0 p^{s^*} \bmod r$ + consecutive $\omega_d$ power step (`+ 3 * scalar_mul_r`) |

**Itemized Cold-Start Setup, Online Parameter Construction & Final Verification (`350,000,000` Ir):**
- Online construction from $(p, r)$ (justifying `0` bytes uncharged advice): factoring the fixed public integer $r - 1$ (largest prime factor $254{,}760{,}293 < 2^{28}$) via trial division $< 1{,}000$, deterministic Brent Pollard-$\rho$, integer square root, and deterministic Miller-Rabin (`23,792` walk steps, $< 3 \times 10^7$ Ir), finding primitive root $7 \bmod r$ and $\omega_d = 7^{(r-1)/d} \bmod r$ ($< 2 \times 10^6$ Ir), scanning $c = 2047 \dots 1767$ to construct all 15 Proth primes, primitive roots, and Montgomery/CRT constants ($< 5 \times 10^6$ Ir) — conservatively **`100,000,000` Ir**.
- Input decoding and subgroup validation ($Q \in E_2 \setminus \{\infty\}$, $[r]Q = \infty$, $z^r = 1$): **`25,000,000` Ir**.
- Setup pairing $g = e(P_0, Q)$ (64-bit Miller loop + easy FE + 1,901-mul binary hard FE $\le 48.3\text{M}$ Ir): **`60,000,000` Ir**.
- Bounded exact rejection sampling ($116 \times 64 = 7{,}424$ worst-case 6-limb draws/compares $< 5 \times 10^5$ Ir): **`5,000,000` Ir**.
- Four initial $\mathbb{G}_T$ base exponentiations ($g^\alpha, g^\beta, g^\gamma, g^\delta$) + $z \cdot g^\alpha$: **`47,023,000` Ir**.
- Final output $P = [a]P_0 \in \mathbb{G}_1$ ($\le 5\text{M}$ Ir) + final pairing verification $e(P, Q) = z$ (`60M` Ir) + canonical JSON encoding (`1M` Ir): **`66,000,000` Ir**.
- **Subtotal:** `303,023,000` Ir, conservatively rounded up to **`350,000,000` Ir** (`17,500` dense $\mathbb{F}_{p^{12}}$ units).

### 6.3 Total Computation Breakdown at Headline $(d, M, L=56)$ (Summed Across All $P = 2^{50}$ Processors)

| Component | $\log_2(\text{Ir})$ | Share of Total |
| --- | ---: | ---: |
| `bitonic_sort_merge` (local 24-pass LSD + 1,275-stage Bitonic sort + 50-stage Phase-6 merge) | `108.7055` | `32.873%` |
| `hcube_ntt_route` (50-stage hypercube DIF/DIT + 2 align hops, reversal, Newton gather/scatter) | `108.4310` | `27.177%` |
| `series_exp` (2-sided streaming, full-stage Radix-2 + elem OH + CRT15) | `108.2106` | `23.326%` |
| `subprod_tree` (2 independent constant-1 split trees) | `107.4307` | `13.586%` |
| `leaves_orbit` ($2 D_{\mathrm{eff}}/12$ naive leaves + plain 255b `gt_exp`, 100% node-local) | `104.8323` | `2.243%` |
| `newton_inv` (2 independent inversions mod $X^{2^{83}}$) | `103.3156` | `0.784%` |
| `verify_tbl` (canonical `{g^h}` table + 288-pass local radix + 1,275-stage Bitonic merge-split) | `96.9693` | `0.010%` |
| `coord_barriers_twid` (20,000 × 50D butterfly barriers + setup broadcast + 15-prime twiddle build) | `92.8138` | `0.001%` |
| `setup_final` (itemized cold-start construction, validation, pairings, output on Node 0) | `28.3828` | `< 0.001%` |
| `verify_cands` (`verify_cap = 1`, $\le 51$-probe E-cube 608B bsearch, 2 cmps/probe + 24 local probes) | `25.0037` | `< 0.001%` |
| **Total scalar AArch64 instructions (summed across all $2^{50}$ processors)** | **`110.310534`** | **`100.000%`** |
| **Normalized score $\log_2(\text{Ir} / 20{,}000)$** | **`96.022821`** | **Claimed bound: `96.500000` (`+0.477179` bits / `+39.2%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 1609828104056880236736578383709560$ satisfies $T^2 \le 20000^2 \cdot 2^{193}$ ($T / 20{,}000 < 2^{96.5}$).

---

## 7. Exact-Integer Per-Node (`< 2^48` B) & Total 6-Phase Peak Memory Schedule and Limitations

Using exact Python integer arithmetic (`ledger_recp.py`) across all $P = 2^{50}$ processors, with resident per-node fixed allocations of `1.875 TiB` (all 15 primes' length-$2^{35}$ local Axis-2 twiddle tables) + `3.125 MiB` (50 × `64 KiB` hypercube edge shared-RAM windows) + `4 MiB` (code, 65,536-bin radix histogram, stack):

| Phase | Concurrent Live Per-Node Buffers ($B_{\mathrm{loc}} = 2^{33}$, $m_{\mathrm{pad}} \approx 2^{38.86}$) | Per-Node $\log_2(\text{B})$ | Total $\log_2(\text{B})$ |
| --- | --- | ---: | ---: |
| Phase 1 (`tbl_sort`) | 3 local 608B `{g^h}` buffers (`cur`, `peer_rx`, `out`) + fixed local | `40.9182` | `90.9182` |
| Phase 2 (`tree_dfs`) | `{g^h}` + List A + DFS stack ($6 B_{\mathrm{loc}} \cdot 64$ B) + NTT scratch ($336 B_{\mathrm{loc}}$ B) + fixed | `45.1895` | `95.1895` |
| Phase 3 (`newton`) | `{g^h}` + List A + Newton polys ($3 B_{\mathrm{loc}} \cdot 64$ B) + NTT scratch ($216 B_{\mathrm{loc}}$ B) + fixed | `45.0898` | `95.0898` |
| Phase 4 (`streaming`) | `{g^h}` + Lists A & B + polys ($5 B_{\mathrm{loc}} \cdot 64$ B) + cached $\widehat{I}, \widehat{D}$ ($720 B_{\mathrm{loc}}$ B) + scratch ($184 B_{\mathrm{loc}}$ B) + fixed | `46.1172` | `96.1172` |
| **Phase 5 (`list_sort`)** | **`{g^h}` + 4 local 64B list buffers (`done` + `cur`, `peer_rx`, `out`) + fixed — PEAK** | **`46.8805`** | **`96.8805`** |
| **Phase 6 (`verify`)** | **`{g^h}` + 4 local 64B merge buffers (`L`/`H` Bitonic merge) + fixed — PEAK** | **`46.8805`** | **`96.8805`** |

- **Exact integer per-processor peak RAM (Phases 5 & 6):** `129548217116512` bytes ($\le 2^{46.880483}\text{ B} \approx 117.823\text{ TiB}$), strictly **`< 281474976710656` bytes (`256 TiB` = $2^{48}$ B)** (`46.02%` of standard ARMv8.0-A 48-bit user VA!).
- **Exact integer total peak RAM across all $P = 2^{50}$ processors:** `145858325583108888747455807488` bytes ($\le 2^{96.880483}$ bytes).

**Limitations:**
1. **Physically unrealizable aggregate machine:** A cluster of $P = 2^{50}$ processors with total peak storage $\le 2^{96.880483}$ bytes ($\approx 1.459 \times 10^{29}$ bytes) cannot be constructed physically and would incur large physical area-time costs outside the instruction-sum parallel model of `classical-group-work-v2.json`. Both total storage (`memory_log2_bytes`) and per-processor storage (`< 2^48` B) are disclosed explicitly, and every local instruction, inter-node hop, bitonic merge-split stage, and barrier is charged strictly in native scalar ARMv8.0-A instructions summed over all processors.
2. **Scope of executable experiments:** Per `rules.md`, the Python tests in `evidence_recp.py` verify algebraic identities, `py_ecc` v8.0.0 FAPI-2 compatibility, 4-factor Bailey CRT convolution, 4D ($P = 16$-node) hypercube distributed 2D DIF/DIT NTT / cyclic shift / Batcher Bitonic Merge-Split / boundary-crossing merge / E-cube binary search, shared 72-word GT canonicalization, and end-to-end recovery at toy scale using deterministic seeded PRNGs. The production success probability and work bounds rest on the unconditional analytic proofs (Sections 4–6) and exact-integer ledger, not toy-to-production extrapolation.

---

## 8. Executable Verification (`evidence_recp.py`)

The declared experiment `verify_recp` (`evidence_recp.py`, stdlib-only inside the bounded Docker runner) independently checks all eight suites:
1. BLS12-381 `target-profile.json` constants, prime factorization of $r-1$, all `71,424` admissible divisors, headline $d$, exact order-$d$ generator $\omega_d$, and $p \bmod r \in \langle \omega_d \rangle$.
2. Pure-integer binary-squaring rational proof of $\epsilon_{\mathrm{cert}}(d)$, $E_{\mathrm{FP}}$, bounded-sampler abort loss $P_{\mathrm{samp}}$, and $\Pr[\mathrm{success}] \ge 0.450029 > 0.39$.
3. All 15×61-bit Proth primes, order-$2^{50}$ roots, zero-overflow Montgomery bound (`127` bits), `> 67.589348`-bit CRT headroom, executable 15-prime 4-factor Bailey 2D linear and cyclic polynomial-ring NTTs vs exact mod-$p$ multiplication, and the Newton cyclic-wrap non-contamination identity.
4. Full literal $P = 2^{50}$-processor ARMv8.0-A 48-bit-VA hypercube ledger (exact integer inequality $T^2 \le 20000^2 \cdot 2^{193}$) and exact-integer certification of per-node peak RAM (`129548217116512 < 2^48` B, `<= 2^46.880483` B), total peak RAM (`<= 2^96.880483` B), and preprocessing (`<= 2^82.760356` units).
5. Production BLS12-381 FAPI-2 `py_ecc` v8.0.0 pairing sign and `FQ12` basis isomorphism interop on a non-basepoint challenge $Q = [7]Q_0 \neq Q_0$ (plus optional live `py_ecc` check when installed).
6. Toy BLS12 FAPI-2 (`recover-P`) end-to-end solver on `BLS12_u4` and `BLS12_u-5` with non-basepoint $Q = [b]Q_0 \neq Q_0$: multi-block cyclic streaming ($\ge 10$ live cyclic updates + $1 + X\widetilde{D}$ split check), $L = 56$ single-trial `verify_cap = 1`, negative control period-alias separation, edge cases ($z = 1 \implies P = \infty$, $\beta = 0$, $\delta = 0$), forced zero-denominator skip (`skipped_zero_denom >= 1`), forced `F(0)`-alias regression (`verify_cap = 1`), and forced cross-list alias cap-exhaustion (`verify_cap = 1` aborts; `verify_cap = 2` recovers exact $P$).
7. Shared 72-word MSB GT serialization, 24-pass 64B LSD radix sort + lazy Cartesian equal-key merge, and 288-pass 608B LSD radix sort + word-71-to-0 binary search alignment.
8. **Executable 4D ($P = 16$-node) Hypercube Suite (`hypercube_verify.py`):** Direct-edge-only distributed 2D DIF/DIT CRT15 linear and cyclic polynomial-ring NTTs (`13 = 3*4 + 1` stages, bit-exact vs schoolbook mod $p$), congestion-free cyclic shift $+C \bmod 16$ and reflection $(U_0 - u) \bmod 16$, deterministic 10-stage Batcher Bitonic Merge-Split on 64B and 608B records, Phase-6 4-stage tagged A/B Bitonic Merge detecting a planted equal-key match crossing a processor boundary, and top-down E-cube binary search across the 16-node sorted 608B table.
