# Exploratory Mode A Single-Period (`L = 1`) Cube-Root-Scale Multiplicative-Orbit Collisions on a 48D ARMv8.0-A Hypercube for `bls12-381-fixed-g2-invert-g1` (`recover-P`)

## 1. Claim Summary (`classical-group-work-v2`)

This submission presents an Exploratory Mode A classical algorithm at a concrete verified operating point for the production `bls12-381-fixed-g2-invert-g1` (`recover-P`, FAPI-2) target. It uses zero STNFS or smoothness heuristics, zero auxiliary powers, zero uncharged advice, and **zero non-native or augmented machine instructions**: the entire attack executes on a literal synchronous parallel machine of $P = 2^{48}$ identical standard scalar ARMv8.0-A 64-bit processors connected as a 48-dimensional binary hypercube, where every processor uses strictly $< 2^{48}$ bytes (`256 TiB`, standard ARMv8.0-A 48-bit user virtual address space) and every memory access, neighbor transfer, and synchronization step uses only literal scalar ARMv8.0-A instructions summed over all $P = 2^{48}$ processors per `classical-group-work-v2.json`.

**Single Disclosed Exploratory Heuristic (H-FP):** Relative to our 100% unconditional $L = 56$ parent (`92.500000`), this submission introduces **one explicitly disclosed heuristic (H-FP)**: for a single randomized Gaussian period $L = 1$ ($F(a) = T(u_1 a)$), distinct multiplicative cosets $a H \neq b H$ collide modulo $p$ with rate $\le 1/p$ (supported by an embedded 8-row exhaustive all-cosets census and `6/6` $L = 1$ toy FAPI-2 recoveries with `0` false positives; limitations disclosed in Sections 4 and 7). Every other probability term — pairwise-independent Bonferroni/Paley-Zygmund witness collision $\Phi(\lambda) = 0.427800$ (**zero Poisson heuristic**), zero-denominator loss, bounded rejection sampling ($R_{\max} = 64$), 2-stage $P_{192}$ hash collisions, and the 8th-moment 48D radix-bucket overflow proof — remains **100% unconditional in exact rational arithmetic**.

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `90.400000` | Strict upper bound over computed `90.165777` (`+0.234223` bits / `+17.6%` global reserve) |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ mul |
| `memory_log2_bytes` | `95.439029` | Upward-rounded supplementary exact-integer 6-phase total peak RAM (`<= 2^47.439029` B/node `< 2^48` B); physically unrealizable |
| `preprocessing_log2` | `81.781416` | Upward-rounded upper bound included inside `time_log2` (canonical `{g^h}` table + coordination/twiddles/Win8 tables + setup) |
| `success_probability` | `0.427765` | Exact rational lower bound under disclosed Mode A heuristic H-FP (`0.42776529... >= 0.39`) |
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

### 3.2 Fast Batch Evaluation via Constant-1 Split, Newton Inversion, and Cyclic Streaming

Sample $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ independently of $(u, w)$ (`indep4`). If any bounded sampler aborts or $\beta\delta = 0$, abort and return $\bot$. Otherwise evaluate two lists of length $M = M_+ + M_-$ over signed indices $i, j \in \{-M_-, \dots, M_+ - 1\}$ (independent conditional on $(u, w)$ and $(Q, z)$):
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
3. **100% Local LSD Radix Sort, Strictly Linear Local Two-Pointer Merge, and E-Cube Binary Search (`verify_cap = 1`, Phase 6):** On each processor $u$, 9 passes of 100% local 16-bit LSD radix sort sort the remaining 144 bits, followed by a strictly linear $O(|A_u| + |B_u|)$ local two-pointer min-pair merge scan and 48-stage global min-reduction tree delivering `(i*, j*)` to Processor `0`. Processor `0` verifies $W = (z g^{\alpha + i^*\beta})^{b_{j^*}^{-1} \bmod r}$, executes a $\le 49$-probe top-down E-cube binary search across the globally sorted `{g^h}` table plus $\le 27$ local probes, recovers $a = (h b_{j^*} - \alpha - i^*\beta) \bmod r$, computes $P = [a]P_0 \in \mathbb{G}_1$, verifies $e(P, Q) = z$, and returns $P$.

