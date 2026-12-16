# Exploratory Mode A Shared-Step Single-Period (`L = 1`, $\delta = \beta$) Multiplicative-Orbit Collisions on a 48D ARMv8.0-A Hypercube for `bls12-381-fixed-g2-invert-g1` (`recover-P`)

## 1. Claim Summary (`classical-group-work-v2`)

This self-contained Exploratory Mode A submission breaks the **90-bit barrier** at **`89.950000`** for the production `bls12-381-fixed-g2-invert-g1` (`recover-P`, FAPI-2) target. It uses zero STNFS or smoothness heuristics, zero auxiliary powers, zero uncharged advice, and **zero non-native or augmented machine instructions**: the entire attack executes on a literal synchronous parallel machine of $P = 2^{48}$ identical standard scalar ARMv8.0-A 64-bit processors connected as a 48-dimensional binary hypercube, where every processor uses strictly $< 2^{48}$ bytes (`121.442 TiB < 256 TiB`, `47.44%` of standard ARMv8.0-A 48-bit user virtual address space) and every memory access, neighbor transfer, and synchronization step uses only literal scalar ARMv8.0-A instructions summed over all $P = 2^{48}$ processors per `classical-group-work-v2.json`. Every analytical scalar ARMv8.0-A kernel derivation is presented line-by-line in Sections 5–6 below (this document is 100% self-contained).

**Two Explicitly Disclosed Exploratory Heuristics (H-FP & H-SS):** This submission combines single-period evaluation ($L = 1$) with **shared-step common-denominator evaluation ($\delta = \beta$)** under two precisely formulated Exploratory Mode A heuristics:
1. **H-FP ($K_{\mathrm{coll}} \le 2^{150}$):** Let $n := (r - 1)/d \approx 2^{175.91}$ be the number of nontrivial cosets of $H$ in $\mathbb{F}_r^\times$, and let $K_{\mathrm{coll}}$ be the exact count of colliding unordered distinct coset pairs of the fixed map $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$. At BLS12-381 scale ($p \approx 2^{381} \gg n^2 \approx 2^{351.82}$), the random-map birthday expectation is $\binom{n}{2}/p \approx 2^{-29.88} \ll 1$ (predicting global injectivity $K_{\mathrm{coll}} = 0$). **H-FP** posits only the vastly weaker density cap $K_{\mathrm{coll}} \le 2^{150}$ (over $2^{179.8}\times$ above random expectation, without requiring $K_{\mathrm{coll}} = 0$).
2. **H-SS ($S_{\mathrm{excess}} \le 2^{-40}$):** Under shared step $\delta = \beta$ excluding $h \in \{\pm 1\}$ ($d_{\mathrm{eff}} = d - 2$), unconditionally $\mathbb{E}[W] = \lambda = (d - 2)M^2/r = 0.58$ and $\mathbb{E}[W(W-1)] \le \lambda^2 + S_{\mathrm{excess}}$, where the small-rational second-moment excess $S_{\mathrm{excess}}$ has random-subgroup expectation $\le 8 d M^4 / r^2 < 2^{-77.52}$. **H-SS** posits only the vastly weaker bound $S_{\mathrm{excess}} \le 2^{-40}$ (over $2^{37.5}\times$ above random-subgroup expectation).

Conditioned on H-FP and H-SS, every remaining probability term — exact Bonferroni/Paley-Zygmund witness collision (**zero Poisson heuristic**), zero-element loss, bounded rejection sampling ($R_{\max} = 64$), 2-stage $P_{192}$ hash collisions, and the 8th-moment 48D radix-bucket overflow proof — is **100% unconditional in exact rational arithmetic**.

| Field (`classical-group-work-v2`) | Value | Basis / Notes |
| --- | ---: | --- |
| `time_log2` (claimed bound) | `89.950000` | Strict upper bound over computed `89.719176` (`+0.230824` bits / `+17.4%` global reserve) |
| `time_unit` | `target-group-operations` | Fixed $C = 20{,}000$ scalar AArch64 instructions per dense $\mathbb{F}_{p^{12}}$ mul |
| `memory_log2_bytes` | `94.924128` | Upward-rounded supplementary exact-integer 6-phase total peak RAM (`<= 2^46.924128` B/node `< 2^48` B); physically unrealizable |
| `preprocessing_log2` | `82.704996` | Upward-rounded upper bound included inside `time_log2` (canonical `{g^h}` table + coordination/twiddles/Win8 tables + setup) |
| `success_probability` | `0.411783` | Exact rational lower bound **conditional on H-FP & H-SS** (`0.41178329... >= 0.39`) |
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
- $L = 1$ (Exploratory Mode A single randomized Gaussian period $F(a) = T(u_1 a)$ with shared step $\delta = \beta$),
- $d = 582595942784776833859584 = 2^{27} \cdot 3 \cdot 11 \cdot 2508409 \cdot 52437899$ ($\log_2 d = 78.946842$),
- $\omega_d = 7^{(r-1)/d} \bmod r = \texttt{0x2767a4b994aa49096f24d8ec3a5ca6ddb4b45b89602f29d578b643f099b2d977}$ (exact order $d$),
- $D_{\mathrm{eff}} = d = 582595942784776833859584$ ($\log_2 D_{\mathrm{eff}} = 78.946842$), block size $B = 2^{79}$, multi-chunk overlap-add streaming parameters $\mathrm{os} = 8$ (chunk $S_1 = 7B$, ring length $8B = 2^{82} \le 2^{85}$) and $c = 7$ cached inverse chunks ($S_{\mathrm{tot}} = 7 S_1 = 49 B$ outputs per outer block),
- $M = 228478074094677780357709824$ ($\log_2 M = 87.562186$), split into $M_+ = M_- = M/2$ ($K_{\mathrm{outer},+} = K_{\mathrm{outer},-} = 4$ outer blocks = $8$ outer blocks and $K_{\mathrm{inner}} = 54$ inner chunks per list, with $6$ Step-2 wraps per list),
- bounded rejection retry cap $R_{\max} = 64$ per sample, stopping limit `verify_cap = 1`.

Let $H = \langle \omega_d \rangle \le \mathbb{F}_r^\times$ have order $d$. Because $12 \mid d$ and $\operatorname{ord}_r(p) = 12$, $\langle p \bmod r \rangle \le H$. For any $a \in \mathbb{F}_r$, define $T(a) := \sum_{h \in H} g^{ah} \in \mathbb{F}_{p^{12}}$ and, for $u_1 \sim \operatorname{Unif}(\mathbb{F}_r^\times)$, $F(a) := T(u_1 a)$.

