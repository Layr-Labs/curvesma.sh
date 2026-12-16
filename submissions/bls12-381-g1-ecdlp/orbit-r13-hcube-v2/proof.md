# Exploratory Mode A Single-Period (`L = 1`, Pure `indep4`) Cube-Root-Scale Multiplicative-Orbit Collisions on a 48D ARMv8.0-A Hypercube for `bls12-381-g1-ecdlp`

## 1. Claim Summary (`classical-group-work-v2`) & Work Function $W(n)$

This self-contained Exploratory Mode A submission establishes a total-work bound of **`93.350000`** $\mathbb{G}_1$-addition reference units ($C = 2{,}000$) for the full production `bls12-381-g1-ecdlp` ($\mathbb{G}_1$ discrete logarithm with auxiliary powers $A_1, \dots, A_n$, scoring parameter $n = 2^{20} = 1{,}048{,}576$) target using **pure independent 4-coin shifts (`indep4`)** and **only a single explicitly disclosed heuristic (H-FP)** — zero STNFS or smoothness heuristics, zero shared-step heuristic, zero Poisson heuristic, zero uncharged advice, and **zero non-native or augmented machine instructions**. The entire attack executes on a literal synchronous parallel machine of $P = 2^{48}$ identical standard scalar ARMv8.0-A 64-bit processors connected as a 48-dimensional binary hypercube, where every processor uses strictly $< 2^{48}$ bytes (`164.752 TiB < 256 TiB`, `64.36%` of standard ARMv8.0-A 48-bit user virtual address space) and every memory access, neighbor transfer, and synchronization step uses only literal scalar ARMv8.0-A instructions (`ldr`, `str`, `ldp`, `stp`, `stlr`, `ldar`, `dmb ish`, integer ALU/branchless `csel`), summed over all $P = 2^{48}$ processors per `classical-group-work-v2.json` (`"parallel_computation": "Sum all processors' work, including coordination; elapsed time does not define the score"`). All analytical scalar ARMv8.0-A kernel derivations are presented line-by-line in Sections 5–6 below (this document is 100% self-contained).

**Total Work Function $W(n)$, Valid $n$ Range, and Applicability Conditions:**
- **Valid $n$ range:** Every integer $1 \le n < r$ (in particular, the scoring length $n = 2^{20} = 1{,}048{,}576$).
- **Number-theoretic conditions on $n$:** None. The algorithm relies solely on the fixed public BLS12-381 prime subgroup order $r$ admitting the divisor $d = 294415511793552601402368 \mid (r - 1)$ divisible by $\operatorname{ord}_r(p) = 12$; no divisibility condition between $n$ and $r - 1$ is required.
- **Subset access (`auxiliary_inputs.access`):** The algorithm reads only `n`, `T`, and `A[0] = A_1` (confirming strict integer `1 <= n < r`, `T == A[0]`, and $T \in \mathbb{G}_1 \setminus \{\infty\}$) and does not read or validate $A_2, \dots, A_n$, as explicitly permitted by `target-profile.json` (*"the attack may use a subset and need not read or validate the whole sequence"*). Although $A_{2^{20}} = [s^{2^{20}}]P_0$ places $u = s^{2^{20}}$ inside the index-$2^{20}$ multiplicative subgroup of $\mathbb{F}_r^\times$, fast rational-series Gaussian-period batch evaluation requires additive arithmetic progressions $a + i\beta$ (which leave that subgroup under addition, whereas multiplicative progressions distribute uniformly over cosets canceling the index $2^{20}$); working directly from $T = A_1 = [s]P_0$ preserves constant work $W(n) = W_0$ for all $1 \le n < r$.
- **Exact work function $W(n)$:** Constant over all valid integers $1 \le n < r$,
  $$W(n) = W_0 := \frac{21{,}956{,}739{,}133{,}253{,}850{,}378{,}014{,}892{,}724{,}520}{2{,}000} \approx 2^{93.148650} \le 2^{93.350000}\;\text{G1-addition units},$$
  giving published score bound $\log_2 W(1{,}048{,}576) \le \mathbf{93.350000}$ (`+0.201350` bits / `+15.0%` global reserve on top of `+11.7%`–`+100%` per-kernel margins).

**Single Disclosed Exploratory Heuristic (H-FP — Exact Coset-Collision Cap $K_{\mathrm{coll}} \le 2^{150}$):** This submission operates with a single randomized Gaussian period $L = 1$ ($F(a) = T(u_1 a)$) under **one explicitly disclosed heuristic (H-FP)** formulated precisely in terms of the fixed coset-period map $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$. Let $n_{\mathrm{cos}} := (r - 1)/d \approx 2^{176.89}$ be the number of nontrivial cosets of $H$ in $\mathbb{F}_r^\times$, and let $K_{\mathrm{coll}}$ be the exact number of unordered distinct coset pairs $\{C_1, C_2\}$ with $\bar{T}(C_1) = \bar{T}(C_2)$. At BLS12-381 scale ($p \approx 2^{381} \gg n_{\mathrm{cos}}^2 \approx 2^{353.79}$), the random-map birthday expectation is $\binom{n_{\mathrm{cos}}}{2}/p \approx 2^{-27.91} \ll 1$ (predicting global injectivity $K_{\mathrm{coll}} = 0$). **Heuristic H-FP** assumes only the strictly weaker density cap $K_{\mathrm{coll}} \le 2^{150}$ (over $2^{177.9}\times$ above random expectation, without requiring $K_{\mathrm{coll}} = 0$). Conditioned on H-FP, every remaining probability term — exact pairwise-independent Bonferroni/second-moment witness collision $\Phi(0.55) = 0.398750$ (**zero Poisson heuristic**, **zero shared-step heuristic**), zero-denominator loss, bounded exact rejection sampling ($R_{\max} = 64$), 2-stage $P_{192}$ hash collisions, and the 8th-moment 48D radix-bucket overflow proof — is **100% unconditional in exact rational arithmetic**.

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound on $\log_2 W(2^{20})$) | `93.350000` | Strict upper bound over computed `93.148650` (`+0.201350` bits / `+15.0%` global reserve on top of `+11.7%`–`+100%` kernel margins) |
| `time_unit` | `target-group-operations` | Fixed $C = 2{,}000$ scalar AArch64 instructions per batched incomplete affine $\mathbb{G}_1$ addition |
| `memory_log2_bytes` | `95.364154` | Upward-rounded supplementary exact-integer 6-phase total peak RAM (`<= 2^47.364154` B/node `< 2^48` B); physically unrealizable |
| `preprocessing_log2` | `85.042121` | Upward-rounded upper bound included inside `time_log2` (canonical `{g^h}` table + coordination/twiddles/Win8 tables + setup) |
| `success_probability` | `0.398718` | Exact rational lower bound **conditional on H-FP** (`0.39871872... >= 0.39`) over uniform $s \in \{1,\dots,r-1\}$ and fresh coins |
| `nonuniform_advice_log2_bytes` | `0.000000` | Zero uncharged advice (`log2(max(1, 0)) = 0`); all parameters constructed online from $(p, r)$ |

All work is single-target and cold-start (no amortization across targets).

---

## 2. Exact `bls12-381-g1-ecdlp` Reduction and Edge-Case Handling

Let $(p, r, u_{\mathrm{bls}}, P_0, Q_0)$ be the public BLS12-381 parameters from `target-profile.json`:
- $p = \texttt{0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab}$ (381-bit prime),
- $r = \texttt{0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001}$ (255-bit prime),
- $u_{\mathrm{bls}} = -\texttt{0xd201000000010000}$,
- $E_1: y^2 = x^3 + 4$ over $\mathbb{F}_p$, $\mathbb{G}_1 = \langle P_0 \rangle$ of order $r$,
- $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 + 1)$ and $E_2: y^2 = x^3 + 4(1 + u)$, $\mathbb{G}_2 = \langle Q_0 \rangle$ of order $r$,
- $e(P, Q) := \texttt{py\_ecc.optimized\_bls12\_381.pairing}(Q, P, \texttt{final\_exponentiate=True})$ (pinned `py_ecc` v8.0.0, taking $\mathbb{G}_2$ first, using positive loop count $|u_{\mathrm{bls}}| = \texttt{0xd201000000010000}$ without an extra sign inversion).