---

## 4. Exploratory Mode A Probability Analysis (Single Disclosed Heuristic H-FP)

**Theorem 2 (Unconditional Cyclotomic Norm Bound — Context for H-FP).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right) \approx 0.103736.$$
*(Proof identical to our unconditional $L = 56$ parent: $p \neq r$ is unramified in $\mathbb{Q}(\zeta_r)$, Parseval + AM-GM bounds $|\operatorname{N}(C)|$.)*

**Single Disclosed Heuristic (H-FP — Single-Period Pseudorandom Separation at $L = 1$):**
While Theorem 2 proves $q_{a,b} \le 0.103736$ unconditionally (which requires $L = 56$ to drive $\epsilon(d)^L \ll M^{-2}$), in practice the single Gaussian period $T(u_1 a) = \sum_{h \in H} g^{u_1 h a} \in \mathbb{F}_p$ behaves like a pseudorandom map from the $(r-1)/d$ cosets of $H$ into $\mathbb{F}_p$ ($p \approx 2^{381}$). Under **Heuristic H-FP**, distinct cosets $a H \neq b H$ satisfy $\Pr_{u_1}[T(u_1 a) = T(u_1 b)] \le 1/p$ (yielding $M^2 / p \approx 2^{-204.2}$, negligible compared to the unconditional 2-stage $P_{192}$ hash false-positive term $2 M^2 / P_{192} \approx 3.464 \times 10^{-5}$).
- **Embedded Empirical Support (`evidence_recp.py`):**
  1. **Exhaustive All-Cosets Census (8 rows across `BLS12_u4` and `BLS12_u-5`):** Enumerating every coset of $H$ for $d \in \{12, 24, 48, 60\}$ on `BLS12_u4` ($p = 727, r = 241$) and $d \in \{12, 24, 60, 120\}$ on `BLS12_u-5` ($p = 7207, r = 601$) yields `1` total cross-coset collision (`BLS12_u4, d=12`, matching random expectation `0.2613`) and **`0` collisions across all 7 remaining rows** (total `1` observed vs `0.5645` expected under a uniform map into $\mathbb{F}_p$).
  2. **Live `L = 1, verify_cap = 1` E2E Recovery Trials:** `6/6` independent seeded `L = 1` FAPI-2 trials on `BLS12_u-5` ($d = 24$) recovered the exact target $P$ with `0` false-positive rejections.
- **Explicit Limitation:** H-FP at production BLS12-381 scale ($p \approx 2^{381}, d \approx 2^{78}$) is a plausible heuristic extrapolation supported by small-scale censuses, not an unconditional theorem (our unconditional $L = 56$ parent remains certified at `92.500000`).

