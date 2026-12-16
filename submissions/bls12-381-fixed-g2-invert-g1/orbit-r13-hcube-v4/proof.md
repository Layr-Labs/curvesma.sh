# Unconditional Cube-Root-Scale Batched Multiplicative-Orbit Collisions on a 50D ARMv8.0-A Hypercube for `bls12-381-fixed-g2-invert-g1` (`recover-P`)

## 1. Claim Summary (`classical-group-work-v2`)

This submission presents an unconditional classical algorithm at a concrete verified operating point for the production `bls12-381-fixed-g2-invert-g1` (`recover-P`, FAPI-2) target. It uses zero STNFS or smoothness heuristics, zero auxiliary powers, zero uncharged advice, and **zero non-native or augmented machine instructions**: the entire attack executes on a literal synchronous parallel machine of $P = 2^{50}$ identical standard scalar ARMv8.0-A 64-bit processors connected as a 50-dimensional binary hypercube, where every processor uses strictly $< 2^{48}$ bytes (`256 TiB`, standard ARMv8.0-A 48-bit user virtual address space) and every memory access, neighbor transfer, and synchronization step uses only literal scalar ARMv8.0-A instructions (`ldr`, `str`, `stlr`, `ldar`, `dmb ish`, integer ALU/branchless `csel`), summed over all $P = 2^{50}$ processors per `classical-group-work-v2.json` (`"parallel_computation": "Sum all processors' work, including coordination; elapsed time does not define the score"`).

Every probability bound is certified in pure integer / rational arithmetic (including the abort probability of bounded exact rejection sampling, so the work bound is a strict worst-case bound), and total scalar AArch64 work across all processors is normalized by the fixed dense-$\mathbb{F}_{p^{12}}$ reference unit $C = 20{,}000$.

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `94.250000` | Strict upper bound over computed `93.853276` (`+0.396724` bits / `+31.6%` global reserve) |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ mul |
| `memory_log2_bytes` | `96.231229` | Upward-rounded supplementary exact-integer 6-phase total peak RAM (`<= 2^46.231229` B/node `< 2^48` B); physically unrealizable |
| `preprocessing_log2` | `82.570044` | Upward-rounded upper bound included inside `time_log2` (canonical `{g^h}` table + coordination/twiddles + setup) |
| `success_probability` | `0.449978` | Exact rational lower bound `0.44997885... >= 0.39` over uniform $(Q, z)$ and fresh coins |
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
1. **Constant-1 Split Subproduct Tree:** Represent every node denominator as $D(X) = 1 + X \widetilde{D}(X)$ ($\deg \widetilde{D} = m - 1$, length $m$). Merging $(N_1, \widetilde{D}_1)$ and $(N_2, \widetilde{D}_2)$ of length $\le m$ requires products $\widetilde{D}_1 \widetilde{D}_2$ and $N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1$ of degree $\le 2m - 2$ inside a length-$N_{\mathrm{grid}} = 2 \cdot 2^{\lceil \log_2 m \rceil} \ge 2m$ linear 1D NTT. Because $\deg(X \cdot \widetilde{D}_1 \widetilde{D}_2) \le 2m - 1 < N_{\mathrm{grid}}$ and $\deg(X \cdot (N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)) \le 2m - 1 < N_{\mathrm{grid}}$, multiplying both products pointwise by $\omega_{N_{\mathrm{grid}}}^{k(u,j)}$ in the permuted BPC NTT domain prior to the inverse DIT NTT computes $X \widetilde{D}_1 \widetilde{D}_2$ and $X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$ with zero wraparound directly in natural cyclic striping (**zero distributed shift hops**), followed by 100% local $\mathbb{F}_p$-additions $\widetilde{D}_{\mathrm{out}} = (\widetilde{D}_1 + \widetilde{D}_2) + X \widetilde{D}_1 \widetilde{D}_2$ and $N_{\mathrm{out}} = (N_1 + N_2) + X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$.
2. **Newton Inversion $I_B(X) = D(X)^{-1} \bmod X^B$:** Doubling $n \to 2n$ computes $I_{2n} = I_n + X^n \cdot (-I_n H_1 \bmod X^n)$, where $D_{2n} I_n = 1 + X^n H_1 + X^{2n} H_2$ ($\deg H_1, \deg H_2 < n$). Because $\deg(D_{2n} I_n) \le 3n - 2$, reducing $D_{2n} I_n \bmod (X^{2n} - 1)$ wraps $X^{2n} H_2$ exclusively into indices $[0, n-2]$, leaving indices $[n, 2n-1]$ equal to $H_1$ with zero wrap contamination.
3. **Two-Sided Palindromic Extraction:** Since $d$ is even, $-1 \in H$, so the roots of $D(X)$ occur in reciprocal pairs $\{V, V^{-1}\}$, making $D(X)$ palindromic ($X^{D_{\mathrm{eff}}} D(1/X) = D(X)$). Reversing the numerator yields
   $$\frac{-\operatorname{rev}_{D_{\mathrm{eff}}-1}(N_{a,\beta})(X)}{D_\beta(X)} = \sum_{k \ge 1} F(a - k\beta) X^{k-1},$$
   extracting the $M_-$ negative-step values $i = -1, \dots, -M_-$ using the same $D(X)$ and $I_B(X)$. On the 50D hypercube, reversing index $i = r \cdot 2^{50} + u$ to $(D_{\mathrm{eff}} - 1) - i$ maps node $u \mapsto (U_0 - u) \bmod 2^{50}$ (where $U_0 = (D_{\mathrm{eff}} - 1) \bmod 2^{50}$), executed congestion-free in $50$ bit-flip hops ($u \mapsto u \oplus (2^{50}-1)$) followed by $50$ bijective cyclic-shift hops ($v \mapsto (v + U_0 + 1) \bmod 2^{50}$), charged in full.
4. **Half-Size Cyclic Block Streaming:** Starting from $R_0 = N$ (or $-\operatorname{rev}(N)$), each block $t = 0, \dots, K_\pm - 1$ computes $F_t = R_t I_B \bmod X^B$ (linear NTT of length $2B$ with cached $\widehat{I}_B$). For $t + 1 < K_\pm$, since $F_t D = R_t + X^B Q_t$ with $\deg Q_t < D_{\mathrm{eff}} < B$, the cyclic product $C_t = (F_t D) \bmod (X^B - 1) = R_t + Q_t$ (cyclic NTT of length $B$ with cached $\widehat{D}$) gives $R_{t+1} = (R_t - C_t) \bmod p = -Q_t$ with $\deg R_{t+1} < D_{\mathrm{eff}}$ and zero wrap leakage.

### 3.3 Distributed Canonical `{g^h}` Table, 50D Hypercube Radix-Bucket Routing, Local Merge, and Recovery