Given challenge $(n, A, T)$ on Processor `0`:
1. **Input validation (subset access):** Verify strict integer $1 \le n < r$ (rejecting non-integers, booleans, $n \le 0$, or $n \ge r$), canonically decode $T$ and $A[0] = A_1$, verify $T = A_1$, $T \neq \infty$, $T \in E_1(\mathbb{F}_p)$, and $[r]T = \infty$. Reject immediately if any check fails. Do not read or touch $A_2, \dots, A_n$.
2. **Reduction to $\mathbb{G}_T$-DLP:** Compute $g := e(P_0, Q_0) \in \mathbb{G}_T$ and $z := e(T, Q_0) \in \mathbb{G}_T$ cold-start online. Because $P_0 \in \mathbb{G}_1 \setminus \{\infty\}$, $Q_0 \in \mathbb{G}_2 \setminus \{\infty\}$, $r$ is prime, and $e$ is bilinear and non-degenerate, $g$ is a primitive $r$-th root of unity in $\mathbb{G}_T = \mu_r \subset \mathbb{F}_{p^{12}}^\times$, and for the unique challenge scalar $s \in \{1, \dots, r-1\}$ satisfying $T = [s]P_0$, we have $z = e([s]P_0, Q_0) = g^s \neq 1$.
3. **Recovery and verification:** Broadcast setup parameters from Processor `0` across all $P = 2^{48}$ processors via a 48-stage hypercube broadcast tree, solve $g^s = z$ in $\mathbb{G}_T$ using the distributed algorithm below, verify $1 \le s < r$ and $[s]P_0 = T$ directly in $\mathbb{G}_1$ on Processor `0`, and canonically encode $s$ as 64 lowercase hexadecimal characters (`0`–`9`, `a`–`f`).

---

## 3. Algorithm Specification

### 3.1 Multiplicative Subgroup $H$ and Frobenius Descent (Lemma 1)

For BLS12-381, the prime factorization of $r - 1$ is
$$r - 1 = 2^{32} \cdot 3 \cdot 11 \cdot 19 \cdot 10177 \cdot 125527 \cdot 859267 \cdot 906349^2 \cdot 2508409 \cdot 2529403 \cdot 52437899 \cdot 254760293^2,$$
which admits `71,424` distinct divisors $d \mid (r-1)$ divisible by $f := \operatorname{ord}_r(p) = 12$. We fix the concrete verified operating point (single-check rule `verify_cap = 1`):
- $L = 1$ (Exploratory Mode A single randomized Gaussian period $F(a) = T(u_1 a)$, pure `indep4`),
- $d = 294415511793552601402368 = 2^{10} \cdot 3 \cdot 11 \cdot 19 \cdot 10177 \cdot 859267 \cdot 52437899$ ($\log_2 d = 77.962200$),
- $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x32bcd454e26328e9bf6024caf3c404b283c48e6c8014e63fdea97e5e7580619e}$ (exact order $d$),
- $D_{\mathrm{eff}} = d = 294415511793552601402368$ ($\log_2 D_{\mathrm{eff}} = 77.962200$), block size $B = 2^{78}$, multi-chunk overlap-add streaming parameters $\mathrm{os} = 8$ (chunk $S_1 = 7B$, ring length $8B = 2^{81} \le 2^{85}$) and $c = 8$ cached inverse chunks ($S_{\mathrm{tot}} = 8 S_1 = 56 B$ outputs per outer block),
- $M = 312979045188660245138525344$ ($\log_2 M = 88.016197$), split into $M_+ = M_- = M/2$ ($K_{\mathrm{outer},+} = K_{\mathrm{outer},-} = 10$ outer blocks = $20$ outer blocks and $K_{\mathrm{inner}} = 148$ inner chunks per list, with $18$ Step-2 wraps per list),
- bounded rejection retry cap $R_{\max} = 64$ per sample, stopping limit `verify_cap = 1`.

Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ have order $d$. Because $12 \mid d$ and $\operatorname{ord}_r(p) = 12$, $\langle p \bmod r \rangle \le H$. For any $a \in \mathbb{F}_r$, define $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$, and for $u_1 \sim \operatorname{Unif}(\mathbb{F}_r^\times)$ define $F(a) := T(u_1 a)$.