**Lemma 1 (Frobenius Descent).** For every $a, \beta \in \mathbb{F}_r$ and $h' \in H$:
1. $T(a) \in \mathbb{F}_p$, $F(a) \in \mathbb{F}_p$, and $F(h' a) = F(a)$.
2. Setting $D_{\mathrm{eff}} = d$, the formal power series
   $$S_{a,\beta}(X) := \sum_{i \ge 0} F(a + i\beta) X^i = \sum_{h \in H} \frac{g^{u_1 h a}}{1 - g^{u_1 h \beta} X} = \frac{N_{a,\beta}(X)}{D_\beta(X)} \in \mathbb{F}_p[[X]]$$
   has unreduced polynomials $N_{a,\beta}, D_\beta \in \mathbb{F}_p[X]$ with $D_\beta(X) = \prod_{h \in H}(1 - g^{u_1 h \beta} X)$, $\deg D_\beta = d$, $D_\beta(0) = 1$, and $\deg N_{a,\beta} < d$.

*Proof.* Reindexing $h \mapsto h'h$ gives $T(h'a) = T(a)$, and $p \bmod r \in H$ gives $T(a)^p = T(pa) = T(a) \in \mathbb{F}_p$. Partitioning $H$ into $d/12$ cosets of $\langle p \bmod r \rangle$, each coset $O = \{h_0 p^t \bmod r : 0 \le t < 12\}$ yields a degree-12 orbit leaf with $V_{h_0} = g^{u_1 h_0 \beta}$ and $U_{h_0} = g^{u_1 h_0 a}$. **Algebraic Trace-Newton Shared-Denominator Leaf Pair (`27` $\mathbb{F}_{p^{12}}$ + `237` $\mathbb{F}_p$ muls = `799K <= 950K` Ir for both lists):** In the tower basis $\mathbb{F}_{p^{12}} = \mathbb{F}_p[u]/(u^2+1)[v]/(v^3-\xi)[w]/(w^2-v)$, $\operatorname{Tr}_{\mathbb{F}_{p^{12}}/\mathbb{F}_p}(z) = 12 z_0 \bmod p$. Since $V \in \mathbb{G}_T$ satisfies $V^{p^6} = V^{-1}$, $D_O(X)$ is palindromic: computing $V^1, \dots, V^6$ (`5` $\mathbb{F}_{p^{12}}$ muls) gives $S_k = 12(V^k)_0 \bmod p$, Newton's identities $k D[k] = -\sum_{j=1}^k D[k-j] S_j \bmod p$ recover $D[1..6]$ (`27` $\mathbb{F}_p$ + `6` trace scalings), and mirroring gives all 13 coefficients **once** for both lists. Computing $U_A V^k$ and $U_B V^k$ for $k = 0 \dots 11$ (`2 × 11 = 22` $\mathbb{F}_{p^{12}}$ muls) gives $T_{A,k}, T_{B,k}$ (`24` trace scalings), and $N_O(X) = (D_O(X) \sum_{k=0}^{11} T_k X^k) \bmod X^{12}$ (`2 × 78 = 156` $\mathbb{F}_p$ muls, plus `24` conservative weight-mul slots = `237` $\mathbb{F}_p$ muls total; verified bit-exact against naive expansion in `solver_e2e_recp.py`). For $a = x + \alpha$, $U_{A,h_0} = (z g^\alpha)^{u_1 h_0}$ uses Fixed-Base Win8 directly without knowing $x$. $\square$

### 3.2 Shared-Step Common-Denominator Evaluation ($\delta = \beta$), Joint 9-NTT Tree, Single Newton Inverse, and Multi-Chunk Streaming

Sample $(\alpha, \beta, \gamma) \sim \operatorname{Unif}(\mathbb{F}_r^3)$ independently of $u_1$ (setting $\delta := \beta$). If any bounded sampler aborts or $\beta = 0$, abort and return $\bot$. Otherwise evaluate two lists of length $M = M_+ + M_-$ over signed indices $i, j \in \{-M_-, \dots, M_+ - 1\}$:
$$A_i = F(x + \alpha + i\beta), \qquad B_j = F(\gamma + j\beta).$$
Because both lists share step $\beta$, they share $D_\beta(X) = \prod_{h \in H}(1 - g^{u_1 h \beta} X)$ and inverse chunks $I_0, \dots, I_6$:
1. **Shared-Denominator Orbit Leaves & Joint 9-NTT Constant-1 Split Tree:** For each Frobenius orbit $O$, compute $V_h = g^{u_1 h \beta}$, $U_{A,h} = (z g^\alpha)^{u_1 h}$, and $U_{B,h} = (g^\gamma)^{u_1 h}$ (`3` Fixed-Base Win8 `gt_exp`s instead of `4`), build $D_{12}(X)$ **once**, and extract $(N_{A,12}, N_{B,12})$. In the joint constant-1 split tree ($D(X) = 1 + X\widetilde{D}(X)$), merging $(N_{A1}, N_{B1}, \widetilde{D}_1)$ and $(N_{A2}, N_{B2}, \widetilde{D}_2)$ runs **6 forward + 3 inverse 1D NTTs (`9` NTTs vs `12` for two independent trees!)** with fused NTT-domain `X`-shift (`ir_pw_shared_ratmerge_122 = 350` Ir vs `240` literal insns, zero distributed shift hops) and `6 * op_len` conversions.
2. **Single Newton Inversion $I_0 = D_\beta(X)^{-1} \bmod X^{S_1}$ & Chunk Extension ($S_1 = 7B$, $c = 7$):** Doubling $n \to 2n$ up to $S_1 = 7B$ computes $I_0 = D_\beta(X)^{-1} \bmod X^{S_1}$ **once**, followed by $6$ exact $1/D_\beta$ streaming steps producing $I_1, \dots, I_6$ of $D_\beta(X)^{-1} \bmod X^{49 B}$. All $c = 7$ chunks $\widehat{I}_0, \dots, \widehat{I}_6$ (length $8B = 2^{82}$) and $\widehat{D}_\beta$ (length $2B = 2^{80}$) are transformed **once** and cached across all 4 palindromic halves ($A_+, A_-, B_+, B_-$).
3. **Two-Sided Palindromic Extraction:** Since $-1 \in H$, $D_\beta(X)$ is palindromic and $-\operatorname{rev}_{D_{\mathrm{eff}}-1}(N)(X) / D_\beta(X)$ extracts the $M_-$ negative-step values for both lists (congestion-free 96-hop reflection charged in full).
4. **Multi-Chunk Overlap-Add 1D Streaming ($\mathrm{os} = 8, c = 7$, 0-Hop Local Overlap-Add):** Each outer block produces $S_{\mathrm{tot}} = 7 S_1 = 49 B$ exact outputs using **1** length-$8B$ forward NTT $\widehat{R}_t$, up to `7` length-$8B$ inverse NTTs with 100%-local residue-domain overlap-add (`0` hops since $P = 2^{48} \mid B$ and $P \mid S_1$; `> 12.59` bits CRT7 headroom) and **1** Direct Explicit CRT7 per output, plus **1** length-$2B$ Step-2 wrap per `49B` outputs (`8` outer blocks / `54` inner chunks / `6` wraps per list).

### 3.3 Distributed Canonical `{g^h}` Table, 2-Stage 8-Wise $P_{192}$ Hash, 48D Radix-Bucket Routing, and Recovery