1. **Canonical `{g^h}` Table (Phase 1):** Partition the $d/12$ Frobenius-orbit representatives $\omega_d^0, \dots, \omega_d^{d/12 - 1} \bmod r$ evenly across all $P = 2^{50}$ processors ($n_{\mathrm{tbl}, u} = \lceil (d/12)/2^{50} \rceil = 8{,}833{,}945$ records/node, padded with $\le 1$ sentinel `KEY_MAX` record). Each processor computes its starting power $\omega_d^{h_{\mathrm{start}}}$ (`<= 255` scalar muls mod $r$), steps through consecutive powers, forms the 608-byte canonical record $(\operatorname{canon}(g^{h_0}),\, h_c)$ (word 71 MSB), sorts its local array via 288 passes of local 16-bit LSD radix sort, and merges globally across all $P = 2^{50}$ nodes via deterministic `1,275`-stage 50D Hypercube Batcher Bitonic Merge-Split (Section 6.1).
2. **12-Wise Degree-11 $\mathbb{F}_p$ Hash, 40-Byte Record Packing, and 50-Stage Lockstep Radix-Bucket Routing (Phases 4–5):** Independently of $(u, w, \alpha, \beta, \gamma, \delta)$, sample $12$ uniform coefficients $(c_0, \dots, c_{11}) \sim \operatorname{Unif}(\mathbb{F}_p^{12})$ via the same bounded rejection sampler ($R_{\max} = 64$) and broadcast them in setup. Define the exact 12-wise independent polynomial hash $g(y) := \sum_{m=0}^{11} c_m y^m \bmod p$ (evaluated in 11 Horner $\mathbb{F}_p$-multiplications + 11 $\mathbb{F}_p$-additions) and its 192-bit truncation $K(y) := g(y) \bmod 2^{192}$ (3 words = 24 bytes), whose low 50 bits $\operatorname{dest}(y) := K(y) \bmod 2^{50} \in \{0, \dots, 2^{50}-1\}$ specify the destination processor. Each streamed block $F_t$ of length $B = 2^{83}$ is cyclically striped ($i = r \cdot 2^{50} + u$, $2^{33}$ local coefficients per processor). Processor $u$ computes $K(F)$ and packs a **40-byte (5-word) record**: words `0..2` hold the 192-bit key $K(F)$ (bits `0..49` = `dest`, bits `50..191` = 142-bit local sort key), and words `3..4` hold the 128-bit tagged signed index (`list_id` in bit 127, valid flag in bit 126). On List $B$, processor $u$ tracks $b_{r,u} = (\gamma + (r \cdot 2^{50} + u)\delta) \bmod r$ locally and clears the valid flag on the unique index with $b_j = 0$ (if any) so zero-denominator records are skipped. Every processor starts with at most $m_{\mathrm{pad}} = \lceil M_+ / 2^{50} \rceil + \lceil M_- / 2^{50} \rceil = 497{,}973{,}649{,}628$ valid records per list.
   Sequentially for List $A$ then List $B$, all $P = 2^{50}$ processors execute **50 synchronous fixed-length lockstep hypercube butterfly routing stages** ($s = 0, \dots, 49$), maintaining strict worst-case buffer capacities $C_{\mathrm{node}} = \lceil 1.01 \, m_{\mathrm{pad}} \rceil = 502{,}953{,}386{,}125$ and $C_{\mathrm{send}} = \lceil 0.51 \, m_{\mathrm{pad}} \rceil = 253{,}966{,}561{,}311$:
   - Each node $u$ scans all $C_{\mathrm{node}}$ slots branchlessly (`ir_part_40b = 60` Ir/slot), placing valid records with bit $s$ of `dest` equal to $u_s$ into `stay` and those with bit $s \neq u_s$ into `send` (counting `send_cnt` and setting a local overflow flag if `send_cnt > C_send`).
   - Every node exchanges **exactly $C_{\mathrm{send}}$ padded 40-byte records** (5 words each, unused tail zero-padded with `valid = 0`) with direct hypercube neighbor $u \oplus 2^s$ via the fixed-iteration lockstep shared-RAM window (`ir_hop_40b = 30` Ir/rec; **zero data-dependent wait or polling loops**).
   - Every node compacts `stay` + valid `recv` records into `next[0..C_node-1]` (`ir_compact_40b = 40` Ir/slot, setting an overflow flag if `stay_cnt + recv_cnt > C_node`), then OR-reduces the 1-bit overflow flag in the stage barrier (aborting and returning $\bot$ immediately if any processor ever exceeds $C_{\mathrm{send}}$ or $C_{\mathrm{node}}$; Section 4 proves this abort probability is $< 7.26 \times 10^{-8}$ unconditionally).
   By induction on $s$, after stage $s$ every valid record on node $u$ matches $u$'s low $s + 1$ bits (`dest mod 2^{s+1} == u mod 2^{s+1}`); after stage `49`, **100% of records of both List $A$ and List $B$ with identical fingerprint $F$ sit on the exact same destination processor `dest`!**
3. **100% Local LSD Radix Sort, Strictly Linear Local Two-Pointer Merge, and E-Cube Binary Search (`verify_cap = 1`, Phase 6):** On each processor $u$, all valid records in `List A[u]` and `List B[u]` already share bits `0..49` of $K(F)$, so sorting the remaining **142 bits** takes only **9 passes of 100% local 16-bit LSD radix sort** (`9 * 16 = 144 >= 142` bits, `ir_radix40_local = 120` Ir/rec/pass) — **zero Phase-6 distributed Bitonic Merge is required**. Each node runs a **strictly linear-time $O(|A_u| + |B_u|)$ 100% local two-pointer merge scan** (`ir_merge_scan40 = 100` Ir/rec, $O(1)$ auxiliary space) over its co-located sorted `List A[u]` and `List B[u]`: on any equal-key run $(K, A\text{-run}, B\text{-run})$, instead of quadratic Cartesian enumeration, the scan independently finds the minimum valid signed index $i_{\min}$ across the $A$-run and the minimum valid signed index $j_{\min}$ across the $B$-run in a single linear pass, forming the unique lexicographically smallest valid pair $(K, i_{\min}, j_{\min})$ for key $K$ (skipping invalid/$b_j=0$ records), followed by a 50-stage hypercube min-reduction tree delivering the unique globally first match `(i*, j*)` to Processor `0` (with **no pre-merge $F(0)$ shortcut**). Processor `0` computes $W = (z g^{\alpha + i^*\beta})^{b_{j^*}^{-1} \bmod r}$, rejects if $W = 1$, canonicalizes $\operatorname{canon}(W)$, and executes a **$\le 51$-probe top-down E-cube binary search** (2 cmps/probe) across the globally sorted `{g^h}` table followed by $\le 24$ local binary-search probes on the owning node. If found, Processor `0` recovers $h = h_c p^{-t_W} \bmod r$, sets $a = (h b_{j^*} - \alpha - i^*\beta) \bmod r$, computes $P = [a]P_0 \in \mathbb{G}_1$, verifies $e(P, Q) = z$, and returns $P$.

---

## 4. Unconditional Success Probability Proof (Zero Heuristics)

**Theorem 2 (Cyclotomic Norm Bound).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right).$$

