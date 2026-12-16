# Exploratory Mode A Single-Period (`L = 1`) Cube-Root-Scale Multiplicative-Orbit Collisions on a 48D ARMv8.0-A Hypercube for `bls12-381-fixed-g2-invert-g1` (`recover-P`)

## 1. Claim Summary (`classical-group-work-v2`)

This submission presents a self-contained Exploratory Mode A classical algorithm at a concrete verified operating point for the production `bls12-381-fixed-g2-invert-g1` (`recover-P`, FAPI-2) target. It uses zero STNFS or smoothness heuristics, zero auxiliary powers, zero uncharged advice, and **zero non-native or augmented machine instructions**: the entire attack executes on a literal synchronous parallel machine of $P = 2^{48}$ identical standard scalar ARMv8.0-A 64-bit processors connected as a 48-dimensional binary hypercube, where every processor uses strictly $< 2^{48}$ bytes (`173.528 TiB < 256 TiB`, `67.78%` of standard ARMv8.0-A 48-bit user virtual address space) and every memory access, neighbor transfer, and synchronization step uses only literal scalar ARMv8.0-A instructions summed over all $P = 2^{48}$ processors per `classical-group-work-v2.json`.

**Single Disclosed Exploratory Heuristic (H-FP — Exact Coset-Collision Cap $K_{\mathrm{coll}} \le 2^{150}$):** This submission operates with a single Gaussian period $L = 1$ ($F(a) = T(u_1 a)$) under **one explicitly disclosed heuristic (H-FP)** formulated precisely in terms of the fixed coset-period map $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$. Let $n := (r - 1)/d \approx 2^{176.87}$ be the number of nontrivial cosets of $H$ in $\mathbb{F}_r^\times$, and let $K_{\mathrm{coll}}$ be the exact number of unordered distinct coset pairs $\{C_1, C_2\}$ with $\bar{T}(C_1) = \bar{T}(C_2)$. At BLS12-381 scale where $p \approx 2^{381} \gg n^2 \approx 2^{353.75}$, the random-map birthday expectation is $\binom{n}{2}/p \approx 2^{-27.96} \ll 1$ (predicting global injectivity $K_{\mathrm{coll}} = 0$). **Heuristic H-FP** assumes only the strictly weaker density bound $K_{\mathrm{coll}} \le 2^{150}$ (over $2^{177.9}\times$ above random expectation; global injectivity is not even required). Conditioned on H-FP, every remaining probability term — pairwise-independent Bonferroni/Paley-Zygmund witness collision $\Phi(0.62) = 0.427800$ (**zero Poisson heuristic**), zero-denominator loss, bounded rejection sampling ($R_{\max} = 64$), 2-stage $P_{192}$ hash collisions, and the 8th-moment 48D radix-bucket overflow proof — is **100% unconditional in exact rational arithmetic**. All analytical scalar ARMv8.0-A kernel derivations are derived line-by-line in Sections 5–6 below (this document is 100% self-contained).

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `90.400000` | Strict upper bound over computed `90.165777` (`+0.234223` bits / `+17.6%` global reserve) |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ mul |
| `memory_log2_bytes` | `95.439029` | Upward-rounded supplementary exact-integer 6-phase total peak RAM (`<= 2^47.439029` B/node `< 2^48` B); physically unrealizable |
| `preprocessing_log2` | `81.781416` | Upward-rounded upper bound included inside `time_log2` (canonical `{g^h}` table + coordination/twiddles/Win8 tables + setup) |
| `success_probability` | `0.427765` | Exact rational lower bound **conditional on H-FP** (`0.42776528... >= 0.39`) |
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
4. **Recovery and verification:** Broadcast setup parameters from Processor `0` across all $P = 2^{48}$ processors via a 48-stage hypercube broadcast tree, solve $g^a = z$ in $\mathbb{G}_T$ using the distributed algorithm below (which depends only on $(g, z)$ and never on $b$), compute $P := [a]P_0 \in \mathbb{G}_1$ on Processor `0`, verify $e(P, Q) = z$ directly, and canonically encode $P$. By bilinearity, $e([a]P_0, Q) = e(P_0, Q)^a = g^a = z$ for the exact supplied $Q$.

---

## 3. Algorithm Specification

### 3.1 Multiplicative Subgroup $H$ and Frobenius Descent (Lemma 1)

For BLS12-381, the prime factorization of $r - 1$ is
$$r - 1 = 2^{32} \cdot 3 \cdot 11 \cdot 19 \cdot 10177 \cdot 125527 \cdot 859267 \cdot 906349^2 \cdot 2508409 \cdot 2529403 \cdot 52437899 \cdot 254760293^2,$$
which admits `71,424` distinct divisors $d \mid (r-1)$ divisible by $f := \operatorname{ord}_r(p) = 12$. We fix the concrete verified operating point (single-check rule `verify_cap = 1`):
- $L = 1$ (Exploratory Mode A single randomized Gaussian period $F(a) = T(u_1 a)$),
- $d = 298996858382038899458772 = 2^2 \cdot 3 \cdot 11 \cdot 19 \cdot 906349 \cdot 2508409 \cdot 52437899$ ($\log_2 d = 77.984477$),
- $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x57e6bb92be446ce6ab88da51eb6924fc8559aa8bc1d3be1b391512a413d21835}$ (exact order $d$),
- $D_{\mathrm{eff}} = d = 298996858382038899458772$ ($\log_2 D_{\mathrm{eff}} = 77.984477$), block size $B = 2^{78}$, multi-chunk overlap-add streaming parameters $\mathrm{os} = 8$ (chunk $S_1 = 7B$, ring length $8B = 2^{81} \le 2^{85}$) and $c = 6$ cached inverse chunks ($S_{\mathrm{tot}} = 6 S_1 = 42 B$ outputs per outer block),
- $M = 329743917057042922480861184$ ($\log_2 M = 88.091477$), split into $M_+ = M_- = M/2$ ($K_{\mathrm{outer},+} = K_{\mathrm{outer},-} = 13$ outer blocks = $26$ outer blocks and $K_{\mathrm{inner}} = 156$ inner chunks per list, with $24$ Step-2 wraps per list),
- bounded rejection retry cap $R_{\max} = 64$ per sample, stopping limit `verify_cap = 1`.

Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ have order $d$. Because $12 \mid d$ and $\operatorname{ord}_r(p) = 12$, the unique order-12 subgroup $\langle p \bmod r \rangle$ lies inside $H$. For any $a \in \mathbb{F}_r$, define the Gaussian period $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$. Using bounded exact rejection sampling (Section 4), sample a single uniform multiplier $u_1 \sim \operatorname{Unif}(\mathbb{F}_r^\times)$ and define the single-period fingerprint
$$F(a) := T(u_1 a) = \sum_{h \in H} g^{u_1 h a}.$$