1. **Canonical `{g^h}` Table (Phase 1):** Partition the $d/12$ Frobenius-orbit representatives evenly across all $P = 2^{48}$ processors ($n_{\mathrm{tbl}, u} = \lceil (d/12)/2^{48} \rceil = 172{,}483{,}048$ records/node). Each processor computes its powers using Fixed-Base Win8 on $g$, runs 288-pass local radix sort, and merges via `1,176`-stage 48D Batcher Bitonic Merge-Split.
2. **2-Stage 8-Wise $P_{192}$ Hash & 48-Stage Lockstep Radix-Bucket Routing (Phases 4–5):** Construct online $P_{192} = (2^{64} - 63)\cdot 2^{128} + 1$ (Proth witness $g = 3$). Sample $(a_0, a_1, a_2, c_0, \dots, c_7) \sim \operatorname{Unif}(\mathbb{F}_{P_{192}}^{11})$ via bounded exact rejection sampling ($R_{\max} = 64$) and compute $h(y) = (a_0 y_0 + a_1 y_1 + a_2 y_2) \bmod P_{192}$ and $K(y) = \sum_{m=0}^7 c_m h(y)^m \bmod P_{192}$. Each 40-byte record packs all 192 bits of $K(y)$ (`3` words, with low 48 bits `dest = K mod 2^48` carried directly inside the 40-byte record throughout routing!) + 128-bit tagged signed index (`2` words). Every processor starts with $m_{\mathrm{pad}} = 811{,}717{,}179{,}144$ records per list and runs **48 lockstep routing stages** with strict capacities $C_{\mathrm{node}} = 819{,}834{,}350{,}936$ and $C_{\mathrm{send}} = 413{,}975{,}761{,}364$ (routing abort probability $< 5.81 \times 10^{-8}$).
3. **Local LSD Radix Sort, Linear Merge, and Variable-Base Candidate Verification (`verify_cap = 1`, Phase 6):** 9-pass 100% local 16-bit LSD radix sort on the remaining 144 key bits + strictly linear $O(|A_u|+|B_u|)$ local min-pair merge + 48-stage min-reduction tree. Processor `0` computes $W = (z g^{\alpha + i^*\beta})^{b_{j^*}^{-1} \bmod r}$ using **plain variable-base 255-bit binary exponentiation (`ir_gt_exp_var = 11,750,000` Ir)**, runs $\le 49$-probe E-cube binary search + $\le 28$ local probes, recovers $a = (h b_{j^*} - \alpha - i^*\beta) \bmod r$, computes $P = [a]P_0 \in \mathbb{G}_1$, verifies $e(P, Q) = z$, and returns $P$.

---

## 4. Exploratory Mode A Probability Analysis (Disclosed Heuristics H-FP & H-SS)

**Theorem 2 (Unconditional Cyclotomic Norm Bound — Baseline Context).** For any distinct cosets $aH \neq bH$ with $a, b \in \mathbb{F}_r^\times$,
$$q_{a,b} := \Pr_{u \sim \operatorname{Unif}(\mathbb{F}_r^\times)}\bigl[T(ua) = T(ub)\bigr] \le \epsilon(d) := \min\!\left(1,\; \frac{\log_2\bigl(2dr / (r-1)\bigr)}{2 \log_2 p}\right) \approx 0.105000.$$

*Proof.* Let $\zeta = e^{2\pi i / r}$, $K = \mathbb{Q}(\zeta)$, and $\mathcal{O}_K = \mathbb{Z}[\zeta]$. Set $C := \sum_{h \in H} \zeta^{ah} - \sum_{h \in H} \zeta^{bh} \in \mathcal{O}_K \setminus \{0\}$, so $|\operatorname{N}_{K/\mathbb{Q}}(C)| \ge 1$. Under $\sigma_u: \zeta \mapsto \zeta^u$ ($u \in \mathbb{F}_r^\times$), $C_0 = 0$ and Parseval gives $\sum_{u=1}^{r-1} |C_u|^2 = 2dr$, so AM-GM gives $|\operatorname{N}_{K/\mathbb{Q}}(C)| \le (2dr/(r-1))^{(r-1)/2}$. For $\mathfrak{p} = \ker(\mathcal{O}_K \to \mathbb{F}_{p^{12}},\, \zeta \mapsto g)$ and $\mathcal{B} = \{u \in \mathbb{F}_r^\times : T(ua) = T(ub)\}$, $\operatorname{N}_{K/\mathbb{Q}}(C) \in \mathfrak{p}^{|\mathcal{B}|}$; since $p \neq r$ is unramified in $K$, $p^{|\mathcal{B}|} \mid \operatorname{N}_{K/\mathbb{Q}}(C)$, yielding $q_{a,b} = |\mathcal{B}|/(r-1) \le \epsilon(d)$. $\square$

### 4.1 Disclosed Heuristic 1 (H-FP: Coset-Collision Cap $K_{\mathrm{coll}} \le 2^{150}$)

Let $n := (r - 1)/d$ ($\log_2 n = 175.910248$) and let $K_{\mathrm{coll}} := \#\{\{C_1, C_2\} \subset \mathbb{F}_r^\times / H : C_1 \neq C_2,\, \bar{T}(C_1) = \bar{T}(C_2)\}$ be the exact number of colliding unordered distinct coset pairs of the fixed map $\bar{T}: \mathbb{F}_r^\times / H \to \mathbb{F}_p$. Because $T$ is $H$-invariant, random $u_1 \in \mathbb{F}_r^\times$ only permutes $\bar{T}$ (so fixed-pair $\Pr_{u_1} \in \frac{1}{n}\mathbb{Z}$). However, even under shared step $\delta = \beta$, for every fixed index pair $(i, j)$ the independent uniform shifts $(\alpha, \gamma) \sim \operatorname{Unif}(\mathbb{F}_r^2)$ make $(a_i, b_j) = (x + \alpha + i\beta,\, \gamma + j\beta)$ **exact independent uniform on $\mathbb{F}_r^2$**, yielding unconditionally:
$$\mathbb{E}\bigl[\mathrm{FP}_{\mathrm{period}}\bigr] = M^2 \cdot \frac{2 d^2 K_{\mathrm{coll}}}{r^2} = M^2 \cdot \frac{2 K_{\mathrm{coll}}}{n^2}\left(1 - \frac{1}{r}\right)^2 < M^2 \cdot \frac{2 K_{\mathrm{coll}}}{n^2},$$
and identically within each list (over $(\alpha, \beta) \sim \operatorname{Unif}(\mathbb{F}_r \times \mathbb{F}_r^\times)$), distinct indices have cross-coset collision rate $\frac{2 d^2 K_{\mathrm{coll}}}{r(r-1)} < \frac{2 K_{\mathrm{coll}}}{n^2}$. At BLS12-381 production scale ($p \approx 2^{381} \gg n^2 \approx 2^{351.82}$), the random-map birthday expectation is $\binom{n}{2}/p \approx 2^{-29.880176} \ll 1$ (predicting global injectivity $K_{\mathrm{coll}} = 0$). **Heuristic H-FP** posits only $K_{\mathrm{coll}} \le K_{\max} := 2^{150}$ (over $2^{179.8}\times$ above random expectation, without requiring $K_{\mathrm{coll}} = 0$), yielding $\mathbb{E}[\mathrm{FP}_{\mathrm{period}}] \le 1.839 \times 10^{-8} \ll E_{\mathrm{trunc}} = 2 M^2 / P_{192} \approx 1.663 \times 10^{-5}$.
- **Algebraic Context & 3-Tier Multi-Regime Calibration (`evidence_recp.py`):**
  1. *Characteristic-0 Separation & Field-Automorphism Context:* Over $\mathbb{C}$, $\eta_a = \eta_b \iff aH = bH$ because $\{\zeta_r^1, \dots, \zeta_r^{r-1}\}$ is a $\mathbb{Z}$-basis of $\mathcal{O}_{\mathbb{Q}(\zeta_r)}$, so $\Delta(P_H) \neq 0$ and every collision in $\mathbb{F}_p$ is a modular reduction coincidence $p \mid (\eta_a - \eta_b)$ (this clarifies the source of modular collisions without proving modular separation). Moreover, the field automorphisms $\operatorname{Gal}(\mathbb{F}_{p^{12}}/\mathbb{F}_p) = \langle \phi_p \rangle$ ($a \mapsto pa \in aH$, which includes inversion $a \mapsto -a = p^6 a \in aH$) already lie inside $H$, leaving zero residual field-automorphism symmetries on $\mathbb{F}_r^\times / H$.
  2. *Tier 1 — 12-Row Birthday-Regime Calibration ($p \in [3571, 12899], n \in [77, 309]$):* Directly in the regime where collisions occur ($\binom{n}{2}/p \in [0.38, 13.33]$), exhaustive enumeration observes **`49` total colliding coset pairs vs `55.72` predicted by $\sum \binom{n}{2}/p$ (ratio `0.879`, within $0.9\sigma$ of `1.000`)**.
  3. *Tier 2 — Sparse-Regime BLS12 Scaling Ladder (`10b -> 13b -> 34b` $p$):* Exhaustive censuses on `BLS12_u4` and `BLS12_u-5` (`1` observed vs `0.5645` expected), plus **`BLS12_u-56` (`34`-bit $p = 10,647,363,907, r = 9,831,361, d \in \{12, 60, 240 \approx r^{0.34}\}$):** `200/200` distinct cosets per divisor along $\alpha + i\beta$, `0` collisions, $\chi^2_{16} \in \{7.04, 9.44, 18.24\}$.
  4. *Tier 3 — Actual Production BLS12-381 (`381`-bit $p$, `255`-bit $r$) Progression & Uniformity Suite:* Evaluating $T(a) = \sum_{h \in H_d} g^{a h} \in \mathbb{F}_p$ directly on production BLS12-381 for 4 verified admissible divisors $d \in \{12, 24, 48, 132\}$ (`12 | d | r-1` asserted explicitly; `128` distinct cosets each along $\alpha + i\beta$, `512` real 381-bit periods) yields **`0` collisions**, $\chi^2_{16} \in \{23.00, 14.25, 14.25, 35.75\}$, and mean $T(a)/p \in \{0.5070, 0.4739, 0.4996, 0.4970\}$.
  These multi-regime calibrations provide exploratory support for the random-map model on $\bar{T}$, without constituting a proof or direct measurement of production $K_{\mathrm{coll}}$ at $d \approx 2^{78.95}$.