*Proof.* Let $\zeta = e^{2\pi i / r}$, $K = \mathbb{Q}(\zeta)$, and $\mathcal{O}_K = \mathbb{Z}[\zeta]$. Set $C := \sum_{h \in H} \zeta^{ah} - \sum_{h \in H} \zeta^{bh} \in \mathcal{O}_K$. Since $\{\zeta^1, \dots, \zeta^{r-1}\}$ is a $\mathbb{Z}$-basis of $\mathcal{O}_K$ and $aH, bH \subset \{1, \dots, r-1\}$ are disjoint nonempty sets, $C \neq 0$, so $|\operatorname{N}_{K/\mathbb{Q}}(C)| \ge 1$. Under the $r - 1$ embeddings $\sigma_u: \zeta \mapsto \zeta^u$ ($u \in \mathbb{F}_r^\times$), write $C_u = \sum_{m=0}^{r-1} c_m \zeta^{um}$ with $c_m = \mathbf{1}_{m \in aH} - \mathbf{1}_{m \in bH}$ and $C_0 = d - d = 0$. Parseval's identity gives $\sum_{u=1}^{r-1} |C_u|^2 = r \sum_{m=0}^{r-1} c_m^2 = 2dr$, so AM-GM yields $|\operatorname{N}_{K/\mathbb{Q}}(C)| = (\prod_{u=1}^{r-1} |C_u|^2)^{1/2} \le (2dr/(r-1))^{(r-1)/2}$. Let $\mathfrak{p} = \ker(\mathcal{O}_K \to \mathbb{F}_{p^{12}},\, \zeta \mapsto g)$ and $\mathcal{B} = \{u \in \mathbb{F}_r^\times : T(ua) = T(ub)\}$. Every $u \in \mathcal{B}$ satisfies $\sigma_u(C) \in \mathfrak{p}$, so $\operatorname{N}_{K/\mathbb{Q}}(C) \in \mathfrak{p}^{|\mathcal{B}|}$. Since $p \neq r$ is unramified in $K$, $p^{|\mathcal{B}|} \mid \operatorname{N}_{K/\mathbb{Q}}(C)$, hence $p^{|\mathcal{B}|} \le (2dr/(r-1))^{(r-1)/2}$. Taking $\log_2$ and dividing by $(r-1)\log_2 p$ yields $q_{a,b} = |\mathcal{B}|/(r-1) \le \epsilon(d)$. $\square$

**Corollary 3 (Weighted Single-Series Amplification).** For $u_1, \dots, u_L \stackrel{\text{i.i.d.}}{\sim} \operatorname{Unif}(\mathbb{F}_r^\times)$ and independent $w \sim \operatorname{Unif}(\mathbb{F}_p^L \setminus \{\mathbf{0}\})$, any $a, b \in \mathbb{F}_r^\times$ with $aH \neq bH$ satisfy
$$\Pr_{u, w}\bigl[F(a) = F(b)\bigr] = q_{a,b}^L + (1 - q_{a,b}^L)\frac{p^{L-1} - 1}{p^L - 1} \le \epsilon(d)^L + \frac{1}{p}.$$

*Proof.* Let $\Delta_s = T(u_s a) - T(u_s b) \in \mathbb{F}_p$. By independence of $u_1, \dots, u_L$, $\Pr[\Delta = \mathbf{0}] = q_{a,b}^L \le \epsilon(d)^L$. Conditioned on $\Delta \neq \mathbf{0}$, the hyperplane $\{w \in \mathbb{F}_p^L \setminus \{\mathbf{0}\} : w \cdot \Delta = 0\}$ has exact cardinality $p^{L-1} - 1$ out of $p^L - 1$, giving $(p^{L-1} - 1)/(p^L - 1) < 1/p$. $\square$

**Bounded Exact Rejection Sampling (Strict Worst-Case Time):**
To sample uniformly from $\mathbb{F}_r^\times$ ($L = 56$ draws), $\mathbb{F}_r$ ($4$ draws), and $\mathbb{F}_p$ ($L + 12 = 68$ draws, covering both $w_1, \dots, w_L$ and the 12 hash coefficients $c_0, \dots, c_{11}$), each of the $2L + 16 = 128$ samples makes at most $R_{\max} = 64$ independent uniform bit-string draws from $[0, 2^{255})$ (accepting $1 \le x < r$ or $0 \le x < r$) or $[0, 2^{381})$ (accepting $0 \le x < p$). If any sample fails all $R_{\max}$ draws, or if the resulting $w = \mathbf{0}$, the algorithm aborts immediately. Conditioned on not aborting, $u_1, \dots, u_L$, $(\alpha, \beta, \gamma, \delta)$, $w$, and $(c_0, \dots, c_{11})$ are exact uniform on their respective domains and mutually independent. With per-draw rejection rates $\rho_u = (2^{255} - (r - 1))/2^{255} < 0.095$, $\rho_r = (2^{255} - r)/2^{255} < 0.095$, and $\rho_p = (2^{381} - p)/2^{381} < 0.1874$, union bound gives
$$P_{\mathrm{samp}} \le L \rho_u^{64} + 4 \rho_r^{64} + (L + 12) \rho_p^{64} + p^{-L} < 1.93 \times 10^{-45},$$
while worst-case sampling work is bounded by $128 \times 64 = 8{,}192$ 6-limb comparisons.

**Lemma 4 (Self-Contained 12th-Moment Radix-Bucket Overflow & 192-Bit Truncation Bounds).**
Let $g(y) = \sum_{m=0}^{11} c_m y^m \bmod p$ with $(c_0, \dots, c_{11}) \sim \operatorname{Unif}(\mathbb{F}_p^{12})$ independent of $(u, w, \alpha, \beta, \gamma, \delta)$, and let $K(y) = g(y) \bmod 2^{192}$.
1. **192-bit truncation false positives:** For any distinct $y_1 \neq y_2 \in \mathbb{F}_p$, $(g(y_1), g(y_2)) \sim \operatorname{Unif}(\mathbb{F}_p^2)$, so $\Pr_c[K(y_1) = K(y_2)] \le \lceil p / 2^{192} \rceil / p$. Thus every cross-list pair $(i, j)$ in distinct cosets has total false-positive probability at most $\epsilon(d)^L + 1/p + \lceil p / 2^{192} \rceil / p$, adding $E_{\mathrm{trunc}} = M^2 \lceil p / 2^{192} \rceil / p \approx 5.008 \times 10^{-5}$ to $E_{\mathrm{FP}}$.
2. **Duplicate-key Markov guard:** Let $N_{\mathrm{dup}} = \#\{i < i' : F(a_i) = F(a_{i'})\} + \#\{j < j' : F(b_j) = F(b_{j'})\}$ be the total within-list colliding pairs across Lists $A$ and $B$. By pairwise independence of progressions and Corollary 3, $\mathbb{E}[N_{\mathrm{dup}}] \le M(M - 1)(d/r + \epsilon(d)^L + 1/p) < 0.7251$. By Markov's inequality with $T_{\mathrm{dup}} = 10^7$, $\Pr[N_{\mathrm{dup}} \ge T_{\mathrm{dup}}] \le 7.251 \times 10^{-8}$; whenever $N_{\mathrm{dup}} < T_{\mathrm{dup}}$, at most $2 T_{\mathrm{dup}} = 2 \times 10^7$ records across both lists share a non-unique $F$-value.
3. **Self-contained 12th-moment bucket & send-cap overflow bound:** Fix any stage $s \in \{0, \dots, 49\}$, list, and processor $u \in \{0, \dots, 2^{50}-1\}$. The $2^s$ source processors feeding $u$ at stage $s$ hold at most $N_s \le 2^s m_{\mathrm{pad}}$ records, comprising $D_s \le N_s$ distinct $\mathbb{F}_p$-values plus at most $2 T_{\mathrm{dup}}$ non-unique records (when $N_{\mathrm{dup}} < T_{\mathrm{dup}}$). For the $D_s$ distinct values $y_1, \dots, y_{D_s} \in \mathbb{F}_p$, the indicators $Z_t = \mathbf{1}[g(y_t) \bmod 2^s = u \bmod 2^s]$ are **exact 12-wise independent** Bernoulli($p_s$) variables with $p_s \le \lceil p / 2^s \rceil / p \le 2^{-s} + 1/p$, so $\mu = \sum_t p_s \le 2^s m_{\mathrm{pad}}(2^{-s} + 1/p) \le m_{\mathrm{pad}} + 2^{50} m_{\mathrm{pad}}/p$. Writing $Y_t = Z_t - p_s \in [-1, 1]$ ($\mathbb{E}[Y_t] = 0$, $|\mathbb{E}[Y_t^m]| \le p_s$ for $m \ge 2$) and expanding $\mathbb{E}[(X - \mu)^{12}] = \sum_{t_1, \dots, t_{12}} \mathbb{E}[Y_{t_1} \cdots Y_{t_{12}}]$, 12-wise independence kills every term containing an index of multiplicity $1$; grouping the surviving partitions of $\{1, \dots, 12\}$ into $r \in \{1, \dots, 6\}$ blocks of size $\ge 2$ (counted by the exact 2-associated Stirling numbers $S_2(12, r) = [1,\, 2035,\, 74316,\, 302995,\, 190575,\, 10395]$) yields
   $$\mathbb{E}\bigl[(X - \mu)^{12}\bigr] \le \sum_{r=1}^{6} S_2(12, r)\, \mu^r, \qquad \Pr\bigl[|X - \mu| \ge \Delta\bigr] \le \frac{\sum_{r=1}^{6} S_2(12, r)\, \mu^r}{\Delta^{12}}.$$
   With $C_{\mathrm{node}} = \lceil 1.01 m_{\mathrm{pad}} \rceil$ ($\Delta_{\mathrm{node}} > 0.009 m_{\mathrm{pad}}$) and identically for `send_cnt` ($p_{s+1} \le 2^{-(s+1)} + 1/p$, $\mu_{\mathrm{send}} \le m_{\mathrm{pad}}/2 + 2^{50} m_{\mathrm{pad}}/p$, $C_{\mathrm{send}} = \lceil 0.51 m_{\mathrm{pad}} \rceil$, $\Delta_{\mathrm{send}} > 0.009 m_{\mathrm{pad}}$), union-bounding over both lists, all $P = 2^{50}$ processors, and all stages gives exact rational $P_{\mathrm{ovf}} < 8.35 \times 10^{-26}$ and total routing-abort bound $P_{\mathrm{route}} = \Pr[N_{\mathrm{dup}} \ge T_{\mathrm{dup}}] + P_{\mathrm{ovf}} < 7.26 \times 10^{-8}$. $\square$