**All Remaining Probability Bounds Are 100% Unconditional (Exact Rational):**
1. **Bounded Exact Rejection Sampling ($R_{\max} = 64$, `16` draws):** Sampling $u_1 \in \mathbb{F}_r^\times$ (`1` draw), $(\alpha, \beta, \gamma, \delta) \in \mathbb{F}_r^4$ (`4` draws), and $(a_0..a_2, c_0..c_7) \in \mathbb{F}_{P_{192}}^{11}$ (`11` draws) gives $P_{\mathrm{samp}} \le \rho_u^{64} + 4 \rho_r^{64} + 11 \rho_{192}^{64} < 1.18 \times 10^{-65}$ (`<= 1,024` worst-case compares).
2. **Pairwise-Independent Witness Collision Bound (Zero Poisson Heuristic):** For $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$, $\lambda = d M^2 / r = 0.620000$, and exact Bonferroni/Paley-Zygmund gives $\Pr[W \ge 1] \ge \Phi(\lambda) = \max(\lambda - \lambda^2/2 + \lambda/(2r),\, \lambda/(1 + \lambda - 1/r)) = \mathbf{0.427800}$ unconditionally.
3. **2-Stage 8-Wise $P_{192}$ Hash & 48D Radix-Bucket Overflow Bound:** Exact 2-universal compression + degree-7 polynomial mod $P_{192}$ adds $E_{\mathrm{trunc}} = 2 M^2 / P_{192} \approx 3.464 \times 10^{-5}$. Under H-FP for within-list $F$-collisions, $\mathbb{E}[N_{\mathrm{dup},h}] \le M(M-1)(d/r + 1/p + 1/P_{192}) < 0.6201$, so Markov with $T_{\mathrm{dup}} = 10^7$ gives $\Pr[N_{\mathrm{dup},h} \ge T_{\mathrm{dup}}] < 6.201 \times 10^{-8}$. For the remaining distinct $h$-values, the 8th-moment 2-associated Stirling bound ($S_2(8, 1..4) = [1, 119, 490, 105]$) across both lists, all $P = 2^{48}$ nodes, all `49` node-occupancy checkpoints ($s = 0 \dots 48$), and all `48` send stages ($s = 0 \dots 47$) gives exact rational $P_{\mathrm{ovf}} < 1.655 \times 10^{-14}$ and $P_{\mathrm{route}} < 6.201 \times 10^{-8}$.
4. **Combined Mode A Success Probability (`ledger_recp.py`):**
   $$\Pr[\mathrm{success}] \ge \Phi(\lambda) - \frac{2M + 2}{r} - E_{\mathrm{FP,H}} - P_{\mathrm{samp}} - P_{\mathrm{route}} \ge \mathbf{0.42776529} > \mathbf{0.427765} > 0.39.$$

---

## 5. Exact 7×122-Bit Proth-`2^85` Radix-4 Lazy NTT, Direct Explicit CRT7, and 48D BPC Routing

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{78}$ have integer coefficients strictly bounded by $2 B (p - 1)^2 < 2^{840.401344}$. Using the same **7 certified 122-bit Proth-$2^{85}$ primes** $q_j = c_j \cdot 2^{85} + 1 < 2^{122}$ (`854.000000`-bit CRT capacity) provides **`> 13.598656` bits of headroom** ($X / Q < 2^{-13.598} < 1/12{,}400$) and supports direct 1D NTTs up to length $2^{85}$ (covering ring length $8B = 2^{81}$ and wrap length $2B = 2^{79}$).

All lazy `[0, 8q) x [0, q) -> [0, 1.125q)` Proth-122 Montgomery (`28` insns), Radix-4 DIF butterfly (`152/4 = 38.0 -> 46` Ir/r2-bfly, leftover odd R2 at `60` Ir), and Direct Explicit CRT7 (`571 -> 900` Ir) derivations are identical to our unconditional parent. On the **48D hypercube (`dim = 48`, `half_d = 24` EVEN!)**, large 1D transforms (`72 <= m <= 85`) execute **3 100%-local Radix-4/2 passes** (Pass 1: $k_{\mathrm{loc}} = m - 48$ stages; Pass 2: `24 = 12` R4 + **`0` R2** stages; Pass 3: `24 = 12` R4 + **`0` R2** stages — exact `k_loc & 1` leftover R2 stages, 100% unpruned!) separated by **2 deterministic 24-stage half-array BPC bit-swaps** (`24.0` element-hops = `48` 64-bit word-hops per NTT + `48 * 4 = 192` Ir/elem local BPC overhead).

---

## 6. Literal $P = 2^{48}$-Processor ARMv8.0-A 48-Bit-VA Hypercube Cost Model & Complete Ledger