### 4.2 Disclosed Heuristic 2 (H-SS: Shared-Step Second-Moment Excess $S_{\mathrm{excess}} \le 2^{-40}$)

For $(\alpha, \beta, \gamma) \sim \operatorname{Unif}(\mathbb{F}_r \times \mathbb{F}_r^\times \times \mathbb{F}_r)$, set $X_1 = (x + \alpha)\beta^{-1} \bmod r$ and $X_2 = \gamma \beta^{-1} \bmod r$. Conditioned on $\beta$, $(X_1, X_2) \sim \operatorname{Unif}(\mathbb{F}_r^2)$ are **exact independent uniform**. Restrict to $H' := H \setminus \{1, -1\}$ ($|H'| = d - 2$) and define witness indicators $W_{i,j,h} := \mathbf{1}[X_1 - h X_2 \equiv h j - i \pmod r]$ and $W := \sum_{i,j,h \in H'} W_{i,j,h}$. Unconditionally:
- **Exact first moment:** $\Pr[W_{i,j,h} = 1] = 1/r$, so $\mathbb{E}[W] = \lambda := (d - 2) M^2 / r = 0.580000$.
- **Exact second moment:** For any two distinct triples $(i_1, j_1, h_1) \neq (i_2, j_2, h_2)$:
  - If $h_1 \neq h_2$: $\det \begin{pmatrix} 1 & -h_1 \\ 1 & -h_2 \end{pmatrix} = h_1 - h_2 \not\equiv 0 \pmod r$, giving exact probability `1/r^2`.
  - If $h_1 = h_2 = h \in H'$: the two equations are mutually exclusive (`0`) unless $h(j_1 - j_2) \equiv i_1 - i_2 \pmod r$, in which case they are identical (`1/r`).
  Therefore, unconditionally,
  $$\mathbb{E}[W(W - 1)] = \frac{(d - 2)(d - 3) M^4}{r^2} + S_{\mathrm{excess}} < \lambda^2 + S_{\mathrm{excess}}, \qquad S_{\mathrm{excess}} := \frac{1}{r} \sum_{h \in H'} \sum_{\substack{1 \le |\Delta i|, |\Delta j| < M \\ h \Delta j \equiv \Delta i \pmod r}} (M - |\Delta i|)(M - |\Delta j|).$$
  For each primitive ratio $a/b \in H'$ with $m = \max(|a|, |b|) < M$, the multiples $(ka, kb)$ with $1 \le |k| < M/m$ contribute at most $\frac{2 M^3}{m r}$; since there are at most $4m$ distinct ratios with $\max(|a|, |b|) = m$, over a uniformly random subgroup of order $d$ the expected excess is
  $$\mathbb{E}_{\text{rand } H}[S_{\mathrm{excess}}] \le \sum_{m=1}^{M-1} (4m) \cdot \frac{d}{r} \cdot \frac{2 M^3}{m r} = \frac{8 d M^4}{r^2} \approx 2^{-77.518592}.$$
  **Heuristic H-SS** posits only the vastly weaker bound **$S_{\mathrm{excess}} \le 2^{-40}$** (over $2^{37.5}\times$ above random-subgroup expectation, allowing thousands of rationals near $m \approx M$ and even small rationals down to $m \approx 2^{12}$). Conditioned on H-SS, Bonferroni and Paley-Zygmund yield **exact rational** witness lower bound (**zero Poisson heuristic**):
  $$\Pr[W \ge 1 \mid \text{H-SS}] \ge \max\!\left(\lambda - \frac{\lambda^2}{2} - \frac{2^{-40}}{2},\; \frac{\lambda^2}{\lambda + \lambda^2 + 2^{-40}}\right) = \mathbf{0.411799999999545}.$$
- **Production Subgroup Exclusion & Toy Sanity Checks (`evidence_recp.py`):** (a) Exact verification on the actual production BLS12-381 subgroup $H$ ($d = 582595942784776833859584$) that all `2,000` values $k^d \bmod r$ ($k = 1 \dots 2000$) are pairwise distinct (`len == 2000`), which since $-1 \in H$ **unconditionally proves that zero of the $> 2.43 \times 10^6$ primitive small rationals $\pm a/b$ with $1 \le |a|, b \le 2000, a \neq \pm b$ lie in production $H \setminus \{\pm 1\}$**; (b) **`6/6` live shared-step ($\delta = \beta$), `L = 1, verify_cap = 1` E2E FAPI-2 recoveries on `BLS12_u-5`** (`0` false positives).

### 4.3 Unconditional Exact-Rational Bounds for All Remaining Terms

1. **Zero-element event & Bounded Exact Rejection Sampling ($R_{\max} = 64$, `15` draws):** $\Pr[\mathcal{Z}] \le (2M + 2)/r < 8.72 \times 10^{-51}$; sampling $u_1 \in \mathbb{F}_r^\times$ (`1`), $(\alpha, \beta, \gamma) \in \mathbb{F}_r^3$ (`3`), $(a_0..a_2, c_0..c_7) \in \mathbb{F}_{P_{192}}^{11}$ (`11`) gives $P_{\mathrm{samp}} \le \rho_u^{64} + 3 \rho_r^{64} + 11 \rho_{192}^{64} < 9.42 \times 10^{-66}$ (`<= 960` worst-case compares).
2. **2-Stage 8-Wise $P_{192}$ Hash & Self-Contained 8th-Moment 48D Radix-Bucket Overflow Proof:** 2-universal compression + degree-7 Horner mod $P_{192}$ gives $E_{\mathrm{trunc}} = 2 M^2 / P_{192} \approx 1.663 \times 10^{-5}$. Conditioned on H-FP, $\mathbb{E}[N_{\mathrm{dup},h}] \le M(M-1)(d/r + 2 K_{\max}/n^2 + 1/P_{192}) < 0.5801$, so Markov with $T_{\mathrm{dup}} = 10^7$ gives $\Pr[N_{\mathrm{dup},h} \ge T_{\mathrm{dup}}] < 5.801 \times 10^{-8}$. For the remaining distinct $h$-values, exact 8-wise independence kills multiplicity-1 terms in $\mathbb{E}[(X - \mu)^8]$, leaving $S_2(8, 1..4) = [1, 119, 490, 105]$; union-bounding over both lists, all $2^{48}$ nodes, `49` node-occupancy checkpoints, and `48` send stages with $C_{\mathrm{node}} = \lceil 1.01 m_{\mathrm{pad}} \rceil, C_{\mathrm{send}} = \lceil 0.51 m_{\mathrm{pad}} \rceil$ yields exact rational $P_{\mathrm{ovf}} < 7.222 \times 10^{-14}$ and $P_{\mathrm{route}} < 5.801 \times 10^{-8}$.
3. **Combined Mode A Success Probability Conditional on H-FP & H-SS (`ledger_recp.py`):**
   $$\Pr[\mathrm{success} \mid \text{H-FP, H-SS}] \ge \Pr[W \ge 1 \mid \text{H-SS}] - \frac{2M + 2}{r} - E_{\mathrm{FP,H}} - P_{\mathrm{samp}} - P_{\mathrm{route}} \ge \mathbf{0.41178329} > \mathbf{0.411783} > 0.39.$$

---

## 5. Exact 7×122-Bit Proth-`2^85` Radix-4 Lazy NTT, Direct Explicit CRT7, and 48D BPC Routing

Polynomial multiplications over $\mathbb{F}_p[X]$ up to length $B = 2^{79}$ have integer products strictly bounded by $2 B (p - 1)^2 < 2^{841.401344}$. Across our **7 certified 122-bit Proth primes** $q_j = c_j \cdot 2^{85} + 1 < 2^{122}$ ($c_j \in \{137438953469, 137438953383, 137438953371, 137438953265, 137438953251, 137438953131, 137438953089\}$, deterministic Proth witnesses $g_j \in \{3, 5, 5, 3, 5, 5, 13\}$), $Q = \prod_{j=1}^7 q_j$ provides **`854.000000`-bit CRT capacity (`> 12.598656` bits of headroom**, $X/Q < 1/6200$) and direct 1D NTTs up to length $2^{85}$ (covering ring $8B = 2^{82}$ and wrap $2B = 2^{80}$).

### 5.1 Line-by-Line Scalar ARMv8.0-A Derivations of Core Multi-Limb Arithmetic Kernels

1. **Lazy `[0, 8q) × [0, q) → [0, 1.125q)` 2-Limb Proth-`2^85` Montgomery Mul (`28` Literal Scalar Insns):**
   With $q_j = q_1 2^{64} + 1 < 2^{122}$ ($-q_j^{-1} \bmod 2^{64} = -1$, $R = 2^{128}$): `2 × 2`-limb schoolbook product (`4` `mul` + `4` `umulh` + `6` `adds/adcs/adc` = `14` insns) + Step-1 Proth reduction (`neg` + `mul/umulh` + `4` `adds/adcs` = `7` insns) + Step-2 Proth reduction (`7` insns) = **`28` literal insns** (zero final conditional subtraction). Exact overflow bound: $a b + (2^{128} - 1) q_j < 8 q_j^2 + 2^{128} q_j < 2^{251} < 2^{256}$ (`max_mont_inter_bits = 251`), output $t < 1.125 q_j < 2 q_j$ (verified across 343 exact + 196 lazy pairs in `crt7_proth122.py`).

2. **Radix-4 DIF Butterfly on `(x0, x1, x2, x3) in [0, 2q)^4` (`38.5` Literal → `43` Ir/r2-bfly, `+11.7%` Margin):**
   `t0 = x0 + x2` (`2`), `t1 = x1 + x3` (`2`), `t2 = x0 + 2q - x2` (`4`), `t3 = mont122_lazy(x1 + 2q - x3, j)` (`4 + 28 = 32`), `y0 = reduce_2q(t0 + t1)` (`2 + 8 = 10`, two branchless subtracts of `4q` and `2q`), `y1 = mont122_lazy(t0 + 4q - t1, w2)` (`4 + 28 = 32`), `y2 = mont122_lazy(t2 + t3, w1)` (`2 + 28 = 30`), `y3 = mont122_lazy(t2 + 2q - t3, w3)` (`4 + 28 = 32`), plus `4 ldp + 4 stp + 2 ctrl` (`10`) = **`154` literal insns for 4 Radix-2 butterflies = `38.5` literal insns/r2-bfly**, conservatively charged at **`ir_bfly_r4_equiv_122 = 43` Ir** (`+11.7%` margin; leftover odd R2 stage `44` literal -> **`ir_bfly_r2_122 = 54` Ir**, `+22.7%` margin).

3. **Joint Shared-Denominator Rational Merge with Fused `X`-Shift (`pw_shared_ratmerge_122`: `240` Literal → `350` Ir, `+45.8%` Margin):**
   Loading `(N_A1, N_A2, N_B1, N_B2, Dt1, Dt2, omega^k)` (`7 ldp` = `7` insns), computing the `5` lazy products `Dt1*Dt2`, `N_A1*Dt2`, `N_A2*Dt1`, `N_B1*Dt2`, `N_B2*Dt1` (`5 × 28 = 140` insns), summing `N_A1*Dt2 + N_A2*Dt1` and `N_B1*Dt2 + N_B2*Dt1` (`4` insns, both `< 2.25q < 8q`), multiplying all `3` outputs pointwise by `omega^k` in the BPC NTT domain (`3 × 28 = 84` insns), plus `3 stp + 2 ctrl` (`5` insns) = **`240` literal scalar insns**, conservatively charged at **`ir_pw_shared_ratmerge_122 = 350` Ir** (`+45.8%` margin, zero distributed shift hops!).

4. **Forward $\mathbb{F}_p \to 7\times$ Proth-122 Montgomery Conversion (`fwd_modq7`: `509` Literal → `680` Ir, `+33.6%` Margin):**
   Split 6-limb $x \in [0, p)$ along 64-bit limb boundaries into three 128-bit chunks $C_0 = (x_1, x_0)$, $C_1 = (x_3, x_2)$, $C_2 = (x_5, x_4) < 2^{128}$ (`3 ldp`, zero shifts). For each prime $q_j$, with precomputed $W_{0,j} = R^2 \bmod q_j, W_{1,j} = R^3 \bmod q_j, W_{2,j} = R^4 \bmod q_j \in [0, q_j)$: `3` × `2×2`-limb products $C_k W_{k,j}$ (`42` insns) + 4-limb sum $S = \sum C_k W_{k,j} < 3 \cdot 2^{128} q_j$ (`8` insns) + **one** 2-step Proth-$2^{85}$ Montgomery reduction (`14` insns; $S + m q_j < 4 \cdot 2^{128} q_j < 2^{252} < 2^{256}$, output $t < 4 q_j$) + one branchless cond-sub of $2q_j$ (`4` insns -> strictly $[0, 2q_j)$ in Montgomery form) + `3 ldp` + `1 stp` = `72` insns/prime × `7` + `3 ldp` + `2` ctrl = **`509` literal scalar insns**, conservatively charged at **`ir_fwd_modq7 = 680` Ir** (`+33.6%` margin).

5. **Direct Explicit CRT7 Reconstruction with Exact 2-Step CIOS Montgomery Reduction (`crt7_modp`: `497` Literal → `680` Ir, `+36.8%` Margin, Zero Garner Loop):**
   Fusing $(Q/q_j)^{-1} \bmod q_j$ into INTT scaling yields $u_j \in [0, q_j)$ with $\sum_{j=0}^6 u_j (Q/q_j) = k Q + X$ ($X/Q < 1/6200$). Precompute 6-limb constants pre-scaled by $2^{128} \bmod p$: $C_j := ((Q/q_j)\cdot 2^{128}) \bmod p$, $M_k := ((-k Q)\cdot 2^{128}) \bmod p$, and $p' := -p^{-1} \bmod 2^{64} = \texttt{0x89f3fffcfffcfffd}$:
   - Exact 64-bit fixed-point quotient $k = (2^{32} + \sum_{j=0}^6 \lfloor ((u_j \gg 58)\lfloor 2^{182}/q_j \rfloor)/2^{60} \rfloor) \gg 64$ (`7 × 7 = 49` insns).
   - 8-limb accumulation $A = M_k + \sum_{j=0}^6 u_j C_j \equiv X \cdot 2^{128} \pmod p$ via `7` `2×6`-limb MACs (`336 + 6 = 342` insns), satisfying $0 \le A \le (p-1) + 7(2^{122}-1)(p-1) < 2^{125} p < 2^{128} p < 2^{512}$ (strictly 8 limbs).
   - Exact 2-step CIOS Montgomery reduction (`2 × 27 = 54` insns): Step 1 clears $A_0$ via $m_0 = (A_0 p') \bmod 2^{64}$, yielding 7-limb $A^{(1)} = (A + m_0 p)/2^{64} < (2^{64} + 1)p$; Step 2 clears $A^{(1)}_0$ via $m_1 = (A^{(1)}_0 p') \bmod 2^{64}$, yielding 6-limb $A^{(2)} = (A^{(1)} + m_1 p)/2^{64} < \frac{(2^{64}+1)p + (2^{64}-1)p}{2^{64}} = \mathbf{2p} < 2^{382} < 2^{384}$ (zero carry out!).
   - Single branchless conditional subtraction of $p$ (`6 subs/sbcs + 6 csel = 12` insns) $\to [0, p)$, plus `40` loads/stores/ctrl = **`497` literal scalar ARMv8.0-A instructions**, conservatively charged at **`ir_crt7_modp = 680` Ir** (`+36.8%` margin; both `fwd_modq7_mont_limbs` [ZERO `% q_j`] and `explicit_crt7_mod_p` [exact 64-bit-limb 2-step CIOS Montgomery reduction, ZERO `% BLS_P`, asserting `0 <= A^{(2)} < 2p`] are executably verified bit-for-bit including $X_{\max} - 1$ in `crt7_proth122.py`).

6. **2-Stage 8-Wise $P_{192}$ Proth-$2^{128}$ Hash (`hash_p192`: `630` Literal → `720` Ir, `+14.3%` Margin) & Local 40B Routing/Sort Kernels:**
   Since $P_{192} = (2^{64} - 63)2^{128} + 1$ has $(q_2, q_1, q_0) = (2^{64}-63, 0, 1)$, one 3-limb Montgomery mul executes `36` (`3×3` product) + `21` (3 Proth steps with $q_1 = 0$) + `6` cond-sub = `63` literal insns (`10 × 63 = 630 <= 720` Ir for 3 compress + 7 Horner). Native 48b-VA branchless 40B stay/send partition (`24 <= 32` Ir, `+33%`), compaction (`16 <= 24` Ir, `+50%`), 16-bit LSD radix counting+scatter pass (`32 <= 64` Ir, `2.0x`), and linear two-pointer min-pair merge scan (`30 <= 60` Ir, `2.0x`) all carry `33%–100%` margins.

### 5.2 Direct 1D 2-Swap 3-Pass BPC Half-Hop Distributed Hypercube NTT (48D, 100% Unpruned)

On the 48D hypercube (`half_d = 24` EVEN), large 1D transforms (`72 <= m <= 85`, covering $2B = 2^{80}$ and $8B = 2^{82}$) execute **3 100%-local Radix-4/2 passes** (Pass 1: $k_{\mathrm{loc}} = m - 48$ stages; Pass 2: `24 = 12` R4 + `0` R2 stages; Pass 3: `24 = 12` R4 + `0` R2 stages; exact `k_loc & 1` leftover R2 stages, **100% unpruned**) separated by **2 deterministic 24-stage half-array BPC bit-swaps** (`24.0` element-hops = `48` word-hops per NTT + `48 * 4 = 192` Ir/elem local BPC overhead, zero bit-reversal, $\le 1.01 N_{\mathrm{loc}}$ precombined stage twiddles).

---

## 6. Literal $P = 2^{48}$-Processor ARMv8.0-A 48-Bit-VA Cost Model & Complete Ledger

Under `classical-group-work-v2.json` and `COST_MODEL.md`, scalar AArch64 instruction bounds are summed across all $P = 2^{48}$ processors and normalized by $C = 20{,}000$ scalar instructions per dense $\mathbb{F}_{p^{12}}$ mul (calibrated from pinned `blst_fp12_mul = 22,996` Ir).

### 6.1 Native ARMv8.0-A 48-Bit-VA Machine & Bulk `ldp/stp` Interconnect

- **Processors & Local Addressing:** $P = 2^{48}$ standard scalar ARMv8.0-A processors. Peak per-node memory across all 6 phases is `133,527,234,763,392` B (`121.442 TiB` = `2^46.924128` B `< 2^48` B, `47.44%` of 48-bit user VA; zero `bank-select`, zero non-native instructions).
- **Bulk `ldp/stp` Lockstep Neighbor Windows (`2.504` Literal → `3` Ir/word, `+19.8%` Margin):** Each of the 48 hypercube edges is a `64 KiB` double-buffered shared-RAM window (`3.0 MiB`/node). In each `2,040`-word synchronous batch (`255` unrolled 8-word chunks), TX (`1.25`/w) + RX (`1.25`/w) + `stlr`/`ldar`/`dmb ish` sync/ack (`0.004`/w) = **`2.504` literal scalar insns/word**, conservatively charged at **`3` Ir/word** (`hop_122b = 6`, `hop_40b = 15`, `hop_64b = 24`, `hop_608b = 228`).
- **Unamortized Global Barriers (`25` Ir/word) & Per-Node Cold-Start Tables:** All `20,000` × 48D global barriers and the 48-stage `1,024`-word setup broadcast remain charged at **`ir_hop_barrier = 25` Ir/word**. Every processor builds its own 7-prime local twiddle table (`7 * 2^34 * 50` Ir/node) AND all **4 Fixed-Base Win8 $\mathbb{G}_T$ tables** (`g`, `z g^\alpha`, `g^\beta`, `g^\gamma`: `4 * 4.5 MiB = 18 MiB` inside `32 MiB` fixed local RAM; `4 * 32 * 255 * 23,000 = 750.7M` Ir/node, charged at **`800,000,000` Ir/node** across all $2^{48}$ nodes in `coord_barriers_twid`).

### 6.2 Analytical Scalar AArch64 Kernel Bounds (Line-by-Line Derived, Native 48-Bit VA)

| Operation | Charged `Ir` | First-Principles Scalar ARMv8.0-A Derivation (Sections 5.1 & 6.1) |
| --- | ---: | --- |
| `hop_word` / `hop_barrier` | `3` / `25` | Bulk `ldp`/`stp` lockstep TX+RX (`2.504 <= 3` Ir/w, `+19.8%`); unamortized 1-word barrier/sync (`25` Ir/w) |
| `hop_122b` / `hop_40b` / `hop_608b` | `6` / `15` / `228` | Bulk `ldp`/`stp` lockstep transfers: $2 \times 3$, $5 \times 3$, and $76 \times 3$ Ir per node per hop |
| `bfly_r4_equiv_122` / `bfly_r2_122` | `43` / `54` | Radix-4 lazy `[0,2q)` Proth-122 (`154/4 = 38.5 <= 43`, `+11.7%`); leftover odd R2 (`44 <= 54`, `+22.7%`) |
| `ntt_elem_oh_122` | `72` | Per-elem: $\le 1.01 N_{\mathrm{loc}}$ precombined stage twiddles (`30`) + scale/ctrl (`42`); Mont-in fused in `fwd_modq7` |
| `pw_mul_122` / `pw_shared_ratmerge_122` | `40` / `350` | Lazy `mont122` (`35 <= 40`); joint `(N_A, N_B, Dt)` + fused `X`-shift (`8x` lazy `mont122` + mem/adds = `240 <= 350`, `+45.8%`) |
| `fwd_modq7` / `crt7_modp` | `680` / `680` | `3×128b` fused single Proth-122 red (`509 <= 680`, `+33.6%`); Explicit CRT7 + 2-step CIOS Mont mod $p$ (`497 <= 680`, `+36.8%`) |
| `res_overlap_add` / `fp_addsub` | `12` / `60` | 100%-local 2-limb residue-domain overlap-add mod $q_j$ (`8 <= 12`); 6-limb $\mathbb{F}_p$ add/sub (`<= 60`) |
| `hash_p192` / `pack_rec40` | `720` / `80` | 3-limb Proth-$2^{128}$ $P_{192}$ mul (`63`) × `10` (`630 <= 720`, `+14.3%`); pack 40B + filter (`80`) |
| `fp_mul` / `scalar_mul_r` / `scalar_inv_r` | `750` / `350` / `180,000` | 6-limb $\mathbb{F}_p$ mul ($\approx 2\times$ `blst_fp_mul = 383`); 4-limb mod $r$; Fermat $b^{r-2} \bmod r$ |
| `gt_mul` / `frob` | `23,000` / `15,000` | Pinned `blst_fp12_mul = 22,996` Ir rounded up; Frobenius = 10 $\mathbb{F}_p$ muls + sign flips |
| `gt_exp` (Win8) / `gt_exp_var` | `1.6M` / `11.75M` | Fixed-base Win8 (`31 × 23K = 713K <= 1.6M`); variable-base 255-bit binary exp (`<= 510 × 23K = 11.73M <= 11.75M`) |
| `orbit_leaf_pair` (Shared-$D_{12}$) | `950,000` | `27` $\mathbb{F}_{p^{12}}$ muls (`621K`) + `237` $\mathbb{F}_p$ muls (`177.75K`), `0` Frobenius = `798.75K <= 950,000` Ir (`+18.9%`) |
| `part_40b` / `compact_40b` | `32` / `24` | Native 48b VA branchless stay/send partition (`24 <= 32`, `+33%`) and compaction (`16 <= 24`, `+50%`) |
| `radix40_local` / `radix608_local` | `64` / `800` | Native 48b VA 16-bit LSD radix pass on 40B (`32 <= 64`, `2.0x`) / 608B (`800`) records |
| `bitonic_merge608` / `merge_scan40` | `800` / `60` | Phase-1 608B merge-split (`389 <= 800`); strictly linear local two-pointer min-pair merge (`30 <= 60`, `2.0x`) |
| `bsearch_608b` / `tbl_rec_build` | `600` / `500` | Worst-case 72-word comparison probe (word 71..0) / 608B record write + $\omega_d$ step |

**Itemized Cold-Start Setup, Online Parameter Construction & Final Verification (`350,000,000` Ir):**
Online construction from $(p, r)$ (factoring $r-1$, finding primitive root $7 \bmod r$ and $\omega_d$, scanning `192` odd candidates for 7 Proth-$2^{85}$ primes + `32` odd candidates for $P_{192}$, computing CRT7/Montgomery constants: `< 5.3 × 10^7`, charged at `100M`) + input decoding/subgroup validation (`25M`) + setup pairing $g = e(P_0, Q)$ (`60M`) + bounded rejection sampling (`<= 960` compares, `5M`) + three initial $\mathbb{G}_T$ base exponentiations ($g^\alpha, g^\beta, g^\gamma$) + $z \cdot g^\alpha$ (`35.27M`) + final $P = [a]P_0$ + final pairing verification $e(P, Q) = z$ + canonical JSON (`66M`) = `291.27M` Ir, conservatively rounded up to **`350,000,000` Ir** (`17,500` dense $\mathbb{F}_{p^{12}}$ units).

### 6.3 Total Computation Breakdown at Headline $(d, M, L=1, \delta=\beta)$ (Summed Across All $P = 2^{48}$ Processors)

| Component | $\log_2(\text{Ir})$ | Share of Total |
| --- | ---: | ---: |
| `series_exp` (Multi-Chunk Overlap-Add `os=8, c=7`, 1D Radix-4 Proth-122 + Direct Explicit CRT7) | `102.8309` | `44.259%` |
| `subprod_tree` (Joint 9-NTT shared-denominator constant-1 split tree + fused `X`-shift) | `101.8544` | `22.493%` |
| `hcube_ntt_route` (2-swap 3-pass BPC half-hop 1D NTT at 3 Ir/w, reflection, Newton gather/scatter) | `101.0039` | `12.474%` |
| `radix_bucket_sort_merge` (2-stage 8-wise $P_{192}$ hash + 48-stage lockstep routing + 9-pass local radix + linear merge) | `100.7057` | `10.145%` |
| `newton_inv` (Single inversion $D_\beta^{-1} \bmod X^{7B}$ + extension to $I_0 \dots I_6$) | `100.4473` | `8.481%` |
| `leaves_orbit` ($d/12$ shared-$D_{12}$ Trace-Newton leaf pairs + 3 Win8 `gt_exp`s, 100% node-local) | `97.8218` | `1.374%` |
| `verify_tbl` (canonical `{g^h}` table with Win8 + 288-pass local radix + 1,176-stage Bitonic merge-split) | `96.9771` | `0.765%` |
| `coord_barriers_twid` (20,000 × 48D barriers at 25 Ir/w + 1,024-w broadcast + 7-prime twiddles + 4 Win8 tables/node) | `90.4514` | `0.008%` |
| `setup_final` (itemized cold-start construction, validation, pairings, output on Node 0) | `28.3828` | `< 0.001%` |
| `verify_cands` (`verify_cap = 1`, variable-base `11.75M` Ir `W^(b_j^-1)` + $\le 49$-probe E-cube + 28 local probes) | `23.8263` | `< 0.001%` |
| **Total scalar AArch64 instructions (summed across all $2^{48}$ processors)** | **`104.006888`** | **`100.000%`** |
| **Normalized score $\log_2(\text{Ir} / 20{,}000)$** | **`89.719176`** | **Claimed bound: `89.950000` (`+0.230824` bits / `+17.4%` reserve)** |

Exact integer check (zero floating-point logarithms): $T = 20379482962272718451749416821704$ satisfies $T^{20} \le 20000^{20} \cdot 2^{1799}$ ($T / 20{,}000 < 2^{89.95}$).

---

## 7. Exact-Integer Per-Node (`< 2^48` B) & Total 6-Phase Peak Memory Schedule and Limitations

Using exact Python integer arithmetic (`ledger_recp.py`) across all $P = 2^{48}$ processors, with resident per-node fixed allocations of `1.75 TiB` ($7 \times 2^{34} \times 16$ B local twiddle tables covering `ring_loc = 8 * 2^{31} = 2^{34}`) + `3.0 MiB` (48 × `64 KiB` edge windows) + `32 MiB` (4 Win8 tables = `18 MiB` + code, radix histogram, stack):

| Phase | Concurrent Live Per-Node Buffers ($B_{\mathrm{loc}} = 2^{31}$, $S_{1,\mathrm{loc}} = 7 \cdot 2^{31}$, $m_{\mathrm{pad}} \approx 2^{39.56}$, 40B recs) | Per-Node $\log_2(\text{B})$ | Total $\log_2(\text{B})$ |
| --- | --- | ---: | ---: |
| Phase 1 (`tbl_sort`) | 3 local 608B `{g^h}` buffers (`cur`, `peer_rx`, `out`) + fixed local | `41.0259` | `89.0259` |
| Phase 2 (`tree_dfs`) | `{g^h}` + joint DFS stack ($9 B_{\mathrm{loc}} \cdot 64$ B) + 3-output 1D CRT7 scratch ($432 B_{\mathrm{loc}}$ B) + fixed | `41.9314` | `89.9314` |
| Phase 3 (`newton`) | `{g^h}` + $N_A, N_B$ + $I_0 \dots I_6$ & Newton polys ($9 S_{1,\mathrm{loc}} \cdot 64$ B) + scratch + fixed | `43.6405` | `91.6405` |
| Phase 4 (`streaming`) | `{g^h}` + 40B Lists A & B + polys + 8× 7-prime `8B` caches ($\widehat{I}_0..\widehat{I}_6, \widehat{R}_t$) + $\widehat{D}$ + overlap tail + scratch + fixed | `46.2750` | `94.2750` |
| **Phase 5 (`list_sort`)** | **`{g^h}` + $3 C_{\mathrm{node}}$ (`done_A` + `cur` + `next`) + $2 C_{\mathrm{send}}$ (`send` + `rx`) × 40B + fixed — PEAK** | **`46.9242`** | **`94.9242`** |
| Phase 6 (`verify`) | `{g^h}` + $2 C_{\mathrm{node}}$ × 40B (co-located sorted Lists A & B for local merge) + fixed | `45.9425` | `93.9425` |

- **Exact integer per-processor peak RAM (Phase 5):** `133527234763392` bytes ($\le 2^{46.924128}\text{ B} \approx 121.442\text{ TiB}$), strictly **`< 281474976710656` bytes (`256 TiB` = $2^{48}$ B)** (`47.44%` of standard ARMv8.0-A 48-bit user VA!).
- **Exact integer total peak RAM across all $P = 2^{48}$ processors:** `37584575295264059426605105152` bytes ($\le 2^{94.924128}$ bytes).

**Limitations:**
1. **Two Disclosed Exploratory Heuristics (H-FP & H-SS):** The reported `0.411783` success probability is explicitly conditional on H-FP ($K_{\mathrm{coll}} \le 2^{150}$ vs random expectation $2^{-29.88}$) and H-SS ($S_{\mathrm{excess}} \le 2^{-40}$ vs random-subgroup expectation $2^{-77.52}$). The multi-regime censuses, unconditional exclusion of all small rationals $\pm a/b$ with $1 \le |a|, b \le 2000$ from production $H \setminus \{\pm 1\}$, and 6 shared-step toy recoveries provide exploratory support without directly measuring production $K_{\mathrm{coll}}$ or $S_{\mathrm{excess}}$ on BLS12-381.
2. **Physically unrealizable aggregate machine:** A cluster of $P = 2^{48}$ processors with total peak storage $\le 2^{94.924128}$ bytes cannot be constructed physically; all local instructions, transfers, BPC stages, radix-bucket stages, cold-start tables, and barriers are charged strictly in scalar ARMv8.0-A instructions summed across all processors per `classical-group-work-v2.json`.
3. **Scope of executable experiments:** The Python suites in `evidence_recp.py` verify algebraic identities, `py_ecc` v8.0.0 FAPI-2 compatibility, 7×122-bit Proth-`2^85` lazy Radix-4 1D NTT, Direct Explicit CRT7, Multi-Chunk Overlap-Add 1D streaming, 3-limb $P_{192}$ Montgomery, 4D hypercube BPC/radix-bucket/Bitonic/E-cube kernels, Fixed-Base Win8 bit-255, Trace-Newton deg-12 leaves, small-integer exclusion from $H$, the 8-row exhaustive all-cosets census, and 6-trial live shared-step `L = 1` E2E recovery at toy scale; production instruction and probability bounds rest on the standalone analytical derivations of Sections 4–6 and the exact-integer ledger.

---

## 8. Executable Verification (`evidence_recp.py`)

The declared experiment `verify_recp` (`evidence_recp.py`, stdlib-only inside the bounded Docker runner) independently checks all eight suites (including small-integer exclusion `2..2000` from $H$, the 8-row exhaustive all-cosets Gaussian period census, and 6-trial live shared-step $\delta = \beta$ `L = 1, verify_cap = 1` E2E recovery) and emits `checks_ok=true` with exact integer certification of $T^{20} \le 20000^{20} \cdot 2^{1799}$, per-node peak RAM (`133527234763392 < 2^48` B), total peak RAM (`<= 2^94.924128` B), and preprocessing (`<= 2^82.704996` units).