**Lemma 1 (Frobenius Descent).** For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:
1. $T(a) \in \mathbb{F}_p$, $F(a) \in \mathbb{F}_p$, and $F(h' a) = F(a)$.
2. Setting $D_{\mathrm{eff}} = d$, the formal power series
   $$S_{a,\beta}(X) := \sum_{i \ge 0} F(a + i\beta) X^i = \sum_{h \in H} \frac{g^{u_1 h a}}{1 - g^{u_1 h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
   has unreduced polynomials $N_{a,\beta}, D_\beta \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{h \in H}(1 - g^{u_1 h \beta} X)$, $\deg D_\beta = d$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < d$.

*Proof.* Reindexing $h \mapsto h'h$ gives $T(h'a) = T(a)$, and $p \bmod r \in H$ gives $T(a)^p = T(pa) = T(a) \in \mathbb{F}_p$. Partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ yields a degree-12 orbit leaf with $U_{h_0} = g^{u_1 h_0 a}$ and $V_{h_0} = g^{u_1 h_0 \beta}$. **Algebraic Trace-Newton Leaf Evaluation (16 $\mathbb{F}_{p^{12}}$ muls, 0 Frobenius calls):** In the tower basis $\mathbb{F}_{p^{12}} = \mathbb{F}_p[u]/(u^2+1)[v]/(v^3-\xi)[w]/(w^2-v)$, $\operatorname{Tr}_{\mathbb{F}_{p^{12}}/\mathbb{F}_p}(z) = 12 z_0 \bmod p$. Since $V \in \mathbb{G}_T$ satisfies $V^{p^6} = V^{-1}$, $D_O(X)$ is palindromic: computing $V^1, \dots, V^6$ (`5` $\mathbb{F}_{p^{12}}$ muls) gives $S_k = 12(V^k)_0 \bmod p$, Newton's identities $k D[k] = -\sum_{j=1}^k D[k-j] S_j \bmod p$ recover $D[1..6]$ (`27` $\mathbb{F}_p$ muls), and mirroring yields all 13 coefficients. Computing $U, U V, \dots, U V^{11}$ (`11` $\mathbb{F}_{p^{12}}$ muls) gives $T_k = 12(U V^k)_0 \bmod p$, and $N_O(X) = (D_O(X) \sum_{k=0}^{11} T_k X^k) \bmod X^{12}$ (`78` $\mathbb{F}_p$ muls + `12` weight-mul slots + `18` trace scalings + `27` Newton = `135` $\mathbb{F}_p$ muls alongside `16` $\mathbb{F}_{p^{12}}$ muls, verified bit-exact against naive expansion in `solver_e2e_pot.py`). For $a = s + \alpha$, $U_{h_0} = (z g^\alpha)^{u_1 h_0}$ uses Fixed-Base Win8 directly without knowing $s$. $\square$

### 3.2 Fast Batch Evaluation via Constant-1 Split, Newton Inversion, and Multi-Chunk Overlap-Add Streaming

Sample $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ independently of $u_1$ (**pure `indep4`**). If any bounded sampler aborts or $\beta\delta = 0$, abort and return $\bot$. Otherwise evaluate two lists of length $M = M_+ + M_-$ over signed indices $i, j \in \{-M_-, \dots, M_+ - 1\}$:
$$A_i = F(s + \alpha + i\beta), \qquad B_j = F(\gamma + j\delta).$$
Both lists are computed via four algebraic steps in $\mathbb{F}_p[X]$:
1. **Constant-1 Split Subproduct Tree:** Represent every node denominator as $D(X) = 1 + X \widetilde{D}(X)$ ($\deg \widetilde{D} = m - 1$). Merging $(N_1, \widetilde{D}_1)$ and $(N_2, \widetilde{D}_2)$ of length $\le m$ computes $\widetilde{D}_1 \widetilde{D}_2$ and $N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1$ inside a length-$N_{\mathrm{grid}} = 2 \cdot 2^{\lceil \log_2 m \rceil}$ linear 1D NTT, multiplying pointwise by $\omega_{N_{\mathrm{grid}}}^{k(u,j)}$ in the permuted BPC NTT domain prior to INTT to deliver $X \widetilde{D}_1 \widetilde{D}_2$ and $X(N_1 \widetilde{D}_2 + N_2 \widetilde{D}_1)$ directly in natural cyclic striping (**zero distributed shift hops**), followed by 100% local $\mathbb{F}_p$-additions.
2. **Newton Inversion $I_0 = D(X)^{-1} \bmod X^{S_1}$ & Chunk Extension ($S_1 = 7B$, $c = 8$):** Doubling $n \to 2n$ up to $S_1 = 7B$ computes $I_0 = D(X)^{-1} \bmod X^{S_1}$, followed by $7$ exact $1/D$ streaming steps producing $I_1, \dots, I_7$ of $D(X)^{-1} \bmod X^{56 B}$. All $c = 8$ chunks $\widehat{I}_0, \dots, \widehat{I}_7$ (length $8B = 2^{81}$) and $\widehat{D}$ (length $2B = 2^{79}$) are transformed once and cached across both positive and negative palindromic halves.
3. **Two-Sided Palindromic Extraction:** Since $d$ is even, $-1 \in H$, so $D(X)$ is palindromic and
   $$\frac{-\operatorname{rev}_{D_{\mathrm{eff}}-1}(N_{a,\beta})(X)}{D_\beta(X)} = \sum_{k \ge 1} F(a - k\beta) X^{k-1}$$
   extracts the $M_-$ negative-step values $i = -1, \dots, -M_-$ (congestion-free 96-hop reflection charged in full).
4. **Multi-Chunk Overlap-Add 1D Streaming ($\mathrm{os} = 8, c = 8$, 0-Hop Local Overlap-Add):** Each outer block produces $S_{\mathrm{tot}} = 8 S_1 = 56 B$ exact outputs using **1** forward length-$8B$ NTT $\widehat{R}_t$, up to `8` inverse length-$8B$ NTTs with 100%-local residue-domain overlap-add (`0` hops since $P = 2^{48} \mid B$ and $P \mid S_1$; `> 13.59` bits CRT7 headroom!) and **1** Direct Explicit CRT7 per output, plus **1** length-$2B$ Step-2 wrap per `56B` outputs (`20` outer blocks / `148` inner chunks / `18` wraps per list).

### 3.3 Distributed Canonical `{g^h}` Table, 2-Stage 8-Wise $P_{192}$ Hash, 48D Radix-Bucket Routing, and Recovery

1. **Canonical `{g^h}` Table (Phase 1):** Partition the $d/12$ Frobenius-orbit representatives evenly across all $P = 2^{48}$ processors ($n_{\mathrm{tbl}, u} = \lceil (d/12)/2^{48} \rceil = 87{,}164{,}502$ records/node). Each processor computes its powers via Fixed-Base Win8 on $g$, runs 288-pass local 16-bit LSD radix sort, and merges globally via `1,176`-stage 48D Hypercube Batcher Bitonic Merge-Split.
2. **2-Stage 8-Wise $P_{192}$ Hash, 40-Byte Record Packing, and 48-Stage Lockstep Radix-Bucket Routing (Phases 4–5):** Construct online $P_{192} = (2^{64} - 63)\cdot 2^{128} + 1$ (Proth witness $g = 3$). Sample $(a_0, a_1, a_2, c_0, \dots, c_7) \sim \operatorname{Unif}(\mathbb{F}_{P_{192}}^{11})$ via bounded exact rejection sampling ($R_{\max} = 64$) and compute $h(y) = (a_0 y_0 + a_1 y_1 + a_2 y_2) \bmod P_{192}$ and $K(y) = \sum_{m=0}^7 c_m h(y)^m \bmod P_{192}$. Each 40-byte record carries all 192 bits of $K(y)$ (`3` words, with low 48 destination bits `dest = K mod 2^48` directly inside the 40-byte record!) + 128-bit tagged signed index (`2` words). On List $B$, for striped chunk offset $k = r \cdot 2^{48} + u$, processor $u$ tracks $b_{r,u} = (\gamma + k\delta) \bmod r$ on the positive half ($j = k \ge 0$) and $b_{r,u} = (\gamma - (k + 1)\delta) \bmod r$ on the negative half ($j = -(k + 1) < 0$) locally and clears the valid flag on $b_j = 0$. Every processor starts with $m_{\mathrm{pad}} = 1{,}111{,}924{,}935{,}020$ records per list and runs **48 synchronous fixed-length lockstep routing stages** with strict capacities $C_{\mathrm{node}} = \lceil 1.01 m_{\mathrm{pad}} \rceil = 1{,}123{,}044{,}184{,}371$ and $C_{\mathrm{send}} = \lceil 0.51 m_{\mathrm{pad}} \rceil = 567{,}081{,}716{,}861$ (routing abort probability $< 5.51 \times 10^{-8}$).
3. **8-Pass 18-Bit Local LSD Radix Sort, Linear Merge, and Variable-Base Candidate Verification (`verify_cap = 1`, Phase 6):** On each processor $u$, **8 passes of 100% local 18-bit LSD radix sort** (`8 × 18 = 144 == 192 - 48` remaining key bits; `2^{18} × 8 B = 2.0 MiB` histogram fitting inside the `32 MiB` fixed local RAM budget alongside the `22.5 MiB` Win8 tables, executably verified in `crt7_proth122.py`) sort the remaining 144 bits, followed by a strictly linear $O(|A_u| + |B_u|)$ local two-pointer min-pair merge scan and 48-stage global min-reduction tree delivering `(i*, j*)` to Processor `0`. Processor `0` computes $W = (z g^{\alpha + i^*\beta})^{b_{j^*}^{-1} \bmod r}$ using **plain variable-base 255-bit binary exponentiation (`ir_gt_exp_var = 11,750,000` Ir)**, executes a $\le 49$-probe top-down E-cube binary search + $\le 27$ local probes, recovers $h = h_c p^{-t_W} \bmod r$ and $s_{\mathrm{rec}} = (h b_{j^*} - \alpha - i^*\beta) \bmod r$, verifies $1 \le s_{\mathrm{rec}} < r$ and $[s_{\mathrm{rec}}]P_0 = T$ in $\mathbb{G}_1$, and returns canonical 64-lowercase-hex $s_{\mathrm{rec}}$.

---

## 4. Exploratory Mode A Probability Analysis (Single Disclosed Heuristic H-FP)

**Theorem 2 (Unconditional Cyclotomic Norm Bound — Baseline Context).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right) \approx 0.103706.$$

*Proof.* Let $\zeta = e^{2\pi i / r}$, $K = \mathbb{Q}(\zeta)$, and $\mathcal{O}_K = \mathbb{Z}[\zeta]$. Set $C := \sum_{h \in H} \zeta^{ah} - \sum_{h \in H} \zeta^{bh} \in \mathcal{O}_K \setminus \{0\}$, so $|\operatorname{N}_{K/\mathbb{Q}}(C)| \ge 1$. Under $\sigma_u: \zeta \mapsto \zeta^u$ ($u \in \mathbb{F}_r^\times$), $C_0 = 0$ and Parseval gives $\sum_{u=1}^{r-1} |C_u|^2 = 2dr$, so AM-GM yields $|\operatorname{N}_{K/\mathbb{Q}}(C)| \le (2dr/(r-1))^{(r-1)/2}$. For $\mathfrak{p} = \ker(\mathcal{O}_K \to \mathbb{F}_{p^{12}},\, \zeta \mapsto g)$ and $\mathcal{B} = \{u \in \mathbb{F}_r^\times : T(ua) = T(ub)\}$, $\operatorname{N}_{K/\mathbb{Q}}(C) \in \mathfrak{p}^{|\mathcal{B}|}$; since $p \neq r$ is unramified in $K$, $p^{|\mathcal{B}|} \mid \operatorname{N}_{K/\mathbb{Q}}(C)$, yielding $q_{a,b} = |\mathcal{B}|/(r-1) \le \epsilon(d)$. $\square$

### 4.1 Exact Coset-Collision Formulation and Single Disclosed Heuristic (H-FP)

Let $n_{\mathrm{cos}} := (r - 1)/d$ ($\log_2 n_{\mathrm{cos}} = 176.894890$) and let $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$ be the fixed coset-period map $\bar{T}(aH) = T(a)$ with exact colliding unordered coset-pair count
$$K_{\mathrm{coll}} := \#\bigl\{\{C_1, C_2\} \subset \mathbb{F}_r^\times / H : C_1 \neq C_2,\; \bar{T}(C_1) = \bar{T}(C_2)\bigr\}.$$
Because $T$ is $H$-invariant, random $u_1 \in \mathbb{F}_r^\times$ only permutes $\bar{T}$ (so fixed-pair $\Pr_{u_1} \in \frac{1}{n_{\mathrm{cos}}}\mathbb{Z}$). Averaging over the **algorithm's independent uniform shifts $(\alpha, \gamma) \sim \operatorname{Unif}(\mathbb{F}_r^2)$** gives the **exact unconditional identity** for every cross-list pair $(i, j)$: since $(a_i, b_j) = (s + \alpha + i\beta,\, \gamma + j\delta)$ is exact uniform on $\mathbb{F}_r^2$,
$$\mathbb{E}\bigl[\mathrm{FP}_{\mathrm{period}}\bigr] = M^2 \cdot \frac{2 d^2 K_{\mathrm{coll}}}{r^2} = M^2 \cdot \frac{2 K_{\mathrm{coll}}}{n_{\mathrm{cos}}^2}\left(1 - \frac{1}{r}\right)^2 < M^2 \cdot \frac{2 K_{\mathrm{coll}}}{n_{\mathrm{cos}}^2},$$
and identically within each list (over $(\alpha, \beta) \sim \operatorname{Unif}(\mathbb{F}_r \times \mathbb{F}_r^\times)$), distinct indices have cross-coset collision probability $\frac{2 d^2 K_{\mathrm{coll}}}{r(r-1)} < \frac{2 K_{\mathrm{coll}}}{n_{\mathrm{cos}}^2}$.

**Single Disclosed Exploratory Heuristic (H-FP — Production Coset-Collision Cap $K_{\mathrm{coll}} \le 2^{150}$):**
1. **Algebraic Context:** Over $\mathbb{C}$, $\eta_a = \eta_b \iff aH = bH$ because $\{\zeta_r^1, \dots, \zeta_r^{r-1}\}$ is a $\mathbb{Z}$-basis of $\mathcal{O}_{\mathbb{Q}(\zeta_r)}$, so $\Delta(P_H) \neq 0$ and every collision in $\mathbb{F}_p$ is a modular-reduction coincidence $p \mid (\eta_a - \eta_b)$ (this clarifies the source of modular collisions without establishing modular separation). Moreover, the field automorphisms $\operatorname{Gal}(\mathbb{F}_{p^{12}}/\mathbb{F}_p) = \langle \phi_p \rangle$ ($a \mapsto pa \in aH$, which includes inversion $a \mapsto -a = p^6 a \in aH$) already lie inside $H$, leaving zero residual field-automorphism symmetries on $\mathbb{F}_r^\times / H$.
2. **Production Density Cap ($K_{\mathrm{coll}} \le 2^{150}$):** At production BLS12-381 scale ($n_{\mathrm{cos}} \approx 2^{176.89}$, $p \approx 2^{381} \gg n_{\mathrm{cos}}^2 \approx 2^{353.79}$), the random-map birthday expectation is $\binom{n_{\mathrm{cos}}}{2}/p \approx 2^{-27.910893} \ll 1$ (predicting global injectivity $K_{\mathrm{coll}} = 0$). **Heuristic H-FP** assumes only the vastly weaker cap $K_{\mathrm{coll}} \le K_{\max} := 2^{150}$ (over $2^{177.9}\times$ above random expectation, without requiring $K_{\mathrm{coll}} = 0$), yielding $\mathbb{E}[\mathrm{FP}_{\mathrm{period}}] \le M^2 (2 K_{\max}/n_{\mathrm{cos}}^2) \approx 8.815 \times 10^{-9}$, over `3,500x` smaller than the unconditional 2-stage $P_{192}$ hash false-positive bound $E_{\mathrm{trunc}} = 2 M^2 / P_{192} \approx 3.121 \times 10^{-5}$.
3. **3-Tier Multi-Regime Empirical Calibration (`evidence_pot.py`):**
   - **Tier 1 — 12-Row Birthday-Regime Collision Calibration ($p \in [3571, 12899], n_{\mathrm{cos}} \in [77, 309]$):** Directly in the regime where collisions occur ($\binom{n_{\mathrm{cos}}}{2}/p \in [0.38, 13.33]$), exhaustive enumeration across 7 $k = 12$ prime pairs observes **`49` total colliding coset pairs vs `55.72` predicted by $\sum \binom{n_{\mathrm{cos}}}{2}/p$ (ratio `0.879`, within $0.9\sigma$ of `1.000`)**.
   - **Tier 2 — Sparse-Regime BLS12 Scaling Ladder (`10b -> 13b -> 34b` $p$):** Exhaustive censuses on `BLS12_u4` ($p = 727$: `1` collision at $n_{\mathrm{cos}} = 20$ vs `0.2613` expected, discrete density $1/190$; `0` on the other 3 divisors) and `BLS12_u-5` ($p = 7,207$: `0` collisions on all 4 divisors), plus **`BLS12_u-56` (`34`-bit $p = 10,647,363,907, r = 9,831,361, d \in \{12, 60, 240 \approx r^{0.34}\}$):** `200/200` distinct cosets per divisor along $\alpha + i\beta$, `0` collisions, $\chi^2_{16} \in \{7.04, 9.44, 18.24\}$.
   - **Tier 3 — Actual Production BLS12-381 (`381`-bit $p$, `255`-bit $r$) Progression & Uniformity Suite on $g = e(P_0, Q_0)$:** Evaluating $T(a) = \sum_{h \in H_d} g^{a h} \in \mathbb{F}_p$ directly on production BLS12-381 for 4 verified admissible production divisors $d \in \{12, 24, 48, 132\}$ (`12 | d | r-1` asserted explicitly; `128` distinct cosets each along $\alpha + i\beta$, `512` real 381-bit periods) yields **`0` collisions**, $\chi^2_{16} \in \{20.25, 15.50, 14.50, 18.75\}$, and mean $T(a)/p \in \{0.5104, 0.5004, 0.5081, 0.4713\}$.
   - **Live `L = 1, verify_cap = 1` Toy G1-ECDLP Recoveries:** `6/6` seeded trials on `BLS12_u-5` ($d = 24$, reading only `A[0] = T`) recovered exact 64-lowercase-hex scalar $s$ satisfying $[s]P_0 = T$ with `0` false-positive rejections.
- **Explicit Limitation:** These multi-regime calibrations provide exploratory support for the random-map model on $\bar{T}$, not a proof or direct measurement of $K_{\mathrm{coll}}$ at production $d \approx 2^{77.96}, n_{\mathrm{cos}} \approx 2^{176.89}$. The reported `success_probability = 0.398718` is explicitly **conditional on Heuristic H-FP ($K_{\mathrm{coll}} \le 2^{150}$)**.

### 4.2 Unconditional Exact-Rational Bounds for All Remaining Probability Terms

1. **Bounded Exact Rejection Sampling ($R_{\max} = 64$, `16` draws):** Sampling $u_1 \in \mathbb{F}_r^\times$ (`1`), $(\alpha, \beta, \gamma, \delta) \in \mathbb{F}_r^4$ (`4`), and $(a_0..a_2, c_0..c_7) \in \mathbb{F}_{P_{192}}^{11}$ (`11`) gives $P_{\mathrm{samp}} \le \rho_u^{64} + 4 \rho_r^{64} + 11 \rho_{192}^{64} < 1.18 \times 10^{-65}$ (`<= 1,024` worst-case compares).
2. **Pairwise-Independent Witness Collision Bound (Pure `indep4`, Zero Poisson Heuristic):** For $(\alpha, \beta, \gamma, \delta) \sim \operatorname{Unif}(\mathbb{F}_r^4)$ and any challenge $z = g^s \neq 1$, $\lambda = d M^2 / r = 0.550000$. Distinct witness triples $(i, j, h)$ yield nonproportional linear equations in the four independently uniform shifts, giving exact second moment $\mathbb{E}[W(W-1)] \le \lambda^2 - \lambda/r$ unconditionally:
   $$\Pr[W \ge 1] \ge \Phi(\lambda) := \max\!\left(\lambda - \frac{\lambda^2}{2} + \frac{\lambda}{2r},\; \frac{\lambda}{1 + \lambda - 1/r}\right) = \mathbf{0.398750}, \qquad \Pr[\mathcal{Z}] \le \frac{2M + 2}{r} < 1.20 \times 10^{-50}.$$
3. **2-Stage 8-Wise $P_{192}$ Hash & Self-Contained 8th-Moment 48D Radix-Bucket Overflow Proof:**
   - **Hash collisions:** 2-universal compression + degree-7 Horner mod $P_{192}$ gives $E_{\mathrm{trunc}} = 2 M^2 / P_{192} \approx 3.121 \times 10^{-5}$.
   - **Duplicate-$h$ Markov guard:** Conditioned on H-FP, $\mathbb{E}[N_{\mathrm{dup},h}] \le M(M - 1)(d/r + 2 K_{\max}/n_{\mathrm{cos}}^2 + 1/P_{192}) < 0.5501$, so Markov with $T_{\mathrm{dup}} = 10^7$ gives $\Pr[N_{\mathrm{dup},h} \ge T_{\mathrm{dup}}] < 5.501 \times 10^{-8}$.
   - **8th-moment overflow bound:** For the remaining distinct $h$-values, exact 8-wise independence kills multiplicity-1 terms in $\mathbb{E}[(X - \mu)^8]$, leaving $S_2(8, 1..4) = [1, 119, 490, 105]$; union-bounding over both lists, all $2^{48}$ nodes, `49` node-occupancy checkpoints, and `48` send stages with $C_{\mathrm{node}} = \lceil 1.01 m_{\mathrm{pad}} \rceil, C_{\mathrm{send}} = \lceil 0.51 m_{\mathrm{pad}} \rceil$ gives exact rational $P_{\mathrm{ovf}} < 2.040 \times 10^{-14}$ and $P_{\mathrm{route}} < 5.501 \times 10^{-8}$.
4. **Combined Mode A Success Probability Conditional on H-FP (`ledger_pot.py`):**
   $$\Pr[\mathrm{success} \mid \text{H-FP}] \ge \Phi(0.55) - \frac{2M + 2}{r} - E_{\mathrm{FP,H}} - P_{\mathrm{samp}} - P_{\mathrm{route}} \ge \mathbf{0.39871872} > \mathbf{0.398718} > 0.39.$$

---

## 5. Exact 7×122-Bit Proth-`2^85` Radix-4 Lazy NTT, Direct Explicit CRT7, and 48D BPC Routing

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{78}$ have integer coefficients strictly bounded by $2 B (p - 1)^2 < 2^{840.401344}$. Across our **7 certified 122-bit Proth primes** $q_j = c_j \cdot 2^{85} + 1 < 2^{122}$ ($c_j \in \{137438953469, 137438953383, 137438953371, 137438953265, 137438953251, 137438953131, 137438953089\}$, deterministic Proth witnesses $g_j \in \{3, 5, 5, 3, 5, 5, 13\}$), $Q = \prod_{j=1}^7 q_j$ provides **`854.000000`-bit CRT capacity (`> 13.598656` bits of headroom**, $X/Q < 1/12{,}400$) and direct 1D NTTs up to length $2^{85}$ (covering ring $8B = 2^{81}$ and wrap $2B = 2^{79}$).

### 5.1 Line-by-Line Scalar ARMv8.0-A Derivations of Core Multi-Limb Arithmetic Kernels

1. **Lazy `[0, 8q) × [0, q) → [0, 1.125q)` 2-Limb Proth-`2^85` Montgomery Mul (`28` Literal Scalar Insns):**
   With $q_j = q_1 2^{64} + 1 < 2^{122}$ ($-q_j^{-1} \bmod 2^{64} = -1$, $R = 2^{128}$): `2×2`-limb schoolbook product (`14` insns) + Step-1 Proth reduction (`7` insns) + Step-2 Proth reduction (`7` insns) = **`28` literal insns** (zero final conditional subtraction). Exact overflow bound: $a b + (2^{128} - 1) q_j < 8 q_j^2 + 2^{128} q_j < 2^{251} < 2^{256}$ (`max_mont_inter_bits = 251`), output $t < 1.125 q_j < 2 q_j$ (verified across 343 exact + 196 lazy pairs in `crt7_proth122.py`).

2. **Radix-4 DIF Butterfly on `(x0, x1, x2, x3) in [0, 2q)^4` (`38.5` Literal → `43` Ir/r2-bfly, `+11.7%` Margin):**
   `t0 = x0 + x2` (`2`), `t1 = x1 + x3` (`2`), `t2 = x0 + 2q - x2` (`4`), `t3 = mont122_lazy(x1 + 2q - x3, j)` (`32`), `y0 = reduce_2q(t0 + t1)` (`10`, two branchless subtracts of `4q` and `2q`), `y1 = mont122_lazy(t0 + 4q - t1, w2)` (`32`), `y2 = mont122_lazy(t2 + t3, w1)` (`30`), `y3 = mont122_lazy(t2 + 2q - t3, w3)` (`32`), plus `4 ldp + 4 stp + 2 ctrl` (`10`) = **`154` literal insns for 4 Radix-2 butterflies = `38.5` literal insns/r2-bfly**, conservatively charged at **`ir_bfly_r4_equiv_122 = 43` Ir** (`+11.7%` margin; leftover odd R2 stage `44` literal -> **`ir_bfly_r2_122 = 54` Ir**, `+22.7%` margin).

3. **Forward $\mathbb{F}_p \to 7\times$ Proth-122 Montgomery Conversion (`fwd_modq7`: `509` Literal → `580` Ir, `+14.0%` Margin):**
   Split 6-limb $x \in [0, p)$ along 64-bit limb boundaries into three 128-bit chunks $C_0 = (x_1, x_0)$, $C_1 = (x_3, x_2)$, $C_2 = (x_5, x_4) < 2^{128}$ (`3 ldp`, zero shifts). For each prime $q_j$, with precomputed $W_{0,j} = R^2 \bmod q_j, W_{1,j} = R^3 \bmod q_j, W_{2,j} = R^4 \bmod q_j \in [0, q_j)$: `3` × `2×2`-limb products $C_k W_{k,j}$ (`42` insns) + 4-limb sum $S = \sum C_k W_{k,j} < 3 \cdot 2^{128} q_j$ (`8` insns) + **one** 2-step Proth-$2^{85}$ Montgomery reduction (`14` insns; $S + m q_j < 4 \cdot 2^{128} q_j < 2^{252} < 2^{256}$, output $t < 4 q_j$) + one branchless cond-sub of $2q_j$ (`4` insns -> strictly $[0, 2q_j)$ in Montgomery form) + `3 ldp` + `1 stp` = `72` insns/prime × `7` + `3 ldp` + `2` ctrl = **`509` literal scalar insns**, conservatively charged at **`ir_fwd_modq7 = 580` Ir** (`+14.0%` margin; executably verified in 64-bit limbs with ZERO `% q_j` in `crt7_proth122.py`).

4. **Direct Explicit CRT7 Reconstruction with Exact 2-Step CIOS Montgomery Reduction (`crt7_modp`: `497` Literal → `580` Ir, `+16.7%` Margin, Zero Garner Loop):**
   Fusing $(Q/q_j)^{-1} \bmod q_j$ into INTT scaling yields $u_j \in [0, q_j)$ with $\sum_{j=0}^6 u_j (Q/q_j) = k Q + X$ ($X/Q < 1/12{,}400$). Precompute 6-limb constants pre-scaled by $2^{128} \bmod p$: $C_j := ((Q/q_j)\cdot 2^{128}) \bmod p$, $M_k := ((-k Q)\cdot 2^{128}) \bmod p$, and $p' := -p^{-1} \bmod 2^{64} = \texttt{0x89f3fffcfffcfffd}$:
   - Exact 64-bit fixed-point quotient $k = (2^{32} + \sum_{j=0}^6 \lfloor ((u_j \gg 58)\lfloor 2^{182}/q_j \rfloor)/2^{60} \rfloor) \gg 64$ (`7 × 7 = 49` insns).
   - 8-limb accumulation $A = M_k + \sum_{j=0}^6 u_j C_j \equiv X \cdot 2^{128} \pmod p$ via `7` `2×6`-limb MACs (`336 + 6 = 342` insns), satisfying $0 \le A \le (p-1) + 7(2^{122}-1)(p-1) < 2^{125} p < 2^{128} p < 2^{512}$ (strictly 8 limbs).
   - Exact 2-step CIOS Montgomery reduction (`2 × 27 = 54` insns): Step 1 clears $A_0$ via $m_0 = (A_0 p') \bmod 2^{64}$, yielding 7-limb $A^{(1)} = (A + m_0 p)/2^{64} < (2^{64} + 1)p$; Step 2 clears $A^{(1)}_0$ via $m_1 = (A^{(1)}_0 p') \bmod 2^{64}$, yielding 6-limb $A^{(2)} = (A^{(1)} + m_1 p)/2^{64} < \frac{(2^{64}+1)p + (2^{64}-1)p}{2^{64}} = \mathbf{2p} < 2^{382} < 2^{384}$ (zero carry out!).
   - Single branchless conditional subtraction of $p$ (`6 subs/sbcs + 6 csel = 12` insns) $\to [0, p)$, plus `40` loads/stores/ctrl = **`497` literal scalar ARMv8.0-A instructions**, conservatively charged at **`ir_crt7_modp = 580` Ir** (`+16.7%` margin; executably verified in 64-bit limbs with ZERO `% BLS_P` and `0 <= A^{(2)} < 2p` asserted at every step in `crt7_proth122.py`).

5. **2-Stage 8-Wise $P_{192}$ Proth-$2^{128}$ Hash (`hash_p192`: `630` Literal → `720` Ir, `+14.3%`) & Local 40B Routing/Sort Kernels:**
   Since $P_{192} = (2^{64} - 63)2^{128} + 1$ has $(q_2, q_1, q_0) = (2^{64}-63, 0, 1)$, one 3-limb Montgomery mul executes `36` (`3×3` product) + `21` (3 Proth steps with $q_1 = 0$) + `6` cond-sub = `63` literal insns (`10 × 63 = 630 <= 720` Ir for 3 compress + 7 Horner). Native 48b-VA branchless 40B stay/send partition (`24 <= 32` Ir, `+33%`), compaction (`16 <= 24` Ir, `+50%`), 18-bit LSD radix counting+scatter pass (`32 <= 64` Ir, `2.0x`), and strictly linear local two-pointer min-pair merge scan (`30 <= 60` Ir, `2.0x`) all carry `33%–100%` margins.

### 5.2 Direct 1D 2-Swap 3-Pass BPC Half-Hop Distributed Hypercube NTT (48D, 100% Unpruned)

On the 48D hypercube (`half_d = 24` EVEN), large 1D transforms (`72 <= m <= 85`, covering $2B = 2^{79}$ and $8B = 2^{81}$) execute **3 100%-local Radix-4/2 passes** (Pass 1: $k_{\mathrm{loc}} = m - 48$ stages; Pass 2: `24 = 12` R4 + `0` R2 stages; Pass 3: `24 = 12` R4 + `0` R2 stages; exact `k_loc & 1` leftover R2 stages, **100% unpruned**) separated by **2 deterministic 24-stage half-array BPC bit-swaps** (`24.0` element-hops = `48` word-hops per NTT + `48 * 2 = 96` Ir/elem local BPC stride/bookkeeping overhead, zero bit-reversal, $\le 1.016 N_{\mathrm{loc}}$ precombined stage twiddles for $m \ge 79$ charged at `ir_ntt_elem_oh_122 = 60` Ir/elem and $\le 2 N_{\mathrm{loc}}$ for $72 \le m \le 78$ charged at `ir_ntt_elem_oh_122_mid = 90` Ir/elem). Rational tree merges fuse the $X$-shift pointwise via $\omega_N^{k(u',j')}$ in the BPC NTT domain (`ir_pw_ratmerge_122 = 215` Ir vs `185` literal insns, `+16.2%` margin, zero extra shift hops).

---

## 6. Literal $P = 2^{48}$-Processor ARMv8.0-A 48-Bit-VA Hypercube Cost Model & Complete Ledger

Under `classical-group-work-v2.json` and `COST_MODEL.md`, scalar AArch64 instruction bounds are summed across all $P = 2^{48}$ processors and normalized by $C = 2{,}000$ scalar instructions per batched incomplete affine BLS12-381 $\mathbb{G}_1$ addition (`6M` with $S = M, A = 0$). Internal $\mathbb{F}_{p^{12}}$ multiplications remain charged at `23,000` Ir (rounded up from pinned `blst_fp12_mul = 22,996` Ir).

### 6.1 Native ARMv8.0-A 48-Bit-VA Machine & Bulk `ldp/stp` Neighbor Interconnect

- **Processors & Local Addressing:** $P = 2^{48}$ standard scalar ARMv8.0-A processors. Peak per-node memory across all 6 phases is `181,146,944,865,080` B (`164.752 TiB` = `2^47.364154` B `< 2^48` B, `64.36%` of 48-bit user VA; zero `bank-select`, zero non-native instructions).
- **Bulk `ldp/stp` Lockstep Neighbor Windows (`2.504` Literal → `3` Ir/word, `+19.8%` Margin):** Each of the 48 hypercube edges is a `64 KiB` double-buffered shared-RAM window (`3.0 MiB`/node). In each `2,040`-word synchronous batch (`255` unrolled 8-word chunks), TX (`1.25`/w) + RX (`1.25`/w) + `stlr`/`ldar`/`dmb ish` sync/ack (`0.004`/w) = **`2.504` literal scalar insns/word**, conservatively charged at **`3` Ir/word** (`hop_122b = 6`, `hop_40b = 15`, `hop_64b = 24`, `hop_608b = 228`).
- **Unamortized Global Barriers (`25` Ir/word) & Per-Node Cold-Start Tables:** All `20,000` × 48D global barriers and the 48-stage `1,024`-word setup broadcast remain charged at **`ir_hop_barrier = 25` Ir/word**. Every processor builds its own 7-prime local twiddle table (`7 * 2^33 * 50` Ir/node) AND all **5 Fixed-Base Win8 $\mathbb{G}_T$ tables** (`g`, `z g^\alpha`, `g^\beta`, `g^\gamma`, `g^\delta`: `22.5 MiB`, alongside the `2.0 MiB` 18-bit radix histogram + `7.5 MiB` code/stack = `32 MiB` fixed local RAM; `938.4M` Ir/node charged at **`1,000,000,000` Ir/node** across all $2^{48}$ nodes in `coord_barriers_twid`).

### 6.2 Analytical Scalar AArch64 Kernel Bounds (Line-by-Line Derived, Native 48-Bit VA)

| Operation | Charged `Ir` | First-Principles Scalar ARMv8.0-A Derivation (Sections 5.1 & 6.1) |
| --- | ---: | --- |
| `hop_word` / `hop_barrier` | `3` / `25` | Bulk `ldp`/`stp` lockstep TX+RX (`2.504 <= 3` Ir/w, `+19.8%`); unamortized 1-word barrier/sync (`25` Ir/w) |
| `hop_122b` / `hop_40b` / `hop_608b` | `6` / `15` / `228` | Bulk `ldp`/`stp` lockstep transfers: $2 \times 3$, $5 \times 3$, and $76 \times 3$ Ir per node per hop |
| `bfly_r4_equiv_122` / `bfly_r2_122` | `43` / `54` | Radix-4 lazy `[0,2q)` Proth-122 (`154/4 = 38.5 <= 43`, `+11.7%`); leftover odd R2 (`44 <= 54`, `+22.7%`) |
| `ntt_elem_oh_122` / `_mid` | `60` / `90` | $m \ge 79$ or local: $\le 1.016 N_{\mathrm{loc}}$ precombined twiddles (`28.5 <= 30`) + scale/ctrl (`30`) = `60`; $72 \le m \le 78$: $\le 2 N_{\mathrm{loc}}$ (`56 <= 60`) + `30` = `90` |
| `bpc_stage_oh` | `2` | Local per-element half-array BPC index/stride bookkeeping (`2` Ir/elem/stage) |
| `pw_mul_122` / `pw_ratmerge_122` | `36` / `215` | Lazy `mont122` + mem (`32 <= 36`, `+12.5%`); fused `X`-shift ratmerge (`6x` lazy `mont122` + mem = `185 <= 215`, `+16.2%`) |
| `fwd_modq7` / `crt7_modp` | `580` / `580` | `3×128b` fused single Proth-122 red (`509 <= 580`, `+14.0%`); Explicit CRT7 + 2-step CIOS Mont mod $p$ (`497 <= 580`, `+16.7%`) |
| `res_overlap_add` / `fp_addsub` | `12` / `60` | 100%-local 2-limb residue-domain overlap-add mod $q_j$ (`8 <= 12`); 6-limb $\mathbb{F}_p$ add/sub (`<= 60`) |
| `hash_p192` / `pack_rec40` | `720` / `80` | 3-limb Proth-$2^{128}$ $P_{192}$ mul (`63`) × `10` (`630 <= 720`, `+14.3%`); pack 40B + filter (`80`) |
| `fp_mul` / `scalar_mul_r` / `scalar_inv_r` | `750` / `350` / `180,000` | 6-limb $\mathbb{F}_p$ mul ($\approx 2\times$ `blst_fp_mul = 383`); 4-limb mod $r$; Fermat $b^{r-2} \bmod r$ |
| `gt_mul` / `frob` | `23,000` / `15,000` | Pinned `blst_fp12_mul = 22,996` Ir rounded up; Frobenius = 10 $\mathbb{F}_p$ muls + sign flips |
| `gt_exp` (Win8) / `gt_exp_var` | `1.6M` / `11.75M` | Fixed-base Win8 (`<= 31 × 23K = 713K <= 1.6M`); variable-base 255-bit binary exp (`<= 510 × 23K = 11.73M <= 11.75M`) |
| `orbit_leaf` (Trace-Newton deg-12) | `550,000` | `16` $\mathbb{F}_{p^{12}}$ muls (`368K`) + `135` $\mathbb{F}_p$ muls (`54K–101K`), `0` Frobenius = `422K–469K <= 550,000` Ir |
| `part_40b` / `compact_40b` | `32` / `24` | Native 48b VA branchless stay/send partition (`24 <= 32`, `+33%`) and compaction (`16 <= 24`, `+50%`) |
| `radix40_local` / `radix608_local` | `64` / `800` | Native 48b VA 18-bit LSD radix pass on 40B (`32 <= 64`, `2.0x`, 8 passes) / 16-bit on 608B (`800`) |
| `bitonic_merge608` / `merge_scan40` | `800` / `60` | Phase-1 608B merge-split (`389 <= 800`); strictly linear local two-pointer min-pair merge (`30 <= 60`, `2.0x`) |
| `bsearch_608b` / `tbl_rec_build` | `600` / `500` | Worst-case 72-word comparison probe (word 71..0) / 608B record write + $\omega_d$ step |

**Itemized Cold-Start Setup, Online Parameter Construction & Final Verification (`350,000,000` Ir):**
Online construction from $(p, r)$ (factoring $r-1$, primitive root $7 \bmod r$ and $\omega_d$, scanning `192` odd candidates for 7 Proth-$2^{85}$ primes + `32` odd candidates for $P_{192}$, computing CRT7/Montgomery constants: `< 5.3 × 10^7`, charged at `100M`) + input decoding/subgroup validation of `(n, T, A[0])` (`25M`) + two cold-start setup pairings $g = e(P_0, Q_0)$ and $z = e(T, Q_0)$ (`120M`) + bounded rejection sampling (`16 × 64 = 1,024` worst-case compares, `5M`) + four initial $\mathbb{G}_T$ base exponentiations ($g^\alpha, g^\beta, g^\gamma, g^\delta$) + $z \cdot g^\alpha$ (`47.023M`) + final $\mathbb{G}_1$ scalar verification $[s]P_0 = T$ (`1 <= s < r`) + canonical 64-lowercase-hex JSON encoding (`6M`) = `303.023M` Ir, conservatively rounded up to **`350,000,000` Ir** (`175,000` $\mathbb{G}_1$-addition units).

### 6.3 Total Computation Breakdown at Headline $(d, M, L=1)$ (Summed Across All $P = 2^{48}$ Processors)

| Component | $\log_2(\text{Ir})$ | Share of Total |
| --- | ---: | ---: |
| `series_exp` (Multi-Chunk Overlap-Add `os=8, c=8`, 1D Radix-4 Proth-122 + 2-Step CIOS Mont Explicit CRT7) | `103.2325` | `54.262%` |
| `subprod_tree` (2 independent constant-1 split trees, 1D Radix-4 CRT7 + fused `X`-shift) | `101.2307` | `13.549%` |
| `radix_bucket_sort_merge` (2-stage 8-wise $P_{192}$ hash + 48-stage lockstep routing + 8×18b local radix + linear merge) | `101.1390` | `12.714%` |
| `hcube_ntt_route` (2-swap 3-pass BPC half-hop 1D NTT at 3 Ir/w, reflection, Newton gather/scatter) | `100.7690` | `9.838%` |
| `newton_inv` (2 independent inversions mod $X^{7B}$ + extension to $I_0 \dots I_7$) | `100.5466` | `8.433%` |
| `leaves_orbit` ($2 d/12$ Trace-Newton deg-12 leaves + Fixed-Base Win8 `gt_exp`, 100% node-local) | `97.2194` | `0.840%` |
| `verify_tbl` (canonical `{g^h}` table with Win8 + 288-pass local radix + 1,176-stage Bitonic merge-split) | `95.9925` | `0.359%` |
| `coord_barriers_twid` (20,000 × 48D barriers at 25 Ir/w + 1,024-w broadcast + 7-prime twiddles + 5 Win8 tables/node) | `89.4517` | `0.004%` |
| `setup_final` (itemized cold-start construction, validation, 2 setup pairings, G1 final check on Node 0) | `28.3828` | `< 0.001%` |
| `verify_cands` (`verify_cap = 1`, variable-base `11.75M` Ir `W^(b_j^-1)` + $\le 49$-probe E-cube + 27 local probes) | `23.8262` | `< 0.001%` |
| **Total scalar AArch64 instructions (summed across all $2^{48}$ processors)** | **`104.114435`** | **`100.000%`** |
| **Normalized score $\log_2(W(2^{20})) = \log_2(\text{Ir} / 2{,}000)$** | **`93.148650`** | **Claimed bound: `93.350000` (`+0.201350` bits / `+15.0%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 21956739133253850378014892724520$ satisfies $T^{20} \le 2000^{20} \cdot 2^{1867}$ ($T / 2{,}000 < 2^{93.35}$).

---

## 7. Exact-Integer Per-Node (`< 2^48` B) & Total 6-Phase Peak Memory Schedule and Limitations

Using exact Python integer arithmetic (`ledger_pot.py`) across all $P = 2^{48}$ processors, with resident per-node fixed allocations of `896 GiB` ($7 \times 2^{33} \times 16$ B local twiddle tables covering `ring_loc = 8 * 2^{30} = 2^{33}`) + `3.0 MiB` (48 × `64 KiB` edge windows) + `32 MiB` (5 Win8 tables = `22.5 MiB` + `2.0 MiB` 18-bit radix histogram + `7.5 MiB` code/stack):

| Phase | Concurrent Live Per-Node Buffers ($B_{\mathrm{loc}} = 2^{30}$, $S_{1,\mathrm{loc}} = 7 \cdot 2^{30}$, $m_{\mathrm{pad}} \approx 2^{40.02}$, 40B recs) | Per-Node $\log_2(\text{B})$ | Total $\log_2(\text{B})$ |
| --- | --- | ---: | ---: |
| Phase 1 (`tbl_sort`) | 3 local 608B `{g^h}` buffers (`cur`, `peer_rx`, `out`) + fixed local | `40.0281` | `88.0281` |
| Phase 2 (`tree_dfs`) | `{g^h}` + 40B List A + DFS stack ($6 B_{\mathrm{loc}} \cdot 64$ B) + 1D CRT7 scratch ($320 B_{\mathrm{loc}}$ B) + fixed | `45.3945` | `93.3945` |
| Phase 3 (`newton`) | `{g^h}` + 40B List A + $I_0 \dots I_7$ & Newton polys ($10 S_{1,\mathrm{loc}} \cdot 64$ B) + scratch ($160 \cdot 8 B_{\mathrm{loc}}$ B) + fixed | `45.5546` | `93.5546` |
| Phase 4 (`streaming`) | `{g^h}` + 40B Lists A & B + polys + 9× 7-prime `8B` caches ($\widehat{I}_0..\widehat{I}_7, \widehat{R}_t$) + $\widehat{D}$ + overlap tail + scratch + fixed | `46.5073` | `94.5073` |
| **Phase 5 (`list_sort`)** | **`{g^h}` + $3 C_{\mathrm{node}}$ (`done_A` + `cur` + `next`) + $2 C_{\mathrm{send}}$ (`send` + `rx`) × 40B + fixed — PEAK** | **`47.3642`** | **`95.3642`** |
| Phase 6 (`verify`) | `{g^h}` + $2 C_{\mathrm{node}}$ × 40B (co-located sorted Lists A & B for local merge) + fixed | `46.3687` | `94.3687` |

- **Exact integer per-processor peak RAM (Phase 5):** `181146944865080` bytes ($\le 2^{47.364154}\text{ B} \approx 164.752\text{ TiB}$), strictly **`< 281474976710656` bytes (`256 TiB` = $2^{48}$ B)** (`64.36%` of standard ARMv8.0-A 48-bit user VA!).
- **Exact integer total peak RAM across all $P = 2^{48}$ processors:** `50988332087104879488118292480` bytes ($\le 2^{95.364154}$ bytes).

**Limitations:**
1. **Single Disclosed Exploratory Heuristic (H-FP):** As detailed in Section 4.1, setting $L = 1$ conditions the `0.398718` success-probability bound on Heuristic H-FP ($K_{\mathrm{coll}} \le 2^{150}$ colliding unordered coset pairs of $\bar{T}: \mathbb{F}_r^\times/H \to \mathbb{F}_p$, vs random-map expectation $\binom{n_{\mathrm{cos}}}{2}/p \approx 2^{-27.91}$). The 3-tier multi-regime calibrations provide exploratory support for the random-map model on $\bar{T}$ without proving or directly measuring production $K_{\mathrm{coll}}$ at $d \approx 2^{77.96}$.
2. **Physically unrealizable aggregate machine:** A cluster of $P = 2^{48}$ processors with total peak storage $\le 2^{95.364154}$ bytes cannot be constructed physically; all local instructions, transfers, BPC stages, radix-bucket stages, cold-start tables, and barriers are charged strictly in scalar ARMv8.0-A instructions summed across all processors per `classical-group-work-v2.json`.
3. **Scope of executable experiments:** The Python suites in `evidence_pot.py` verify algebraic identities, `py_ecc` v8.0.0 $\mathbb{G}_1$-ECDLP pairing compatibility and 64-lowercase-hex scalar encoding, 7×122-bit Proth-`2^85` lazy Radix-4 1D NTT, 64-bit-limb 2-step CIOS Montgomery Explicit CRT7 (ZERO `% BLS_P`), 64-bit-limb fused `fwd_modq7` (ZERO `% q_j`), Multi-Chunk Overlap-Add 1D streaming, 3-limb $P_{192}$ Montgomery, 8-pass 18-bit LSD radix sort on 144-bit keys, 4D hypercube BPC/radix-bucket/Bitonic/E-cube kernels (reporting both per-NTT and 3-NTT aggregate element-hops), Fixed-Base Win8 bit-255 (`<= 31` muls), Trace-Newton deg-12 leaves, the 3-tier H-FP calibration suite (including 12-row birthday calibration, 34-bit `BLS12_u-56`, and verified production BLS12-381 divisors $d \in \{12, 24, 48, 132\}$ on $g = e(P_0, Q_0)$), and 6-trial `L = 1` E2E G1-ECDLP scalar recovery (verifying single-element `A[0] = T` access only) at toy scale; production bounds rest on Sections 4–6 and the exact-integer ledger.

---

## 8. Executable Verification (`evidence_pot.py`)

The declared experiment `verify_pot` (`evidence_pot.py`, stdlib-only inside the bounded Docker runner) independently checks all eight suites and emits `checks_ok=true` with exact integer certification of $T^{20} \le 2000^{20} \cdot 2^{1867}$ (`< 2^93.35`), per-node peak RAM (`181146944865080 < 2^48` B), total peak RAM (`<= 2^95.364154` B), preprocessing (`<= 2^85.042121` $\mathbb{G}_1$ units), and conditional success probability (`>= 0.398718 > 0.39`).