All scalar ARMv8.0-A kernel bounds (`hop_word = 4`, `hop_barrier = 25`, `bfly_r4_equiv_122 = 46`, `bfly_r2_122 = 60`, `ntt_elem_oh_122 = 80`, `pw_mul_122 = 40`, `pw_ratmerge_122 = 235`, `fwd_modq7 = 700`, `crt7_modp = 900`, `res_overlap_add = 12`, `hash_p192 = 800`, `gt_exp = 1,600,000`, `orbit_leaf = 550,000`, `setup_final = 350,000,000`) are **100% IDENTICAL** to our audited unconditional parent (`92.500000`), summed across all $P = 2^{48}$ processors (including `20,000` × 48D barriers at `25` Ir/word, 48-stage `1,024`-word setup broadcast at `25` Ir/word, 7-prime `2^33` local twiddle build, and per-node cold-start build of all 5 Fixed-Base Win8 tables at `1.0B` Ir/node).

### 6.1 Total Computation Breakdown at Headline $(d, M, L=1)$ (Summed Across All $P = 2^{48}$ Processors)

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
| `verify_cands` (`verify_cap = 1`, $\le 49$-probe E-cube 608B bsearch, 2 cmps/probe + 27 local probes) | `22.2767` | `< 0.001%` |
| **Total scalar AArch64 instructions (summed across all $2^{48}$ processors)** | **`104.453490`** | **`100.000%`** |
| **Normalized score $\log_2(\text{Ir} / 20{,}000)$** | **`90.165777`** | **Claimed bound: `90.400000` (`+0.234223` bits / `+17.6%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 27773684855523212495200345009752$ satisfies $T^5 \le 20000^5 \cdot 2^{452}$ ($T / 20{,}000 < 2^{90.40}$).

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
1. **Single Exploratory Heuristic (H-FP):** As disclosed in Section 4, setting $L = 1$ relies on the plausible heuristic that single Gaussian periods $T(u_1 a) \in \mathbb{F}_p$ collide across distinct cosets at rate $\le 1/p$. This is backed by our 8-row exhaustive small-curve coset census and `6/6` live `L = 1` recoveries, but is not an unconditional theorem at production BLS12-381 scale.
2. **Physically unrealizable aggregate machine:** A cluster of $P = 2^{48}$ processors with total peak storage $\le 2^{95.439029}$ bytes cannot be constructed physically; all local instructions, transfers, BPC stages, radix-bucket stages, cold-start tables, and barriers are charged strictly in scalar ARMv8.0-A instructions summed across all processors per `classical-group-work-v2.json`.
3. **Scope of executable experiments:** The Python suites in `evidence_recp.py` verify algebraic identities, `py_ecc` v8.0.0 FAPI-2 compatibility, 7×122-bit Proth-`2^85` lazy Radix-4 1D NTT, Direct Explicit CRT7, Multi-Chunk Overlap-Add 1D streaming, 3-limb $P_{192}$ Montgomery, 4D hypercube BPC/radix-bucket/Bitonic/E-cube kernels, Fixed-Base Win8 bit-255, Trace-Newton deg-12 leaves, the 8-row exhaustive all-cosets census, and 6-trial `L = 1` E2E recovery at toy scale; production bounds rest on Sections 4–6 and the exact-integer ledger.

---

## 8. Executable Verification (`evidence_recp.py`)

The declared experiment `verify_recp` (`evidence_recp.py`, stdlib-only inside the bounded Docker runner) independently checks all eight suites (including the 8-row exhaustive all-cosets Gaussian period census and 6-trial `L = 1, verify_cap = 1` E2E recovery suite) and emits `checks_ok=true` with exact integer certification of $T^5 \le 20000^5 \cdot 2^{452}$, per-node peak RAM (`190796617443288 < 2^48` B), total peak RAM (`<= 2^95.439029` B), and preprocessing (`<= 2^81.781416` units).