**Lemma 1 (Frobenius Descent).** For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:
1. $T(a) \in \mathbb{F}_p$, $F(a) \in \mathbb{F}_p$, and $F(h' a) = F(a)$.
2. Setting $D_{\mathrm{eff}} = Ld$, the formal power series
   $$S_{a,\beta}(X) := \sum_{i \ge 0} F(a + i\beta) X^i = \sum_{s=1}^L \sum_{h \in H} \frac{w_s g^{u_s h a}}{1 - g^{u_s h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
   has unreduced polynomials $N_{a,\beta}, D_\beta \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{s=1}^L \prod_{h \in H}(1 - g^{u_s h \beta} X)$, $\deg D_\beta = D_{\mathrm{eff}}$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < D_{\mathrm{eff}}$.

*Proof.* Reindexing $h \mapsto h'h$ gives $T(h'a) = T(a)$. Since $p \bmod r \in H$, Frobenius gives $T(a)^p = \sum_{h \in H} g^{pah} = T(pa) = T(a)$, so $T(a) \in \mathbb{F}_p$ and $F(a) \in \mathbb{F}_p$. Partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ and each $s \in \{1, \dots, L\}$ yields a degree-12 orbit leaf
$$D_{s,O}(X) = \prod_{t=0}^{11}\bigl(1 - V_{s,h_0}^{p^t} X\bigr), \qquad N_{s,O}(X) = w_s \sum_{t=0}^{11} U_{s,h_0}^{p^t} \prod_{m \neq t}\bigl(1 - V_{s,h_0}^{p^m} X\bigr),$$
where $U_{s,h_0} = g^{u_s h_0 a}$ and $V_{s,h_0} = g^{u_s h_0 \beta}$. **Algebraic Trace-Newton Leaf Evaluation (16 $\mathbb{F}_{p^{12}}$ muls, 0 Frobenius calls):** In the tower basis $\mathbb{F}_{p^{12}} = \mathbb{F}_p[u]/(u^2+1)[v]/(v^3-\xi)[w]/(w^2-v)$, every non-constant basis monomial has zero trace, so $\operatorname{Tr}_{\mathbb{F}_{p^{12}}/\mathbb{F}_p}(z) = \sum_{t=0}^{11} z^{p^t} = 12 z_0 \bmod p$ for every $z \in \mathbb{F}_{p^{12}}$. Because $V \in \mathbb{G}_T$ satisfies $V^{p^6} = V^{-1}$, $D_{s,O}(X)$ is palindromic ($D[k] = D[12-k]$): computing $V^1, \dots, V^6$ (`5` $\mathbb{F}_{p^{12}}$ muls) gives power sums $S_k = \operatorname{Tr}(V^k) = 12(V^k)_0 \bmod p$, Newton's identities $k D[k] = -\sum_{j=1}^k D[k-j] S_j \bmod p$ recover $D[1..6] \in \mathbb{F}_p$ (`27` $\mathbb{F}_p$ muls), and mirroring yields all 13 coefficients. Computing $U, U V, \dots, U V^{11}$ (`11` $\mathbb{F}_{p^{12}}$ muls) gives $T_k = \operatorname{Tr}(U V^k) = 12(U V^k)_0 \bmod p$, and $N_{s,O}(X) = w_s \bigl(D_{s,O}(X) \sum_{k=0}^{11} T_k X^k\bigr) \bmod X^{12}$ (`78` $\mathbb{F}_p$ muls + `12` weight muls + `18` trace scalings + `27` Newton = `135` $\mathbb{F}_p$ muls total, alongside `16` $\mathbb{F}_{p^{12}}$ muls, verified bit-exact against naive expansion in `solver_e2e_recp.py`). For $a = x + \alpha$, $U_{s,h_0} = (z g^\alpha)^{u_s h_0}$ uses fixed-base Win8 exponentiation directly on $z g^\alpha$ without knowing $x$. $\square$

### 3.2 Fast Batch Evaluation via Constant-1 Split, Newton Inversion, and Multi-Chunk Overlap-Add Streaming

Sample $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ independently of $u_1$ (`indep4`). If any bounded sampler aborts or $\beta\delta = 0$, abort and return $\bot$. Otherwise evaluate two lists of length $M = M_+ + M_-$ over signed indices $i, j \in \{-M_-, \dots, M_+ - 1\}$:
$$A_i = F(x + \alpha + i\beta), \qquad B_j = F(\gamma + j\delta).$$
Both lists are computed via four algebraic steps in $\mathbb{F}_p[X]$:
1. **Constant-1 Split Subproduct Tree:** Represent every node denominator as $D(X) = 1 + X \widetilde{D}(X)$ ($\deg \widetilde{D} = m - 1$, length $m$). Merging $(N_1, \widetilde{D}_1)$ and $(N_2, \widetilde{D}_2)$ of length $\le m$ requires products $\widetilde{D}_1 \widetilde{D}_2$ and $N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1$ of degree $\le 2m - 2$ inside a length-$N_{\mathrm{grid}} = 2 \cdot 2^{\lceil \log_2 m \rceil} \ge 2m$ linear 1D NTT. Because $\deg(X \cdot \widetilde{D}_1 \widetilde{D}_2) \le 2m - 1 < N_{\mathrm{grid}}$ and $\deg(X \cdot (N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)) \le 2m - 1 < N_{\mathrm{grid}}$, multiplying both products pointwise by $\omega_{N_{\mathrm{grid}}}^{k(u,j)}$ in the permuted BPC NTT domain prior to the inverse DIT NTT computes $X \widetilde{D}_1 \widetilde{D}_2$ and $X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$ with zero wraparound directly in natural cyclic striping (**zero distributed shift hops**), followed by 100% local $\mathbb{F}_p$-additions $\widetilde{D}_{\mathrm{out}} = (\widetilde{D}_1 + \widetilde{D}_2) + X \widetilde{D}_1 \widetilde{D}_2$ and $N_{\mathrm{out}} = (N_1 + N_2) + X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$.
2. **Newton Inversion $I_0 = D(X)^{-1} \bmod X^{S_1}$ & Chunk Extension ($S_1 = 7B$, $c = 6$):** Doubling $n \to 2n$ up to $S_1 = 7B$ computes $I_0 = D(X)^{-1} \bmod X^{S_1}$. We then compute $c - 1 = 5$ subsequent chunks $I_1, \dots, I_5$ of $D(X)^{-1} \bmod X^{c S_1} = \sum_{m=0}^{c-1} X^{m S_1} I_m(X)$ via $5$ exact $1/D$ streaming steps using the exact length-$2B$ linear product $I_{t-1}^{\mathrm{top}} D$ and length-$8B$ product $R_{\mathrm{next}} I_0 \bmod X^{S_1}$. All $c = 6$ chunks $\widehat{I}_0, \dots, \widehat{I}_5$ (length $8B = 2^{81}$) and $\widehat{D}$ (length $2B = 2^{79}$) are transformed once and cached across both positive and negative palindromic halves.
3. **Two-Sided Palindromic Extraction:** Since $d$ is even, $-1 \in H$, so $D(X)$ is palindromic ($X^{D_{\mathrm{eff}}} D(1/X) = D(X)$) and $-\operatorname{rev}_{D_{\mathrm{eff}}-1}(N_{a,\beta})(X) / D_\beta(X)$ extracts the $M_-$ negative-step values using the same cached $\widehat{I}_0, \dots, \widehat{I}_5$ and $\widehat{D}$. On the 48D hypercube, reversing index $i = r \cdot 2^{48} + u$ to $(D_{\mathrm{eff}} - 1) - i$ maps node $u \mapsto (U_0 - u) \bmod 2^{48}$, executed congestion-free in $48$ bit-flip hops + $48$ bijective cyclic-shift hops, charged in full.
4. **Multi-Chunk Overlap-Add 1D Streaming ($\mathrm{os} = 8, c = 6$, 0-Hop Local Overlap-Add):** Starting from $R_0 = N$ (or $-\operatorname{rev}(N)$), each outer block $t = 0, \dots, K_{\mathrm{outer},\pm} - 1$ produces $S_{\mathrm{tot}} = c S_1 = 42 B$ exact outputs:
   - Compute **one** forward length-$8B$ NTT $\widehat{R}_t = \operatorname{NTT}_{8B}(R_t)$ (amortized across all $c = 6$ chunks).
   - For $m = 0, \dots, c - 1$: compute $P_m = \operatorname{INTT}_{8B}(\widehat{R}_t \odot \widehat{I}_m)$ (exact linear product since $\deg(R_t I_m) \le 8B - 2 < 8B$). In the 7-prime residue domain before CRT7, add the saved length-$B$ carry tail $P_{m-1}[S_1 \dots S_1 + B - 1]$ into $P_m[0 \dots B - 1]$ (`ir_res_overlap_add = 12` Ir/elem/prime) and apply Direct Explicit CRT7 **once per output** (max integer sum $\le D_{\mathrm{eff}}(p-1)^2 < B(p-1)^2$, `> 13.59` bits CRT7 headroom; `0` network hops since $P = 2^{48} \mid B$ and $P \mid S_1$!).
   - For $t + 1 < K_{\mathrm{outer},\pm}$: extract the last $B$ outputs $F_t^{\mathrm{top}}$ (`0` hops since $P \mid (S_1 - B)$), compute the length-$2B$ linear product $F_t^{\mathrm{top}} D$, and set $R_{t+1}[j] = -[X^{B+j}](F_t^{\mathrm{top}} D)$ ($0 \le j < D_{\mathrm{eff}}$, `0` hops since $P \mid B$).

### 3.3 Distributed Canonical `{g^h}` Table, 2-Stage 8-Wise $P_{192}$ Hash, 48D Radix-Bucket Routing, and Recovery

1. **Canonical `{g^h}` Table (Phase 1):** Partition the $d/12$ Frobenius-orbit representatives evenly across all $P = 2^{48}$ processors ($n_{\mathrm{tbl}, u} = \lceil (d/12)/2^{48} \rceil = 88{,}520{,}853$ records/node, padded with $\le 1$ sentinel `KEY_MAX` record). Each processor computes its consecutive powers using Fixed-Base Win8 exponentiation on $g$ (`4.5 MiB` table built cold on every processor), forms the 608-byte canonical record $(\operatorname{canon}(g^{h_0}),\, h_c)$ (word 71 MSB), runs 288 passes of local 16-bit LSD radix sort, and merges globally across all $P = 2^{48}$ nodes via deterministic `1,176`-stage 48D Hypercube Batcher Bitonic Merge-Split.
2. **2-Stage 8-Wise $P_{192}$ Proth-$2^{128}$ Hash, 40-Byte Record Packing, and 48-Stage Lockstep Radix-Bucket Routing (Phases 4–5):** Construct online the certified 192-bit Proth-$2^{128}$ prime $P_{192} = (2^{64} - 63)\cdot 2^{128} + 1$ (deterministic Proth witness $g = 3$). Sample $(a_0, a_1, a_2) \sim \operatorname{Unif}(\mathbb{F}_{P_{192}}^3)$ and $(c_0, \dots, c_7) \sim \operatorname{Unif}(\mathbb{F}_{P_{192}}^8)$ via bounded exact rejection sampling ($R_{\max} = 64$) and compute $h(y) = (a_0 y_0 + a_1 y_1 + a_2 y_2) \bmod P_{192}$ and $K(y) = \sum_{m=0}^7 c_m h(y)^m \bmod P_{192}$ (low 48 bits `dest = K mod 2^48`, remaining 144 bits = exact `9 x 16` local LSD radix passes). Every processor starts with $m_{\mathrm{pad}} = \lceil M_+/2^{48} \rceil + \lceil M_-/2^{48} \rceil = 1{,}171{,}485{,}724{,}630$ records per list and executes **48 synchronous fixed-length lockstep hypercube butterfly routing stages** ($s = 0, \dots, 47$) with strict worst-case capacities $C_{\mathrm{node}} = \lceil 1.01 m_{\mathrm{pad}} \rceil = 1{,}183{,}200{,}581{,}877$ and $C_{\mathrm{send}} = \lceil 0.51 m_{\mathrm{pad}} \rceil = 597{,}457{,}719{,}562$ (`ir_hop_40b = 20` Ir/rec; zero polling loops; routing abort probability $< 6.21 \times 10^{-8}$).
3. **100% Local LSD Radix Sort, Strictly Linear Local Two-Pointer Merge, and Variable-Base Candidate Verification (`verify_cap = 1`, Phase 6):** On each processor $u$, 9 passes of 100% local 16-bit LSD radix sort sort the remaining 144 bits, followed by a strictly linear $O(|A_u| + |B_u|)$ local two-pointer min-pair merge scan and 48-stage global min-reduction tree delivering `(i*, j*)` to Processor `0`. Processor `0` computes $W = (z g^{\alpha + i^*\beta})^{b_{j^*}^{-1} \bmod r}$ using **plain variable-base 255-bit binary exponentiation (`ir_gt_exp_var = 11,750,000` Ir)**, executes a $\le 49$-probe top-down E-cube binary search across the globally sorted `{g^h}` table plus $\le 27$ local probes, recovers $a = (h b_{j^*} - \alpha - i^*\beta) \bmod r$, computes $P = [a]P_0 \in \mathbb{G}_1$, verifies $e(P, Q) = z$, and returns $P$.

---

## 4. Exploratory Mode A Probability Analysis (Single Disclosed Heuristic H-FP)

**Theorem 2 (Unconditional Cyclotomic Norm Bound — Baseline Context).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right) \approx 0.103736.$$

*Proof.* Let $\zeta = e^{2\pi i / r}$, $K = \mathbb{Q}(\zeta)$, and $\mathcal{O}_K = \mathbb{Z}[\zeta]$. Set $C := \sum_{h \in H} \zeta^{ah} - \sum_{h \in H} \zeta^{bh} \in \mathcal{O}_K$. Since $\{\zeta^1, \dots, \zeta^{r-1}\}$ is a $\mathbb{Z}$-basis of $\mathcal{O}_K$ and $aH, bH \subset \{1, \dots, r-1\}$ are disjoint nonempty sets, $C \neq 0$, so $|\operatorname{N}_{K/\mathbb{Q}}(C)| \ge 1$. Under the $r - 1$ embeddings $\sigma_u: \zeta \mapsto \zeta^u$ ($u \in \mathbb{F}_r^\times$), write $C_u = \sum_{m=0}^{r-1} c_m \zeta^{um}$ with $c_m = \mathbf{1}_{m \in aH} - \mathbf{1}_{m \in bH}$ and $C_0 = d - d = 0$. Parseval's identity gives $\sum_{u=1}^{r-1} |C_u|^2 = r \sum_{m=0}^{r-1} c_m^2 = 2dr$, so AM-GM yields $|\operatorname{N}_{K/\mathbb{Q}}(C)| = (\prod_{u=1}^{r-1} |C_u|^2)^{1/2} \le (2dr/(r-1))^{(r-1)/2}$. Let $\mathfrak{p} = \ker(\mathcal{O}_K \to \mathbb{F}_{p^{12}},\, \zeta \mapsto g)$ and $\mathcal{B} = \{u \in \mathbb{F}_r^\times : T(ua) = T(ub)\}$. Every $u \in \mathcal{B}$ satisfies $\sigma_u(C) \in \mathfrak{p}$, so $\operatorname{N}_{K/\mathbb{Q}}(C) \in \mathfrak{p}^{|\mathcal{B}|}$. Since $p \neq r$ is unramified in $K$, $p^{|\mathcal{B}|} \mid \operatorname{N}_{K/\mathbb{Q}}(C)$, hence $p^{|\mathcal{B}|} \le (2dr/(r-1))^{(r-1)/2}$. Taking $\log_2$ and dividing by $(r-1)\log_2 p$ yields $q_{a,b} = |\mathcal{B}|/(r-1) \le \epsilon(d)$. $\square$

### 4.1 Exact Coset-Collision Formulation and Single Disclosed Heuristic (H-FP)

Let $n := (r - 1)/d$ be the number of nontrivial cosets of $H$ in $\mathbb{F}_r^\times$ ($\log_2 n = 176.872613$ at our headline $d$), and let $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$ be the fixed coset-period map $\bar{T}(aH) = T(a)$. Define the exact integer count of colliding unordered distinct coset pairs of $\bar{T}$:
$$K_{\mathrm{coll}} := \#\bigl\{\{C_1, C_2\} \subset \mathbb{F}_r^\times / H : C_1 \neq C_2,\; \bar{T}(C_1) = \bar{T}(C_2)\bigr\}.$$
**Important precision:** Because $T$ is $H$-invariant, multiplying by a random $u_1 \in \mathbb{F}_r^\times$ only permutes $\bar{T}$, so for any fixed pair $(a, b)$ with $aH \neq bH$, $\Pr_{u_1}[T(u_1 a) = T(u_1 b)] \in \frac{1}{n}\mathbb{Z}$ (requiring $\le 1/p$ per fixed pair when $p > n$ would force global injectivity $K_{\mathrm{coll}} = 0$). However, averaging over the **algorithm's independent uniform shifts $(\alpha, \gamma) \sim \operatorname{Unif}(\mathbb{F}_r^2)$** gives an **exact unconditional identity** for every cross-list index pair $(i, j)$ (for any fixed $u_1 \in \mathbb{F}_r^\times$): because $a_i = x + \alpha + i\beta$ and $b_j = \gamma + j\delta$ are exact independent uniform on $\mathbb{F}_r^2$,
$$\Pr_{\alpha,\gamma}\bigl[a_i, b_j \neq 0,\; a_i H \neq b_j H,\; T(u_1 a_i) = T(u_1 b_j)\bigr] = \frac{2 d^2 K_{\mathrm{coll}}}{r^2} = \frac{2 K_{\mathrm{coll}}}{n^2}\left(1 - \frac{1}{r}\right)^2 < \frac{2 K_{\mathrm{coll}}}{n^2},$$
and by linearity of expectation (requiring zero cross-pair independence),
$$\mathbb{E}\bigl[\mathrm{FP}_{\mathrm{period}}\bigr] = M^2 \cdot \frac{2 d^2 K_{\mathrm{coll}}}{r^2} < M^2 \cdot \frac{2 K_{\mathrm{coll}}}{n^2}.$$
Similarly, for any distinct indices $i_1 \neq i_2$ within the same list, $(a_{i_1}, a_{i_2})$ is uniform on $\{(u, v) \in \mathbb{F}_r^2 : u \neq v\}$ over $(\alpha, \beta) \sim \operatorname{Unif}(\mathbb{F}_r \times \mathbb{F}_r^\times)$, giving exact within-list cross-coset collision probability $\frac{2 d^2 K_{\mathrm{coll}}}{r(r-1)} = \frac{2 K_{\mathrm{coll}}}{n^2}\cdot\frac{r-1}{r} < \frac{2 K_{\mathrm{coll}}}{n^2}$.

**Single Disclosed Exploratory Heuristic (H-FP — Production Coset-Collision Cap $K_{\mathrm{coll}} \le 2^{150}$):**
1. **Exact Algebraic Obstruction Exclusion (Why no structural symmetry forces collisions):**
   - *Characteristic-0 Injectivity (Unconditional):* Over $\mathbb{C}$, the complex Gaussian periods $\eta_c = \sum_{h \in H} \zeta_r^{c h}$ ($c \in \mathbb{F}_r^\times / H$) satisfy $\eta_a = \eta_b \iff aH = bH$ because $\{\zeta_r^1, \dots, \zeta_r^{r-1}\}$ is a $\mathbb{Z}$-basis of $\mathcal{O}_{\mathbb{Q}(\zeta_r)}$. Thus the irreducible period polynomial $P_H(X) = \prod_{c}(X - \eta_c) \in \mathbb{Z}[X]$ of degree $n$ has **zero repeated roots in $\mathbb{C}$** ($\Delta(P_H) \neq 0$); every collision in $\mathbb{F}_p$ is strictly an accidental modular reduction $p \mid (\eta_a - \eta_b)$.
   - *Automorphism-Quotient Exhaustion (Unconditional):* The only field and group automorphisms of $\mathbb{G}_T \subset \mathbb{F}_{p^{12}}^\times$ are Frobenius $\phi_p: g^a \mapsto g^{pa}$ ($a \mapsto pa \in aH$, since $\operatorname{ord}_r(p) = 12 \mid d$) and inversion $g^a \mapsto g^{-a}$ ($a \mapsto -a \in aH$, since $2 \mid 12 \mid d$). Zero residual Galois or inversion symmetries remain on $\mathbb{F}_r^\times / H$ to induce systematic collisions.
2. **Production Density Cap ($K_{\mathrm{coll}} \le 2^{150}$):** At production BLS12-381 scale ($n \approx 2^{176.87}$, $p \approx 2^{381} \gg n^2 \approx 2^{353.75}$), the random-map birthday expectation for $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$ is
$$\mathbb{E}_{\mathrm{rand}}\bigl[K_{\mathrm{coll}}\bigr] = \frac{\binom{n}{2}}{p} \approx 2^{-27.955446} \ll 1,$$
which predicts global injectivity ($K_{\mathrm{coll}} = 0$). Under **Heuristic H-FP**, we assume only the vastly weaker Exploratory Mode A density bound
$$K_{\mathrm{coll}} \le K_{\max} := 2^{150}$$
(allowing up to $2^{150} \approx 1.43 \times 10^{45}$ colliding coset pairs — over **$2^{177.9}\times$ worse than random-map expectation**, without requiring global injectivity $K_{\mathrm{coll}} = 0$). Under H-FP, the exact rational cross-coset collision rate is $\rho_{\mathrm{period}} := 2 K_{\max} / n^2 \approx 2^{-202.75}$, giving $\mathbb{E}[\mathrm{FP}_{\mathrm{period}}] \le M^2 \rho_{\mathrm{period}} \approx 1.009 \times 10^{-8}$, which is over `3,400x` smaller than the unconditional 2-stage $P_{192}$ hash false-positive bound $E_{\mathrm{trunc}} = 2 M^2 / P_{192} \approx 3.464 \times 10^{-5}$.
3. **3-Tier Multi-Regime Empirical Calibration & Production-Curve Evidence (`evidence_recp.py`):**
   - **Tier 1 — Birthday-Regime Collision-Rate Calibration (12 exhaustive censuses where collisions actually occur):** Across 7 $k = 12$ prime pairs ($p \in [3571, 12899], r \in [3613, 3709], d \in \{12, 24, 36, 48\}, n \in [77, 309]$) chosen in the birthday regime $\binom{n}{2}/p \in [0.38, 13.33]$, exhaustive enumeration observes **`49` total colliding coset pairs vs `55.72` predicted by $\sum \binom{n}{2}/p$ (ratio `0.879`, within $0.9\sigma$ of `1.000`)**, directly calibrating the random-map model constant factor on Gaussian periods rather than only checking zero-collision regimes.
   - **Tier 2 — Sparse-Regime BLS12 Scaling Ladder (`10b -> 13b -> 34b` $p$):** Exhaustive all-cosets censuses on `BLS12_u4` ($p = 727$: `1` collision at $n = 20$ vs `0.2613` expected, discrete density $1/190$; `0` on the other 3 divisors) and `BLS12_u-5` ($p = 7,207$: `0` collisions on all 4 divisors), plus **`BLS12_u-56` (`34`-bit $p = 10,647,363,907, r = 9,831,361$, identical $p \equiv 3 \pmod 4$ tower, $d \in \{12, 60, 240 \approx r^{0.34}\}$ matching production exponent $d \approx r^{0.31}$):** `200/200` distinct cosets per divisor along arithmetic progressions $\alpha + i\beta$ yield **`0` collisions** and low-nibble $\chi^2_{16} \in \{7.04, 9.44, 18.24\}$ (expected `15.0`).
   - **Tier 3 — Actual Production BLS12-381 (`381`-bit $p$, `255`-bit $r$) Progression & Uniformity Suite:** Evaluating $T(a) = \sum_{h \in H_d} g^{a h} \in \mathbb{F}_p$ directly on the production BLS12-381 curve ($g = e(P_0, [7]Q_0)$) across 4 real admissible production divisors $d \in \{12, 24, 36, 48\}$ (`128` distinct cosets each along $\alpha + i\beta$, `512` real 381-bit Gaussian periods) yields **`0` collisions** across all 4 divisors, low-nibble $\chi^2_{16} \in \{23.00, 14.25, 17.75, 14.25\}$ (expected `15.0`), and mean $T(a)/p \in \{0.5070, 0.4739, 0.5040, 0.4996\}$.
   - **Live `L = 1, verify_cap = 1` Toy Recoveries:** `6/6` seeded trials on `BLS12_u-5` ($d = 24$) recovered exact $P$ with `0` false-positive rejections.
- **Explicit Limitation:** While the algebraic obstruction exclusion and 3-tier calibration across `10b`–`381b` primes support the applicability of the random-map model to $\bar{T}$, they do not constitute a proof or direct measurement of $K_{\mathrm{coll}}$ at production $d \approx 2^{78}, n \approx 2^{176.87}$. The reported `success_probability = 0.427765` is explicitly **conditional on Heuristic H-FP ($K_{\mathrm{coll}} \le 2^{150}$)**.

### 4.2 Unconditional Exact-Rational Bounds for All Remaining Probability Terms

1. **Bounded Exact Rejection Sampling ($R_{\max} = 64$, `16` draws):** Sampling $u_1 \in \mathbb{F}_r^\times$ (`1` draw), $(\alpha, \beta, \gamma, \delta) \in \mathbb{F}_r^4$ (`4` draws), and $(a_0, a_1, a_2, c_0, \dots, c_7) \in \mathbb{F}_{P_{192}}^{11}$ (`11` draws) from uniform bit-strings in $[0, 2^{255})$ or $[0, 2^{192})$ aborts immediately if any sample fails all `64` tries. With $\rho_u < 0.095$, $\rho_r < 0.095$, and $\rho_{192} < 3.42 \times 10^{-18}$, union bound gives $P_{\mathrm{samp}} \le \rho_u^{64} + 4 \rho_r^{64} + 11 \rho_{192}^{64} < 1.18 \times 10^{-65}$ (`<= 1,024` worst-case compares).
2. **Pairwise-Independent Witness Collision Bound (Zero Poisson Heuristic):** For $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ and any challenge $z = g^a \neq 1$, $\lambda = d M^2 / r = 0.620000$. Pairwise independence of $(a_i, b_j)$ across $(i, j)$ gives exact second moment $\mathbb{E}[W(W-1)] \le \lambda^2 - \lambda/r$, so Bonferroni and Paley-Zygmund yield unconditionally
   $$\Pr[W \ge 1] \ge \Phi(\lambda) := \max\!\left(\lambda - \frac{\lambda^2}{2} + \frac{\lambda}{2r},\; \frac{\lambda}{1 + \lambda - 1/r}\right) = \mathbf{0.427800}, \qquad \Pr[\mathcal{Z}] \le \frac{2M + 2}{r} < 1.26 \times 10^{-50}.$$
3. **2-Stage 8-Wise $P_{192}$ Hash & Self-Contained 8th-Moment 48D Radix-Bucket Overflow Proof:**
   - **Hash collisions:** For any $y_1 \neq y_2 \in \mathbb{F}_p$, their 128-bit chunks differ in at least one coordinate in $[0, 2^{128}) \subset \mathbb{F}_{P_{192}}$, so $\Pr_a[h(y_1) = h(y_2)] = 1/P_{192}$; conditioned on $h(y_1) \neq h(y_2)$, 8-wise independence gives $\Pr_c[K(y_1) = K(y_2)] = 1/P_{192}$. Thus $E_{\mathrm{trunc}} = 2 M^2 / P_{192} \approx 3.464 \times 10^{-5}$.
   - **Duplicate-$h$ Markov guard:** Conditioned on H-FP, within-list unordered pairs sharing an $h$-value satisfy $\mathbb{E}[N_{\mathrm{dup},h}] \le M(M - 1)(d/r + 2 K_{\max}/n^2 + 1/P_{192}) < 0.6201$, so Markov's inequality with $T_{\mathrm{dup}} = 10^7$ gives $\Pr[N_{\mathrm{dup},h} \ge T_{\mathrm{dup}}] < 6.201 \times 10^{-8}$; whenever $N_{\mathrm{dup},h} < T_{\mathrm{dup}}$, at most $2 T_{\mathrm{dup}} = 2 \times 10^7$ records across both lists share a non-unique $h$-value.
   - **8th-moment bucket & send-cap overflow bound:** Fix any list and processor $u \in \{0, \dots, 2^{48}-1\}$. At node-occupancy checkpoint $s \in \{1, \dots, 48\}$ (after routing stage $s - 1$), the $2^s$ source nodes feeding $u$ hold at most $N_s \le 2^s m_{\mathrm{pad}}$ records comprising $D_s \le N_s$ distinct $h$-values plus at most $2 T_{\mathrm{dup}}$ non-unique records. For the $D_s$ distinct $h$-values, $Z_t = \mathbf{1}[K(h_t) \bmod 2^s = u \bmod 2^s]$ are exact 8-wise independent Bernoulli($p_s$) variables with $p_s \le 2^{-s} + 1/P_{192}$ and $\mu_{\mathrm{node}} \le m_{\mathrm{pad}} + 2^{48} m_{\mathrm{pad}}/P_{192}$ (and similarly $\mu_{\mathrm{send}} \le m_{\mathrm{pad}}/2 + 2^{48} m_{\mathrm{pad}}/P_{192}$ at stage $s \in \{0, \dots, 47\}$). Expanding $\mathbb{E}[(X - \mu)^8]$, 8-wise independence kills every term with multiplicity $1$, leaving the exact 2-associated Stirling numbers $S_2(8, r) = [1, 119, 490, 105]$ ($r = 1 \dots 4$):
     $$\Pr\bigl[|X - \mu| \ge \Delta\bigr] \le \frac{\sum_{r=1}^4 S_2(8, r)\, \mu^r}{\Delta^8}.$$
     With $C_{\mathrm{node}} = \lceil 1.01 m_{\mathrm{pad}} \rceil$ and $C_{\mathrm{send}} = \lceil 0.51 m_{\mathrm{pad}} \rceil$, union-bounding over both lists, all $2^{48}$ nodes, all `49` node checkpoints ($s = 0 \dots 48$), and all `48` send stages ($s = 0 \dots 47$) gives exact rational $P_{\mathrm{ovf}} < 1.655 \times 10^{-14}$ and $P_{\mathrm{route}} < 6.201 \times 10^{-8}$.
4. **Combined Mode A Success Probability Conditional on H-FP (`ledger_recp.py`):**
   $$\Pr[\mathrm{success} \mid \text{H-FP}] \ge \Phi(0.62) - \frac{2M + 2}{r} - E_{\mathrm{FP,H}} - P_{\mathrm{samp}} - P_{\mathrm{route}} \ge \mathbf{0.42776528} > \mathbf{0.427765} > 0.39.$$

---

## 5. Exact 7×122-Bit Proth-`2^85` Radix-4 Lazy NTT, Direct Explicit CRT7, and 48D BPC Routing

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{78}$ (including residue-domain overlap-add $P_m[0..B-1] + P_{m-1}[7B..8B-1]$ and rational tree merges) have integer coefficients strictly bounded by $2 B (p - 1)^2 < 2^{840.401344}$. We use **7 distinct certified 122-bit Proth primes** $q_j = c_j \cdot 2^{85} + 1 < 2^{122}$ with deterministic Proth witnesses $g_j$ (`c_j < 2^{37} < 2^{85}`):
- $c_j \in \{137438953469,\, 137438953383,\, 137438953371,\, 137438953265,\, 137438953251,\, 137438953131,\, 137438953089\}$,
- $g_j \in \{3,\, 5,\, 5,\, 3,\, 5,\, 5,\, 13\}$.

The CRT modulus $Q = \prod_{j=1}^{7} q_j$ has capacity **`854.000000` bits**, providing **`> 13.598656` bits of headroom** over $2 B (p - 1)^2$ at $B = 2^{78}$ ($X / Q < 2^{-13.598} < 1/12{,}400$), and supports **direct 1D power-of-two NTTs up to length $2^{85}$** (covering ring length $8B = 2^{81}$ and wrap length $2B = 2^{79}$ with zero 2D padding and zero 2D carry).

### 5.1 Line-by-Line Scalar ARMv8.0-A Derivations of Core Multi-Limb Arithmetic Kernels

1. **Lazy `[0, 8q) × [0, q) → [0, 1.125q)` 2-Limb Proth-`2^85` Montgomery Mul (`28` Literal Scalar Insns):**
   Write $q_j = q_1 2^{64} + 1 < 2^{122}$ ($q_0 = 1$, so $-q_j^{-1} \bmod 2^{64} = -1$) and Montgomery radix $R = 2^{128}$. For any 2-limb $a = (a_1, a_0) \in [0, 8q_j)$ and $b = (b_1, b_0) \in [0, q_j)$ (or $a, b \in [0, 2q_j)$):
   - **`2 × 2`-limb schoolbook product $t = a b$ (`14` insns):** `mul`/`umulh` for $a_0 b_0$ (`2`), $a_0 b_1$ (`2`), $a_1 b_0$ (`2`), $a_1 b_1$ (`2`), plus `adds`/`adcs`/`adc` cross-limb accumulation into 4-limb $(t_3, t_2, t_1, t_0)$ (`6`).
   - **Step-1 Proth reduction clearing $t_0$ (`7` insns):** Because $-q_j^{-1} \bmod 2^{64} = -1$, set $m_0 = -t_0 \bmod 2^{64}$ (`neg`, `1`), multiply $m_0 q_1$ (`mul`/`umulh`, `2`), and add $m_0 (q_1 2^{64} + 1)$ into $(t_3, t_2, t_1, t_0)$ (`adds`/`adcs`/`adcs`/`adc`, `4` — zeroing $t_0$ and advancing to $(t_3', t_2', t_1')$).
   - **Step-2 Proth reduction clearing $t_1'$ (`7` insns):** Identically $m_1 = -t_1' \bmod 2^{64}$ (`neg`, `1`), `mul`/`umulh` for $m_1 q_1$ (`2`), and `adds`/`adcs`/`adcs`/`adc` (`4`) yielding the exact 2-limb output $(t_3'', t_2'') = (a b + m q_j)/2^{128}$ with **zero final conditional subtraction**.
   - **Exact Overflow & Range Proof:** $a b + (2^{128} - 1) q_j < 8 q_j^2 + 2^{128} q_j < 2^{251} < 2^{256}$ (`max_mont_inter_bits = 251`, top carry `0` identically), and $t = (a b + m q_j)/2^{128} < q_j (1 + 8 q_j / 2^{128}) < 1.125 q_j < 2 q_j$ (verified across `343` exact + `196` lazy `[0, 8q) x [0, q)` boundary pairs in `crt7_proth122.py`).
   - **Total:** `14 + 7 + 7 = 28` literal scalar ARMv8.0-A instructions.

2. **Radix-4 DIF Butterfly on `(x0, x1, x2, x3) in [0, 2q)^4` (`38.0` Literal → `46` Ir per Radix-2-Equivalent Butterfly):**
   One Radix-4 butterfly executes the exact work of **4 Radix-2 butterflies** across 2 consecutive NTT stages using precomputed Montgomery twiddles $(j, w_1, w_2, w_3) \in [0, q)^4$:
   - `t0 = x0 + x2` $\in [0, 4q)$: `adds`/`adc` (`2` insns).
   - `t1 = x1 + x3` $\in [0, 4q)$: `adds`/`adc` (`2` insns).
   - `t2 = x0 + 2q - x2` $\in [0, 4q)$: `adds`/`adc` + `subs`/`sbc` (`4` insns).
   - `t3 = mont122_lazy(x1 + 2q - x3, j)` $\in [0, 1.125q)$: `4` insns add/sub + `28` insns `mont122_lazy` (`32` insns).
   - `y0 = reduce_2q(t0 + t1)` $\in [0, 2q)$: `2` insns add (`[0, 8q)`) + `2` branchless conditional subtracts of `4q` and `2q` (`subs`/`sbcs`/`csel`/`csel` × 2 = `8` insns; note `y0` sum is `< 8q`, so subtracting `4q` if $\ge 4q$ then `2q` if $\ge 2q$ lands strictly in `[0, 2q)`; total `10` insns — even simpler, `6` insns if `y0` is reduced from `[0, 8q)` via `4q` and `2q`, conservatively `10` insns).
   - `y1 = mont122_lazy(t0 + 4q - t1, w2)` $\in [0, 1.125q)$: `4` insns add/sub (`[0, 8q)`) + `28` insns `mont122_lazy` (`32` insns).
   - `y2 = mont122_lazy(t2 + t3, w1)` $\in [0, 1.125q)$: `2` insns add (`< 5.125q < 8q`) + `28` insns `mont122_lazy` (`30` insns).
   - `y3 = mont122_lazy(t2 + 2q - t3, w3)` $\in [0, 1.125q)$: `4` insns add/sub (`< 6q < 8q`) + `28` insns `mont122_lazy` (`32` insns).
   - Memory & loop control: `4 ldp` (load 4 × 2-limb elements) + `4 stp` (store 4 × 2-limb outputs) + `2` pointer/loop ctrl = `10` insns (`w1, w2, w3` loaded in outer loop or charged in `ntt_elem_oh_122`).
   - **Total:** `2 + 2 + 4 + 32 + 10 + 32 + 30 + 32 + 10 = 154` literal scalar instructions for **4 Radix-2 butterflies** = **`38.5` literal insns/r2-bfly**, conservatively charged at **`ir_bfly_r4_equiv_122 = 46` Ir** (`+19.5%` margin; leftover odd Radix-2 stages use `2` add + `4` sub + `28` `mont122_lazy` + `4` `reduce_2q` + `2 ldp` + `2 stp` + `2` ctrl = `44` literal insns, conservatively charged at **`ir_bfly_r2_122 = 60` Ir** (`+36%` margin); verified executably in `crt7_proth122.py`).

3. **Forward $\mathbb{F}_p \to 7\times$ Proth-122 Montgomery Conversion (`fwd_modq7`: `509` Literal → `700` Ir, `+37.5%` Margin):**
   Given a 6-limb element $x = \sum_{k=0}^{5} x_k 2^{64k} \in [0, p)$ (`381` bits), split $x$ directly along 64-bit limb boundaries into **three 128-bit chunks** $C_0 = (x_1, x_0)$, $C_1 = (x_3, x_2)$, $C_2 = (x_5, x_4) < 2^{128}$ (`3 ldp` loads, `0` bit-shifts!). For each prime $q_j < 2^{122}$, precompute the three 2-limb constants $W_{0,j} = R^2 \bmod q_j$, $W_{1,j} = R^3 \bmod q_j$, $W_{2,j} = R^4 \bmod q_j \in [0, q_j)$ where $R = 2^{128}$:
   - Compute three `2 × 2`-limb schoolbook products $C_0 W_{0,j}$, $C_1 W_{1,j}$, $C_2 W_{2,j}$ (`3 × 14 = 42` insns) and accumulate into a 4-limb integer $S = C_0 W_{0,j} + C_1 W_{1,j} + C_2 W_{2,j}$ (`8` insns: two 4-limb `adds`/`adcs`/`adcs`/`adc`).
   - Run **one** 2-step Proth-$2^{85}$ Montgomery reduction on $S$ (`7 + 7 = 14` insns) producing $t = (S + m q_j)/2^{128} \equiv (C_0 R^2 + C_1 R^3 + C_2 R^4) R^{-1} \equiv x R \pmod{q_j}$.
   - **Exact Overflow & Range Proof:** $S \le 3 (2^{128} - 1)(q_j - 1) < 3 \cdot 2^{128} q_j$, so $S + m q_j < 4 \cdot 2^{128} q_j < 2^{252} < 2^{256}$ (zero 256-bit overflow, `4` bits of headroom!), and $0 \le t < 4 q_j$. One branchless conditional subtraction of $2q_j$ (`4` insns: `subs`/`sbcs`/`csel`/`csel`) lands $t$ strictly in $[0, 2q_j)$ in Montgomery form (fusing Montgomery entry directly into `fwd_modq7`).
   - Adding `3 ldp` (constants) + `1 stp` (store 2-limb residue) = `72` insns/prime × `7` primes + `3 ldp` (load $x$) + `2` loop ctrl = **`509` literal scalar ARMv8.0-A instructions**, conservatively charged at **`ir_fwd_modq7 = 700` Ir** (`+37.5%` margin).

4. **Direct Explicit CRT7 Reconstruction with Exact 2-Step CIOS Montgomery Reduction (`crt7_modp`: `497` Literal → `900` Ir, `+81.1%` Margin, Zero Garner Loop):**
   Given 7 residues $r_0, \dots, r_6$ representing $X \in [0, 2B(p-1)^2)$ ($X/Q < 1/12{,}400$), fuse $(Q/q_j)^{-1} \bmod q_j$ into the inverse NTT's $N^{-1}$ scaling factor to obtain $u_j = r_j (Q/q_j)^{-1} \bmod q_j \in [0, q_j)$ directly. Since $\sum_{j=0}^{6} u_j (Q/q_j) = k Q + X$ with exact integer quotient $k \in \{0, \dots, 6\}$, precompute the 6-limb constants **pre-scaled by $2^{128} \bmod p$**: $C_j := ((Q/q_j)\cdot 2^{128}) \bmod p \in [0, p)$ and $M_k := ((-k Q)\cdot 2^{128}) \bmod p \in [0, p)$, together with $p' := -p^{-1} \bmod 2^{64} = \texttt{0x89f3fffcfffcfffd}$:
   - **Exact 64-bit fixed-point quotient $k$ (`49` insns):** Each term $t_j = \lfloor ((u_j \gg 58) \cdot \lfloor 2^{182}/q_j \rfloor) / 2^{60} \rfloor$ lies within $[2^{64}(u_j/q_j) - 2^7,\, 2^{64}(u_j/q_j)]$, so $\texttt{fp\_sum} = 2^{32} + \sum_{j=0}^6 t_j$ satisfies $k \cdot 2^{64} < \texttt{fp\_sum} < (k + 1) \cdot 2^{64}$, recovering the **exact integer $k = \texttt{fp\_sum} \gg 64$** with zero error (`7 × 7 = 49` insns: `extr`, `mul`/`umulh`, `extr`, `adds`/`adc`).
   - **8-limb accumulation (`342` insns):** Compute $A := M_k + \sum_{j=0}^{6} u_j C_j \equiv X \cdot 2^{128} \pmod p$ via `7` `2 × 6`-limb MACs (`7 × 48 = 336` insns + `6` init adds = `342` insns). Exact range bound:
     $$0 \le A \le (p - 1) + 7 (2^{122} - 1)(p - 1) < 2^{125} p < 2^{128} p < 2^{509} < 2^{512},$$
     so $A$ fits strictly in `8` 64-bit limbs $(A_7, \dots, A_0)$ with zero 8-limb overflow.
   - **Exact 2-step CIOS Montgomery reduction mod $p$ (`54` insns) + single branchless `-p` (`12` insns) = `66` insns:**
     - *Step 1 (clear $A_0$, `27` insns):* Compute $m_0 = (A_0 \cdot p') \bmod 2^{64}$ (`1 mul`) and add $m_0 \cdot p$ (`6 mul + 6 umulh + 14 adds/adcs/adc = 26` insns) into $(A_7, \dots, A_0)$, zeroing $A_0$ and shifting right by 64 bits to 7-limb $A^{(1)} := (A + m_0 p)/2^{64}$. Exact range bound: $A^{(1)} < (2^{128} p + (2^{64} - 1)p)/2^{64} < (2^{64} + 1) p$ (strictly 7 limbs, top carry `0`).
     - *Step 2 (clear $A^{(1)}_0$, `27` insns):* Compute $m_1 = (A^{(1)}_0 \cdot p') \bmod 2^{64}$ (`1 mul`) and add $m_1 \cdot p$ (`26` insns) into $(A^{(1)}_6, \dots, A^{(1)}_0)$, zeroing $A^{(1)}_0$ and shifting right by 64 bits to 6-limb $A^{(2)} := (A^{(1)} + m_1 p)/2^{64} \equiv A \cdot 2^{-128} \equiv X \pmod p$. Exact range bound:
       $$0 \le A^{(2)} < \frac{(2^{64} + 1) p + (2^{64} - 1) p}{2^{64}} = \mathbf{2 p} < 2^{382} < 2^{384},$$
       which fits strictly in `6` 64-bit limbs with zero carry out!
     - *Single branchless conditional subtraction (`12` insns):* Since $0 \le A^{(2)} < 2p$, one 6-limb `subs`/`sbcs` by $p$ (`6`) + `6 csel` (`6`) yields the exact canonical residue $X \bmod p \in [0, p)$.
   - **Memory loads/stores & control (`40` insns):** `7 ldp` ($u_0 \dots u_6$) + `28` constant loads + `3 stp` + `2` ctrl = `40` insns.
   - **Total:** `49 + 342 + 66 + 40 = 497` literal scalar ARMv8.0-A instructions, conservatively charged at **`ir_crt7_modp = 900` Ir** (`+81.1%` margin). Both `fwd_modq7_mont_limbs` (ZERO `% q_j`) and `explicit_crt7_mod_p` (exact 64-bit-limb 2-step CIOS Montgomery reduction, ZERO `% BLS_P`, asserting `0 <= A^{(2)} < 2p` at every step) are executably verified bit-for-bit across boundary and `X_max - 1` inputs in `crt7_proth122.py`.

5. **2-Stage 8-Wise $P_{192}$ Proth-$2^{128}$ Hash (`hash_p192`: `630` Literal → `800` Ir, `+27.0%` Margin):**
   Because $P_{192} = (2^{64} - 63)\cdot 2^{128} + 1$ has limbs $(q_2, q_1, q_0) = (2^{64} - 63,\, 0,\, 1)$, $-P_{192}^{-1} \bmod 2^{64} = -1$ and $q_1 = 0$: one 3-limb Montgomery multiplication mod $P_{192}$ takes `9` `mul` + `9` `umulh` + `18` add-carry (`36` insns for `3 × 3` product) + `3` Proth reduction steps of `1` `neg` + `2` `mul/umulh` + `4` `adds/adcs` (`21` insns, since $q_1 = 0$ skips half the reduction muls!) + `6` branchless cond-sub = **`63` literal scalar instructions** (verified bit-exact in `crt7_proth122.py`). Evaluating $h(y) = a_0 y_0 + a_1 y_1 + a_2 y_2 \bmod P_{192}$ (`3` muls) + degree-7 Horner $K(y) = \sum_{m=0}^7 c_m h(y)^m \bmod P_{192}$ (`7` muls) totals **`10 × 63 = 630` literal insns**, conservatively charged at **`ir_hash_p192 = 800` Ir**.

### 5.2 Direct 1D 2-Swap 3-Pass BPC Half-Hop Distributed Hypercube NTT (48D, 100% Unpruned Full $\log_2 N$ Stages)

For any cyclically striped 1D array of length $N = 2^m \le 2^{85}$ across $P = 2^{48}$ processors ($i = (j \ll 48) \mid u$, $k_{\mathrm{loc}} = m - 48$, `half_d = 24` EVEN):
- **Small (`m <= 33`):** 100% node-local (`0` hops), $\lfloor m/2 \rfloor$ Radix-4 + $(m \bmod 2)$ Radix-2 stages.
- **Intermediate (`34 <= m <= 71`):** Direct subcube DIF/DIT (conservatively all Radix-2 stages, `(min(48, m)+1)` full element-hops).
- **Large (`72 <= m <= 85`, covering $2B = 2^{79}$, $8B = 2^{81}$, and top tree levels):** **3 100%-local Radix-4/2 passes** (Pass 1: $k_{\mathrm{loc}}$ stages, Pass 2: `24 = 12` R4 + **`0` R2** stages, Pass 3: `24 = 12` R4 + **`0` R2** stages; exact `k_loc & 1` leftover R2 stages, **100% unpruned**) separated by **2 deterministic 24-stage half-array BPC bit-swaps** (`24.0` element-hops = `48` 64-bit word-hops per NTT + `48 * 4 = 192` Ir/elem local BPC overhead, zero bit-reversal, zero skew, zero polling, $\le 1.01 N_{\mathrm{loc}}$ precombined stage twiddles per node). Rational tree merges fuse the $X$-shift pointwise via $\omega_N^{k(u',j')}$ in the BPC NTT domain (`ir_pw_ratmerge_122 = 235` Ir: `6` lazy `mont122` = `168` + `17` loads/adds/stores = `185 <= 235` Ir, zero extra shift hops).

---

## 6. Literal $P = 2^{48}$-Processor ARMv8.0-A 48-Bit-VA Hypercube Cost Model & Complete Ledger

Under `classical-group-work-v2.json` and `COST_MODEL.md`, analytical scalar AArch64 instruction bounds are summed across all processors (including all transfers, sorting, cold-start table/twiddle construction, and coordination) and normalized by $C = 20{,}000$ scalar instructions per dense $\mathbb{F}_{p^{12}}$ multiplication (calibrated from pinned `blst_fp12_mul = 22,996` Ir).

### 6.1 Native ARMv8.0-A 48-Bit-VA Machine & Shared-RAM Neighbor Interconnect (Zero Augmented Instructions)

- **Processors & Local Addressing:** $P = 2^{48}$ identical standard scalar ARMv8.0-A 64-bit processors indexed $u \in \{0, 1\}^{48}$. Every processor's entire concurrent memory footprint across all 6 phases is strictly $\le 190{,}796{,}617{,}443{,}288\text{ B} < 2^{47.439029}\text{ B} \approx 173.528\text{ TiB} < 256\text{ TiB} = 2^{48}\text{ B}$ (`67.78%` of standard ARMv8.0-A 48-bit user virtual address space). **Zero `bank-select`, zero non-native instructions, zero pointer aliasing.**
- **48D Hypercube Shared-RAM Neighbor Windows & Bulk `ldp/stp` Synchronous Lockstep Execution (`4` Ir per 64-bit word hop, `1.60x` margin):** Each hypercube edge $\{u, u \oplus 2^k\}$ ($k = 0, \dots, 47$) is a `64 KiB` shared-memory double-buffered window (`3.0 MiB`/node). In each synchronous batch of $B_{\mathrm{msg}} = 2{,}040$ 64-bit words (`255` unrolled 8-word chunks using native scalar `ldp`/`stp`), TX (`1.25` insns/w) + RX (`1.25` insns/w) + `stlr`/`ldar`/`dmb ish` sync/ack (`0.004` insns/w) executes **`2.504` literal scalar ARMv8.0-A instructions per word per node**, conservatively charged at **`4` Ir per 64-bit word hop** (`1.60x` margin): `8` Ir per 122-bit element hop, `20` Ir per 40B record hop, `32` Ir per 64B $\mathbb{F}_p$ hop, and `304` Ir per 608B record hop.
- **Global Synchronization Barriers (`20,000` barriers at unamortized `25` Ir/word) & Per-Node Cold-Start Tables:** Isolated 1-word global barriers and the 48-stage `1,024`-word (`8 KiB`) setup broadcast remain charged at the unamortized single-word rate **`ir_hop_barrier = 25` Ir/word**. Every processor also builds its own 7-prime local twiddle table (`7 * 2^33 * 50` Ir/node) AND all **5 Fixed-Base Win8 $\mathbb{G}_T$ tables** (`g`, `z g^\alpha`, `g^\beta`, `g^\gamma`, `g^\delta`: `5 * 4.5 MiB = 22.5 MiB` resident inside `32 MiB` fixed local RAM; `5 * 32 * 255 * 23,000 = 938.4M` Ir/node, conservatively charged at **`1,000,000,000` Ir/node** across all $2^{48}$ nodes in `coord_barriers_twid`).

### 6.2 Analytical Scalar AArch64 Kernel Bounds (Line-by-Line Derived, Native 48-Bit VA)

| Operation | Charged `Ir` | First-Principles Scalar ARMv8.0-A Derivation (Section 5.1 & 6.1) |
| --- | ---: | --- |
| `hop_word` / `hop_barrier` | `4` / `25` | Bulk `ldp`/`stp` lockstep TX+RX (`2.504 <= 4` Ir/w, `1.60x`); unamortized 1-word barrier/sync (`25` Ir/w) |
| `hop_122b` / `hop_40b` / `hop_608b` | `8` / `20` / `304` | Bulk `ldp`/`stp` lockstep transfers: $2 \times 4$, $5 \times 4$, and $76 \times 4$ Ir per node per hop |
| `bfly_r4_equiv_122` / `bfly_r2_122` | `46` / `60` | Radix-4 lazy `[0,2q)` Proth-122 (`154/4 = 38.5 <= 46` Ir/r2-bfly); leftover odd R2 stage (`44 <= 60` Ir) |
| `ntt_elem_oh_122` | `80` | Per-elem: $\le 1.01 N_{\mathrm{loc}}$ precombined stage twiddles (`34`) + scale/ctrl (`46`); Mont-in fused into `fwd_modq7` |
| `pw_mul_122` / `pw_ratmerge_122` | `40` / `235` | Lazy `mont122` (`28`) + loads/stores (`35 <= 40`); fused `X`-shift ratmerge: `6x` lazy `mont122` + loads/adds (`185 <= 235`) |
| `fwd_modq7` / `crt7_modp` | `700` / `900` | `3×128b` fused single Proth-122 red (`509 <= 700`, `+37.5%`); Explicit CRT7 + 2-step CIOS Mont mod $p$ (`497 <= 900`, `+81.1%`) |
| `res_overlap_add` / `fp_addsub` | `12` / `60` | 100%-local 2-limb residue-domain overlap-add mod $q_j$ (`8 <= 12`); 6-limb $\mathbb{F}_p$ add/sub (`<= 60`) |
| `hash_p192` / `pack_rec40` | `800` / `80` | 3-limb Proth-$2^{128}$ $P_{192}$ mul (`63` insns) × `10` (3 compress + 7 Horner = `630 <= 800`); pack 40B + filter (`80`) |
| `fp_mul` / `scalar_mul_r` / `scalar_inv_r` | `750` / `350` / `180,000` | 6-limb $\mathbb{F}_p$ mul ($\approx 2\times$ pinned `blst_fp_mul = 383`); 4-limb mod $r$; Fermat $b^{r-2} \bmod r$ |
| `gt_mul` / `frob` | `23,000` / `15,000` | Pinned `blst_fp12_mul = 22,996` Ir rounded up; Frobenius = 10 $\mathbb{F}_p$ muls + sign flips |
| `gt_exp` (Win8) / `gt_exp_var` | `1.6M` / `11.75M` | Fixed-base Win8 (`31 × 23K = 713K <= 1.6M`); variable-base 255-bit binary exp (`<= 510 × 23K = 11.73M <= 11.75M`) |
| `orbit_leaf` (Trace-Newton deg-12) | `550,000` | `16` $\mathbb{F}_{p^{12}}$ muls (`368K`) + `135` $\mathbb{F}_p$ muls (`54K–101K`), `0` Frobenius = `422K–469K <= 550,000` Ir |
| `part_40b` / `compact_40b` | `60` / `40` | Native 48b VA branchless stay/send partition (`24 <= 60` Ir) and compaction (`16 <= 40` Ir) of 40B records |
| `radix40_local` / `radix608_local` | `120` / `800` | Native 48b VA 16-bit LSD radix pass on 40B / 608B records |
| `bitonic_merge608` / `merge_scan40` | `800` / `100` | Phase-1 608B merge-split (`389 <= 800`); strictly linear local two-pointer min-pair merge scan (`100`) |
| `bsearch_608b` / `tbl_rec_build` | `600` / `500` | Worst-case 72-word comparison probe (word 71..0) / 608B record write + $\omega_d$ step |

**Itemized Cold-Start Setup, Online Parameter Construction & Final Verification (`350,000,000` Ir):**
- Online construction from $(p, r)$ (justifying `0` bytes uncharged advice): factoring $r - 1$ (`< 3 × 10^7` Ir), finding primitive root $7 \bmod r$ and $\omega_d$ (`< 2 × 10^6` Ir), scanning the `192` odd candidates $c = 137438953471 \dots 137438953089$ for all 7 Proth-$2^{85}$ primes with witnesses `2..13` (`< 1.8 × 10^7` Ir), scanning the `32` odd candidates from $2^{64} - 1$ down to $2^{64} - 63$ for $P_{192}$ with witness $3$ (`< 2 × 10^6` Ir), and computing Explicit CRT7/Montgomery constants (`< 10^6` Ir) — subtotal `< 5.3 × 10^7` Ir, conservatively charged at **`100,000,000` Ir**.
- Input decoding and subgroup validation: **`25,000,000` Ir**.
- Setup pairing $g = e(P_0, Q)$: **`60,000,000` Ir**.
- Bounded exact rejection sampling (`16 × 64 = 1,024` worst-case compares): **`5,000,000` Ir**.
- Four initial $\mathbb{G}_T$ base exponentiations ($g^\alpha, g^\beta, g^\gamma, g^\delta$) + $z \cdot g^\alpha$: **`47,023,000` Ir**.
- Final output $P = [a]P_0 \in \mathbb{G}_1$ + final pairing verification $e(P, Q) = z$ + canonical JSON encoding: **`66,000,000` Ir**.
- **Subtotal:** `303,023,000` Ir, conservatively rounded up to **`350,000,000` Ir** (`17,500` dense $\mathbb{F}_{p^{12}}$ units).

### 6.3 Total Computation Breakdown at Headline $(d, M, L=1)$ (Summed Across All $P = 2^{48}$ Processors)

| Component | $\log_2(\text{Ir})$ | Share of Total |
| --- | ---: | ---: |
| `series_exp` (Multi-Chunk Overlap-Add `os=8, c=6`, 1D Radix-4 Proth-122 + Direct Explicit CRT7) | `103.4727` | `50.671%` |
| `radix_bucket_sort_merge` (2-stage 8-wise $P_{192}$ hash + 48-stage lockstep routing + 9-pass local radix + linear merge) | `101.9466` | `17.594%` |
| `hcube_ntt_route` (2-swap 3-pass BPC half-hop 1D NTT at 4 Ir/w, reflection, Newton gather/scatter) | `101.4659` | `12.608%` |
| `subprod_tree` (2 independent constant-1 split trees, 1D Radix-4 CRT7 + fused `X`-shift) | `101.4117` | `12.143%` |
| `newton_inv` (2 independent inversions mod $X^{7B}$ + extension to $I_0 \dots I_5$) | `100.3969` | `6.010%` |
| `leaves_orbit` ($2 d/12$ Trace-Newton deg-12 leaves + Fixed-Base Win8 `gt_exp`, 100% node-local) | `97.2417` | `0.675%` |
| `verify_tbl` (canonical `{g^h}` table with Win8 + 288-pass local radix + 1,176-stage Bitonic merge-split) | `96.0544` | `0.296%` |
| `coord_barriers_twid` (20,000 × 48D barriers at 25 Ir/w + 1,024-w broadcast + 7-prime twiddles + 5 Win8 tables/node) | `89.4517` | `0.003%` |
| `setup_final` (itemized cold-start construction, validation, pairings, output on Node 0) | `28.3828` | `< 0.001%` |
| `verify_cands` (`verify_cap = 1`, variable-base `11.75M` Ir `W^(b_j^-1)` + $\le 49$-probe E-cube + 27 local probes) | `23.8605` | `< 0.001%` |
| **Total scalar AArch64 instructions (summed across all $2^{48}$ processors)** | **`104.453490`** | **`100.000%`** |
| **Normalized score $\log_2(\text{Ir} / 20{,}000)$** | **`90.165777`** | **Claimed bound: `90.400000` (`+0.234223` bits / `+17.6%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 27773684855523212495200355159752$ satisfies $T^5 \le 20000^5 \cdot 2^{452}$ ($T / 20{,}000 < 2^{90.40}$).

---

## 7. Exact-Integer Per-Node (`< 2^48` B) & Total 6-Phase Peak Memory Schedule and Limitations

Using exact Python integer arithmetic (`ledger_recp.py`) across all $P = 2^{48}$ processors, with resident per-node fixed allocations of `896 GiB` ($7 \times 2^{33} \times 16$ B local twiddle tables covering `ring_loc = 8 * 2^{30} = 2^{33}`) + `3.0 MiB` (48 × `64 KiB` edge windows) + `32 MiB` (5 Win8 tables = `22.5 MiB` + code, radix histogram, stack):

| Phase | Concurrent Live Per-Node Buffers ($B_{\mathrm{loc}} = 2^{30}$, $S_{1,\mathrm{loc}} = 7 \cdot 2^{30}$, $m_{\mathrm{pad}} \approx 2^{40.09}$, 40B recs) | Per-Node $\log_2(\text{B})$ | Total $\log_2(\text{B})$ |
| --- | --- | ---: | ---: |
| Phase 1 (`tbl_sort`) | 3 local 608B `{g^h}` buffers (`cur`, `peer_rx`, `out`) + fixed local | `40.0313` | `88.0313` |
| Phase 2 (`tree_dfs`) | `{g^h}` + 40B List A + DFS stack ($6 B_{\mathrm{loc}} \cdot 64$ B) + 1D CRT7 scratch ($320 B_{\mathrm{loc}}$ B) + fixed | `45.4670` | `93.4670` |
| Phase 3 (`newton`) | `{g^h}` + 40B List A + $I_0 \dots I_5$ & Newton polys ($8 S_{1,\mathrm{loc}} \cdot 64$ B) + scratch ($160 \cdot 8 B_{\mathrm{loc}}$ B) + fixed | `45.5938` | `93.5938` |
| Phase 4 (`streaming`) | `{g^h}` + 40B Lists A & B + polys + 7× 7-prime `8B` caches ($\widehat{I}_0..\widehat{I}_5, \widehat{R}_t$) + $\widehat{D}$ + overlap tail + scratch + fixed | `46.5477` | `94.5477` |
| **Phase 5 (`list_sort`)** | **`{g^h}` + $3 C_{\mathrm{node}}$ (`done_A` + `cur` + `next`) + $2 C_{\mathrm{send}}$ (`send` + `rx`) × 40B + fixed — PEAK** | **`47.4391`** | **`95.4391`** |
| Phase 6 (`verify`) | `{g^h}` + $2 C_{\mathrm{node}}$ × 40B (co-located sorted Lists A & B for local merge) + fixed | `46.4432` | `94.4432` |

- **Exact integer per-processor peak RAM (Phase 5):** `190796617443288` bytes ($\le 2^{47.439029}\text{ B} \approx 173.528\text{ TiB}$), strictly **`< 281474976710656` bytes (`256 TiB` = $2^{48}$ B)** (`67.78%` of standard ARMv8.0-A 48-bit user VA!).
- **Exact integer total peak RAM across all $P = 2^{48}$ processors:** `53704473451321432126865276928` bytes ($\le 2^{95.439029}$ bytes).

**Limitations:**
1. **Single Disclosed Exploratory Heuristic (H-FP):** As detailed in Section 4.1, setting $L = 1$ conditions the `0.427765` success-probability bound on Heuristic H-FP ($K_{\mathrm{coll}} \le 2^{150}$ colliding unordered coset pairs of $\bar{T}: \mathbb{F}_r^\times/H \to \mathbb{F}_p$, vs random-map expectation $\binom{n}{2}/p \approx 2^{-27.96}$). The 8-row toy census and 6 toy recoveries are small-curve sanity checks and do not empirically measure production $K_{\mathrm{coll}}$ on BLS12-381.
2. **Physically unrealizable aggregate machine:** A cluster of $P = 2^{48}$ processors with total peak storage $\le 2^{95.439029}$ bytes cannot be constructed physically; all local instructions, transfers, BPC stages, radix-bucket stages, cold-start tables, and barriers are charged strictly in scalar ARMv8.0-A instructions summed across all processors per `classical-group-work-v2.json`.
3. **Scope of executable experiments:** The Python suites in `evidence_recp.py` verify algebraic identities, `py_ecc` v8.0.0 FAPI-2 compatibility, 7×122-bit Proth-`2^85` lazy Radix-4 1D NTT, Direct Explicit CRT7, Multi-Chunk Overlap-Add 1D streaming, 3-limb $P_{192}$ Montgomery, 4D hypercube BPC/radix-bucket/Bitonic/E-cube kernels, Fixed-Base Win8 bit-255, Trace-Newton deg-12 leaves, the 8-row exhaustive all-cosets census, and 6-trial `L = 1` E2E recovery at toy scale; production instruction and probability bounds rest on the standalone analytical derivations of Sections 4–6 and the exact-integer ledger.

---

## 8. Executable Verification (`evidence_recp.py`)

The declared experiment `verify_recp` (`evidence_recp.py`, stdlib-only inside the bounded Docker runner) independently checks all eight suites (including the 8-row exhaustive all-cosets Gaussian period census and 6-trial `L = 1, verify_cap = 1` E2E recovery suite) and emits `checks_ok=true` with exact integer certification of $T^5 \le 20000^5 \cdot 2^{452}$, per-node peak RAM (`190796617443288 < 2^48` B), total peak RAM (`<= 2^95.439029` B), and preprocessing (`<= 2^81.781416` units).