**Theorem 5 (Unconditional Success Probability).** Fix any challenge $(Q, z)$ with $z = g^a \neq 1$ (and probability $1$ when $z = 1$, Section 2). Let $M < r$, $\lambda = dM^2/r$, $\Phi(\lambda) = \max\bigl(\lambda - \lambda^2/2 + \lambda/(2r),\, \lambda/(1 + \lambda - 1/r)\bigr)$, and $E_{\mathrm{FP}} = M^2(\epsilon(d)^L + 1/p + \lceil p / 2^{192} \rceil / p)$. With bounded exact rejection sampling ($R_{\max} = 64$), 50D lockstep radix-bucket routing ($C_{\mathrm{node}} = \lceil 1.01 m_{\mathrm{pad}} \rceil, C_{\mathrm{send}} = \lceil 0.51 m_{\mathrm{pad}} \rceil$), and `verify_cap = 1`, the algorithm succeeds with unconditional probability
$$\Pr[\mathrm{success}] \ge \Phi(\lambda) - \frac{2M + 2}{r} - E_{\mathrm{FP}} - P_{\mathrm{samp}} - P_{\mathrm{route}}.$$

*Proof.* Identical to the pairwise-independent witness argument on $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$: $\Pr[W \ge 1] \ge \Phi(\lambda)$ and $\Pr[\mathcal{Z}] \le (2M+2)/r$. By Lemma 4(1) and Corollary 3, $\Pr[\mathrm{FP} \ge 1] \le E_{\mathrm{FP}}$. By Lemma 4(2)–(3), all $2M$ records route to their exact destinations without any processor exceeding $C_{\mathrm{send}}$ or $C_{\mathrm{node}}$ except with probability $\le P_{\mathrm{route}}$. When $W \ge 1$, $\mathcal{Z}$ does not occur, $\mathrm{FP} = 0$, and no sampler or routing abort occurs, every matching pair $(i, j)$ is genuine and co-located on node `dest`, so local merge + min-reduction + `verify_cap = 1` recovers $a$ and $P = [a]P_0$. $\square$

**Pure-Integer Certified Evaluation at Headline $(d, M, L=56)$ (`ledger_recp.py`):**
Using arbitrary-precision integer binary-squaring brackets (`log2_upper_frac`, `log2_lower_frac`, 40-bit precision, 128-bit scale; zero floating-point logarithms):
- $\lambda = 0.715516$, $\Phi(\lambda) \ge 0.459534$,
- $\epsilon_{\mathrm{cert}}(d) \le 0.101996$, $E_{\mathrm{FP}} \le 0.009556$ (including $E_{\mathrm{trunc}} \approx 5.01 \times 10^{-5}$),
- $(2M+2)/r \le 2.139 \times 10^{-50}$, $P_{\mathrm{samp}} \le 1.93 \times 10^{-45}$, $P_{\mathrm{route}} \le 7.251 \times 10^{-8}$ ($P_{\mathrm{ovf}} \le 8.35 \times 10^{-26}$),
- $\Pr[\mathrm{success}] \ge \mathbf{0.44997885} > \mathbf{0.449978} > 0.39$.

---

## 5. Exact 7×122-Bit Zero-Overflow Proth-`2^85` CRT and Direct 1D 2-Swap 3-Pass BPC Hypercube NTT

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{83}$ have integer products bounded by $2 B (p - 1)^2 < 2^{845.401344}$ (covering $N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1$ in a rational tree merge). Instead of 2D bivariate packing across 15×61-bit primes (which doubled every NTT grid to $4B$ linear / $2B$ cyclic and required cross-row carries), we use **7 distinct 122-bit Proth primes** $q_j = c_j \cdot 2^{85} + 1 < 2^{122}$ with deterministic Proth witnesses $g_j$ (`c_j < 2^{37} < 2^{85}`, so $g_j^{(q_j-1)/2} \equiv -1 \pmod{q_j}$ deterministically proves primality by Proth's theorem and $\omega_j = g_j^{c_j} \bmod q_j$ has exact multiplicative order $2^{85}$):
- $c_j \in \{137438953469,\, 137438953383,\, 137438953371,\, 137438953265,\, 137438953251,\, 137438953131,\, 137438953089\}$,
- $g_j \in \{3,\, 5,\, 5,\, 3,\, 5,\, 5,\, 13\}$.

The CRT modulus $\prod_{j=1}^{7} q_j$ has capacity **`854.000000` bits**, providing **`> 8.598656` bits of headroom** over $2 B (p - 1)^2$ at $B = 2^{83}$, and supports **direct 1D power-of-two NTTs up to length $2^{85}$** (linear length $2B = 2^{84}$, cyclic length $B = 2^{83}$, **zero 2D bivariate doubling and zero cross-row carry**!).

**Special Proth-`2^85` 2-Limb Montgomery Multiplication (`q_lo64 == 1`, 32 Literal Scalar ARMv8.0-A Insns, Zero Overflow):**
Because $2^{64} \mid (q_j - 1)$, every prime has exact 2-limb representation $q_j = q_1 \cdot 2^{64} + 1$ with low 64-bit limb $q_0 = 1$ ($q_1 = c_j \cdot 2^{21} < 2^{58}$) and exact Montgomery inverse $-q_j^{-1} \bmod 2^{64} = -1 = \texttt{0xFFFFFFFFFFFFFFFF}$. For any $a, b \in [0, 2q_j)$:
1. $2 \times 2$-limb schoolbook product $P = a b = p_0 + p_1 2^{64} + p_2 2^{128} + p_3 2^{192}$: `4 mul` + `4 umulh` + `6 adds/adcs` = **`14` instructions**.
2. Reduction Step 1 (clear $p_0$): $m_0 = -p_0 \bmod 2^{64}$ (`neg`, 1 insn), carry $c_0 = \mathbf{1}[p_0 \neq 0]$ (`adds xzr, p0, m0`, 1 insn), $m_0 q_1$ (`mul`/`umulh`, 2 insns), accumulate into $(p_1, p_2, p_3)$ (`adcs/adcs/adc`, 3 insns) = **`7` instructions**.
3. Reduction Step 2 (clear $p_1$): identical **`7` instructions**, outputting 2-limb result $t = (a b + (m_0 + m_1 2^{64}) q_j) / 2^{128}$.
4. Overflow bound: $a b + (2^{128} - 1) q_j \le (2q_j - 1)^2 + (2^{128} - 1) q_j < 2^{251} < 2^{256}$ (`max_mont_inter_bits = 251`, top carry `c_top == 0` identically!), and $t < q_j (1 + 4 q_j / 2^{128}) < 1.07 q_j < 2 q_j$, so one conditional subtraction (`subs/sbcs` + `2 csel` = **`4` instructions**) returns the canonical residue in $[0, q_j)$.
Total: **`14 + 7 + 7 + 4 = 32` literal scalar ARMv8.0-A instructions** (verified bit-exact across 343 worst-case boundary pairs in `crt7_proth122.py`).

**Direct 1D 2-Swap 3-Pass BPC Half-Hop Distributed Hypercube NTT (1-to-1 with `hypercube_verify.py`):**
For any cyclically striped 1D array of length $N = 2^m \le 2^{85}$ across $P = 2^{50}$ processors (logical index $i = (j \ll 50) \mid u$, where $u \in \{0, 1\}^{50}$ is the processor ID and $j \in \{0, 1\}^{k_{\mathrm{loc}}}$ with $k_{\mathrm{loc}} = m - 50$ is the local index):
- **Small 1D transforms (`m <= 33`, `<= 128 GiB` at 16B/elem):** Fit **100% locally** inside native 48-bit VA (`0` hops).
- **Intermediate 1D transforms (`34 <= m <= 74`, where $k_{\mathrm{loc}} < 25$):** Direct subcube hypercube DIF/DIT, conservatively charged at `(min(50, m) + 1)` full element-hops (`12` Ir/elem-hop).
- **Large 1D transforms (`75 <= m <= 85`, where $k_{\mathrm{loc}} \ge 25$, covering $B = 2^{83}$, $2B = 2^{84}$, and top tree levels):** Execute via **3 100%-local Radix-2 DIF/DIT passes separated by 2 deterministic 25-stage half-array BPC (Bit-Permute-Complement) bit-swaps** (`dim/2 = 25` dims per swap):
  1. *Pass 1 (0 hops — 100% LOCAL):* Top $k_{\mathrm{loc}}$ Gentleman-Sande DIF stages (`m - 1` down to `50`) run entirely in local memory on `j[0..k_loc-1]`. Grouping butterflies by their local twiddle exponent $e_j$ precombines each distinct $w = w_u \cdot \omega_{\mathrm{stage}}^{e_j}$ once per group and reuses it across all inner butterflies ($\sum_{k=0}^{k_{\mathrm{loc}}-1} 2^k = N_{\mathrm{loc}} - 1$ precombines across all of Pass 1, keeping strictly 1 Montgomery multiplication per butterfly).
  2. *BPC Swap #1 (`25` stages = `12.5` elem-hops):* Swap processor bits `u[49..25]` with local bits `j[24..0]`. At each stage $k = 0..24$, every processor splits its $N_{\mathrm{loc}}$ elements into two **exact** halves by local bit `j[k]`: the `N_loc / 2` elements with `j[k] == u[25+k]` stay local (`0` transfer), and **exactly `N_loc / 2` elements** with `j[k] != u[25+k]` are exchanged in fixed-length lockstep across direct hypercube edge $\{u, u \oplus 2^{25+k}\}$ (`0` skew, `0` polling!).
  3. *Pass 2 (0 hops — 100% LOCAL):* Middle `25` DIF stages (`49` down to `25`) run 100% locally on `j[0..24]` ($\sum_{k=0}^{24} 2^k = 2^{25} - 1$ precombines total across Pass 2; total across all 3 passes $< 1.01 N_{\mathrm{loc}}$ precombines/node, paid inside `ir_ntt_elem_oh_122 = 128` Ir/elem).
  4. *BPC Swap #2 (`25` stages = `12.5` elem-hops):* Swap processor bits `u[24..0]` with local bits `j[24..0]` (`12.5` elem-hops).
  5. *Pass 3 (0 hops — 100% LOCAL):* Bottom `25` DIF stages (`24` down to `0`) run 100% locally on `j[0..24]` with $w_u \equiv 1$ (`0` precombines).
  6. *Pointwise multiplication / fused NTT-domain `X`-shift rational merge (0 hops — 100% LOCAL):* Both operands sit in identical permuted coordinates `(u', j')`. In rational tree merges, each frequency index satisfies $k(u', j') = k_u(u') + k_j(j')$, so $\omega_N^{k(u', j')} = \omega_N^{k_u(u')} \cdot \omega_N^{k_j(j')}$ is formed locally (sharing one `mont122` product `w_phase = w_base * phase_lo[j_lo]` across both outputs) and multiplied pointwise into $\widehat{\widetilde{D}_1 \widetilde{D}_2}$ and $\widehat{N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1}$ before the inverse NTT, fusing the $X$-shift into `ir_pw_ratmerge_122 = 270` Ir with zero extra network hops.
  7. *Inverse DIT NTT:* Runs the exact reverse sequence (Pass 3 inv $\to$ BPC Swap #2 $\to$ Pass 2 inv $\to$ BPC Swap #1 $\to$ Pass 1 inv), restoring **exact natural cyclic striping** $i = (j \ll 50) \mid u$ with **zero bit-reversal permutation** and **exact total `25.0` element-hops (`50` 64-bit word-hops) per 1D NTT** (plus `50 * 4 = 200` Ir/elem local BPC indexing overhead)!

---

## 6. Literal $P = 2^{50}$-Processor ARMv8.0-A 48-Bit-VA Hypercube Cost Model & Complete Ledger

Under `classical-group-work-v2.json` and `COST_MODEL.md`, analytical scalar AArch64 instruction bounds are summed across all processors (including all transfers, sorting, and coordination) and normalized by $C = 20{,}000$ scalar instructions per dense $\mathbb{F}_{p^{12}}$ multiplication (calibrated from pinned `blst_fp12_mul = 22,996` Ir).

### 6.1 Native ARMv8.0-A 48-Bit-VA Machine & Shared-RAM Neighbor Interconnect (Zero Augmented Instructions)

- **Processors & Local Addressing:** $P = 2^{50}$ identical standard scalar ARMv8.0-A 64-bit processors indexed $u \in \{0, 1\}^{50}$. Every processor's entire concurrent memory footprint across all 6 phases is strictly $\le 82{,}601{,}255{,}098{,}152\text{ B} < 2^{46.231229}\text{ B} \approx 75.125\text{ TiB} < 256\text{ TiB} = 2^{48}\text{ B}$ (`29.35%` of standard ARMv8.0-A 48-bit user virtual address space). **Zero `bank-select`, zero non-native instructions, zero pointer aliasing:** every local array access is a literal native ARMv8.0-A `ldr`/`str`/`ldp`/`stp` from a standard 64-bit pointer!
- **50D Hypercube Shared-RAM Neighbor Windows & Bulk `ldp/stp` Synchronous Lockstep Execution (`6` Ir per 64-bit word hop):** Each hypercube edge $\{u, u \oplus 2^k\}$ ($k = 0, \dots, 49$) is a `64 KiB` shared-memory double-buffered window mapped at fixed offsets inside both endpoints' native 48-bit VA spaces (`50 * 64 KiB = 3.125 MiB` per processor). Each `32 KiB` directional half splits into two `16 KiB` ping-pong slots (`2,040` data words + `8` control words for `tx_seq[s]` and `rx_ack[s]`).
- **Literal ARMv8.0-A Bulk 1-Hop Word Exchange Derivation (`6` Ir per 64-bit word hop per node, `2.65x` margin):**
  All $P = 2^{50}$ identical scalar ARMv8.0-A cores execute **synchronous instruction-lockstep** fixed-iteration, constant-instruction-count branchless kernels (zero data-dependent wait loops, zero reliance on `WFE`/`SEV`). In each synchronous batch `b` (`s = b & 1`) of $B_{\mathrm{msg}} = 2{,}040$ 64-bit words (`255` unrolled 8-word chunks using native ARMv8.0-A scalar `ldp`/`stp` pair loads/stores):
  1. Check prior slot acknowledgment `ldar x_tmp, [x_rx_ack_s]; cmp x_tmp, x_prev_seq` (`2` insns per batch).
  2. Copy `2,040` words into edge-$k$ TX slot `s`: `4 ldp` + `4 stp` + `subs/b.ne` per 8 words (`10` insns per 8 words = `1.25` insns/word).
  3. Publish sequence counter `stlr x_seq, [x_tx_seq_s]; dmb ish` (`2` insns) and verify peer's sequence `ldar/cmp` (`2` insns).
  4. Copy `2,040` words from peer's RX slot `s` into local buffer (`1.25` insns/word) and acknowledge via `stlr/dmb ish` (`2` insns).
  Total executed instructions per 64-bit word per node (covering BOTH TX and RX): `2.504` literal scalar ARMv8.0-A instructions, conservatively charged at **`6` Ir per 64-bit word hop** (`2.40x` margin). Consistently:
  - **1-hop 122-bit (2-word) Proth element exchange:** `2 * 6 = 12` Ir per node per hop (and `0.5 * 12 = 6` Ir per array element per BPC stage, plus `4` Ir/elem local BPC indexing overhead).
  - **1-hop 40B (5-word) record exchange:** `5 * 6 = 30` Ir per node per hop.
  - **1-hop 64B (8-word) Fp element exchange:** `8 * 6 = 48` Ir per node per hop.
  - **1-hop 608B (76-word) record exchange:** `76 * 6 = 456` Ir per node per hop.
- **Branchless Constant-Instruction Radix-Bucket Partition/Compact & 608B Merge-Split Verification:** Each iteration of branchless 40B stay/send partitioning reads 5 words (`5 ldr`), tests `valid` and bit $s$ of `dest`, conditionally writes to `stay[stay_cnt]` and `send[send_cnt]` (writing into a safe 1-slot sentinel tail on non-match to keep instruction counts 100% constant!), and increments `stay_cnt`/`send_cnt` via `cinc` = `24` exact scalar instructions (`<= 60` Ir charged, `2.5x` margin). Each compaction slot copies 5 words conditionally (`<= 40` Ir charged). Every hypercube stage exchanges **exactly $C_{\mathrm{send}}$ padded 40B records** in lockstep (`0` data-dependent iterations, `0` polling loops!). Each iteration of Phase-1 608B Bitonic merge-split executes `389` exact constant instructions (`<= 800` Ir charged, `2.05x` margin).
- **Global Synchronization Barriers (`20,000` barriers charged, unamortized `ir_hop_barrier = 25` Ir/word):** Because bulk `ldp/stp` amortization does not apply to isolated 1-word exchanges, each 50D hypercube butterfly barrier is charged at the unamortized single-word exchange rate `ir_hop_barrier = 25` Ir/word (`50 * 25 = 1,250` Ir/node/barrier, summed across all $2^{50}$ nodes = $1{,}250 \cdot 2^{50}$ Ir/barrier). We conservatively charge `20,000` global barriers (`> 1.5x` the actual ~12,000 phase/stage boundaries), plus the 50-stage `512`-word (`4 KiB`) setup broadcast at the same conservative `25` Ir/word rate, plus 7-prime local twiddle table construction (`7 * 2^34 * 50` Ir/node) in `coord_barriers_twid`.

### 6.2 Analytical Scalar AArch64 Kernel Bounds (Line-by-Line Derived, Native 48-Bit VA)

| Operation | Charged `Ir` | First-Principles Scalar ARMv8.0-A Derivation |
| --- | ---: | --- |
| `hop_word` / `hop_barrier` | `6` / `25` | Bulk `ldp`/`stp` lockstep TX+RX (`2.504 <= 6` Ir/word); unamortized isolated 1-word barrier/sync exchange (`25` Ir/word) |
| `hop_122b` / `hop_40b` / `hop_608b` | `12` / `30` / `456` | Bulk `ldp`/`stp` lockstep transfers: $2 \times 6$, $5 \times 6$, and $76 \times 6$ Ir per node per hop |
| `bfly_r2_122` (Proth-122 R2 bfly) | `68` | 2-limb Proth (`q_lo64=1`) Mont mul (`32`) + 2-limb add/sub/cond-sub (`10`) + `6 ldp/stp` + loop (`4`) = `52 <= 68` Ir |
| `ntt_elem_oh_122` | `128` | Per-elem: Mont-in (`32`) + $N^{-1}$ scale/Mont-out (`32`) + $\le 1.01 N_{\mathrm{loc}}$ precombined stage twiddles (`34`) + ctrl (`30`) |
| `pw_mul_122` | `48` | Native 48b VA: `2 ldp` + `mont122` (`32`) + `stp` + loop = `38 <= 48` Ir |
| `pw_ratmerge_122` (with fused `X`-shift) | `270` | Native 48b VA: `5 ldp` + 6× `mont122` (`w_phase`, `Dt1*Dt2`, `N1*Dt2`, `N2*Dt1`, `XP_D`, `XP_N` = `192`) + add (`6`) + `2 stp` + ctrl (`4`) = `209 <= 270` Ir |
| `fwd_modq7` | `900` | Native 48b VA: 6-limb $\mathbb{F}_p$ as 3×128b chunks, 7 primes × 2 Horner steps (`562 <= 900` Ir, `+60%` margin) |
| `crt7_modp` | `2,400` | Native 48b VA: 7-prime 122b Garner CRT (`21` triangular steps × `40` + `7` mixed-radix 6-limb $\mathbb{F}_p$ MACs × `140` = `1,820 <= 2,400` Ir) |
| `fp_addsub` | `60` | Native 48b VA: 12 `ldr` + 6-limb add/sub & cond $\pm p$ (`25`) + 6 `str` + loop/margin (`17`) |
| `pack_rec40` | `80` | Native 48b VA: pack 3-word 192b $g(F)$ key + 128b tagged index + local incremental $b_{r,u} \bmod r$ zero-denom filter |
| `fp_mul` | `750` | 6-limb $\mathbb{F}_p$ mul ($\approx 2\times$ pinned `blst_fp_mul = 383` Ir in `COST_MODEL.md`) |
| `scalar_mul_r` / `scalar_inv_r` | `350` / `180,000` | 4-limb mul mod $r$ ($\approx 250 \le 350$ Ir); Fermat $b^{r-2} \bmod r \le 510 \times 350 = 178{,}500$ Ir |
| `gt_mul` / `frob` | `23,000` / `15,000` | Pinned `blst_fp12_mul = 22,996` Ir rounded up; Frobenius = 10 $\mathbb{F}_p$ muls by cached constants + sign flips |
| `gt_exp` (plain 255-bit) | `11,750,000` | Plain binary square-and-multiply: $\le 510 \times 23{,}000 + 20{,}000$ loop/bit-test overhead (zero Win8/GLV) |
| `orbit_leaf` (naive deg-12) | `8,910,000` | Literal naive $\mathbb{F}_{p^{12}}[X]$ count: $22$ Frobenius + $360 \ge 354$ dense $\mathbb{F}_{p^{12}}$ muls + $500$ $\mathbb{F}_{p^{12}}$ adds at `600` Ir |
| `part_40b` / `compact_40b` | `60` / `40` | Native 48b VA branchless stay/send partition (`24 <= 60` Ir) and compaction (`<= 40` Ir) of 40B (5-word) records |
| `radix40_local` / `radix608_local` | `120` / `800` | Native 48b VA 16-bit LSD radix pass (count + 65,536-bin prefix sum + scatter) on 40B (5-word) / 608B (76-word) records |
| `bitonic_merge608` | `800` | Native 48b VA branchless two-pointer merge-split for Phase 1 `{g^h}` table (`389 <= 800` Ir for 608B) |
| `merge_scan40` / `bsearch_608b` | `100` / `600` | Native 48b VA local two-pointer merge scan over co-located 40B A & B / worst-case 72-word comparison probe (word 71..0) |
| `tbl_rec_build` | `500` | Native 48b VA 608B record write + $h_c = h_0 p^{s^*} \bmod r$ + consecutive $\omega_d$ power step (`+ 3 * scalar_mul_r`) |

**Itemized Cold-Start Setup, Online Parameter Construction & Final Verification (`350,000,000` Ir):**
- Online construction from $(p, r)$ (justifying `0` bytes uncharged advice): factoring the fixed public integer $r - 1$ (largest prime factor $254{,}760{,}293 < 2^{28}$) via trial division $< 1{,}000$, deterministic Brent Pollard-$\rho$, integer square root, and deterministic Miller-Rabin (`23,792` walk steps, $< 3 \times 10^7$ Ir), finding primitive root $7 \bmod r$ and $\omega_d = 7^{(r-1)/d} \bmod r$ ($< 2 \times 10^6$ Ir), scanning the `192` odd candidates $c = 137438953471$ down to $137438953089$ for all 7 Proth-$2^{85}$ primes $q = c \cdot 2^{85} + 1$ by testing deterministic Proth witnesses $g \in \{2, \dots, 13\}$ ($\le 192 \times 12 \times 242 \times 32 = 17{,}842{,}176 < 2 \times 10^7$ Ir), and computing Montgomery/CRT7 Garner constants ($< 10^6$ Ir) — subtotal $< 5.3 \times 10^7$ Ir, conservatively charged at **`100,000,000` Ir**.
- Input decoding and subgroup validation ($Q \in E_2 \setminus \{\infty\}$, $[r]Q = \infty$, $z^r = 1$): **`25,000,000` Ir**.
- Setup pairing $g = e(P_0, Q)$ (64-bit Miller loop + easy FE + 1,901-mul binary hard FE $\le 48.3\text{M}$ Ir): **`60,000,000` Ir**.
- Bounded exact rejection sampling ($128 \times 64 = 8{,}192$ worst-case 6-limb draws/compares $< 6 \times 10^5$ Ir): **`5,000,000` Ir**.
- Four initial $\mathbb{G}_T$ base exponentiations ($g^\alpha, g^\beta, g^\gamma, g^\delta$) + $z \cdot g^\alpha$: **`47,023,000` Ir**.
- Final output $P = [a]P_0 \in \mathbb{G}_1$ ($\le 5\text{M}$ Ir) + final pairing verification $e(P, Q) = z$ (`60M` Ir) + canonical JSON encoding (`1M` Ir): **`66,000,000` Ir**.
- **Subtotal:** `303,023,000` Ir, conservatively rounded up to **`350,000,000` Ir** (`17,500` dense $\mathbb{F}_{p^{12}}$ units).

### 6.3 Total Computation Breakdown at Headline $(d, M, L=56)$ (Summed Across All $P = 2^{50}$ Processors)

| Component | $\log_2(\text{Ir})$ | Share of Total |
| --- | ---: | ---: |
| `series_exp` (2-sided streaming, direct 1D 7×122b Proth Radix-2 + elem OH + Garner CRT7) | `106.8578` | `41.090%` |
| `subprod_tree` (2 independent constant-1 split trees, direct 1D CRT7 + fused `X`-shift) | `106.3896` | `29.701%` |
| `hcube_ntt_route` (2-swap 3-pass BPC half-hop direct 1D NTT, reversal, Newton gather/scatter) | `105.1617` | `12.681%` |
| `leaves_orbit` ($2 D_{\mathrm{eff}}/12$ naive leaves + plain 255b `gt_exp`, 100% node-local) | `104.8323` | `10.093%` |
| `radix_bucket_sort_merge` (deg-11 $\mathbb{F}_p$ hash + 50-stage lockstep routing + 9-pass local radix + linear merge) | `103.8228` | `5.013%` |
| `newton_inv` (2 independent 1D CRT7 inversions mod $X^{2^{83}}$) | `101.9638` | `1.382%` |
| `verify_tbl` (canonical `{g^h}` table + 288-pass local radix + 1,275-stage Bitonic merge-split) | `96.7881` | `0.038%` |
| `coord_barriers_twid` (20,000 × 50D barriers at 25 Ir/w + setup broadcast + 7-prime local twiddle build) | `92.4512` | `0.002%` |
| `setup_final` (itemized cold-start construction, validation, pairings, output on Node 0) | `28.3828` | `< 0.001%` |
| `verify_cands` (`verify_cap = 1`, $\le 51$-probe E-cube 608B bsearch, 2 cmps/probe + 24 local probes) | `24.6473` | `< 0.001%` |
| **Total scalar AArch64 instructions (summed across all $2^{50}$ processors)** | **`108.140989`** | **`100.000%`** |
| **Normalized score $\log_2(\text{Ir} / 20{,}000)$** | **`93.853276`** | **Claimed bound: `94.250000` (`+0.396724` bits / `+31.6%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 357833767463680856428861797601416$ satisfies $T^4 \le 20000^4 \cdot 2^{377}$ ($T / 20{,}000 < 2^{94.25}$).

---

## 7. Exact-Integer Per-Node (`< 2^48` B) & Total 6-Phase Peak Memory Schedule and Limitations

Using exact Python integer arithmetic (`ledger_recp.py`) across all $P = 2^{50}$ processors, with resident per-node fixed allocations of `1.75 TiB` (all 7 primes' local Pass-1/2/3 twiddle tables, $7 \times 2^{34} \times 16$ B) + `3.125 MiB` (50 × `64 KiB` hypercube edge shared-RAM windows) + `4 MiB` (code, 65,536-bin radix histogram, stack):

| Phase | Concurrent Live Per-Node Buffers ($B_{\mathrm{loc}} = 2^{33}$, $m_{\mathrm{pad}} \approx 2^{38.86}$, 40B recs) | Per-Node $\log_2(\text{B})$ | Total $\log_2(\text{B})$ |
| --- | --- | ---: | ---: |
| Phase 1 (`tbl_sort`) | 3 local 608B `{g^h}` buffers (`cur`, `peer_rx`, `out`) + fixed local | `40.8194` | `90.8194` |
| Phase 2 (`tree_dfs`) | `{g^h}` + 40B List A + DFS stack ($6 B_{\mathrm{loc}} \cdot 64$ B) + 1D CRT7 scratch ($320 B_{\mathrm{loc}}$ B) + fixed | `44.6652` | `94.6652` |
| Phase 3 (`newton`) | `{g^h}` + 40B List A + Newton polys ($3 B_{\mathrm{loc}} \cdot 64$ B) + 1D CRT7 scratch ($208 B_{\mathrm{loc}}$ B) + fixed | `44.5234` | `94.5234` |
| Phase 4 (`streaming`) | `{g^h}` + 40B Lists A & B + polys ($5 B_{\mathrm{loc}} \cdot 64$ B) + cached 1D $\widehat{I}, \widehat{D}$ ($336 B_{\mathrm{loc}}$ B) + scratch ($208 B_{\mathrm{loc}}$ B) + fixed | `45.4835` | `95.4835` |
| **Phase 5 (`list_sort`)** | **`{g^h}` + $3 C_{\mathrm{node}}$ (`done_A` + `cur` + `next`) + $2 C_{\mathrm{send}}$ (`send` + `rx`) × 40B + fixed — PEAK** | **`46.2313`** | **`96.2313`** |
| Phase 6 (`verify`) | `{g^h}` + $2 C_{\mathrm{node}}$ × 40B (co-located sorted Lists A & B for local merge) + fixed | `45.2612` | `95.2612` |

- **Exact integer per-processor peak RAM (Phase 5):** `82601255098152` bytes ($\le 2^{46.231229}\text{ B} \approx 75.125\text{ TiB}$), strictly **`< 281474976710656` bytes (`256 TiB` = $2^{48}$ B)** (`29.35%` of standard ARMv8.0-A 48-bit user VA!).
- **Exact integer total peak RAM across all $P = 2^{50}$ processors:** `93000745420093157549537230848` bytes ($\le 2^{96.231229}$ bytes).

**Limitations:**
1. **Physically unrealizable aggregate machine:** A cluster of $P = 2^{50}$ processors with total peak storage $\le 2^{96.231229}$ bytes ($\approx 9.300 \times 10^{28}$ bytes) cannot be constructed physically and would incur large physical area-time costs outside the instruction-sum parallel model of `classical-group-work-v2.json`. Both total storage (`memory_log2_bytes`) and per-processor storage (`< 2^48` B) are disclosed explicitly, and every local instruction, inter-node hop, BPC stage, radix-bucket stage, and barrier is charged strictly in native scalar ARMv8.0-A instructions summed over all processors.
2. **Scope of executable experiments:** Per `rules.md`, the Python tests in `evidence_recp.py` verify algebraic identities, `py_ecc` v8.0.0 FAPI-2 compatibility, 7×122-bit Proth-`2^85` Montgomery/Garner CRT7 1D convolution, 4D ($P = 16$-node) hypercube 2-swap 3-pass BPC half-hop direct 1D CRT7 NTT / cyclic shift / fixed-capacity 4-stage lockstep radix-bucket routing + local linear merge / 608B Batcher Bitonic Merge-Split / E-cube binary search, shared 72-word GT canonicalization, and end-to-end recovery at toy scale using deterministic seeded PRNGs. The production success probability and work bounds rest on the unconditional analytic proofs (Sections 4–6) and exact-integer ledger, not toy-to-production extrapolation.

---

## 8. Executable Verification (`evidence_recp.py`)

The declared experiment `verify_recp` (`evidence_recp.py`, stdlib-only inside the bounded Docker runner) independently checks all eight suites:
1. BLS12-381 `target-profile.json` constants, prime factorization of $r-1$, all `71,424` admissible divisors, headline $d$, exact order-$d$ generator $\omega_d$, and $p \bmod r \in \langle \omega_d \rangle$.
2. Pure-integer binary-squaring rational proof of $\epsilon_{\mathrm{cert}}(d)$, $E_{\mathrm{FP}}$ (including 192-bit truncation $E_{\mathrm{trunc}}$), bounded-sampler abort loss $P_{\mathrm{samp}}$, Markov duplicate-pair guard + self-contained 12th-moment 2-associated Stirling overflow bound $P_{\mathrm{route}}$, and $\Pr[\mathrm{success}] \ge 0.449978 > 0.39$.
3. All 7×122-bit Proth-`2^85` primes ($q_{\mathrm{lo64}} = 1$), deterministic Proth primality witnesses, order-$2^{85}$ roots, zero-overflow 2-limb Montgomery bound (`251 < 256` bits, 343 boundary pairs), `854.0`-bit CRT capacity (`> 8.598656`-bit headroom), executable 7-prime direct 1D linear and cyclic NTTs + Garner CRT7 vs exact mod-$p$ multiplication, and the Newton cyclic-wrap non-contamination identity.
4. Full literal $P = 2^{50}$-processor ARMv8.0-A 48-bit-VA hypercube ledger (exact integer inequality $T^4 \le 20000^4 \cdot 2^{377}$) and exact-integer certification of per-node peak RAM (`82601255098152 < 2^48` B, `<= 2^46.231229` B), total peak RAM (`<= 2^96.231229` B), and preprocessing (`<= 2^82.570044` units).
5. Production BLS12-381 FAPI-2 `py_ecc` v8.0.0 pairing sign and `FQ12` basis isomorphism interop on a non-basepoint challenge $Q = [7]Q_0 \neq Q_0$ (plus optional live `py_ecc` check when installed).
6. Toy BLS12 FAPI-2 (`recover-P`) end-to-end solver on `BLS12_u4` and `BLS12_u-5` with non-basepoint $Q = [b]Q_0 \neq Q_0$: multi-block cyclic streaming ($\ge 10$ live cyclic updates + $1 + X\widetilde{D}$ split check), $L = 56$ single-trial `verify_cap = 1`, negative control period-alias separation, edge cases ($z = 1 \implies P = \infty$, $\beta = 0$, $\delta = 0$), forced zero-denominator skip (`skipped_zero_denom >= 1`), forced `F(0)`-alias regression (`verify_cap = 1`), and forced cross-list alias cap-exhaustion (`verify_cap = 1` aborts; `verify_cap = 2` recovers exact $P$).
7. Shared 72-word MSB GT serialization, 12-pass 40B LSD radix sort + linear min-pair merge, and 288-pass 608B LSD radix sort + word-71-to-0 binary search alignment.
8. **Executable 4D ($P = 16$-node) Hypercube Suite (`hypercube_verify.py`):** Direct-edge-only **2-swap 3-pass BPC half-hop direct 1D CRT7 linear, cyclic, and fused NTT-domain `X`-shift NTTs** (`12 = 3*4` stages, exact `0.5 * dim * N` element-hops, exact stage-twiddle precombine budget check, zero 2D carry, bit-exact vs schoolbook mod $p$), congestion-free cyclic shift $+C \bmod 16$ and reflection $(U_0 - u) \bmod 16$, 12-wise degree-11 $\mathbb{F}_p$ polynomial hash + fixed-capacity padded 4-stage lockstep radix-bucket routing (with exact multiset conservation, prefix invariant, invalid-slot filtering, and forced tight-cap overflow abort regression) + strictly linear $O(|A_u|+|B_u|)$ local min-pair merge, deterministic 10-stage 608B Batcher Bitonic Merge-Split, and top-down E-cube binary search across the 16-node sorted 608B table.
